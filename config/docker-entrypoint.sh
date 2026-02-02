#!/bin/bash
set -e # Exit on first fail

export PYTHONUNBUFFERED=0
source /producer-app/venv/bin/activate

case "$1" in
producer)
  alembic upgrade head
  echo ================ Start server ================
  exec uvicorn main:app --host 0.0.0.0 --port 8000 --loop=asyncio --reload
  ;;
*)
  $@
  ;;
esac
