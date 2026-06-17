"""scheduler/backups.py — Auto-backup scheduler for all databases.

Runs nightly at 3:00 AM and copies:
  - master.db
  - carwash.db
  - tenants/*.db
  
to backups/ folder, keeping last 14 days.
"""

import os
import shutil
from datetime import datetime, timedelta

from utils.logger import logger


BACKUP_DIR = "backups"
TENANTS_DIR = "tenants"
SOURCE_DBS = ["master.db", "carwash.db"]
RETENTION_DAYS = 14


def _ensure_backup_dir():
    """Create backup directory if it doesn't exist."""
    os.makedirs(BACKUP_DIR, exist_ok=True)


def _backup_filename(db_name: str) -> str:
    """Generate backup filename with date."""
    date_str = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"{db_name}_{date_str}.bak"


def _clean_old_backups():
    """Remove backup folders older than RETENTION_DAYS."""
    cutoff = datetime.now() - timedelta(days=RETENTION_DAYS)
    try:
        for item in os.listdir(BACKUP_DIR):
            item_path = os.path.join(BACKUP_DIR, item)
            if os.path.isdir(item_path):
                # Try to parse date from folder name
                try:
                    parts = item.split("_")
                    if len(parts) >= 2:
                        date_str = parts[1].split(".")[0]  # e.g. 20260317_030001
                        folder_date = datetime.strptime(date_str, "%Y%m%d")
                        if folder_date < cutoff:
                            shutil.rmtree(item_path)
                            logger.info(f"Removed old backup: {item_path}")
                except (ValueError, IndexError):
                    continue
    except Exception as e:
        logger.error(f"Error cleaning old backups: {e}")


def _backup_single_db(src_path: str, dest_dir: str) -> bool:
    """Copy a single database file to backup directory."""
    if not os.path.exists(src_path):
        logger.warning(f"Source DB not found: {src_path}")
        return False

    try:
        fname = _backup_filename(os.path.basename(src_path))
        dest_path = os.path.join(dest_dir, fname)
        shutil.copy2(src_path, dest_path)
        logger.info(f"Backed up: {src_path} -> {dest_path}")
        return True
    except Exception as e:
        logger.error(f"Failed to backup {src_path}: {e}")
        return False


async def run_backup():
    """Run the full backup process (called by scheduler)."""
    logger.info("Starting nightly database backup...")
    _ensure_backup_dir()

    # Create dated folder for this backup
    date_str = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_folder = os.path.join(BACKUP_DIR, f"backup_{date_str}")
    os.makedirs(backup_folder, exist_ok=True)

    # 1. Main databases (master.db, carwash.db)
    for db_name in SOURCE_DBS:
        _backup_single_db(db_name, backup_folder)

    # 2. Tenant databases
    if os.path.exists(TENANTS_DIR):
        for fname in os.listdir(TENANTS_DIR):
            if fname.endswith(".db"):
                src_path = os.path.join(TENANTS_DIR, fname)
                _backup_single_db(src_path, backup_folder)

    logger.info(f"Backup completed to: {backup_folder}")

    # 3. Clean old backups
    _clean_old_backups()