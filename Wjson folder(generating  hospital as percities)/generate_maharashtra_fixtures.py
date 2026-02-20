# generate_maharashtra_fixtures.py
import json
import os
import random
from faker import Faker
from datetime import datetime

fake = Faker("en_IN")

# -----------------------------
# GLOBAL CONFIG
# -----------------------------
STATE = "Maharashtra"

# Hospital name generator
HOSPITAL_NAME_PREFIXES = [
    "Lifeline", "Sunrise", "CityCare", "Metro", "Global", "Apex", "Unity",
    "Heritage", "Noble", "Prime", "Galaxy", "Fortune", "Hope", "Faith",
    "Horizon", "Silver Oak", "Royal", "Guardian", "Trinity", "Lotus",
    "Sterling", "Sri Sai", "Angel", "Bloom", "Pulse"
]
HOSPITAL_NAME_SUFFIXES = [
    "Hospital", "Multispeciality Hospital", "Medical Center", "Clinic",
    "Health Institute", "Super Specialty Hospital", "Care Hospital"
]
def hospital_name():
    return f"{random.choice(HOSPITAL_NAME_PREFIXES)} {random.choice(HOSPITAL_NAME_SUFFIXES)}"

DEPARTMENT_POOL = [
    "Cardiology", "Neurology", "Orthopedics", "Pediatrics", "ENT", "Dermatology",
    "Oncology", "Radiology", "General Medicine", "Nephrology", "Gastroenterology",
    "Ophthalmology", "Psychiatry", "Urology", "Pulmonology"
]

OPD_TIMINGS = [
    "09:00-13:00", "10:00-14:00", "14:00-18:00",
    "08:30-12:30", "11:00-16:00", "16:00-20:00"
]

WARD_TYPES = ["General", "Private", "Maternity", "Pediatric", "Surgical"]

