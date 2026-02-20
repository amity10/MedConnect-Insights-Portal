from django.shortcuts import render, redirect, get_object_or_404
from hospital.models import Department, HospitalAdminProfile
from medconnect.utils import hospital_admin_required


@hospital_admin_required
def hospital_admin_departments(request):
    admin_profile = HospitalAdminProfile.objects.get(user=request.user)
    hospital = admin_profile.hospital

    departments = Department.objects.filter(hospital=hospital)

    # ➕ ADD DEPARTMENT
    if request.method == "POST" and "add_department" in request.POST:
        name = request.POST.get("name", "").strip()
        if name:
            Department.objects.create(
                hospital=hospital,
                name=name
            )
        return redirect("/hospital-panel/departments/")

    # ✏️ EDIT DEPARTMENT
    if request.method == "POST" and "edit_department" in request.POST:
        dept = get_object_or_404(
            Department,
            id=request.POST.get("department_id"),
            hospital=hospital
        )
        dept.name = request.POST.get("name", "").strip()
        dept.save()
        return redirect("/hospital-panel/departments/")

    # 🗑 DELETE DEPARTMENT
    if request.method == "POST" and "delete_department" in request.POST:
        dept = get_object_or_404(
            Department,
            id=request.POST.get("department_id"),
            hospital=hospital
        )
        dept.delete()
        return redirect("/hospital-panel/departments/")

    return render(
        request,
        "hospital_admin/departments.html",
        {
            "hospital": hospital,
            "departments": departments
        }
    )
