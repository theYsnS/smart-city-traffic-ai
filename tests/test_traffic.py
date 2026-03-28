import unittest
from src.detection.counter import VehicleCounter
from src.analytics.congestion_predictor import CongestionPredictor

class TestCounter(unittest.TestCase):
    def test_init(self):
        c = VehicleCounter(line_y=400)
        self.assertEqual(c.count, 0)

class TestPredictor(unittest.TestCase):
    def test_predict(self):
        p = CongestionPredictor(threshold=50)
        for i in range(20): p.add_observation(i * 3)
        preds = p.predict_next(3)
        self.assertEqual(len(preds), 3)

if __name__ == "__main__": unittest.main()
