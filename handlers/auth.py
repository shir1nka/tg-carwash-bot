"""
handlers/auth.py — Entry point and Login FSM for HEAD and MANAGER roles
Flow: /start -> Role selection -> Login -> Language selection -> Main menu

Multi-tenant: uses tenant_db from middleware data to authenticate users
against their specific carwash database.
"""
from aiogram import Router, F, Bot
from aiogram.types import Message, ReplyKeyboardMarkup, ReplyKeyboardRemove
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.utils.keyboard import ReplyKeyboardBuilder
import bcrypt

from db.database import Database, db
from constants.enums import Role
from repositories.session_repo import SessionRepository
from states.admin_states import LoginState
from handlers.admin.managers import _verify_manager, _get_managers_list
from config import SAAS_ADMIN_ID, SAAS_ADMIN_LOGIN, SAAS_ADMIN_PASSWORD
from keyboards.reply_kb import (
    saas_admin_reply_menu,
    head_reply_menu,
    manager_reply_menu,
    lang_reply_menu,
    role_selection_menu,
    login_password_menu,
    login_retry_menu,
)
from utils.i18n import t
from utils.dashboard import generate_head_dashboard, generate_manager_dashboard
from utils.message_cleaner import (
    clean_old_messages, delete_user_message,
    store_message_id, try_delete_message
)

router = Router()

BACK_BUTTONS = ["🔙 Назад", "🔙 Orqaga"]


def _manager_selection_menu(managers: list[dict[str, str]], lang: str) -> ReplyKeyboardMarkup:
    b = ReplyKeyboardBuilder()
    for manager in managers:
        b.button(text=manager["username"])
    b.button(text=t(lang, "btn_back"))
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)


def _resolve_manager_name(selection: str, managers: list[dict[str, str]]) -> str | None:
    selection = selection.strip()
    if selection.isdigit():
        idx = int(selection) - 1
        if 0 <= idx < len(managers):
            return managers[idx]["username"]

    for manager in managers:
        if manager["username"] == selection:
            return manager["username"]

    lowered = selection.casefold()
    for manager in managers:
        if manager["username"].casefold() == lowered:
            return manager["username"]

    return None


async def _send_clean(bot: Bot, state: FSMContext, chat_id: int, text: str, reply_markup=None, parse_mode=None):
    """Delete old messages, send new one, store its ID"""
    await clean_old_messages(bot, chat_id, state)
    msg = await bot.send_message(chat_id=chat_id, text=text, reply_markup=reply_markup, parse_mode=parse_mode)
    await store_message_id(state, msg)
    return msg


async def _get_head_credentials(tenant_db: Database) -> tuple[str, str | None]:
    """Get HEAD login and password hash from tenant_config."""
    login_row = await tenant_db.fetchone(
        "SELECT value FROM tenant_config WHERE key = 'head_login'"
    )
    hash_row = await tenant_db.fetchone(
        "SELECT value FROM tenant_config WHERE key = 'head_password_hash'"
    )
    head_login = login_row["value"] if login_row else "admin"
    head_password_hash = hash_row["value"] if hash_row else None
    return head_login, head_password_hash


@router.message(Command("start"))
async def cmd_start(message: Message, state: FSMContext, bot: Bot,
                    role: str | None = None, lang: str = "ru",
                    tenant_slug: str | None = None, tenant_db: Database | None = None):
    # Delete user's /start message
    await delete_user_message(message)

    # Clear state and clean old messages
    await clean_old_messages(bot, message.chat.id, state)
    await state.clear()

    # Check if user already has a valid session in their tenant DB
    if tenant_db:
        session_repo = SessionRepository(tenant_db)
        is_valid, current_role, current_lang = await session_repo.is_valid(message.from_user.id)
        if is_valid and current_role:
            if current_role == Role.HEAD:
                tenant_name = await tenant_db.fetchone("SELECT value FROM tenant_config WHERE key = 'tenant_name'")
                name = tenant_name["value"] if tenant_name else "Автомойка"
                dashboard = await generate_head_dashboard(tenant_db, name, current_lang)
                msg = await _send_clean(bot, state, message.chat.id, dashboard, head_reply_menu(current_lang), parse_mode='HTML')
            elif current_role == Role.MANAGER:
                dashboard = await generate_manager_dashboard(tenant_db, "", current_lang)
                msg = await _send_clean(bot, state, message.chat.id, dashboard, manager_reply_menu(current_lang), parse_mode='HTML')
            return

    # New user - show language selection first (reply menu)
    await _send_clean(bot, state, message.chat.id, t("ru", "lang_prompt"), lang_reply_menu())
    await state.set_state(LoginState.waiting_language)


