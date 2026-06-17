"""handlers/admin/car_types.py — HEAD-only CRUD for car types."""
from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.utils.keyboard import ReplyKeyboardBuilder

from db.database import Database
from repositories.car_type_repo import CarTypeRepository
from utils.message_cleaner import answer_and_delete_prev
from constants.enums import Role
from utils.i18n import t
from utils.helpers import make_slug
from states.admin_states import AddCarTypeState, EditCarTypeState, DeleteCarTypeState
from keyboards.reply_kb import (
    head_reply_menu,
    car_type_list_menu,
    car_type_actions_menu,
    car_type_edit_field_menu,
    car_type_icon_chooser_menu,
    confirm_reply_menu,
)

router = Router()

BUILTIN_ICONS = ["🚗", "🚙", "🚐", "🚛", "🚌", "🏎️", "🚕", "🛻"]


def _check_head(role: str | None) -> bool:
    return role == Role.HEAD


def _ct_label(ct, lang: str) -> str:
    name = ct.name_ru if lang == "ru" else ct.name_uz
    return f"{ct.icon} {name}"


async def _list_text(lang: str, tenant_db: Database | None) -> str:
    repo = CarTypeRepository(tenant_db)
    types = await repo.get_all()
    if not types:
        return t(lang, "car_type_list_empty")
    lines = []
    for i, ct in enumerate(types, 1):
        builtin = " ⭐" if ct.is_builtin else ""
        active = "" if ct.is_active else " (inactive)"
        name = ct.name_ru if lang == "ru" else ct.name_uz
        lines.append(f"{i}. {ct.icon} {name}{builtin}{active}")
    return t(lang, "car_type_list_title", types="\n".join(lines))


@router.message(StateFilter(None), F.text.in_(["🚗 Типы машин", "🚗 Avtomobil turlari"]))
async def car_types_menu(message: Message, state: FSMContext, lang: str = "ru",
                          role: str | None = None, tenant_db: Database | None = None):
    """Show car types management menu."""
    if not _check_head(role):
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "access_denied"), reply_markup=head_reply_menu(lang))
        return

    text = await _list_text(lang, tenant_db)
    await answer_and_delete_prev(message.bot, state, message,
        text, reply_markup=car_type_actions_menu(lang), parse_mode="HTML")


# ── Add ─────────────────────────────────────────────────────────

@router.message(StateFilter(None), F.text.in_(["➕ Добавить тип", "➕ Tur qo'shish"]))
async def add_car_type_start(message: Message, state: FSMContext, lang: str = "ru",
                              role: str | None = None):
    """Start add car type flow."""
    if not _check_head(role):
        return
    await state.set_state(AddCarTypeState.waiting_name_ru)
    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "btn_cancel"))
    b.adjust(1)
    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "car_type_prompt_name_ru"),
        reply_markup=b.as_markup(resize_keyboard=True), parse_mode="HTML")


@router.message(AddCarTypeState.waiting_name_ru)
async def process_add_name_ru(message: Message, state: FSMContext, lang: str = "ru",
                               tenant_db: Database | None = None):
    text = (message.text or "").strip()
    if text in [t("ru", "btn_cancel"), t("uz", "btn_cancel")]:
        await state.clear()
        return await car_types_menu(message, state, lang, Role.HEAD, tenant_db)

    if len(text) < 1:
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "car_type_prompt_name_ru"),
            reply_markup=ReplyKeyboardBuilder().button(text=t(lang, "btn_cancel")).as_markup(resize_keyboard=True),
            parse_mode="HTML")
        return

    await state.update_data(name_ru=text)
    await state.set_state(AddCarTypeState.waiting_name_uz)
    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "btn_cancel"))
    b.adjust(1)
    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "car_type_prompt_name_uz"),
        reply_markup=b.as_markup(resize_keyboard=True), parse_mode="HTML")


@router.message(AddCarTypeState.waiting_name_uz)
async def process_add_name_uz(message: Message, state: FSMContext, lang: str = "ru",
                               tenant_db: Database | None = None):
    text = (message.text or "").strip()
    if text in [t("ru", "btn_cancel"), t("uz", "btn_cancel")]:
        await state.clear()
        return await car_types_menu(message, state, lang, Role.HEAD, tenant_db)

    if len(text) < 1:
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "car_type_prompt_name_uz"),
            reply_markup=ReplyKeyboardBuilder().button(text=t(lang, "btn_cancel")).as_markup(resize_keyboard=True),
            parse_mode="HTML")
        return

    await state.update_data(name_uz=text)
    await state.set_state(AddCarTypeState.waiting_icon)
    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "car_type_prompt_icon"),
        reply_markup=car_type_icon_chooser_menu(lang))


