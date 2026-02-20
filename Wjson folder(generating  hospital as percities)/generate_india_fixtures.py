# generate_india_fixtures.py
import json
import os
import random
from faker import Faker
from datetime import datetime

fake = Faker("en_IN")
random.seed(42)

# -----------------------------
# GLOBAL CONFIG
# -----------------------------
ROOT_BASE = "hospital/fixtures/India"
FALLBACK_STATE_HOSPITALS = (2, 5)  # default for tiny states/towns
GENERIC_STREETS = ["Main Road", "Station Road", "Market Road", "College Road", "Hospital Road", "Temple Road"]

# -----------------------------
# GLOBAL MEDICAL CONFIG
# -----------------------------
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
# REGIONAL HOSPITAL NAME THEMES (prefixes/suffixes)
# -----------------------------
REGIONAL_THEMES = {
    "Maharashtra": {
        "prefix": ["Sahyadri", "Deccan", "Konkan", "Gateway", "PuneMetro", "Maratha"],
        "suffix": ["Hospital", "Medical Center", "Health Institute", "Multispeciality Hospital"]
    },
    "Karnataka": {"prefix": ["Namma", "Silicon", "Deccan", "Vijaya"], "suffix": ["Hospital","Care","Medical Center"]},
    "Tamil Nadu": {"prefix": ["Cauvery","Marina","Dravid","Temple"], "suffix": ["Hospital","Health Center","Institute"]},
    "Gujarat": {"prefix": ["Sabarmati","Sardar","Vibrant","Gujarat"], "suffix": ["Hospital","Care Centre","Medical Institute"]},
    "Uttar Pradesh": {"prefix": ["Ganga","Prayag","Kosala","Awadh"], "suffix": ["Hospital","Medical Centre"]},
    "West Bengal": {"prefix": ["Hooghly","Ganges","Bengal","EastCity"], "suffix": ["Hospital","Healthcare","Medical Centre"]},
    "Punjab": {"prefix": ["FiveRivers","Punjab","Guru","Amar"], "suffix": ["Hospital","Health Centre"]},
    "Rajasthan": {"prefix": ["Rajput","Aravali","Desert","Royal"], "suffix": ["Hospital","Clinic"]},
    "Kerala": {"prefix": ["Aster","Backwater","Kerala","Malabar"], "suffix": ["Hospital","Care"]},
    "Telangana": {"prefix": ["Charminar","Deccan","Hyder","Kakatiya"], "suffix": ["Hospital","Institute"]},
    # default for others
    "DEFAULT": {"prefix": ["Unity","Sunrise","CityCare","Prime","Global","Apex"], "suffix": ["Hospital","Medical Center","Health Institute"]}
}

def hospital_name_for_state(state):
    theme = REGIONAL_THEMES.get(state, REGIONAL_THEMES["DEFAULT"])
    return f"{random.choice(theme['prefix'])} {random.choice(theme['suffix'])}"

