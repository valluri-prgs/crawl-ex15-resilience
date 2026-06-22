# Structured Logging

## Log fields

Every `get_weather()` call emits two log records with consistent fields:

| Field | Type | Description |
|-------|------|-------------|
| `op` | string | `start` or `success` — phase of the operation |
| `city` | string | city name as passed by the caller |
| `status` | int | HTTP status code (success log only) |
| `elapsed_ms` | float | time from request start to response (success log only) |

## Log levels used

| Level | When |
|-------|------|
| `DEBUG` | `op=start` — emitted before the HTTP call |
| `INFO` | `op=success` — emitted after a successful response |

## How to see logs

### In a script

```python
import logging
logging.basicConfig(level=logging.DEBUG, format="%(levelname)s %(name)s %(message)s")

from weather_client import get_weather
get_weather("London")
```

### With pytest (captured by default; enable with -s)

```bash
python3 -m pytest tests/ -v -s --log-cli-level=DEBUG
```

## Example output

```
DEBUG weather_client get_weather op=start city=London
INFO  weather_client get_weather op=success city=London status=200 elapsed_ms=312.4
```
