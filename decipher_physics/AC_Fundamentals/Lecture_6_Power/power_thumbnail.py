"""Thumbnail scene for AC Power lecture (Ch. 6). Run with manimgl to render."""
from manimlib import *
import numpy as np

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



class PowerThumbnail(InteractiveScene):
    """Thumbnail: deep black background, power triangle (S, P, Q), S = P + jQ, AC Ch.6, Decipher logo."""
    def construct(self):
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.0), 8.0)

        # Deep black background (full frame)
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

        # Colours for power triangle and labels (match impedance style)
        gold_s = GOLD
        purple_p = "#C9A0DC"   # light purple
        blue_q = "#87CEEB"    # light blue (sky blue)

        # Power triangle: centre shifted right by ~25% of frame
        shift_right = 0.25 * FRAME_X_RADIUS
        P_len = 6
        Q_len = 4.5
        tri_origin = np.array([-0.75, -1.21, 0]) #+ np.array([shift_right, 0, 0])
        tip_P = tri_origin + np.array([P_len, 0, 0])
        tip_S = tri_origin + np.array([P_len, Q_len, 0])

        def make_glow_arrow(start_pt, end_pt, color, stroke_main=14, stroke_glow=20, glow_opacity=0.35):
            """Arrow with a thicker faint copy behind for glow."""
            glow = Arrow(start_pt, end_pt, buff=0, stroke_width=stroke_glow, max_tip_length_to_length_ratio=0.2)
            glow.set_color(color)
            glow.set_stroke(opacity=glow_opacity)
            glow.fix_in_frame()
            arr = Arrow(start_pt, end_pt, buff=0, stroke_width=stroke_main, max_tip_length_to_length_ratio=0.2)
            arr.set_color(color)
            arr.fix_in_frame()
            return VGroup(glow, arr)

        # S = diagonal (up-right), P = horizontal, Q = vertical from P tip to S tip
        arrow_S_grp = make_glow_arrow(tri_origin+np.array([0.1,0.1,0]), tip_S-np.array([0.1,0.1,0]), gold_s)
        arrow_P_grp = make_glow_arrow(tri_origin+np.array([0.1,0,0]), tip_P-np.array([0.1,0,0]), purple_p)
        arrow_Q_grp = make_glow_arrow(tip_P+np.array([0,0.1,0]), tip_S-np.array([0,0.1,0]), blue_q)
        self.add(arrow_S_grp, arrow_P_grp, arrow_Q_grp)

        # Angle φ between S and P (at origin)
        phi_angle = np.arctan2(Q_len, P_len)
        phi_arc_radius = 1.5
        phi_arc = Arc(start_angle=0, angle=phi_angle, radius=phi_arc_radius, n_components=16, arc_center=tri_origin)
        phi_arc.set_stroke(blue_q, width=2.5)
        phi_arc.set_stroke(opacity=0.9)
        phi_arc.fix_in_frame()
        phi_arc_glow = Arc(start_angle=0, angle=phi_angle, radius=phi_arc_radius, n_components=16, arc_center=tri_origin)
        phi_arc_glow.set_stroke(blue_q, width=6)
        phi_arc_glow.set_stroke(opacity=0.25)
        phi_arc_glow.fix_in_frame()
        self.add(phi_arc_glow, phi_arc)
        phi_label = Tex(r"\phi", font_size=100, color=blue_q)
        phi_label.move_to(
            tri_origin + phi_arc_radius * 0.65 * np.array([np.cos(phi_angle / 2) + 1, np.sin(phi_angle / 2) + 0.35, 0]) + 0.12 * RIGHT
        )
        phi_label.fix_in_frame()
        phi_label_glow = phi_label.copy().set_stroke(blue_q, width=8).set_fill(opacity=0)
        phi_label_glow.set_stroke(opacity=0.4)
        phi_label_glow.fix_in_frame()
        self.add(phi_label_glow, phi_label)

        # Labels S, P, Q with subtle glow
        label_S_tex = Tex(r"S", font_size=100, color=gold_s).set_color(gold_s)
        label_S_tex.next_to(arrow_S_grp[1], LEFT, buff=0.15).shift(0.5 * UP + 1.8 * RIGHT)
        label_S_tex.fix_in_frame()
        label_S_glow = label_S_tex.copy().set_stroke(gold_s, width=6).set_fill(opacity=0)
        label_S_glow.set_stroke(opacity=0.35)
        label_S_glow.fix_in_frame()
        self.add(label_S_glow, label_S_tex)

        label_P_tex = Tex(r"P", font_size=100, color=purple_p).set_color(purple_p)
        label_P_tex.next_to(arrow_P_grp[1], DOWN, buff=0.15)
        label_P_tex.fix_in_frame()
        label_P_glow = label_P_tex.copy().set_stroke(purple_p, width=6).set_fill(opacity=0)
        label_P_glow.set_stroke(opacity=0.35)
        label_P_glow.fix_in_frame()
        self.add(label_P_glow, label_P_tex)

        label_Q_tex = Tex(r"Q", font_size=100, color=blue_q).set_color(blue_q)
        label_Q_tex.next_to(arrow_Q_grp[1], RIGHT, buff=0.15)
        label_Q_tex.fix_in_frame()
        label_Q_glow = label_Q_tex.copy().set_stroke(blue_q, width=6).set_fill(opacity=0)
        label_Q_glow.set_stroke(opacity=0.35)
        label_Q_glow.fix_in_frame()
        self.add(label_Q_glow, label_Q_tex)

        # S = P + jQ above-left of triangle (j left white)
        seq = Tex(r"S = P + j Q", font_size=100, color=WHITE, t2c={"S": gold_s, "P": purple_p, "Q": blue_q})
        seq.move_to(tri_origin + np.array([-3.5, 2, 0]))
        seq.fix_in_frame()
        seq_glow = seq.copy()
        seq_glow.set_stroke(WHITE, width=4).set_fill(opacity=0)
        seq_glow.set_stroke(opacity=0.2)
        seq_glow.fix_in_frame()
        self.add(seq_glow, seq)

        # Below: = I_RMS^2 Z with I and Z colour coded
        eq_below = Tex(r"= I_\text{RMS}^2 Z", font_size=100, color=WHITE, t2c={"I": RED_A, "Z": GOLD})
        eq_below.next_to(seq, DOWN, buff=0.35)
        align_by_tex(eq_below,seq,"=")
        eq_below.fix_in_frame()
        eq_below_glow = eq_below.copy()
        eq_below_glow.set_stroke(WHITE, width=3).set_fill(opacity=0)
        eq_below_glow.set_stroke(opacity=0.15)
        eq_below_glow.fix_in_frame()
        self.add(eq_below_glow, eq_below)

        # Bottom: "AC Fundamentals Ch. 6" aligned left
        ac_ch6 = TexText("AC Fundamentals Ch. 6", font_size=110, color=WHITE)
        ac_ch6.to_corner(DL, buff=0.35)
        ac_ch6.fix_in_frame()
        self.add(ac_ch6)

        # Top left: black box + logo watermark
        import os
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
        logo_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo.png")
        if not os.path.isfile(logo_path):
            logo_path = os.path.join(
                os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "Physics_App", "Electricity", "Logo", "Logo_white.png"
            )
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


