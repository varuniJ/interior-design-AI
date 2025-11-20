# layout_generator.py
"""
Layout Generator
Generates multiple furniture layout options based on room analysis.
"""
import numpy as np
from typing import Dict, List
from design_rules import MOCK_ROOM_BOUNDS

class LayoutGenerator:
    """
    Generates furniture placement layouts with different styles and arrangements.
    """
    
    def __init__(self):
        # Layout styles
        self.layout_styles = {
            0: 'centered',      # Centered main furniture
            1: 'corner',        # Corner-focused arrangement
            2: 'symmetrical',  # Symmetrical layout
            3: 'minimalist',   # Minimal furniture
            4: 'maximalist'    # More furniture pieces
        }
        
        # Recommended furniture combinations
        self.furniture_sets = {
            'living_room': [
                {'type': 'sofa', 'dimensions_m': {'length': 2.0, 'width': 0.9, 'height': 0.85}},
                {'type': 'coffee_table', 'dimensions_m': {'length': 1.2, 'width': 0.6, 'height': 0.4}},
                {'type': 'chair', 'dimensions_m': {'length': 0.6, 'width': 0.6, 'height': 1.0}},
            ],
            'dining_room': [
                {'type': 'dining_table', 'dimensions_m': {'length': 1.8, 'width': 0.9, 'height': 0.75}},
                {'type': 'chair', 'dimensions_m': {'length': 0.6, 'width': 0.6, 'height': 1.0}},
                {'type': 'chair', 'dimensions_m': {'length': 0.6, 'width': 0.6, 'height': 1.0}},
            ],
            'bedroom': [
                {'type': 'bed', 'dimensions_m': {'length': 2.0, 'width': 1.6, 'height': 0.5}},
                {'type': 'cabinet', 'dimensions_m': {'length': 1.2, 'width': 0.5, 'height': 1.8}},
            ]
        }
    
    def generate_layout(self, analysis_results: Dict, layout_style: int = 0) -> Dict:
        """
        Generates a furniture layout based on analysis results.
        
        Args:
            analysis_results: Results from furniture_analyzer
            layout_style: Style index (0-4)
            
        Returns:
            Dictionary with furniture placements
        """
        print(f"[LayoutGenerator] Generating layout style: {self.layout_styles.get(layout_style, 'centered')}")
        
        image_info = analysis_results.get('image_info', {})
        width = image_info.get('width', 1024)
        height = image_info.get('height', 1024)
        existing_furniture = analysis_results.get('detected_furniture', [])
        room_analysis = analysis_results.get('room_analysis', {})
        
        # Determine room type
        room_type = self._detect_room_type(existing_furniture, room_analysis)
        
        # Get furniture set for this room type
        furniture_templates = self.furniture_sets.get(room_type, self.furniture_sets['living_room'])
        
        # Generate placements based on style
        if layout_style == 0:  # Centered
            placements = self._generate_centered_layout(furniture_templates, width, height, existing_furniture)
        elif layout_style == 1:  # Corner
            placements = self._generate_corner_layout(furniture_templates, width, height, existing_furniture)
        elif layout_style == 2:  # Symmetrical
            placements = self._generate_symmetrical_layout(furniture_templates, width, height, existing_furniture)
        elif layout_style == 3:  # Minimalist
            placements = self._generate_minimalist_layout(furniture_templates, width, height, existing_furniture)
        else:  # Maximalist
            placements = self._generate_maximalist_layout(furniture_templates, width, height, existing_furniture)
        
        return {
            'layout_style': self.layout_styles.get(layout_style, 'centered'),
            'room_type': room_type,
            'furniture_placements': placements
        }
    
    def _detect_room_type(self, existing_furniture: List[Dict], room_analysis: Dict) -> str:
        """Detects room type based on existing furniture."""
        furniture_types = [f.get('type', '') for f in existing_furniture]
        
        if 'bed' in furniture_types:
            return 'bedroom'
        elif 'dining_table' in furniture_types:
            return 'dining_room'
        else:
            return 'living_room'
    
    def _generate_centered_layout(self, furniture_templates: List[Dict], 
                                  width: int, height: int, 
                                  existing_furniture: List[Dict]) -> List[Dict]:
        """Generates centered layout."""
        placements = []
        
        # Main furniture in center
        if furniture_templates:
            main_item = furniture_templates[0].copy()
            main_item['position'] = {
                'x_percent': 50.0,
                'y_percent': 50.0
            }
            main_item['estimated_dimensions_m'] = main_item['dimensions_m']
            placements.append(main_item)
        
        # Secondary furniture around center
        if len(furniture_templates) > 1:
            secondary = furniture_templates[1].copy()
            secondary['position'] = {
                'x_percent': 50.0,
                'y_percent': 70.0
            }
            secondary['estimated_dimensions_m'] = secondary['dimensions_m']
            placements.append(secondary)
        
        # Add chairs/accessories
        if len(furniture_templates) > 2:
            for i, template in enumerate(furniture_templates[2:], start=2):
                item = template.copy()
                angle = (i - 2) * 60  # 60 degrees apart
                radius = 30  # 30% of image
                item['position'] = {
                    'x_percent': 50.0 + radius * np.cos(np.radians(angle)),
                    'y_percent': 50.0 + radius * np.sin(np.radians(angle))
                }
                item['estimated_dimensions_m'] = item['dimensions_m']
                placements.append(item)
        
        return placements
    
    def _generate_corner_layout(self, furniture_templates: List[Dict],
                               width: int, height: int,
                               existing_furniture: List[Dict]) -> List[Dict]:
        """Generates corner-focused layout."""
        placements = []
        
        # Main furniture in corner
        if furniture_templates:
            main_item = furniture_templates[0].copy()
            main_item['position'] = {
                'x_percent': 25.0,
                'y_percent': 40.0
            }
            main_item['estimated_dimensions_m'] = main_item['dimensions_m']
            placements.append(main_item)
        
        # Secondary furniture
        if len(furniture_templates) > 1:
            secondary = furniture_templates[1].copy()
            secondary['position'] = {
                'x_percent': 25.0,
                'y_percent': 60.0
            }
            secondary['estimated_dimensions_m'] = secondary['dimensions_m']
            placements.append(secondary)
        
        return placements
    
    def _generate_symmetrical_layout(self, furniture_templates: List[Dict],
                                    width: int, height: int,
                                    existing_furniture: List[Dict]) -> List[Dict]:
        """Generates symmetrical layout."""
        placements = []
        
        # Center main piece
        if furniture_templates:
            main_item = furniture_templates[0].copy()
            main_item['position'] = {
                'x_percent': 50.0,
                'y_percent': 50.0
            }
            main_item['estimated_dimensions_m'] = main_item['dimensions_m']
            placements.append(main_item)
        
        # Symmetrical side pieces
        if len(furniture_templates) > 2:
            for i, template in enumerate(furniture_templates[1:3]):
                item = template.copy()
                x_offset = 25.0 if i == 0 else 75.0
                item['position'] = {
                    'x_percent': x_offset,
                    'y_percent': 50.0
                }
                item['estimated_dimensions_m'] = item['dimensions_m']
                placements.append(item)
        
        return placements
    
    def _generate_minimalist_layout(self, furniture_templates: List[Dict],
                                   width: int, height: int,
                                   existing_furniture: List[Dict]) -> List[Dict]:
        """Generates minimalist layout with fewer pieces."""
        placements = []
        
        # Only main furniture
        if furniture_templates:
            main_item = furniture_templates[0].copy()
            main_item['position'] = {
                'x_percent': 50.0,
                'y_percent': 50.0
            }
            main_item['estimated_dimensions_m'] = main_item['dimensions_m']
            placements.append(main_item)
        
        return placements
    
    def _generate_maximalist_layout(self, furniture_templates: List[Dict],
                                   width: int, height: int,
                                   existing_furniture: List[Dict]) -> List[Dict]:
        """Generates maximalist layout with more pieces."""
        placements = []
        
        # Use all furniture templates
        positions = [
            {'x_percent': 30.0, 'y_percent': 40.0},
            {'x_percent': 70.0, 'y_percent': 40.0},
            {'x_percent': 50.0, 'y_percent': 60.0},
            {'x_percent': 20.0, 'y_percent': 70.0},
            {'x_percent': 80.0, 'y_percent': 70.0},
        ]
        
        for i, template in enumerate(furniture_templates):
            if i < len(positions):
                item = template.copy()
                item['position'] = positions[i]
                item['estimated_dimensions_m'] = item['dimensions_m']
                placements.append(item)
        
        return placements

