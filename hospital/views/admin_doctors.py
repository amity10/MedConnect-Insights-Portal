from django.shortcuts import render, redirect, get_object_or_404
from hospital.models import Doctor, HospitalAdminProfile, Department
from medconnect.utils import hospital_admin_required


@hospital_admin_required
def hospital_admin_doctors(request):
    admin_profile = HospitalAdminProfile.objects.get(user=request.user)
    hospital = admin_profile.hospital

    doctors = Doctor.objects.filter(hospital=hospital)
    departments = Department.objects.filter(hospital=hospital)

    # ➕ CREATE
    if request.method == "POST" and "add_doctor" in request.POST:
        Doctor.objects.create(
            hospital=hospital,
            department_id=request.POST.get("department") or None,
            name=request.POST.get("name"),

            # ✅ FORCE EMPTY STRING (IMPORTANT)
            qualification=request.POST.get("qualification") or "",
            specialization=request.POST.get("specialization") or "",

            experience_years=request.POST.get("experience_years") or 0,
            contact_number=request.POST.get("contact_number") or "",
            opd_timing=request.POST.get("opd_timing") or "",
            is_on_duty=bool(request.POST.get("is_on_duty")),
        )

        return redirect("/hospital-panel/doctors/")

    # ✏️ UPDATE
    if request.method == "POST" and "edit_doctor" in request.POST:
        doctor = get_object_or_404(
            Doctor,
            id=request.POST.get("doctor_id"),
            hospital=hospital
        )

        doctor.department_id = request.POST.get("department") or None
        doctor.name = request.POST.get("name")
        doctor.qualification = request.POST.get("qualification") or ""
        doctor.specialization = request.POST.get("specialization") or ""
        doctor.experience_years = request.POST.get("experience_years") or 0
        doctor.contact_number = request.POST.get("contact_number") or doctor.contact_number
        doctor.opd_timing = request.POST.get("opd_timing") or doctor.opd_timing
        doctor.is_on_duty = bool(request.POST.get("is_on_duty"))
        doctor.save()

        return redirect("/hospital-panel/doctors/")

    # 🗑 DELETE
    if request.method == "POST" and "delete_doctor" in request.POST:
        doctor = get_object_or_404(
            Doctor,
            id=request.POST.get("doctor_id"),
            hospital=hospital
        )
        doctor.delete()
        return redirect("/hospital-panel/doctors/")

    return render(
        request,
        "hospital_admin/doctors.html",
        {
            "hospital": hospital,
            "doctors": doctors,
            "departments": departments,
        }
    )
