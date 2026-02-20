# scripts/add_doctors.py
import os
import sys
import random

# --- auto-detect project root and Django settings module ---
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, PROJECT_ROOT)

# find the folder that contains settings.py
project_pkg = None
for name in os.listdir(PROJECT_ROOT):
    candidate = os.path.join(PROJECT_ROOT, name)
    if os.path.isdir(candidate) and os.path.exists(os.path.join(candidate, "settings.py")):
        project_pkg = name
        break

if not project_pkg:
    raise SystemExit("ERROR: can't find Django project package (folder with settings.py) in project root.")

os.environ.setdefault("DJANGO_SETTINGS_MODULE", f"{project_pkg}.settings")

import django
django.setup()

from hospital.models import Department, Doctor

FIRST_NAMES = [
    "Amit", "Rohit", "Sanjay", "Priya", "Anita", "Radhika", "Kiran", "Mehul",
    "Sneha", "Kavita", "Deepak", "Harsha", "Anjali", "Nikhil", "Ritesh"
]

LAST_NAMES = [
    "Sharma", "Verma", "Patel", "Yadav", "Rao", "Chavan", "Pillai", "Joshi",
    "Mehta", "Khan", "Deshmukh", "Bhatia", "Gowda", "Kulkarni"
]

OPD_TIMINGS = [
    "9 AM - 1 PM", "10 AM - 4 PM", "12 PM - 6 PM", "3 PM - 7 PM"
]

created = 0

# iterate departments and ensure at least 2 doctors per department
for dept in Department.objects.select_related('hospital').all():
    current_count = Doctor.objects.filter(department=dept).count()
    if current_count >= 2:
        continue

    required = 2 - current_count
    for _ in range(required):
        Doctor.objects.create(
            name=f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}",
            hospital=dept.hospital,
            department=dept,
            is_on_duty=random.choice([True, False]),
            opd_timing=random.choice(OPD_TIMINGS),
        )
        created += 1

print(f"✔ Added {created} new doctors successfully!")
