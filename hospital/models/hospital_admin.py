from django.db import models
from django.contrib.auth.models import User
from hospital.models import Hospital

class HospitalAdminProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.user.username} → {self.hospital.name}"
