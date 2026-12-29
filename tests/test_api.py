import os, sys
os.environ["MEDICINE_DB"]="test_medicines.db"; sys.path.insert(0,".")
from fastapi.testclient import TestClient
from src.api import app
client=TestClient(app)
def test_health(): assert client.get("/health").json()=={"status":"ok"}
def test_parse():
    r=client.post("/parse",json={"text":"Paracetamol 650mg EXP 12/2027 1-0-1"})
    assert r.status_code==200 and r.json()["status"]=="valid"
def test_expired_rejected():
    r=client.post("/medicines",json={"text":"Old 10mg EXP 01/2020"})
    assert r.status_code==400