@router.message(LoginState.waiting_language)
async def process_initial_language(message: Message, state: FSMContext, bot: Bot):
    """Handle initial language selection at start"""
    await delete_user_message(message)

    if message.text not in ["🇺🇿 O'zbek tili", "🇷🇺 Русский язык"]:
        await _send_clean(bot, state, message.chat.id, t("ru", "lang_prompt"), lang_reply_menu())
        return

    chosen_lang = "uz" if "O'zbek" in message.text else "ru"
    await state.update_data(lang=chosen_lang)

    # Now show role selection with chosen language
    await _send_clean(bot, state, message.chat.id, t(chosen_lang, "choose_role_prompt"), role_selection_menu(chosen_lang))
    await state.set_state(LoginState.waiting_role)


@router.message(LoginState.waiting_role)
async def process_role_selection(message: Message, state: FSMContext, bot: Bot,
                                 tenant_db: Database | None = None):
    await delete_user_message(message)

    # Get chosen language from state
    data = await state.get_data()
    lang = data.get("lang", "ru")

    text = (message.text or "").strip()

    # Role selection: robust to language (menu text is translated via i18n)
    if text == t(lang, "role_head") or "👑" in text:
        await state.update_data(selected_role=Role.HEAD)
        await _send_clean(
            bot,
            state,
            message.chat.id,
            t(lang, "enter_login"),
            reply_markup=login_password_menu(lang),
        )
        await state.set_state(LoginState.waiting_username)
    elif text == t(lang, "role_manager") or "🧑‍💼" in text:
        await state.update_data(selected_role=Role.MANAGER)
        # Show manager names as buttons — from tenant DB
        if tenant_db:
            managers = await _get_managers_list(tenant_db)
        else:
            managers = []
        if not managers:
            await _send_clean(
                bot,
                state,
                message.chat.id,
                t(lang, "no_managers_for_login"),
                role_selection_menu(lang),
            )
            return
        mgr_text = "\n".join([f"{idx}. 👤 {m['username']}" for idx, m in enumerate(managers, start=1)])
        await _send_clean(
            bot,
            state,
            message.chat.id,
            f"{t(lang, 'select_manager_account')}\n\n{mgr_text}",
            _manager_selection_menu(managers, lang),
            parse_mode="HTML",
        )
        await state.set_state(LoginState.waiting_manager_select)
    else:
        await _send_clean(bot, state, message.chat.id, t(lang, "invalid_role"), role_selection_menu(lang))


@router.message(LoginState.waiting_username)
async def process_login(message: Message, state: FSMContext, bot: Bot):
    await delete_user_message(message)

    data = await state.get_data()
    lang = data.get("lang", "ru")

    await state.update_data(username=message.text)
    await _send_clean(bot, state, message.chat.id, t(lang, "enter_password"), reply_markup=login_password_menu(lang))
    await state.set_state(LoginState.waiting_password)


