"""
utils/reports.py — Beautiful Excel report for car wash business.

8 sheets with conditional formatting, auto-width columns, and multi-tenant support.
"""
import os
from collections import OrderedDict, defaultdict
from datetime import datetime, timedelta
from typing import Iterable, Optional

import openpyxl

from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.properties import Outline

from db.database import Database, db as global_db
from utils.i18n import t
from utils.logger import logger
from entities.models import CarType


# ── Brand Colors ───────────────────────────────────────────────
CLR_HEADER = "1A3A5C"
CLR_HEADER_TEXT = "FFFFFF"
CLR_PROFIT = "27AE60"
CLR_LOSS = "E74C3C"
CLR_ACCENT_BLUE = "3498DB"
CLR_CARD_BG = "E8F0FE"
CLR_BORDER = "D0D5DD"
CLR_WHITE = "FFFFFF"
CLR_GREEN_BG = "E7F6E7"
CLR_GREEN_TEXT = "1F7A1F"
CLR_YELLOW_BG = "FFF2CC"
CLR_ATT_ABSENT = "FFC7CE"
CLR_SUBTOTAL = "D4E6F1"

CLR_STATUS_COMPLETED = "27AE60"
CLR_STATUS_IN_PROGRESS = "F1C40F"
CLR_STATUS_PENDING = "BDC3C7"
CLR_ATT_PRESENT = "27AE60"
CLR_ATT_ABSENT_FILL = "E74C3C"
CLR_ATT_EARLY = "E67E22"
CLR_HEADER_ALT = "2C3E50"

_thin_border = Border(
    left=Side(style="thin", color=CLR_BORDER),
    right=Side(style="thin", color=CLR_BORDER),
    top=Side(style="thin", color=CLR_BORDER),
    bottom=Side(style="thin", color=CLR_BORDER),
)
_header_font = Font(bold=True, color=CLR_HEADER_TEXT, size=11)
_header_fill = PatternFill(start_color=CLR_HEADER, end_color=CLR_HEADER, fill_type="solid")
_center_align = Alignment(horizontal="center", vertical="center")
_left_align = Alignment(horizontal="left", vertical="center")
_right_align = Alignment(horizontal="right", vertical="center")
_wrap_align = Alignment(horizontal="left", vertical="top", wrap_text=True)
_money_fmt = '#,##0'
_date_fmt = 'DD.MM.YYYY'
_datetime_fmt = 'DD.MM.YYYY HH:MM'


# ── Helpers ────────────────────────────────────────────────────

def _parse_iso(s: str | None) -> datetime | None:
    if not s:
        return None
    try:
        return datetime.strptime(str(s), "%Y-%m-%d %H:%M:%S")
    except Exception:
        return None


def _vehicle_label(vtype: str | None, lang: str, car_type_map: dict[str, CarType] | None = None) -> str:
    if car_type_map and vtype and vtype in car_type_map:
        ct = car_type_map[vtype]
        return ct.name_ru if lang == "ru" else ct.name_uz
    return {"sedan": t(lang, "report_vehicle_sedan"), "suv": t(lang, "report_vehicle_suv"), "minivan": t(lang, "report_vehicle_minivan")}.get(vtype or "", vtype or "—")


def _status_label(st: str | None, lang: str) -> str:
    return {"completed": t(lang, "report_status_completed"), "in_progress": t(lang, "report_status_in_progress"), "pending": t(lang, "report_status_pending")}.get(st or "", st or "—")


def _creator_label(val: str | None, lang: str) -> str:
    if not val:
        return ""
    v = str(val)
    if v.isdigit():
        return f"{'Пользователь' if lang == 'ru' else 'Foydalanuvchi'} {v}"
    if lang == "uz":
        if v == "Глава":
            return "Rahbar"
        if v.startswith("Менеджер "):
            return "Menejer " + v.removeprefix("Менеджер ").strip()
        if v.startswith("Пользователь "):
            return "Foydalanuvchi " + v.removeprefix("Пользователь ").strip()
    if lang == "ru":
        if v == "Rahbar":
            return "Глава"
        if v.startswith("Menejer "):
            return "Менеджер " + v.removeprefix("Menejer ").strip()
        if v.startswith("Foydalanuvchi "):
            return "Пользователь " + v.removeprefix("Foydalanuvchi ").strip()
    return v


def _money(val: int | float | None) -> int:
    return int(val or 0)


def _sheet_title_block(ws, title: str, subtitle: str = "", max_col: int = 8) -> int:
    """Write styled title row + optional subtitle row. Returns next row (3)."""
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=max_col)
    cell = ws.cell(row=1, column=1, value=title)
    cell.font = Font(bold=True, color=CLR_HEADER, size=13)
    cell.fill = PatternFill(start_color=CLR_CARD_BG, end_color=CLR_CARD_BG, fill_type="solid")
    cell.alignment = Alignment(horizontal="left", vertical="center")
    border_bottom = Border(bottom=Side(style="medium", color=CLR_HEADER))
    cell.border = border_bottom
    if subtitle:
        ws.cell(row=2, column=1, value=subtitle).font = Font(color="888888", size=9)
    return 3  # headers at row 3


