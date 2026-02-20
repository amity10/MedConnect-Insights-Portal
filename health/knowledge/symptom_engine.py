# health/knowledge/symptom_engine.py
"""
Hybrid but SAFE Symptom Engine for MedConnect.
 - Uses structured SYMPTOM_DB (symptoms_db_extended.py)
 - NO aggressive auto-expansion of phrases
 - Clean phrase and body-part based matching
 - Age + gender adjustments
 - Red flag & emergency detection
 - JSON structured output (same schema as before)

Public API:
    assess(query: str, age: Optional[int]=None, gender: Optional[str]=None) -> dict
"""

from __future__ import annotations
import re
import json
from datetime import datetime
from collections import defaultdict
from typing import List, Dict, Any, Optional, Tuple

# load canonical DB
try:
    from .symptoms_db_extended import SYMPTOM_DB, DEFAULT_RESULT
except Exception:
    from health.knowledge.symptoms_db_extended import SYMPTOM_DB, DEFAULT_RESULT  # type: ignore

# Departments list (Radiology removed; Gynecology included)
DEPARTMENTS = [
    "Cardiology", "Dermatology", "ENT", "Gastroenterology", "General Medicine",
    "Nephrology", "Neurology", "Oncology", "Ophthalmology", "Orthopedics",
    "Pediatrics", "Psychiatry", "Pulmonology", "Gynecology", "Urology", "Emergency"
]

# global red flags (immediate emergency phrases)
GLOBAL_RED_FLAGS = [
    "not breathing", "no breathing", "no pulse", "cardiac arrest",
    "not waking up", "loss of consciousness", "unconscious", "unresponsive",
    "severe bleeding", "spurting blood", "not responding", "stop breathing", "stopped breathing"
]

# severity precedence
SEVERITY_SCORE = {"mild": 1, "moderate": 2, "severe": 3, "emergency": 4}


def _normalize(s: str) -> str:
    return re.sub(r"\s+", " ", s.lower().strip())


def _now_iso() -> str:
    return datetime.utcnow().isoformat() + "Z"


# -------------------- PREPARE DB IN MEMORY -------------------- #

SYM_INDEX: Dict[str, Dict[str, Any]] = {}

for canonical, info in SYMPTOM_DB.items():
    SYM_INDEX[canonical] = {
        "dept": info.get("dept", "General Medicine"),
        "severity": info.get("severity", "normal"),
        "keywords": [_normalize(k) for k in info.get("keywords", []) if k and isinstance(k, str)],
        "red_flags": [_normalize(rf) for rf in info.get("red_flags", []) if rf and isinstance(rf, str)],
    }


# -------------------- GLOBAL RED FLAG CHECK -------------------- #

def _find_global_red_flag(text: str) -> Optional[str]:
    t = _normalize(text)
    for rf in GLOBAL_RED_FLAGS:
        if rf in t:
            return rf
    return None


# -------------------- SYMPTOM DETECTION (CLEAN) -------------------- #

def _phrase_in_text(phrase: str, text: str) -> bool:
    """
    Very conservative phrase match:
    - both already normalized
    - ignores small phrases (< 3 chars)
    - simple substring search
    """
    phrase = phrase.strip()
    if len(phrase) < 3:
        return False
    return phrase in text


def detect_symptoms(text: str) -> List[Dict[str, Any]]:
    """
    Clean symptom detection:
    - Only uses keywords from SYMPTOM_DB
    - No crazy auto-generated variants
    """
    t = _normalize(text)
    matches: List[Dict[str, Any]] = []

    for canonical, cfg in SYM_INDEX.items():
        hit_kw = None
        for kw in cfg["keywords"]:
            if _phrase_in_text(kw, t):
                hit_kw = kw
                break

        if hit_kw:
            matches.append({
                "symptom": canonical,
                "matched_kw": hit_kw,
                "dept": cfg["dept"],
                "severity": get_severity(text),
                "score": 1.0
            })

    # red-flag escalation inside each symptom
    for m in matches:
        red_flags = SYM_INDEX.get(m["symptom"], {}).get("red_flags", [])
        for rf in red_flags:
            if rf and rf in t:
                m["severity"] = "emergency"
                m["score"] = max(m.get("score", 1.0), 1.0)

    return matches

# ============================
# RULE-BASED SEVERITY ENGINE
# ============================

