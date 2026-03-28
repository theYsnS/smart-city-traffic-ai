import math

class VehicleCounter:
    def __init__(self, line_y, direction="down"):
        self.line_y = line_y
        self.direction = direction
        self.count = 0
        self._tracked = {}

    def update(self, vehicles):
        new_crossings = 0
        for v in vehicles:
            cx, cy = v["center"]
            vid = f"{cx//50}_{v['class']}"
            prev_y = self._tracked.get(vid)
            if prev_y is not None:
                if self.direction == "down" and prev_y < self.line_y <= cy:
                    self.count += 1
                    new_crossings += 1
                elif self.direction == "up" and prev_y > self.line_y >= cy:
                    self.count += 1
                    new_crossings += 1
            self._tracked[vid] = cy
        return new_crossings

    def estimate_speed(self, prev_center, curr_center, fps=30, pixels_per_meter=8):
        dist_px = math.sqrt((curr_center[0]-prev_center[0])**2 + (curr_center[1]-prev_center[1])**2)
        dist_m = dist_px / pixels_per_meter
        speed_ms = dist_m * fps
        return speed_ms * 3.6  # km/h
