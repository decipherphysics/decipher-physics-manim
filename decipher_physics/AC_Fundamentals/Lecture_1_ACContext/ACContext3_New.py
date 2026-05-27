from manimlib import *
import numpy as np
import math
from manimlib.mobject.three_dimensions import Arrow3D, Cylinder, Line3D, SurfaceMesh, add_surface_grid, SphereNoArtifacts
from manimlib.animation.indication import HazeAround, create_haze_around_mobject
from manimlib.utils.space_ops import get_norm, normalize
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from manimlib.typing import ManimColor


def create_3d_wire_highlight(wire_tubes_group, highlight_color=YELLOW, glow_radius=0.12, num_layers=4, max_opacity=0.5):
    """
    Create a 3D highlight that follows the wire path by creating glow layers around each wire segment.
    
    Parameters:
    -----------
    wire_tubes_group : Group
        Group of Cylinder objects representing the wire
    highlight_color : ManimColor, default=YELLOW
        Color of the highlight
    glow_radius : float, default=0.12
        Additional radius of the glow around each wire segment
    num_layers : int, default=4
        Number of glow layers (more = smoother but slower)
    max_opacity : float, default=0.5
        Maximum opacity of the highlight (0-1)
    
    Returns:
    --------
    Group
        A group of glow layers that can be animated
    """
    highlight_group = Group()
    
    # For each wire segment (Cylinder) in the group
    for wire_segment in wire_tubes_group.submobjects:
        if not isinstance(wire_segment, Cylinder):
            continue
        
        # Get the wire segment's properties
        wire_center = wire_segment.get_center()
        wire_radius = wire_segment.radius
        wire_height = wire_segment.height
        
        # Get the axis/direction of the cylinder
        # Try to get axis from the cylinder, or infer from position
        wire_axis = OUT  # Default
        if hasattr(wire_segment, 'axis'):
            wire_axis = wire_segment.axis
        else:
            # Try to infer from the cylinder's orientation
            # Get two points along the cylinder to determine direction
            try:
                # Use the cylinder's points to determine axis
                points = wire_segment.get_points()
                if len(points) > 1:
                    # Find the direction by looking at the cylinder's structure
                    # Cylinders are typically oriented along their height
                    # We can use the first and last points or center + height direction
                    direction = normalize(points[-1] - points[0])
                    if get_norm(direction) > 0.1:
                        wire_axis = direction
            except:
                pass
        
        # Create multiple glow layers around this segment
        for layer_idx in range(num_layers):
            # Calculate opacity for this layer (fades from center outward)
            t = layer_idx / (num_layers - 1) if num_layers > 1 else 0
            layer_opacity = max_opacity * (1.0 - t * 0.7)  # Fade outward but not completely
            
            # Calculate radius for this layer (increases outward)
            layer_radius = wire_radius + glow_radius * t
            
            # Create a slightly larger cylinder for the glow with same orientation
            glow_cylinder = Cylinder(
                radius=layer_radius,
                height=wire_height,
                axis=wire_axis,
                color=highlight_color,
                resolution=(8, 4)  # Lower resolution for performance
            )
            
            # Position it at the same location as the wire segment
            glow_cylinder.move_to(wire_center)
            
            # Copy the wire segment's rotation matrix to match orientation exactly
            try:
                # Get the rotation matrix from the original
                if hasattr(wire_segment, 'get_rotation_matrix'):
                    rot_matrix = wire_segment.get_rotation_matrix()
                    glow_cylinder.apply_matrix(rot_matrix)
                elif hasattr(wire_segment, 'rotation_matrix'):
                    glow_cylinder.apply_matrix(wire_segment.rotation_matrix)
            except:
                # If we can't copy rotation, the axis parameter should be enough
                pass
            
            glow_cylinder.set_opacity(layer_opacity)
            glow_cylinder.apply_depth_test()
            highlight_group.add(glow_cylinder)
    
    return highlight_group


def create_3d_field_arrow_highlight(field_arrows_group, highlight_color=YELLOW, glow_radius=0.08, num_layers=3, max_opacity=0.4):
    """
    Create a 3D highlight around each magnetic field arrow.
    
    Parameters:
    -----------
    field_arrows_group : Group
        Group of SimpleFieldArrow3D objects
    highlight_color : ManimColor, default=YELLOW
        Color of the highlight
    glow_radius : float, default=0.08
        Additional radius for the glow around arrowheads
    num_layers : int, default=3
        Number of glow layers (more = smoother but slower)
    max_opacity : float, default=0.4
        Maximum opacity of the highlight (0-1)
    
    Returns:
    --------
    Group
        A group of glow layers that can be animated
    """
    highlight_group = Group()
    
    # For each field arrow in the group
    for field_arrow in field_arrows_group.submobjects:
        if not isinstance(field_arrow, SimpleFieldArrow3D):
            continue
        
        # Get arrow properties
        arrow_start = field_arrow.start
        arrow_end = field_arrow.end
        arrow_direction = normalize(arrow_end - arrow_start)
        arrow_length = get_norm(arrow_end - arrow_start)
        
        if arrow_length < 0.001:
            continue
        
        # Highlight the arrowhead (3D cone)
        if hasattr(field_arrow, 'arrowhead_group') and len(field_arrow.arrowhead_group.submobjects) > 0:
            arrowhead_cone = field_arrow.arrowhead_group.submobjects[0] if len(field_arrow.arrowhead_group.submobjects) > 0 else None
            
            if arrowhead_cone is not None:
                # Create glow layers around the arrowhead
                arrow_tip_radius = field_arrow.arrow_tip_radius
                
                for layer_idx in range(num_layers):
                    t = layer_idx / (num_layers - 1) if num_layers > 1 else 0
                    layer_opacity = max_opacity * (1.0 - t * 0.7)
                    layer_radius = arrow_tip_radius + glow_radius * t
                    
                    # Create a slightly larger cone for the glow
                    glow_cone = Arrow3D(
                        start=arrow_end - arrow_direction * field_arrow.arrow_tip_height * 0.5,
                        end=arrow_end,
                        thickness=0.02,
                        height=field_arrow.arrow_tip_height,
                        base_radius=layer_radius,
                        color=highlight_color,
                        resolution=12
                    ).cone
                    
                    glow_cone.move_to(arrow_end)
                    glow_cone.set_opacity(layer_opacity)
                    glow_cone.apply_depth_test()
                    highlight_group.add(glow_cone)
        
        # Highlight the tail (create glow cylinders along the tail path)
        if hasattr(field_arrow, 'tail_segments') and len(field_arrow.tail_segments.submobjects) > 0:
            # Get tail start and end positions
            tail_start = arrow_start
            tail_end = arrow_end - arrow_direction * field_arrow.arrow_tip_height
            
            tail_length = get_norm(tail_end - tail_start)
            if tail_length > 0.001:
                # Create glow cylinders along the tail
                num_tail_glow_segments = 8
                for i in range(num_tail_glow_segments):
                    t_start = i / num_tail_glow_segments
                    t_end = (i + 1) / num_tail_glow_segments
                    
                    segment_start = tail_start + arrow_direction * (tail_length * t_start)
                    segment_end = tail_start + arrow_direction * (tail_length * t_end)
                    segment_center = (segment_start + segment_end) / 2
                    segment_length = get_norm(segment_end - segment_start)
                    
                    # Opacity fades along the tail
                    opacity = max_opacity * (1.0 - t_start * 0.5)
                    
                    # Create a thin glow cylinder for this tail segment
                    glow_cylinder = Cylinder(
                        radius=glow_radius * 0.5,
                        height=segment_length,
                        axis=arrow_direction,
                        color=highlight_color,
                        resolution=(6, 3)
                    )
                    glow_cylinder.move_to(segment_center)
                    glow_cylinder.set_opacity(opacity)
                    glow_cylinder.apply_depth_test()
                    highlight_group.add(glow_cylinder)
    
    return highlight_group


class SimpleFieldArrow3D(Group):
    """
    A 3D arrowhead with 2D faded tail for magnetic field visualization.
    Uses Arrow3D (cone only, no shaft) for the arrowhead and simple faded Line (2D) segments for the tail.
    Always redrawn for smooth animation.
    """
    def __init__(
        self,
        start: np.ndarray,
        end: np.ndarray,
        color = PURPLE_A,
        arrow_tip_height: float = 0.15,
        arrow_tip_radius: float = 0.06,
        tail_stroke_width: float = 2.0,
        num_tail_segments: int = 5,
        **kwargs
    ):
        super().__init__(**kwargs)
        
        self.start = np.array(start)
        self.end = np.array(end)
        self.color = color
        self.arrow_tip_height = arrow_tip_height
        self.arrow_tip_radius = arrow_tip_radius
        self.tail_stroke_width = tail_stroke_width
        self.num_tail_segments = num_tail_segments
        
        # Create arrowhead using Arrow3D (but only show the cone/tip, hide the shaft)
        displacement = self.end - self.start
        distance = get_norm(displacement)
        
        if distance > 0.001:
            # Create Arrow3D and extract only the cone (tip), hide the shaft
            full_arrow = Arrow3D(
                start=self.start,
                end=self.end,
                thickness=0.02,  # Small thickness for shaft (will be hidden)
                height=self.arrow_tip_height,
                base_radius=self.arrow_tip_radius,
                color=self.color,
                resolution=8  # Reduced from 16 for performance
            )
            # Only use the cone (tip), hide the shaft
            self.arrowhead = full_arrow.cone
            full_arrow.shaft.set_opacity(0.0)  # Hide the shaft
            self.arrowhead.apply_depth_test()
            
            # Add a small glow dot at the tip for glow effect
            direction = normalize(displacement)
            glow_dot = GlowDot(
                radius=self.arrow_tip_radius * 0.6,
                color=self.color,
                glow_factor=1.5
            )
            glow_dot.move_to(self.end)
            glow_dot.apply_depth_test()
            glow_dot.set_shading(0, 0, 0)  # Remove black center
            
            # Group arrowhead and glow
            self.arrowhead_group = Group(self.arrowhead, glow_dot)
            
            # Create faded tail (multiple Line 2D segments, fixed in frame)
            self.tail_segments = Group()
            self._create_tail()
            
            self.add(self.arrowhead_group, self.tail_segments)
        else:
            # Zero length - create invisible placeholder
            self.arrowhead_group = Group()
            self.tail_segments = Group()
            self.add(self.arrowhead_group, self.tail_segments)
    
    def _create_tail(self):
        """Create a faded tail from start to just before arrowhead using 2D Line segments."""
        self.tail_segments.remove(*self.tail_segments.submobjects)
        
        displacement = self.end - self.start
        distance = get_norm(displacement)
        
        if distance < 0.001:
            return
        
        direction = normalize(displacement)
        
        # Tail should end just before the arrowhead tip (subtract arrow tip height)
        tail_end = self.end - direction * self.arrow_tip_height
        tail_distance = get_norm(tail_end - self.start)
        
        # Create tail segments with fade effect (2D Lines)
        for i in range(self.num_tail_segments):
            t_start = i / self.num_tail_segments
            t_end = (i + 1) / self.num_tail_segments
            
            segment_start = self.start + direction * (tail_distance * t_start)
            segment_end = self.start + direction * (tail_distance * t_end)
            
            # Opacity gradient from 0 (at base/start) to 1 (at tip/end)
            # Use a power function to make it fade slower (less steep)
            # t_end ** 0.5 gives a slower fade (sqrt curve)
            opacity = t_end ** 0.5
            
            segment = Line(
                start=segment_start,
                end=segment_end,
                color=self.color,
                stroke_width=self.tail_stroke_width
            )
            # Don't fix in frame - let it respect 3D depth so it can be behind the iron core
            # segment.fix_in_frame()
            segment.apply_depth_test()
            segment.set_opacity(opacity)
            self.tail_segments.add(segment)
    
    def update_arrow(self, start: np.ndarray, end: np.ndarray):
        """Update arrow position and recreate components."""
        self.start = np.array(start)
        self.end = np.array(end)
        
        # Remove old components
        self.remove(self.arrowhead_group, self.tail_segments)
        
        displacement = self.end - self.start
        distance = get_norm(displacement)
        
        if distance > 0.001:
            # Recreate Arrow3D and extract only the cone (tip), hide the shaft
            full_arrow = Arrow3D(
                start=self.start,
                end=self.end,
                thickness=0.02,  # Small thickness for shaft (will be hidden)
                height=self.arrow_tip_height,
                base_radius=self.arrow_tip_radius,
                color=self.color,
                resolution=8  # Reduced from 16 for performance
            )
            # Only use the cone (tip), hide the shaft
            self.arrowhead = full_arrow.cone
            full_arrow.shaft.set_opacity(0.0)  # Hide the shaft
            self.arrowhead.apply_depth_test()
            
            # Add a small glow dot at the tip for glow effect
            direction = normalize(displacement)
            glow_dot = GlowDot(
                radius=self.arrow_tip_radius * 0.6,
                color=self.color,
                glow_factor=1.5
            )
            glow_dot.move_to(self.end)
            glow_dot.apply_depth_test()
            glow_dot.set_shading(0, 0, 0)  # Remove black center
            
            # Group arrowhead and glow
            self.arrowhead_group = Group(self.arrowhead, glow_dot)
            
            # Recreate tail
            self.tail_segments = Group()
            self._create_tail()
            
            self.add(self.arrowhead_group, self.tail_segments)
        else:
            # Zero length - invisible
            self.arrowhead_group = Group()
            self.tail_segments = Group()
            self.add(self.arrowhead_group, self.tail_segments)
    
    def set_opacity(self, opacity: float, recurse: bool = True):
        """Set opacity for entire arrow."""
        if hasattr(self, 'arrowhead_group') and len(self.arrowhead_group.submobjects) > 0:
            self.arrowhead_group.set_opacity(opacity, recurse=recurse)
        # For tail segments, preserve the gradient (0 to 1) while scaling by overall opacity
        # Each segment's base opacity is its position in the gradient (t_end ** 0.5)
        for i, segment in enumerate(self.tail_segments):
            t_end = (i + 1) / self.num_tail_segments  # Position in gradient (0 to 1)
            # Use same power function as in _create_tail for consistency
            gradient_opacity = t_end ** 0.5
            # Scale the gradient opacity by overall opacity
            segment.set_opacity(gradient_opacity * opacity, recurse=recurse)
        return self
    
    def apply_depth_test(self):
        """Apply depth test to 3D arrowhead and tail segments."""
        if hasattr(self, 'arrowhead_group') and len(self.arrowhead_group.submobjects) > 0:
            self.arrowhead_group.apply_depth_test()
        # Tail segments also respect depth (not fixed in frame) so they can be behind the iron core
        for segment in self.tail_segments:
            segment.apply_depth_test()
        return self


# Now we need to copy the entire ACContext3 class from ACContext.py
# and update the magnetic field section to use SimpleFieldArrow3D
# This will be done by reading the original file and replacing the magnetic field section

# For now, let's create a script that will do this automatically
# The key changes are:
# 1. Replace FieldArrow3D with SimpleFieldArrow3D
# 2. Update the updater to always recreate arrows (smooth animation)
# 3. Ensure opacity smoothly transitions to zero as field approaches zero



