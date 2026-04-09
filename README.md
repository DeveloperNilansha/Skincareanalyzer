# SkinCare Analyzer - Setup Guide

## Project Overview

SkinCare Analyzer is a full-stack web application that uses machine learning to detect skin issues from facial images and provide personalized skincare recommendations.

### Technologies Used
- **Backend**: Django 4.2 (Python)
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Machine Learning**: OpenCV, scikit-learn
- **Database**: SQLite (development), PostgreSQL (production)
- **Image Processing**: PIL (Pillow)

## Installation & Setup

### 1. Prerequisites
- Python 3.9+
- pip (Python package manager)
- Virtual environment tool (venv)

### 2. Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Database Setup

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser for admin access
python manage.py createsuperuser
# Follow the prompts to create admin account
```

### 5. Create Sample Data

```bash
# Create sample skin issues and recommendations
python manage.py shell
```

Then run in Python shell:

```python
from image_processing.models import SkinIssue, SkincareRecommendation

# Create skin issues
issues_data = [
    {'name': 'acne', 'description': 'Acne breakouts, pimples, and related inflammation.', 'severity': 'mild'},
    {'name': 'dark_spots', 'description': 'Dark spots, age spots, and pigmentation issues.', 'severity': 'mild'},
    {'name': 'wrinkles', 'description': 'Fine lines, wrinkles, and age-related skin changes.', 'severity': 'mild'},
    {'name': 'dryness', 'description': 'Dry skin regions and related texture issues.', 'severity': 'mild'},
    {'name': 'oiliness', 'description': 'Excess oil production and sebum-related problems.', 'severity': 'mild'},
    {'name': 'redness', 'description': 'Redness, inflammation, and sensitivity issues.', 'severity': 'mild'},
]

for data in issues_data:
    SkinIssue.objects.get_or_create(name=data['name'], defaults={'description': data['description'], 'severity': data['severity']})

# Create recommendations for acne
acne_issue = SkinIssue.objects.get(name='acne')
recommendations = [
    {
        'skin_issue': acne_issue,
        'product_name': 'Salicylic Acid Cleanser',
        'product_type': 'Facial Cleanser',
        'description': 'Gently removes excess oil and impurities while unclogging pores.',
        'ingredients': 'Salicylic Acid 2%, Water, Glycerin',
        'usage_instructions': 'Apply to damp face in circular motions, rinse with water. Use twice daily.',
        'price_range': '$15-25'
    },
    {
        'skin_issue': acne_issue,
        'product_name': 'Benzoyl Peroxide Spot Treatment',
        'product_type': 'Spot Treatment',
        'description': 'Kills acne-causing bacteria and reduces inflammation.',
        'ingredients': 'Benzoyl Peroxide 5%, Aloe Vera',
        'usage_instructions': 'Apply directly to acne spots, once or twice daily.',
        'price_range': '$10-20'
    },
]

for rec_data in recommendations:
    SkincareRecommendation.objects.get_or_create(
        skin_issue=rec_data['skin_issue'],
        product_name=rec_data['product_name'],
        defaults={
            'product_type': rec_data['product_type'],
            'description': rec_data['description'],
            'ingredients': rec_data['ingredients'],
            'usage_instructions': rec_data['usage_instructions'],
            'price_range': rec_data['price_range'],
        }
    )

print("Sample data created successfully!")
exit()
```

### 6. Collect Static Files

```bash
python manage.py collectstatic --noinput
```

### 7. Run Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## Project Structure

```
skincare_detection/
├── accounts/                    # User authentication & profiles
│   ├── models.py               # UserProfile model
│   ├── views.py                # Auth views (login, signup, profile)
│   ├── forms.py                # User forms
│   └── urls.py                 # Auth URLs
│
├── image_processing/            # Core ML functionality
│   ├── models.py               # Image, Analysis, Recommendation models
│   ├── ml_utils.py             # ML models (face detection, skin analysis)
│   ├── views.py                # Image upload & analysis views
│   ├── forms.py                # Image upload form
│   └── urls.py                 # Processing URLs
│
├── dashboard/                   # User & Admin dashboards
│   ├── views.py                # Dashboard views
│   └── urls.py                 # Dashboard URLs
│
├── templates/                   # HTML templates
│   ├── base/
│   │   └── base.html           # Base template with navbar/footer
│   ├── home.html               # Homepage
│   ├── accounts/               # Auth templates
│   ├── image_processing/       # Upload & results templates
│   └── dashboard/              # Dashboard templates
│
├── static/                      # Static files
│   ├── css/style.css           # Custom CSS
│   ├── js/main.js              # Custom JavaScript
│   ├── images/                 # Images
│   └── bootstrap/              # Bootstrap files
│
├── media/                       # User uploaded files
│   ├── facial_images/          # User facial images
│   └── profile_pictures/       # Profile pictures
│
├── manage.py                   # Django management script
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Key Features

