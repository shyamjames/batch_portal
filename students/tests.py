from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

class LogoutTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="testuser", password="testpassword")

    def test_logout_get_returns_405(self):
        # In Django 5/6, a GET request to logout returns a 405 Method Not Allowed
        response = self.client.get(reverse("logout"))
        self.assertEqual(response.status_code, 405)

    def test_logout_post_redirects_to_login(self):
        # Log in the user
        self.client.login(username="testuser", password="testpassword")
        
        # Sending a POST to logout should redirect to LOGOUT_REDIRECT_URL (configured as /login/)
        response = self.client.post(reverse("logout"))
        self.assertRedirects(response, "/login/")
        
        # Assert the user session is cleared
        self.assertFalse('_auth_user_id' in self.client.session)
