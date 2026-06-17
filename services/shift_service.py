"""
services/shift_service.py — business logic for cash register shifts

Multi-tenant: accepts tenant_db parameter for tenant-specific operations.
"""
from typing import Optional
from db.database import Database
from entities.models import Shift
from repositories.shift_repo import ShiftRepository


async def open_shift(tenant_db: Database) -> Shift:
    """Checks if a shift is already open, if not, opens one."""
    repo = ShiftRepository(tenant_db)
    current = await repo.get_open()
    if current:
        return current
    shift_id = await repo.open()
    shift = await repo.get_by_id(shift_id)
    return shift


async def close_shift(tenant_db: Database) -> tuple[bool, str]:
    """Closes current active shift if one exists.
    Returns (success, message) tuple."""
    from repositories.order_repo import OrderRepository
    from utils.helpers import now_str

    repo = ShiftRepository(tenant_db)
    current = await repo.get_open()
    if not current:
        return False, "Нет открытой смены"

    # Check for active orders
    order_repo = OrderRepository(tenant_db)
    active_orders_count = await order_repo.get_active_orders_count()
    if active_orders_count > 0:
        return False, f"Нельзя закрыть смену! Есть {active_orders_count} активных заказов в работе"

    # Auto checkout all employees who are currently checked in
    now = now_str()
    await tenant_db.execute(
        """
        UPDATE shift_attendance
        SET check_out = ?,
            status = 'present',
            updated_at = ?
        WHERE shift_id = ? AND check_in IS NOT NULL AND check_out IS NULL
        """,
        (now, now, current.id)
    )

    # Auto-mark all unmarked employees as absent
    await tenant_db.execute(
        """
        UPDATE shift_attendance
        SET status = 'absent',
            updated_at = ?
        WHERE shift_id = ? AND status = 'unknown' AND check_in IS NULL
        """,
        (now, current.id)
    )

    await repo.close(current.id)
    return True, "Смена успешно закрыта"


async def get_current_shift(tenant_db: Database) -> Shift | None:
    repo = ShiftRepository(tenant_db)
    return await repo.get_open()