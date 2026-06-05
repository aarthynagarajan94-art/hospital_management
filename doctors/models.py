from django.db import models
from django.contrib.auth.models import User


class Specialization(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Doctor(models.Model):
    GENDER_CHOICES = [('M', 'Male'), ('F', 'Female'), ('O', 'Other')]

    user = models.OneToOneField(User, on_delete=models.SET_NULL, null=True, blank=True)
    doctor_id = models.CharField(max_length=10, unique=True, blank=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    specialization = models.ForeignKey(Specialization, on_delete=models.SET_NULL, null=True)
    qualification = models.CharField(max_length=200)
    experience_years = models.PositiveIntegerField(default=0)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    consultation_fee = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    available_days = models.CharField(max_length=200, default='Mon,Tue,Wed,Thu,Fri')
    start_time = models.TimeField(default='09:00')
    end_time = models.TimeField(default='17:00')
    is_available = models.BooleanField(default=True)
    bio = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.doctor_id:
            last = Doctor.objects.order_by('id').last()
            next_id = (last.id + 1) if last else 1
            self.doctor_id = f'D{next_id:04d}'
        super().save(*args, **kwargs)

    def __str__(self):
        return f'Dr. {self.first_name} {self.last_name} ({self.doctor_id})'

    def get_full_name(self):
        return f'Dr. {self.first_name} {self.last_name}'

    class Meta:
        ordering = ['first_name']