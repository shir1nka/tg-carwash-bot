"""handlers/admin/managers.py — manager accounts management for HEAD.

Multi-tenant: all DB operations use tenant_db from middleware data.
"""
import bcrypt
import html
import re
import sqlite3

from aiogram import Bot, F, Router
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, ReplyKeyboardMarkup
from aiogram.utils.keyboard import ReplyKeyboardBuilder

from constants.enums import Role
from db.database import Database
from keyboards.reply_kb import head_reply_menu
from states.admin_states import ManageManagerState
from utils.i18n import t
from utils.logger import logger
from utils.message_cleaner import clean_old_messages, delete_user_message, store_message_id

router = Router()

MANAGER_NAME_RE = re.compile(r"^[^\r\n\t]{2,64}$", re.UNICODE)

ADD_MANAGER_BUTTONS = [t("ru", "btn_add_manager"), t("uz", "btn_add_manager")]
RENAME_MANAGER_BUTTONS = [t("ru", "mgr_rename"), t("uz", "mgr_rename")]
CHANGE_PASSWORD_BUTTONS = [t("ru", "mgr_change_password"), t("uz", "mgr_change_password")]
DELETE_MANAGER_BUTTONS = [t("ru", "mgr_delete"), t("uz", "mgr_delete")]
BACK_BUTTONS = [t("ru", "btn_back"), t("uz", "btn_back")]
CANCEL_BUTTONS = [t("ru", "btn_cancel"), t("uz", "btn_cancel")]
CONFIRM_DELETE_BUTTONS = [t("ru", "btn_confirm_delete"), t("uz", "btn_confirm_delete")]


def _check_head(role: str | None) -> bool:
    return role == Role.HEAD


def _normalize_username(value: str | None) -> str:
    return re.sub(r"\s+", " ", (value or "").strip())


def _is_valid_username(username: str) -> bool:
    return bool(MANAGER_NAME_RE.fullmatch(username))


def _is_cancel(text: str | None) -> bool:
    return (text or "").strip() in CANCEL_BUTTONS + BACK_BUTTONS


def _manager_actions_menu(lang: str) -> ReplyKeyboardMarkup:
    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "btn_add_manager"))
    b.button(text=t(lang, "mgr_rename"))
    b.button(text=t(lang, "mgr_change_password"))
    b.button(text=t(lang, "mgr_delete"))
    b.button(text=t(lang, "btn_back"))
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)


def _cancel_menu(lang: str) -> ReplyKeyboardMarkup:
    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "btn_cancel"))
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)


def _delete_confirm_menu(lang: str) -> ReplyKeyboardMarkup:
    b = ReplyKeyboardBuilder()
    b.button(text=t(lang, "btn_confirm_delete"))
    b.button(text=t(lang, "btn_cancel"))
    b.adjust(1)
    return b.as_markup(resize_keyboard=True)


def _format_manager_rows(managers: list[dict[str, str]]) -> str:
    if not managers:
        return ""
    return "\n".join(
        f"{idx}. <code>{html.escape(manager['username'])}</code>"
        for idx, manager in enumerate(managers, start=1)
    )


def _format_manager_panel(lang: str, managers: list[dict[str, str]]) -> str:
    text = t(lang, "managers_list")
    if not managers:
        return f"{text}\n\n{t(lang, 'managers_empty')}"
    return f"{text}\n\n{_format_manager_rows(managers)}"


async def _send_manager_panel(
    message: Message,
    state: FSMContext,
    lang: str,
    tenant_db: Database | None = None,
    prefix: str | None = None,
) -> None:
    managers = await _get_managers_list(tenant_db)
    text = _format_manager_panel(lang, managers)
    if prefix:
        text = f"{prefix}\n\n{text}"
    msg = await message.answer(text, reply_markup=_manager_actions_menu(lang), parse_mode="HTML")
    await store_message_id(state, msg)


async def _complete_flow(
    message: Message,
    bot: Bot,
    state: FSMContext,
    lang: str,
    tenant_db: Database | None = None,
    prefix: str | None = None,
) -> None:
    await clean_old_messages(bot, message.chat.id, state)
    await state.clear()
    await _send_manager_panel(message, state, lang, tenant_db, prefix)


