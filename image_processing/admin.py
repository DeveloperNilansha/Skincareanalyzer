"""
Admin configuration for image processing app.
"""
from django.contrib import admin
from .models import UploadedImage, SkinAnalysisResult, SkinIssue, SkincareRecommendation


@admin.register(UploadedImage)
class UploadedImageAdmin(admin.ModelAdmin):
    """Admin for uploaded images."""
    list_display = ('user', 'uploaded_at', 'processed', 'processed_at')
    list_filter = ('processed', 'uploaded_at')
    search_fields = ('user__username', 'user__email')
    readonly_fields = ('uploaded_at', 'processed_at')
    fieldsets = (
        ('Image Information', {
            'fields': ('user', 'image')
        }),
        ('Processing Status', {
            'fields': ('processed', 'uploaded_at', 'processed_at')
        }),
    )


@admin.register(SkinIssue)
class SkinIssueAdmin(admin.ModelAdmin):
    """Admin for skin issues."""
    list_display = ('get_display_name', 'severity')
    list_filter = ('severity',)
    search_fields = ('name', 'description')
    
    def get_display_name(self, obj):
        return obj.get_name_display()
    get_display_name.short_description = 'Issue'


@admin.register(SkincareRecommendation)
class SkincareRecommendationAdmin(admin.ModelAdmin):
    """Admin for skincare recommendations."""
    list_display = ('product_name', 'skin_issue', 'product_type')
    list_filter = ('skin_issue', 'product_type')
    search_fields = ('product_name', 'description')
    fieldsets = (
        ('Product Information', {
            'fields': ('skin_issue', 'product_name', 'product_type')
        }),
        ('Details', {
            'fields': ('description', 'ingredients', 'usage_instructions', 'price_range')
        }),
    )


@admin.register(SkinAnalysisResult)
class SkinAnalysisResultAdmin(admin.ModelAdmin):
    """Admin for skin analysis results."""
    list_display = ('uploaded_image', 'confidence_score', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('uploaded_image__user__username',)
    readonly_fields = ('created_at', 'analysis_data')
    filter_horizontal = ('detected_issues',)
