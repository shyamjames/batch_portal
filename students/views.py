from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render

from .models import Student
from .forms import StudentProfileForm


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
    if request.user.is_authenticated:
        return redirect("dashboard")
        
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")
    else:
        form = UserCreationForm()
    
    return render(request, "signup.html", {"form": form})


@login_required
def student_create(request):
    if hasattr(request.user, 'student'):
        return redirect('student_update', student_id=request.user.student.pk)
        
    if request.method == "POST":
        form = StudentProfileForm(request.POST, request.FILES)
        if form.is_valid():
            student = form.save(commit=False)
            student.user = request.user
            student.save()
            return redirect('dashboard')
    else:
        form = StudentProfileForm()
        
    return render(request, "student_form.html", {"form": form, "action": "CREATE"})


@login_required
def student_update(request, student_id):
    student = get_object_or_404(Student, pk=student_id, user=request.user)
    
    if request.method == "POST":
        form = StudentProfileForm(request.POST, request.FILES, instance=student)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = StudentProfileForm(instance=student)
        
    return render(request, "student_form.html", {"form": form, "action": "UPDATE"})

