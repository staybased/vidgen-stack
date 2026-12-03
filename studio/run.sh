#!/usr/bin/env bash
# vidgen-studio launcher — sets up a local venv on first run, then serves the app.
set -euo pipefail
cd "$(dirname "$0")"

VENV=".venv"
if [ ! -d "$VENV" ]; then
  echo "[setup] creating venv + installing deps (first run)…"
  python3 -m venv "$VENV"
  "$VENV/bin/pip" install --quiet --upgrade pip
  "$VENV/bin/pip" install --quiet -r requirements.txt
fi

PORT="${VIDGEN_PORT:-8765}"
echo "[run] vidgen-studio → http://127.0.0.1:${PORT}"
exec "$VENV/bin/uvicorn" app:app --host 127.0.0.1 --port "$PORT" "$@"
