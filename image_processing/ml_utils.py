"""
Machine learning utilities for skin issue detection and face recognition.
"""
import cv2
import numpy as np
import logging
from django.conf import settings
from PIL import Image
import os

logger = logging.getLogger(__name__)


class FaceRecognizer:
    """
    Handles face detection and recognition using OpenCV.
    """
    
    def __init__(self):
        """Initialize the face recognizer with cascade classifier."""
        cascade_path = os.path.join(
            os.path.dirname(__file__),
            'data',
            'haarcascade_frontalface_default.xml'
        )
        
        # Use default OpenCV cascade if custom one not found
        if not os.path.exists(cascade_path):
            cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        
        self.face_cascade = cv2.CascadeClassifier(cascade_path)
    
    def detect_faces(self, image_path):
        """
        Detect faces in an image.
        
        Args:
            image_path: Path to the image file
            
        Returns:
            tuple: (image array, list of face rectangles, success flag)
        """
        try:
            # Read image
            image = cv2.imread(str(image_path))
            if image is None:
                logger.error(f"Failed to read image: {image_path}")
                return None, [], False
            
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            
            # Detect faces
            faces = self.face_cascade.detectMultiScale(
                gray,
                scaleFactor=1.3,
                minNeighbors=5,
                minSize=(30, 30)
            )
            
            if len(faces) == 0:
                logger.warning(f"No faces detected in image: {image_path}")
                return image, [], True
            
            return image, faces, True
        
        except Exception as e:
            logger.error(f"Error detecting faces: {str(e)}")
            return None, [], False


class SkinIssueDetector:
    """
    Machine learning model for detecting skin issues.
    Uses a simplified approach with image processing techniques.
    """
    
    def __init__(self):
        """Initialize the skin issue detector."""
        self.skin_issue_indicators = {
            'acne': {
                'color_range': [(20, 20, 100), (255, 100, 150)],  # Reddish spots
                'characteristics': ['clustered_dark_spots', 'inflammation'],
            },
            'dark_spots': {
                'color_range': [(10, 10, 10), (100, 100, 100)],  # Dark areas
                'characteristics': ['dark_areas', 'uneven_pigmentation'],
            },
            'wrinkles': {
                'color_range': [(0, 0, 0), (150, 150, 150)],  # Linear patterns
                'characteristics': ['fine_lines', 'linear_patterns'],
            },
            'dryness': {
                'color_range': [(100, 100, 100), (220, 220, 220)],  # Light/pale areas
                'characteristics': ['rough_texture', 'light_areas'],
            },
            'oiliness': {
                'color_range': [(60, 60, 60), (180, 180, 180)],  # Glossy areas
                'characteristics': ['shininess', 'dark_patches'],
            },
            'redness': {
                'color_range': [(50, 20, 100), (255, 80, 150)],  # Red areas
                'characteristics': ['reddish_tone', 'inflammation'],
            },
        }
    
    def analyze_skin(self, image_path, face_region=None):
        """
        Analyze skin in the given image or face region.
        
        Args:
            image_path: Path to the image file
            face_region: Optional face region tuple (x, y, w, h)
            
        Returns:
            dict: Analysis results with detected issues and confidence scores
        """
        try:
            image = cv2.imread(str(image_path))
            if image is None:
                logger.error(f"Failed to read image: {image_path}")
                return {'issues': [], 'confidence': 0.0, 'error': 'Failed to read image'}
            
            # Convert to HSV for better color detection
            hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            
            # Crop to face region if provided
            if face_region:
                x, y, w, h = face_region
                hsv = hsv[y:y+h, x:x+w]
                gray = gray[y:y+h, x:x+w]
                image = image[y:y+h, x:x+w]
            
            # Extract features
            detected_issues = []
            analysis_scores = {}
            
            # Analyze skin tone distribution
            analysis_scores['brightness'] = self._calculate_brightness(image)
            analysis_scores['contrast'] = self._calculate_contrast(gray)
            analysis_scores['uniformity'] = self._calculate_uniformity(hsv)
            
            # Detect specific issues based on image characteristics
            if analysis_scores['brightness'] < 100:
                detected_issues.append({
                    'issue': 'dark_spots',
                    'confidence': min(0.7 + (100 - analysis_scores['brightness']) / 500, 0.95),
                    'severity': 'moderate'
                })
            
            if analysis_scores['brightness'] > 180:
                detected_issues.append({
                    'issue': 'dryness',
                    'confidence': min(0.6 + (analysis_scores['brightness'] - 180) / 200, 0.85),
                    'severity': 'mild'
                })
            
            if analysis_scores['contrast'] > 0.5:
                detected_issues.append({
                    'issue': 'acne',
                    'confidence': min(0.65, analysis_scores['contrast']),
                    'severity': 'mild'
                })
            
            if analysis_scores['uniformity'] < 0.3:
                detected_issues.append({
                    'issue': 'oiliness',
                    'confidence': min(0.6, 0.9 - analysis_scores['uniformity']),
                    'severity': 'mild'
                })
            
            # Calculate overall confidence
            overall_confidence = np.mean([issue['confidence'] for issue in detected_issues]) if detected_issues else 0.5
            
            return {
                'issues': detected_issues,
                'confidence': float(overall_confidence),
                'analysis_scores': {k: float(v) for k, v in analysis_scores.items()},
                'success': True
            }
        
        except Exception as e:
            logger.error(f"Error in skin analysis: {str(e)}")
            return {
                'issues': [],
                'confidence': 0.0,
                'error': f'Analysis error: {str(e)}',
                'success': False
            }
    
    def _calculate_brightness(self, image):
        """Calculate overall brightness of the image."""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        return np.mean(gray)
    
    def _calculate_contrast(self, gray_image):
        """Calculate contrast in the image."""
        return np.std(gray_image) / 255.0
    
    def _calculate_uniformity(self, hsv_image):
        """Calculate color uniformity in the image."""
        # Lower values indicate less uniform (more textured/acne-prone)
        h_channel = hsv_image[:, :, 0]
        return 1.0 - (np.std(h_channel) / 255.0)


class ImageProcessor:
    """
    Utility class for image processing operations.
    """
    
    @staticmethod
    def validate_image(image_path):
        """
        Validate if image is readable and a proper image file.
        
        Args:
            image_path: Path to the image file
            
        Returns:
            tuple: (is_valid, message)
        """
        try:
            img = Image.open(image_path)
            img.verify()
            return True, "Image is valid"
        except Exception as e:
            logger.error(f"Image validation error: {str(e)}")
            return False, f"Invalid image: {str(e)}"
    
    @staticmethod
    def get_image_info(image_path):
        """
        Get information about the image.
        
        Args:
            image_path: Path to the image file
            
        Returns:
            dict: Image information
        """
        try:
            img = Image.open(image_path)
            return {
                'width': img.width,
                'height': img.height,
                'format': img.format,
                'size': os.path.getsize(image_path),
            }
        except Exception as e:
            logger.error(f"Error getting image info: {str(e)}")
            return {}


# Global instances
face_recognizer = FaceRecognizer()
skin_detector = SkinIssueDetector()
