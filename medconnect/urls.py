"""
URL configuration for medconnect project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from hospital.custom_admin import hospital_admin_site
from django.urls import path,include
from medconnect.views import home_page
from users.views import register_page,user_dashboard_page
from .views import about_project

urlpatterns = [
    path("", home_page, name="home"),
    path("about-project/", about_project, name="about_project"),
    path("admin/", admin.site.urls),
    path("hospital-admin/", hospital_admin_site.urls),
    # ✅ Custom Hospital Admin UI (NEW)
    path("hospital-panel/", include("hospital.urls_admin")),

    path("health/", include("health.urls")),
    path("auth/", include("users.urls")),
    path("", include("hospital.urls")),

    # ✅ Dashboard
    path("dashboard/", user_dashboard_page, name="user_dashboard"),
    path("dashboard/api/", include("dashboard.urls")),

    path("auth/register/", register_page, name="register_page"),
]




