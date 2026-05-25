import os
import requests

BASE_URL = os.getenv("BASE_URL", "http://localhost:8000").rstrip("/")

print(f"Testing SMTP at: {BASE_URL}")
print("Checking SMTP status...")
print(requests.get(f"{BASE_URL}/email/smtp-status", timeout=20).json())

print("Sending SMTP test email...")
response = requests.post(
    f"{BASE_URL}/email/test",
    json={"subject": "SMTP Test - Quant API", "body": "If you receive this, SMTP is working."},
    timeout=30,
)
print(response.status_code)
print(response.json())
