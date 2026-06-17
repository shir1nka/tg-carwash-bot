"""handlers/admin/expenses.py - expense management for HEAD and MANAGER roles."""
from aiogram import Router, F
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message

from utils.message_cleaner import answer_and_delete_prev
from constants.enums import Role
from db.database import Database
from keyboards.reply_kb import (
    cancel_reply_menu,
    expenses_reply_menu,
    head_reply_menu,
    manager_reply_menu,
)
from utils.helpers import format_price
from utils.i18n import t

router = Router()


class ExpenseState(StatesGroup):
    waiting_description = State()
    waiting_amount = State()


def _check_access(role: str | None) -> bool:
    return role in (Role.HEAD, Role.MANAGER)


def _get_menu(lang: str, role: str | None):
    if role == Role.MANAGER:
        return manager_reply_menu(lang)
    return head_reply_menu(lang)


def _cancel_buttons() -> set[str]:
    return {t("ru", "btn_cancel"), t("uz", "btn_cancel")}


def _creator_label(message: Message, role: str | None, lang: str, user_display_name: str | None = None) -> str:
    if role == Role.HEAD:
        return _localize_creator(user_display_name, lang) or ("Глава" if lang == "ru" else "Rahbar")

    user = message.from_user
    name = _localize_creator(user_display_name, lang) or ""
    if user:
        name = name or user.full_name or user.username or str(user.id)

    prefix = "Менеджер" if lang == "ru" else "Menejer"
    return f"{prefix} {name}".strip()


def _localize_creator(value: str | None, lang: str) -> str:
    if not value:
        return ""
    value = str(value).strip()
    if lang == "uz":
        if value == "Глава":
            return "Rahbar"
        if value.startswith("Менеджер "):
            return "Menejer " + value.removeprefix("Менеджер ").strip()
        if value.startswith("Пользователь "):
            return "Foydalanuvchi " + value.removeprefix("Пользователь ").strip()
    if lang == "ru":
        if value == "Rahbar":
            return "Глава"
        if value.startswith("Menejer "):
            return "Менеджер " + value.removeprefix("Menejer ").strip()
        if value.startswith("Foydalanuvchi "):
            return "Пользователь " + value.removeprefix("Foydalanuvchi ").strip()
    return value


def _format_creator(
    value: str | None,
    lang: str,
    current_user_id: int | None = None,
    role: str | None = None,
    user_display_name: str | None = None,
    current_user_name: str | None = None,
) -> str:
    if not value:
        return "-"
    value = str(value)
    if value.isdigit():
        if current_user_id is not None and value == str(current_user_id):
            if role == Role.HEAD:
                return _localize_creator(user_display_name, lang) or ("Глава" if lang == "ru" else "Rahbar")
            if role == Role.MANAGER:
                name = _localize_creator(user_display_name, lang) or current_user_name or value
                prefix = "Менеджер" if lang == "ru" else "Menejer"
                return f"{prefix} {name}".strip()
        return f"{'Пользователь' if lang == 'ru' else 'Foydalanuvchi'} {value}"
    return _localize_creator(value, lang)


async def _ensure_expenses_table(tenant_db: Database) -> None:
    await tenant_db.execute(
        """
        CREATE TABLE IF NOT EXISTS expenses (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            tenant_slug TEXT,
            amount      REAL    NOT NULL,
            description TEXT    NOT NULL,
            created_by  TEXT,
            created_at  TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
        )
        """
    )
    await tenant_db.execute("CREATE INDEX IF NOT EXISTS idx_expenses_created_at ON expenses(created_at)")


async def _normalize_old_creators(tenant_db: Database) -> None:
    rows = await tenant_db.fetchall(
        """
        SELECT e.created_by, s.role, s.display_name
        FROM expenses e
        JOIN sessions s ON e.created_by = CAST(s.telegram_id AS TEXT)
        WHERE e.created_by GLOB '[0-9]*'
          AND s.display_name IS NOT NULL
          AND s.display_name != ''
        """
    )
    for row in rows:
        role = row["role"]
        name = str(row["display_name"]).strip()
        if role == Role.HEAD:
            label = "Глава"
        elif role == Role.MANAGER:
            label = name if name.startswith(("Менеджер ", "Menejer ")) else f"Менеджер {name}"
        else:
            continue
        await tenant_db.execute(
            "UPDATE expenses SET created_by = ? WHERE created_by = ?",
            (label, row["created_by"]),
        )