@router.message(AddCarTypeState.waiting_icon)
async def process_add_icon(message: Message, state: FSMContext, lang: str = "ru",
                            tenant_db: Database | None = None):
    text = (message.text or "").strip()
    if text in [t("ru", "btn_cancel"), t("uz", "btn_cancel")]:
        await state.clear()
        return await car_types_menu(message, state, lang, Role.HEAD, tenant_db)

    if not text or len(text) > 10:
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "car_type_prompt_icon"),
            reply_markup=car_type_icon_chooser_menu(lang))
        return

    data = await state.get_data()
    name_ru = data["name_ru"]
    name_uz = data["name_uz"]
    slug = make_slug(name_ru)

    repo = CarTypeRepository(tenant_db)

    existing = await repo.get_by_slug(slug)
    if existing:
        # Append suffix if slug taken
        import random
        slug = f"{slug}-{random.randint(100, 999)}"

    await repo.add(slug, name_ru, name_uz, text)
    await state.clear()

    text = t(lang, "car_type_added", name=f"{text} {name_ru}")
    text += "\n\n" + await _list_text(lang, tenant_db)
    await answer_and_delete_prev(message.bot, state, message,
        text, reply_markup=car_type_actions_menu(lang), parse_mode="HTML")


# ── Edit ────────────────────────────────────────────────────────

@router.message(StateFilter(None), F.text.in_(["✏️ Изменить тип", "✏️ Turni tahrirlash"]))
async def edit_car_type_start(message: Message, state: FSMContext, lang: str = "ru",
                               role: str | None = None, tenant_db: Database | None = None):
    if not _check_head(role):
        return
    repo = CarTypeRepository(tenant_db)
    types = await repo.get_all_active()
    selected = None
    for ct in types:
        if (message.text or "").strip() == _ct_label(ct, lang):
            selected = ct
            break

    if not selected:
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "invalid_choice"),
            reply_markup=car_type_list_menu(lang, types), parse_mode="HTML")
        return

    await state.update_data(edit_ct_id=selected.id, edit_ct=selected)
    await state.set_state(EditCarTypeState.waiting_field)
    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "car_type_edit_field", name=_ct_label(selected, lang)),
        reply_markup=car_type_edit_field_menu(lang, selected))


@router.message(EditCarTypeState.waiting_field)
async def process_edit_field(message: Message, state: FSMContext, lang: str = "ru",
                              tenant_db: Database | None = None):
    text = (message.text or "").strip()
    if text in [t("ru", "btn_back"), t("uz", "btn_back")]:
        await state.clear()
        return await car_types_menu(message, state, lang, Role.HEAD, tenant_db)

    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "btn_cancel"))
    b.adjust(1)
    cancel_kb = b.as_markup(resize_keyboard=True)

    if text in [t(lang, "car_type_edit_name_ru")]:
        await state.set_state(EditCarTypeState.waiting_name_ru)
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "car_type_prompt_name_ru"),
            reply_markup=cancel_kb, parse_mode="HTML")
    elif text in [t(lang, "car_type_edit_name_uz")]:
        await state.set_state(EditCarTypeState.waiting_name_uz)
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "car_type_prompt_name_uz"),
            reply_markup=cancel_kb, parse_mode="HTML")
    elif text in [t(lang, "car_type_edit_icon")]:
        await state.set_state(EditCarTypeState.waiting_icon)
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "car_type_prompt_icon"),
            reply_markup=car_type_icon_chooser_menu(lang))
    else:
        data = await state.get_data()
        ct = data.get("edit_ct")
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "invalid_choice"),
            reply_markup=car_type_edit_field_menu(lang, ct))


@router.message(EditCarTypeState.waiting_name_ru)
async def process_edit_name_ru(message: Message, state: FSMContext, lang: str = "ru",
                                tenant_db: Database | None = None):
    text = (message.text or "").strip()
    if text in [t("ru", "btn_cancel"), t("uz", "btn_cancel")]:
        await state.clear()
        return await car_types_menu(message, state, lang, Role.HEAD, tenant_db)

    if len(text) < 1:
        return

    data = await state.get_data()
    ct = data.get("edit_ct")
    await CarTypeRepository(tenant_db).update(ct.id, text, ct.name_uz, ct.icon)
    await state.clear()
    text = t(lang, "car_type_edited", name=f"{ct.icon} {text}")
    text += "\n\n" + await _list_text(lang, tenant_db)
    await answer_and_delete_prev(message.bot, state, message,
        text, reply_markup=car_type_actions_menu(lang), parse_mode="HTML")


@router.message(EditCarTypeState.waiting_name_uz)
async def process_edit_name_uz(message: Message, state: FSMContext, lang: str = "ru",
                                tenant_db: Database | None = None):
    text = (message.text or "").strip()
    if text in [t("ru", "btn_cancel"), t("uz", "btn_cancel")]:
        await state.clear()
        return await car_types_menu(message, state, lang, Role.HEAD, tenant_db)

    if len(text) < 1:
        return

    data = await state.get_data()
    ct = data.get("edit_ct")
    await CarTypeRepository(tenant_db).update(ct.id, ct.name_ru, text, ct.icon)
    await state.clear()
    text = t(lang, "car_type_edited", name=f"{ct.icon} {text}")
    text += "\n\n" + await _list_text(lang, tenant_db)
    await answer_and_delete_prev(message.bot, state, message,
        text, reply_markup=car_type_actions_menu(lang), parse_mode="HTML")


