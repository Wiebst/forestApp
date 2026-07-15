import os
from dotenv import load_dotenv

load_dotenv()

class Settings():
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./app.db")
    app_name: str = os.getenv("APP_NAME", "ForestApp")
    medication_taking_frequency: int = int(os.getenv("MEDICATION_TAKING_FREQUENCY", "60"))
    round_time_value = int = int(os.getenv("ROUND_TIME_VALUE", "15"))
    day_start: str = os.getenv("DAY_START", "8:00")
    day_end: str = os.getenv("DAY_END", "22:00")

settings = Settings()