from collections import Counter
from datetime import datetime

class TrafficAnalyzer:
    def __init__(self):
        self._history = []
        self._hourly = {}

    def record(self, vehicles):
        now = datetime.now()
        hour = now.strftime("%H:00")
        if hour not in self._hourly:
            self._hourly[hour] = {"count": 0, "types": Counter()}
        self._hourly[hour]["count"] += len(vehicles)
        for v in vehicles:
            self._hourly[hour]["types"][v["class"]] += 1

    def get_stats(self):
        total = sum(h["count"] for h in self._hourly.values())
        type_dist = Counter()
        for h in self._hourly.values():
            type_dist.update(h["types"])
        peak_hour = max(self._hourly.items(), key=lambda x: x[1]["count"])[0] if self._hourly else "N/A"
        return {
            "total_vehicles": total,
            "type_distribution": dict(type_dist),
            "peak_hour": peak_hour,
            "hourly_data": {k: v["count"] for k, v in self._hourly.items()},
        }
