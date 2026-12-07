from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


def test_home_points_to_jobs_and_docs():
    r = client.get("/")
    assert r.status_code == 200
    body = r.json()
    assert "try" in body and "docs" in body
