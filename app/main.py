from fastapi import FastAPI
from app.routers.schedule import router as schedule_router
from app.database import create_tables

create_tables()

app = FastAPI(title="ForestApp")

app.include_router(schedule_router, prefix="/api/v1")

@app.get("/")
def root():
    return {"message": "ForestApp is running"}