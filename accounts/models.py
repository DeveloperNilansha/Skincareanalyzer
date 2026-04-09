"""
Models for user authentication and profile management.
"""
from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    """
    Extended user profile for storing additional user information.
    
    Attributes:
        user: OneToOne relationship with Django User model
        bio: User biography/description
        profile_picture: User's profile image
        created_at: Profile creation timestamp
        updated_at: Profile last update timestamp
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(blank=True, null=True, help_text="User bio or description")
    profile_picture = models.ImageField(
        upload_to='profile_pictures/',
        blank=True,
        null=True,
        help_text="User profile picture"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'User Profile'
        verbose_name_plural = 'User Profiles'
        ordering = ['-created_at']

    def __str__(self):
        """String representation of the profile."""
        return f"{self.user.username}'s Profile"
