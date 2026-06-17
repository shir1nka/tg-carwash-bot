"""
handlers/admin_saas.py — SaaS owner admin panel.

Commands (only for SAAS_ADMIN_ID):
  /add_tenant <name> <slug> <login> <password>  — create new carwash
  /list_tenants                                  — list all tenants
  /disable_tenant <slug>                         — deactivate tenant
  /enable_tenant <slug>                          — reactivate tenant
  /tenant_info <slug>                            — show tenant details
  /gen_link <slug>                               — generate invite link
"""
import bcrypt
import html
import secrets
from datetime import datetime, timedelta
from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext

from config import SAAS_ADMIN_ID
from constants.enums import Role
from db.tenant_db_manager import tenant_manager
from db.master_db import master_db
from keyboards.reply_kb import saas_admin_reply_menu, head_reply_menu, confirm_reply_menu
from repositories.session_repo import SessionRepository
from services.ocr_service import get_ocr_diagnostics
from states.admin_states import SaasAdminState
from utils.logger import logger
from utils.message_cleaner import clean_old_messages, delete_user_message, store_message_id

router = Router()

CANCEL_TEXTS = {"🚪 Выйти", "❌ Отмена", "🔙 Назад"}


def _is_owner(user_id: int) -> bool:
    return user_id == SAAS_ADMIN_ID


def _is_valid_slug(slug: str) -> bool:
    return bool(slug) and all(ch.isalnum() or ch == "_" for ch in slug)


async def _tenant_list_text() -> str:
    tenants = await master_db.get_all_tenants()
    if not tenants:
        return "📭 Нет автомоек"

    lines = ["📋 <b>Все автомойки:</b>\n"]
    for t in tenants:
        status = "🟢 Активна" if t["is_active"] else "🔴 Отключена"
        lines.append(
            f"{status} <b>{t['name']}</b>\n"
            f"   Код: <code>{t['slug']}</code>\n"
            f"   HEAD: <code>{t['head_login']}</code>\n"
            f"   Создана: {t['created_at']}\n"
        )
    return "\n".join(lines)


async def _send_saas_panel(message: Message, text: str | None = None) -> None:
    panel = text or (
        "👑 <b>SaaS Admin Panel</b>\n\n"
        "Выберите действие кнопками ниже."
    )
    await message.answer(panel, reply_markup=saas_admin_reply_menu("ru"), parse_mode="HTML")


async def _answer_clean(
    message: Message,
    state: FSMContext,
    text: str,
    reply_markup=None,
    parse_mode: str | None = None,
):
    await clean_old_messages(message.bot, message.chat.id, state)
    await delete_user_message(message)
    msg = await message.answer(text, reply_markup=reply_markup, parse_mode=parse_mode)
    await store_message_id(state, msg)
    return msg


