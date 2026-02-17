import cv2
import pytesseract

# If tesseract is not in PATH, add manually
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

image_path = "numberplates/Screenshot 2025-11-10 125244.png"   # update your filename

# 1. LOAD
img = cv2.imread(image_path)
if img is None:
    print("Could not load image. Check path.")
    exit()

# 2. GRAYSCALE
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 3. REMOVE NOISE
gray = cv2.bilateralFilter(gray, 11, 17, 17)

# 4. EDGE ENHANCEMENT
gray = cv2.Canny(gray, 30, 200)

# 5. THRESHOLD
thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]

# 6. DILATE TO MAKE NUMBERS THICK
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3,3))
thresh = cv2.dilate(thresh, kernel, iterations=1)

# 7. OCR CONFIG → BEST FOR NUMBER PLATES
config = "--psm 7 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

text = pytesseract.image_to_string(thresh, config=config)

print("\nOCR RESULT:")
print(text.strip())

# Show processed image
cv2.imshow("Processed", thresh)
cv2.waitKey(0)
cv2.destroyAllWindows()
