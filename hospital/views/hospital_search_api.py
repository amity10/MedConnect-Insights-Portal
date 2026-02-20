import json
from django.http import JsonResponse, HttpResponseBadRequest
from django.views.decorators.csrf import csrf_exempt

from hospital.models import Hospital, Department, BedAvailability, ICUStatus
from users.models import UserProfile


def serialize_hospital(h):
    bed = BedAvailability.objects.filter(hospital=h).first()
    icu = ICUStatus.objects.filter(hospital=h).first()

    return {
        "id": h.id,
        "name": h.name,
        "city": h.city,
        "state": h.state,
        "pincode": h.pincode,
        "is_emergency_available": h.is_emergency_available,
        "available_beds": bed.available_beds if bed else None,
        "total_beds": bed.total_beds if bed else None,
        "available_icu_beds": icu.available_icu_beds if icu else None,
        "total_icu_beds": icu.total_icu_beds if icu else None,
    }


@csrf_exempt
def api_search_hospitals(request):
    try:
        data = json.loads(request.body.decode("utf-8"))
    except Exception:
        return HttpResponseBadRequest("Invalid JSON")

    use_registered = data.get("use_registered")
    city = (data.get("city") or "").strip()
    state = (data.get("state") or "").strip()
    department = data.get("department")
    emergency = data.get("emergency")

    qs = Hospital.objects.none()
    user_pincode = None  # 🔥 NEW

    # =================================================
    # 📍 LOCATION LOGIC (UNCHANGED)
    # =================================================
    if use_registered:
        if not request.user.is_authenticated:
            return JsonResponse(
                {"error": "Please login to use registered location"},
                status=401
            )

        profile = UserProfile.objects.filter(user=request.user).first()
        if not profile:
            return JsonResponse({"hospitals": []})

        profile_city = (profile.city or "").strip()
        profile_state = (profile.state or "").strip()
        user_pincode = (profile.pincode or "").strip()  # 🔥 NEW

        # 1️⃣ CITY FIRST
        if profile_city:
            qs = Hospital.objects.filter(city__icontains=profile_city)

        # 2️⃣ STATE FALLBACK
        if not qs.exists() and profile_state:
            qs = Hospital.objects.filter(state__icontains=profile_state)

    else:
        # =================================================
        # 🏙️ MANUAL SEARCH (CITY → STATE)
        # =================================================
        if city:
            qs = Hospital.objects.filter(city__icontains=city)
        elif state:
            qs = Hospital.objects.filter(state__icontains=state)
        else:
            return JsonResponse({
                "hospitals": [],
                "message": "Please provide city or state"
            })

    # =================================================
    # 🏥 DEPARTMENT FILTER (UNCHANGED)
    # =================================================
    if department:
        dept_ids = Department.objects.filter(
            name__icontains=department.strip()
        ).values_list("hospital_id", flat=True)
        qs = qs.filter(id__in=dept_ids)

    # =================================================
    # 🚑 EMERGENCY FILTER (UNCHANGED)
    # =================================================
    if emergency == "true":
        qs = qs.filter(is_emergency_available=True)
    elif emergency == "false":
        qs = qs.filter(is_emergency_available=False)

    if not qs.exists():
        return JsonResponse({
            "hospitals": [],
            "message": "No hospitals found for the selected location."
        })

    # =================================================
    # 🔥 EMERGENCY-FIRST + NEAREST SORTING (NEW)
    # =================================================
    hospitals = list(qs)

    def sort_key(h):
        # Emergency first
        emergency_rank = 0 if h.is_emergency_available else 1

        # Distance by pincode (if available)
        if user_pincode and h.pincode and user_pincode.isdigit() and h.pincode.isdigit():
            distance = abs(int(user_pincode) - int(h.pincode))
        else:
            distance = 999999  # fallback

        return (emergency_rank, distance)

    hospitals.sort(key=sort_key)

    # =================================================
    # 📤 RESPONSE
    # =================================================
    results = []
    for h in hospitals:
        hospital_data = serialize_hospital(h)
        hospital_data["department"] = department
        results.append(hospital_data)

    return JsonResponse({"hospitals": results})