async def _ask_manager_selection(
    message: Message,
    state: FSMContext,
    lang: str,
    prompt_key: str,
    next_state,
    tenant_db: Database | None = None,
    prefix: str | None = None,
) -> None:
    managers = await _get_managers_list(tenant_db)
    if not managers:
        await state.clear()
        await _send_manager_panel(message, state, lang, tenant_db)
        return

    text = f"{t(lang, prompt_key)}\n\n{_format_manager_rows(managers)}"
    if prefix:
        text = f"{prefix}\n\n{text}"
    msg = await message.answer(text, reply_markup=_cancel_menu(lang), parse_mode="HTML")
    await store_message_id(state, msg)
    await state.set_state(next_state)


async def _resolve_manager_selection(selection: str, tenant_db: Database | None = None) -> str | None:
    selection = selection.strip()
    managers = await _get_managers_list(tenant_db)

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


# ============================================================================
# Tenant-aware DB helpers
# These are the key functions that need tenant_db from the handler
# ============================================================================

async def _get_head_login(tenant_db: Database) -> str | None:
    """Get the HEAD login from tenant_config to exclude from managers list."""
    try:
        async with tenant_db.conn() as conn:
            async with conn.execute(
                "SELECT value FROM tenant_config WHERE key = 'head_login'"
            ) as cur:
                row = await cur.fetchone()
                return row["value"] if row else None
    except Exception:
        return None


async def _get_managers_list(tenant_db: Database | None = None) -> list[dict[str, str]]:
    """Get all managers from tenant database, excluding the HEAD account."""
    if not tenant_db:
        return []
    head_login = await _get_head_login(tenant_db)
    async with tenant_db.conn() as conn:
        if head_login:
            async with conn.execute(
                "SELECT username FROM managers WHERE username != ? COLLATE NOCASE ORDER BY username COLLATE NOCASE",
                (head_login,),
            ) as cur:
                rows = await cur.fetchall()
                return [{"username": row["username"]} for row in rows]
        else:
            async with conn.execute(
                "SELECT username FROM managers ORDER BY username COLLATE NOCASE"
            ) as cur:
                rows = await cur.fetchall()
                return [{"username": row["username"]} for row in rows]


async def _manager_exists(username: str, tenant_db: Database | None = None) -> bool:
    if not tenant_db:
        return False
    async with tenant_db.conn() as conn:
        async with conn.execute(
            "SELECT 1 FROM managers WHERE username = ? COLLATE NOCASE",
            (username,),
        ) as cur:
            return await cur.fetchone() is not None


async def _add_manager(username: str, password: str, tenant_db: Database | None = None) -> bool:
    """Add new manager to tenant database."""
    if not tenant_db:
        return False
    if await _manager_exists(username, tenant_db):
        return False

    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
    async with tenant_db.conn() as conn:
        try:
            await conn.execute(
                "INSERT INTO managers (username, password_hash) VALUES (?, ?)",
                (username, hashed),
            )
        except sqlite3.IntegrityError:
            return False
        await conn.commit()
        return True


async def _delete_manager(username: str, tenant_db: Database | None = None) -> bool:
    """Delete manager from tenant database."""
    if not tenant_db:
        return False
    async with tenant_db.conn() as conn:
        cur = await conn.execute("DELETE FROM managers WHERE username = ?", (username,))
        await conn.commit()
        return cur.rowcount > 0


async def _rename_manager(username: str, new_username: str, tenant_db: Database | None = None) -> str:
    """Rename manager. Returns: updated | duplicate | missing."""
    if not tenant_db:
        return "missing"
    if username.casefold() != new_username.casefold() and await _manager_exists(new_username, tenant_db):
        return "duplicate"

    async with tenant_db.conn() as conn:
        try:
            cur = await conn.execute(
                "UPDATE managers SET username = ? WHERE username = ?",
                (new_username, username),
            )
        except sqlite3.IntegrityError:
            return "duplicate"
        await conn.commit()
        return "updated" if cur.rowcount > 0 else "missing"


