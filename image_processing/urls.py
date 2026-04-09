"""
URL routing for image processing application.
"""
from django.urls import path
from . import views

urlpatterns = [
    path('upload/', views.upload_image, name='upload_image'),
    path('analyze/<int:image_id>/', views.analyze_image, name='analyze_image'),
    path('my-analyses/', views.my_analyses, name='my_analyses'),
    path('delete/<int:image_id>/', views.delete_analysis, name='delete_analysis'),
    path('api/recommendations/', views.get_recommendations_by_issue, name='get_recommendations'),
]
