from ultralytics import YOLO
import cv2

# Load YOLO model (pretrained on COCO dataset)
model = YOLO("yolov8n.pt")  # lightweight model

# Open webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Run YOLO detection
    results = model(frame)

    # Plot results on the frame
    annotated_frame = results[0].plot()

    # Display the frame
    cv2.imshow("YOLO Live Detection", annotated_frame)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
