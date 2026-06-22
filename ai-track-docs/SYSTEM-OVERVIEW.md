# System Overview — crawl-ex15-resilience

## Languages & Stack
- **Language:** Python 3.9+
- **HTTP client:** `requests`
- **Test framework:** `pytest`

## Entry Points

| File | Role |
|------|------|
| `src/weather_client.py` | Single public function `get_weather(city)` — fetches current weather via HTTP |
| `tests/test_weather_client.py` | Test suite (run with `python3 -m pytest tests/ -v`) |

## Test Approach
- Unit tests using `unittest.mock.patch` to isolate HTTP calls
- Arrange-Act-Assert style
- Run: `python3 -m pytest tests/ -v`

## Key Modules

| Module | Lines | Risk to change |
|--------|-------|---------------|
| `src/weather_client.py` | ~40 | Low — self-contained, fully mocked in tests |

## Chosen Low-Risk Module

**`src/weather_client.py`**

**Justification:**
- Single file, single function — minimal blast radius
- No shared state or global side-effects
- 100% test-covered via mocks
- Easy to revert: one file, one commit

## How to Extend
See `ai-track-docs/extending-weather_client.md` (created in Ex4).
