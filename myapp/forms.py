from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = "__all__"
        widgets = {
            'join_date': forms.DateInput(attrs={'type': 'date'}),
            'enrolled_courses': forms.CheckboxSelectMultiple(),
        }
