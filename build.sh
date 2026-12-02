#!/usr/bin/env bash
set -o errexit   # exit immediately if any command fails

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate
python manage.py seed_demo_user   # recreate the demo login on a fresh database