def _header_row(ws, row: int, headers: list[str]) -> None:
    for c, h in enumerate(headers, 1):
        cell = ws.cell(row=row, column=c, value=h)
        cell.font = _header_font
        cell.fill = _header_fill
        cell.alignment = _center_align
        cell.border = Border(
            bottom=Side(style="medium", color=CLR_HEADER),
            left=Side(style="thin", color=CLR_BORDER),
            right=Side(style="thin", color=CLR_BORDER),
        )


def _auto_width(ws, min_width: float = 8, max_width: float = 35) -> None:
    """Auto-fit column widths based on data rows (skip title block)."""
    for col_cells in ws.columns:
        col_letter = get_column_letter(col_cells[0].column)
        lengths = []
        for cell in col_cells:
            if cell.row <= 3:
                continue
            v = str(cell.value or "")
            lengths.append(len(v))
        if not lengths:
            continue
        best = max(lengths) + 2
        ws.column_dimensions[col_letter].width = max(min_width, min(best, max_width))


def _borders(ws, start_row: int, end_row: int, start_col: int, end_col: int) -> None:
    for r in range(start_row, end_row + 1):
        for c in range(start_col, end_col + 1):
            ws.cell(row=r, column=c).border = _thin_border


def _align_cols(ws, cols: Iterable[str], align: Alignment, start: int, end: int) -> None:
    for col in cols:
        for r in range(start, end + 1):
            ws[f"{col}{r}"].alignment = align


def _money_cell(ws, row: int, col: int, val: int | float | None) -> None:
    cell = ws.cell(row=row, column=col, value=_money(val))
    cell.number_format = _money_fmt
    cell.alignment = _right_align


def _date_cell(ws, row: int, col: int, raw: str | None, fmt: str = _date_fmt) -> None:
    dt = _parse_iso(raw)
    cell = ws.cell(row=row, column=col, value=dt if dt else (raw or ""))
    if dt:
        cell.number_format = fmt
    cell.alignment = _center_align


# ── Main Report Generator ─────────────────────────────────────

async def generate_full_report(
    file_path: str,
    days: int | None = 30,
    lang: str = "ru",
    tenant_db: Database | None = None,
    start_date: str | None = None,
    end_date: str | None = None,
) -> str:
    """Generate beautiful Excel report. Returns file_path.

    Date range: pass days (go back N days from now) OR pass start_date/end_date.
    """
    _db = tenant_db or global_db

    if start_date and end_date:
        sd = start_date + " 00:00:00"
        ed = end_date + " 23:59:59"
    elif days is not None:
        end_date_dt = datetime.now()
        start_date_dt = end_date_dt - timedelta(days=int(days))
        sd = start_date_dt.strftime('%Y-%m-%d %H:%M:%S')
        ed = end_date_dt.strftime('%Y-%m-%d %H:%M:%S')
    else:
        row = await _db.fetchone("SELECT MIN(created_at), MAX(created_at) FROM orders")
        if row and row[0] and row[1]:
            sd = str(row[0])[:10] + " 00:00:00"
            ed = str(row[1])[:10] + " 23:59:59"
        else:
            sd = "1970-01-01 00:00:00"
            ed = "2099-12-31 23:59:59"

    def _fmt(s: str) -> str:
        return f"{s[8:10]}.{s[5:7]}.{s[:4]}"
    period_str = f"{_fmt(sd)} — {_fmt(ed)}"

    # Load car types for dynamic report columns
    car_types: list[CarType] = []
    try:
        rows = await _db.fetchall("SELECT id, slug, name_ru, name_uz, icon, is_builtin, sort_order, is_active FROM car_types WHERE is_active=1 ORDER BY sort_order")
        car_types = [CarType(**dict(r)) for r in rows]
    except Exception as e:
        logger.error("Failed to load car types for report: %s", e)
    ct_map = {ct.slug: ct for ct in car_types}

    wb = openpyxl.Workbook()
    wb.remove(wb.active)

    # ── Build all sheets ──────────────────────────────────────────
    await _build_orders(wb, _db, sd, ed, lang, period_str, ct_map)
    await _build_employees(wb, _db, sd, ed, lang, period_str, ct_map)
    await _build_services(wb, _db, sd, ed, lang, period_str, ct_map)
    await _build_cars(wb, _db, sd, ed, lang, period_str, ct_map)
    await _build_shifts(wb, _db, sd, ed, lang, period_str, ct_map)
    await _build_expenses(wb, _db, sd, ed, lang, period_str, ct_map)
    await _build_attendance(wb, _db, sd, ed, lang, period_str, ct_map)
    await _build_finances(wb, _db, sd, ed, lang, period_str, ct_map)

    wb.save(file_path)
    return file_path


# ── Sheet: Сводка / Summary ───────────────────────────────────

# ── Sheet: Заказы / Orders ────────────────────────────────────

