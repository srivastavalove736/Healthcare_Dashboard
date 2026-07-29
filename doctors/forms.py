from django import forms
from .models import Doctor

class DoctorForm(forms.ModelForm):

    class Meta:
        model = Doctor
        fields = '__all__'

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'specialization': forms.Select(attrs={
                'class': 'form-select'
            }),

            'experience': forms.NumberInput(attrs={
                'class': 'form-control'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control'
            }),

            'consultation_fee': forms.NumberInput(attrs={
                'class': 'form-control'
            }),
        }