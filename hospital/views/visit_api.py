import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from django.utils.timezone import now
from hospital.models import Visit, Hospital, Doctor


@login_required
@csrf_exempt
def api_save_visit(request):

    if request.method != "POST":
        return JsonResponse({"error": "Invalid method"}, status=405)

    try:
        data = json.loads(request.body.decode("utf-8"))
    except:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    hospital_id = data.get("hospital_id")
    doctor_id = data.get("doctor_id")
    visit_date = data.get("visit_date")
    notes = data.get("notes", "")

    if not hospital_id or not doctor_id or not visit_date:
        return JsonResponse(
            {"error": "Hospital, doctor and date are required"},
            status=400
        )

    # ✅ REQUIRED FIX: block past date booking
    try:
        visit_date_obj = now().strptime(visit_date, "%Y-%m-%d").date()
    except:
        return JsonResponse(
            {"error": "Invalid date format"},
            status=400
        )

    if visit_date_obj < now().date():
        return JsonResponse(
            {"error": "You cannot schedule a visit for a past date"},
            status=400
        )
    # ✅ FIX ENDS HERE

    hospital = Hospital.objects.get(id=hospital_id)
    doctor = Doctor.objects.get(id=doctor_id)

    visit = Visit.objects.create(
        user=request.user,
        hospital=hospital,
        doctor=doctor,
        visit_date=visit_date,
        status="planned"
    )

    return JsonResponse({
        "ok": True,
        "message": "Visit saved successfully",
        "visit_id": visit.id
    })


@login_required
@csrf_exempt
def api_cancel_visit(request):
    if request.method != "POST":
        return JsonResponse({"error": "Invalid request"}, status=400)

    try:
        data = json.loads(request.body.decode("utf-8"))
    except:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    visit_id = data.get("visit_id")

    visit = Visit.objects.filter(
        id=visit_id,
        user=request.user
    ).first()

    if not visit:
        return JsonResponse({"error": "Visit not found"}, status=404)

    visit.status = "cancelled"
    visit.save()

    return JsonResponse({"ok": True})
