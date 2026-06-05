from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Prescription, Medication
from .forms import PrescriptionForm, MedicationFormSet


@login_required
def prescription_list(request):
    query = request.GET.get('q', '')
    prescriptions = Prescription.objects.select_related('patient', 'doctor').all()
    if query:
        prescriptions = prescriptions.filter(
            Q(patient__first_name__icontains=query) |
            Q(patient__last_name__icontains=query) |
            Q(doctor__first_name__icontains=query) |
            Q(diagnosis__icontains=query)
        )
    return render(request, 'prescriptions/prescription_list.html', {
        'prescriptions': prescriptions, 'query': query
    })


@login_required
def prescription_detail(request, pk):
    prescription = get_object_or_404(Prescription, pk=pk)
    return render(request, 'prescriptions/prescription_detail.html', {'prescription': prescription})


@login_required
def prescription_create(request):
    if request.method == 'POST':
        form = PrescriptionForm(request.POST)
        formset = MedicationFormSet(request.POST)
        if form.is_valid() and formset.is_valid():
            prescription = form.save()
            formset.instance = prescription
            formset.save()
            messages.success(request, f'Prescription created for {prescription.patient.get_full_name()}.')
            return redirect('prescription_detail', pk=prescription.pk)
    else:
        form = PrescriptionForm()
        formset = MedicationFormSet()
    return render(request, 'prescriptions/prescription_form.html', {
        'form': form, 'formset': formset, 'title': 'Create Prescription'
    })


@login_required
def prescription_edit(request, pk):
    prescription = get_object_or_404(Prescription, pk=pk)
    if request.method == 'POST':
        form = PrescriptionForm(request.POST, instance=prescription)
        formset = MedicationFormSet(request.POST, instance=prescription)
        if form.is_valid() and formset.is_valid():
            form.save()
            formset.save()
            messages.success(request, 'Prescription updated.')
            return redirect('prescription_detail', pk=prescription.pk)
    else:
        form = PrescriptionForm(instance=prescription)
        formset = MedicationFormSet(instance=prescription)
    return render(request, 'prescriptions/prescription_form.html', {
        'form': form, 'formset': formset, 'title': 'Edit Prescription', 'prescription': prescription
    })


@login_required
def prescription_delete(request, pk):
    prescription = get_object_or_404(Prescription, pk=pk)
    if request.method == 'POST':
        prescription.delete()
        messages.success(request, 'Prescription deleted.')
        return redirect('prescription_list')
    return render(request, 'prescriptions/prescription_confirm_delete.html', {'prescription': prescription})