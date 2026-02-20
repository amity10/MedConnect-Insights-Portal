# health/models/files.py
from django.db import models

class VisitFile(models.Model):
    visit = models.ForeignKey('health.VisitRecord', on_delete=models.CASCADE, related_name='files')
    file = models.FileField(upload_to='visit_files/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"File for Visit {self.visit.id}"
