from django.db import models
from django.conf import settings
from django.utils import timezone


class Visit(models.Model):
    user = models.ForeignKey(
      settings.AUTH_USER_MODEL,
      on_delete=models.CASCADE,
      related_name="hospital_visits"
    )

    hospital = models.ForeignKey(
       "hospital.Hospital",
       on_delete=models.CASCADE,
       related_name="hospital_visits"
    )

    doctor = models.ForeignKey(
     "hospital.Doctor",
     on_delete=models.SET_NULL,
     null=True,
     blank=True,
     related_name="hospital_visits"
    )



    department = models.ForeignKey(
        "hospital.Department",
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    visit_date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=[
            ("planned", "Planned"),
            ("completed", "Completed"),
            ("missed", "Missed"),
            ("cancelled", "Cancelled"),
        ],
        default="planned"
    )

    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ["-created_at"]
        unique_together = ("doctor", "visit_date", "user")

    def __str__(self):
        return f"{self.user} → {self.doctor} on {self.visit_date}"
