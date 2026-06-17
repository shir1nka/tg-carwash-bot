"""
services/notification.py — handles all Telegram messaging to roles

Multi-tenant: accepts tenant_db parameter.
"""
from aiogram import Bot
from config import SAAS_ADMIN_ID
from utils.logger import logger
from utils.i18n import t
from utils.helpers import format_price
from entities.models import Order
from repositories.session_repo import SessionRepository


async def _get_lang(telegram_id: int, tenant_db=None) -> str:
    if tenant_db is None:
        from db.master_db import master_db as db
    else:
        db = tenant_db
    try:
        session_repo = SessionRepository(db)
        _, _, lang = session_repo.is_valid(telegram_id)
        return lang
    except Exception:
        return "ru"


async def notify_employee_assigned(bot: Bot, employee_telegram_id: int, order: Order, tenant_db=None) -> None:
    lang = await _get_lang(employee_telegram_id, tenant_db)
    text = t(lang, "notify_new_order",
             id=order.id,
             vtype=order.vehicle_type,
             total=format_price(order.total_price))
    try:
        await bot.send_message(employee_telegram_id, text, parse_mode="HTML")
    except Exception as e:
        logger.error(f"Failed to notify employee {employee_telegram_id}: {e}")


async def notify_admin_completed(bot: Bot, order: Order, tenant_db=None) -> None:
    if not SAAS_ADMIN_ID:
        return
    lang = await _get_lang(int(SAAS_ADMIN_ID), tenant_db)
    text = t(lang, "notify_order_completed",
             id=order.id,
             emp=getattr(order, "employee_name", "?"),
             total=format_price(order.total_price),
             started=getattr(order, "started_at", "?"),
             completed=getattr(order, "completed_at", "?"))
    try:
        await bot.send_message(SAAS_ADMIN_ID, text, parse_mode="HTML")
    except Exception as e:
        logger.error(f"Failed to notify admin {SAAS_ADMIN_ID}: {e}")
