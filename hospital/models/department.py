# hospital/models/department.py
from django.db import models

class Department(models.Model):
    hospital = models.ForeignKey('hospital.Hospital', on_delete=models.CASCADE, related_name='departments')
    name = models.CharField(max_length=120)
    floor = models.CharField(max_length=20, blank=True)
    services = models.TextField(blank=True)

    class Meta:
        unique_together = ('hospital', 'name')
        ordering = ['hospital', 'name']

    def __str__(self):
        return f"{self.name} - {self.hospital.name}"
