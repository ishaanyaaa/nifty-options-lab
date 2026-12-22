from fastapi.testclient import TestClient

from backend.app.main import app


def test_health():
    assert TestClient(app).get("/api/health").json() == {"status": "ok"}


def test_coverage_stub():
    r = TestClient(app).get("/api/coverage")
    assert r.status_code == 200 and "n_days" in r.json()
