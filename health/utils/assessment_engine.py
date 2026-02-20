# health/utils/assessment_engine.py
"""
Wrapper around the NEW engine at:
    health.knowledge.symptom_engine.assess()

This file keeps the same old output structure used by views + models,
but internally uses the smarter engine.
"""

from health.knowledge.symptom_engine import assess as new_engine_assess


def assess_symptoms(user, symptoms_text: str, age=None, gender=None):
    """
    Compatibility layer.
    Maps new engine output -> old format used by health_check_api.
    """

    engine_result = new_engine_assess(
        symptoms_text,
        age=age,
        gender=gender
    )

    # Extract fields from new engine
    matched = engine_result.get("matched_symptoms", [])
    detected_keywords = [m.get("matched_kw") for m in matched if m.get("matched_kw")]
    matched_keys = [m.get("symptom") for m in matched]

    # Map to old keys
    return {
        "condition_level": engine_result.get("severity", "mild"),
        "suggested_department": engine_result.get("primary_department", "General Medicine"),
        "recommended_action": engine_result.get("recommended_action", "Monitor at home"),
        "detected_keywords": detected_keywords,
        "matched_keys": matched_keys,

        # Additional new-engine fields (can be used later)
        "confidence": engine_result.get("confidence", 0.0),
        "is_emergency": engine_result.get("is_emergency", False),
        "other_departments": engine_result.get("other_possible_departments", []),
        "advice_text": engine_result.get("advice_text", ""),
        "raw_engine_result": engine_result,
    }
