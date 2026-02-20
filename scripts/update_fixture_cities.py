import os
import json

# ---- CITY MAPPING ----
CITY_MAP = {
    "Arunachal Pradesh_City1": "Itanagar",
    "Arunachal Pradesh_City2": "Tawang",

    "Chhattisgarh_City1": "Raipur",
    "Chhattisgarh_City2": "Bilaspur",

    "UnionTerritory_Delhi_City1": "New Delhi",
    "UnionTerritory_Delhi_City2": "Dwarka",

    "Goa_City1": "Panaji",
    "Goa_City2": "Margao",

    "Haryana_City1": "Gurgaon",
    "Haryana_City2": "Faridabad",

    "Jharkhand_City1": "Ranchi",
    "Jharkhand_City2": "Jamshedpur",

    "Madhya Pradesh_City1": "Bhopal",
    "Madhya Pradesh_City2": "Indore",

    "Manipur_City1": "Imphal",
    "Manipur_City2": "Churachandpur",

    "Meghalaya_City1": "Shillong",
    "Meghalaya_City2": "Tura",

    "Mizoram_City1": "Aizawl",
    "Mizoram_City2": "Lunglei",

    "Nagaland_City1": "Kohima",
    "Nagaland_City2": "Dimapur",

    "Sikkim_City1": "Gangtok",
    "Sikkim_City2": "Namchi",

    "Tripura_City1": "Agartala",
    "Tripura_City2": "Udaipur",
}

FIXTURE_ROOT = "hospital/fixtures/India"


def fix_file(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except:
        print(f"[SKIPPED - INVALID JSON] {path}")
        return False

    updated = False

    for item in data:
        # Skip non-hospital models
        if item.get("model") != "hospital.hospital":
            continue

        fields = item.get("fields", {})

        city = fields.get("city")
        address = fields.get("address")

        # Skip entries that don’t have city or address
        if not city or not address:
            continue

        if city in CITY_MAP:
            new_city = CITY_MAP[city]

            fields["city"] = new_city
            fields["address"] = address.replace(city, new_city)

            updated = True

    if updated:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

        print(f"[UPDATED CITY DATA] {path}")

    return updated


def rename_file(path):
    dirname, filename = os.path.split(path)

    for dummy, real in CITY_MAP.items():
        if dummy in filename:
            new_filename = filename.replace(dummy, real + ".json")
            new_path = os.path.join(dirname, new_filename)

            try:
                os.rename(path, new_path)
                print(f"[RENAMED FILE] {filename} → {new_filename}")
                return new_path
            except:
                print(f"[ERROR RENAMING FILE] {filename}")

    return path


def walk_and_update():
    for root, dirs, files in os.walk(FIXTURE_ROOT):
        for file in files:
            if file.endswith(".json"):
                full_path = os.path.join(root, file)

                updated = fix_file(full_path)

                if updated:
                    rename_file(full_path)


if __name__ == "__main__":
    walk_and_update()
    print("\n✔ DONE! All dummy cities updated & files renamed safely.\n")
