from fastapi import APIRouter
from datetime import datetime, timedelta
import random

router = APIRouter()

@router.get("/live")
async def get_live_data():
    return [
        {"station_id": 1, "name": "Sukkur Barrage", "discharge_cms": 1500, "water_level_m": 12.5, "status": "normal"},
        {"station_id": 2, "name": "Tarbela Dam",    "discharge_cms": 4500, "water_level_m": 470.2, "status": "high"},
        {"station_id": 3, "name": "Mangla Dam",     "discharge_cms": 2800, "water_level_m": 310.4, "status": "normal"},
        {"station_id": 4, "name": "Guddu Barrage",  "discharge_cms": 1800, "water_level_m": 98.6,  "status": "normal"},
    ]


@router.get("/history/{station_id}")
async def get_history(station_id: int, days: int = 30):
    """Return simulated historical discharge for a station."""
    today = datetime.utcnow()
    base = {1: 1400, 2: 4200, 3: 2600, 4: 1700}.get(station_id, 1500)
    records = []
    val = float(base)
    for d in range(days, 0, -1):
        val = max(100, val + random.uniform(-200, 250))
        records.append({
            "date": (today - timedelta(days=d)).strftime("%Y-%m-%d"),
            "discharge_cms": round(val, 1),
            "rainfall_mm": round(random.uniform(0, 15), 1),
        })
    return {"station_id": station_id, "records": records}


@router.get("/kpi/summary")
async def get_kpi_summary():
    return {
        "total_storage_maf":  11.2,
        "flood_alerts":       2,
        "basin_health_score": 85,
        "active_stations":    42,
        "avg_rainfall_mm":    4.6,
        "avg_temp_c":         28.4,
    }


@router.get("/cryosphere")
async def get_cryosphere_data():
    """Returns Himalayan cryosphere health metrics (POSTECH 2025 research-led)."""
    return {
        "observation_date": datetime.utcnow().strftime("%Y-%m-%d"),
        "regions": [
            {
                "name": "Karakoram Range",
                "snow_cover_pct": 68.4,
                "glacier_melt_rate_mm_day": 4.2,
                "risk_level": "Medium",
                "trend": "Increasing"
            },
            {
                "name": "Hindu Kush",
                "snow_cover_pct": 52.1,
                "glacier_melt_rate_mm_day": 7.8,
                "risk_level": "High",
                "trend": "Stable"
            },
            {
                "name": "Upper Indus Basin",
                "snow_cover_pct": 74.2,
                "glacier_melt_rate_mm_day": 2.1,
                "risk_level": "Low",
                "trend": "Decreasing"
            }
        ],
        "overall_melt_risk_index": 62, # 0-100 scale
        "super_flood_probability": 0.15 # 15% chance based on 15-year cycle research
    }


@router.get("/groundwater")
async def get_groundwater_data():
    """Returns Groundwater depletion/stress indicators (GRACE-FO inspired)."""
    return [
        {
            "region": "Punjab Plains",
            "depletion_rate_mm_year": -15.4,
            "stress_level": "Critical",
            "recharge_pct": 12,
            "status_color": "#ef4444"
        },
        {
            "region": "Sindh Lower Indus",
            "depletion_rate_mm_year": -8.2,
            "stress_level": "High",
            "recharge_pct": 45,
            "status_color": "#f97316"
        },
        {
            "region": "Khyber Pakhtunkhwa",
            "depletion_rate_mm_year": -2.1,
            "stress_level": "Moderate",
            "recharge_pct": 78,
            "status_color": "#eab308"
        },
        {
            "region": "Balochistan Basin",
            "depletion_rate_mm_year": -12.5,
            "stress_level": "Critical",
            "recharge_pct": 5,
            "status_color": "#ef4444"
        }
    ]


@router.get("/drought-forecast")
async def get_drought_forecast():
    """Returns AI-driven drought forecasting based on SPEI (2025/2026 research)."""
    return {
        "index": "SPEI-3",
        "period": "Rabi Season 2026",
        "regions": [
            {
                "name": "Cholistan Desert",
                "spei_value": -2.1,
                "severity": "Extreme",
                "risk_probability": 0.85
            },
            {
                "name": "Upper Sindh",
                "spei_value": -1.4,
                "severity": "Moderate",
                "risk_probability": 0.45
            },
            {
                "name": "Central Punjab",
                "spei_value": 0.2,
                "severity": "Normal",
                "risk_probability": 0.12
            }
        ]
    }


