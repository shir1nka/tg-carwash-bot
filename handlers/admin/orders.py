"""handlers/admin/orders.py — Text-based order management"""
from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.utils.keyboard import ReplyKeyboardBuilder

from db.database import Database
from repositories.order_repo import order_repo
from repositories.employee_repo import employee_repo
from repositories.shift_repo import ShiftRepository
from repositories.service_repo import service_repo
from repositories.car_type_repo import CarTypeRepository
from services.shift_service import get_current_shift
from constants.enums import Role
from states.admin_states import CreateOrderState, EditOrderState
from utils.helpers import format_price
from utils.i18n import t
from utils.message_cleaner import answer_and_delete_prev
from services.ocr_service import extract_text_from_photo
from keyboards.reply_kb import (
    head_reply_menu,
    manager_reply_menu,
    order_vehicle_type_menu,
    order_services_menu,
    order_employee_menu,
    active_orders_reply_menu,
    discount_reply_menu,
    edit_order_action_menu,
    edit_vehicle_type_menu,
)
from entities.models import CarType

router = Router()

DISCOUNT_OPTIONS = {"10%": 10, "25%": 25, "50%": 50, "100%": 100}
SKIP_DISCOUNT = ["Без скидки", "Chegirmasiz", "➡ Пропустить", "➡ O'tkazib yuborish"]


def _get_menu(lang: str, role: str | None):
    if role == Role.MANAGER:
        return manager_reply_menu(lang)
    return head_reply_menu(lang)


def _check_access(role: str | None) -> bool:
    return role in (Role.HEAD, Role.MANAGER)


async def _car_types_from_db(tenant_db: Database | None) -> list[CarType]:
    return await CarTypeRepository(tenant_db).get_all_active()


def _car_type_button_map(car_types: list[CarType], lang: str) -> dict[str, str]:
    """Build a dict of {button_text: slug} for vehicle type selection."""
    m = {}
    for ct in car_types:
        name = ct.name_ru if lang == "ru" else ct.name_uz
        m[f"{ct.icon} {name}"] = ct.slug
    return m

def _cancel_buttons() -> list[str]:
    return [t("ru", "btn_cancel"), t("uz", "btn_cancel")]


def _next_buttons() -> list[str]:
    return [t("ru", "btn_next"), t("uz", "btn_next")]

def _back_buttons() -> list[str]:
    return [t("ru", "btn_back"), t("uz", "btn_back")]

def _skip_buttons() -> list[str]:
    return [t("ru", "btn_skip"), t("uz", "btn_skip")]

def _service_button_text(service, vehicle_type: str, selected: bool = False) -> str:
    mark = "✅" if selected else "▫️"
    price = service.prices.get(vehicle_type, 0)
    return f"{mark} {service.name} - {int(price):,}".replace(",", " ")


def _employee_button_text(employee, busy: int = 0) -> str:
    prefix = "🔴" if busy else "🟢"
    suffix = f" ({busy})" if busy else ""
    return f"{prefix} {employee.name}{suffix}"


async def _complete_order_with_shift_revenue(order, tenant_db: Database | None = None) -> None:
    await order_repo.update_status(order.id, "completed")
    if tenant_db and order.shift_id:
        await ShiftRepository(tenant_db).add_payment(order.shift_id, order.payment_type, order.total_price)


@router.message(StateFilter(None), F.text.in_(["📝 Создать заказ", "📝 Buyurtma yaratish"]))
async def create_order_menu(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None,
                            tenant_db: Database | None = None):
    """Start reply-button order creation flow."""
    menu = _get_menu(lang, role)
    if not _check_access(role):
        await answer_and_delete_prev(message.bot, state, message,t(lang, "access_denied"), reply_markup=menu, parse_mode="HTML")
        return

    shift = await get_current_shift(tenant_db)
    if not shift:
        await answer_and_delete_prev(message.bot, state, message,t(lang, "error_shift_closed"), reply_markup=menu, parse_mode="HTML")
        return

    services = await service_repo.get_all_active()
    employees = await employee_repo.get_all_active()
    if not services:
        await answer_and_delete_prev(message.bot, state, message,t(lang, "services_empty"), reply_markup=menu, parse_mode="HTML")
        return
    if not employees:
        await answer_and_delete_prev(message.bot, state, message,t(lang, "employees_empty"), reply_markup=menu, parse_mode="HTML")
        return

    car_types = await _car_types_from_db(tenant_db)
    if not car_types:
        await answer_and_delete_prev(message.bot, state, message,
            "❌ Нет доступных типов машин." if lang == "ru" else "❌ Avtomobil turlari mavjud emas.",
            reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return

    await state.clear()
    await state.update_data(selected_services=[], car_type_map=_car_type_button_map(car_types, lang))
    await state.set_state(CreateOrderState.waiting_vehicle_type)
    await answer_and_delete_prev(message.bot, state, message,t(lang, "ask_vtype"), reply_markup=order_vehicle_type_menu(lang, car_types), parse_mode="HTML")


@router.message(CreateOrderState.waiting_vehicle_type, F.text.in_(_cancel_buttons()))
@router.message(CreateOrderState.selecting_services, F.text.in_(_cancel_buttons()))
@router.message(CreateOrderState.selecting_employee, F.text.in_(_cancel_buttons()))
@router.message(CreateOrderState.waiting_car_number, F.text.in_(_cancel_buttons()))
@router.message(CreateOrderState.waiting_discount, F.text.in_(_cancel_buttons()))
async def cancel_create_order(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None):
    """Cancel order creation and return to main menu."""
    await state.clear()
    await answer_and_delete_prev(message.bot, state, message,t(lang, "manager_action_cancelled"), reply_markup=_get_menu(lang, role))


@router.message(CreateOrderState.waiting_vehicle_type)
async def select_vehicle_type(message: Message, state: FSMContext, lang: str = "ru",
                              tenant_db: Database | None = None):
    car_types = await _car_types_from_db(tenant_db)
    data = await state.get_data()
    button_map = data.get("car_type_map") or _car_type_button_map(car_types, lang)
    vehicle_type = button_map.get((message.text or "").strip())
    if not vehicle_type:
        await answer_and_delete_prev(message.bot, state, message,t(lang, "invalid_choice"), reply_markup=order_vehicle_type_menu(lang, car_types))
        return

    await state.update_data(vehicle_type=vehicle_type)
    services = await service_repo.get_all_active()
    
    selected_ids = data.get("selected_services", [])
    
    await state.set_state(CreateOrderState.selecting_services)
    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "ask_services"),
        reply_markup=order_services_menu(lang, services, selected_ids, vehicle_type),
        parse_mode="HTML",
    )




