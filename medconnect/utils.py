from django.contrib import messages
from django.shortcuts import redirect
from functools import wraps
from hospital.models import HospitalAdminProfile

def login_required_popup(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.warning(request, "Please login first to continue.")
            return redirect("/auth/login/")

        # 🚫 If hospital admin, don't allow user pages
        if hasattr(request.user, "hospitaladminprofile"):
            return redirect("/hospital-admin/dashboard/")

        return view_func(request, *args, **kwargs)
    return _wrapped_view

def hospital_admin_required(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect("/auth/login/")

        # ❌ Normal users blocked
        if not hasattr(request.user, "hospitaladminprofile"):
            return redirect("/dashboard/")

        return view_func(request, *args, **kwargs)
    return _wrapped_view


def is_hospital_admin(user):
    return HospitalAdminProfile.objects.filter(user=user).exists()
