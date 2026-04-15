import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI, HTTPException, Body
from pydantic import BaseModel
from execution.compute_safety_score import compute_route_safety
from execution.gemini_client import generate_safety_narrative, generate_smart_insight, chat_assistant
import random

app = FastAPI(title="SafeRoute API")

# Mocks
MOCK_SCORE_PROFILES = [
    {"score": 82, "traffic": 35, "incident": 28, "road": 9, "weather": 10},
    {"score": 64, "traffic": 25, "incident": 15, "road": 14, "weather": 10},
    {"score": 47, "traffic": 15, "incident": 12, "road": 10, "weather": 10}
]

class RouteRequest(BaseModel):
    origin: str
    destination: str
    mode: str
    priority: str
    time: str | None = None
    demo_mode: bool = False

@app.post("/api/analyze-route")
def analyze_route(req: RouteRequest):
    if req.demo_mode:
        # Return 3 mock routes
        routes = []
        for i, profile in enumerate(MOCK_SCORE_PROFILES):
            base_duration = 30
            traf_duration = int(30 * (40 / max(1, profile["traffic"])))
            res = compute_route_safety(
                route_id=f"demo-route-{i+1}",
                baseline_duration_mins=base_duration,
                traffic_duration_mins=traf_duration,
                weather_condition="Clear",
                route_segment_ids=[],
                incident_count_on_route=1 if profile["incident"] < 20 else 0
            ) # overriding with exact mock values logic to fit pitch
            res["score"] = profile["score"]
            res["sub_scores"]["traffic"] = profile["traffic"]
            res["sub_scores"]["incident"] = profile["incident"]
            res["sub_scores"]["road_quality"] = profile["road"]
            routes.append(res)
        return {"routes": routes}
    
    # Real logic placeholder
    return {"routes": []}

class NarrativeRequest(BaseModel):
    route_summary: str
    score: int
    demo_mode: bool = False

@app.post("/api/gemini/narrative")
def narrative(req: NarrativeRequest):
    res = generate_safety_narrative(req.route_summary, req.score, is_demo=req.demo_mode)
    return res

@app.post("/api/gemini/insight")
def insight(req: dict = Body(...)):
    demo = req.get("demo_mode", False)
    res = generate_smart_insight({}, is_demo=demo)
    return res

@app.post("/api/gemini/chat")
def chat(req: dict = Body(...)):
    demo = req.get("demo_mode", False)
    msg = req.get("message", "")
    res = chat_assistant(msg, {}, is_demo=demo)
    return res

@app.post("/api/incidents")
def report_incident(req: dict = Body(...)):
    # append to .tmp/bengaluru_incidents.json in a real scenario
    return {"status": "success", "message": "Incident reported."}
