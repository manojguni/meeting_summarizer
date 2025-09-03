from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


def auth_headers():
    client.post("/auth/register", json={"email": "m@test.com", "password": "passpass"})
    r = client.post(
        "/auth/login",
        data={"username": "m@test.com", "password": "passpass"},
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    token = r.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_create_and_list_meeting():
    headers = auth_headers()
    r = client.post(
        "/meetings/",
        json={"title": "Weekly Sync", "transcript": "We discussed Q3 OKRs and assigned action items."},
        headers=headers,
    )
    assert r.status_code == 200, r.text
    meeting = r.json()
    assert meeting["status"] in ["queued", "processing", "completed", "failed"]

    r = client.get("/meetings/", headers=headers)
    assert r.status_code == 200
    items = r.json()
    assert any(m["id"] == meeting["id"] for m in items)


