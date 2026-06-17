"""
config.py — loads all settings from .env

SaaS multi-tenant configuration:
  - BOT_TOKEN: Telegram bot token (one bot for all tenants)
  - SAAS_ADMIN_ID: Telegram ID of the SaaS owner (you)
  - SAAS_ADMIN_LOGIN / SAAS_ADMIN_PASSWORD: Your personal login to manage SaaS
  - SESSION_TTL_HOURS: Session lifetime for tenant users
"""
import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN: str = os.getenv("BOT_TOKEN", "")
SAAS_ADMIN_ID: int = int(os.getenv("SAAS_ADMIN_ID", os.getenv("ADMIN_ID", "0")))

# SaaS owner credentials (for /start login without tenant)
SAAS_ADMIN_LOGIN: str = os.getenv("SAAS_ADMIN_LOGIN", "admin")
SAAS_ADMIN_PASSWORD: str = os.getenv("SAAS_ADMIN_PASSWORD", "admin123")

SESSION_TTL_HOURS: int = int(os.getenv("SESSION_TTL_HOURS", "168"))
DB_PATH: str = os.getenv("DB_PATH", "carwash.db")

# OCR / Tesseract
TESSERACT_CMD: str | None = os.getenv("TESSERACT_CMD") or None

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN is not set in .env")
if not SAAS_ADMIN_ID:
    raise ValueError("SAAS_ADMIN_ID is not set in .env")