# Weather API Integration Module

**Python Development – T4**

This project connects a Python API to a public weather service and turns the provider's response into information that is easier to read. I built it to practise making HTTP requests, working with JSON data, handling errors, and creating API endpoints with FastAPI.

## What it does

- Gets current weather conditions for a location.
- Returns temperature, feels-like temperature, humidity, and wind speed.
- Retrieves a daily forecast for up to seven days.
- Processes the third-party JSON response into a simpler structure.
- Checks latitude, longitude, and forecast-day inputs.
- Handles provider errors and connection timeouts.
- Provides interactive documentation through Swagger UI.

## Tools used

- Python
- FastAPI
- HTTPX
- Open-Meteo public weather API
- Uvicorn

Open-Meteo provides the weather data used in this demo. No API key is required.

## Project files

```
external-api-integration/
├── main.py
├── requirements.txt
└── README.md
```

## Run the project

Install the dependencies:

```bash
pip install -r requirements.txt
```

Start the server:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Open the API documentation at:

`http://127.0.0.1:8000/docs`

In GitHub Codespaces, open the forwarded port 8000 and add `/docs` to its URL.

## API endpoints

### Home
`GET /`

Shows the project name and service status.

### Current weather
`GET /weather/current?latitude=13.0827&longitude=80.2707`

Example location: Chennai, India. Returns current weather details from the external provider.

### Forecast
`GET /weather/forecast?latitude=13.0827&longitude=80.2707&days=3`

Returns a daily forecast. The number of days can be set from 1 to 7.

## Example response

```json
{
  "source": "Open-Meteo",
  "location": {
    "latitude": 13.0827,
    "longitude": 80.2707,
    "timezone": "Asia/Kolkata"
  },
  "updated_at": "2026-01-01T12:00",
  "weather": {
    "temperature_c": 30.1,
    "feels_like_c": 33.2,
    "humidity_percent": 65,
    "wind_speed_kmh": 12.5
  }
}
```

The values above are only an example; actual results change with the weather and request time.

## What I learned

While working on this task, I practised connecting to an external REST API, sending query parameters, receiving JSON, selecting useful fields from the response, validating user input, and handling errors when a third-party service is unavailable.

## Main output

**API Integration Module** – a FastAPI application that fetches and processes external weather data.
