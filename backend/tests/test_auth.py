from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


def test_register_and_login():
    # register
    r = client.post("/auth/register", json={"email": "user@example.com", "password": "secret123"})
    assert r.status_code == 200, r.text
    # login
    r = client.post("/auth/login", data={"username": "user@example.com", "password": "secret123"}, headers={"Content-Type": "application/x-www-form-urlencoded"})
    assert r.status_code == 200, r.text
    token = r.json()["access_token"]
    assert token


