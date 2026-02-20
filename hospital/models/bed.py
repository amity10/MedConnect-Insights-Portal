# hospital/models/bed.py
from django.db import models
from django.utils import timezone

class BedAvailability(models.Model):
    hospital = models.ForeignKey('hospital.Hospital', on_delete=models.CASCADE, related_name='bed_availabilities')
    ward_name = models.CharField(max_length=120, blank=True, default='General')
    total_beds = models.PositiveIntegerField(default=0)
    available_beds = models.PositiveIntegerField(default=0)
    last_updated = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['hospital', 'ward_name']

    def __str__(self):
        return f"{self.hospital.name} | {self.ward_name}: {self.available_beds}/{self.total_beds}"
