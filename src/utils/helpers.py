"""
Utility functions for data generation
"""

import uuid
import random
from datetime import datetime, timedelta

def generate_uuid():
    """Generate UUID in Asana GID format"""
    return str(uuid.uuid4())

def random_date_between(start_date, end_date):
    """Generate random date between two dates"""
    if isinstance(start_date, datetime):
        start_date = start_date.date()
    if isinstance(end_date, datetime):
        end_date = end_date.date()
    
    time_between = end_date - start_date
    days_between = time_between.days
    random_days = random.randint(0, days_between)
    return start_date + timedelta(days=random_days)

def random_datetime_between(start_dt, end_dt):
    """Generate random datetime between two datetimes"""
    if not isinstance(start_dt, datetime):
        start_dt = datetime.combine(start_dt, datetime.min.time())
    if not isinstance(end_dt, datetime):
        end_dt = datetime.combine(end_dt, datetime.min.time())
    
    time_between = end_dt - start_dt
    seconds_between = time_between.total_seconds()
    random_seconds = random.randint(0, int(seconds_between))
    return start_dt + timedelta(seconds=random_seconds)

def weekday_date(date):
    """Ensure date falls on a weekday"""
    while date.weekday() >= 5:  # 5=Saturday, 6=Sunday
        date = date + timedelta(days=1)
    return date

def weighted_choice(choices, weights):
    """Make a weighted random choice"""
    return random.choices(choices, weights=weights, k=1)[0]

def distribute_with_bias(items, distribution):
    """
    Distribute items according to a distribution dict
    distribution = {'key1': 0.4, 'key2': 0.6}
    """
    result = []
    total = sum(distribution.values())
    for key, weight in distribution.items():
        count = int(len(items) * (weight / total))
        result.extend([key] * count)
    
    # Fill remaining with random choices
    while len(result) < len(items):
        result.append(random.choice(list(distribution.keys())))
    
    random.shuffle(result)
    return result[:len(items)]