def get_severity(symptom: str) -> str:
    s = symptom.lower()

    # 🔥 EMERGENCY RULES
    emergency_keywords = [
        "difficulty breathing", "shortness of breath", "unable to breathe",
        "chest pain", "chest tightness",
        "loss of consciousness", "unresponsive",
        "severe bleeding", "heavy bleeding",
        "bloody vomit", "vomiting blood",
        "black stool", "blood in stool",
        "blood in urine",
        "seizure", "fits",
        "stroke", "paralysis",
        "heart attack",
        "accident", "major injury"
    ]
    for k in emergency_keywords:
        if k in s:
            return "emergency"

    
    # 🔥 MODERATE RULES
    moderate_keywords = [
        "fever", "high fever",
        "vomiting", "diarrhea",
        "abdominal pain", "stomach pain",
        "persistent cough", "continuous cough",
        "dizziness", "weakness",
        "joint pain", "muscle pain",
        "ear pain", "sinus pain",
        "moderate swelling"
    ]
    for k in moderate_keywords:
        if k in s:
            return "moderate"

    # 🔥 MILD RULES
    mild_keywords = [
        "cold", "cough", "sneezing",
        "rash", "itching",
        "headache", "body pain",
        "mild pain", "mild fever",
        "skin irritation",
        "hair fall", "dandruff"
    ]
    for k in mild_keywords:
        if k in s:
            return "mild"

    # Default if no match
    return "mild"



# -------------------- BODY-PART FALLBACK -------------------- #


PAIN_WORDS = [
    "pain", "paining", "hurting", "ache", "aching", "burning",
    "discomfort", "cramp", "cramps", "stiffness", "sore", "soreness"
]# ==============================
# GENERAL MEDICINE
# ==============================
SYM_GENERAL_MEDICINE = {
    "fever": "General Medicine",
    "high fever": "General Medicine",
    "low grade fever": "General Medicine",
    "chills": "General Medicine",
    "rigors": "General Medicine",
    "bodyache": "General Medicine",
    "body ache": "General Medicine",
    "body pain": "General Medicine",
    "fatigue": "General Medicine",
    "tiredness": "General Medicine",
    "weakness": "General Medicine",
    "malaise": "General Medicine",
    "loss of appetite": "General Medicine",
    "no appetite": "General Medicine",
    "loss of weight": "General Medicine",
    "weight loss": "General Medicine",
    "weight gain": "General Medicine",
    "general ill feeling": "General Medicine",

    "cold": "General Medicine",
    "flu": "General Medicine",
    "viral": "General Medicine",
    "infection": "General Medicine",
    "sore body": "General Medicine",
    "body stiffness": "General Medicine",

    "sugar": "General Medicine",
    "diabetes": "General Medicine",
    "diabetic": "General Medicine",
    "thyroid": "General Medicine",
    "hypothyroid": "General Medicine",
    "hyperthyroid": "General Medicine",
    "goiter": "General Medicine",
    "cholesterol": "General Medicine",
    "lipids": "General Medicine",

    "bp": "General Medicine",
    "blood pressure": "General Medicine",
    "high bp": "General Medicine",
    "low bp": "General Medicine",
    "hypertension": "General Medicine",
    "hypotension": "General Medicine",

    "dizziness": "General Medicine",
    "giddiness": "General Medicine",
    "lightheaded": "General Medicine",
    "fainting": "General Medicine",
    "faint": "General Medicine",
    "blackout": "General Medicine",
    "syncope": "General Medicine",
    "dehydration": "General Medicine",
    "heat stroke": "General Medicine",

    "viral fever": "General Medicine",
    "typhoid": "General Medicine",
    "malaria": "General Medicine",
    "dengue": "General Medicine",
    "chikungunya": "General Medicine",
}

# ==============================
# CARDIOLOGY
# ==============================
SYM_CARDIOLOGY = {
    "chest": "Cardiology",
    "chest pain": "Cardiology",
    "central chest pain": "Cardiology",
    "left sided chest pain": "Cardiology",
    "chest tightness": "Cardiology",
    "pressure in chest": "Cardiology",
    "heaviness in chest": "Cardiology",
    "heart": "Cardiology",
    "cardiac": "Cardiology",

    "palpitation": "Cardiology",
    "palpitations": "Cardiology",
    "fast heartbeat": "Cardiology",
    "racing heart": "Cardiology",
    "slow heartbeat": "Cardiology",
    "irregular heartbeat": "Cardiology",
    "skipped beats": "Cardiology",

    "short of breath on walking": "Cardiology",
    "short of breath on lying": "Cardiology",
    "breathlessness on exertion": "Cardiology",
    "exertional chest pain": "Cardiology",

    "swelling of legs with breathlessness": "Cardiology",
    "leg swelling with breathlessness": "Cardiology",
    "pedal edema with breathlessness": "Cardiology",

    "heart attack history": "Cardiology",
    "angina": "Cardiology",
    "past mi": "Cardiology",
}

