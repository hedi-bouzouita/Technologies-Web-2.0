from datetime import timedelta

from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from .models import Patient


class PatientValidationTests(TestCase):
    def test_national_id_must_contain_eight_digits(self):
        patient = Patient(
            username="patient",
            national_id="1234567",
            phone="12345678",
            birth_date=timezone.localdate() - timedelta(days=1),
        )

        with self.assertRaises(ValidationError) as error:
            patient.full_clean()

        self.assertIn("national_id", error.exception.message_dict)

    def test_birth_date_must_be_before_today(self):
        patient = Patient(
            username="patient",
            national_id="12345678",
            phone="12345678",
            birth_date=timezone.localdate(),
        )

        with self.assertRaises(ValidationError) as error:
            patient.full_clean()

        self.assertIn("birth_date", error.exception.message_dict)