# -----------------------------
# CITY / STATE CONFIG (representative)
# Only the most-used states/cities have detailed street/pincode lists.
# You can expand this dictionary later if you want extra cities.
# -----------------------------
# Each state maps to a dict of city -> config (localities, pincodes, lat/lng, hospitals_range)
STATE_CITY_CONFIG = {
    "Maharashtra": {
        "Mumbai": {
            "localities": ["Andheri West","Andheri East","Bandra West","Bandra East","Powai","Colaba","Dadar","Ghatkopar","Chembur","Kandivali"],
            "pincodes": [400058,400050,400076,400005,400014,400077,400066,400064,400068,400092],
            "lat_range": (18.90, 19.30), "lng_range": (72.75,72.99), "hospitals_range": (18,22)
        },
        "Pune": {
            "localities": ["Shivajinagar","Kothrud","Baner","Hinjewadi","Hadapsar","FC Road"],
            "pincodes": [411005,411038,411045,411057,411028,411004],
            "lat_range": (18.45,18.65), "lng_range": (73.75,73.95), "hospitals_range": (8,16)
        },
        "Navi Mumbai": {
            "localities": ["Vashi","Nerul","Belapur","Kharghar","Airoli"],
            "pincodes": [400703,400706,400614,410210,400708],
            "lat_range": (19.0,19.1), "lng_range": (72.95,73.1), "hospitals_range": (5,10)
        },
        "Nagpur": {
            "localities": ["Sitabuldi","Dharampeth","Civil Lines","Ramdaspeth"],
            "pincodes": [440012,440001,440018,440010],
            "lat_range": (21.6,21.9), "lng_range": (79.0,79.3), "hospitals_range": (6,12)
        },
        "Thane": {
            "localities": ["Majiwada","Wagle Estate","Ghodbandar","Vartak Nagar"],
            "pincodes": [400601,400607,400615,400602], "lat_range": (19.0,19.3), "lng_range": (72.9,73.2), "hospitals_range": (6,12)
        }
    },
    "Karnataka": {
        "Bengaluru": {
            "localities": ["Koramangala","Whitefield","HSR Layout","Indiranagar","MG Road"],
            "pincodes": [560034,560066,560102,560038,560001],
            "lat_range": (12.85,13.10), "lng_range": (77.55,77.70), "hospitals_range": (12,20)
        },
        "Mysuru": {"localities":["Gokulam","Vijayanagar","Ramanuja"], "pincodes":[570009,570016], "lat_range":(12.28,12.32), "lng_range":(76.6,76.7), "hospitals_range":(3,7)}
    },
    "Tamil Nadu": {
        "Chennai": {"localities":["T Nagar","Velachery","Adyar","Guindy","OMR"], "pincodes":[600017,600042,600020,600032,600100], "lat_range":(13.00,13.15), "lng_range":(80.20,80.30), "hospitals_range":(10,18)},
        "Coimbatore": {"localities":["Ramanathapuram","Gandhipuram"], "pincodes":[641045,641001], "lat_range":(11.0,11.1), "lng_range":(76.9,77.0), "hospitals_range":(3,8)}
    },
    "Gujarat": {
        "Ahmedabad": {"localities":["Maninagar","Navrangpura","Satellite","Gota"], "pincodes":[380001,380009,380015,382481], "lat_range":(23.0,23.1), "lng_range":(72.5,72.7), "hospitals_range":(8,14)},
        "Surat": {"localities":["Adajan","Varachha","Udhna"], "pincodes":[395009,395006,394210], "lat_range":(21.1,21.3), "lng_range":(72.7,72.9), "hospitals_range":(6,12)}
    },
    "Uttar Pradesh": {
        "Lucknow": {"localities":["Hazratganj","Alambagh","Indira Nagar"], "pincodes":[226001,226005,226016], "lat_range":(26.8,26.9), "lng_range":(80.9,81.0), "hospitals_range":(6,12)},
        "Kanpur": {"localities":["Swaroop Nagar","Kalyanpur","Govind Nagar"], "pincodes":[208001,208017], "lat_range":(26.4,26.5), "lng_range":(80.2,80.4), "hospitals_range":(4,10)}
    },
    "West Bengal": {
        "Kolkata": {"localities":["Salt Lake","Park Street","Howrah"], "pincodes":[700064,700016,711101], "lat_range":(22.4,22.7), "lng_range":(88.2,88.5), "hospitals_range":(8,14)}
    },
    "Punjab": {"Chandigarh": {"localities":["Sector 17","Sector 22"], "pincodes":[160017,160022], "lat_range":(30.7,30.8), "lng_range":(76.7,76.8), "hospitals_range":(3,6)},
               "Ludhiana": {"localities":["Model Town","Feroze Gandhi Market"], "pincodes":[141001], "lat_range":(30.9,31.0), "lng_range":(75.8,76.0), "hospitals_range":(3,7)}},
    "Rajasthan": {"Jaipur": {"localities":["C Scheme","Vaishali Nagar","Malviya Nagar"], "pincodes":[302001,302021,302017], "lat_range":(26.8,26.96), "lng_range":(75.7,75.9), "hospitals_range":(5,12)}},
    "Kerala": {"Thiruvananthapuram": {"localities":["Vazhuthacaud","Thampanoor","Kowdiar"], "pincodes":[695001,695004], "lat_range":(8.45,8.55), "lng_range":(76.94,77.0), "hospitals_range":(3,8)}},
    "Telangana": {"Hyderabad": {"localities":["Banjara Hills","Gachibowli","Secunderabad"], "pincodes":[500034,500032,500003], "lat_range":(17.3,17.5), "lng_range":(78.3,78.6), "hospitals_range":(8,16)}},
    "Bihar": {"Patna": {"localities":["Kankarbagh","Boring Road"], "pincodes":[800020,800001], "lat_range":(25.6,25.7), "lng_range":(85.1,85.2), "hospitals_range":(3,8)}},
    "Odisha": {"Bhubaneswar": {"localities":["Unit 1","Jaydev Vihar"], "pincodes":[751001,751013], "lat_range":(20.2,20.3), "lng_range":(85.8,85.9), "hospitals_range":(3,7)}},
    "Assam": {"Guwahati": {"localities":["Paltan Bazaar","Beltola"], "pincodes":[781001,781028], "lat_range":(26.1,26.2), "lng_range":(91.7,91.8), "hospitals_range":(3,7)}}
    # Add more states/cities here — fallback logic handles missing entries
}

