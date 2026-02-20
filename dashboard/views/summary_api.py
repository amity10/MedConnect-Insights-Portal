# dashboard/views/summary_api.py

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from django.db.models import Count, F
from django.utils.timezone import localdate

from health.models import SymptomInput
from hospital.models import Visit


@csrf_exempt
@login_required
def dashboard_summary_api(request):
    user = request.user

    # -------------------------------------------------
    # 🔥 AUTO-MARK MISSED VISITS (IMPORTANT FIX)
    # -------------------------------------------------
    Visit.objects.filter(
        user=user,
        status="planned",
        visit_date__lt=localdate()
    ).update(status="missed")

    # -------------------------------------------------
    # BASIC COUNTS
    # -------------------------------------------------
    total_assessments = SymptomInput.objects.filter(user=user).count()
    total_visits = Visit.objects.filter(user=user).count()

    # -------------------------------------------------
    # LAST ASSESSMENT
    # -------------------------------------------------
    last_assessment = (
        SymptomInput.objects.filter(user=user)
        .order_by("-created_at")
        .first()
    )

    last_condition = last_assessment.condition_level if last_assessment else None
    last_department = last_assessment.suggested_department if last_assessment else None

    # -------------------------------------------------
    # RECENT ASSESSMENTS
    # -------------------------------------------------
    recent_assessments = list(
        SymptomInput.objects.filter(user=user)
        .order_by("-created_at")[:5]
        .values(
            date=F("created_at"),
            condition=F("condition_level"),
            department=F("suggested_department"),
        )
    )

    # -------------------------------------------------
    # RECENT VISITS (✅ CORRECT FIELDS)
    # -------------------------------------------------
    recent_visits = list(
        Visit.objects.filter(user=user)
        .order_by("-visit_date")[:5]
        .values(
            date=F("visit_date"),
            hospital_name=F("hospital__name"),
            doctor_name=F("doctor__name"),
            visit_status=F("status"),
        )
    )

    return JsonResponse({
        "ok": True,
        "total_assessments": total_assessments,
        "total_visits": total_visits,
        "last_condition": last_condition,
        "last_department": last_department,
        "recent_assessments": recent_assessments,
        "recent_visits": recent_visits,
    })
