import os
import sys

# Get project root (folder containing manage.py)
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Add project root to Python path
sys.path.append(PROJECT_ROOT)

# Correct Django settings module
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "medconnect.settings")

import django
django.setup()


import os
import django

# Setup Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "medconnect.settings")
django.setup()

from hospital.models import Hospital, Department

MANDATORY = [
    "General Medicine",
    "Cardiology",
    "Pulmonology",
    "Orthopedics",
    "Gynecology",
    "Pediatrics",
    "Neurology",
    "Urology",
]

MAIN_CITIES = [
    "Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Kolkata",
    "Pune", "Ahmedabad", "Jaipur", "Lucknow", "Nagpur", "Indore",
    "Patna", "Bhopal", "Surat", "Coimbatore", "Thane", "Nashik",
    "Chandigarh", "Ludhiana", "Guwahati", "Bhubaneswar", "Mysuru",
    "Aurangabad", "Shillong", "Tura"
]

created_count = 0

for city in MAIN_CITIES:
    hospitals = Hospital.objects.filter(city__iexact=city)

    for hospital in hospitals:
        existing = set(
            Department.objects.filter(hospital=hospital).values_list("name", flat=True)
        )

        # Add missing departments
        for dept in MANDATORY:
            if dept not in existing:
                Department.objects.create(
                    name=dept,
                    hospital=hospital,
                    floor="Ground Floor"
                )
                created_count += 1

print(f"\n✓ Added {created_count} missing mandatory departments across major cities.\n")
