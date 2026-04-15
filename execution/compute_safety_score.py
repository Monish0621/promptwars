import json
import os

def load_json(filepath):
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            return json.load(f)
    return []

def compute_route_safety(route_id, baseline_duration_mins, traffic_duration_mins, weather_condition="Clear", route_segment_ids=[], incident_count_on_route=0):
    # Rule 1: Traffic Density
    traffic_score = max(0, min(40, (baseline_duration_mins / max(1, traffic_duration_mins)) * 40))
    
    # Rule 2: Incident Penalty
    incident_penalty = min(30, incident_count_on_route * 15)  # Mock 15 pts per incident
    incident_score = max(0, 30 - incident_penalty)
    
    # Rule 3: Road Quality
    road_score = 15
    roads = load_json(".tmp/bengaluru_roads.json")
    for segment in route_segment_ids:
        # Mock logic: penalize slightly for matching segments
        road_score -= 2
    road_score = max(0, road_score)
    
    # Rule 4: Weather Risk
    weather_score = 15
    if weather_condition == "Heavy Rain":
        weather_score = 5
    elif weather_condition == "Light Rain":
        weather_score = 10
    elif weather_condition == "Low Visibility":
        weather_score = 7
        
    total_score = traffic_score + incident_score + road_score + weather_score
    
    tags = []
    if traffic_duration_mins <= baseline_duration_mins * 1.1: tags.append("Fastest")
    if incident_count_on_route > 0: tags.append("Accident Ahead")
    if weather_condition == "Heavy Rain": tags.append("Waterlogging")
    if not tags: tags.append("Balanced")
    
    return {
        "route_id": route_id,
        "score": round(total_score),
        "sub_scores": {
            "traffic": round(traffic_score),
            "incident": round(incident_score),
            "road_quality": round(road_score),
            "weather": round(weather_score)
        },
        "tags": tags
    }

# Mock execution test
if __name__ == "__main__":
    print(compute_route_safety("test-route", 45, 60, "Heavy Rain", [], 1))
