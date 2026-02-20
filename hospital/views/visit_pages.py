from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from hospital.models import Visit
from medconnect.utils import login_required_popup

from django.utils.timezone import now

@login_required_popup
def my_visits_page(request):
    today = now().date()

    # 🔥 AUTO MARK MISSED VISITS
    Visit.objects.filter(
        user=request.user,
        visit_date__lt=today,
        status="planned"
    ).update(status="missed")

    visits = Visit.objects.filter(user=request.user).select_related(
        "hospital", "doctor"
    ).order_by("-visit_date")

    return render(request, "hospital/my_visits.html", {
        "visits": visits
    })