async def _change_manager_password(username: str, password: str, tenant_db: Database | None = None) -> bool:
    if not tenant_db:
        return False
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
    async with tenant_db.conn() as conn:
        cur = await conn.execute(
            "UPDATE managers SET password_hash = ? WHERE username = ?",
            (hashed, username),
        )
        await conn.commit()
        return cur.rowcount > 0


async def _verify_manager(username: str, password: str, tenant_db: Database | None = None) -> bool:
    """Verify manager credentials against tenant database."""
    if not tenant_db:
        return False
    async with tenant_db.conn() as conn:
        async with conn.execute(
            "SELECT password_hash FROM managers WHERE username = ?",
            (username,),
        ) as cur:
            row = await cur.fetchone()
            if not row:
                return False
            return bcrypt.checkpw(password.encode(), row["password_hash"].encode())


# ============================================================================
# Helper — create invite link for manager
# ============================================================================

async def _create_manager_invite_link(message: Message, tenant_slug: str, hours: int = 5) -> str:
    """Create a temporary invite link for a manager to bind to this carwash.
    
    Uses the same mechanism as SaaS admin's invite links, but with role=manager.
    """
    from handlers.admin_saas import _create_invite_link
    return await _create_invite_link(message, tenant_slug, "manager", hours)


# ============================================================================
# Handlers — all accept tenant_db from middleware
# ============================================================================

@router.message(StateFilter(None), F.text.in_(["👔 Менеджеры", "👔 Menejerlar"]))
async def list_managers(
    message: Message,
    bot: Bot,
    state: FSMContext,
    lang: str = "ru",
    role: str | None = None,
    tenant_db: Database | None = None,
):
    await delete_user_message(message)
    await clean_old_messages(bot, message.chat.id, state)
    if not _check_head(role):
        msg = await message.answer(t(lang, "access_denied"), parse_mode="HTML")
        await store_message_id(state, msg)
        return

    await _send_manager_panel(message, state, lang, tenant_db)


@router.message(StateFilter(None), F.text.in_(BACK_BUTTONS))
async def back_to_head_menu(
    message: Message,
    bot: Bot,
    state: FSMContext,
    lang: str = "ru",
    role: str | None = None,
):
    if not _check_head(role):
        return
    await delete_user_message(message)
    await clean_old_messages(bot, message.chat.id, state)
    await state.clear()
    msg = await message.answer(t(lang, "head_panel"), reply_markup=head_reply_menu(lang), parse_mode="HTML")
    await store_message_id(state, msg)


@router.message(StateFilter(None), F.text.in_(ADD_MANAGER_BUTTONS))
async def add_manager_start(
    message: Message,
    state: FSMContext,
    bot: Bot,
    lang: str = "ru",
    role: str | None = None,
):
    await delete_user_message(message)
    await clean_old_messages(bot, message.chat.id, state)
    if not _check_head(role):
        msg = await message.answer(t(lang, "access_denied"), parse_mode="HTML")
        await store_message_id(state, msg)
        return

    msg = await message.answer(
        t(lang, "ask_manager_username"),
        reply_markup=_cancel_menu(lang),
        parse_mode="HTML",
    )
    await store_message_id(state, msg)
    await state.set_state(ManageManagerState.waiting_username)


