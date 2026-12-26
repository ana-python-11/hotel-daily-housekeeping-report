"""Daily Hospitality & Housekeeping Report Generator.

Reads a Booking.com CSV export and writes a daily briefing for
reception and housekeeping.

Usage:
    python generate_daily_report.py                      # today's date
    python generate_daily_report.py --date 2026-12-26
    python generate_daily_report.py --input my_export.csv --output report.txt
"""

import argparse
import csv
import os
import sys
from datetime import date, datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Date formats that may appear in exports (tried in this order).
DATE_FORMATS = ("%Y-%m-%d", "%d/%m/%Y", "%d.%m.%Y", "%m/%d/%Y", "%d-%m-%Y")

# Columns that identify a specific room/unit (if the export has one).
UNIT_ID_COLUMNS = ("Room number", "Room", "Unit number", "Unit")

REQUIRED_COLUMNS = ("Check-in", "Check-out")
CANCELLED_WORDS = ("cancel", "no-show", "no_show", "noshow")


def parse_date(text):
    """Convert a date string in any supported format to a date object."""
    text = (text or "").strip()
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    return None


def detect_delimiter(sample):
    try:
        return csv.Sniffer().sniff(sample, delimiters=";,\t").delimiter
    except csv.Error:
        return ";" if sample.count(";") > sample.count(",") else ","


def read_bookings(path):
    """Return a list of booking rows (dicts), exiting with a clear message on errors."""
    if not os.path.exists(path):
        sys.exit(f"Error: input file not found: {path}")

    with open(path, mode="r", encoding="utf-8-sig", newline="") as file:
        sample = file.read(4096)
        file.seek(0)
        reader = csv.DictReader(file, delimiter=detect_delimiter(sample))
        columns = reader.fieldnames or []
        missing = [c for c in REQUIRED_COLUMNS if c not in columns]
        if missing:
            sys.exit(
                f"Error: missing column(s) {', '.join(missing)}.\n"
                f"Columns found: {', '.join(columns)}"
            )
        return list(reader), columns


def is_active(row):
    status = row.get("Status", "").strip().lower()
    return not any(word in status for word in CANCELLED_WORDS)


def find_unit_column(columns):
    for name in UNIT_ID_COLUMNS:
        if name in columns:
            return name
    return None


def build_report(rows, columns, report_date):
    check_ins, check_outs = [], []
    for row in rows:
        if not is_active(row):
            continue
        if parse_date(row.get("Check-in")) == report_date:
            check_ins.append(row)
        if parse_date(row.get("Check-out")) == report_date:
            check_outs.append(row)

    # Same-day turnover: use a specific room/unit column if available,
    # otherwise fall back to unit type (which is only a "possible" turnover).
    unit_col = find_unit_column(columns)
    key_col = unit_col or "Unit type"
    exact = unit_col is not None

    out_units = {r.get(key_col, "").strip() for r in check_outs} - {""}
    in_units = {r.get(key_col, "").strip() for r in check_ins} - {""}
    turnovers = out_units & in_units

    lines = [
        "DAILY HOSPITALITY & HOUSEKEEPING REPORT",
        f"Date: {report_date.isoformat()}",
        "=" * 55,
        "",
    ]

    if turnovers:
        if exact:
            lines.append("⚠️ URGENT SAME-DAY TURNOVERS (Clean immediately):")
        else:
            lines.append(
                "⚠️ POSSIBLE SAME-DAY TURNOVERS (same unit type; "
                "confirm room numbers):"
            )
        for unit in sorted(turnovers):
            lines.append(f"  - {unit}")
        lines.append("")

    lines.append(f"🔴 CHECK-OUTS TODAY ({len(check_outs)}):")
    lines.append("-" * 55)
    if not check_outs:
        lines.append("  No check-outs scheduled for today.")
    for r in check_outs:
        unit = r.get("Unit type", "N/A")
        key = r.get(key_col, "").strip()
        flag = " [TURNOVER]" if key in turnovers else ""
        name = r.get("Guest Name(s)", "N/A")
        book_no = r.get("Book Number", "N/A")
        payment = r.get("Payment Status", "N/A")
        lines.append(f"  • {unit}{flag} | {name} (#{book_no}) | Payment: {payment}")
    lines.append("")

    lines.append(f"🟢 CHECK-INS TODAY ({len(check_ins)}):")
    lines.append("-" * 55)
    if not check_ins:
        lines.append("  No check-ins scheduled for today.")
    for r in check_ins:
        unit = r.get("Unit type", "N/A")
        name = r.get("Guest Name(s)", "N/A")
        book_no = r.get("Book Number", "N/A")
        adults = r.get("Adults", "0")
        children = r.get("Children", "0")
        payment = r.get("Payment Status", "N/A")
        remarks = r.get("Remarks", "").strip() or "None"
        lines.append(
            f"  • {unit} | {name} (#{book_no}) | "
            f"Guests: {adults}A/{children}C | Payment: {payment}"
        )
        lines.append(f"    Remarks: {remarks}")
    lines.append("")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Daily hospitality report")
    parser.add_argument("--date", default=date.today().isoformat(),
                        help="Report date, e.g. 2026-12-26 (default: today)")
    parser.add_argument("--input", default=os.path.join(BASE_DIR, "bookings_sample.csv"))
    parser.add_argument("--output", default=os.path.join(BASE_DIR, "daily_report.txt"))
    args = parser.parse_args()

    report_date = parse_date(args.date)
    if report_date is None:
        sys.exit(f"Error: could not read date '{args.date}'. Use YYYY-MM-DD.")

    rows, columns = read_bookings(args.input)
    report = build_report(rows, columns, report_date)

    with open(args.output, mode="w", encoding="utf-8") as out:
        out.write(report)
    print(f"Report generated successfully: {args.output}")


if __name__ == "__main__":
    main()
    