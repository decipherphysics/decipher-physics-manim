from manimlib import *
import numpy as np
from manimlib.mobject.mobject_update_utils import always_redraw
from manimlib.mobject.types.vectorized_mobject import VMobject


def align_by_tex(mob, reference_mob, tex_substring="="):
    """
    Shift mob horizontally so that its part matching tex_substring (e.g. "=")
    has the same x-coordinate as that part in reference_mob.
    Useful for stacking equations with aligned equals signs.
    Returns mob (for chaining).
    """
    if not hasattr(reference_mob, "get_part_by_tex") or not hasattr(mob, "get_part_by_tex"):
        return mob
    try:
        ref_part = reference_mob.get_part_by_tex(tex_substring)
        mob_part = mob.get_part_by_tex(tex_substring)
    except (IndexError, KeyError, TypeError):
        return mob
    if ref_part is None or mob_part is None:
        return mob
    dx = ref_part.get_center()[0] - mob_part.get_center()[0]
    mob.shift(RIGHT * dx)
    return mob


def DrawBorderThenFillVGroup(mob, run_time=1.0, **kwargs):
    """Apply DrawBorderThenFill to a single VMobject or to each VMobject in a Group/VGroup."""
    def get_vmobject_leaves(m):
        if not isinstance(m, VMobject):
            return [leaf for sm in m.submobjects for leaf in get_vmobject_leaves(sm)]
        children = [s for s in m.submobjects if isinstance(s, VMobject)]
        if not children:
            return [m]
        return [leaf for c in children for leaf in get_vmobject_leaves(c)]

    leaves = get_vmobject_leaves(mob)
    if not leaves:
        raise ValueError("No VMobject leaves in mobject")
    if len(leaves) == 1:
        return DrawBorderThenFill(leaves[0], run_time=run_time, **kwargs)
    return AnimationGroup(
        *[DrawBorderThenFill(leaf, run_time=run_time, **kwargs) for leaf in leaves],
        lag_ratio=0
    )


def UnDrawBorderThenFadeFillVGroup(mob, run_time=1.0, **kwargs):
    """Apply UnDrawBorderThenFadeFill to each VMobject leaf in a Group/VGroup (reverse of DrawBorderThenFillVGroup)."""
    def get_vmobject_leaves(m):
        if not isinstance(m, VMobject):
            return [leaf for sm in m.submobjects for leaf in get_vmobject_leaves(sm)]
        children = [s for s in m.submobjects if isinstance(s, VMobject)]
        if not children:
            return [m]
        return [leaf for c in children for leaf in get_vmobject_leaves(c)]

    leaves = get_vmobject_leaves(mob)
    if not leaves:
        return AnimationGroup()
    return AnimationGroup(
        *[UnDrawBorderThenFadeFill(leaf, run_time=run_time, **kwargs) for leaf in leaves],
        lag_ratio=0
    )

class Power1(InteractiveScene):
    """I,V,P vs t: DC then AC; phase shift; circuits; power triangle; This Lecture."""
    def construct(self):
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.0), 8.0)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_6_Power/audio/Power_1.mp3')

        # --- 1. I,V,P vs t graph (centre): axes and labels ---
        graph_center = np.array([0, 0, 0])
        axes = Axes(
            x_range=[0, 2 * PI, PI / 2],
            y_range=[-5, 5, 0.5],
            width=6,
            height=4,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False},
        )
        axes.move_to(graph_center)
        axes.fix_in_frame()
        x_label = Tex(r"t", font_size=36, color=WHITE).next_to(axes.x_axis.get_end(), DOWN, buff=0.1)
        x_label.fix_in_frame()
        y_label = TexText(r"$V$, $I$, $P$", font_size=36, color=WHITE, t2c={"V": TEAL, "I": RED_A, "P": GREEN})
        y_label.next_to(axes.y_axis.get_end(), LEFT, buff=0.15)
        y_label.fix_in_frame()
        self.play(DrawBorderThenFill(axes), run_time=2.0)  # ⏱️ t = 0:00.00
        self.play(DrawBorderThenFill(x_label), DrawBorderThenFill(y_label), run_time=1.5)  # ⏱️ t = 0:02.00
        self.wait(1)  # ⏱️ t = 0:03.50

        # --- 2. DC: constant voltage (TEAL), then current (RED_A), then power (GREEN) ---
        V_dc = 2
        I_dc = 1.5
        P_dc = 2*1.5
        v_dc_line = axes.get_graph(lambda t: V_dc, x_range=[0, 2 * PI], color=TEAL, stroke_width=4)
        v_dc_line.fix_in_frame()
        self.play(ShowCreation(v_dc_line), run_time=1.25)  # ⏱️ t = 0:04.50
        # self.wait(0.2)
        i_dc_line = axes.get_graph(lambda t: I_dc, x_range=[0, 2 * PI], color=RED_A, stroke_width=4)
        i_dc_line.fix_in_frame()
        self.play(ShowCreation(i_dc_line), run_time=1.25)  # ⏱️ t = 0:05.75
        self.wait(1)  # ⏱️ t = 0:07.00
        p_dc_line = axes.get_graph(lambda t: P_dc, x_range=[0, 2 * PI], color=GREEN, stroke_width=4)
        p_dc_line.fix_in_frame()
        self.play(ShowCreation(p_dc_line), run_time=1.25)  # ⏱️ t = 0:08.00
        self.wait(1.75)  # ⏱️ t = 0:09.25

        # --- 3. Fade out DC curves ---
        self.play(FadeOut(v_dc_line), FadeOut(i_dc_line), FadeOut(p_dc_line), run_time=1)  # ⏱️ t = 0:11.00
        self.wait(0.5)  # ⏱️ t = 0:12.00

        # --- 4. AC: voltage sinusoid, then current (no phase), then power ---
        V_max = 3.5
        R = 1.5
        I_max = V_max / R
        P_max = (V_max ** 2) / R  # max power for resistive; scale to fit graph
        scale_P = 2.8 / P_max if P_max > 0 else 1

        def voltage_func(t):
            return V_max * np.sin(t)

        def current_func(t):
            return I_max * np.sin(t)

        def power_func(t):
            return scale_P * (V_max * I_max * np.sin(t) ** 2)

        voltage_curve = axes.get_graph(voltage_func, x_range=[0, 2 * PI], color=TEAL, stroke_width=4)
        voltage_curve.fix_in_frame()
        self.play(FadeIn(voltage_curve), run_time=1.5)  # ⏱️ t = 0:12.50
        self.wait(2)  # ⏱️ t = 0:14.00
        current_curve = axes.get_graph(current_func, x_range=[0, 2 * PI], color=RED_A, stroke_width=4)
        current_curve.fix_in_frame()
        self.play(ShowCreation(current_curve), run_time=1.5)  # ⏱️ t = 0:16.00
        self.wait(0.5)  # ⏱️ t = 0:17.50
        power_curve = axes.get_graph(power_func, x_range=[0, 2 * PI], color=GREEN, stroke_width=4)
        power_curve.fix_in_frame()
        self.play(ShowCreation(power_curve), run_time=2)  # ⏱️ t = 0:18.00
        self.wait(2.0)  # ⏱️ t = 0:20.00

        # --- 5. Current goes out of phase; power curve updates (RMS-style) ---
        phase_shift_tracker = ValueTracker(0.0)

        def current_func_phased(t, phi):
            return I_max * np.sin(t + phi)

        def power_func_phased(t, phi):
            return scale_P * V_max * I_max * 0.5 * (np.cos(phi) - np.cos(2 * t + phi))

        current_curve_phased = axes.get_graph(
            lambda t: current_func_phased(t, 0), x_range=[0, 2 * PI], color=RED_A, stroke_width=4
        )
        current_curve_phased.fix_in_frame()
        power_curve_phased = axes.get_graph(
            lambda t: power_func_phased(t, 0), x_range=[0, 2 * PI], color=GREEN, stroke_width=4
        )
        power_curve_phased.fix_in_frame()

        def update_curves_with_phase(mob, dt):
            phi = phase_shift_tracker.get_value()
            nc = axes.get_graph(
                lambda t: current_func_phased(t, phi), x_range=[0, 2 * PI], color=RED_A, stroke_width=4
            )
            nc.fix_in_frame()
            current_curve_phased.become(nc)
            np_ = axes.get_graph(
                lambda t: power_func_phased(t, phi), x_range=[0, 2 * PI], color=GREEN, stroke_width=4
            )
            np_.fix_in_frame()
            power_curve_phased.become(np_)

        self.add(current_curve_phased,power_curve_phased)
        self.remove(current_curve,power_curve)
        # self.play(
        #     FadeOut(current_curve), FadeOut(power_curve),
        #     FadeIn(current_curve_phased), FadeIn(power_curve_phased),
        #     run_time=1.0,
        # )
        phase_dummy = Dot().set_opacity(0)
        self.add(phase_dummy)
        phase_dummy.add_updater(update_curves_with_phase)
        self.play(phase_shift_tracker.animate.set_value(PI / 2), run_time=4.0)  # ⏱️ t = 0:22.00
        phase_dummy.clear_updaters()
        self.remove(phase_dummy)
        self.wait(1)  # ⏱️ t = 0:26.00

        # --- 6. Shift graph left; draw two circuits (upper right: AC+cap, lower right: AC+ind) ---
        graph_group = VGroup(axes, x_label, y_label, voltage_curve, current_curve_phased, power_curve_phased)
        graph_group.generate_target()
        graph_group.target.shift(LEFT * 2.8)
        self.play(MoveToTarget(graph_group), run_time=1.5)  # ⏱️ t = 0:27.00
        # self.wait(0.3)

        # AC + capacitor circuit (Impedance2 style), upper right
        cap_center_ur = np.array([4.1, 1.8, 0])
        wx_left_ur = cap_center_ur[0] - 2.5
        wx_right_ur = cap_center_ur[0] + 2.5
        wy_top_ur = cap_center_ur[1] + 1.5
        wy_bot_ur = cap_center_ur[1] - 1.5
        wire_top_ur = Line(np.array([wx_left_ur, cap_center_ur[1] + 0.3, 0]), np.array([wx_left_ur, wy_top_ur, 0]), stroke_color=WHITE, stroke_width=4)
        wire_bot_ur = Line(np.array([wx_left_ur, cap_center_ur[1] - 0.3, 0]), np.array([wx_left_ur, wy_bot_ur, 0]), stroke_color=WHITE, stroke_width=4)
        wire_h_bot_ur = Line(np.array([wx_left_ur, wy_bot_ur, 0]), np.array([wx_right_ur, wy_bot_ur, 0]), stroke_color=WHITE, stroke_width=4)
        wire_r_bot_ur = Line(np.array([wx_right_ur, wy_bot_ur, 0]), np.array([wx_right_ur, cap_center_ur[1] - 0.1, 0]), stroke_color=WHITE, stroke_width=4)
        wire_r_top_ur = Line(np.array([wx_right_ur, cap_center_ur[1] + 0.1, 0]), np.array([wx_right_ur, wy_top_ur, 0]), stroke_color=WHITE, stroke_width=4)
        wire_h_top_ur = Line(np.array([wx_right_ur, wy_top_ur, 0]), np.array([wx_left_ur, wy_top_ur, 0]), stroke_color=WHITE, stroke_width=4)
        cap_gap = 0.1
        cap_line_top_ur = Line(np.array([wx_right_ur - 0.4, cap_center_ur[1] + cap_gap, 0]), np.array([wx_right_ur + 0.4, cap_center_ur[1] + cap_gap, 0]), stroke_color=WHITE, stroke_width=4)
        cap_line_bot_ur = Line(np.array([wx_right_ur - 0.4, cap_center_ur[1] - cap_gap, 0]), np.array([wx_right_ur + 0.4, cap_center_ur[1] - cap_gap, 0]), stroke_color=WHITE, stroke_width=4)
        ac_rad_ur = 0.3
        ac_circle_ur = Circle(radius=ac_rad_ur, stroke_color=WHITE, stroke_width=3, fill_opacity=0).move_to(np.array([wx_left_ur, cap_center_ur[1], 0]))
        wave_pts_ur = []
        for i in range(50):
            tt = i / 49
            wave_pts_ur.append([(tt - 0.5) * ac_rad_ur * 1.6, 0.5 * ac_rad_ur * np.sin(2 * PI * tt), 0])
        ac_wave_ur = VMobject().set_points_as_corners(wave_pts_ur).set_stroke(color=TEAL, width=4).move_to(np.array([wx_left_ur, cap_center_ur[1], 0]))
        ac_source_ur = VGroup(ac_circle_ur, ac_wave_ur)
        circuit_cap_ur = VGroup(wire_top_ur, wire_bot_ur, wire_h_bot_ur, wire_r_bot_ur, wire_r_top_ur, wire_h_top_ur, cap_line_top_ur, cap_line_bot_ur, ac_source_ur)
        for m in circuit_cap_ur:
            m.fix_in_frame()

        # AC + inductor circuit (Impedance3 style), lower right
        ind_center_lr = np.array([4.1, -1.8, 0])
        wx_left_lr = ind_center_lr[0] - 2.5
        wx_right_lr = ind_center_lr[0] + 2.5
        wy_top_lr = ind_center_lr[1] + 1.5
        wy_bot_lr = ind_center_lr[1] - 1.5
        bottom_center_x_lr = (wx_left_lr + wx_right_lr) / 2
        ind_gap = 0.8
        ind_r = ind_gap / 6
        wire_left_top_lr = Line(np.array([wx_left_lr, ind_center_lr[1] + 0.3, 0]), np.array([wx_left_lr, wy_top_lr, 0]), stroke_color=WHITE, stroke_width=4)
        wire_left_bot_lr = Line(np.array([wx_left_lr, ind_center_lr[1] - 0.3, 0]), np.array([wx_left_lr, wy_bot_lr, 0]), stroke_color=WHITE, stroke_width=4)
        wire_bottom_left_lr = Line(np.array([wx_left_lr, wy_bot_lr, 0]), np.array([bottom_center_x_lr - ind_gap / 2, wy_bot_lr, 0]), stroke_color=WHITE, stroke_width=4)
        wire_bottom_right_lr = Line(np.array([bottom_center_x_lr + ind_gap / 2, wy_bot_lr, 0]), np.array([wx_right_lr, wy_bot_lr, 0]), stroke_color=WHITE, stroke_width=4)
        wire_right_lr = Line(np.array([wx_right_lr, wy_bot_lr, 0]), np.array([wx_right_lr, wy_top_lr, 0]), stroke_color=WHITE, stroke_width=4)
        wire_top_h_lr = Line(np.array([wx_right_lr, wy_top_lr, 0]), np.array([wx_left_lr, wy_top_lr, 0]), stroke_color=WHITE, stroke_width=4)
        arc_cents_lr = [
            np.array([bottom_center_x_lr - ind_gap / 3, wy_bot_lr, 0]),
            np.array([bottom_center_x_lr, wy_bot_lr, 0]),
            np.array([bottom_center_x_lr + ind_gap / 3, wy_bot_lr, 0]),
        ]
        inductor_arcs_lr = VGroup(*[Arc(start_angle=PI, angle=PI, radius=ind_r, n_components=12, arc_center=ac).set_stroke(WHITE, width=3) for ac in arc_cents_lr])
        ac_circle_lr = Circle(radius=0.3, stroke_color=WHITE, stroke_width=3, fill_opacity=0).move_to(np.array([wx_left_lr, ind_center_lr[1], 0]))
        wave_pts_lr = []
        for i in range(50):
            tt = i / 49
            wave_pts_lr.append([(tt - 0.5) * 0.3 * 1.6, 0.5 * 0.3 * np.sin(2 * PI * tt), 0])
        ac_wave_lr = VMobject().set_points_as_corners(wave_pts_lr).set_stroke(color=TEAL, width=4).move_to(np.array([wx_left_lr, ind_center_lr[1], 0]))
        ac_source_lr = VGroup(ac_circle_lr, ac_wave_lr)
        circuit_ind_lr = VGroup(wire_left_top_lr, wire_left_bot_lr, wire_bottom_left_lr, wire_bottom_right_lr, wire_right_lr, wire_top_h_lr, inductor_arcs_lr, ac_source_lr)
        for m in circuit_ind_lr:
            m.fix_in_frame()

        self.play(DrawBorderThenFill(circuit_cap_ur), DrawBorderThenFill(circuit_ind_lr), run_time=2)  # ⏱️ t = 0:28.50
        self.wait(3.5)  # ⏱️ t = 0:30.50

        # --- 7. Red glowdot + white tail on power curve, move along curve ~10 s ---
        origin_ax = axes.coords_to_point(0, 0)
        power_dot = GlowDot(radius=0.3, color=RED_A, glow_factor=3.0)
        power_dot.move_to(axes.coords_to_point(0, power_func_phased(0, PI / 2)))
        power_dot.fix_in_frame()
        power_trail = TracingTail(power_dot, time_traced=3.0, stroke_width=(0, 5), stroke_opacity=(0, 1))
        power_trail.fix_in_frame()
        time_tracker_p = ValueTracker(0.0)
        omega_slow = 2 * PI / 10.0  # one cycle in 10 s
        prev_t_p = [0.0]

        def update_power_dot(mob, dt):
            time_tracker_p.increment_value(dt)
            t_graph = (omega_slow * time_tracker_p.get_value()) % (2 * PI)
            P_val = power_func_phased(t_graph, PI / 2)
            power_dot.move_to(axes.coords_to_point(t_graph, P_val))
            if prev_t_p[0] > (2 * PI - 0.5) and t_graph < 0.5:
                power_trail.traced_points = []
                power_trail.time = 0.0
                power_trail.set_points_as_corners([power_dot.get_center()])
            prev_t_p[0] = t_graph

        power_trail.set_points_as_corners([power_dot.get_center()])
        self.add(power_trail)
        self.play(FadeIn(power_dot), run_time=1)  # ⏱️ t = 0:34.00
        power_dot.add_updater(update_power_dot)
        self.wait(10.0)  # ⏱️ t = 0:35.00
        power_dot.clear_updaters()
        self.wait(2.0)  # ⏱️ t = 0:45.00

        # --- 8. Fade out circuits and glowdot ---
        self.play(
            FadeOut(circuit_cap_ur), FadeOut(circuit_ind_lr),
            FadeOut(power_dot), run_time=1,
        )  # ⏱️ t = 0:47.00
        self.remove(power_trail)
        self.wait(3)  # ⏱️ t = 0:48.00


        # --- 8b. Highlight current curve; animate phase from 90° back to 45° with power curve updating ---
        self.play(Indicate(current_curve_phased, color=YELLOW, run_time=1))  # ⏱️ t = 0:51.00
        self.wait(0.5)  # ⏱️ t = 0:52.00
        phase_dummy_back = Dot().set_opacity(0)
        phase_dummy_back.add_updater(update_curves_with_phase)
        self.add(phase_dummy_back)
        self.play(phase_shift_tracker.animate.set_value(PI / 4), run_time=4.0)  # ⏱️ t = 0:52.50
        phase_dummy_back.clear_updaters()
        self.remove(phase_dummy_back)
        self.wait(8.5)  # ⏱️ t = 0:56.50

        # --- 9. Power triangle: first fade in the three text labels, then shifts + equations, then arrows, then angle ---
        tri_origin = np.array([2.15, -1, 0])
        P_real_len = 2.6
        P_react_len = 2
        tip_real = tri_origin + np.array([P_real_len, 0, 0])
        tip_react = tip_real + np.array([0, P_react_len, 0])
        arrow_real = Arrow(tri_origin, tip_real, buff=0, stroke_width=4, max_tip_length_to_length_ratio=0.2, color=PURPLE_A).set_color(PURPLE_A)
        arrow_real.fix_in_frame()
        arrow_react = Arrow(tip_real, tip_react, buff=0, stroke_width=4, max_tip_length_to_length_ratio=0.2, color=BLUE_B).set_color(BLUE_B)
        arrow_react.fix_in_frame()
        arrow_app = Arrow(tri_origin, tip_react, buff=0, stroke_width=4, max_tip_length_to_length_ratio=0.2, color=GOLD).set_color(GOLD)
        arrow_app.fix_in_frame()
        label_real = TexText("Real \\\\ Power", font_size=32, color=PURPLE_A)
        label_real[0:4].set_color(PURPLE_A)
        label_real.next_to(arrow_real, DOWN, buff=0.12)
        label_real.fix_in_frame()
        label_react = TexText("Reactive \\\\ Power", font_size=32, color=BLUE_B)
        label_react[0:8].set_color(BLUE_B)
        label_react.next_to(arrow_react, RIGHT, buff=0.12)
        label_react.fix_in_frame()
        label_app = TexText("Apparent \\\\ Power", font_size=32, color=GOLD)
        label_app[0:8].set_color(GOLD)
        label_app.next_to(arrow_app, LEFT, buff=0.12).shift(1.2 * RIGHT + 0.4 * UP)
        label_app.fix_in_frame()
        self.play(FadeIn(label_real), run_time=1.0)  # ⏱️ t = 1:05.00
        # self.wait(0.2)
        self.play(FadeIn(label_react), run_time=1.0)  # ⏱️ t = 1:06.00
        self.wait(0.2)  # ⏱️ t = 1:07.00
        self.play(FadeIn(label_app), run_time=1.0)  # ⏱️ t = 1:07.20
        self.wait(3.3)  # ⏱️ t = 1:08.20
        # Shift labels and fade in equations simultaneously
        label_real.generate_target()
        label_real.target.shift(LEFT * 0.8)
        eq_real = Tex(r"= I_{\text{RMS}} V_{\text{RMS}} \cos(\phi)", font_size=28, color=WHITE, t2c={r"\phi": BLUE_B, r"I": RED_A, r"V": TEAL})
        eq_real.next_to(label_real.target, RIGHT, buff=0.1)
        eq_real.fix_in_frame()
        label_react.generate_target()
        label_react.target.shift(UP * 0.3)
        eq_react = Tex(r"= I_{\text{RMS}} V_{\text{RMS}} \sin(\phi)", font_size=28, color=WHITE, t2c={r"\phi": BLUE_B, r"I": RED_A, r"V": TEAL})
        eq_react.next_to(label_react.target, DOWN, buff=0.12).shift(0.4*RIGHT)
        eq_react.fix_in_frame()
        label_app.generate_target()
        label_app.target.shift(LEFT * 0.3+UP*0.3)
        eq_app = Tex(r"= I_{\text{RMS}} V_{\text{RMS}}", font_size=28, color=WHITE, t2c = {r"I": RED_A, r"V": TEAL})
        eq_app.next_to(label_app.target, DOWN, buff=0.1)
        eq_app.fix_in_frame()
        self.play(
            MoveToTarget(label_real),
            MoveToTarget(label_react),
            MoveToTarget(label_app),
            FadeIn(eq_real),
            FadeIn(eq_react),
            FadeIn(eq_app),
            run_time=1.5,
        )  # ⏱️ t = 1:11.50
        self.wait(1)  # ⏱️ t = 1:13.00
        # Grow arrows one after the other
        self.play(GrowArrow(arrow_real), run_time=1.0)  # ⏱️ t = 1:14.00
        self.wait(0.5)  # ⏱️ t = 1:15.00
        self.play(GrowArrow(arrow_react), run_time=1.0)  # ⏱️ t = 1:15.50
        self.wait(0.5)  # ⏱️ t = 1:16.50
        self.play(GrowArrow(arrow_app), run_time=1.0)  # ⏱️ t = 1:17.00
        self.wait(0.5)  # ⏱️ t = 1:18.00
        # Animate in angle arc and φ label
        phi_rad_p = np.arctan2(P_react_len, P_real_len)
        arc_radius_phi_p = 0.8
        phi_arc_p = Arc(start_angle=0, angle=phi_rad_p, radius=arc_radius_phi_p, n_components=12, arc_center=tri_origin)
        phi_arc_p.set_stroke(BLUE_B, width=2)
        phi_arc_p.fix_in_frame()
        phi_label_p = Tex(r"\phi", font_size=32, color=BLUE_B).set_color(BLUE_B)
        phi_label_p.move_to(tri_origin + arc_radius_phi_p * 0.7 * np.array([np.cos(phi_rad_p / 2), np.sin(phi_rad_p / 2), 0]) + 0.4* RIGHT+0.12*UP)
        phi_label_p.fix_in_frame()
        self.play(ShowCreation(phi_arc_p), FadeIn(phi_label_p), run_time=1)  # ⏱️ t = 1:18.50
        self.wait(5.0)  # ⏱️ t = 1:19.50

        # --- 10. Shift diagram up; "This Lecture" + underline; then 1., 2., 3. placeholders ---
        power_tri_group = VGroup(arrow_real, arrow_react, arrow_app, label_real, label_react, label_app, eq_real, eq_react, eq_app, phi_arc_p, phi_label_p)
        power_tri_group.generate_target()
        power_tri_group.target.shift(UP * 2)
        self.play(MoveToTarget(power_tri_group), run_time=1.5)  # ⏱️ t = 1:24.50
        # self.wait(0.3)
        this_lecture = TexText("This Lecture", font_size=48, color=WHITE)
        this_lecture.next_to(power_tri_group, DOWN, buff=0.5).shift(0.5*LEFT)
        this_lecture.fix_in_frame()
        this_underline = Underline(this_lecture)
        this_underline.fix_in_frame()
        self.play(DrawBorderThenFill(this_lecture), ShowCreation(this_underline), run_time=2)  # ⏱️ t = 1:26.00
        self.wait(6.0)  # ⏱️ t = 1:28.00
        bullet1 = TexText("1. Instantaneous Power $P(t)$", font_size=36, color=WHITE, t2c = {"P": GREEN})
        bullet1.next_to(this_underline, DOWN, buff=0.35)
        bullet1[15].set_color(WHITE)
        bullet1.fix_in_frame()
        self.play(FadeIn(bullet1), run_time=2)  # ⏱️ t = 1:34.00
        self.wait(6)  # ⏱️ t = 1:36.00
        bullet2 = TexText("2. $P(t)$ of Resistors, Capacitors, Inductors", font_size=36, color=WHITE, t2c = {"P": GREEN})
        bullet2.next_to(bullet1, DOWN, buff=0.2)
        bullet2.fix_in_frame()
        self.play(FadeIn(bullet2), run_time=2)  # ⏱️ t = 1:42.00
        self.wait(7.5)  # ⏱️ t = 1:44.00
        bullet3 = TexText("3. Average Power, Power Factor", font_size=36, color=WHITE)
        bullet3.next_to(bullet2, DOWN, buff=0.2)
        bullet3.fix_in_frame()
        self.play(FadeIn(bullet3), run_time=2)  # ⏱️ t = 1:51.50
        self.wait(5.5)  # ⏱️ t = 1:53.50
        self.play(FlashAround(phi_label_p),run_time=2)  # ⏱️ t = 1:59.00
        self.wait(2.5)  # ⏱️ t = 2:01.00
        bullet4 = TexText("4. Real, Reactive, Apparent Power", font_size=36, color=WHITE)
        bullet4.next_to(bullet3, DOWN, buff=0.2)
        bullet4[2:6].set_color(PURPLE_A)
        bullet4[7:15].set_color(BLUE_B)
        bullet4[16:24].set_color(GOLD)
        bullet4.fix_in_frame()
        self.play(FadeIn(bullet4), run_time=2)  # ⏱️ t = 2:03.50
        self.wait(11.5)  # ⏱️ t = 2:05.50

        # --- 11. Fade out everything ---
        outro = Group(
            axes, x_label, y_label, voltage_curve, current_curve_phased, power_curve_phased,
            power_tri_group, this_lecture, this_underline, bullet1, bullet2, bullet3, bullet4
        )
        self.play(*(FadeOut(m) for m in outro), run_time=2)  # ⏱️ t = 2:17.00
        self.wait(0.2)  # ⏱️ t = 2:19.00


