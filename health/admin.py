# health/admin.py
from django.contrib import admin
from .models import Symptom, SymptomInput, VisitRecord

@admin.register(Symptom)
class SymptomAdmin(admin.ModelAdmin):
    list_display = ('name', 'body_system', 'severity_hint')
    search_fields = ('name',)

@admin.register(SymptomInput)
class SymptomInputAdmin(admin.ModelAdmin):
    list_display = ('user', 'condition_level', 'suggested_department', 'created_at')
    search_fields = ('user__username', 'symptoms_text')


@admin.register(VisitRecord)
class VisitRecordAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "user",
        "hospital",
        "doctor",
        "condition_at_visit",
        "date",
    )

    list_filter = ("date", "hospital")
    search_fields = (
        "user__username",
        "hospital__name",
        "doctor__name",
        "condition_at_visit",
    )

    readonly_fields = ("date",)
