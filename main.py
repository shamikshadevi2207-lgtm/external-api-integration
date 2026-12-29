"""A small FastAPI service that fetches and processes live weather data.

The weather information comes from Open-Meteo's public API.
No API key is needed for this demo project.
"""
from typing import Any

import httpx
from fastapi import FastAPI, HTTPException, Query

app = FastAPI(
    title="Weather API Integration Module",
    description=(
        "A beginner-friendly project that connects to the Open-Meteo API, "
        "retrieves current weather and forecast data, and returns a simpler response."
    ),
    version="1.0.0",
)

WEATHER_API = "https://api.open-meteo.com/v1/forecast"


async def fetch_weather(params: dict[str, Any]) -> dict[str, Any]:
    """Call the third-party weather service and return its JSON response."""
    try:
        async with httpx.AsyncClient(timeout=15.0) as client:
            response = await client.get(WEATHER_API, params=params)
            response.raise_for_status()
            return response.json()
    except httpx.TimeoutException as exc:
        raise HTTPException(
            status_code=504,
            detail="The weather provider took too long to respond. Please try again.",
        ) from exc
    except httpx.HTTPStatusError as exc:
        raise HTTPException(
            status_code=502,
            detail="The weather provider returned an error.",
        ) from exc
    except httpx.RequestError as exc:
        raise HTTPException(
            status_code=502,
            detail="Could not connect to the weather provider. Check your internet connection.",
        ) from exc


@app.get("/", tags=["Home"])
def home() -> dict[str, str]:
    return {
        "message": "Welcome to the Weather API Integration Module!",
        "status": "running",
        "data_source": "Open-Meteo",
        "documentation": "/docs",
    }


@app.get("/weather/current", tags=["Weather"])
async def current_weather(
    latitude: float = Query(..., ge=-90, le=90, description="Location latitude"),
    longitude: float = Query(..., ge=-180, le=180, description="Location longitude"),
) -> dict[str, Any]:
    """Fetch current conditions and present the useful fields in a clean format."""
    data = await fetch_weather(
        {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,apparent_temperature,wind_speed_10m",
            "timezone": "auto",
        }
    )

    current = data.get("current")
    if not current:
        raise HTTPException(
            status_code=502,
            detail="The weather provider did not return current weather data.",
        )

    return {
        "source": "Open-Meteo",
        "location": {
            "latitude": data.get("latitude"),
            "longitude": data.get("longitude"),
            "timezone": data.get("timezone"),
        },
        "updated_at": current.get("time"),
        "weather": {
            "temperature_c": current.get("temperature_2m"),
            "feels_like_c": current.get("apparent_temperature"),
            "humidity_percent": current.get("relative_humidity_2m"),
            "wind_speed_kmh": current.get("wind_speed_10m"),
        },
    }


@app.get("/weather/forecast", tags=["Weather"])
async def weather_forecast(
    latitude: float = Query(..., ge=-90, le=90, description="Location latitude"),
    longitude: float = Query(..., ge=-180, le=180, description="Location longitude"),
    days: int = Query(3, ge=1, le=7, description="Number of forecast days (1 to 7)"),
) -> dict[str, Any]:
    """Fetch a daily forecast and return a compact summary."""
    data = await fetch_weather(
        {
            "latitude": latitude,
            "longitude": longitude,
            "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max",
            "forecast_days": days,
            "timezone": "auto",
        }
    )

    daily = data.get("daily")
    if not daily or not daily.get("time"):
        raise HTTPException(
            status_code=502,
            detail="The weather provider did not return forecast data.",
        )

    forecast = []
    for index, date in enumerate(daily["time"]):
        forecast.append(
            {
                "date": date,
                "max_temperature_c": daily["temperature_2m_max"][index],
                "min_temperature_c": daily["temperature_2m_min"][index],
                "rain_chance_percent": daily["precipitation_probability_max"][index],
            }
        )

    return {
        "source": "Open-Meteo",
        "timezone": data.get("timezone"),
        "forecast_days": len(forecast),
        "forecast": forecast,
    }
