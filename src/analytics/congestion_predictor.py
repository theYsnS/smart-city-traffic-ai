import numpy as np

class CongestionPredictor:
    def __init__(self, threshold=50):
        self.threshold = threshold
        self._data = []

    def add_observation(self, vehicle_count, timestamp=None):
        self._data.append(vehicle_count)

    def predict_next(self, steps=6):
        if len(self._data) < 10:
            return [{"step": i, "predicted": 0, "congested": False} for i in range(steps)]
        recent = np.array(self._data[-20:])
        trend = np.polyfit(range(len(recent)), recent, 1)
        predictions = []
        for i in range(steps):
            pred = max(0, trend[0] * (len(recent) + i) + trend[1])
            predictions.append({"step": i+1, "predicted": round(pred), "congested": pred > self.threshold})
        return predictions

    def is_congested(self):
        if not self._data: return False
        return np.mean(self._data[-5:]) > self.threshold