async def _create_tenant(
    message: Message,
    state: FSMContext,
    name: str,
    slug: str,
    head_login: str,
    head_password: str,
) -> None:
    slug = slug.lower().strip()
    if not _is_valid_slug(slug):
        await _answer_clean(message, state, "❌ Код должен содержать только буквы, цифры и символ подчеркивания")
        return

    existing = await master_db.get_tenant(slug)
    if existing:
        await _answer_clean(message, state, f"❌ Автомойка с кодом '{slug}' уже существует")
        return

    password_hash = bcrypt.hashpw(head_password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
    db_path = f"tenants/{slug}.db"

    try:
        await master_db.add_tenant(
            name=name,
            slug=slug,
            db_path=db_path,
            head_login=head_login,
            head_password_hash=password_hash,
        )

        tenant_db = await tenant_manager.get_tenant_db(slug)
        await tenant_db.execute(
            "INSERT OR REPLACE INTO tenant_config (key, value) VALUES (?, ?)",
            ("head_login", head_login),
        )
        await tenant_db.execute(
            "INSERT OR REPLACE INTO tenant_config (key, value) VALUES (?, ?)",
            ("head_password_hash", password_hash),
        )
        await tenant_db.execute(
            "INSERT OR REPLACE INTO tenant_config (key, value) VALUES (?, ?)",
            ("tenant_name", name),
        )

        # Seed built-in car types for new tenant
        builtin_types = [
            ("sedan", "Седан", "Sedan", "🚗"),
            ("suv", "Внедорожник", "SUV", "🚙"),
            ("minivan", "Минивэн", "Miniven", "🚐"),
        ]
        for slug_, name_ru, name_uz, icon in builtin_types:
            await tenant_db.execute(
                """INSERT OR IGNORE INTO car_types (slug, name_ru, name_uz, icon, is_builtin, sort_order, is_active)
                   VALUES (?, ?, ?, ?, 1, ?, 1)""",
                (slug_, name_ru, name_uz, icon, len(builtin_types)),
            )
        # Update sort_order sequentially
        for i, (slug_, _, _, _) in enumerate(builtin_types):
            await tenant_db.execute(
                "UPDATE car_types SET sort_order = ? WHERE slug = ?", (i, slug_)
            )

        link = await _create_invite_link(message, slug, "head", 24)

        await _answer_clean(
            message,
            state,
            f"✅ Автомойка создана!\n\n"
            f"📌 Название: {name}\n"
            f"🔑 Код: {slug}\n"
            f"👤 Логин HEAD: {head_login}\n"
            f"📁 БД: {db_path}\n\n"
            f"🔐 Безопасная ссылка на 24 часа:\n{link}",
            reply_markup=saas_admin_reply_menu("ru"),
        )

        logger.info(f"Tenant '{slug}' ({name}) created by admin {message.from_user.id}")
    except Exception as e:
        logger.error(f"Failed to create tenant '{slug}': {e}")
        await _answer_clean(message, state, f"❌ Ошибка создания: {e}", reply_markup=saas_admin_reply_menu("ru"))


async def _create_invite_link(message: Message, slug: str, role: str = "head", hours: int = 24) -> str:
    tenant = await master_db.get_tenant(slug)
    if not tenant:
        raise ValueError(f"Автомойка '{slug}' не найдена")
    if not tenant["is_active"]:
        raise ValueError(f"Автомойка '{slug}' отключена")

    token = secrets.token_urlsafe(18)
    expires_at = (datetime.now() + timedelta(hours=hours)).strftime("%Y-%m-%d %H:%M:%S")
    await master_db.add_invite(token, slug, role, expires_at)

    bot_info = await message.bot.get_me()
    return f"https://t.me/{bot_info.username}?start={token}"


@router.message(Command("add_tenant"))
async def cmd_add_tenant(message: Message, state: FSMContext):
    if not _is_owner(message.from_user.id):
        return

    args = message.text.split(maxsplit=4)
    if len(args) < 5:
        await _answer_clean(
            message,
            state,
            "❌ Использование:\n"
            "/add_tenant <название> <код> <логин HEAD> <пароль HEAD>\n\n"
            "Пример:\n"
            "/add_tenant Беркут berkut admin pass123"
        )
        return

    await _create_tenant(message, state, args[1], args[2], args[3], args[4])


@router.message(Command("list_tenants"))
async def cmd_list_tenants(message: Message, state: FSMContext):
    if not _is_owner(message.from_user.id):
        return

    await _answer_clean(
        message,
        state,
        await _tenant_list_text(),
        reply_markup=saas_admin_reply_menu("ru"),
        parse_mode="HTML",
    )


@router.message(Command("disable_tenant"))
async def cmd_disable_tenant(message: Message, state: FSMContext):
    if not _is_owner(message.from_user.id):
        return

    args = message.text.split()
    if len(args) < 2:
        await _answer_clean(message, state, "❌ Использование: /disable_tenant <код>")
        return

    slug = args[1].lower().strip()
    tenant = await master_db.get_tenant(slug)
    if not tenant:
        await _answer_clean(message, state, f"❌ Автомойка '{slug}' не найдена")
        return

    # Ask for confirmation
    await state.update_data(disable_slug=slug, disable_name=tenant["name"])
    await state.set_state(SaasAdminState.waiting_confirm_disable)
    await _answer_clean(
        message,
        state,
        f"⚠️ <b>Отключить автомойку</b>\n\n"
        f"Автомойка: <b>{tenant['name']}</b> ({slug})\n\n"
        f"Это действие отключит доступ для всех пользователей.\n"
        f"Вы уверены?",
        reply_markup=confirm_reply_menu("ru"),
        parse_mode="HTML",
    )


@router.message(SaasAdminState.waiting_confirm_disable)
async def process_confirm_disable_tenant(message: Message, state: FSMContext):
    if not _is_owner(message.from_user.id):
        return

    text = message.text.strip().lower()
    yes_labels = ["✅ да", "✅ ha", "да", "ha"]

    if any(text.startswith(y) for y in yes_labels):
        data = await state.get_data()
        slug = data.get("disable_slug")
        name = data.get("disable_name")
        if slug:
            await master_db.set_tenant_active(slug, False)
            await tenant_manager.invalidate_tenant(slug)
            await _answer_clean(
                message,
                state,
                f"🔴 Автомойка <b>{name}</b> отключена",
                reply_markup=saas_admin_reply_menu("ru"),
                parse_mode="HTML",
            )
            logger.info(f"Tenant '{slug}' disabled by admin {message.from_user.id}")
        else:
            await _answer_clean(message, state, "❌ Ошибка: данные не найдены", reply_markup=saas_admin_reply_menu("ru"))
    else:
        await state.clear()
        await _answer_clean(message, state, "❌ Отключение отменено.", reply_markup=saas_admin_reply_menu("ru"))


@router.message(Command("enable_tenant"))
async def cmd_enable_tenant(message: Message, state: FSMContext):
    if not _is_owner(message.from_user.id):
        return

    args = message.text.split()
    if len(args) < 2:
        await _answer_clean(message, state, "❌ Использование: /enable_tenant <код>")
        return

    slug = args[1].lower().strip()
    tenant = await master_db.get_tenant(slug)
    if not tenant:
        await _answer_clean(message, state, f"❌ Автомойка '{slug}' не найдена")
        return

    await master_db.set_tenant_active(slug, True)
    await _answer_clean(
        message,
        state,
        f"🟢 Автомойка <b>{tenant['name']}</b> активирована",
        reply_markup=saas_admin_reply_menu("ru"),
        parse_mode="HTML",
    )
    logger.info(f"Tenant '{slug}' enabled by admin {message.from_user.id}")


@router.message(Command("tenant_info"))
async def cmd_tenant_info(message: Message, state: FSMContext):
    if not _is_owner(message.from_user.id):
        return

    args = message.text.split()
    if len(args) < 2:
        await _answer_clean(message, state, "❌ Использование: /tenant_info <код>")
        return

    slug = args[1].lower().strip()
    tenant = await master_db.get_tenant(slug)
    if not tenant:
        await _answer_clean(message, state, f"❌ Автомойка '{slug}' не найдена")
        return

    status = "🟢 Активна" if tenant["is_active"] else "🔴 Отключена"

    # Get bound users count
    users = await master_db.fetchall(
        "SELECT telegram_id, role FROM tenant_users WHERE tenant_slug = ?",
        (slug,),
    )
    users_info = "\n".join(
        [f"   👤 <code>{u['telegram_id']}</code> — {u['role']}" for u in users]
    ) if users else "   Нет пользователей"

    await _answer_clean(
        message,
        state,
        f"📌 <b>Информация об автомойке</b>\n\n"
        f"Название: {tenant['name']}\n"
        f"Код: <code>{tenant['slug']}</code>\n"
        f"Статус: {status}\n"
        f"БД: {tenant['db_path']}\n"
        f"Создана: {tenant['created_at']}\n\n"
        f"<b>Пользователи:</b>\n{users_info}",
        reply_markup=saas_admin_reply_menu("ru"),
        parse_mode="HTML",
    )


@router.message(Command("gen_link"))
async def cmd_gen_link(message: Message, state: FSMContext):
    if not _is_owner(message.from_user.id):
        return

    args = message.text.split()
    if len(args) < 2:
        await _answer_clean(message, state, "❌ Использование: /gen_link <код>")
        return

    slug = args[1].lower().strip()
    tenant = await master_db.get_tenant(slug)
    if not tenant:
        await _answer_clean(message, state, f"❌ Автомойка '{slug}' не найдена")
        return

    link = await _create_invite_link(message, slug, "head", 24)

    await _answer_clean(
        message,
        state,
        f"🔐 <b>Безопасная ссылка для входа</b>\n\n"
        f"Автомойка: {tenant['name']}\n"
        f"Код: <code>{tenant['slug']}</code>\n\n"
        f"{link}\n\n"
        f"<b>Ссылка одноразовая и действует 24 часа.</b>",
        reply_markup=saas_admin_reply_menu("ru"),
        parse_mode="HTML",
    )


@router.message(Command("gen_invite"))
async def cmd_gen_invite(message: Message, state: FSMContext):
    if not _is_owner(message.from_user.id):
        return

    args = message.text.split()
    if len(args) < 2:
        await _answer_clean(message, state, "❌ Использование: /gen_invite <код> [часов]\nПример: /gen_invite berkut 24")
        return

    slug = args[1].lower().strip()
    hours = int(args[2]) if len(args) > 2 and args[2].isdigit() else 24
    try:
        link = await _create_invite_link(message, slug, "head", hours)
    except ValueError as e:
        await _answer_clean(message, state, f"❌ {e}")
        return

    await _answer_clean(
        message,
        state,
        f"🔐 <b>Безопасная ссылка</b>\n\n"
        f"Автомойка: <code>{slug}</code>\n"
        f"Срок: {hours} ч.\n"
        f"Одноразовая: да\n\n"
        f"{link}",
        reply_markup=saas_admin_reply_menu("ru"),
        parse_mode="HTML",
    )


@router.message(Command("ocr_debug"))
async def cmd_ocr_debug(message: Message, state: FSMContext):
    if not _is_owner(message.from_user.id):
        return

    diagnostics = html.escape(get_ocr_diagnostics())
    await _answer_clean(
        message,
        state,
        f"<pre>{diagnostics}</pre>",
        reply_markup=saas_admin_reply_menu("ru"),
        parse_mode="HTML",
    )


@router.message(Command("switch_tenant"))
async def cmd_switch_tenant(message: Message, state: FSMContext):
    if not _is_owner(message.from_user.id):
        return

    args = message.text.split()
    if len(args) < 2:
        await _answer_clean(message, state, "❌ Использование: /switch_tenant <код>\nПример: /switch_tenant berkut")
        return

    await _switch_tenant(message, state, args[1].lower().strip())


async def _switch_tenant(message: Message, state: FSMContext, slug: str) -> None:
    tenant = await master_db.get_tenant(slug)
    if not tenant:
        await _answer_clean(message, state, f"❌ Автомойка '{slug}' не найдена", reply_markup=saas_admin_reply_menu("ru"))
        return
    if not tenant["is_active"]:
        await _answer_clean(message, state, f"❌ Автомойка '{slug}' отключена", reply_markup=saas_admin_reply_menu("ru"))
        return

    tenant_db = await tenant_manager.bind_user_to_tenant(message.from_user.id, slug, "head")
    if not tenant_db:
        await _answer_clean(message, state, f"❌ Не удалось перейти в '{slug}'", reply_markup=saas_admin_reply_menu("ru"))
        return

    db_instance = await tenant_manager.get_tenant_db(slug)
    session_repo = SessionRepository(db_instance)
    await session_repo.create_or_update(message.from_user.id, Role.HEAD, "ru", "Глава")

    await _answer_clean(
        message,
        state,
        f"✅ Перешел в автомойку <b>{tenant['name']}</b>.\n\n"
        f"Теперь обычные кнопки работают с кодом <code>{slug}</code>.",
        reply_markup=head_reply_menu("ru"),
        parse_mode="HTML",
    )


@router.message(StateFilter(None), F.text.in_(["📋 Список автомоек", "📋 Avtomoykalar ro'yxati"]))
async def saas_list_button(message: Message, state: FSMContext):
    if not _is_owner(message.from_user.id):
        return
    await cmd_list_tenants(message, state)


@router.message(StateFilter(None), F.text.in_(["➕ Создать автомойку", "➕ Avtomoyka yaratish"]))
async def saas_add_start(message: Message, state: FSMContext):
    if not _is_owner(message.from_user.id):
        return
    await clean_old_messages(message.bot, message.chat.id, state)
    await state.clear()
    await state.set_state(SaasAdminState.waiting_tenant_name)
    await _answer_clean(message, state, "Введите название автомойки:", reply_markup=saas_admin_reply_menu("ru"))


@router.message(SaasAdminState.waiting_tenant_name)
async def saas_add_name(message: Message, state: FSMContext):
    if not _is_owner(message.from_user.id):
        return
    text = (message.text or "").strip()
    if text in CANCEL_TEXTS:
        await clean_old_messages(message.bot, message.chat.id, state)
        await state.clear()
        await _answer_clean(message, state, "Отменено.", reply_markup=saas_admin_reply_menu("ru"))
        return
    await state.update_data(tenant_name=text)
    await state.set_state(SaasAdminState.waiting_tenant_slug)
    await _answer_clean(message, state, "Введите код автомойки латиницей, например: berkut")


@router.message(SaasAdminState.waiting_tenant_slug)
async def saas_add_slug(message: Message, state: FSMContext):
    if not _is_owner(message.from_user.id):
        return
    slug = (message.text or "").lower().strip()
    if not _is_valid_slug(slug):
        await _answer_clean(message, state, "❌ Код должен содержать только буквы, цифры и символ подчеркивания.")
        return
    await state.update_data(tenant_slug=slug)
    await state.set_state(SaasAdminState.waiting_head_login)
    await _answer_clean(message, state, "Введите логин HEAD:")


@router.message(SaasAdminState.waiting_head_login)
async def saas_add_head_login(message: Message, state: FSMContext):
    if not _is_owner(message.from_user.id):
        return
    await state.update_data(head_login=(message.text or "").strip())
    await state.set_state(SaasAdminState.waiting_head_password)
    await _answer_clean(message, state, "Введите пароль HEAD:")


@router.message(SaasAdminState.waiting_head_password)
async def saas_add_head_password(message: Message, state: FSMContext):
    if not _is_owner(message.from_user.id):
        return
    data = await state.get_data()
    await clean_old_messages(message.bot, message.chat.id, state)
    await state.clear()
    await _create_tenant(
        message,
        state,
        data["tenant_name"],
        data["tenant_slug"],
        data["head_login"],
        (message.text or "").strip(),
    )


@router.message(StateFilter(None), F.text.in_(["🔗 Безопасная ссылка", "🔗 Xavfsiz havola"]))
async def saas_invite_start(message: Message, state: FSMContext):
    if not _is_owner(message.from_user.id):
        return
    await clean_old_messages(message.bot, message.chat.id, state)
    await state.clear()
    await state.set_state(SaasAdminState.waiting_invite_slug)
    await _answer_clean(message, state, "Введите код автомойки для ссылки, например: berkut")


@router.message(SaasAdminState.waiting_invite_slug)
async def saas_invite_slug(message: Message, state: FSMContext):
    if not _is_owner(message.from_user.id):
        return
    await state.update_data(invite_slug=(message.text or "").lower().strip())
    await state.set_state(SaasAdminState.waiting_invite_ttl)
    await _answer_clean(message, state, "На сколько часов сделать ссылку? Например: 24")


@router.message(SaasAdminState.waiting_invite_ttl)
async def saas_invite_ttl(message: Message, state: FSMContext):
    if not _is_owner(message.from_user.id):
        return
    data = await state.get_data()
    await clean_old_messages(message.bot, message.chat.id, state)
    await state.clear()
    text = (message.text or "").strip()
    hours = int(text) if text.isdigit() else 24
    try:
        link = await _create_invite_link(message, data["invite_slug"], "head", hours)
    except ValueError as e:
        await _answer_clean(message, state, f"❌ {e}", reply_markup=saas_admin_reply_menu("ru"))
        return
    await _answer_clean(
        message,
        state,
        f"🔐 Безопасная одноразовая ссылка на {hours} ч.:\n\n{link}",
        reply_markup=saas_admin_reply_menu("ru"),
    )


@router.message(StateFilter(None), F.text.in_(["🔄 Перейти в автомойку", "🔄 Avtomoykaga o'tish"]))
async def saas_switch_start(message: Message, state: FSMContext):
    if not _is_owner(message.from_user.id):
        return
    await clean_old_messages(message.bot, message.chat.id, state)
    await state.clear()
    await state.set_state(SaasAdminState.waiting_switch_slug)
    await _answer_clean(message, state, "Введите код автомойки, например: berkut")


@router.message(SaasAdminState.waiting_switch_slug)
async def saas_switch_slug(message: Message, state: FSMContext):
    if not _is_owner(message.from_user.id):
        return
    await clean_old_messages(message.bot, message.chat.id, state)
    await state.clear()
    await _switch_tenant(message, state, (message.text or "").lower().strip())
