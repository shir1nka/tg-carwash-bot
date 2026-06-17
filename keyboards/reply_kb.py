"""
keyboards/reply_kb.py — Persistent Reply Keyboards for bottom menu UI
"""
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from entities.models import CarType
from utils.i18n import t

def discount_reply_menu(lang: str):
    """Discount selection menu for order creation."""
    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "discount_skip"))
    b.button(text="10%")
    b.button(text="25%")
    b.button(text="50%")
    b.button(text="100%")
    b.button(text=t(lang, "btn_back"))
    b.button(text=t(lang, "btn_cancel"))
    b.adjust(1, 2, 2, 2)
    return b.as_markup(resize_keyboard=True)




def saas_admin_reply_menu(lang: str) -> ReplyKeyboardMarkup:
    """Menu for SAAS Admin (you) — manage all carwashes"""
    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "saas_menu_car_list"))
    b.button(text=t(lang, "saas_menu_create_carwash"))
    b.button(text=t(lang, "saas_menu_switch"))
    b.button(text=t(lang, "saas_menu_invite"))
    b.button(text=t(lang, "menu_logout"))

    b.adjust(1, 1, 1, 1, 1)
    return b.as_markup(resize_keyboard=True)


def head_reply_menu(lang: str, tenant_count: int = 1) -> ReplyKeyboardMarkup:
    """Menu for HEAD (Глава) - strategic overview and management"""
    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "menu_services"))
    b.button(text=t(lang, "menu_car_types"))
    b.button(text=t(lang, "menu_expenses"))
    b.button(text=t(lang, "menu_report"))
    b.button(text=t(lang, "menu_managers"))
    if tenant_count > 1:
        b.button(text=t(lang, "menu_switch_tenant"))
        b.button(text=t(lang, "menu_compare_tenants"))
    b.button(text=t(lang, "menu_language"))
    b.button(text=t(lang, "menu_logout"))
    if tenant_count > 1:
        b.adjust(2, 2, 2)
    else:
        b.adjust(2, 2, 1)
    return b.as_markup(resize_keyboard=True)


def manager_reply_menu(lang: str, tenant_count: int = 1) -> ReplyKeyboardMarkup:
    """Manager menu - can manage employees, orders, shift"""
    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "menu_employees"))
    b.button(text=t(lang, "menu_create_order"))
    b.button(text=t(lang, "edit_order"))
    b.button(text=t(lang, "menu_view_orders"))
    b.button(text=t(lang, "menu_expenses"))
    b.button(text=t(lang, "menu_attendance"))
    b.button(text=t(lang, "menu_shift"))
    if tenant_count > 1:
        b.button(text=t(lang, "menu_switch_tenant"))
    b.button(text=t(lang, "menu_language"))
    b.button(text=t(lang, "menu_logout"))
    if tenant_count > 1:
        b.adjust(2, 2, 2, 2, 2)
    else:
        b.adjust(2, 2, 2, 1, 2)
    return b.as_markup(resize_keyboard=True)


def expenses_reply_menu(lang: str) -> ReplyKeyboardMarkup:
    """Expense actions menu."""
    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "expenses_add"))
    b.button(text=t(lang, "expenses_list"))
    b.button(text=t(lang, "btn_main_menu"))
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)


def attendance_action_menu(lang: str) -> ReplyKeyboardMarkup:
    """Shift attendance actions."""
    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "att_action_in"))
    b.button(text=t(lang, "att_action_out"))
    b.button(text=t(lang, "att_action_absent"))
    b.button(text=t(lang, "att_action_edit"))
    b.button(text=t(lang, "btn_undo_attendance"))
    b.button(text=t(lang, "btn_main_menu"))
    b.adjust(2, 2, 1, 1)
    return b.as_markup(resize_keyboard=True)


def attendance_employee_menu(lang: str, employees: list, records: dict[int, dict],
                             show_mass: bool = False) -> ReplyKeyboardMarkup:
    """Employee buttons with compact attendance status."""
    b = ReplyKeyboardBuilder()
    for emp in employees:
        rec = records.get(emp.id, {})
        status = rec.get("status")
        check_in = rec.get("check_in")
        check_out = rec.get("check_out")
        icon = "⚪"
        if status == "absent":
            icon = "❌"
        elif check_out:
            icon = "🏁"
        elif check_in:
            icon = "✅"
        b.button(text=f"{icon} {emp.name}")
    if show_mass:
        b.button(text=t(lang, "att_mark_all_in"))
        b.button(text=t(lang, "att_mark_all_out"))
        b.button(text=t(lang, "att_mark_all_absent"))
        b.button(text=t(lang, "btn_ready"))
    b.button(text=t(lang, "btn_back"))
    b.button(text=t(lang, "btn_main_menu"))
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)