@router.message(CreateOrderState.selecting_services, F.text.in_(_next_buttons()))
async def finish_services_selection(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None,
                                     tenant_db: Database | None = None):
    data = await state.get_data()
    selected_ids = data.get("selected_services", [])
    if not selected_ids:
        services = await service_repo.get_all_active()
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "select_at_least_one_service"),
            reply_markup=order_services_menu(lang, services, selected_ids, data["vehicle_type"]),
        )
        return

    employees = await employee_repo.get_all_active()
    if tenant_db:
        shift = await get_current_shift(tenant_db)
        if shift:
            att_rows = await tenant_db.fetchall(
                "SELECT employee_id, check_in, check_out FROM shift_attendance WHERE shift_id = ?",
                (shift.id,)
            )
            eligible_ids = set()
            for row in att_rows:
                if row["check_in"] and not row["check_out"]:
                    eligible_ids.add(int(row["employee_id"]))
            employees = [e for e in employees if e.id in eligible_ids]
    if not employees:
        menu = _get_menu(lang, role)
        await state.clear()
        await answer_and_delete_prev(message.bot, state, message,t(lang, "attendance_no_eligible_employees"), reply_markup=menu, parse_mode="HTML")
        return

    busy_counts = {employee.id: await employee_repo.get_active_order_count(employee.id) for employee in employees}
    await state.set_state(CreateOrderState.selecting_employee)
    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "ask_employee"),
        reply_markup=order_employee_menu(lang, employees, busy_counts),
        parse_mode="HTML",
    )


@router.message(CreateOrderState.selecting_services, F.text.in_(_back_buttons()))
async def back_to_vehicle_type(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None,
                               tenant_db: Database | None = None):
    """Back to vehicle type selection"""
    car_types = await _car_types_from_db(tenant_db)
    await state.set_state(CreateOrderState.waiting_vehicle_type)
    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "ask_vtype"),
        reply_markup=order_vehicle_type_menu(lang, car_types),
        parse_mode="HTML",
    )


@router.message(CreateOrderState.selecting_services)
async def toggle_service(message: Message, state: FSMContext, lang: str = "ru"):
    data = await state.get_data()
    vehicle_type = data["vehicle_type"]
    selected_ids = data.get("selected_services", [])
    if selected_ids is None:
        selected_ids = []
    services = await service_repo.get_all_active()
    text = (message.text or "").strip()

    # Remove checkmark/empty box from text for matching
    clean_text = text.replace("✅", "").replace("▫️", "").strip()

    selected_service = None
    for service in services:
        price = service.prices.get(vehicle_type, 0)
        service_name_with_price = f"{service.name} - {int(price):,}".replace(",", " ")
        if clean_text == service_name_with_price:
            selected_service = service
            break

    if not selected_service:
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "invalid_choice"),
            reply_markup=order_services_menu(lang, services, selected_ids, vehicle_type),
        )
        return

    # Toggle selection
    if selected_service.id in selected_ids:
        selected_ids.remove(selected_service.id)
    else:
        selected_ids.append(selected_service.id)

    # Save updated selection
    await state.update_data(selected_services=selected_ids)
    
    # Update the menu to show new selection status
    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "ask_services"),
        reply_markup=order_services_menu(lang, services, selected_ids, vehicle_type),
    )




@router.message(CreateOrderState.selecting_employee, F.text.in_(_back_buttons()))
async def back_to_services(message: Message, state: FSMContext, lang: str = "ru"):
    """Back to services selection"""
    data = await state.get_data()
    services = await service_repo.get_all_active()
    selected_ids = data.get("selected_services", [])
    vehicle_type = data["vehicle_type"]
    
    await state.set_state(CreateOrderState.selecting_services)
    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "ask_services"),
        reply_markup=order_services_menu(lang, services, selected_ids, vehicle_type),
        parse_mode="HTML",
    )


