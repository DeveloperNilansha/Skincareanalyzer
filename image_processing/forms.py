"""
Forms for image upload and processing.
"""
from django import forms
from .models import UploadedImage


class ImageUploadForm(forms.ModelForm):
    """
    Form for uploading facial images for skin analysis.
    
    Attributes:
        image: Image file input field with validation
    """
    class Meta:
        model = UploadedImage
        fields = ['image']
        widgets = {
            'image': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': 'image/jpeg,image/png,image/gif',
                'id': 'imageInput',
            })
        }
        help_texts = {
            'image': 'Upload a clear facial photo (JPEG, PNG, or GIF). Max 5MB.'
        }

    def clean_image(self):
        """Validate the uploaded image."""
        image = self.cleaned_data.get('image')
        
        if image:
            # Check file size (5MB limit)
            if image.size > 5242880:
                raise forms.ValidationError('Image file is too large (max 5MB).')
            
            # Check file extension
            allowed_extensions = ['jpg', 'jpeg', 'png', 'gif']
            if not image.name.split('.')[-1].lower() in allowed_extensions:
                raise forms.ValidationError('Invalid file format. Use JPEG, PNG, or GIF.')
        
        return image
