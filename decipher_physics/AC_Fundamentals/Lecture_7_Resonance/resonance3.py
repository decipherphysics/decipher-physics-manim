"""Resonance lecture (Ch. 7): Summary scene — title, RLC circuit, key equations, |I| vs ω graph, bandwidth, Q factor."""
from manimlib import *
import numpy as np
from manimlib.mobject.mobject_update_utils import always_redraw


def align_by_tex(mob, reference_mob, tex_substring="="):
    """Shift mob so its part matching tex_substring aligns with that in reference_mob."""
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
    """Apply DrawBorderThenFill to each VMobject leaf in a Group/VGroup."""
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


def build_rlc_circuit(circuit_center):
    """Build series RLC circuit diagram (same as Resonance1/2). Returns a Group."""
    PI = np.pi
    wire_length_rlc = 4.2
    wire_spacing_rlc = 2.5
    wire_y_top_rlc = circuit_center[1] + wire_spacing_rlc / 2
    wire_y_bottom_rlc = circuit_center[1] - wire_spacing_rlc / 2
    wire_x_left_rlc = circuit_center[0] - wire_length_rlc / 2
    wire_x_right_rlc = circuit_center[0] + wire_length_rlc / 2
    ac_pos_rlc = np.array([wire_x_left_rlc, circuit_center[1], 0])
    resistor_pos_rlc = np.array([wire_x_right_rlc, circuit_center[1], 0])
    ac_radius_rlc = 0.35
    res_w_rlc = 0.35
    res_h_rlc = 0.7
    ac_circle_rlc = Circle(
        radius=ac_radius_rlc,
        stroke_color=WHITE,
        stroke_width=3,
        fill_opacity=0,
    ).move_to(ac_pos_rlc)
    wave_pts_rlc = []
    for i in range(40):
        t = i / 39
        wave_pts_rlc.append([
            (t - 0.5) * ac_radius_rlc * 1.6,
            0.5 * ac_radius_rlc * np.sin(2 * PI * t),
            0,
        ])
    ac_wave_rlc = VMobject().set_points_as_corners(wave_pts_rlc).set_stroke(
        color=TEAL, width=3
    ).move_to(ac_pos_rlc)
    ac_source_rlc = VGroup(ac_circle_rlc, ac_wave_rlc)
    for m in ac_source_rlc:
        m.fix_in_frame()
    right_conn_top_rlc = Line(
        np.array([wire_x_right_rlc, wire_y_top_rlc, 0]),
        np.array([wire_x_right_rlc, resistor_pos_rlc[1] + res_h_rlc / 2, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    right_conn_bot_rlc = Line(
        np.array([wire_x_right_rlc, resistor_pos_rlc[1] - res_h_rlc / 2, 0]),
        np.array([wire_x_right_rlc, wire_y_bottom_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    left_conn_top_rlc = Line(
        np.array([wire_x_left_rlc, wire_y_top_rlc, 0]),
        np.array([wire_x_left_rlc, ac_pos_rlc[1] + ac_radius_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    left_conn_bot_rlc = Line(
        np.array([wire_x_left_rlc, ac_pos_rlc[1] - ac_radius_rlc, 0]),
        np.array([wire_x_left_rlc, wire_y_bottom_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    resistor_rlc = VGroup(
        Line(np.array([-res_w_rlc / 2, -res_h_rlc / 2, 0]), np.array([res_w_rlc / 2, -res_h_rlc / 2, 0]), stroke_color=WHITE, stroke_width=2),
        Line(np.array([-res_w_rlc / 2, res_h_rlc / 2, 0]), np.array([res_w_rlc / 2, res_h_rlc / 2, 0]), stroke_color=WHITE, stroke_width=2),
        Line(np.array([-res_w_rlc / 2, -res_h_rlc / 2, 0]), np.array([-res_w_rlc / 2, res_h_rlc / 2, 0]), stroke_color=WHITE, stroke_width=2),
        Line(np.array([res_w_rlc / 2, -res_h_rlc / 2, 0]), np.array([res_w_rlc / 2, res_h_rlc / 2, 0]), stroke_color=WHITE, stroke_width=2),
    )
    resistor_rlc.move_to(resistor_pos_rlc)
    cap_center_x_rlc = circuit_center[0]
    ind_center_x_rlc = circuit_center[0]
    cap_gap_rlc = 0.28
    ind_gap_rlc = 0.85
    plate_h_rlc = 0.45
    top_wire_left_rlc = Line(
        np.array([wire_x_left_rlc, wire_y_top_rlc, 0]),
        np.array([cap_center_x_rlc - cap_gap_rlc / 2, wire_y_top_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    top_wire_right_rlc = Line(
        np.array([cap_center_x_rlc + cap_gap_rlc / 2, wire_y_top_rlc, 0]),
        np.array([wire_x_right_rlc, wire_y_top_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    cap_line1_rlc = Line(
        np.array([cap_center_x_rlc - cap_gap_rlc / 2, wire_y_top_rlc - plate_h_rlc / 2, 0]),
        np.array([cap_center_x_rlc - cap_gap_rlc / 2, wire_y_top_rlc + plate_h_rlc / 2, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    cap_line2_rlc = Line(
        np.array([cap_center_x_rlc + cap_gap_rlc / 2, wire_y_top_rlc - plate_h_rlc / 2, 0]),
        np.array([cap_center_x_rlc + cap_gap_rlc / 2, wire_y_top_rlc + plate_h_rlc / 2, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    capacitor_rlc = VGroup(cap_line1_rlc, cap_line2_rlc)
    ind_r_rlc = ind_gap_rlc / 6
    bottom_wire_left_rlc = Line(
        np.array([wire_x_left_rlc, wire_y_bottom_rlc, 0]),
        np.array([ind_center_x_rlc - ind_gap_rlc / 2, wire_y_bottom_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    bottom_wire_right_rlc = Line(
        np.array([ind_center_x_rlc + ind_gap_rlc / 2, wire_y_bottom_rlc, 0]),
        np.array([wire_x_right_rlc, wire_y_bottom_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    arc_cents_rlc = [
        np.array([ind_center_x_rlc - ind_gap_rlc / 2 + ind_r_rlc, wire_y_bottom_rlc, 0]),
        np.array([ind_center_x_rlc, wire_y_bottom_rlc, 0]),
        np.array([ind_center_x_rlc + ind_gap_rlc / 2 - ind_r_rlc, wire_y_bottom_rlc, 0]),
    ]
    arcs_rlc = [
        Arc(start_angle=0, angle=PI, radius=ind_r_rlc, n_components=12, arc_center=ac).set_stroke(WHITE, width=3)
        for ac in arc_cents_rlc
    ]
    inductor_rlc = Group(*arcs_rlc)
    for mob in [
        top_wire_left_rlc, top_wire_right_rlc, cap_line1_rlc, cap_line2_rlc,
        bottom_wire_left_rlc, bottom_wire_right_rlc,
        right_conn_top_rlc, right_conn_bot_rlc,
        left_conn_top_rlc, left_conn_bot_rlc,
        resistor_rlc,
    ] + arcs_rlc:
        mob.fix_in_frame()
    return Group(
        ac_source_rlc,
        left_conn_top_rlc, left_conn_bot_rlc,
        top_wire_left_rlc, top_wire_right_rlc,
        capacitor_rlc,
        right_conn_top_rlc, right_conn_bot_rlc,
        resistor_rlc,
        bottom_wire_left_rlc, bottom_wire_right_rlc,
        inductor_rlc,
    )


class Resonance3(Scene):
    """Summary: title, RLC circuit, bullet points, enlarged |I| vs ω graph with bandwidth measure, Q factor, then fade out."""

    def construct(self):
        PI = np.pi
        omega_min_2 = 0.5
        omega_max_2 = 7.5
        R_init, R_min, R_max = 0.3, 0.15, 0.8
        C_init, C_min, C_max = 1.0 / (4 * PI ** 2), 0.01, 0.05
        L_init, L_min, L_max = 1.0, 0.5, 2.0

        R_tracker = ValueTracker(R_init)
        C_tracker = ValueTracker(C_init)
        L_tracker = ValueTracker(L_init)

        def get_Z_mag(omega, R, L, C):
            if omega < 0.05:
                return 1e6
            X = omega * L - 1.0 / (omega * C)
            return np.sqrt(R ** 2 + X ** 2)

        def get_omega_0_val():
            L = L_tracker.get_value()
            C = C_tracker.get_value()
            if L <= 0 or C <= 0:
                return omega_min_2
            return 1.0 / np.sqrt(L * C)

        # --- 1. Summary title (underlined) at top left ---
        summary_heading = TexText("Summary", font_size=36, color=YELLOW)
        summary_heading.move_to(np.array([-5.5, 3.25, 0]))
        summary_heading.fix_in_frame()
        summary_ul = Underline(summary_heading)
        summary_ul.fix_in_frame()
        self.play(FadeIn(summary_heading), ShowCreation(summary_ul), run_time=0.6)
        self.wait(0.3)

        # --- 2. RLC circuit in upper right ---
        circuit_center = np.array([3.2, 1.5, 0])
        rlc_circuit = build_rlc_circuit(circuit_center)
        self.play(DrawBorderThenFillVGroup(rlc_circuit), run_time=1.0)
        self.wait(0.3)

        # --- 3. Bullet 1: Resonance when X_L = X_C ---
        bullet1 = TexText(
            r"1. Resonance achieved when $X_L = X_C$.",
            font_size=28,
            color=WHITE,
        )
        bullet1.next_to(summary_ul, DOWN, buff=0.25)
        bullet1.align_to(summary_heading, LEFT)
        bullet1.fix_in_frame()
        self.play(FadeIn(bullet1), run_time=0.5)
        self.wait(0.2)

        # --- 4. Bullet 2: Resonant frequency ---
        bullet2 = Tex(
            r"2. Resonant frequency \quad \omega_0 = \frac{1}{\sqrt{LC}}",
            font_size=28,
            color=WHITE,
            t2c={"L": YELLOW, "C": RED},
        )
        bullet2.next_to(bullet1, DOWN, buff=0.2)
        bullet2.align_to(summary_heading, LEFT)
        bullet2.fix_in_frame()
        self.play(FadeIn(bullet2), run_time=0.5)
        self.wait(0.3)

        # --- 5. Enlarged |I| vs ω graph (same as latter part of Resonance2) ---
        graph_width_I = 4.0
        graph_height_I = 2.6
        scale_I = 1.75
        graph_center_I_big = np.array([2.5, -1, 0])
        tick_height_2 = 0.08

        axes_I2 = Axes(
            x_range=[0, omega_max_2, 1],
            y_range=[0, 7, 1],
            width=graph_width_I * scale_I,
            height=graph_height_I * scale_I,
            axis_config={
                "color": WHITE,
                "stroke_width": 2,
                "include_tip": True,
                "include_ticks": False,
                "include_numbers": False,
            },
        )
        axes_I2.move_to(graph_center_I_big)
        axes_I2.fix_in_frame()
        omega_axis_label2 = Tex(r"\omega", font_size=36, color=WHITE).next_to(
            axes_I2.x_axis.get_end(), DOWN, buff=0.2
        )
        omega_axis_label2.fix_in_frame()
        I_mag_label2 = Tex(r"|I|", font_size=36, color=WHITE, t2c={"I": RED_A}).next_to(
            axes_I2.y_axis.get_end(), LEFT, buff=0.1
        )
        I_mag_label2.fix_in_frame()

        def get_resonance_curve_I():
            R = R_tracker.get_value()
            L = L_tracker.get_value()
            C = C_tracker.get_value()
            def I_mag(omega):
                if omega < 0.05:
                    return 0.0
                return 1.0 / get_Z_mag(omega, R, L, C)
            return axes_I2.get_graph(
                I_mag,
                x_range=[omega_min_2, omega_max_2, 0.08],
                color=RED_A,
                stroke_width=4,
            ).fix_in_frame()

        def get_tick_I():
            om0 = get_omega_0_val()
            om0 = np.clip(om0, omega_min_2, omega_max_2)
            return Line(
                axes_I2.coords_to_point(om0, 0),
                axes_I2.coords_to_point(om0, -tick_height_2),
                stroke_color=WHITE,
                stroke_width=2,
            ).fix_in_frame()

        resonance_curve2 = always_redraw(get_resonance_curve_I)
        tick_omega0_I = always_redraw(get_tick_I)
        omega_0_label_I2 = Tex(r"\omega_0", font_size=32, color=WHITE)
        omega_0_label_I2.fix_in_frame()

        def update_omega_0_label_I(mob):
            om0 = np.clip(get_omega_0_val(), omega_min_2, omega_max_2)
            pt = axes_I2.coords_to_point(om0, 0)
            mob.move_to(pt + (tick_height_2 + 0.2) * DOWN)
        omega_0_label_I2.add_updater(update_omega_0_label_I)
        update_omega_0_label_I(omega_0_label_I2)

        self.play(
            FadeIn(axes_I2),
            FadeIn(omega_axis_label2),
            FadeIn(I_mag_label2),
            run_time=0.8,
        )
        self.play(
            FadeIn(resonance_curve2),
            FadeIn(tick_omega0_I),
            FadeIn(omega_0_label_I2),
            run_time=0.8,
        )
        self.wait(0.3)

        # --- 6. Bullet 3: Bandwidth Δω ---
        bullet3 = Tex(r"3. Bandwidth \Delta \omega", font_size=28, color=WHITE)
        bullet3.next_to(bullet2, DOWN, buff=0.2)
        bullet3.align_to(summary_heading, LEFT)
        bullet3.fix_in_frame()
        self.play(FadeIn(bullet3), run_time=0.5)
        self.wait(0.2)

        # --- 7. Measure line, Δω label, and I_P/2 tick + label on graph (simultaneously) ---
        R = R_tracker.get_value()
        L = L_tracker.get_value()
        C = C_tracker.get_value()
        I_max = 1.0 / get_Z_mag(get_omega_0_val(), R, L, C)
        I_P2 = I_max / np.sqrt(2)

        def I_mag_at(omega):
            if omega < 0.05:
                return 0.0
            return 1.0 / get_Z_mag(omega, R, L, C)

        om_vals = np.linspace(omega_min_2, omega_max_2, 200)
        I_vals = np.array([I_mag_at(om) for om in om_vals])
        omega_0 = get_omega_0_val()
        omega_1, omega_2 = omega_min_2, omega_max_2
        for i in range(len(om_vals) - 1):
            if I_vals[i] <= I_P2 <= I_vals[i + 1] and om_vals[i] < omega_0:
                t = (I_P2 - I_vals[i]) / (I_vals[i + 1] - I_vals[i]) if I_vals[i + 1] != I_vals[i] else 0
                omega_1 = om_vals[i] + t * (om_vals[i + 1] - om_vals[i])
                break
        for i in range(len(om_vals) - 1):
            if I_vals[i] >= I_P2 >= I_vals[i + 1] and om_vals[i] >= omega_0:
                t = (I_vals[i] - I_P2) / (I_vals[i] - I_vals[i + 1]) if I_vals[i] != I_vals[i + 1] else 0
                omega_2 = om_vals[i] + t * (om_vals[i + 1] - om_vals[i])
                break
        if omega_1 <= omega_min_2 or omega_1 >= omega_0:
            omega_1 = max(omega_min_2, omega_0 - 0.5 * R / L)
        if omega_2 <= omega_0 or omega_2 >= omega_max_2:
            omega_2 = min(omega_max_2, omega_0 + 0.5 * R / L)

        pt1_I = axes_I2.coords_to_point(omega_1, I_P2)
        pt2_I = axes_I2.coords_to_point(omega_2, I_P2)
        measure_line = MeasureLine(pt1_I, pt2_I, stroke_color=YELLOW, stroke_width=3).set_color(YELLOW)
        measure_line.fix_in_frame()
        delta_omega_label = Tex(r"\Delta \omega", font_size=32, color=YELLOW)
        delta_omega_label.next_to(measure_line.get_center(), UP, buff=0.15).shift(0.3 * RIGHT)
        delta_omega_label.fix_in_frame()

        tick_I_P2_len = 0.12
        pt_I_P2 = axes_I2.coords_to_point(0, I_P2)
        tick_I_P2 = Line(
            pt_I_P2,
            pt_I_P2 - tick_I_P2_len * RIGHT,
            stroke_color=YELLOW,
            stroke_width=2,
        )
        tick_I_P2.fix_in_frame()
        label_I_P2_eq = Tex(
            r"I_{P/2} = \frac{I_{\mathrm{RMS}}}{\sqrt{2}}",
            font_size=26,
            color=YELLOW,
            t2c={"I": RED_A, "P": GREEN},
        )
        label_I_P2_eq.next_to(tick_I_P2, LEFT, buff=0.12)
        label_I_P2_eq.fix_in_frame()

        self.play(
            ShowCreation(measure_line),
            FadeIn(delta_omega_label),
            ShowCreation(tick_I_P2),
            FadeIn(label_I_P2_eq),
            run_time=0.8,
        )
        self.wait(0.3)

        # --- 8. "= R/L" to the right of "3. Bandwidth Δω" ---
        eq_delta_RL = Tex(r"= \frac{R}{L}", font_size=28, color=WHITE, t2c={"R": GOLD, "L": YELLOW})
        eq_delta_RL.next_to(bullet3, RIGHT, buff=0.15)
        eq_delta_RL.fix_in_frame()
        self.play(FadeIn(eq_delta_RL), run_time=0.5)
        self.wait(1.0)

        # --- 9. Bullet 4: Quality factor Q ---
        bullet4 = Tex(
            r"4. Quality Factor \quad Q = \frac{\omega_0}{\Delta \omega} = \frac{1}{R}\sqrt{\frac{L}{C}}",
            font_size=26,
            color=WHITE,
            t2c={"R": GOLD, "L": YELLOW, "C": RED},
        )
        bullet4.next_to(bullet3, DOWN, buff=0.25)
        bullet4.align_to(summary_heading, LEFT)
        bullet4.fix_in_frame()
        self.play(FadeIn(bullet4), run_time=0.7)
        self.wait(3.0)

        # --- 10. Fade everything out ---
        all_mobs = list(self.mobjects)
        self.play(*(FadeOut(mob) for mob in all_mobs), run_time=1.2)
