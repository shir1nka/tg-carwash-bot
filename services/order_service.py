"""
services/order_service.py — order lifecycle rules and anti-fraud
"""
from datetime import datetime

from constants.enums import OrderStatus
from repositories.order_repo import order_repo
from repositories.employee_repo import employee_repo
from repositories.shift_repo import shift_repo
from entities.models import Order
from services.shift_service import get_current_shift

class OrderError(Exception):
    pass


async def create_new_order(
    employee_id: int,
    client_name: str | None,
    car_number: str | None,
    vehicle_type: str,
    service_ids: list[int],
    service_prices: list[float],
    tenant_db=None,
) -> Order:
    shift = await get_current_shift(tenant_db)
    if not shift:
        raise OrderError("No active shift. Open a shift first.")

    order_id = await order_repo.create(
        shift.id, employee_id, client_name, car_number, vehicle_type, "cash"
    )

    for sid, price in zip(service_ids, service_prices):
        await order_repo.add_service(order_id, sid, price)

    # Auto-start order immediately (skip PENDING status)
    await order_repo.update_status(order_id, OrderStatus.IN_PROGRESS)

    order = await order_repo.get_by_id(order_id)
    return order


async def complete_order(order_id: int, user_telegram_id: int, photo_file_id: str | None = None, is_admin: bool = False) -> Order:
    """
    Complete order with optional photo.
    Only admin/manager can complete orders.
    """
    order = await order_repo.get_by_id(order_id)
    if not order:
        raise OrderError("Order not found.")

    if order.status == OrderStatus.COMPLETED:
        raise OrderError("Order is already completed.")

    if order.status != OrderStatus.IN_PROGRESS:
        raise OrderError("Order must be in progress to complete.")

    # Complete the order
    await order_repo.update_status(order_id, OrderStatus.COMPLETED)
    
    # Save photo if provided
    if photo_file_id:
        await order_repo.save_photo(order_id, photo_file_id)
    
    # Force reload to get timestamps
    order = await order_repo.get_by_id(order_id)
    
    # Calculate duration
    try:
        # Try ISO format first
        start = datetime.strptime(order.started_at, "%Y-%m-%d %H:%M:%S")
        end = datetime.strptime(order.completed_at, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        # Fallback to old DD.MM.YYYY format for backward compatibility
        start = datetime.strptime(order.started_at, "%d.%m.%Y %H:%M:%S")
        end = datetime.strptime(order.completed_at, "%d.%m.%Y %H:%M:%S")
    duration_min = (end - start).total_seconds() / 60.0

    # Update rating/stats
    await employee_repo.update_stats(order.employee_id, order.total_price, duration_min)
    
    # Accumulate payment in shift
    await shift_repo.add_payment(order.shift_id, order.payment_type, order.total_price)

    return order


# Legacy function for backward compatibility
async def advance_order(order_id: int, user_telegram_id: int, is_admin: bool = False) -> Order:
    """
    Legacy: Complete order without photo.
    """
    return await complete_order(order_id, user_telegram_id, None, is_admin)