### 1. User Authentication
- Sign up with email verification
- Secure login
- Profile management
- Password reset

### 2. Image Analysis
- Upload facial images
- Face detection using OpenCV
- Skin issue classification
- Confidence score calculation

### 3. Skincare Recommendations
- Personalized product recommendations
- Ingredient information
- Usage instructions
- Price range estimates

### 4. Dashboards
- **User Dashboard**: Personal statistics, recent analyses
- **Admin Dashboard**: System statistics, user management

### 5. Security Features
- CSRF protection
- SQL injection prevention
- User authentication & authorization
- Secure password storage
- File upload validation

## API Endpoints

### Authentication
- `POST /accounts/signup/` - Register new user
- `POST /accounts/login/` - User login
- `GET /accounts/logout/` - User logout
- `GET /accounts/profile/` - View/edit profile

### Image Processing
- `GET /image-processing/upload/` - Upload form
- `POST /image-processing/upload/` - Process upload
- `GET /image-processing/analyze/<id>/` - View analysis results
- `GET /image-processing/my-analyses/` - View user's analyses

### Dashboard
- `GET /dashboard/user/` - User dashboard
- `GET /dashboard/admin/` - Admin dashboard (staff only)

## Admin Interface

Access Django admin at `/admin/` with superuser credentials.

Manage:
- Users and profiles
- Uploaded images
- Skin analyses
- Skincare recommendations
- System configuration

## Customization

### Adding New Skin Issues

```python
# In Django shell or admin
SkinIssue.objects.create(
    name='sensitivity',
    description='Sensitive skin prone to irritation.',
    severity='moderate'
)
```

### Adding Recommendations

```python
SkincareRecommendation.objects.create(
    skin_issue=SkinIssue.objects.get(name='sensitivity'),
    product_name='Hypoallergenic Moisturizer',
    product_type='Moisturizer',
    description='Gentle formula for sensitive skin',
    ingredients='Aloe Vera, Chamomile, Hyaluronic Acid',
    usage_instructions='Apply to clean skin daily',
    price_range='$20-35'
)
```

## Machine Learning Model

The skin analysis uses:
1. **Face Detection**: OpenCV Haar Cascade classifier
2. **Skin Analysis**: Image processing with brightness, contrast, and color analysis
3. **Confidence Scoring**: Based on detected features

Current limitations:
- Requires clear facial images
- Works best with good lighting
- May need real CNN model for production

## Performance Optimization

- Image caching
- Lazy loading
- CSS/JS minification
- Database query optimization
- Static file compression

## Deployment

### Production Checklist
1. Set `DEBUG = False` in settings.py
2. Generate new `SECRET_KEY`
3. Configure `ALLOWED_HOSTS`
4. Use PostgreSQL database
5. Set up Gunicorn/uWSGI
6. Configure Nginx reverse proxy
7. Enable HTTPS/SSL
8. Set up error logging
9. Configure email backend
10. Set up backup strategy

### Deploy to Heroku

```bash
# Create Procfile
echo "web: gunicorn skincare_detection.wsgi" > Procfile

# Install Heroku CLI and deploy
heroku login
heroku create your-app-name
git push heroku main
heroku run python manage.py migrate
heroku run python manage.py createsuperuser
```

## Troubleshooting

### Issue: "No module named 'cv2'"
```bash
pip install opencv-python
```

### Issue: "Port 8000 already in use"
```bash
python manage.py runserver 8001
```

### Issue: "Database locked" (SQLite)
- Switch to PostgreSQL for concurrent access
- Clear old database and migrate

### Issue: Images not uploading
- Check media folder permissions
- Verify FILE_UPLOAD_MAX_MEMORY_SIZE in settings
- Clear browser cache

## Future Enhancements

- [ ] Deep learning CNN model for skin classification
- [ ] Real-time video analysis
- [ ] Mobile app (React Native)
- [ ] Advanced skincare routine builder
- [ ] Integration with e-commerce platforms
- [ ] AI-powered skincare expert chatbot
- [ ] Before/after image comparison
- [ ] Skincare routine tracking

## Support & Contact

For issues or questions:
- Create an issue on GitHub
- Email: support@skincare-analyzer.com
- Documentation: [Full documentation](/)

## License

MIT License - See LICENSE file for details

## Contributors

- Lead Developer: Your Name
- UI/UX Designer: Designer Name
- ML Engineer: ML Expert Name

---

**Happy Skincare Analyzing! 💆‍♀️✨**
