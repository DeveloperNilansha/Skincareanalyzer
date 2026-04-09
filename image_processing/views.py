"""
Views for image upload and skin analysis.
"""
import logging
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from datetime import datetime
from django.utils import timezone

from .forms import ImageUploadForm
from .models import UploadedImage, SkinAnalysisResult, SkinIssue, SkincareRecommendation
from .ml_utils import face_recognizer, skin_detector, ImageProcessor

logger = logging.getLogger(__name__)


@login_required(login_url='login')
@require_http_methods(['GET', 'POST'])
def upload_image(request):
    """
    Handle image upload for skin analysis.
    
    GET: Display upload form
    POST: Process uploaded image
    """
    if request.method == 'POST':
        form = ImageUploadForm(request.POST, request.FILES)
        
        if form.is_valid():
            # Save the image
            uploaded_image = form.save(commit=False)
            uploaded_image.user = request.user
            uploaded_image.save()
            
            messages.success(request, 'Image uploaded successfully! Processing...')
            
            # Perform analysis
            return redirect('analyze_image', image_id=uploaded_image.id)
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{error}')
    else:
        form = ImageUploadForm()
    
    # Get user's recent images
    recent_images = UploadedImage.objects.filter(user=request.user).order_by('-uploaded_at')[:5]
    
    context = {
        'form': form,
        'recent_images': recent_images,
        'page_title': 'Upload Image for Analysis'
    }
    return render(request, 'image_processing/upload.html', context)


@login_required(login_url='login')
def analyze_image(request, image_id):
    """
    Analyze uploaded image for skin issues.
    
    Performs face detection and skin issue analysis.
    """
    uploaded_image = get_object_or_404(UploadedImage, id=image_id, user=request.user)
    
    if not uploaded_image.processed:
        try:
            # Detect faces
            image, faces, success = face_recognizer.detect_faces(uploaded_image.image.path)
            
            if not success or len(faces) == 0:
                messages.error(request, 'Could not detect any face in the image. Please upload a clear facial image.')
                return redirect('upload_image')
            
            # Get the largest face (assuming it's the main subject)
            largest_face = max(faces, key=lambda f: f[2] * f[3])
            x, y, w, h = largest_face
            
            # Analyze skin issues
            analysis_result = skin_detector.analyze_skin(uploaded_image.image.path, (x, y, w, h))
            
            if not analysis_result.get('success', False):
                messages.warning(request, 'Skin analysis completed with limited accuracy.')
            
            # Save analysis result
            skin_result = SkinAnalysisResult.objects.create(
                uploaded_image=uploaded_image,
                confidence_score=analysis_result.get('confidence', 0.5) * 100,
                analysis_data=analysis_result
            )
            
            # Add detected skin issues
            for issue_data in analysis_result.get('issues', []):
                issue_name = issue_data.get('issue')
                try:
                    skin_issue = SkinIssue.objects.get(name=issue_name)
                    skin_result.detected_issues.add(skin_issue)
                except SkinIssue.DoesNotExist:
                    logger.warning(f"Skin issue '{issue_name}' not found in database")
            
            # Mark as processed
            uploaded_image.processed = True
            uploaded_image.processed_at = timezone.now()
            uploaded_image.save()
            
            messages.success(request, 'Image analysis completed successfully!')
            
        except Exception as e:
            logger.error(f"Error during image analysis: {str(e)}")
            messages.error(request, f'An error occurred during analysis: {str(e)}')
            return redirect('upload_image')
    
    # Get analysis results
    try:
        skin_result = uploaded_image.analysis_result
    except SkinAnalysisResult.DoesNotExist:
        messages.error(request, 'No analysis results found for this image.')
        return redirect('upload_image')
    
    # Get recommendations for detected issues
    detected_issues = skin_result.detected_issues.all()
    recommendations = SkincareRecommendation.objects.filter(
        skin_issue__in=detected_issues
    ).distinct()
    
    context = {
        'uploaded_image': uploaded_image,
        'skin_result': skin_result,
        'detected_issues': detected_issues,
        'recommendations': recommendations,
        'page_title': 'Skin Analysis Results'
    }
    return render(request, 'image_processing/results.html', context)


@login_required(login_url='login')
def my_analyses(request):
    """
    Display all analyses for the logged-in user.
    """
    user_images = UploadedImage.objects.filter(user=request.user).order_by('-uploaded_at')
    
    # Filter by status if requested
    status_filter = request.GET.get('status')
    if status_filter == 'processed':
        user_images = user_images.filter(processed=True)
    elif status_filter == 'pending':
        user_images = user_images.filter(processed=False)
    
    context = {
        'user_images': user_images,
        'status_filter': status_filter,
        'page_title': 'My Skin Analyses'
    }
    return render(request, 'image_processing/my_analyses.html', context)


@login_required(login_url='login')
def delete_analysis(request, image_id):
    """
    Delete an analysis and its associated data.
    """
    uploaded_image = get_object_or_404(UploadedImage, id=image_id, user=request.user)
    
    if request.method == 'POST':
        image_filename = uploaded_image.image.name
        uploaded_image.delete()
        messages.success(request, 'Analysis deleted successfully.')
        logger.info(f"User {request.user.username} deleted analysis: {image_filename}")
        return redirect('my_analyses')
    
    context = {
        'uploaded_image': uploaded_image,
        'page_title': 'Delete Analysis'
    }
    return render(request, 'image_processing/delete_confirmation.html', context)


def get_recommendations_by_issue(request):
    """
    API endpoint to get recommendations for a specific skin issue.
    """
    issue_name = request.GET.get('issue')
    
    if not issue_name:
        return JsonResponse({'error': 'Issue name not provided'}, status=400)
    
    try:
        skin_issue = SkinIssue.objects.get(name=issue_name)
        recommendations = SkincareRecommendation.objects.filter(skin_issue=skin_issue)
        
        data = {
            'issue': skin_issue.get_name_display(),
            'description': skin_issue.description,
            'recommendations': [
                {
                    'product_name': rec.product_name,
                    'product_type': rec.product_type,
                    'description': rec.description,
                    'ingredients': rec.ingredients,
                    'usage_instructions': rec.usage_instructions,
                    'price_range': rec.price_range,
                }
                for rec in recommendations
            ]
        }
        return JsonResponse(data)
    
    except SkinIssue.DoesNotExist:
        return JsonResponse({'error': 'Skin issue not found'}, status=404)
