#!/usr/bin/env bash
set -euo pipefail
echo "Starting verification: creating venv, installing deps and running tests"
if [ ! -d .venv ]; then
  python3 -m venv .venv
fi
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
pytest -q
echo "DONE"
