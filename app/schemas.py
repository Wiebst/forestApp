from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from typing import List

class CreateSchedule(BaseModel):
    user_id: int
    medication_name: str
    medication_taking_frequency: int
    treatment_duration: Optional[int] = None

class ScheduleIdResponse(BaseModel):
    id: int

class ScheduleResponse(BaseModel):
    id: int
    medication_name: str
    medication_taking_frequency: int
    treatment_duration: Optional[int] = None
    treatment_start_date: datetime
    schedule: List[str]

class NextTakingResponse(BaseModel):
    medication_name: str
    medication_taking_time: str