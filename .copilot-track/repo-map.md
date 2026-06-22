# Repo Map — crawl-ex15-resilience

## Entry Points

| File | Purpose |
|------|---------|
| `src/weather_client.py` | Main module — fetches weather data via HTTP |
| `tests/test_weather_client.py` | Test suite |

## Key Modules

| Module | What it does | Safe to edit? |
|--------|-------------|---------------|
| `src/weather_client.py` | HTTP client, single public function `get_weather()` | ✅ Yes — chosen as practice module |

## How to Run Tests

```bash
python3 -m pytest tests/ -v
```

Expected baseline: 1 test, 1 passed.

## Dependencies

See `requirements.txt`:
- `requests>=2.28`
- `pytest>=7.0`

## Submodules / Vendor Paths

None.

## Practice Module

**`src/weather_client.py`** — small, self-contained, low risk.
All Crawl exercises will target this module.
