# health/utils/hospital_recommender.py

from hospital.models import Hospital, Department, BedAvailability, ICUStatus


def get_hospitals_for_user(department_name: str, user_city: str = None, emergency: bool = False):
    """
    Returns best hospitals based on:
    - user city (real names)
    - department availability
    - emergency availability
    - bed and ICU availability
    """

    # --------------------------------------
    # 1) Filter hospitals by city (if given)
    # --------------------------------------
    qs = Hospital.objects.all()

    if user_city:
        qs = qs.filter(city__iexact=user_city.strip())

    # ------------------------------------------------
    # 2) Filter hospitals having the required department
    # ------------------------------------------------
    dept_ids = Department.objects.filter(
        name__iexact=department_name
    ).values_list("hospital_id", flat=True)

    qs = qs.filter(id__in=dept_ids)

    # -----------------------------
    # 3) Collect availability info
    # -----------------------------
    results = []

    for hospital in qs:
        bed = BedAvailability.objects.filter(hospital=hospital).first()
        icu = ICUStatus.objects.filter(hospital=hospital).first()

        results.append({
            "id": hospital.id,
            "name": hospital.name,
            "city": hospital.city,
            "state": hospital.state,
            "is_emergency_available": hospital.is_emergency_available,
            "dept_available": True,

            # beds
            "available_beds": bed.available_beds if bed else None,
            "total_beds": bed.total_beds if bed else None,

            # icu
            "available_icu_beds": icu.available_icu_beds if icu else None,
            "total_icu_beds": icu.total_icu_beds if icu else None,
        })

    # -------------------------
    # 4) Sorting Logic
    # -------------------------

    if emergency:
        # Emergency → hospitals with emergency + ICU availability first
        results.sort(
            key=lambda h: (
                not h["is_emergency_available"],        # True hospitals first
                (h["available_icu_beds"] or 0) == 0     # ICU > non-ICU
            )
        )
    else:
        # Normal case → hospitals with more beds first
        results.sort(
            key=lambda h: (h["available_beds"] or 0),
            reverse=True
        )

    # -------------------------
    # 5) Return top 5 hospitals
    # -------------------------
    return results[:5]
