from datetime import timedelta

from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from AccountApp.models import Doctor, Patient
from .models import Appointment


class AppointmentDateValidationTests(TestCase):
    def test_new_appointment_must_be_in_the_future(self):
        appointment = Appointment(
            appointment_date=timezone.now() - timedelta(days=1)
        )

        with self.assertRaises(ValidationError) as error:
            appointment.clean()

        self.assertIn("appointment_date", error.exception.message_dict)

    def test_unchanged_past_appointment_date_remains_valid(self):
        doctor = Doctor.objects.create(
            username="doctor",
            license_number="DOC123",
            phone="12345678",
        )
        patient = Patient.objects.create(
            username="patient",
            national_id="12345678",
            phone="12345678",
            birth_date=timezone.localdate() - timedelta(days=1),
        )
        appointment = Appointment.objects.create(
            reason="Consultation",
            appointment_date=timezone.now() + timedelta(days=1),
            doctor=doctor,
            patient=patient,
        )
        past_date = timezone.now() - timedelta(days=1)
        Appointment.objects.filter(pk=appointment.pk).update(
            appointment_date=past_date
        )
        appointment.refresh_from_db()

        appointment.clean()
