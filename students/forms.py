from django import forms
from .models import Student, Certification

class StudentProfileForm(forms.ModelForm):
    skills_comma_separated = forms.CharField(
        required=False,
        label="Skills",
        help_text="Enter skills separated by commas (e.g., Python, Django, React)",
        widget=forms.TextInput(attrs={'class': 'form-input'})
    )

    class Meta:
        model = Student
        fields = ['name', 'batch', 'bio', 'photo', 'github_link', 'linkedin_link']
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # If editing an existing student, prepopulate the skills field
        if self.instance and self.instance.pk:
            skills = self.instance.skills.all()
            self.initial['skills_comma_separated'] = ", ".join(s.name for s in skills)
            
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.Textarea):
                field.widget.attrs.update({'rows': '4'})

class CertificationForm(forms.ModelForm):
    class Meta:
        model = Certification
        fields = ['name', 'provided_by', 'link']
