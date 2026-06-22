# crawl-ex15-resilience

Practice repo for **GHCP Crawl — Exercise 15: Resilience & Failure Tests**.

## Goal

> Add one minimal resilience improvement (timeout / retry / backoff / error mapping)
> with 1–2 failure tests and brief documentation.

## Repo layout

```
src/
  weather_client.py   ← start here; has NO timeout or error mapping (the "before" state)
tests/
  test_weather_client.py  ← baseline happy-path test; add your failure tests here
docs/
  resilience.md       ← fill in after making your change
requirements.txt
```

## How to run the baseline tests

```bash
cd ~/Personal/Projects/crawl-ex15-resilience
pip install -r requirements.txt
pytest tests/ -v
```

Expected output before your changes:

```
tests/test_weather_client.py::test_get_weather_returns_expected_fields PASSED
```

---

## Exercise steps

### Step 1 — Understand the problem

Open `src/weather_client.py`.  
`requests.get(url)` has **no timeout** and **no error mapping**.  
If the server is slow or down the call hangs or crashes with a raw `requests` exception.

### Step 2 — Make the resilience improvement

Pick **one** of:

| Option | What to add |
|--------|-------------|
| A (recommended) | `requests.get(url, timeout=5)` and catch `requests.exceptions.Timeout` → raise a clean `WeatherServiceError` |
| B | Add a retry with back-off using `urllib3.util.retry` |

### Step 3 — Add 1–2 failure tests

In `tests/test_weather_client.py`, add:

1. A test that patches `requests.get` to raise `requests.exceptions.Timeout` and asserts your mapped exception is raised.
2. A test that patches `requests.get` to raise `requests.exceptions.ConnectionError` and asserts the same.

### Step 4 — Run all tests (they must pass)

```bash
pytest tests/ -v
```

### Step 5 — Fill in `docs/resilience.md`

Describe what changed, why, and how to verify.

### Step 6 — Open a PR

Use the course PR template (from Lesson 2 — Global Resources):

```
Title: Copilot Track — Crawl: 15 resilience-failure-tests

Summary
- Added 5-second timeout + WeatherServiceError mapping to weather_client.py
- Files touched: src/weather_client.py, tests/test_weather_client.py, docs/resilience.md

Test & Risk
- Tests: run with `pytest tests/ -v`; paste output.
- Risk: low; rollback: revert <commit SHA>

Track
- Level: crawl
- Exercise: 15-resilience-failure-tests
- Evidence: pytest output (all tests passing)
```

---

## Acceptance checklist (from the lesson)

- [ ] Resilience improvement implemented
- [ ] Failure tests added and passing
- [ ] Behavior documented
