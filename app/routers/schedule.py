from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.schemas import CreateSchedule, ScheduleResponse, ScheduleIdResponse, NextTakingResponse
from app.services import (
    create_schedule,
    get_user_schedules,
    get_user_schedule,
    get_next_medications_takings
)

router = APIRouter()

@router.post("/schedule", response_model=ScheduleIdResponse)
def create_schedule_endpoint(
    schedule_data: CreateSchedule,
    db: Session = Depends(get_db)
):
    created = create_schedule(db, schedule_data)
    return {"id": created.id}


@router.get("/schedules", response_model=List[int])
def get_schedules_endpoint(
    user_id: int = Query(..., description="ID пользователя"),
    db: Session = Depends(get_db)
):
    schedules = get_user_schedules(db, user_id)
    return schedules


@router.get("/schedule", response_model=ScheduleResponse)
def get_schedule_endpoint(
    user_id: int = Query(..., description="ID пользователя"),
    schedule_id: int = Query(..., description="ID расписания"),
    db: Session = Depends(get_db)
):
    schedule = get_user_schedule(db, user_id, schedule_id)
    if not schedule:
        raise HTTPException(status_code=404, detail="Schedule not found")
    return schedule


@router.get("/next_takings", response_model=List[NextTakingResponse])
def get_next_takings_endpoint(
    user_id: int = Query(..., description="ID пользователя"),
    db: Session = Depends(get_db)
):
    takings = get_next_medications_takings(db, user_id)
    return takings