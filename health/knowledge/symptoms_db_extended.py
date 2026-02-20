# health/knowledge/symptoms_db_extended.py
# Canonical symptom templates (your submitted file merged).
# symptom_engine will expand these templates into many variants at runtime.

SYMPTOM_DB = {
    # ----------------- CARDIOLOGY -----------------
    "chest pain": {
        "severity": "emergency",
        "dept": "Cardiology",
        "keywords": ["chest pain", "pressure chest", "tight chest", "heart pain", "angina"],
        "red_flags": ["radiating to arm", "sweating", "jaw pain", "faint"]
    },
    "palpitations": {
        "severity": "moderate",
        "dept": "Cardiology",
        "keywords": ["palpitations", "heart racing", "fast heartbeat"],
        "red_flags": ["fainting", "breathless"]
    },

    # ----------------- PULMONOLOGY -----------------
    "shortness of breath": {
        "severity": "emergency",
        "dept": "Pulmonology",
        "keywords": ["shortness of breath", "breathlessness", "can't breathe", "difficulty breathing"],
        "red_flags": ["blue lips", "severe difficulty"]
    },
    "cough": {
        "severity": "normal",
        "dept": "General Medicine",
        "keywords": ["cough", "dry cough", "wet cough"],
        "red_flags": ["blood in sputum", "fever"]
    },
    "persistent cough": {
        "severity": "moderate",
        "dept": "Pulmonology",
        "keywords": ["persistent cough", "chronic cough", "cough weeks"],
        "red_flags": ["weight loss"]
    },

    # ----------------- NEUROLOGY -----------------
    "headache": {
        "severity": "moderate",
        "dept": "Neurology",
        "keywords": ["headache", "migraine", "head pain"],
        "red_flags": ["vision loss", "slurred speech"]
    },
    "dizziness": {
        "severity": "moderate",
        "dept": "Neurology",
        "keywords": ["dizzy", "lightheaded", "dizziness"],
        "red_flags": ["fainting"]
    },
    "seizure": {
        "severity": "emergency",
        "dept": "Neurology",
        "keywords": ["seizure", "fit", "convulsion"],
        "red_flags": ["not waking up", "prolonged fit"]
    },

    # ----------------- GASTROENTEROLOGY -----------------
    "abdominal pain": {
        "severity": "moderate",
        "dept": "Gastroenterology",
        "keywords": ["stomach pain", "abdomen pain", "tummy pain", "belly pain"],
        "red_flags": ["bloody vomit", "rigid abdomen", "sudden severe pain"]
    },
    "vomiting": {
        "severity": "moderate",
        "dept": "Gastroenterology",
        "keywords": ["vomit", "nausea", "throwing up"],
        "red_flags": ["blood in vomit"]
    },
    "diarrhoea": {
        "severity": "moderate",
        "dept": "General Medicine",
        "keywords": ["diarrhea", "loose stool", "watery stool"],
        "red_flags": ["dehydration", "blood stool"]
    },

    # ----------------- ENT -----------------
    "sore throat": {
        "severity": "normal",
        "dept": "ENT",
        "keywords": ["sore throat", "throat pain"],
        "red_flags": ["cannot swallow"]
    },
    "ear pain": {
        "severity": "normal",
        "dept": "ENT",
        "keywords": ["ear pain", "earache"],
        "red_flags": ["sudden hearing loss"]
    },
    "nosebleed": {
        "severity": "moderate",
        "dept": "ENT",
        "keywords": ["nosebleed", "nose bleed", "epistaxis"],
        "red_flags": ["cannot stop bleeding", "heavy bleeding"]
    },

    # ----------------- OPHTHALMOLOGY -----------------
    "blurred vision": {
        "severity": "moderate",
        "dept": "Ophthalmology",
        "keywords": ["blurred vision", "vision blurry", "cannot see clearly", "blurry vision"],
        "red_flags": ["sudden vision loss", "loss of vision"]
    },
    "eye pain": {
        "severity": "moderate",
        "dept": "Ophthalmology",
        "keywords": ["eye pain", "pain in eye", "red painful eye"],
        "red_flags": ["vision loss", "severe trauma to eye"]
    },

    # ----------------- DERMATOLOGY -----------------
    "rash": {
        "severity": "normal",
        "dept": "Dermatology",
        "keywords": ["skin rash", "itchy rash", "rash"],
        "red_flags": ["spreading fast", "rash with breathing difficulty"]
    },
    "skin infection": {
        "severity": "moderate",
        "dept": "General Medicine",
        "keywords": ["infection", "pus", "cellulitis", "boil", "abscess"],
        "red_flags": ["spreading redness", "fever with infection"]
    },

    # ----------------- ORTHOPEDICS -----------------
    "back pain": {
        "severity": "moderate",
        "dept": "Orthopedics",
        "keywords": ["back pain", "lower back pain", "lumbar pain"],
        "red_flags": ["weakness in legs", "loss of bladder control"]
    },
    "fracture": {
        "severity": "emergency",
        "dept": "Orthopedics",
        "keywords": ["fracture", "broken bone", "broken arm", "broken leg"],
        "red_flags": ["exposed bone", "severe bleeding"]
    },

    # ----------------- GYNECOLOGY -----------------
    "vaginal bleeding": {
        "severity": "emergency",
        "dept": "Gynecology",
        "keywords": ["vaginal bleeding", "bleeding during pregnancy", "bleeding while pregnant", "bleeding after sex", "bleeding between periods"],
        "red_flags": ["heavy bleeding", "syncope", "abdominal pain in pregnancy"]
    },
    "pelvic pain": {
        "severity": "moderate",
        "dept": "Gynecology",
        "keywords": ["pelvic pain", "ovary pain", "ovarian pain", "lower abdominal pain woman", "pelvic cramps"],
        "red_flags": ["shock", "very high fever", "severe bleeding"]
    },
    "irregular periods": {
        "severity": "mild",
        "dept": "Gynecology",
        "keywords": ["irregular periods", "missed period", "spotting", "periods irregular", "menstrual irregularity"],
        "red_flags": ["very heavy bleeding", "severe pelvic pain"]
    },
    "reduced fetal movement": {
        "severity": "emergency",
        "dept": "Gynecology",
        "keywords": ["reduced fetal movement", "less baby movement", "baby not moving", "reduced baby movement"],
        "red_flags": ["no fetal movement", "no kicks"]
    },

    # ----------------- PEDIATRICS -----------------
    "child fever": {
        "severity": "moderate",
        "dept": "Pediatrics",
        "keywords": ["child fever", "baby fever", "fever in child"],
        "red_flags": ["febrile seizure", "not feeding"]
    },
    "poor feeding": {
        "severity": "moderate",
        "dept": "Pediatrics",
        "keywords": ["not feeding", "poor feeding", "baby not feeding"],
        "red_flags": ["unable to rouse baby", "blue lips"]
    },

    # ----------------- NEPHROLOGY / UROLOGY -----------------
    "blood in urine": {
        "severity": "moderate",
        "dept": "Nephrology",
        "keywords": ["blood in urine", "hematuria", "red urine"],
        "red_flags": ["severe pain", "decreased urine output"]
    },
    "urinary pain": {
        "severity": "normal",
        "dept": "Urology",
        "keywords": ["burning urination", "painful urination", "dysuria"],
        "red_flags": ["fever with urinary pain", "unable to pass urine"]
    },

    # ----------------- PSYCHIATRY -----------------
    "anxiety": {
        "severity": "normal",
        "dept": "Psychiatry",
        "keywords": ["anxiety", "panic attack", "panic"],
        "red_flags": ["suicidal thoughts", "self harm"]
    },
    "depression": {
        "severity": "normal",
        "dept": "Psychiatry",
        "keywords": ["depressed", "low mood", "hopeless"],
        "red_flags": ["suicidal ideation"]
    },

    # ----------------- GENERAL / INFECTIOUS / ENDOCRINE -----------------
    "fever": {
        "severity": "moderate",
        "dept": "General Medicine",
        "keywords": ["fever", "temperature", "febrile", "feverish", "high temperature"],
        "red_flags": ["very high fever", "fever with rash and breathlessness"]
    },
    "cold": {
        "severity": "normal",
        "dept": "ENT",
        "keywords": ["cold", "runny nose", "sneezing"],
        "red_flags": ["high fever", "breathing difficulty"]
    },
    "high blood sugar": {
        "severity": "moderate",
        "dept": "General Medicine",
        "keywords": ["high sugar", "hyperglycemia", "blood sugar high"],
        "red_flags": ["very high sugar", "loss of consciousness"]
    },
    "low blood sugar": {
        "severity": "emergency",
        "dept": "General Medicine",
        "keywords": ["low sugar", "hypoglycemia", "blood sugar low"],
        "red_flags": ["loss of consciousness", "seizure"]
    },

    # ----------------- ONCOLOGY -----------------
    "lump or mass": {
        "severity": "severe",
        "dept": "Oncology",
        "keywords": ["lump", "mass", "tumor", "swelling lump", "growing lump"],
        "red_flags": ["rapidly growing lump", "hard painless lump"]
    },

    # ----------------- MISCELLANEOUS -----------------
    "fatigue": {
        "severity": "normal",
        "dept": "General Medicine",
        "keywords": ["fatigue", "very tired", "exhausted"],
        "red_flags": ["sudden severe fatigue with chest pain"]
    },
    "weight loss": {
        "severity": "moderate",
        "dept": "General Medicine",
        "keywords": ["weight loss", "lost weight without trying", "rapid weight loss"],
        "red_flags": ["rapid weight loss"]
    },
    "leg swelling": {
        "severity": "moderate",
        "dept": "General Medicine",
        "keywords": ["leg swelling", "swollen legs", "edema"],
        "red_flags": ["sudden swelling one leg", "pain in calf"]
    },
    "eye injury": {
        "severity": "emergency",
        "dept": "Ophthalmology",
        "keywords": ["eye injury", "something in eye", "eye trauma"],
        "red_flags": ["loss of vision", "severe pain"]
    },
    "severe bleeding": {
        "severity": "emergency",
        "dept": "Emergency",
        "keywords": ["severe bleeding", "heavy bleeding", "bleeding heavily"],
        "red_flags": ["spurting blood", "cannot stop bleeding"]
    },
    "headache": {
    "severity": "moderate",
    "dept": "Neurology",
    "keywords": [
        "headache",
        "head pain",
        "my head is paining",
        "head is paining",
        "head paining",
        "pain in head",
        "severe headache",
        "throbbing head"
    ],
    "red_flags": ["vision loss", "slurred speech", "sudden severe"]
    },
    "urinary pain": {
    "severity": "normal",
    "dept": "Urology",
    "keywords": [
        "burning urination",
        "painful urination",
        "dysuria",
        "burning while passing urine",
        "burning while peeing",
        "pain while peeing",
        "pain while passing urine"
    ],
    "red_flags": ["fever", "blood in urine"]
},



}

DEFAULT_RESULT = {
    "severity": "normal",
    "dept": "General Medicine",
}
