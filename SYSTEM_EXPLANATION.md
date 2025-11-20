# Complete System Explanation & Furniture Analysis Guide

## 📁 File Structure Overview

### Core Configuration Files

#### **config.py**
- **Purpose**: Central configuration hub
- **Contains**:
  - API keys (Stability AI, OpenAI) - loaded from environment variables
  - Image dimensions (1024x1024 default)
  - Design style preferences
  - Camera calibration parameters
  - Geometric constants (reference heights, camera matrix)
  - API endpoints

---

### Design & Validation

#### **design_rules.py**
- **Purpose**: Validates furniture placement against interior design constraints
- **Key Component**: `PlacementValidator` class
  - Checks clearance from walls (minimum 0.1m)
  - Ensures traffic flow (minimum 0.9m clearance)
  - Prevents furniture from floating or clipping through floor
- **Mock Data**: Example room bounds and furniture definitions

---

### Geometric Processing

#### **geometric_engine.py**
- **Purpose**: 3D geometry analysis and computer vision processing
- **Functions**:
  1. **Depth Estimation**: Mocks monocular depth estimation (would use MiDaS/MonoDepth in production)
  2. **Segmentation**: Identifies objects to remove (existing furniture)
  3. **Scale Calculation**: Converts relative depth to metric measurements
  4. **3D Projection**: Projects 3D furniture placements to 2D image coordinates
  5. **Control Map Generation**: Creates segmentation and depth maps for AI generation
- **Output**: Control maps saved as PNG files for the generative pipeline

---

### AI Image Generation

#### **generative_pipeline.py**
- **Purpose**: Handles AI-powered image generation
- **Functions**:
  1. **`generate_optimized_prompt()`**: Uses OpenAI GPT to create detailed furniture descriptions
  2. **`generate_inpainted_canvas()`**: Removes existing furniture using Stability AI inpainting
  3. **`synthesize_final_image()`**: Generates final image with new furniture using ControlNet
- **Note**: Requires API keys to be set in environment variables

---

### Main Orchestrator

#### **main_orchestrator.py**
- **Purpose**: Orchestrates the complete 6-phase pipeline
- **Pipeline Flow**:
  1. Phase 1-2: Geometric analysis (geometric_engine.py)
  2. Phase 3: Prompt generation + inpainting (generative_pipeline.py)
  3. Phase 4-5: Final image synthesis (generative_pipeline.py)
  4. Phase 6: Output delivery
- **Entry Point**: `main_pipeline(input_image_path)`

---

## 🆕 New: Furniture Analysis System

### **furniture_analyzer.py**
- **Purpose**: Analyzes uploaded room images to detect and analyze furniture
- **Key Features**:
  - **Furniture Detection**: Uses computer vision (edge detection, contours) to find furniture
  - **Classification**: Identifies furniture types (sofa, chair, table, etc.)
  - **Dimension Estimation**: Estimates real-world dimensions based on pixel measurements
  - **Room Analysis**: Analyzes room style, lighting, and characteristics
  - **Recommendations**: Generates design recommendations based on analysis

**Main Class**: `FurnitureAnalyzer`
- `analyze_image(image_path)`: Main analysis function

**Returns**:
```python
{
    'image_info': {...},
    'detected_furniture': [...],  # List of furniture pieces
    'room_analysis': {...},       # Room characteristics
    'recommendations': [...],      # Design suggestions
    'analysis_summary': '...'      # Human-readable summary
}
```

---

### **image_upload_analyzer.py**
- **Purpose**: Simple command-line interface for image analysis
- **Usage**: `python image_upload_analyzer.py <image_path>`
- **Features**:
  - Analyzes uploaded images
  - Displays detailed results in console
  - Saves results to JSON file (`analysis_results.json`)

---

## 🔄 Complete System Workflow

### Original Pipeline (Furniture Placement)
```
User Image
    ↓
geometric_engine.py → Depth & Segmentation
    ↓
design_rules.py → Validate Placement
    ↓
generative_pipeline.py → Generate New Design
    ↓
Final Image with New Furniture
```

### New Analysis Pipeline (Furniture Detection)
```
User Uploads Image
    ↓
furniture_analyzer.py → Detect & Analyze Furniture
    ↓
Output: Analysis Report
    - Detected furniture list
    - Room characteristics
    - Design recommendations
```

---

## 🚀 How to Use Furniture Analysis

### Method 1: Command Line
```bash
python image_upload_analyzer.py your_image.jpg
```

### Method 2: Python Code
```python
from furniture_analyzer import FurnitureAnalyzer

analyzer = FurnitureAnalyzer()
results = analyzer.analyze_image("room.jpg")

# Access results
for furniture in results['detected_furniture']:
    print(f"Found {furniture['type']} at {furniture['position']}")
```

---

## 📊 Analysis Output Structure

### Detected Furniture
Each furniture item includes:
- **id**: Unique identifier
- **type**: Furniture category (sofa, chair, table, etc.)
- **confidence**: Detection confidence (0-1)
- **position**: Position in image (x%, y% and pixel coordinates)
- **estimated_dimensions_m**: Real-world dimensions (length, width, height in meters)
- **bbox**: Bounding box coordinates

### Room Analysis
- **brightness**: Image brightness (0-255)
- **style_estimate**: Estimated room style
- **lighting_condition**: Lighting assessment
- **room_size_category**: Size category estimate
- **dominant_colors**: RGB color analysis

### Recommendations
- Space optimization suggestions
- Furniture placement tips
- Style recommendations
- Design constraints reminders

---

## 🔧 Current Implementation Status

### ✅ Implemented
- Furniture detection (edge-based, mock implementation)
- Room analysis (color, brightness, style)
- Dimension estimation (approximate)
- Design recommendations
- Command-line interface

### 🔄 Production Enhancements Needed
- **Object Detection**: Integrate YOLO/Detectron2 for accurate furniture detection
- **Depth Estimation**: Use MiDaS or similar for accurate 3D measurements
- **ML Classification**: Train models for better furniture type classification
- **Scale Calibration**: Implement reference object detection for accurate scaling

---

## 📝 Example Analysis Output

```
DETECTED FURNITURE:
1. SOFA (ID: furniture_1)
   Confidence: 85.0%
   Position: (50.0%, 60.0%)
   Estimated Dimensions: 2.00m x 0.90m x 0.85m

ROOM ANALYSIS:
Style Estimate: Bright/Modern
Lighting Condition: good
Room Size Category: Medium

RECOMMENDATIONS:
1. Sofa detected. Consider adding complementary pieces...
2. Ensure minimum 0.9m clearance for main traffic paths.
```

---

## 🎯 Integration with Main Pipeline

The furniture analysis can be integrated with the main design pipeline:

1. **Analyze existing furniture** → `furniture_analyzer.py`
2. **Generate removal masks** → `geometric_engine.py`
3. **Validate new placement** → `design_rules.py`
4. **Generate new design** → `generative_pipeline.py`

This creates a complete workflow from analysis to new design generation!

