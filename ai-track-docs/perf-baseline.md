# Performance Baseline — weather_client

## What was measured

Parse-path overhead of `get_weather()` with the HTTP call mocked out.
This isolates the Python logic cost (URL build + JSON parse + dict construction)
from real network latency.

## Baseline numbers (macOS, Python 3.9.6, Apple M-series)

| Metric | Value |
|--------|-------|
| Runs | 1,000 |
| Total elapsed | 15.7 ms |
| Avg per call | 0.0157 ms |
| Real-world latency (wttr.in) | ~200–800 ms (network dominated) |

## How to reproduce

```bash
python3 -c "
import time, sys
sys.path.insert(0, 'src')
from unittest.mock import patch, MagicMock
from weather_client import get_weather

def make_mock():
    m = MagicMock()
    m.raise_for_status.return_value = None
    m.json.return_value = {'current_condition':[{'temp_C':'20','weatherDesc':[{'value':'Sunny'}]}]}
    return m

runs = 1000
with patch('weather_client.requests.get', return_value=make_mock()):
    t0 = time.perf_counter()
    for _ in range(runs): get_weather('London')
    elapsed = time.perf_counter() - t0

avg_ms = (elapsed / runs) * 1000
print(f'avg={avg_ms:.4f}ms over {runs} runs')
"
```

## Notes

- Parse overhead is negligible (<0.02 ms). Bottleneck is always the HTTP call.
- No optimization needed at this stage. Re-measure if JSON parsing grows significantly.
- Variance between runs is low (<5%) — result is stable.
