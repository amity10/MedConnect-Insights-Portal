# health/models/symptom.py
from django.db import models

class Symptom(models.Model):
    name = models.CharField(max_length=150, unique=True)
    body_system = models.CharField(max_length=120, blank=True)  # e.g., Respiratory, Cardiovascular
    severity_hint = models.CharField(max_length=30, blank=True)  # e.g., mild//moderate/Severe/emergency suggested
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name