def lang_reply_menu() -> ReplyKeyboardMarkup:
    b = ReplyKeyboardBuilder()
    b.button(text="🇺🇿 O'zbek tili")
    b.button(text="🇷🇺 Русский язык")
    b.adjust(2)
    return b.as_markup(resize_keyboard=True)


def employee_submenu(lang: str) -> ReplyKeyboardMarkup:
    """Submenu for employee management"""
    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "menu_emp_list"))
    b.button(text=t(lang, "menu_emp_add"))
    b.button(text=t(lang, "menu_emp_rename"))
    b.button(text=t(lang, "menu_emp_delete"))
    b.button(text=t(lang, "menu_emp_back"))
    b.adjust(2, 2, 1)
    return b.as_markup(resize_keyboard=True)


def employee_list_reply_menu(lang: str, employees: list) -> ReplyKeyboardMarkup:
    """Dynamic reply keyboard with employee names + back button"""
    b = ReplyKeyboardBuilder()
    for emp in employees:
        b.button(text=emp.name)
    b.button(text=t(lang, "menu_emp_back"))
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)


def shift_action_reply_menu(lang: str, is_open: bool) -> ReplyKeyboardMarkup:
    """Shift actions as reply buttons."""
    b = ReplyKeyboardBuilder()
    if is_open:
        b.button(text=t(lang, "btn_shift_close"))
    else:
        b.button(text=t(lang, "btn_shift_open"))
    b.button(text=t(lang, "btn_main_menu"))
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)


def _car_type_button_text(ct: CarType, lang: str) -> str:
    return f"{ct.icon} {ct.name_ru if lang == 'ru' else ct.name_uz}"

def order_vehicle_type_menu(lang: str, car_types: list[CarType]) -> ReplyKeyboardMarkup:
    """Vehicle type selection for order creation."""
    b = ReplyKeyboardBuilder()
    for ct in car_types:
        b.button(text=_car_type_button_text(ct, lang))
    b.button(text=f" {t(lang, 'btn_cancel')}")
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)


def order_services_menu(lang: str, services: list, selected_ids: list[int], vehicle_type: str) -> ReplyKeyboardMarkup:
    """Service multi-select menu for order creation."""
    selected = set(selected_ids)
    b = ReplyKeyboardBuilder()
    for service in services:
        mark = "✅" if service.id in selected else "▫️"
        price = service.prices.get(vehicle_type, 0)
        b.button(text=f"{mark} {service.name} - {int(price):,}".replace(",", " "))
    b.button(text=t(lang, "btn_next"))
    b.button(text=t(lang, "btn_cancel"))
    b.button(text=t(lang, "btn_back"))
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)


def order_employee_menu(lang: str, employees: list, busy_counts: dict[int, int]) -> ReplyKeyboardMarkup:
    """Employee selection menu for order creation."""
    b = ReplyKeyboardBuilder()
    for employee in employees:
        busy = busy_counts.get(employee.id, 0)
        prefix = "🔴" if busy else "🟢"
        suffix = f" ({busy})" if busy else ""
        b.button(text=f"{prefix} {employee.name}{suffix}")
    b.button(text=t(lang, "btn_cancel"))
    b.button(text=t(lang, "btn_back"))
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)


def active_orders_reply_menu(lang: str, orders: list, car_type_map: dict[str, CarType] | None = None) -> ReplyKeyboardMarkup:
    """Active order completion buttons."""
    b = ReplyKeyboardBuilder()
    for order in orders:
        employee_name = (order.employee_name or t(lang, "not_assigned"))[:12]
        if order.vehicle_type and car_type_map and order.vehicle_type in car_type_map:
            ct = car_type_map[order.vehicle_type]
            vehicle_label = ct.name_ru if lang == "ru" else ct.name_uz
        else:
            vehicle_label = order.vehicle_type or f"#{order.id}"
        car_label = order.car_number or vehicle_label
        b.button(text=f"🚗 {car_label} • #{order.id} • {employee_name}")
    b.button(text=t(lang, "btn_main_menu"))
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)


def confirm_reply_menu(lang: str) -> ReplyKeyboardMarkup:
    """Yes/No confirmation reply keyboard"""
    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "btn_yes"))
    b.button(text=t(lang, "btn_no"))
    b.adjust(2)
    return b.as_markup(resize_keyboard=True)


def cancel_reply_menu(lang: str) -> ReplyKeyboardMarkup:
    """Single cancel button for text input flows"""
    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "btn_cancel"))
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)


def role_selection_menu(lang: str = "ru") -> ReplyKeyboardMarkup:
    """Menu for choosing role during login"""
    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "role_head"))
    b.button(text=t(lang, "role_manager"))
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)


