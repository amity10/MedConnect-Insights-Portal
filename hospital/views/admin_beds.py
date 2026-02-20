import json
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse

from hospital.models import (
    BedAvailability,
    ICUStatus,
    HospitalAdminProfile
)
from medconnect.utils import hospital_admin_required


@hospital_admin_required
def beds_icu_page(request):
    admin_profile = HospitalAdminProfile.objects.get(user=request.user)
    hospital = admin_profile.hospital

    beds = BedAvailability.objects.filter(hospital=hospital).first()
    icu = ICUStatus.objects.filter(hospital=hospital).first()

    return render(request, "hospital_admin/beds_icu.html", {
        "hospital": hospital,
        "beds": beds,
        "icu": icu,
    })


@hospital_admin_required
@csrf_exempt
def api_update_beds_icu(request):
    try:
        data = json.loads(request.body.decode("utf-8"))
    except Exception:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    try:
        admin_profile = HospitalAdminProfile.objects.get(user=request.user)
        hospital = admin_profile.hospital

        beds_available = data.get("beds_available")
        beds_total = data.get("beds_total")

        icu_available = data.get("icu_available")
        icu_total = data.get("icu_total")

        # =====================
        # 🛏️ BEDS (BULLETPROOF)
        # =====================
        if beds_available is not None:
            beds_available = int(beds_available)

            beds = BedAvailability.objects.filter(hospital=hospital).first()

            if beds:
                # 🔥 FIX: Ensure total_beds NEVER NULL
                if beds.total_beds is None:
                    beds.total_beds = beds_available

                beds.available_beds = beds_available
                beds.save()
            else:
                BedAvailability.objects.create(
                    hospital=hospital,
                    total_beds=beds_total or beds_available,
                    available_beds=beds_available,
                )

        # =====================
        # 🚑 ICU (SAFE)
        # =====================
        if icu_available is not None:
            icu_available = int(icu_available)

            icu = ICUStatus.objects.filter(hospital=hospital).first()

            if icu:
                if icu.total_icu_beds is None:
                    icu.total_icu_beds = icu_available

                icu.available_icu_beds = icu_available
                icu.save()
            else:
                ICUStatus.objects.create(
                    hospital=hospital,
                    total_icu_beds=icu_total or icu_available,
                    available_icu_beds=icu_available,
                )

        return JsonResponse({"ok": True})

    except Exception as e:
        print("🔥 BED/ICU ERROR:", e)
        return JsonResponse({"error": str(e)}, status=500)
