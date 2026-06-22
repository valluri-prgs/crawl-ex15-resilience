"""
weather_client.py

A simple HTTP client that fetches current weather data.
BEFORE state: no timeout, no retry, no error mapping — brittle under network failures.
"""

import requests

BASE_URL = "https://wttr.in"


def get_weather(city: str) -> dict:
    """Fetch weather for a city. Returns a dict with temperature and description."""
    url = f"{BASE_URL}/{city}?format=j1"
    response = requests.get(url)          # ← no timeout, no retry
    response.raise_for_status()
    data = response.json()
    current = data["current_condition"][0]
    return {
        "city": city,
        "temp_c": int(current["temp_C"]),
        "description": current["weatherDesc"][0]["value"],
    }
