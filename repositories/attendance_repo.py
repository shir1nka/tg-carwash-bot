"""
repositories/attendance_repo.py — DB operations for employee attendance
"""
from typing import Optional
from db.database import db
from utils.helpers import now_str, today_str


class AttendanceRecord:
    def __init__(self, id: int, employee_id: int, employee_name: str, date: str,
                 check_in: Optional[str], check_out: Optional[str], status: str, notes: Optional[str]):
        self.id = id
        self.employee_id = employee_id
        self.employee_name = employee_name
        self.date = date
        self.check_in = check_in
        self.check_out = check_out
        self.status = status
        self.notes = notes


class AttendanceRepository:

    async def check_in(self, employee_id: int, notes: Optional[str] = None) -> bool:
        """Mark employee as checked in for today"""
        today = today_str()
        now = now_str().split()[1]  # Get only HH:MM:SS part
        
        # Check if already checked in today
        existing = await db.fetchone(
            "SELECT id FROM attendance WHERE employee_id = ? AND date = ?",
            (employee_id, today)
        )
        
        if existing:
            # Update check_in time if already exists
            await db.execute(
                "UPDATE attendance SET check_in = ?, status = 'present', notes = ? WHERE id = ?",
                (now, notes, existing["id"])
            )
        else:
            # Insert new record
            await db.execute(
                """
                INSERT INTO attendance (employee_id, date, check_in, check_out, status, notes)
                VALUES (?, ?, ?, NULL, 'present', ?)
                """,
                (employee_id, today, now, notes)
            )
        return True

    async def check_out(self, employee_id: int, notes: Optional[str] = None) -> bool:
        """Mark employee as checked out for today"""
        today = today_str()
        now = now_str().split()[1]  # Get only HH:MM:SS part
        
        # Check if checked in today
        existing = await db.fetchone(
            "SELECT id, check_in FROM attendance WHERE employee_id = ? AND date = ?",
            (employee_id, today)
        )
        
        if not existing:
            return False  # Can't check out without checking in first
        
        # Update check_out time
        await db.execute(
            "UPDATE attendance SET check_out = ?, notes = COALESCE(?, notes) WHERE id = ?",
            (now, notes, existing["id"])
        )
        return True

    async def mark_absent(self, employee_id: int, date: str, notes: Optional[str] = None) -> None:
        """Mark employee as absent for specific date"""
        await db.execute(
            """
            INSERT OR REPLACE INTO attendance (employee_id, date, check_in, check_out, status, notes)
            VALUES (?, ?, NULL, NULL, 'absent', ?)
            """,
            (employee_id, date, notes)
        )

    async def get_by_employee_date(self, employee_id: int, date: str) -> Optional[AttendanceRecord]:
        """Get one attendance record for employee/date."""
        row = await db.fetchone(
            """
            SELECT a.id, a.employee_id, e.name as employee_name, a.date,
                   a.check_in, a.check_out, a.status, a.notes
            FROM attendance a
            JOIN employees e ON a.employee_id = e.id
            WHERE a.employee_id = ? AND a.date = ?
            """,
            (employee_id, date),
        )
        return AttendanceRecord(
            id=row["id"],
            employee_id=row["employee_id"],
            employee_name=row["employee_name"],
            date=row["date"],
            check_in=row["check_in"],
            check_out=row["check_out"],
            status=row["status"],
            notes=row["notes"],
        ) if row else None

    async def delete_for_employee_date(self, employee_id: int, date: str) -> None:
        """Delete one attendance record for employee/date."""
        await db.execute(
            "DELETE FROM attendance WHERE employee_id = ? AND date = ?",
            (employee_id, date),
        )

    async def restore_record(self, record: dict) -> None:
        """Restore a previously saved attendance record snapshot."""
        await db.execute(
            """
            INSERT INTO attendance (employee_id, date, check_in, check_out, status, notes)
            VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(employee_id, date) DO UPDATE SET
                check_in = excluded.check_in,
                check_out = excluded.check_out,
                status = excluded.status,
                notes = excluded.notes
            """,
            (
                record["employee_id"],
                record["date"],
                record["check_in"],
                record["check_out"],
                record["status"],
                record["notes"],
            ),
        )

    async def get_today_attendance(self) -> list[AttendanceRecord]:
        """Get all attendance records for today with employee names"""
        today = today_str()
        rows = await db.fetchall(
            """
            SELECT a.id, a.employee_id, e.name as employee_name, a.date,
                   a.check_in, a.check_out, a.status, a.notes
            FROM attendance a
            JOIN employees e ON a.employee_id = e.id
            WHERE a.date = ?
            ORDER BY a.check_in DESC
            """,
            (today,)
        )
        return [AttendanceRecord(
            id=r["id"],
            employee_id=r["employee_id"],
            employee_name=r["employee_name"],
            date=r["date"],
            check_in=r["check_in"],
            check_out=r["check_out"],
            status=r["status"],
            notes=r["notes"]
        ) for r in rows]

    async def get_employee_attendance(self, employee_id: int, start_date: str, end_date: str) -> list[AttendanceRecord]:
        """Get attendance for specific employee in date range"""
        rows = await db.fetchall(
            """
            SELECT a.id, a.employee_id, e.name as employee_name, a.date,
                   a.check_in, a.check_out, a.status, a.notes
            FROM attendance a
            JOIN employees e ON a.employee_id = e.id
            WHERE a.employee_id = ? AND a.date BETWEEN ? AND ?
            ORDER BY a.date DESC
            """,
            (employee_id, start_date, end_date)
        )
        return [AttendanceRecord(
            id=r["id"],
            employee_id=r["employee_id"],
            employee_name=r["employee_name"],
            date=r["date"],
            check_in=r["check_in"],
            check_out=r["check_out"],
            status=r["status"],
            notes=r["notes"]
        ) for r in rows]

    async def get_period_attendance(self, start_date: str, end_date: str) -> list[AttendanceRecord]:
        """Get all attendance records for date range"""
        rows = await db.fetchall(
            """
            SELECT a.id, a.employee_id, e.name as employee_name, a.date,
                   a.check_in, a.check_out, a.status, a.notes
            FROM attendance a
            JOIN employees e ON a.employee_id = e.id
            WHERE a.date BETWEEN ? AND ?
            ORDER BY a.date DESC, a.check_in DESC
            """,
            (start_date, end_date)
        )
        return [AttendanceRecord(
            id=r["id"],
            employee_id=r["employee_id"],
            employee_name=r["employee_name"],
            date=r["date"],
            check_in=r["check_in"],
            check_out=r["check_out"],
            status=r["status"],
            notes=r["notes"]
        ) for r in rows]

    async def is_checked_in(self, employee_id: int) -> bool:
        """Check if employee is checked in today (not checked out yet)"""
        today = today_str()
        row = await db.fetchone(
            """
            SELECT id FROM attendance 
            WHERE employee_id = ? AND date = ? AND check_in IS NOT NULL AND check_out IS NULL
            """,
            (employee_id, today)
        )
        return row is not None

    async def get_statistics(self, start_date: str, end_date: str) -> dict:
        """Get attendance statistics for period"""
        rows = await db.fetchall(
            """
            SELECT 
                COUNT(*) as total_records,
                SUM(CASE WHEN status = 'present' THEN 1 ELSE 0 END) as present_count,
                SUM(CASE WHEN status = 'absent' THEN 1 ELSE 0 END) as absent_count,
                SUM(CASE WHEN check_in IS NOT NULL THEN 1 ELSE 0 END) as checked_in_count,
                SUM(CASE WHEN check_out IS NOT NULL THEN 1 ELSE 0 END) as checked_out_count
            FROM attendance 
            WHERE date BETWEEN ? AND ?
            """,
            (start_date, end_date)
        )
        if rows:
            r = rows[0]
            return {
                "total_records": r["total_records"] or 0,
                "present": r["present_count"] or 0,
                "absent": r["absent_count"] or 0,
                "checked_in": r["checked_in_count"] or 0,
                "checked_out": r["checked_out_count"] or 0
            }
        return {"total_records": 0, "present": 0, "absent": 0, "checked_in": 0, "checked_out": 0}


attendance_repo = AttendanceRepository()
