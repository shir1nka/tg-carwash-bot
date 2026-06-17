"""
scheduler/report_scheduler.py — Auto-generate weekly & monthly reports.

Iterates over all active tenants, generates the report, saves to archive,
and sends the file to the tenant's HEAD via Telegram.
"""
import os
import tempfile
from datetime import datetime, timedelta

from aiogram import Bot
from aiogram.types import FSInputFile

from constants.enums import Role
from db.tenant_db_manager import tenant_manager
from db.master_db import master_db
from utils.reports import generate_full_report, save_to_archive
from utils.logger import logger


def _last_week_range() -> tuple[str, str]:
    """Return (monday, sunday) of the previous week."""
    today = datetime.now()
    last_monday = today - timedelta(days=today.weekday() + 7)
    last_sunday = last_monday + timedelta(days=6)
    return last_monday.strftime("%Y-%m-%d"), last_sunday.strftime("%Y-%m-%d")


def _last_month_range() -> tuple[str, str]:
    """Return (1st, last day) of the previous month."""
    today = datetime.now()
    first_of_current = today.replace(day=1)
    last_of_prev = first_of_current - timedelta(days=1)
    first_of_prev = last_of_prev.replace(day=1)
    return first_of_prev.strftime("%Y-%m-%d"), last_of_prev.strftime("%Y-%m-%d")


async def generate_weekly_reports(bot: Bot) -> None:
    """Generate and send weekly reports for all active tenants (every Monday)."""
    await _generate_for_all("weekly", bot)


async def generate_monthly_reports(bot: Bot) -> None:
    """Generate and send monthly reports for all active tenants (1st of month)."""
    await _generate_for_all("monthly", bot)


async def _generate_for_all(report_type: str, bot: Bot) -> None:
    try:
        tenants = await master_db.get_all_tenants()
        active = [t for t in tenants if t["is_active"]]
        if not active:
            return

        if report_type == "weekly":
            sd, ed = _last_week_range()
        else:
            sd, ed = _last_month_range()

        label = "Еженедельный" if report_type == "weekly" else "Ежемесячный"

        for tenant in active:
            try:
                tenant_db = await tenant_manager.get_tenant_db(tenant["slug"])
                head_tg = await master_db.get_tenant_head(tenant["slug"])
                if not head_tg:
                    continue

                head_lang = "ru"
                if head_tg:
                    row = await tenant_db.fetchone(
                        "SELECT language FROM sessions WHERE telegram_id=? AND role=?",
                        (head_tg, Role.HEAD),
                    )
                    if row:
                        head_lang = row["language"]

                tmp = tempfile.NamedTemporaryFile(
                    prefix=f"auto_{report_type}_", suffix=".xlsx", delete=False
                )
                tmp_path = tmp.name
                tmp.close()

                await generate_full_report(tmp_path, days=None, lang=head_lang,
                                             tenant_db=tenant_db,
                                             start_date=sd, end_date=ed)

                await save_to_archive(tmp_path, report_type, sd, ed,
                                       tenant["slug"], tenant_db, lang=head_lang)

                await bot.send_document(
                    head_tg,
                    FSInputFile(tmp_path),
                    caption=f"{label} отчет ({sd} — {ed}) — {tenant['name']}",
                    parse_mode="HTML",
                )

                logger.info(f"Auto {report_type} report sent to tenant '{tenant['slug']}'")

                try:
                    if os.path.exists(tmp_path):
                        os.remove(tmp_path)
                except Exception:
                    pass

            except Exception as e:
                logger.error(f"Auto {report_type} report failed for '{tenant['slug']}': {e}")
    except Exception as e:
        logger.error(f"Auto {report_type} reports failed: {e}")
