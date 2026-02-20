# hospital/models/doctor.py
from django.db import models
from django.utils import timezone

class Doctor(models.Model):
    hospital = models.ForeignKey(
        'hospital.Hospital',
        on_delete=models.CASCADE,
        related_name='doctors'
    )

    department = models.ForeignKey(
        'hospital.Department',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='doctors'
    )

    name = models.CharField(max_length=150)

    # ✅ FIX: make optional
    qualification = models.CharField(
        max_length=100,
        blank=True,
        default=""
    )

    # (optional but keep as you want)
    specialization = models.CharField(
        max_length=120,
        blank=True,
        default=""
    )

    experience_years = models.PositiveIntegerField()

    contact_number = models.CharField(max_length=30, blank=True)
    is_on_duty = models.BooleanField(default=False)
    opd_timing = models.CharField(max_length=100, blank=True)

    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['hospital', 'name']

    def __str__(self):
        return f"Dr. {self.name} - {self.hospital.name}"
