import os

# --- API Keys ---
# Set these as environment variables for security, or replace 'os.environ.get(...)'
# with your actual keys.
STABILITY_API_KEY = os.environ.get("STABILITY_API_KEY", "YOUR_STABILITY_API_KEY")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "YOUR_OPENAI_API_KEY")

# --- Core Parameters ---
# Standard output resolution for generative models (high-resolution recommended for quality [1])
IMAGE_WIDTH = 1024
IMAGE_HEIGHT = 1024
DESIGN_STYLE = "Modern Industrial" # Example Style [2]
TARGET_FURNITURE_SKU = "SOFA_SECTIONAL_NAVY_001"

# --- Geometric Constants (Mock/Placeholder) ---
# In a real system, these would be derived dynamically from CV analysis [3, 4]
KNOWN_REFERENCE_HEIGHT_M = 2.0  # e.g., standard door height in meters
# Intrinsic Camera Matrix K (Example focal length 800, principal point at center) [5, 6]
CAMERA_MATRIX = {
    'fx': 800.0,
    'fy': 800.0,
    'cx': IMAGE_WIDTH / 2,
    'cy': IMAGE_HEIGHT / 2
}
# Distortion Coefficients (usually zero for simple projects)
DIST_COEFFS = [0.0, 0.0, 0.0, 0.0, 0.0]

# --- API Endpoints ---
# Stability AI Inpainting API endpoint [7]
STABILITY_INPAINT_URL = "https://api.stability.ai/v2beta/stable-image/edit/inpaint"