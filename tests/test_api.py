from fastapi.testclient import TestClient
from src.app import app

client = TestClient(app)

def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}

def test_predict_valid():
    payload = {
        "hour": 14,
        "dayofweek": 2,
        "month": 10,
        "lag_1h": 1.8,
        "lag_24h": 1.75,
        "lag_168h": 1.7
    }
    res = client.post("/predict", json=payload)
    assert res.status_code == 200
    assert "predicted_load_kw" in res.json()

def test_predict_invalid():
    res = client.post("/predict", json={"hour": 25})
    assert res.status_code == 422
