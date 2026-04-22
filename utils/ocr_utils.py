# utils/ocr_utils.py  (NEW FILE)
import cv2
import numpy as np
import re

def preprocess_plate(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    resized = cv2.resize(gray, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    blurred = cv2.GaussianBlur(resized, (3, 3), 0)
    _, thresh = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return thresh

def clean_plate_text(text):
    cleaned = re.sub(r'[^A-Z0-9]', '', text.upper())
    return cleaned if len(cleaned) >= 4 else "UNKNOWN"