# ==============================
# PULMONOLOGY
# ==============================
SYM_PULMONOLOGY = {
    "lung": "Pulmonology",
    "lungs": "Pulmonology",
    "breath": "Pulmonology",
    "breathing": "Pulmonology",
    "shortness of breath": "Pulmonology",
    "breathlessness": "Pulmonology",
    "difficulty breathing": "Pulmonology",
    "labored breathing": "Pulmonology",
    "noisy breathing": "Pulmonology",

    "wheezing": "Pulmonology",
    "wheeze": "Pulmonology",
    "asthma": "Pulmonology",
    "asthmatic attack": "Pulmonology",

    "cough": "Pulmonology",
    "dry cough": "Pulmonology",
    "wet cough": "Pulmonology",
    "cough with sputum": "Pulmonology",
    "cough with phlegm": "Pulmonology",
    "chronic cough": "Pulmonology",

    "phlegm": "Pulmonology",
    "sputum": "Pulmonology",
    "yellow sputum": "Pulmonology",
    "green sputum": "Pulmonology",
    "blood in sputum": "Pulmonology",
    "hemoptysis": "Pulmonology",

    "pneumonia": "Pulmonology",
    "tb": "Pulmonology",
    "tuberculosis": "Pulmonology",
    "lung infection": "Pulmonology",
    "copd": "Pulmonology",
    "chronic bronchitis": "Pulmonology",
    "emphysema": "Pulmonology",
}

# ==============================
# ENT
# ==============================
SYM_ENT = {
    # Ear
    "ear": "ENT",
    "ears": "ENT",
    "ear pain": "ENT",
    "earache": "ENT",
    "ear discharge": "ENT",
    "ear infection": "ENT",
    "ear blockage": "ENT",
    "blocked ear": "ENT",
    "hearing loss": "ENT",
    "reduced hearing": "ENT",
    "deafness": "ENT",
    "ringing in ear": "ENT",
    "tinnitus": "ENT",
    "vertigo with ear problem": "ENT",

    # Nose
    "nose": "ENT",
    "nasal": "ENT",
    "runny nose": "ENT",
    "running nose": "ENT",
    "blocked nose": "ENT",
    "stuffy nose": "ENT",
    "nose block": "ENT",
    "sneezing": "ENT",
    "continuous sneezing": "ENT",
    "snoring": "ENT",
    "sinus": "ENT",
    "sinusitis": "ENT",
    "facial pressure": "ENT",
    "post nasal drip": "ENT",

    # Throat
    "throat": "ENT",
    "sore throat": "ENT",
    "throat pain": "ENT",
    "itchy throat": "ENT",
    "difficulty swallowing": "ENT",
    "pain on swallowing": "ENT",
    "hoarseness": "ENT",
    "changed voice": "ENT",
    "voice change": "ENT",
    "tonsil": "ENT",
    "tonsils": "ENT",
    "enlarged tonsils": "ENT",
    "throat infection": "ENT",
}

# ==============================
# OPHTHALMOLOGY
# ==============================
SYM_OPHTHALMOLOGY = {
    "eye": "Ophthalmology",
    "eyes": "Ophthalmology",
    "eyelid": "Ophthalmology",
    "eyelids": "Ophthalmology",
    "vision": "Ophthalmology",
    "weak vision": "Ophthalmology",
    "blurry vision": "Ophthalmology",
    "blurred vision": "Ophthalmology",
    "double vision": "Ophthalmology",
    "loss of vision": "Ophthalmology",

    "red eye": "Ophthalmology",
    "redness in eye": "Ophthalmology",
    "pink eye": "Ophthalmology",
    "conjunctivitis": "Ophthalmology",

    "itchy eyes": "Ophthalmology",
    "eye itching": "Ophthalmology",
    "eye irritation": "Ophthalmology",
    "eye pain": "Ophthalmology",
    "burning eyes": "Ophthalmology",

    "watering eyes": "Ophthalmology",
    "tearing eyes": "Ophthalmology",
    "dry eyes": "Ophthalmology",
    "gritty sensation in eyes": "Ophthalmology",
    "sensitivity to light": "Ophthalmology",
    "photophobia": "Ophthalmology",
}

