-- Enable PostGIS extension
CREATE EXTENSION IF NOT EXISTS postgis;

-- Core geospatial tables
CREATE TABLE river_network (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    type VARCHAR(50), -- main, tributary, canal
    geom GEOMETRY(MultiLineString, 4326)
);

CREATE TABLE basins (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    geom GEOMETRY(Polygon, 4326)
);

-- Time-series data
CREATE TABLE hydrology_stations (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    location GEOMETRY(Point, 4326)
);

CREATE TABLE discharge_data (
    station_id INTEGER REFERENCES hydrology_stations(id),
    timestamp TIMESTAMP,
    discharge_cms FLOAT, -- cubic meters per second
    water_level_m FLOAT,
    PRIMARY KEY (station_id, timestamp)
);

CREATE TABLE weather_records (
    location GEOMETRY(Point, 4326),
    timestamp TIMESTAMP,
    rainfall_mm FLOAT,
    temperature_c FLOAT,
    PRIMARY KEY (location, timestamp)
);

-- Derived/Predicted data
CREATE TABLE flood_polygons (
    id SERIAL PRIMARY KEY,
    timestamp TIMESTAMP,
    probability FLOAT,
    geom GEOMETRY(MultiPolygon, 4326)
);

-- Indices for performance
CREATE INDEX idx_river_geom ON river_network USING GIST(geom);
CREATE INDEX idx_basin_geom ON basins USING GIST(geom);
CREATE INDEX idx_station_geom ON hydrology_stations USING GIST(location);
CREATE INDEX idx_flood_geom ON flood_polygons USING GIST(geom);
