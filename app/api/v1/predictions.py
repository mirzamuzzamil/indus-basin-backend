from fastapi import APIRouter
from datetime import datetime, timedelta
import random

router = APIRouter()

@router.get("/flood")
async def get_flood_prediction():
    """7-day flood risk forecast for key stations."""
    stations = [
        {"id": 1, "name": "Sukkur Barrage", "lat": 27.6897, "lon": 68.8525},
        {"id": 2, "name": "Tarbela Dam",    "lat": 34.0874, "lon": 72.6189},
        {"id": 3, "name": "Guddu Barrage",  "lat": 28.4272, "lon": 69.7114},
    ]
    today = datetime.utcnow()
    results = []
    for s in stations:
        forecast = []
        prob = random.uniform(0.05, 0.6)
        for d in range(7):
            prob = min(1.0, prob + random.uniform(-0.08, 0.12))
            forecast.append({
                "date": (today + timedelta(days=d)).strftime("%Y-%m-%d"),
                "probability": round(max(0, prob), 2),
                "risk_level": "High" if prob > 0.6 else ("Medium" if prob > 0.35 else "Low")
            })
        results.append({**s, "forecast": forecast})
    return results


@router.get("/hybrid")
async def get_hybrid_prediction(station_id: int = 1):
    """Hybrid AI Flood Prediction (GNN + SVR implementation)."""
    # Import locally to avoid early loading errors in dev
    from app.ml.hybrid_engine import HybridFloodEngine
    engine = HybridFloodEngine()
    
    # Mock upstream context (In a real app, this would be fetched from DB)
    upstream_discharge = 4200.0 if station_id == 1 else 0.0 # From Guddu
    rainfall_mm = 12.5
    snow_melt_mm = 4.2
    
    res = engine.predict_node(station_id, upstream_discharge, rainfall_mm, snow_melt_mm)
    
    # Generate 5-day forecast based on the hybrid model
    forecast = []
    base_prob = 0.45 if res["predicted_discharge_cms"] > 4000 else 0.15
    today = datetime.utcnow()
    
    for d in range(5):
        forecast.append({
            "date": (today + timedelta(days=d)).strftime("%Y-%m-%d"),
            "probability": round(min(1.0, base_prob + random.uniform(-0.1, 0.2)), 2),
            "discharge_cms": round(res["predicted_discharge_cms"] * (1 + random.uniform(-0.05, 0.1)), 1)
        })
        
    return {
        **res,
        "lead_time_days": 5,
        "forecast": forecast
    }


@router.get("/simulate")
async def simulate_scenario(rainfall_increase_pct: float = 20.0):
    """Simulate what-if scenario: e.g. rainfall +20%."""
    base_discharge = 4500
    multiplier = 1 + (rainfall_increase_pct / 100)
    simulated = round(base_discharge * multiplier, 1)
    
    # Calculate downstream attenuation and lag
    guddu_impact = round(simulated * 0.85, 1)
    sukkur_impact = round(simulated * 0.78, 1)
    
    flood_risk = "High" if simulated > 6000 else ("Medium" if simulated > 5000 else "Low")
    
    return {
        "scenario": f"Rainfall increased by {rainfall_increase_pct}%",
        "tarbela_simulated_discharge_cms": simulated,
        "flood_risk": flood_risk,
        "impact_stations": [
            {"name": "Guddu Barrage", "discharge": guddu_impact, "risk": "High" if guddu_impact > 5500 else "Medium"},
            {"name": "Sukkur Barrage", "discharge": sukkur_impact, "risk": "High" if sukkur_impact > 5000 else "Medium"}
        ],
        "estimated_affected_area_km2": round(simulated * 0.45, 1),
        "downstream_peak_hours": round(12 + (rainfall_increase_pct * 0.3), 1),
    }

@router.get("/treaty-scenario")
async def simulate_treaty_scenario(upstream_storage_maf: float = 0.0):
    """Simulates transboundary flow impacts based on IWT context (2025 simulations)."""
    base_flow = 1200.0 # cms
    impact_factor = 0.08 # 8% reduction per MAF of upstream storage
    
    simulated_flow = base_flow * (1 - (upstream_storage_maf * impact_factor))
    
    return {
        "scenario_name": f"Upstream Infrastructure (+{upstream_storage_maf} MAF Storage)",
        "inflow_at_rim_station_cms": round(simulated_flow, 1),
        "reduction_pct": round(upstream_storage_maf * impact_factor * 100, 1),
        "treaty_compliance": "Normal" if upstream_storage_maf < 5.0 else "Action Required",
        "potential_dip_hours": 72,
        "impact_zone": "Western Rivers (Indus, Jhelum, Chenab)"
    }


@router.get("/water-allocation")
async def simulate_allocation(
    tarbela_outflow: float = 600.0,
    mangla_outflow: float = 400.0,
    diversion_pct: float = 10.0,
    wetland_restoration: bool = False
):
    """Simulates water allocation trade-offs (IWMI 2025 Inspired)."""
    # Mass balance simplified logic
    total_inflow = 1200.0 # Hypothetical live inflow
    total_outflow = tarbela_outflow + mangla_outflow
    
    # Impact of wetland restoration (NBS)
    nbs_bonus = 15 if wetland_restoration else 0
    nbs_efficiency_gain = 1.15 if wetland_restoration else 1.0
    
    storage_change = total_inflow - total_outflow
    
    # Agricultural impact
    irrigated_area_ha = (total_outflow * (diversion_pct / 100)) * 24.0 * nbs_efficiency_gain
    
    # Hydropower impact
    energy_mwh = (tarbela_outflow * 0.8) + (mangla_outflow * 0.6)
    
    # Sustainability Score
    score = 50 + (storage_change / 10) + nbs_bonus
    score = max(0, min(100, score))
    
    return {
        "storage_delta_cms": round(storage_change, 1),
        "storage_status": "Depleting" if storage_change < 0 else "Filling",
        "metrics": {
            "irrigation_support_ha": round(irrigated_area_ha, 0),
            "energy_generation_mwh": round(energy_mwh, 1),
            "downstream_flow_cms": round(total_outflow * (1 - diversion_pct/100), 1)
        },
        "sustainability_score": int(score)
    }


@router.get("/negotiate")
async def get_diplomatic_outcome(strategy: str = "COOPERATIVE", projection: str = "2050"):
    """Returns dynamic game-theory outcomes for treaty negotiations."""
    from app.ml.diplomatic_ai import DiplomaticEngine
    engine = DiplomaticEngine()
    return engine.solve_equilibrium(strategy, projection)


@router.get("/indus-score")
async def get_indus_score():
    """Indus Intelligence Score — composite health metric per zone."""
    return [
        {"zone": "Upper Indus (Gilgit-Baltistan)", "score": 82, "color": "green",  "water_avail": 9.2, "risk": "Low"},
        {"zone": "Tarbela–Attock",                 "score": 70, "color": "yellow", "water_avail": 7.1, "risk": "Medium"},
        {"zone": "Punjab Plains",                  "score": 65, "color": "yellow", "water_avail": 6.4, "risk": "Medium"},
        {"zone": "Sindh Delta",                    "score": 42, "color": "red",    "water_avail": 3.8, "risk": "High"},
    ]
