"""FastAPI backend. Run: uvicorn src.api:app --reload"""
import os, sqlite3
from contextlib import closing
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from src.parser import parse_medicine

DB = os.getenv("MEDICINE_DB", "medicines.db")
app = FastAPI(title="AI Medicine Expiry & Dosage Guardian", version="1.0.0")

def db():
    conn = sqlite3.connect(DB); conn.row_factory = sqlite3.Row
    conn.execute("CREATE TABLE IF NOT EXISTS medicines(id INTEGER PRIMARY KEY, name TEXT, expiry TEXT, frequency TEXT, strength TEXT, member TEXT)")
    return conn

class MedicineIn(BaseModel):
    text: str = Field(min_length=3)
    member: str = "self"

@app.get("/health")
def health(): return {"status":"ok"}

@app.post("/parse")
def parse(item: MedicineIn): return parse_medicine(item.text)

@app.post("/medicines", status_code=201)
def add(item: MedicineIn):
    parsed = parse_medicine(item.text)
    if parsed["status"] == "expired":
        raise HTTPException(400, "Medicine is expired - do not add for use")
    with closing(db()) as conn:
        cur = conn.execute("INSERT INTO medicines(name,expiry,frequency,strength,member) VALUES(?,?,?,?,?)",
            (parsed["name"], parsed["expiry"], parsed["frequency"], parsed["strength"], item.member)); conn.commit()
        return {"id": cur.lastrowid, **parsed, "member": item.member}

@app.get("/medicines")
def list_medicines(member: str = "self"):
    with closing(db()) as conn:
        return [dict(r) for r in conn.execute("SELECT * FROM medicines WHERE member=? ORDER BY expiry", (member,))]

@app.delete("/medicines/{medicine_id}")
def delete(medicine_id: int):
    with closing(db()) as conn:
        cur = conn.execute("DELETE FROM medicines WHERE id=?", (medicine_id,)); conn.commit()
        if cur.rowcount == 0: raise HTTPException(404, "Not found")
        return {"deleted": medicine_id}
