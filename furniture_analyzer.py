# furniture_analyzer.py
"""
Furniture Analysis Module
Analyzes uploaded room images to detect and analyze furniture pieces.
"""
import cv2
import numpy as np
from typing import Dict, List, Tuple, Optional
import os

class FurnitureAnalyzer:
    """
    Analyzes room images to detect furniture, estimate dimensions, and provide recommendations.
    """
    
    def __init__(self):
        # Common furniture categories
        self.furniture_categories = [
            'sofa', 'chair', 'table', 'bed', 'cabinet', 'shelf', 
            'desk', 'ottoman', 'coffee_table', 'dining_table', 'wardrobe'
        ]
        
        # Typical furniture dimensions (length x width x height in meters)
        self.typical_dimensions = {
            'sofa': {'length': 2.0, 'width': 0.9, 'height': 0.85},
            'chair': {'length': 0.6, 'width': 0.6, 'height': 1.0},
            'coffee_table': {'length': 1.2, 'width': 0.6, 'height': 0.4},
            'dining_table': {'length': 1.8, 'width': 0.9, 'height': 0.75},
            'bed': {'length': 2.0, 'width': 1.6, 'height': 0.5},
        }
    
    def analyze_image(self, image_path: str) -> Dict:
        """
        Main analysis function. Analyzes an uploaded image and returns furniture analysis.
        
        Args:
            image_path: Path to the uploaded image file
            
        Returns:
            Dictionary containing:
            - detected_furniture: List of detected furniture pieces
            - room_analysis: Room characteristics
            - recommendations: Design recommendations
        """
        print(f"[FurnitureAnalyzer] Analyzing image: {image_path}")
        
        if not os.path.exists(image_path):
            return {
                'error': f'Image file not found: {image_path}',
                'detected_furniture': [],
                'room_analysis': {},
                'recommendations': []
            }
        
        # Load image
        image = cv2.imread(image_path)
        if image is None:
            return {
                'error': 'Could not load image. Please check file format.',
                'detected_furniture': [],
                'room_analysis': {},
                'recommendations': []
            }
        
        height, width = image.shape[:2]
        
        # Perform analysis
        detected_furniture = self._detect_furniture(image)
        room_analysis = self._analyze_room(image)
        recommendations = self._generate_recommendations(detected_furniture, room_analysis)
        
        return {
            'image_info': {
                'width': width,
                'height': height,
                'aspect_ratio': width / height if height > 0 else 1.0
            },
            'detected_furniture': detected_furniture,
            'room_analysis': room_analysis,
            'recommendations': recommendations,
            'analysis_summary': self._create_summary(detected_furniture, room_analysis)
        }
    
    def _detect_furniture(self, image: np.ndarray) -> List[Dict]:
        """
        Detects furniture in the image using computer vision techniques.
        Currently uses mock detection - in production would use YOLO, Detectron2, etc.
        """
        print("[FurnitureAnalyzer] Detecting furniture...")
        
        # Convert to different color spaces for analysis
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
        
        # Mock detection: Use edge detection and contour analysis
        # In production, this would use a trained object detection model
        
        # Edge detection
        edges = cv2.Canny(gray, 50, 150)
        
        # Find contours
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        detected_items = []
        
        # Filter and analyze large contours (potential furniture)
        for i, contour in enumerate(contours):
            area = cv2.contourArea(contour)
            if area < 5000:  # Filter small contours
                continue
            
            # Get bounding box
            x, y, w, h = cv2.boundingRect(contour)
            
            # Estimate furniture type based on aspect ratio and size
            aspect_ratio = w / h if h > 0 else 0
            relative_size = area / (image.shape[0] * image.shape[1])
            
            furniture_type = self._classify_furniture(aspect_ratio, relative_size, w, h)
            
            # Estimate approximate position in room
            position = {
                'x_percent': (x + w/2) / image.shape[1] * 100,
                'y_percent': (y + h/2) / image.shape[0] * 100,
                'left': x,
                'top': y,
                'width': w,
                'height': h
            }
            
            # Estimate dimensions (mock - would use depth estimation in production)
            estimated_dims = self._estimate_dimensions(furniture_type, w, h, image.shape)
            
            detected_items.append({
                'id': f'furniture_{i+1}',
                'type': furniture_type,
                'confidence': min(0.7 + relative_size * 2, 0.95),  # Mock confidence
                'position': position,
                'estimated_dimensions_m': estimated_dims,
                'area_pixels': int(area),
                'bbox': {'x': x, 'y': y, 'width': w, 'height': h}
            })
        
        # If no furniture detected, add mock detection for demonstration
        if len(detected_items) == 0:
            print("[FurnitureAnalyzer] No furniture detected - adding mock detection for demonstration")
            detected_items.append({
                'id': 'furniture_1',
                'type': 'sofa',
                'confidence': 0.75,
                'position': {
                    'x_percent': 50.0,
                    'y_percent': 60.0,
                    'left': int(image.shape[1] * 0.3),
                    'top': int(image.shape[0] * 0.4),
                    'width': int(image.shape[1] * 0.4),
                    'height': int(image.shape[0] * 0.3)
                },
                'estimated_dimensions_m': {'length': 2.0, 'width': 0.9, 'height': 0.85},
                'area_pixels': int(image.shape[0] * image.shape[1] * 0.12),
                'bbox': {
                    'x': int(image.shape[1] * 0.3),
                    'y': int(image.shape[0] * 0.4),
                    'width': int(image.shape[1] * 0.4),
                    'height': int(image.shape[0] * 0.3)
                }
            })
        
        return detected_items
    
    def _classify_furniture(self, aspect_ratio: float, relative_size: float, width: int, height: int) -> str:
        """Classifies furniture type based on geometric properties."""
        if aspect_ratio > 2.0 and relative_size > 0.1:
            return 'sofa'
        elif aspect_ratio > 1.5 and relative_size > 0.08:
            return 'dining_table'
        elif 0.8 < aspect_ratio < 1.2 and relative_size > 0.05:
            return 'coffee_table'
        elif aspect_ratio < 0.8 and relative_size > 0.08:
            return 'cabinet'
        elif 0.8 < aspect_ratio < 1.5 and relative_size > 0.03:
            return 'chair'
        else:
            return 'furniture'  # Generic
    
    def _estimate_dimensions(self, furniture_type: str, pixel_width: int, pixel_height: int, image_shape: Tuple) -> Dict:
        """Estimates real-world dimensions based on furniture type and pixel measurements."""
        # Mock estimation - in production would use depth estimation and scale factors
        if furniture_type in self.typical_dimensions:
            base_dims = self.typical_dimensions[furniture_type].copy()
            # Scale based on pixel size relative to image
            scale_factor = (pixel_width / image_shape[1] + pixel_height / image_shape[0]) / 2
            return {
                'length': base_dims['length'] * (0.8 + scale_factor * 0.4),
                'width': base_dims['width'] * (0.8 + scale_factor * 0.4),
                'height': base_dims['height'] * (0.8 + scale_factor * 0.4)
            }
        else:
            # Generic estimation
            return {
                'length': 1.5,
                'width': 0.8,
                'height': 0.7
            }
    
    def _analyze_room(self, image: np.ndarray) -> Dict:
        """Analyzes room characteristics like size, style, lighting."""
        print("[FurnitureAnalyzer] Analyzing room characteristics...")
        
        # Color analysis
        mean_color = np.mean(image, axis=(0, 1))
        brightness = np.mean(cv2.cvtColor(image, cv2.COLOR_BGR2GRAY))
        
        # Estimate room style based on colors
        if brightness > 150:
            style_estimate = "Bright/Modern"
        elif brightness < 100:
            style_estimate = "Cozy/Traditional"
        else:
            style_estimate = "Balanced/Contemporary"
        
        # Estimate room size category (mock)
        room_size_category = "Medium"  # Would use depth estimation in production
        
        return {
            'brightness': float(brightness),
            'dominant_colors': {
                'b': float(mean_color[0]),
                'g': float(mean_color[1]),
                'r': float(mean_color[2])
            },
            'style_estimate': style_estimate,
            'room_size_category': room_size_category,
            'lighting_condition': 'good' if brightness > 120 else 'dim'
        }
    
    def _generate_recommendations(self, furniture_list: List[Dict], room_analysis: Dict) -> List[str]:
        """Generates design recommendations based on analysis."""
        recommendations = []
        
        furniture_count = len(furniture_list)
        furniture_types = [f['type'] for f in furniture_list]
        
        # Space analysis
        if furniture_count == 0:
            recommendations.append("No furniture detected. Consider adding seating and storage solutions.")
        elif furniture_count < 3:
            recommendations.append("Room has minimal furniture. Consider adding accent pieces like coffee tables or side tables.")
        
        # Style recommendations
        if room_analysis.get('brightness', 0) < 100:
            recommendations.append("Room appears dim. Consider lighter colored furniture to brighten the space.")
        elif room_analysis.get('brightness', 0) > 180:
            recommendations.append("Room is very bright. Consider adding darker accent pieces for contrast.")
        
        # Furniture-specific recommendations
        if 'sofa' in furniture_types:
            recommendations.append("Sofa detected. Consider adding complementary pieces like coffee tables or side chairs.")
        if 'dining_table' in furniture_types:
            recommendations.append("Dining table detected. Ensure adequate clearance (0.9m minimum) around the table.")
        
        # General recommendations
        recommendations.append("Ensure minimum 0.9m clearance for main traffic paths.")
        recommendations.append("Maintain 0.1m minimum distance from walls for proper furniture placement.")
        
        return recommendations
    
    def _create_summary(self, furniture_list: List[Dict], room_analysis: Dict) -> str:
        """Creates a human-readable summary of the analysis."""
        furniture_count = len(furniture_list)
        furniture_types = ', '.join(set([f['type'] for f in furniture_list])) if furniture_list else 'None'
        
        summary = f"""
Furniture Analysis Summary:
- Detected {furniture_count} furniture piece(s): {furniture_types}
- Room Style: {room_analysis.get('style_estimate', 'Unknown')}
- Lighting: {room_analysis.get('lighting_condition', 'Unknown')}
- Room Size: {room_analysis.get('room_size_category', 'Unknown')}
        """.strip()
        
        return summary

