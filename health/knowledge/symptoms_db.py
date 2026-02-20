# health/knowledge/symptoms_db_extended.py
# Full extended symptom knowledge base covering all body systems.
# Used by symptom_engine.py for high-accuracy department prediction.

SYMPTOM_DB = {

    # ----------------- CARDIOLOGY -----------------
    "chest pain": {
        "severity": "emergency",
        "dept": "Cardiology",
        "keywords": ["chest pain", "pressure chest", "tight chest", "heart pain"],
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
        "keywords": ["stomach pain", "abdomen pain", "tummy pain"],
        "red_flags": ["bloody vomit", "rigid abdomen"]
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
        "keywords": ["nosebleed", "nose bleed"],
        "red_flags": ["cannot stop bleeding"]
    },

    # ----------------- OPHTHALMOLOGY -----------------
    "blurred vision": {
        "severity": "moderate",
        "dept": "Ophthalmology",
        "keywords": ["blurred vision", "vision blurry", "cannot see clearly"],
        "red_flags": ["sudden vision loss"]
    },
    "eye pain": {
        "severity": "moderate",
        "dept": "Ophthalmology",
        "keywords": ["eye pain", "pain in eye"],
        "red_flags": ["vision loss"]
    },

    # ----------------- DERMATOLOGY -----------------
    "rash": {
        "severity": "normal",
        "dept": "Dermatology",
        "keywords": ["skin rash", "itchy rash"],
        "red_flags": ["spreading fast"]
    },

    # ----------------- ORTHOPEDICS -----------------
    "back pain": {
        "severity": "moderate",
        "dept": "Orthopedics",
        "keywords": ["back pain", "lower back pain"],
        "red_flags": ["weakness in legs"]
    },
    "fracture": {
        "severity": "emergency",
        "dept": "Orthopedics",
        "keywords": ["fracture", "broken bone"],
        "red_flags": ["exposed bone"]
    },

    # ----------------- GYNECOLOGY -----------------
    "vaginal bleeding": {
        "severity": "emergency",
        "dept": "Gynecology",
        "keywords": ["vaginal bleeding", "bleeding pregnancy", "bleeding period"],
        "red_flags": ["heavy bleeding", "severe pain"]
    },
    "pelvic pain": {
        "severity": "moderate",
        "dept": "Gynecology",
        "keywords": ["pelvic pain", "ovary pain", "lower abdomen pain woman"],
        "red_flags": ["shock", "fever"]
    },
    "irregular periods": {
        "severity": "mild",
        "dept": "Gynecology",
        "keywords": ["irregular periods", "missed period"],
        "red_flags": ["heavy bleeding"]
    },
    "reduced fetal movement": {
        "severity": "emergency",
        "dept": "Gynecology",
        "keywords": ["reduced fetal movement", "less baby movement"],
        "red_flags": ["no movement"]
    },

    # ----------------- PEDIATRICS -----------------
    "child fever": {
        "severity": "moderate",
        "dept": "Pediatrics",
        "keywords": ["child fever", "baby fever"],
        "red_flags": ["febrile seizure"]
    },

    # ----------------- NEPHROLOGY / UROLOGY -----------------
    "blood in urine": {
        "severity": "moderate",
        "dept": "Nephrology",
        "keywords": ["blood urine", "hematuria"],
        "red_flags": ["severe pain"]
    },
    "urinary pain": {
        "severity": "normal",
        "dept": "Urology",
        "keywords": ["burning urination", "urine pain"],
        "red_flags": ["fever"]
    },

    # ----------------- PSYCHIATRY -----------------
    "anxiety": {
        "severity": "normal",
        "dept": "Psychiatry",
        "keywords": ["anxiety", "panic attack"],
        "red_flags": ["suicidal thoughts"]
    }
}

DEFAULT_RESULT = {
    "severity": "normal",
    "dept": "General Medicine",
}
