#!/usr/bin/env bash
set -o errexit

echo "Installing dependencies..."
pip install -r requirements.txt

echo "Running migrations..."
python manage.py migrate

echo "Collecting static files..."
python manage.py collectstatic --noinput

echo "Creating/updating users..."

python manage.py shell <<'PY'
from django.contrib.auth.models import User

users = [
    {
        "id": 1,
        "username": "admin",
        "email": "admin@gmail.com",
        "password": "Admin@12345",
        "is_staff": True,
        "is_superuser": True,
    },
    {
        "id": 2,
        "username": "satish",
        "email": "nallurisatishnalluri54321@gmail.com",
        "password": "Satish@12345",
        "is_staff": False,
        "is_superuser": False,
    },
    {
        "id": 3,
        "username": "jaswanth",
        "email": "nallurijaswanth11@gmail.com",
        "password": "Jaswanth@12345",
        "is_staff": False,
        "is_superuser": False,
    },
]

for data in users:
    user, created = User.objects.update_or_create(
        id=data["id"],
        defaults={
            "username": data["username"],
            "email": data["email"],
            "is_staff": data["is_staff"],
            "is_superuser": data["is_superuser"],
            "is_active": True,
        },
    )

    user.set_password(data["password"])
    user.save()

    if created:
        print(f"Created user: {data['username']}")
    else:
        print(f"Updated user: {data['username']}")

print("All users are ready.")
PY

echo "Importing property data..."

python manage.py loaddata properties_data.json

echo "Build completed successfully."