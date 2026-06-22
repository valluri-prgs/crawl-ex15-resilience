"""
weather_client.py

A simple HTTP client that fetches current weather data.
AFTER state: 5-second timeout + mapped WeatherServiceError for all network failures.
"""

import requests

BASE_URL = "https://wttr.in"
DEFAULT_TIMEOUT = 5  # seconds


class WeatherServiceError(Exception):
    """Raised when the weather service is unreachable or returns an error."""


def get_weather(city: str) -> dict:
    """Fetch weather for a city. Returns a dict with temperature and description.

    Raises:
        WeatherServiceError: on timeout, connection failure, or non-2xx response.
    """
    url = f"{BASE_URL}/{city}?format=j1"
    try:
        response = requests.get(url, timeout=DEFAULT_TIMEOUT)
        response.raise_for_status()
    except requests.exceptions.Timeout as exc:
        raise WeatherServiceError(f"Request timed out after {DEFAULT_TIMEOUT}s") from exc
    except requests.exceptions.ConnectionError as exc:
        raise WeatherServiceError("Could not connect to weather service") from exc
    except requests.exceptions.HTTPError as exc:
        raise WeatherServiceError(f"HTTP error: {exc.response.status_code}") from exc
    data = response.json()
    current = data["current_condition"][0]
    return {
        "city": city,
        "temp_c": int(current["temp_C"]),
        "description": current["weatherDesc"][0]["value"],
    }
