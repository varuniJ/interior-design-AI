# image_upload_analyzer.py
"""
Simple interface for uploading images and getting furniture analysis.
Generates visualization images showing furniture placement (Decor8-style).
"""
import os
import sys
from furniture_analyzer import FurnitureAnalyzer
from furniture_placement_visualizer import FurniturePlacementVisualizer
import json

def analyze_uploaded_image(image_path: str):
    """
    Main function to analyze an uploaded image.
    
    Args:
        image_path: Path to the image file to analyze
        
    Returns:
        Analysis results dictionary
    """
    print("=" * 60)
    print("FURNITURE ANALYSIS SYSTEM")
    print("=" * 60)
    print()
    
    analyzer = FurnitureAnalyzer()
    results = analyzer.analyze_image(image_path)
    
    if 'error' in results:
        print(f"ERROR: {results['error']}")
        return results
    
    # Display results
    print("ANALYSIS RESULTS")
    print("-" * 60)
    print()
    
    # Image Info
    if 'image_info' in results:
        img_info = results['image_info']
        print(f"Image Dimensions: {img_info['width']} x {img_info['height']} pixels")
        print(f"Aspect Ratio: {img_info['aspect_ratio']:.2f}")
        print()
    
    # Detected Furniture
    print("DETECTED FURNITURE:")
    print("-" * 60)
    furniture_list = results.get('detected_furniture', [])
    
    if not furniture_list:
        print("No furniture detected in the image.")
    else:
        for i, furniture in enumerate(furniture_list, 1):
            print(f"\n{i}. {furniture['type'].upper()} (ID: {furniture['id']})")
            print(f"   Confidence: {furniture['confidence']:.1%}")
            print(f"   Position: ({furniture['position']['x_percent']:.1f}%, {furniture['position']['y_percent']:.1f}%)")
            dims = furniture.get('estimated_dimensions_m', {})
            if dims:
                print(f"   Estimated Dimensions: {dims.get('length', 0):.2f}m x {dims.get('width', 0):.2f}m x {dims.get('height', 0):.2f}m")
            print(f"   Bounding Box: x={furniture['bbox']['x']}, y={furniture['bbox']['y']}, "
                  f"w={furniture['bbox']['width']}, h={furniture['bbox']['height']}")
    
    print()
    
    # Room Analysis
    print("ROOM ANALYSIS:")
    print("-" * 60)
    room_analysis = results.get('room_analysis', {})
    if room_analysis:
        print(f"Style Estimate: {room_analysis.get('style_estimate', 'Unknown')}")
        print(f"Lighting Condition: {room_analysis.get('lighting_condition', 'Unknown')}")
        print(f"Brightness: {room_analysis.get('brightness', 0):.1f}/255")
        print(f"Room Size Category: {room_analysis.get('room_size_category', 'Unknown')}")
    
    print()
    
    # Recommendations
    print("DESIGN RECOMMENDATIONS:")
    print("-" * 60)
    recommendations = results.get('recommendations', [])
    if recommendations:
        for i, rec in enumerate(recommendations, 1):
            print(f"{i}. {rec}")
    else:
        print("No specific recommendations at this time.")
    
    print()
    print("=" * 60)
    
    # Save results to JSON file
    output_file = "analysis_results.json"
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2)
    print(f"Full analysis results saved to: {output_file}")
    print()
    
    # Generate visualization images (Decor8-style)
    print("=" * 60)
    print("GENERATING FURNITURE PLACEMENT VISUALIZATIONS")
    print("=" * 60)
    print()
    
    try:
        visualizer = FurniturePlacementVisualizer()
        
        # Generate main placement visualization
        print("Generating main placement visualization...")
        main_vis_path = visualizer.generate_placement_visualization(
            image_path,
            results.get('detected_furniture', []),
            output_path="furniture_placement_main.jpg",
            show_existing=False
        )
        print(f"✓ Main visualization: {main_vis_path}")
        
        # Generate multiple layout options
        print("\nGenerating multiple layout options...")
        layout_paths = visualizer.generate_multiple_layouts(
            image_path,
            results,
            num_layouts=3
        )
        
        print(f"\n✓ Generated {len(layout_paths)} layout options:")
        for i, path in enumerate(layout_paths, 1):
            print(f"  {i}. {path}")
        
        print("\n" + "=" * 60)
        print("VISUALIZATION COMPLETE")
        print("=" * 60)
        print("\nGenerated images show furniture placement recommendations.")
        print("Review the layout options to see different furniture arrangements.")
        print()
        
    except Exception as e:
        print(f"\n[WARNING] Could not generate visualizations: {e}")
        print("Analysis results are still available in analysis_results.json")
        print()
    
    return results

def main():
    """Command-line interface for image analysis."""
    if len(sys.argv) < 2:
        print("Usage: python image_upload_analyzer.py <image_path>")
        print("\nExample:")
        print("  python image_upload_analyzer.py my_room.jpg")
        print("  python image_upload_analyzer.py C:/Users/Desktop/living_room.png")
        sys.exit(1)
    
    image_path = sys.argv[1]
    
    if not os.path.exists(image_path):
        print(f"ERROR: Image file not found: {image_path}")
        sys.exit(1)
    
    analyze_uploaded_image(image_path)

if __name__ == '__main__':
    main()

