from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from health.models import SymptomInput, VisitRecord


@csrf_exempt
def visit_history_api(request):
    if not request.user.is_authenticated:
        return JsonResponse({"error": "Login required"}, status=401)

    result = []
    visits = VisitRecord.objects.filter(user=request.user).order_by("-date")

    for v in visits:
        file_list = []
        for f in v.files.all():
            file_list.append({
                "id": f.id,
                "file_url": f.file.url,
                "uploaded_at": f.uploaded_at.strftime("%Y-%m-%d %H:%M"),
            })

        result.append({
            "id": v.id,
            "hospital": v.hospital.name if v.hospital else None,
            "doctor": v.doctor.name if v.doctor else None,
            "condition": v.condition_at_visit,
            "notes": v.notes,
            "date": v.date.strftime("%Y-%m-%d %H:%M"),
            "files": file_list,
        })

    return JsonResponse({"ok": True, "count": len(result), "visits": result})


@csrf_exempt
def full_history_api(request):
    if not request.user.is_authenticated:
        return JsonResponse({"error": "Login required"}, status=401)

    timeline = []

    assessments = SymptomInput.objects.filter(user=request.user).order_by("-created_at")
    for s in assessments:
        timeline.append({
            "type": "symptom",
            "date": s.created_at.strftime("%Y-%m-%d %H:%M"),
            "symptoms_text": s.symptoms_text,
            "condition": s.condition_level,
            "department": s.suggested_department,
            "action": s.recommended_action,
        })

    visits = VisitRecord.objects.filter(user=request.user).order_by("-date")
    for v in visits:
        timeline.append({
            "type": "visit",
            "date": v.date.strftime("%Y-%m-%d %H:%M"),
            "hospital": v.hospital.name if v.hospital else None,
            "doctor": v.doctor.name if v.doctor else None,
            "condition": v.condition_at_visit,
            "notes": v.notes,
            "file": v.prescription_file.url if v.prescription_file else None
        })

    timeline.sort(key=lambda x: x["date"], reverse=True)

    return JsonResponse({"ok": True, "timeline_count": len(timeline), "timeline": timeline})

from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from health.models import SymptomInput
from hospital.models import Visit


@login_required
def medical_history_page(request):
    user = request.user

    # -----------------------------
    # 1. Assessment History
    # -----------------------------
    assessments = (
        SymptomInput.objects.filter(user=user)
        .order_by("-created_at")
    )

    # -----------------------------
    # 2. Hospital Visit History
    # -----------------------------
    visits = (
        Visit.objects.filter(user=user)
        .select_related("hospital", "doctor")
        .order_by("-visit_date")
    )

    context = {
        "assessments": assessments,
        "visits": visits,
    }

    return render(request, "health/history.html", context)
