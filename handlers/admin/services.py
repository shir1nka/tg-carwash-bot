"""handlers/admin/services.py — Service management with UI buttons"""
from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.utils.keyboard import ReplyKeyboardBuilder

from db.database import Database
from repositories.service_repo import service_repo
from repositories.car_type_repo import CarTypeRepository
from utils.message_cleaner import answer_and_delete_prev
from services.service_service import create_service_with_prices
from keyboards.reply_kb import head_reply_menu, manager_reply_menu, confirm_reply_menu
from constants.enums import Role
from utils.helpers import parse_price, format_price
from utils.i18n import t
from states.admin_states import AddServiceState, ManageServiceState, ConfirmDeleteState
from entities.models import CarType

router = Router()

_CAR_ICONS = ["🚗", "🚙", "🚐", "🚛", "🚌", "🏎", "🚕", "🛻"]

async def _car_types_from_db(tenant_db: Database | None) -> list[CarType]:
    repo = CarTypeRepository(tenant_db)
    return await repo.get_all_active()

def _check_access(role: str | None) -> bool:
    return role in (Role.HEAD, Role.MANAGER)

def _get_menu(lang: str, role: str | None):
    if role == Role.MANAGER:
        return manager_reply_menu(lang)
    return head_reply_menu(lang)

def _service_actions_menu(lang: str):
    b = ReplyKeyboardBuilder()
    b.button(text="➕ Добавить услугу" if lang == "ru" else "➕ Xizmat qo'shish")
    b.button(text="📝 Изменить услугу" if lang == "ru" else "📝 Xizmatni o'zgartirish")
    b.button(text="🗑 Удалить услугу" if lang == "ru" else "🗑 Xizmatni o'chirish")
    b.button(text="⬅️ Назад" if lang == "ru" else "⬅️ Orqaga")
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)

def _cancel_menu(lang: str):
    """Menu with cancel button for input flows"""
    b = ReplyKeyboardBuilder()
    b.button(text="❌ Отмена" if lang == "ru" else "❌ Bekor qilish")
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)

def _service_list_menu(lang: str, services: list):
    b = ReplyKeyboardBuilder()
    for service in services:
        b.button(text=f"🗑 {service.name}")
    b.button(text="⬅️ Назад" if lang == "ru" else "⬅️ Orqaga")
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)

def _edit_service_list_menu(lang: str, services: list):
    b = ReplyKeyboardBuilder()
    for service in services:
        b.button(text=f"📝 {service.name}")
    b.button(text="⬅️ Назад" if lang == "ru" else "⬅️ Orqaga")
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)

def _edit_type_menu(lang: str):
    b = ReplyKeyboardBuilder()
    b.button(text="✏️ Изменить имя" if lang == "ru" else "✏️ Nomini o'zgartirish")
    b.button(text="💵 Изменить цены" if lang == "ru" else "💵 Narxlarni o'zgartirish")
    b.button(text="⬅️ Назад" if lang == "ru" else "⬅️ Orqaga")
    b.adjust(1, 1, 1)
    return b.as_markup(resize_keyboard=True)

def _price_edit_menu(lang: str):
    b = ReplyKeyboardBuilder()
    b.button(text="🚫 Оставить без изменений" if lang == "ru" else "🚫 O'zgartirmaslik")
    b.button(text="❌ Отмена" if lang == "ru" else "❌ Bekor qilish")
    b.button(text="⬅️ Назад" if lang == "ru" else "⬅️ Orqaga")
    b.adjust(1, 1, 1)
    return b.as_markup(resize_keyboard=True)

def _add_service_menu(lang: str):
    b = ReplyKeyboardBuilder()
    b.button(text="❌ Отмена" if lang == "ru" else "❌ Bekor qilish")
    b.button(text="⬅️ Назад" if lang == "ru" else "⬅️ Orqaga")
    b.adjust(1, 1)
    return b.as_markup(resize_keyboard=True)

def _format_services_list(lang: str, services: list, car_types: list[CarType]) -> str:
    if not services:
        return "📋 <b>Услуг нет</b>" if lang == "ru" else "📋 <b>Xizmatlar yo'q</b>"
    
    text = "📋 <b>Список услуг:</b>\n\n" if lang == "ru" else "📋 <b>Xizmatlar ro'yxati:</b>\n\n"
    for i, service in enumerate(services, 1):
        text += f"<b>{i}. {service.name}</b>\n"
        for ct in car_types:
            price = service.prices.get(ct.slug, 0)
            name = ct.name_ru if lang == "ru" else ct.name_uz
            text += f"   {ct.icon} {name}: <code>{format_price(price)}</code>\n"
        text += "\n"
    return text

