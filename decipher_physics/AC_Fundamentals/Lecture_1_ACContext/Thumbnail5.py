from manimlib import *
import numpy as np

class Thumbnail5(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        
        # === EDISON AND TESLA IMAGES ===
        # Edison image (left side, slightly darker)
        edison_image = ImageMobject("thomas_edison_coloured.jpg")
        edison_image.fix_in_frame()
        edison_image.set_height(8.0)  # Large image
        edison_image.move_to(np.array([-5, 0, 0]))  # Left side
        # Make Edison image darker
        edison_image.set_opacity(0.8)  # Slightly darker
        
        # Tesla image (right side, lighter)
        tesla_image = ImageMobject("nikola_tesla_coloured.jpeg")
        tesla_image.fix_in_frame()
        tesla_image.set_height(8.0)  # Large image
        tesla_image.move_to(np.array([5, 0, 0]))  # Right side
        # Tesla image stays at full opacity (lighter)
        tesla_image.set_opacity(1.0)
        
        # === VOLTAGE GRAPHS (NO AXES, JUST DOTS AND TAILS) ===
        # Time tracker for animations
        transformer_time_tracker = ValueTracker(0)
        omega_transformer = 4.0
        time_range = 12.0
        
        # Voltage parameters
        V_dc = 0.5  # DC voltage level
        V_max_ac = 0.7  # AC voltage amplitude
        
        # Graph dimensions (for positioning and wrap-around detection)
        graph_width = 3.75
        graph_height = 3.75
        
        # AC graph center (first, higher up)
        graph_ac_center = np.array([0, 1.25, 0])  # First graph
        
        # DC graph center (second, lower down)
        graph_dc_center = np.array([0, -3, 0])  # Second graph
        
        # Text labels above graphs
        ac_text = TexText("AC", font_size=170, color=WHITE)
        ac_text.fix_in_frame()
        ac_text.move_to(np.array([0, 3, 0]))  # Above AC graph
        
        dc_text = TexText("vs DC", font_size=140, color=WHITE)
        dc_text.fix_in_frame()
        dc_text.move_to(np.array([0, -1, 0]))  # Above DC graph
        
        # Create dummy axes for coordinate conversion (not displayed)
        axes_dc = Axes(
            x_range=[0, time_range, 1],
            y_range=[-1.5, 1.5, 0.5],
            width=graph_width,
            height=graph_height,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        axes_dc.move_to(graph_dc_center)
        axes_dc.fix_in_frame()
        axes_dc.set_opacity(0)  # Make invisible
        
        axes_ac = Axes(
            x_range=[0, time_range, 1],
            y_range=[-1.5, 1.5, 0.5],
            width=graph_width,
            height=graph_height,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        axes_ac.move_to(graph_ac_center)
        axes_ac.fix_in_frame()
        axes_ac.set_opacity(0)  # Make invisible
        
        # DC voltage dot and trail
        origin_dc = axes_dc.coords_to_point(0, V_dc)
        voltage_dot_dc = GlowDot(radius=0.15, color=TEAL, glow_factor=3.0)
        voltage_dot_dc.move_to(origin_dc)
        voltage_dot_dc.fix_in_frame()
        voltage_trail_dc = TracingTail(
            voltage_dot_dc,
            time_traced=12.0,  # Long tail
            stroke_width=(0, 8),  # Thicker
            stroke_opacity=(0, 1.0),  # Brighter (full opacity)
            stroke_color=TEAL
        )
        voltage_trail_dc.fix_in_frame()
        
        # AC voltage dot and trail
        origin_ac = axes_ac.coords_to_point(0, 0)
        voltage_dot_ac = GlowDot(radius=0.15, color=TEAL, glow_factor=3.0)
        voltage_dot_ac.move_to(origin_ac)
        voltage_dot_ac.fix_in_frame()
        voltage_trail_ac = TracingTail(
            voltage_dot_ac,
            time_traced=12.0,  # Long tail
            stroke_width=(0, 8),  # Thicker
            stroke_opacity=(0, 1.0),  # Brighter (full opacity)
            stroke_color=TEAL
        )
        voltage_trail_ac.fix_in_frame()
        
        # Voltage start times
        voltage_start_time_dc = transformer_time_tracker.get_value()
        voltage_start_time_ac = transformer_time_tracker.get_value()
        
        # Track previous x positions for wrap-around detection
        previous_x_dc = [axes_dc.coords_to_point(0, 0)[0]]
        previous_x_ac = [axes_ac.coords_to_point(0, 0)[0]]
        
        # Create dummy updater to increment time tracker
        time_updater_dummy = Group()
        def update_time_once(mob, dt):
            transformer_time_tracker.increment_value(dt)
        time_updater_dummy.add_updater(update_time_once)
        
        # DC voltage dot updater (straight line)
        def update_voltage_dot_dc(mob, dt):
            t_current = transformer_time_tracker.get_value()
            t_elapsed = t_current - voltage_start_time_dc
            t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
            V = V_dc  # Constant DC voltage
            x = axes_dc.coords_to_point(t_graph, 0)[0]
            y = axes_dc.coords_to_point(0, V)[1]
            mob.move_to([x, y, 0])
        
        # AC voltage dot updater (sinusoidal)
        def update_voltage_dot_ac(mob, dt):
            t_current = transformer_time_tracker.get_value()
            t_elapsed = t_current - voltage_start_time_ac
            t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
            V = V_max_ac * np.sin(omega_transformer * t_current)
            x = axes_ac.coords_to_point(t_graph, 0)[0]
            y = axes_ac.coords_to_point(0, V)[1]
            mob.move_to([x, y, 0])
        
        # Wrap-around detection for trails
        def update_voltage_trail_dc_opacity(mob, dt):
            current_x = voltage_dot_dc.get_center()[0]
            prev_x = previous_x_dc[0]
            x_jump = prev_x - current_x
            if x_jump > graph_width / 2:
                if hasattr(mob, 'traced_points'):
                    mob.traced_points.clear()
                    mob.clear_points()
            previous_x_dc[0] = current_x
        
        def update_voltage_trail_ac_opacity(mob, dt):
            current_x = voltage_dot_ac.get_center()[0]
            prev_x = previous_x_ac[0]
            x_jump = prev_x - current_x
            if x_jump > graph_width / 2:
                if hasattr(mob, 'traced_points'):
                    mob.traced_points.clear()
                    mob.clear_points()
            previous_x_ac[0] = current_x
        
        # Add updaters
        voltage_dot_dc.add_updater(update_voltage_dot_dc)
        voltage_dot_ac.add_updater(update_voltage_dot_ac)
        voltage_trail_dc.add_updater(update_voltage_trail_dc_opacity)
        voltage_trail_ac.add_updater(update_voltage_trail_ac_opacity)
        
        # === ADD ALL MOBJECTS INSTANTANEOUSLY ===
        self.add(time_updater_dummy)  # Time tracker updater
        self.add(edison_image)
        self.add(tesla_image)
        self.add(ac_text)
        self.add(dc_text)
        # Add invisible axes for coordinate conversion (they won't be visible)
        self.add(axes_dc)
        self.add(axes_ac)
        self.add(voltage_dot_dc)
        self.add(voltage_dot_ac)
        self.add(voltage_trail_dc)
        self.add(voltage_trail_ac)
        
        # === ANIMATE FOR 10 SECONDS ===
        self.wait(12)


