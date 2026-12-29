import sys; sys.path.insert(0,".")
from datetime import date
from src.parser import parse_medicine
def test_valid():
    r=parse_medicine("Paracetamol 650mg\nEXP 12/2027\n1-0-1", today=date(2026,12,29))
    assert r["status"]=="valid" and r["frequency"]=="twice daily" and r["strength"]=="650mg"
def test_expired():
    r=parse_medicine("Aspirin 75mg EXP 01/2020 OD", today=date(2026,12,29))
    assert r["status"]=="expired"
def test_month_name():
    r=parse_medicine("Cetirizine 10mg Expiry Dec 2027 HS", today=date(2026,12,29))
    assert r["expiry"].startswith("2027-12") and r["frequency"]=="at bedtime"
