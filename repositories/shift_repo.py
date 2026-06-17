"""
repositories/shift_repo.py — cash register / shifts

Multi-tenant: accepts a Database instance for the specific tenant.
"""
from typing import Optional
from db.database import Database, db
from entities.models import Shift
from utils.helpers import now_str


def _row_to_shift(row) -> Shift:
    return Shift(
        id=row["id"],
        opened_at=row["opened_at"],
        closed_at=row["closed_at"],
        total_cash=row["total_cash"],
        total_card=row["total_card"],
        total_transfer=row["total_transfer"],
        is_open=bool(row["is_open"]),
    )


class ShiftRepository:

    def __init__(self, database: Database | None = None):
        self.db = database or db

    async def open(self) -> int:
        return await self.db.lastrowid(
            """
            INSERT INTO shifts (opened_at, is_open, total_cash, total_card, total_transfer)
            VALUES (?, 1, 0.0, 0.0, 0.0)
            """,
            (now_str(),),
        )

    async def close(self, shift_id: int) -> None:
        await self.db.execute(
            "UPDATE shifts SET is_open = 0, closed_at = ? WHERE id = ?",
            (now_str(), shift_id),
        )

    async def get_open(self) -> Optional[Shift]:
        row = await self.db.fetchone("SELECT * FROM shifts WHERE is_open = 1 ORDER BY id DESC LIMIT 1")
        return _row_to_shift(row) if row else None

    async def get_by_id(self, shift_id: int) -> Optional[Shift]:
        row = await self.db.fetchone("SELECT * FROM shifts WHERE id = ?", (shift_id,))
        return _row_to_shift(row) if row else None

    async def add_payment(self, shift_id: int, payment_type: str, amount: float) -> None:
        """Accumulate payment into the shift total by payment type."""
        col = {"cash": "total_cash", "card": "total_card", "transfer": "total_transfer"}.get(payment_type, "total_cash")
        await self.db.execute(
            f"UPDATE shifts SET {col} = {col} + ? WHERE id = ?",
            (amount, shift_id),
        )

    async def get_all(self) -> list[Shift]:
        rows = await self.db.fetchall("SELECT * FROM shifts ORDER BY id DESC")
        return [_row_to_shift(r) for r in rows]


shift_repo = ShiftRepository()
