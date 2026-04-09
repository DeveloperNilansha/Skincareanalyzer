#!/usr/bin/env python
"""
Setup script for SkinCare Analyzer
Installs dependencies and initializes the project
"""

import os
import sys
import subprocess
import platform


def run_command(command, description):
    """Run a shell command and handle errors."""
    print(f"\n{'='*60}")
    print(f"📦 {description}")
    print(f"{'='*60}")
    try:
        subprocess.run(command, shell=True, check=True)
        print(f"✅ {description} - Success!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} - Failed!")
        print(f"Error: {e}")
        return False


def setup_project():
    """Main setup function."""
    print("""
    ╔══════════════════════════════════════════════════════════╗
    ║   SkinCare Analyzer - Project Setup                      ║
    ║   A professional skin issue detection system             ║
    ╚══════════════════════════════════════════════════════════╝
    """)
    
    # Check Python version
    if sys.version_info < (3, 9):
        print("❌ Python 3.9+ is required!")
        sys.exit(1)
    
    print(f"✅ Python version: {platform.python_version()}")
    
    # Install dependencies
    if not run_command(
        f"{sys.executable} -m pip install -r requirements.txt",
        "Installing Python dependencies"
    ):
        return False
    
    # Make migrations
    if not run_command(
        f"{sys.executable} manage.py makemigrations",
        "Creating database migrations"
    ):
        return False
    
    # Apply migrations
    if not run_command(
        f"{sys.executable} manage.py migrate",
        "Applying database migrations"
    ):
        return False
    
    # Collect static files
    if not run_command(
        f"{sys.executable} manage.py collectstatic --noinput",
        "Collecting static files"
    ):
        return False
    
    # Create superuser
    print(f"\n{'='*60}")
    print("👤 Create Superuser (Admin Account)")
    print(f"{'='*60}")
    try:
        subprocess.run([sys.executable, "manage.py", "createsuperuser"])
    except KeyboardInterrupt:
        print("\n⚠️  Superuser creation skipped. You can create it later with:")
        print(f"  {sys.executable} manage.py createsuperuser")
    
    # Populate sample data
    if not run_command(
        f"{sys.executable} manage.py populate_skin_data",
        "Populating sample skin issues and recommendations"
    ):
        print("⚠️  Sample data population failed. You can run it later manually.")
    
    # Print completion message
    print(f"\n{'='*60}")
    print("✅ Setup Complete!")
    print(f"{'='*60}")
    print("""
    🎉 SkinCare Analyzer is ready to use!

    Next steps:
    1. Run the development server:
       python manage.py runserver
    
    2. Access the application:
       - Home: http://127.0.0.1:8000/
       - Admin: http://127.0.0.1:8000/admin/
    
    3. Login with your superuser credentials

    Documentation: See README.md for detailed information

    For help:
    - Check the documentation in README.md
    - Review the code comments
    - Check Django and project logs
    """)
    
    return True


if __name__ == "__main__":
    success = setup_project()
    sys.exit(0 if success else 1)
