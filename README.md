# Smart City Traffic AI

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://python.org)
[![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-green.svg)](https://ultralytics.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

AI-powered traffic analysis for smart city applications. Real-time vehicle detection, counting, speed estimation, traffic flow analytics, and congestion prediction.

## Features

- **Vehicle Detection**: YOLOv8 classification (car, truck, bus, motorcycle, bicycle)
- **Vehicle Counting**: Line-crossing detection per lane/direction
- **Speed Estimation**: Dual reference line speed calculation
- **Traffic Analytics**: Vehicles/hour, lane utilization, peak detection
- **Congestion Prediction**: Time-series forecasting with ARIMA
- **Density Heatmaps**: Traffic density visualization
- **REST API + WebSocket**: Real-time data streaming

## Installation

```bash
git clone https://github.com/theYsnS/smart-city-traffic-ai.git
cd smart-city-traffic-ai
pip install -r requirements.txt
```

## Usage

```bash
python main.py --mode live --source rtsp://camera-ip/stream
python main.py --mode analyze --input traffic_video.mp4
python main.py --mode api --port 8000
```

## License

MIT License - see [LICENSE](LICENSE) for details.