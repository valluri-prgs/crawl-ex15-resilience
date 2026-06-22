# Dependency Notes

## Runtime dependencies

| Package | Constraint | Reason |
|---------|-----------|--------|
| `requests` | `>=2.28,<3.0` | HTTP client. `2.28` introduced `PreparedRequest` improvements we rely on. Upper bound `<3.0` because requests v3 may break the `exceptions` module surface. Tested with `2.32.4`. |

## Dev / test dependencies

| Package | Constraint | Reason |
|---------|-----------|--------|
| `pytest` | `>=7.0,<9.0` | Test runner. `7.0` added `parametrize` improvements used in Ex5. Upper bound `<9.0` as a safety margin. Tested with `8.4.2`. |

## Policy

- **No unpinned major upgrades** without a dedicated upgrade PR + full test pass.
- **Upper bounds** on both packages to avoid silent breakage from major releases.
- **Tested versions** documented above — update this file whenever dependencies change.

## How to install

```bash
python3 -m pip install -r requirements.txt
```

## Upgrade procedure

1. Remove the upper bound temporarily in `requirements.txt`.
2. Run `python3 -m pip install -r requirements.txt --upgrade`.
3. Run `python3 -m pytest tests/ -v` — all must pass.
4. Record new tested version in this file.
5. Restore a new upper bound and open a PR.
