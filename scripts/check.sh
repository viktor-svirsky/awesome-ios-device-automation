#!/bin/sh
# Run every check CI runs, stopping at the first failure.
set -e
cd "$(dirname "$0")/.."
python3 -m unittest discover -s tests
npx --yes awesome-lint@2
python3 scripts/audit.py
