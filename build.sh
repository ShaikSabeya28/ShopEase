#!/usr/bin/env bash
# Render build step: install dependencies and collect static files.
# Migrate/seed also run here so build failures surface early, but the
# start command repeats them because the free-tier filesystem is
# ephemeral and the runtime database starts empty after a restart.
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate --noinput
python manage.py seed_demo
