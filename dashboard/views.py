"""
Views for admin dashboard.
"""
from django.shortcuts import render
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Count, Q
from django.utils import timezone
from datetime import timedelta

from django.contrib.auth.models import User
from image_processing.models import UploadedImage, SkinAnalysisResult


def is_admin(user):
    """Check if user is admin."""
    return user.is_staff or user.is_superuser


@login_required(login_url='login')
def user_dashboard(request):
    """
    Display user dashboard with personal statistics and recent analyses.
    """
    user_images = UploadedImage.objects.filter(user=request.user)
    processed_images = user_images.filter(processed=True)
    
    # Statistics
    total_analyses = user_images.count()
    completed_analyses = processed_images.count()
    
    # Recent analyses
    recent_analyses = processed_images.order_by('-processed_at')[:5]
    
    # Get most common skin issues for this user
    common_issues = SkinAnalysisResult.objects.filter(
        uploaded_image__user=request.user
    ).values('detected_issues__name').annotate(count=Count('detected_issues')).order_by('-count')[:5]
    
    context = {
        'total_analyses': total_analyses,
        'completed_analyses': completed_analyses,
        'pending_analyses': total_analyses - completed_analyses,
        'recent_analyses': recent_analyses,
        'common_issues': common_issues,
        'page_title': 'My Dashboard'
    }
    return render(request, 'dashboard/user_dashboard.html', context)


@login_required(login_url='login')
@user_passes_test(is_admin)
def admin_dashboard(request):
    """
    Display admin dashboard with system statistics.
    """
    # User statistics
    total_users = User.objects.count()
    new_users_this_month = User.objects.filter(
        date_joined__gte=timezone.now() - timedelta(days=30)
    ).count()
    
    # Image statistics
    total_images = UploadedImage.objects.count()
    total_analyses = SkinAnalysisResult.objects.count()
    processed_images = UploadedImage.objects.filter(processed=True).count()
    
    # Recent activity
    recent_uploads = UploadedImage.objects.order_by('-uploaded_at')[:10]
    recent_analyses = SkinAnalysisResult.objects.order_by('-created_at')[:10]
    
    context = {
        'total_users': total_users,
        'new_users_this_month': new_users_this_month,
        'total_images': total_images,
        'total_analyses': total_analyses,
        'processed_images': processed_images,
        'pending_images': total_images - processed_images,
        'recent_uploads': recent_uploads,
        'recent_analyses': recent_analyses,
        'page_title': 'Admin Dashboard'
    }
    return render(request, 'dashboard/admin_dashboard.html', context)
