from manimlib import *
import numpy as np
from manimlib.mobject.geometry import DashedLine
from manimlib.mobject.geometry import GlowDot
from manimlib.utils.rate_functions import linear


class RC4(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        self.camera.frame.set_focal_distance(100)
        
        # Color definitions
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        metallic_silver = "#808080"
        
        # Initial values
        v0_value = 3.0  # Battery voltage
        initial_r = 1.0  # Resistance in Ohms
        initial_c = 1.0  # Capacitance in Farads
        rc_value = initial_r * initial_c  # τ = RC
        
        # Create ValueTrackers for R and C
        r_tracker = ValueTracker(initial_r)
        c_tracker = ValueTracker(initial_c)
        t_tracker = ValueTracker(0.0)
        
        # Fade in "Charging" title at the top
        charging_title = TexText("Charging", font_size=48, color=WHITE)
        charging_title.fix_in_frame()
        charging_title.move_to(np.array([0, 3.5, 0]))
        self.play(FadeInByLetter(charging_title), run_time=1.5)
        self.wait(0.5)
        
        # Create four graphs in a 2x2 grid
        graph_width = 2.5
        graph_height = 1.8
        
        # Graph positions (2x2 grid)
        graph_spacing_x = 3.5
        graph_spacing_y = 2.5
        graph_origins = [
            np.array([-graph_spacing_x/2, graph_spacing_y/2, 0]),  # Q(t) upper left
            np.array([graph_spacing_x/2, graph_spacing_y/2, 0]),   # V(t) upper right
            np.array([-graph_spacing_x/2, -graph_spacing_y/2, 0]), # I(t) lower left
            np.array([graph_spacing_x/2, -graph_spacing_y/2, 0])   # U(t) lower right
        ]
        
        # Create axes for each graph
        axes_list = []
        for i, origin in enumerate(graph_origins):
            axes = Axes(
                x_range=[0, 5, 5],
                y_range=[0, 3.5, 3.5],
                width=graph_width,
                height=graph_height,
                x_axis_config={"include_tip": True, "include_numbers": False},
                y_axis_config={"include_tip": True, "include_numbers": False},
            )
            axes.fix_in_frame()
            axes.move_to(origin)
            axes_list.append(axes)
        
        qt_axes, vt_axes, it_axes, ut_axes = axes_list
        
        # Functions for each graph (will be updated with R and C)
        def qt_function(t, r_val, c_val):
            q0 = c_val * v0_value
            rc = r_val * c_val
            return q0 * (1 - np.exp(-t / rc))
        
        def vt_function(t, r_val, c_val):
            rc = r_val * c_val
            return v0_value * (1 - np.exp(-t / rc))
        
        def it_function(t, r_val, c_val):
            rc = r_val * c_val
            i0 = v0_value / r_val
            return i0 * np.exp(-t / rc)
        
        def ut_function(t, r_val, c_val):
            q0 = c_val * v0_value
            u0 = 0.5 * q0 * v0_value
            rc = r_val * c_val
            return u0 * (1 - np.exp(-t / rc))**2
        
        # Create initial graphs
        qt_graph_initial = qt_axes.get_graph(
            lambda t: qt_function(t, initial_r, initial_c),
            x_range=[0, 5],
            color=vibrant_red,
            stroke_width=3
        )
        qt_graph_initial.fix_in_frame()
        
        vt_graph_initial = vt_axes.get_graph(
            lambda t: vt_function(t, initial_r, initial_c),
            x_range=[0, 5],
            color=TEAL,
            stroke_width=3
        )
        vt_graph_initial.fix_in_frame()
        
        it_graph_initial = it_axes.get_graph(
            lambda t: it_function(t, initial_r, initial_c),
            x_range=[0, 5],
            color=RED_A,
            stroke_width=3
        )
        it_graph_initial.fix_in_frame()
        
        ut_graph_initial = ut_axes.get_graph(
            lambda t: ut_function(t, initial_r, initial_c),
            x_range=[0, 5],
            color=YELLOW,
            stroke_width=3
        )
        ut_graph_initial.fix_in_frame()
        
        # Equations above each graph
        q_eq = Tex(r"Q(t) = Q_0 \left(1 - e^{-\frac{t}{\tau}}\right)", font_size=28, color=WHITE)
        q_eq.fix_in_frame()
        q_eq[0:2].set_color(vibrant_red)  # Q(t)
        q_eq[2].set_color(PURPLE_A)  # t
        q_eq[5:7].set_color(vibrant_red)  # Q_0
        q_eq[12].set_color(PURPLE_A)  # t
        q_eq.next_to(qt_axes, UP, buff=0.3)
        
        v_eq = Tex(r"V(t) = V_0 \left(1 - e^{-\frac{t}{\tau}}\right)", font_size=28, color=WHITE)
        v_eq.fix_in_frame()
        v_eq[0:2].set_color(TEAL)  # V(t)
        v_eq[2].set_color(PURPLE_A)  # t
        v_eq[5:7].set_color(TEAL)  # V_0
        v_eq[12].set_color(PURPLE_A)  # t
        v_eq.next_to(vt_axes, UP, buff=0.3)
        
        i_eq = Tex(r"I(t) = I_0 e^{-\frac{t}{\tau}}", font_size=28, color=WHITE)
        i_eq.fix_in_frame()
        i_eq[0:2].set_color(RED_A)  # I(t)
        i_eq[2].set_color(PURPLE_A)  # t
        i_eq[4:6].set_color(RED_A)  # I_0
        i_eq[9].set_color(PURPLE_A)  # t
        i_eq.next_to(it_axes, UP, buff=0.3)
        
        u_eq = Tex(r"U(t) = U_0 \left(1 - e^{-\frac{t}{\tau}}\right)^2", font_size=28, color=WHITE)
        u_eq.fix_in_frame()
        u_eq[0:2].set_color(YELLOW)  # U(t)
        u_eq[2].set_color(PURPLE_A)  # t
        u_eq[4:6].set_color(YELLOW)  # U_0
        u_eq[11].set_color(PURPLE_A)  # t
        u_eq.next_to(ut_axes, UP, buff=0.3)
        
        # Animate in graphs and equations
        self.play(
            DrawBorderThenFill(qt_axes),
            DrawBorderThenFill(vt_axes),
            DrawBorderThenFill(it_axes),
            DrawBorderThenFill(ut_axes),
            DrawBorderThenFill(qt_graph_initial),
            DrawBorderThenFill(vt_graph_initial),
            DrawBorderThenFill(it_graph_initial),
            DrawBorderThenFill(ut_graph_initial),
            FadeInByLetter(q_eq),
            FadeInByLetter(v_eq),
            FadeInByLetter(i_eq),
            FadeInByLetter(u_eq),
            run_time=2.0
        )
        self.wait(0.5)
        
        # Create maximum value measurelines and labels for each graph
        # These will be updated with R and C
        def create_q0_measureline(r_val, c_val):
            q0 = c_val * v0_value
            max_q_point = qt_axes.coords_to_point(5.0, q0)
            y_axis_start = qt_axes.coords_to_point(0, q0)
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_q_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("Q_0", font_size=20, color=WHITE)
            label.fix_in_frame()
            label[0:2].set_color(vibrant_red)
            label.next_to(dashed_line, LEFT, buff=0.15)
            return dashed_line, label, q0
        
        def create_v0_measureline(r_val, c_val):
            max_v_point = vt_axes.coords_to_point(5.0, v0_value)
            y_axis_start = vt_axes.coords_to_point(0, v0_value)
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_v_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("V_0", font_size=20, color=WHITE)
            label.fix_in_frame()
            label[0:2].set_color(TEAL)
            label.next_to(dashed_line, LEFT, buff=0.15)
            return dashed_line, label
        
        def create_i0_measureline(r_val, c_val):
            i0 = v0_value / r_val
            max_i_point = it_axes.coords_to_point(0, i0)
            y_axis_start = it_axes.coords_to_point(0, 0)
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_i_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("I_0", font_size=20, color=WHITE)
            label.fix_in_frame()
            label[0:2].set_color(RED_A)
            label.next_to(dashed_line, LEFT, buff=0.15)
            return dashed_line, label, i0
        
        def create_u0_measureline(r_val, c_val):
            q0 = c_val * v0_value
            u0 = 0.5 * q0 * v0_value
            max_u_point = ut_axes.coords_to_point(5.0, u0)
            y_axis_start = ut_axes.coords_to_point(0, u0)
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_u_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("U_0", font_size=20, color=WHITE)
            label.fix_in_frame()
            label[0:2].set_color(YELLOW)
            label.next_to(dashed_line, LEFT, buff=0.15)
            return dashed_line, label, u0
        
        # Create initial measurelines
        q0_dashed, q0_label, q0_val = create_q0_measureline(initial_r, initial_c)
        v0_dashed, v0_label = create_v0_measureline(initial_r, initial_c)
        i0_dashed, i0_label, i0_val = create_i0_measureline(initial_r, initial_c)
        u0_dashed, u0_label, u0_val = create_u0_measureline(initial_r, initial_c)
        
        self.play(
            DrawBorderThenFill(q0_dashed),
            FadeInByLetter(q0_label),
            DrawBorderThenFill(v0_dashed),
            FadeInByLetter(v0_label),
            DrawBorderThenFill(i0_dashed),
            FadeInByLetter(i0_label),
            DrawBorderThenFill(u0_dashed),
            FadeInByLetter(u0_label),
            run_time=1.5
        )
        self.wait(0.5)
        
        # Write t = ... (updater) below "Charging" title
        t_label_pos = charging_title.get_center() + np.array([0, -0.6, 0])
        t_updater = always_redraw(lambda: Tex(
            f"t = {t_tracker.get_value():.2f}",
            font_size=32,
            color=WHITE
        ).move_to(t_label_pos))
        t_updater.fix_in_frame()
        t_updater[0].set_color(PURPLE_A)  # t
        
        t_updater_initial = t_updater.copy()
        self.play(FadeInByLetter(t_updater_initial), run_time=1.0)
        self.wait(0.5)
        
        # Write τ = RC below t
        tau_equals_rc = Tex(r"\tau = RC", font_size=32, color=WHITE)
        tau_equals_rc.fix_in_frame()
        tau_equals_rc[0].set_color(GREEN)  # τ
        tau_equals_rc[2].set_color(PURPLE)  # R
        tau_equals_rc[3].set_color(BLUE_B)  # C
        tau_equals_rc.next_to(t_updater_initial, DOWN, buff=0.3)
        self.play(FadeInByLetter(tau_equals_rc), run_time=1.0)
        self.wait(1.0)
        
        # Replace t_updater with live version
        self.add(t_updater)
        self.remove(t_updater_initial)
        self.wait(0.5)
        
        # Fade in glowdots at t=0 on each graph
        qt_glowdot = GlowDot(
            center=qt_axes.coords_to_point(0, 0),
            radius=0.1,
            color=WHITE,
            glow_factor=2.0
        )
        qt_glowdot.fix_in_frame()
        
        vt_glowdot = GlowDot(
            center=vt_axes.coords_to_point(0, 0),
            radius=0.1,
            color=WHITE,
            glow_factor=2.0
        )
        vt_glowdot.fix_in_frame()
        
        it_glowdot = GlowDot(
            center=it_axes.coords_to_point(0, it_function(0, initial_r, initial_c)),
            radius=0.1,
            color=WHITE,
            glow_factor=2.0
        )
        it_glowdot.fix_in_frame()
        
        ut_glowdot = GlowDot(
            center=ut_axes.coords_to_point(0, 0),
            radius=0.1,
            color=WHITE,
            glow_factor=2.0
        )
        ut_glowdot.fix_in_frame()
        
        self.play(
            FadeIn(qt_glowdot),
            FadeIn(vt_glowdot),
            FadeIn(it_glowdot),
            FadeIn(ut_glowdot),
            run_time=0.8
        )
        self.wait(0.5)
        
        # Show time iterating and glowdots moving
        def update_glowdots_and_time(mob, alpha: float):
            max_t = 5.0
            current_t = max_t * alpha
            t_tracker.set_value(current_t)
            rc = r_tracker.get_value() * c_tracker.get_value()
            
            # Update glowdot positions
            qt_glowdot.move_to(qt_axes.coords_to_point(
                current_t, qt_function(current_t, r_tracker.get_value(), c_tracker.get_value())
            ))
            vt_glowdot.move_to(vt_axes.coords_to_point(
                current_t, vt_function(current_t, r_tracker.get_value(), c_tracker.get_value())
            ))
            it_glowdot.move_to(it_axes.coords_to_point(
                current_t, it_function(current_t, r_tracker.get_value(), c_tracker.get_value())
            ))
            ut_glowdot.move_to(ut_axes.coords_to_point(
                current_t, ut_function(current_t, r_tracker.get_value(), c_tracker.get_value())
            ))
        
        # Animate up to τ
        dummy_time = Dot().set_opacity(0)
        self.add(dummy_time)
        self.play(
            UpdateFromAlphaFunc(dummy_time, update_glowdots_and_time),
            rate_func=linear,
            run_time=2.0
        )
        self.remove(dummy_time)
        
        # At τ, draw vertical dashed lines, horizontal lines, and labels
        rc = r_tracker.get_value() * c_tracker.get_value()
        tau_value = rc
        
        # Q(t) graph at τ
        q_tau = qt_function(tau_value, r_tracker.get_value(), c_tracker.get_value())
        q_tau_x_point = qt_axes.coords_to_point(tau_value, 0)
        q_tau_curve_point = qt_axes.coords_to_point(tau_value, q_tau)
        q_tau_vertical = DashedLine(
            start=q_tau_x_point,
            end=q_tau_curve_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        q_tau_vertical.fix_in_frame()
        q_tau_y_point = qt_axes.coords_to_point(0, q_tau)
        q_tau_horizontal = DashedLine(
            start=q_tau_curve_point,
            end=q_tau_y_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        q_tau_horizontal.fix_in_frame()
        q_tau_label = Tex(f"{q_tau/q0_val:.2f} Q_0", font_size=18, color=WHITE)
        q_tau_label.fix_in_frame()
        q_tau_label[2:4].set_color(vibrant_red)
        q_tau_label.next_to(q_tau_horizontal, LEFT, buff=0.15)
        q_tau_axis_label = Tex(r"\tau", font_size=18, color=WHITE)
        q_tau_axis_label.fix_in_frame()
        q_tau_axis_label.set_color(GREEN)
        q_tau_axis_label.next_to(q_tau_x_point, DOWN, buff=0.15)
        
        # V(t) graph at τ
        v_tau = vt_function(tau_value, r_tracker.get_value(), c_tracker.get_value())
        v_tau_x_point = vt_axes.coords_to_point(tau_value, 0)
        v_tau_curve_point = vt_axes.coords_to_point(tau_value, v_tau)
        v_tau_vertical = DashedLine(
            start=v_tau_x_point,
            end=v_tau_curve_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        v_tau_vertical.fix_in_frame()
        v_tau_y_point = vt_axes.coords_to_point(0, v_tau)
        v_tau_horizontal = DashedLine(
            start=v_tau_curve_point,
            end=v_tau_y_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        v_tau_horizontal.fix_in_frame()
        v_tau_label = Tex(f"{v_tau/v0_value:.2f} V_0", font_size=18, color=WHITE)
        v_tau_label.fix_in_frame()
        v_tau_label[2:4].set_color(TEAL)
        v_tau_label.next_to(v_tau_horizontal, LEFT, buff=0.15)
        v_tau_axis_label = Tex(r"\tau", font_size=18, color=WHITE)
        v_tau_axis_label.fix_in_frame()
        v_tau_axis_label.set_color(GREEN)
        v_tau_axis_label.next_to(v_tau_x_point, DOWN, buff=0.15)
        
        # I(t) graph at τ
        i_tau = it_function(tau_value, r_tracker.get_value(), c_tracker.get_value())
        i_tau_x_point = it_axes.coords_to_point(tau_value, 0)
        i_tau_curve_point = it_axes.coords_to_point(tau_value, i_tau)
        i_tau_vertical = DashedLine(
            start=i_tau_x_point,
            end=i_tau_curve_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        i_tau_vertical.fix_in_frame()
        i_tau_y_point = it_axes.coords_to_point(0, i_tau)
        i_tau_horizontal = DashedLine(
            start=i_tau_curve_point,
            end=i_tau_y_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        i_tau_horizontal.fix_in_frame()
        i_tau_label = Tex(f"{i_tau/i0_val:.2f} I_0", font_size=18, color=WHITE)
        i_tau_label.fix_in_frame()
        i_tau_label[2:4].set_color(RED_A)
        i_tau_label.next_to(i_tau_horizontal, LEFT, buff=0.15)
        i_tau_axis_label = Tex(r"\tau", font_size=18, color=WHITE)
        i_tau_axis_label.fix_in_frame()
        i_tau_axis_label.set_color(GREEN)
        i_tau_axis_label.next_to(i_tau_x_point, DOWN, buff=0.15)
        
        # U(t) graph at τ
        u_tau = ut_function(tau_value, r_tracker.get_value(), c_tracker.get_value())
        u_tau_x_point = ut_axes.coords_to_point(tau_value, 0)
        u_tau_curve_point = ut_axes.coords_to_point(tau_value, u_tau)
        u_tau_vertical = DashedLine(
            start=u_tau_x_point,
            end=u_tau_curve_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        u_tau_vertical.fix_in_frame()
        u_tau_y_point = ut_axes.coords_to_point(0, u_tau)
        u_tau_horizontal = DashedLine(
            start=u_tau_curve_point,
            end=u_tau_y_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        u_tau_horizontal.fix_in_frame()
        u_tau_label = Tex(f"{u_tau/u0_val:.2f} U_0", font_size=18, color=WHITE)
        u_tau_label.fix_in_frame()
        u_tau_label[2:4].set_color(YELLOW)
        u_tau_label.next_to(u_tau_horizontal, LEFT, buff=0.15)
        u_tau_axis_label = Tex(r"\tau", font_size=18, color=WHITE)
        u_tau_axis_label.fix_in_frame()
        u_tau_axis_label.set_color(GREEN)
        u_tau_axis_label.next_to(u_tau_x_point, DOWN, buff=0.15)
        
        self.play(
            DrawBorderThenFill(q_tau_vertical),
            DrawBorderThenFill(q_tau_horizontal),
            FadeInByLetter(q_tau_label),
            FadeInByLetter(q_tau_axis_label),
            DrawBorderThenFill(v_tau_vertical),
            DrawBorderThenFill(v_tau_horizontal),
            FadeInByLetter(v_tau_label),
            FadeInByLetter(v_tau_axis_label),
            DrawBorderThenFill(i_tau_vertical),
            DrawBorderThenFill(i_tau_horizontal),
            FadeInByLetter(i_tau_label),
            FadeInByLetter(i_tau_axis_label),
            DrawBorderThenFill(u_tau_vertical),
            DrawBorderThenFill(u_tau_horizontal),
            FadeInByLetter(u_tau_label),
            FadeInByLetter(u_tau_axis_label),
            run_time=2.0
        )
        self.wait(0.5)
        
        # Continue timer to 2τ
        dummy_time2 = Dot().set_opacity(0)
        self.add(dummy_time2)
        self.play(
            UpdateFromAlphaFunc(dummy_time2, lambda m, a: update_glowdots_and_time(m, 0.4 + 0.4 * a)),
            rate_func=linear,
            run_time=2.0
        )
        self.remove(dummy_time2)
        
        # At 2τ, draw similar markers
        tau2_value = 2 * rc
        
        # Q(t) at 2τ
        q_tau2 = qt_function(tau2_value, r_tracker.get_value(), c_tracker.get_value())
        q_tau2_x_point = qt_axes.coords_to_point(tau2_value, 0)
        q_tau2_curve_point = qt_axes.coords_to_point(tau2_value, q_tau2)
        q_tau2_vertical = DashedLine(
            start=q_tau2_x_point,
            end=q_tau2_curve_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        q_tau2_vertical.fix_in_frame()
        q_tau2_y_point = qt_axes.coords_to_point(0, q_tau2)
        q_tau2_horizontal = DashedLine(
            start=q_tau2_curve_point,
            end=q_tau2_y_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        q_tau2_horizontal.fix_in_frame()
        q_tau2_label = Tex(f"{q_tau2/q0_val:.2f} Q_0", font_size=18, color=WHITE)
        q_tau2_label.fix_in_frame()
        q_tau2_label[2:4].set_color(vibrant_red)
        q_tau2_label.next_to(q_tau2_horizontal, LEFT, buff=0.15)
        q_tau2_axis_label = Tex(r"2\tau", font_size=18, color=WHITE)
        q_tau2_axis_label.fix_in_frame()
        q_tau2_axis_label.set_color(GREEN)
        q_tau2_axis_label.next_to(q_tau2_x_point, DOWN, buff=0.15)
        
        # Similar for V, I, U at 2τ (abbreviated for space)
        # V(t) at 2τ
        v_tau2 = vt_function(tau2_value, r_tracker.get_value(), c_tracker.get_value())
        v_tau2_x_point = vt_axes.coords_to_point(tau2_value, 0)
        v_tau2_curve_point = vt_axes.coords_to_point(tau2_value, v_tau2)
        v_tau2_vertical = DashedLine(start=v_tau2_x_point, end=v_tau2_curve_point, color=WHITE, stroke_width=2, dash_length=0.1)
        v_tau2_vertical.fix_in_frame()
        v_tau2_y_point = vt_axes.coords_to_point(0, v_tau2)
        v_tau2_horizontal = DashedLine(start=v_tau2_curve_point, end=v_tau2_y_point, color=WHITE, stroke_width=2, dash_length=0.1)
        v_tau2_horizontal.fix_in_frame()
        v_tau2_label = Tex(f"{v_tau2/v0_value:.2f} V_0", font_size=18, color=WHITE)
        v_tau2_label.fix_in_frame()
        v_tau2_label[2:4].set_color(TEAL)
        v_tau2_label.next_to(v_tau2_horizontal, LEFT, buff=0.15)
        v_tau2_axis_label = Tex(r"2\tau", font_size=18, color=WHITE)
        v_tau2_axis_label.fix_in_frame()
        v_tau2_axis_label.set_color(GREEN)
        v_tau2_axis_label.next_to(v_tau2_x_point, DOWN, buff=0.15)
        
        # I(t) at 2τ
        i_tau2 = it_function(tau2_value, r_tracker.get_value(), c_tracker.get_value())
        i_tau2_x_point = it_axes.coords_to_point(tau2_value, 0)
        i_tau2_curve_point = it_axes.coords_to_point(tau2_value, i_tau2)
        i_tau2_vertical = DashedLine(start=i_tau2_x_point, end=i_tau2_curve_point, color=WHITE, stroke_width=2, dash_length=0.1)
        i_tau2_vertical.fix_in_frame()
        i_tau2_y_point = it_axes.coords_to_point(0, i_tau2)
        i_tau2_horizontal = DashedLine(start=i_tau2_curve_point, end=i_tau2_y_point, color=WHITE, stroke_width=2, dash_length=0.1)
        i_tau2_horizontal.fix_in_frame()
        i_tau2_label = Tex(f"{i_tau2/i0_val:.2f} I_0", font_size=18, color=WHITE)
        i_tau2_label.fix_in_frame()
        i_tau2_label[2:4].set_color(RED_A)
        i_tau2_label.next_to(i_tau2_horizontal, LEFT, buff=0.15)
        i_tau2_axis_label = Tex(r"2\tau", font_size=18, color=WHITE)
        i_tau2_axis_label.fix_in_frame()
        i_tau2_axis_label.set_color(GREEN)
        i_tau2_axis_label.next_to(i_tau2_x_point, DOWN, buff=0.15)
        
        # U(t) at 2τ
        u_tau2 = ut_function(tau2_value, r_tracker.get_value(), c_tracker.get_value())
        u_tau2_x_point = ut_axes.coords_to_point(tau2_value, 0)
        u_tau2_curve_point = ut_axes.coords_to_point(tau2_value, u_tau2)
        u_tau2_vertical = DashedLine(start=u_tau2_x_point, end=u_tau2_curve_point, color=WHITE, stroke_width=2, dash_length=0.1)
        u_tau2_vertical.fix_in_frame()
        u_tau2_y_point = ut_axes.coords_to_point(0, u_tau2)
        u_tau2_horizontal = DashedLine(start=u_tau2_curve_point, end=u_tau2_y_point, color=WHITE, stroke_width=2, dash_length=0.1)
        u_tau2_horizontal.fix_in_frame()
        u_tau2_label = Tex(f"{u_tau2/u0_val:.2f} U_0", font_size=18, color=WHITE)
        u_tau2_label.fix_in_frame()
        u_tau2_label[2:4].set_color(YELLOW)
        u_tau2_label.next_to(u_tau2_horizontal, LEFT, buff=0.15)
        u_tau2_axis_label = Tex(r"2\tau", font_size=18, color=WHITE)
        u_tau2_axis_label.fix_in_frame()
        u_tau2_axis_label.set_color(GREEN)
        u_tau2_axis_label.next_to(u_tau2_x_point, DOWN, buff=0.15)
        
        self.play(
            DrawBorderThenFill(q_tau2_vertical), DrawBorderThenFill(q_tau2_horizontal),
            FadeInByLetter(q_tau2_label), FadeInByLetter(q_tau2_axis_label),
            DrawBorderThenFill(v_tau2_vertical), DrawBorderThenFill(v_tau2_horizontal),
            FadeInByLetter(v_tau2_label), FadeInByLetter(v_tau2_axis_label),
            DrawBorderThenFill(i_tau2_vertical), DrawBorderThenFill(i_tau2_horizontal),
            FadeInByLetter(i_tau2_label), FadeInByLetter(i_tau2_axis_label),
            DrawBorderThenFill(u_tau2_vertical), DrawBorderThenFill(u_tau2_horizontal),
            FadeInByLetter(u_tau2_label), FadeInByLetter(u_tau2_axis_label),
            run_time=2.0
        )
        self.wait(0.5)
        
        # Continue timer to max (5.0)
        dummy_time3 = Dot().set_opacity(0)
        self.add(dummy_time3)
        self.play(
            UpdateFromAlphaFunc(dummy_time3, lambda m, a: update_glowdots_and_time(m, 0.8 + 0.2 * a)),
            rate_func=linear,
            run_time=1.0
        )
        self.remove(dummy_time3)
        self.wait(1.0)
        
        # Fade out τ and 2τ markers, measurelines, and y-axis values (but keep Q_0, V_0, I_0, U_0)
        tau_markers = VGroup(
            q_tau_vertical, q_tau_horizontal, q_tau_label, q_tau_axis_label,
            v_tau_vertical, v_tau_horizontal, v_tau_label, v_tau_axis_label,
            i_tau_vertical, i_tau_horizontal, i_tau_label, i_tau_axis_label,
            u_tau_vertical, u_tau_horizontal, u_tau_label, u_tau_axis_label,
            q_tau2_vertical, q_tau2_horizontal, q_tau2_label, q_tau2_axis_label,
            v_tau2_vertical, v_tau2_horizontal, v_tau2_label, v_tau2_axis_label,
            i_tau2_vertical, i_tau2_horizontal, i_tau2_label, i_tau2_axis_label,
            u_tau2_vertical, u_tau2_horizontal, u_tau2_label, u_tau2_axis_label
        )
        self.play(FadeOut(tau_markers), run_time=1.5)
        self.wait(0.5)
        
        # Fade out glowdots
        self.play(
            FadeOut(qt_glowdot),
            FadeOut(vt_glowdot),
            FadeOut(it_glowdot),
            FadeOut(ut_glowdot),
            run_time=1.0
        )
        self.wait(0.5)
        
        # Write R = (value) Ω (updater) below τ=RC
        r_label_pos = tau_equals_rc.get_center() + np.array([0, -0.5, 0])
        r_updater = always_redraw(lambda: Tex(
            f"R = {r_tracker.get_value():.2f} \\Omega",
            font_size=28,
            color=WHITE
        ).move_to(r_label_pos))
        r_updater.fix_in_frame()
        r_updater[0].set_color(PURPLE)  # R
        
        r_updater_initial = r_updater.copy()
        self.play(FadeInByLetter(r_updater_initial), run_time=1.0)
        self.wait(0.5)
        
        # Write C = (value) F (updater) below R
        c_label_pos = r_label_pos + np.array([0, -0.4, 0])
        c_updater = always_redraw(lambda: Tex(
            f"C = {c_tracker.get_value():.2f} F",
            font_size=28,
            color=WHITE
        ).move_to(c_label_pos))
        c_updater.fix_in_frame()
        c_updater[0].set_color(BLUE_B)  # C
        
        c_updater_initial = c_updater.copy()
        self.play(FadeInByLetter(c_updater_initial), run_time=1.0)
        self.wait(0.5)
        
        # Replace with live updaters
        self.add(r_updater, c_updater)
        self.remove(r_updater_initial, c_updater_initial)
        self.wait(0.5)
        
        # Create updating graphs and measurelines connected to R and C
        # This is complex - graphs need to update when R or C changes
        # We'll use always_redraw for graphs and measurelines
        
        # Store initial graphs to remove later
        graphs_to_remove = [qt_graph_initial, vt_graph_initial, it_graph_initial, ut_graph_initial]
        measurelines_to_remove = [q0_dashed, q0_label, v0_dashed, v0_label, i0_dashed, i0_label, u0_dashed, u0_label]
        
        # Create updating graphs
        qt_graph_updater = always_redraw(lambda: qt_axes.get_graph(
            lambda t: qt_function(t, r_tracker.get_value(), c_tracker.get_value()),
            x_range=[0, 5],
            color=vibrant_red,
            stroke_width=3
        ).fix_in_frame())
        
        vt_graph_updater = always_redraw(lambda: vt_axes.get_graph(
            lambda t: vt_function(t, r_tracker.get_value(), c_tracker.get_value()),
            x_range=[0, 5],
            color=TEAL,
            stroke_width=3
        ).fix_in_frame())
        
        it_graph_updater = always_redraw(lambda: it_axes.get_graph(
            lambda t: it_function(t, r_tracker.get_value(), c_tracker.get_value()),
            x_range=[0, 5],
            color=RED_A,
            stroke_width=3
        ).fix_in_frame())
        
        ut_graph_updater = always_redraw(lambda: ut_axes.get_graph(
            lambda t: ut_function(t, r_tracker.get_value(), c_tracker.get_value()),
            x_range=[0, 5],
            color=YELLOW,
            stroke_width=3
        ).fix_in_frame())
        
        # Create updating measurelines
        def create_updating_q0_measureline():
            r_val = r_tracker.get_value()
            c_val = c_tracker.get_value()
            q0 = c_val * v0_value
            max_q_point = qt_axes.coords_to_point(5.0, q0)
            y_axis_start = qt_axes.coords_to_point(0, q0)
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_q_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("Q_0", font_size=20, color=WHITE)
            label.fix_in_frame()
            label[0:2].set_color(vibrant_red)
            label.next_to(dashed_line, LEFT, buff=0.15)
            return VGroup(dashed_line, label)
        
        def create_updating_v0_measureline():
            max_v_point = vt_axes.coords_to_point(5.0, v0_value)
            y_axis_start = vt_axes.coords_to_point(0, v0_value)
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_v_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("V_0", font_size=20, color=WHITE)
            label.fix_in_frame()
            label[0:2].set_color(TEAL)
            label.next_to(dashed_line, LEFT, buff=0.15)
            return VGroup(dashed_line, label)
        
        def create_updating_i0_measureline():
            r_val = r_tracker.get_value()
            i0 = v0_value / r_val
            max_i_point = it_axes.coords_to_point(0, i0)
            y_axis_start = it_axes.coords_to_point(0, 0)
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_i_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("I_0", font_size=20, color=WHITE)
            label.fix_in_frame()
            label[0:2].set_color(RED_A)
            label.next_to(dashed_line, LEFT, buff=0.15)
            return VGroup(dashed_line, label)
        
        def create_updating_u0_measureline():
            r_val = r_tracker.get_value()
            c_val = c_tracker.get_value()
            q0 = c_val * v0_value
            u0 = 0.5 * q0 * v0_value
            max_u_point = ut_axes.coords_to_point(5.0, u0)
            y_axis_start = ut_axes.coords_to_point(0, u0)
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_u_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("U_0", font_size=20, color=WHITE)
            label.fix_in_frame()
            label[0:2].set_color(YELLOW)
            label.next_to(dashed_line, LEFT, buff=0.15)
            return VGroup(dashed_line, label)
        
        q0_measureline_updater = always_redraw(create_updating_q0_measureline)
        v0_measureline_updater = always_redraw(create_updating_v0_measureline)
        i0_measureline_updater = always_redraw(create_updating_i0_measureline)
        u0_measureline_updater = always_redraw(create_updating_u0_measureline)
        
        # Replace static graphs and measurelines with updating versions
        self.remove(*graphs_to_remove, *measurelines_to_remove)
        self.add(
            qt_graph_updater, vt_graph_updater, it_graph_updater, ut_graph_updater,
            q0_measureline_updater, v0_measureline_updater, i0_measureline_updater, u0_measureline_updater
        )
        self.wait(0.5)
        
        # FlashAround R = ... mobject, then iterate it increasing
        self.play(FlashAround(r_updater, color=YELLOW, stroke_width=5, run_time=1.0))
        self.wait(0.5)
        
        # Increase R
        self.play(
            r_tracker.animate.set_value(2.0),
            run_time=3.0
        )
        self.wait(1.0)
        
        # Decrease R back
        self.play(
            r_tracker.animate.set_value(initial_r),
            run_time=3.0
        )
        self.wait(1.0)
        
        # FlashAround C = ... mobject, then iterate it increasing
        self.play(FlashAround(c_updater, color=YELLOW, stroke_width=5, run_time=1.0))
        self.wait(0.5)
        
        # Increase C
        self.play(
            c_tracker.animate.set_value(2.0),
            run_time=3.0
        )
        self.wait(1.0)
        
        # Decrease C back
        self.play(
            c_tracker.animate.set_value(initial_c),
            run_time=3.0
        )
        self.wait(1.0)
        
        # Transform τ = RC to τ = RC = (calculated value) s (updater)
        tau_calc_pos = tau_equals_rc.get_center()
        tau_calc_updater = always_redraw(lambda: Tex(
            f"\\tau = RC = {r_tracker.get_value() * c_tracker.get_value():.2f} s",
            font_size=32,
            color=WHITE
        ).move_to(tau_calc_pos))
        tau_calc_updater.fix_in_frame()
        tau_calc_updater[0].set_color(GREEN)  # τ
        tau_calc_updater[2].set_color(PURPLE)  # R
        tau_calc_updater[3].set_color(BLUE_B)  # C
        
        tau_calc_initial = tau_calc_updater.copy()
        self.play(ReplacementTransform(tau_equals_rc, tau_calc_initial), run_time=1.5)
        self.wait(0.5)
        
        # Replace with live updater
        self.add(tau_calc_updater)
        self.remove(tau_calc_initial)
        self.wait(0.5)
        
        # FlashAround R = ... again, then increase it
        self.play(FlashAround(r_updater, color=YELLOW, stroke_width=5, run_time=1.0))
        self.wait(0.5)
        self.play(
            r_tracker.animate.set_value(2.0),
            run_time=3.0
        )
        self.wait(1.0)
        
        # FlashAround Q_0, V_0, I_0, U_0 in equations and y-axis labels
        # Q_0 in equation
        q0_in_eq = q_eq[5:7]
        self.play(FlashAround(q0_in_eq, color=YELLOW, stroke_width=5, run_time=1.0))
        self.wait(0.3)
        # Q_0 label (need to get it from the updater group)
        # We'll flash around the measureline group
        self.play(FlashAround(q0_measureline_updater, color=YELLOW, stroke_width=5, run_time=1.0))
        self.wait(0.3)
        
        # V_0 in equation
        v0_in_eq = v_eq[5:7]
        self.play(FlashAround(v0_in_eq, color=YELLOW, stroke_width=5, run_time=1.0))
        self.wait(0.3)
        self.play(FlashAround(v0_measureline_updater, color=YELLOW, stroke_width=5, run_time=1.0))
        self.wait(0.3)
        
        # I_0 in equation
        i0_in_eq = i_eq[4:6]
        self.play(FlashAround(i0_in_eq, color=YELLOW, stroke_width=5, run_time=1.0))
        self.wait(0.3)
        self.play(FlashAround(i0_measureline_updater, color=YELLOW, stroke_width=5, run_time=1.0))
        self.wait(0.3)
        
        # U_0 in equation
        u0_in_eq = u_eq[4:6]
        self.play(FlashAround(u0_in_eq, color=YELLOW, stroke_width=5, run_time=1.0))
        self.wait(0.3)
        self.play(FlashAround(u0_measureline_updater, color=YELLOW, stroke_width=5, run_time=1.0))
        self.wait(0.5)
        
        # Decrease R back
        self.play(
            r_tracker.animate.set_value(initial_r),
            run_time=3.0
        )
        self.wait(1.0)
        
        # Write vertical = sign below I_0 in I(t) equation, and V_0/R below it
        i0_equals_pos = i_eq.get_center() + np.array([0, -0.5, 0])
        i0_equals_sign = Tex("=", font_size=28, color=WHITE)
        i0_equals_sign.fix_in_frame()
        i0_equals_sign.move_to(i0_equals_pos)
        
        v0_over_r = Tex(r"\frac{V_0}{R}", font_size=28, color=WHITE)
        v0_over_r.fix_in_frame()
        v0_over_r[0:2].set_color(TEAL)  # V_0
        v0_over_r[3].set_color(PURPLE)  # R
        v0_over_r.next_to(i0_equals_sign, DOWN, buff=0.2)
        
        self.play(
            FadeIn(i0_equals_sign),
            FadeInByLetter(v0_over_r),
            run_time=1.0
        )
        self.wait(1.5)
        
        # Fade out equals sign and V_0/R
        self.play(
            FadeOut(i0_equals_sign),
            FadeOut(v0_over_r),
            run_time=1.0
        )
        self.wait(0.5)
        
        # FlashAround C = ... text
        self.play(FlashAround(c_updater, color=YELLOW, stroke_width=5, run_time=1.0))
        self.wait(0.5)
        
        # Increase C and show graphs update
        self.play(
            c_tracker.animate.set_value(2.0),
            run_time=3.0
        )
        self.wait(1.0)
        
        # Write vertical = sign below Q_0 and U_0 in equations
        # Q_0 equals
        q0_equals_pos = q_eq.get_center() + np.array([0, -0.5, 0])
        q0_equals_sign = Tex("=", font_size=28, color=WHITE)
        q0_equals_sign.fix_in_frame()
        q0_equals_sign.move_to(q0_equals_pos)
        
        cv0 = Tex(r"CV_0", font_size=28, color=WHITE)
        cv0.fix_in_frame()
        cv0[0].set_color(BLUE_B)  # C
        cv0[1:3].set_color(TEAL)  # V_0
        cv0.next_to(q0_equals_sign, DOWN, buff=0.2)
        
        # U_0 equals
        u0_equals_pos = u_eq.get_center() + np.array([0, -0.5, 0])
        u0_equals_sign = Tex("=", font_size=28, color=WHITE)
        u0_equals_sign.fix_in_frame()
        u0_equals_sign.move_to(u0_equals_pos)
        
        half_cv0_squared = Tex(r"\frac{1}{2} CV_0^2", font_size=28, color=WHITE)
        half_cv0_squared.fix_in_frame()
        half_cv0_squared[2].set_color(BLUE_B)  # C
        half_cv0_squared[3:5].set_color(TEAL)  # V_0
        half_cv0_squared.next_to(u0_equals_sign, DOWN, buff=0.2)
        
        self.play(
            FadeIn(q0_equals_sign),
            FadeInByLetter(cv0),
            FadeIn(u0_equals_sign),
            FadeInByLetter(half_cv0_squared),
            run_time=1.0
        )
        self.wait(1.5)
        
        # Fade out equals signs and labels
        self.play(
            FadeOut(q0_equals_sign),
            FadeOut(cv0),
            FadeOut(u0_equals_sign),
            FadeOut(half_cv0_squared),
            run_time=1.0
        )
        self.wait(0.5)
        
        # FlashAround τ = RC = ... label, then decrease C back
        self.play(FlashAround(tau_calc_updater, color=YELLOW, stroke_width=5, run_time=1.0))
        self.wait(0.5)
        self.play(
            c_tracker.animate.set_value(initial_c),
            run_time=3.0
        )
        self.wait(1.0)
        
        # Animate out everything on screen
        # Create final copies of updating mobjects
        t_updater_final = t_updater.copy()
        r_updater_final = r_updater.copy()
        c_updater_final = c_updater.copy()
        tau_calc_final = tau_calc_updater.copy()
        
        # Remove live updaters and add final copies
        self.remove(t_updater, r_updater, c_updater, tau_calc_updater)
        self.remove(qt_graph_updater, vt_graph_updater, it_graph_updater, ut_graph_updater)
        self.remove(q0_measureline_updater, v0_measureline_updater, i0_measureline_updater, u0_measureline_updater)
        
        # Create final static versions
        final_qt_graph = qt_axes.get_graph(
            lambda t: qt_function(t, r_tracker.get_value(), c_tracker.get_value()),
            x_range=[0, 5],
            color=vibrant_red,
            stroke_width=3
        )
        final_qt_graph.fix_in_frame()
        
        final_vt_graph = vt_axes.get_graph(
            lambda t: vt_function(t, r_tracker.get_value(), c_tracker.get_value()),
            x_range=[0, 5],
            color=TEAL,
            stroke_width=3
        )
        final_vt_graph.fix_in_frame()
        
        final_it_graph = it_axes.get_graph(
            lambda t: it_function(t, r_tracker.get_value(), c_tracker.get_value()),
            x_range=[0, 5],
            color=RED_A,
            stroke_width=3
        )
        final_it_graph.fix_in_frame()
        
        final_ut_graph = ut_axes.get_graph(
            lambda t: ut_function(t, r_tracker.get_value(), c_tracker.get_value()),
            x_range=[0, 5],
            color=YELLOW,
            stroke_width=3
        )
        final_ut_graph.fix_in_frame()
        
        final_q0_ml, final_q0_lbl, _ = create_q0_measureline(r_tracker.get_value(), c_tracker.get_value())
        final_v0_ml, final_v0_lbl = create_v0_measureline(r_tracker.get_value(), c_tracker.get_value())
        final_i0_ml, final_i0_lbl, _ = create_i0_measureline(r_tracker.get_value(), c_tracker.get_value())
        final_u0_ml, final_u0_lbl, _ = create_u0_measureline(r_tracker.get_value(), c_tracker.get_value())
        
        self.add(
            t_updater_final, r_updater_final, c_updater_final, tau_calc_final,
            final_qt_graph, final_vt_graph, final_it_graph, final_ut_graph,
            final_q0_ml, final_q0_lbl, final_v0_ml, final_v0_lbl,
            final_i0_ml, final_i0_lbl, final_u0_ml, final_u0_lbl
        )
        
        # Animate out everything
        all_mobjects = VGroup(
            charging_title,
            qt_axes, vt_axes, it_axes, ut_axes,
            q_eq, v_eq, i_eq, u_eq,
            final_qt_graph, final_vt_graph, final_it_graph, final_ut_graph,
            final_q0_ml, final_q0_lbl, final_v0_ml, final_v0_lbl,
            final_i0_ml, final_i0_lbl, final_u0_ml, final_u0_lbl,
            t_updater_final, tau_calc_final, r_updater_final, c_updater_final
        )
        
        self.play(FadeOut(all_mobjects), run_time=2.0)
        self.wait(0.5)

