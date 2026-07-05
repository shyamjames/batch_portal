from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("student/<int:student_id>/", views.student_detail, name="student_detail"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("signup/", views.signup, name="signup"),
    path("login/", views.login_view, name="login"),
]
