import os

base = "hospital/fixtures/Maharashtra"

# List all city folders
cities = [d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d))]

for city in cities:
    city_path = os.path.join(base, city)

    print(f"\n=== Loading fixtures for {city} ===")

    files = [
        "hospitals.json",
        "departments.json",
        "doctors.json",
        "beds.json",
        "icu.json"
    ]

    for f in files:
        fixture_path = os.path.join(city_path, f)

        if os.path.exists(fixture_path):
            print(f"→ Loading {fixture_path}")
            os.system(f'python manage.py loaddata "{fixture_path}"')
        else:
            print(f"⚠ Missing: {fixture_path}")

print("\n✔ All cities loaded successfully!")
