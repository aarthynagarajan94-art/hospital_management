from django import forms
from django.forms import inlineformset_factory
from .models import Prescription, Medication


class PrescriptionForm(forms.ModelForm):
    valid_until = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})
    )

    class Meta:
        model = Prescription
        fields = ['patient', 'doctor', 'appointment', 'diagnosis', 'notes', 'valid_until']
        widgets = {
            'patient': forms.Select(attrs={'class': 'form-select'}),
            'doctor': forms.Select(attrs={'class': 'form-select'}),
            'appointment': forms.Select(attrs={'class': 'form-select'}),
            'diagnosis': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }


class MedicationForm(forms.ModelForm):
    class Meta:
        model = Medication
        fields = ['medicine_name', 'dosage', 'frequency', 'route', 'duration', 'instructions']
        widgets = {
            'medicine_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Medicine name'}),
            'dosage': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 500mg'}),
            'frequency': forms.Select(attrs={'class': 'form-select'}),
            'route': forms.Select(attrs={'class': 'form-select'}),
            'duration': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 7 days'}),
            'instructions': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Special instructions'}),
        }


MedicationFormSet = inlineformset_factory(
    Prescription, Medication,
    form=MedicationForm,
    extra=3,
    can_delete=True,
    min_num=1,
    validate_min=True,
)