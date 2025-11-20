# Quick Start - Furniture Placement Visualization

## 🚀 Generate Furniture Placement Images (Decor8-Style)

### One Command to Generate Everything

```bash
python generate_furniture_placement.py your_room_image.jpg
```

**That's it!** This will:
- ✅ Analyze your room image
- ✅ Detect existing furniture
- ✅ Generate 3 different layout options
- ✅ Create visualization images showing where furniture should go
- ✅ **NEW:** Uses actual furniture objects/images (not just colored boxes)!

### Generate with Real Furniture Objects

```bash
python generate_realistic_placement.py your_room_image.jpg
```

This uses **actual furniture images** overlaid on your room for the most realistic visualization!

### Output Files

After running, you'll get:
- `furniture_layout_option_1.jpg` - Centered layout
- `furniture_layout_option_2.jpg` - Corner layout  
- `furniture_layout_option_3.jpg` - Symmetrical layout
- `furniture_analysis_summary.jpg` - Summary of detected furniture
- `analysis_results.json` - Complete analysis data

### Example

```bash
# Generate 5 layout options
python generate_furniture_placement.py living_room.jpg 5
```

## 📊 What the Images Show

Each visualization image includes:
- **Color-coded furniture boxes** showing placement
- **Labels** identifying each piece
- **Dimensions** (in meters)
- **Legend** showing all furniture types
- **Existing furniture** shown in gray
- **New/recommended furniture** in color

## 🎨 Layout Styles

1. **Centered** - Main furniture in center
2. **Corner** - Corner-focused arrangement
3. **Symmetrical** - Balanced layout
4. **Minimalist** - Fewer pieces
5. **Maximalist** - More furniture

## 🔄 Alternative: Analysis + Auto-Visualization

```bash
python image_upload_analyzer.py room.jpg
```

This automatically generates visualizations after analysis.

## 📝 Next Steps

1. Review the generated layout images
2. Choose your preferred layout
3. Use with the main design pipeline for final rendering
4. Export for 3D visualization

## 💡 Tips

- Use high-quality, well-lit images for best results
- Generate 3-5 layout options to compare
- Check dimensions match your actual space
- Review recommendations in the console output

---

**Need help?** See `FURNITURE_PLACEMENT_GUIDE.md` for detailed documentation.