@router.message(CreateOrderState.selecting_employee)
async def select_employee(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None,
                          tenant_db: Database | None = None):
    """Handle employee selection"""
    data = await state.get_data()
    employees = await employee_repo.get_all_active()
    all_employees = employees[:]
    eligible_ids = None
    if tenant_db:
        shift = await get_current_shift(tenant_db)
        if shift:
            att_rows = await tenant_db.fetchall(
                "SELECT employee_id, check_in, check_out FROM shift_attendance WHERE shift_id = ?",
                (shift.id,)
            )
            eligible_ids = set()
            for row in att_rows:
                if row["check_in"] and not row["check_out"]:
                    eligible_ids.add(int(row["employee_id"]))
            employees = [e for e in employees if e.id in eligible_ids]
    busy_counts = {employee.id: await employee_repo.get_active_order_count(employee.id) for employee in employees}
    text = (message.text or "").strip()

    employee = None
    for item in employees:
        if text == _employee_button_text(item, busy_counts.get(item.id, 0)):
            employee = item
            break

    if not employee:
        # Check if the employee exists but is not eligible
        if eligible_ids is not None:
            busy_counts_all = {e.id: await employee_repo.get_active_order_count(e.id) for e in all_employees}
            original_employee = None
            for item in all_employees:
                if text == _employee_button_text(item, busy_counts_all.get(item.id, 0)):
                    original_employee = item
                    break
            if original_employee and original_employee.id not in eligible_ids:
                menu = _get_menu(lang, role)
                await state.clear()
                await answer_and_delete_prev(message.bot, state, message,t(lang, "attendance_not_at_work", name=original_employee.name), reply_markup=menu, parse_mode="HTML")
                return
        await answer_and_delete_prev(message.bot, state, message,t(lang, "employee_not_found"), reply_markup=order_employee_menu(lang, employees, busy_counts))
        return

    # Store employee data and immediately proceed to car number
    await state.update_data(employee_id=employee.id)
    await state.set_state(CreateOrderState.waiting_car_number)
    
    # Create car number input menu
    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "btn_skip"))
    b.button(text=t(lang, "btn_cancel"))
    b.button(text=t(lang, "btn_back"))
    b.adjust(1)
    
    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "ask_car_number"),
        reply_markup=b.as_markup(resize_keyboard=True)
    )


@router.message(CreateOrderState.waiting_car_number, F.photo)
async def process_car_number_photo(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None):
    text = await extract_text_from_photo(message.bot, message.photo[-1])
    if text:
        await state.update_data(car_number=text)
        data = await state.get_data()
        services = await service_repo.get_all_active()
        selected_ids = data.get("selected_services", [])
        vehicle_type = data.get("vehicle_type")
        selected_services = [service for service in services if service.id in selected_ids]
        total_preview = sum(service.prices.get(vehicle_type, 0) for service in selected_services)
        await state.set_state(CreateOrderState.waiting_discount)
        await answer_and_delete_prev(message.bot, state, message,
            f"📸 <b>{t(lang, 'ocr_recognized')}:</b> {text}\n\n"
            + t(lang, "ask_discount", count=len(selected_services), total=format_price(total_preview)),
            reply_markup=discount_reply_menu(lang), parse_mode="HTML")
    else:
        b = ReplyKeyboardBuilder()
        b.button(text=t(lang, "btn_skip"))
        b.button(text=t(lang, "btn_cancel"))
        b.button(text=t(lang, "btn_back"))
        b.adjust(1)
        await answer_and_delete_prev(message.bot, state, message,
            f"❌ {t(lang, 'ocr_failed')}\n\n{t(lang, 'ask_car_number')}",
            reply_markup=b.as_markup(resize_keyboard=True), parse_mode="HTML")


@router.message(CreateOrderState.waiting_car_number)
async def process_car_number(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None):
    """Process car number input for order creation"""
    text = (message.text or "").strip()
    
    if text in _cancel_buttons():
        await state.clear()
        await answer_and_delete_prev(message.bot, state, message,t(lang, "order_cancelled"), reply_markup=_get_menu(lang, role))
        return
    
    if text in _back_buttons():
        # Back to employee selection
        data = await state.get_data()
        employees = await employee_repo.get_all_active()
        busy_counts = {employee.id: await employee_repo.get_active_order_count(employee.id) for employee in employees}
        
        await state.set_state(CreateOrderState.selecting_employee)
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "ask_employee"),
            reply_markup=order_employee_menu(lang, employees, busy_counts),
        )
        return
    
    # Get car number (skip if user clicked skip)
    car_number = None if text in _skip_buttons() else text
    await state.update_data(car_number=car_number)
    
    data = await state.get_data()
    services = await service_repo.get_all_active()
    selected_ids = data.get("selected_services", [])
    vehicle_type = data.get("vehicle_type")
    selected_services = [service for service in services if service.id in selected_ids]
    total_preview = sum(service.prices.get(vehicle_type, 0) for service in selected_services)

    # Show discount selection
    await state.set_state(CreateOrderState.waiting_discount)
    await answer_and_delete_prev(message.bot, state, message,
        t(
            lang,
            "ask_discount",
            count=len(selected_services),
            total=format_price(total_preview),
        ),
        reply_markup=discount_reply_menu(lang),
        parse_mode="HTML",
    )


