# hospital/models/__init__.py
from .hospital import Hospital
from .department import Department
from .bed import BedAvailability
from .icu import ICUStatus
from .doctor import Doctor
from .hospital_admin import HospitalAdminProfile
from .visit import Visit


__all__ = [
    'Hospital',
    'Department',
    'BedAvailability',
    'ICUStatus',
    'Doctor',
    'HospitalAdminProfile',
    'Visit'
]
