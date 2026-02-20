from django.urls import include
from django.urls import path
from hospital.views.pages import hospital_search_page
from hospital.views import (
    api_search_hospitals,
    api_update_beds,
    api_update_icu,
    api_update_emergency,
)
from hospital.views.views_pages import hospital_detail_page
from hospital.views.visit_api import api_save_visit
from hospital.views.visit_pages import my_visits_page
from hospital.views.visit_api import api_cancel_visit

urlpatterns = [
    path("hospital-admin/", include("hospital.urls_admin")),

    # ✅ Custom Hospital Admin UI
    path("hospital-panel/", include("hospital.urls_admin")),

    path("search/", api_search_hospitals),
    path("update-beds/", api_update_beds),
    path("update-icu/", api_update_icu),
    path("update-emergency/", api_update_emergency),

    # 🔴 APIs MUST COME FIRST
    path("api/save-visit/", api_save_visit, name="api_save_visit"),
    path("my-visits/", my_visits_page, name="my_visits"),
    path("api/cancel-visit/", api_cancel_visit, name="api_cancel_visit"),

    # Pages
    path("hospitals/", hospital_search_page, name="hospital_search_page"),
    path("<int:hospital_id>/", hospital_detail_page, name="hospital_detail_page"),
]
