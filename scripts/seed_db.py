import json
import os
import asyncio
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy import text

DATABASE_URL = "postgresql+asyncpg://api_user:password123@localhost/indus_basin_db"

async def init_db():
    print("Connecting to database...")
    engine = create_async_engine(DATABASE_URL, echo=False)
    
    async with engine.begin() as conn:
        print("Creating tables...")
        # Make sure postgis is enabled
        await conn.execute(text("CREATE EXTENSION IF NOT EXISTS postgis;"))
        
        pass

        print("Ingesting Rivers...")
        with open("app/data/rivers.json") as f:
            rivers_data = json.load(f)
            for feature in rivers_data['features']:
                geom_json = json.dumps(feature['geometry'])
                await conn.execute(text("""
                    INSERT INTO river_network (name, type, geom)
                    VALUES (:name, :type, ST_GeomFromGeoJSON(:geom))
                """), {"name": feature['properties']['name'], "type": "main", "geom": geom_json})

        print("Ingesting Basins...")
        with open("app/data/basins.json") as f:
            basins_data = json.load(f)
            for feature in basins_data['features']:
                geom_json = json.dumps(feature['geometry'])
                await conn.execute(text("""
                    INSERT INTO basins (name, geom)
                    VALUES (:name, ST_GeomFromGeoJSON(:geom))
                """), {"name": feature['properties']['name'], "geom": geom_json})

        print("Ingesting Infrastructure...")
        with open("app/data/infrastructure.json") as f:
            infra_data = json.load(f)
            for feature in infra_data['features']:
                geom_json = json.dumps(feature['geometry'])
                await conn.execute(text("""
                    INSERT INTO hydrology_stations (name, location)
                    VALUES (:name, ST_GeomFromGeoJSON(:geom))
                """), {"name": feature['properties']['name'], "geom": geom_json})

    print("Data ingestion complete!")
    await engine.dispose()

if __name__ == "__main__":
    asyncio.run(init_db())
