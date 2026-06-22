# Safe Practice Module

## Selected: `src/weather_client.py`

### Why it's safe
- Single file, single public function (`get_weather`)
- No side effects on the rest of the codebase
- Self-contained HTTP client with a clear, testable interface
- Already has tests in `tests/test_weather_client.py`
- Small enough that changes are easy to review and revert

### What NOT to touch
- `requirements.txt` (dependency changes are a separate exercise)
- `.github/` directory (managed by CI exercises)
- `vendor/` or submodule paths (none exist here, but rule applies globally)

### Rollback
Any change to this module can be reverted with:
```bash
git revert <commit-sha>
```
