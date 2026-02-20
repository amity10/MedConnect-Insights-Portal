from django.shortcuts import render
from django.http import JsonResponse, HttpResponseBadRequest
from django.views.decorators.csrf import csrf_exempt
import json

from health.models import SymptomInput
from hospital.models import Hospital, Doctor
from health.utils.assessment_engine import assess_symptoms
from health.utils.hospital_recommender import get_hospitals_for_user
from django.contrib.auth.decorators import login_required
from medconnect.utils import login_required_popup


@csrf_exempt
def health_check_api(request):

    if request.method != "POST":
        return JsonResponse({"error": "Only POST allowed"}, status=405)

    try:
        payload = json.loads(request.body.decode("utf-8"))
    except:
        return HttpResponseBadRequest("Invalid JSON")

    symptoms = (payload.get("symptoms") or "").strip()
    age = payload.get("age")
    gender = payload.get("gender")
    city = (payload.get("city") or "").strip()

    if not symptoms:
        return JsonResponse({"error": "Symptoms text is required"}, status=400)

    result = assess_symptoms(
        user=request.user if request.user.is_authenticated else None,
        symptoms_text=symptoms,
        age=age,
        gender=gender
    )

    condition_level = result.get("condition_level")
    suggested_department = result.get("suggested_department")
    emergency_flag = condition_level == "emergency"

    recommended_hospitals = []
    if suggested_department:
        recommended_hospitals = get_hospitals_for_user(
            department_name=suggested_department,
            user_city=city,
            emergency=emergency_flag
        )

    if request.user.is_authenticated:
        SymptomInput.objects.create(
            user=request.user,
            symptoms_text=symptoms,
            detected_keywords=result.get("detected_keywords"),
            condition_level=condition_level,
            suggested_department=suggested_department,
            recommended_action=result.get("recommended_action"),
        )

    clean_hospitals = []
    for h in recommended_hospitals:
        clean_hospitals.append({
            "id": h["id"],
            "name": h["name"],
            "city": h["city"],
            "state": h["state"],
            "available_beds": h["available_beds"],
            "total_beds": h["total_beds"],
            "available_icu_beds": h["available_icu_beds"],
            "total_icu_beds": h["total_icu_beds"],
            "is_emergency_available": h["is_emergency_available"],
        })

    return JsonResponse({
        "status": "ok",
        "query": symptoms,
        "condition_level": condition_level,
        "suggested_department": suggested_department,
        "recommended_action": result.get("recommended_action"),
        "detected_keywords": result.get("detected_keywords"),
        "matched_keys": result.get("matched_keys"),
        "is_emergency": result.get("is_emergency"),
        "other_departments": result.get("other_departments"),
        "advice_text": result.get("advice_text"),
        "raw_engine_result": result.get("raw_engine_result"),
        "recommended_hospitals": clean_hospitals,
        "nearby_hospitals": clean_hospitals,
        "nearby_hospitals_count": len(clean_hospitals),
    })



@login_required_popup
def health_check_page(request):
    return render(request, "health/assessment.html")
