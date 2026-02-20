# health/models/load_symptoms.py

from health.models.symptom import Symptom
from health.knowledge.symptom_engine import BP_TO_DEPT, get_severity

def load_symptoms_to_db():
    """
    Loads ALL symptoms from BP_TO_DEPT into Symptom model.
    This gives ~530 symptoms with department + severity.
    """

    count = 0

    for symptom, dept in BP_TO_DEPT.items():

        severity = get_severity(symptom)

        Symptom.objects.update_or_create(
            name=symptom,
            defaults={
                "body_system": dept,
                "severity_hint": severity,
                "description": f"Auto-imported symptom for {dept}"
            }
        )

        count += 1

    return f"Inserted or updated {count} symptoms into DB."
