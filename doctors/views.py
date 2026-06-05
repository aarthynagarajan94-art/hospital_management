from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Doctor, Specialization
from .forms import DoctorForm, SpecializationForm


@login_required
def doctor_list(request):
    query = request.GET.get('q', '')
    spec_filter = request.GET.get('specialization', '')
    doctors = Doctor.objects.select_related('specialization').all()
    if query:
        doctors = doctors.filter(
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query) |
            Q(doctor_id__icontains=query)
        )
    if spec_filter:
        doctors = doctors.filter(specialization_id=spec_filter)
    specializations = Specialization.objects.all()
    return render(request, 'doctors/doctor_list.html', {
        'doctors': doctors, 'query': query,
        'specializations': specializations, 'spec_filter': spec_filter,
    })


@login_required
def doctor_detail(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    appointments = doctor.appointment_set.order_by('-date')[:10]
    return render(request, 'doctors/doctor_detail.html', {
        'doctor': doctor, 'appointments': appointments
    })


@login_required
def doctor_create(request):
    if request.method == 'POST':
        form = DoctorForm(request.POST)
        if form.is_valid():
            doctor = form.save()
            messages.success(request, f'{doctor.get_full_name()} added successfully! ID: {doctor.doctor_id}')
            return redirect('doctor_detail', pk=doctor.pk)
    else:
        form = DoctorForm()
    return render(request, 'doctors/doctor_form.html', {'form': form, 'title': 'Add New Doctor'})


@login_required
def doctor_edit(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    if request.method == 'POST':
        form = DoctorForm(request.POST, instance=doctor)
        if form.is_valid():
            form.save()
            messages.success(request, 'Doctor profile updated successfully.')
            return redirect('doctor_detail', pk=doctor.pk)
    else:
        form = DoctorForm(instance=doctor)
    return render(request, 'doctors/doctor_form.html', {'form': form, 'title': 'Edit Doctor', 'doctor': doctor})


@login_required
def doctor_delete(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    if request.method == 'POST':
        name = doctor.get_full_name()
        doctor.delete()
        messages.success(request, f'{name} removed.')
        return redirect('doctor_list')
    return render(request, 'doctors/doctor_confirm_delete.html', {'doctor': doctor})


@login_required
def specialization_list(request):
    specs = Specialization.objects.all()
    return render(request, 'doctors/specialization_list.html', {'specializations': specs})


@login_required
def specialization_create(request):
    if request.method == 'POST':
        form = SpecializationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Specialization added.')
            return redirect('specialization_list')
    else:
        form = SpecializationForm()
    return render(request, 'doctors/specialization_form.html', {'form': form})