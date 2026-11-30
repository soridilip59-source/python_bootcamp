
from fastapi import APIRouter

router = APIRouter(
    prefix="/courses",
    tags=["Courses"]
)

courses = [
    {"id": 1, "name": "Python"},
    {"id": 2, "name": "JavaScript"},
    {"id": 3, "name": "SQL"}
]


@router.get("/")
def get_courses():
    return courses


@router.get("/{course_id}")
def get_course(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return course

    return {"message": "Course not found"}
