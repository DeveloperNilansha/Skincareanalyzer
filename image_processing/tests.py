"""
Tests for image_processing app
"""
from django.test import TestCase, Client
from django.contrib.auth.models import User
from image_processing.models import UploadedImage, SkinAnalysisResult, SkinIssue


class ImageProcessingTestCase(TestCase):
    """Test cases for image processing functionality."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        
        # Create skin issue
        self.skin_issue = SkinIssue.objects.create(
            name='acne',
            description='Test acne issue'
        )
    
    def test_upload_image_requires_login(self):
        """Test that upload requires authentication."""
        response = self.client.get('/image-processing/upload/')
        self.assertEqual(response.status_code, 302)  # Redirect to login
    
    def test_user_can_view_dashboard(self):
        """Test user dashboard access."""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get('/dashboard/user/')
        self.assertEqual(response.status_code, 200)
    
    def test_admin_dashboard_requires_staff(self):
        """Test admin dashboard requires staff permission."""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get('/dashboard/admin/')
        self.assertEqual(response.status_code, 403)  # Forbidden


class UserAuthenticationTestCase(TestCase):
    """Test cases for user authentication."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.client = Client()
    
    def test_user_signup(self):
        """Test user registration."""
        response = self.client.post('/accounts/signup/', {
            'username': 'newuser',
            'email': 'new@example.com',
            'password1': 'complexpass123',
            'password2': 'complexpass123',
        })
        self.assertEqual(response.status_code, 302)  # Redirect after success
    
    def test_user_login(self):
        """Test user login."""
        User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        response = self.client.post('/accounts/login/', {
            'username': 'testuser',
            'password': 'testpass123'
        })
        self.assertEqual(response.status_code, 302)
