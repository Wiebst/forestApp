from sqlalchemy.orm import Session
from app.models import Schedule
from app.schemas import CreateSchedule
from datetime import datetime
from app.utils.utils import calculate_current_schedule, calculate_current_schedule_times
from app.config import settings

def create_schedule(db: Session, schedule_data: CreateSchedule):
    db_schedule = Schedule(
        user_id = schedule_data.user_id,
        medication_name = schedule_data.medication_name,
        medication_taking_frequency = schedule_data.medication_taking_frequency,
        treatment_duration = schedule_data.treatment_duration,
        treatment_start_date = datetime.now() 
    )
    db.add(db_schedule)
    db.commit()
    db.refresh(db_schedule)
    return db_schedule

def get_user_schedules(db:Session, user_id: int):
    schedules = db.query(Schedule).filter(Schedule.user_id == user_id).all()
    return [schedule.id for schedule in schedules]

def get_user_schedule(db:Session, user_id: int, schedule_id: int):
    schedule = db.query(Schedule).filter(Schedule.id == schedule_id).first()

    if not schedule or schedule.user_id != user_id:
        return None

    medication_takings_times = calculate_current_schedule(schedule.medication_taking_frequency)

    return {
    "id": schedule.id,
    "medication_name": schedule.medication_name,
    "medication_taking_frequency": schedule.medication_taking_frequency,
    "treatment_duration": schedule.treatment_duration,
    "treatment_start_date": schedule.treatment_start_date,
    "schedule": medication_takings_times
}

def get_next_medications_takings(db:Session, user_id: int):
    schedules = db.query(Schedule).filter(Schedule.user_id == user_id).all()
    
    now = datetime.now()
    current_time = now.hour * 60 + now.minute
    end_time = current_time + settings.medication_taking_frequency 
    
    next_medications_takings = []
    
    for schedule in schedules:
        medications_takings_time = calculate_current_schedule_times(schedule.medication_taking_frequency)
        
        for i in medications_takings_time:
            if current_time <= i <= end_time:
                time_str = f"{i // 60:02d}:{i % 60:02d}"
                next_medications_takings.append((time_str, schedule.medication_name))
    
    next_medications_takings.sort()
    
    return [
        {"medication_name": name, "medication_taking_time": time_str}
        for time_str, name in next_medications_takings
    ]
