import json
import os
import random
from faker import Faker
from datetime import datetime

fake = Faker("en_IN")

# -----------------------------
# CONFIG
# -----------------------------

CITY = "Mumbai"
STATE = "Maharashtra"

# Realistic hospital count for Mumbai
TOTAL_HOSPITALS = random.randint(12, 20)

# -----------------------------
# REALISTIC HOSPITAL NAME GENERATOR
# -----------------------------
HOSPITAL_NAME_PREFIXES = [
    "Lifeline", "Sunrise", "CityCare", "Metro", "Global", "Apex", "Unity",
    "Heritage", "Noble", "Prime", "Galaxy", "Fortune", "Holy Spirit", "Hope",
    "Faith", "Horizon", "Silver Oak", "Royal", "Guardian", "Trinity",
    "Lotus", "Seven Star", "Sterling", "Sri Sai", "Angel", "Bloom", "Pulse"
]

HOSPITAL_NAME_SUFFIXES = [
    "Hospital", "Multispeciality Hospital", "Medical Center", "Clinic",
    "Health Institute", "Super Specialty Hospital", "Care Hospital"
]

def generate_hospital_name():
    return f"{random.choice(HOSPITAL_NAME_PREFIXES)} {random.choice(HOSPITAL_NAME_SUFFIXES)}"


# -----------------------------
# DEPARTMENTS
# -----------------------------
DEPARTMENT_POOL = [
    "Cardiology", "Neurology", "Orthopedics", "Pediatrics", "ENT", "Dermatology", 
    "Oncology", "Radiology", "General Medicine", "Nephrology", "Gastroenterology",
    "Ophthalmology", "Psychiatry", "Urology", "Pulmonology"
]

# -----------------------------
# OPD TIMINGS
# -----------------------------
OPD_TIMINGS = [
    "09:00-13:00", "10:00-14:00", "14:00-18:00",
    "08:30-12:30", "11:00-16:00", "16:00-20:00"
]

# -----------------------------
# WARD TYPES
# -----------------------------
WARD_TYPES = ["General", "Private", "Maternity", "Pediatric", "Surgical"]

# -----------------------------
# REAL LOCALITY → CORRECT PINCODE
# -----------------------------
MUMBAI_LOCALITY_PINCODES = {
    "Andheri East": 400069,
    "Andheri West": 400058,
    "Bandra East": 400051,
    "Bandra West": 400050,
    "Borivali West": 400092,
    "Borivali East": 400066,
    "Malad West": 400064,
    "Ghatkopar East": 400077,
    "Ghatkopar West": 400086,
    "Chembur": 400071,
    "Kurla East": 400024,
    "Kurla West": 400070,
    "Powai": 400076,
    "Kandivali West": 400067,
    "Jogeshwari West": 400102,
    "Jogeshwari East": 400060,
    "Vile Parle East": 400057,
    "Vile Parle West": 400056,
    "Mulund": 400080,
    "Marine Lines": 400020,
    "Colaba": 400005,
    "Dadar West": 400028,
    "Dadar East": 400014,
    "Charni Road": 400004,
    "Grant Road": 400007
}

LOCALITIES = list(MUMBAI_LOCALITY_PINCODES.keys())

# Mumbai lat/long realistic range
MUMBAI_LAT_RANGE = (18.90, 19.30)
MUMBAI_LNG_RANGE = (72.75, 72.99)

# -----------------------------
# CREATE FOLDER
# -----------------------------
FOLDER = "hospital/fixtures/Maharashtra/Mumbai"
os.makedirs(FOLDER, exist_ok=True)

