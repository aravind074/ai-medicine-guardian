import streamlit as st
from src.parser import parse_medicine
st.title("AI Medicine Expiry & Dosage Guardian")
st.warning("Safety tool only — always confirm with doctor/pharmacist. Never use expired medicine.")
text = st.text_area("Paste medicine strip / prescription text (or OCR output)", "Paracetamol 650mg\nEXP 12/2027\n1-0-1 after food", height=160)
member = st.text_input("Family member", "self")
if st.button("Check medicine"):
    r = parse_medicine(text)
    st.json(r)
    if r["status"]=="expired": st.error(r["warning"])
    elif r["status"]=="expiring_soon": st.warning(r["warning"])
    else: st.success(f"Valid. {r['days_left']} days left." if r["days_left"] is not None else "Expiry not found — check strip manually.")
st.caption("OCR: install Tesseract + pytesseract to extract text from strip photos (see README). No API key required for core features.")
