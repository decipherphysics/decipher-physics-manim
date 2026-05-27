"""
Phasors Lecture 4 - Scene 1: RLC circuit, voltage curves, and phasor diagram.
"""
from manimlib import *
import numpy as np
from manimlib.mobject.mobject_update_utils import always_redraw
from manimlib.mobject.types.vectorized_mobject import VMobject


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


class Phas1(InteractiveScene):
    def construct(self):
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.0), 8.0)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_4_Phasors1/audio/Phasors_1.mp3')

        # === Realistic RLC example (50 Hz, standard components) ===
        # R = 120 Ω, L = 180 mH, C = 22 µF, f = 50 Hz → ω = 314 rad/s
        R = 120.0
        L = 0.18   # 180 mH
        C = 22e-6  # 22 µF
        omega = 2 * np.pi * 50  # 314 rad/s (mains)
        X_L = omega * L          # ≈ 56.5 Ω
        X_C = 1.0 / (omega * C)  # ≈ 145 Ω
        X_net = X_L - X_C        # ≈ -88.5 Ω (capacitive)
        Z_mag = np.sqrt(R**2 + X_net**2)  # ≈ 149 Ω
        phi_deg = 36.6  # current leads voltage by 36.6°
        phi = phi_deg * np.pi / 180  # ≈ 0.639 rad
        V_max = 12.0   # supply v(t) = 12 sin(ωt) V
        I_0 = V_max / Z_mag  # ≈ 0.0805 A
        V_Rm = I_0 * R   # 9.66 V
        V_Lm = I_0 * X_L # 4.55 V
        V_Cm = I_0 * X_C # 11.7 V

        # === Circuit (upper half) - start as AC + resistor like RMS2 ===
        circuit_center = np.array([0, 1.75, 0])
        wire_length = 5
        wire_spacing = 3.0
        wire_y_top = circuit_center[1] + wire_spacing / 2
        wire_y_bottom = circuit_center[1] - wire_spacing / 2
        wire_x_left = circuit_center[0] - wire_length / 2
        wire_x_right = circuit_center[0] + wire_length / 2

        ac_source_position = np.array([wire_x_left, circuit_center[1], 0])
        resistor_position = np.array([wire_x_right, circuit_center[1], 0])
        ac_source_radius = 0.4
        resistor_width = 0.4
        resistor_height = 0.8

        # AC source symbol
        ac_source_circle = Circle(radius=ac_source_radius, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        ac_source_circle.move_to(ac_source_position)
        ac_source_circle.fix_in_frame()
        wave_pts = []
        for i in range(50):
            t = i / 49
            x = (t - 0.5) * ac_source_radius * 1.6
            y = 0.5 * ac_source_radius * np.sin(2 * PI * t)
            wave_pts.append([x, y, 0])
        ac_source_wave = VMobject()
        ac_source_wave.set_points_as_corners(wave_pts)
        ac_source_wave.set_stroke(color=TEAL, width=4)
        ac_source_wave.move_to(ac_source_position)
        ac_source_wave.fix_in_frame()
        ac_source_symbol = VGroup(ac_source_circle, ac_source_wave)

        # Wires: full top and bottom
        top_wire = Line(np.array([wire_x_left, wire_y_top, 0]), np.array([wire_x_right, wire_y_top, 0]), stroke_color=WHITE, stroke_width=3)
        top_wire.fix_in_frame()
        bottom_wire = Line(np.array([wire_x_left, wire_y_bottom, 0]), np.array([wire_x_right, wire_y_bottom, 0]), stroke_color=WHITE, stroke_width=3)
        bottom_wire.fix_in_frame()
        right_connector_top = Line(np.array([wire_x_right, wire_y_top, 0]), np.array([wire_x_right, resistor_position[1] + resistor_height/2, 0]), stroke_color=WHITE, stroke_width=3)
        right_connector_top.fix_in_frame()
        right_connector_bottom = Line(np.array([wire_x_right, resistor_position[1] - resistor_height/2, 0]), np.array([wire_x_right, wire_y_bottom, 0]), stroke_color=WHITE, stroke_width=3)
        right_connector_bottom.fix_in_frame()
        left_connector_top = Line(np.array([wire_x_left, wire_y_top, 0]), np.array([wire_x_left, ac_source_position[1] + ac_source_radius, 0]), stroke_color=WHITE, stroke_width=3)
        left_connector_top.fix_in_frame()
        left_connector_bottom = Line(np.array([wire_x_left, ac_source_position[1] - ac_source_radius, 0]), np.array([wire_x_left, wire_y_bottom, 0]), stroke_color=WHITE, stroke_width=3)
        left_connector_bottom.fix_in_frame()

        def make_resistor():
            return VGroup(
                Line(np.array([-resistor_width/2, -resistor_height/2, 0]), np.array([resistor_width/2, -resistor_height/2, 0]), stroke_color=WHITE, stroke_width=2),
                Line(np.array([-resistor_width/2, resistor_height/2, 0]), np.array([resistor_width/2, resistor_height/2, 0]), stroke_color=WHITE, stroke_width=2),
                Line(np.array([-resistor_width/2, -resistor_height/2, 0]), np.array([-resistor_width/2, resistor_height/2, 0]), stroke_color=WHITE, stroke_width=2),
                Line(np.array([resistor_width/2, -resistor_height/2, 0]), np.array([resistor_width/2, resistor_height/2, 0]), stroke_color=WHITE, stroke_width=2)
            )
        resistor = make_resistor()
        resistor.move_to(resistor_position)
        resistor.fix_in_frame()

        loop_wires = VGroup(top_wire, bottom_wire, right_connector_top, right_connector_bottom, left_connector_top, left_connector_bottom)

        # === Graph (lower half) - one cycle 0 to 2π ===
        graph_center = np.array([0, -2, 0])
        axes = Axes(
            x_range=[0, 2*PI, PI/2],
            y_range=[-14, 14, 2],
            width=6,
            height=3.5,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        axes.move_to(graph_center)
        axes.fix_in_frame()
        x_label = Tex(r"t", font_size=36, color=WHITE).next_to(axes.x_axis.get_end(), DOWN, buff=0.1)
        x_label.fix_in_frame()
        y_label = TexText(r"$V,I$", font_size=36, color=WHITE, t2c={"V": TEAL, "I": RED_A})
        y_label.next_to(axes.y_axis.get_end(), LEFT, buff=0.1)#.shift(0.1*UP)
        y_label.fix_in_frame()

        def voltage_func(t):
            return V_max * np.sin(t)  # 12 sin(ωt) V
        # Resistive only: I = 12/120 = 0.1 A; scale ×100 for visibility on same axes
        def current_func(t):
            return (V_max / 160.0) * 100.0 * np.sin(t)  # 10 sin(t) in "0.01 A" units  # simple resistive

        voltage_curve = axes.get_graph(voltage_func, x_range=[0, 2*PI], color=TEAL, stroke_width=4)
        voltage_curve.fix_in_frame()
        current_curve = axes.get_graph(current_func, x_range=[0, 2*PI], color=RED_A, stroke_width=4)
        current_curve.fix_in_frame()

        origin = axes.coords_to_point(0, 0)
        voltage_dot = GlowDot(radius=0.3, color=TEAL, glow_factor=3.0)
        voltage_dot.move_to(origin)
        voltage_dot.fix_in_frame()
        current_dot = GlowDot(radius=0.3, color=RED_A, glow_factor=3.0)
        current_dot.move_to(origin)
        current_dot.fix_in_frame()
        voltage_trail = TracingTail(voltage_dot, time_traced=3.0, stroke_width=(0, 5), stroke_opacity=(0, 1))
        voltage_trail.fix_in_frame()
        current_trail = TracingTail(current_dot, time_traced=3.0, stroke_width=(0, 5), stroke_opacity=(0, 1))
        current_trail.fix_in_frame()

        time_tracker = ValueTracker(0.0)
        omega_anim = 2*PI / 8.0
        prev_t = [0.0]
        prev_t_i = [0.0]

        def update_v_i_dots(mob, dt):
            time_tracker.increment_value(dt)
            t = (omega_anim * time_tracker.get_value()) % (2*PI)
            V = voltage_func(t)
            I = current_func(t)
            voltage_dot.move_to(axes.coords_to_point(t, V))
            current_dot.move_to(axes.coords_to_point(t, I))
            if prev_t[0] > 2*PI - 0.5 and t < 0.5:
                voltage_trail.traced_points = []
                voltage_trail.time = 0.0
                voltage_trail.set_points_as_corners([voltage_dot.get_center()])
            if prev_t_i[0] > 2*PI - 0.5 and t < 0.5:
                current_trail.traced_points = []
                current_trail.time = 0.0
                current_trail.set_points_as_corners([current_dot.get_center()])
            prev_t[0] = t
            prev_t_i[0] = t

        # --- 1. Fade in circuit and graph together ---
        self.play(
            DrawBorderThenFill(axes),
            DrawBorderThenFill(x_label),
            DrawBorderThenFill(y_label),
            run_time=1
        )  # ⏱️ t = 0:00.00
        self.play(
            FadeIn(voltage_curve),
            FadeIn(current_curve),
            run_time=1
        )  # ⏱️ t = 0:01.00
        self.add(voltage_trail, current_trail)
        self.play(FadeIn(voltage_dot), FadeIn(current_dot), run_time=1)  # ⏱️ t = 0:02.00
        updater_dummy = Dot().set_opacity(0)
        self.add(updater_dummy)
        updater_dummy.add_updater(update_v_i_dots)
        # One cycle ≈ 8 s
        self.wait(10)  # ⏱️ t = 0:03.00
        self.play(
            DrawBorderThenFill(ac_source_symbol),
            DrawBorderThenFill(loop_wires),
            DrawBorderThenFill(resistor),
            run_time=2
        )  # ⏱️ t = 0:13.00
        self.wait(4)  # ⏱️ t = 0:15.00

        # --- 2. Fade out V and I curves, transform circuit to RLC ---
        updater_dummy.clear_updaters()
        voltage_dot.clear_updaters()
        self.remove(voltage_trail, current_trail)
        self.play(
            FadeOut(voltage_dot),
            FadeOut(current_dot),
            FadeOut(voltage_curve),
            FadeOut(current_curve),
            run_time=1
        )  # ⏱️ t = 0:19.00

        # RLC circuit: gap in top wire (capacitor), gap in bottom (inductor)
        cap_center_x = circuit_center[0] 
        ind_center_x = circuit_center[0]
        cap_gap = 0.3
        ind_gap = 1
        plate_h = 0.5
        # Top wire split with capacitor: two vertical parallel plates centered on the top wire
        top_wire_left = Line(np.array([wire_x_left, wire_y_top, 0]), np.array([cap_center_x - cap_gap/2, wire_y_top, 0]), stroke_color=WHITE, stroke_width=3)
        top_wire_left.fix_in_frame()
        top_wire_right = Line(np.array([cap_center_x + cap_gap/2, wire_y_top, 0]), np.array([wire_x_right, wire_y_top, 0]), stroke_color=WHITE, stroke_width=3)
        top_wire_right.fix_in_frame()
        cap_line1 = Line(
            np.array([cap_center_x - cap_gap/2, wire_y_top - plate_h/2, 0]),
            np.array([cap_center_x - cap_gap/2, wire_y_top + plate_h/2, 0]),
            stroke_color=WHITE, stroke_width=3
        )
        cap_line1.fix_in_frame()
        cap_line2 = Line(
            np.array([cap_center_x + cap_gap/2, wire_y_top - plate_h/2, 0]),
            np.array([cap_center_x + cap_gap/2, wire_y_top + plate_h/2, 0]),
            stroke_color=WHITE, stroke_width=3
        )
        cap_line2.fix_in_frame()
        capacitor = Group(cap_line1, cap_line2)

        # Bottom wire split with inductor: curly coil (semicircular arcs along the wire)
        ind_r = ind_gap / 6
        bottom_wire_left = Line(np.array([wire_x_left, wire_y_bottom, 0]), np.array([ind_center_x - ind_gap/2, wire_y_bottom, 0]), stroke_color=WHITE, stroke_width=3)
        bottom_wire_left.fix_in_frame()
        bottom_wire_right = Line(np.array([ind_center_x + ind_gap/2, wire_y_bottom, 0]), np.array([wire_x_right, wire_y_bottom, 0]), stroke_color=WHITE, stroke_width=3)
        bottom_wire_right.fix_in_frame()
        arc_centers = [
            np.array([ind_center_x - ind_gap/2 + ind_r, wire_y_bottom, 0]),
            np.array([ind_center_x, wire_y_bottom, 0]),
            np.array([ind_center_x + ind_gap/2 - ind_r, wire_y_bottom, 0]),
        ]
        arcs = []
        for i, ac in enumerate(arc_centers):
            # Alternate: first and third bulge down (start_angle=PI), second bulges up (start_angle=0)
            start_angle = 0
            arc = Arc(start_angle=start_angle, angle=PI, radius=ind_r, n_components=12, arc_center=ac)
            arc.set_stroke(WHITE, width=3)
            arc.fix_in_frame()
            arcs.append(arc)
        inductor = Group(*arcs)

        self.play(
            UnDrawBorderThenFadeFill(top_wire),
            UnDrawBorderThenFadeFill(bottom_wire),
            run_time=2
        )  # ⏱️ t = 0:20.00
        # self.add(top_wire_left, top_wire_right, capacitor, bottom_wire_left, bottom_wire_right, inductor)
        self.play(
            DrawBorderThenFill(top_wire_left),
            DrawBorderThenFill(top_wire_right),
            DrawBorderThenFillVGroup(capacitor, run_time=1.0),
            run_time=1.0
        )  # ⏱️ t = 0:22.00
        self.play(
            DrawBorderThenFill(bottom_wire_left),
            DrawBorderThenFill(bottom_wire_right),
            DrawBorderThenFillVGroup(inductor, run_time=1.0),
            run_time=1.0
        )  # ⏱️ t = 0:23.00
        self.wait(1)  # ⏱️ t = 0:24.00

        # Labels to the right of components (circuit)
        v_c_label = TexText(r"$V_C$", font_size=32, color=TEAL, t2c={r"V_C": TEAL})
        v_c_label.next_to(capacitor, DOWN, buff=0.1)
        v_c_label.fix_in_frame()
        self.play(FadeIn(v_c_label), run_time=1)  # ⏱️ t = 0:25.00
        self.wait(0.5)  # ⏱️ t = 0:26.00
        # V_C curve: lags current by 90° → v_C = V_Cm sin(ωt + φ - π/2)
        def v_c_func(t):
            return V_Cm * np.sin(t + phi - PI/2)
        v_c_curve = axes.get_graph(v_c_func, x_range=[0, 2*PI], color=TEAL, stroke_width=4)
        v_c_curve.fix_in_frame()
        v_c_graph_label = TexText(r"$V_C$", font_size=28, color=TEAL, t2c={r"V_C": TEAL})
        v_c_graph_label.next_to(axes.coords_to_point(2*PI, v_c_func(2*PI)), RIGHT, buff=0.12)
        v_c_graph_label.fix_in_frame()
        self.play(FadeIn(v_c_curve), FadeIn(v_c_graph_label), run_time=1.0)  # ⏱️ t = 0:26.50
        self.wait(0.5)  # ⏱️ t = 0:27.50

        v_r_label = TexText(r"$V_R$", font_size=32, color=TEAL, t2c={r"V_R": TEAL})
        v_r_label.next_to(resistor, RIGHT, buff=0.25)
        v_r_label.fix_in_frame()
        self.play(FadeIn(v_r_label), run_time=1)  # ⏱️ t = 0:28.00
        self.wait(0.5)  # ⏱️ t = 0:29.00
        def v_r_func(t):
            return V_Rm * np.sin(t + phi)
        v_r_curve = axes.get_graph(v_r_func, x_range=[0, 2*PI], color=TEAL, stroke_width=4)
        v_r_curve.fix_in_frame()
        v_r_graph_label = TexText(r"$V_R$", font_size=28, color=TEAL, t2c={r"V_R": TEAL})
        v_r_graph_label.next_to(axes.coords_to_point(2*PI, v_r_func(2*PI)), RIGHT, buff=0.12)
        v_r_graph_label.fix_in_frame()
        self.play(FadeIn(v_r_curve), FadeIn(v_r_graph_label), run_time=1.0)  # ⏱️ t = 0:29.50
        self.wait(0.5)  # ⏱️ t = 0:30.50

        v_l_label = TexText(r"$V_L$", font_size=32, color=TEAL, t2c={r"V_L": TEAL})
        v_l_label.next_to(inductor, UP, buff=0.1)
        v_l_label.fix_in_frame()
        self.play(FadeIn(v_l_label), run_time=1)  # ⏱️ t = 0:31.00
        self.wait(0.5)  # ⏱️ t = 0:32.00
        def v_l_func(t):
            return V_Lm * np.sin(t + phi + PI/2)
        v_l_curve = axes.get_graph(v_l_func, x_range=[0, 2*PI], color=TEAL, stroke_width=4)
        v_l_curve.fix_in_frame()
        v_l_graph_label = TexText(r"$V_L$", font_size=28, color=TEAL, t2c={r"V_L": TEAL})
        v_l_graph_label.next_to(axes.coords_to_point(2*PI, v_l_func(2*PI)), RIGHT, buff=0.12).shift(0.1*DOWN)
        v_l_graph_label.fix_in_frame()
        self.play(FadeIn(v_l_curve), FadeIn(v_l_graph_label), run_time=1.0)  # ⏱️ t = 0:32.50
        self.wait(11.5)  # ⏱️ t = 0:33.50

        # V_AC = V_C + V_R + V_L (purple)
        v_ac_eq = Tex(r"V_{\mathrm{AC}}", font_size=36, color=WHITE, t2c={r"V_{\mathrm{AC}}": PURPLE, r"V_C": TEAL, r"V_R": TEAL, r"V_L": TEAL})
        v_ac_eq.next_to(ac_source_symbol, RIGHT, buff=0.1)
        v_ac_eq.fix_in_frame()
        v_ac_eq2 = Tex(r"= V_C + V_R + V_L", font_size=36, color=WHITE, t2c={r"V_{\mathrm{AC}}": PURPLE, r"V_C": TEAL, r"V_R": TEAL, r"V_L": TEAL})
        v_ac_eq2.next_to(v_ac_eq, RIGHT, buff=0.1)
        v_ac_eq2.fix_in_frame()
        self.play(FadeIn(v_ac_eq2), run_time=1.0)  # ⏱️ t = 0:45.00
        self.wait(1)  # ⏱️ t = 0:46.00

        def v_ac_func(t):
            return v_c_func(t) + v_r_func(t) + v_l_func(t)
        v_ac_curve = axes.get_graph(v_ac_func, x_range=[0, 2*PI], color=PURPLE, stroke_width=4)
        v_ac_curve.fix_in_frame()
        self.play(FadeIn(v_ac_curve), FadeIn(v_ac_eq), run_time=1.0)  # ⏱️ t = 0:47.00
        self.wait(10)  # ⏱️ t = 0:48.00
        # Equation text next to each V label on the graph (= ... for each curve)
        eq_font = 26
        eq_c = Tex(r"= 11.7 \sin(\omega t + 36.6^\circ - 90^\circ)", font_size=eq_font, color=TEAL)
        eq_c.next_to(v_c_graph_label, RIGHT, buff=0.08)
        eq_c.fix_in_frame()
        eq_r = Tex(r"= 9.66 \sin(\omega t + 36.6^\circ)", font_size=eq_font, color=TEAL)
        eq_r.next_to(v_r_graph_label, RIGHT, buff=0.08)
        eq_r.fix_in_frame()
        eq_l = Tex(r"= 4.55 \sin(\omega t + 36.6^\circ + 90^\circ)", font_size=eq_font, color=TEAL)
        eq_l.next_to(v_l_graph_label, RIGHT, buff=0.08)
        eq_l.fix_in_frame()
        self.play(FadeInByLetter(eq_c), FadeInByLetter(eq_r), FadeInByLetter(eq_l), run_time=2.0)  # ⏱️ t = 0:58.00
        self.wait(6)  # ⏱️ t = 1:00.00

        # Large } to the right of the three equations, then V_AC = 12 sin(ωt)
        eq_group = Group(eq_c, eq_r, eq_l)
        brace = Tex(r"\}", font_size=80)
        brace.stretch_to_fit_height(eq_group.get_height() * 1.3)
        brace.next_to(eq_group, RIGHT, buff=0.12)
        brace.fix_in_frame()
        v_ac_sum_eq = Tex(r"= 12 \sin(\omega t)", font_size=36, color=PURPLE, t2c={r"V_{\mathrm{AC}}": PURPLE})
        v_ac_sum_eq.next_to(v_ac_eq2, DOWN, buff=0.2).shift(0.35*LEFT)
        v_ac_sum_eq.fix_in_frame()
        self.play(FadeInByLetter(v_ac_sum_eq), run_time=2.0)  # ⏱️ t = 1:06.00
        self.wait(4.0)  # ⏱️ t = 1:08.00
        self.play(
            FadeOut(eq_c), FadeOut(eq_r), FadeOut(eq_l),
            FadeOut(v_ac_sum_eq),
            run_time=2
        )  # ⏱️ t = 1:12.00
        self.wait(2)  # ⏱️ t = 1:14.00

        # Glowdots and tails for all four curves, animate one cycle then remove
        curves_info = [
            (v_c_func, TEAL, "V_C"),
            (v_r_func, TEAL, "V_R"),
            (v_l_func, TEAL, "V_L"),
            (v_ac_func, PURPLE, "V_AC"),
        ]
        dots_list = []
        trails_list = []
        for func, color, _ in curves_info:
            d = GlowDot(radius=0.22, color=color, glow_factor=3.0)
            d.move_to(axes.coords_to_point(0, func(0)))
            d.fix_in_frame()
            tr = TracingTail(d, time_traced=2.5, stroke_width=(0, 4), stroke_opacity=(0, 1))
            tr.fix_in_frame()
            dots_list.append(d)
            trails_list.append(tr)
        prev_ts = [[0.0] for _ in curves_info]
        def update_all_four(mob, dt):
            time_tracker.increment_value(dt)
            t = (omega_anim * time_tracker.get_value()) % (2*PI)
            for i, (func, _, _) in enumerate(curves_info):
                dots_list[i].move_to(axes.coords_to_point(t, func(t)))
                if prev_ts[i][0] > 2*PI - 0.5 and t < 0.5:
                    trails_list[i].traced_points = []
                    trails_list[i].time = 0.0
                    trails_list[i].set_points_as_corners([dots_list[i].get_center()])
                prev_ts[i][0] = t
        time_tracker.set_value(0.0)
        for tr in trails_list:
            tr.traced_points = []
            tr.time = 0.0
            tr.set_points_as_corners([dots_list[0].get_center()])
        for i, d in enumerate(dots_list):
            trails_list[i].set_points_as_corners([d.get_center()])
        self.add(*trails_list, *dots_list)
        updater_dummy.add_updater(update_all_four)
        self.wait(8)  # ⏱️ t = 1:16.00
        updater_dummy.clear_updaters()
        self.play(*[FadeOut(d) for d in dots_list], run_time=1)  # ⏱️ t = 1:24.00
        self.remove(*trails_list)
        self.wait(1)  # ⏱️ t = 1:25.00

        # --- 3. Shift graph 1.5 RIGHT, add Argand diagram to the left ---
        graph_group = Group(
            axes, x_label, y_label,
            v_c_curve, v_r_curve, v_l_curve, v_ac_curve,
            v_c_graph_label, v_r_graph_label, v_l_graph_label
        )
        self.play(graph_group.animate.shift(RIGHT * 1.5), run_time=1.0)  # ⏱️ t = 1:26.00

        # Argand: same height as graph (4), width = 4. y-axis = real = voltage (same scale as graph) so connector lines stay horizontal.
        argand_size = 3.5
        argand_axes = Axes(
            x_range=[-14, 14, 4],
            y_range=[-14, 14, 4],
            width=argand_size,
            height=argand_size,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        argand_center = np.array([axes.get_left()[0] - argand_size/2 - 1.2, axes.get_center()[1], 0])
        argand_axes.move_to(argand_center)
        argand_axes.fix_in_frame()
        self.add(argand_axes)
        self.play(DrawBorderThenFill(argand_axes), run_time=2.0)  # ⏱️ t = 1:27.00

        # Phasor for V(t)=A*sin(ωt+φ0): tip (x,y)=(A*cos(θ), A*sin(θ)) with θ=t+φ0 so V(t) is y; at t=0 supply lies on +x. phase0 = -φ0.
        phase_v_r = -phi       # v_R = V_Rm sin(t+φ)
        phase_v_l = -phi - PI/2  # v_L = V_Lm sin(t+φ+π/2)
        phase_v_c = -phi + PI/2  # v_C = V_Cm sin(t+φ-π/2)

        def get_phasor_arrow(amplitude, phase0, t_val, color):
            v_t = amplitude * np.sin(t_val - phase0)  # phase0 = -φ0 so this is sin(t+φ0)
            x_coord = amplitude * np.cos(t_val - phase0)  # +cos so phasor on +x at t=0, rotates anticlockwise
            tip = argand_axes.coords_to_point(x_coord, v_t)
            orig = argand_axes.coords_to_point(0, 0)
            return Arrow(orig, tip, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.25).set_color(color)

        phasor_v_c = get_phasor_arrow(V_Cm, phase_v_c, 0, TEAL)
        phasor_v_r = get_phasor_arrow(V_Rm, phase_v_r, 0, TEAL)
        phasor_v_l = get_phasor_arrow(V_Lm, phase_v_l, 0, TEAL)
        phasor_v_c.fix_in_frame()
        phasor_v_r.fix_in_frame()
        phasor_v_l.fix_in_frame()
        self.wait(2.5)  # ⏱️ t = 1:29.00
        phasor_text = TexText(r"Phasors",font_size=36).next_to(argand_axes,UP,buff=0.3)
        phasor_text_underline = Underline(phasor_text,buff=0.1)
        # Highlight each curve and fade in corresponding phasor
        self.play(Indicate(v_c_curve, color=YELLOW), run_time=1.5)  # ⏱️ t = 1:31.50
        self.play(DrawBorderThenFill(phasor_v_c), run_time=1)  # ⏱️ t = 1:33.00
        self.wait(1)  # ⏱️ t = 1:34.00
        self.play(DrawBorderThenFill(phasor_text),FadeIn(phasor_text_underline))  # ⏱️ t = 1:35.00
        self.wait(0.5)  # ⏱️ t = 1:36.00
        self.play(Indicate(v_r_curve, color=YELLOW), run_time=1.5)  # ⏱️ t = 1:36.50
        self.play(DrawBorderThenFill(phasor_v_r), run_time=1)  # ⏱️ t = 1:38.00
        self.wait(0.5)  # ⏱️ t = 1:39.00
        self.play(Indicate(v_l_curve, color=YELLOW), run_time=1.5)  # ⏱️ t = 1:39.50
        self.play(DrawBorderThenFill(phasor_v_l), run_time=1)  # ⏱️ t = 1:41.00
        # self.wait(0.5)

        # Static glowdots at start of each curve (t=0) + static lines to phasor tips
        orig = argand_axes.coords_to_point(0, 0)
        tip_c0 = phasor_v_c.get_end()
        tip_r0 = phasor_v_r.get_end()
        tip_l0 = phasor_v_l.get_end()
        dot_v_c = GlowDot(radius=0.2, color=TEAL, glow_factor=2.5)
        dot_v_c.move_to(axes.coords_to_point(0, v_c_func(0)))
        dot_v_c.fix_in_frame()
        dot_v_r = GlowDot(radius=0.2, color=TEAL, glow_factor=2.5)
        dot_v_r.move_to(axes.coords_to_point(0, v_r_func(0)))
        dot_v_r.fix_in_frame()
        dot_v_l = GlowDot(radius=0.2, color=TEAL, glow_factor=2.5)
        dot_v_l.move_to(axes.coords_to_point(0, v_l_func(0)))
        dot_v_l.fix_in_frame()
        line_v_c = Line(dot_v_c.get_center(), tip_c0, color=TEAL, stroke_width=1.5, stroke_opacity=0.9)
        line_v_c.fix_in_frame()
        line_v_r = Line(dot_v_r.get_center(), tip_r0, color=TEAL, stroke_width=1.5, stroke_opacity=0.9)
        line_v_r.fix_in_frame()
        line_v_l = Line(dot_v_l.get_center(), tip_l0, color=TEAL, stroke_width=1.5, stroke_opacity=0.9)
        line_v_l.fix_in_frame()
        # self.add(line_v_c, line_v_r, line_v_l)
        self.play(FadeIn(line_v_c),FadeIn(line_v_r),FadeIn(line_v_l),FadeIn(dot_v_c), FadeIn(dot_v_r), FadeIn(dot_v_l), run_time=1)  # ⏱️ t = 1:42.00
        self.wait(1)  # ⏱️ t = 1:43.00
        self.play(FadeOut(line_v_c), FadeOut(line_v_r), FadeOut(line_v_l), FadeOut(dot_v_c), FadeOut(dot_v_r), FadeOut(dot_v_l), run_time=1)  # ⏱️ t = 1:44.00

        # Move second arrow to tip of first, third arrow to tip of second (tip-to-tail)
        tip_sum = tip_c0 + (tip_r0 - orig) + (tip_l0 - orig)
        phasor_v_r_tt = Arrow(
            tip_c0, tip_c0 + (tip_r0 - orig),
            buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.25
        ).set_color(TEAL).fix_in_frame()
        phasor_v_l_tt = Arrow(
            tip_c0 + (tip_r0 - orig), tip_sum,
            buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.25
        ).set_color(TEAL).fix_in_frame()
        phasor_v_r_back = phasor_v_r.copy()
        phasor_v_l_back = phasor_v_l.copy()

        self.play(
            Transform(phasor_v_r, phasor_v_r_tt),
            run_time=1
        )  # ⏱️ t = 1:45.00
        # self.wait(1)
        self.play(
            Transform(phasor_v_l, phasor_v_l_tt),
            run_time=1
        )  # ⏱️ t = 1:46.00

        # Fourth arrow (purple): from origin to tip of third = V_AC phasor
        phasor_v_ac = Arrow(
            orig, tip_sum,
            buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.25
        ).set_color(PURPLE).fix_in_frame()
        self.play(DrawBorderThenFill(phasor_v_ac), run_time=1.5)  # ⏱️ t = 1:47.00

        # Static glowdot and line from tip of purple vector to start of V_AC curve on graph
        curve_start = axes.coords_to_point(0, v_ac_func(0))
        dot_v_ac = GlowDot(radius=0.2, color=PURPLE, glow_factor=2.5)
        dot_v_ac.move_to(curve_start)
        dot_v_ac.fix_in_frame()
        line_v_ac = Line(tip_sum, curve_start, color=PURPLE, stroke_width=1.5, stroke_opacity=0.9)
        line_v_ac.fix_in_frame()
        self.play(FadeIn(dot_v_ac), FadeIn(line_v_ac), run_time=1)  # ⏱️ t = 1:48.50
        self.wait(1)  # ⏱️ t = 1:49.50
        self.play(FadeOut(line_v_ac), FadeOut(dot_v_ac), run_time=1)  # ⏱️ t = 1:50.50

        # Animate the three phasors back to their previous positions (all at origin)
        self.play(
            Transform(phasor_v_l, phasor_v_l_back),
            run_time=1
        )  # ⏱️ t = 1:51.50
        # self.wait(0.5)
        self.play(
            Transform(phasor_v_r, phasor_v_r_back),
            run_time=1
        )  # ⏱️ t = 1:52.50
        self.wait(0.5)  # ⏱️ t = 1:53.50

        # Fade in horizontal lines from phasor tips and glowdots at start of each curve
        tip_c0 = phasor_v_c.get_end()
        tip_r0 = phasor_v_r.get_end()
        tip_l0 = phasor_v_l.get_end()
        tip_sum0 = phasor_v_ac.get_end()
        dot_rot_c = GlowDot(radius=0.2, color=TEAL, glow_factor=2.5)
        dot_rot_c.move_to(axes.coords_to_point(0, v_c_func(0)))
        dot_rot_c.fix_in_frame()
        dot_rot_r = GlowDot(radius=0.2, color=TEAL, glow_factor=2.5)
        dot_rot_r.move_to(axes.coords_to_point(0, v_r_func(0)))
        dot_rot_r.fix_in_frame()
        dot_rot_l = GlowDot(radius=0.2, color=TEAL, glow_factor=2.5)
        dot_rot_l.move_to(axes.coords_to_point(0, v_l_func(0)))
        dot_rot_l.fix_in_frame()
        dot_rot_ac = GlowDot(radius=0.2, color=PURPLE, glow_factor=2.5)
        dot_rot_ac.move_to(axes.coords_to_point(0, v_ac_func(0)))
        dot_rot_ac.fix_in_frame()
        line_rot_c = Line(tip_c0, dot_rot_c.get_center(), color=TEAL, stroke_width=1.5, stroke_opacity=0.9)
        line_rot_c.fix_in_frame()
        line_rot_r = Line(tip_r0, dot_rot_r.get_center(), color=TEAL, stroke_width=1.5, stroke_opacity=0.9)
        line_rot_r.fix_in_frame()
        line_rot_l = Line(tip_l0, dot_rot_l.get_center(), color=TEAL, stroke_width=1.5, stroke_opacity=0.9)
        line_rot_l.fix_in_frame()
        line_rot_ac = Line(tip_sum0, dot_rot_ac.get_center(), color=PURPLE, stroke_width=1.5, stroke_opacity=0.9)
        line_rot_ac.fix_in_frame()
        self.play(
            FadeIn(line_rot_c), FadeIn(line_rot_r), FadeIn(line_rot_l), FadeIn(line_rot_ac),
            FadeIn(dot_rot_c), FadeIn(dot_rot_r), FadeIn(dot_rot_l), FadeIn(dot_rot_ac),
            run_time=1
        )  # ⏱️ t = 1:54.00
        # self.wait(0.5)

        # One full rotation over 8 s: phasors rotate, glowdots move along curves, lines track
        time_tracker = ValueTracker(0.0)

        def update_phasors_dots_lines(mob, dt):
            t = time_tracker.get_value()
            vc_t = v_c_func(t)
            vr_t = v_r_func(t)
            vl_t = v_l_func(t)
            vac_t = v_ac_func(t)
            x_c = V_Cm * np.cos(t - phase_v_c)
            x_r = V_Rm * np.cos(t - phase_v_r)
            x_l = V_Lm * np.cos(t - phase_v_l)
            tip_c = argand_axes.coords_to_point(x_c, vc_t)
            tip_r = argand_axes.coords_to_point(x_r, vr_t)
            tip_l = argand_axes.coords_to_point(x_l, vl_t)
            tip_sum_t = orig + (tip_c - orig) + (tip_r - orig) + (tip_l - orig)
            phasor_v_c.put_start_and_end_on(orig, tip_c)
            phasor_v_r.put_start_and_end_on(orig, tip_r)
            phasor_v_l.put_start_and_end_on(orig, tip_l)
            phasor_v_ac.put_start_and_end_on(orig, tip_sum_t)
            dot_rot_c.move_to(axes.coords_to_point(t, vc_t))
            dot_rot_r.move_to(axes.coords_to_point(t, vr_t))
            dot_rot_l.move_to(axes.coords_to_point(t, vl_t))
            dot_rot_ac.move_to(axes.coords_to_point(t, vac_t))
            line_rot_c.put_start_and_end_on(tip_c, dot_rot_c.get_center())
            line_rot_r.put_start_and_end_on(tip_r, dot_rot_r.get_center())
            line_rot_l.put_start_and_end_on(tip_l, dot_rot_l.get_center())
            line_rot_ac.put_start_and_end_on(tip_sum_t, dot_rot_ac.get_center())

        rot_updater = Dot().set_opacity(0)
        rot_updater.add_updater(update_phasors_dots_lines)
        self.add(rot_updater)
        self.play(
            time_tracker.animate.set_value(2 * PI),
            run_time=8.0,
            rate_func=linear
        )  # ⏱️ t = 1:55.00
        rot_updater.clear_updaters()
        self.remove(rot_updater)
        self.wait(3)  # ⏱️ t = 2:03.00

        # 1. Fade out glowdots, lines, and everything on the phasor diagram
        phasor_diagram_group = Group(
            dot_rot_c, dot_rot_r, dot_rot_l, dot_rot_ac,
            line_rot_c, line_rot_r, line_rot_l, line_rot_ac,
            phasor_v_c, phasor_v_r, phasor_v_l, phasor_v_ac,
            phasor_text, phasor_text_underline,
            argand_axes
        )
        self.play(FadeOut(phasor_diagram_group), run_time=0.8)  # ⏱️ t = 2:06.00
        self.wait(0.3)  # ⏱️ t = 2:06.80

        # 2. Fade out the sine wave diagram
        sine_wave_group = Group(
            axes, x_label, y_label,
            v_c_curve, v_r_curve, v_l_curve, v_ac_curve,
            v_c_graph_label, v_r_graph_label, v_l_graph_label
        )
        self.play(FadeOut(sine_wave_group), run_time=0.8)  # ⏱️ t = 2:07.10
        self.wait(0.3)  # ⏱️ t = 2:07.90

        # 3. Fade out the circuit diagram (RLC + labels)
        circuit_group = Group(
            ac_source_symbol, resistor,
            top_wire_left, top_wire_right, bottom_wire_left, bottom_wire_right,
            capacitor, inductor,
            right_connector_top, right_connector_bottom,
            left_connector_top, left_connector_bottom,
            v_c_label, v_r_label, v_l_label,
            v_ac_eq, v_ac_eq2
        )
        self.play(FadeOut(circuit_group), run_time=0.8)  # ⏱️ t = 2:08.20
        self.wait(0.5)  # ⏱️ t = 2:09.00

        # --- Commented out: previous animated dots + rotating phasors for two cycles ---
        # t_tracker = ValueTracker(0.0)
        # def update_phasor_dots_and_arrows(mob, dt):
        #     t_tracker.increment_value(dt)
        #     t = (omega_anim * t_tracker.get_value())
        #     t_loop = t % (2*PI)
        #     vc_t = v_c_func(t_loop)
        #     vr_t = v_r_func(t_loop)
        #     vl_t = v_l_func(t_loop)
        #     dot_v_c.move_to(axes.coords_to_point(t_loop, vc_t))
        #     dot_v_r.move_to(axes.coords_to_point(t_loop, vr_t))
        #     dot_v_l.move_to(axes.coords_to_point(t_loop, vl_t))
        #     x_c = V_Cm * np.cos(t_loop - phase_v_c)
        #     x_r = V_Rm * np.cos(t_loop - phase_v_r)
        #     x_l = V_Lm * np.cos(t_loop - phase_v_l)
        #     orig = argand_axes.coords_to_point(0, 0)
        #     phasor_v_c.put_start_and_end_on(orig, argand_axes.coords_to_point(x_c, vc_t))
        #     phasor_v_r.put_start_and_end_on(orig, argand_axes.coords_to_point(x_r, vr_t))
        #     phasor_v_l.put_start_and_end_on(orig, argand_axes.coords_to_point(x_l, vl_t))
        # phasor_updater = Dot().set_opacity(0)
        # self.add(phasor_updater)
        # phasor_updater.add_updater(update_phasor_dots_and_arrows)
        # self.wait(16.5)  # two cycles ~ 16 s
        # phasor_updater.clear_updaters()
        # self.remove(phasor_updater)
        # self.wait(0.5)


class Phas2(InteractiveScene):
    def construct(self):
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.0), 8.0)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_4_Phasors1/audio/Phasors_2.mp3')

        # Parameters: one cycle, zero phase initially; negative phase shifts for visuals
        A_1_val = 1.5
        omega_val = 1.0
        T_val = 2 * np.pi / omega_val  # 2π
        phi_1_rad = -60 * np.pi / 180  # -60° for phase shift (negative)
        A_2_val = 1.0
        phi_2_rad = -60 * np.pi / 180  # -60° for second curve (negative)
        tick_ht = 0.12  # end ticks for measure lines

        # --- 1. Fade in y vs t graph and axis labels ---
        axes = Axes(
            x_range=[0, 2*PI, PI/2],
            y_range=[-2.2, 2.2, 0.5],
            width=6,
            height=3.5,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        axes.move_to(ORIGIN)
        axes.fix_in_frame()
        x_label = Tex(r"t", font_size=36, color=WHITE).next_to(axes.x_axis.get_end(), DOWN, buff=0.1)
        x_label.fix_in_frame()
        y_label = Tex(r"f(t)", font_size=36, color=WHITE).next_to(axes.y_axis.get_end(), LEFT, buff=0.15)
        y_label.fix_in_frame()
        try:
            y_label.set_color_by_tex("f", TEAL)
        except Exception:
            y_label.set_color(TEAL)
        self.play(DrawBorderThenFill(axes), run_time=1.5)  # ⏱️ t = 0:00.00
        self.play(FadeIn(x_label), FadeIn(y_label), run_time=1)  # ⏱️ t = 0:01.50
        # --- 2. Fade in simple sine wave, zero phase: f(t) = A_1 sin(ωt)
        def f_func(t):
            return A_1_val * np.sin(omega_val * t)
        curve = axes.get_graph(f_func, x_range=[0, 2*PI], color=TEAL, stroke_width=4)
        curve.fix_in_frame()
        self.play(FadeIn(curve), run_time=1.5)  # ⏱️ t = 0:02.50
        self.wait(4)  # ⏱️ t = 0:04.00

        # --- 3. Vertical measure line (|----|) from x-axis to first peak; label A_1
        peak_t = PI / 2  # first peak at ωt = π/2 => t = π/2 when ω=1
        peak_pt = axes.coords_to_point(peak_t, A_1_val)
        axis_pt = axes.coords_to_point(peak_t, 0)
        line_A1 = MeasureLine(start=axis_pt, end=peak_pt, tick_height=tick_ht, color=WHITE)
        line_A1.set_stroke(width=2)
        line_A1.fix_in_frame()
        label_A1 = Tex(r"A_1", font_size=32, color=YELLOW).next_to(line_A1, RIGHT, buff=0.12)
        label_A1.fix_in_frame()
        self.play(DrawBorderThenFill(line_A1), run_time=1)  # ⏱️ t = 0:08.00
        self.play(FadeIn(label_A1), run_time=0.75)  # ⏱️ t = 0:09.00
        self.wait(0.5)  # ⏱️ t = 0:09.75
        # --- 4. Horizontal measure line (|----|) below x-axis; T = 2π/ω below
        start_pt = axes.coords_to_point(0, 0)
        end_pt = axes.coords_to_point(2*PI, 0)
        below_y = axes.coords_to_point(0, 0)[1] - 0.35
        line_T_start = np.array([start_pt[0], below_y, 0])
        line_T_end = np.array([end_pt[0], below_y, 0])
        line_T = MeasureLine(start=line_T_start, end=line_T_end, tick_height=tick_ht, color=WHITE)
        line_T.set_stroke(width=2)
        line_T.fix_in_frame()
        period_label = Tex(r"T = \frac{2\pi}{\omega}", font_size=28, color=WHITE)
        period_label.next_to(line_T, DOWN, buff=0.15)
        period_label.fix_in_frame()
        self.play(DrawBorderThenFill(line_T), run_time=1)  # ⏱️ t = 0:10.25
        self.play(FadeIn(period_label), run_time=0.75)  # ⏱️ t = 0:11.25
        self.wait(1)  # ⏱️ t = 0:12.00

        # --- 5. Equation f(t) = A_1 sin(ωt) to the right; move A_1 and ω into it; f in TEAL
        eq_full = Tex(r"f(t) = A_1 \sin(\omega t)", font_size=36, color=WHITE, t2c={r"f": TEAL})
        eq_full.next_to(axes, RIGHT, buff=0.8)
        eq_full.fix_in_frame()
        pos_A1_in_eq = eq_full.get_part_by_tex("A_1").get_center().copy()
        pos_omega_in_eq = eq_full.get_part_by_tex(r"\omega").get_center().copy()
        eq_full.get_part_by_tex("A_1").set_opacity(0)
        eq_full.get_part_by_tex(r"\omega").set_opacity(0)

        omega_moving = period_label.get_part_by_tex(r"\omega").copy()
        omega_moving.fix_in_frame()
        self.add(omega_moving)

        # Move A_1 and omega into equation (period label already gone; omega_moving is the copy we keep)
        self.play(
            FadeOut(line_A1),
            FadeOut(line_T),
            FadeOut(period_label),
            label_A1.animate.move_to(pos_A1_in_eq),
            omega_moving.animate.move_to(pos_omega_in_eq),
            run_time=1.5
        )  # ⏱️ t = 0:13.00
        self.play(FadeIn(eq_full))  # ⏱️ t = 0:14.50

        # Rest of equation is already visible; moved A_1 and omega fill the gaps (no duplicate)
        self.wait(3.5)  # ⏱️ t = 0:15.50

        # --- 6. X-axis extends rightwards (y-axis and origin stay fixed); x_range scales proportionally; t label moves with tip ---
        origin_fix = axes.coords_to_point(0, 0)  # keep this screen position for the origin
        axes_ext = Axes(
            x_range=[0, 6*PI, PI],   # 3x range to match 3x width
            y_range=[-2.2, 2.2, 0.5],
            width=18,                 # 3x original 6
            height=3.5,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        axes_ext.shift(origin_fix - axes_ext.coords_to_point(0, 0))
        axes_ext.fix_in_frame()
        # self.play( run_time=0.4)
        # self.add(axes_ext)
        self.play(FadeOut(axes), FadeOut(curve),
            DrawBorderThenFill(axes_ext),
            x_label.animate.next_to(axes_ext.x_axis.get_end(), DOWN, buff=0.1),
            run_time=1
        )  # ⏱️ t = 0:19.00
        curve_ext = axes_ext.get_graph(f_func, x_range=[0, 6*PI], color=TEAL, stroke_width=4)
        curve_ext.fix_in_frame()
        # self.add(curve_ext)
        self.play(FadeIn(curve_ext), run_time=1)  # ⏱️ t = 0:20.00
        self.wait(1.0)  # ⏱️ t = 0:21.00
        self.play(FadeOut(curve_ext), run_time=0.75)  # ⏱️ t = 0:22.00

        # --- 7. Axis back to original length (same origin); t label back with tip ---
        axes_orig = Axes(
            x_range=[0, 2*PI, PI/2],
            y_range=[-2.2, 2.2, 0.5],
            width=6,
            height=3.5,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        axes_orig.shift(origin_fix - axes_orig.coords_to_point(0, 0))
        axes_orig.fix_in_frame()
        # self.play(, run_time=0.4)
        # self.add(axes_orig)
        self.play(
            FadeOut(axes_ext),
            FadeIn(axes_orig),
            x_label.animate.next_to(axes_orig.x_axis.get_end(), DOWN, buff=0.1),
            run_time=1.0
        )  # ⏱️ t = 0:22.75
        axes = axes_orig
        curve_orig = axes.get_graph(f_func, x_range=[0, 2*PI], color=TEAL, stroke_width=4)
        curve_orig.fix_in_frame()
        self.add(curve_orig)
        self.play(FadeIn(curve_orig), run_time=0.5)  # ⏱️ t = 0:23.75
        curve = curve_orig
        self.wait(2)  # ⏱️ t = 0:24.25

        # --- 8. Yellow rectangle around A_1 in equation; double amplitude then back ---
        rect_A1 = SurroundingRectangle(label_A1, color=YELLOW, stroke_width=2.5, buff=0.06)
        rect_A1.fix_in_frame()
        self.play(FadeIn(rect_A1), run_time=0.4)  # ⏱️ t = 0:26.25
        curve_double = axes.get_graph(lambda t: 2 * A_1_val * np.sin(omega_val * t), x_range=[0, 2*PI], color=TEAL, stroke_width=4)
        curve_double.fix_in_frame()
        self.play(Transform(curve, curve_double), run_time=1.0)  # ⏱️ t = 0:26.65
        self.wait(0.3)  # ⏱️ t = 0:27.65
        curve_back = axes.get_graph(f_func, x_range=[0, 2*PI], color=TEAL, stroke_width=4)
        curve_back.fix_in_frame()
        self.play(Transform(curve, curve_back), run_time=1.0)  # ⏱️ t = 0:27.95
        self.play(FadeOut(rect_A1), run_time=0.4)  # ⏱️ t = 0:28.95

        # --- 9. Rectangle around ω; vary omega (larger) then back; fade out then fade in ---
        rect_omega = SurroundingRectangle(omega_moving, color=YELLOW, stroke_width=2.5, buff=0.06)
        rect_omega.fix_in_frame()
        self.play(FadeIn(rect_omega), run_time=0.8)  # ⏱️ t = 0:29.35
        omega_large = 1.5
        curve_omega_large = axes.get_graph(lambda t: A_1_val * np.sin(omega_large * t), x_range=[0, 2*PI], color=TEAL, stroke_width=4)
        curve_omega_large.fix_in_frame()
        # self.play( run_time=0.5)
        # self.add(curve_omega_large)
        self.play(FadeOut(curve),FadeIn(curve_omega_large), run_time=0.5)  # ⏱️ t = 0:30.15
        curve = curve_omega_large
        self.wait(0.5)  # ⏱️ t = 0:30.65
        # self.play(, run_time=0.5)
        curve_omega_back = axes.get_graph(f_func, x_range=[0, 2*PI], color=TEAL, stroke_width=4)
        curve_omega_back.fix_in_frame()
        # self.add(curve_omega_back)
        self.play(FadeOut(curve),FadeIn(curve_omega_back), run_time=0.5)  # ⏱️ t = 0:31.15
        curve = curve_omega_back
        self.play(FadeOut(rect_omega), run_time=0.4)  # ⏱️ t = 0:31.65

        # --- 10. Negative phase shift: same curve animates; φ_1 line and label update every frame; equation → A_1 sin(ωt + φ_1) ---
        phi_t = abs(phi_1_rad) / omega_val
        pt_phi_start = axes.coords_to_point(0, 0)
        pt_phi_end = axes.coords_to_point(phi_t, 0)
        s_tracker = ValueTracker(phi_t)  # s: phi_t (no shift) → 0 (full shift)
        def shifted_func(t, s):
            return A_1_val * np.sin(omega_val * (t + s) + phi_1_rad)
        curve.add_updater(lambda m: m.become(
            axes.get_graph(lambda t: shifted_func(t, s_tracker.get_value()), x_range=[0, 2*PI], color=TEAL, stroke_width=4).fix_in_frame()
        ))
        line_phi1 = MeasureLine(start=pt_phi_start, end=pt_phi_start, tick_height=tick_ht, color=WHITE)
        line_phi1.set_stroke(width=2)
        line_phi1.fix_in_frame()
        # Updater: line end = (phi_t - s, 0) so it extends steadily as s goes from phi_t to 0
        line_phi1.add_updater(lambda m: m.put_start_and_end_on(
            pt_phi_start,
            axes.coords_to_point(s_tracker.get_value(), 0)
        ))
        label_phi1 = Tex(r"-\frac{\phi_1}{\omega}", font_size=28, color=YELLOW)
        label_phi1.fix_in_frame()
        # label_phi1.set_opacity(0)
        label_phi1.add_updater(lambda m: m.next_to(line_phi1, UP, buff=0.1))
        # self.add(line_phi1)
        eq_phase = Tex(r"f(t) = A_1 \sin(\omega t + \phi_1)", font_size=36, color=WHITE, t2c={r"f": TEAL})
        eq_phase.move_to(eq_full.get_center())
        eq_phase.fix_in_frame()
        self.play(
            s_tracker.animate.set_value(0),
            FadeIn(line_phi1),
            FadeIn(label_phi1),
            FadeOut(label_A1),
            FadeOut(omega_moving),
            ReplacementTransform(eq_full, eq_phase),
            run_time=1
        )  # ⏱️ t = 0:32.05
        self.wait(9.0)  # ⏱️ t = 0:33.05

        # --- 11. Reverse: curve back to no phase; measure line shrinks; equation back to f(t) = A_1 sin(ωt) ---
        eq_full_back = Tex(r"f(t) = A_1 \sin(\omega t)", font_size=36, color=WHITE, t2c={r"f": TEAL})
        eq_full_back.next_to(axes, RIGHT, buff=0.8)
        eq_full_back.fix_in_frame()
        # eq_full_back.get_part_by_tex("A_1").set_opacity(0)
        # eq_full_back.get_part_by_tex(r"\omega").set_opacity(0)
        self.play(
            s_tracker.animate.set_value(phi_t),
            FadeOut(label_phi1),
            FadeOut(line_phi1),
            ReplacementTransform(eq_phase, eq_full_back),
            run_time=1
        )  # ⏱️ t = 0:42.05
        curve.clear_updaters()
        line_phi1.clear_updaters()
        label_phi1.clear_updaters()
        # self.remove(line_phi1, label_phi1)
        eq_full = eq_full_back
        self.wait(1.95)  # ⏱️ t = 0:43.05

        # --- 12. Second sinusoidal curve g(t); transform axis label to f(t), g(t) (f TEAL, g PURPLE) ---
        def g_func(t):
            return A_2_val * np.sin(omega_val * t + phi_2_rad)
        curve_g = axes.get_graph(g_func, x_range=[0, 2*PI], color=PURPLE, stroke_width=4)
        curve_g.fix_in_frame()
        y_label_fg = Tex(r"f(t), \, g(t)", font_size=36, t2c = {r"f": TEAL, r"g": PURPLE}).next_to(axes.y_axis.get_end(), LEFT, buff=0.15)
        y_label_fg.fix_in_frame()

        self.play(FadeIn(curve_g), Transform(y_label, y_label_fg), run_time=1)  # ⏱️ t = 0:45.00
        self.wait(2.5)  # ⏱️ t = 0:46.00

        # --- 13. Vertical measure (|----|) to peak of second curve (A_2); φ_2 measure line extends during animation ---
        peak_t_g = (PI/2 - phi_2_rad) / omega_val  # first peak where ωt + φ_2 = π/2
        if peak_t_g < 0:
            peak_t_g += 2*PI / omega_val
        peak_pt_g = axes.coords_to_point(peak_t_g, A_2_val)
        axis_pt_g = axes.coords_to_point(peak_t_g, 0)
        line_A2 = MeasureLine(start=axis_pt_g, end=peak_pt_g, tick_height=tick_ht, color=WHITE)
        line_A2.set_stroke(width=2)
        line_A2.fix_in_frame()
        label_A2 = Tex(r"A_2", font_size=32, color=YELLOW).next_to(line_A2, RIGHT, buff=0.12)
        label_A2.fix_in_frame()
        self.play(DrawBorderThenFill(line_A2), FadeIn(label_A2), run_time=1)  # ⏱️ t = 0:48.50
        phi_t2 = abs(phi_2_rad) / omega_val
        pt_phi2_start = axes.coords_to_point(0, 0)
        pt_phi2_end = axes.coords_to_point(phi_t2, 0)
        line_phi2 = MeasureLine(start=pt_phi2_start, end=pt_phi2_end, tick_height=tick_ht, color=WHITE)
        line_phi2.set_stroke(width=2)
        line_phi2.fix_in_frame()
        label_phi2 = Tex(r"-\frac{\phi_2}{\omega}", font_size=28, color=YELLOW).next_to(line_phi2, UP, buff=0.1)
        label_phi2.fix_in_frame()
        self.wait(5.5)  # ⏱️ t = 0:49.50
        self.play(DrawBorderThenFill(line_phi2),FadeIn(label_phi2))  # ⏱️ t = 0:55.00
        # --- 14. Equation g(t) = A_2 sin(ωt + φ_2); g in PURPLE ---
        eq_g = Tex(r"g(t) = A_2 \sin(\omega t + \phi_2)", font_size=36, color=WHITE, t2c={r"g": PURPLE})
        eq_g.next_to(eq_full, DOWN, buff=0.5)
        eq_g.fix_in_frame()
        self.wait(1)  # ⏱️ t = 0:56.00
        self.play(FadeIn(eq_g), run_time=1.0)  # ⏱️ t = 0:57.00
        self.wait(1.0)  # ⏱️ t = 0:58.00
        self.play(FadeOut(line_A2), FadeOut(label_A2), FadeOut(line_phi2), FadeOut(label_phi2))  # ⏱️ t = 0:59.00
        self.wait(1.5)  # ⏱️ t = 1:00.00

        # --- 15. Highlight first curve and FlashAround first equation; then second curve and second equation ---
        self.play(
            Indicate(curve, color=YELLOW),
            FlashAround(eq_full, color=YELLOW, time_width=0.8),
            run_time=1.0
        )  # ⏱️ t = 1:01.50
        self.wait(1)  # ⏱️ t = 1:02.50
        self.play(
            Indicate(curve_g, color=YELLOW),
            FlashAround(eq_g, color=YELLOW, time_width=0.8),
            run_time=1.0
        )  # ⏱️ t = 1:03.50
        self.wait(7)  # ⏱️ t = 1:04.50

        # --- 16. Fade in rectangles around each omega; bottom text with rect ---
        rect_omega_f = SurroundingRectangle(omega_moving, color=YELLOW, stroke_width=2, buff=0.06)
        rect_omega_f.fix_in_frame()
        rect_omega_g = SurroundingRectangle(eq_g.get_part_by_tex(r"\omega"), color=YELLOW, stroke_width=2, buff=0.06)
        rect_omega_g.fix_in_frame()
        self.play(FadeIn(rect_omega_f), FadeIn(rect_omega_g), run_time=1)  # ⏱️ t = 1:11.50
        steady_text = TexText(
            r"Steady state AC electricity: $\omega$ is the same \\ for all sinusoidal quantities",
            font_size=36,
            color=WHITE,
        )
        steady_text.fix_in_frame()
        steady_text.move_to(np.array([0, -3.2, 0]))
        rect_steady = SurroundingRectangle(steady_text, color=YELLOW, stroke_width=4, buff=0.15)
        rect_steady.fix_in_frame()
        self.wait(0,5)
        self.play(FadeIn(steady_text), DrawBorderThenFill(rect_steady), run_time=1.5)  # ⏱️ t = 1:12.50

        # --- 17. Glowdots and vertical lines on each curve; animate once along x-axis ---
        t_glow = ValueTracker(0.0)
        omega_anim_phas2 = 2*PI / 8.0  # one cycle in 8 s
        dot_f = GlowDot(radius=0.22, color=TEAL, glow_factor=2.5)
        dot_f.fix_in_frame()
        dot_g = GlowDot(radius=0.22, color=PURPLE, glow_factor=2.5)
        dot_g.fix_in_frame()
        # Set initial positions at t=0 so they fade in at the correct place with correct colours
        dot_f.move_to(axes.coords_to_point(0, f_func(0)))
        dot_g.move_to(axes.coords_to_point(0, g_func(0)))
        t_glow_ref = [0.0]
        def update_dots(mob, dt):
            t_glow.increment_value(dt)
            t = min(omega_anim_phas2 * t_glow.get_value(), 2*PI)
            t_glow_ref[0] = t
            dot_f.move_to(axes.coords_to_point(t, f_func(t)))
            dot_g.move_to(axes.coords_to_point(t, g_func(t)))
        def get_vline_f():
            t = t_glow_ref[0]
            return Line(
                axes.coords_to_point(t, 0),
                dot_f.get_center(),
                color=TEAL, stroke_width=2, stroke_opacity=0.9
            ).fix_in_frame()
        def get_vline_g():
            t = t_glow_ref[0]
            return Line(
                axes.coords_to_point(t, 0),
                dot_g.get_center(),
                color=PURPLE, stroke_width=2, stroke_opacity=0.9
            ).fix_in_frame()
        vline_f = always_redraw(get_vline_f)
        vline_g = always_redraw(get_vline_g)
        vline_f.fix_in_frame()
        vline_g.fix_in_frame()
        self.add(vline_f, vline_g)
        self.wait(3)  # ⏱️ t = 1:14.00
        self.play(FadeIn(dot_f), FadeIn(dot_g), run_time=1)  # ⏱️ t = 1:17.00
        updater_glow = Dot().set_opacity(0)
        updater_glow.add_updater(update_dots)
        self.add(updater_glow)
        self.wait(8)  # one full cycle  # ⏱️ t = 1:18.00
        updater_glow.clear_updaters()
        self.remove(updater_glow)
        self.wait(1.5)  # ⏱️ t = 1:26.00

        # --- 18. Fade in ⇒ and "Fixed by AC generator" to the right of bottom rect ---
        arrow_impl = Tex(r"\Rightarrow", font_size=36, color=WHITE)
        arrow_impl.next_to(rect_steady, RIGHT, buff=0.25)
        arrow_impl.fix_in_frame()
        fixed_text = TexText(r"Fixed by AC generator", font_size=28, color=WHITE)
        fixed_text.next_to(arrow_impl, RIGHT, buff=0.25)
        fixed_text.fix_in_frame()
        self.play(FadeIn(arrow_impl), run_time=0.5)  # ⏱️ t = 1:27.50
        self.play(FadeIn(fixed_text), run_time=0.5)  # ⏱️ t = 1:28.00
        self.wait(12.5)  # ⏱️ t = 1:28.50

        # --- 19. Fade out fixed text, arrow, three rects, and bottom text ---
        self.play(
            FadeOut(fixed_text),
            FadeOut(arrow_impl),
            FadeOut(rect_omega_f),
            FadeOut(rect_omega_g),
            FadeOut(rect_steady),
            FadeOut(steady_text),
            run_time=1.5
        )  # ⏱️ t = 1:41.00
        self.play(FadeOut(dot_f), FadeOut(dot_g), FadeOut(vline_f), FadeOut(vline_g), run_time=1)  # ⏱️ t = 1:42.50
        self.wait(1)  # ⏱️ t = 1:43.50

        # --- 20. Title "Variables:" below equations; "Amplitude A" with rects around A_1, A_2; "phase shift \phi" with rect around phi_2 ---
        eq_group = VGroup(eq_full, eq_g)
        title_var = TexText(r"Parameters:", font_size=42, color=WHITE)
        title_var.next_to(eq_group, DOWN, buff=0.7)
        title_var.fix_in_frame()
        title_var_underline = Underline(title_var,buff=0.1)
        self.play(FadeIn(title_var),FadeIn(title_var_underline), run_time=1)  # ⏱️ t = 1:44.50
        amp_A_text = TexText(r"Amplitude $A$", font_size=32, color=WHITE)
        amp_A_text.next_to(title_var, DOWN, buff=0.5)
        amp_A_text.fix_in_frame()
        rect_A1_var = SurroundingRectangle(label_A1, color=MAROON_C, stroke_width=2, buff=0.06)
        rect_A1_var.fix_in_frame()
        rect_A2_var = SurroundingRectangle(eq_g.get_part_by_tex("A_2"), color=MAROON_C, stroke_width=2, buff=0.06)
        rect_A2_var.fix_in_frame()
        self.play(FadeIn(amp_A_text), FadeIn(rect_A1_var), FadeIn(rect_A2_var), run_time=0.7)  # ⏱️ t = 1:45.50
        phase_phi_text = TexText(r"Phase shift $\phi$", font_size=32, color=WHITE)
        phase_phi_text.next_to(amp_A_text, DOWN, buff=0.3)
        phase_phi_text.fix_in_frame()
        rect_phi2_var = SurroundingRectangle(eq_g.get_part_by_tex(r"\phi_2"), color=GOLD, stroke_width=2, buff=0.06)
        rect_phi2_var.fix_in_frame()
        self.play(FadeIn(phase_phi_text), FadeIn(rect_phi2_var), run_time=0.7)  # ⏱️ t = 1:46.20
        self.wait(0.5)  # ⏱️ t = 1:46.90
        self.play(
            FadeOut(rect_A1_var),
            FadeOut(rect_A2_var),
            FadeOut(rect_phi2_var),
            run_time=0.5
        )  # ⏱️ t = 1:47.40
        self.wait(1.5)  # ⏱️ t = 1:47.90

        # --- 21. Brace { to the left of amplitude and phase shift text; vector A_1 angle 0 to the left of brace ---
        var_group = VGroup(amp_A_text, phase_phi_text)
        brace_left = Tex(r"\{", font_size=72)
        brace_left.stretch_to_fit_height(var_group.get_height() * 1.4)
        brace_left.next_to(var_group, LEFT, buff=0.15)
        brace_left.fix_in_frame()
        self.play(DrawBorderThenFill(brace_left), run_time=1)  # ⏱️ t = 1:49.40
        # Vector length A_1, angle 0: horizontal arrow to the left of the brace (scale for visibility)
        vec_scale = 0.5
        vec_start = brace_left.get_left() + LEFT * (A_1_val * vec_scale + 0.3)
        vec_end = vec_start + RIGHT * (A_1_val * vec_scale)
        vec_A1 = Arrow(vec_start, vec_end, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.25).set_color(TEAL)
        vec_A1.fix_in_frame().set_z_index(1)
        self.play(DrawBorderThenFill(vec_A1), run_time=1)  # ⏱️ t = 1:50.40
        self.wait(1)  # ⏱️ t = 1:51.40

        # --- 22. Equations up 2; graph + contents left 3; variables to upper left; fade out brace, fade in Argand; move vector to Argand ---
        graph_and_contents = VGroup(axes, x_label, y_label, curve, curve_g)
        equations_group = VGroup(eq_full, eq_g)
        variables_group = VGroup(title_var, title_var_underline, amp_A_text, phase_phi_text)
        self.play(
            equations_group.animate.shift(UP * 3),
            graph_and_contents.animate.shift(RIGHT * 2.5),
            variables_group.animate.shift(LEFT * 10.25+UP*5.5),
            FadeOut(brace_left),
            run_time=1.5
        )  # ⏱️ t = 1:52.40
        argand_size = 3.5
        # Graph will shift LEFT by 3; position Argand to the left of the shifted graph
        graph_left_after_shift = axes.get_left()[0] - 1.5
        argand_center = np.array([graph_left_after_shift - argand_size/2 - 1.2, axes.get_center()[1], 0])
        argand_axes = Axes(
            x_range=[-2.5, 2.5, 1],
            y_range=[-2.2, 2.2, 1],
            width=argand_size,
            height=argand_size,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        argand_axes.move_to(argand_center)
        argand_axes.fix_in_frame()
        # self.play(, run_time=0.6)
        argand_orig = argand_axes.coords_to_point(0, 0)
        vec_A1_argand_tip = argand_axes.coords_to_point(A_1_val,0)
        vec_A1_argand = Arrow(argand_orig, vec_A1_argand_tip, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.25).set_color(TEAL)
        vec_A1_argand.fix_in_frame().set_z_index(1)
        self.play(DrawBorderThenFill(argand_axes),Transform(vec_A1, vec_A1_argand), run_time=1)  # ⏱️ t = 1:53.90
        self.wait(4)  # ⏱️ t = 1:54.90

        # --- 23. Fade in A_1 above the vector ---
        label_A1_phasor = Tex(r"A_1", font_size=32, color=TEAL).next_to(vec_A1, UP, buff=0.12)
        label_A1_phasor.fix_in_frame()
        self.play(FadeIn(label_A1_phasor), run_time=0.7)  # ⏱️ t = 1:58.90
        self.wait(12)  # ⏱️ t = 1:59.60

        # --- 24. Fade out A_1 label; fade in glowdot and horizontal line; rotate vector one cycle (angle 0 = positive x axis) ---
        self.play(FadeOut(label_A1_phasor), run_time=0.7)  # ⏱️ t = 2:11.60
        dot_f_phasor = GlowDot(radius=0.2, color=TEAL, glow_factor=2.5)
        dot_f_phasor.move_to(axes.coords_to_point(0, f_func(0)))
        dot_f_phasor.fix_in_frame()
        line_f_phasor = Line(argand_axes.coords_to_point(A_1_val, 0), dot_f_phasor.get_center(), color=TEAL, stroke_width=1.5, stroke_opacity=0.9)
        line_f_phasor.fix_in_frame()
        self.play(FadeIn(dot_f_phasor), FadeIn(line_f_phasor), run_time=0.7)  # ⏱️ t = 2:12.30
        t_phasor = ValueTracker(0.0)
        omega_phasor = 2*PI / 8.0
        # (imag, real) = (A_1 cos(t), A_1 sin(t)) so at t=0 vector along positive x; real = f(t) for horizontal connector
        def update_phasor_f(mob, dt):
            t_phasor.increment_value(dt)
            t = (omega_phasor * t_phasor.get_value()) % (2*PI)
            v_t = A_1_val * np.sin(t)
            imag = A_1_val * np.cos(t)
            tip = argand_axes.coords_to_point(imag, v_t)
            vec_A1.put_start_and_end_on(argand_orig, tip)
            dot_f_phasor.move_to(axes.coords_to_point(t, f_func(t)))
            line_f_phasor.put_start_and_end_on(tip, dot_f_phasor.get_center())
        updater_phasor_f = Dot().set_opacity(0)
        self.add(updater_phasor_f)
        updater_phasor_f.add_updater(update_phasor_f)
        self.wait(8)  # ⏱️ t = 2:13.00
        updater_phasor_f.clear_updaters()
        self.remove(updater_phasor_f)
        self.wait(1.6)  # ⏱️ t = 2:21.00

        # --- 25. Fade in second vector (purple) length A_2, angle φ_2 behind first (φ_2 < 0 = lag) ---
        tip_g_0 = argand_axes.coords_to_point(A_2_val * np.cos(phi_2_rad), A_2_val * np.sin(phi_2_rad))
        vec_A2 = Arrow(argand_orig, tip_g_0, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.25).set_color(PURPLE)
        vec_A2.fix_in_frame()
        # Arc from positive x axis to second phasor (angle φ_2)
        arc_phi2 = Arc(radius=0.35, start_angle=0, angle=phi_2_rad, arc_center=argand_orig)
        arc_phi2.set_stroke(YELLOW, width=2)
        arc_phi2.fix_in_frame()
        label_phi2_phasor = Tex(r"\phi_2", font_size=24, color=YELLOW)
        label_phi2_phasor.next_to(arc_phi2, RIGHT, buff=0.08)
        label_phi2_phasor.fix_in_frame()
        label_phi2_phasor_label = TexText(r"($\phi_2$ is negative here)",font_size=42).next_to(argand_axes,DOWN,buff=0.3)
        self.play(DrawBorderThenFill(vec_A2), FadeIn(arc_phi2), FadeIn(label_phi2_phasor), run_time=1)  # ⏱️ t = 2:22.60
        self.wait(1)  # ⏱️ t = 2:23.60
        self.play(FadeIn(label_phi2_phasor_label))  # ⏱️ t = 2:24.60
        self.wait(6)  # ⏱️ t = 2:25.60
        self.play(FadeOut(label_phi2_phasor_label))  # ⏱️ t = 2:31.60

        # --- 26. Fade in second glowdot and horizontal line; rotate both vectors one cycle ---
        dot_g_phasor = GlowDot(radius=0.2, color=PURPLE, glow_factor=2.5)
        dot_g_phasor.move_to(axes.coords_to_point(0, g_func(0)))
        dot_g_phasor.fix_in_frame()
        line_g_phasor = Line(tip_g_0, dot_g_phasor.get_center(), color=PURPLE, stroke_width=1.5, stroke_opacity=0.9)
        line_g_phasor.fix_in_frame()
        # self.add(line_g_phasor)
        self.play(FadeIn(dot_g_phasor), FadeIn(line_g_phasor), run_time=0.7)  # ⏱️ t = 2:32.60
        t_phasor2 = ValueTracker(0.0)
        def update_both_phasors(mob, dt):
            t_phasor2.increment_value(dt)
            t = (omega_phasor * t_phasor2.get_value()) % (2*PI)
            v_f = A_1_val * np.sin(t)
            imag_f = A_1_val * np.cos(t)
            tip_f_t = argand_axes.coords_to_point(imag_f, v_f)
            vec_A1.put_start_and_end_on(argand_orig, tip_f_t)
            dot_f_phasor.move_to(axes.coords_to_point(t, f_func(t)))
            line_f_phasor.put_start_and_end_on(tip_f_t, dot_f_phasor.get_center())
            # Second phasor lags by φ_2: angle = t + φ_2
            v_g = A_2_val * np.sin(t + phi_2_rad)
            imag_g = A_2_val * np.cos(t + phi_2_rad)
            tip_g_t = argand_axes.coords_to_point(imag_g, v_g)
            vec_A2.put_start_and_end_on(argand_orig, tip_g_t)
            dot_g_phasor.move_to(axes.coords_to_point(t, g_func(t)))
            line_g_phasor.put_start_and_end_on(tip_g_t, dot_g_phasor.get_center())
            # Arc between first and second phasor (constant angle φ_2)
            new_arc = Arc(radius=0.35, start_angle=t, angle=phi_2_rad, arc_center=argand_orig)
            new_arc.set_stroke(YELLOW, width=2).fix_in_frame()
            arc_phi2.become(new_arc)
            label_phi2_phasor.next_to(arc_phi2, RIGHT, buff=0.08)
        updater_both = Dot().set_opacity(0)
        self.add(updater_both)
        updater_both.add_updater(update_both_phasors)
        self.wait(16)  # ⏱️ t = 2:33.30
        updater_both.clear_updaters()
        self.remove(updater_both)
        self.wait(4.7)  # ⏱️ t = 2:49.30

        # --- 27. Fade in rects around amplitude and phase shift text (same colours); pause; fade out ---
        rect_amp_var2 = SurroundingRectangle(amp_A_text, color=MAROON_C, stroke_width=2, buff=0.06)
        rect_amp_var2.fix_in_frame()
        rect_phase_var2 = SurroundingRectangle(phase_phi_text, color=GOLD, stroke_width=2, buff=0.06)
        rect_phase_var2.fix_in_frame()
        self.play(FadeIn(rect_amp_var2), FadeIn(rect_phase_var2), run_time=1)  # ⏱️ t = 2:54.00
        self.wait(5.0)  # ⏱️ t = 2:55.00
        self.play(FadeOut(rect_amp_var2), FadeOut(rect_phase_var2), run_time=1)  # ⏱️ t = 2:60.00
        self.wait(0.5)  # ⏱️ t = 3:01.00

        # --- 28. Fade out glowdots, lines, angle, graph, variables, equations ---
        to_fade_28 = Group(
            dot_f_phasor, dot_g_phasor, line_f_phasor, line_g_phasor,
            arc_phi2, label_phi2_phasor,
            axes, x_label, y_label, curve, curve_g,
            title_var, title_var_underline, amp_A_text, phase_phi_text,
            eq_full, eq_g
        )
        self.play(FadeOut(to_fade_28), run_time=2)  # ⏱️ t = 3:01.50
        # self.wait(0.3)

        # --- 29. Second Argand: add copy at original position, then move it and vec_A2 right; simultaneously shift first axes and vec_A1 ---
        left_shift = RIGHT * 1.2
        right_center = np.array([4.2, 0, 0])
        # Second axes at original argand position (overlaid), then animate to right
        argand_axes_2 = Axes(
            x_range=[-2.5, 2.5, 1],
            y_range=[-2.2, 2.2, 1],
            width=argand_size,
            height=argand_size,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        argand_axes_2.move_to(argand_center)
        argand_axes_2.fix_in_frame()
        argand_orig_2 = argand_axes_2.coords_to_point(0, 0)
        tip_2_left = argand_axes_2.coords_to_point(A_2_val * np.cos(phi_2_rad), A_2_val * np.sin(phi_2_rad))
        vec_A2_right = Arrow(argand_orig_2, tip_2_left, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.25).set_color(PURPLE)
        vec_A2_right.fix_in_frame()
        vec_A2_right.set_z_index(2)
        # Target positions when second axes are at right_center
        temp_axes_right = Axes(
            x_range=[-2.5, 2.5, 1], y_range=[-2.2, 2.2, 1],
            width=argand_size, height=argand_size,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        temp_axes_right.move_to(right_center)
        right_orig = temp_axes_right.coords_to_point(0, 0)
        right_tip = temp_axes_right.coords_to_point(A_2_val * np.cos(phi_2_rad), A_2_val * np.sin(phi_2_rad))
        vec_A2_right_target = Arrow(right_orig, right_tip, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.25).set_color(PURPLE)
        vec_A2_right_target.fix_in_frame()
        vec_A2_right_target.set_z_index(2)
        self.play(
            argand_axes.animate.shift(left_shift),
            vec_A1.animate.shift(left_shift),
            FadeOut(vec_A2),
            FadeIn(argand_axes_2),
            FadeIn(vec_A2_right),
            argand_axes_2.animate.move_to(right_center),
            Transform(vec_A2_right, vec_A2_right_target),
            run_time=1.5
        )  # ⏱️ t = 3:03.50
        argand_axes_2.move_to(right_center)
        argand_orig_2 = argand_axes_2.coords_to_point(0, 0)
        vec_A2 = vec_A2_right
        argand_orig = argand_axes.coords_to_point(0, 0)
        self.wait(8)  # ⏱️ t = 3:05.00

        # --- 30. Heading 'Complex numbers' with underline, centred at top ---
        title_complex = TexText(r"Complex numbers", font_size=48, color=WHITE)
        title_complex.fix_in_frame()
        title_complex.to_edge(UP, buff=0.5)
        underline_complex = Line(LEFT, RIGHT, color=WHITE, stroke_width=2)
        underline_complex.set_width(title_complex.get_width() * 1.05)
        underline_complex.next_to(title_complex, DOWN, buff=0.12)
        underline_complex.fix_in_frame()
        self.play(FadeIn(title_complex), DrawBorderThenFill(underline_complex), run_time=1)  # ⏱️ t = 3:13.00
        self.wait(0.5)  # ⏱️ t = 3:14.00

        # --- 31. Fade in b + jc below heading ---
        eq_complex = Tex(r"b + jc", font_size=42, color=WHITE)
        eq_complex.fix_in_frame()
        eq_complex.next_to(underline_complex, DOWN, buff=0.5)
        self.play(FadeIn(eq_complex), run_time=1)  # ⏱️ t = 3:14.50
        self.wait(2.5)  # ⏱️ t = 3:15.50

        # --- 32. Rect around b; arrow from below-left; 'Real' at base; 'Re' on x-axis of each plot ---
        part_b = eq_complex.get_part_by_tex("b")
        rect_b = SurroundingRectangle(part_b, color=MAROON_C, stroke_width=2, buff=0.06)
        rect_b.fix_in_frame()
        arrow_real = Arrow(part_b.get_center() + np.array([-1, -0.8, 0]), part_b.get_center()+ np.array([-0.2, -0.2, 0]), buff=0.08, stroke_width=2, max_tip_length_to_length_ratio=0.2)
        arrow_real.fix_in_frame()
        label_real = Tex(r"\text{Real part}", font_size=28, color=WHITE).next_to(arrow_real.get_start(), DOWN, buff=0.08)
        label_real.fix_in_frame()
        re_left = Tex(r"\mathrm{Re}", font_size=24, color=WHITE).next_to(argand_axes.x_axis.get_end(), DOWN, buff=0.08)
        re_left.fix_in_frame()
        re_right = Tex(r"\mathrm{Re}", font_size=24, color=WHITE).next_to(argand_axes_2.x_axis.get_end(), DOWN, buff=0.08)
        re_right.fix_in_frame()
        self.play(
            FadeIn(rect_b), GrowArrow(arrow_real), FadeIn(label_real),
            FadeIn(re_left), FadeIn(re_right),
            run_time=1
        )  # ⏱️ t = 3:18.00
        self.wait(2)  # ⏱️ t = 3:19.00

        # --- 33. Rect around c; arrow from lower right; 'Imaginary' at base; 'Im' on y-axis of each plot ---
        part_c = eq_complex.get_part_by_tex("c")
        rect_c = SurroundingRectangle(part_c, color=GOLD, stroke_width=2, buff=0.06)
        rect_c.fix_in_frame()
        arrow_imag = Arrow(part_c.get_center() + np.array([1, -0.8, 0]), part_c.get_center()+ np.array([0.2, -0.2, 0]), buff=0.08, stroke_width=2, max_tip_length_to_length_ratio=0.2)
        arrow_imag.fix_in_frame()
        label_imag = Tex(r"\text{Imaginary part}", font_size=28, color=WHITE).next_to(arrow_imag.get_start(), DOWN, buff=0.08).shift(0.2*RIGHT)
        label_imag.fix_in_frame()
        im_left = Tex(r"\mathrm{Im}", font_size=24, color=WHITE).next_to(argand_axes.y_axis.get_end(), RIGHT, buff=0.08)
        im_left.fix_in_frame()
        im_right = Tex(r"\mathrm{Im}", font_size=24, color=WHITE).next_to(argand_axes_2.y_axis.get_end(), RIGHT, buff=0.08)
        im_right.fix_in_frame()
        self.play(
            FadeIn(rect_c), GrowArrow(arrow_imag), FadeIn(label_imag),
            FadeIn(im_left), FadeIn(im_right),
            run_time=1
        )  # ⏱️ t = 3:21.00
        self.wait(4.5)  # ⏱️ t = 3:22.00

        # --- 34. Rect around j; arrow below; '\sqrt(-1)' at base ---
        part_j = eq_complex.get_part_by_tex("j")
        rect_j = SurroundingRectangle(part_j, color=YELLOW, stroke_width=2, buff=0.06)
        rect_j.fix_in_frame()
        arrow_j = Arrow(part_j.get_center() + DOWN * 0.9, part_j.get_center() +DOWN*0.2, buff=0.06, stroke_width=2, max_tip_length_to_length_ratio=0.2)
        arrow_j.fix_in_frame()
        label_j = Tex(r"\sqrt{-1}", font_size=28, color=WHITE).next_to(arrow_j.get_start(), DOWN, buff=0.06)
        label_j.fix_in_frame()
        self.play(FadeIn(rect_j), GrowArrow(arrow_j), FadeIn(label_j), run_time=1)  # ⏱️ t = 3:26.50
        self.wait(16.5)  # ⏱️ t = 3:27.50

        # --- 35. Highlight first phasor; pause ---
        self.play(Indicate(vec_A1, color=YELLOW), run_time=1)  # ⏱️ t = 3:44.00
        self.wait(5)  # ⏱️ t = 3:45.00

        # --- 36. Copy b, move to below first phasor, transform to b_1 ---
        b_1_target = Tex(r"b_1", font_size=36, color=WHITE)
        b_1_target.next_to(vec_A1, DOWN, buff=0.18)
        b_1_target.fix_in_frame()
        self.play(TransformFromCopy(part_b, b_1_target), run_time=1.5)  # ⏱️ t = 3:50.00
        self.wait(7)  # ⏱️ t = 3:51.50

        # --- 37. Highlight second phasor; pause ---
        self.play(Indicate(vec_A2, color=YELLOW), run_time=1)  # ⏱️ t = 3:58.50
        # self.wait(0.5)

        # --- 38. Copy b to below x-axis on second graph, transform to b_2; dashed horizontal line from 0 to vector x ---
        b_2_x = A_2_val * np.cos(phi_2_rad)
        pt_origin_2 = argand_axes_2.coords_to_point(0, 0)
        pt_foot_2 = argand_axes_2.coords_to_point(b_2_x, 0)
        line_b2 = DashedLine(pt_origin_2, pt_foot_2, color=MAROON_C)
        line_b2.set_stroke(width=2.5)
        line_b2.fix_in_frame()
        line_b2.set_z_index(2)
        b_2_target = Tex(r"b_2", font_size=36, color=WHITE)
        b_2_target.next_to(line_b2, UP, buff=0.12)
        b_2_target.fix_in_frame()
        b_2_target.set_z_index(2)
        self.play(
            TransformFromCopy(part_b, b_2_target),
            FadeIn(line_b2),
            run_time=1.5
        )  # ⏱️ t = 3:59.50
        self.wait(0.5)  # ⏱️ t = 4:01.00

        # --- 39. Copy c to right of second vector, transform to c_2; dashed vertical line from foot to tip ---
        pt_tip_2 = argand_axes_2.coords_to_point(b_2_x, A_2_val * np.sin(phi_2_rad))
        line_c2 = DashedLine(pt_foot_2, pt_tip_2, color=GOLD)
        line_c2.set_stroke(width=2.5)
        line_c2.fix_in_frame()
        line_c2.set_z_index(2)
        c_2_target = Tex(r"c_2", font_size=36, color=WHITE)
        c_2_target.next_to(line_c2, RIGHT, buff=0.12)
        c_2_target.fix_in_frame()
        c_2_target.set_z_index(2)
        self.play(
            TransformFromCopy(part_c, c_2_target),
            FadeIn(line_c2),
            run_time=1.5
        )  # ⏱️ t = 4:01.50
        self.wait(2)  # ⏱️ t = 4:03.00

        # --- 40. Enlarge second vector 1.75x and dashed lines; keep b_2 and c_2 labels central next to lines ---
        scale_second = 3
        new_pt_foot_2 = argand_orig_2 + scale_second * (pt_foot_2 - argand_orig_2)
        new_pt_tip_2 = argand_orig_2 + scale_second * (pt_tip_2 - argand_orig_2)
        new_line_b2 = DashedLine(argand_orig_2, new_pt_foot_2, color=MAROON_C)
        new_line_b2.set_stroke(width=2.5).fix_in_frame().set_z_index(2)
        new_line_c2 = DashedLine(new_pt_foot_2, new_pt_tip_2, color=GOLD)
        new_line_c2.set_stroke(width=2.5).fix_in_frame().set_z_index(2)
        b_2_center = 0.5 * (argand_orig_2 + new_pt_foot_2)
        c_2_center = 0.5 * (new_pt_foot_2 + new_pt_tip_2)
        self.play(
            vec_A2.animate.scale(scale_second, about_point=argand_orig_2),
            Transform(line_b2, new_line_b2),
            Transform(line_c2, new_line_c2),
            b_2_target.animate.next_to(b_2_center, UP, buff=0.12),
            c_2_target.animate.next_to(c_2_center, RIGHT, buff=0.12),
            run_time=1.5
        )  # ⏱️ t = 4:05.00
        self.wait(2)  # ⏱️ t = 4:06.50

        # --- 41. Fade out first Argand + vector + b_1 + axis labels; arrows to complex number + labels; rects around b, j, c ---
        to_fade_41 = Group(
            argand_axes, vec_A1, b_1_target, re_left, im_left,
            arrow_real, arrow_imag, arrow_j, label_real, label_imag, label_j,
            rect_b, rect_c, rect_j
        )
        self.play(FadeOut(to_fade_41), run_time=1.5)  # ⏱️ t = 4:08.50
        # self.wait(0.2)

        # --- 42. Shift second Argand and everything on it to center and down ---
        second_plot_group = VGroup(argand_axes_2, vec_A2, line_b2, line_c2, b_2_target, c_2_target, re_right, im_right)
        center_down = np.array([-1.15, -0.4, 0])
        self.play(second_plot_group.animate.move_to(center_down), run_time=1.5)  # ⏱️ t = 4:10.00
        argand_orig_2 = argand_axes_2.coords_to_point(0, 0)
        self.wait(0.5)  # ⏱️ t = 4:11.50

        # --- 43. Fade in angle between vector and x-axis, phi_2 label, A_2 label (left and down of arrow) ---
        arc_phi2_2 = Arc(radius=0.4, start_angle=0, angle=phi_2_rad, arc_center=argand_orig_2)
        arc_phi2_2.set_stroke(YELLOW, width=2).fix_in_frame()
        label_phi2_2 = Tex(r"\phi_2", font_size=28, color=YELLOW).next_to(arc_phi2_2, RIGHT, buff=0.06)
        label_phi2_2.fix_in_frame()
        vec_tip_2 = vec_A2.get_end()
        label_A2_2 = Tex(r"A_2", font_size=32, color=PURPLE)
        label_A2_2.next_to(vec_A2, LEFT, buff=0.12).shift(DOWN * 0.15+RIGHT*0.5)
        label_A2_2.fix_in_frame()
        self.play(FadeIn(arc_phi2_2), FadeIn(label_phi2_2), FadeIn(label_A2_2), run_time=1.5)  # ⏱️ t = 4:12.00
        self.wait(1)  # ⏱️ t = 4:13.50

        # --- 44. Transform b_2 label to full equation b_2 = A_2 cos(phi_2), then c_2 to c_2 = A_2 sin(phi_2) ---
        eq_b2_full = Tex(r"b_2 = A_2 \cos(\phi_2)", font_size=36, color=WHITE)
        eq_b2_full.move_to(b_2_target).fix_in_frame().shift(RIGHT)
        self.play(Transform(b_2_target, eq_b2_full), run_time=1)  # ⏱️ t = 4:14.50
        self.wait(2.5)  # ⏱️ t = 4:15.50
        eq_c2_full = Tex(r"c_2 = A_2 \sin(\phi_2)", font_size=36, color=WHITE)
        eq_c2_full.move_to(c_2_target).fix_in_frame().shift(RIGHT)
        self.play(Transform(c_2_target, eq_c2_full), run_time=1)  # ⏱️ t = 4:18.00
        self.wait(0.5)  # ⏱️ t = 4:19.00

        # --- 45. Copy each equation to upper right (one below other); transform originals back to b_2 and c_2 ---
        ur_corner = np.array([6, 2.5, 0])
        eq_b2_ur = Tex(r"b_2 = A_2 \cos(\phi_2)", font_size=32, color=WHITE)
        eq_b2_ur.move_to(ur_corner).align_to(ur_corner, RIGHT).fix_in_frame()
        eq_c2_ur = Tex(r"c_2 = A_2 \sin(\phi_2)", font_size=32, color=WHITE)
        eq_c2_ur.next_to(eq_b2_ur, DOWN, buff=0.25).align_to(eq_b2_ur, RIGHT).fix_in_frame()
        b_2_short = Tex(r"b_2", font_size=36, color=WHITE)
        b_2_short.next_to(line_b2, UP, buff=0.12).fix_in_frame().shift(4.6*RIGHT+0.15*DOWN)
        c_2_short = Tex(r"c_2", font_size=36, color=WHITE)
        c_2_short.next_to(line_c2, RIGHT, buff=0.12).fix_in_frame().shift(5.05*RIGHT+1*DOWN)
        self.play(
            TransformFromCopy(b_2_target, eq_b2_ur),
            TransformFromCopy(c_2_target, eq_c2_ur),
            Transform(b_2_target, b_2_short),
            Transform(c_2_target, c_2_short),
            run_time=1
        )  # ⏱️ t = 4:19.50
        self.wait(0.5)  # ⏱️ t = 4:20.50

        # --- 46. Fade in: "To recreate waveform from b + jc, find A and phi." ---
        text_recreate = TexText(
            r"To recreate waveform from\\ $b + jc$, find $A$ and $\phi$.",
            font_size=32, color=WHITE
        )
        text_recreate.next_to(eq_c2_ur, DOWN, buff=0.5).fix_in_frame()
        self.play(DrawBorderThenFill(text_recreate), run_time=1.5)  # ⏱️ t = 4:21.00
        self.wait(6)  # ⏱️ t = 4:22.50

        # --- 47. Build A_2 = sqrt(b_2^2 + c_2^2); isolate so get_part_by_tex("b_2")/("c_2") get the base, not b_2^2 ---
        fs_eq = 36
        eq_A2_sqrt = Tex(
            r"A_2 = \sqrt{b_2^2 + c_2^2}",
            font_size=fs_eq, color=WHITE,
            isolate=["A_2", "b_2", "c_2"]
        )
        eq_A2_sqrt.next_to(text_recreate, DOWN, buff=0.4).fix_in_frame()
        eq_A2_sqrt.get_part_by_tex("A_2").set_opacity(0)
        eq_A2_sqrt.get_part_by_tex("b_2").set_opacity(0)
        eq_A2_sqrt.get_part_by_tex("c_2").set_opacity(0)
        t_A2 = eq_A2_sqrt.get_part_by_tex("A_2").copy().set_opacity(1)
        t_b2 = eq_A2_sqrt.get_part_by_tex("b_2").copy().set_opacity(1)
        t_c2 = eq_A2_sqrt.get_part_by_tex("c_2").copy().set_opacity(1)
        # self.add(eq_A2_sqrt)
        self.play(TransformFromCopy(label_A2_2, t_A2), run_time=1)  # ⏱️ t = 4:28.50
        self.play(
            TransformFromCopy(b_2_target, t_b2),
            TransformFromCopy(c_2_target, t_c2),
            FadeIn(eq_A2_sqrt),
            run_time=1
        )  # ⏱️ t = 4:29.50
        self.wait(3)  # ⏱️ t = 4:30.50

        # --- 48. Build phi_2 = tan^{-1}(c_2/b_2); isolate so c_2 and b_2 select numerator/denom only ---
        eq_phi2_arctan = Tex(
            r"\phi_2 = \tan^{-1}\left(\frac{c_2}{b_2}\right)",
            font_size=fs_eq, color=WHITE,
            isolate=[r"\phi_2", "c_2", "b_2"]
        )
        eq_phi2_arctan.next_to(eq_A2_sqrt, DOWN, buff=0.35).fix_in_frame()
        eq_phi2_arctan.get_part_by_tex(r"\phi_2").set_opacity(0)
        eq_phi2_arctan.get_part_by_tex("c_2").set_opacity(0)
        eq_phi2_arctan.get_part_by_tex("b_2").set_opacity(0)
        t_phi2 = eq_phi2_arctan.get_part_by_tex(r"\phi_2").copy().set_opacity(1)
        t_c2_phi = eq_phi2_arctan.get_part_by_tex("c_2").copy().set_opacity(1)
        t_b2_phi = eq_phi2_arctan.get_part_by_tex("b_2").copy().set_opacity(1)
        # self.add(eq_phi2_arctan)
        self.play(TransformFromCopy(label_phi2_2, t_phi2), run_time=1)  # ⏱️ t = 4:33.50
        self.play(
            TransformFromCopy(c_2_target, t_c2_phi),
            TransformFromCopy(b_2_target, t_b2_phi),
            FadeIn(eq_phi2_arctan),
            run_time=1
        )  # ⏱️ t = 4:34.50
        self.wait(10)  # ⏱️ t = 4:35.50

        # --- 49. "Waveform" below; then g(t) = A_2 sin(omega t + phi_2); isolate A_2 and phi_2 ---
        label_waveform = Tex(r"\text{Waveform}", font_size=36, color=WHITE)
        label_waveform.next_to(eq_phi2_arctan, DOWN, buff=0.45).fix_in_frame()
        self.play(DrawBorderThenFill(label_waveform), run_time=1)  # ⏱️ t = 4:45.50
        # self.wait(0.5)
        eq_g_wave = Tex(
            r"g(t) = A_2 \sin(\omega t + \phi_2)",
            font_size=fs_eq, color=WHITE,
            isolate=["A_2", r"\phi_2"]
        )
        eq_g_wave.next_to(label_waveform, DOWN, buff=0.3).fix_in_frame()
        eq_g_wave.get_part_by_tex("A_2").set_opacity(0)
        eq_g_wave.get_part_by_tex(r"\phi_2").set_opacity(0)
        t_A2_g = eq_g_wave.get_part_by_tex("A_2").copy().set_opacity(1)
        t_phi2_g = eq_g_wave.get_part_by_tex(r"\phi_2").copy().set_opacity(1)
        self.play(TransformFromCopy(t_A2, t_A2_g), run_time=1)  # ⏱️ t = 4:46.50
        self.play(TransformFromCopy(t_phi2, t_phi2_g), run_time=1)  # ⏱️ t = 4:47.50
        self.play(FadeIn(eq_g_wave))  # ⏱️ t = 4:48.50
        self.wait(5.5)  # ⏱️ t = 4:49.50

        # --- 50. Fade out b_2, c_2 labels, dashed lines, A_2 ---
        to_fade_50 = Group(b_2_target, c_2_target, line_b2, line_c2, label_A2_2)
        self.play(FadeOut(to_fade_50), run_time=1)  # ⏱️ t = 4:55.00
        # self.wait(0.5)

        # --- 51. Transform phi_2 label (on diagram) to omega t + phi_2, then briefly to omega 0 + phi_2 ---
        label_omega_t_phi = Tex(r"\omega t + \phi_2", font_size=28, color=YELLOW)
        label_omega_t_phi.next_to(arc_phi2_2, RIGHT, buff=0.06).fix_in_frame()
        self.play(Transform(label_phi2_2, label_omega_t_phi), run_time=1)  # ⏱️ t = 4:56.00
        self.wait(4)  # ⏱️ t = 4:57.00
        label_omega_0_phi = Tex(r"\omega \cdot 0.0 + \phi_2", font_size=28, color=YELLOW)
        label_omega_0_phi.next_to(arc_phi2_2, RIGHT, buff=0.06).fix_in_frame()
        self.play(Transform(label_phi2_2, label_omega_0_phi), run_time=1)  # ⏱️ t = 5:01.00
        self.wait(0.5)  # ⏱️ t = 5:02.00

        # --- 52. Angle arc and time value as updaters; rotate phasor through pi; then reverse ---
        omega_display = 1.0
        angle_tracker = ValueTracker(0.0)
        A_2_display = scale_second * A_2_val  # match scaled phasor from section 40

        def get_time_label():
            t_val = angle_tracker.get_value() / omega_display
            num_tex = Tex(f"{t_val:.1f}", font_size=28, color=YELLOW)
            grp = VGroup(
                Tex(f"\\omega \\cdot {t_val:.1f} + \\phi_2", font_size=28, color=YELLOW)
                # num_tex,
                # Tex(r" + \phi_2", font_size=28, color=YELLOW)
            ).arrange(RIGHT, buff=0.04).next_to(arc_phi2_2, RIGHT, buff=0.06)
            return grp

        time_label = always_redraw(get_time_label)
        time_label.fix_in_frame()
        self.remove(label_phi2_2)
        self.add(time_label)

        def update_phasor_angle(mob, dt):
            a = angle_tracker.get_value()
            angle = phi_2_rad + a
            tip = argand_axes_2.coords_to_point(A_2_display * np.cos(angle), A_2_display * np.sin(angle))
            vec_A2.put_start_and_end_on(argand_orig_2, tip)
            new_arc = Arc(radius=0.4, start_angle=0, angle=angle, arc_center=argand_orig_2)
            new_arc.set_stroke(YELLOW, width=2).fix_in_frame()
            arc_phi2_2.become(new_arc)

        dummy_updater = Dot().set_opacity(0)
        dummy_updater.add_updater(update_phasor_angle)
        self.add(dummy_updater)
        self.play(angle_tracker.animate.set_value(PI), run_time=2, rate_func=linear)  # ⏱️ t = 5:02.50
        self.play(angle_tracker.animate.set_value(0.0), run_time=2, rate_func=linear)  # ⏱️ t = 5:04.50
        dummy_updater.clear_updaters()
        self.remove(dummy_updater)
        # self.wait(0.5)

        # --- 53. Replace updating time label with static omega t + phi_2; fade back in dashed lines, b_2, c_2, A_2 ---
        label_phi2_back = Tex(r"\omega t + \phi_2", font_size=28, color=YELLOW)
        label_phi2_back.move_to(time_label.get_center()).fix_in_frame().shift(0.2*LEFT)
        self.remove(time_label)
        self.add(label_phi2_2)
        # self.play()
        self.wait(0.5)  # ⏱️ t = 5:06.50
        self.play(
            Transform(label_phi2_2,label_phi2_back),FadeIn(line_b2), FadeIn(line_c2), FadeIn(b_2_target), FadeIn(c_2_target), FadeIn(label_A2_2),
            run_time=1
        )  # ⏱️ t = 5:07.00
        self.wait(0.5)  # ⏱️ t = 5:08.00

        # --- 54. FlashAround b_2 = A_2 cos(phi_2), transform to b_2 = A_2 cos(omega t + phi_2) ---
        eq_b2_ur_new = Tex(r"b_2 = A_2 \cos(\omega t + \phi_2)", font_size=32, color=WHITE)
        eq_b2_ur_new.move_to(eq_b2_ur).align_to(eq_b2_ur, RIGHT).fix_in_frame()
        self.play(FlashAround(eq_b2_ur, color=YELLOW, time_width=0.8), run_time=1.0)  # ⏱️ t = 5:08.50
        self.play(Transform(eq_b2_ur, eq_b2_ur_new), run_time=1)  # ⏱️ t = 5:09.50
        self.wait(0.5)  # ⏱️ t = 5:10.50

        # --- 55. FlashAround c_2 = A_2 sin(phi_2), transform to c_2 = A_2 sin(omega t + phi_2) ---
        eq_c2_ur_new = Tex(r"c_2 = A_2 \sin(\omega t + \phi_2)", font_size=32, color=WHITE)
        eq_c2_ur_new.move_to(eq_c2_ur).align_to(eq_c2_ur, RIGHT).fix_in_frame()
        self.play(FlashAround(eq_c2_ur, color=YELLOW, time_width=0.8), run_time=1.0)  # ⏱️ t = 5:11.00
        self.play(Transform(eq_c2_ur, eq_c2_ur_new), run_time=1)  # ⏱️ t = 5:12.00
        self.wait(6.5)  # ⏱️ t = 5:13.00

        # --- 56. Slow FlashAround on c_2 = A_2 sin... and g(t) = A_2 sin... simultaneously ---
        self.play(
            FlashAround(eq_c2_ur, color=YELLOW, time_width=1.8),
            FlashAround(eq_g_wave, color=YELLOW, time_width=1.8),
            run_time=2.0
        )  # ⏱️ t = 5:19.50
        self.wait(2.5)  # ⏱️ t = 5:21.50

        # --- 57. Fade out complex numbers title and underline; fade out recreate text and everything below; shift graph left by 1 ---
        to_fade_57_title = Group(title_complex, underline_complex)
        # Include equation frames and the TransformFromCopy mobjects that sit on them (A_2, b_2, c_2, phi_2 from 47–49)
        to_fade_57_below = Group(
            text_recreate, eq_A2_sqrt, eq_phi2_arctan,
            label_waveform, eq_g_wave,
            t_A2, t_b2, t_c2,
            t_phi2, t_c2_phi, t_b2_phi,
            t_A2_g, t_phi2_g,
        )
        graph_and_labels = VGroup(
            argand_axes_2, vec_A2, line_b2, line_c2, b_2_target, c_2_target,
            re_right, im_right, arc_phi2_2, label_phi2_2, label_A2_2
        )
        self.play(
            FadeOut(to_fade_57_title), FadeOut(to_fade_57_below),
            graph_and_labels.animate.shift(LEFT),
            run_time=2
        )  # ⏱️ t = 5:24.00
        # self.wait(0.3)

        # --- 58. Animate shift b + jc equation to lie centrally below c_2 equation ---
        self.play(
            eq_complex.animate.next_to(eq_c2_ur, DOWN, buff=0.35),
            run_time=1.0
        )  # ⏱️ t = 5:26.00
        self.wait(3)  # ⏱️ t = 5:27.00

        # --- 59. FlashAround b_2 and c_2 in the two equations; simultaneously FlashAround b and c in complex number ---
        part_b2 = eq_b2_ur.get_part_by_tex("b_2")
        part_c2 = eq_c2_ur.get_part_by_tex("c_2")
        part_b = eq_complex.get_part_by_tex("b")
        part_c = eq_complex.get_part_by_tex("c")
        self.play(
            FlashAround(part_b2, color=YELLOW, time_width=0.8),
            FlashAround(part_c2, color=MAROON_C, time_width=0.8),
            FlashAround(part_b, color=YELLOW, time_width=0.8),
            FlashAround(part_c, color=MAROON_C, time_width=0.8),
            run_time=1.5
        )  # ⏱️ t = 5:30.00
        # self.wait(0.5)

        # --- 60. Transform b + jc to A_2 cos(omega t + phi_2) + j A_2 sin(omega t + phi_2) ---
        eq_euler_1 = Tex(
            r"A_2 \cos(\omega t + \phi_2) + j A_2 \sin(\omega t + \phi_2)",
            font_size=32, color=WHITE
        )
        eq_euler_1.move_to(eq_complex).fix_in_frame()
        self.play(Transform(eq_complex, eq_euler_1), run_time=1)  # ⏱️ t = 5:31.50
        self.wait(0.5)  # ⏱️ t = 5:32.50

        # --- 61. Transform to A_2(cos(omega t + phi_2) + j sin(omega t + phi_2)) ---
        eq_euler_2 = Tex(
            r"A_2 \left( \cos(\omega t + \phi_2) + j \sin(\omega t + \phi_2) \right)",
            font_size=32, color=WHITE
        )
        eq_euler_2.move_to(eq_complex).fix_in_frame()
        self.play(Transform(eq_complex, eq_euler_2), run_time=1)  # ⏱️ t = 5:33.00
        # self.wait(0.4)

        # --- 62. Draw vertical } below the brackets; write = e^j(omega t + phi_2) below it ---
        try:
            left_br = eq_complex.get_part_by_tex(r"\left(")
            right_br = eq_complex.get_part_by_tex(r"\right)")
            bracket_center = (left_br.get_center() + right_br.get_center()) / 2
        except Exception:
            bracket_center = eq_complex.get_center() + 0.3 * DOWN
        brace_curly = Tex(r"\}", font_size=80, color=WHITE)
        brace_curly.rotate(-PI / 2)
        brace_curly.next_to(bracket_center, DOWN, buff=0.12)
        brace_curly.fix_in_frame()
        # self.play(DrawBorderThenFill(brace_curly), run_time=0.5)
        self.wait(9.5)  # ⏱️ t = 5:34.00

        eq_euler_result = Tex(r"= A_2 e^{j(\omega t + \phi_2)}", font_size=32, color=GREEN)
        eq_euler_result.next_to(eq_euler_2, DOWN, buff=0.28).fix_in_frame()
        self.play(DrawBorderThenFill(eq_euler_result), run_time=2)  # ⏱️ t = 5:43.50
        self.wait(2.5)  # ⏱️ t = 5:45.50

        # --- 63. Write "Euler's theorem" below ---
        euler_label = TexText("Euler's theorem", font_size=28, color=YELLOW)
        euler_label.next_to(eq_euler_result, DOWN, buff=0.35).fix_in_frame()
        self.play(DrawBorderThenFill(euler_label), run_time=1)  # ⏱️ t = 5:48.00
        self.wait(12)  # ⏱️ t = 5:49.00

        # --- 64. Fade out everything on the right; shift entire phasor diagram left by 3 ---
        to_fade_right = Group(
            eq_b2_ur, eq_c2_ur, eq_complex,
            eq_euler_result, euler_label
        )
        phasor_diagram = VGroup(
            argand_axes_2, vec_A2, line_b2, line_c2, b_2_target, c_2_target,
            re_right, im_right, arc_phi2_2, label_phi2_2, label_A2_2
        )
        self.play(
            FadeOut(to_fade_right),
            phasor_diagram.animate.shift(3.5 * LEFT),
            run_time=2
        )  # ⏱️ t = 6:01.00
        self.wait(0.5)  # ⏱️ t = 6:03.00

        # --- 65. To the right of diagram: "Three ways of expressing phasors" with underline ---
        title_three_ways = TexText("Three ways of expressing phasors", font_size=50, color=WHITE)
        title_three_ways.next_to(argand_axes_2, RIGHT, buff=0.9).fix_in_frame().shift(4*UP)
        underline_three_ways = Line(LEFT, RIGHT, color=WHITE, stroke_width=2)
        underline_three_ways.set_width(title_three_ways.get_width() * 1.05)
        underline_three_ways.next_to(title_three_ways, DOWN, buff=0.12)
        underline_three_ways.fix_in_frame()
        self.play(FadeIn(title_three_ways), DrawBorderThenFill(underline_three_ways), run_time=1.5)  # ⏱️ t = 6:03.50
        self.wait(2)  # ⏱️ t = 6:05.00

        # --- 66. 1. Polar coordinates: A ∠ φ (angle symbol via \\angle in LaTeX) ---
        line1_polar = Tex(r"1.\quad \text{Polar coordinates: } A \angle \phi", font_size=36, color=WHITE)
        line1_polar.next_to(underline_three_ways, DOWN, buff=0.3).align_to(title_three_ways, LEFT).fix_in_frame()
        self.play(FadeIn(line1_polar), run_time=1)  # ⏱️ t = 6:07.00
        self.wait(4.5)  # ⏱️ t = 6:08.00

        # --- 67. 2. Complex number: b + j c = A cos(ωt + φ) + jA sin(ωt + φ) ---
        line2_complex = Tex(
            r"2.\quad \text{Complex numbers: } b + jc",
            font_size=36, color=WHITE
        )
        line2_complex2 = Tex(
            r"(= A \cos(\omega t + \phi) + j A \sin(\omega t + \phi))",
            font_size=36, color=WHITE
        )
        line2_complex.next_to(line1_polar, DOWN, buff=1.7).align_to(title_three_ways, LEFT).fix_in_frame()
        line2_complex2.next_to(line2_complex, DOWN, buff=0.2).align_to(title_three_ways, LEFT).fix_in_frame().shift(0.5*RIGHT)

        self.play(FadeIn(line2_complex), run_time=1)  # ⏱️ t = 6:12.50
        self.wait(5.5)  # ⏱️ t = 6:13.50
        self.play(FadeIn(line2_complex2), run_time=1)  # ⏱️ t = 6:19.00

        self.wait(5.5)  # ⏱️ t = 6:20.00

        # --- 68. 3. Exponential: A e^{j(ωt + φ)} ---
        line3_exp = Tex(r"3.\quad \text{Exponential: } A e^{j(\omega t + \phi)}", font_size=36, color=WHITE)
        line3_exp.next_to(line2_complex2, DOWN, buff=1.7).align_to(title_three_ways, LEFT).fix_in_frame()
        self.play(FadeIn(line3_exp), run_time=1)  # ⏱️ t = 6:25.50

        # During pause: vertical brace }, "Useful for:", and list (Addition, subtraction, ...)
        three_lines_group = VGroup(line1_polar, line2_complex, line2_complex2, line3_exp)
        brace_top_y = three_lines_group.get_top()[1]
        brace_bottom_y = three_lines_group.get_bottom()[1]
        brace_height = brace_top_y - brace_bottom_y
        brace_x = three_lines_group.get_right()[0] + 0.25
        center_y = (brace_top_y + brace_bottom_y) / 2
        # Custom vertical } as two arcs (top and bottom bulge) in unit height, then scale/place
        arc_top = Arc(start_angle=PI / 2, angle=-PI, radius=0.25, arc_center=np.array([0.25, 0.25, 0]), n_components=8)
        arc_bot = Arc(start_angle=PI / 2, angle=-PI, radius=0.25, arc_center=np.array([0.25, -0.25, 0]), n_components=8)
        vertical_brace = VGroup(arc_top, arc_bot).set_stroke(WHITE, width=2.5)
        vertical_brace = TexText(r"\}",font_size=72)
        vertical_brace.stretch(brace_height, 1).stretch(brace_height/3, 1)
        # vertical_brace.stretch(0.2, 0)
        vertical_brace.move_to(np.array([brace_x + 0.1, center_y, 0]))
        vertical_brace.fix_in_frame()
        self.wait(6.5)  # ⏱️ t = 6:26.50
        self.play(FadeIn(vertical_brace), run_time=1.5)  # ⏱️ t = 6:33.00
        self.wait(0.5)  # ⏱️ t = 6:34.50

        useful_header = TexText(r"\underline{Useful for:}", font_size=32, color=WHITE)
        useful_header.next_to(vertical_brace, RIGHT, buff=0.35).fix_in_frame().shift(1*UP)
        self.play(DrawBorderThenFill(useful_header), run_time=1.5)  # ⏱️ t = 6:35.00
        self.wait(0.5)  # ⏱️ t = 6:36.50

        add_text = Tex(r"\text{Addition,}", font_size=28, color=WHITE)
        add_text.next_to(useful_header, DOWN, buff=0.25).align_to(useful_header, LEFT).fix_in_frame()
        self.play(FadeIn(add_text), run_time=0.5)  # ⏱️ t = 6:37.00
        sub_text = Tex(r"\text{subtraction}", font_size=28, color=WHITE)
        sub_text.next_to(add_text, DOWN, buff=0.15).align_to(useful_header, LEFT).fix_in_frame()
        self.play(FadeIn(sub_text), run_time=0.5)  # ⏱️ t = 6:37.50
        self.wait(0.2)  # ⏱️ t = 6:38.00
        mult_text = Tex(r"\text{multiplication,}", font_size=28, color=WHITE)
        mult_text.next_to(sub_text, DOWN, buff=0.15).align_to(useful_header, LEFT).fix_in_frame()
        self.play(FadeIn(mult_text), run_time=0.5)  # ⏱️ t = 6:38.20
        div_text = Tex(r"\text{division}", font_size=28, color=WHITE)
        div_text.next_to(mult_text, DOWN, buff=0.15).align_to(useful_header, LEFT).fix_in_frame()
        self.play(FadeIn(div_text), run_time=0.5)  # ⏱️ t = 6:38.70
        self.wait(0.5)  # ⏱️ t = 6:39.20
        diff_text = Tex(r"\text{differentiation,}", font_size=28, color=WHITE)
        diff_text.next_to(div_text, DOWN, buff=0.15).align_to(useful_header, LEFT).fix_in_frame()
        self.play(FadeIn(diff_text), run_time=0.5)  # ⏱️ t = 6:39.70
        integ_text = Tex(r"\text{integration}", font_size=28, color=WHITE)
        self.wait(0.3)  # ⏱️ t = 6:40.20
        integ_text.next_to(diff_text, DOWN, buff=0.15).align_to(useful_header, LEFT).fix_in_frame()
        self.play(FadeIn(integ_text), run_time=0.5)  # ⏱️ t = 6:40.50
        self.wait(6)  # ⏱️ t = 6:41.00
        self.play(FlashAround(add_text),FlashAround(sub_text),FlashAround(mult_text),FlashAround(div_text),FlashAround(diff_text),FlashAround(integ_text),run_time=1.5)  # ⏱️ t = 6:47.00
        self.wait(4)  # ⏱️ t = 6:48.50
        # --- 69. Best for: show "Best for:" then animate shift text from Useful for list ---
        best_for_complex = Tex(r"\text{Best for:}", font_size=28, color=YELLOW)
        best_for_complex.next_to(line2_complex2, DOWN, buff=0.15).align_to(title_three_ways, LEFT).fix_in_frame()
        self.play(FadeIn(best_for_complex), run_time=1)  # ⏱️ t = 6:52.50
        self.play(
            add_text.animate.next_to(best_for_complex, RIGHT, buff=0.15),
            run_time=1
        )  # ⏱️ t = 6:53.50
        self.play(
            sub_text.animate.next_to(add_text, RIGHT, buff=0.1),
            run_time=1
        )  # ⏱️ t = 6:54.50
        self.wait(1)  # ⏱️ t = 6:55.50

        eg1_complex = Tex(r"\text{eg. } (b_1 + j c_1)", font_size=28, color=WHITE)
        eg1_complex.next_to(best_for_complex, DOWN, buff=0.1).align_to(title_three_ways, LEFT).fix_in_frame()
        self.play(FadeIn(eg1_complex), run_time=1)  # ⏱️ t = 6:56.50
        eg2_complex = Tex(r"+(b_2 + j c_2)", font_size=28, color=WHITE)
        eg2_complex.next_to(eg1_complex, RIGHT, buff=0.1).fix_in_frame()
        self.play(FadeIn(eg2_complex), run_time=1)  # ⏱️ t = 6:57.50
        eq_complex_add = Tex(r"= (b_1 + b_2) + j(c_1 + c_2)", font_size=28, color=GREEN)
        eq_complex_add.next_to(eg2_complex, RIGHT, buff=0.1).fix_in_frame()
        self.play(FadeIn(eq_complex_add), run_time=1)  # ⏱️ t = 6:58.50
        self.wait(7.5)  # ⏱️ t = 6:59.50

        self.play(
            FadeOut(eg1_complex), FadeOut(eg2_complex), FadeOut(eq_complex_add),
            run_time=1
        )  # ⏱️ t = 7:07.00
        self.wait(1.5)  # ⏱️ t = 7:08.00

        # --- 70. Below polar heading: "Best for:" then shift multiplication, division from list ---
        best_for_polar = Tex(r"\text{Best for:}", font_size=28, color=YELLOW)
        best_for_polar.next_to(line1_polar, DOWN, buff=0.15).align_to(title_three_ways, LEFT).fix_in_frame()
        self.play(FadeIn(best_for_polar), run_time=1)  # ⏱️ t = 7:09.50
        self.play(
            mult_text.animate.next_to(best_for_polar, RIGHT, buff=0.15),
            run_time=1
        )  # ⏱️ t = 7:10.50
        self.play(
            div_text.animate.next_to(mult_text, RIGHT, buff=0.1),
            run_time=1
        )  # ⏱️ t = 7:11.50
        self.wait(4)  # ⏱️ t = 7:12.50

        eg1_polar = Tex(r"\text{eg. } A_1 \angle \phi_1 \times A_2 \angle \phi_2", font_size=28, color=WHITE)
        eg1_polar.next_to(best_for_polar, DOWN, buff=0.1).align_to(title_three_ways, LEFT).fix_in_frame()
        self.play(FadeIn(eg1_polar), run_time=1)  # ⏱️ t = 7:16.50
        eq1_polar = Tex(r"= (A_1 A_2) \angle (\phi_1 + \phi_2)", font_size=28, color=GREEN)
        eq1_polar.next_to(eg1_polar, RIGHT, buff=0.1).fix_in_frame()
        self.play(FadeIn(eq1_polar), run_time=1)  # ⏱️ t = 7:17.50
        self.wait(3.5)  # ⏱️ t = 7:18.50

        eg2_polar = Tex(
            r"\text{eg2. } \frac{A_1 \angle \phi_1}{A_2 \angle \phi_2} = \frac{A_1}{A_2} \angle (\phi_1 - \phi_2)",
            font_size=26, color=WHITE
        )
        eg2_polar.next_to(eg1_polar, DOWN, buff=0.15).align_to(title_three_ways, LEFT).fix_in_frame()
        self.play(FadeIn(eg2_polar), run_time=1)  # ⏱️ t = 7:22.00
        self.wait(9.5)  # ⏱️ t = 7:23.00

        self.play(FadeOut(eg1_polar), FadeOut(eq1_polar), FadeOut(eg2_polar), run_time=1)  # ⏱️ t = 7:32.50
        self.wait(3)  # ⏱️ t = 7:33.50

        # --- 71. Below exponential heading: "Best for:" then shift differentiation, integration from list ---
        best_for_exp = Tex(r"\text{Best for:}", font_size=28, color=YELLOW)
        best_for_exp.next_to(line3_exp, DOWN, buff=0.15).align_to(title_three_ways, LEFT).fix_in_frame()
        self.play(FadeIn(best_for_exp), run_time=1)  # ⏱️ t = 7:36.50
        self.play(
            diff_text.animate.next_to(best_for_exp, RIGHT, buff=0.15),
            run_time=1
        )  # ⏱️ t = 7:37.50
        self.play(
            integ_text.animate.next_to(diff_text, RIGHT, buff=0.1),FadeOut(useful_header), FadeOut(vertical_brace),
            run_time=1
        )  # ⏱️ t = 7:38.50
        # self.wait()
        # self.play( run_time=1)
        self.wait(1)  # ⏱️ t = 7:39.50

        eg1_exp = Tex(r"\text{eg. } \frac{d}{dt} A e^{j(\omega t + \phi)}", font_size=28, color=WHITE)
        eg1_exp.next_to(best_for_exp, DOWN, buff=0.1).align_to(title_three_ways, LEFT).fix_in_frame()
        self.play(FadeIn(eg1_exp), run_time=1)  # ⏱️ t = 7:40.50
        eq1_exp = Tex(r"= (j\omega) A e^{j(\omega t + \phi)}", font_size=28, color=GREEN)
        eq1_exp.next_to(eg1_exp, RIGHT, buff=0.1).fix_in_frame()
        self.wait(4)  # ⏱️ t = 7:41.50
        self.play(FadeIn(eq1_exp), run_time=1)  # ⏱️ t = 7:45.50
        self.wait(2)  # ⏱️ t = 7:46.50

        eg2_exp_left = Tex(r"\text{eg2. } \int A e^{j(\omega t + \phi)} \, dt", font_size=28, color=WHITE)
        eg2_exp_left.next_to(eg1_exp, DOWN, buff=0.15).align_to(title_three_ways, LEFT).fix_in_frame()
        self.play(FadeIn(eg2_exp_left), run_time=1)  # ⏱️ t = 7:48.50
        eq2_exp = Tex(r"= \frac{1}{j\omega} A e^{j(\omega t + \phi)}", font_size=28, color=GREEN)
        eq2_exp.next_to(eg2_exp_left, RIGHT, buff=0.1).fix_in_frame()
        self.play(FadeIn(eq2_exp), run_time=1)  # ⏱️ t = 7:49.50
        self.wait(3)  # long pause  # ⏱️ t = 7:50.50

        self.play(
            FadeOut(eg1_exp), FadeOut(eq1_exp), FadeOut(eg2_exp_left), FadeOut(eq2_exp),
            run_time=1
        )  # ⏱️ t = 7:53.50
        self.wait(5)  # ⏱️ t = 7:54.50

        # --- 71b. Fade out "Best for:" and addition, subtraction, multiplication, etc. texts ---
        to_fade_best_for = Group(
            best_for_complex, best_for_polar, best_for_exp,
            add_text, sub_text, mult_text, div_text, diff_text, integ_text, line2_complex2
        )
        self.play(FadeOut(to_fade_best_for), run_time=1)  # ⏱️ t = 7:59.50
        # self.wait(2)

        # --- 72. Shift phasor diagram down; shift "2. …" block up below "1."; shift "3. …" block up below "2." ---
        phasor_diagram = VGroup(
            argand_axes_2, vec_A2, line_b2, line_c2, b_2_target, c_2_target,
            re_right, im_right, arc_phi2_2, label_phi2_2, label_A2_2
        )
        block_2 = line2_complex
        block_3 = line3_exp
        shift_down = 1.2 * DOWN
        shift_block2 = 1.2*UP
        shift_block3 = 3*UP
        self.play(
            phasor_diagram.animate.shift(shift_down),
            block_2.animate.shift(shift_block2),
            block_3.animate.shift(shift_block3),
            run_time=1.5
        )  # ⏱️ t = 8:00.50
        argand_orig_2 = argand_axes_2.coords_to_point(0, 0)
        self.wait(0.5)  # ⏱️ t = 8:02.00

        # --- 73. Fade in sinusoidal graph axes (t label) and purple curve matching phasor (A_2_display, phi_2_rad) ---
        sine_height = argand_size
        sine_axes = Axes(
            x_range=[0, 2 * PI, PI / 2],
            y_range=[-3.5*4.4/7, 3.5*4.4/7, 1],
            width=8,
            height=sine_height,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        sine_axes.next_to(argand_axes_2, RIGHT, buff=0.5)
        sine_axes.shift((argand_axes_2.get_center()[1] - sine_axes.get_center()[1]) * UP)
        sine_axes.fix_in_frame()
        sine_t_label = Tex(r"t", font_size=32, color=WHITE).next_to(sine_axes.x_axis.get_end(), DOWN, buff=0.1)
        sine_t_label.fix_in_frame()

        def sine_curve_func(t):
            return A_2_display * np.sin(t + phi_2_rad)

        sine_curve = sine_axes.get_graph(sine_curve_func, x_range=[0, 2 * PI], color=PURPLE, stroke_width=4)
        sine_curve.fix_in_frame()
        self.play(DrawBorderThenFill(sine_axes), FadeIn(sine_t_label), FadeIn(sine_curve), run_time=1.0)  # ⏱️ t = 8:02.50
        # self.wait(0.5)

        # --- 74. Fade out A_2, omega t + phi, b_2, c_2, measure lines, and angle arc ---
        to_fade_phasor_labels = Group(
            label_A2_2, label_phi2_2, b_2_target, c_2_target,
            line_b2, line_c2, arc_phi2_2
        )
        self.play(FadeOut(to_fade_phasor_labels), run_time=1)  # ⏱️ t = 8:03.50
        # self.wait(1)

        # --- 75. Fade in glowdot at curve start and horizontal line from phasor tip to dot ---
        curve_start_pt = sine_axes.coords_to_point(0, sine_curve_func(0))
        dot_sine = GlowDot(radius=0.2, color=PURPLE, glow_factor=2.5)
        dot_sine.move_to(curve_start_pt)
        dot_sine.fix_in_frame()
        phasor_tip_0 = argand_axes_2.coords_to_point(A_2_display * np.cos(phi_2_rad), A_2_display * np.sin(phi_2_rad))
        line_phasor_to_dot = Line(phasor_tip_0, dot_sine.get_center(), color=PURPLE, stroke_width=1.5, stroke_opacity=0.9)
        line_phasor_to_dot.fix_in_frame()
        self.play(FadeIn(dot_sine), FadeIn(line_phasor_to_dot), run_time=0.5)  # ⏱️ t = 8:04.50
        # self.wait(0.5)

        # --- 76. Short full-rotation animation: phasor, dot, and line track over one cycle ---
        rot_time_tracker = ValueTracker(0.0)

        def update_rotation(mob, dt):
            t = rot_time_tracker.get_value()
            tip = argand_axes_2.coords_to_point(A_2_display * np.cos(t + phi_2_rad), A_2_display * np.sin(t + phi_2_rad))
            vec_A2.put_start_and_end_on(argand_orig_2, tip)
            dot_sine.move_to(sine_axes.coords_to_point(t, sine_curve_func(t)))
            line_phasor_to_dot.put_start_and_end_on(tip, dot_sine.get_center())

        rot_dummy = Dot().set_opacity(0)
        rot_dummy.add_updater(update_rotation)
        self.add(rot_dummy)
        self.play(
            rot_time_tracker.animate.set_value(2 * PI),
            run_time=4.0,
            rate_func=linear
        )  # ⏱️ t = 8:05.00
        self.play(FadeOut(dot_sine), FadeOut(line_phasor_to_dot), run_time=1)  # ⏱️ t = 8:09.00

        rot_dummy.clear_updaters()
        self.remove(rot_dummy)
        self.wait(1)  # ⏱️ t = 8:10.00

        # --- 77. Fade in "Next Lecture:" upper left, then "Impedance" below ---
        next_lecture_label = TexText("Next Lecture:", font_size=36, color=WHITE)
        next_lecture_label.to_corner(UL, buff=0.5).fix_in_frame().shift(0.8*RIGHT)
        next_lecture_label_underline = Underline(next_lecture_label,buff=0.1)
        self.play(FadeIn(next_lecture_label),FadeIn(next_lecture_label_underline), run_time=1)  # ⏱️ t = 8:11.00
        self.wait(11)  # ⏱️ t = 8:12.00
        impedance_label = TexText("Impedance", font_size=50, color=YELLOW)
        impedance_label.next_to(next_lecture_label, DOWN, buff=0.3).fix_in_frame()
        self.play(DrawBorderThenFill(impedance_label), run_time=1.5)  # ⏱️ t = 8:23.00
        self.wait(6.5)  # ⏱️ t = 8:24.50

        # --- 78. Fade everything out ---
        all_mobs = list(self.mobjects)
        self.play(*[FadeOut(m) for m in all_mobs], run_time=1)  # ⏱️ t = 8:31.00
        # self.wait(0.5)

        logo = ImageMobject('/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Logo/Logo_white.png')
        # logo.scale(0.5)
        logo.fix_in_frame()
        logo.shift(3*UP+2.5*RIGHT)

        logo_text = TexText(r"DECIPHER PHYSICS", font_size=36).set_color(WHITE)
        logo_text.fix_in_frame()
        logo_text.next_to(logo, DOWN, buff=0.05).shift(1*UP)

        # self.wait(1)
        self.play(FadeIn(logo), DrawBorderThenFill(logo_text), run_time=1.0)  # ⏱️ t = 8:32.00
        self.wait(0.5)  # ⏱️ t = 8:33.00

        bullet_strings = [
            r"$\cdot$ 200+ Practice questions for channel videos \\ \& GCSE physics",
            r"$\cdot$ Questions for AC Electricity coming very soon",
            r"$\cdot$ Completely free",
        ]

        bullets = VGroup()
        for text in bullet_strings:
            bullet = TexText(text, font_size=34).set_color(WHITE)
            bullet.fix_in_frame()
            bullets.add(bullet)

        bullets.arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        bullets.move_to(np.array([2.7, 0, 0]))

        bullet_animations = [FadeIn(bullet) for bullet in bullets]
        for animation in bullet_animations:
            self.play(animation, run_time=1.0)  # ⏱️ t = 8:33.50
            self.wait(0.2)  # ⏱️ t = 8:34.50

        app_store_text = TexText(r"iOS App Store: Decipher Physics (link in desc.)", font_size=32).set_color(GREY_B)
        app_store_text.fix_in_frame()
        app_store_text.next_to(bullets, DOWN, aligned_edge=LEFT, buff=1)

        website_text = TexText(r"Website: www.decipherphysics.com", font_size=32).set_color(GREY_B)
        website_text.fix_in_frame()
        website_text.next_to(app_store_text, DOWN, aligned_edge=LEFT, buff=0.35)

        self.play(FadeIn(app_store_text), run_time=1.0)  # ⏱️ t = 8:34.70
        self.play(FadeIn(website_text), run_time=1.0)  # ⏱️ t = 8:35.70
        self.wait(4.8)  # ⏱️ t = 8:36.70

        outro_group = Group(logo, logo_text, bullets, app_store_text, website_text)
        self.play(*(FadeOut(mob) for mob in outro_group), run_time=1.0)  # ⏱️ t = 8:41.50
        self.wait(0.5)  # ⏱️ t = 8:42.50


class PhasorsThumbnail(InteractiveScene):
    """Thumbnail: large 'Phasors' title, static sine + phasor diagram with three curves (different colours), glowdots and lines, then one full rotation."""
    def construct(self):
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.0), 8.0)

        # Same RLC phasor magnitudes and phase as Phas1
        phi = 36.6 * np.pi / 180
        V_Rm, V_Lm, V_Cm = 9.66, 4.55, 11.7
        phase_v_r = -phi
        phase_v_l = -phi - PI / 2
        phase_v_c = -phi + PI / 2

        # Large title in upper half
        title = TexText("Phasors", font_size=240, color=WHITE)
        title.to_edge(UP, buff=0.3)
        title.fix_in_frame()
        self.add(title)

        # Lower half: Argand (left) + sine axes (right), vertically centered together
        graph_center = np.array([0, -1, 0])
        argand_size = 5
        axes = Axes(
            x_range=[0, 2 * PI, PI / 2],
            y_range=[-14, 14, 4],
            width=7,
            height=5,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        axes.move_to(graph_center + np.array([3.25, 0, 0]))
        axes.fix_in_frame()
        x_label = Tex(r"t", font_size=28, color=WHITE).next_to(axes.x_axis.get_end(), DOWN, buff=0.08)
        x_label.fix_in_frame()

        # Three curves, different colours
        color_c, color_r, color_l = TEAL, GOLD, MAROON_C

        def v_c_func(t):
            return V_Cm * np.sin(t + phi - PI / 2)

        def v_r_func(t):
            return V_Rm * np.sin(t + phi)

        def v_l_func(t):
            return V_Lm * np.sin(t + phi + PI / 2)

        v_c_curve = axes.get_graph(v_c_func, x_range=[0, 2 * PI], color=color_c, stroke_width=6)
        v_c_curve.fix_in_frame()
        v_r_curve = axes.get_graph(v_r_func, x_range=[0, 2 * PI], color=color_r, stroke_width=6)
        v_r_curve.fix_in_frame()
        v_l_curve = axes.get_graph(v_l_func, x_range=[0, 2 * PI], color=color_l, stroke_width=6)
        v_l_curve.fix_in_frame()

        argand_axes = Axes(
            x_range=[-14, 14, 4],
            y_range=[-14, 14, 4],
            width=argand_size,
            height=argand_size,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        argand_axes.move_to(graph_center + np.array([-4.25, 0, 0]))
        argand_axes.fix_in_frame()
        orig = argand_axes.coords_to_point(0, 0)

        def get_phasor_arrow(amplitude, phase0, t_val, color):
            v_t = amplitude * np.sin(t_val - phase0)
            x_coord = amplitude * np.cos(t_val - phase0)
            tip = argand_axes.coords_to_point(x_coord, v_t)
            return Arrow(orig, tip, buff=0, stroke_width=4, max_tip_length_to_length_ratio=0.25).set_color(color)

        phasor_v_c = get_phasor_arrow(V_Cm, phase_v_c, 0, color_c)
        phasor_v_r = get_phasor_arrow(V_Rm, phase_v_r, 0, color_r)
        phasor_v_l = get_phasor_arrow(V_Lm, phase_v_l, 0, color_l)
        for p in (phasor_v_c, phasor_v_r, phasor_v_l):
            p.fix_in_frame()

        # Glowdots on curves at t=0 and lines from phasor tips to dots
        dot_c = GlowDot(radius=0.18, color=color_c, glow_factor=2.5)
        dot_c.move_to(axes.coords_to_point(0, v_c_func(0)))
        dot_c.fix_in_frame()
        dot_r = GlowDot(radius=0.18, color=color_r, glow_factor=2.5)
        dot_r.move_to(axes.coords_to_point(0, v_r_func(0)))
        dot_r.fix_in_frame()
        dot_l = GlowDot(radius=0.18, color=color_l, glow_factor=2.5)
        dot_l.move_to(axes.coords_to_point(0, v_l_func(0)))
        dot_l.fix_in_frame()

        tip_c0 = phasor_v_c.get_end()
        tip_r0 = phasor_v_r.get_end()
        tip_l0 = phasor_v_l.get_end()
        line_c = Line(tip_c0, dot_c.get_center(), color=color_c, stroke_width=1.5, stroke_opacity=0.9)
        line_c.fix_in_frame()
        line_r = Line(tip_r0, dot_r.get_center(), color=color_r, stroke_width=1.5, stroke_opacity=0.9)
        line_r.fix_in_frame()
        line_l = Line(tip_l0, dot_l.get_center(), color=color_l, stroke_width=1.5, stroke_opacity=0.9)
        line_l.fix_in_frame()

        self.add(
            argand_axes, axes, x_label,
            v_c_curve, v_r_curve, v_l_curve,
            phasor_v_c, phasor_v_r, phasor_v_l,
            dot_c, dot_r, dot_l,
            line_c, line_r, line_l,
        )
        self.wait(0.5)

        # One full rotation: phasors, dots, and lines track (anticlockwise)
        time_tracker = ValueTracker(0.0)

        def update_all(mob, dt):
            t = time_tracker.get_value()
            vc_t = v_c_func(t)
            vr_t = v_r_func(t)
            vl_t = v_l_func(t)
            x_c = V_Cm * np.cos(t - phase_v_c)
            x_r = V_Rm * np.cos(t - phase_v_r)
            x_l = V_Lm * np.cos(t - phase_v_l)
            tip_c = argand_axes.coords_to_point(x_c, vc_t)
            tip_r = argand_axes.coords_to_point(x_r, vr_t)
            tip_l = argand_axes.coords_to_point(x_l, vl_t)
            phasor_v_c.put_start_and_end_on(orig, tip_c)
            phasor_v_r.put_start_and_end_on(orig, tip_r)
            phasor_v_l.put_start_and_end_on(orig, tip_l)
            dot_c.move_to(axes.coords_to_point(t, vc_t))
            dot_r.move_to(axes.coords_to_point(t, vr_t))
            dot_l.move_to(axes.coords_to_point(t, vl_t))
            line_c.put_start_and_end_on(tip_c, dot_c.get_center())
            line_r.put_start_and_end_on(tip_r, dot_r.get_center())
            line_l.put_start_and_end_on(tip_l, dot_l.get_center())

        updater_dummy = Dot().set_opacity(0)
        updater_dummy.add_updater(update_all)
        self.add(updater_dummy)
        self.play(
            time_tracker.animate.set_value(2 * PI),
            run_time=8.0,
            rate_func=linear
        )
        updater_dummy.clear_updaters()
        self.remove(updater_dummy)
        self.wait(1)
        

class PhasorsThumbnail2(InteractiveScene):
    """Thumbnail: large 'Phasors' title, static sine + phasor diagram with three curves (different colours), glowdots and lines, then one full rotation."""
    def construct(self):
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.0), 8.0)

        # Same RLC phasor magnitudes and phase as Phas1
        phi = 36.6 * np.pi / 180
        V_Rm, V_Lm, V_Cm = 9.66, 4.55, 11.7
        phase_v_r = -phi
        phase_v_l = -phi - PI / 2
        phase_v_c = -phi + PI / 2

        # Large title in upper half
        title = TexText("Phasors", font_size=240, color=WHITE)
        title.to_edge(UP, buff=0.3)
        title.fix_in_frame()
        self.add(title)

        # Lower half: Argand (left) + sine axes (right), vertically centered together
        graph_center = np.array([0, -1, 0])
        argand_size = 5
        axes = Axes(
            x_range=[0, 2 * PI, PI / 2],
            y_range=[-14, 14, 4],
            width=7,
            height=5,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        axes.move_to(graph_center + np.array([3.25, 0, 0]))
        axes.fix_in_frame()
        x_label = Tex(r"t", font_size=28, color=WHITE).next_to(axes.x_axis.get_end(), DOWN, buff=0.08)
        x_label.fix_in_frame()

        # Three curves, different colours
        color_c, color_r, color_l = TEAL, GOLD, MAROON_C

        def v_c_func(t):
            return V_Cm * np.sin(t + phi - PI / 2)

        def v_r_func(t):
            return V_Rm * np.sin(t + phi)

        def v_l_func(t):
            return V_Lm * np.sin(t + phi + PI / 2)

        v_c_curve = axes.get_graph(v_c_func, x_range=[0, 2 * PI], color=color_c, stroke_width=6)
        v_c_curve.fix_in_frame()
        v_r_curve = axes.get_graph(v_r_func, x_range=[0, 2 * PI], color=color_r, stroke_width=6)
        v_r_curve.fix_in_frame()
        v_l_curve = axes.get_graph(v_l_func, x_range=[0, 2 * PI], color=color_l, stroke_width=6)
        v_l_curve.fix_in_frame()

        argand_axes = Axes(
            x_range=[-14, 14, 4],
            y_range=[-14, 14, 4],
            width=argand_size,
            height=argand_size,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        argand_axes.move_to(graph_center + np.array([-4.25, 0, 0]))
        argand_axes.fix_in_frame()
        orig = argand_axes.coords_to_point(0, 0)

        def get_phasor_arrow(amplitude, phase0, t_val, color):
            v_t = amplitude * np.sin(t_val - phase0)
            x_coord = amplitude * np.cos(t_val - phase0)
            tip = argand_axes.coords_to_point(x_coord, v_t)
            return Arrow(orig, tip, buff=0, stroke_width=4, max_tip_length_to_length_ratio=0.25).set_color(color)

        phasor_v_c = get_phasor_arrow(V_Cm, phase_v_c, 0, color_c)
        phasor_v_r = get_phasor_arrow(V_Rm, phase_v_r, 0, color_r)
        phasor_v_l = get_phasor_arrow(V_Lm, phase_v_l, 0, color_l)
        for p in (phasor_v_c, phasor_v_r, phasor_v_l):
            p.fix_in_frame()

        # Glowdots on curves at t=0 and lines from phasor tips to dots
        dot_c = GlowDot(radius=0.18, color=color_c, glow_factor=2.5)
        dot_c.move_to(axes.coords_to_point(0, v_c_func(0)))
        dot_c.fix_in_frame()
        dot_r = GlowDot(radius=0.18, color=color_r, glow_factor=2.5)
        dot_r.move_to(axes.coords_to_point(0, v_r_func(0)))
        dot_r.fix_in_frame()
        dot_l = GlowDot(radius=0.18, color=color_l, glow_factor=2.5)
        dot_l.move_to(axes.coords_to_point(0, v_l_func(0)))
        dot_l.fix_in_frame()

        tip_c0 = phasor_v_c.get_end()
        tip_r0 = phasor_v_r.get_end()
        tip_l0 = phasor_v_l.get_end()
        line_c = Line(tip_c0, dot_c.get_center(), color=color_c, stroke_width=1.5, stroke_opacity=0.9)
        line_c.fix_in_frame()
        line_r = Line(tip_r0, dot_r.get_center(), color=color_r, stroke_width=1.5, stroke_opacity=0.9)
        line_r.fix_in_frame()
        line_l = Line(tip_l0, dot_l.get_center(), color=color_l, stroke_width=1.5, stroke_opacity=0.9)
        line_l.fix_in_frame()

        self.add(
            argand_axes, axes, x_label,
            v_c_curve, v_r_curve, v_l_curve,
            phasor_v_c, phasor_v_r, phasor_v_l,
            # dot_c, dot_r, dot_l,
            # line_c, line_r, line_l,
        )
        self.wait(0.5)

        # One full rotation: phasors, dots, and lines track (anticlockwise)
        time_tracker = ValueTracker(0.0)

        def update_all(mob, dt):
            t = time_tracker.get_value()
            vc_t = v_c_func(t)
            vr_t = v_r_func(t)
            vl_t = v_l_func(t)
            x_c = V_Cm * np.cos(t - phase_v_c)
            x_r = V_Rm * np.cos(t - phase_v_r)
            x_l = V_Lm * np.cos(t - phase_v_l)
            tip_c = argand_axes.coords_to_point(x_c, vc_t)
            tip_r = argand_axes.coords_to_point(x_r, vr_t)
            tip_l = argand_axes.coords_to_point(x_l, vl_t)
            phasor_v_c.put_start_and_end_on(orig, tip_c)
            phasor_v_r.put_start_and_end_on(orig, tip_r)
            phasor_v_l.put_start_and_end_on(orig, tip_l)
            dot_c.move_to(axes.coords_to_point(t, vc_t))
            dot_r.move_to(axes.coords_to_point(t, vr_t))
            dot_l.move_to(axes.coords_to_point(t, vl_t))
            line_c.put_start_and_end_on(tip_c, dot_c.get_center())
            line_r.put_start_and_end_on(tip_r, dot_r.get_center())
            line_l.put_start_and_end_on(tip_l, dot_l.get_center())

        updater_dummy = Dot().set_opacity(0)
        updater_dummy.add_updater(update_all)
        self.add(updater_dummy)
        # self.play(
        #     time_tracker.animate.set_value(2 * PI),
        #     run_time=8.0,
        #     rate_func=linear
        # )
        updater_dummy.clear_updaters()
        self.remove(updater_dummy)
        self.wait(1)
        