@router.message(ManageManagerState.waiting_username)
async def process_new_manager_username(
    message: Message,
    state: FSMContext,
    bot: Bot,
    lang: str = "ru",
    tenant_db: Database | None = None,
):
    await delete_user_message(message)
    if _is_cancel(message.text):
        await _complete_flow(message, bot, state, lang, tenant_db, t(lang, "manager_action_cancelled"))
        return

    username = _normalize_username(message.text)
    if not _is_valid_username(username):
        await clean_old_messages(bot, message.chat.id, state)
        msg = await message.answer(
            f"{t(lang, 'invalid_username')}\n\n{t(lang, 'ask_manager_username')}",
            reply_markup=_cancel_menu(lang),
            parse_mode="HTML",
        )
        await store_message_id(state, msg)
        return

    # Check if name matches HEAD login
    head_login = await _get_head_login(tenant_db) if tenant_db else None
    if head_login and username.casefold() == head_login.casefold():
        await clean_old_messages(bot, message.chat.id, state)
        msg = await message.answer(
            f"{t(lang, 'manager_exists')}\n\n{t(lang, 'ask_manager_username')}",
            reply_markup=_cancel_menu(lang),
            parse_mode="HTML",
        )
        await store_message_id(state, msg)
        return

    if await _manager_exists(username, tenant_db):
        await clean_old_messages(bot, message.chat.id, state)
        msg = await message.answer(
            f"{t(lang, 'manager_exists')}\n\n{t(lang, 'ask_manager_username')}",
            reply_markup=_cancel_menu(lang),
            parse_mode="HTML",
        )
        await store_message_id(state, msg)
        return

    await state.update_data(new_manager_username=username)
    await clean_old_messages(bot, message.chat.id, state)
    msg = await message.answer(
        t(lang, "ask_manager_password"),
        reply_markup=_cancel_menu(lang),
        parse_mode="HTML",
    )
    await store_message_id(state, msg)
    await state.set_state(ManageManagerState.waiting_password)


@router.message(ManageManagerState.waiting_password)
async def process_new_manager_password(
    message: Message,
    state: FSMContext,
    bot: Bot,
    lang: str = "ru",
    tenant_db: Database | None = None,
    tenant_slug: str | None = None,
):
    await delete_user_message(message)
    if _is_cancel(message.text):
        await _complete_flow(message, bot, state, lang, tenant_db, t(lang, "manager_action_cancelled"))
        return

    password = (message.text or "").strip()
    if len(password) < 4:
        await clean_old_messages(bot, message.chat.id, state)
        msg = await message.answer(
            f"{t(lang, 'password_too_short')}\n\n{t(lang, 'ask_manager_password')}",
            reply_markup=_cancel_menu(lang),
            parse_mode="HTML",
        )
        await store_message_id(state, msg)
        return

    data = await state.get_data()
    username = data.get("new_manager_username")
    created = await _add_manager(username, password, tenant_db)
    
    if created:
        prefix = t(lang, "manager_added", username=html.escape(username))
        # Generate a 5-hour invite link for the new manager so they can bind to this carwash
        if tenant_slug:
            try:
                link = await _create_manager_invite_link(message, tenant_slug, hours=5)
                prefix += (
                    f"\n\n🔗 <b>{t(lang, 'manager_invite_link_title')}</b>\n"
                    f"{link}\n\n"
                    f"<b>{t(lang, 'manager_invite_link_hint')}</b>"
                )
            except Exception as e:
                logger.error(f"Failed to create invite link for manager '{username}': {e}")
    else:
        prefix = t(lang, "manager_exists")

    await _complete_flow(message, bot, state, lang, tenant_db, prefix)


@router.message(StateFilter(None), F.text.in_(RENAME_MANAGER_BUTTONS))
async def rename_manager_start(
    message: Message,
    state: FSMContext,
    bot: Bot,
    lang: str = "ru",
    role: str | None = None,
    tenant_db: Database | None = None,
):
    await delete_user_message(message)
    await clean_old_messages(bot, message.chat.id, state)
    if not _check_head(role):
        msg = await message.answer(t(lang, "access_denied"), parse_mode="HTML")
        await store_message_id(state, msg)
        return

    await _ask_manager_selection(
        message,
        state,
        lang,
        "select_manager_for_rename",
        ManageManagerState.waiting_manager_for_rename,
        tenant_db,
    )


