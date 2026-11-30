
import requests

BASE_URL = "http://127.0.0.1:8000/events"

# Test 1: Get all events
response = requests.get(BASE_URL)
assert len(response.json()) == 4
print("Test 1 Passed: All 4 events")


# Test 2: Monday
response = requests.get(f"{BASE_URL}/Monday")
assert len(response.json()) == 2
print("Test 2 Passed: Monday has 2 events")


# Test 3: lowercase monday
response = requests.get(f"{BASE_URL}/monday")
assert len(response.json()) == 2
print("Test 3 Passed: lowercase monday")


# Test 4: uppercase MONDAY
response = requests.get(f"{BASE_URL}/MONDAY")
assert len(response.json()) == 2
print("Test 4 Passed: uppercase MONDAY")


# Test 5: Wednesday
response = requests.get(f"{BASE_URL}/Wednesday")
assert response.json()[0]["name"] == "SQL Workshop"
print("Test 5 Passed: SQL Workshop")


# Test 6: Friday
response = requests.get(f"{BASE_URL}/Friday")
assert response.json()[0]["name"] == "API Demo"
print("Test 6 Passed: API Demo")


# Test 7: Sunday
response = requests.get(f"{BASE_URL}/Sunday")
assert response.json() == []
print("Test 7 Passed: Sunday returns empty list")


print("\nAll 7 tests passed successfully!")
