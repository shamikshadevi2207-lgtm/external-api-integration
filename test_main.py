from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "running"
    assert response.json()["data_source"] == "Open-Meteo"


def test_current_weather_requires_coordinates():
    response = client.get("/weather/current")
    assert response.status_code == 422


def test_current_weather_rejects_invalid_latitude():
    response = client.get("/weather/current?latitude=120&longitude=80")
    assert response.status_code == 422


def test_forecast_rejects_too_many_days():
    response = client.get(
        "/weather/forecast?latitude=13.08&longitude=80.27&days=10"
    )
    assert response.status_code == 422
