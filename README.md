# Daily Hospitality & Housekeeping Report Generator

A Python automation tool built for **hotels, aparthotels, and property managers** using real **Booking.com CSV export** columns. It transforms a raw bookings spreadsheet into a clean, ready-to-share daily briefing for reception and housekeeping teams.

## Key Features
- **Same-Day Turnover Detection:** Automatically flags units with both a check-out and check-in on the same date (`URGENT SAME-DAY TURNOVER`).
- **Smart Filtering:** Automatically skips cancelled and no-show bookings.
- **Reception & Housekeeping Ready:** Displays unit type, guest name, booking number, guest count (Adults/Children), payment status, and special remarks (early check-in, late arrival, baby cot).
- **Zero External Dependencies:** Uses only Python's built-in `csv` and `os` modules.
- **Privacy-Safe Sample Data:** Includes anonymized sample bookings matching the official Booking.com export structure.

## Project Structure
```text
portfolio_04/
├── generate_daily_report.py   # Main automation script
├── bookings_sample.csv        # Sample Booking.com CSV export (anonymized)
├── daily_report.txt           # Generated daily report
└── README.md                  # Project documentation