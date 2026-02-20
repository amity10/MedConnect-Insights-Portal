from django.shortcuts import render
from hospital.models import Visit, HospitalAdminProfile
from medconnect.utils import hospital_admin_required


@hospital_admin_required
def hospital_admin_visits(request):
    admin_profile = HospitalAdminProfile.objects.get(user=request.user)
    hospital = admin_profile.hospital

    visits = Visit.objects.filter(hospital=hospital).select_related(
        "user", "doctor", "department"
    )

    context = {
        "visits": visits
    }
    return render(request, "hospital_admin/visits.html", context)
