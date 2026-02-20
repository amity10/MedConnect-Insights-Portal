import json
from django.http import JsonResponse, HttpResponseBadRequest
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from hospital.models import Hospital, Doctor
from health.models import VisitRecord


@csrf_exempt
@require_POST
def save_visit_api(request):

    if not request.user.is_authenticated:
        return JsonResponse({"error": "Login required"}, status=401)

    try:
        data = json.loads(request.body.decode("utf-8"))
    except:
        return HttpResponseBadRequest("Invalid JSON")

    hospital = None
    doctor = None

    if data.get("hospital_id"):
        hospital = Hospital.objects.filter(id=data["hospital_id"]).first()

    if data.get("doctor_id"):
        doctor = Doctor.objects.filter(id=data["doctor_id"]).first()

    visit = VisitRecord.objects.create(
        user=request.user,
        hospital=hospital,
        doctor=doctor,
        condition_at_visit=data.get("condition", ""),
        notes=data.get("notes", "")
    )

    return JsonResponse({
        "ok": True,
        "message": "Visit saved successfully",
        "visit_id": visit.id
    })


@csrf_exempt
def delete_visit_api(request, visit_id):
    if not request.user.is_authenticated:
        return JsonResponse({"error": "Login required"}, status=401)

    try:
        visit = VisitRecord.objects.get(id=visit_id, user=request.user)
    except VisitRecord.DoesNotExist:
        return JsonResponse({"error": "Visit not found"}, status=404)

    visit.delete()
    return JsonResponse({"ok": True, "message": "Visit deleted"})
