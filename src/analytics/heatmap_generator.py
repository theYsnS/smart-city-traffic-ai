import numpy as np
import cv2

class HeatmapGenerator:
    def __init__(self, width=1280, height=720):
        self.width = width
        self.height = height
        self.accumulator = np.zeros((height, width), dtype=np.float32)

    def update(self, vehicles):
        for v in vehicles:
            cx, cy = v["center"]
            if 0 <= cx < self.width and 0 <= cy < self.height:
                cv2.circle(self.accumulator, (cx, cy), 30, 1, -1)

    def generate(self):
        normalized = self.accumulator / (self.accumulator.max() + 1e-8)
        heatmap = cv2.applyColorMap((normalized * 255).astype(np.uint8), cv2.COLORMAP_JET)
        return heatmap

    def overlay(self, frame):
        heatmap = self.generate()
        heatmap = cv2.resize(heatmap, (frame.shape[1], frame.shape[0]))
        return cv2.addWeighted(frame, 0.6, heatmap, 0.4, 0)

    def reset(self):
        self.accumulator = np.zeros((self.height, self.width), dtype=np.float32)
