from django.contrib import admin
from .models import Prescription, Medication

class MedicationInline(admin.TabularInline):
    model = Medication
    extra = 1

@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ['id', 'patient', 'doctor', 'issued_date', 'valid_until']
    list_filter = ['issued_date']
    search_fields = ['patient__first_name', 'patient__last_name', 'diagnosis']
    inlines = [MedicationInline]

@admin.register(Medication)
class MedicationAdmin(admin.ModelAdmin):
    list_display = ['medicine_name', 'dosage', 'frequency', 'prescription']