class Power2(InteractiveScene):
    """P(t) = dU/dt; U(t) branches to Static (fields) and To move (move charge); circuit + 3D capacitor charging."""
    def construct(self):
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.0), 8.0)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_6_Power/audio/Power_2.mp3')

        # --- 1. Equation P(t) = dU(t)/dt: first P(t), then the rest; P green, U yellow ---
        p_part = Tex(r"P(t)", font_size=48, color=WHITE, t2c={"P": GREEN})
        p_part.move_to(np.array([0, 0, 0]))
        p_part.fix_in_frame()
        eq_rest = Tex(
            r"= \frac{dU(t)}{dt}",
            font_size=48,
            color=WHITE,
            t2c={"U": PINK},
        )
        eq_rest.next_to(p_part, RIGHT, buff=0.2)
        eq_rest.fix_in_frame()
        self.wait(1)  # ⏱️ t = 0:00.00
        self.play(DrawBorderThenFill(p_part), run_time=2)  # ⏱️ t = 0:01.00
        self.wait(3)  # ⏱️ t = 0:03.00
        self.play(DrawBorderThenFill(eq_rest), run_time=2)  # ⏱️ t = 0:06.00
        self.wait(2)  # ⏱️ t = 0:08.00

        # --- 2. Fade out all except U(t); shift U(t) left and slightly down ---
        u_part = eq_rest.get_part_by_tex("U(t)")
        u_standalone = Tex(r"U(t)", font_size=48, color=YELLOW,t2c={"U": PINK})
        u_standalone.move_to(u_part.get_center()).shift(0.11*RIGHT+0.05*UP)
        u_standalone.fix_in_frame()
        # self.add(u_standalone)
        self.play(FadeIn(u_standalone),FadeOut(p_part), FadeOut(eq_rest), run_time=1)  # ⏱️ t = 0:10.00
        self.play(u_standalone.animate.shift(LEFT * 2.11 + DOWN * 0.45), run_time=1)  # ⏱️ t = 0:11.00
        # self.wait(0.3)

        # --- 3. Arrow right and up to "Static:" and "Electromagnetic Fields" ---
        u_center = u_standalone.get_center()
        arrow_static_end = u_center + np.array([2.2, 1.2, 0])
        arrow_static = Arrow(u_center+ np.array([0.3, 0.2, 0]), arrow_static_end, buff=0.15, stroke_width=3, max_tip_length_to_length_ratio=0.15)
        arrow_static.fix_in_frame()
        static_heading = TexText(r"\underline{Stored:}", font_size=40, color=WHITE)
        static_heading.move_to(arrow_static_end + np.array([0.9, 0.7, 0]))
        static_heading.fix_in_frame()
        static_sub = TexText(r"Electromagnetic \\ Fields", font_size=32, color=WHITE).set_color_by_gradient(YELLOW,PURPLE)
        static_sub.next_to(static_heading, DOWN, buff=0.15)
        static_sub.fix_in_frame()
        self.play(GrowArrow(arrow_static), run_time=1)  # ⏱️ t = 0:12.00
        self.play(FadeIn(static_heading), run_time=1)  # ⏱️ t = 0:13.00
        self.play(FadeIn(static_sub), run_time=1)  # ⏱️ t = 0:14.00
        self.wait(1)  # ⏱️ t = 0:15.00

        # --- 4. Second arrow right and down; "To move:" and "Move charge" ---
        arrow_move_end = u_center + np.array([2.2, -1.2, 0])
        arrow_move = Arrow(u_center + np.array([0.3, -0.2, 0]), arrow_move_end, buff=0.15, stroke_width=3, max_tip_length_to_length_ratio=0.15)
        arrow_move.fix_in_frame()
        move_heading = TexText(r"\underline{Transferred:}", font_size=40, color=WHITE)
        move_heading.move_to(arrow_move_end + np.array([0.9, -0.2, 0]))
        move_heading.fix_in_frame()
        move_sub = TexText("Charge Flow", font_size=32, color=WHITE).set_color(RED_A)
        move_sub.next_to(move_heading, DOWN, buff=0.15)
        move_sub.fix_in_frame()
        self.play(GrowArrow(arrow_move), FadeIn(move_heading), run_time=1)  # ⏱️ t = 0:16.00
        self.wait(1)  # ⏱️ t = 0:17.00
        self.play(FadeIn(move_sub), run_time=1)  # ⏱️ t = 0:18.00

        self.wait(2.0)  # ⏱️ t = 0:19.00

        # --- 5. Shift whole left group further left ---
        left_group = VGroup(u_standalone, arrow_static, arrow_move, static_heading, static_sub, move_heading, move_sub)
        left_group.generate_target()
        left_group.target.shift(LEFT * 5)
        self.play(MoveToTarget(left_group), run_time=1)  # ⏱️ t = 0:21.00
        # self.wait(0.3)

        # --- 6. Series circuit (upper right) + 3D capacitor (as in Impedance2) ---
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        wire_y_top = 1.5
        wire_y_bottom = -1.5
        circuit_center_ur = np.array([4, 1.75, 0])
        wire_x_left = circuit_center_ur[0] - 2.5
        wire_x_right = circuit_center_ur[0] + 2.5
        circuit_battery2 = VGroup(
            Line(np.array([-0.3, -0.3, 0]), np.array([0.3, -0.3, 0]), stroke_width=3, color=WHITE),
            Line(np.array([-0.5, -0.1, 0]), np.array([0.5, -0.1, 0]), stroke_width=3, color=WHITE),
            Line(np.array([-0.3, 0.1, 0]), np.array([0.3, 0.1, 0]), stroke_width=3, color=WHITE),
            Line(np.array([-0.5, 0.3, 0]), np.array([0.5, 0.3, 0]), stroke_width=3, color=WHITE),
            Line(np.array([0, -0.1, 0]), np.array([0, 0.1, 0]), stroke_width=2, color=WHITE),
        )
        circuit_battery2.move_to(np.array([wire_x_left, circuit_center_ur[1], 0]))
        plus2 = TexText("+", font_size=18, color=vibrant_red).set_color(vibrant_red).next_to(circuit_battery2[3], UP, buff=0.1).shift(0.15 * RIGHT)
        minus2 = TexText(r"$-$", font_size=18, color=vibrant_blue).set_color(vibrant_blue).next_to(circuit_battery2[0], DOWN, buff=0.1).shift(0.15 * RIGHT)
        wire_top2 = Line(np.array([wire_x_left, circuit_center_ur[1] + 0.3, 0]), np.array([wire_x_left, circuit_center_ur[1] + wire_y_top, 0]), stroke_color=WHITE, stroke_width=4)
        wire_bot2 = Line(np.array([wire_x_left, circuit_center_ur[1] - 0.3, 0]), np.array([wire_x_left, circuit_center_ur[1] + wire_y_bottom, 0]), stroke_color=WHITE, stroke_width=4)
        wire_h_bot2 = Line(np.array([wire_x_left, circuit_center_ur[1] + wire_y_bottom, 0]), np.array([wire_x_right, circuit_center_ur[1] + wire_y_bottom, 0]), stroke_color=WHITE, stroke_width=4)
        wire_r_bot2 = Line(np.array([wire_x_right, circuit_center_ur[1] + wire_y_bottom, 0]), np.array([wire_x_right, circuit_center_ur[1] - 0.1, 0]), stroke_color=WHITE, stroke_width=4)
        wire_r_top2 = Line(np.array([wire_x_right, circuit_center_ur[1] + 0.1, 0]), np.array([wire_x_right, circuit_center_ur[1] + wire_y_top, 0]), stroke_color=WHITE, stroke_width=4)
        wire_h_top2 = Line(np.array([wire_x_right, circuit_center_ur[1] + wire_y_top, 0]), np.array([wire_x_left, circuit_center_ur[1] + wire_y_top, 0]), stroke_color=WHITE, stroke_width=4)
        cap_gap = 0.1
        cap_line_top = Line(np.array([wire_x_right - 0.4, circuit_center_ur[1] + cap_gap, 0]), np.array([wire_x_right + 0.4, circuit_center_ur[1] + cap_gap, 0]), stroke_color=WHITE, stroke_width=4)
        cap_line_bot = Line(np.array([wire_x_right - 0.4, circuit_center_ur[1] - cap_gap, 0]), np.array([wire_x_right + 0.4, circuit_center_ur[1] - cap_gap, 0]), stroke_color=WHITE, stroke_width=4)
        circuit_cap_symbol = VGroup(cap_line_top, cap_line_bot)
        circuit_wires2 = VGroup(wire_top2, wire_bot2, wire_h_bot2, wire_r_bot2, wire_r_top2, wire_h_top2)
        for m in circuit_wires2:
            m.fix_in_frame()
        circuit_battery2.fix_in_frame()
        plus2.fix_in_frame()
        minus2.fix_in_frame()
        circuit_cap_symbol.fix_in_frame()

        # 3D capacitor (Impedance2 style)
        metallic_silver = "#C0C0C0"
        plate_width = 3.5
        plate_height = 3.5
        plate_thickness = 0.15
        plate_separation = 1.2

        def create_plate_box(width, height, thickness, plate_color):
            box = Group()
            def front_face(u, v):
                return np.array([u, -thickness/2, v])
            def back_face(u, v):
                return np.array([u, thickness/2, v])
            def top_face(u, v):
                return np.array([u, v, height/2])
            def bottom_face(u, v):
                return np.array([u, v, -height/2])
            def left_face(u, v):
                return np.array([-width/2, u, v])
            def right_face(u, v):
                return np.array([width/2, u, v])
            for uv_func, u_r, v_r in [
                (front_face, (-width/2, width/2), (-height/2, height/2)),
                (back_face, (-width/2, width/2), (-height/2, height/2)),
                (top_face, (-width/2, width/2), (-thickness/2, thickness/2)),
                (bottom_face, (-width/2, width/2), (-thickness/2, thickness/2)),
                (left_face, (-thickness/2, thickness/2), (-height/2, height/2)),
                (right_face, (-thickness/2, thickness/2), (-height/2, height/2)),
            ]:
                face = ParametricSurface(uv_func=uv_func, u_range=u_r, v_range=v_r, resolution=(12, 12), color=plate_color)
                face.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
                box.add(face)
            return box

        cap_center_x = 3.5
        cap_center_y = -1.75
        top_plate_3d = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        top_plate_3d.move_to(np.array([cap_center_x, cap_center_y + plate_separation/2, 0]))
        bottom_plate_3d = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        bottom_plate_3d.move_to(np.array([cap_center_x, cap_center_y - plate_separation/2, 0]))
        wire_length = 0.75
        wire_radius = 0.08
        top_wire_3d = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire_3d.move_to(top_plate_3d.get_center() + np.array([0, plate_thickness/2 + wire_length/2, 0]))
        top_wire_3d.set_color(metallic_silver)
        bottom_wire_3d = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire_3d.move_to(bottom_plate_3d.get_center() + np.array([0, -plate_thickness/2 - wire_length/2, 0]))
        bottom_wire_3d.set_color(metallic_silver)
        capacitor_3d_group = Group(top_plate_3d, bottom_plate_3d, top_wire_3d, bottom_wire_3d)

        plate_span_y = plate_separation - plate_thickness
        edge_buffer = 0.2
        num_ax, num_az = 5, 5
        arrow_sx = (plate_width - 2*edge_buffer) / (num_ax - 1) if num_ax > 1 else 0
        arrow_sz = (plate_height - 2*edge_buffer) / (num_az - 1) if num_az > 1 else 0
        field_lines_3d = Group()
        cap_center = np.array([cap_center_x, cap_center_y, 0])
        for ix in range(num_ax):
            for iz in range(num_az):
                xo = -plate_width/2 + edge_buffer + ix * arrow_sx
                zo = -plate_height/2 + edge_buffer + iz * arrow_sz
                start_pt = cap_center + np.array([xo, plate_separation/2 - plate_thickness/2, zo])
                end_pt = start_pt - np.array([0, plate_span_y, 0])
                arrow = Arrow3D(start=start_pt, end=end_pt, thickness=0.08, height=0.22, base_radius=0.085, color=YELLOW)
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_color(YELLOW)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_color(YELLOW)
                field_lines_3d.add(arrow)

        # Set opacity on every part of an Arrow3D (avoids 3D bug where cone/shaft parts stay black when invisible)
        def set_arrow3d_opacity(arrow, opacity):
            arrow.set_opacity(opacity)
            if hasattr(arrow, "shaft") and arrow.shaft is not None:
                arrow.shaft.set_opacity(opacity)
            if hasattr(arrow, "cone") and arrow.cone is not None:
                arrow.cone.set_opacity(opacity)
                if hasattr(arrow.cone, "cone_surface"):
                    arrow.cone.cone_surface.set_opacity(opacity)
                if hasattr(arrow.cone, "base_cap"):
                    arrow.cone.base_cap.set_opacity(opacity)

        self.play(
            DrawBorderThenFill(circuit_battery2),
            DrawBorderThenFill(circuit_wires2),
            DrawBorderThenFill(plus2),
            DrawBorderThenFill(minus2),
            DrawBorderThenFill(circuit_cap_symbol),
            DrawMeshThenFill3D(capacitor_3d_group),
            run_time=2,
        )  # ⏱️ t = 0:22.00
        self.wait(0.5)  # ⏱️ t = 0:24.00

        # Add field lines after capacitor is drawn (same as impedance.py); set all to 0 so they fade in during charging
        self.add(field_lines_3d)
        for arr in field_lines_3d:
            set_arrow3d_opacity(arr, 0)

        # --- 7. Charging animation: circuit and capacitor charge, field lines appear (Impedance2 style) ---
        upper_circuit_wires = VGroup(wire_top2, wire_h_top2, wire_r_top2)
        lower_circuit_wires = VGroup(wire_bot2, wire_h_bot2, wire_r_bot2)

        def update_charging(mob, alpha):
            for face in top_plate_3d:
                if hasattr(face, "set_color"):
                    face.set_color(interpolate_color(metallic_silver, vibrant_red, alpha))
            for face in bottom_plate_3d:
                if hasattr(face, "set_color"):
                    face.set_color(interpolate_color(metallic_silver, vibrant_blue, alpha))
            top_wire_3d.set_color(interpolate_color(metallic_silver, vibrant_red, alpha))
            bottom_wire_3d.set_color(interpolate_color(metallic_silver, vibrant_blue, alpha))
            for arr in field_lines_3d:
                set_arrow3d_opacity(arr, alpha)
            for w in upper_circuit_wires:
                w.set_color(interpolate_color(WHITE, vibrant_red, alpha))
            for w in lower_circuit_wires:
                w.set_color(interpolate_color(WHITE, vibrant_blue, alpha))
            cap_line_top.set_color(interpolate_color(WHITE, vibrant_red, alpha))
            cap_line_bot.set_color(interpolate_color(WHITE, vibrant_blue, alpha))

        dummy_charge = Dot().set_opacity(0)
        self.add(dummy_charge)
        self.play(UpdateFromAlphaFunc(dummy_charge, lambda m, a: update_charging(m, a), run_time=3))  # ⏱️ t = 0:24.50
        self.remove(dummy_charge)
        self.wait(6.5)  # ⏱️ t = 0:27.50

        # --- 8. Fade out arrows and static/move text ---
        self.play(
            FadeOut(arrow_static), FadeOut(arrow_move),
            FadeOut(static_heading), FadeOut(static_sub),
            FadeOut(move_heading), FadeOut(move_sub),
            run_time=1,
        )  # ⏱️ t = 0:34.00
        self.wait(0.5)  # ⏱️ t = 0:35.00

        # --- 9. V (TEAL) next to battery ---
        V_tex = Tex(r"V(t)", font_size=40, color=TEAL,t2c = {r"V": TEAL})
        V_tex.next_to(circuit_battery2, LEFT, buff=0.25)
        V_tex.fix_in_frame()
        self.play(FadeIn(V_tex), run_time=1.5)  # ⏱️ t = 0:35.50
        self.wait(10.5)  # ⏱️ t = 0:37.00

        # --- 10. U(t) -> dU(t); add '='; V -> V(t) right of '='; fade in dQ(t) (Q metallic silver) ---
        dU_t = Tex(r"dU(t)", font_size=48, color=WHITE, t2c={"U": PINK})
        dU_t.move_to(u_standalone.get_center())
        dU_t.fix_in_frame()
        self.play(Transform(u_standalone, dU_t), run_time=1)  # ⏱️ t = 0:47.50
        eq_sign = Tex(r"=", font_size=48, color=WHITE)
        eq_sign.next_to(u_standalone, RIGHT, buff=0.2)
        eq_sign.fix_in_frame()
        V_t_tex = Tex(r"V(t)", font_size=48, color=WHITE, t2c={"V": TEAL})
        V_t_tex.next_to(eq_sign, RIGHT, buff=0.2)
        V_t_tex.fix_in_frame()
        self.wait(1)  # ⏱️ t = 0:48.50
        self.play(FadeIn(eq_sign), Transform(V_tex, V_t_tex), run_time=1)  # ⏱️ t = 0:49.50
        dQ_t = Tex(r"dQ(t)", font_size=48, color=WHITE, t2c={"Q": metallic_silver})
        dQ_t.next_to(V_tex, RIGHT, buff=0.2)
        dQ_t.fix_in_frame()
        self.wait(1.5)  # ⏱️ t = 0:50.50
        self.play(FadeIn(dQ_t), run_time=1)  # ⏱️ t = 0:52.00
        self.wait(7)  # ⏱️ t = 0:53.00

        # --- 11. dU(t) -> dU(t)/dt; dQ(t) -> dQ(t)/dt; fade in '= P(t)' (P green) ---
        du_dt_tex = Tex(r"\frac{dU(t)}{dt}", font_size=48, color=WHITE, t2c={"U": PINK})
        du_dt_tex.move_to(u_standalone.get_center())
        du_dt_tex.fix_in_frame()
        dq_dt_tex = Tex(r"\frac{dQ(t)}{dt}", font_size=48, color=WHITE, t2c={"Q": metallic_silver})
        dq_dt_tex.move_to(dQ_t.get_center())
        dq_dt_tex.fix_in_frame()
        P_tex = Tex(r"= P(t)", font_size=48, color=WHITE, t2c={"P": GREEN})
        P_tex.next_to(dQ_t, RIGHT, buff=0.2)
        P_tex.fix_in_frame()
        self.play(
            Transform(u_standalone, du_dt_tex),
            Transform(dQ_t, dq_dt_tex),
            run_time=1.5,
        )  # ⏱️ t = 1:00.00
        self.play(FadeIn(P_tex), run_time=1)  # ⏱️ t = 1:01.50
        self.wait(3.5)  # ⏱️ t = 1:02.50

        # --- 12. FlashAround dQ/dt; transform to I(t) (I RED_A) ---
        self.play(FlashAround(dQ_t, color=YELLOW, buff=0.08, run_time=2.0))  # ⏱️ t = 1:06.00
        i_t_tex = Tex(r"I(t)", font_size=48, color=WHITE, t2c={"I": RED_A})
        i_t_tex.move_to(dQ_t.get_center())
        i_t_tex.fix_in_frame()
        self.wait(1.5)  # ⏱️ t = 1:08.00
        self.play(Transform(dQ_t, i_t_tex), run_time=1)  # ⏱️ t = 1:09.50
        self.wait(1)  # ⏱️ t = 1:10.50

        # --- 12b. Fade out equation row; fade in P(t) = I(t)V(t) in its place ---
        equation_row = VGroup(u_standalone, eq_sign, V_tex, dQ_t, P_tex)
        eq_piv = Tex(
            r"P(t) = I(t) \, V(t)",
            font_size=48,
            color=WHITE,
            t2c={"P": GREEN, "I": RED_A, "V": TEAL},
        )
        eq_piv.move_to(equation_row.get_center())
        eq_piv.fix_in_frame()

        # --- 13. Fade out colouring and field lines (reverse to white/silver) ---
        def reverse_to_neutral(alpha):
            for face in top_plate_3d:
                if hasattr(face, "set_color"):
                    face.set_color(interpolate_color(vibrant_red, metallic_silver, alpha))
            for face in bottom_plate_3d:
                if hasattr(face, "set_color"):
                    face.set_color(interpolate_color(vibrant_blue, metallic_silver, alpha))
            top_wire_3d.set_color(interpolate_color(vibrant_red, metallic_silver, alpha))
            bottom_wire_3d.set_color(interpolate_color(vibrant_blue, metallic_silver, alpha))
            for arr in field_lines_3d:
                set_arrow3d_opacity(arr, 1 - alpha)
            for w in upper_circuit_wires:
                w.set_color(interpolate_color(vibrant_red, WHITE, alpha))
            for w in lower_circuit_wires:
                w.set_color(interpolate_color(vibrant_blue, WHITE, alpha))
            cap_line_top.set_color(interpolate_color(vibrant_red, WHITE, alpha))
            cap_line_bot.set_color(interpolate_color(vibrant_blue, WHITE, alpha))

        dummy_rev = Dot().set_opacity(0)
        self.add(dummy_rev)
        self.play(UpdateFromAlphaFunc(dummy_rev, lambda m, a: reverse_to_neutral(a)),FadeOut(equation_row), FadeIn(eq_piv), run_time=1.5)  # ⏱️ t = 1:11.50
        self.remove(dummy_rev)
        self.remove(field_lines_3d)
        # self.wait(0.5)
        self.wait(0.5)  # ⏱️ t = 1:13.00


        # --- 14. Fade out battery; fade in AC voltage source ---
        ac_source_position2 = np.array([wire_x_left, circuit_center_ur[1], 0])
        ac_radius2 = 0.3
        ac_source_circle2 = Circle(radius=ac_radius2, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        ac_source_circle2.move_to(ac_source_position2)
        wave_pts2 = []
        for i in range(50):
            t = i / 49
            x = (t - 0.5) * ac_radius2 * 1.6
            y = 0.5 * ac_radius2 * np.sin(2 * PI * t)
            wave_pts2.append([x, y, 0])
        ac_source_wave2 = VMobject()
        ac_source_wave2.set_points_as_corners(wave_pts2)
        ac_source_wave2.set_stroke(color=TEAL, width=4)
        ac_source_wave2.move_to(ac_source_position2)
        ac_source_symbol2 = VGroup(ac_source_circle2, ac_source_wave2)
        ac_source_symbol2.fix_in_frame()
        self.play(
            FadeOut(circuit_battery2),
            FadeOut(plus2),
            FadeOut(minus2),
            FadeIn(ac_source_symbol2),
            run_time=1,
        )  # ⏱️ t = 1:13.50
        self.wait(0.5)  # ⏱️ t = 1:14.50

        # --- 15. AC capacitor: alternating red/blue (Impedance2 style), field lines both directions ---
        field_lines_3d_up = Group()
        for ix in range(num_ax):
            for iz in range(num_az):
                xo = -plate_width/2 + edge_buffer + ix * arrow_sx
                zo = -plate_height/2 + edge_buffer + iz * arrow_sz
                start_pt = cap_center + np.array([xo, plate_separation/2 - plate_thickness/2, zo])
                end_pt = start_pt - np.array([0, plate_span_y, 0])
                arrow_up = Arrow3D(start=end_pt, end=start_pt, thickness=0.08, height=0.22, base_radius=0.085, color=YELLOW)
                if hasattr(arrow_up, "shaft"):
                    arrow_up.shaft.set_color(YELLOW)
                if hasattr(arrow_up, "cone"):
                    arrow_up.cone.set_color(YELLOW)
                set_arrow3d_opacity(arrow_up, 0)
                field_lines_3d_up.add(arrow_up)
        self.add(field_lines_3d_up)

        omega_ac_cap = 2 * PI / 3.0
        ac_duration = 6.0
        time_tracker_ac = ValueTracker(0.0)
        field_visibility_threshold = 0.02
        down_arrows_in_scene = [False]
        up_arrows_in_scene = [False]

        def ac_phase_to_top_color(s):
            if s >= 0:
                return interpolate_color(WHITE, vibrant_red, s)
            return interpolate_color(WHITE, vibrant_blue, -s)

        def ac_phase_to_bottom_color(s):
            if s >= 0:
                return interpolate_color(WHITE, vibrant_blue, s)
            return interpolate_color(WHITE, vibrant_red, -s)

        def update_ac_capacitor(mob, dt):
            t = time_tracker_ac.get_value()
            s = np.sin(omega_ac_cap * t)
            op_down = max(0.0, s)
            op_up = max(0.0, -s)
            for face in top_plate_3d:
                if hasattr(face, "set_color"):
                    face.set_color(ac_phase_to_top_color(s))
            for face in bottom_plate_3d:
                if hasattr(face, "set_color"):
                    face.set_color(ac_phase_to_bottom_color(s))
            top_wire_3d.set_color(ac_phase_to_top_color(s))
            bottom_wire_3d.set_color(ac_phase_to_bottom_color(s))
            if op_down > field_visibility_threshold:
                if not down_arrows_in_scene[0]:
                    self.add(field_lines_3d)
                    down_arrows_in_scene[0] = True
                for arr in field_lines_3d:
                    set_arrow3d_opacity(arr, op_down)
            else:
                if down_arrows_in_scene[0]:
                    self.remove(field_lines_3d)
                    down_arrows_in_scene[0] = False
            if op_up > field_visibility_threshold:
                if not up_arrows_in_scene[0]:
                    self.add(field_lines_3d_up)
                    up_arrows_in_scene[0] = True
                for arr in field_lines_3d_up:
                    set_arrow3d_opacity(arr, op_up)
            else:
                if up_arrows_in_scene[0]:
                    self.remove(field_lines_3d_up)
                    up_arrows_in_scene[0] = False
            for w in upper_circuit_wires:
                w.set_color(ac_phase_to_top_color(s))
            for w in lower_circuit_wires:
                w.set_color(ac_phase_to_bottom_color(s))
            cap_line_top.set_color(ac_phase_to_top_color(s))
            cap_line_bot.set_color(ac_phase_to_bottom_color(s))

        self.remove(field_lines_3d)
        self.remove(field_lines_3d_up)
        dummy_ac = Dot().set_opacity(0)
        dummy_ac.add_updater(update_ac_capacitor)
        time_tracker_ac.set_value(0)
        self.add(dummy_ac)
        self.play(time_tracker_ac.animate.set_value(ac_duration), run_time=6, rate_func=linear)  # ⏱️ t = 1:15.00
        dummy_ac.clear_updaters()
        self.remove(dummy_ac)
        self.wait(0.5)  # ⏱️ t = 1:21.00

        # --- 16. Stop at discharged state: set everything to neutral (s=0) ---
        for face in top_plate_3d:
            if hasattr(face, "set_color"):
                face.set_color(metallic_silver)
        for face in bottom_plate_3d:
            if hasattr(face, "set_color"):
                face.set_color(metallic_silver)
        top_wire_3d.set_color(metallic_silver)
        bottom_wire_3d.set_color(metallic_silver)
        for w in upper_circuit_wires:
            w.set_color(WHITE)
        for w in lower_circuit_wires:
            w.set_color(WHITE)
        cap_line_top.set_color(WHITE)
        cap_line_bot.set_color(WHITE)
        # self.wait(1.5)

        # --- 17. Animate in "Instantaneous Power" title above equation with Underline below it ---
        instant_power_title = TexText("Instantaneous Power", font_size=40, color=WHITE)
        instant_power_title.next_to(eq_piv, UP, buff=0.35)
        instant_power_title.fix_in_frame()
        underline_instant = Underline(instant_power_title)
        underline_instant.fix_in_frame()
        self.play(DrawBorderThenFill(instant_power_title), ShowCreation(underline_instant), run_time=1.0)  # ⏱️ t = 1:21.50
        # self.wait(1)
        # self.remove(field_lines_3d)
        # self.remove(field_lines_3d_up)
        time_tracker_ac = ValueTracker(0.0)

        dummy_ac = Dot().set_opacity(0)
        dummy_ac.add_updater(update_ac_capacitor)
        self.add(dummy_ac)
        self.play(time_tracker_ac.animate.set_value(ac_duration), run_time=6, rate_func=linear)  # ⏱️ t = 1:22.50
        dummy_ac.clear_updaters()
        self.remove(dummy_ac)
        if down_arrows_in_scene[0]:
            self.remove(field_lines_3d)
        if up_arrows_in_scene[0]:
            self.remove(field_lines_3d_up)



        # --- 18. Animate out: 3D capacitor only (keep Instantaneous Power title, underline, eq_piv for shift-up later) ---
        self.play(FadeOut(capacitor_3d_group), run_time=1.5)  # ⏱️ t = 1:28.50
        self.wait(1)  # ⏱️ t = 1:30.00

        # --- 19. Transform circuit to resistor on the right (Impedance2 style) ---
        resistor_width_2 = 0.3
        resistor_height_2 = 0.8
        wire_r_bot2_res = Line(
            np.array([wire_x_right, circuit_center_ur[1] + wire_y_bottom, 0]),
            np.array([wire_x_right, circuit_center_ur[1] - resistor_height_2 / 2, 0]),
            stroke_color=WHITE,
            stroke_width=4,
        )
        wire_r_bot2_res.fix_in_frame()
        wire_r_top2_res = Line(
            np.array([wire_x_right, circuit_center_ur[1] + resistor_height_2 / 2, 0]),
            np.array([wire_x_right, circuit_center_ur[1] + wire_y_top, 0]),
            stroke_color=WHITE,
            stroke_width=4,
        )
        wire_r_top2_res.fix_in_frame()
        resistor_symbol2 = Rectangle(
            width=resistor_width_2,
            height=resistor_height_2,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0,
        )
        resistor_symbol2.move_to(np.array([wire_x_right, circuit_center_ur[1], 0]))
        resistor_symbol2.fix_in_frame()
        self.play(
            Transform(wire_r_bot2, wire_r_bot2_res),
            Transform(wire_r_top2, wire_r_top2_res),
            FadeOut(circuit_cap_symbol),
            FadeIn(resistor_symbol2),
            run_time=1.5,
        )  # ⏱️ t = 1:31.00
        self.wait(1.5)  # ⏱️ t = 1:32.50

        # --- 20. Shift up the existing Instantaneous Power title, underline, and P(t)=I(t)V(t) equation by 2.5 ---
        instant_power_group = VGroup(instant_power_title, underline_instant, eq_piv)
        # self.play(, run_time=1)
        # self.wait(1.5)

        # --- 21. Animate in V, I, P vs t graph in lower left quadrant ---
        graph_center_ll = np.array([-3.2, -1.6, 0])
        axes_ll = Axes(
            x_range=[0, 2 * PI, PI / 2],
            y_range=[-2.2, 2.2, 0.5],
            width=5,
            height=3.5,
            axis_config={
                "color": WHITE,
                "stroke_width": 2,
                "include_tip": True,
                "include_ticks": False,
                "include_numbers": False,
            },
        )
        axes_ll.move_to(graph_center_ll)
        axes_ll.fix_in_frame()
        x_label_ll = Tex(r"t", font_size=32, color=WHITE).next_to(
            axes_ll.x_axis.get_end(), DOWN, buff=0.1
        )
        x_label_ll.fix_in_frame()
        y_label_ll = TexText(
            r"$V$, $I$, $P$",
            font_size=32,
            color=WHITE,
            t2c={"V": TEAL, "I": RED_A, "P": GREEN},
        )
        y_label_ll.next_to(axes_ll.y_axis.get_end(), LEFT, buff=0.12)
        y_label_ll.fix_in_frame()
        self.play(
            instant_power_group.animate.shift(UP * 3),
            DrawBorderThenFill(axes_ll),
            DrawBorderThenFill(x_label_ll),
            DrawBorderThenFill(y_label_ll),
            run_time=1.5,
        )  # ⏱️ t = 1:34.00
        # self.wait(0.3)

        # --- 22. Animate in V and I curves (Power1 style); simultaneously fade in equations to the right ---
        V_max_ll = 1.5
        R_ll = 2.0
        I_max_ll = V_max_ll / R_ll

        def voltage_func_ll(t):
            return V_max_ll * np.sin(t)

        def current_func_ll(t):
            return I_max_ll * np.sin(t)

        voltage_curve_ll = axes_ll.get_graph(
            voltage_func_ll, x_range=[0, 2 * PI], color=TEAL, stroke_width=4
        )
        voltage_curve_ll.fix_in_frame()
        current_curve_ll = axes_ll.get_graph(
            current_func_ll, x_range=[0, 2 * PI], color=RED_A, stroke_width=4
        )
        current_curve_ll.fix_in_frame()
        eq_V_ll = Tex(
            r"V(t) = V_0 \sin(\omega t)",
            font_size=32,
            color=WHITE,
            t2c={"V": TEAL, "V_0": TEAL},
        )
        eq_V_ll.next_to(axes_ll, RIGHT, buff=0.5).shift(UP * 0.6)
        eq_V_ll.fix_in_frame()
        eq_I_ll = Tex(
            r"I(t) = \frac{V_0}{R} \sin(\omega t)",
            font_size=32,
            color=WHITE,
            t2c={"I": RED_A, "V_0": TEAL, "R": PURPLE_A},
        )
        eq_I_ll.next_to(eq_V_ll, DOWN, buff=0.25)
        align_by_tex(eq_I_ll, eq_V_ll, "=")
        eq_I_ll.fix_in_frame()
        self.play(
            ShowCreation(voltage_curve_ll),
            ShowCreation(current_curve_ll),
            FadeIn(eq_V_ll),
            FadeIn(eq_I_ll),
            run_time=1.5,
        )  # ⏱️ t = 1:35.50
        self.wait(0.5)  # ⏱️ t = 1:37.00

        # --- 23. Animate in Power curve on same graph ---
        P_max_ll = (V_max_ll ** 2) / R_ll
        scale_P_ll = 1.8 / P_max_ll if P_max_ll > 0 else 1

        def power_func_ll(t):
            return scale_P_ll * (V_max_ll * I_max_ll * np.sin(t) ** 2)

        power_curve_ll = axes_ll.get_graph(
            power_func_ll, x_range=[0, 2 * PI], color=GREEN, stroke_width=4
        )
        power_curve_ll.fix_in_frame()
        self.play(ShowCreation(power_curve_ll), run_time=1.5)  # ⏱️ t = 1:37.50
        self.wait(10.5)  # ⏱️ t = 1:39.00

        # --- 24. Highlight power curve ---
        self.play(Indicate(power_curve_ll, color=YELLOW, run_time=1.0))  # ⏱️ t = 1:49.50
        # self.wait(0.5)

        # --- 25. Write P(t) = V_0^2/R sin^2(omega t) next to curve, in line with V and I equations ---
        eq_P_ll = Tex(
            r"P(t) = \frac{V_0^2}{R} \sin^2(\omega t)",
            font_size=32,
            color=WHITE,
            t2c={"P": GREEN, "V_0": TEAL, "R": PURPLE_A, r"\omega": WHITE},
        )
        eq_P_ll.next_to(eq_I_ll, DOWN, buff=0.25)
        align_by_tex(eq_P_ll, eq_V_ll, "=")
        eq_P_ll.fix_in_frame()
        self.play(DrawBorderThenFill(eq_P_ll), run_time=1.5)  # ⏱️ t = 1:50.50
        self.wait(2.0)  # ⏱️ t = 1:52.00

        # --- 26. Glowdot with tail on power curve; move steadily once over ~8 s, then fade out dot ---
        power_dot_ll = GlowDot(radius=0.22, color=GREEN, glow_factor=3.0)
        power_dot_ll.move_to(axes_ll.coords_to_point(0, power_func_ll(0)))
        power_dot_ll.fix_in_frame()
        power_trail_ll = TracingTail(
            power_dot_ll,
            time_traced=2.5,
            stroke_width=(0, 4),
            stroke_opacity=(0, 1),
            stroke_color=WHITE,
        )
        power_trail_ll.fix_in_frame()
        time_tracker_dot = ValueTracker(0.0)
        prev_t_dot = [0.0]

        def update_power_dot_ll(mob, dt):
            time_tracker_dot.increment_value(dt)
            T = time_tracker_dot.get_value()
            if T >= 6.0:
                return
            alpha = T / 6.0
            t_graph = alpha * 2 * PI
            P_val = power_func_ll(t_graph)
            power_dot_ll.move_to(axes_ll.coords_to_point(t_graph, P_val))
            if prev_t_dot[0] > (2 * PI - 0.3) and t_graph < 0.3:
                power_trail_ll.traced_points = []
                power_trail_ll.time = 0.0
                power_trail_ll.set_points_as_corners([power_dot_ll.get_center()])
            prev_t_dot[0] = t_graph

        power_trail_ll.set_points_as_corners([power_dot_ll.get_center()])
        self.add(power_trail_ll)
        self.play(FadeIn(power_dot_ll), run_time=1)  # ⏱️ t = 1:54.00
        power_dot_ll.add_updater(update_power_dot_ll)
        self.wait(6.0)  # ⏱️ t = 1:55.00
        power_dot_ll.clear_updaters()
        # self.wait(0.5)
        self.play(FadeOut(power_dot_ll), run_time=1)  # ⏱️ t = 2:01.00
        self.remove(power_trail_ll)
        # self.wait(1.0)

        # --- 27. Highlight power curve; fade in thick horizontal dashed line at average power + <P(t)> label ---
        self.play(Indicate(power_curve_ll, color=YELLOW, run_time=1.5))  # ⏱️ t = 2:02.00
        self.wait(0.5)  # ⏱️ t = 2:03.50
        P_avg_val = scale_P_ll * (V_max_ll ** 2 / R_ll) * 0.5
        dash_start = axes_ll.coords_to_point(0, P_avg_val)
        dash_end = axes_ll.coords_to_point(2 * PI, P_avg_val)
        avg_line = DashedLine(
            dash_start,
            dash_end,
            dash_length=0.15,
            stroke_width=3.5,
            stroke_color=GREEN,
        )
        avg_line.fix_in_frame()
        label_avg = Tex(r"\langle P(t) \rangle", font_size=32, color=YELLOW, t2c = {"P":GREEN})
        label_avg.next_to(avg_line, LEFT, buff=0.2)
        label_avg.fix_in_frame()
        self.play(FadeIn(avg_line), FadeIn(label_avg), run_time=1.5)  # ⏱️ t = 2:04.00
        self.wait(6.5)  # ⏱️ t = 2:05.50

        # --- 28. Highlight dashed line briefly; then fade out line, label, current eq, power eq, power curve, current curve ---
        self.play(Indicate(avg_line, color=YELLOW, run_time=1))  # ⏱️ t = 2:12.00
        self.wait(4.5)  # ⏱️ t = 2:13.00
        self.play(
            FadeOut(avg_line),
            FadeOut(label_avg),
            FadeOut(eq_I_ll),
            FadeOut(eq_P_ll),
            FadeOut(power_curve_ll),
            FadeOut(current_curve_ll),
            run_time=1.5,
        )  # ⏱️ t = 2:17.50
        self.wait(0.5)  # ⏱️ t = 2:19.00

        # --- 29. Transform circuit back to capacitor (as earlier in scene) ---
        cap_gap_2 = 0.1
        wire_r_bot2_cap = Line(
            np.array([wire_x_right, circuit_center_ur[1] + wire_y_bottom, 0]),
            np.array([wire_x_right, circuit_center_ur[1] - cap_gap_2, 0]),
            stroke_color=WHITE,
            stroke_width=4,
        )
        wire_r_bot2_cap.fix_in_frame()
        wire_r_top2_cap = Line(
            np.array([wire_x_right, circuit_center_ur[1] + cap_gap_2, 0]),
            np.array([wire_x_right, circuit_center_ur[1] + wire_y_top, 0]),
            stroke_color=WHITE,
            stroke_width=4,
        )
        wire_r_top2_cap.fix_in_frame()
        cap_line_top_2 = Line(
            np.array([wire_x_right - 0.4, circuit_center_ur[1] + cap_gap_2, 0]),
            np.array([wire_x_right + 0.4, circuit_center_ur[1] + cap_gap_2, 0]),
            stroke_color=WHITE,
            stroke_width=4,
        )
        cap_line_bot_2 = Line(
            np.array([wire_x_right - 0.4, circuit_center_ur[1] - cap_gap_2, 0]),
            np.array([wire_x_right + 0.4, circuit_center_ur[1] - cap_gap_2, 0]),
            stroke_color=WHITE,
            stroke_width=4,
        )
        circuit_cap_symbol2 = VGroup(cap_line_top_2, cap_line_bot_2)
        circuit_cap_symbol2.fix_in_frame()
        self.play(
            Transform(wire_r_bot2, wire_r_bot2_cap),
            Transform(wire_r_top2, wire_r_top2_cap),
            FadeOut(resistor_symbol2),
            FadeIn(circuit_cap_symbol2),
            run_time=1.5,
        )  # ⏱️ t = 2:19.50
        self.wait(1)  # ⏱️ t = 2:21.00

        # --- 30. Below V(t)=... animate in I(t) = C dV(t)/dt; then transform to capacitor current equation ---
        eq_I_cap_def = Tex(
            r"I(t) = C \frac{dV(t)}{dt}",
            font_size=32,
            color=WHITE,
            t2c={"I": RED_A, "V": TEAL, "C": WHITE},
        )
        eq_I_cap_def.next_to(eq_V_ll, DOWN, buff=0.25)
        align_by_tex(eq_I_cap_def, eq_V_ll, "=")
        eq_I_cap_def.fix_in_frame()
        self.play(FadeIn(eq_I_cap_def), run_time=1.5)  # ⏱️ t = 2:22.00
        self.wait(1.5)  # ⏱️ t = 2:23.50
        eq_I_cap_final = Tex(
            r"I(t) = C \omega V_0 \sin(\omega t + 90^\circ)",
            font_size=32,
            color=WHITE,
            t2c={"I": RED_A, "V_0": TEAL, "C": WHITE, r"\omega": WHITE},
        )
        eq_I_cap_final.move_to(eq_I_cap_def.get_center())
        align_by_tex(eq_I_cap_final, eq_V_ll, "=")
        eq_I_cap_final.fix_in_frame()
        self.play(Transform(eq_I_cap_def, eq_I_cap_final), run_time=1.0)  # ⏱️ t = 2:25.00
        self.wait(0.5)  # ⏱️ t = 2:26.00

        # --- 31. ShowCreation current curve for capacitor on graph; then new power curve ---
        I_0_cap = 0.75
        current_curve_cap = axes_ll.get_graph(
            lambda t: I_0_cap * np.cos(t),
            x_range=[0, 2 * PI],
            color=RED_A,
            stroke_width=4,
        )
        current_curve_cap.fix_in_frame()
        self.play(ShowCreation(current_curve_cap), run_time=2)  # ⏱️ t = 2:26.50
        self.wait(3)  # ⏱️ t = 2:28.50
        # P(t) = I(t)V(t) = I_0_cap cos(t) * V_max_ll sin(t) = (I_0_cap * V_max_ll) sin(t)cos(t) = 0.5 * I_0_cap * V_max_ll * sin(2t)
        P_cap_amp = 0.5 * I_0_cap * V_max_ll
        scale_P_cap = 1.8 / P_cap_amp if P_cap_amp > 0 else 1

        def power_func_cap(t):
            return scale_P_cap * I_0_cap * V_max_ll * np.sin(t) * np.cos(t)

        power_curve_cap = axes_ll.get_graph(
            power_func_cap,
            x_range=[0, 2 * PI],
            color=GREEN,
            stroke_width=4,
        )
        power_curve_cap.fix_in_frame()
        self.play(ShowCreation(power_curve_cap), run_time=2)  # ⏱️ t = 2:31.50
        self.wait(10.5)  # ⏱️ t = 2:33.50

        # --- 32. Fade in dashed line at average power = 0, and <P(t)> label to the left ---
        dash_start_0 = axes_ll.coords_to_point(0, 0)
        dash_end_0 = axes_ll.coords_to_point(2 * PI, 0)
        avg_line_0 = DashedLine(
            dash_start_0,
            dash_end_0,
            dash_length=0.15,
            stroke_width=3,
            stroke_color=GREEN,
        )
        avg_line_0.fix_in_frame()
        label_avg_0 = Tex(r"\langle P(t) \rangle", font_size=32, color=YELLOW, t2c ={r"P":GREEN})
        label_avg_0.next_to(avg_line_0, LEFT, buff=0.2)
        label_avg_0.fix_in_frame()
        self.play(FadeIn(avg_line_0), FadeIn(label_avg_0), run_time=1.0)  # ⏱️ t = 2:44.00
        self.wait(4.0)  # ⏱️ t = 2:45.00

        # --- 32b. Shift V(t) and I(t) equations up and left to lie below P(t) = I(t)V(t) ---
        eq_V_ll_target = eq_V_ll.copy().next_to(eq_piv, DOWN, buff=0.6)
        shift_v_ll = eq_V_ll_target.get_center() - eq_V_ll.get_center() + np.array([-0.3,0,0])
        self.play(
            eq_V_ll.animate.shift(shift_v_ll),
            eq_I_cap_def.animate.shift(shift_v_ll),
            run_time=1.0,
        )  # ⏱️ t = 2:49.00
        # self.wait(0.5)

        # --- 33. Animate in 3D capacitor in lower left quadrant (below circuit); fade in glowdot + line on power curve ---
        cap_center_ll = np.array([3.5, -1.75, 0])
        top_plate_3d_ll = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        top_plate_3d_ll.move_to(cap_center_ll + np.array([0, plate_separation / 2, 0]))
        bottom_plate_3d_ll = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        bottom_plate_3d_ll.move_to(cap_center_ll + np.array([0, -plate_separation / 2, 0]))
        top_wire_3d_ll = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire_3d_ll.move_to(top_plate_3d_ll.get_center() + np.array([0, plate_thickness / 2 + wire_length / 2, 0]))
        top_wire_3d_ll.set_color(metallic_silver)
        bottom_wire_3d_ll = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire_3d_ll.move_to(bottom_plate_3d_ll.get_center() + np.array([0, -plate_thickness / 2 - wire_length / 2, 0]))
        bottom_wire_3d_ll.set_color(metallic_silver)
        capacitor_3d_ll_group = Group(top_plate_3d_ll, bottom_plate_3d_ll, top_wire_3d_ll, bottom_wire_3d_ll)
        field_lines_3d_ll = Group()
        field_lines_3d_ll_up = Group()
        for ix in range(num_ax):
            for iz in range(num_az):
                xo = -plate_width / 2 + edge_buffer + ix * arrow_sx
                zo = -plate_height / 2 + edge_buffer + iz * arrow_sz
                start_pt = cap_center_ll + np.array([xo, plate_separation / 2 - plate_thickness / 2, zo])
                end_pt = start_pt - np.array([0, plate_span_y, 0])
                arrow_ll = Arrow3D(start=start_pt, end=end_pt, thickness=0.08, height=0.22, base_radius=0.085, color=YELLOW)
                if hasattr(arrow_ll, "shaft"):
                    arrow_ll.shaft.set_color(YELLOW)
                if hasattr(arrow_ll, "cone"):
                    arrow_ll.cone.set_color(YELLOW)
                set_arrow3d_opacity(arrow_ll, 0)
                field_lines_3d_ll.add(arrow_ll)
                arrow_ll_up = Arrow3D(start=end_pt, end=start_pt, thickness=0.08, height=0.22, base_radius=0.085, color=YELLOW)
                if hasattr(arrow_ll_up, "shaft"):
                    arrow_ll_up.shaft.set_color(YELLOW)
                if hasattr(arrow_ll_up, "cone"):
                    arrow_ll_up.cone.set_color(YELLOW)
                set_arrow3d_opacity(arrow_ll_up, 0)
                field_lines_3d_ll_up.add(arrow_ll_up)
        self.play(DrawMeshThenFill3D(capacitor_3d_ll_group), run_time=1.5)  # ⏱️ t = 2:50.00
        # self.wait(0.3)
        # Add field lines after capacitor is drawn (down for Q1/Q2, up for Q3/Q4); set all to 0 for charging animation
        self.add(field_lines_3d_ll, field_lines_3d_ll_up)
        for arr in field_lines_3d_ll:
            set_arrow3d_opacity(arr, 0)
        for arr in field_lines_3d_ll_up:
            set_arrow3d_opacity(arr, 0)
        graph_origin_ll = axes_ll.coords_to_point(0, power_func_cap(0))
        power_glowdot = GlowDot(radius=0.18, color=GREEN, glow_factor=2.5)
        power_glowdot.move_to(graph_origin_ll)
        power_glowdot.fix_in_frame()
        power_vert_line = Line(graph_origin_ll, graph_origin_ll, stroke_color=WHITE, stroke_width=2)
        power_vert_line.fix_in_frame()
        self.play(FadeIn(power_glowdot), FadeIn(power_vert_line), run_time=1)  # ⏱️ t = 2:51.50
        self.wait(0.5)  # ⏱️ t = 2:52.50

        # --- 34. Charging: capacitor + circuit (same as earlier); pause at charged; glowdot + line over first quarter ---
        run_charge_1 = 4.0

        def first_quarter_cap(mob, alpha):
            t_val = (PI / 2) * alpha
            P_val = power_func_cap(t_val)
            pt = axes_ll.coords_to_point(t_val, P_val)
            power_glowdot.move_to(pt)
            power_vert_line.put_start_and_end_on(axes_ll.coords_to_point(t_val, 0), pt)
            for face in top_plate_3d_ll:
                if hasattr(face, "set_color"):
                    face.set_color(interpolate_color(metallic_silver, vibrant_red, alpha))
            for face in bottom_plate_3d_ll:
                if hasattr(face, "set_color"):
                    face.set_color(interpolate_color(metallic_silver, vibrant_blue, alpha))
            top_wire_3d_ll.set_color(interpolate_color(metallic_silver, vibrant_red, alpha))
            bottom_wire_3d_ll.set_color(interpolate_color(metallic_silver, vibrant_blue, alpha))
            for arr in field_lines_3d_ll:
                set_arrow3d_opacity(arr, alpha)
            for w in upper_circuit_wires:
                w.set_color(interpolate_color(WHITE, vibrant_red, alpha))
            for w in lower_circuit_wires:
                w.set_color(interpolate_color(WHITE, vibrant_blue, alpha))
            cap_line_top_2.set_color(interpolate_color(WHITE, vibrant_red, alpha))
            cap_line_bot_2.set_color(interpolate_color(WHITE, vibrant_blue, alpha))

        dummy_q1 = Dot().set_opacity(0)
        self.add(dummy_q1)
        self.play(UpdateFromAlphaFunc(dummy_q1, first_quarter_cap, run_time=4))  # ⏱️ t = 2:53.00
        self.remove(dummy_q1)
        self.wait(1)  # ⏱️ t = 2:57.00

        # --- 35. Discharge (reverse); glowdot + line over second quarter ---
        run_discharge_1 = 4

        def second_quarter_cap(mob, alpha):
            t_val = PI / 2 + (PI / 2) * alpha
            P_val = power_func_cap(t_val)
            pt = axes_ll.coords_to_point(t_val, P_val)
            power_glowdot.move_to(pt)
            power_vert_line.put_start_and_end_on(axes_ll.coords_to_point(t_val, 0), pt)
            for face in top_plate_3d_ll:
                if hasattr(face, "set_color"):
                    face.set_color(interpolate_color(vibrant_red, metallic_silver, alpha))
            for face in bottom_plate_3d_ll:
                if hasattr(face, "set_color"):
                    face.set_color(interpolate_color(vibrant_blue, metallic_silver, alpha))
            top_wire_3d_ll.set_color(interpolate_color(vibrant_red, metallic_silver, alpha))
            bottom_wire_3d_ll.set_color(interpolate_color(vibrant_blue, metallic_silver, alpha))
            for arr in field_lines_3d_ll:
                set_arrow3d_opacity(arr, 1 - alpha)
            for w in upper_circuit_wires:
                w.set_color(interpolate_color(vibrant_red, WHITE, alpha))
            for w in lower_circuit_wires:
                w.set_color(interpolate_color(vibrant_blue, WHITE, alpha))
            cap_line_top_2.set_color(interpolate_color(vibrant_red, WHITE, alpha))
            cap_line_bot_2.set_color(interpolate_color(vibrant_blue, WHITE, alpha))

        dummy_q2 = Dot().set_opacity(0)
        self.add(dummy_q2)
        self.play(UpdateFromAlphaFunc(dummy_q2, second_quarter_cap, run_time=4))  # ⏱️ t = 2:58.00
        self.remove(dummy_q2)
        self.wait(4.0)  # ⏱️ t = 3:02.00

        # --- 36. Second half: charge opposite direction then discharge; glowdot + line over third and fourth quarter ---
        run_charge_opp = 4
        run_discharge_2 = 4

        def third_quarter_cap(mob, alpha):
            t_val = PI + (PI / 2) * alpha
            P_val = power_func_cap(t_val)
            pt = axes_ll.coords_to_point(t_val, P_val)
            power_glowdot.move_to(pt)
            power_vert_line.put_start_and_end_on(axes_ll.coords_to_point(t_val, 0), pt)
            for arr in field_lines_3d_ll:
                set_arrow3d_opacity(arr, 0)
            for face in top_plate_3d_ll:
                if hasattr(face, "set_color"):
                    face.set_color(interpolate_color(metallic_silver, vibrant_blue, alpha))
            for face in bottom_plate_3d_ll:
                if hasattr(face, "set_color"):
                    face.set_color(interpolate_color(metallic_silver, vibrant_red, alpha))
            top_wire_3d_ll.set_color(interpolate_color(metallic_silver, vibrant_blue, alpha))
            bottom_wire_3d_ll.set_color(interpolate_color(metallic_silver, vibrant_red, alpha))
            for arr in field_lines_3d_ll_up:
                set_arrow3d_opacity(arr, alpha)
            for w in upper_circuit_wires:
                w.set_color(interpolate_color(WHITE, vibrant_blue, alpha))
            for w in lower_circuit_wires:
                w.set_color(interpolate_color(WHITE, vibrant_red, alpha))
            cap_line_top_2.set_color(interpolate_color(WHITE, vibrant_blue, alpha))
            cap_line_bot_2.set_color(interpolate_color(WHITE, vibrant_red, alpha))

        def fourth_quarter_cap(mob, alpha):
            t_val = 3 * PI / 2 + (PI / 2) * alpha
            P_val = power_func_cap(t_val)
            pt = axes_ll.coords_to_point(t_val, P_val)
            power_glowdot.move_to(pt)
            power_vert_line.put_start_and_end_on(axes_ll.coords_to_point(t_val, 0), pt)
            for face in top_plate_3d_ll:
                if hasattr(face, "set_color"):
                    face.set_color(interpolate_color(vibrant_blue, metallic_silver, alpha))
            for face in bottom_plate_3d_ll:
                if hasattr(face, "set_color"):
                    face.set_color(interpolate_color(vibrant_red, metallic_silver, alpha))
            top_wire_3d_ll.set_color(interpolate_color(vibrant_blue, metallic_silver, alpha))
            bottom_wire_3d_ll.set_color(interpolate_color(vibrant_red, metallic_silver, alpha))
            for arr in field_lines_3d_ll_up:
                set_arrow3d_opacity(arr, 1 - alpha)
            for w in upper_circuit_wires:
                w.set_color(interpolate_color(vibrant_blue, WHITE, alpha))
            for w in lower_circuit_wires:
                w.set_color(interpolate_color(vibrant_red, WHITE, alpha))
            cap_line_top_2.set_color(interpolate_color(vibrant_blue, WHITE, alpha))
            cap_line_bot_2.set_color(interpolate_color(vibrant_red, WHITE, alpha))

        self.remove(field_lines_3d_ll)
        dummy_q3 = Dot().set_opacity(0)
        self.add(dummy_q3)
        self.play(UpdateFromAlphaFunc(dummy_q3, third_quarter_cap, run_time=4))  # ⏱️ t = 3:06.00
        self.remove(dummy_q3)
        dummy_q4 = Dot().set_opacity(0)
        self.add(dummy_q4)
        self.play(UpdateFromAlphaFunc(dummy_q4, fourth_quarter_cap, run_time=4))  # ⏱️ t = 3:10.00
        self.remove(dummy_q4)
        self.wait(9.5)  # ⏱️ t = 3:14.00

        # --- 37. Fade out glowdot and line; animate out 3D capacitor ---
        self.play(FadeOut(power_glowdot), FadeOut(power_vert_line), run_time=1)  # ⏱️ t = 3:23.50
        self.play(
            FadeOut(capacitor_3d_ll_group),
            FadeOut(field_lines_3d_ll),
            FadeOut(field_lines_3d_ll_up),
            run_time=1.0,
        )  # ⏱️ t = 3:24.50
        self.wait(0.5)  # ⏱️ t = 3:25.50

        # --- 38. Briefly highlight average power line and label ---
        self.play(
            Indicate(avg_line_0, color=YELLOW, run_time=1),
            Indicate(label_avg_0, color=YELLOW, run_time=1),
        )  # ⏱️ t = 3:26.00
        self.wait(2.5)  # ⏱️ t = 3:27.00

        # --- 39. Animate in P(t) equation for capacitor curve, below I(t) equation ---
        eq_P_cap = Tex(
            r"P(t) = \frac{C \omega V_0^2}{2} \sin(2\omega t)",
            font_size=32,
            color=WHITE,
            t2c={"P": GREEN, "C": WHITE, r"\omega": WHITE, "V_0": TEAL},
        )
        eq_P_cap.next_to(eq_I_cap_def, DOWN, buff=0.25)
        align_by_tex(eq_P_cap,eq_I_cap_def,"=")
        eq_P_cap.fix_in_frame()
        self.play(FadeIn(eq_P_cap), run_time=1.5)  # ⏱️ t = 3:29.50
        self.wait(2.5)  # ⏱️ t = 3:31.00

        # --- 40. Pause; animate out current curve, current eq, power curve, power eq, dashed line, label ---
        # self.wait(1.0)
        self.play(
            FadeOut(current_curve_cap),
            FadeOut(eq_I_cap_def),
            FadeOut(power_curve_cap),
            FadeOut(eq_P_cap),
            FadeOut(avg_line_0),
            FadeOut(label_avg_0),
            run_time=1.5,
        )  # ⏱️ t = 3:33.50
        # self.wait(0.5)

        # --- 41. Transform circuit to inductor (Impedance3 style): bottom wire split + arcs, right wire full ---
        bottom_center_x_p2 = (wire_x_left + wire_x_right) / 2
        ind_gap_p2 = 0.8
        ind_r_p2 = ind_gap_p2 / 6
        wire_y_bottom_abs = circuit_center_ur[1] + wire_y_bottom
        wire_y_top_abs = circuit_center_ur[1] + wire_y_top
        wire_bottom_left_p2 = Line(
            np.array([wire_x_left, wire_y_bottom_abs, 0]),
            np.array([bottom_center_x_p2 - ind_gap_p2 / 2, wire_y_bottom_abs, 0]),
            stroke_color=WHITE,
            stroke_width=4,
        )
        wire_bottom_left_p2.fix_in_frame()
        wire_bottom_right_p2 = Line(
            np.array([bottom_center_x_p2 + ind_gap_p2 / 2, wire_y_bottom_abs, 0]),
            np.array([wire_x_right, wire_y_bottom_abs, 0]),
            stroke_color=WHITE,
            stroke_width=4,
        )
        wire_bottom_right_p2.fix_in_frame()
        wire_right_full_p2 = Line(
            np.array([wire_x_right, wire_y_bottom_abs, 0]),
            np.array([wire_x_right, wire_y_top_abs, 0]),
            stroke_color=WHITE,
            stroke_width=4,
        )
        wire_right_full_p2.fix_in_frame()
        arc_centers_bottom_p2 = [
            np.array([bottom_center_x_p2 - ind_gap_p2 / 3, wire_y_bottom_abs, 0]),
            np.array([bottom_center_x_p2, wire_y_bottom_abs, 0]),
            np.array([bottom_center_x_p2 + ind_gap_p2 / 3, wire_y_bottom_abs, 0]),
        ]
        inductor_arcs_p2 = VGroup()
        for ac in arc_centers_bottom_p2:
            arc = Arc(start_angle=PI, angle=PI, radius=ind_r_p2, n_components=12, arc_center=ac)
            arc.set_stroke(WHITE, width=3)
            arc.fix_in_frame()
            inductor_arcs_p2.add(arc)
        self.play(
            FadeOut(wire_h_bot2),
            FadeOut(wire_r_bot2),
            FadeOut(wire_r_top2),
            FadeOut(circuit_cap_symbol2),
            FadeIn(wire_bottom_left_p2),
            FadeIn(wire_bottom_right_p2),
            FadeIn(wire_right_full_p2),
            FadeIn(inductor_arcs_p2),
            run_time=1.5,
        )  # ⏱️ t = 3:35.00
        # self.wait(0.5)

        # --- 42. Animate in 3D inductor in lower right (where 3D cap was), exactly as Impedance3 ---
        scale_3d_ind = 1.25
        ind_center_ll = np.array([3.75, -2, 0.0])
        ind_length_ll = 2.2 * scale_3d_ind
        ind_radius_ll = 0.45 * scale_3d_ind
        core_color_ll = "#808080"
        inductor_cylinder_ll = Cylinder(
            height=ind_length_ll,
            radius=ind_radius_ll,
            axis=RIGHT,
            resolution=(32, 16),
            color=core_color_ll,
        )
        inductor_cylinder_ll.move_to(ind_center_ll)
        inductor_cylinder_ll.set_shading(reflectiveness=0.4, gloss=0.3, shadow=0.2)
        wire_tube_radius_ll = 0.035 * scale_3d_ind
        copper_color_ll = "#B87333"
        coil_opacity_ll = 0.85
        num_spiral_segments_ll = 800
        x_left_ll = ind_center_ll[0] - ind_length_ll / 2
        x_right_ll = ind_center_ll[0] + ind_length_ll / 2
        spiral_radius_ll = ind_radius_ll + wire_tube_radius_ll * 2.5
        num_turns_ll = 6

        def get_helix_point_ll(t):
            x = x_left_ll + t * (x_right_ll - x_left_ll)
            angle = num_turns_ll * 2 * PI * t
            y = ind_center_ll[1] + spiral_radius_ll * np.cos(angle)
            z = ind_center_ll[2] + spiral_radius_ll * np.sin(angle)
            return np.array([x, y, z])

        coil_wire_ll = Group()
        for i in range(num_spiral_segments_ll - 1):
            t0 = i / (num_spiral_segments_ll - 1)
            t1 = (i + 1) / (num_spiral_segments_ll - 1)
            start_pt = get_helix_point_ll(t0)
            end_pt = get_helix_point_ll(t1)
            direction = end_pt - start_pt
            length = np.linalg.norm(direction)
            if length > 1e-6:
                direction = direction / length
                seg = Cylinder(
                    radius=wire_tube_radius_ll,
                    height=length * 1.02,
                    axis=direction,
                    resolution=(12, 6),
                    color=copper_color_ll,
                )
                seg.move_to(start_pt + direction * length * 0.51)
                seg.set_opacity(coil_opacity_ll)
                coil_wire_ll.add(seg)
        self.play(DrawMeshThenFill3D(inductor_cylinder_ll), run_time=1.5)  # ⏱️ t = 3:36.50
        self.play(FadeIn(coil_wire_ll), run_time=1)  # ⏱️ t = 3:38.00
        self.wait(0.5)  # ⏱️ t = 3:39.00

        # --- 43. Animate in inductor current curve and I(t) equation below V(t) ---
        I_0_ind = 0.75
        current_curve_ind = axes_ll.get_graph(
            lambda t: -I_0_ind * np.cos(t),
            x_range=[0, 2 * PI],
            color=RED_A,
            stroke_width=4,
        )
        current_curve_ind.fix_in_frame()
        eq_I_ind = Tex(
            r"I(t) = \frac{V_0}{\omega L} \sin(\omega t - 90^\circ)",
            font_size=32,
            color=WHITE,
            t2c={"I": RED_A, "V_0": TEAL, r"\omega": WHITE, "L": WHITE},
        )
        eq_I_ind.next_to(eq_V_ll, DOWN, buff=0.25)
        eq_I_ind.fix_in_frame()
        align_by_tex(eq_I_ind,eq_V_ll,"=")
        self.play(ShowCreation(current_curve_ind), FadeIn(eq_I_ind), run_time=1.5)  # ⏱️ t = 3:39.50
        self.wait(13)  # ⏱️ t = 3:41.00

        # --- 44. Animate in power curve; then dashed line at 0 and label ---
        P_ind_amp = 0.5 * I_0_ind * V_max_ll
        scale_P_ind = 1.8 / P_ind_amp if P_ind_amp > 0 else 1

        def power_func_ind(t):
            return scale_P_ind * (-I_0_ind) * V_max_ll * np.cos(t) * np.sin(t)

        power_curve_ind = axes_ll.get_graph(
            power_func_ind,
            x_range=[0, 2 * PI],
            color=GREEN,
            stroke_width=4,
        )
        power_curve_ind.fix_in_frame()
        self.play(ShowCreation(power_curve_ind), run_time=1.5)  # ⏱️ t = 3:54.00
        self.wait(0.5)  # ⏱️ t = 3:55.50
        avg_line_ind = DashedLine(
            axes_ll.coords_to_point(0, 0),
            axes_ll.coords_to_point(2 * PI, 0),
            dash_length=0.15,
            stroke_width=5,
            stroke_color=GREEN,
        )
        avg_line_ind.fix_in_frame()
        label_avg_ind = Tex(r"\langle P(t) \rangle", font_size=32, color=YELLOW,t2c = {r"P":GREEN})
        label_avg_ind.next_to(avg_line_ind, LEFT, buff=0.2)
        label_avg_ind.fix_in_frame()
        self.play(FadeIn(avg_line_ind), FadeIn(label_avg_ind), run_time=1)  # ⏱️ t = 3:56.00
        self.wait(0.5)  # ⏱️ t = 3:57.00

        # --- 45. Animate out 3D inductor; add field lines and glowing coil in its place (initially invisible) ---
        self.play(FadeOut(inductor_cylinder_ll), FadeOut(coil_wire_ll), run_time=1.0)  # ⏱️ t = 3:57.50
        B_color_ll = PURPLE_A
        R_ll_b = ind_radius_ll
        L_ll_b = ind_length_ll
        cx_ll = ind_center_ll[0]
        cy_ll = ind_center_ll[1]
        step_size_ll = 0.025 * R_ll_b
        max_steps_ll = 600
        max_outside_length_ll = 2.5 * R_ll_b

        def inside_solenoid_ll(ux, uz):
            return abs(ux) <= R_ll_b and abs(uz) <= L_ll_b / 2

        def B_dipole_ll(ux, uz):
            r_sq = ux * ux + uz * uz
            r = np.sqrt(r_sq)
            if r < 1e-10:
                return (0.0, 1.0)
            r5 = r_sq * r_sq * r
            Bx = 3.0 * ux * uz / r5
            Bz = (2.0 * uz * uz - ux * ux) / r5
            mag = np.sqrt(Bx * Bx + Bz * Bz)
            if mag < 1e-12:
                return (0.0, 1.0)
            return (Bx / mag, Bz / mag)

        def B_field_user_ll(ux, uz):
            Bdx, Bdz = B_dipole_ll(ux, uz)
            if not inside_solenoid_ll(ux, uz):
                return (Bdx, Bdz)
            band_z = max(0.25 * (L_ll_b / 2), 1e-6)
            band_x = max(0.25 * R_ll_b, 1e-6)
            dist_z = (L_ll_b / 2) - abs(uz)
            dist_x = R_ll_b - abs(ux)
            blend = min(1.0, dist_z / band_z, dist_x / band_x)
            Bx = blend * 0.0 + (1 - blend) * Bdx
            Bz = blend * 1.0 + (1 - blend) * Bdz
            mag = np.sqrt(Bx * Bx + Bz * Bz)
            if mag < 1e-12:
                return (0.0, 1.0)
            return (Bx / mag, Bz / mag)

        def trace_from_point_ll(seed_ux, seed_uz, backward=False):
            points = [(seed_ux, seed_uz)]
            ux, uz = float(seed_ux), float(seed_uz)
            outside_length = 0.0
            mult = -1 if backward else 1
            for _ in range(max_steps_ll - 1):
                Bx, Bz = B_field_user_ll(ux, uz)
                ux += mult * step_size_ll * Bx
                uz += mult * step_size_ll * Bz
                points.append((ux, uz))
                if not inside_solenoid_ll(ux, uz):
                    outside_length += step_size_ll
                    if outside_length >= max_outside_length_ll:
                        break
            return points

        def user_to_our_ll(ux, uz):
            return (cx_ll + uz, cy_ll + ux)

        def path_to_mobject_ll(path_uxuz, reverse_arrows=False):
            if len(path_uxuz) < 2:
                return VGroup()
            pts_our = [user_to_our_ll(ux, uz) for (ux, uz) in path_uxuz]
            points_3d = [np.array([p[0], p[1], 0.0]) for p in pts_our]
            curve = VMobject()
            curve.set_points_smoothly(points_3d)
            curve.set_stroke(color=B_color_ll, width=3)
            curve.set_fill(opacity=0)
            arrows = VGroup()
            arrow_interval = 50
            arrow_size = 0.4
            for i in range(arrow_interval, len(points_3d) - 1, arrow_interval):
                start = points_3d[i]
                end = points_3d[i + 1]
                direction = end - start
                if np.linalg.norm(direction) > 1e-10:
                    angle = np.arctan2(direction[1], direction[0])
                    if reverse_arrows:
                        angle += np.pi
                    arrow = Polygon(
                        [0, 0.2, 0],
                        [-0.2, -0.2, 0],
                        [0.2, -0.2, 0],
                    )
                    arrow.scale(arrow_size)
                    arrow.set_fill(B_color_ll, opacity=1)
                    arrow.set_stroke(width=0)
                    midpoint = (start + end) / 2
                    arrow.move_to(midpoint)
                    arrow.rotate(angle - np.pi / 2, about_point=arrow.get_center())
                    arrows.add(arrow)
            return VGroup(curve, arrows)

        n_seeds_ll = 5
        seeds_center_ll = [(ux, 0.0) for ux in np.linspace(-R_ll_b * 0.6, R_ll_b * 0.6, n_seeds_ll)]
        field_line_loops_ll = Group()
        field_line_loops_reversed_ll = Group()
        for (sux, suz) in seeds_center_ll:
            back_pts = trace_from_point_ll(sux, suz, backward=True)
            fwd_pts = trace_from_point_ll(sux, suz, backward=False)
            full_path = list(reversed(back_pts[:-1])) + fwd_pts
            if len(full_path) > 5:
                field_line_loops_ll.add(path_to_mobject_ll(full_path, reverse_arrows=False))
                field_line_loops_reversed_ll.add(path_to_mobject_ll(full_path, reverse_arrows=True))
        # Inductor: power starts negative → start with field and coil fully visible (one direction)
        coil_color_ll = BLUE_C
        for mob in field_line_loops_ll:
            mob[0].set_stroke(opacity=0)
            mob[0].set_fill(opacity=0)
            mob[1].set_fill(opacity=0)
        for mob in field_line_loops_reversed_ll:
            mob[0].set_stroke(opacity=0)
            mob[0].set_fill(opacity=0)
            mob[1].set_fill(opacity=0)
        # self.add(field_line_loops_ll)
        # Glowing coil: Cylinder segments along helix (ACContext3_New / transformer style) to avoid VMobject stroke artifacts
        num_coil_segments_ll = 300
        coil_glow_path_ll = Group()
        for i in range(num_coil_segments_ll - 1):
            t0 = i / (num_coil_segments_ll - 1)
            t1 = (i + 1) / (num_coil_segments_ll - 1)
            start_pt = get_helix_point_ll(t0)
            end_pt = get_helix_point_ll(t1)
            direction = end_pt - start_pt
            length = np.linalg.norm(direction)
            if length > 1e-6:
                direction = direction / length
                seg = Cylinder(
                    radius=wire_tube_radius_ll/2,
                    height=length * 1.02,
                    axis=direction,
                    resolution=(8, 4),
                    color=coil_color_ll,
                )
                seg.move_to(start_pt + direction * length * 0.51)
                seg.set_opacity(0)
                coil_glow_path_ll.add(seg)
        # Add field lines and coil invisible (opacity 0); they will animate in during the quarter animations
        self.add(field_line_loops_ll, coil_glow_path_ll)
        self.add(field_line_loops_reversed_ll)

        # --- 46. Fade in glowdot and line on power curve at t = π/2 (one quarter through) ---
        t_start_ind = PI / 2
        power_glowdot_ind = GlowDot(radius=0.18, color=RED, glow_factor=2.5)
        power_glowdot_ind.move_to(axes_ll.coords_to_point(t_start_ind, power_func_ind(t_start_ind)))
        power_glowdot_ind.fix_in_frame()
        power_vert_line_ind = Line(
            axes_ll.coords_to_point(t_start_ind, 0),
            axes_ll.coords_to_point(t_start_ind, power_func_ind(t_start_ind)),
            stroke_color=WHITE,
            stroke_width=2,
        )
        power_vert_line_ind.fix_in_frame()
        self.play(FadeIn(power_glowdot_ind), FadeIn(power_vert_line_ind), run_time=0.5)  # ⏱️ t = 3:58.50

        run_q_ind = 2.5

        # --- 47. Second quarter: reversed field and coil fade IN; glowdot π/2 -> π ---
        def second_quarter_ind(mob, alpha):
            t_val = PI / 2 + (PI / 2) * alpha
            P_val = power_func_ind(t_val)
            pt = axes_ll.coords_to_point(t_val, P_val)
            power_glowdot_ind.move_to(pt)
            power_vert_line_ind.put_start_and_end_on(axes_ll.coords_to_point(t_val, 0), pt)
            for line_mob in field_line_loops_reversed_ll:
                line_mob[0].set_stroke(opacity=alpha)
                line_mob[0].set_fill(opacity=0)
                line_mob[1].set_fill(opacity=alpha)
            coil_glow_path_ll.set_opacity(alpha)

        dummy_q2_ind = Dot().set_opacity(0)
        self.add(dummy_q2_ind)
        self.play(UpdateFromAlphaFunc(dummy_q2_ind, second_quarter_ind, run_time=2.5))  # ⏱️ t = 3:59.00
        self.remove(dummy_q2_ind)
        self.wait(1.5)  # ⏱️ t = 4:01.50

        # --- 48. Third quarter: reversed field and coil fade OUT; glowdot π -> 3π/2 ---
        def third_quarter_ind(mob, alpha):
            t_val = PI + (PI / 2) * alpha
            P_val = power_func_ind(t_val)
            pt = axes_ll.coords_to_point(t_val, P_val)
            power_glowdot_ind.move_to(pt)
            power_vert_line_ind.put_start_and_end_on(axes_ll.coords_to_point(t_val, 0), pt)
            op = 1 - alpha
            for line_mob in field_line_loops_reversed_ll:
                line_mob[0].set_stroke(opacity=op)
                line_mob[1].set_fill(opacity=op)
            coil_glow_path_ll.set_opacity(op)

        def fourth_quarter_ind(mob, alpha):
            t_val = 3 * PI / 2 + (PI / 2) * alpha
            P_val = power_func_ind(t_val)
            pt = axes_ll.coords_to_point(t_val, P_val)
            power_glowdot_ind.move_to(pt)
            power_vert_line_ind.put_start_and_end_on(axes_ll.coords_to_point(t_val, 0), pt)
            for line_mob in field_line_loops_ll:
                line_mob[0].set_stroke(opacity=alpha)
                line_mob[0].set_fill(opacity=0)
                line_mob[1].set_fill(opacity=alpha)
            coil_glow_path_ll.set_opacity(alpha)

        dummy_q3_ind = Dot().set_opacity(0)
        self.add(dummy_q3_ind)
        self.play(UpdateFromAlphaFunc(dummy_q3_ind, third_quarter_ind, run_time=2.5))  # ⏱️ t = 4:03.00
        self.remove(dummy_q3_ind)
        self.wait(0.5)  # ⏱️ t = 4:05.50
        # --- 49. Fourth quarter: original field and coil fade IN; glowdot 3π/2 -> 2π ---
        dummy_q4_ind = Dot().set_opacity(0)
        self.add(dummy_q4_ind)
        self.play(UpdateFromAlphaFunc(dummy_q4_ind, fourth_quarter_ind, run_time=2.5))  # ⏱️ t = 4:06.00
        self.remove(dummy_q4_ind)
        # self.wait(0.5)

        # --- 50. First quarter: field and coil fade OUT; glowdot 0 -> π/2 ---
        def first_quarter_ind(mob, alpha):
            t_val = (PI / 2) * alpha
            P_val = power_func_ind(t_val)
            pt = axes_ll.coords_to_point(t_val, P_val)
            power_glowdot_ind.move_to(pt)
            power_vert_line_ind.put_start_and_end_on(axes_ll.coords_to_point(t_val, 0), pt)
            op = 1 - alpha
            for line_mob in field_line_loops_ll:
                line_mob[0].set_stroke(opacity=op)
                line_mob[0].set_fill(opacity=0)
                line_mob[1].set_fill(opacity=op)
            coil_glow_path_ll.set_opacity(op)

        power_glowdot_ind.move_to(axes_ll.coords_to_point(0, power_func_ind(0)))
        power_vert_line_ind.put_start_and_end_on(
            axes_ll.coords_to_point(0, 0),
            axes_ll.coords_to_point(0, power_func_ind(0)),
        )
        dummy_q1_ind = Dot().set_opacity(0)
        self.add(dummy_q1_ind)
        self.play(UpdateFromAlphaFunc(dummy_q1_ind, first_quarter_ind, run_time=2.5))  # ⏱️ t = 4:08.50
        self.remove(dummy_q1_ind)
        # self.wait(1.0)

        # --- 51. Fade out glowdot and line; animate out field lines and coil (UnDrawBorderThenFadeFill + FadeOut) ---
        # self.play(, run_time=0.6)
        self.remove(field_line_loops_reversed_ll)
            # UnDrawBorderThenFadeFillVGroup(field_line_loops_ll),
            # UnDrawBorderThenFadeFillVGroup(field_line_loops_reversed_ll),
            # FadeOut(coil_glow_path_ll),
        self.play(
            FadeOut(power_glowdot_ind), FadeOut(power_vert_line_ind),
            run_time=0.5,
        )  # ⏱️ t = 4:11.00
        self.remove(field_line_loops_ll, field_line_loops_reversed_ll, coil_glow_path_ll)
        # self.wait(0.3)

        # --- 52. Animate in P(t) equation for inductor below I(t) equation ---
        eq_P_ind = Tex(
            r"P(t) = -\frac{V_0^2}{2 \omega L} \sin(2\omega t)",
            font_size=32,
            color=WHITE,
            t2c={"P": GREEN, "V_0": TEAL, r"\omega": WHITE, "L": WHITE},
        )
        eq_P_ind.next_to(eq_I_ind, DOWN, buff=0.25)
        eq_P_ind.fix_in_frame()
        align_by_tex(eq_P_ind,eq_I_ind,"=")
        self.play(FadeIn(eq_P_ind), run_time=1.0)  # ⏱️ t = 4:11.50
        self.wait(2)  # ⏱️ t = 4:12.50

        outro_group = list(self.mobjects)
        self.play(*(FadeOut(mob) for mob in outro_group), run_time=1.0)  # ⏱️ t = 4:14.50


class Power3(InteractiveScene):
    """Average power: <P(t)> = (1/T)∫P(t)dt; resistor case; RMS; <P> = I_RMS V_RMS."""
    def construct(self):
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.0), 8.0)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_6_Power/audio/Power_3.mp3')
        self.wait(0.5)  # ⏱️ t = 0:00.00
        # --- 1. V, I, P vs t graph (left, vertically centred), same style as Power2 ---
        graph_center_p3 = np.array([-3.2, -1.6, 0])
        axes_p3 = Axes(
            x_range=[0, 2 * PI, PI / 2],
            y_range=[-2.2, 2.2, 0.5],
            width=5,
            height=3.5,
            axis_config={
                "color": WHITE,
                "stroke_width": 2,
                "include_tip": True,
                "include_ticks": False,
                "include_numbers": False,
            },
        )
        axes_p3.move_to(graph_center_p3)
        axes_p3.fix_in_frame()
        x_label_p3 = Tex(r"t", font_size=32, color=WHITE).next_to(
            axes_p3.x_axis.get_end(), DOWN, buff=0.1
        )
        x_label_p3.fix_in_frame()
        y_label_p3 = TexText(
            r"$V$, $I$, $P$",
            font_size=32,
            color=WHITE,
            t2c={"V": TEAL, "I": RED_A, "P": GREEN},
        )
        y_label_p3.next_to(axes_p3.y_axis.get_end(), LEFT, buff=0.12)
        y_label_p3.fix_in_frame()
        self.play(
            DrawBorderThenFill(axes_p3),
            DrawBorderThenFill(x_label_p3),
            DrawBorderThenFill(y_label_p3),
            run_time=1.5,
        )  # ⏱️ t = 0:00.50
        self.wait(3.5)  # ⏱️ t = 0:02.00

        # --- 2. AC resistor circuit top right (exactly as Power2) ---
        circuit_center_p3 = np.array([4, 1.75, 0])
        wire_x_left_p3 = circuit_center_p3[0] - 2.5
        wire_x_right_p3 = circuit_center_p3[0] + 2.5
        wire_y_top_p3 = 1.5
        wire_y_bottom_p3 = -1.5
        wire_top_p3 = Line(
            np.array([wire_x_left_p3, circuit_center_p3[1] + 0.3, 0]),
            np.array([wire_x_left_p3, circuit_center_p3[1] + wire_y_top_p3, 0]),
            stroke_color=WHITE,
            stroke_width=4,
        )
        wire_bot_p3 = Line(
            np.array([wire_x_left_p3, circuit_center_p3[1] - 0.3, 0]),
            np.array([wire_x_left_p3, circuit_center_p3[1] + wire_y_bottom_p3, 0]),
            stroke_color=WHITE,
            stroke_width=4,
        )
        wire_h_bot_p3 = Line(
            np.array([wire_x_left_p3, circuit_center_p3[1] + wire_y_bottom_p3, 0]),
            np.array([wire_x_right_p3, circuit_center_p3[1] + wire_y_bottom_p3, 0]),
            stroke_color=WHITE,
            stroke_width=4,
        )
        resistor_height_p3 = 0.8
        wire_r_bot_p3 = Line(
            np.array([wire_x_right_p3, circuit_center_p3[1] + wire_y_bottom_p3, 0]),
            np.array([wire_x_right_p3, circuit_center_p3[1] - resistor_height_p3 / 2, 0]),
            stroke_color=WHITE,
            stroke_width=4,
        )
        wire_r_top_p3 = Line(
            np.array([wire_x_right_p3, circuit_center_p3[1] + resistor_height_p3 / 2, 0]),
            np.array([wire_x_right_p3, circuit_center_p3[1] + wire_y_top_p3, 0]),
            stroke_color=WHITE,
            stroke_width=4,
        )
        wire_h_top_p3 = Line(
            np.array([wire_x_right_p3, circuit_center_p3[1] + wire_y_top_p3, 0]),
            np.array([wire_x_left_p3, circuit_center_p3[1] + wire_y_top_p3, 0]),
            stroke_color=WHITE,
            stroke_width=4,
        )
        resistor_symbol_p3 = Rectangle(
            width=0.3,
            height=resistor_height_p3,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0,
        )
        resistor_symbol_p3.move_to(np.array([wire_x_right_p3, circuit_center_p3[1], 0]))
        ac_radius_p3 = 0.3
        ac_pos_p3 = np.array([wire_x_left_p3, circuit_center_p3[1], 0])
        ac_circle_p3 = Circle(radius=ac_radius_p3, stroke_color=WHITE, stroke_width=3, fill_opacity=0).move_to(ac_pos_p3)
        wave_pts_p3 = []
        for i in range(50):
            t = i / 49
            wave_pts_p3.append([
                (t - 0.5) * ac_radius_p3 * 1.6,
                0.5 * ac_radius_p3 * np.sin(2 * PI * t),
                0,
            ])
        ac_wave_p3 = VMobject().set_points_as_corners(wave_pts_p3).set_stroke(color=TEAL, width=4).move_to(ac_pos_p3)
        ac_source_p3 = VGroup(ac_circle_p3, ac_wave_p3)
        for m in [wire_top_p3, wire_bot_p3, wire_h_bot_p3, wire_r_bot_p3, wire_r_top_p3, wire_h_top_p3, resistor_symbol_p3, ac_source_p3]:
            m.fix_in_frame()
        circuit_p3 = VGroup(
            wire_top_p3, wire_bot_p3, wire_h_bot_p3, wire_r_bot_p3, wire_r_top_p3,
            wire_h_top_p3, resistor_symbol_p3, ac_source_p3,
        )
        self.play(DrawBorderThenFill(circuit_p3), run_time=1.5)  # ⏱️ t = 0:05.50
        self.wait(0.5)  # ⏱️ t = 0:07.00

        # --- 3. V and I curves + equations (same as Power2), then power curve and P(t) equation ---
        V_max_p3 = 1.5
        R_p3 = 2.0
        I_max_p3 = V_max_p3 / R_p3
        voltage_curve_p3 = axes_p3.get_graph(
            lambda t: V_max_p3 * np.sin(t), x_range=[0, 2 * PI], color=TEAL, stroke_width=4
        )
        voltage_curve_p3.fix_in_frame()
        current_curve_p3 = axes_p3.get_graph(
            lambda t: I_max_p3 * np.sin(t), x_range=[0, 2 * PI], color=RED_A, stroke_width=4
        )
        current_curve_p3.fix_in_frame()
        eq_V_p3 = Tex(
            r"V(t) = V_0 \sin(\omega t)",
            font_size=32,
            color=WHITE,
            t2c={"V": TEAL, "V_0": TEAL, r"\omega": WHITE},
        )
        eq_V_p3.move_to(np.array([-3,2.5,0]))
        eq_V_p3.fix_in_frame()
        eq_I_p3 = Tex(
            r"I(t) = \frac{V_0}{R} \sin(\omega t)",
            font_size=32,
            color=WHITE,
            t2c={"I": RED_A, "V_0": TEAL, "R": PURPLE_A, r"\omega": WHITE},
        )
        eq_I_p3.next_to(eq_V_p3, DOWN, buff=0.25)
        align_by_tex(eq_I_p3,eq_V_p3,"=")
        eq_I_p3.fix_in_frame()
        self.play(
            ShowCreation(voltage_curve_p3),
            ShowCreation(current_curve_p3),
            FadeIn(eq_V_p3),
            FadeIn(eq_I_p3),
            run_time=1.5,
        )  # ⏱️ t = 0:07.50
        # self.wait(0.5)
        P_max_p3 = (V_max_p3 ** 2) / R_p3
        scale_P_p3 = 1.8 / P_max_p3 if P_max_p3 > 0 else 1

        def power_func_p3(t):
            return scale_P_p3 * (V_max_p3 * I_max_p3 * np.sin(t) ** 2)

        power_curve_p3 = axes_p3.get_graph(
            power_func_p3, x_range=[0, 2 * PI], color=GREEN, stroke_width=4
        )
        power_curve_p3.fix_in_frame()
        # self.play( run_time=1.5)
        eq_P_p3 = Tex(
            r"P(t) = \frac{V_0^2}{R} \sin^2(\omega t)",
            font_size=32,
            color=WHITE,
            t2c={"P": GREEN, "V_0": TEAL, "R": PURPLE_A, r"\omega": WHITE},
        )
        eq_P_p3.next_to(eq_I_p3, DOWN, buff=0.25)
        eq_P_p3.fix_in_frame()
        align_by_tex(eq_P_p3,eq_I_p3,"=")
        self.play(ShowCreation(power_curve_p3),FadeIn(eq_P_p3), run_time=1.5)  # ⏱️ t = 0:09.00
        self.wait(0.5)  # ⏱️ t = 0:10.50

        # --- 4. Fade out circuit ---
        # self.play( run_time=1.0)
        # self.wait(0.5)

        # --- 5. Build <P(t)> = (1/T) ∫_0^T P(t) dt: first <P(t)> = ---
        eq_anchor_p3 = np.array([1.5, 3, 0])
        eq_avg_left = Tex(
            r"\langle P(t) \rangle =",
            font_size=36,
            color=WHITE,
            t2c={"P": GREEN},
        )
        eq_avg_left.move_to(eq_anchor_p3)
        # eq_avg_left.to_edge(LEFT, buff=0.8)
        eq_avg_left.shift(RIGHT * 0.5)
        eq_avg_left.fix_in_frame()
        self.play(FadeOut(circuit_p3),FadeIn(eq_avg_left), run_time=1.5)  # ⏱️ t = 0:11.00
        self.wait(0.5)  # ⏱️ t = 0:12.50

        # --- 6. Animate in integral part (without 1/T): ∫_0^T P(t) dt ---
        integral_part = Tex(
            r"\int_0^T P(t) \, dt",
            font_size=36,
            color=WHITE,
            t2c={"P": GREEN,"T": RED},
        )
        integral_part.next_to(eq_avg_left, RIGHT, buff=0.25)
        integral_part.fix_in_frame()
        self.play(FadeIn(integral_part), run_time=1)  # ⏱️ t = 0:13.00
        self.wait(0.5)  # ⏱️ t = 0:14.00

        # --- 7. Measure line below x-axis |----|, T below it, (= 2π/ω) next to T ---
        y_meas = -0.25
        p0 = axes_p3.coords_to_point(0, y_meas)
        p1 = axes_p3.coords_to_point(2 * PI, y_meas)
        measure_line_p3 = Line(p0, p1, stroke_color=RED, stroke_width=3)
        measure_line_p3.fix_in_frame()
        tick_len = 0.15
        tick_left = Line(
            axes_p3.coords_to_point(0, y_meas - tick_len),
            axes_p3.coords_to_point(0, y_meas + tick_len),
            stroke_color=RED,
            stroke_width=3,
        )
        tick_right = Line(
            axes_p3.coords_to_point(2 * PI, y_meas - tick_len),
            axes_p3.coords_to_point(2 * PI, y_meas + tick_len),
            stroke_color=RED,
            stroke_width=3,
        )
        tick_left.fix_in_frame()
        tick_right.fix_in_frame()
        measure_group_p3 = VGroup(measure_line_p3, tick_left, tick_right)
        # self.play(, run_time=0.6)
        T_label = Tex(r"T", font_size=28, color=WHITE).set_color(RED)
        T_label.next_to(measure_line_p3, DOWN, buff=0.12)
        T_label.move_to(np.array([(p0[0] + p1[0]) / 2 -0.75, T_label.get_center()[1]-0.15, 0]))
        T_label.fix_in_frame()
        self.play(ShowCreation(measure_group_p3),FadeIn(T_label), run_time=1.5)  # ⏱️ t = 0:14.50
        T_eq_omega = Tex(r"=\frac{2\pi}{\omega}", font_size=28, color=WHITE, t2c={r"\omega": WHITE})
        T_eq_omega.next_to(T_label, RIGHT, buff=0.2)
        T_eq_omega.fix_in_frame()
        self.wait(2)  # ⏱️ t = 0:16.00
        self.play(FadeIn(T_eq_omega), run_time=1)  # ⏱️ t = 0:18.00
        self.wait(1.5)  # ⏱️ t = 0:19.00

        # --- 8. Animate in 1/T and shift integral right; fade out measure line and T (= 2π/ω) ---
        one_over_T = Tex(r"\frac{1}{T}", font_size=36, color=WHITE, t2c={"T": RED})
        one_over_T.next_to(eq_avg_left, RIGHT, buff=0.25)
        one_over_T.fix_in_frame()
        integral_part.generate_target()
        integral_part.target.next_to(one_over_T, RIGHT, buff=0.15)
        integral_part.target.fix_in_frame()
        self.play(
            FadeIn(one_over_T),
            MoveToTarget(integral_part),
            FadeOut(measure_group_p3),
            FadeOut(T_label),
            FadeOut(T_eq_omega),
            run_time=1.0,
        )  # ⏱️ t = 0:20.50
        eq_avg_full = VGroup(eq_avg_left, one_over_T, integral_part)
        self.wait(0.5)  # ⏱️ t = 0:21.50

        # --- 9. Below: = (1/T) ∫_0^T (V_0^2/R) sin^2(ωt) dt (aligned) ---
        eq_line2 = Tex(
            r"= \frac{1}{T} \int_0^T \frac{V_0^2}{R} \sin^2(\omega t) \, dt",
            font_size=32,
            color=WHITE,
            t2c={"V_0": TEAL, "V": TEAL, "R": PURPLE_A, r"\omega": WHITE,"T": RED},
        )
        eq_line2.next_to(eq_avg_full, DOWN, buff=0.35)
        eq_line2.align_to(eq_avg_left, LEFT)
        eq_line2.shift(RIGHT * (eq_avg_left.get_part_by_tex("=").get_center()[0] - eq_line2.get_part_by_tex("=").get_center()[0]))
        eq_line2.fix_in_frame()
        self.wait(3)  # ⏱️ t = 0:22.00
        self.play(FadeIn(eq_line2), run_time=1)  # ⏱️ t = 0:25.00
        self.wait(2.5)  # ⏱️ t = 0:26.00

        # --- 10. Below: = (V_0^2/R) (1/T) ∫_0^T sin^2(ωt) dt ---
        eq_line3 = Tex(
            r"= \frac{V_0^2}{R} \cdot \frac{1}{T} \int_0^T \sin^2(\omega t) \, dt",
            font_size=32,
            color=WHITE,
            t2c={"V_0": TEAL, "V": TEAL, "R": PURPLE_A, r"\omega": WHITE,"T": RED},
        )
        eq_line3.next_to(eq_line2, DOWN, buff=0.25)
        eq_line3.align_to(eq_line2, LEFT)
        eq_line3.fix_in_frame()
        self.play(FadeIn(eq_line3), run_time=1)  # ⏱️ t = 0:28.50
        self.wait(1.5)  # ⏱️ t = 0:29.50

        # --- 11. Surrounding rectangle around (1/T) and integral in eq_line3; below it: = 1/2 ---
        frac_and_int = VGroup(
            eq_line3.get_part_by_tex(r"\frac{1}{T} \int_0^T \sin^2(\omega t) \, dt")
        )
        rect_frac_int = SurroundingRectangle(frac_and_int, color=YELLOW, buff=0.08)
        rect_frac_int.fix_in_frame()
        eq_half = Tex(r"= \frac{1}{2}", font_size=32, color=WHITE)
        eq_half.next_to(rect_frac_int, DOWN, buff=0.15)
        # eq_half.align_to(eq_line2, LEFT)
        eq_half.fix_in_frame()
        self.play(ShowCreation(rect_frac_int), run_time=1.5)  # ⏱️ t = 0:31.00
        self.wait(6.5)  # ⏱️ t = 0:32.50
        self.play(FadeIn(eq_half), run_time=1)  # ⏱️ t = 0:39.00
        self.wait(2.0)  # ⏱️ t = 0:40.00

        # --- 12. Below: <P(t)> = V_0^2/(2R) (aligned); then = (1/2) I_0 V_0 to the right ---
        eq_avg_result = Tex(
            r"\langle P(t) \rangle = \frac{V_0^2}{2R}",
            font_size=36,
            color=WHITE,
            t2c={"P": GREEN, "V_0": TEAL, "V": TEAL, "R": PURPLE_A},
        )
        eq_avg_result.next_to(eq_half, DOWN, buff=0.25)
        eq_avg_result.align_to(eq_avg_left, LEFT)
        eq_avg_result.shift(RIGHT * (eq_avg_left.get_part_by_tex("=").get_center()[0] - eq_avg_result.get_part_by_tex("=").get_center()[0]))
        eq_avg_result.fix_in_frame()
        self.play(FadeIn(eq_avg_result), run_time=1)  # ⏱️ t = 0:42.00
        eq_half_I0_V0 = Tex(r"= \frac{1}{2} I_0 V_0", font_size=32, color=WHITE, t2c={"I_0": RED_A, "V_0": TEAL})
        eq_half_I0_V0.next_to(eq_avg_result, RIGHT, buff=0.3).shift(0.05*DOWN)
        # eq_half_I0_V0.align_to(eq_avg_result, DOWN)
        eq_half_I0_V0.fix_in_frame()
        self.wait(0.5)  # ⏱️ t = 0:43.00
        self.play(FadeIn(eq_half_I0_V0), run_time=1)  # ⏱️ t = 0:43.50
        self.wait(13.5)  # ⏱️ t = 0:44.50

        # --- 13. Below: Let V_RMS = V_0/√2, I_RMS = I_0/√2 ---
        eq_rms_def = Tex(
            r"V_{\text{RMS}} = \frac{V_0}{\sqrt{2}}, \quad I_{\text{RMS}} = \frac{I_0}{\sqrt{2}}",
            font_size=32,
            color=WHITE,
            t2c={"V_0": TEAL, "I_0": RED_A,"I": RED_A, "V": TEAL},
        )
        eq_rms_def.next_to(eq_avg_result, DOWN, buff=0.2)
        eq_rms_def.fix_in_frame()
        align_by_tex(eq_rms_def,eq_line3,"=")
        self.play(FadeIn(eq_rms_def), run_time=1)  # ⏱️ t = 0:58.00
        self.wait(1)  # ⏱️ t = 0:59.00

        # --- 14. Below (aligned): <P(t)> = V_RMS^2/R = I_RMS V_RMS ---
        eq_rms_power = Tex(
            r"\langle P(t) \rangle = \frac{V_{\text{RMS}}^2}{R} = I_{\text{RMS}} V_{\text{RMS}}",
            font_size=32,
            color=WHITE,
            t2c={"P": GREEN, "V": TEAL,"I": RED_A},
        )
        eq_rms_power[13].set_color(PURPLE_A)
        eq_rms_power.next_to(eq_rms_def, DOWN, buff=0.3)
        eq_rms_power.align_to(eq_avg_left, LEFT)
        eq_rms_power.shift(RIGHT * (eq_avg_left.get_part_by_tex("=").get_center()[0] - eq_rms_power.get_part_by_tex("=").get_center()[0]))
        eq_rms_power.fix_in_frame()
        self.play(FadeIn(eq_rms_power), run_time=1)  # ⏱️ t = 1:00.00
        self.wait(7.0)  # ⏱️ t = 1:01.00

        # --- 15. Fade out all equations except first (<P>= (1/T)∫...) and <P> = V_RMS^2/R = I_RMS V_RMS ---
        to_fade_p3 = Group(eq_V_p3, eq_I_p3, eq_P_p3, eq_line2, eq_line3, rect_frac_int, eq_half,
            eq_avg_result, eq_half_I0_V0, eq_rms_def,
        )
        self.play(FadeOut(to_fade_p3), run_time=2)  # ⏱️ t = 1:08.00
        self.wait(0.5)  # ⏱️ t = 1:10.00

        # --- 16. Transform eq_rms_power to show only <P(t)> = I_RMS V_RMS ---
        eq_rms_simple = Tex(
            r"\langle P(t) \rangle = I_{\text{RMS}} V_{\text{RMS}}",
            font_size=36,
            color=WHITE,
            t2c={"P": GREEN, "V": TEAL, "I": RED_A},
        )
        eq_rms_simple.move_to(eq_rms_power.get_center())
        align_by_tex(eq_rms_simple,eq_avg_result,"=")
        eq_rms_simple.fix_in_frame()
        self.play(Transform(eq_rms_power, eq_rms_simple), run_time=1.0)  # ⏱️ t = 1:10.50
        self.wait(0.5)  # ⏱️ t = 1:11.50

        # --- 17. Shift eq_rms_power up to lie below the first equation ---
        eq_rms_power.generate_target()
        eq_rms_power.target.next_to(eq_avg_full, DOWN, buff=0.4)
        eq_rms_power.target.align_to(eq_avg_left, LEFT)
        eq_rms_power.target.shift(RIGHT * (eq_avg_left.get_part_by_tex("=").get_center()[0] - eq_rms_power.target.get_part_by_tex("=").get_center()[0]))
        self.play(eq_rms_power.animate.shift(5*UP), run_time=1)  # ⏱️ t = 1:12.00
        self.wait(0.5)  # ⏱️ t = 1:13.00

        # --- 18. Animate in horizontal dashed line on graph at average power; label <P(t)> to the left ---
        P_avg_val_p3 = scale_P_p3 * (V_max_p3 ** 2 / R_p3) * 0.5
        dash_start_p3 = axes_p3.coords_to_point(0, P_avg_val_p3)
        dash_end_p3 = axes_p3.coords_to_point(2 * PI, P_avg_val_p3)
        avg_line_p3 = DashedLine(
            dash_start_p3,
            dash_end_p3,
            dash_length=0.15,
            stroke_width=3,
            stroke_color=GREEN,
        )
        avg_line_p3.fix_in_frame()
        label_avg_p3 = Tex(r"\langle P(t) \rangle", font_size=28, color=YELLOW, t2c={"P": GREEN})
        label_avg_p3.next_to(avg_line_p3, LEFT, buff=0.15)
        label_avg_p3.fix_in_frame()
        self.play(FadeIn(avg_line_p3), FadeIn(label_avg_p3), run_time=1.5)  # ⏱️ t = 1:13.50
        self.wait(2.0)  # ⏱️ t = 1:15.00

        # --- 19. Long pause; fade out avg line, label, current/power curves; fade out <P> = I_RMS V_RMS ---
        self.wait(5.5)  # ⏱️ t = 1:17.00
        self.play(
            FadeOut(avg_line_p3),
            FadeOut(label_avg_p3),
            FadeOut(current_curve_p3),
            FadeOut(power_curve_p3),
            FadeOut(eq_rms_power),
            run_time=1.5,
        )  # ⏱️ t = 1:22.50
        self.wait(0.5)  # ⏱️ t = 1:24.00

        # --- 20. Fade in series RLC circuit in lower right quadrant (same scale as resistor circuit: width 5, height 3) ---
        circuit_center_rlc_p3 = np.array([3.5, -1.8, 0])
        wire_length_rlc_p3 = 5.0
        wire_spacing_rlc_p3 = 3.0
        wire_y_top_rlc_p3 = circuit_center_rlc_p3[1] + wire_spacing_rlc_p3 / 2
        wire_y_bottom_rlc_p3 = circuit_center_rlc_p3[1] - wire_spacing_rlc_p3 / 2
        wire_x_left_rlc_p3 = circuit_center_rlc_p3[0] - wire_length_rlc_p3 / 2
        wire_x_right_rlc_p3 = circuit_center_rlc_p3[0] + wire_length_rlc_p3 / 2
        ac_pos_rlc_p3 = np.array([wire_x_left_rlc_p3, circuit_center_rlc_p3[1], 0])
        resistor_pos_rlc_p3 = np.array([wire_x_right_rlc_p3, circuit_center_rlc_p3[1], 0])
        ac_radius_rlc_p3 = 0.3
        res_w_rlc_p3 = 0.3
        res_h_rlc_p3 = 0.8
        stroke_w_rlc_p3 = 4
        ac_circle_rlc_p3 = Circle(radius=ac_radius_rlc_p3, stroke_color=WHITE, stroke_width=stroke_w_rlc_p3, fill_opacity=0).move_to(ac_pos_rlc_p3)
        wave_pts_rlc_p3 = []
        for i in range(40):
            t = i / 39
            wave_pts_rlc_p3.append([(t - 0.5) * ac_radius_rlc_p3 * 1.6, 0.5 * ac_radius_rlc_p3 * np.sin(2 * PI * t), 0])
        ac_wave_rlc_p3 = VMobject().set_points_as_corners(wave_pts_rlc_p3).set_stroke(color=TEAL, width=stroke_w_rlc_p3).move_to(ac_pos_rlc_p3)
        ac_source_rlc_p3 = VGroup(ac_circle_rlc_p3, ac_wave_rlc_p3)
        for m in ac_source_rlc_p3:
            m.fix_in_frame()
        right_conn_top_rlc_p3 = Line(np.array([wire_x_right_rlc_p3, wire_y_top_rlc_p3, 0]), np.array([wire_x_right_rlc_p3, resistor_pos_rlc_p3[1] + res_h_rlc_p3/2, 0]), stroke_color=WHITE, stroke_width=stroke_w_rlc_p3)
        right_conn_bot_rlc_p3 = Line(np.array([wire_x_right_rlc_p3, resistor_pos_rlc_p3[1] - res_h_rlc_p3/2, 0]), np.array([wire_x_right_rlc_p3, wire_y_bottom_rlc_p3, 0]), stroke_color=WHITE, stroke_width=stroke_w_rlc_p3)
        left_conn_top_rlc_p3 = Line(np.array([wire_x_left_rlc_p3, wire_y_top_rlc_p3, 0]), np.array([wire_x_left_rlc_p3, ac_pos_rlc_p3[1] + ac_radius_rlc_p3, 0]), stroke_color=WHITE, stroke_width=stroke_w_rlc_p3)
        left_conn_bot_rlc_p3 = Line(np.array([wire_x_left_rlc_p3, ac_pos_rlc_p3[1] - ac_radius_rlc_p3, 0]), np.array([wire_x_left_rlc_p3, wire_y_bottom_rlc_p3, 0]), stroke_color=WHITE, stroke_width=stroke_w_rlc_p3)
        resistor_rlc_p3 = VGroup(
            Line(np.array([-res_w_rlc_p3/2, -res_h_rlc_p3/2, 0]), np.array([res_w_rlc_p3/2, -res_h_rlc_p3/2, 0]), stroke_color=WHITE, stroke_width=3),
            Line(np.array([-res_w_rlc_p3/2, res_h_rlc_p3/2, 0]), np.array([res_w_rlc_p3/2, res_h_rlc_p3/2, 0]), stroke_color=WHITE, stroke_width=3),
            Line(np.array([-res_w_rlc_p3/2, -res_h_rlc_p3/2, 0]), np.array([-res_w_rlc_p3/2, res_h_rlc_p3/2, 0]), stroke_color=WHITE, stroke_width=3),
            Line(np.array([res_w_rlc_p3/2, -res_h_rlc_p3/2, 0]), np.array([res_w_rlc_p3/2, res_h_rlc_p3/2, 0]), stroke_color=WHITE, stroke_width=3),
        )
        resistor_rlc_p3.move_to(resistor_pos_rlc_p3)
        cap_center_x_rlc_p3 = circuit_center_rlc_p3[0]
        ind_center_x_rlc_p3 = circuit_center_rlc_p3[0]
        cap_gap_rlc_p3 = 0.28
        ind_gap_rlc_p3 = 0.85
        plate_h_rlc_p3 = 0.45
        top_wire_left_rlc_p3 = Line(np.array([wire_x_left_rlc_p3, wire_y_top_rlc_p3, 0]), np.array([cap_center_x_rlc_p3 - cap_gap_rlc_p3/2, wire_y_top_rlc_p3, 0]), stroke_color=WHITE, stroke_width=stroke_w_rlc_p3)
        top_wire_right_rlc_p3 = Line(np.array([cap_center_x_rlc_p3 + cap_gap_rlc_p3/2, wire_y_top_rlc_p3, 0]), np.array([wire_x_right_rlc_p3, wire_y_top_rlc_p3, 0]), stroke_color=WHITE, stroke_width=stroke_w_rlc_p3)
        cap_line1_rlc_p3 = Line(np.array([cap_center_x_rlc_p3 - cap_gap_rlc_p3/2, wire_y_top_rlc_p3 - plate_h_rlc_p3/2, 0]), np.array([cap_center_x_rlc_p3 - cap_gap_rlc_p3/2, wire_y_top_rlc_p3 + plate_h_rlc_p3/2, 0]), stroke_color=WHITE, stroke_width=stroke_w_rlc_p3)
        cap_line2_rlc_p3 = Line(np.array([cap_center_x_rlc_p3 + cap_gap_rlc_p3/2, wire_y_top_rlc_p3 - plate_h_rlc_p3/2, 0]), np.array([cap_center_x_rlc_p3 + cap_gap_rlc_p3/2, wire_y_top_rlc_p3 + plate_h_rlc_p3/2, 0]), stroke_color=WHITE, stroke_width=stroke_w_rlc_p3)
        capacitor_rlc_p3 = VGroup(cap_line1_rlc_p3, cap_line2_rlc_p3)
        ind_r_rlc_p3 = ind_gap_rlc_p3 / 6
        bottom_wire_left_rlc_p3 = Line(np.array([wire_x_left_rlc_p3, wire_y_bottom_rlc_p3, 0]), np.array([ind_center_x_rlc_p3 - ind_gap_rlc_p3/2, wire_y_bottom_rlc_p3, 0]), stroke_color=WHITE, stroke_width=stroke_w_rlc_p3)
        bottom_wire_right_rlc_p3 = Line(np.array([ind_center_x_rlc_p3 + ind_gap_rlc_p3/2, wire_y_bottom_rlc_p3, 0]), np.array([wire_x_right_rlc_p3, wire_y_bottom_rlc_p3, 0]), stroke_color=WHITE, stroke_width=stroke_w_rlc_p3)
        arc_cents_rlc_p3 = [
            np.array([ind_center_x_rlc_p3 - ind_gap_rlc_p3/2 + ind_r_rlc_p3, wire_y_bottom_rlc_p3, 0]),
            np.array([ind_center_x_rlc_p3, wire_y_bottom_rlc_p3, 0]),
            np.array([ind_center_x_rlc_p3 + ind_gap_rlc_p3/2 - ind_r_rlc_p3, wire_y_bottom_rlc_p3, 0]),
        ]
        arcs_rlc_p3 = [Arc(start_angle=0, angle=PI, radius=ind_r_rlc_p3, n_components=12, arc_center=ac).set_stroke(WHITE, width=stroke_w_rlc_p3) for ac in arc_cents_rlc_p3]
        inductor_rlc_p3 = VGroup(*arcs_rlc_p3)
        for mob in [top_wire_left_rlc_p3, top_wire_right_rlc_p3, cap_line1_rlc_p3, cap_line2_rlc_p3, bottom_wire_left_rlc_p3, bottom_wire_right_rlc_p3, right_conn_top_rlc_p3, right_conn_bot_rlc_p3, left_conn_top_rlc_p3, left_conn_bot_rlc_p3, resistor_rlc_p3] + arcs_rlc_p3:
            mob.fix_in_frame()
        rlc_circuit_p3 = VGroup(ac_source_rlc_p3, left_conn_top_rlc_p3, left_conn_bot_rlc_p3, top_wire_left_rlc_p3, top_wire_right_rlc_p3, capacitor_rlc_p3, right_conn_top_rlc_p3, right_conn_bot_rlc_p3, resistor_rlc_p3, bottom_wire_left_rlc_p3, bottom_wire_right_rlc_p3, inductor_rlc_p3)
        self.play(FadeIn(rlc_circuit_p3), run_time=1.5)  # ⏱️ t = 1:24.50
        self.wait(6.5)  # ⏱️ t = 1:26.00

        # --- 21. Fade out RLC circuit ---
        self.play(FadeOut(rlc_circuit_p3), run_time=1.5)  # ⏱️ t = 1:32.50
        self.wait(1.0)  # ⏱️ t = 1:34.00

        # --- 22. Fade in V(t) = V_0 sin(ωt) at same position as earlier V(t), I(t), P(t) ---
        eq_V_gen = Tex(
            r"V(t) = V_0 \sin(\omega t)",
            font_size=32,
            color=WHITE,
            t2c={"V": TEAL, "V_0": TEAL, r"\omega": WHITE},
        )
        eq_V_gen.move_to(np.array([-3, 2.5, 0]))
        eq_V_gen.fix_in_frame()
        self.play(FadeIn(eq_V_gen), run_time=1)  # ⏱️ t = 1:35.00
        self.wait(1.0)  # ⏱️ t = 1:36.00

        # --- 23. Fade in arbitrary current curve + I(t) = I_0 sin(ωt + φ) below V(t), = aligned ---
        I0_gen = 0.6
        phi_gen = PI / 4
        current_curve_gen = axes_p3.get_graph(
            lambda t: I0_gen * np.sin(t - phi_gen),
            x_range=[0, 2 * PI],
            color=RED_A,
            stroke_width=4,
        )
        current_curve_gen.fix_in_frame()
        eq_I_gen = Tex(
            r"I(t) = I_0 \sin(\omega t - \phi)",
            font_size=32,
            color=WHITE,
            t2c={"I": RED_A, "I_0": RED_A, r"\omega": WHITE, r"\phi": BLUE_B},
        )
        eq_I_gen.next_to(eq_V_gen, DOWN, buff=0.25)
        align_by_tex(eq_I_gen, eq_V_gen, "=")
        eq_I_gen.fix_in_frame()
        self.wait(2)  # ⏱️ t = 1:37.00
        self.play(ShowCreation(current_curve_gen), FadeIn(eq_I_gen), run_time=1.5)  # ⏱️ t = 1:39.00
        self.wait(4.5)  # ⏱️ t = 1:40.50

        # --- 24. FlashAround I_0 then '+φ' in the I(t) equation ---
        part_I0 = eq_I_gen.get_part_by_tex("I_0")
        if part_I0 is not None:
            self.play(FlashAround(part_I0, color=YELLOW, buff=0.06, run_time=1.5))  # ⏱️ t = 1:45.00
        part_phi = eq_I_gen.get_part_by_tex(r"- \phi")
        if part_phi is None:
            part_phi = eq_I_gen.get_part_by_tex(r"\phi")
        if part_phi is not None:
            self.play(FlashAround(part_phi, color=YELLOW, buff=0.06, run_time=1.5))  # ⏱️ t = 1:46.50
        self.wait(9)  # ⏱️ t = 1:48.00

        # --- 25. Below: P(t) = V_0 I_0 sin(ωt) sin(ωt + φ), aligned ---
        eq_P_gen = Tex(
            r"P(t) = V_0 I_0 \sin(\omega t) \sin(\omega t - \phi)",
            font_size=32,
            color=WHITE,
            t2c={"P": GREEN, "V_0": TEAL, "I_0": RED_A, r"\omega": WHITE, r"\phi": BLUE_B},
        )
        eq_P_gen.next_to(eq_I_gen, DOWN, buff=0.3)
        align_by_tex(eq_P_gen, eq_V_gen, "=")
        eq_P_gen.fix_in_frame()
        self.play(FadeIn(eq_P_gen), run_time=1.5)  # ⏱️ t = 1:57.00
        self.wait(5.5)  # ⏱️ t = 1:58.50

        # --- 26. Copy P(t) expression, shift copy below <P(t)> = (1/T)∫ P(t) dt ---
        eq_P_gen_copy = eq_P_gen.copy()
        eq_P_gen_copy.generate_target()
        eq_P_gen_copy.target.next_to(eq_avg_full, DOWN, buff=0.4)
        eq_P_gen_copy.target.align_to(eq_avg_left, LEFT)
        align_by_tex(eq_P_gen_copy.target, eq_avg_left, "=")
        self.play(MoveToTarget(eq_P_gen_copy), run_time=1.5)  # ⏱️ t = 2:04.00
        # self.wait(1)

        # --- 27. Below: trig identity sin A sin B = (1/2)(cos(A-B) - cos(A+B)); SurroundingRectangle ---
        eq_trig = Tex(
            r"\sin(A) \sin(B) = \frac{1}{2} \big( \cos(A-B) - \cos(A+B) \big)",
            font_size=32,
            color=WHITE,
        )
        eq_trig.next_to(eq_P_gen_copy, DOWN, buff=0.35)
        align_by_tex(eq_trig, eq_P_gen_copy, "=")
        eq_trig.fix_in_frame()
        self.play(FadeIn(eq_trig), run_time=1)  # ⏱️ t = 2:05.50
        rect_trig = SurroundingRectangle(eq_trig, color=BLUE_B, buff=0.08)
        rect_trig.fix_in_frame()
        self.play(ShowCreation(rect_trig), run_time=1.5)  # ⏱️ t = 2:06.50
        self.wait(4.5)  # ⏱️ t = 2:08.00

        # --- 28. Below: Let A = ωt, B = ωt + φ ---
        eq_AB = Tex(
            r"\text{Let } A = \omega t, \quad B = \omega t - \phi",
            font_size=28,
            color=WHITE,
            t2c={r"\omega": WHITE, r"\phi": BLUE_B},
        )
        eq_AB.next_to(eq_trig, DOWN, buff=0.25)
        align_by_tex(eq_AB, eq_trig, "=")
        eq_AB.fix_in_frame()
        self.play(FadeIn(eq_AB), run_time=1)  # ⏱️ t = 2:12.50
        minus_text = TexText(r"$^*$minus $\phi$",font_size=24,t2c = {r"\phi":BLUE_B}).next_to(eq_AB,DOWN,buff=0.1).shift(0.75*RIGHT)
        self.wait(2.25)  # ⏱️ t = 2:13.50
        self.play(FadeIn(minus_text),run_time=0.5)  # ⏱️ t = 2:15.75
        self.wait(0.25)  # ⏱️ t = 2:16.25
        self.play(FadeOut(minus_text),run_time=0.5)  # ⏱️ t = 2:16.50

        # --- 29. Below: P(t) = (V_0 I_0/2)(cos(φ) - cos(2ωt + φ)), = aligned ---
        eq_P_expand = Tex(
            r"P(t) = \frac{V_0 I_0}{2} \big( \cos(\phi) - \cos(2\omega t - \phi) \big)",
            font_size=32,
            color=WHITE,
            t2c={"P": GREEN, "V_0": TEAL, "I_0": RED_A, r"\phi": BLUE_B, r"\omega": WHITE},
        )
        eq_P_expand.next_to(eq_AB, DOWN, buff=0.3)
        align_by_tex(eq_P_expand, eq_P_gen_copy, "=")
        eq_P_expand.fix_in_frame()
        self.play(FadeIn(eq_P_expand), run_time=1)  # ⏱️ t = 2:17.00
        minus_text2 = TexText(r"$^*$minus $\phi$",font_size=24 ,t2c = {r"\phi":BLUE_B}).next_to(eq_P_expand,DOWN,buff=0.1).shift(1.75*RIGHT)
        self.wait(6.75)  # ⏱️ t = 2:18.00
        self.play(FadeIn(minus_text2),run_time=0.5)  # ⏱️ t = 2:24.75
        self.wait(0.25)  # ⏱️ t = 2:25.25
        self.play(FadeOut(minus_text2),run_time=0.5)  # ⏱️ t = 2:25.50
        self.wait(8)  # ⏱️ t = 2:26.00

        # --- 30. "Averaged over time:" below and left; rect around cos(φ) + "= cos(φ)" below; rect around -cos(2ωt+φ) + "= 0" below ---
        avg_text = TexText(r"Averaged over \\ time:", font_size=26, color=GREY_A)
        avg_text.next_to(eq_P_expand, DOWN, buff=0.2)
        avg_text.align_to(eq_P_expand, LEFT)
        avg_text.shift(LEFT * 0.5)
        avg_text.fix_in_frame()
        self.play(FadeIn(avg_text), run_time=1)  # ⏱️ t = 2:34.00
        part_cos_phi = eq_P_expand.get_part_by_tex(r"\cos(\phi)")
        if part_cos_phi is None:
            part_cos_phi = eq_P_expand
        rect_cos = SurroundingRectangle(part_cos_phi, color=YELLOW, buff=0.07)
        rect_cos.fix_in_frame()
        eq_cos_avg = Tex(r"\cos(\phi)", font_size=32, color=WHITE, t2c={r"\phi": BLUE_B})
        eq_cos_avg.next_to(rect_cos, DOWN, buff=0.3)
        eq_cos_avg.fix_in_frame()
        part_cos2 = eq_P_expand.get_part_by_tex(r"\cos(2\omega t - \phi)")
        # if part_cos2 is None:
        #     part_cos2 = eq_P_expand.get_part_by_tex(r"2\omega")
        # if part_cos2 is not None:
        rect_cos2 = SurroundingRectangle(part_cos2, color=RED, buff=0.07)
        # else:
        #     rect_cos2 = SurroundingRectangle(eq_P_expand, color=YELLOW, buff=0.02)
        rect_cos2.fix_in_frame()
        eq_zero = Tex(r"= 0", font_size=32, color=WHITE)
        eq_zero.next_to(rect_cos2, DOWN, buff=0.32)
        eq_zero.fix_in_frame()
        self.wait(1)  # ⏱️ t = 2:35.00
        # self.play(ShowCreation(rect_cos), FadeIn(eq_cos_avg), run_time=0.5)
        self.play(ShowCreation(rect_cos2), run_time=1.5)  # ⏱️ t = 2:36.00
        self.wait(7.5)  # ⏱️ t = 2:37.50
        self.play(FadeIn(eq_zero), run_time=1.5)  # ⏱️ t = 2:45.00

        self.wait(1.0)  # ⏱️ t = 2:46.50

        # --- 31. Below: <P(t)> = (I_0 V_0/2) cos(φ); to the right: = (1/2) I_0 V_0 cos(φ) ---
        eq_avg_phi = Tex(
            r"\langle P(t) \rangle = \frac{I_0 V_0}{2} \cos(\phi)",
            font_size=32,
            color=WHITE,
            t2c={"P": GREEN, "I_0": RED_A, "V_0": TEAL, r"\phi": BLUE_B},
        )
        eq_avg_phi.next_to(eq_zero, DOWN, buff=0.35)
        align_by_tex(eq_avg_phi, eq_avg_left, "=")
        eq_avg_phi.fix_in_frame()
        self.play(FadeIn(eq_avg_phi), run_time=1)  # ⏱️ t = 2:47.50
        self.wait(8.5)  # ⏱️ t = 2:48.50
        eq_avg_phi_right = Tex(r"= I_\text{RMS} V_\text{RMS} \cos(\phi)", font_size=32, color=WHITE, t2c={"I": RED_A, "V": TEAL, r"\phi": BLUE_B})
        eq_avg_phi_right.next_to(eq_avg_phi, DOWN, buff=0.3)
        align_by_tex(eq_avg_phi_right, eq_avg_phi, "=")
        eq_avg_phi_right.fix_in_frame()
        self.play(FadeIn(eq_avg_phi_right), run_time=1)  # ⏱️ t = 2:57.00
        self.wait(7)  # ⏱️ t = 2:58.00

        # --- 32. FlashAround cos(φ) in the equation ---
        part_cos_phi_eq = eq_avg_phi_right.get_part_by_tex(r"\cos(\phi)")
        # if part_cos_phi_eq is None:
        #     part_cos_phi_eq = eq_avg_phi
        self.play(FlashAround(part_cos_phi_eq, color=YELLOW, buff=0.06, run_time=2))  # ⏱️ t = 3:05.00
        self.wait(1.5)  # ⏱️ t = 3:07.00

        # --- 33. Fade out derivation equations except '= I_RMS V_RMS cos(φ)'; keep V(t), I(t), P(t) on the left above the graph ---
        to_fade_derivation = VGroup(
            eq_avg_full, eq_P_gen_copy,
            eq_trig, rect_trig, eq_AB, eq_P_expand, avg_text,
            rect_cos2, eq_zero, eq_avg_phi,
        )
        self.play(FadeOut(to_fade_derivation), run_time=1.5)  # ⏱️ t = 3:08.50
        # self.wait(0.5)

        # --- 34. Transform '= I_RMS V_RMS cos(φ)' into '<P(t)> = I_RMS V_RMS cos(φ)' and move to left, below P(t) equation, = aligned ---
        eq_P_avg_final = Tex(
            r"\langle P(t) \rangle = I_\text{RMS} V_\text{RMS} \cos(\phi)",
            font_size=32,
            color=WHITE,
            t2c={"P": GREEN, "I": RED_A, "V": TEAL, r"\phi": BLUE_B},
        )
        eq_P_avg_final.next_to(eq_P_gen, DOWN, buff=0.3)
        align_by_tex(eq_P_avg_final, eq_P_gen, "=")
        eq_P_avg_final.fix_in_frame()
        self.play(Transform(eq_avg_phi_right, eq_P_avg_final), run_time=1.0)  # ⏱️ t = 3:10.00
        # eq_avg_phi_right.generate_target()
        # eq_avg_phi_right.target.next_to(eq_P_gen, DOWN, buff=0.3)
        # align_by_tex(eq_avg_phi_right, eq_P_gen, "=")
        # self.play(MoveToTarget(eq_avg_phi_right), run_time=0.6)
        # self.wait(0.5)
        self.wait(3)  # ⏱️ t = 3:11.00
        # --- 35. Animate current curve to phase shift φ = 0 ---
        phi_tracker = ValueTracker(phi_gen)

        def update_current_curve(c):
            phi = phi_tracker.get_value()
            new_curve = axes_p3.get_graph(
                lambda t: I0_gen * np.sin(t - phi),
                x_range=[0, 2 * PI],
                color=RED_A,
                stroke_width=4,
            )
            new_curve.fix_in_frame()
            c.become(new_curve)

        current_curve_gen.add_updater(update_current_curve)
        self.play(phi_tracker.animate.set_value(0), run_time=1.5)  # ⏱️ t = 3:14.00
        current_curve_gen.clear_updaters()
        self.wait(2)  # ⏱️ t = 3:15.50

        # --- 36. Animate in the power curve (P(t) with φ=0: sin²(ωt)) ---
        def power_val_gen(t, phi_val):
            return scale_P_p3 * V_max_p3 * I0_gen * np.sin(t) * np.sin(t - phi_val)

        power_curve_gen = axes_p3.get_graph(
            lambda t: power_val_gen(t, 0),
            x_range=[0, 2 * PI],
            color=GREEN,
            stroke_width=4,
        )
        power_curve_gen.fix_in_frame()
        self.play(ShowCreation(power_curve_gen), run_time=1.5)  # ⏱️ t = 3:17.50
        # self.wait(0.5)

        # --- 37. Animate in average power dashed line and label with static versions first, then replace with updater versions ---
        P_avg_y_0 = scale_P_p3 * V_max_p3 * I0_gen * 0.5 * np.cos(0)
        dash_start_0 = axes_p3.coords_to_point(0, P_avg_y_0)
        dash_end_0 = axes_p3.coords_to_point(2 * PI, P_avg_y_0)
        avg_line_p3_static = DashedLine(
            dash_start_0, dash_end_0,
            dash_length=0.15,
            stroke_width=3,
            stroke_color=GREEN,
        )
        avg_line_p3_static.fix_in_frame()
        label_avg_p3_static = Tex(r"\langle P(t) \rangle", font_size=28, color=YELLOW, t2c={"P": GREEN})
        label_avg_p3_static.next_to(avg_line_p3_static, LEFT, buff=0.15)
        label_avg_p3_static.fix_in_frame()
        self.play(FadeIn(avg_line_p3_static), FadeIn(label_avg_p3_static), run_time=1.5)  # ⏱️ t = 3:19.00
        self.wait(0.5)  # ⏱️ t = 3:20.50

        def get_avg_line_p3():
            P_avg_y = scale_P_p3 * V_max_p3 * I0_gen * 0.5 * np.cos(phi_tracker.get_value())
            start = axes_p3.coords_to_point(0, P_avg_y)
            end = axes_p3.coords_to_point(2 * PI, P_avg_y)
            line = DashedLine(
                start, end,
                dash_length=0.15,
                stroke_width=3,
                stroke_color=GREEN,
            )
            line.fix_in_frame()
            return line

        avg_line_p3 = always_redraw(get_avg_line_p3)

        def get_label_avg_p3():
            lab = Tex(r"\langle P(t) \rangle", font_size=28, color=YELLOW, t2c={"P": GREEN})
            lab.next_to(avg_line_p3, LEFT, buff=0.15)
            lab.fix_in_frame()
            return lab

        label_avg_p3 = always_redraw(get_label_avg_p3)
        self.play(
            FadeOut(avg_line_p3_static), FadeOut(label_avg_p3_static),
            FadeIn(avg_line_p3), FadeIn(label_avg_p3),
            run_time=1,
        )  # ⏱️ t = 3:21.00
        self.wait(3)  # ⏱️ t = 3:22.00

        # --- 38. Fade in one updater mobject below eq_P_avg_final: cos((updater φ)) = (updater cos φ), i.e. both angle and value from phi_tracker ---
        def get_cos_phi_eq():
            phi_val = phi_tracker.get_value()
            phi_deg = phi_val * 180 / PI
            cos_val = np.cos(phi_val)
            eq = Tex(
                r"\cos(\phi = " + f"{phi_deg:.1f}" + r"°) = " + f"{cos_val:.2f}",
                font_size=28,
                color=WHITE,
                t2c = {r"\phi": BLUE_B}
            )
            eq.next_to(eq_avg_phi_right, DOWN, buff=0.3)
            eq.fix_in_frame()
            return eq

        eq_cos_phi_init = get_cos_phi_eq()
        eq_cos_phi_display = always_redraw(get_cos_phi_eq)
        self.play(FadeIn(eq_cos_phi_init), run_time=1.5)  # ⏱️ t = 3:25.00
        self.add(eq_cos_phi_display)
        self.remove(eq_cos_phi_init)
        self.wait(3)  # ⏱️ t = 3:26.50

        # --- 39. φ varying steadily towards 90°: cos(φ), current curve, power curve, dashed line and label all update via updaters ---
        current_curve_gen.add_updater(update_current_curve)
        power_curve_gen.add_updater(
            lambda m: m.become(
                axes_p3.get_graph(
                    lambda t: power_val_gen(t, phi_tracker.get_value()),
                    x_range=[0, 2 * PI],
                    color=GREEN,
                    stroke_width=4,
                ).fix_in_frame()
            )
        )
        self.play(phi_tracker.animate.set_value(PI / 2), run_time=8.0)  # ⏱️ t = 3:29.50
        current_curve_gen.clear_updaters()
        power_curve_gen.clear_updaters()
        self.wait(4.5)  # ⏱️ t = 3:37.50

        # --- 40. SurroundingRectangle around cos(φ) in equation; "Power Factor" below it ---
        part_cos_phi_pf = eq_P_avg_final.get_part_by_tex(r"\cos(\phi)")
        rect_cos_phi_pf = SurroundingRectangle(part_cos_phi_pf, color=YELLOW, buff=0.06)
        rect_cos_phi_pf.fix_in_frame()
        power_factor_text = TexText("Power Factor", font_size=32, color=YELLOW)
        power_factor_text.next_to(rect_cos_phi_pf, RIGHT, buff=0.2)
        power_factor_text.fix_in_frame()
        self.play(ShowCreation(rect_cos_phi_pf), run_time=1.5)  # ⏱️ t = 3:42.00
        self.wait(1.5)  # ⏱️ t = 3:43.50
        self.play(FadeIn(power_factor_text), run_time=1)  # ⏱️ t = 3:45.00
        self.wait(10.5)  # ⏱️ t = 3:46.00
        # self.play(Indicate(avg_line_p3),Indicate(avg_line_p3))

        # --- 41. Reverse animation: φ steadily back to 0, everything updating ---
        current_curve_gen.add_updater(update_current_curve)
        power_curve_gen.add_updater(
            lambda m: m.become(
                axes_p3.get_graph(
                    lambda t: power_val_gen(t, phi_tracker.get_value()),
                    x_range=[0, 2 * PI],
                    color=GREEN,
                    stroke_width=4,
                ).fix_in_frame()
            )
        )
        self.play(phi_tracker.animate.set_value(0), run_time=8.0)  # ⏱️ t = 3:56.50
        current_curve_gen.clear_updaters()
        power_curve_gen.clear_updaters()
        self.wait(1.5)  # ⏱️ t = 4:04.50

        # --- 42. Right-hand side: Underline + heading "φ = 0; ⟨P(t)⟩ = I_RMS V_RMS", then "Resistor circuit" ---
        right_anchor_p3 = np.array([4.25, 2.5, 0])
        heading_phi0 = Tex(
            r"\phi = 0; \quad \langle P(t) \rangle = I_\text{RMS} V_\text{RMS}",
            font_size=36,
            color=WHITE,
            t2c={"P": GREEN, "I": RED_A, "V": TEAL, r"\phi": BLUE_B},
        )
        heading_phi0.move_to(right_anchor_p3)
        heading_phi0.fix_in_frame()
        underline_phi0 = Underline(heading_phi0, buff=0.08)
        underline_phi0.fix_in_frame()
        self.play(FadeIn(heading_phi0), ShowCreation(underline_phi0), run_time=1.5)  # ⏱️ t = 4:06.00
        resistor_circuit_text = TexText("Resistor circuit", font_size=32, color=WHITE)
        resistor_circuit_text.next_to(underline_phi0, DOWN, buff=0.25)
        resistor_circuit_text.fix_in_frame()
        self.play(FadeIn(resistor_circuit_text), run_time=1)  # ⏱️ t = 4:07.50
        self.wait(1)  # ⏱️ t = 4:08.50

        # --- 43. Heading "φ = +90°, -90°; ⟨P(t)⟩ = 0" with Underline; below: "Capacitor Circuit", then "Inductor Circuit" ---
        heading_phi90 = Tex(
            r"\phi = +90^\circ, -90^\circ; \quad \langle P(t) \rangle = 0",
            font_size=36,
            color=WHITE,
            t2c={"P": GREEN, r"\phi": BLUE_B},
        )
        heading_phi90.next_to(resistor_circuit_text, DOWN, buff=0.5)
        heading_phi90.fix_in_frame()
        underline_phi90 = Underline(heading_phi90, buff=0.08)
        underline_phi90.fix_in_frame()
        self.play(FadeIn(heading_phi90), ShowCreation(underline_phi90), run_time=1.5)  # ⏱️ t = 4:09.50
        capacitor_circuit_text = TexText("Capacitor Circuit", font_size=32, color=WHITE)
        capacitor_circuit_text.next_to(underline_phi90, DOWN, buff=0.25)
        capacitor_circuit_text.fix_in_frame()
        self.play(FadeIn(capacitor_circuit_text), run_time=1)  # ⏱️ t = 4:11.00
        inductor_circuit_text = TexText("Inductor Circuit", font_size=32, color=WHITE)
        inductor_circuit_text.next_to(capacitor_circuit_text, DOWN, buff=0.2)
        inductor_circuit_text.fix_in_frame()
        self.play(FadeIn(inductor_circuit_text), run_time=1)  # ⏱️ t = 4:12.00
        self.wait(3)  # ⏱️ t = 4:13.00

        # --- 44. φ varying from 0 to 90° again, everything updating ---
        current_curve_gen.add_updater(update_current_curve)
        power_curve_gen.add_updater(
            lambda m: m.become(
                axes_p3.get_graph(
                    lambda t: power_val_gen(t, phi_tracker.get_value()),
                    x_range=[0, 2 * PI],
                    color=GREEN,
                    stroke_width=4,
                ).fix_in_frame()
            )
        )
        self.play(phi_tracker.animate.set_value(PI / 2), run_time=8.0)  # ⏱️ t = 4:16.00
        current_curve_gen.clear_updaters()
        power_curve_gen.clear_updaters()
        self.wait(1.0)  # ⏱️ t = 4:24.00

        # --- 45. Below right block: "⇒ But what about the energy going to and from fields?" ---
        right_block_p3 = VGroup(
            heading_phi0, underline_phi0, resistor_circuit_text,
            heading_phi90, underline_phi90, capacitor_circuit_text, inductor_circuit_text,
        )
        energy_question = TexText(
            r"$\Rightarrow$ But what about the energy \\ going to and from fields?",
            font_size=32,
            color=WHITE,
        )
        energy_question.next_to(right_block_p3, DOWN, buff=0.4)
        energy_question.fix_in_frame()
        self.play(DrawBorderThenFill(energy_question), run_time=2)  # ⏱️ t = 4:25.00
        self.wait(2)  # ⏱️ t = 4:27.00

        # --- 46. Indicate the power curve on the graph ---
        self.play(Indicate(power_curve_gen, color=YELLOW, run_time=1.5))  # ⏱️ t = 4:29.00
        self.wait(6.5)  # ⏱️ t = 4:30.50


        # --- 47. Final fadeout ---
        power3_outro = Group(
            axes_p3, x_label_p3, y_label_p3,
            voltage_curve_p3, current_curve_gen, power_curve_gen,
            eq_V_gen, eq_I_gen, eq_P_gen, eq_avg_phi_right, eq_cos_phi_display,
            rect_cos_phi_pf, power_factor_text,
            avg_line_p3, label_avg_p3,
            heading_phi0, underline_phi0, resistor_circuit_text,
            heading_phi90, underline_phi90, capacitor_circuit_text, inductor_circuit_text,
            energy_question,
        )
        eq_cos_phi_display.clear_updaters()
        avg_line_p3.clear_updaters()
        label_avg_p3.clear_updaters()
        self.play(FadeOut(power3_outro), run_time=1.5)  # ⏱️ t = 4:37.00
        self.wait(0.3)  # ⏱️ t = 4:38.50


