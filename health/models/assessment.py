# health/models/assessment.py
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

CONDITION_CHOICES = (
    ('mild','Mild'),
    ('normal', 'Normal'),
    ('moderate', 'Moderate'),
    ('emergency', 'Emergency'),
)

class SymptomInput(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='symptom_inputs')
    symptoms_text = models.TextField()
    detected_keywords = models.JSONField(blank=True, null=True)  # useful for analytics
    condition_level = models.CharField(max_length=20, choices=CONDITION_CHOICES)
    suggested_department = models.CharField(max_length=120, blank=True)
    recommended_action = models.TextField(blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.user.username} - {self.condition_level} ({self.created_at.date()})"
    

