# health/reports.py
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
import io
import csv
from django.http import HttpResponse
from .models import SymptomInput, VisitRecord


# -------------------------------------------------
# 1) SINGLE VISIT PDF REPORT
# -------------------------------------------------
def generate_single_visit_pdf(visit: VisitRecord):
    buffer = io.BytesIO()
    p = canvas.Canvas(buffer, pagesize=A4)

    p.setFont("Helvetica-Bold", 16)
    p.drawString(50, 800, "MedConnect - Visit Report")

    p.setFont("Helvetica", 12)
    p.drawString(50, 770, f"User: {visit.user.username}")
    p.drawString(50, 750, f"Hospital: {visit.hospital.name if visit.hospital else 'N/A'}")
    p.drawString(50, 730, f"Doctor: {visit.doctor.name if visit.doctor else 'N/A'}")
    p.drawString(50, 710, f"Condition: {visit.condition_at_visit}")
    p.drawString(50, 690, f"Date: {visit.date.strftime('%Y-%m-%d %H:%M')}")

    p.drawString(50, 660, "Notes:")
    p.drawString(70, 640, visit.notes or "None")

    p.showPage()
    p.save()

    buffer.seek(0)
    return buffer


# -------------------------------------------------
# 2) FULL HISTORY PDF REPORT
# -------------------------------------------------
def generate_full_history_pdf(user):
    visits = VisitRecord.objects.filter(user=user).order_by("-date")
    symptoms = SymptomInput.objects.filter(user=user).order_by("-created_at")

    buffer = io.BytesIO()
    p = canvas.Canvas(buffer, pagesize=A4)

    p.setFont("Helvetica-Bold", 18)
    p.drawString(50, 800, "MedConnect - Full Medical History")

    y = 770
    p.setFont("Helvetica-Bold", 14)
    p.drawString(50, y, "Visit Records:")
    y -= 20

    p.setFont("Helvetica", 12)

    for v in visits:
        if y < 80:
            p.showPage()
            y = 800

        p.drawString(50, y, f"{v.date.strftime('%Y-%m-%d')} | {v.hospital} | {v.condition_at_visit}")
        y -= 20

    p.showPage()
    p.setFont("Helvetica-Bold", 14)
    p.drawString(50, 800, "Symptom Assessments:")
    y = 770
    p.setFont("Helvetica", 12)

    for s in symptoms:
        if y < 60:
            p.showPage()
            y = 800
        p.drawString(50, y, f"{s.created_at.date()} | {s.condition_level} | {s.symptoms_text[:50]}")
        y -= 20

    p.save()
    buffer.seek(0)
    return buffer


# -------------------------------------------------
# 3) EXPORT VISIT HISTORY CSV
# -------------------------------------------------
def generate_visit_csv(user):
    visits = VisitRecord.objects.filter(user=user).order_by("-date")

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="visits.csv"'

    writer = csv.writer(response)
    writer.writerow(["Date", "Hospital", "Doctor", "Condition", "Notes"])

    for v in visits:
        writer.writerow([
            v.date.strftime("%Y-%m-%d %H:%M"),
            v.hospital.name if v.hospital else "N/A",
            v.doctor.name if v.doctor else "N/A",
            v.condition_at_visit,
            v.notes
        ])

    return response


# -------------------------------------------------
# 4) EXPORT SYMPTOMS CSV
# -------------------------------------------------
def generate_symptoms_csv(user):
    symptoms = SymptomInput.objects.filter(user=user).order_by("-created_at")

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="symptoms.csv"'

    writer = csv.writer(response)
    writer.writerow(["Date", "Condition", "Symptoms", "Department", "Recommended Action"])

    for s in symptoms:
        writer.writerow([
            s.created_at.strftime("%Y-%m-%d %H:%M"),
            s.condition_level,
            s.symptoms_text,
            s.suggested_department,
            s.recommended_action
        ])

    return response