# -----------------------------
# STREET CONFIG: real streets for Tier-1 cities
# -----------------------------
STREET_CONFIG = {
    "Mumbai": ["SV Road","Link Road","Western Express Highway","LBS Marg","Sion Trombay Road","Carter Road","Marine Drive","Juhu Tara Road","Andheri Kurla Road"],
    "Pune": ["FC Road","JM Road","Baner Road","Sinhagad Road","Nagar Road","Karve Road","MG Road"],
    "Navi Mumbai": ["Palm Beach Road","Sion-Panvel Highway","Sector 20 Road","Kharghar Hills Road","Nerul East Road"],
    "Bengaluru": ["MG Road","Koramangala Road","Whitefield Road","Bannerghatta Road","Old Airport Road"],
    "Chennai": ["Anna Salai","Velachery Road","OMR","Mount Road","ECR"],
    "Hyderabad": ["Banjara Hills Road","Gachibowli Road","Hitech City Road","Jubilee Hills Road"],
    "Ahmedabad": ["Ashram Road","SG Highway","C G Road","Law Garden Road"],
    "Kolkata": ["Park Street","A J C Bose Road","EM Bypass","Salt Lake Road"],
    "Lucknow": ["Hazratganj Road","Aminabad Road","B D Marg"],
    "Bhubaneswar": ["Janpath","Jaydev Vihar","Nayapalli"],
    "Guwahati": ["GS Road","NH 27","Beltola Road"]
}

# -----------------------------
# MAIN GENERATOR
# -----------------------------
def ensure_folder(path):
    os.makedirs(path, exist_ok=True)

def pick_street_for_city(state, city):
    # priority: state-level city street config -> generic
    if city in STREET_CONFIG:
        return random.choice(STREET_CONFIG[city])
    # if state has specific city config with a known city name
    for sname, cities in STATE_CITY_CONFIG.items():
        if state == sname:
            # attempt to pick a street by city if exists
            if city in cities:
                # try to use city name mapping in STREET_CONFIG (e.g., "Mumbai" present)
                if city in STREET_CONFIG:
                    return random.choice(STREET_CONFIG[city])
    return random.choice(GENERIC_STREETS)

