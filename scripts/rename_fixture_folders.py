import os
import shutil

BASE_PATH = "hospital/fixtures/India"

CITY_MAP = {
    "Arunachal_Pradesh": {
        "Arunachal_Pradesh_City1": "Itanagar",
        "Arunachal_Pradesh_City2": "Tawang",
    },
    "Chhattisgarh": {
        "Chhattisgarh_City1": "Raipur",
        "Chhattisgarh_City2": "Bilaspur",
    },
    "Delhi": {
        "Delhi_City1": "New_Delhi",
        "Delhi_City2": "Dwarka",
    },
    "Goa": {
        "Goa_City1": "Panaji",
        "Goa_City2": "Margao",
    },
    "Haryana": {
        "Haryana_City1": "Gurgaon",
        "Haryana_City2": "Hisar",
    },
    "Jharkhand": {
        "Jharkhand_City1": "Ranchi",
        "Jharkhand_City2": "Jamshedpur",
    },
    "Madhya_Pradesh": {
        "Madhya_Pradesh_City1": "Bhopal",
        "Madhya_Pradesh_City2": "Indore",
    },
    "Manipur": {
        "Manipur_City1": "Imphal",
        "Manipur_City2": "Churachandpur",
    },
    "Meghalaya": {
        "Meghalaya_City1": "Shillong",
        "Meghalaya_City2": "Tura",
    },
    "Mizoram": {
        "Mizoram_City1": "Aizawl",
        "Mizoram_City2": "Lunglei",
    },
    "Nagaland": {
        "Nagaland_City1": "Kohima",
        "Nagaland_City2": "Dimapur",
    },
    "Sikkim": {
        "Sikkim_City1": "Gangtok",
        "Sikkim_City2": "Namchi",
    },
    "Tripura": {
        "Tripura_City1": "Agartala",
        "Tripura_City2": "Udaipur",
    }
}

def rename_folders():
    for state, mapping in CITY_MAP.items():
        state_path = os.path.join(BASE_PATH, state)
        if not os.path.isdir(state_path):
            print(f"[SKIP] State not found: {state_path}")
            continue

        for old_folder, new_folder in mapping.items():
            old_path = os.path.join(state_path, old_folder)
            new_path = os.path.join(state_path, new_folder)

            if not os.path.isdir(old_path):
                print(f"[SKIP] Missing folder: {old_path}")
                continue

            print(f"[RENAMED] {old_path} → {new_path}")
            shutil.move(old_path, new_path)

if __name__ == "__main__":
    rename_folders()
    print("\n✔ All folder renaming completed safely!")
