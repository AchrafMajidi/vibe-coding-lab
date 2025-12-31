from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class SensorData(BaseModel):
    """Incoming sensor payload. Fields are optional so devices can send partial data."""
    temperature: Optional[float] = Field(None, description="Air temperature in °C")
    humidity: Optional[float] = Field(None, description="Relative humidity in %")
    soil_moisture: Optional[float] = Field(None, description="Soil moisture in %")
    ph: Optional[float] = Field(None, description="Soil pH")
    # Optional nutrient readings in parts-per-million (ppm)
    nitrogen: Optional[float] = Field(None, description="Nitrogen concentration in ppm")
    phosphorus: Optional[float] = Field(None, description="Phosphorus concentration in ppm")
    potassium: Optional[float] = Field(None, description="Potassium concentration in ppm")
    location: Optional[str] = Field(None, description="Optional sensor location identifier")


class SensorResponse(SensorData):
    """Stored record returned by the API. Adds id and timestamp."""
    id: int
    timestamp: datetime
