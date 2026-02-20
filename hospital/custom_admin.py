# hospital/custom_admin.py

from django.contrib.admin import AdminSite
from django.contrib import admin
from hospital.models import Hospital, Department, Doctor, BedAvailability, ICUStatus
from hospital.models.hospital_admin import HospitalAdminProfile
from hospital.models import Visit

class HospitalAdminSite(AdminSite):
    site_header = "Hospital Management Panel"
    site_title = "Hospital Admin"
    index_title = "Welcome Hospital Manager"

hospital_admin_site = HospitalAdminSite(name="hospital_admin")


# ==========================
# FILTERED ADMIN CLASSES
# ==========================

class HospitalFilteredAdmin(admin.ModelAdmin):
    def get_queryset(self, request):
        qs = super().get_queryset(request)

        if request.user.is_superuser:
            return qs  # master admin sees everything

        try:
            profile = HospitalAdminProfile.objects.get(user=request.user)
            return qs.filter(id=profile.hospital_id)
        except HospitalAdminProfile.DoesNotExist:
            return qs.none()


class DoctorFilteredAdmin(admin.ModelAdmin):
    def get_queryset(self, request):
        qs = super().get_queryset(request)

        if request.user.is_superuser:
            return qs

        try:
            profile = HospitalAdminProfile.objects.get(user=request.user)
            return qs.filter(hospital=profile.hospital)
        except HospitalAdminProfile.DoesNotExist:
            return qs.none()


class DepartmentFilteredAdmin(admin.ModelAdmin):
    def get_queryset(self, request):
        qs = super().get_queryset(request)

        if request.user.is_superuser:
            return qs

        try:
            profile = HospitalAdminProfile.objects.get(user=request.user)
            return qs.filter(hospital=profile.hospital)
        except HospitalAdminProfile.DoesNotExist:
            return qs.none()

class BedFilteredAdmin(admin.ModelAdmin):
    def get_queryset(self, request):
        qs = super().get_queryset(request)

        if request.user.is_superuser:
            return qs
        
        try:
            profile = HospitalAdminProfile.objects.get(user=request.user)
            return qs.filter(hospital=profile.hospital)
        except HospitalAdminProfile.DoesNotExist:
            return qs.none()

class ICUFilteredAdmin(admin.ModelAdmin):
    def get_queryset(self, request):
        qs = super().get_queryset(request)

        if request.user.is_superuser:
            return qs
        
        try:
            profile = HospitalAdminProfile.objects.get(user=request.user)
            return qs.filter(hospital=profile.hospital)
        except HospitalAdminProfile.DoesNotExist:
            return qs.none()

class VisitFilteredAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "hospital",
        "doctor",
        "department",
        "visit_date",
        "status",
        "created_at",
    )

    list_filter = (
        "status",
        "visit_date",
        "department",
    )

    search_fields = (
        "user__username",
        "doctor__name",
    )

    ordering = ("-visit_date",)

    # 🔒 Protect critical fields
    readonly_fields = (
        "user",
        "hospital",
        "doctor",
        "department",
        "visit_date",
        "created_at",
    )

    # ✅ Only status is editable
    fields = (
        "user",
        "hospital",
        "doctor",
        "department",
        "visit_date",
        "status",
        "created_at",
    )

    def get_queryset(self, request):
        qs = super().get_queryset(request)

        if request.user.is_superuser:
            return qs

        try:
            profile = HospitalAdminProfile.objects.get(user=request.user)
            return qs.filter(hospital=profile.hospital)
        except HospitalAdminProfile.DoesNotExist:
            return qs.none()


# ==========================
# REGISTER MODELS
# ==========================

hospital_admin_site.register(Hospital, HospitalFilteredAdmin)
hospital_admin_site.register(Department, DepartmentFilteredAdmin)
hospital_admin_site.register(Doctor, DoctorFilteredAdmin)
hospital_admin_site.register(BedAvailability, BedFilteredAdmin)
hospital_admin_site.register(ICUStatus, ICUFilteredAdmin)
hospital_admin_site.register(Visit, VisitFilteredAdmin)