# -----------------------------
# CITY CONFIG (localities, pincodes, lat/lng ranges, hospital counts)
# (as used before; hospitals_range adjusted)
# -----------------------------
CITY_CONFIG = {
    "Mumbai": {
        "localities": ["Andheri East","Andheri West","Bandra West","Bandra East","Colaba","Dadar","Powai","Ghatkopar","Chembur","Kandivali"],
        "pincodes": [400058,400050,400076,400077,400005,400014,400064,400068,400071,400066],
        "lat_range": (18.90, 19.30), "lng_range": (72.75,72.99),
        "hospitals_range": (18,20)
    },
    "Pune": {
        "localities": ["Shivajinagar","Kothrud","Baner","Hadapsar","Hinjewadi","FC Road","Wakad","Kalyani Nagar"],
        "pincodes": [411005,411038,411045,411028,411057,411004,411057,411014],
        "lat_range": (18.45,18.65), "lng_range": (73.75,73.95),
        "hospitals_range": (8,15)
    },
    "Nagpur": {
        "localities": ["Dharampeth","Sitabuldi","Mankapur","Civil Lines","Ramdaspeth"],
        "pincodes": [440001,440012,440015,440018,440010],
        "lat_range": (21.6,21.9), "lng_range": (79.0,79.3),
        "hospitals_range": (6,12)
    },
    "Nashik": {
        "localities": ["Malhar Peth","Upnagar","Satpur","Trimbak Road","Gangapur"],
        "pincodes": [422001,422007,422010,422005,422013],
        "lat_range": (19.9,20.1), "lng_range": (73.7,74.1),
        "hospitals_range": (5,10)
    },
    "Thane": {
        "localities": ["Wagle Estate","Vartak Nagar","Bhiwandi Road","Majiwada","Ghodbunder"],
        "pincodes": [400601,400607,400602,400601,400615],
        "lat_range": (19.0,19.3), "lng_range": (72.9,73.2),
        "hospitals_range": (6,12)
    },
    "Navi Mumbai": {
        "localities": ["Vashi","Nerul","Belapur","Kharghar","Airoli"],
        "pincodes": [400703,400706,400614,410210,400708],
        "lat_range": (19.0,19.1), "lng_range": (72.95,73.1),
        "hospitals_range": (5,10)
    },
    # smaller / medium cities (generic streets okay)
    "Aurangabad": {
        "localities": ["CIDCO","Camp","Garkheda","Waluj"],
        "pincodes": [431001,431136,431003,431133],
        "lat_range": (19.8,19.98), "lng_range": (75.2,75.5),
        "hospitals_range": (4,8)
    },
    "Solapur": {
        "localities": ["Sangola Road","Cantonment","Santacruz","Umerkhadi"],
        "pincodes": [413001,413003,413006],
        "lat_range": (17.6,17.8), "lng_range": (75.8,76.0),
        "hospitals_range": (3,7)
    },
    "Kolhapur": {
        "localities": ["Shahu Market","Shivaji Nagar","Gokul","Udyamnagar"],
        "pincodes": [416001,416006,416004],
        "lat_range": (16.7,16.9), "lng_range": (74.15,74.5),
        "hospitals_range": (4,8)
    },
    # ... keep other cities from your previous config ...
    "Amravati": {"localities": ["Cotton Market","Nirala Nagar","Badnera"], "pincodes":[444601,444602,444701], "lat_range":(20.9,21.2), "lng_range":(77.6,78.0), "hospitals_range":(3,6)},
    "Nanded": {"localities": ["Nath Pai Chowk","Brahmpuri","Kautha"], "pincodes":[431602,431601,431604], "lat_range":(19.0,19.3), "lng_range":(77.0,77.5), "hospitals_range":(2,5)},
    "Jalgaon": {"localities": ["Raver Road","Bhonsala","Viladghat"], "pincodes":[425001,425002], "lat_range":(21.0,21.1), "lng_range":(75.4,75.7), "hospitals_range":(2,5)},
    "Akola": {"localities": ["Jalgaon Road","Shivaji Chowk","Kotha Peth"], "pincodes":[444001,444002], "lat_range":(20.7,20.8), "lng_range":(76.9,77.2), "hospitals_range":(1,4)},
    "Ahmednagar": {"localities": ["Shaniwar Peth","Nagar Road","Kopargaon Road"], "pincodes":[414001,414003], "lat_range":(19.0,19.2), "lng_range":(74.3,74.9), "hospitals_range":(2,5)},
    "Latur": {"localities": ["Umavinagar","Nalegaon","Mekhtar Pura"], "pincodes":[413512,413531], "lat_range":(18.2,18.5), "lng_range":(76.5,76.9), "hospitals_range":(1,4)},
    "Jalna": {"localities": ["MIDC","Bazars","Station Road"], "pincodes":[431203], "lat_range":(19.8,20.0), "lng_range":(75.8,76.0), "hospitals_range":(1,4)},
    "Dhule": {"localities": ["Nashik Road","RBI Colony","Shivaji Chowk"], "pincodes":[424001,424002], "lat_range":(20.75,20.95), "lng_range":(74.7,75.1), "hospitals_range":(1,4)},
    "Gondia": {"localities": ["Mahatma Nagar","Panchayat Road","Station Area"], "pincodes":[441601,441614], "lat_range":(20.9,21.2), "lng_range":(80.0,80.4), "hospitals_range":(1,3)},
    "Miraj": {"localities": ["Bajrang Chowk","Shirdi Road","Ring Road"], "pincodes":[416410], "lat_range":(16.8,17.0), "lng_range":(74.6,74.9), "hospitals_range":(1,3)},
    "Sangli": {"localities": ["Near Bus Stand","Zilla Parishad","College Road"], "pincodes":[416416], "lat_range":(16.8,16.9), "lng_range":(74.5,74.9), "hospitals_range":(1,3)},
    "Satara": {"localities": ["Wadgoan Road","Mahabaleshwar Road","Bazaar"], "pincodes":[415001,415002], "lat_range":(17.6,17.8), "lng_range":(73.9,74.2), "hospitals_range":(1,4)},
    "Ratnagiri": {"localities": ["Mandai Road","Velneshwar","Dapoli Road"], "pincodes":[415612,415639], "lat_range":(16.9,17.1), "lng_range":(73.2,73.5), "hospitals_range":(1,3)},
    "Sindhudurg": {"localities": ["Kudal","Sawantwadi","Malvan"], "pincodes":[416520,416606,416602], "lat_range":(16.0,16.5), "lng_range":(73.4,73.9), "hospitals_range":(1,3)},
    "Palghar": {"localities": ["Dahanu","Vasai","Palghar Town"], "pincodes":[401404,401208], "lat_range":(19.5,19.9), "lng_range":(72.6,73.0), "hospitals_range":(1,4)},
    "Raigad": {"localities": ["Alibag","Panvel","Pen"], "pincodes":[402201,410206,402107], "lat_range":(18.5,18.9), "lng_range":(72.9,73.4), "hospitals_range":(1,4)},
    "Osmanabad": {"localities": ["Tuljapur Road","Manjra Road","Bazaar"], "pincodes":[413501,413503], "lat_range":(18.0,18.5), "lng_range":(76.0,76.6), "hospitals_range":(1,3)},
    "Buldhana": {"localities": ["Malkapur Road","District Road","Market Area"], "pincodes":[443001,443102], "lat_range":(20.0,20.4), "lng_range":(76.0,76.5), "hospitals_range":(1,3)},
    "Washim": {"localities": ["Old Bus Stand","Main Road","Station Road"], "pincodes":[444505,444501], "lat_range":(20.0,20.4), "lng_range":(77.5,78.0), "hospitals_range":(1,2)},
    "Nandurbar": {"localities": ["Shahada Road","Market Road","Police Chowk"], "pincodes":[425412], "lat_range":(21.0,21.4), "lng_range":(74.1,74.6), "hospitals_range":(1,2)},
    "Beed": {"localities": ["Old City","Bazaar Road","Station Area"], "pincodes":[431122], "lat_range":(18.8,19.2), "lng_range":(75.6,76.1), "hospitals_range":(1,3)},
    "Hingoli": {"localities": ["Town Center","Market Road","Highway"], "pincodes":[431513], "lat_range":(19.6,19.9), "lng_range":(77.0,77.6), "hospitals_range":(1,2)},
    "Parbhani": {"localities": ["Jinta Chowk","Old Bus Stand","Court Road"], "pincodes":[431401], "lat_range":(19.1,19.3), "lng_range":(76.6,77.0), "hospitals_range":(1,3)},
    "Sambhajinagar": {"localities": ["CIDCO","Camp","Waluj"], "pincodes":[431001,431003,431136], "lat_range":(19.8,19.98), "lng_range":(75.2,75.5), "hospitals_range":(3,6)},
    "Amalner": {"localities": ["Main Road","Station","Bazaar"], "pincodes":[425401], "lat_range":(21.0,21.4), "lng_range":(74.2,74.6), "hospitals_range":(1,2)},
    "PalgharTown": {"localities": ["Town Center","Market","Station"], "pincodes":[401404], "lat_range":(19.6,19.9), "lng_range":(72.7,73.0), "hospitals_range":(1,3)},
    "Raver": {"localities":["Main Road","Market"], "pincodes":[425508], "lat_range":(21.0,21.2), "lng_range":(75.9,76.1), "hospitals_range":(1,2)},
    "Chandrapur": {"localities":["Ganj","MIDC","Station"], "pincodes":[442401,442402], "lat_range":(19.9,20.1), "lng_range":(79.0,79.5), "hospitals_range":(1,3)},
    "Wardha": {"localities":["Gandhi Chowk","Station","College Road"], "pincodes":[442001], "lat_range":(20.0,20.3), "lng_range":(78.5,78.8), "hospitals_range":(1,3)}
}

