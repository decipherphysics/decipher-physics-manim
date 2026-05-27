from manimlib import *
import numpy as np
import math
from typing import TYPE_CHECKING
from manimlib.mobject.three_dimensions import Arrow3D, Cylinder, Prism, add_surface_grid
from manimlib.mobject.types.surface import ParametricSurface
from manimlib.utils.space_ops import get_norm, normalize
from manimlib.animation.indication import HazeAround
from manimlib.mobject.shape_matchers import Underline
from manimlib.mobject.mobject_update_utils import always_redraw
# from Physics_App.AC_Fundamentals.Lecture_1_ACContext.ACContext3_NEW import create_3d_wire_highlight


class RMS1(InteractiveScene):
    def construct(self):
        # Set up camera and lighting (match AC generator scenes)
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.0), 8.0)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_3_RMS/audio/RMS_1.mp3')

        # === V vs t GRAPH (centre, 325 V max) ===
        V_max = 325
        graph_center = np.array([0, 0, 0])
        axes = Axes(
            x_range=[0, 2 * PI, PI / 2],
            y_range=[-350, 350, 100],
            width=6,
            height=4,
            axis_config={
                "color": WHITE, "stroke_width": 2,
                "include_tip": True, "include_ticks": False, "include_numbers": False
            }
        )
        axes.move_to(graph_center)
        axes.fix_in_frame()

        # X-axis label (stays the same throughout)
        x_label = Tex(r"t", font_size=36, color=WHITE).next_to(axes.x_axis.get_end(), DOWN, buff=0.1)
        x_label.fix_in_frame()
        
        # Y-axis label (will transform: V → V,I)
        y_label = TexText(r"$V$", font_size=36, color=WHITE, t2c={"V": TEAL}).next_to(axes.y_axis.get_end(), LEFT, buff=0.2).shift(0.2*UP)
        y_label.fix_in_frame()
        
        axes_labels = VGroup(x_label, y_label)

        def voltage_func(t):
            return V_max * np.sin(t)

        voltage_curve = axes.get_graph(
            voltage_func,
            x_range=[0, 2 * PI],
            color=TEAL,
            stroke_width=4
        )
        voltage_curve.fix_in_frame()

        # Glowdot and TracingTail (tail along t as in AC generator)
        origin = axes.coords_to_point(0, 0)
        voltage_dot = GlowDot(radius=0.3, color=WHITE, glow_factor=3.0)
        voltage_dot.move_to(origin)
        voltage_dot.fix_in_frame()

        voltage_trail = TracingTail(
            voltage_dot,
            time_traced=3.0,
            stroke_width=(0, 5),
            stroke_opacity=(0, 1),
        )
        voltage_trail.fix_in_frame()

        # Time tracker for dot along graph (omega so one cycle in ~8 s)
        time_tracker = ValueTracker(0.0)
        omega = 2 * PI / 8.0

        # Track wrap-around to clear trail points
        previous_t_graph = [0.0]

        def update_voltage_dot(mob, dt):
            time_tracker.increment_value(dt)
            t_graph = (omega * time_tracker.get_value()) % (2 * PI)
            V = voltage_func(t_graph)
            mob.move_to(axes.coords_to_point(t_graph, V))
            
            # Detect wrap-around: if previous t_graph was near 2π and current is near 0
            if previous_t_graph[0] > (2 * PI - 0.5) and t_graph < 0.5:
                # Wrapped around - clear trail's point history
                voltage_trail.traced_points = []
                voltage_trail.time = 0.0
                # Reset to just current point
                voltage_trail.set_points_as_corners([mob.get_center()])
            
            previous_t_graph[0] = t_graph


        # --- Fade in graph, curve, trail, dot ---

        # --- 1. Underlined title "Root mean square Voltage" above middle of screen ---
        rms_title = TexText(
            r"Root Mean Square Voltage",
            font_size=52,
            color=WHITE
        )
        rms_title.move_to(UP * 1.5)  # Above middle of screen
        rms_title.fix_in_frame()
        
        rms_title_underline = Underline(rms_title, buff=0.1)
        rms_title_underline.fix_in_frame()
        rms_title_group = VGroup(rms_title, rms_title_underline)
        # self.wait(0.5)
        self.play(FadeIn(rms_title_group), run_time=1)  # ⏱️ t = 0:00.00
        self.wait(3.5)  # Short pause  # ⏱️ t = 0:01.00
        
        # --- 2. Fade in V_RMS text ---
        v_rms_text = TexText(
            r"$V_{\text{RMS}}$",
            font_size=52,
            color=WHITE,
            t2c={r"V_{\text{RMS}}": TEAL}
        )
        v_rms_text.move_to(graph_center)
        v_rms_text.fix_in_frame()
        
        self.play(FadeIn(v_rms_text), run_time=1)  # ⏱️ t = 0:04.50
        self.wait(2.5)  # Pause  # ⏱️ t = 0:05.50
        
        # --- 3. Fade out title, fade in UK mains electricity text ---
        text_230_2 = TexText("UK National Grid:", font_size=36, color=WHITE)
        text_230_2.next_to(v_rms_text, UP, buff=0.5)
        text_230_2.fix_in_frame()
        
        self.play(
            FadeOut(rms_title_group)
        )  # ⏱️ t = 0:08.00
        self.wait(0.5)  # ⏱️ t = 0:09.00
        self.play(
            FadeIn(text_230_2),
            run_time=1
        )  # ⏱️ t = 0:09.50
        # self.wait(0.5)
        
        # --- 4. Shift V_RMS left, fade in "= 230 V" to the right ---
        # Calculate position after shift
        v_rms_shifted_pos = v_rms_text.get_center() + LEFT * 0.5
        
        eq_230_text = TexText("= 230 V", font_size=52, color=WHITE)
        eq_230_text.move_to(v_rms_shifted_pos + RIGHT * 1.2)  # Position to the right
        eq_230_text.fix_in_frame()
        
        self.play(
            v_rms_text.animate.shift(LEFT * 0.8),
            FadeIn(eq_230_text),
            run_time=1
        )  # ⏱️ t = 0:10.50
        self.wait(1)  # Pause  # ⏱️ t = 0:11.50
        
        # --- 5. Prepare small V_RMS = 230 V text and line for graph ---
        text_230_small = TexText("230 V", font_size=32, color=WHITE)
        text_230_small.next_to(axes.c2p(0, 230), LEFT, buff=0.3)
        text_230_small.fix_in_frame()
        
        v_rms_equals_small = TexText(r"$V_{\text{RMS}} =$", font_size=32, color=WHITE, t2c={r"V_{\text{RMS}}": TEAL})
        v_rms_equals_small.next_to(text_230_small, LEFT, buff=0.15)
        v_rms_equals_small.fix_in_frame()
        
        # Group them together
        v_rms_230_group = VGroup(v_rms_equals_small, text_230_small)
        
        line_230 = DashedLine(
            axes.c2p(0, 230),
            axes.c2p(2 * PI, 230),
            color=YELLOW,
            stroke_width=2,
            stroke_opacity=0.9
        )
        line_230.fix_in_frame()

        # --- 6. Fade out UK mains text, fade in graph, move V_RMS = 230 V next to graph ---
        # Group the V_RMS and = 230 V text for transformation
        v_rms_eq_group = VGroup(v_rms_text, eq_230_text)
        
        self.play(
            FadeOut(text_230_2),
            FadeIn(axes),
            FadeIn(x_label),
            FadeIn(y_label),
            ReplacementTransform(v_rms_eq_group, v_rms_230_group),
            FadeIn(line_230),
            run_time=1.0
        )  # ⏱️ t = 0:12.50
        self.play(
            FadeIn(voltage_curve)
        )  # ⏱️ t = 0:13.50
        
        # Update references
        text_230 = text_230_small
        text_230_left = v_rms_equals_small
        
        self.add(voltage_trail)
        self.play(FadeIn(voltage_dot), run_time=0.5)  # ⏱️ t = 0:14.50
        voltage_dot.add_updater(update_voltage_dot)


        # --- Line at 325 V and 325 V text to the left of y-axis ---
        line_325 = DashedLine(
            axes.c2p(0, 325),
            axes.c2p(2 * PI, 325),
            color=YELLOW,
            stroke_width=2,
            stroke_opacity=0.9
        )
        line_325.fix_in_frame()
        text_325 = TexText("325 V", font_size=32, color=WHITE)
        text_325.next_to(axes.c2p(0, 325), LEFT, buff=0.3)
        text_325.fix_in_frame()
        self.wait(4.5)  # ⏱️ t = 0:15.00
        self.play(DrawBorderThenFill(line_325), FadeIn(text_325), run_time=1.0)  # ⏱️ t = 0:19.50
        self.wait(10.5)  # ⏱️ t = 0:20.50
        self.play(FlashAround(v_rms_230_group))  # ⏱️ t = 0:31.00
        self.wait(4.5)  # ⏱️ t = 0:32.00
        
        # --- Pause animation, reset glowdot, fade in current curve ---
        # Pause animation and reset glowdot
        voltage_dot.clear_updaters()
        time_tracker.set_value(0.0)
        previous_t_graph[0] = 0.0
        origin = axes.coords_to_point(0, 0)
        voltage_dot.move_to(origin)
        
        # Clear voltage_trail
        voltage_trail.traced_points = []
        voltage_trail.time = 0.0
        voltage_trail.set_points_as_corners([voltage_dot.get_center()])
        
        # Set R = 2 for visibility (same as RMS2)
        R = 2
        I_max = V_max / R  # 325 / 2 = 162.5
        
        def current_func(t):
            return I_max * np.sin(t)
        
        # Create I(t) curve on the same axes
        current_curve = axes.get_graph(
            current_func,
            x_range=[0, 2 * PI],
            color=RED_A,
            stroke_width=4
        )
        current_curve.fix_in_frame()
        
        # Transform y-axis label to "V,I" using ReplacementTransform
        y_label_vi = TexText(r"$V,I$", font_size=36, color=WHITE, t2c={"V": TEAL, "I": RED_A})
        y_label_vi.next_to(axes.y_axis.get_end(), LEFT, buff=0.2).shift(0.2*UP)
        y_label_vi.fix_in_frame()
        
        # Transform V_RMS = 230V to just V_RMS
        v_rms_only = TexText(r"$V_{\text{RMS}}$", font_size=32, color=WHITE, t2c={r"V_{\text{RMS}}": TEAL})
        v_rms_only.move_to(v_rms_230_group.get_center()).shift(RIGHT*0.7)
        v_rms_only.fix_in_frame()
        
        # Create I(t) glowdot at origin
        current_dot = GlowDot(radius=0.3, color=RED_A, glow_factor=3.0)
        current_dot.move_to(origin)
        current_dot.fix_in_frame()
        
        # Create I(t) trail
        current_trail = TracingTail(
            current_dot,
            time_traced=3.0,
            stroke_width=(0, 5),
            stroke_opacity=(0, 1),
        )
        current_trail.fix_in_frame()
        
        # Track wrap-around for current trail
        previous_t_graph_current = [0.0]
        
        # Store current t_graph for vertical line calculation
        current_t_graph = [0.0]
        
        # Updated updater for both dots
        def update_both_dots(mob, dt):
            time_tracker.increment_value(dt)
            t_graph = (omega * time_tracker.get_value()) % (2 * PI)
            current_t_graph[0] = t_graph
            
            # Update V(t) dot
            V = voltage_func(t_graph)
            voltage_dot.move_to(axes.coords_to_point(t_graph, V))
            
            # Update I(t) dot
            I = current_func(t_graph)
            current_dot.move_to(axes.coords_to_point(t_graph, I))
            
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
            
            previous_t_graph[0] = t_graph
            previous_t_graph_current[0] = t_graph
        
        # Vertical line from V(t) dot to x-axis (using always_redraw)
        def get_vertical_line():
            dot_pos = voltage_dot.get_center()
            t_val = current_t_graph[0]
            x_axis_point = axes.coords_to_point(t_val, 0)
            return Line(
                x_axis_point,
                dot_pos,
                color=WHITE,
                stroke_width=2,
                stroke_opacity=1
            ).fix_in_frame()
        
        vertical_line = always_redraw(get_vertical_line)
        vertical_line.fix_in_frame()
        
        # Calculate I_RMS value
        I_RMS_value = I_max / np.sqrt(2)  # I_RMS = I_max / sqrt(2)
        
        # Create horizontal line at I_RMS value
        i_rms_line = DashedLine(
            axes.c2p(0, I_RMS_value),
            axes.c2p(2 * PI, I_RMS_value),
            color=YELLOW,
            stroke_width=2,
            stroke_opacity=0.9
        )
        i_rms_line.fix_in_frame()
        
        # Label for I_RMS line
        i_rms_label = TexText(
            r"$I_{\text{RMS}}$",
            font_size=32,
            color=WHITE,
            t2c={r"I_{\text{RMS}}": RED_A}
        )
        i_rms_label.next_to(axes.c2p(0, I_RMS_value), LEFT, buff=0.3)
        i_rms_label.fix_in_frame()
        
        # Fade out line_325 and text_325, fade in current curve, transform labels
        self.play(
            FadeOut(line_325),
            FadeOut(text_325)
        )  # ⏱️ t = 0:36.50
        self.play(
            ReplacementTransform(y_label, y_label_vi),
            ReplacementTransform(v_rms_230_group,v_rms_only),
            run_time=1.0
        )  # ⏱️ t = 0:37.50
        
        # Update reference
        y_label = y_label_vi
        self.play(FadeIn(current_curve))  # ⏱️ t = 0:38.50
        
        # Add trails, vertical line, and glowdots
        self.add(voltage_trail, current_trail, vertical_line)
        self.play(
            FadeIn(current_dot),
            run_time=0.1
        )  # ⏱️ t = 0:39.50
        
        # Fade in I_RMS line and label
        self.play(
            DrawBorderThenFill(i_rms_line),
            FadeIn(i_rms_label),
            run_time=0.8
        )  # ⏱️ t = 0:39.60
        self.wait(2.0)  # Long pause  # ⏱️ t = 0:40.40

        # # Start updater
        updater_dummy = Dot().set_opacity(0)
        self.add(updater_dummy)
        # updater_dummy.add_updater(update_both_dots)
        
        # Keep this running for a long time
        
        # Pause animation
        # updater_dummy.clear_updaters()
        # voltage_dot.clear_updaters()
        
        # Remove trails and vertical line before shifting
        self.remove(voltage_trail, current_trail, vertical_line)
        
        # Shift everything left (like the sin squared graph shift)
        left_group = Group(
            axes, x_label, y_label, voltage_curve, current_curve,
            voltage_dot, current_dot,
            line_230, text_230, v_rms_only,
            i_rms_line, i_rms_label
        )
        
        self.play(left_group.animate.shift(LEFT * 2), run_time=1.0)  # ⏱️ t = 0:42.40
        
        # Reset trails and dots to start fresh from new position
        voltage_trail.traced_points = []
        voltage_trail.time = 0.0
        previous_t_graph[0] = 0.0
        
        current_trail.traced_points = []
        current_trail.time = 0.0
        previous_t_graph_current[0] = 0.0
        
        # Reset time tracker
        time_tracker.set_value(0.0)
        current_t_graph[0] = 0.0
        
        # Move dots to starting position (t=0) at new shifted location
        origin = axes.coords_to_point(0, 0)
        voltage_dot.move_to(origin)
        current_dot.move_to(origin)
        
        # Initialize trails with just the dot's current position
        voltage_trail.set_points_as_corners([voltage_dot.get_center()])
        current_trail.set_points_as_corners([current_dot.get_center()])
        
        # Re-add trails and vertical line
        self.add(voltage_trail, current_trail, vertical_line)
        
        # Restart updater
        updater_dummy.add_updater(update_both_dots)
        
        # self.wait(0.5)

        # COMMENTED OUT: Everything from V_avg to V^2 graph until "This lecture"
        # --- V_avg = 0 V to the left of the x-axis ---
        # v_avg_text = Tex(r"V_{\text{avg}} = 0\text{ V}", font_size=32, color=WHITE, t2c = {r"V_{\text{avg}}": TEAL})
        # v_avg_text.next_to(axes.c2p(0, 0), LEFT, buff=0.2)
        # v_avg_text.fix_in_frame()
        # self.play(FadeIn(v_avg_text), run_time=0.5)

        # --- Pause glowdot, "V squared:" above graph, fade out dot/curve, fade in V^2 ---
        # voltage_dot.clear_updaters()
        # v_squared_label = TexText(r"$V(t)$ Squared:", font_size=48, color=WHITE)
        # v_squared_label.next_to(axes, UP, buff=1)
        # v_squared_label_underline = Underline(v_squared_label, buff=0.08)
        # v_squared_group = VGroup(v_squared_label, v_squared_label_underline)
        # self.play(FadeIn(v_squared_group), run_time=0.5)
        # # self.wait(0.3)
        # # Fade out glowdot and voltage curve
        # voltage_dot.clear_updaters()
        # self.play(FadeOut(voltage_dot), FadeOut(voltage_curve), run_time=0.8)
        # self.remove(voltage_trail)

        # # V^2 axes and graph (normalized V^2: 0 to 1.2)
        # axes_v2 = Axes(
        #     x_range=[0, 2 * PI, PI / 2],
        #     y_range=[0, 1.2, 0.4],
        #     width=6,
        #     height=4,
        #     axis_config={
        #         "color": WHITE, "stroke_width": 2,
        #         "include_tip": True, "include_ticks": False, "include_numbers": False
        #     }
        # )
        # axes_v2.move_to(graph_center)
        # axes_v2.fix_in_frame()

        # axes_labels_v2 = VGroup(
        #     Tex(r"t", font_size=36, color=WHITE).next_to(axes_v2.x_axis.get_end(), DOWN, buff=0.1),
        #     Tex(r"V^2", font_size=36, color=TEAL).next_to(axes_v2.y_axis.get_end(), LEFT, buff=0.2).shift(0.2 * UP).set_color(TEAL)
        # )
        # axes_labels_v2.fix_in_frame()

        # def v_sq_func(t):
        #     return (V_max * np.sin(t)) ** 2 / (V_max ** 2)  # normalize to [0,1]

        # v2_graph = axes_v2.get_graph(v_sq_func, x_range=[0, 2 * PI], color=TEAL, stroke_width=4)
        # v2_graph.fix_in_frame()

        # # Glowdot and TracingTail for V² graph
        # origin_v2 = axes_v2.coords_to_point(0, v_sq_func(0))
        # voltage_dot_v2 = GlowDot(radius=0.3, color=WHITE, glow_factor=3.0)
        # voltage_dot_v2.move_to(origin_v2)
        # voltage_dot_v2.fix_in_frame()

        # voltage_trail_v2 = TracingTail(
        #     voltage_dot_v2,
        #     time_traced=3.0,
        #     stroke_width=(0, 5),
        #     stroke_opacity=(0, 1),
        # )
        # voltage_trail_v2.fix_in_frame()

        # # Time tracker for V² dot (same rate as V dot)
        # time_tracker_v2 = ValueTracker(0.0)
        # omega_v2 = 2 * PI / 8.0

        # # Track wrap-around to clear trail points
        # previous_t_graph_v2 = [0.0]

        # def update_voltage_dot_v2(mob, dt):
        #     time_tracker_v2.increment_value(dt)
        #     t_graph = (omega_v2 * time_tracker_v2.get_value()) % (2 * PI)
        #     V_sq = v_sq_func(t_graph)
        #     mob.move_to(axes_v2.coords_to_point(t_graph, V_sq))
        #     
        #     # Detect wrap-around: if previous t_graph was near 2π and current is near 0
        #     if previous_t_graph_v2[0] > (2 * PI - 0.5) and t_graph < 0.5:
        #         # Wrapped around - clear trail's point history
        #         voltage_trail_v2.traced_points = []
        #         voltage_trail_v2.time = 0.0
        #         # Reset to just current point
        #         voltage_trail_v2.set_points_as_corners([mob.get_center()])
        #     
        #     previous_t_graph_v2[0] = t_graph

        # self.play(
        #     FadeOut(axes),
        #     FadeOut(axes_labels),
        #     FadeOut(line_230),
        #     FadeOut(line_325),
        #     FadeOut(text_325),
        #     FadeOut(text_230),
        #     FadeOut(v_avg_text),
        #     FadeOut(text_230_left),
        #     run_time=0.5
        # )
        #     # v_squared_group.animate.next_to(axes_v2, UP, buff=1.2),
        # self.play(
        #     FadeIn(axes_v2),
        #     FadeIn(axes_labels_v2),
        #     FadeIn(v2_graph),
        #     run_time=1.0
        # )
        # self.add(voltage_trail_v2)
        # self.play(FadeIn(voltage_dot_v2), run_time=0.5)
        # voltage_dot_v2.add_updater(update_voltage_dot_v2)

        # self.wait(0.5)

        # # --- Line at average V² and V²_avg label on y-axis ---
        # line_v2_avg = DashedLine(
        #     axes_v2.c2p(0, 0.5),
        #     axes_v2.c2p(2 * PI, 0.5),
        #     color=YELLOW,
        #     stroke_width=2,
        #     stroke_opacity=0.9
        # )
        # line_v2_avg.fix_in_frame()
        # v2_avg_label = Tex(r"\bra V^2 \ket_{\text{avg}}", font_size=32, color=WHITE, t2c={r"V^2": TEAL})
        # v2_avg_label.next_to(axes_v2.c2p(0, 0.5), LEFT, buff=0.3)
        # v2_avg_label.fix_in_frame()
        # self.play(DrawBorderThenFill(line_v2_avg), FadeIn(v2_avg_label), run_time=1.0)
        # self.wait(0.5)

        # # --- sqrt(V²_avg) = 230 V below and to the left ---
        # sqrt_mob = Tex(r"\sqrt{\bra V^2 \ket_{\text{avg}}}", font_size=36, color=WHITE, t2c={r"V^2": TEAL})
        # eq_230 = TexText("= 230 V", font_size=36, color=WHITE)
        # eq_230.next_to(sqrt_mob, RIGHT, buff=0.2)
        # rms_eq_group = VGroup(sqrt_mob, eq_230)
        # rms_eq_group.next_to(axes_v2, DOWN, aligned_edge=LEFT, buff=0.3)
        # sqrt_mob.fix_in_frame()
        # eq_230.fix_in_frame()
        # self.play(FadeIn(rms_eq_group), run_time=0.8)
        # self.play(FlashAround(rms_eq_group))
        # self.wait(0.5)

        # # --- "Why is this helpful?" then "⇒ Power" ---
        # why_text = TexText("Why is this helpful?", font_size=36, color=WHITE)
        # why_text.next_to(rms_eq_group, DOWN, buff=0.4)
        # why_text.fix_in_frame()
        # self.play(FadeIn(why_text), run_time=0.6)
        # self.wait(1.5)

        # power_text = TexText(r"$\Rightarrow$ Power", font_size=36, color=WHITE)
        # power_text[1:6].set_color(GREEN)
        # power_text.next_to(why_text, RIGHT, buff=0.6)
        # power_text.fix_in_frame()
        # self.play(FadeIn(power_text), run_time=0.5)
        # self.wait(4.5)

        # # --- Shift everything left by 1.5 ---
        # left_group = Group(
        #     axes_v2, axes_labels_v2, v2_graph, voltage_dot_v2, v_squared_group,
        #     line_v2_avg, v2_avg_label, rms_eq_group,
        #     why_text, power_text
        # )
        # voltage_dot_v2.clear_updaters()
        # self.remove(voltage_trail_v2)

        # self.play(left_group.animate.shift(LEFT * 2), run_time=1.0)
        
        # # Reset trail and dot to start fresh from new position
        # # Clear trail's point history completely
        # voltage_trail_v2.traced_points = []
        # voltage_trail_v2.time = 0.0
        # previous_t_graph_v2[0] = 0.0
        
        # # Reset time tracker
        # time_tracker_v2.set_value(0.0)
        
        # # Move dot to starting position (t=0) at new shifted location
        # t_start = 0.0
        # V_sq_start = v_sq_func(t_start)
        # voltage_dot_v2.move_to(axes_v2.coords_to_point(t_start, V_sq_start))
        
        # # Initialize trail with just the dot's current position
        # voltage_trail_v2.set_points_as_corners([voltage_dot_v2.get_center()])
        
        # # Add trail back and restart updater
        # self.add(voltage_trail_v2)
        # voltage_dot_v2.add_updater(update_voltage_dot_v2)

        # self.wait(0.5)

        # --- "This lecture" underlined, then 1., 2., 3. to the right of the graph ---
        this_lecture_text = TexText("This lecture", font_size=40, color=WHITE)
        this_lecture_ul = Underline(this_lecture_text, buff=0.1, stroke_width=2)
        this_lecture_group = VGroup(this_lecture_text, this_lecture_ul)
        this_lecture_group.next_to(axes, RIGHT, buff=1.75).shift(1.5*UP)
        this_lecture_group.fix_in_frame()
        self.play(FadeIn(this_lecture_group), run_time=1)  # ⏱️ t = 0:43.40
        self.wait(3.6)  # ⏱️ t = 0:44.40

        item1 = TexText(r"1. Solve a simple resistive AC \\ circuit", font_size=36, color=WHITE)
        item1.next_to(this_lecture_group, DOWN, buff=0.3)
        item1.fix_in_frame()
        self.play(FadeInByLetter(item1), run_time=1)  # ⏱️ t = 0:48.00
        self.wait(7)  # ⏱️ t = 0:49.00

        item2 = TexText(r"2. Calculate the instantaneous \\ and average power usage", font_size=36, color=WHITE)
        item2.next_to(item1, DOWN, aligned_edge=LEFT, buff=0.5)
        item2.fix_in_frame()
        self.play(FadeInByLetter(item2), run_time=1)  # ⏱️ t = 0:56.00
        self.wait(5)  # ⏱️ t = 0:57.00

        item3 = TexText(r"3. See why RMS voltage and \\ current are so useful", font_size=36, color=WHITE)
        item3.next_to(item2, DOWN, aligned_edge=LEFT, buff=0.5)
        item3.fix_in_frame()
        self.play(FadeInByLetter(item3), run_time=1)  # ⏱️ t = 1:02.00
        self.wait(6.5)  # ⏱️ t = 1:03.00

        # --- Fade everything out ---
        updater_dummy.clear_updaters()
        voltage_dot.clear_updaters()
        self.remove(voltage_trail, current_trail, vertical_line)
        
        all_objects = [
            axes, x_label, y_label, voltage_curve, current_curve,
            voltage_dot, current_dot,
            line_230, text_230, v_rms_only,
            i_rms_line, i_rms_label,
            this_lecture_group, item1, item2, item3
        ]

        self.play(*[FadeOut(mob) for mob in all_objects], run_time=1)  # ⏱️ t = 1:09.50
        self.wait(0.5)  # ⏱️ t = 1:10.50