async def _build_orders(wb, db, sd, ed, lang, period_str, ct_map=None):
    ws = wb.create_sheet(t(lang, "report_sheet_orders"))
    ws.sheet_view.showGridLines = False
    _sheet_title_block(ws, f"📋 {t(lang, 'report_sheet_orders')}", period_str, max_col=9)

    headers = [
        t(lang, "report_header_id"),
        t(lang, "report_header_created"),
        t(lang, "report_header_employee"),
        t(lang, "report_header_car_number"),
        t(lang, "report_header_vehicle_type"),
        t(lang, "report_header_amount"),
        t(lang, "report_header_discount"),
        t(lang, "report_header_status"),
        t(lang, "report_header_services_list"),
    ]

    _header_row(ws, 3, headers)

    rows = await db.fetchall(
        """SELECT o.id, o.created_at, COALESCE(e.name,'') AS emp, o.car_number, o.vehicle_type,
           CAST(o.total_price AS INT) AS price, o.status, o.client_name
        FROM orders o LEFT JOIN employees e ON e.id=o.employee_id
        WHERE o.created_at>=? AND o.created_at<=? ORDER BY o.id DESC""", (sd, ed))

    # Fetch services per order
    svc_map = {}
    if rows:
        oids = [r["id"] for r in rows]
        placeholders = ",".join("?" for _ in oids)

        svc_rows = await db.fetchall(
            f"""SELECT os.order_id, s.name FROM order_services os
                JOIN services s ON s.id=os.service_id
                WHERE os.order_id IN ({placeholders}) ORDER BY os.order_id""", tuple(oids))
        svc_map = defaultdict(list)
        for sr in svc_rows:
            svc_map[int(sr["order_id"])].append(str(sr["name"]))

    for i, o in enumerate(rows):
        r = 4 + i
        oid = int(o["id"])
        ws.cell(row=r, column=1, value=oid).alignment = _center_align
        _date_cell(ws, r, 2, o["created_at"], _datetime_fmt)
        ws.cell(row=r, column=3, value=o["emp"] or "—").alignment = _center_align
        ws.cell(row=r, column=4, value=o["car_number"] or "—").alignment = _center_align
        ws.cell(row=r, column=5, value=_vehicle_label(o["vehicle_type"], lang, ct_map)).alignment = _center_align
        _money_cell(ws, r, 6, o["price"])
        ws.cell(row=r, column=7, value="—").alignment = _center_align
        c8 = ws.cell(row=r, column=8, value=_status_label(o["status"], lang))
        c8.alignment = _center_align
        if o["status"] == "completed":
            c8.fill = PatternFill(start_color=CLR_STATUS_COMPLETED, end_color=CLR_STATUS_COMPLETED, fill_type="solid")
            c8.font = Font(bold=True, color=CLR_WHITE)
        elif o["status"] == "in_progress":
            c8.fill = PatternFill(start_color=CLR_STATUS_IN_PROGRESS, end_color=CLR_STATUS_IN_PROGRESS, fill_type="solid")
            c8.font = Font(bold=True, color="1A1A1A")
        elif o["status"] == "pending":
            c8.fill = PatternFill(start_color=CLR_STATUS_PENDING, end_color=CLR_STATUS_PENDING, fill_type="solid")
            c8.font = Font(color="555555")
        svcs = ", ".join(svc_map.get(oid, []))
        ws.cell(row=r, column=9, value=svcs or "—").alignment = _center_align

    if rows:
        last = 4 + len(rows)
        _borders(ws, 3, last, 1, 9)
        _align_cols(ws, ["A", "B", "C", "D", "E", "F", "G", "H"], _center_align, 4, last)
        _align_cols(ws, ["I"], _left_align, 4, last)
        ws.auto_filter.ref = f"A3:J{last}"
        ws.freeze_panes = "B4"

    _auto_width(ws)


# ── Sheet: Сотрудники / Employees ────────────────────────────

async def _build_employees(wb, db, sd, ed, lang, period_str, ct_map=None):
    ws = wb.create_sheet(t(lang, "report_sheet_employees"))
    ws.sheet_view.showGridLines = False
    _sheet_title_block(ws, f"👷 {t(lang, 'report_sheet_employees')}", period_str, max_col=8)

    headers = [
        t(lang, "report_header_id"),
        t(lang, "report_header_name"),
        t(lang, "report_header_orders_count"),
        t(lang, "report_header_revenue"),
        t(lang, "report_header_avg_check"),
        t(lang, "report_header_shifts_count"),
        t(lang, "report_header_active"),
    ]
    _header_row(ws, 3, headers)

    rows = await db.fetchall(
        """SELECT e.id, e.name, e.is_active,
           COALESCE(SUM(CASE WHEN o.status='completed' THEN 1 ELSE 0 END),0) AS cnt,
           COALESCE(SUM(CASE WHEN o.status='completed' THEN o.total_price ELSE 0 END),0) AS rev,
           (SELECT COUNT(DISTINCT shift_id) FROM orders WHERE employee_id=e.id AND created_at>=? AND created_at<=?) AS shifts_cnt
        FROM employees e LEFT JOIN orders o ON o.employee_id=e.id AND o.created_at>=? AND o.created_at<=?
        GROUP BY e.id ORDER BY rev DESC""", (sd, ed, sd, ed))

    for i, e in enumerate(rows):
        r = 4 + i
        cnt = int(e["cnt"])
        rev = int(e["rev"])
        avg = round(rev / cnt) if cnt else 0
        ws.cell(row=r, column=1, value=int(e["id"])).alignment = _center_align
        ws.cell(row=r, column=2, value=e["name"]).alignment = _center_align
        ws.cell(row=r, column=3, value=cnt).alignment = _center_align
        _money_cell(ws, r, 4, rev)
        _money_cell(ws, r, 5, avg)
        ws.cell(row=r, column=6, value=int(e["shifts_cnt"] or 0)).alignment = _center_align
        active = t(lang, "report_yes") if int(e["is_active"] or 0) == 1 else t(lang, "report_no")
        c = ws.cell(row=r, column=7, value=active)
        c.alignment = _center_align
        if int(e["is_active"] or 0) == 1:
            c.fill = PatternFill(start_color=CLR_STATUS_COMPLETED, end_color=CLR_STATUS_COMPLETED, fill_type="solid")
            c.font = Font(bold=True, color=CLR_WHITE)
        else:
            c.fill = PatternFill(start_color=CLR_LOSS, end_color=CLR_LOSS, fill_type="solid")
            c.font = Font(bold=True, color=CLR_WHITE)

    if rows:
        last = 4 + len(rows)
        _borders(ws, 3, last, 1, 7)
        ws.auto_filter.ref = f"A3:G{last}"
        ws.freeze_panes = "A4"

    _auto_width(ws)


