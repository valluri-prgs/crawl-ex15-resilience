# Security & Secrets Hygiene

## Rules (always on)

1. **No secrets in prompts or commits.** API keys, tokens, passwords, and certificates must never appear in source code, commit messages, or PR descriptions.
2. **No secrets in logs.** `get_weather()` logs must not include auth headers or tokens.
3. **Use environment variables** for any credentials, not hard-coded strings.

## What was done in Ex8

- Expanded `.gitignore` to block common secret file patterns (`.env`, `*.pem`, `*.key`, `credentials.json`, etc.).
- Confirmed `src/weather_client.py` makes unauthenticated public API calls — no secrets present.
- Confirmed no `.env` or credential files exist in the repo.

## Scan command (run before each PR)

```bash
# Quick grep for obvious secret patterns
grep -rn "api_key\|password\|secret\|token\|Bearer\|Authorization" src/ tests/ \
  --include="*.py" | grep -v "# safe"
```

Expected output: no matches (or only commented-out examples marked `# safe`).

## If a secret is accidentally committed

1. **Do not just delete the file** — it is in git history.
2. Rotate the credential immediately.
3. Use `git filter-repo` or contact your security team to scrub the history.
4. Force-push only after team approval.
