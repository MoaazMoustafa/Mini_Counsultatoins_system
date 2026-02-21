from datetime import date

from django.contrib.auth.models import User
from django.test import TestCase
from rest_framework import status
from rest_framework.test import APITestCase

from apps.patient.models import Patient


class PatientModelTest(TestCase):
    def test_create_patient(self):
        patient = Patient.objects.create(
            full_name="John Doe",
            date_of_birth=date(1990, 5, 15),
            email="john@example.com",
        )
        self.assertEqual(str(patient), "John Doe")
        self.assertEqual(Patient.objects.count(), 1)

    def test_email_unique_constraint(self):
        Patient.objects.create(
            full_name="John Doe",
            date_of_birth=date(1990, 5, 15),
            email="john@example.com",
        )
        with self.assertRaises(Exception):
            Patient.objects.create(
                full_name="Jane Doe",
                date_of_birth=date(1992, 3, 10),
                email="john@example.com",
            )


class PatientAPITest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="testuser", password="testpass123")
        self.client.force_authenticate(user=self.user)
        self.patient_data = {
            "full_name": "Alice Smith",
            "date_of_birth": "1985-08-20",
            "email": "alice@example.com",
        }

    def test_create_patient(self):
        response = self.client.post("/api/patients/", self.patient_data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["full_name"], "Alice Smith")
        self.assertEqual(Patient.objects.count(), 1)

    def test_create_patient_missing_fields(self):
        response = self.client.post("/api/patients/", {}, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("full_name", response.data)
        self.assertIn("date_of_birth", response.data)
        self.assertIn("email", response.data)

    def test_create_patient_duplicate_email(self):
        self.client.post("/api/patients/", self.patient_data, format="json")
        response = self.client.post("/api/patients/", self.patient_data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("email", response.data)

    def test_list_patients(self):
        Patient.objects.create(
            full_name="Bob", date_of_birth=date(1990, 1, 1), email="bob@example.com"
        )
        response = self.client.get("/api/patients/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data["results"]), 1)

    def test_invalid_email(self):
        data = {**self.patient_data, "email": "not-an-email"}
        response = self.client.post("/api/patients/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("email", response.data)