@router.message(StateFilter(None), F.text.in_(["💰 Услуги и цены", "💰 Xizmatlar va narxlar"]))
async def list_services(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None,
                        tenant_db: Database | None = None):
    """Show services submenu"""
    if not _check_access(role):
        menu = _get_menu(lang, role)
        await answer_and_delete_prev(message.bot, state, message,t(lang, "access_denied"), reply_markup=menu, parse_mode="HTML")
        return

    car_types = await _car_types_from_db(tenant_db)
    services = await service_repo.get_all_active()
    text = _format_services_list(lang, services, car_types)
    
    await answer_and_delete_prev(message.bot, state, message,text, reply_markup=_service_actions_menu(lang), parse_mode="HTML")


@router.message(StateFilter(None), F.text.in_(["➕ Добавить услугу", "➕ Xizmat qo'shish"]))
async def add_service_start(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None,
                            tenant_db: Database | None = None):
    """Start add service flow"""
    if not _check_access(role):
        menu = _get_menu(lang, role)
        await answer_and_delete_prev(message.bot, state, message,t(lang, "access_denied"), reply_markup=menu)
        return

    await state.set_state(AddServiceState.waiting_name)
    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "ask_service_name"),
        reply_markup=_cancel_menu(lang),
        parse_mode="HTML"
    )

@router.message(AddServiceState.waiting_name)
async def process_service_name(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None,
                               tenant_db: Database | None = None):
    """Process service name, then start dynamic price entry loop."""
    text = message.text.strip()
    
    if text in ["⬅️ Назад", "⬅️ Orqaga"]:
        await state.clear()
        car_types = await _car_types_from_db(tenant_db)
        services = await service_repo.get_all_active()
        await answer_and_delete_prev(message.bot, state, message,
            _format_services_list(lang, services, car_types),
            reply_markup=_service_actions_menu(lang), parse_mode="HTML")
        return
    
    if text in ["❌ Отмена", "❌ Bekor qilish"]:
        await state.clear()
        car_types = await _car_types_from_db(tenant_db)
        services = await service_repo.get_all_active()
        await answer_and_delete_prev(message.bot, state, message,
            _format_services_list(lang, services, car_types),
            reply_markup=_service_actions_menu(lang), parse_mode="HTML")
        return
    
    name = text
    if not name or len(name) < 2:
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "error_nan"),
            reply_markup=_add_service_menu(lang),
            parse_mode="HTML"
        )
        return

    car_types = await _car_types_from_db(tenant_db)
    if not car_types:
        await answer_and_delete_prev(message.bot, state, message,
            "❌ Нет доступных типов машин. Сначала добавьте типы." if lang == "ru" else "❌ Avtomobil turlari mavjud emas. Avval turlarni qo'shing.",
            reply_markup=_service_actions_menu(lang), parse_mode="HTML")
        return

    await state.update_data(srv_name=name, prices={}, car_type_index=0)
    ct = car_types[0]
    ct_name = ct.name_ru if lang == "ru" else ct.name_uz
    await state.set_state(AddServiceState.waiting_price)
    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "ask_price_for_type", type_name=f"{ct.icon} {ct_name}"),
        reply_markup=_add_service_menu(lang),
        parse_mode="HTML"
    )

