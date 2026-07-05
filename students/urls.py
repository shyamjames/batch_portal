from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("student/<int:student_id>/", views.student_detail, name="student_detail"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("signup/", views.signup, name="signup"),
    path("login/", auth_views.LoginView.as_view(template_name="login.html", redirect_authenticated_user=True), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("profile/create/", views.student_create, name="student_create"),
    path("profile/edit/<int:student_id>/", views.student_update, name="student_update"),
    path("profile/cert/add/", views.cert_create, name="cert_create"),
    path("profile/cert/delete/<int:cert_id>/", views.cert_delete, name="cert_delete"),
]
