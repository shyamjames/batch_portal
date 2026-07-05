from django import forms
from .models import Student

class StudentProfileForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'batch', 'bio', 'photo', 'github_link', 'linkedin_link']
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # We can add custom attributes here if needed, but styling is handled via CSS globally
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.Textarea):
                field.widget.attrs.update({'rows': '4'})
