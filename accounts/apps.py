"""
Apps configuration for accounts module.
"""
from django.apps import AppConfig


class AccountsConfig(AppConfig):
    """Configuration class for accounts application."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'accounts'
