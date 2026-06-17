"""handlers/admin/employees.py — Employee management with reply submenu"""
from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext

from services.employee_service import get_all_employees_with_workload, add_employee, remove_employee
from repositories.employee_repo import employee_repo
from keyboards.reply_kb import (
    head_reply_menu,
    manager_reply_menu,
    employee_submenu,
    employee_list_reply_menu,
    confirm_reply_menu,
    cancel_reply_menu,
)
from utils.i18n import t
from utils.helpers import format_price
from utils.message_cleaner import answer_and_delete_prev
from constants.enums import Role
from states.admin_states import AddEmployeeState, RenameEmployeeState, DeleteEmployeeState

router = Router()

CANCEL_BUTTONS = {t("ru", "btn_cancel"), t("uz", "btn_cancel")}


def _check_access(role: str | None) -> bool:
    return role in (Role.HEAD, Role.MANAGER)


def _get_menu(lang: str, role: str | None):
    if role == Role.MANAGER:
        return manager_reply_menu(lang)
    return head_reply_menu(lang)


def _is_cancel(text: str) -> bool:
    return text.strip().lower() in CANCEL_BUTTONS


# ============================================================================
# Main submenu entry
# ============================================================================

@router.message(StateFilter(None), F.text.in_(["👥 Сотрудники", "👥 Xodimlar"]))
async def employees_menu(message: Message, lang: str = "ru", role: str | None = None):
    """Show employee submenu"""
    if not _check_access(role):
        await message.answer(t(lang, "access_denied"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return

    try:
        await message.delete()
    except Exception:
        pass
    
    await message.answer(
        t(lang, "emp_submenu_title"),
        reply_markup=employee_submenu(lang),
        parse_mode="HTML"
    )


@router.message(F.text.in_(["⬅️ Назад", "⬅️ Orqaga"]))
async def back_to_main(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None):
    """Return to main menu from submenu"""
    try:
        await message.delete()
    except Exception:
        pass
    await state.clear()
    await answer_and_delete_prev(message.bot, state, message,t(lang, "manager_action_cancelled"), reply_markup=_get_menu(lang, role))


# ============================================================================
# List employees
# ============================================================================

@router.message(StateFilter(None), F.text.in_(["📋 Список", "📋 Ro'yxat"]))
async def list_employees(message: Message, lang: str = "ru", role: str | None = None):
    """Show list of all employees with statistics"""
    if not _check_access(role):
        await message.answer(t(lang, "access_denied"), reply_markup=_get_menu(lang, role))
        return

    emp_list = await get_all_employees_with_workload()
    if not emp_list:
        await message.answer(t(lang, "employees_empty"), reply_markup=employee_submenu(lang))
        return

    text = t(lang, "employees_list", list="")
    for item in emp_list:
        e = item["employee"]
        act = item["active_orders"]
        status = t(lang, "emp_busy", cnt=act) if act > 0 else t(lang, "emp_free")
        text += t(lang, "emp_info", name=e.name,
                  orders=e.total_orders, revenue=format_price(e.total_revenue),
                  dur=round(e.avg_duration_min, 1), status=status)

    try:
        await message.delete()
    except Exception:
        pass
    await message.answer(text, reply_markup=employee_submenu(lang), parse_mode="HTML")


# ============================================================================
# Add employee — with confirmation
# ============================================================================

@router.message(StateFilter(None), F.text.in_(["➕ Добавить", "➕ Qo'shish"]))
async def add_employee_start(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None):
    """Start add employee flow"""
    if not _check_access(role):
        await answer_and_delete_prev(message.bot, state, message,t(lang, "access_denied"), reply_markup=_get_menu(lang, role))
        return

    try:
        await message.delete()
    except Exception:
        pass
    
    await state.set_state(AddEmployeeState.waiting_name)
    await answer_and_delete_prev(message.bot, state, message,t(lang, "ask_emp_name"), reply_markup=cancel_reply_menu(lang))


@router.message(AddEmployeeState.waiting_name)
async def process_add_employee_name(message: Message, state: FSMContext, lang: str = "ru"):
    """Receive name and ask for confirmation"""
    name = message.text.strip()
    if _is_cancel(name):
        try:
            await message.delete()
        except Exception:
            pass
        await state.clear()
        await answer_and_delete_prev(message.bot, state, message,t(lang, "manager_action_cancelled"), reply_markup=employee_submenu(lang))
        return

    if not name or len(name) < 2:
        try:
            await message.delete()
        except Exception:
            pass
        await answer_and_delete_prev(message.bot, state, message,t(lang, "invalid_name"), reply_markup=cancel_reply_menu(lang))
        return

    try:
        await message.delete()
    except Exception:
        pass
    await state.update_data(emp_name=name)
    await state.set_state(AddEmployeeState.waiting_confirm)
    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "emp_confirm_add", name=name),
        reply_markup=confirm_reply_menu(lang),
        parse_mode="HTML"
    )


@router.message(AddEmployeeState.waiting_confirm)
async def process_add_employee_confirm(message: Message, state: FSMContext, lang: str = "ru"):
    """Confirm and add employee"""
    text = message.text.strip().lower()
    yes_labels = ["✅ да", "✅ ha", "да", "ha"]
    no_labels = ["❌ нет", "❌ yo'q", "нет", "yo'q"]

    if any(text.startswith(y) for y in yes_labels):
        data = await state.get_data()
        name = data.get("emp_name", "")

        import random
        tid = -random.randint(100000, 999999)
        emp_id = await add_employee(tid, name)
        if not emp_id:
            tid = -random.randint(100000, 999999)
            emp_id = await add_employee(tid, name)

        try:
            await message.delete()
        except Exception:
            pass
        await state.clear()
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "emp_added", name=name),
            reply_markup=employee_submenu(lang),
            parse_mode="HTML"
        )

    elif any(text.startswith(n) for n in no_labels):
        try:
            await message.delete()
        except Exception:
            pass
        await state.clear()
        await answer_and_delete_prev(message.bot, state, message,t(lang, "emp_add_cancelled"), reply_markup=employee_submenu(lang))

    else:
        try:
            await message.delete()
        except Exception:
            pass
        await answer_and_delete_prev(message.bot, state, message,t(lang, "invalid_choice"), reply_markup=confirm_reply_menu(lang))


