"""
bot.py — Entry point
"""
import asyncio
import os
import sys
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.fsm.storage.memory import MemoryStorage
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import psutil

from config import BOT_TOKEN, SAAS_ADMIN_ID
from db.tenant_db_manager import tenant_manager
from utils.logger import logger
from middlewares.auth_middleware import AuthMiddleware
from handlers.admin_saas import router as saas_router

# Process locking
PID_FILE = ".bot_pid"
bot_instance = None

# Routers
from handlers.auth import router as auth_router
from handlers.admin.employees import router as admin_emp_router
from handlers.admin.services import router as admin_srv_router
from handlers.admin.orders import router as admin_ord_router
from handlers.admin.shifts import router as admin_shf_router
from handlers.admin.reports import router as admin_rep_router
from handlers.admin.expenses import router as admin_exp_router
from handlers.admin.attendance import router as admin_att_router
from handlers.admin.managers import router as admin_mgr_router
from handlers.admin.car_types import router as admin_ct_router
# from handlers.admin.tenants import router as admin_ten_router  # TODO: Create tenants module
from scheduler.daily_tasks import send_daily_summary
from scheduler.backups import run_backup
from scheduler.report_scheduler import generate_weekly_reports, generate_monthly_reports

def check_existing_instance():
    """Check if another bot instance is already running"""
    if os.path.exists(PID_FILE):
        try:
            with open(PID_FILE, 'r') as f:
                pid = int(f.read().strip())
            
            # Check if process is still running
            if psutil.pid_exists(pid):
                process = psutil.Process(pid)
                if 'python' in process.name().lower():
                    logger.error(f"Bot instance already running with PID {pid}")
                    return True
            else:
                # Process is dead, remove stale PID file
                os.remove(PID_FILE)
        except (ValueError, FileNotFoundError, psutil.NoSuchProcess):
            # Invalid PID file, remove it
            try:
                os.remove(PID_FILE)
            except FileNotFoundError:
                pass
    return False

def create_pid_file():
    """Create PID file for current instance"""
    with open(PID_FILE, 'w') as f:
        f.write(str(os.getpid()))

def remove_pid_file():
    """Remove PID file on shutdown"""
    try:
        os.remove(PID_FILE)
    except FileNotFoundError:
        pass

async def shutdown_bot():
    """Graceful shutdown of bot"""
    global bot_instance
    if bot_instance:
        logger.info("Shutting down bot...")
        await tenant_manager.close_all()
        await bot_instance.session.close()
        remove_pid_file()
        logger.info("Bot stopped gracefully.")

async def main():
    global bot_instance
    
    # Check for existing instance
    if check_existing_instance():
        logger.error("Another bot instance is already running. Please stop it first.")
        sys.exit(1)
    
    # Create PID file
    create_pid_file()
    logger.info(f"Starting bot instance with PID {os.getpid()}")
    
    # Initialize global DB (needed as fallback for SAAS_ADMIN)
    from db.database import db
    logger.info("Initializing global DB...")
    await db.init()
    logger.info("Initializing Tenant Manager...")
    await tenant_manager.init()

    bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
    bot_instance = bot
    dp = Dispatcher(storage=MemoryStorage())
    
    # ── Global auto-cleanup of old messages
    from utils.message_cleaner import apply_monkey_patches, MessageCleanupMiddleware
    apply_monkey_patches()
    dp.message.middleware(MessageCleanupMiddleware())

    # ── Middlewares
    dp.message.middleware(AuthMiddleware())
    dp.callback_query.middleware(AuthMiddleware())

    # ── Register Routers (text-based only, no inline keyboards)
    dp.include_router(auth_router)
    dp.include_router(admin_emp_router)
    dp.include_router(admin_srv_router)
    dp.include_router(admin_ord_router)
    dp.include_router(admin_shf_router)
    dp.include_router(admin_exp_router)
    dp.include_router(admin_att_router)
    dp.include_router(admin_rep_router)
    dp.include_router(admin_mgr_router)
    dp.include_router(admin_ct_router)
    # dp.include_router(admin_ten_router)  # TODO: Create tenants module
    dp.include_router(saas_router)
        
    # ── Scheduler
    scheduler = AsyncIOScheduler()
    scheduler.add_job(send_daily_summary, "cron", hour=21, minute=0, args=[bot])
    scheduler.add_job(run_backup, "cron", hour=3, minute=0)
    scheduler.add_job(generate_weekly_reports, "cron", day_of_week="mon", hour=0, minute=0, args=[bot])
    scheduler.add_job(generate_monthly_reports, "cron", day=1, hour=0, minute=0, args=[bot])
    scheduler.start()
    logger.info("Scheduler started.")

    try:
        logger.info("Starting Telegram Bot Polling...")
        await dp.start_polling(
            bot, 
            allowed_updates=dp.resolve_used_update_types(),
            skip_updates=True,
            polling_timeout=30
        )
    except Exception as e:
        logger.error(f"Polling error: {e}")
        if "Conflict" in str(e):
            logger.error("Telegram conflict detected - another instance may be running")
        raise
    finally:
        scheduler.shutdown(wait=False)
        await shutdown_bot()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logger.info("Application shutdown requested.")
        remove_pid_file()
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        remove_pid_file()
        raise
