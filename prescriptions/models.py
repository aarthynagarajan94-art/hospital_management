from django.db import models
from patients.models import Patient
from doctors.models import Doctor
from appointments.models import Appointment


class Prescription(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    appointment = models.OneToOneField(Appointment, on_delete=models.SET_NULL, null=True, blank=True)
    diagnosis = models.TextField()
    notes = models.TextField(blank=True)
    issued_date = models.DateField(auto_now_add=True)
    valid_until = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Prescription #{self.id} - {self.patient} by {self.doctor}'

    class Meta:
        ordering = ['-issued_date']


class Medication(models.Model):
    FREQUENCY_CHOICES = [
        ('od', 'Once Daily'),
        ('bd', 'Twice Daily'),
        ('tds', 'Three Times Daily'),
        ('qid', 'Four Times Daily'),
        ('sos', 'As Needed'),
        ('weekly', 'Weekly'),
        ('monthly', 'Monthly'),
    ]
    ROUTE_CHOICES = [
        ('oral', 'Oral'),
        ('iv', 'Intravenous'),
        ('im', 'Intramuscular'),
        ('topical', 'Topical'),
        ('inhaled', 'Inhaled'),
        ('sublingual', 'Sublingual'),
    ]

    prescription = models.ForeignKey(Prescription, on_delete=models.CASCADE, related_name='medications')
    medicine_name = models.CharField(max_length=200)
    dosage = models.CharField(max_length=100, help_text='e.g. 500mg, 10ml')
    frequency = models.CharField(max_length=10, choices=FREQUENCY_CHOICES)
    route = models.CharField(max_length=15, choices=ROUTE_CHOICES, default='oral')
    duration = models.CharField(max_length=50, help_text='e.g. 7 days, 2 weeks')
    instructions = models.TextField(blank=True, help_text='Special instructions e.g. take after food')

    def __str__(self):
        return f'{self.medicine_name} - {self.dosage} - {self.get_frequency_display()}'