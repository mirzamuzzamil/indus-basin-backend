from fastapi import APIRouter

router = APIRouter()


@router.get("/rivers")
async def get_rivers():
    """Returns hardcoded GeoJSON for the 5 major rivers of the Indus Basin."""
    return {
        "type": "FeatureCollection",
        "features": [
            {
                "type": "Feature",
                "properties": {"name": "Indus", "type": "main"},
                "geometry": {
                    "type": "LineString",
                    "coordinates": [
                        [75.6, 36.3], [75.3, 35.9], [74.8, 35.5], [74.3, 35.2],
                        [73.5, 34.8], [72.8, 34.2], [72.3, 33.5], [71.8, 33.0],
                        [71.5, 32.5], [71.2, 32.0], [71.0, 31.5], [70.8, 31.0],
                        [70.5, 30.5], [70.2, 30.0], [69.8, 29.5], [69.5, 29.0],
                        [69.2, 28.5], [68.9, 28.0], [68.7, 27.5], [68.5, 27.0],
                        [68.2, 26.5], [67.8, 26.0], [67.5, 25.5], [67.3, 25.0],
                        [67.3, 24.5], [67.5, 24.0]
                    ]
                }
            },
            {
                "type": "Feature",
                "properties": {"name": "Jhelum", "type": "tributary"},
                "geometry": {
                    "type": "LineString",
                    "coordinates": [
                        [75.1, 34.4], [74.5, 34.2], [74.0, 33.8], [73.7, 33.4],
                        [73.5, 33.1], [73.2, 32.8], [72.8, 32.5], [72.5, 32.2],
                        [72.2, 31.8], [71.8, 31.5], [71.5, 31.2], [71.2, 31.0]
                    ]
                }
            },
            {
                "type": "Feature",
                "properties": {"name": "Chenab", "type": "tributary"},
                "geometry": {
                    "type": "LineString",
                    "coordinates": [
                        [76.2, 32.8], [75.6, 32.6], [75.0, 32.5], [74.5, 32.3],
                        [74.0, 32.0], [73.5, 31.7], [73.0, 31.5], [72.5, 31.3],
                        [72.0, 31.0], [71.5, 30.8], [71.2, 30.5], [71.0, 30.2]
                    ]
                }
            },
            {
                "type": "Feature",
                "properties": {"name": "Ravi", "type": "tributary"},
                "geometry": {
                    "type": "LineString",
                    "coordinates": [
                        [76.5, 32.2], [76.0, 32.0], [75.5, 31.7], [75.0, 31.5],
                        [74.5, 31.3], [74.0, 31.0], [73.5, 30.8], [73.0, 30.5],
                        [72.5, 30.2], [72.0, 30.0], [71.5, 29.8]
                    ]
                }
            },
            {
                "type": "Feature",
                "properties": {"name": "Sutlej", "type": "tributary"},
                "geometry": {
                    "type": "LineString",
                    "coordinates": [
                        [77.0, 31.5], [76.5, 31.3], [76.0, 31.0], [75.5, 30.8],
                        [75.0, 30.5], [74.5, 30.2], [74.0, 30.0], [73.5, 29.8],
                        [73.0, 29.5], [72.5, 29.2], [72.0, 29.0], [71.5, 28.8]
                    ]
                }
            }
        ]
    }


@router.get("/basins")
async def get_basins():
    """Returns hardcoded GeoJSON polygons for the Indus Basin regions."""
    return {
        "type": "FeatureCollection",
        "features": [
            {
                "type": "Feature",
                "properties": {"name": "Upper Indus Basin", "color": "#3b82f6"},
                "geometry": {
                    "type": "Polygon",
                    "coordinates": [[
                        [73.0, 36.5], [76.5, 36.5], [77.0, 35.0], [76.0, 33.5],
                        [74.0, 33.0], [72.5, 33.5], [72.0, 35.0], [73.0, 36.5]
                    ]]
                }
            },
            {
                "type": "Feature",
                "properties": {"name": "Middle Indus (Punjab Plains)", "color": "#f59e0b"},
                "geometry": {
                    "type": "Polygon",
                    "coordinates": [[
                        [72.5, 33.5], [74.0, 33.0], [76.0, 33.5], [77.0, 31.5],
                        [75.0, 29.5], [72.0, 29.0], [70.5, 30.0], [71.0, 31.5],
                        [72.5, 33.5]
                    ]]
                }
            },
            {
                "type": "Feature",
                "properties": {"name": "Lower Indus (Sindh Delta)", "color": "#ef4444"},
                "geometry": {
                    "type": "Polygon",
                    "coordinates": [[
                        [70.5, 30.0], [72.0, 29.0], [70.0, 27.0], [69.0, 25.5],
                        [67.0, 24.0], [66.5, 25.0], [67.0, 27.0], [68.5, 29.0],
                        [70.5, 30.0]
                    ]]
                }
            }
        ]
    }


@router.get("/infrastructure")
async def get_infrastructure():
    """Returns hardcoded GeoJSON points for major dams, barrages, and link canals."""
    return {
        "type": "FeatureCollection",
        "features": [
            {"type": "Feature", "properties": {"name": "TARBELA DAM"}, "geometry": {"type": "Point", "coordinates": [72.6189, 34.0874]}},
            {"type": "Feature", "properties": {"name": "MANGLA DAM"}, "geometry": {"type": "Point", "coordinates": [73.6450, 33.1481]}},
            {"type": "Feature", "properties": {"name": "SUKKUR BARRAGE"}, "geometry": {"type": "Point", "coordinates": [68.8525, 27.6897]}},
            {"type": "Feature", "properties": {"name": "GUDDU BARRAGE"}, "geometry": {"type": "Point", "coordinates": [69.7114, 28.4272]}},
            {"type": "Feature", "properties": {"name": "KOTRI BARRAGE"}, "geometry": {"type": "Point", "coordinates": [68.3500, 25.3700]}},
            {"type": "Feature", "properties": {"name": "DIAMER-BHASHA"}, "geometry": {"type": "Point", "coordinates": [73.6300, 35.5200]}},
            {"type": "Feature", "properties": {"name": "WARSAK DAM"}, "geometry": {"type": "Point", "coordinates": [71.3500, 34.1200]}},
            {"type": "Feature", "properties": {"name": "CHASHMA BARRAGE"}, "geometry": {"type": "Point", "coordinates": [71.3700, 32.4200]}},
        ]
    }


@router.get("/stations")
async def get_stations():
    return [
        {"id": 1, "name": "Sukkur Barrage", "lat": 27.6897, "lon": 68.8525, "type": "barrage"},
        {"id": 2, "name": "Tarbela Dam", "lat": 34.0874, "lon": 72.6189, "type": "dam"},
        {"id": 3, "name": "Mangla Dam", "lat": 33.1481, "lon": 73.6450, "type": "dam"},
        {"id": 4, "name": "Guddu Barrage", "lat": 28.4272, "lon": 69.7114, "type": "barrage"},
    ]
