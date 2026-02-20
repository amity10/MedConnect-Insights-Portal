from django.shortcuts import render, get_object_or_404
from hospital.models import Hospital, Department, Doctor, BedAvailability, ICUStatus


def hospital_detail_page(request, hospital_id):
    hospital = get_object_or_404(Hospital, id=hospital_id)

    # 🔥 Department passed from search page
    dept_name = request.GET.get("dept")

    if dept_name:
        # ✅ Only selected department
        departments = Department.objects.filter(
            hospital=hospital,
            name__iexact=dept_name
        )

        # ✅ Doctors ONLY from that department (ROBUST)
        doctors = Doctor.objects.filter(
            department__hospital=hospital,
            department__name__iexact=dept_name
        )

        beds = BedAvailability.objects.filter(hospital=hospital).first()
        icu = ICUStatus.objects.filter(hospital=hospital).first()

    else:
        # Fallback (should not normally happen)
        departments = []
        doctors = []
        beds = None
        icu = None

    context = {
        "hospital": hospital,
        "departments": departments,
        "doctors": doctors,
        "beds": beds,
        "icu": icu,
        "selected_department": dept_name,
    }

    return render(request, "hospital/detail.html", context)