# ==============================
# GASTROENTEROLOGY
# ==============================
SYM_GASTROENTEROLOGY = {
    "stomach": "Gastroenterology",
    "tummy": "Gastroenterology",
    "belly": "Gastroenterology",
    "abdomen": "Gastroenterology",
    "abdominal pain": "Gastroenterology",
    "stomach pain": "Gastroenterology",
    "upper abdominal pain": "Gastroenterology",
    "lower abdominal pain": "Gastroenterology",
    "cramps in stomach": "Gastroenterology",

    "gas": "Gastroenterology",
    "acidity": "Gastroenterology",
    "bloating": "Gastroenterology",
    "indigestion": "Gastroenterology",
    "heartburn": "Gastroenterology",
    "burning in chest after food": "Gastroenterology",

    "nausea": "Gastroenterology",
    "vomit": "Gastroenterology",
    "vomiting": "Gastroenterology",
    "vomiting blood": "Gastroenterology",
    "loose motion": "Gastroenterology",
    "diarrhea": "Gastroenterology",
    "watery stools": "Gastroenterology",
    "frequent stools": "Gastroenterology",
    "constipation": "Gastroenterology",
    "hard stool": "Gastroenterology",
    "no stool": "Gastroenterology",

    "blood in stool": "Gastroenterology",
    "black stool": "Gastroenterology",
    "sticky black stool": "Gastroenterology",
    "mucus in stool": "Gastroenterology",

    "liver": "Gastroenterology",
    "liver pain": "Gastroenterology",
    "jaundice": "Gastroenterology",
    "yellow eyes": "Gastroenterology",
    "yellow urine": "Gastroenterology",
    "hepatitis": "Gastroenterology",

    "pancreas": "Gastroenterology",
    "pancreatitis": "Gastroenterology",
    "severe upper abdominal pain radiating to back": "Gastroenterology",

    "ulcer": "Gastroenterology",
    "gastric ulcer": "Gastroenterology",
    "duodenal ulcer": "Gastroenterology",

    "rectal pain": "Gastroenterology",
    "pain while passing stool": "Gastroenterology",
    "piles": "Gastroenterology",
    "hemorrhoids": "Gastroenterology",
    "anal fissure": "Gastroenterology",
}

# ==============================
# ORTHOPEDICS
# ==============================
SYM_ORTHOPEDICS = {
    "neck": "Orthopedics",
    "neck pain": "Orthopedics",
    "stiff neck": "Orthopedics",
    "shoulder": "Orthopedics",
    "shoulder pain": "Orthopedics",
    "frozen shoulder": "Orthopedics",

    "arm": "Orthopedics",
    "arms": "Orthopedics",
    "arm pain": "Orthopedics",
    "elbow": "Orthopedics",
    "elbow pain": "Orthopedics",
    "wrist": "Orthopedics",
    "wrist pain": "Orthopedics",
    "hand": "Orthopedics",
    "hands": "Orthopedics",
    "hand pain": "Orthopedics",
    "finger": "Orthopedics",
    "fingers": "Orthopedics",
    "finger pain": "Orthopedics",

    "back": "Orthopedics",
    "back pain": "Orthopedics",
    "lower back": "Orthopedics",
    "lower back pain": "Orthopedics",
    "mid back pain": "Orthopedics",
    "spine": "Orthopedics",
    "spinal pain": "Orthopedics",
    "slip disc": "Orthopedics",

    "hip": "Orthopedics",
    "hip pain": "Orthopedics",
    "leg": "Orthopedics",
    "legs": "Orthopedics",
    "leg pain": "Orthopedics",
    "thigh": "Orthopedics",
    "thigh pain": "Orthopedics",
    "knee": "Orthopedics",
    "knees": "Orthopedics",
    "knee pain": "Orthopedics",
    "ankle": "Orthopedics",
    "ankles": "Orthopedics",
    "ankle pain": "Orthopedics",
    "foot": "Orthopedics",
    "feet": "Orthopedics",
    "foot pain": "Orthopedics",
    "heel pain": "Orthopedics",
    "toe": "Orthopedics",
    "toes": "Orthopedics",

    "joint": "Orthopedics",
    "joints": "Orthopedics",
    "joint pain": "Orthopedics",
    "stiff joints": "Orthopedics",
    "swollen joints": "Orthopedics",
    "arthritis": "Orthopedics",
    "osteoarthritis": "Orthopedics",
    "rheumatoid arthritis": "Orthopedics",
    "spondylitis": "Orthopedics",
    "sprain": "Orthopedics",
    "strain": "Orthopedics",
    "fracture": "Orthopedics",
    "bone pain": "Orthopedics",
    "bone injury": "Orthopedics",
}

# ==============================
# DERMATOLOGY
# ==============================
SYM_DERMATOLOGY = {
    "skin": "Dermatology",
    "scalp": "Dermatology",
    "hair": "Dermatology",
    "hair fall": "Dermatology",
    "hair loss": "Dermatology",
    "dandruff": "Dermatology",

    "face": "Dermatology",
    "cheek": "Dermatology",
    "cheeks": "Dermatology",
    "lips": "Dermatology",
    "lip": "Dermatology",

    "rash": "Dermatology",
    "rashes": "Dermatology",
    "itch": "Dermatology",
    "itchy": "Dermatology",
    "itching": "Dermatology",
    "allergy": "Dermatology",
    "allergic rash": "Dermatology",
    "hives": "Dermatology",
    "urticaria": "Dermatology",
    "red spots": "Dermatology",
    "red patches": "Dermatology",
    "dry skin": "Dermatology",
    "peeling skin": "Dermatology",

    "pimple": "Dermatology",
    "pimples": "Dermatology",
    "acne": "Dermatology",
    "blackheads": "Dermatology",
    "whiteheads": "Dermatology",

    "boil": "Dermatology",
    "boils": "Dermatology",
    "blister": "Dermatology",
    "blisters": "Dermatology",
    "wound": "Dermatology",
    "cuts": "Dermatology",
    "cut": "Dermatology",
    "burn": "Dermatology",
    "burns": "Dermatology",
    "sunburn": "Dermatology",
    "scar": "Dermatology",
    "scars": "Dermatology",

    "white patch": "Dermatology",
    "white patches": "Dermatology",
    "vitiligo": "Dermatology",
    "pigmentation": "Dermatology",
    "dark spots": "Dermatology",
    "tanning": "Dermatology",
    "skin infection": "Dermatology",
    "ringworm": "Dermatology",
    "fungal infection": "Dermatology",

    "nail": "Dermatology",
    "nails": "Dermatology",
    "nail infection": "Dermatology",
}

