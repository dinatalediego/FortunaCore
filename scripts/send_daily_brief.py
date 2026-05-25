import os
import requests

BASE_URL = os.getenv("BASE_URL", "http://localhost:8000").rstrip("/")

payload = {
    "portfolio_id": "FO_MAIN",
    "subject": "Daily Quant Brief - Family Office"
}

print(f"Sending Daily Brief through: {BASE_URL}")
response = requests.post(f"{BASE_URL}/reports/send-daily-brief", json=payload, timeout=60)
print(response.status_code)
print(response.json())
