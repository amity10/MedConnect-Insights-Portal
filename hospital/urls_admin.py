from django.urls import path
from hospital.views.admin_dashboard import hospital_admin_dashboard
from hospital.views.admin_visits import hospital_admin_visits
from hospital.views.admin_visits_api import api_update_visit_status
from hospital.views.admin_beds import beds_icu_page, api_update_beds_icu
from hospital.views.admin_doctors import hospital_admin_doctors
from hospital.views.admin_departments import hospital_admin_departments
from hospital.views.admin_profile import hospital_admin_profile

urlpatterns = [
    path("dashboard/", hospital_admin_dashboard),
    path("visits/", hospital_admin_visits),
     path("profile/", hospital_admin_profile, name="hospital_admin_profile"),
    path("beds-icu/", beds_icu_page, name="beds_icu_page"),
    path("doctors/", hospital_admin_doctors, name="hospital_admin_doctors"),
     # ✅ NEW
    path("departments/", hospital_admin_departments, name="hospital_admin_departments"),
    

    # 🔥 API
    path("api/update-visit-status/", api_update_visit_status),
    path("api/update-beds-icu/", api_update_beds_icu),

]
