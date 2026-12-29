"""Optional OCR. Requires Tesseract binary + pytesseract + Pillow. No API key needed."""
def extract_text(image_path):
    try:
        import pytesseract
        from PIL import Image
    except ImportError as e:
        raise RuntimeError("Install OCR extras: pip install pytesseract Pillow and Tesseract binary") from e
    return pytesseract.image_to_string(Image.open(image_path))
