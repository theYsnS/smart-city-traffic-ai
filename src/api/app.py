from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.analytics.traffic_analyzer import TrafficAnalyzer
from src.analytics.congestion_predictor import CongestionPredictor

app = FastAPI(title="Smart City Traffic API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

analyzer = TrafficAnalyzer()
predictor = CongestionPredictor()

@app.get("/traffic/live")
async def live_stats(): return analyzer.get_stats()

@app.get("/traffic/prediction")
async def prediction(): return {"predictions": predictor.predict_next()}

@app.get("/traffic/congestion")
async def congestion(): return {"is_congested": predictor.is_congested()}

@app.get("/health")
async def health(): return {"status": "healthy"}
