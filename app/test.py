import requests

url = "http://127.0.0.1:8000/book"
payload = {
    "patient_name": "Charlie",
    "doctor_name": "Dr. Smith",
    "date": "2025-09-21",
    "start_time": "09:00",
    "reason": "Follow-up"
}

response = requests.post(url, json=payload)
print(response.json())
