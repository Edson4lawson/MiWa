import http.client
import json

conn = http.client.HTTPConnection("127.0.0.1", 3000)
payload = json.dumps({
    "budget": 1000,
    "duration": 7,
    "preferences": ["culture"],
    "travelers": 2,
    "premium": False,
    "intensity": "balanced",
    "mobility": "fixed"
})
headers = {
    'Content-Type': 'application/json',
    'Accept': 'application/json'
}

try:
    print("Calling Vite Proxy to reach Backend...")
    conn.request("POST", "/api/plan", body=payload, headers=headers)
    response = conn.getresponse()
    print(f"Status: {response.status} {response.reason}")
    data = response.read().decode()
    print("Response Body:")
    try:
        print(json.dumps(json.loads(data), indent=2))
    except:
        print(data)
except Exception as e:
    print(f"Error: {e}")
finally:
    conn.close()
