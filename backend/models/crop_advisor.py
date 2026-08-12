from pydantic import BaseModel
from typing import Optional


class CropAdvisorRequest(BaseModel):
    farmer_id: int
    soil_type: str
    irrigation_type: str
    location: str
    season: str
    current_crop: Optional[str] = None


class CropRecommendation(BaseModel):
    crop: str
    suitability: int
    reason: str


class CropAdvisorResponse(BaseModel):
    farmer_id: int
    recommendations: list[CropRecommendation]