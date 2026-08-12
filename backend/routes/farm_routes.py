from fastapi import APIRouter, HTTPException

from models.farm import Farm, FarmResponse
from database.database import get_connection


router = APIRouter(
    prefix="/farms",
    tags=["Farms"]
)


@router.post("/", response_model=FarmResponse)
def create_farm(farm: Farm):

    connection = get_connection()

    farmer = connection.execute(
        "SELECT id FROM farmers WHERE id = ?",
        (farm.farmer_id,)
    ).fetchone()

    if farmer is None:
        connection.close()

        raise HTTPException(
            status_code=404,
            detail="Farmer not found"
        )

    cursor = connection.execute(
        """
        INSERT INTO farms
        (
            farmer_id,
            farm_name,
            location,
            area,
            soil_type,
            irrigation_type,
            primary_crop
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            farm.farmer_id,
            farm.farm_name,
            farm.location,
            farm.area,
            farm.soil_type,
            farm.irrigation_type,
            farm.primary_crop
        )
    )

    connection.commit()

    farm_id = cursor.lastrowid

    row = connection.execute(
        "SELECT * FROM farms WHERE id = ?",
        (farm_id,)
    ).fetchone()

    connection.close()

    return dict(row)


@router.get("/{farm_id}", response_model=FarmResponse)
def get_farm(farm_id: int):

    connection = get_connection()

    row = connection.execute(
        "SELECT * FROM farms WHERE id = ?",
        (farm_id,)
    ).fetchone()

    connection.close()

    if row is None:
        raise HTTPException(
            status_code=404,
            detail="Farm not found"
        )

    return dict(row)


@router.get("/farmer/{farmer_id}", response_model=list[FarmResponse])
def get_farmer_farms(farmer_id: int):

    connection = get_connection()

    rows = connection.execute(
        "SELECT * FROM farms WHERE farmer_id = ?",
        (farmer_id,)
    ).fetchall()

    connection.close()

    return [dict(row) for row in rows]