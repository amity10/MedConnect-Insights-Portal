from django.http import JsonResponse, HttpResponseBadRequest
from django.views.decorators.csrf import csrf_exempt

from hospital.models import Visit, HospitalAdminProfile
from medconnect.utils import hospital_admin_required


@csrf_exempt
@hospital_admin_required
def api_update_visit_status(request):
    if request.method != "POST":
        return HttpResponseBadRequest("Invalid request")

    visit_id = request.POST.get("visit_id")
    status = request.POST.get("status")

    if not visit_id or not status:
        return HttpResponseBadRequest("Missing data")

    if status not in ["planned", "completed", "missed", "cancelled"]:
        return HttpResponseBadRequest("Invalid status")

    admin_profile = HospitalAdminProfile.objects.get(user=request.user)

    try:
        visit = Visit.objects.get(
            id=visit_id,
            hospital=admin_profile.hospital
        )
    except Visit.DoesNotExist:
        return JsonResponse({"error": "Visit not found"}, status=404)

    visit.status = status
    visit.save()

    return JsonResponse({
        "ok": True,
        "status": status
    })
