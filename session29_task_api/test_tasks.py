
import requests

BASE_URL = "http://127.0.0.1:8000/tasks"


# Test 1: GET task 2
response = requests.get(f"{BASE_URL}/2")

print("Status code:", response.status_code)
print("Response:", response.text)

assert response.status_code == 200
assert response.json()["id"] == 2

print("Test 1 Passed: GET task 2")


# Test 2: PUT task 2
updated_data = {
    "title": "Complete Session 29 Assignment",
    "completed": True
}

response = requests.put(
    f"{BASE_URL}/2",
    json=updated_data
)

assert response.status_code == 200
assert response.json()["title"] == "Complete Session 29 Assignment"
assert response.json()["completed"] is True

print("Test 2 Passed: PUT task 2")


# Test 3: DELETE task 2
response = requests.delete(f"{BASE_URL}/2")

assert response.status_code == 200
assert response.json()["task"]["id"] == 2

print("Test 3 Passed: DELETE task 2")


# Test 4: GET task 2 again
response = requests.get(f"{BASE_URL}/2")

assert response.status_code == 404

print("Test 4 Passed: Task 2 returns 404 after deletion")


# Test 5: PUT task 99
response = requests.put(
    f"{BASE_URL}/99",
    json={
        "title": "Fake Task",
        "completed": True
    }
)

assert response.status_code == 404

print("Test 5 Passed: PUT task 99 returns 404")


# Test 6: DELETE task 99
response = requests.delete(f"{BASE_URL}/99")

assert response.status_code == 404

print("Test 6 Passed: DELETE task 99 returns 404")


print("\nAll tests passed successfully!")
