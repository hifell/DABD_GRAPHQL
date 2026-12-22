#!/usr/bin/env bash
# Start backend + frontend untuk demo/rekaman video.
# Pakai: ./scripts/demo.sh  (Ctrl+C untuk stop keduanya)
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BACKEND_PORT="${BACKEND_PORT:-8010}"
DB_PATH="${DB_PATH:-/tmp/kerjole_demo.db}"
VITE_API_URL="http://127.0.0.1:${BACKEND_PORT}"

if ! command -v python3 >/dev/null; then
  echo "python3 tidak ditemukan" >&2
  exit 1
fi

echo "==> Backend: SQLite $DB_PATH, port $BACKEND_PORT"
cd "$ROOT/Backend"
DATABASE_URL="sqlite:///${DB_PATH}" python3 -m uvicorn app.main:app --host 127.0.0.1 --port "$BACKEND_PORT" &
BACKEND_PID=$!

cleanup() {
  echo "==> stop backend"
  kill "$BACKEND_PID" 2>/dev/null || true
}
trap cleanup EXIT INT TERM

for _ in $(seq 1 30); do
  if curl -sf "http://127.0.0.1:${BACKEND_PORT}/" >/dev/null; then break; fi
  sleep 1
done

echo "==> Frontend: http://localhost:5173 (menunjuk $VITE_API_URL)"
cd "$ROOT/Frontend"
[ -d node_modules ] || npm install --no-audit --no-fund
VITE_API_URL="$VITE_API_URL" npm run dev
