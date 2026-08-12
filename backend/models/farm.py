from pydantic import BaseModel
from typing import Optional


class Farm(BaseModel):
    farmer_id: int
    farm_name: Optional[str] = None
    location: str
    area: float
    soil_type: Optional[str] = None
    irrigation_type: Optional[str] = None
    primary_crop: Optional[str] = None


class FarmResponse(Farm):
    id: int