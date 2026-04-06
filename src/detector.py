import cv2
import torch
import mediapipe as mp

class YOLODetector:
    def __init__(self, model_path):
        self.model = torch.hub.load('ultralytics/yolov8', 'custom', path=model_path)

    def detect(self, frame):
        results = self.model(frame)
        objects = []
        for *box, conf, cls in results.xyxy[0]:
            x1, y1, x2, y2 = map(int, box)
            label = self.model.names[int(cls)]
            objects.append((x1, y1, x2, y2, label, float(conf)))
        return objects

class GestureDetector:
    def __init__(self):
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands()
        self.mp_draw = mp.solutions.drawing_utils

    def detect(self, frame):
        gestures = []
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = self.hands.process(rgb)
        if result.multi_hand_landmarks:
            for handLms in result.multi_hand_landmarks:
                self.mp_draw.draw_landmarks(frame, handLms, self.mp_hands.HAND_CONNECTIONS)
                gestures.append("Hand Detected")
        return gestures