@router.get("/dam-safety")
async def get_dam_safety():
    """Returns InSAR-based structural health monitoring (millimeter-scale)."""
    return [
        {
            "dam": "Tarbela",
            "displacement_mm": -2.4,
            "velocity_mm_year": -3.1,
            "status": "Stable",
            "last_scan": datetime.utcnow().isoformat()
        },
        {
            "dam": "Mangla",
            "displacement_mm": 1.1,
            "velocity_mm_year": 0.5,
            "status": "Nominal",
            "last_scan": datetime.utcnow().isoformat()
        },
        {
            "dam": "Diamer-Bhasha (Under Const.)",
            "displacement_mm": 12.5,
            "velocity_mm_year": 18.2,
            "status": "Monitoring",
            "last_scan": datetime.utcnow().isoformat()
        }
    ]


@router.get("/carbon-sequestration")
async def get_carbon_data():
    """Returns carbon offset potential of restored Living Indus wetlands."""
    return {
        "total_managed_area_ha": 45000,
        "active_projects": [
            {
                "name": "Keti Bandar Mangroves",
                "co2_offset_tons_year": 12400,
                "biodiversity_index": 0.82
            },
            {
                "name": "Taunsa Barrage Wetlands",
                "co2_offset_tons_year": 4500,
                "biodiversity_index": 0.75
            },
            {
                "name": "Manchar Restoration Zone",
                "co2_offset_tons_year": 8200,
                "biodiversity_index": 0.68
            }
        ],
        "cumulative_offset_mt_co2": 0.24
    }


@router.get("/himalayan-pulse")
async def get_himalayan_pulse():
    """Returns simulated acoustic stress indices for melting glaciers (2025/2026 research)."""
    return {
        "sensor_network": "Karakoram-Acoustic-Mesh-V1",
        "monitoring_stations": [
            {
                "glacier": "Siachen",
                "acoustic_stress_db": 74.5,
                "melt_signature": "Intense Cavitation",
                "risk_level": "High"
            },
            {
                "glacier": "Baltoro",
                "acoustic_stress_db": 58.2,
                "melt_signature": "Steady Basal Slip",
                "risk_level": "Moderate"
            },
            {
                "glacier": "Batura",
                "acoustic_stress_db": 42.1,
                "melt_signature": "Surface Runoff Only",
                "risk_level": "Low"
            }
        ],
        "thermal_anomaly_pct": 12.4
    }


@router.get("/virtual-water")
async def get_virtual_water():
    """Returns virtual water export data for agricultural commodities (Hydro-Economic Nexus)."""
    return {
        "period": "Annual Projection 2026",
        "total_export_maf": 18.5,
        "commodities": [
            {
                "name": "Basmati Rice",
                "virtual_water_m3_per_kg": 2450,
                "total_export_embedded_maf": 8.2,
                "economic_value_usd_per_m3": 0.45,
                "stress_impact": "High"
            },
            {
                "name": "Long Staple Cotton",
                "virtual_water_m3_per_kg": 1800,
                "total_export_embedded_maf": 6.4,
                "economic_value_usd_per_m3": 0.38,
                "stress_impact": "Medium"
            },
            {
                "name": "Sugarcane Products",
                "virtual_water_m3_per_kg": 1200,
                "total_export_embedded_maf": 3.9,
                "economic_value_usd_per_m3": 0.22,
                "stress_impact": "Critical"
            }
        ],
        "policy_recommendation": "Transition to low-delta high-value crops in Upper Sindh."
    }


