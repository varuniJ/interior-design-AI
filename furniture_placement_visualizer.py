# furniture_placement_visualizer.py
"""
Furniture Placement Visualizer
Generates images showing where furniture should be placed in the room (Decor8-style).
Now includes actual furniture objects/images instead of just colored boxes.
"""
import cv2
import numpy as np
from typing import Dict, List, Tuple, Optional
import os
from design_rules import PlacementValidator, MOCK_ROOM_BOUNDS
from geometric_engine import generate_control_maps
from furniture_asset_manager import FurnitureAssetManager

class FurniturePlacementVisualizer:
    """
    Generates visualization images showing furniture placement recommendations.
    Similar to Decor8's furniture placement visualization.
    Now includes actual furniture objects/images for realistic visualization.
    """
    
    def __init__(self, use_real_objects: bool = True, use_styled_boxes: bool = True):
        """
        Args:
            use_real_objects: If True, uses actual furniture images. If False, uses styled boxes.
            use_styled_boxes: If True and no real objects, uses nicely styled semi-transparent boxes instead of simple rectangles.
        """
        self.use_real_objects = use_real_objects
        self.use_styled_boxes = use_styled_boxes
        self.asset_manager = FurnitureAssetManager() if use_real_objects else None
        # Furniture colors for visualization (BGR format for OpenCV)
        self.furniture_colors = {
            'sofa': (0, 100, 255),           # Orange
            'chair': (255, 0, 0),             # Blue
            'coffee_table': (0, 255, 0),      # Green
            'dining_table': (128, 0, 128),    # Purple
            'bed': (255, 192, 203),           # Pink
            'cabinet': (0, 255, 255),          # Yellow
            'shelf': (255, 165, 0),           # Orange
            'desk': (128, 128, 128),          # Gray
            'ottoman': (255, 20, 147),        # Deep Pink
            'default': (200, 200, 200)        # Light Gray
        }
        
        # Furniture labels
        self.furniture_labels = {
            'sofa': 'Sofa',
            'chair': 'Chair',
            'coffee_table': 'Coffee Table',
            'dining_table': 'Dining Table',
            'bed': 'Bed',
            'cabinet': 'Cabinet',
            'shelf': 'Shelf',
            'desk': 'Desk',
            'ottoman': 'Ottoman'
        }
    
    def generate_placement_visualization(self, 
                                        original_image_path: str,
                                        furniture_placements: List[Dict],
                                        output_path: str = "furniture_placement_visualization.jpg",
                                        show_existing: bool = True,
                                        existing_furniture: Optional[List[Dict]] = None) -> str:
        """
        Generates a visualization image showing furniture placements.
        
        Args:
            original_image_path: Path to the original room image
            furniture_placements: List of furniture placement dictionaries with:
                - type: furniture type
                - position: {'x_percent', 'y_percent'} or pixel coordinates
                - dimensions_m: {'length', 'width', 'height'}
                - label: optional label text
            output_path: Where to save the visualization
            show_existing: Whether to show existing furniture
            existing_furniture: List of existing furniture to show
            
        Returns:
            Path to the generated visualization image
        """
        print(f"[PlacementVisualizer] Generating placement visualization...")
        
        # Load original image
        image = cv2.imread(original_image_path)
        if image is None:
            raise ValueError(f"Could not load image: {original_image_path}")
        
        # Create a copy for visualization
        vis_image = image.copy()
        overlay = image.copy()
        
        height, width = image.shape[:2]
        
        # Draw existing furniture (semi-transparent, grayed out)
        if show_existing and existing_furniture:
            for furniture in existing_furniture:
                bbox = furniture.get('bbox', {})
                if bbox:
                    x, y, w, h = bbox.get('x', 0), bbox.get('y', 0), bbox.get('width', 0), bbox.get('height', 0)
                    if w > 0 and h > 0:
                        # Draw existing furniture in gray
                        cv2.rectangle(overlay, (x, y), (x + w, y + h), (100, 100, 100), -1)
                        cv2.rectangle(vis_image, (x, y), (x + w, y + h), (100, 100, 100), 2)
                        cv2.putText(vis_image, f"Existing {furniture.get('type', 'furniture')}", 
                                  (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (100, 100, 100), 1)
        
        # Draw recommended furniture placements
        for i, furniture in enumerate(furniture_placements):
            furniture_type = furniture.get('type', 'default')
            color = self.furniture_colors.get(furniture_type, self.furniture_colors['default'])
            
            # Get position and dimensions
            position = furniture.get('position', {})
            dims = furniture.get('estimated_dimensions_m', furniture.get('dimensions_m', {}))
            
            # Convert percentage to pixels if needed
            if 'x_percent' in position:
                center_x = int(position['x_percent'] / 100 * width)
                center_y = int(position['y_percent'] / 100 * height)
            else:
                center_x = position.get('x', width // 2)
                center_y = position.get('y', height // 2)
            
            # Estimate bounding box size from dimensions
            length_m = dims.get('length', 2.0)
            width_m = dims.get('width', 0.9)
            
            # Scale to pixels (rough estimate: assume room is ~5m wide)
            # For typical room images, estimate scale based on image dimensions
            room_width_m = 5.0  # Assume room is 5 meters wide
            scale_factor = width / (room_width_m * 100)  # pixels per cm
            
            box_width = int(length_m * 100 * scale_factor)
            box_height = int(width_m * 100 * scale_factor)
            
            # Ensure minimum size
            box_width = max(box_width, int(width * 0.1))
            box_height = max(box_height, int(height * 0.1))
            
            # If bbox is provided, use it
            if 'bbox' in furniture and furniture['bbox']:
                bbox = furniture['bbox']
                x = bbox.get('x', center_x - box_width // 2)
                y = bbox.get('y', center_y - box_height // 2)
                w = bbox.get('width', box_width)
                h = bbox.get('height', box_height)
            else:
                x = center_x - box_width // 2
                y = center_y - box_height // 2
                w = box_width
                h = box_height
            
            # Ensure coordinates are within image bounds
            x = max(0, min(x, width - 1))
            y = max(0, min(y, height - 1))
            w = min(w, width - x)
            h = min(h, height - y)
            
            # Use actual furniture image if available, otherwise use styled visualization
            if self.use_real_objects and self.asset_manager:
                furniture_img = self.asset_manager.get_furniture_image(furniture_type)
                if (furniture_img is not None and 
                    hasattr(furniture_img, 'shape') and 
                    len(furniture_img.shape) >= 2 and 
                    furniture_img.shape[0] > 50):  # Check if valid image
                    # Overlay actual furniture image
                    vis_image = self._overlay_furniture_image(
                        vis_image, furniture_img, x, y, w, h, furniture_type
                    )
                else:
                    # Fallback to styled box (looks much better than placeholders)
                    self._draw_styled_furniture_box(vis_image, overlay, x, y, w, h, color, furniture_type, i)
            elif self.use_styled_boxes:
                # Use nicely styled semi-transparent boxes (default - looks best)
                self._draw_styled_furniture_box(vis_image, overlay, x, y, w, h, color, furniture_type, i)
            else:
                # Draw simple colored box (legacy)
                self._draw_furniture_box(vis_image, overlay, x, y, w, h, color, furniture_type, i)
            
            # Draw label
            label = furniture.get('label', self.furniture_labels.get(furniture_type, furniture_type.title()))
            label_text = f"{label} ({i+1})"
            
            # Background for text
            (text_width, text_height), baseline = cv2.getTextSize(label_text, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
            cv2.rectangle(vis_image, (x, y - text_height - 10), 
                         (x + text_width + 10, y), color, -1)
            cv2.putText(vis_image, label_text, (x + 5, y - 5), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
            
            # Draw dimensions
            dims_text = f"{length_m:.1f}m x {width_m:.1f}m"
            cv2.putText(vis_image, dims_text, (x, y + h + 20), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)
        
        # Blend overlay with original image (semi-transparent)
        # Use less transparency for better visibility
        alpha = 0.25 if self.use_styled_boxes else 0.3
        vis_image = cv2.addWeighted(overlay, alpha, vis_image, 1 - alpha, 0)
        
        # Draw legend
        vis_image = self._draw_legend(vis_image, furniture_placements)
        
        # Save visualization
        cv2.imwrite(output_path, vis_image)
        print(f"[PlacementVisualizer] Visualization saved to: {output_path}")
        
        return output_path
    
    def _draw_legend(self, image: np.ndarray, furniture_placements: List[Dict]) -> np.ndarray:
        """Draws a legend showing furniture types and colors."""
        height, width = image.shape[:2]
        
        # Legend box
        legend_x = width - 200
        legend_y = 20
        legend_width = 180
        legend_height = len(furniture_placements) * 30 + 40
        
        # Semi-transparent background
        overlay = image.copy()
        cv2.rectangle(overlay, (legend_x, legend_y), 
                     (legend_x + legend_width, legend_y + legend_height), 
                     (0, 0, 0), -1)
        image = cv2.addWeighted(overlay, 0.6, image, 0.4, 0)
        
        # Draw legend title
        cv2.putText(image, "Furniture", (legend_x + 10, legend_y + 25), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # Draw legend items
        y_offset = legend_y + 50
        for i, furniture in enumerate(furniture_placements):
            furniture_type = furniture.get('type', 'default')
            color = self.furniture_colors.get(furniture_type, self.furniture_colors['default'])
            label = furniture.get('label', self.furniture_labels.get(furniture_type, furniture_type.title()))
            
            # Color box
            cv2.rectangle(image, (legend_x + 10, y_offset - 10), 
                         (legend_x + 30, y_offset + 5), color, -1)
            
            # Label
            cv2.putText(image, f"{i+1}. {label}", (legend_x + 35, y_offset), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            
            y_offset += 30
        
        return image
    
    def _draw_furniture_box(self, vis_image: np.ndarray, overlay: np.ndarray,
                           x: int, y: int, w: int, h: int, color: Tuple,
                           furniture_type: str, index: int):
        """Draws a simple colored box representation of furniture."""
        # Draw furniture rectangle with transparency
        cv2.rectangle(overlay, (x, y), (x + w, y + h), color, -1)
        
        # Draw border
        cv2.rectangle(vis_image, (x, y), (x + w, y + h), color, 3)
    
    def _draw_styled_furniture_box(self, vis_image: np.ndarray, overlay: np.ndarray,
                                  x: int, y: int, w: int, h: int, color: Tuple,
                                  furniture_type: str, index: int):
        """
        Draws a nicely styled semi-transparent furniture box with 3D effect.
        Much better looking than simple rectangles.
        """
        # Create a styled furniture representation
        # Draw main body with rounded corners effect
        corner_radius = min(10, w // 10, h // 10)
        
        # Main body (semi-transparent)
        overlay_rect = overlay[y:y+h, x:x+w].copy()
        cv2.rectangle(overlay_rect, (0, 0), (w-1, h-1), color, -1)
        
        # Add 3D effect - lighter top, darker bottom
        top_color = tuple(min(255, c + 40) for c in color)
        bottom_color = tuple(max(0, c - 40) for c in color)
        
        # Gradient effect
        for i in range(h):
            alpha = i / h
            blend_color = tuple(int(top_color[j] * (1 - alpha) + bottom_color[j] * alpha) for j in range(3))
            cv2.line(overlay_rect, (0, i), (w-1, i), blend_color, 1)
        
        # Add highlight on top edge
        cv2.line(overlay_rect, (corner_radius, 0), (w - corner_radius, 0), top_color, 2)
        
        # Add shadow on bottom
        shadow_color = (0, 0, 0)
        cv2.rectangle(overlay_rect, (corner_radius, h - 3), (w - corner_radius, h), shadow_color, -1)
        
        overlay[y:y+h, x:x+w] = overlay_rect
        
        # Draw border with gradient
        border_thickness = 3
        # Top and left (lighter)
        cv2.line(vis_image, (x + corner_radius, y), (x + w - corner_radius, y), top_color, border_thickness)
        cv2.line(vis_image, (x, y + corner_radius), (x, y + h - corner_radius), top_color, border_thickness)
        # Bottom and right (darker)
        cv2.line(vis_image, (x + corner_radius, y + h), (x + w - corner_radius, y + h), bottom_color, border_thickness)
        cv2.line(vis_image, (x + w, y + corner_radius), (x + w, y + h - corner_radius), bottom_color, border_thickness)
        
        # Add corner highlights
        corner_size = corner_radius
        cv2.line(vis_image, (x, y), (x + corner_size, y), top_color, border_thickness)
        cv2.line(vis_image, (x, y), (x, y + corner_size), top_color, border_thickness)
        
        # Add furniture icon/symbol in center (optional)
        center_x, center_y = x + w // 2, y + h // 2
        icon_size = min(w, h) // 4
        
        # Draw a simple furniture icon based on type
        if furniture_type == 'sofa':
            # Draw sofa shape
            cv2.ellipse(vis_image, (center_x, center_y), (icon_size, icon_size // 2), 0, 0, 180, color, 2)
        elif furniture_type == 'chair':
            # Draw chair back
            cv2.rectangle(vis_image, (center_x - icon_size//3, center_y - icon_size//2), 
                         (center_x + icon_size//3, center_y), color, 2)
            cv2.rectangle(vis_image, (center_x - icon_size//3, center_y), 
                         (center_x + icon_size//3, center_y + icon_size//2), color, 2)
        elif furniture_type in ['coffee_table', 'dining_table']:
            # Draw table top
            cv2.ellipse(vis_image, (center_x, center_y), (icon_size, icon_size // 3), 0, 0, 360, color, 2)
    
    def _overlay_furniture_image(self, base_image: np.ndarray, furniture_img: np.ndarray,
                                x: int, y: int, w: int, h: int, furniture_type: str) -> np.ndarray:
        """
        Overlays actual furniture image onto the base image with proper scaling and blending.
        
        Args:
            base_image: Base room image
            furniture_img: Furniture image (can have alpha channel)
            x, y, w, h: Position and size for furniture
            furniture_type: Type of furniture
            
        Returns:
            Image with furniture overlaid
        """
        # Resize furniture image to fit the bounding box
        furniture_h, furniture_w = furniture_img.shape[:2]
        
        # Maintain aspect ratio
        aspect_ratio = furniture_w / furniture_h
        target_aspect = w / h
        
        if aspect_ratio > target_aspect:
            # Furniture is wider, fit to width
            new_w = w
            new_h = int(w / aspect_ratio)
        else:
            # Furniture is taller, fit to height
            new_h = h
            new_w = int(h * aspect_ratio)
        
        # Resize furniture image
        resized_furniture = cv2.resize(furniture_img, (new_w, new_h), interpolation=cv2.INTER_LANCZOS4)
        
        # Calculate position (center the furniture in the bounding box)
        offset_x = (w - new_w) // 2
        offset_y = (h - new_h) // 2
        pos_x = x + offset_x
        pos_y = y + offset_y
        
        # Ensure we don't go out of bounds
        pos_x = max(0, min(pos_x, base_image.shape[1] - new_w))
        pos_y = max(0, min(pos_y, base_image.shape[0] - new_h))
        new_w = min(new_w, base_image.shape[1] - pos_x)
        new_h = min(new_h, base_image.shape[0] - pos_y)
        
        if new_w <= 0 or new_h <= 0:
            return base_image
        
        # Handle alpha channel if present
        if resized_furniture.shape[2] == 4:
            # Extract alpha channel
            alpha = resized_furniture[:, :, 3:4] / 255.0
            
            # Extract RGB
            furniture_rgb = resized_furniture[:, :, :3]
            
            # Get ROI from base image
            roi = base_image[pos_y:pos_y+new_h, pos_x:pos_x+new_w].copy()
            
            # Blend with base image using alpha
            for c in range(3):
                roi[:, :, c] = (furniture_rgb[:, :, c] * alpha[:, :, 0] + 
                               roi[:, :, c] * (1 - alpha[:, :, 0])).astype(np.uint8)
            
            base_image[pos_y:pos_y+new_h, pos_x:pos_x+new_w] = roi
        else:
            # No alpha channel - add one and blend
            # Create alpha mask (assume white/light background is transparent)
            gray = cv2.cvtColor(resized_furniture, cv2.COLOR_BGR2GRAY)
            _, alpha_mask = cv2.threshold(gray, 240, 255, cv2.THRESH_BINARY_INV)
            alpha_mask = alpha_mask.astype(np.float32) / 255.0
            
            roi = base_image[pos_y:pos_y+new_h, pos_x:pos_x+new_w].copy()
            for c in range(3):
                roi[:, :, c] = (resized_furniture[:, :, c] * alpha_mask + 
                               roi[:, :, c] * (1 - alpha_mask)).astype(np.uint8)
            base_image[pos_y:pos_y+new_h, pos_x:pos_x+new_w] = roi
        
        # Add subtle shadow for depth
        shadow_y = pos_y + new_h
        shadow_height = max(5, int(new_h * 0.05))
        if shadow_y + shadow_height < base_image.shape[0]:
            shadow_pts = np.array([
                [pos_x, shadow_y],
                [pos_x + new_w, shadow_y],
                [pos_x + int(new_w * 0.95), shadow_y + shadow_height],
                [pos_x + int(new_w * 0.05), shadow_y + shadow_height]
            ], np.int32)
            shadow_overlay = base_image.copy()
            cv2.fillPoly(shadow_overlay, [shadow_pts], (0, 0, 0))
            base_image = cv2.addWeighted(base_image, 1.0, shadow_overlay, 0.3, 0)
        
        return base_image
    
    def generate_multiple_layouts(self,
                                  original_image_path: str,
                                  analysis_results: Dict,
                                  num_layouts: int = 3) -> List[str]:
        """
        Generates multiple furniture layout options.
        
        Args:
            original_image_path: Path to original room image
            analysis_results: Results from furniture_analyzer
            num_layouts: Number of layout options to generate
            
        Returns:
            List of output image paths
        """
        print(f"[PlacementVisualizer] Generating {num_layouts} layout options...")
        
        try:
            from layout_generator import LayoutGenerator
            layout_gen = LayoutGenerator()
        except ImportError:
            print("[WARNING] LayoutGenerator not available, using simple layouts")
            layout_gen = None
        
        output_paths = []
        
        if layout_gen is None:
            # Fallback: use existing furniture as placements
            existing = analysis_results.get('detected_furniture', [])
            if existing:
                output_path = "layout_option_1.jpg"
                self.generate_placement_visualization(
                    original_image_path,
                    existing,
                    output_path=output_path,
                    show_existing=False
                )
                output_paths.append(output_path)
            return output_paths
        
        for i in range(num_layouts):
            # Generate layout
            layout = layout_gen.generate_layout(analysis_results, layout_style=i)
            
            # Generate visualization
            output_path = f"layout_option_{i+1}.jpg"
            self.generate_placement_visualization(
                original_image_path,
                layout['furniture_placements'],
                output_path=output_path,
                show_existing=True,
                existing_furniture=analysis_results.get('detected_furniture', [])
            )
            output_paths.append(output_path)
        
        return output_paths