@router.message(EditCarTypeState.waiting_icon)
async def process_edit_icon(message: Message, state: FSMContext, lang: str = "ru",
                             tenant_db: Database | None = None):
    text = (message.text or "").strip()
    if text in [t("ru", "btn_cancel"), t("uz", "btn_cancel")]:
        await state.clear()
        return await car_types_menu(message, state, lang, Role.HEAD, tenant_db)

    if not text or len(text) > 10:
        return

    data = await state.get_data()
    ct = data.get("edit_ct")
    await CarTypeRepository(tenant_db).update(ct.id, ct.name_ru, ct.name_uz, text)
    await state.clear()
    text = t(lang, "car_type_edited", name=f"{text} {ct.name_ru}")
    text += "\n\n" + await _list_text(lang, tenant_db)
    await answer_and_delete_prev(message.bot, state, message,
        text, reply_markup=car_type_actions_menu(lang), parse_mode="HTML")


# ── Delete ──────────────────────────────────────────────────────

@router.message(StateFilter(None), F.text.in_(["🗑 Удалить тип", "🗑 Turni o'chirish"]))
async def delete_car_type_start(message: Message, state: FSMContext, lang: str = "ru",
                                 role: str | None = None, tenant_db: Database | None = None):
    if not _check_head(role):
        return
    repo = CarTypeRepository(tenant_db)
    types = await repo.get_all_active()
    if not types:
        text = await _list_text(lang, tenant_db)
        await answer_and_delete_prev(message.bot, state, message,
            text, reply_markup=car_type_actions_menu(lang), parse_mode="HTML")
        return

    await state.set_state(DeleteCarTypeState.waiting_select)
    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "car_type_select_for_delete"),
        reply_markup=car_type_list_menu(lang, types), parse_mode="HTML")


@router.message(DeleteCarTypeState.waiting_select)
async def process_delete_select(message: Message, state: FSMContext, lang: str = "ru",
                                tenant_db: Database | None = None):
    text = (message.text or "").strip()
    if text in [t("ru", "btn_back"), t("uz", "btn_back")]:
        await state.clear()
        return await car_types_menu(message, state, lang, Role.HEAD, tenant_db)

    repo = CarTypeRepository(tenant_db)
    types = await repo.get_all_active()
    selected = None
    for ct in types:
        if text == _ct_label(ct, lang):
            selected = ct
            break

    if not selected:
        await answer_and_delete_prev(message.bot, state, message,
            t(lang, "invalid_choice"),
            reply_markup=car_type_list_menu(lang, types), parse_mode="HTML")
        return

    if selected.is_builtin:
        text = t(lang, "car_type_cant_delete_builtin", name=_ct_label(selected, lang))
        await answer_and_delete_prev(message.bot, state, message,
            text, reply_markup=car_type_actions_menu(lang), parse_mode="HTML")
        await state.clear()
        return

    if await repo.is_used_in_orders(selected.slug) or await repo.is_used_in_prices(selected.slug):
        text = t(lang, "car_type_cant_delete_used", name=_ct_label(selected, lang))
        await answer_and_delete_prev(message.bot, state, message,
            text, reply_markup=car_type_actions_menu(lang), parse_mode="HTML")
        await state.clear()
        return

    await state.update_data(delete_ct_id=selected.id, delete_ct=selected)
    await state.set_state(DeleteCarTypeState.waiting_confirm)
    await answer_and_delete_prev(message.bot, state, message,
        t(lang, "car_type_confirm_delete", name=_ct_label(selected, lang)),
        reply_markup=confirm_reply_menu(lang), parse_mode="HTML")


@router.message(DeleteCarTypeState.waiting_confirm)
async def process_delete_confirm(message: Message, state: FSMContext, lang: str = "ru",
                                 tenant_db: Database | None = None):
    text = (message.text or "").strip().lower()
    yes_labels = ["✅ да", "✅ ha", "да", "ha"]
    data = await state.get_data()
    ct = data.get("delete_ct")
    repo = CarTypeRepository(tenant_db)

    if any(text.startswith(y) for y in yes_labels):
        await repo.deactivate(data["delete_ct_id"])
        result = t(lang, "car_type_deleted", name=_ct_label(ct, lang))
    else:
        result = "❌ " + (t(lang, "manager_action_cancelled") if lang == "ru" else t(lang, "manager_action_cancelled"))

    await state.clear()
    result += "\n\n" + await _list_text(lang, tenant_db)
    await answer_and_delete_prev(message.bot, state, message,
        result, reply_markup=car_type_actions_menu(lang), parse_mode="HTML")
