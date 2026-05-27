"""Resonance lecture (Ch. 7): Intro scene — V,I vs t with superposed voltage and RLC current, Radio Dial (C) slider, Resonance title, RLC circuit, equations, lecture outline."""
from manimlib import *
import numpy as np
from manimlib.mobject.mobject_update_utils import always_redraw


def DrawBorderThenFillVGroup(mob, run_time=1.0, **kwargs):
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
    """Series RLC circuit diagram (same as Resonance1 / resonance3)."""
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
    ac_circle_rlc = Circle(radius=ac_radius_rlc, stroke_color=WHITE, stroke_width=3, fill_opacity=0).move_to(ac_pos_rlc)
    wave_pts_rlc = []
    for i in range(40):
        t = i / 39
        wave_pts_rlc.append([(t - 0.5) * ac_radius_rlc * 1.6, 0.5 * ac_radius_rlc * np.sin(2 * PI * t), 0])
    ac_wave_rlc = VMobject().set_points_as_corners(wave_pts_rlc).set_stroke(color=TEAL, width=3).move_to(ac_pos_rlc)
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
        right_conn_top_rlc, right_conn_bot_rlc, left_conn_top_rlc, left_conn_bot_rlc,
        resistor_rlc,
    ] + arcs_rlc:
        mob.fix_in_frame()
    return Group(
        ac_source_rlc, left_conn_top_rlc, left_conn_bot_rlc,
        top_wire_left_rlc, top_wire_right_rlc, capacitor_rlc,
        right_conn_top_rlc, right_conn_bot_rlc, resistor_rlc,
        bottom_wire_left_rlc, bottom_wire_right_rlc, inductor_rlc,
    )


