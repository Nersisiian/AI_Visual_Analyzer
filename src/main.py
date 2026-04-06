import cv2
from detector import YOLODetector, GestureDetector

yolo_model = YOLODetector("models/yolov8n.pt")
gesture_model = GestureDetector()

cap = cv2.VideoCapture(0)  

while True:
    ret, frame = cap.read()
    if not ret:
        break

    objects = yolo_model.detect(frame)
    gestures = gesture_model.detect(frame)

    for obj in objects:
        x1, y1, x2, y2, label, conf = obj
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)
        cv2.putText(frame, f"{label} {conf:.2f}", (x1, y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,255,0), 2)

    for g in gestures:
        cv2.putText(frame, f"Gesture: {g}", (50,50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,0,0), 2)

    cv2.imshow("AI Visual Analyzer", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()