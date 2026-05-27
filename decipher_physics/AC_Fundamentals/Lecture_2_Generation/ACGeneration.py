from manimlib import *
import numpy as np
import math
from typing import TYPE_CHECKING
from manimlib.mobject.three_dimensions import Arrow3D, Cylinder, Prism, add_surface_grid
from manimlib.mobject.types.surface import ParametricSurface
from manimlib.utils.space_ops import get_norm, normalize
from manimlib.animation.indication import HazeAround
# from Physics_App.AC_Fundamentals.Lecture_1_ACContext.ACContext3_NEW import create_3d_wire_highlight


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



class Generator2(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_2_Generation/audio/AC_2_Generator_2.mp3')

        # === CIRCUIT SETUP ===
        circuit_center = np.array([0, 0, 0])
        wire_length = 3.5
        wire_spacing = 0.8
        wire_y_top = circuit_center[1] + wire_spacing/2
        wire_y_bottom = circuit_center[1] - wire_spacing/2
        wire_x_left = circuit_center[0] - wire_length/2
        wire_x_right = circuit_center[0] + wire_length/2
        
        top_wire = Line(
            start=np.array([wire_x_left, wire_y_top, 0]),
            end=np.array([wire_x_right, wire_y_top, 0]),
            stroke_color=WHITE,
            stroke_width=3
        )
        top_wire.fix_in_frame()
        
        bottom_wire = Line(
            start=np.array([wire_x_left, wire_y_bottom, 0]),
            end=np.array([wire_x_right, wire_y_bottom, 0]),
            stroke_color=WHITE,
            stroke_width=3
        )
        bottom_wire.fix_in_frame()
        
        right_connector = Line(
            start=np.array([wire_x_right, wire_y_top, 0]),
            end=np.array([wire_x_right, wire_y_bottom, 0]),
            stroke_color=WHITE,
            stroke_width=3
        )
        right_connector.fix_in_frame()
        
        left_connector = Line(
            start=np.array([wire_x_left, wire_y_top, 0]),
            end=np.array([wire_x_left, wire_y_bottom, 0]),
            stroke_color=WHITE,
            stroke_width=3
        )
        left_connector.fix_in_frame()
        
        loop_wires = Group(top_wire, bottom_wire, right_connector, left_connector)
        
        # === AC VOLTAGE SOURCE SYMBOL ===
        ac_source_position = np.array([wire_x_left - 0.8, circuit_center[1], 0])
        ac_source_radius = 0.4
        ac_source_circle = Circle(
            radius=ac_source_radius,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        )
        ac_source_circle.move_to(ac_source_position)
        ac_source_circle.fix_in_frame()
        
        # Sinusoidal curve inside circle
        num_wave_points = 50
        wave_points = []
        for i in range(num_wave_points):
            t = i / (num_wave_points - 1)
            x_local = (t - 0.5) * ac_source_radius * 1.6
            y_local = 0.5 * ac_source_radius * np.sin(2 * PI * t)
            wave_points.append([x_local, y_local, 0])
        
        ac_source_wave = VMobject()
        ac_source_wave.set_points_as_corners(wave_points)
        ac_source_wave.set_stroke(color=TEAL, width=4)
        ac_source_wave.move_to(ac_source_position)
        ac_source_wave.fix_in_frame()
        
        ac_source_symbol = Group(ac_source_circle, ac_source_wave)
        
        # === ELECTRON SETUP ===
        num_electrons = 20
        electron_radius = 0.1
        electron_color = BLUE_C
        
        loop_electrons = Group()
        loop_trails = Group()
        electron_positions = []
        
        # Parameterization function for loop path
        def get_loop_position(t):
            """t goes from 0.0 to 1.0 around the loop"""
            total_length = 2 * wire_length + 2 * wire_spacing
            perimeter = total_length
            
            # Calculate position along perimeter
            perimeter_pos = t * perimeter
            
            # Map to loop segments
            if perimeter_pos < wire_length:
                # Top wire (left to right)
                x = wire_x_left + perimeter_pos
                y = wire_y_top
            elif perimeter_pos < wire_length + wire_spacing:
                # Right connector (top to bottom)
                x = wire_x_right
                y = wire_y_top - (perimeter_pos - wire_length)
            elif perimeter_pos < 2 * wire_length + wire_spacing:
                # Bottom wire (right to left)
                x = wire_x_right - (perimeter_pos - wire_length - wire_spacing)
                y = wire_y_bottom
            else:
                # Left connector (bottom to top)
                x = wire_x_left
                y = wire_y_bottom + (perimeter_pos - 2 * wire_length - wire_spacing)
            
            return np.array([x, y, 0])
        
        # Distribute electrons evenly around loop
        for i in range(num_electrons):
            t = i / num_electrons
            electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=5.0)
            electron.move_to(get_loop_position(t))
            electron.fix_in_frame()
            loop_electrons.add(electron)
            electron_positions.append({'t': t})
            
            trail = TracingTail(
                electron,
                time_traced=0.4,
                stroke_width=(electron_radius * 2, 6),
                stroke_opacity=(0, 1),
                stroke_color=electron_color
            )
            trail.fix_in_frame()
            loop_trails.add(trail)
        
        # AC time tracker
        ac_time_tracker = ValueTracker(0.0)
        omega_ac = 2 * PI / 2.0  # Period of 2 seconds
        
        # AC electron updater
        def update_loop_electrons(mob, dt):
            t_current = ac_time_tracker.get_value()
            # For AC: voltage V = A sin(ωt), charge Q = -A/ω cos(ωt)
            charge_phase = -np.cos(omega_ac * t_current)
            oscillation_amplitude = 0.08
            
            for i, electron in enumerate(mob):
                t_base = electron_positions[i]['t']
                t_offset = oscillation_amplitude * charge_phase
                t_current_pos = (t_base + t_offset) % 1.0
                
                new_pos = get_loop_position(t_current_pos)
                electron.move_to(new_pos)
        
        loop_electrons.add_updater(update_loop_electrons)
        
        # Time updater dummy
        time_updater_dummy = Group()
        def update_time_once(mob, dt):
            ac_time_tracker.increment_value(dt)
        time_updater_dummy.add_updater(update_time_once)
        self.add(time_updater_dummy)
        
        # === FADE IN CIRCUIT ===
            # FadeIn(loop_wires),
        self.play(
            FadeIn(ac_source_symbol),
            run_time=1.0
        )  # ⏱️ t = 0:00.00
        self.wait(1)  # ⏱️ t = 0:01.00
        self.play(FlashAround(ac_source_symbol))  # ⏱️ t = 0:02.00
        self.play(
            FadeIn(loop_wires),
            run_time=1.0
        )  # ⏱️ t = 0:03.00
        # Add trails first
        self.add(loop_trails)
        self.play(FadeIn(loop_electrons), run_time=1.0)  # ⏱️ t = 0:04.00
        self.wait(3.0)  # ⏱️ t = 0:05.00
        
        # Pause electron movement
        loop_electrons.clear_updaters()
        self.wait(0.5)  # ⏱️ t = 0:08.00
        
        # FlashAround AC source
        self.play(FlashAround(ac_source_symbol, color=YELLOW, run_time=1.0))  # ⏱️ t = 0:08.50
        self.wait(0.5)  # ⏱️ t = 0:09.50
        
        # === SHIFT CIRCUIT UP AND ADD GRAPH ===
        new_circuit_center = np.array([0, 1.5, 0])
        graph_center = np.array([0, -1.5, 0])
        shift_amount = new_circuit_center - circuit_center
        
        # Update wire coordinates for shifted position
        wire_y_top = new_circuit_center[1] + wire_spacing/2
        wire_y_bottom = new_circuit_center[1] - wire_spacing/2
        wire_x_left = new_circuit_center[0] - wire_length/2
        wire_x_right = new_circuit_center[0] + wire_length/2
        ac_source_position = np.array([wire_x_left - 0.8, new_circuit_center[1], 0])
        
        # Redefine get_loop_position for shifted coordinates
        def get_loop_position_shifted(t):
            """t goes from 0.0 to 1.0 around the loop (shifted position)"""
            total_length = 2 * wire_length + 2 * wire_spacing
            perimeter = total_length
            
            perimeter_pos = t * perimeter
            
            if perimeter_pos < wire_length:
                x = wire_x_left + perimeter_pos
                y = wire_y_top
            elif perimeter_pos < wire_length + wire_spacing:
                x = wire_x_right
                y = wire_y_top - (perimeter_pos - wire_length)
            elif perimeter_pos < 2 * wire_length + wire_spacing:
                x = wire_x_right - (perimeter_pos - wire_length - wire_spacing)
                y = wire_y_bottom
            else:
                x = wire_x_left
                y = wire_y_bottom + (perimeter_pos - 2 * wire_length - wire_spacing)
            
            return np.array([x, y, 0])
        
        # Create V vs t graph
        axes = Axes(
            x_range=[0, 4, 1],
            y_range=[-1.5, 1.5, 0.5],
            width=4,
            height=2.5,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        axes.move_to(graph_center)
        axes.fix_in_frame()
        
        axes_labels = VGroup(
            Tex("t", font_size=24, color=WHITE).set_color(PURPLE_A).next_to(axes.x_axis.get_end(), DOWN, buff=0.2),
            Tex("V", font_size=24, color=WHITE).set_color(TEAL).next_to(axes.y_axis.get_end(), LEFT, buff=0.2)
        )
        axes_labels.fix_in_frame()
        
        # Voltage dot and trail
        origin = axes.coords_to_point(0, 0)
        voltage_dot = GlowDot(radius=0.15, color=TEAL, glow_factor=3.0)
        voltage_dot.move_to(origin)
        voltage_dot.fix_in_frame()
        
        voltage_trail = TracingTail(
            voltage_dot,
            time_traced=4.0,
            stroke_width=(0, 5),
            stroke_opacity=(0, 0.8),
            stroke_color=TEAL
        )
        voltage_trail.fix_in_frame()
        
        # Shift circuit elements
        self.play(
            loop_wires.animate.shift(shift_amount),
            ac_source_symbol.animate.shift(shift_amount),
            loop_electrons.animate.shift(shift_amount),
            loop_trails.animate.shift(shift_amount),
            run_time=1.0
        )  # ⏱️ t = 0:10.00
        
        # Draw axes
        self.play(
            DrawBorderThenFill(axes),
            DrawBorderThenFill(axes_labels),
            run_time=1.0
        )  # ⏱️ t = 0:11.00
        self.wait(0.5)  # ⏱️ t = 0:12.00
        
        # Restart electron movement with shifted coordinates
        def update_loop_electrons_shifted(mob, dt):
            t_current = ac_time_tracker.get_value()
            charge_phase = -np.cos(omega_ac * t_current)
            oscillation_amplitude = 0.08
            
            for i, electron in enumerate(mob):
                t_base = electron_positions[i]['t']
                t_offset = oscillation_amplitude * charge_phase
                t_current_pos = (t_base + t_offset) % 1.0
                
                new_pos = get_loop_position_shifted(t_current_pos)
                electron.move_to(new_pos)
        
        loop_electrons.clear_updaters()
        loop_electrons.add_updater(update_loop_electrons_shifted)
        
        # Voltage updater
        def update_voltage_dot(mob, dt):
            t_current = ac_time_tracker.get_value()
            t_graph = t_current % 4.0
            # AC voltage: V = V_max * sin(ωt)
            V = -V_max * np.sin(omega_ac * t_current)
            x = axes.coords_to_point(t_graph, 0)[0]
            y = axes.coords_to_point(0, V)[1]
            mob.move_to([x, y, 0])
        
        V_max = 1.2
        self.add(voltage_trail)
        voltage_trail.add_updater(lambda mob, dt: mob.update())
        self.play(FadeIn(voltage_dot), run_time=0.5)  # ⏱️ t = 0:12.50
        voltage_dot.add_updater(update_voltage_dot)
        
        self.wait(8.0)  # Long pause  # ⏱️ t = 0:13.00
        
        # Fade out everything
        all_objects = list(self.mobjects)
        self.play(
            *[FadeOut(mob) for mob in all_objects],
            run_time=1.0
        )  # ⏱️ t = 0:21.00
        self.wait(0.5)  # ⏱️ t = 0:22.00


class Generator3(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_2_Generation/audio/AC_2_Generator_3.mp3')

        # === TITLE ===
        title = TexText(r"How to generate Electromotive Force $\mathcal{E}$", font_size=48, color=WHITE,t2c={r"\Phi_B": PURPLE_A, r"\mathcal{E}": TEAL})
        title.fix_in_frame()
        title.move_to(UP * 3.5)
        title_underline = Underline(title, buff=0.1, stroke_width=2)
        title_underline.fix_in_frame()
        title_group = VGroup(title, title_underline)
        self.wait(0.5)  # ⏱️ t = 0:00.00
        self.play(FadeIn(title_group), run_time=1)  # ⏱️ t = 0:00.50
        self.wait(5.5)  # ⏱️ t = 0:01.50
        
        # === STATIC ELECTRIC FIELDS HEADING ===
        static_heading = TexText(r"\underline{Static electric fields (batteries)}", font_size=36, color=WHITE)
        static_heading.fix_in_frame()
        static_heading.move_to(np.array([-4.5, 2.5, 0]))  # Shifted right and up
        
        self.play(FadeIn(static_heading), run_time=1)  # ⏱️ t = 0:07.00
        # self.wait(0.3)
        
        # === DC CIRCUIT WITH BATTERY AND RESISTOR ===
        # Same size as Generator2 scene but smaller
        circuit_center = np.array([0, 1.2, 0])  # Shifted up
        wire_length = 4.5  # Smaller
        wire_spacing = 2.0  # Smaller
        wire_y_top = circuit_center[1] + wire_spacing/2
        wire_y_bottom = circuit_center[1] - wire_spacing/2
        wire_x_left = circuit_center[0] - wire_length/2
        wire_x_right = circuit_center[0] + wire_length/2
        
        top_wire = Line(
            start=np.array([wire_x_left, wire_y_top, 0]),
            end=np.array([wire_x_right, wire_y_top, 0]),
            stroke_color=WHITE,
            stroke_width=3
        )
        top_wire.fix_in_frame()
        
        bottom_wire = Line(
            start=np.array([wire_x_left, wire_y_bottom, 0]),
            end=np.array([wire_x_right, wire_y_bottom, 0]),
            stroke_color=WHITE,
            stroke_width=3
        )
        bottom_wire.fix_in_frame()
        
        right_connector = Line(
            start=np.array([wire_x_right, wire_y_top, 0]),
            end=np.array([wire_x_right, wire_y_bottom, 0]),
            stroke_color=WHITE,
            stroke_width=3
        )
        right_connector.fix_in_frame()
        
        left_connector = Line(
            start=np.array([wire_x_left, wire_y_top, 0]),
            end=np.array([wire_x_left, wire_y_bottom, 0]),
            stroke_color=WHITE,
            stroke_width=3
        )
        left_connector.fix_in_frame()
        
        loop_wires = Group(top_wire, bottom_wire, right_connector, left_connector)
        
        # === BATTERY SYMBOL (on left side) ===
        battery_position = np.array([wire_x_left-0.15, circuit_center[1], 0])
        battery_scale = 0.8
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
        
        battery_plus = Tex("+", font_size=26, color=WHITE).set_color(RED_A)
        battery_plus.next_to(battery_line4, UP, buff=0.1).shift(LEFT*0.55)
        battery_plus.fix_in_frame()
        
        battery_minus = Tex("-", font_size=26, color=WHITE).set_color(BLUE_C)
        battery_minus.next_to(battery_line1, DOWN, buff=0.1).shift(LEFT*0.55)
        battery_minus.fix_in_frame()
        
        battery = VGroup(battery_line1, battery_line2, battery_line3, battery_line4, battery_connecting_line, battery_plus, battery_minus)
        battery.move_to(battery_position)
        battery.fix_in_frame()
        
        # === RESISTOR SYMBOL (on right side, opposite wire) ===
        # Vertical rectangle (taller than wide)
        resistor_position = np.array([wire_x_right, circuit_center[1], 0])
        resistor_width = 0.4  # Narrower
        resistor_height = 0.8  # Taller (vertical rectangle)
        resistor = Rectangle(
            width=resistor_width,
            height=resistor_height,
            stroke_color=WHITE,
            stroke_width=2,
            fill_opacity=0
        )
        resistor.move_to(resistor_position)
        resistor.fix_in_frame()
        
        circuit_group = Group(loop_wires, battery, resistor)
        
        self.play(FadeIn(circuit_group), run_time=1.0)  # ⏱️ t = 0:08.00
        # self.wait(0.5)
        
        # === DC ELECTRONS FLOWING STEADILY ===
        dc_electrons = Group()
        dc_trails = Group()
        dc_time_tracker = ValueTracker(0.0)
        dc_speed = -0.15
        
        def get_loop_path_dc(t):
            """t from 0.0 to 1.0 for DC path"""
            total_length = 2 * wire_length + 2 * wire_spacing
            perimeter = total_length
            perimeter_pos = t * perimeter
            
            if perimeter_pos < wire_length:
                x = wire_x_left + perimeter_pos
                y = wire_y_top
            elif perimeter_pos < wire_length + wire_spacing:
                x = wire_x_right
                y = wire_y_top - (perimeter_pos - wire_length)
            elif perimeter_pos < 2 * wire_length + wire_spacing:
                x = wire_x_right - (perimeter_pos - wire_length - wire_spacing)
                y = wire_y_bottom
            else:
                x = wire_x_left
                y = wire_y_bottom + (perimeter_pos - 2 * wire_length - wire_spacing)
            
            return np.array([x, y, 0])
        
        num_dc_electrons = 15
        for i in range(num_dc_electrons):
            t = i / num_dc_electrons
            electron = GlowDot(radius=0.1, color=BLUE_C, glow_factor=5.0)
            electron.move_to(get_loop_path_dc(t))
            electron.fix_in_frame()
            dc_electrons.add(electron)
            
            trail = TracingTail(
                electron,
                time_traced=0.4,
                stroke_width=(0.2, 6),
                stroke_opacity=(0, 1),
                stroke_color=BLUE_C
            )
            trail.fix_in_frame()
            dc_trails.add(trail)
        
        def update_dc_electrons(mob, dt):
            dc_time_tracker.increment_value(dt)
            t = dc_time_tracker.get_value()
            
            for i, electron in enumerate(mob):
                t_base = i / num_dc_electrons
                t_current = (t_base + dc_speed * t) % 1.0
                new_pos = get_loop_path_dc(t_current)
                electron.move_to(new_pos)
        
        dc_electrons.add_updater(update_dc_electrons)
        self.add(dc_trails)
        self.play(FadeOut(loop_wires),FadeIn(dc_electrons), run_time=1.0)  # ⏱️ t = 0:09.00
        self.wait(14.0)  # ⏱️ t = 0:10.00
        
        # === CHANGING MAGNETIC FLUX HEADING ===
        # Aligned with "Static electric fields" but further down, shifted right and up
        flux_heading = TexText(r"\underline{Changing magnetic flux $\Phi_B$}", font_size=36, color=WHITE, t2c={r"\Phi_B": PURPLE_A, r"\mathcal{E}": TEAL})
        flux_heading.fix_in_frame()
        flux_heading.move_to(np.array([-4.5, -0.5, 0]))  # Shifted right and up
        
        self.play(FadeIn(flux_heading), run_time=1)  # ⏱️ t = 0:24.00
        self.wait(4)  # ⏱️ t = 0:25.00
        
        # === EMF EQUATION ===
        emf_equation = Tex(r"\mathcal{E} = -\frac{d\Phi_B}{dt}", font_size=40, color=WHITE, t2c={r"\Phi_B": PURPLE_A, r"\mathcal{E}": TEAL})
        emf_equation.fix_in_frame()
        emf_equation.next_to(flux_heading, DOWN, buff=0.5)
        
        self.play(FadeInByLetter(emf_equation), run_time=1.0)  # ⏱️ t = 0:29.00
        self.wait(4.0)  # ⏱️ t = 0:30.00
        self.play(FlashAround(emf_equation[0]))  # ⏱️ t = 0:34.00
        self.wait(1)  # ⏱️ t = 0:35.00
        self.play(FlashAround(emf_equation[2:8]))  # ⏱️ t = 0:36.00
        
        # === TRANSFORMER (SCALED 0.75x, LIKE LOWER TRANSFORMER IN ACContext1NEW) ===
        scale_factor = 0.75
        transformer_center = np.array([0, -2, 0])  # Centered horizontally, lower half of screen
        
        # Transformer parameters (scaled)
        frame_size = 4.0 * scale_factor
        frame_thickness = 1 * scale_factor
        frame_depth = 1.0 * scale_factor
        iron_core_color = "#1A1A1A"
        
        # Iron core bars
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
        
        # Coil parameters
        num_coil_turns_left = 4
        num_coil_turns_right = 8
        coil_winding_height = frame_size * 0.3
        coil_winding_start_y = transformer_center[1] - coil_winding_height/2
        wire_tube_radius = 0.01
        wire_tube_color = WHITE
        
        # Create spiral wire function (from ACContext1NEW)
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
            num_spiral_segments = 300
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
                            resolution=(8, 4)
                        )
                        segment.move_to(start_point + direction * extended_length/2)
                        segment.set_opacity(1.0)
                        spiral_group.add(segment)
            
            return spiral_group
        
        primary_wire_tubes = create_spiral_wire('left')
        secondary_wire_tubes = create_spiral_wire('right')
        
        # Animate in transformer
        self.wait(4)  # ⏱️ t = 0:37.00
        self.play(
            *[DrawMeshThenFill3D(bar) for bar in iron_core],
            FadeIn(primary_wire_tubes),
            FadeIn(secondary_wire_tubes),
            run_time=2
        )  # ⏱️ t = 0:41.00
        self.wait(3)  # ⏱️ t = 0:43.00
        self.play(HazeAround(primary_wire_tubes),HazeAround(secondary_wire_tubes),run_time=1)  # ⏱️ t = 0:46.00
        self.wait(0.5)  # ⏱️ t = 0:47.00
        self.play(HazeAround(iron_core),run_time=1)  # ⏱️ t = 0:47.50
        
        # === CAPTION ===
        caption = TexText(r"EMF $\mathcal{E}$ in second coil \\ generated by $\Phi_B$", font_size=28, color=WHITE, t2c={r"\Phi_B": PURPLE_A, r"\mathcal{E}": TEAL})
        caption.fix_in_frame()
        caption.next_to(transformer_center, RIGHT, buff=2.5)
        
        # self.play(FadeIn(caption), run_time=0.8)
        self.wait(0.5)  # ⏱️ t = 0:48.50
        
        # === AC ELECTRONS OSCILLATING ===
        transformer_electrons = Group()
        transformer_trails = Group()
        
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
                extension_end = bottom_spiral_start + extension_dir_bottom * 0.75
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
                extension_end = top_spiral_end + extension_dir_top * 0.75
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
        
        transformer_t_min = 0.001
        transformer_t_max = 0.999
        num_transformer_electrons = 40
        
        for i in range(num_transformer_electrons):
            t = transformer_t_min + (i / (num_transformer_electrons - 1)) * (transformer_t_max - transformer_t_min)
            
            # Distribute between left and right coils
            if i < num_transformer_electrons // 2:
                side = 'left'
                t_coil = (i / (num_transformer_electrons // 2 - 1)) * (transformer_t_max - transformer_t_min) + transformer_t_min if num_transformer_electrons > 2 else 0.5
            else:
                side = 'right'
                t_coil = ((i - num_transformer_electrons // 2) / (num_transformer_electrons - num_transformer_electrons // 2 - 1)) * (transformer_t_max - transformer_t_min) + transformer_t_min if num_transformer_electrons - num_transformer_electrons // 2 > 1 else 0.5
            
            electron = GlowDot(radius=0.1, color=BLUE_C, glow_factor=5.0)
            electron.move_to(get_spiral_point(t_coil, side))
            electron.apply_depth_test()
            transformer_electrons.add(electron)
            transformer_electrons[-1].side = side
            transformer_electrons[-1].t_base = t_coil
            
            trail = TracingTail(
                electron,
                time_traced=0.4,
                stroke_width=(0.2, 6),
                stroke_opacity=(0, 1),
                stroke_color=BLUE_C
            )
            trail.apply_depth_test()
            transformer_trails.add(trail)
        
        # AC time tracker for transformer
        transformer_time_tracker = ValueTracker(0.0)
        omega_transformer = 2 * PI / 4.0  # Period of 4 seconds
        ac_mode_start_time = ValueTracker(0.0)  # Track when AC mode starts
        
        # AC electron updater (oscillation) - matches ACContext3 implementation
        def update_transformer_electrons_AC(mob, dt):
            # Don't increment time here - use the separate time updater
            t_current = transformer_time_tracker.get_value()
            # Use elapsed time since AC mode started (matches ACContext3)
            t_ac_elapsed = t_current - ac_mode_start_time.get_value()
            
            # For AC: voltage V = A sin(ωt), charge Q = -A/ω cos(ωt)
            # Electron position represents charge, so use -cos(ωt)
            charge_phase = -np.cos(omega_transformer * t_ac_elapsed)
            oscillation_amplitude = 0.0375  # Match ACContext3 amplitude
            
            # Minimal buffer zone to allow full path coverage
            buffer_zone = 0.001
            t_min = transformer_t_min + buffer_zone
            t_max = transformer_t_max - buffer_zone
            
            for i, electron in enumerate(mob):
                if not hasattr(electron, 't_base'):
                    continue
                
                t_base = electron.t_base
                side = electron.side if hasattr(electron, 'side') else 'left'
                
                # Scale secondary by turns ratio (matches ACContext3: amplitude * turns_ratio^2)
                if side == 'right':
                    turns_ratio = num_coil_turns_left / num_coil_turns_right
                    # Secondary amplitude scaled by turns_ratio^2 (matches ACContext3)
                    secondary_amplitude = oscillation_amplitude * (turns_ratio ** 2)
                    t_offset = secondary_amplitude * charge_phase
                else:
                    t_offset = oscillation_amplitude * charge_phase
                
                t_current_pos = t_base + t_offset
                
                # Clamp to wire boundaries - electrons stop at ends instead of wrapping
                t_current_pos = np.clip(t_current_pos, t_min, t_max)
                
                new_pos = get_spiral_point(t_current_pos, side)
                electron.move_to(new_pos)
        
        # Time updater for transformer
        transformer_time_updater = Group()
        def update_transformer_time(mob, dt):
            transformer_time_tracker.increment_value(dt)
        transformer_time_updater.add_updater(update_transformer_time)
        self.add(transformer_time_updater)
        
        # Set AC mode start time when electrons start moving (matches ACContext3)
        ac_mode_start_time.set_value(transformer_time_tracker.get_value())
        
        # Add updater to transformer electrons for AC oscillation
        transformer_electrons.add_updater(update_transformer_electrons_AC)
        
        # Fade in electrons and trails, simultaneously fade out wires
 
        # self.wait(1.0)
        
        # === FADE OUT EMF EQUATION AND ADD EQUATIONS NEXT TO COILS ===
        cobalt_blue = "#2E5C8A"  # Lighter cobalt blue for magnetic field

        # Calculate coil centers
        left_coil_center = transformer_center + LEFT * (frame_size/2 - frame_thickness/2)
        right_coil_center = transformer_center + RIGHT * (frame_size/2 - frame_thickness/2)
        
        # First equation: E_1 = -dΦ_B/dt (to the left of first coil)
        faraday_equation_1 = Tex(
            r"\mathcal{E}_1 = -\frac{d\Phi_B}{dt}",
            font_size=32,
            color=WHITE,
            t2c={r"\Phi_B": PURPLE_A, r"\mathcal{E}_1": TEAL}
        )
        faraday_equation_1.fix_in_frame()
        faraday_equation_1.move_to(left_coil_center + LEFT * 2)
        
        # Add trails to scene before fading in
        self.add(transformer_trails)
        
            # FadeIn(transformer_trails),
        self.play(
            FadeIn(transformer_electrons),
            FadeOut(primary_wire_tubes),
            FadeOut(secondary_wire_tubes),
            FadeOutByLetter(emf_equation),
            run_time=1
        )  # ⏱️ t = 0:49.00
        self.play(FadeInByLetter(faraday_equation_1))  # ⏱️ t = 0:50.00
        self.wait(1.0)  # ⏱️ t = 0:51.00
        
 
        
        # === ANIMATE OUT IRON CORE AND ADD MAGNETIC FIELD VECTORS ===
        # Field arrows setup (from ACContext1NEW pattern)
        num_concentric_paths = 3
        num_total_paths = 6
        field_color = PURPLE_A
        corner_radius_base = 0.2
        
        inner_left = transformer_center[0] - frame_size/2 + frame_thickness/2
        inner_right = transformer_center[0] + frame_size/2 - frame_thickness/2
        inner_bottom = transformer_center[1] - frame_size/2 + frame_thickness/2
        inner_top = transformer_center[1] + frame_size/2 - frame_thickness/2
        z = transformer_center[2] - frame_depth/2 - 0.5
        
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
        
        def get_flux_point(t_path, path_index):
            offset = max_inward_offset - path_index * path_spacing
            left_x = inner_left + offset
            right_x = inner_right - offset
            bottom_y = inner_bottom + offset
            top_y = inner_top + offset
            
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
        
        field_arrows = Group()
        num_arrows_per_path = 8
        arrow_info = []
        
        path_indices_to_use = [i * 2 for i in range(num_concentric_paths)]
        for path_idx_local, path_idx in enumerate(path_indices_to_use):
            for arrow_idx in range(num_arrows_per_path):
                base_t = arrow_idx / num_arrows_per_path
                base_position = get_flux_point(base_t, path_idx)
                
                t_offset = 0.01
                t_next = base_t + t_offset
                if t_next >= 1.0:
                    t_next = t_next - 1.0
                next_position = get_flux_point(t_next, path_idx)
                direction_vector = next_position - base_position
                if get_norm(direction_vector) > 0.001:
                    path_direction = normalize(direction_vector)
                else:
                    path_direction = np.array([1, 0, 0])
                
                arrow_length = 0.3 * scale_factor * 1.5  # 1.5x larger magnitude
                
                arrow_info.append({
                    'base_position': base_position,
                    'path_direction': path_direction,
                    'arrow_length': arrow_length,
                    'path_index': path_idx,
                    'base_t': base_t
                })
        
        # Field updater (AC mode - oscillating)
        def update_field_arrows_AC(mob, dt):
            t_current = transformer_time_tracker.get_value()
            # Use elapsed time since AC mode started (matches ACContext3)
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
                            color=cobalt_blue,
                            arrow_tip_height=0.15 * scale_factor * 1.5,  # 1.5x thicker
                            arrow_tip_radius=0.06 * scale_factor * 1.5,  # 1.5x thicker
                            tail_stroke_width=2.0 * 1.5,  # 1.5x thicker
                            num_tail_segments=3
                        ).set_color(cobalt_blue)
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
        
        field_arrows.add_updater(update_field_arrows_AC)
        
        # Animate out iron core and add field arrows
        self.wait(1)  # ⏱️ t = 0:52.00
        self.play(
            *[FadeMeshThenUnDraw3D(bar) for bar in iron_core],
            run_time=2.0
        )  # ⏱️ t = 0:53.00
        self.add(field_arrows)
        self.wait(6)  # Long pause to show field vectors animating  # ⏱️ t = 0:55.00
        # Second equation: -dΦ_B/dt = E_2 (reversed form, to the right of second coil)
        faraday_equation_2 = Tex(
            r"-\frac{d\Phi_B}{dt} = \mathcal{E}_2",
            font_size=28,  # Slightly smaller as requested
            color=WHITE,
            t2c={r"\Phi_B": PURPLE_A, r"\mathcal{E}_2": TEAL}
        )
        faraday_equation_2.fix_in_frame()
        faraday_equation_2.move_to(right_coil_center + RIGHT * 2)
        # self.play(HazeAround(secondary_wire_tubes),run_time=0.5)
        self.play(FadeInByLetter(faraday_equation_2), run_time=1.0)  # ⏱️ t = 1:01.00
        self.wait(12)  # ⏱️ t = 1:02.00
        self.play(FlashAround(faraday_equation_1),FlashAround(faraday_equation_2),run_time=2)  # ⏱️ t = 1:14.00
        self.wait(2)  # ⏱️ t = 1:16.00
        # === FADE OUT EVERYTHING ===
        # Clear updaters
        dc_electrons.clear_updaters()
        transformer_electrons.clear_updaters()
        field_arrows.clear_updaters()
        # time_updater_dummy.clear_updaters()
        transformer_time_updater.clear_updaters()
        # dc_electrons.clear_updaters()
        self.remove(transformer_trails)
        # Fade out everything
        all_objects = list(self.mobjects)
        self.play(
            *[FadeOut(mob) for mob in all_objects],
            run_time=1.0
        )  # ⏱️ t = 1:18.00
        self.wait(0.5)  # ⏱️ t = 1:19.00




class Generator4(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0.0, 0.0), 5.34)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_2_Generation/audio/AC_2_Generator_4.mp3')

        # Color definitions
        red_block_color = "#E63946"  # Vibrant red
        blue_block_color = "#219EBC"  # Vibrant blue
        cobalt_blue = "#2E5C8A"  # Lighter cobalt blue for magnetic field
        orange_vector_color = "#FF8C42"  # Orange
        
        # Block dimensions
        block_width = 1.5
        block_height = 1.5
        block_depth = 1.5
        plane_size = 1.5  # Define plane size first
        block_separation = plane_size + 0.2  # Tiny bit more than plane height
        scene_center = np.array([0, 0, 0])
        
        # Left block (N - red)
        left_block_center = scene_center + LEFT * (block_separation / 2 + block_width / 2)
        
        def create_block_with_text(width, height, depth, color, text_char):
            """Create a 3D block with text on all 6 faces"""
            block = Group()
            
            # Front face (facing camera, positive y)
            def front_face(u, v):
                return np.array([u, depth/2, v])
            front = ParametricSurface(
                uv_func=front_face,
                u_range=(-width/2, width/2),
                v_range=(-height/2, height/2),
                resolution=(16, 16),
                color=color
            )
            front.set_shading(reflectiveness=0.2, gloss=0.1, shadow=0.2)  # Less shiny
            block.add(front)
            
            # Back face (negative y)
            def back_face(u, v):
                return np.array([u, -depth/2, v])
            back = ParametricSurface(
                uv_func=back_face,
                u_range=(-width/2, width/2),
                v_range=(-height/2, height/2),
                resolution=(16, 16),
                color=color
            )
            back.set_shading(reflectiveness=0.2, gloss=0.1, shadow=0.2)  # Less shiny
            block.add(back)
            
            # Top face
            def top_face(u, v):
                return np.array([u, v, height/2])
            top = ParametricSurface(
                uv_func=top_face,
                u_range=(-width/2, width/2),
                v_range=(-depth/2, depth/2),
                resolution=(16, 8),
                color=color
            )
            top.set_shading(reflectiveness=0.2, gloss=0.1, shadow=0.2)  # Less shiny
            block.add(top)
            
            # Bottom face
            def bottom_face(u, v):
                return np.array([u, v, -height/2])
            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width/2, width/2),
                v_range=(-depth/2, depth/2),
                resolution=(16, 8),
                color=color
            )
            bottom.set_shading(reflectiveness=0.2, gloss=0.1, shadow=0.2)  # Less shiny
            block.add(bottom)
            
            # Left face (negative x)
            def left_face(u, v):
                return np.array([-width/2, u, v])
            left = ParametricSurface(
                uv_func=left_face,
                u_range=(-depth/2, depth/2),
                v_range=(-height/2, height/2),
                resolution=(8, 16),
                color=color
            )
            left.set_shading(reflectiveness=0.2, gloss=0.1, shadow=0.2)  # Less shiny
            block.add(left)
            
            # Right face (positive x)
            def right_face(u, v):
                return np.array([width/2, u, v])
            right = ParametricSurface(
                uv_func=right_face,
                u_range=(-depth/2, depth/2),
                v_range=(-height/2, height/2),
                resolution=(8, 16),
                color=color
            )
            right.set_shading(reflectiveness=0.2, gloss=0.1, shadow=0.2)  # Less shiny
            block.add(right)
            
            # Create text label only on front face (nearest viewer, positive y)
            # Text should be attached to the surface, not fixed in frame
            front_text = Tex(text_char, font_size=48, color=WHITE)
            # Position text on the front face surface (not fixed in frame)
            front_text.move_to(np.array([0, depth/2 + 0.01, 0]))  # Slightly offset from surface
            
            return block, front_text
        
        # Create blocks
        n_block, n_text = create_block_with_text(block_width, block_height, block_depth, red_block_color, "N")
        n_block.move_to(left_block_center)
        # Position N text on front face (positive y, facing viewer)
        # Text should be in front of the block surface, positioned in y direction
        # Use high z_index to ensure it renders on top of 3D surfaces
        n_text.move_to(left_block_center + np.array([0, 0, block_depth/2]))  # On front face, offset forward
        n_text.set_z_index(1000)  # High z_index to render above 3D blocks
        # Don't use depth_test for 2D text - rely on z_index instead
        
        # Right block (S - blue)
        right_block_center = scene_center + RIGHT * (block_separation / 2 + block_width / 2)
        s_block, s_text = create_block_with_text(block_width, block_height, block_depth, blue_block_color, "S")
        s_block.move_to(right_block_center)
        # Position S text on front face (positive y, facing viewer)
        # Text should be in front of the block surface, positioned in y direction
        # Use high z_index to ensure it renders on top of 3D surfaces
        s_text.move_to(right_block_center + np.array([0, 0, block_depth/2 ]))  # On front face, offset forward
        s_text.set_z_index(1000)  # High z_index to render above 3D blocks
        # Don't use depth_test for 2D text - rely on z_index instead
        
        # Fade in blocks and text together
        self.play(
            DrawMeshThenFill3D(n_block),
            DrawMeshThenFill3D(s_block),
            FadeIn(n_text),
            FadeIn(s_text),
            run_time=1.5
        )  # ⏱️ t = 0:00.00
        self.wait(5.5)  # ⏱️ t = 0:01.50
        
        # === ANIMATE DRAWING OF FIELD LINES ===
        # Field lines from N block (left) to S block (right)
        # Field lines go from the right face of N block to left face of S block
        # Less dense: reduce from 5x5 to 3x3
        num_field_lines_x = 3
        num_field_lines_z = 3
        # Increase spacing between arrows by using a larger range
        # This keeps arrows on the surface but spaces them further apart
        spacing_multiplier = 1.5  # Increase spacing by 50%
        field_line_spacing_x = block_height / (num_field_lines_x + 1) * spacing_multiplier
        field_line_spacing_z = block_depth / (num_field_lines_z + 1) * spacing_multiplier
        
        field_lines = Group()
        
        # Calculate start and end positions for field lines
        n_right_face_center = left_block_center + np.array([block_width/2, 0, 0])
        s_left_face_center = right_block_center + np.array([-block_width/2, 0, 0])
        
        # Arrowhead size
        arrow_tip_height = 0.25
        arrow_tip_radius = 0.12
        
        for i in range(num_field_lines_x):
            for j in range(num_field_lines_z):
                # Offset from center of face with increased spacing
                # Center the arrows on the face, then space them out
                # Use a range that's smaller than the full block size to leave margins
                face_range_x = block_height * 0.7  # Use 70% of block height for arrow positions
                face_range_z = block_depth * 0.7   # Use 70% of block depth for arrow positions
                
                # Calculate positions evenly spaced within the reduced range
                if num_field_lines_x > 1:
                    z_offset = -face_range_x/2 + (i / (num_field_lines_x - 1)) * face_range_x
                else:
                    z_offset = 0
                    
                if num_field_lines_z > 1:
                    y_offset = -face_range_z/2 + (j / (num_field_lines_z - 1)) * face_range_z
                else:
                    y_offset = 0
                
                start_pos = n_right_face_center + np.array([0, y_offset, z_offset])
                # End position should stop at the surface of S block (not go through)
                end_pos = s_left_face_center + np.array([0, y_offset, z_offset])
                
                # Create field line with Arrow3D for visible arrowhead
                direction = normalize(end_pos - start_pos)
                field_line_length = np.linalg.norm(end_pos - start_pos)
                
                # Create arrow with visible arrowhead
                # Match base_radius to shaft thickness for better visual alignment
                shaft_thickness = 0.12
                shaft_radius = shaft_thickness / 2
                # Use base_radius that's proportional to shaft thickness
                aligned_base_radius = max(arrow_tip_radius, shaft_radius * 1.6)
                
                field_arrow = Arrow3D(
                    start=start_pos,
                    end=end_pos,
                    thickness=shaft_thickness,
                    height=arrow_tip_height,
                    base_radius=aligned_base_radius,
                    color=cobalt_blue,
                    resolution=14
                ).set_color(cobalt_blue)
                
                # FIX: Ensure perfect alignment by checking cone_surface tip position
                # The base_cap (2D Circle) can cause visual misalignment, so hide it
                # if hasattr(field_arrow.cone, 'base_cap'):
                    # field_arrow.cone.base_cap.set_opacity(0.0)
                
                # Get the cone_surface (the actual 3D surface) and verify tip alignment
                if hasattr(field_arrow.cone, 'cone_surface'):
                    cone_surface = field_arrow.cone.cone_surface
                    cone_points = cone_surface.get_points()
                    if len(cone_points) > 0:
                        # Find the tip (point farthest along direction)
                        dot_products = np.dot(cone_points, direction)
                        tip_idx = np.argmax(dot_products)
                        cone_tip = cone_points[tip_idx]
                        
                        # Calculate correction needed to align tip with end_pos
                        tip_correction = end_pos - cone_tip
                        
                        # Only apply correction if significant (avoid floating point issues)
                        # if np.linalg.norm(tip_correction) > 1e-5:
                        # # Shift the entire cone to align the tip
                        # field_arrow.cone.shift(tip_correction)
                
                field_lines.add(field_arrow)
        
        # Animate drawing field lines with DrawMeshThenFill3D
        self.wait(1)  # ⏱️ t = 0:07.00
        self.play(
            *[DrawMeshThenFill3D(arrow) for arrow in field_lines],
            run_time=2.0
        )  # ⏱️ t = 0:08.00
        self.wait(1.0)  # ⏱️ t = 0:10.00
        
        # Highlight each field arrow by changing color to YELLOW and back, one by one
        # Helper functions to avoid lambda closure issues
        def make_highlight_to_yellow(arrow, base_color):
            def update(mob, alpha):
                mob.set_color(interpolate_color(base_color, YELLOW, alpha))
                if hasattr(mob, "shaft"):
                    mob.shaft.set_color(interpolate_color(base_color, YELLOW, alpha))
                if hasattr(mob, "cone"):
                    mob.cone.set_color(interpolate_color(base_color, YELLOW, alpha))
            return UpdateFromAlphaFunc(arrow, update, run_time=0.5)
        
        def make_highlight_back(arrow, base_color):
            def update(mob, alpha):
                mob.set_color(interpolate_color(YELLOW, base_color, alpha))
                if hasattr(mob, "shaft"):
                    mob.shaft.set_color(interpolate_color(YELLOW, base_color, alpha))
                if hasattr(mob, "cone"):
                    mob.cone.set_color(interpolate_color(YELLOW, base_color, alpha))
            return UpdateFromAlphaFunc(arrow, update, run_time=0.5)
        
        # Create Succession for each arrow: complete cycle (yellow then back) before next starts
        arrow_sequences = []
        for arrow in field_lines:
            arrow_sequences.append(
                Succession(
                    make_highlight_to_yellow(arrow, cobalt_blue),
                    make_highlight_back(arrow, cobalt_blue)
                )
            )
        
        # Animate sequences sequentially with lag
        self.wait(3)  # ⏱️ t = 0:11.00
        self.play(
            LaggedStart(*arrow_sequences, lag_ratio=0.5),
            run_time=3.0
        )  # ⏱️ t = 0:14.00
        self.wait(0.5)  # ⏱️ t = 0:17.00
        
        # Animate camera reorientation
        self.play(
            self.camera.frame.animate.reorient(13, 53, 0, (0.04, 0.04, 0.03), 4.48),
            run_time=2.0
        )  # ⏱️ t = 0:17.50

        # === FADE IN VERTICAL PLANE WITH MESH ===
        plane_center = scene_center
        # plane_size already defined above
        plane_normal_initial = RIGHT.copy()  # Plane initially vertical, normal pointing right (along field)
        
        def auxiliary_plane(u, v):
            # Plane in y-z plane (vertical), centered at origin
            # u goes along y, v goes along z
            return plane_center + np.array([0, u, v])
        
        surface_plane_obj = ParametricSurface(
            uv_func=auxiliary_plane,
            u_range=(-plane_size / 2, plane_size / 2),
            v_range=(-plane_size / 2, plane_size / 2),
            resolution=(10, 10),
            color=WHITE
        )
        surface_plane_obj.set_opacity(0.35)
        surface_plane_obj.set_shading(reflectiveness=0.2, gloss=0.1, shadow=0.1)
        
        surface_mesh = add_surface_grid(
            surface_plane_obj,
            grid_resolution=(4, 4),
            grid_color=WHITE,
            grid_opacity=0.5,
            grid_stroke_width=0.4,
            normal_nudge=1e-2
        )
        
        self.play(
            DrawMeshThenFill3D(surface_plane_obj),
            FadeIn(surface_mesh),
            run_time=1.0
        )  # ⏱️ t = 0:19.50
        
        # Animate plane changing color to yellow and back to white quickly
        plane_base_color = WHITE  # Default plane color
        def plane_to_yellow(mob, alpha):
            mob.set_color(YELLOW)
        
        def plane_back(mob, alpha):
            mob.set_color(plane_base_color)
        
        self.play(
            surface_plane_obj.animate.set_color(YELLOW),
        )  # ⏱️ t = 0:20.50
        self.play(
            surface_plane_obj.animate.set_color(plane_base_color)
        )  # ⏱️ t = 0:21.50
        self.wait(0.5)  # ⏱️ t = 0:22.50
        
        # === FADE IN EQUATION ===
        flux_equation = Tex(
            r"\Phi_B = \int_S \vec{B} \cdot \vec{dA}",
            font_size=52,
            color=WHITE,
            t2c={r"\Phi_B": PURPLE_A, r"\vec{B}": cobalt_blue, r"\vec{dA}": ORANGE}
        )
        flux_equation.fix_in_frame()
        flux_equation.move_to(np.array([5, 3, 0]))  # Upper right

        self.wait(3)  # ⏱️ t = 0:23.00
        self.play(FadeInByLetter(flux_equation), run_time=1.5)  # ⏱️ t = 0:26.00
        self.wait(2)  # ⏱️ t = 0:27.50
        self.play(FlashAround(flux_equation[5:7]))  # ⏱️ t = 0:29.50
        self.wait(0.5)  # ⏱️ t = 0:30.50
        self.play(FlashAround(flux_equation[8:11]))  # ⏱️ t = 0:31.00
        self.wait(1.5)  # ⏱️ t = 0:32.00
        # self.play(FlashAround(flux_equation[5:7]),)
        
        # === FADE OUT ALL FIELD LINES EXCEPT CENTER ONE ===
        # Center field line is at the middle indices
        center_i = num_field_lines_x // 2
        center_j = num_field_lines_z // 2
        center_field_line = field_lines[center_i * num_field_lines_z + center_j]
        
        field_lines_to_fade = Group(*[line for line in field_lines if line != center_field_line])
        self.play(FadeOut(field_lines_to_fade), run_time=1.0)  # ⏱️ t = 0:33.50
        self.wait(1)  # ⏱️ t = 0:34.50
        
        # === FADE IN ORANGE NORMAL VECTOR ===
        area_vector_length = 0.6
        initial_normal = RIGHT.copy()  # Normal points along field direction (right)
        area_vector_arrow = Arrow3D(
            start=plane_center,
            end=plane_center + initial_normal * area_vector_length,
            thickness=0.13,
            height=0.18,
            base_radius=0.14,
            color=orange_vector_color,
            resolution=16
        )
        area_vector_arrow.set_color(orange_vector_color)
        
        self.play(DrawMeshThenFill3D(area_vector_arrow), run_time=1.0)  # ⏱️ t = 0:35.50
        self.wait(5.5)  # ⏱️ t = 0:36.50
        
        # === ADD TEXT BELOW FLUX EQUATION ===
        # "For a flat surface:" text
        flat_surface_text = TexText("For a flat surface:", font_size=36, color=WHITE)
        flat_surface_text.fix_in_frame()
        flat_surface_text.next_to(flux_equation, DOWN, buff=0.5)
        
        # Phi_B = B · A equation (with vector notation)
        flat_flux_equation = Tex(
            r"\Phi_B = \vec{B} \cdot \vec{A}",
            font_size=44,
            color=WHITE,
            t2c={r"\Phi_B": PURPLE_A, r"\vec{B}": cobalt_blue, r"\vec{A}": ORANGE}
        )
        flat_flux_equation.fix_in_frame()
        flat_flux_equation.next_to(flat_surface_text, DOWN, buff=0.4)
        
        # Fade in the new texts
        self.play(
            FadeIn(flat_surface_text)
        )  # ⏱️ t = 0:42.00
        self.wait(3)  # ⏱️ t = 0:43.00
        self.play(    
            FadeInByLetter(flat_flux_equation),
            run_time=1.0
        )  # ⏱️ t = 0:46.00
        self.wait(1.5)  # ⏱️ t = 0:47.00
        
        # ReplacementTransform to Phi_B = B A cos(theta)
        flat_flux_equation_scalar = Tex(
            r"\Phi_B = B A \cos(\theta)",
            font_size=44,
            color=WHITE,
            t2c={r"B": cobalt_blue, r"\Phi_B": PURPLE_A,r"A": ORANGE, r"\theta": GREEN}
        )
        flat_flux_equation_scalar.fix_in_frame()
        flat_flux_equation_scalar.move_to(flat_flux_equation.get_center())
        
        self.play(
            ReplacementTransform(flat_flux_equation, flat_flux_equation_scalar),
            run_time=1.0
        )  # ⏱️ t = 0:48.50
        self.wait(0.5)  # ⏱️ t = 0:49.50
        
        # Fade out original equation by letter and shift up the new texts
        original_equation_pos = flux_equation.get_center()
        
        # Calculate positions: "For a flat surface:" goes where equation was, equation goes below
        flat_surface_target = original_equation_pos
        flat_equation_target = original_equation_pos + DOWN * 0.6  # Spacing between text and equation
        
        self.play(
            FadeOutByLetter(flux_equation, run_time=1.0),
            flat_surface_text.animate.move_to(flat_surface_target),
            flat_flux_equation_scalar.animate.move_to(flat_equation_target),
            run_time=1.0
        )  # ⏱️ t = 0:50.00
        self.wait(9.5)  # ⏱️ t = 0:51.00
        
        # Animate camera reorientation
        self.play(
            self.camera.frame.animate.reorient(0, 0, 0, (0.72, 0.52, 0.0), 4.48),
            run_time=2.0
        )  # ⏱️ t = 1:00.50
        self.wait(0.5)  # ⏱️ t = 1:02.50
        
        # === FULL ROTATION OF PLANE AND VECTOR (2π) ===
        rotation_axis = OUT  # Rotate around axis coming out of screen
        rotation_center = plane_center
        full_rotation_angle = 2 * PI
        self.play(
            Rotate(surface_plane_obj, full_rotation_angle, axis=rotation_axis, about_point=rotation_center),
            Rotate(surface_mesh, full_rotation_angle, axis=rotation_axis, about_point=rotation_center),
            Rotate(area_vector_arrow, full_rotation_angle, axis=rotation_axis, about_point=rotation_center),
            run_time=4.0
        )  # ⏱️ t = 1:03.00
        self.wait(8.5)  # ⏱️ t = 1:07.00
        self.play(FlashAround(flat_flux_equation_scalar[3]))  # ⏱️ t = 1:15.50
        self.wait(0.5)  # ⏱️ t = 1:16.50
        self.play(FlashAround(flat_flux_equation_scalar[4]))  # ⏱️ t = 1:17.00
        self.wait(1)  # ⏱️ t = 1:18.00
        self.play(FlashAround(flat_flux_equation_scalar[5:11]))  # ⏱️ t = 1:19.00
        self.wait(4.5)  # ⏱️ t = 1:20.00
        self.play(FlashAround(flat_flux_equation_scalar[0:2]))  # ⏱️ t = 1:24.50
        # === "How to vary Φ_B:" TEXT ===
        how_to_vary_text = TexText(r"How to vary $\Phi_B$:", font_size=36, color=WHITE,t2c={r"B": cobalt_blue, r"\Phi_B": PURPLE_A,r"A": ORANGE, r"\theta": GREEN})
        how_to_vary_text.fix_in_frame()
        how_to_vary_text.next_to(flat_flux_equation_scalar, DOWN, buff=0.5)
        self.wait(1.5)  # ⏱️ t = 1:25.50
        self.play(FadeIn(how_to_vary_text), run_time=1.0)  # ⏱️ t = 1:27.00
        self.wait(1.5)  # ⏱️ t = 1:28.00
        
        # === HIGHLIGHT FIELD LINES AND BLOCKS, WRITE "Vary B" ===
        blocks_group = Group(n_block, s_block, center_field_line)
        
        # self.play(HazeAround(blocks_group, run_time=1.0))
        vary_b_text = TexText(r"Vary $B$", font_size=32, color=WHITE,t2c={r"B": cobalt_blue, r"\Phi_B": PURPLE_A,r"A": ORANGE, r"\theta": GREEN})
        vary_b_text.fix_in_frame()
        vary_b_text.next_to(how_to_vary_text, DOWN, buff=0.4)
        self.play(
            FadeIn(vary_b_text),
            run_time=1.0
        )  # ⏱️ t = 1:29.50
        self.wait(0.5)  # ⏱️ t = 1:30.50
        
        # Unhighlight
        
        # === HIGHLIGHT PLANE AND VECTOR, WRITE "Vary A" ===
        plane_group = Group(surface_plane_obj, surface_mesh, area_vector_arrow)
        # self.play(HazeAround(plane_group, run_time=1.0))
        vary_a_text = TexText(r"Vary $A$", font_size=32, color=WHITE,t2c={r"B": cobalt_blue, r"\Phi_B": PURPLE_A,r"A": ORANGE, r"\theta": GREEN})
        vary_a_text.fix_in_frame()
        vary_a_text.next_to(vary_b_text, DOWN, buff=0.3)
        self.play(
            FadeIn(vary_a_text),
            run_time=1.0
        )  # ⏱️ t = 1:31.00
        self.wait(0.5)  # ⏱️ t = 1:32.00
        
        # === ROTATE PLANE 90 DEGREES CLOCKWISE (PERPENDICULAR TO FIELD) ===
        # Rotate plane and arrow around OUT axis (z-axis, perpendicular to UP and RIGHT)
        # This rotates around the axis coming out of the screen
        rotation_axis = OUT
        rotation_angle = -90 * DEGREES  # Negative for clockwise
        
        # Store rotation center
        rotation_center = plane_center
        

        
        # === WRITE "Vary θ" TEXT ===
        vary_theta_text = TexText(
            r"Vary $\theta$",
            font_size=32,
            color=WHITE,
            t2c={r"$\vec{B}$": cobalt_blue, r"$\vec{A}$": ORANGE, r"\theta": GREEN}
        )
        vary_theta_text.fix_in_frame()
        vary_theta_text.next_to(vary_a_text, DOWN, buff=0.3)
        self.play(FadeIn(vary_theta_text), run_time=1.0)  # ⏱️ t = 1:32.50

        self.wait(1.5)  # ⏱️ t = 1:33.50
        self.play(FlashAround(vary_b_text))  # ⏱️ t = 1:35.00
        self.wait(5)  # ⏱️ t = 1:36.00
        self.play(FlashAround(vary_a_text))  # ⏱️ t = 1:41.00
        self.wait(2)  # ⏱️ t = 1:42.00
        self.play(vary_b_text.animate.shift(LEFT*0.7),vary_a_text.animate.shift(LEFT*0.7),vary_theta_text.animate.shift(LEFT*0.7))  # ⏱️ t = 1:44.00

        # === DRAW PARENTHESES AND LABELS ===
        # Large parenthesis } to the right of "Vary B" and "Vary A"
        vary_b_a_group = VGroup(vary_b_text, vary_a_text)
        large_brace = Tex(r"\}", font_size=90, color=WHITE)
        large_brace.fix_in_frame()
        large_brace.next_to(vary_b_a_group, RIGHT, buff=0.3)
        # Center vertically with the group
        large_brace.move_to(np.array([large_brace.get_center()[0], vary_b_a_group.get_center()[1], 0]))
        
        difficult_text = TexText("Difficult", font_size=28, color=WHITE)
        difficult_text.fix_in_frame()
        difficult_text.next_to(large_brace, RIGHT, buff=0.3)
        self.play(
            DrawBorderThenFill(large_brace),
            FadeInByLetter(difficult_text),
            run_time=1.0
        )  # ⏱️ t = 1:45.00
        self.wait(1.5)  # ⏱️ t = 1:46.00
        self.play(FlashAround(vary_theta_text))  # ⏱️ t = 1:47.50
        self.wait(0.5)  # ⏱️ t = 1:48.50

        
        # Smaller parenthesis } to the right of "Vary θ"
        small_brace = Tex(r"\}", font_size=50, color=WHITE)
        small_brace.fix_in_frame()
        small_brace.next_to(vary_theta_text, RIGHT, buff=0.35)
        # Align with vary_theta_text center
        small_brace.move_to(np.array([small_brace.get_center()[0], vary_theta_text.get_center()[1], 0]))
        
        easy_text = TexText("Easy", font_size=28, color=WHITE)
        easy_text.fix_in_frame()
        easy_text.next_to(small_brace, RIGHT, buff=0.46)
        
        self.play(
            DrawBorderThenFill(small_brace),
            FadeInByLetter(easy_text),
            run_time=1.0
        )  # ⏱️ t = 1:49.00
        self.wait(1.0)  # ⏱️ t = 1:50.00
        
        # === FULL ROTATION OF PLANE AND VECTOR (2π) ===
        full_rotation_angle = 2 * PI
        self.play(
            Rotate(surface_plane_obj, full_rotation_angle, axis=rotation_axis, about_point=rotation_center),
            Rotate(surface_mesh, full_rotation_angle, axis=rotation_axis, about_point=rotation_center),
            Rotate(area_vector_arrow, full_rotation_angle, axis=rotation_axis, about_point=rotation_center),
            run_time=4.0
        )  # ⏱️ t = 1:51.00
        self.wait(1.0)  # ⏱️ t = 1:55.00
        
        # === FADE OUT BY LETTER ALL TEXT IN UPPER RIGHT ===
        # Collect all fixed-in-frame text elements
        fixed_text_elements = [
            flat_surface_text,
            flat_flux_equation_scalar,
            how_to_vary_text,
            vary_b_text,
            vary_a_text,
            vary_theta_text,
            large_brace,
            difficult_text,
            small_brace,
            easy_text
        ]
        
        self.play(
            *[FadeOutByLetter(text, run_time=1.0) for text in fixed_text_elements],
            run_time=1.0
        )  # ⏱️ t = 1:56.00
        self.wait(0.5)  # ⏱️ t = 1:57.00
        
        # === REORIENT CAMERA ===
        self.play(
            self.camera.frame.animate.reorient(28, 66, 0, (0.23, -0.1, 0.02), 2.26),
            run_time=2.0
        )  # ⏱️ t = 1:57.50
        self.wait(9)  # ⏱️ t = 1:59.50
        
        # === FADE OUT MESH, PLANE, AND ARROW ===
        self.play(
            FadeOut(surface_mesh, run_time=0.5),
            FadeOut(surface_plane_obj, run_time=0.5),
            FadeOut(area_vector_arrow, run_time=0.5)
        )  # ⏱️ t = 2:08.50
        self.wait(0.5)  # ⏱️ t = 2:09.00
        
        # === FADE IN NEW SILVER PLANE ===
        # Create identical plane but with shiny silver color
        silver_plane = ParametricSurface(
            uv_func=auxiliary_plane,
            u_range=(-plane_size / 2, plane_size / 2),
            v_range=(-plane_size / 2, plane_size / 2),
            resolution=(10, 10),
            color=GREY  # Silver/grey color
        )
        silver_plane.set_opacity(0.9)
        silver_plane.set_shading(reflectiveness=0.8, gloss=0.7, shadow=0.2)  # Shiny silver
        
        self.play(
            DrawMeshThenFill3D(silver_plane),
            run_time=1.0
        )  # ⏱️ t = 2:09.50
        self.wait(0.5)  # ⏱️ t = 2:10.50
        
        # === GLOWDOTS SPREADING ANIMATION (like capacitor4) ===
        # Create grid of glowdots that spread from center
        num_dots_x = 8
        num_dots_y = 8
        total_dots = num_dots_x * num_dots_y
        
        # Calculate target positions on the plane surface
        edge_buffer = 0.1
        target_positions = []
        x_spacing = (plane_size - 2*edge_buffer) / (num_dots_x - 1) if num_dots_x > 1 else 0
        z_spacing = (plane_size - 2*edge_buffer) / (num_dots_y - 1) if num_dots_y > 1 else 0
        
        # Plane is in y-z plane, so x is constant (0), y and z vary
        dot_y_position = plane_center[1]  # y position of plane center
        for i in range(num_dots_x):
            for j in range(num_dots_y):
                y_pos = plane_center[1] - plane_size/2 + edge_buffer + i * x_spacing
                z_pos = plane_center[2] - plane_size/2 + edge_buffer + j * z_spacing
                target_positions.append(np.array([plane_center[0], y_pos, z_pos]))
        
        # Start all dots at center of plane
        center_position = plane_center.copy()
        
        # Create glow dots starting at center
        glow_dots = Group()
        dot_positions = [center_position.copy() for _ in range(total_dots)]
        
        bright_blue = "#00D9FF"  # Bright cyan-blue for visibility
        for i in range(total_dots):
            glow_dot = GlowDot(radius=0.08, color=bright_blue, glow_factor=4.5)
            glow_dot.move_to(center_position)
            glow_dot.set_opacity(0)  # Start invisible
            glow_dots.add(glow_dot)
        
        self.add(glow_dots)
        
        # Function to animate dots spreading from center
        def update_dots_spreading(mob, alpha):
            max_dist = np.linalg.norm(np.array([plane_size/2, 0, plane_size/2]))
            
            for idx, (dot, target_pos) in enumerate(zip(glow_dots, target_positions)):
                dist_from_center = np.linalg.norm(target_pos - center_position)
                norm_dist = dist_from_center / max_dist if max_dist > 0 else 0
                
                # Dots appear progressively from center outward
                appearance_delay = norm_dist * 0.4
                dot_alpha = max(0, min(1, (alpha - appearance_delay) / (1 - appearance_delay + 0.01)))
                
                dot.set_opacity(dot_alpha)
                
                if dot_alpha > 0:
                    # Interpolate from center to target
                    base_progress = dot_alpha * 0.8 + 0.2
                    final_pos = center_position + (target_pos - center_position) * base_progress
                    dot_positions[idx] = final_pos
                    dot.move_to(final_pos)
        
        dummy_dots = Dot().set_opacity(0)
        self.add(dummy_dots)
        self.play(
            UpdateFromAlphaFunc(dummy_dots, update_dots_spreading),
            run_time=2.0
        )  # ⏱️ t = 2:11.00
        self.remove(dummy_dots)
        
        # Ensure all dots are fully visible
        for dot in glow_dots:
            dot.set_opacity(1.0)
        
        self.wait(6.5)  # ⏱️ t = 2:13.00
        
        # === FADE OUT PLANE AND GLOWDOTS ===
        self.play(
            FadeOut(silver_plane, run_time=0.5),
            FadeOut(glow_dots, run_time=0.5)
        )  # ⏱️ t = 2:19.50
        self.wait(0.5)  # ⏱️ t = 2:20.00
        
        # === CREATE 3D WIRE LOOP (SIMPLE SQUARE) ===
        # Wire loop goes around the edges of the plane (same size)
        wire_radius = 0.02
        wire_color = WHITE #"#B87333"  # Copper color
        
        # Define the square path
        half_size = plane_size / 2
        wire_segments = Group()
        
        # Plane is in y-z plane, so x = plane_center[0] (constant)
        x_const = plane_center[0]
        
        # Create simple square path: 4 corners
        # Top-right, Bottom-right, Bottom-left, Top-left
        path_points = [
            np.array([x_const, plane_center[1] + half_size, plane_center[2] + half_size]),  # Top-right
            np.array([x_const, plane_center[1] - half_size, plane_center[2] + half_size]),  # Bottom-right
            np.array([x_const, plane_center[1] - half_size, plane_center[2] - half_size]),  # Bottom-left
            np.array([x_const, plane_center[1] + half_size, plane_center[2] - half_size]),  # Top-left
        ]
        
        # Create wire segments along the path
        for i in range(len(path_points)):
            start = path_points[i]
            end = path_points[(i + 1) % len(path_points)]
            
            direction = normalize(end - start)
            length = get_norm(end - start)
            
            wire_segment = Cylinder(
                radius=wire_radius,
                height=length,
                axis=direction,
                color=wire_color,
                resolution=(8, 4),
            )
            wire_segment.move_to((start + end) / 2)
            wire_segments.add(wire_segment)
        
        wire_loop = wire_segments
        wire_loop.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
        
        self.play(
            *[DrawMeshThenFill3D(seg) for seg in wire_segments],
            run_time=2.0
        )  # ⏱️ t = 2:20.50
        # self.wait(1.0)
        
        # === FADE IN GLOWDOTS EVENLY SPACED AROUND WIRE ===
        num_wire_dots = 12
        wire_glowdots = Group()
        
        for i in range(num_wire_dots):
            t = i / num_wire_dots
            # Find position along path
            total_path_length = len(path_points)
            segment_idx = int(t * total_path_length) % total_path_length
            next_idx = (segment_idx + 1) % total_path_length
            
            # Interpolate between path points
            local_t = (t * total_path_length) % 1.0
            pos = path_points[segment_idx] + (path_points[next_idx] - path_points[segment_idx]) * local_t
            
            wire_dot = GlowDot(radius=0.06, color=bright_blue, glow_factor=3.0)
            wire_dot.move_to(pos)
            wire_dot.set_opacity(0)
            wire_glowdots.add(wire_dot)
        
        # self.add(wire_glowdots)
        # self.play(
        #     *[FadeIn(dot, run_time=0.5) for dot in wire_glowdots],
        #     run_time=1.0
        # )
        self.wait(0.5)  # ⏱️ t = 2:22.50
        
        # === REORIENT CAMERA BACK ===
        self.play(
            self.camera.frame.animate.reorient(0, 0, 0, (0.72, 0.52, 0.0), 4.48),
            run_time=2.0
        )  # ⏱️ t = 2:23.00
        self.wait(1.5)  # ⏱️ t = 2:25.00
        
        # === FADE IN FARADAY'S LAW EQUATION ===
        faraday_equation = Tex(
            r"\mathcal{E} = -\frac{d\Phi_B}{dt}",
            font_size=52,
            color=WHITE,
            t2c={r"\mathcal{E}": TEAL, r"\Phi_B": PURPLE_A}
        )
        faraday_equation.fix_in_frame()
        faraday_equation.move_to(np.array([4.8, 3, 0]))  # Upper right
        self.play(FadeInByLetter(faraday_equation), run_time=1.5)  # ⏱️ t = 2:26.50
        self.wait(6)  # ⏱️ t = 2:28.00
        self.play(FlashAround(faraday_equation[4:6]))  # ⏱️ t = 2:34.00
        self.play(FlashAround(faraday_equation[0]))  # ⏱️ t = 2:35.00

        # === FLASHAROUND Φ_B AND ℰ ===
        # Use indexing to get parts
        # try:
        #     phi_b_part = faraday_equation[r"\Phi_B"]
        #     self.play(FlashAround(phi_b_part, run_time=0.8))
        # except:
        #     pass
        # self.wait(0.3)
        # try:
        #     emf_part = faraday_equation[r"\mathcal{E}"]
        #     self.play(FlashAround(emf_part, run_time=0.8))
        # except:
        #     pass
        self.wait(1)  # ⏱️ t = 2:36.00
        
        # === REPLACEMENT TRANSFORM TO ∫ E⃗ · dℓ = dΦ_B/dt ===
        faraday_integral = Tex(
            r"\int \vec{E} \cdot d\vec{\ell} = -\frac{d\Phi_B}{dt}",
            font_size=52,
            color=WHITE,
            t2c={r"\vec{E}": YELLOW, r"\Phi_B": PURPLE_A, r"d\vec{\ell}": ORANGE}
        )
        faraday_integral.fix_in_frame()
        faraday_integral.move_to(faraday_equation.get_center())
        
        self.play(
            ReplacementTransform(faraday_equation, faraday_integral),
            run_time=1.5
        )  # ⏱️ t = 2:37.00
        self.wait(4)  # ⏱️ t = 2:38.50
        
        # === FLASHAROUND E⃗ ===
        self.play(FlashAround(faraday_integral[1:3]))  # ⏱️ t = 2:42.50
        # try:
        #     e_field_part = faraday_integral[r"\vec{E}"]
        #     self.play(FlashAround(e_field_part, run_time=0.8))
        # except:
        #     pass
        self.wait(4.5)  # ⏱️ t = 2:43.50
        
        # === WRITE REFERENCE TEXT BELOW EQUATION ===
        reference_text = TexText(
            r"Basic electricity lectures 3 and 4: \\ Electric fields and Potential",
            font_size=28,
            color=WHITE
        )
        reference_text.fix_in_frame()
        reference_text.next_to(faraday_integral, DOWN, buff=0.4)
        self.play(FadeInByLetter(reference_text), run_time=1.5)  # ⏱️ t = 2:48.00
        self.wait(2.5)  # ⏱️ t = 2:49.50
        self.play(FadeOut(reference_text, run_time=1.0))  # ⏱️ t = 2:52.00
        self.wait(3)  # ⏱️ t = 2:53.00
        self.play(FlashAround(faraday_integral[4:7]))  # ⏱️ t = 2:56.00
        self.wait(2)  # ⏱️ t = 2:57.00
        # === HIGHLIGHT WIRE LOOP ===
        wire_highlight = create_3d_wire_highlight(
            wire_loop,
            highlight_color=YELLOW,
            glow_radius=0.12,
            num_layers=4,
            max_opacity=0.5
        )
        self.play(FadeIn(wire_highlight), run_time=1)  # ⏱️ t = 2:59.00
        self.play(FadeOut(wire_highlight), run_time=1)  # ⏱️ t = 3:00.00
        self.wait(1.5)  # ⏱️ t = 3:01.00
        
        # === FADE IN PLANE AND ARROW AGAIN ===
        self.play(
            DrawMeshThenFill3D(surface_plane_obj),
            DrawMeshThenFill3D(area_vector_arrow),
            run_time=2
        )  # ⏱️ t = 3:02.50
        self.wait(0.5)  # ⏱️ t = 3:04.50
        
        # === HIGHLIGHT PLANE AND ARROW ===
        plane_highlight_group = Group(surface_plane_obj, area_vector_arrow)
        # self.play(HazeAround(plane_highlight_group, run_time=1.0))
        self.wait(3.5)  # ⏱️ t = 3:05.00
        
        # === FADE OUT PLANE AND ARROW ===
        self.play(
            FadeOut(surface_plane_obj, run_time=0.5),
            FadeOut(area_vector_arrow, run_time=0.5)
        )  # ⏱️ t = 3:08.50
        self.wait(0.5)  # ⏱️ t = 3:09.00
        self.wait(0.5)  # ⏱️ t = 3:09.50
        # Removed extra rotations that were causing synchronization issues
        self.wait(2)  # ⏱️ t = 3:10.00
        self.play(FlashAround(faraday_integral[0:7]),run_time=2)  # ⏱️ t = 3:12.00
        self.wait(1)  # ⏱️ t = 3:14.00
        # Removed extra rotation back
        self.wait(3)  # ⏱️ t = 3:15.00 (compensate for removed rotation time)  # ⏱️ t = 3:15.00
        
        # === ROTATING WIRE LOOP WITH ELECTRIC FIELD VECTOR ===
        # Parameters for rotation and electric field
        rotation_omega = 2 * PI / 4.0  # Angular frequency: 4 seconds per rotation
        magnetic_field_B = 1.0  # Magnetic field strength (arbitrary units)
        loop_area = plane_size * plane_size  # Area of square loop
        loop_perimeter = 4 * plane_size  # Perimeter of square loop
        
        # Rotation tracker
        rotation_time_tracker = ValueTracker(0.0)
        rotation_axis = OUT.copy()  # Rotate around axis coming out of screen (same as plane)
        
        # Select one electron to track (use the first one)
        tracked_electron_idx = 0
        tracked_electron = wire_glowdots[tracked_electron_idx]
        
        # Initial position parameter along the wire path (0 to 1, going around the square)
        electron_path_param = ValueTracker(0.0)
        
        # Function to get position along wire path (before rotation)
        def get_wire_path_position(t_param):
            """Get position along wire path, t_param from 0 to 1"""
            # Normalize t_param to [0, 1) range
            t_param = t_param % 1.0
            # Handle edge case where modulo gives exactly 1.0 due to floating point
            if t_param >= 1.0 or t_param < 0.0:
                t_param = 0.0
            
            # Square has 4 edges, each edge is 0.25 of the path
            edge_length = 0.25
            num_edges = len(path_points)
            
            # Calculate edge index with safety bounds
            # Use floor division and clamp to prevent index out of range
            edge_idx_float = t_param / edge_length
            # Clamp to [0, num_edges) to ensure valid index
            edge_idx_float = np.clip(edge_idx_float, 0, num_edges - 1e-10)
            edge_idx = int(edge_idx_float)
            # Final safety check
            edge_idx = min(edge_idx, num_edges - 1)
            
            local_t = (t_param % edge_length) / edge_length
            
            # Get the two corner points for this edge
            p1 = path_points[edge_idx]
            p2 = path_points[(edge_idx + 1) % num_edges]
            
            # Interpolate along this edge
            pos = p1 + (p2 - p1) * local_t
            return pos
        
        # Function to get tangent direction at a point on the wire path
        def get_wire_tangent(t_param):
            """Get tangent direction (unit vector) along wire path at t_param"""
            # Normalize t_param to [0, 1) range
            t_param = t_param % 1.0
            # Handle edge case where modulo gives exactly 1.0 due to floating point
            if t_param >= 1.0 or t_param < 0.0:
                t_param = 0.0
            
            edge_length = 0.25
            num_edges = len(path_points)
            
            # Calculate edge index with safety bounds
            edge_idx_float = t_param / edge_length
            # Clamp to [0, num_edges) to ensure valid index
            edge_idx_float = np.clip(edge_idx_float, 0, num_edges - 1e-10)
            edge_idx = int(edge_idx_float)
            # Final safety check
            edge_idx = min(edge_idx, num_edges - 1)
            
            # Get the two corner points for this edge
            p1 = path_points[edge_idx]
            p2 = path_points[(edge_idx + 1) % num_edges]
            
            # Tangent is along the edge direction
            tangent = normalize(p2 - p1)
            return tangent
        
        # Create electric field arrow (initially invisible)
        e_field_arrow = Arrow3D(
            start=plane_center,
            end=plane_center,
            thickness=0.08,
            height=0.15,
            base_radius=0.08,
            color=YELLOW,
            resolution=12
        ).set_color(YELLOW)
        e_field_arrow.set_opacity(0.0)  # Start invisible
        self.add(e_field_arrow)
        
        # Store initial wire loop and electron positions (before any rotation)
        initial_wire_loop_center = plane_center.copy()
        
        # Store initial positions of all electrons
        initial_electron_positions = []
        for i in range(num_wire_dots):
            dot_t = i / num_wire_dots
            initial_pos = get_wire_path_position(dot_t)
            initial_electron_positions.append(initial_pos)
        
        # Function to update everything (electron, wire rotation, electric field)
        def update_rotation_system(mob, dt):
            # Update rotation time (only increment once)
            rotation_time_tracker.increment_value(dt)
            t = rotation_time_tracker.get_value()
            
            # Calculate rotation angle
            rotation_angle = rotation_omega * t
            
            # Rotation matrix components for rotation around z-axis (OUT)
            # x' = x*cos(θ) - y*sin(θ)
            # y' = x*sin(θ) + y*cos(θ)
            # z' = z (unchanged)
            cos_a = np.cos(rotation_angle)
            sin_a = np.sin(rotation_angle)
            
            # Update electron path parameter (drift due to current)
            # The drift is small and oscillates with the EMF
            # EMF = -dΦ/dt = -BAω sin(ωt)
            # Current direction follows the EMF, so drift velocity is proportional to sin(ωt)
            drift_speed = 0.05  # Small drift speed (arbitrary)
            drift_velocity = drift_speed * np.sin(rotation_omega * t)
            electron_path_param.increment_value(drift_velocity * dt)
            
            # Get electron position on unrotated wire
            electron_t = electron_path_param.get_value()
            electron_pos_unrotated = get_wire_path_position(electron_t)
            
            # Rotate electron position around rotation center (around z-axis/OUT)
            relative_pos = electron_pos_unrotated - initial_wire_loop_center
            rotated_x = relative_pos[0] * cos_a - relative_pos[1] * sin_a
            rotated_y = relative_pos[0] * sin_a + relative_pos[1] * cos_a
            electron_pos_rotated = np.array([
                rotated_x,
                rotated_y,
                relative_pos[2]  # z unchanged
            ]) + initial_wire_loop_center
            
            # Update electron position
            tracked_electron.move_to(electron_pos_rotated)
            
            # Rotate wire loop incrementally
            wire_loop.rotate(
                rotation_omega * dt,
                axis=rotation_axis,
                about_point=initial_wire_loop_center
            )
            
            # Rotate all other electrons to match wire rotation
            for i, dot in enumerate(wire_glowdots):
                if dot != tracked_electron:
                    # Get initial position of this electron
                    initial_pos = initial_electron_positions[i]
                    relative_dot_pos = initial_pos - initial_wire_loop_center
                    rotated_dot_x = relative_dot_pos[0] * cos_a - relative_dot_pos[1] * sin_a
                    rotated_dot_y = relative_dot_pos[0] * sin_a + relative_dot_pos[1] * cos_a
                    dot_pos_rotated = np.array([
                        rotated_dot_x,
                        rotated_dot_y,
                        relative_dot_pos[2]  # z unchanged
                    ]) + initial_wire_loop_center
                    dot.move_to(dot_pos_rotated)
            
            # Calculate electric field magnitude: E = (BAω sin(ωt)) / L
            e_field_magnitude = (magnetic_field_B * loop_area * rotation_omega * np.sin(rotation_omega * t)) / loop_perimeter
            
            # Get tangent direction at electron position (before rotation)
            tangent_unrotated = get_wire_tangent(electron_t)
            
            # Rotate tangent direction (around z-axis/OUT)
            rel_tan = tangent_unrotated - initial_wire_loop_center
            rotated_tan_x = rel_tan[0] * cos_a - rel_tan[1] * sin_a
            rotated_tan_y = rel_tan[0] * sin_a + rel_tan[1] * cos_a
            tangent_rotated = normalize(np.array([
                rotated_tan_x,
                rotated_tan_y,
                rel_tan[2]  # z unchanged
            ]))
            
            # Electric field vector: magnitude * tangent direction
            e_field_length = abs(e_field_magnitude) * 0.5  # Scale factor for visualization
            e_field_direction = tangent_rotated if e_field_magnitude >= 0 else -tangent_rotated
            
            # Update electric field arrow
            arrow_start = electron_pos_rotated
            arrow_end = electron_pos_rotated + e_field_direction * e_field_length
            
            # Update arrow using put_start_and_end_on
            e_field_arrow.put_start_and_end_on(arrow_start, arrow_end)
            
            # Set opacity based on magnitude (fade to 0 when magnitude is 0)
            max_e_field = (magnetic_field_B * loop_area * rotation_omega) / loop_perimeter
            opacity = abs(e_field_magnitude) / max_e_field if max_e_field > 0 else 0.0
            e_field_arrow.set_opacity(opacity)
        
        # Add updater to a dummy object that runs every frame
        rotation_updater_dummy = Dot().set_opacity(0)
        self.add(rotation_updater_dummy)
        rotation_updater_dummy.add_updater(update_rotation_system)
        
        # Rotate for 2 full rotations
        rotation_duration = 2 * 2 * PI / rotation_omega  # 2 full rotations
        

        self.wait(3)  # ⏱️ t = 3:18.00
        # Let the animation run for the duration
        dummy_rotation = Dot().set_opacity(0)
        self.add(dummy_rotation)
        self.play(
            UpdateFromAlphaFunc(
                dummy_rotation,
                lambda mob, alpha: None,
                run_time=8.0
            )
        )  # ⏱️ t = 3:21.00
        self.remove(dummy_rotation)
        
        # Clear updaters
        rotation_updater_dummy.clear_updaters()
        self.remove(rotation_updater_dummy)
        self.wait(0.5)  # ⏱️ t = 3:29.00
        
        # === FADE OUT SINGLE ELECTRIC FIELD ARROW ===
        self.play(FadeOut(e_field_arrow), run_time=1)  # ⏱️ t = 3:29.50
        self.wait(0.5)  # ⏱️ t = 3:30.50
        
        # === CREATE ELECTRIC FIELD VECTORS FOR ALL GLOWDOTS ===
        # Create an electric field arrow for each glowdot
        e_field_arrows = Group()
        for i in range(num_wire_dots):
            # Get initial position for this electron
            dot_t = i / num_wire_dots
            electron_pos_unrotated = get_wire_path_position(dot_t)
            
            # Create arrow at initial position (will be updated by updater)
            e_field_arrow_dot = Arrow3D(
                start=electron_pos_unrotated,
                end=electron_pos_unrotated,
                thickness=0.08,
                height=0.15,
                base_radius=0.08,
                color=YELLOW,
                resolution=12
            ).set_color(YELLOW)
            e_field_arrow_dot.set_opacity(0.0)  # Start invisible (will be set by updater)
            e_field_arrows.add(e_field_arrow_dot)
        
        self.add(e_field_arrows)
        
        # Update function for all field vectors and wire rotation
        def update_all_field_vectors_and_rotation(mob, dt):
            # Update rotation time (only increment once)
            rotation_time_tracker.increment_value(dt)
            t = rotation_time_tracker.get_value()
            
            # Calculate rotation angle
            rotation_angle = rotation_omega * t
            
            # Rotation matrix components for rotation around z-axis (OUT)
            cos_a = np.cos(rotation_angle)
            sin_a = np.sin(rotation_angle)
            
            # Rotate wire loop incrementally
            wire_loop.rotate(
                rotation_omega * dt,
                axis=rotation_axis,
                about_point=initial_wire_loop_center
            )
            
            # Calculate electric field magnitude: E = (BAω sin(ωt)) / L
            e_field_magnitude = (magnetic_field_B * loop_area * rotation_omega * np.sin(rotation_omega * t)) / loop_perimeter
            max_e_field = (magnetic_field_B * loop_area * rotation_omega) / loop_perimeter
            opacity = abs(e_field_magnitude) / max_e_field if max_e_field > 0 else 0.0
            
            # Update each electron and its field vector
            for i, (dot, e_arrow) in enumerate(zip(wire_glowdots, e_field_arrows)):
                # Get electron position on unrotated wire
                dot_t = i / num_wire_dots
                electron_pos_unrotated = get_wire_path_position(dot_t)
                
                # Rotate electron position around rotation center
                relative_pos = electron_pos_unrotated - initial_wire_loop_center
                rotated_x = relative_pos[0] * cos_a - relative_pos[1] * sin_a
                rotated_y = relative_pos[0] * sin_a + relative_pos[1] * cos_a
                electron_pos_rotated = np.array([
                    rotated_x,
                    rotated_y,
                    relative_pos[2]  # z unchanged
                ]) + initial_wire_loop_center
                
                # Update electron position
                dot.move_to(electron_pos_rotated)
                
                # Get tangent direction at electron position (before rotation)
                tangent_unrotated = get_wire_tangent(dot_t)
                
                # Rotate tangent direction (around z-axis/OUT)
                rel_tan = tangent_unrotated - initial_wire_loop_center
                rotated_tan_x = rel_tan[0] * cos_a - rel_tan[1] * sin_a
                rotated_tan_y = rel_tan[0] * sin_a + rel_tan[1] * cos_a
                tangent_rotated = normalize(np.array([
                    rotated_tan_x,
                    rotated_tan_y,
                    rel_tan[2]  # z unchanged
                ]))
                
                # Electric field vector: magnitude * tangent direction
                e_field_length = abs(e_field_magnitude) * 0.5  # Scale factor for visualization
                e_field_direction = tangent_rotated if e_field_magnitude >= 0 else -tangent_rotated
                
                # Update electric field arrow
                arrow_start = electron_pos_rotated
                arrow_end = electron_pos_rotated + e_field_direction * e_field_length
                
                # Update arrow
                e_arrow.put_start_and_end_on(arrow_start, arrow_end)
                e_arrow.set_opacity(opacity)
        
        # Create new updater dummy for all field vectors
        all_field_vectors_updater = Dot().set_opacity(0)
        self.add(all_field_vectors_updater)
        all_field_vectors_updater.add_updater(update_all_field_vectors_and_rotation)
        
        # Initialize field arrows by running updater once
        update_all_field_vectors_and_rotation(all_field_vectors_updater, 0.0)
        
        # Fade in all field arrows (they're already positioned correctly)
        self.play(
            *[FadeIn(arrow, run_time=1) for arrow in e_field_arrows],
            run_time=1.0
        )  # ⏱️ t = 3:31.00
        self.wait(1)  # ⏱️ t = 3:32.00
        
        # Rotate for 3 full rotations
        rotation_duration_3 = 5 * 2 * PI / rotation_omega  # 3 full rotations
        
        # Let the animation run for 3 full rotations
        dummy_rotation_3 = Dot().set_opacity(0)
        self.add(dummy_rotation_3)
        self.play(
            UpdateFromAlphaFunc(
                dummy_rotation_3,
                lambda mob, alpha: None,
                run_time=20
            )
        )  # ⏱️ t = 3:33.00
        self.remove(dummy_rotation_3)
        
        # Don't fade out field arrows yet - keep them for the graph section
        # Just clear the updater temporarily
        all_field_vectors_updater.clear_updaters()
        self.remove(all_field_vectors_updater)
        self.wait(2)  # ⏱️ t = 3:53.00
        
        # === ANIMATE OUT EQUATION ===
        self.play(FadeOut(faraday_integral), run_time=1.0)  # ⏱️ t = 3:55.00
        # self.wait(0.5)
        
        # === CHANGE CAMERA ===
        self.play(
            self.camera.frame.animate.reorient(0, 0, 0, (0.00, -0.97, 0.0), 4.56),
            run_time=2.0
        )  # ⏱️ t = 3:56.00
        # self.wait(0.5)
        
        # === CREATE V VS T GRAPH (like Generator2) ===
        # Graph center in lower half of screen, centered horizontally
        graph_center = np.array([0, -2.5, 0])
        
        # Create axes
        axes = Axes(
            x_range=[0, 16, 1],
            y_range=[-1.5, 1.5, 0.5],
            width=4,
            height=2.5,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        axes.move_to(graph_center)
        axes.fix_in_frame()
        
        # Add axis labels
        axes_labels = VGroup(
            Tex("t", font_size=32, color=WHITE),
            Tex("V", font_size=32, color=WHITE).set_color(TEAL)
        )
        axes_labels[0].next_to(axes.x_axis.get_end(), DOWN, buff=0.1)
        axes_labels[1].next_to(axes.y_axis.get_end(), LEFT, buff=0.1)
        axes_labels.fix_in_frame()
        
        # Voltage dot and trail (manual trail to avoid recursion issues)
        origin = axes.coords_to_point(0, 0)
        voltage_dot = GlowDot(radius=0.15, color=TEAL, glow_factor=3.0)
        voltage_dot.move_to(origin)
        voltage_dot.fix_in_frame()
        
        # Create manual trail (VMobject that we'll update manually)
        voltage_trail = VMobject(color=TEAL, stroke_width=5, stroke_opacity=0.8)
        voltage_trail.fix_in_frame()
        voltage_trail.set_points_as_corners([origin])
        
        # Fade in graph
        self.play(
            DrawBorderThenFill(axes),
            DrawBorderThenFill(axes_labels),
            run_time=1.0
        )  # ⏱️ t = 3:58.00
        # self.wait(0.5)
        
        # === START ROTATION AND PLOT V SIMULTANEOUSLY ===
        # First, ensure wire loop is at 0 degrees before starting
        # === MEASURE AND RESET WIRE LOOP TO 0 DEGREES ===
        # Get a reference point on the wire loop to measure current rotation
        # Use the first electron's initial position as reference
        reference_point_initial = initial_electron_positions[0] if initial_electron_positions else plane_center
        reference_point_current = wire_glowdots[0].get_center() if len(wire_glowdots) > 0 else plane_center
        
        # Calculate vectors from rotation center to both positions (project to xy plane for z-axis rotation)
        expected_vec = reference_point_initial[:2] - initial_wire_loop_center[:2]
        current_vec = reference_point_current[:2] - initial_wire_loop_center[:2]
        
        # Calculate angle between these vectors
        current_rotation_angle = 0.0
        if get_norm(expected_vec) > 0.001 and get_norm(current_vec) > 0.001:
            expected_vec_norm = normalize(expected_vec)
            current_vec_norm = normalize(current_vec)
            
            # Use dot product to find angle
            cos_angle = np.clip(np.dot(expected_vec_norm, current_vec_norm), -1.0, 1.0)
            angle_between = np.arccos(cos_angle)
            
            # Determine sign using cross product (for z-axis rotation, positive = counterclockwise)
            cross_z = expected_vec_norm[0] * current_vec_norm[1] - expected_vec_norm[1] * current_vec_norm[0]
            if cross_z < 0:
                angle_between = -angle_between
            
            current_rotation_angle = angle_between
        
        # Rotate wire loop back to 0 degrees if needed (BEFORE adding updaters)
        if abs(current_rotation_angle) > 0.01:  # Only rotate if angle is significant
            self.play(
                Rotate(
                    wire_loop,
                    -current_rotation_angle,  # Rotate back by measured angle to get to 0 degrees
                    axis=rotation_axis,
                    about_point=initial_wire_loop_center
                ),
                run_time=0.5
            )  # ⏱️ t = 3:59.00
            # Also update electron positions to match
            for i, dot in enumerate(wire_glowdots):
                initial_pos = initial_electron_positions[i]
                dot.move_to(initial_pos)
        
        # Reset rotation time tracker to 0 to ensure synchronization
        rotation_time_tracker.set_value(0.0)
        
        # Voltage parameters (matching Generator2)
        V_max = 1.2
        omega_ac = rotation_omega  # Use same omega as rotation
        
        # Store trail points
        trail_points = []
        max_trail_points = 1000  # Limit trail length
        last_t_graph = [0.0]  # Track last t_graph value to detect wrap-around
        
        # Voltage trail updater (manual update to avoid recursion)
        # x_range is [0, 16], so we wrap at 16
        graph_x_max = 16.0
        def update_voltage_trail(mob, dt):
            t_current = rotation_time_tracker.get_value()
            t_graph = t_current % graph_x_max
            # AC voltage: V = -V_max * sin(ωt) (negative sign to match rotation)
            V = -V_max * np.sin(omega_ac * t_current)
            new_point = axes.coords_to_point(t_graph, V)
            
            # Check if we've wrapped around (jumped back to start)
            # If t_graph is much smaller than last_t_graph, we wrapped
            if len(trail_points) > 0 and last_t_graph[0] > graph_x_max * 0.8 and t_graph < graph_x_max * 0.2:
                # Wrapped around - clear trail (brief gap, no tail)
                trail_points.clear()
                trail_points.append(new_point)
            else:
                # Normal progression - add point
                trail_points.append(new_point)
            
            # Update last_t_graph
            last_t_graph[0] = t_graph
            
            # Limit trail length
            if len(trail_points) > max_trail_points:
                trail_points[:] = trail_points[-max_trail_points:]
            
            # Update trail (only if we have at least 2 points)
            if len(trail_points) > 1:
                mob.set_points_as_corners(trail_points)
            elif len(trail_points) == 1:
                # Single point - no visible trail
                mob.set_points_as_corners([new_point, new_point])
        
        # Voltage dot updater (synchronized with rotation)
        def update_voltage_dot(mob, dt):
            t_current = rotation_time_tracker.get_value()
            t_graph = t_current % graph_x_max  # Wrap at graph_x_max (16.0)
            # AC voltage: V = -V_max * sin(ωt) (negative sign to match rotation)
            V = -V_max * np.sin(omega_ac * t_current)
            x = axes.coords_to_point(t_graph, 0)[0]
            y = axes.coords_to_point(0, V)[1]
            mob.move_to([x, y, 0])
        
        # Combined updater for wire rotation, electrons, and field vectors (synchronized with voltage)
        def update_wire_rotation_with_voltage_and_fields(mob, dt):
            rotation_time_tracker.increment_value(dt)
            t = rotation_time_tracker.get_value()
            rotation_angle = rotation_omega * t
            
            cos_a = np.cos(rotation_angle)
            sin_a = np.sin(rotation_angle)
            
            # Rotate wire loop
            wire_loop.rotate(
                rotation_omega * dt,
                axis=rotation_axis,
                about_point=initial_wire_loop_center
            )
            
            # Calculate electric field magnitude: E = (BAω sin(ωt)) / L
            e_field_magnitude = (magnetic_field_B * loop_area * rotation_omega * np.sin(rotation_omega * t)) / loop_perimeter
            max_e_field = (magnetic_field_B * loop_area * rotation_omega) / loop_perimeter
            opacity = abs(e_field_magnitude) / max_e_field if max_e_field > 0 else 0.0
            
            # Update each electron and its field vector
            for i, (dot, e_arrow) in enumerate(zip(wire_glowdots, e_field_arrows)):
                # Get electron position on unrotated wire
                dot_t = i / num_wire_dots
                electron_pos_unrotated = get_wire_path_position(dot_t)
                
                # Rotate electron position around rotation center
                relative_pos = electron_pos_unrotated - initial_wire_loop_center
                rotated_x = relative_pos[0] * cos_a - relative_pos[1] * sin_a
                rotated_y = relative_pos[0] * sin_a + relative_pos[1] * cos_a
                electron_pos_rotated = np.array([
                    rotated_x,
                    rotated_y,
                    relative_pos[2]
                ]) + initial_wire_loop_center
                
                # Update electron position
                dot.move_to(electron_pos_rotated)
                
                # Get tangent direction at electron position (before rotation)
                tangent_unrotated = get_wire_tangent(dot_t)
                
                # Rotate tangent direction (around z-axis/OUT)
                rel_tan = tangent_unrotated - initial_wire_loop_center
                rotated_tan_x = rel_tan[0] * cos_a - rel_tan[1] * sin_a
                rotated_tan_y = rel_tan[0] * sin_a + rel_tan[1] * cos_a
                tangent_rotated = normalize(np.array([
                    rotated_tan_x,
                    rotated_tan_y,
                    rel_tan[2]  # z unchanged
                ]))
                
                # Electric field vector: magnitude * tangent direction
                e_field_length = abs(e_field_magnitude) * 0.5  # Scale factor for visualization
                e_field_direction = tangent_rotated if e_field_magnitude >= 0 else -tangent_rotated
                
                # Update electric field arrow
                arrow_start = electron_pos_rotated
                arrow_end = electron_pos_rotated + e_field_direction * e_field_length
                
                # Update arrow
                e_arrow.put_start_and_end_on(arrow_start, arrow_end)
                e_arrow.set_opacity(opacity)
        
        # Add updaters (wire is now at 0 degrees, so everything will be synchronized)
        self.add(voltage_trail)
        voltage_trail.add_updater(update_voltage_trail)
        self.play(FadeIn(voltage_dot), run_time=0.5)  # ⏱️ t = 3:59.50
        voltage_dot.add_updater(update_voltage_dot)
        
        # Combined updater for wire, electrons, and field vectors
        wire_rotation_dummy = Dot().set_opacity(0)
        self.add(wire_rotation_dummy)
        wire_rotation_dummy.add_updater(update_wire_rotation_with_voltage_and_fields)
        
        # Let it run for several rotations to show the graph
        graph_duration = 3 * 2 * PI / rotation_omega  # 4 full rotations
        
        dummy_graph = Dot().set_opacity(0)
        self.add(dummy_graph)
        self.play(
            UpdateFromAlphaFunc(
                dummy_graph,
                lambda mob, alpha: None,
                run_time=12
            )
        )  # ⏱️ t = 4:00.00
        self.remove(dummy_graph)
        
        # Clear updaters
        # voltage_trail.clear_updaters()
        # voltage_dot.clear_updaters()
        wire_rotation_dummy.clear_updaters()
        self.remove(wire_rotation_dummy)
        
        # Fade out electric field arrows
        self.play(FadeOut(e_field_arrows),run_time=0.5)  # ⏱️ t = 4:12.00
        self.wait(0.5)  # ⏱️ t = 4:12.50
        
        # === PAUSE ANIMATION ===
        # Clear all updaters to pause
        wire_rotation_dummy.clear_updaters()
        self.remove(wire_rotation_dummy)
        voltage_trail.clear_updaters()
        voltage_dot.clear_updaters()
        # self.wait(0.5)
        
        # === FADE OUT V VS T GRAPH ===
        self.play(
            FadeOut(axes, run_time=1.0),
            FadeOut(axes_labels, run_time=1.0),
            FadeOut(voltage_trail, run_time=1.0),
            FadeOut(voltage_dot, run_time=1.0)
        )  # ⏱️ t = 4:13.00
        # self.wait(0.5)
        
        # === REORIENT CAMERA ===
        self.play(
            self.camera.frame.animate.reorient(0, 81, 0, (-0.01, 0.13, 0.46), 3.57),
            run_time=1.5
        )  # ⏱️ t = 4:14.00
        # self.wait(0.5)
        
        # === ROTATE OLD WIRE LOOP ===
        # Rotate by PI/2 around the OUT axis
        rotation_axis = OUT  # Rotate around z-axis
        rotation_center_old = plane_center  # Rotate around plane center
        rotation_angle = PI / 2
        
        self.play(
            Rotate(wire_loop, rotation_angle, axis=rotation_axis, about_point=rotation_center_old),
            run_time=1.5
        )  # ⏱️ t = 4:15.50
        self.wait(0.5)  # ⏱️ t = 4:17.00
        
        # === FADE OUT OLD WIRE SQUARE ===
        self.play(FadeOut(wire_loop), run_time=1.0)  # ⏱️ t = 4:17.50
        # self.wait(0.5)
        
        # === CREATE NEW WIRE SQUARE WITH GAP ===
        # The gap should face upward in the new camera orientation (+z direction)
        # Gap is on the top edge (highest z value) of the square
        # NOTE: All new wires will be created already rotated by PI/2 around OUT axis
        gap_size = 0.15  # Size of the gap
        wire_segments_new = Group()
        
        # Rotation parameters (same as applied to old wire_loop)
        rotation_angle_new = PI / 2
        rotation_axis_new = OUT  # Rotate around z-axis
        rotation_center_new = plane_center  # Rotation center
        
        # Rotation matrix for rotation around OUT (z-axis) by PI/2
        # Rotation around z-axis: (x, y, z) -> (-y, x, z)
        cos_angle = np.cos(rotation_angle_new)
        sin_angle = np.sin(rotation_angle_new)
        def rotate_point_around_z(point, center):
            """Rotate a point around z-axis (OUT) by rotation_angle_new"""
            relative = point - center
            rotated_relative = np.array([
                cos_angle * relative[0] - sin_angle * relative[1],
                sin_angle * relative[0] + cos_angle * relative[1],
                relative[2]
            ])
            return center + rotated_relative
        
        def rotate_vector_around_z(vec):
            """Rotate a vector around z-axis (OUT) by rotation_angle_new"""
            return np.array([
                cos_angle * vec[0] - sin_angle * vec[1],
                sin_angle * vec[0] + cos_angle * vec[1],
                vec[2]
            ])
        
        # Create path with gap on top edge
        # Top edge goes from top-left to top-right, but has a gap in the middle
        gap_half = gap_size / 2
        
        # Path points: start from top-right, go to gap start, then gap end, then continue
        # First define points in original orientation
        top_right_orig = np.array([x_const, plane_center[1] + half_size, plane_center[2] + half_size])
        gap_start_orig = np.array([x_const, plane_center[1] + gap_half, plane_center[2] + half_size])
        gap_end_orig = np.array([x_const, plane_center[1] - gap_half, plane_center[2] + half_size])
        bottom_right_orig = np.array([x_const, plane_center[1] - half_size, plane_center[2] + half_size])
        bottom_left_orig = np.array([x_const, plane_center[1] - half_size, plane_center[2] - half_size])
        top_left_orig = np.array([x_const, plane_center[1] + half_size, plane_center[2] - half_size])
        
        # Apply rotation to all points
        top_right = rotate_point_around_z(top_right_orig, rotation_center_new)
        gap_start = rotate_point_around_z(gap_start_orig, rotation_center_new)
        gap_end = rotate_point_around_z(gap_end_orig, rotation_center_new)
        bottom_right = rotate_point_around_z(bottom_right_orig, rotation_center_new)
        bottom_left = rotate_point_around_z(bottom_left_orig, rotation_center_new)
        top_left = rotate_point_around_z(top_left_orig, rotation_center_new)
        
        # Create wire segments (with gap on top edge)
        # Segment 1: top-right to gap_start
        if get_norm(gap_start - top_right) > 0.01:
            seg1 = Cylinder(
                radius=wire_radius,
                height=get_norm(gap_start - top_right),
                axis=normalize(gap_start - top_right),
                color=wire_color,
                resolution=(8, 4),
            )
            seg1.move_to((top_right + gap_start) / 2)
            wire_segments_new.add(seg1)
        
        # Segment 2: gap_end to bottom-right
        seg2 = Cylinder(
            radius=wire_radius,
            height=get_norm(bottom_right - gap_end),
            axis=normalize(bottom_right - gap_end),
            color=wire_color,
            resolution=(8, 4),
        )
        seg2.move_to((gap_end + bottom_right) / 2)
        wire_segments_new.add(seg2)
        
        # Segment 3: bottom-right to bottom-left
        seg3 = Cylinder(
            radius=wire_radius,
            height=get_norm(bottom_left - bottom_right),
            axis=normalize(bottom_left - bottom_right),
            color=wire_color,
            resolution=(8, 4),
        )
        seg3.move_to((bottom_right + bottom_left) / 2)
        wire_segments_new.add(seg3)
        
        # Segment 4: bottom-left to top-left
        seg4 = Cylinder(
            radius=wire_radius,
            height=get_norm(top_left - bottom_left),
            axis=normalize(top_left - bottom_left),
            color=wire_color,
            resolution=(8, 4),
        )
        seg4.move_to((bottom_left + top_left) / 2)
        wire_segments_new.add(seg4)
        
        # Segment 5: top-left pointing directly up (vertical) to wire above it
        # top_left is at z = plane_center[2] - half_size, point directly up to z = plane_center[2] + half_size
        # At the same y position (plane_center[1] + half_size) and x position (x_const)
        wire_connection_point_orig = np.array([x_const, plane_center[1] + half_size, plane_center[2] + half_size])
        wire_connection_point = rotate_point_around_z(wire_connection_point_orig, rotation_center_new)
        seg5 = Cylinder(
            radius=wire_radius,
            height=get_norm(wire_connection_point - top_left),
            axis=normalize(wire_connection_point - top_left),
            color=wire_color,
            resolution=(8, 4),
        )
        seg5.move_to((top_left + wire_connection_point) / 2)
        wire_segments_new.add(seg5)
        
        wire_loop_new = wire_segments_new
        wire_loop_new.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
        
        self.play(
            *[DrawMeshThenFill3D(seg) for seg in wire_segments_new],
            run_time=2.0
        )  # ⏱️ t = 4:18.50
        # self.wait(0.5)
        
        # === ADD TWO PERPENDICULAR WIRES FROM GAP ===
        # Wires extend upward (+z direction) from the gap
        # Gap center is at plane_center[1], plane_center[2] + half_size
        # Apply rotation to gap center and all wire positions
        gap_center_y = plane_center[1]
        gap_center_z = plane_center[2] + half_size
        gap_center_orig = np.array([x_const, gap_center_y, gap_center_z])
        gap_center = rotate_point_around_z(gap_center_orig, rotation_center_new)
        
        # Wire 1: shorter wire (from gap_start side)
        # Use the already-rotated gap_start position
        wire1_length = 0.4
        wire1_start = gap_start.copy()  # gap_start is already rotated
        wire1_end_offset = rotate_vector_around_z(np.array([0, 0, wire1_length]))
        wire1_end = wire1_start + wire1_end_offset
        wire1 = Cylinder(
            radius=wire_radius,
            height=wire1_length,
            axis=normalize(wire1_end - wire1_start),
            color=wire_color,
            resolution=(8, 4),
        )
        wire1.move_to((wire1_start + wire1_end) / 2)
        wire1.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
        
        # Wire 2: longer wire (from gap_end side, ~50% longer)
        # Use the already-rotated gap_end position
        wire2_length = wire1_length * 2.5  # 50% longer
        wire2_start = gap_end.copy()  # gap_end is already rotated
        wire2_end_offset = rotate_vector_around_z(np.array([0, 0, wire2_length]))
        wire2_end = wire2_start + wire2_end_offset
        wire2 = Cylinder(
            radius=wire_radius,
            height=wire2_length,
            axis=normalize(wire2_end - wire2_start),
            color=wire_color,
            resolution=(8, 4),
        )
        wire2.move_to((wire2_start + wire2_end) / 2)
        wire2.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
        
        self.play(
            DrawMeshThenFill3D(wire1),
            DrawMeshThenFill3D(wire2),
            run_time=1.0
        )  # ⏱️ t = 4:20.50
        # self.wait(0.5)
        
        # === ADD SMALL WIRES AT END OF WIRE1 ===
        # Small wire pointing outwards (perpendicular to wire1, in +y direction)
        # Apply rotation to the direction vector
        small_wire1_length = 0.12
        small_wire1_start = wire1_end.copy()
        small_wire1_dir_orig = np.array([0, small_wire1_length, 0])
        small_wire1_dir = rotate_vector_around_z(small_wire1_dir_orig)
        small_wire1_end = small_wire1_start + small_wire1_dir
        small_wire1 = Cylinder(
            radius=wire_radius,
            height=small_wire1_length,
            axis=normalize(small_wire1_end - small_wire1_start),
            color=wire_color,
            resolution=(8, 4),
        )
        small_wire1.move_to((small_wire1_start + small_wire1_end) / 2)
        small_wire1.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
        
        # Another short wire parallel to main wires (pointing up, +z direction)
        # Note: +z direction doesn't change with rotation around z-axis, so this stays the same
        short_wire_length = 0.3
        short_wire_start = small_wire1_end.copy()
        short_wire_end = short_wire_start + np.array([0, 0, short_wire_length])
        short_wire = Cylinder(
            radius=wire_radius,
            height=short_wire_length,
            axis=normalize(short_wire_end - short_wire_start),
            color=wire_color,
            resolution=(8, 4),
        )
        short_wire.move_to((short_wire_start + short_wire_end) / 2)
        short_wire.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
        
        self.play(
            DrawMeshThenFill3D(small_wire1),
            DrawMeshThenFill3D(short_wire),
            run_time=1.0
        )  # ⏱️ t = 4:21.50
        # self.wait(0.5)
        
        # === CREATE SLIP RINGS (3D ANNULUSES) ===
        # NOTE: Wires are already rotated by PI/2, so slip rings should be positioned accordingly
        # Helper function to create a 3D annulus (hollow cylinder)
        def create_annulus_3d(inner_radius, outer_radius, height, center_pos, axis_direction=OUT, resolution=(32, 8)):
            """
            Create a 3D annulus (hollow cylinder) using ParametricSurface.
            axis_direction: direction of the cylinder axis (default OUT = z-axis)
            """
            annulus_group = Group()
            
            # Normalize axis direction
            axis = normalize(axis_direction)
            
            # Create two perpendicular vectors to the axis
            if abs(np.dot(axis, UP)) < 0.9:
                v1 = normalize(np.cross(axis, UP))
            else:
                v1 = normalize(np.cross(axis, RIGHT))
            v2 = normalize(np.cross(axis, v1))
            
            # Outer cylindrical surface
            def outer_cylinder_func(u, v):
                # u: angle around circle [0, 2π]
                # v: height along axis [-height/2, height/2]
                angle = u
                cos_a = np.cos(angle)
                sin_a = np.sin(angle)
                point_on_circle = outer_radius * (cos_a * v1 + sin_a * v2)
                height_offset = v * axis
                return center_pos + point_on_circle + height_offset
            
            outer_cylinder = ParametricSurface(
                uv_func=outer_cylinder_func,
                u_range=(0, TAU),
                v_range=(-height/2, height/2),
                resolution=resolution,
                color=GREY,
            )
            annulus_group.add(outer_cylinder)
            
            # Inner cylindrical surface (facing inward)
            def inner_cylinder_func(u, v):
                angle = u
                cos_a = np.cos(angle)
                sin_a = np.sin(angle)
                point_on_circle = inner_radius * (cos_a * v1 + sin_a * v2)
                height_offset = v * axis
                return center_pos + point_on_circle + height_offset
            
            inner_cylinder = ParametricSurface(
                uv_func=inner_cylinder_func,
                u_range=(0, TAU),
                v_range=(-height/2, height/2),
                resolution=resolution,
                color=GREY,
            )
            annulus_group.add(inner_cylinder)
            
            # Top annular surface (connecting outer and inner)
            def top_ring_func(u, v):
                # u: angle around circle [0, 2π]
                # v: radius [inner_radius, outer_radius]
                angle = u
                r = inner_radius + v * (outer_radius - inner_radius)
                cos_a = np.cos(angle)
                sin_a = np.sin(angle)
                point_on_circle = r * (cos_a * v1 + sin_a * v2)
                height_offset = (height/2) * axis
                return center_pos + point_on_circle + height_offset
            
            top_ring = ParametricSurface(
                uv_func=top_ring_func,
                u_range=(0, TAU),
                v_range=(0, 1),
                resolution=resolution,
                color=GREY,
            )
            annulus_group.add(top_ring)
            
            # Bottom annular surface
            def bottom_ring_func(u, v):
                angle = u
                r = inner_radius + v * (outer_radius - inner_radius)
                cos_a = np.cos(angle)
                sin_a = np.sin(angle)
                point_on_circle = r * (cos_a * v1 + sin_a * v2)
                height_offset = (-height/2) * axis
                return center_pos + point_on_circle + height_offset
            
            bottom_ring = ParametricSurface(
                uv_func=bottom_ring_func,
                u_range=(0, TAU),
                v_range=(0, 1),
                resolution=resolution,
                color=GREY,
            )
            annulus_group.add(bottom_ring)
            
            return annulus_group
        
        # Slip ring 1: around both wires at the base (near the square)
        # The ring should wrap around both wires, so it needs to be centered between them
        # and have a large enough inner radius to fit both wires
        slip_ring1_inner_radius = 0.2  # Inner radius (hole size)
        slip_ring1_outer_radius = 0.4  # Outer radius
        slip_ring1_height = 0.3  # Thickness of the ring
        slip_ring1_z_pos = gap_center_z + 0.6  # Height position (z offset from gap)
        slip_ring1_center = np.array([x_const, gap_center_y, slip_ring1_z_pos])
        
        # Create slip ring 1 (horizontal, wrapping around vertical wires)
        # Axis is vertical (OUT = +z), so rings are horizontal
        slip_ring1 = create_annulus_3d(
            inner_radius=slip_ring1_inner_radius,
            outer_radius=slip_ring1_outer_radius,
            height=slip_ring1_height,
            center_pos=slip_ring1_center,
            axis_direction=OUT,  # Vertical axis, so rings are horizontal
            resolution=(32, 8)
        )
        for surf in slip_ring1:
            surf.set_shading(reflectiveness=0.5, gloss=0.4, shadow=0.2)
        
        # Slip ring 2: further up, only around the longer wire (wire2)
        slip_ring2_inner_radius = 0.1
        slip_ring2_outer_radius = 0.3
        slip_ring2_height = 0.3
        slip_ring2_z_pos = gap_center_z + wire2_length   # Further up along wire2
        slip_ring2_center = np.array([x_const, gap_center_y , slip_ring2_z_pos])
        
        slip_ring2 = create_annulus_3d(
            inner_radius=slip_ring2_inner_radius,
            outer_radius=slip_ring2_outer_radius,
            height=slip_ring2_height,
            center_pos=slip_ring2_center,
            axis_direction=OUT,  # Vertical axis, so rings are horizontal
            resolution=(32, 8)
        )
        for surf in slip_ring2:
            surf.set_shading(reflectiveness=0.5, gloss=0.4, shadow=0.2)
        
        self.play(
            *[DrawMeshThenFill3D(surf) for surf in slip_ring1],
            *[DrawMeshThenFill3D(surf) for surf in slip_ring2],
            run_time=1.5
        )  # ⏱️ t = 4:22.50
        # self.wait(1.0)
        
        # === ROTATE WIRE SQUARE AND ATTACHED WIRES ===
        # Rotate by PI/2 around the OUT axis (same as previous rotation)
        # COMMENTED OUT - rotation already done earlier
        # rotation_axis = OUT  # Rotate around z-axis
        # rotation_center = gap_center  # Rotate around gap center
        # rotation_angle = PI / 2
        # 
        # # Group all wires to rotate together
        # wires_to_rotate = Group(wire_loop_new, wire1, wire2, small_wire1, short_wire)
        # 
        # self.play(
        #     Rotate(wires_to_rotate, rotation_angle, axis=rotation_axis, about_point=rotation_center),
        #     run_time=2.0
        # )
        # self.wait(0.5)
        
        # === ADD PERPENDICULAR WIRES FROM ANNULUSES ===
        # Two wires pointing perpendicular from the annuluses (horizontal, in +x direction)
        # They should be parallel to each other and perpendicular to the main wires
        perpendicular_wire_length = 0.6
        
        # Wire from slip ring 1 (pointing in +x direction, from the right side of the annulus)
        perp_wire1_start = slip_ring1_center + np.array([slip_ring1_outer_radius, 0, 0])
        perp_wire1_end = perp_wire1_start + np.array([perpendicular_wire_length, 0, 0])
        perp_wire1 = Cylinder(
            radius=wire_radius,
            height=perpendicular_wire_length,
            axis=normalize(perp_wire1_end - perp_wire1_start),
            color=wire_color,
            resolution=(8, 4),
        )
        perp_wire1.move_to((perp_wire1_start + perp_wire1_end) / 2)
        perp_wire1.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
        
        # Wire from slip ring 2 (pointing in +x direction, from the right side of the annulus)
        perp_wire2_start = slip_ring2_center + np.array([slip_ring2_outer_radius, 0, 0])
        perp_wire2_end = perp_wire2_start + np.array([perpendicular_wire_length, 0, 0])
        perp_wire2 = Cylinder(
            radius=wire_radius,
            height=perpendicular_wire_length,
            axis=normalize(perp_wire2_end - perp_wire2_start),
            color=wire_color,
            resolution=(8, 4),
        )
        perp_wire2.move_to((perp_wire2_start + perp_wire2_end) / 2)
        perp_wire2.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
        
        self.play(
            DrawMeshThenFill3D(perp_wire1),
            DrawMeshThenFill3D(perp_wire2),
            run_time=1.0
        )  # ⏱️ t = 4:24.00
        self.wait(0.5)  # ⏱️ t = 4:25.00
        
        # === ADD "TO CIRCUIT" TEXT ===
        # Text between the two perpendicular wires
        to_circuit_text = TexText("To circuit", font_size=36, color=WHITE)
        # to_circuit_text.fix_in_frame()
        # Position between the two wires (midpoint in x, average y position)
        text_x = (perp_wire1_end[0] + perp_wire2_end[0]) / 2
        text_y = (perp_wire1_end[1] + perp_wire2_end[1]) / 2
        to_circuit_text.move_to(np.array([text_x, text_y, 0]))
        
        # self.play(FadeIn(to_circuit_text), run_time=1.0)
        # self.wait(1.0)
        
        # === REORIENT CAMERA ===
        self.play(
            self.camera.frame.animate.reorient(0, 71, 0, (-0.14, 0.31, 1.12), 5.48),
            run_time=2.0
        )  # ⏱️ t = 4:25.50
        # self.wait(0.5)
        
        # === FADE BACK IN VOLTAGE GRAPH (UPPER RIGHT QUADRANT) ===
        # Create axes in upper right quadrant
        graph_center_upper_right = np.array([4.5, 2, 0])  # Upper right quadrant
        axes_new = Axes(
            x_range=[0, 16, 1],
            y_range=[-1.5, 1.5, 0.5],
            width=3.5,
            height=2.0,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        axes_new.move_to(graph_center_upper_right)
        axes_new.fix_in_frame()
        
        # Add axis labels
        axes_labels_new = VGroup(
            Tex("t", font_size=28, color=WHITE),
            Tex("V", font_size=28, color=TEAL).set_color(TEAL)
        )
        axes_labels_new[0].next_to(axes_new.x_axis.get_end(), DOWN, buff=0.1)
        axes_labels_new[1].next_to(axes_new.y_axis.get_end(), LEFT, buff=0.1)
        axes_labels_new.fix_in_frame()
        
        # Voltage dot and trail
        origin_new = axes_new.coords_to_point(0, 0)
        voltage_dot_new = GlowDot(radius=0.12, color=TEAL, glow_factor=3.0)
        voltage_dot_new.move_to(origin_new)
        voltage_dot_new.fix_in_frame()
        
        # Manual trail for voltage graph
        voltage_trail_new = VMobject(color=TEAL, stroke_width=4, stroke_opacity=0.8)
        voltage_trail_new.fix_in_frame()
        voltage_trail_new.set_points_as_corners([origin_new])
        
        self.play(
            DrawBorderThenFill(axes_new),
            DrawBorderThenFill(axes_labels_new),
            run_time=1.0
        )  # ⏱️ t = 4:27.50
        self.wait(0.5)  # ⏱️ t = 4:28.50
        
        # === SET UP CONTINUOUS ROTATION AND GRAPH UPDATE ===
        # Parameters for rotation (same as before)
        rotation_omega_new = 2 * PI / 4.0  # Angular frequency: 4 seconds per rotation
        rotation_time_tracker_new = ValueTracker(0.0)
        rotation_axis_new = OUT.copy()  # Rotate around z-axis
        
        # Voltage parameters
        V_max_new = 1.2
        omega_ac_new = rotation_omega_new
        graph_x_max_new = 16.0
        
        # Store trail points
        trail_points_new = []
        max_trail_points_new = 1000
        last_t_graph_new = [0.0]
        
        # Voltage trail updater
        def update_voltage_trail_new(mob, dt):
            t_current = rotation_time_tracker_new.get_value()
            t_graph = t_current % graph_x_max_new
            # Calculate rotation angle and use it for voltage (synchronized with wire rotation)
            rotation_angle = rotation_omega_new * t_current
            # Voltage should match rotation angle: V = V_max * sin(θ)
            V = V_max_new * np.sin(rotation_angle)
            new_point = axes_new.coords_to_point(t_graph, V)
            
            if len(trail_points_new) > 0 and last_t_graph_new[0] > graph_x_max_new * 0.8 and t_graph < graph_x_max_new * 0.2:
                trail_points_new.clear()
                trail_points_new.append(new_point)
            else:
                trail_points_new.append(new_point)
            
            last_t_graph_new[0] = t_graph
            
            if len(trail_points_new) > max_trail_points_new:
                trail_points_new[:] = trail_points_new[-max_trail_points_new:]
            
            if len(trail_points_new) > 1:
                mob.set_points_as_corners(trail_points_new)
            elif len(trail_points_new) == 1:
                mob.set_points_as_corners([new_point, new_point])
        
        # Voltage dot updater
        def update_voltage_dot_new(mob, dt):
            t_current = rotation_time_tracker_new.get_value()
            t_graph = t_current % graph_x_max_new
            # Calculate rotation angle and use it for voltage (synchronized with wire rotation)
            rotation_angle = rotation_omega_new * t_current
            # Voltage should match rotation angle: V = V_max * sin(θ)
            V = V_max_new * np.sin(rotation_angle)
            x = axes_new.coords_to_point(t_graph, 0)[0]
            y = axes_new.coords_to_point(0, V)[1]
            mob.move_to([x, y, 0])
        
        # Combined updater for wire rotation and graph
        def update_wire_rotation_and_graph(mob, dt):
            rotation_time_tracker_new.increment_value(dt)
            t = rotation_time_tracker_new.get_value()
            
            # Rotate wire square and attached wires
            wire_group_to_rotate = Group(wire_loop_new, wire1, wire2, small_wire1, short_wire)
            wire_group_to_rotate.rotate(
                rotation_omega_new * dt,
                axis=rotation_axis_new,
                about_point=gap_center
            )
        
        # === MEASURE AND RESET WIRE LOOP TO 0 DEGREES BEFORE ADDING UPDATERS ===
        # Get the unrotated position (gap_start_orig was defined earlier)
        gap_start_orig_unrotated = np.array([x_const, plane_center[1] + gap_half, plane_center[2] + half_size])
        
        # Get current position (gap_start is already rotated)
        current_gap_start_pos = gap_start.copy()
        
        # Calculate vectors from gap_center to both positions (project to xy plane for z-axis rotation)
        expected_vec = gap_start_orig_unrotated[:2] - gap_center[:2]
        current_vec = current_gap_start_pos[:2] - gap_center[:2]
        
        # Calculate angle between these vectors
        current_rotation_angle = 0.0
        if get_norm(expected_vec) > 0.001 and get_norm(current_vec) > 0.001:
            expected_vec_norm = normalize(expected_vec)
            current_vec_norm = normalize(current_vec)
            
            # Use dot product to find angle
            cos_angle = np.clip(np.dot(expected_vec_norm, current_vec_norm), -1.0, 1.0)
            angle_between = np.arccos(cos_angle)
            
            # Determine sign using cross product (for z-axis rotation, positive = counterclockwise)
            cross_z = expected_vec_norm[0] * current_vec_norm[1] - expected_vec_norm[1] * current_vec_norm[0]
            if cross_z < 0:
                angle_between = -angle_between
            
            current_rotation_angle = angle_between
        
        # Rotate wire loop back to 0 degrees if needed (quick, no animation to keep timing)
        if abs(current_rotation_angle) > 0.01:  # Only rotate if angle is significant
            wire_group_to_reset = Group(wire_loop_new, wire1, wire2, small_wire1, short_wire)
            wire_group_to_reset.rotate(
                -current_rotation_angle,  # Rotate back by measured angle to get to 0 degrees
                axis=rotation_axis_new,
                about_point=gap_center
            )
        
        # Reset rotation time tracker to 0 to ensure synchronization
        rotation_time_tracker_new.set_value(0.0)
        
        # Add updaters
        self.add(voltage_trail_new)
        voltage_trail_new.add_updater(update_voltage_trail_new)
        self.add(voltage_dot_new)
        voltage_dot_new.add_updater(update_voltage_dot_new)
        
        # Add rotation updater
        rotation_updater_dummy = Dot().set_opacity(0)
        self.add(rotation_updater_dummy)
        rotation_updater_dummy.add_updater(update_wire_rotation_and_graph)
        
        self.wait(1.5)  # ⏱️ t = 4:29.00
        
        # === ADD TEXT ON LEFT SIDE ===
        # "To rotate:" (underlined) - fixed in frame
        to_rotate_label = TexText("To rotate wire:", font_size=52, color=WHITE)
        to_rotate_label.fix_in_frame()
        to_rotate_label.move_to(np.array([-4, 3, 0]))  # Left side, upper
        to_rotate_underline = Underline(to_rotate_label, buff=0.1, stroke_width=2)
        to_rotate_underline.fix_in_frame()
        to_rotate_group = VGroup(to_rotate_label, to_rotate_underline)
        
        # List items
        water_text = TexText("Water flowing", font_size=40, color=WHITE)
        water_text.fix_in_frame()
        water_text.next_to(to_rotate_label, DOWN, buff=0.4)
        
        wind_text = TexText("Wind turbine", font_size=40, color=WHITE)
        wind_text.fix_in_frame()
        wind_text.next_to(water_text, DOWN, buff=0.3)
        
        steam_text = TexText("Rising steam", font_size=40, color=WHITE)
        steam_text.fix_in_frame()
        steam_text.next_to(wind_text, DOWN, buff=0.3)
        
        self.play(
            FadeIn(to_rotate_group)
        )  # ⏱️ t = 4:30.50
        self.wait(2.5)  # ⏱️ t = 4:31.50
        self.play(
            FadeInByLetter(water_text)
        )  # ⏱️ t = 4:34.00
        self.wait(1)  # ⏱️ t = 4:35.00
        self.play(
            FadeInByLetter(wind_text)
        )  # ⏱️ t = 4:36.00
        self.wait(0.5)  # ⏱️ t = 4:37.00
        self.play(
            FadeInByLetter(steam_text),
            run_time=1
        )  # ⏱️ t = 4:37.50
        self.wait(13.0)  # Long pause  # ⏱️ t = 4:38.50
        
        # === FADE OUT TEXT ===
        text_group = VGroup(to_rotate_group, water_text, wind_text, steam_text)
        self.play(FadeOut(text_group), run_time=1.0)  # ⏱️ t = 4:51.50
        # self.wait(1)
        
        # === WAIT FOR COMPLETE CYCLE BEFORE PAUSING ===
        # Calculate time until next complete cycle (theta = 0 mod 2π)
        current_t = rotation_time_tracker_new.get_value()
        current_theta = rotation_omega_new * current_t
        current_theta_mod = current_theta % (2 * PI)
        
        # Calculate time remaining until next cycle completes
        if current_theta_mod < 1e-6:
            # Already at cycle boundary, wait a tiny bit to ensure we're past it
            time_to_next_cycle = (2 * PI) / rotation_omega_new
        else:
            # Calculate angle remaining to complete cycle
            angle_remaining = (2 * PI) - current_theta_mod
            time_to_next_cycle = angle_remaining / rotation_omega_new
        
        # Wait until the next complete cycle
        self.wait(3.5000000000000004)  # Small buffer to ensure we're past the cycle  # ⏱️ t = 4:52.50
        # === REORIENT CAMERA ===
        self.play(
            self.camera.frame.animate.reorient(0, 71, 0, (-0.15, 1.58, 4.82), 5.48),
            run_time=2.0
        )  # ⏱️ t = 4:56.00
        # self.wait(0.5)
        
        # === PAUSE ANIMATION ===
        # Now the rotation should be at a complete cycle (theta = 0 mod 2π)
        voltage_trail_new.clear_updaters()
        voltage_dot_new.clear_updaters()
        rotation_updater_dummy.clear_updaters()
        self.remove(rotation_updater_dummy)
        
        # Snap rotation to exactly 0 degrees (mod 2π) to account for any accumulated errors
        current_t = rotation_time_tracker_new.get_value()
        current_theta = rotation_omega_new * current_t
        # Round to nearest multiple of 2π
        cycles_completed = round(current_theta / (2 * PI))
        exact_theta = cycles_completed * (2 * PI)
        exact_t = exact_theta / rotation_omega_new
        rotation_time_tracker_new.set_value(exact_t)
        
        # Ensure wire is at exact 0-degree position by rotating if needed
        current_theta_mod = current_theta % (2 * PI)
        if abs(current_theta_mod) > 1e-6:
            # Small correction rotation to snap to exactly 0
            correction_angle = -current_theta_mod
            wire_group_to_snap = Group(wire_loop_new, wire1, wire2, small_wire1, short_wire)
            wire_group_to_snap.rotate(
                correction_angle,
                axis=rotation_axis_new,
                about_point=gap_center
            )
        
        # self.wait(0.5)
        

        # === FADE OUT V VS T GRAPH ===
        self.play(
            FadeOut(axes_new, run_time=1.0),
            FadeOut(axes_labels_new, run_time=1.0),
            FadeOut(voltage_trail_new, run_time=1.0),
            FadeOut(voltage_dot_new, run_time=1.0)
        )  # ⏱️ t = 4:58.00
        # self.wait(0.5)
        
        # === FADE IN BIGGER GRAPH ON RIGHT SIDE ===
        graph_center_big = np.array([3.5, 0, 0])  # Right side, shifted left
        axes_big = Axes(
            x_range=[0, 2*PI, PI/4],
            y_range=[-1.8, 1.8, 0.6],  # Increased to accommodate 1.5x amplitude (1.2 * 1.5 = 1.8)
            width=5.0,
            height=3.0,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        axes_big.move_to(graph_center_big)
        axes_big.fix_in_frame()
        
        # Add axis labels
        axes_labels_big = VGroup(
            Tex(r"t", font_size=36, color=WHITE),
            Tex(r"V", font_size=36, color=WHITE).set_color(TEAL)
        )
        axes_labels_big[0].next_to(axes_big.x_axis.get_end(), DOWN, buff=0.1)
        axes_labels_big[1].next_to(axes_big.y_axis.get_end(), LEFT, buff=0.1)
        axes_labels_big.fix_in_frame()
        
        # Sinusoidal path (one cycle): V = sin(theta) for AC voltage
        def voltage_func(theta):
            return np.sin(theta)  # One cycle: sin(theta) from 0 to 2*PI
        sin_path = axes_big.get_graph(
            voltage_func,
            x_range=[0, 2*PI],
            color=TEAL,
            stroke_width=4
        )
        sin_path.fix_in_frame()
        
        self.play(
            DrawBorderThenFill(axes_big),
            DrawBorderThenFill(axes_labels_big),
            DrawBorderThenFill(sin_path),
            run_time=1.0
        )  # ⏱️ t = 4:59.00
        # self.wait(0.5)
        
        # Fade in sinusoidal path
        self.wait(0.5)  # ⏱️ t = 5:00.00
        
        # === ANIMATE WHITE GLOWDOT WITH VERTICAL LINE ===
        # White glowdot
        white_dot = GlowDot(radius=0.12, color=WHITE, glow_factor=3.0)
        white_dot.fix_in_frame()
        white_dot.move_to(axes_big.coords_to_point(0, voltage_func(0)))
        
        # Vertical line (from dot to x-axis) - using always_redraw
        def get_vertical_line():
            dot_pos = white_dot.get_center()
            x_val = axes_big.point_to_coords(dot_pos)[0]
            y_val = axes_big.point_to_coords(dot_pos)[1]
            x_axis_point = axes_big.coords_to_point(x_val, 0)
            return Line(
                x_axis_point,
                dot_pos,
                color=WHITE,
                stroke_width=2,
                stroke_opacity=1
            ).fix_in_frame()
        vertical_line = always_redraw(get_vertical_line)
        vertical_line.fix_in_frame()
        
        # Add dot and line
        self.add(vertical_line)
        self.play(FadeIn(white_dot), run_time=0.5)  # ⏱️ t = 5:00.50
        self.wait(0.5)  # ⏱️ t = 5:01.00
        
        # Animate dot moving along path once forward
        theta_tracker = ValueTracker(0.0)
        
        def update_white_dot(mob):
            theta = theta_tracker.get_value()
            y_val = voltage_func(theta)
            mob.move_to(axes_big.coords_to_point(theta, y_val))
        
        white_dot.add_updater(update_white_dot)
        
        self.play(
            theta_tracker.animate.set_value(2*PI),
            run_time=2.0,
            rate_func=linear
        )  # ⏱️ t = 5:01.50
        # Keep updater active for backward animation
        
        # Then back
        self.play(
            theta_tracker.animate.set_value(0.0),
            run_time=2.0,
            rate_func=linear
        )  # ⏱️ t = 5:03.50
        white_dot.clear_updaters()
        self.wait(2)  # ⏱️ t = 5:05.50
        
        # === FADE IN PHI_B EQUATION ===
        flux_equation_new = Tex(
            r"\Phi_B = \int_S \vec{B} \cdot \vec{dA}",
            font_size=52,
            color=WHITE,
            t2c={r"\Phi_B": PURPLE_A, r"\vec{B}": cobalt_blue, r"\vec{dA}": ORANGE}
        )
        flux_equation_new.fix_in_frame()
        flux_equation_new.move_to(np.array([-3.5, 2.5, 0]))  # Upper left
        self.play(FadeInByLetter(flux_equation_new), run_time=1.0)  # ⏱️ t = 5:07.50
        self.wait(3)  # ⏱️ t = 5:08.50
        
        # === WRITE "FOR A FLAT SURFACE:" ===
        flat_surface_text_new = TexText("For a flat surface:", font_size=36, color=WHITE)
        flat_surface_text_new.fix_in_frame()
        flat_surface_text_new.next_to(flux_equation_new, DOWN, buff=0.5)
        self.play(FadeIn(flat_surface_text_new), run_time=1.0)  # ⏱️ t = 5:11.50
        self.wait(2)  # ⏱️ t = 5:12.50
        
        # === WRITE PHI_B = BA COS(THETA) ===
        flat_flux_equation_scalar_new = Tex(
            r"\Phi_B = B A \cos(\theta)",
            font_size=44,
            color=WHITE,
            t2c={r"B": cobalt_blue, r"\Phi_B": PURPLE_A, r"A": ORANGE}
        )
        flat_flux_equation_scalar_new.fix_in_frame()
        flat_flux_equation_scalar_new.next_to(flat_surface_text_new, DOWN, buff=0.4)
        self.play(FadeInByLetter(flat_flux_equation_scalar_new), run_time=1.0)  # ⏱️ t = 5:14.50
        self.wait(1.5)  # ⏱️ t = 5:15.50
        self.play(FlashAround(flat_flux_equation_scalar_new[9]))  # ⏱️ t = 5:17.00
        self.wait(9)  # ⏱️ t = 5:18.00
        
        # === CONTINUOUSLY ANIMATE DOT ===
        def update_white_dot_continuous(mob, dt):
            theta = theta_tracker.get_value()
            theta += 0.5 * dt  # Speed of movement
            if theta > 2*PI:
                theta = 0.0  # Teleport back to start
            theta_tracker.set_value(theta)
            y_val = voltage_func(theta)
            mob.move_to(axes_big.coords_to_point(theta, y_val))
        
        white_dot.add_updater(update_white_dot_continuous)
        
        # === WRITE "f ROTATIONS PER SECOND" ===
        f_rotations_text = TexText(r"$f$ rotations per second", font_size=36, color=WHITE)
        f_rotations_text.fix_in_frame()
        f_rotations_text.next_to(flat_flux_equation_scalar_new, DOWN, buff=0.4)
        self.play(FadeInByLetter(f_rotations_text), run_time=1.0)  # ⏱️ t = 5:27.00
        self.wait(2.5)  # ⏱️ t = 5:28.00
        
        # === FADE IN ANGULAR FREQUENCY ===
        angular_freq_text = TexText(r"$\omega = 2\pi f$ degrees rotated per second", font_size=36, color=WHITE, t2c={})
        angular_freq_text.fix_in_frame()
        angular_freq_text.next_to(f_rotations_text, DOWN, buff=0.3)
        self.play(FadeInByLetter(angular_freq_text), run_time=1.0)  # ⏱️ t = 5:30.50
        self.wait(4.0)  # ⏱️ t = 5:31.50
        
        # === WRITE THETA = OMEGA T ===
        theta_omega_t_text = TexText(r"$\theta(t) = \omega t$", font_size=36, color=WHITE, t2c={})
        theta_omega_t_text.fix_in_frame()
        theta_omega_t_text.next_to(angular_freq_text, DOWN, buff=0.3)
        self.play(FadeInByLetter(theta_omega_t_text), run_time=1.0)  # ⏱️ t = 5:35.50
        self.wait(0.5)  # ⏱️ t = 5:36.50
        
        # === FADE OUT INTEGRAL EQUATION AND "FOR A FLAT SURFACE" ===
        self.play(
            FadeOutByLetter(flux_equation_new, run_time=1.0),
            FadeOutByLetter(flat_surface_text_new, run_time=1.0)
        )  # ⏱️ t = 5:37.00
        self.wait(3.5)  # ⏱️ t = 5:38.00
        
        # === SHIFT EQUATIONS ===
        # Shift BA cos(theta) equation down to below theta = omega t
        target_pos = theta_omega_t_text.get_center() + DOWN * 0.6
        # Shift all remaining equations up by 1
        f_rotations_new_pos = f_rotations_text.get_center() + UP * 1.0
        angular_freq_new_pos = angular_freq_text.get_center() + UP * 1.0
        theta_omega_t_new_pos = theta_omega_t_text.get_center() + UP * 1.0
        
        self.play(
            flat_flux_equation_scalar_new.animate.move_to(target_pos),
            f_rotations_text.animate.move_to(f_rotations_new_pos),
            angular_freq_text.animate.move_to(angular_freq_new_pos),
            theta_omega_t_text.animate.move_to(theta_omega_t_new_pos),
            run_time=1.0
        )  # ⏱️ t = 5:41.50
        self.wait(0.5)  # ⏱️ t = 5:42.50
        
        # === REPLACEMENT TRANSFORM TO PHI(t) ===
        phi_t_equation = Tex(
            r"\Phi_B(t) = B A \cos(\omega t)",
            font_size=44,
            color=WHITE,
            t2c={r"B": cobalt_blue, r"A": ORANGE, r"\Phi_B": PURPLE_A}
        )
        phi_t_equation.fix_in_frame()
        phi_t_equation.move_to(flat_flux_equation_scalar_new.get_center())
        self.play(ReplacementTransform(flat_flux_equation_scalar_new, phi_t_equation), run_time=1.5)  # ⏱️ t = 5:43.00
        self.wait(4.0)  # ⏱️ t = 5:44.50
        
        # === FLASHAROUND B, A, COS(OMEGA T) ===
        self.play(FlashAround(phi_t_equation[6]))  # ⏱️ t = 5:48.50
        self.wait(0.5)  # ⏱️ t = 5:49.50
        self.play(FlashAround(phi_t_equation[7]))  # ⏱️ t = 5:50.00
        self.wait(0.5)  # ⏱️ t = 5:51.00
        self.play(FlashAround(phi_t_equation[8:16]))  # ⏱️ t = 5:51.50

        self.wait(2)  # ⏱️ t = 5:52.50
        
        # === FADE OUT ALL EXCEPT PHI(t) ===
        equations_to_fade = VGroup(f_rotations_text, angular_freq_text, theta_omega_t_text)
        self.play(FadeOut(equations_to_fade), run_time=1.0)  # ⏱️ t = 5:54.50
        # self.wait(0.5)
        
        # === SHIFT PHI(t) UP BY 3 ===
        phi_t_new_pos = phi_t_equation.get_center() + UP * 3.0
        self.play(phi_t_equation.animate.move_to(phi_t_new_pos), run_time=1.0)  # ⏱️ t = 5:55.50
        # self.wait(0.5)
        
        # === TRANSFORM Y-AXIS LABEL AND ADD PHI_B GRAPH ===
        # Transform y-axis label to "V, \Phi_B"
        y_axis_label_new = Tex(r"V, \Phi_B", font_size=36, color=WHITE, t2c={"V": TEAL, r"\Phi_B": PURPLE_A})
        y_axis_label_new.fix_in_frame()
        y_axis_label_new.next_to(axes_big.y_axis.get_end(), LEFT, buff=0.1)
        
        # Create Phi_B graph: Phi_B(t) = cos(omega*t) = cos(t) when omega = 1 for visualization
        def phi_b_func(theta):
            return np.cos(theta)  # Phi_B = BA*cos(omega*t), scaled to match graph range
        phi_b_path = axes_big.get_graph(
            phi_b_func,
            x_range=[0, 2*PI],
            color=PURPLE_A,
            stroke_width=4
        )
        phi_b_path.fix_in_frame()
        
        self.play(
            ReplacementTransform(axes_labels_big[1], y_axis_label_new),
            DrawBorderThenFill(phi_b_path),
            run_time=2
        )  # ⏱️ t = 5:56.50
        # Recreate VGroup with new label (can't assign to VGroup items)
        axes_labels_big = VGroup(axes_labels_big[0], y_axis_label_new)
        
        # === FADE IN FARADAY'S LAW WITH E(t) ===
        faraday_emf_t = Tex(
            r"\mathcal{E}(t) = -\frac{d\Phi_B(t)}{dt}",
            font_size=44,
            color=WHITE,
            t2c={r"\mathcal{E}": TEAL, r"\Phi_B": PURPLE_A}
        )
        faraday_emf_t.fix_in_frame()
        faraday_emf_t.next_to(phi_t_equation, DOWN, buff=0.6)
        self.wait(0.5)  # ⏱️ t = 5:58.50
        self.play(FadeInByLetter(faraday_emf_t), run_time=1.5)  # ⏱️ t = 5:59.00
        self.wait(8)  # ⏱️ t = 6:00.50
        
        # === WRITE E(t) = BA OMEGA SIN(OMEGA T) ===
        emf_final_equation = Tex(
            r"\mathcal{E}(t) = B A \omega \sin(\omega t)",
            font_size=44,
            color=WHITE,
            t2c={r"\mathcal{E}": TEAL, r"B": cobalt_blue, r"A": ORANGE}
        )
        emf_final_equation.fix_in_frame()
        emf_final_equation.next_to(faraday_emf_t, DOWN, buff=0.5)
        self.play(FadeInByLetter(emf_final_equation), run_time=1.5)  # ⏱️ t = 6:08.50
        self.wait(4.5)  # ⏱️ t = 6:10.00
        
        # === HIGHLIGHT V CURVE ON GRAPH ===
        self.play(HazeAround(sin_path, run_time=2.0))  # ⏱️ t = 6:14.50
        self.wait(3.0)  # ⏱️ t = 6:16.50
        
        # === FADEOUTBYLETTER FARADAY EQUATION, SHIFT EQUATIONS AND GRAPH UP ===
        self.play(FadeOutByLetter(faraday_emf_t), run_time=1.0)  # ⏱️ t = 6:19.50
        self.wait(0.5)  # ⏱️ t = 6:20.50
        
        # Shift remaining equations up significantly
        shift_up_amount = UP * 2
        self.play(
            phi_t_equation.animate.shift(shift_up_amount),
            emf_final_equation.animate.shift(UP*3.5),
            run_time=1.0
        )  # ⏱️ t = 6:21.00
        
        # Shift up the V vs t graph plot entirely
        graph_shift_up = UP * 1.5
        self.play(
            axes_big.animate.shift(graph_shift_up),
            axes_labels_big[0].animate.shift(graph_shift_up),
            axes_labels_big[1].animate.shift(graph_shift_up),
            sin_path.animate.shift(graph_shift_up),
            phi_b_path.animate.shift(graph_shift_up),
            white_dot.animate.shift(graph_shift_up),
            vertical_line.animate.shift(graph_shift_up),
            run_time=1.0
        )  # ⏱️ t = 6:22.00
        # self.wait(0.5)
        
        # === REORIENT CAMERA ===
        self.play(
            self.camera.frame.animate.reorient(0, 71, 0, (0.0, 0.36, 1.28), 5.48),
            run_time=2.0
        )  # ⏱️ t = 6:23.00
        self.wait(0.5)  # ⏱️ t = 6:25.00
        
        # === SET UP WIRE ROTATION WITH GRAPH UPDATERS ===
        # Reset rotation time tracker
        rotation_time_tracker.set_value(0.0)
        
        # Get initial wire loop center (should still be accessible)
        # Calculate initial rotation angle to start at graph origin (theta = 0, V = 0, Phi_B = 1)
        # When theta = 0, sin(0) = 0, cos(0) = 1
        # Wire should start perpendicular to magnetic field (theta = 0 means area vector parallel to B)
        # But we want V = 0, which happens when sin(0) = 0, so theta = 0 is correct
        initial_rotation_angle = 0.0  # Start at theta = 0
        
        # Reset wire loop to initial position (perpendicular to magnetic field)
        # Calculate how much to rotate back to initial position
        current_angle = rotation_time_tracker.get_value() * rotation_omega
        reset_angle = -current_angle
        wire_loop.rotate(
            reset_angle,
            axis=rotation_axis,
            about_point=initial_wire_loop_center
        )
        
        # Reset wire glowdots positions to initial
        for i, dot in enumerate(wire_glowdots):
            dot_t = i / num_wire_dots
            initial_pos = get_wire_path_position(dot_t)
            # Rotate to initial orientation (theta = 0)
            relative_pos = initial_pos - initial_wire_loop_center
            dot.move_to(initial_pos)
        
        # Reset graph dot to origin (no trail)
        white_dot.move_to(axes_big.coords_to_point(0, voltage_func(0)))
        
        # Recreate electric field arrows (they may have been removed earlier)
        e_field_arrows_new = Group()
        for i in range(num_wire_dots):
            dot_t = i / num_wire_dots
            electron_pos_unrotated = get_wire_path_position(dot_t)
            e_field_arrow_dot = Arrow3D(
                start=electron_pos_unrotated,
                end=electron_pos_unrotated,
                thickness=0.08,
                height=0.15,
                base_radius=0.08,
                color=YELLOW,
                resolution=12
            ).set_color(YELLOW)
            e_field_arrow_dot.set_opacity(0.0)
            e_field_arrows_new.add(e_field_arrow_dot)
        # self.add(e_field_arrows_new)
        e_field_arrows = e_field_arrows_new  # Update reference
        
        # Combined updater for wire rotation, electrons, field vectors, and graph
        def update_wire_and_graph(mob, dt):
            # Update rotation time
            rotation_time_tracker.increment_value(dt)
            t = rotation_time_tracker.get_value()
            theta = rotation_time_tracker.get_value() * rotation_omega
            
            # Limit theta to [0, 2*PI] for graph display
            theta_graph = theta % (2 * PI)
            
            # Update graph dot (no trail)
            y_val = voltage_func(theta_graph)
            white_dot.move_to(axes_big.coords_to_point(theta_graph, y_val))
            
            # Rotation matrix for wire
            cos_a = np.cos(theta)
            sin_a = np.sin(theta)
            
            # Rotate wire loop incrementally
            wire_loop.rotate(
                rotation_omega * dt,
                axis=rotation_axis,
                about_point=initial_wire_loop_center
            )
            
            # Update electrons and field vectors
            e_field_magnitude = (magnetic_field_B * loop_area * rotation_omega * np.sin(theta)) / loop_perimeter
            max_e_field = (magnetic_field_B * loop_area * rotation_omega) / loop_perimeter
            opacity = abs(e_field_magnitude) / max_e_field if max_e_field > 0 else 0.0
            
            for i, (dot, e_arrow) in enumerate(zip(wire_glowdots, e_field_arrows)):
                dot_t = i / num_wire_dots
                electron_pos_unrotated = get_wire_path_position(dot_t)
                
                # Rotate electron position
                relative_pos = electron_pos_unrotated - initial_wire_loop_center
                rotated_x = relative_pos[0] * cos_a - relative_pos[1] * sin_a
                rotated_y = relative_pos[0] * sin_a + relative_pos[1] * cos_a
                electron_pos_rotated = np.array([
                    rotated_x,
                    rotated_y,
                    relative_pos[2]
                ]) + initial_wire_loop_center
                
                dot.move_to(electron_pos_rotated)
                
                # Update field vector
                tangent_unrotated = get_wire_tangent(dot_t)
                rel_tan = tangent_unrotated - initial_wire_loop_center
                rotated_tan_x = rel_tan[0] * cos_a - rel_tan[1] * sin_a
                rotated_tan_y = rel_tan[0] * sin_a + rel_tan[1] * cos_a
                tangent_rotated = normalize(np.array([
                    rotated_tan_x,
                    rotated_tan_y,
                    rel_tan[2]
                ]))
                
                e_field_length = abs(e_field_magnitude) * 0.5
                e_field_direction = tangent_rotated if e_field_magnitude >= 0 else -tangent_rotated
                arrow_start = electron_pos_rotated
                arrow_end = electron_pos_rotated + e_field_direction * e_field_length
                e_arrow.put_start_and_end_on(arrow_start, arrow_end)
                e_arrow.set_opacity(opacity)
        
        # === PAUSE AND RESET GLOWDOT AND LINE ===
        # Clear updaters to pause movement
        white_dot.clear_updaters()
        vertical_line.clear_updaters()
        
        # Fade out old glowdot and vertical line
        self.play(
            FadeOut(white_dot, run_time=0.5),
            FadeOut(vertical_line, run_time=0.5)
        )  # ⏱️ t = 6:25.50
        # self.wait(0.5)
        
        # Reset to t=0 on graph (theta = 0, V = 0)
        rotation_time_tracker.set_value(0.0)
        
        # Create new glowdot and vertical line at t=0 (no trail)
        white_dot_new = GlowDot(radius=0.12, color=WHITE, glow_factor=3.0)
        white_dot_new.fix_in_frame()
        white_dot_new.move_to(axes_big.coords_to_point(0, voltage_func(0)))
        
        # Vertical line (from dot to x-axis) - using always_redraw
        def get_vertical_line_new():
            dot_pos = white_dot_new.get_center()
            x_val = axes_big.point_to_coords(dot_pos)[0]
            x_axis_point = axes_big.coords_to_point(x_val, 0)
            return Line(
                x_axis_point,
                dot_pos,
                color=WHITE,
                stroke_width=2,
                stroke_opacity=1
            ).fix_in_frame()
        vertical_line_new = always_redraw(get_vertical_line_new)
        vertical_line_new.fix_in_frame()
        
        # Fade in new glowdot and vertical line at t=0
        self.play(
            FadeIn(white_dot_new, run_time=0.5),
            FadeIn(vertical_line_new, run_time=0.5)
        )  # ⏱️ t = 6:26.00
        # self.wait(0.5)
        
        # Update references
        white_dot = white_dot_new
        vertical_line = vertical_line_new
        
        # === FIND CURRENT ROTATION ANGLE AND ROTATE WIRE TO 0 DEGREES ===
        # Measure the actual rotation angle by comparing gap_start's current position to its unrotated position
        # gap_start_orig is the unrotated position (before PI/2 rotation was applied)
        # gap_start is the current rotated position
        # We need to find the angle between these two positions around gap_center
        
        # Get the unrotated position (gap_start_orig was defined earlier)
        gap_start_orig_unrotated = np.array([x_const, plane_center[1] + gap_half, plane_center[2] + half_size])
        
        # Get current position (gap_start is already rotated)
        current_gap_start_pos = gap_start.copy()
        
        # Calculate vectors from gap_center to both positions (project to xy plane for z-axis rotation)
        expected_vec = gap_start_orig_unrotated[:2] - gap_center[:2]
        current_vec = current_gap_start_pos[:2] - gap_center[:2]
        
        # Calculate angle between these vectors
        if get_norm(expected_vec) > 0.001 and get_norm(current_vec) > 0.001:
            expected_vec_norm = normalize(expected_vec)
            current_vec_norm = normalize(current_vec)
            
            # Use dot product to find angle
            cos_angle = np.clip(np.dot(expected_vec_norm, current_vec_norm), -1.0, 1.0)
            angle_between = np.arccos(cos_angle)
            
            # Determine sign using cross product (for z-axis rotation, positive = counterclockwise)
            cross_z = expected_vec_norm[0] * current_vec_norm[1] - expected_vec_norm[1] * current_vec_norm[0]
            if cross_z < 0:
                angle_between = -angle_between
            
            current_rotation_angle = angle_between
        else:
            # Fallback: assume PI/2 if we can't measure (the known initial rotation)
            current_rotation_angle = PI / 2
        
        # Rotate wire loop and attached wires back to 0 degrees
        wire_group_to_reset = Group(wire_loop_new, wire1, wire2, small_wire1, short_wire)
        # self.play(
        #     Rotate(
        #         wire_group_to_reset,
        #         -current_rotation_angle,  # Rotate back by measured angle to get to 0 degrees
        #         axis=rotation_axis_new,
        #         about_point=gap_center
        #     ),
        #     run_time=1.0
        # )
        self.wait(1.5)  # ⏱️ t = 6:26.50
        
        # Reset rotation time trackers to 0
        rotation_time_tracker.set_value(0.0)
        rotation_time_tracker_new.set_value(0.0)
        
        # Ensure wire and electrons are at initial positions (theta = 0)
        for i, dot in enumerate(wire_glowdots):
            dot_t = i / num_wire_dots
            initial_pos = get_wire_path_position(dot_t)
            # Rotate initial position to match wire's current orientation (theta = 0)
            relative_pos = initial_pos - gap_center
            dot.move_to(initial_pos)
        
        # === ADD BACK ELECTRIC FIELD VECTORS ===
        # Create electric field arrows using always_redraw for proper 3D arrow recreation
        # Store arrow properties
        arrow_thickness = 0.08
        arrow_height = 0.15
        arrow_base_radius = 0.08
        arrow_resolution = 12
        arrow_color = YELLOW
        
        e_field_arrows_new = Group()
        for i in range(num_wire_dots):
            dot_t = i / num_wire_dots
            
            # Create arrow using always_redraw - this will recreate the arrow each frame
            def make_arrow_func(t_param, dot_idx):
                def arrow_func():
                    # Get current rotation angle
                    t = rotation_time_tracker_new.get_value()
                    rotation_angle = rotation_omega_new * t
                    cos_a = np.cos(rotation_angle)
                    sin_a = np.sin(rotation_angle)
                    
                    # Get electron position on unrotated wire
                    electron_pos_unrotated = get_wire_path_position(t_param)
                    
                    # Rotate electron position
                    relative_pos = electron_pos_unrotated - gap_center
                    rotated_x = relative_pos[0] * cos_a - relative_pos[1] * sin_a
                    rotated_y = relative_pos[0] * sin_a + relative_pos[1] * cos_a
                    electron_pos_rotated = np.array([
                        rotated_x,
                        rotated_y,
                        relative_pos[2]
                    ]) + gap_center
                    
                    # Get tangent direction
                    tangent_unrotated = get_wire_tangent(t_param)
                    if get_norm(tangent_unrotated) < 0.001:
                        tangent_unrotated = RIGHT.copy()
                    else:
                        tangent_unrotated = normalize(tangent_unrotated)
                    
                    # Rotate tangent
                    rotated_tan_x = tangent_unrotated[0] * cos_a - tangent_unrotated[1] * sin_a
                    rotated_tan_y = tangent_unrotated[0] * sin_a + tangent_unrotated[1] * cos_a
                    tangent_rotated = normalize(np.array([
                        rotated_tan_x,
                        rotated_tan_y,
                        tangent_unrotated[2]
                    ]))
                    
                    # Calculate electric field
                    e_field_magnitude = (magnetic_field_B * loop_area * rotation_omega_new * np.sin(rotation_omega_new * t)) / loop_perimeter
                    max_e_field = (magnetic_field_B * loop_area * rotation_omega_new) / loop_perimeter
                    opacity = abs(e_field_magnitude) / max_e_field if max_e_field > 0 else 0.0
                    
                    # Calculate arrow direction and length
                    e_field_length = abs(e_field_magnitude) * 0.25
                    e_field_direction = tangent_rotated if e_field_magnitude >= 0 else -tangent_rotated
                    
                    arrow_start = electron_pos_rotated
                    arrow_end = electron_pos_rotated + e_field_direction * e_field_length
                    
                    # Create new arrow
                    if get_norm(arrow_end - arrow_start) > 0.001:
                        arrow = Arrow3D(
                            start=arrow_start,
                            end=arrow_end,
                            thickness=arrow_thickness,
                            height=arrow_height,
                            base_radius=arrow_base_radius,
                            color=arrow_color,
                            resolution=arrow_resolution
                        ).set_color(YELLOW)
                        arrow.set_opacity(opacity)
                        return arrow
                    else:
                        # Return invisible arrow
                        arrow = Arrow3D(
                            start=arrow_start,
                            end=arrow_start + tangent_rotated * 0.01,
                            thickness=arrow_thickness,
                            height=arrow_height,
                            base_radius=arrow_base_radius,
                            color=arrow_color,
                            resolution=arrow_resolution
                        ).set_color(YELLOW)
                        arrow.set_opacity(0.0)
                        return arrow
                return arrow_func
            
            # Create always_redraw arrow - this recreates the arrow each frame
            # ensuring it's always properly oriented and connected
            arrow_mob = always_redraw(make_arrow_func(dot_t, i))
            e_field_arrows_new.add(arrow_mob)
        
        # self.add(e_field_arrows_new)
        e_field_arrows = e_field_arrows_new  # Update reference
        
        # === UNIFIED UPDATER FOR WIRE, FIELD, AND GRAPH (ALL SYNCHRONIZED) ===
        # Single updater that updates wire rotation, field vectors, and graph simultaneously
        # All use the same time tracker for perfect synchronization
        # Wire rotation is NOT continuous - only updates when time tracker changes (during explicit animations)
        last_rotation_angle = [0.0]  # Store last rotation angle applied to wire (use list for mutability)
        
        def update_wire_field_graph_unified(mob, dt):
            # Use rotation_time_tracker_new as the master time tracker
            # This will be set by UpdateFromAlphaFunc during animations
            t = rotation_time_tracker_new.get_value()
            rotation_angle = rotation_omega_new * t
            
            # Rotation matrix components for rotation around z-axis (OUT)
            cos_a = np.cos(rotation_angle)
            sin_a = np.sin(rotation_angle)
            
            # Rotate NEW wire loop and attached wires ONLY by the difference from last rotation
            # This ensures wire only rotates when time tracker changes (during explicit animations)
            rotation_diff = rotation_angle - last_rotation_angle[0]
            if abs(rotation_diff) > 1e-6:  # Only rotate if there's a meaningful change
                wire_group_to_rotate = Group(wire_loop_new, wire1, wire2, small_wire1, short_wire)
                wire_group_to_rotate.rotate(
                    rotation_diff,
                    axis=rotation_axis_new,
                    about_point=gap_center
                )
                last_rotation_angle[0] = rotation_angle  # Update stored rotation angle
            
            # Calculate electric field magnitude: E = (BAω sin(ωt)) / L
            e_field_magnitude = (magnetic_field_B * loop_area * rotation_omega_new * np.sin(rotation_omega_new * t)) / loop_perimeter
            max_e_field = (magnetic_field_B * loop_area * rotation_omega_new) / loop_perimeter
            opacity = abs(e_field_magnitude) / max_e_field if max_e_field > 0 else 0.0
            
            # Update each electron position (arrows are auto-updated by always_redraw)
            for i, dot in enumerate(wire_glowdots):
                # Get electron position on unrotated wire
                dot_t = i / num_wire_dots
                electron_pos_unrotated = get_wire_path_position(dot_t)
                
                # Rotate electron position around rotation center (use gap_center for new wire loop)
                relative_pos = electron_pos_unrotated - gap_center
                rotated_x = relative_pos[0] * cos_a - relative_pos[1] * sin_a
                rotated_y = relative_pos[0] * sin_a + relative_pos[1] * cos_a
                electron_pos_rotated = np.array([
                    rotated_x,
                    rotated_y,
                    relative_pos[2]  # z unchanged
                ]) + gap_center
                
                # Update electron position
                dot.move_to(electron_pos_rotated)
            
            # Update graph dot and vertical line (synchronized with wire rotation)
            # Use the same time t for graph
            theta_graph = rotation_angle % (2 * PI)
            y_val = voltage_func(theta_graph)
            white_dot.move_to(axes_big.coords_to_point(theta_graph, y_val))
        
        # Initialize everything at theta = 0
        rotation_time_tracker_new.set_value(0.0)
        # Initialize last_rotation_angle to 0 to ensure first rotation is correct
        last_rotation_angle[0] = 0.0
        update_wire_field_graph_unified(Dot().set_opacity(0), 0.0)
        
        # Fade in electric field vectors and start unified updater simultaneously
        unified_updater = Dot().set_opacity(0)
        self.add(unified_updater)
        unified_updater.add_updater(update_wire_field_graph_unified)
        self.wait(8)  # ⏱️ t = 6:28.00
        self.play(
            *[FadeIn(arrow, run_time=0.5) for arrow in e_field_arrows],
            run_time=1.0
        )  # ⏱️ t = 6:36.00
        # self.wait(0.5)
        
        # === ROTATE NEW WIRE LOOP PI/2 FOUR TIMES WITH GRAPH UPDATES ===
        # Reset time tracker and last_rotation_angle to 0 before starting loop
        # This ensures rotations start from 0 and each rotation is exactly PI/2
        rotation_time_tracker_new.set_value(0.0)
        last_rotation_angle[0] = 0.0
        # Update the wire position to match (rotate wire back to 0 if needed)
        update_wire_field_graph_unified(Dot().set_opacity(0), 0.0)
        
        # All updates happen simultaneously through the unified updater
        for rotation_num in range(4):
            # Calculate start and end theta for this rotation
            start_theta = rotation_num * PI / 2
            end_theta = (rotation_num + 1) * PI / 2
            
            # Calculate duration for PI/2 rotation
            rotation_duration_pi2 = (PI / 2) / rotation_omega_new
            
            # Create animation that updates the master time tracker
            # The unified updater will handle wire, field, and graph updates
            def make_rotation_anim(rot_start):
                def anim_func(mob, alpha):
                    current_theta = rot_start + alpha * (PI / 2)
                    # Update master tracker - unified updater uses this for everything
                    rotation_time_tracker_new.set_value(current_theta / rotation_omega_new)
                return anim_func
            
            dummy_rot = Dot().set_opacity(0)
            self.add(dummy_rot)
            self.play(
                UpdateFromAlphaFunc(
                    dummy_rot,
                    make_rotation_anim(start_theta),
                    run_time=rotation_duration_pi2
                )
            )  # ⏱️ t = 6:36.50
            self.remove(dummy_rot)
            if rotation_num ==0:
                self.wait(9)  # ⏱️ t = 6:37.50
            # if rotation_num == 1:  # Pause after each rotation except the last
                # self.wait(1)  # Pause for a few seconds
            if rotation_num == 2:  # Pause after each rotation except the last
                self.wait(8)  # Pause for a few seconds  # ⏱️ t = 6:46.50
        
        # self.wait(3)
        ##Remove above wait after
        # Clear updaters
        unified_updater.clear_updaters()
        self.remove(unified_updater)
        white_dot.clear_updaters()
        # vertical_line uses always_redraw, so it doesn't need clear_updaters
        
        self.wait(5)  # ⏱️ t = 6:54.50
        
        # === FLASHAROUND OMEGA IN BOTH EQUATIONS ===
        # Find omega in phi_t_equation: "Φ_B(t) = B A cos(ω t)"
        # Search through submobjects to find omega
        # phi_omega_parts = VGroup()
        # for part in phi_t_equation:
        #     part_str = str(part)
        #     if r"\omega" in part_str or "ω" in part_str or "omega" in part_str.lower():
        #         phi_omega_parts.add(part)
        
        # # Find omega in emf_final_equation: "E(t) = B A ω sin(ω t)"
        # emf_omega_parts = VGroup()
        # for part in emf_final_equation:
        #     part_str = str(part)
        #     if r"\omega" in part_str or "ω" in part_str or "omega" in part_str.lower():
        #         emf_omega_parts.add(part)
        
        # if len(phi_omega_parts) > 0:
        #     self.play(FlashAround(phi_omega_parts))
        # if len(emf_omega_parts) > 0:
        #     self.play(FlashAround(emf_omega_parts))
        self.wait(2)  # ⏱️ t = 6:59.50
        self.play(FlashAround(emf_final_equation[12]))  # ⏱️ t = 7:01.50
        self.wait(1.5)  # ⏱️ t = 7:02.50
        
        # === ONE FULL ROTATION OF WIRE WITH UPDATES ===
        # Re-add updater for the rotation
        unified_updater = Dot().set_opacity(0)
        self.add(unified_updater)
        unified_updater.add_updater(update_wire_field_graph_unified)
        white_dot.add_updater(lambda m: None)  # Will be updated by unified updater
        # vertical_line uses always_redraw, so it updates automatically - don't add updater
        
        # Do one full rotation (2π)
        full_rotation_duration = (2 * PI) / rotation_omega_new
        
        def make_full_rotation_anim():
            def anim_func(mob, alpha):
                current_theta = alpha * (2 * PI)
                rotation_time_tracker_new.set_value(current_theta / rotation_omega_new)
            return anim_func
        
        dummy_rot = Dot().set_opacity(0)
        self.add(dummy_rot)
        self.play(
            UpdateFromAlphaFunc(
                dummy_rot,
                make_full_rotation_anim(),
                run_time=4
            )
        )  # ⏱️ t = 7:04.00
        self.remove(dummy_rot)
        
        # Clear updaters temporarily
        unified_updater.clear_updaters()
        self.remove(unified_updater)
        white_dot.clear_updaters()
        # vertical_line uses always_redraw, so it doesn't need clear_updaters
        
        self.wait(3)  # ⏱️ t = 7:08.00
        
        # === REORIENT CAMERA ===
        self.play(
            self.camera.frame.animate.reorient(0, 71, 0, (-2.3, 0.53, 1.77), 6.25),
            run_time=2.0
        )  # ⏱️ t = 7:11.00
        self.wait(0.5)  # ⏱️ t = 7:13.00
        
        # === ADD HEADING "TO INCREASE E(t) AMPLITUDE:" ===
        increase_heading = TexText(
            r"\underline{To increase $\mathcal{E}(t)$ amplitude:}",
            font_size=40,
            color=WHITE,
            t2c={r"\mathcal{E}": TEAL}
        )
        increase_heading.fix_in_frame()
        increase_heading.next_to(emf_final_equation, DOWN, buff=0.8)
        # self.wait(0.5)
        self.play(FadeIn(increase_heading), run_time=1.0)  # ⏱️ t = 7:13.50
        # self.wait(0.5)
        
        # === FLASHAROUND B IN BOTH EQUATIONS ===
        # Find B in both equations (not in Phi_B or E)
        phi_b_parts = VGroup()
        for part in phi_t_equation:
            part_str = str(part)
            if "B" in part_str and r"\Phi_B" not in part_str:
                phi_b_parts.add(part)
        
        emf_b_parts = VGroup()
        for part in emf_final_equation:
            part_str = str(part)
            if "B" in part_str and r"\mathcal{E}" not in part_str:
                emf_b_parts.add(part)
        
        if len(phi_b_parts) > 0:
            self.play(FlashAround(phi_b_parts))  # ⏱️ t = 7:14.50
        if len(emf_b_parts) > 0:
            self.play(FlashAround(emf_b_parts))  # ⏱️ t = 7:15.50
        
        # Write "Increase B" below heading
        increase_b_text = TexText("Increase $B$", font_size=36, color=WHITE, t2c={"B": cobalt_blue})
        increase_b_text.fix_in_frame()
        increase_b_text.next_to(increase_heading, DOWN, buff=0.4)
        self.play(FadeIn(increase_b_text), run_time=1)  # ⏱️ t = 7:16.50
        self.wait(0.5)  # ⏱️ t = 7:17.50
        
        # # === FLASHAROUND A IN BOTH EQUATIONS ===
        # # Find A in both equations
        # phi_a_parts = VGroup()
        # for part in phi_t_equation:
        #     part_str = str(part)
        #     if "A" in part_str:
        #         phi_a_parts.add(part)
        
        # emf_a_parts = VGroup()
        # for part in emf_final_equation:
        #     part_str = str(part)
        #     if "A" in part_str:
        #         emf_a_parts.add(part)
        
        # if len(phi_a_parts) > 0:
        #     self.play(FlashAround(phi_a_parts))
        # if len(emf_a_parts) > 0:
        #     self.play(FlashAround(emf_a_parts))
        
        # Write "Increase A" below "Increase B"
        increase_a_text = TexText("Increase $A$", font_size=36, color=WHITE, t2c={"A": ORANGE})
        increase_a_text.fix_in_frame()
        increase_a_text.next_to(increase_b_text, DOWN, buff=0.3)
        self.play(FadeIn(increase_a_text), run_time=1)  # ⏱️ t = 7:18.00
        self.wait(0.5)  # ⏱️ t = 7:19.00
        
        # # === FLASHAROUND OMEGA IN EMF EQUATION ===
        # if len(emf_omega_parts) > 0:
        #     self.play(FlashAround(emf_omega_parts))
        
        # Write "Increase ω" below "Increase A"
        increase_omega_text = TexText(r"Increase $\omega$", font_size=36, color=WHITE)
        increase_omega_text.fix_in_frame()
        increase_omega_text.next_to(increase_a_text, DOWN, buff=0.3)
        self.play(FadeIn(increase_omega_text), run_time=1)  # ⏱️ t = 7:19.50
        self.wait(2)  # ⏱️ t = 7:20.50
        self.play(FlashAround(increase_omega_text))  # ⏱️ t = 7:22.50
        self.wait(1)  # ⏱️ t = 7:23.50
        # === FADE OUT OLD GRAPHS AND GLOWDOT ===
        self.play(
            FadeOut(phi_b_path),
            FadeOut(sin_path),
            FadeOut(white_dot),
            FadeOut(vertical_line),
            run_time=1.0
        )  # ⏱️ t = 7:25.00
        # self.wait(0.5)
        
        # === CREATE NEW GRAPHS WITH 2X ROTATION RATE ===
        # New rotation rate is 2 times the previous rate
        rotation_omega_new_faster = rotation_omega_new * 2.0
        
        # Update axes y_range to accommodate 2x amplitude (1.2 * 2.0 = 2.4)
        axes_big.y_range = [-2.4, 2.4, 0.8]
        # Update axes x_range to show exactly 2 cycles (2π range, with 2x frequency = 2 cycles)
        axes_big.x_range = [0, 2*PI, PI/4]  # Match the graph x_range
        
        # New voltage function with 2x frequency AND 2x amplitude
        # E(t) = BAω sin(ωt), so if ω increases 2x, amplitude increases 2x
        def voltage_func_faster(theta):
            return 2.0 * np.sin(theta * 2.0)  # 2x frequency and 2x amplitude
        
        # New Phi_B function with 2x frequency (amplitude unchanged - Phi_B = BA cos(ωt))
        def phi_b_func_faster(theta):
            return np.cos(theta * 2.0)  # 2x frequency, amplitude unchanged
        
        # Create new graphs - show exactly 2 cycles (4π range)
        # The x_range parameter ensures the graph is constrained to [0, 4*PI]
        # Use exact bounds with no buffer
        sin_path_new = axes_big.get_graph(
            voltage_func_faster,
            x_range=[0, 2*PI],  # Exactly 2 cycles, strictly within axis bounds
            color=TEAL,
            stroke_width=4
        )
        sin_path_new.fix_in_frame()
        
        phi_b_path_new = axes_big.get_graph(
            phi_b_func_faster,
            x_range=[0, 2*PI],  # Exactly 2 cycles, strictly within axis bounds
            color=PURPLE_A,
            stroke_width=4
        )
        phi_b_path_new.fix_in_frame()
        
        # Fade in new graphs
        self.play(
            DrawBorderThenFill(sin_path_new),
            DrawBorderThenFill(phi_b_path_new),
            run_time=3.0
        )  # ⏱️ t = 7:26.00
        # self.wait(0.5)
        
        # === CREATE NEW GLOWDOT AND LINE AT (0,0) ===
        white_dot_new_faster = GlowDot(radius=0.12, color=WHITE, glow_factor=3.0)
        white_dot_new_faster.fix_in_frame()
        white_dot_new_faster.move_to(axes_big.coords_to_point(0, voltage_func_faster(0)))
        
        def get_vertical_line_new_faster():
            dot_pos = white_dot_new_faster.get_center()
            x_val = axes_big.point_to_coords(dot_pos)[0]
            x_axis_point = axes_big.coords_to_point(x_val, 0)
            line = Line(
                x_axis_point,
                dot_pos,
                color=WHITE,
                stroke_width=2,
                stroke_opacity=1.0
            )
            line.fix_in_frame()
            line.set_opacity(1.0)
            return line
        
        vertical_line_new_faster = always_redraw(get_vertical_line_new_faster)
        vertical_line_new_faster.fix_in_frame()
        
        # Add the vertical line to the scene (always_redraw will keep it updated)
        self.add(vertical_line_new_faster)
        
        # Fade in the glowdot - the vertical line should already be visible via always_redraw
        self.play(
            FadeIn(white_dot_new_faster),
            run_time=0.5
        )  # ⏱️ t = 7:29.00
        # self.wait(0.5)
        
        # === UPDATE WIRE ROTATION TO 2X RATE ===
        # Update the rotation omega for the wire
        rotation_omega_new_original = rotation_omega_new  # Store original
        rotation_omega_new = rotation_omega_new_faster  # Update to 2x
        
        # Update electric field calculation to use new omega
        # The electric field magnitude formula uses rotation_omega_new, so it will automatically update
        
        # Reset rotation tracker to 0
        rotation_time_tracker_new.set_value(0.0)
        last_rotation_angle[0] = 0.0
        
        # Update the unified updater to use new omega and new graph functions
        def update_wire_field_graph_unified_faster(mob, dt):
            # Use rotation_time_tracker_new as the master time tracker
            # Note: Time is set by UpdateFromAlphaFunc animations, not incremented here
            t = rotation_time_tracker_new.get_value()
            rotation_angle = rotation_omega_new * t  # Now uses 2x omega
            
            # Rotation matrix components for rotation around z-axis (OUT)
            cos_a = np.cos(rotation_angle)
            sin_a = np.sin(rotation_angle)
            
            # Rotate NEW wire loop and attached wires ONLY by the difference from last rotation
            rotation_diff = rotation_angle - last_rotation_angle[0]
            if abs(rotation_diff) > 1e-6:
                wire_group_to_rotate = Group(wire_loop_new, wire1, wire2, small_wire1, short_wire)
                wire_group_to_rotate.rotate(
                    rotation_diff,
                    axis=rotation_axis_new,
                    about_point=gap_center
                )
                last_rotation_angle[0] = rotation_angle
            
            # Calculate electric field magnitude with new omega: E = (BAω sin(ωt)) / L
            e_field_magnitude = (magnetic_field_B * loop_area * rotation_omega_new * np.sin(rotation_omega_new * t)) / loop_perimeter
            max_e_field = (magnetic_field_B * loop_area * rotation_omega_new) / loop_perimeter
            opacity = abs(e_field_magnitude) / max_e_field if max_e_field > 0 else 0.0
            # Note: Electric field arrow size reduction is handled in the always_redraw closure
            
            # Update each electron position (arrows are auto-updated by always_redraw)
            for i, dot in enumerate(wire_glowdots):
                dot_t = i / num_wire_dots
                electron_pos_unrotated = get_wire_path_position(dot_t)
                
                relative_pos = electron_pos_unrotated - gap_center
                rotated_x = relative_pos[0] * cos_a - relative_pos[1] * sin_a
                rotated_y = relative_pos[0] * sin_a + relative_pos[1] * cos_a
                electron_pos_rotated = np.array([
                    rotated_x,
                    rotated_y,
                    relative_pos[2]
                ]) + gap_center
                
                dot.move_to(electron_pos_rotated)
            
            # Update graph dot with new function (2x frequency and amplitude)
            # Wire rotates 4π (2 full rotations) for glowdot to complete 2 cycles on graph (2π range)
            # Map rotation_angle [0, 4π] → theta_graph [0, 2π]
            theta_graph = (rotation_angle % (4 * PI)) / 2.0
            y_val = voltage_func_faster(theta_graph)
            white_dot_new_faster.move_to(axes_big.coords_to_point(theta_graph, y_val))
        
        # Initialize at theta = 0
        update_wire_field_graph_unified_faster(Dot().set_opacity(0), 0.0)
        
        # Add updater for faster rotation
        unified_updater_faster = Dot().set_opacity(0)
        self.add(unified_updater_faster)
        unified_updater_faster.add_updater(update_wire_field_graph_unified_faster)
        
        # self.wait(1.0)
        
        # === ROTATE WIRE 2 FULL ROTATIONS (4π) FOR GLOWDOT TO COMPLETE FULL GRAPH ===
        # Graph shows 2 cycles in 2π range, wire needs to rotate 4π for glowdot to complete it
        full_rotation_duration_faster = (4 * PI) / rotation_omega_new  # Duration for 4π rotation
        
        def make_full_rotation_anim_faster():
            def anim_func(mob, alpha):
                current_theta = alpha * (4 * PI)  # Rotate 4π (2 full rotations)
                rotation_time_tracker_new.set_value(current_theta / rotation_omega_new)
            return anim_func
        
        dummy_rot_faster = Dot().set_opacity(0)
        self.add(dummy_rot_faster)
        self.play(
            UpdateFromAlphaFunc(
                dummy_rot_faster,
                make_full_rotation_anim_faster(),
                run_time=4
            )
        )  # ⏱️ t = 7:29.50
        self.remove(dummy_rot_faster)
        
        # Clear updaters
        unified_updater_faster.clear_updaters()
        self.remove(unified_updater_faster)
        white_dot_new_faster.clear_updaters()
        # Don't clear updaters on vertical_line_new_faster - it uses always_redraw which needs its updater
        
        self.wait(1.0)  # ⏱️ t = 7:33.50
        
        # === PAUSE ALL ANIMATIONS ===
        # Clear all updaters to pause animations
        unified_updater_faster.clear_updaters()
        self.remove(unified_updater_faster)
        white_dot_new_faster.clear_updaters()
        # Don't clear updaters on vertical_line_new_faster - it uses always_redraw which needs its updater
        
        # Also clear any other updaters that might be active (but preserve vertical_line_new_faster)
        for mob in self.mobjects:
            if hasattr(mob, 'clear_updaters') and mob != vertical_line_new_faster:
                mob.clear_updaters()
        
        self.wait(2.0)  # ⏱️ t = 7:34.50
        
        # === FADE OUT "TO INCREASE AMPLITUDE" AND ALL TEXT BELOW IT ===
        # Group all the text objects that need to be faded out
        text_to_fade = VGroup(increase_heading, increase_b_text, increase_a_text, increase_omega_text)
        self.play(
            FadeOut(text_to_fade),
            FadeOutByLetter(phi_t_equation),
            FadeOutByLetter(emf_final_equation),
            run_time=1.0
        )  # ⏱️ t = 7:37.50
        self.wait(0.5)  # ⏱️ t = 7:38.50

        # === WRITE "AC GENERATION" HEADING ===
        ac_generation_heading = TexText(
            r"\underline{AC Generation}",
            font_size=48,
            color=WHITE
        )
        ac_generation_heading.fix_in_frame()
        # Position in upper left quadrant
        ac_generation_heading.move_to(np.array([-4, 3.5, 0]))
        self.play(FadeIn(ac_generation_heading), run_time=1.0)  # ⏱️ t = 7:39.00
        self.wait(2)  # ⏱️ t = 7:40.00
        
        # === WRITE "WE WANT: ALTERNATING E(t)" ===
        we_want_text = TexText(
            r"We want: Alternating $\mathcal{E}(t)$",
            font_size=40,
            color=WHITE,
            t2c={r"\mathcal{E}": TEAL}
        )
        we_want_text.fix_in_frame()
        # Position a long way below the heading
        we_want_text.move_to(ac_generation_heading.get_center() + DOWN * 3.5)
        self.play(FadeInByLetter(we_want_text), run_time=1.0)  # ⏱️ t = 7:41.00
        self.wait(3.5)  # ⏱️ t = 7:42.00
        
        # === WRITE "E = dΦ_B/dt" ABOVE "WE WANT" ===
        emf_dphi_dt_text = Tex(
            r"\mathcal{E} = -\frac{d\Phi_B}{dt}",
            font_size=40,
            color=WHITE,
            t2c={r"\mathcal{E}": TEAL, r"\Phi_B": PURPLE_A}
        )
        emf_dphi_dt_text.fix_in_frame()
        emf_dphi_dt_text.move_to(we_want_text.get_center() + UP * 1.2)
        
        # Create arrow pointing down from emf_dphi_dt_text to we_want_text
        arrow_start_1 = emf_dphi_dt_text.get_bottom()
        arrow_end_1 = we_want_text.get_top()
        arrow_down_1 = Arrow(
            arrow_start_1,
            arrow_end_1,
            color=WHITE,
            stroke_width=3,
            buff=0.1
        )
        arrow_down_1.fix_in_frame()
        
        self.play(
            FadeIn(emf_dphi_dt_text),
            FadeIn(arrow_down_1),
            run_time=1.0
        )  # ⏱️ t = 7:47.50
        self.wait(1.5)  # ⏱️ t = 7:48.50
        
        # === 2D FLASHAROUND OF WHOLE 3D SCENE (FIXED IN FRAME) ===
        # Create a large rectangle that covers the 3D scene area
        flash_rect = Rectangle(
            width=7.25,
            height=4,
            color=YELLOW,
            stroke_width=4,
            fill_opacity=0.0
        )
        flash_rect.fix_in_frame()
        flash_rect.move_to(np.array([3.25,-1.85,0])) 
        
            # FadeOut(flash_rect, run_time=0.1)
        self.play(
            FlashAround(flash_rect, run_time=1.5),
        )  # ⏱️ t = 7:49.00
        self.wait(2.5)  # ⏱️ t = 7:50.50
        
        # === SHIFT UP dΦ/dt TEXT AND ARROW BY 1.5*UP ===
        self.play(
            emf_dphi_dt_text.animate.shift(UP * 1.5),
            arrow_down_1.animate.shift(UP * 1.5),
            run_time=1.0
        )  # ⏱️ t = 7:53.00
        # self.wait(0.5)
        
        # === REPLACEMENT TRANSFORM TO ∫ E · dℓ = dΦ/dt ===
        faraday_integral_text = Tex(
            r"\int \vec{E} \cdot d\vec{\ell} = -\frac{d\Phi_B}{dt}",
            font_size=40,
            color=WHITE,
            t2c={r"\vec{E}": YELLOW, r"\Phi_B": PURPLE_A, r"d\vec{\ell}": ORANGE}
        )
        faraday_integral_text.fix_in_frame()
        faraday_integral_text.move_to(emf_dphi_dt_text.get_center())
        
        self.play(
            ReplacementTransform(emf_dphi_dt_text, faraday_integral_text),
            run_time=1.5
        )  # ⏱️ t = 7:54.00
        self.wait(0.5)  # ⏱️ t = 7:55.50
        
        # === WRITE "E = ∫ E · dℓ" BELOW ARROW ===
        emf_integral_text = Tex(
            r"\mathcal{E} = \int \vec{E} \cdot d\vec{\ell}",
            font_size=40,
            color=WHITE,
            t2c={r"\mathcal{E}": TEAL, r"\vec{E}": YELLOW, r"d\vec{\ell}": ORANGE}
        )
        emf_integral_text.fix_in_frame()
        emf_integral_text.next_to(arrow_down_1,DOWN,buff=0.2)        
        # Create arrow pointing down from we_want_text to emf_integral_text
        arrow_end_2 = we_want_text.get_top()
        arrow_start_2 = emf_integral_text.get_bottom()
        arrow_down_2 = Arrow(
            arrow_start_2,
            arrow_end_2,
            color=WHITE,
            stroke_width=3,
            buff=0.1
        )
        arrow_down_2.fix_in_frame()
        
        self.play(
            FadeIn(emf_integral_text),
            FadeIn(arrow_down_2),
            run_time=1.0
        )  # ⏱️ t = 7:56.00
        self.wait(0.5)  # ⏱️ t = 7:57.00
        
        # === WRITE "ALTERNATING CURRENT I(t)" BELOW ===
        alternating_current_text = TexText(
            r"Alternating Current $I(t)$ \\ (as long as closed loop)",
            font_size=36,
            color=WHITE,
            t2c={"I": RED_A}
        )
        alternating_current_text.fix_in_frame()
        alternating_current_text.next_to(we_want_text,DOWN,buff=0.6)
        
        # Create arrow pointing down from emf_integral_text to alternating_current_text
        arrow_start_3 = we_want_text.get_bottom()
        arrow_end_3 = alternating_current_text.get_top()
        arrow_down_3 = Arrow(
            arrow_start_3,
            arrow_end_3,
            color=WHITE,
            stroke_width=3,
            buff=0.1
        )
        arrow_down_3.fix_in_frame()
        self.wait(2.5)  # ⏱️ t = 7:57.50
        self.play(
            FadeIn(alternating_current_text),
            FadeIn(arrow_down_3),
            run_time=1.0
        )  # ⏱️ t = 8:00.00
        self.wait(2.5)  # ⏱️ t = 8:01.00
        
        # === ADD BACK GLOWDOT AND LINE ON V(t) GRAPH ===
        # Re-add the glowdot and line that were on the faster graph
        # Ensure vertical line is in the scene and has its always_redraw updater
        if vertical_line_new_faster not in self.mobjects:
            self.add(vertical_line_new_faster)
        # Restore always_redraw updater if it was cleared
        if not vertical_line_new_faster.has_updaters():
            vertical_line_new_faster.add_updater(lambda m: m.become(get_vertical_line_new_faster()))
        
        self.play(
            FadeIn(white_dot_new_faster),
            FadeIn(vertical_line_new_faster),
            run_time=0.5
        )  # ⏱️ t = 8:03.50
        self.wait(0.5)  # ⏱️ t = 8:04.00
        
        # === START CONTINUOUS ROTATION OF WIRE WITH V(t) UPDATES ===
        # Create continuous updater for wire rotation and graph
        def update_wire_graph_continuous(mob, dt):
            # Increment time tracker (dt is already the time step, don't multiply by omega)
            current_t = rotation_time_tracker_new.get_value()
            new_t = current_t + dt
            rotation_time_tracker_new.set_value(new_t)
            
            t = new_t
            rotation_angle = rotation_omega_new * t
            
            # Rotation matrix components
            cos_a = np.cos(rotation_angle)
            sin_a = np.sin(rotation_angle)
            
            # Rotate wire by incremental amount
            rotation_diff = rotation_omega_new * dt
            if abs(rotation_diff) > 1e-6:
                wire_group_to_rotate = Group(wire_loop_new, wire1, wire2, small_wire1, short_wire)
                wire_group_to_rotate.rotate(
                    rotation_diff,
                    axis=rotation_axis_new,
                    about_point=gap_center
                )
            
            # Update electron positions
            for i, dot in enumerate(wire_glowdots):
                dot_t = i / num_wire_dots
                electron_pos_unrotated = get_wire_path_position(dot_t)
                
                relative_pos = electron_pos_unrotated - gap_center
                rotated_x = relative_pos[0] * cos_a - relative_pos[1] * sin_a
                rotated_y = relative_pos[0] * sin_a + relative_pos[1] * cos_a
                electron_pos_rotated = np.array([
                    rotated_x,
                    rotated_y,
                    relative_pos[2]
                ]) + gap_center
                
                dot.move_to(electron_pos_rotated)
            
            # Update graph dot with faster function
            # Wire rotates 4π (2 full rotations) for glowdot to complete 2 cycles on graph (2π range)
            # Map rotation_angle [0, 4π] → theta_graph [0, 2π]
            theta_graph = (rotation_angle % (4 * PI)) / 2.0
            y_val = voltage_func_faster(theta_graph)
            white_dot_new_faster.move_to(axes_big.coords_to_point(theta_graph, y_val))
            # Vertical line updates automatically via always_redraw
        
        # Add updater to glowdot (vertical line uses always_redraw which already has an updater)
        white_dot_new_faster.add_updater(lambda m: None)  # Will be updated by continuous updater
        # Restore always_redraw updater for vertical line if it was cleared
        if not vertical_line_new_faster.has_updaters():
            vertical_line_new_faster.add_updater(lambda m: m.become(get_vertical_line_new_faster()))
        
        # Add continuous updater
        continuous_updater = Dot().set_opacity(0)
        self.add(continuous_updater)
        continuous_updater.add_updater(update_wire_graph_continuous)
        
        # Let it run for a while
        self.wait(30.5)  # Long pause while wire rotates continuously  # ⏱️ t = 8:04.50
        
        # === WRITE "NEXT LECTURE" ON LHS ===
        next_lecture_heading = TexText(
            r"\underline{Next lecture}",
            font_size=40,
            color=WHITE
        )
        next_lecture_heading.fix_in_frame()
        # Position on left side, below the AC Generation heading
        next_lecture_heading.next_to(alternating_current_text,DOWN,buff=0.6)
        self.play(FadeIn(next_lecture_heading), run_time=1.0)  # ⏱️ t = 8:35.00
        self.wait(1)  # ⏱️ t = 8:36.00
        
        # === WRITE "AC RESISTOR CIRCUITS" BELOW ===
        ac_resistor_text = TexText(
            r"AC resistor circuits",
            font_size=36,
            color=WHITE
        )
        ac_resistor_text.fix_in_frame()
        ac_resistor_text.next_to(next_lecture_heading, DOWN, buff=0.2)
        self.play(FadeIn(ac_resistor_text), run_time=1)  # ⏱️ t = 8:37.00
        self.wait(4)  # ⏱️ t = 8:38.00
        
        # === WRITE "RMS I(t), V(t)" BELOW ===
        rms_text = TexText(
            r"RMS $I(t)$, $V(t)$",
            font_size=36,
            color=WHITE,
            t2c={"I": RED_A, "V": TEAL}
        )
        rms_text.fix_in_frame()
        rms_text.next_to(ac_resistor_text, DOWN, buff=0.3)
        self.play(FadeIn(rms_text), run_time=1)  # ⏱️ t = 8:42.00
        
        # === LONG PAUSE ===
        self.wait(3.0)  # Wait 5 seconds  # ⏱️ t = 8:48.00
        
        # === FADE OUT EVERYTHING ===
        all_objects = list(self.mobjects)
        self.play(
            *[FadeOut(mob) for mob in all_objects],
            run_time=1.0 
        )  # ⏱️ t = 8:53.00
        self.wait(0.5)  # ⏱️ t = 8:54.00
        
        # === CREATE OUTRO CONTENT (from Capacitor8 scene) ===
        # Logo
        logo = ImageMobject('/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Logo/Logo_white.png')
        logo.fix_in_frame()
        logo.shift(3*UP+2.5*RIGHT)
        
        # Logo text
        logo_text = TexText(r"DECIPHER PHYSICS", font_size=36).set_color(WHITE)
        logo_text.fix_in_frame()
        logo_text.next_to(logo, DOWN, buff=0.05).shift(1*UP)
        
        # Bullet points
        bullet_strings = [
            r"$\cdot$ Over 100 physics questions to work through",
            r"$\cdot$ Completely free",
            r"$\cdot$ GCSE physics (UK) exam-specific questions (for now)",
        ]
        
        bullets = VGroup()
        for text in bullet_strings:
            bullet = TexText(text, font_size=34).set_color(WHITE)
            bullet.fix_in_frame()
            bullets.add(bullet)
        
        bullets.arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        bullets.move_to(np.array([2.7, 0.3, 0]))
        
        # App store text
        app_store_text = TexText(r"iOS App Store: Decipher Physics GCSE Revision", font_size=32).set_color(GREY_B)
        app_store_text.fix_in_frame()
        app_store_text.next_to(bullets, DOWN, aligned_edge=LEFT, buff=0.5)
        
        # Website text
        website_text = TexText(r"Website: www.decipherphysics.com", font_size=32).set_color(GREY_B)
        website_text.fix_in_frame()
        website_text.next_to(app_store_text, DOWN, aligned_edge=LEFT, buff=0.35)
        
        # New heading: "Coming soon"
        coming_soon_heading = TexText(r"\underline{Coming soon:}", font_size=40).set_color(WHITE)
        coming_soon_heading.fix_in_frame()
        coming_soon_heading.next_to(website_text, DOWN, aligned_edge=LEFT, buff=0.5)
        
        # "Questions for each channel video"
        questions_text = TexText(r"$\cdot$ Questions for each channel video", font_size=34).set_color(WHITE)
        questions_text.fix_in_frame()
        questions_text.next_to(coming_soon_heading, DOWN, aligned_edge=LEFT, buff=0.2)
        
        # "Worked practice problem videos"
        practice_problems_text = TexText(r"$\cdot$ Worked practice problem videos (on YT)", font_size=34).set_color(WHITE)
        practice_problems_text.fix_in_frame()
        practice_problems_text.next_to(questions_text, DOWN, aligned_edge=LEFT, buff=0.2)
        
        # Fade in all outro content at once
        outro_group = Group(logo, logo_text, bullets, app_store_text, website_text, coming_soon_heading, questions_text, practice_problems_text)
        self.play(
            *[FadeIn(mob) for mob in outro_group],
            run_time=1.5
        )  # ⏱️ t = 8:54.50
        self.wait(10.5)  # ⏱️ t = 8:56.00
        
        # Fade out outro
        self.play(
            *[FadeOut(mob) for mob in outro_group],
            run_time=1.0
        )  # ⏱️ t = 8:58.00
        self.wait(0.5)  # ⏱️ t = 8:59.00


        