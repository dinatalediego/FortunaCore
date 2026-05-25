import os
import requests

BASE_URL = os.getenv("BASE_URL", "http://localhost:8000").rstrip("/")

get_endpoints = [
    "/",
    "/portfolio/summary",
    "/risk/summary",
    "/macro/overview",
    "/signals/daily",
    "/allocation/risk-parity",
    "/ab-tests/decision-support",
    "/economist/daily-brief",
    "/economist/daily-brief-text",
    "/email/smtp-status",
    "/reports/daily-brief-text",
    "/reports/policy",
    "/reports/recommendation-log",
    "/scenarios/templates",
]

post_endpoints = [
    ("/risk/scenario?scenario_name=recession", {}),
    ("/scenarios/run?scenario_name=inflation_shock", {}),
    ("/ml/train-return-model?target_asset=SPY", {}),
    ("/economist/ask", {"question": "What is the main risk today?", "portfolio_id": "FO_MAIN"}),
]

print(f"Testing API at: {BASE_URL}")

for endpoint in get_endpoints:
    url = BASE_URL + endpoint
    response = requests.get(url, timeout=30)
    print(endpoint, response.status_code)
    assert response.status_code == 200, response.text[:500]

for endpoint, payload in post_endpoints:
    response = requests.post(BASE_URL + endpoint, json=payload, timeout=60)
    print(endpoint, response.status_code)
    assert response.status_code == 200, response.text[:500]

print("Smoke test passed.")
