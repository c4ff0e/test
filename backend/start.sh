#!/bin/sh
set -eu
alembic upgrade head
python -m backend.db.seed
exec python -m backend.main
