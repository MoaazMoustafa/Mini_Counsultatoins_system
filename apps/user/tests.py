from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.test import APITestCase


class UserRegistrationTest(APITestCase):
    def test_register_user(self):
        data = {
            "username": "newuser",
            "email": "newuser@example.com",
            "password": "securepass123",
        }
        response = self.client.post("/api/users/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.count(), 1)
        self.assertNotIn("password", response.data)

    def test_register_user_short_password(self):
        data = {
            "username": "newuser",
            "email": "newuser@example.com",
            "password": "short",
        }
        response = self.client.post("/api/users/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("password", response.data)

    def test_register_user_missing_username(self):
        data = {"email": "nouser@example.com", "password": "securepass123"}
        response = self.client.post("/api/users/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_register_duplicate_username(self):
        data = {
            "username": "dupuser",
            "email": "dup@example.com",
            "password": "securepass123",
        }
        self.client.post("/api/users/", data, format="json")
        data["email"] = "dup2@example.com"
        response = self.client.post("/api/users/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


class UserLoginTest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="loginuser", password="securepass123"
        )

    def test_login_success(self):
        data = {"username": "loginuser", "password": "securepass123"}
        response = self.client.post("/api/auth/login/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("token", response.data)

    def test_login_invalid_credentials(self):
        data = {"username": "loginuser", "password": "wrongpassword"}
        response = self.client.post("/api/auth/login/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
