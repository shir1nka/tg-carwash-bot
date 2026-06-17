"""handlers/admin/shifts.py — Text-based shift management"""
from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import StateFilter

from db.database import Database
from services.shift_service import open_shift, close_shift, get_current_shift
from constants.enums import Role
from utils.i18n import t
from utils.helpers import format_price
from keyboards.reply_kb import head_reply_menu, manager_reply_menu, shift_action_reply_menu

router = Router()


def _check_access(role: str | None) -> bool:
    return role in (Role.HEAD, Role.MANAGER)


def _get_menu(lang: str, role: str | None):
    if role == Role.MANAGER:
        return manager_reply_menu(lang)
    return head_reply_menu(lang)


@router.message(StateFilter(None), F.text.in_(["💵 Касса (Смена)", "💵 Kassa (Smena)"]))
async def show_shift(message: Message, lang: str = "ru", role: str | None = None,
                     tenant_db: Database | None = None):
    """Show shift status with reply action buttons."""
    shift = await get_current_shift(tenant_db) if tenant_db else None

    if shift:
        total = shift.total_cash + shift.total_card + shift.total_transfer
        text = t(lang, "shift_open",
                 opened_at=shift.opened_at,
                 cash=format_price(shift.total_cash),
                 card=format_price(shift.total_card),
                 transfer=format_price(shift.total_transfer),
                 total=format_price(total))
    else:
        text = t(lang, "shift_closed")

    await message.answer(text, reply_markup=shift_action_reply_menu(lang, bool(shift)), parse_mode="HTML")


@router.message(StateFilter(None), F.text.in_([
    "открыть", "Открыть", "open", "Open",
    "🟢 Открыть смену", "🟢 Smenani ochish",
]))
async def open_shift_cmd(message: Message, lang: str = "ru", role: str | None = None,
                         tenant_db: Database | None = None):
    """Open shift from a reply button or text command."""
    if not tenant_db:
        await message.answer("❌ Ошибка: не удалось определить базу данных")
        return
    shift = await get_current_shift(tenant_db)
    if shift:
        await message.answer(t(lang, "shift_already_open"), reply_markup=_get_menu(lang, role))
        return
    await open_shift(tenant_db)
    await message.answer(t(lang, "shift_opened_success"), reply_markup=_get_menu(lang, role), parse_mode="HTML")


@router.message(StateFilter(None), F.text.in_([
    "закрыть", "Закрыть", "close", "Close",
    "🔴 Закрыть смену", "🔴 Smenani yopish",
]))
async def close_shift_cmd(message: Message, lang: str = "ru", role: str | None = None,
                          tenant_db: Database | None = None):
    """Close shift from a reply button or text command."""
    if not tenant_db:
        await message.answer("❌ Ошибка: не удалось определить базу данных")
        return
    shift = await get_current_shift(tenant_db)
    if not shift:
        await message.answer(t(lang, "shift_already_closed"), reply_markup=_get_menu(lang, role))
        return
    
    success, msg = await close_shift(tenant_db)
    if success:
        await message.answer(
            t(lang, "shift_closed_success", stats=""),
            reply_markup=_get_menu(lang, role),
            parse_mode="HTML",
        )
    else:
        await message.answer(
            f"❌ {msg}",
            reply_markup=_get_menu(lang, role),
        )