@router.message(CreateOrderState.waiting_discount)
async def process_discount(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None, tenant_db: Database | None = None):
    """Process discount selection and create order"""
    text = (message.text or "").strip()
    
    if text in _back_buttons():
        # Back to car number
        b = ReplyKeyboardBuilder()
        b.button(text=t(lang, "btn_skip"))
        b.button(text=t(lang, "btn_cancel"))
        b.button(text=t(lang, "btn_back"))
        b.adjust(1)
        await state.set_state(CreateOrderState.waiting_car_number)
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "ask_car_number"),
            reply_markup=b.as_markup(resize_keyboard=True)
        )
        return

    # Determine discount percent
    discount_pct = 0
    if text in SKIP_DISCOUNT:
        discount_pct = 0
    elif text in DISCOUNT_OPTIONS:
        discount_pct = DISCOUNT_OPTIONS[text]
    else:
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "invalid_choice"),
            reply_markup=discount_reply_menu(lang),
        )
        return

    # ── Create the order ──
    data = await state.get_data()
    employee_id = data["employee_id"]
    vehicle_type = data["vehicle_type"]
    selected_ids = data.get("selected_services", [])
    car_number = data.get("car_number")

    shift = await get_current_shift(tenant_db)
    if not shift:
        await state.clear()
        await answer_and_delete_prev(message.bot, state, message,t(lang, "error_shift_closed"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return

    services = await service_repo.get_all_active()
    selected_services = [service for service in services if service.id in selected_ids]

    # Get employee name for display
    employee = await employee_repo.get_by_id(employee_id)
    employee_name = employee.name if employee else t(lang, "not_specified")

    # Calculate total with discount
    total_full = 0
    services_text = ""
    for service in selected_services:
        price = service.prices.get(vehicle_type, 0)
        total_full += price
        services_text += f"• {service.name} - {int(price):,}\n"

    if discount_pct > 0:
        total_with_discount = int(total_full * (100 - discount_pct) / 100)
        saved_amount = total_full - total_with_discount
    else:
        total_with_discount = total_full
        saved_amount = 0

    order_id = await order_repo.create(
        shift_id=shift.id,
        employee_id=employee_id,
        client_name=None,
        car_number=car_number,
        vehicle_type=vehicle_type,
        payment_type="cash",
    )

    for service in selected_services:
        price = service.prices.get(vehicle_type, 0)
        await order_repo.add_service(order_id, service.id, price)

    # Update total price with discount
    await order_repo.update_total_price(order_id, total_with_discount)
    await order_repo.update_status(order_id, "in_progress")
    await state.clear()

    # Format services for display
    services_lines = [f"• {s.name} - {int(s.prices.get(vehicle_type, 0)):,}" for s in selected_services]
    services_formatted = "\n".join(services_lines)

    if discount_pct > 0:
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "order_created_with_discount",
                order_id=order_id,
                employee_name=employee_name,
                services=services_formatted,
                total=format_price(total_with_discount),
                discount=str(discount_pct),
                saved=format_price(saved_amount),
                car_number=car_number or t(lang, "btn_skip"),
                vehicle_type=vehicle_type),
            reply_markup=_get_menu(lang, role),
            parse_mode="HTML",
        )
    else:
        await answer_and_delete_prev(message.bot, state, message,
            f"🎉 <b>Заказ #{order_id} успешно создан!</b>\n\n"
            f"👤 <b>Сотрудник:</b> {employee_name}\n\n"
            f"📋 <b>Услуги:</b>\n{services_formatted}\n\n"
            f"💰 <b>Сумма:</b> {int(total_full):,}\n"
            f"🚗 <b>Номер авто:</b> {car_number or t(lang, 'not_specified')}\n"
            f"🏷️ <b>Тип:</b> {vehicle_type}",
            reply_markup=_get_menu(lang, role),
            parse_mode="HTML",
        )


@router.message(StateFilter(None), F.text.startswith("#"))
async def complete_order(message: Message, lang: str = "ru", role: str | None = None,
                         tenant_db: Database | None = None):
    """Complete order: #ID"""
    menu = _get_menu(lang, role)
    if not _check_access(role):
        await message.answer(t(lang, "access_denied"), reply_markup=menu)
        return

    import re
    match = re.search(r"#(\d+)", message.text)
    
    if not match:
        await message.answer(t(lang, "error_order_not_found"), reply_markup=menu)
        return
    
    order_id = int(match.group(1))
    
    order = await order_repo.get_by_id(order_id)
    
    if not order or order.status != "in_progress":
        await message.answer(t(lang, "error_order_not_found"), reply_markup=menu)
        return

    await _complete_order_with_shift_revenue(order, tenant_db)
    await message.answer(t(lang, "order_completed", id=order_id), reply_markup=menu)


@router.message(StateFilter(None), F.text.regexp(r"^(\d+)\s+(\d+)\s+(\d+)$"))
async def create_order(message: Message, lang: str = "ru", role: str | None = None,
                        tenant_db: Database | None = None):
    """Create order: emp_id srv_id1 srv_id2"""
    menu = _get_menu(lang, role)
    if not _check_access(role):
        await message.answer(t(lang, "access_denied"), reply_markup=menu)
        return

    shift = await get_current_shift(tenant_db)
    if not shift:
        await message.answer(t(lang, "error_shift_closed"), reply_markup=menu)
        return

    parts = message.text.strip().split()
    emp_id = int(parts[0])
    service_ids = [int(x) for x in parts[1:]]

    if tenant_db:
        row = await tenant_db.fetchone(
            "SELECT check_in, check_out FROM shift_attendance WHERE shift_id = ? AND employee_id = ?",
            (shift.id, emp_id)
        )
        if not row or not row["check_in"] or row["check_out"]:
            employee = await employee_repo.get_by_id(emp_id)
            name = employee.name if employee else f"#{emp_id}"
            await message.answer(t(lang, "attendance_not_at_work", name=name), reply_markup=menu, parse_mode="HTML")
            return

    car_types = await _car_types_from_db(tenant_db)
    default_vtype = car_types[0].slug if car_types else "sedan"

    services = await service_repo.get_all_active()
    total = 0
    for s in services:
        if s.id in service_ids:
            total += s.prices.get(default_vtype, 0)

    order_id = await order_repo.create(
        shift_id=shift.id,
        employee_id=emp_id,
        client_name=None,
        car_number=None,
        vehicle_type=default_vtype,
        payment_type="cash"
    )

    for s in services:
        if s.id in service_ids:
            await order_repo.add_service(order_id, s.id, s.prices.get(default_vtype, 0))

    await order_repo.update_status(order_id, "in_progress")
    await message.answer(t(lang, "order_created", order_id=order_id, total=format_price(total)), reply_markup=menu)




