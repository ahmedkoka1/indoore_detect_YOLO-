import cv2
from ultralytics import YOLO

# Load YOLOv11 model (choose n/s/m/l/x depending on your hardware)
model = YOLO("best.pt")   # small model



# Open webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Run prediction
    results = model.predict(frame, conf=0.5)

    # Draw bounding boxes on frame
    annotated_frame = results[0].plot()

    # Show result
    cv2.imshow("YOLOv11 Detection", annotated_frame)

    # Exit on pressing 'q'
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()