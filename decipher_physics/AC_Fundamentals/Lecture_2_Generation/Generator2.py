from manimlib import *
import numpy as np
import math
from typing import TYPE_CHECKING


class Generator2(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_2_Generation/audio/AC_2_Generator_2.mp3')

        # === CIRCUIT SETUP ===
        # Match Generator3 circuit dimensions
        circuit_center = np.array([0, 1, 0])  # Shifted up to match Generator3
        wire_length = 5  # Match Generator3
        wire_spacing = 3.0  # Match Generator3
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
        
        # === AC VOLTAGE SOURCE SYMBOL (replaces battery from Generator3) ===
        ac_source_position = np.array([wire_x_left, circuit_center[1], 0])  # Match battery position from Generator3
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
        
        # === RESISTOR SYMBOL (on right side, matching Generator3) ===
        resistor_position = np.array([wire_x_right, circuit_center[1], 0])
        resistor_width = 0.4  # Narrower
        resistor_height = 0.8  # Taller (vertical rectangle)
        # Use VGroup instead of Rectangle to avoid animation issues
        resistor = VGroup(
            Line(
                start=np.array([-resistor_width/2, -resistor_height/2, 0]),
                end=np.array([resistor_width/2, -resistor_height/2, 0]),
                stroke_color=WHITE,
                stroke_width=2
            ),
            Line(
                start=np.array([-resistor_width/2, resistor_height/2, 0]),
                end=np.array([resistor_width/2, resistor_height/2, 0]),
                stroke_color=WHITE,
                stroke_width=2
            ),
            Line(
                start=np.array([-resistor_width/2, -resistor_height/2, 0]),
                end=np.array([-resistor_width/2, resistor_height/2, 0]),
                stroke_color=WHITE,
                stroke_width=2
            ),
            Line(
                start=np.array([resistor_width/2, -resistor_height/2, 0]),
                end=np.array([resistor_width/2, resistor_height/2, 0]),
                stroke_color=WHITE,
                stroke_width=2
            )
        )
        resistor.move_to(resistor_position)
        resistor.fix_in_frame()
        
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
        circuit_group = Group(loop_wires, ac_source_symbol, resistor)
        self.play(FadeIn(circuit_group), run_time=1.0)  # ⏱️ t = 0:00.00
        self.wait(2.5)  # ⏱️ t = 0:01.00
        self.play(FlashAround(ac_source_symbol))  # ⏱️ t = 0:03.50
        self.wait(0.5)  # ⏱️ t = 0:04.50
        # Add trails first
        self.add(loop_trails)
        self.play(FadeOut(loop_wires), FadeIn(loop_electrons), run_time=1.0)  # ⏱️ t = 0:05.00
        self.wait(5.0)  # ⏱️ t = 0:06.00
        self.play(FlashAround(ac_source_symbol, color=YELLOW, run_time=1.0))  # ⏱️ t = 0:11.00
        self.wait(4)  # ⏱️ t = 0:12.00
        # Pause electron movement
        loop_electrons.clear_updaters()
        # self.wait(0.5)
        
        # FlashAround AC source
        # self.wait(0.5)
        
        # === SHIFT CIRCUIT UP AND ADD GRAPH ===
        new_circuit_center = np.array([0, 1.5, 0])
        graph_center = np.array([0, -2, 0])
        shift_amount = new_circuit_center - circuit_center
        
        # Update wire coordinates for shifted position
        wire_y_top = new_circuit_center[1] + wire_spacing/2
        wire_y_bottom = new_circuit_center[1] - wire_spacing/2
        wire_x_left = new_circuit_center[0] - wire_length/2
        wire_x_right = new_circuit_center[0] + wire_length/2
        ac_source_position = np.array([wire_x_left - 0.15, new_circuit_center[1], 0])  # Match Generator3 position
        resistor_position = np.array([wire_x_right, new_circuit_center[1], 0])
        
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
            x_range=[0, 12, 1],
            y_range=[-1.5, 1.5, 0.5],
            width=5,
            height=3,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        axes.move_to(graph_center)
        axes.fix_in_frame()
        
        axes_labels = VGroup(
            Tex("t", font_size=32, color=WHITE).next_to(axes.x_axis.get_end(), DOWN, buff=0.2),
            Tex("V", font_size=32, color=TEAL).set_color(TEAL).next_to(axes.y_axis.get_end(), LEFT, buff=0.2)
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
            # loop_wires.animate.shift(shift_amount),
        self.play(
            ac_source_symbol.animate.shift(shift_amount),
            resistor.animate.shift(shift_amount),
            loop_electrons.animate.shift(shift_amount),
            loop_trails.animate.shift(shift_amount),
            run_time=1.0
        )  # ⏱️ t = 0:16.00
        
        # Draw axes
        self.play(
            DrawBorderThenFill(axes),
            DrawBorderThenFill(axes_labels),
            run_time=1.0
        )  # ⏱️ t = 0:17.00
        # self.wait(0.5)
        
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
        
        # Voltage updater with tail hiding on wrap
        previous_t_graph = [0.0]  # Use list to allow modification in nested function
        trail_visible = [True]  # Track if trail should be visible
        trail_removed = [False]  # Track if trail has been removed from scene
        
        def update_voltage_dot(mob, dt):
            t_current = ac_time_tracker.get_value()
            t_graph = t_current % 12.0
            # AC voltage: V = V_max * sin(ωt)
            V = -V_max * np.sin(omega_ac * t_current)
            x = axes.coords_to_point(t_graph, 0)[0]
            y = axes.coords_to_point(0, V)[1]
            mob.move_to([x, y, 0])
            
            # Detect wrap-around: if previous t_graph was near 12.0 and current is near 0.0
            if previous_t_graph[0] > 11.5 and t_graph < 0.5:
                # Just wrapped around - hide trail
                if trail_visible[0] and not trail_removed[0]:
                    self.remove(voltage_trail)
                    trail_removed[0] = True
                    trail_visible[0] = False
            elif t_graph > 0.5 and not trail_visible[0]:
                # Past the wrap point - show trail again
                if trail_removed[0]:
                    self.add(voltage_trail)
                    trail_removed[0] = False
                    trail_visible[0] = True
            
            previous_t_graph[0] = t_graph
        
        V_max = 1.2
        # Reset time tracker to 0 to ensure dot starts at (0,0)
        ac_time_tracker.set_value(0.0)
        # Ensure dot is at origin
        voltage_dot.move_to(origin)
        self.add(voltage_trail)
        # TracingTail updates automatically, no need for manual updater
        self.play(FadeIn(voltage_dot), run_time=0.5)  # ⏱️ t = 0:18.00
        voltage_dot.add_updater(update_voltage_dot)
        
        self.wait(8.0)  # Long pause  # ⏱️ t = 0:18.50
        questiontext = TexText(r"What physics could \\ produce this?", font_size=44).move_to(np.array([5,0,0]))
        self.play(FadeInByLetter(questiontext),run_time=2)  # ⏱️ t = 0:26.50
        self.wait(2)  # ⏱️ t = 0:28.50

        # Fade out everything
        self.remove(voltage_trail,loop_trails, voltage_dot)
        loop_electrons.clear_updaters()
        # voltage_dot.clear_updaters()
        all_objects = list(self.mobjects)
        self.wait(0.5)  # ⏱️ t = 0:30.50
        self.play(
            *[FadeOut(mob) for mob in all_objects],
            run_time=1.0
        )  # ⏱️ t = 0:31.00
        self.wait(0.5)  # ⏱️ t = 0:32.00


        