# ── Sheet: Услуги / Services ──────────────────────────────────

async def _build_services(wb, db, sd, ed, lang, period_str, ct_map=None):
    ws = wb.create_sheet(t(lang, "report_sheet_services"))
    ws.sheet_view.showGridLines = False

    if ct_map:
        max_col = 4 + len(ct_map)
        headers = [t(lang, "report_header_service"), t(lang, "report_header_price_type")]
        for slug in sorted(ct_map.keys()):
            ct = ct_map[slug]
            headers.append(ct.name_ru if lang == "ru" else ct.name_uz)
        headers += [t(lang, "report_header_orders_count_short"), t(lang, "report_header_revenue")]
    else:
        max_col = 7
        headers = [
            t(lang, "report_header_service"),
            t(lang, "report_header_price_type"),
            t(lang, "report_header_price_sedan"),
            t(lang, "report_header_price_suv"),
            t(lang, "report_header_price_minivan"),
            t(lang, "report_header_orders_count_short"),
            t(lang, "report_header_revenue"),
        ]
    _sheet_title_block(ws, f"🧽 {t(lang, 'report_sheet_services')}", period_str, max_col=max_col)
    _header_row(ws, 3, headers)

    srv_rows = await db.fetchall("SELECT id, name FROM services ORDER BY name COLLATE NOCASE ASC")

    new_prices = await db.fetchall("SELECT service_id, vehicle_type, CAST(price AS INT) AS price FROM service_prices")
    new_map = {(int(r["service_id"]), str(r["vehicle_type"])): int(r["price"] or 0) for r in new_prices}

    old_stats = await db.fetchall(
        """SELECT os.service_id, o.vehicle_type, MAX(CAST(os.price_at_time AS INT)) AS old_price,
           COUNT(DISTINCT os.order_id) AS cnt, CAST(SUM(os.price_at_time) AS INT) AS rev
        FROM order_services os JOIN orders o ON o.id=os.order_id
        WHERE o.created_at>=? AND o.created_at<=?
        GROUP BY os.service_id, o.vehicle_type""", (sd, ed))
    old_map = {(int(r["service_id"]), str(r["vehicle_type"])): int(r["old_price"] or 0) for r in old_stats}
    cnt_map = defaultdict(int)
    rev_map = defaultdict(int)
    for r in old_stats:
        sid = int(r["service_id"])
        cnt_map[sid] += int(r["cnt"] or 0)
        rev_map[sid] += int(r["rev"] or 0)

    vtypes_sorted = sorted(ct_map.keys()) if ct_map else ["sedan", "suv", "minivan"]
    n_price_cols = len(vtypes_sorted)
    n_total_cols = 2 + n_price_cols + 2  # name + price_type + prices + count + revenue

    r = 4
    for s in srv_rows:
        sid = int(s["id"])
        ws.cell(row=r, column=1, value=s["name"]).alignment = _left_align
        ws.cell(row=r, column=2, value=t(lang, "report_old_price")).alignment = _center_align
        for ci_offset, vt in enumerate(vtypes_sorted):
            _money_cell(ws, r, 3 + ci_offset, old_map.get((sid, vt), 0))
        ws.cell(row=r, column=n_total_cols - 1, value=cnt_map.get(sid, 0)).alignment = _center_align
        _money_cell(ws, r, n_total_cols, rev_map.get(sid, 0))
        r += 1

        ws.cell(row=r, column=1, value=s["name"]).alignment = _left_align
        ws.cell(row=r, column=2, value=t(lang, "report_new_price")).alignment = _center_align
        ws.cell(row=r, column=2).font = Font(color=CLR_ACCENT_BLUE, bold=True)
        for ci_offset, vt in enumerate(vtypes_sorted):
            _money_cell(ws, r, 3 + ci_offset, new_map.get((sid, vt), 0))
        ws.cell(row=r, column=n_total_cols - 1, value=0).alignment = _center_align
        _money_cell(ws, r, n_total_cols, 0)
        r += 1

    if srv_rows:
        last = r - 1
        _borders(ws, 3, last, 1, n_total_cols)
        ws.auto_filter.ref = f"A3:{get_column_letter(n_total_cols)}{last}"
        ws.freeze_panes = "A4"

    _auto_width(ws)


# ── Sheet: Авто / Cars ────────────────────────────────────────

