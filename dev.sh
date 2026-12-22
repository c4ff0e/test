#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

for tool in docker uv npm; do
    command -v "$tool" >/dev/null || { echo "Не найден $tool" >&2; exit 1; }
done

if [[ ! -f .env ]]; then
    cp .env.example .env
fi

docker compose up -d --wait db
export DB_HOST=127.0.0.1

(
    cd backend
    uv sync --locked
    .venv/bin/alembic upgrade head
    .venv/bin/python -m backend.db.seed
)

if [[ ! -x frontend/node_modules/.bin/next || ! -x frontend/node_modules/.bin/openapi-typescript ]]; then
    (cd frontend && npm ci)
fi

api_url=$(node -p 'require("./frontend/api/env.cjs").apiUrl')

# Separate process groups let Ctrl+C stop npm and its Next.js children together.
set -m
cleanup() {
    for pid in ${backend_pid:-} ${frontend_pid:-}; do
        kill -TERM -- "-$pid" 2>/dev/null || true
    done
    wait || true
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

(cd backend && exec .venv/bin/python -m backend.main) &
backend_pid=$!
(cd frontend && exec npm run dev -- --hostname 127.0.0.1 --port 3000) &
frontend_pid=$!

echo "Frontend: http://127.0.0.1:3000"
echo "Swagger:  $api_url/docs"
echo "Ctrl+C остановит приложения. Для остановки БД: docker compose stop db"

# macOS ships Bash 3.2, which has no wait -n.
while kill -0 "$backend_pid" 2>/dev/null && kill -0 "$frontend_pid" 2>/dev/null; do
    sleep 1
done
if ! kill -0 "$backend_pid" 2>/dev/null; then
    wait "$backend_pid"
else
    wait "$frontend_pid"
fi