@router.message(AddServiceState.waiting_price)
async def process_service_price(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None,
                                tenant_db: Database | None = None):
    """Process price for current car type, advance or finish."""
    text = message.text.strip()
    car_types = await _car_types_from_db(tenant_db)
    data = await state.get_data()
    idx = data.get("car_type_index", 0)

    if text in ["⬅️ Назад", "⬅️ Orqaga"]:
        if idx > 0:
            prev_idx = idx - 1
            ct = car_types[prev_idx]
            ct_name = ct.name_ru if lang == "ru" else ct.name_uz
            await state.update_data(car_type_index=prev_idx)
            await answer_and_delete_prev(message.bot, state, message,
                t(lang, "ask_price_for_type", type_name=f"{ct.icon} {ct_name}"),
                reply_markup=_add_service_menu(lang), parse_mode="HTML")
        else:
            await state.set_state(AddServiceState.waiting_name)
            await answer_and_delete_prev(message.bot, state, message,
                t(lang, "ask_service_name"),
                reply_markup=_add_service_menu(lang), parse_mode="HTML")
        return
    
    if text in ["❌ Отмена", "❌ Bekor qilish"]:
        await state.clear()
        services = await service_repo.get_all_active()
        await answer_and_delete_prev(message.bot, state, message,
            _format_services_list(lang, services, car_types),
            reply_markup=_service_actions_menu(lang), parse_mode="HTML")
        return
    
    try:
        price = parse_price(text)
    except ValueError:
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "error_nan"),
            reply_markup=_add_service_menu(lang),
            parse_mode="HTML"
        )
        return

    prices = dict(data.get("prices", {}))
    prices[car_types[idx].slug] = price
    next_idx = idx + 1

    if next_idx < len(car_types):
        # More car types to price
        ct = car_types[next_idx]
        ct_name = ct.name_ru if lang == "ru" else ct.name_uz
        await state.update_data(prices=prices, car_type_index=next_idx)
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "ask_price_for_type", type_name=f"{ct.icon} {ct_name}"),
            reply_markup=_add_service_menu(lang), parse_mode="HTML")
    else:
        # All prices collected — create service
        name = data.get("srv_name")
        await create_service_with_prices(name, prices)
        await state.clear()
        
        services = await service_repo.get_all_active()
        text = _format_services_list(lang, services, car_types)
        text += "\n✅ <b>Услуга успешно добавлена!</b>" if lang == "ru" else "\n✅ <b>Xizmat muvaffaqiyatli qo'shildi!</b>"
        await answer_and_delete_prev(message.bot, state, message,text, reply_markup=_service_actions_menu(lang), parse_mode="HTML")

@router.message(StateFilter(None), F.text.in_(["📝 Изменить услугу", "📝 Xizmatni o'zgartirish"]))
async def edit_service_start(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None,
                             tenant_db: Database | None = None):
    """Start edit service flow"""
    if not _check_access(role):
        menu = _get_menu(lang, role)
        await answer_and_delete_prev(message.bot, state, message,t(lang, "access_denied"), reply_markup=menu)
        return

    car_types = await _car_types_from_db(tenant_db)
    services = await service_repo.get_all_active()
    if not services:
        await answer_and_delete_prev(message.bot, state, message,
            _format_services_list(lang, services, car_types),
            reply_markup=_service_actions_menu(lang), parse_mode="HTML")
        return

    await state.set_state(ManageServiceState.waiting_select_for_edit)
    text = "✏️ <b>Выберите услугу для изменения:</b>" if lang == "ru" else "✏️ <b>O'zgartirish uchun xizmatni tanlang:</b>"
    await answer_and_delete_prev(message.bot, state, message,text, reply_markup=_edit_service_list_menu(lang, services), parse_mode="HTML")

@router.message(ManageServiceState.waiting_select_for_edit)
async def process_edit_service_selection(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None,
                                         tenant_db: Database | None = None):
    """Select service to edit and show edit type menu"""
    text = message.text.strip()
    car_types = await _car_types_from_db(tenant_db)
    
    if text in ["⬅️ Назад", "⬅️ Orqaga"]:
        await state.clear()
        services = await service_repo.get_all_active()
        await answer_and_delete_prev(message.bot, state, message,
            _format_services_list(lang, services, car_types),
            reply_markup=_service_actions_menu(lang), parse_mode="HTML")
        return

    service_name = text.replace("📝 ", "").strip()
    
    services = await service_repo.get_all_active()
    service = next((s for s in services if s.name == service_name), None)
    
    if not service:
        await answer_and_delete_prev(message.bot, state, message,
            "❌ <b>Услуга не найдена</b>" if lang == "ru" else "❌ <b>Xizmat topilmadi</b>",
            reply_markup=_edit_service_list_menu(lang, services),
            parse_mode="HTML"
        )
        return

    await state.update_data(service_id=service.id, service_name=service.name, current_prices=service.prices)
    await state.set_state(ManageServiceState.waiting_choose_edit_type)
    
    text = f"📝 <b>Выбранная услуга:</b> {service.name}\n\n" + \
           ("Что вы хотите изменить?" if lang == "ru" else "Nimani o'zgartirmoqchisiz?")
    await answer_and_delete_prev(message.bot, state, message,text, reply_markup=_edit_type_menu(lang), parse_mode="HTML")

