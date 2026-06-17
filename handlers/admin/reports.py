"""handlers/admin/reports.py — Week / month / archive Excel report flow"""
import os
import tempfile
from datetime import datetime, timedelta

from aiogram import Router, F
from aiogram.types import Message, FSInputFile
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext

from constants.enums import Role
from db.database import Database
from utils.i18n import t
from utils.reports import generate_full_report, save_to_archive, list_archived_reports, get_archive_record
from keyboards.reply_kb import head_reply_menu, report_choice_menu, archive_type_menu, archive_list_menu
from utils.message_cleaner import clean_old_messages, answer_and_delete_prev

router = Router()


def _check_head(role: str | None) -> bool:
    return role == Role.HEAD


def _btn_text(lang: str, key: str) -> str:
    return t(lang, key)


def _match_archive(message_text: str, archived: list[dict]) -> dict | None:
    """Match a message text to an archived report button label."""
    for rec in archived:
        start = rec["period_start"][5:]
        end = rec["period_end"][5:]
        gen_time = str(rec.get("generated_at", ""))[11:16]
        label = f"📅 {start}—{end} {gen_time}"
        if message_text == label:
            return rec
    return None


# ── Entry point: show report choice menu ───────────────────────

@router.message(StateFilter(None), F.text.in_(["📊 Отчет Excel", "📊 Excel hisobot"]))
async def report_choice(message: Message, state: FSMContext, lang: str = "ru",
                         role: str | None = None, tenant_db: Database | None = None,
                         tenant_slug: str | None = None):
    """Show the report period choice menu."""
    menu = head_reply_menu(lang)
    if not _check_head(role):
        await clean_old_messages(message.bot, message.chat.id, state)
        await message.answer(t(lang, "access_denied"), reply_markup=menu)
        return

    await answer_and_delete_prev(
        message.bot, state, message,
        t(lang, "report_choice_prompt"),
        reply_markup=report_choice_menu(lang),
    )


# ── Generate weekly report ────────────────────────────────────

def _week_range() -> tuple[str, str]:
    """Return (monday, today) for current week."""
    now = datetime.now()
    monday = now - timedelta(days=now.weekday())
    return monday.strftime("%Y-%m-%d"), now.strftime("%Y-%m-%d")


def _month_range() -> tuple[str, str]:
    """Return (1st of month, today) for current month."""
    now = datetime.now()
    first = now.replace(day=1)
    return first.strftime("%Y-%m-%d"), now.strftime("%Y-%m-%d")


@router.message(StateFilter(None), F.text.in_(["📅 За неделю", "📅 Haftalik"]))
async def send_weekly_report(message: Message, state: FSMContext, lang: str = "ru",
                              role: str | None = None, tenant_db: Database | None = None,
                              tenant_slug: str | None = None):
    if not _check_head(role):
        return

    loading = await answer_and_delete_prev(
        message.bot, state, message,
        t(lang, "report_loading"),
        reply_markup=report_choice_menu(lang),
    )

    try:
        tmp = tempfile.NamedTemporaryFile(prefix="carwash_weekly_", suffix=".xlsx", delete=False)
        tmp_path = tmp.name
        tmp.close()

        sd, ed = _week_range()
        await generate_full_report(tmp_path, days=None, lang=lang, tenant_db=tenant_db,
                                    start_date=sd, end_date=ed)

        await save_to_archive(tmp_path, "weekly", sd, ed, tenant_slug or "", tenant_db, lang=lang)

        await loading.delete()
        filename = t(lang, "report_caption")
        await message.answer_document(FSInputFile(tmp_path), caption=filename,
                                       reply_markup=report_choice_menu(lang))
    except Exception as e:
        await message.answer(f"❌ {e}", reply_markup=report_choice_menu(lang))
    finally:
        try:
            if "tmp_path" in locals() and tmp_path and os.path.exists(tmp_path):
                os.remove(tmp_path)
                tmp_path = None
        except Exception:
            pass


# ── Generate monthly report ───────────────────────────────────

@router.message(StateFilter(None), F.text.in_(["📅 За месяц", "📅 Oylik"]))
async def send_monthly_report(message: Message, state: FSMContext, lang: str = "ru",
                               role: str | None = None, tenant_db: Database | None = None,
                               tenant_slug: str | None = None):
    if not _check_head(role):
        return

    loading = await answer_and_delete_prev(
        message.bot, state, message,
        t(lang, "report_loading"),
        reply_markup=report_choice_menu(lang),
    )

    try:
        tmp = tempfile.NamedTemporaryFile(prefix="carwash_monthly_", suffix=".xlsx", delete=False)
        tmp_path = tmp.name
        tmp.close()

        sd, ed = _month_range()
        await generate_full_report(tmp_path, days=None, lang=lang, tenant_db=tenant_db,
                                    start_date=sd, end_date=ed)

        await save_to_archive(tmp_path, "monthly", sd, ed, tenant_slug or "", tenant_db, lang=lang)

        await loading.delete()
        filename = t(lang, "report_caption")
        await message.answer_document(FSInputFile(tmp_path), caption=filename,
                                       reply_markup=report_choice_menu(lang))
    except Exception as e:
        await message.answer(f"❌ {e}", reply_markup=report_choice_menu(lang))
    finally:
        try:
            if "tmp_path" in locals() and tmp_path and os.path.exists(tmp_path):
                os.remove(tmp_path)
                tmp_path = None
        except Exception:
            pass


# ── Generate all-time report ─────────────────────────────────