# -----------------------------
# GENERATOR
# -----------------------------
def generate_mumbai_fixtures():

    hospital_pk = 1
    department_pk = 1
    doctor_pk = 1
    bed_pk = 1
    icu_pk = 1

    hospital_list = []
    department_list = []
    doctor_list = []
    bed_list = []
    icu_list = []

    for _ in range(TOTAL_HOSPITALS):

        # ------------------------
        # REAL ADDRESS GENERATION
        # ------------------------
        locality = random.choice(LOCALITIES)
        pincode = MUMBAI_LOCALITY_PINCODES[locality]

        address = (
            f"{fake.building_number()} {fake.street_name()}, "
            f"{locality}, {CITY} - {pincode}"
        )

        # ------------------------
        # HOSPITAL
        # ------------------------
        hospital = {
            "model": "hospital.hospital",
            "pk": hospital_pk,
            "fields": {
                "name": generate_hospital_name(),
                "registration_number": fake.uuid4(),
                "address": address,
                "city": CITY,
                "state": STATE,
                "pincode": pincode,
                "phone": fake.phone_number(),
                "email": fake.email(),
                "latitude": round(random.uniform(*MUMBAI_LAT_RANGE), 6),
                "longitude": round(random.uniform(*MUMBAI_LNG_RANGE), 6),
                "is_emergency_available": random.choice([True, False]),
                "created_at": datetime.now().isoformat(),
                "updated_at": datetime.now().isoformat()
            }
        }
        hospital_list.append(hospital)

        # ------------------------
        # DEPARTMENTS
        # ------------------------
        department_count = random.randint(5, 12)
        used_departments = random.sample(DEPARTMENT_POOL, department_count)

        hospital_departments = []
        for dept in used_departments:
            dept_data = {
                "model": "hospital.department",
                "pk": department_pk,
                "fields": {
                    "hospital": hospital_pk,
                    "name": dept,
                    "floor": f"Floor {random.randint(1, 5)}",
                    "services": f"Facilities and treatments in {dept}."
                }
            }
            department_list.append(dept_data)
            hospital_departments.append(department_pk)
            department_pk += 1

        # ------------------------
        # DOCTORS
        # ------------------------
        for dept_id in hospital_departments:

            doctor_count = random.randint(1, 6)

            for _ in range(doctor_count):
                doctor = {
                    "model": "hospital.doctor",
                    "pk": doctor_pk,
                    "fields": {
                        "hospital": hospital_pk,
                        "department": dept_id,
                        "name": fake.name(),
                        "qualification": random.choice(["MBBS", "MD", "MS", "DM", "DNB"]),
                        "specialization": department_list[dept_id - 1]["fields"]["name"],
                        "experience_years": random.randint(1, 30),
                        "contact_number": fake.phone_number(),
                        "is_on_duty": random.choice([True, False]),
                        "opd_timing": random.choice(OPD_TIMINGS),
                        "created_at": datetime.now().isoformat(),
                    }
                }
                doctor_list.append(doctor)
                doctor_pk += 1

        # ------------------------
        # BEDS
        # ------------------------
        ward_count = random.randint(2, 4)

        for _ in range(ward_count):
            total = random.randint(20, 150)
            available = random.randint(0, total)

            bed = {
                "model": "hospital.bedavailability",
                "pk": bed_pk,
                "fields": {
                    "hospital": hospital_pk,
                    "ward_name": random.choice(WARD_TYPES),
                    "total_beds": total,
                    "available_beds": available,
                    "last_updated": datetime.now().isoformat()
                }
            }
            bed_list.append(bed)
            bed_pk += 1

        # ------------------------
        # ICU STATUS
        # ------------------------
        total_icu = random.randint(5, 20)
        available_icu = random.randint(0, total_icu)

        icu = {
            "model": "hospital.icustatus",
            "pk": icu_pk,
            "fields": {
                "hospital": hospital_pk,
                "total_icu_beds": total_icu,
                "available_icu_beds": available_icu,
                "ventilators_available": random.randint(1, 10),
                "last_updated": datetime.now().isoformat()
            }
        }
        icu_list.append(icu)
        icu_pk += 1

        hospital_pk += 1

    # -----------------------------
    # SAVE JSON FILES
    # -----------------------------
    with open(f"{FOLDER}/hospitals.json", "w") as f:
        json.dump(hospital_list, f, indent=4)

    with open(f"{FOLDER}/departments.json", "w") as f:
        json.dump(department_list, f, indent=4)

    with open(f"{FOLDER}/doctors.json", "w") as f:
        json.dump(doctor_list, f, indent=4)

    with open(f"{FOLDER}/beds.json", "w") as f:
        json.dump(bed_list, f, indent=4)

    with open(f"{FOLDER}/icu.json", "w") as f:
        json.dump(icu_list, f, indent=4)

    print("\n✔ Realistic Mumbai fixture files generated successfully!")



if __name__ == "__main__":
    generate_mumbai_fixtures()
