from datetime import date
from generate_daily_report import build_report, is_active, parse_date 
def test_parse_date_podrzani_formati():
    assert parse_date("2026-12-26") == date(2026, 12, 26)
    assert parse_date("26/12/2026") == date(2026, 12, 26)
    assert parse_date("26.12.2026") == date(2026,12,26)
def test_parse_date_los_datum_ne_puca():
    assert parse_date("TBD") is None
    assert parse_date("") is None
def test_is_active():
    assert is_active({"Status": "OK"}) is True
    assert is_active({"Status": "Cancelled"}) is False
    assert is_active({"Status": "No-show"}) is False
def test_build_report_povezivanja(): 
    columns = ["Room", "Unit type", "Check-in", "Check-out", "Status", "Guest Name(s)" ]           
    rows = [
        {
        "Room": "101",
            "Unit type": "Double",
                "Check-in": "2026-12-24",
                "Check-out": "2026-12-26",
                "Status": "OK",
                "Guest Name(s)": "Marko",
            },
            {
                "Room": "101",
                "Unit type": "Double",
                "Check-in": "2026-12-26",
                "Check-out": "2026-12-29",
                "Status": "OK",
                "Guest Name(s)": "Ana",
    }, 
]
    izvestaj = build_report(rows, columns, date(2026, 12, 26))
    assert "[TURNOVER]" in izvestaj
    assert "URGENT SAME-DAY TURNOVERS" in izvestaj
    assert "Marko" in izvestaj and "Ana" in izvestaj    