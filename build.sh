#!/usr/bin/env bash
set -o errexit

echo "Installing dependencies..."
pip install -r requirements.txt

echo "Running migrations..."
python manage.py migrate

echo "Collecting static files..."
python manage.py collectstatic --noinput

echo "Creating default user if needed..."
python manage.py shell <<'PY'
from django.contrib.auth.models import User

if not User.objects.filter(id=1).exists():
    User.objects.create_user(
        id=1,
        username="admin",
        email="admin@example.com",
        password="Admin@12345"
    )
    print("User ID 1 created.")
else:
    print("User ID 1 already exists.")
PY

echo "Importing property data..."
python manage.py loaddata properties_data.json

echo "Build completed successfully."