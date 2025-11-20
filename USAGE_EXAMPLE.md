# How to Use the Furniture Analysis System

## Quick Start

### 1. Analyze an Uploaded Image

Simply run the analyzer with your image path:

```bash
python image_upload_analyzer.py path/to/your/image.jpg
```

**Example:**
```bash
python image_upload_analyzer.py my_living_room.jpg
python image_upload_analyzer.py C:/Users/Desktop/room_photo.png
```

### 2. What You'll Get

The system will analyze your image and provide:

- **Detected Furniture**: List of all furniture pieces found with:
  - Type (sofa, chair, table, etc.)
  - Position in the image
  - Estimated dimensions (in meters)
  - Confidence score
  - Bounding box coordinates

- **Room Analysis**:
  - Room style estimate (Bright/Modern, Cozy/Traditional, etc.)
  - Lighting conditions
  - Room size category
  - Color analysis

- **Design Recommendations**:
  - Suggestions for furniture placement
  - Space optimization tips
  - Style recommendations

### 3. Output Files

- **Console Output**: Detailed analysis printed to terminal
- **analysis_results.json**: Complete analysis data in JSON format

## Example Output

```
============================================================
FURNITURE ANALYSIS SYSTEM
============================================================

ANALYSIS RESULTS
------------------------------------------------------------

Image Dimensions: 1920 x 1080 pixels
Aspect Ratio: 1.78

DETECTED FURNITURE:
------------------------------------------------------------

1. SOFA (ID: furniture_1)
   Confidence: 85.0%
   Position: (50.0%, 60.0%)
   Estimated Dimensions: 2.00m x 0.90m x 0.85m
   Bounding Box: x=576, y=432, w=768, h=324

ROOM ANALYSIS:
------------------------------------------------------------
Style Estimate: Bright/Modern
Lighting Condition: good
Brightness: 145.3/255
Room Size Category: Medium

DESIGN RECOMMENDATIONS:
------------------------------------------------------------
1. Sofa detected. Consider adding complementary pieces like coffee tables or side chairs.
2. Ensure minimum 0.9m clearance for main traffic paths.
3. Maintain 0.1m minimum distance from walls for proper furniture placement.
```

## Using in Your Own Code

```python
from furniture_analyzer import FurnitureAnalyzer

# Create analyzer
analyzer = FurnitureAnalyzer()

# Analyze an image
results = analyzer.analyze_image("my_room.jpg")

# Access results
furniture_list = results['detected_furniture']
room_info = results['room_analysis']
recommendations = results['recommendations']

# Process the data
for furniture in furniture_list:
    print(f"Found {furniture['type']} at position {furniture['position']}")
```

## Supported Image Formats

- JPEG (.jpg, .jpeg)
- PNG (.png)
- BMP (.bmp)
- Any format supported by OpenCV

## Notes

- The current implementation uses mock/edge-detection based furniture detection
- For production use, integrate with trained object detection models (YOLO, Detectron2, etc.)
- Dimension estimates are approximate and based on typical furniture sizes
- For accurate measurements, use depth estimation models (MiDaS, etc.)