class RMS2(InteractiveScene):
    def construct(self):
        # Set up camera and lighting (match AC generator scenes)
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.0), 8.0)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_3_RMS/audio/RMS_2.mp3')

        # Color scheme from Generator scenes
        cobalt_blue = "#2E5C8A"
        orange_vector_color = ORANGE

        # === CIRCUIT SETUP (same as Generator2, shifted up by 0.75) ===
        circuit_center = np.array([0, 1.75, 0])  # Shifted up by 0.75
        wire_length = 5
        wire_spacing = 3.0
        wire_y_top = circuit_center[1] + wire_spacing/2
        wire_y_bottom = circuit_center[1] - wire_spacing/2
        wire_x_left = circuit_center[0] - wire_length/2
        wire_x_right = circuit_center[0] + wire_length/2

        # Circuit wires (full length, connecting at corners)
        ac_source_position = np.array([wire_x_left, circuit_center[1], 0])
        resistor_position = np.array([wire_x_right, circuit_center[1], 0])
        ac_source_radius = 0.4
        resistor_width = 0.4
        resistor_height = 0.8

        # AC voltage source symbol (will start in center, move to circuit position)
        ac_source_circle = Circle(
            radius=ac_source_radius,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        )
        ac_source_circle.move_to(ORIGIN)  # Start in center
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
        ac_source_wave.move_to(ORIGIN)
        ac_source_wave.fix_in_frame()

        ac_source_symbol = Group(ac_source_circle, ac_source_wave)
        
        # Top wire: full length from left to right
        top_wire = Line(
            start=np.array([wire_x_left, wire_y_top, 0]),
            end=np.array([wire_x_right, wire_y_top, 0]),
            stroke_color=WHITE,
            stroke_width=3
        )
        top_wire.fix_in_frame()

        # Bottom wire: full length from left to right
        bottom_wire = Line(
            start=np.array([wire_x_left, wire_y_bottom, 0]),
            end=np.array([wire_x_right, wire_y_bottom, 0]),
            stroke_color=WHITE,
            stroke_width=3
        )
        bottom_wire.fix_in_frame()

        # Right connector: top to resistor, then resistor to bottom (two segments)
        right_connector_top = Line(
            start=np.array([wire_x_right, wire_y_top, 0]),
            end=np.array([wire_x_right, resistor_position[1] + resistor_height/2, 0]),
            stroke_color=WHITE,
            stroke_width=3
        )
        right_connector_top.fix_in_frame()
        
        right_connector_bottom = Line(
            start=np.array([wire_x_right, resistor_position[1] - resistor_height/2, 0]),
            end=np.array([wire_x_right, wire_y_bottom, 0]),
            stroke_color=WHITE,
            stroke_width=3
        )
        right_connector_bottom.fix_in_frame()

        # Left connector: top to AC source, then AC source to bottom (two segments)
        left_connector_top = Line(
            start=np.array([wire_x_left, wire_y_top, 0]),
            end=np.array([wire_x_left, ac_source_position[1] + ac_source_radius, 0]),
            stroke_color=WHITE,
            stroke_width=3
        )
        left_connector_top.fix_in_frame()
        
        left_connector_bottom = Line(
            start=np.array([wire_x_left, ac_source_position[1] - ac_source_radius, 0]),
            end=np.array([wire_x_left, wire_y_bottom, 0]),
            stroke_color=WHITE,
            stroke_width=3
        )
        left_connector_bottom.fix_in_frame()

        loop_wires = Group(
            top_wire, bottom_wire,
            right_connector_top, right_connector_bottom,
            left_connector_top, left_connector_bottom
        )

        # Resistor symbol (position and dimensions already defined above)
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

        # --- 1. Fade in AC voltage source symbol in center ---
        self.play(FadeIn(ac_source_symbol), run_time=1)  # ⏱️ t = 0:00.00
        self.wait(0.5)  # ⏱️ t = 0:01.00

        # --- 2. Animate in V vs t graph with glowdot and tail ---
        V_max = 1.5
        graph_center = np.array([0, -2, 0])
        axes = Axes(
            x_range=[0, 2 * PI, PI / 2],
            y_range=[-2, 2, 0.1],
            width=6,
            height=4,
            axis_config={
                "color": WHITE, "stroke_width": 2,
                "include_tip": True, "include_ticks": False, "include_numbers": False
            }
        )
        axes.move_to(graph_center)
        axes.fix_in_frame()

        # X-axis label (stays the same throughout)
        x_label = Tex(r"t", font_size=36, color=WHITE).next_to(axes.x_axis.get_end(), DOWN, buff=0.1)
        x_label.fix_in_frame()
        
        # Y-axis label (will transform: V → V,I → V,I,P)
        y_label = TexText(r"$V$", font_size=36, color=WHITE, t2c={"V": TEAL}).next_to(axes.y_axis.get_end(), LEFT, buff=0.2).shift(0.2*UP)
        y_label.fix_in_frame()
        
        # axes_labels = VGroup(x_label, y_label)

        def voltage_func(t):
            return V_max * np.sin(t)

        voltage_curve = axes.get_graph(
            voltage_func,
            x_range=[0, 2 * PI],
            color=TEAL,
            stroke_width=4
        )
        voltage_curve.fix_in_frame()

        # Glowdot and TracingTail
        origin = axes.coords_to_point(0, 0)
        voltage_dot = GlowDot(radius=0.3, color=WHITE, glow_factor=3.0)
        voltage_dot.move_to(origin)
        voltage_dot.fix_in_frame()

        voltage_trail = TracingTail(
            voltage_dot,
            time_traced=3.0,
            stroke_width=(0, 5),
            stroke_opacity=(0, 1),
        )
        voltage_trail.fix_in_frame()

        # Time tracker for dot
        time_tracker = ValueTracker(0.0)
        omega = 2 * PI / 8.0

        # Track wrap-around to clear trail points
        previous_t_graph = [0.0]

        def update_voltage_dot(mob, dt):
            time_tracker.increment_value(dt)
            t_graph = (omega * time_tracker.get_value()) % (2 * PI)
            V = voltage_func(t_graph)
            mob.move_to(axes.coords_to_point(t_graph, V))
            
            # Detect wrap-around: if previous t_graph was near 2π and current is near 0
            if previous_t_graph[0] > (2 * PI - 0.5) and t_graph < 0.5:
                # Wrapped around - clear trail's point history
                voltage_trail.traced_points = []
                voltage_trail.time = 0.0
                # Reset to just current point
                voltage_trail.set_points_as_corners([mob.get_center()])
            
            previous_t_graph[0] = t_graph

        self.play(
            FadeIn(axes),
            FadeIn(x_label),
            FadeIn(y_label),
            FadeIn(voltage_curve),
            run_time=1.0
        )  # ⏱️ t = 0:01.50
        self.add(voltage_trail)
        self.play(FadeIn(voltage_dot), run_time=0.5)  # ⏱️ t = 0:02.50
        voltage_dot.add_updater(update_voltage_dot)
        self.wait(4.5)  # ⏱️ t = 0:03.00

        # --- Move AC source to circuit position before Previous lecture text ---
        ac_source_final_position = ac_source_position
        self.play(ac_source_symbol.animate.move_to(ac_source_final_position), run_time=1.0)  # ⏱️ t = 0:07.50
        # self.wait(0.5)

        # --- 3. Previous lecture text and equation ---
        prev_lecture_text = TexText("Previous lecture:", font_size=36, color=WHITE)
        prev_lecture_text.next_to(axes, UP, buff=1.2)
        prev_lecture_text.fix_in_frame()

        v_equation_initial = Tex(
            r"V(t) = BA\omega \sin(\omega t)",
            font_size=40,
            color=WHITE,
            t2c={"B": cobalt_blue, "A": orange_vector_color, "V": TEAL}
        )
        v_equation_initial.next_to(prev_lecture_text, DOWN, buff=0.4)
        v_equation_initial.fix_in_frame()

        self.play(FadeIn(prev_lecture_text), FadeIn(v_equation_initial), run_time=1)  # ⏱️ t = 0:08.50
        self.wait(0.3)  # ⏱️ t = 0:09.50

        # --- 4. Explanation lines below equation ---
        b_explanation = TexText(r"$B$: Magnetic field strength", font_size=32, color=WHITE, t2c={"B": cobalt_blue})
        b_explanation.next_to(v_equation_initial, RIGHT, buff=1).shift(0.75*UP)
        b_explanation.fix_in_frame()

        a_explanation = TexText(r"$A$: Rotor area", font_size=32, color=WHITE, t2c={"A": orange_vector_color})
        a_explanation.next_to(b_explanation, DOWN, buff=0.2)
        a_explanation.fix_in_frame()

        omega_explanation = TexText(r"$\omega$: Frequency of oscillation", font_size=32, color=WHITE)
        omega_explanation.next_to(a_explanation, DOWN, buff=0.2)
        omega_explanation.fix_in_frame()



        # --- 5. FlashAround BAω, then transform equation ---

        # ba_omega_part = v_equation_initial[6:9] if len(v_equation_initial) > 9 else v_equation_initial
        self.play(FlashAround(v_equation_initial[5:8]), run_time=1)  # ⏱️ t = 0:09.80
        self.wait(2.2)  # ⏱️ t = 0:10.80
        self.play(
            FadeIn(b_explanation)
        )  # ⏱️ t = 0:13.00
        self.wait(0.2)  # ⏱️ t = 0:14.00
        self.play(
            FadeIn(a_explanation)
        )  # ⏱️ t = 0:14.20
        self.wait(0.2)  # ⏱️ t = 0:15.20
        self.play(
            FadeIn(omega_explanation),
            run_time=1.0
        )  # ⏱️ t = 0:15.40
        self.wait(1.1)  # ⏱️ t = 0:16.40

        v_equation_final = Tex(
            r"V(t) = V_{\text{max}}\sin(\omega t)",
            font_size=40,
            color=WHITE,
            t2c={"V": TEAL, r"V_{\text{max}}": TEAL}
        )
        v_equation_final.move_to(v_equation_initial.get_center())
        v_equation_final.fix_in_frame()

        self.play(ReplacementTransform(v_equation_initial, v_equation_final), run_time=1.0)  # ⏱️ t = 0:17.50
        self.wait(1.5)  # ⏱️ t = 0:18.50

        # --- 6. Fade out explanation lines, add V_max explanation ---
        v_max_explanation = TexText(r"$V_{\text{max}}$: Maximum Voltage", font_size=32, color=WHITE, t2c={r"$V_{\text{max}}$": TEAL})
        v_max_explanation.next_to(v_equation_initial, DOWN, buff=0.3)
        v_max_explanation.fix_in_frame()

        self.play(
            FadeOut(b_explanation),
            FadeOut(a_explanation),
            FadeOut(omega_explanation),
            FadeIn(v_max_explanation),
            run_time=1
        )  # ⏱️ t = 0:20.00
        self.wait(4)  # ⏱️ t = 0:21.00

        # --- 7. Fade out Previous lecture and V_max, move V(t) equation above graph ---
        v_equation_target = v_equation_final.copy()
        v_equation_target.next_to(axes, UP, buff=0.3)
        v_equation_target.fix_in_frame()

        self.play(
            FadeOut(prev_lecture_text),
            FadeOut(v_max_explanation),
            FlashAround(v_equation_final),
            run_time=1.0
        )  # ⏱️ t = 0:25.00
        self.wait(2.5)  # ⏱️ t = 0:26.00
        self.play(
            v_equation_final.animate.next_to(axes, RIGHT, buff=0.5),
            run_time=1.0
        )  # ⏱️ t = 0:28.50
        self.wait(0.5)  # ⏱️ t = 0:29.50

        # --- 8. Fade in wires and resistor (AC source already in position) ---
        self.play(
            FadeIn(loop_wires),
            FadeIn(resistor),
            run_time=1.5
        )  # ⏱️ t = 0:30.00
        self.wait(3.5)  # ⏱️ t = 0:31.50

        # --- 9. Text to right of resistor ---
        resistor_text = TexText(r"Resistor doesn't care \\ whether AC or DC \\ voltage source", font_size=32, color=WHITE)
        resistor_text.next_to(resistor, RIGHT, buff=0.6).shift(0.5*UP)
        resistor_text.fix_in_frame()
        self.play(FadeInByLetter(resistor_text), run_time=2)  # ⏱️ t = 0:35.00
        self.wait(11.5)  # Long pause  # ⏱️ t = 0:37.00

        # --- 10. Therefore and I(t) = V(t)/R ---
        therefore_text = TexText("Therefore:", font_size=36, color=WHITE)
        therefore_text.next_to(resistor_text, DOWN, buff=0.4)
        therefore_text.fix_in_frame()

        i_equation_initial = Tex(
            r"I(t) = \frac{V(t)}{R}",
            font_size=40,
            color=WHITE,
            t2c={"V": TEAL, "I": RED_A}
        )
        i_equation_initial.next_to(therefore_text, DOWN, buff=0.3)
        i_equation_initial.fix_in_frame()

        self.play(FadeIn(therefore_text), run_time=1)  # ⏱️ t = 0:48.50
        self.wait(0.5)  # ⏱️ t = 0:49.50
        self.play(FadeIn(i_equation_initial), run_time=1)  # ⏱️ t = 0:50.00

        self.wait(8)  # ⏱️ t = 0:51.00
        self.play(FlashAround(i_equation_initial))  # ⏱️ t = 0:59.00
        self.wait(1)  # ⏱️ t = 1:00.00
        # --- 11. Shift up V(t) equation, move I(t) below it, fade out resistor_text and therefore_text ---
        # Move V(t) equation up a bit, then position I(t) below it
        v_equation_final_pos = v_equation_final.get_center() + UP * 0.4
        
        self.play(
            v_equation_final.animate.move_to(v_equation_final_pos),
            i_equation_initial.animate.next_to(v_equation_final, DOWN, buff=0.1),
            FadeOut(resistor_text),
            FadeOut(therefore_text),
            run_time=1.0
        )  # ⏱️ t = 1:01.00
        self.wait(0.5)  # ⏱️ t = 1:02.00

        # --- 12. Transform I(t) to show I(t) = V_max/R sin(ωt) ---
        i_equation_final = Tex(
            r"I(t) = \frac{V_{\text{max}}}{R}\sin(\omega t)",
            font_size=40,
            color=WHITE,
            t2c={"V": TEAL, r"V_{\text{max}}": TEAL, "I": RED_A}
        )
        i_equation_final.move_to(i_equation_initial.get_center())
        i_equation_final.fix_in_frame()

        self.play(ReplacementTransform(i_equation_initial, i_equation_final), run_time=1.0)  # ⏱️ t = 1:02.50
        self.wait(1.5)  # ⏱️ t = 1:03.50

        # --- 13. Fade in I(t) curve, transform V label to V,I, reset dots, add vertical line ---
        # Set R = 2 for visibility
        R = 2
        I_max = V_max / R  # 325 / 2 = 162.5
        
        def current_func(t):
            return I_max * np.sin(t)
        
        # Create I(t) curve on the same axes
        current_curve = axes.get_graph(
            current_func,
            x_range=[0, 2 * PI],
            color=RED_A,
            stroke_width=4
        )
        current_curve.fix_in_frame()
        
        # Transform y-axis label to "V,I" using ReplacementTransform
        y_label_vi = TexText(r"$V,I$", font_size=36, color=WHITE, t2c={"V": TEAL, "I": RED_A})
        y_label_vi.next_to(axes.y_axis.get_end(), LEFT, buff=0.2).shift(0.2*UP)
        y_label_vi.fix_in_frame()
        
        # Reset voltage_dot to origin and clear its updater
        voltage_dot.clear_updaters()
        time_tracker.set_value(0.0)
        previous_t_graph[0] = 0.0
        origin = axes.coords_to_point(0, 0)
        voltage_dot.move_to(origin)
        
        # Clear voltage_trail and re-add it
        voltage_trail.traced_points = []
        voltage_trail.time = 0.0
        voltage_trail.set_points_as_corners([voltage_dot.get_center()])
        self.add(voltage_trail)  # Make sure it's in the scene
        
        # Create I(t) glowdot at origin
        current_dot = GlowDot(radius=0.3, color=RED_A, glow_factor=3.0)
        current_dot.move_to(origin)
        current_dot.fix_in_frame()
        
        # Create I(t) trail
        current_trail = TracingTail(
            current_dot,
            time_traced=3.0,
            stroke_width=(0, 5),
            stroke_opacity=(0, 1),
        )
        current_trail.fix_in_frame()
        
        # Track wrap-around for current trail
        previous_t_graph_current = [0.0]
        
        # Store current t_graph for vertical line calculation
        current_t_graph = [0.0]
        
        # Updated updater for both dots
        def update_both_dots(mob, dt):
            time_tracker.increment_value(dt)
            t_graph = (omega * time_tracker.get_value()) % (2 * PI)
            current_t_graph[0] = t_graph
            
            # Update V(t) dot
            V = voltage_func(t_graph)
            voltage_dot.move_to(axes.coords_to_point(t_graph, V))
            
            # Update I(t) dot
            I = current_func(t_graph)
            current_dot.move_to(axes.coords_to_point(t_graph, I))
            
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
            
            previous_t_graph[0] = t_graph
            previous_t_graph_current[0] = t_graph
        
        # Vertical line from V(t) dot to x-axis (using always_redraw)
        def get_vertical_line():
            dot_pos = voltage_dot.get_center()
            t_val = current_t_graph[0]
            x_axis_point = axes.coords_to_point(t_val, 0)
            return Line(
                x_axis_point,
                dot_pos,
                color=WHITE,
                stroke_width=2,
                stroke_opacity=1
            ).fix_in_frame()
        
        vertical_line = always_redraw(get_vertical_line)
        vertical_line.fix_in_frame()
        
        # Fade in I(t) curve and transform y-axis label
        self.play(
            FadeIn(current_curve),
            ReplacementTransform(y_label, y_label_vi),
            run_time=1.0
        )  # ⏱️ t = 1:05.00
        # Update reference
        # y_label = y_label_vi
        # self.remove(y_label_vi)
        # self.wait(0.3)
        
        # Add vertical line, fade in I(t) dot, add trails, start updater
        self.add(vertical_line)
        self.add(current_trail)
        self.play(FadeIn(current_dot), run_time=0.5)  # ⏱️ t = 1:06.00
        
        # Add updater to a dummy mobject (voltage_dot already has its position updated in the updater)
        updater_dummy = Dot().set_opacity(0)
        self.add(updater_dummy)
        updater_dummy.add_updater(update_both_dots)
        
        # Run for about 8 seconds
        self.wait(28)  # ⏱️ t = 1:06.50
        
        # --- 14. Shift everything right, move equations, add power section ---
        # Pause animation and clear updaters before shifting
        updater_dummy.clear_updaters()
        voltage_dot.clear_updaters()
        
        # Remove trails before shifting (they can't be shifted directly)
        self.remove(voltage_trail, current_trail, vertical_line)
        
        # Group everything except V(t) and I(t) equations and trails for shifting
        all_objects_to_shift = [
            axes, voltage_curve, current_curve,
            voltage_dot, current_dot,
            ac_source_symbol, loop_wires, resistor,
            v_equation_final, i_equation_final, y_label_vi, x_label
        ]
        
        # Shift everything right by 2
        self.play(
            *[mob.animate.shift(LEFT * 2) for mob in all_objects_to_shift],
            run_time=1.0
        )  # ⏱️ t = 1:34.50
        
        # Move V(t) and I(t) equations to align horizontally with power heading (which will appear later)
        # Power heading will be at upper right, so we'll position equations to the right of graph at similar height
        # We'll align them properly when power heading appears, but for now position them to the right
        v_equation_new_pos = axes.get_right() + RIGHT * 3
        i_equation_new_pos = v_equation_new_pos + DOWN * 0.8
        
        self.play(
            v_equation_final.animate.move_to(v_equation_new_pos),
            i_equation_final.animate.move_to(i_equation_new_pos),
            run_time=1.0
        )  # ⏱️ t = 1:35.50
        
        # Reset trails and dots after shift
        # Clear trail histories
        voltage_trail.traced_points = []
        voltage_trail.time = 0.0
        current_trail.traced_points = []
        current_trail.time = 0.0
        
        # Reset time tracker and previous t values
        time_tracker.set_value(0.0)
        previous_t_graph[0] = 0.0
        previous_t_graph_current[0] = 0.0
        current_t_graph[0] = 0.0
        
        # Move dots to starting position (t=0) at new shifted location
        origin = axes.coords_to_point(0, 0)
        voltage_dot.move_to(origin)
        current_dot.move_to(origin)
        
        # Re-initialize trails at new positions
        voltage_trail.set_points_as_corners([voltage_dot.get_center()])
        current_trail.set_points_as_corners([current_dot.get_center()])
        
        # Re-add trails and vertical line
        self.add(voltage_trail, current_trail, vertical_line)
        
        # Restart updater
        updater_dummy.add_updater(update_both_dots)
        
        self.wait(0.5)  # ⏱️ t = 1:36.50
        

        
        
        # Use t2c for proper coloring
        power_heading = TexText(r"Instantaneous power $P(t)$", font_size=40, color=WHITE, t2c={"P": GREEN})
        power_heading[13:18].set_color(WHITE)
        power_heading.fix_in_frame()
        power_heading.to_edge(UP).to_edge(RIGHT, buff=0.5)
        power_heading.shift(LEFT * 0.5)
        
        power_underline = Underline(power_heading, buff=0.1)
        power_underline.fix_in_frame()
        power_heading_group = VGroup(power_heading, power_underline)
        
        self.play(FadeIn(power_heading_group), run_time=1.5)  # ⏱️ t = 1:37.00
        self.wait(4.5)  # ⏱️ t = 1:38.50
        
        # --- 16. Write P(t) = I(t) V(t) with color coding ---
        p_equation_initial = Tex(
            r"P(t) = I(t) V(t)",
            font_size=36,
            color=WHITE,
            t2c={"P": GREEN, "I": RED_A, "V": TEAL}
        )
        p_equation_initial.next_to(power_heading_group, DOWN, buff=0.4)
        p_equation_initial.fix_in_frame()
        
        self.play(FadeIn(p_equation_initial), run_time=1)  # ⏱️ t = 1:43.00
        self.wait(3)  # ⏱️ t = 1:44.00
        
        self.play(FlashAround(v_equation_final), run_time=1)  # ⏱️ t = 1:47.00
        self.wait(0.5)  # ⏱️ t = 1:48.00
                
        self.play(FlashAround(i_equation_final), run_time=1)  # ⏱️ t = 1:48.50

        self.wait(1.5)  # ⏱️ t = 1:49.50
        
        # --- 18. Transform to P(t) = V_max^2/R sin^2(omega t) ---
        p_equation_final = Tex(
            r"P(t) = \frac{V_{\text{max}}^2}{R}\sin^2(\omega t)",
            font_size=36,
            color=WHITE,
            t2c={"P": GREEN, "V": TEAL, r"V_{\text{max}}": TEAL}
        )
        p_equation_final.move_to(p_equation_initial.get_center())
        p_equation_final.fix_in_frame()
        
        self.play(ReplacementTransform(p_equation_initial, p_equation_final), run_time=1.0)  # ⏱️ t = 1:51.00
        self.wait(3)  # ⏱️ t = 1:52.00
        
        # --- 19. Pause animation, reset, fade in P(t) curve ---
        # Pause the animation
        updater_dummy.clear_updaters()
        voltage_dot.clear_updaters()
        
        # Reset time tracker and dots
        time_tracker.set_value(0.0)
        previous_t_graph[0] = 0.0
        previous_t_graph_current[0] = 0.0
        current_t_graph[0] = 0.0
        
        origin = axes.coords_to_point(0, 0)
        voltage_dot.move_to(origin)
        current_dot.move_to(origin)
        
        # Clear trails
        voltage_trail.traced_points = []
        voltage_trail.time = 0.0
        voltage_trail.set_points_as_corners([voltage_dot.get_center()])
        
        current_trail.traced_points = []
        current_trail.time = 0.0
        current_trail.set_points_as_corners([current_dot.get_center()])
        
        # Define power function: P(t) = V_max^2/R * sin^2(omega*t)
        # But we're using t directly, so P(t) = V_max^2/R * sin^2(t)
        P_max = (V_max ** 2) / R  # Maximum power
        
        def power_func(t):
            return P_max * (np.sin(t) ** 2)
        
        # Create P(t) curve
        power_curve = axes.get_graph(
            power_func,
            x_range=[0, 2 * PI],
            color=GREEN,
            stroke_width=4
        )
        power_curve.fix_in_frame()
        
        # Transform y-axis label to "V,I,P" using ReplacementTransform
        y_label_vip = TexText(r"$V,I,P$", font_size=36, color=WHITE, t2c={"V": TEAL, "I": RED_A, "P": GREEN})
        y_label_vip.next_to(axes.y_axis.get_end(), LEFT, buff=0.2).shift(0.2*UP)
        y_label_vip.fix_in_frame()
        
        self.play(
            FadeIn(power_curve),
            ReplacementTransform(y_label_vi, y_label_vip),
            run_time=1.0
        )  # ⏱️ t = 1:55.00
        self.wait(0.5)  # ⏱️ t = 1:56.00
        
        # --- 20. Start animation with third glowdot for power, add dotted vertical line ---
        # Create power glowdot
        power_dot = GlowDot(radius=0.3, color=GREEN, glow_factor=3.0)
        power_dot.move_to(origin)
        power_dot.fix_in_frame()
        
        # Create power trail
        power_trail = TracingTail(
            power_dot,
            time_traced=3.0,
            stroke_width=(0, 5),
            stroke_opacity=(0, 1),
        )
        power_trail.fix_in_frame()
        
        # Track wrap-around for power trail
        previous_t_graph_power = [0.0]
        
        # Dotted vertical line from power dot to x-axis
        def get_power_vertical_line():
            dot_pos = power_dot.get_center()
            t_val = current_t_graph[0]
            x_axis_point = axes.coords_to_point(t_val, 0)
            line = DashedLine(
                x_axis_point,
                dot_pos,
                color=GREEN,
                stroke_width=2,
                stroke_opacity=1,
                dash_length=0.1,
                positive_space_ratio=0.5
            )
            line.fix_in_frame()
            return line
        
        power_vertical_line = always_redraw(get_power_vertical_line)
        power_vertical_line.fix_in_frame()
        
        # Updated updater for all three dots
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
        
        # Add power trail, vertical line, and dot
        self.add(power_trail)
        self.add(power_vertical_line)
        self.play(FadeIn(power_dot), run_time=0.5)  # ⏱️ t = 1:56.50
        
        # Start updater
        updater_dummy.add_updater(update_all_three_dots)
        
        # Run animation
        self.wait(11.0)  # ⏱️ t = 1:57.00
        
        # --- 21. FlashAround resistor symbol ---
        self.play(FlashAround(resistor), run_time=1)  # ⏱️ t = 2:08.00
        self.wait(14)  # ⏱️ t = 2:09.00
        
        # --- 22. Fade out power heading, shift equations, pause animation ---
        # Pause animation and fade out glowdots and lines
        updater_dummy.clear_updaters()
        voltage_dot.clear_updaters()
        
        # self.wait(0.5)
        
        # Shift V(t) and I(t) equations up by 0.5
        self.play(
            v_equation_final.animate.shift(UP * 0.5),
            i_equation_final.animate.shift(UP * 0.5),
            run_time=1
        )  # ⏱️ t = 2:23.00
        
        # Fade out power heading and shift power equation below I(t)
        self.play(
            FadeOut(power_heading_group),
            p_equation_final.animate.next_to(i_equation_final, DOWN, buff=0.1),
            run_time=1.0
        )  # ⏱️ t = 2:24.00
        
        # Fade out glowdots and lines
            # FadeOut(voltage_trail),
            # FadeOut(current_trail),
            # FadeOut(power_trail),
        self.play(
            FadeOut(voltage_dot),
            FadeOut(current_dot),
            FadeOut(power_dot),
            FadeOut(vertical_line),
            FadeOut(power_vertical_line),
            run_time=1
        )  # ⏱️ t = 2:25.00
        self.wait(4.5)  # ⏱️ t = 2:26.00
        
        # --- 23. New "Average power" heading ---
        avg_power_heading = TexText(
            r"Average power $\left\langle P(t) \right\rangle_{\text{avg}}$",
            font_size=40,
            color=WHITE,
            t2c={"P": GREEN}
        )
        avg_power_heading.fix_in_frame()
        avg_power_heading.to_edge(UP).to_edge(RIGHT, buff=0.5)
        avg_power_heading.shift(LEFT * 0.5)
        
        avg_power_underline = Underline(avg_power_heading, buff=0.1)
        avg_power_underline.fix_in_frame()
        avg_power_heading_group = VGroup(avg_power_heading, avg_power_underline)
        
        
        # --- 24. "We want: Total energy delivered over time" ---
        we_want_text = TexText(
            r"We want: total energy delivered \\ over time",
            font_size=32,
            color=WHITE
        )
        we_want_text.next_to(avg_power_heading_group, DOWN, buff=0.4)
        we_want_text.fix_in_frame()
        
        self.play(FadeInByLetter(we_want_text), run_time=1.5)  # ⏱️ t = 2:30.50
        self.wait(3.5)  # ⏱️ t = 2:32.00

        
        # --- 25. "⇒ Average Power" ---
        avg_power_text = TexText(
            r"$\Rightarrow$ Average power $\left\langle P(t) \right\rangle_{\text{avg}}$",
            font_size=32,
            color=WHITE,
            t2c={"P": GREEN}
        )
        avg_power_text[8].set_color(WHITE)
        avg_power_text.next_to(we_want_text, DOWN, buff=0.3)
        avg_power_text.fix_in_frame()
        
        self.play(FadeIn(avg_power_text), run_time=1)  # ⏱️ t = 2:35.50
        self.wait(2)  # ⏱️ t = 2:36.50
        self.play(FadeIn(avg_power_heading_group),FadeOut(avg_power_text), run_time=1)  # ⏱️ t = 2:38.50
        self.wait(2.5)  # ⏱️ t = 2:39.50

        
        # --- 26. Fade out V and I curves, fade in average line ---
        self.play(
            FadeOut(voltage_curve),
            FadeOut(current_curve),
            run_time=1
        )  # ⏱️ t = 2:42.00
        
        # Calculate average power value: P_avg = V_max^2/(2R)
        P_avg = (V_max **2) / (2*R)  # Since average of sin^2 is 1/2
        
        # Create horizontal yellow dotted line at average value
        avg_line_start = axes.coords_to_point(0, P_avg)
        avg_line_end = axes.coords_to_point(2 * PI, P_avg)
        avg_line = DashedLine(
            avg_line_start,
            avg_line_end,
            color=YELLOW,
            stroke_width=3,
        )
        avg_line.fix_in_frame()
        
        # Label for average line
        avg_label = Tex(
            r"\left\langle P(t) \right\rangle_{\text{avg}}",
            font_size=32,
            color=WHITE,
            t2c={"P": GREEN}
        )
        avg_label.next_to(avg_line, LEFT, buff=0.3)
        avg_label.fix_in_frame()
        
        self.play(
            FadeIn(avg_line),
            FadeIn(avg_label),
            run_time=1.0
        )  # ⏱️ t = 2:43.00
        self.wait(4.5)  # ⏱️ t = 2:44.00
        
        # --- 27. Draw measureline and T label ---
        # Measureline from start to end of x-axis, just below
        measure_start = axes.coords_to_point(0, 0) + DOWN * 0.3
        measure_end = axes.coords_to_point(2 * PI, 0) + DOWN * 0.3
        measure_line = MeasureLine(
            measure_start,
            measure_end,
            color=RED,
            stroke_width=2
        )
        measure_line.fix_in_frame().set_color(RED)
        
        # T label below measureline
        T_label = Tex(r"T", font_size=32, color=WHITE).set_color(RED)
        T_label.next_to(measure_line, DOWN, buff=0.1)
        T_label.fix_in_frame()
        
        self.play(
            DrawBorderThenFill(measure_line),
            FadeIn(T_label),
            run_time=1.0
        )  # ⏱️ t = 2:48.50
        self.wait(5)  # ⏱️ t = 2:49.50
        
        # --- 28. Gradient fill area under power curve ---
        # Create area under power curve using Polygon
        num_points = 100
        area_points = []
        area_points.append(axes.coords_to_point(0, 0))  # Start at origin
        
        # Add points along the power curve
        for i in range(num_points + 1):
            t = (i / num_points) * 2 * PI
            P_val = power_func(t)
            area_points.append(axes.coords_to_point(t, P_val))
        
        # Close the area
        area_points.append(axes.coords_to_point(2 * PI, 0))  # End at x-axis
        
        area_under_power = Polygon(
            *area_points,
            color=GREEN,
            fill_opacity=0.5,
            stroke_width=0
        )
        # Nice gradient for GREEN curve: GREEN to lighter green
        area_under_power.set_color_by_gradient(GREEN, BLUE)
        area_under_power.fix_in_frame()
        
        self.play(FadeIn(area_under_power), run_time=1.0)  # ⏱️ t = 2:54.50
        self.wait(0.5)  # ⏱️ t = 2:55.50
        
        # --- 29. Write integral equation ---
        integral_eq = Tex(
            r"\left\langle P(t) \right\rangle_{\text{avg}} = \frac{1}{T} \int_0^T P(t) dt",
            font_size=36,
            color=WHITE,
            t2c={
                "P": GREEN,
                "T": RED,
                "t": WHITE
            }
        )
        integral_eq.next_to(we_want_text, DOWN, buff=0.4)
        integral_eq.fix_in_frame()
        
        self.play(FadeInByLetter(integral_eq), run_time=1.0)  # ⏱️ t = 2:56.00
        self.wait(4)  # ⏱️ t = 2:57.00
        
        # --- 30. FlashAround P(t) equation, then transform ---
        self.play(FlashAround(p_equation_final), run_time=1)  # ⏱️ t = 3:01.00
        self.wait(2.5)  # ⏱️ t = 3:02.00
        
        # Transform integral equation
        integral_eq_transformed = Tex(
            r"\left\langle P(t) \right\rangle_{\text{avg}} = \frac{V^2_{\text{max}}}{R} \times \frac{1}{T} \int_0^T \sin^2(\omega t) dt",
            font_size=36,
            color=WHITE,
            t2c={
                "P": GREEN,
                "V": TEAL,
                r"V_{\text{max}}": TEAL,
                r"\int": WHITE,
                "T": RED,
                "t": WHITE,
                r"\sin": WHITE,
                r"\omega": WHITE
            }
        )
        integral_eq_transformed.move_to(integral_eq.get_center())
        integral_eq_transformed.fix_in_frame()
        
        self.play(ReplacementTransform(integral_eq, integral_eq_transformed), run_time=1.0)  # ⏱️ t = 3:04.50
        self.wait(4.0)  # Long pause  # ⏱️ t = 3:05.50
        
        # --- 31. Rectangle around integral part, then =1/2 ---
        # Create rectangle around the integral part (from 1/T to end)
        # Position it to cover roughly the right 60% of the equation
        rect_center = integral_eq.get_center() + RIGHT * 1.55
        integral_rect = Rectangle(
            width=2.6,
            height=1,
            color=YELLOW,
            stroke_width=2
        )
        integral_rect.move_to(rect_center)
        integral_rect.fix_in_frame()
        
        self.play(DrawBorderThenFill(integral_rect), run_time=1)  # ⏱️ t = 3:09.50
        
        # Write =1/2 below rectangle
        equals_half = Tex(
            r"= \frac{1}{2}",
            font_size=36,
            color=WHITE
        )
        equals_half.next_to(integral_rect, DOWN, buff=0.1)
        equals_half.fix_in_frame()
        self.wait(14.5)  # ⏱️ t = 3:10.50

        self.play(FadeIn(equals_half), run_time=1)  # ⏱️ t = 3:25.00
        
        # --- 32. Fade out rectangle and =1/2, transform equation ---
        final_eq = Tex(
            r"\left\langle P(t) \right\rangle_{\text{avg}} = \frac{V_{\text{max}}^2}{2 R}",
            font_size=36,
            color=WHITE,
            t2c={
                "P": GREEN,
                "V": TEAL,
                r"V_{\text{max}}": TEAL
            }
        )
        final_eq.move_to(integral_eq.get_center())
        final_eq.fix_in_frame()
        self.wait(2)  # ⏱️ t = 3:26.00
        
        self.play(
            FadeOut(integral_rect),
            FadeOut(equals_half),
            ReplacementTransform(integral_eq_transformed, final_eq),
            run_time=1.0
        )  # ⏱️ t = 3:28.00
        self.wait(3.5)  # ⏱️ t = 3:29.00
        
        # --- 33. Fade out various elements, shift up P_avg equation ---
            # FadeOut(avg_power_text),
        self.play(
            FadeOut(we_want_text),
            FadeOut(measure_line),
            FadeOut(T_label),
            FadeOut(area_under_power),
            run_time=1
        )  # ⏱️ t = 3:32.50
        
        # Shift up P_avg equation to lie below average power heading underline
        final_eq_new_pos = avg_power_heading_group.get_bottom() + DOWN * 0.6
        self.play(
            final_eq.animate.move_to(final_eq_new_pos),
            run_time=1
        )  # ⏱️ t = 3:33.50
        self.wait(4.5)  # ⏱️ t = 3:34.50
        
        # --- 34. Write "In DC circuits, P_avg = V²/R" ---
        dc_circuits_text = TexText(
            r"In DC circuits,",
            font_size=32,
            color=WHITE,
            t2c={"P": GREEN, "V": TEAL}
        )
        dc_circuits_text.next_to(final_eq, DOWN, buff=0.3).shift(0.755*LEFT)
        dc_circuits_text.fix_in_frame()
        dc_circuits_text2 = TexText(
            r"$P_{\text{avg}} = \frac{V^2}{R}$",
            font_size=32,
            color=WHITE,
            t2c={"P": GREEN, "V": TEAL}
        ).next_to(dc_circuits_text,RIGHT,buff=0.1)
        
        self.play(FadeIn(dc_circuits_text), run_time=1)  # ⏱️ t = 3:39.00
        self.wait(1.5)  # ⏱️ t = 3:40.00
        self.play(FadeIn(dc_circuits_text2), run_time=1)  # ⏱️ t = 3:41.50
        self.wait(4)  # ⏱️ t = 3:42.50
        # --- 35. FlashAround the "2" in P_avg equation ---
        self.play(FlashAround(final_eq[16]),run_time=1.5)  # ⏱️ t = 3:46.50
        self.wait(15.5)  # ⏱️ t = 3:48.00
        
        # --- 36. Fade out average power heading, DC circuits text, and equations ---
        # Store P(t) equation position before fading out
        p_equation_old_pos = p_equation_initial.get_center()
        
        self.play(
            FadeOut(avg_power_heading_group),
            FadeOut(dc_circuits_text),
            FadeOut(dc_circuits_text2),
            FadeOut(v_equation_final),
            FadeOut(i_equation_final),
            FadeOut(p_equation_final),
            run_time=1
        )  # ⏱️ t = 4:03.50
        self.wait(1.5)  # ⏱️ t = 4:04.50
        
        # Shift down P_avg equation to where P(t) equation was
        # self.play(
        #     final_eq.animate.move_to(p_equation_old_pos),
        #     run_time=1
        # )
        # self.wait(0.3)
        
        # --- 37. Fade in "RMS: Root Mean Square" heading ---
        rms_heading = TexText(
            r"RMS: Root Mean Square",
            font_size=40,
            color=WHITE
        )
        rms_heading.fix_in_frame()
        rms_heading.to_edge(UP).to_edge(RIGHT, buff=0.5)
        rms_heading.shift(LEFT * 0.5)
        
        rms_underline = Underline(rms_heading, buff=0.1)
        rms_underline.fix_in_frame()
        rms_heading_group = VGroup(rms_heading, rms_underline)
        
        self.play(FadeIn(rms_heading_group), run_time=1)  # ⏱️ t = 4:06.00
        self.wait(0.5)  # ⏱️ t = 4:07.00
        
        # --- 38. Write "Let V_RMS = V_max/√2" ---
        v_rms_def = Tex(
            r"\text{Let } V_{\text{RMS}} = \frac{V_{\text{max}}}{\sqrt{2}}",
            font_size=36,
            color=WHITE,
            t2c={"V": TEAL, r"V_{\text{RMS}}": TEAL, r"V_{\text{max}}": TEAL}
        )
        v_rms_def.next_to(final_eq, DOWN, buff=0.4)
        v_rms_def.fix_in_frame()
        
        self.play(FadeIn(v_rms_def), run_time=1)  # ⏱️ t = 4:07.50
        self.wait(7.5)  # ⏱️ t = 4:08.50
        
        # --- 39. Shift up P_avg equation below V_RMS equation ---
        p_avg_new_pos = v_rms_def.get_bottom() + DOWN * 0.4
        self.play(
            v_rms_def.animate.next_to(rms_heading_group,DOWN,buff=0.2),
            final_eq.animate.shift(DOWN),
            run_time=1
        )  # ⏱️ t = 4:16.00
        self.wait(0.5)  # ⏱️ t = 4:17.00
        
        # --- 40. Transform P_avg equation to show V_max²/2 × 1/R ---
        p_avg_intermediate = Tex(
            r"\left\langle P(t) \right\rangle_{\text{avg}} = \frac{V_{\text{max}}^2}{2} \times \frac{1}{R}",
            font_size=36,
            color=WHITE,
            t2c={
                "P": GREEN,
                "V": TEAL,
                r"V_{\text{max}}": TEAL
            }
        )
        p_avg_intermediate.move_to(final_eq.get_center())
        p_avg_intermediate.fix_in_frame()
        
        self.play(ReplacementTransform(final_eq, p_avg_intermediate), run_time=1.0)  # ⏱️ t = 4:17.50
        self.wait(1.5)  # ⏱️ t = 4:18.50
        
        # --- 41. FlashAround V_max²/2, then transform to V_RMS²/R ---
        # Try to find V_max²/2 part
        self.play(FlashAround(p_avg_intermediate[10:17]), run_time=0.8)  # ⏱️ t = 4:20.00

        # self.wait(0.3)
        
        # Transform to V_RMS²/R
        p_avg_final = Tex(
            r"\left\langle P(t) \right\rangle_{\text{avg}} = \frac{V_{\text{RMS}}^2}{R}",
            font_size=36,
            color=WHITE,
            t2c={
                "P": GREEN,
                "V": TEAL,
                r"V_{\text{RMS}}": TEAL
            }
        )
        p_avg_final.move_to(p_avg_intermediate.get_center())
        p_avg_final.fix_in_frame()
        
        self.play(ReplacementTransform(p_avg_intermediate, p_avg_final), run_time=1.0)  # ⏱️ t = 4:20.80
        self.wait(5.7)  # ⏱️ t = 4:21.80
        
        # --- 42. Briefly fade in DC formula, then fade out ---
        p_dc_formula = Tex(
            r"P_{\text{DC}} = \frac{V_{\text{DC}}^2}{R}",
            font_size=32,
            color=WHITE,
            t2c={"P": GREEN, "V": TEAL, r"V_{\text{DC}}": TEAL}
        )
        p_dc_formula.next_to(p_avg_final, DOWN, buff=0.3)
        p_dc_formula.fix_in_frame()
        
        self.play(FadeIn(p_dc_formula), run_time=1)  # ⏱️ t = 4:27.50
        self.wait(1.5)  # ⏱️ t = 4:28.50
        self.play(FadeOut(p_dc_formula), run_time=1)  # ⏱️ t = 4:30.00
        self.wait(2)  # ⏱️ t = 4:31.00
        
        # --- 43. Write I_RMS = I_max/√2, then (≡ V_max/(R√2)) ---
        i_rms_def = Tex(
            r"I_{\text{RMS}} = \frac{I_{\text{max}}}{\sqrt{2}}",
            font_size=36,
            color=WHITE,
            t2c={"I": RED_A, r"I_{\text{RMS}}": RED_A, r"I_{\text{max}}": RED_A}
        )
        i_rms_def.next_to(p_avg_final, DOWN, buff=0.3)
        i_rms_def.fix_in_frame()
        
        self.play(FadeIn(i_rms_def), run_time=1)  # ⏱️ t = 4:33.00
        self.wait(2)  # ⏱️ t = 4:34.00
        
        # Write equivalent equation to the right
        i_rms_equiv = Tex(
            r"\left(\equiv \frac{V_{\text{max}}}{R \sqrt{2}}\right)",
            font_size=32,
            color=WHITE,
            t2c={"V": TEAL, r"V_{\text{max}}": TEAL}
        )
        i_rms_equiv.next_to(i_rms_def, RIGHT, buff=0.4)
        i_rms_equiv.fix_in_frame()
        
        self.play(FadeIn(i_rms_equiv), run_time=1)  # ⏱️ t = 4:36.00
        self.wait(2.5)  # ⏱️ t = 4:37.00
        
        # Fade out the equivalent equation
        self.play(FadeOut(i_rms_equiv), run_time=0.5)  # ⏱️ t = 4:39.50
        self.wait(2.5)  # ⏱️ t = 4:40.00
        
        # --- 44. Transform V_RMS equation, reposition equations ---
        # Transform V_RMS equation to remove "Let"
        v_rms_def_no_let = Tex(
            r"V_{\text{RMS}} = \frac{V_{\text{max}}}{\sqrt{2}}",
            font_size=36,
            color=WHITE,
            t2c={"V": TEAL, r"V_{\text{RMS}}": TEAL, r"V_{\text{max}}": TEAL}
        )
        v_rms_def_no_let.move_to(v_rms_def.get_center())
        v_rms_def_no_let.fix_in_frame()
        
        # Store I_RMS position before moving
        i_rms_old_pos = i_rms_def.get_center()
        
        self.play(
            ReplacementTransform(v_rms_def, v_rms_def_no_let),
            i_rms_def.animate.next_to(v_rms_def_no_let, DOWN, buff=0.3),
            p_avg_final.animate.move_to(i_rms_old_pos),
            run_time=1.0
        )  # ⏱️ t = 4:42.50
        self.wait(1.5)  # ⏱️ t = 4:43.50
        
        # --- 45. Write P_avg = I_RMS V_RMS and P_avg = I_RMS^2 R ---
        p_avg_iv = Tex(
            r"\left\langle P(t) \right\rangle_{\text{avg}} = I_{\text{RMS}} V_{\text{RMS}}",
            font_size=36,
            color=WHITE,
            t2c={"P": GREEN, "I": RED_A, r"I_{\text{RMS}}": RED_A, "V": TEAL, r"V_{\text{RMS}}": TEAL}
        )
        p_avg_iv.next_to(p_avg_final, DOWN, buff=0.3)
        p_avg_iv.fix_in_frame()
        
        self.play(FadeIn(p_avg_iv), run_time=1)  # ⏱️ t = 4:45.00
        self.wait(1)  # ⏱️ t = 4:46.00
        
        p_avg_i2r = Tex(
            r"\left\langle P(t) \right\rangle_{\text{avg}} = I_{\text{RMS}}^2 R",
            font_size=36,
            color=WHITE,
            t2c={"P": GREEN, "I": RED_A, r"I_{\text{RMS}}": RED_A}
        )
        p_avg_i2r.next_to(p_avg_iv, DOWN, buff=0.3)
        p_avg_i2r.fix_in_frame()
        
        self.play(FadeIn(p_avg_i2r), run_time=1)  # ⏱️ t = 4:47.00
        self.wait(4)  # ⏱️ t = 4:48.00
        
        # --- 46. FadeInByLetter explanation text ---
        explanation_text = TexText(
            r"An AC voltage's RMS value is \\ the DC voltage that would deliver \\ the same average power to a \\ resistor.",
            font_size=28,
            color=WHITE
        )
        explanation_text.next_to(p_avg_i2r, DOWN, buff=0.4)
        explanation_text.fix_in_frame()
        
        self.play(FadeInByLetter(explanation_text), run_time=3.0)  # ⏱️ t = 4:52.00
        self.wait(6)  # ⏱️ t = 4:55.00
        
        # Fade out explanation
        self.play(FadeOut(explanation_text), run_time=1)  # ⏱️ t = 5:01.00
        self.wait(2.5)  # ⏱️ t = 5:02.00
        
        # --- 47. UK mains electricity text ---
        uk_mains_text = TexText(
            r"UK mains electricity:",
            font_size=36,
            color=WHITE
        )
        uk_mains_text.move_to(explanation_text.get_center())
        uk_mains_text.fix_in_frame()
        
        text_230_v = TexText(
            r"230 V",
            font_size=36,
            color=WHITE
        )
        text_230_v.next_to(uk_mains_text, DOWN, buff=0.3)
        text_230_v.fix_in_frame()
        
        self.play(
            FadeIn(uk_mains_text),
            FadeIn(text_230_v),
            run_time=1
        )  # ⏱️ t = 5:04.50
        # self.wait(1)
        
        # --- 48. Fade in V_RMS = to the left of 230 V ---
        v_rms_equals = TexText(
            r"$V_{\text{RMS}} =$",
            font_size=36,
            color=WHITE,
            t2c={"V": TEAL, r"V_{\text{RMS}}": TEAL}
        )
        v_rms_equals.next_to(text_230_v, LEFT, buff=0.15)
        v_rms_equals.fix_in_frame()
        
        self.play(FadeIn(v_rms_equals), run_time=1)  # ⏱️ t = 5:05.50
        # self.wait(0.5)
        
        # --- 49. Fade out power curve elements, fade in V(t) curve and V_RMS line ---
        # Calculate V_RMS value for the graph
        V_RMS_value = V_max / np.sqrt(2)  # V_RMS = V_max / sqrt(2)
        
        self.play(
            FadeOut(power_curve),
            FadeOut(avg_line),
            FadeOut(avg_label),
            FadeIn(voltage_curve),
            run_time=1
        )  # ⏱️ t = 5:06.50
        
        # Fade in V(t) curve (it was faded out earlier but still exists as a variable)
        # self.wait(0.5)
        
        # Draw line at V_RMS value
        v_rms_line_start = axes.coords_to_point(0, V_RMS_value)
        v_rms_line_end = axes.coords_to_point(2 * PI, V_RMS_value)
        v_rms_line = DashedLine(
            v_rms_line_start,
            v_rms_line_end,
            color=YELLOW,
            stroke_width=3
        )
        v_rms_line.fix_in_frame()
        
        # Label for V_RMS line
        v_rms_label_graph = TexText(
            r"$V_{\text{RMS}}$",
            font_size=32,
            color=WHITE,
            t2c={"V": TEAL, r"V_{\text{RMS}}": TEAL}
        )
        v_rms_label_graph.next_to(v_rms_line, LEFT, buff=0.3)
        v_rms_label_graph.fix_in_frame()
        
        # Format V_RMS value for display (2 decimal places)
        v_rms_value_text = TexText(
            f"${V_RMS_value:.2f}$ V",
            font_size=32,
            color=WHITE
        )
        v_rms_value_text.next_to(v_rms_label_graph, LEFT, buff=0.2)
        v_rms_value_text.fix_in_frame()
        
            # FadeIn(v_rms_value_text),
        self.play(
            DrawBorderThenFill(v_rms_line),
            FadeIn(v_rms_label_graph),
            run_time=1.0
        )  # ⏱️ t = 5:07.50
        self.wait(0.5)  # ⏱️ t = 5:08.50
        
        # Draw line at V_max value (peak)
        v_max_line_start = axes.coords_to_point(0, V_max)
        v_max_line_end = axes.coords_to_point(2 * PI, V_max)
        v_max_line = DashedLine(
            v_max_line_start,
            v_max_line_end,
            color=YELLOW,
            stroke_width=3
        )
        v_max_line.fix_in_frame()
        
        # Label for V_max line
        v_max_label_graph = TexText(
            r"$V_{\text{max}}$",
            font_size=32,
            color=WHITE,
            t2c={"V": TEAL, r"V_{\text{max}}": TEAL}
        )
        v_max_label_graph.next_to(axes.c2p(0, V_max), LEFT, buff=0.3)
        v_max_label_graph.fix_in_frame()
        
        self.play(
            DrawBorderThenFill(v_max_line),
            FadeIn(v_max_label_graph),
            run_time=1.0
        )  # ⏱️ t = 5:09.00
        self.wait(3)  # ⏱️ t = 5:10.00
        self.play(
            FadeOut(v_max_line),
            FadeOut(v_max_label_graph),
            run_time=1.0
        )  # ⏱️ t = 5:13.00
        self.wait(20)  # ⏱️ t = 5:14.00
        
        # --- 50. Fade out various elements ---
        self.play(
            FadeOut(uk_mains_text),
            FadeOut(v_rms_equals),
            FadeOut(text_230_v),
            FadeOut(ac_source_symbol),
            FadeOut(loop_wires),
            FadeOut(resistor),
            FadeOut(rms_heading_group),
            FadeOut(v_rms_line),
            FadeOut(v_rms_label_graph),
            # FadeOut(v_max_line),
            # FadeOut(v_max_label_graph),
            FadeOut(p_avg_final),
            FadeOut(p_avg_iv),
            FadeOut(p_avg_i2r),
            FadeOut(v_rms_def_no_let),
            FadeOut(i_rms_def),
            run_time=1.0
        )  # ⏱️ t = 5:34.00
        # self.wait(0.5)
        
        # --- 51. Shift graph up to be vertically central ---
        # Calculate shift needed to center graph vertically
        graph_center_y = axes.get_center()[1]
        target_y = 0  # Center of screen
        shift_up = target_y - graph_center_y
        
        # Group all graph-related elements (including vertical lines which use always_redraw)
        graph_elements = [
            axes, x_label, y_label_vip, voltage_curve
        ]
        
        # Note: vertical_line and power_vertical_line use always_redraw, so they'll update automatically
        # But we should shift them manually to match
            # vertical_line.animate.shift(UP * shift_up),
            # power_vertical_line.animate.shift(UP * shift_up),
        self.play(
            *[mob.animate.shift(UP * shift_up) for mob in graph_elements],
            run_time=1.0
        )  # ⏱️ t = 5:35.00
        self.wait(0.5)  # ⏱️ t = 5:36.00
        
        # --- 52. Fade back in I(t) and P(t) curves, glowdots, and lines ---
        # Recreate curves at new graph position (axes have been shifted)
        # R and I_max values should still be the same
        R = 2
        I_max = V_max / R  # 1.5 / 2 = 0.75
        
        def current_func(t):
            return I_max * np.sin(t)
        
        # Create I(t) curve on the shifted axes
        current_curve = axes.get_graph(
            current_func,
            x_range=[0, 2 * PI],
            color=RED_A,
            stroke_width=4
        )
        current_curve.fix_in_frame()
        
        # Define power function: P(t) = V_max^2/R * sin^2(t)
        P_max = (V_max ** 2) / R  # Maximum power
        
        def power_func(t):
            return P_max * (np.sin(t) ** 2)
        
        # Create P(t) curve on the shifted axes
        power_curve = axes.get_graph(
            power_func,
            x_range=[0, 2 * PI],
            color=GREEN,
            stroke_width=4
        )
        power_curve.fix_in_frame()
        
        # Now fade them in
        self.play(
            FadeIn(current_curve),
            FadeIn(power_curve),
            run_time=1
        )  # ⏱️ t = 5:36.50
        
        # Reset time tracker and dots to origin
        time_tracker.set_value(0.0)
        previous_t_graph[0] = 0.0
        previous_t_graph_current[0] = 0.0
        previous_t_graph_power[0] = 0.0
        current_t_graph[0] = 0.0
        
        # Move dots to starting position at new shifted location
        origin = axes.coords_to_point(0, 0)
        voltage_dot.move_to(origin)
        current_dot.move_to(origin)
        power_dot.move_to(origin)
        
        # Clear and re-initialize trails
        voltage_trail.traced_points = []
        voltage_trail.time = 0.0
        voltage_trail.set_points_as_corners([voltage_dot.get_center()])
        
        current_trail.traced_points = []
        current_trail.time = 0.0
        current_trail.set_points_as_corners([current_dot.get_center()])
        
        power_trail.traced_points = []
        power_trail.time = 0.0
        power_trail.set_points_as_corners([power_dot.get_center()])
        
        # Re-add trails and vertical lines
        self.add(voltage_trail, current_trail, power_trail, vertical_line, power_vertical_line)
        
        # --- 53. Fade in "Summary" heading at top ---
        summary_heading = TexText(
            r"Summary",
            font_size=48,
            color=WHITE
        )
        summary_heading.fix_in_frame()
        summary_heading.to_edge(UP, buff=0.2)
        summary_heading.shift(1*LEFT)
        
        summary_underline = Underline(summary_heading, buff=0.1)
        summary_underline.fix_in_frame()
        summary_heading_group = VGroup(summary_heading, summary_underline)
        
        # Fade in glowdots
        self.play(
            FadeIn(voltage_dot),
            FadeIn(current_dot),
            FadeIn(power_dot),
            FadeIn(summary_heading_group),
            run_time=1
        )  # ⏱️ t = 5:37.50
        
        # Restart updater
        updater_dummy.add_updater(update_all_three_dots)
        
        # self.wait(0.5)
        

        self.wait(0.5)  # ⏱️ t = 5:38.50
        
        # --- 54. Fade in "Resistive AC Circuit" heading and equations ---
        resistive_heading = TexText(
            r"Resistive AC Circuit",
            font_size=40,
            color=WHITE
        )
        resistive_heading.fix_in_frame()
        resistive_heading.to_edge(UP,buff=0.2).to_edge(RIGHT, buff=0.5)
        resistive_heading.shift(LEFT * 0.5)
        
        resistive_underline = Underline(resistive_heading, buff=0.1)
        resistive_underline.fix_in_frame()
        resistive_heading_group = VGroup(resistive_heading, resistive_underline)
        
        self.play(FadeIn(resistive_heading_group), run_time=1)  # ⏱️ t = 5:39.00
        self.wait(0.5)  # ⏱️ t = 5:40.00
        
        # V(t) equation
        v_eq_summary = Tex(
            r"V(t) = V_{\text{max}}\sin(\omega t)",
            font_size=36,
            color=WHITE,
            t2c={"V": TEAL, r"V_{\text{max}}": TEAL}
        )
        v_eq_summary.next_to(resistive_heading_group, DOWN, buff=0.4)
        v_eq_summary.fix_in_frame()
        
        self.play(FadeIn(v_eq_summary), run_time=1)  # ⏱️ t = 5:40.50
        self.wait(0.5)  # ⏱️ t = 5:41.50
        
        # I(t) equation
        i_eq_summary = Tex(
            r"I(t) = \frac{V_{\text{max}}}{R}\sin(\omega t)",
            font_size=36,
            color=WHITE,
            t2c={"V": TEAL, r"V_{\text{max}}": TEAL, "I": RED_A}
        )
        i_eq_summary.next_to(v_eq_summary, DOWN, buff=0.3)
        i_eq_summary.fix_in_frame()
        
        self.play(FadeIn(i_eq_summary), run_time=1)  # ⏱️ t = 5:42.00
        self.wait(0.5)  # ⏱️ t = 5:43.00
        
        # P(t) equation
        p_eq_summary = Tex(
            r"P(t) = \frac{V_{\text{max}}^2}{R}\sin^2(\omega t)",
            font_size=36,
            color=WHITE,
            t2c={"P": GREEN, "V": TEAL, r"V_{\text{max}}": TEAL}
        )
        p_eq_summary.next_to(i_eq_summary, DOWN, buff=0.3)
        p_eq_summary.fix_in_frame()
        
        self.play(FadeIn(p_eq_summary), run_time=1)  # ⏱️ t = 5:43.50
        self.wait(5.5)  # ⏱️ t = 5:44.50
        
        # --- 55. "Average Power" heading and equations ---
        avg_power_heading_summary = TexText(
            r"Average Power",
            font_size=40,
            color=WHITE
        )
        avg_power_heading_summary.next_to(p_eq_summary, DOWN, buff=0.3)
        avg_power_heading_summary.fix_in_frame()
        
        avg_power_underline_summary = Underline(avg_power_heading_summary, buff=0.1)
        avg_power_underline_summary.fix_in_frame()
        avg_power_heading_group_summary = VGroup(avg_power_heading_summary, avg_power_underline_summary)
        
        self.play(FadeIn(avg_power_heading_group_summary), run_time=1)  # ⏱️ t = 5:50.00
        self.wait(2)  # ⏱️ t = 5:51.00
        
        # First equation: ⟨P(t)⟩_avg = V_RMS²/R
        p_avg_eq1 = Tex(
            r"\left\langle P(t) \right\rangle_{\text{avg}} = \frac{V_{\text{RMS}}^2}{R}",
            font_size=36,
            color=WHITE,
            t2c={"P": GREEN, "V": TEAL, r"V_{\text{RMS}}": TEAL}
        )
        p_avg_eq1.next_to(avg_power_heading_group_summary, DOWN, buff=0.4)
        p_avg_eq1.fix_in_frame()
        
        self.play(FadeIn(p_avg_eq1), run_time=1)  # ⏱️ t = 5:53.00
        self.wait(0.5)  # ⏱️ t = 5:54.00
        
        # Second equation: = I_RMS V_RMS (aligned with = sign)
        # Find the = sign position in the first equation
        # The = sign is typically around the middle-left part of the equation
        # We'll align by matching the left edge of the = sign
        p_avg_eq2 = Tex(
            r"= I_{\text{RMS}} V_{\text{RMS}}",
            font_size=36,
            color=WHITE,
            t2c={"I": RED_A, r"I_{\text{RMS}}": RED_A, "V": TEAL, r"V_{\text{RMS}}": TEAL}
        )
        # Position below first equation
        p_avg_eq2.next_to(p_avg_eq1, DOWN, buff=0.2)
        # Align = signs by matching the x-coordinate of the = sign
        # Estimate: = sign is typically at index 1-2 in the equation
        equals_x = p_avg_eq1[9].get_center()  # Approximate = sign position
        
        # Align the = sign of second equation
        p_avg_eq2.shift(RIGHT * (equals_x - p_avg_eq2.get_left()[0] - 0.3))
        p_avg_eq2.fix_in_frame()
        p_avg_eq2.shift(0.18*RIGHT)
        
        self.play(FadeIn(p_avg_eq2), run_time=1)  # ⏱️ t = 5:54.50
        self.wait(0.5)  # ⏱️ t = 5:55.50
        
        # Third equation: = I_RMS² R (aligned with = sign)
        p_avg_eq3 = Tex(
            r"= I_{\text{RMS}}^2 R",
            font_size=36,
            color=WHITE,
            t2c={"I": RED_A, r"I_{\text{RMS}}": RED_A}
        )
        p_avg_eq3.next_to(p_avg_eq2, DOWN, buff=0.2)
        # Align = sign with previous equations
        p_avg_eq3.shift(RIGHT * (equals_x - p_avg_eq3.get_left()[0] - 0.3)).shift(0.18*RIGHT)
        p_avg_eq3.fix_in_frame()
        
        self.play(FadeIn(p_avg_eq3), run_time=1)  # ⏱️ t = 5:56.00
        self.wait(1)  # ⏱️ t = 5:57.00
        
        # --- 56. Write "where" clause ---
        where_clause = TexText(
            r"$V_{\text{RMS}} = \frac{V_{\text{max}}}{\sqrt{2}}$, $I_{\text{RMS}} = \frac{I_{\text{max}}}{\sqrt{2}}$",
            font_size=36,
            color=WHITE,
            t2c={"V": TEAL, r"V_{\text{RMS}}": TEAL, r"V_{\text{max}}": TEAL, "I": RED_A, r"I_{\text{RMS}}": RED_A, r"I_{\text{max}}": RED_A}
        )
        where_clause.next_to(p_avg_eq3, DOWN, buff=0.6).shift(0.8*LEFT)
        where_clause.fix_in_frame()

        where_clause2 = TexText(
            r"where:",
            font_size=36,
            color=WHITE,
        ).next_to(where_clause,UP,buff=0.15).shift(1.4*LEFT)
        
        self.play(FadeIn(where_clause),FadeIn(where_clause2), run_time=1.5)  # ⏱️ t = 5:58.00
        self.wait(16.0)  # Long pause  # ⏱️ t = 5:59.50
        self.play(FlashAround(p_avg_eq1),FlashAround(p_avg_eq2),FlashAround(p_avg_eq3))  # ⏱️ t = 6:15.50
        self.wait(7)  # ⏱️ t = 6:16.50
        # --- 57. Pause animation, remove glowdots and tails ---
        updater_dummy.clear_updaters()
        voltage_dot.clear_updaters()
        
        self.play(
            FadeOut(voltage_dot),
            FadeOut(current_dot),
            FadeOut(power_dot),
            run_time=1
        )  # ⏱️ t = 6:23.50
        
        # Remove trails and vertical lines
        self.remove(voltage_trail, current_trail, power_trail, vertical_line, power_vertical_line)
        # self.wait(0.5)
        
        # --- 58. Fade in "But what if V(t) and I(t) were not aligned?" ---
        but_what_if_text = TexText(
            r"But what if $V(t)$ and $I(t)$ were not aligned?",
            font_size=36,
            color=WHITE,
            t2c={"V": TEAL, "I": RED_A}
        )
        but_what_if_text.next_to(axes, DOWN, buff=0.5)
        but_what_if_text.fix_in_frame()
        
        self.play(FadeInByLetter(but_what_if_text), run_time=1.5)  # ⏱️ t = 6:24.50
        self.wait(0.5)  # ⏱️ t = 6:26.00
        
        # --- 59. Animate phase shift from 0 to π/2 and recalculate power ---
        # Phase shift tracker
        phase_shift_tracker = ValueTracker(0.0)
        
        # Updated current function with phase shift
        def current_func_phased(t, phi):
            return I_max * np.sin(t + phi)
        
        # Updated power function with phase shift
        # P(t) = V(t) * I(t) = V_max * sin(ωt) * I_max * sin(ωt + φ)
        # Using identity: sin(A) * sin(B) = 0.5[cos(A-B) - cos(A+B)]
        # P(t) = V_max * I_max * 0.5[cos(φ) - cos(2ωt + φ)]
        def power_func_phased(t, phi):
            return V_max * I_max * 0.5 * (np.cos(phi) - np.cos(2 * t + phi))
        
        # Create new current curve with phase shift (will be updated)
        current_curve_phased = axes.get_graph(
            lambda t: current_func_phased(t, 0),
            x_range=[0, 2 * PI],
            color=RED_A,
            stroke_width=4
        )
        current_curve_phased.fix_in_frame()
        
        # Create new power curve with phase shift (will be updated)
        power_curve_phased = axes.get_graph(
            lambda t: power_func_phased(t, 0),
            x_range=[0, 2 * PI],
            color=GREEN,
            stroke_width=4
        )
        power_curve_phased.fix_in_frame()
        
        # Updater for current and power curves as phase shifts
        def update_curves_with_phase(mob, dt):
            phi = phase_shift_tracker.get_value()
            # Update current curve
            new_current = axes.get_graph(
                lambda t: current_func_phased(t, phi),
                x_range=[0, 2 * PI],
                color=RED_A,
                stroke_width=4
            )
            new_current.fix_in_frame()
            current_curve_phased.become(new_current)
            
            # Update power curve
            new_power = axes.get_graph(
                lambda t: power_func_phased(t, phi),
                x_range=[0, 2 * PI],
                color=GREEN,
                stroke_width=4
            )
            new_power.fix_in_frame()
            power_curve_phased.become(new_power)
        
        # Note: The updater will be called during the animation to update curves continuously
        
        # Fade out old curves, fade in new ones
        self.play(
            FadeOut(current_curve),
            FadeOut(power_curve),
            FadeIn(current_curve_phased),
            FadeIn(power_curve_phased),
            run_time=1
        )  # ⏱️ t = 6:26.50
        
        # Add updater to update curves as phase shifts
        phase_updater_dummy = Dot().set_opacity(0)
        self.add(phase_updater_dummy)
        phase_updater_dummy.add_updater(update_curves_with_phase)
        
        # Animate phase shift from 0 to π/2 over 3 seconds
        self.play(
            phase_shift_tracker.animate.set_value(PI / 2),
            run_time=4.0
        )  # ⏱️ t = 6:27.50
        
        # Remove updater
        phase_updater_dummy.clear_updaters()
        self.remove(phase_updater_dummy)
        
        # --- Add glowdots and trails for phased curves ---
        # Current phase is PI/2
        current_phi = PI / 2
        
        # Create glowdots at origin
        origin_phased = axes.coords_to_point(0, 0)
        voltage_dot_phased = GlowDot(radius=0.3, color=TEAL, glow_factor=3.0)
        voltage_dot_phased.move_to(origin_phased)
        voltage_dot_phased.fix_in_frame()
        
        current_dot_phased = GlowDot(radius=0.3, color=RED_A, glow_factor=3.0)
        current_dot_phased.move_to(origin_phased)
        current_dot_phased.fix_in_frame()
        
        power_dot_phased = GlowDot(radius=0.3, color=GREEN, glow_factor=3.0)
        power_dot_phased.move_to(origin_phased)
        power_dot_phased.fix_in_frame()
        
        # Create trails
        voltage_trail_phased = TracingTail(
            voltage_dot_phased,
            time_traced=3.0,
            stroke_width=(0, 5),
            stroke_opacity=(0, 1),
        )
        voltage_trail_phased.fix_in_frame()
        
        current_trail_phased = TracingTail(
            current_dot_phased,
            time_traced=3.0,
            stroke_width=(0, 5),
            stroke_opacity=(0, 1),
        )
        current_trail_phased.fix_in_frame()
        
        power_trail_phased = TracingTail(
            power_dot_phased,
            time_traced=3.0,
            stroke_width=(0, 5),
            stroke_opacity=(0, 1),
        )
        power_trail_phased.fix_in_frame()
        
        # Time tracker for phased animation
        time_tracker_phased = ValueTracker(0.0)
        omega_phased = 2 * PI / 8.0  # Same rate as before
        
        # Track wrap-around
        previous_t_graph_v_phased = [0.0]
        previous_t_graph_i_phased = [0.0]
        previous_t_graph_p_phased = [0.0]
        
        # Updater for all three phased dots
        def update_all_three_dots_phased(mob, dt):
            time_tracker_phased.increment_value(dt)
            t_graph = (omega_phased * time_tracker_phased.get_value()) % (2 * PI)
            
            # Update V(t) dot (no phase shift)
            V = voltage_func(t_graph)
            voltage_dot_phased.move_to(axes.coords_to_point(t_graph, V))
            
            # Update I(t) dot (with phase shift)
            I = current_func_phased(t_graph, current_phi)
            current_dot_phased.move_to(axes.coords_to_point(t_graph, I))
            
            # Update P(t) dot (with phase shift)
            P = power_func_phased(t_graph, current_phi)
            power_dot_phased.move_to(axes.coords_to_point(t_graph, P))
            
            # Detect wrap-around for voltage trail
            if previous_t_graph_v_phased[0] > (2 * PI - 0.5) and t_graph < 0.5:
                voltage_trail_phased.traced_points = []
                voltage_trail_phased.time = 0.0
                voltage_trail_phased.set_points_as_corners([voltage_dot_phased.get_center()])
            
            # Detect wrap-around for current trail
            if previous_t_graph_i_phased[0] > (2 * PI - 0.5) and t_graph < 0.5:
                current_trail_phased.traced_points = []
                current_trail_phased.time = 0.0
                current_trail_phased.set_points_as_corners([current_dot_phased.get_center()])
            
            # Detect wrap-around for power trail
            if previous_t_graph_p_phased[0] > (2 * PI - 0.5) and t_graph < 0.5:
                power_trail_phased.traced_points = []
                power_trail_phased.time = 0.0
                power_trail_phased.set_points_as_corners([power_dot_phased.get_center()])
            
            previous_t_graph_v_phased[0] = t_graph
            previous_t_graph_i_phased[0] = t_graph
            previous_t_graph_p_phased[0] = t_graph
        
        # Initialize trails
        voltage_trail_phased.set_points_as_corners([voltage_dot_phased.get_center()])
        current_trail_phased.set_points_as_corners([current_dot_phased.get_center()])
        power_trail_phased.set_points_as_corners([power_dot_phased.get_center()])
        
        # Add trails and fade in glowdots
        self.add(voltage_trail_phased, current_trail_phased, power_trail_phased)
        self.play(
            FadeIn(voltage_dot_phased),
            FadeIn(current_dot_phased),
            FadeIn(power_dot_phased),
            run_time=1
        )  # ⏱️ t = 6:32.30
        
        # Start updater
        updater_dummy_phased = Dot().set_opacity(0)
        self.add(updater_dummy_phased)
        updater_dummy_phased.add_updater(update_all_three_dots_phased)
        
        # Run animation for 13.5 seconds
        self.wait(11.5)  # ⏱️ t = 6:33.10
        
        # Stop animation and fade out glowdots
        updater_dummy_phased.clear_updaters()
        self.remove(updater_dummy_phased)
        
        self.play(
            FadeOut(voltage_dot_phased),
            FadeOut(current_dot_phased),
            FadeOut(power_dot_phased),
            run_time=1
        )  # ⏱️ t = 6:46.60
        
        # Remove trails
        self.remove(voltage_trail_phased, current_trail_phased, power_trail_phased)
        
        # --- 60. Fade in "We need Phasors" ---
        we_need_phasors_text = TexText(
            r"We need Phasors",
            font_size=36,
            color=WHITE
        )
        we_need_phasors_text.next_to(but_what_if_text, DOWN, buff=0.3)
        we_need_phasors_text.fix_in_frame()
        
        self.play(FadeIn(we_need_phasors_text), run_time=1)  # ⏱️ t = 6:45.00
        self.wait(2.0)  # ⏱️ t = 6:46.00
        
        # --- 61. Fade out "But what if", fade in "Next Lecture:", transform text ---
        next_lecture_text = TexText(
            r"Next Lecture:",
            font_size=36,
            color=WHITE
        )
        next_lecture_text.next_to(we_need_phasors_text, UP, buff=0.3)
        next_lecture_text.fix_in_frame()
        
        phasors_text = TexText(
            r"Phasors",
            font_size=48,
            color=WHITE
        )
        phasors_text.move_to(we_need_phasors_text.get_center())
        phasors_text.fix_in_frame()
        
        self.play(
            FadeOut(but_what_if_text),
            FadeIn(next_lecture_text),
            ReplacementTransform(we_need_phasors_text, phasors_text),
            run_time=1.0
        )  # ⏱️ t = 6:48.00
        self.wait(0.5)  # ⏱️ t = 6:49.00
        
        # --- 62. Animate phase shift back to 0 ---
        # Re-add updater
        phase_updater_dummy = Dot().set_opacity(0)
        self.add(phase_updater_dummy)
        phase_updater_dummy.add_updater(update_curves_with_phase)
        
        # Animate phase shift from π/2 back to 0 over 3 seconds
        self.play(
            phase_shift_tracker.animate.set_value(0.0),
            run_time=4.0
        )  # ⏱️ t = 6:49.50
        
        # Remove updater
        phase_updater_dummy.clear_updaters()
        self.remove(phase_updater_dummy)
        
        self.wait(1)  # ⏱️ t = 6:53.50
        
        # --- 63. Fade out everything ---
        all_remaining_objects = [
            axes, x_label, y_label_vip, voltage_curve, current_curve_phased, power_curve_phased,
            summary_heading_group, resistive_heading_group,
            v_eq_summary, i_eq_summary, p_eq_summary,
            avg_power_heading_group_summary, p_avg_eq1, p_avg_eq2, p_avg_eq3,
            where_clause, where_clause2, next_lecture_text, phasors_text
        ]
        
        self.play(
            *[FadeOut(mob) for mob in all_remaining_objects],
            run_time=1.0
        )  # ⏱️ t = 6:54.50
        self.wait(0.5)  # ⏱️ t = 6:55.50

        