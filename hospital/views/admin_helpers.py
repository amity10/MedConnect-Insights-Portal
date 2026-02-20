# hospital/views/admin_helpers.py

from hospital.models.hospital_admin import HospitalAdminProfile

def get_admin_hospital(user):
    """Returns the hospital assigned to this admin."""
    if user.is_superuser:
        return None  # superuser can choose any hospital

    try:
        return HospitalAdminProfile.objects.get(user=user).hospital
    except HospitalAdminProfile.DoesNotExist:
        return None