class Resonance0(Scene):
    """Intro: V,I vs t with superposed voltage and RLC current; Radio Dial (C) slider; Resonance + RLC circuit; equations; lecture outline."""

    def construct(self):
        PI = np.pi
        # Same multi-frequency mix as Resonance1 radio section
        omega_0_res = 2 * PI
        freq_ratios = [0.3, 0.55, 1.0, 1.6, 2.3]
        V_amps = [1.0, 0.7, 1.0, 0.8, 0.5]
        omega_freqs = np.array([r * omega_0_res for r in freq_ratios])
        n_f = len(omega_freqs)
        t_vals = np.linspace(0, 2 * PI, 200)

        def V_super(t):
            return sum(V_amps[k] * np.sin(omega_freqs[k] * t) for k in range(n_f))
        super_vals = np.array([V_super(t) for t in t_vals])
        super_max = np.max(np.abs(super_vals))
        scale_super = 1.0 / super_max if super_max > 0.01 else 1.0
        def V_super_scaled(t):
            return V_super(t) * scale_super

        # Invisible RLC: R, L fixed; C from slider (capacitance = "Radio Dial")
        R_rlc = 0.3
        L_rlc = 1.0
        C_min = 0.01
        C_max = 0.05
        C_init = 1.0 / (omega_0_res ** 2)  # resonance at ω₀ = 2π
        C_tracker = ValueTracker(C_init)

        def Z_mag(omega, R, L, C):
            if omega < 0.05:
                return 1e6
            X = omega * L - 1.0 / (omega * C)
            return np.sqrt(R ** 2 + X ** 2)

        def phi_omega(omega, R, L, C):
            if omega < 0.05:
                return 0.0
            X = omega * L - 1.0 / (omega * C)
            return np.arctan(X / R)

        # --- V, I vs t axes: 1.5x larger, centered at [-3, 0, 0] ---
        graph_width_vi = 5.0 * 1.5
        graph_height_vi = 2.6 * 1.5
        graph_center_vi = np.array([-3.0, 0.0, 0])
        axes_vi = Axes(
            x_range=[0, 2 * PI, PI / 2],
            y_range=[-1.2, 1.2, 0.5],
            width=graph_width_vi,
            height=graph_height_vi,
            axis_config={
                "color": WHITE,
                "stroke_width": 2,
                "include_tip": True,
                "include_ticks": False,
                "include_numbers": False,
            },
        )
        axes_vi.move_to(graph_center_vi)
        axes_vi.fix_in_frame()
        t_label_vi = Tex("t", font_size=32, color=WHITE).next_to(axes_vi.x_axis.get_end(), DOWN, buff=0.08)
        t_label_vi.fix_in_frame()
        vi_label_vi = Tex(r"V,\;I", font_size=32, color=WHITE, t2c={"V": TEAL, "I": RED_A}).next_to(
            axes_vi.y_axis.get_end(), LEFT, buff=0.08
        )
        vi_label_vi.fix_in_frame()

        # Superposed voltage (static); shown later, after first slider variation
        superposition_curve = axes_vi.get_graph(
            V_super_scaled,
            x_range=[0, 2 * PI, 0.25],
            color=TEAL,
            stroke_width=4,
        )
        superposition_curve.fix_in_frame()

        def get_current_curve():
            C = C_tracker.get_value()
            comp_amps = np.array([V_amps[k] / Z_mag(omega_freqs[k], R_rlc, L_rlc, C) for k in range(n_f)])
            comp_phases = np.array([phi_omega(omega_freqs[k], R_rlc, L_rlc, C) for k in range(n_f)])
            def I_rlc(t):
                return np.sum([comp_amps[i] * np.sin(omega_freqs[i] * t - comp_phases[i]) for i in range(n_f)])
            I_vals = np.array([I_rlc(t) for t in t_vals])
            I_max = np.max(np.abs(I_vals))
            scale_I = 1.0 / I_max if I_max > 0.01 else 1.0
            return axes_vi.get_graph(
                lambda t: np.sum([comp_amps[i] * np.sin(omega_freqs[i] * t - comp_phases[i]) for i in range(n_f)]) * scale_I,
                x_range=[0, 2 * PI, 0.25],
                color=RED_A,
                stroke_width=4,
            ).fix_in_frame()

        # Initial state: show a copy of the current curve, then replace with updater version
        current_curve_init = get_current_curve()
        current_curve_vi = always_redraw(get_current_curve)

        self.play(
            DrawBorderThenFill(axes_vi),
            FadeIn(t_label_vi),
            FadeIn(vi_label_vi),
            run_time=1.0,
        )
        self.play(FadeIn(current_curve_init), run_time=1.0)
        self.remove(current_curve_init)
        self.add(current_curve_vi)

        # --- Radio Dial slider above the graph (one horizontal C slider) ---
        slider_left_x = -5.5
        slider_right_x = -0.5
        slider_width = slider_right_x - slider_left_x
        slider_y = axes_vi.get_top()[1] + 0.5
        tick_len_end = 0.08
        tick_len_mid = 0.04
        num_ticks = 11
        block_width = 0.36
        block_height = 0.22
        block_corner = 0.06

        slider_line = Line(
            np.array([slider_left_x, slider_y, 0]),
            np.array([slider_right_x, slider_y, 0]),
            stroke_color=WHITE,
            stroke_width=2,
        )
        slider_line.fix_in_frame()
        ticks = VGroup()
        for i in range(num_ticks):
            x = slider_left_x + slider_width * i / (num_ticks - 1)
            length = tick_len_end if i in (0, num_ticks - 1) else tick_len_mid
            tick = Line(
                np.array([x, slider_y - length, 0]),
                np.array([x, slider_y + length, 0]),
                stroke_color=WHITE,
                stroke_width=1.5,
            )
            tick.fix_in_frame()
            ticks.add(tick)
        block = RoundedRectangle(
            width=block_width,
            height=block_height,
            corner_radius=block_corner,
            fill_color=YELLOW,
            fill_opacity=0.95,
            stroke_color=WHITE,
            stroke_width=1.5,
        )
        grip_left = Line(np.array([-0.06, 0, 0]), np.array([0.06, 0, 0]), stroke_color=YELLOW_E, stroke_width=2).shift(UP * 0.03)
        grip_right = grip_left.copy().shift(DOWN * 0.06)
        block.add(grip_left, grip_right)
        block.fix_in_frame()

        def block_updater(mob):
            C = C_tracker.get_value()
            frac = (C - C_min) / (C_max - C_min) if C_max > C_min else 0
            frac = np.clip(frac, 0, 1)
            x = slider_left_x + slider_width * frac
            mob.move_to(np.array([x, slider_y, 0]))
        block.add_updater(block_updater)
        block_updater(block)

        radio_dial_label = TexText("Radio Dial", font_size=32, color=YELLOW)
        radio_dial_label.next_to(slider_line, UP, buff=0.25)
        radio_dial_label.fix_in_frame()

        self.play(
            FadeIn(slider_line),
            FadeIn(ticks),
            FadeIn(block),
            FadeIn(radio_dial_label),
            run_time=1.0,
        )
        self.add(block)

        # --- Slowly vary dial: max -> min -> start (current curve updates); then show voltage ---
        self.play(C_tracker.animate.set_value(C_max), run_time=3.5)
        self.wait(0.3)
        self.play(C_tracker.animate.set_value(C_min), run_time=3.5)
        self.wait(0.3)
        self.play(C_tracker.animate.set_value(C_init), run_time=3.5)
        self.wait(0.5)
        self.play(ShowCreation(superposition_curve), run_time=1.2)
        self.wait(1.0)

        # --- Fade in "Resonance" to the right of the graph ---
        resonance_title = TexText("Resonance", font_size=56, color=YELLOW)
        resonance_title.move_to(np.array([2.2, 0.2, 0]))
        resonance_title.fix_in_frame()
        self.play(FadeIn(resonance_title), run_time=1.0)
        self.wait(0.5)

        # --- Shift Resonance down and animate in RLC circuit upper right ---
        circuit_center = np.array([4.0, 1.4, 0])
        rlc_circuit = build_rlc_circuit(circuit_center)
        resonance_title.generate_target()
        resonance_title.target.move_to(np.array([2.2, -0.8, 0]))
        resonance_title.target.fix_in_frame()
        self.play(
            MoveToTarget(resonance_title),
            DrawBorderThenFillVGroup(rlc_circuit),
            run_time=1.2,
        )
        self.wait(0.3)

        # --- Fade in "Capacitance" to the right of the slider ---
        capacitance_label = TexText("Capacitance", font_size=28, color=WHITE)
        capacitance_label.next_to(slider_line, RIGHT, buff=0.35)
        capacitance_label.fix_in_frame()
        self.play(FadeIn(capacitance_label), run_time=0.6)
        self.play(C_tracker.animate.set_value(C_max), run_time=2.5)
        self.wait(0.2)
        self.play(C_tracker.animate.set_value(C_init), run_time=2.5)
        self.wait(0.5)

        # --- Below Resonance: ω₀ = 1/√(LC), then X_L = X_C ---
        eq_omega0 = Tex(r"\omega_0 = \frac{1}{\sqrt{LC}}", font_size=36, color=WHITE, t2c={"L": YELLOW, "C": RED})
        eq_omega0.next_to(resonance_title, DOWN, buff=0.35)
        eq_omega0.fix_in_frame()
        eq_XL_XC = Tex(r"X_L = X_C", font_size=36, color=WHITE, t2c={"X": BLUE_B, "L": YELLOW, "C": RED})
        eq_XL_XC.next_to(eq_omega0, DOWN, buff=0.25)
        eq_XL_XC.fix_in_frame()
        self.play(FadeIn(eq_omega0), run_time=0.7)
        self.play(FadeIn(eq_XL_XC), run_time=0.6)
        self.wait(0.5)

        # --- FlashAround ω₀, then C, then L ---
        part_omega0 = eq_omega0.get_part_by_tex(r"\omega_0")
        if part_omega0 is not None:
            self.play(FlashAround(part_omega0), run_time=0.7)
        part_C = eq_omega0.get_part_by_tex("C")
        if part_C is not None:
            self.play(FlashAround(part_C), run_time=0.7)
        part_L = eq_omega0.get_part_by_tex("L")
        if part_L is not None:
            self.play(FlashAround(part_L), run_time=0.7)
        self.wait(1.2)

        # --- Fade out all text on the right; fade in "This lecture" below RLC + bullets ---
        right_side = VGroup(resonance_title, eq_omega0, eq_XL_XC, capacitance_label)
        self.play(FadeOut(right_side), run_time=0.8)
        self.wait(0.3)

        this_lecture = TexText("This lecture", font_size=36, color=YELLOW)
        this_lecture.next_to(rlc_circuit, DOWN, buff=0.5)
        this_lecture.move_to(np.array([rlc_circuit.get_center()[0], this_lecture.get_center()[1], 0]))
        this_lecture.fix_in_frame()
        this_lecture_ul = Underline(this_lecture)
        this_lecture_ul.fix_in_frame()
        self.play(FadeIn(this_lecture), ShowCreation(this_lecture_ul), run_time=0.7)
        self.wait(0.2)

        bullet1 = TexText(
            r"1. How capacitors and inductors respond to frequency $\omega$",
            font_size=26,
            color=WHITE,
        )
        bullet1.next_to(this_lecture_ul, DOWN, buff=0.25)
        bullet1.align_to(this_lecture, LEFT)
        bullet1.fix_in_frame()
        self.play(FadeIn(bullet1), run_time=0.5)
        self.wait(0.1)

        bullet2 = TexText(
            r"2. How to achieve resonance in an RLC circuit",
            font_size=26,
            color=WHITE,
        )
        bullet2.next_to(bullet1, DOWN, buff=0.18)
        bullet2.align_to(this_lecture, LEFT)
        bullet2.fix_in_frame()
        self.play(FadeIn(bullet2), run_time=0.5)
        self.wait(0.1)

        bullet3 = TexText(
            r"3. Why resonance is so useful (Radio, filters visualised)",
            font_size=26,
            color=WHITE,
        )
        bullet3.next_to(bullet2, DOWN, buff=0.18)
        bullet3.align_to(this_lecture, LEFT)
        bullet3.fix_in_frame()
        self.play(FadeIn(bullet3), run_time=0.5)
        self.wait(0.1)

        bullet4 = TexText(
            r"4. How to calculate $\omega_0$, bandwidth $\Delta\omega$, and quality factor $Q$ (full derivation)",
            font_size=24,
            color=WHITE,
        )
        bullet4.next_to(bullet3, DOWN, buff=0.18)
        bullet4.align_to(this_lecture, LEFT)
        bullet4.fix_in_frame()
        self.play(FadeIn(bullet4), run_time=0.6)
        self.wait(4.0)

        # --- Fade out everything ---
        all_mobs = list(self.mobjects)
        self.play(*(FadeOut(mob) for mob in all_mobs), run_time=1.5)
