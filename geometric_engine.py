# geometric_engine.py
import numpy as np
import cv2
import os
from config import IMAGE_WIDTH, IMAGE_HEIGHT, CAMERA_MATRIX, DIST_COEFFS, KNOWN_REFERENCE_HEIGHT_M
from design_rules import PlacementValidator, MOCK_ROOM_BOUNDS, MOCK_PROPOSED_FURNITURE

# --- MOCK CV FUNCTIONS ---

def mock_monocular_depth_estimation(image_path):
    """
    Mocks Monocular Depth Estimation (e.g., MiDaS [4], MonoDepth-FPN [9]) and Segmentation (DeepLabv3+ [10]).
    """
    print(f"[{__file__}] Running MOCK Monocular Depth and Segmentation...")
    
    # Mock depth map (relative scale)
    mock_depth = np.random.rand(IMAGE_HEIGHT, IMAGE_WIDTH).astype(np.float32) * 0.5 + 0.3
    
    # Mock segmentation mask (255 where objects are to be removed, e.g., the sofa from the user image)
    mock_segmentation = np.zeros((IMAGE_HEIGHT, IMAGE_WIDTH), dtype=np.uint8)
    mock_segmentation[300:700, 200:800] = 255 

    return mock_depth, mock_segmentation

def calculate_metric_scale(relative_depth_map, segmentation_mask, known_metric_dimension):
    """
    Heuristically calculates the global metric scale factor (Phase II.B) to solve scale ambiguity.[11]
    """
    print(f"[{__file__}] Calculating metric scale factor based on reference height: {known_metric_dimension}m...")
    
    # MOCK Logic: Assume a fixed, pre-calculated scale factor for demonstration.
    MOCK_SCALE_FACTOR = 100.0  
    
    return MOCK_SCALE_FACTOR

# --- CORE GEOMETRIC PROJECTION ---

def generate_control_maps(furniture_placement_data):
    """
    Converts validated 3D metric placement into 2D ControlNet maps (Phase IV.C).
    This uses the calculated camera parameters to project 3D points back to 2D.
    """
    print(f"[{__file__}] Generating 2D ControlNet maps from 3D placement...")
    
    pos = furniture_placement_data['position_m']
    dims = furniture_placement_data['dimensions_m']
    
    # Define simplified 3D vertices of the new furniture bounding box (cube)
    x, y, z = pos['x'], pos['y'], pos['z']
    dx, dy, dz = dims['length'] / 2, dims['height'], dims['width'] / 2 
    
    # Vertices in World Coordinates (simplified bounding box)
    points_3d = np.array([
        [x - dx, y, z - dz],
        [x + dx, y, z - dz],
        [x + dx, y + dy, z - dz],
        [x - dx, y + dy, z - dz],
        [x - dx, y, z + dz],
        [x + dx, y, z + dz],
        [x + dx, y + dy, z + dz],
        [x - dx, y + dy, z + dz]
    ], dtype=np.float32)

    # Setup OpenCV projection parameters (Rotation and Translation vectors)
    cam_matrix = np.array([
        [CAMERA_MATRIX['fx'], 0, CAMERA_MATRIX['cx']],
        [0, CAMERA_MATRIX['fy'], CAMERA_MATRIX['cy']],
        [0, 0, 1]
    ], dtype=np.float32)
    
    # Rotation (rvec) and Translation (tvec) vectors (simplified for mock)
    rvec = np.zeros((3, 1), dtype=np.float32) 
    tvec = np.zeros((3, 1), dtype=np.float32) 
    
    # Project 3D points to 2D image plane using cv2.projectPoints 
    points_2d, _ = cv2.projectPoints(points_3d, rvec, tvec, cam_matrix, np.array(DIST_COEFFS))
    points_2d = np.int32(points_2d).reshape(-1, 2)

    # Generate Control Map 1: New Segmentation Map (Red for new sofa)
    seg_map = np.zeros((IMAGE_HEIGHT, IMAGE_WIDTH, 3), dtype=np.uint8)
    # Draw the projected furniture area (simplified polygon)
    cv2.fillConvexPoly(seg_map, points_2d, (255, 0, 0)) # Red = New Sofa Segment

    # Generate Control Map 2: New Depth Map (for scale guidance)
    depth_map_new = np.zeros((IMAGE_HEIGHT, IMAGE_WIDTH), dtype=np.uint8)
    # Mock depth value based on Z-coordinate (deeper = darker)
    mock_depth_value = int(255 * (1 - (pos['z'] / MOCK_ROOM_BOUNDS['max_z'])))
    cv2.fillConvexPoly(depth_map_new, points_2d, mock_depth_value)

    print("[MOCK] Control Maps (Segmentation & Depth) generated.")
    return seg_map, depth_map_new

def run_geometric_pipeline(input_image_path):
    """ Orchestrates the geometric analysis and constraint check. """
    
    relative_depth, segmentation_mask = mock_monocular_depth_estimation(input_image_path)
    scale_factor = calculate_metric_scale(relative_depth, segmentation_mask, KNOWN_REFERENCE_HEIGHT_M)
    
    # Phase IV.A: Constraint-Driven Placement Validation
    validator = PlacementValidator(MOCK_ROOM_BOUNDS)
    is_valid, message = validator.validate_placement(MOCK_PROPOSED_FURNITURE)
    
    if not is_valid:
        print(f"FATAL: Invalid placement detected: {message}. Aborting generation.")
        return None
        
    print(f"Placement validated: {message}")

    # Phase IV.C: 3D to 2D Control Map Generation
    seg_map, depth_map_new = generate_control_maps(MOCK_PROPOSED_FURNITURE)
    
    # Prepare the overall structural depth map for ControlNet stabilization [12]
    structural_depth_control = cv2.normalize(relative_depth, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)

    # Save control maps to files for the generative pipeline to access
    cv2.imwrite("output_seg_control_map.png", seg_map)
    cv2.imwrite("output_structural_depth_map.png", structural_depth_control)
    # Save the full segmentation mask (for inpainting)
    cv2.imwrite("segmentation_mask_for_removal.png", segmentation_mask)
    
    return True # Indicates success