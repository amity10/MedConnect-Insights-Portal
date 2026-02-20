from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from health.models import VisitRecord
from health.reports import (
    generate_single_visit_pdf,
    generate_full_history_pdf,
    generate_visit_csv,
    generate_symptoms_csv
)


@login_required
def visit_pdf_api(request, visit_id):
    visit = VisitRecord.objects.filter(id=visit_id, user=request.user).first()
    if not visit:
        return JsonResponse({"error": "Visit not found"}, status=404)

    pdf_buffer = generate_single_visit_pdf(visit)
    return HttpResponse(pdf_buffer, content_type='application/pdf')


@login_required
def full_history_pdf_api(request):
    pdf_buffer = generate_full_history_pdf(request.user)
    return HttpResponse(pdf_buffer, content_type='application/pdf')


@login_required
def visit_csv_api(request):
    return generate_visit_csv(request.user)


@login_required
def symptoms_csv_api(request):
    return generate_symptoms_csv(request.user)
