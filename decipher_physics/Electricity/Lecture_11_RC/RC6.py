from manimlib import *
import numpy as np
from manimlib.mobject.geometry import DashedLine
from manimlib.utils.rate_functions import linear


class RC6(InteractiveScene):
    def construct(self):
        # Set up camera and lighting (same as RC4)
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        self.camera.frame.set_focal_distance(100)
        
        # Color definitions
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        metallic_silver = "#808080"
        
        # Initial values
        v0_value = 3.0  # Initial voltage (for discharging, this is V_0)
        initial_r = 1.0  # Resistance in Ohms
        initial_c = 1.0  # Capacitance in Farads
        rc_value = initial_r * initial_c  # τ = RC
        
        # Create ValueTrackers for R and C
        r_tracker = ValueTracker(initial_r)
        c_tracker = ValueTracker(initial_c)
        
        # Fade in "Discharging" title at the top
        discharging_title = TexText("Discharging", font_size=48, color=WHITE)
        discharging_title.fix_in_frame()
        discharging_title.move_to(np.array([0, 3.5, 0]))
        self.play(FadeInByLetter(discharging_title), run_time=1.5)
        self.wait(0.5)
        
        # Create four graphs in a 2x2 grid (same layout as RC4)
        graph_width = 2.5 * 1.5  # 75% larger: 3.75
        graph_height = 1.8 * 1.5  # 75% larger: 2.7
        
        # Graph positions (2x2 grid) - spaced out more to corners
        graph_spacing_x = 7  # Increased spacing
        graph_spacing_y = 3.5  # Increased spacing
        graph_origins = [
            np.array([-graph_spacing_x/2, graph_spacing_y/2 - 0.5, 0]),  # Q(t) upper left
            np.array([graph_spacing_x/2, graph_spacing_y/2 - 0.5, 0]),   # V(t) upper right
            np.array([-graph_spacing_x/2, -graph_spacing_y/2 - 0.5, 0]), # I(t) lower left
            np.array([graph_spacing_x/2, -graph_spacing_y/2 - 0.5, 0])   # U(t) lower right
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
        
        # Discharging functions for each graph (will be updated with R and C)
        def qt_discharge_function(t, r_val, c_val):
            q0 = c_val * v0_value
            rc = r_val * c_val
            return q0 * np.exp(-t / rc)
        
        def vt_discharge_function(t, r_val, c_val):
            rc = r_val * c_val
            return v0_value * np.exp(-t / rc)
        
        def it_discharge_function(t, r_val, c_val):
            rc = r_val * c_val
            i0 = v0_value / r_val
            # Plot magnitude: |I(t)| = I_0 e^(-t/RC)
            return i0 * np.exp(-t / rc)
        
        def ut_discharge_function(t, r_val, c_val):
            q0 = c_val * v0_value
            u0 = 0.5 * q0 * v0_value
            rc = r_val * c_val
            # From RC5: U(t) = U_0 e^(-t/RC)
            return u0 * np.exp(-t / rc)
        
        # Create initial graphs
        qt_graph_initial = qt_axes.get_graph(
            lambda t: qt_discharge_function(t, initial_r, initial_c),
            x_range=[0, 5],
            color=vibrant_red,
            stroke_width=3
        )
        qt_graph_initial.fix_in_frame()
        
        vt_graph_initial = vt_axes.get_graph(
            lambda t: vt_discharge_function(t, initial_r, initial_c),
            x_range=[0, 5],
            color=TEAL,
            stroke_width=3
        )
        vt_graph_initial.fix_in_frame()
        
        it_graph_initial = it_axes.get_graph(
            lambda t: it_discharge_function(t, initial_r, initial_c),
            x_range=[0, 5],
            color=RED_A,
            stroke_width=3
        )
        it_graph_initial.fix_in_frame()
        
        ut_graph_initial = ut_axes.get_graph(
            lambda t: ut_discharge_function(t, initial_r, initial_c),
            x_range=[0, 5],
            color=YELLOW,
            stroke_width=3
        )
        ut_graph_initial.fix_in_frame()
        
        # Equations above each graph (discharging versions)
        q_eq = Tex(r"Q(t) = Q_0 e^{-\frac{t}{\tau}}", font_size=28, color=WHITE)
        q_eq.fix_in_frame()
        q_eq[0:2].set_color(vibrant_red)  # Q(t)
        q_eq[2].set_color(PURPLE_A)  # t
        q_eq[5:7].set_color(vibrant_red)  # Q_0
        q_eq[9].set_color(PURPLE_A)  # t
        q_eq.next_to(qt_axes, UP, buff=0.3)
        
        v_eq = Tex(r"V(t) = V_0 e^{-\frac{t}{\tau}}", font_size=28, color=WHITE)
        v_eq.fix_in_frame()
        v_eq[0:2].set_color(TEAL)  # V(t)
        v_eq[2].set_color(PURPLE_A)  # t
        v_eq[5:7].set_color(TEAL)  # V_0
        v_eq[9].set_color(PURPLE_A)  # t
        v_eq.next_to(vt_axes, UP, buff=0.3)
        
        i_eq = Tex(r"|I(t)| = |-I_0| e^{-\frac{t}{\tau}}", font_size=28, color=WHITE)
        i_eq.fix_in_frame()
        i_eq[1:3].set_color(RED_A)  # I(t)
        i_eq[3].set_color(PURPLE_A)  # t
        i_eq[6:9].set_color(RED_A)  # -I_0
        i_eq[11].set_color(PURPLE_A)  # t
        i_eq.next_to(it_axes, UP, buff=0.3)
        
        u_eq = Tex(r"U(t) = U_0 e^{-\frac{t}{\tau}}", font_size=28, color=WHITE)
        u_eq.fix_in_frame()
        u_eq[0:2].set_color(YELLOW)  # U(t)
        u_eq[2].set_color(PURPLE_A)  # t
        u_eq[5:7].set_color(YELLOW)  # U_0
        u_eq[9].set_color(PURPLE_A)  # t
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
            max_i_point = it_axes.coords_to_point(5.0, i0)
            y_axis_start = it_axes.coords_to_point(0, i0)
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_i_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("|-I_0|", font_size=20, color=WHITE)
            label.fix_in_frame()
            label[2:5].set_color(RED_A)  # -I_0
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
        self.wait(1.0)
        
        # Write R = ... (updater) below "Discharging" title
        r_label_pos = discharging_title.get_center() + np.array([0, -0.6, 0])
        r_updater = always_redraw(lambda: Tex(
            f"R = {r_tracker.get_value():.2f} \\Omega",
            font_size=32,
            color=WHITE
        ).move_to(r_label_pos))
        r_updater.fix_in_frame()
        r_updater[0].set_color(PURPLE)  # R
        
        r_updater_initial = r_updater.copy()
        self.play(FadeInByLetter(r_updater_initial), run_time=1.0)
        self.wait(0.5)
        
        # Write C = ... (updater) below R
        c_label_pos = r_updater_initial.get_center() + np.array([0, -0.5, 0])
        c_updater = always_redraw(lambda: Tex(
            f"C = {c_tracker.get_value():.2f} F",
            font_size=32,
            color=WHITE
        ).move_to(c_label_pos))
        c_updater.fix_in_frame()
        c_updater[0].set_color(BLUE_B)  # C
        
        c_updater_initial = c_updater.copy()
        self.play(FadeInByLetter(c_updater_initial), run_time=1.0)
        self.wait(0.5)
        
        # Replace updaters with live versions
        self.add(r_updater, c_updater)
        self.remove(r_updater_initial, c_updater_initial)
        self.wait(0.5)
        
        # Create updating graphs
        def create_updating_qt_graph():
            return qt_axes.get_graph(
                lambda t: qt_discharge_function(t, r_tracker.get_value(), c_tracker.get_value()),
                x_range=[0, 5],
                color=vibrant_red,
                stroke_width=3
            ).fix_in_frame()
        
        def create_updating_vt_graph():
            return vt_axes.get_graph(
                lambda t: vt_discharge_function(t, r_tracker.get_value(), c_tracker.get_value()),
                x_range=[0, 5],
                color=TEAL,
                stroke_width=3
            ).fix_in_frame()
        
        def create_updating_it_graph():
            return it_axes.get_graph(
                lambda t: it_discharge_function(t, r_tracker.get_value(), c_tracker.get_value()),
                x_range=[0, 5],
                color=RED_A,
                stroke_width=3
            ).fix_in_frame()
        
        def create_updating_ut_graph():
            return ut_axes.get_graph(
                lambda t: ut_discharge_function(t, r_tracker.get_value(), c_tracker.get_value()),
                x_range=[0, 5],
                color=YELLOW,
                stroke_width=3
            ).fix_in_frame()
        
        qt_graph_updater = always_redraw(create_updating_qt_graph)
        vt_graph_updater = always_redraw(create_updating_vt_graph)
        it_graph_updater = always_redraw(create_updating_it_graph)
        ut_graph_updater = always_redraw(create_updating_ut_graph)
        
        # Create updating measurelines
        def create_updating_q0_measureline():
            q0 = c_tracker.get_value() * v0_value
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
            i0 = v0_value / r_tracker.get_value()
            max_i_point = it_axes.coords_to_point(5.0, i0)
            y_axis_start = it_axes.coords_to_point(0, i0)
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_i_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("|-I_0|", font_size=20, color=WHITE)
            label.fix_in_frame()
            label[2:5].set_color(RED_A)
            label.next_to(dashed_line, LEFT, buff=0.15)
            return VGroup(dashed_line, label)
        
        def create_updating_u0_measureline():
            q0 = c_tracker.get_value() * v0_value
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
        graphs_to_remove = [qt_graph_initial, vt_graph_initial, it_graph_initial, ut_graph_initial]
        measurelines_to_remove = [q0_dashed, q0_label, v0_dashed, v0_label, i0_dashed, i0_label, u0_dashed, u0_label]
        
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
        
        # Animate out everything on screen
        # Create final copies of updating mobjects
        r_updater_final = r_updater.copy()
        c_updater_final = c_updater.copy()
        
        # Remove live updaters and add final copies
        self.remove(r_updater, c_updater)
        self.remove(qt_graph_updater, vt_graph_updater, it_graph_updater, ut_graph_updater)
        self.remove(q0_measureline_updater, v0_measureline_updater, i0_measureline_updater, u0_measureline_updater)
        
        # Create final static versions
        final_qt_graph = qt_axes.get_graph(
            lambda t: qt_discharge_function(t, r_tracker.get_value(), c_tracker.get_value()),
            x_range=[0, 5],
            color=vibrant_red,
            stroke_width=3
        )
        final_qt_graph.fix_in_frame()
        
        final_vt_graph = vt_axes.get_graph(
            lambda t: vt_discharge_function(t, r_tracker.get_value(), c_tracker.get_value()),
            x_range=[0, 5],
            color=TEAL,
            stroke_width=3
        )
        final_vt_graph.fix_in_frame()
        
        final_it_graph = it_axes.get_graph(
            lambda t: it_discharge_function(t, r_tracker.get_value(), c_tracker.get_value()),
            x_range=[0, 5],
            color=RED_A,
            stroke_width=3
        )
        final_it_graph.fix_in_frame()
        
        final_ut_graph = ut_axes.get_graph(
            lambda t: ut_discharge_function(t, r_tracker.get_value(), c_tracker.get_value()),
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
            r_updater_final, c_updater_final,
            final_qt_graph, final_vt_graph, final_it_graph, final_ut_graph,
            final_q0_ml, final_q0_lbl, final_v0_ml, final_v0_lbl,
            final_i0_ml, final_i0_lbl, final_u0_ml, final_u0_lbl
        )
        
        # Animate out everything
        all_mobjects = VGroup(
            discharging_title,
            qt_axes, vt_axes, it_axes, ut_axes,
            q_eq, v_eq, i_eq, u_eq,
            final_qt_graph, final_vt_graph, final_it_graph, final_ut_graph,
            final_q0_ml, final_q0_lbl, final_v0_ml, final_v0_lbl,
            final_i0_ml, final_i0_lbl, final_u0_ml, final_u0_lbl,
            r_updater_final, c_updater_final
        )
        
        self.play(FadeOut(all_mobjects), run_time=2.0)
        self.wait(0.5)