# -----------------------------
# REAL STREET LISTS for major cities (Option A1)
# -----------------------------
STREET_CONFIG = {
    "Mumbai": [
        "SV Road", "Link Road", "Western Express Highway", "LBS Marg", "Sion Trombay Road",
        "Pedder Road", "Hill Road", "Dr Annie Besant Road", "Nepean Sea Road",
        "Juhu Tara Road", "Mahakali Caves Road", "Andheri Kurla Road", "Carter Road",
        "GMLR Road", "Marine Drive"
    ],
    "Navi Mumbai": [
        "Palm Beach Road", "Sion-Panvel Highway", "Sector 20 Road", "Kharghar Hills Road",
        "Nerul East Road", "Vashi Road", "Seawood Road"
    ],
    "Thane": [
        "Ghodbunder Road", "Pokhran Road", "Eastern Express Highway", "Panchpakhadi Road",
        "Kapurbawdi Road", "Gokhale Road"
    ],
    "Pune": [
        "FC Road", "JM Road", "Baner Road", "Sinhagad Road", "Nagar Road", "Satara Road",
        "Karve Road", "MG Road", "Pashan Road"
    ],
    "Nagpur": [
        "Wardha Road", "NH 53", "Amravati Road", "Sitabuldi Road", "Ramdaspeth Road",
        "Gandhibagh Road"
    ],
    "Nashik": [
        "Trimbak Road", "Gangapur Road", "College Road", "Nashik-Pune Road",
        "Satpur Road", "Old Agra Road"
    ]
}