async def _build_cars(wb, db, sd, ed, lang, period_str, ct_map=None):
    ws = wb.create_sheet(t(lang, "report_sheet_cars"))
    ws.sheet_view.showGridLines = False
    _sheet_title_block(ws, f"🚗 {t(lang, 'report_sheet_cars')}", period_str, max_col=8)

    headers = [
        t(lang, "report_header_car_number"),
        t(lang, "report_header_vehicle_type"),
        t(lang, "report_header_visits"),
        t(lang, "report_header_car_revenue"),
        t(lang, "report_header_last_visit"),
        t(lang, "report_header_regular"),
        t(lang, "report_header_contact"),
        t(lang, "report_header_total_spent"),
    ]
    _header_row(ws, 3, headers)

    rows = await db.fetchall(
        """SELECT o.car_number,
           COALESCE(MAX(c.name), MAX(o.client_name)) AS name,
           MAX(o.vehicle_type) AS vt,
           COUNT(o.id) AS visits,
           COALESCE(SUM(CASE WHEN o.status='completed' THEN o.total_price ELSE 0 END),0) AS rev,
           MAX(o.created_at) AS last_visit,
           COALESCE(SUM(CASE WHEN o.status='completed' THEN o.total_price ELSE 0 END),0) AS total_spent
        FROM orders o
        LEFT JOIN customers c ON c.car_number = o.car_number
        WHERE o.car_number IS NOT NULL AND o.car_number != ''
          AND o.created_at >= ? AND o.created_at <= ?
        GROUP BY o.car_number
        ORDER BY rev DESC""", (sd, ed))

    for i, c in enumerate(rows):
        r = 4 + i
        ws.cell(row=r, column=1, value=c["car_number"]).alignment = _center_align
        ws.cell(row=r, column=2, value=_vehicle_label(c["vt"], lang, ct_map)).alignment = _center_align
        visits = int(c["visits"] or 0)
        ws.cell(row=r, column=3, value=visits).alignment = _center_align
        _money_cell(ws, r, 4, c["rev"])
        _date_cell(ws, r, 5, c["last_visit"])
        is_reg = visits >= 2
        c6 = ws.cell(row=r, column=6, value=t(lang, "report_yes") if is_reg else t(lang, "report_no"))
        c6.alignment = _center_align
        if is_reg:
            c6.font = Font(bold=True, color=CLR_GREEN_TEXT)
            for cc in range(1, 9):
                ws.cell(row=r, column=cc).fill = PatternFill(start_color=CLR_GREEN_BG, end_color=CLR_GREEN_BG, fill_type="solid")
        ws.cell(row=r, column=7, value=c["name"] or "—").alignment = _center_align
        _money_cell(ws, r, 8, c["total_spent"])

    if rows:
        last = 4 + len(rows)
        _borders(ws, 3, last, 1, 8)
        ws.auto_filter.ref = f"A3:H{last}"
        ws.freeze_panes = "A4"

    _auto_width(ws)


# ── Sheet: Смены / Shifts ─────────────────────────────────────

async def _build_shifts(wb, db, sd, ed, lang, period_str, ct_map=None):
    ws = wb.create_sheet(t(lang, "report_sheet_shifts"))
    ws.sheet_view.showGridLines = False
    _sheet_title_block(ws, f"🔄 {t(lang, 'report_sheet_shifts')}", period_str, max_col=6)

    headers = [
        t(lang, "report_header_id"),
        t(lang, "report_header_shift_opened"),
        t(lang, "report_header_shift_closed"),
        t(lang, "report_header_shift_status"),
        t(lang, "report_header_revenue"),
        t(lang, "report_header_expenses"),
    ]
    _header_row(ws, 3, headers)

    rows = await db.fetchall(
        """SELECT s.id, s.opened_at, s.closed_at, s.is_open,
           CAST(COALESCE(SUM(CASE WHEN o.status='completed' THEN o.total_price ELSE 0 END),0) AS INT) AS rev,
           (SELECT COALESCE(CAST(SUM(amount) AS INT),0) FROM expenses WHERE created_at>=s.opened_at AND (s.closed_at IS NULL OR created_at<=s.closed_at)) AS exp
        FROM shifts s LEFT JOIN orders o ON o.shift_id=s.id
        WHERE s.opened_at>=? AND s.opened_at<=?
        GROUP BY s.id ORDER BY s.id DESC""", (sd, ed))

    for i, s in enumerate(rows):
        r = 4 + i
        ws.cell(row=r, column=1, value=int(s["id"])).alignment = _center_align
        _date_cell(ws, r, 2, s["opened_at"], _datetime_fmt)
        _date_cell(ws, r, 3, s["closed_at"], _datetime_fmt)
        is_open = int(s["is_open"] or 0) == 1
        c = ws.cell(row=r, column=4, value=t(lang, "report_shift_open") if is_open else t(lang, "report_shift_closed"))
        c.alignment = _center_align
        c.font = Font(bold=True, color=CLR_WHITE)
        if is_open:
            c.fill = PatternFill(start_color=CLR_STATUS_COMPLETED, end_color=CLR_STATUS_COMPLETED, fill_type="solid")
        else:
            c.fill = PatternFill(start_color=CLR_STATUS_PENDING, end_color=CLR_STATUS_PENDING, fill_type="solid")
        _money_cell(ws, r, 5, s["rev"])
        _money_cell(ws, r, 6, s["exp"])

    if rows:
        last = 4 + len(rows)
        _borders(ws, 3, last, 1, 6)
        ws.auto_filter.ref = f"A3:F{last}"
        ws.freeze_panes = "A4"

    _auto_width(ws)


