
from fastapi import APIRouter

router = APIRouter(
    prefix="/events",
    tags=["Events"]
)

events = [
    {"name": "Welcome Day", "day": "Monday"},
    {"name": "SQL Workshop", "day": "Wednesday"},
    {"name": "API Demo", "day": "Friday"},
    {"name": "Quiz", "day": "Monday"}
]


# Get all events
@router.get("/")
def get_events():
    return events


# Get events by day
@router.get("/{day}")
def get_events_by_day(day: str):
    filtered_events = []

    for event in events:
        if event["day"].lower() == day.lower():
            filtered_events.append(event)

    return filtered_events
