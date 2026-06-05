from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from patients.models import Patient
from doctors.models import Doctor
from appointments.models import Appointment
from prescriptions.models import Prescription
from datetime import date, timedelta


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'core/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard(request):
    today = date.today()
    context = {
        'total_patients': Patient.objects.count(),
        'total_doctors': Doctor.objects.count(),
        'today_appointments': Appointment.objects.filter(date=today).count(),
        'total_prescriptions': Prescription.objects.count(),
        'pending_appointments': Appointment.objects.filter(status='pending').count(),
        'recent_patients': Patient.objects.order_by('-created_at')[:5],
        'today_appts': Appointment.objects.filter(date=today).select_related('patient', 'doctor')[:8],
        'upcoming_appointments': Appointment.objects.filter(date__gte=today, status='pending').count(),
    }
    return render(request, 'core/dashboard.html', context)