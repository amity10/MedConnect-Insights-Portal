from django.db import models
from django.utils import timezone

class ICUStatus(models.Model):
    hospital = models.ForeignKey('hospital.Hospital', on_delete=models.CASCADE, related_name='icu_statuses')
    total_icu_beds = models.PositiveIntegerField(default=0)
    available_icu_beds = models.PositiveIntegerField(default=0)
    ventilators_available = models.PositiveIntegerField(default=0)
    last_updated = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-last_updated']

    def __str__(self):
        return f"ICU {self.hospital.name}: {self.available_icu_beds}/{self.total_icu_beds}"
