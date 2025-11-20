# Interior Design AI Pipeline - File Structure Explanation

## Overview
This is an AI-powered interior design system that analyzes room images and generates furniture placement recommendations. The system uses computer vision, 3D geometry, and generative AI to create realistic interior design visualizations.

---

## File Structure & Purpose

### 1. **config.py** - Configuration & Settings
**Purpose**: Central configuration file for all system parameters.

**What it contains**:
- **API Keys**: Stability AI and OpenAI API keys (loaded from environment variables)
- **Image Parameters**: Standard output resolution (1024x1024)
- **Design Style**: Current design style preference (e.g., "Modern Industrial")
- **Geometric Constants**: Camera calibration parameters, reference dimensions
- **API Endpoints**: URLs for external AI services

**Key Variables**:
- `IMAGE_WIDTH`, `IMAGE_HEIGHT`: Output image dimensions
- `CAMERA_MATRIX`: Camera intrinsic parameters (focal length, principal point)
- `KNOWN_REFERENCE_HEIGHT_M`: Reference dimension for scale calculation (e.g., door height = 2.0m)

---

### 2. **design_rules.py** - Constraint Validation Engine
**Purpose**: Validates furniture placement against interior design rules and physical constraints.

**What it contains**:
- **PlacementValidator Class**: Validates proposed furniture placements
  - `check_clearance_constraint()`: Ensures minimum clearance from walls and traffic paths
  - `check_volume_overlap()`: Prevents furniture from floating or clipping through floor
  - `validate_placement()`: Runs all validation checks

- **Mock Data**:
  - `MOCK_ROOM_BOUNDS`: Example room dimensions (5m x 3m x 6m)
  - `MOCK_PROPOSED_FURNITURE`: Example furniture piece (sofa) with dimensions and position

**Key Features**:
- Enforces minimum wall distance (0.1m)
- Ensures traffic clearance (0.9m minimum)
- Validates furniture is on the floor (Y ≈ 0)

---

### 3. **geometric_engine.py** - 3D Geometry & Computer Vision
**Purpose**: Performs geometric analysis of room images and generates control maps for AI generation.

**What it does**:
1. **Depth Estimation**: Mocks monocular depth estimation (would use MiDaS/MonoDepth in production)
2. **Segmentation**: Identifies objects to remove (e.g., existing furniture)
3. **Scale Calculation**: Converts relative depth to metric scale using reference dimensions
4. **3D to 2D Projection**: Projects 3D furniture placements onto 2D image plane
5. **Control Map Generation**: Creates segmentation and depth maps for ControlNet

**Key Functions**:
- `mock_monocular_depth_estimation()`: Generates mock depth map and segmentation mask
- `calculate_metric_scale()`: Calculates scale factor to convert relative to metric measurements
- `generate_control_maps()`: Projects 3D furniture bounding box to 2D control maps
- `run_geometric_pipeline()`: Main orchestration function

**Output Files**:
- `output_seg_control_map.png`: Segmentation map showing new furniture location
- `output_structural_depth_map.png`: Depth map for room structure
- `segmentation_mask_for_removal.png`: Mask for removing existing furniture

---

### 4. **generative_pipeline.py** - AI Image Generation
**Purpose**: Handles AI-powered image generation using OpenAI and Stability AI APIs.

**What it does**:
1. **Prompt Optimization**: Uses OpenAI to generate optimized prompts for furniture
2. **Inpainting**: Removes existing furniture using Stability AI inpainting
3. **Final Synthesis**: Generates final image with new furniture using ControlNet

**Key Functions** (to be implemented):
- `generate_optimized_prompt()`: Uses OpenAI to create detailed furniture description
- `generate_inpainted_canvas()`: Removes old furniture, creates clean canvas
- `synthesize_final_image()`: Generates final image with new furniture placement

---

### 5. **main_orchestrator.py** - Main Pipeline Controller
**Purpose**: Orchestrates the entire 6-phase interior design pipeline.

**Pipeline Phases**:
1. **Phase 1-2**: Geometric Analysis & Placement (geometric_engine.py)
2. **Phase 3**: Intelligence & Scene Prep (OpenAI prompts + inpainting)
3. **Phase 4-5**: Generative Synthesis (ControlNet image generation)
4. **Phase 6**: Delivery (output final image)

**Main Function**:
- `main_pipeline(input_image_path)`: Executes full pipeline from input image to final design

---

## System Workflow

```
User Uploads Image
    ↓
geometric_engine.py: Analyze room geometry, depth, segmentation
    ↓
design_rules.py: Validate furniture placement constraints
    ↓
generative_pipeline.py: Generate prompts, inpaint, synthesize
    ↓
Output: Final design image with new furniture
```

---

## Current Status
- ✅ Geometric analysis pipeline (mock implementation)
- ✅ Constraint validation system
- ⚠️ Generative pipeline (needs API implementation)
- ⚠️ Furniture analysis from uploaded images (to be added)

