"""
db/models.py — all CREATE TABLE statements.

Design principles:
  • All timestamps stored as TEXT in ISO format "YYYY-MM-DD HH:MM:SS"
  • Soft-delete via is_active flag (no physical deletes)
  • Indexes on hot query columns
  • price_at_time stored in order_services so historical prices are preserved
"""

TABLES = [
    # ── Sessions (head + manager auth) ─────────────────────────────────────
    """
    CREATE TABLE IF NOT EXISTS sessions (
        telegram_id   INTEGER PRIMARY KEY,
        role          TEXT    NOT NULL,          -- 'head' | 'manager'
        language      TEXT    NOT NULL DEFAULT 'ru',
        display_name  TEXT,
        expires_at    TEXT    NOT NULL,
        last_activity TEXT    NOT NULL
    )
    """,

    # ── Managers (dynamic manager accounts managed by HEAD) ─────────────────
    """
    CREATE TABLE IF NOT EXISTS managers (
        id            INTEGER PRIMARY KEY AUTOINCREMENT,
        username      TEXT    NOT NULL UNIQUE,
        password_hash TEXT    NOT NULL,
        created_at    TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
    )
    """,

    # ── Employees ─────────────────────────────────────────────────────────────
    """
    CREATE TABLE IF NOT EXISTS employees (
        id              INTEGER PRIMARY KEY AUTOINCREMENT,
        telegram_id     INTEGER NOT NULL UNIQUE,
        name            TEXT    NOT NULL,
        is_active       INTEGER NOT NULL DEFAULT 1,
        total_orders    INTEGER NOT NULL DEFAULT 0,
        total_revenue   REAL    NOT NULL DEFAULT 0.0,
        avg_duration_min REAL   NOT NULL DEFAULT 0.0,
        created_at      TEXT    NOT NULL
    )
    """,

    # ── Car types (user-managed vehicle types) ───────────────────────────────
    """
    CREATE TABLE IF NOT EXISTS car_types (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        slug        TEXT    NOT NULL UNIQUE,
        name_ru     TEXT    NOT NULL,
        name_uz     TEXT    NOT NULL,
        icon        TEXT    NOT NULL DEFAULT '🚗',
        is_builtin  INTEGER NOT NULL DEFAULT 0,
        sort_order  INTEGER NOT NULL DEFAULT 0,
        is_active   INTEGER NOT NULL DEFAULT 1
    )
    """,

    # ── Services & pricing ───────────────────────────────────────────────────
    """
    CREATE TABLE IF NOT EXISTS services (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        name        TEXT    NOT NULL,
        is_active   INTEGER NOT NULL DEFAULT 1
    )
    """,

    # Price can vary per vehicle type
    """
    CREATE TABLE IF NOT EXISTS service_prices (
        id           INTEGER PRIMARY KEY AUTOINCREMENT,
        service_id   INTEGER NOT NULL REFERENCES services(id),
        vehicle_type TEXT    NOT NULL,   -- 'sedan' | 'suv' | 'minivan'
        price        REAL    NOT NULL,
        UNIQUE(service_id, vehicle_type)
    )
    """,

    # ── Shifts (cash register) ───────────────────────────────────────────────
    """
    CREATE TABLE IF NOT EXISTS shifts (
        id              INTEGER PRIMARY KEY AUTOINCREMENT,
        opened_at       TEXT    NOT NULL,
        closed_at       TEXT,
        total_cash      REAL    NOT NULL DEFAULT 0.0,
        total_card      REAL    NOT NULL DEFAULT 0.0,
        total_transfer  REAL    NOT NULL DEFAULT 0.0,
        is_open         INTEGER NOT NULL DEFAULT 1
    )
    """,

    # ── Orders ───────────────────────────────────────────────────────────────
    """
    CREATE TABLE IF NOT EXISTS orders (
        id              INTEGER PRIMARY KEY AUTOINCREMENT,
        shift_id        INTEGER REFERENCES shifts(id),
        employee_id     INTEGER NOT NULL REFERENCES employees(id),
        client_name     TEXT,
        car_number      TEXT,
        vehicle_type    TEXT    NOT NULL DEFAULT 'sedan',
        status          TEXT    NOT NULL DEFAULT 'pending',
        payment_type    TEXT    NOT NULL DEFAULT 'cash',
        total_price     REAL    NOT NULL DEFAULT 0.0,
        created_at      TEXT    NOT NULL,
        started_at      TEXT,
        completed_at    TEXT,
        photo_file_id   TEXT                        -- Photo of completed car
    )
    """,

    # ── Order ↔ Services (junction) ──────────────────────────────────────────
    """
    CREATE TABLE IF NOT EXISTS order_services (
        id             INTEGER PRIMARY KEY AUTOINCREMENT,
        order_id       INTEGER NOT NULL REFERENCES orders(id),
        service_id     INTEGER NOT NULL REFERENCES services(id),
        price_at_time  REAL    NOT NULL
    )
    """,

    # ── Customer visit history ───────────────────────────────────────────────
    """
    CREATE TABLE IF NOT EXISTS customers (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        name        TEXT,
        car_number  TEXT UNIQUE,
        visit_count INTEGER NOT NULL DEFAULT 0,
        last_visit  TEXT
    )
    """,

    # ── Peak-hour analytics ──────────────────────────────────────────────────
    """
    CREATE TABLE IF NOT EXISTS peak_hours (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        date        TEXT NOT NULL,
        hour        INTEGER NOT NULL,
        order_count INTEGER NOT NULL DEFAULT 0,
        UNIQUE(date, hour)
    )
    """,

    # ── Attendance (посещаемость сотрудников) ─────────────────────────────────
    """
    CREATE TABLE IF NOT EXISTS attendance (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        employee_id INTEGER NOT NULL REFERENCES employees(id),
        date        TEXT    NOT NULL,           -- YYYY-MM-DD
        check_in    TEXT,                       -- HH:MM:SS (null if absent)
        check_out   TEXT,                       -- HH:MM:SS (null if not checked out)
        status      TEXT    NOT NULL DEFAULT 'present',  -- present | absent | late | early_leave
        notes       TEXT,                       -- примечания
        UNIQUE(employee_id, date)
    )
    """,

    # ── Shift attendance (who worked during a concrete shift) ───────────────
    """
    CREATE TABLE IF NOT EXISTS shift_attendance (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        shift_id    INTEGER NOT NULL REFERENCES shifts(id),
        employee_id INTEGER NOT NULL REFERENCES employees(id),
        status      TEXT    NOT NULL DEFAULT 'unknown', -- present | absent
        check_in    TEXT,
        check_out   TEXT,
        updated_at  TEXT    NOT NULL DEFAULT (datetime('now', 'localtime')),
        updated_by  TEXT,
        UNIQUE(shift_id, employee_id)
    )
    """,

    # ── Expenses (расходы автомойки) ────────────────────────────────────────
    """
    CREATE TABLE IF NOT EXISTS expenses (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        tenant_slug TEXT,
        amount      REAL    NOT NULL,
        description TEXT    NOT NULL,
        created_by  TEXT,
        created_at  TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
    )
    """,

    # ── Report Archive ───────────────────────────────────────────────────────
    """
    CREATE TABLE IF NOT EXISTS report_archives (
        id              INTEGER PRIMARY KEY AUTOINCREMENT,
        report_type     TEXT    NOT NULL,     -- 'weekly' | 'monthly'
        period_start    TEXT    NOT NULL,     -- YYYY-MM-DD
        period_end      TEXT    NOT NULL,     -- YYYY-MM-DD
        filename        TEXT    NOT NULL,
        file_path       TEXT    NOT NULL,
        generated_at    TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
    )
    """,

    # ── Indexes ──────────────────────────────────────────────────────────────
    "CREATE INDEX IF NOT EXISTS idx_orders_created_at   ON orders(created_at)",
    "CREATE INDEX IF NOT EXISTS idx_orders_status        ON orders(status)",
    "CREATE INDEX IF NOT EXISTS idx_orders_employee      ON orders(employee_id)",
    "CREATE INDEX IF NOT EXISTS idx_employees_telegram   ON employees(telegram_id)",
    "CREATE INDEX IF NOT EXISTS idx_sessions_telegram    ON sessions(telegram_id)",
    "CREATE INDEX IF NOT EXISTS idx_managers_username    ON managers(username)",
    "CREATE INDEX IF NOT EXISTS idx_attendance_date      ON attendance(date)",
    "CREATE INDEX IF NOT EXISTS idx_attendance_employee  ON attendance(employee_id)",
    "CREATE INDEX IF NOT EXISTS idx_shift_attendance_shift ON shift_attendance(shift_id)",
    "CREATE INDEX IF NOT EXISTS idx_expenses_created_at  ON expenses(created_at)",
]