@router.message(StateFilter(None), F.text.contains("#"))
async def fallback_order_handler(message: Message, lang: str = "ru", role: str | None = None,
                                  tenant_db: Database | None = None):
    """Fallback handler for order buttons"""
    
    # Check if it's an order button (contains # and digits)
    if message.text and "#" in message.text:
        menu = _get_menu(lang, role)
        if not _check_access(role):
            await message.answer(t(lang, "access_denied"), reply_markup=menu)
            return
        
        import re
        match = re.search(r"#(\d+)", message.text)
        if match:
            order_id = int(match.group(1))
            
            order = await order_repo.get_by_id(order_id)
            if order and order.status == "in_progress":
                await _complete_order_with_shift_revenue(order, tenant_db)
                await message.answer(t(lang, "order_completed", id=order_id), reply_markup=menu)
                return
        
        await message.answer(t(lang, "error_order_not_found"), reply_markup=menu)
        return


@router.message(StateFilter(None), F.text.in_(["⬅️ Главное меню", "⬅️ Asosiy menyu"]))
async def back_to_main_menu(message: Message, lang: str = "ru", role: str | None = None):
    """Return from temporary order completion keyboard to the main menu."""
    await message.answer(t(lang, "manager_action_cancelled"), reply_markup=_get_menu(lang, role))


@router.message(StateFilter(None), F.text.in_(["📋 Завершение заказов", "📋 Buyurtmalarni yakunlash"]))
async def show_orders(message: Message, lang: str = "ru", role: str | None = None,
                      tenant_db: Database | None = None):
    """Show active orders"""
    menu = _get_menu(lang, role)
    if not _check_access(role):
        await message.answer(t(lang, "access_denied"), reply_markup=menu)
        return

    ordrs = await order_repo.get_in_progress_orders()
    if not ordrs:
        await message.answer(t(lang, "no_active_orders"), reply_markup=menu, parse_mode="HTML")
        return

    car_types = await _car_types_from_db(tenant_db)
    ct_map = {ct.slug: ct for ct in car_types}

    text = f"📋 <b>{t(lang, 'active_orders_title')}</b>\n\n"

    for o in ordrs:
        text += f"🔄 <b>Заказ #{o.id}</b>\n"
        ct = ct_map.get(o.vehicle_type)
        vlabel = ct.name_ru if ct and lang == "ru" else (ct.name_uz if ct else o.vehicle_type)
        text += f"Авто: {o.car_number or vlabel}\n"
        text += f"Сумма: {format_price(o.total_price)}\n"
        text += f"Сотрудник: {o.employee_name or t(lang, 'not_assigned')}\n"
        text += f"Дата: {o.created_at}\n\n"

    text += t(lang, "tap_to_complete")

    await message.answer(text, reply_markup=active_orders_reply_menu(lang, ordrs, ct_map), parse_mode="HTML")


# ────────────────────────────────────────────────────────────
#  Edit Order (MANAGER only)
# ────────────────────────────────────────────────────────────

_EDIT_ORDER_TRIGGERS = ["✏️ Редактировать заказ", "✏️ Buyurtmani o'zgartirish"]


@router.message(StateFilter(None), F.text.in_(_EDIT_ORDER_TRIGGERS))
async def edit_order_start(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None,
                           tenant_db: Database | None = None):
    """Start edit order flow — only MANAGER may edit, not HEAD."""
    if role != Role.MANAGER:
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "access_denied"), reply_markup=_get_menu(lang, role))
        return

    ordrs = await order_repo.get_in_progress_orders()
    if not ordrs:
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "edit_no_active_orders"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return

    car_types = await _car_types_from_db(tenant_db)
    ct_map = {ct.slug: ct for ct in car_types}

    await state.set_state(EditOrderState.waiting_order_select)
    await state.update_data(edit_order_id=None, edit_selected_services=None, edit_vehicle_type=None)

    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "edit_select_order"),
        reply_markup=active_orders_reply_menu(lang, ordrs, ct_map), parse_mode="HTML")


_EDIT_CANCEL_TRIGGERS = _cancel_buttons()


@router.message(EditOrderState.waiting_order_select, F.text.in_(_EDIT_CANCEL_TRIGGERS))
async def edit_order_cancel(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None):
    """Cancel editing and return to main menu."""
    await state.clear()
    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "manager_action_cancelled"), reply_markup=_get_menu(lang, role))


