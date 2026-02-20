from django.shortcuts import render, redirect
from hospital.models import HospitalAdminProfile, Hospital
from medconnect.utils import hospital_admin_required


@hospital_admin_required
def hospital_admin_profile(request):
    admin_profile = HospitalAdminProfile.objects.get(user=request.user)
    hospital = admin_profile.hospital

    if request.method == "POST":
        hospital.name = request.POST.get("name")
        hospital.phone = request.POST.get("phone")
        hospital.email = request.POST.get("email")
        hospital.address = request.POST.get("address")
        hospital.city = request.POST.get("city")
        hospital.state = request.POST.get("state")
        hospital.pincode = request.POST.get("pincode")

        hospital.save()
        return redirect("/hospital-panel/profile/")

    return render(
        request,
        "hospital_admin/profile.html",
        {
            "hospital": hospital
        }
    )
