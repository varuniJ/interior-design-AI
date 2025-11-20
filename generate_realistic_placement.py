# generate_realistic_placement.py
"""
Generate Realistic Furniture Placement with Actual Objects
Uses actual furniture images/objects instead of colored boxes.
"""
import os
import sys
from furniture_analyzer import FurnitureAnalyzer
from furniture_placement_visualizer import FurniturePlacementVisualizer
from layout_generator import LayoutGenerator

def generate_realistic_placement(image_path: str, num_layouts: int = 3, use_real_objects: bool = True):
    """
    Generates furniture placement visualizations with actual furniture objects/images.
    
    Args:
        image_path: Path to room image
        num_layouts: Number of layout options
        use_real_objects: If True, uses actual furniture images. If False, uses colored boxes.
        
    Returns:
        Dictionary with paths to generated images
    """
    print("=" * 70)
    print("REALISTIC FURNITURE PLACEMENT GENERATOR (with Actual Objects)")
    print("=" * 70)
    print()
    
    if not os.path.exists(image_path):
        print(f"ERROR: Image file not found: {image_path}")
        return None
    
    # Step 1: Analyze the image
    print("STEP 1: Analyzing room image...")
    print("-" * 70)
    analyzer = FurnitureAnalyzer()
    analysis_results = analyzer.analyze_image(image_path)
    
    if 'error' in analysis_results:
        print(f"ERROR: {analysis_results['error']}")
        return None
    
    print(f"✓ Detected {len(analysis_results.get('detected_furniture', []))} furniture pieces")
    print(f"✓ Room style: {analysis_results.get('room_analysis', {}).get('style_estimate', 'Unknown')}")
    print()
    
    # Step 2: Generate layout options with real furniture objects
    print("STEP 2: Generating furniture layout options with actual objects...")
    print("-" * 70)
    
    if use_real_objects:
        print("✓ Using actual furniture images/objects")
    else:
        print("✓ Using colored box visualization")
    
    layout_gen = LayoutGenerator()
    # If using real objects, try them; otherwise use styled boxes
    visualizer = FurniturePlacementVisualizer(use_real_objects=use_real_objects, use_styled_boxes=True)
    
    generated_images = {
        'original': image_path,
        'analysis_results': analysis_results,
        'layout_images': [],
        'use_real_objects': use_real_objects
    }
    
    # Generate multiple layout options
    for i in range(num_layouts):
        print(f"\nGenerating Layout Option {i+1}...")
        
        # Generate layout
        layout = layout_gen.generate_layout(analysis_results, layout_style=i)
        
        # Generate visualization with actual furniture
        output_path = f"realistic_layout_option_{i+1}.jpg"
        vis_path = visualizer.generate_placement_visualization(
            image_path,
            layout['furniture_placements'],
            output_path=output_path,
            show_existing=True,
            existing_furniture=analysis_results.get('detected_furniture', [])
        )
        
        generated_images['layout_images'].append({
            'layout_style': layout['layout_style'],
            'room_type': layout['room_type'],
            'image_path': vis_path,
            'furniture_count': len(layout['furniture_placements'])
        })
        
        print(f"✓ Layout {i+1} ({layout['layout_style']}): {vis_path}")
    
    # Generate summary visualization
    print("\nGenerating summary visualization...")
    summary_path = visualizer.generate_placement_visualization(
        image_path,
        analysis_results.get('detected_furniture', []),
        output_path="realistic_analysis_summary.jpg",
        show_existing=False
    )
    generated_images['summary_image'] = summary_path
    print(f"✓ Summary: {summary_path}")
    
    # Step 3: Display results
    print("\n" + "=" * 70)
    print("GENERATION COMPLETE")
    print("=" * 70)
    print(f"\nGenerated {len(generated_images['layout_images'])} layout options with {'actual furniture objects' if use_real_objects else 'colored boxes'}:")
    for i, layout_info in enumerate(generated_images['layout_images'], 1):
        print(f"  {i}. {layout_info['image_path']} - {layout_info['layout_style']} style "
              f"({layout_info['furniture_count']} pieces)")
    print(f"\nSummary visualization: {generated_images['summary_image']}")
    print()
    
    if use_real_objects:
        print("NOTE: Furniture images are generated placeholders.")
        print("To use actual furniture catalog images:")
        print("  1. Add furniture images to 'furniture_assets/' directory")
        print("  2. Name them: sofa.png, chair.png, coffee_table.png, etc.")
        print("  3. Images should have transparent backgrounds (PNG)")
        print()
    
    return generated_images

def main():
    """Command-line interface."""
    if len(sys.argv) < 2:
        print("Usage: python generate_realistic_placement.py <image_path> [num_layouts] [use_real_objects]")
        print("\nExample:")
        print("  python generate_realistic_placement.py room.jpg")
        print("  python generate_realistic_placement.py room.jpg 5")
        print("  python generate_realistic_placement.py room.jpg 3 false  # Use colored boxes")
        sys.exit(1)
    
    image_path = sys.argv[1]
    num_layouts = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    use_real_objects = sys.argv[3].lower() != 'false' if len(sys.argv) > 3 else True
    
    generate_realistic_placement(image_path, num_layouts, use_real_objects)

if __name__ == '__main__':
    main()

