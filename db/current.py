"""
db/current.py — Current tenant database context.

Middleware sets `current_db` before each handler execution.
This allows non-refactored handlers to use the correct tenant database.
"""
from typing import Optional
from db.database import Database

current_db: Optional[Database] = None


def set_current(db: Database) -> None:
    global current_db
    current_db = db


def get_current() -> Optional[Database]:
    return current_db