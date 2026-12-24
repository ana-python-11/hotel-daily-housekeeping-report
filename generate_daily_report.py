import csv
import os

# --- CONFIGURATION ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_FILE = os.path.join(BASE_DIR, "bookings_sample.csv")
OUTPUT_FILE = os.path.join(BASE_DIR, "daily_report.txt")

# Set the target date in YYYY-MM-DD format2017-06-15
REPORT_DATE = "2026-12-24"


def generate_report():
    check_ins = []
    check_outs = []

    with open(INPUT_FILE, mode="r", encoding="utf-8-sig") as file:
        first_line = file.readline()
        file.seek(0)
        delimiter = ";" if ";" in first_line else ","
        reader = csv.DictReader(file, delimiter=delimiter)
        for row in reader:
            # Skip cancelled bookings
            status = row.get("Status", "").strip().lower()
            if "cancel" in status or "no-show" in status or "no_show" in status:
                continue

            if row.get("Check-in", "").strip() == REPORT_DATE:
                check_ins.append(row)
            if row.get("Check-out", "").strip() == REPORT_DATE:
                check_outs.append(row)

    # Detect same-day turnovers (same unit checking out AND checking in today)
    checkout_units = {r.get("Unit type", "").strip() for r in check_outs}
    checkin_units = {r.get("Unit type", "").strip() for r in check_ins}
    urgent_turnovers = checkout_units.intersection(checkin_units)

    lines = [
        f"DAILY HOSPITALITY & HOUSEKEEPING REPORT",
        f"Date: {REPORT_DATE}",
        "=" * 55,
        "",
    ]

    if urgent_turnovers:
        lines.append("⚠️ URGENT SAME-DAY TURNOVERS (Clean immediately):")
        for unit in sorted(urgent_turnovers):
            lines.append(f"  - {unit}")
        lines.append("")

    lines.append(f"🔴 CHECK-OUTS TODAY ({len(check_outs)}):")
    lines.append("-" * 55)
    if not check_outs:
        lines.append("  No check-outs scheduled for today.")
    for r in check_outs:
        unit = r.get("Unit type", "N/A")
        name = r.get("Guest Name(s)", "N/A")
        book_no = r.get("Book Number", "N/A")
        payment = r.get("Payment Status", "N/A")
        flag = " [URGENT TURNOVER]" if unit in urgent_turnovers else ""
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
            f"  • {unit} | {name} (#{book_no}) | Guests: {adults}A/{children}C | Payment: {payment}"
        )
        lines.append(f"    Remarks: {remarks}")
    lines.append("")

    with open(OUTPUT_FILE, mode="w", encoding="utf-8") as out:
        out.write("\n".join(lines))

    print(f"Report generated successfully: {OUTPUT_FILE}")


if __name__ == "__main__":
    generate_report()