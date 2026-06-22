# Resilience Improvements

## What was changed

- Added `timeout=5` (seconds) to `requests.get(...)` in `src/weather_client.py`.
- Added `WeatherServiceError` — a clean, mapped exception that wraps all network failures (`Timeout`, `ConnectionError`, `HTTPError`).
- Added two failure-path tests in `tests/test_weather_client.py`.

## Why

Before this change `requests.get(url)` had no timeout. A slow or unreachable server would cause the process to hang indefinitely. Callers also had no stable exception to catch — they would receive raw `requests` internals, making error handling unpredictable.

## How to reproduce the failure before the fix

```bash
# Simulate a server that accepts but never replies
nc -l 8080
# Then hit it with the old client — it blocks forever
```

## What the fix does

1. **Timeout** — `requests.get(url, timeout=5)` raises `requests.exceptions.Timeout` after 5 seconds.
2. **Error mapping** — `Timeout`, `ConnectionError`, and `HTTPError` are all caught and re-raised as `WeatherServiceError` with a clear message, so callers only need to handle one exception type.

## How to verify

```bash
python3 -m pytest tests/ -v
```

Expected output:
```
tests/test_weather_client.py::test_get_weather_returns_expected_fields PASSED
tests/test_weather_client.py::test_get_weather_raises_on_timeout PASSED
tests/test_weather_client.py::test_get_weather_raises_on_connection_error PASSED
3 passed in 0.08s
```

## Rollback

```bash
git revert <commit-sha>
# or
git checkout main -- src/weather_client.py tests/test_weather_client.py docs/resilience.md
```