# ── Sheet: Расходы / Expenses ─────────────────────────────────

async def _build_expenses(wb, db, sd, ed, lang, period_str, ct_map=None):
    ws = wb.create_sheet(t(lang, "report_sheet_expenses"))
    ws.sheet_view.showGridLines = False
    _sheet_title_block(ws, f"📤 {t(lang, 'report_sheet_expenses')}", period_str, max_col=4)

    headers = [
        t(lang, "report_header_created"),
        t(lang, "report_header_amount"),
        t(lang, "report_header_description"),
        t(lang, "report_header_created_by"),
    ]
    _header_row(ws, 3, headers)

    rows = await db.fetchall(
        """SELECT e.created_at, CAST(e.amount AS INT) AS amount, e.description, e.created_by
        FROM expenses e WHERE e.created_at>=? AND e.created_at<=? ORDER BY e.created_at DESC""", (sd, ed))

    for i, e in enumerate(rows):
        r = 4 + i
        _date_cell(ws, r, 1, e["created_at"], _datetime_fmt)
        _money_cell(ws, r, 2, e["amount"])
        ws.cell(row=r, column=3, value=e["description"] or "").alignment = _left_align
        ws.cell(row=r, column=3).alignment = _wrap_align
        ws.cell(row=r, column=4, value=_creator_label(e["created_by"], lang)).alignment = _center_align

    if rows:
        last = 4 + len(rows)
        _borders(ws, 3, last, 1, 4)
        ws.auto_filter.ref = f"A3:D{last}"
        ws.freeze_panes = "A4"

    _auto_width(ws)


# ── Sheet: Посещаемость / Attendance ──────────────────────────

async def _build_attendance(wb, db, sd, ed, lang, period_str, ct_map=None):
    ws = wb.create_sheet(t(lang, "report_sheet_attendance"))
    ws.sheet_view.showGridLines = False
    _sheet_title_block(ws, f"📊 {t(lang, 'report_sheet_attendance')}", period_str, max_col=8)
    ws.sheet_view.outlinePr = Outline(summaryBelow=False)

    headers = [
        t(lang, "report_header_date"),
        t(lang, "report_header_shift"),
        t(lang, "report_header_shift_opened"),
        t(lang, "report_header_employee"),
        t(lang, "report_header_status"),
        t(lang, "report_header_check_in"),
        t(lang, "report_header_check_out"),
        t(lang, "report_header_updated_by"),
    ]
    _header_row(ws, 3, headers)

    rows = await db.fetchall(
        """SELECT sa.shift_id, s.opened_at, s.closed_at, e.name AS employee_name,
           sa.status, sa.check_in, sa.check_out, sa.updated_by
        FROM shift_attendance sa JOIN shifts s ON s.id=sa.shift_id JOIN employees e ON e.id=sa.employee_id
        WHERE s.opened_at>=? AND s.opened_at<=?
        ORDER BY s.opened_at DESC, s.id DESC, e.name COLLATE NOCASE ASC""", (sd, ed))

    date_groups = OrderedDict()
    for a in rows:
        dt = _parse_iso(a["opened_at"])
        dk = dt.strftime("%d.%m.%Y") if dt else (str(a["opened_at"] or "")[:10])
        date_groups.setdefault(dk, []).append(a)

    group_hdr_fill = PatternFill(start_color="D6E4E8", end_color="D6E4E8", fill_type="solid")
    group_hdr_font = Font(bold=True, color=CLR_HEADER, size=11)
    alt_fill = PatternFill(start_color="F8FAFC", end_color="F8FAFC", fill_type="solid")
    red_fill = PatternFill(start_color=CLR_ATT_ABSENT_FILL, end_color=CLR_ATT_ABSENT_FILL, fill_type="solid")
    orange_fill = PatternFill(start_color=CLR_ATT_EARLY, end_color=CLR_ATT_EARLY, fill_type="solid")

    orange_rows = set()
    red_rows = set()
    r = 4

    for dk, items in date_groups.items():
        for cc in range(1, 9):
            c = ws.cell(row=r, column=cc)
            c.fill = group_hdr_fill
            c.font = group_hdr_font
        ws.cell(row=r, column=1, value=f"📅 {dk}")
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=8)
        r += 1

        alt = False
        for a in items:
            if alt:
                for cc in range(1, 9):
                    ws.cell(row=r, column=cc).fill = alt_fill

            _date_cell(ws, r, 1, a["opened_at"])
            ws.cell(row=r, column=2, value=int(a["shift_id"])).alignment = _center_align
            _date_cell(ws, r, 3, a["opened_at"], _datetime_fmt)
            ws.cell(row=r, column=4, value=a["employee_name"]).alignment = _center_align

            if a["status"] == "absent":
                status = t(lang, "att_action_absent").replace("❌ ", "")
                red_rows.add(r)
            elif a["check_out"]:
                status = t(lang, "att_action_out").replace("🚪 ", "")
                dt_co = _parse_iso(a["check_out"])
                if dt_co:
                    ref = _parse_iso(a["closed_at"]) or datetime.now()
                    if (ref - dt_co).total_seconds() >= 3600:
                        orange_rows.add(r)
            elif a["check_in"]:
                status = t(lang, "att_action_in").replace("✅ ", "")
            else:
                status = t(lang, "att_status_unknown").replace("⚪ ", "")

            ws.cell(row=r, column=5, value=status).alignment = _center_align
            _date_cell(ws, r, 6, a["check_in"], _datetime_fmt)
            _date_cell(ws, r, 7, a["check_out"], _datetime_fmt)
            ws.cell(row=r, column=8, value=_creator_label(a["updated_by"], lang)).alignment = _center_align
            ws.row_dimensions[r].outline_level = 1
            ws.row_dimensions[r].hidden = True
            r += 1
            alt = not alt

    if rows:
        last = r - 1
        _borders(ws, 3, last, 1, 8)

        for rr in orange_rows:
            for cc in range(1, 9):
                ws.cell(row=rr, column=cc).fill = orange_fill
                ws.cell(row=rr, column=cc).font = Font(bold=True, color=CLR_WHITE)
        for rr in red_rows:
            for cc in range(1, 9):
                ws.cell(row=rr, column=cc).fill = red_fill
                ws.cell(row=rr, column=cc).font = Font(bold=True, color=CLR_WHITE)

        ws.auto_filter.ref = f"A3:H{last}"
        ws.freeze_panes = "A4"

    _auto_width(ws)