@router.message(ManageManagerState.waiting_manager_for_rename)
async def process_rename_manager_selection(
    message: Message,
    state: FSMContext,
    bot: Bot,
    lang: str = "ru",
    tenant_db: Database | None = None,
):
    await delete_user_message(message)
    if _is_cancel(message.text):
        await _complete_flow(message, bot, state, lang, tenant_db, t(lang, "manager_action_cancelled"))
        return

    username = await _resolve_manager_selection((message.text or "").strip(), tenant_db)
    if not username:
        await clean_old_messages(bot, message.chat.id, state)
        await _ask_manager_selection(
            message,
            state,
            lang,
            "select_manager_for_rename",
            ManageManagerState.waiting_manager_for_rename,
            tenant_db,
            t(lang, "manager_not_found"),
        )
        return

    await state.update_data(selected_manager_username=username)
    await clean_old_messages(bot, message.chat.id, state)
    msg = await message.answer(
        t(lang, "ask_new_name"),
        reply_markup=_cancel_menu(lang),
        parse_mode="HTML",
    )
    await store_message_id(state, msg)
    await state.set_state(ManageManagerState.waiting_new_name)


@router.message(ManageManagerState.waiting_new_name)
async def process_manager_new_name(
    message: Message,
    state: FSMContext,
    bot: Bot,
    lang: str = "ru",
    tenant_db: Database | None = None,
):
    await delete_user_message(message)
    if _is_cancel(message.text):
        await _complete_flow(message, bot, state, lang, tenant_db, t(lang, "manager_action_cancelled"))
        return

    new_username = _normalize_username(message.text)
    if not _is_valid_username(new_username):
        await clean_old_messages(bot, message.chat.id, state)
        msg = await message.answer(
            f"{t(lang, 'invalid_username')}\n\n{t(lang, 'ask_new_name')}",
            reply_markup=_cancel_menu(lang),
            parse_mode="HTML",
        )
        await store_message_id(state, msg)
        return

    data = await state.get_data()
    username = data.get("selected_manager_username")
    result = await _rename_manager(username, new_username, tenant_db)
    if result == "updated":
        prefix = t(
            lang,
            "manager_renamed",
            username=html.escape(username),
            new_name=html.escape(new_username),
        )
    elif result == "duplicate":
        prefix = t(lang, "manager_exists")
    else:
        prefix = t(lang, "manager_not_found")

    await _complete_flow(message, bot, state, lang, tenant_db, prefix)


@router.message(StateFilter(None), F.text.in_(CHANGE_PASSWORD_BUTTONS))
async def change_manager_password_start(
    message: Message,
    state: FSMContext,
    bot: Bot,
    lang: str = "ru",
    role: str | None = None,
    tenant_db: Database | None = None,
):
    await delete_user_message(message)
    await clean_old_messages(bot, message.chat.id, state)
    if not _check_head(role):
        msg = await message.answer(t(lang, "access_denied"), parse_mode="HTML")
        await store_message_id(state, msg)
        return

    await _ask_manager_selection(
        message,
        state,
        lang,
        "select_manager_for_password",
        ManageManagerState.waiting_manager_for_password,
        tenant_db,
    )


@router.message(ManageManagerState.waiting_manager_for_password)
async def process_password_manager_selection(
    message: Message,
    state: FSMContext,
    bot: Bot,
    lang: str = "ru",
    tenant_db: Database | None = None,
):
    await delete_user_message(message)
    if _is_cancel(message.text):
        await _complete_flow(message, bot, state, lang, tenant_db, t(lang, "manager_action_cancelled"))
        return

    username = await _resolve_manager_selection((message.text or "").strip(), tenant_db)
    if not username:
        await clean_old_messages(bot, message.chat.id, state)
        await _ask_manager_selection(
            message,
            state,
            lang,
            "select_manager_for_password",
            ManageManagerState.waiting_manager_for_password,
            tenant_db,
            t(lang, "manager_not_found"),
        )
        return

    await state.update_data(selected_manager_username=username)
    await clean_old_messages(bot, message.chat.id, state)
    msg = await message.answer(
        t(lang, "ask_new_password"),
        reply_markup=_cancel_menu(lang),
        parse_mode="HTML",
    )
    await store_message_id(state, msg)
    await state.set_state(ManageManagerState.waiting_new_password)


