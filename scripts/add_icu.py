# scripts/add_icu.py
import os
import sys
import random

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, PROJECT_ROOT)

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

from hospital.models import Hospital, ICUStatus

created = 0

for hospital in Hospital.objects.all():
    if ICUStatus.objects.filter(hospital=hospital).exists():
        continue

    total_icu = random.randint(3, 20)
    available = random.randint(0, total_icu)
    ventilators = random.randint(0, total_icu)

    ICUStatus.objects.create(
        hospital=hospital,
        total_icu_beds=total_icu,
        available_icu_beds=available,
        ventilators_available=ventilators,
    )
    created += 1

print(f"✔ Added ICU availability for {created} hospitals!")
