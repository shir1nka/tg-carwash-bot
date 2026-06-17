"""
scheduler/daily_tasks.py — APScheduler jobs mapping to daily tasks

Multi-tenant: iterates over all active tenants and sends reports to each HEAD.
"""
from aiogram import Bot
from datetime import datetime

from db.tenant_db_manager import tenant_manager
from db.master_db import master_db
from repositories.shift_repo import ShiftRepository
from utils.logger import logger
from utils.helpers import format_price


async def send_daily_summary(bot: Bot) -> None:
    """Send daily stats to each tenant's HEAD at the end of the day."""
    try:
        tenants = await master_db.get_all_tenants()
        active_tenants = [t for t in tenants if t["is_active"]]

        if not active_tenants:
            logger.info("No active tenants for daily summary")
            return

        for tenant in active_tenants:
            try:
                tenant_db = await tenant_manager.get_tenant_db(tenant["slug"])
                shift_repo = ShiftRepository(tenant_db)
                shift = await shift_repo.get_open()

                # Get HEAD telegram_id for this tenant
                head_tg_id = await master_db.get_tenant_head(tenant["slug"])
                if not head_tg_id:
                    logger.warning(f"No HEAD user bound to tenant '{tenant['slug']}', skipping summary")
                    continue

                if shift:
                    total = shift.total_cash + shift.total_card + shift.total_transfer
                    text = (
                        f"📊 <b>Ежедневный отчет — {tenant['name']}</b>\n"
                        f"📅 {datetime.now().strftime('%d.%m.%Y')}\n\n"
                        f"Текущая открытая смена:\n"
                        f"💰 <b>Выручка:</b> {format_price(total)} руб."
                    )
                else:
                    text = (
                        f"📊 <b>Ежедневный отчет — {tenant['name']}</b>\n"
                        f"📅 {datetime.now().strftime('%d.%m.%Y')}\n\n"
                        f"Сегодня не было открытых смен."
                    )

                await bot.send_message(head_tg_id, text, parse_mode="HTML")
                logger.info(f"Daily summary sent to tenant '{tenant['slug']}' (user {head_tg_id})")

            except Exception as e:
                logger.error(f"Failed to send daily summary for tenant '{tenant['slug']}': {e}")

    except Exception as e:
        logger.error(f"Failed to process daily summaries: {e}")