# ==============================
# NEPHROLOGY
# ==============================
SYM_NEPHROLOGY = {
    "kidney": "Nephrology",
    "kidneys": "Nephrology",
    "renal": "Nephrology",
    "creatinine": "Nephrology",
    "reduced urine": "Nephrology",
    "less urine": "Nephrology",
    "no urine": "Nephrology",
    "swelling in feet": "Nephrology",
    "swelling of feet": "Nephrology",
    "leg swelling": "Nephrology",
    "puffy face": "Nephrology",
    "facial puffiness": "Nephrology",
    "edema": "Nephrology",
    "protein in urine": "Nephrology",
}

# ==============================
# UROLOGY
# ==============================
SYM_UROLOGY = {
    "urine": "Urology",
    "urinary": "Urology",
    "pee": "Urology",
    "frequent urination": "Urology",
    "increased urination": "Urology",
    "night urination": "Urology",
    "nocturia": "Urology",
    "urgency to pass urine": "Urology",
    "urgency in urination": "Urology",
    "dribbling urine": "Urology",

    "burning urine": "Urology",
    "burning urination": "Urology",
    "painful urination": "Urology",
    "pain while passing urine": "Urology",
    "blood in urine": "Urology",
    "red urine": "Urology",
    "hematuria": "Urology",

    "bladder": "Urology",
    "urethra": "Urology",
    "urinary infection": "Urology",
    "uti": "Urology",

    "stone": "Urology",
    "kidney stone": "Urology",
    "renal stone": "Urology",
    "urinary stone": "Urology",

    "prostate": "Urology",
    "enlarged prostate": "Urology",
    "prostatism": "Urology",

    "penis": "Urology",
    "testicle": "Urology",
    "testicles": "Urology",
    "scrotum": "Urology",
    "pain in testicle": "Urology",
}

# ==============================
# GYNECOLOGY
# ==============================
SYM_GYNECOLOGY = {
    "pregnant": "Gynecology",
    "pregnancy": "Gynecology",
    "missed period": "Gynecology",
    "missed periods": "Gynecology",

    "period": "Gynecology",
    "periods": "Gynecology",
    "menses": "Gynecology",
    "menstruation": "Gynecology",
    "irregular periods": "Gynecology",
    "heavy bleeding": "Gynecology",
    "menorrhagia": "Gynecology",
    "less bleeding": "Gynecology",
    "scanty periods": "Gynecology",
    "painful periods": "Gynecology",
    "dysmenorrhea": "Gynecology",

    "white discharge": "Gynecology",
    "vaginal discharge": "Gynecology",
    "itching in vagina": "Gynecology",
    "smelly discharge": "Gynecology",

    "vagina": "Gynecology",
    "uterus": "Gynecology",
    "ovary": "Gynecology",
    "ovaries": "Gynecology",
    "pcod": "Gynecology",
    "pcos": "Gynecology",
    "fibroid": "Gynecology",
    "fibroids": "Gynecology",
    "pelvic pain": "Gynecology",
    "lower abdominal pain in female": "Gynecology",

    "antenatal checkup": "Gynecology",
    "postnatal checkup": "Gynecology",
}

# ==============================
# PEDIATRICS
# ==============================
SYM_PEDIATRICS = {
    "baby": "Pediatrics",
    "child": "Pediatrics",
    "kid": "Pediatrics",
    "infant": "Pediatrics",
    "newborn": "Pediatrics",

    "not feeding": "Pediatrics",
    "not eating": "Pediatrics",
    "poor feeding": "Pediatrics",
    "vomiting in child": "Pediatrics",
    "diarrhea in child": "Pediatrics",
    "fever in child": "Pediatrics",

    "excessive crying": "Pediatrics",
    "crying baby": "Pediatrics",
    "irritable child": "Pediatrics",

    "delayed milestones": "Pediatrics",
    "developmental delay": "Pediatrics",
    "not gaining weight": "Pediatrics",
    "poor weight gain": "Pediatrics",

    "vaccination": "Pediatrics",
    "immunization": "Pediatrics",
}

