"""
db/tenant_db_manager.py — Manages tenant database connections.

Provides:
  - TenantDBManager: caches and serves tenant-specific databases
  - TenantNotFoundError: when tenant doesn't exist or is inactive
  - UserNotBoundError: when user hasn't been bound to a tenant
"""
import os
from collections import OrderedDict
from typing import Optional

from db.database import Database
from db.models import TABLES as TENANT_TABLES
from db.master_db import master_db, MasterDatabase
from utils.logger import logger


class TenantNotFoundError(Exception):
    pass


class UserNotBoundError(Exception):
    pass


class TenantDBManager:
    """Manages connections to tenant-specific databases with LRU caching."""

    def __init__(self, max_connections: int = 20, tenants_dir: str = "tenants"):
        self.master: MasterDatabase = master_db
        self._cache: OrderedDict[str, Database] = OrderedDict()
        self.max_connections = max_connections
        self.tenants_dir = tenants_dir

    async def init(self) -> None:
        """Initialize the master database and create tenants directory."""
        await self.master.init()
        os.makedirs(self.tenants_dir, exist_ok=True)
        logger.info(f"TenantDBManager initialized, tenants dir: {self.tenants_dir}")

    async def _create_tenant_db(self, slug: str) -> Database:
        """Create a new Database instance for a tenant and initialize its schema."""
        db_path = os.path.join(self.tenants_dir, f"{slug}.db")
        tenant_db = Database(db_path)
        await tenant_db.connect()

        # Initialize tenant schema (same tables as original carwash.db)
        async with tenant_db._connection.cursor() as cur:
            for statement in TENANT_TABLES:
                await cur.execute(statement)

                # Add tenant_config table for per-tenant settings
            await cur.execute("""
                CREATE TABLE IF NOT EXISTS tenant_config (
                    key   TEXT PRIMARY KEY,
                    value TEXT NOT NULL
                )
            """)

            # Seed built-in car types
            builtin_types = [
                ("sedan", "Седан", "Sedan", "🚗", 1, 1),
                ("suv", "Джип/SUV", "Jeep/SUV", "🚙", 1, 2),
                ("minivan", "Минивэн", "Miniven", "🚐", 1, 3),
            ]
            for slug, name_ru, name_uz, icon, is_builtin, sort_order in builtin_types:
                await cur.execute(
                    """INSERT OR IGNORE INTO car_types (slug, name_ru, name_uz, icon, is_builtin, sort_order)
                       VALUES (?, ?, ?, ?, ?, ?)""",
                    (slug, name_ru, name_uz, icon, is_builtin, sort_order),
                )

        await tenant_db._connection.commit()
        logger.info(f"Created tenant database: {db_path}")
        return tenant_db

    async def _ensure_car_types_seeded(self, tenant_db: Database) -> None:
        """Seed built-in car types if the table is empty (existing tenants)."""
        try:
            count = await tenant_db.fetchone("SELECT COUNT(*) AS c FROM car_types")
            if count and count["c"] > 0:
                return
        except Exception:
            pass
        builtin_types = [
            ("sedan", "Седан", "Sedan", "🚗", 1, 1),
            ("suv", "Джип/SUV", "Jeep/SUV", "🚙", 1, 2),
            ("minivan", "Минивэн", "Miniven", "🚐", 1, 3),
        ]
        for slug, name_ru, name_uz, icon, is_builtin, sort_order in builtin_types:
            await tenant_db.execute(
                """INSERT OR IGNORE INTO car_types (slug, name_ru, name_uz, icon, is_builtin, sort_order)
                   VALUES (?, ?, ?, ?, ?, ?)""",
                (slug, name_ru, name_uz, icon, is_builtin, sort_order),
            )

    async def _remove_head_from_managers(self, tenant_db: Database) -> None:
        """Keep the HEAD login out of the tenant-managed manager accounts."""
        try:
            head_row = await tenant_db.fetchone(
                "SELECT value FROM tenant_config WHERE key = 'head_login'"
            )
            if not head_row:
                return
            head_login = head_row["value"]
            await tenant_db.execute(
                "DELETE FROM managers WHERE username = ? COLLATE NOCASE",
                (head_login,),
            )
        except Exception as e:
            logger.warning("Could not remove HEAD from managers table: %s", e)

    async def get_tenant_db(self, slug: str) -> Database:
        """Get (or create cached) Database for a tenant slug."""
        # Check cache
        if slug in self._cache:
            self._cache.move_to_end(slug)
            return self._cache[slug]

        # Verify tenant exists and is active
        tenant = await self.master.get_tenant(slug)
        if not tenant:
            raise TenantNotFoundError(f"Tenant '{slug}' not found")
        if not tenant["is_active"]:
            raise TenantNotFoundError(f"Tenant '{slug}' is inactive")

        # Open or create the database
        db_path = os.path.join(self.tenants_dir, f"{slug}.db")
        if os.path.exists(db_path):
            # Open existing DB
            tenant_db = Database(db_path)
            await tenant_db.init()
            await self._ensure_car_types_seeded(tenant_db)
            await self._remove_head_from_managers(tenant_db)
            logger.info(f"Opened existing tenant database: {db_path}")
        else:
            # Create new DB with schema
            tenant_db = await self._create_tenant_db(slug)
            # Store db_path in master
            await self.master.execute(
                "UPDATE tenants SET db_path = ? WHERE slug = ?",
                (db_path, slug),
            )

        # Enforce cache limit
        if len(self._cache) >= self.max_connections:
            oldest_slug, oldest_db = self._cache.popitem(last=False)
            await oldest_db.close()
            logger.debug(f"Closed cached DB for tenant '{oldest_slug}'")

        self._cache[slug] = tenant_db
        return tenant_db

    async def get_tenant_db_by_user(self, telegram_id: int) -> tuple[str, Database]:
        """Get tenant_slug and Database for a telegram user.
        
        Raises UserNotBoundError if user is not bound to any tenant.
        """
        tenant = await self.master.get_user_tenant(telegram_id)
        if not tenant:
            raise UserNotBoundError(
                "Пользователь не привязан к автомойке. "
                "Используйте ссылку от администратора."
            )

        tenant_db = await self.get_tenant_db(tenant["slug"])
        return tenant["slug"], tenant_db

    async def get_tenant_count(self, telegram_id: int) -> int:
        """Get number of active tenants for a user."""
        return await self.master.get_tenant_count(telegram_id)

    async def get_user_tenants(self, telegram_id: int) -> list[dict]:
        """Get all active tenants for a user."""
        return await self.master.get_user_tenants(telegram_id)

    async def set_active_tenant(self, telegram_id: int, slug: str) -> None:
        """Switch user's active tenant."""
        await self.master.set_active_tenant(telegram_id, slug)

    async def bind_user_to_tenant(self, telegram_id: int, slug: str,
                                   role: str = "head") -> Optional[dict]:
        """Bind a user to a tenant. Returns tenant info or None if slug invalid."""
        tenant = await self.master.get_tenant(slug)
        if not tenant or not tenant["is_active"]:
            return None
        await self.master.bind_user(telegram_id, slug, role)
        return tenant

    async def close_all(self) -> None:
        """Close all cached tenant database connections."""
        for slug, tenant_db in self._cache.items():
            await tenant_db.close()
        self._cache.clear()
        logger.info("All tenant database connections closed")

    async def remove_from_cache(self, slug: str) -> None:
        """Remove a tenant DB from cache without closing (if error recovery)."""
        if slug in self._cache:
            del self._cache[slug]

    async def invalidate_tenant(self, slug: str) -> None:
        """Close and remove a tenant DB from cache (e.g. after deactivation)."""
        if slug in self._cache:
            await self._cache[slug].close()
            del self._cache[slug]
            logger.info(f"Invalidated cache for tenant '{slug}'")


# Global singleton
tenant_manager = TenantDBManager()