@router.message(ManageServiceState.waiting_choose_edit_type)
async def process_choose_edit_type(message: Message, state: FSMContext, lang: str = "ru",
                                   tenant_db: Database | None = None):
    """Process choice of what to edit - name or prices"""
    text = message.text.strip()
    car_types = await _car_types_from_db(tenant_db)
    
    if text in ["⬅️ Назад", "⬅️ Orqaga"]:
        await state.set_state(ManageServiceState.waiting_select_for_edit)
        services = await service_repo.get_all_active()
        text = "✏️ <b>Выберите услугу для изменения:</b>" if lang == "ru" else "✏️ <b>O'zgartirish uchun xizmatni tanlang:</b>"
        await answer_and_delete_prev(message.bot, state, message,text, reply_markup=_edit_service_list_menu(lang, services), parse_mode="HTML")
        return
    
    if text in ["🚫 Оставить без изменений", "🚫 O'zgartirmaslik"]:
        await state.clear()
        services = await service_repo.get_all_active()
        await answer_and_delete_prev(message.bot, state, message,
            _format_services_list(lang, services, car_types),
            reply_markup=_service_actions_menu(lang), parse_mode="HTML")
        return
    
    if text in ["❌ Отмена", "❌ Bekor qilish"]:
        await state.clear()
        services = await service_repo.get_all_active()
        await answer_and_delete_prev(message.bot, state, message,
            _format_services_list(lang, services, car_types),
            reply_markup=_service_actions_menu(lang), parse_mode="HTML")
        return
    
    data = await state.get_data()
    service_name = data.get("service_name")
    
    if text in ["✏️ Изменить имя", "✏️ Nomini o'zgartirish"]:
        await state.set_state(ManageServiceState.waiting_new_name)
        text = f"✏️ <b>Текущее название:</b> {service_name}\n\n" + \
               ("Введите новое название:" if lang == "ru" else "Yangi nomini kiriting:")
        await answer_and_delete_prev(message.bot, state, message,text, reply_markup=_cancel_menu(lang), parse_mode="HTML")
        
    elif text in ["💵 Изменить цены", "💵 Narxlarni o'zgartirish"]:
        if not car_types:
            await answer_and_delete_prev(message.bot, state, message,
                "❌ Нет типов машин для установки цен." if lang == "ru" else "❌ Narx belgilash uchun avtomobil turlari mavjud emas.",
                reply_markup=_edit_type_menu(lang), parse_mode="HTML")
            return
        current_prices = data.get("current_prices", {})
        ct = car_types[0]
        ct_name = ct.name_ru if lang == "ru" else ct.name_uz
        await state.update_data(car_type_index=0, prices=dict(current_prices))
        await state.set_state(ManageServiceState.waiting_price)
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "ask_price_for_type", type_name=f"{ct.icon} {ct_name}"),
            reply_markup=_price_edit_menu(lang), parse_mode="HTML")
        
    else:
        await answer_and_delete_prev(message.bot, state, message,
            "❌ <b>Неверный выбор</b>" if lang == "ru" else "❌ <b>Noto'g'ri tanlov</b>",
            reply_markup=_edit_type_menu(lang),
            parse_mode="HTML"
        )

@router.message(ManageServiceState.waiting_new_name)
async def process_edit_service_name(message: Message, state: FSMContext, lang: str = "ru",
                                    tenant_db: Database | None = None):
    """Process new service name"""
    text = message.text.strip()
    car_types = await _car_types_from_db(tenant_db)
    if text in ["❌ Отмена", "❌ Bekor qilish"]:
        await state.clear()
        services = await service_repo.get_all_active()
        await answer_and_delete_prev(message.bot, state, message,
            _format_services_list(lang, services, car_types),
            reply_markup=_service_actions_menu(lang), parse_mode="HTML")
        return
    
    new_name = text
    if not new_name or len(new_name) < 2:
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "error_nan"),
            reply_markup=_cancel_menu(lang),
            parse_mode="HTML"
        )
        return

    data = await state.get_data()
    service_id = data.get("service_id")
    await service_repo.update_name(service_id, new_name)
    
    await state.clear()
    services = await service_repo.get_all_active()
    text = _format_services_list(lang, services, car_types)
    text += f"\n✅ <b>Название услуги изменено на '{new_name}'!</b>" if lang == "ru" else f"\n✅ <b>Xizmat nomi '{new_name}' ga o'zgartirildi!</b>"
    
    await answer_and_delete_prev(message.bot, state, message,text, reply_markup=_service_actions_menu(lang), parse_mode="HTML")

