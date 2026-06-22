"""
weather_client.py

A simple HTTP client that fetches current weather data.
BEFORE state: no timeout, no retry, no error mapping — brittle under network failures.
"""

import logging
import os
import time
import requests

BASE_URL = "https://wttr.in"
_API_FORMAT = "j1"

# Feature flag: set WEATHER_VERBOSE_LOGGING=1 to emit DEBUG logs; off by default.
_VERBOSE_LOGGING = os.environ.get("WEATHER_VERBOSE_LOGGING", "0") == "1"

logger = logging.getLogger(__name__)


def _build_url(city: str) -> str:
    """Return the API URL for a given city."""
    return f"{BASE_URL}/{city}?format={_API_FORMAT}"


def _parse_condition(data: dict) -> dict:
    """Extract temperature and description from the raw API response."""
    current = data["current_condition"][0]
    return {
        "temp_c": int(current["temp_C"]),
        "description": current["weatherDesc"][0]["value"],
    }


def get_weather(city: str) -> dict:
    """Fetch weather for a city. Returns a dict with temperature and description.

    Raises:
        ValueError: if city is empty or not a string.
    """
    if not isinstance(city, str) or not city.strip():
        raise ValueError("city must be a non-empty string")

    if _VERBOSE_LOGGING:
        logger.debug("get_weather op=start city=%s", city)
    t0 = time.monotonic()
    response = requests.get(_build_url(city))          # ← no timeout, no retry
    elapsed_ms = (time.monotonic() - t0) * 1000
    response.raise_for_status()
    result = {"city": city, **_parse_condition(response.json())}
    logger.info("get_weather op=success city=%s status=%d elapsed_ms=%.1f",
                city, response.status_code, elapsed_ms)
    return result


