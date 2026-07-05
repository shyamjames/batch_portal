from django.contrib import admin

from .models import Certification, Skill, Student, StudentSkill


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    search_fields = ["name"]


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    search_fields = ["name", "batch", "user__email"]
    list_display = ["name", "batch", "created_at"]


@admin.register(StudentSkill)
class StudentSkillAdmin(admin.ModelAdmin):
    list_display = ["student", "skill", "proficiency"]
    search_fields = ["student__name", "skill__name"]


@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ["name", "student", "provided_by", "created_at"]
    search_fields = ["name", "provided_by", "student__name"]