def login_password_menu(lang: str) -> ReplyKeyboardMarkup:
    """Reply buttons shown during password entry (cancel only)."""
    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "btn_cancel"))
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)


def login_retry_menu(lang: str) -> ReplyKeyboardMarkup:
    """Reply buttons for wrong credentials (retry or cancel)."""
    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "btn_try_again"))
    b.button(text=t(lang, "btn_cancel"))
    b.adjust(2)
    return b.as_markup(resize_keyboard=True)


def edit_order_action_menu(lang: str) -> ReplyKeyboardMarkup:
    """Choose what to edit in an order."""
    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "edit_action_car"))
    b.button(text=t(lang, "edit_action_name"))
    b.button(text=t(lang, "edit_action_services"))
    b.button(text=t(lang, "edit_action_employee"))
    b.button(text=t(lang, "edit_action_vehicle_type"))
    b.button(text=t(lang, "edit_ready"))
    b.button(text=t(lang, "btn_back"))
    b.adjust(2, 2, 2, 1)
    return b.as_markup(resize_keyboard=True)


def edit_vehicle_type_menu(lang: str, car_types: list[CarType]) -> ReplyKeyboardMarkup:
    """Vehicle type selection for editing order."""
    b = ReplyKeyboardBuilder()
    for ct in car_types:
        b.button(text=_car_type_button_text(ct, lang))
    b.button(text=t(lang, "btn_back"))
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)


def edit_car_number_menu(lang: str) -> ReplyKeyboardMarkup:
    """Menu shown when editing car number."""
    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "btn_skip"))
    b.button(text=t(lang, "btn_back"))
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)


def report_choice_menu(lang: str) -> ReplyKeyboardMarkup:
    """Report period choice: week / month / archive / back."""
    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "report_weekly"))
    b.button(text=t(lang, "report_monthly"))
    b.button(text=t(lang, "report_alltime"))
    b.button(text=t(lang, "report_archive"))
    b.button(text=t(lang, "btn_main_menu"))
    b.adjust(2, 2, 1)
    return b.as_markup(resize_keyboard=True)


def archive_type_menu(lang: str) -> ReplyKeyboardMarkup:
    """First level: choose weekly or monthly archive type."""
    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "archive_weekly_type"))
    b.button(text=t(lang, "archive_monthly_type"))
    b.button(text=t(lang, "btn_back"))
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)


def archive_list_menu(lang: str, archived: list[dict]) -> ReplyKeyboardMarkup:
    """Second level: list of archived reports for a specific type."""
    b = ReplyKeyboardBuilder()
    for rec in archived:
        start = rec["period_start"][5:]  # MM-DD
        end = rec["period_end"][5:]
        gen_time = str(rec.get("generated_at", ""))[11:16]  # HH:MM from YYYY-MM-DD HH:MM:SS
        b.button(text=f"📅 {start}—{end} {gen_time}")
    b.button(text=t(lang, "report_archive"))
    b.button(text=t(lang, "btn_back"))
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)


def archive_menu(lang: str, archived: list[dict]) -> ReplyKeyboardMarkup:
    """Legacy — keep for backward compatibility."""
    return archive_type_menu(lang)


def car_type_list_menu(lang: str, car_types: list[CarType]) -> ReplyKeyboardMarkup:
    """Car types as reply buttons (for edit/delete selection)."""
    b = ReplyKeyboardBuilder()
    for ct in car_types:
        builtin_mark = " ⭐" if ct.is_builtin else ""
        b.button(text=f"{ct.icon} {ct.name_ru if lang == 'ru' else ct.name_uz}{builtin_mark}")
    b.button(text=t(lang, "btn_back"))
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)


def car_type_actions_menu(lang: str) -> ReplyKeyboardMarkup:
    """Car type CRUD action menu."""
    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "car_type_add"))
    b.button(text=t(lang, "car_type_edit"))
    b.button(text=t(lang, "car_type_delete"))
    b.button(text=t(lang, "btn_main_menu"))
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)


def car_type_edit_field_menu(lang: str, ct: CarType) -> ReplyKeyboardMarkup:
    """Choose which field to edit for a car type."""
    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "car_type_edit_name_ru"))
    b.button(text=t(lang, "car_type_edit_name_uz"))
    b.button(text=t(lang, "car_type_edit_icon"))
    b.button(text=t(lang, "btn_back"))
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)


def car_type_icon_chooser_menu(lang: str) -> ReplyKeyboardMarkup:
    """Predefined icons to choose from."""
    icons = t(lang, "car_type_icon_chooser").split()
    b = ReplyKeyboardBuilder()
    for icon in icons:
        b.button(text=icon)
    b.button(text=t(lang, "btn_cancel"))
    b.adjust(4)
    return b.as_markup(resize_keyboard=True)