@router.message(StateFilter(None), F.text.in_(["💸 Расходы", "💸 Xarajatlar"]))
async def expenses_menu(message: Message, lang: str = "ru", role: str | None = None):
    """Show expense actions."""
    if not _check_access(role):
        await message.answer(t(lang, "access_denied"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return

    await message.answer(t(lang, "expenses_menu_title"), reply_markup=expenses_reply_menu(lang), parse_mode="HTML")


@router.message(StateFilter(None), F.text.in_(["📋 Список расходов", "📋 Xarajatlar ro'yxati"]))
async def list_expenses(
    message: Message,
    lang: str = "ru",
    role: str | None = None,
    tenant_db: Database | None = None,
    user_display_name: str | None = None,
):
    """Show recent expenses."""
    if not _check_access(role):
        await message.answer(t(lang, "access_denied"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return
    if not tenant_db:
        await message.answer(t(lang, "error_system"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return

    await _ensure_expenses_table(tenant_db)
    await _normalize_old_creators(tenant_db)
    rows = await tenant_db.fetchall("SELECT * FROM expenses ORDER BY created_at DESC LIMIT 50")
    text = t(lang, "expenses_list_title") + "\n\n"
    if not rows:
        text += t(lang, "expenses_empty")
    else:
        lines = []
        current_user_id = message.from_user.id if message.from_user else None
        current_user_name = message.from_user.full_name if message.from_user else None
        for row in rows:
            lines.append(
                f"📅 <b>{str(row['created_at'])[:16]}</b>\n"
                f"💰 {format_price(row['amount'])}\n"
                f"📝 {row['description']}\n"
                f"👤 {t(lang, 'created_by')}: "
                f"{_format_creator(row['created_by'], lang, current_user_id, role, user_display_name, current_user_name)}"
            )
        text += "\n\n".join(lines)

    await message.answer(text, reply_markup=expenses_reply_menu(lang), parse_mode="HTML")


@router.message(StateFilter(None), F.text.in_(["➕ Добавить расход", "➕ Xarajat qo'shish"]))
async def add_expense_start(
    message: Message,
    state: FSMContext,
    lang: str = "ru",
    role: str | None = None,
):
    """Start expense creation: description first, then amount."""
    if not _check_access(role):
        await answer_and_delete_prev(message.bot, state, message,t(lang, "access_denied"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return

    await state.clear()
    await state.set_state(ExpenseState.waiting_description)
    await answer_and_delete_prev(message.bot, state, message,t(lang, "ask_exp_description"), reply_markup=cancel_reply_menu(lang), parse_mode="HTML")


@router.message(ExpenseState.waiting_description)
async def process_expense_description(
    message: Message,
    state: FSMContext,
    lang: str = "ru",
    role: str | None = None,
):
    """Store expense description."""
    description = (message.text or "").strip()
    if description in _cancel_buttons():
        await state.clear()
        await answer_and_delete_prev(message.bot, state, message,t(lang, "manager_action_cancelled"), reply_markup=_get_menu(lang, role))
        return
    if not description:
        await answer_and_delete_prev(message.bot, state, message,t(lang, "ask_exp_description"), reply_markup=cancel_reply_menu(lang), parse_mode="HTML")
        return

    await state.update_data(description=description)
    await state.set_state(ExpenseState.waiting_amount)
    await answer_and_delete_prev(message.bot, state, message,t(lang, "ask_exp_amount"), reply_markup=cancel_reply_menu(lang), parse_mode="HTML")


@router.message(ExpenseState.waiting_amount)
async def process_expense_amount(
    message: Message,
    state: FSMContext,
    lang: str = "ru",
    role: str | None = None,
    tenant_db: Database | None = None,
    tenant_slug: str | None = None,
    user_display_name: str | None = None,
):
    """Save expense after amount is entered."""
    text = (message.text or "").strip()
    if text in _cancel_buttons():
        await state.clear()
        await answer_and_delete_prev(message.bot, state, message,t(lang, "manager_action_cancelled"), reply_markup=_get_menu(lang, role))
        return
    if not tenant_db:
        await state.clear()
        await answer_and_delete_prev(message.bot, state, message,t(lang, "error_system"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return

    try:
        amount = float(text.replace(" ", "").replace(",", "."))
        if amount <= 0:
            raise ValueError
    except ValueError:
        await answer_and_delete_prev(message.bot, state, message,t(lang, "invalid_amount"), reply_markup=cancel_reply_menu(lang))
        return

    data = await state.get_data()
    description = data.get("description", "")
    created_by = _creator_label(message, role, lang, user_display_name)

    await _ensure_expenses_table(tenant_db)
    await tenant_db.execute(
        "INSERT INTO expenses (tenant_slug, amount, description, created_by) VALUES (?, ?, ?, ?)",
        (tenant_slug, amount, description, created_by),
    )
    await state.clear()
    await answer_and_delete_prev(message.bot, state, message,t(lang, "expense_created"), reply_markup=expenses_reply_menu(lang), parse_mode="HTML")
