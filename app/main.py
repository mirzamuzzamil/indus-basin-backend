from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Indus Basin Digital Twin API",
    description="Geospatial API for water management and flood prediction in the Indus Basin.",
    version="1.0.0"
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Welcome to the Indus Basin Digital Twin API"}

@app.get("/api/v1/health")
async def health_check():
    return {"status": "healthy"}

# Placeholder for future routes
from app.api.v1 import map, hydrology, predictions, ai

app.include_router(map.router,         prefix="/api/v1/map",         tags=["Map"])
app.include_router(hydrology.router,   prefix="/api/v1/hydrology",   tags=["Hydrology"])
app.include_router(predictions.router, prefix="/api/v1/predictions", tags=["Predictions"])
app.include_router(ai.router,          prefix="/api/v1/ai",          tags=["AI"])

