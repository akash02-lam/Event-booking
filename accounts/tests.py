from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User


class RegistrationAPITest(APITestCase):

    def test_user_can_register(self):
        data = {
            "username": "testuser",
            "email": "test@example.com",
            "password": "StrongPass123!"
        }


        response = self.client.post(
            "/api/accounts/register/",
            data,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(username="testuser").exists())

        user = User.objects.get(username="testuser")
        self.assertTrue(user.check_password("StrongPass123!"))


    def test_duplicate_username_registration_fails(self):
        User.objects.create_user(
            username="testuser",
            password="ExistingPass123!"
        )


        data = {
            "username": "testuser",
            "email": "another@example.com",
            "password": "StrongPass123!"
        }


        response = self.client.post(
            "/api/accounts/register/",
            data,
            format="json"
        )


        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        

    def test_registration_requires_all_fields(self):
        data = {
            "username": "testuser"
        }


        response = self.client.post(
            "/api/accounts/register/",
            data,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

class loginTokenAPITest(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="loginuser",
            email="login@example.com",
            password="StrongPass123!"
        )

    def test_user_can_login_and_receive_tokens(self):
        data = {
            "username": "loginuser",
            "password": "StrongPass123!"
        }


        response = self.client.post(
            "/api/token/",
            data,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.data)
        self.assertIn("refresh", response.data)


    def test_login_fails_with_wrong_password(self):
        data = {
            "username": "loginuser",
            "password": "WrongPassword123!"
        }


        response = self.client.post(
            "/api/token/",
            data,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)