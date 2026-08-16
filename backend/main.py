from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database.database import initialize_database

from routes.farmer_routes import router as farmer_router
from routes.farm_routes import router as farm_router
from routes.crop_advisor_routes import router as crop_advisor_router
from routes.disease_routes import router as disease_router


initialize_database()


app = FastAPI(
    title="FarmFriend API",
    description="Backend API for the FarmFriend agricultural community platform.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(farmer_router)
app.include_router(farm_router)
app.include_router(crop_advisor_router)
app.include_router(disease_router)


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