@router.message(LoginState.waiting_password)
async def process_password(message: Message, state: FSMContext, bot: Bot,
                           lang: str = "ru", tenant_db: Database | None = None):
    await delete_user_message(message)

    data = await state.get_data()
    username = data.get("username")
    password = (message.text or "").strip()
    selected_role = data.get("selected_role")
    chosen_lang = data.get("lang", "ru")

    # Reply actions during password entry
    if password == t(chosen_lang, "btn_cancel"):
        await clean_old_messages(bot, message.chat.id, state)
        await state.clear()
        await _send_clean(bot, state, message.chat.id, t(chosen_lang, "login_cancelled"), role_selection_menu(chosen_lang))
        await state.set_state(LoginState.waiting_role)
        return

    if password == t(chosen_lang, "btn_try_again"):
        await _send_clean(
            bot, state, message.chat.id,
            t(chosen_lang, "enter_password"),
            reply_markup=login_password_menu(chosen_lang),
        )
        await state.set_state(LoginState.waiting_password)
        return

    # Verify credentials based on role
    is_valid_login = False
    is_saas_admin = (message.from_user.id == SAAS_ADMIN_ID)
    is_saas_login = (
        selected_role == Role.HEAD
        and is_saas_admin
        and username == SAAS_ADMIN_LOGIN
        and password == SAAS_ADMIN_PASSWORD
    )

    if selected_role == Role.HEAD:
        if is_saas_login:
            # SAAS_ADMIN logs into the SaaS panel even if their Telegram ID is bound to a tenant.
            is_valid_login = True
        elif tenant_db:
            head_login, head_password_hash = await _get_head_credentials(tenant_db)
            if username == head_login and head_password_hash:
                is_valid_login = bcrypt.checkpw(
                    password.encode('utf-8'), head_password_hash.encode('utf-8')
                )
    elif selected_role == Role.MANAGER:
        if tenant_db:
            is_valid_login = await _verify_manager(username, password, tenant_db)

    if is_valid_login:
        if is_saas_login:
            # SAAS_ADMIN: save session in master.db (use default db)
            from db.master_db import master_db
            session_repo = SessionRepository(master_db)
            await session_repo.create_or_update(message.from_user.id, Role.HEAD, chosen_lang, "Глава")
            await clean_old_messages(bot, message.chat.id, state)
            await state.clear()
            msg = await bot.send_message(
                message.chat.id,
                "👑 <b>SaaS Admin Panel</b>\n\n"
                "Выберите действие кнопками ниже.\n\n"
                "Команды тоже работают:\n"
                "/add_tenant — создать автомойку\n"
                "/switch_tenant — перейти в автомойку\n"
                "/gen_invite — безопасная ссылка",
                reply_markup=saas_admin_reply_menu(chosen_lang),
                parse_mode="HTML",
            )
            await store_message_id(state, msg)
            return
        elif tenant_db:
            # Normal tenant user
            session_repo = SessionRepository(tenant_db)
            display_name = "Глава" if selected_role == Role.HEAD else username
            await session_repo.create_or_update(message.from_user.id, selected_role, chosen_lang, display_name)
            await clean_old_messages(bot, message.chat.id, state)
            await state.clear()

            if selected_role == Role.HEAD:
                tenant_name = await tenant_db.fetchone("SELECT value FROM tenant_config WHERE key = 'tenant_name'")
                name = tenant_name["value"] if tenant_name else "Автомойка"
                dashboard = await generate_head_dashboard(tenant_db, name, chosen_lang)
                msg = await bot.send_message(message.chat.id, dashboard, reply_markup=head_reply_menu(chosen_lang), parse_mode='HTML')
            else:
                dashboard = await generate_manager_dashboard(tenant_db, username, chosen_lang)
                msg = await bot.send_message(message.chat.id, dashboard, reply_markup=manager_reply_menu(chosen_lang), parse_mode='HTML')
            await store_message_id(state, msg)
        else:
            await _send_clean(bot, state, message.chat.id, t(chosen_lang, "session_expired"), role_selection_menu(chosen_lang))
    else:
        # Wrong password — show error and allow retry via reply buttons
        await _send_clean(
            bot, state, message.chat.id,
            t(chosen_lang, "wrong_credentials"),
            reply_markup=login_retry_menu(chosen_lang),
        )
        await state.set_state(LoginState.waiting_password)


@router.message(Command("logout"))
async def cmd_logout(message: Message, state: FSMContext, bot: Bot,
                     lang: str = "ru", tenant_db: Database | None = None):
    await delete_user_message(message)
    if tenant_db:
        session_repo = SessionRepository(tenant_db)
        await session_repo.delete(message.from_user.id)
    await clean_old_messages(bot, message.chat.id, state)
    await state.clear()
    await bot.send_message(message.chat.id, t(lang, "logout_success"))


@router.message(StateFilter(None), F.text.in_(["🌐 Язык", "🌐 Til"]))
async def change_language(message: Message, state: FSMContext, bot: Bot,
                          role: str | None = None, lang: str = "ru"):
    """Handle language change request — only when logged in"""
    await delete_user_message(message)
    await clean_old_messages(bot, message.chat.id, state)
    await state.clear()

    # Show language selection
    await _send_clean(bot, state, message.chat.id, t(lang, "choose_language_now"), lang_reply_menu())
    await state.set_state(LoginState.waiting_language_change)


