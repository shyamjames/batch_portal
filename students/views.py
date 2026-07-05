from django.shortcuts import get_object_or_404, render

from .models import Student


def home(request):
    return render(request, "home.html")


def student_detail(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    return render(request, "student_detail.html", {"student": student})


def dashboard(request):
    return render(request, "dashboard.html")


def signup(request):
    return render(request, "signup.html")


def login_view(request):
    return render(request, "login.html")
