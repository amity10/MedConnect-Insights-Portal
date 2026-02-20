import os
import sys

# Add project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

import django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "medconnect.settings")
django.setup()

from hospital.models import Hospital

REAL_CITY_MAP = {
    "Arunachal Pradesh": ["Itanagar", "Tawang"],
    "Chhattisgarh": ["Raipur", "Bilaspur"],
    "Delhi": ["New Delhi", "Dwarka"],
    "Goa": ["Panaji", "Margao"],
    "Haryana": ["Gurgaon", "Faridabad"],
    "Jharkhand": ["Ranchi", "Jamshedpur"],
    "Manipur": ["Imphal", "Churachandpur"],
    "Mizoram": ["Aizawl", "Lunglei"],
    "Nagaland": ["Kohima", "Dimapur"],
    "Sikkim": ["Gangtok", "Namchi"],
    "Tripura": ["Agartala", "Udaipur"],
}

updated = 0

for state, cities in REAL_CITY_MAP.items():
    queryset = Hospital.objects.filter(city=state)

    for i, hospital in enumerate(queryset):
        new_city = cities[i % 2]
        hospital.city = new_city
        hospital.save()
        updated += 1

print(f"✔ Updated {updated} hospitals with real city names!")
