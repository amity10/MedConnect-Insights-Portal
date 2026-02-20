import os
import subprocess

BASE = "hospital/fixtures/India"

FILES = ["hospitals.json", "departments.json", "doctors.json", "beds.json", "icu.json"]

def load_city(state, city, city_path):
    print(f"\n▶ Loading {city} ({state})")

    for file in FILES:
        file_path = os.path.join(city_path, file)
        if os.path.exists(file_path):
            print(f"   → {file}")
            subprocess.run(["python", "manage.py", "loaddata", file_path])
    
    print(f"✔ Completed {city} ({state})")


def main():
    print("\n🚀 Starting sequential loading of all states (excluding Maharashtra)...")

    for state in os.listdir(BASE):
        if state == "Maharashtra":
            continue

        state_path = os.path.join(BASE, state)
        if not os.path.isdir(state_path):
            continue

        print(f"\n===============================")
        print(f"🟦 STATE: {state}")
        print(f"===============================")

        for city in os.listdir(state_path):
            city_path = os.path.join(state_path, city)
            if os.path.isdir(city_path):
                load_city(state, city, city_path)

    print("\n🎉 ALL STATES LOADED SUCCESSFULLY (EXCEPT MAHARASHTRA)!")


if __name__ == "__main__":
    main()
