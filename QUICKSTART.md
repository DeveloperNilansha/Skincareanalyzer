# QUICK START GUIDE

## SkinCare Analyzer - Get Started in 5 Minutes

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)

### Installation Steps

#### 1. Navigate to Project Directory
```bash
cd skincare_detection
```

#### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### 3. Run Setup Script
```bash
python setup.py
```

Or manually:
```bash
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py populate_skin_data
python manage.py createsuperuser
```

#### 4. Start Development Server
```bash
python manage.py runserver
```

#### 5. Access the Application
- **Home**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/
- **Upload Image**: http://127.0.0.1:8000/image-processing/upload/

### First Steps

1. Create a superuser account when prompted
2. Upload a facial image to test the system
3. View analysis results and recommendations
4. Explore the admin panel to manage data

### Troubleshooting

**Port 8000 already in use?**
```bash
python manage.py runserver 8001
```

**Missing dependencies?**
```bash
pip install -r requirements.txt
```

**Database issues?**
```bash
rm db.sqlite3
python manage.py migrate
```

### Documentation
See `README.md` for comprehensive documentation.

### Project Structure
```
skincare_detection/
├── accounts/          # User authentication
├── image_processing/  # ML and image handling
├── dashboard/         # User dashboards
├── templates/         # HTML templates
├── static/           # CSS, JS, images
├── media/            # User uploads
└── manage.py         # Django management
```

### Key URLs
- Home: `/`
- Sign Up: `/accounts/signup/`
- Login: `/accounts/login/`
- Upload: `/image-processing/upload/`
- Profile: `/accounts/profile/`
- My Analyses: `/image-processing/my-analyses/`
- Admin: `/admin/`

### Features
✅ User authentication and profiles
✅ Facial image upload and analysis
✅ Skin issue detection using ML
✅ Personalized skincare recommendations
✅ User and admin dashboards
✅ Responsive Bootstrap UI
✅ Secure data handling

### Next Steps
1. Customize skin issues in admin panel
2. Add more skincare products
3. Train custom ML models (optional)
4. Deploy to production (Heroku, AWS, etc.)

### Support
For issues, see README.md or check the code comments.

Happy analyzing! 💆‍♀️✨
