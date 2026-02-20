# hospital/views/admin_dashboard.py

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from datetime import date
from medconnect.utils import hospital_admin_required

from hospital.models import (
    Hospital,
    Doctor,
    Department,
    BedAvailability,
    ICUStatus,
    Visit,
    HospitalAdminProfile
)


@hospital_admin_required
def hospital_admin_dashboard(request):
    try:
        admin_profile = HospitalAdminProfile.objects.get(user=request.user)
    except HospitalAdminProfile.DoesNotExist:
        return redirect("/")  # or show unauthorized page

    hospital = admin_profile.hospital

    # Counts
    total_doctors = Doctor.objects.filter(hospital=hospital).count()
    total_departments = Department.objects.filter(hospital=hospital).count()

    today = date.today()
    visits_today = Visit.objects.filter(
        hospital=hospital,
        visit_date=today
    ).count()

    visit_stats = {
        "planned": Visit.objects.filter(hospital=hospital, status="planned").count(),
        "completed": Visit.objects.filter(hospital=hospital, status="completed").count(),
        "missed": Visit.objects.filter(hospital=hospital, status="missed").count(),
        "cancelled": Visit.objects.filter(hospital=hospital, status="cancelled").count(),
    }

    beds = BedAvailability.objects.filter(hospital=hospital).first()
    icu = ICUStatus.objects.filter(hospital=hospital).first()

    context = {
        "hospital": hospital,
        "total_doctors": total_doctors,
        "total_departments": total_departments,
        "visits_today": visits_today,
        "visit_stats": visit_stats,
        "beds": beds,
        "icu": icu,
    }

    return render(request, "hospital_admin/dashboard.html", context)
