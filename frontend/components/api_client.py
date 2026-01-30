import requests

API_BASE_URL = "http://localhost:8000"


def predict(payload: dict) -> dict:
    r = requests.post(f"{API_BASE_URL}/predict", json=payload, timeout=30)
    r.raise_for_status()
    return r.json()


def fetch_applications() -> list[dict]:
    r = requests.get(f"{API_BASE_URL}/applications", timeout=30)
    r.raise_for_status()
    return r.json()
