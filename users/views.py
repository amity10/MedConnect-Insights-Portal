# users/views.py

import json
import random

from django.shortcuts import render, redirect
from django.http import JsonResponse, HttpResponseBadRequest
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.contrib.auth import login, get_user_model
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth import authenticate, logout
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from medconnect.utils import login_required_popup

from users.models import UserProfile
from django.contrib import messages




User = get_user_model()

# ==================================================
# STEP 1: REGISTER → SEND EMAIL CODE
# ==================================================
@csrf_exempt
@require_POST
def api_register(request):
    try:
        data = json.loads(request.body.decode("utf-8"))
    except Exception:
        return HttpResponseBadRequest("Invalid JSON")

    username = data.get("username", "").strip()
    password = data.get("password")
    email = data.get("email", "").strip()
    age = data.get("age")
    gender = data.get("gender")
    address = data.get("address", "").strip()

    # ---------- VALIDATION ----------
    if not username or not password or not email:
        return JsonResponse({"error": "All fields are required"}, status=400)

    if User.objects.filter(username=username).exists():
        return JsonResponse({"error": "Username already exists"}, status=400)

    if User.objects.filter(email=email).exists():
        return JsonResponse({"error": "Email already registered"}, status=400)

    # ✅ GET CITY & STATE DIRECTLY FROM FORM (FINAL FIX)
    city = data.get("city", "").strip().title()
    state = data.get("state", "").strip().title()

    if not city or not state:
     return JsonResponse(
        {"error": "City and State are required"},
        status=400
    )


    # ---------- GENERATE ONE OTP ----------
    verification_code = str(random.randint(100, 999))

    # ---------- STORE TEMP DATA ----------
    request.session["reg_data"] = {
        "username": username,
        "password": password,
        "email": email,
        "age": age,
        "gender": gender,
        "address": address,
        "city": city,
        "state": state,
        "code": verification_code,
    }

    # ---------- SEND EMAIL ----------
    send_mail(
        subject="MedConnect Verification Code",
        message=f"Your MedConnect verification code is: {verification_code}",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[email],
        fail_silently=False,
    )

    print("DEBUG OTP:", verification_code)

    return JsonResponse({
        "ok": True,
        "redirect": "/auth/verify/"
    })

# ==================================================
# STEP 2: VERIFY PAGE (SHOW 3 OPTIONS)
# ==================================================
def verify_page(request):
    reg_data = request.session.get("reg_data")
    if not reg_data:
        return redirect("/auth/register/")

    correct_code = reg_data["code"]

    options = list(set([
        correct_code,
        str(random.randint(100, 999)),
        str(random.randint(100, 999)),
    ]))
    random.shuffle(options)

    return render(request, "auth/verify.html", {
        "options": options
    })


# ==================================================
# STEP 3: VERIFY CODE → CREATE USER
# ==================================================
@csrf_exempt
@require_POST
def api_verify_code(request):
    selected_code = request.POST.get("code")
    reg_data = request.session.get("reg_data")

    if not selected_code or not reg_data:
        return JsonResponse({"error": "Session expired"}, status=400)

    if selected_code != reg_data["code"]:
        return JsonResponse({"error": "Verification failed"}, status=400)

    # CREATE USER
    user = User.objects.create_user(
        username=reg_data["username"],
        password=reg_data["password"],
        email=reg_data["email"]
    )

    # ✅ FIX: ALWAYS SAVE / UPDATE PROFILE
    profile, created = UserProfile.objects.get_or_create(
        user=user,
        defaults={
            "full_name": reg_data["username"],
        }
    )

    # 🔥 FORCE UPDATE (IMPORTANT)
    profile.age = reg_data.get("age")
    profile.gender = reg_data.get("gender")
    profile.city = reg_data.get("city", "").strip()
    profile.state = reg_data.get("state", "").strip()
    profile.address = reg_data.get("address", "")
    profile.save()

    # DO NOT LOGIN HERE
    request.session.flush()

    return JsonResponse({
        "ok": True,
        "redirect": "/auth/login/"
    })

# ==================================================
# USER PROFILE 
# ==================================================
@login_required_popup
def user_profile_page(request):
    profile = UserProfile.objects.get(user=request.user)

    if request.method == "POST":
        profile.full_name = request.POST.get("full_name")
        profile.age = request.POST.get("age") or None
        profile.gender = request.POST.get("gender")
        profile.city = request.POST.get("city")
        profile.state = request.POST.get("state")
        profile.address = request.POST.get("address")
        profile.emergency_contact_name = request.POST.get("emergency_contact_name")
        profile.emergency_contact_phone = request.POST.get("emergency_contact_phone")

        profile.save()
        messages.success(request, "Profile updated successfully")
        return redirect("/auth/profile/")

    return render(request, "users/profile.html", {
        "profile": profile
    })


# ==================================================
# LOGIN API
# ==================================================
@csrf_exempt
@require_POST
def api_login(request):
    try:
        data = json.loads(request.body.decode("utf-8"))
    except Exception:
        return HttpResponseBadRequest("Invalid JSON")

    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return JsonResponse({"error": "Username and password required"}, status=400)

    user = authenticate(request, username=username, password=password)

    if user is None:
        return JsonResponse({"error": "Invalid credentials"}, status=400)

    login(request, user)

    # 🔥 ROLE-BASED REDIRECT (THIS IS THE FIX)
    if hasattr(user, "hospitaladminprofile"):
        return JsonResponse({
            "ok": True,
            "redirect": "/hospital-panel/dashboard/"
        })

    return JsonResponse({
        "ok": True,
        "redirect": "/dashboard/"
    })


# ==================================================
# LOGIN PAGE
# ==================================================
def login_page(request):
    return render(request, "auth/login.html")


# ==================================================
# LOGOUT
# ==================================================
def logout_view(request):
    logout(request)
    return redirect("/auth/login/")


# ==================================================
# PAGES
# ==================================================
def register_page(request):
    return render(request, "auth/register.html")


@login_required_popup
def user_dashboard_page(request):
    return render(request, "dashboard/user_dashboard.html")

