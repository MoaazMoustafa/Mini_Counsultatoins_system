from datetime import date
from unittest.mock import patch

from django.contrib.auth.models import User
from django.test import TestCase
from rest_framework import status
from rest_framework.test import APITestCase

from apps.consultation.models import Consultation
from apps.consultation.services import _mock_summary
from apps.patient.models import Patient


class ConsultationModelTest(TestCase):
    def setUp(self):
        self.patient = Patient.objects.create(
            full_name="Test Patient",
            date_of_birth=date(1990, 1, 1),
            email="testpatient@example.com",
        )

    def test_create_consultation(self):
        consultation = Consultation.objects.create(
            patient=self.patient,
            symptoms="Headache, fever",
            diagnosis="Flu",
        )
        self.assertEqual(Consultation.objects.count(), 1)
        self.assertIsNone(consultation.ai_summary)
        self.assertIn("Test Patient", str(consultation))

    def test_consultation_without_diagnosis(self):
        consultation = Consultation.objects.create(
            patient=self.patient,
            symptoms="Cough",
        )
        self.assertEqual(consultation.diagnosis, "")


class ConsultationAPITest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="testuser", password="testpass123")
        self.client.force_authenticate(user=self.user)
        self.patient = Patient.objects.create(
            full_name="API Patient",
            date_of_birth=date(1988, 6, 15),
            email="apipatient@example.com",
        )

    def test_create_consultation(self):
        data = {
            "patient": self.patient.pk,
            "symptoms": "Sore throat, runny nose",
            "diagnosis": "Common cold",
        }
        response = self.client.post("/api/consultations/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Consultation.objects.count(), 1)
        self.assertEqual(response.data["patient"]["id"], self.patient.pk)

    def test_create_consultation_missing_symptoms(self):
        data = {"patient": self.patient.pk}
        response = self.client.post("/api/consultations/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("symptoms", response.data)

    def test_create_consultation_invalid_patient(self):
        data = {"patient": 9999, "symptoms": "Headache"}
        response = self.client.post("/api/consultations/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_list_consultations(self):
        Consultation.objects.create(
            patient=self.patient, symptoms="Headache"
        )
        response = self.client.get("/api/consultations/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data["results"]), 1)

    def test_filter_consultations_by_patient(self):
        other_patient = Patient.objects.create(
            full_name="Other Patient",
            date_of_birth=date(1995, 3, 20),
            email="other@example.com",
        )
        Consultation.objects.create(patient=self.patient, symptoms="Headache")
        Consultation.objects.create(patient=other_patient, symptoms="Back pain")

        response = self.client.get(f"/api/consultations/?patient={self.patient.pk}")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data["results"]), 1)
        self.assertEqual(
            response.data["results"][0]["patient"]["id"], self.patient.pk
        )

    def test_generate_summary(self):
        consultation = Consultation.objects.create(
            patient=self.patient,
            symptoms="Fever, chills",
            diagnosis="Malaria",
        )
        response = self.client.post(
            f"/api/consultations/{consultation.pk}/generate-summary/"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIsNotNone(response.data["ai_summary"])
        consultation.refresh_from_db()
        self.assertIn("Fever, chills", consultation.ai_summary)

    def test_generate_summary_not_found(self):
        response = self.client.post("/api/consultations/9999/generate-summary/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)


class MockSummaryTest(TestCase):
    def test_mock_summary_with_diagnosis(self):
        result = _mock_summary("Headache", "Migraine")
        self.assertIn("Headache", result)
        self.assertIn("Migraine", result)

    def test_mock_summary_without_diagnosis(self):
        result = _mock_summary("Cough", "")
        self.assertIn("Pending further evaluation", result)
