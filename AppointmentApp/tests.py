from datetime import timedelta

from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from AccountApp.models import Doctor, Patient

from .models import Appointment


class AppointmentValidationTests(TestCase):
    def setUp(self):
        self.doctor = Doctor.objects.create_user(
            username='doctor',
            password='test-password',
            license_number='123456',
            phone='12345678',
        )
        self.patient = Patient.objects.create_user(
            username='patient',
            password='test-password',
            national_id='12345678',
            phone='87654321',
            birth_date=timezone.localdate() - timedelta(days=365 * 25),
        )

    def make_appointment(self, appointment_date):
        return Appointment(
            reason='Consultation',
            appointment_date=appointment_date,
            doctor=self.doctor,
            patient=self.patient,
        )

    def test_new_appointment_must_be_in_the_future(self):
        appointment = self.make_appointment(timezone.now() - timedelta(minutes=1))

        with self.assertRaises(ValidationError):
            appointment.full_clean()

    def test_existing_appointment_can_keep_its_past_date(self):
        appointment = self.make_appointment(timezone.now() + timedelta(days=1))
        appointment.save()
        Appointment.objects.filter(pk=appointment.pk).update(
            appointment_date=timezone.now() - timedelta(days=1)
        )
        appointment.refresh_from_db()

        appointment.full_clean()

    def test_changing_an_appointment_date_to_the_past_is_invalid(self):
        appointment = self.make_appointment(timezone.now() + timedelta(days=1))
        appointment.save()
        appointment.appointment_date = timezone.now() - timedelta(minutes=1)

        with self.assertRaises(ValidationError):
            appointment.full_clean()

    def test_doctor_cannot_have_two_appointments_at_the_same_time(self):
        appointment_date = timezone.now() + timedelta(days=1)
        self.make_appointment(appointment_date).save()
        duplicate = self.make_appointment(appointment_date)

        with self.assertRaises(ValidationError):
            duplicate.full_clean()
