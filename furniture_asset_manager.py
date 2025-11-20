# furniture_asset_manager.py
"""
Furniture Asset Manager
Manages furniture images/assets for realistic placement visualization.
"""
import os
import cv2
import numpy as np
from typing import Optional, Dict
import requests
from io import BytesIO
try:
    from PIL import Image
except ImportError:
    Image = None  # PIL is optional

class FurnitureAssetManager:
    """
    Manages furniture image assets for realistic visualization.
    Can load from local files, download from URLs, or generate placeholder images.
    """
    
    def __init__(self, assets_dir: str = "furniture_assets"):
        self.assets_dir = assets_dir
        os.makedirs(assets_dir, exist_ok=True)
        
        # Furniture image mappings (can be extended with actual furniture catalog)
        self.furniture_image_map = {
            'sofa': 'sofa.png',
            'chair': 'chair.png',
            'coffee_table': 'coffee_table.png',
            'dining_table': 'dining_table.png',
            'bed': 'bed.png',
            'cabinet': 'cabinet.png',
            'shelf': 'shelf.png',
            'desk': 'desk.png',
            'ottoman': 'ottoman.png',
        }
    
    def get_furniture_image(self, furniture_type: str, style: str = "modern") -> Optional[np.ndarray]:
        """
        Gets furniture image for a given type.
        First tries to load from assets, then generates placeholder if not found.
        
        Args:
            furniture_type: Type of furniture (sofa, chair, etc.)
            style: Furniture style (modern, traditional, etc.)
            
        Returns:
            Furniture image as numpy array (BGR format for OpenCV) or None
        """
        # Try to load from assets directory
        image_filename = self.furniture_image_map.get(furniture_type, f"{furniture_type}.png")
        image_path = os.path.join(self.assets_dir, image_filename)
        
        if os.path.exists(image_path):
            img = cv2.imread(image_path, cv2.IMREAD_UNCHANGED)
            if img is not None:
                return img
        
        # Generate realistic placeholder if image not found
        print(f"[AssetManager] Generating placeholder for {furniture_type} (image not found)")
        return self._generate_furniture_placeholder(furniture_type, style)
    
    def _generate_furniture_placeholder(self, furniture_type: str, style: str) -> np.ndarray:
        """
        Generates a realistic-looking furniture placeholder image.
        Creates a 3D-looking furniture representation with texture and shadows.
        Returns None to trigger fallback to styled boxes (which look better).
        """
        # Return None to use styled boxes instead (they look much better)
        return None
        
        # Create base image with transparency
        img = np.zeros((height, width, 4), dtype=np.uint8)
        
        # Furniture-specific colors and shapes
        furniture_configs = {
            'sofa': {
                'color': (180, 120, 80),  # Brown/tan
                'shape': 'rectangular',
                'height_ratio': 0.6
            },
            'chair': {
                'color': (100, 150, 200),  # Blue-gray
                'shape': 'square',
                'height_ratio': 0.8
            },
            'coffee_table': {
                'color': (80, 60, 40),  # Dark wood
                'shape': 'rectangular',
                'height_ratio': 0.3
            },
            'dining_table': {
                'color': (100, 80, 60),  # Medium wood
                'shape': 'rectangular',
                'height_ratio': 0.4
            },
            'bed': {
                'color': (200, 200, 220),  # Light/white
                'shape': 'rectangular',
                'height_ratio': 0.5
            },
            'cabinet': {
                'color': (60, 50, 40),  # Dark wood
                'shape': 'rectangular',
                'height_ratio': 1.2
            },
            'default': {
                'color': (150, 150, 150),  # Gray
                'shape': 'rectangular',
                'height_ratio': 0.7
            }
        }
        
        config = furniture_configs.get(furniture_type, furniture_configs['default'])
        color = config['color']
        shape = config['shape']
        height_ratio = config['height_ratio']
        
        # Calculate furniture dimensions
        if shape == 'square':
            w, h = int(width * 0.7), int(height * height_ratio)
        else:
            w, h = int(width * 0.9), int(height * height_ratio)
        
        x = (width - w) // 2
        y = int(height * (1 - height_ratio))
        
        # Draw main furniture body with 3D effect
        # Top surface (lighter)
        top_color = tuple(min(255, c + 30) for c in color)
        cv2.rectangle(img, (x, y), (x + w, y + h), (*color, 255), -1)
        cv2.rectangle(img, (x, y), (x + w, y + int(h * 0.1)), (*top_color, 255), -1)
        
        # Add perspective effect (trapezoid for depth)
        if shape == 'rectangular':
            # Draw front face
            pts = np.array([
                [x, y + h],
                [x + w, y + h],
                [x + int(w * 0.95), y + int(h * 0.9)],
                [x + int(w * 0.05), y + int(h * 0.9)]
            ], np.int32)
            cv2.fillPoly(img, [pts], (*color, 255))
        
        # Add shadow
        shadow_y = y + h + 5
        shadow_height = 10
        shadow_alpha = 100
        shadow_pts = np.array([
            [x, shadow_y],
            [x + w, shadow_y],
            [x + int(w * 0.95), shadow_y + shadow_height],
            [x + int(w * 0.05), shadow_y + shadow_height]
        ], np.int32)
        shadow_img = np.zeros_like(img)
        cv2.fillPoly(shadow_img, [shadow_pts], (0, 0, 0, shadow_alpha))
        img = cv2.addWeighted(img, 1.0, shadow_img, 1.0, 0)
        
        # Add texture/noise for realism
        noise = np.random.randint(-10, 10, (h, w, 3), dtype=np.int16)
        img[y:y+h, x:x+w, :3] = np.clip(img[y:y+h, x:x+w, :3].astype(np.int16) + noise, 0, 255).astype(np.uint8)
        
        # Add highlights
        highlight_y = y + int(h * 0.1)
        cv2.line(img, (x + 10, highlight_y), (x + w - 10, highlight_y), (255, 255, 255, 150), 2)
        
        return img
    
    def download_furniture_image(self, url: str, furniture_type: str) -> bool:
        """
        Downloads furniture image from URL and saves to assets directory.
        
        Args:
            url: URL to download image from
            furniture_type: Type of furniture
            
        Returns:
            True if successful, False otherwise
        """
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                image_path = os.path.join(self.assets_dir, self.furniture_image_map.get(furniture_type, f"{furniture_type}.png"))
                with open(image_path, 'wb') as f:
                    f.write(response.content)
                print(f"[AssetManager] Downloaded {furniture_type} image to {image_path}")
                return True
        except Exception as e:
            print(f"[AssetManager] Failed to download image: {e}")
        return False
    
    def create_furniture_catalog(self, catalog_dict: Dict[str, str]):
        """
        Creates a furniture catalog mapping types to image paths/URLs.
        
        Args:
            catalog_dict: Dictionary mapping furniture types to image paths or URLs
        """
        for furniture_type, image_source in catalog_dict.items():
            if image_source.startswith('http'):
                self.download_furniture_image(image_source, furniture_type)
            elif os.path.exists(image_source):
                # Copy local file to assets directory
                import shutil
                dest_path = os.path.join(self.assets_dir, self.furniture_image_map.get(furniture_type, f"{furniture_type}.png"))
                shutil.copy2(image_source, dest_path)
                print(f"[AssetManager] Copied {furniture_type} image to assets")

