"""
Models for image uploads and skin analysis results.
"""
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import FileExtensionValidator


# Skin issue choices
SKIN_ISSUE_CHOICES = (
    ('acne', 'Acne'),
    ('dark_spots', 'Dark Spots/Hyperpigmentation'),
    ('wrinkles', 'Wrinkles/Fine Lines'),
    ('dryness', 'Dryness'),
    ('oiliness', 'Oiliness/Excessive Sebum'),
    ('redness', 'Redness/Inflammation'),
    ('sensitivity', 'Sensitivity'),
    ('dark_circles', 'Dark Circles'),
    ('none', 'No Issues Detected'),
)

# Severity levels
SEVERITY_CHOICES = (
    ('mild', 'Mild'),
    ('moderate', 'Moderate'),
    ('severe', 'Severe'),
)


class UploadedImage(models.Model):
    """
    Model for storing uploaded facial images.
    
    Attributes:
        user: User who uploaded the image
        image: The uploaded facial image
        uploaded_at: Timestamp of upload
        processed: Whether image has been processed
        processed_at: Timestamp of processing
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='uploaded_images')
    image = models.ImageField(
        upload_to='facial_images/',
        validators=[FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png', 'gif'])],
        help_text="Upload a clear facial image (JPG, PNG, or GIF)"
    )
    uploaded_at = models.DateTimeField(auto_now_add=True)
    processed = models.BooleanField(default=False)
    processed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        verbose_name = 'Uploaded Image'
        verbose_name_plural = 'Uploaded Images'
        ordering = ['-uploaded_at']

    def __str__(self):
        """String representation of uploaded image."""
        return f"{self.user.username} - {self.uploaded_at.strftime('%Y-%m-%d %H:%M')}"


class SkinAnalysisResult(models.Model):
    """
    Model for storing skin analysis results.
    
    Attributes:
        uploaded_image: Reference to the UploadedImage analyzed
        detected_issues: JSON field storing detected skin issues
        confidence_score: Overall confidence of prediction (0-1)
        analysis_data: Raw analysis data from ML model
        created_at: Timestamp of analysis
    """
    uploaded_image = models.OneToOneField(
        UploadedImage,
        on_delete=models.CASCADE,
        related_name='analysis_result'
    )
    detected_issues = models.ManyToManyField('SkinIssue', related_name='analyses')
    confidence_score = models.FloatField(
        default=0.0,
        help_text="Overall confidence score (0-100)"
    )
    analysis_data = models.JSONField(
        default=dict,
        blank=True,
        help_text="Raw data from ML model analysis"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Skin Analysis Result'
        verbose_name_plural = 'Skin Analysis Results'
        ordering = ['-created_at']

    def __str__(self):
        """String representation of analysis result."""
        return f"Analysis: {self.uploaded_image.user.username}"


class SkinIssue(models.Model):
    """
    Model for categorizing detected skin issues and their solutions.
    
    Attributes:
        name: Name of the skin issue
        description: Detailed description
        severity: Severity level
        confidence: Detection confidence score
        recommended_solutions: Related skincare solutions
    """
    name = models.CharField(
        max_length=50,
        choices=SKIN_ISSUE_CHOICES,
        unique=True
    )
    description = models.TextField(help_text="Description of this skin issue")
    severity = models.CharField(
        max_length=20,
        choices=SEVERITY_CHOICES,
        default='mild'
    )

    class Meta:
        verbose_name = 'Skin Issue'
        verbose_name_plural = 'Skin Issues'
        ordering = ['name']

    def __str__(self):
        """String representation of skin issue."""
        return self.get_name_display()


class SkincareRecommendation(models.Model):
    """
    Model for skincare solutions and recommendations.
    
    Attributes:
        skin_issue: Associated skin issue
        product_name: Name of recommended product
        product_type: Type of skincare product
        description: Product description
        ingredients: Key beneficial ingredients
        usage_instructions: How to use the product
        price_range: Estimated price range
    """
    skin_issue = models.ForeignKey(
        SkinIssue,
        on_delete=models.CASCADE,
        related_name='recommendations'
    )
    product_name = models.CharField(max_length=255, help_text="Name of the skincare product")
    product_type = models.CharField(
        max_length=100,
        help_text="Type of product (e.g., cleanser, serum, cream)"
    )
    description = models.TextField(help_text="Product description and benefits")
    ingredients = models.TextField(help_text="Key ingredients (comma-separated)")
    usage_instructions = models.TextField(help_text="How to use the product")
    price_range = models.CharField(
        max_length=50,
        blank=True,
        help_text="Estimated price range"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Skincare Recommendation'
        verbose_name_plural = 'Skincare Recommendations'
        ordering = ['skin_issue', 'product_name']

    def __str__(self):
        """String representation of recommendation."""
        return f"{self.product_name} for {self.skin_issue}"