@router.message(ManageServiceState.waiting_price)
async def process_edit_price(message: Message, state: FSMContext, lang: str = "ru",
                             tenant_db: Database | None = None):
    """Process price for current car type during edit, advance or finish."""
    text = message.text.strip()
    car_types = await _car_types_from_db(tenant_db)
    data = await state.get_data()
    idx = data.get("car_type_index", 0)
    service_id = data.get("service_id")
    service_name = data.get("service_name")

    if text in ["⬅️ Назад", "⬅️ Orqaga"]:
        if idx > 0:
            prev_idx = idx - 1
            ct = car_types[prev_idx]
            ct_name = ct.name_ru if lang == "ru" else ct.name_uz
            await state.update_data(car_type_index=prev_idx)
            await answer_and_delete_prev(message.bot, state, message,
                t(lang, "ask_price_for_type", type_name=f"{ct.icon} {ct_name}"),
                reply_markup=_price_edit_menu(lang), parse_mode="HTML")
        else:
            await state.set_state(ManageServiceState.waiting_choose_edit_type)
            text = f"📝 <b>Выбранная услуга:</b> {service_name}\n\n" + \
                   ("Что вы хотите изменить?" if lang == "ru" else "Nimani o'zgartirmoqchisiz?")
            await answer_and_delete_prev(message.bot, state, message,text, reply_markup=_edit_type_menu(lang), parse_mode="HTML")
        return

    if text in ["🚫 Оставить без изменений", "🚫 O'zgartirmaslik"]:
        # Skip this car type
        prices = dict(data.get("prices", {}))
        if car_types[idx].slug not in prices:
            prices[car_types[idx].slug] = data.get("current_prices", {}).get(car_types[idx].slug, 0)
        next_idx = idx + 1
        if next_idx < len(car_types):
            ct = car_types[next_idx]
            ct_name = ct.name_ru if lang == "ru" else ct.name_uz
            await state.update_data(prices=prices, car_type_index=next_idx)
            await answer_and_delete_prev(message.bot, state, message,
                t(lang, "ask_price_for_type", type_name=f"{ct.icon} {ct_name}"),
                reply_markup=_price_edit_menu(lang), parse_mode="HTML")
        else:
            await state.clear()
            services = await service_repo.get_all_active()
            text = _format_services_list(lang, services, car_types)
            text += f"\n✅ <b>Услуга '{service_name}' успешно изменена!</b>" if lang == "ru" else f"\n✅ <b>'{service_name}' xizmati muvaffaqiyatli o'zgartirildi!</b>"
            await answer_and_delete_prev(message.bot, state, message,text, reply_markup=_service_actions_menu(lang), parse_mode="HTML")
        return
    
    if text in ["❌ Отмена", "❌ Bekor qilish"]:
        await state.clear()
        services = await service_repo.get_all_active()
        await answer_and_delete_prev(message.bot, state, message,
            _format_services_list(lang, services, car_types),
            reply_markup=_service_actions_menu(lang), parse_mode="HTML")
        return
    
    try:
        price = parse_price(text)
    except ValueError:
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "error_nan"),
            reply_markup=_price_edit_menu(lang),
            parse_mode="HTML"
        )
        return

    # Save price to DB immediately
    await service_repo.set_price(service_id, car_types[idx].slug, price)
    prices = dict(data.get("prices", {}))
    prices[car_types[idx].slug] = price
    next_idx = idx + 1

    if next_idx < len(car_types):
        ct = car_types[next_idx]
        ct_name = ct.name_ru if lang == "ru" else ct.name_uz
        await state.update_data(prices=prices, car_type_index=next_idx)
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "ask_price_for_type", type_name=f"{ct.icon} {ct_name}"),
            reply_markup=_price_edit_menu(lang), parse_mode="HTML")
    else:
        await state.clear()
        services = await service_repo.get_all_active()
        text = _format_services_list(lang, services, car_types)
        text += f"\n✅ <b>Услуга '{service_name}' успешно изменена!</b>" if lang == "ru" else f"\n✅ <b>'{service_name}' xizmati muvaffaqiyatli o'zgartirildi!</b>"
        await answer_and_delete_prev(message.bot, state, message,text, reply_markup=_service_actions_menu(lang), parse_mode="HTML")