@router.get("/blue-bonds")
async def get_blue_bonds():
    """Returns simulated Blue Bond yields and climate finance ROI (2050 Vision)."""
    return {
        "portfolio": "Indus-Resilience-Fund-2050",
        "total_capital_deployed_billion_usd": 4.2,
        "active_bonds": [
            {
                "project": "Mangrove Delta Restoration",
                "yield_pct": 7.4,
                "carbon_credit_value_usd_m": 12.5,
                "flood_damage_avoided_usd_m": 45.2,
                "risk_rating": "AA"
            },
            {
                "project": "Karakoram Glacial Buffer",
                "yield_pct": 6.8,
                "carbon_credit_value_usd_m": 0.0,
                "flood_damage_avoided_usd_m": 120.4,
                "risk_rating": "A"
            },
            {
                "project": "Smart-Irrigation Retrofit",
                "yield_pct": 8.2,
                "carbon_credit_value_usd_m": 5.4,
                "flood_damage_avoided_usd_m": 18.2,
                "risk_rating": "AAA"
            }
        ],
        "summary": "Total ROI inclusive of ecosystem services estimated at 12.4%."
    }


@router.get("/citizen-science")
async def get_citizen_science():
    """Returns crowd-sourced (VGI) reports from the basin for local-level ground-truthing."""
    return {
        "active_users": 12450,
        "recent_reports": [
            {
                "id": "VGI-998",
                "location": "Upper Swat",
                "type": "Erosion Alert",
                "intensity": "Critical",
                "verified": True,
                "description": "Local community reports unusual bank erosion near Kalam bridge."
            },
            {
                "id": "VGI-999",
                "location": "Larkana",
                "type": "Water Theft",
                "intensity": "Medium",
                "verified": False,
                "description": "Report of unauthorized canal breach near minor distributary 4A."
            },
            {
                "id": "VGI-1000",
                "location": "Shimshal",
                "type": "Glacial Lake Surge",
                "intensity": "High",
                "verified": True,
                "description": "Shepherds reports rapid water level rise in seasonal glacial pond."
            }
        ]
    }


@router.get("/water-quality")
async def get_water_quality():
    """Returns remote sensing water quality indices (2025 research)."""
    return [
        {
            "location": "Indus Delta (Keti Bandar)",
            "turbidity_ntu": 42.5,
            "chlorophyll_a_mg_m3": 8.4,
            "ndti": 0.15,
            "status": "Eutrophic"
        },
        {
            "location": "Manchar Lake",
            "turbidity_ntu": 120.2,
            "chlorophyll_a_mg_m3": 25.1,
            "ndti": 0.42,
            "status": "Hypereutrophic"
        },
        {
            "location": "Kotri Downstream",
            "turbidity_ntu": 15.4,
            "chlorophyll_a_mg_m3": 2.1,
            "ndti": 0.05,
            "status": "Mesotrophic"
        }
    ]


@router.get("/sedimentation")
async def get_sedimentation_data():
    """Returns riverbed sedimentation risks (2025 morphological study)."""
    return [
        {
            "reach": "Sukkur to Kotri",
            "deposition_mt_year": 4.3,
            "capacity_loss_pct": 17.75,
            "risk_level": "High",
            "trend": "Increasing"
        },
        {
            "reach": "Tarbela Reservoir",
            "deposition_mt_year": 1.2,
            "capacity_loss_pct": 34.2,
            "risk_level": "Critical",
            "trend": "Stable"
        },
        {
            "reach": "Guddu to Sukkur",
            "deposition_mt_year": 0.8,
            "capacity_loss_pct": 5.4,
            "risk_level": "Low",
            "trend": "Decreasing"
        }
    ]


@router.get("/irrigation-demand")
async def get_irrigation_demand():
    """Returns AI-driven irrigation demand forecasting (IWMI 2025)."""
    return {
        "status": "active",
        "forecast_period": "7-Day",
        "regions": [
            {
                "name": "Punjab Canal Command",
                "demand_cms": 850,
                "soil_moisture_pct": 12,
                "recommendation": "High Priority Irrigation"
            },
            {
                "name": "Sindh Rice Belt",
                "demand_cms": 420,
                "soil_moisture_pct": 45,
                "recommendation": "Normal Schedule"
            },
            {
                "name": "KP Fruit Orchards",
                "demand_cms": 120,
                "soil_moisture_pct": 68,
                "recommendation": "Deferred Irrigation"
            }
        ],
        "system_health": "Optimal"
    }
