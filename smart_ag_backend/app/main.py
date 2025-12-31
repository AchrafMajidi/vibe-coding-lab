from fastapi import FastAPI, HTTPException
from typing import List
from .schemas import SensorData, SensorResponse
from .storage import storage, add_sensor
from .recommender import generate_recommendations

app = FastAPI(title="Smart Agriculture Backend Prototype")


@app.post("/sensors", response_model=SensorResponse)
def ingest_sensor(data: SensorData):
    """Ingest sensor data.

    Stores the provided sensor reading in in-memory storage and returns
    the stored record (with `id` and `timestamp`).
    """
    record = add_sensor(data)
    return record


@app.get("/sensors", response_model=List[SensorResponse])
def list_sensors(limit: int = 100):
    """Return recent sensor records (most recent first).

    Query params:
    - `limit`: max number of records to return (default 100)
    """
    return storage.get_all(limit)


@app.get("/recommendation")
def recommendation():
    """Return farming recommendations based on the latest sensor readings.

    Uses simple rule-based logic to suggest actions like irrigation, shading,
    or soil amendments depending on values like soil moisture, temperature, and pH.
    """
    latest = storage.get_latest()
    if not latest:
        raise HTTPException(status_code=404, detail="No sensor data available")

    # Generate human-readable recommendations (each contains a clear reason)
    recs = generate_recommendations(latest)

    # Return the latest reading as a plain dict alongside recommendations.
    # Serializing the Pydantic model ensures the payload is JSON-serializable.
    return {"latest": latest.dict(), "recommendations": recs}
