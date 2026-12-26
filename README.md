# Daily Hospitality & Housekeeping Report Generator

A Python automation tool built for **hotels, aparthotels, and property managers** using real **Booking.com CSV export** columns. It transforms a raw bookings spreadsheet into a clean, ready-to-share daily briefing for reception and housekeeping teams.

## Key Features
- **Same-Day Turnover Detection:** Flags exact urgent same-day turnovers when a specific room/unit column is present, or marks possible turnovers by unit type.
- **Smart Filtering:** Automatically skips cancelled and no-show bookings.
- **Flexible Exports:** Automatically detects CSV delimiters (`,`, `;`, or tab) and supports multiple date formats (`YYYY-MM-DD`, `DD/MM/YYYY`, `DD.MM.YYYY`, `MM/DD/YYYY`, `DD-MM-YYYY`).
- **Reception & Housekeeping Ready:** Displays unit type, guest name, booking number, guest count (Adults/Children), payment status, and special remarks.
- **Zero External Dependencies for Running:** Uses only Python's standard library (`argparse`, `csv`, `datetime`, `os`, `sys`). Tests use `pytest`.
- **Privacy-Safe Sample Data:** Includes anonymized sample bookings matching the official Booking.com export structure.

## Project Structure
```text
portfolio_04/
├── generate_daily_report.py   # Main automation script
├── test_daily_report.py       # Unit tests (pytest)
├── bookings_sample.csv        # Sample Booking.com CSV export (anonymized)
├── .gitignore                 # Ignores cache files, reports, and local exports
└── README.md                  # Project documentation
```

## Usage
```bash
# Run for today's date using the default sample file
python generate_daily_report.py

# Run for a specific date
python generate_daily_report.py --date 2026-12-26

# Use custom input and output files
python generate_daily_report.py --input bookings_sample.csv --output daily_report.txt
```

## Running Tests
```bash
python -m pytest -v
```