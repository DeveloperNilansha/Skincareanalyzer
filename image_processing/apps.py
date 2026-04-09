"""
Apps configuration for image_processing module.
"""
from django.apps import AppConfig


class ImageProcessingConfig(AppConfig):
    """Configuration class for image processing application."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'image_processing'
