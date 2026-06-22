#!/usr/bin/env bash
# run-tests.sh — local fallback when CI is not available
set -euo pipefail

echo "=== Installing dependencies ==="
python3 -m pip install -r requirements.txt -q

echo "=== Running tests ==="
python3 -m pytest tests/ -v

echo "=== Done ==="
