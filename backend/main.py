from fastapi import FastAPI

from database.database import initialize_database

from routes.farmer_routes import router as farmer_router
from routes.farm_routes import router as farm_router
from routes.crop_advisor_routes import router as crop_advisor_router

initialize_database()


app = FastAPI(
    title="FarmFriend API",
    description="Backend API for the FarmFriend agricultural community platform.",
    version="1.0.0"
)


app.include_router(farmer_router)
app.include_router(farm_router)
app.include_router(crop_advisor_router)


@app.get("/")
def root():
    return {
        "message": "Welcome to FarmFriend API 🌱",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }