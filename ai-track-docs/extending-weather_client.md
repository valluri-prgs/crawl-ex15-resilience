# Extending weather_client

## Overview

`src/weather_client.py` exposes one public function and two private helpers.

## Public API

### `get_weather(city: str) -> dict`

Fetches the current weather for a city.

**Returns:**
```python
{
    "city": str,       # city name as passed in
    "temp_c": int,     # current temperature in Celsius
    "description": str # short weather description, e.g. "Partly cloudy"
}
```

**Raises:** nothing (currently) — will raise `requests` exceptions on network failure.

---

## Private helpers (do not call directly)

### `_build_url(city: str) -> str`
Returns the full API URL. Change `_API_FORMAT` constant to switch response format.

### `_parse_condition(data: dict) -> dict`
Extracts `temp_c` and `description` from the raw JSON. Update here if the API schema changes.

---

## How to extend

### Add a new field (e.g. humidity)

1. Check the `wttr.in` JSON structure for the field name.
2. Update `_parse_condition()` to extract the new field.
3. Add a test that mocks the new field and asserts it appears in the result.

### Support multiple cities

1. Create a `get_weather_bulk(cities: list[str]) -> list[dict]` function.
2. Call `get_weather()` per city (consider concurrent futures for speed).
3. Add a test per city.

### Switch the weather provider

1. Create a new `_build_url()` variant for the new provider.
2. Update `_parse_condition()` to match the new schema.
3. All existing tests continue to pass because they mock `requests.get`.
