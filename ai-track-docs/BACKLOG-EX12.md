# Backlog — crawl-ex15-resilience (Ex12)

## Item 1 — Add retry with exponential backoff to `get_weather()`
**Acceptance:**
- `get_weather()` retries up to 3 times on `Timeout` or `ConnectionError`
- Backoff doubles between retries (0.5s, 1s, 2s)
- A new test mocks 2 failures followed by success and asserts 1 result returned
- Code reference: `src/weather_client.py` → `get_weather()`

---

## Item 2 — Support optional `unit` parameter (Celsius / Fahrenheit)
**Acceptance:**
- `get_weather(city, unit="C"|"F")` accepted
- Returns `temp_f` when `unit="F"`, `temp_c` otherwise
- Unit conversion is pure Python (no extra API call)
- Test covers both unit modes
- Code reference: `src/weather_client.py` → `get_weather()`, `_parse_condition()`

---

## Item 3 — Cache responses for 5 minutes to reduce API calls
**Acceptance:**
- Simple in-memory cache keyed on city name
- Cache expires after 300 seconds
- Test verifies `requests.get` is called once when same city is requested twice within TTL
- Code reference: `src/weather_client.py`

---

## Item 4 — Add `--city` CLI entrypoint
**Acceptance:**
- `python3 -m weather_client --city London` prints weather to stdout
- Exits with code 1 on `WeatherServiceError`, prints error to stderr
- Test validates argument parsing
- Code reference: new `src/__main__.py`

---

## Item 5 — Improve test isolation with `pytest-vcr` cassettes
**Acceptance:**
- At least one integration test records a real API response as a cassette
- Re-running tests with cassette does not hit the network
- `requirements.txt` updated with `pytest-vcr`
- Code reference: `tests/` directory
