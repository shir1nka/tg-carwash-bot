"""handlers/admin/attendance.py - shift-based worker attendance."""
from aiogram import Router, F
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from constants.enums import Role
from db.database import Database
from keyboards.reply_kb import (
    attendance_action_menu,
    attendance_employee_menu,
    head_reply_menu,
    manager_reply_menu,
)
from repositories.employee_repo import employee_repo
from services.shift_service import get_current_shift
from states.admin_states import AttendanceState
from utils.helpers import now_str
from utils.i18n import t

router = Router()


def _check_access(role: str | None) -> bool:
    return role in (Role.HEAD, Role.MANAGER)


def _get_menu(lang: str, role: str | None):
    if role == Role.MANAGER:
        return manager_reply_menu(lang)
    return head_reply_menu(lang)


def _action_buttons() -> dict[str, str]:
    return {
        t("ru", "att_action_in"): "in",
        t("uz", "att_action_in"): "in",
        t("ru", "att_action_out"): "out",
        t("uz", "att_action_out"): "out",
        t("ru", "att_action_absent"): "absent",
        t("uz", "att_action_absent"): "absent",
    }

def _mass_action_buttons() -> dict[str, str]:
    return {
        t("ru", "att_mark_all_in"): "in",
        t("uz", "att_mark_all_in"): "in",
        t("ru", "att_mark_all_out"): "out",
        t("uz", "att_mark_all_out"): "out",
        t("ru", "att_mark_all_absent"): "absent",
        t("uz", "att_mark_all_absent"): "absent",
    }


def _ready_buttons() -> set[str]:
    return {t("ru", "btn_ready"), t("uz", "btn_ready")}


def _main_buttons() -> set[str]:
    return {t("ru", "btn_main_menu"), t("uz", "btn_main_menu")}


def _back_buttons() -> set[str]:
    return {t("ru", "btn_back"), t("uz", "btn_back")}


async def _ensure_table(tenant_db: Database) -> None:
    await tenant_db.execute(
        """
        CREATE TABLE IF NOT EXISTS shift_attendance (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            shift_id    INTEGER NOT NULL REFERENCES shifts(id),
            employee_id INTEGER NOT NULL REFERENCES employees(id),
            status      TEXT    NOT NULL DEFAULT 'unknown',
            check_in    TEXT,
            check_out   TEXT,
            updated_at  TEXT    NOT NULL DEFAULT (datetime('now', 'localtime')),
            updated_by  TEXT,
            UNIQUE(shift_id, employee_id)
        )
        """
    )
    await tenant_db.execute("CREATE INDEX IF NOT EXISTS idx_shift_attendance_shift ON shift_attendance(shift_id)")


async def _records_for_shift(tenant_db: Database, shift_id: int) -> dict[int, dict]:
    rows = await tenant_db.fetchall(
        "SELECT * FROM shift_attendance WHERE shift_id = ?",
        (shift_id,),
    )
    return {int(row["employee_id"]): dict(row) for row in rows}


async def _ensure_shift_employee_rows(tenant_db: Database, shift_id: int, employees: list) -> None:
    now = now_str()
    for emp in employees:
        await tenant_db.execute(
            """
            INSERT OR IGNORE INTO shift_attendance (shift_id, employee_id, status, updated_at)
            VALUES (?, ?, 'unknown', ?)
            """,
            (shift_id, emp.id, now),
        )


def _status_label(row: dict | None, lang: str) -> str:
    if not row:
        return t(lang, "att_status_unknown")
    if row.get("status") == "absent":
        return t(lang, "att_status_absent")
    if row.get("check_out"):
        return t(lang, "att_status_left", time=str(row["check_out"])[11:16])
    if row.get("check_in"):
        return t(lang, "att_status_present", time=str(row["check_in"])[11:16])
    return t(lang, "att_status_unknown")


def _build_summary(lang: str, shift, employees: list, records: dict[int, dict]) -> str:
    present = 0
    absent = 0
    left = 0
    unknown = 0
    lines = []
    for emp in employees:
        row = records.get(emp.id)
        if not row:
            unknown += 1
        elif row.get("status") == "absent":
            absent += 1
        elif row.get("check_out"):
            left += 1
        elif row.get("check_in"):
            present += 1
        else:
            unknown += 1
        lines.append(f"• {emp.name}: {_status_label(row, lang)}")

    return (
        t(lang, "attendance_shift_title", shift_id=shift.id)
        + "\n"
        + t(lang, "attendance_shift_stats", present=present, absent=absent, left=left, unknown=unknown)
        + "\n\n"
        + "\n".join(lines)
    )


