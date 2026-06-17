"""
db/database.py — async SQLite connection with aiosqlite.

Multi-tenant: The global `db` object delegates to the current tenant database,
which is set by AuthMiddleware before each handler execution.
Non-handler code (scheduler etc.) passes tenant_db explicitly.

Usage:
    from db.database import db
    await db.init()
    async with db.conn() as con:
        row = await con.execute("SELECT ...")
"""
import aiosqlite
from contextlib import asynccontextmanager
from typing import AsyncIterator, Optional

from config import DB_PATH
from db.models import TABLES
from utils.logger import logger


class Database:
    """Thin wrapper around aiosqlite that keeps one persistent connection."""

    def __init__(self, path: str) -> None:
        self._path = path
        self._connection: aiosqlite.Connection | None = None

    @property
    def path(self) -> str:
        return self._path

    async def connect(self) -> None:
        """Open the DB connection and run WAL mode for better concurrency."""
        self._connection = await aiosqlite.connect(self._path)
        self._connection.row_factory = aiosqlite.Row
        await self._connection.execute("PRAGMA journal_mode=WAL")
        await self._connection.execute("PRAGMA foreign_keys=ON")
        await self._connection.commit()
        logger.info("Database connected: %s", self._path)

    async def _migrate_date_formats(self) -> None:
        """One-time migration: convert DD.MM.YYYY dates to ISO YYYY-MM-DD format."""
        # DateTime columns: DD.MM.YYYY HH:MM:SS -> YYYY-MM-DD HH:MM:SS
        datetime_cols = [
            ("orders", "created_at"),
            ("orders", "started_at"),
            ("orders", "completed_at"),
            ("shifts", "opened_at"),
            ("shifts", "closed_at"),
            ("employees", "created_at"),
            ("sessions", "expires_at"),
            ("sessions", "last_activity"),
            ("managers", "created_at"),
            ("customers", "last_visit"),
        ]
        for table, col in datetime_cols:
            try:
                await self._connection.execute(
                    f"""UPDATE {table}
                    SET {col} = substr({col}, 7, 4) || '-' || substr({col}, 4, 2) || '-' || substr({col}, 1, 2) || substr({col}, 11)
                    WHERE {col} LIKE '__.__.____ __:__:__'"""
                )
            except Exception:
                pass

        # Date-only columns: DD.MM.YYYY -> YYYY-MM-DD
        date_cols = [
            ("attendance", "date"),
            ("peak_hours", "date"),
        ]
        for table, col in date_cols:
            try:
                await self._connection.execute(
                    f"""UPDATE {table}
                    SET {col} = substr({col}, 7, 4) || '-' || substr({col}, 4, 2) || '-' || substr({col}, 1, 2)
                    WHERE {col} LIKE '__.__.____'"""
                )
            except Exception:
                pass

        await self._connection.commit()

    async def init(self) -> None:
        """Create all tables and indexes if they don't exist."""
        await self.connect()
        async with self._connection.cursor() as cur:
            for statement in TABLES:
                await cur.execute(statement)

            # Safe migration for existing DB
            try:
                await cur.execute("ALTER TABLE sessions ADD COLUMN language TEXT NOT NULL DEFAULT 'ru'")
            except Exception:
                pass
            try:
                await cur.execute("ALTER TABLE sessions ADD COLUMN display_name TEXT")
            except Exception:
                pass
            try:
                await cur.execute(
                    """
                    CREATE TABLE IF NOT EXISTS shift_attendance (
                        id          INTEGER PRIMARY KEY AUTOINCREMENT,
                        shift_id    INTEGER NOT NULL REFERENCES shifts(id),
                        employee_id INTEGER NOT NULL REFERENCES employees(id),
                        status      TEXT    NOT NULL DEFAULT 'unknown',
                        check_in    TEXT,
                        check_out   TEXT,
                        updated_at  TEXT    NOT NULL DEFAULT (datetime('now', 'localtime')),
                        updated_by  TEXT,
                        UNIQUE(shift_id, employee_id)
                    )
                    """
                )
                await cur.execute(
                    "CREATE INDEX IF NOT EXISTS idx_shift_attendance_shift ON shift_attendance(shift_id)"
                )
            except Exception:
                pass

            # Safe migration for car_types (ensure all columns exist in older DBs)
            try:
                await cur.execute("ALTER TABLE car_types ADD COLUMN is_builtin INTEGER NOT NULL DEFAULT 0")
            except Exception:
                pass
            try:
                await cur.execute("ALTER TABLE car_types ADD COLUMN sort_order INTEGER NOT NULL DEFAULT 0")
            except Exception:
                pass
            try:
                await cur.execute("ALTER TABLE car_types ADD COLUMN is_active INTEGER NOT NULL DEFAULT 1")
            except Exception:
                pass

            # Clear old sessions with invalid roles (migration from old ADMIN/EMPLOYEE to HEAD/MANAGER)
            try:
                await cur.execute("DELETE FROM sessions WHERE role NOT IN ('head', 'manager')")
                logger.info("Cleared old sessions with invalid roles")
            except Exception as e:
                logger.warning("Could not clear old sessions: %s", e)

        # Migrate any DD.MM.YYYY timestamps to ISO format
        await self._migrate_date_formats()

        await self._connection.commit()
        logger.info("Database schema initialised")

    async def close(self) -> None:
        if self._connection:
            await self._connection.close()
            logger.info("Database connection closed")

    @asynccontextmanager
    async def conn(self) -> AsyncIterator[aiosqlite.Connection]:
        """Yield the shared connection (no transaction by default)."""
        if self._connection is None:
            raise RuntimeError("Database not connected. Call db.init() first.")
        yield self._connection

    async def execute(self, sql: str, params: tuple = ()) -> None:
        """Execute a write statement and commit."""
        async with self.conn() as con:
            await con.execute(sql, params)
            await con.commit()

    async def fetchone(self, sql: str, params: tuple = ()) -> aiosqlite.Row | None:
        async with self.conn() as con:
            cur = await con.execute(sql, params)
            return await cur.fetchone()

    async def fetchall(self, sql: str, params: tuple = ()) -> list[aiosqlite.Row]:
        """Fetch all rows."""
        async with self.conn() as con:
            cur = await con.execute(sql, params)
            return await cur.fetchall()

    async def lastrowid(self, sql: str, params: tuple = ()) -> int:
        """Execute an INSERT and return the new row id."""
        async with self.conn() as con:
            cur = await con.execute(sql, params)
            await con.commit()
            return cur.lastrowid


# ── Tenant-aware global db proxy ──────────────────────────────────────────
# The global `db` is a Database that points to the default DB.
# AuthMiddleware swaps its connection to the current tenant's connection.
# This ensures ALL existing handlers work without changes.

_current_tenant_connection: aiosqlite.Connection | None = None


class TenantAwareDatabase(Database):
    """Database proxy that uses the current tenant connection when available."""

    def __init__(self) -> None:
        super().__init__(DB_PATH)

    def set_tenant_connection(self, conn: aiosqlite.Connection | None) -> None:
        """Called by middleware to switch to a tenant's connection."""
        global _current_tenant_connection
        _current_tenant_connection = conn

    @asynccontextmanager
    async def conn(self) -> AsyncIterator[aiosqlite.Connection]:
        if _current_tenant_connection is not None:
            yield _current_tenant_connection
        else:
            # Fall back to default DB
            async with super().conn() as con:
                yield con


# Global singleton — all existing code continues to import `from db.database import db`
db = TenantAwareDatabase()