# ==============================
# NEUROLOGY
# ==============================
SYM_NEUROLOGY = {
    "head": "Neurology",
    "headache": "Neurology",
    "severe headache": "Neurology",
    "chronic headache": "Neurology",
    "migraine": "Neurology",
    "one sided headache": "Neurology",

    "brain": "Neurology",
    "seizure": "Neurology",
    "seizures": "Neurology",
    "fits": "Neurology",
    "convulsion": "Neurology",
    "convulsions": "Neurology",

    "paralysis": "Neurology",
    "weakness of arm": "Neurology",
    "weakness of leg": "Neurology",
    "one side weakness": "Neurology",

    "tingling": "Neurology",
    "numbness": "Neurology",
    "pins and needles": "Neurology",

    "imbalance": "Neurology",
    "difficulty walking": "Neurology",
    "unsteady gait": "Neurology",
    "vertigo": "Neurology",

    "loss of consciousness": "Neurology",
    "memory loss": "Neurology",
    "forgetfulness": "Neurology",
    "confusion": "Neurology",
    "epilepsy": "Neurology",
}

# ==============================
# PSYCHIATRY
# ==============================
SYM_PSYCHIATRY = {
    "mind": "Psychiatry",
    "stress": "Psychiatry",
    "tension": "Psychiatry",
    "anxiety": "Psychiatry",
    "panic": "Psychiatry",
    "panic attacks": "Psychiatry",
    "phobia": "Psychiatry",

    "depression": "Psychiatry",
    "sadness": "Psychiatry",
    "low mood": "Psychiatry",
    "feeling hopeless": "Psychiatry",
    "loss of interest": "Psychiatry",

    "fear": "Psychiatry",
    "overthinking": "Psychiatry",
    "racing thoughts": "Psychiatry",

    "suicidal thoughts": "Psychiatry",
    "want to die": "Psychiatry",

    "sleep problem": "Psychiatry",
    "insomnia": "Psychiatry",
    "no sleep": "Psychiatry",
    "excessive sleep": "Psychiatry",
    "nightmares": "Psychiatry",

    "anger": "Psychiatry",
    "irritability": "Psychiatry",
    "aggression": "Psychiatry",

    "addiction": "Psychiatry",
    "alcohol": "Psychiatry",
    "smoking": "Psychiatry",
    "drug abuse": "Psychiatry",
    "substance abuse": "Psychiatry",
}

# ==============================
# ONCOLOGY
# ==============================
SYM_ONCOLOGY = {
    "lump": "Oncology",
    "mass": "Oncology",
    "tumor": "Oncology",
    "cancer": "Oncology",
    "suspicious lump": "Oncology",
    "breast lump": "Oncology",
    "neck lump": "Oncology",
    "axillary lump": "Oncology",
    "lymph node": "Oncology",
    "swollen glands": "Oncology",

    "unexplained weight loss": "Oncology",
    "loss of weight without reason": "Oncology",
    "blood in stool long time": "Oncology",
    "blood in urine long time": "Oncology",
    "long standing cough with blood": "Oncology",

    "non healing ulcer": "Oncology",
    "non healing wound": "Oncology",
    "oral ulcer not healing": "Oncology",
}

# ==============================
# RADIOLOGY
# ==============================
SYM_RADIOLOGY = {
    "injury": "Radiology",
    "trauma": "Radiology",
    "road accident": "Radiology",
    "accident": "Radiology",
    "fall from height": "Radiology",
    "fall": "Radiology",
    "suspected fracture": "Radiology",
    "suspected bone injury": "Radiology",

    "xray": "Radiology",
    "x-ray": "Radiology",
    "ct scan": "Radiology",
    "mri": "Radiology",
    "ultrasound": "Radiology",
    "usg": "Radiology",
    "scan": "Radiology",

    "internal bleeding": "Radiology",
    "head injury": "Radiology",
    "rib fracture": "Radiology",
    "spine injury": "Radiology",
}

# ==============================
# FINAL MERGED DICTIONARY
# ==============================
BP_TO_DEPT = {}
for _d in [
    SYM_GENERAL_MEDICINE,
    SYM_CARDIOLOGY,
    SYM_PULMONOLOGY,
    SYM_ENT,
    SYM_OPHTHALMOLOGY,
    SYM_GASTROENTEROLOGY,
    SYM_ORTHOPEDICS,
    SYM_DERMATOLOGY,
    SYM_NEPHROLOGY,
    SYM_UROLOGY,
    SYM_GYNECOLOGY,
    SYM_PEDIATRICS,
    SYM_NEUROLOGY,
    SYM_PSYCHIATRY,
    SYM_ONCOLOGY,
    SYM_RADIOLOGY,
]:
    BP_TO_DEPT.update(_d)





