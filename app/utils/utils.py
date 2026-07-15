from app.config import settings

def ceil_to_nearest(value: int, base: int) -> int:
    return ((value + base - 1) // base) * base

def calculate_current_schedule_times(medication_taking_frequency: int):
    start_hours, start_minutes = map(int, settings.day_start.split(':'))
    end_hours, end_minutes = map(int, settings.day_end.split(':'))

    start_time = start_hours * 60 + start_minutes
    end_time = end_hours * 60 + end_minutes
    
    medications_takings_times = []
    current_time = start_time
    while current_time <= end_time:
        rounded_time = ceil_to_nearest(current_time, settings.round_time_value)
        if rounded_time <= end_time:
            medications_takings_times.append(rounded_time)
        current_time += medication_taking_frequency
    
    return medications_takings_times

def calculate_current_schedule(medication_taking_frequency: int):
    medications_takings_times = calculate_current_schedule_times(medication_taking_frequency)
    return [f"{time // 60:02d}:{time % 60:02d}" for time in medications_takings_times]