from pydantic import BaseModel, Field
from typing import List, Tuple

class RouteRequest(BaseModel):
    start: Tuple[float, float] = Field(..., description="Latitude, Longitude")
    end: Tuple[float, float] = Field(..., description="Latitude, Longitude")

class RouteResponse(BaseModel):
    route: dict