@router.message(StateFilter(None), F.text.in_(["📅 Вся история", "📅 Butun tarix"]))
async def send_alltime_report(message: Message, state: FSMContext, lang: str = "ru",
                               role: str | None = None, tenant_db: Database | None = None,
                               tenant_slug: str | None = None):
    """Generate a full report from the very first order."""
    if not _check_head(role):
        return

    loading = await answer_and_delete_prev(
        message.bot, state, message,
        t(lang, "report_loading"),
        reply_markup=report_choice_menu(lang),
    )

    try:
        tmp = tempfile.NamedTemporaryFile(prefix="carwash_full_", suffix=".xlsx", delete=False)
        tmp_path = tmp.name
        tmp.close()

        row = await tenant_db.fetchone("SELECT MIN(created_at) FROM orders")
        if row and row[0]:
            sd = str(row[0])[:10]
        else:
            sd = datetime.now().strftime("%Y-%m-%d")
        ed = datetime.now().strftime("%Y-%m-%d")

        await generate_full_report(tmp_path, days=None, lang=lang, tenant_db=tenant_db,
                                    start_date=sd, end_date=ed)

        await save_to_archive(tmp_path, "full", sd, ed, tenant_slug or "", tenant_db, lang=lang)

        await loading.delete()
        filename = t(lang, "report_caption")
        await message.answer_document(FSInputFile(tmp_path), caption=filename,
                                       reply_markup=report_choice_menu(lang))
    except Exception as e:
        await message.answer(f"❌ {e}", reply_markup=report_choice_menu(lang))
    finally:
        try:
            if "tmp_path" in locals() and tmp_path and os.path.exists(tmp_path):
                os.remove(tmp_path)
                tmp_path = None
        except Exception:
            pass


# ── Show archive ─────────────────────────────────────────────

@router.message(StateFilter(None), F.text.in_(["📂 Архив", "📂 Arxiv"]))
async def show_archive(message: Message, state: FSMContext, lang: str = "ru",
                        role: str | None = None, tenant_db: Database | None = None):
    if not _check_head(role):
        return

    await answer_and_delete_prev(
        message.bot, state, message,
        t(lang, "report_archive_title"),
        reply_markup=archive_type_menu(lang),
    )


# ── Show weekly archive list ────────────────────────────────

@router.message(StateFilter(None), F.text.in_(["📅 Недельные отчеты", "📅 Haftalik hisobotlar"]))
async def show_weekly_archive(message: Message, state: FSMContext, lang: str = "ru",
                               role: str | None = None, tenant_db: Database | None = None):
    if not _check_head(role):
        return

    archived = await list_archived_reports(tenant_db, 15)
    weekly = [r for r in archived if r["report_type"] == "weekly"]
    if not weekly:
        await answer_and_delete_prev(
            message.bot, state, message,
            t(lang, "report_archive_empty"),
            reply_markup=archive_type_menu(lang),
        )
        return

    await answer_and_delete_prev(
        message.bot, state, message,
        t(lang, "archive_select_report", type=t(lang, "archive_weekly_type")),
        reply_markup=archive_list_menu(lang, weekly),
    )


# ── Show monthly archive list ───────────────────────────────

@router.message(StateFilter(None), F.text.in_(["📅 Месячные отчеты", "📅 Oylik hisobotlar"]))
async def show_monthly_archive(message: Message, state: FSMContext, lang: str = "ru",
                                role: str | None = None, tenant_db: Database | None = None):
    if not _check_head(role):
        return

    archived = await list_archived_reports(tenant_db, 15)
    monthly = [r for r in archived if r["report_type"] == "monthly"]
    if not monthly:
        await answer_and_delete_prev(
            message.bot, state, message,
            t(lang, "report_archive_empty"),
            reply_markup=archive_type_menu(lang),
        )
        return

    await answer_and_delete_prev(
        message.bot, state, message,
        t(lang, "archive_select_report", type=t(lang, "archive_monthly_type")),
        reply_markup=archive_list_menu(lang, monthly),
    )


# ── Send archived report ─────────────────────────────────────

@router.message(StateFilter(None), F.text.startswith("📅 "))
async def send_archived_report(message: Message, state: FSMContext, lang: str = "ru",
                                role: str | None = None, tenant_db: Database | None = None):
    if not _check_head(role):
        return

    archived = await list_archived_reports(tenant_db, 15)
    rec = _match_archive(message.text, archived)
    if not rec:
        await message.answer(t(lang, "invalid_choice"),
                              reply_markup=archive_type_menu(lang))
        return

    same_type = [r for r in archived if r["report_type"] == rec["report_type"]]
    try:
        if os.path.exists(rec["file_path"]):
            await message.answer_document(FSInputFile(rec["file_path"]),
                                           caption=rec["filename"],
                                           reply_markup=archive_list_menu(lang, same_type))
        else:
            await message.answer("❌ Файл не найден.",
                                  reply_markup=archive_list_menu(lang, same_type))
    except Exception as e:
        await message.answer(f"❌ {e}", reply_markup=archive_list_menu(lang, same_type))


# ── Back to report choice from archive ─────────────────────────

@router.message(StateFilter(None), F.text.in_(["🔙 Назад", "🔙 Orqaga"]))
async def back_to_report_choice(message: Message, state: FSMContext, lang: str = "ru",
                                 role: str | None = None):
    if not _check_head(role):
        return
    await answer_and_delete_prev(
        message.bot, state, message,
        t(lang, "report_choice_prompt"),
        reply_markup=report_choice_menu(lang),
    )