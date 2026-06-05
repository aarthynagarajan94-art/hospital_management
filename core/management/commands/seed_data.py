from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from datetime import date, timedelta, time
import random


class Command(BaseCommand):
    help = 'Seeds the database with demo data'

    def handle(self, *args, **kwargs):
        from doctors.models import Doctor, Specialization
        from patients.models import Patient
        from appointments.models import Appointment
        from prescriptions.models import Prescription, Medication

        self.stdout.write('🌱 Seeding demo data...')

        # Superuser
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@hospital.com', 'admin123')
            self.stdout.write(self.style.SUCCESS('✅ Admin user created (admin/admin123)'))

        # Specializations
        specs_data = [
            'Cardiology', 'Neurology', 'Pediatrics', 'Orthopedics',
            'Dermatology', 'Oncology', 'Gynecology', 'Ophthalmology',
        ]
        specs = {}
        for name in specs_data:
            spec, _ = Specialization.objects.get_or_create(name=name)
            specs[name] = spec

        # Doctors
        doctors_data = [
            ('John', 'Smith', 'M', 'Cardiology', 'MBBS, MD Cardiology', 12, 150),
            ('Sarah', 'Johnson', 'F', 'Neurology', 'MBBS, DM Neurology', 8, 180),
            ('Michael', 'Davis', 'M', 'Pediatrics', 'MBBS, MD Pediatrics', 15, 100),
            ('Emily', 'Wilson', 'F', 'Orthopedics', 'MBBS, MS Orthopedics', 10, 160),
            ('Robert', 'Brown', 'M', 'Dermatology', 'MBBS, MD Dermatology', 6, 120),
        ]
        doctors = []
        for fn, ln, g, spec, qual, exp, fee in doctors_data:
            doc, _ = Doctor.objects.get_or_create(
                first_name=fn, last_name=ln,
                defaults={
                    'gender': g, 'specialization': specs[spec],
                    'qualification': qual, 'experience_years': exp,
                    'phone': f'+1{random.randint(1000000000, 9999999999)}',
                    'email': f'{fn.lower()}.{ln.lower()}@hospital.com',
                    'consultation_fee': fee, 'is_available': True,
                }
            )
            doctors.append(doc)
        self.stdout.write(self.style.SUCCESS(f'✅ {len(doctors)} doctors created'))

        # Patients
        patients_data = [
            ('Alice', 'Thompson', '1990-03-15', 'F', 'A+', '+12345678901'),
            ('Bob', 'Martinez', '1985-07-22', 'M', 'B+', '+12345678902'),
            ('Carol', 'Anderson', '1978-11-08', 'F', 'O+', '+12345678903'),
            ('David', 'Taylor', '1992-01-30', 'M', 'AB+', '+12345678904'),
            ('Emma', 'White', '2000-06-18', 'F', 'A-', '+12345678905'),
            ('Frank', 'Garcia', '1965-09-12', 'M', 'B-', '+12345678906'),
            ('Grace', 'Lee', '1995-04-25', 'F', 'O-', '+12345678907'),
            ('Henry', 'Jackson', '1982-12-03', 'M', 'AB-', '+12345678908'),
        ]
        patients = []
        for fn, ln, dob, g, bg, phone in patients_data:
            from datetime import datetime
            p, _ = Patient.objects.get_or_create(
                first_name=fn, last_name=ln,
                defaults={
                    'date_of_birth': datetime.strptime(dob, '%Y-%m-%d').date(),
                    'gender': g, 'blood_group': bg, 'phone': phone,
                    'email': f'{fn.lower()}.{ln.lower()}@email.com',
                    'address': f'{random.randint(100, 999)} Main Street, City, State',
                    'emergency_contact_name': 'Emergency Contact',
                    'emergency_contact_phone': '+19876543210',
                }
            )
            patients.append(p)
        self.stdout.write(self.style.SUCCESS(f'✅ {len(patients)} patients created'))

        # Appointments
        today = date.today()
        times = [time(9, 0), time(10, 0), time(11, 0), time(14, 0), time(15, 0), time(16, 0)]
        statuses = ['pending', 'confirmed', 'completed', 'completed', 'pending']
        types = ['consultation', 'follow_up', 'routine', 'procedure']
        count = 0
        for i in range(15):
            delta = random.randint(-10, 10)
            appt_date = today + timedelta(days=delta)
            Appointment.objects.get_or_create(
                patient=random.choice(patients),
                doctor=random.choice(doctors),
                date=appt_date,
                time=random.choice(times),
                defaults={
                    'status': random.choice(statuses),
                    'appointment_type': random.choice(types),
                    'reason': 'Routine checkup and consultation',
                }
            )
            count += 1
        self.stdout.write(self.style.SUCCESS(f'✅ {count} appointments created'))

        # Prescriptions
        meds = ['Amoxicillin', 'Ibuprofen', 'Metformin', 'Atorvastatin', 'Lisinopril', 'Omeprazole']
        freq_choices = ['od', 'bd', 'tds']
        for i in range(5):
            rx = Prescription.objects.create(
                patient=patients[i],
                doctor=doctors[i % len(doctors)],
                diagnosis='General diagnosis based on clinical evaluation.',
                notes='Follow up in 2 weeks.',
                valid_until=today + timedelta(days=30),
            )
            for j in range(random.randint(1, 3)):
                Medication.objects.create(
                    prescription=rx,
                    medicine_name=random.choice(meds),
                    dosage='500mg',
                    frequency=random.choice(freq_choices),
                    route='oral',
                    duration='7 days',
                    instructions='Take after meals',
                )
        self.stdout.write(self.style.SUCCESS('✅ 5 prescriptions created'))

        self.stdout.write('\n' + '='*50)
        self.stdout.write(self.style.SUCCESS('🏥 Demo data seeded successfully!'))
        self.stdout.write('   Login: admin / admin123')
        self.stdout.write('='*50)