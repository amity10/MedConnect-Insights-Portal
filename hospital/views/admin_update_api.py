# hospital/views/admin_update_api.py

import json
from django.http import JsonResponse, HttpResponseBadRequest
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from hospital.models import Hospital, BedAvailability, ICUStatus, Department

from .admin_helpers import get_admin_hospital


# -----------------------------------------------------
# Update Bed Availability
# -----------------------------------------------------
@csrf_exempt
@login_required
def api_update_beds(request):
    if request.method != "POST":
        return HttpResponseBadRequest("POST required")

    admin_hospital = get_admin_hospital(request.user)
    if admin_hospital is None:
        return JsonResponse({"error": "Unauthorized"}, status=403)

    data = json.loads(request.body.decode("utf-8"))

    beds = BedAvailability.objects.get_or_create(hospital=admin_hospital)[0]
    beds.total_beds = data.get("total_beds", beds.total_beds)
    beds.available_beds = data.get("available_beds", beds.available_beds)
    beds.save()

    return JsonResponse({"ok": True, "updated": "beds"})


# -----------------------------------------------------
# Update ICU Availability
# -----------------------------------------------------
@csrf_exempt
@login_required
def api_update_icu(request):
    if request.method != "POST":
        return HttpResponseBadRequest("POST required")

    admin_hospital = get_admin_hospital(request.user)
    if admin_hospital is None:
        return JsonResponse({"error": "Unauthorized"}, status=403)

    data = json.loads(request.body.decode("utf-8"))

    icu = ICUStatus.objects.get_or_create(hospital=admin_hospital)[0]
    icu.total_icu_beds = data.get("total_icu_beds", icu.total_icu_beds)
    icu.available_icu_beds = data.get("available_icu_beds", icu.available_icu_beds)
    icu.save()

    return JsonResponse({"ok": True, "updated": "icu"})


# -----------------------------------------------------
# Update Emergency Availability
# -----------------------------------------------------
@csrf_exempt
@login_required
def api_update_emergency(request):
    if request.method != "POST":
        return HttpResponseBadRequest("POST required")

    admin_hospital = get_admin_hospital(request.user)
    if admin_hospital is None:
        return JsonResponse({"error": "Unauthorized"}, status=403)

    data = json.loads(request.body.decode("utf-8"))

    admin_hospital.is_emergency_available = data.get("is_emergency_available", False)
    admin_hospital.save()

    return JsonResponse({"ok": True, "updated": "emergency"})
