
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel


app = FastAPI(title="Session 30 - Custom Exceptions")


# 1. Custom Exception
class TaskNotFound(Exception):
    def __init__(self, task_id: int):
        self.task_id = task_id


# 2. Custom Exception Handler
@app.exception_handler(TaskNotFound)
async def task_not_found_handler(
    request: Request,
    exc: TaskNotFound
):
    return JSONResponse(
        status_code=404,
        content={
            "error": "Task Not Found",
            "message": f"Task with ID {exc.task_id} does not exist",
            "task_id": exc.task_id
        }
    )


# 3. Pydantic Model
class TaskUpdate(BaseModel):
    title: str
    completed: bool


# 4. Database (Temporary list)
tasks = [
    {
        "id": 1,
        "title": "Learn Python",
        "completed": True
    },
    {
        "id": 2,
        "title": "Learn FastAPI",
        "completed": False
    },
    {
        "id": 3,
        "title": "Build API Project",
        "completed": False
    }
]


# 5. Helper Function
def find_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    raise TaskNotFound(task_id)


# 6. GET All Tasks
@app.get("/tasks")
def get_tasks():
    return tasks


# 7. GET Single Task
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    return find_task(task_id)


# 8. CREATE Task
@app.post("/tasks")
def create_task(task: TaskUpdate):
    new_id = max(
        [task["id"] for task in tasks],
        default=0
    ) + 1

    new_task = {
        "id": new_id,
        "title": task.title,
        "completed": task.completed
    }

    tasks.append(new_task)

    return new_task


# 9. UPDATE Task
@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_data: TaskUpdate):
    task = find_task(task_id)

    task["title"] = updated_data.title
    task["completed"] = updated_data.completed

    return task


# 10. DELETE Task
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    task = find_task(task_id)

    tasks.remove(task)

    return {
        "message": "Task deleted successfully",
        "task": task
    }