def fallback_by_bodypart(text: str) -> Optional[Dict[str, Any]]:

    
    t = _normalize(text)

    # Body-part → department mapping
    for part, dept in BP_TO_DEPT.items():

        # Check if body part is present
        if re.search(r'\b' + re.escape(part) + r'\b', t):

            # CASE 1 — user expresses pain/hurt/burning etc.
            for pw in PAIN_WORDS:
                if pw in t:
                    return {
                        "symptom": f"body_part:{part}",
                        "matched_kw": f"{part} {pw}",
                        "dept": dept,
                        "severity": "moderate",
                        "score": 0.7
                    }

            # CASE 2 — body part mentioned but no pain word
            return {
                "symptom": f"body_part:{part}",
                "matched_kw": part,
                "dept": dept,
                "severity": "mild",
                "score": 0.3
            }

    return None


# -------------------- AGE / GENDER ADJUSTMENT -------------------- #

def _age_gender_adjustments(
    detected: List[Dict[str, Any]],
    age: Optional[int],
    gender: Optional[str]
) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []

    for d in detected:
        dd = d.copy()

        # Elderly escalation
        if age is not None and age >= 60:
            if dd["dept"] in ("Cardiology", "Pulmonology", "Neurology", "Nephrology", "Orthopedics"):
                cur = dd.get("severity", "normal")
                cur_val = SEVERITY_SCORE.get(cur, 1)
                if cur_val < SEVERITY_SCORE["emergency"]:
                    new_val = min(SEVERITY_SCORE["emergency"], cur_val + 1)
                    dd["severity"] = next(k for k, v in SEVERITY_SCORE.items() if v == new_val)
                    dd["score"] = min(1.0, dd.get("score", 0.6) + 0.15)

        # Female gynecology boost
        if gender and gender.lower() in ("female", "f"):
            if dd["dept"] == "Gynecology":
                dd["score"] = min(1.0, dd.get("score", 0.6) + 0.2)
                if dd.get("severity") == "moderate":
                    dd["severity"] = "severe"

        out.append(dd)

    return out


# -------------------- AGGREGATION LOGIC -------------------- #

def aggregate_matches(detected: List[Dict[str, Any]]) -> Dict[str, Any]:
    if not detected:
        return {
            "primary_department": DEFAULT_RESULT.get("dept", "General Medicine"),
            "other_possible_departments": [],
            "severity": DEFAULT_RESULT.get("severity", "mild"),
            "is_emergency": False,
            "matched_symptoms": [],
            "confidence": 0.0
        }

    # Emergency?
    is_emergency = any(d.get("severity") == "emergency" for d in detected)

    # Overall severity = highest severity among matches
    sev_vals = [SEVERITY_SCORE.get(d.get("severity", "mild"), 1) for d in detected]
    max_sev_val = max(sev_vals)
    severity_final = next((k for k, v in SEVERITY_SCORE.items() if v == max_sev_val), "moderate")

    # Department scoring
    dept_scores = defaultdict(float)
    for d in detected:
        weight = SEVERITY_SCORE.get(d.get("severity", "mild"), 1)
        dept_scores[d["dept"]] += d.get("score", 0.7) * weight

    sorted_depts = sorted(dept_scores.items(), key=lambda x: x[1], reverse=True)
    primary_dept = sorted_depts[0][0] if sorted_depts else DEFAULT_RESULT.get("dept", "General Medicine")
    other_depts = [d for d, _ in sorted_depts[1:4]]

    # Sorted matched list
    matched_sorted = sorted(
        detected,
        key=lambda x: (SEVERITY_SCORE.get(x.get("severity", "mild"), 1), x.get("score", 0)),
        reverse=True
    )

    # Confidence heuristic
    top_scores = [m.get("score", 0.6) for m in matched_sorted[:3]]
    avg_top = sum(top_scores) / len(top_scores) if top_scores else 0.3
    sev_factor = max_sev_val / max(SEVERITY_SCORE.values())
    confidence = round(min(1.0, 0.3 + 0.7 * (0.6 * avg_top + 0.4 * sev_factor)), 2)

    return {
        "primary_department": primary_dept,
        "other_possible_departments": other_depts,
        "severity": severity_final,
        "is_emergency": is_emergency,
        "matched_symptoms": matched_sorted,
        "confidence": confidence
    }


# -------------------- ADVICE TEXT -------------------- #

def produce_advice(agg: Dict[str, Any]) -> Tuple[str, str]:
    severity = agg["severity"]
    primary = agg["primary_department"]
    is_emergency = agg["is_emergency"]

    if is_emergency or severity == "emergency":
        return (
            "Emergency detected — go to the nearest emergency department or call emergency services immediately.",
            "call_emergency"
        )
    if severity == "severe":
        return (
            f"High priority: please contact or visit the {primary} department as soon as possible.",
            "visit_urgent"
        )
    if severity == "moderate":
        return (
            f"Please book an appointment with {primary} or consult a physician within 24–48 hours.",
            "visit_within_48h"
        )
    return (
        f"Low priority: self-care may help, but consult {primary} if symptoms persist or worsen.",
        "self_care"
    )


