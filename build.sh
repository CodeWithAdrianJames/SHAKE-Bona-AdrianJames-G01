#!/usr/bin/env bash
# Render build command: install dependencies, collect static assets for
# WhiteNoise, apply migrations, and idempotently seed the demo data.
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate
python manage.py seed_demo
