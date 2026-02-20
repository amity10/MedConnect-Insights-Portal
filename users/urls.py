from django.urls import path
from users.views  import user_profile_page
from users.views import (
    register_page,
    verify_page,
    api_register,
    api_verify_code,
    login_page,
    api_login,
    logout_view,
)

urlpatterns = [
    # PAGES
    path("register/", register_page, name="register_page"),
    path("verify/", verify_page, name="verify_page"),
    path("login/", login_page, name="login_page"),
    path("profile/", user_profile_page, name="user_profile"),

    # APIs
    path("register/api/", api_register),
    path("verify/api/", api_verify_code),
    path("login/api/", api_login),

    path("logout/", logout_view),
]