# -------------------- PUBLIC API -------------------- #

def assess(query: str, age: Optional[int] = None, gender: Optional[str] = None) -> Dict[str, Any]:
    """
    Main entry: analyze `query` and return structured triage JSON.
    """
    result_base: Dict[str, Any] = {
        "primary_department": DEFAULT_RESULT.get("dept", "General Medicine"),
        "other_possible_departments": [],
        "severity": DEFAULT_RESULT.get("severity", "normal"),
        "is_emergency": False,
        "confidence": 0.0,
        "matched_symptoms": [],
        "advice_text": "",
        "recommended_action": "",
        "timestamp": _now_iso(),
        "query": query,
        "age": age,
        "gender": gender,
    }

    if not query or not isinstance(query, str) or len(query.strip()) < 2:
        result_base.update({
            "advice_text": "Please provide more details about your symptoms.",
            "recommended_action": "ask_for_more_info"
        })
        return result_base

    text_norm = _normalize(query)

    # 1. Global red flags
    gflag = _find_global_red_flag(text_norm)
    if gflag:
        result_base.update({
            "primary_department": "Emergency",
            "other_possible_departments": [],
            "severity": "emergency",
            "is_emergency": True,
            "confidence": 1.0,
            "matched_symptoms": [{
                "symptom": "global_red_flag",
                "matched_kw": gflag,
                "dept": "Emergency",
                "severity": "emergency",
                "score": 1.0
            }],
            "advice_text": "Immediate emergency — call emergency services or go to the nearest emergency department.",
            "recommended_action": "call_emergency"
        })
        return result_base

    # 2. Detect symptoms
    detected = detect_symptoms(text_norm)

    # 3. Fallback by body part if nothing matched
    if not detected:
        fb = fallback_by_bodypart(text_norm)
        if fb:
            detected = [fb]
        else:
            result_base.update({
                "advice_text": (
                    "No clear symptom detected. Please describe your symptoms more clearly "
                    "(for example: 'I have chest pain' or 'my right eye is blurry')."
                ),
                "recommended_action": "ask_for_more_info",
                "confidence": 0.1
            })
            return result_base

    # 4. Age / Gender adjustments
    detected = _age_gender_adjustments(detected, age, gender)

    # 5. Aggregate
    agg = aggregate_matches(detected)

    # 6. Advice + recommended_action
    advice_text, recommended_action = produce_advice(agg)

    # 7. Build final result
    final = {
        "primary_department": agg["primary_department"],
        "other_possible_departments": agg["other_possible_departments"],
        "severity": agg["severity"],
        "is_emergency": agg["is_emergency"],
        "confidence": agg["confidence"],
        "matched_symptoms": agg["matched_symptoms"],
        "advice_text": advice_text,
        "recommended_action": recommended_action,
        "timestamp": _now_iso(),
        "query": query,
        "age": age,
        "gender": gender
    }
    return final


# -------------------- DEBUG HELPERS -------------------- #

def export_expanded_summary(path: str = "symptom_engine_summary.json") -> str:
    """
    Small JSON file summarizing all canonical symptoms, their departments,
    baseline severity, and keywords count.
    """
    out: Dict[str, Any] = {}
    for canon, v in SYM_INDEX.items():
        out[canon] = {
            "dept": v["dept"],
            "severity": v["severity"],
            "keywords_count": len(v["keywords"]),
            "sample_keywords": v["keywords"][:6],
            "red_flags": v.get("red_flags", []),
        }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    return path


def _self_test():
    tests = [
        ("I cannot see from my right eye properly", None, None),
        ("sudden chest pain radiating to my left arm and sweating", 45, "male"),
        ("mild cough and runny nose for 2 days", None, None),
        ("severe abdominal pain and a rigid belly", None, None),
        ("baby not moving since yesterday", 28, "female"),
        ("I feel dizzy and lightheaded", 70, "male"),
        ("I have low sugar and I'm sweating", None, None),
        ("my leg is swollen and painful", None, None),
        ("I'm pregnant and I'm having heavy vaginal bleeding", 30, "female"),
        ("I have a lump that is growing on my arm", None, None),
    ]
    for q, age, gender in tests:
        r = assess(q, age, gender)
        print("Q:", q)
        print(" -> dept:", r["primary_department"],
              "| severity:", r["severity"],
              "| emergency:", r["is_emergency"],
              "| confidence:", r["confidence"])
        print("   advice:", r["advice_text"])
        print()

if __name__ == "__main__":
    print("Symptom engine self-test running...")
    _self_test()
