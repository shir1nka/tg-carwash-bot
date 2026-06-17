"""
utils/helpers.py — misc utility functions
"""
from datetime import datetime, timedelta
from typing import Optional


def format_duration(started_at: Optional[str], completed_at: Optional[str]) -> str:
    """Return human-readable duration between two ISO timestamps."""
    if not started_at or not completed_at:
        return "—"
    try:
        fmt = "%Y-%m-%d %H:%M:%S"
        start = datetime.strptime(started_at, fmt)
        end = datetime.strptime(completed_at, fmt)
        delta = end - start
        minutes = int(delta.total_seconds() // 60)
        hours = minutes // 60
        mins = minutes % 60
        if hours:
            return f"{hours}ч {mins}мин"
        return f"{mins}мин"
    except Exception:
        return "—"


def now_str() -> str:
    """Return current datetime as ISO string (without microseconds)."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def today_str() -> str:
    """Return current date as ISO string."""
    return datetime.now().strftime("%Y-%m-%d")


def session_expiry(hours: int) -> str:
    """Return expiry datetime string."""
    return (datetime.now() + timedelta(hours=hours)).strftime("%Y-%m-%d %H:%M:%S")


def is_expired(expires_at: str) -> bool:
    """Check whether a session has expired."""
    try:
        # Try ISO format first
        expiry = datetime.strptime(expires_at, "%Y-%m-%d %H:%M:%S")
        return datetime.now() > expiry
    except ValueError:
        try:
            # Fallback to old DD.MM.YYYY format for backward compatibility
            expiry = datetime.strptime(expires_at, "%d.%m.%Y %H:%M:%S")
            return datetime.now() > expiry
        except Exception:
            return True


def make_slug(name: str) -> str:
    """Convert a name to a URL-friendly slug: 'Мой тип!' -> 'moj-tip'."""
    import re
    s = name.lower().strip()
    s = re.sub(r"[^a-zа-яё0-9\s]", "", s)
    s = re.sub(r"\s+", "-", s)
    s = s.strip("-")
    translit_map = {
        "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "yo",
        "ж": "zh", "з": "z", "и": "i", "й": "y", "к": "k", "л": "l", "м": "m",
        "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
        "ф": "f", "х": "kh", "ц": "ts", "ч": "ch", "ш": "sh", "щ": "shch",
        "ъ": "", "ы": "y", "ь": "", "э": "e", "ю": "yu", "я": "ya",
    }
    result = []
    for ch in s:
        result.append(translit_map.get(ch, ch))
    slug = "".join(result).strip("-")
    if not slug:
        slug = "type"
    return slug


def chunk_list(lst: list, size: int) -> list:
    """Split list into chunks of given size (for keyboard rows)."""
    return [lst[i : i + size] for i in range(0, len(lst), size)]

def parse_price(text: str) -> float:
    """Safely converts strings like '50 000', '120.5', '30,0' to float."""
    clean = text.replace(" ", "").replace(",", ".")
    return float(clean)

def format_price(amount: float) -> str:
    """Formats 50000.0 -> '50 000'"""
    if amount == int(amount):
        return f"{int(amount):,}".replace(",", " ")
    return f"{amount:,.2f}".replace(",", " ")

