"""
repositories/employee_repo.py — all DB operations for employees
"""
from typing import Optional
from db.database import db
from entities.models import Employee
from utils.helpers import now_str


def _row_to_employee(row) -> Employee:
    return Employee(
        id=row["id"],
        telegram_id=row["telegram_id"],
        name=row["name"],
        is_active=bool(row["is_active"]),
        total_orders=row["total_orders"],
        total_revenue=row["total_revenue"],
        avg_duration_min=row["avg_duration_min"],
        created_at=row["created_at"],
    )


class EmployeeRepository:

    async def add(self, telegram_id: int, name: str) -> int:
        return await db.lastrowid(
            """
            INSERT INTO employees (telegram_id, name, is_active, total_orders,
                                   total_revenue, avg_duration_min, created_at)
            VALUES (?, ?, 1, 0, 0.0, 0.0, ?)
            """,
            (telegram_id, name, now_str()),
        )

    async def get_by_id(self, employee_id: int) -> Optional[Employee]:
        row = await db.fetchone(
            "SELECT * FROM employees WHERE id = ?", (employee_id,)
        )
        return _row_to_employee(row) if row else None

    async def get_by_telegram_id(self, telegram_id: int) -> Optional[Employee]:
        row = await db.fetchone(
            "SELECT * FROM employees WHERE telegram_id = ? AND is_active = 1",
            (telegram_id,),
        )
        return _row_to_employee(row) if row else None

    async def get_all_active(self) -> list[Employee]:
        rows = await db.fetchall(
            "SELECT * FROM employees WHERE is_active = 1 ORDER BY total_orders DESC"
        )
        return [_row_to_employee(r) for r in rows]

    async def deactivate(self, employee_id: int) -> None:
        await db.execute(
            "UPDATE employees SET is_active = 0 WHERE id = ?", (employee_id,)
        )

    async def update_name(self, employee_id: int, name: str) -> None:
        await db.execute(
            "UPDATE employees SET name = ? WHERE id = ?", (name, employee_id)
        )

    async def update_stats(
        self, employee_id: int, revenue: float, duration_min: float
    ) -> None:
        """Called after order completion — update rating metrics."""
        await db.execute(
            """
            UPDATE employees
            SET total_orders    = total_orders + 1,
                total_revenue   = total_revenue + ?,
                avg_duration_min = CASE
                    WHEN total_orders = 0 THEN ?
                    ELSE (avg_duration_min * total_orders + ?) / (total_orders + 1)
                END
            WHERE id = ?
            """,
            (revenue, duration_min, duration_min, employee_id),
        )

    async def get_active_order_count(self, employee_id: int) -> int:
        """Number of in_progress orders — used for workload tracking."""
        row = await db.fetchone(
            "SELECT COUNT(*) as cnt FROM orders WHERE employee_id = ? AND status = 'in_progress'",
            (employee_id,),
        )
        return row["cnt"] if row else 0

    async def exists(self, telegram_id: int) -> bool:
        row = await db.fetchone(
            "SELECT id FROM employees WHERE telegram_id = ? AND is_active = 1",
            (telegram_id,),
        )
        return row is not None


employee_repo = EmployeeRepository()
