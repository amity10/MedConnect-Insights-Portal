# health/models/visit.py
from django.db import models
from django.contrib.auth.models import User

class VisitRecord(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='visits')
    hospital = models.ForeignKey('hospital.Hospital', on_delete=models.SET_NULL, null=True, blank=True, related_name='visits')
    doctor = models.ForeignKey('hospital.Doctor', on_delete=models.SET_NULL, null=True, blank=True, related_name='visits')
    condition_at_visit = models.CharField(max_length=120, blank=True)
    notes = models.TextField(blank=True)
    date = models.DateTimeField(auto_now_add=True)
    prescription_file = models.FileField(upload_to="medical/prescriptions/", null=True, blank=True)
    report_file = models.FileField(upload_to="medical/reports/", null=True, blank=True)
    extra_notes = models.TextField(blank=True)

    def __str__(self):
        return f"Visit: {self.user.username} -> {self.hospital.name if self.hospital else 'N/A'} on {self.date.date()}"
