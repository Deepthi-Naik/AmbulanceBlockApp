import cv2
from ultralytics import YOLO
import easyocr
from datetime import datetime

from detection.plate_detector import process_detected_plate

# --------------------------
# Load YOLO Models
# --------------------------

# License plate model (best for number plates)
plate_model = YOLO("models/license_plate_best.pt")

# Car / ambulance detection model (default YOLO)
vehicle_model = YOLO("yolov8n.pt")

# OCR Reader
reader = easyocr.Reader(['en'])


# --------------------------
# Main Detection Function
# --------------------------

def start_detection():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("[ERROR] Webcam not accessible!")
        return

    print("[INFO] 🚀 Starting Ambulance Block Detection...")
    print("[INFO] Press 'q' to stop.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("[ERROR] Could not read frame.")
            break

        # ---------------------------------
        # 1. Detect cars + ambulances
        # ---------------------------------
        vehicle_results = vehicle_model(frame)
        vehicle_classes = [vehicle_model.names[int(box.cls)] for box in vehicle_results[0].boxes]

        car_detected = "car" in vehicle_classes
        ambulance_detected = "ambulance" in vehicle_classes

        if car_detected and ambulance_detected:
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            filename = f"blocking_evidence_{timestamp}.jpg"
            cv2.imwrite(filename, frame)
            print(f"[ALERT] 🚨 Car blocking ambulance! Evidence saved → {filename}")

        # ---------------------------------
        # 2. Detect number plates
        # ---------------------------------
        plate_results = plate_model(frame)

        for box in plate_results[0].boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])

            # Crop plate image
            plate_img = frame[y1:y2, x1:x2]

            # OCR
            ocr_out = reader.readtext(plate_img, detail=0)
            plate_text = ocr_out[0] if ocr_out else "UNKNOWN"

            print(f"[PLATE] Detected → {plate_text}")

            # Save + Insert into database
            process_detected_plate(plate_img, plate_text)

        # ---------------------------------
        # Display window
        # ---------------------------------
        annotated = vehicle_results[0].plot()
        cv2.imshow("Ambulance Block Detection", annotated)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    start_detection()
