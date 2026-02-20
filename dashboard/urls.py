# dashboard/urls.py
from django.urls import path
from dashboard.views import (
    api_condition_trend,
    api_symptom_frequency,
    api_department_trend,
    api_visit_trend,
    dashboard_summary_api
)

urlpatterns = [
    path("condition-trend/", api_condition_trend),
    path("symptom-frequency/", api_symptom_frequency),
    path("department-trend/", api_department_trend),
    path("visit-trend/", api_visit_trend),
    path("summary/", dashboard_summary_api, name="dashboard_summary_api"),
]
