import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def get_token():
    response = client.post("/auth/token", data={"username": "admin", "password": "admin1234"})
    return response.json()["access_token"]


def test_ingest_record():
    token = get_token()
    payload = {"source": "sensor-01", "payload": {"temperature": 22.5, "unit": "Celsius"}}
    response = client.post("/pipeline/ingest", json=payload, headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 201
    data = response.json()
    assert data["source"] == "sensor-01"
    assert data["status"] == "ingested"
    return data["id"]


def test_transform_record():
    token = get_token()
    # Ingest first
    payload = {"source": "sensor-02", "payload": {"value": 42, "label": "Normal"}}
    ingest_resp = client.post("/pipeline/ingest", json=payload, headers={"Authorization": f"Bearer {token}"})
    record_id = ingest_resp.json()["id"]

    # Transform
    response = client.post(f"/pipeline/transform/{record_id}", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert response.json()["status"] == "transformed"
    assert response.json()["payload"]["label"] == "normal"  # lowercased


def test_anomaly_detection():
    token = get_token()
    # Value > 1000 triggers anomaly
    payload = {"source": "sensor-03", "payload": {"pressure": 9999}}
    ingest_resp = client.post("/pipeline/ingest", json=payload, headers={"Authorization": f"Bearer {token}"})
    record_id = ingest_resp.json()["id"]

    client.post(f"/pipeline/transform/{record_id}", headers={"Authorization": f"Bearer {token}"})

    anomalies = client.get("/pipeline/anomalies", headers={"Authorization": f"Bearer {token}"})
    ids = [r["id"] for r in anomalies.json()]
    assert record_id in ids


def test_list_records():
    token = get_token()
    response = client.get("/pipeline/records", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_filter_by_source():
    token = get_token()
    response = client.get("/pipeline/records?source=sensor-01", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    for r in response.json():
        assert r["source"] == "sensor-01"


def test_health_public():
    response = client.get("/monitoring/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_metrics_authenticated():
    token = get_token()
    response = client.get("/monitoring/metrics", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert "pipeline" in response.json()
    assert "system" in response.json()
