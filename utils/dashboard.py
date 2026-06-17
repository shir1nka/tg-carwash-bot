"""utils/dashboard.py — Dashboard generation for HEAD and MANAGER roles"""

from datetime import datetime
from db.database import Database
from utils.helpers import format_price
from utils.i18n import t


async def generate_head_dashboard(tenant_db: Database, tenant_name: str, lang: str = "ru") -> str:
    """Generate a beautiful dashboard for HEAD with today's stats."""
    today_start = datetime.now().strftime("%Y-%m-%d 00:00:00")
    today_end = datetime.now().strftime("%Y-%m-%d 23:59:59")


    order_stats = await tenant_db.fetchone(
        """
        SELECT
            COUNT(*) as total_orders,
            COALESCE(SUM(CASE WHEN status = 'completed' THEN total_price ELSE 0 END), 0) as revenue,
            COALESCE(SUM(CASE WHEN status = 'in_progress' THEN 1 ELSE 0 END), 0) as in_progress
        FROM orders
        WHERE created_at >= ? AND created_at <= ?
        """,
        (today_start, today_end),
    )

    shift = await tenant_db.fetchone(
        "SELECT is_open FROM shifts WHERE is_open = 1 LIMIT 1"
    )

    emp_count = await tenant_db.fetchone(
        "SELECT COUNT(*) as cnt FROM employees WHERE is_active = 1"
    )

    mgr_count = await tenant_db.fetchone("SELECT COUNT(*) as cnt FROM managers")

    total_orders = order_stats["total_orders"] if order_stats else 0
    revenue = order_stats["revenue"] if order_stats else 0
    in_progress = order_stats["in_progress"] if order_stats else 0
    shift_status = t(lang, "dashboard_shift_open") if shift and shift["is_open"] else t(lang, "dashboard_shift_closed")
    employees = emp_count["cnt"] if emp_count else 0
    managers = mgr_count["cnt"] if mgr_count else 0

    dashboard = (
        f"🏪 <b>{tenant_name}</b>\n"
        f"{'═' * 20}\n\n"
        f"{t(lang, 'dashboard_today')} <b>{datetime.now().strftime('%d.%m.%Y')}</b>\n\n"
        f"{t(lang, 'dashboard_orders')} <b>{total_orders}</b>\n"
        f"{t(lang, 'dashboard_revenue')} <b>{format_price(revenue)}</b>\n"
        f"{t(lang, 'dashboard_in_progress')} <b>{in_progress}</b>\n"
        f"{t(lang, 'dashboard_shift')} {shift_status}\n\n"
        f"{t(lang, 'dashboard_employees')} <b>{employees}</b>\n"
        f"{t(lang, 'dashboard_managers')} <b>{managers}</b>\n"
    )
    return dashboard


async def generate_manager_dashboard(tenant_db: Database, username: str, lang: str = "ru") -> str:
    """Generate a simple dashboard for MANAGER with today's personal stats."""
    today_start = datetime.now().strftime("%Y-%m-%d 00:00:00")
    today_end = datetime.now().strftime("%Y-%m-%d 23:59:59")

    order_stats = await tenant_db.fetchone(
        """
        SELECT
            COUNT(*) as total_orders,
            COALESCE(SUM(CASE WHEN status = 'completed' THEN total_price ELSE 0 END), 0) as revenue,
            COALESCE(SUM(CASE WHEN status = 'in_progress' THEN 1 ELSE 0 END), 0) as in_progress
        FROM orders o
        WHERE o.created_at >= ? AND o.created_at <= ?
        """,
        (today_start, today_end),
    )

    shift = await tenant_db.fetchone(
        "SELECT is_open FROM shifts WHERE is_open = 1 LIMIT 1"
    )

    total_orders = order_stats["total_orders"] if order_stats else 0
    revenue = order_stats["revenue"] if order_stats else 0
    in_progress = order_stats["in_progress"] if order_stats else 0
    shift_status = t(lang, "dashboard_shift_open") if shift and shift["is_open"] else t(lang, "dashboard_shift_closed")

    dashboard = (
        f"🧑‍💼 <b>{username}</b>\n"
        f"{'═' * 20}\n\n"
        f"{t(lang, 'dashboard_today')} <b>{datetime.now().strftime('%d.%m.%Y')}</b>\n\n"
        f"{t(lang, 'dashboard_orders')} <b>{total_orders}</b>\n"
        f"{t(lang, 'dashboard_revenue')} <b>{format_price(revenue)}</b>\n"
        f"{t(lang, 'dashboard_in_progress')} <b>{in_progress}</b>\n"
        f"{t(lang, 'dashboard_shift')} {shift_status}\n"
    )
    return dashboard