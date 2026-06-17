"""
db/master_db.py — Master database for SaaS multi-tenant management.

Stores:
  - tenants (carwashes)
  - tenant_users (telegram_id -> tenant binding)
  - tenant_invites (limited invite links)
  - payments (subscription history)
"""
from datetime import datetime
from db.database import Database
from utils.logger import logger

MASTER_TABLES = [
    # Sessions for SAAS_ADMIN login
    """
    CREATE TABLE IF NOT EXISTS sessions (
        telegram_id   INTEGER PRIMARY KEY,
        role          TEXT    NOT NULL,
        language      TEXT    NOT NULL DEFAULT 'ru',
        display_name  TEXT,
        expires_at    TEXT    NOT NULL,
        last_activity TEXT    NOT NULL
    )
    """,

    """
    CREATE TABLE IF NOT EXISTS tenants (
        id           INTEGER PRIMARY KEY AUTOINCREMENT,
        name         TEXT    NOT NULL,
        slug         TEXT    NOT NULL UNIQUE,
        db_path      TEXT    NOT NULL,
        is_active    INTEGER NOT NULL DEFAULT 1,
        head_login   TEXT    NOT NULL DEFAULT 'admin',
        head_password_hash TEXT NOT NULL DEFAULT '',
        created_at   TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
    )
    """,

    """
    CREATE TABLE IF NOT EXISTS tenant_users (
        id            INTEGER PRIMARY KEY AUTOINCREMENT,
        tenant_slug   TEXT    NOT NULL REFERENCES tenants(slug),
        telegram_id   INTEGER NOT NULL,
        role          TEXT    NOT NULL DEFAULT 'head',
        created_at    TEXT    NOT NULL DEFAULT (datetime('now', 'localtime')),
        UNIQUE(telegram_id, tenant_slug)
    )
    """,

    """
    CREATE TABLE IF NOT EXISTS user_active_tenant (
        telegram_id   INTEGER PRIMARY KEY,
        tenant_slug   TEXT    NOT NULL REFERENCES tenants(slug),
        updated_at    TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
    )
    """,

    """
    CREATE TABLE IF NOT EXISTS tenant_invites (
        token        TEXT    PRIMARY KEY,
        tenant_slug  TEXT    NOT NULL REFERENCES tenants(slug),
        role         TEXT    NOT NULL DEFAULT 'head',
        expires_at   TEXT    NOT NULL,
        used_by      INTEGER,
        used_at      TEXT,
        created_at   TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
    )
    """,

    """
    CREATE TABLE IF NOT EXISTS payments (
        id           INTEGER PRIMARY KEY AUTOINCREMENT,
        tenant_slug  TEXT    NOT NULL REFERENCES tenants(slug),
        amount       REAL    NOT NULL,
        currency     TEXT    NOT NULL DEFAULT 'USD',
        paid_at      TEXT    NOT NULL DEFAULT (datetime('now', 'localtime')),
        expires_at   TEXT    NOT NULL
    )
    """,

    "CREATE INDEX IF NOT EXISTS idx_tenant_users_telegram ON tenant_users(telegram_id)",
    "CREATE INDEX IF NOT EXISTS idx_tenants_slug ON tenants(slug)",
    "CREATE INDEX IF NOT EXISTS idx_tenant_invites_tenant ON tenant_invites(tenant_slug)",
    "CREATE INDEX IF NOT EXISTS idx_payments_tenant ON payments(tenant_slug)",
]


