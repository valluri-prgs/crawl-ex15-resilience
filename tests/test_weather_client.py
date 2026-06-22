"""
test_weather_client.py

Baseline tests — only the happy path. No failure-path coverage yet.
Exercise 15 asks you to add 1-2 failure tests and a resilience improvement.
"""

from unittest.mock import patch, MagicMock
import requests
import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from weather_client import get_weather


# ---------------------------------------------------------------------------
# Happy-path test (baseline — already exists before the exercise)
# ---------------------------------------------------------------------------

def test_get_weather_returns_expected_fields():
    """Given a successful API response, get_weather returns city, temp_c, description."""
    mock_response = MagicMock()
    mock_response.raise_for_status.return_value = None
    mock_response.json.return_value = {
        "current_condition": [
            {
                "temp_C": "22",
                "weatherDesc": [{"value": "Partly cloudy"}],
            }
        ]
    }

    with patch("weather_client.requests.get", return_value=mock_response):
        result = get_weather("London")

    assert result["city"] == "London"
    assert result["temp_c"] == 22
    assert result["description"] == "Partly cloudy"


# ---------------------------------------------------------------------------
# Failure tests (Exercise 15)
# ---------------------------------------------------------------------------

def test_get_weather_raises_on_timeout():
    """When the request times out, get_weather raises WeatherServiceError."""
    from weather_client import WeatherServiceError

    with patch("weather_client.requests.get", side_effect=requests.exceptions.Timeout):
        with pytest.raises(WeatherServiceError, match="timed out"):
            get_weather("London")


def test_get_weather_raises_on_connection_error():
    """When the service is unreachable, get_weather raises WeatherServiceError."""
    from weather_client import WeatherServiceError

    with patch("weather_client.requests.get", side_effect=requests.exceptions.ConnectionError):
        with pytest.raises(WeatherServiceError, match="connect"):
            get_weather("London")