def generate_india_fixtures():
    ensure_folder(ROOT_BASE)
    hospital_pk = 1
    department_pk = 1
    doctor_pk = 1
    bed_pk = 1
    icu_pk = 1

    # states to generate: combine keys of STATE_CITY_CONFIG and also a base list of Indian states/UTs
    STATES = list(STATE_CITY_CONFIG.keys())
    # ensure major states are included; add defaults if needed
    additional_states = ["Madhya Pradesh","Rajasthan","Uttar Pradesh","Gujarat","Karnataka","Tamil Nadu","Kerala","Telangana","Bihar","Odisha","West Bengal","Punjab","Haryana","Jharkhand","Chhattisgarh","Assam","Goa","Manipur","Meghalaya","Mizoram","Nagaland","Tripura","Arunachal Pradesh","Sikkim","UnionTerritory_Delhi"]
    for s in additional_states:
        if s not in STATES:
            STATES.append(s)

    for state in STATES:
        # state-level folder
        state_folder = os.path.join(ROOT_BASE, state.replace(" ", "_"))
        ensure_folder(state_folder)

        # pick city configs for this state; if not in STATE_CITY_CONFIG, create a few sample cities
        state_config = STATE_CITY_CONFIG.get(state, None)
        if state_config:
            cities = list(state_config.keys())
        else:
            # fallback: generate 2 sample city names per state
            cities = [f"{state}_City1", f"{state}_City2"]

        for city in cities:
            cfg = state_config.get(city) if state_config else None
            city_folder = os.path.join(state_folder, city.replace(" ", "_"))
            ensure_folder(city_folder)

            hospitals = []
            departments = []
            doctors = []
            beds = []
            icus = []

            # get ranges and metadata
            if cfg:
                localities = cfg.get("localities", ["Central"])
                pincodes = cfg.get("pincodes", [int(str(random.randint(100000, 999999)))])
                lat_min, lat_max = cfg.get("lat_range", (20.0, 21.0))
                lng_min, lng_max = cfg.get("lng_range", (72.0, 78.0))
                h_min, h_max = cfg.get("hospitals_range", FALLBACK_STATE_HOSPITALS)
            else:
                localities = ["Central","Town"]
                pincodes = [int(str(random.randint(100000, 999999)))]
                lat_min, lat_max = (20.0, 21.0)
                lng_min, lng_max = (72.0, 78.0)
                h_min, h_max = FALLBACK_STATE_HOSPITALS

            total_hospitals = random.randint(h_min, h_max)

            for _ in range(total_hospitals):
                locality = random.choice(localities)
                pincode = random.choice(pincodes)
                street = pick_street_for_city(state, city)
                building_no = fake.building_number()
                # address composition: building_no + street + locality + city + pincode
                address = f"{building_no} {street}, {locality}, {city} - {pincode}"

                hospital_obj = {
                    "model": "hospital.hospital",
                    "pk": hospital_pk,
                    "fields": {
                        "name": hospital_name_for_state(state),
                        "registration_number": fake.uuid4(),
                        "address": address,
                        "city": city,
                        "state": state,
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

                # departments
                dept_count = random.randint(3, min(12, len(DEPARTMENT_POOL)))
                chosen_depts = random.sample(DEPARTMENT_POOL, dept_count)
                dept_ids = []
                for dept in chosen_depts:
                    dept_obj = {
                        "model": "hospital.department",
                        "pk": department_pk,
                        "fields": {
                            "hospital": hospital_pk,
                            "name": dept,
                            "floor": f"Floor {random.randint(1,6)}",
                            "services": f"Comprehensive {dept} services"
                        }
                    }
                    departments.append(dept_obj)
                    dept_ids.append(department_pk)
                    department_pk += 1

                # doctors per dept
                for did in dept_ids:
                    doctor_count = random.randint(1, 6)
                    for _d in range(doctor_count):
                        doc_obj = {
                            "model": "hospital.doctor",
                            "pk": doctor_pk,
                            "fields": {
                                "hospital": hospital_pk,
                                "department": did,
                                "name": fake.name(),
                                "qualification": random.choice(["MBBS","MD","MS","DNB","DM"]),
                                "specialization": next((d["fields"]["name"] for d in departments if d["pk"] == did), "General Medicine"),
                                "experience_years": random.randint(1, 35),
                                "contact_number": fake.phone_number(),
                                "is_on_duty": random.choice([True, False]),
                                "opd_timing": random.choice(OPD_TIMINGS),
                                "created_at": datetime.now().isoformat()
                            }
                        }
                        doctors.append(doc_obj)
                        doctor_pk += 1

                # beds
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

                # icu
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

            # write files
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

            print(f"Generated {len(hospitals)} hospitals for {city}, {state}")

    print("\n✔ All fixtures generated under:", ROOT_BASE)

if __name__ == "__main__":
    generate_india_fixtures()