class ACContext3(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_1_ACContext/audio/ACContext3.mp3')

        # Color definitions
        vibrant_red = "#E63946"
        orange_color = "#FF8C42"
        copper_color = "#B87333"
        electron_color = BLUE_C
        
        # === TRANSFORMER SETUP (from ACContext1NEW) ===
        transformer_center = np.array([0, 0, 0])
        frame_size = 4.0
        frame_thickness = 1
        frame_depth = 1.0
        inner_hole_size = 1.5
        iron_core_color = "#1A1A1A"
        
        # Create iron core bars
        left_bar = Prism(
            width=frame_thickness,
            height=frame_size,
            depth=frame_depth,
            color=iron_core_color
        )
        left_bar.move_to(transformer_center + LEFT * (frame_size/2 - frame_thickness/2))
        left_bar.set_opacity(1.0)
        
        right_bar = Prism(
            width=frame_thickness,
            height=frame_size,
            depth=frame_depth,
            color=iron_core_color
        )
        right_bar.move_to(transformer_center + RIGHT * (frame_size/2 - frame_thickness/2))
        right_bar.set_opacity(1.0)
        
        top_bar = Prism(
            width=frame_size - 2*frame_thickness,
            height=frame_thickness,
            depth=frame_depth,
            color=iron_core_color
        )
        top_bar.move_to(transformer_center + UP * (frame_size/2 - frame_thickness/2))
        top_bar.set_opacity(1.0)
        
        bottom_bar = Prism(
            width=frame_size - 2*frame_thickness,
            height=frame_thickness,
            depth=frame_depth,
            color=iron_core_color
        )
        bottom_bar.move_to(transformer_center + DOWN * (frame_size/2 - frame_thickness/2))
        bottom_bar.set_opacity(1.0)
        
        iron_core = Group(left_bar, right_bar, top_bar, bottom_bar)
        iron_core.set_shading(reflectiveness=0.2, gloss=0.1, shadow=0.2)
        iron_core.set_opacity(1.0)
        
        # Create mesh grid for iron core
        from manimlib.mobject.types.surface import ParametricSurface
        
        core_mesh = Group()
        mesh_color = BLACK
        mesh_opacity = 0.6
        mesh_resolution = (8, 8)
        
        bars = [left_bar, right_bar, top_bar, bottom_bar]
        bar_positions = [
            transformer_center + LEFT * (frame_size/2 - frame_thickness/2),
            transformer_center + RIGHT * (frame_size/2 - frame_thickness/2),
            transformer_center + UP * (frame_size/2 - frame_thickness/2),
            transformer_center + DOWN * (frame_size/2 - frame_thickness/2)
        ]
        bar_dimensions = [
            (frame_thickness, frame_size, frame_depth),
            (frame_thickness, frame_size, frame_depth),
            (frame_size - 2*frame_thickness, frame_thickness, frame_depth),
            (frame_size - 2*frame_thickness, frame_thickness, frame_depth)
        ]
        
        for bar, pos, (w, h, d) in zip(bars, bar_positions, bar_dimensions):
            def front_face_func(u, v, width=w, height=h, depth=d):
                return np.array([
                    -width/2 + u * width,
                    -height/2 + v * height,
                    -depth/2
                ])
            front_face = ParametricSurface(
                uv_func=lambda u, v: front_face_func(u, v, w, h, d),
                u_range=(0, 1),
                v_range=(0, 1),
                resolution=mesh_resolution,
                color=iron_core_color
            )
            front_face.move_to(pos + OUT * d/2)
            front_face.set_opacity(0.3)
            mesh_front = add_surface_grid(
                front_face,
                grid_resolution=mesh_resolution,
                grid_color=mesh_color,
                grid_opacity=mesh_opacity,
                grid_stroke_width=0.8
            )
            core_mesh.add(mesh_front)
            
            def back_face_func(u, v, width=w, height=h, depth=d):
                return np.array([
                    -width/2 + u * width,
                    -height/2 + v * height,
                    depth/2
                ])
            back_face = ParametricSurface(
                uv_func=lambda u, v: back_face_func(u, v, w, h, d),
                u_range=(0, 1),
                v_range=(0, 1),
                resolution=mesh_resolution,
                color=iron_core_color
            )
            back_face.move_to(pos + IN * d/2)
            back_face.set_opacity(0.3)
            mesh_back = add_surface_grid(
                back_face,
                grid_resolution=mesh_resolution,
                grid_color=mesh_color,
                grid_opacity=mesh_opacity,
                grid_stroke_width=0.8
            )
            core_mesh.add(mesh_back)
        
        # Coil parameters
        num_coil_turns_left = 4
        num_coil_turns_right = 8
        coil_scale = 0.2
        coil_winding_height = frame_size * 0.3
        coil_winding_start_y = transformer_center[1] - coil_winding_height/2
        coil_opacity = 0.5
        wire_tube_radius = 0.01
        wire_tube_color = WHITE
        
        # Create spiral wire function
        def create_spiral_wire(side='left', num_turns=None):
            spiral_group = Group()
            if side == 'left':
                pillar_x = transformer_center[0] - frame_size/2 + frame_thickness/2
                if num_turns is None:
                    num_turns = num_coil_turns_left
            else:
                pillar_x = transformer_center[0] + frame_size/2 - frame_thickness/2
                if num_turns is None:
                    num_turns = num_coil_turns_right
            
            z_center = transformer_center[2]
            spiral_radius = (frame_thickness/2 + wire_tube_radius) * 1.4
            num_spiral_segments = 300  # Reduced from 1000 for memory optimization
            extension_length = 0.75
            
            y_bottom = coil_winding_start_y
            y_top = coil_winding_start_y + coil_winding_height
            total_height = y_top - y_bottom
            
            def get_spiral_point_local(t):
                y = y_bottom + t * total_height
                angle_offset = PI if side == 'left' else 0
                angle = angle_offset + num_turns * 2 * PI * t
                x = pillar_x + spiral_radius * np.cos(angle)
                z = z_center + spiral_radius * np.sin(angle)
                return np.array([x, y, z])
            
            overlap_factor = 1.2
            for i in range(num_spiral_segments):
                t = i / (num_spiral_segments - 1)
                if i < num_spiral_segments - 1:
                    t_next = (i + 1) / (num_spiral_segments - 1)
                    start_point = get_spiral_point_local(t)
                    end_point = get_spiral_point_local(t_next)
                    direction = end_point - start_point
                    length = np.linalg.norm(direction)
                    if length > 0:
                        direction = direction / length
                        extended_length = length * overlap_factor
                        segment = Cylinder(
                            radius=wire_tube_radius,
                            height=extended_length,
                            axis=direction,
                            color=wire_tube_color,
                            resolution=(8, 4)  # Reduced from (16, 8) for memory optimization
                        )
                        segment.move_to(start_point + direction * extended_length/2)
                        segment.set_opacity(coil_opacity)
                        spiral_group.add(segment)
            
            # Add extensions
            top_extension_start = get_spiral_point_local(1.0)
            extension_dir_top = LEFT.copy() if side == 'left' else RIGHT.copy()
            top_extension_end = top_extension_start + extension_dir_top * extension_length
            top_extension = Cylinder(
                radius=wire_tube_radius,
                height=extension_length,
                axis=extension_dir_top,
                color=wire_tube_color,
                resolution=(8, 4)  # Reduced from (16, 8) for memory optimization
            )
            top_extension.move_to((top_extension_start + top_extension_end) / 2)
            top_extension.set_opacity(coil_opacity)
            spiral_group.add(top_extension)
            
            bottom_extension_start = get_spiral_point_local(0.0)
            extension_dir_bottom = LEFT.copy() if side == 'left' else RIGHT.copy()
            bottom_extension_end = bottom_extension_start + extension_dir_bottom * extension_length
            bottom_extension = Cylinder(
                radius=wire_tube_radius,
                height=extension_length,
                axis=extension_dir_bottom,
                color=wire_tube_color,
                resolution=(8, 4)  # Reduced from (16, 8) for memory optimization
            )
            bottom_extension.move_to((bottom_extension_start + bottom_extension_end) / 2)
            bottom_extension.set_opacity(coil_opacity)
            spiral_group.add(bottom_extension)
            
            return spiral_group
        
        primary_wire_tubes = create_spiral_wire('left')
        secondary_wire_tubes = create_spiral_wire('right')
        # Make coil wires visible
        primary_wire_tubes.set_opacity(1.0)
        secondary_wire_tubes.set_opacity(1.0)
        
        # Define extension_length for use in get_spiral_point and elsewhere
        extension_length = 0.75
        
        # Function to get point along spiral path
        def get_spiral_point(t, side='left'):
            if side == 'left':
                pillar_x = transformer_center[0] - frame_size/2 + frame_thickness/2
            else:
                pillar_x = transformer_center[0] + frame_size/2 - frame_thickness/2
            
            z_center = transformer_center[2]
            spiral_radius = (frame_thickness/2 + wire_tube_radius) * 1.4
            y_bottom = coil_winding_start_y
            y_top = coil_winding_start_y + coil_winding_height
            
            if t < 0.1:
                extension_t = t / 0.1
                angle_offset = PI if side == 'left' else 0
                bottom_spiral_start = np.array([
                    pillar_x + spiral_radius * np.cos(angle_offset),
                    y_bottom,
                    z_center + spiral_radius * np.sin(angle_offset)
                ])
                extension_dir_bottom = LEFT.copy() if side == 'left' else RIGHT.copy()
                extension_end = bottom_spiral_start + extension_dir_bottom * extension_length
                return extension_end + (bottom_spiral_start - extension_end) * extension_t
            elif t > 0.9:
                extension_t = (t - 0.9) / 0.1
                angle_offset = PI if side == 'left' else 0
                num_turns = num_coil_turns_left if side == 'left' else num_coil_turns_right
                top_angle = angle_offset + num_turns * 2 * PI
                top_spiral_end = np.array([
                    pillar_x + spiral_radius * np.cos(top_angle),
                    y_top,
                    z_center + spiral_radius * np.sin(top_angle)
                ])
                extension_dir_top = LEFT.copy() if side == 'left' else RIGHT.copy()
                extension_end = top_spiral_end + extension_dir_top * extension_length
                return top_spiral_end + (extension_end - top_spiral_end) * extension_t
            else:
                spiral_t = (t - 0.1) / 0.8
                y = y_bottom + spiral_t * (y_top - y_bottom)
                angle_offset = PI if side == 'left' else 0
                num_turns = num_coil_turns_left if side == 'left' else num_coil_turns_right
                angle = angle_offset + num_turns * 2 * PI * spiral_t
                x = pillar_x + spiral_radius * np.cos(angle)
                z = z_center + spiral_radius * np.sin(angle)
                return np.array([x, y, z])
        
        # === WIRE CONNECTIONS (LEFT SIDE - SIMPLE LOOP) ===
        # Get extension endpoints
        left_top_extension_start = get_spiral_point(1.0, 'left')
        extension_dir_top = LEFT.copy()
        left_top_extension_end = left_top_extension_start + extension_dir_top * extension_length
        
        left_bottom_extension_start = get_spiral_point(0.0, 'left')
        extension_dir_bottom = LEFT.copy()
        left_bottom_extension_end = left_bottom_extension_start + extension_dir_bottom * extension_length
        
        # Simple loop: top wire goes left, bottom wire goes left, vertical wire connects them
        wire_left_distance = 1.5  # Distance to go left from extensions
        
        # Switch position (needed for wire line gap calculation)
        switch_wire_position = left_top_extension_end + LEFT * (wire_left_distance * 0.2)
        switch_sphere_radius = 0.05
        switch_rod_length = 0.6
        switch_sphere1_pos = switch_wire_position
        switch_sphere2_pos = switch_wire_position + LEFT * switch_rod_length
        
        # Top extension end -> left (horizontal wire)
        wire_left_top = Line3D(
            start=left_top_extension_end,
            end=left_top_extension_end + LEFT * wire_left_distance,
            color=WHITE,
            width=0.025  # Same width as visible wire lines
        )
        wire_left_top.fix_in_frame()
        wire_left_top.set_opacity(1.0)  # Visible
        
        # Bottom extension end -> left (horizontal wire)
        wire_left_bottom = Line3D(
            start=left_bottom_extension_end,
            end=left_bottom_extension_end + LEFT * wire_left_distance,
            color=WHITE,
            width=0.025  # Same width as visible wire lines
        )
        wire_left_bottom.fix_in_frame()
        wire_left_bottom.set_opacity(1.0)  # Visible
        
        # Vertical wire connecting the two horizontal wires
        wire_vertical_left = Line3D(
            start=left_top_extension_end + LEFT * wire_left_distance,
            end=left_bottom_extension_end + LEFT * wire_left_distance,
            color=WHITE,
            width=0.025  # Same width as visible wire lines
        )
        wire_vertical_left.fix_in_frame()
        wire_vertical_left.set_opacity(1.0)  # Visible
        
        # === SWITCH SETUP ===
        # Switch position: on the top left wire (horizontal wire going left from coil)
        # Position it about 20% along the top left wire (going LEFT from extension end)
        switch_wire_position = left_top_extension_end + LEFT * (wire_left_distance * 0.2)
        
        # Switch: two small spheres with a cylinder rod between them
        switch_sphere_radius = 0.05
        switch_rod_length = 0.6
        switch_rod_radius = 0.03
        
        # First sphere (fixed, on the wire)
        switch_sphere1 = SphereNoArtifacts(radius=switch_sphere_radius, color=WHITE)
        switch_sphere1.move_to(switch_wire_position)
        
        # Second sphere (moves with rod)
        switch_sphere2_pos = switch_wire_position + LEFT * switch_rod_length
        switch_sphere2 = SphereNoArtifacts(radius=switch_sphere_radius, color=WHITE)
        switch_sphere2.move_to(switch_sphere2_pos)
        
        # Cylinder rod between spheres
        switch_rod = Cylinder(radius=switch_rod_radius, height=switch_rod_length, axis=LEFT)
        switch_rod.move_to(switch_wire_position + LEFT * (switch_rod_length / 2))
        switch_rod.set_color(WHITE)
        
        # Switch state tracker
        switch_is_closed = ValueTracker(0)  # 0 = open, 1 = closed
        
        # Initial position: open (rod rotated away from wire)
        switch_rod.rotate(-45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center())
        switch_sphere2.rotate(-45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center())
        
        switch_group = Group(switch_sphere1, switch_sphere2, switch_rod)
        
        # === BATTERY SETUP ===
        # Battery position: on the vertical wire (midpoint of vertical wire)
        battery_position = (left_top_extension_end + left_bottom_extension_end) / 2 + LEFT * 1.6
        
        # Create battery symbol (scaled up)
        battery_scale = 1.1  # Increased from 0.8
        battery_line1 = Line(
            start=np.array([-0.25 * battery_scale, -0.25 * battery_scale, 0]),
            end=np.array([0.25 * battery_scale, -0.25 * battery_scale, 0]),
            stroke_width=3,
            color=WHITE
        )
        battery_line2 = Line(
            start=np.array([-0.4 * battery_scale, -0.1 * battery_scale, 0]),
            end=np.array([0.4 * battery_scale, -0.1 * battery_scale, 0]),
            stroke_width=3,
            color=WHITE
        )
        battery_line3 = Line(
            start=np.array([-0.25 * battery_scale, 0.1 * battery_scale, 0]),
            end=np.array([0.25 * battery_scale, 0.1 * battery_scale, 0]),
            stroke_width=3,
            color=WHITE
        )
        battery_line4 = Line(
            start=np.array([-0.4 * battery_scale, 0.25 * battery_scale, 0]),
            end=np.array([0.4 * battery_scale, 0.25 * battery_scale, 0]),
            stroke_width=3,
            color=WHITE
        )
        battery_connecting_line = Line(
            start=np.array([0, -0.1 * battery_scale, 0]),
            end=np.array([0, 0.1 * battery_scale, 0]),
            stroke_width=2,
            color=WHITE
        )
        
        # Add + and - signs
        battery_plus = Tex("+", font_size=26, color=WHITE).set_color(RED_A)
        battery_plus.next_to(battery_line4,UP,buff=0.1).shift(LEFT*0.55)
        battery_plus.fix_in_frame()
        
        battery_minus = Tex("-", font_size=26, color=WHITE).set_color(BLUE_C)
        battery_minus.next_to(battery_line1,DOWN,buff=0.1).shift(LEFT*0.55)
        battery_minus.fix_in_frame()
        
        battery = VGroup(battery_line1, battery_line2, battery_line3, battery_line4, battery_connecting_line, battery_plus, battery_minus)
        battery.move_to(battery_position)
        battery.fix_in_frame()
        
        all_wires_left = Group(wire_left_top, wire_left_bottom, wire_vertical_left)
        
        # === ELECTRON PATH AROUND LOOP ===
        # Simple loop: top extension -> left wire (with switch) -> vertical wire (down) -> bottom left wire (right) -> bottom extension -> coil (t: 0.0 to 1.0) -> back to top extension
        num_electrons = 35
        electron_radius = 0.12  # Increased from 0.08 to eliminate black gaps
        
        primary_electrons = Group()
        primary_electron_positions = []
        primary_trails = Group()
        
        # Calculate wire endpoints for path
        left_top_wire_end = left_top_extension_end + LEFT * wire_left_distance
        left_bottom_wire_end = left_bottom_extension_end + LEFT * wire_left_distance
        
        # Switch position on top left wire (use the actual switch position from switch setup)
        # switch_wire_position is already defined above at line 7948
        
        # Electron path parameterization - complete loop including extensions
        # The parameter t goes from 0.0 to 1.0, representing one complete loop
        # 
        # PATH BREAKDOWN:
        # Segment 1 (t: 0.00-0.05): Coil top → Top extension end (extension wire from coil)
        # Segment 2 (t: 0.05-0.12): Top extension end → First switch sphere (wire before switch)
        # Segment 3 (t: 0.12-0.20): Second switch sphere → Top wire end (wire after switch, gap between spheres)
        # Segment 4 (t: 0.20-0.30): Top wire end → Bottom wire end (vertical wire down)
        # Segment 5 (t: 0.30-0.40): Bottom wire end → Bottom extension end (wire back toward coil)
        # Segment 6 (t: 0.40-0.45): Bottom extension end → Coil bottom (extension wire to coil)
        # Segment 7 (t: 0.45-1.00): Coil bottom → Coil top (spiral through the coil)
        
        # Switch positions
        switch_sphere1_pos = switch_wire_position  # First sphere (fixed)
        switch_sphere2_pos = switch_wire_position + LEFT * switch_rod_length  # Second sphere (moves with rod)
        
        # ========================================================================
        # PRIMARY ELECTRON PATH FUNCTION (LEFT SIDE)
        # ========================================================================
        # This function defines the 3D path that electrons follow on the left (primary) side.
        # The path parameter t goes from 0.0 to 1.0, representing a complete loop.
        # 
        # PATH STRUCTURE:
        #   t=0.00-0.05:   Coil top (spiral t=0.9) → Top extension start (spiral t=1.0)
        #   t=0.05-0.12:   Extension start → Switch sphere 1 edge
        #   t=0.12-0.20:   Switch sphere 2 edge → Top wire end (gap between spheres when switch is open)
        #   t=0.20-0.30:   Top wire end → Bottom wire end (vertical wire)
        #   t=0.30-0.40:   Bottom wire end → Bottom extension end
        #   t=0.40-0.45:   Bottom extension end → Coil bottom (spiral t=0.0)
        #   t=0.45-1.00:   Coil bottom (spiral t=0.0) → Coil top (spiral t=0.9) (spiral through coil)
        #
        # TO CUSTOMIZE THIS PATH:
        #   1. Adjust the t boundaries (0.05, 0.12, 0.20, etc.) to change segment lengths
        #   2. Modify the start/end points for each segment
        #   3. Ensure segments connect: end of segment N should match start of segment N+1
        #   4. The path should form a complete loop: end of last segment (t=1.0) should connect to start (t=0.0)
        # ========================================================================
        def get_electron_path_point(t):
            # Segment 1: Coil top (t=0.9) → Extension end (t=1.0) → Extension start (left_top_extension_start)
            # This covers the extension wire from the coil top all the way to where the main wire begins
            if t < 0.05:
                t_local = t / 0.05  # 0.0 to 1.0 within this segment (5% of path for smooth transition)
                # Start at the actual coil top (where spiral ends, t=0.9 in spiral function)
                coil_top = get_spiral_point(0.9, 'left')  # This is the actual end of the spiral (before top extension)
                # End at the extension start (which is actually the extension end point, where main wire begins)
                end = left_top_extension_start  # This is get_spiral_point(1.0, 'left'), the extension end
                return coil_top + (end - coil_top) * t_local
            
            # Segment 2: Extension start → First switch sphere edge (continuous straight wire, NO GAP)
            # This goes continuously from extension start (left_top_extension_start) all the way to the rightmost switch sphere
            elif t < 0.12:
                t_local = (t - 0.05) / 0.07  # 0.0 to 1.0 within this segment (0.05 to 0.12 = 0.07 duration)
                start = left_top_extension_start  # Start at extension start (connects to Segment 1)
                end = switch_sphere1_pos - LEFT * switch_sphere_radius  # Edge of first sphere (rightmost, closest to extension end)
                return start + (end - start) * t_local
            
            # Segment 3: Second switch sphere edge → Top wire end (wire after switch, gap is between first and second spheres)
            elif t < 0.20:
                t_local = (t - 0.12) / 0.08  # 0.0 to 1.0 within this segment
                # After the gap, continue from the second sphere edge (leftmost sphere, further from extension)
                start = switch_sphere2_pos + LEFT * switch_sphere_radius  # Edge of second sphere (after gap)
                end = left_top_wire_end
                return start + (end - start) * t_local
            
            # Segment 4: Top wire end → Bottom wire end (vertical wire)
            elif t < 0.30:
                t_local = (t - 0.20) / 0.10  # 0.0 to 1.0 within this segment
                start = left_top_wire_end
                end = left_bottom_wire_end
                return start + (end - start) * t_local
            
            # Segment 5: Bottom wire end → Bottom extension end
            elif t < 0.40:
                t_local = (t - 0.30) / 0.10  # 0.0 to 1.0 within this segment
                start = left_bottom_wire_end
                end = left_bottom_extension_end
                return start + (end - start) * t_local
            
            # Segment 6: Bottom extension end → Coil bottom (extension wire to coil)
            elif t < 0.45:
                t_local = (t - 0.40) / 0.05  # 0.0 to 1.0 within this segment
                start = left_bottom_extension_end
                end = left_bottom_extension_start  # Coil bottom
                return start + (end - start) * t_local
            
            # Segment 7: Coil bottom → Coil top (spiral through coil, ends at t=0.9 to connect to Segment 1)
            else:
                t_local = (t - 0.45) / 0.55  # 0.0 to 1.0 within this segment
                # Map to coil spiral from 0.0 to 0.9 (the full spiral part, starting from coil bottom)
                # t=0.0 is where the spiral starts (at coil bottom, connects to Segment 6)
                # t=0.9 is where the spiral ends (before top extension, connects to Segment 1)
                coil_t = 0.0 + t_local * 0.9  # Maps to 0.0 to 0.9 (the full spiral part)
                return get_spiral_point(coil_t, 'left')
        
        # Use minimal buffer zone to allow full path coverage (including coil top to upper wire)
        buffer_zone = 0.001  # Very small to allow full path coverage
        t_min = buffer_zone
        t_max = 1.0 - buffer_zone
        
        for i in range(num_electrons):
            if num_electrons > 1:
                # Distribute evenly from t_min to t_max
                t = t_min + (i / (num_electrons - 1)) * (t_max - t_min)
            else:
                t = 0.5
            
            electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=8.0)  # Increased from 5.0 to eliminate black gaps
            electron.move_to(get_electron_path_point(t))
            electron.apply_depth_test()
            electron.set_shading(0, 0, 0)  # Remove black center/shading to eliminate gaps
            primary_electrons.add(electron)
            primary_electron_positions.append({'t': t})
            
            # Create trail with initial width matching electron radius to eliminate gap
            # stroke_width starts at electron_radius*2 to overlap with glowdot, fades to 6
            trail = TracingTail(
                electron,
                time_traced=0.3,  # Reduced from 0.5 for performance
                stroke_width=(electron_radius * 2, 6),  # Start at 2*radius to overlap with glowdot
                stroke_opacity=(0, 1),
                stroke_color=electron_color
            )
            trail.apply_depth_test()
            primary_trails.add(trail)
        
        # Time tracker and switch state
        circuit_time_tracker = ValueTracker(0)
        dc_speed = 0.15  # Speed of DC current flow
        
        # Track the current position of each electron (starts at base position)
        current_primary_electron_positions = [pos_info['t'] for pos_info in primary_electron_positions]
        # Track the position at the start of each movement cycle (to prevent jumping)
        primary_movement_start_positions = current_primary_electron_positions.copy()
        previous_primary_switch_state = [switch_is_closed.get_value()]
        
        # Electron updater (only moves when switch is closed)
        def update_primary_electrons(mob, dt):
            current_switch_state = switch_is_closed.get_value()
            switch_changed = (current_switch_state != previous_primary_switch_state[0])
            previous_primary_switch_state[0] = current_switch_state
            
            if current_switch_state == 0:
                # Switch open: no movement, but keep positions
                return
            
            # When switch closes, save current positions as starting point
            if switch_changed and current_switch_state == 1:
                primary_movement_start_positions[:] = current_primary_electron_positions[:]
                circuit_time_tracker.set_value(0)
            
            circuit_time_tracker.increment_value(dt)
            t = circuit_time_tracker.get_value()
            
            for i, electron in enumerate(mob):
                # Start from the position at the beginning of this movement cycle
                t_start = primary_movement_start_positions[i]
                t_current = (t_start + dc_speed * t) % 1.0
                t_current = np.clip(t_current, t_min, t_max)
                
                # Update current position
                current_primary_electron_positions[i] = t_current
                
                new_pos = get_electron_path_point(t_current)
                electron.move_to(new_pos)
        
        primary_electrons.add_updater(update_primary_electrons)
        
        # === RIGHT SIDE: SQUARE LOOP WITH METER ===
        # === WIRE CONNECTIONS (RIGHT SIDE - SIMPLE LOOP, MIRRORED) ===
        right_top_extension_start = get_spiral_point(1.0, 'right')
        extension_dir_top_right = RIGHT.copy()
        right_top_extension_end = right_top_extension_start + extension_dir_top_right * extension_length
        
        right_bottom_extension_start = get_spiral_point(0.0, 'right')
        extension_dir_bottom_right = RIGHT.copy()
        right_bottom_extension_end = right_bottom_extension_start + extension_dir_bottom_right * extension_length
        
        # Simple loop: top wire goes right, bottom wire goes right, vertical wire connects them
        wire_right_distance = 1.5  # Distance to go right from extensions (same as left side)
        
        # Top extension end -> right (horizontal wire)
        right_loop_top = Line3D(
            start=right_top_extension_end,
            end=right_top_extension_end + RIGHT * wire_right_distance,
            color=WHITE,
            width=0.025  # Same width as visible wire lines
        )
        right_loop_top.fix_in_frame()
        right_loop_top.set_opacity(1.0)  # Visible
        
        # Bottom extension end -> right (horizontal wire)
        right_loop_bottom = Line3D(
            start=right_bottom_extension_end,
            end=right_bottom_extension_end + RIGHT * wire_right_distance,
            color=WHITE,
            width=0.025  # Same width as visible wire lines
        )
        right_loop_bottom.fix_in_frame()
        right_loop_bottom.set_opacity(1.0)  # Visible
        
        # Vertical wire connecting the two horizontal wires
        right_loop_vertical = Line3D(
            start=right_top_extension_end + RIGHT * wire_right_distance,
            end=right_bottom_extension_end + RIGHT * wire_right_distance,
            color=WHITE,
            width=0.025  # Same width as visible wire lines
        )
        right_loop_vertical.fix_in_frame()
        right_loop_vertical.set_opacity(1.0)  # Visible
        
        right_loop = Group(right_loop_top, right_loop_bottom, right_loop_vertical)
        
        # === SECONDARY ELECTRONS (RIGHT COIL - MIRRORED PATH) ===
        secondary_electrons = Group()
        secondary_electron_positions = []
        secondary_trails = Group()
        
        # Calculate wire endpoints for right coil path (mirrored)
        right_top_wire_end = right_top_extension_end + RIGHT * wire_right_distance
        right_bottom_wire_end = right_bottom_extension_end + RIGHT * wire_right_distance
        
        # Electron path for right coil - complete loop including extensions
        # t = 0.0 to 0.05: coil top (1.0) -> top extension end (extension segment)
        # t = 0.05 to 0.15: top extension end -> top right wire (right)
        # t = 0.15 to 0.25: top right wire -> vertical wire (down)
        # t = 0.25 to 0.35: vertical wire -> bottom right wire (left)
        # t = 0.35 to 0.40: bottom right wire -> bottom extension end
        # t = 0.40 to 0.45: bottom extension end -> coil bottom (0.0) (extension segment)
        # t = 0.45 to 1.0: coil spiral (0.0 to 1.0, going up) -> back to coil top
        
        # ========================================================================
        # SECONDARY ELECTRON PATH FUNCTION (RIGHT SIDE)
        # ========================================================================
        # This function defines the 3D path that electrons follow on the right (secondary) side.
        # The path parameter t goes from 0.0 to 1.0, representing a complete loop.
        #
        # PATH STRUCTURE:
        #   t=0.00-0.05:   Coil top (spiral t=0.9) → Extension start (spiral t=1.0)
        #   t=0.05-0.10:   Extension start → Extension end (extension wire itself)
        #   t=0.10-0.20:   Extension end → Top right wire end
        #   t=0.20-0.30:   Top right wire end → Bottom right wire end (vertical wire)
        #   t=0.30-0.40:   Bottom right wire end → Bottom extension end
        #   t=0.40-0.45:   Bottom extension end → Coil bottom (spiral t=0.0)
        #   t=0.45-1.00:   Coil bottom (spiral t=0.0) → Coil top (spiral t=0.9) (spiral through coil)
        #
        # TO CUSTOMIZE THIS PATH:
        #   1. Adjust the t boundaries (0.05, 0.15, 0.25, etc.) to change segment lengths
        #   2. Modify the start/end points for each segment
        #   3. Ensure segments connect: end of segment N should match start of segment N+1
        #   4. The path should form a complete loop: end of last segment (t=1.0) should connect to start (t=0.0)
        # ========================================================================
        def get_secondary_electron_path_point(t):
            if t < 0.05:
                # Segment 1: Coil top (t=0.9) → Extension start (right_top_extension_start)
                # This covers from the coil top to where the extension wire starts
                t_local = t / 0.05  # 0.0 to 1.0 within this segment (5% of path for smooth transition)
                # Start at the actual coil top (where spiral ends, t=0.9 in spiral function)
                coil_top = get_spiral_point(0.9, 'right')  # This is the actual end of the spiral (before top extension)
                # End at the extension start (where extension wire begins at the coil)
                end = right_top_extension_start  # This is get_spiral_point(1.0, 'right'), where extension wire starts
                return coil_top + (end - coil_top) * t_local
            elif t < 0.10:
                # Segment 1b: Extension start → Extension end (the extension wire itself)
                # This covers the extension wire from coil to main wire
                t_local = (t - 0.05) / 0.05  # 0.0 to 1.0 within this segment
                start = right_top_extension_start  # Extension wire start (at coil)
                end = right_top_extension_end  # Extension wire end (where main wire begins)
                return start + (end - start) * t_local
            elif t < 0.20:
                # Segment 2: Top extension end -> top right wire (going right)
                t_local = (t - 0.10) / 0.10
                start = right_top_extension_end  # Start at extension end (connects to Segment 1b)
                end = right_top_wire_end
                return start + (end - start) * t_local
            elif t < 0.30:
                # Segment 3: Top right wire -> vertical wire (going down)
                t_local = (t - 0.20) / 0.10
                start = right_top_wire_end  # Start at top wire end (connects to Segment 2)
                end = right_bottom_wire_end
                return start + (end - start) * t_local
            elif t < 0.40:
                # Segment 4: Vertical wire -> bottom right wire (going left)
                t_local = (t - 0.30) / 0.10
                start = right_bottom_wire_end  # Start at bottom wire end (connects to Segment 3)
                end = right_bottom_extension_end
                return start + (end - start) * t_local
            elif t < 0.45:
                # Segment 5: Bottom extension end → Coil bottom (extension wire to coil)
                t_local = (t - 0.40) / 0.05  # 0.0 to 1.0 within this segment
                start = right_bottom_extension_end  # Start at extension end (connects to Segment 4)
                end = right_bottom_extension_start  # Coil bottom
                return start + (end - start) * t_local
            else:
                # Segment 6: Coil bottom → Coil top (spiral through coil, ends at t=0.9 to connect to Segment 1)
                t_local = (t - 0.45) / 0.55  # 0.0 to 1.0 within this segment
                # Map to coil spiral from 0.0 to 0.9 (the full spiral part, starting from coil bottom)
                # t=0.0 is where the spiral starts (at coil bottom, connects to Segment 5)
                # t=0.9 is where the spiral ends (before top extension, connects to Segment 1)
                coil_t = 0.0 + t_local * 0.9  # Maps to 0.0 to 0.9 (the full spiral part)
                return get_spiral_point(coil_t, 'right')
        
        # Create secondary electrons along the path
        for i in range(num_electrons):
            if num_electrons > 1:
                t = t_min + (i / (num_electrons - 1)) * (t_max - t_min)
            else:
                t = 0.5
            
            electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=8.0)  # Increased from 5.0 to eliminate black gaps
            electron.move_to(get_secondary_electron_path_point(t))
            electron.apply_depth_test()
            electron.set_shading(0, 0, 0)  # Remove black center/shading to eliminate gaps
            secondary_electrons.add(electron)
            secondary_electron_positions.append({'t': t})
            
            # Create trail with initial width matching electron radius to eliminate gap
            # stroke_width starts at electron_radius*2 to overlap with glowdot, fades to 6
            trail = TracingTail(
                electron,
                time_traced=0.3,  # Reduced from 0.5 for performance
                stroke_width=(electron_radius * 2, 6),  # Start at 2*radius to overlap with glowdot
                stroke_opacity=(0, 1),
                stroke_color=electron_color
            )
            trail.apply_depth_test()
            secondary_trails.add(trail)
        
        # Secondary electron updater - only moves when current is changing (switch opening/closing)
        # Track previous switch state to detect changes
        previous_switch_state = [switch_is_closed.get_value()]
        secondary_time_tracker = ValueTracker(0)
        secondary_speed = 0.2  # Speed when current is changing
        spike_duration_for_updater = 0.6  # Slightly longer than spike animation to allow it to complete
        
        # Track the current position of each electron (starts at base position)
        current_electron_positions = [pos_info['t'] for pos_info in secondary_electron_positions]
        # Track the position at the start of each movement cycle (to prevent jumping)
        movement_start_positions = current_electron_positions.copy()
        
        # Track previous current value to detect when current starts (for continuous flicking)
        previous_secondary_current_value = [0.0]
        
        # Define secondary_current_tracker early so updater can access it
        secondary_current_tracker = ValueTracker(0.0)  # -1 to 1: negative = left, positive = right
        
        def update_secondary_electrons(mob, dt):
            current_switch_state = switch_is_closed.get_value()
            switch_changed = (current_switch_state != previous_switch_state[0])
            previous_switch_state[0] = current_switch_state
            
            # Get current value from tracker
            current_value = secondary_current_tracker.get_value()
            abs_current_value = abs(current_value)
            
            # Detect when current starts (transitions from near-zero to non-zero)
            # This is important for continuous flicking where switch state might not change
            # but current value does change
            prev_abs_current = abs(previous_secondary_current_value[0])
            current_started = (prev_abs_current < 0.01 and abs_current_value > 0.01)
            previous_secondary_current_value[0] = current_value
            
            # Check if current is near zero - if so, stop moving electrons but keep their positions
            if abs_current_value < 0.01:  # Current is essentially zero
                # Reset timer when current stops
                secondary_time_tracker.set_value(0)
                # Don't reset positions - keep electrons where they are
                return
            
            # Move electrons when there's a current (either from switch change or continuous flicking)
            # The secondary current tracker will be updated by the switch flicking updater
            if switch_changed or current_started:
                # Switch state changed OR current just started - start new movement cycle
                # Save current positions as the starting point for this movement cycle
                movement_start_positions[:] = current_electron_positions[:]
                # Start tracking time from 0
                secondary_time_tracker.set_value(0)
                secondary_time_tracker.increment_value(dt)
            elif abs_current_value > 0.01:
                # There's current flowing (from continuous flicking updater) - continue movement
                # Check if we need to start a new cycle (timer was reset)
                if secondary_time_tracker.get_value() == 0:
                    # Just started - save current positions
                    movement_start_positions[:] = current_electron_positions[:]
                secondary_time_tracker.increment_value(dt)
                # Stop after spike duration (slightly longer than animation)
                if secondary_time_tracker.get_value() > spike_duration_for_updater:
                    # Update current positions to final positions before stopping
                    # This ensures electrons stay where they are
                    return
            else:
                return  # No movement during steady DC
            
            # Get current direction: positive = one direction, negative = opposite
            current_direction = secondary_current_tracker.get_value()
            # Determine direction multiplier: positive current = forward, negative = backward
            direction_multiplier = 1.0 if current_direction >= 0 else -1.0
            
            # Calculate movement based on accumulated time
            t = secondary_time_tracker.get_value()
            t_offset = direction_multiplier * secondary_speed * t
            
            for i, electron in enumerate(mob):
                # Start from the position at the beginning of this movement cycle
                t_start = movement_start_positions[i]
                
                # Move electrons from their starting position for this cycle
                # Direction depends on current sign: positive flows forward, negative flows backward
                t_current = t_start + t_offset
                # Handle wrapping for both positive and negative directions
                if t_current < 0:
                    t_current = t_current % 1.0
                elif t_current >= 1.0:
                    t_current = t_current % 1.0
                t_current = np.clip(t_current, t_min, t_max)
                
                # Update current position
                current_electron_positions[i] = t_current

                new_pos = get_secondary_electron_path_point(t_current)
                electron.move_to(new_pos)
        
        secondary_electrons.add_updater(update_secondary_electrons)
        
        # Meter rectangle in the middle of the loop
        meter_width = 0.8
        meter_height = 0.6
        # Calculate center of the loop (midpoint of the rectangular path)
        # Center is at the midpoint between top and bottom wires, at the right end
        loop_center_point = (right_top_extension_end + right_bottom_extension_end) / 2 + RIGHT * wire_right_distance
        meter_center = loop_center_point
        meter_rect = Rectangle(
            width=meter_width,
            height=meter_height,
            stroke_color=WHITE,
            stroke_width=3,
            fill_color=BLACK,
            fill_opacity=0.8
        )
        meter_rect.move_to(meter_center)
        meter_rect.fix_in_frame()
        
        meter_label = TexText("Meter", font_size=24, color=WHITE)
        meter_label.move_to(meter_center + UP * 0.15)
        meter_label.fix_in_frame()
        
        # Current measurer: color bar that oscillates left/right
        measurer_width = 0.6
        measurer_height = 0.15
        measurer_center = meter_center + DOWN * 0.1
        
        measurer_background = Rectangle(
            width=measurer_width,
            height=measurer_height,
            stroke_color=WHITE,
            stroke_width=2,
            fill_color=GREY_D,
            fill_opacity=0.5
        )
        measurer_background.move_to(measurer_center)
        measurer_background.fix_in_frame()
        
        # Color bar (oscillates from center)
        current_bar_width = 0.1
        current_bar_height = measurer_height * 0.8
        
        # Create initial version for FadeIn animation
        current_bar_initial = Rectangle(
            width=current_bar_width,
            height=current_bar_height,
            fill_color=YELLOW,
            fill_opacity=1.0,
            stroke_width=0
        )
        current_bar_initial.move_to(measurer_center)
        current_bar_initial.fix_in_frame()
        
        # Create the actual current bar (starts at center, invisible)
        current_bar = Rectangle(
            width=current_bar_width,
            height=current_bar_height,
            fill_color=YELLOW,
            fill_opacity=1.0,
            stroke_width=0
        )
        current_bar.move_to(measurer_center)
        current_bar.fix_in_frame()
        current_bar.set_opacity(0)  # Start invisible, will fade in after initial
        
        # Create tracing tail group (like FieldArrow3D but for 2D meter bar)
        meter_tail_segments = Group()
        num_tail_segments = 15  # Increased for smoother tail
        
        # Current tracker for secondary coil (already defined above for updater access)
        previous_current_value = [0.0]  # Track previous position to detect movement direction
        
        def update_current_bar(mob):
            current_value = secondary_current_tracker.get_value()
            # Clamp to -1 to 1
            current_value = np.clip(current_value, -1, 1)
            
            # Position bar: -1 = full left, 0 = center, 1 = full right
            max_offset = (measurer_width - current_bar_width) / 2
            x_offset = current_value * max_offset
            current_position = measurer_center + RIGHT * x_offset
            mob.move_to(current_position)
            
            # Color: red for negative (left), green for positive (right)
            if current_value < 0:
                bar_color = RED
            elif current_value > 0:
                bar_color = GREEN
            else:
                bar_color = YELLOW
            mob.set_fill(bar_color, opacity=1.0)
            
            # Update tracing tail - always show tail from center to current bar position
            # Clear existing tail segments
            meter_tail_segments.remove(*meter_tail_segments.submobjects)
            
            # Always show tail when bar is not at center
            abs_current = abs(current_value)
            
            if abs_current > 0.01:  # Only show if not at center
                # Create tail from center to current position
                tail_direction = RIGHT if current_value > 0 else LEFT
                tail_distance = abs(x_offset)
                
                if tail_distance > 0.001:
                    for i in range(num_tail_segments):
                        # Calculate segment positions
                        t_start = i / num_tail_segments
                        t_end = (i + 1) / num_tail_segments
                        
                        segment_start = measurer_center + tail_direction * (tail_distance * t_start)
                        segment_end = measurer_center + tail_direction * (tail_distance * t_end)
                        
                        # Opacity fades from bar (end) to center (start)
                        # Brightest at the bar, fading to center - use smoother fade
                        opacity = (1.0 - t_start) ** 0.8  # Slower fade for better visibility
                        opacity = max(0.2, opacity)  # Minimum opacity for visibility
                        
                        # Color gradient: interpolate from center color (YELLOW) to bar color
                        # Color changes smoothly along the tail
                        color_t = t_end  # Closer to bar = more bar color
                        if current_value < 0:
                            # Negative current: YELLOW (center) -> RED (bar)
                            segment_color = interpolate_color(YELLOW, RED, color_t)
                        elif current_value > 0:
                            # Positive current: YELLOW (center) -> GREEN (bar)
                            segment_color = interpolate_color(YELLOW, GREEN, color_t)
                        else:
                            segment_color = YELLOW
                        
                        # Create tail segment as a thin rectangle
                        segment_width = 0.025  # Slightly wider for better visibility
                        segment = Rectangle(
                            width=segment_width,
                            height=current_bar_height * 0.7,  # Slightly larger than before
                            fill_color=segment_color,
                            fill_opacity=opacity,
                            stroke_width=0
                        )
                        # Position segment at midpoint
                        segment.move_to((segment_start + segment_end) / 2)
                        segment.fix_in_frame()
                        meter_tail_segments.add(segment)
            
            previous_current_value[0] = current_value
        
        current_bar.add_updater(update_current_bar)
        
        meter_group = Group(meter_rect, meter_label, measurer_background, current_bar_initial, current_bar, meter_tail_segments)
        
        # === VISIBLE WIRE LINES (THIN WHITE LINES ALONG ELECTRON PATHS) ===
        wire_line_color = WHITE
        wire_line_width = 0.02  # Thin white lines (4 times thinner than original 0.1)
        
        # LEFT SIDE: Wire lines including extensions (continuous, no gaps in wire lines)
        # Top extension line (from coil to extension end) - continuous, no gap
        left_top_extension_line = Line3D(
            start=get_spiral_point(1.0, 'left'),  # Top of coil
            end=left_top_extension_end,
            color=wire_line_color,
            width=wire_line_width
        )
        left_top_extension_line.fix_in_frame()
        
        # Top wire: split into two segments with gap for switch
        # Switch positions are defined earlier in the code (around line 7920 and 7970)
        # Top wire: segment before switch (from extension end to first switch sphere)
        left_top_wire_line_before = Line3D(
            start=left_top_extension_end,
            end=switch_sphere1_pos - LEFT * switch_sphere_radius,  # Up to first sphere edge
            color=wire_line_color,
            width=wire_line_width
        )
        left_top_wire_line_before.fix_in_frame()
        left_top_wire_line_before.set_opacity(1.0)
        
        # Top wire: segment after switch (from second switch sphere to wire end)
        left_top_wire_line_after = Line3D(
            start=switch_sphere2_pos + LEFT * switch_sphere_radius,  # From second sphere edge
            end=left_top_extension_end + LEFT * wire_left_distance,
            color=wire_line_color,
            width=wire_line_width
        )
        left_top_wire_line_after.fix_in_frame()
        left_top_wire_line_after.set_opacity(1.0)
        
        # Vertical wire: split into two segments with gap for battery
        # Calculate battery top and bottom positions (at battery's x position)
        battery_scale = 1.1  # Match the battery scale defined earlier
        # Battery is at LEFT * 1.6, so use that x position for connections
        battery_x_pos = battery_position[0]+ 0.1  # Use battery's x coordinate
        battery_top_pos = np.array([battery_x_pos, battery_position[1] + 0.2 * battery_scale, battery_position[2]])
        battery_bottom_pos = np.array([battery_x_pos, battery_position[1] - 0.32 * battery_scale, battery_position[2]])
        
        # Top segment: from top wire end to battery top
        left_vertical_wire_line_top = Line3D(
            start=left_top_extension_end + LEFT * wire_left_distance,  # Should match end of left_top_wire_line_after
            end=battery_top_pos,  # Top of battery
            color=wire_line_color,
            width=wire_line_width
        )
        left_vertical_wire_line_top.fix_in_frame()
        left_vertical_wire_line_top.set_opacity(1.0)
        
        # Bottom segment: from battery bottom to bottom wire end
        left_vertical_wire_line_bottom = Line3D(
            start=battery_bottom_pos,  # Bottom of battery
            end=left_bottom_extension_end + LEFT * wire_left_distance,  # Should match start of left_bottom_wire_line
            color=wire_line_color,
            width=wire_line_width
        )
        left_vertical_wire_line_bottom.fix_in_frame()
        left_vertical_wire_line_bottom.set_opacity(1.0)
        
        # Bottom wire (fully visible)
        # Ensure it connects exactly to the vertical wire and extension line
        left_bottom_wire_line = Line3D(
            start=left_bottom_extension_end + LEFT * wire_left_distance,  # Should match end of left_vertical_wire_line
            end=left_bottom_extension_end,  # Should match start of left_bottom_extension_line
            color=wire_line_color,
            width=wire_line_width
        )
        left_bottom_wire_line.fix_in_frame()
        left_bottom_wire_line.set_opacity(1.0)
        
        # Bottom extension line (from extension end to coil) - continuous, no gap
        # Ensure it connects exactly to the bottom wire line
        left_bottom_extension_line = Line3D(
            start=left_bottom_extension_end,  # Should match end of left_bottom_wire_line
            end=get_spiral_point(0.0, 'left'),  # Bottom of coil
            color=wire_line_color,
            width=wire_line_width
        )
        left_bottom_extension_line.fix_in_frame()
        left_bottom_extension_line.set_opacity(1.0)
        
        left_wire_lines = Group(
            left_top_extension_line,
            left_top_wire_line_before,
            left_top_wire_line_after,
            left_vertical_wire_line_top,
            left_vertical_wire_line_bottom,
            left_bottom_wire_line,
            left_bottom_extension_line
        )
        # Ensure all lines are visible with full opacity
        for line in left_wire_lines:
            line.set_opacity(1.0)
        left_wire_lines.fix_in_frame()
        
        # RIGHT SIDE: Wire lines including extensions (no gap at meter)
        # Top extension line (from coil to extension end)
        # Ensure it connects exactly to the top wire line
        right_top_extension_line = Line3D(
            start=get_spiral_point(1.0, 'right'),  # Top of coil
            end=right_top_extension_end,  # Should exactly match start of right_top_wire_line
            color=wire_line_color,
            width=wire_line_width
        )
        right_top_extension_line.fix_in_frame()
        right_top_extension_line.set_opacity(1.0)
        
        # Top wire (fully visible)
        # Ensure it connects exactly to extension and vertical wire
        right_top_wire_line = Line3D(
            start=right_top_extension_end,  # Should match end of right_top_extension_line
            end=right_top_extension_end + RIGHT * wire_right_distance,  # Should match start of right_vertical_wire_line
            color=wire_line_color,
            width=wire_line_width
        )
        right_top_wire_line.fix_in_frame()
        right_top_wire_line.set_opacity(1.0)
        
        # Vertical wire (continuous, no gap at meter)
        # Ensure it connects exactly to top and bottom wire lines
        right_vertical_wire_line = Line3D(
            start=right_top_extension_end + RIGHT * wire_right_distance,  # Should match end of right_top_wire_line
            end=right_bottom_extension_end + RIGHT * wire_right_distance,  # Should match start of right_bottom_wire_line
            color=wire_line_color,
            width=wire_line_width
        )
        right_vertical_wire_line.fix_in_frame()
        right_vertical_wire_line.set_opacity(1.0)
        
        # Bottom wire (fully visible)
        # Ensure it connects exactly to vertical wire and extension line
        right_bottom_wire_line = Line3D(
            start=right_bottom_extension_end + RIGHT * wire_right_distance,  # Should match end of right_vertical_wire_line
            end=right_bottom_extension_end,  # Should match start of right_bottom_extension_line
            color=wire_line_color,
            width=wire_line_width
        )
        right_bottom_wire_line.fix_in_frame()
        right_bottom_wire_line.set_opacity(1.0)
        
        # Bottom extension line (from extension end to coil)
        # Ensure it connects exactly to the bottom wire line
        right_bottom_extension_line = Line3D(
            start=right_bottom_extension_end,  # Should match end of right_bottom_wire_line
            end=get_spiral_point(0.0, 'right'),  # Bottom of coil
            color=wire_line_color,
            width=wire_line_width
        )
        right_bottom_extension_line.fix_in_frame()
        right_bottom_extension_line.set_opacity(1.0)
        
        right_wire_lines = Group(
            right_top_extension_line,
            right_top_wire_line,
            right_vertical_wire_line,
            right_bottom_wire_line,
            right_bottom_extension_line
        )
        # Ensure all lines are visible with full opacity
        for line in right_wire_lines:
            line.set_opacity(1.0)
        right_wire_lines.fix_in_frame()
        
        # === ANIMATION SEQUENCE ===
        # 1. Animate in the entire transformer (same as ACContext1NEW)
        # Don't add electrons and trails to scene yet - will add them later when fading in
        
            # FadeIn(core_mesh),
            # Don't add electrons and trails here - will add them later
            # FadeIn(all_wires_left),
            # FadeIn(right_loop),
        self.play(
            *[DrawMeshThenFill3D(bar) for bar in iron_core],
            FadeIn(primary_wire_tubes),
            FadeIn(secondary_wire_tubes),
            FadeIn(switch_group),
            FadeIn(battery),
            FadeIn(left_wire_lines),
            FadeIn(right_wire_lines),
            FadeIn(Group(meter_rect, meter_label, measurer_background, current_bar_initial)),
            run_time=2.0
        )  # ⏱️ t = 0:00.00
        # Fade out initial bar and fade in actual bar with tail
        self.play(
            FadeOut(current_bar_initial),
            FadeIn(current_bar),
            FadeIn(meter_tail_segments),
            run_time=0.5
        )  # ⏱️ t = 0:02.00
        self.wait(6.5)  # ⏱️ t = 0:02.50
        
        # 2. 3D Wire Highlight (follows the wire path instead of 2D bounding box)
        primary_wire_highlight = create_3d_wire_highlight(primary_wire_tubes, highlight_color=YELLOW, glow_radius=0.12, num_layers=4, max_opacity=0.5)
        self.play(FadeIn(primary_wire_highlight), run_time=0.5)  # ⏱️ t = 0:09.00
        self.play(FadeOut(primary_wire_highlight), run_time=0.5)  # ⏱️ t = 0:09.50
        # self.wait(0.3)
        
        secondary_wire_highlight = create_3d_wire_highlight(secondary_wire_tubes, highlight_color=YELLOW, glow_radius=0.12, num_layers=4, max_opacity=0.5)
        self.play(FadeIn(secondary_wire_highlight), run_time=0.5)  # ⏱️ t = 0:10.00
        self.play(FadeOut(secondary_wire_highlight), run_time=0.5)  # ⏱️ t = 0:10.50
        self.wait(0.5)  # ⏱️ t = 0:11.00
        self.play(HazeAround(iron_core, run_time=1.0))  # ⏱️ t = 0:11.50
        self.wait(1)  # ⏱️ t = 0:12.50
        self.play(HazeAround(battery, run_time=1.0))  # ⏱️ t = 0:13.50
        self.wait(1)  # ⏱️ t = 0:14.50
        # Generator rectangle (battery acts as generator)
        self.play(HazeAround(Group(meter_rect, meter_label, measurer_background, current_bar_initial), run_time=1.0))  # ⏱️ t = 0:15.50
        self.wait(2.5)  # ⏱️ t = 0:16.50
        
        # Fade out wires and fade in electrons and trails
        self.play(
            FadeOut(primary_wire_tubes),
            FadeOut(secondary_wire_tubes),
            FadeOut(left_wire_lines),
            FadeOut(right_wire_lines),
            FadeOut(right_loop),  # Wires around the meter
            run_time=1.0
        )  # ⏱️ t = 0:19.00
        
        # Now add and fade in electrons and trails
        self.add(primary_trails)
        self.add(secondary_trails)
        self.add(primary_electrons)
        self.add(secondary_electrons)
            # FadeIn(primary_trails),
            # FadeIn(secondary_trails),
        self.play(
            FadeIn(primary_electrons),
            FadeIn(secondary_electrons),
            run_time=1.0
        )  # ⏱️ t = 0:20.00
        self.wait(1)  # ⏱️ t = 0:21.00
        # 3. Close switch and show DC current flowing
        # Rotate rod and second sphere around first sphere
        self.play(
            Rotate(switch_rod, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            Rotate(switch_sphere2, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            run_time=1
        )  # ⏱️ t = 0:22.00
        
        # Brief pause after switch closes
        self.wait(0.1)  # Small pause to allow updater to detect change  # ⏱️ t = 0:23.00
        
        # Start electron movement in left coil (DC at steady rate)
        # Set switch to closed - this triggers the secondary electron updater
        switch_is_closed.set_value(1)
        circuit_time_tracker.set_value(0)
        
        # 4. Secondary coil current spike (brief, then disappear)
        # Spike happens when switch closes (current change)
        spike_amplitude = 0.8
        spike_duration = 0.5  # Total duration of spike (half second)
        
        # Spike to positive (right) - both meter bar and secondary current
        # The secondary electrons will move automatically due to the updater detecting the switch change
        # Animate the spike so electrons have time to respond
        self.play(
                secondary_current_tracker.animate.set_value(spike_amplitude),
                run_time=0.25
            )  # ⏱️ t = 0:23.10
        self.play(
                secondary_current_tracker.animate.set_value(0),
                run_time=0.25
            )  # ⏱️ t = 0:23.35
        note_text = TexText(r"(The animation shows electron motion $Q(t)$;\\ where current $I(t)=-\frac{dQ(t)}{dt}$)", font_size=24, color=WHITE)
        note_text.move_to(np.array([-4.5,1.5,0]))
        note_text.fix_in_frame()
        self.play(FadeInByLetter(note_text))  # ⏱️ t = 0:23.60
        self.wait(2)  # ⏱️ t = 0:24.60
        self.play(FadeOutByLetter(note_text))  # ⏱️ t = 0:26.60
        # Make meter bar disappear (fade out) after spike
        # self.play(
        #     FadeOut(current_bar),
        #     run_time=0.3
        # )
        
        # Continue showing DC current flowing in left coil (while secondary is quiet)
        # Primary electrons continue flowing steadily
        self.wait(4.4)  # ⏱️ t = 0:27.60
        
        # Animate switch opening
        self.play(
            Rotate(switch_rod, -45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            Rotate(switch_sphere2, -45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            run_time=1
        )  # ⏱️ t = 0:32.00
        switch_is_closed.set_value(0)
        circuit_time_tracker.set_value(1)

        self.play(
                secondary_current_tracker.animate.set_value(-spike_amplitude),
                run_time=0.25
            )  # ⏱️ t = 0:33.00
        self.play(
                secondary_current_tracker.animate.set_value(0),
                run_time=0.25
            )  # ⏱️ t = 0:33.25
        self.wait(2)  # ⏱️ t = 0:33.50
        
        # === PREPARE MAGNETIC FIELD BEFORE FADING OUT IRON CORE ===
        # Create magnetic field arrows along flux lines using SimpleFieldArrow3D
        # Create 3 rings but spaced out (every other ring from a full set of 6)
        num_concentric_paths = 3  # Number of visible rings
        num_total_paths = 6  # Total paths to choose from (we'll use every other one)
        field_color = PURPLE_A
        corner_radius_base = 0.2
        
        # Calculate the inner boundary (where the frame is)
        inner_left = transformer_center[0] - frame_size/2 + frame_thickness/2
        inner_right = transformer_center[0] + frame_size/2 - frame_thickness/2
        inner_bottom = transformer_center[1] - frame_size/2 + frame_thickness/2
        inner_top = transformer_center[1] + frame_size/2 - frame_thickness/2
        # Position field arrows behind the iron core mesh (negative z)
        # Iron core depth is frame_depth = 1.0, so it extends from -0.5 to +0.5
        # Set arrows to z = -1.0 to be well behind the mesh (both arrowhead and tail)
        z = transformer_center[2] - frame_depth/2 - 0.5
        
        # Calculate spacing between concentric paths
        # Use num_total_paths to calculate spacing, but only use every other path
        max_inward_offset = min(
            (inner_right - inner_left) / 2,
            (inner_top - inner_bottom) / 2
        ) * 0.3
        max_outward_offset = min(
            (inner_right - inner_left) / 2,
            (inner_top - inner_bottom) / 2
        ) * 0.3
        
        total_range = max_inward_offset + max_outward_offset
        path_spacing = total_range / (num_total_paths - 1) if num_total_paths > 1 else total_range
        
        # Helper function to get point on rounded square path
        def get_flux_point(t_path, path_index):
            offset = max_inward_offset - path_index * path_spacing
            left_x = inner_left + offset
            right_x = inner_right - offset
            bottom_y = inner_bottom + offset
            top_y = inner_top - offset
            
            t_radius = path_index / 6 if 6 > 0 else 0
            corner_radius = corner_radius_base * (1.0 + t_radius * 0.2)
            side_length = (right_x - left_x) - 2 * corner_radius
            total_perimeter = 4 * side_length + 2 * PI * corner_radius
            distance = t_path * total_perimeter
            
            side_dist = side_length
            corner_dist = PI * corner_radius / 2
            
            if distance < side_dist:
                local_dist = distance
                x = left_x
                y = bottom_y + corner_radius + local_dist
            elif distance < side_dist + corner_dist:
                local_angle = (distance - side_dist) / corner_radius
                x = left_x + corner_radius * (1 - np.cos(local_angle))
                y = top_y - corner_radius * (1 - np.sin(local_angle))
            elif distance < 2 * side_dist + corner_dist:
                local_dist = distance - side_dist - corner_dist
                x = left_x + corner_radius + local_dist
                y = top_y
            elif distance < 2 * side_dist + 2 * corner_dist:
                local_angle = (distance - 2 * side_dist - corner_dist) / corner_radius
                x = (right_x - corner_radius) + corner_radius * np.sin(local_angle)
                y = (top_y - corner_radius) + corner_radius * np.cos(local_angle)
            elif distance < 3 * side_dist + 2 * corner_dist:
                local_dist = distance - 2 * side_dist - 2 * corner_dist
                x = right_x
                y = top_y - corner_radius - local_dist
            elif distance < 3 * side_dist + 3 * corner_dist:
                local_angle = (distance - 3 * side_dist - 2 * corner_dist) / corner_radius
                x = right_x - corner_radius * (1 - np.cos(local_angle))
                y = bottom_y + corner_radius * (1 - np.sin(local_angle))
            elif distance < 4 * side_dist + 3 * corner_dist:
                local_dist = distance - 3 * side_dist - 3 * corner_dist
                x = right_x - corner_radius - local_dist
                y = bottom_y
            else:
                local_angle = (distance - 4 * side_dist - 3 * corner_dist) / corner_radius
                x = (left_x + corner_radius) - corner_radius * np.sin(local_angle)
                y = (bottom_y + corner_radius) - corner_radius * np.cos(local_angle)
            
            return np.array([x, y, z])
        
        # Create field arrows group - arrows will be updated (not recreated) each frame
        field_arrows = Group()
        num_arrows_per_path = 8  # Reduced from 12 for performance (was 20 originally)
        arrow_info = []
        
        # Pre-calculate arrow positions and directions
        # Use every other path index to space out the rings (0, 2, 4 from 0-5)
        path_indices_to_use = [i * 2 for i in range(num_concentric_paths)]  # [0, 2, 4] for 3 paths
        for path_idx_local, path_idx in enumerate(path_indices_to_use):
            for arrow_idx in range(num_arrows_per_path):
                base_t = arrow_idx / num_arrows_per_path
                base_position = get_flux_point(base_t, path_idx)
                
                # Calculate direction along the path (tangent to the path)
                # The flux path goes clockwise around the iron core (viewed from above)
                # Field direction follows right-hand rule: if current flows in primary coil,
                # curl right hand in current direction, thumb points in field direction
                # The path_direction is the tangent to the flux path
                t_offset = 0.01  # Small step forward
                t_next = base_t + t_offset
                if t_next >= 1.0:
                    t_next = t_next - 1.0  # Wrap around
                next_position = get_flux_point(t_next, path_idx)
                direction_vector = next_position - base_position
                if get_norm(direction_vector) > 0.001:
                    path_direction = normalize(direction_vector)
                else:
                    path_direction = np.array([1, 0, 0])
                
                arrow_length = 0.3  # Arrow length when field is at full strength
                
                arrow_info.append({
                    'base_position': base_position,
                    'path_direction': path_direction,
                    'arrow_length': arrow_length,
                    'path_index': path_idx,
                    'base_t': base_t
                })
        
        # Track previous switch state and field transition
        previous_switch_state_field = [switch_is_closed.get_value()]
        field_transition_time = [0.0]  # Time since last switch change
        field_transition_duration = 0.5  # Duration for smooth transition
        target_field_strength = [1.0 if switch_is_closed.get_value() == 1 else 0.0]  # Target field strength
        start_field_strength = [target_field_strength[0]]  # Field strength at start of transition
        current_field_strength = [target_field_strength[0]]  # Current interpolated field strength
        
        # Updater for magnetic field arrows - always recreates arrows for smooth animation
        def update_field_arrows(mob, dt):
            current_switch_state = switch_is_closed.get_value()
            switch_changed = (current_switch_state != previous_switch_state_field[0])
            
            # Update target field strength when switch changes
            if switch_changed:
                previous_switch_state_field[0] = current_switch_state
                start_field_strength[0] = current_field_strength[0]  # Remember current strength as starting point
                target_field_strength[0] = 1.0 if current_switch_state == 1 else 0.0
                field_transition_time[0] = 0.0
            else:
                field_transition_time[0] += dt
            
            # Smoothly interpolate field strength
            if field_transition_time[0] < field_transition_duration:
                # In transition - interpolate smoothly from start to target
                t = field_transition_time[0] / field_transition_duration
                t = np.clip(t, 0.0, 1.0)
                # Use smooth easing function (ease in-out)
                eased_t = t * t * (3.0 - 2.0 * t)  # Smoothstep
                # Interpolate from start to target
                current_field_strength[0] = start_field_strength[0] + (target_field_strength[0] - start_field_strength[0]) * eased_t
            else:
                # Transition complete - set to target
                current_field_strength[0] = target_field_strength[0]
            
            # Field strength determines both arrow length and opacity
            field_strength = current_field_strength[0]
            opacity = field_strength  # Opacity directly tied to field strength for smooth fade
            
            # Update existing arrows instead of recreating them (much faster)
            # If arrows don't exist yet, create them
            if len(mob.submobjects) == 0:
                # First time: create all arrows
                for info in arrow_info:
                    base_position = info['base_position']
                    path_direction = info['path_direction']
                    arrow_length = info['arrow_length']
                    
                    # Calculate arrow end position based on field strength
                    current_arrow_length = arrow_length * field_strength
                    arrow_end = base_position + path_direction * current_arrow_length
                    
                    # Only create arrow if field strength is significant
                    if field_strength > 0.01:
                        # Create new arrow (3D arrowhead, 2D faded tail)
                        field_arrow = SimpleFieldArrow3D(
                            start=base_position,
                            end=arrow_end,
                            color=field_color,
                            arrow_tip_height=0.15,
                            arrow_tip_radius=0.06,
                            tail_stroke_width=2.0,
                            num_tail_segments=3  # Reduced from 5 for performance
                        )
                        field_arrow.apply_depth_test()
                        field_arrow.set_opacity(opacity)
                        mob.add(field_arrow)
            else:
                # Update existing arrows
                for i, info in enumerate(arrow_info):
                    base_position = info['base_position']
                    path_direction = info['path_direction']
                    arrow_length = info['arrow_length']
                    
                    # Calculate arrow end position based on field strength
                    current_arrow_length = arrow_length * field_strength
                    arrow_end = base_position + path_direction * current_arrow_length
                    
                    # Update existing arrow if it exists
                    if i < len(mob.submobjects):
                        field_arrow = mob.submobjects[i]
                        if field_strength > 0.01:
                            # Update arrow position and opacity
                            field_arrow.update_arrow(base_position, arrow_end)
                            field_arrow.set_opacity(opacity)
                        else:
                            # Make invisible but keep the arrow object
                            field_arrow.set_opacity(0.0)
        
        # === ANIMATE OUT IRON CORE AND ANIMATE IN MAGNETIC FIELD ===
        # Don't add field arrows yet - they will be added later when switch is closed
        # (Field arrows will be invisible when switch is open, so we add them later)
        self.wait(7)  # ⏱️ t = 0:35.50
        # Fade out the iron core
        self.play(
            *[FadeMeshThenUnDraw3D(bar) for bar in iron_core],
            run_time=1.0
        )  # ⏱️ t = 0:42.50
        
        # Long pause while DC current flows steadily (field is static/invisible)

        # 5. At this point, switch is already open (no current flowing)
        # First, add magnetic field arrows to scene (they will be invisible since no current is flowing)
        field_arrows.add_updater(update_field_arrows)
        self.add(field_arrows)
        
        # Brief pause to show field arrows are present but invisible
        self.wait(0.5)  # ⏱️ t = 0:43.50
        
        # Now close the switch - this starts the current flowing again
        self.play(
            Rotate(switch_rod, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            Rotate(switch_sphere2, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            run_time=0.5
        )  # ⏱️ t = 0:44.00
        switch_is_closed.set_value(1)
        circuit_time_tracker.set_value(0)

        self.play(
                secondary_current_tracker.animate.set_value(spike_amplitude),
                run_time=0.25
            )  # ⏱️ t = 0:44.50
        self.play(
                secondary_current_tracker.animate.set_value(0),
                run_time=0.25
            )  # ⏱️ t = 0:44.75
        self.wait(4)  # ⏱️ t = 0:45.00
        
        self.play(HazeAround(iron_core))  # ⏱️ t = 0:49.00
        self.wait(3)  # ⏱️ t = 0:50.00
        
        # Highlight each magnetic field arrow with 3D glow
        # Force updater to run once to ensure arrows are created
        self.wait(0.01)  # ⏱️ t = 0:53.00
        
        # Create highlights for all visible field arrows
        field_arrow_highlights = create_3d_field_arrow_highlight(
            field_arrows, 
            highlight_color=YELLOW, 
            glow_radius=0.08, 
            num_layers=3, 
            max_opacity=0.4
        )
        self.wait(5.99)  # ⏱️ t = 0:53.01
        # Fade in the highlights
        self.play(FadeIn(field_arrow_highlights), run_time=0.5)  # ⏱️ t = 0:59.00
        self.wait(0.3)  # ⏱️ t = 0:59.50
        # Fade out the highlights
        self.play(FadeOut(field_arrow_highlights), run_time=0.5)  # ⏱️ t = 0:59.80
        self.wait(5.7)  # ⏱️ t = 1:00.30
        
        # === SWITCH OPENING AND CLOSING ANIMATION ===
        # Open switch - this stops the current in the left coil
        self.play(
            Rotate(switch_rod, -45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            Rotate(switch_sphere2, -45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            run_time=0.5
        )  # ⏱️ t = 1:06.00
        switch_is_closed.set_value(0)
        circuit_time_tracker.set_value(1)
        
        # Show secondary coil current spike (negative) and magnetic field response
        # The updaters will handle the animations automatically
        self.play(
            secondary_current_tracker.animate.set_value(-spike_amplitude),
            run_time=0.25
        )  # ⏱️ t = 1:06.50
        self.play(
            secondary_current_tracker.animate.set_value(0),
            run_time=0.25
        )  # ⏱️ t = 1:06.75
        
        # Pause to show the response
        self.wait(1)  # ⏱️ t = 1:07.00
        
        # Close switch - this starts the current flowing again
        self.play(
            Rotate(switch_rod, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            Rotate(switch_sphere2, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            run_time=0.5
        )  # ⏱️ t = 1:08.00
        switch_is_closed.set_value(1)
        circuit_time_tracker.set_value(0)
        
        # Show secondary coil current spike (positive) and magnetic field response
        # The updaters will handle the animations automatically
        self.play(
            secondary_current_tracker.animate.set_value(spike_amplitude),
            run_time=0.25
        )  # ⏱️ t = 1:08.50
        self.play(
            secondary_current_tracker.animate.set_value(0),
            run_time=0.25
        )  # ⏱️ t = 1:08.75
        
        # Pause to show the response
        self.wait(1)  # ⏱️ t = 1:09.00
        self.play(
            Rotate(switch_rod, -45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            Rotate(switch_sphere2, -45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            run_time=0.5
        )  # ⏱️ t = 1:10.00
        switch_is_closed.set_value(0)
        circuit_time_tracker.set_value(1)
        
        # Show secondary coil current spike (negative) and magnetic field response
        # The updaters will handle the animations automatically
        self.play(
            secondary_current_tracker.animate.set_value(-spike_amplitude),
            run_time=0.25
        )  # ⏱️ t = 1:10.50
        self.play(
            secondary_current_tracker.animate.set_value(0),
            run_time=0.25
        )  # ⏱️ t = 1:10.75
        
        # Pause to show the response
        self.wait(1)  # ⏱️ t = 1:11.00

        # Close switch - this starts the current flowing again
        self.play(
            Rotate(switch_rod, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            Rotate(switch_sphere2, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            run_time=0.5
        )  # ⏱️ t = 1:12.00
        switch_is_closed.set_value(1)
        circuit_time_tracker.set_value(0)
        
        # Show secondary coil current spike (positive) and magnetic field response
        # The updaters will handle the animations automatically
        self.play(
            secondary_current_tracker.animate.set_value(spike_amplitude),
            run_time=0.25
        )  # ⏱️ t = 1:12.50
        self.play(
            secondary_current_tracker.animate.set_value(0),
            run_time=0.25
        )  # ⏱️ t = 1:12.75
        
        # Pause to show the response
        self.wait(1)  # ⏱️ t = 1:13.00
        
        # === STORYBOARD: SWITCH OPENING, HAZEAROUNDS, AND FARADAY'S LAW ===
        # (Switch is already open from previous animation, so no need to open again)
        
        # # HazeAround of iron core (currently invisible)
        # self.play(HazeAround(iron_core, run_time=1.0))
        # self.wait(0.3)
        
        # # HazeAround of meter (as done earlier)
        # self.play(HazeAround(Group(meter_rect, meter_label, measurer_background, current_bar), run_time=1.0))
        # self.wait(0.3)
        
        # # HazeAround of right coil (secondary coil) - use 3D highlight like earlier
        # secondary_wire_highlight = create_3d_wire_highlight(secondary_wire_tubes, highlight_color=YELLOW, glow_radius=0.12, num_layers=4, max_opacity=0.5)
        # self.play(FadeIn(secondary_wire_highlight), run_time=0.5)
        # self.play(FadeOut(secondary_wire_highlight), run_time=0.5)
        # self.wait(0.3)
        
        # Pause
        self.wait(1.0)  # ⏱️ t = 1:14.00
        
        # Close switch
        # self.play(
        #     Rotate(switch_rod, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
        #     Rotate(switch_sphere2, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
        #     run_time=0.5
        # )
        # switch_is_closed.set_value(1)
        # circuit_time_tracker.set_value(0)
        
        # Pause
        self.wait(2.5)  # ⏱️ t = 1:15.00
        
        # === CONTINUOUS SWITCH FLICKING WITH FARADAY'S LAW CONTENT ===
        # Remove the yellow initial meter bar before starting continuous flicking
        # (It was used for the initial fade-in animation but is no longer needed)
        if current_bar_initial in self.mobjects:
            self.remove(current_bar_initial)
        
        # Set up automatic switch flicking in the background using an updater
        # CRITICAL: Start with switch OPEN, then the updater will cycle from open to closed to open
        
        # First, ensure switch is closed (0 degrees, horizontal) before opening it
        # if switch_is_closed.get_value() == 0:
        #     # Switch is already open (-45 degrees), close it first
        #     # Rotate by +45 degrees to go from -45 (open) to 0 (closed)
        #     self.play(
        #         Rotate(switch_rod, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
        #         Rotate(switch_sphere2, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
        #         run_time=0.5
        #     )
        #     switch_is_closed.set_value(1)
        #     circuit_time_tracker.set_value(0)
        
        # Now open the switch before starting the updater (this is the initial open animation)
        self.play(
            Rotate(switch_rod, -45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            Rotate(switch_sphere2, -45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            run_time=0.5
        )  # ⏱️ t = 1:17.50
        switch_is_closed.set_value(0)
        circuit_time_tracker.set_value(1)
        self.play(
            secondary_current_tracker.animate.set_value(-spike_amplitude),
            run_time=0.25
        )  # ⏱️ t = 1:18.00
        self.play(
            secondary_current_tracker.animate.set_value(0),
            run_time=0.25
        )  # ⏱️ t = 1:18.25
        
        # Get spike parameters (already defined earlier in scene)
        # spike_amplitude = 0.8, spike_duration = 0.5 (from line ~1600)
        # These are accessible in the updater closure
        
        switch_flick_timer = ValueTracker(0.0)
        # Time for one complete flick cycle: transition + pause + transition + pause
        transition_duration = 0.5  # Time for opening/closing animation
        pause_duration = 1.0  # Pause duration between transitions (increased from 0.3)
        switch_flick_duration = transition_duration + pause_duration + transition_duration + pause_duration  # Total: 3.0 seconds
        switch_flick_enabled = [True]  # Use list so it can be modified in nested function
        last_switch_state = [0]  # Start open (0 = open, 1 = closed) - switch is now open
        last_switch_change_time = [0.0]  # Track when switch last changed
        
        # Track current rotation angle to avoid cumulative rotations
        # CRITICAL: Initialize to -45 degrees (open) - this MUST match the actual switch position
        # The switch is now definitely at -45 degrees (open), so tracker must also be -45
        current_rod_angle = ValueTracker(-45 * DEGREES)  # Start at open position (-45 degrees = outward)
        
        # Track secondary current spike state
        secondary_spike_timer = ValueTracker(0.0)
        secondary_spike_active = [False]  # Whether a spike is currently happening
        secondary_spike_start_time = [0.0]  # When current spike started
        secondary_spike_direction = [0]  # 1 for positive, -1 for negative
        
        # Track if this is the first update to ensure correct starting direction
        first_update = [True]
        
        # Create a dummy mobject to attach the updater to
        switch_flick_controller = Group()
        
        def update_switch_flicking(mob, dt):
            if not switch_flick_enabled[0]:
                return
            
            switch_flick_timer.increment_value(dt)
            current_time = switch_flick_timer.get_value()
            
            # Calculate which phase of the flick cycle we're in
            cycle_time = current_time % switch_flick_duration
            
            # Define phase boundaries first (needed for first_update check)
            # Cycle structure (starting from OPEN position):
            # Phase 0 to transition_duration: Closing transition (-45 to 0 degrees) - INWARD
            # Phase transition_duration to transition_duration + pause_duration: Closed state (pause at 0)
            # Phase transition_duration + pause_duration to 2*transition_duration + pause_duration: Opening transition (0 to -45 degrees) - OUTWARD
            # Phase 2*transition_duration + pause_duration to switch_flick_duration: Open state (pause at -45)
            close_phase_end = transition_duration
            closed_phase_end = transition_duration + pause_duration
            open_phase_start = closed_phase_end
            open_phase_end = open_phase_start + transition_duration
            
            # CRITICAL: On first update, ensure we're starting in the closing phase (since switch starts open)
            # If cycle_time puts us in the wrong phase, reset to start
            if first_update[0]:
                first_update[0] = False
                # Force cycle_time to be in closing phase (0 to transition_duration)
                # If we're in opening or open phase, reset timer to 0
                if cycle_time >= open_phase_start:
                    # We're in opening or open phase - reset to start of closing
                    switch_flick_timer.set_value(0.0)
                    cycle_time = 0.0
            
            # Calculate smooth angle based on cycle phase
            # CRITICAL: First phase MUST be INWARD (-45 to 0) since switch starts open
            # The switch starts at -45 degrees (open), so first rotation is inward (closing)
            if cycle_time < close_phase_end:
                # Closing transition: rotate INWARD from -45 (open) to 0 (closed/horizontal)
                # This is the FIRST action - must rotate inward (positive angle = inward)
                t = cycle_time / transition_duration
                smooth_angle = interpolate(-45, 0, t) * DEGREES
                target_state = 1  # Closing
            elif cycle_time < closed_phase_end:
                # Fully closed (horizontal, 0 degrees) - pause period
                smooth_angle = 0 * DEGREES
                target_state = 1  # Closed
            elif cycle_time < open_phase_end:
                # Opening transition: rotate OUTWARD from 0 (closed) to -45 (open)
                t = (cycle_time - open_phase_start) / transition_duration
                smooth_angle = interpolate(0, -45, t) * DEGREES
                target_state = 0  # Opening
            else:
                # Fully open (outward, -45 degrees) - pause period
                smooth_angle = -45 * DEGREES
                target_state = 0  # Open
            
            # Get current angle from tracker
            current_angle = current_rod_angle.get_value()
            
            # Update rotation smoothly - only if angle actually changed
            smooth_angle_diff = smooth_angle - current_angle
            
            # CRITICAL: Ensure first rotation is INWARD (positive angle) since switch starts open
            # If we're in the closing phase (first phase), smooth_angle_diff must be positive
            # If it's negative, the switch is in the wrong position - reset it
            if cycle_time < transition_duration and smooth_angle_diff < 0:
                # We're trying to close but diff is negative (outward) - this is wrong
                # Reset: set current_rod_angle to match smooth_angle to prevent wrong rotation
                current_rod_angle.set_value(smooth_angle)
                return  # Skip this frame
            
            if abs(smooth_angle_diff) > 0.01 * DEGREES:
                # Rotate the switch
                switch_rod.rotate(smooth_angle_diff, axis=OUT, about_point=switch_sphere1.get_center())
                switch_sphere2.rotate(smooth_angle_diff, axis=OUT, about_point=switch_sphere1.get_center())
                # Update tracker to match actual position
                current_rod_angle.set_value(smooth_angle)
            
            # Update switch state when it changes (for secondary current response)
            if target_state != last_switch_state[0]:
                last_switch_state[0] = target_state
                switch_is_closed.set_value(target_state)
                circuit_time_tracker.set_value(1 - target_state)  # 1 when open, 0 when closed
                last_switch_change_time[0] = current_time
                
                # Trigger secondary current spike
                # Set direction: negative when opening (state 0), positive when closing (state 1)
                secondary_spike_direction[0] = -1 if target_state == 0 else 1
                secondary_spike_active[0] = True
                secondary_spike_start_time[0] = current_time
                # Don't set value to 0 here - let the spike animation handle it
            
            # Handle secondary current spike animation
            # This mimics the behavior of lines 1928-1935: animate to peak, then back to zero
            # Use the spike_amplitude and spike_duration from the scene scope (defined at line ~1608)
            if secondary_spike_active[0]:
                spike_elapsed = current_time - secondary_spike_start_time[0]
                if spike_elapsed < spike_duration:
                    # Animate spike: rise to peak in first half, fall to zero in second half
                    # This matches the behavior: animate.set_value(spike_amplitude) over spike_duration/2,
                    # then animate.set_value(0) over spike_duration/2
                    if spike_elapsed < spike_duration / 2:
                        # Rising phase: 0 to peak (first half of spike_duration)
                        t = spike_elapsed / (spike_duration / 2)
                        spike_value = interpolate(0, spike_amplitude * secondary_spike_direction[0], t)
                    else:
                        # Falling phase: peak to 0 (second half of spike_duration)
                        t = (spike_elapsed - spike_duration / 2) / (spike_duration / 2)
                        spike_value = interpolate(spike_amplitude * secondary_spike_direction[0], 0, t)
                    # Update tracker - this will trigger meter bar updater and secondary electron updater
                    # The updaters will respond to this value change
                    secondary_current_tracker.set_value(spike_value)
                else:
                    # Spike complete - ensure it's at zero
                    secondary_spike_active[0] = False
                    secondary_current_tracker.set_value(0)
            else:
                # No active spike - ensure current is at zero
                if abs(secondary_current_tracker.get_value()) > 0.01:
                    secondary_current_tracker.set_value(0)
        
        # Add updater - it will start rotating OUTWARD first (0 to -45 degrees)
        switch_flick_controller.add_updater(update_switch_flicking)
        self.add(switch_flick_controller)
        
        # Helper function for one switch flick (for explicit calls if needed)
        def do_switch_flick():
            # Open switch
            self.play(
                Rotate(switch_rod, -45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
                Rotate(switch_sphere2, -45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
                run_time=0.3
            )  # ⏱️ t = 1:18.50
            switch_is_closed.set_value(0)
            circuit_time_tracker.set_value(1)
            
            # Show secondary coil current spike (negative)
            self.play(
                secondary_current_tracker.animate.set_value(-spike_amplitude),
                run_time=spike_duration / 2
            )  # ⏱️ t = 1:18.80
            self.play(
                secondary_current_tracker.animate.set_value(0),
                run_time=spike_duration / 2
            )  # ⏱️ t = 1:19.80
            self.wait(0.2)  # ⏱️ t = 1:20.80
            
            # Close switch
            self.play(
                Rotate(switch_rod, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
                Rotate(switch_sphere2, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
                run_time=0.3
            )  # ⏱️ t = 1:21.00
            switch_is_closed.set_value(1)
            circuit_time_tracker.set_value(0)
            
            # Show secondary coil current spike (positive)
            self.play(
                secondary_current_tracker.animate.set_value(spike_amplitude),
                run_time=spike_duration / 2
            )  # ⏱️ t = 1:21.30
            self.play(
                secondary_current_tracker.animate.set_value(0),
                run_time=spike_duration / 2
            )  # ⏱️ t = 1:22.30
            self.wait(0.2)  # ⏱️ t = 1:23.30
        
        # Let switch flicking run automatically in background for ~10 seconds
        # The updater handles the switch flicking continuously
        self.wait(12.0)  # ⏱️ t = 1:23.50
        
        # Add Faraday's Law content after ~10 seconds of switch flicking
        # Add Michael Faraday image in upper left quadrant
        faraday_image = ImageMobject("Michael_Faraday.jpg")
        faraday_image.scale(0.7)
        faraday_image.move_to(LEFT * 5.95 + UP * 2.5)
        faraday_image.fix_in_frame()
        self.play(FadeIn(faraday_image), run_time=1)  # ⏱️ t = 1:35.50
        # Switch flicking continues automatically in background
        
        # Add "Faraday's Law" text to the right of the image
        faraday_text = TexText("Faraday's Law", font_size=52, color=WHITE)
        faraday_text.next_to(faraday_image,RIGHT).shift(UP)
        faraday_text.fix_in_frame()
        self.play(FadeInByLetter(faraday_text), run_time=1)  # ⏱️ t = 1:36.50
        # Switch flicking continues automatically in background
        
        # Add equation below: \Epsilon = -d\phi/dt
        faraday_equation = Tex(r"\mathcal{E} = -\frac{d\Phi_B}{dt}", font_size=48,color=WHITE,t2c = {r"\Phi_B": PURPLE_A,r"\mathcal{E}": TEAL})
        faraday_equation.next_to(faraday_text,DOWN,buff=0.2)
        faraday_equation.fix_in_frame()
        self.play(FadeInByLetter(faraday_equation), run_time=1)  # ⏱️ t = 1:37.50
        # Switch flicking continues automatically in background
        self.wait(1)  # ⏱️ t = 1:38.50
        # FlashAround of epsilon
        epsilon_part = faraday_equation[0]  # \varepsilon
        self.play(FlashAround(epsilon_part, color=YELLOW, run_time=1.0))  # ⏱️ t = 1:39.50
        self.wait(5)  # ⏱️ t = 1:40.50
        # Switch flicking continues automatically in background
        
        # FlashAround of dphi/dt
        dphi_dt_part = faraday_equation[2:10]  # -d\phi/dt part
        self.play(FlashAround(dphi_dt_part, color=YELLOW, run_time=1.0))  # ⏱️ t = 1:45.50
        self.wait(2.0)  # ⏱️ t = 1:46.50
        # Switch flicking continues automatically in background
        faraday_equation2 = Tex(r"\mathcal{E} = -N\frac{d\phi}{dt}", font_size=48,color=WHITE,t2c = {r"\phi": PURPLE_A,r"\mathcal{E}": TEAL})
        faraday_equation2.next_to(faraday_text,DOWN,buff=0.2)
        faraday_equation2.fix_in_frame()
        self.play(ReplacementTransform(faraday_equation,faraday_equation2))  # ⏱️ t = 1:48.50
        self.wait(0.5)  # ⏱️ t = 1:49.50
        self.play(FlashAround(faraday_equation2[3]))  # ⏱️ t = 1:50.00
        self.wait(0.5)  # ⏱️ t = 1:51.00
        self.play(FlashAround(faraday_equation2[4:9]))  # ⏱️ t = 1:51.50
        # Add Faraday_Wiki.png image in upper right
        wiki_image = ImageMobject("Faraday_Wiki.png")
        wiki_image.scale(1)
        wiki_image.move_to(RIGHT * 3.8 + UP * 1.9)
        wiki_image.fix_in_frame()
        self.wait(7)  # ⏱️ t = 1:52.50
        # Text above image: (bullet) "Faraday's law wikipedia page"
        wiki_text_above = TexText(r"$\bullet$ Faraday's Law Wikipedia page", font_size=32, color=WHITE)
        wiki_text_above.next_to(wiki_image,DOWN,buff=1.5)
        wiki_text_above.fix_in_frame()
        self.play(FadeIn(wiki_image),FadeInByLetter(wiki_text_above))  # ⏱️ t = 1:59.50
        # Switch flicking continues automatically in background
        
        self.wait(7.0)  # Wait while switch continues flicking  # ⏱️ t = 2:00.50
        
        # Text below image: (bullet) "Veritasium: 'How special relativity makes magnets work'"
        wiki_text_below = TexText(r"$\bullet$ Veritasium: `How special relativity \\ makes magnets work'", font_size=32, color=WHITE)
        wiki_text_below.next_to(wiki_text_above,DOWN,buff=0.5)
        wiki_text_below.fix_in_frame()
        self.play(FadeInByLetter(wiki_text_below))  # ⏱️ t = 2:07.50
        # Switch flicking continues automatically in background
        
        self.wait(2.5)  # Wait while switch continues flicking  # ⏱️ t = 2:08.50
        
        # Fade out all Faraday content
        faraday_content = Group()
        faraday_content.add(faraday_image,faraday_text, faraday_equation2,wiki_image, wiki_text_above, wiki_text_below)
        
        self.play(FadeOut(faraday_content), run_time=1.0)  # ⏱️ t = 2:11.00
        # Switch flicking continues automatically in background
        self.wait(4)  # ⏱️ t = 2:12.00
        
        # Fade in wires so the full experimental setup is visible for highlighting
        # self.play(
        #     FadeIn(primary_wire_tubes),
        #     FadeIn(secondary_wire_tubes),
        #     FadeIn(left_wire_lines),
        #     FadeIn(right_wire_lines),
        #     FadeIn(right_loop),  # Wires around the meter
        #     run_time=0.5
        # )
        
        # HazeAround the whole experimental setup: wires, battery, iron core, and galvanometer
        experimental_setup = Group(
            iron_core,
            primary_wire_tubes,
            secondary_wire_tubes,
            left_wire_lines,
            right_wire_lines,
            right_loop,
            battery_line1, battery_line2, battery_line3, battery_line4,
            battery_connecting_line, battery_plus, battery_minus,
            meter_rect, meter_label, measurer_background, current_bar
        )
        self.play(HazeAround(experimental_setup, run_time=2.0, haze_radius=0.8, max_opacity=0.4))  # ⏱️ t = 2:16.00
        
        # Continue switch flicking for a bit more
        self.wait(5.0)  # Switch continues flicking automatically  # ⏱️ t = 2:18.00
        
        # Stop the automatic switch flicking

        # Ensure switch ends in a final state (closed)
        # if switch_is_closed.get_value() == 0:
        #     self.play(
        #         Rotate(switch_rod, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
        #         Rotate(switch_sphere2, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
        #         run_time=0.3
        #     )
        #     switch_is_closed.set_value(1)
        #     circuit_time_tracker.set_value(0)


        #     self.play(
        #         secondary_current_tracker.animate.set_value(spike_amplitude),
        #         run_time=spike_duration / 2
        #     )
        #     self.play(
        #         secondary_current_tracker.animate.set_value(0),
        #         run_time=spike_duration / 2
        #     )

        # self.wait(1.0)

        # self.play(
        #     Rotate(switch_rod, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
        #     Rotate(switch_sphere2, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
        #     run_time=0.5
        # )
        switch_flick_enabled[0] = False
        switch_flick_controller.remove_updater(update_switch_flicking)

        # Set switch state and reset circuit time tracker
        # This must happen BEFORE the voltage updater is added
        # switch_is_closed.set_value(1)
        # circuit_time_tracker.set_value(0)
        # Show secondary current spike when switch closes
        # self.play(
        #     secondary_current_tracker.animate.set_value(spike_amplitude),
        #     run_time=0.25
        # )
        # self.play(
        #     secondary_current_tracker.animate.set_value(0),
        #     run_time=0.25
        # )
        
        # === VOLTAGE GRAPHS AND AC MODE TRANSITION ===
        # Create voltage graphs (lower left and lower right)
        graph_left_center = np.array([-5, -2.5, 0])
        graph_right_center = np.array([5, -2.5, 0])
        graph_width = 3.0
        graph_height = 2.0
        time_range = 24.0  # Increased to show more oscillations
        
        # Left graph (primary coil)
        axes_left = Axes(
            x_range=[0, time_range, 1],
            y_range=[-1.5, 1.5, 0.5],
            width=graph_width,
            height=graph_height,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        axes_left.move_to(graph_left_center)
        axes_left.fix_in_frame()
        axes_left_labels = VGroup(
            Tex("t", font_size=24, color=WHITE).set_color(PURPLE_A).next_to(axes_left.x_axis.get_end(), DOWN, buff=0.2),
            Tex("V", font_size=24, color=WHITE).set_color(TEAL).next_to(axes_left.y_axis.get_end(), LEFT, buff=0.2)
        )
        axes_left_labels.fix_in_frame()
        
        # Right graph (secondary coil)
        axes_right = Axes(
            x_range=[0, time_range, 1],
            y_range=[-1.5, 1.5, 0.5],
            width=graph_width,
            height=graph_height,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        axes_right.move_to(graph_right_center)
        axes_right.fix_in_frame()
        axes_right_labels = VGroup(
            Tex("t", font_size=24, color=WHITE).set_color(PURPLE_A).next_to(axes_right.x_axis.get_end(), DOWN, buff=0.2),
            Tex("V", font_size=24, color=WHITE).set_color(TEAL).next_to(axes_right.y_axis.get_end(), LEFT, buff=0.2)
        )
        axes_right_labels.fix_in_frame()
        
        # Voltage parameters
        # Coil turns: left = 4, right = 8, so ratio is 1:2
        # Faraday's law: V₁/N₁ = V₂/N₂ (same dΦ/dt for both coils)
        # Increased by 50%: 0.4 * 1.5 = 0.6
        V_max_left = 0.6  # Increased by 50%
        V_max_right = V_max_left * (num_coil_turns_right / num_coil_turns_left)  # 0.6 * (8/4) = 1.2
        V_dc = 0.5  # DC voltage level for primary coil
        
        # Voltage dots and trails (no permanent curves, just tails)
        origin_left = axes_left.coords_to_point(0, 0)
        origin_right = axes_right.coords_to_point(0, 0)
        
        voltage_dot_left = GlowDot(radius=0.15, color=TEAL, glow_factor=3.0)
        voltage_dot_left.move_to(origin_left)
        voltage_dot_left.fix_in_frame()
        voltage_trail_left = TracingTail(
            voltage_dot_left,
            time_traced=4.0,  # Reduced from 4.0 for performance
            stroke_width=(0, 5),
            stroke_opacity=(0, 0.8),
            stroke_color=TEAL
        )
        voltage_trail_left.fix_in_frame()
        
        voltage_dot_right = GlowDot(radius=0.15, color=TEAL, glow_factor=3.0)
        voltage_dot_right.move_to(origin_right)
        voltage_dot_right.fix_in_frame()
        voltage_trail_right = TracingTail(
            voltage_dot_right,
            time_traced=4.0,  # Reduced from 4.0 for performance
            stroke_width=(0, 5),
            stroke_opacity=(0, 0.8),
            stroke_color=TEAL
        )
        voltage_trail_right.fix_in_frame()
        
        # Track previous x positions to detect wrap-around
        previous_x_left = [axes_left.coords_to_point(0, 0)[0]]
        previous_x_right = [axes_right.coords_to_point(0, 0)[0]]
        
        # Updaters to hide trail when dot wraps around
        def update_voltage_trail_left_opacity(mob, dt):
            current_x = voltage_dot_left.get_center()[0]
            prev_x = previous_x_left[0]
            
            # Detect wrap-around: x position jumps backward significantly
            # (more than half the graph width indicates wrap-around)
            x_jump = prev_x - current_x
            if x_jump > graph_width / 2:
                # Wrap-around detected: clear the trail by clearing traced points
                if hasattr(mob, 'traced_points'):
                    mob.traced_points.clear()
                    mob.clear_points()  # Clear the visual path
            # Note: Trail will automatically rebuild as dot moves forward
            
            previous_x_left[0] = current_x
        
        def update_voltage_trail_right_opacity(mob, dt):
            current_x = voltage_dot_right.get_center()[0]
            prev_x = previous_x_right[0]
            
            # Detect wrap-around: x position jumps backward significantly
            # (more than half the graph width indicates wrap-around)
            x_jump = prev_x - current_x
            if x_jump > graph_width / 2:
                # Wrap-around detected: clear the trail by clearing traced points
                if hasattr(mob, 'traced_points'):
                    mob.traced_points.clear()
                    mob.clear_points()  # Clear the visual path
            # Note: Trail will automatically rebuild as dot moves forward
            
            previous_x_right[0] = current_x
        
        # Time tracker for voltage graphs (separate from circuit time)
        transformer_time_tracker = ValueTracker(0.0)
        # Higher frequency oscillation: period of 2 seconds (faster than before)
        omega_transformer = 2 * PI / 2.0  # Period of 2 seconds for AC (increased frequency)
        current_mode = ValueTracker(0)  # 0 = DC, 1 = AC
        
        # Track when AC mode starts (for proper time scaling)
        ac_mode_start_time = ValueTracker(0.0)
        
        voltage_start_time_left = 0.0
        voltage_start_time_right = 0.0
        
        # Single time updater - only increment time once per frame
        time_updater_dummy = Group()
        def update_time_once(mob, dt):
            transformer_time_tracker.increment_value(dt)
        time_updater_dummy.add_updater(update_time_once)
        self.add(time_updater_dummy)
        
        # Voltage dot updaters
        def update_voltage_dot_left(mob, dt):
            t_current = transformer_time_tracker.get_value()
            t_elapsed = t_current - voltage_start_time_left
            t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
            
            if current_mode.get_value() == 0:
                # DC mode: constant voltage
                V = V_dc
            else:
                # AC mode: sinusoidal - use elapsed time since AC mode started for proper scaling
                # Check switch state - if switch is open, voltage is zero
                if switch_is_closed.get_value() == 0:
                    V = 0.0
                else:
                    # For ideal transformer: voltage V = V_max * sin(ωt), current I = I_max * sin(ωt)
                    # Primary and secondary voltages are in phase (both sin), scaled by turns ratio
                    t_ac_elapsed = t_current - ac_mode_start_time.get_value()
                    V = V_max_left * np.sin(omega_transformer * t_ac_elapsed)  # Voltage: V = sin(ωt), in phase with current
            
            x = axes_left.coords_to_point(t_graph, 0)[0]
            y = axes_left.coords_to_point(0, V)[1]
            mob.move_to([x, y, 0])
        
        # Track switch state for voltage spike detection
        previous_switch_state_voltage = [switch_is_closed.get_value()]
        switch_spike_start_time = [None]  # When switch spike started (None if no spike)
        
        def update_voltage_dot_right(mob, dt):
            t_current = transformer_time_tracker.get_value()
            t_elapsed = t_current - voltage_start_time_right
            t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
            
            if current_mode.get_value() == 0:
                # DC mode: check for switch state changes (spikes)
                current_switch_state = switch_is_closed.get_value()
                
                # Detect switch opening (transition from closed to open)
                if current_switch_state == 0 and previous_switch_state_voltage[0] == 1:
                    # Switch just opened - start negative spike
                    switch_spike_start_time[0] = t_current
                    previous_switch_state_voltage[0] = current_switch_state
                # Detect switch closing (transition from open to closed)
                elif current_switch_state == 1 and previous_switch_state_voltage[0] == 0:
                    # Switch just closed - start positive spike
                    switch_spike_start_time[0] = t_current
                    previous_switch_state_voltage[0] = current_switch_state
                else:
                    previous_switch_state_voltage[0] = current_switch_state
                
                # Calculate voltage based on spike state
                if switch_spike_start_time[0] is not None:
                    spike_elapsed = t_current - switch_spike_start_time[0]
                    if spike_elapsed < spike_duration:
                        # Animate spike: rise to peak in first half, fall to zero in second half
                        if spike_elapsed < spike_duration / 2:
                            # Rising phase: 0 to peak
                            t = spike_elapsed / (spike_duration / 2)
                            # Determine spike direction based on switch state
                            if current_switch_state == 0:  # Switch is open (negative spike)
                                V = interpolate(0, -spike_amplitude * V_max_right, t)
                            else:  # Switch is closed (positive spike)
                                V = interpolate(0, spike_amplitude * V_max_right, t)
                        else:
                            # Falling phase: peak to 0
                            t = (spike_elapsed - spike_duration / 2) / (spike_duration / 2)
                            if current_switch_state == 0:  # Switch is open (negative spike)
                                V = interpolate(-spike_amplitude * V_max_right, 0, t)
                            else:  # Switch is closed (positive spike)
                                V = interpolate(spike_amplitude * V_max_right, 0, t)
                    else:
                        # Spike complete
                        V = 0.0
                        switch_spike_start_time[0] = None
                else:
                    # No spike - zero voltage in DC mode
                    V = 0.0
            else:
                # AC mode: sinusoidal - use elapsed time since AC mode started for proper scaling
                # Check switch state - if switch is open, voltage is zero
                if switch_is_closed.get_value() == 0:
                    V = 0.0
                else:
                    # For ideal transformer: voltage V = V_max * sin(ωt), current I = I_max * sin(ωt)
                    # Secondary voltage is in phase with primary voltage (both sin), scaled by turns ratio V₂/V₁ = N₂/N₁
                    t_ac_elapsed = t_current - ac_mode_start_time.get_value()
                    V = V_max_right * np.sin(omega_transformer * t_ac_elapsed)  # Voltage: V = sin(ωt), in phase with primary
            
            x = axes_right.coords_to_point(t_graph, 0)[0]
            y = axes_right.coords_to_point(0, V)[1]
            mob.move_to([x, y, 0])
        

        self.wait(3.5)  # ⏱️ t = 2:23.00

        # Ensure switch is closed before starting DC voltage tracking
        # This ensures DC current flows when voltage graph starts

        #     # Wait to ensure primary electron updater detects switch change and starts moving electrons
        #     # The updater runs every frame, so a small wait ensures it has processed the change
        #     self.wait(0.2)
        # else:
        #     # Switch is already closed, but ensure circuit_time_tracker is reset for fresh start
        #     circuit_time_tracker.set_value(0)
        #     self.wait(0.1)  # Brief wait to ensure updater processes the reset
        
        
        # Show DC voltage plot (tail only, no permanent line)

        # Animate in left graph
        self.play(
            DrawBorderThenFill(axes_left),
            DrawBorderThenFill(axes_left_labels),
            DrawBorderThenFill(axes_right),
            DrawBorderThenFill(axes_right_labels),
            run_time=1.0
        )  # ⏱️ t = 2:26.50

        self.play(FadeIn(voltage_dot_left), FadeIn(voltage_dot_right),run_time=0.5)  # ⏱️ t = 2:27.50
        self.add(voltage_trail_left)
        self.add(voltage_trail_right)
        # Add updaters to detect wrap-around and hide trails
        voltage_trail_left.add_updater(update_voltage_trail_left_opacity)
        voltage_trail_right.add_updater(update_voltage_trail_right_opacity)
        voltage_dot_left.add_updater(update_voltage_dot_left)
        voltage_start_time_left = transformer_time_tracker.get_value()
        voltage_dot_right.add_updater(update_voltage_dot_right)
        # Sync right graph start time with left graph so glowdots align on x-axis
        voltage_start_time_right = voltage_start_time_left

        # CRITICAL: Close switch BEFORE adding voltage updater to ensure synchronization
        if switch_is_closed.get_value() == 0:
            # Close switch with animation
            self.play(
                Rotate(switch_rod, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
                Rotate(switch_sphere2, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
                run_time=0.5
            )  # ⏱️ t = 2:28.00
            # Set switch state and reset circuit time tracker
            # This must happen BEFORE the voltage updater is added
            switch_is_closed.set_value(1)
            circuit_time_tracker.set_value(0)
            # Show secondary current spike when switch closes
            self.play(
                secondary_current_tracker.animate.set_value(spike_amplitude),
                run_time=0.25
            )  # ⏱️ t = 2:28.50
            self.play(
                secondary_current_tracker.animate.set_value(0),
                run_time=0.25
            )  # ⏱️ t = 2:28.75
        # Show DC voltage at 0 for secondary coil (tail only)
        self.wait(7.5)  # ⏱️ t = 2:29.00

        # Animate switching off the current (open switch)
        self.play(
            Rotate(switch_rod, -45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            Rotate(switch_sphere2, -45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            run_time=0.5
        )  # ⏱️ t = 2:36.50
        switch_is_closed.set_value(0)
        circuit_time_tracker.set_value(1)
        self.play(
            secondary_current_tracker.animate.set_value(-spike_amplitude),
            run_time=0.25
        )  # ⏱️ t = 2:37.00
        self.play(
            secondary_current_tracker.animate.set_value(0),
            run_time=0.25
        )  # ⏱️ t = 2:37.25

        # Pause the plot (but don't reset time tracker - keep same time scale)
        voltage_dot_left.clear_updaters()
        voltage_dot_right.clear_updaters()
        # Don't reset transformer_time_tracker - keep the same time scale for continuity
        
        # Pause all electron movement before switching to AC
        primary_electrons.clear_updaters()
        secondary_electrons.clear_updaters()
        
        # HazeAround battery
        battery_group = Group(battery_line1, battery_line2, battery_line3, battery_line4, battery_connecting_line, battery_plus, battery_minus)
        self.play(HazeAround(battery_group, run_time=1.0))  # ⏱️ t = 2:37.50
        self.wait(0.5)  # ⏱️ t = 2:38.50
        
        
        # Animate out battery (including connecting line)
        self.play(FadeOut(battery_group), run_time=1)  # ⏱️ t = 2:39.00
        
        # Create AC voltage source symbol (circle with sinusoidal curve)
        # Make it 40% smaller: 0.6 * 0.6 = 0.36
        ac_source_radius = 0.36
        ac_source_circle = Circle(
            radius=ac_source_radius,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        )
        ac_source_circle.move_to(battery_position).shift(0.1*RIGHT)
        ac_source_circle.fix_in_frame()
        
        # Sinusoidal curve inside circle
        num_wave_points = 50
        wave_points = []
        for i in range(num_wave_points):
            t = i / (num_wave_points - 1)
            x_local = (t - 0.5) * ac_source_radius * 1.6  # Slightly wider than circle
            y_local = 0.5 * ac_source_radius * np.sin(2 * PI * t)  # 2 cycles
            wave_points.append([x_local, y_local, 0])
        
        ac_source_wave = VMobject()
        ac_source_wave.set_points_as_corners(wave_points)
        ac_source_wave.set_stroke(color=TEAL, width=4)
        ac_source_wave.move_to(battery_position).shift(0.1*RIGHT)
        ac_source_wave.fix_in_frame()
        
        ac_source_symbol = Group(ac_source_circle, ac_source_wave)
        
        # Fade in AC voltage source
        self.play(FadeIn(ac_source_symbol), run_time=1)  # ⏱️ t = 2:40.00
        self.wait(0.3)  # ⏱️ t = 2:41.00
        
        # Animate graph glowdots back to t=0 before closing switch
        # Get current positions
        current_t_left = (transformer_time_tracker.get_value() - voltage_start_time_left) % time_range
        current_t_right = (transformer_time_tracker.get_value() - voltage_start_time_right) % time_range
        
        # Animate moving back to t=0
        self.play(
            voltage_dot_left.animate.move_to(axes_left.coords_to_point(0, 0)),
            voltage_dot_right.animate.move_to(axes_right.coords_to_point(0, 0)),
            run_time=0.5
        )  # ⏱️ t = 2:41.30
        
        # Reset graph glowdots to start position
        voltage_start_time_left = transformer_time_tracker.get_value()
        voltage_start_time_right = transformer_time_tracker.get_value()
        
        # Close switch to start AC current
        self.play(
            Rotate(switch_rod, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            Rotate(switch_sphere2, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            run_time=0.5
        )  # ⏱️ t = 2:41.80
        switch_is_closed.set_value(1)
        circuit_time_tracker.set_value(0)
        # self.play(
        #     secondary_current_tracker.animate.set_value(spike_amplitude),
        #     run_time=0.25
        # )
        # self.play(
        #     secondary_current_tracker.animate.set_value(0),
        #     run_time=0.25
        # )
        
        # Wait for switch to fully close before starting AC mode
        self.wait(0.01)  # ⏱️ t = 2:42.30
        
        # Switch to AC mode AFTER switch is closed
        # Set mode and start time together, then add all updaters simultaneously
        # This ensures everything starts at the same time (no glitch)
        current_mode.set_value(1)
        # Record when AC mode starts for proper time scaling - set AFTER switch closes
        ac_mode_start_time.set_value(transformer_time_tracker.get_value())
        
        # Store current electron positions as base positions for AC oscillation
        # This ensures electrons start oscillating from wherever they are (no jump)
        # Use a more comprehensive search to find accurate positions
        # IMPORTANT: Do NOT redistribute electrons here - keep their current positions to prevent jumping
        for i, electron in enumerate(primary_electrons):
            # Get current position and find corresponding t value
            current_pos = electron.get_center()
            # Find closest t value on path to current position
            # Use full range to include complete path (0.001 to 0.999 to match buffer_zone)
            best_t = primary_electron_positions[i]['t']
            min_dist = float('inf')
            for test_t in np.linspace(0.001, 0.999, 300):  # More samples for better accuracy
                test_pos = get_electron_path_point(test_t)
                dist = np.linalg.norm(test_pos - current_pos)
                if dist < min_dist:
                    min_dist = dist
                    best_t = test_t
            # Update base position to current position (don't clip, use exact found value)
            primary_electron_positions[i]['t'] = best_t
            # Update electron position to match the found t value to prevent jumping
            electron.move_to(get_electron_path_point(primary_electron_positions[i]['t']))
        
        for i, electron in enumerate(secondary_electrons):
            # Get current position and find corresponding t value
            current_pos = electron.get_center()
            # Find closest t value on path to current position
            # Use full range to include complete path (0.001 to 0.999 to match buffer_zone)
            best_t = secondary_electron_positions[i]['t']
            min_dist = float('inf')
            for test_t in np.linspace(0.001, 0.999, 300):  # More samples for better accuracy
                test_pos = get_secondary_electron_path_point(test_t)
                dist = np.linalg.norm(test_pos - current_pos)
                if dist < min_dist:
                    min_dist = dist
                    best_t = test_t
            # Update base position to current position (don't clip, use exact found value)
            secondary_electron_positions[i]['t'] = best_t
            # Update electron position to match the found t value to prevent jumping
            electron.move_to(get_secondary_electron_path_point(secondary_electron_positions[i]['t']))
        
        # Update primary electrons for AC mode (oscillation)
        def update_primary_electrons_AC(mob, dt):
            # Check switch state - stop animation if switch is open
            if switch_is_closed.get_value() == 0:
                return
            
            t_current = transformer_time_tracker.get_value()
            # Use elapsed time since AC mode started for proper scaling
            # For ideal transformer: voltage V = A sin(ωt), charge Q = -A/ω cos(ωt)
            # Electron position represents charge, so use -cos(ωt)
            t_ac_elapsed = t_current - ac_mode_start_time.get_value()
            charge_phase = -np.cos(omega_transformer * t_ac_elapsed)  # Charge: Q = -A/ω cos(ωt)
            # Reduced oscillation: 75% reduction from 0.15 = 0.0375
            oscillation_amplitude = 0.0375
            
            # Minimal buffer zone to allow full path coverage
            buffer_zone = 0.001
            t_min = buffer_zone
            t_max = 1.0 - buffer_zone
            
            # Ensure electrons are evenly spaced initially (only once, not every frame)
            num_electrons = len(mob)
            if num_electrons > 1:
                # Check if we need to redistribute base positions (only once when updater starts)
                # Use a flag to track if redistribution has happened
                if not hasattr(update_primary_electrons_AC, '_redistributed'):
                    # Redistribute base positions evenly
                    for i in range(num_electrons):
                        t_base_even = (i / num_electrons) * (t_max - t_min) + t_min
                        primary_electron_positions[i]['t'] = t_base_even
                    update_primary_electrons_AC._redistributed = True
                
                # Oscillate around stored base positions
                for i, electron in enumerate(mob):
                    t_base = primary_electron_positions[i]['t']
                    t_offset = oscillation_amplitude * charge_phase
                    t_current = t_base + t_offset
                    # Wrap around instead of clipping to maintain even distribution
                    if t_current < t_min:
                        t_current = t_max - (t_min - t_current)
                    elif t_current > t_max:
                        t_current = t_min + (t_current - t_max)
                    
                    new_pos = get_electron_path_point(t_current)
                    electron.move_to(new_pos)
            else:
                # Single electron case
                pos_info = primary_electron_positions[0]
                t_base = pos_info['t']
                t_offset = oscillation_amplitude * charge_phase
                t_current = t_base + t_offset
                t_current = np.clip(t_current, t_min, t_max)
                new_pos = get_electron_path_point(t_current)
                mob[0].move_to(new_pos)
        
        # Update secondary electrons for AC mode (oscillation)
        def update_secondary_electrons_AC(mob, dt):
            # Check switch state - stop animation if switch is open
            if switch_is_closed.get_value() == 0:
                return
            
            t_current = transformer_time_tracker.get_value()
            # Use elapsed time since AC mode started for proper scaling
            t_ac_elapsed = t_current - ac_mode_start_time.get_value()
            # For ideal transformer: voltage V = A sin(ωt), charge Q = (N1/N2) * (-A/ω) cos(ωt) for secondary
            # Electron position represents charge, so use -cos(ωt) with amplitude scaled by (N1/N2)
            charge_phase = -np.cos(omega_transformer * t_ac_elapsed)  # Charge: Q = -A/ω cos(ωt)
            turns_ratio = num_coil_turns_left / num_coil_turns_right  # N1/N2
            # Reduced oscillation: 75% reduction from 0.15 = 0.0375, scaled by turns ratio
            oscillation_amplitude = 0.0375 * turns_ratio **2
            
            # Minimal buffer zone to allow full path coverage
            buffer_zone = 0.001
            t_min = buffer_zone
            t_max = 1.0 - buffer_zone
            
            # Ensure electrons are evenly spaced initially (only once, not every frame)
            num_electrons = len(mob)
            if num_electrons > 1:
                # Check if we need to redistribute base positions (only once when updater starts)
                # Use a flag to track if redistribution has happened
                if not hasattr(update_secondary_electrons_AC, '_redistributed'):
                    # Redistribute base positions evenly
                    for i in range(num_electrons):
                        t_base_even = (i / num_electrons) * (t_max - t_min) + t_min
                        secondary_electron_positions[i]['t'] = t_base_even
                    update_secondary_electrons_AC._redistributed = True
                
                # Oscillate around stored base positions
                for i, electron in enumerate(mob):
                    t_base = secondary_electron_positions[i]['t']
                    t_offset = oscillation_amplitude * charge_phase
                    t_current = t_base + t_offset
                    # Wrap around instead of clipping to maintain even distribution
                    if t_current < t_min:
                        t_current = t_max - (t_min - t_current)
                    elif t_current > t_max:
                        t_current = t_min + (t_current - t_max)
                    
                    new_pos = get_secondary_electron_path_point(t_current)
                    electron.move_to(new_pos)
            else:
                # Single electron case
                pos_info = secondary_electron_positions[0]
                t_base = pos_info['t']
                t_offset = oscillation_amplitude * charge_phase
                t_current = t_base + t_offset
                t_current = np.clip(t_current, t_min, t_max)
                new_pos = get_secondary_electron_path_point(t_current)
                mob[0].move_to(new_pos)
        
        # DO NOT redistribute electrons here - they were already positioned above
        # The redistribution would cause them to jump to new positions
        # Set redistribution flags to True BEFORE adding updaters to prevent redistribution on first frame
        # This ensures electrons start from their current positions without jumping
        update_primary_electrons_AC._redistributed = True
        update_secondary_electrons_AC._redistributed = True
        
        # Update magnetic field for AC mode (alternating)
        def update_field_arrows_AC(mob, dt):
            # Check switch state - if switch is open, set field to zero
            if switch_is_closed.get_value() == 0:
                # Switch is open: set all arrows to zero opacity (invisible)
                for arrow in mob.submobjects:
                    if hasattr(arrow, 'set_opacity'):
                        arrow.set_opacity(0)
                return
            
            t_current = transformer_time_tracker.get_value()
            # Use elapsed time since AC mode started for proper scaling
            t_ac_elapsed = t_current - ac_mode_start_time.get_value()
            
            # AC current: I = I_max * sin(ωt)
            # Magnetic field: B ∝ I = B_max * sin(ωt)
            # Field direction follows right-hand rule: when current is positive, field points one way;
            # when current is negative, field points opposite way
            current_phase = np.sin(omega_transformer * t_ac_elapsed)
            field_strength = abs(current_phase)  # Field magnitude
            # field_direction: +1 when current is positive, -1 when negative
            # This correctly alternates field direction with current (right-hand rule)
            field_direction = 1 if current_phase >= 0 else -1  # Direction
            
            # Opacity: should be 0 only when field amplitude is 0 (when sin(ωt) = 0)
            # Opacity should be maximum when field amplitude is maximum (when sin(ωt) = ±1)
            # So opacity = field_strength = |sin(ωt)|
            # But ensure opacity is exactly 0.0 when field_strength is very small (below threshold)
            opacity_threshold = 0.001  # Below this, set opacity to exactly 0
            if field_strength < opacity_threshold:
                opacity = 0.0
            else:
                opacity = field_strength
            
            # Update existing arrows instead of recreating them (much faster)
            # If arrows don't exist yet, create them
            if len(mob.submobjects) == 0:
                # First time: create all arrows
                for info in arrow_info:
                    base_position = info['base_position']
                    path_direction = info['path_direction']
                    arrow_length = info['arrow_length']
                    
                    # Calculate arrow end position based on AC field strength and direction
                    current_arrow_length = arrow_length * field_strength
                    arrow_end = base_position + path_direction * current_arrow_length * field_direction
                    
                    # Only create arrow if field strength is significant
                    if field_strength > 0.01:
                        # Create new arrow (3D arrowhead, 2D faded tail)
                        field_arrow = SimpleFieldArrow3D(
                            start=base_position,
                            end=arrow_end,
                            color=field_color,
                            arrow_tip_height=0.15,
                            arrow_tip_radius=0.06,
                            tail_stroke_width=2.0,
                            num_tail_segments=3  # Reduced from 5 for performance
                        )
                        field_arrow.apply_depth_test()
                        field_arrow.set_opacity(opacity)
                        mob.add(field_arrow)
            else:
                # Update existing arrows
                for i, info in enumerate(arrow_info):
                    base_position = info['base_position']
                    path_direction = info['path_direction']
                    arrow_length = info['arrow_length']
                    
                    # Calculate arrow end position based on AC field strength and direction
                    current_arrow_length = arrow_length * field_strength
                    arrow_end = base_position + path_direction * current_arrow_length * field_direction
                    
                    # Update existing arrow if it exists
                    if i < len(mob.submobjects):
                        field_arrow = mob.submobjects[i]
                        if field_strength > 0.01:
                            # Update arrow position and opacity
                            field_arrow.update_arrow(base_position, arrow_end)
                            field_arrow.set_opacity(opacity)
                        else:
                            # Make invisible but keep the arrow object - set opacity to exactly 0.0
                            field_arrow.set_opacity(0.0)
        
        # Update meter to respond to AC voltage in secondary coil
        # The meter should track the AC voltage/current in the secondary coil
        def update_meter_AC(mob, dt):
            # Check switch state - if switch is open, meter shows zero
            if switch_is_closed.get_value() == 0:
                secondary_current_tracker.set_value(0)
                return
            
            t_current = transformer_time_tracker.get_value()
            # Use elapsed time since AC mode started for proper scaling
            t_ac_elapsed = t_current - ac_mode_start_time.get_value()
            # AC voltage in secondary: V = V_max_right * sin(ωt) (in phase with primary, matches electron motion)
            # AC current is proportional to voltage: I ∝ V
            # Normalize to -1 to 1 range for meter
            V_ac = V_max_right * np.sin(omega_transformer * t_ac_elapsed)  # Voltage: V = sin(ωt), in phase with primary
            # Scale to meter range: V_max_right = 1.2, so normalize by 1.2
            current_value = V_ac / V_max_right  # This gives -1 to 1
            current_value = np.clip(current_value, -1, 1)
            
            # Update secondary_current_tracker so meter responds
            secondary_current_tracker.set_value(current_value)
        
        # Add ALL updaters together AFTER mode is set and switch is closed
        # This ensures everything starts simultaneously (no glitch)
        # Replace DC updaters with AC updaters (restart electron movement)
        primary_electrons.add_updater(update_primary_electrons_AC)
        secondary_electrons.add_updater(update_secondary_electrons_AC)
        
        # Update field arrows updater for AC mode
        field_arrows.clear_updaters()
        field_arrows.add_updater(update_field_arrows_AC)
        
        # Add updater to meter (it will update secondary_current_tracker which triggers update_current_bar)
        meter_updater_dummy = Group()  # Dummy mobject for updater
        meter_updater_dummy.add_updater(update_meter_AC)
        self.add(meter_updater_dummy)
        
        # Restart voltage dot updaters for AC mode (keep same time scale)
        voltage_dot_left.add_updater(update_voltage_dot_left)
        voltage_dot_right.add_updater(update_voltage_dot_right)
        # Don't reset voltage_start_time - keep it the same so time scale is continuous
        
        # Continue showing AC mode with voltage plots
        self.wait(4.0)  # ⏱️ t = 2:42.31
        
        # === STORYBOARD CONTINUATION ===
        # Pause
        self.wait(1.0)  # ⏱️ t = 2:46.31
        
        # Highlight right side graph curve
        right_graph_highlight = create_3d_wire_highlight(
            Group(voltage_trail_right),  # Use trail as reference for highlight
            highlight_color=YELLOW,
            glow_radius=0.15,
            num_layers=4,
            max_opacity=0.6
        )
        # Actually, for 2D graph, use HazeAround instead
        # self.play(HazeAround(Group(axes_right, voltage_dot_right, voltage_trail_right), run_time=1.0))
        # self.wait(0.5)
        
        # # Highlight left side graph curve
        # self.play(HazeAround(Group(axes_left, voltage_dot_left, voltage_trail_left), run_time=1.0))
        # self.wait(0.5)
        
        # Highlight right coil (same way as earlier in scene)
        secondary_wire_highlight = create_3d_wire_highlight(
            secondary_wire_tubes,
            highlight_color=YELLOW,
            glow_radius=0.12,
            num_layers=4,
            max_opacity=0.5
        )
        # self.play(FadeIn(secondary_wire_highlight), run_time=0.5)
        # self.play(FadeOut(secondary_wire_highlight), run_time=0.5)
        # self.wait(0.3)
        
        # Highlight left coil (same way as earlier in scene)
        primary_wire_highlight = create_3d_wire_highlight(
            primary_wire_tubes,
            highlight_color=YELLOW,
            glow_radius=0.12,
            num_layers=4,
            max_opacity=0.5
        )
        # self.play(FadeIn(primary_wire_highlight), run_time=0.5)
        # self.play(FadeOut(primary_wire_highlight), run_time=0.5)
        # self.wait(0.3)
        
        # Pause
        self.wait(15.0)  # ⏱️ t = 2:47.31
        
        # Individually highlight each turn in the left coil one after the other (quickly)
        # The left coil has 4 turns
        num_turns_left = num_coil_turns_left
        num_segments_per_turn_left = len(primary_wire_tubes.submobjects) // num_turns_left
        
        for turn_idx in range(num_turns_left):
            # Get segments for this turn
            start_segment = turn_idx * num_segments_per_turn_left
            end_segment = min((turn_idx + 1) * num_segments_per_turn_left, len(primary_wire_tubes.submobjects))
            turn_segments = Group(*primary_wire_tubes.submobjects[start_segment:end_segment])
            
            # Create highlight for this turn
            turn_highlight = create_3d_wire_highlight(
                turn_segments,
                highlight_color=YELLOW,
                glow_radius=0.12,
                num_layers=4,
                max_opacity=0.6
            )
            self.play(FadeIn(turn_highlight), run_time=0.2)  # ⏱️ t = 3:02.31
            self.play(FadeOut(turn_highlight), run_time=0.2)  # ⏱️ t = 3:02.51
        
        # Individually highlight each turn in the right coil one after the other (quickly)
        # The right coil has 8 turns
        num_turns_right = num_coil_turns_right
        num_segments_per_turn_right = len(secondary_wire_tubes.submobjects) // num_turns_right
        
        for turn_idx in range(num_turns_right):
            # Get segments for this turn
            start_segment = turn_idx * num_segments_per_turn_right
            end_segment = min((turn_idx + 1) * num_segments_per_turn_right, len(secondary_wire_tubes.submobjects))
            turn_segments = Group(*secondary_wire_tubes.submobjects[start_segment:end_segment])
            
            # Create highlight for this turn
            turn_highlight = create_3d_wire_highlight(
                turn_segments,
                highlight_color=YELLOW,
                glow_radius=0.12,
                num_layers=4,
                max_opacity=0.6
            )
            self.play(FadeIn(turn_highlight), run_time=0.2)  # ⏱️ t = 3:02.71
            self.play(FadeOut(turn_highlight), run_time=0.2)  # ⏱️ t = 3:02.91
        
        self.wait(0.3)  # ⏱️ t = 3:03.11
        
        # Pause
        self.wait(5)  # ⏱️ t = 3:03.41

        for turn_idx in range(num_turns_right):
            # Get segments for this turn
            start_segment = turn_idx * num_segments_per_turn_right
            end_segment = min((turn_idx + 1) * num_segments_per_turn_right, len(secondary_wire_tubes.submobjects))
            turn_segments = Group(*secondary_wire_tubes.submobjects[start_segment:end_segment])
            
            # Create highlight for this turn
            turn_highlight = create_3d_wire_highlight(
                turn_segments,
                highlight_color=YELLOW,
                glow_radius=0.12,
                num_layers=4,
                max_opacity=0.6
            )
            self.play(FadeIn(turn_highlight), run_time=0.1)  # ⏱️ t = 3:08.41
            self.play(FadeOut(turn_highlight), run_time=0.1)  # ⏱️ t = 3:08.51
        

        self.wait(4)  # ⏱️ t = 3:08.61
        # Highlight magnetic field vectors (like earlier in the scene)
        # Force updater to run once to ensure arrows are created/updated
        self.wait(0.01)  # ⏱️ t = 3:12.61
        
        # Create highlights for all visible field arrows
        field_arrow_highlights = create_3d_field_arrow_highlight(
            field_arrows, 
            highlight_color=YELLOW, 
            glow_radius=0.08, 
            num_layers=3, 
            max_opacity=0.4
        )
        # Fade in the highlights
        # self.play(FadeIn(field_arrow_highlights), run_time=0.25)
        # self.wait(0.3)
        # # Fade out the highlights
        # self.play(FadeOut(field_arrow_highlights), run_time=0.25)

        self.wait(6)  # ⏱️ t = 3:12.62
        # Ensure switch is closed (rotated up) before showing Faraday's equation
        # if switch_is_closed.get_value() == 0:
        #     # Switch is open, close it (rotate up by 45 degrees)
        #     self.play(
        #         Rotate(switch_rod, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
        #         Rotate(switch_sphere2, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
        #         run_time=0.5
        #     )
        #     switch_is_closed.set_value(1)
        #     circuit_time_tracker.set_value(0)
        
        # Write Faraday's equation: \mathcal{E}_2 = -N_2 d\phi/dt to the right of the right coil
        faraday_equation_2 = Tex(
            r"\mathcal{E}_2 = -N_2 \frac{d\phi}{dt}",
            font_size=28,
            color=WHITE,
            isolate=["N_2"],  # Isolate N_2 for easy access
            t2c={
                r"\mathcal{E}_2": TEAL,
                r"\phi": PURPLE_A,
            }
        )
        # Position to the right of the right coil (moved left and down slightly)
        right_coil_center = transformer_center + RIGHT * (frame_size/2)
        faraday_equation_2.move_to(right_coil_center + RIGHT * 1.5)
        faraday_equation_2.fix_in_frame()
        self.play(FadeInByLetter(faraday_equation_2), run_time=1)  # ⏱️ t = 3:18.62
        self.wait(3)  # ⏱️ t = 3:19.62
        
        # Animate switch opening with electron response (like earlier in scene for DC)
        # Open switch - this stops the current in the left coil
        self.play(
            Rotate(switch_rod, -45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            Rotate(switch_sphere2, -45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            run_time=0.5
        )  # ⏱️ t = 3:22.62
        switch_is_closed.set_value(0)
        circuit_time_tracker.set_value(1)
        
        # Show secondary coil current spike (negative) and magnetic field response
        # The updaters will handle the animations automatically
        self.play(
            secondary_current_tracker.animate.set_value(-spike_amplitude),
            run_time=0.25
        )  # ⏱️ t = 3:23.12
        self.play(
            secondary_current_tracker.animate.set_value(0),
            run_time=0.25
        )  # ⏱️ t = 3:23.37
        
        # Pause to show the response
        # self.wait(2.0)
        
        # Pause entire animation
        # Stop all updaters temporarily
        voltage_dot_left.clear_updaters()
        voltage_dot_right.clear_updaters()
        primary_electrons.clear_updaters()
        secondary_electrons.clear_updaters()
        field_arrows.clear_updaters()
        if 'meter_updater_dummy' in locals():
            meter_updater_dummy.clear_updaters()
        
        # Create new coil with 12 turns (same dimensions, same height) before fading out old one
        num_coil_turns_right_new = 12
        secondary_wire_tubes_new = create_spiral_wire('right', num_turns=num_coil_turns_right_new)
        secondary_wire_tubes_new.set_opacity(1.0)  # Make it fully visible like other wires
        
        # Simultaneously fade out electrons briefly
        self.play(
            FadeOut(primary_electrons),
            FadeOut(secondary_electrons),
            run_time=0.5
        )  # ⏱️ t = 3:23.62
        self.play(
            FadeIn(primary_wire_tubes),
            FadeIn(secondary_wire_tubes),
            FadeIn(left_wire_lines),
            FadeIn(right_wire_lines),
            FadeIn(right_loop),  # Wires around the meter
            run_time=0.5
        )  # ⏱️ t = 3:24.12
        self.wait(0.5)  # ⏱️ t = 3:24.62
        
        # Fade out old coil
        self.play(FadeOut(secondary_wire_tubes), run_time=1)  # ⏱️ t = 3:25.12
        # self.wait(0.5)
        # Fade in new coil (same color as wires - white/copper color)
        self.play(FadeIn(secondary_wire_tubes_new), run_time=1)  # ⏱️ t = 3:26.12
        
        # Replace old coil with new coil
        # self.remove(secondary_wire_tubes)
        # secondary_wire_tubes = secondary_wire_tubes_new
        # self.add(secondary_wire_tubes)
        

        # Close switch to start updated circuit animation
        # self.play(
        #     Rotate(switch_rod, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
        #     Rotate(switch_sphere2, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
        #     run_time=0.5
        # )
        # switch_is_closed.set_value(1)
        # circuit_time_tracker.set_value(0)
        # self.wait(0.3)
        
        # FlashAround N_2 while simultaneously highlighting the right side coil
        N_2_part = faraday_equation_2["N_2"]  # N_2 part of the equation
        secondary_coil_highlight = create_3d_wire_highlight(
            secondary_wire_tubes,
            highlight_color=YELLOW,
            glow_radius=0.12,
            num_layers=4,
            max_opacity=0.5
        )
        # self.play(
        #     FlashAround(N_2_part, color=YELLOW, run_time=1.0),
        #     FadeIn(secondary_coil_highlight),
        #     run_time=1.0
        # )
        # self.play(FadeOut(secondary_coil_highlight), run_time=0.5)
        # self.wait(1.0)
        
        # Individually highlight each turn in the right coil one after the other (quickly)
        # The right coil has 8 turns, so we need to highlight each turn
        # Each turn is a portion of the spiral wire
        num_turns_right = 8
        num_segments_per_turn = len(secondary_wire_tubes.submobjects) // num_turns_right
        
        for turn_idx in range(num_turns_right):
            # Get segments for this turn
            start_segment = turn_idx * num_segments_per_turn
            end_segment = min((turn_idx + 1) * num_segments_per_turn, len(secondary_wire_tubes.submobjects))
            turn_segments = Group(*secondary_wire_tubes.submobjects[start_segment:end_segment])
            
            # Create highlight for this turn
            turn_highlight = create_3d_wire_highlight(
                turn_segments,
                highlight_color=YELLOW,
                glow_radius=0.12,
                num_layers=4,
                max_opacity=0.6
            )
            # self.play(FadeIn(turn_highlight), run_time=0.2)
            # self.play(FadeOut(turn_highlight), run_time=0.2)
        
        # Long pause
        # Fade out all circuit wires
        self.play(
            FadeOut(primary_wire_tubes),
            FadeOut(secondary_wire_tubes_new),
            FadeOut(left_wire_lines),
            FadeOut(right_wire_lines),
            FadeOut(right_loop),  # Wires around the meter
            run_time=0.5
        )  # ⏱️ t = 3:27.12
                
        # (New coil was already created and swapped in earlier, so we don't need to do it again here)
        
        # Animate graph glowdots back to t=0 before starting new coil AC animation
        # Get current positions on graphs
        current_t_left = (transformer_time_tracker.get_value() - voltage_start_time_left) % time_range
        current_t_right = (transformer_time_tracker.get_value() - voltage_start_time_right) % time_range
        
        # Get current voltage values
        if current_mode.get_value() == 0:
            V_left_current = V_dc
            V_right_current = 0.0
        else:
            t_ac_elapsed = transformer_time_tracker.get_value() - ac_mode_start_time.get_value()
            # For ideal transformer: voltage V = V_max * sin(ωt), in phase with current
            V_left_current = V_max_left * np.sin(omega_transformer * t_ac_elapsed)
            # Secondary voltage is in phase with primary (both sin), scaled by turns ratio
            V_right_current = V_max_right * np.sin(omega_transformer * t_ac_elapsed)
        
        # Animate moving back to t=0
        self.play(
            voltage_dot_left.animate.move_to(axes_left.coords_to_point(0, 0)),
            voltage_dot_right.animate.move_to(axes_right.coords_to_point(0, 0)),
            run_time=0.5
        )  # ⏱️ t = 3:27.62
        
        # Reset graph glowdots to start position
        voltage_start_time_left = transformer_time_tracker.get_value()
        voltage_start_time_right = transformer_time_tracker.get_value()
        
        # Update the global variable for number of turns (used by get_spiral_point)
        num_coil_turns_right = num_coil_turns_right_new
        
        # Update extension endpoints for new coil (they depend on coil geometry)
        # Recalculate right_top_extension_start and right_bottom_extension_start
        right_top_extension_start = get_spiral_point(1.0, 'right')
        right_bottom_extension_start = get_spiral_point(0.0, 'right')
        extension_dir_top = RIGHT.copy()
        extension_dir_bottom = RIGHT.copy()
        right_top_extension_end = right_top_extension_start + extension_dir_top * extension_length
        right_bottom_extension_end = right_bottom_extension_start + extension_dir_bottom * extension_length
        
        # Update voltage maximum for new turns ratio
        # New ratio: 12/4 = 3, so V_max_right should be 3x V_max_left
        V_max_right = V_max_left * 3  # 0.6 * 3 = 1.8
        
        # Update meter updater to use new V_max_right
        def update_meter_AC_new(mob, dt):
            # Check switch state - if switch is open, meter shows zero
            if switch_is_closed.get_value() == 0:
                secondary_current_tracker.set_value(0)
                return
            
            t_current = transformer_time_tracker.get_value()
            # Use elapsed time since AC mode started for proper scaling
            t_ac_elapsed = t_current - ac_mode_start_time.get_value()
            # AC voltage in secondary: V = V_max_right * sin(ωt) (in phase with primary, with new V_max_right)
            V_ac = V_max_right * np.sin(omega_transformer * t_ac_elapsed)  # Voltage: V = sin(ωt), in phase with primary
            # Normalize to -1 to 1 range for meter
            current_value = V_ac / V_max_right  # This gives -1 to 1
            current_value = np.clip(current_value, -1, 1)
            # Update secondary_current_tracker so meter responds
            secondary_current_tracker.set_value(current_value)
        
        # Recreate electrons with higher density for AC mode with new coil
        # Fade out old electrons quickly
        # self.play(
        #     FadeOut(primary_electrons),
        #     FadeOut(secondary_electrons),
        #     # FadeOut(primary_trails),
        #     # FadeOut(secondary_trails),
        #     run_time=0.2
        # )
        # self.remove(primary_trails, secondary_trails)
        
        # Create new electrons with higher density
        num_electrons_ac = 35  # Increased from 20 for more density
        # Use minimal buffer zone to allow full path coverage
        buffer_zone = 0.001
        t_min = buffer_zone
        t_max = 1.0 - buffer_zone
        
        # Recreate primary electrons
        primary_electrons = Group()
        primary_electron_positions = []
        primary_trails = Group()
        
        for i in range(num_electrons_ac):
            if num_electrons_ac > 1:
                # Distribute evenly from t_min to t_max
                t = t_min + (i / (num_electrons_ac - 1)) * (t_max - t_min)
            else:
                t = 0.5
            
            electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=8.0)
            electron.move_to(get_electron_path_point(t))
            electron.apply_depth_test()
            electron.set_shading(0, 0, 0)
            primary_electrons.add(electron)
            primary_electron_positions.append({'t': t})
            
            trail = TracingTail(
                electron,
                time_traced=0.3,  # Reduced from 0.5 for performance
                stroke_width=(electron_radius * 2, 6),
                stroke_opacity=(0, 1),
                stroke_color=electron_color
            )
            trail.apply_depth_test()
            primary_trails.add(trail)
        
        # Recreate secondary electrons
        secondary_electrons = Group()
        secondary_electron_positions = []
        secondary_trails = Group()
        
        for i in range(num_electrons_ac):
            if num_electrons_ac > 1:
                t = t_min + (i / (num_electrons_ac - 1)) * (t_max - t_min)
            else:
                t = 0.5
            
            electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=8.0)
            electron.move_to(get_secondary_electron_path_point(t))
            electron.apply_depth_test()
            electron.set_shading(0, 0, 0)
            secondary_electrons.add(electron)
            secondary_electron_positions.append({'t': t})
            
            trail = TracingTail(
                electron,
                time_traced=0.3,  # Reduced from 0.5 for performance
                stroke_width=(electron_radius * 2, 6),
                stroke_opacity=(0, 1),
                stroke_color=electron_color
            )
            trail.apply_depth_test()
            secondary_trails.add(trail)
        
        # Update position tracking variables for new electron count
        current_primary_electron_positions = [pos_info['t'] for pos_info in primary_electron_positions]
        primary_movement_start_positions = current_primary_electron_positions.copy()
        
        # Add electrons and trails to scene (invisible initially)
        self.add(primary_trails, secondary_trails)
        
        # Fade in electrons again quickly
            # FadeIn(primary_trails),
            # FadeIn(secondary_trails),
            # FadeOut(secondary_wire_tubes),
        self.play(
            FadeIn(primary_electrons),
            FadeIn(secondary_electrons),
            run_time=0.5
        )  # ⏱️ t = 3:28.12
        
        # Close switch to start AC current with new coil
        # Ensure switch is open first, then close it
        if switch_is_closed.get_value() == 0:
            # Switch is open, close it to start AC current
            self.play(
                Rotate(switch_rod, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
                Rotate(switch_sphere2, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
                run_time=0.5
            )  # ⏱️ t = 3:28.62
            switch_is_closed.set_value(1)
            circuit_time_tracker.set_value(0)
            # self.play(
            #     secondary_current_tracker.animate.set_value(spike_amplitude),
            #     run_time=0.25
            # )
            # self.play(
            #     secondary_current_tracker.animate.set_value(0),
            #     run_time=0.25
            # )
            # Reset AC mode start time when switch closes during AC mode
            # This ensures AC animation starts fresh from t=0 when switch closes
            if current_mode.get_value() == 1:
                ac_mode_start_time.set_value(transformer_time_tracker.get_value())
            self.wait(0.1)  # ⏱️ t = 3:29.12
        
        # Find current electron positions and set as base positions to prevent jumping
        # Electrons were just recreated, so find their current positions on the path
        buffer_zone = 0.001
        t_min = buffer_zone
        t_max = 1.0 - buffer_zone
        num_primary = len(primary_electrons)
        num_secondary = len(secondary_electrons)
        
        # Find current positions for primary electrons
        for i, electron in enumerate(primary_electrons):
            current_pos = electron.get_center()
            best_t = primary_electron_positions[i]['t']  # Start with stored value
            min_dist = float('inf')
            for test_t in np.linspace(0.001, 0.999, 300):
                test_pos = get_electron_path_point(test_t)
                dist = np.linalg.norm(test_pos - current_pos)
                if dist < min_dist:
                    min_dist = dist
                    best_t = test_t
            primary_electron_positions[i]['t'] = best_t
            # Update electron to exact position to prevent any jump
            electron.move_to(get_electron_path_point(best_t))
        
        # Find current positions for secondary electrons
        for i, electron in enumerate(secondary_electrons):
            current_pos = electron.get_center()
            best_t = secondary_electron_positions[i]['t']  # Start with stored value
            min_dist = float('inf')
            for test_t in np.linspace(0.001, 0.999, 300):
                test_pos = get_secondary_electron_path_point(test_t)
                dist = np.linalg.norm(test_pos - current_pos)
                if dist < min_dist:
                    min_dist = dist
                    best_t = test_t
            secondary_electron_positions[i]['t'] = best_t
            # Update electron to exact position to prevent any jump
            electron.move_to(get_secondary_electron_path_point(best_t))
        
        # Set redistribution flags to True BEFORE adding updaters to prevent redistribution on first frame
        # This ensures electrons start from their current positions without jumping
        update_primary_electrons_AC._redistributed = True
        update_secondary_electrons_AC._redistributed = True
        
        # Restart all updaters with new coil
        # The AC updaters use the same frequency (omega_transformer) and oscillation_amplitude (0.0375)
        # as defined earlier in the scene, so they will work correctly with the new coil
        primary_electrons.add_updater(update_primary_electrons_AC)
        secondary_electrons.add_updater(update_secondary_electrons_AC)
        field_arrows.add_updater(update_field_arrows_AC)
        voltage_dot_left.add_updater(update_voltage_dot_left)
        voltage_dot_right.add_updater(update_voltage_dot_right)
        if 'meter_updater_dummy' in locals():
            meter_updater_dummy.clear_updaters()
            meter_updater_dummy.add_updater(update_meter_AC_new)
        
        # Continue showing AC mode with new coil and updated voltage
        self.wait(7)  # ⏱️ t = 3:29.22
        # Highlight the left side coil
        primary_coil_highlight = create_3d_wire_highlight(
            primary_wire_tubes,
            highlight_color=YELLOW,
            glow_radius=0.12,
            num_layers=4,
            max_opacity=0.5
        )
        self.play(FadeIn(primary_coil_highlight), run_time=0.5)  # ⏱️ t = 3:36.22
        self.play(FadeOut(primary_coil_highlight), run_time=0.5)  # ⏱️ t = 3:36.72
        self.wait(0.3)  # ⏱️ t = 3:37.22
        # === STORYBOARD CONTINUATION ===
        # After a pause, open the switch again, pausing the entire animation
        self.wait(0.5)  # ⏱️ t = 3:37.52
        
        # Open switch and pause animation
        self.play(
            Rotate(switch_rod, -45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            Rotate(switch_sphere2, -45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            run_time=0.5
        )  # ⏱️ t = 3:38.02
        switch_is_closed.set_value(0)
        circuit_time_tracker.set_value(1)
        
        # Show secondary coil current spike (negative)
        self.play(
            secondary_current_tracker.animate.set_value(-spike_amplitude),
            run_time=0.25
        )  # ⏱️ t = 3:38.52
        self.play(
            secondary_current_tracker.animate.set_value(0),
            run_time=0.25
        )  # ⏱️ t = 3:38.77
        self.wait(0.5)  # ⏱️ t = 3:39.02
        
        # Pause entire animation - stop all updaters
        voltage_dot_left.clear_updaters()
        voltage_dot_right.clear_updaters()
        primary_electrons.clear_updaters()
        secondary_electrons.clear_updaters()
        field_arrows.clear_updaters()
        if 'meter_updater_dummy' in locals():
            meter_updater_dummy.clear_updaters()
        

        
        # Write Faraday equation to the left of the left coil: \mathcal{E}_1 = -N_1 d\phi/dt
        left_coil_center = transformer_center + LEFT * (frame_size/2)
        faraday_equation_1 = Tex(
            r"\mathcal{E}_1 = -N_1 \frac{d\phi}{dt}",
            font_size=28,
            color=WHITE,
            isolate=["N_1"],  # Isolate N_1 for easy access
            t2c={
                r"\mathcal{E}_1": TEAL,
                r"\phi": PURPLE_A,
            }
        )
        faraday_equation_1.move_to(left_coil_center + LEFT * 1.5)
        faraday_equation_1.fix_in_frame()
        # self.add(faraday_equation_1)
        self.play(FadeInByLetter(faraday_equation_1), run_time=1.0)  # ⏱️ t = 3:39.52
        self.wait(3.0)  # ⏱️ t = 3:40.52
        self.play(FlashAround(faraday_equation_1[6:11]))  # ⏱️ t = 3:43.52
        self.play(FlashAround(faraday_equation_1[4:6]))  # ⏱️ t = 3:44.52
        self.wait(3)  # ⏱️ t = 3:45.52
        # FlashAround both equations (E_1 and E_2)
        self.play(
            FlashAround(faraday_equation_1, color=YELLOW, run_time=1.0),
            FlashAround(faraday_equation_2, color=YELLOW, run_time=1.0),
            run_time=1.0
        )  # ⏱️ t = 3:48.52
        # self.wait(1.0)
        
        # Transform both equations to: -d\phi/dt = \mathcal{E}_i/N_i
        faraday_equation_1_transformed = Tex(
            r"-\frac{d\phi}{dt} = \frac{\mathcal{E}_1}{N_1}",
            font_size=28,
            color=WHITE,
            isolate=[r"d\phi", r"dt"],
            t2c={
                r"\mathcal{E}_1": TEAL,
                r"\phi": PURPLE_A,
            }
        )
        faraday_equation_1_transformed.move_to(faraday_equation_1.get_center())
        faraday_equation_1_transformed.fix_in_frame()
        
        faraday_equation_2_transformed = Tex(
            r"-\frac{d\phi}{dt} = \frac{\mathcal{E}_2}{N_2}",
            font_size=28,
            color=WHITE,
            isolate=[r"d\phi", r"dt"],
            t2c={
                r"\mathcal{E}_2": TEAL,
                r"\phi": PURPLE_A,
            }
        )
        faraday_equation_2_transformed.move_to(faraday_equation_2.get_center())
        faraday_equation_2_transformed.fix_in_frame()
        
        self.play(
            ReplacementTransform(faraday_equation_1, faraday_equation_1_transformed),
            ReplacementTransform(faraday_equation_2, faraday_equation_2_transformed),
            run_time=1
        )  # ⏱️ t = 3:49.52
        self.wait(1)  # ⏱️ t = 3:50.52
        
        # FlashAround the -d\phi/dt in both equations simultaneously
        # Create a group containing the d\phi/dt parts from both equations
        dphi_dt_group_1 = VGroup(*[faraday_equation_1_transformed[i] for i in range(len(faraday_equation_1_transformed)) if i < 5])  # First part with -d\phi/dt
        dphi_dt_group_2 = VGroup(*[faraday_equation_2_transformed[i] for i in range(len(faraday_equation_2_transformed)) if i < 5])  # First part with -d\phi/dt
        
        # self.play(
        #     FlashAround(faraday_equation_1_transformed, color=YELLOW, run_time=1.0),
        #     FlashAround(faraday_equation_2_transformed, color=YELLOW, run_time=1.0),
        #     run_time=1.0
        # )
        # self.wait(1.0)
        
        # Write new equation in center of iron core: \mathcal{E}_1/N_1 = \mathcal{E}_2/N_2
        faraday_equation_combined = Tex(
            r"\frac{\mathcal{E}_1}{N_1} = \frac{\mathcal{E}_2}{N_2}",
            font_size=32,
            color=WHITE,
            isolate=[r"\mathcal{E}_1", r"\mathcal{E}_2"],
            t2c={
                r"\mathcal{E}_1": TEAL,
                r"\mathcal{E}_2": TEAL,
            }
        )
        faraday_equation_combined.move_to(transformer_center)
        faraday_equation_combined.fix_in_frame()
        # self.add(faraday_equation_combined)
        self.play(FadeInByLetter(faraday_equation_combined), run_time=1)  # ⏱️ t = 3:51.52
        # self.wait(1.0)
        
        # FadeOutByLetter the two E_1 and E_2 equations to the left and right
        self.play(
            FadeOutByLetter(faraday_equation_1_transformed),
            FadeOutByLetter(faraday_equation_2_transformed),
            run_time=1.0
        )  # ⏱️ t = 3:52.52
        self.wait(6)  # ⏱️ t = 3:53.52
        
        # FlashAround \mathcal{E}_2 in the combined equation
        # Use the isolated part
        E_2_part = faraday_equation_combined[r"\mathcal{E}_2"]
        self.play(FlashAround(E_2_part, color=YELLOW, run_time=1.0))  # ⏱️ t = 3:59.52
        # self.wait(1.0)
        
        # ReplacementTransform this equation to: \mathcal{E}_2 = N_2/N_1 \mathcal{E}_1
        faraday_equation_final = Tex(
            r"\mathcal{E}_2 = \frac{N_2}{N_1} \mathcal{E}_1",
            font_size=32,
            color=WHITE,
            t2c={
                r"\mathcal{E}_1": TEAL,
                r"\mathcal{E}_2": TEAL,
            }
        )
        faraday_equation_final.move_to(transformer_center)
        faraday_equation_final.fix_in_frame()
        
        self.play(ReplacementTransform(faraday_equation_combined, faraday_equation_final), run_time=1)  # ⏱️ t = 4:00.52
        self.wait(4)  # ⏱️ t = 4:01.52
        
        # Fade out electrons on each side and remove tails
        self.play(
            FadeOut(primary_electrons),
            FadeOut(secondary_electrons),
            FadeOut(primary_trails),
            FadeOut(secondary_trails),
            run_time=0.5
        )  # ⏱️ t = 4:05.52
        self.remove(primary_electrons, secondary_electrons, primary_trails, secondary_trails)
        
        # Fade in all wires once more
        self.play(
            FadeIn(primary_wire_tubes),
            FadeIn(secondary_wire_tubes),
            FadeIn(left_wire_lines),
            FadeIn(right_wire_lines),
            FadeIn(right_loop),
            run_time=0.5
        )  # ⏱️ t = 4:06.02
        self.wait(0.5)  # ⏱️ t = 4:06.52
        
        # Highlight left side coil
        primary_coil_highlight_2 = create_3d_wire_highlight(
            primary_wire_tubes,
            highlight_color=YELLOW,
            glow_radius=0.12,
            num_layers=4,
            max_opacity=0.5
        )
        self.play(FadeIn(primary_coil_highlight_2), run_time=0.5)  # ⏱️ t = 4:07.02
        self.play(FadeOut(primary_coil_highlight_2), run_time=0.5)  # ⏱️ t = 4:07.52
        self.wait(0.3)  # ⏱️ t = 4:08.02
        
        # Fade out left coil
        self.play(FadeOut(primary_wire_tubes), run_time=0.5)  # ⏱️ t = 4:08.32
        
        # Create new left coil with fewer turns (reduce from 4 to 2)
        num_coil_turns_left_new = 2
        primary_wire_tubes_new = create_spiral_wire('left', num_turns=num_coil_turns_left_new)
        primary_wire_tubes_new.set_opacity(1.0)
        
        # Update the global variable for number of turns
        num_coil_turns_left = num_coil_turns_left_new
        
        # Update extension endpoints for new left coil
        left_top_extension_start = get_spiral_point(1.0, 'left')
        left_bottom_extension_start = get_spiral_point(0.0, 'left')
        extension_dir_top_left = LEFT.copy()
        extension_dir_bottom_left = LEFT.copy()
        left_top_extension_end = left_top_extension_start + extension_dir_top_left * extension_length
        left_bottom_extension_end = left_bottom_extension_start + extension_dir_bottom_left * extension_length
        
        # Fade in new left coil
        self.play(FadeIn(primary_wire_tubes_new), run_time=0.5)  # ⏱️ t = 4:08.82
        
        # Replace old coil with new coil
        self.remove(primary_wire_tubes)
        primary_wire_tubes = primary_wire_tubes_new
        self.add(primary_wire_tubes)
        
        # Update voltage maximum for new turns ratio
        # New ratio: 12/2 = 6, so V_max_right should be 6x V_max_left
        # But V_max_left stays at 0.6, so V_max_right = 0.6 * 6 = 3.6
        V_max_right = V_max_left * (num_coil_turns_right / num_coil_turns_left)  # 0.6 * (12/2) = 3.6
        
        # Update the voltage updater to use new V_max_right
        # We need to modify the closure to capture the new V_max_right value
        def update_voltage_dot_right_final(mob, dt):
            t_current = transformer_time_tracker.get_value()
            if current_mode.get_value() == 0:  # DC mode
                # DC mode - flat line at 0 for secondary
                t_elapsed = t_current - voltage_start_time_right
                t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
                if t_graph < 0:
                    t_graph = 0
                V = 0.0
                x = axes_right.coords_to_point(t_graph, 0)[0]
                y = axes_right.coords_to_point(0, V)[1]
                mob.move_to([x, y, 0])
            else:  # AC mode
                # Check switch state - if switch is open, voltage is zero
                if switch_is_closed.get_value() == 0:
                    V = 0.0
                else:
                    # For ideal transformer: voltage V = V_max * sin(ωt), current I = I_max * sin(ωt)
                    # Secondary voltage is in phase with primary voltage (both sin), scaled by turns ratio V₂/V₁ = N₂/N₁
                    t_ac_elapsed = t_current - ac_mode_start_time.get_value()
                    V = V_max_right * np.sin(omega_transformer * t_ac_elapsed)  # Voltage: V = sin(ωt), in phase with primary
                t_elapsed = t_current - voltage_start_time_right
                t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
                if t_graph < 0:
                    t_graph = 0
                x = axes_right.coords_to_point(t_graph, 0)[0]
                y = axes_right.coords_to_point(0, V)[1]
                mob.move_to([x, y, 0])
        
        # Update meter updater to use new V_max_right
        def update_meter_AC_final(mob, dt):
            # Check switch state - if switch is open, meter shows zero
            if switch_is_closed.get_value() == 0:
                secondary_current_tracker.set_value(0)
                return
            
            t_current = transformer_time_tracker.get_value()
            t_ac_elapsed = t_current - ac_mode_start_time.get_value()
            # AC voltage in secondary: V = V_max_right * sin(ωt) (in phase with primary)
            V_ac = V_max_right * np.sin(omega_transformer * t_ac_elapsed)  # Voltage: V = sin(ωt), in phase with primary
            current_value = V_ac / V_max_right
            current_value = np.clip(current_value, -1, 1)
            secondary_current_tracker.set_value(current_value)
        
        # Fade out all wires once more
        self.wait(2.0)  # ⏱️ t = 4:09.32
        self.play(
            FadeOut(primary_wire_tubes),
            FadeOut(secondary_wire_tubes),
            FadeOut(left_wire_lines),
            FadeOut(right_wire_lines),
            FadeOut(right_loop),
            run_time=0.5
        )  # ⏱️ t = 4:11.32
        
        # Recreate electrons with updated paths for new left coil
        # Use same density and parameters as before
        num_electrons_ac = 35
        buffer_zone = 0.001  # Minimal buffer to allow full path coverage
        t_min = buffer_zone
        t_max = 1.0 - buffer_zone
        
        # Recreate primary electrons (for new left coil with 2 turns)
        primary_electrons = Group()
        primary_electron_positions = []
        primary_trails = Group()
        
        for i in range(num_electrons_ac):
            if num_electrons_ac > 1:
                # Distribute evenly from t_min to t_max
                t = t_min + (i / (num_electrons_ac - 1)) * (t_max - t_min)
            else:
                t = 0.5
            
            electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=8.0)
            electron.move_to(get_electron_path_point(t))
            electron.apply_depth_test()
            electron.set_shading(0, 0, 0)
            primary_electrons.add(electron)
            primary_electron_positions.append({'t': t})
            
            trail = TracingTail(
                electron,
                time_traced=0.3,  # Reduced from 0.5 for performance
                stroke_width=(electron_radius * 2, 6),
                stroke_opacity=(0, 1),
                stroke_color=electron_color
            )
            trail.apply_depth_test()
            primary_trails.add(trail)
        
        # Recreate secondary electrons (right coil still has 12 turns)
        secondary_electrons = Group()
        secondary_electron_positions = []
        secondary_trails = Group()
        
        for i in range(num_electrons_ac):
            if num_electrons_ac > 1:
                # Distribute evenly from t_min to t_max
                t = t_min + (i / (num_electrons_ac - 1)) * (t_max - t_min)
            else:
                t = 0.5
            
            electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=8.0)
            electron.move_to(get_secondary_electron_path_point(t))
            electron.apply_depth_test()
            electron.set_shading(0, 0, 0)
            secondary_electrons.add(electron)
            secondary_electron_positions.append({'t': t})
            
            trail = TracingTail(
                electron,
                time_traced=0.3,  # Reduced from 0.5 for performance
                stroke_width=(electron_radius * 2, 6),
                stroke_opacity=(0, 1),
                stroke_color=electron_color
            )
            trail.apply_depth_test()
            secondary_trails.add(trail)
        
        # Update position tracking variables
        current_primary_electron_positions = [pos_info['t'] for pos_info in primary_electron_positions]
        primary_movement_start_positions = current_primary_electron_positions.copy()
        
        # Add electrons and trails to scene (invisible initially)
        self.add(primary_trails, secondary_trails)
        
        # Fade back in electrons and add tails
        self.play(
            FadeIn(primary_electrons),
            FadeIn(secondary_electrons),
            run_time=0.5
        )  # ⏱️ t = 4:11.82

        # Move both graph glowdots back to t=0 before starting final AC animation
        self.play(
            voltage_dot_left.animate.move_to(axes_left.coords_to_point(0, 0)),
            voltage_dot_right.animate.move_to(axes_right.coords_to_point(0, 0)),
            run_time=0.5
        )  # ⏱️ t = 4:12.32
        
        # Close switch once more, restarting the animation
        if switch_is_closed.get_value() == 0:
            self.play(
                Rotate(switch_rod, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
                Rotate(switch_sphere2, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
                run_time=0.5
            )  # ⏱️ t = 4:12.82
            switch_is_closed.set_value(1)
            circuit_time_tracker.set_value(0)
            # self.play(
            #     secondary_current_tracker.animate.set_value(spike_amplitude),
            #     run_time=spike_duration / 2
            # )
            # self.play(
            #     secondary_current_tracker.animate.set_value(0),
            #     run_time=spike_duration / 2
            # )
            # Reset AC mode start time when switch closes during AC mode
            # This ensures AC animation starts fresh from t=0 when switch closes
            if current_mode.get_value() == 1:
                ac_mode_start_time.set_value(transformer_time_tracker.get_value())
            self.wait(0.1)  # ⏱️ t = 4:13.32
        
        # Redistribute electron base positions evenly before restarting AC mode
        buffer_zone = 0.001
        t_min = buffer_zone
        t_max = 1.0 - buffer_zone
        num_primary = len(primary_electrons)
        num_secondary = len(secondary_electrons)
        
        if num_primary > 1:
            for i in range(num_primary):
                t_base_even = (i / num_primary) * (t_max - t_min) + t_min
                primary_electron_positions[i]['t'] = t_base_even
                primary_electrons[i].move_to(get_electron_path_point(t_base_even))
        
        if num_secondary > 1:
            for i in range(num_secondary):
                t_base_even = (i / num_secondary) * (t_max - t_min) + t_min
                secondary_electron_positions[i]['t'] = t_base_even
                secondary_electrons[i].move_to(get_secondary_electron_path_point(t_base_even))
        
        # Find current electron positions and set as base positions to prevent jumping
        # Electrons were just recreated, so find their current positions on the path
        buffer_zone = 0.001
        t_min = buffer_zone
        t_max = 1.0 - buffer_zone
        
        # Find current positions for primary electrons
        for i, electron in enumerate(primary_electrons):
            current_pos = electron.get_center()
            best_t = primary_electron_positions[i]['t']  # Start with stored value
            min_dist = float('inf')
            for test_t in np.linspace(0.001, 0.999, 300):
                test_pos = get_electron_path_point(test_t)
                dist = np.linalg.norm(test_pos - current_pos)
                if dist < min_dist:
                    min_dist = dist
                    best_t = test_t
            primary_electron_positions[i]['t'] = best_t
            # Update electron to exact position to prevent any jump
            electron.move_to(get_electron_path_point(best_t))
        
        # Find current positions for secondary electrons
        for i, electron in enumerate(secondary_electrons):
            current_pos = electron.get_center()
            best_t = secondary_electron_positions[i]['t']  # Start with stored value
            min_dist = float('inf')
            for test_t in np.linspace(0.001, 0.999, 300):
                test_pos = get_secondary_electron_path_point(test_t)
                dist = np.linalg.norm(test_pos - current_pos)
                if dist < min_dist:
                    min_dist = dist
                    best_t = test_t
            secondary_electron_positions[i]['t'] = best_t
            # Update electron to exact position to prevent any jump
            electron.move_to(get_secondary_electron_path_point(best_t))
        
        # Set redistribution flags to True BEFORE adding updaters to prevent redistribution on first frame
        # This ensures electrons start from their current positions without jumping
        update_primary_electrons_AC._redistributed = True
        update_secondary_electrons_AC._redistributed = True
        
        
        # Reset voltage start times so graphs start from t=0
        voltage_start_time_left = transformer_time_tracker.get_value()
        voltage_start_time_right = transformer_time_tracker.get_value()
        
        # Ensure switch is closed before starting AC animation
        # If switch is open, close it and reset AC start time
        if switch_is_closed.get_value() == 0:
            self.play(
                Rotate(switch_rod, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
                Rotate(switch_sphere2, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
                run_time=0.5
            )  # ⏱️ t = 4:13.42
            switch_is_closed.set_value(1)
            circuit_time_tracker.set_value(0)
            # self.play(
            #     secondary_current_tracker.animate.set_value(spike_amplitude),
            #     run_time=spike_duration / 2
            # )
            # self.play(
            #     secondary_current_tracker.animate.set_value(0),
            #     run_time=spike_duration / 2
            # )
            self.wait(0.1)  # ⏱️ t = 4:13.92
        
        # Reset AC mode start time when restarting AC animation
        # This ensures AC animation starts fresh from t=0 when switch closes
        ac_mode_start_time.set_value(transformer_time_tracker.get_value())
        
        # Restart all updaters with updated parameters
        # Add all updaters together AFTER switch is closed and AC start time is reset
        primary_electrons.add_updater(update_primary_electrons_AC)
        secondary_electrons.add_updater(update_secondary_electrons_AC)
        field_arrows.add_updater(update_field_arrows_AC)
        voltage_dot_left.add_updater(update_voltage_dot_left)
        voltage_dot_right.clear_updaters()
        voltage_dot_right.add_updater(update_voltage_dot_right_final)
        if 'meter_updater_dummy' in locals():
            meter_updater_dummy.clear_updaters()
            meter_updater_dummy.add_updater(update_meter_AC_final)
        
        # Show updated animation oscillating with new parameters
        # Leave flowing for about 10 seconds
        self.wait(18.0)  # ⏱️ t = 4:14.02
        
        # Open switch one more time before final fade out
        if switch_is_closed.get_value() == 1:
            self.play(
                Rotate(switch_rod, -45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
                Rotate(switch_sphere2, -45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
                run_time=0.5
            )  # ⏱️ t = 4:32.02
            switch_is_closed.set_value(0)
            circuit_time_tracker.set_value(1)
            # Brief wait to ensure updaters detect the switch change and stop animations
            self.wait(0.2)  # ⏱️ t = 4:32.52
            # Show secondary current spike when switch opens
            # self.play(
            #     secondary_current_tracker.animate.set_value(-spike_amplitude),
            #     run_time=spike_duration / 2
            # )
            # self.play(
            #     secondary_current_tracker.animate.set_value(0),
            #     run_time=spike_duration / 2
            # )
            self.wait(0.5)  # ⏱️ t = 4:32.72
        
        # After pause, animate out everything on screen
        self.wait(1.0)  # ⏱️ t = 4:33.22
        
        # Pause entire animation - stop all updaters (like in ACContext1NEW)
        primary_electrons.clear_updaters()
        secondary_electrons.clear_updaters()
        field_arrows.clear_updaters()
        voltage_dot_left.clear_updaters()
        voltage_dot_right.clear_updaters()
        if 'meter_updater_dummy' in locals():
            meter_updater_dummy.clear_updaters()
        if 'switch_flick_controller' in locals() and hasattr(switch_flick_controller, 'updaters'):
            switch_flick_controller.clear_updaters()
        if 'time_updater_dummy' in locals():
            time_updater_dummy.clear_updaters()
        
        self.wait(0.1)  # Brief pause to ensure updaters are cleared  # ⏱️ t = 4:34.22
        
        # Remove changing geometry objects (trails, voltage curves) before fade out
        changing_geometry_objects = [
            primary_trails,
            secondary_trails,
            voltage_trail_left,
            voltage_trail_right
        ]
        
        for obj in changing_geometry_objects:
            try:
                if obj in self.mobjects:
                    self.remove(obj)
            except:
                pass
        
        all_objects = list(self.mobjects)
        self.play(*[FadeOut(mob) for mob in all_objects], run_time=1)  # ⏱️ t = 4:34.32
        self.wait(0.5)  # ⏱️ t = 4:35.32
        # === COMMENT OUT ALL CODE BEYOND HERE EXCEPT FINAL FADE OUT ===
        # All code below this point is commented out per user request
        
        # Brief pause after switch opens (left coil current has stopped)
        # self.wait(0.2)
        
        # Fade in meter bar again (it will update with the spike)
        # self.play(
        #     FadeIn(current_bar),
        #     run_time=0.2
        # )
        
        # 6. Secondary coil spike in opposite direction (when switch opens)
        # Spike to negative (left) - both meter bar and secondary current
        # The secondary electrons will move automatically due to the updater detecting the switch change
        # The magnetic field will also respond automatically via updater
        # self.play(
        #     secondary_current_tracker.animate.set_value(-spike_amplitude),
        #     run_time=spike_duration / 2
        # )
        # self.play(
        #     secondary_current_tracker.animate.set_value(0),
        #     run_time=spike_duration / 2
        # )
        
        # # Pause after field and secondary current respond
        # self.wait(2.0)
        
        # # 7. Close switch again - DC current flows again
        # self.play(
        #     Rotate(switch_rod, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
        #     Rotate(switch_sphere2, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
        #     run_time=0.5
        # )
        # self.wait(0.1)
        # switch_is_closed.set_value(1)
        # circuit_time_tracker.set_value(0)
        
        # # 8. Magnetic field shifts the other way, secondary current and meter respond simultaneously
        # self.play(
        #     secondary_current_tracker.animate.set_value(spike_amplitude),
        #     run_time=spike_duration / 2
        # )
        # self.play(
        #     secondary_current_tracker.animate.set_value(0),
        #     run_time=spike_duration / 2
        # )
        
        # self.wait(1.0)
        
        # # === CONTINUOUS SWITCH FLICKING (3 TIMES) WITH FARADAY'S LAW TEXT ===
        # # Add "Faraday's law" text at bottom of screen
        # faraday_text = TexText("Faraday's law", font_size=36, color=WHITE)
        # faraday_text.fix_in_frame()
        # faraday_text.move_to(DOWN * 3.5)
        # faraday_text.set_opacity(0)  # Start invisible
        
        # # Fade in text
        # self.play(FadeIn(faraday_text), run_time=0.5)
        
        # # Function to perform one switch flick (open then close)
        # def switch_flick():
        #     # Open switch
        #     self.play(
        #         Rotate(switch_rod, -45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
        #         Rotate(switch_sphere2, -45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
        #         run_time=0.3
        #     )
        #     self.wait(0.05)
        #     switch_is_closed.set_value(0)
        #     circuit_time_tracker.set_value(1)
            
        #     # Field and secondary current respond (negative)
        #     self.play(
        #         secondary_current_tracker.animate.set_value(-spike_amplitude),
        #         run_time=spike_duration / 2
        #     )
        #     self.play(
        #         secondary_current_tracker.animate.set_value(0),
        #         run_time=spike_duration / 2
        #     )
        #     self.wait(0.3)
            
        #     # Close switch
        #     self.play(
        #         Rotate(switch_rod, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
        #         Rotate(switch_sphere2, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
        #         run_time=0.3
        #     )
        #     self.wait(0.05)
        #     switch_is_closed.set_value(1)
        #     circuit_time_tracker.set_value(0)
            
        #     # Field and secondary current respond (positive)
        #     self.play(
        #         secondary_current_tracker.animate.set_value(spike_amplitude),
        #         run_time=spike_duration / 2
        #     )
        #     self.play(
        #         secondary_current_tracker.animate.set_value(0),
        #         run_time=spike_duration / 2
        #     )
        #     self.wait(0.3)
        
        # # Perform 3 switch flicks
        # for _ in range(3):
        #     switch_flick()
        
        # # Long pause
        # self.wait(3.0)
        
        # # Two more switch flicks
        # for _ in range(2):
        #     switch_flick()
        
        # # Fade out Faraday's law text
        # self.play(FadeOut(faraday_text), run_time=0.5)
        
        # # === STOP SWITCH FLICKING, LET CURRENT FLOW STEADILY ===
        # # Ensure switch is closed and current is flowing
        # if switch_is_closed.get_value() == 0:
        #     self.play(
        #         Rotate(switch_rod, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
        #         Rotate(switch_sphere2, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
        #         run_time=0.3
        #     )
        #     switch_is_closed.set_value(1)
        #     circuit_time_tracker.set_value(0)
        
        # Pause while current flows steadily (field is static)
        # self.wait(3.0)
        
        # === COMMENTED OUT - All code beyond storyboard is commented per user request ===
        # # === START CONTINUOUS SWITCH FLICKING ===
        # # Continuously open and close switch (loop several times)
        # num_continuous_flicks = 5  # Number of continuous flicks
        # for _ in range(num_continuous_flicks):
        #     switch_flick()
        # 
        # self.wait(2.0)
        
        # Final fade out (kept per user request)
        # all_objects = list(self.mobjects)
        # self.play(*[FadeOut(mob) for mob in all_objects], run_time=2.0)