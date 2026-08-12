from fastapi import APIRouter, HTTPException

from models.crop_advisor import (
    CropAdvisorRequest,
    CropAdvisorResponse
)

from services.crop_advisor import get_crop_recommendations


router = APIRouter(
    prefix="/crop-advisor",
    tags=["Crop Advisor"]
)


VALID_SEASONS = {
    "Kharif",
    "Rabi",
    "Summer"
}


@router.post(
    "/recommend",
    response_model=CropAdvisorResponse
)
def recommend_crops(request: CropAdvisorRequest):

    if request.season not in VALID_SEASONS:
        raise HTTPException(
            status_code=400,
            detail=(
                "Invalid season. Choose from "
                "Kharif, Rabi or Summer."
            )
        )

    recommendations = get_crop_recommendations(
        soil_type=request.soil_type,
        irrigation_type=request.irrigation_type,
        season=request.season,
        current_crop=request.current_crop
    )

    if not recommendations:
        raise HTTPException(
            status_code=404,
            detail="No recommendations available for the given farm conditions."
        )

    return {
        "farmer_id": request.farmer_id,
        "recommendations": recommendations
    }