"""
repositories/session_repo.py — session persistence (login/logout/expiry)

Multi-tenant: accepts a Database instance for the specific tenant.
"""
from db.database import Database
from entities.models import Session
from utils.helpers import now_str, session_expiry, is_expired
from config import SESSION_TTL_HOURS


class SessionRepository:

    def __init__(self, db: Database):
        """Create session repository for a specific database."""
        self.db = db

    async def get(self, telegram_id: int) -> Session | None:
        row = await self.db.fetchone(
            "SELECT * FROM sessions WHERE telegram_id = ?", (telegram_id,)
        )
        if not row:
            return None
        return Session(**dict(row))

    async def create_or_update(
        self,
        telegram_id: int,
        role: str,
        language: str = "ru",
        display_name: str | None = None,
    ) -> Session:
        expires = session_expiry(SESSION_TTL_HOURS)
        now = now_str()
        current = await self.get(telegram_id)
        display_name = display_name if display_name is not None else (current.display_name if current else None)
        await self.db.execute(
            """
            INSERT INTO sessions (telegram_id, role, language, display_name, expires_at, last_activity)
            VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(telegram_id) DO UPDATE SET
                role          = excluded.role,
                language      = excluded.language,
                display_name  = excluded.display_name,
                expires_at    = excluded.expires_at,
                last_activity = excluded.last_activity
            """,
            (telegram_id, role, language, display_name, expires, now),
        )
        return Session(telegram_id=telegram_id, role=role, language=language,
                       expires_at=expires, last_activity=now, display_name=display_name)

    async def update_language(self, telegram_id: int, language: str) -> None:
        await self.db.execute("UPDATE sessions SET language = ? WHERE telegram_id = ?", (language, telegram_id))

    async def touch(self, telegram_id: int) -> None:
        """Refresh last_activity and extend expiry on every interaction."""
        await self.db.execute(
            """
            UPDATE sessions
            SET last_activity = ?, expires_at = ?
            WHERE telegram_id = ?
            """,
            (now_str(), session_expiry(SESSION_TTL_HOURS), telegram_id),
        )

    async def delete(self, telegram_id: int) -> None:
        await self.db.execute("DELETE FROM sessions WHERE telegram_id = ?", (telegram_id,))

    async def is_valid(self, telegram_id: int) -> tuple[bool, str | None, str]:
        """Returns (is_valid, role | None, language)."""
        session = await self.get(telegram_id)
        if not session:
            return False, None, "ru"
        if is_expired(session.expires_at):
            await self.delete(telegram_id)
            return False, None, "ru"
        await self.touch(telegram_id)
        return True, session.role, session.language

    async def get_display_name(self, telegram_id: int) -> str | None:
        session = await self.get(telegram_id)
        return session.display_name if session else None
