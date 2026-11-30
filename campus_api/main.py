
from fastapi import FastAPI

from routers import students, courses, events

app = FastAPI(
    title="Campus API",
    description="Students, Courses and Events API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"message": "Welcome to Campus API"}


app.include_router(students.router)
app.include_router(courses.router)
app.include_router(events.router)
