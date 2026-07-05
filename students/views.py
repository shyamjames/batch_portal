from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render

from .models import Student


def home(request):
    return render(request, "home.html")


def student_detail(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    return render(request, "student_detail.html", {"student": student})


@login_required
def dashboard(request):
    student = Student.objects.filter(user=request.user).first()
    return render(request, "dashboard.html", {"student": student})


def signup(request):
    return render(request, "signup.html")


def login_view(request):
    return render(request, "login.html")
