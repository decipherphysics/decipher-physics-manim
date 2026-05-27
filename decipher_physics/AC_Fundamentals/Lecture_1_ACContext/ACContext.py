from manimlib import *
import numpy as np
import math
from manimlib.mobject.three_dimensions import Arrow3D, Cylinder, Line3D, SurfaceMesh, add_surface_grid, SphereNoArtifacts
from manimlib.animation.indication import HazeAround, create_haze_around_mobject
from manimlib.utils.space_ops import get_norm, normalize
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from manimlib.typing import ManimColor


class FieldArrow3D(Group):
    """
    A 3D arrow made of a GlowDot (arrowhead) and a Line3D (tail).
    Works like a 2D arrow but in 3D space.
    The arrow points from start to end, with the glowdot at the end (arrowhead).
    """
    def __init__(
        self,
        start: np.ndarray,
        end: np.ndarray,
        color = YELLOW,
        glowdot_radius: float = 0.12,
        glow_factor: float = 2.0,
        tail_width: float = 0.08,
        **kwargs
    ):
        super().__init__(**kwargs)
        
        self.start = np.array(start)
        self.end = np.array(end)
        self.color = color
        self.glowdot_radius = glowdot_radius
        self.glow_factor = glow_factor
        self.tail_width = tail_width * 0.5  # Reduce width for thinner tail
        self.num_tail_segments = 6  # Number of segments for fade effect (reduced for memory)
        
        # Create glowdot (arrowhead) at end position
        self.glowdot = GlowDot(
            radius=glowdot_radius,
            color=color,
            glow_factor=glow_factor
        )
        self.glowdot.move_to(self.end)
        self.glowdot.apply_depth_test()
        
        # Create tail segments with fade effect (multiple Line3D segments with decreasing opacity)
        self.tail_segments = Group()
        self._create_tail_segments()
        
        # Add both to the group
        self.add(self.glowdot, self.tail_segments)
    
    def _create_tail_segments(self):
        """Create multiple tail segments with decreasing opacity for fade effect."""
        self.tail_segments.remove(*self.tail_segments.submobjects)  # Clear existing
        
        displacement = self.end - self.start
        distance = get_norm(displacement)
        
        if distance < 0.001:
            # Zero length: create a single invisible segment
            segment = Line3D(
                start=self.start,
                end=self.start,
                color=self.color,
                width=self.tail_width
            )
            segment.apply_depth_test()
            segment.set_opacity(0.0)
            self.tail_segments.add(segment)
            return
        
        # Create multiple segments along the tail
        direction = normalize(displacement)
        
        for i in range(self.num_tail_segments):
            # Calculate segment start and end positions
            t_start = i / self.num_tail_segments
            t_end = (i + 1) / self.num_tail_segments
            
            segment_start = self.start + direction * (distance * t_start)
            segment_end = self.start + direction * (distance * t_end)
            
            # Opacity increases from base (start) to tip (end/glowdot)
            # Fade should be brightest at the glowdot and fade to zero at the base
            # Use exponential fade for more realistic tracing tail look
            # t_end is closer to the tip (glowdot), so opacity should be higher there
            opacity = t_end ** 1.5  # Exponential fade from base (0) to tip (1)
            
            segment = Line3D(
                start=segment_start,
                end=segment_end,
                color=self.color,
                width=self.tail_width
            )
            segment.apply_depth_test()
            segment.set_opacity(opacity)
            self.tail_segments.add(segment)
    
    def put_start_and_end_on(self, start: np.ndarray, end: np.ndarray):
        """Update the arrow to point from start to end."""
        self.start = np.array(start)
        self.end = np.array(end)
        
        # Update glowdot position (arrowhead at end)
        self.glowdot.move_to(self.end)
        
        # Recreate tail segments with new positions
        self._create_tail_segments()
    
    def set_opacity(self, opacity: float, recurse: bool = True):
        """Set opacity for glowdot and scale tail segment opacities."""
        self.glowdot.set_opacity(opacity, recurse=recurse)
        # Scale each tail segment's opacity by the overall opacity
        # This preserves the fade effect while allowing overall visibility control
        # Fade from base (start) to tip (end) - brightest at tip (glowdot)
        for i, segment in enumerate(self.tail_segments):
            t_end = (i + 1) / self.num_tail_segments  # Position closer to tip
            segment_opacity = t_end ** 1.5  # Base fade from base (0) to tip (1)
            segment.set_opacity(segment_opacity * opacity, recurse=recurse)
        return self
    
    def apply_depth_test(self):
        """Apply depth test to all components."""
        self.glowdot.apply_depth_test()
        for segment in self.tail_segments:
            segment.apply_depth_test()
        return self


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


class ACContext1(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        
        # Color definitions
        vibrant_red = "#E63946"
        orange_color = "#FF8C42"
        
        # === NEW: START WITH TRANSFORMER ANIMATION ===
        # Create transformer: square iron frame with two coils
        # Transformer center position (centered on screen)
        transformer_center = np.array([0, 0, 0])
        
        # Iron core: square frame (cube with square hole through middle)
        frame_size = 4.0  # Outer size of square frame
        frame_thickness = 1  # Thickness of frame bars
        frame_depth = 1.0  # Depth along z-axis
        inner_hole_size = 1.5  # Size of square hole
        
        # Darker grey color for iron core
        iron_core_color = "#1A1A1A"  # Much darker grey
        
        # Create square frame using 4 vertical bars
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
        
        # Group all frame pieces
        iron_core = Group(left_bar, right_bar, top_bar, bottom_bar)
        iron_core.set_shading(reflectiveness=0.2, gloss=0.1, shadow=0.2)
        iron_core.set_opacity(1.0)
        
        # Create mesh grid for iron core surfaces
        # Since Prism doesn't support add_surface_grid, we create ParametricSurface for each face
        from manimlib.mobject.three_dimensions import add_surface_grid, SurfaceMesh
        from manimlib.mobject.types.surface import ParametricSurface
        
        core_mesh = Group()
        mesh_color = BLACK
        mesh_opacity = 0.6
        mesh_resolution = (8, 8)
        
        # Create mesh for each bar's visible faces
        bars = [left_bar, right_bar, top_bar, bottom_bar]
        bar_positions = [
            transformer_center + LEFT * (frame_size/2 - frame_thickness/2),  # left
            transformer_center + RIGHT * (frame_size/2 - frame_thickness/2),  # right
            transformer_center + UP * (frame_size/2 - frame_thickness/2),  # top
            transformer_center + DOWN * (frame_size/2 - frame_thickness/2)  # bottom
        ]
        bar_dimensions = [
            (frame_thickness, frame_size, frame_depth),  # left: width, height, depth
            (frame_thickness, frame_size, frame_depth),  # right
            (frame_size - 2*frame_thickness, frame_thickness, frame_depth),  # top: width, height, depth
            (frame_size - 2*frame_thickness, frame_thickness, frame_depth)  # bottom
        ]
        
        for bar, pos, (w, h, d) in zip(bars, bar_positions, bar_dimensions):
            # Front face (facing camera)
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
            
            # Back face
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
        
        # Create coils: 3D cylinder spirals wrapping around side pillars
        # Primary coil (left side) and Secondary coil (right side)
        num_coil_turns_left = 4  # Fewer turns for left coil
        num_coil_turns_right = 8  # More turns for right coil
        coil_scale = 0.2
        copper_color = "#B87333"  # Copper color
        
        coil_winding_height = frame_size * 0.3
        coil_winding_start_y = transformer_center[1] - coil_winding_height/2
        coil_opacity = 0.5
        
        # Wire tube parameters
        wire_tube_radius = 0.03
        wire_tube_color = copper_color
        
        # === NEW SPIRAL WIRE IMPLEMENTATION ===
        def create_spiral_wire(side='left', num_turns=None):
            """
            Create a 3D spiral spring wrapping around a side pillar of the iron core.
            The spiral wraps vertically around the pillar, with extensions at top and bottom
            that stick out away from the core.
            
            Parameters:
            -----------
            side : str, 'left' or 'right'
                Which side pillar to wrap around
            num_turns : int, optional
                Number of turns. If None, uses default for the side.
            """
            spiral_group = Group()
            
            # Determine which pillar to wrap around and number of turns
            if side == 'left':
                pillar_x = transformer_center[0] - frame_size/2 + frame_thickness/2
                if num_turns is None:
                    num_turns = num_coil_turns_left
            else:  # right
                pillar_x = transformer_center[0] + frame_size/2 - frame_thickness/2
                if num_turns is None:
                    num_turns = num_coil_turns_right
            
            z_center = transformer_center[2]
            
            # Spiral parameters
            spiral_radius = (frame_thickness/2 + wire_tube_radius) * 1.4
            num_spiral_segments = 1000
            extension_length = 0.75  # Half the original length
            
            # Calculate spiral path
            y_bottom = coil_winding_start_y
            y_top = coil_winding_start_y + coil_winding_height
            total_height = y_top - y_bottom
            
            # Helper function to get spiral point
            def get_spiral_point_local(t):
                """Get a point on the spiral path (t from 0 to 1)"""
                y = y_bottom + t * total_height
                angle_offset = PI if side == 'left' else 0
                angle = angle_offset + num_turns * 2 * PI * t
                x = pillar_x + spiral_radius * np.cos(angle)
                z = z_center + spiral_radius * np.sin(angle)
                return np.array([x, y, z])
            
            # Create spiral segments as cylinders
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
                            resolution=(16, 8)
                        )
                        segment.move_to(start_point + direction * extended_length/2)
                        segment.set_opacity(coil_opacity)
                        spiral_group.add(segment)
            
            # Add top extension
            top_extension_start = get_spiral_point_local(1.0)
            if side == 'left':
                extension_dir_top = LEFT.copy()
            else:
                extension_dir_top = RIGHT.copy()
            
            top_extension_end = top_extension_start + extension_dir_top * extension_length
            top_extension = Cylinder(
                radius=wire_tube_radius,
                height=extension_length,
                axis=extension_dir_top,
                color=wire_tube_color,
                resolution=(16, 8)
            )
            top_extension.move_to((top_extension_start + top_extension_end) / 2)
            top_extension.set_opacity(coil_opacity)
            spiral_group.add(top_extension)
            
            # Add bottom extension
            bottom_extension_start = get_spiral_point_local(0.0)
            if side == 'left':
                extension_dir_bottom = LEFT.copy()
            else:
                extension_dir_bottom = RIGHT.copy()
            
            bottom_extension_end = bottom_extension_start + extension_dir_bottom * extension_length
            bottom_extension = Cylinder(
                radius=wire_tube_radius,
                height=extension_length,
                axis=extension_dir_bottom,
                color=wire_tube_color,
                resolution=(16, 8)
            )
            bottom_extension.move_to((bottom_extension_start + bottom_extension_end) / 2)
            bottom_extension.set_opacity(coil_opacity)
            spiral_group.add(bottom_extension)
            
            return spiral_group
        
        # Create spiral wires
        primary_wire_tubes = create_spiral_wire('left')
        secondary_wire_tubes = create_spiral_wire('right')
        
        # Empty groups for old coil segments (for compatibility with animation code)
        primary_coil_segments = Group()
        secondary_coil_segments = Group()
        
        # Function to get point along spiral path for electron distribution
        def get_spiral_point(t, side='left'):
            """
            Get a point along the full wire path (including extensions)
            t: parameter from 0 to 1 along the full path:
               - 0.0 to 0.1: bottom extension (from extension end to spiral bottom)
               - 0.1 to 0.9: spiral path (bottom to top)
               - 0.9 to 1.0: top extension (from spiral top to extension end)
            side: 'left' or 'right'
            """
            if side == 'left':
                pillar_x = transformer_center[0] - frame_size/2 + frame_thickness/2
            else:
                pillar_x = transformer_center[0] + frame_size/2 - frame_thickness/2
            
            z_center = transformer_center[2]
            spiral_radius = (frame_thickness/2 + wire_tube_radius) * 1.4
            extension_length = 0.75  # Half the original length
            
            y_bottom = coil_winding_start_y
            y_top = coil_winding_start_y + coil_winding_height
            
            # Bottom extension (t = 0.0 to 0.1)
            if t < 0.1:
                extension_t = t / 0.1
                angle_offset = PI if side == 'left' else 0
                bottom_spiral_start = np.array([
                    pillar_x + spiral_radius * np.cos(angle_offset),
                    y_bottom,
                    z_center + spiral_radius * np.sin(angle_offset)
                ])
                if side == 'left':
                    extension_dir_bottom = LEFT.copy()
                else:
                    extension_dir_bottom = RIGHT.copy()
                extension_end = bottom_spiral_start + extension_dir_bottom * extension_length
                return extension_end + (bottom_spiral_start - extension_end) * extension_t
            
            # Top extension (t = 0.9 to 1.0)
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
                if side == 'left':
                    extension_dir_top = LEFT.copy()
                else:
                    extension_dir_top = RIGHT.copy()
                extension_end = top_spiral_end + extension_dir_top * extension_length
                return top_spiral_end + (extension_end - top_spiral_end) * extension_t
            
            # Spiral path (t = 0.1 to 0.9)
            else:
                spiral_t = (t - 0.1) / 0.8
                y = y_bottom + spiral_t * (y_top - y_bottom)
                angle_offset = PI if side == 'left' else 0
                num_turns = num_coil_turns_left if side == 'left' else num_coil_turns_right
                angle = angle_offset + num_turns * 2 * PI * spiral_t
                x = pillar_x + spiral_radius * np.cos(angle)
                z = z_center + spiral_radius * np.sin(angle)
                return np.array([x, y, z])
        
        # Create electrons along the spiral path
        num_electrons = 20
        electron_radius = 0.08
        electron_color = BLUE_C
        
        primary_electrons = Group()
        secondary_electrons = Group()
        primary_electron_positions = []
        secondary_electron_positions = []
        primary_trails = Group()
        secondary_trails = Group()
        
        # Buffer zone at ends - electrons will only exist in middle portion
        buffer_zone = 0.05  # 5% buffer at each end
        t_min = buffer_zone
        t_max = 1.0 - buffer_zone
        
        for i in range(num_electrons):
            # Distribute electrons only in the middle portion (excluding buffer zones)
            if num_electrons > 1:
                t = t_min + (i / (num_electrons - 1)) * (t_max - t_min)
            else:
                t = 0.5  # Middle if only one electron
            
            # Primary coil electron
            electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=5.0)
            electron.move_to(get_spiral_point(t, 'left'))
            electron.apply_depth_test()
            primary_electrons.add(electron)
            primary_electron_positions.append({'t': t})
            
            trail = TracingTail(
                electron,
                time_traced=2.0,  # Longer tails
                stroke_width=(0, 6),
                stroke_opacity=(0, 1),
                stroke_color=electron_color
            )
            trail.apply_depth_test()
            primary_trails.add(trail)
            
            # Secondary coil electron
            electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=5.0)
            electron.move_to(get_spiral_point(t, 'right'))
            electron.apply_depth_test()
            secondary_electrons.add(electron)
            secondary_electron_positions.append({'t': t})
            
            trail = TracingTail(
                electron,
                time_traced=2.0,  # Longer tails
                stroke_width=(0, 6),
                stroke_opacity=(0, 1),
                stroke_color=electron_color
            )
            trail.apply_depth_test()
            secondary_trails.add(trail)
        
        # Time tracker for AC oscillation
        transformer_time_tracker = ValueTracker(0)
        omega_transformer = 4.0  # Angular frequency for AC
        
        # Updater for primary coil electrons
        def update_primary_electrons(mob, dt):
            transformer_time_tracker.increment_value(dt)
            t = transformer_time_tracker.get_value()
            current_phase = np.cos(omega_transformer * t)
            oscillation_amplitude = 0.03  # Increased amplitude
            
            # Buffer zone - clamp electron positions to stay within bounds
            buffer_zone = 0.05
            t_min = buffer_zone
            t_max = 1.0 - buffer_zone
            
            for i, electron in enumerate(mob):
                pos_info = primary_electron_positions[i]
                t_base = pos_info['t']
                t_offset = oscillation_amplitude * charge_phase
                t_current = t_base + t_offset
                
                # Clamp to buffer zone instead of wrapping
                t_current = np.clip(t_current, t_min, t_max)
                
                new_pos = get_spiral_point(t_current, 'left')
                electron.move_to(new_pos)
        
        # Updater for secondary coil electrons
        def update_secondary_electrons(mob, dt):
            t = transformer_time_tracker.get_value()
            current_phase = np.cos(omega_transformer * t + PI)  # 180° phase shift
            oscillation_amplitude = 0.03  # Increased amplitude
            
            # Buffer zone - clamp electron positions to stay within bounds
            buffer_zone = 0.05
            t_min = buffer_zone
            t_max = 1.0 - buffer_zone
            
            for i, electron in enumerate(mob):
                pos_info = secondary_electron_positions[i]
                t_base = pos_info['t']
                t_offset = oscillation_amplitude * charge_phase
                t_current = t_base + t_offset
                
                # Clamp to buffer zone instead of wrapping
                t_current = np.clip(t_current, t_min, t_max)
                
                new_pos = get_spiral_point(t_current, 'right')
                electron.move_to(new_pos)
        
        primary_electrons.add_updater(update_primary_electrons)
        secondary_electrons.add_updater(update_secondary_electrons)
        
        # Add trails to scene
        self.add(primary_trails)
        self.add(secondary_trails)
        
        # Hide wire coils - only show electrons and trails
        primary_wire_tubes.set_opacity(0)
        secondary_wire_tubes.set_opacity(0)
        
        # 3D animate in transformer
            # FadeIn(core_mesh),
            # Wire tubes are hidden (opacity 0)
        self.play(
            *[DrawMeshThenFill3D(bar) for bar in iron_core],
            FadeIn(primary_coil_segments),
            FadeIn(secondary_coil_segments),
            FadeIn(primary_electrons),
            FadeIn(secondary_electrons),
            run_time=2.0
        )  # ⏱️ t = 0:00.00
        
        # Show transformer oscillating for 6 seconds
        self.wait(6.0)  # ⏱️ t = 0:02.00
        
        # === ADD MAGNETIC FIELD ===
        # COMMENTED OUT - Magnetic field lines and glowdots hidden
        # # Create magnetic field glowdots along flux lines
        # num_concentric_paths = 7
        # field_color = PURPLE_A
        # corner_radius_base = 0.2
        # 
        # inner_left = transformer_center[0] - frame_size/2 + frame_thickness/2
        # inner_right = transformer_center[0] + frame_size/2 - frame_thickness/2
        # inner_bottom = transformer_center[1] - frame_size/2 + frame_thickness/2
        # inner_top = transformer_center[1] + frame_size/2 - frame_thickness/2
        # z = transformer_center[2]
        # 
        # max_inward_offset = min(
        #     (inner_right - inner_left) / 2,
        #     (inner_top - inner_bottom) / 2
        # ) * 0.3
        # max_outward_offset = min(
        #     (inner_right - inner_left) / 2,
        #     (inner_top - inner_bottom) / 2
        # ) * 0.3
        # 
        # total_range = max_inward_offset + max_outward_offset
        # path_spacing = total_range / 6
        # 
        # def get_flux_point(t_path, path_index):
        #     offset = max_inward_offset - path_index * path_spacing
        #     left_x = inner_left + offset
        #     right_x = inner_right - offset
        #     bottom_y = inner_bottom + offset
        #     top_y = inner_top - offset
        #     corner_radius = corner_radius_base * (1.0 + (path_index / 6) * 0.2)
        #     side_length = (right_x - left_x) - 2 * corner_radius
        #     total_perimeter = 4 * side_length + 2 * PI * corner_radius
        #     distance = t_path * total_perimeter
        #     side_dist = side_length
        #     corner_dist = PI * corner_radius / 2
        #     
        #     if distance < side_dist:
        #         local_dist = distance
        #         x = left_x
        #         y = bottom_y + corner_radius + local_dist
        #     elif distance < side_dist + corner_dist:
        #         local_angle = (distance - side_dist) / corner_radius
        #         x = left_x + corner_radius * (1 - np.cos(local_angle))
        #         y = top_y - corner_radius * (1 - np.sin(local_angle))
        #     elif distance < 2 * side_dist + corner_dist:
        #         local_dist = distance - side_dist - corner_dist
        #         x = left_x + corner_radius + local_dist
        #         y = top_y
        #     elif distance < 2 * side_dist + 2 * corner_dist:
        #         local_angle = (distance - 2 * side_dist - corner_dist) / corner_radius
        #         x = (right_x - corner_radius) + corner_radius * np.sin(local_angle)
        #         y = (top_y - corner_radius) + corner_radius * np.cos(local_angle)
        #     elif distance < 3 * side_dist + 2 * corner_dist:
        #         local_dist = distance - 2 * side_dist - 2 * corner_dist
        #         x = right_x
        #         y = top_y - corner_radius - local_dist
        #     elif distance < 3 * side_dist + 3 * corner_dist:
        #         local_angle = (distance - 3 * side_dist - 2 * corner_dist) / corner_radius
        #         x = right_x - corner_radius * (1 - np.cos(local_angle))
        #         y = bottom_y + corner_radius * (1 - np.sin(local_angle))
        #     elif distance < 4 * side_dist + 3 * corner_dist:
        #         local_dist = distance - 3 * side_dist - 3 * corner_dist
        #         x = right_x - corner_radius - local_dist
        #         y = bottom_y
        #     else:
        #         local_angle = (distance - 4 * side_dist - 3 * corner_dist) / corner_radius
        #         x = (left_x + corner_radius) - corner_radius * np.sin(local_angle)
        #         y = (bottom_y + corner_radius) - corner_radius * np.cos(local_angle)
        #     
        #     return np.array([x, y, z])
        # 
        # field_glowdots = Group()
        # field_trails = Group()
        # num_glowdots_per_path = 20
        # glowdot_info = []
        # 
        # for path_idx in range(num_concentric_paths):
        #     for dot_idx in range(num_glowdots_per_path):
        #         base_t = dot_idx / num_glowdots_per_path
        #         glowdot = GlowDot(radius=0.12, color=field_color, glow_factor=2.0)
        #         glowdot.move_to(get_flux_point(base_t, path_idx))
        #         glowdot.apply_depth_test()
        #         field_glowdots.add(glowdot)
        #         
        #         trail = TracingTail(
        #             glowdot,
        #             time_traced=0.4,
        #             stroke_width=(0, 6),
        #             stroke_opacity=(0, 1),
        #             stroke_color=field_color
        #         )
        #         trail.apply_depth_test()
        #         field_trails.add(trail)
        #         
        #         glowdot_info.append({
        #             'glowdot': glowdot,
        #             'trail': trail,
        #             'path_index': path_idx,
        #             'base_t': base_t
        #         })
        # 
        # def update_field_glowdots(mob, dt):
        #     t = transformer_time_tracker.get_value()
        #     current_phase = np.sin(omega_transformer * t)
        #     current_magnitude = abs(np.sin(omega_transformer * t))
        #     opacity = 1.0 - current_magnitude
        #     oscillation_amplitude = 0.03
        #     
        #     for info in glowdot_info:
        #         glowdot = info['glowdot']
        #         trail = info['trail']
        #         path_index = info['path_index']
        #         base_t = info['base_t']
        #         
        #         t_offset = oscillation_amplitude * current_phase
        #         t_current = base_t + t_offset
        #         t_current = np.clip(t_current, 0.0, 1.0)
        #         
        #         new_pos = get_flux_point(t_current, path_index)
        #         glowdot.move_to(new_pos)
        #         glowdot.set_opacity(opacity)
        #         trail.set_opacity(opacity)
        # 
        # field_glowdots.add_updater(update_field_glowdots)
        # self.add(field_trails)
        # self.add(field_glowdots)
        
        # Empty groups for compatibility
        field_glowdots = Group()
        field_trails = Group()
        
        # === VOLTAGE GRAPHS ===
        # Create voltage vs time graph on the right
        graph_right_center = np.array([5, 0, 0])
        graph_width = 3.0
        graph_height = 2.0
        graph_origin = graph_right_center + LEFT * graph_width/2 + DOWN * graph_height/2
        
        # Axes for right graph - longer time range to show more oscillations
        time_range = 12.0  # Show 8 seconds to display more oscillations
        axes_right = Axes(
            x_range=[0, time_range, 1],
            y_range=[-1.5, 1.5, 0.5],
            width=graph_width,
            height=graph_height,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        axes_right.move_to(graph_right_center)
        axes_right_labels = VGroup(
            Tex("t", font_size=24, color=WHITE).set_color(PURPLE_A).next_to(axes_right.x_axis.get_end(), DOWN, buff=0.2),
            Tex("V", font_size=24, color=WHITE).set_color(TEAL).next_to(axes_right.y_axis.get_end(), LEFT, buff=0.2)
        )
        
        # Voltage curve for right graph (secondary coil - higher amplitude)
        V_max_right = 1.2
        voltage_curve_right = VMobject()
        voltage_curve_right.set_stroke(TEAL, width=3)
        # Store drawn points - start empty, will be built progressively
        voltage_curve_points_right = []
        voltage_start_time_right = transformer_time_tracker.get_value()
        
        # Glowdot starts at origin
        origin_right = axes_right.coords_to_point(0, 0)
        voltage_dot_right = GlowDot(radius=0.15, color=TEAL, glow_factor=3.0)
        voltage_dot_right.move_to(origin_right)
        voltage_trail_right = TracingTail(
            voltage_dot_right,
            time_traced=2.5,  # 5x longer (was 0.5)
            stroke_width=(0, 5),
            stroke_opacity=(0, 0.8),
            stroke_color=TEAL
        )
        
        def update_voltage_curve_right(mob):
            # Get current time from transformer tracker (perfect sync)
            t_current = transformer_time_tracker.get_value()
            t_elapsed = t_current - voltage_start_time_right
            
            # Don't add points until we've moved away from origin (t > small threshold)
            if t_elapsed < 0.01:
                # Too early, don't draw anything yet
                mob.set_points_as_corners([])
                return
            
            # Only draw up to current time - progressive drawing
            if t_elapsed <= time_range:
                # Still within first cycle - draw from 0 to current
                t_end = t_elapsed
            else:
                # Beyond first cycle - show last time_range seconds
                t_end = time_range
                # Remove old points to keep only last time_range seconds
                t_start = t_elapsed - time_range
                voltage_curve_points_right[:] = [
                    pt for pt in voltage_curve_points_right
                    if pt[0] >= axes_right.coords_to_point(t_start % time_range, 0)[0]
                ]
            
            # Add new point at current position
            t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
            # For ideal transformer: voltage V = V_max * sin(ωt), in phase with current
            V = V_max_right * np.sin(omega_transformer * t_current)  # Voltage: V = sin(ωt), in phase with current
            x = axes_right.coords_to_point(t_graph, 0)[0]
            y = axes_right.coords_to_point(0, V)[1]
            new_point = [x, y, 0]
            
            # Only add if it's a new point (not duplicate) and not at origin
            origin_point = axes_right.coords_to_point(0, 0)
            if np.linalg.norm(np.array(new_point) - np.array(origin_point)) > 0.01:
                if len(voltage_curve_points_right) == 0 or \
                   np.linalg.norm(np.array(new_point) - np.array(voltage_curve_points_right[-1])) > 0.01:
                    voltage_curve_points_right.append(new_point)
            
            # Update curve with accumulated points - only if we have at least 2 points
            if len(voltage_curve_points_right) > 1:
                mob.set_points_as_corners(voltage_curve_points_right)
            else:
                # Don't draw anything if we have less than 2 points (no line)
                mob.set_points_as_corners([])
        
        def update_voltage_dot_right(mob, dt):
            # Glowdot follows the current position on the curve
            t_current = transformer_time_tracker.get_value()
            t_elapsed = t_current - voltage_start_time_right
            # Map to graph x coordinates (wrap to stay in visible range)
            t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
            # For ideal transformer: voltage V = V_max * sin(ωt), in phase with current
            V = V_max_right * np.sin(omega_transformer * t_current)  # Voltage: V = sin(ωt), in phase with current
            x = axes_right.coords_to_point(t_graph, 0)[0]
            y = axes_right.coords_to_point(0, V)[1]
            mob.move_to([x, y, 0])
        
        # Fade in right graph
        self.play(
            DrawBorderThenFill(axes_right),
            DrawBorderThenFill(axes_right_labels),
            run_time=1.0
        )  # ⏱️ t = 0:08.00
        
        # Fade in glowdot at origin
        self.play(FadeIn(voltage_dot_right), run_time=0.5)  # ⏱️ t = 0:09.00
        
        # Add curve and dot with updaters - drawing starts immediately
        # voltage_curve_right.add_updater(update_voltage_curve_right)
        voltage_dot_right.add_updater(update_voltage_dot_right)
        # self.add(voltage_curve_right)
        self.add(voltage_trail_right)
        
        # Let it draw continuously
        self.wait(4.5)  # Pause before left graph  # ⏱️ t = 0:09.50
        
        # Create voltage vs time graph on the left (primary coil - lower amplitude)
        graph_left_center = np.array([-5, 0, 0])
        graph_origin_left = graph_left_center + RIGHT * graph_width/2 + DOWN * graph_height/2
        
        axes_left = Axes(
            x_range=[0, time_range, 1],
            y_range=[-1.5, 1.5, 0.5],
            width=graph_width,
            height=graph_height,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        axes_left.move_to(graph_left_center)
        axes_left_labels = VGroup(
            Tex(r"t", font_size=24, color=WHITE).set_color(PURPLE_A).next_to(axes_left.x_axis.get_end(), DOWN, buff=0.2),
            Tex(r"V", font_size=24, color=WHITE).set_color(TEAL).next_to(axes_left.y_axis.get_end(), LEFT, buff=0.2)
        )
        
        # Voltage curve for left graph (primary coil - lower amplitude)
        V_max_left = 0.4  # Much lower amplitude
        voltage_curve_left = VMobject()
        voltage_curve_left.set_stroke(TEAL, width=3)
        # Store drawn points - start empty, will be built progressively
        voltage_curve_points_left = []
        voltage_start_time_left = transformer_time_tracker.get_value()
        
        # Glowdot starts at origin
        origin_left = axes_left.coords_to_point(0, 0)
        voltage_dot_left = GlowDot(radius=0.15, color=TEAL, glow_factor=3.0)
        voltage_dot_left.move_to(origin_left)
        voltage_trail_left = TracingTail(
            voltage_dot_left,
            time_traced=2.5,  # 5x longer (was 0.5)
            stroke_width=(0, 5),
            stroke_opacity=(0, 0.8),
            stroke_color=TEAL
        )
        
        def update_voltage_curve_left(mob):
            # Get current time from transformer tracker (perfect sync)
            t_current = transformer_time_tracker.get_value()
            t_elapsed = t_current - voltage_start_time_left
            
            # Only draw up to current time - progressive drawing
            if t_elapsed <= time_range:
                # Still within first cycle - draw from 0 to current
                t_end = t_elapsed
            else:
                # Beyond first cycle - show last time_range seconds
                t_end = time_range
                # Remove old points to keep only last time_range seconds
                t_start = t_elapsed - time_range
                voltage_curve_points_left[:] = [
                    pt for pt in voltage_curve_points_left
                    if pt[0] >= axes_left.coords_to_point(t_start % time_range, 0)[0]
                ]
            
            # Add new point at current position
            t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
            # For ideal transformer: voltage V = V_max * sin(ωt), in phase with current
            V = V_max_left * np.sin(omega_transformer * t_current)  # Voltage: V = sin(ωt), in phase with current
            x = axes_left.coords_to_point(t_graph, 0)[0]
            y = axes_left.coords_to_point(0, V)[1]
            new_point = [x, y, 0]
            
            # Only add if it's a new point (not duplicate)
            if len(voltage_curve_points_left) == 0 or \
               np.linalg.norm(np.array(new_point) - np.array(voltage_curve_points_left[-1])) > 0.01:
                voltage_curve_points_left.append(new_point)
            
            # Update curve with accumulated points - only if we have at least 2 points
            if len(voltage_curve_points_left) > 1:
                mob.set_points_as_corners(voltage_curve_points_left)
            else:
                # Don't draw anything if we have less than 2 points (no line)
                mob.set_points_as_corners([])
        
        def update_voltage_dot_left(mob, dt):
            # Glowdot follows the current position on the curve
            t_current = transformer_time_tracker.get_value()
            t_elapsed = t_current - voltage_start_time_left
            # Map to graph x coordinates (wrap to stay in visible range)
            t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
            # For ideal transformer: voltage V = V_max * sin(ωt), in phase with current
            V = V_max_left * np.sin(omega_transformer * t_current)  # Voltage: V = sin(ωt), in phase with current
            x = axes_left.coords_to_point(t_graph, 0)[0]
            y = axes_left.coords_to_point(0, V)[1]
            mob.move_to([x, y, 0])
        
        # Fade in left graph
        self.play(
            DrawBorderThenFill(axes_left),
            DrawBorderThenFill(axes_left_labels),
            run_time=1.0
        )  # ⏱️ t = 0:14.00
        
        # Fade in glowdot at origin
        self.play(FadeIn(voltage_dot_left), run_time=0.5)  # ⏱️ t = 0:15.00
        
        # Add curve and dot with updaters - drawing starts immediately
        # voltage_curve_left.add_updater(update_voltage_curve_left)
        voltage_dot_left.add_updater(update_voltage_dot_left)
        # self.add(voltage_curve_left)
        self.add(voltage_trail_left)
        
        # Let it draw continuously for about 8 seconds
        self.wait(8.0)  # ⏱️ t = 0:15.50


    
        # Clear all updaters first to prevent geometry changes during fadeout
        primary_electrons.clear_updaters()
        secondary_electrons.clear_updaters()
        field_glowdots.clear_updaters()
        voltage_curve_right.clear_updaters()
        voltage_dot_right.clear_updaters()
        voltage_curve_left.clear_updaters()
        voltage_dot_left.clear_updaters()
        
        # Small wait to let updaters finish
        self.wait(0.1)  # ⏱️ t = 0:23.50
        
        # Collect all objects with changing geometry that need to be removed directly
        changing_geometry_objects = [
            voltage_curve_right,
            voltage_trail_right,
            voltage_curve_left,
            voltage_trail_left,
            primary_trails,
            secondary_trails
        ]
        if len(field_trails) > 0:
            changing_geometry_objects.append(field_trails)
        
        # Remove all objects with changing geometry directly
        for obj in changing_geometry_objects:
            try:
                self.remove(obj)
            except:
                pass  # Object might already be removed
        
        # Get all remaining mobjects and fade them out
        remaining_mobjects = list(self.mobjects)
        if remaining_mobjects:
            self.play(*[FadeOut(mob) for mob in remaining_mobjects], run_time=2.0)  # ⏱️ t = 0:23.60
        
        self.wait(0.5)  # ⏱️ t = 0:25.60
        
        # === PART 1: TITLE AND MAP ===
        # Title "Manhattan, 1882" at top-left
        title = TexText("Manhattan, 1882", font_size=42, color=WHITE)
        title.fix_in_frame()
        title.move_to(np.array([-3.25, 3.5, 0]))
        self.play(FadeIn(title))  # ⏱️ t = 0:26.10
        self.wait(0.5)  # ⏱️ t = 0:27.10
        
        # Fade in map image
        map_image = ImageMobject("New_york_map_zoomed.png")
        # map_image.fix_in_frame()
        map_image.set_height(7.0)  # Adjust size as needed
        map_image.move_to(np.array([-3.25, -0.25, 0]))  # Position below title, slightly left of center
        map_image.set_z_index(1)  # Lowest layer - map at the bottom
        
        # === CREATE GRIDS EARLY (will be faded in later) ===
        # Get actual map bounds from the image corners
        ul_corner = map_image.get_corner(UL)
        dr_corner = map_image.get_corner(DR)
        map_left = min(ul_corner[0], dr_corner[0])
        map_right = max(ul_corner[0], dr_corner[0])
        map_bottom = min(ul_corner[1], dr_corner[1])
        map_top = max(ul_corner[1], dr_corner[1])
        
        # Dense grid spacing for glowdots (increased density)
        glowdot_grid_spacing = 0.055  # Very dense grid of glowdots (was 0.1)
        
        # Helper function to check if a position is on land (light pixel) or water (dark pixel)
        # Use PIL image directly for more reliable coordinate mapping
        def is_land_position(pos):
            """Check if a position in manim coordinates is on land (light) or water (dark)"""
            try:
                # Get image bounds from the ImageMobject
                # Get corners in world coordinates
                ul_corner = map_image.get_corner(UL)
                dr_corner = map_image.get_corner(DR)
                
                # Map world coordinates to image coordinates (0-1 range)
                x0, y0 = ul_corner[0], ul_corner[1]
                x1, y1 = dr_corner[0], dr_corner[1]
                
                # Check if position is within image bounds
                if not (x0 <= pos[0] <= x1) or not (y1 <= pos[1] <= y0):  # Note: y is inverted
                    return False
                
                # Convert to image coordinate space (0-1)
                x_alpha = (pos[0] - x0) / (x1 - x0) if (x1 - x0) != 0 else 0
                y_alpha = (pos[1] - y1) / (y0 - y1) if (y0 - y1) != 0 else 0  # Inverted y
                
                # Clamp to [0, 1]
                x_alpha = np.clip(x_alpha, 0, 1)
                y_alpha = np.clip(y_alpha, 0, 1)
                
                # Get pixel coordinates
                pw, ph = map_image.image.size
                pixel_x = int((pw - 1) * x_alpha)
                pixel_y = int((ph - 1) * (1 - y_alpha))  # PIL has origin at top-left
                
                # Get pixel color
                pixel = map_image.image.getpixel((pixel_x, pixel_y))
                
                # Handle different image modes: grayscale (int), RGB (tuple), RGBA (tuple)
                if isinstance(pixel, int):
                    # Grayscale image - pixel is a single integer
                    rgb = np.array([pixel, pixel, pixel]) / 255.0
                elif isinstance(pixel, tuple):
                    # RGB or RGBA image - pixel is a tuple
                    if len(pixel) >= 3:
                        rgb = np.array(pixel[:3]) / 255.0
                    else:
                        rgb = np.array([pixel[0], pixel[0], pixel[0]]) / 255.0
                else:
                    # Fallback
                    rgb = np.array([0, 0, 0]) / 255.0
                
                # For grayscale, check average brightness
                # Water is dark (low values), land is light (high values)
                brightness = np.mean(rgb)
                # Threshold: values above 0.3 are considered land (white/grey)
                # Values below 0.3 are water (dark black)
                return brightness > 0.3
            except Exception as e:
                # If position is outside image bounds or any error, assume it's not land
                return False
        
        # Pearl Street position (needed for grid alignment and radius calculation)
        pearl_street_pos = np.array([-5.15, -1.25, 0])  # Just left of center
        
        # Create full grid of glowdots covering all land areas
        all_glowdots = Group()
        glowdots_near_power_station = Group()  # Within radius of first power station
        glowdots_far_from_power_station = Group()  # Rest of the glowdots
        
        # Radius around power station for initial fade-in
        power_station_radius = 1.2  # Adjust as needed
        
        # Create dense grid of glowdots
        x_positions = np.arange(map_left, map_right, glowdot_grid_spacing)
        y_positions = np.arange(map_bottom, map_top, glowdot_grid_spacing)
        
        for x in x_positions:
            for y in y_positions:
                position = np.array([x, y, 0])
                
                # Only create glowdot if position is on land (not water)
                if not is_land_position(position):
                    continue
                
                # Create glowdot
                glowdot = GlowDot(radius=0.125, color=YELLOW, glow_factor=2.5)
                glowdot.fix_in_frame()
                glowdot.move_to(position)
                glowdot.set_z_index(5)  # Middle layer - glowdots between map and squares
                all_glowdots.add(glowdot)
                
                # Check distance from power station
                distance = np.linalg.norm(position[:2] - pearl_street_pos[:2])
                if distance <= power_station_radius:
                    glowdots_near_power_station.add(glowdot)
                else:
                    glowdots_far_from_power_station.add(glowdot)
        
        # Add all glowdots to the scene (they start invisible with opacity=0)
        all_glowdots.set_z_index(10)
        
        # Create grid of power stations
        measureline_length = 0.5  # Will be defined later, but needed here
        grid_spacing = measureline_length
        
        # Calculate grid positions aligned with pearl_street_pos
        grid_offset_x = (pearl_street_pos[0] - map_left) % grid_spacing
        grid_offset_y = (pearl_street_pos[1] - map_bottom) % grid_spacing
        
        power_stations_grid = Group()
        
        x_station_positions = np.arange(map_left + grid_offset_x, map_right, grid_spacing)
        y_station_positions = np.arange(map_bottom + grid_offset_y, map_top, grid_spacing)
        
        for x in x_station_positions:
            for y in y_station_positions:
                position = np.array([x, y, 0])
                
                # Only create power station if position is on land (not water)
                if not is_land_position(position):
                    continue
                
                # Create tiny white square
                station = Square(side_length=0.15, fill_color=WHITE, fill_opacity=1.0, stroke_width=0.4,stroke_color=BLACK)
                station.fix_in_frame()
                station.move_to(position)
                station.set_z_index(12)  # Highest layer - squares on top
                power_stations_grid.add(station)
        
        # Add power stations grid to the scene
        power_stations_grid.set_z_index(12)  # Match individual station z-index
        
        # === PART 2: PEARL STREET POWER STATION ===
        # Note: pearl_street_pos was already defined above in grid creation
        power_station_square = Square(side_length=0.15, fill_color=WHITE, fill_opacity=1.0, stroke_width=0.4,stroke_color=BLACK)
        # power_station_square.fix_in_frame()
        power_station_square.move_to(pearl_street_pos)
        power_station_square.set_z_index(10)  # Highest layer - squares on top

        
        # Cluster of glowdots from all_glowdots within radius 0.7 of power station
        initial_radius = 0.7
        glowdots_cluster = Group()
        for glowdot in all_glowdots:
            glowdot_pos = glowdot.get_center()
            distance = np.linalg.norm(glowdot_pos[:2] - pearl_street_pos[:2])
            if distance <= initial_radius:
                glowdots_cluster.add(glowdot)
        
        glowdots_cluster.set_z_index(12)
        
        
        # === PART 3: THOMAS EDISON ===
        # Edison image on right side
        edison_image = ImageMobject("Thomas_Edison.jpg")
        edison_image.fix_in_frame()
        edison_image.set_height(3)
        edison_image.move_to(np.array([2.5, 1.75, 0]))
        
        # Edison caption
        edison_caption = TexText("Thomas Edison", font_size=32, color=WHITE)
        edison_caption.fix_in_frame()
        edison_caption.next_to(edison_image, UP, buff=0.2)
        self.play(FadeIn(map_image))  # ⏱️ t = 0:27.60
        self.wait(0.5)  # ⏱️ t = 0:28.60
        self.play(FadeIn(edison_image), FadeIn(edison_caption))  # ⏱️ t = 0:29.10
        self.wait(1.0)  # ⏱️ t = 0:30.10
        self.play(FadeIn(power_station_square))  # ⏱️ t = 0:31.10
        self.wait(0.3)  # ⏱️ t = 0:32.10
        self.play(FadeIn(glowdots_cluster))  # ⏱️ t = 0:32.40
        self.wait(2)  # ⏱️ t = 0:33.40
        
        # === PART 4: ONE-MILE MEASURELINE WITH UPDATER ANIMATION ===
        # Measureline from white square, going upwards and slightly right, length ~1 in manim units
        initial_measureline_length = 0.7
        measureline_angle = 0.7  # Slightly right of straight up
        
        # Create initial measureline
        initial_measureline_end = pearl_street_pos + np.array([
            initial_measureline_length * np.sin(measureline_angle),
            initial_measureline_length * np.cos(measureline_angle),
            0
        ])
        measureline = MeasureLine(
            start=pearl_street_pos,
            end=initial_measureline_end,
            tick_height=0.15,
            color=WHITE
        )
        measureline.set_z_index(15)
        
        # Create "1 mile" label
        measureline_label = TexText(r"1 mile", font_size=24, color=WHITE)
        measureline_label.fix_in_frame()
        measureline_label.set_z_index(15)
        measureline_label.next_to(measureline, RIGHT, buff=0.1)
        
        # Fade in measureline and label
        self.play(DrawBorderThenFill(measureline), FadeIn(measureline_label))  # ⏱️ t = 0:35.40
        self.wait(0.5)  # ⏱️ t = 0:36.40
        
        # Create ValueTracker for measureline length (1.0 = initial, 2.0 = doubled)
        measureline_scale_tracker = ValueTracker(1.0)
        
        # Updater for measureline - scales length based on tracker
        def update_measureline(mob):
            scale = measureline_scale_tracker.get_value()
            current_length = initial_measureline_length * scale
            new_end = pearl_street_pos + np.array([
                current_length * np.sin(measureline_angle),
                current_length * np.cos(measureline_angle),
                0
            ])
            new_measureline = MeasureLine(
                start=pearl_street_pos,
                end=new_end,
                tick_height=0.15,
                color=WHITE
            )
            new_measureline.set_z_index(15)
            mob.become(new_measureline)
        
        # Updater for label - updates text based on tracker
        def update_measureline_label(mob):
            scale = measureline_scale_tracker.get_value()
            miles = scale  # 1.0 -> "1.0 mile", 2.0 -> "2.0 miles"
            if abs(miles - 1.0) < 0.01:  # Close to 1.0
                text = r"1.0 mile"
            else:
                text = f"{miles:.1f} miles"
            new_label = TexText(text, font_size=24, color=WHITE)
            new_label.fix_in_frame()
            new_label.set_z_index(15)
            new_label.next_to(measureline, RIGHT, buff=0.1)
            mob.become(new_label)
        
        measureline.add_updater(update_measureline)
        measureline_label.add_updater(update_measureline_label)
        
        # === PART 5: ORANGE/RED CIRCULAR HAZE WITH MEASURELINE GROWTH ===
        # Function to create haze layers based on current measureline length
        def create_haze_layers(length):
            haze_outer_radius = length * 2  # Extend beyond measureline
            inner_radius = length  # Start from measureline radius (transparent inside)
            new_haze_layers = VGroup()
            
            for i in range(40):
                t = i / 39  # 0 to 1
                outer_radius = inner_radius + t * (haze_outer_radius - inner_radius)
                opacity = 0.1 * (t ** 2)
                
                if t < 0.5:
                    color = interpolate_color(orange_color, orange_color, t * 2)
                else:
                    color = interpolate_color(orange_color, vibrant_red, (t - 0.5) * 2)
                
                haze_layer = Annulus(
                    inner_radius=inner_radius,
                    outer_radius=outer_radius,
                    fill_color=color,
                    fill_opacity=opacity,
                    stroke_width=0
                )
                haze_layer.move_to(pearl_street_pos)
                haze_layer.set_z_index(10)
                new_haze_layers.add(haze_layer)
            
            return new_haze_layers
        
        # Create initial haze (invisible, will fade in)
        haze_layers = create_haze_layers(initial_measureline_length)
        haze_layers.set_z_index(10)
        # haze_layers.set_opacity(0, recurse=True)
        self.add(haze_layers)
        
        # # Updater for haze layers - recreates them when measureline scales
        # def update_haze_layers(mob):
        #     scale = measureline_scale_tracker.get_value()
        #     current_length = initial_measureline_length * scale
        #     new_haze = create_haze_layers(current_length)
        #     new_haze.set_z_index(10)
        #     # Preserve opacity
        #     opacity = mob.get_opacity() if hasattr(mob, 'get_opacity') else 0
        #     new_haze.set_opacity(opacity, recurse=True)
        #     mob.become(new_haze)
        
        # haze_layers.add_updater(update_haze_layers)
        
        # Animate: grow measureline to 2x, fade in haze simultaneously
        self.play(
            measureline_scale_tracker.animate.set_value(2.0),
            FadeIn(haze_layers),
            run_time=2.0
        )  # ⏱️ t = 0:36.90
        self.wait(1.0)  # ⏱️ t = 0:38.90
        
        # Reverse animation: shrink measureline back, fade out haze
        self.play(
            measureline_scale_tracker.animate.set_value(1.0),
            FadeOut(haze_layers),
            run_time=2.0
        )  # ⏱️ t = 0:39.90
        
        # Remove updaters
        measureline.clear_updaters()
        measureline_label.clear_updaters()
        # haze_layers.clear_updaters()
        
        # Remove haze from scene
        # self.remove(haze_layers)
        self.wait(0.5)  # ⏱️ t = 0:41.90

        measureline_copy = measureline.copy()
        measureline_label_copy = measureline_label.copy()
        self.remove(measureline,measureline_label)
        
        # Fade out square, glowdots cluster, measureline, and label
        self.play(
            FadeOut(power_station_square),
            FadeOut(glowdots_cluster),
            FadeOut(measureline_copy),
            FadeOut(measureline_label_copy),
            run_time=1.0
        )  # ⏱️ t = 0:42.40
        self.wait(0.5)  # ⏱️ t = 0:43.40
        
        # === PART 6: HAZE AROUND EDISON ===
        self.play(HazeAround(edison_image), HazeAround(edison_caption))  # ⏱️ t = 0:43.90
        self.wait(0.5)  # ⏱️ t = 0:44.90
        
        # === PART 7: FADE IN GRIDS (created earlier) ===
        # Phase 1: Fade in power stations grid (entire grid)
        self.play(FadeIn(power_stations_grid))  # ⏱️ t = 0:45.40
        self.wait(0.5)  # ⏱️ t = 0:46.40
        
        # Phase 2: Fade in entire glowdots grid (all glowdots at once)
        self.play(FadeIn(all_glowdots))  # ⏱️ t = 0:46.90
        self.wait(1.0)  # ⏱️ t = 0:47.90
        
        # Fade out glowdots after pause
        self.play(FadeOut(all_glowdots))  # ⏱️ t = 0:48.90
        self.wait(0.5)  # ⏱️ t = 0:49.90
        
        # Fade out everything onscreen
        # self.play(, run_time=1)
        
        # === PART 8: NIKOLA TESLA ===
        # Tesla image on lower right, below Edison's quote
        tesla_image = ImageMobject("NikolaTesla.jpeg")
        tesla_image.fix_in_frame()
        tesla_image.set_height(3)
        tesla_image.move_to(np.array([5.5, 1.75, 0]))  # Below Edison's quote
        
        # Tesla caption
        tesla_caption = TexText("Nikola Tesla", font_size=32, color=WHITE)
        tesla_caption.fix_in_frame()
        tesla_caption.next_to(tesla_image, UP, buff=0.2)
        self.play(*[FadeOut(mob) for mob in self.mobjects],FadeIn(tesla_image), FadeIn(tesla_caption))  # ⏱️ t = 0:50.40
        self.wait(0.3)  # ⏱️ t = 0:51.40
        
        # Tesla's quote
        tesla_quote = TexText(r"``Lets try reversing the \\ current direction hundreds \\ of times a second'' ", font_size=28, color=WHITE)
        tesla_quote.fix_in_frame()
        tesla_quote.next_to(tesla_image, DOWN, buff=0.3)
        # self.play(FadeInByLetter(tesla_quote))
        self.wait(0.5)  # ⏱️ t = 0:51.70
        
        # === PART 9: EDISON'S REACTION ===
        # Create Edison's quote (not shown, but needed for positioning)
        edison_quote = TexText(r" ``Build a power station \\ every mile'' ", font_size=28, color=WHITE)
        edison_quote.fix_in_frame()
        edison_quote.next_to(edison_image, DOWN, buff=0.3)
        
        # Transform Edison's quote to "That's insane"
        edison_reaction = TexText(r"``That's insane''", font_size=28, color=WHITE)
        edison_reaction.fix_in_frame()
        edison_reaction.move_to(edison_quote.get_center())
        # self.play(ReplacementTransform(edison_quote, edison_reaction))
        self.wait(3.0)  # Long pause  # ⏱️ t = 0:52.20
        
        # === PART 10: FINAL TEXT SEQUENCE (REORDERED) ===
        # First, fade out Tesla and Edison images, quotes, and USA text
        # self.play(
        #     # FadeOut(tesla_image),
        #     # FadeOut(tesla_caption),
        #     FadeOut(tesla_quote),
        #     # FadeOut(edison_image),
        #     # FadeOut(edison_caption),
        #     FadeOut(edison_reaction),
        #     FadeOut(usa_text),
        #     run_time=1.0
        # )
        self.wait(0.5)  # ⏱️ t = 0:55.20
        
        # REORDERED: "How AC electricity came to be" fades in first at the bottom
        final_text_bottom = TexText("How AC electricity came to be", font_size=32, color=WHITE)
        final_text_bottom.fix_in_frame()
        final_text_bottom.move_to(np.array([4, -3.75, 0]))
        self.play(FadeInByLetter(final_text_bottom))  # ⏱️ t = 0:55.70
        self.play(FlashAround(final_text_bottom),run_time=1)  # ⏱️ t = 0:56.70
        self.wait(0.5)  # ⏱️ t = 0:57.70
        
        # Then "How to electrically power the human race" fades in
        final_text_top = TexText("How to power the human race", font_size=32, color=WHITE)
        final_text_top.fix_in_frame()
        final_text_top.move_to(np.array([4, -0.75, 0]))

        
        # Then "Fundamentals of AC Electricity \\ Lecture 1:" above that
        lecture_title = TexText(r"\underline{Fundamentals of AC Electricity Lecture 1:}", font_size=28, color=WHITE)
        lecture_title.fix_in_frame()
        lecture_title.next_to(final_text_top, UP, buff=0.3)
        self.play(FadeInByLetter(lecture_title))  # ⏱️ t = 0:58.20
        self.wait(0.5)  # ⏱️ t = 0:59.20
        self.play(FadeInByLetter(final_text_top))  # ⏱️ t = 0:59.70
        self.wait(0.5)  # ⏱️ t = 1:00.70
        
        # Arrow pointing down from "How to electrically power..."
        arrow1_start = final_text_top.get_bottom()
        arrow1_end = arrow1_start + DOWN * 0.8
        arrow1 = Arrow(start=arrow1_start, end=arrow1_end, stroke_width=4, color=WHITE)
        arrow1.fix_in_frame()
        self.play(GrowArrow(arrow1))  # ⏱️ t = 1:01.20
        self.wait(0.3)  # ⏱️ t = 1:02.20
        
        # "The war of the currents" below first arrow
        war_text = TexText("The war of the currents", font_size=32, color=WHITE)
        war_text.fix_in_frame()
        war_text.next_to(arrow1, DOWN, buff=0.2)
        self.play(FadeInByLetter(war_text))  # ⏱️ t = 1:02.50
        self.wait(0.5)  # ⏱️ t = 1:03.50
        
        # Second arrow pointing down
        arrow2_start = war_text.get_bottom()
        arrow2_end = arrow2_start + DOWN * 0.8
        arrow2 = Arrow(start=arrow2_start, end=arrow2_end, stroke_width=4, color=WHITE)
        arrow2.fix_in_frame()
        self.play(GrowArrow(arrow2))  # ⏱️ t = 1:04.00
        self.wait(0.3)  # ⏱️ t = 1:05.00
        
        # "Solved by fundamental physics" below second arrow
        solved_text = TexText("Decided by fundamental physics", font_size=32, color=WHITE)
        solved_text.fix_in_frame()
        solved_text.next_to(arrow2, DOWN, buff=0.2)
        self.play(FadeInByLetter(solved_text))  # ⏱️ t = 1:05.30
        self.wait(0.5)  # ⏱️ t = 1:06.30
        
        # Third arrow pointing down
        arrow3_start = solved_text.get_bottom()
        arrow3_end = arrow3_start + DOWN * 0.8
        arrow3 = Arrow(start=arrow3_start, end=arrow3_end, stroke_width=4, color=WHITE)
        arrow3.fix_in_frame()
        self.play(GrowArrow(arrow3))  # ⏱️ t = 1:06.80
        self.wait(0.3)  # ⏱️ t = 1:07.80
        
        # "How AC electricity came to be" should already be at the bottom (faded in first)
        # Just make sure it's positioned correctly below arrow3
        # final_text_bottom.next_to(arrow3, DOWN, buff=0.2)
        self.wait(2.0)  # ⏱️ t = 1:08.10
        
        # === PART 11: FINAL FADE OUT ===
        # Fade out everything except the Manhattan map diagram
        # Keep: map_image, title (or remove title too? Let's keep just the map as requested)
            # FadeOut(title),
            # FadeOut(power_station_square),
            # FadeOut(glowdots_cluster),
            # FadeOut(measureline),
            # FadeOut(haze_layers),
            # FadeOut(all_glowdots),
        self.play(
            FadeOut(power_stations_grid),
            FadeOut(lecture_title),
            FadeOut(final_text_top),
            FadeOut(arrow1),
            FadeOut(war_text),
            FadeOut(arrow2),
            FadeOut(solved_text),
            FadeOut(arrow3),
            FadeOut(final_text_bottom),
            run_time=2.0
        )  # ⏱️ t = 1:10.10
        self.wait(1.0)  # ⏱️ t = 1:12.10
        
        # === PART 12: TRANSFORMER ANIMATION ===
        # Fade out map
        self.play(FadeOut(map_image), FadeOut(title), run_time=1.0)  # ⏱️ t = 1:13.10
        self.wait(0.5)  # ⏱️ t = 1:14.10
        
        # Fade in Tesla image and caption
        tesla_image_new = ImageMobject("NikolaTesla.jpeg")
        tesla_image_new.fix_in_frame()
        tesla_image_new.set_height(3)
        tesla_image_new.move_to(np.array([-4, 2.5, 0]))  # Top left
        
        tesla_caption_new = TexText("Nikola Tesla", font_size=32, color=WHITE)
        tesla_caption_new.fix_in_frame()
        tesla_caption_new.next_to(tesla_image_new, UP, buff=0.2)
        
        self.play(FadeIn(tesla_image_new), FadeIn(tesla_caption_new), run_time=1.0)  # ⏱️ t = 1:14.60
        self.wait(0.5)  # ⏱️ t = 1:15.60
        
        # Create transformer: square iron frame with two coils
        # Transformer center position
        transformer_center = np.array([2, 0, 0])
        
        # Iron core: square frame (cube with square hole through middle)
        # Doubled size, thinner along z-axis
        frame_size = 4.0  # Outer size of square frame (doubled from 2.0)
        frame_thickness = 1  # Thickness of frame bars
        frame_depth = 1.0  # Depth along z-axis (reduced from frame_size)
        inner_hole_size = 1.5  # Size of square hole
        
        # Darker grey color for iron core
        iron_core_color = "#1A1A1A"  # Much darker grey
        
        # Create square frame using 4 vertical bars
        # Left bar
        left_bar = Prism(
            width=frame_thickness,
            height=frame_size,
            depth=frame_depth,
            color=iron_core_color
        )
        left_bar.move_to(transformer_center + LEFT * (frame_size/2 - frame_thickness/2))
        left_bar.set_opacity(1.0)  # Fully opaque
        
        # Right bar
        right_bar = Prism(
            width=frame_thickness,
            height=frame_size,
            depth=frame_depth,
            color=iron_core_color
        )
        right_bar.move_to(transformer_center + RIGHT * (frame_size/2 - frame_thickness/2))
        right_bar.set_opacity(1.0)  # Fully opaque
        
        # Top bar
        top_bar = Prism(
            width=frame_size - 2*frame_thickness,
            height=frame_thickness,
            depth=frame_depth,
            color=iron_core_color
        )
        top_bar.move_to(transformer_center + UP * (frame_size/2 - frame_thickness/2))
        top_bar.set_opacity(1.0)  # Fully opaque
        
        # Bottom bar
        bottom_bar = Prism(
            width=frame_size - 2*frame_thickness,
            height=frame_thickness,
            depth=frame_depth,
            color=iron_core_color
        )
        bottom_bar.move_to(transformer_center + DOWN * (frame_size/2 - frame_thickness/2))
        bottom_bar.set_opacity(1.0)  # Fully opaque
        
        # Group all frame pieces
        iron_core = Group(left_bar, right_bar, top_bar, bottom_bar)
        iron_core.set_shading(reflectiveness=0.2, gloss=0.1, shadow=0.2)
        iron_core.set_opacity(1.0)  # Ensure the entire group is fully opaque
        
        # Note: Prism objects don't work with add_surface_grid, so we skip the mesh
        # Create empty group for consistency with animation code
        core_mesh = Group()
        
        # Create coils: 3D cylinder spirals wrapping around side pillars
        # Primary coil (left side) and Secondary coil (right side)
        num_coil_turns_left = 4  # Fewer turns for left coil
        num_coil_turns_right = 8  # More turns for right coil
        coil_scale = 0.2  # Scale factor to shrink the coil frame relative to iron core
        copper_color = "#B87333"  # Copper color
        
        coil_winding_height = frame_size * 0.3  # Height range for coil winding (reduced for snug fit)
        coil_winding_start_y = transformer_center[1] - coil_winding_height/2
        coil_opacity = 0.5  # Translucency for coils
        
        # Wire tube parameters
        wire_tube_radius = 0.03  # Radius of the wire cylinder (even smaller)
        wire_tube_color = copper_color
        
        # === OLD COIL IMPLEMENTATION (COMMENTED OUT) ===
        # def create_coil_turn(turn_index, side='left'):
        #     """
        #     Create a single coil turn as a small square frame (like iron core)
        #     turn_index: which turn (0 to num_coil_turns-1)
        #     side: 'left' or 'right'
        #     """
        #     # Create a small square frame identical to iron core structure
        #     coil_frame_size = frame_size * coil_scale
        #     coil_frame_thickness = frame_thickness * coil_scale
        #     coil_frame_depth = frame_depth * coil_scale
        #     
        #     # Create the 4 bars of the square frame
        #     coil_left_bar = Prism(
        #         width=coil_frame_thickness,
        #         height=coil_frame_size,
        #         depth=coil_frame_depth,
        #         color=copper_color
        #     )
        #     coil_right_bar = Prism(
        #         width=coil_frame_thickness,
        #         height=coil_frame_size,
        #         depth=coil_frame_depth,
        #         color=copper_color
        #     )
        #     coil_top_bar = Prism(
        #         width=coil_frame_size - 2*coil_frame_thickness,
        #         height=coil_frame_thickness,
        #         depth=coil_frame_depth,
        #         color=copper_color
        #     )
        #     coil_bottom_bar = Prism(
        #         width=coil_frame_size - 2*coil_frame_thickness,
        #         height=coil_frame_thickness,
        #         depth=coil_frame_depth,
        #         color=copper_color
        #     )
        #     
        #     # Group the frame
        #     coil_turn = Group(coil_left_bar, coil_right_bar, coil_top_bar, coil_bottom_bar)
        #     coil_turn.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
        #     # Make translucent
        #     coil_turn.set_opacity(coil_opacity)
        #     
        #     # Rotate 90 degrees around Y axis so it lies normal (perpendicular) to the iron core
        #     # The iron core is in the XY plane, so we rotate the coil to be in the XZ plane
        #     coil_turn.rotate(PI/2, axis=UP, about_point=ORIGIN)
        #     
        #     # Position it around the left or right pillar
        #     # Vertical position of this turn - spread out more with spacing
        #     # Use larger spacing between turns
        #     turn_spacing = coil_winding_height / (num_coil_turns - 1) if num_coil_turns > 1 else 0
        #     y_center = coil_winding_start_y + turn_index * turn_spacing
        #     
        #     # X position (on left or right side, centered on the pillar)
        #     if side == 'left':
        #         x_center = transformer_center[0] - frame_size/2 + frame_thickness/2
        #     else:  # right
        #         x_center = transformer_center[0] + frame_size/2 - frame_thickness/2
        #     
        #     z_center = transformer_center[2]
        #     
        #     # Move the coil turn to wrap around the pillar
        #     coil_turn.move_to(np.array([x_center, y_center, z_center]))
        #     
        #     return coil_turn
        # === END OLD COIL IMPLEMENTATION ===
        
        # === NEW SPIRAL WIRE IMPLEMENTATION ===
        def create_spiral_wire(side='left', num_turns=None):
            """
            Create a 3D spiral spring wrapping around a side pillar of the iron core.
            The spiral wraps vertically around the pillar, with extensions at top and bottom
            that stick out away from the core.
            
            Parameters:
            -----------
            side : str, 'left' or 'right'
                Which side pillar to wrap around
            num_turns : int, optional
                Number of turns. If None, uses default for the side.
            """
            spiral_group = Group()
            
            # Determine which pillar to wrap around and number of turns
            if side == 'left':
                pillar_x = transformer_center[0] - frame_size/2 + frame_thickness/2
                if num_turns is None:
                    num_turns = num_coil_turns_left
            else:  # right
                pillar_x = transformer_center[0] + frame_size/2 - frame_thickness/2
                if num_turns is None:
                    num_turns = num_coil_turns_right
            
            z_center = transformer_center[2]
            
            # Spiral parameters - larger radius for more visible spring
            spiral_radius = (frame_thickness/2 + wire_tube_radius) * 1.4  # Larger radius for more visible spring
            num_spiral_segments = 1000  # Very high number for smooth spring appearance
            extension_length = 1.5  # Length of top/bottom extensions (increased for more visible wire ends)
            
            # Calculate spiral path
            y_bottom = coil_winding_start_y
            y_top = coil_winding_start_y + coil_winding_height
            total_height = y_top - y_bottom
            
            # Helper function to get spiral point
            def get_spiral_point_local(t):
                """Get a point on the spiral path (t from 0 to 1)"""
                # Vertical position (y coordinate)
                y = y_bottom + t * total_height
                
                # Angular position (wraps around multiple times)
                # For left side: start at PI (pointing left/outside), for right side: start at 0 (pointing right/outside)
                angle_offset = PI if side == 'left' else 0
                angle = angle_offset + num_turns * 2 * PI * t
                
                # Position on spiral
                x = pillar_x + spiral_radius * np.cos(angle)
                z = z_center + spiral_radius * np.sin(angle)
                
                return np.array([x, y, z])
            
            # Create spiral segments as cylinders (spring-like appearance)
            # Use overlapping segments to eliminate gaps
            overlap_factor = 1.2  # Extend each segment by 20% to ensure good overlap
            for i in range(num_spiral_segments):
                # Parameter from 0 to 1 along the spiral
                t = i / (num_spiral_segments - 1)
                
                # Get current and next point for direction
                if i < num_spiral_segments - 1:
                    t_next = (i + 1) / (num_spiral_segments - 1)
                    start_point = get_spiral_point_local(t)
                    end_point = get_spiral_point_local(t_next)
                    
                    # Direction vector
                    direction = end_point - start_point
                    length = np.linalg.norm(direction)
                    
                    if length > 0:
                        direction = direction / length
                        
                        # Extend the segment slightly to ensure overlap with next segment
                        extended_length = length * overlap_factor
                        
                        # Create cylinder segment with extended length
                        segment = Cylinder(
                            radius=wire_tube_radius,
                            height=extended_length,
                            axis=direction,
                            color=wire_tube_color,
                            resolution=(16, 8)
                        )
                        # Position at the midpoint of the extended segment
                        segment.move_to(start_point + direction * extended_length/2)
                        segment.set_opacity(coil_opacity)
                        
                        # Add surface grid mesh to the segment
                        # try:
                        #     segment_mesh = add_surface_grid(
                        #         segment,
                        #         grid_resolution=(8, 4),
                        #         grid_color=GREY_A,
                        #         grid_opacity=0.6,
                        #         grid_stroke_width=0.3,
                        #         normal_nudge=1e-3
                        #     )
                        #     spiral_group.add(segment_mesh)
                        # except:
                        #     # If mesh fails, just add the segment without mesh
                        #     pass
                        
                        spiral_group.add(segment)
            
            # Add top extension (sticking out away from transformer center)
            top_extension_start = get_spiral_point_local(1.0)  # Top of spiral
            # Direction should always point away from transformer center based on side
            # For left side: point left (negative x), for right side: point right (positive x)
            if side == 'left':
                extension_dir_top = LEFT.copy()
            else:
                extension_dir_top = RIGHT.copy()
            
            top_extension_end = top_extension_start + extension_dir_top * extension_length
            
            # Create top extension as cylinder
            top_extension = Cylinder(
                radius=wire_tube_radius,
                height=extension_length,
                axis=extension_dir_top,
                color=wire_tube_color,
                resolution=(16, 8)
            )
            top_extension.move_to((top_extension_start + top_extension_end) / 2)
            top_extension.set_opacity(coil_opacity)
            
            # Add surface grid mesh to top extension
            # try:
            #     top_extension_mesh = add_surface_grid(
            #         top_extension,
            #         grid_resolution=(2, 1),
            #         grid_color=GREY_A,
            #         grid_opacity=1,
            #         grid_stroke_width=0.3,
            #         normal_nudge=1e-3
            #     )
            #     spiral_group.add(top_extension_mesh)
            # except:
            #     pass
            
            spiral_group.add(top_extension)
            
            # Add bottom extension (sticking out away from transformer center)
            bottom_extension_start = get_spiral_point_local(0.0)  # Bottom of spiral
            # Direction should always point away from transformer center based on side
            # For left side: point left (negative x), for right side: point right (positive x)
            if side == 'left':
                extension_dir_bottom = LEFT.copy()
            else:
                extension_dir_bottom = RIGHT.copy()
            
            bottom_extension_end = bottom_extension_start + extension_dir_bottom * extension_length
            
            # Create bottom extension as cylinder
            bottom_extension = Cylinder(
                radius=wire_tube_radius,
                height=extension_length,
                axis=extension_dir_bottom,
                color=wire_tube_color,
                resolution=(16, 8)
            )
            bottom_extension.move_to((bottom_extension_start + bottom_extension_end) / 2)
            bottom_extension.set_opacity(coil_opacity)
            
            # Add surface grid mesh to bottom extension
            # try:
            #     bottom_extension_mesh = add_surface_grid(
            #         bottom_extension,
            #         grid_resolution=(2, 1),
            #         grid_color=GREY_A,
            #         grid_opacity=1,
            #         grid_stroke_width=0.3,
            #         normal_nudge=1e-3
            #     )
            #     spiral_group.add(bottom_extension_mesh)
            # except:
            #     pass
            
            spiral_group.add(bottom_extension)
            
            return spiral_group
        
        # Create spiral wires
        primary_wire_tubes = create_spiral_wire('left')
        secondary_wire_tubes = create_spiral_wire('right')
        
        # Empty groups for old coil segments (for compatibility with animation code)
        primary_coil_segments = Group()
        secondary_coil_segments = Group()
        
        # Function to get point along spiral path for electron distribution
        # Includes extensions at both ends
        def get_spiral_point(t, side='left'):
            """
            Get a point along the full wire path (including extensions)
            t: parameter from 0 to 1 along the full path:
               - 0.0 to 0.1: bottom extension (from extension end to spiral bottom)
               - 0.1 to 0.9: spiral path (bottom to top)
               - 0.9 to 1.0: top extension (from spiral top to extension end)
            side: 'left' or 'right'
            """
            # Determine which pillar
            if side == 'left':
                pillar_x = transformer_center[0] - frame_size/2 + frame_thickness/2
            else:
                pillar_x = transformer_center[0] + frame_size/2 - frame_thickness/2
            
            z_center = transformer_center[2]
            spiral_radius = (frame_thickness/2 + wire_tube_radius) * 1.4  # Match the radius in create_spiral_wire
            extension_length = 1.5  # Match extension_length in create_spiral_wire
            
            # Vertical positions
            y_bottom = coil_winding_start_y
            y_top = coil_winding_start_y + coil_winding_height
            
            # Bottom extension (t = 0.0 to 0.1)
            if t < 0.1:
                extension_t = t / 0.1  # 0 to 1 along bottom extension
                # Start at bottom spiral start - use correct angle offset for side
                angle_offset = PI if side == 'left' else 0
                bottom_spiral_start = np.array([
                    pillar_x + spiral_radius * np.cos(angle_offset),  # Angle at bottom (outside)
                    y_bottom,
                    z_center + spiral_radius * np.sin(angle_offset)
                ])
                # Direction should always point away from transformer center based on side
                # For left side: point left (negative x), for right side: point right (positive x)
                if side == 'left':
                    extension_dir_bottom = LEFT.copy()
                else:
                    extension_dir_bottom = RIGHT.copy()
                
                # Bottom extension goes from extension end (furthest) to spiral start
                extension_end = bottom_spiral_start + extension_dir_bottom * extension_length
                return extension_end + (bottom_spiral_start - extension_end) * extension_t
            
            # Top extension (t = 0.9 to 1.0)
            elif t > 0.9:
                extension_t = (t - 0.9) / 0.1  # 0 to 1 along top extension
                # Start at top spiral end - use correct angle offset for side
                angle_offset = PI if side == 'left' else 0
                num_turns = num_coil_turns_left if side == 'left' else num_coil_turns_right
                top_angle = angle_offset + num_turns * 2 * PI
                top_spiral_end = np.array([
                    pillar_x + spiral_radius * np.cos(top_angle),
                    y_top,
                    z_center + spiral_radius * np.sin(top_angle)
                ])
                # Direction should always point away from transformer center based on side
                # For left side: point left (negative x), for right side: point right (positive x)
                if side == 'left':
                    extension_dir_top = LEFT.copy()
                else:
                    extension_dir_top = RIGHT.copy()
                
                # Top extension goes from spiral end to extension end (furthest)
                extension_end = top_spiral_end + extension_dir_top * extension_length
                return top_spiral_end + (extension_end - top_spiral_end) * extension_t
            
            # Spiral path (t = 0.1 to 0.9)
            else:
                # Map t from [0.1, 0.9] to [0, 1] for spiral
                spiral_t = (t - 0.1) / 0.8
                y = y_bottom + spiral_t * (y_top - y_bottom)
                # Use correct angle offset for side
                angle_offset = PI if side == 'left' else 0
                num_turns = num_coil_turns_left if side == 'left' else num_coil_turns_right
                angle = angle_offset + num_turns * 2 * PI * spiral_t
                x = pillar_x + spiral_radius * np.cos(angle)
                z = z_center + spiral_radius * np.sin(angle)
                return np.array([x, y, z])
        
        # === OLD SQUARE FRAME POINT FUNCTION (COMMENTED OUT) ===
        # def get_square_frame_point(t, turn_index, side='left'):
        #     """
        #     Get a point along the square frame path of a coil turn
        #     t: parameter from 0 to 1 along the square frame (0 = start, 1 = full loop)
        #     turn_index: which turn (0 to num_coil_turns-1)
        #     side: 'left' or 'right'
        #     """
        #     # Vertical position of this turn - spread out more with spacing
        #     turn_spacing = coil_winding_height / (num_coil_turns - 1) if num_coil_turns > 1 else 0
        #     y_center = coil_winding_start_y + turn_index * turn_spacing
        #     
        #     # Size of the square frame (rotated, so it's in XZ plane)
        #     coil_frame_size = frame_size * coil_scale
        #     
        #     # X position (on left or right side)
        #     if side == 'left':
        #         x_center = transformer_center[0] - frame_size/2 + frame_thickness/2
        #     else:
        #         x_center = transformer_center[0] + frame_size/2 - frame_thickness/2
        #     
        #     z_center = transformer_center[2]
        #     
        #     # Parameterize the square frame (rotated 90° around Y, so in XZ plane)
        #     # 0-0.25 = front side (left to right in X), 0.25-0.5 = right side (front to back in Z),
        #     # 0.5-0.75 = back side (right to left in X), 0.75-1.0 = left side (back to front in Z)
        #     t_wrapped = t % 1.0
        #     if t_wrapped < 0:
        #         t_wrapped += 1.0
        #     
        #     if t_wrapped < 0.25:  # Front side (left to right in X)
        #         local_t = t_wrapped / 0.25
        #         x = x_center - coil_frame_size/2 + local_t * coil_frame_size
        #         y = y_center
        #         z = z_center + coil_frame_size/2
        #     elif t_wrapped < 0.5:  # Right side (front to back in Z)
        #         local_t = (t_wrapped - 0.25) / 0.25
        #         x = x_center + coil_frame_size/2
        #         y = y_center
        #         z = z_center + coil_frame_size/2 - local_t * coil_frame_size
        #     elif t_wrapped < 0.75:  # Back side (right to left in X)
        #         local_t = (t_wrapped - 0.5) / 0.25
        #         x = x_center + coil_frame_size/2 - local_t * coil_frame_size
        #         y = y_center
        #         z = z_center - coil_frame_size/2
        #     else:  # Left side (back to front in Z)
        #         local_t = (t_wrapped - 0.75) / 0.25
        #         x = x_center - coil_frame_size/2
        #         y = y_center
        #         z = z_center - coil_frame_size/2 + local_t * coil_frame_size
        #     
        #     return np.array([x, y, z])
        # === END OLD SQUARE FRAME POINT FUNCTION ===
        
        # Create glowdots for both coils along the spiral path - single line of large dots
        electron_radius = 0.1  # Much larger glowdots
        electron_color = BLUE_C
        
        primary_electrons = Group()
        secondary_electrons = Group()
        
        # Store base positions for each electron (just t parameter along spiral)
        primary_electron_positions = []
        secondary_electron_positions = []
        
        # Number of glowdots along the spiral - single line
        num_electrons = 50  # Fewer, larger dots in a single line
        
        # === OLD WIRE TUBE CREATION (COMMENTED OUT) ===
        # def create_wire_tube_for_turn(turn_index, side='left'):
        #     """
        #     Create a 3D wire tube (torus-like) following the square frame path
        #     """
        #     wire_tube_group = Group()
        #     coil_frame_size = frame_size * coil_scale
        #     # Vertical position - spread out more with spacing
        #     turn_spacing = coil_winding_height / (num_coil_turns - 1) if num_coil_turns > 1 else 0
        #     y_center = coil_winding_start_y + turn_index * turn_spacing
        #     
        #     if side == 'left':
        #         x_center = transformer_center[0] - frame_size/2 + frame_thickness/2
        #     else:
        #         x_center = transformer_center[0] + frame_size/2 - frame_thickness/2
        #     z_center = transformer_center[2]
        #     
        #     # Create 4 sides of the square frame as wire tubes
        #     # Front side (left to right in X)
        #     for i in range(num_segments_per_side):
        #         t1 = i / num_segments_per_side
        #         t2 = (i + 1) / num_segments_per_side
        #         x1 = x_center - coil_frame_size/2 + t1 * coil_frame_size
        #         x2 = x_center - coil_frame_size/2 + t2 * coil_frame_size
        #         y = y_center
        #         z = z_center + coil_frame_size/2
        #         
        #         p1 = np.array([x1, y, z])
        #         p2 = np.array([x2, y, z])
        #         direction = p2 - p1
        #         length = np.linalg.norm(direction)
        #         if length > 0:
        #             direction = direction / length
        #             segment = Cylinder(
        #                 radius=wire_tube_radius,
        #                 height=length,
        #                 axis=direction,
        #                 color=wire_tube_color,
        #                 resolution=(16, 8)
        #             )
        #             segment.move_to((p1 + p2) / 2)
        #             # Make translucent
        #             segment.set_opacity(coil_opacity)
        #             wire_tube_group.add(segment)
        #     
        #     # Right side (front to back in Z)
        #     for i in range(num_segments_per_side):
        #         t1 = i / num_segments_per_side
        #         t2 = (i + 1) / num_segments_per_side
        #         x = x_center + coil_frame_size/2
        #         y = y_center
        #         z1 = z_center + coil_frame_size/2 - t1 * coil_frame_size
        #         z2 = z_center + coil_frame_size/2 - t2 * coil_frame_size
        #         
        #         p1 = np.array([x, y, z1])
        #         p2 = np.array([x, y, z2])
        #         direction = p2 - p1
        #         length = np.linalg.norm(direction)
        #         if length > 0:
        #             direction = direction / length
        #             segment = Cylinder(
        #                 radius=wire_tube_radius,
        #                 height=length,
        #                 axis=direction,
        #                 color=wire_tube_color,
        #                 resolution=(16, 8)
        #             )
        #             segment.move_to((p1 + p2) / 2)
        #             # Make translucent
        #             segment.set_opacity(coil_opacity)
        #             wire_tube_group.add(segment)
        #     
        #     # Back side (right to left in X)
        #     for i in range(num_segments_per_side):
        #         t1 = i / num_segments_per_side
        #         t2 = (i + 1) / num_segments_per_side
        #         x1 = x_center + coil_frame_size/2 - t1 * coil_frame_size
        #         x2 = x_center + coil_frame_size/2 - t2 * coil_frame_size
        #         y = y_center
        #         z = z_center - coil_frame_size/2
        #         
        #         p1 = np.array([x1, y, z])
        #         p2 = np.array([x2, y, z])
        #         direction = p2 - p1
        #         length = np.linalg.norm(direction)
        #         if length > 0:
        #             direction = direction / length
        #             segment = Cylinder(
        #                 radius=wire_tube_radius,
        #                 height=length,
        #                 axis=direction,
        #                 color=wire_tube_color,
        #                 resolution=(16, 8)
        #             )
        #             segment.move_to((p1 + p2) / 2)
        #             # Make translucent
        #             segment.set_opacity(coil_opacity)
        #             wire_tube_group.add(segment)
        #     
        #     # Left side (back to front in Z)
        #     for i in range(num_segments_per_side):
        #         t1 = i / num_segments_per_side
        #         t2 = (i + 1) / num_segments_per_side
        #         x = x_center - coil_frame_size/2
        #         y = y_center
        #         z1 = z_center - coil_frame_size/2 + t1 * coil_frame_size
        #         z2 = z_center - coil_frame_size/2 + t2 * coil_frame_size
        #         
        #         p1 = np.array([x, y, z1])
        #         p2 = np.array([x, y, z2])
        #         direction = p2 - p1
        #         length = np.linalg.norm(direction)
        #         if length > 0:
        #             direction = direction / length
        #             segment = Cylinder(
        #                 radius=wire_tube_radius,
        #                 height=length,
        #                 axis=direction,
        #                 color=wire_tube_color,
        #                 resolution=(16, 8)
        #             )
        #             segment.move_to((p1 + p2) / 2)
        #             # Make translucent
        #             segment.set_opacity(coil_opacity)
        #             wire_tube_group.add(segment)
        #     
        #     # Add spheres at the 4 corners to create smooth curved connections
        #     # Front-left corner
        #     corner_fl = SphereNoArtifacts(
        #         radius=wire_tube_radius,
        #         resolution=(16, 16),
        #         color=wire_tube_color
        #     )
        #     corner_fl.move_to(np.array([
        #         x_center - coil_frame_size/2,
        #         y_center,
        #         z_center + coil_frame_size/2
        #     ]))
        #     corner_fl.set_opacity(coil_opacity)
        #     wire_tube_group.add(corner_fl)
        #     
        #     # Front-right corner
        #     corner_fr = SphereNoArtifacts(
        #         radius=wire_tube_radius,
        #         resolution=(16, 16),
        #         color=wire_tube_color
        #     )
        #     corner_fr.move_to(np.array([
        #         x_center + coil_frame_size/2,
        #         y_center,
        #         z_center + coil_frame_size/2
        #     ]))
        #     corner_fr.set_opacity(coil_opacity)
        #     wire_tube_group.add(corner_fr)
        #     
        #     # Back-right corner
        #     corner_br = SphereNoArtifacts(
        #         radius=wire_tube_radius,
        #         resolution=(16, 16),
        #         color=wire_tube_color
        #     )
        #     corner_br.move_to(np.array([
        #         x_center + coil_frame_size/2,
        #         y_center,
        #         z_center - coil_frame_size/2
        #     ]))
        #     corner_br.set_opacity(coil_opacity)
        #     wire_tube_group.add(corner_br)
        #     
        #     # Back-left corner
        #     corner_bl = SphereNoArtifacts(
        #         radius=wire_tube_radius,
        #         resolution=(16, 16),
        #         color=wire_tube_color
        #     )
        #     corner_bl.move_to(np.array([
        #         x_center - coil_frame_size/2,
        #         y_center,
        #         z_center - coil_frame_size/2
        #     ]))
        #     corner_bl.set_opacity(coil_opacity)
        #     wire_tube_group.add(corner_bl)
        #     
        #     return wire_tube_group
        # === END OLD WIRE TUBE CREATION ===
        
        # Create electrons along the spiral path - single line of large dots with trails
        primary_trails = Group()
        secondary_trails = Group()
        
        for i in range(num_electrons):
            t = i / (num_electrons - 1) if num_electrons > 1 else 0.5  # 0 to 1 along spiral
            
            # Primary coil electron - single dot on the spiral path (much brighter)
            electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=2.0)
            electron.move_to(get_spiral_point(t, 'left'))
            # Enable depth testing so glowdot is properly occluded by iron core
            electron.apply_depth_test()
            primary_electrons.add(electron)
            primary_electron_positions.append({'t': t})
            
            # Create trail for primary electron (larger and longer)
            trail = TracingTail(
                electron,
                time_traced=1.5,  # How long the tail is (increased from 0.8)
                stroke_width=(0, 6),  # Width fades from 0 to 6 (increased from 3)
                stroke_opacity=(0, 1),  # Opacity fades from 0 to 0.8 (increased from 0.7)
                stroke_color=electron_color
            )
            # Enable depth testing for trail so it works in 3D
            trail.apply_depth_test()
            primary_trails.add(trail)
            
            # Secondary coil electron - single dot on the spiral path (much brighter)
            electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=5.0)
            electron.move_to(get_spiral_point(t, 'right'))
            # Enable depth testing so glowdot is properly occluded by iron core
            electron.apply_depth_test()
            secondary_electrons.add(electron)
            secondary_electron_positions.append({'t': t})
            
            # Create trail for secondary electron (larger and longer)
            trail = TracingTail(
                electron,
                time_traced=1.5,  # How long the tail is (increased from 0.8)
                stroke_width=(0, 6),  # Width fades from 0 to 6 (increased from 3)
                stroke_opacity=(0, 1),  # Opacity fades from 0 to 0.8 (increased from 0.7)
                stroke_color=electron_color
            )
            # Enable depth testing for trail so it works in 3D
            trail.apply_depth_test()
            secondary_trails.add(trail)
        
        # Time tracker for AC oscillation
        transformer_time_tracker = ValueTracker(0)
        omega_transformer = 4.0  # Angular frequency for AC
        
        # Updater for primary coil electrons (AC oscillation along spiral)
        def update_primary_electrons(mob, dt):
            transformer_time_tracker.increment_value(dt)
            t = transformer_time_tracker.get_value()
            
            # AC current: oscillating phase
            current_phase = np.cos(omega_transformer * t)
            oscillation_amplitude = 0.02  # Fraction of spiral to oscillate
            
            for i, electron in enumerate(mob):
                pos_info = primary_electron_positions[i]
                t_base = pos_info['t']
                
                # Oscillate t along the spiral path
                t_offset = oscillation_amplitude * current_phase
                t_current = t_base + t_offset
                
                # Wrap t to [0, 1]
                t_current = t_current % 1.0
                if t_current < 0:
                    t_current += 1.0
                
                # Get new position along spiral
                new_pos = get_spiral_point(t_current, 'left')
                
                # Update electron position
                electron.move_to(new_pos)
        
        # Updater for secondary coil electrons (AC oscillation, phase shifted)
        def update_secondary_electrons(mob, dt):
            t = transformer_time_tracker.get_value()
            
            # AC current with phase shift (secondary coil)
            current_phase = np.cos(omega_transformer * t + PI)  # 180° phase shift
            oscillation_amplitude = 0.02
            
            for i, electron in enumerate(mob):
                pos_info = secondary_electron_positions[i]
                t_base = pos_info['t']
                
                t_offset = oscillation_amplitude * current_phase
                t_current = t_base + t_offset
                
                t_current = t_current % 1.0
                if t_current < 0:
                    t_current += 1.0
                
                new_pos = get_spiral_point(t_current, 'right')
                electron.move_to(new_pos)
        
        primary_electrons.add_updater(update_primary_electrons)
        secondary_electrons.add_updater(update_secondary_electrons)
        
        # Add trails to scene (they update automatically)
        self.add(primary_trails)
        self.add(secondary_trails)
        
        # Fade in transformer
        # Fade in each bar of the frame (Prism objects don't work with DrawMeshThenFill3D)
            # FadeIn(primary_wire_tubes),
            # FadeIn(secondary_wire_tubes),
        self.play(
            *[FadeIn(bar) for bar in iron_core],
            FadeIn(core_mesh),
            FadeIn(primary_coil_segments),
            FadeIn(secondary_coil_segments),
            FadeIn(primary_electrons),
            FadeIn(secondary_electrons),
            run_time=2.0
        )  # ⏱️ t = 1:16.10
        self.wait(8)  # ⏱️ t = 1:18.10
        
        # === MAGNETIC FIELD ANIMATION ===
        # Fade out mesh and make iron core semi-transparent
            # iron_core.animate.set_opacity(0.2),
        self.play(
            FadeOut(core_mesh),
            *[FadeOut(bar) for bar in iron_core],
            run_time=1.0
        )  # ⏱️ t = 1:26.10
        self.wait(0.5)  # ⏱️ t = 1:27.10
        
        # Create magnetic field glowdots along flux lines
        # These are concentric rounded square paths within the iron core
        num_concentric_paths = 7  # 4 original + 3 more outside
        field_color = PURPLE_A  # Light purple color
        corner_radius_base = 0.2  # Base radius for rounded corners
        
        # Calculate the inner boundary (where the frame is)
        inner_left = transformer_center[0] - frame_size/2 + frame_thickness/2
        inner_right = transformer_center[0] + frame_size/2 - frame_thickness/2
        inner_bottom = transformer_center[1] - frame_size/2 + frame_thickness/2
        inner_top = transformer_center[1] + frame_size/2 - frame_thickness/2
        z = transformer_center[2]
        
        # Calculate spacing between concentric paths
        # All 7 paths should be evenly spaced from innermost to outermost
        max_inward_offset = min(
            (inner_right - inner_left) / 2,
            (inner_top - inner_bottom) / 2
        ) * 0.3  # Go 30% of the way to center
        max_outward_offset = min(
            (inner_right - inner_left) / 2,
            (inner_top - inner_bottom) / 2
        ) * 0.3  # Match inward offset for even spacing
        
        # Calculate even spacing: use the same spacing value for all gaps
        # We have 7 paths total, with path 0 at the frame (offset = 0)
        # To have even spacing between all adjacent paths, we need:
        # - Path 0 at frame (offset = 0)
        # - Paths 1, 2, 3 going inward with spacing 's'
        # - Paths 4, 5, 6 going outward with spacing 's'
        # - Gap between path 3 and path 4 should also be 's'
        # So: path 3 at offset = 3*s, path 4 at offset = 3*s - s = 2*s? No, that doesn't work.
        # Actually, if path 4 is outward, it should be negative. So path 4 at offset = -s
        # Gap from path 3 (3*s) to path 4 (-s) is 4*s, which is too large.
        # To fix: make path 4 closer to path 3. If gap should be 's', then path 4 = 3*s - s = 2*s
        # But that's still positive (inside), not outside.
        # 
        # Better approach: treat all 7 paths as a continuous sequence with even spacing
        # Total range from innermost to outermost, divide into 6 equal gaps
        total_range = max_inward_offset + max_outward_offset
        path_spacing = total_range / 6  # Even spacing between all 7 paths (6 gaps)
        
        # Helper function to get point on rounded square path
        def get_flux_point(t_path, path_index):
            """Get point on flux line path (t_path from 0 to 1, path_index is which concentric path)"""
            # Calculate offset from inner boundary
            # All paths evenly spaced from innermost (path_index 0) to outermost (path_index 6)
            # Path 0: innermost at offset = max_inward_offset
            # Path 3: at frame, offset = max_inward_offset - 3*path_spacing = 0 (solving: max_inward_offset = 3*path_spacing)
            # Path 6: outermost at offset = max_inward_offset - 6*path_spacing = -max_outward_offset
            # This ensures even spacing between all adjacent paths
            offset = max_inward_offset - path_index * path_spacing
            
            # Define the square path parameters for this concentric path
            left_x = inner_left + offset
            right_x = inner_right - offset
            bottom_y = inner_bottom + offset
            top_y = inner_top - offset
            
            # Scale corner radius proportionally
            # Normalize path_index to 0-1 range for radius scaling
            # path_index 0 (frame) to 6 (outermost): t_radius goes from 0 to 1
            t_radius = path_index / 6 if 6 > 0 else 0
            # Radius increases as we go outward (higher path_index)
            corner_radius = corner_radius_base * (1.0 + t_radius * 0.2)
            
            # Calculate side lengths (accounting for corner radius)
            side_length = (right_x - left_x) - 2 * corner_radius
            
            # Calculate total perimeter
            total_perimeter = 4 * side_length + 2 * PI * corner_radius  # 4 sides + 4 quarter circles = 1 full circle
            
            # Calculate distance along path
            distance = t_path * total_perimeter
            
            # Determine which segment we're in
            side_dist = side_length
            corner_dist = PI * corner_radius / 2  # Quarter circle
            
            if distance < side_dist:  # Left side (bottom to top)
                local_dist = distance
                x = left_x
                y = bottom_y + corner_radius + local_dist
            elif distance < side_dist + corner_dist:  # Top-left corner
                local_angle = (distance - side_dist) / corner_radius
                x = left_x + corner_radius * (1 - np.cos(local_angle))
                y = top_y - corner_radius * (1 - np.sin(local_angle))
            elif distance < 2 * side_dist + corner_dist:  # Top side (left to right)
                local_dist = distance - side_dist - corner_dist
                x = left_x + corner_radius + local_dist
                y = top_y
            elif distance < 2 * side_dist + 2 * corner_dist:  # Top-right corner
                local_angle = (distance - 2 * side_dist - corner_dist) / corner_radius
                # Top-right corner: arc from top side to right side (clockwise)
                # Center of arc is at (right_x - corner_radius, top_y - corner_radius)
                # Arc goes from angle π/2 to 0 (clockwise)
                x = (right_x - corner_radius) + corner_radius * np.sin(local_angle)
                y = (top_y - corner_radius) + corner_radius * np.cos(local_angle)
            elif distance < 3 * side_dist + 2 * corner_dist:  # Right side (top to bottom)
                local_dist = distance - 2 * side_dist - 2 * corner_dist
                x = right_x
                y = top_y - corner_radius - local_dist
            elif distance < 3 * side_dist + 3 * corner_dist:  # Bottom-right corner
                local_angle = (distance - 3 * side_dist - 2 * corner_dist) / corner_radius
                x = right_x - corner_radius * (1 - np.cos(local_angle))
                y = bottom_y + corner_radius * (1 - np.sin(local_angle))
            elif distance < 4 * side_dist + 3 * corner_dist:  # Bottom side (right to left)
                local_dist = distance - 3 * side_dist - 3 * corner_dist
                x = right_x - corner_radius - local_dist
                y = bottom_y
            else:  # Bottom-left corner (back to start)
                local_angle = (distance - 4 * side_dist - 3 * corner_dist) / corner_radius
                # Bottom-left corner: arc from bottom side to left side (clockwise)
                # Center of arc is at (left_x + corner_radius, bottom_y + corner_radius)
                # Arc goes from angle -π/2 to 0 (clockwise, or equivalently 3π/2 to 2π)
                x = (left_x + corner_radius) - corner_radius * np.sin(local_angle)
                y = (bottom_y + corner_radius) - corner_radius * np.cos(local_angle)
            
            return np.array([x, y, z])
        
        # Create glowdots along each flux line path
        field_glowdots = Group()
        field_trails = Group()
        num_glowdots_per_path = 20  # Number of glowdots per concentric path
        
        # Store glowdot info for updaters
        glowdot_info = []  # List of dicts: {'glowdot': mob, 'trail': mob, 'path_index': int, 'base_t': float}
        
        for path_idx in range(num_concentric_paths):
            for dot_idx in range(num_glowdots_per_path):
                # Base position along path (0 to 1)
                base_t = dot_idx / num_glowdots_per_path
                
                # Create glowdot
                glowdot = GlowDot(radius=0.12, color=field_color, glow_factor=2.0)
                glowdot.move_to(get_flux_point(base_t, path_idx))
                glowdot.apply_depth_test()
                field_glowdots.add(glowdot)
                
                # Create trail for glowdot (fade out much faster)
                trail = TracingTail(
                    glowdot,
                    time_traced=0.4,  # Much faster fade out (reduced from 1.5)
                    stroke_width=(0, 6),
                    stroke_opacity=(0, 1),
                    stroke_color=field_color
                )
                trail.apply_depth_test()
                field_trails.add(trail)
                
                # Store info for updater (including trail reference)
                glowdot_info.append({
                    'glowdot': glowdot,
                    'trail': trail,
                    'path_index': path_idx,
                    'base_t': base_t
                })
        
        # Updater for glowdots (oscillate along path and update opacity)
        def update_field_glowdots(mob, dt):
            t = transformer_time_tracker.get_value()
            # Faraday's law: The magnetic field B is proportional to the current I
            # For AC: I = I_max * sin(ωt), so B = B_max * sin(ωt)
            # The rate of change of flux (dΦ/dt) is proportional to dI/dt = I_max * ω * cos(ωt)
            # So the field motion should follow sin(ωt), and opacity should follow |cos(ωt)|
            
            # AC current phase: I = I_max * sin(ωt)
            current_phase = np.sin(omega_transformer * t)
            
            # Rate of change: dI/dt = I_max * ω * cos(ωt)
            # Magnitude of rate of change: |dI/dt| = I_max * ω * |cos(ωt)|
            # When current is at maximum (static): sin(ωt) = ±1, cos(ωt) = 0, dI/dt = 0
            # When current is at zero (changing fastest): sin(ωt) = 0, cos(ωt) = ±1, dI/dt is maximum
            # 
            # Opacity should be proportional to |dI/dt| = |cos(ωt)|
            # But if timing appears reversed, we invert using sin instead:
            # opacity = 1 - abs(sin(ωt)) gives:
            # - When sin(ωt) = 0 (current at zero, changing fastest): opacity = 1 (visible) ✓
            # - When sin(ωt) = ±1 (current at max, static): opacity = 0 (invisible) ✓
            current_magnitude = abs(np.sin(omega_transformer * t))
            opacity = 1.0 - current_magnitude  # Invert: visible when current is small (changing), invisible when current is large (static)
            
            # Field motion: The magnetic field oscillates with the current
            # Use sin(ωt) for field motion (in phase with current)
            # Oscillation amplitude (much lower to avoid overlapping)
            oscillation_amplitude = 0.03  # Much lower amplitude - oscillate about a point
            
            for info in glowdot_info:
                glowdot = info['glowdot']
                trail = info['trail']
                path_index = info['path_index']
                base_t = info['base_t']
                
                # Oscillate t along the path (small oscillation about base position)
                # Use sin(ωt) so field motion is in phase with current
                t_offset = oscillation_amplitude * current_phase
                t_current = base_t + t_offset
                
                # Clamp t to [0, 1] instead of wrapping to prevent glitching at corners
                t_current = np.clip(t_current, 0.0, 1.0)
                
                # Get new position along path
                new_pos = get_flux_point(t_current, path_index)
                glowdot.move_to(new_pos)
                
                # Update opacity (completely invisible when static)
                # When dI/dt = 0 (electrons static), opacity = 0 (invisible)
                # When dI/dt is maximum (electrons changing fastest), opacity = 1 (fully visible)
                glowdot.set_opacity(opacity)
                trail.set_opacity(opacity)  # Also update trail opacity
        
        # Add updater to glowdots
        field_glowdots.add_updater(update_field_glowdots)
        
        # Fade in magnetic field
        self.add(field_trails)  # Add trails first so they update
        self.play(
            FadeIn(field_glowdots),
            run_time=2.0
        )  # ⏱️ t = 1:27.60
        self.wait(5)  # ⏱️ t = 1:29.60


        


class ACContext1OLD(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        
        # Color definitions
        vibrant_red = "#E63946"
        orange_color = "#FF8C42"
        
        # === PART 1: TITLE AND MAP ===
        # Title "Manhattan, 1882" at top-left
        title = TexText("Manhattan, 1882", font_size=42, color=WHITE)
        title.fix_in_frame()
        title.move_to(np.array([-3.25, 3.5, 0]))
        self.play(FadeIn(title))  # ⏱️ t = 0:00.00
        self.wait(0.5)  # ⏱️ t = 0:01.00
        
        # Fade in map image
        map_image = ImageMobject("New_york_map_zoomed.png")
        # map_image.fix_in_frame()
        map_image.set_height(7.0)  # Adjust size as needed
        map_image.move_to(np.array([-3.25, -0.25, 0]))  # Position below title, slightly left of center
        map_image.set_z_index(1)  # Lowest layer - map at the bottom
        
        # === WIRE ANIMATION IN BOTTOM RIGHT (MOVED TO START) ===
        # Position wire in bottom right quarter of screen
        wire_center_x = 3.75
        wire_center_y = -1.5
        wire_center_z = 0
        
        # Wire parameters (doubled size)
        wire_length = 5.0  # Doubled from 2.5
        wire_radius = 0.4  # Doubled from 0.2
        wire_color = GREY_D  # Darker grey
        
        # Create 3D wire cylinder
        ac_wire = Cylinder(
            radius=wire_radius,
            height=wire_length,
            axis=RIGHT,
            color=wire_color,
            resolution=(50, 20)
        )
        ac_wire.move_to(np.array([wire_center_x, wire_center_y, wire_center_z]))
        ac_wire.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
        ac_wire.set_color(wire_color)
        
        # Add mesh grid to wire surface
        wire_mesh = add_surface_grid(
            ac_wire,
            grid_resolution=(12, 8),
            grid_color=GREY_A,
            grid_opacity=0.8,
            grid_stroke_width=0.5,
            normal_nudge=1e-2
        )
        
        # Current mode tracker: 0 = DC, 1 = AC
        wire_current_mode = ValueTracker(0)  # Start with DC
        
        # AC current parameters
        omega_ac = 2.0  # Angular frequency
        I_ac_max = 1.0
        mu_0 = 1.0
        
        # Create many electron glowdots filling the wire volume
        # Distribute in 3D: circular cross-sections (planes) along wire length
        num_layers_x = 18  # Along wire length (includes ends)
        spacing_x = wire_length / (num_layers_x - 1)  # Even spacing including ends
        
        # Circular distribution parameters for each cross-section
        num_radial_layers = 4  # Number of concentric circles
        num_angular_points = 12  # Points around each circle
        
        electrons = Group()
        electron_radius = 0.08  # Increased from 0.04 to make glowdots larger
        electron_color = BLUE_C
        
        # Time tracker for electron movement
        wire_time_tracker = ValueTracker(0)
        
        # Initialize electrons distributed throughout wire volume in circular planes
        electron_base_positions = []  # Store base positions for each electron
        
        for i in range(num_layers_x):
            # X position along wire (including ends)
            x_pos = wire_center_x - wire_length/2 + i * spacing_x
            
            # Create circular distribution at this x position
            for r_layer in range(num_radial_layers):
                # Radial distance from center (0 to wire_radius)
                if num_radial_layers > 1:
                    radial_fraction = (r_layer + 1) / num_radial_layers
                else:
                    radial_fraction = 0.5
                r = wire_radius * 0.85 * radial_fraction  # Keep within wire, leave small margin
                
                # Skip center point for outer layers
                if r_layer == 0:
                    # Center point
                    y_pos = wire_center_y
                    z_pos = wire_center_z
                    
                    electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=2.0)
                    electron.move_to(np.array([x_pos, y_pos, z_pos]))
                    electrons.add(electron)
                    electron_base_positions.append({
                        'base_x': x_pos,
                        'base_y': y_pos,
                        'base_z': z_pos,
                        'y_offset': 0,
                        'z_offset': 0
                    })
                else:
                    # Points on circle
                    for angle_idx in range(num_angular_points):
                        angle = 2 * PI * angle_idx / num_angular_points
                        y_offset = r * np.cos(angle)
                        z_offset = r * np.sin(angle)
                        
                        y_pos = wire_center_y + y_offset
                        z_pos = wire_center_z + z_offset
                        
                        electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=2.0)
                        electron.move_to(np.array([x_pos, y_pos, z_pos]))
                        electrons.add(electron)
                        electron_base_positions.append({
                            'base_x': x_pos,
                            'base_y': y_pos,
                            'base_z': z_pos,
                            'y_offset': y_offset,
                            'z_offset': z_offset
                        })
        
        # Electron updater with DC/AC mode switching
        def update_wire_electrons(mob, dt):
            wire_time_tracker.increment_value(dt)
            t = wire_time_tracker.get_value()
            mode = wire_current_mode.get_value()
            
            for i, electron in enumerate(mob):
                base_info = electron_base_positions[i]
                base_x = base_info['base_x']
                base_y = base_info['base_y']
                base_z = base_info['base_z']
                
                wire_left = wire_center_x - wire_length/2
                wire_right = wire_center_x + wire_length/2
                
                if mode < 0.5:  # DC mode - steady flow left to right
                    dc_speed = 0.3  # Speed of electron flow
                    # Each electron starts at a different phase based on its base position
                    phase = (base_x - wire_left) / wire_length
                    x_pos = wire_left + ((t * dc_speed + phase) % 1.0) * wire_length
                else:  # AC mode - oscillating
                    # AC current: I = I_max * sin(ωt)
                    current_phase = np.cos(omega_ac * t)  # Integral of sin
                    oscillation_amplitude = 0.5
                    x_offset = oscillation_amplitude * current_phase
                    x_pos = base_x + x_offset
                    
                    # Wrap around for AC
                    if x_pos < wire_left or x_pos > wire_right:
                        relative_pos = x_pos - wire_left
                        wrapped_pos = relative_pos % wire_length
                        if wrapped_pos < 0:
                            wrapped_pos += wire_length
                        x_pos = wire_left + wrapped_pos
                
                electron.move_to(np.array([x_pos, base_y, base_z]))
        
        electrons.add_updater(update_wire_electrons)
        
        # Create empty group for field_vectors to avoid errors
        field_vectors = Group()
        
        # Add dotted lines and labels
        # Left side: Generator
        wire_left_end = np.array([wire_center_x - wire_length/2, wire_center_y, wire_center_z])
        left_line_start = wire_left_end + LEFT * 0.4
        left_line_horizontal = DashedLine(
            start=wire_left_end,
            end=left_line_start,
            dash_length=0.1,
            positive_space_ratio=0.5,
            color=WHITE,
            stroke_width=2
        )
        left_line_vertical = DashedLine(
            start=left_line_start,
            end=left_line_start + DOWN * 0.8,
            dash_length=0.1,
            positive_space_ratio=0.5,
            color=WHITE,
            stroke_width=2
        )
        generator_label = TexText("Generator", font_size=24, color=WHITE)
        generator_label.fix_in_frame()
        generator_label.next_to(left_line_start + DOWN * 0.8, DOWN, buff=0.05)
        
        # Right side: Lights
        wire_right_end = np.array([wire_center_x + wire_length/2, wire_center_y, wire_center_z])
        right_line_start = wire_right_end + RIGHT * 0.4
        right_line_horizontal = DashedLine(
            start=wire_right_end,
            end=right_line_start,
            dash_length=0.1,
            positive_space_ratio=0.5,
            color=WHITE,
            stroke_width=2
        )
        right_line_vertical = DashedLine(
            start=right_line_start,
            end=right_line_start + DOWN * 0.8,
            dash_length=0.1,
            positive_space_ratio=0.5,
            color=WHITE,
            stroke_width=2
        )
        lights_label = TexText("Lights", font_size=24, color=WHITE)
        lights_label.fix_in_frame()
        lights_label.next_to(right_line_start + DOWN * 0.8, DOWN, buff=0.05)
        
        # Group dotted lines and labels
        wire_labels_group = Group(
            left_line_horizontal, left_line_vertical, generator_label,
            right_line_horizontal, right_line_vertical, lights_label
        )
        
        # Wire will be faded in later (after measureline)
        
        # === CREATE GRIDS EARLY (will be faded in later) ===
        # Get actual map bounds from the image corners
        ul_corner = map_image.get_corner(UL)
        dr_corner = map_image.get_corner(DR)
        map_left = min(ul_corner[0], dr_corner[0])
        map_right = max(ul_corner[0], dr_corner[0])
        map_bottom = min(ul_corner[1], dr_corner[1])
        map_top = max(ul_corner[1], dr_corner[1])
        
        # Dense grid spacing for glowdots (increased density)
        glowdot_grid_spacing = 0.055  # Very dense grid of glowdots (was 0.1)
        
        # Helper function to check if a position is on land (light pixel) or water (dark pixel)
        # Use PIL image directly for more reliable coordinate mapping
        def is_land_position(pos):
            """Check if a position in manim coordinates is on land (light) or water (dark)"""
            try:
                # Get image bounds from the ImageMobject
                # Get corners in world coordinates
                ul_corner = map_image.get_corner(UL)
                dr_corner = map_image.get_corner(DR)
                
                # Map world coordinates to image coordinates (0-1 range)
                x0, y0 = ul_corner[0], ul_corner[1]
                x1, y1 = dr_corner[0], dr_corner[1]
                
                # Check if position is within image bounds
                if not (x0 <= pos[0] <= x1) or not (y1 <= pos[1] <= y0):  # Note: y is inverted
                    return False
                
                # Convert to image coordinate space (0-1)
                x_alpha = (pos[0] - x0) / (x1 - x0) if (x1 - x0) != 0 else 0
                y_alpha = (pos[1] - y1) / (y0 - y1) if (y0 - y1) != 0 else 0  # Inverted y
                
                # Clamp to [0, 1]
                x_alpha = np.clip(x_alpha, 0, 1)
                y_alpha = np.clip(y_alpha, 0, 1)
                
                # Get pixel coordinates
                pw, ph = map_image.image.size
                pixel_x = int((pw - 1) * x_alpha)
                pixel_y = int((ph - 1) * (1 - y_alpha))  # PIL has origin at top-left
                
                # Get pixel color
                pixel = map_image.image.getpixel((pixel_x, pixel_y))
                
                # Handle different image modes: grayscale (int), RGB (tuple), RGBA (tuple)
                if isinstance(pixel, int):
                    # Grayscale image - pixel is a single integer
                    rgb = np.array([pixel, pixel, pixel]) / 255.0
                elif isinstance(pixel, tuple):
                    # RGB or RGBA image - pixel is a tuple
                    if len(pixel) >= 3:
                        rgb = np.array(pixel[:3]) / 255.0
                    else:
                        rgb = np.array([pixel[0], pixel[0], pixel[0]]) / 255.0
                else:
                    # Fallback
                    rgb = np.array([0, 0, 0]) / 255.0
                
                # For grayscale, check average brightness
                # Water is dark (low values), land is light (high values)
                brightness = np.mean(rgb)
                # Threshold: values above 0.3 are considered land (white/grey)
                # Values below 0.3 are water (dark black)
                return brightness > 0.3
            except Exception as e:
                # If position is outside image bounds or any error, assume it's not land
                return False
        
        # Pearl Street position (needed for grid alignment and radius calculation)
        pearl_street_pos = np.array([-5.15, -1.25, 0])  # Just left of center
        
        # Create full grid of glowdots covering all land areas
        all_glowdots = Group()
        glowdots_near_power_station = Group()  # Within radius of first power station
        glowdots_far_from_power_station = Group()  # Rest of the glowdots
        
        # Radius around power station for initial fade-in
        power_station_radius = 1.2  # Adjust as needed
        
        # Create dense grid of glowdots
        x_positions = np.arange(map_left, map_right, glowdot_grid_spacing)
        y_positions = np.arange(map_bottom, map_top, glowdot_grid_spacing)
        
        for x in x_positions:
            for y in y_positions:
                position = np.array([x, y, 0])
                
                # Only create glowdot if position is on land (not water)
                if not is_land_position(position):
                    continue
                
                # Create glowdot
                glowdot = GlowDot(radius=0.125, color=YELLOW, glow_factor=2.5)
                glowdot.fix_in_frame()
                glowdot.move_to(position)
                glowdot.set_z_index(5)  # Middle layer - glowdots between map and squares
                all_glowdots.add(glowdot)
                
                # Check distance from power station
                distance = np.linalg.norm(position[:2] - pearl_street_pos[:2])
                if distance <= power_station_radius:
                    glowdots_near_power_station.add(glowdot)
                else:
                    glowdots_far_from_power_station.add(glowdot)
        
        # Add all glowdots to the scene (they start invisible with opacity=0)
        all_glowdots.set_z_index(10)
        # self.add(all_glowdots)
        # self.play(FadeIn(all_glowdots))
        
        # Create grid of power stations
        measureline_length = 0.5  # Will be defined later, but needed here
        grid_spacing = measureline_length
        
        # Calculate grid positions aligned with pearl_street_pos
        grid_offset_x = (pearl_street_pos[0] - map_left) % grid_spacing
        grid_offset_y = (pearl_street_pos[1] - map_bottom) % grid_spacing
        
        power_stations_grid = Group()
        
        x_station_positions = np.arange(map_left + grid_offset_x, map_right, grid_spacing)
        y_station_positions = np.arange(map_bottom + grid_offset_y, map_top, grid_spacing)
        
        for x in x_station_positions:
            for y in y_station_positions:
                position = np.array([x, y, 0])
                
                # Only create power station if position is on land (not water)
                if not is_land_position(position):
                    continue
                
                # Create tiny white square
                station = Square(side_length=0.15, fill_color=WHITE, fill_opacity=1.0, stroke_width=0.4,stroke_color=BLACK)
                station.fix_in_frame()
                station.move_to(position)
                station.set_z_index(12)  # Highest layer - squares on top
                power_stations_grid.add(station)
        
        # Add power stations grid to the scene
        power_stations_grid.set_z_index(12)  # Match individual station z-index
        # self.add(power_stations_grid)
        # self.play(FadeIn(power_stations_grid))
        
        # === PART 2: PEARL STREET POWER STATION ===
        # Note: pearl_street_pos was already defined above in grid creation
        power_station_square = Square(side_length=0.15, fill_color=WHITE, fill_opacity=1.0, stroke_width=0.4,stroke_color=BLACK)
        # power_station_square.fix_in_frame()
        power_station_square.move_to(pearl_street_pos)
        power_station_square.set_z_index(10)  # Highest layer - squares on top

        
        # Cluster of glowdots from all_glowdots within radius 0.7 of power station
        initial_radius = 0.7
        glowdots_cluster = Group()
        for glowdot in all_glowdots:
            glowdot_pos = glowdot.get_center()
            distance = np.linalg.norm(glowdot_pos[:2] - pearl_street_pos[:2])
            if distance <= initial_radius:
                glowdots_cluster.add(glowdot)
        
        # Make sure these glowdots are visible (they might have opacity 0 from earlier)
        # for glowdot in glowdots_cluster:
        #     glowdot.set_opacity(0)  # Start invisible for fade-in
        
        glowdots_cluster.set_z_index(12)
        
        
        # === PART 3: THOMAS EDISON ===
        # Edison image on right side
        edison_image = ImageMobject("Thomas_Edison.jpg")
        edison_image.fix_in_frame()
        edison_image.set_height(3)
        edison_image.move_to(np.array([2.5, 1.75, 0]))
        
        # Edison caption
        edison_caption = TexText("Thomas Edison", font_size=32, color=WHITE)
        edison_caption.fix_in_frame()
        edison_caption.next_to(edison_image, UP, buff=0.2)
        self.play(FadeIn(map_image))  # ⏱️ t = 0:01.50
        self.wait(0.5)  # ⏱️ t = 0:02.50
        self.play(FadeIn(edison_image), FadeIn(edison_caption))  # ⏱️ t = 0:03.00
        self.wait(1.0)  # ⏱️ t = 0:04.00
        self.play(FadeIn(power_station_square))  # ⏱️ t = 0:05.00
        self.wait(0.3)  # ⏱️ t = 0:06.00
        self.play(FadeIn(glowdots_cluster))  # ⏱️ t = 0:06.30
        self.wait(2)  # ⏱️ t = 0:07.30
        # self.play(FadeOut(glowdots_cluster),FadeOut(power_station_square))
        
        # === PART 4: ONE-MILE MEASURELINE ===
        # Measureline from white square, going upwards and slightly right, length ~1 in manim units
        measureline_length = 0.7
        measureline_angle = 0.7  # Slightly right of straight up
        measureline_end = pearl_street_pos + np.array([
            measureline_length * np.sin(measureline_angle),
            measureline_length * np.cos(measureline_angle),
            0
        ])
        measureline = MeasureLine(
            start=pearl_street_pos,
            end=measureline_end,
            tick_height=0.15,
            color=WHITE
        )

        measureline.set_z_index(15)  # Above glowdots, below squares
        measureline_text = TexText(r"$\sim$1 mile$^2$",font_size=36).next_to(measureline,RIGHT,buff=0.2).set_z_index(15)
        self.play(DrawBorderThenFill(measureline),FadeIn(measureline_text))  # ⏱️ t = 0:09.30
        self.wait(0.5)  # ⏱️ t = 0:10.30
        self.play(FadeOut(measureline),FadeOut(measureline_text))  # ⏱️ t = 0:10.80
        
        # Fade in wire and labels now (after measureline)
        self.play(
            DrawMeshThenFill3D(ac_wire),
            FadeIn(wire_mesh),
            FadeIn(electrons),
            FadeIn(wire_labels_group),
            run_time=1
        )  # ⏱️ t = 0:11.80
        self.wait(0.3)  # ⏱️ t = 0:12.80
        
        # === PART 5: ORANGE/RED CIRCULAR HAZE ===
        # Create circular gradient haze: transparent within measureline radius, visible outside (torus-like ring)
        # Haze extends beyond measureline length
        haze_outer_radius = measureline_length * 2  # Extend beyond measureline
        inner_radius = measureline_length  # Start from measureline radius (transparent inside)
        num_haze_layers = 40
        haze_layers = VGroup()
        
        for i in range(num_haze_layers):
            t = i / (num_haze_layers - 1)  # 0 to 1
            # Outer radius increases from measureline_length to haze_outer_radius
            outer_radius = inner_radius + t * (haze_outer_radius - inner_radius)
            
            # Opacity: increases from edge outward
            opacity = 0.1 * (t ** 2)  # Starts at 0 at inner edge, increases outward
            
            # Color interpolation: orange near inner edge, vibrant_red at outer edge
            if t < 0.5:
                # Inner half: orange
                color = interpolate_color(orange_color, orange_color, t * 2)
            else:
                # Outer half: orange to red
                color = interpolate_color(orange_color, vibrant_red, (t - 0.5) * 2)
            
            # Create annulus (ring) - torus-like shape in 2D
            haze_layer = Annulus(
                inner_radius=inner_radius,
                outer_radius=outer_radius,
                fill_color=color,
                fill_opacity=opacity,
                stroke_width=0
            )
            haze_layer.move_to(pearl_street_pos)
            haze_layer.set_z_index(10)  # Between map and glowdots
            haze_layers.add(haze_layer)

        haze_layers.set_z_index(10)
        
        # Animate wire color to orange/red simultaneously with haze fade-in
        # Use a mix of orange and red (weighted toward orange)
        wire_heat_color = interpolate_color(orange_color, vibrant_red, 0.4)  # 60% orange, 40% red
        
        self.play(
            FadeIn(haze_layers),
            ac_wire.animate.set_color(wire_heat_color),
            run_time=1.0
        )  # ⏱️ t = 0:13.10
        self.wait(0.5)  # ⏱️ t = 0:14.10
        
        # === PART 6: EDISON'S QUOTE ===
        edison_quote = TexText(r" ``Build a power station \\ every mile'' ", font_size=28, color=WHITE)
        edison_quote.fix_in_frame()
        edison_quote.next_to(edison_image, DOWN, buff=0.3)
        # self.play(FadeInByLetter(edison_quote))
        self.wait(1.0)  # ⏱️ t = 0:14.60
        # Fade out haze and simultaneously return wire color to original
            # FadeOut(measureline),
        self.play(
            FadeOut(haze_layers),
            ac_wire.animate.set_color(wire_color),
            FadeOut(power_station_square),
            FadeOut(glowdots_cluster),
            run_time=1.0
        )  # ⏱️ t = 0:15.60
        self.wait(1)  # ⏱️ t = 0:16.60
        # === PART 7: FADE IN GRIDS (created earlier) ===
        # Phase 1: Fade in power stations grid (entire grid)
        # power_stations_grid.set_z_index(15)
        # if len(power_stations_grid) > 0:
        #     self.play(
        #         LaggedStartMap(
        #             lambda mob: FadeIn(mob, run_time=0.1),
        #             power_stations_grid,
        #             lag_ratio=0.05
        #         ),
        #         run_time=3.0
        #     )
        self.play(FadeIn(power_stations_grid))  # ⏱️ t = 0:17.60
        self.wait(0.5)  # ⏱️ t = 0:18.60
        
        # Phase 2: Fade in entire glowdots grid (all glowdots at once)
        # all_glowdots.set_z_index(11)
        # if len(all_glowdots) > 0:
        #     self.play(
        #         LaggedStartMap(
        #             lambda dot: FadeIn(dot, run_time=0.05),
        #             all_glowdots,
        #             lag_ratio=0.01
        #         ),
        #         run_time=3.0
        #     )
        self.play(FadeIn(all_glowdots))  # ⏱️ t = 0:19.10
        self.wait(0.5)  # ⏱️ t = 0:20.10
        
        # === PART 8: USA POWER PLANTS TEXT ===
        usa_text = TexText(r"Entire USA $\Rightarrow$ ~millions \\ of power plants", font_size=28, color=WHITE)
        usa_text.fix_in_frame()
        usa_text.move_to(np.array([2, -3, 0]))  # Below map
        # self.play(FadeInByLetter(usa_text))
        self.wait(2.0)  # ⏱️ t = 0:20.60
        self.play(FadeOut(all_glowdots),FadeOut(power_stations_grid))  # ⏱️ t = 0:22.60
        
        # === PART 9: NIKOLA TESLA ===
        # Tesla image on lower right, below Edison's quote
        tesla_image = ImageMobject("NikolaTesla.jpeg")
        tesla_image.fix_in_frame()
        tesla_image.set_height(3)
        tesla_image.move_to(np.array([5.5, 1.75, 0]))  # Below Edison's quote
        
        # Tesla caption
        tesla_caption = TexText("Nikola Tesla", font_size=32, color=WHITE)
        tesla_caption.fix_in_frame()
        tesla_caption.next_to(tesla_image, UP, buff=0.2)
        self.play(FadeIn(tesla_image), FadeIn(tesla_caption))  # ⏱️ t = 0:23.60
        self.wait(0.3)  # ⏱️ t = 0:24.60
        
        # Create haze around Tesla image and caption
        tesla_group = Group(tesla_image, tesla_caption)
        tesla_haze1 = create_haze_around_mobject(
            tesla_image,
            haze_color=YELLOW,
            haze_radius=0.4,
            num_layers=15,
            max_opacity=0.25
        )
        tesla_haze2 = create_haze_around_mobject(
            tesla_caption,
            haze_color=YELLOW,
            haze_radius=0.4,
            num_layers=15,
            max_opacity=0.25
        )
        
        # Fade in haze
        # self.play(FadeIn(tesla_haze1),FadeIn(tesla_haze2), run_time=1.0)
        self.wait(1.0)  # ⏱️ t = 0:24.90
        
        # Fade out haze
        # self.play(FadeOut(tesla_haze), run_time=1.0)
        self.wait(0.3)  # ⏱️ t = 0:25.90
        self.play(HazeAround(tesla_image),HazeAround(tesla_caption),HazeAround(ac_wire))  # ⏱️ t = 0:26.20
        
        # Switch wire from DC to AC when Tesla appears
        self.play(wire_current_mode.animate.set_value(1.0), run_time=0.5)  # ⏱️ t = 0:27.20
        self.wait(0.5)  # ⏱️ t = 0:27.70
        
        # Tesla's quote
        tesla_quote = TexText(r"``Lets try reversing the \\ current direction hundreds \\ of times a second'' ", font_size=28, color=WHITE)
        tesla_quote.fix_in_frame()
        tesla_quote.next_to(tesla_image, DOWN, buff=0.3)
        # self.play(FadeInByLetter(tesla_quote))
        self.wait(0.5)  # ⏱️ t = 0:28.20
        
        # === PART 10: EDISON'S REACTION ===
        # Transform Edison's quote to "That's insane"
        edison_reaction = TexText(r"``That's insane''", font_size=28, color=WHITE)
        edison_reaction.fix_in_frame()
        edison_reaction.move_to(edison_quote.get_center())
        # self.play(ReplacementTransform(edison_quote, edison_reaction))
        self.wait(3.0)  # Long pause  # ⏱️ t = 0:28.70
        
        # === PART 11: FINAL TEXT SEQUENCE (REORDERED) ===
        # First, fade out Tesla and Edison images, quotes, and USA text
        # self.play(
        #     # FadeOut(tesla_image),
        #     # FadeOut(tesla_caption),
        #     FadeOut(tesla_quote),
        #     # FadeOut(edison_image),
        #     # FadeOut(edison_caption),
        #     FadeOut(edison_reaction),
        #     FadeOut(usa_text),
        #     run_time=1.0
        # )
        self.wait(0.5)  # ⏱️ t = 0:31.70
        
        # REORDERED: "How AC electricity came to be" fades in first at the bottom
        final_text_bottom = TexText("How AC electricity came to be", font_size=32, color=WHITE)
        final_text_bottom.fix_in_frame()
        final_text_bottom.move_to(np.array([4, -3.75, 0]))
        self.play(FadeInByLetter(final_text_bottom))  # ⏱️ t = 0:32.20
        self.play(FlashAround(final_text_bottom),run_time=1)  # ⏱️ t = 0:33.20
        self.wait(0.5)  # ⏱️ t = 0:34.20
        
        # Then "How to electrically power the human race" fades in
        final_text_top = TexText("How to power the human race", font_size=32, color=WHITE)
        final_text_top.fix_in_frame()
        final_text_top.move_to(np.array([4, -0.75, 0]))

        
        # Then "Fundamentals of AC Electricity \\ Lecture 1:" above that
        lecture_title = TexText(r"\underline{Fundamentals of AC Electricity Lecture 1:}", font_size=28, color=WHITE)
        lecture_title.fix_in_frame()
        lecture_title.next_to(final_text_top, UP, buff=0.3)
        self.play(FadeInByLetter(lecture_title))  # ⏱️ t = 0:34.70
        self.wait(0.5)  # ⏱️ t = 0:35.70
        self.play(FadeInByLetter(final_text_top))  # ⏱️ t = 0:36.20
        self.wait(0.5)  # ⏱️ t = 0:37.20
        
        # Arrow pointing down from "How to electrically power..."
        arrow1_start = final_text_top.get_bottom()
        arrow1_end = arrow1_start + DOWN * 0.8
        arrow1 = Arrow(start=arrow1_start, end=arrow1_end, stroke_width=4, color=WHITE)
        arrow1.fix_in_frame()
        self.play(GrowArrow(arrow1))  # ⏱️ t = 0:37.70
        self.wait(0.3)  # ⏱️ t = 0:38.70
        
        # "The war of the currents" below first arrow
        war_text = TexText("The war of the currents", font_size=32, color=WHITE)
        war_text.fix_in_frame()
        war_text.next_to(arrow1, DOWN, buff=0.2)
        self.play(FadeInByLetter(war_text))  # ⏱️ t = 0:39.00
        self.wait(0.5)  # ⏱️ t = 0:40.00
        
        # Second arrow pointing down
        arrow2_start = war_text.get_bottom()
        arrow2_end = arrow2_start + DOWN * 0.8
        arrow2 = Arrow(start=arrow2_start, end=arrow2_end, stroke_width=4, color=WHITE)
        arrow2.fix_in_frame()
        self.play(GrowArrow(arrow2))  # ⏱️ t = 0:40.50
        self.wait(0.3)  # ⏱️ t = 0:41.50
        
        # "Solved by fundamental physics" below second arrow
        solved_text = TexText("Decided by fundamental physics", font_size=32, color=WHITE)
        solved_text.fix_in_frame()
        solved_text.next_to(arrow2, DOWN, buff=0.2)
        self.play(FadeInByLetter(solved_text))  # ⏱️ t = 0:41.80
        self.wait(0.5)  # ⏱️ t = 0:42.80
        
        # Third arrow pointing down
        arrow3_start = solved_text.get_bottom()
        arrow3_end = arrow3_start + DOWN * 0.8
        arrow3 = Arrow(start=arrow3_start, end=arrow3_end, stroke_width=4, color=WHITE)
        arrow3.fix_in_frame()
        self.play(GrowArrow(arrow3))  # ⏱️ t = 0:43.30
        self.wait(0.3)  # ⏱️ t = 0:44.30
        
        # "How AC electricity came to be" should already be at the bottom (faded in first)
        # Just make sure it's positioned correctly below arrow3
        # final_text_bottom.next_to(arrow3, DOWN, buff=0.2)
        self.wait(2.0)  # ⏱️ t = 0:44.60
        
        # === PART 12: FINAL FADE OUT ===
        # Fade out everything except the Manhattan map diagram
        # Keep: map_image, title (or remove title too? Let's keep just the map as requested)
            # FadeOut(title),
            # FadeOut(measureline),
            # FadeOut(haze_layers),
        self.play(
            FadeOut(power_station_square),
            FadeOut(glowdots_cluster),
            FadeOut(power_stations_grid),
            FadeOut(all_glowdots),
            FadeOut(lecture_title),
            FadeOut(final_text_top),
            FadeOut(arrow1),
            FadeOut(war_text),
            FadeOut(arrow2),
            FadeOut(solved_text),
            FadeOut(arrow3),
            FadeOut(final_text_bottom),
            run_time=2.0
        )  # ⏱️ t = 0:46.60
        self.wait(1.0)  # ⏱️ t = 0:48.60
        



class ACContext2(InteractiveScene):
    def construct(self):
        # Set up camera and lighting (same as ACContext1)
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)


        title = TexText("Manhattan, 1882", font_size=42, color=WHITE)
        title.fix_in_frame()
        title.move_to(np.array([-3.25, 3.5, 0]))
        self.add(title)
        # Color definitions
        vibrant_red = "#E63946"
        orange_color = "#FF8C42"
        
        # === START FROM END OF ACContext1 ===
        # Add the same elements left on screen from ACContext1
        # Map image
        map_image = ImageMobject("New_york_map_zoomed.png")
        map_image.set_height(7.0)
        map_image.move_to(np.array([-3.25, -0.25, 0]))
        map_image.set_z_index(1)
        self.add(map_image)
        
        # Tesla image and caption (from end of ACContext1)
        tesla_image = ImageMobject("NikolaTesla.jpeg")
        tesla_image.fix_in_frame()
        tesla_image.set_height(3)
        tesla_image.move_to(np.array([5.5, 1.75, 0]))
        tesla_caption = TexText("Nikola Tesla", font_size=32, color=WHITE)
        tesla_caption.fix_in_frame()
        tesla_caption.next_to(tesla_image, UP, buff=0.2)
        self.add(tesla_image, tesla_caption)
        
        # Edison image and caption (from end of ACContext1)
        edison_image = ImageMobject("Thomas_Edison.jpg")
        edison_image.fix_in_frame()
        edison_image.set_height(3)
        edison_image.move_to(np.array([2.5, 1.75, 0]))
        edison_caption = TexText("Thomas Edison", font_size=32, color=WHITE)
        edison_caption.fix_in_frame()
        edison_caption.next_to(edison_image, UP, buff=0.2)
        self.add(edison_image, edison_caption)
        
        self.wait(0.5)  # ⏱️ t = 0:00.00
        
        # === PART 1: FADE OUT TESLA ===
        self.play(FadeOut(tesla_image), FadeOut(tesla_caption))  # ⏱️ t = 0:00.50
        self.wait(0.5)  # ⏱️ t = 0:01.50
        
        # === PART 2: POWER STATION SQUARE AND LABEL ===
        # Pearl Street position
        pearl_street_pos = np.array([-5.15, -1.25, 0])
        
        # Fade in power station square
        power_station_square = Square(side_length=0.15, fill_color=WHITE, fill_opacity=1.0, stroke_width=0.4, stroke_color=BLACK)
        power_station_square.move_to(pearl_street_pos)
        power_station_square.set_z_index(10)
        self.play(FadeIn(power_station_square))  # ⏱️ t = 0:02.00
        self.wait(0.3)  # ⏱️ t = 0:03.00
        
        # Write "Power Station" label below the square
        power_station_label = TexText("Power Station", font_size=24, color=WHITE)
        power_station_label.fix_in_frame().set_z_index(10)
        power_station_label.next_to(power_station_square, DOWN, buff=0.3)
        self.play(FadeInByLetter(power_station_label))  # ⏱️ t = 0:03.30
        self.wait(1.0)  # ⏱️ t = 0:04.30
        
        # Fade out the label
        self.play(FadeOut(power_station_label))  # ⏱️ t = 0:05.30
        self.wait(0.5)  # ⏱️ t = 0:06.30
        
        # === PART 3: GLOWDOTS CLUSTER ===
        # Create glowdots cluster (same as in ACContext1, within 0.7 radius)
        # We need to recreate the grid and filter for the cluster
        # Get map bounds
        ul_corner = map_image.get_corner(UL)
        dr_corner = map_image.get_corner(DR)
        map_left = min(ul_corner[0], dr_corner[0])
        map_right = max(ul_corner[0], dr_corner[0])
        map_bottom = min(ul_corner[1], dr_corner[1])
        map_top = max(ul_corner[1], dr_corner[1])
        
        glowdot_grid_spacing = 0.055
        
        # Helper function to check if a position is on land
        def is_land_position(pos):
            try:
                ul_corner = map_image.get_corner(UL)
                dr_corner = map_image.get_corner(DR)
                x0, y0 = ul_corner[0], ul_corner[1]
                x1, y1 = dr_corner[0], dr_corner[1]
                if not (x0 <= pos[0] <= x1) or not (y1 <= pos[1] <= y0):
                    return False
                x_alpha = (pos[0] - x0) / (x1 - x0) if (x1 - x0) != 0 else 0
                y_alpha = (pos[1] - y1) / (y0 - y1) if (y0 - y1) != 0 else 0
                x_alpha = np.clip(x_alpha, 0, 1)
                y_alpha = np.clip(y_alpha, 0, 1)
                pw, ph = map_image.image.size
                pixel_x = int((pw - 1) * x_alpha)
                pixel_y = int((ph - 1) * (1 - y_alpha))
                pixel = map_image.image.getpixel((pixel_x, pixel_y))
                if isinstance(pixel, int):
                    rgb = np.array([pixel, pixel, pixel]) / 255.0
                elif isinstance(pixel, tuple):
                    if len(pixel) >= 3:
                        rgb = np.array(pixel[:3]) / 255.0
                    else:
                        rgb = np.array([pixel[0], pixel[0], pixel[0]]) / 255.0
                else:
                    rgb = np.array([0, 0, 0]) / 255.0
                brightness = np.mean(rgb)
                return brightness > 0.3
            except:
                return False
        
        # Create glowdots cluster within 0.7 radius
        initial_radius = 0.7
        glowdots_cluster = Group()
        x_positions = np.arange(map_left, map_right, glowdot_grid_spacing)
        y_positions = np.arange(map_bottom, map_top, glowdot_grid_spacing)
        
        for x in x_positions:
            for y in y_positions:
                position = np.array([x, y, 0])
                if not is_land_position(position):
                    continue
                distance = np.linalg.norm(position[:2] - pearl_street_pos[:2])
                if distance <= initial_radius:
                    glowdot = GlowDot(radius=0.125, color=YELLOW, glow_factor=2.5)
                    glowdot.fix_in_frame()
                    glowdot.move_to(position)
                    glowdot.set_z_index(5)
                    glowdots_cluster.add(glowdot)
        
        glowdots_cluster.set_z_index(12)
        self.play(FadeIn(glowdots_cluster))  # ⏱️ t = 0:06.80
        self.wait(0.5)  # ⏱️ t = 0:07.80
        
        # === PART 4: MEASURELINE APPEARING ===
        measureline_length = 0.7
        measureline_angle = 0.7  # Slightly right of straight up
        measureline_end = pearl_street_pos + np.array([
            measureline_length * np.sin(measureline_angle),
            measureline_length * np.cos(measureline_angle),
            0
        ])
        measureline = MeasureLine(
            start=pearl_street_pos,
            end=measureline_end,
            tick_height=0.15,
            color=WHITE
        )
        measureline.fix_in_frame()
        measureline.set_z_index(15)
        measureline_label = TexText(r"$\simeq$ 1 mile", font_size=24, color=WHITE)
        measureline_label.fix_in_frame().set_z_index(15)
        measureline_label.next_to(measureline, RIGHT, buff=0.1)
        self.play(DrawBorderThenFill(measureline),FadeInByLetter(measureline_label))  # ⏱️ t = 0:08.30
        self.wait(1.0)  # ⏱️ t = 0:09.30
        
        # Fade out the label
        self.play(FadeOut(measureline_label),run_time=0.5)  # ⏱️ t = 0:10.30
        
        # === PART 5: MEASURELINE ROTATION (2π loop) ===
        # Animate measureline rotating 2π around the power station point
        self.play(
            Rotate(measureline, angle=TAU, about_point=pearl_street_pos, run_time=1.5)
        )  # ⏱️ t = 0:10.80
        self.wait(0.5)  # ⏱️ t = 0:12.30
        
        # === PART 6: STRETCH MEASURELINE BEYOND RADIUS ===
        # Get current direction of measureline after rotation
        # MeasureLine has a line attribute that is a Line object
        current_end = measureline.line.get_end()
        current_direction = current_end - pearl_street_pos
        current_direction_normalized = current_direction / np.linalg.norm(current_direction[:2])
        
        # Stretch measureline way beyond its radius
        extended_length = measureline_length * 3  # Stretch to 3x original length
        extended_end = pearl_street_pos + extended_length * np.append(current_direction_normalized[:2], 0)
        
        # Create extended measureline
        extended_measureline = MeasureLine(
            start=pearl_street_pos,
            end=extended_end,
            tick_height=0.15,
            color=WHITE
        )
        extended_measureline.fix_in_frame()
        extended_measureline.set_z_index(15)
        
        self.play(ReplacementTransform(measureline, extended_measureline), run_time=1)  # ⏱️ t = 0:12.80
        measureline = extended_measureline  # Update reference
        self.wait(0.3)  # ⏱️ t = 0:13.80
        
        # === PART 7: BRIEFLY FADE IN HAZE ===
        # Create haze (same as ACContext1)
        haze_outer_radius = measureline_length * 3
        inner_radius = measureline_length
        num_haze_layers = 40
        haze_layers = VGroup()
        
        for i in range(num_haze_layers):
            t = i / (num_haze_layers - 1)
            outer_radius = inner_radius + t * (haze_outer_radius - inner_radius)
            opacity = 0.1 * (t ** 2)
            if t < 0.5:
                color = interpolate_color(orange_color, orange_color, t * 2)
            else:
                color = interpolate_color(orange_color, vibrant_red, (t - 0.5) * 2)
            haze_layer = Annulus(
                inner_radius=inner_radius,
                outer_radius=outer_radius,
                fill_color=color,
                fill_opacity=opacity,
                stroke_width=0
            )
            haze_layer.move_to(pearl_street_pos)
            haze_layer.set_z_index(10)
            haze_layers.add(haze_layer)
        
        haze_layers.set_z_index(10)
        self.play(FadeIn(haze_layers), run_time=0.5)  # ⏱️ t = 0:14.10
        self.wait(0.5)  # ⏱️ t = 0:14.60
        self.play(FadeOut(haze_layers), run_time=0.5)  # ⏱️ t = 0:15.10
        
        # === PART 8: RETURN MEASURELINE TO ORIGINAL LENGTH ===
        # Return measureline to original length (in current direction after rotation)
        # Get current direction
        current_end = measureline.line.get_end()
        current_direction = current_end - pearl_street_pos
        current_direction_normalized = current_direction / np.linalg.norm(current_direction[:2])
        
        # Original length in current direction
        original_end = pearl_street_pos + measureline_length * np.append(current_direction_normalized[:2], 0)
        
        original_measureline = MeasureLine(
            start=pearl_street_pos,
            end=original_end,
            tick_height=0.15,
            color=WHITE
        )
        original_measureline.fix_in_frame()
        original_measureline.set_z_index(15)
        
        self.play(ReplacementTransform(measureline, original_measureline), run_time=1.5)  # ⏱️ t = 0:15.60
        self.wait(0.5)  # ⏱️ t = 0:17.10
        
        # === PART 9: FADE OUT EDISON ===
        self.play(FadeOut(edison_image), FadeOut(edison_caption))  # ⏱️ t = 0:17.60
        self.wait(0.5)  # ⏱️ t = 0:18.60
        
        # === PART 10: POWER DISSIPATED EQUATION ===
        # Write "Power dissipated: P = I^2 R" on right side
        power_eq = Tex(r"P = I^2 R", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "R": PURPLE,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "I": RED_A,
            "P": GREEN,
            })
        power_eq.fix_in_frame()
        power_eq.move_to(np.array([3.5, 2, 0]))
        # power_eq[0].set_color(GREEN)  # P
        # power_eq[2].set_color(RED_A)  # I
        # power_eq[4].set_color(PURPLE)  # R
        
        power_title = TexText("Power dissipated:", font_size=28, color=WHITE)
        power_title.fix_in_frame()
        power_title.next_to(power_eq, UP, buff=0.2)
        
        self.play(FadeInByLetter(power_title))  # ⏱️ t = 0:19.10
        self.wait(0.3)  # ⏱️ t = 0:20.10
        self.play(FadeInByLetter(power_eq))  # ⏱️ t = 0:20.40
        self.wait(0.5)  # ⏱️ t = 0:21.40
        
        # Write "I: Electric Current" below
        i_label = TexText(r"$I$: Electric Current", font_size=24, color=WHITE)
        i_label.fix_in_frame()
        i_label.next_to(power_eq, DOWN, buff=0.4)
        i_label[0].set_color(RED_A)  # I
        self.play(FadeInByLetter(i_label))  # ⏱️ t = 0:21.90
        self.wait(0.3)  # ⏱️ t = 0:22.90
        
        # Write "R: Electrical Resistance" below that
        r_label = TexText(r"$R$: Electrical Resistance", font_size=24, color=WHITE)
        r_label.fix_in_frame()
        r_label.next_to(i_label, DOWN, buff=0.3)
        r_label[0].set_color(PURPLE)  # R
        self.play(FadeInByLetter(r_label))  # ⏱️ t = 0:23.20
        self.wait(2.0)  # ⏱️ t = 0:24.20
        
        # Fade out I and R labels
        self.play(FadeOut(i_label), FadeOut(r_label))  # ⏱️ t = 0:26.20
        self.wait(1.0)  # ⏱️ t = 0:27.20
        
        # === PART 11: FLASHAROUND P, I, R IN EQUATION ===
        # FlashAround P in the equation
        self.play(FlashAround(power_eq["P"], color=YELLOW, stroke_width=3, run_time=1.0))  # ⏱️ t = 0:28.20
        self.wait(0.3)  # ⏱️ t = 0:29.20
        # FlashAround I in the equation
        self.play(FlashAround(power_eq["I"], color=YELLOW, stroke_width=3, run_time=1.0))  # ⏱️ t = 0:29.50
        self.wait(0.3)  # ⏱️ t = 0:30.50
        # FlashAround R in the equation
        self.play(FlashAround(power_eq["R"], color=YELLOW, stroke_width=3, run_time=1.0))  # ⏱️ t = 0:30.80
        self.wait(1.0)  # ⏱️ t = 0:31.80
        
        # === PART 12: RESISTANCE FORMULA ===
        # Write "R = resistivity ρ * Length L / Cross sectional Area A" below equation
        resistance_formula = Tex(r"R = \rho \frac{L}{A}", font_size=32, color=WHITE,
            t2c={"R": PURPLE, r"\rho": BLUE, "L": GREEN_A, "A": ORANGE})
        resistance_formula.fix_in_frame()
        resistance_formula.next_to(power_eq, DOWN, buff=0.6)
        self.play(FadeInByLetter(resistance_formula))  # ⏱️ t = 0:32.80
        self.wait(0.5)  # ⏱️ t = 0:33.80
        
        # Write "ρ: Resistivity" below
        rho_label = TexText(r"$\rho$: Resistivity", font_size=24, color=WHITE)
        rho_label.fix_in_frame()
        rho_label.next_to(resistance_formula, DOWN, buff=0.4)
        rho_label[0].set_color(BLUE)  # ρ
        self.play(FadeInByLetter(rho_label))  # ⏱️ t = 0:34.30
        self.wait(1)  # ⏱️ t = 0:35.30
        
        # Write "L: Wire length" below that
        l_label = TexText(r"$L$: Wire length", font_size=24, color=WHITE)
        l_label.fix_in_frame()
        l_label.next_to(rho_label, DOWN, buff=0.3)
        l_label[0].set_color(GREEN_A)  # L
        self.play(FadeInByLetter(l_label))  # ⏱️ t = 0:36.30
        self.wait(1)  # ⏱️ t = 0:37.30
        
        # Write "A: Cross sectional Area" below that
        a_label = TexText(r"$A$: Cross-sectional Area", font_size=24, color=WHITE)
        a_label.fix_in_frame()
        a_label.next_to(l_label, DOWN, buff=0.3)
        a_label[0].set_color(ORANGE)  # A
        self.play(FadeInByLetter(a_label))  # ⏱️ t = 0:38.30
        self.wait(2.0)  # ⏱️ t = 0:39.30
        
        # Fade out ρ, L, and A labels
        self.play(FadeOut(rho_label), FadeOut(l_label), FadeOut(a_label))  # ⏱️ t = 0:41.30
        self.wait(1.0)  # ⏱️ t = 0:42.30
        
        # === PART 13: RESISTANCE VS LENGTH GRAPH ===
        # Create graph axes: R vs L (linear relationship)
        graph_axes = Axes(
            x_range=[0, 10,2],
            y_range=[0, 5,1],
            height=2.5,
            width=4,
            axis_config={"color": WHITE, "stroke_width": 2}
        )
        graph_axes.fix_in_frame()
        graph_axes.next_to(resistance_formula, DOWN, buff=0.5)
        # graph_axes.shift(LEFT * 0.5)  # Shift left a bit
        
        # Axis labels
        x_label = Tex("L", font_size=24, color=WHITE).set_color(GREEN_A)
        x_label.fix_in_frame()
        x_label.next_to(graph_axes.get_x_axis().get_end(), DOWN, buff=0.2)
        y_label = Tex("R", font_size=24, color=WHITE).set_color(PURPLE)
        y_label.fix_in_frame()
        y_label.next_to(graph_axes.get_y_axis().get_end(), LEFT, buff=0.2)
        
        # Draw axes
        self.play(
            DrawBorderThenFill(graph_axes),
            FadeIn(x_label),
            FadeIn(y_label),
            FadeOut(original_measureline)
        )  # ⏱️ t = 0:43.30
        self.wait(0.3)  # ⏱️ t = 0:44.30
        
        # Create linear graph (R = k*L, where k is constant)
        # For visualization, let's use R = 0.5*L (scaled appropriately)
        graph_line = graph_axes.get_graph(
            lambda x: 0.5 * x,
            color=PURPLE,
            stroke_width=3
        )
        graph_line.fix_in_frame()
        self.play(ShowCreation(graph_line))  # ⏱️ t = 0:44.60
        self.wait(0.3)  # ⏱️ t = 0:45.60
        
        # === PART 14: SIMULTANEOUS GLOWDOT AND MEASURELINE ANIMATION ===
        # Create glowdot on graph (starts at L=0, R=0)
        graph_dot = GlowDot(radius=0.15, color=WHITE, glow_factor=2.0)
        graph_dot.fix_in_frame()
        graph_dot.move_to(graph_axes.coords_to_point(0, 0))
        graph_dot.set_z_index(20)
        
        # Create measureline on map (starts at length 0, same direction as before)
        measureline_angle = 0.7  # Same angle as before
        map_measureline = MeasureLine(
            start=pearl_street_pos,
            end=pearl_street_pos,  # Initially zero length
            tick_height=0.15,
            color=WHITE
        )
        map_measureline.fix_in_frame()
        map_measureline.set_z_index(15)
        
        # Fade in both simultaneously
        self.play(
            FadeIn(graph_dot),
            FadeIn(map_measureline),run_time=0.5
        )  # ⏱️ t = 0:45.90
        self.wait(0.3)  # ⏱️ t = 0:46.40
        
        # Animate glowdot moving along graph and measureline growing simultaneously
        # Use ValueTracker for L value
        l_tracker = ValueTracker(0)
        max_l = 10  # Maximum L value on graph
        
        def update_graph_dot(mob):
            l_val = l_tracker.get_value()
            r_val = 0.5 * l_val  # R = 0.5*L
            mob.move_to(graph_axes.coords_to_point(l_val, r_val))
        
        def update_measureline(mob):
            l_val = l_tracker.get_value()
            # Scale L to measureline length (max L = 10 corresponds to max measureline length)
            measureline_scale = 3*measureline_length * (l_val / max_l)
            if measureline_scale > 0:
                measureline_end = pearl_street_pos + np.array([
                    measureline_scale * np.sin(measureline_angle),
                    measureline_scale * np.cos(measureline_angle),
                    0
                ])
                new_measureline = MeasureLine(
                    start=pearl_street_pos,
                    end=measureline_end,
                    tick_height=0.15,
                    color=WHITE
                )
                new_measureline.fix_in_frame()
                new_measureline.set_z_index(15)
                mob.become(new_measureline)
        
        graph_dot.add_updater(update_graph_dot)
        map_measureline.add_updater(update_measureline)
        
        # Animate L from 0 to max_l
        self.play(
            l_tracker.animate.set_value(max_l),
            run_time=4.0
        )  # ⏱️ t = 0:46.70
        graph_dot.clear_updaters()
        map_measureline.clear_updaters()
        self.wait(1.0)  # ⏱️ t = 0:50.70
        
        # === PART 15: FADE OUT MANHATTAN, FADE IN NEW YORK ===
        # Fade out Manhattan map and everything on it
        fade_outs = [FadeOut(map_image), FadeOut(power_station_square), FadeOut(glowdots_cluster), FadeOut(map_measureline)]
        # Also fade out graph elements
        fade_outs.extend([FadeOut(power_eq),FadeOut(power_title), FadeOut(graph_axes), FadeOut(x_label), FadeOut(y_label), FadeOut(graph_line), FadeOut(graph_dot)])
        fade_outs.extend([FadeOut(resistance_formula)])  # Also fade out resistance formula
        self.play(*fade_outs, run_time=1.5)  # ⏱️ t = 0:51.70
        self.wait(0.5)  # ⏱️ t = 0:53.20
        
        # Fade in zoomed out New York map
        ny_map_image = ImageMobject("New_york_map_1.png")
        ny_map_image.set_height(7.0)  # Same size as previous map
        ny_map_image.move_to(np.array([-3.25, -0.25, 0]))
        ny_map_image.set_z_index(1)
        
        # Caption "New York City" above map
        ny_title = TexText("New York City", font_size=42, color=WHITE)
        ny_title.fix_in_frame()
        ny_title.move_to(np.array([-3.25, 3.5, 0]))
        
        self.play(FadeIn(ny_map_image), ReplacementTransform(title,ny_title))  # ⏱️ t = 0:53.70
        self.wait(0.5)  # ⏱️ t = 0:54.70
        
        # === PART 16: LARGER MEASURELINE WITH 10 KM LABEL ===
        # Create larger measureline (10 km)
        km_measureline_length = 1  # Larger length for 10 km
        km_measureline_angle = 0.5  # Same direction
        km_measureline_end = pearl_street_pos + np.array([
            km_measureline_length * np.sin(km_measureline_angle),
            km_measureline_length * np.cos(km_measureline_angle),
            0
        ])
        km_measureline = MeasureLine(
            start=pearl_street_pos,
            end=km_measureline_end,
            tick_height=0.2,
            color=WHITE
        )
        km_measureline.fix_in_frame()
        km_measureline.set_z_index(15)
        
        # Label "10 km" to the right and down
        km_label = TexText("10 km", font_size=28, color=WHITE)
        km_label.fix_in_frame().set_z_index(10)
        km_label.move_to(km_measureline_end + np.array([0.3, -0.5, 0]))
        
        self.play(
            DrawBorderThenFill(km_measureline),
            FadeIn(km_label)
        )  # ⏱️ t = 0:55.20
        self.wait(0.5)  # ⏱️ t = 0:56.20
        
        # === PART 17: CALCULATION SECTION ===
        # "Calculation" title on right side at top
        calc_title = TexText(r"\underline{The Problem}", font_size=36, color=WHITE)
        calc_title.fix_in_frame()
        calc_title.move_to(np.array([4, 3, 0]))
        self.play(FadeInByLetter(calc_title))  # ⏱️ t = 0:56.70
        self.wait(0.3)  # ⏱️ t = 0:57.70
        
        # Move P = I^2 R equation below "Calculation" title
        # self.play(
        #     # power_title.animate.move_to(np.array([4, 3.0, 0])),
        #     # power_eq.animate.move_to(np.array([4, 2.5, 0]))
        #     power_title.animate.shift(DOWN),
        #     power_eq.animate.shift(DOWN)
        # )
        self.wait(0.3)  # ⏱️ t = 0:58.00
        
        # Write "power 80 homes, 10km away"
        homes_text = TexText("``Power 80 homes, 10km away''", font_size=32, color=WHITE)
        homes_text.fix_in_frame()
        homes_text.next_to(calc_title, DOWN, buff=0.3)

        self.play(FadeInByLetter(homes_text))  # ⏱️ t = 0:58.30
        self.wait(0.3)  # ⏱️ t = 0:59.30
        
        # Write "power needed: ~ 100 KW"
        power_needed = TexText("Power needed: ~ 100 KW", font_size=28, color=WHITE)
        power_needed[0:5].set_color(GREEN)
        power_needed.fix_in_frame()
        power_needed.next_to(homes_text, DOWN, buff=0.3)
        self.play(FadeInByLetter(power_needed))  # ⏱️ t = 0:59.60
        self.wait(0.3)  # ⏱️ t = 1:00.60
        
        # Write "voltage needed: ~100 V (typical operating voltage of home)"
        voltage_needed = TexText("voltage needed: ~100 V \\\\(typical operating voltage of home)", font_size=28, color=WHITE)
        voltage_needed[0:7].set_color(TEAL)
        voltage_needed.fix_in_frame()
        voltage_needed.next_to(power_needed, DOWN, buff=0.3)
        self.play(FadeInByLetter(voltage_needed))  # ⏱️ t = 1:00.90
        self.wait(0.5)  # ⏱️ t = 1:01.90
        
        # Write "P = IV"
        p_equals_iv = Tex(r"P = IV", font_size=32, color=WHITE,
            t2c={"P": GREEN, "I": RED_A, "V": TEAL})
        p_equals_iv.fix_in_frame()
        p_equals_iv.next_to(voltage_needed, DOWN, buff=0.5)
        self.play(FadeInByLetter(p_equals_iv))  # ⏱️ t = 1:02.40
        self.wait(0.5)  # ⏱️ t = 1:03.40
        
        # ReplacementTransform to "I = P/V"
        i_equals_p_over_v = Tex(r"I = \frac{P}{V}", font_size=32, color=WHITE,
            t2c={"I": RED_A, "P": GREEN, "V": TEAL})
        i_equals_p_over_v.fix_in_frame()
        i_equals_p_over_v.move_to(p_equals_iv.get_center())
        self.play(ReplacementTransform(p_equals_iv, i_equals_p_over_v))  # ⏱️ t = 1:03.90
        self.wait(0.5)  # ⏱️ t = 1:04.90
        
        # Transform to "I = 100000/100 = 1000 A"
        i_calculated = Tex(r"I = \frac{100000}{100} = 1000 \text{ A}", font_size=32, color=WHITE,
            t2c={"I": RED_A})
        i_calculated.fix_in_frame()
        i_calculated[2:8].set_color(GREEN)
        i_calculated[9:12].set_color(TEAL)
        i_calculated[13:18].set_color(RED_A)
        i_calculated.move_to(i_equals_p_over_v.get_center())
        self.play(ReplacementTransform(i_equals_p_over_v, i_calculated))  # ⏱️ t = 1:05.40
        self.wait(0.5)  # ⏱️ t = 1:06.40
        
        # Write "R = ρL/A" below
        r_equals_rho_l_a = Tex(r"R = \rho \frac{L}{A}", font_size=32, color=WHITE,
            t2c={"R": PURPLE, r"\rho": BLUE, "L": GREEN, "A": ORANGE})
        r_equals_rho_l_a.fix_in_frame()
        r_equals_rho_l_a.next_to(i_calculated, DOWN, buff=0.4)
        self.play(FadeInByLetter(r_equals_rho_l_a))  # ⏱️ t = 1:06.90
        self.wait(0.3)  # ⏱️ t = 1:07.90
        
        # FlashAround L and write "L = 10km" below
        self.play(FlashAround(r_equals_rho_l_a["L"], color=YELLOW, stroke_width=3, run_time=1.0))  # ⏱️ t = 1:08.20
        l_equals_10km = TexText(r"$L$ = 10 km", font_size=24, color=WHITE,t2c={"R": PURPLE, r"\rho": BLUE, "L": GREEN, "A": ORANGE})
        l_equals_10km.fix_in_frame()
        l_equals_10km.next_to(r_equals_rho_l_a, DOWN, buff=0.3)
        self.play(FadeInByLetter(l_equals_10km))  # ⏱️ t = 1:09.20
        self.wait(0.3)  # ⏱️ t = 1:10.20
        
        # FlashAround ρ and write "1.68×10^-8 Ω m" below
        self.play(FlashAround(r_equals_rho_l_a[r"\rho"], color=YELLOW, stroke_width=3, run_time=1.0))  # ⏱️ t = 1:10.50
        rho_equals = Tex(r"\rho = 1.68 \times 10^{-8} \Omega \text{ m}", font_size=24, color=WHITE,t2c={"R": PURPLE, r"\rho": BLUE, "L": GREEN, "A": ORANGE})
        rho_equals.fix_in_frame()
        rho_equals.next_to(l_equals_10km, DOWN, buff=0.2)
        self.play(FadeInByLetter(rho_equals))  # ⏱️ t = 1:11.50
        self.wait(0.3)  # ⏱️ t = 1:12.50
        
        # FlashAround A and write "A = ~ 10 mm^2" below
        self.play(FlashAround(r_equals_rho_l_a["A"], color=YELLOW, stroke_width=3, run_time=1.0))  # ⏱️ t = 1:12.80
        a_equals = TexText(r"$A$ = ~ 10 mm$^2$", font_size=24, color=WHITE,t2c={"R": PURPLE, r"\rho": BLUE, "L": GREEN, "A": ORANGE})
        a_equals.fix_in_frame()
        a_equals.next_to(rho_equals, DOWN, buff=0.3)
        self.play(FadeInByLetter(a_equals))  # ⏱️ t = 1:13.80
        self.wait(1.0)  # ⏱️ t = 1:14.80
        
        # Transform R = ρL/A to have numbers in place
        r_with_numbers = Tex(r"R = \frac{(1.68 \times 10^{-8}) \times 10000}{10 \times 10^{-6}}", 
            font_size=28, color=WHITE, t2c={"R": PURPLE})
        r_with_numbers.fix_in_frame()
        r_with_numbers.move_to(r_equals_rho_l_a.get_center())
        r_with_numbers[2:13].set_color(BLUE)
        r_with_numbers[14:19].set_color(GREEN_A)
        r_with_numbers[20:17].set_color(ORANGE)
        self.play(ReplacementTransform(r_equals_rho_l_a, r_with_numbers))  # ⏱️ t = 1:15.80
        self.wait(1.0)  # ⏱️ t = 1:16.80
        
        # Transform to "R = 0.099 Ω"
        r_final = Tex(r"R = 0.099 \Omega", font_size=32, color=WHITE, t2c={"R": PURPLE})
        r_final.fix_in_frame()
        r_final[2:8].set_color(PURPLE)
        r_final.move_to(r_with_numbers.get_center())
        self.play(ReplacementTransform(r_with_numbers, r_final))  # ⏱️ t = 1:17.80
        self.wait(0.5)  # ⏱️ t = 1:18.80
        
        # FadeOut the three lines (L =, ρ =, A =)
        self.play(
            FadeOut(l_equals_10km),
            FadeOut(rho_equals),
            FadeOut(a_equals)
        )  # ⏱️ t = 1:19.30
        self.wait(0.3)  # ⏱️ t = 1:20.30
        
        # Make copy of P = I^2 R, move it below R = ... text
        power_eq_copy = power_eq.copy()
        power_eq_copy.next_to(r_final, DOWN, buff=0.4)
        self.play(FadeIn(power_eq_copy))  # ⏱️ t = 1:20.60
        self.wait(0.3)  # ⏱️ t = 1:21.60
        
        # ReplacementTransform to "P = 1000^2 × 0.099"
        p_with_numbers = Tex(r"P_{\text{lost}} = 1000^2 \times 0.099", font_size=32, color=WHITE,
            t2c={r"P_{\text{lost}}": GREEN, "I": RED_A, "R": PURPLE})
        p_with_numbers.fix_in_frame()
        p_with_numbers.move_to(power_eq_copy.get_center())
        p_with_numbers[6:10].set_color(RED_A)
        p_with_numbers[12:17].set_color(PURPLE)
        self.play(ReplacementTransform(power_eq_copy, p_with_numbers))  # ⏱️ t = 1:21.90
        self.wait(0.5)  # ⏱️ t = 1:22.90
        
        # ReplacementTransform to "P = 99.8 kW"
        p_final = Tex(r"P_{\text{lost}} = 1000^2 \times 0.099 = 99.8 \text{ kW}", font_size=32, color=WHITE, t2c={r"P_{\text{lost}}": GREEN})
        p_final.fix_in_frame()
        p_final[6:10].set_color(RED_A)
        p_final[12:17].set_color(PURPLE)
        p_final[18:24].set_color(GREEN)
        p_final.move_to(p_with_numbers.get_center())
        self.play(ReplacementTransform(p_with_numbers, p_final))  # ⏱️ t = 1:23.40
        self.wait(0.5)  # ⏱️ t = 1:24.40
        self.play(FlashAround(power_needed))  # ⏱️ t = 1:24.90
        self.play(FlashAround(p_final))  # ⏱️ t = 1:25.90
        
        # Write "⇒ 99.8% of input power lost!" below
        power_lost = TexText(r"$\Rightarrow$ 99.8\% of input power lost!", font_size=28, color=RED)
        power_lost.fix_in_frame()
        power_lost.next_to(p_final, DOWN, buff=0.3)
        self.play(FadeInByLetter(power_lost))  # ⏱️ t = 1:26.90
        self.wait(2.0)  # ⏱️ t = 1:27.90
        
        # === PART 18: VOLTAGE VARIATION ===
        # Fade in "But what if we could transmit at a different voltage?" below
        voltage_question = TexText(r"``But what if we could transmit \\ at a different voltage?''", font_size=28, color=WHITE)
        voltage_question.fix_in_frame()
        voltage_question.next_to(power_lost, DOWN, buff=0.4)
        self.play(FadeInByLetter(voltage_question))  # ⏱️ t = 1:29.90
        self.wait(1.0)  # ⏱️ t = 1:30.90
        
        # Fade out the "⇒ 99.8% of input power lost!" text
        self.play(FadeOutByLetter(power_lost))  # ⏱️ t = 1:31.90
        self.wait(0.5)  # ⏱️ t = 1:32.90
        
        # === PART 19: UPDATER EQUATIONS ===
        # Create ValueTracker for voltage
        voltage_tracker = ValueTracker(100.0)  # Start at 100 V
        
        # Power needed (constant)
        power_needed_value = 100000.0  # 100 kW = 100000 W
        
        # Helper function to calculate current from voltage
        def get_current():
            return power_needed_value / voltage_tracker.get_value()
        
        # Convert I = 100000/100 = 1000 A to updater version
        i_calculated_pos = i_calculated.get_center()
        i_updater = always_redraw(lambda: Tex(
            rf"I = \frac{{{int(power_needed_value)}}}{{{int(voltage_tracker.get_value())}}} = {int(power_needed_value / voltage_tracker.get_value())} \text{{ A}}",
            font_size=32, color=WHITE,
            t2c={"I": RED_A}
        ).move_to(i_calculated_pos))
        i_updater.fix_in_frame()
        # Color coding will be handled by t2c, but we can add more specific coloring if needed
        
        # Replace static equation with updater
        self.remove(i_calculated)
        self.add(i_updater)
        self.wait(0.5)  # ⏱️ t = 1:33.40
        
        # FlashAround the 100 V in the equation
        # Need to find the voltage part in the updater - we'll flash around the whole equation first
        self.play(FlashAround(i_updater, color=YELLOW, stroke_width=3, run_time=1.0))  # ⏱️ t = 1:33.90
        self.wait(0.3)  # ⏱️ t = 1:34.90
        
        # Update voltage to 100000 V and show current decrease
        self.play(
            voltage_tracker.animate.set_value(400000.0),
            run_time=2.0
        )  # ⏱️ t = 1:35.20
        # Current will update automatically through the updater
        self.wait(1.0)  # ⏱️ t = 1:37.20
        
        # Convert P_lost equation to updater version
        p_final_pos = p_final.get_center()
        resistance_value = 0.099  # Constant resistance
        
        # Calculate current from voltage for power calculation
        def get_current():
            return power_needed_value / voltage_tracker.get_value()
        
        p_lost_updater = always_redraw(lambda: Tex(
            rf"P_{{\text{{lost}}}} = {int(get_current())}^2 \times {resistance_value} = {get_current()**2 * resistance_value / 1000:.2f} \text{{ kW}}",
            font_size=32, color=WHITE,
            t2c={r"P_{\text{lost}}": GREEN}
        ).move_to(p_final_pos))
        p_lost_updater.fix_in_frame()
        # Color the current value (need to find the right index)
        # The current appears as {int(current_tracker.get_value())}
        # We'll color it after creation
        p_lost_updater[6:10].set_color(RED_A)  # Current value (approximate index)
        p_lost_updater[12:17].set_color(PURPLE)  # Resistance value
        p_lost_updater[18:24].set_color(GREEN)  # Power result
        
        # Replace static equation with updater
        self.remove(p_final)
        self.add(p_lost_updater)
        self.wait(0.5)  # ⏱️ t = 1:38.20
        
        # FlashAround the current value (1000) in P_lost equation
        self.play(FlashAround(p_lost_updater, color=YELLOW, stroke_width=3, run_time=1.0))  # ⏱️ t = 1:38.70
        self.wait(0.3)  # ⏱️ t = 1:39.70
        
        # Current will automatically update to new value (already updated from voltage change)
        # The power will update automatically through the updater
        self.wait(1.5)  # ⏱️ t = 1:40.00
        
        # Calculate percentage of power lost (updater version)
        input_power = power_needed_value / 1000  # 100 kW
        percentage_text = always_redraw(lambda: TexText(
            rf"$\Rightarrow$ {(get_current()**2 * resistance_value / 1000) / input_power * 100:.2f}\% of input power lost!",
            font_size=28, color=RED
        ).next_to(p_lost_updater, DOWN, buff=0.3))
        percentage_text.fix_in_frame()
        self.add(percentage_text)
        self.wait(1.0)  # ⏱️ t = 1:41.50
        
        # Fade out "But what if..." text
        self.play(FadeOutByLetter(voltage_question))  # ⏱️ t = 1:42.50
        self.wait(2.0)  # ⏱️ t = 1:43.50
        # ... existing code ...


class ACContext1NEW(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_1_ACContext/audio/ACContext1.mp3')

        
        # Color definitions
        vibrant_red = "#E63946"
        orange_color = "#FF8C42"
        
        # === TRANSFORMER SETUP (same as ACContext1) ===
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
        from manimlib.mobject.three_dimensions import add_surface_grid, SurfaceMesh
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
        copper_color = "#B87333"
        coil_winding_height = frame_size * 0.3
        coil_winding_start_y = transformer_center[1] - coil_winding_height/2
        coil_opacity = 0.5
        wire_tube_radius = 0.03
        wire_tube_color = copper_color
        
        # Create spiral wire function (same as ACContext1)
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
            num_spiral_segments = 1000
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
                            resolution=(16, 8)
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
                resolution=(16, 8)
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
                resolution=(16, 8)
            )
            bottom_extension.move_to((bottom_extension_start + bottom_extension_end) / 2)
            bottom_extension.set_opacity(coil_opacity)
            spiral_group.add(bottom_extension)
            
            return spiral_group
        
        primary_wire_tubes = create_spiral_wire('left')
        secondary_wire_tubes = create_spiral_wire('right')
        primary_coil_segments = Group()
        secondary_coil_segments = Group()
        
        # Function to get point along spiral path
        # The path goes from t=0.0 to t=1.0:
        #   t=0.00-0.05: Bottom extension end → Coil bottom (extension wire from end to coil)
        #   t=0.05-0.95: Coil bottom → Coil top (spiral through coil)
        #   t=0.95-1.00: Coil top → Top extension end (extension wire from coil to end)
        def get_spiral_point(t, side='left'):
            if side == 'left':
                pillar_x = transformer_center[0] - frame_size/2 + frame_thickness/2
            else:
                pillar_x = transformer_center[0] + frame_size/2 - frame_thickness/2
            
            z_center = transformer_center[2]
            spiral_radius = (frame_thickness/2 + wire_tube_radius) * 1.4
            extension_length = 0.75
            y_bottom = coil_winding_start_y
            y_top = coil_winding_start_y + coil_winding_height
            
            # Calculate coil bottom and top positions
            angle_offset = PI if side == 'left' else 0
            num_turns = num_coil_turns_left if side == 'left' else num_coil_turns_right
            
            # Coil bottom (spiral t=0.0)
            bottom_spiral_start = np.array([
                pillar_x + spiral_radius * np.cos(angle_offset),
                y_bottom,
                z_center + spiral_radius * np.sin(angle_offset)
            ])
            
            # Coil top (spiral t=1.0)
            top_angle = angle_offset + num_turns * 2 * PI
            top_spiral_end = np.array([
                pillar_x + spiral_radius * np.cos(top_angle),
                y_top,
                z_center + spiral_radius * np.sin(top_angle)
            ])
            
            extension_dir_bottom = LEFT.copy() if side == 'left' else RIGHT.copy()
            extension_dir_top = LEFT.copy() if side == 'left' else RIGHT.copy()
            
            # Bottom extension end (where extension wire ends, away from coil)
            bottom_extension_end = bottom_spiral_start + extension_dir_bottom * extension_length
            # Top extension end (where extension wire ends, away from coil)
            top_extension_end = top_spiral_end + extension_dir_top * extension_length
            
            # Segment 1: Bottom extension end → Coil bottom (t=0.00-0.05)
            if t < 0.05:
                t_local = t / 0.05  # 0.0 to 1.0 within this segment
                # Go from extension end (away from coil) to coil bottom (at coil)
                return bottom_extension_end + (bottom_spiral_start - bottom_extension_end) * t_local
            
            # Segment 2: Coil bottom → Coil top (t=0.05-0.95)
            elif t < 0.95:
                t_local = (t - 0.05) / 0.9  # 0.0 to 1.0 within this segment
                # Map to spiral from 0.0 (coil bottom) to 1.0 (coil top)
                spiral_t = t_local  # 0.0 to 1.0
                y = y_bottom + spiral_t * (y_top - y_bottom)
                angle = angle_offset + num_turns * 2 * PI * spiral_t
                x = pillar_x + spiral_radius * np.cos(angle)
                z = z_center + spiral_radius * np.sin(angle)
                return np.array([x, y, z])
            
            # Segment 3: Coil top → Top extension end (t=0.95-1.00)
            else:
                t_local = (t - 0.95) / 0.05  # 0.0 to 1.0 within this segment
                # Go from coil top (at coil) to extension end (away from coil)
                return top_spiral_end + (top_extension_end - top_spiral_end) * t_local
        
        # Create electrons
        num_electrons = 40
        electron_radius = 0.08
        electron_color = BLUE_C
        
        primary_electrons = Group()
        secondary_electrons = Group()
        primary_electron_positions = []
        secondary_electron_positions = []
        primary_trails = Group()
        secondary_trails = Group()
        
        # Use minimal buffer zone to allow full path coverage (including extension ends)
        buffer_zone = 0.001  # Very small to allow full path coverage
        t_min = buffer_zone
        t_max = 1.0 - buffer_zone
        
        for i in range(num_electrons):
            if num_electrons > 1:
                t = t_min + (i / (num_electrons - 1)) * (t_max - t_min)
            else:
                t = 0.5
            
            # Primary coil electron
            electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=5.0)
            electron.move_to(get_spiral_point(t, 'left'))
            electron.apply_depth_test()
            primary_electrons.add(electron)
            primary_electron_positions.append({'t': t})
            
            trail = TracingTail(
                electron,
                time_traced=2.0,
                stroke_width=(0, 6),
                stroke_opacity=(0, 1),
                stroke_color=electron_color
            )
            trail.apply_depth_test()
            primary_trails.add(trail)
            
            # Secondary coil electron
            electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=5.0)
            electron.move_to(get_spiral_point(t, 'right'))
            electron.apply_depth_test()
            secondary_electrons.add(electron)
            secondary_electron_positions.append({'t': t})
            
            trail = TracingTail(
                electron,
                time_traced=2.0,
                stroke_width=(0, 6),
                stroke_opacity=(0, 1),
                stroke_color=electron_color
            )
            trail.apply_depth_test()
            secondary_trails.add(trail)
        
        # Time tracker and mode tracker (0 = DC, 1 = AC)
        transformer_time_tracker = ValueTracker(0)
        current_mode = ValueTracker(0)  # 0 = DC, 1 = AC
        omega_transformer = 4.0
        dc_speed = 0.1  # Speed of DC current flow
        
        # DC updater for primary coil (steady flow)
        def update_primary_electrons_DC(mob, dt):
            transformer_time_tracker.increment_value(dt)
            t = transformer_time_tracker.get_value()
            
            buffer_zone = 0.001  # Minimal buffer to allow full path coverage
            t_min = buffer_zone
            t_max = 1.0 - buffer_zone
            
            for i, electron in enumerate(mob):
                pos_info = primary_electron_positions[i]
                t_base = pos_info['t']
                # DC: steady flow around the coil
                t_current = (t_base + dc_speed * t) % 1.0
                # Wrap around but stay in buffer zone
                if t_current < t_min:
                    t_current = t_min + (t_current % t_min)
                elif t_current > t_max:
                    t_current = t_max - ((1.0 - t_current) % (1.0 - t_max))
                t_current = np.clip(t_current, t_min, t_max)
                
                new_pos = get_spiral_point(t_current, 'left')
                electron.move_to(new_pos)
        
        # AC updater for primary coil (oscillation)
        def update_primary_electrons_AC(mob, dt):
            transformer_time_tracker.increment_value(dt)
            t = transformer_time_tracker.get_value()
            # For ideal transformer: voltage V = A sin(ωt), charge Q = -A/ω cos(ωt)
            # Electron position represents charge, so use -cos(ωt)
            charge_phase = -np.cos(omega_transformer * t)  # Charge: Q = -A/ω cos(ωt)
            oscillation_amplitude = 0.03
            
            buffer_zone = 0.001  # Minimal buffer to allow full path coverage
            t_min = buffer_zone
            t_max = 1.0 - buffer_zone
            
            # Use a flag to prevent redistribution on first frame (electrons already positioned correctly)
            if not hasattr(update_primary_electrons_AC, '_redistributed'):
                update_primary_electrons_AC._redistributed = True
            
            for i, electron in enumerate(mob):
                pos_info = primary_electron_positions[i]
                t_base = pos_info['t']
                t_offset = oscillation_amplitude * charge_phase
                t_current = t_base + t_offset
                # Wrap around instead of clipping to maintain even distribution
                if t_current < t_min:
                    t_current = t_max - (t_min - t_current)
                elif t_current > t_max:
                    t_current = t_min + (t_current - t_max)
                
                new_pos = get_spiral_point(t_current, 'left')
                electron.move_to(new_pos)
        
        # Combined updater that switches between DC and AC
        def update_primary_electrons(mob, dt):
            if current_mode.get_value() == 0:
                update_primary_electrons_DC(mob, dt)
            else:
                update_primary_electrons_AC(mob, dt)
        
        # Secondary coil: no motion in DC mode, AC oscillation in AC mode
        def update_secondary_electrons(mob, dt):
            if current_mode.get_value() == 0:
                # DC mode: no motion
                return
            else:
                # AC mode: oscillate
                # For ideal transformer: voltage V = A sin(ωt), charge Q = (N1/N2) * (-A/ω) cos(ωt) for secondary
                # Electron position represents charge, so use -cos(ωt) with amplitude scaled by (N1/N2)
                t = transformer_time_tracker.get_value()
                charge_phase = -np.cos(omega_transformer * t)  # Charge: Q = -A/ω cos(ωt)
                turns_ratio = num_coil_turns_left / num_coil_turns_right  # N1/N2
                oscillation_amplitude = 0.03 * turns_ratio *0.5  # Amplitude scaled by turns ratio
                
                buffer_zone = 0.001  # Minimal buffer to allow full path coverage
                t_min = buffer_zone
                t_max = 1.0 - buffer_zone
                
                # Use a flag to prevent redistribution on first frame (electrons already positioned correctly)
                if not hasattr(update_secondary_electrons, '_redistributed'):
                    update_secondary_electrons._redistributed = True
                
                for i, electron in enumerate(mob):
                    pos_info = secondary_electron_positions[i]
                    t_base = pos_info['t']
                    t_offset = oscillation_amplitude * charge_phase
                    t_current = t_base + t_offset
                    # Wrap around instead of clipping to maintain even distribution
                    if t_current < t_min:
                        t_current = t_max - (t_min - t_current)
                    elif t_current > t_max:
                        t_current = t_min + (t_current - t_max)
                    
                    new_pos = get_spiral_point(t_current, 'right')
                    electron.move_to(new_pos)
        
        # Don't add updaters yet - will add them after electrons are faded in
        # Don't add electrons and trails to scene yet - will add them later when fading in
        
        # Make wires visible (they will be faded in initially)
        primary_wire_tubes.set_opacity(1.0)
        secondary_wire_tubes.set_opacity(1.0)
        
        # Create dark squares to cover gaps between coil ends (main transformer)
        gap_color = '#111111'
        gap_depth = 0.3  # Thickness in z-direction (in front of coil)
        gap_width = 0.4  # Width to cover the extension area
        extension_length_main = 0.75  # Same as extension_length used in get_spiral_point
        
        # Main left coil gap (between bottom and top extensions)
        main_left_pillar_x = transformer_center[0] - frame_size/2 + frame_thickness/2
        main_left_gap_center = np.array([
            main_left_pillar_x - extension_length_main - gap_width/2 -0.5,  # Left of extension
            transformer_center[1],  # Center vertically
            transformer_center[2] + gap_depth/2 + 0.1  # In front of coil
        ])
        main_left_gap_cover = Prism(
            width=gap_width,
            height=coil_winding_height + 0.3,  # Same size as upper/lower gap covers
            depth=gap_depth,
            color=gap_color
        )
        main_left_gap_cover.move_to(main_left_gap_center)
        main_left_gap_cover.set_opacity(1.0)
        main_left_gap_cover.set_shading(reflectiveness=0.0, gloss=0.0, shadow=0.0)  # No shine
        
        # Main right coil gap (between bottom and top extensions)
        main_right_pillar_x = transformer_center[0] + frame_size/2 - frame_thickness/2
        main_right_gap_center = np.array([
            main_right_pillar_x + extension_length_main + gap_width/2 +0.5,  # Right of extension
            transformer_center[1],  # Center vertically
            transformer_center[2] + gap_depth/2 + 0.1  # In front of coil
        ])
        main_right_gap_cover = Prism(
            width=gap_width,
            height=coil_winding_height + 0.3,  # Same size as upper/lower gap covers
            depth=gap_depth,
            color=gap_color
        )
        main_right_gap_cover.move_to(main_right_gap_center)
        main_right_gap_cover.set_opacity(1.0)
        main_right_gap_cover.set_shading(reflectiveness=0.0, gloss=0.0, shadow=0.0)  # No shine
        # primary_wire_tubes.set_color(WHITE)
        # secondary_wire_tubes.set_color(WHITE)
        # Animate in transformer - initially fade in wires (not electrons)
        self.add(main_left_gap_cover,main_right_gap_cover)

        self.play(
            *[DrawMeshThenFill3D(bar) for bar in iron_core],
            FadeIn(primary_wire_tubes),
            FadeIn(secondary_wire_tubes),
            run_time=2.0
        )  # ⏱️ t = 0:00.00
        self.wait(1.0)  # Pause after wires fade in  # ⏱️ t = 0:02.00
        
        # === VOLTAGE GRAPHS (create before fade out/in sequence) ===
        graph_right_center = np.array([5, 0, 0])
        graph_left_center = np.array([-5, 0, 0])
        graph_width = 3.0
        graph_height = 2.0
        time_range = 12.0
        
        # Right graph (secondary coil)
        axes_right = Axes(
            x_range=[0, time_range, 1],
            y_range=[-1.5, 1.5, 0.5],
            width=graph_width,
            height=graph_height,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        axes_right.move_to(graph_right_center)
        axes_right_labels = VGroup(
            Tex("t", font_size=24, color=WHITE).set_color(PURPLE_A).next_to(axes_right.x_axis.get_end(), DOWN, buff=0.2),
            Tex("V", font_size=24, color=WHITE).set_color(TEAL).next_to(axes_right.y_axis.get_end(), LEFT, buff=0.2)
        )
        
        # Left graph (primary coil)
        axes_left = Axes(
            x_range=[0, time_range, 1],
            y_range=[-1.5, 1.5, 0.5],
            width=graph_width,
            height=graph_height,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        axes_left.move_to(graph_left_center)
        axes_left_labels = VGroup(
            Tex("t", font_size=24, color=WHITE).set_color(PURPLE_A).next_to(axes_left.x_axis.get_end(), DOWN, buff=0.2),
            Tex("V", font_size=24, color=WHITE).set_color(TEAL).next_to(axes_left.y_axis.get_end(), LEFT, buff=0.2)
        )
        
        # Voltage curves and dots
        # Faraday's law: V₁/N₁ = V₂/N₂ (same dΦ/dt for both coils)
        # With N_left = 4 and N_right = 8, ratio is 8/4 = 2
        V_max_left = 0.4
        V_max_right = V_max_left * (num_coil_turns_right / num_coil_turns_left)  # 0.4 * (8/4) = 0.8
        V_dc = 0.5  # DC voltage level
        
        voltage_curve_left = VMobject()
        voltage_curve_left.set_stroke(TEAL, width=3)
        voltage_curve_points_left = []
        voltage_start_time_left = transformer_time_tracker.get_value()
        
        voltage_curve_right = VMobject()
        voltage_curve_right.set_stroke(TEAL, width=3)
        voltage_curve_points_right = []
        voltage_start_time_right = transformer_time_tracker.get_value()
        
        origin_left = axes_left.coords_to_point(0, 0)
        origin_right = axes_right.coords_to_point(0, 0)
        
        voltage_dot_left = GlowDot(radius=0.15, color=TEAL, glow_factor=3.0)
        voltage_dot_left.move_to(origin_left)
        voltage_trail_left = TracingTail(
            voltage_dot_left,
            time_traced=4.0,  # Reduced from 4.0 to match ACContext3
            stroke_width=(0, 5),
            stroke_opacity=(0, 0.8),
            stroke_color=TEAL
        )
        
        voltage_dot_right = GlowDot(radius=0.15, color=TEAL, glow_factor=3.0)
        voltage_dot_right.move_to(origin_right)
        voltage_trail_right = TracingTail(
            voltage_dot_right,
            time_traced=4.0,  # Reduced from 4.0 to match ACContext3
            stroke_width=(0, 5),
            stroke_opacity=(0, 0.8),
            stroke_color=TEAL
        )
        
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
        self.wait(2)  # ⏱️ t = 0:03.00
        # Fade out wires and simultaneously fade in electrons, add trails, and add voltage graphs
        self.play(
            FadeOut(primary_wire_tubes),
            FadeOut(secondary_wire_tubes),
            run_time=1.0
        )  # ⏱️ t = 0:05.00
        
        # Now add and fade in electrons and trails, and add voltage graphs
        self.add(primary_trails)
        self.add(secondary_trails)
        
        # Add updaters now that electrons are in the scene
        primary_electrons.add_updater(update_primary_electrons)
        secondary_electrons.add_updater(update_secondary_electrons)
        
        # Fade in electrons and add voltage graphs simultaneously
        self.play(
            FadeIn(primary_electrons),
            FadeIn(secondary_electrons),
            DrawBorderThenFill(axes_left),
            DrawBorderThenFill(axes_left_labels),
            DrawBorderThenFill(axes_right),
            DrawBorderThenFill(axes_right_labels),
            run_time=1.0
        )  # ⏱️ t = 0:06.00
        
        # Fade in voltage dots
        self.play(
            FadeIn(voltage_dot_left),
            FadeIn(voltage_dot_right),
            run_time=0.5
        )  # ⏱️ t = 0:07.00
        
        # Voltage curve updaters
        def update_voltage_curve_left(mob):
            t_current = transformer_time_tracker.get_value()
            t_elapsed = t_current - voltage_start_time_left
            
            if t_elapsed < 0.01:
                mob.set_points_as_corners([])
                return
            
            if current_mode.get_value() == 0:
                # DC mode: flat line
                if t_elapsed <= time_range:
                    t_end = t_elapsed
                else:
                    t_end = time_range
                    t_start = t_elapsed - time_range
                    voltage_curve_points_left[:] = [
                        pt for pt in voltage_curve_points_left
                        if pt[0] >= axes_left.coords_to_point(t_start % time_range, 0)[0]
                    ]
                
                t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
                V = V_dc  # Constant DC voltage
                x = axes_left.coords_to_point(t_graph, 0)[0]
                y = axes_left.coords_to_point(0, V)[1]
                new_point = [x, y, 0]
                
                origin_point = axes_left.coords_to_point(0, 0)
                if np.linalg.norm(np.array(new_point) - np.array(origin_point)) > 0.01:
                    if len(voltage_curve_points_left) == 0 or \
                       np.linalg.norm(np.array(new_point) - np.array(voltage_curve_points_left[-1])) > 0.01:
                        voltage_curve_points_left.append(new_point)
            else:
                # AC mode: sinusoidal
                if t_elapsed <= time_range:
                    t_end = t_elapsed
                else:
                    t_end = time_range
                    t_start = t_elapsed - time_range
                    voltage_curve_points_left[:] = [
                        pt for pt in voltage_curve_points_left
                        if pt[0] >= axes_left.coords_to_point(t_start % time_range, 0)[0]
                    ]
                
                t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
                # For ideal transformer: voltage V = V_max * sin(ωt), in phase with current
                V = V_max_left * np.sin(omega_transformer * t_current)  # Voltage: V = sin(ωt), in phase with current
                x = axes_left.coords_to_point(t_graph, 0)[0]
                y = axes_left.coords_to_point(0, V)[1]
                new_point = [x, y, 0]
                
                if len(voltage_curve_points_left) == 0 or \
                   np.linalg.norm(np.array(new_point) - np.array(voltage_curve_points_left[-1])) > 0.01:
                    voltage_curve_points_left.append(new_point)
            
            if len(voltage_curve_points_left) > 1:
                mob.set_points_as_corners(voltage_curve_points_left)
            else:
                mob.set_points_as_corners([])
        
        def update_voltage_curve_right(mob):
            t_current = transformer_time_tracker.get_value()
            t_elapsed = t_current - voltage_start_time_right
            
            if t_elapsed < 0.01:
                mob.set_points_as_corners([])
                return
            
            if current_mode.get_value() == 0:
                # DC mode: zero voltage (flat line at 0)
                if t_elapsed <= time_range:
                    t_end = t_elapsed
                else:
                    t_end = time_range
                    t_start = t_elapsed - time_range
                    voltage_curve_points_right[:] = [
                        pt for pt in voltage_curve_points_right
                        if pt[0] >= axes_right.coords_to_point(t_start % time_range, 0)[0]
                    ]
                
                t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
                V = 0.0  # Zero voltage in DC mode
                x = axes_right.coords_to_point(t_graph, 0)[0]
                y = axes_right.coords_to_point(0, V)[1]
                new_point = [x, y, 0]
                
                if len(voltage_curve_points_right) == 0 or \
                   np.linalg.norm(np.array(new_point) - np.array(voltage_curve_points_right[-1])) > 0.01:
                    voltage_curve_points_right.append(new_point)
            else:
                # AC mode: sinusoidal
                if t_elapsed <= time_range:
                    t_end = t_elapsed
                else:
                    t_end = time_range
                    t_start = t_elapsed - time_range
                    voltage_curve_points_right[:] = [
                        pt for pt in voltage_curve_points_right
                        if pt[0] >= axes_right.coords_to_point(t_start % time_range, 0)[0]
                    ]
                
                t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
                # For ideal transformer: voltage V = V_max * sin(ωt), current I = I_max * sin(ωt)
                # Secondary voltage is in phase with primary voltage (both sin), scaled by turns ratio V₂/V₁ = N₂/N₁
                V = V_max_right * np.sin(omega_transformer * t_current)  # Voltage: V = sin(ωt), in phase with primary
                x = axes_right.coords_to_point(t_graph, 0)[0]
                y = axes_right.coords_to_point(0, V)[1]
                new_point = [x, y, 0]
                
                if len(voltage_curve_points_right) == 0 or \
                   np.linalg.norm(np.array(new_point) - np.array(voltage_curve_points_right[-1])) > 0.01:
                    voltage_curve_points_right.append(new_point)
            
            if len(voltage_curve_points_right) > 1:
                mob.set_points_as_corners(voltage_curve_points_right)
            else:
                mob.set_points_as_corners([])
        
        def update_voltage_dot_left(mob, dt):
            t_current = transformer_time_tracker.get_value()
            t_elapsed = t_current - voltage_start_time_left
            t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
            
            if current_mode.get_value() == 0:
                V = V_dc  # DC voltage
            else:
                # For ideal transformer: voltage V = V_max * sin(ωt), current I = I_max * sin(ωt)
                # Primary and secondary voltages are in phase (both sin), scaled by turns ratio
                V = V_max_left * np.sin(omega_transformer * t_current)  # Voltage: V = sin(ωt), in phase with current
            
            x = axes_left.coords_to_point(t_graph, 0)[0]
            y = axes_left.coords_to_point(0, V)[1]
            mob.move_to([x, y, 0])
        
        def update_voltage_dot_right(mob, dt):
            t_current = transformer_time_tracker.get_value()
            t_elapsed = t_current - voltage_start_time_right
            t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
            
            if current_mode.get_value() == 0:
                V = 0.0  # Zero voltage in DC mode
            else:
                # For ideal transformer: voltage V = V_max * sin(ωt), current I = I_max * sin(ωt)
                # Secondary voltage is in phase with primary voltage (both sin), scaled by turns ratio V₂/V₁ = N₂/N₁
                V = V_max_right * np.sin(omega_transformer * t_current)  # Voltage: V = sin(ωt), in phase with current
            
            x = axes_right.coords_to_point(t_graph, 0)[0]
            y = axes_right.coords_to_point(0, V)[1]
            mob.move_to([x, y, 0])
        
        # Add voltage trail updaters
        # self.add(voltage_trail_left)
        # self.add(voltage_trail_right)
        
        # Add updaters
        voltage_curve_left.add_updater(update_voltage_curve_left)
        voltage_curve_right.add_updater(update_voltage_curve_right)
        voltage_dot_left.add_updater(update_voltage_dot_left)
        voltage_dot_right.add_updater(update_voltage_dot_right)
        voltage_trail_left.add_updater(update_voltage_trail_left_opacity)
        voltage_trail_right.add_updater(update_voltage_trail_right_opacity)
        # self.add(voltage_curve_left)
        # self.add(voltage_curve_right)
        self.add(voltage_trail_left)
        self.add(voltage_trail_right)
        
        # Show DC mode for a long time
        self.wait(4.0)  # ⏱️ t = 0:07.50
        
        # Transition to AC: HazeAround the primary coil
        primary_coil_group = Group(primary_coil_segments, primary_wire_tubes, primary_electrons)
        self.play(HazeAround(primary_coil_group, run_time=1.0))  # ⏱️ t = 0:11.50
        
        # Before switching to AC mode, find current electron positions and set them as base positions
        # This prevents electrons from jumping when transitioning from DC to AC
        buffer_zone = 0.05
        t_min = buffer_zone
        t_max = 1.0 - buffer_zone
        
        # Find current positions for primary electrons
        for i, electron in enumerate(primary_electrons):
            current_pos = electron.get_center()
            # Find closest t value on path to current position
            best_t = primary_electron_positions[i]['t']
            min_dist = float('inf')
            for test_t in np.linspace(t_min, t_max, 300):  # More samples for better accuracy
                test_pos = get_spiral_point(test_t, 'left')
                dist = np.linalg.norm(test_pos - current_pos)
                if dist < min_dist:
                    min_dist = dist
                    best_t = test_t
            # Update base position to current position (don't clip, use exact found value)
            primary_electron_positions[i]['t'] = best_t
            # Update electron position to match the found t value to prevent jumping
            electron.move_to(get_spiral_point(primary_electron_positions[i]['t'], 'left'))
        
        # Find current positions for secondary electrons
        for i, electron in enumerate(secondary_electrons):
            current_pos = electron.get_center()
            # Find closest t value on path to current position
            best_t = secondary_electron_positions[i]['t']
            min_dist = float('inf')
            for test_t in np.linspace(t_min, t_max, 300):  # More samples for better accuracy
                test_pos = get_spiral_point(test_t, 'right')
                dist = np.linalg.norm(test_pos - current_pos)
                if dist < min_dist:
                    min_dist = dist
                    best_t = test_t
            # Update base position to current position (don't clip, use exact found value)
            secondary_electron_positions[i]['t'] = best_t
            # Update electron position to match the found t value to prevent jumping
            electron.move_to(get_spiral_point(secondary_electron_positions[i]['t'], 'right'))
        
        # Set redistribution flags to True BEFORE switching to AC mode
        # This ensures electrons start from their current positions without jumping
        update_primary_electrons_AC._redistributed = True
        update_secondary_electrons._redistributed = True
        
        # Switch to AC mode
        current_mode.set_value(1)
        
        # Continue showing AC mode
        self.wait(16.0)  # ⏱️ t = 0:12.50
        
        # Fade out everything
        primary_electrons.clear_updaters()
        secondary_electrons.clear_updaters()
        voltage_curve_left.clear_updaters()
        voltage_dot_left.clear_updaters()
        voltage_curve_right.clear_updaters()
        voltage_dot_right.clear_updaters()
        
        self.wait(0.1)  # ⏱️ t = 0:28.50
        
        changing_geometry_objects = [
            voltage_curve_left,
            voltage_trail_left,
            voltage_curve_right,
            voltage_trail_right,
            primary_trails,
            secondary_trails
        ]
        
        for obj in changing_geometry_objects:
            try:
                self.remove(obj)
            except:
                pass
        
        remaining_mobjects = list(self.mobjects)
        if remaining_mobjects:
            self.play(*[FadeOut(mob) for mob in remaining_mobjects], run_time=2.0)  # ⏱️ t = 0:28.60
        
        self.wait(1.0)  # ⏱️ t = 0:30.60
        
        # === PART 2: HORIZONTAL LINE AND TWO SCALED-DOWN DIAGRAMS ===
        # Draw horizontal line through center
        divider_line = Line(
            start=np.array([-7, 0, 0]),
            end=np.array([7, 0, 0]),
            color=WHITE,
            stroke_width=2
        )
        divider_line.fix_in_frame()
        self.play(DrawBorderThenFill(divider_line), run_time=1.0)  # ⏱️ t = 0:31.60
        self.wait(0.5)  # ⏱️ t = 0:32.60
        
        # Scale factor for the transformer diagrams (coils and core) - slightly larger
        scale_factor = 0.75
        
        # === UPPER DIAGRAM (DC MODE) ===
        # Create transformer for upper diagram (scaled down, positioned in upper half)
        upper_transformer_center = np.array([-1, 2.0, 0])  # Shifted left by 1, down by 0.5
        upper_frame_size = frame_size * scale_factor
        upper_frame_thickness = frame_thickness * scale_factor
        upper_frame_depth = frame_depth * scale_factor
        
        # Upper iron core
        upper_left_bar = Prism(
            width=upper_frame_thickness,
            height=upper_frame_size,
            depth=upper_frame_depth,
            color=iron_core_color
        )
        upper_left_bar.move_to(upper_transformer_center + LEFT * (upper_frame_size/2 - upper_frame_thickness/2))
        upper_left_bar.set_opacity(1.0)
        
        upper_right_bar = Prism(
            width=upper_frame_thickness,
            height=upper_frame_size,
            depth=upper_frame_depth,
            color=iron_core_color
        )
        upper_right_bar.move_to(upper_transformer_center + RIGHT * (upper_frame_size/2 - upper_frame_thickness/2))
        upper_right_bar.set_opacity(1.0)
        
        upper_top_bar = Prism(
            width=upper_frame_size - 2*upper_frame_thickness,
            height=upper_frame_thickness,
            depth=upper_frame_depth,
            color=iron_core_color
        )
        upper_top_bar.move_to(upper_transformer_center + UP * (upper_frame_size/2 - upper_frame_thickness/2))
        upper_top_bar.set_opacity(1.0)
        
        upper_bottom_bar = Prism(
            width=upper_frame_size - 2*upper_frame_thickness,
            height=upper_frame_thickness,
            depth=upper_frame_depth,
            color=iron_core_color
        )
        upper_bottom_bar.move_to(upper_transformer_center + DOWN * (upper_frame_size/2 - upper_frame_thickness/2))
        upper_bottom_bar.set_opacity(1.0)
        
        upper_iron_core = Group(upper_left_bar, upper_right_bar, upper_top_bar, upper_bottom_bar)
        upper_iron_core.set_shading(reflectiveness=0.2, gloss=0.1, shadow=0.2)
        upper_iron_core.set_opacity(1.0)
        
        # Upper mesh (simplified - just create empty group for now)
        upper_core_mesh = Group()
        
        # Upper coils
        upper_coil_winding_height = upper_frame_size * 0.3
        upper_coil_winding_start_y = upper_transformer_center[1] - upper_coil_winding_height/2
        upper_wire_tube_radius = wire_tube_radius * scale_factor
        
        # Function to get point along spiral path (matches main transformer structure)
        # The path goes from t=0.0 to t=1.0:
        #   t=0.00-0.05: Bottom extension end → Coil bottom (extension wire from end to coil)
        #   t=0.05-0.95: Coil bottom → Coil top (spiral through coil)
        #   t=0.95-1.00: Coil top → Top extension end (extension wire from coil to end)
        def get_upper_spiral_point(t, side='left'):
            if side == 'left':
                pillar_x = upper_transformer_center[0] - upper_frame_size/2 + upper_frame_thickness/2
            else:
                pillar_x = upper_transformer_center[0] + upper_frame_size/2 - upper_frame_thickness/2
            
            z_center = upper_transformer_center[2]
            spiral_radius = (upper_frame_thickness/2 + upper_wire_tube_radius) * 1.4
            extension_length = 0.75 * scale_factor
            y_bottom = upper_coil_winding_start_y
            y_top = upper_coil_winding_start_y + upper_coil_winding_height
            
            # Calculate coil bottom and top positions
            angle_offset = PI if side == 'left' else 0
            num_turns = num_coil_turns_left if side == 'left' else num_coil_turns_right
            
            # Coil bottom (spiral t=0.0)
            bottom_spiral_start = np.array([
                pillar_x + spiral_radius * np.cos(angle_offset),
                y_bottom,
                z_center + spiral_radius * np.sin(angle_offset)
            ])
            
            # Coil top (spiral t=1.0)
            top_angle = angle_offset + num_turns * 2 * PI
            top_spiral_end = np.array([
                pillar_x + spiral_radius * np.cos(top_angle),
                y_top,
                z_center + spiral_radius * np.sin(top_angle)
            ])
            
            extension_dir_bottom = LEFT.copy() if side == 'left' else RIGHT.copy()
            extension_dir_top = LEFT.copy() if side == 'left' else RIGHT.copy()
            
            # Bottom extension end (where extension wire ends, away from coil)
            bottom_extension_end = bottom_spiral_start + extension_dir_bottom * extension_length
            # Top extension end (where extension wire ends, away from coil)
            top_extension_end = top_spiral_end + extension_dir_top * extension_length
            
            # Segment 1: Bottom extension end → Coil bottom (t=0.00-0.05)
            if t < 0.05:
                t_local = t / 0.05  # 0.0 to 1.0 within this segment
                # Go from extension end (away from coil) to coil bottom (at coil)
                return bottom_extension_end + (bottom_spiral_start - bottom_extension_end) * t_local
            
            # Segment 2: Coil bottom → Coil top (t=0.05-0.95)
            elif t < 0.95:
                t_local = (t - 0.05) / 0.9  # 0.0 to 1.0 within this segment
                # Map to spiral from 0.0 (coil bottom) to 1.0 (coil top)
                spiral_t = t_local  # 0.0 to 1.0
                y = y_bottom + spiral_t * (y_top - y_bottom)
                angle = angle_offset + num_turns * 2 * PI * spiral_t
                x = pillar_x + spiral_radius * np.cos(angle)
                z = z_center + spiral_radius * np.sin(angle)
                return np.array([x, y, z])
            
            # Segment 3: Coil top → Top extension end (t=0.95-1.00)
            else:
                t_local = (t - 0.95) / 0.05  # 0.0 to 1.0 within this segment
                # Go from coil top (at coil) to extension end (away from coil)
                return top_spiral_end + (top_extension_end - top_spiral_end) * t_local
        
        # Upper electrons (DC mode - steady flow)
        upper_primary_electrons = Group()
        upper_secondary_electrons = Group()
        upper_primary_electron_positions = []
        upper_secondary_electron_positions = []
        upper_primary_trails = Group()
        upper_secondary_trails = Group()
        
        upper_buffer_zone = 0.001  # Minimal buffer to allow full path coverage (matches main transformer)
        upper_t_min = upper_buffer_zone
        upper_t_max = 1.0 - upper_buffer_zone
        
        for i in range(num_electrons):
            if num_electrons > 1:
                t = upper_t_min + (i / (num_electrons - 1)) * (upper_t_max - upper_t_min)
            else:
                t = 0.5
            
            # Primary coil electron
            electron = GlowDot(radius=electron_radius * scale_factor, color=electron_color, glow_factor=5.0)
            electron.move_to(get_upper_spiral_point(t, 'left'))
            electron.apply_depth_test()
            upper_primary_electrons.add(electron)
            upper_primary_electron_positions.append({'t': t})
            
            trail = TracingTail(
                electron,
                time_traced=4.0,
                stroke_width=(0, 6),
                stroke_opacity=(0, 1),
                stroke_color=electron_color
            )
            trail.apply_depth_test()
            upper_primary_trails.add(trail)
            
            # Secondary coil electron (stationary in DC mode)
            electron = GlowDot(radius=electron_radius * scale_factor, color=electron_color, glow_factor=5.0)
            electron.move_to(get_upper_spiral_point(t, 'right'))
            electron.apply_depth_test()
            upper_secondary_electrons.add(electron)
            upper_secondary_electron_positions.append({'t': t})
            
            trail = TracingTail(
                electron,
                time_traced=4.0,
                stroke_width=(0, 6),
                stroke_opacity=(0, 1),
                stroke_color=electron_color
            )
            trail.apply_depth_test()
            upper_secondary_trails.add(trail)
        
        # Upper time tracker (separate for DC)
        upper_time_tracker = ValueTracker(0)
        upper_dc_speed = dc_speed
        
        # Upper DC updater for primary coil
        def update_upper_primary_DC(mob, dt):
            upper_time_tracker.increment_value(dt)
            t = upper_time_tracker.get_value()
            
            for i, electron in enumerate(mob):
                pos_info = upper_primary_electron_positions[i]
                t_base = pos_info['t']
                t_current = (t_base + upper_dc_speed * t) % 1.0
                if t_current < upper_t_min:
                    t_current = upper_t_min + (t_current % upper_t_min)
                elif t_current > upper_t_max:
                    t_current = upper_t_max - ((1.0 - t_current) % (1.0 - upper_t_max))
                t_current = np.clip(t_current, upper_t_min, upper_t_max)
                
                new_pos = get_upper_spiral_point(t_current, 'left')
                electron.move_to(new_pos)
        
        # Upper secondary: no motion in DC mode
        def update_upper_secondary_DC(mob, dt):
            pass  # No motion
        
        upper_primary_electrons.add_updater(update_upper_primary_DC)
        upper_secondary_electrons.add_updater(update_upper_secondary_DC)
        
        # Create dark squares to cover gaps between coil ends
        gap_color = '#111111'
        gap_depth = 0.3  # Thickness in z-direction (in front of coil)
        gap_width = 0.4  # Width to cover the extension area
        extension_length_scaled = 0.75 * scale_factor
        
        # Upper left coil gap (between bottom and top extensions)
        upper_left_pillar_x = upper_transformer_center[0] - upper_frame_size/2 + upper_frame_thickness/2
        upper_left_gap_center = np.array([
            upper_left_pillar_x - extension_length_scaled - gap_width/2 -0.3,  # Left of extension
            upper_transformer_center[1],  # Center vertically
            upper_transformer_center[2] + gap_depth/2 + 0.1  # In front of coil
        ])
        upper_left_gap_cover = Prism(
            width=gap_width,
            height=(coil_winding_height + 0.3) * scale_factor,  # Match relative size of main transformer
            depth=gap_depth,
            color=gap_color
        )
        upper_left_gap_cover.move_to(upper_left_gap_center).shift(0.1*DOWN)
        upper_left_gap_cover.set_opacity(1.0)
        upper_left_gap_cover.set_shading(reflectiveness=0.0, gloss=0.0, shadow=0.0)  # No shine
        
        # Upper right coil gap (between bottom and top extensions)
        upper_right_pillar_x = upper_transformer_center[0] + upper_frame_size/2 - upper_frame_thickness/2
        upper_right_gap_center = np.array([
            upper_right_pillar_x + extension_length_scaled + gap_width/2 +0.3,  # Right of extension
            upper_transformer_center[1],  # Center vertically
            upper_transformer_center[2] + gap_depth/2 + 0.1  # In front of coil
        ])
        upper_right_gap_cover = Prism(
            width=gap_width,
            height=(coil_winding_height + 0.3) * scale_factor,  # Match relative size of main transformer
            depth=gap_depth,
            color=gap_color
        )
        upper_right_gap_cover.move_to(upper_right_gap_center)
        upper_right_gap_cover.set_opacity(1.0)
        upper_right_gap_cover.set_shading(reflectiveness=0.0, gloss=0.0, shadow=0.0)  # No shine
        
        # Upper voltage graphs (slightly smaller)
        upper_graph_left_center = np.array([-5, 2.0, 0])  # Shifted down by 0.5
        upper_graph_right_center = np.array([3, 2.0, 0])  # Shifted left by 2, down by 0.5
        upper_graph_width = graph_width * 0.85  # Slightly smaller (85% of original)
        upper_graph_height = graph_height * 0.85  # Slightly smaller (85% of original)
        
        upper_axes_left = Axes(
            x_range=[0, time_range, 1],
            y_range=[-1.5, 1.5, 0.5],
            width=upper_graph_width,
            height=upper_graph_height,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        upper_axes_left.move_to(upper_graph_left_center)
        upper_axes_left_labels = VGroup(
            Tex("t", font_size=20, color=WHITE).set_color(PURPLE_A).next_to(upper_axes_left.x_axis.get_end(), DOWN, buff=0.15),
            Tex("V", font_size=20, color=WHITE).set_color(TEAL).next_to(upper_axes_left.y_axis.get_end(), LEFT, buff=0.15)
        )
        
        upper_axes_right = Axes(
            x_range=[0, time_range, 1],
            y_range=[-1.5, 1.5, 0.5],
            width=upper_graph_width,
            height=upper_graph_height,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        upper_axes_right.move_to(upper_graph_right_center)
        upper_axes_right_labels = VGroup(
            Tex("t", font_size=20, color=WHITE).set_color(PURPLE_A).next_to(upper_axes_right.x_axis.get_end(), DOWN, buff=0.15),
            Tex("V", font_size=20, color=WHITE).set_color(TEAL).next_to(upper_axes_right.y_axis.get_end(), LEFT, buff=0.15)
        )
        
        # Upper voltage curves and dots (DC mode)
        upper_voltage_curve_left = VMobject()
        upper_voltage_curve_left.set_stroke(TEAL, width=3)
        upper_voltage_curve_points_left = []
        upper_voltage_start_time_left = upper_time_tracker.get_value()
        
        upper_voltage_curve_right = VMobject()
        upper_voltage_curve_right.set_stroke(TEAL, width=3)
        upper_voltage_curve_points_right = []
        upper_voltage_start_time_right = upper_time_tracker.get_value()
        
        upper_origin_left = upper_axes_left.coords_to_point(0, 0)
        upper_origin_right = upper_axes_right.coords_to_point(0, 0)
        
        upper_voltage_dot_left = GlowDot(radius=0.12, color=TEAL, glow_factor=3.0)
        upper_voltage_dot_left.move_to(upper_origin_left)
        upper_voltage_trail_left = TracingTail(
            upper_voltage_dot_left,
            time_traced=4.0,  # Match ACContext3
            stroke_width=(0, 5),
            stroke_opacity=(0, 0.8),
            stroke_color=TEAL
        )
        
        upper_voltage_dot_right = GlowDot(radius=0.12, color=TEAL, glow_factor=3.0)
        upper_voltage_dot_right.move_to(upper_origin_right)
        upper_voltage_trail_right = TracingTail(
            upper_voltage_dot_right,
            time_traced=4.0,  # Match ACContext3
            stroke_width=(0, 5),
            stroke_opacity=(0, 0.8),
            stroke_color=TEAL
        )
        
        # Track previous x positions to detect wrap-around for upper graphs
        previous_x_upper_left = [upper_axes_left.coords_to_point(0, 0)[0]]
        previous_x_upper_right = [upper_axes_right.coords_to_point(0, 0)[0]]
        
        # Updaters to hide trail when dot wraps around (upper graphs)
        def update_upper_voltage_trail_left_opacity(mob, dt):
            current_x = upper_voltage_dot_left.get_center()[0]
            prev_x = previous_x_upper_left[0]
            
            # Detect wrap-around: x position jumps backward significantly
            # (more than half the graph width indicates wrap-around)
            x_jump = prev_x - current_x
            if x_jump > upper_graph_width / 2:
                # Wrap-around detected: clear the trail by clearing traced points
                if hasattr(mob, 'traced_points'):
                    mob.traced_points.clear()
                    mob.clear_points()  # Clear the visual path
            # Note: Trail will automatically rebuild as dot moves forward
            
            previous_x_upper_left[0] = current_x
        
        def update_upper_voltage_trail_right_opacity(mob, dt):
            current_x = upper_voltage_dot_right.get_center()[0]
            prev_x = previous_x_upper_right[0]
            
            # Detect wrap-around: x position jumps backward significantly
            # (more than half the graph width indicates wrap-around)
            x_jump = prev_x - current_x
            if x_jump > upper_graph_width / 2:
                # Wrap-around detected: clear the trail by clearing traced points
                if hasattr(mob, 'traced_points'):
                    mob.traced_points.clear()
                    mob.clear_points()  # Clear the visual path
            # Note: Trail will automatically rebuild as dot moves forward
            
            previous_x_upper_right[0] = current_x
        
        # Upper voltage updaters (DC mode)
        def update_upper_voltage_curve_left(mob):
            t_current = upper_time_tracker.get_value()
            t_elapsed = t_current - upper_voltage_start_time_left
            
            if t_elapsed < 0.01:
                mob.set_points_as_corners([])
                return
            
            if t_elapsed <= time_range:
                t_end = t_elapsed
            else:
                t_end = time_range
                t_start = t_elapsed - time_range
                upper_voltage_curve_points_left[:] = [
                    pt for pt in upper_voltage_curve_points_left
                    if pt[0] >= upper_axes_left.coords_to_point(t_start % time_range, 0)[0]
                ]
            
            t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
            V = V_dc  # Constant DC voltage
            x = upper_axes_left.coords_to_point(t_graph, 0)[0]
            y = upper_axes_left.coords_to_point(0, V)[1]
            new_point = [x, y, 0]
            
            origin_point = upper_axes_left.coords_to_point(0, 0)
            if np.linalg.norm(np.array(new_point) - np.array(origin_point)) > 0.01:
                if len(upper_voltage_curve_points_left) == 0 or \
                   np.linalg.norm(np.array(new_point) - np.array(upper_voltage_curve_points_left[-1])) > 0.01:
                    upper_voltage_curve_points_left.append(new_point)
            
            if len(upper_voltage_curve_points_left) > 1:
                mob.set_points_as_corners(upper_voltage_curve_points_left)
            else:
                mob.set_points_as_corners([])
        
        def update_upper_voltage_curve_right(mob):
            t_current = upper_time_tracker.get_value()
            t_elapsed = t_current - upper_voltage_start_time_right
            
            if t_elapsed < 0.01:
                mob.set_points_as_corners([])
                return
            
            if t_elapsed <= time_range:
                t_end = t_elapsed
            else:
                t_end = time_range
                t_start = t_elapsed - time_range
                upper_voltage_curve_points_right[:] = [
                    pt for pt in upper_voltage_curve_points_right
                    if pt[0] >= upper_axes_right.coords_to_point(t_start % time_range, 0)[0]
                ]
            
            t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
            V = 0.0  # Zero voltage in DC mode
            x = upper_axes_right.coords_to_point(t_graph, 0)[0]
            y = upper_axes_right.coords_to_point(0, V)[1]
            new_point = [x, y, 0]
            
            if len(upper_voltage_curve_points_right) == 0 or \
               np.linalg.norm(np.array(new_point) - np.array(upper_voltage_curve_points_right[-1])) > 0.01:
                upper_voltage_curve_points_right.append(new_point)
            
            if len(upper_voltage_curve_points_right) > 1:
                mob.set_points_as_corners(upper_voltage_curve_points_right)
            else:
                mob.set_points_as_corners([])
        
        def update_upper_voltage_dot_left(mob, dt):
            t_current = upper_time_tracker.get_value()
            t_elapsed = t_current - upper_voltage_start_time_left
            t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
            V = V_dc
            x = upper_axes_left.coords_to_point(t_graph, 0)[0]
            y = upper_axes_left.coords_to_point(0, V)[1]
            mob.move_to([x, y, 0])
        
        def update_upper_voltage_dot_right(mob, dt):
            t_current = upper_time_tracker.get_value()
            t_elapsed = t_current - upper_voltage_start_time_right
            t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
            V = 0.0
            x = upper_axes_right.coords_to_point(t_graph, 0)[0]
            y = upper_axes_right.coords_to_point(0, V)[1]
            mob.move_to([x, y, 0])
        
        # === LOWER DIAGRAM (AC MODE) ===
        # Create transformer for lower diagram (scaled down, positioned in lower half)
        lower_transformer_center = np.array([-1, -2.0, 0])  # Shifted left by 1, up by 0.5
        
        # Lower iron core (same structure as upper)
        lower_left_bar = Prism(
            width=upper_frame_thickness,
            height=upper_frame_size,
            depth=upper_frame_depth,
            color=iron_core_color
        )
        lower_left_bar.move_to(lower_transformer_center + LEFT * (upper_frame_size/2 - upper_frame_thickness/2))
        lower_left_bar.set_opacity(1.0)
        
        lower_right_bar = Prism(
            width=upper_frame_thickness,
            height=upper_frame_size,
            depth=upper_frame_depth,
            color=iron_core_color
        )
        lower_right_bar.move_to(lower_transformer_center + RIGHT * (upper_frame_size/2 - upper_frame_thickness/2))
        lower_right_bar.set_opacity(1.0)
        
        lower_top_bar = Prism(
            width=upper_frame_size - 2*upper_frame_thickness,
            height=upper_frame_thickness,
            depth=upper_frame_depth,
            color=iron_core_color
        )
        lower_top_bar.move_to(lower_transformer_center + UP * (upper_frame_size/2 - upper_frame_thickness/2))
        lower_top_bar.set_opacity(1.0)
        
        lower_bottom_bar = Prism(
            width=upper_frame_size - 2*upper_frame_thickness,
            height=upper_frame_thickness,
            depth=upper_frame_depth,
            color=iron_core_color
        )
        lower_bottom_bar.move_to(lower_transformer_center + DOWN * (upper_frame_size/2 - upper_frame_thickness/2))
        lower_bottom_bar.set_opacity(1.0)
        
        lower_iron_core = Group(lower_left_bar, lower_right_bar, lower_top_bar, lower_bottom_bar)
        lower_iron_core.set_shading(reflectiveness=0.2, gloss=0.1, shadow=0.2)
        lower_iron_core.set_opacity(1.0)
        
        lower_core_mesh = Group()
        
        # Lower coils
        lower_coil_winding_height = upper_coil_winding_height
        lower_coil_winding_start_y = lower_transformer_center[1] - lower_coil_winding_height/2
        
        # Function to get point along spiral path (matches main transformer structure)
        # The path goes from t=0.0 to t=1.0:
        #   t=0.00-0.05: Bottom extension end → Coil bottom (extension wire from end to coil)
        #   t=0.05-0.95: Coil bottom → Coil top (spiral through coil)
        #   t=0.95-1.00: Coil top → Top extension end (extension wire from coil to end)
        def get_lower_spiral_point(t, side='left'):
            if side == 'left':
                pillar_x = lower_transformer_center[0] - upper_frame_size/2 + upper_frame_thickness/2
            else:
                pillar_x = lower_transformer_center[0] + upper_frame_size/2 - upper_frame_thickness/2
            
            z_center = lower_transformer_center[2]
            spiral_radius = (upper_frame_thickness/2 + upper_wire_tube_radius) * 1.4
            extension_length = 0.75 * scale_factor
            y_bottom = lower_coil_winding_start_y
            y_top = lower_coil_winding_start_y + lower_coil_winding_height
            
            # Calculate coil bottom and top positions
            angle_offset = PI if side == 'left' else 0
            num_turns = num_coil_turns_left if side == 'left' else num_coil_turns_right
            
            # Coil bottom (spiral t=0.0)
            bottom_spiral_start = np.array([
                pillar_x + spiral_radius * np.cos(angle_offset),
                y_bottom,
                z_center + spiral_radius * np.sin(angle_offset)
            ])
            
            # Coil top (spiral t=1.0)
            top_angle = angle_offset + num_turns * 2 * PI
            top_spiral_end = np.array([
                pillar_x + spiral_radius * np.cos(top_angle),
                y_top,
                z_center + spiral_radius * np.sin(top_angle)
            ])
            
            extension_dir_bottom = LEFT.copy() if side == 'left' else RIGHT.copy()
            extension_dir_top = LEFT.copy() if side == 'left' else RIGHT.copy()
            
            # Bottom extension end (where extension wire ends, away from coil)
            bottom_extension_end = bottom_spiral_start + extension_dir_bottom * extension_length
            # Top extension end (where extension wire ends, away from coil)
            top_extension_end = top_spiral_end + extension_dir_top * extension_length
            
            # Segment 1: Bottom extension end → Coil bottom (t=0.00-0.05)
            if t < 0.05:
                t_local = t / 0.05  # 0.0 to 1.0 within this segment
                # Go from extension end (away from coil) to coil bottom (at coil)
                return bottom_extension_end + (bottom_spiral_start - bottom_extension_end) * t_local
            
            # Segment 2: Coil bottom → Coil top (t=0.05-0.95)
            elif t < 0.95:
                t_local = (t - 0.05) / 0.9  # 0.0 to 1.0 within this segment
                # Map to spiral from 0.0 (coil bottom) to 1.0 (coil top)
                spiral_t = t_local  # 0.0 to 1.0
                y = y_bottom + spiral_t * (y_top - y_bottom)
                angle = angle_offset + num_turns * 2 * PI * spiral_t
                x = pillar_x + spiral_radius * np.cos(angle)
                z = z_center + spiral_radius * np.sin(angle)
                return np.array([x, y, z])
            
            # Segment 3: Coil top → Top extension end (t=0.95-1.00)
            else:
                t_local = (t - 0.95) / 0.05  # 0.0 to 1.0 within this segment
                # Go from coil top (at coil) to extension end (away from coil)
                return top_spiral_end + (top_extension_end - top_spiral_end) * t_local
        
        # Lower electrons (AC mode)
        lower_primary_electrons = Group()
        lower_secondary_electrons = Group()
        lower_primary_electron_positions = []
        lower_secondary_electron_positions = []
        lower_primary_trails = Group()
        lower_secondary_trails = Group()
        
        for i in range(num_electrons):
            if num_electrons > 1:
                t = upper_t_min + (i / (num_electrons - 1)) * (upper_t_max - upper_t_min)
            else:
                t = 0.5
            
            # Primary coil electron
            electron = GlowDot(radius=electron_radius * scale_factor, color=electron_color, glow_factor=5.0)
            electron.move_to(get_lower_spiral_point(t, 'left'))
            electron.apply_depth_test()
            lower_primary_electrons.add(electron)
            lower_primary_electron_positions.append({'t': t})
            
            trail = TracingTail(
                electron,
                time_traced=4.0,
                stroke_width=(0, 6),
                stroke_opacity=(0, 1),
                stroke_color=electron_color
            )
            trail.apply_depth_test()
            lower_primary_trails.add(trail)
            
            # Secondary coil electron
            electron = GlowDot(radius=electron_radius * scale_factor, color=electron_color, glow_factor=5.0)
            electron.move_to(get_lower_spiral_point(t, 'right'))
            electron.apply_depth_test()
            lower_secondary_electrons.add(electron)
            lower_secondary_electron_positions.append({'t': t})
            
            trail = TracingTail(
                electron,
                time_traced=4.0,
                stroke_width=(0, 6),
                stroke_opacity=(0, 1),
                stroke_color=electron_color
            )
            trail.apply_depth_test()
            lower_secondary_trails.add(trail)
        
        # Lower time tracker (AC mode)
        lower_time_tracker = ValueTracker(0)
        
        # Lower AC updaters
        def update_lower_primary_AC(mob, dt):
            lower_time_tracker.increment_value(dt)
            t = lower_time_tracker.get_value()
            # For ideal transformer: voltage V = A sin(ωt), charge Q = -A/ω cos(ωt)
            # Electron position represents charge, so use -cos(ωt)
            charge_phase = -np.cos(omega_transformer * t)  # Charge: Q = -A/ω cos(ωt)
            oscillation_amplitude = 0.03
            
            for i, electron in enumerate(mob):
                pos_info = lower_primary_electron_positions[i]
                t_base = pos_info['t']
                t_offset = oscillation_amplitude * charge_phase
                t_current = t_base + t_offset
                t_current = np.clip(t_current, upper_t_min, upper_t_max)
                
                new_pos = get_lower_spiral_point(t_current, 'left')
                electron.move_to(new_pos)
        
        def update_lower_secondary_AC(mob, dt):
            t = lower_time_tracker.get_value()
            # For ideal transformer: voltage V = A sin(ωt), charge Q = (N1/N2) * (-A/ω) cos(ωt) for secondary
            # Electron position represents charge, so use -cos(ωt) with amplitude scaled by (N1/N2)
            charge_phase = -np.cos(omega_transformer * t)  # Charge: Q = -A/ω cos(ωt)
            turns_ratio = num_coil_turns_left / num_coil_turns_right  # N1/N2
            oscillation_amplitude = 0.03 * turns_ratio *0.5  # Amplitude scaled by turns ratio
            
            for i, electron in enumerate(mob):
                pos_info = lower_secondary_electron_positions[i]
                t_base = pos_info['t']
                t_offset = oscillation_amplitude * charge_phase
                t_current = t_base + t_offset
                t_current = np.clip(t_current, upper_t_min, upper_t_max)
                
                new_pos = get_lower_spiral_point(t_current, 'right')
                electron.move_to(new_pos)
        
        lower_primary_electrons.add_updater(update_lower_primary_AC)
        lower_secondary_electrons.add_updater(update_lower_secondary_AC)
        
        # Lower left coil gap (between bottom and top extensions)
        lower_left_pillar_x = lower_transformer_center[0] - upper_frame_size/2 + upper_frame_thickness/2
        lower_left_gap_center = np.array([
            lower_left_pillar_x - extension_length_scaled - gap_width/2 -0.3,  # Left of extension
            lower_transformer_center[1],  # Center vertically
            lower_transformer_center[2] + gap_depth/2 + 0.1  # In front of coil
        ])
        lower_left_gap_cover = Prism(
            width=gap_width,
            height=(coil_winding_height + 0.3) * scale_factor,  # Match relative size of main transformer
            depth=gap_depth,
            color=gap_color
        )
        lower_left_gap_cover.move_to(lower_left_gap_center)
        lower_left_gap_cover.set_opacity(1.0)
        lower_left_gap_cover.set_shading(reflectiveness=0.0, gloss=0.0, shadow=0.0)  # No shine
        
        # Lower right coil gap (between bottom and top extensions)
        lower_right_pillar_x = lower_transformer_center[0] + upper_frame_size/2 - upper_frame_thickness/2
        lower_right_gap_center = np.array([
            lower_right_pillar_x + extension_length_scaled + gap_width/2 +0.3,  # Right of extension
            lower_transformer_center[1],  # Center vertically
            lower_transformer_center[2] + gap_depth/2 + 0.1  # In front of coil
        ])
        lower_right_gap_cover = Prism(
            width=gap_width,
            height=(coil_winding_height + 0.3) * scale_factor,  # Match relative size of main transformer
            depth=gap_depth,
            color=gap_color
        )
        lower_right_gap_cover.move_to(lower_right_gap_center)
        lower_right_gap_cover.set_opacity(1.0)
        lower_right_gap_cover.set_shading(reflectiveness=0.0, gloss=0.0, shadow=0.0)  # No shine
        
        # Lower voltage graphs (slightly smaller)
        lower_graph_left_center = np.array([-5, -2.0, 0])  # Shifted up by 0.5
        lower_graph_right_center = np.array([3, -2.0, 0])  # Shifted left by 2, up by 0.5
        
        lower_axes_left = Axes(
            x_range=[0, time_range, 1],
            y_range=[-1.5, 1.5, 0.5],
            width=upper_graph_width,  # Use same smaller size
            height=upper_graph_height,  # Use same smaller size
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        lower_axes_left.move_to(lower_graph_left_center)
        lower_axes_left_labels = VGroup(
            Tex("t", font_size=20, color=WHITE).set_color(PURPLE_A).next_to(lower_axes_left.x_axis.get_end(), DOWN, buff=0.15),
            Tex("V", font_size=20, color=WHITE).set_color(TEAL).next_to(lower_axes_left.y_axis.get_end(), LEFT, buff=0.15)
        )
        
        lower_axes_right = Axes(
            x_range=[0, time_range, 1],
            y_range=[-1.5, 1.5, 0.5],
            width=upper_graph_width,  # Use same smaller size
            height=upper_graph_height,  # Use same smaller size
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        lower_axes_right.move_to(lower_graph_right_center)
        lower_axes_right_labels = VGroup(
            Tex("t", font_size=20, color=WHITE).set_color(PURPLE_A).next_to(lower_axes_right.x_axis.get_end(), DOWN, buff=0.15),
            Tex("V", font_size=20, color=WHITE).set_color(TEAL).next_to(lower_axes_right.y_axis.get_end(), LEFT, buff=0.15)
        )
        
        # Lower voltage curves and dots (AC mode)
        lower_voltage_curve_left = VMobject()
        lower_voltage_curve_left.set_stroke(TEAL, width=3)
        lower_voltage_curve_points_left = []
        lower_voltage_start_time_left = lower_time_tracker.get_value()
        
        lower_voltage_curve_right = VMobject()
        lower_voltage_curve_right.set_stroke(TEAL, width=3)
        lower_voltage_curve_points_right = []
        lower_voltage_start_time_right = lower_time_tracker.get_value()
        
        lower_origin_left = lower_axes_left.coords_to_point(0, 0)
        lower_origin_right = lower_axes_right.coords_to_point(0, 0)
        
        lower_voltage_dot_left = GlowDot(radius=0.12, color=TEAL, glow_factor=3.0)
        lower_voltage_dot_left.move_to(lower_origin_left)
        lower_voltage_trail_left = TracingTail(
            lower_voltage_dot_left,
            time_traced=4.0,  # Match ACContext3
            stroke_width=(0, 5),
            stroke_opacity=(0, 0.8),
            stroke_color=TEAL
        )
        
        lower_voltage_dot_right = GlowDot(radius=0.12, color=TEAL, glow_factor=3.0)
        lower_voltage_dot_right.move_to(lower_origin_right)
        lower_voltage_trail_right = TracingTail(
            lower_voltage_dot_right,
            time_traced=4.0,  # Match ACContext3
            stroke_width=(0, 5),
            stroke_opacity=(0, 0.8),
            stroke_color=TEAL
        )
        
        # Track previous x positions to detect wrap-around for lower graphs
        previous_x_lower_left = [lower_axes_left.coords_to_point(0, 0)[0]]
        previous_x_lower_right = [lower_axes_right.coords_to_point(0, 0)[0]]
        
        # Updaters to hide trail when dot wraps around (lower graphs)
        def update_lower_voltage_trail_left_opacity(mob, dt):
            current_x = lower_voltage_dot_left.get_center()[0]
            prev_x = previous_x_lower_left[0]
            
            # Detect wrap-around: x position jumps backward significantly
            # (more than half the graph width indicates wrap-around)
            x_jump = prev_x - current_x
            if x_jump > upper_graph_width / 2:  # Use upper_graph_width since lower graphs use same size
                # Wrap-around detected: clear the trail by clearing traced points
                if hasattr(mob, 'traced_points'):
                    mob.traced_points.clear()
                    mob.clear_points()  # Clear the visual path
            # Note: Trail will automatically rebuild as dot moves forward
            
            previous_x_lower_left[0] = current_x
        
        def update_lower_voltage_trail_right_opacity(mob, dt):
            current_x = lower_voltage_dot_right.get_center()[0]
            prev_x = previous_x_lower_right[0]
            
            # Detect wrap-around: x position jumps backward significantly
            # (more than half the graph width indicates wrap-around)
            x_jump = prev_x - current_x
            if x_jump > upper_graph_width / 2:  # Use upper_graph_width since lower graphs use same size
                # Wrap-around detected: clear the trail by clearing traced points
                if hasattr(mob, 'traced_points'):
                    mob.traced_points.clear()
                    mob.clear_points()  # Clear the visual path
            # Note: Trail will automatically rebuild as dot moves forward
            
            previous_x_lower_right[0] = current_x
        
        # Lower voltage updaters (AC mode)
        def update_lower_voltage_curve_left(mob):
            t_current = lower_time_tracker.get_value()
            t_elapsed = t_current - lower_voltage_start_time_left
            
            if t_elapsed < 0.01:
                mob.set_points_as_corners([])
                return
            
            if t_elapsed <= time_range:
                t_end = t_elapsed
            else:
                t_end = time_range
                t_start = t_elapsed - time_range
                lower_voltage_curve_points_left[:] = [
                    pt for pt in lower_voltage_curve_points_left
                    if pt[0] >= lower_axes_left.coords_to_point(t_start % time_range, 0)[0]
                ]
            
            t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
            # For ideal transformer: voltage V = V_max * sin(ωt), in phase with current
            V = V_max_left * np.sin(omega_transformer * t_current)  # Voltage: V = sin(ωt), in phase with current
            x = lower_axes_left.coords_to_point(t_graph, 0)[0]
            y = lower_axes_left.coords_to_point(0, V)[1]
            new_point = [x, y, 0]
            
            if len(lower_voltage_curve_points_left) == 0 or \
               np.linalg.norm(np.array(new_point) - np.array(lower_voltage_curve_points_left[-1])) > 0.01:
                lower_voltage_curve_points_left.append(new_point)
            
            if len(lower_voltage_curve_points_left) > 1:
                mob.set_points_as_corners(lower_voltage_curve_points_left)
            else:
                mob.set_points_as_corners([])
        
        def update_lower_voltage_curve_right(mob):
            t_current = lower_time_tracker.get_value()
            t_elapsed = t_current - lower_voltage_start_time_right
            
            if t_elapsed < 0.01:
                mob.set_points_as_corners([])
                return
            
            if t_elapsed <= time_range:
                t_end = t_elapsed
            else:
                t_end = time_range
                t_start = t_elapsed - time_range
                lower_voltage_curve_points_right[:] = [
                    pt for pt in lower_voltage_curve_points_right
                    if pt[0] >= lower_axes_right.coords_to_point(t_start % time_range, 0)[0]
                ]
            
            t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
            # For ideal transformer: voltage V = V_max * sin(ωt), in phase with current
            V = V_max_right * np.sin(omega_transformer * t_current)  # Voltage: V = sin(ωt), in phase with current
            x = lower_axes_right.coords_to_point(t_graph, 0)[0]
            y = lower_axes_right.coords_to_point(0, V)[1]
            new_point = [x, y, 0]
            
            if len(lower_voltage_curve_points_right) == 0 or \
               np.linalg.norm(np.array(new_point) - np.array(lower_voltage_curve_points_right[-1])) > 0.01:
                lower_voltage_curve_points_right.append(new_point)
            
            if len(lower_voltage_curve_points_right) > 1:
                mob.set_points_as_corners(lower_voltage_curve_points_right)
            else:
                mob.set_points_as_corners([])
        
        def update_lower_voltage_dot_left(mob, dt):
            t_current = lower_time_tracker.get_value()
            t_elapsed = t_current - lower_voltage_start_time_left
            t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
            # For ideal transformer: voltage V = V_max * sin(ωt), in phase with current
            V = V_max_left * np.sin(omega_transformer * t_current)  # Voltage: V = sin(ωt), in phase with current
            x = lower_axes_left.coords_to_point(t_graph, 0)[0]
            y = lower_axes_left.coords_to_point(0, V)[1]
            mob.move_to([x, y, 0])
        
        def update_lower_voltage_dot_right(mob, dt):
            t_current = lower_time_tracker.get_value()
            t_elapsed = t_current - lower_voltage_start_time_right
            t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
            # For ideal transformer: voltage V = V_max * sin(ωt), in phase with current
            V = V_max_right * np.sin(omega_transformer * t_current)  # Voltage: V = sin(ωt), in phase with current
            x = lower_axes_right.coords_to_point(t_graph, 0)[0]
            y = lower_axes_right.coords_to_point(0, V)[1]
            mob.move_to([x, y, 0])
        
        # Animate in upper diagram first
        upper_primary_coil_segments = Group()
        upper_secondary_coil_segments = Group()

        # Fade in Edison image and caption
        edison_image = ImageMobject("Thomas_Edison.jpg")
        edison_image.fix_in_frame()
        edison_image.set_height(2.75)
        edison_image.move_to(np.array([5.75, 1.75, 0]))  # Shifted left by 2 to match graph
        
        edison_caption = TexText("Thomas Edison", font_size=32, color=WHITE)
        edison_caption.fix_in_frame()
        edison_caption.next_to(edison_image, UP, buff=0.2)
        
        self.play(FadeIn(edison_image), FadeInByLetter(edison_caption), run_time=1.0)  # ⏱️ t = 0:33.10

        
        self.play(
            *[DrawMeshThenFill3D(bar) for bar in upper_iron_core],
            FadeIn(upper_primary_coil_segments),
            FadeIn(upper_secondary_coil_segments),
            FadeIn(upper_primary_electrons),
            FadeIn(upper_secondary_electrons),
            FadeIn(upper_left_gap_cover),
            FadeIn(upper_right_gap_cover),
            DrawBorderThenFill(upper_axes_left),
            DrawBorderThenFill(upper_axes_left_labels),
            DrawBorderThenFill(upper_axes_right),
            DrawBorderThenFill(upper_axes_right_labels),
            FadeIn(upper_voltage_dot_left),
            FadeIn(upper_voltage_dot_right),
            run_time=2.0
        )  # ⏱️ t = 0:34.10
        
        # Add upper updaters
        upper_voltage_curve_left.add_updater(update_upper_voltage_curve_left)
        upper_voltage_curve_right.add_updater(update_upper_voltage_curve_right)
        upper_voltage_dot_left.add_updater(update_upper_voltage_dot_left)
        upper_voltage_dot_right.add_updater(update_upper_voltage_dot_right)
        upper_voltage_trail_left.add_updater(update_upper_voltage_trail_left_opacity)
        upper_voltage_trail_right.add_updater(update_upper_voltage_trail_right_opacity)
        # self.add(upper_voltage_curve_left)
        # self.add(upper_voltage_curve_right)
        self.add(upper_voltage_trail_left)
        self.add(upper_voltage_trail_right)
        self.add(upper_primary_trails)
        self.add(upper_secondary_trails)
        
        self.wait(4.0)  # ⏱️ t = 0:36.10

        # Fade in Tesla image and caption
        tesla_image = ImageMobject("NikolaTesla.jpeg")
        tesla_image.fix_in_frame()
        tesla_image.set_height(2.8)
        tesla_image.move_to(np.array([5.75, -2.25, 0]))  # Shifted left by 2 to match graph
        
        tesla_caption = TexText("Nikola Tesla", font_size=32, color=WHITE)
        tesla_caption.fix_in_frame()
        tesla_caption.next_to(tesla_image, UP, buff=0.2)
        
        self.play(FadeIn(tesla_image), FadeInByLetter(tesla_caption), run_time=1.0)  # ⏱️ t = 0:40.10

        
        # Animate in lower diagram
        lower_primary_coil_segments = Group()
        lower_secondary_coil_segments = Group()
        
        self.play(
            *[DrawMeshThenFill3D(bar) for bar in lower_iron_core],
            FadeIn(lower_primary_coil_segments),
            FadeIn(lower_secondary_coil_segments),
            FadeIn(lower_primary_electrons),
            FadeIn(lower_secondary_electrons),
            FadeIn(lower_left_gap_cover),
            FadeIn(lower_right_gap_cover),
            DrawBorderThenFill(lower_axes_left),
            DrawBorderThenFill(lower_axes_left_labels),
            DrawBorderThenFill(lower_axes_right),
            DrawBorderThenFill(lower_axes_right_labels),
            FadeIn(lower_voltage_dot_left),
            FadeIn(lower_voltage_dot_right),
            run_time=2.0
        )  # ⏱️ t = 0:41.10
        
        # Add lower updaters
        lower_voltage_curve_left.add_updater(update_lower_voltage_curve_left)
        lower_voltage_curve_right.add_updater(update_lower_voltage_curve_right)
        lower_voltage_dot_left.add_updater(update_lower_voltage_dot_left)
        lower_voltage_dot_right.add_updater(update_lower_voltage_dot_right)
        lower_voltage_trail_left.add_updater(update_lower_voltage_trail_left_opacity)
        lower_voltage_trail_right.add_updater(update_lower_voltage_trail_right_opacity)
        # self.add(lower_voltage_curve_left)
        # self.add(lower_voltage_curve_right)
        self.add(lower_voltage_trail_left)
        self.add(lower_voltage_trail_right)
        self.add(lower_primary_trails)
        self.add(lower_secondary_trails)
        
        self.wait(18.0)  # ⏱️ t = 0:43.10
        
        # === PART 3: FADE OUT IRON CORES AND ADD MAGNETIC FIELDS ===
        # Fade out iron cores in both diagrams
            # FadeOut(upper_core_mesh),
            # FadeOut(lower_core_mesh),

        # self.wait(0.5)
        
        # Create magnetic field for upper diagram (static - no motion)
        upper_field_color = PURPLE_A
        upper_num_concentric_paths = 7
        upper_corner_radius_base = 0.2 * scale_factor
        
        upper_inner_left = upper_transformer_center[0] - upper_frame_size/2 + upper_frame_thickness/2
        upper_inner_right = upper_transformer_center[0] + upper_frame_size/2 - upper_frame_thickness/2
        upper_inner_bottom = upper_transformer_center[1] - upper_frame_size/2 + upper_frame_thickness/2
        upper_inner_top = upper_transformer_center[1] + upper_frame_size/2 - upper_frame_thickness/2
        # Position field arrows behind the iron core mesh
        upper_z = upper_transformer_center[2] - upper_frame_depth/2 - 0.5
        
        upper_max_inward_offset = min(
            (upper_inner_right - upper_inner_left) / 2,
            (upper_inner_top - upper_inner_bottom) / 2
        ) * 0.3
        upper_max_outward_offset = min(
            (upper_inner_right - upper_inner_left) / 2,
            (upper_inner_top - upper_inner_bottom) / 2
        ) * 0.3
        
        upper_total_range = upper_max_inward_offset + upper_max_outward_offset
        upper_num_total_paths = 6  # Total paths to choose from
        upper_path_spacing = upper_total_range / (upper_num_total_paths - 1) if upper_num_total_paths > 1 else upper_total_range
        
        def get_upper_flux_point(t_path, path_index):
            offset = upper_max_inward_offset - path_index * upper_path_spacing
            left_x = upper_inner_left + offset
            right_x = upper_inner_right - offset
            bottom_y = upper_inner_bottom + offset
            top_y = upper_inner_top - offset
            t_radius = path_index / 6 if 6 > 0 else 0
            corner_radius = upper_corner_radius_base * (1.0 + t_radius * 0.2)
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
                x = (upper_inner_left + corner_radius) - corner_radius * np.sin(local_angle)
                y = (bottom_y + corner_radius) - corner_radius * np.cos(local_angle)
            
            return np.array([x, y, upper_z])
        
        # Upper field arrows (static - DC mode) using SimpleFieldArrow3D
        upper_field_arrows = Group()
        upper_num_arrows_per_path = 8  # Reduced for performance
        upper_arrow_info = []
        
        # Pre-calculate arrow positions and directions
        # Use every other path index to space out the rings (0, 2, 4 from 0-5)
        upper_num_concentric_paths_visible = 3  # Number of visible rings
        upper_num_total_paths = 6  # Total paths to choose from
        upper_path_indices_to_use = [i * 2 for i in range(upper_num_concentric_paths_visible)]  # [0, 2, 4] for 3 paths
        
        # Update path spacing calculation
        upper_path_spacing = upper_total_range / (upper_num_total_paths - 1) if upper_num_total_paths > 1 else upper_total_range
        
        # Update z position to be behind iron core
        upper_z = upper_transformer_center[2] - upper_frame_depth/2 - 0.5
        
        for path_idx_local, path_idx in enumerate(upper_path_indices_to_use):
            for arrow_idx in range(upper_num_arrows_per_path):
                base_t = arrow_idx / upper_num_arrows_per_path
                base_position = get_upper_flux_point(base_t, path_idx)
                
                # Calculate direction along the path (tangent to the path)
                t_offset = 0.01  # Small step forward
                t_next = base_t + t_offset
                if t_next >= 1.0:
                    t_next = t_next - 1.0  # Wrap around
                next_position = get_upper_flux_point(t_next, path_idx)
                direction_vector = next_position - base_position
                if get_norm(direction_vector) > 0.001:
                    path_direction = normalize(direction_vector)
                else:
                    path_direction = np.array([1, 0, 0])
                
                arrow_length = 0.6 * scale_factor  # Arrow length when field is at full strength (increased from 0.3)
                
                upper_arrow_info.append({
                    'base_position': base_position,
                    'path_direction': path_direction,
                    'arrow_length': arrow_length,
                    'path_index': path_idx,
                    'base_t': base_t
                })
        
        # Upper field updater (static DC field - constant strength)
        def update_upper_field_arrows(mob, dt):
            # DC mode: field is constant (full strength)
            field_strength = 1.0
            opacity = 1.0
            
            # Update existing arrows instead of recreating them
            if len(mob.submobjects) == 0:
                # First time: create all arrows
                for info in upper_arrow_info:
                    base_position = info['base_position']
                    path_direction = info['path_direction']
                    arrow_length = info['arrow_length']
                    
                    current_arrow_length = arrow_length * field_strength
                    arrow_end = base_position + path_direction * current_arrow_length
                    
                    field_arrow = SimpleFieldArrow3D(
                        start=base_position,
                        end=arrow_end,
                        color=upper_field_color,
                        arrow_tip_height=0.15 * scale_factor,
                        arrow_tip_radius=0.06 * scale_factor,
                        tail_stroke_width=2.0,
                        num_tail_segments=3
                    )
                    field_arrow.apply_depth_test()
                    field_arrow.set_opacity(opacity)
                    mob.add(field_arrow)
            else:
                # Update existing arrows
                for i, info in enumerate(upper_arrow_info):
                    base_position = info['base_position']
                    path_direction = info['path_direction']
                    arrow_length = info['arrow_length']
                    
                    current_arrow_length = arrow_length * field_strength
                    arrow_end = base_position + path_direction * current_arrow_length
                    
                    if i < len(mob.submobjects):
                        field_arrow = mob.submobjects[i]
                        field_arrow.update_arrow(base_position, arrow_end)
                        field_arrow.set_opacity(opacity)
        
        upper_field_arrows.add_updater(update_upper_field_arrows)
        
        # Create magnetic field for lower diagram (oscillating)
        lower_field_color = PURPLE_A
        lower_num_concentric_paths = 7
        lower_corner_radius_base = 0.2 * scale_factor
        
        lower_inner_left = lower_transformer_center[0] - upper_frame_size/2 + upper_frame_thickness/2
        lower_inner_right = lower_transformer_center[0] + upper_frame_size/2 - upper_frame_thickness/2
        lower_inner_bottom = lower_transformer_center[1] - upper_frame_size/2 + upper_frame_thickness/2
        lower_inner_top = lower_transformer_center[1] + upper_frame_size/2 - upper_frame_thickness/2
        # Position field arrows behind the iron core mesh
        lower_z = lower_transformer_center[2] - upper_frame_depth/2 - 0.5
        
        lower_max_inward_offset = min(
            (lower_inner_right - lower_inner_left) / 2,
            (lower_inner_top - lower_inner_bottom) / 2
        ) * 0.3
        lower_max_outward_offset = min(
            (lower_inner_right - lower_inner_left) / 2,
            (lower_inner_top - lower_inner_bottom) / 2
        ) * 0.3
        
        lower_total_range = lower_max_inward_offset + lower_max_outward_offset
        lower_num_total_paths = 6  # Total paths to choose from
        lower_path_spacing = lower_total_range / (lower_num_total_paths - 1) if lower_num_total_paths > 1 else lower_total_range
        
        def get_lower_flux_point(t_path, path_index):
            offset = lower_max_inward_offset - path_index * lower_path_spacing
            left_x = lower_inner_left + offset
            right_x = lower_inner_right - offset
            bottom_y = lower_inner_bottom + offset
            top_y = lower_inner_top - offset
            t_radius = path_index / 6 if 6 > 0 else 0
            corner_radius = lower_corner_radius_base * (1.0 + t_radius * 0.2)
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
                x = (lower_inner_left + corner_radius) - corner_radius * np.sin(local_angle)
                y = (bottom_y + corner_radius) - corner_radius * np.cos(local_angle)
            
            return np.array([x, y, lower_z])
        
        # Lower field arrows (oscillating - AC mode) using SimpleFieldArrow3D
        lower_field_arrows = Group()
        lower_num_arrows_per_path = 8  # Reduced for performance
        lower_arrow_info = []
        
        # Pre-calculate arrow positions and directions
        # Use every other path index to space out the rings (0, 2, 4 from 0-5)
        lower_num_concentric_paths_visible = 3  # Number of visible rings
        lower_num_total_paths = 6  # Total paths to choose from
        lower_path_indices_to_use = [i * 2 for i in range(lower_num_concentric_paths_visible)]  # [0, 2, 4] for 3 paths
        
        # Update path spacing calculation
        lower_path_spacing = lower_total_range / (lower_num_total_paths - 1) if lower_num_total_paths > 1 else lower_total_range
        
        # Update z position to be behind iron core
        lower_z = lower_transformer_center[2] - upper_frame_depth/2 - 0.5
        
        for path_idx_local, path_idx in enumerate(lower_path_indices_to_use):
            for arrow_idx in range(lower_num_arrows_per_path):
                base_t = arrow_idx / lower_num_arrows_per_path
                base_position = get_lower_flux_point(base_t, path_idx)
                
                # Calculate direction along the path (tangent to the path)
                t_offset = 0.01  # Small step forward
                t_next = base_t + t_offset
                if t_next >= 1.0:
                    t_next = t_next - 1.0  # Wrap around
                next_position = get_lower_flux_point(t_next, path_idx)
                direction_vector = next_position - base_position
                if get_norm(direction_vector) > 0.001:
                    path_direction = normalize(direction_vector)
                else:
                    path_direction = np.array([1, 0, 0])
                
                arrow_length = 0.6 * scale_factor  # Arrow length when field is at full strength (increased from 0.3)
                
                lower_arrow_info.append({
                    'base_position': base_position,
                    'path_direction': path_direction,
                    'arrow_length': arrow_length,
                    'path_index': path_idx,
                    'base_t': base_t
                })
        
        # Lower field updater (oscillating AC field)
        def update_lower_field_arrows(mob, dt):
            t = lower_time_tracker.get_value()
            # AC current: I = I_max * sin(ωt)
            # Magnetic field: B ∝ I = B_max * sin(ωt)
            # Field direction follows right-hand rule: when current is positive, field points one way;
            # when current is negative, field points opposite way
            current_phase = np.sin(omega_transformer * t)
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
            
            # Update existing arrows instead of recreating them
            if len(mob.submobjects) == 0:
                # First time: create all arrows
                for info in lower_arrow_info:
                    base_position = info['base_position']
                    path_direction = info['path_direction']
                    arrow_length = info['arrow_length']
                    
                    # Calculate arrow end position based on AC field strength and direction
                    current_arrow_length = arrow_length * field_strength
                    arrow_end = base_position + path_direction * current_arrow_length * field_direction
                    
                    # Only create arrow if field strength is significant
                    if field_strength > 0.01:
                        field_arrow = SimpleFieldArrow3D(
                            start=base_position,
                            end=arrow_end,
                            color=lower_field_color,
                            arrow_tip_height=0.15 * scale_factor,
                            arrow_tip_radius=0.06 * scale_factor,
                            tail_stroke_width=2.0,
                            num_tail_segments=3
                        )
                        field_arrow.apply_depth_test()
                        field_arrow.set_opacity(opacity)
                        mob.add(field_arrow)
            else:
                # Update existing arrows
                for i, info in enumerate(lower_arrow_info):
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
        
        lower_field_arrows.add_updater(update_lower_field_arrows)
        
        # Fade in magnetic fields
        # self.add(upper_field_arrows)
        # self.add(lower_field_arrows)
        self.play(
            *[FadeMeshThenUnDraw3D(bar) for bar in upper_iron_core],
            *[FadeMeshThenUnDraw3D(bar) for bar in lower_iron_core],
            run_time=2.0
        )  # ⏱️ t = 1:01.10
        self.add(upper_field_arrows,lower_field_arrows)
        
        self.wait(8.0)  # ⏱️ t = 1:03.10
        
        # Clean up
        upper_primary_electrons.clear_updaters()
        upper_secondary_electrons.clear_updaters()
        lower_primary_electrons.clear_updaters()
        lower_secondary_electrons.clear_updaters()
        upper_voltage_curve_left.clear_updaters()
        upper_voltage_dot_left.clear_updaters()
        upper_voltage_curve_right.clear_updaters()
        upper_voltage_dot_right.clear_updaters()
        lower_voltage_curve_left.clear_updaters()
        lower_voltage_dot_left.clear_updaters()
        lower_voltage_curve_right.clear_updaters()
        lower_voltage_dot_right.clear_updaters()
        lower_field_arrows.clear_updaters()
        upper_field_arrows.clear_updaters()
        
        self.wait(0.1)  # ⏱️ t = 1:11.10
        
        changing_geometry_objects = [
            upper_voltage_curve_left, upper_voltage_trail_left,
            upper_voltage_curve_right, upper_voltage_trail_right,
            upper_primary_trails, upper_secondary_trails,
            lower_voltage_curve_left, lower_voltage_trail_left,
            lower_voltage_curve_right, lower_voltage_trail_right,
            lower_primary_trails, lower_secondary_trails
        ]
        
        for obj in changing_geometry_objects:
            try:
                self.remove(obj)
            except:
                pass
        
        remaining_mobjects = list(self.mobjects)
        if remaining_mobjects:
            self.play(*[FadeOut(mob) for mob in remaining_mobjects], run_time=1.0)  # ⏱️ t = 1:11.20


        self.wait(0.5)  # ⏱️ t = 1:12.20



class ACContext2NEW(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_1_ACContext/audio/ACContext2.mp3')

        
        # Color definitions
        vibrant_red = "#E63946"
        orange_color = "#FF8C42"
        
        # self.wait(0.5)
        
        # === PART 1: TITLE AND MAP ===
        # Title "Manhattan, 1882" at top-left
        title = TexText("Manhattan, 1882", font_size=42, color=WHITE)
        title.fix_in_frame()
        title.move_to(np.array([-3.25, 3.5, 0]))
        self.play(FadeInByLetter(title))  # ⏱️ t = 0:00.00
        self.wait(1.5)  # ⏱️ t = 0:01.00
        
        # Fade in map image
        map_image = ImageMobject("New_york_map_zoomed.png")
        map_image.set_height(7.0)  # Adjust size as needed
        map_image.move_to(np.array([-3.25, -0.25, 0]))  # Position below title, slightly left of center
        map_image.set_z_index(1)  # Lowest layer - map at the bottom
        
        # === CREATE GRIDS EARLY (will be faded in later) ===
        # Get actual map bounds from the image corners
        ul_corner = map_image.get_corner(UL)
        dr_corner = map_image.get_corner(DR)
        map_left = min(ul_corner[0], dr_corner[0])
        map_right = max(ul_corner[0], dr_corner[0])
        map_bottom = min(ul_corner[1], dr_corner[1])
        map_top = max(ul_corner[1], dr_corner[1])
        
        # Dense grid spacing for glowdots (increased density)
        glowdot_grid_spacing = 0.055  # Very dense grid of glowdots (was 0.1)
        
        # Helper function to check if a position is on land (light pixel) or water (dark pixel)
        # Use PIL image directly for more reliable coordinate mapping
        def is_land_position(pos):
            """Check if a position in manim coordinates is on land (light) or water (dark)"""
            try:
                # Get image bounds from the ImageMobject
                # Get corners in world coordinates
                ul_corner = map_image.get_corner(UL)
                dr_corner = map_image.get_corner(DR)
                
                # Map world coordinates to image coordinates (0-1 range)
                x0, y0 = ul_corner[0], ul_corner[1]
                x1, y1 = dr_corner[0], dr_corner[1]
                
                # Check if position is within image bounds
                if not (x0 <= pos[0] <= x1) or not (y1 <= pos[1] <= y0):  # Note: y is inverted
                    return False
                
                # Convert to image coordinate space (0-1)
                x_alpha = (pos[0] - x0) / (x1 - x0) if (x1 - x0) != 0 else 0
                y_alpha = (pos[1] - y1) / (y0 - y1) if (y0 - y1) != 0 else 0  # Inverted y
                
                # Clamp to [0, 1]
                x_alpha = np.clip(x_alpha, 0, 1)
                y_alpha = np.clip(y_alpha, 0, 1)
                
                # Get pixel coordinates
                pw, ph = map_image.image.size
                pixel_x = int((pw - 1) * x_alpha)
                pixel_y = int((ph - 1) * (1 - y_alpha))  # PIL has origin at top-left
                
                # Get pixel color
                pixel = map_image.image.getpixel((pixel_x, pixel_y))
                
                # Handle different image modes: grayscale (int), RGB (tuple), RGBA (tuple)
                if isinstance(pixel, int):
                    # Grayscale image - pixel is a single integer
                    rgb = np.array([pixel, pixel, pixel]) / 255.0
                elif isinstance(pixel, tuple):
                    # RGB or RGBA image - pixel is a tuple
                    if len(pixel) >= 3:
                        rgb = np.array(pixel[:3]) / 255.0
                    else:
                        rgb = np.array([pixel[0], pixel[0], pixel[0]]) / 255.0
                else:
                    # Fallback
                    rgb = np.array([0, 0, 0]) / 255.0
                
                # For grayscale, check average brightness
                # Water is dark (low values), land is light (high values)
                brightness = np.mean(rgb)
                # Threshold: values above 0.3 are considered land (white/grey)
                # Values below 0.3 are water (dark black)
                return brightness > 0.3
            except Exception as e:
                # If position is outside image bounds or any error, assume it's not land
                return False
        
        # Pearl Street position (needed for grid alignment and radius calculation)
        pearl_street_pos = np.array([-5.15, -1.25, 0])  # Just left of center
        
        # Create full grid of glowdots covering all land areas
        all_glowdots = Group()
        glowdots_near_power_station = Group()  # Within radius of first power station
        glowdots_far_from_power_station = Group()  # Rest of the glowdots
        
        # Radius around power station for initial fade-in
        power_station_radius = 1.2  # Adjust as needed
        
        # Create dense grid of glowdots
        x_positions = np.arange(map_left, map_right, glowdot_grid_spacing)
        y_positions = np.arange(map_bottom, map_top, glowdot_grid_spacing)
        
        for x in x_positions:
            for y in y_positions:
                position = np.array([x, y, 0])
                
                # Only create glowdot if position is on land (not water)
                if not is_land_position(position):
                    continue
                
                # Create glowdot
                glowdot = GlowDot(radius=0.125, color=YELLOW, glow_factor=2.5)
                glowdot.fix_in_frame()
                glowdot.move_to(position)
                glowdot.set_z_index(5)  # Middle layer - glowdots between map and squares
                all_glowdots.add(glowdot)
                
                # Check distance from power station
                distance = np.linalg.norm(position[:2] - pearl_street_pos[:2])
                if distance <= power_station_radius:
                    glowdots_near_power_station.add(glowdot)
                else:
                    glowdots_far_from_power_station.add(glowdot)
        
        # Add all glowdots to the scene (they start invisible with opacity=0)
        all_glowdots.set_z_index(10)
        
        # Create grid of power stations
        measureline_length = 0.5  # Will be defined later, but needed here
        grid_spacing = measureline_length
        
        # Calculate grid positions aligned with pearl_street_pos
        grid_offset_x = (pearl_street_pos[0] - map_left) % grid_spacing
        grid_offset_y = (pearl_street_pos[1] - map_bottom) % grid_spacing
        
        power_stations_grid = Group()
        
        x_station_positions = np.arange(map_left + grid_offset_x, map_right, grid_spacing)
        y_station_positions = np.arange(map_bottom + grid_offset_y, map_top, grid_spacing)
        
        for x in x_station_positions:
            for y in y_station_positions:
                position = np.array([x, y, 0])
                
                # Only create power station if position is on land (not water)
                if not is_land_position(position):
                    continue
                
                # Create tiny white square
                station = Square(side_length=0.15, fill_color=WHITE, fill_opacity=1.0, stroke_width=0.4,stroke_color=BLACK)
                station.fix_in_frame()
                station.move_to(position)
                station.set_z_index(12)  # Highest layer - squares on top
                power_stations_grid.add(station)
        
        # Add power stations grid to the scene
        power_stations_grid.set_z_index(12)  # Match individual station z-index
        
        # === PART 2: PEARL STREET POWER STATION ===
        # Note: pearl_street_pos was already defined above in grid creation
        power_station_square = Square(side_length=0.15, fill_color=WHITE, fill_opacity=1.0, stroke_width=0.4,stroke_color=BLACK)
        power_station_square.move_to(pearl_street_pos)
        power_station_square.set_z_index(10)  # Highest layer - squares on top

        
        # Cluster of glowdots from all_glowdots within radius 0.7 of power station
        initial_radius = 0.7
        glowdots_cluster = Group()
        for glowdot in all_glowdots:
            glowdot_pos = glowdot.get_center()
            distance = np.linalg.norm(glowdot_pos[:2] - pearl_street_pos[:2])
            if distance <= initial_radius:
                glowdots_cluster.add(glowdot)
        
        glowdots_cluster.set_z_index(12)
        
        
        # === PART 3: THOMAS EDISON ===
        # Edison image on right side
        edison_image = ImageMobject("Thomas_Edison.jpg")
        edison_image.fix_in_frame()
        edison_image.set_height(3)
        edison_image.move_to(np.array([2.5, 1.75, 0]))
        
        # Edison caption
        edison_caption = TexText("Thomas Edison", font_size=32, color=WHITE)
        edison_caption.fix_in_frame()
        edison_caption.next_to(edison_image, UP, buff=0.2)
        # self.wait(0.5)
        self.play(FadeIn(map_image),FadeIn(edison_image), FadeIn(edison_caption))  # ⏱️ t = 0:02.50
        # self.wait(1.0)
        self.play(FadeIn(power_station_square),run_time=0.5)  # ⏱️ t = 0:03.50
        # self.wait(0.3)
        self.play(FadeIn(glowdots_cluster))  # ⏱️ t = 0:04.00
        self.wait(10)  # ⏱️ t = 0:05.00
        
        # === PART 4: ONE-MILE MEASURELINE WITH UPDATER ANIMATION ===
        # Measureline from white square, going upwards and slightly right, length ~1 in manim units
        initial_measureline_length = 0.7
        measureline_angle = 0.7  # Slightly right of straight up
        
        # Create initial measureline
        initial_measureline_end = pearl_street_pos + np.array([
            initial_measureline_length * np.sin(measureline_angle),
            initial_measureline_length * np.cos(measureline_angle),
            0
        ])
        measureline = MeasureLine(
            start=pearl_street_pos,
            end=initial_measureline_end,
            tick_height=0.15,
            color=WHITE
        )
        measureline.set_z_index(15)
        
        # Create "1 mile" label
        measureline_label = TexText(r"1.0 miles", font_size=32, color=WHITE)
        measureline_label.fix_in_frame()
        measureline_label.set_z_index(15)
        measureline_label.next_to(measureline, RIGHT, buff=0.1)
        
        # Fade in measureline and label
        self.play(DrawBorderThenFill(measureline), FadeIn(measureline_label))  # ⏱️ t = 0:15.00
        self.wait(3)  # ⏱️ t = 0:16.00
        
        # Create ValueTracker for measureline length (1.0 = initial, 2.0 = doubled)
        measureline_scale_tracker = ValueTracker(1.0)
        
        # Updater for measureline - scales length based on tracker
        def update_measureline(mob):
            scale = measureline_scale_tracker.get_value()
            current_length = initial_measureline_length * scale
            new_end = pearl_street_pos + np.array([
                current_length * np.sin(measureline_angle),
                current_length * np.cos(measureline_angle),
                0
            ])
            new_measureline = MeasureLine(
                start=pearl_street_pos,
                end=new_end,
                tick_height=0.15,
                color=WHITE
            )
            new_measureline.set_z_index(15)
            mob.become(new_measureline)
        
        # Updater for label - updates text based on tracker
        def update_measureline_label(mob):
            scale = measureline_scale_tracker.get_value()
            miles = scale  # 1.0 -> "1.0 mile", 2.0 -> "2.0 miles"
            if abs(miles - 1.0) < 0.01:  # Close to 1.0
                text = r"1.0 miles"
            else:
                text = f"{miles:.1f} miles"
            new_label = TexText(text, font_size=32, color=WHITE)
            new_label.fix_in_frame()
            new_label.set_z_index(15)
            new_label.next_to(measureline, RIGHT, buff=0.1)
            mob.become(new_label)
        
        measureline.add_updater(update_measureline)
        measureline_label.add_updater(update_measureline_label)
        
        # === PART 5: ORANGE/RED CIRCULAR HAZE WITH MEASURELINE GROWTH ===
        # Function to create haze layers based on current measureline length
        def create_haze_layers(length):
            haze_outer_radius = length * 2  # Extend beyond measureline
            inner_radius = length  # Start from measureline radius (transparent inside)
            new_haze_layers = VGroup()
            
            for i in range(40):
                t = i / 39  # 0 to 1
                outer_radius = inner_radius + t * (haze_outer_radius - inner_radius)
                opacity = 0.1 * (t ** 2)
                
                if t < 0.5:
                    color = interpolate_color(orange_color, orange_color, t * 2)
                else:
                    color = interpolate_color(orange_color, vibrant_red, (t - 0.5) * 2)
                
                haze_layer = Annulus(
                    inner_radius=inner_radius,
                    outer_radius=outer_radius,
                    fill_color=color,
                    fill_opacity=opacity,
                    stroke_width=0
                )
                haze_layer.move_to(pearl_street_pos)
                haze_layer.set_z_index(10)
                new_haze_layers.add(haze_layer)
            
            return new_haze_layers
        
        # Create initial haze (invisible, will fade in)
        # Bring measureline_label to front so FlashAround is visible
        self.bring_to_front(measureline_label)
        # Set high z_index for FlashAround to ensure it appears above other objects
        self.play(FlashAround(measureline_label, z_index=100))  # ⏱️ t = 0:19.00
        haze_layers = create_haze_layers(initial_measureline_length)
        haze_layers.set_z_index(10)
        # self.add(haze_layers)
        # self.wait(0.5)
        
        # Animate: grow measureline to 2x, fade in haze simultaneously
        self.play(
            measureline_scale_tracker.animate.set_value(2.0),
            FadeIn(haze_layers),
            run_time=2.0
        )  # ⏱️ t = 0:20.00
        self.wait(1.0)  # ⏱️ t = 0:22.00
        
        # Reverse animation: shrink measureline back, fade out haze
        self.play(
            measureline_scale_tracker.animate.set_value(1.0),
            FadeOut(haze_layers),
            run_time=2.0
        )  # ⏱️ t = 0:23.00
        

        
        # === PART 6: HAZE AROUND EDISON ===
        # self.play(HazeAround(edison_image), HazeAround(edison_caption))
        # self.wait(0.5)
        
        # # === PART 7: FADE IN GRIDS (created earlier) ===
        # # Phase 1: Fade in power stations grid (entire grid)
        # self.play(FadeIn(power_stations_grid))
        # self.wait(0.5)
        
        # Phase 2: Fade in entire glowdots grid (all glowdots at once)
        # self.play(FadeIn(all_glowdots))
        # self.wait(1.0)
        
        # # Fade out glowdots after pause
        # self.play(FadeOut(all_glowdots))
        # self.wait(2)


        
        # === PART 8: NIKOLA TESLA ===
        # Tesla image on lower right, below Edison's quote
        tesla_image = ImageMobject("NikolaTesla.jpeg")
        tesla_image.fix_in_frame()
        tesla_image.set_height(3)
        tesla_image.move_to(np.array([5.5, 1.75, 0]))  # Below Edison's quote
        
        # Tesla caption
        tesla_caption = TexText("Nikola Tesla", font_size=32, color=WHITE)
        tesla_caption.fix_in_frame()
        tesla_caption.next_to(tesla_image, UP, buff=0.2)
        # self.play(*[FadeOut(mob) for mob in self.mobjects],FadeIn(tesla_image), FadeIn(tesla_caption))
        # self.wait(0.3)
        
        # === PART 9: POWER GRAPH AND EQUATIONS ===
        # First, animate measureline back to length 0
        self.play(
            measureline_scale_tracker.animate.set_value(0.0),
            FadeOut(edison_caption),
            FadeOut(edison_image),
            run_time=1.0
        )  # ⏱️ t = 0:25.00
        self.wait(0.5)  # ⏱️ t = 0:26.00
        
        # Fade in P = I^2R equation
        power_eq = Tex(r"P_{\text{lost}} = I^2 R", font_size=42, color=WHITE,
            t2c={
                "P": GREEN,
                "I": RED_A,
                "R": PURPLE,
            })
        power_eq.fix_in_frame()
        power_eq.move_to(np.array([3.5, 1.5, 0]))
        self.play(FadeInByLetter(power_eq), run_time=2.0)  # ⏱️ t = 0:26.50
        self.wait(0.5)  # ⏱️ t = 0:28.50
        self.play(FlashAround(power_eq[0:5]))  # ⏱️ t = 0:29.00
        self.wait(2.5)  # ⏱️ t = 0:30.00
        self.play(FlashAround(power_eq[6:8]))  # ⏱️ t = 0:32.50
        # self.wait(0.5)
        self.play(FlashAround(power_eq[8]))  # ⏱️ t = 0:33.50
        self.wait(1)  # ⏱️ t = 0:34.50

        # self.play(
        #     measureline_scale_tracker.animate.set_value(2.0),
        #     FadeIn(haze_layers),
        #     run_time=2.0
        # )
        # # self.wait(1.0)
        
        # # Reverse animation: shrink measureline back, fade out haze
        # self.play(
        #     measureline_scale_tracker.animate.set_value(0.0),
        #     FadeOut(haze_layers),
        #     run_time=2.0
        # )
        
        # Create graph of P vs R next to the equation
        graph_center = np.array([3.5, 1.5, 0])
        graph_width = 4
        graph_height = 3.0
        R_range = 0.21  # R goes from 0 to 4
        I_value = 364  # I = 1000 A
        I_squared = I_value ** 2  # I^2 = 1,000,000
        
        # Create axes for P vs R
        power_axes = Axes(
            x_range=[0, R_range, 1],
            y_range=[0, I_squared * R_range /100, I_squared * R_range / 400],  # Very large y range for steep curve
            width=graph_width,
            height=graph_height,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        power_axes.move_to(graph_center)
        power_axes.fix_in_frame()
        
        power_axes_labels = VGroup(
            Tex("R", font_size=32, color=WHITE).set_color(PURPLE).next_to(power_axes.x_axis.get_end(), DOWN, buff=0.15),
            Tex(r"P_{\text{lost}}", font_size=32, t2c={
                "P": GREEN,
                "I": RED_A,
                "R": PURPLE,
            }).next_to(power_axes.y_axis.get_end(), LEFT, buff=0.15)
        )
        power_axes_labels.fix_in_frame()
        
        # Draw extremely steep linear curve P = I^2 * R
        def get_power_curve():
            num_points = 100
            points = []
            for i in range(num_points + 1):
                R = (i / num_points) * R_range
                P = I_squared * R
                x = power_axes.coords_to_point(R, 0)[0]
                y = power_axes.coords_to_point(0, P)[1]
                points.append([x, y, 0])
            return points
        
        power_curve = VMobject()
        power_curve.set_stroke(GREEN, width=3)
        power_curve.set_points_as_corners(get_power_curve())
        power_curve.fix_in_frame()
        
        # Glowdot at (0,0) initially
        power_glowdot = GlowDot(radius=0.4, color=WHITE, glow_factor=5.0)
        power_glowdot.move_to(power_axes.coords_to_point(0, 0))
        power_glowdot.fix_in_frame()
        
        # Fade in graph
        self.play(
            DrawBorderThenFill(power_axes),
            DrawBorderThenFill(power_axes_labels),
            FadeIn(power_glowdot),
            run_time=2.0
        )  # ⏱️ t = 0:35.50
        self.play(ShowCreation(power_curve))  # ⏱️ t = 0:37.50
        self.wait(0.5)  # ⏱️ t = 0:38.50

        # Updater for glowdot based on measureline length
        # R = measureline_length (in miles), P = I^2 * R
        # scale = 1.0 means 1 mile, which corresponds to R = 0.1
        def update_power_glowdot(mob):
            scale = measureline_scale_tracker.get_value()
            R_current = scale * 0.1  # R scales with measureline (1.0 mile = R = 0.1)
            R_current = min(R_current, R_range)  # Clamp to R_range
            P_current = I_squared * R_current
            x = power_axes.coords_to_point(R_current, 0)[0]
            y = power_axes.coords_to_point(0, P_current)[1]
            mob.move_to([x, y, 0])
        
        power_glowdot.add_updater(update_power_glowdot)
        
        # Add tick mark with label "3 Ω" near the end of x-axis
        R_tick_value = 0.1
        tick_point = power_axes.coords_to_point(R_tick_value, 0)
        tick_mark = Line(
            start=tick_point + 0.15 * DOWN,
            end=tick_point + 0.15 * UP,
            stroke_color=WHITE,
            stroke_width=2
        )
        tick_mark.fix_in_frame()
        self.wait(4)  # ⏱️ t = 0:39.00

        self.play(
            measureline_scale_tracker.animate.set_value(1.0),
            run_time=2.0
        )  # ⏱️ t = 0:43.00
        
        tick_label = TexText(r"$0.1$ $\Omega$\\ (1 mile)", font_size=24, color=WHITE)
        # tick_label[0].set_color(PURPLE)  # "3" in purple to match R color
        tick_label.fix_in_frame()
        tick_label.next_to(tick_mark, DOWN, buff=0.2)
        
        self.play(FadeIn(tick_mark), FadeIn(tick_label), run_time=1)  # ⏱️ t = 0:45.00
        self.wait(0.5)  # ⏱️ t = 0:46.00

        self.play(
            measureline_scale_tracker.animate.set_value(2.0),
            FadeIn(haze_layers),
            run_time=2.0
        )  # ⏱️ t = 0:46.50

        R_tick_value2 = 0.2
        tick_point2 = power_axes.coords_to_point(R_tick_value2, 0)
        tick_mark2 = Line(
            start=tick_point2 + 0.15 * DOWN,
            end=tick_point2 + 0.15 * UP,
            stroke_color=WHITE,
            stroke_width=2
        )
        tick_mark2.fix_in_frame()
        
        tick_label2 = TexText(r"$0.2$ $\Omega$\\ (2 miles)", font_size=24, color=WHITE)
        # tick_label[0].set_color(PURPLE)  # "3" in purple to match R color
        tick_label2.fix_in_frame()
        tick_label2.next_to(tick_mark2, DOWN, buff=0.2)
        
        self.play(FadeIn(tick_mark2), FadeIn(tick_label2), run_time=1)  # ⏱️ t = 0:48.50
        self.wait(3)  # ⏱️ t = 0:49.50
        self.play(FlashAround(tick_label2,z_index=100))  # ⏱️ t = 0:52.50
        
        
        # Recreate haze layers for the animation (they were faded out earlier)
        haze_layers_new = create_haze_layers(initial_measureline_length)
        haze_layers_new.set_z_index(10)
        # self.add(haze_layers_new)
        # Store original opacities for each layer
        original_opacities = []
        for layer in haze_layers_new:
            # Get the fill opacity from the data array
            if layer.get_num_points() > 0:
                original_opacities.append(float(layer.data['fill_rgba'][0, 3]))
            else:
                original_opacities.append(float(layer.fill_opacity) if hasattr(layer, 'fill_opacity') else 0.0)
            # Start invisible using set_fill
            layer.set_fill(opacity=0.0, recurse=False)
        
        # Animate measureline to 2.0 miles and glowdot moving up the curve
        # Also fade in haze when measureline goes beyond 1 mile
        def update_haze_visibility(mob):
            scale = measureline_scale_tracker.get_value()
            if scale > 1.0:
                # Restore original opacities for each layer
                for i, layer in enumerate(mob):
                    if i < len(original_opacities):
                        # Use set_fill with opacity parameter
                        layer.set_fill(opacity=float(original_opacities[i]), recurse=False)
            else:
                # Set all layers to invisible
                for layer in mob:
                    layer.set_fill(opacity=0.0, recurse=False)
        
        haze_layers_new.add_updater(update_haze_visibility)
        
        # self.play(
        #     measureline_scale_tracker.animate.set_value(2.0),
        #     run_time=3.0
        # )
        self.wait(4)  # ⏱️ t = 0:53.50
        self.play(FlashAround(power_eq[6:8],z_index=100))  # ⏱️ t = 0:57.50
        self.wait(3.5)  # ⏱️ t = 0:58.50
        # Remove haze updater
        haze_layers_new.clear_updaters()
        
        # After pause, fade in "Power supplied:" and "P = IV"
        power_supplied_text = TexText(r"\underline{Power supplied:}", font_size=28, color=WHITE)
        power_supplied_text.fix_in_frame()
        power_supplied_text.move_to(np.array([graph_center[0], graph_center[1] - 3, 0]))

        
        self.play(
            measureline_scale_tracker.animate.set_value(1.0),
            FadeOut(haze_layers),
            run_time=2.0
        )  # ⏱️ t = 1:02.00
        self.wait(2)  # ⏱️ t = 1:04.00
        self.play(
            FadeInByLetter(power_supplied_text),
            run_time=1
        )  # ⏱️ t = 1:06.00
        self.wait(0.5)  # ⏱️ t = 1:07.00
        
        # Write P = 100000 W
        P_value_text = Tex(r"P_{\text{in}} = 40000 \text{ W}", font_size=32, color=WHITE)
        P_value_text[0].set_color(GREEN)  # P in green
        P_value_text.fix_in_frame()
        P_value_text.next_to(power_supplied_text, DOWN, buff=0.3)
        self.play(FadeInByLetter(P_value_text), run_time=1.5)  # ⏱️ t = 1:07.50
        self.wait(3.5)  # ⏱️ t = 1:09.00
        
        # Write V = 100 V
        V_value_text = Tex(r"V = 110 \text{ V}", font_size=32, color=WHITE)
        V_value_text[0].set_color(TEAL)  # V in teal
        V_value_text.fix_in_frame()
        V_value_text.next_to(P_value_text, DOWN, buff=0.3)
        self.play(FadeInByLetter(V_value_text), run_time=1.5)  # ⏱️ t = 1:12.50
        self.wait(5)  # ⏱️ t = 1:14.00

        power_IV_eq = Tex(r"P_{\text{in}} = IV", font_size=32, color=WHITE,
            t2c={
                "P": GREEN,
                "I": RED_A,
                "V": TEAL,
            })
        power_IV_eq.fix_in_frame()
        power_IV_eq.next_to(V_value_text, DOWN, buff=0.3)
        self.play(FadeInByLetter(power_IV_eq))  # ⏱️ t = 1:19.00
        
        # FlashAround P = IV and transform to P/V = I
        self.play(FlashAround(power_IV_eq, color=YELLOW, stroke_width=3, run_time=1.0))  # ⏱️ t = 1:20.00
        self.wait(0.5)  # ⏱️ t = 1:21.00
        
        power_IV_transformed = Tex(r"\frac{P_{\text{in}}}{V} = I", font_size=36, color=WHITE,
            t2c={
                "P": GREEN,
                "I": RED_A,
                "V": TEAL,
            })
        power_IV_transformed.fix_in_frame()
        power_IV_transformed.move_to(power_IV_eq.get_center())
        
        self.play(ReplacementTransform(power_IV_eq, power_IV_transformed), run_time=1)  # ⏱️ t = 1:21.50
        self.wait(0.5)  # ⏱️ t = 1:22.50
        
        # Transform to P/V = I = 1000 A
        power_IV_final = Tex(r"\frac{P_{\text{in}}}{V} = I = 364 \text{ A}", font_size=36, color=WHITE,
            t2c={
                "P": GREEN,
                "I": RED_A,
                "V": TEAL,
            })
        power_IV_final.fix_in_frame()
        power_IV_final.move_to(power_IV_transformed.get_center())
        
        self.play(ReplacementTransform(power_IV_transformed, power_IV_final), run_time=1)  # ⏱️ t = 1:23.00
        self.wait(5)  # ⏱️ t = 1:24.00
        
        # FlashAround P = I^2R and transform to P = I^2R = 3000000 W
        self.play(FlashAround(tick_label, color=YELLOW, stroke_width=3, run_time=1.0))  # ⏱️ t = 1:29.00
        self.wait(0.5)  # ⏱️ t = 1:30.00
        
        # Calculate P = I^2 * R = 1,000,000 * 3 = 3,000,000 W
        P_calculated = I_squared * 3  # R = 3
        power_eq_final = Tex(r"P_{\text{lost}} = I^2 R = 13250 \text{ W}", font_size=36, color=WHITE,
            t2c={
                "P": GREEN,
                "I": RED_A,
                "R": PURPLE,
            })
        power_eq_final.fix_in_frame()
        power_eq_final.move_to(power_eq.get_center())
        
        # self.play(ReplacementTransform(power_eq, power_eq_final), run_time=1.5)
        # self.wait(0.5)
        
        # Make P = I^2R = ... W an updater that updates with glowdot/measureline
        power_eq_updater_pos = power_eq_final.get_center()
        power_eq_updater = always_redraw(lambda: TexText(
            f"$P_{{\\text{{lost}}}} = I^2 R = {int(I_squared * min(measureline_scale_tracker.get_value() * 0.1, R_range))}$ W",
            font_size=36,
            color=WHITE,
            t2c={
                "P": GREEN,
                "I": RED_A,
                "R": PURPLE,
            }
        ).move_to(power_eq_updater_pos))
        power_eq_updater.fix_in_frame()
        
        self.play(ReplacementTransform(power_eq, power_eq_updater), run_time=1.0)  # ⏱️ t = 1:30.50
        # self.add(power_eq_updater)
        self.wait(5)  # ⏱️ t = 1:31.50
        self.play(FlashAround(P_value_text, color=YELLOW, stroke_width=3, run_time=1.0))  # ⏱️ t = 1:36.50
        
        # Update P_in to 100000 W and recalculate I and P_lost
        P_in_new = 100000  # New power value
        V_value = 110  # Voltage stays the same
        I_new = P_in_new / V_value  # Calculate new current: 100000 / 110 ≈ 909.09 A
        I_new_rounded = int(round(I_new))  # Round to 909 A
        I_squared_new = I_new_rounded ** 2  # New I^2 value
        
        # Update P_value_text to show 100000 W
        P_value_text_new = Tex(r"P_{\text{in}} = 100000 \text{ W}", font_size=32, color=WHITE)
        P_value_text_new[0].set_color(GREEN)  # P in green
        P_value_text_new.fix_in_frame()
        P_value_text_new.move_to(P_value_text.get_center())
        
        # Update power_IV_final to show new I value
        power_IV_final_new = Tex(r"\frac{P_{\text{in}}}{V} = I = 909 \text{ A}", font_size=36, color=WHITE,
            t2c={
                "P": GREEN,
                "I": RED_A,
                "V": TEAL,
            })
        power_IV_final_new.fix_in_frame()
        power_IV_final_new.move_to(power_IV_final.get_center())
        self.wait(4.5)  # ⏱️ t = 1:37.50
        # Update P_value_text first
        self.play(
            ReplacementTransform(P_value_text, P_value_text_new),
            run_time=1
        )  # ⏱️ t = 1:42.00
        P_value_text = P_value_text_new
        self.wait(1)  # ⏱️ t = 1:43.00
        # self.play(FlashAround(power_IV_final, color=YELLOW, stroke_width=3, run_time=1.0))

        
        # Update power_IV_final to show new I value
        self.play(
            ReplacementTransform(power_IV_final, power_IV_final_new),
            run_time=1
        )  # ⏱️ t = 1:44.00
        power_IV_final = power_IV_final_new
        # self.wait(0.5)
        
        # Update power curve - can't transform due to different point counts, so fade out and fade in
        def get_power_curve_new():
            num_points = 100
            points = []
            for i in range(num_points + 1):
                R = (i / num_points) * R_range
                P = I_squared_new * R
                x = power_axes.coords_to_point(R, 0)[0]
                y = power_axes.coords_to_point(0, P)[1]
                points.append([x, y, 0])
            return points
        
        power_curve_new = VMobject()
        power_curve_new.set_stroke(GREEN, width=3)
        power_curve_new.set_points_as_corners(get_power_curve_new())
        power_curve_new.fix_in_frame()
        
        self.play(
            FadeOut(power_curve),
            FadeIn(power_curve_new),
            run_time=1
        )  # ⏱️ t = 1:45.00
        power_curve = power_curve_new
        # self.wait(0.3)
        
        # Update glowdot updater to use new I_squared
        def update_power_glowdot_new(mob):
            scale = measureline_scale_tracker.get_value()
            R_current = scale * 0.1  # R scales with measureline (1.0 mile = R = 0.1)
            R_current = min(R_current, R_range)  # Clamp to R_range
            P_current = I_squared_new * R_current
            x = power_axes.coords_to_point(R_current, 0)[0]
            y = power_axes.coords_to_point(0, P_current)[1]
            mob.move_to([x, y, 0])
        
        # Remove old glowdot updater and add new one
        power_glowdot.clear_updaters()
        power_glowdot.add_updater(update_power_glowdot_new)
        
        # Update power_eq_updater to use new I_squared value
        # First remove the old updater
        # self.remove(power_eq_updater)
        
        # Update I_squared globally for the updater
        # Store the new I_squared value in a way that the updater can access it
        # We'll use a closure to capture the new value
        def create_power_eq_updater_with_I_squared(I_sq, decimal_places=0):
            if decimal_places > 0:
                return always_redraw(lambda: TexText(
                    f"$P_{{\\text{{lost}}}} = I^2 R = {I_sq * min(measureline_scale_tracker.get_value() * 0.1, R_range):.{decimal_places}f}$ W",
                    font_size=36,
                    color=WHITE,
                    t2c={
                        "P": GREEN,
                        "I": RED_A,
                        "R": PURPLE,
                    }
                ).move_to(power_eq_updater_pos))
            else:
                return always_redraw(lambda: TexText(
                    f"$P_{{\\text{{lost}}}} = I^2 R = {int(I_sq * min(measureline_scale_tracker.get_value() * 0.1, R_range))}$ W",
                    font_size=36,
                    color=WHITE,
                    t2c={
                        "P": GREEN,
                        "I": RED_A,
                        "R": PURPLE,
                    }
                ).move_to(power_eq_updater_pos))
        
        power_eq_updater_new = create_power_eq_updater_with_I_squared(I_squared_new)
        power_eq_updater_new.fix_in_frame()
        power_eq_updater_copy = power_eq_updater.copy()
        self.add(power_eq_updater_copy)
        self.remove(power_eq_updater)
        # self.play(FlashAround(power_eq_updater_copy, color=YELLOW, stroke_width=3, run_time=1.0))

        # # Update power_eq_updater last
        self.play(
            ReplacementTransform(power_eq_updater_copy, power_eq_updater_new),
            run_time=1
        )  # ⏱️ t = 1:46.00
        # power_eq_updater = power_eq_updater_new
        # self.add(power_eq_updater)
        
        self.wait(5)  # ⏱️ t = 1:47.00
        
        # Show glowdot move back to start, measureline and haze update, P goes to 0
        self.play(FlashAround(measureline_label,z_index=100))  # ⏱️ t = 1:52.00
        self.play(
            measureline_scale_tracker.animate.set_value(0.1),
            run_time=1
        )  # ⏱️ t = 1:53.00
        self.wait(2)  # ⏱️ t = 1:54.00
        
        # Reset P_in to 80000 W and recalculate I and P_lost
        P_in_reset = 40000  # Reset power value
        V_value = 110  # Voltage stays the same
        I_reset = P_in_reset / V_value  # Calculate new current: 80000 / 110 ≈ 727.27 A
        I_reset_rounded = int(round(I_reset))  # Round to 727 A
        I_squared_reset = I_reset_rounded ** 2  # New I^2 value: 727² = 528529
        
        # Update P_value_text to show 80000 W
        P_value_text_reset = Tex(r"P_{\text{in}} = 40000 \text{ W}", font_size=32, color=WHITE)
        P_value_text_reset[0].set_color(GREEN)  # P in green
        P_value_text_reset.fix_in_frame()
        P_value_text_reset.move_to(P_value_text.get_center())
        
        # Update power_IV_final to show new I value
        power_IV_final_reset = Tex(r"\frac{P_{\text{in}}}{V} = I = 727 \text{ A}", font_size=36, color=WHITE,
            t2c={
                "P": GREEN,
                "I": RED_A,
                "V": TEAL,
            })
        power_IV_final_reset.fix_in_frame()
        power_IV_final_reset.move_to(power_IV_final.get_center())
        
        # Update power curve with new I²
        def get_power_curve_reset():
            num_points = 100
            points = []
            for i in range(num_points + 1):
                R = (i / num_points) * R_range
                P = I_squared_reset * R
                x = power_axes.coords_to_point(R, 0)[0]
                y = power_axes.coords_to_point(0, P)[1]
                points.append([x, y, 0])
            return points
        
        power_curve_reset = VMobject()
        power_curve_reset.set_stroke(GREEN, width=3)
        power_curve_reset.set_points_as_corners(get_power_curve_reset())
        power_curve_reset.fix_in_frame()
        
        # Update glowdot updater to use reset I_squared
        def update_power_glowdot_reset(mob):
            scale = measureline_scale_tracker.get_value()
            R_current = scale * 0.1  # R scales with measureline (1.0 mile = R = 0.1)
            R_current = min(R_current, R_range)  # Clamp to R_range
            P_current = I_squared_reset * R_current
            x = power_axes.coords_to_point(R_current, 0)[0]
            y = power_axes.coords_to_point(0, P_current)[1]
            mob.move_to([x, y, 0])
        
        # Remove old glowdot updater and add reset one
        power_glowdot.clear_updaters()
        power_glowdot.add_updater(update_power_glowdot_reset)
        
        # Update power_eq_updater with reset I_squared
        self.remove(power_eq_updater_new)
        power_eq_updater_reset = create_power_eq_updater_with_I_squared(I_squared_reset)
        power_eq_updater_reset.fix_in_frame()
        power_eq_updater_copy_reset = power_eq_updater_new.copy()
        self.add(power_eq_updater_copy_reset)

        # Update all sequentially
        self.play(
            ReplacementTransform(P_value_text, P_value_text_reset),
            ReplacementTransform(power_IV_final, power_IV_final_reset),
            FadeOut(power_curve),
            FadeIn(power_curve_reset),
            ReplacementTransform(power_eq_updater_copy_reset, power_eq_updater_reset),
            run_time=2.0
        )  # ⏱️ t = 1:56.00
        P_value_text = P_value_text_reset
        # self.wait(0.2)
        power_IV_final = power_IV_final_reset

        power_curve = power_curve_reset

        power_eq_updater_new = power_eq_updater_reset
        self.add(power_eq_updater_new)
        # self.wait(0.3)
        
        # Then reverse: glowdot animates back up (R = 0.1 when scale = 1)
        self.play(
            measureline_scale_tracker.animate.set_value(1),  # R = 0.1 when scale = 1
            run_time=1.0
        )  # ⏱️ t = 1:58.00
        self.wait(1.0)  # ⏱️ t = 1:59.00
        
        # Make V = 110 V an updater
        V_tracker = ValueTracker(110)  # Start at 110 V
        V_value_text_pos = V_value_text.get_center()
        
        # Remove old V_value_text and create updater
        self.remove(V_value_text)
        V_value_text_updater = always_redraw(lambda: TexText(
            f"$V$ $= {int(V_tracker.get_value())} \\text{{ V}}$", t2c={
                "P": GREEN,
                "I": RED_A,
                "$V$": TEAL,
                # "\\text{{ V}}": WHITE,
            },
            font_size=32, 
            color=WHITE
        ).move_to(V_value_text_pos))
        V_value_text_updater[0].set_color(TEAL)  # V in teal
        V_value_text_updater.fix_in_frame()
        self.add(V_value_text_updater)
        
        # self.wait(0.2)
        
        # FlashAround V and show it increment to 100000 V
        self.play(FlashAround(V_value_text_updater, color=YELLOW, stroke_width=3, run_time=1.0))  # ⏱️ t = 2:00.00
        self.wait(2)  # ⏱️ t = 2:01.00
        
        self.play(
            V_tracker.animate.set_value(100000),
            run_time=2.0
        )  # ⏱️ t = 2:03.00
        self.wait(0.5)  # ⏱️ t = 2:05.00
        
        # FlashAround the P/V = I = ... updater and show it recalculate with V = 100000
        # First, we need to make power_IV_final an updater
        P_in_value = 40000  # Current P_in value
        power_IV_final_pos = power_IV_final.get_center()
        
        # self.remove(power_IV_final)
        power_IV_final_updater = always_redraw(lambda: Tex(
            f"\\frac{{P_{{\\text{{in}}}}}}{{V}} = I = {P_in_value / V_tracker.get_value():.2f} \\text{{ A}}",
            font_size=36,
            color=WHITE,
            t2c={
                "P": GREEN,
                "I": RED_A,
                "V": TEAL,
            }
        ).move_to(power_IV_final_pos))
        power_IV_final_updater.fix_in_frame()
        # self.add(power_IV_final_updater)
        
        self.play(FlashAround(power_IV_final_updater, color=YELLOW, stroke_width=3, run_time=1.0))  # ⏱️ t = 2:05.50
        self.play(ReplacementTransform(power_IV_final,power_IV_final_updater))  # ⏱️ t = 2:06.50

        # self.wait(0.3)
        
        # Calculate new I with V = 100000
        # P_in = 40000, V = 100000, so I = 40000/100000 = 0.4 A
        I_new_voltage = P_in_value / 100000  # 40000 / 100000 = 0.4 A
        I_squared_new_voltage = I_new_voltage ** 2  # 0.4² = 0.16
        
        # Update glowdot updater to use new I_squared
        def update_power_glowdot_new_voltage(mob):
            scale = measureline_scale_tracker.get_value()
            R_current = scale * 0.1  # R scales with measureline (1.0 mile = R = 0.1)
            R_current = min(R_current, R_range)  # Clamp to R_range
            P_current = I_squared_new_voltage * R_current
            x = power_axes.coords_to_point(R_current, 0)[0]
            y = power_axes.coords_to_point(0, P_current)[1]
            mob.move_to([x, y, 0])
        
        power_glowdot.clear_updaters()
        power_glowdot.add_updater(update_power_glowdot_new_voltage)
        
        # Update power curve with new I²
        def get_power_curve_new_voltage():
            num_points = 100
            points = []
            for i in range(num_points + 1):
                R = (i / num_points) * R_range
                P = I_squared_new_voltage * R
                x = power_axes.coords_to_point(R, 0)[0]
                y = power_axes.coords_to_point(0, P)[1]
                points.append([x, y, 0])
            return points
        
        power_curve_new_voltage = VMobject()
        power_curve_new_voltage.set_stroke(GREEN, width=3)
        power_curve_new_voltage.set_points_as_corners(get_power_curve_new_voltage())
        power_curve_new_voltage.fix_in_frame()
        
        self.play(
            FadeOut(power_curve),
            FadeIn(power_curve_new_voltage),
            run_time=1.0
        )  # ⏱️ t = 2:07.50
        power_curve = power_curve_new_voltage
        self.wait(1)  # ⏱️ t = 2:08.50
        
        # FlashAround the P = I^2R = ... mobject and show it update to the new calculated value
        self.remove(power_eq_updater_new)
        power_eq_updater_new_voltage = create_power_eq_updater_with_I_squared(I_squared_new_voltage, decimal_places=2)
        power_eq_updater_new_voltage.fix_in_frame()
        power_eq_updater_copy_voltage = power_eq_updater_new.copy()
        self.add(power_eq_updater_copy_voltage)
        
        self.play(FlashAround(power_eq_updater_copy_voltage, color=YELLOW, stroke_width=3, run_time=1.0))  # ⏱️ t = 2:09.50
        # self.wait(0.3)
        
        self.play(
            ReplacementTransform(power_eq_updater_copy_voltage, power_eq_updater_new_voltage),
            run_time=1
        )  # ⏱️ t = 2:10.50
        power_eq_updater_new = power_eq_updater_new_voltage
        self.add(power_eq_updater_new)
        self.wait(5)  # ⏱️ t = 2:11.50
        
        # === PART 10: CIRCUIT OVERLAY WITH TRANSFORMER BOXES ===
        # Create rectangular overlay background
        overlay_background = Rectangle(
            width=10,
            height=4,
            fill_color=BLACK,
            fill_opacity=0.9,
            stroke_color=WHITE,
            stroke_width=2
        )
        overlay_background.fix_in_frame()
        overlay_background.move_to(ORIGIN)
        overlay_background.set_z_index(50)  # Lower z-index so electrons appear in front
        
        # Create circuit centered in overlay (based on commented out section)
        overlay_circuit_center = np.array([0, 0, 0])
        wire_length = 3.5
        wire_spacing = 0.8
        wire_y_top = overlay_circuit_center[1] + wire_spacing/2
        wire_y_bottom = overlay_circuit_center[1] - wire_spacing/2
        wire_x_left = overlay_circuit_center[0] - wire_length/2
        wire_x_right = overlay_circuit_center[0] + wire_length/2
        
        # Create two parallel wires from generator to lightbulb (initially, before transformers)
        # Generator is at wire_x_left-0.5, lightbulb is at wire_x_right+0.3
        generator_x = wire_x_left - 0.5
        lightbulb_x = wire_x_right + 0.3
        
        # Top wire: generator to lightbulb (left to right)
        overlay_top_wire_initial = Line(
            start=np.array([generator_x, wire_y_top, 0]),
            end=np.array([lightbulb_x, wire_y_top, 0]),
            stroke_color=WHITE,
            stroke_width=2,
            stroke_opacity=0.8
        )
        overlay_top_wire_initial.fix_in_frame()
        overlay_top_wire_initial.set_z_index(100)
        
        # Bottom wire: lightbulb to generator (right to left)
        overlay_bottom_wire_initial = Line(
            start=np.array([lightbulb_x, wire_y_bottom, 0]),
            end=np.array([generator_x, wire_y_bottom, 0]),
            stroke_color=WHITE,
            stroke_width=2,
            stroke_opacity=0.8
        )
        overlay_bottom_wire_initial.fix_in_frame()
        overlay_bottom_wire_initial.set_z_index(100)
        
        # These will be created when transformers are added
        overlay_top_wire = None
        overlay_bottom_wire = None
        overlay_wire_gen_to_trans1 = None
        overlay_wire_lightbulb_to_trans2 = None
        
        # Create electrons and trails
        num_electrons = 15
        electron_radius = 0.2
        electron_color = BLUE_C
        overlay_wire_electrons = Group()
        overlay_wire_trails = Group()
        overlay_electron_positions = []
        
        # Track whether transformers are present (starts False, becomes True when transformers are added)
        # Use a list to make it mutable in closures
        transformers_present = [False]
        
        def get_overlay_loop_position(t):
            t = t % 1.0
            if not transformers_present[0]:
                # Before transformers: loop along two parallel wires
                # Top wire: generator to lightbulb (left to right), then bottom wire: lightbulb to generator (right to left)
                generator_x = wire_x_left - 0.5
                lightbulb_x = wire_x_right + 0.3
                
                if t < 0.5:  # Top wire: generator to lightbulb (left to right)
                    t_local = t / 0.5
                    x = generator_x + t_local * (lightbulb_x - generator_x)
                    y = wire_y_top
                else:  # Bottom wire: lightbulb to generator (right to left)
                    t_local = (t - 0.5) / 0.5
                    x = lightbulb_x - t_local * (lightbulb_x - generator_x)
                    y = wire_y_bottom
                return np.array([x, y, 0])
            else:
                # After transformers: complete loop along wires only (not through components)
                # Path: generator wire -> top wire (transformer1 to transformer2) -> lightbulb wire -> bottom wire -> back to generator wire
                generator_x = wire_x_left - 0.5 - 1.5  # Generator shifted left
                transformer1_x = wire_x_left - 0.2
                transformer2_x = wire_x_right + 0.2
                lightbulb_x = wire_x_right + 0.3 + 1.5  # Lightbulb shifted right
                
                # Calculate segment lengths for proper distribution
                seg1_len = abs(transformer1_x - generator_x)  # Generator wire to transformer1 connection point
                seg2_len = abs(transformer2_x - transformer1_x)  # Top wire length (transformer1 to transformer2)
                seg3_len = abs(lightbulb_x - transformer2_x)  # Transformer2 connection point to lightbulb wire
                seg4_len = abs(lightbulb_x - generator_x)  # Bottom wire (lightbulb to generator)
                total_len = seg1_len + seg2_len + seg3_len + seg4_len
                
                # Normalize to get segment fractions
                seg1_frac = seg1_len / total_len
                seg2_frac = seg2_len / total_len
                seg3_frac = seg3_len / total_len
                seg4_frac = seg4_len / total_len
                
                # Determine which segment we're on
                if t < seg1_frac:  # Generator wire to transformer1 connection point (top wire)
                    t_local = t / seg1_frac
                    x = generator_x + t_local * (transformer1_x - generator_x)
                    y = wire_y_top  # Aligned with top wire
                elif t < seg1_frac + seg2_frac:  # Top wire: transformer1 to transformer2
                    t_local = (t - seg1_frac) / seg2_frac
                    x = transformer1_x + t_local * (transformer2_x - transformer1_x)
                    y = wire_y_top
                elif t < seg1_frac + seg2_frac + seg3_frac:  # Transformer2 connection point to lightbulb (top wire)
                    t_local = (t - seg1_frac - seg2_frac) / seg3_frac
                    x = transformer2_x + t_local * (lightbulb_x - transformer2_x)
                    y = wire_y_top  # Stays on top wire until lightbulb
                else:  # Bottom wire: lightbulb back to generator
                    t_local = (t - seg1_frac - seg2_frac - seg3_frac) / seg4_frac
                    x = lightbulb_x - t_local * (lightbulb_x - generator_x)
                    y = wire_y_bottom  # On bottom wire for return path
                return np.array([x, y, 0])
        
        # COMMENTED OUT: Electrons and trails in inset
        # for i in range(num_electrons):
        #     t_base = i / num_electrons
        #     electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=5.0)
        #     electron.move_to(get_overlay_loop_position(t_base))
        #     electron.fix_in_frame()
        #     electron.set_z_index(200)  # Very high z-index to appear in front of overlay
        #     overlay_wire_electrons.add(electron)
        #     overlay_electron_positions.append({'t': t_base})
        #     
        #     trail = TracingTail(
        #         electron,
        #         time_traced=1.5,
        #         stroke_width=(0, 4),
        #         stroke_opacity=(0, 0.8),
        #         stroke_color=electron_color
        #     )
        #     trail.fix_in_frame()
        #     trail.set_z_index(199)  # Very high z-index to appear in front of overlay
        #     overlay_wire_trails.add(trail)
        
        # Generator rectangle on the left
        overlay_generator_rect = Rectangle(
            width=1.6,
            height=1.2,
            fill_color=GREY_D,
            fill_opacity=1.0,
            stroke_color=WHITE,
            stroke_width=2
        )
        overlay_generator_rect.move_to(np.array([wire_x_left-0.5, overlay_circuit_center[1], 0]))
        overlay_generator_rect.fix_in_frame()
        overlay_generator_rect.set_z_index(103)
        
        overlay_generator_text = TexText("Generator", font_size=28, color=WHITE)
        overlay_generator_text.fix_in_frame()
        overlay_generator_text.move_to(overlay_generator_rect.get_center())
        overlay_generator_text.set_z_index(104)
        
        # Lightbulb on the right
        lightbulb_radius = 0.55
        overlay_lightbulb_circle = Circle(
            radius=lightbulb_radius,
            stroke_color=WHITE,
            stroke_width=3,
            fill_color='#111111',
            # fill_opacity=1.0
        )
        overlay_lightbulb_cross_1 = Line(
            start=np.array([-0.35, -0.35, 0]),
            end=np.array([0.35, 0.35, 0]),
            stroke_width=3,
            color=WHITE
        )
        overlay_lightbulb_cross_2 = Line(
            start=np.array([-0.35, 0.35, 0]),
            end=np.array([0.35, -0.35, 0]),
            stroke_width=3,
            color=WHITE
        )
        overlay_lightbulb = VGroup(overlay_lightbulb_circle, overlay_lightbulb_cross_1, overlay_lightbulb_cross_2)
        overlay_lightbulb.move_to(np.array([wire_x_right+0.3, overlay_circuit_center[1], 0]))
        overlay_lightbulb.fix_in_frame()
        overlay_lightbulb.set_z_index(103)
        
        # Yellow glow for lightbulb - concentric circles like Capacitance2
        overlay_lightbulb_glow = VGroup()
        num_glow_layers = 8
        max_glow_radius = 1.0
        
        for i in range(num_glow_layers):
            # Create concentric circles that fade outward
            t = i / num_glow_layers
            radius = t * max_glow_radius
            # Opacity fades from center outward (using exponential falloff)
            base_opacity = np.exp(-t * 2.5)  # Exponential fade from center
            
            glow_layer = Circle(
                radius=radius,
                stroke_color=YELLOW,
                stroke_width=0,
            fill_color=YELLOW,
                fill_opacity=base_opacity
            )
            glow_layer.move_to(overlay_lightbulb.get_center())
            glow_layer.fix_in_frame()
            overlay_lightbulb_glow.add(glow_layer)
        
        # Add bright center dot
        center_glow = Circle(
            radius=0.15,
            fill_color=YELLOW,
            fill_opacity=1.0,
            stroke_width=0
        )
        center_glow.move_to(overlay_lightbulb.get_center())
        center_glow.fix_in_frame()
        overlay_lightbulb_glow.add(center_glow)
        overlay_lightbulb_glow.set_z_index(102)
        
        # Add updater to keep glow centered on lightbulb
        def update_lightbulb_glow(mob):
            center = overlay_lightbulb.get_center()
            for layer in mob:
                layer.move_to(center)
        overlay_lightbulb_glow.add_updater(update_lightbulb_glow)
        
        # Time tracker for electron movement
        overlay_wire_time_tracker = ValueTracker(0)
        dc_speed = 0.1
        
        def update_overlay_wire_electrons(mob, dt):
            overlay_wire_time_tracker.increment_value(dt)
            t = overlay_wire_time_tracker.get_value()
            
            # Set z_index on the Group itself
            mob.set_z_index(200)
            
            for i, electron in enumerate(mob):
                pos_info = overlay_electron_positions[i]
                t_base = pos_info['t']
                t_current = (t_base + dc_speed * t) % 1.0
                new_pos = get_overlay_loop_position(t_current)
                electron.move_to(new_pos)
                electron.set_z_index(200)  # Maintain high z-index during movement
        
        def update_overlay_wire_trails_z_index(mob, dt):
            # Continuously maintain z_index on trails Group and all submobjects
            mob.set_z_index(199)
            for trail in mob:
                trail.set_z_index(199)
        
        # COMMENTED OUT: Add updater to electrons
        # overlay_wire_electrons.add_updater(update_overlay_wire_electrons)
        
        # COMMENTED OUT: Add updater to trails to maintain z_index
        # overlay_wire_trails.add_updater(update_overlay_wire_trails_z_index)
        
        # COMMENTED OUT: Set very high z-index for electrons and trails to ensure they're on top
        # Set z_index on each submobject individually and on Groups
        # overlay_wire_electrons.set_z_index(200)
        # overlay_wire_trails.set_z_index(199)
        # for electron in overlay_wire_electrons:
        #     electron.set_z_index(200)
        # for trail in overlay_wire_trails:
        #     trail.set_z_index(199)
        
        # Fade in overlay with circuit - add electrons and trails after overlay background
        self.play(
            DrawBorderThenFill(overlay_background),
            DrawBorderThenFill(overlay_top_wire_initial),
            DrawBorderThenFill(overlay_bottom_wire_initial),
            DrawBorderThenFill(overlay_generator_rect),
            FadeInByLetter(overlay_generator_text),
            DrawBorderThenFill(overlay_lightbulb),
            FadeIn(overlay_lightbulb_glow),
            run_time=1.5
        )  # ⏱️ t = 2:16.50
        # COMMENTED OUT: Add electrons and trails LAST to ensure they render on top of everything
        # Remove them first if they're already in the scene, then add them back
        # self.remove(overlay_wire_electrons, overlay_wire_trails)
        # self.add(overlay_wire_electrons)
        # self.add(overlay_wire_trails)
        self.wait(1.5)  # ⏱️ t = 2:18.00
        
        # Transform to add two black boxes with voltage labels
        # Move generator left, add first transformer box
        transformer_box_1 = Rectangle(
            width=1.2,
            height=1.0,
            fill_color=BLACK,
            fill_opacity=1.0,
            stroke_color=WHITE,
            stroke_width=2
        )
        transformer_box_1.move_to(np.array([wire_x_left-0.2, overlay_circuit_center[1], 0]))
        transformer_box_1.fix_in_frame()
        transformer_box_1.set_z_index(103)
        
        transformer_label_1 = TexText(r"110 V to \\ 100000 V", font_size=20, color=WHITE)
        transformer_label_1.fix_in_frame()
        transformer_label_1.move_to(transformer_box_1.get_center())
        transformer_label_1.set_z_index(104)
        
        # Move lightbulb right, add second transformer box
        transformer_box_2 = Rectangle(
            width=1.2,
            height=1.0,
            fill_color=BLACK,
            fill_opacity=1.0,
            stroke_color=WHITE,
            stroke_width=2
        )
        transformer_box_2.move_to(np.array([wire_x_right+0.2, overlay_circuit_center[1], 0]))
        transformer_box_2.fix_in_frame()
        transformer_box_2.set_z_index(103)
        
        transformer_label_2 = TexText(r"100000 V to \\ 110 V", font_size=20, color=WHITE)
        transformer_label_2.fix_in_frame()
        transformer_label_2.move_to(transformer_box_2.get_center())
        transformer_label_2.set_z_index(104)
        
        # Create wires for transformer connections
        # Wire from generator to transformer 1 (aligned with top wire)
        generator_x_new = wire_x_left - 0.5 - 1.5
        transformer1_x = wire_x_left - 0.2
        overlay_wire_gen_to_trans1 = Line(
            start=np.array([generator_x_new, wire_y_top, 0]),
            end=np.array([transformer1_x, wire_y_top, 0]),
            stroke_color=WHITE,
            stroke_width=2,
            stroke_opacity=0.8
        )
        overlay_wire_gen_to_trans1.fix_in_frame()
        overlay_wire_gen_to_trans1.set_z_index(100)
        
        # Wire from transformer 2 to lightbulb (aligned with top wire)
        transformer2_x = wire_x_right + 0.2
        lightbulb_x_new = wire_x_right + 0.3 + 1.5
        overlay_wire_lightbulb_to_trans2 = Line(
            start=np.array([transformer2_x, wire_y_top, 0]),
            end=np.array([lightbulb_x_new, wire_y_top, 0]),
            stroke_color=WHITE,
            stroke_width=2,
            stroke_opacity=0.8
        )
        overlay_wire_lightbulb_to_trans2.fix_in_frame()
        overlay_wire_lightbulb_to_trans2.set_z_index(100)
        
        # Create top wire connecting transformers (aligned with other top wires)
        overlay_top_wire = Line(
            start=np.array([transformer1_x, wire_y_top, 0]),
            end=np.array([transformer2_x, wire_y_top, 0]),
            stroke_color=WHITE,
            stroke_width=2,
            stroke_opacity=0.8
        )
        overlay_top_wire.fix_in_frame()
        overlay_top_wire.set_z_index(100)
        
        # Bottom wire: lightbulb back to generator (aligned with bottom wire)
        overlay_bottom_wire = Line(
            start=np.array([lightbulb_x_new, wire_y_bottom, 0]),
            end=np.array([generator_x_new, wire_y_bottom, 0]),
            stroke_color=WHITE,
            stroke_width=2,
            stroke_opacity=0.8
        )
        overlay_bottom_wire.fix_in_frame()
        overlay_bottom_wire.set_z_index(100)
        
        # Update transformers_present flag - electrons will automatically follow new path via updater
        transformers_present[0] = True
        
        # COMMENTED OUT: Update electron positions to match new path (no need to recreate, just update positions)
        # The updater will automatically use the new path since transformers_present[0] is now True
        # for i, electron in enumerate(overlay_wire_electrons):
        #     pos_info = overlay_electron_positions[i]
        #     t_base = pos_info['t']
        #     new_pos = get_overlay_loop_position(t_base)
        #     electron.move_to(new_pos)
        
            # Transform wires: fade out old wires and fade in new wires
        self.play(
            overlay_generator_rect.animate.shift(LEFT * 1.5),
            overlay_generator_text.animate.shift(LEFT * 1.5),
            overlay_lightbulb.animate.shift(RIGHT * 1.5),
            overlay_lightbulb_glow.animate.shift(RIGHT * 1.5),
            FadeOut(overlay_top_wire_initial),
            FadeOut(overlay_bottom_wire_initial),
            DrawBorderThenFill(overlay_wire_gen_to_trans1),
            DrawBorderThenFill(overlay_wire_lightbulb_to_trans2),
            DrawBorderThenFill(overlay_top_wire),
            DrawBorderThenFill(overlay_bottom_wire),
            DrawBorderThenFill(transformer_box_1),
            FadeInByLetter(transformer_label_1),
            DrawBorderThenFill(transformer_box_2),
            FadeInByLetter(transformer_label_2),
            run_time=2.0
        )  # ⏱️ t = 2:19.50
        
        # Electrons and trails are already in the scene, they'll continue following the new path via updater
        self.wait(5)  # ⏱️ t = 2:21.50
        
        # Fade out overlay and everything in it
        # COMMENTED OUT: overlay_wire_electrons.clear_updaters()
        fade_out_list = [
            overlay_background,
            # COMMENTED OUT: overlay_wire_electrons,
            # COMMENTED OUT: overlay_wire_trails,
            overlay_generator_rect,
            overlay_generator_text,
            overlay_lightbulb,
            overlay_lightbulb_glow,
            transformer_box_1,
            transformer_label_1,
            transformer_box_2,
            transformer_label_2
        ]
        # Add wires if they exist
        if overlay_top_wire is not None:
            fade_out_list.append(overlay_top_wire)
        if overlay_bottom_wire is not None:
            fade_out_list.append(overlay_bottom_wire)
        if overlay_wire_gen_to_trans1 is not None:
            fade_out_list.append(overlay_wire_gen_to_trans1)
        if overlay_wire_lightbulb_to_trans2 is not None:
            fade_out_list.append(overlay_wire_lightbulb_to_trans2)
        if overlay_top_wire_initial is not None:
            fade_out_list.append(overlay_top_wire_initial)
        if overlay_bottom_wire_initial is not None:
            fade_out_list.append(overlay_bottom_wire_initial)
        
        self.play(*[FadeOut(mob) for mob in fade_out_list], run_time=1)  # ⏱️ t = 2:26.50
        # self.wait(0.5)
        
        power_eq_updater_new_copy = power_eq_updater_new.copy()
        power_IV_final_updater_copy = power_IV_final_updater.copy()
        V_value_text_updater_copy = V_value_text_updater.copy()
        self.add(power_eq_updater_new_copy,power_IV_final_updater_copy,V_value_text_updater_copy)
        self.remove(power_eq_updater_new,power_IV_final_updater,V_value_text_updater)
        
        # === PART 11: EDISON AND POWER STATIONS ===
        # Fade out everything on RHS (graphs, equations, etc.)
        rhs_items = Group(
            power_axes, power_axes_labels, power_curve, power_glowdot,
            power_supplied_text, P_value_text, V_value_text_updater_copy,
            power_IV_final_updater_copy, power_eq_updater_new_copy,
            tick_mark, tick_label, tick_mark2, tick_label2
        )
        self.play(FadeOut(rhs_items), run_time=1)  # ⏱️ t = 2:27.50
        # self.wait(0.5)
        
        # Fade back in Edison image and label
        self.play(FadeIn(edison_image), FadeIn(edison_caption), run_time=1.0)  # ⏱️ t = 2:28.50
        self.wait(7.5)  # ⏱️ t = 2:29.50
        
        # Fade out glowdots cluster, measureline, and measureline_label
        # Make copies of updater mobjects so we can animate them out
        measureline.clear_updaters()
        measureline_label.clear_updaters()

        measureline_copy = measureline.copy()
        measureline_label_copy = measureline_label.copy()
        self.add(measureline_copy, measureline_label_copy)
        self.remove(measureline, measureline_label)
        
        self.play(
            FadeOut(glowdots_cluster),
            FadeOut(measureline_copy),
            FadeOut(measureline_label_copy),
            run_time=1
        )  # ⏱️ t = 2:37.00
        self.wait(0.5)  # ⏱️ t = 2:38.00
        
        # Fade in all power stations on the image
        self.play(FadeIn(power_stations_grid), run_time=1.5)  # ⏱️ t = 2:38.50
        self.wait(0.5)  # ⏱️ t = 2:40.00
        
        # Fade in all glowdots (lights)
        self.play(FadeIn(all_glowdots), run_time=1.5)  # ⏱️ t = 2:40.50
        self.wait(4.5)  # ⏱️ t = 2:42.00
        
        # Write text about 4 million power stations
        power_stations_text = TexText(r"``Just make hundreds of \\ power stations''", 
                                     font_size=28, color=WHITE)
        power_stations_text.fix_in_frame()
        power_stations_text.next_to(edison_image, DOWN, buff=0.5)
        self.play(FadeInByLetter(power_stations_text), run_time=2.0)  # ⏱️ t = 2:46.50
        self.wait(3)  # ⏱️ t = 2:48.50
        
        # Fade in Nikola Tesla image next to Edison
        tesla_image = ImageMobject("NikolaTesla.jpeg")
        tesla_image.fix_in_frame()
        tesla_image.set_height(3)
        tesla_image.move_to(np.array([5.5, 1.75, 0]))  # Next to Edison
        
        # Tesla caption
        tesla_caption = TexText("Nikola Tesla", font_size=32, color=WHITE)
        tesla_caption.fix_in_frame()
        tesla_caption.next_to(tesla_image, UP, buff=0.2)
        
        # "not necessary" text below Tesla image
        not_necessary_text = TexText(r"``Not necessary''", font_size=28, color=WHITE)
        not_necessary_text.fix_in_frame()
        not_necessary_text.next_to(tesla_image, DOWN, buff=0.5)
        
        self.play(
            FadeIn(tesla_image),
            FadeIn(tesla_caption),
            FadeInByLetter(not_necessary_text),
            run_time=1.5
        )  # ⏱️ t = 2:51.50
        # self.wait(1.0)
        
        # Fade out around 85% of power stations, keeping glowdots the same
        # Get all power stations and randomly select 85% to fade out
        import random
        power_stations_list = list(power_stations_grid)
        random.shuffle(power_stations_list)
        num_to_fade = int(len(power_stations_list) * 0.85)
        power_stations_to_fade = power_stations_list[:num_to_fade]
        power_stations_to_keep = power_stations_list[num_to_fade:]
        
        # Use *FadeOut for multiple mobjects instead of FadeOut on a Group
        self.play(*[FadeOut(station) for station in power_stations_to_fade], run_time=1.5)  # ⏱️ t = 2:53.00
        self.wait(1.0)  # ⏱️ t = 2:54.50
        
        # Finally, animate out everything in the scene (including Tesla image and labels)
        remaining_mobjects = list(self.mobjects)
        self.play(*[FadeOut(mob) for mob in remaining_mobjects], run_time=1.5)  # ⏱️ t = 2:55.50
        self.wait(0.5)  # ⏱️ t = 2:57.00
        
        # === PART 9: WIRE CIRCUIT WITH ELECTRONS (COMMENTED OUT) ===
        r"""
        # Position in lower right corner
        circuit_center = np.array([4, -2.5, 0])
        wire_length = 3.5
        wire_spacing = 0.8
        wire_y_top = circuit_center[1] + wire_spacing/2
        wire_y_bottom = circuit_center[1] - wire_spacing/2
        wire_x_left = circuit_center[0] - wire_length/2
        wire_x_right = circuit_center[0] + wire_length/2
        
        # Create two parallel wires (practically invisible)
        top_wire = Line(
            start=np.array([wire_x_left, wire_y_top, 0]),
            end=np.array([wire_x_right, wire_y_top, 0]),
            stroke_color=WHITE,
            stroke_width=1,
            stroke_opacity=0.05  # Practically invisible
        )
        top_wire.fix_in_frame()
        
        bottom_wire = Line(
            start=np.array([wire_x_right, wire_y_bottom, 0]),
            end=np.array([wire_x_left, wire_y_bottom, 0]),
            stroke_color=WHITE,
            stroke_width=1,
            stroke_opacity=0.05  # Practically invisible
        )
        bottom_wire.fix_in_frame()
        
        # Create electrons and trails
        num_electrons = 15
        electron_radius = 0.2
        electron_color = BLUE_C
        wire_electrons = Group()
        wire_trails = Group()
        electron_positions = []
        
        # Function to get position along the wires
        # t goes from 0 to 1: 0-0.5 = top wire left->right, 0.5-1 = bottom wire right->left
        def get_loop_position(t):
            t = t % 1.0
            if t < 0.5:  # Top wire: left to right
                t_local = t / 0.5
                x = wire_x_left + t_local * (wire_x_right - wire_x_left)
                y = wire_y_top
            else:  # Bottom wire: right to left
                t_local = (t - 0.5) / 0.5
                x = wire_x_right - t_local * (wire_x_right - wire_x_left)
                y = wire_y_bottom
            return np.array([x, y, 0])
        
        # Create electrons distributed along the loop
        for i in range(num_electrons):
            t_base = i / num_electrons
            electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=5.0)
            electron.move_to(get_loop_position(t_base))
            electron.fix_in_frame()
            electron.set_z_index(5)  # Lower z-index so generator/lightbulb appear in front
            wire_electrons.add(electron)
            electron_positions.append({'t': t_base})
            
            trail = TracingTail(
                electron,
                time_traced=1.5,
                stroke_width=(0, 4),
                stroke_opacity=(0, 0.8),
                stroke_color=electron_color
            )
            trail.fix_in_frame()
            trail.set_z_index(4)  # Trails behind electrons
            wire_trails.add(trail)
        
        wire_electrons.set_z_index(5)
        wire_trails.set_z_index(4)
        
        # Time tracker for electron movement
        wire_time_tracker = ValueTracker(0)
        dc_speed = 0.1  # Speed of electron flow
        
        # Updater for electrons (DC flow)
        def update_wire_electrons(mob, dt):
            wire_time_tracker.increment_value(dt)
            t = wire_time_tracker.get_value()
            
            for i, electron in enumerate(mob):
                pos_info = electron_positions[i]
                t_base = pos_info['t']
                t_current = (t_base + dc_speed * t) % 1.0
                new_pos = get_loop_position(t_current)
                electron.move_to(new_pos)
        
        wire_electrons.add_updater(update_wire_electrons)
        
        # Generator rectangle on the left
        generator_rect = Rectangle(
            width=1.6,
            height=1.2,
            fill_color=GREY_D,
            fill_opacity=1.0,  # Fully opaque
            stroke_color=WHITE,
            stroke_width=2
        )
        generator_rect.move_to(np.array([wire_x_left-0.5, circuit_center[1], 0]))
        generator_rect.fix_in_frame()
        generator_rect.set_z_index(20)  # High z-index to appear in front of electrons
        
        generator_text = TexText("Generator", font_size=28, color=WHITE)
        generator_text.fix_in_frame()
        generator_text.move_to(generator_rect.get_center())
        generator_text.set_z_index(21)  # Even higher to appear in front of rectangle
        
        # Lightbulb on the right
        lightbulb_radius = 0.55
        lightbulb_circle = Circle(
            radius=lightbulb_radius,
            stroke_color=WHITE,
            stroke_width=3,
            fill_color='#111111',
            fill_opacity=1.0  # Fully opaque
        )
        lightbulb_cross_1 = Line(
            start=np.array([-0.35, -0.35, 0]),
            end=np.array([0.35, 0.35, 0]),
            stroke_width=3,
            color=WHITE  # Black cross on white circle
        )
        lightbulb_cross_2 = Line(
            start=np.array([-0.35, 0.35, 0]),
            end=np.array([0.35, -0.35, 0]),
            stroke_width=3,
            color=WHITE  # Black cross on white circle
        )
        lightbulb = VGroup(lightbulb_circle, lightbulb_cross_1, lightbulb_cross_2)
        lightbulb.move_to(np.array([wire_x_right+0.3, circuit_center[1], 0]))
        lightbulb.fix_in_frame()
        lightbulb.set_z_index(20)  # High z-index to appear in front of electrons
        
        # Yellow glow for lightbulb (annulus)
        lightbulb_glow = Annulus(
            inner_radius=lightbulb_radius,
            outer_radius=lightbulb_radius + 0.3,
            fill_color=YELLOW,
            fill_opacity=0.4,
            stroke_width=0
        )
        lightbulb_glow.move_to(lightbulb.get_center())
        lightbulb_glow.fix_in_frame()
        lightbulb_glow.set_z_index(19)  # Behind lightbulb but in front of electrons
        
        # P = I^2R equation above the circuit
        power_eq = Tex(r"P = I^2 R", font_size=42, color=WHITE,
            t2c={
                "P": GREEN,
                "I": RED_A,
                "R": PURPLE,
            })
        power_eq.fix_in_frame()
        power_eq.move_to(np.array([circuit_center[0], circuit_center[1] + 1.2, 0]))
        
        # Fade in wires, electrons, generator, lightbulb, and equation
        self.play(
            FadeIn(top_wire),
            FadeIn(bottom_wire),
            FadeIn(wire_electrons),
            FadeIn(generator_rect),
            FadeIn(generator_text),
            DrawBorderThenFill(lightbulb),
            FadeIn(lightbulb_glow),
            run_time=1.5
        )  # ⏱️ t = 2:57.50
        
        # Add trails
        self.add(wire_trails)
        
        # Fade in equation by letter
        self.play(FadeInByLetter(power_eq), run_time=2.0)  # ⏱️ t = 2:59.00
        self.wait(2.0)  # ⏱️ t = 3:01.00
        
        # Wire becomes red hot and lightbulb glow disappears
        red_hot_color = "#FF4500"  # Orange-red color
        self.play(
            top_wire.animate.set_stroke(color=red_hot_color, opacity=0.8),
            bottom_wire.animate.set_stroke(color=red_hot_color, opacity=0.8),
            FadeOut(lightbulb_glow),
            run_time=2.0
        )  # ⏱️ t = 3:03.00
        self.wait(1.5)  # ⏱️ t = 3:05.00
        
        # Write R ~ 3 Ω below the wire animation
        resistance_text = TexText(r"$R \sim 3$ $\Omega$", font_size=32, color=WHITE)
        resistance_text.fix_in_frame()
        resistance_text.move_to(np.array([circuit_center[0], circuit_center[1] - 0.8, 0]))
        self.play(FadeInByLetter(resistance_text), run_time=1.5)  # ⏱️ t = 3:06.50
        self.wait(1.0)  # ⏱️ t = 3:08.00
        """





        # # Remove updaters
        # measureline.clear_updaters()
        # measureline_label.clear_updaters()
        
        # self.wait(0.5)

        # measureline_copy = measureline.copy()
        # measureline_label_copy = measureline_label.copy()
        # self.remove(measureline,measureline_label)
        
        # # Fade out square, glowdots cluster, measureline, and label
        # self.play(
        #     FadeOut(power_station_square),
        #     FadeOut(glowdots_cluster),
        #     FadeOut(measureline_copy),
        #     FadeOut(measureline_label_copy),
        #     run_time=1.0
        # )
        # self.wait(0.5)




class ACContext3(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        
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
        num_electrons = 20
        electron_radius = 0.08
        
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
                # Map to coil spiral from 0.1 to 0.9 (the actual spiral part, excluding extensions)
                # t=0.1 is where the spiral starts (after bottom extension)
                # t=0.9 is where the spiral ends (before top extension)
                coil_t = 0.1 + t_local * 0.8  # Maps to 0.1 to 0.9 (the full spiral part)
                return get_spiral_point(coil_t, 'left')
        
        buffer_zone = 0.02
        t_min = buffer_zone
        t_max = 1.0 - buffer_zone
        
        for i in range(num_electrons):
            if num_electrons > 1:
                t = t_min + (i / (num_electrons - 1)) * (t_max - t_min)
            else:
                t = 0.5
            
            electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=5.0)
            electron.move_to(get_electron_path_point(t))
            electron.apply_depth_test()
            primary_electrons.add(electron)
            primary_electron_positions.append({'t': t})
            
            trail = TracingTail(
                electron,
                time_traced=0.5,
                stroke_width=(0, 6),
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
        
        def get_secondary_electron_path_point(t):
            if t < 0.05:
                # Segment 1: Coil top (t=0.9) → Extension end (t=1.0) → Extension start (right_top_extension_start)
                # This covers the extension wire from the coil top all the way to where the main wire begins
                t_local = t / 0.05  # 0.0 to 1.0 within this segment (5% of path for smooth transition)
                # Start at the actual coil top (where spiral ends, t=0.9 in spiral function)
                coil_top = get_spiral_point(0.9, 'right')  # This is the actual end of the spiral (before top extension)
                # End at the extension start (which is actually the extension end point, where main wire begins)
                end = right_top_extension_start  # This is get_spiral_point(1.0, 'right'), the extension end
                return coil_top + (end - coil_top) * t_local
            elif t < 0.15:
                # Top extension end -> top right wire (going right)
                t_local = (t - 0.05) / 0.10
                start = right_top_extension_end
                end = right_top_wire_end
                return start + (end - start) * t_local
            elif t < 0.25:
                # Top right wire -> vertical wire (going down)
                t_local = (t - 0.15) / 0.10
                start = right_top_wire_end
                end = right_bottom_wire_end
                return start + (end - start) * t_local
            elif t < 0.35:
                # Vertical wire -> bottom right wire (going left)
                t_local = (t - 0.25) / 0.10
                start = right_bottom_wire_end
                end = right_bottom_extension_end
                return start + (end - start) * t_local
            elif t < 0.40:
                # Segment 6: Bottom extension end → Coil bottom (extension wire to coil)
                t_local = (t - 0.35) / 0.05  # 0.0 to 1.0 within this segment
                start = right_bottom_extension_end
                end = right_bottom_extension_start  # Coil bottom
                return start + (end - start) * t_local
            else:
                # Segment 7: Coil bottom → Coil top (spiral through coil, ends at t=0.9 to connect to Segment 1)
                t_local = (t - 0.40) / 0.60  # 0.0 to 1.0 within this segment
                # Map to coil spiral from 0.1 to 0.9 (the actual spiral part, excluding extensions)
                # t=0.1 is where the spiral starts (after bottom extension)
                # t=0.9 is where the spiral ends (before top extension)
                coil_t = 0.1 + t_local * 0.8  # Maps to 0.1 to 0.9 (the full spiral part)
                return get_spiral_point(coil_t, 'right')
        
        # Create secondary electrons along the path
        for i in range(num_electrons):
            if num_electrons > 1:
                t = t_min + (i / (num_electrons - 1)) * (t_max - t_min)
            else:
                t = 0.5
            
            electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=5.0)
            electron.move_to(get_secondary_electron_path_point(t))
            electron.apply_depth_test()
            secondary_electrons.add(electron)
            secondary_electron_positions.append({'t': t})
            
            trail = TracingTail(
                electron,
                time_traced=0.5,
                stroke_width=(0, 6),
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
        
        # Define secondary_current_tracker early so updater can access it
        secondary_current_tracker = ValueTracker(0.0)  # -1 to 1: negative = left, positive = right
        
        def update_secondary_electrons(mob, dt):
            current_switch_state = switch_is_closed.get_value()
            switch_changed = (current_switch_state != previous_switch_state[0])
            previous_switch_state[0] = current_switch_state
            
            # Check if current is near zero - if so, stop moving electrons but keep their positions
            current_value = abs(secondary_current_tracker.get_value())
            if current_value < 0.01:  # Current is essentially zero
                # Don't reset positions - keep electrons where they are
                return
            
            # Only move electrons when switch state changes (current is changing)
            if switch_changed:
                # Save current positions as the starting point for this movement cycle
                movement_start_positions[:] = current_electron_positions[:]
                # Start tracking time from 0
                secondary_time_tracker.set_value(0)
                secondary_time_tracker.increment_value(dt)
            elif secondary_time_tracker.get_value() > 0:
                # Continue movement for a brief period after change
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
        num_tail_segments = 10
        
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
            
            # Update tracing tail
            # Clear existing tail segments
            meter_tail_segments.remove(*meter_tail_segments.submobjects)
            
            # Only show tail when moving away from center (not when returning)
            abs_current = abs(current_value)
            abs_previous = abs(previous_current_value[0])
            
            # Show tail if current position is further from center than previous, or if at center
            # Don't show tail when moving back toward center
            if abs_current > abs_previous or abs_current < 0.01:
                # Moving away from center or at center - show tail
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
                            # Brightest at the bar, fading to center
                            opacity = (1.0 - t_end) ** 1.5
                            
                            # Color gradient: interpolate from center color (YELLOW) to bar color
                            color_t = t_end  # Closer to bar = more bar color
                            if current_value < 0:
                                segment_color = interpolate_color(YELLOW, RED, color_t)
                            elif current_value > 0:
                                segment_color = interpolate_color(YELLOW, GREEN, color_t)
                            else:
                                segment_color = YELLOW
                            
                            # Create tail segment as a thin rectangle
                            segment_width = 0.02
                            segment = Rectangle(
                                width=segment_width,
                                height=current_bar_height * 0.6,  # Slightly smaller than bar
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
        wire_line_width = 0.025  # Thin white lines (4 times thinner than original 0.1)
        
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
        # Add trails to scene (they update automatically) - same as ACContext1NEW
        self.add(primary_trails)
        self.add(secondary_trails)
        
        # Add electrons to scene first (they update automatically)
        # self.add(primary_electrons)
        # self.add(secondary_electrons)
        
            # FadeIn(core_mesh),
            # FadeIn(all_wires_left),
        self.play(
            *[DrawMeshThenFill3D(bar) for bar in iron_core],
            FadeIn(primary_wire_tubes),
            FadeIn(secondary_wire_tubes),
            FadeIn(primary_electrons),
            FadeIn(secondary_electrons),
            FadeIn(switch_group),
            FadeIn(battery),
            FadeIn(right_loop),
            FadeIn(Group(meter_rect, meter_label, measurer_background, current_bar_initial)),
            FadeIn(left_wire_lines),
            FadeIn(right_wire_lines),
            run_time=2.0
        )  # ⏱️ t = 0:00.00
        # Fade out initial bar and fade in actual bar
        self.play(
            FadeOut(current_bar_initial),
            FadeIn(current_bar),
            run_time=0.5
        )  # ⏱️ t = 0:02.00
        self.wait(1.0)  # ⏱️ t = 0:02.50
        
        # 2. HazeAround components
        self.play(HazeAround(primary_wire_tubes, run_time=1.0))  # ⏱️ t = 0:03.50
        self.wait(0.3)  # ⏱️ t = 0:04.50
        self.play(HazeAround(secondary_wire_tubes, run_time=1.0))  # ⏱️ t = 0:04.80
        self.wait(0.3)  # ⏱️ t = 0:05.80
        self.play(HazeAround(iron_core, run_time=1.0))  # ⏱️ t = 0:06.10
        self.wait(0.3)  # ⏱️ t = 0:07.10
        self.play(HazeAround(battery, run_time=1.0))  # ⏱️ t = 0:07.40
        self.wait(0.3)  # ⏱️ t = 0:08.40
        # Generator rectangle (battery acts as generator)
        # self.play(HazeAround(battery, haze_color=ORANGE, run_time=1.0))
        self.wait(1.0)  # ⏱️ t = 0:08.70
        
        # 3. Close switch and show DC current flowing
        # Rotate rod and second sphere around first sphere
        self.play(
            Rotate(switch_rod, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            Rotate(switch_sphere2, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            run_time=0.5
        )  # ⏱️ t = 0:09.70
        
        # Brief pause after switch closes
        self.wait(0.1)  # Small pause to allow updater to detect change  # ⏱️ t = 0:10.20
        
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
                run_time=spike_duration / 2
            )  # ⏱️ t = 0:10.30
        self.play(
                secondary_current_tracker.animate.set_value(0),
                run_time=spike_duration / 2
            )  # ⏱️ t = 0:11.30
        
        # Make meter bar disappear (fade out) after spike
        # self.play(
        #     FadeOut(current_bar),
        #     run_time=0.3
        # )
        
        # Continue showing DC current flowing in left coil (while secondary is quiet)
        # Primary electrons continue flowing steadily
        self.wait(2.0)  # ⏱️ t = 0:12.30
        
        # === ANIMATE OUT IRON CORE AND ANIMATE IN MAGNETIC FIELD ===
        # Fade out iron core
        self.play(
            *[FadeOut(bar) for bar in iron_core],
            run_time=1.0
        )  # ⏱️ t = 0:14.30
        self.wait(0.5)  # ⏱️ t = 0:15.30
        
        # === MAGNETIC FIELD ANIMATION (from ACContext1) ===
        # Create magnetic field glowdots along flux lines
        num_concentric_paths = 5  # Reduced from 7 for memory optimization
        field_color = PURPLE_A
        corner_radius_base = 0.2
        
        # Calculate the inner boundary (where the frame is)
        inner_left = transformer_center[0] - frame_size/2 + frame_thickness/2
        inner_right = transformer_center[0] + frame_size/2 - frame_thickness/2
        inner_bottom = transformer_center[1] - frame_size/2 + frame_thickness/2
        inner_top = transformer_center[1] + frame_size/2 - frame_thickness/2
        z = transformer_center[2]
        
        # Calculate spacing between concentric paths
        max_inward_offset = min(
            (inner_right - inner_left) / 2,
            (inner_top - inner_bottom) / 2
        ) * 0.3
        max_outward_offset = min(
            (inner_right - inner_left) / 2,
            (inner_top - inner_bottom) / 2
        ) * 0.3
        
        total_range = max_inward_offset + max_outward_offset
        path_spacing = total_range / 6
        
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
        
        # Create field arrows using FieldArrow3D mobject
        field_arrows = Group()
        num_arrows_per_path = 12  # Reduced from 20 for memory optimization
        arrow_info = []
        
        # Calculate arrow direction based on flux path
        # For a square path, arrows should point along the path direction
        # We'll determine direction based on which side of the square we're on
        
        for path_idx in range(num_concentric_paths):
            for arrow_idx in range(num_arrows_per_path):
                base_t = arrow_idx / num_arrows_per_path
                base_position = get_flux_point(base_t, path_idx)
                
                # Calculate direction along the path (tangent to the path)
                # Use a small offset to get the direction (forward along the path)
                t_offset = 0.01  # Small step forward
                t_next = base_t + t_offset
                if t_next >= 1.0:
                    t_next = t_next - 1.0  # Wrap around
                next_position = get_flux_point(t_next, path_idx)
                direction_vector = next_position - base_position
                if get_norm(direction_vector) > 0.001:
                    path_direction = normalize(direction_vector)
                else:
                    # Fallback: use a default direction
                    path_direction = np.array([1, 0, 0])
                
                # Arrow length when field is at full strength
                arrow_length = 0.3
                
                # Initially, arrow has zero length (no field)
                arrow_end = base_position  # Start with zero length
                
                # Create FieldArrow3D (starts with zero length, invisible)
                field_arrow = FieldArrow3D(
                    start=base_position,
                    end=arrow_end,
                    color=field_color,
                    glowdot_radius=0.12,
                    glow_factor=2.0,
                    tail_width=0.08
                )
                field_arrow.apply_depth_test()
                field_arrow.set_opacity(0.0)  # Start invisible
                field_arrows.add(field_arrow)
                
                arrow_info.append({
                    'arrow': field_arrow,
                    'base_position': base_position,
                    'path_direction': path_direction,  # Direction along the path
                    'arrow_length': arrow_length,
                    'path_index': path_idx,
                    'base_t': base_t
                })
        
        # Track previous switch state for field response
        previous_switch_state_field = [switch_is_closed.get_value()]
        field_time_tracker = ValueTracker(0)
        field_response_duration = 0.6  # Duration of field response to current change
        
        # Updater for magnetic field arrows (responds to DC current changes)
        def update_field_arrows(mob, dt):
            current_switch_state = switch_is_closed.get_value()
            switch_changed = (current_switch_state != previous_switch_state_field[0])
            previous_switch_state_field[0] = current_switch_state
            
            # When current changes (switch opens/closes), field responds briefly
            if switch_changed:
                field_time_tracker.set_value(0)
                field_time_tracker.increment_value(dt)
            elif field_time_tracker.get_value() > 0:
                field_time_tracker.increment_value(dt)
                if field_time_tracker.get_value() > field_response_duration:
                    field_time_tracker.set_value(0)
            
            # Field response: when switch closes, field shifts one way; when opens, shifts other way
            t_field = field_time_tracker.get_value()
            if t_field > 0 and t_field <= field_response_duration:
                # Field responds: positive when closing, negative when opening
                direction = 1.0 if current_switch_state == 1 else -1.0
                # Decay response over time
                response_strength = direction * (1.0 - t_field / field_response_duration)
                # For transient response, use a small oscillation
                field_strength = abs(response_strength) * 0.3  # Scale down for subtle effect
                opacity = min(1.0, t_field / 0.1) * (1.0 - t_field / field_response_duration)  # Fade in then out
            else:
                # Static field when current is steady (DC) - field exists but doesn't move
                # Field is visible when DC current is flowing, invisible when no current
                if current_switch_state == 1:
                    field_strength = 1.0  # Full strength when DC current is flowing
                    opacity = 1.0  # Visible when DC current is flowing (static field)
                else:
                    field_strength = 0.0  # No field when no current
                    opacity = 0.0  # Invisible when no current (no field)
            
            # Update each arrow
            for info in arrow_info:
                arrow = info['arrow']
                base_position = info['base_position']
                path_direction = info['path_direction']
                arrow_length = info['arrow_length']
                
                # Calculate arrow end position based on field strength
                # Arrow points along the path direction
                current_arrow_length = arrow_length * field_strength
                arrow_end = base_position + path_direction * current_arrow_length
                
                # Update arrow to point from base to end
                arrow.put_start_and_end_on(base_position, arrow_end)
                arrow.set_opacity(opacity)
        
        field_arrows.add_updater(update_field_arrows)
        
        # Fade in magnetic field
        self.play(
            FadeIn(field_arrows),
            run_time=2.0
        )  # ⏱️ t = 0:15.80
        
        # Long pause while DC current flows steadily (field is static/invisible)
        self.wait(4.0)  # ⏱️ t = 0:17.80
        
        # 5. Open switch - this stops the current in the left coil
        # Rotate rod and second sphere around first sphere
            # switch_is_closed.animate.set_value(0),
        self.play(
            Rotate(switch_rod, -45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            Rotate(switch_sphere2, -45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            run_time=0.5
        )  # ⏱️ t = 0:21.80
        switch_is_closed.set_value(0)
        circuit_time_tracker.set_value(1)
        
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
        self.play(
            secondary_current_tracker.animate.set_value(-spike_amplitude),
            run_time=spike_duration / 2
        )  # ⏱️ t = 0:22.30
        self.play(
            secondary_current_tracker.animate.set_value(0),
            run_time=spike_duration / 2
        )  # ⏱️ t = 0:23.30
        
        # Pause after field and secondary current respond
        self.wait(2.0)  # ⏱️ t = 0:24.30
        
        # 7. Close switch again - DC current flows again
        self.play(
            Rotate(switch_rod, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            Rotate(switch_sphere2, 45 * DEGREES, axis=OUT, about_point=switch_sphere1.get_center()),
            run_time=0.5
        )  # ⏱️ t = 0:26.30
        self.wait(0.1)  # ⏱️ t = 0:26.80
        switch_is_closed.set_value(1)
        circuit_time_tracker.set_value(0)
        
        # 8. Magnetic field shifts the other way, secondary current and meter respond simultaneously
        self.play(
            secondary_current_tracker.animate.set_value(spike_amplitude),
            run_time=spike_duration / 2
        )  # ⏱️ t = 0:26.90
        self.play(
            secondary_current_tracker.animate.set_value(0),
            run_time=spike_duration / 2
        )  # ⏱️ t = 0:27.90
        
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
        
        # # Pause while current flows steadily (field is static)
        # self.wait(3.0)
        
        # # === START CONTINUOUS SWITCH FLICKING ===
        # # Continuously open and close switch (loop several times)
        # num_continuous_flicks = 5  # Number of continuous flicks
        # for _ in range(num_continuous_flicks):
        #     switch_flick()
        
        # self.wait(2.0)
        
        # # Fade out everything
        # all_objects = list(self.mobjects)
        # # self.play(*[FadeOut(mob) for mob in all_objects], run_time=2.0)
        # self.wait(0.5)