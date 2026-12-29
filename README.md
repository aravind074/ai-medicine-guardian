# AI Medicine Expiry & Dosage Guardian

Production-style project by **Ganne Aravind** that protects families — especially elders — from expired medicine and dosage confusion. Paste medicine strip / prescription text (or OCR output) and get expiry status, days left, strength, and dosage frequency with clear warnings.

> Safety tool only. Always confirm with a doctor/pharmacist. Never use expired medicine.

## Features
- Expiry parsing: `EXP 12/2027`, `Expiry Dec 2027`, `12/2027` formats
- Status: valid / expiring within 30 days / expired, with days left
- Dosage parsing: OD, BD, TDS, HS, 1-0-0 / 1-0-1 / 1-1-1, strength (mg/ml/IU)
- FastAPI backend with SQLite family-member medicine storage; expired medicines are rejected
- Streamlit UI, optional local OCR (Tesseract, no API key), Docker, GitHub Actions CI
- 6 automated tests (parser + API), all passing

## API Keys
**No API key is required** for core features — parser, API, UI and local OCR run fully offline/free. Optional future integrations (OpenAI, Twilio reminders) are listed in `.env.example`; add your own keys there and never commit real keys to GitHub.

## Run locally
```bash
pip install -r requirements.txt
pytest -q
uvicorn src.api:app --reload        # API docs at http://127.0.0.1:8000/docs
streamlit run app.py                 # UI
```

## Run with Docker
```bash
docker build -t medicine-guardian .
docker run -p 8000:8000 medicine-guardian
```

## API
- `GET /health`
- `POST /parse` `{"text":"Paracetamol 650mg EXP 12/2027 1-0-1","member":"self"}`
- `POST /medicines` (201; expired → 400)
- `GET /medicines?member=self`
- `DELETE /medicines/{id}`

## OCR from photo (optional)
Install Tesseract binary, then `pip install pytesseract Pillow` and use `src/ocr.py:extract_text()`.

## Roadmap
Telugu voice reminders, duplicate-medicine detection, prescription image OCR fine-tuning, WhatsApp reminder integration.
