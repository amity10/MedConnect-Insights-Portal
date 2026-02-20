# scripts/add_beds.py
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

from hospital.models import Hospital, BedAvailability

created = 0

for hospital in Hospital.objects.all():
    # skip if already has a BedAvailability row
    if BedAvailability.objects.filter(hospital=hospital).exists():
        continue

    total_beds = random.randint(50, 200)
    available = random.randint(max(1, int(total_beds * 0.05)), total_beds)  # at least a few available

    BedAvailability.objects.create(
        hospital=hospital,
        ward_name="General Ward",
        total_beds=total_beds,
        available_beds=available,
    )
    created += 1

print(f"✔ Added bed availability for {created} hospitals!")
