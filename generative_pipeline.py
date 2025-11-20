# generative_pipeline.py
import os
import base64
import requests
from config import STABILITY_API_KEY, OPENAI_API_KEY, STABILITY_INPAINT_URL, DESIGN_STYLE

def generate_optimized_prompt(furniture_data, design_style):
    """
    Uses OpenAI GPT to generate an optimized prompt for furniture generation.
    Creates detailed, photorealistic descriptions for the AI image generator.
    """
    print(f"[{__file__}] Generating optimized prompt with OpenAI...")
    
    # If OpenAI API key is not set, return a mock prompt
    if OPENAI_API_KEY == "YOUR_OPENAI_API_KEY" or not OPENAI_API_KEY:
        print("[MOCK] Using mock prompt (OpenAI API key not configured)")
        sku_id = furniture_data.get('sku_id', 'FURNITURE_001')
        return f"A photorealistic {design_style} style {sku_id}, high quality, detailed, professional interior design photography, soft lighting, 4k resolution"
    
    try:
        from openai import OpenAI
        client = OpenAI(api_key=OPENAI_API_KEY)
        
        prompt_template = f"""
        Generate a detailed, photorealistic prompt for an AI image generator to create a {design_style} style furniture piece.
        Furniture SKU: {furniture_data.get('sku_id', 'UNKNOWN')}
        Dimensions: {furniture_data.get('dimensions_m', {})}
        
        Create a prompt that describes this furniture in a {design_style} interior setting with:
        - High quality, photorealistic rendering
        - Professional interior design photography style
        - Appropriate lighting and shadows
        - Realistic materials and textures
        - 4k resolution quality
        
        Return only the prompt text, no additional explanation.
        """
        
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are an expert interior design prompt engineer."},
                {"role": "user", "content": prompt_template}
            ],
            max_tokens=200
        )
        
        final_prompt = response.choices[0].message.content.strip()
        print(f"Generated prompt: {final_prompt[:100]}...")
        return final_prompt
        
    except Exception as e:
        print(f"[ERROR] OpenAI API call failed: {e}")
        # Fallback to mock prompt
        return f"A photorealistic {design_style} style furniture, high quality, detailed, professional interior design photography"

def generate_inpainted_canvas(input_image_path, mask_path, prompt):
    """
    Uses Stability AI Inpainting API to remove existing furniture and create a clean canvas.
    Returns base64 encoded image.
    """
    print(f"[{__file__}] Generating inpainted canvas with Stability AI...")
    
    # If API key is not set, return mock base64
    if STABILITY_API_KEY == "YOUR_STABILITY_API_KEY" or not STABILITY_API_KEY:
        print("[MOCK] Using mock inpainting (Stability API key not configured)")
        # Read input image and return as base64
        try:
            with open(input_image_path, 'rb') as f:
                image_data = f.read()
                return base64.b64encode(image_data).decode('utf-8')
        except:
            return None
    
    try:
        with open(input_image_path, 'rb') as img_file, open(mask_path, 'rb') as mask_file:
            files = {
                'image': img_file,
                'mask': mask_file
            }
            data = {
                'prompt': prompt,
                'mode': 'remove-object'
            }
            headers = {
                'Authorization': f'Bearer {STABILITY_API_KEY}'
            }
            
            response = requests.post(STABILITY_INPAINT_URL, files=files, data=data, headers=headers)
            response.raise_for_status()
            
            result = response.json()
            # Assuming API returns base64 image
            return result.get('image', None)
            
    except Exception as e:
        print(f"[ERROR] Stability AI inpainting failed: {e}")
        # Fallback: return original image as base64
        try:
            with open(input_image_path, 'rb') as f:
                return base64.b64encode(f.read()).decode('utf-8')
        except:
            return None

def synthesize_final_image(canvas_b64, prompt, depth_map_path, seg_map_path):
    """
    Synthesizes the final image using ControlNet with depth and segmentation guidance.
    Returns base64 encoded final image.
    """
    print(f"[{__file__}] Synthesizing final image with ControlNet...")
    
    # If API key is not set, return mock
    if STABILITY_API_KEY == "YOUR_STABILITY_API_KEY" or not STABILITY_API_KEY:
        print("[MOCK] Using mock synthesis (Stability API key not configured)")
        return canvas_b64  # Return canvas as-is
    
    try:
        # This would use Stability AI's ControlNet API endpoint
        # For now, return the canvas as a placeholder
        print("[MOCK] ControlNet synthesis not fully implemented - returning canvas")
        return canvas_b64
        
    except Exception as e:
        print(f"[ERROR] Final synthesis failed: {e}")
        return canvas_b64
