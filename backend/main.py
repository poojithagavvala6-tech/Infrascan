from fastapi import FastAPI

from backend.database.connection import Base, engine
from backend.models.inspection import Inspection
from backend.inspection_routes import router as inspection_router
from backend.report_routes import router as report_router

app = FastAPI(title="InfraScan API")

# Create database tables
Base.metadata.create_all(bind=engine)

# Register report routes
app.include_router(report_router)

# Register inspection routes
app.include_router(inspection_router)
app.include_router(report_router)


@app.get("/")
def home():
    return {"message": "InfraScan backend is running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}

    