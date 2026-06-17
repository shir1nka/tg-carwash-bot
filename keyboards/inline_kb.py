"""
keyboards/inline_kb.py — Inline keyboards for modern UI/UX
"""
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from typing import List, Optional
from entities.models import CarType
from utils.i18n import t
from utils.helpers import format_price


def vehicle_type_menu(lang: str, car_types: list[CarType]) -> InlineKeyboardMarkup:
    """Vehicle type selection with emojis"""
    b = InlineKeyboardBuilder()
    for ct in car_types:
        name = ct.name_ru if lang == "ru" else ct.name_uz
        b.button(text=f"{name} {ct.icon}", callback_data=f"vtype:{ct.slug}")
    b.button(text=t(lang, "btn_cancel"), callback_data="cancel:order")
    b.adjust(1)
    return b.as_markup()


def services_selection_menu(lang: str, services: list, selected_ids: list = None) -> InlineKeyboardMarkup:
    """Multi-select service menu with checkmarks"""
    b = InlineKeyboardBuilder()
    selected_ids = selected_ids or []
    
    for srv in services:
        check = "✅ " if srv.id in selected_ids else "⬜ "
        b.button(
            text=f"{check}{srv.name}",
            callback_data=f"srv_toggle:{srv.id}"
        )
    
    b.button(text=t(lang, "btn_next"), callback_data="srv:done")
    b.button(text=t(lang, "btn_back"), callback_data="back:services")
    b.adjust(1)
    return b.as_markup()


def employee_selection_menu(lang: str, employees: list, page: int = 0) -> InlineKeyboardMarkup:
    """Employee selection with pagination"""
    b = InlineKeyboardBuilder()
    per_page = 5
    total_pages = (len(employees) + per_page - 1) // per_page
    start = page * per_page
    end = start + per_page
    page_employees = employees[start:end]
    
    for emp in page_employees:
        status = "🔴" if hasattr(emp, 'active_orders') and emp.active_orders > 0 else "🟢"
        b.button(
            text=f"{status} {emp.name}",
            callback_data=f"emp:{emp.id}"
        )
    
    # Pagination
    nav_buttons = []
    if page > 0:
        nav_buttons.append(InlineKeyboardButton(text="◀️", callback_data=f"emp_page:{page-1}"))
    nav_buttons.append(InlineKeyboardButton(text=f"{page+1}/{total_pages}", callback_data="noop"))
    if page < total_pages - 1:
        nav_buttons.append(InlineKeyboardButton(text="▶️", callback_data=f"emp_page:{page+1}"))
    
    if nav_buttons:
        b.row(*nav_buttons)
    
    b.button(text=t(lang, "btn_back"), callback_data="back:employee")
    b.adjust(1)
    return b.as_markup()


def attendance_menu(lang: str, employees: list) -> InlineKeyboardMarkup:
    """Attendance management with inline check-in/out buttons"""
    b = InlineKeyboardBuilder()
    
    for emp in employees:
        # Status emoji based on current state
        status = emp.get('status', 'unknown')
        if status == 'checked_in':
            emoji = "🟢"
            action_text = t(lang, "btn_check_out")
            action_callback = f"att_out:{emp['id']}"
        elif status == 'checked_out':
            emoji = "✅"
            action_text = "—"
            action_callback = "noop"
        elif status == 'absent':
            emoji = "❌"
            action_text = t(lang, "btn_check_in")
            action_callback = f"att_in:{emp['id']}"
        else:
            emoji = "⚪"
            action_text = t(lang, "btn_check_in")
            action_callback = f"att_in:{emp['id']}"
        
        b.button(text=f"{emoji} {emp['name']}", callback_data=action_callback)
    
    b.button(text=t(lang, "btn_history_short"), callback_data="att_history")
    b.adjust(1)
    return b.as_markup()


def employee_management_menu(lang: str) -> InlineKeyboardMarkup:
    """Employee list with add/remove actions"""
    b = InlineKeyboardBuilder()
    b.button(text=t(lang, "btn_add_employee"), callback_data="emp_action:add")
    b.button(text=t(lang, "btn_refresh"), callback_data="emp_action:refresh")
    b.adjust(1)
    return b.as_markup()


def confirm_delete_menu(lang: str, entity_type: str, entity_id: int, name: str) -> InlineKeyboardMarkup:
    """Confirmation dialog for deletion"""
    b = InlineKeyboardBuilder()
    b.button(text=f"❌ {t(lang, 'btn_confirm_delete')} {name}", callback_data=f"del_confirm:{entity_type}:{entity_id}")
    b.button(text=t(lang, "btn_cancel"), callback_data="del_cancel")
    b.adjust(1)
    return b.as_markup()


def service_card_menu(lang: str, service_id: int) -> InlineKeyboardMarkup:
    """Service action buttons (edit, delete)"""
    b = InlineKeyboardBuilder()
    b.button(text=t(lang, "btn_delete"), callback_data=f"srv_del:{service_id}")
    b.button(text=t(lang, "btn_back"), callback_data="srv_back")
    b.adjust(2)
    return b.as_markup()


def shift_action_menu(lang: str, is_open: bool) -> InlineKeyboardMarkup:
    """Shift open/close actions"""
    b = InlineKeyboardBuilder()
    if is_open:
        b.button(text=f"🔴 {t(lang, 'btn_shift_close')}", callback_data="shift:close")
    else:
        b.button(text=f"🟢 {t(lang, 'btn_shift_open')}", callback_data="shift:open")
    b.adjust(1)
    return b.as_markup()


def order_action_menu(lang: str, order_id: int) -> InlineKeyboardMarkup:
    """Order completion actions for a single order"""
    b = InlineKeyboardBuilder()
    b.button(text=f"✅ {t(lang, 'btn_finish_job')}", callback_data=f"order_finish:{order_id}")
    b.button(text=t(lang, "btn_back_to_orders"), callback_data="orders:back")
    b.adjust(1)
    return b.as_markup()



def report_date_menu(lang: str) -> InlineKeyboardMarkup:
    """Quick date range selection for reports"""
    b = InlineKeyboardBuilder()
    b.button(text=t(lang, "report_today"), callback_data="report:today")
    b.button(text=t(lang, "report_yesterday"), callback_data="report:yesterday")
    b.button(text=t(lang, "report_week"), callback_data="report:week")
    b.button(text=t(lang, "report_month"), callback_data="report:month")
    b.button(text=t(lang, "report_custom"), callback_data="report:custom")
    b.button(text=t(lang, "btn_cancel"), callback_data="report:cancel")
    b.adjust(2, 2, 2)
    return b.as_markup()


def navigation_menu(lang: str, back_callback: str = "back:main") -> InlineKeyboardMarkup:
    """Standard navigation (back button)"""
    b = InlineKeyboardBuilder()
    b.button(text=t(lang, "btn_back"), callback_data=back_callback)
    return b.as_markup()


def empty_callback() -> InlineKeyboardMarkup:
    """Empty keyboard for when no interaction is needed"""
    return InlineKeyboardBuilder().as_markup()