@router.message(StateFilter(None), F.text.in_(["🗑 Удалить услугу", "🗑 Xizmatni o'chirish"]))
async def delete_service_start(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None,
                               tenant_db: Database | None = None):
    """Start delete service flow"""
    if not _check_access(role):
        menu = _get_menu(lang, role)
        await answer_and_delete_prev(message.bot, state, message,t(lang, "access_denied"), reply_markup=menu)
        return

    car_types = await _car_types_from_db(tenant_db)
    services = await service_repo.get_all_active()
    if not services:
        await answer_and_delete_prev(message.bot, state, message,
            _format_services_list(lang, services, car_types),
            reply_markup=_service_actions_menu(lang), parse_mode="HTML")
        return

    await state.set_state(ManageServiceState.waiting_select_for_delete)
    text = t(lang, "del_service")
    await answer_and_delete_prev(message.bot, state, message,text, reply_markup=_service_list_menu(lang, services), parse_mode="HTML")

@router.message(ManageServiceState.waiting_select_for_delete)
async def process_delete_service(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None,
                                 tenant_db: Database | None = None):
    """Select service for deletion -> ask confirmation"""
    text = message.text.strip()
    car_types = await _car_types_from_db(tenant_db)
    
    if text in ["⬅️ Назад", "⬅️ Orqaga"]:
        await state.clear()
        services = await service_repo.get_all_active()
        await answer_and_delete_prev(message.bot, state, message,
            _format_services_list(lang, services, car_types),
            reply_markup=_service_actions_menu(lang), parse_mode="HTML")
        return

    service_name = text.replace("🗑 ", "").strip()
    
    services = await service_repo.get_all_active()
    service = next((s for s in services if s.name == service_name), None)
    
    if not service:
        await answer_and_delete_prev(message.bot, state, message,
            "❌ <b>Услуга не найдена</b>" if lang == "ru" else "❌ <b>Xizmat topilmadi</b>",
            reply_markup=_service_list_menu(lang, services),
            parse_mode="HTML"
        )
        return

    await state.update_data(delete_service_id=service.id, delete_service_name=service.name)
    await state.set_state(ConfirmDeleteState.waiting_service_delete)
    confirm_text = t(lang, "service_delete_confirm", name=service.name)
    await answer_and_delete_prev(message.bot, state, message,confirm_text, reply_markup=confirm_reply_menu(lang), parse_mode="HTML")

@router.message(ConfirmDeleteState.waiting_service_delete)
async def process_confirm_delete_service(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None,
                                         tenant_db: Database | None = None):
    """Confirm or cancel service deletion"""
    text = message.text.strip().lower()
    car_types = await _car_types_from_db(tenant_db)
    yes_labels = ["✅ да", "✅ ha", "да", "ha"]
    no_labels = ["❌ нет", "❌ yo'q", "нет", "yo'q"]

    if any(text.startswith(y) for y in yes_labels):
        data = await state.get_data()
        service_id = data.get("delete_service_id")
        service_name = data.get("delete_service_name")
        await service_repo.deactivate(service_id)
        await state.clear()
        remaining_services = await service_repo.get_all_active()
        result_text = _format_services_list(lang, remaining_services, car_types)
        result_text += f"\n✅ <b>Услуга '{service_name}' удалена!</b>" if lang == "ru" else f"\n✅ <b>'{service_name}' xizmati o'chirildi!</b>"
        await answer_and_delete_prev(message.bot, state, message,result_text, reply_markup=_service_actions_menu(lang), parse_mode="HTML")
    else:
        await state.clear()
        services = await service_repo.get_all_active()
        result_text = _format_services_list(lang, services, car_types)
        result_text += "\n❌ <b>Удаление отменено.</b>" if lang == "ru" else "\n❌ <b>O'chirish bekor qilindi.</b>"
        await answer_and_delete_prev(message.bot, state, message,result_text, reply_markup=_service_actions_menu(lang), parse_mode="HTML")

@router.message(F.text.in_(["⬅️ Назад", "⬅️ Orqaga"]))
async def back_to_main(message: Message, state: FSMContext, lang: str = "ru", role: str | None = None):
    """Return to main menu"""
    await state.clear()
    menu = _get_menu(lang, role)
    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "manager_action_cancelled"),
        reply_markup=menu
    )