import os
import shutil
import tempfile

from fastapi import APIRouter, File, HTTPException, UploadFile

from models.disease import DiseaseResponse
from services.disease_service import analyze_crop_image


router = APIRouter(
    prefix="/disease",
    tags=["Disease Detection"]
)


@router.post(
    "/analyze",
    response_model=DiseaseResponse
)
async def analyze_disease(
    image: UploadFile = File(...)
):

    if not image.content_type or not image.content_type.startswith("image/"):
        raise HTTPException(
            status_code=400,
            detail="Please upload a valid image file."
        )

    temp_path = None

    try:
        suffix = os.path.splitext(image.filename or "")[1]

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=suffix
        ) as temp_file:

            shutil.copyfileobj(
                image.file,
                temp_file
            )

            temp_path = temp_file.name

        result = analyze_crop_image(temp_path)

        return result

    finally:
        await image.close()

        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)