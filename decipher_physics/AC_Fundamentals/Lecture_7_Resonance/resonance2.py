"""Resonance lecture (Ch. 7) — Scene 2: RLC graphs with R,C,L sliders and half-power bandwidth."""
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


class Resonance2(Scene):
    """X vs ω and |I| vs ω graphs (shifted right), R/C/L sliders in a box (bottom left),
    equations top left; C, L, L, R slider animations; then half-power measure line and labels."""

    def construct(self):
        self.camera.set_frame_center(np.array([0, 0, 0]))
        frame = self.camera.frame
        if hasattr(frame, "set_euler_angles"):
            frame.set_euler_angles(0, 0, 0)

        # --- Parameters (same as previous scene) ---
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

        # Graph layout: shifted 1*RIGHT from previous scene
        graph_width_I = 4.0
        graph_height_I = 2.6
        graph_center_I = np.array([3.5, -1.8, 0])   # was 2.5, now +1
        graph_center_X = np.array([3.5, -1.8 + graph_height_I + 0.35, 0])

        # X(ω) sample for axis scale (using initial L, C)
        def X_reactance_static(omega, L, C):
            if omega < 0.05:
                return 0.0
            return np.abs(omega * L - 1.0 / (omega * C))

        X_sample = [X_reactance_static(om, L_init, C_init) for om in np.linspace(omega_min_2, omega_max_2, 50)]
        X_max_2 = min(np.max(X_sample), 50)

        axes_I2 = Axes(
            x_range=[0, omega_max_2, 1],
            y_range=[0, 7, 1],
            width=graph_width_I,
            height=graph_height_I,
            axis_config={
                "color": WHITE,
                "stroke_width": 2,
                "include_tip": True,
                "include_ticks": False,
                "include_numbers": False,
            },
        )
        axes_I2.move_to(graph_center_I)
        axes_I2.fix_in_frame()
        omega_axis_label2 = Tex(r"\omega", font_size=32, color=WHITE).next_to(
            axes_I2.x_axis.get_end(), DOWN, buff=0.08
        )
        omega_axis_label2.fix_in_frame()
        I_mag_label2 = Tex(r"|I|", font_size=32, color=WHITE, t2c={"I": RED_A}).next_to(
            axes_I2.y_axis.get_end(), LEFT, buff=0.08
        )
        I_mag_label2.fix_in_frame()

        axes_X2 = Axes(
            x_range=[0, omega_max_2, 1],
            y_range=[0, X_max_2, max(1, X_max_2 // 5)],
            width=graph_width_I,
            height=graph_height_I,
            axis_config={
                "color": WHITE,
                "stroke_width": 2,
                "include_tip": True,
                "include_ticks": False,
                "include_numbers": False,
            },
        )
        axes_X2.move_to(graph_center_X)
        axes_X2.fix_in_frame()
        omega_label_X2 = Tex(r"\omega", font_size=32, color=WHITE).next_to(
            axes_X2.x_axis.get_end(), DOWN, buff=0.08
        )
        omega_label_X2.fix_in_frame()
        X_axis_label2 = Tex(r"|X|", font_size=32, color=WHITE, t2c={"X": BLUE_B}).next_to(
            axes_X2.y_axis.get_end(), LEFT, buff=0.08
        )
        X_axis_label2.fix_in_frame()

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
                x_range=[omega_min_2, omega_max_2, 0.02],
                color=RED_A,
                stroke_width=4,
            ).fix_in_frame()

        def get_reactance_curve_X():
            L = L_tracker.get_value()
            C = C_tracker.get_value()

            def X_val(omega):
                if omega < 0.05:
                    return 0.0
                return np.abs(omega * L - 1.0 / (omega * C))

            return axes_X2.get_graph(
                X_val,
                x_range=[omega_min_2, omega_max_2, 0.02],
                color=BLUE_B,
                stroke_width=4,
            ).fix_in_frame()

        tick_height_2 = 0.08

        def get_tick_I():
            om0 = get_omega_0_val()
            om0 = np.clip(om0, omega_min_2, omega_max_2)
            return Line(
                axes_I2.coords_to_point(om0, 0),
                axes_I2.coords_to_point(om0, -tick_height_2),
                stroke_color=WHITE,
                stroke_width=2,
            ).fix_in_frame()

        def get_tick_X():
            om0 = get_omega_0_val()
            om0 = np.clip(om0, omega_min_2, omega_max_2)
            return Line(
                axes_X2.coords_to_point(om0, 0),
                axes_X2.coords_to_point(om0, -tick_height_2),
                stroke_color=WHITE,
                stroke_width=2,
            ).fix_in_frame()

        def get_omega_0_label_I():
            om0 = get_omega_0_val()
            om0 = np.clip(om0, omega_min_2, omega_max_2)
            pt = axes_I2.coords_to_point(om0, 0)
            lab = Tex(r"\omega_0", font_size=32, color=WHITE)
            lab.move_to(pt + (tick_height_2 + 0.2) * DOWN)
            lab.fix_in_frame()
            return lab

        def get_omega_0_label_X():
            om0 = get_omega_0_val()
            om0 = np.clip(om0, omega_min_2, omega_max_2)
            pt = axes_X2.coords_to_point(om0, 0)
            lab = Tex(r"\omega_0", font_size=32, color=WHITE)
            lab.move_to(pt + (tick_height_2 + 0.2) * DOWN)
            lab.fix_in_frame()
            return lab

        resonance_curve2 = always_redraw(get_resonance_curve_I)
        curve_X2 = always_redraw(get_reactance_curve_X)
        tick_omega0_I = always_redraw(get_tick_I)
        tick_omega0_X = always_redraw(get_tick_X)
        omega_0_label_I2 = always_redraw(get_omega_0_label_I)
        omega_0_label_X2 = always_redraw(get_omega_0_label_X)

        self.play(
            FadeIn(axes_I2),
            FadeIn(axes_X2),
            FadeIn(omega_axis_label2),
            FadeIn(I_mag_label2),
            FadeIn(omega_label_X2),
            FadeIn(X_axis_label2),
            run_time=1.0,
        )
        self.add(resonance_curve2, curve_X2, tick_omega0_I, tick_omega0_X, omega_0_label_I2, omega_0_label_X2)
        self.wait(0.5)

        # --- Sliders at bottom left with surrounding rectangle ---
        slider_left_x = -5.6
        slider_right_x = -2.8
        slider_width = slider_right_x - slider_left_x
        slider_y_R = -2.0
        slider_y_C = -2.55
        slider_y_L = -3.1
        tick_len_end = 0.08
        tick_len_mid = 0.04
        num_ticks = 11
        block_width = 0.36
        block_height = 0.22
        block_corner = 0.06

        def make_horizontal_slider(center_y, label_text, tracker, val_min, val_max):
            line = Line(
                np.array([slider_left_x, center_y, 0]),
                np.array([slider_right_x, center_y, 0]),
                stroke_color=WHITE,
                stroke_width=2,
            )
            line.fix_in_frame()
            ticks = VGroup()
            for i in range(num_ticks):
                x = slider_left_x + slider_width * i / (num_ticks - 1)
                length = tick_len_end if i in (0, num_ticks - 1) else tick_len_mid
                tick = Line(
                    np.array([x, center_y - length, 0]),
                    np.array([x, center_y + length, 0]),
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

            def block_updater(mob, t=tracker, vmin=val_min, vmax=val_max):
                v = t.get_value()
                frac = (v - vmin) / (vmax - vmin) if vmax > vmin else 0
                frac = np.clip(frac, 0, 1)
                x = slider_left_x + slider_width * frac
                mob.move_to(np.array([x, center_y, 0]))

            block.add_updater(block_updater)
            block_updater(block)
            label = TexText(label_text, font_size=26, color=WHITE)
            label.next_to(line, LEFT, buff=0.2)
            label.fix_in_frame()
            return VGroup(line, ticks, block, label), block

        slider_R_group, block_R = make_horizontal_slider(slider_y_R, "Resistance", R_tracker, R_min, R_max)
        slider_C_group, block_C = make_horizontal_slider(slider_y_C, "Capacitance", C_tracker, C_min, C_max)
        slider_L_group, block_L = make_horizontal_slider(slider_y_L, "Inductance", L_tracker, L_min, L_max)
        slider_box = Rectangle(
            width=slider_width + 1.2,
            height=1.9,
            stroke_color=WHITE,
            stroke_width=2,
            fill_color=BLACK,
            fill_opacity=0.6,
        )
        slider_box.move_to(np.array([(slider_left_x + slider_right_x) / 2 - 0.35, (slider_y_R + slider_y_L) / 2, 0]))
        slider_box.fix_in_frame()

        self.play(FadeIn(slider_box), run_time=0.5)
        self.play(
            FadeIn(slider_R_group),
            FadeIn(slider_C_group),
            FadeIn(slider_L_group),
            run_time=1.0,
        )
        self.add(block_R, block_C, block_L)
        self.wait(0.3)

        # --- Equations top left: X = X_L - X_C; At resonance: X_L = X_C; ω₀ L = 1/(ω₀ C); ω₀ = 1/√(LC) ---
        eq_anchor = np.array([-5.8, 2.9, 0])
        eq_X = Tex(r"X = X_L - X_C", font_size=40, color=WHITE, t2c={"X": BLUE_B, "L": YELLOW, "C": RED})
        eq_X.move_to(eq_anchor)
        eq_X.shift(RIGHT * eq_X.get_width() / 2)
        eq_X.fix_in_frame()
        self.play(FadeIn(eq_X), run_time=0.8)
        self.wait(0.2)

        at_res_text = TexText("At resonance:", font_size=36, color=WHITE)
        at_res_text.next_to(eq_X, DOWN, buff=0.35)
        at_res_text.align_to(eq_X, LEFT)
        at_res_text.fix_in_frame()
        eq_XL_XC = Tex(r"X_L = X_C", font_size=40, color=WHITE, t2c={"X": BLUE_B, "L": YELLOW, "C": RED})
        eq_XL_XC.next_to(at_res_text, RIGHT, buff=0.4)
        align_by_tex(eq_XL_XC, eq_X, "=")
        eq_XL_XC.fix_in_frame()
        self.play(FadeIn(at_res_text), FadeIn(eq_XL_XC), run_time=0.6)
        self.wait(0.2)

        eq_omegaL = Tex(r"\omega_0 L = \frac{1}{\omega_0 C}", font_size=40, color=WHITE, t2c={"L": YELLOW, "C": RED})
        eq_omegaL.next_to(at_res_text, DOWN, buff=0.35)
        eq_omegaL.align_to(eq_X, LEFT)
        eq_omegaL.fix_in_frame()
        self.play(FadeIn(eq_omegaL), run_time=0.6)
        self.wait(0.2)

        eq_omega0 = Tex(r"\omega_0 = \frac{1}{\sqrt{LC}}", font_size=40, color=WHITE, t2c={"L": YELLOW, "C": RED})
        eq_omega0.next_to(eq_omegaL, DOWN, buff=0.35)
        align_by_tex(eq_omega0, eq_X, "=")
        eq_omega0.fix_in_frame()
        self.play(FadeIn(eq_omega0), run_time=0.6)
        self.wait(0.5)

        # --- Animate C: max -> min -> initial ---
        self.play(C_tracker.animate.set_value(C_max), run_time=3.0)
        self.wait(0.5)
        self.play(C_tracker.animate.set_value(C_min), run_time=3.0)
        self.wait(0.5)
        self.play(C_tracker.animate.set_value(C_init), run_time=2.0)
        self.wait(0.5)

        # --- Animate L: max -> min -> initial ---
        self.play(L_tracker.animate.set_value(L_max), run_time=3.0)
        self.wait(0.5)
        self.play(L_tracker.animate.set_value(L_min), run_time=3.0)
        self.wait(0.5)
        self.play(L_tracker.animate.set_value(L_init), run_time=2.0)
        self.wait(1.0)

        # --- Same again with L ---
        self.play(L_tracker.animate.set_value(L_max), run_time=3.0)
        self.wait(0.5)
        self.play(L_tracker.animate.set_value(L_min), run_time=3.0)
        self.wait(0.5)
        self.play(L_tracker.animate.set_value(L_init), run_time=2.0)
        self.wait(1.0)

        # --- Animate R: max -> min -> initial ---
        self.play(R_tracker.animate.set_value(R_max), run_time=3.0)
        self.wait(0.5)
        self.play(R_tracker.animate.set_value(R_min), run_time=3.0)
        self.wait(0.5)
        self.play(R_tracker.animate.set_value(R_init), run_time=2.0)
        self.wait(1.0)

        # --- Half-power: I_{P/2} = I_max/√2; find ω₁, ω₂ where |I|(ω) = I_max/√2 ---
        R = R_tracker.get_value()
        L = L_tracker.get_value()
        C = C_tracker.get_value()
        I_max = 1.0 / R
        I_P2 = I_max / np.sqrt(2)

        def I_mag_at(omega):
            if omega < 0.05:
                return 0.0
            return 1.0 / get_Z_mag(omega, R, L, C)

        om_vals = np.linspace(omega_min_2, omega_max_2, 800)
        I_vals = np.array([I_mag_at(om) for om in om_vals])
        omega_0 = get_omega_0_val()
        omega_1 = omega_min_2
        omega_2 = omega_max_2
        for i in range(len(om_vals) - 1):
            # Left crossing: I goes up through I_P2 (omega < omega_0)
            if I_vals[i] <= I_P2 <= I_vals[i + 1] and om_vals[i] < omega_0:
                t = (I_P2 - I_vals[i]) / (I_vals[i + 1] - I_vals[i]) if I_vals[i + 1] != I_vals[i] else 0
                omega_1 = om_vals[i] + t * (om_vals[i + 1] - om_vals[i])
                break
        for i in range(len(om_vals) - 1):
            # Right crossing: I goes down through I_P2 (omega > omega_0)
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
        measure_line = Line(pt1_I, pt2_I, stroke_color=YELLOW, stroke_width=3)
        measure_line.fix_in_frame()
        delta_omega_label = Tex(r"\Delta \omega", font_size=32, color=YELLOW)
        delta_omega_label.next_to(measure_line.get_center(), UP, buff=0.15)
        delta_omega_label.fix_in_frame()

        self.play(ShowCreation(measure_line), run_time=0.8)
        self.play(FadeIn(delta_omega_label), run_time=0.5)
        self.wait(0.3)

        # Y-axis tick at I_P2 with label I_{P/2}
        y_axis_start = axes_I2.coords_to_point(0, 0)
        y_axis_end = axes_I2.y_axis.get_end()
        tick_I_P2_len = 0.12
        pt_I_P2 = axes_I2.coords_to_point(0, I_P2)
        tick_I_P2 = Line(
            pt_I_P2,
            pt_I_P2 + tick_I_P2_len * RIGHT,
            stroke_color=YELLOW,
            stroke_width=2,
        )
        tick_I_P2.fix_in_frame()
        label_I_P2 = Tex(r"I_{P/2}", font_size=28, color=YELLOW)
        label_I_P2.next_to(tick_I_P2, RIGHT, buff=0.08)
        label_I_P2.fix_in_frame()
        self.play(ShowCreation(tick_I_P2), FadeIn(label_I_P2), run_time=0.6)
        self.wait(0.3)

        # Vertical lines from (ω₁, I_P2) and (ω₂, I_P2) down to x-axis
        pt_omega1_bottom = axes_I2.coords_to_point(omega_1, 0)
        pt_omega2_bottom = axes_I2.coords_to_point(omega_2, 0)
        vert_1 = Line(pt1_I, pt_omega1_bottom, stroke_color=WHITE, stroke_width=1.5)
        vert_2 = Line(pt2_I, pt_omega2_bottom, stroke_color=WHITE, stroke_width=1.5)
        vert_1.fix_in_frame()
        vert_2.fix_in_frame()
        omega_1_label = Tex(r"\omega_1", font_size=28, color=WHITE)
        omega_1_label.next_to(pt_omega1_bottom, DOWN, buff=0.08)
        omega_1_label.fix_in_frame()
        omega_2_label = Tex(r"\omega_2", font_size=28, color=WHITE)
        omega_2_label.next_to(pt_omega2_bottom, DOWN, buff=0.08)
        omega_2_label.fix_in_frame()

        self.play(ShowCreation(vert_1), ShowCreation(vert_2), run_time=0.6)
        self.play(FadeIn(omega_1_label), FadeIn(omega_2_label), run_time=0.5)
        self.wait(2.0)
