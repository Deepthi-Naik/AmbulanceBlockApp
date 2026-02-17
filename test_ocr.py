import cv2
import easyocr

# Load OCR reader
reader = easyocr.Reader(['en'])

# Load an image of your number plate (replace filename)
image_path = "numberplates/A1.png"

img = cv2.imread(image_path)

if img is None:
    print("[ERROR] Could not load image.")
    exit()

# Perform OCR
results = reader.readtext(img, detail=0)

print("\n=== OCR TEST RESULT ===")
print(results)
