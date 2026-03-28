import cv2
import numpy as np
from ultralytics import YOLO

VEHICLE_CLASSES = {2: "car", 3: "motorcycle", 5: "bus", 7: "truck", 1: "bicycle"}

class VehicleDetector:
    def __init__(self, model_path="yolov8n.pt", confidence=0.4):
        self.model = YOLO(model_path)
        self.confidence = confidence

    def detect(self, frame):
        results = self.model(frame, conf=self.confidence, verbose=False)
        vehicles = []
        for result in results:
            if result.boxes is None: continue
            for box in result.boxes:
                cls_id = int(box.cls[0])
                if cls_id not in VEHICLE_CLASSES: continue
                x1, y1, x2, y2 = box.xyxy[0].cpu().numpy().astype(int)
                vehicles.append({
                    "bbox": (x1, y1, x2, y2),
                    "class": VEHICLE_CLASSES[cls_id],
                    "confidence": float(box.conf[0]),
                    "center": ((x1+x2)//2, (y1+y2)//2),
                })
        return vehicles
