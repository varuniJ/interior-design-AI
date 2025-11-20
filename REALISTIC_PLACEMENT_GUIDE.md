# Realistic Furniture Placement with Actual Objects

## Overview

The system now supports **actual furniture objects/images** in the visualizations, not just colored boxes! This makes it look much more realistic, similar to Decor8.

## Quick Start

### Generate with Real Furniture Objects

```bash
python generate_realistic_placement.py your_room_image.jpg
```

This generates visualizations with **actual furniture images** overlaid on your room.

### Generate with Colored Boxes (Legacy)

```bash
python generate_realistic_placement.py your_room_image.jpg 3 false
```

## How It Works

### 1. **Furniture Asset Manager**
- Manages furniture images/assets
- Loads from `furniture_assets/` directory
- Generates realistic placeholders if images not found
- Supports PNG images with transparency

### 2. **Realistic Overlay**
- Overlays actual furniture images onto room images
- Maintains proper aspect ratios
- Handles transparency (alpha channel)
- Adds shadows for depth
- Scales furniture to match room dimensions

### 3. **Placeholder Generation**
- If furniture images aren't available, generates 3D-looking placeholders
- Includes textures, shadows, and highlights
- Furniture-specific colors and shapes

## Adding Your Own Furniture Images

### Step 1: Create Assets Directory

```bash
mkdir furniture_assets
```

### Step 2: Add Furniture Images

Add PNG images with transparent backgrounds:

```
furniture_assets/
  ├── sofa.png
  ├── chair.png
  ├── coffee_table.png
  ├── dining_table.png
  ├── bed.png
  ├── cabinet.png
  └── ...
```

### Step 3: Image Requirements

- **Format**: PNG (supports transparency)
- **Background**: Transparent (for clean overlay)
- **Aspect Ratio**: Natural furniture proportions
- **Size**: 400-800px width recommended
- **Style**: White background or transparent

### Step 4: Use Your Images

The system will automatically detect and use images from `furniture_assets/`:

```bash
python generate_realistic_placement.py room.jpg
```

## Furniture Image Naming

The system looks for these filenames:

- `sofa.png` - Sofas
- `chair.png` - Chairs
- `coffee_table.png` - Coffee tables
- `dining_table.png` - Dining tables
- `bed.png` - Beds
- `cabinet.png` - Cabinets
- `shelf.png` - Shelves
- `desk.png` - Desks
- `ottoman.png` - Ottomans

## Example: Using Furniture Catalog

```python
from furniture_asset_manager import FurnitureAssetManager

# Create asset manager
manager = FurnitureAssetManager()

# Add furniture from catalog
catalog = {
    'sofa': 'https://example.com/catalog/sofa_modern.png',
    'chair': '/path/to/local/chair.png',
    'coffee_table': 'https://example.com/catalog/table.png'
}

manager.create_furniture_catalog(catalog)
```

## Features

### ✅ What's Included

- **Automatic Image Loading** - Loads furniture images from assets directory
- **Realistic Overlay** - Proper scaling, transparency, and blending
- **Shadow Effects** - Adds depth with shadows
- **Aspect Ratio Preservation** - Maintains furniture proportions
- **Fallback Placeholders** - Generates realistic placeholders if images missing
- **Transparency Support** - Handles PNG alpha channels

### 🎨 Visual Quality

- Furniture images are properly scaled to match room dimensions
- Shadows add depth and realism
- Transparency allows furniture to blend naturally
- Labels and dimensions still displayed

## Comparison

### With Real Objects (New)
- Actual furniture images overlaid
- More realistic appearance
- Better visualization of final design
- Professional look

### With Colored Boxes (Legacy)
- Simple colored rectangles
- Faster generation
- Good for quick previews
- Less realistic

## Integration

The realistic placement system integrates with:

- **Furniture Analyzer** - Detects existing furniture
- **Layout Generator** - Creates layout options
- **Main Pipeline** - Can be used with generative pipeline

## Tips

1. **Use High-Quality Images** - Better furniture images = better results
2. **Transparent Backgrounds** - PNG with alpha channel works best
3. **Consistent Style** - Use furniture images with similar style/lighting
4. **Proper Sizing** - Furniture images should be 400-800px wide
5. **Catalog Integration** - Can download from furniture catalog URLs

## Troubleshooting

**Furniture images not showing?**
- Check `furniture_assets/` directory exists
- Verify image filenames match expected names
- Ensure images are PNG format
- Check file permissions

**Images look distorted?**
- Ensure furniture images have proper aspect ratios
- Use high-resolution source images
- Check image dimensions

**Placeholders instead of images?**
- System generates placeholders if images not found
- Add your furniture images to `furniture_assets/` directory
- Use correct filenames (sofa.png, chair.png, etc.)

## Next Steps

1. **Add Your Furniture Catalog** - Use your own furniture images
2. **Customize Styles** - Add different furniture styles
3. **Integrate with 3D** - Use 3D rendered furniture models
4. **AI Generation** - Use AI to generate furniture images on-the-fly

---

**Ready to use?** Run:
```bash
python generate_realistic_placement.py your_room.jpg
```

