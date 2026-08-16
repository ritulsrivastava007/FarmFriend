from pydantic import BaseModel
from typing import List


class DiseaseResponse(BaseModel):
    disease: str
    confidence: float
    severity: str
    symptoms: List[str]
    treatment: List[str]
    prevention: List[str]