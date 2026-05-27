"""Thumbnail scene for AC Resonance lecture (Ch. 7). Run with manimgl to render."""
from manimlib import *
import numpy as np
import os


def align_by_tex(mob, reference_mob, tex_substring="="):
    """Shift mob so its part matching tex_substring aligns with that in reference_mob (e.g. '=')."""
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

def curve_with_glow(axes, func, x_range, color, stroke_width=4, glow_width=10, glow_opacity=0.35):
    """Return VGroup(glow_curve, main_curve) for a graph with subtle glow."""
    glow = axes.get_graph(func, x_range=x_range, color=color, stroke_width=glow_width)
    glow.set_stroke(opacity=glow_opacity)
    glow.fix_in_frame()
    main = axes.get_graph(func, x_range=x_range, color=color, stroke_width=stroke_width)
    main.fix_in_frame()
    return VGroup(glow, main)


class ResonanceThumbnail(InteractiveScene):
    """Thumbnail: black background, dot pattern; upper right V,I vs t (superposed V in TEAL, current in RED);
    lower right |I| vs ω resonance peak; left equations ω₀ = 1/√(LC), Δω = R/L; bottom AC Ch.7; top-left logo."""

    def construct(self):
        PI = np.pi
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.0), 8.0)

        # Deep black background
        black_bg = Rectangle(
            width=2 * FRAME_X_RADIUS + 0.5,
            height=2 * FRAME_Y_RADIUS + 0.5,
            fill_color=BLACK,
            fill_opacity=1,
            stroke_width=0,
        )
        black_bg.move_to(np.array([0, 0, 0]))
        black_bg.fix_in_frame()
        self.add(black_bg)

        # Subtle aesthetic pattern: grid of very faint dots
        pattern_group = VGroup()
        spacing = 0.35
        for i in range(-int(FRAME_X_RADIUS / spacing) - 2, int(FRAME_X_RADIUS / spacing) + 3):
            for j in range(-int(FRAME_Y_RADIUS / spacing) - 2, int(FRAME_Y_RADIUS / spacing) + 3):
                dot = Dot(point=np.array([i * spacing, j * spacing, 0]), radius=0.018, color=WHITE)
                dot.set_fill(opacity=0.04)
                dot.set_stroke(width=0)
                dot.fix_in_frame()
                pattern_group.add(dot)
        self.add(pattern_group)

        # --- Upper right: V,I vs t (superposed voltage TEAL, RLC current RED) ---
        omega_0_res = 2 * PI
        freq_ratios = [0.3, 0.55, 1.0, 1.6, 2.3]
        V_amps = [1.0, 0.7, 1.0, 0.8, 0.5]
        omega_freqs = np.array([r * omega_0_res for r in freq_ratios])
        n_f = len(omega_freqs)
        R_rlc, L_rlc, C_rlc = 0.3, 1.0, 1.0 / (omega_0_res ** 2)

        def V_super(t):
            return sum(V_amps[k] * np.sin(omega_freqs[k] * t) for k in range(n_f))
        t_vals = np.linspace(0, 2 * PI, 150)
        super_vals = np.array([V_super(t) for t in t_vals])
        scale_super = 1.0 / (np.max(np.abs(super_vals)) or 0.01)
        def V_super_scaled(t):
            return V_super(t) * scale_super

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
        comp_amps = np.array([V_amps[k] / Z_mag(omega_freqs[k], R_rlc, L_rlc, C_rlc) for k in range(n_f)])
        comp_phases = np.array([phi_omega(omega_freqs[k], R_rlc, L_rlc, C_rlc) for k in range(n_f)])
        def I_rlc(t):
            return np.sum([comp_amps[i] * np.sin(omega_freqs[i] * t - comp_phases[i]) for i in range(n_f)])
        I_vals = np.array([I_rlc(t) for t in t_vals])
        scale_I = 1.0 / (np.max(np.abs(I_vals)) or 0.01)
        def I_rlc_scaled(t):
            return I_rlc(t) * scale_I

        vi_center = np.array([3.5, 2.2, 0])
        axes_vi = Axes(
            x_range=[0, 2 * PI, PI / 2],
            y_range=[-1.2, 1.2, 0.5],
            width=6,
            height=2.8,
            axis_config={"color": WHITE, "stroke_width": 1.5, "include_tip": True, "include_ticks": False, "include_numbers": False},
        )
        axes_vi.move_to(vi_center)
        axes_vi.fix_in_frame()
        x_range_vi = [0, 2 * PI, 0.15]
        v_glow = axes_vi.get_graph(V_super_scaled, x_range=x_range_vi, color=TEAL, stroke_width=16)
        v_glow.set_stroke(opacity=0.4)
        v_glow.fix_in_frame()
        v_curve = axes_vi.get_graph(V_super_scaled, x_range=x_range_vi, color=TEAL, stroke_width=6)
        v_curve.fix_in_frame()
        i_glow = axes_vi.get_graph(I_rlc_scaled, x_range=x_range_vi, color=RED_A, stroke_width=16)
        i_glow.set_stroke(opacity=0.4)
        i_glow.fix_in_frame()
        i_curve = axes_vi.get_graph(I_rlc_scaled, x_range=x_range_vi, color=RED_A, stroke_width=6)
        i_curve.fix_in_frame()
        self.add(axes_vi, v_glow, v_curve, i_glow, i_curve)

        # --- Lower right: |I| vs ω resonance curve with peak shining ---
        omega_0_val = 1.0 / np.sqrt(L_rlc * C_rlc)
        half_span = 4.0
        omega_min = max(0.2, omega_0_val - half_span)
        omega_max = omega_0_val + half_span
        def I_mag(omega):
            if omega < 0.05:
                return 0.0
            return 1.0 / Z_mag(omega, R_rlc, L_rlc, C_rlc)
        res_center = np.array([3.5, -1.2, 0])
        axes_res = Axes(
            x_range=[0, omega_max, 1],
            y_range=[0, 4.5, 1],
            width=6,
            height=2.8,
            axis_config={"color": WHITE, "stroke_width": 1.5, "include_tip": True, "include_ticks": False, "include_numbers": False},
        )
        axes_res.move_to(res_center)
        axes_res.fix_in_frame()
        x_range_res = [omega_min, omega_max, 0.06]
        res_glow = axes_res.get_graph(I_mag, x_range=x_range_res, color=RED_A, stroke_width=20)
        res_glow.set_stroke(opacity=0.35)
        res_glow.fix_in_frame()
        res_curve = axes_res.get_graph(I_mag, x_range=x_range_res, color=RED_A, stroke_width=8)
        res_curve.fix_in_frame()
        self.add(axes_res, res_glow, res_curve)
        # Peak: smooth gradual glow — many concentric rings, small max radius, soft opacity falloff
        omega_0_clip = np.clip(omega_0_val, omega_min + 0.1, omega_max - 0.1)
        I_peak = I_mag(omega_0_clip)
        peak_pt = axes_res.coords_to_point(omega_0_clip, I_peak)
        peak_glow_group = VGroup()
        n_rings = 28
        r_max = 0.22
        for i in range(n_rings):
            # radii from centre outward (small steps for smooth falloff)
            r = 0.02 + (r_max - 0.02) * (i / max(n_rings - 1, 1))
            # opacity: high near centre, gradual drop-off (Gaussian-like)
            t = i / max(n_rings - 1, 1)
            op = 0.1 * np.exp(-3.5 * t * t) + 0.08 * (1 - t)
            d = Dot(peak_pt, radius=r, color=YELLOW)
            d.set_fill(opacity=op)
            d.set_stroke(width=0)
            d.fix_in_frame()
            peak_glow_group.add(d)
        peak_dot = Dot(peak_pt, radius=0.04, color=YELLOW)
        peak_dot.set_fill(opacity=0.98)
        peak_dot.set_stroke(WHITE, width=1.0)
        peak_dot.fix_in_frame()
        self.add(peak_glow_group, peak_dot)

        # --- Left: equations ω₀ = 1/√(LC) and Δω = R/L with glow (t2c as in resonance.py, ω orange) ---
        eq1 = Tex(
            r"\omega_0 = \frac{1}{\sqrt{LC}}",
            font_size=72,
            color=WHITE,
            t2c={r"\omega": ORANGE, "L": YELLOW, "C": RED},
        )
        eq1.move_to(np.array([-4.2, 0.8, 0]))
        eq1.fix_in_frame()
        eq1_glow = eq1.copy().set_stroke(WHITE, width=5).set_fill(opacity=0)
        eq1_glow.set_stroke(opacity=0.2)
        eq1_glow.fix_in_frame()
        self.add(eq1_glow, eq1)

        eq2 = Tex(
            r"\Delta \omega = \frac{R}{L}",
            font_size=72,
            color=WHITE,
            t2c={r"\omega": ORANGE, "R": PURPLE_A, "L": YELLOW},
        )
        eq2.next_to(eq1, DOWN, buff=0.4)
        eq2.fix_in_frame()
        align_by_tex(eq2,eq1,"=")
        eq2_glow = eq2.copy().set_stroke(WHITE, width=5).set_fill(opacity=0)
        eq2_glow.set_stroke(opacity=0.2)
        eq2_glow.fix_in_frame()
        self.add(eq2_glow, eq2)

        # --- Bottom: AC Fundamentals Ch. 7 ---
        ac_ch7 = TexText("AC Fundamentals Ch. 7", font_size=110, color=WHITE)
        ac_ch7.to_corner(DL, buff=0.35)
        ac_ch7.fix_in_frame()
        self.add(ac_ch7)

        # --- Top left: black box + Decipher Physics logo ---
        logo_corner_w = 1.8
        logo_corner_h = 1.0
        logo_black_box = Rectangle(
            width=logo_corner_w,
            height=logo_corner_h,
            fill_color=BLACK,
            fill_opacity=1,
            stroke_width=0,
        )
        logo_black_box.to_corner(UL, buff=0)
        logo_black_box.fix_in_frame()
        self.add(logo_black_box)
        this_dir = os.path.dirname(os.path.abspath(__file__))
        logo_path = os.path.join(this_dir, "logo.png")
        if not os.path.isfile(logo_path):
            logo_path = os.path.join(this_dir, "..", "..", "..", "Physics_App", "Electricity", "Logo", "Logo_white.png")
        if not os.path.isfile(logo_path):
            logo_path = os.path.join(this_dir, "..", "..", "..", "logo", "white_with_name.png")
        if os.path.isfile(logo_path):
            logo = ImageMobject(logo_path)
            logo.fix_in_frame()
            logo.set_height(logo_corner_h * 3.5)
            logo.move_to(logo_black_box.get_center()).shift(0.5 * RIGHT + 0.5 * DOWN)
            self.add(logo)
        else:
            decipher_text = TexText("Decipher Physics", font_size=20, color=WHITE)
            decipher_text.fix_in_frame()
            decipher_text.move_to(logo_black_box.get_center())
            self.add(decipher_text)

        self.wait(0.5)
