from django.urls import path
from health.views import (
    health_check_api,
    health_check_page,
    save_visit_api,
    visit_history_api,
    upload_visit_files_api,
    full_history_api,
    download_visit_file_api,
    delete_visit_api,
    visit_pdf_api,
    full_history_pdf_api,
    visit_csv_api,
    symptoms_csv_api,
    medical_history_page
)

urlpatterns = [
    path('api/check/', health_check_api),
    path('check/', health_check_page),
    path("api/visit/save/", save_visit_api),
    path("api/visit/history/", visit_history_api),
    path("api/visit/<int:visit_id>/upload-file/", upload_visit_files_api),
    path("api/history/full/", full_history_api),
    path("api/report/visit/<int:visit_id>/pdf/", visit_pdf_api),
    path("api/report/history/pdf/", full_history_pdf_api),
    path("api/report/visits/csv/", visit_csv_api),
    path("api/report/symptoms/csv/", symptoms_csv_api),
    path("api/visit/file/<int:file_id>/download/", download_visit_file_api),
    path("api/visit/<int:visit_id>/delete/", delete_visit_api),
    path("history/", medical_history_page, name="medical_history"),
]
