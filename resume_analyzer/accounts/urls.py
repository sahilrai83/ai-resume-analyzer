from django.contrib.auth import views as auth
from django.urls import path

from . import views

urlpatterns = [
    path("register/", views.register, name="register"),
    path("profile/", views.profile, name="profile"),
    path("login/", auth.LoginView.as_view(template_name="form.html",
         extra_context={"title": "Log in", "action": "Log in", "is_login": True}), name="login"),
    path("logout/", auth.LogoutView.as_view(), name="logout"),
    path("password/", auth.PasswordChangeView.as_view(template_name="form.html",
         extra_context={"title": "Change password", "action": "Change password"}), name="password_change"),
    path("password/done/", auth.PasswordChangeDoneView.as_view(
         template_name="registration/done.html"), name="password_change_done"),
]
