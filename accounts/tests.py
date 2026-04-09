"""
Tests for accounts app
"""
from django.test import TestCase, Client
from django.contrib.auth.models import User
from accounts.models import UserProfile


class UserProfileTestCase(TestCase):
    """Test cases for user profiles."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_user_profile_auto_created(self):
        """Test that UserProfile is auto-created for new users."""
        profile = UserProfile.objects.filter(user=self.user).first()
        self.assertIsNotNone(profile)
        self.assertEqual(profile.user.username, 'testuser')
    
    def test_user_profile_string(self):
        """Test UserProfile string representation."""
        profile = self.user.profile
        expected = f"{self.user.username}'s Profile"
        self.assertEqual(str(profile), expected)


class UserAuthTestCase(TestCase):
    """Test cases for authentication."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_login_page(self):
        """Test login page access."""
        response = self.client.get('/accounts/login/')
        self.assertEqual(response.status_code, 200)
    
    def test_signup_page(self):
        """Test signup page access."""
        response = self.client.get('/accounts/signup/')
        self.assertEqual(response.status_code, 200)
    
    def test_user_logout(self):
        """Test user logout."""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get('/accounts/logout/')
        self.assertEqual(response.status_code, 302)
