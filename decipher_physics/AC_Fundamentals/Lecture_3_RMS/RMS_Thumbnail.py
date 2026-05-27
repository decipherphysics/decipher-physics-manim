from manimlib import *
import numpy as np
from manimlib.mobject.mobject_update_utils import always_redraw


class RMS_Thumbnail(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        
        # Graph parameters (scaled up by 1.25x from RMS2)
        V_max = 1.5
        R = 2
        I_max = V_max / R  # 1.5 / 2 = 0.75
        P_max = (V_max ** 2) / R  # Maximum power
        
        # Graph center (centered on screen)
        graph_center = np.array([-3, 0, 0])  # Shifted left to make room for text
        
        # Create axes (scaled up by 1.25x)
        axes = Axes(
            x_range=[0, 2 * PI, PI / 2],
            y_range=[-2, 2, 0.1],
            width=6 * 1.25,  # Scaled up
            height=4 * 1.25,  # Scaled up
            axis_config={
                "color": WHITE, "stroke_width": 2,
                "include_tip": True, "include_ticks": False, "include_numbers": False
            }
        )
        axes.move_to(graph_center)
        axes.fix_in_frame()
        
        # X-axis label
        x_label = Tex(r"t", font_size=36 * 1.25, color=WHITE).next_to(axes.x_axis.get_end(), DOWN, buff=0.1)
        x_label.fix_in_frame()
        
        # Y-axis label: V,I,P
        y_label = TexText(r"$V,I,P$", font_size=36 * 1.25, color=WHITE, t2c={"V": TEAL, "I": RED_A, "P": GREEN})
        y_label.next_to(axes.y_axis.get_end(), LEFT, buff=0.2).shift(0.2*UP)
        y_label.fix_in_frame()
        
        # Define functions (in phase, so phase = 0)
        def voltage_func(t):
            return V_max * np.sin(t)
        
        def current_func(t):
            return I_max * np.sin(t)
        
        def power_func(t):
            return P_max * (np.sin(t) ** 2)
        
        # Create curves
        voltage_curve = axes.get_graph(
            voltage_func,
            x_range=[0, 2 * PI],
            color=TEAL,
            stroke_width=4 * 1.25  # Scaled up
        )
        voltage_curve.fix_in_frame()
        
        current_curve = axes.get_graph(
            current_func,
            x_range=[0, 2 * PI],
            color=RED_A,
            stroke_width=4 * 1.25  # Scaled up
        )
        current_curve.fix_in_frame()
        
        power_curve = axes.get_graph(
            power_func,
            x_range=[0, 2 * PI],
            color=GREEN,
            stroke_width=4 * 1.25  # Scaled up
        )
        power_curve.fix_in_frame()
        
        # Create glowdots at origin
        origin = axes.coords_to_point(0, 0)
        voltage_dot = GlowDot(radius=0.3 * 1.25, color=TEAL, glow_factor=3.0)
        voltage_dot.move_to(origin)
        voltage_dot.fix_in_frame()
        
        current_dot = GlowDot(radius=0.3 * 1.25, color=RED_A, glow_factor=3.0)
        current_dot.move_to(origin)
        current_dot.fix_in_frame()
        
        power_dot = GlowDot(radius=0.3 * 1.25, color=GREEN, glow_factor=3.0)
        power_dot.move_to(origin)
        power_dot.fix_in_frame()
        
        # Create trails
        voltage_trail = TracingTail(
            voltage_dot,
            time_traced=3.0,
            stroke_width=(0, 5 * 1.25),
            stroke_opacity=(0, 1),
        )
        voltage_trail.fix_in_frame()
        
        current_trail = TracingTail(
            current_dot,
            time_traced=3.0,
            stroke_width=(0, 5 * 1.25),
            stroke_opacity=(0, 1),
        )
        current_trail.fix_in_frame()
        
        power_trail = TracingTail(
            power_dot,
            time_traced=3.0,
            stroke_width=(0, 5 * 1.25),
            stroke_opacity=(0, 1),
        )
        power_trail.fix_in_frame()
        
        # Time tracker
        time_tracker = ValueTracker(0.0)
        omega = 2 * PI / 8.0  # Same rate as RMS2
        
        # Track wrap-around
        previous_t_graph = [0.0]
        previous_t_graph_current = [0.0]
        previous_t_graph_power = [0.0]
        current_t_graph = [0.0]
        
        # Updater for all three dots
        def update_all_three_dots(mob, dt):
            time_tracker.increment_value(dt)
            t_graph = (omega * time_tracker.get_value()) % (2 * PI)
            current_t_graph[0] = t_graph
            
            # Update V(t) dot
            V = voltage_func(t_graph)
            voltage_dot.move_to(axes.coords_to_point(t_graph, V))
            
            # Update I(t) dot
            I = current_func(t_graph)
            current_dot.move_to(axes.coords_to_point(t_graph, I))
            
            # Update P(t) dot
            P = power_func(t_graph)
            power_dot.move_to(axes.coords_to_point(t_graph, P))
            
            # Detect wrap-around for voltage trail
            if previous_t_graph[0] > (2 * PI - 0.5) and t_graph < 0.5:
                voltage_trail.traced_points = []
                voltage_trail.time = 0.0
                voltage_trail.set_points_as_corners([voltage_dot.get_center()])
            
            # Detect wrap-around for current trail
            if previous_t_graph_current[0] > (2 * PI - 0.5) and t_graph < 0.5:
                current_trail.traced_points = []
                current_trail.time = 0.0
                current_trail.set_points_as_corners([current_dot.get_center()])
            
            # Detect wrap-around for power trail
            if previous_t_graph_power[0] > (2 * PI - 0.5) and t_graph < 0.5:
                power_trail.traced_points = []
                power_trail.time = 0.0
                power_trail.set_points_as_corners([power_dot.get_center()])
            
            previous_t_graph[0] = t_graph
            previous_t_graph_current[0] = t_graph
            previous_t_graph_power[0] = t_graph
        
        # Initialize trails
        voltage_trail.set_points_as_corners([voltage_dot.get_center()])
        current_trail.set_points_as_corners([current_dot.get_center()])
        power_trail.set_points_as_corners([power_dot.get_center()])
        
        # Add everything to scene at the start
        self.add(
            axes,
            voltage_curve, current_curve, power_curve,
            voltage_trail, current_trail, power_trail,
            voltage_dot, current_dot, power_dot
        )
        
        # Text on the right side
        why_text = TexText(
            r"Why we care",
            font_size=120,
            color=WHITE
        )
        why_text.to_edge(UR, buff=0.2)

        why_text2 = TexText(
            r"about this:",
            font_size=120,
            color=WHITE
        )
        why_text2.next_to(why_text, DOWN,buff=0.2).shift(LEFT * 0.5)
        
        v_rms_text = TexText(
            r"$V_{\text{RMS}}$",
            font_size=180,
            color=WHITE,
            t2c={r"V_{\text{RMS}}": TEAL}
        )
        v_rms_text.next_to(why_text2, DOWN, buff=0.5).shift(RIGHT*1)
        v_rms_text.fix_in_frame()
        
        not_text = TexText(
            r"Not this:",
            font_size=120,
            color=WHITE
        )
        not_text.next_to(v_rms_text, DOWN, buff=0.7).shift(LEFT*1.4)
        not_text.fix_in_frame()
        
        v_max_text = TexText(
            r"$V_{\text{max}}$",
            font_size=180,
            color=WHITE,
            t2c={r"V_{\text{max}}": TEAL}
        )
        v_max_text.next_to(not_text, DOWN, buff=0.3).shift(RIGHT)
        v_max_text.fix_in_frame()
        
        # Add text to scene
        self.add(why_text,why_text2, v_rms_text, not_text, v_max_text)
        
        # Start updater
        updater_dummy = Dot().set_opacity(0)
        self.add(updater_dummy)
        updater_dummy.add_updater(update_all_three_dots)
        
        # Animate for 4 seconds
        self.wait(8.0)
        
        # Stop updater (keep everything visible for thumbnail)
        updater_dummy.clear_updaters()
        self.remove(updater_dummy)
        
        # Keep everything on screen (thumbnail should be static at end)
        self.wait(0.5)


class RMS_Thumbnail2(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        
        # Graph parameters (scaled up by 1.25x from RMS2)
        V_max = 1.5
        R = 2
        I_max = V_max / R  # 1.5 / 2 = 0.75
        P_max = (V_max ** 2) / R  # Maximum power
        
        # Graph center (centered on screen)
        graph_center = np.array([-3, 0, 0])  # Shifted left to make room for text
        
        # Create axes (scaled up by 1.25x)
        axes = Axes(
            x_range=[0, 2 * PI, PI / 2],
            y_range=[-2, 2, 0.1],
            width=6 * 1.25,  # Scaled up
            height=4 * 1.25,  # Scaled up
            axis_config={
                "color": WHITE, "stroke_width": 2,
                "include_tip": True, "include_ticks": False, "include_numbers": False
            }
        )
        axes.move_to(graph_center)
        axes.fix_in_frame()
        
        # X-axis label
        x_label = Tex(r"t", font_size=36 * 1.25, color=WHITE).next_to(axes.x_axis.get_end(), DOWN, buff=0.1)
        x_label.fix_in_frame()
        
        # Y-axis label: V,I,P
        y_label = TexText(r"$V,I,P$", font_size=36 * 1.25, color=WHITE, t2c={"V": TEAL, "I": RED_A, "P": GREEN})
        y_label.next_to(axes.y_axis.get_end(), LEFT, buff=0.2).shift(0.2*UP)
        y_label.fix_in_frame()
        
        # Define functions (in phase, so phase = 0)
        def voltage_func(t):
            return V_max * np.sin(t)
        
        def current_func(t):
            return I_max * np.sin(t)
        
        def power_func(t):
            return P_max * (np.sin(t) ** 2)
        
        # Create curves
        voltage_curve = axes.get_graph(
            voltage_func,
            x_range=[0, 2 * PI],
            color=TEAL,
            stroke_width=4 * 1.25  # Scaled up
        )
        voltage_curve.fix_in_frame()
        
        current_curve = axes.get_graph(
            current_func,
            x_range=[0, 2 * PI],
            color=RED_A,
            stroke_width=4 * 1.25  # Scaled up
        )
        current_curve.fix_in_frame()
        
        power_curve = axes.get_graph(
            power_func,
            x_range=[0, 2 * PI],
            color=GREEN,
            stroke_width=4 * 1.25  # Scaled up
        )
        power_curve.fix_in_frame()
        
        # Create glowdots at origin
        origin = axes.coords_to_point(0, 0)
        voltage_dot = GlowDot(radius=0.3 * 1.25, color=TEAL, glow_factor=3.0)
        voltage_dot.move_to(origin)
        voltage_dot.fix_in_frame()
        
        current_dot = GlowDot(radius=0.3 * 1.25, color=RED_A, glow_factor=3.0)
        current_dot.move_to(origin)
        current_dot.fix_in_frame()
        
        power_dot = GlowDot(radius=0.3 * 1.25, color=GREEN, glow_factor=3.0)
        power_dot.move_to(origin)
        power_dot.fix_in_frame()
        
        # Create trails
        voltage_trail = TracingTail(
            voltage_dot,
            time_traced=3.0,
            stroke_width=(0, 5 * 1.25),
            stroke_opacity=(0, 1),
        )
        voltage_trail.fix_in_frame()
        
        current_trail = TracingTail(
            current_dot,
            time_traced=3.0,
            stroke_width=(0, 5 * 1.25),
            stroke_opacity=(0, 1),
        )
        current_trail.fix_in_frame()
        
        power_trail = TracingTail(
            power_dot,
            time_traced=3.0,
            stroke_width=(0, 5 * 1.25),
            stroke_opacity=(0, 1),
        )
        power_trail.fix_in_frame()
        
        # Time tracker
        time_tracker = ValueTracker(0.0)
        omega = 2 * PI / 8.0  # Same rate as RMS2
        
        # Track wrap-around
        previous_t_graph = [0.0]
        previous_t_graph_current = [0.0]
        previous_t_graph_power = [0.0]
        current_t_graph = [0.0]
        
        # Updater for all three dots
        def update_all_three_dots(mob, dt):
            time_tracker.increment_value(dt)
            t_graph = (omega * time_tracker.get_value()) % (2 * PI)
            current_t_graph[0] = t_graph
            
            # Update V(t) dot
            V = voltage_func(t_graph)
            voltage_dot.move_to(axes.coords_to_point(t_graph, V))
            
            # Update I(t) dot
            I = current_func(t_graph)
            current_dot.move_to(axes.coords_to_point(t_graph, I))
            
            # Update P(t) dot
            P = power_func(t_graph)
            power_dot.move_to(axes.coords_to_point(t_graph, P))
            
            # Detect wrap-around for voltage trail
            if previous_t_graph[0] > (2 * PI - 0.5) and t_graph < 0.5:
                voltage_trail.traced_points = []
                voltage_trail.time = 0.0
                voltage_trail.set_points_as_corners([voltage_dot.get_center()])
            
            # Detect wrap-around for current trail
            if previous_t_graph_current[0] > (2 * PI - 0.5) and t_graph < 0.5:
                current_trail.traced_points = []
                current_trail.time = 0.0
                current_trail.set_points_as_corners([current_dot.get_center()])
            
            # Detect wrap-around for power trail
            if previous_t_graph_power[0] > (2 * PI - 0.5) and t_graph < 0.5:
                power_trail.traced_points = []
                power_trail.time = 0.0
                power_trail.set_points_as_corners([power_dot.get_center()])
            
            previous_t_graph[0] = t_graph
            previous_t_graph_current[0] = t_graph
            previous_t_graph_power[0] = t_graph
        
        # Initialize trails
        voltage_trail.set_points_as_corners([voltage_dot.get_center()])
        current_trail.set_points_as_corners([current_dot.get_center()])
        power_trail.set_points_as_corners([power_dot.get_center()])
        
        # Add everything to scene at the start
        self.add(
            axes,
            voltage_curve, current_curve, power_curve,
            voltage_trail, current_trail, power_trail,
            voltage_dot, current_dot, power_dot
        )
        
        # Text on the right side
        why_text = TexText(
            r"Why they",
            font_size=140,
            color=WHITE
        )
        why_text.to_edge(UR, buff=0.2).shift(0.5*LEFT)

        why_text2 = TexText(
            r"matter:",
            font_size=140,
            color=WHITE
        )
        why_text2.next_to(why_text, DOWN,buff=0.2).shift(LEFT * 0.5)
        
        v_rms_text = TexText(
            r"$V_{\text{RMS}}$",
            font_size=200,
            color=WHITE,
            t2c={r"V_{\text{RMS}}": TEAL,r"V_{\text{max}}": TEAL}
        )
        v_rms_text.next_to(why_text2, DOWN, buff=0.8).shift(RIGHT*0.5)
        v_rms_text.fix_in_frame()
        i_rms_text = TexText(
            r"$I_{\text{RMS}}$",
            font_size=200,
            color=WHITE,
            t2c={r"I_{\text{RMS}}": RED_A,r"I_{\text{max}}": RED_A}
        ).next_to(v_rms_text,DOWN,buff=0.5)
        
        not_text = TexText(
            r"Not this:",
            font_size=120,
            color=WHITE
        )
        not_text.next_to(v_rms_text, DOWN, buff=0.7).shift(LEFT*1.4)
        not_text.fix_in_frame()
        
        v_max_text = TexText(
            r"$V_{\text{max}}$",
            font_size=180,
            color=WHITE,
            t2c={r"V_{\text{max}}": TEAL}
        )
        v_max_text.next_to(not_text, DOWN, buff=0.3).shift(RIGHT)
        v_max_text.fix_in_frame()
        
        # Add text to scene
        self.add(why_text,why_text2, v_rms_text,i_rms_text)
        
        # Start updater
        updater_dummy = Dot().set_opacity(0)
        self.add(updater_dummy)
        updater_dummy.add_updater(update_all_three_dots)
        
        # Animate for 4 seconds
        self.wait(8.0)
        
        # Stop updater (keep everything visible for thumbnail)
        updater_dummy.clear_updaters()
        self.remove(updater_dummy)
        
        # Keep everything on screen (thumbnail should be static at end)
        self.wait(0.5)


class RMS_Thumbnail3(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        
        # Graph parameters (scaled up by 1.25x from RMS2)
        V_max = 1.5
        R = 2
        I_max = V_max / R  # 1.5 / 2 = 0.75
        P_max = (V_max ** 2) / R  # Maximum power
        
        # Graph center (centered on screen)
        graph_center = np.array([-3.4, 0, 0])  # Shifted left to make room for text
        
        # Create axes (scaled up by 1.25x)
        axes = Axes(
            x_range=[0, 2 * PI, PI / 2],
            y_range=[-2, 2, 0.1],
            width=6 * 1.15,  # Scaled up
            height=4 * 1.15,  # Scaled up
            axis_config={
                "color": WHITE, "stroke_width": 2,
                "include_tip": True, "include_ticks": False, "include_numbers": False
            }
        )
        axes.move_to(graph_center)
        axes.fix_in_frame()
        
        # X-axis label
        x_label = Tex(r"t", font_size=36 * 1.25, color=WHITE).next_to(axes.x_axis.get_end(), DOWN, buff=0.1)
        x_label.fix_in_frame()
        
        # Y-axis label: V,I,P
        y_label = TexText(r"$V,I,P$", font_size=36 * 1.25, color=WHITE, t2c={"V": TEAL, "I": RED_A, "P": GREEN})
        y_label.next_to(axes.y_axis.get_end(), LEFT, buff=0.2).shift(0.2*UP)
        y_label.fix_in_frame()
        
        # Define functions (in phase, so phase = 0)
        def voltage_func(t):
            return V_max * np.sin(t)
        
        def current_func(t):
            return I_max * np.sin(t)
        
        def power_func(t):
            return P_max * (np.sin(t) ** 2)
        
        # Create curves
        voltage_curve = axes.get_graph(
            voltage_func,
            x_range=[0, 2 * PI],
            color=TEAL,
            stroke_width=4 * 1.25  # Scaled up
        )
        voltage_curve.fix_in_frame()
        
        current_curve = axes.get_graph(
            current_func,
            x_range=[0, 2 * PI],
            color=RED_A,
            stroke_width=4 * 1.25  # Scaled up
        )
        current_curve.fix_in_frame()
        
        power_curve = axes.get_graph(
            power_func,
            x_range=[0, 2 * PI],
            color=GREEN,
            stroke_width=4 * 1.25  # Scaled up
        )
        power_curve.fix_in_frame()
        
        # Create glowdots at origin
        origin = axes.coords_to_point(0, 0)
        voltage_dot = GlowDot(radius=0.3 * 1.25, color=TEAL, glow_factor=3.0)
        voltage_dot.move_to(origin)
        voltage_dot.fix_in_frame()
        
        current_dot = GlowDot(radius=0.3 * 1.25, color=RED_A, glow_factor=3.0)
        current_dot.move_to(origin)
        current_dot.fix_in_frame()
        
        power_dot = GlowDot(radius=0.3 * 1.25, color=GREEN, glow_factor=3.0)
        power_dot.move_to(origin)
        power_dot.fix_in_frame()
        
        # Create trails
        voltage_trail = TracingTail(
            voltage_dot,
            time_traced=3.0,
            stroke_width=(0, 5 * 1.25),
            stroke_opacity=(0, 1),
        )
        voltage_trail.fix_in_frame()
        
        current_trail = TracingTail(
            current_dot,
            time_traced=3.0,
            stroke_width=(0, 5 * 1.25),
            stroke_opacity=(0, 1),
        )
        current_trail.fix_in_frame()
        
        power_trail = TracingTail(
            power_dot,
            time_traced=3.0,
            stroke_width=(0, 5 * 1.25),
            stroke_opacity=(0, 1),
        )
        power_trail.fix_in_frame()
        
        # Time tracker
        time_tracker = ValueTracker(0.0)
        omega = 2 * PI / 8.0  # Same rate as RMS2
        
        # Track wrap-around
        previous_t_graph = [0.0]
        previous_t_graph_current = [0.0]
        previous_t_graph_power = [0.0]
        current_t_graph = [0.0]
        
        # Updater for all three dots
        def update_all_three_dots(mob, dt):
            time_tracker.increment_value(dt)
            t_graph = (omega * time_tracker.get_value()) % (2 * PI)
            current_t_graph[0] = t_graph
            
            # Update V(t) dot
            V = voltage_func(t_graph)
            voltage_dot.move_to(axes.coords_to_point(t_graph, V))
            
            # Update I(t) dot
            I = current_func(t_graph)
            current_dot.move_to(axes.coords_to_point(t_graph, I))
            
            # Update P(t) dot
            P = power_func(t_graph)
            power_dot.move_to(axes.coords_to_point(t_graph, P))
            
            # Detect wrap-around for voltage trail
            if previous_t_graph[0] > (2 * PI - 0.5) and t_graph < 0.5:
                voltage_trail.traced_points = []
                voltage_trail.time = 0.0
                voltage_trail.set_points_as_corners([voltage_dot.get_center()])
            
            # Detect wrap-around for current trail
            if previous_t_graph_current[0] > (2 * PI - 0.5) and t_graph < 0.5:
                current_trail.traced_points = []
                current_trail.time = 0.0
                current_trail.set_points_as_corners([current_dot.get_center()])
            
            # Detect wrap-around for power trail
            if previous_t_graph_power[0] > (2 * PI - 0.5) and t_graph < 0.5:
                power_trail.traced_points = []
                power_trail.time = 0.0
                power_trail.set_points_as_corners([power_dot.get_center()])
            
            previous_t_graph[0] = t_graph
            previous_t_graph_current[0] = t_graph
            previous_t_graph_power[0] = t_graph
        
        # Initialize trails
        voltage_trail.set_points_as_corners([voltage_dot.get_center()])
        current_trail.set_points_as_corners([current_dot.get_center()])
        power_trail.set_points_as_corners([power_dot.get_center()])
        
        # Add everything to scene at the start
        self.add(
            axes,
            voltage_curve, current_curve, power_curve,
            voltage_trail, current_trail, power_trail,
            voltage_dot, current_dot, power_dot
        )
        
        # Text on the right side
        why_text = TexText(
            r"Why we care",
            font_size=120,
            color=WHITE
        )
        why_text.to_edge(UR, buff=0.2).shift(0.9*LEFT)

        why_text2 = TexText(
            r"about these:",
            font_size=120,
            color=WHITE
        )
        why_text2.next_to(why_text, DOWN,buff=0.2).shift(LEFT * 0.1)
        
        v_rms_text = TexText(
            r"$V_{\text{RMS}},I_{\text{RMS}}$",
            font_size=160,
            color=WHITE,
            t2c={r"V_{\text{RMS}}": TEAL,r"I_{\text{RMS}}": RED_A}
        )
        v_rms_text.next_to(why_text2, DOWN, buff=0.5).shift(RIGHT*0.7)
        v_rms_text.fix_in_frame()
        
        not_text = TexText(
            r"Not these:",
            font_size=120,
            color=WHITE
        )
        not_text.next_to(v_rms_text, DOWN, buff=0.7).shift(LEFT*1)
        not_text.fix_in_frame()
        
        v_max_text = TexText(
            r"$V_{\text{max}},I_{\text{max}}$",
            font_size=160,
            color=WHITE,
            t2c={r"V_{\text{max}}": TEAL,r"I_{\text{max}}": RED_A}
        )
        v_max_text.next_to(not_text, DOWN, buff=0.5).shift(0.7*RIGHT)
        v_max_text.fix_in_frame()
        
        # Add text to scene
        self.add(why_text,why_text2, v_rms_text, not_text, v_max_text)
        
        # Start updater
        updater_dummy = Dot().set_opacity(0)
        self.add(updater_dummy)
        updater_dummy.add_updater(update_all_three_dots)
        
        # Animate for 4 seconds
        self.wait(8.0)
        
        # Stop updater (keep everything visible for thumbnail)
        updater_dummy.clear_updaters()
        self.remove(updater_dummy)
        
        # Keep everything on screen (thumbnail should be static at end)
        self.wait(0.5)