@router.message(ManageManagerState.waiting_new_password)
async def process_manager_new_password(
    message: Message,
    state: FSMContext,
    bot: Bot,
    lang: str = "ru",
    tenant_db: Database | None = None,
):
    await delete_user_message(message)
    if _is_cancel(message.text):
        await _complete_flow(message, bot, state, lang, tenant_db, t(lang, "manager_action_cancelled"))
        return

    password = (message.text or "").strip()
    if len(password) < 4:
        await clean_old_messages(bot, message.chat.id, state)
        msg = await message.answer(
            f"{t(lang, 'password_too_short')}\n\n{t(lang, 'ask_new_password')}",
            reply_markup=_cancel_menu(lang),
            parse_mode="HTML",
        )
        await store_message_id(state, msg)
        return

    data = await state.get_data()
    username = data.get("selected_manager_username")
    updated = await _change_manager_password(username, password, tenant_db)
    prefix = (
        t(lang, "password_changed", username=html.escape(username))
        if updated
        else t(lang, "manager_not_found")
    )
    await _complete_flow(message, bot, state, lang, tenant_db, prefix)


@router.message(StateFilter(None), F.text.in_(DELETE_MANAGER_BUTTONS))
async def delete_manager_start(
    message: Message,
    state: FSMContext,
    bot: Bot,
    lang: str = "ru",
    role: str | None = None,
    tenant_db: Database | None = None,
):
    await delete_user_message(message)
    await clean_old_messages(bot, message.chat.id, state)
    if not _check_head(role):
        msg = await message.answer(t(lang, "access_denied"), parse_mode="HTML")
        await store_message_id(state, msg)
        return

    await _ask_manager_selection(
        message,
        state,
        lang,
        "select_manager_for_delete",
        ManageManagerState.waiting_manager_for_delete,
        tenant_db,
    )


@router.message(ManageManagerState.waiting_manager_for_delete)
async def process_delete_manager_selection(
    message: Message,
    state: FSMContext,
    bot: Bot,
    lang: str = "ru",
    tenant_db: Database | None = None,
):
    await delete_user_message(message)
    if _is_cancel(message.text):
        await _complete_flow(message, bot, state, lang, tenant_db, t(lang, "manager_action_cancelled"))
        return

    username = await _resolve_manager_selection((message.text or "").strip(), tenant_db)
    if not username:
        await clean_old_messages(bot, message.chat.id, state)
        await _ask_manager_selection(
            message,
            state,
            lang,
            "select_manager_for_delete",
            ManageManagerState.waiting_manager_for_delete,
            tenant_db,
            t(lang, "manager_not_found"),
        )
        return

    await state.update_data(selected_manager_username=username)
    await clean_old_messages(bot, message.chat.id, state)
    msg = await message.answer(
        t(lang, "manager_delete_confirm", username=html.escape(username)),
        reply_markup=_delete_confirm_menu(lang),
        parse_mode="HTML",
    )
    await store_message_id(state, msg)
    await state.set_state(ManageManagerState.waiting_delete_confirm)


@router.message(ManageManagerState.waiting_delete_confirm)
async def process_delete_manager_confirm(
    message: Message,
    state: FSMContext,
    bot: Bot,
    lang: str = "ru",
    tenant_db: Database | None = None,
):
    await delete_user_message(message)
    text = (message.text or "").strip()
    if _is_cancel(text):
        await _complete_flow(message, bot, state, lang, tenant_db, t(lang, "manager_action_cancelled"))
        return

    if text not in CONFIRM_DELETE_BUTTONS:
        data = await state.get_data()
        username = data.get("selected_manager_username", "")
        await clean_old_messages(bot, message.chat.id, state)
        msg = await message.answer(
            t(lang, "manager_delete_confirm", username=html.escape(username)),
            reply_markup=_delete_confirm_menu(lang),
            parse_mode="HTML",
        )
        await store_message_id(state, msg)
        return

    data = await state.get_data()
    username = data.get("selected_manager_username")
    deleted = await _delete_manager(username, tenant_db)
    prefix = (
        t(lang, "manager_deleted", username=html.escape(username))
        if deleted
        else t(lang, "manager_not_found")
    )
    await _complete_flow(message, bot, state, lang, tenant_db, prefix)