from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Schedule(Base) :
    __tablename__ = "schedules"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, nullable=False)
    medication_name = Column(String, nullable=False)
    medication_taking_frequency = Column(Integer, nullable=False) # в минутах
    treatment_duration = Column(Integer, nullable=True) # в днях, NULL = постоянный прием
    treatment_start_date = Column(DateTime, nullable=False)
