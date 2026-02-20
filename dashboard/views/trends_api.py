# dashboard/views/trends_api.py

from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from health.models import SymptomInput
from hospital.models import Visit


@login_required
def api_condition_trend(request):
    data = (
        SymptomInput.objects.filter(user=request.user)
        .values("condition_level")
        .annotate(count=Count("id"))
    )
    return JsonResponse({
        "ok": True,
        "trend": {row["condition_level"]: row["count"] for row in data}
    })


@login_required
def api_symptom_frequency(request):
    freq = {}
    for entry in SymptomInput.objects.filter(user=request.user):
        if entry.detected_keywords:
            for k in entry.detected_keywords:
                freq[k] = freq.get(k, 0) + 1
    return JsonResponse({"ok": True, "frequency": freq})


@login_required
def api_department_trend(request):
    data = (
        SymptomInput.objects.filter(user=request.user)
        .values("suggested_department")
        .annotate(count=Count("id"))
    )
    return JsonResponse({
        "ok": True,
        "departments": {
            row["suggested_department"] or "Unknown": row["count"]
            for row in data
        }
    })


@login_required
def api_visit_trend(request):
    visits = (
        Visit.objects.filter(user=request.user)
        .extra(select={"month": "strftime('%Y-%m', visit_date)"})
        .values("month")
        .annotate(count=Count("id"))
        .order_by("month")
    )
    return JsonResponse({
        "ok": True,
        "visits": {row["month"]: row["count"] for row in visits}
    })
