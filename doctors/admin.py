from django.contrib import admin
from .models import Doctor, Specialization

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ['doctor_id', 'first_name', 'last_name', 'specialization', 'phone', 'is_available']
    list_filter = ['specialization', 'is_available', 'gender']
    search_fields = ['first_name', 'last_name', 'doctor_id']

@admin.register(Specialization)
class SpecializationAdmin(admin.ModelAdmin):
    list_display = ['name']