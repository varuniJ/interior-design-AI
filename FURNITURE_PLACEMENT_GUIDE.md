# Furniture Placement Visualization Guide

## Overview

This system generates **Decor8-style furniture placement visualizations** - images that show where furniture should be placed in your room, just like Decor8 does!

## Quick Start

### Method 1: Complete Pipeline (Recommended)

Generate multiple layout options with one command:

```bash
python generate_furniture_placement.py your_room_image.jpg
```

This will:
1. Analyze your room image
2. Detect existing furniture
3. Generate 3 different layout options
4. Create visualization images showing furniture placement

**Example:**
```bash
python generate_furniture_placement.py room.jpg 5
# Generates 5 layout options
```

### Method 2: Analysis + Visualization

Analyze first, then generate visualizations:

```bash
# Step 1: Analyze
python image_upload_analyzer.py room.jpg

# This automatically generates visualization images too!
```

## Output Images

The system generates several types of visualization images:

### 1. **Layout Options** (`furniture_layout_option_1.jpg`, `_2.jpg`, etc.)
- Shows recommended furniture placements
- Different layout styles (centered, corner, symmetrical, etc.)
- Color-coded furniture with labels
- Dimensions displayed

### 2. **Summary Visualization** (`furniture_analysis_summary.jpg`)
- Shows all detected furniture in the room
- Useful for understanding current room state

### 3. **Main Placement** (`furniture_placement_main.jpg`)
- Primary recommended layout

## Layout Styles

The system generates different layout styles:

1. **Centered** - Main furniture in center, accessories around
2. **Corner** - Corner-focused arrangement
3. **Symmetrical** - Balanced, symmetrical layout
4. **Minimalist** - Fewer pieces, more space
5. **Maximalist** - More furniture pieces

## Visualization Features

### Color-Coded Furniture
- **Orange** - Sofas
- **Blue** - Chairs
- **Green** - Coffee Tables
- **Purple** - Dining Tables
- **Pink** - Beds
- **Yellow** - Cabinets
- And more...

### Information Displayed
- Furniture type labels
- Estimated dimensions (in meters)
- Position indicators
- Legend showing all furniture

### Existing Furniture
- Existing furniture shown in gray
- New/recommended furniture in color
- Semi-transparent overlays for clarity

## Example Workflow

```python
from generate_furniture_placement import generate_placement_images

# Generate placement images
results = generate_placement_images("my_room.jpg", num_layouts=3)

# Access generated images
for layout in results['layout_images']:
    print(f"Layout: {layout['image_path']}")
    print(f"Style: {layout['layout_style']}")
    print(f"Furniture: {layout['furniture_count']} pieces")
```

## Integration with Main Pipeline

The furniture placement visualizations integrate with the main design pipeline:

```
Upload Image
    ↓
Analyze Furniture (furniture_analyzer.py)
    ↓
Generate Layouts (layout_generator.py)
    ↓
Create Visualizations (furniture_placement_visualizer.py)
    ↓
Output: Multiple layout images (Decor8-style)
```

## Customization

### Adjust Number of Layouts
```python
# Generate 5 layout options
generate_placement_images("room.jpg", num_layouts=5)
```

### Custom Furniture Placements
```python
from furniture_placement_visualizer import FurniturePlacementVisualizer

visualizer = FurniturePlacementVisualizer()

custom_placements = [
    {
        'type': 'sofa',
        'position': {'x_percent': 50.0, 'y_percent': 50.0},
        'estimated_dimensions_m': {'length': 2.0, 'width': 0.9, 'height': 0.85},
        'label': 'Main Sofa'
    },
    {
        'type': 'coffee_table',
        'position': {'x_percent': 50.0, 'y_percent': 70.0},
        'estimated_dimensions_m': {'length': 1.2, 'width': 0.6, 'height': 0.4}
    }
]

visualizer.generate_placement_visualization(
    "room.jpg",
    custom_placements,
    output_path="custom_layout.jpg"
)
```

## File Structure

- **`generate_furniture_placement.py`** - Main entry point
- **`furniture_placement_visualizer.py`** - Visualization engine
- **`layout_generator.py`** - Layout generation logic
- **`furniture_analyzer.py`** - Room analysis
- **`image_upload_analyzer.py`** - Analysis + visualization interface

## Tips

1. **Use high-quality images** - Better input = better analysis
2. **Multiple layouts** - Generate 3-5 options to compare
3. **Review dimensions** - Check if estimated dimensions match your space
4. **Consider existing furniture** - System shows both existing and new furniture

## Next Steps

After generating placement visualizations, you can:
1. Use the layouts with the main design pipeline
2. Validate placements using `design_rules.py`
3. Generate final rendered images using `generative_pipeline.py`
4. Export layouts for 3D visualization

## Troubleshooting

**No furniture detected?**
- System will add mock detection for demonstration
- Check image quality and lighting

**Layouts look wrong?**
- Adjust room dimensions in `layout_generator.py`
- Customize furniture positions manually

**Images not generating?**
- Check OpenCV installation: `pip install opencv-python`
- Verify image file format (JPEG, PNG supported)