async def _show_attendance(message: Message, lang: str, role: str | None, tenant_db: Database, state: FSMContext):
    shift = await get_current_shift(tenant_db)
    if not shift:
        await message.answer(t(lang, "attendance_shift_required"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return
    await _ensure_table(tenant_db)
    employees = await employee_repo.get_all_active()
    await _ensure_shift_employee_rows(tenant_db, shift.id, employees)
    records = await _records_for_shift(tenant_db, shift.id)
    await state.update_data(att_shift_id=shift.id)
    await message.answer(
        _build_summary(lang, shift, employees, records),
        reply_markup=attendance_action_menu(lang),
        parse_mode="HTML",
    )


@router.message(StateFilter(None), F.text.in_(["📊 Посещаемость", "📊 Davomat"]))
async def attendance_menu_entry(
    message: Message,
    state: FSMContext,
    lang: str = "ru",
    role: str | None = None,
    tenant_db: Database | None = None,
):
    if not _check_access(role):
        await message.answer(t(lang, "access_denied"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return
    if not tenant_db:
        await message.answer(t(lang, "error_system"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return
    await state.clear()
    await _show_attendance(message, lang, role, tenant_db, state)


QUICK_CHECKIN_TRIGGERS = [t("ru", "menu_quick_checkin"), t("uz", "menu_quick_checkin")]


@router.message(StateFilter(None), F.text.in_(QUICK_CHECKIN_TRIGGERS))
async def quick_checkin_entry(
    message: Message,
    state: FSMContext,
    lang: str = "ru",
    role: str | None = None,
    tenant_db: Database | None = None,
):
    """Quick check-in — skip attendance summary, go directly to employee list."""
    if role != Role.MANAGER:
        await message.answer(t(lang, "access_denied"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return
    if not tenant_db:
        await message.answer(t(lang, "error_system"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return
    shift = await get_current_shift(tenant_db)
    if not shift:
        await message.answer(t(lang, "attendance_shift_required"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return

    await _ensure_table(tenant_db)
    employees = await employee_repo.get_all_active()
    await _ensure_shift_employee_rows(tenant_db, shift.id, employees)
    records = await _records_for_shift(tenant_db, shift.id)

    await state.update_data(att_action="in", att_shift_id=shift.id)
    await state.set_state(AttendanceState.waiting_employee)
    await message.answer(
        t(lang, "attendance_select_in"),
        reply_markup=attendance_employee_menu(lang, employees, records, show_mass=True),
        parse_mode="HTML",
    )


@router.message(StateFilter(None), F.text.in_(list(_action_buttons().keys())))
async def attendance_select_action(
    message: Message,
    state: FSMContext,
    lang: str = "ru",
    role: str | None = None,
    tenant_db: Database | None = None,
):
    if not tenant_db:
        await message.answer(t(lang, "error_system"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return
    shift = await get_current_shift(tenant_db)
    if not shift:
        await message.answer(t(lang, "attendance_shift_required"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return

    action = _action_buttons()[(message.text or "").strip()]
    employees = await employee_repo.get_all_active()
    records = await _records_for_shift(tenant_db, shift.id)
    await state.update_data(att_action=action, att_shift_id=shift.id)
    await state.set_state(AttendanceState.waiting_employee)
    await message.answer(
        t(lang, f"attendance_select_{action}"),
        reply_markup=attendance_employee_menu(lang, employees, records, show_mass=True),
        parse_mode="HTML",
    )


async def _apply_mark(tenant_db: Database, shift_id: int, employee_id: int,
                       action: str, now: str, updated_by: str) -> None:
    if action == "in":
        await tenant_db.execute(
            """
            INSERT INTO shift_attendance (shift_id, employee_id, status, check_in, check_out, updated_at, updated_by)
            VALUES (?, ?, 'present', ?, NULL, ?, ?)
            ON CONFLICT(shift_id, employee_id) DO UPDATE SET
                status = 'present', check_in = excluded.check_in,
                check_out = NULL, updated_at = excluded.updated_at, updated_by = excluded.updated_by
            """,
            (shift_id, employee_id, now, now, updated_by),
        )
    elif action == "out":
        await tenant_db.execute(
            """
            INSERT INTO shift_attendance (shift_id, employee_id, status, check_in, check_out, updated_at, updated_by)
            VALUES (?, ?, 'present', NULL, ?, ?, ?)
            ON CONFLICT(shift_id, employee_id) DO UPDATE SET
                status = 'present',
                check_in = COALESCE(shift_attendance.check_in, excluded.updated_at),
                check_out = excluded.check_out,
                updated_at = excluded.updated_at, updated_by = excluded.updated_by
            """,
            (shift_id, employee_id, now, now, updated_by),
        )
    else:
        await tenant_db.execute(
            """
            INSERT INTO shift_attendance (shift_id, employee_id, status, check_in, check_out, updated_at, updated_by)
            VALUES (?, ?, 'absent', NULL, NULL, ?, ?)
            ON CONFLICT(shift_id, employee_id) DO UPDATE SET
                status = 'absent', check_in = NULL, check_out = NULL,
                updated_at = excluded.updated_at, updated_by = excluded.updated_by
            """,
            (shift_id, employee_id, now, updated_by),
        )


@router.message(AttendanceState.waiting_employee, F.text.in_(list(_mass_action_buttons().keys())))
async def attendance_mark_all(
    message: Message,
    state: FSMContext,
    lang: str = "ru",
    role: str | None = None,
    tenant_db: Database | None = None,
    user_display_name: str | None = None,
):
    """Mark all eligible employees at once."""
    if not tenant_db:
        await state.clear()
        await message.answer(t(lang, "error_system"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return
    shift = await get_current_shift(tenant_db)
    if not shift:
        await state.clear()
        await message.answer(t(lang, "attendance_shift_required"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return

    mass_action = _mass_action_buttons()[(message.text or "").strip()]
    now = now_str()
    updated_by = user_display_name or t(lang, "role_manager")

    employees = await employee_repo.get_all_active()
    records = await _records_for_shift(tenant_db, shift.id)
    count = 0

    for emp in employees:
        rec = records.get(emp.id, {})
        if mass_action == "in":
            # Only mark employees who are not already checked in/absent
            if not rec.get("check_in") and rec.get("status") != "absent":
                await _apply_mark(tenant_db, shift.id, emp.id, "in", now, updated_by)
                count += 1
        elif mass_action == "out":
            # Only mark employees who are checked in but not checked out
            if rec.get("check_in") and not rec.get("check_out"):
                await _apply_mark(tenant_db, shift.id, emp.id, "out", now, updated_by)
                count += 1
        elif mass_action == "absent":
            # Only mark employees with unknown status and no check-in
            if not rec.get("check_in") and rec.get("status") != "absent":
                await _apply_mark(tenant_db, shift.id, emp.id, "absent", now, updated_by)
                count += 1

    if count > 0:
        await state.update_data(att_undo=None)  # Clear undo after mass action
        await state.set_state(AttendanceState.waiting_employee)
        records = await _records_for_shift(tenant_db, shift.id)
        key = f"att_mass_{mass_action}_done"
        await message.answer(
            t(lang, key) + f" ({count})",
            reply_markup=attendance_employee_menu(lang, employees, records, show_mass=True),
            parse_mode="HTML",
        )
    else:
        await message.answer(
            t(lang, "no_eligible_action"),
            reply_markup=attendance_employee_menu(lang, employees, records, show_mass=True),
        )


@router.message(AttendanceState.waiting_employee, F.text.in_(list(_ready_buttons())))
async def attendance_ready(
    message: Message,
    state: FSMContext,
    lang: str = "ru",
    role: str | None = None,
    tenant_db: Database | None = None,
):
    """Finish marking and return to main menu."""
    await state.clear()
    await message.answer(t(lang, "manager_action_cancelled"), reply_markup=_get_menu(lang, role))


@router.message(AttendanceState.waiting_employee)
async def attendance_mark_employee(
    message: Message,
    state: FSMContext,
    lang: str = "ru",
    role: str | None = None,
    tenant_db: Database | None = None,
    user_display_name: str | None = None,
):
    text = (message.text or "").strip()
    if text in _main_buttons():
        await state.clear()
        await message.answer(t(lang, "manager_action_cancelled"), reply_markup=_get_menu(lang, role))
        return
    if text in _back_buttons():
        await state.set_state(None)
        await _show_attendance(message, lang, role, tenant_db, state)
        return
    if not tenant_db:
        await state.clear()
        await message.answer(t(lang, "error_system"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return

    data = await state.get_data()
    action = data.get("att_action")
    shift_id = data.get("att_shift_id")
    shift = await get_current_shift(tenant_db)
    if not shift or shift.id != shift_id:
        await state.clear()
        await message.answer(t(lang, "attendance_shift_required"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return

    employees = await employee_repo.get_all_active()
    employee = None
    for emp in employees:
        clean = text[2:].strip() if len(text) > 2 and text[1] == " " else text
        if clean == emp.name:
            employee = emp
            break
    if not employee:
        records = await _records_for_shift(tenant_db, shift.id)
        await message.answer(
            t(lang, "employee_not_found"),
            reply_markup=attendance_employee_menu(lang, employees, records, show_mass=True),
        )
        return

    previous = await tenant_db.fetchone(
        "SELECT * FROM shift_attendance WHERE shift_id = ? AND employee_id = ?",
        (shift.id, employee.id),
    )
    await state.update_data(att_undo=dict(previous) if previous else {"shift_id": shift.id, "employee_id": employee.id})

    now = now_str()
    updated_by = user_display_name or (t(lang, "role_head") if role == Role.HEAD else t(lang, "role_manager"))
    await _apply_mark(tenant_db, shift.id, employee.id, action, now, updated_by)

    # Stay on employee list for speedy batch marking
    records = await _records_for_shift(tenant_db, shift.id)
    await state.set_state(AttendanceState.waiting_employee)
    await message.answer(
        f"✅ {employee.name} — {t(lang, f'att_action_{action}')}\n\n{t(lang, 'attendance_prompt_more')}",
        reply_markup=attendance_employee_menu(lang, employees, records, show_mass=True),
        parse_mode="HTML",
    )


@router.message(StateFilter(None), F.text.in_([t("ru", "btn_undo_attendance"), t("uz", "btn_undo_attendance")]))
async def undo_attendance(
    message: Message,
    state: FSMContext,
    lang: str = "ru",
    role: str | None = None,
    tenant_db: Database | None = None,
):
    data = await state.get_data()
    undo = data.get("att_undo")
    if not undo or not tenant_db:
        await message.answer(t(lang, "attendance_undo_empty"), reply_markup=attendance_action_menu(lang))
        return
    if "id" not in undo:
        await tenant_db.execute(
            "DELETE FROM shift_attendance WHERE shift_id = ? AND employee_id = ?",
            (undo["shift_id"], undo["employee_id"]),
        )
    else:
        await tenant_db.execute(
            """
            INSERT INTO shift_attendance (id, shift_id, employee_id, status, check_in, check_out, updated_at, updated_by)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(shift_id, employee_id) DO UPDATE SET
                status = excluded.status,
                check_in = excluded.check_in,
                check_out = excluded.check_out,
                updated_at = excluded.updated_at,
                updated_by = excluded.updated_by
            """,
            (
                undo["id"],
                undo["shift_id"],
                undo["employee_id"],
                undo["status"],
                undo["check_in"],
                undo["check_out"],
                undo["updated_at"],
                undo["updated_by"],
            ),
        )
    await state.update_data(att_undo=None)
    await message.answer(t(lang, "attendance_undo_done"), reply_markup=attendance_action_menu(lang))


# ── Edit attendance record ──────────────────────────────────────────

@router.message(StateFilter(None), F.text.in_([t("ru", "att_action_edit"), t("uz", "att_action_edit")]))
async def attendance_edit_entry(
    message: Message,
    state: FSMContext,
    lang: str = "ru",
    role: str | None = None,
    tenant_db: Database | None = None,
):
    if not tenant_db:
        await message.answer(t(lang, "error_system"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return
    shift = await get_current_shift(tenant_db)
    if not shift:
        await message.answer(t(lang, "attendance_shift_required"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return
    await _ensure_table(tenant_db)
    employees = await employee_repo.get_all_active()
    records = await _records_for_shift(tenant_db, shift.id)
    await state.update_data(att_shift_id=shift.id)
    await state.set_state(AttendanceState.waiting_edit_employee)
    await message.answer(
        t(lang, "attendance_edit_employee"),
        reply_markup=attendance_employee_menu(lang, employees, records),
        parse_mode="HTML",
    )


@router.message(AttendanceState.waiting_edit_employee)
async def attendance_edit_select(
    message: Message,
    state: FSMContext,
    lang: str = "ru",
    role: str | None = None,
    tenant_db: Database | None = None,
):
    text = (message.text or "").strip()
    if text in _main_buttons():
        await state.clear()
        await message.answer(t(lang, "manager_action_cancelled"), reply_markup=_get_menu(lang, role))
        return
    if text in _back_buttons():
        await state.set_state(None)
        await _show_attendance(message, lang, role, tenant_db, state)
        return
    if not tenant_db:
        await state.clear()
        await message.answer(t(lang, "error_system"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return

    shift = await get_current_shift(tenant_db)
    if not shift:
        await state.clear()
        await message.answer(t(lang, "attendance_shift_required"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return

    employees = await employee_repo.get_all_active()
    employee = None
    for emp in employees:
        clean = text[2:].strip() if len(text) > 2 and text[1] == " " else text
        if clean == emp.name:
            employee = emp
            break
    if not employee:
        records = await _records_for_shift(tenant_db, shift.id)
        await message.answer(
            t(lang, "employee_not_found"),
            reply_markup=attendance_employee_menu(lang, employees, records),
        )
        return

    record = await tenant_db.fetchone(
        "SELECT * FROM shift_attendance WHERE shift_id = ? AND employee_id = ?",
        (shift.id, employee.id),
    )
    status_text = _status_label(dict(record) if record else None, lang)
    await state.update_data(
        att_edit_employee_id=employee.id,
        att_undo=dict(record) if record else {"shift_id": shift.id, "employee_id": employee.id},
    )
    await state.set_state(AttendanceState.waiting_edit_status)
    await message.answer(
        t(lang, "attendance_edit_current", name=employee.name, status=status_text),
        reply_markup=attendance_action_menu(lang),
        parse_mode="HTML",
    )


@router.message(AttendanceState.waiting_edit_status)
async def attendance_edit_apply(
    message: Message,
    state: FSMContext,
    lang: str = "ru",
    role: str | None = None,
    tenant_db: Database | None = None,
    user_display_name: str | None = None,
):
    text = (message.text or "").strip()
    if text in _main_buttons():
        await state.clear()
        await message.answer(t(lang, "manager_action_cancelled"), reply_markup=_get_menu(lang, role))
        return
    if text in _back_buttons():
        shift = await get_current_shift(tenant_db) if tenant_db else None
        if shift:
            employees = await employee_repo.get_all_active()
            records = await _records_for_shift(tenant_db, shift.id)
            await state.set_state(AttendanceState.waiting_edit_employee)
            await message.answer(
                t(lang, "attendance_edit_employee"),
                reply_markup=attendance_employee_menu(lang, employees, records),
                parse_mode="HTML",
            )
            return
        await state.clear()
        await message.answer(t(lang, "attendance_shift_required"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return
    if not tenant_db:
        await state.clear()
        await message.answer(t(lang, "error_system"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return

    shift = await get_current_shift(tenant_db)
    if not shift:
        await state.clear()
        await message.answer(t(lang, "attendance_shift_required"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return

    action = _action_buttons().get(text)
    if not action:
        await message.answer(t(lang, "invalid_choice"), reply_markup=attendance_action_menu(lang))
        return

    data = await state.get_data()
    employee_id = data.get("att_edit_employee_id")
    if not employee_id:
        await state.clear()
        await message.answer(t(lang, "error_system"), reply_markup=_get_menu(lang, role), parse_mode="HTML")
        return

    now = now_str()
    updated_by = user_display_name or (t(lang, "role_head") if role == Role.HEAD else t(lang, "role_manager"))
    if action == "in":
        await tenant_db.execute(
            """
            INSERT INTO shift_attendance (shift_id, employee_id, status, check_in, check_out, updated_at, updated_by)
            VALUES (?, ?, 'present', ?, NULL, ?, ?)
            ON CONFLICT(shift_id, employee_id) DO UPDATE SET
                status = 'present', check_in = excluded.check_in,
                check_out = NULL, updated_at = excluded.updated_at, updated_by = excluded.updated_by
            """,
            (shift.id, employee_id, now, now, updated_by),
        )
    elif action == "out":
        await tenant_db.execute(
            """
            INSERT INTO shift_attendance (shift_id, employee_id, status, check_in, check_out, updated_at, updated_by)
            VALUES (?, ?, 'present', NULL, ?, ?, ?)
            ON CONFLICT(shift_id, employee_id) DO UPDATE SET
                status = 'present',
                check_in = COALESCE(shift_attendance.check_in, excluded.updated_at),
                check_out = excluded.check_out,
                updated_at = excluded.updated_at, updated_by = excluded.updated_by
            """,
            (shift.id, employee_id, now, now, updated_by),
        )
    else:
        await tenant_db.execute(
            """
            INSERT INTO shift_attendance (shift_id, employee_id, status, check_in, check_out, updated_at, updated_by)
            VALUES (?, ?, 'absent', NULL, NULL, ?, ?)
            ON CONFLICT(shift_id, employee_id) DO UPDATE SET
                status = 'absent', check_in = NULL, check_out = NULL,
                updated_at = excluded.updated_at, updated_by = excluded.updated_by
            """,
            (shift.id, employee_id, now, updated_by),
        )

    employee = await employee_repo.get_by_id(employee_id)
    emp_name = employee.name if employee else f"#{employee_id}"
    action_label = t(lang, f"att_action_{action}")
    await state.set_state(None)
    await message.answer(
        t(lang, "attendance_edit_done", name=emp_name, status=action_label),
        reply_markup=attendance_action_menu(lang),
    )
    await _show_attendance(message, lang, role, tenant_db, state)
