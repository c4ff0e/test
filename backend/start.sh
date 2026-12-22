#!/bin/sh
set -eu
alembic upgrade head
python -m backend.db.seed
exec uvicorn backend.main:app --host 0.0.0.0 --port 8000
