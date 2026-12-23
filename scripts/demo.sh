#!/usr/bin/env bash
# Start backend + frontend statis + tunnel publik untuk demo/rekaman video.
#
#   ./scripts/demo.sh            # tanpa tunnel
#   ./scripts/demo.sh --tunnel   # dengan ngrok (butuh authtoken di ~/.config/ngrok/ngrok.yml)
#
# Ctrl+C untuk stop semuanya.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BACKEND_PORT="${BACKEND_PORT:-8010}"
DEMO_PORT="${DEMO_PORT:-8090}"
DB_PATH="${DB_PATH:-/tmp/kerjole_demo.db}"
USE_TUNNEL=0
[ "${1:-}" = "--tunnel" ] && USE_TUNNEL=1

command -v python3 >/dev/null || { echo "python3 tidak ditemukan" >&2; exit 1; }

echo "==> Backend (FastAPI + Strawberry) :$BACKEND_PORT, db=$DB_PATH"
cd "$ROOT/Backend"
DATABASE_URL="sqlite:///${DB_PATH}" python3 -m uvicorn app.main:app --host 127.0.0.1 --port "$BACKEND_PORT" &
BACKEND_PID=$!

echo "==> Build frontend"
cd "$ROOT/Frontend"
[ -d node_modules ] || npm install --no-audit --no-fund
npm run build >/dev/null

echo "==> Server demo (frontend statis + proxy /graphql dan /uploads) :$DEMO_PORT"
cd "$ROOT"
python3 scripts/demo_server.py --dist "$ROOT/Frontend/dist" --backend "http://127.0.0.1:$BACKEND_PORT" --port "$DEMO_PORT" &
DEMO_PID=$!

NGROK_PID=""
cleanup() {
  [ -n "$NGROK_PID" ] && kill "$NGROK_PID" 2>/dev/null || true
  kill "$DEMO_PID" "$BACKEND_PID" 2>/dev/null || true
}
trap cleanup EXIT INT TERM

for _ in $(seq 1 30); do
  curl -sf "http://127.0.0.1:$BACKEND_PORT/" >/dev/null && break
  sleep 1
done

if [ "$USE_TUNNEL" = "1" ]; then
  if ! command -v ngrok >/dev/null; then
    echo "ngrok tidak terpasang" >&2
    exit 1
  fi
  NGROK_CFG="$(mktemp /tmp/ngrok-demo-XXXX.yml)"
  TOKEN="$(sed -n 's/.*authtoken:[[:space:]]*//p' "$HOME/.config/ngrok/ngrok.yml" | head -1)"
  cat > "$NGROK_CFG" <<EOF
version: "3"
agent:
  authtoken: $TOKEN
tunnels:
  app:
    proto: http
    addr: $DEMO_PORT
  api:
    proto: http
    addr: $BACKEND_PORT
EOF
  ngrok start --all --config "$NGROK_CFG" --log stdout >/tmp/ngrok-demo.log 2>&1 &
  NGROK_PID=$!
  sleep 8
  echo
  echo "=========================================================="
  echo " LINK PUBLIK (ngrok, berubah tiap start)"
  curl -s http://127.0.0.1:4040/api/tunnels | python3 -c "
import sys, json
for t in json.load(sys.stdin).get('tunnels', []):
    print(f\"  {t['name']:4s} {t['public_url']}\")
"
  echo "=========================================================="
fi

echo
echo "==> lokal: http://127.0.0.1:$DEMO_PORT  |  GraphiQL: http://127.0.0.1:$DEMO_PORT/graphql"
echo "==> tekan Ctrl+C untuk stop"
wait
