# design_rules.py
# Implements the constraint-driven validation logic based on metric space (Phase IV.A).

class PlacementValidator:
    """
    Validates a proposed furniture placement against fundamental interior design constraints 
    in the 3D metric world coordinates (meters).
    """

    def __init__(self, room_dimensions):
        """
        Initializes the validator with the calculated 3D room boundaries.
        :param room_dimensions: Dictionary containing 'min_x', 'max_x', 'min_y', 'max_y', 'min_z', 'max_z'
        """
        self.room_dimensions = room_dimensions
        # Standard ergonomic and traffic flow minimums (in meters)
        self.MIN_TRAFFIC_CLEARANCE = 0.9  # Minimum for main passage paths 
        self.MIN_WALL_DISTANCE = 0.1     # Distance furniture should be from a wall

    def check_clearance_constraint(self, proposed_pos, existing_placements=None):
        """Checks minimum clearance between proposed furniture and other objects/walls."""
        # Simple check against walls
        if (proposed_pos['x'] < self.room_dimensions['min_x'] + self.MIN_WALL_DISTANCE or
            proposed_pos['x'] > self.room_dimensions['max_x'] - self.MIN_WALL_DISTANCE or
            proposed_pos['z'] < self.room_dimensions['min_z'] + self.MIN_WALL_DISTANCE):
            return False, "Failed wall clearance check: too close to boundary."
        
        # In a real system, more complex clearance checks would run here to ensure user flow.
        
        return True, "Clearance passed."

    def check_volume_overlap(self, proposed_pos, proposed_dims, existing_placements=None):
        """Checks if the proposed furniture overlaps with existing 3D geometry."""
        
        # Mock Logic: Simple check to ensure furniture bottom is near the floor (Y=0)
        if abs(proposed_pos['y']) > 0.05:
            return False, "Furniture is floating or clipped through floor."
            
        # In a real system: Collision detection against the room mesh and other virtual assets.[8]
        
        return True, "Volume overlap passed."

    def validate_placement(self, proposed_furniture):
        """Runs all checks on a proposed furniture object."""
        pos = proposed_furniture['position_m']
        dims = proposed_furniture['dimensions_m']
        
        clearance_ok, msg_c = self.check_clearance_constraint(pos)
        if not clearance_ok:
            return False, msg_c

        overlap_ok, msg_v = self.check_volume_overlap(pos, dims)
        if not overlap_ok:
            return False, msg_v
            
        return True, "Placement is geometrically valid."

# --- Example of defining a proposed furniture piece ---
MOCK_ROOM_BOUNDS = {
    'min_x': 0.0, 'max_x': 5.0,  # 5 meters wide (derived from room measurement apps like Hosta.ai )
    'min_y': 0.0, 'max_y': 3.0,  # 3 meters tall
    'min_z': 0.0, 'max_z': 6.0   # 6 meters deep
}

MOCK_PROPOSED_FURNITURE = {
    'sku_id': 'SOFA_SECTIONAL_NAVY_001', # Links to commercial catalog 
    'dimensions_m': {'length': 2.5, 'width': 1.0, 'height': 0.8},
    'position_m': {'x': 2.5, 'y': 0.0, 'z': 4.0}, # Centered, 4m from camera plane
    'rotation_y': 0.0
}