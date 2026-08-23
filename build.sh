#!/usr/bin/env bash
set -o errexit

echo "Installing dependencies..."
pip install -r requirements.txt

echo "Running migrations..."
python manage.py migrate

echo "Collecting static files..."
python manage.py collectstatic --noinput

echo "Creating/resetting users..."

python manage.py shell <<'PY'
from django.contrib.auth.models import User

users = [
    {
        "username": "admin",
        "email": "admin@gmail.com",
        "password": "Admin@12345",
        "is_staff": True,
        "is_superuser": True,
    },
    {
        "username": "satish",
        "email": "nallurisatishnalluri54321@gmail.com",
        "password": "Satish@12345",
        "is_staff": False,
        "is_superuser": False,
    },
    {
        "username": "jaswanth",
        "email": "nallurijaswanth11@gmail.com",
        "password": "Jaswanth@12345",
        "is_staff": False,
        "is_superuser": False,
    },
]

for data in users:
    user, created = User.objects.get_or_create(
        username=data["username"],
        defaults={
            "email": data["email"],
            "is_staff": data["is_staff"],
            "is_superuser": data["is_superuser"],
        }
    )

    user.email = data["email"]
    user.is_staff = data["is_staff"]
    user.is_superuser = data["is_superuser"]
    user.set_password(data["password"])
    user.save()

    if created:
        print(f"Created user: {data['username']}")
    else:
        print(f"Reset password for user: {data['username']}")

print("All users are ready.")
PY

echo "Importing property data..."

python manage.py loaddata properties_data.json

echo "Build completed successfully."