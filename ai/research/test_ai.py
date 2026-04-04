import requests
import json

url = "http://127.0.0.1:8002/plan"
payload = {
    "budget": 1000.0,
    "duration": 7,
    "preferences": ["culture", "nature"],
    "travelers": 2,
    "premium": False,
    "intensity": "balanced",
    "mobility": "fixed"
}

try:
    print(f"Sending request to {url}...")
    response = requests.post(url, json=payload, timeout=35)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
except Exception as e:
    print(f"Error: {e}")