# generic streets for smaller towns
GENERIC_STREETS = ["Main Road", "Station Road", "Market Road", "College Road", "Hospital Road", "Temple Road"]

# -----------------------------
# MAIN GENERATOR
# -----------------------------
BASE_FOLDER = "hospital/fixtures/Maharashtra"

def ensure_folder(path):
    if not os.path.exists(path):
        os.makedirs(path, exist_ok=True)

def pick_street_for_city(city):
    if city in STREET_CONFIG:
        return random.choice(STREET_CONFIG[city])
    else:
        return random.choice(GENERIC_STREETS)

def generate_all_cities():
    ensure_folder(BASE_FOLDER)

    # Global PK counters so object PKs are unique across all files
    hospital_pk = 1
    department_pk = 1
    doctor_pk = 1
    bed_pk = 1
    icu_pk = 1

    CITIES = list(CITY_CONFIG.keys())

    for city in CITIES:
        cfg = CITY_CONFIG[city]
        city_folder = os.path.join(BASE_FOLDER, city.replace(" ", "_"))
        ensure_folder(city_folder)

        hospitals = []
        departments = []
        doctors = []
        beds = []
        icus = []

        # how many hospitals to create for this city
        h_min, h_max = cfg.get("hospitals_range", (1,3))
        total_hospitals = random.randint(h_min, h_max)

        lat_min, lat_max = cfg.get("lat_range", (18.0, 20.0))
        lng_min, lng_max = cfg.get("lng_range", (72.0, 76.0))

        localities = cfg.get("localities", ["Central"])
        pincodes = cfg.get("pincodes", [int(str(random.randint(400000, 440000)))])

        for _ in range(total_hospitals):
            locality = random.choice(localities)
            pincode = random.choice(pincodes)

            # choose a street: real for major cities, generic for smaller
            street = pick_street_for_city(city)
            # safe fake building number
            building_no = fake.building_number()

            address = f"{building_no} {street}, {locality}, {city} - {pincode}"

            hospital_obj = {
                "model": "hospital.hospital",
                "pk": hospital_pk,
                "fields": {
                    "name": hospital_name(),
                    "registration_number": fake.uuid4(),
                    "address": address,
                    "city": city,
                    "state": STATE,
                    "pincode": pincode,
                    "phone": fake.phone_number(),
                    "email": fake.company_email(),
                    "latitude": round(random.uniform(lat_min, lat_max), 6),
                    "longitude": round(random.uniform(lng_min, lng_max), 6),
                    "is_emergency_available": random.choices([True, False], weights=[0.6,0.4])[0],
                    "created_at": datetime.now().isoformat(),
                    "updated_at": datetime.now().isoformat()
                }
            }
            hospitals.append(hospital_obj)

            # departments (varied per hospital)
            dept_count = random.randint(3, min(12, len(DEPARTMENT_POOL)))
            chosen_depts = random.sample(DEPARTMENT_POOL, dept_count)
            dept_ids_for_hospital = []
            for dept in chosen_depts:
                dept_obj = {
                    "model": "hospital.department",
                    "pk": department_pk,
                    "fields": {
                        "hospital": hospital_pk,
                        "name": dept,
                        "floor": f"Floor {random.randint(1, 6)}",
                        "services": f"Comprehensive {dept} services"
                    }
                }
                departments.append(dept_obj)
                dept_ids_for_hospital.append(department_pk)
                department_pk += 1

            # doctors (per department)
            for dept_id in dept_ids_for_hospital:
                doctor_count = random.randint(1, 6)
                for _d in range(doctor_count):
                    doc_obj = {
                        "model": "hospital.doctor",
                        "pk": doctor_pk,
                        "fields": {
                            "hospital": hospital_pk,
                            "department": dept_id,
                            "name": fake.name(),
                            "qualification": random.choice(["MBBS","MD","MS","DNB","DM"]),
                            "specialization": next((d["fields"]["name"] for d in departments if d["pk"] == dept_id), "General Medicine"),
                            "experience_years": random.randint(1, 35),
                            "contact_number": fake.phone_number(),
                            "is_on_duty": random.choice([True, False]),
                            "opd_timing": random.choice(OPD_TIMINGS),
                            "created_at": datetime.now().isoformat()
                        }
                    }
                    doctors.append(doc_obj)
                    doctor_pk += 1

            # beds (a few wards)
            ward_count = random.randint(1, 4)
            for _w in range(ward_count):
                total = random.randint(10, 150)
                available = random.randint(0, total)
                bed_obj = {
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
                beds.append(bed_obj)
                bed_pk += 1

            # ICU status
            total_icu = random.randint(0, 20)
            available_icu = random.randint(0, total_icu) if total_icu>0 else 0
            icu_obj = {
                "model": "hospital.icustatus",
                "pk": icu_pk,
                "fields": {
                    "hospital": hospital_pk,
                    "total_icu_beds": total_icu,
                    "available_icu_beds": available_icu,
                    "ventilators_available": random.randint(0, max(0, min(8, total_icu))),
                    "last_updated": datetime.now().isoformat()
                }
            }
            icus.append(icu_obj)
            icu_pk += 1

            hospital_pk += 1

        # Write files for this city
        with open(os.path.join(city_folder, "hospitals.json"), "w", encoding="utf-8") as f:
            json.dump(hospitals, f, indent=2, ensure_ascii=False)
        with open(os.path.join(city_folder, "departments.json"), "w", encoding="utf-8") as f:
            json.dump(departments, f, indent=2, ensure_ascii=False)
        with open(os.path.join(city_folder, "doctors.json"), "w", encoding="utf-8") as f:
            json.dump(doctors, f, indent=2, ensure_ascii=False)
        with open(os.path.join(city_folder, "beds.json"), "w", encoding="utf-8") as f:
            json.dump(beds, f, indent=2, ensure_ascii=False)
        with open(os.path.join(city_folder, "icu.json"), "w", encoding="utf-8") as f:
            json.dump(icus, f, indent=2, ensure_ascii=False)

        print(f"Generated fixtures for {city}: {len(hospitals)} hospitals, {len(departments)} departments, {len(doctors)} doctors")

    print("\n✔ All cities generated. Files are in hospital/fixtures/Maharashtra/<City>/")

if __name__ == "__main__":
    generate_all_cities()