# ============================================================================
# Rename employee — select from reply list
# ============================================================================

@router.message(StateFilter(None), F.text.in_(["✏️ Изменить имя", "✏️ Ism o'zgartirish"]))
async def rename_employee_start(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None):
    """Show employee list as reply buttons for renaming"""
    if not _check_access(role):
        await answer_and_delete_prev(message.bot, state, message,t(lang, "access_denied"), reply_markup=_get_menu(lang, role))
        return

    employees = await employee_repo.get_all_active()
    if not employees:
        await answer_and_delete_prev(message.bot, state, message,t(lang, "employees_empty"), reply_markup=employee_submenu(lang))
        return

    try:
        await message.delete()
    except Exception:
        pass
    await state.set_state(RenameEmployeeState.waiting_select)
    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "ask_emp_select_rename"),
        reply_markup=employee_list_reply_menu(lang, employees)
    )


@router.message(RenameEmployeeState.waiting_select)
async def process_rename_select(message: Message, state: FSMContext, lang: str = "ru"):
    """Find employee by name from button text and ask for new name"""
    text = message.text.strip()
    if text in ["⬅️ Назад", "⬅️ Orqaga"]:
        try:
            await message.delete()
        except Exception:
            pass
        await state.clear()
        await answer_and_delete_prev(message.bot, state, message,t(lang, "manager_action_cancelled"), reply_markup=employee_submenu(lang))
        return

    employees = await employee_repo.get_all_active()
    emp = next((e for e in employees if e.name == text), None)
    if not emp:
        await answer_and_delete_prev(message.bot, state, message,t(lang, "emp_not_found"), reply_markup=employee_submenu(lang))
        await state.clear()
        return

    try:
        await message.delete()
    except Exception:
        pass
    await state.update_data(emp_id=emp.id, old_name=emp.name)
    await state.set_state(RenameEmployeeState.waiting_name)
    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "ask_emp_new_name", current=emp.name),
        reply_markup=cancel_reply_menu(lang)
    )


@router.message(RenameEmployeeState.waiting_name)
async def process_rename_name(message: Message, state: FSMContext, lang: str = "ru"):
    """Process new name and rename employee"""
    name = message.text.strip()
    if _is_cancel(name):
        try:
            await message.delete()
        except Exception:
            pass
        await state.clear()
        await answer_and_delete_prev(message.bot, state, message,t(lang, "manager_action_cancelled"), reply_markup=employee_submenu(lang))
        return

    if not name or len(name) < 2:
        try:
            await message.delete()
        except Exception:
            pass
        await answer_and_delete_prev(message.bot, state, message,t(lang, "invalid_name"), reply_markup=cancel_reply_menu(lang))
        return

    data = await state.get_data()
    emp_id = data.get("emp_id")
    await employee_repo.update_name(emp_id, name)
    await state.clear()
    try:
        await message.delete()
    except Exception:
        pass
    await answer_and_delete_prev(message.bot, state, message,t(lang, "emp_renamed", name=name), reply_markup=employee_submenu(lang))


# ============================================================================
# Delete employee — select from reply list
# ============================================================================

@router.message(StateFilter(None), F.text.in_(["🗑 Удалить", "🗑 O'chirish"]))
async def delete_employee_start(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None):
    """Show employee list as reply buttons for deletion"""
    if not _check_access(role):
        await answer_and_delete_prev(message.bot, state, message,t(lang, "access_denied"), reply_markup=_get_menu(lang, role))
        return

    employees = await employee_repo.get_all_active()
    if not employees:
        await answer_and_delete_prev(message.bot, state, message,t(lang, "employees_empty"), reply_markup=employee_submenu(lang))
        return

    try:
        await message.delete()
    except Exception:
        pass
    await state.set_state(DeleteEmployeeState.waiting_select)
    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "ask_emp_select_delete"),
        reply_markup=employee_list_reply_menu(lang, employees)
    )


@router.message(DeleteEmployeeState.waiting_select)
async def process_delete_select(message: Message, state: FSMContext, lang: str = "ru"):
    """Find employee by name from button text and delete"""
    text = message.text.strip()
    if text in ["⬅️ Назад", "⬅️ Orqaga"]:
        try:
            await message.delete()
        except Exception:
            pass
        await state.clear()
        await answer_and_delete_prev(message.bot, state, message,t(lang, "manager_action_cancelled"), reply_markup=employee_submenu(lang))
        return

    employees = await employee_repo.get_all_active()
    emp = next((e for e in employees if e.name == text), None)
    if not emp:
        await answer_and_delete_prev(message.bot, state, message,t(lang, "emp_not_found"), reply_markup=employee_submenu(lang))
        await state.clear()
        return

    success = await remove_employee(emp.id)
    if success:
        try:
            await message.delete()
        except Exception:
            pass
        await state.clear()
        await answer_and_delete_prev(message.bot, state, message,t(lang, "emp_deleted", name=emp.name), reply_markup=employee_submenu(lang), parse_mode="HTML")
    else:
        await answer_and_delete_prev(message.bot, state, message,t(lang, "emp_delete_error", name=emp.name), reply_markup=employee_submenu(lang), parse_mode="HTML")
        await state.clear()
