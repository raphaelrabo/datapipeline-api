import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def get_token():
    response = client.post("/auth/token", data={"username": "admin", "password": "admin1234"})
    return response.json()["access_token"]


def test_login_success():
    response = client.post("/auth/token", data={"username": "admin", "password": "admin1234"})
    assert response.status_code == 200
    assert "access_token" in response.json()


def test_login_wrong_password():
    response = client.post("/auth/token", data={"username": "admin", "password": "wrong"})
    assert response.status_code == 401


def test_register_and_login():
    client.post("/auth/register", json={"username": "testuser", "password": "testpass"})
    response = client.post("/auth/token", data={"username": "testuser", "password": "testpass"})
    assert response.status_code == 200


def test_me_endpoint():
    token = get_token()
    response = client.get("/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert response.json()["username"] == "admin"


def test_me_without_token():
    response = client.get("/auth/me")
    assert response.status_code == 401
