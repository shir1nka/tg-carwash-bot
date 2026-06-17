"""
constants/enums.py — all system-wide constants and enumerations
"""


# ── Order statuses ──────────────────────────────────────────────────────────
class OrderStatus:
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"

    ALL = [PENDING, IN_PROGRESS, COMPLETED]

    LABELS = {
        PENDING: "⏳ Ожидает",
        IN_PROGRESS: "🔧 В работе",
        COMPLETED: "✅ Выполнен",
    }

    # Valid transitions
    TRANSITIONS = {
        PENDING: [IN_PROGRESS],
        IN_PROGRESS: [COMPLETED],
        COMPLETED: [],
    }


# ── Vehicle types ───────────────────────────────────────────────────────────
class VehicleType:
    SEDAN = "sedan"
    SUV = "suv"
    MINIVAN = "minivan"

    ALL = [SEDAN, SUV, MINIVAN]

    LABELS = {
        SEDAN: "🚗 Седан",
        SUV: "🚙 Внедорожник",
        MINIVAN: "🚐 Минивэн",
    }


# ── Roles ────────────────────────────────────────────────────────────────────
class Role:
    HEAD = "head"           # Глава автомойки - полный доступ
    MANAGER = "manager"     # Менеджер - создает и завершает заказы