# ── Sheet: Финансы / Finances ─────────────────────────────────

async def _build_finances(wb, db, sd, ed, lang, period_str, ct_map=None):
    ws = wb.create_sheet(t(lang, "report_sheet_finances"))
    ws.sheet_view.showGridLines = False
    _sheet_title_block(ws, f"📈 {t(lang, 'report_sheet_finances')}", period_str, max_col=4)
    ws.sheet_view.outlinePr = Outline(summaryBelow=False)

    headers = [
        t(lang, "report_header_period"),
        t(lang, "report_header_revenue"),
        t(lang, "report_header_expenses"),
        t(lang, "report_header_profit"),
    ]
    _header_row(ws, 3, headers)

    daily_rev = await db.fetchall(
        """SELECT DATE(created_at) AS day, CAST(SUM(total_price) AS INT) AS v
        FROM orders WHERE status='completed' AND created_at>=? AND created_at<=?
        GROUP BY DATE(created_at) ORDER BY day""", (sd, ed))
    daily_exp = await db.fetchall(
        """SELECT DATE(created_at) AS day, CAST(SUM(amount) AS INT) AS v
        FROM expenses WHERE created_at>=? AND created_at<=?
        GROUP BY DATE(created_at) ORDER BY day""", (sd, ed))

    rev_map = defaultdict(int)
    for r in daily_rev:
        rev_map[str(r["day"])] += int(r["v"])
    exp_map = defaultdict(int)
    for r in daily_exp:
        exp_map[str(r["day"])] += int(r["v"])

    all_days = sorted(set(list(rev_map.keys()) + list(exp_map.keys())))

    month_names_ru = ["", "Январь", "Февраль", "Март", "Апрель", "Май", "Июнь", "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"]
    month_names_uz = ["", "Yanvar", "Fevral", "Mart", "Aprel", "May", "Iyun", "Iyul", "Avgust", "Sentabr", "Oktabr", "Noyabr", "Dekabr"]
    month_names = month_names_ru if lang == "ru" else month_names_uz

    month_groups = OrderedDict()
    for d in all_days:
        m = d[:7]
        month_groups.setdefault(m, []).append(d)

    month_rows = set()
    r = 4
    total_rev = 0
    total_exp = 0

    month_hdr_fill = PatternFill(start_color="D6E4E8", end_color="D6E4E8", fill_type="solid")
    month_hdr_font = Font(bold=True, color=CLR_HEADER, size=11)
    alt_fill = PatternFill(start_color="F8FAFC", end_color="F8FAFC", fill_type="solid")

    for mk, days in month_groups.items():
        month_rows.add(r)
        mdt = datetime.strptime(mk + "-01", "%Y-%m-%d")
        m_rev = sum(rev_map.get(d, 0) for d in days)
        m_exp = sum(exp_map.get(d, 0) for d in days)
        label = f"{month_names[mdt.month]} {mdt.year}"

        for cc in range(1, 5):
            c = ws.cell(row=r, column=cc)
            c.fill = month_hdr_fill
            c.font = month_hdr_font
        ws.cell(row=r, column=1, value=label)
        _money_cell(ws, r, 2, m_rev)
        _money_cell(ws, r, 3, m_exp)
        _money_cell(ws, r, 4, m_rev - m_exp)
        r += 1

        alt = False
        for d in days:
            if alt:
                for cc in range(1, 5):
                    ws.cell(row=r, column=cc).fill = alt_fill

            day_rev = rev_map.get(d, 0)
            day_exp = exp_map.get(d, 0)
            ws.cell(row=r, column=1, value=datetime.strptime(d, "%Y-%m-%d").strftime("%d.%m")).alignment = _center_align
            _money_cell(ws, r, 2, day_rev)
            _money_cell(ws, r, 3, day_exp)
            profit = day_rev - day_exp
            c4 = _money_cell(ws, r, 4, profit)
            if profit > 0:
                c4 = ws.cell(row=r, column=4)
                c4.font = Font(color=CLR_PROFIT, bold=True, size=11)
                c4.fill = PatternFill(start_color="E8F8E8", end_color="E8F8E8", fill_type="solid")
            elif profit < 0:
                c4 = ws.cell(row=r, column=4)
                c4.font = Font(color=CLR_LOSS, bold=True, size=11)
                c4.fill = PatternFill(start_color="FDEDED", end_color="FDEDED", fill_type="solid")
            ws.row_dimensions[r].outline_level = 1
            ws.row_dimensions[r].hidden = True
            r += 1
            alt = not alt

        total_rev += m_rev
        total_exp += m_exp

    if all_days:
        last = r - 1
        # Total row
        ws.cell(row=r, column=1, value=t(lang, "report_finances_total")).font = Font(bold=True, size=12)
        _money_cell(ws, r, 2, total_rev)
        ws.cell(row=r, column=2).font = Font(bold=True, size=11)
        _money_cell(ws, r, 3, total_exp)
        ws.cell(row=r, column=3).font = Font(bold=True, size=11)
        profit_total = total_rev - total_exp
        c4 = _money_cell(ws, r, 4, profit_total)
        ws.cell(row=r, column=4).font = Font(bold=True, size=11, color=CLR_PROFIT if profit_total >= 0 else CLR_LOSS)
        for cc in range(1, 5):
            ws.cell(row=r, column=cc).fill = PatternFill(start_color=CLR_SUBTOTAL, end_color=CLR_SUBTOTAL, fill_type="solid")

        _borders(ws, 3, r, 1, 4)
        ws.auto_filter.ref = f"A3:D{r}"
        ws.freeze_panes = "A4"

    _auto_width(ws)


