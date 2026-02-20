# hospital/admin.py
from django.contrib import admin
from hospital.models.hospital_admin import HospitalAdminProfile
from .models import Hospital, Department, BedAvailability, ICUStatus, Doctor

@admin.register(Hospital)
class HospitalAdmin(admin.ModelAdmin):
    list_display = ('name', 'city', 'state', 'pincode', 'is_emergency_available', 'phone', 'email')
    search_fields = ('name', 'city', 'state', 'address', 'pincode', 'registration_number')
    list_filter = ('state', 'city', 'is_emergency_available')
    ordering = ('state', 'city', 'name')


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'hospital', 'floor')
    list_filter = ('hospital__state', 'hospital__city')
    search_fields = ('name', 'hospital__name')


@admin.register(BedAvailability)
class BedAvailabilityAdmin(admin.ModelAdmin):
    list_display = ('hospital', 'ward_name', 'available_beds', 'total_beds', 'last_updated')
    list_filter = ('hospital__state', 'hospital__city')


@admin.register(ICUStatus)
class ICUStatusAdmin(admin.ModelAdmin):
    list_display = ('hospital', 'available_icu_beds', 'total_icu_beds', 'ventilators_available')
    list_filter = ('hospital__state', 'hospital__city')


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'hospital', 'department', 'is_on_duty', 'opd_timing')
    search_fields = ('name', 'hospital__name', 'department__name')
    list_filter = ('hospital__state', 'hospital__city', 'department', 'is_on_duty')

@admin.register(HospitalAdminProfile)
class HospitalAdminProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "hospital")
