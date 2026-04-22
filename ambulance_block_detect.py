import cv2
import time
from ultralytics import YOLO
from utils.db import add_violation

# -------- TIMER --------
violation_start_time = None


def send_sms(plate):
    print(f"[SMS SENT] Fine issued to {plate}")


def start_detection():
    global violation_start_time

    print("[INFO] Starting Ambulance Block Detection...")

    model = YOLO("yolov8n.pt")
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("[ERROR] Camera not accessible")
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        results = model(frame)

        vehicle_boxes = []

        # -------- DETECT VEHICLES --------
        for box in results[0].boxes:
            cls = int(box.cls[0])
            label = model.names[cls]

            if label in ["car", "motorcycle", "bus", "truck"]:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                vehicle_boxes.append((x1, y1, x2, y2))

                # Draw box
                cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)
                cv2.putText(frame, label, (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)

        # -------- FIND CLOSEST VEHICLE (BLOCKING) --------
        blocking_vehicle = None
        max_area = 0

        for (x1, y1, x2, y2) in vehicle_boxes:
            area = (x2 - x1) * (y2 - y1)

            if area > max_area:
                max_area = area
                blocking_vehicle = (x1, y1, x2, y2)

        # -------- APPLY VIOLATION LOGIC --------
        if blocking_vehicle:

            if violation_start_time is None:
                violation_start_time = time.time()

            elapsed = time.time() - violation_start_time

            # DEMO: 3 seconds instead of real 2 minutes
            if elapsed > 3:

                # 🚨 DISPLAY
                cv2.putText(frame, "VIOLATION!", (50, 50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)

                cv2.putText(frame, "FINE: Rs.5000", (50, 100),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 3)

                # Demo plate (stable)
                plate_text = "KA01AB1234"

                print("[ALERT] Blocking vehicle detected")
                print(f"Fine added to: {plate_text}")

                # Save to DB
                add_violation(plate_text)
                print("[DB] Stored successfully")

                # Simulate SMS
                send_sms(plate_text)

                # Reset timer
                violation_start_time = None

        else:
            violation_start_time = None

        # -------- SHOW OUTPUT --------
        cv2.imshow("Ambulance Detection", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()