# ── Archive Helpers ────────────────────────────────────────────

ARCHIVE_DIR = "archives"

_ARCHIVE_SCHEMA = """
CREATE TABLE IF NOT EXISTS report_archives (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    report_type     TEXT    NOT NULL,
    period_start    TEXT    NOT NULL,
    period_end      TEXT    NOT NULL,
    filename        TEXT    NOT NULL,
    file_path       TEXT    NOT NULL,
    generated_at    TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
)
"""


def _archive_folder(tenant_slug: str) -> str:
    path = os.path.join(ARCHIVE_DIR, tenant_slug)
    os.makedirs(path, exist_ok=True)
    return path


async def _ensure_archive_table(tenant_db: Database) -> None:
    await tenant_db.execute(_ARCHIVE_SCHEMA)


async def save_to_archive(
    source_path: str,
    report_type: str,
    period_start: str,
    period_end: str,
    tenant_slug: str,
    tenant_db: Database,
    lang: str = "ru",
) -> dict:
    """Copy generated report to archive, insert/update DB record, return record dict."""
    await _ensure_archive_table(tenant_db)
    period_label = f"{period_start[:10]}_{period_end[:10]}"
    if report_type == "weekly":
        prefix = "Haftalik" if lang == "uz" else "Еженедельный"
    elif report_type == "full":
        prefix = "Butun_tarix" if lang == "uz" else "Vsya_istoriya"
    else:
        prefix = "Oylik" if lang == "uz" else "Ежемесячный"
    base = f"{prefix}_{period_label}.xlsx"

    folder = _archive_folder(tenant_slug)
    dest = os.path.join(folder, base)

    import shutil
    shutil.copy2(source_path, dest)

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    existing = await tenant_db.fetchone(
        "SELECT id FROM report_archives WHERE report_type=? AND period_start=? AND period_end=?",
        (report_type, period_start[:10], period_end[:10]),
    )

    if existing:
        await tenant_db.execute(
            """UPDATE report_archives SET file_path=?, filename=?, generated_at=?
               WHERE id=?""",
            (dest, base, now, existing["id"]),
        )
        row = await tenant_db.fetchone(
            "SELECT id, report_type, period_start, period_end, filename, file_path, generated_at FROM report_archives WHERE id = ?",
            (existing["id"],),
        )
    else:
        await tenant_db.execute(
            """INSERT INTO report_archives (report_type, period_start, period_end, filename, file_path, generated_at)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (report_type, period_start[:10], period_end[:10], base, dest, now),
        )
        row = await tenant_db.fetchone(
            "SELECT id, report_type, period_start, period_end, filename, file_path, generated_at FROM report_archives WHERE id = last_insert_rowid()"
        )

    return dict(row) if row else {}


async def list_archived_reports(tenant_db: Database, limit: int = 20) -> list[dict]:
    """Return most recent archived reports."""
    await _ensure_archive_table(tenant_db)
    rows = await tenant_db.fetchall(
        "SELECT id, report_type, period_start, period_end, filename, file_path, generated_at "
        "FROM report_archives ORDER BY generated_at DESC LIMIT ?", (limit,)
    )
    return [dict(r) for r in rows]


async def get_archive_record(tenant_db: Database, record_id: int) -> dict | None:
    """Get a single archive record by id."""
    await _ensure_archive_table(tenant_db)
    row = await tenant_db.fetchone(
        "SELECT id, report_type, period_start, period_end, filename, file_path, generated_at "
        "FROM report_archives WHERE id = ?", (record_id,)
    )
    return dict(row) if row else None
