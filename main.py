import csv
import json
import os
import requests
from dotenv import load_dotenv

# 1. Load environment variables from .env
load_dotenv()
api_key = os.getenv("API_KEY")
if not api_key:
    print("Warning: API_KEY not found in .env file.")

# 2. Read employees.csv with csv.DictReader and write employees.json & high_earners.csv
employees = []
high_earners = []

with open("employees.csv", mode="r", newline="", encoding="utf-8") as infile:
    reader = csv.DictReader(infile)
    for row in reader:
        # Convert numeric fields for clean JSON output and comparison
        row["id"] = int(row["id"])
        row["salary"] = int(row["salary"])
        employees.append(row)

        if row["salary"] > 50000:
            high_earners.append(row)

# Write all employees to employees.json
with open("employees.json", mode="w", encoding="utf-8") as json_file:
    json.dump(employees, json_file, indent=4)

# Write high earners (> 50000) to high_earners.csv
fieldnames = ["id", "name", "department", "salary", "city"]
with open("high_earners.csv", mode="w", newline="", encoding="utf-8") as outfile:
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(high_earners)

print(f"Rows read: {len(employees)} | High earners: {len(high_earners)}")

# 3. Call the REST API safely with timeout and error handling
BASE_URL = "https://jsonplaceholder.typicode.com/users"
headers = {"X-API-Key": api_key} if api_key else {}

try:
    response = requests.get(BASE_URL, headers=headers, timeout=5)
    response.raise_for_status()
    users = response.json()

    # Print id, name, and email of the first 3 users
    for user in users[:3]:
        print(f"{user.get('id')} {user.get('name')} {user.get('email')}")

    # Parse a nested JSON field safely using .get() and save to users.json
    parsed_users = []
    for user in users:
        parsed_users.append({
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "city": user.get("address", {}).get("city"),
            "company_name": user.get("company", {}).get("name"),
        })

    with open("users.json", mode="w", encoding="utf-8") as users_file:
        json.dump(parsed_users, users_file, indent=4)

except requests.exceptions.Timeout:
    print("Error: The request timed out.")
except requests.exceptions.ConnectionError:
    print("Error: A connection error occurred.")
except requests.exceptions.HTTPError as http_err:
    print(f"HTTP error occurred: {http_err}")

# 4. Handle a 404 error on /users/9999
try:
    missing_resp = requests.get(f"{BASE_URL}/9999", timeout=5)
    if missing_resp.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        missing_resp.raise_for_status()
except requests.exceptions.Timeout:
    print("Error: Request to /users/9999 timed out.")
except requests.exceptions.ConnectionError:
    print("Error: Connection failed for /users/9999.")