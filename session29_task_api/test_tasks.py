
import requests

BASE_URL = "http://127.0.0.1:8000/tasks"


# Test 1: GET all tasks
response = requests.get(BASE_URL)

assert response.status_code == 200
assert isinstance(response.json(), list)

print("Test 1 Passed: GET all tasks")


# Test 2: CREATE new task
new_task_data = {
    "title": "Complete Session 30 Assignment",
    "completed": False
}

response = requests.post(
    BASE_URL,
    json=new_task_data
)

assert response.status_code == 200

created_task = response.json()
task_id = created_task["id"]

assert created_task["title"] == new_task_data["title"]

print(f"Test 2 Passed: CREATE task {task_id}")


# Test 3: GET newly created task
response = requests.get(f"{BASE_URL}/{task_id}")

assert response.status_code == 200
assert response.json()["id"] == task_id

print("Test 3 Passed: GET single task")


# Test 4: UPDATE task
updated_data = {
    "title": "Session 30 Completed",
    "completed": True
}

response = requests.put(
    f"{BASE_URL}/{task_id}",
    json=updated_data
)

assert response.status_code == 200
assert response.json()["title"] == "Session 30 Completed"
assert response.json()["completed"] is True

print("Test 4 Passed: UPDATE task")


# Test 5: DELETE task
response = requests.delete(f"{BASE_URL}/{task_id}")

assert response.status_code == 200
assert response.json()["task"]["id"] == task_id

print("Test 5 Passed: DELETE task")


# Test 6: GET deleted task
response = requests.get(f"{BASE_URL}/{task_id}")

assert response.status_code == 404

assert response.json()["error"] == "Task Not Found"
assert response.json()["task_id"] == task_id

print("Test 6 Passed: Custom 404 handler for GET")


# Test 7: UPDATE non-existing task
response = requests.put(
    f"{BASE_URL}/99",
    json={
        "title": "Fake Task",
        "completed": True
    }
)

assert response.status_code == 404
assert response.json()["error"] == "Task Not Found"

print("Test 7 Passed: Custom 404 handler for PUT")


# Test 8: DELETE non-existing task
response = requests.delete(f"{BASE_URL}/99")

assert response.status_code == 404
assert response.json()["error"] == "Task Not Found"

print("Test 8 Passed: Custom 404 handler for DELETE")


print("\nAll 8 tests passed successfully!")
