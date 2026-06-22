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
# Deterministic test added in Ex2
# ---------------------------------------------------------------------------

def test_get_weather_temp_is_integer():
    """temp_c must always be an int regardless of string format in the API response."""
    mock_response = MagicMock()
    mock_response.raise_for_status.return_value = None
    mock_response.json.return_value = {
        "current_condition": [
            {
                "temp_C": "5",
                "weatherDesc": [{"value": "Clear"}],
            }
        ]
    }

    with patch("weather_client.requests.get", return_value=mock_response):
        result = get_weather("Oslo")

    assert isinstance(result["temp_c"], int)
    assert result["temp_c"] == 5


# ---------------------------------------------------------------------------
# Negative tests added in Ex5
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("bad_city", ["", "   ", None, 123])
def test_get_weather_rejects_invalid_city(bad_city):
    """get_weather raises ValueError for empty, blank, None, or non-string city."""
    with pytest.raises(ValueError, match="non-empty string"):
        get_weather(bad_city)
