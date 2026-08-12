from fastapi import APIRouter, HTTPException

from models.farmer import Farmer, FarmerResponse
from database.database import get_connection


router = APIRouter(
    prefix="/farmers",
    tags=["Farmers"]
)


@router.post("/", response_model=FarmerResponse)
def create_farmer(farmer: Farmer):

    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            INSERT INTO farmers
            (username, name, phone, language, location, farm_size, primary_crop)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                farmer.username,
                farmer.name,
                farmer.phone,
                farmer.language,
                farmer.location,
                farmer.farm_size,
                farmer.primary_crop
            )
        )

        connection.commit()

        farmer_id = cursor.lastrowid

        row = connection.execute(
            "SELECT * FROM farmers WHERE id = ?",
            (farmer_id,)
        ).fetchone()

        return dict(row)

    except Exception:
        connection.rollback()

        raise HTTPException(
            status_code=400,
            detail="Username already exists or invalid farmer data"
        )

    finally:
        connection.close()


@router.get("/{farmer_id}", response_model=FarmerResponse)
def get_farmer(farmer_id: int):

    connection = get_connection()

    row = connection.execute(
        "SELECT * FROM farmers WHERE id = ?",
        (farmer_id,)
    ).fetchone()

    connection.close()

    if row is None:
        raise HTTPException(
            status_code=404,
            detail="Farmer not found"
        )

    return dict(row)