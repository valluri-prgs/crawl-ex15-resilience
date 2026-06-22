# Build & Test Baseline

## How to install dependencies

```bash
python3 -m pip install -r requirements.txt
```

## How to run tests

```bash
python3 -m pytest tests/ -v
```

## Baseline output (Ex2)

```
tests/test_weather_client.py::test_get_weather_returns_expected_fields PASSED
tests/test_weather_client.py::test_get_weather_temp_is_integer          PASSED
2 passed in 0.10s
```

## What the tests cover

| Test | What it proves |
|------|---------------|
| `test_get_weather_returns_expected_fields` | Happy path — correct keys and values returned |
| `test_get_weather_temp_is_integer` | `temp_c` is always `int`, not a string from the API |

## Notes

- All HTTP calls are mocked — tests run offline and are fully deterministic.
- No build step required; Python source is run directly.