@router.message(EditOrderState.waiting_order_select)
async def edit_order_select_order(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None,
                                  tenant_db: Database | None = None):
    """Select an order to edit by its #ID."""
    import re
    text = (message.text or "").strip()
    match = re.search(r"#(\d+)", text)
    order_id = None
    if match:
        order_id = int(match.group(1))
    else:
        try:
            order_id = int(text)
        except ValueError:
            ordrs = await order_repo.get_in_progress_orders()
            car_types = await _car_types_from_db(tenant_db)
            ct_map = {ct.slug: ct for ct in car_types}
            await answer_and_delete_prev(message.bot, state, message,
                t(lang, "invalid_choice"),
                reply_markup=active_orders_reply_menu(lang, ordrs, ct_map), parse_mode="HTML")
            return

    order = await order_repo.get_by_id(order_id)
    if not order or order.status != "in_progress":
        ordrs = await order_repo.get_in_progress_orders()
        car_types = await _car_types_from_db(tenant_db)
        ct_map = {ct.slug: ct for ct in car_types}
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "error_order_not_found"),
            reply_markup=active_orders_reply_menu(lang, ordrs, ct_map), parse_mode="HTML")
        return

    await state.update_data(edit_order_id=order.id)

    # Build services text for display
    selected_service_ids = []
    services_text = ""

    rows = await order_repo.db.fetchall(
        "SELECT s.id, s.name, os.price_at_time FROM order_services os "
        "JOIN services s ON os.service_id = s.id WHERE os.order_id = ?",
        (order.id,)
    )
    for row in rows:
        selected_service_ids.append(int(row["id"]))
        services_text += f"• {row['name']} - {int(row['price_at_time']):,}\n".replace(",", " ")
    
    await state.update_data(edit_selected_services=selected_service_ids, edit_vehicle_type=order.vehicle_type)

    employee_name = order.employee_name or "—"
    msg = t(lang, "edit_choose_action",
        order_id=order.id,
        car_number=order.car_number or "—",
        client_name=order.client_name or "—",
        vehicle_type=order.vehicle_type,
        services_text=services_text or "—",
        employee_name=employee_name,
        total=format_price(order.total_price),
    )

    await state.set_state(EditOrderState.waiting_edit_action)
    await answer_and_delete_prev(message.bot, state, message,
        msg, reply_markup=edit_order_action_menu(lang), parse_mode="HTML")


@router.message(EditOrderState.waiting_edit_action, F.text.in_(_EDIT_CANCEL_TRIGGERS))
async def edit_order_action_cancel(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None):
    """Cancel from action selection."""
    await state.clear()
    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "manager_action_cancelled"), reply_markup=_get_menu(lang, role))


@router.message(EditOrderState.waiting_edit_action, F.text.in_(_back_buttons()))
async def edit_order_action_back(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None,
                                 tenant_db: Database | None = None):
    """Back to order selection."""
    ordrs = await order_repo.get_in_progress_orders()
    car_types = await _car_types_from_db(tenant_db)
    ct_map = {ct.slug: ct for ct in car_types}
    await state.set_state(EditOrderState.waiting_order_select)
    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "edit_select_order"),
        reply_markup=active_orders_reply_menu(lang, ordrs, ct_map), parse_mode="HTML")


@router.message(EditOrderState.waiting_edit_action, F.text.in_(["✅ Готово", "✅ Tayyor"]))
async def edit_order_ready(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None):
    """Finish editing — save and return to menu."""
    data = await state.get_data()
    order_id = data.get("edit_order_id")
    if order_id:
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "edit_saved", order_id=order_id),
            reply_markup=_get_menu(lang, role), parse_mode="HTML")
    else:
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "manager_action_cancelled"), reply_markup=_get_menu(lang, role))
    await state.clear()


@router.message(EditOrderState.waiting_edit_action)
async def edit_order_choose_action(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None,
                                   tenant_db: Database | None = None):
    """Branch to the chosen edit action."""
    text = (message.text or "").strip()
    data = await state.get_data()
    order_id = data.get("edit_order_id")
    order = await order_repo.get_by_id(order_id) if order_id else None
    if not order:
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "error_order_not_found"), reply_markup=_get_menu(lang, role))
        await state.clear()
        return

    # ── Car number ──
    if text in [t("ru", "edit_action_car"), t("uz", "edit_action_car"),
                "🚗 Номер авто", "🚗 Avto raqami"]:
        await state.set_state(EditOrderState.waiting_car_number)
        b = ReplyKeyboardBuilder()
        b.button(text=t(lang, "btn_skip"))
        b.button(text=t(lang, "btn_back"))
        b.adjust(1)
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "edit_car_number_prompt"),
            reply_markup=b.as_markup(resize_keyboard=True), parse_mode="HTML")
        return

    # ── Client name ──
    if text in [t("ru", "edit_action_name"), t("uz", "edit_action_name"),
                "👤 Имя клиента", "👤 Mijoz ismi"]:
        await state.set_state(EditOrderState.waiting_client_name)
        b = ReplyKeyboardBuilder()
        b.button(text=t(lang, "btn_skip"))
        b.button(text=t(lang, "btn_back"))
        b.adjust(1)
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "edit_client_name_prompt"),
            reply_markup=b.as_markup(resize_keyboard=True), parse_mode="HTML")
        return

    # ── Vehicle type ──
    if text in [t("ru", "edit_action_vehicle_type"), t("uz", "edit_action_vehicle_type"),
                "🚙 Тип авто", "🚙 Avto turi"]:
        car_types = await _car_types_from_db(tenant_db)
        await state.update_data(edit_car_type_map=_car_type_button_map(car_types, lang))
        await state.set_state(EditOrderState.waiting_vehicle_type_edit)
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "edit_vehicle_type_prompt"),
            reply_markup=edit_vehicle_type_menu(lang, car_types), parse_mode="HTML")
        return

    # ── Services ──
    if text in [t("ru", "edit_action_services"), t("uz", "edit_action_services"),
                "🧽 Услуги", "🧽 Xizmatlar"]:
        vehicle_type = data.get("edit_vehicle_type", order.vehicle_type)
        selected_ids = data.get("edit_selected_services", [])
        all_services = await service_repo.get_all_active()
        await state.set_state(EditOrderState.selecting_services_edit)
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "ask_services"),
            reply_markup=order_services_menu(lang, all_services, selected_ids, vehicle_type),
            parse_mode="HTML")
        return

    # ── Employee ──
    if text in [t("ru", "edit_action_employee"), t("uz", "edit_action_employee"),
                "👷 Сотрудник", "👷 Xodim"]:
        employees = await employee_repo.get_all_active()
        busy_counts = {e.id: await employee_repo.get_active_order_count(e.id) for e in employees}
        await state.set_state(EditOrderState.selecting_employee_edit)
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "ask_employee"),
            reply_markup=order_employee_menu(lang, employees, busy_counts), parse_mode="HTML")
        return

    # Fallback
    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "invalid_choice"),
        reply_markup=edit_order_action_menu(lang))


