import argparse, cv2
from src.detection.vehicle_detector import VehicleDetector
from src.detection.counter import VehicleCounter
from src.analytics.traffic_analyzer import TrafficAnalyzer
from src.analytics.heatmap_generator import HeatmapGenerator

def main():
    p = argparse.ArgumentParser(description="Smart City Traffic AI")
    p.add_argument("--mode", choices=["live", "analyze", "api", "heatmap"], default="live")
    p.add_argument("--source", default="0")
    p.add_argument("--port", type=int, default=8000)
    args = p.parse_args()

    if args.mode == "live":
        det = VehicleDetector()
        counter = VehicleCounter(line_y=400)
        analyzer = TrafficAnalyzer()
        source = int(args.source) if args.source.isdigit() else args.source
        cap = cv2.VideoCapture(source)
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret: break
            vehicles = det.detect(frame)
            counter.update(vehicles)
            analyzer.record(vehicles)
            for v in vehicles:
                x1, y1, x2, y2 = v["bbox"]
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(frame, v["class"], (x1, y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            cv2.putText(frame, f"Count: {counter.count}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
            cv2.imshow("Traffic", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"): break
        cap.release(); cv2.destroyAllWindows()
        print(analyzer.get_stats())
    elif args.mode == "api":
        import uvicorn; uvicorn.run("src.api.app:app", host="0.0.0.0", port=args.port)

if __name__ == "__main__": main()
