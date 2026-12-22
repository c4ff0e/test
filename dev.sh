#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

for tool in docker uv node npm; do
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

frontend_host=$(node --env-file=.env -p 'process.env.FRONTEND_HOST')
frontend_port=$(node --env-file=.env -p 'process.env.FRONTEND_PORT')
api_url=$(node -p 'require("./frontend/api/env.cjs").apiUrl')

# Resolve CORS with shell overrides taking precedence over the root .env.
cors_origins=$(backend/.venv/bin/python -c '
import os
from dotenv import load_dotenv
load_dotenv(".env", override=False)
print(os.environ["BACKEND_CORS_ORIGINS"])
')
export BACKEND_CORS_ORIGINS="$cors_origins"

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
(cd frontend && exec npm run dev -- --hostname "$frontend_host" --port "$frontend_port") &
frontend_pid=$!

echo "Frontend: http://$frontend_host:$frontend_port"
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
