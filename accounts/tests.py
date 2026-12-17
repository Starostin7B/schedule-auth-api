from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase


class LoginEndpointTests(APITestCase):
    def setUp(self):
        self.url = reverse("auth-login")
        self.password = "StrongPass123!"
        self.user = get_user_model().objects.create_user(
            username="testuser",
            password=self.password,
        )

    def test_login_success_returns_token(self):
        response = self.client.post(
            self.url,
            {"username": "testuser", "password": self.password},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("token", response.data)
        self.assertIn("access", response.data)

    def test_login_invalid_password_returns_401(self):
        response = self.client.post(
            self.url,
            {"username": "testuser", "password": "WrongPassword"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertIn("detail", response.data)

    def test_login_missing_fields_returns_400(self):
        response = self.client.post(
            self.url,
            {"username": "testuser"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
