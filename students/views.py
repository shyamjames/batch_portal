from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render

from django.db.models import Q
from .models import Student, Skill, StudentSkill, Certification
from .forms import StudentProfileForm, CertificationForm


def home(request):
    q = request.GET.get('q', '')
    skills_param = request.GET.getlist('skills')
    
    students = Student.objects.all()
    if q:
        students = students.filter(
            Q(name__icontains=q) | 
            Q(bio__icontains=q) |
            Q(batch__icontains=q)
        ).distinct()
        
    if skills_param:
        for skill in skills_param:
            students = students.filter(skills__name=skill)
            
    all_skills = Skill.objects.all().values_list('name', flat=True)
    
    context = {
        'students': students,
        'q': q,
        'active_skills': skills_param,
        'all_skills': all_skills
    }
    
    if request.headers.get('HX-Request'):
        return render(request, "_card_grid.html", context)
    return render(request, "home.html", context)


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
            
            _process_skills(student, form.cleaned_data.get('skills_comma_separated', ''))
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
            student = form.save()
            _process_skills(student, form.cleaned_data.get('skills_comma_separated', ''))
            return redirect('dashboard')
    else:
        form = StudentProfileForm(instance=student)
        
    return render(request, "student_form.html", {"form": form, "action": "UPDATE"})


def _process_skills(student, skills_string):
    # Clear existing skills
    StudentSkill.objects.filter(student=student).delete()
    
    if not skills_string.strip():
        return
        
    skill_names = [s.strip() for s in skills_string.split(',') if s.strip()]
    for name in skill_names:
        skill, created = Skill.objects.get_or_create(name__iexact=name, defaults={'name': name})
        StudentSkill.objects.create(student=student, skill=skill)

@login_required
def cert_create(request):
    if not hasattr(request.user, 'student'):
        return redirect('dashboard')
        
    if request.method == "POST":
        form = CertificationForm(request.POST)
        if form.is_valid():
            cert = form.save(commit=False)
            cert.student = request.user.student
            cert.save()
            return redirect('dashboard')
    else:
        form = CertificationForm()
        
    return render(request, "cert_form.html", {"form": form})

@login_required
def cert_delete(request, cert_id):
    if not hasattr(request.user, 'student'):
        return redirect('dashboard')
        
    cert = get_object_or_404(Certification, pk=cert_id, student=request.user.student)
    if request.method == "POST":
        cert.delete()
        return redirect('dashboard')
    
    return render(request, "cert_delete_confirm.html", {"cert": cert})