class Power4(InteractiveScene):
    """Real power P, Reactive power Q, Apparent power S; P = I_RMS V_RMS cos(φ), Q = I_RMS V_RMS sin(φ), S = I_RMS V_RMS."""
    def construct(self):
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.0), 8.0)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_6_Power/audio/Power_4.mp3')

        # --- 1. Upper centre: ⟨P(t)⟩ = Real Power P (P in PURPLE_A), Underline, "Power dissipated" ---
        real_heading = Tex(
            r"\langle P(t) \rangle = \text{Real Power } P",
            font_size=40,
            color=WHITE,
            t2c={"P": PURPLE_A},
        )
        real_heading[1].set_color(GREEN)
        real_heading[11].set_color(WHITE)
        real_heading.move_to(np.array([0, 2.5, 0]))
        real_heading.fix_in_frame()
        self.wait(0.5)  # ⏱️ t = 0:00.00
        self.play(DrawBorderThenFill(real_heading), run_time=2.0)  # ⏱️ t = 0:00.50
        underline_real = Underline(real_heading, buff=0.08)
        underline_real.fix_in_frame()
        self.play(ShowCreation(underline_real), run_time=1)  # ⏱️ t = 0:02.50
        self.wait(2.5)  # ⏱️ t = 0:03.50
        power_dissipated = TexText("Power dissipated", font_size=32, color=WHITE)
        power_dissipated.next_to(underline_real, DOWN, buff=0.25)
        power_dissipated.fix_in_frame()
        self.play(FadeIn(power_dissipated), run_time=1.5)  # ⏱️ t = 0:06.00
        self.wait(14)  # ⏱️ t = 0:07.50

        # --- 2. Reactive Power Q (Q in BLUE_B), Underline, "Power going in and out of fields" ---
        reactive_heading = Tex(
            r"\text{Reactive Power } Q",
            font_size=40,
            color=WHITE,
            t2c={"Q": BLUE_B},
        )
        reactive_heading.next_to(power_dissipated, DOWN, buff=0.5)
        reactive_heading.fix_in_frame()
        self.play(DrawBorderThenFill(reactive_heading), run_time=2)  # ⏱️ t = 0:21.50
        underline_reactive = Underline(reactive_heading, buff=0.08)
        underline_reactive.fix_in_frame()
        self.play(ShowCreation(underline_reactive), run_time=1)  # ⏱️ t = 0:23.50
        reactive_desc = TexText(
            "Power going in and out\nof fields",
            font_size=32,
            color=WHITE,
        )
        reactive_desc.next_to(underline_reactive, DOWN, buff=0.25)
        reactive_desc.fix_in_frame()
        self.play(FadeIn(reactive_desc), run_time=1)  # ⏱️ t = 0:24.50

        # --- 3. Apparent power S (S in GOLD), Underline, "Total power provided by source" ---
        apparent_heading = Tex(
            r"\text{Apparent Power } S",
            font_size=40,
            color=WHITE,
            t2c={"S": GOLD},
        )
        apparent_heading.next_to(reactive_desc, DOWN, buff=0.5)
        apparent_heading.fix_in_frame()
        self.wait(1.5)  # ⏱️ t = 0:25.50
        self.play(DrawBorderThenFill(apparent_heading), run_time=2)  # ⏱️ t = 0:27.00
        underline_apparent = Underline(apparent_heading, buff=0.08)
        underline_apparent.fix_in_frame()
        self.play(ShowCreation(underline_apparent), run_time=1)  # ⏱️ t = 0:29.00
        apparent_desc = TexText("Total power provided by source", font_size=32, color=WHITE)
        apparent_desc.next_to(underline_apparent, DOWN, buff=0.25)
        apparent_desc.fix_in_frame()
        self.play(FadeIn(apparent_desc), run_time=1)  # ⏱️ t = 0:30.00
        self.wait(2)  # ⏱️ t = 0:31.00

        # --- 4. Shift everything left by 1 ---
        left_column = VGroup(
            real_heading, underline_real, power_dissipated,
            reactive_heading, underline_reactive, reactive_desc,
            apparent_heading, underline_apparent, apparent_desc,
        )
        self.play(left_column.animate.shift(LEFT), run_time=1.0)  # ⏱️ t = 0:33.00
        self.wait(0.5)  # ⏱️ t = 0:34.00

        # --- 5. Right of first block: brace } and "= I_RMS V_RMS cos(φ)" ---
        brace_real = Tex(r"\}", font_size=100, color=WHITE)
        brace_real.next_to(underline_real, RIGHT, buff=0.15)
        brace_real.fix_in_frame()
        eq_real = Tex(
            r"= I_\text{RMS} V_\text{RMS} \cos(\phi)",
            font_size=36,
            color=WHITE,
            t2c={"I": RED_A, "V": TEAL, r"\phi": BLUE_B},
        )
        eq_real.next_to(brace_real, RIGHT, buff=0.2)
        eq_real.fix_in_frame()
        self.play(FadeIn(brace_real), FadeIn(eq_real), run_time=1.5)  # ⏱️ t = 0:34.50
        self.wait(10)  # ⏱️ t = 0:36.00

        # --- 6. Right of Apparent power block: brace } and "= I_RMS V_RMS" ---
        brace_apparent = Tex(r"\}", font_size=100, color=WHITE)
        brace_apparent.next_to(underline_apparent, RIGHT, buff=0.7)
        brace_apparent.fix_in_frame()
        eq_apparent = Tex(
            r"= I_\text{RMS} V_\text{RMS}",
            font_size=36,
            color=WHITE,
            t2c={"I": RED_A, "V": TEAL},
        )
        eq_apparent.next_to(brace_apparent, RIGHT, buff=0.2)
        eq_apparent.fix_in_frame()
        self.play(FadeIn(brace_apparent), FadeIn(eq_apparent), run_time=1.5)  # ⏱️ t = 0:46.00
        self.wait(13.5)  # ⏱️ t = 0:47.50
        # --- 7. Right of Reactive power block: brace } and "= I_RMS V_RMS sin(φ)" ---
        brace_reactive = Tex(r"\}", font_size=100, color=WHITE)
        brace_reactive.next_to(underline_reactive, RIGHT, buff=0.7)
        brace_reactive.fix_in_frame()
        eq_reactive = Tex(
            r"= I_\text{RMS} V_\text{RMS} \sin(\phi)",
            font_size=36,
            color=WHITE,
            t2c={"I": RED_A, "V": TEAL, r"\phi": BLUE_B},
        )
        eq_reactive.next_to(brace_reactive, RIGHT, buff=0.2)
        eq_reactive.fix_in_frame()
        self.play(FadeIn(brace_reactive), FadeIn(eq_reactive), run_time=1.5)  # ⏱️ t = 1:01.00
        self.wait(3.5)  # ⏱️ t = 1:02.50

        # --- 8. Fade out underlines, three description texts, and three braces; transform Real heading to just "Real Power P" ---
        real_heading_short = Tex(
            r"\text{Real Power } P",
            font_size=40,
            color=WHITE,
            t2c={"P": PURPLE_A},
        )
        real_heading_short.move_to(real_heading.get_center())
        real_heading_short.fix_in_frame()
        real_heading_short[4].set_color(WHITE)
        self.play(
            FadeOut(underline_real), FadeOut(underline_reactive), FadeOut(underline_apparent),
            FadeOut(power_dissipated), FadeOut(reactive_desc), FadeOut(apparent_desc),
            FadeOut(brace_real), FadeOut(brace_apparent), FadeOut(brace_reactive),
            Transform(real_heading, real_heading_short),
            run_time=1.5,
        )  # ⏱️ t = 1:06.00
        self.wait(0.5)  # ⏱️ t = 1:07.50

        # --- 9. Shift Real Power P left of eq_real, Reactive Power Q left of eq_reactive, Apparent Power S left of eq_apparent (simultaneously) ---
        real_heading.generate_target()
        real_heading.target.next_to(eq_real, LEFT, buff=0.25)
        reactive_heading.generate_target()
        reactive_heading.target.next_to(eq_reactive, LEFT, buff=0.25)
        apparent_heading.generate_target()
        apparent_heading.target.next_to(eq_apparent, LEFT, buff=0.25)
        self.play(
            MoveToTarget(real_heading),
            MoveToTarget(reactive_heading),
            MoveToTarget(apparent_heading),
            run_time=1.0,
        )  # ⏱️ t = 1:08.00
        self.wait(5.5)  # ⏱️ t = 1:09.00

        # --- 10. Shift everything on screen right by 1.5 ---
        on_screen_p4 = VGroup(
            real_heading, reactive_heading, apparent_heading,
            eq_real, eq_reactive, eq_apparent,
        )
        self.play(on_screen_p4.animate.shift(RIGHT * 1.75), run_time=1.0)  # ⏱️ t = 1:14.50
        self.wait(0.5)  # ⏱️ t = 1:15.50

        # --- 11. Impedance Z heading to the left of Apparent Power, with Underline and "Total opposition to current" below ---
        impedance_heading = Tex(
            r"\text{Impedance } Z",
            font_size=40,
            color=WHITE,
            t2c={"Z": GOLD},
        )
        impedance_heading.next_to(apparent_heading, LEFT, buff=3)
        impedance_heading.fix_in_frame()
        underline_impedance = Underline(impedance_heading, buff=0.08)
        underline_impedance.fix_in_frame()
        impedance_desc = TexText("Total opposition to current", font_size=32, color=WHITE)
        impedance_desc.next_to(underline_impedance, DOWN, buff=0.25)
        impedance_desc.fix_in_frame()
        self.play(DrawBorderThenFill(impedance_heading), run_time=1.5)  # ⏱️ t = 1:16.00
        self.play(ShowCreation(underline_impedance), run_time=1)  # ⏱️ t = 1:17.50
        self.play(FadeIn(impedance_desc), run_time=1)  # ⏱️ t = 1:18.50
        self.wait(2.5)  # ⏱️ t = 1:19.50

        # --- 12. Reactance X to the left of Reactive power heading, Resistance R to the left of Real power heading; underlines; aligned horizontally with Impedance ---
        reactance_heading = Tex(
            r"\text{Reactance } X",
            font_size=40,
            color=WHITE,
            t2c={"X": BLUE_B},
        )
        reactance_heading.next_to(reactive_heading, LEFT, buff=3.05)
        # reactance_heading.align_to(impedance_heading,UP)
        reactance_heading.fix_in_frame()
        underline_reactance = Underline(reactance_heading, buff=0.08)
        underline_reactance.fix_in_frame()
        resistance_heading = Tex(
            r"\text{Resistance } R",
            font_size=40,
            color=WHITE,
            t2c={"R": PURPLE_A},
        )
        resistance_heading[0].set_color(WHITE)
        resistance_heading.next_to(real_heading, LEFT, buff=3.7)
        # resistance_heading.align_to(impedance_heading, UP)
        resistance_heading.fix_in_frame()
        underline_resistance = Underline(resistance_heading, buff=0.08)
        underline_resistance.fix_in_frame()
        self.play(
            DrawBorderThenFill(reactance_heading), ShowCreation(underline_reactance),
            DrawBorderThenFill(resistance_heading), ShowCreation(underline_resistance),
            run_time=1.5,
        )  # ⏱️ t = 1:22.00
        self.wait(2)  # ⏱️ t = 1:23.50

        # --- 13. Fade out impedance/reactance/resistance descriptions and underlines; fade in "Impedance Triangle" title with Underline ---
        imp_triangle_title = TexText("Impedance Triangle", font_size=40, color=WHITE)
        imp_triangle_title.move_to(resistance_heading.get_center()).shift(0.75*UP)
        imp_triangle_title.fix_in_frame()
        imp_triangle_underline = Underline(imp_triangle_title, buff=0.08)
        imp_triangle_underline.fix_in_frame()
        self.play(
            FadeOut(impedance_desc),
            FadeOut(underline_impedance), FadeOut(underline_reactance), FadeOut(underline_resistance),
            FadeOut(impedance_heading), FadeOut(reactance_heading), FadeOut(resistance_heading),
            DrawBorderThenFill(imp_triangle_title), ShowCreation(imp_triangle_underline),
            run_time=1.5,
        )  # ⏱️ t = 1:25.50
        # self.wait(0.5)

        # --- 14. Phasor diagram below title (Impedance3 style): axes, then Re/Im labels, then Z/R/X vectors and labels ---
        pd_width = 4
        pd_height = 4
        pd_center = np.array([-3.5,  0, 0])
        imp_phasor_axes = Axes(
            x_range=[-1.2, 1.2, 0.5],
            y_range=[-1.2, 1.2, 0.5],
            width=pd_width,
            height=pd_height,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False},
        )
        imp_phasor_axes.move_to(pd_center)
        imp_phasor_axes.fix_in_frame()
        # self.play( run_time=1.5)
        imp_re_label = Tex(r"\text{Re}", font_size=32, color=WHITE).next_to(imp_phasor_axes.x_axis.get_end(), RIGHT, buff=0.08)
        imp_im_label = Tex(r"\text{Im}", font_size=32, color=WHITE).next_to(imp_phasor_axes.y_axis.get_end(), RIGHT, buff=0.08)
        imp_re_label.fix_in_frame()
        imp_im_label.fix_in_frame()
        # self.play( run_time=1.5)
        R_norm = 1.2
        X_norm = 0.9
        phi_rad_p4 = np.arctan2(X_norm, R_norm)
        pd_origin = imp_phasor_axes.coords_to_point(0, 0)
        tip_R_pd = imp_phasor_axes.coords_to_point(R_norm, 0)
        tip_Z_pd = imp_phasor_axes.coords_to_point(R_norm, X_norm)
        arrow_Z_p4 = Arrow(pd_origin, tip_Z_pd, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2).set_color(GOLD)
        arrow_Z_p4.fix_in_frame()
        arrow_R_p4 = Arrow(pd_origin, tip_R_pd, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2).set_color(PURPLE_A)
        arrow_R_p4.fix_in_frame()
        arrow_X_p4 = Arrow(tip_R_pd, tip_Z_pd, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2).set_color(BLUE_B)
        arrow_X_p4.fix_in_frame()
        label_Z_p4 = Tex(r"Z", font_size=38).set_color(GOLD)
        label_Z_p4.next_to(arrow_Z_p4, LEFT, buff=0.08).shift(0.8 * RIGHT + 0.2 * UP)
        label_Z_p4.fix_in_frame()
        label_R_p4 = Tex(r"R", font_size=38).set_color(PURPLE_A)
        label_R_p4.next_to(arrow_R_p4, DOWN, buff=0.08)
        label_R_p4.fix_in_frame()
        label_X_p4 = Tex(r"X", font_size=38).set_color(BLUE_B)
        label_X_p4.next_to(arrow_X_p4.get_center(), RIGHT, buff=0.08)
        label_X_p4.fix_in_frame()
        self.play(
            DrawBorderThenFill(imp_phasor_axes),FadeIn(imp_re_label), FadeIn(imp_im_label),
            GrowArrow(arrow_Z_p4), FadeIn(label_Z_p4),
            GrowArrow(arrow_R_p4), FadeIn(label_R_p4),
            GrowArrow(arrow_X_p4), FadeIn(label_X_p4),
            run_time=1.5,
        )  # ⏱️ t = 1:27.00
        self.wait(5)  # ⏱️ t = 1:28.50

        # --- 15. Equations below phasor diagram: |Z|^2 = R^2 + X^2, then Z = R + jX ---
        eq_z_sq = Tex(
            r"Z^2 = R^2 + X^2",
            font_size=42,
            color=WHITE,
            t2c={"Z": GOLD, "R": PURPLE_A, "X": BLUE_B},
        )
        eq_z_sq.next_to(imp_phasor_axes, DOWN, buff=0.5)
        eq_z_sq.fix_in_frame()
        self.play(FadeIn(eq_z_sq), run_time=1.5)  # ⏱️ t = 1:33.50
        eq_z_r_jx = Tex(
            r"Z = R + j X",
            font_size=42,
            color=WHITE,
            t2c={"Z": GOLD, "R": PURPLE_A, "X": BLUE_B},
        )
        eq_z_r_jx.next_to(eq_z_sq, DOWN, buff=0.25)
        eq_z_r_jx.fix_in_frame()
        self.wait(3.5)  # ⏱️ t = 1:35.00
        self.play(FadeIn(eq_z_r_jx), run_time=1.5)  # ⏱️ t = 1:38.50

        # --- 16. Angle arc between Z and R, and label φ to the right of it ---
        arc_radius_phi_p4 = 0.6
        phi_arc_p4 = Arc(
            start_angle=0,
            angle=phi_rad_p4,
            radius=arc_radius_phi_p4,
            n_components=12,
            arc_center=pd_origin,
        )
        phi_arc_p4.set_stroke(BLUE_B, width=2)
        phi_arc_p4.fix_in_frame()
        phi_label_p4 = Tex(r"\phi", font_size=32).set_color(BLUE_B)
        phi_label_p4.move_to(
            imp_phasor_axes.coords_to_point(
                arc_radius_phi_p4 * 0.7 * np.cos(phi_rad_p4 / 2),
                arc_radius_phi_p4 * 0.7 * np.sin(phi_rad_p4 / 2),
            )
        ).shift(0.12 * RIGHT)
        phi_label_p4.fix_in_frame()
        self.wait(3)  # ⏱️ t = 1:40.00
        self.play(ShowCreation(phi_arc_p4), FadeIn(phi_label_p4), run_time=1.5)  # ⏱️ t = 1:43.00
        self.wait(9.0)  # ⏱️ t = 1:44.50
        self.play(FlashAround(real_heading),FlashAround(reactive_heading),FlashAround(apparent_heading),run_time=2)  # ⏱️ t = 1:53.50

        # --- 17. Below Real/Reactive/Apparent: P², Q², S² expressions with = aligned; then S² = P² + Q² in line with |Z|² = R² + X² ---
        self.wait(3)  # ⏱️ t = 1:55.50
        eq_P_sq = Tex(
            r"P^2 = I_\text{RMS}^2 V_\text{RMS}^2 \cos^2(\phi)",
            font_size=36,
            color=WHITE,
            t2c={"P": PURPLE_A, "I": RED_A, "V": TEAL, r"\phi": BLUE_B},
        )
        eq_P_sq.next_to(eq_real, DOWN, buff=0.25)
        align_by_tex(eq_P_sq, eq_real, "=")
        eq_P_sq.fix_in_frame()
        eq_Q_sq = Tex(
            r"Q^2 = I_\text{RMS}^2 V_\text{RMS}^2 \sin^2(\phi)",
            font_size=36,
            color=WHITE,
            t2c={"Q": BLUE_B, "I": RED_A, "V": TEAL, r"\phi": BLUE_B},
        )
        eq_Q_sq.next_to(eq_reactive, DOWN, buff=0.25)
        align_by_tex(eq_Q_sq, eq_real, "=")
        eq_Q_sq.fix_in_frame()
        eq_S_sq = Tex(
            r"S^2 = I_\text{RMS}^2 V_\text{RMS}^2",
            font_size=36,
            color=WHITE,
            t2c={"I": RED_A, "V": TEAL},
        )
        eq_S_sq[0].set_color(GOLD)
        eq_S_sq.next_to(eq_apparent, DOWN, buff=0.25)
        align_by_tex(eq_S_sq, eq_real, "=")
        eq_S_sq.fix_in_frame()
        self.play(FadeIn(eq_P_sq), run_time=1.0)  # ⏱️ t = 1:58.50
        self.play(FadeIn(eq_Q_sq), run_time=1.0)  # ⏱️ t = 1:59.50
        self.play(FadeIn(eq_S_sq), run_time=1.0)  # ⏱️ t = 2:00.50

        eq_S2_P2_Q2 = Tex(
            r"S^2 = P^2 + Q^2",
            font_size=42,
            color=WHITE,
            t2c={"S": GOLD, "P": PURPLE_A, "Q": BLUE_B},
        )
        eq_S2_P2_Q2.move_to(np.array([4, eq_z_sq.get_center()[1], 0]))
        eq_S2_P2_Q2.fix_in_frame()
        self.wait(1.5)  # ⏱️ t = 2:01.50
        self.play(DrawBorderThenFill(eq_S2_P2_Q2), run_time=1.5)  # ⏱️ t = 2:03.00
        self.wait(4.5)  # ⏱️ t = 2:04.50
        # --- 18. Fade out headings and expressions for P, Q, S and the P², Q², S² equations ---
        to_fade_power_eqs = VGroup(
            real_heading, reactive_heading, apparent_heading,
            eq_real, eq_reactive, eq_apparent,
            eq_P_sq, eq_Q_sq, eq_S_sq,
        )
        self.play(FadeOut(to_fade_power_eqs), run_time=1.5)  # ⏱️ t = 2:09.00
        # self.wait(0.5)

        # --- 19. Second phasor axes (power triangle) on the right, aligned with impedance diagram ---
        pd_center_power = np.array([3.5, pd_center[1], 0])
        power_phasor_axes = Axes(
            x_range=[-1.2, 1.2, 0.5],
            y_range=[-1.2, 1.2, 0.5],
            width=pd_width,
            height=pd_height,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False},
        )
        power_phasor_axes.move_to(pd_center_power)
        power_phasor_axes.fix_in_frame()
        power_triangle_title = TexText("Power Triangle", font_size=40, color=WHITE)
        power_triangle_title.move_to(np.array([pd_center_power[0], imp_triangle_title.get_center()[1], 0]))
        power_triangle_title.fix_in_frame()
        power_triangle_underline = Underline(power_triangle_title, buff=0.08)
        power_triangle_underline.fix_in_frame()
        power_re_label = Tex(r"\text{Re}", font_size=32, color=WHITE).next_to(power_phasor_axes.x_axis.get_end(), RIGHT, buff=0.08)
        power_im_label = Tex(r"\text{Im}", font_size=32, color=WHITE).next_to(power_phasor_axes.y_axis.get_end(), RIGHT, buff=0.08)
        power_re_label.fix_in_frame()
        power_im_label.fix_in_frame()
        self.play(
            DrawBorderThenFill(power_phasor_axes),
            DrawBorderThenFill(power_re_label),
            DrawBorderThenFill(power_im_label),
            FadeIn(power_triangle_title),
            ShowCreation(power_triangle_underline),
            run_time=1.5,
        )  # ⏱️ t = 2:10.50

        # --- 20. Three vectors on power phasor (P, Q, S) and labels, same geometry as impedance diagram ---
        pd_origin_power = power_phasor_axes.coords_to_point(0, 0)
        tip_P_pd = power_phasor_axes.coords_to_point(R_norm, 0)
        tip_S_pd = power_phasor_axes.coords_to_point(R_norm, X_norm)
        arrow_S_p4 = Arrow(pd_origin_power, tip_S_pd, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2).set_color(GOLD)
        arrow_S_p4.fix_in_frame()
        arrow_P_p4 = Arrow(pd_origin_power, tip_P_pd, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2).set_color(PURPLE_A)
        arrow_P_p4.fix_in_frame()
        arrow_Q_p4 = Arrow(tip_P_pd, tip_S_pd, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2).set_color(BLUE_B)
        arrow_Q_p4.fix_in_frame()
        label_S_p4 = Tex(r"S", font_size=38).set_color(GOLD)
        label_S_p4.next_to(arrow_S_p4, LEFT, buff=0.08).shift(0.8 * RIGHT + 0.2 * UP)
        label_S_p4.fix_in_frame()
        label_P_p4 = Tex(r"P", font_size=38).set_color(PURPLE_A)
        label_P_p4.next_to(arrow_P_p4, DOWN, buff=0.08)
        label_P_p4.fix_in_frame()
        label_Q_p4 = Tex(r"Q", font_size=38).set_color(BLUE_B)
        label_Q_p4.next_to(arrow_Q_p4.get_center(), RIGHT, buff=0.08)
        label_Q_p4.fix_in_frame()
        self.play(
            GrowArrow(arrow_S_p4), FadeIn(label_S_p4),
            GrowArrow(arrow_P_p4), FadeIn(label_P_p4),
            GrowArrow(arrow_Q_p4), FadeIn(label_Q_p4),
            run_time=1.5,
        )  # ⏱️ t = 2:12.00
        self.wait(2)  # ⏱️ t = 2:13.50

        # --- 21. Angle arc between S and P on power diagram, label φ ---
        phi_arc_power = Arc(
            start_angle=0,
            angle=phi_rad_p4,
            radius=arc_radius_phi_p4,
            n_components=12,
            arc_center=pd_origin_power,
        )
        phi_arc_power.set_stroke(BLUE_B, width=2)
        phi_arc_power.fix_in_frame()
        phi_label_power = Tex(r"\phi", font_size=32).set_color(BLUE_B)
        phi_label_power.move_to(
            power_phasor_axes.coords_to_point(
                arc_radius_phi_p4 * 0.7 * np.cos(phi_rad_p4 / 2),
                arc_radius_phi_p4 * 0.7 * np.sin(phi_rad_p4 / 2),
            )
        ).shift(0.12 * RIGHT)
        phi_label_power.fix_in_frame()
        self.play(ShowCreation(phi_arc_power), FadeIn(phi_label_power), run_time=1)  # ⏱️ t = 2:15.50

        # --- 22. S = P + j Q below S² = P² + Q², horizontally in line with Z = R + jX ---
        eq_S_P_jQ = Tex(
            r"S = P + j Q",
            font_size=42,
            color=WHITE,
            t2c={"S": GOLD, "P": PURPLE_A, "Q": BLUE_B},
        )
        eq_S_P_jQ.next_to(eq_S2_P2_Q2, DOWN, buff=0.25)
        eq_S_P_jQ.move_to(np.array([eq_S_P_jQ.get_center()[0], eq_z_r_jx.get_center()[1], 0]))
        eq_S_P_jQ.fix_in_frame()
        self.wait(7.5)  # ⏱️ t = 2:16.50
        self.play(FadeIn(eq_S_P_jQ), run_time=1)  # ⏱️ t = 2:24.00
        self.wait(2.5)  # ⏱️ t = 2:25.00

        # --- 23. FlashAround P in equation and P on phasor; then Q in equation and Q on phasor ---
        part_P_eq = eq_S_P_jQ.get_part_by_tex("P")
        self.play(
            FlashAround(part_P_eq, color=YELLOW, buff=0.06, run_time=1),
            FlashAround(label_P_p4, color=YELLOW, buff=0.06, run_time=1),
        )  # ⏱️ t = 2:27.50
        part_Q_eq = eq_S_P_jQ.get_part_by_tex("Q")
        self.wait(1.5)  # ⏱️ t = 2:28.50
        self.play(
            FlashAround(part_Q_eq, color=YELLOW, buff=0.06, run_time=1),
            FlashAround(label_Q_p4, color=YELLOW, buff=0.06, run_time=1),
        )  # ⏱️ t = 2:30.00
        self.wait(3.5)  # ⏱️ t = 2:31.00

        # --- 24. Briefly fade out all mobjects on the right hand side ---
        right_side_group = VGroup(
            power_phasor_axes, power_re_label, power_im_label,
            power_triangle_title, power_triangle_underline,
            arrow_S_p4, arrow_P_p4, arrow_Q_p4,
            label_S_p4, label_P_p4, label_Q_p4,
            phi_arc_power, phi_label_power,
            eq_S2_P2_Q2, eq_S_P_jQ,
        )
        self.play(FadeOut(right_side_group), run_time=1.5)  # ⏱️ t = 2:34.50
        self.wait(6)  # ⏱️ t = 2:36.00

        # --- 25. Right side top: V_RMS = |Z| I_RMS, rectangle, "Ohm's law" below ---
        right_top_anchor = np.array([4, 3, 0])
        eq_ohms = Tex(
            r"V_\text{RMS} = I_\text{RMS} Z",
            font_size=36,
            color=WHITE,
            t2c={"V": TEAL, "Z": GOLD, "I": RED_A},
        )
        eq_ohms.move_to(right_top_anchor)
        eq_ohms.fix_in_frame()
        rect_ohms = SurroundingRectangle(eq_ohms, color=WHITE, buff=0.15)
        rect_ohms.fix_in_frame()
        ohms_law_text = TexText("Ohm's law", font_size=28, color=WHITE)
        ohms_law_text.next_to(rect_ohms, DOWN, buff=0.15)
        ohms_law_text.fix_in_frame()
        self.play(DrawBorderThenFill(eq_ohms), run_time=1.5)  # ⏱️ t = 2:42.00
        self.play(ShowCreation(rect_ohms), run_time=1)  # ⏱️ t = 2:43.50
        self.play(FadeIn(ohms_law_text), run_time=1)  # ⏱️ t = 2:44.50
        self.wait(0.5)  # ⏱️ t = 2:45.50

        # --- 26. Fade in three headings on right: Apparent Power S, Real Power P, Reactive Power Q (with underlines) ---
        apparent_heading_rh = Tex(
            r"\text{Apparent Power } S",
            font_size=36,
            color=WHITE,
            t2c={"S": GOLD},
        )
        apparent_heading_rh.next_to(ohms_law_text, DOWN, buff=0.6)
        apparent_heading_rh.fix_in_frame()
        underline_apparent_rh = Underline(apparent_heading_rh, buff=0.08)
        underline_apparent_rh.fix_in_frame()
        real_heading_rh = Tex(
            r"\text{Real Power } P",
            font_size=36,
            color=WHITE,
            t2c={"P": PURPLE_A},
        )
        real_heading_rh[4].set_color(WHITE)
        real_heading_rh.next_to(apparent_heading_rh, DOWN, buff=1.5)
        real_heading_rh.fix_in_frame()
        underline_real_rh = Underline(real_heading_rh, buff=0.08)
        underline_real_rh.fix_in_frame()
        reactive_heading_rh = Tex(
            r"\text{Reactive Power } Q",
            font_size=36,
            color=WHITE,
            t2c={"Q": BLUE_B},
        )
        reactive_heading_rh.next_to(real_heading_rh, DOWN, buff=1.5)
        reactive_heading_rh.fix_in_frame()
        underline_reactive_rh = Underline(reactive_heading_rh, buff=0.08)
        underline_reactive_rh.fix_in_frame()
        self.wait(6)  # ⏱️ t = 2:46.00
        self.play(
            DrawBorderThenFill(apparent_heading_rh), ShowCreation(underline_apparent_rh),
            run_time=1.0,
        )  # ⏱️ t = 2:52.00


        self.wait(0.5)  # ⏱️ t = 2:53.00

        # --- 27. Below Apparent: S = I_RMS V_RMS, then = I_RMS^2 Z aligned ---
        eq_S_IV = Tex(
            r"S = I_\text{RMS} V_\text{RMS}",
            font_size=32,
            color=WHITE,
            t2c={"S": GOLD, "I": RED_A, "V": TEAL},
        )
        eq_S_IV.next_to(underline_apparent_rh, DOWN, buff=0.22)
        eq_S_IV.fix_in_frame()
        eq_S_IV[5].set_color(WHITE)
        eq_S_IV[9].set_color(WHITE)
        self.play(FadeIn(eq_S_IV), run_time=1)  # ⏱️ t = 2:53.50
        eq_S_I2Z = Tex(
            r"= I_\text{RMS}^2 Z",
            font_size=32,
            color=WHITE,
            t2c={"I": RED_A, "Z": GOLD},
        )
        eq_S_I2Z.next_to(eq_S_IV, DOWN, buff=0.15)
        align_by_tex(eq_S_I2Z, eq_S_IV, "=")
        eq_S_I2Z.fix_in_frame()
        self.wait(0.5)  # ⏱️ t = 2:54.50
        self.play(FadeIn(eq_S_I2Z), run_time=1)  # ⏱️ t = 2:55.00
        self.wait(2)  # ⏱️ t = 2:56.00
        self.play(
            DrawBorderThenFill(real_heading_rh), ShowCreation(underline_real_rh),
            run_time=1.0,
        )  # ⏱️ t = 2:58.00


        # --- 28. Below Real: P = I_RMS V_RMS cos(φ); FlashAround V_RMS; then = I_RMS (I_RMS Z), FlashAround cos(φ), write R/Z next to I_RMS Z; transform line to = I_RMS^2 R ---
        eq_P_IVcos = Tex(
            r"P = I_\text{RMS} V_\text{RMS} \cos(\phi)",
            font_size=32,
            color=WHITE,
            t2c={"P": PURPLE_A, "I": RED_A, "V": TEAL, r"\phi": BLUE_B},
        )
        eq_P_IVcos.next_to(underline_real_rh, DOWN, buff=0.22)
        eq_P_IVcos.fix_in_frame()
        self.play(FadeIn(eq_P_IVcos), run_time=1)  # ⏱️ t = 2:59.00
        part_V_RMS = eq_P_IVcos.get_part_by_tex("V_\\text{RMS}")
        if part_V_RMS is None:
            part_V_RMS = eq_P_IVcos.get_part_by_tex("V_")
        # self.play(FlashAround(part_V_RMS, color=YELLOW, buff=0.05, run_time=1))
        eq_P_line2 = Tex(
            r"= I_\text{RMS} (I_\text{RMS} Z)",
            font_size=32,
            color=WHITE,
            t2c={"I": RED_A, "Z": GOLD},
        )
        eq_P_line2.next_to(eq_P_IVcos, DOWN, buff=0.25)
        align_by_tex(eq_P_line2, eq_P_IVcos, "=")
        eq_P_line2.fix_in_frame()
        self.wait(1)  # ⏱️ t = 3:00.00
        self.play(FadeIn(eq_P_line2), run_time=1)  # ⏱️ t = 3:01.00
        part_cos_phi_P = eq_P_IVcos.get_part_by_tex(r"\cos(\phi)")
        # self.play(FlashAround(part_cos_phi_P, color=YELLOW, buff=0.05, run_time=0.7))
        frac_R_Z = Tex(r"\frac{R}{Z}", font_size=32, color=WHITE, t2c={"R": PURPLE_A, "Z": GOLD})
        frac_R_Z.next_to(eq_P_line2, RIGHT, buff=0.12)
        frac_R_Z.fix_in_frame()
        self.wait(2)  # ⏱️ t = 3:02.00
        self.play(FadeIn(frac_R_Z), run_time=1)  # ⏱️ t = 3:04.00
        self.wait(2)  # ⏱️ t = 3:05.00
        self.play(FlashAround(label_R_p4))  # ⏱️ t = 3:07.00
        self.play(FlashAround(label_Z_p4))  # ⏱️ t = 3:08.00
        self.wait(3)  # ⏱️ t = 3:09.00
        eq_P_final = Tex(
            r"= I_\text{RMS}^2 R",
            font_size=32,
            color=WHITE,
            t2c={"I": RED_A, "R": PURPLE_A},
        )
        eq_P_final[3].set_color(WHITE)
        eq_P_final.move_to(eq_P_line2.get_center())
        align_by_tex(eq_P_final, eq_P_IVcos, "=")
        eq_P_final.fix_in_frame()
        self.play(
            FadeOut(eq_P_line2), FadeOut(frac_R_Z),
            FadeIn(eq_P_final),
            run_time=1.5,
        )  # ⏱️ t = 3:12.00
        self.wait(3)  # ⏱️ t = 3:13.50
        self.play(
            FadeIn(reactive_heading_rh), ShowCreation(underline_reactive_rh),
            run_time=1.0,
        )  # ⏱️ t = 3:16.50

        # --- 29. Below Reactive: Q = I_RMS V_RMS sin(φ); then = I_RMS (I_RMS Z) X/Z aligned; transform to = I_RMS^2 X ---
        eq_Q_IVsin = Tex(
            r"Q = I_\text{RMS} V_\text{RMS} \sin(\phi)",
            font_size=32,
            color=WHITE,
            t2c={"Q": BLUE_B, "I": RED_A, "V": TEAL, r"\phi": BLUE_B},
        )
        eq_Q_IVsin.next_to(underline_reactive_rh, DOWN, buff=0.22)
        eq_Q_IVsin.fix_in_frame()
        self.play(FadeIn(eq_Q_IVsin), run_time=1)  # ⏱️ t = 3:17.50
        self.wait(0.5)  # ⏱️ t = 3:18.50


        eq_Q_line2 = Tex(
            r"= I_\text{RMS} (I_\text{RMS} Z) \frac{X}{Z}",
            font_size=32,
            color=WHITE,
            t2c={"I": RED_A, "Z": GOLD, "X": BLUE_B},
        )
        eq_Q_line2.next_to(eq_Q_IVsin, DOWN, buff=0.15)
        align_by_tex(eq_Q_line2, eq_Q_IVsin, "=")
        eq_Q_line2.fix_in_frame()
        self.play(FadeIn(eq_Q_line2), run_time=1)  # ⏱️ t = 3:19.00
        self.wait(1)  # ⏱️ t = 3:20.00
        eq_Q_final = Tex(
            r"= I_\text{RMS}^2 X",
            font_size=32,
            color=WHITE,
            t2c={"I": RED_A, "X": BLUE_B},
        )
        eq_Q_final.move_to(eq_Q_line2.get_center())
        align_by_tex(eq_Q_final, eq_Q_IVsin, "=")
        eq_Q_final.fix_in_frame()
        self.play(Transform(eq_Q_line2, eq_Q_final), run_time=1)  # ⏱️ t = 3:21.00
        self.wait(5)  # ⏱️ t = 3:22.00

        # --- 30. Fade out entire right side (Ohm + headings + eqs); fade back in power phasor diagram and eqs ---
        right_side_derivation = VGroup(
            eq_ohms, rect_ohms, ohms_law_text,
            apparent_heading_rh, underline_apparent_rh, eq_S_IV, eq_S_I2Z,
            real_heading_rh, underline_real_rh, eq_P_IVcos, eq_P_final,
            reactive_heading_rh, underline_reactive_rh, eq_Q_IVsin, eq_Q_line2,
        )
        self.play(FadeOut(right_side_derivation), run_time=1)  # ⏱️ t = 3:27.00
        self.play(FadeIn(right_side_group), run_time=1.0)  # ⏱️ t = 3:28.00
        self.wait(1.0)  # ⏱️ t = 3:29.00

        # --- 31. Transform S, Q, P labels on power phasor to S = I_RMS^2 Z, Q = I_RMS^2 X, P = I_RMS^2 R ---
        label_S_new = Tex(r"S = I_\text{RMS}^2 Z", font_size=32,t2c = {"S":GOLD,"I":RED_A,"Z":GOLD})
        label_S_new.move_to(label_S_p4.get_center()).shift(0.4 * LEFT + 0.05 * DOWN)
        label_S_new[6].set_color(WHITE)
        label_S_new.fix_in_frame()
        label_P_new = Tex(r"P = I_\text{RMS}^2 R", font_size=32,t2c = {"P":PURPLE_A,"I":RED_A,"R":PURPLE_A})
        label_P_new.move_to(label_P_p4.get_center())
        label_P_new[4].set_color(WHITE)
        label_P_new.fix_in_frame()
        label_Q_new = Tex(r"Q = I_\text{RMS}^2 X", font_size=32,t2c = {"Q":BLUE_B,"I":RED_A,"X":BLUE_B})
        label_Q_new.move_to(label_Q_p4.get_center()).shift(0.7 * RIGHT)
        label_Q_new.fix_in_frame()
        self.play(
            Transform(label_S_p4, label_S_new),
            Transform(label_P_p4, label_P_new),
            Transform(label_Q_p4, label_Q_new),
            run_time=1.5,
        )  # ⏱️ t = 3:30.00
        self.wait(2)  # ⏱️ t = 3:31.50

        # --- 32. Huge SurroundingRectangle around left phasor; fade in × I_RMS^2, then =, then SurroundingRectangle around right phasor ---
        left_phasor_group = VGroup(
            imp_phasor_axes, imp_re_label, imp_im_label,
            arrow_Z_p4, arrow_R_p4, arrow_X_p4,
            label_Z_p4, label_R_p4, label_X_p4,
            phi_arc_p4, phi_label_p4,
        )
        rect_left_phasor = SurroundingRectangle(left_phasor_group, color=YELLOW, buff=0.3)
        rect_left_phasor.fix_in_frame()
        self.play(ShowCreation(rect_left_phasor), run_time=1.5)  # ⏱️ t = 3:33.50
        times_I2 = Tex(r"\times I_\text{RMS}^2", font_size=36, color=WHITE, t2c={"I": RED_A})
        times_I2.next_to(rect_left_phasor, RIGHT, buff=0.25)
        times_I2.fix_in_frame()
        eq_sign = Tex(r"=", font_size=48, color=WHITE)
        eq_sign.next_to(times_I2, RIGHT, buff=0.25)
        eq_sign.fix_in_frame()
        right_phasor_group = VGroup(
            power_phasor_axes, power_re_label, power_im_label,
            arrow_S_p4, arrow_P_p4, arrow_Q_p4,
            label_S_p4, label_P_p4,
            phi_arc_power, phi_label_power,
        )
        rect_right_phasor = SurroundingRectangle(right_phasor_group, color=YELLOW, buff=0.3)
        rect_right_phasor.fix_in_frame()
        label_S_short = Tex(r"S", font_size=38).set_color(GOLD).move_to(label_S_p4.get_center()).shift(0.45*RIGHT).fix_in_frame()
        label_P_short = Tex(r"P", font_size=38).set_color(PURPLE_A).move_to(label_P_p4.get_center()).fix_in_frame()
        label_Q_short = Tex(r"Q", font_size=38).set_color(BLUE_B).move_to(label_Q_p4.get_center()).shift(0.65*LEFT).fix_in_frame()
        self.play(
            ShowCreation(rect_right_phasor),
            Transform(label_S_p4, label_S_short),
            Transform(label_P_p4, label_P_short),
            Transform(label_Q_p4, label_Q_short),
            run_time=1.5,
        )  # ⏱️ t = 3:35.00
        self.wait(0.5)  # ⏱️ t = 3:36.50
        self.play(FadeIn(times_I2), run_time=1)  # ⏱️ t = 3:37.00
        self.play(FadeIn(eq_sign), run_time=1)  # ⏱️ t = 3:38.00

        self.wait(6.0)  # ⏱️ t = 3:39.00

        # --- 33. Fade out left side (impedance diagram, heading, equations, both rectangles, × I_RMS^2, =); keep right phasor ---
        left_side_out = VGroup(
            imp_phasor_axes, imp_re_label, imp_im_label,
            arrow_Z_p4, arrow_R_p4, arrow_X_p4,
            label_Z_p4, label_R_p4, label_X_p4,
            phi_arc_p4, phi_label_p4,
            imp_triangle_title, imp_triangle_underline,
            eq_z_sq, eq_z_r_jx,
            rect_left_phasor, rect_right_phasor,
            times_I2, eq_sign,
        )
        self.play(FadeOut(left_side_out), run_time=1.5)  # ⏱️ t = 3:45.00
        # self.wait(0.5)

        # --- 34. Vertical line through centre of screen ---
        vert_line = Line(
            np.array([0, FRAME_Y_RADIUS, 0]),
            np.array([0, -FRAME_Y_RADIUS, 0]),
            stroke_width=2,
            stroke_color=WHITE,
        )
        vert_line.fix_in_frame()
        self.play(ShowCreation(vert_line), run_time=1)  # ⏱️ t = 3:46.50
        # self.wait(0.3)

        # --- 35. Left side: "Summary" (large) with underline ---
        summary_title = TexText("Summary", font_size=52, color=WHITE)
        summary_title.move_to(np.array([-3.5, 3, 0]))
        summary_title.fix_in_frame()
        summary_underline = Underline(summary_title, buff=0.1)
        summary_underline.fix_in_frame()
        self.play(DrawBorderThenFill(summary_title),ShowCreation(summary_underline), run_time=1.5)  # ⏱️ t = 3:47.50
        self.wait(0.5)  # ⏱️ t = 3:49.00

        # --- 36. 1. Instantaneous power P(t) = I(t) V(t) ---
        bullet1_p4 = Tex(
            r"1. \text{ Instantaneous power } P(t) = I(t) V(t)",
            font_size=32,
            color=WHITE,
            t2c={"P": GREEN, "I": RED_A, "V": TEAL},
        )
        bullet1_p4.next_to(summary_underline, DOWN, buff=0.35).shift(0.5*LEFT)
        bullet1_p4.fix_in_frame()
        bullet1_p4[2].set_color(WHITE)
        self.play(DrawBorderThenFill(bullet1_p4), run_time=2)  # ⏱️ t = 3:49.50
        self.wait(3.5)  # ⏱️ t = 3:51.50
        self.play(FlashAround(bullet1_p4[27]),FlashAround(bullet1_p4[31]),run_time=1.5)  # ⏱️ t = 3:55.00
        self.wait(2)  # ⏱️ t = 3:56.50
        self.play(FlashAround(bullet1_p4[22]),run_time=1.5)  # ⏱️ t = 3:58.50
        self.wait(3)  # ⏱️ t = 4:00.00

        # --- 37. 2. Average power ⟨P(t)⟩ = I_RMS V_RMS cos(φ); then pause ---
        bullet2_p4 = Tex(
            r"2. \text{ Average power } \langle P(t) \rangle",
            font_size=32,
            color=WHITE,
            t2c={"P": GREEN, "I": RED_A, "V": TEAL, r"\phi": BLUE_B},
        )
        bullet2_p4.next_to(bullet1_p4, DOWN, buff=0.25).align_to(bullet1_p4,LEFT)

        # align_by_tex(bullet2_p4, bullet1_p4, "=")
        bullet2_p4.fix_in_frame()
        self.play(DrawBorderThenFill(bullet2_p4), run_time=2)  # ⏱️ t = 4:03.00
        self.wait(7)  # ⏱️ t = 4:05.00
        bullet2_p4_2 = Tex(
            r"= I_\text{RMS} V_\text{RMS} \cos(\phi)",
            font_size=32,
            color=WHITE,
            t2c={"P": GREEN, "I": RED_A, "V": TEAL, r"\phi": BLUE_B},
        ).next_to(bullet2_p4,RIGHT)
        self.play(FadeIn(bullet2_p4_2),run_time=1.5)  # ⏱️ t = 4:12.00
        # --- 38. = Real Power P (below, = aligned) ---
        bullet2_eq = Tex(
            r"= \text{Real Power } P",
            font_size=32,
            color=WHITE,
            t2c={"P": PURPLE_A},
        )
        bullet2_eq[5].set_color(WHITE)
        bullet2_eq.next_to(bullet2_p4, DOWN, buff=0.18)
        align_by_tex(bullet2_eq, bullet2_p4_2, "=")
        bullet2_eq.fix_in_frame()
        self.wait(3)  # ⏱️ t = 4:13.50
        self.play(FadeIn(bullet2_eq), run_time=1.5)  # ⏱️ t = 4:16.50
        self.wait(10.5)  # ⏱️ t = 4:18.00

        # --- 39. 3. Reactive Power Q = I_RMS V_RMS sin(φ), = aligned ---
        bullet3_p4 = Tex(
            r"3. \text{ Reactive Power } Q = I_\text{RMS} V_\text{RMS} \sin(\phi)",
            font_size=32,
            color=WHITE,
            t2c={"Q": BLUE_B, "I": RED_A, "V": TEAL, r"\phi": BLUE_B},
        )
        bullet3_p4.next_to(bullet2_eq, DOWN, buff=0.28).align_to(bullet1_p4,LEFT)
        # align_by_tex(bullet3_p4, bullet1_p4, "=")
        bullet3_p4.fix_in_frame()
        self.play(DrawBorderThenFill(bullet3_p4), run_time=2)  # ⏱️ t = 4:28.50
        self.wait(5)  # ⏱️ t = 4:30.50

        # --- 40. 4. Apparent Power S = I_RMS V_RMS, = aligned ---
        bullet4_p4 = Tex(
            r"4. \text{ Apparent Power } S = I_\text{RMS} V_\text{RMS}",
            font_size=32,
            color=WHITE,
            t2c={"S": GOLD, "I": RED_A, "V": TEAL},
        )
        bullet4_p4[20].set_color(WHITE)
        bullet4_p4[24].set_color(WHITE)
        bullet4_p4.next_to(bullet3_p4, DOWN, buff=0.25).align_to(bullet1_p4,LEFT)
        # align_by_tex(bullet4_p4, bullet1_p4, "=")
        bullet4_p4.fix_in_frame()
        self.play(DrawBorderThenFill(bullet4_p4), run_time=2)  # ⏱️ t = 4:35.50
        self.wait(1.0)  # ⏱️ t = 4:37.50

        # --- 41. Below 4.: "5. Power Triangle = I_RMS^2 × Impedance Triangle"; longer pause ---
        self.wait(5)  # ⏱️ t = 4:38.50
        bullet5_p4 = Tex(
            r"5. \text{ Power Triangle } = I_\text{RMS}^2 \times \text{ Impedance Triangle}",
            font_size=32,
            color=WHITE,
            t2c={"I": RED_A},
        )
        bullet5_p4[22].set_color(WHITE)
        bullet5_p4.next_to(bullet4_p4, DOWN, buff=0.28).align_to(bullet1_p4,LEFT)
        # align_by_tex(bullet5_p4, bullet1_p4, "=")
        bullet5_p4.fix_in_frame()
        self.play(DrawBorderThenFill(bullet5_p4), run_time=2)  # ⏱️ t = 4:43.50
        # self.wait(1)
        self.play(FlashAround(eq_S2_P2_Q2),run_time=2)  # ⏱️ t = 4:45.50
        self.wait(3.5)  # ⏱️ t = 4:47.50
        self.play(FlashAround(phi_label_power),run_time=2)  # ⏱️ t = 4:51.00
        # --- 42. FlashAround each label; copy it, transform copy to equation and move to below bullet 5 (one after the other); labels S,P,Q stay on phasor ---
        # self.play(FlashAround(label_S_p4, color=YELLOW, buff=0.06, run_time=0.8))
        copy_S = label_S_p4.copy()
        self.add(copy_S)
        eq_S_below = Tex(r"S = I_\text{RMS}^2 Z", font_size=32, t2c={"S": GOLD, "I": RED_A, "Z": GOLD})
        eq_S_below.next_to(bullet5_p4, DOWN, buff=0.3).shift(0.3*LEFT)
        # align_by_tex(eq_S_below, bullet1_p4, "=")
        eq_S_below.fix_in_frame()
        eq_S_below[6].set_color(WHITE)

        # self.play(FlashAround(label_P_p4, color=YELLOW, buff=0.06, run_time=0.8))
        copy_P = label_P_p4.copy()
        self.add(copy_P)
        eq_P_below = Tex(r"P = I_\text{RMS}^2 R", font_size=32, t2c={"P": PURPLE_A, "I": RED_A, "R": PURPLE_A})
        eq_P_below.next_to(eq_S_below, DOWN, buff=0.15)
        eq_P_below[4].set_color(WHITE)
        align_by_tex(eq_P_below, eq_S_below, "=")
        eq_P_below.fix_in_frame()
        # self.play(FlashAround(label_Q_p4, color=YELLOW, buff=0.06, run_time=0.8))
        copy_Q = label_Q_p4.copy()
        self.add(copy_Q)
        eq_Q_below = Tex(r"Q = I_\text{RMS}^2 X", font_size=32, t2c={"Q": BLUE_B, "I": RED_A, "X": BLUE_B})
        eq_Q_below.next_to(eq_P_below, DOWN, buff=0.15)
        align_by_tex(eq_Q_below, eq_S_below, "=")
        eq_Q_below.fix_in_frame()
        self.wait(10.5)  # ⏱️ t = 4:53.00
        self.play(ReplacementTransform(copy_P, eq_P_below), run_time=1.5)  # ⏱️ t = 5:05.00

        self.play(ReplacementTransform(copy_Q, eq_Q_below), run_time=1.5)  # ⏱️ t = 5:07.00
        self.wait(0.5)  # ⏱️ t = 5:06.50

        self.play(ReplacementTransform(copy_S, eq_S_below), run_time=1.5)  # ⏱️ t = 5:03.50

        self.wait(9)  # ⏱️ t = 5:08.50

        # --- 43. "Next Lecture" with Underline; "Resonance" below ---
        next_lecture_title = TexText("Next Lecture", font_size=44, color=WHITE)
        next_lecture_title.next_to(eq_Q_below, DOWN, buff=0.3)
        # next_lecture_title.align_to(summary_title, LEFT)
        next_lecture_title.fix_in_frame()
        next_lecture_underline = Underline(next_lecture_title, buff=0.08)
        next_lecture_underline.fix_in_frame()
        self.play(DrawBorderThenFill(next_lecture_title), ShowCreation(next_lecture_underline), run_time=1.5)  # ⏱️ t = 5:17.50
        resonance_text = TexText("Resonance", font_size=40, color=WHITE)
        resonance_text.next_to(next_lecture_underline, DOWN, buff=0.2)
        # resonance_text.align_to(next_lecture_title, LEFT)
        resonance_text.fix_in_frame()
        self.wait(13.5)  # ⏱️ t = 5:19.00
        self.play(DrawBorderThenFill(resonance_text), run_time=2)  # ⏱️ t = 5:32.50
        self.wait(4.5)  # ⏱️ t = 5:34.50

        # --- 44. Fade out everything ---
        power4_finale = VGroup(
            vert_line,
            summary_title, summary_underline,
            bullet1_p4, bullet2_p4,bullet2_p4_2, bullet2_eq, bullet3_p4, bullet4_p4, bullet5_p4,
            eq_S_below, eq_P_below, eq_Q_below,
            label_S_p4, label_P_p4, label_Q_p4,
            power_phasor_axes, power_re_label, power_im_label,
            arrow_S_p4, arrow_P_p4, arrow_Q_p4,
            phi_arc_power, phi_label_power,
            eq_S2_P2_Q2, eq_S_P_jQ, power_triangle_title,power_triangle_underline,
            next_lecture_title, next_lecture_underline, resonance_text,
        )
        self.play(FadeOut(power4_finale), run_time=1.0)  # ⏱️ t = 5:39.00
        self.wait(0.5)  # ⏱️ t = 5:40.00

        