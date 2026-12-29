"""Parse medicine name, expiry and dosage from OCR / typed text."""
import re
from datetime import date, datetime

MONTHS = {m:i for i,m in enumerate(["jan","feb","mar","apr","may","jun","jul","aug","sep","oct","nov","dec"],1)}

def parse_expiry(text):
    t = text.lower()
    m = re.search(r"(?:exp|expiry|expires|use before)[^a-z0-9]*(\d{1,2})[/\-\s](\d{2,4})", t)
    if m:
        month, year = int(m.group(1)), int(m.group(2)); year += 2000 if year < 100 else 0
        if 1 <= month <= 12: return date(year, month, 28)
    m = re.search(r"(?:exp|expiry|expires|use before)[^a-z]*([a-z]{3,9})[\s\-/]+(\d{2,4})", t)
    if m and m.group(1)[:3] in MONTHS:
        year = int(m.group(2)); year += 2000 if year < 100 else 0
        return date(year, MONTHS[m.group(1)[:3]], 28)
    m = re.search(r"\b(\d{1,2})[/-](20\d{2})\b", t)
    if m and 1 <= int(m.group(1)) <= 12: return date(int(m.group(2)), int(m.group(1)), 28)
    return None

def parse_dosage(text):
    t = text.lower()
    freq = None
    for pat, label in [(r"\b(od|once daily|1-0-0)\b","once daily"),(r"\b(bd|twice daily|1-0-1)\b","twice daily"),
                       (r"\b(tds|three times|1-1-1)\b","three times daily"),(r"\b(hs|at bedtime|night)\b","at bedtime")]:
        if re.search(pat,t): freq=label; break
    strength = re.search(r"\b(\d+(?:\.\d+)?\s?(?:mg|mcg|g|ml|iu))\b", t)
    return {"frequency": freq, "strength": strength.group(1) if strength else None}

def parse_medicine(text, today=None):
    today = today or date.today()
    expiry = parse_expiry(text)
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    name = lines[0].title() if lines else "Unknown"
    status = "unknown"
    days_left = None
    if expiry:
        days_left = (expiry - today).days
        status = "expired" if days_left < 0 else "expiring_soon" if days_left <= 30 else "valid"
    return {"name": name, "expiry": expiry.isoformat() if expiry else None, "days_left": days_left,
            "status": status, **parse_dosage(text),
            "warning": "EXPIRED - do not use, consult pharmacist/doctor" if status=="expired" else
                       "Expires within 30 days" if status=="expiring_soon" else None}
