"""
Apps configuration for dashboard module.
"""
from django.apps import AppConfig


class DashboardConfig(AppConfig):
    """Configuration class for dashboard application."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'dashboard'