@router.message(LoginState.waiting_language_change)
async def process_language_change(message: Message, state: FSMContext, bot: Bot,
                                  lang: str = "ru", tenant_db: Database | None = None):
    """Process language selection from menu"""
    await delete_user_message(message)

    if message.text not in ["🇺🇿 O'zbek tili", "🇷🇺 Русский язык"]:
        await _send_clean(bot, state, message.chat.id, t("ru", "lang_prompt"), lang_reply_menu())
        return

    chosen_lang = "uz" if "O'zbek" in message.text else "ru"

    # Read current role from session (injected role is None during login FSM states)
    if tenant_db:
        session_repo = SessionRepository(tenant_db)
        is_valid, current_role, _ = await session_repo.is_valid(message.from_user.id)
        if is_valid and current_role:
            await session_repo.create_or_update(message.from_user.id, current_role, chosen_lang)

    await state.clear()

    # Determine role from session for menu layout
    role = None
    if tenant_db:
        session_repo = SessionRepository(tenant_db)
        _, role, _ = await session_repo.is_valid(message.from_user.id)

    # Show confirmation and return to appropriate menu
    if role == Role.MANAGER:
        msg = await bot.send_message(
            message.chat.id,
            t(chosen_lang, "lang_changed"),
            reply_markup=manager_reply_menu(chosen_lang)
        )
    else:
        msg = await bot.send_message(
            message.chat.id,
            t(chosen_lang, "lang_changed"),
            reply_markup=head_reply_menu(chosen_lang)
        )
    await store_message_id(state, msg)


@router.message(StateFilter(None), F.text.in_(["🚪 Выйти", "🚪 Chiqish"]))
async def logout(message: Message, state: FSMContext, bot: Bot,
                 lang: str = "ru", tenant_db: Database | None = None):
    """Handle logout request — only works when logged in (state=None)"""
    await delete_user_message(message)
    await clean_old_messages(bot, message.chat.id, state)

    # Delete session from tenant database
    if tenant_db:
        session_repo = SessionRepository(tenant_db)
        await session_repo.delete(message.from_user.id)

    # Clear FSM state
    await state.clear()

    # Remove reply keyboard completely and show role selection immediately
    await bot.send_message(
        message.chat.id,
        t(lang, "logged_out"),
        reply_markup=ReplyKeyboardRemove()
    )
    # Immediately go to language selection state — no need to press /start
    await bot.send_message(
        message.chat.id,
        t("ru", "lang_prompt"),
        reply_markup=lang_reply_menu()
    )
    await state.set_state(LoginState.waiting_language)


# ============================================================================
# MANAGER LOGIN WITH ACCOUNT SELECTION (TEXT-BASED)
# ============================================================================

@router.message(LoginState.waiting_manager_select)
async def process_manager_selection(message: Message, state: FSMContext, bot: Bot,
                                    tenant_db: Database | None = None):
    """Handle manager name selection."""
    await delete_user_message(message)

    selection = (message.text or "").strip()
    data = await state.get_data()
    lang = data.get("lang", "ru")

    if selection in BACK_BUTTONS:
        await _send_clean(bot, state, message.chat.id, t(lang, "choose_role_prompt"), role_selection_menu(lang))
        await state.set_state(LoginState.waiting_role)
        return

    if tenant_db:
        managers = await _get_managers_list(tenant_db)
    else:
        managers = []
    username = _resolve_manager_name(selection, managers)

    if not username:
        mgr_text = "\n".join([f"{idx}. 👤 {m['username']}" for idx, m in enumerate(managers, start=1)])
        await _send_clean(
            bot, state, message.chat.id,
            f"{t(lang, 'manager_not_found')}\n\n{t(lang, 'select_manager_account')}\n\n{mgr_text}",
            _manager_selection_menu(managers, lang),
            parse_mode="HTML",
        )
        return

    await state.update_data(username=username)
    await _send_clean(bot, state, message.chat.id, t(lang, "enter_password"), reply_markup=login_password_menu(lang))
    await state.set_state(LoginState.waiting_password)