# ── Car number edit ──

@router.message(EditOrderState.waiting_car_number, F.text.in_(_cancel_buttons()))
@router.message(EditOrderState.waiting_client_name, F.text.in_(_cancel_buttons()))
@router.message(EditOrderState.waiting_vehicle_type_edit, F.text.in_(_cancel_buttons()))
@router.message(EditOrderState.selecting_services_edit, F.text.in_(_cancel_buttons()))
@router.message(EditOrderState.selecting_employee_edit, F.text.in_(_cancel_buttons()))
async def edit_order_field_cancel(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None):
    """Cancel editing from any field edit state."""
    await state.clear()
    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "manager_action_cancelled"), reply_markup=_get_menu(lang, role))


@router.message(EditOrderState.waiting_car_number, F.text.in_(_back_buttons()))
async def edit_car_number_back(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None):
    """Back from car number to action selection."""
    data = await state.get_data()
    order = await order_repo.get_by_id(data.get("edit_order_id"))
    if order:
        await _show_edit_action(message, state, lang, order)
    else:
        await state.clear()
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "manager_action_cancelled"), reply_markup=_get_menu(lang, role))


@router.message(EditOrderState.waiting_car_number, F.photo)
async def edit_order_car_number_photo(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None):
    text = await extract_text_from_photo(message.bot, message.photo[-1])
    data = await state.get_data()
    order_id = data.get("edit_order_id")
    if text:
        await order_repo.update_field(order_id, "car_number", text)
        order = await order_repo.get_by_id(order_id)
        if order:
            await _show_edit_action(message, state, lang, order)
        else:
            await state.clear()
            await answer_and_delete_prev(message.bot, state, message,
                t(lang, "manager_action_cancelled"), reply_markup=_get_menu(lang, role))
    else:
        b = ReplyKeyboardBuilder()
        b.button(text=t(lang, "btn_skip"))
        b.button(text=t(lang, "btn_back"))
        b.adjust(1)
        await answer_and_delete_prev(message.bot, state, message,
            f"❌ {t(lang, 'ocr_failed')}\n\n{t(lang, 'edit_car_number_prompt')}",
            reply_markup=b.as_markup(resize_keyboard=True), parse_mode="HTML")


@router.message(EditOrderState.waiting_car_number)
async def edit_order_car_number(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None):
    """Save new car number."""
    text = (message.text or "").strip()
    data = await state.get_data()
    order_id = data.get("edit_order_id")

    if text in _skip_buttons():
        pass  # Keep existing value
    else:
        await order_repo.update_field(order_id, "car_number", text)

    order = await order_repo.get_by_id(order_id)
    if order:
        await _show_edit_action(message, state, lang, order)
    else:
        await state.clear()
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "manager_action_cancelled"), reply_markup=_get_menu(lang, role))


# ── Client name edit ──

@router.message(EditOrderState.waiting_client_name, F.text.in_(_back_buttons()))
async def edit_client_name_back(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None):
    """Back from client name to action selection."""
    data = await state.get_data()
    order = await order_repo.get_by_id(data.get("edit_order_id"))
    if order:
        await _show_edit_action(message, state, lang, order)
    else:
        await state.clear()
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "manager_action_cancelled"), reply_markup=_get_menu(lang, role))


@router.message(EditOrderState.waiting_client_name)
async def edit_order_client_name(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None):
    """Save new client name."""
    text = (message.text or "").strip()
    data = await state.get_data()
    order_id = data.get("edit_order_id")

    if text in _skip_buttons():
        pass
    else:
        await order_repo.update_field(order_id, "client_name", text)

    order = await order_repo.get_by_id(order_id)
    if order:
        await _show_edit_action(message, state, lang, order)
    else:
        await state.clear()
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "manager_action_cancelled"), reply_markup=_get_menu(lang, role))


# ── Vehicle type edit ──

@router.message(EditOrderState.waiting_vehicle_type_edit, F.text.in_(_back_buttons()))
async def edit_vehicle_type_back(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None,
                                 tenant_db: Database | None = None):
    """Back from vehicle type to action selection."""
    data = await state.get_data()
    order = await order_repo.get_by_id(data.get("edit_order_id"))
    if order:
        await _show_edit_action(message, state, lang, order)
    else:
        await state.clear()
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "manager_action_cancelled"), reply_markup=_get_menu(lang, role))


@router.message(EditOrderState.waiting_vehicle_type_edit)
async def edit_order_vehicle_type(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None,
                                  tenant_db: Database | None = None):
    """Change vehicle type and recalc prices."""
    text = (message.text or "").strip()
    data = await state.get_data()
    order_id = data.get("edit_order_id")
    order = await order_repo.get_by_id(order_id) if order_id else None
    if not order:
        await state.clear()
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "error_order_not_found"), reply_markup=_get_menu(lang, role))
        return

    car_types = await _car_types_from_db(tenant_db)
    button_map = data.get("edit_car_type_map") or _car_type_button_map(car_types, lang)
    vehicle_type = button_map.get(text)
    if not vehicle_type:
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "invalid_choice"),
            reply_markup=edit_vehicle_type_menu(lang, car_types))
        return

    await order_repo.update_field(order_id, "vehicle_type", vehicle_type)
    await state.update_data(edit_vehicle_type=vehicle_type)

    selected_ids = data.get("edit_selected_services", [])
    if selected_ids:
        services = await service_repo.get_all_active()
        prices = {s.id: s.prices.get(vehicle_type, 0) for s in services}
        await order_repo.replace_services(order_id, selected_ids, prices, vehicle_type)
    else:
        await order_repo.recalc_total(order_id)

    order = await order_repo.get_by_id(order_id)
    if order:
        await _show_edit_action(message, state, lang, order)
    else:
        await state.clear()
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "manager_action_cancelled"), reply_markup=_get_menu(lang, role))


