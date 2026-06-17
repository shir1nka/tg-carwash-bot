"""
services/employee_service.py — business logic for employee management
"""
from repositories.employee_repo import employee_repo
from entities.models import Employee

async def add_employee(telegram_id: int, name: str) -> int | None:
    """Adds an employee. Returns new employee ID, or None if already exists."""
    if await employee_repo.exists(telegram_id):
        return None
    return await employee_repo.add(telegram_id, name)

async def get_all_employees_with_workload() -> list[dict]:
    """Returns employees with their active in_progress orders count."""
    employees = await employee_repo.get_all_active()
    result = []
    for emp in employees:
        active_count = await employee_repo.get_active_order_count(emp.id)
        result.append({
            "employee": emp,
            "active_orders": active_count
        })
    return result

async def remove_employee(employee_id: int) -> None:
    await employee_repo.deactivate(employee_id)
