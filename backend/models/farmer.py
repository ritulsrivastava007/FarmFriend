from pydantic import BaseModel
from typing import Optional


class Farmer(BaseModel):
    username: str
    name: str
    phone: str
    language: str = "English"
    location: Optional[str] = None
    farm_size: Optional[float] = None
    primary_crop: Optional[str] = None


class FarmerResponse(Farmer):
    id: int