# ── Services edit ──

@router.message(EditOrderState.selecting_services_edit, F.text.in_(_back_buttons()))
async def edit_services_back(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None):
    """Back from services to action selection."""
    data = await state.get_data()
    order = await order_repo.get_by_id(data.get("edit_order_id"))
    if order:
        await _show_edit_action(message, state, lang, order)
    else:
        await state.clear()
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "manager_action_cancelled"), reply_markup=_get_menu(lang, role))


@router.message(EditOrderState.selecting_services_edit, F.text.in_(_next_buttons()))
async def edit_services_next(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None):
    """Finish services editing and save."""
    data = await state.get_data()
    order_id = data.get("edit_order_id")
    selected_ids = data.get("edit_selected_services", [])
    vehicle_type = data.get("edit_vehicle_type")

    if not selected_ids:
        services = await service_repo.get_all_active()
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "select_at_least_one_service"),
            reply_markup=order_services_menu(lang, services, selected_ids, vehicle_type), parse_mode="HTML")
        return

    if vehicle_type:
        services = await service_repo.get_all_active()
        prices = {s.id: s.prices.get(vehicle_type, 0) for s in services}
        await order_repo.replace_services(order_id, selected_ids, prices, vehicle_type)

    order = await order_repo.get_by_id(order_id)
    if order:
        await _show_edit_action(message, state, lang, order)
    else:
        await state.clear()
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "manager_action_cancelled"), reply_markup=_get_menu(lang, role))


@router.message(EditOrderState.selecting_services_edit)
async def edit_order_toggle_service(message: Message, state: FSMContext, lang: str = "ru"):
    """Toggle service selection during order edit."""
    data = await state.get_data()
    vehicle_type = data.get("edit_vehicle_type", "sedan")
    selected_ids = data.get("edit_selected_services", [])
    if selected_ids is None:
        selected_ids = []
    services = await service_repo.get_all_active()
    text = (message.text or "").strip()

    clean_text = text.replace("✅", "").replace("▫️", "").strip()

    selected_service = None
    for service in services:
        price = service.prices.get(vehicle_type, 0)
        service_name_with_price = f"{service.name} - {int(price):,}".replace(",", " ")
        if clean_text == service_name_with_price:
            selected_service = service
            break

    if not selected_service:
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "invalid_choice"),
            reply_markup=order_services_menu(lang, services, selected_ids, vehicle_type))
        return

    if selected_service.id in selected_ids:
        selected_ids.remove(selected_service.id)
    else:
        selected_ids.append(selected_service.id)

    await state.update_data(edit_selected_services=selected_ids)

    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "ask_services"),
        reply_markup=order_services_menu(lang, services, selected_ids, vehicle_type), parse_mode="HTML")


# ── Employee edit ──

@router.message(EditOrderState.selecting_employee_edit, F.text.in_(_back_buttons()))
async def edit_employee_back(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None):
    """Back from employee to action selection."""
    data = await state.get_data()
    order = await order_repo.get_by_id(data.get("edit_order_id"))
    if order:
        await _show_edit_action(message, state, lang, order)
    else:
        await state.clear()
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "manager_action_cancelled"), reply_markup=_get_menu(lang, role))


@router.message(EditOrderState.selecting_employee_edit)
async def edit_order_employee(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None):
    """Reassign employee for an order."""
    text = (message.text or "").strip()
    data = await state.get_data()
    order_id = data.get("edit_order_id")
    employees = await employee_repo.get_all_active()
    busy_counts = {e.id: await employee_repo.get_active_order_count(e.id) for e in employees}

    employee = None
    for item in employees:
        if text == _employee_button_text(item, busy_counts.get(item.id, 0)):
            employee = item
            break

    if not employee:
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "employee_not_found"),
            reply_markup=order_employee_menu(lang, employees, busy_counts), parse_mode="HTML")
        return

    await order_repo.update_field(order_id, "employee_id", employee.id)

    order = await order_repo.get_by_id(order_id)
    if order:
        await _show_edit_action(message, state, lang, order)
    else:
        await state.clear()
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "manager_action_cancelled"), reply_markup=_get_menu(lang, role))


async def _show_edit_action(message: Message, state: FSMContext, lang: str, order) -> None:
    """Helper: show edit action menu with current order info."""
    data = await state.get_data()
    selected_ids = data.get("edit_selected_services", [])
    services_text = ""
    if selected_ids:
        services = await service_repo.get_all_active()
        svc_map = {s.id: s for s in services}
        for sid in selected_ids:
            s = svc_map.get(sid)
            if s:
                services_text += f"• {s.name}\n"
    services_text = services_text.strip() or "—"

    msg = t(lang, "edit_choose_action",
        order_id=order.id,
        car_number=order.car_number or "—",
        client_name=order.client_name or "—",
        vehicle_type=order.vehicle_type,
        services_text=services_text,
        employee_name=order.employee_name or "—",
        total=format_price(order.total_price),
    )

    await state.set_state(EditOrderState.waiting_edit_action)
    await answer_and_delete_prev(message.bot, state, message,
        msg, reply_markup=edit_order_action_menu(lang), parse_mode="HTML")
