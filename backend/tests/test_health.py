from fastapi.testclient import TestClient

from app.core.config import settings
from app.main import app


client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "application": settings.app_name,
        "version": settings.app_version,
        "environment": settings.app_env,
    }


def test_api_v1_root():
    response = client.get("/api/v1/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to the LEIP API",
        "version": "v1",
        "status": "operational",
    }