class MasterDatabase(Database):
    """Master database that stores tenants and user bindings."""

    async def init(self) -> None:
        await self.connect()
        async with self._connection.cursor() as cur:
            for statement in MASTER_TABLES:
                await cur.execute(statement)
            try:
                await cur.execute("ALTER TABLE sessions ADD COLUMN display_name TEXT")
            except Exception:
                pass
        await self._connection.commit()
        logger.info("Master database schema initialised")

    async def add_tenant(self, name: str, slug: str, db_path: str,
                         head_login: str, head_password_hash: str) -> dict:
        """Register a new carwash tenant. Returns the tenant record."""
        await self.execute(
            """
            INSERT INTO tenants (name, slug, db_path, head_login, head_password_hash)
            VALUES (?, ?, ?, ?, ?)
            """,
            (name, slug, db_path, head_login, head_password_hash),
        )
        row = await self.fetchone("SELECT * FROM tenants WHERE slug = ?", (slug,))
        if not row:
            raise RuntimeError(f"Failed to create tenant {slug}")
        return dict(row)

    async def get_tenant(self, slug: str) -> dict | None:
        row = await self.fetchone(
            "SELECT * FROM tenants WHERE slug = ?", (slug,)
        )
        return dict(row) if row else None

    async def get_all_tenants(self) -> list[dict]:
        rows = await self.fetchall("SELECT * FROM tenants ORDER BY created_at DESC")
        return [dict(r) for r in rows]

    async def set_tenant_active(self, slug: str, is_active: bool) -> None:
        await self.execute(
            "UPDATE tenants SET is_active = ? WHERE slug = ?",
            (1 if is_active else 0, slug),
        )

    async def bind_user(self, telegram_id: int, tenant_slug: str, role: str = "head") -> None:
        """Bind a telegram user to a tenant. Allows multiple tenants per user."""
        # Check if already bound to this tenant
        existing = await self.fetchone(
            "SELECT id FROM tenant_users WHERE telegram_id = ? AND tenant_slug = ?",
            (telegram_id, tenant_slug),
        )
        if existing:
            # Update role if exists
            await self.execute(
                "UPDATE tenant_users SET role = ? WHERE telegram_id = ? AND tenant_slug = ?",
                (role, telegram_id, tenant_slug),
            )
        else:
            await self.execute(
                "INSERT INTO tenant_users (tenant_slug, telegram_id, role) VALUES (?, ?, ?)",
                (tenant_slug, telegram_id, role),
            )

        # Also set this as active tenant
        await self.set_active_tenant(telegram_id, tenant_slug)

    async def set_active_tenant(self, telegram_id: int, tenant_slug: str) -> None:
        """Set/update the active tenant for a user."""
        await self.execute(
            """
            INSERT INTO user_active_tenant (telegram_id, tenant_slug, updated_at)
            VALUES (?, ?, datetime('now', 'localtime'))
            ON CONFLICT(telegram_id) DO UPDATE SET
                tenant_slug = excluded.tenant_slug,
                updated_at = datetime('now', 'localtime')
            """,
            (telegram_id, tenant_slug),
        )

    async def get_active_tenant_slug(self, telegram_id: int) -> str | None:
        """Get the currently active tenant slug for a user."""
        row = await self.fetchone(
            "SELECT tenant_slug FROM user_active_tenant WHERE telegram_id = ?",
            (telegram_id,),
        )
        return row["tenant_slug"] if row else None

    async def add_invite(self, token: str, tenant_slug: str, role: str, expires_at: str) -> None:
        await self.execute(
            """
            INSERT INTO tenant_invites (token, tenant_slug, role, expires_at)
            VALUES (?, ?, ?, ?)
            """,
            (token, tenant_slug, role, expires_at),
        )

    async def get_invite(self, token: str) -> dict | None:
        row = await self.fetchone(
            """
            SELECT i.*, t.name AS tenant_name, t.is_active AS tenant_is_active
            FROM tenant_invites i
            JOIN tenants t ON t.slug = i.tenant_slug
            WHERE i.token = ?
            """,
            (token,),
        )
        return dict(row) if row else None

    async def mark_invite_used(self, token: str, telegram_id: int) -> None:
        await self.execute(
            "UPDATE tenant_invites SET used_by = ?, used_at = ? WHERE token = ?",
            (telegram_id, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), token),
        )

    async def get_user_tenant(self, telegram_id: int) -> dict | None:
        """Get the ACTIVE tenant info for a telegram user.
        If user has an active tenant, return that one.
        Otherwise return the first bound tenant.
        Returns None if not bound to any tenant."""
        # First try active tenant
        active_slug = await self.get_active_tenant_slug(telegram_id)
        if active_slug:
            row = await self.fetchone(
                """
                SELECT t.* FROM tenants t
                JOIN tenant_users u ON u.tenant_slug = t.slug
                WHERE u.telegram_id = ? AND t.slug = ? AND t.is_active = 1
                """,
                (telegram_id, active_slug),
            )
            if row:
                return dict(row)

        # Fall back to first available tenant
        row = await self.fetchone(
            """
            SELECT t.* FROM tenants t
            JOIN tenant_users u ON u.tenant_slug = t.slug
            WHERE u.telegram_id = ? AND t.is_active = 1
            ORDER BY u.created_at ASC
            LIMIT 1
            """,
            (telegram_id,),
        )
        return dict(row) if row else None

    async def get_user_tenants(self, telegram_id: int) -> list[dict]:
        """Get ALL active tenants for a telegram user."""
        rows = await self.fetchall(
            """
            SELECT t.* FROM tenants t
            JOIN tenant_users u ON u.tenant_slug = t.slug
            WHERE u.telegram_id = ? AND t.is_active = 1
            ORDER BY t.name ASC
            """,
            (telegram_id,),
        )
        return [dict(r) for r in rows]

    async def get_tenant_count(self, telegram_id: int) -> int:
        """Get number of tenants a user is bound to."""
        row = await self.fetchone(
            """
            SELECT COUNT(*) as cnt FROM tenant_users u
            JOIN tenants t ON t.slug = u.tenant_slug
            WHERE u.telegram_id = ? AND t.is_active = 1
            """,
            (telegram_id,),
        )
        return row["cnt"] if row else 0

    async def get_tenant_head(self, tenant_slug: str) -> int | None:
        """Get telegram_id of the HEAD user for a tenant."""
        row = await self.fetchone(
            "SELECT telegram_id FROM tenant_users WHERE tenant_slug = ? AND role = 'head'",
            (tenant_slug,),
        )
        return row["telegram_id"] if row else None

    async def unbind_user(self, telegram_id: int) -> None:
        """Remove all bindings for a user."""
        await self.execute(
            "DELETE FROM tenant_users WHERE telegram_id = ?", (telegram_id,)
        )
        await self.execute(
            "DELETE FROM user_active_tenant WHERE telegram_id = ?", (telegram_id,)
        )

    async def unbind_user_from_tenant(self, telegram_id: int, tenant_slug: str) -> None:
        """Remove user binding from a specific tenant."""
        await self.execute(
            "DELETE FROM tenant_users WHERE telegram_id = ? AND tenant_slug = ?",
            (telegram_id, tenant_slug),
        )
        # If this was the active tenant, clear active
        active_slug = await self.get_active_tenant_slug(telegram_id)
        if active_slug == tenant_slug:
            await self.execute(
                "DELETE FROM user_active_tenant WHERE telegram_id = ?", (telegram_id,)
            )

# Global singleton
master_db = MasterDatabase("master.db")