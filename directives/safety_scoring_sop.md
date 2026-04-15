# Safety Scoring System SOP

## Objective
Calculate a normalized composite "Safety Score" (0-100) for unassisted commuter routes in Bengaluru, India.

## Inputs
1. **Google Maps Directions Data**: Driving duration, traffic models, distance.
2. **OpenWeatherMap Data**: Current conditions (Rain, Visibility, Alerts).
3. **Hyperlocal Incident Data**: JSON records from `.tmp/bengaluru_incidents.json`.
4. **Road Quality Map**: `.tmp/bengaluru_roads.json` matching segment bounds.

## Output Schema
```json
{
  "route_id": "string",
  "score": 85,
  "sub_scores": {
    "traffic": 35,
    "incident": 28,
    "road_quality": 12,
    "weather": 10
  },
  "tags": ["Fastest", "Accident Ahead", "Waterlogging"]
}
```

## Calculation Rules (Max 100)

1. **Traffic Density Index (Max 40 points)**
   - Formula: `(baseline_duration / traffic_duration) * 40`
   - If traffic duration is 1.5x baseline, score is `(1 / 1.5) * 40 = 26.6`

2. **Incident Penalty (Max 30 points)**
   - Base = 30.
   - For every active incident within 500m of a route polyline:
     - Accident: -15
     - Flooding/Waterlogging: -20
     - Pothole cluster: -5
     - Roadblock: -10
     - Protest: -15
   - Min score = 0.

3. **Road Quality (Max 15 points)**
   - Base = 15.
   - Highway / ORR / Elevated Tollway: +0
   - Major Arterial (e.g. Hosur Road without construction): -2
   - Secondary roads with mapped construction (e.g. Metro work zones): -7

4. **Weather Risk (Max 15 points)**
   - Base = 15.
   - Heavy Rain: -10
   - Light Rain: -5
   - Low Visibility (Fog): -8

## Edge Cases
- Missing weather data defaults to 10 points.
- If route is blocked completely, final Safety Score forces itself to maximum 10.