class PowerThumbnailRedBlueGreen(InteractiveScene):
    """Same as PowerThumbnail but: S = bright glowing red, P = bright glowing green, Q = deep glowing blue."""
    def construct(self):
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.0), 8.0)

        # Deep black background (full frame)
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

        # Colours: S = bright glowing red, P = bright glowing green, Q = deep glowing blue
        red_s = "#FF4466"       # bright glowing red
        green_p = "#00FF88"    # bright glowing green
        blue_q = "#2288FF"     # deep but glowing blue

        # Power triangle (same layout as PowerThumbnail)
        P_len = 6
        Q_len = 4.5
        tri_origin = np.array([-0.75, -1.21, 0])
        tip_P = tri_origin + np.array([P_len, 0, 0])
        tip_S = tri_origin + np.array([P_len, Q_len, 0])

        def make_glow_arrow(start_pt, end_pt, color, stroke_main=14, stroke_glow=20, glow_opacity=0.35):
            glow = Arrow(start_pt, end_pt, buff=0, stroke_width=stroke_glow, max_tip_length_to_length_ratio=0.2)
            glow.set_color(color)
            glow.set_stroke(opacity=glow_opacity)
            glow.fix_in_frame()
            arr = Arrow(start_pt, end_pt, buff=0, stroke_width=stroke_main, max_tip_length_to_length_ratio=0.2)
            arr.set_color(color)
            arr.fix_in_frame()
            return VGroup(glow, arr)

        arrow_S_grp = make_glow_arrow(tri_origin + np.array([0.1, 0.1, 0]), tip_S - np.array([0.1, 0.1, 0]), red_s)
        arrow_P_grp = make_glow_arrow(tri_origin + np.array([0.1, 0, 0]), tip_P - np.array([0.1, 0, 0]), green_p)
        arrow_Q_grp = make_glow_arrow(tip_P + np.array([0, 0.1, 0]), tip_S - np.array([0, 0.1, 0]), blue_q)
        self.add(arrow_S_grp, arrow_P_grp, arrow_Q_grp)

        phi_angle = np.arctan2(Q_len, P_len)
        phi_arc_radius = 1.5
        phi_arc = Arc(start_angle=0, angle=phi_angle, radius=phi_arc_radius, n_components=16, arc_center=tri_origin)
        phi_arc.set_stroke(blue_q, width=2.5)
        phi_arc.set_stroke(opacity=0.9)
        phi_arc.fix_in_frame()
        phi_arc_glow = Arc(start_angle=0, angle=phi_angle, radius=phi_arc_radius, n_components=16, arc_center=tri_origin)
        phi_arc_glow.set_stroke(blue_q, width=6)
        phi_arc_glow.set_stroke(opacity=0.25)
        phi_arc_glow.fix_in_frame()
        self.add(phi_arc_glow, phi_arc)
        phi_label = Tex(r"\phi", font_size=100, color=blue_q)
        phi_label.move_to(
            tri_origin + phi_arc_radius * 0.65 * np.array([np.cos(phi_angle / 2) + 1, np.sin(phi_angle / 2) + 0.35, 0]) + 0.12 * RIGHT
        )
        phi_label.fix_in_frame()
        phi_label_glow = phi_label.copy().set_stroke(blue_q, width=8).set_fill(opacity=0)
        phi_label_glow.set_stroke(opacity=0.4)
        phi_label_glow.fix_in_frame()
        self.add(phi_label_glow, phi_label)

        label_S_tex = Tex(r"S", font_size=100, color=red_s).set_color(red_s)
        label_S_tex.next_to(arrow_S_grp[1], LEFT, buff=0.15).shift(0.5 * UP + 1.8 * RIGHT)
        label_S_tex.fix_in_frame()
        label_S_glow = label_S_tex.copy().set_stroke(red_s, width=6).set_fill(opacity=0)
        label_S_glow.set_stroke(opacity=0.35)
        label_S_glow.fix_in_frame()
        self.add(label_S_glow, label_S_tex)

        label_P_tex = Tex(r"P", font_size=100, color=green_p).set_color(green_p)
        label_P_tex.next_to(arrow_P_grp[1], DOWN, buff=0.15)
        label_P_tex.fix_in_frame()
        label_P_glow = label_P_tex.copy().set_stroke(green_p, width=6).set_fill(opacity=0)
        label_P_glow.set_stroke(opacity=0.35)
        label_P_glow.fix_in_frame()
        self.add(label_P_glow, label_P_tex)

        label_Q_tex = Tex(r"Q", font_size=100, color=blue_q).set_color(blue_q)
        label_Q_tex.next_to(arrow_Q_grp[1], RIGHT, buff=0.15)
        label_Q_tex.fix_in_frame()
        label_Q_glow = label_Q_tex.copy().set_stroke(blue_q, width=6).set_fill(opacity=0)
        label_Q_glow.set_stroke(opacity=0.35)
        label_Q_glow.fix_in_frame()
        self.add(label_Q_glow, label_Q_tex)

        seq = Tex(r"S = P + j Q", font_size=100, color=WHITE, t2c={"S": red_s, "P": green_p, "Q": blue_q})
        seq.move_to(tri_origin + np.array([-3.5, 2, 0]))
        seq.fix_in_frame()
        seq_glow = seq.copy()
        seq_glow.set_stroke(WHITE, width=4).set_fill(opacity=0)
        seq_glow.set_stroke(opacity=0.2)
        seq_glow.fix_in_frame()
        self.add(seq_glow, seq)

        eq_below = Tex(r"= I_\text{RMS}^2 Z", font_size=100, color=WHITE, t2c={"I": RED_A, "Z": red_s})
        eq_below.next_to(seq, DOWN, buff=0.35)
        align_by_tex(eq_below, seq, "=")
        eq_below.fix_in_frame()
        eq_below_glow = eq_below.copy()
        eq_below_glow.set_stroke(WHITE, width=3).set_fill(opacity=0)
        eq_below_glow.set_stroke(opacity=0.15)
        eq_below_glow.fix_in_frame()
        # self.add(eq_below_glow, eq_below)

        ac_ch6 = TexText("AC Fundamentals Ch. 6", font_size=110, color=WHITE)
        ac_ch6.to_corner(DL, buff=0.35)
        ac_ch6.fix_in_frame()
        self.add(ac_ch6)

        import os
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
        logo_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo.png")
        if not os.path.isfile(logo_path):
            logo_path = os.path.join(
                os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "Physics_App", "Electricity", "Logo", "Logo_white.png"
            )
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
