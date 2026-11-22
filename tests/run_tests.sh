#!/usr/bin/env bash
# Offline by default. KOLPULSE_LIVE=1 with KOLPULSE_DISCOVERY_KEY in the environment adds live server checks.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -m unittest discover -s tests -p 'test_*.py' -v
