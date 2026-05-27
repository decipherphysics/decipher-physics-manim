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


class Impedance1(InteractiveScene):
    def construct(self):
        pass  # Placeholder


class Impedance2(InteractiveScene):
    """DC circuit → zoomed electrons + resistance/heat/R=V/I → AC source + sinusoidal electrons → move up + V,I vs t graph."""
    def construct(self):

        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_5_Impedance/audio/Impedance2.mp3')

        # --- 1. Animate in simple DC circuit (centre): battery left, resistor right (Lecture 6 style) ---
        circuit_center = np.array([0, 0, 0])
        wire_x_left = -2.5
        wire_x_right = 2.5
        wire_y_top = 1.5
        wire_y_bottom = -1.5
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"

        # Battery symbol on left wire, centered vertically (as in Ohm.py)
        line1 = Line(start=np.array([-0.3, -0.3, 0]), end=np.array([0.3, -0.3, 0]), stroke_width=3, color=WHITE)
        line2 = Line(start=np.array([-0.5, -0.1, 0]), end=np.array([0.5, -0.1, 0]), stroke_width=3, color=WHITE)
        line3 = Line(start=np.array([-0.3, 0.1, 0]), end=np.array([0.3, 0.1, 0]), stroke_width=3, color=WHITE)
        line4 = Line(start=np.array([-0.5, 0.3, 0]), end=np.array([0.5, 0.3, 0]), stroke_width=3, color=WHITE)
        connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), stroke_width=2, color=WHITE)
        circuit_battery = VGroup(line1, line2, line3, line4, connecting_line)
        circuit_battery.move_to(np.array([wire_x_left, 0, 0]))
        circuit_plus = TexText("+", font_size=18, color=vibrant_red).set_color(vibrant_red).next_to(line4, UP, buff=0.1).shift(0.15 * RIGHT)
        circuit_minus = TexText(r"$-$", font_size=18, color=vibrant_blue).set_color(vibrant_blue).next_to(line1, DOWN, buff=0.1).shift(0.15 * RIGHT)

        # Wires (battery centered at y=0: top terminal 0.3, bottom -0.3)
        wire_top_from_battery = Line(np.array([wire_x_left, 0.3, 0]), np.array([wire_x_left, wire_y_top, 0]), stroke_color=WHITE, stroke_width=4)
        wire_bottom_from_battery = Line(np.array([wire_x_left, -0.3, 0]), np.array([wire_x_left, wire_y_bottom, 0]), stroke_color=WHITE, stroke_width=4)
        wire_bottom_horizontal = Line(np.array([wire_x_left, wire_y_bottom, 0]), np.array([wire_x_right, wire_y_bottom, 0]), stroke_color=WHITE, stroke_width=4)
        wire_right_vertical = Line(np.array([wire_x_right, wire_y_bottom, 0]), np.array([wire_x_right, wire_y_top, 0]), stroke_color=WHITE, stroke_width=4)
        wire_top_horizontal = Line(np.array([wire_x_right, wire_y_top, 0]), np.array([wire_x_left, wire_y_top, 0]), stroke_color=WHITE, stroke_width=4)

        # Resistor on right wire (gap + rectangle, as in Ohm.py)
        resistor_width = 0.3
        resistor_height = 0.8
        resistor_center_y = 0.0
        wire_right_bottom = Line(np.array([wire_x_right, wire_y_bottom, 0]), np.array([wire_x_right, resistor_center_y - resistor_height / 2, 0]), stroke_color=WHITE, stroke_width=4)
        wire_right_top = Line(np.array([wire_x_right, resistor_center_y + resistor_height / 2, 0]), np.array([wire_x_right, wire_y_top, 0]), stroke_color=WHITE, stroke_width=4)
        resistor_symbol = Rectangle(width=resistor_width, height=resistor_height, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor_symbol.move_to(np.array([wire_x_right, resistor_center_y, 0]))

        circuit_wires = VGroup(wire_top_from_battery, wire_bottom_from_battery, wire_bottom_horizontal, wire_right_bottom, wire_right_top, wire_top_horizontal)
        self.play(
            DrawBorderThenFill(circuit_battery),
            DrawBorderThenFill(circuit_wires),
            DrawBorderThenFill(circuit_plus),
            DrawBorderThenFill(circuit_minus),
            DrawBorderThenFill(resistor_symbol),
            run_time=1.5
        )  # ⏱️ t = 0:00.00
        self.wait(1)  # ⏱️ t = 0:01.50

        # --- 2. Fade in zoomed view of electrons (inset to the RIGHT, zoom on resistor) ---
        measurement_point = np.array([wire_x_right, resistor_center_y, 0])
        point_marker = TexText(r"$\times$", font_size=24, color=YELLOW)
        point_marker.move_to(measurement_point)
        zoom_box_center = np.array([5, 0, 0])
        zoom_box = Rectangle(width=3.5, height=2.8, stroke_color=YELLOW, stroke_width=3, fill_opacity=0)
        zoom_box.move_to(zoom_box_center)
        diagonal_line1 = Line(measurement_point, zoom_box.get_corner(DL), stroke_color=YELLOW, stroke_width=2)
        diagonal_line2 = Line(measurement_point, zoom_box.get_corner(UL), stroke_color=YELLOW, stroke_width=2)
        self.play(FadeIn(point_marker))  # ⏱️ t = 0:02.50
        # self.wait(0.3)
        self.play(ShowCreation(diagonal_line1), ShowCreation(diagonal_line2), ShowCreation(zoom_box), run_time=1.5)  # ⏱️ t = 0:03.50
        self.wait(0.5)  # ⏱️ t = 0:05.00

        # Nuclei (protons) filling the entire zoom inset
        def create_nucleus():
            core = GlowDot(radius=0.08, color=RED_C, glow_factor=1.8)
            return core
        nuclei_group = Group()
        nr, nc = 10, 9
        sx, sy = 0.38, 0.28
        for i in range(nr):
            for j in range(nc):
                nuc = create_nucleus()
                nuc.move_to(zoom_box_center + np.array([(j - nc / 2 + 0.5) * sx, (i - nr / 2 + 0.5) * sy, 0]))
                nuc.set_z_index(12)
                nuclei_group.add(nuc)
        conductor_left_x = zoom_box.get_left()[0] + 0.12
        conductor_right_x = zoom_box.get_right()[0] - 0.12
        conductor_top_y = zoom_box.get_top()[1] - 0.12
        conductor_bottom_y = zoom_box.get_bottom()[1] + 0.12

        # Electrons in a regular array with only a small random deviation
        ne_r, ne_c = 8, 8
        ex, ey = 0.42, 0.32
        dev = 0.06  # small random deviation from grid
        zoom_electrons = []
        for i in range(ne_r):
            for j in range(ne_c):
                electron = GlowDot(radius=0.07, color=BLUE_C, glow_factor=2.0)
                base_x = zoom_box_center[0] + (j - ne_c / 2 + 0.5) * ex
                base_y = zoom_box_center[1] + (i - ne_r / 2 + 0.5) * ey
                x_pos = base_x + np.random.uniform(-dev, dev)
                y_pos = base_y + np.random.uniform(-dev, dev)
                electron.move_to(np.array([x_pos, y_pos, 0]))
                electron.set_z_index(15)
                zoom_electrons.append(electron)
        # Small blue tracing tail for each electron (cleared on wrap so no line across inset)
        electron_trails = []
        for e in zoom_electrons:
            trail = TracingTail(
                e,
                time_traced=0.35,
                stroke_width=(0, 1.5),
                stroke_opacity=(0, 0.7),
                stroke_color=BLUE_C,
            )
            trail.set_z_index(14)
            electron_trails.append(trail)
        self.add(*electron_trails)
        self.play(FadeIn(nuclei_group), *[FadeIn(e) for e in zoom_electrons], run_time=1.5)  # ⏱️ t = 0:05.50
        self.wait(0.5)  # ⏱️ t = 0:07.00

        # Steady drift updater (DC); clear tail when electron wraps at boundary
        drift_speed = 0.7
        random_strength = 0.35

        def make_dc_updater(trail):
            def upd(mob, dt):
                pos = mob.get_center()
                dy = drift_speed * dt
                dx = random_strength * dt * (np.random.random() - 0.5)
                dy += random_strength * dt * (np.random.random() - 0.5)
                new_x = np.clip(pos[0] + dx, conductor_left_x, conductor_right_x)
                new_y = pos[1] + dy
                wrapped = False
                if new_y < conductor_bottom_y:
                    new_y = conductor_top_y + (new_y - conductor_bottom_y)
                    wrapped = True
                if new_y > conductor_top_y:
                    new_y = conductor_bottom_y + (new_y - conductor_top_y)
                    wrapped = True
                if wrapped:
                    trail.traced_points = []
                    trail.time = 0.0
                    trail.set_points_as_corners([np.array([new_x, new_y, 0])])
                mob.move_to(np.array([new_x, new_y, 0]))
            return upd

        for e, trail in zip(zoom_electrons, electron_trails):
            e.add_updater(make_dc_updater(trail))
        # self.wait(3)

        # --- 3. Orange/red heat overlay on zoom inset, then "Resistance" below ---
        heat_overlay = Rectangle(
            width=zoom_box.get_width() + 0.1,
            height=zoom_box.get_height() + 0.1,
            fill_color=interpolate_color(RED, ORANGE, 0.5),
            fill_opacity=0.2,
            stroke_width=0
        )
        heat_overlay.move_to(zoom_box_center)
        heat_overlay.set_z_index(11)
        self.play(FadeIn(heat_overlay), run_time=7)  # ⏱️ t = 0:07.50
        resistance_text = TexText("Resistance", font_size=36, color=WHITE)
        resistance_text.next_to(zoom_box, DOWN, buff=0.35)
        resistance_text_ul = Underline(resistance_text,buff=0.1)
        self.wait(1.5)  # ⏱️ t = 0:14.50

        # --- 4. Fade in "→ energy lost as heat" then R = V/I (colour coded) ---
        energy_text = TexText(r"Energy dissipated as heat", font_size=32, color=WHITE)
        energy_text.next_to(resistance_text, DOWN, buff=0.25)
        self.play(FadeIn(energy_text), run_time=1)  # ⏱️ t = 0:16.00
        self.wait(5)  # ⏱️ t = 0:17.00
        self.play(DrawBorderThenFill(resistance_text),DrawBorderThenFill(resistance_text_ul), run_time=1)  # ⏱️ t = 0:22.00
        self.wait(5)  # ⏱️ t = 0:23.00
        r_vi_text = Tex(r"\frac{\text{Voltage }V}{\text{Current }I}", font_size=40, color=WHITE, t2c={"R": PURPLE_A, "V": TEAL, "I": RED_A, r"\text{Voltage }": WHITE})
        r_vi_text.next_to(energy_text, DOWN, buff=0.3)
        self.play(FadeIn(r_vi_text), run_time=1)  # ⏱️ t = 0:28.00
        self.wait(2.5)  # ⏱️ t = 0:29.00
        r_vi_text2 = Tex(r"\text{For resistive circuits: }R = ", font_size=40, color=WHITE, t2c={"R": PURPLE_A, "V": TEAL, "I": RED_A}).next_to(r_vi_text, LEFT, buff=0.15)
        self.play(FadeIn(r_vi_text2))  # ⏱️ t = 0:31.50
        self.wait(6.5)  # ⏱️ t = 0:32.50
        # --- 5. Pause electrons, fade out heat overlay, fade out battery, fade in AC source ---
        for e in zoom_electrons:
            e.clear_updaters()
        # (tails keep following electron positions; no updater needed for them)
        self.play(FadeOut(heat_overlay),FadeOut(circuit_battery), FadeOut(circuit_plus), FadeOut(circuit_minus), run_time=1.5)  # ⏱️ t = 0:39.00

        # AC voltage source symbol (phasors lecture style), centered on left wire
        ac_source_position = np.array([wire_x_left, 0, 0])
        ac_radius = 0.3
        ac_source_circle = Circle(radius=ac_radius, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        ac_source_circle.move_to(ac_source_position)
        wave_pts = []
        for i in range(50):
            t = i / 49
            x = (t - 0.5) * ac_radius * 1.6
            y = 0.5 * ac_radius * np.sin(2 * PI * t)
            wave_pts.append([x, y, 0])
        ac_source_wave = VMobject()
        ac_source_wave.set_points_as_corners(wave_pts)
        ac_source_wave.set_stroke(color=TEAL, width=4)
        ac_source_wave.move_to(ac_source_position)
        ac_source_symbol = VGroup(ac_source_circle, ac_source_wave)
        self.play(FadeIn(ac_source_symbol), run_time=1)  # ⏱️ t = 0:40.50

        # --- 6. Restart electrons with sinusoidal drift (I ∝ sin(ωt): full back-and-forth); fade in heat overlay ---
        omega_ac = 2 * PI / 4.0
        time_tracker = ValueTracker(0.0)

        def make_ac_updater(zoom_rect, trail):
            """Use zoom_rect so boundaries work after the group is shifted; clear tail on wrap."""
            def upd(mob, dt):
                t = time_tracker.get_value()
                # Resistive AC: I ∝ sin(ωt) => drift velocity ∝ sin(ωt); full reversal when sin < 0
                mult = np.sin(omega_ac * t)
                pos = mob.get_center()
                dy = drift_speed * mult * dt
                dx = random_strength * dt * (np.random.random() - 0.5)
                dy += random_strength * 0.5 * dt * (np.random.random() - 0.5)
                cl = zoom_rect.get_left()[0] + 0.12
                cr = zoom_rect.get_right()[0] - 0.12
                ct = zoom_rect.get_top()[1] - 0.12
                cb = zoom_rect.get_bottom()[1] + 0.12
                new_x = np.clip(pos[0] + dx, cl, cr)
                new_y = pos[1] + dy
                wrapped = False
                if new_y < cb:
                    new_y = ct + (new_y - cb)
                    wrapped = True
                if new_y > ct:
                    new_y = cb + (new_y - ct)
                    wrapped = True
                if wrapped:
                    trail.traced_points = []
                    trail.time = 0.0
                    trail.set_points_as_corners([np.array([new_x, new_y, 0])])
                mob.move_to(np.array([new_x, new_y, 0]))
            return upd

        for e, trail in zip(zoom_electrons, electron_trails):
            e.add_updater(make_ac_updater(zoom_box, trail))
        dummy = Dot().set_opacity(0)
        dummy.add_updater(lambda m, dt: time_tracker.increment_value(dt))
        self.add(dummy)
        self.play(FadeIn(heat_overlay), run_time=7)  # ⏱️ t = 0:41.50

        self.wait(4.5)  # ⏱️ t = 0:48.50

        # --- 7. Animate everything up to upper half (pause electron updaters during shift) ---
        for e in zoom_electrons:
            e.clear_updaters()
        self.remove(dummy)
        # shift_up = np.array([0, 1.6, 0])
        # upper_group = Group(
        #     point_marker, diagonal_line1, diagonal_line2, zoom_box, nuclei_group,
        #     *zoom_electrons, heat_overlay, resistance_text, energy_text, r_vi_text,
        #     circuit_wires, resistor_symbol, ac_source_symbol
        # )
        # self.play(upper_group.animate.shift(shift_up), run_time=1.2)
        # self.wait(0.3)
        # # Re-add AC updaters so electrons keep oscillating after the move (tails already in scene)
        # for e, trail in zip(zoom_electrons, electron_trails):
        #     e.add_updater(make_ac_updater(zoom_box, trail))
        # dummy.add_updater(lambda m, dt: time_tracker.increment_value(dt))
        # self.add(dummy)
        # self.wait(0.5)

        # --- 8. Pause electrons, fade out zoomed inset and "for resistive circuits..." ---
        zoom_inset_group = Group(
            point_marker, diagonal_line1, diagonal_line2, zoom_box, nuclei_group,
            *zoom_electrons, heat_overlay
        )
        self.remove(*electron_trails)
        self.play(
            FadeOut(zoom_inset_group),
            FadeOut(r_vi_text2),
            run_time=1
        )  # ⏱️ t = 0:53.00
        self.wait(0.5)  # ⏱️ t = 0:54.00

        # --- 9. Shift V/I text left; add } and "Depends on:" (with underline); move Resistance, fade in Capacitance, Inductance ---
        r_vi_text.generate_target()
        r_vi_text.target.move_to(np.array([-0.5, -3, 0]))
        self.play(MoveToTarget(r_vi_text), run_time=1)  # ⏱️ t = 0:54.50
        brace_r = Tex(r"\}", font_size=90)
        brace_r.next_to(r_vi_text, RIGHT, buff=0.2)
        depends_title = TexText("Depends on:", font_size=36, color=WHITE)
        depends_title.next_to(brace_r, UP, buff=0.3).shift(RIGHT * 1.4)
        depends_ul = Underline(depends_title)
        self.play(DrawBorderThenFill(brace_r), DrawBorderThenFill(depends_title), DrawBorderThenFill(depends_ul), run_time=1)  # ⏱️ t = 0:55.50
        # self.wait(0.5)
        resistance_text.generate_target()
        resistance_text.target.next_to(depends_ul, DOWN, buff=0.2)
        self.play(
            FadeOut(resistance_text_ul),
            FadeOut(energy_text),
            MoveToTarget(resistance_text),
            run_time=1
        )  # ⏱️ t = 0:56.50
        self.wait(0.5)  # ⏱️ t = 0:57.50
        capacitance_text = TexText("Capacitance", font_size=36, color=WHITE)
        capacitance_text.next_to(resistance_text, DOWN, buff=0.25).align_to(resistance_text, LEFT)
        self.play(DrawBorderThenFill(capacitance_text), run_time=0.75)  # ⏱️ t = 0:58.00
        self.wait(0.5)  # ⏱️ t = 0:58.75
        inductance_text = TexText("Inductance", font_size=36, color=WHITE)
        inductance_text.next_to(capacitance_text, DOWN, buff=0.2).align_to(resistance_text, LEFT)
        self.play(DrawBorderThenFill(inductance_text), run_time=0.75)  # ⏱️ t = 0:59.25
        self.wait(0.5)  # ⏱️ t = 1:00.00

        # --- 10. Fade out everything ---
        self.play(
            FadeOut(r_vi_text),
            FadeOut(brace_r),
            FadeOut(depends_title),
            FadeOut(depends_ul),
            FadeOut(resistance_text),
            FadeOut(capacitance_text),
            FadeOut(inductance_text),
            FadeOut(circuit_wires),
            FadeOut(resistor_symbol),
            FadeOut(ac_source_symbol),
            run_time=1
        )  # ⏱️ t = 1:00.50
        # self.wait(0.5)

        # --- 11. Right side: zoomed 3D capacitor (CEnergy2 style) ---
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.0), 8.0)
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

        cap_center_x = 3.0
        top_plate_3d = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        top_plate_3d.move_to(np.array([cap_center_x, plate_separation/2, 0]))
        bottom_plate_3d = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        bottom_plate_3d.move_to(np.array([cap_center_x, -plate_separation/2, 0]))
        wire_length = 0.75
        wire_radius = 0.08
        top_wire_3d = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire_3d.move_to(top_plate_3d.get_center() + np.array([0, plate_thickness/2 + wire_length/2, 0]))
        top_wire_3d.set_color(metallic_silver)
        bottom_wire_3d = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire_3d.move_to(bottom_plate_3d.get_center() + np.array([0, -plate_thickness/2 - wire_length/2, 0]))
        bottom_wire_3d.set_color(metallic_silver)
        capacitor_3d_group = Group(top_plate_3d, bottom_plate_3d, top_wire_3d, bottom_wire_3d)
        self.play(DrawMeshThenFill3D(capacitor_3d_group), run_time=1.5)  # ⏱️ t = 1:01.50
        self.wait(3)  # ⏱️ t = 1:03.00

        # --- 12. Plates turn red/blue; field lines fade in ---
        plate_span_y = plate_separation - plate_thickness
        edge_buffer = 0.2
        num_ax, num_az = 5, 5
        arrow_sx = (plate_width - 2*edge_buffer) / (num_ax - 1) if num_ax > 1 else 0
        arrow_sz = (plate_height - 2*edge_buffer) / (num_az - 1) if num_az > 1 else 0
        field_lines_3d = Group()
        cap_center = np.array([cap_center_x, 0, 0])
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
        self.add(field_lines_3d)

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

        for arr in field_lines_3d:
            set_arrow3d_opacity(arr, 0)

        def set_plates_red_blue(alpha):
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
        dummy_f = Dot().set_opacity(0)
        self.add(dummy_f)
        self.play(UpdateFromAlphaFunc(dummy_f, lambda m, a: set_plates_red_blue(a), run_time=3))  # ⏱️ t = 1:06.00
        self.remove(dummy_f)
        self.wait(1.5)  # ⏱️ t = 1:09.00

        # --- 13. Reverse: plates silver, field lines invisible ---
        def set_plates_silver(alpha):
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
        dummy_f2 = Dot().set_opacity(0)
        self.add(dummy_f2)
        self.play(UpdateFromAlphaFunc(dummy_f2, lambda m, a: set_plates_silver(a), run_time=1.5))  # ⏱️ t = 1:10.50
        self.remove(dummy_f2)
        self.remove(field_lines_3d)
        self.wait(0.5)  # ⏱️ t = 1:12.00

        # --- 14. DC series circuit with capacitor on the LEFT (battery back, capacitor where resistor was) ---
        circuit2_wire_x_left = -5.5
        circuit2_wire_x_right = -0.5
        circuit_battery2 = VGroup(
            Line(np.array([-0.3, -0.3, 0]), np.array([0.3, -0.3, 0]), stroke_width=3, color=WHITE),
            Line(np.array([-0.5, -0.1, 0]), np.array([0.5, -0.1, 0]), stroke_width=3, color=WHITE),
            Line(np.array([-0.3, 0.1, 0]), np.array([0.3, 0.1, 0]), stroke_width=3, color=WHITE),
            Line(np.array([-0.5, 0.3, 0]), np.array([0.5, 0.3, 0]), stroke_width=3, color=WHITE),
            Line(np.array([0, -0.1, 0]), np.array([0, 0.1, 0]), stroke_width=2, color=WHITE),
        )
        circuit_battery2.move_to(np.array([circuit2_wire_x_left, 0, 0]))
        plus2 = TexText("+", font_size=18, color=vibrant_red).set_color(vibrant_red).next_to(circuit_battery2[3], UP, buff=0.1).shift(0.15*RIGHT)
        minus2 = TexText(r"$-$", font_size=18, color=vibrant_blue).set_color(vibrant_blue).next_to(circuit_battery2[0], DOWN, buff=0.1).shift(0.15*RIGHT)
        wire_top2 = Line(np.array([circuit2_wire_x_left, 0.3, 0]), np.array([circuit2_wire_x_left, wire_y_top, 0]), stroke_color=WHITE, stroke_width=4)
        wire_bot2 = Line(np.array([circuit2_wire_x_left, -0.3, 0]), np.array([circuit2_wire_x_left, wire_y_bottom, 0]), stroke_color=WHITE, stroke_width=4)
        wire_h_bot2 = Line(np.array([circuit2_wire_x_left, wire_y_bottom, 0]), np.array([circuit2_wire_x_right, wire_y_bottom, 0]), stroke_color=WHITE, stroke_width=4)
        wire_r_bot2 = Line(np.array([circuit2_wire_x_right, wire_y_bottom, 0]), np.array([circuit2_wire_x_right, -0.1, 0]), stroke_color=WHITE, stroke_width=4)
        wire_r_top2 = Line(np.array([circuit2_wire_x_right, 0.1, 0]), np.array([circuit2_wire_x_right, wire_y_top, 0]), stroke_color=WHITE, stroke_width=4)
        wire_h_top2 = Line(np.array([circuit2_wire_x_right, wire_y_top, 0]), np.array([circuit2_wire_x_left, wire_y_top, 0]), stroke_color=WHITE, stroke_width=4)
        cap_gap = 0.1
        cap_line_top = Line(np.array([circuit2_wire_x_right - 0.4, cap_gap, 0]), np.array([circuit2_wire_x_right + 0.4, cap_gap, 0]), stroke_color=WHITE, stroke_width=4)
        cap_line_bot = Line(np.array([circuit2_wire_x_right - 0.4, -cap_gap, 0]), np.array([circuit2_wire_x_right + 0.4, -cap_gap, 0]), stroke_color=WHITE, stroke_width=4)
        circuit_cap_symbol = VGroup(cap_line_top, cap_line_bot)
        circuit_wires2 = VGroup(wire_top2, wire_bot2, wire_h_bot2, wire_r_bot2, wire_r_top2, wire_h_top2)
        circuit_wires2.fix_in_frame()
        circuit_battery2.fix_in_frame()
        plus2.fix_in_frame()
        minus2.fix_in_frame()
        circuit_cap_symbol.fix_in_frame()
        self.play(
            DrawBorderThenFill(circuit_battery2),
            DrawBorderThenFill(circuit_wires2),
            DrawBorderThenFill(plus2),
            DrawBorderThenFill(minus2),
            DrawBorderThenFill(circuit_cap_symbol),
            run_time=1.5
        )  # ⏱️ t = 1:12.50
        self.wait(2)  # ⏱️ t = 1:14.00

        # --- 15. Charging: 3D diagram + circuit wires (top path red, bottom path blue) ---
        upper_circuit_wires = VGroup(wire_top2, wire_h_top2, wire_r_top2)
        lower_circuit_wires = VGroup(wire_bot2, wire_h_bot2, wire_r_bot2)
        self.add(field_lines_3d)
        for arr in field_lines_3d:
            set_arrow3d_opacity(arr, 0)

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
        self.play(UpdateFromAlphaFunc(dummy_charge, lambda m, a: update_charging(m, a), run_time=3))  # ⏱️ t = 1:16.00
        self.remove(dummy_charge)
        self.wait(5)  # ⏱️ t = 1:19.00

        # --- 16. Reverse: circuit wires and capacitor back to white; 3D plates silver; field lines invisible ---
        def reverse_to_neutral(alpha):
            # alpha 0 = current (charged), alpha 1 = neutral (white/silver)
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
        self.play(UpdateFromAlphaFunc(dummy_rev, lambda m, a: reverse_to_neutral(a), run_time=1.5))  # ⏱️ t = 1:24.00
        self.remove(dummy_rev)
        self.remove(field_lines_3d)
        self.wait(0.5)  # ⏱️ t = 1:25.50

        # --- 17. Fade out battery, fade in AC voltage source between the plates (in the circuit) ---
        ac_source_position2 = np.array([circuit2_wire_x_left, 0, 0])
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
            run_time=1.5
        )  # ⏱️ t = 1:26.00
        self.wait(0.5)  # ⏱️ t = 1:27.50

        # --- 18. AC capacitor: colours red -> white -> blue (and vice versa); field lines both directions ---
        # Upward-pointing field lines (for when polarity reverses)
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

        omega_ac_cap = 2 * PI / 3.0  # period 3 seconds
        ac_duration = 15.0  # 3 cycles
        time_tracker_ac = ValueTracker(0.0)

        def ac_phase_to_top_color(s):
            # s in [-1, 1]: 1 -> red, 0 -> white, -1 -> blue
            if s >= 0:
                return interpolate_color(WHITE, vibrant_red, s)
            return interpolate_color(WHITE, vibrant_blue, -s)

        def ac_phase_to_bottom_color(s):
            # opposite: 1 -> blue, 0 -> white, -1 -> red
            if s >= 0:
                return interpolate_color(WHITE, vibrant_blue, s)
            return interpolate_color(WHITE, vibrant_red, -s)

        # Add/remove field-line groups from the scene so invisible arrows are not drawn (avoids black artifact)
        field_visibility_threshold = 0.02
        down_arrows_in_scene = [False]
        up_arrows_in_scene = [False]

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
            # Down arrows: add when visible, remove when invisible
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
            # Up arrows: add when visible, remove when invisible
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

        # Start with both arrow groups removed so we add them only when they become visible
        self.remove(field_lines_3d)
        self.remove(field_lines_3d_up)
        dummy_ac = Dot().set_opacity(0)
        dummy_ac.add_updater(update_ac_capacitor)
        # self.wait(1)
        self.add(dummy_ac)
        self.play(time_tracker_ac.animate.set_value(ac_duration), run_time=15, rate_func=linear)  # ⏱️ t = 1:28.00
        dummy_ac.clear_updaters()
        self.remove(dummy_ac)
        # self.wait(1)

        # --- 19. Charging one more time (from neutral to charged) ---
        self.add(field_lines_3d)
        dummy_charge2 = Dot().set_opacity(0)
        self.add(dummy_charge2)
        self.play(UpdateFromAlphaFunc(dummy_charge2, lambda m, a: update_charging(m, a), run_time=0.75))  # ⏱️ t = 1:43.00
        self.remove(dummy_charge2)
        self.wait(3.75)  # ⏱️ t = 1:43.75

        # --- 20. +Q and -Q labels, measure line, V (positioned well right and up/down of plates) ---
        plus_q_tex = Tex(r"+Q", font_size=32).set_color(vibrant_red)
        minus_q_tex = Tex(r"-Q", font_size=32).set_color(vibrant_blue)
        q_offset_x = plate_width/2 + 1.2
        q_offset_y = 0.45
        plus_q_tex.move_to(cap_center + np.array([q_offset_x, plate_separation/2 + q_offset_y, 0]))
        minus_q_tex.move_to(cap_center + np.array([q_offset_x, -plate_separation/2 - q_offset_y, 0]))
        plus_q_tex.fix_in_frame()
        minus_q_tex.fix_in_frame()
        self.play(DrawBorderThenFill(plus_q_tex), DrawBorderThenFill(minus_q_tex), run_time=1)  # ⏱️ t = 1:47.50
        self.wait(0.5)  # ⏱️ t = 1:48.50
        measure_offset_x = plate_width/2 + 1.15
        measure_line_start = cap_center + np.array([measure_offset_x, -plate_separation/2, 0])
        measure_line_end = cap_center + np.array([measure_offset_x, plate_separation/2, 0])
        measure_line = MeasureLine(start=measure_line_start, end=measure_line_end, stroke_color=WHITE, stroke_width=3)
        v_tex = Tex("V", font_size=36).set_color(TEAL)
        v_tex.next_to(measure_line, RIGHT, buff=0.2)
        v_tex.fix_in_frame()
        self.play(DrawBorderThenFill(measure_line), run_time=0.8)  # ⏱️ t = 1:49.00
        self.play(FadeIn(v_tex), run_time=0.7)  # ⏱️ t = 1:49.80
        self.wait(0.5)  # ⏱️ t = 1:50.50
        self.play(
            FlashAround(v_tex, color=YELLOW, time_width=0.8),
            run_time=1
        )  # ⏱️ t = 1:51.00
        # self.wait(1)

        # --- 20b. Animate in C = Q/V below capacitor: shift +Q and -Q to numerator (as single Q, silver), V to denominator; fade in C = and fraction line; fade out measure_line ---
        eq_cqv = Tex(r"C = \frac{Q(t)}{V(t)}", font_size=36, color=WHITE, t2c={"C": WHITE, "Q": metallic_silver, "V": TEAL})
        eq_cqv.next_to(cap_center + np.array([0, -plate_separation - 0.6, 0]), DOWN, buff=0.25)
        eq_cqv.fix_in_frame()
        try:
            q_part = eq_cqv.get_part_by_tex("Q")
            v_part = eq_cqv.get_part_by_tex("V")
        except Exception:
            q_part = eq_cqv[0]  # fallback
            v_part = eq_cqv[0]
        q_pos = q_part.get_center()
        v_pos = v_part.get_center()
        q_part.set_opacity(0)
        v_part.set_opacity(0)
        q_target = Tex("Q", font_size=36).set_color(metallic_silver).move_to(q_pos).fix_in_frame()
        self.play(
            FadeOut(plus_q_tex),
            FadeOut(minus_q_tex),
            v_tex.animate.move_to(v_pos),
            FadeIn(eq_cqv),
            FadeIn(q_target),
            FadeOut(measure_line),
            run_time=1.5
        )  # ⏱️ t = 1:52.00
        self.wait(4.5)  # ⏱️ t = 1:53.50
        plus_q_tex = q_target  # so shift_group and later code still reference the Q in the equation
        self.play(
            FlashAround(v_tex, color=YELLOW, time_width=0.8),
            FlashAround(ac_source_symbol2, color=YELLOW, time_width=0.8),
            run_time=1.5
        )  # ⏱️ t = 1:58.00
        self.wait(1.5)  # ⏱️ t = 1:59.50
        # --- 21. Back to neutral (equation C = Q/V stays; we shift it up later) ---
        dummy_rev2 = Dot().set_opacity(0)
        self.add(dummy_rev2)
        self.play(
            UpdateFromAlphaFunc(dummy_rev2, lambda m, a: reverse_to_neutral(a)),
            run_time=3
        )  # ⏱️ t = 2:01.00
        self.remove(dummy_rev2)
        self.remove(field_lines_3d)
        self.wait(3)  # ⏱️ t = 2:04.00

        # --- 22. Shift up everything on screen (including C = Q/V equation; field lines re-added later) ---
        shift_y = 1.8
        everything_shift = np.array([0, shift_y, 0])
        shift_group = Group(
            circuit_wires2, circuit_cap_symbol, ac_source_symbol2,
            top_plate_3d, bottom_plate_3d, top_wire_3d, bottom_wire_3d,
            eq_cqv, plus_q_tex, v_tex,
        )
        self.play(shift_group.animate.shift(everything_shift), run_time=1.5)  # ⏱️ t = 2:07.00
        # Move field line groups so when we add them back later they appear in the shifted position
        field_lines_3d.shift(everything_shift)
        field_lines_3d_up.shift(everything_shift)
        self.wait(0.5)  # ⏱️ t = 2:08.50
        I_tex = TexText(r"$I =$ ?",font_size=52,t2c={r"I":RED_A}).move_to(np.array([3,-1.75,0]))
        self.play(DrawBorderThenFill(I_tex),run_time=2)  # ⏱️ t = 2:09.00
        self.wait(4)  # ⏱️ t = 2:11.00
        I_tex2 = TexText(r"$I(t) = \frac{dQ(t)}{dt}$",font_size=52,t2c={r"I":RED_A,r"Q":metallic_silver}).move_to(np.array([3,-1.75,0]))
        self.play(ReplacementTransform(I_tex ,I_tex2),run_time=1.5)  # ⏱️ t = 2:15.00
        self.wait(1.5)  # ⏱️ t = 2:16.50
        self.play(FadeOut(I_tex2))  # ⏱️ t = 2:18.00



        # --- 23. V, Q, I vs t graph below the circuit (0 to 2π like phasors lecture) ---
        graph_center = np.array([-3, -2.2, 0])
        graph_axes = Axes(
            x_range=[0, 2*PI, PI/2],
            y_range=[-1.2, 1.2, 0.5],
            width=5.5,
            height=2.8,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        graph_axes.move_to(graph_center)
        graph_axes.fix_in_frame()
        t_label = Tex("t", font_size=28, color=WHITE).next_to(graph_axes.x_axis.get_end(), DOWN, buff=0.08)
        t_label.fix_in_frame()
        vqi_label = Tex(r"V,\;Q,\;I", font_size=28, color=WHITE, t2c={"V": TEAL, "Q": metallic_silver, "I": RED_A}).next_to(graph_axes.y_axis.get_end(), LEFT, buff=0.08)
        vqi_label.fix_in_frame()
        self.play(DrawBorderThenFill(graph_axes), DrawBorderThenFill(t_label), DrawBorderThenFill(vqi_label), run_time=1.5)  # ⏱️ t = 2:19.00
        self.wait(2)  # ⏱️ t = 2:20.50

        # --- 24. Fade in voltage curve (V = sin(t)); Q = C*V with C=0.75 so Q has smaller amplitude ---
        C_cap = 0.75
        voltage_curve = graph_axes.get_graph(lambda t: np.sin(t), x_range=[0, 2*PI], color=TEAL, stroke_width=4)
        voltage_curve.fix_in_frame()
        self.play(ShowCreation(voltage_curve), run_time=1.5)  # ⏱️ t = 2:22.50
        self.wait(2)  # ⏱️ t = 2:24.00

        # --- 25. Animate shift C = Q/V equation to equation-block position and transform to Q = C V (no separate Q=CV equation) ---
        eq_anchor = graph_axes.get_corner(UR) + np.array([2.4, 0, 0])
        it_eq1_placeholder = Tex(r"I(t) = \frac{dQ(t)}{dt}", font_size=32, color=WHITE, t2c={"I": RED_A, "Q": metallic_silver})
        it_eq1_placeholder.move_to(eq_anchor).shift(LEFT * it_eq1_placeholder.get_width()/2)
        it_eq1_placeholder.fix_in_frame()
        equals_x_early = it_eq1_placeholder.get_part_by_tex("=").get_center()[0]
        q_eq_cv_tex = Tex(r"Q(t) = C\,V(t)", font_size=32, color=WHITE, t2c={"Q": metallic_silver, "C": WHITE, "V": TEAL})
        q_eq_cv_tex.next_to(it_eq1_placeholder, DOWN, buff=0.35)
        q_eq_cv_tex.shift(RIGHT * (equals_x_early - q_eq_cv_tex.get_part_by_tex("=").get_center()[0]))
        q_eq_cv_tex.fix_in_frame()
        target_center = q_eq_cv_tex.get_center()
        eq_group = VGroup(eq_cqv, plus_q_tex, v_tex)
        eq_group.generate_target()
        eq_group.target.move_to(target_center)
        self.play(MoveToTarget(eq_group), run_time=1)  # ⏱️ t = 2:26.00
        self.play(
            FadeOut(eq_cqv),
            FadeOut(plus_q_tex),
            FadeOut(v_tex),
            FadeIn(q_eq_cv_tex),
            run_time=1
        )  # ⏱️ t = 2:27.00
        eq_cqv = q_eq_cv_tex  # so later FadeOut(eq_cqv) in section 35 fades out the Q = C V equation
        self.remove(it_eq1_placeholder)
        # self.wait(0.5)

        # --- 26. Animate in Q(t) curve (Q = C*V), glowdot, vertical line; x markers on I(t)=C*cos(t) ---
        charge_curve = graph_axes.get_graph(lambda t: C_cap * np.sin(t), x_range=[0, 2*PI], color=metallic_silver, stroke_width=4)
        charge_curve.fix_in_frame()
        self.play(ShowCreation(charge_curve), run_time=1.5)  # ⏱️ t = 2:28.00
        graph_origin = graph_axes.coords_to_point(0, 0)
        q_glowdot = GlowDot(radius=0.12, color=RED, glow_factor=2.5)
        q_glowdot.move_to(graph_origin)
        q_glowdot.fix_in_frame()
        vert_line = Line(graph_origin, graph_origin, stroke_color=WHITE, stroke_width=2)
        vert_line.fix_in_frame()
        self.wait(6.5)  # ⏱️ t = 2:29.50
        self.play(FadeIn(q_glowdot), FadeIn(vert_line), run_time=1)  # ⏱️ t = 2:36.00
        self.wait(16)  # ⏱️ t = 2:37.00
        # x markers on I(t)=C*cos(t): at t=0 I=C, t=π/2 I=0, t=π I=-C, t=3π/2 I=0, t=2π I=C
        x_mark_0 = Tex(r"\times", font_size=24, color=YELLOW).move_to(graph_axes.coords_to_point(0, C_cap))
        x_mark_0.fix_in_frame()
        self.play(FadeIn(x_mark_0), run_time=1)  # ⏱️ t = 2:53.00
        self.wait(1)  # ⏱️ t = 2:54.00

        # --- 27. First quarter: glowdot to first peak; charge capacitor; fade in +Q, -Q, +V (no measure_line); labels shifted up slightly ---
        label_shift_up = 0.22
        top_plate_shifted = top_plate_3d.get_center()
        bottom_plate_shifted = bottom_plate_3d.get_center()
        plus_q_tex = Tex(r"+Q", font_size=32).set_color(vibrant_red)
        minus_q_tex = Tex(r"-Q", font_size=32).set_color(vibrant_blue)
        v_tex = Tex("V", font_size=36).set_color(TEAL)
        plus_q_tex.move_to(top_plate_shifted + np.array([q_offset_x, plate_separation/2 + q_offset_y-0.2, 0]))
        minus_q_tex.move_to(bottom_plate_shifted + np.array([q_offset_x, -plate_separation/2 - q_offset_y + 0.9, 0]))
        v_tex.move_to(top_plate_shifted + np.array([measure_offset_x + 0.3, -0.3 , 0]))
        for mob in [plus_q_tex, minus_q_tex, v_tex]:
            mob.fix_in_frame()
            mob.set_opacity(0)
        self.add(plus_q_tex, minus_q_tex, v_tex)
        self.add(field_lines_3d)
        for arr in field_lines_3d:
            set_arrow3d_opacity(arr, 0)

        def first_quarter_updates(mob, alpha):
            t_val = (PI/2) * alpha
            q_val = C_cap * np.sin(t_val)
            pt = graph_axes.coords_to_point(t_val, q_val)
            q_glowdot.move_to(pt)
            vert_line.put_start_and_end_on(graph_axes.coords_to_point(t_val, 0), pt)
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
            plus_q_tex.set_opacity(alpha)
            minus_q_tex.set_opacity(alpha)
            v_tex.set_opacity(alpha)

        dummy_q1 = Dot().set_opacity(0)
        self.add(dummy_q1)
        self.play(UpdateFromAlphaFunc(dummy_q1, first_quarter_updates, run_time=2.5))  # ⏱️ t = 2:55.00
        self.remove(dummy_q1)
        self.wait(5.5)  # ⏱️ t = 2:57.50

        # --- 28. Second cross: current I=0 at t=π/2 (at peak of Q) ---
        x_mark_quarter = Tex(r"\times", font_size=24, color=YELLOW).move_to(graph_axes.coords_to_point(PI/2, 0)).set_color(RED_A)
        x_mark_quarter.fix_in_frame()
        self.play(FadeIn(x_mark_quarter), run_time=1)  # ⏱️ t = 3:03.00
        self.wait(1)  # ⏱️ t = 3:04.00

        # --- 29. Animate to V=0 (second quarter): glowdot π/2 -> π, back to neutral; fade out +Q,-Q,V,measure ---
        def second_quarter_updates(mob, alpha):
            t_val = PI/2 + (PI/2) * alpha
            q_val = C_cap * np.sin(t_val)
            pt = graph_axes.coords_to_point(t_val, q_val)
            q_glowdot.move_to(pt)
            vert_line.put_start_and_end_on(graph_axes.coords_to_point(t_val, 0), pt)
            rev_a = alpha
            for face in top_plate_3d:
                if hasattr(face, "set_color"):
                    face.set_color(interpolate_color(vibrant_red, metallic_silver, rev_a))
            for face in bottom_plate_3d:
                if hasattr(face, "set_color"):
                    face.set_color(interpolate_color(vibrant_blue, metallic_silver, rev_a))
            top_wire_3d.set_color(interpolate_color(vibrant_red, metallic_silver, rev_a))
            bottom_wire_3d.set_color(interpolate_color(vibrant_blue, metallic_silver, rev_a))
            for arr in field_lines_3d:
                set_arrow3d_opacity(arr, 1 - rev_a)
            for w in upper_circuit_wires:
                w.set_color(interpolate_color(vibrant_red, WHITE, rev_a))
            for w in lower_circuit_wires:
                w.set_color(interpolate_color(vibrant_blue, WHITE, rev_a))
            cap_line_top.set_color(interpolate_color(vibrant_red, WHITE, rev_a))
            cap_line_bot.set_color(interpolate_color(vibrant_blue, WHITE, rev_a))
            plus_q_tex.set_opacity(1 - alpha)
            minus_q_tex.set_opacity(1 - alpha)
            v_tex.set_opacity(1 - alpha)

        dummy_q2 = Dot().set_opacity(0)
        self.add(dummy_q2)
        self.play(UpdateFromAlphaFunc(dummy_q2, second_quarter_updates, run_time=2.5))  # ⏱️ t = 3:05.00
        self.remove(dummy_q2)
        if field_lines_3d in self.mobjects:
            self.remove(field_lines_3d)
        self.wait(1)  # ⏱️ t = 3:07.50

        # --- 30. Fade in cross for current at t=π (I = -C) ---
        x_mark_half = Tex(r"\times", font_size=24, color=YELLOW).move_to(graph_axes.coords_to_point(PI, -C_cap)).set_color(RED_A)
        x_mark_half.fix_in_frame()
        self.play(FadeIn(x_mark_half), run_time=1)  # ⏱️ t = 3:08.50
        self.wait(0.5)  # ⏱️ t = 3:09.50

        # --- 31. Third quarter: t=π to 3π/2 (negative peak); -V, -Q (top), +Q (bottom); field up; labels shifted up ---
        minus_v_tex = Tex(r"-V", font_size=36).set_color(TEAL)
        minus_q_top_tex = Tex(r"-Q", font_size=32).set_color(vibrant_blue)
        plus_q_bot_tex = Tex(r"+Q", font_size=32).set_color(vibrant_red)
        minus_v_tex.move_to(top_plate_shifted + np.array([measure_offset_x + 0.3, -0.3, 0]))
        minus_q_top_tex.move_to(top_plate_shifted + np.array([q_offset_x, plate_separation/2 + q_offset_y -0.2, 0]))
        plus_q_bot_tex.move_to(bottom_plate_shifted + np.array([q_offset_x, -plate_separation/2 - q_offset_y + 0.9, 0]))
        for mob in [minus_v_tex, minus_q_top_tex, plus_q_bot_tex]:
            mob.fix_in_frame()
            mob.set_opacity(0)
        self.add(minus_v_tex, minus_q_top_tex, plus_q_bot_tex)
        self.add(field_lines_3d_up)
        for arr in field_lines_3d_up:
            set_arrow3d_opacity(arr, 0)

        def third_quarter_updates(mob, alpha):
            t_val = PI + (PI/2) * alpha
            q_val = C_cap * np.sin(t_val)
            pt = graph_axes.coords_to_point(t_val, q_val)
            q_glowdot.move_to(pt)
            vert_line.put_start_and_end_on(graph_axes.coords_to_point(t_val, 0), pt)
            for face in top_plate_3d:
                if hasattr(face, "set_color"):
                    face.set_color(interpolate_color(metallic_silver, vibrant_blue, alpha))
            for face in bottom_plate_3d:
                if hasattr(face, "set_color"):
                    face.set_color(interpolate_color(metallic_silver, vibrant_red, alpha))
            top_wire_3d.set_color(interpolate_color(metallic_silver, vibrant_blue, alpha))
            bottom_wire_3d.set_color(interpolate_color(metallic_silver, vibrant_red, alpha))
            for arr in field_lines_3d_up:
                set_arrow3d_opacity(arr, alpha)
            for w in upper_circuit_wires:
                w.set_color(interpolate_color(WHITE, vibrant_blue, alpha))
            for w in lower_circuit_wires:
                w.set_color(interpolate_color(WHITE, vibrant_red, alpha))
            cap_line_top.set_color(interpolate_color(WHITE, vibrant_blue, alpha))
            cap_line_bot.set_color(interpolate_color(WHITE, vibrant_red, alpha))
            minus_v_tex.set_opacity(alpha)
            minus_q_top_tex.set_opacity(alpha)
            plus_q_bot_tex.set_opacity(alpha)

        dummy_q3 = Dot().set_opacity(0)
        self.add(dummy_q3)
        self.play(UpdateFromAlphaFunc(dummy_q3, third_quarter_updates, run_time=1.5))  # ⏱️ t = 3:10.00
        self.remove(dummy_q3)
        # self.wait(0.5)

        # --- 31b. Fade in fourth x mark: I=0 at t=3π/2 ---
        x_mark_3 = Tex(r"\times", font_size=24, color=YELLOW).move_to(graph_axes.coords_to_point(3*PI/2, 0)).set_color(RED_A)
        x_mark_3.fix_in_frame()
        self.play(FadeIn(x_mark_3), run_time=0.5)  # ⏱️ t = 3:11.50
        # self.wait(0.5)

        # --- 32. Fourth quarter: t=3π/2 to 2π, back to 0,0; fade out -V, -Q, +Q, measure; neutral ---
        def fourth_quarter_updates(mob, alpha):
            t_val = 3*PI/2 + (PI/2) * alpha
            q_val = C_cap * np.sin(t_val)
            pt = graph_axes.coords_to_point(t_val, q_val)
            q_glowdot.move_to(pt)
            vert_line.put_start_and_end_on(graph_axes.coords_to_point(t_val, 0), pt)
            rev_a = alpha
            for face in top_plate_3d:
                if hasattr(face, "set_color"):
                    face.set_color(interpolate_color(vibrant_blue, metallic_silver, rev_a))
            for face in bottom_plate_3d:
                if hasattr(face, "set_color"):
                    face.set_color(interpolate_color(vibrant_red, metallic_silver, rev_a))
            top_wire_3d.set_color(interpolate_color(vibrant_blue, metallic_silver, rev_a))
            bottom_wire_3d.set_color(interpolate_color(vibrant_red, metallic_silver, rev_a))
            for arr in field_lines_3d_up:
                set_arrow3d_opacity(arr, 1 - rev_a)
            for w in upper_circuit_wires:
                w.set_color(interpolate_color(vibrant_blue, WHITE, rev_a))
            for w in lower_circuit_wires:
                w.set_color(interpolate_color(vibrant_red, WHITE, rev_a))
            cap_line_top.set_color(interpolate_color(vibrant_blue, WHITE, rev_a))
            cap_line_bot.set_color(interpolate_color(vibrant_red, WHITE, rev_a))
            minus_v_tex.set_opacity(1 - alpha)
            minus_q_top_tex.set_opacity(1 - alpha)
            plus_q_bot_tex.set_opacity(1 - alpha)

        dummy_q4 = Dot().set_opacity(0)
        self.add(dummy_q4)
        self.play(UpdateFromAlphaFunc(dummy_q4, fourth_quarter_updates, run_time=1.5))  # ⏱️ t = 3:12.00
        self.remove(dummy_q4)
        if field_lines_3d_up in self.mobjects:
            self.remove(field_lines_3d_up)
        self.wait(0.5)  # ⏱️ t = 3:13.50

        # --- 32b. Fade in fifth x mark: I=C at t=2π ---
        x_mark_4 = Tex(r"\times", font_size=24, color=YELLOW).move_to(graph_axes.coords_to_point(2*PI, C_cap)).set_color(RED_A)
        x_mark_4.fix_in_frame()
        self.play(FadeIn(x_mark_4), run_time=0.5)  # ⏱️ t = 3:14.00
        self.wait(0.5)  # ⏱️ t = 3:14.50

        # --- 33. Fade out glowdot and line; fade in current curve I(t)=C*cos(t); fade out all 5 x markers ---
        current_curve = graph_axes.get_graph(lambda t: C_cap * np.cos(t), x_range=[0, 2*PI], color=RED_A, stroke_width=4)
        current_curve.fix_in_frame()
        x_markers = VGroup(x_mark_0, x_mark_quarter, x_mark_half, x_mark_3, x_mark_4)
        self.play(
            FadeOut(q_glowdot),
            FadeOut(vert_line),
            FadeIn(current_curve),
            FadeOut(x_markers),
            run_time=1
        )  # ⏱️ t = 3:15.00
        self.wait(11)  # ⏱️ t = 3:16.00

        # --- 34. Equations upper right of graph: I(t) = dQ(t)/dt (Q = C V already in place from earlier move) ---
        eq_anchor = graph_axes.get_corner(UR) + np.array([2.4, 0, 0])
        it_eq1 = Tex(r"I(t) = \frac{dQ(t)}{dt}", font_size=32, color=WHITE, t2c={"I": RED_A, "Q": metallic_silver})
        it_eq1.move_to(eq_anchor).shift(LEFT * it_eq1.get_width()/2)
        it_eq1.fix_in_frame()
        equals_x = it_eq1.get_part_by_tex("=").get_center()[0]
        self.play(FadeIn(it_eq1), run_time=1.5)  # ⏱️ t = 3:27.00
        self.wait(4.5)  # ⏱️ t = 3:28.50

        # --- 35. Fade out Q = C V equation; transform first to I(t) = C d/dt V(t) ---
        it_eq2 = Tex(r"I(t) = C\,\frac{d}{dt}V(t)", font_size=32, color=WHITE, t2c={"I": RED_A, "C": WHITE, "V": TEAL})
        it_eq2.move_to(it_eq1.get_center()).align_to(it_eq1, LEFT)
        it_eq2.fix_in_frame()
        self.play(FadeOut(eq_cqv),Transform(it_eq1, it_eq2), run_time=1.5)  # ⏱️ t = 3:33.00
        self.wait(6)  # ⏱️ t = 3:34.50

        # --- 36. Replace V(t) with V_0 sin(omega t) in the equation ---
        it_eq3 = Tex(r"I(t) = C\,\frac{d}{dt}\big(V_0\sin(\omega t)\big)", font_size=32, color=WHITE, t2c={"I": RED_A, "V_0": TEAL, "C": WHITE})
        it_eq3.move_to(it_eq1.get_center()).align_to(it_eq1, LEFT)
        it_eq3.fix_in_frame()
        self.play(Transform(it_eq1, it_eq3), run_time=1)  # ⏱️ t = 3:40.50
        self.wait(2.5)  # ⏱️ t = 3:41.50

        # --- 37. Below: = V_0 omega cos(omega t), then = V_0 omega sin(omega t + 90), = signs aligned ---
        line2_eq = Tex(r"= V_0\omega C \cos(\omega t)", font_size=32, color=WHITE, t2c={"V_0": TEAL})
        line2_eq.next_to(it_eq1, DOWN, buff=0.3)
        line2_eq.shift(RIGHT * (equals_x - line2_eq.get_part_by_tex("=").get_center()[0]))
        line2_eq.fix_in_frame()
        line3_eq = Tex(r"= V_0\omega C \sin(\omega t + 90^\circ)", font_size=32, color=WHITE, t2c={"V_0": TEAL})
        line3_eq.next_to(line2_eq, DOWN, buff=0.25)
        line3_eq.shift(RIGHT * (equals_x - line3_eq.get_part_by_tex("=").get_center()[0]))
        line3_eq.fix_in_frame()
        self.play(FadeIn(line2_eq), run_time=1)  # ⏱️ t = 3:44.00
        self.wait(3)  # ⏱️ t = 3:45.00
        self.play(FadeIn(line3_eq), run_time=1)  # ⏱️ t = 3:48.00
        self.wait(3.5)  # ⏱️ t = 3:49.00

        # --- 38. Fade out line2 and the "C d/dt V(t)" part of it_eq1; shift line3 up to lie directly to the right of I(t) ---
        it_eq4 = Tex(r"I(t)", font_size=32, color=WHITE, t2c={"I": RED_A})
        it_eq4.move_to(it_eq1.get_center()).align_to(it_eq1, LEFT)
        it_eq4.fix_in_frame()
        line3_eq.generate_target()
        line3_eq.target.next_to(it_eq4, RIGHT, buff=0.15)
        self.play(
            FadeOut(line2_eq),
            Transform(it_eq1, it_eq4),
            MoveToTarget(line3_eq),
            run_time=1.5
        )  # ⏱️ t = 3:52.50
        # self.wait(0.5)

        # --- 39. Fade in V(t) = V_0 sin(omega t) below, = sign aligned with above ---
        vt_eq = Tex(r"V(t) = V_0\sin(\omega t)", font_size=32, color=WHITE, t2c={"V": TEAL, "V_0": TEAL})
        vt_eq.next_to(it_eq1, DOWN, buff=0.4)
        vt_eq.shift(RIGHT * (equals_x - vt_eq.get_part_by_tex("=").get_center()[0]))
        vt_eq.fix_in_frame()
        self.play(FadeIn(vt_eq), run_time=1)  # ⏱️ t = 3:54.00
        self.wait(1.5)  # ⏱️ t = 3:55.00

        # --- 40. Fade in glowdots and vertical lines on V, I, and Q curves (glowdot colours = curve colours) ---
        v_dot = GlowDot(radius=0.08, color=TEAL, glow_factor=2.5)
        v_dot.move_to(graph_axes.coords_to_point(0, 0))
        v_dot.fix_in_frame()
        i_dot = GlowDot(radius=0.08, color=RED_A, glow_factor=2.5)
        i_dot.move_to(graph_axes.coords_to_point(0, C_cap))
        i_dot.fix_in_frame()
        q_dot = GlowDot(radius=0.08, color=metallic_silver, glow_factor=2.5)
        q_dot.move_to(graph_axes.coords_to_point(0, 0))
        q_dot.fix_in_frame()
        v_line = Line(graph_axes.coords_to_point(0, 0), graph_axes.coords_to_point(0, 0), stroke_width=1.5, stroke_color=TEAL)
        v_line.fix_in_frame()
        i_line = Line(graph_axes.coords_to_point(0, 0), graph_axes.coords_to_point(0, C_cap), stroke_width=1.5, stroke_color=RED_A)
        i_line.fix_in_frame()
        q_line = Line(graph_axes.coords_to_point(0, 0), graph_axes.coords_to_point(0, 0), stroke_width=1.5, stroke_color=metallic_silver)
        q_line.fix_in_frame()
        self.play(
            FadeIn(v_dot), FadeIn(v_line),
            FadeIn(i_dot), FadeIn(i_line),
            FadeIn(q_dot), FadeIn(q_line),
            run_time=1
        )  # ⏱️ t = 3:56.50
        self.wait(0.5)  # ⏱️ t = 3:57.50

        # --- 41. One more full charging animation: first quarter; glowdots/lines move on V, I, Q; capacitor charges ---
        self.add(field_lines_3d)
        for arr in field_lines_3d:
            set_arrow3d_opacity(arr, 0)
        plus_q_tex.set_opacity(0)
        minus_q_tex.set_opacity(0)
        v_tex.set_opacity(0)
        self.add(plus_q_tex, minus_q_tex, v_tex)

        def first_quarter_three_curves(mob, alpha):
            t_val = (PI/2) * alpha
            v_val = np.sin(t_val)
            q_val = C_cap * np.sin(t_val)
            i_val = C_cap * np.cos(t_val)
            v_dot.move_to(graph_axes.coords_to_point(t_val, v_val))
            v_line.put_start_and_end_on(graph_axes.coords_to_point(t_val, 0), graph_axes.coords_to_point(t_val, v_val))
            q_dot.move_to(graph_axes.coords_to_point(t_val, q_val))
            q_line.put_start_and_end_on(graph_axes.coords_to_point(t_val, 0), graph_axes.coords_to_point(t_val, q_val))
            i_dot.move_to(graph_axes.coords_to_point(t_val, i_val))
            i_line.put_start_and_end_on(graph_axes.coords_to_point(t_val, 0), graph_axes.coords_to_point(t_val, i_val))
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
            plus_q_tex.set_opacity(alpha)
            minus_q_tex.set_opacity(alpha)
            v_tex.set_opacity(alpha)

        dummy_fq = Dot().set_opacity(0)
        self.add(dummy_fq)
        self.play(UpdateFromAlphaFunc(dummy_fq, first_quarter_three_curves, run_time=3))  # ⏱️ t = 3:58.00
        self.remove(dummy_fq)
        # self.wait(0.5)

        # --- 42. Highlight field vectors: fade red and back ---
        self.add(field_lines_3d)
        for arr in field_lines_3d:
            set_arrow3d_opacity(arr, 1)
        highlight_color = RED
        orig_color = YELLOW
        def field_highlight(mob, alpha):
            c = interpolate_color(orig_color, highlight_color, 2*alpha if alpha < 0.5 else 2*(1 - alpha))
            for arr in field_lines_3d:
                arr.set_color(c)
                if hasattr(arr, "shaft"):
                    arr.shaft.set_color(c)
                if hasattr(arr, "cone"):
                    arr.cone.set_color(c)
                    if hasattr(arr.cone, "cone_surface"):
                        arr.cone.cone_surface.set_color(c)
                    if hasattr(arr.cone, "base_cap"):
                        arr.cone.base_cap.set_color(c)
        dummy_hl = Dot().set_opacity(0)
        self.add(dummy_hl)
        self.play(UpdateFromAlphaFunc(dummy_hl, field_highlight, run_time=2))  # ⏱️ t = 4:01.00
        self.remove(dummy_hl)
        self.wait(7)  # ⏱️ t = 4:03.00

        # --- 43. Highlight I(t) curve, then Q(t) curve, then field vectors again ---
        self.play(current_curve.animate.set_stroke(width=6, color=YELLOW), run_time=0.75)  # ⏱️ t = 4:10.00
        self.play(current_curve.animate.set_stroke(width=4, color=RED_A), run_time=0.75)  # ⏱️ t = 4:10.75
        self.wait(0.5)  # ⏱️ t = 4:11.50

        self.play(charge_curve.animate.set_stroke(width=6, color=YELLOW), run_time=0.75)  # ⏱️ t = 4:12.00
        self.play(charge_curve.animate.set_stroke(width=4, color=metallic_silver), run_time=0.75)  # ⏱️ t = 4:12.75
        self.wait(1)  # ⏱️ t = 4:13.50

        dummy_hl2 = Dot().set_opacity(0)
        self.add(dummy_hl2)
        self.play(UpdateFromAlphaFunc(dummy_hl2, field_highlight, run_time=1.5))  # ⏱️ t = 4:14.50
        self.remove(dummy_hl2)
        self.wait(1.5)  # ⏱️ t = 4:16.00

        # --- 44. Surrounding rectangle around +90° in current equation; fade in "Electromagnetic inertia" with same-colour rect ---
        try:
            plus_90_part = line3_eq.get_part_by_tex(r"+ 90^\circ")
        except Exception:
            plus_90_part = line3_eq
        if plus_90_part is None:
            plus_90_part = line3_eq
        rect_90 = SurroundingRectangle(plus_90_part, color=YELLOW, stroke_width=3, buff=0.08)
        rect_90.fix_in_frame()
        em_inertia_text = TexText(r"Electromagnetic \\ Inertia", font_size=42, color=WHITE)
        em_inertia_text.next_to(line3_eq, RIGHT, buff=0.2).shift(DOWN+0.5*LEFT)
        em_inertia_text.fix_in_frame()
        rect_inertia = SurroundingRectangle(em_inertia_text, color=YELLOW, stroke_width=3, buff=0.12)
        rect_inertia.fix_in_frame()
        self.play(ShowCreation(rect_90),FadeIn(em_inertia_text), ShowCreation(rect_inertia), run_time=2)  # ⏱️ t = 4:17.50
        self.wait(2.5)  # ⏱️ t = 4:19.50

        # --- 45. Animate out: first text and graph, then circuit, then field lines (same as animate in: opacity 1 -> 0), then 3D capacitor (FadeMeshThenUnDraw3D) ---
        text_and_graph = Group(
            it_eq1, line3_eq, vt_eq,
            graph_axes, t_label, vqi_label, voltage_curve, charge_curve, current_curve,
            v_dot, v_line, i_dot, i_line, q_dot, q_line,
            rect_90, em_inertia_text, rect_inertia
        )
        # self.play(, run_time=1.5)
        # self.wait(0.3)
        circuit_group = VGroup(
            circuit_wires2, circuit_cap_symbol, ac_source_symbol2,
            plus_q_tex, minus_q_tex, v_tex,
            minus_v_tex, minus_q_top_tex, plus_q_bot_tex
        )
        # self.play(, run_time=1.2)
        # self.wait(0.3)
        # Animate out electric field lines like they were animated in (opacity 1 -> 0)
        self.add(field_lines_3d)
        for arr in field_lines_3d:
            set_arrow3d_opacity(arr, 1)
        self.add(field_lines_3d_up)
        for arr in field_lines_3d_up:
            set_arrow3d_opacity(arr, 1)

        def set_field_lines_out(alpha):
            for arr in field_lines_3d:
                set_arrow3d_opacity(arr, 1 - alpha)
            for arr in field_lines_3d_up:
                set_arrow3d_opacity(arr, 1 - alpha)

        dummy_out = Dot().set_opacity(0)
        self.add(dummy_out)
        if field_lines_3d_up in self.mobjects:
            self.remove(field_lines_3d_up)
        self.play(UpdateFromAlphaFunc(dummy_out, lambda m, a: set_field_lines_out(a), run_time=1))  # ⏱️ t = 4:22.00
        self.remove(dummy_out)
        if field_lines_3d in self.mobjects:
            self.remove(field_lines_3d)
        # self.wait(0.2)
        cap_3d_group = Group(top_plate_3d, bottom_plate_3d, top_wire_3d, bottom_wire_3d)
        self.play(FadeOut(text_and_graph),FadeOut(circuit_group),FadeMeshThenUnDraw3D(cap_3d_group, run_time=1))  # ⏱️ t = 4:23.00
        self.wait(0.1)  # ⏱️ t = 4:24.00


class Impedance3(InteractiveScene):
    """Inductor diagram: horizontal 3D cylinder with spiral coil, glowdots with tails, circuit with inductor symbol, magnetic field lines."""
    def construct(self):
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.0), 8.0)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_5_Impedance/audio/Impedance3.mp3')

        # Scale for entire 3D inductor (cylinder + coil + electrons)
        scale_3d = 1.25
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"

        # --- 1. Horizontal inductor: 3D cylinder (left to right) + spiral coil wire ---
        ind_center = np.array([3.0, 0.0, 0.0]) * scale_3d
        ind_length = 2.2 * scale_3d
        ind_radius = 0.45 * scale_3d
        core_color = "#808080"
        inductor_cylinder = Cylinder(
            height=ind_length,
            radius=ind_radius,
            axis=RIGHT,
            resolution=(32, 16),
            color=core_color
        )
        inductor_cylinder.move_to(ind_center)
        inductor_cylinder.set_shading(reflectiveness=0.4, gloss=0.3, shadow=0.2)

        # Spiral coil wire wrapping around the cylinder (helix: x along axis, y-z circle)
        num_turns = 6
        wire_tube_radius = 0.035 * scale_3d
        copper_color = "#B87333"
        coil_opacity = 0.85
        num_spiral_segments = 800
        x_left = ind_center[0] - ind_length / 2
        x_right = ind_center[0] + ind_length / 2
        spiral_radius = ind_radius + wire_tube_radius * 2.5

        def get_helix_point(t):
            """t in [0, 1]: point along the helix (one full spiral path along x)."""
            x = x_left + t * (x_right - x_left)
            angle = num_turns * 2 * PI * t
            y = ind_center[1] + spiral_radius * np.cos(angle)
            z = ind_center[2] + spiral_radius * np.sin(angle)
            return np.array([x, y, z])

        coil_wire = Group()
        for i in range(num_spiral_segments - 1):
            t0 = i / (num_spiral_segments - 1)
            t1 = (i + 1) / (num_spiral_segments - 1)
            start_pt = get_helix_point(t0)
            end_pt = get_helix_point(t1)
            direction = end_pt - start_pt
            length = np.linalg.norm(direction)
            if length > 1e-6:
                direction = direction / length
                seg = Cylinder(radius=wire_tube_radius, height=length * 1.02, axis=direction, resolution=(12, 6), color=copper_color)
                seg.move_to(start_pt + direction * length * 0.51)
                seg.set_opacity(coil_opacity)
                coil_wire.add(seg)

        self.play(DrawMeshThenFill3D(inductor_cylinder), run_time=1.5)  # ⏱️ t = 0:00.00
        self.play(FadeIn(coil_wire), run_time=1)  # ⏱️ t = 0:01.50
        self.wait(0.5)  # ⏱️ t = 0:02.50

        # --- 2. Glowdots with tails along the coil; invisible when behind the cylinder and when wrapping end-to-end ---
        electron_color = BLUE_C
        electron_radius = 0.07 * scale_3d
        num_electrons = 16
        coil_electrons = Group()
        coil_trails = Group()
        electron_t_params = [0.05 + (i / (num_electrons - 1)) * 0.9 for i in range(num_electrons)] if num_electrons > 1 else [0.5]

        for t0 in electron_t_params:
            dot = GlowDot(radius=electron_radius, color=electron_color, glow_factor=4.0)
            dot.move_to(get_helix_point(t0))
            dot.apply_depth_test()
            coil_electrons.add(dot)
            trail = TracingTail(dot, time_traced=0.4, stroke_width=(0, 4), stroke_opacity=(0, 1), stroke_color=electron_color)
            trail.set_fill(opacity=0)  # stroke-only; avoid grey fill artifacts when trail moves in 3D
            trail.apply_depth_test()
            coil_trails.add(trail)

        dc_speed = 0.16
        electron_states = [{"t": t0} for t0 in electron_t_params]
        current_scale = [1.0]  # 1 = full DC current; 0 = open circuit (inductor demo)

        def wrap_t(t):
            if t < 0:
                return t + 1.0
            if t > 1:
                return t - 1.0
            return t

        def update_coil_electrons(mob, dt):
            speed = dc_speed * current_scale[0]
            for i, (dot, state) in enumerate(zip(coil_electrons, electron_states)):
                state["t"] = wrap_t(state["t"] + speed * dt)
                t_val = state["t"]
                new_pos = get_helix_point(t_val)
                dot.move_to(new_pos)
                # In wrap zone: clear trail points so it disappears without calling set_opacity (set_opacity on VMobject reveals fill → grey artifacts)
                in_wrap_zone = t_val < 0.05 or t_val > 0.95
                if in_wrap_zone:
                    coil_trails[i].traced_points = []
                    coil_trails[i].set_points_smoothly([])

        self.add(coil_trails, coil_electrons)
        # Electron motion starts after circuit wires are faded out (see below)

        # --- 3. Fade in series circuit with inductor on right vertical wire (rotated 90°), bottom wire one line ---
        wire_x_left = -5.5
        wire_x_right = -0.5
        wire_y_top = 1.5
        wire_y_bottom = -1.5
        ind_gap = 0.8
        ind_r = ind_gap / 6
        bottom_center_x = (wire_x_left + wire_x_right) / 2
        # Inductor on bottom wire: gap in the middle of the bottom; right wire is one whole wire (no gap)
        wire_left_top = Line(np.array([wire_x_left, 0.3, 0]), np.array([wire_x_left, wire_y_top, 0]), stroke_color=WHITE, stroke_width=4)
        wire_left_bot = Line(np.array([wire_x_left, -0.3, 0]), np.array([wire_x_left, wire_y_bottom, 0]), stroke_color=WHITE, stroke_width=4)
        wire_bottom_left = Line(np.array([wire_x_left, wire_y_bottom, 0]), np.array([bottom_center_x - ind_gap/2, wire_y_bottom, 0]), stroke_color=WHITE, stroke_width=4)
        wire_bottom_right = Line(np.array([bottom_center_x + ind_gap/2, wire_y_bottom, 0]), np.array([wire_x_right, wire_y_bottom, 0]), stroke_color=WHITE, stroke_width=4)
        wire_right = Line(np.array([wire_x_right, wire_y_bottom, 0]), np.array([wire_x_right, wire_y_top, 0]), stroke_color=WHITE, stroke_width=4)
        wire_top_h = Line(np.array([wire_x_right, wire_y_top, 0]), np.array([wire_x_left, wire_y_top, 0]), stroke_color=WHITE, stroke_width=4)
        # Inductor symbol on bottom wire: three semicircles bulging downward (arc centers below the wire)
        arc_centers_bottom = [
            np.array([bottom_center_x - ind_gap/3, wire_y_bottom , 0]),
            np.array([bottom_center_x, wire_y_bottom , 0]),
            np.array([bottom_center_x + ind_gap/3, wire_y_bottom , 0]),
        ]
        inductor_arcs = []
        for ac in arc_centers_bottom:
            arc = Arc(start_angle=PI, angle=PI, radius=ind_r, n_components=12, arc_center=ac)
            arc.set_stroke(WHITE, width=3)
            arc.fix_in_frame()
            inductor_arcs.append(arc)
        inductor_symbol = Group(*inductor_arcs)
        wire_left_top.fix_in_frame()
        wire_left_bot.fix_in_frame()
        wire_bottom_left.fix_in_frame()
        wire_bottom_right.fix_in_frame()
        wire_right.fix_in_frame()
        wire_top_h.fix_in_frame()
        circuit_wires = VGroup(wire_left_top, wire_left_bot, wire_bottom_left, wire_bottom_right, wire_right, wire_top_h)
        # Battery at left (DC); will be replaced by AC source later
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        bat_w = 0.3
        line1 = Line(np.array([-bat_w, -0.3, 0]), np.array([bat_w, -0.3, 0]), stroke_width=3, color=WHITE)
        line2 = Line(np.array([-bat_w * 1.6, -0.1, 0]), np.array([bat_w * 1.6, -0.1, 0]), stroke_width=3, color=WHITE)
        line3 = Line(np.array([-bat_w, 0.1, 0]), np.array([bat_w, 0.1, 0]), stroke_width=3, color=WHITE)
        line4 = Line(np.array([-bat_w * 1.6, 0.3, 0]), np.array([bat_w * 1.6, 0.3, 0]), stroke_width=3, color=WHITE)
        connecting_line = Line(np.array([0, -0.1, 0]), np.array([0, 0.1, 0]), stroke_width=2, color=WHITE)
        circuit_battery = VGroup(line1, line2, line3, line4, connecting_line).move_to(np.array([wire_x_left, 0, 0]))
        circuit_plus = TexText("+", font_size=18, color=vibrant_red).next_to(line4, UP, buff=0.1).shift(0.15 * RIGHT).set_color(vibrant_red)
        circuit_minus = TexText(r"$-$", font_size=18, color=vibrant_blue).next_to(line1, DOWN, buff=0.1).shift(0.15 * RIGHT).set_color(vibrant_blue)
        circuit_battery.fix_in_frame()
        circuit_plus.fix_in_frame()
        circuit_minus.fix_in_frame()
        # AC source at left (fade in after battery is removed)
        ac_radius = 0.3
        ac_pos = np.array([wire_x_left, 0, 0])
        ac_circle = Circle(radius=ac_radius, stroke_color=WHITE, stroke_width=3, fill_opacity=0).move_to(ac_pos)
        wave_pts = []
        for i in range(50):
            tt = i / 49
            wave_pts.append([(tt - 0.5) * ac_radius * 1.6, 0.5 * ac_radius * np.sin(2 * PI * tt), 0])
        ac_wave = VMobject().set_points_as_corners(wave_pts).set_stroke(color=TEAL, width=4).move_to(ac_pos)
        ac_source = VGroup(ac_circle, ac_wave)
        ac_source.fix_in_frame()
        # Small vertical wire in place of battery (for inductor open-circuit demo)
        small_vertical_wire = Line(np.array([wire_x_left, -0.3, 0]), np.array([wire_x_left, 0.3, 0]), stroke_color=WHITE, stroke_width=4)
        small_vertical_wire.fix_in_frame()

        self.wait(1)  # ⏱️ t = 0:03.00

        # --- 3b. Fade out cylinder and coil wires before DC animation ---
        self.play(
            FadeOut(inductor_cylinder),
            FadeOut(coil_wire),
            run_time=1
        )  # ⏱️ t = 0:04.00
        # self.wait(0.3)
        dummy_dc = Dot().set_opacity(0)
        dummy_dc.add_updater(update_coil_electrons)
        self.add(dummy_dc)

        # --- 4. Magnetic field lines: straight inside solenoid; outside = trace from edges (same iteration as EField). ---
        # User coords: solenoid axis z in [-L/2, L/2], radial x. Our coords: our_x = cx + uz, our_y = cy + ux.
        R = ind_radius
        L = ind_length
        cx = ind_center[0]
        cy = ind_center[1]
        B_color = PURPLE_A
        step_size = 0.025 * R
        max_steps = 600
        max_outside_length = 2.5 * R  # uniform length for all lines (measured from outside the solenoid only)

        def inside_solenoid(ux, uz):
            return abs(ux) <= R and abs(uz) <= L / 2

        def B_dipole(ux, uz):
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

        def B_field_user(ux, uz):
            """Inside solenoid: axial (0,1) in core. Wider transition band at boundary so field lines curve gradually into dipole outside (no sharp straight-to-curved junction)."""
            Bdx, Bdz = B_dipole(ux, uz)
            if not inside_solenoid(ux, uz):
                return (Bdx, Bdz)
            # Core interior: pure axial. Wider transition band (≈25%) so lines bend gradually, not an abrupt kink.
            band_z = max(0.25 * (L / 2), 1e-6)
            band_x = max(0.25 * R, 1e-6)
            dist_z = (L / 2) - abs(uz)   # >0 inside, 0 at boundary
            dist_x = R - abs(ux)
            blend = min(1.0, dist_z / band_z, dist_x / band_x)  # 1 in core, 0 at boundary
            Bx = blend * 0.0 + (1 - blend) * Bdx
            Bz = blend * 1.0 + (1 - blend) * Bdz
            mag = np.sqrt(Bx * Bx + Bz * Bz)
            if mag < 1e-12:
                return (0.0, 1.0)
            return (Bx / mag, Bz / mag)

        def trace_from_point(seed_ux, seed_uz, backward=False):
            """Trace from seed; stop when cumulative length outside solenoid reaches max_outside_length (same for all lines)."""
            points = [(seed_ux, seed_uz)]
            ux, uz = float(seed_ux), float(seed_uz)
            outside_length = 0.0
            mult = -1 if backward else 1
            for _ in range(max_steps - 1):
                Bx, Bz = B_field_user(ux, uz)
                ux += mult * step_size * Bx
                uz += mult * step_size * Bz
                points.append((ux, uz))
                if not inside_solenoid(ux, uz):
                    outside_length += step_size
                    if outside_length >= max_outside_length:
                        break
            return points

        def user_to_our(ux, uz):
            return (cx + uz, cy + ux)

        def path_to_mobject(path_uxuz, arrow_interval=50, arrow_size=0.4, reverse_arrows=False):
            """Line + arrowheads along path. Arrows 3x larger, stroke 3x thicker."""
            if len(path_uxuz) < 2:
                return VGroup()
            pts_our = [user_to_our(ux, uz) for (ux, uz) in path_uxuz]
            points_3d = [np.array([p[0], p[1], 0.0]) for p in pts_our]
            curve = VMobject()
            curve.set_points_smoothly(points_3d)  # smooth transition at solenoid boundary
            curve.set_stroke(color=B_color, width=3)
            curve.set_fill(opacity=0)  # stroke-only: no fill so set_opacity never reveals grey fill
            arrows = VGroup()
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
                    arrow.set_fill(B_color, opacity=1)
                    arrow.set_stroke(width=0)
                    midpoint = (start + end) / 2
                    arrow.move_to(midpoint)
                    arrow.rotate(angle - np.pi / 2, about_point=arrow.get_center())
                    arrows.add(arrow)
            return VGroup(curve, arrows)

        field_line_loops = Group()
        field_line_loops_reversed = Group()

        # Seed along axis inside solenoid only (no seeds at radial edge ±R — those produced bad-looking radial lines). Same tracing and drawing as other lines.
        n_seeds = 5
        seeds_center = [(ux, 0.0) for ux in np.linspace(-R * 0.6, R * 0.6, n_seeds)]
        for (sux, suz) in seeds_center:
            back_pts = trace_from_point(sux, suz, backward=True)
            fwd_pts = trace_from_point(sux, suz, backward=False)
            back_pts_reversed = list(reversed(back_pts[:-1]))
            full_path = back_pts_reversed + fwd_pts
            if len(full_path) > 5:
                field_line_loops.add(path_to_mobject(full_path, reverse_arrows=False))
                field_line_loops_reversed.add(path_to_mobject(full_path, reverse_arrows=True))

        # DC: field lines fade in when current is flowing (one direction only)
        if len(field_line_loops) > 0:
            self.play(LaggedStart(*[FadeIn(mob) for mob in field_line_loops], lag_ratio=0.03), run_time=2.5)  # ⏱️ t = 0:05.00
        self.wait(5.5)  # ⏱️ t = 0:07.50

        self.play(
            DrawBorderThenFill(circuit_wires),
            DrawBorderThenFillVGroup(inductor_symbol, run_time=1.0),
            DrawBorderThenFill(circuit_battery),
            DrawBorderThenFill(circuit_plus),
            DrawBorderThenFill(circuit_minus),
            run_time=1.5
        )  # ⏱️ t = 0:13.00

        # --- 4b. Inductor demo: open circuit (wire in place of battery) → field and current decay; close circuit → field and current rise. Then repeat once.
        self.wait(7)  # ⏱️ t = 0:14.00
        # Open circuit: battery out, small vertical wire in
        self.play(
            FadeOut(circuit_battery),
            FadeOut(circuit_plus),
            FadeOut(circuit_minus),
            FadeIn(small_vertical_wire),
            run_time=1
        )  # ⏱️ t = 0:21.00
        # Field lines and current gradually decrease to zero (inductor: current cannot change instantly)
        decay_time = 3
        dummy_decay = Dot().set_opacity(0)
        def set_decay(_, alpha):
            current_scale[0] = 1.0 - alpha
            for mob in field_line_loops:
                mob[0].set_stroke(opacity=1.0 - alpha)
                mob[0].set_fill(opacity=0)
                mob[1].set_fill(opacity=1.0 - alpha)
        self.play(UpdateFromAlphaFunc(dummy_decay, set_decay, run_time=3))  # ⏱️ t = 0:22.00
        self.wait(0.5)  # ⏱️ t = 0:25.00
        # Close circuit: wire out, battery back in
        self.play(
            FadeOut(small_vertical_wire),
            FadeIn(circuit_battery),
            FadeIn(circuit_plus),
            FadeIn(circuit_minus),
            run_time=1
        )  # ⏱️ t = 0:25.50
        # Field lines and current gradually increase back to maximum
        def set_rise(_, alpha):
            current_scale[0] = alpha
            for mob in field_line_loops:
                mob[0].set_stroke(opacity=alpha)
                mob[0].set_fill(opacity=0)
                mob[1].set_fill(opacity=alpha)
        self.play(UpdateFromAlphaFunc(dummy_decay, set_rise, run_time=3))  # ⏱️ t = 0:26.50
        self.wait(14)  # ⏱️ t = 0:29.50
        # Second open: battery out, wire in again
        self.play(
            FadeOut(circuit_battery),
            FadeOut(circuit_plus),
            FadeOut(circuit_minus),
            FadeIn(small_vertical_wire),
            run_time=1
        )  # ⏱️ t = 0:43.50
        self.play(UpdateFromAlphaFunc(dummy_decay, set_decay, run_time=3))  # ⏱️ t = 0:44.50
        # self.wait(0.5)
        # self.play(
        #     FadeOut(small_vertical_wire),
        #     FadeIn(circuit_battery),
        #     FadeIn(circuit_plus),
        #     FadeIn(circuit_minus),
        #     run_time=1
        # )
        # # Field lines and current gradually increase back to maximum
        # self.play(UpdateFromAlphaFunc(dummy_decay, set_rise, run_time=3))
        # self.wait(8)
        # # Second open: battery out, wire in again
        # self.play(
        #     FadeOut(circuit_battery),
        #     FadeOut(circuit_plus),
        #     FadeOut(circuit_minus),
        #     FadeIn(small_vertical_wire),
        #     run_time=1
        # )
        # self.play(UpdateFromAlphaFunc(dummy_decay, set_decay, run_time=3))
        # self.wait(0.3)

        # --- 5. Fade out small wire, fade in AC source; fade coil back in (not the cylinder) ---
        # Grey between coil turns was the inductor_cylinder (grey core) showing through the gaps.
        for seg in coil_wire:
            seg.set_opacity(coil_opacity)
        faster_text = TexText("(This happens much faster in reality)", font_size=28, color=GREY_A)
        faster_text.next_to(inductor_cylinder, DOWN, buff=1)
        faster_text.fix_in_frame()
        self.wait(2)  # ⏱️ t = 0:47.50
        self.play(
            FadeOut(small_vertical_wire),
            FadeIn(ac_source),
            run_time=1
        )  # ⏱️ t = 0:49.50
        # self.wait(0.5)

        # Fade coil out again (keep focus on electrons and field lines)
        # self.play(
        #     FadeOut(coil_wire),
        #     run_time=0.7
        # )
        # self.wait(0.2)

        # Add reversed set so both are in scene; opacity will drive gradual fade in/out


        # AC inductor physics: V ∝ sin(ωt) ⇒ I lags by 90° ⇒ I ∝ -cos(ωt), B ∝ I, Q = ∫I dt ∝ -sin(ωt).
        # Phase so at t=0 we have I(0)=0, B(0)=0 (no instant field jump): use I ∝ sin(ωt), so Q ∝ -cos(ωt).
        # Then B(t) ∝ sin(ωt) (max at ωt=π/2, 3π/2), and electron position offset ∝ Q ∝ -cos(ωt).
        ac_period = 5  # seconds per full back-and-forth
        omega_ac = 2 * PI / ac_period
        ac_amplitude = (1.5 * dc_speed) / omega_ac  # max speed = ac_amplitude * omega_ac = 1.5*dc_speed
        time_tracker = ValueTracker(0.0)
        ac_base_t = [0.05 + (i / max(1, num_electrons - 1)) * 0.9 for i in range(num_electrons)]

        def update_coil_electrons_ac(mob, dt):
            t = time_tracker.get_value()
            # Q(t) ∝ -cos(ωt) so position offset (drift) = -A*cos(ωt); then I = dQ/dt ∝ sin(ωt) = B
            drift = -ac_amplitude * np.cos(omega_ac * t)
            for i, (dot, state) in enumerate(zip(coil_electrons, electron_states)):
                t_val = wrap_t(ac_base_t[i] + drift)
                new_pos = get_helix_point(t_val)
                dot.move_to(new_pos)
                in_wrap_zone = t_val < 0.05 or t_val > 0.95
                if in_wrap_zone:
                    coil_trails[i].traced_points = []
                    coil_trails[i].set_points_smoothly([])

        def update_field_lines_ac(mob, dt):
            t = time_tracker.get_value()
            # B ∝ I ∝ sin(ωt). Use sin² so opacity only reaches max at the peak (not nearly full as soon as charges move).
            s = np.sin(omega_ac * t)
            op_forward = (max(0.0, s)) ** 2
            op_backward = (max(0.0, -s)) ** 2
            for line_mob in field_line_loops:
                line_mob[0].set_stroke(opacity=op_forward)
                line_mob[0].set_fill(opacity=0)
                line_mob[1].set_fill(opacity=op_forward)
            for line_mob in field_line_loops_reversed:
                line_mob[0].set_stroke(opacity=op_backward)
                line_mob[0].set_fill(opacity=0)
                line_mob[1].set_fill(opacity=op_backward)

        dummy_dc.clear_updaters()
        dummy_dc.add_updater(lambda m, dt: time_tracker.increment_value(dt))
        dummy_dc.add_updater(update_coil_electrons_ac)
        dummy_dc.add_updater(update_field_lines_ac)

        for mob in field_line_loops_reversed:
            mob.set_opacity(0)
        self.add(field_line_loops_reversed)
        # self.play(FadeIn(faster_text))
        self.wait(4.5)  # ⏱️ t = 0:50.50
        # self.play(FadeOut(faster_text), run_time=1)
        self.wait(8)  # ⏱️ t = 0:55.00

        # --- 6. Long pause, then pause AC; shift up; set inductor to V max; add V,I vs t graph (Impedance2 style) ---
        # self.wait(4)
        dummy_dc.clear_updaters()
        everything_shift_vec = np.array([0, 1.4, 0])
        everything_group = Group(
            *field_line_loops, *field_line_loops_reversed,
            coil_electrons, ac_source, circuit_wires, inductor_symbol,
        )
        self.play(everything_group.animate.shift(everything_shift_vec), run_time=1)  # ⏱️ t = 1:03.00
        # V max at t_angle = π/2: then I = -cos(π/2) = 0 (current zero), Q ∝ -sin(π/2) = -Q_max (charge at turning point)
        t_v_max = (PI / 2) / omega_ac
        time_tracker.set_value(t_v_max)
        drift_v_max = -ac_amplitude * np.sin(PI / 2)  # Q ∝ -sin(t_angle)
        for i, (dot, state) in enumerate(zip(coil_electrons, electron_states)):
            t_val = wrap_t(ac_base_t[i] + drift_v_max)
            dot.move_to(get_helix_point(t_val) + everything_shift_vec)
        c_v_max = np.cos(PI / 2)  # I ∝ -cos(t_angle); at π/2, I=0 so B=0
        op_f = (max(0.0, -c_v_max)) ** 2
        op_b = (max(0.0, c_v_max)) ** 2
        for line_mob in field_line_loops:
            line_mob[0].set_stroke(opacity=op_f)
            line_mob[0].set_fill(opacity=0)
            line_mob[1].set_fill(opacity=op_f)
        for line_mob in field_line_loops_reversed:
            line_mob[0].set_stroke(opacity=op_b)
            line_mob[0].set_fill(opacity=0)
            line_mob[1].set_fill(opacity=op_b)
        # self.wait(0.5)

        metallic_silver = "#C0C0C0"
        graph_center = np.array([-3, -2.2, 0]) 
        graph_axes = Axes(
            x_range=[0, 2 * PI, PI / 2],
            y_range=[-1.2, 1.2, 0.5],
            width=5.5,
            height=2.8,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        graph_axes.move_to(graph_center)
        graph_axes.fix_in_frame()
        t_label = Tex("t", font_size=28, color=WHITE).next_to(graph_axes.x_axis.get_end(), DOWN, buff=0.08)
        t_label.fix_in_frame()
        vqi_label = Tex(r"V,\;Q,\;I", font_size=28, color=WHITE, t2c={"V": TEAL, "Q": metallic_silver, "I": RED_A}).next_to(graph_axes.y_axis.get_end(), LEFT, buff=0.08)
        vqi_label.fix_in_frame()
        # self.play(run_time=1.5)
        # self.wait(0.5)
        voltage_curve = graph_axes.get_graph(lambda t: np.sin(t), x_range=[0, 2 * PI], color=TEAL, stroke_width=4)
        voltage_curve.fix_in_frame()
        self.play(DrawBorderThenFill(graph_axes), DrawBorderThenFill(t_label), DrawBorderThenFill(vqi_label), FadeIn(voltage_curve), run_time=1)  # ⏱️ t = 1:04.00
        # self.wait(2.5)
        I_amp = 0.75
        current_curve = graph_axes.get_graph(lambda t: -I_amp * np.cos(t), x_range=[0, 2 * PI], color=RED_A, stroke_width=4)
        current_curve.fix_in_frame()
        self.play(ShowCreation(current_curve), run_time=1)  # ⏱️ t = 1:05.00
        self.wait(2)  # ⏱️ t = 1:06.00

        graph_origin = graph_axes.coords_to_point(0, 0)
        glowdot = GlowDot(radius=0.12, color=TEAL, glow_factor=2.5).set_color(RED)
        glowdot.move_to(graph_origin)
        glowdot.fix_in_frame()
        vert_line = Line(graph_origin, graph_origin, stroke_color=WHITE, stroke_width=2)
        vert_line.fix_in_frame()
        self.play(FadeIn(glowdot), FadeIn(vert_line), run_time=1)  # ⏱️ t = 1:08.00
        # self.wait(0.5)

        def set_inductor_state_from_angle(t_angle):
            # Match graph: I(x) = -cos(x), so Q(x) ∝ -sin(x). Charge speed = dQ/dt ∝ I (max when I peak, 0 when I zero).
            t_time = t_angle / omega_ac
            time_tracker.set_value(t_time)
            drift = -ac_amplitude * np.sin(t_angle)  # Q ∝ -sin(t_angle)
            for i, (dot, state) in enumerate(zip(coil_electrons, electron_states)):
                t_val = wrap_t(ac_base_t[i] + drift)
                dot.move_to(get_helix_point(t_val) + everything_shift_vec)
                if t_val < 0.05 or t_val > 0.95:
                    coil_trails[i].traced_points = []
                    coil_trails[i].set_points_smoothly([])
            c = np.cos(t_angle)  # I ∝ -cos(t_angle), B ∝ I
            op_forward = (max(0.0, -c)) ** 2
            op_backward = (max(0.0, c)) ** 2
            for line_mob in field_line_loops:
                line_mob[0].set_stroke(opacity=op_forward)
                line_mob[0].set_fill(opacity=0)
                line_mob[1].set_fill(opacity=op_forward)
            for line_mob in field_line_loops_reversed:
                line_mob[0].set_stroke(opacity=op_backward)
                line_mob[0].set_fill(opacity=0)
                line_mob[1].set_fill(opacity=op_backward)

        quarter_time = 2.5
        dummy_q = Dot().set_opacity(0)

        def first_quarter_updates(mob, alpha):
            t_angle = (PI / 2) * alpha
            v_val = np.sin(t_angle)
            pt = graph_axes.coords_to_point(t_angle, v_val)
            glowdot.move_to(pt)
            vert_line.put_start_and_end_on(graph_axes.coords_to_point(t_angle, 0), pt)
            set_inductor_state_from_angle(t_angle)

        self.add(dummy_q)
        self.play(UpdateFromAlphaFunc(dummy_q, first_quarter_updates, run_time=2.5))  # ⏱️ t = 1:09.00
        self.remove(dummy_q)
        self.wait(2.5)  # ⏱️ t = 1:11.50
        note_text = TexText(r"(Basically: large $V(t)$ means large force \\ trying to accelerate the charges, so \\ $\frac{dI(t)}{dt}$ becomes large)", font_size=32, color=GREY_A, t2c = {r"V":TEAL,r"I":RED_A})
        note_text.next_to(inductor_cylinder, DOWN, buff=1)
        note_text.fix_in_frame()

        self.wait(2)  # ⏱️ t = 1:14.00


        def second_quarter_updates(mob, alpha):
            t_angle = PI / 2 + (PI / 2) * alpha
            v_val = np.sin(t_angle)
            pt = graph_axes.coords_to_point(t_angle, v_val)
            glowdot.move_to(pt)
            vert_line.put_start_and_end_on(graph_axes.coords_to_point(t_angle, 0), pt)
            set_inductor_state_from_angle(t_angle)

        self.add(dummy_q)
        self.play(UpdateFromAlphaFunc(dummy_q, second_quarter_updates, run_time=2.5))  # ⏱️ t = 1:16.00
        self.remove(dummy_q)
        self.wait(4.5)  # ⏱️ t = 1:18.50
        self.play(FadeIn(note_text),run_time=1.5)  # ⏱️ t = 1:23.00
        self.wait(2.5)  # ⏱️ t = 1:24.50

        def second_half_updates(mob, alpha):
            t_angle = PI + (PI) * alpha
            v_val = np.sin(t_angle)
            pt = graph_axes.coords_to_point(t_angle, v_val)
            glowdot.move_to(pt)
            vert_line.put_start_and_end_on(graph_axes.coords_to_point(t_angle, 0), pt)
            set_inductor_state_from_angle(t_angle)

        self.add(dummy_q)
        self.play(UpdateFromAlphaFunc(dummy_q, second_half_updates, run_time=5))  # ⏱️ t = 1:27.00
        self.remove(dummy_q)
        self.wait(0.5)  # ⏱️ t = 1:32.00

        self.play(FadeOut(glowdot), FadeOut(vert_line),FadeOut(note_text), run_time=1)  # ⏱️ t = 1:32.50
        self.wait(2.5)  # ⏱️ t = 1:33.50

        eq_anchor = graph_axes.get_corner(UR) + np.array([2.4, 0, 0])
        v_ldi_eq = Tex(r"V = L\,\frac{dI(t)}{dt}", font_size=32, color=WHITE, t2c={"V": TEAL, "I": RED_A, "L": WHITE})
        v_ldi_eq.move_to(eq_anchor).shift(LEFT * v_ldi_eq.get_width() / 2)
        v_ldi_eq.fix_in_frame()
        equals_x = v_ldi_eq.get_part_by_tex("=").get_center()[0]
        self.play(DrawBorderThenFill(v_ldi_eq), run_time=1.5)  # ⏱️ t = 1:36.00
        self.wait(1.5)  # ⏱️ t = 1:37.50
        vt_eq = Tex(r"V(t) = V_0\sin(\omega t)", font_size=32, color=WHITE, t2c={"V": TEAL, "V_0": TEAL})
        vt_eq.next_to(v_ldi_eq, DOWN, buff=0.35)
        vt_eq.shift(RIGHT * (equals_x - vt_eq.get_part_by_tex("=").get_center()[0]))
        vt_eq.fix_in_frame()
        self.play(FadeIn(vt_eq), run_time=1)  # ⏱️ t = 1:39.00
        it_eq = Tex(r"I(t) = \frac{V_0}{\omega L}\sin(\omega t - 90^\circ)", font_size=32, color=WHITE, t2c={"I": RED_A, "V_0": TEAL})
        it_eq.next_to(vt_eq, DOWN, buff=0.25)
        it_eq.shift(RIGHT * (equals_x - it_eq.get_part_by_tex("=").get_center()[0]))
        it_eq.fix_in_frame()
        self.wait(1.5)  # ⏱️ t = 1:40.00
        self.play(FadeIn(it_eq), run_time=1)  # ⏱️ t = 1:41.50
        self.wait(7.5)  # ⏱️ t = 1:42.50

        minus_90_part = it_eq.get_part_by_tex(r"- 90^\circ")
        if minus_90_part is None:
            minus_90_part = it_eq
        rect_90 = SurroundingRectangle(minus_90_part, color=YELLOW, stroke_width=3, buff=0.08)
        rect_90.fix_in_frame()
        em_induction_text = TexText(r"Electromagnetic \\ Inertia", font_size=42, color=WHITE)
        em_induction_text.next_to(it_eq, RIGHT, buff=0.3)
        em_induction_text.fix_in_frame()
        rect_induction = SurroundingRectangle(em_induction_text, color=YELLOW, stroke_width=3, buff=0.12)
        rect_induction.fix_in_frame()
        self.play(ShowCreation(rect_90), run_time=1)  # ⏱️ t = 1:50.00
        self.play(FadeIn(em_induction_text), ShowCreation(rect_induction), run_time=1.5)  # ⏱️ t = 1:51.00
        self.wait(11.5)  # ⏱️ t = 1:52.50

        # --- 7. Fade out circuit, graph, electrons, field lines; animate back inductor (upper right) and 3D capacitor (upper left) ---
        to_fade_out = Group(
            circuit_wires, inductor_symbol, ac_source,
            graph_axes, t_label, vqi_label, voltage_curve, current_curve,
            v_ldi_eq, vt_eq, it_eq, rect_90, em_induction_text, rect_induction,
            *field_line_loops, *field_line_loops_reversed,
            *coil_electrons,
        )
        self.play(FadeOut(to_fade_out), run_time=1.5)  # ⏱️ t = 2:04.00
        self.wait(1)  # ⏱️ t = 2:05.50

        upper_right_center = np.array([4.5, 2.2, 0])
        inductor_shift = upper_right_center - ind_center
        inductor_cylinder.shift(inductor_shift)
        for seg in coil_wire:
            seg.shift(inductor_shift)
        cap_center_upper_left = np.array([-4, 2.2, 0])
        cap_scale = 0.9
        plate_w = 3.5 * cap_scale
        plate_h = 3.5 * cap_scale
        plate_thick = 0.15 * cap_scale
        plate_sep = 1.2 * cap_scale
        metallic_cap = "#C0C0C0"
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"

        def create_plate_box(w, h, thick, color):
            box = Group()
            def front(u, v): return np.array([u, -thick/2, v])
            def back(u, v): return np.array([u, thick/2, v])
            def top(u, v): return np.array([u, v, h/2])
            def bottom(u, v): return np.array([u, v, -h/2])
            def left(u, v): return np.array([-w/2, u, v])
            def right(u, v): return np.array([w/2, u, v])
            for uv_func, u_r, v_r in [
                (front, (-w/2, w/2), (-h/2, h/2)), (back, (-w/2, w/2), (-h/2, h/2)),
                (top, (-w/2, w/2), (-thick/2, thick/2)), (bottom, (-w/2, w/2), (-thick/2, thick/2)),
                (left, (-thick/2, thick/2), (-h/2, h/2)), (right, (-thick/2, thick/2), (-h/2, h/2)),
            ]:
                face = ParametricSurface(uv_func=uv_func, u_range=u_r, v_range=v_r, resolution=(10, 10), color=color)
                face.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
                box.add(face)
            return box

        top_plate_cap = create_plate_box(plate_w, plate_h, plate_thick, vibrant_red)
        top_plate_cap.move_to(cap_center_upper_left + np.array([0, plate_sep/2, 0]))
        bottom_plate_cap = create_plate_box(plate_w, plate_h, plate_thick, vibrant_blue)
        bottom_plate_cap.move_to(cap_center_upper_left + np.array([0, -plate_sep/2, 0]))
        wire_len = 0.5 * cap_scale
        wire_rad = 0.08 * cap_scale
        top_wire_cap = Cylinder(radius=wire_rad, height=wire_len, axis=UP)
        top_wire_cap.move_to(top_plate_cap.get_center() + np.array([0, plate_thick/2 + wire_len/2, 0]))
        top_wire_cap.set_color(vibrant_red)
        bottom_wire_cap = Cylinder(radius=wire_rad, height=wire_len, axis=DOWN)
        bottom_wire_cap.move_to(bottom_plate_cap.get_center() + np.array([0, -plate_thick/2 - wire_len/2, 0]))
        bottom_wire_cap.set_color(vibrant_blue)
        capacitor_3d = Group(top_plate_cap, bottom_plate_cap, top_wire_cap, bottom_wire_cap)

        plate_span_y = plate_sep - plate_thick
        edge_buf = 0.2 * cap_scale
        num_ax, num_az = 5, 5
        arrow_sx = (plate_w - 2*edge_buf) / (num_ax - 1) if num_ax > 1 else 0
        arrow_sz = (plate_h - 2*edge_buf) / (num_az - 1) if num_az > 1 else 0
        cap_field_lines = Group()
        for ix in range(num_ax):
            for iz in range(num_az):
                xo = -plate_w/2 + edge_buf + ix * arrow_sx
                zo = -plate_h/2 + edge_buf + iz * arrow_sz
                start_pt = cap_center_upper_left + np.array([xo, plate_sep/2 - plate_thick/2, zo])
                end_pt = start_pt - np.array([0, plate_span_y, 0])
                arr = Arrow3D(start=start_pt, end=end_pt, thickness=0.06, height=0.18, base_radius=0.06, color=YELLOW)
                if hasattr(arr, "shaft"):
                    arr.shaft.set_color(YELLOW)
                if hasattr(arr, "cone"):
                    arr.cone.set_color(YELLOW)
                cap_field_lines.add(arr)

        self.play(
            DrawMeshThenFill3D(inductor_cylinder),
            DrawMeshThenFill3D(capacitor_3d),
            run_time=1.5
        )  # ⏱️ t = 2:06.50
        self.play(FadeIn(coil_wire), FadeIn(cap_field_lines), run_time=1)  # ⏱️ t = 2:08.00
        # self.wait(0.5)

        # --- 7b. Replace inductor cylinder and coil with static field lines + static coil path + static electrons/tails ---
        cx_static = upper_right_center[0]
        cy_static = upper_right_center[1]

        def user_to_our_static(ux, uz):
            return (cx_static + uz, cy_static + ux)

        def path_to_mobject_static(path_uxuz, arrow_interval=50, arrow_size=0.4, reverse_arrows=False):
            if len(path_uxuz) < 2:
                return VGroup()
            pts_our = [user_to_our_static(ux, uz) for (ux, uz) in path_uxuz]
            points_3d = [np.array([p[0], p[1], 0.0]) for p in pts_our]
            curve = VMobject()
            curve.set_points_smoothly(points_3d)
            curve.set_stroke(color=B_color, width=3)
            curve.set_fill(opacity=0)
            arrows = VGroup()
            for i in range(arrow_interval, len(points_3d) - 1, arrow_interval):
                start = points_3d[i]
                end = points_3d[i + 1]
                direction = end - start
                if np.linalg.norm(direction) > 1e-10:
                    angle = np.arctan2(direction[1], direction[0])
                    if reverse_arrows:
                        angle += np.pi
                    arrow = Polygon([0, 0.2, 0], [-0.2, -0.2, 0], [0.2, -0.2, 0])
                    arrow.scale(arrow_size)
                    arrow.set_fill(B_color, opacity=1)
                    arrow.set_stroke(width=0)
                    arrow.move_to((start + end) / 2)
                    arrow.rotate(angle - np.pi / 2, about_point=arrow.get_center())
                    arrows.add(arrow)
            out = VGroup(curve, arrows)
            out.fix_in_frame()
            return out

        static_field_line_loops = Group()
        for (sux, suz) in seeds_center:
            back_pts = trace_from_point(sux, suz, backward=True)
            fwd_pts = trace_from_point(sux, suz, backward=False)
            full_path = list(reversed(back_pts[:-1])) + fwd_pts
            if len(full_path) > 5:
                static_field_line_loops.add(path_to_mobject_static(full_path, reverse_arrows=False))

        num_helix_pts = 250
        helix_pts_3d = [get_helix_point(k / (num_helix_pts - 1)) + inductor_shift for k in range(num_helix_pts)]
        static_coil_path = VMobject()
        static_coil_path.set_points_smoothly(helix_pts_3d)
        static_coil_path.set_stroke(color=electron_color, width=2.5)
        static_coil_path.set_fill(opacity=0)
        static_coil_path.apply_depth_test()

        electron_t_params_static = [0.05 + (i / (num_electrons - 1)) * 0.9 for i in range(num_electrons)] if num_electrons > 1 else [0.5]
        static_electrons = Group()
        static_trails = Group()
        trail_len = 0.035
        for t0 in electron_t_params_static:
            pos = get_helix_point(t0) + inductor_shift
            dot = GlowDot(radius=electron_radius, color=electron_color, glow_factor=4.0)
            dot.move_to(pos)
            dot.apply_depth_test()
            static_electrons.add(dot)
            n_trail = 12
            t_start = max(0.0, t0 - trail_len)
            trail_pts = [get_helix_point(t_start + (t0 - t_start) * (k / n_trail)) + inductor_shift for k in range(n_trail + 1)]
            trail_curve = VMobject()
            trail_curve.set_points_smoothly(trail_pts)
            trail_curve.set_stroke(color=electron_color, width=2, opacity=0.6)
            trail_curve.set_fill(opacity=0)
            trail_curve.apply_depth_test()
            static_trails.add(trail_curve)

        inductor_static_group = Group(static_field_line_loops, static_coil_path, static_electrons, static_trails)
        self.play(
            FadeOut(inductor_cylinder),
            FadeOut(coil_wire),
            FadeIn(static_field_line_loops),
            FadeIn(static_coil_path),
            FadeIn(static_electrons),
            FadeIn(static_trails),
            run_time=1.0
        )  # ⏱️ t = 2:09.00
        # self.wait(0.5)

        # --- 8. "Electromagnetic Inertia" in larger text, lower centre, with surrounding rectangle ---
        em_inertia_large = TexText(r"Electromagnetic \\ Inertia", font_size=52, color=WHITE)
        em_inertia_large.move_to(np.array([0, -1.2, 0]))
        em_inertia_large.fix_in_frame()
        rect_inertia_large = SurroundingRectangle(em_inertia_large, color=YELLOW, stroke_width=3, buff=0.15)
        rect_inertia_large.fix_in_frame()
        # self.play(, run_time=0.8)
        self.play(FadeIn(em_inertia_large),ShowCreation(rect_inertia_large), run_time=1.5)  # ⏱️ t = 2:10.00
        self.wait(3.5)  # ⏱️ t = 2:11.50

        # --- 9. Arrow pointing up from upper edge of rectangle; "Phase shifts" above arrow; +90° and -90° left and right of that text ---
        rect_top = rect_inertia_large.get_top()
        arrow_up = Arrow(rect_top, rect_top + UP * 1.0, stroke_width=4, buff=0.1, color=WHITE)
        arrow_up.fix_in_frame()
        phase_shifts_text = TexText("Phase shifts", font_size=46, color=WHITE)
        phase_shifts_text.next_to(arrow_up, UP, buff=0.2)
        phase_shifts_text.fix_in_frame()
        # self.play(, run_time=0.6)
        self.play(GrowArrow(arrow_up),DrawBorderThenFill(phase_shifts_text), run_time=1.5)  # ⏱️ t = 2:15.00
        plus_90_tex = Tex(r"+90^\circ", font_size=46, color=WHITE)
        plus_90_tex.next_to(phase_shifts_text, LEFT, buff=1)
        plus_90_tex.fix_in_frame()
        minus_90_tex = Tex(r"-90^\circ", font_size=46, color=WHITE)
        minus_90_tex.next_to(phase_shifts_text, RIGHT, buff=1)
        minus_90_tex.fix_in_frame()
        self.play(FadeIn(plus_90_tex), FadeIn(minus_90_tex), run_time=1)  # ⏱️ t = 2:16.50
        self.wait(1)  # ⏱️ t = 2:17.50

        # --- 10. "Resistance" below Electromagnetic Inertia with different-colour rectangle; large ≠ between the two boxes ---
        resistance_text = TexText("Resistance", font_size=48, color=WHITE)
        resistance_text.next_to(rect_inertia_large, DOWN, buff=1)
        resistance_text.fix_in_frame()
        rect_resistance = SurroundingRectangle(resistance_text, color=PURPLE_A, stroke_width=3, buff=0.12)
        rect_resistance.fix_in_frame()
        neq_large = Tex(r"\neq", font_size=72, color=WHITE)
        neq_large.move_to(np.array([0, (rect_inertia_large.get_bottom()[1] + resistance_text.get_top()[1]) / 2, 0]))
        neq_large.fix_in_frame()
        self.play(DrawBorderThenFill(neq_large), run_time=1)  # ⏱️ t = 2:18.50
        self.play(FadeIn(resistance_text), ShowCreation(rect_resistance), run_time=1)  # ⏱️ t = 2:19.50
        self.wait(2)  # ⏱️ t = 2:20.50

        dissipates_tex = TexText(r"$\Rightarrow$ Dissipates energy", font_size=36, color=WHITE)
        dissipates_tex.next_to(rect_resistance, RIGHT, buff=0.35)
        dissipates_tex.fix_in_frame()
        stores_tex = TexText(r"$\Rightarrow$ Temporarily stores \\ and releases energy", font_size=36, color=WHITE)
        stores_tex.next_to(rect_inertia_large, RIGHT, buff=0.35)
        stores_tex.fix_in_frame()
        self.play(FadeIn(dissipates_tex), run_time=1)  # ⏱️ t = 2:22.50
        self.wait(3)  # ⏱️ t = 2:23.50
        self.play(FadeIn(stores_tex), run_time=1)  # ⏱️ t = 2:26.50
        self.wait(3.5)  # ⏱️ t = 2:27.50

        self.play(
            FlashAround(plus_90_tex, color=YELLOW, buff=0.12),
            FlashAround(minus_90_tex, color=YELLOW, buff=0.12),
            run_time=1
        )  # ⏱️ t = 2:31.00
        self.wait(3)  # ⏱️ t = 2:32.00

        # --- 11. "Reactance" and "\Leftarrow" as two mobjects, to the left of Electromagnetic Inertia box ---
        reactance_text = Tex(r"\text{Reactance}", font_size=42, color=WHITE)
        reactance_arrow = Tex(r"\Leftarrow", font_size=42, color=WHITE)
        reactance_arrow.next_to(reactance_text, RIGHT, buff=0.2)
        Group(reactance_text,reactance_arrow).next_to(rect_inertia_large, LEFT, buff=0.35)
        reactance_text.fix_in_frame()
        reactance_arrow.fix_in_frame()
        self.play(FadeIn(reactance_arrow), FadeIn(reactance_text), run_time=1.5)  # ⏱️ t = 2:35.00
        self.wait(6)  # ⏱️ t = 2:36.50
        self.play(FlashAround(stores_tex))  # ⏱️ t = 2:42.50
        self.wait(3)  # ⏱️ t = 2:43.50

        # --- 12. Fade out everything except resistance (box+text) and reactance text ---
        to_fade_out_phase2 = Group(
            em_inertia_large, rect_inertia_large, arrow_up, phase_shifts_text,
            plus_90_tex, minus_90_tex, neq_large, dissipates_tex, stores_tex,
            capacitor_3d, cap_field_lines, inductor_static_group,reactance_arrow
        )
        self.play(FadeOut(to_fade_out_phase2), run_time=1.5)  # ⏱️ t = 2:46.50
        self.wait(0.5)  # ⏱️ t = 2:48.00

        rect_reactance = SurroundingRectangle(reactance_text, color=BLUE_B, stroke_width=3, buff=0.12)
        rect_reactance.fix_in_frame()
        self.play(ShowCreation(rect_reactance), run_time=1)  # ⏱️ t = 2:48.50
        # self.wait(0.5)

        # --- 13. Shift resistance to upper right, reactance to upper left ---
        upper_left_pos = np.array([-4.2, 2.0, 0])
        upper_right_pos = np.array([4.2, 2.0, 0])
        resistance_group = Group(resistance_text, rect_resistance)
        reactance_group = Group(reactance_text, rect_reactance)
        resistance_group.generate_target()
        resistance_group.target.move_to(upper_right_pos)
        reactance_group.generate_target()
        reactance_group.target.move_to(upper_left_pos)
        self.play(MoveToTarget(resistance_group), MoveToTarget(reactance_group), run_time=1.5)  # ⏱️ t = 2:49.50
        self.wait(0.5)  # ⏱️ t = 2:51.00

        # --- 14. Large V(t)/I(t) in centre; highlight resistance then reactance; = Z and Impedance box ---
        frac_vi = Tex(r"\frac{V(t)}{I(t)}", font_size=56, color=WHITE,t2c={"V": TEAL, "I": RED_A})
        frac_vi.move_to(ORIGIN).shift(0.5*LEFT)
        frac_vi.fix_in_frame()
        self.play(DrawBorderThenFill(frac_vi), run_time=1.5)  # ⏱️ t = 2:51.50
        self.wait(0.5)  # ⏱️ t = 2:53.00
        self.play(FlashAround(rect_resistance, buff=0.1), run_time=1)  # ⏱️ t = 2:53.50
        self.play(FlashAround(rect_reactance, buff=0.1), run_time=1)  # ⏱️ t = 2:54.50
        self.wait(5.5)  # ⏱️ t = 2:55.50

        z_eq = Tex(r"= Z", font_size=56, color=WHITE,t2c = {r"Z": GOLD})
        z_eq.next_to(frac_vi, RIGHT, buff=0.35)
        z_eq.fix_in_frame()
        equation_centre = Group(frac_vi, z_eq)
        impedance_text = TexText(r"Impedance $Z$", font_size=44, color=WHITE,t2c = {r"Z": GOLD})
        impedance_text.next_to(equation_centre, DOWN, buff=0.4)
        impedance_text.fix_in_frame()
        rect_impedance = SurroundingRectangle(impedance_text, color=YELLOW, stroke_width=3, buff=0.12)
        rect_impedance.fix_in_frame()
        self.play(DrawBorderThenFill(z_eq), DrawBorderThenFill(impedance_text), ShowCreation(rect_impedance), run_time=1.5)  # ⏱️ t = 3:01.00
        self.wait(8.5)  # ⏱️ t = 3:02.50

        opposition_tex = TexText(r"Circuit's total opposition \\ to current", font_size=32, color=WHITE)
        opposition_tex.next_to(rect_impedance, DOWN, buff=0.25)
        opposition_tex.fix_in_frame()
        self.play(FadeIn(opposition_tex), run_time=1)  # ⏱️ t = 3:11.00
        self.wait(13)  # ⏱️ t = 3:12.00

        # --- 15. Arrows from V/I = Z equation to Resistance and to Reactance; "?" next to each arrow ---
        eq_center = rect_impedance.get_center()
        arr_to_resistance = Arrow(
            eq_center + np.array([1.35, 0.0, 0]),
            resistance_group.get_bottom() + np.array([0.0, 0, 0]),
            stroke_width=3, buff=0.12, color=WHITE
        )
        arr_to_reactance = Arrow(
            eq_center + np.array([-1.35, 0.0, 0]),
            reactance_group.get_bottom() + np.array([0.0, 0, 0]),
            stroke_width=3, buff=0.12, color=WHITE
        )
        arr_to_resistance.fix_in_frame()
        arr_to_reactance.fix_in_frame()
        q_resistance = Tex("?", font_size=48, color=YELLOW)
        q_resistance.next_to(arr_to_resistance, UP, buff=0.15).shift(1.35*DOWN)
        q_resistance.fix_in_frame()
        q_reactance = Tex("?", font_size=48, color=YELLOW)
        q_reactance.next_to(arr_to_reactance, UP, buff=0.15).shift(1.35*DOWN)
        q_reactance.fix_in_frame()
        self.play(
            FadeIn(arr_to_resistance), FadeIn(arr_to_reactance),
            FadeIn(q_resistance), FadeIn(q_reactance),
            run_time=1.0
        )  # ⏱️ t = 3:25.00
        self.wait(1.5)  # ⏱️ t = 3:26.00

        # --- 16. Fade out opposition, arrows, ?s, resistance/reactance boxes; then Z and Impedance box ---
        self.play(
            FadeOut(opposition_tex),
            FadeOut(arr_to_resistance), FadeOut(arr_to_reactance),
            FadeOut(q_resistance), FadeOut(q_reactance),
            FadeOut(resistance_group), FadeOut(reactance_group),
            run_time=1.0
        )  # ⏱️ t = 3:27.50
        self.play(FadeOut(z_eq), FadeOut(impedance_text), FadeOut(rect_impedance), run_time=1)  # ⏱️ t = 3:28.50
        # self.wait(0.2)

        # --- 17. Shift V(t)/I(t) up and left; fade in V,I vs t graph below ---
        frac_vi_target_pos = np.array([-3.2, 0.9, 0])
        frac_vi.generate_target()
        frac_vi.target.move_to(frac_vi_target_pos)
        self.play(MoveToTarget(frac_vi), run_time=1)  # ⏱️ t = 3:29.50
        # self.wait(0.3)

        graph_width_vi = 5.5
        graph_height_vi = 2.8
        graph_center_vi = frac_vi_target_pos + np.array([0, -graph_height_vi * 0.5 - 1.6, 0])
        axes_vi = Axes(
            x_range=[0, 2 * PI, PI / 2],
            y_range=[-1.2, 1.2, 0.5],
            width=graph_width_vi,
            height=graph_height_vi,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        axes_vi.move_to(graph_center_vi)
        axes_vi.fix_in_frame()
        t_label_vi = Tex("t", font_size=28, color=WHITE).next_to(axes_vi.x_axis.get_end(), DOWN, buff=0.08)
        t_label_vi.fix_in_frame()
        vi_label_vi = Tex(r"V,\;I", font_size=28, color=WHITE, t2c={"V": TEAL, "I": RED_A}).next_to(axes_vi.y_axis.get_end(), LEFT, buff=0.08)
        vi_label_vi.fix_in_frame()
        voltage_curve_vi = axes_vi.get_graph(lambda t: np.sin(t), x_range=[0, 2 * PI], color=TEAL, stroke_width=4)
        voltage_curve_vi.fix_in_frame()
        I_0_val = 0.75
        phi_phase = -PI / 2  # inductor: I lags by 90°
        current_curve_vi = axes_vi.get_graph(lambda t: I_0_val * np.sin(t + phi_phase), x_range=[0, 2 * PI], color=RED_A, stroke_width=4)
        current_curve_vi.fix_in_frame()
        self.play(
            DrawBorderThenFill(axes_vi), FadeIn(t_label_vi), FadeIn(vi_label_vi),
            ShowCreation(voltage_curve_vi),
            run_time=1.5
        )  # ⏱️ t = 3:30.50
        self.play(
            ShowCreation(current_curve_vi),
            run_time=1.5
        )  # ⏱️ t = 3:32.00
        self.wait(1)  # ⏱️ t = 3:33.50

        # --- 18. V(t) and I(t) from the fraction animate to the right of the curves; then fade in full equations ---
        graph_right = axes_vi.get_corner(UR)[0]
        vt_label_pos = np.array([graph_right + 0.5, axes_vi.coords_to_point(2 * PI, 1)[1]-0.5, 0])
        it_label_pos = np.array([graph_right + 0.5, axes_vi.coords_to_point(2 * PI, I_0_val * np.sin(2 * PI + phi_phase))[1], 0])
        vt_standalone = Tex(r"V(t)", font_size=36, t2c={"V": TEAL, "I": RED_A})
        it_standalone = Tex(r"I(t)", font_size=36, t2c={"V": TEAL, "I": RED_A})
        frac_center = frac_vi.get_center()
        frac_h = frac_vi.get_height()
        start_vt = frac_center + UP * (frac_h * 0.28)
        start_it = frac_center + DOWN * (frac_h * 0.28)
        vt_standalone.move_to(start_vt)
        it_standalone.move_to(start_it)
        vt_standalone.fix_in_frame()
        it_standalone.fix_in_frame()
        self.play(
            FadeOut(frac_vi),
            FadeIn(vt_standalone),
            FadeIn(it_standalone),
            run_time=0.75
        )  # ⏱️ t = 3:34.50
        # self.wait(0.2)
        vt_standalone.generate_target()
        vt_standalone.target.move_to(vt_label_pos)
        # self.wait(0.15)
        it_standalone.generate_target()
        it_standalone.target.move_to(it_label_pos)
        self.play(MoveToTarget(it_standalone),MoveToTarget(vt_standalone), run_time=1)  # ⏱️ t = 3:35.25
        self.wait(1.25)  # ⏱️ t = 3:36.25

        # --- 19. Fade in = V_0 sin(ωt) and = I_0 sin(ωt + φ) to the right of V(t) and I(t) ---
        eq_v0 = Tex(r"= V_0 \sin(\omega t)", font_size=36, color=WHITE, t2c={"V_0": TEAL})
        eq_v0.next_to(vt_standalone, RIGHT, buff=0.2)
        eq_v0.fix_in_frame()
        eq_i0 = Tex(r"= I_0 \sin(\omega t + \phi)", font_size=36, color=WHITE, t2c={"I_0": RED_A, r"\phi": BLUE_B})
        eq_i0.next_to(it_standalone, RIGHT, buff=0.2)
        eq_i0.fix_in_frame()
        self.play(FadeIn(eq_v0), FadeIn(eq_i0), run_time=1)  # ⏱️ t = 3:37.50
        self.wait(6.5)  # ⏱️ t = 3:38.50

        # --- 21. Phasor diagram axes (same size as graph, aligned) to the right of equations ---
        phasor_width = graph_height_vi
        phasor_height = graph_height_vi
        phasor_center = np.array([graph_right + 3.6 + phasor_width / 2, graph_center_vi[1], 0])
        phasor_axes = Axes(
            x_range=[-1.2, 1.2, 0.5],
            y_range=[-1.2, 1.2, 0.5],
            width=phasor_width,
            height=phasor_height,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        phasor_axes.move_to(phasor_center)
        phasor_axes.fix_in_frame()
        self.play(DrawBorderThenFill(phasor_axes), run_time=1.0)  # ⏱️ t = 3:45.00
        phasor_re_label = Tex(r"\text{Re}", font_size=32, color=WHITE).next_to(phasor_axes.x_axis.get_end(), RIGHT, buff=0.08)
        phasor_im_label = Tex(r"\text{Im}", font_size=32, color=WHITE).next_to(phasor_axes.y_axis.get_end(), RIGHT, buff=0.08)
        phasor_re_label.fix_in_frame()
        phasor_im_label.fix_in_frame()
        self.play(DrawBorderThenFill(phasor_re_label), DrawBorderThenFill(phasor_im_label), run_time=0.5)  # ⏱️ t = 3:46.00
        self.wait(0.5)  # ⏱️ t = 3:46.50

        # --- 22. Phasors for V and I (V along +x at t=0, I at angle φ) ---
        phasor_origin = phasor_axes.coords_to_point(0, 0)
        V_0_phasor = 1.0
        tip_V = phasor_axes.coords_to_point(V_0_phasor, 0)
        tip_I = phasor_axes.coords_to_point(I_0_val * np.cos(phi_phase), I_0_val * np.sin(phi_phase))
        phasor_V = Arrow(phasor_origin, tip_V, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2, color=TEAL).set_color(TEAL)
        phasor_I = Arrow(phasor_origin, tip_I, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2, color=RED_A).set_color(RED_A)
        phasor_V.fix_in_frame()
        phasor_I.fix_in_frame()
        self.play(GrowArrow(phasor_V), GrowArrow(phasor_I), run_time=1.0)  # ⏱️ t = 3:47.00
        self.wait(5)  # ⏱️ t = 3:48.00

        # --- 23. Rectangles around V_0, I_0; then around +φ (different colour) ---
        rect_V0 = SurroundingRectangle(eq_v0.get_part_by_tex("V_0"), color=TEAL, stroke_width=2, buff=0.06)
        rect_V0.fix_in_frame()
        rect_I0 = SurroundingRectangle(eq_i0.get_part_by_tex("I_0"), color=RED_A, stroke_width=2, buff=0.06)
        rect_I0.fix_in_frame()
        self.play(ShowCreation(rect_V0), ShowCreation(rect_I0), run_time=1)  # ⏱️ t = 3:53.00
        self.wait(1)  # ⏱️ t = 3:54.00
        self.play(FadeOut(rect_V0),FadeOut(rect_I0),run_time=0.5)  # ⏱️ t = 3:55.00
        # self.wait(0.5)
        phi_part = eq_i0.get_part_by_tex(r"+ \phi")
        rect_phi = SurroundingRectangle(phi_part, color=YELLOW, stroke_width=2, buff=0.06)
        rect_phi.fix_in_frame()
        self.play(ShowCreation(rect_phi), run_time=1)  # ⏱️ t = 3:55.50
        self.wait(1)  # ⏱️ t = 3:56.50
        self.play(FadeOut(rect_phi), run_time=0.5)  # ⏱️ t = 3:57.50
        # --- 24. Rectangles around both ω; text "Steady state AC electricity: ω the same for all sinusoidal quantities" with rectangle ---
        omega_v = eq_v0.get_part_by_tex(r"\omega")
        omega_i = eq_i0.get_part_by_tex(r"\omega")

        rect_omega_v = SurroundingRectangle(omega_v, color=ORANGE, stroke_width=2, buff=0.05)
        rect_omega_i = SurroundingRectangle(omega_i, color=ORANGE, stroke_width=2, buff=0.05)
        rect_omega_v.fix_in_frame()
        rect_omega_i.fix_in_frame()
        omega_text = TexText(r"Steady state AC electricity: \\ $\omega$ the same for all sinusoidal quantities", font_size=32, color=WHITE)
        omega_text.next_to(eq_v0, UP, buff=0.4)
        omega_text.fix_in_frame()
        rect_omega_text = SurroundingRectangle(omega_text, color=ORANGE, stroke_width=2, buff=0.1)
        rect_omega_text.fix_in_frame()
        self.wait(5)  # ⏱️ t = 3:58.00
        self.play(ShowCreation(rect_omega_v), ShowCreation(rect_omega_i), FadeIn(omega_text), ShowCreation(rect_omega_text), run_time=1.5)  # ⏱️ t = 4:03.00
        self.wait(4.5)  # ⏱️ t = 4:04.50
        self.play(FadeOut(omega_text), FadeOut(rect_omega_text), FadeOut(rect_omega_v), FadeOut(rect_omega_i), run_time=1)  # ⏱️ t = 4:09.00
        self.wait(1)  # ⏱️ t = 4:10.00

        # --- 25. "Impedance Z = \tilde{V}/\tilde{I}" above phasor diagram ---
        imp_eq_phasor = Tex(r"\text{Impedance } Z = \frac{\tilde{V}}{\tilde{I}}", font_size=40, color=WHITE,t2c={r"Z": GOLD, r"V": TEAL, r"I": RED_A})
        imp_eq_phasor.next_to(phasor_axes, UP, buff=0.35)
        imp_eq_phasor[0].set_color(WHITE)
        imp_eq_phasor.fix_in_frame()
        self.play(FadeIn(imp_eq_phasor), run_time=1)  # ⏱️ t = 4:11.00
        self.wait(3.5)  # ⏱️ t = 4:12.00

        # --- 26. Map current arrow onto voltage arrow, current curve onto voltage curve; then reverse ---
        phasor_I_save = phasor_I.copy()
        current_curve_vi_save = current_curve_vi.copy()
        self.play(
            Transform(phasor_I, phasor_V.copy().set_color(RED_A)),
            Transform(current_curve_vi, voltage_curve_vi.copy().set_color(RED_A)),
            run_time=1.5
        )  # ⏱️ t = 4:15.50
        self.wait(5.5)  # ⏱️ t = 4:17.00
        self.play(
            Transform(phasor_I, phasor_I_save),
            Transform(current_curve_vi, current_curve_vi_save),
            run_time=1.5
        )  # ⏱️ t = 4:22.50
        self.wait(1.25)  # ⏱️ t = 4:24.00

        # --- 26b. Shift up Impedance Z equation; add "= |Z| angle phi" below with = aligned ---
        imp_eq_phasor.generate_target()
        imp_eq_phasor.target.shift(UP * 0.35)
        self.play(MoveToTarget(imp_eq_phasor), run_time=0.75)  # ⏱️ t = 4:25.25
        eq_angle_phi = Tex(r"= |Z| \angle \phi", font_size=40, color=WHITE, t2c={r"Z": GOLD, r"\phi": BLUE_B})
        eq_angle_phi.next_to(imp_eq_phasor, DOWN, buff=0.25)
        eq_angle_phi.fix_in_frame()
        # Align = sign with equation above
        eq_sign = imp_eq_phasor.get_part_by_tex("=")
        eq_angle_sign = eq_angle_phi.get_part_by_tex("=")
        eq_angle_phi.shift(RIGHT * (eq_sign.get_center()[0] - eq_angle_sign.get_center()[0]))
        self.play(FadeIn(eq_angle_phi), run_time=1)  # ⏱️ t = 4:26.00
        # self.wait(0.3)

        # --- 27. Transform to "Impedance b + jc = \tilde{V}/\tilde{I}" ---
        imp_eq_complex = Tex(r"\text{Impedance } b + jc = \frac{\tilde{V}}{\tilde{I}}", font_size=40, color=WHITE, t2c={r"V": TEAL, r"I": RED_A})
        imp_eq_complex.move_to(imp_eq_phasor.get_center())
        imp_eq_complex.fix_in_frame()
        imp_eq_complex[0].set_color(WHITE)
        # self.play(Transform(imp_eq_phasor, imp_eq_complex), run_time=0.9)
        self.wait(5)  # ⏱️ t = 4:27.00

        # --- 28. Rectangle around |Z|: current magnitude = voltage (yellow highlight), then revert; fade out rect ---
        Z_mag_part = eq_angle_phi.get_part_by_tex("|Z|")
        rect_b = SurroundingRectangle(Z_mag_part, color=GOLD, stroke_width=2, buff=0.06)
        rect_b.fix_in_frame()
        self.play(ShowCreation(rect_b), run_time=1)  # ⏱️ t = 4:32.00
        scale_I_to_V = V_0_phasor / (I_0_val * np.sqrt(np.cos(phi_phase)**2 + np.sin(phi_phase)**2))
        tip_I_scaled = phasor_axes.coords_to_point(I_0_val * scale_I_to_V * np.cos(phi_phase), I_0_val * scale_I_to_V * np.sin(phi_phase))
        phasor_I_mag = Arrow(phasor_origin, tip_I_scaled, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2, color=YELLOW)
        phasor_I_mag.fix_in_frame()
        current_curve_yellow = axes_vi.get_graph(lambda t: np.sin(t + phi_phase), x_range=[0, 2 * PI], color=YELLOW, stroke_width=5)
        current_curve_yellow.fix_in_frame()
        self.wait(1.5)  # ⏱️ t = 4:33.00
        self.play(Transform(phasor_I, phasor_I_mag), Transform(current_curve_vi, current_curve_yellow), run_time=1.0)  # ⏱️ t = 4:34.50
        self.wait(1)  # ⏱️ t = 4:35.50
        self.play(Transform(phasor_I, phasor_I_save), Transform(current_curve_vi, current_curve_vi_save), run_time=1.0)  # ⏱️ t = 4:36.50
        self.play(FadeOut(rect_b), run_time=0.5)  # ⏱️ t = 4:37.50
        # self.wait(0.3)

        # --- 29. Rectangle around phi: current phase = voltage (yellow), then revert; fade out rect ---
        phi_part = eq_angle_phi.get_part_by_tex(r"\phi")
        rect_c = SurroundingRectangle(phi_part, color=PURPLE_A, stroke_width=2, buff=0.06)
        rect_c.fix_in_frame()
        self.play(ShowCreation(rect_c), run_time=1)  # ⏱️ t = 4:38.00
        tip_I_phase_V = phasor_axes.coords_to_point(V_0_phasor * 0.7, 0)  # I aligned with V (along +x)
        phasor_I_phaseV = Arrow(phasor_origin, tip_I_phase_V, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2, color=YELLOW)
        phasor_I_phaseV.fix_in_frame()
        current_curve_phaseV = axes_vi.get_graph(lambda t: I_0_val * np.sin(t), x_range=[0, 2 * PI], color=YELLOW, stroke_width=5)
        current_curve_phaseV.fix_in_frame()
        self.wait(1)  # ⏱️ t = 4:39.00
        self.play(Transform(phasor_I, phasor_I_phaseV), Transform(current_curve_vi, current_curve_phaseV), run_time=1.0)  # ⏱️ t = 4:40.00
        self.wait(1)  # ⏱️ t = 4:41.00
        self.play(Transform(phasor_I, phasor_I_save), Transform(current_curve_vi, current_curve_vi_save), run_time=1.0)  # ⏱️ t = 4:42.00
        self.play(FadeOut(rect_c), run_time=0.5)  # ⏱️ t = 4:43.00
        self.wait(1)  # ⏱️ t = 4:43.50

        # --- 29b. Shift both equations up; add "= b + jc" below with = aligned ---
        eq_group_top = VGroup(imp_eq_phasor, eq_angle_phi)
        eq_group_top.generate_target()
        eq_group_top.target.shift(UP * 0.4)
        self.play(MoveToTarget(eq_group_top), run_time=0.5)  # ⏱️ t = 4:44.50
        eq_bjc = Tex(r"= b + jc", font_size=40, color=WHITE)
        eq_bjc.next_to(eq_angle_phi, DOWN, buff=0.25)
        eq_bjc.fix_in_frame()
        eq_sign_top = imp_eq_phasor.get_part_by_tex("=")
        eq_bjc_sign = eq_bjc.get_part_by_tex("=")
        eq_bjc.shift(RIGHT * (eq_sign_top.get_center()[0] - eq_bjc_sign.get_center()[0]))
        self.play(DrawBorderThenFill(eq_bjc), run_time=1)  # ⏱️ t = 4:45.00
        self.wait(4.0)  # ⏱️ t = 4:46.00

        # --- 29c. Info box upper left: "To convert:", b = |Z| cos(phi), c = |Z| sin(phi); then fade out ---
        to_convert_heading = TexText("To convert:", font_size=42, color=WHITE)
        to_convert_heading.next_to(imp_eq_phasor,UP,buff=2)
        to_convert_heading.fix_in_frame()
        to_convert_ul = Underline(to_convert_heading)
        to_convert_ul.fix_in_frame()
        eq_b_cos = Tex(r"b = |Z| \cos(\phi)", font_size=32, color=WHITE, t2c={r"Z": GOLD, r"\phi": BLUE_B})
        eq_b_cos.next_to(to_convert_heading, DOWN, buff=0.4)
        eq_b_cos.fix_in_frame()
        eq_c_sin = Tex(r"c = |Z| \sin(\phi)", font_size=32, color=WHITE, t2c={r"Z": GOLD, r"\phi": BLUE_B})
        eq_c_sin.next_to(eq_b_cos, DOWN, buff=0.3)
        eq_c_sin.fix_in_frame()
        info_box = VGroup(to_convert_heading, to_convert_ul, eq_b_cos, eq_c_sin)
        info_rect = SurroundingRectangle(info_box, color=WHITE, stroke_width=2, buff=0.2)
        info_rect.fix_in_frame()
        info_box_with_rect = VGroup(info_box, info_rect)
        self.play(FadeIn(info_box_with_rect), run_time=1)  # ⏱️ t = 4:50.00
        self.wait(2.5)  # ⏱️ t = 4:51.00
        self.play(FadeOut(info_box_with_rect), run_time=1)  # ⏱️ t = 4:53.50
        # self.wait(0.5)

        # --- 29d. Fade out the three equations; fade in "Impedance b + jc = Ṽ/Ĩ" with rectangle; pause; fade out ---
        self.play(
            FadeOut(imp_eq_phasor),
            FadeOut(eq_angle_phi),
            FadeOut(eq_bjc),
            run_time=1
        )  # ⏱️ t = 4:54.50
        imp_eq_in_box = Tex(r"\text{Impedance } b + jc = \frac{\tilde{V}}{\tilde{I}}", font_size=40, color=WHITE, t2c={r"V": TEAL, r"I": RED_A})
        imp_eq_in_box.next_to(phasor_axes, UP, buff=0.35)
        imp_eq_in_box.fix_in_frame()
        imp_eq_in_box[0].set_color(WHITE)
        rect_imp_box = SurroundingRectangle(imp_eq_in_box, color=YELLOW, stroke_width=2, buff=0.12)
        rect_imp_box.fix_in_frame()
        self.play(FadeIn(imp_eq_in_box), ShowCreation(rect_imp_box), run_time=1)  # ⏱️ t = 4:55.50
        self.wait(3)  # ⏱️ t = 4:56.50
        self.play(FadeOut(imp_eq_in_box), FadeOut(rect_imp_box), run_time=1)  # ⏱️ t = 4:59.50
        self.wait(2)  # ⏱️ t = 5:00.50

        # --- 30. Fade out I_0 sin(ωt+φ) (leave I(t)=), current curve, current phasor; fade in Z = above phasor ---
        it_equals_only = Tex(r"I(t) =", font_size=36, color=RED_A, t2c={r"V": TEAL, r"I": RED_A, r"Z": GOLD, r"\phi": BLUE_B})
        it_equals_only.move_to(it_standalone.get_center()).align_to(it_standalone, LEFT)
        it_equals_only.fix_in_frame()
        z_eq_above = Tex(r"Z =", font_size=40, color=WHITE, t2c={r"V": TEAL, r"I": RED_A, r"Z": GOLD, r"\phi": BLUE_B, r"R": PURPLE_A, r"X": BLUE_B})
        z_eq_above.next_to(phasor_axes, UP, buff=0.35).shift(0.5*LEFT)
        z_eq_above.fix_in_frame()
        self.play(
            FadeOut(eq_i0),
            FadeOut(current_curve_vi),
            FadeOut(phasor_I),
            run_time=1
        )  # ⏱️ t = 5:02.50
        self.play(Transform(it_standalone, it_equals_only), FadeIn(z_eq_above), run_time=1)  # ⏱️ t = 5:03.50
        self.wait(2)  # ⏱️ t = 5:04.50

        # --- 31. Circuit (AC + resistor) in upper left: same layout and sizes as Impedance2 resistor / Impedance3 inductor ---
        ul_center = np.array([-3.5, 1.75, 0])
        wire_length_half = 2.5
        wire_height_half = 1.5
        ckt_wx_left = ul_center[0] - wire_length_half
        ckt_wx_right = ul_center[0] + wire_length_half
        ckt_wy_top = ul_center[1] + wire_height_half
        ckt_wy_bottom = ul_center[1] - wire_height_half
        resistor_center_y = ul_center[1]
        resistor_width = 0.3
        resistor_height = 0.8
        # AC source: same as Impedance2 (radius 0.3, 50 pts wave, stroke 3 circle / 4 wave)
        ac_rad_ckt = 0.3
        ac_pos_ckt = np.array([ckt_wx_left, resistor_center_y, 0])
        ac_circle_ckt = Circle(radius=ac_rad_ckt, stroke_color=WHITE, stroke_width=3, fill_opacity=0).move_to(ac_pos_ckt)
        wave_pts_ckt = []
        for i in range(50):
            t = i / 49
            wave_pts_ckt.append([(t - 0.5) * ac_rad_ckt * 1.6, 0.5 * ac_rad_ckt * np.sin(2 * PI * t), 0])
        ac_wave_ckt = VMobject().set_points_as_corners(wave_pts_ckt).set_stroke(color=TEAL, width=4).move_to(ac_pos_ckt)
        ac_source_ckt = VGroup(ac_circle_ckt, ac_wave_ckt)
        # Wires: same as Impedance2 (left terminals at ±0.3 from center, stroke_width=4)
        wire_t_ckt = Line(np.array([ckt_wx_left, resistor_center_y + 0.3, 0]), np.array([ckt_wx_left, ckt_wy_top, 0]), stroke_color=WHITE, stroke_width=4)
        wire_b_ckt = Line(np.array([ckt_wx_left, resistor_center_y - 0.3, 0]), np.array([ckt_wx_left, ckt_wy_bottom, 0]), stroke_color=WHITE, stroke_width=4)
        wire_hb_ckt = Line(np.array([ckt_wx_left, ckt_wy_bottom, 0]), np.array([ckt_wx_right, ckt_wy_bottom, 0]), stroke_color=WHITE, stroke_width=4)
        wire_rb_ckt = Line(np.array([ckt_wx_right, ckt_wy_bottom, 0]), np.array([ckt_wx_right, resistor_center_y - resistor_height / 2, 0]), stroke_color=WHITE, stroke_width=4)
        wire_rt_ckt = Line(np.array([ckt_wx_right, resistor_center_y + resistor_height / 2, 0]), np.array([ckt_wx_right, ckt_wy_top, 0]), stroke_color=WHITE, stroke_width=4)
        wire_ht_ckt = Line(np.array([ckt_wx_right, ckt_wy_top, 0]), np.array([ckt_wx_left, ckt_wy_top, 0]), stroke_color=WHITE, stroke_width=4)
        res_symbol_ckt = Rectangle(width=resistor_width, height=resistor_height, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        res_symbol_ckt.move_to(np.array([ckt_wx_right, resistor_center_y, 0]))
        circuit_R = VGroup(wire_t_ckt, wire_b_ckt, wire_hb_ckt, wire_rb_ckt, wire_rt_ckt, wire_ht_ckt, ac_source_ckt, res_symbol_ckt)
        for m in circuit_R:
            m.fix_in_frame()
        self.play(DrawBorderThenFill(circuit_R), run_time=1.5)  # ⏱️ t = 5:06.50
        self.wait(0.5)  # ⏱️ t = 5:08.00

        # --- 32. Fade in current curve and current phasor (resistive: I in phase with V) ---
        current_curve_R = axes_vi.get_graph(lambda t: I_0_val * np.sin(t), x_range=[0, 2 * PI], color=RED_A, stroke_width=4)
        current_curve_R.fix_in_frame()
        tip_I_R = phasor_axes.coords_to_point(I_0_val, 0)
        phasor_I_R = Arrow(phasor_origin, tip_I_R, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2, color=RED_A).set_color(RED_A)
        phasor_I_R.fix_in_frame()
        self.play(ShowCreation(current_curve_R), GrowArrow(phasor_I_R), run_time=1)  # ⏱️ t = 5:08.50
        self.wait(2.5)  # ⏱️ t = 5:09.50
        eq_R = Tex(r"\frac{V_0}{R} \sin(\omega t)", font_size=32, color=WHITE, t2c={"V_0": TEAL, r"V": TEAL, r"I": RED_A, r"Z": GOLD, r"\phi": BLUE_B, r"R": PURPLE_A, r"X": BLUE_B})
        eq_R.next_to(it_standalone, RIGHT, buff=0.2)
        eq_R.fix_in_frame()
        z_R = Tex(r"R", font_size=40, color=WHITE, t2c={r"V": TEAL,"V_0": TEAL, r"I": RED_A, r"Z": GOLD, r"\phi": BLUE_B, r"R": PURPLE_A, r"X": BLUE_B})
        z_R.next_to(z_eq_above, RIGHT, buff=0.2)
        z_R.fix_in_frame()
        self.play(FadeIn(eq_R), FadeIn(z_R), run_time=1.5)  # ⏱️ t = 5:12.00
        self.wait(5)  # ⏱️ t = 5:13.50

        # --- 33. Fade out current equation, R; transform circuit to AC + capacitor (Impedance2 style) ---
        self.play(FadeOut(eq_R), FadeOut(z_R), FadeOut(current_curve_R), FadeOut(phasor_I_R), run_time=1.5)  # ⏱️ t = 5:18.50
        cap_gap_ckt = 0.1
        cap_line_top_ckt = Line(np.array([ckt_wx_right - 0.4, resistor_center_y + cap_gap_ckt, 0]), np.array([ckt_wx_right + 0.4, resistor_center_y + cap_gap_ckt, 0]), stroke_color=WHITE, stroke_width=4)
        cap_line_bot_ckt = Line(np.array([ckt_wx_right - 0.4, resistor_center_y - cap_gap_ckt, 0]), np.array([ckt_wx_right + 0.4, resistor_center_y - cap_gap_ckt, 0]), stroke_color=WHITE, stroke_width=4)
        cap_symbol_ckt = VGroup(cap_line_top_ckt, cap_line_bot_ckt)
        cap_symbol_ckt.move_to(np.array([ckt_wx_right, ul_center[1], 0]))
        cap_symbol_ckt.fix_in_frame()
        # Extend right wires to touch capacitor plates (bottom wire up to bottom plate, top wire down to top plate)
        wire_rb_to_cap = Line(np.array([ckt_wx_right, ckt_wy_bottom, 0]), np.array([ckt_wx_right, resistor_center_y - cap_gap_ckt, 0]), stroke_color=WHITE, stroke_width=4)
        wire_rb_to_cap.fix_in_frame()
        wire_rt_from_cap = Line(np.array([ckt_wx_right, resistor_center_y + cap_gap_ckt, 0]), np.array([ckt_wx_right, ckt_wy_top, 0]), stroke_color=WHITE, stroke_width=4)
        wire_rt_from_cap.fix_in_frame()
        self.play(
            Transform(wire_rb_ckt, wire_rb_to_cap),
            Transform(wire_rt_ckt, wire_rt_from_cap),
            Transform(res_symbol_ckt, cap_symbol_ckt),
            run_time=1.5
        )  # ⏱️ t = 5:20.00
        self.wait(0.5)  # ⏱️ t = 5:21.50
        current_curve_C = axes_vi.get_graph(lambda t: I_0_val * np.sin(t + PI/2), x_range=[0, 2 * PI], color=RED_A, stroke_width=4)
        current_curve_C.fix_in_frame()
        tip_I_C = phasor_axes.coords_to_point(I_0_val * np.cos(PI/2), I_0_val * np.sin(PI/2))
        phasor_I_C = Arrow(phasor_origin, tip_I_C, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2, color=RED_A).set_color(RED_A)
        phasor_I_C.fix_in_frame()
        self.play(ShowCreation(current_curve_C), run_time=1.5)  # ⏱️ t = 5:22.00
        # self.wait(0.5)
        eq_C_sin = Tex(r"\sin(\omega t + 90^\circ)", font_size=32, color=WHITE)
        eq_C_sin.next_to(it_standalone, RIGHT, buff=0.2)
        eq_C_sin.fix_in_frame()
        self.play(FadeIn(eq_C_sin), run_time=1)  # ⏱️ t = 5:23.50
        self.wait(3.5)  # ⏱️ t = 5:24.50
        self.play(GrowArrow(phasor_I_C), run_time=1.5)  # ⏱️ t = 5:28.00
        self.wait(4)  # ⏱️ t = 5:29.50

        z_C_j = Tex(r"-j \frac{1}{\omega C}", font_size=36, color=WHITE)
        z_C_j.next_to(z_eq_above, RIGHT, buff=0.2)
        z_C_j.fix_in_frame()
        z_C_minusj = Tex(r"-j", font_size=36, color=WHITE)
        z_C_minusj.next_to(z_eq_above, RIGHT, buff=0.2)
        z_C_minusj.fix_in_frame()
        self.play(DrawBorderThenFill(z_C_minusj), run_time=1.5)  # ⏱️ t = 5:33.50
        self.wait(9.5)  # ⏱️ t = 5:35.00
        scale_up = 1.4
        current_curve_C_big = axes_vi.get_graph(lambda t: I_0_val * scale_up * np.sin(t + PI/2), x_range=[0, 2*PI], color=YELLOW, stroke_width=5)
        current_curve_C_big.fix_in_frame()
        tip_I_C_big = phasor_axes.coords_to_point(I_0_val * scale_up * np.cos(PI/2), I_0_val * scale_up * np.sin(PI/2))
        phasor_I_C_big = Arrow(phasor_origin, tip_I_C_big, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2, color=YELLOW)
        phasor_I_C_big.fix_in_frame()
        self.play(Transform(current_curve_C, current_curve_C_big), Transform(phasor_I_C, phasor_I_C_big), run_time=1.5)  # ⏱️ t = 5:44.50
        current_curve_C_back = axes_vi.get_graph(lambda t: I_0_val * np.sin(t + PI/2), x_range=[0, 2*PI], color=RED_A, stroke_width=4)
        current_curve_C_back.fix_in_frame()
        phasor_I_C_back = Arrow(phasor_origin, tip_I_C, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2, color=RED_A).set_color(RED_A)
        phasor_I_C_back.fix_in_frame()
        self.wait(4.5)  # ⏱️ t = 5:46.00
        eq_C_C = Tex(r"C \sin(\omega t + 90^\circ)", font_size=32, color=WHITE)
        eq_C_C.next_to(it_standalone, RIGHT, buff=0.2)
        eq_C_C.fix_in_frame()
        self.play(Transform(eq_C_sin, eq_C_C), run_time=1)  # ⏱️ t = 5:50.50
        self.wait(0.5)  # ⏱️ t = 5:51.50
        self.play(Transform(current_curve_C, current_curve_C_back), Transform(phasor_I_C, phasor_I_C_back), run_time=1.5)  # ⏱️ t = 5:52.00
        self.wait(1.5)  # ⏱️ t = 5:53.50

        z_C_frac = Tex(r"-j \frac{1}{C}", font_size=36, color=WHITE)
        z_C_frac.next_to(z_eq_above, RIGHT, buff=0.2)
        z_C_frac.fix_in_frame()
        # self.wait(1)
        self.play(Transform(z_C_minusj, z_C_frac), run_time=1)  # ⏱️ t = 5:55.00
        self.wait(4.5)  # ⏱️ t = 5:56.00
        omega_double_curve_V = axes_vi.get_graph(lambda t: np.sin(2 * t), x_range=[0, 2*PI], color=TEAL, stroke_width=4)
        omega_double_curve_V.fix_in_frame()
        omega_double_curve_I = axes_vi.get_graph(lambda t: I_0_val * 2 * np.sin(2*t + PI/2), x_range=[0, 2*PI], color=RED_A, stroke_width=4)
        omega_double_curve_I.fix_in_frame()
        tip_I_C_2w = phasor_axes.coords_to_point(I_0_val * 2 * np.cos(PI/2), I_0_val * 2 * np.sin(PI/2))
        phasor_I_C_2w = Arrow(phasor_origin, tip_I_C_2w, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2, color=RED_A).set_color(RED_A)
        phasor_I_C_2w.fix_in_frame()
        self.play(
            Transform(voltage_curve_vi, omega_double_curve_V),
            Transform(current_curve_C, omega_double_curve_I),
            Transform(phasor_I_C, phasor_I_C_2w),
            run_time=1.5
        )  # ⏱️ t = 6:00.50
        self.wait(5)  # ⏱️ t = 6:02.00
        voltage_curve_vi_restore = axes_vi.get_graph(lambda t: np.sin(t), x_range=[0, 2*PI], color=TEAL, stroke_width=4)
        voltage_curve_vi_restore.fix_in_frame()
        current_curve_C_restore = axes_vi.get_graph(lambda t: I_0_val * np.sin(t + PI/2), x_range=[0, 2*PI], color=RED_A, stroke_width=4)
        current_curve_C_restore.fix_in_frame()
        phasor_I_C_restore = Arrow(phasor_origin, tip_I_C, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2, color=RED_A).set_color(RED_A)
        phasor_I_C_restore.fix_in_frame()

        # self.wait(1)
        voltage_curve_vi.fix_in_frame()
        current_curve_C.fix_in_frame()
        eq_C_omega_front = Tex(r"\omega C \sin(\omega t + 90^\circ)", font_size=32, color=WHITE)
        eq_C_omega_front.next_to(it_standalone, RIGHT, buff=0.2)
        eq_C_omega_front.fix_in_frame()
        z_C_full = Tex(r"-j \frac{1}{\omega C}", font_size=36, color=WHITE)
        z_C_full.next_to(z_eq_above, RIGHT, buff=0.2)
        z_C_full.fix_in_frame()
        self.play(Transform(eq_C_sin, eq_C_omega_front),Transform(z_C_minusj, z_C_full), run_time=1.5)  # ⏱️ t = 6:07.00
        self.wait(1.5)  # ⏱️ t = 6:08.50
        self.play(
            Transform(voltage_curve_vi, voltage_curve_vi_restore),
            Transform(current_curve_C, current_curve_C_restore),
            Transform(phasor_I_C, phasor_I_C_restore),
            run_time=1.0
        )  # ⏱️ t = 6:10.00
        self.wait(1.5)  # ⏱️ t = 6:11.00
        self.play(FlashAround(z_C_minusj, color=YELLOW, buff=0.08, run_time=1))  # ⏱️ t = 6:12.50
        self.wait(6.5)  # ⏱️ t = 6:13.50

        # --- 34. Fade out current eq, current curve, current phasor, impedance eq; circuit -> inductor (Impedance3 start style) ---
        self.play(
            FadeOut(eq_C_sin), FadeOut(current_curve_C), FadeOut(phasor_I_C), FadeOut(z_C_minusj),
            run_time=1
        )  # ⏱️ t = 6:20.00
        ind_gap_ckt = 0.8
        ind_r_ckt = ind_gap_ckt / 6
        bottom_center_ckt = (ckt_wx_left + ckt_wx_right) / 2
        wire_bottom_left_ckt = Line(np.array([ckt_wx_left, ckt_wy_bottom, 0]), np.array([bottom_center_ckt - ind_gap_ckt/2, ckt_wy_bottom, 0]), stroke_color=WHITE, stroke_width=4)
        wire_bottom_left_ckt.fix_in_frame()
        wire_bottom_right_ckt = Line(np.array([bottom_center_ckt + ind_gap_ckt/2, ckt_wy_bottom, 0]), np.array([ckt_wx_right, ckt_wy_bottom, 0]), stroke_color=WHITE, stroke_width=4)
        wire_bottom_right_ckt.fix_in_frame()
        arc_cents = [
            np.array([bottom_center_ckt - ind_gap_ckt/3, ckt_wy_bottom, 0]),
            np.array([bottom_center_ckt, ckt_wy_bottom, 0]),
            np.array([bottom_center_ckt + ind_gap_ckt/3, ckt_wy_bottom, 0]),
        ]
        ind_arcs_ckt = VGroup(*[Arc(start_angle=PI, angle=PI, radius=ind_r_ckt, n_components=12, arc_center=ac).set_stroke(WHITE, width=3) for ac in arc_cents])
        ind_arcs_ckt.fix_in_frame()
        # Replace split right vertical (capacitor gap) with one continuous wire
        wire_right_full_ckt = Line(np.array([ckt_wx_right, ckt_wy_bottom, 0]), np.array([ckt_wx_right, ckt_wy_top, 0]), stroke_color=WHITE, stroke_width=4)
        wire_right_full_ckt.fix_in_frame()
        self.play(
            FadeOut(res_symbol_ckt),
            FadeOut(wire_rb_ckt),
            FadeOut(wire_rt_ckt),
            FadeIn(wire_right_full_ckt),
            FadeOut(wire_hb_ckt),
            FadeIn(wire_bottom_left_ckt),
            FadeIn(wire_bottom_right_ckt),
            FadeIn(ind_arcs_ckt),
            run_time=1.5
        )  # ⏱️ t = 6:21.00
        self.wait(3.5)  # ⏱️ t = 6:22.50
        current_curve_L = axes_vi.get_graph(lambda t: I_0_val * np.sin(t - PI/2), x_range=[0, 2*PI], color=RED_A, stroke_width=4)
        current_curve_L.fix_in_frame()
        tip_I_L = phasor_axes.coords_to_point(I_0_val * np.cos(-PI/2), I_0_val * np.sin(-PI/2))
        phasor_I_L = Arrow(phasor_origin, tip_I_L, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2, color=RED_A).set_color(RED_A)
        phasor_I_L.fix_in_frame()
        self.play(ShowCreation(current_curve_L), run_time=1.5)  # ⏱️ t = 6:26.00

        self.wait(0.5)  # ⏱️ t = 6:27.50
        eq_L_sin = Tex(r"\sin(\omega t - 90^\circ)", font_size=32, color=WHITE)
        eq_L_sin.next_to(it_standalone, RIGHT, buff=0.2)
        eq_L_sin.fix_in_frame()
        self.play(FadeIn(eq_L_sin), run_time=1)  # ⏱️ t = 6:28.00
        self.wait(1)  # ⏱️ t = 6:29.00
        self.play(GrowArrow(phasor_I_L), run_time=1.5)  # ⏱️ t = 6:30.00
        self.wait(1)  # ⏱️ t = 6:31.50
        z_L_j = Tex(r"j \omega L", font_size=36, color=WHITE)
        z_L_j.next_to(z_eq_above, RIGHT, buff=0.2)
        z_L_j.fix_in_frame()
        z_L_j_only = Tex(r"j", font_size=36, color=WHITE)
        z_L_j_only.next_to(z_eq_above, RIGHT, buff=0.2)
        z_L_j_only.fix_in_frame()
        self.play(DrawBorderThenFill(z_L_j_only), run_time=1)  # ⏱️ t = 6:32.50
        self.wait(5.5)  # ⏱️ t = 6:33.50
        L_var_curve_hi = axes_vi.get_graph(lambda t: I_0_val * 0.6 * np.sin(t - PI/2), x_range=[0, 2*PI], color=YELLOW, stroke_width=5)
        L_var_curve_hi.fix_in_frame()
        tip_I_L_short = phasor_axes.coords_to_point(I_0_val * 0.6 * np.cos(-PI/2), I_0_val * 0.6 * np.sin(-PI/2))
        phasor_I_L_short = Arrow(phasor_origin, tip_I_L_short, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2, color=YELLOW)
        phasor_I_L_short.fix_in_frame()
        current_curve_L_orig = axes_vi.get_graph(lambda t: I_0_val * np.sin(t - PI/2), x_range=[0, 2*PI], color=RED_A, stroke_width=4)
        current_curve_L_orig.fix_in_frame()
        phasor_I_L_orig = Arrow(phasor_origin, tip_I_L, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2, color=RED_A).set_color(RED_A)
        phasor_I_L_orig.fix_in_frame()
        self.play(Transform(current_curve_L, L_var_curve_hi), Transform(phasor_I_L, phasor_I_L_short), run_time=1.5)  # ⏱️ t = 6:39.00
        eq_L_one_over_L = Tex(r"\frac{1}{L} \sin(\omega t - 90^\circ)", font_size=32, color=WHITE)
        eq_L_one_over_L.next_to(it_standalone, RIGHT, buff=0.2)
        eq_L_one_over_L.fix_in_frame()
        self.wait(4)  # ⏱️ t = 6:40.50
        self.play(Transform(eq_L_sin, eq_L_one_over_L), run_time=1)  # ⏱️ t = 6:44.50
        z_L_jL = Tex(r"j L", font_size=36, color=WHITE)
        z_L_jL.next_to(z_eq_above, RIGHT, buff=0.2)
        z_L_jL.fix_in_frame()
        self.wait(1.5)  # ⏱️ t = 6:45.50
        self.play(Transform(current_curve_L, current_curve_L_orig), Transform(phasor_I_L, phasor_I_L_orig), run_time=1)  # ⏱️ t = 6:47.00
        self.wait(1)  # ⏱️ t = 6:48.00

        self.play(Transform(z_L_j_only, z_L_jL), run_time=1)  # ⏱️ t = 6:49.00
        self.wait(3)  # ⏱️ t = 6:50.00
        omega_double_V_L = axes_vi.get_graph(lambda t: np.sin(2*t), x_range=[0, 2*PI], color=TEAL, stroke_width=4)
        omega_double_V_L.fix_in_frame()
        omega_double_I_L = axes_vi.get_graph(lambda t: I_0_val * 0.5 * np.sin(2*t - PI/2), x_range=[0, 2*PI], color=RED_A, stroke_width=4)
        omega_double_I_L.fix_in_frame()
        tip_I_L_2w = phasor_axes.coords_to_point(I_0_val * 0.5 * np.cos(-PI/2), I_0_val * 0.5 * np.sin(-PI/2))
        phasor_I_L_2w = Arrow(phasor_origin, tip_I_L_2w, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2, color=RED_A).set_color(RED_A)
        phasor_I_L_2w.fix_in_frame()
        self.play(
            Transform(voltage_curve_vi, omega_double_V_L),
            Transform(current_curve_L, omega_double_I_L),
            Transform(phasor_I_L, phasor_I_L_2w),
            run_time=1.0
        )  # ⏱️ t = 6:53.00
        voltage_curve_vi_restore_L = axes_vi.get_graph(lambda t: np.sin(t), x_range=[0, 2*PI], color=TEAL, stroke_width=4)
        voltage_curve_vi_restore_L.fix_in_frame()
        current_curve_L_restore = axes_vi.get_graph(lambda t: I_0_val * np.sin(t - PI/2), x_range=[0, 2*PI], color=RED_A, stroke_width=4)
        current_curve_L_restore.fix_in_frame()
        phasor_I_L_restore = Arrow(phasor_origin, tip_I_L, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2, color=RED_A).set_color(RED_A)
        phasor_I_L_restore.fix_in_frame()
        self.wait(1)  # ⏱️ t = 6:54.00
        voltage_curve_vi.fix_in_frame()
        current_curve_L.fix_in_frame()
        eq_L_with_omega = Tex(r"\frac{1}{\omega L} \sin(\omega t - 90^\circ)", font_size=32, color=WHITE)
        eq_L_with_omega.next_to(it_standalone, RIGHT, buff=0.2)
        eq_L_with_omega.fix_in_frame()
        self.play(Transform(eq_L_sin, eq_L_with_omega), run_time=1)  # ⏱️ t = 6:55.00
        z_L_full = Tex(r"j \omega L", font_size=36, color=WHITE)
        z_L_full.next_to(z_eq_above, RIGHT, buff=0.2)
        z_L_full.fix_in_frame()
        self.wait(2)  # ⏱️ t = 6:56.00
        self.play(
            Transform(voltage_curve_vi, voltage_curve_vi_restore_L),
            Transform(current_curve_L, current_curve_L_restore),
            Transform(phasor_I_L, phasor_I_L_restore),
            run_time=1.0
        )  # ⏱️ t = 6:58.00
        self.wait(1)  # ⏱️ t = 6:59.00
        self.play(Transform(z_L_j_only, z_L_full), run_time=1)  # ⏱️ t = 7:00.00
        self.wait(3.0)  # ⏱️ t = 7:01.00
        self.play(FlashAround(z_L_j_only, color=YELLOW, buff=0.08, run_time=1))  # ⏱️ t = 7:04.00
        self.wait(1.5)  # ⏱️ t = 7:05.00

        # --- 35. Fade out everything except Z = j omega L; transform to Z_L = j omega L; three-column layout ---
        to_fade = Group(
            wire_t_ckt, wire_b_ckt, wire_bottom_left_ckt, wire_bottom_right_ckt, ind_arcs_ckt, ac_source_ckt,
            axes_vi, t_label_vi, vi_label_vi, voltage_curve_vi, current_curve_L,
            phasor_axes, phasor_re_label, phasor_im_label, phasor_V, phasor_I_L, it_standalone, eq_L_sin, vt_standalone, eq_v0, wire_right_full_ckt, wire_ht_ckt
        )
        self.play(FadeOut(to_fade), run_time=1.0)  # ⏱️ t = 7:06.50
        z_L_eq_full = Tex(r"Z_L = j \omega L", font_size=40, color=WHITE, t2c={"Z": GOLD}).move_to(z_eq_above.get_center())
        z_L_eq_full.fix_in_frame()
        self.play(
            ReplacementTransform(VGroup(z_eq_above, z_L_j_only), z_L_eq_full),
            run_time=1
        )  # ⏱️ t = 7:07.50
        # self.wait(0.3)

        # Three columns: left (-4 to -1.5), center (-1.5 to 1.5), right (1.5 to 4) in x; dividers at x = ±1.5
        div_left_x = -2.5
        div_right_x = 2.5
        col_center_x = [-5.0, 0, 5.0]
        col_top_y = 2.5
        line_vert_left = Line(np.array([div_left_x, -4, 0]), np.array([div_left_x, 4, 0]), stroke_color=WHITE, stroke_width=2)
        line_vert_right = Line(np.array([div_right_x, -4, 0]), np.array([div_right_x, 4, 0]), stroke_color=WHITE, stroke_width=2)
        line_vert_left.fix_in_frame()
        line_vert_right.fix_in_frame()
        # self.play(, run_time=1)

        # Target position for Z_L: upper half of third (right) column
        z_L_target = np.array([col_center_x[2], col_top_y - 0.5, 0])
        z_C_col = Tex(r"Z_C = -j \frac{1}{\omega C}", font_size=36, color=WHITE, t2c={"Z": GOLD})
        z_C_col.move_to(np.array([col_center_x[1], col_top_y - 0.5, 0]))
        z_C_col.fix_in_frame()
        z_R_col = Tex(r"Z_R = R", font_size=40, color=WHITE, t2c={"Z": GOLD, "R": PURPLE_A})
        z_R_col[1].set_color(WHITE)
        z_R_col.move_to(np.array([col_center_x[0], col_top_y - 0.5, 0]))
        z_R_col.fix_in_frame()
        z_L_eq_full.generate_target()
        z_L_eq_full.target.move_to(z_L_target)
        self.play(ShowCreation(line_vert_left), ShowCreation(line_vert_right),
            MoveToTarget(z_L_eq_full),
            FadeIn(z_C_col),
            FadeIn(z_R_col),
            run_time=1.0
        )  # ⏱️ t = 7:08.50
        # self.wait(1)

        # Headings: Resistor, Capacitor, Inductor at top of each column (left to right)
        head_R = TexText("Resistor", font_size=46, color=WHITE)
        head_R.move_to(np.array([col_center_x[0], col_top_y + 0.55, 0]))
        head_R.fix_in_frame()
        head_C = TexText("Capacitor", font_size=46, color=WHITE)
        head_C.move_to(np.array([col_center_x[1], col_top_y + 0.55, 0]))
        head_C.fix_in_frame()
        head_L = TexText("Inductor", font_size=46, color=WHITE)
        head_L.move_to(np.array([col_center_x[2], col_top_y + 0.55, 0]))
        head_L.fix_in_frame()
        self.play(DrawBorderThenFill(head_R),DrawBorderThenFill(head_C),DrawBorderThenFill(head_L), run_time=1)  # ⏱️ t = 7:09.50
        self.wait(2.5)  # ⏱️ t = 7:10.50

        # In all three columns, below Z_ = ... : V = V_0 e^{j omega t}
        v_phasor = Tex(r"V = V_0 e^{j\omega t}", font_size=36, color=TEAL, t2c={"V": TEAL, "V_0": TEAL})
        v_phasor_left = v_phasor.copy().move_to(np.array([col_center_x[0], col_top_y - 1.3, 0]))
        v_phasor_center = v_phasor.copy().move_to(np.array([col_center_x[1], col_top_y - 1.3, 0]))
        v_phasor_right = v_phasor.copy().move_to(np.array([col_center_x[2], col_top_y - 1.3, 0]))
        for m in [v_phasor_left, v_phasor_center, v_phasor_right]:
            m.fix_in_frame()
        self.play(FadeIn(v_phasor_left), FadeIn(v_phasor_center), FadeIn(v_phasor_right), run_time=1)  # ⏱️ t = 7:13.00
        self.wait(1)  # ⏱️ t = 7:14.00

        # Column equations below V: left I(t)=V(t)/R, center I(t)=C dV(t)/dt, right V(t)=L dI(t)/dt
        eq_R_col = Tex(r"I(t) = \frac{V(t)}{R}", font_size=36, color=WHITE, t2c={"V": TEAL,"R": PURPLE_A,"I": RED_A})
        eq_R_col.move_to(np.array([col_center_x[0], col_top_y - 2.1, 0]))
        eq_R_col.fix_in_frame()
        eq_C_col = Tex(r"I(t) = C \frac{dV(t)}{dt}", font_size=36, color=WHITE,t2c={"V": TEAL,"I": RED_A})
        eq_C_col.move_to(np.array([col_center_x[1], col_top_y - 2.1, 0]))
        eq_C_col.fix_in_frame()
        eq_L_VL = Tex(r"V(t) = L \frac{dI(t)}{dt}", font_size=36, color=WHITE,t2c={"V": TEAL,"I": RED_A})
        eq_L_VL.move_to(np.array([col_center_x[2], col_top_y - 2.1, 0]))
        eq_L_VL.fix_in_frame()
        self.wait(4)  # ⏱️ t = 7:15.00
        self.play(FadeIn(eq_R_col), run_time=1)  # ⏱️ t = 7:19.00
        self.wait(2.5)  # ⏱️ t = 7:20.00
        self.play(FadeIn(eq_C_col), run_time=1)  # ⏱️ t = 7:22.50
        self.wait(2.5)  # ⏱️ t = 7:23.50
        self.play(FadeIn(eq_L_VL), run_time=1)  # ⏱️ t = 7:26.00
        self.wait(3)  # ⏱️ t = 7:27.00

        # Replace right column: V(t) = L dI(t)/dt -> I(t) = (1/L) int V(t) dt
        eq_L_int = Tex(r"I(t) = \frac{1}{L} \int V(t)\, dt", font_size=36, color=WHITE,t2c={"V": TEAL,"I": RED_A})
        eq_L_int.move_to(eq_L_VL.get_center())
        eq_L_int.fix_in_frame()
        self.play(ReplacementTransform(eq_L_VL, eq_L_int), run_time=1.5)  # ⏱️ t = 7:30.00
        self.wait(6.5)  # ⏱️ t = 7:31.50

        # Below each column equation: current as used earlier in the scene
        # Left: I(t) = V_0/R sin(omega t); Center: I(t) = omega C sin(omega t + 90°); Right: I(t) = (1/(omega L)) sin(omega t - 90°)
        i_R_sin = Tex(r"I(t) = \frac{V_0}{R} e^{j\omega t}", font_size=36, color=WHITE, t2c={"V_0": TEAL, "R": PURPLE_A,"I": RED_A})
        i_R_sin.next_to(eq_R_col, DOWN, buff=0.3)
        i_R_sin.fix_in_frame()
        i_C_sin = Tex(r"I(t) = j\omega C V_0 e^{j\omega t}", font_size=36, color=WHITE,t2c={"V_0": TEAL, "R": PURPLE_A,"I": RED_A})
        i_C_sin.next_to(eq_C_col, DOWN, buff=0.5)
        i_C_sin.fix_in_frame()
        i_L_sin = Tex(r"I(t) = \frac{1}{j \omega L} V_0 e^{j\omega t}", font_size=36, color=WHITE,t2c={"V_0": TEAL, "R": PURPLE_A,"I": RED_A})
        i_L_sin.next_to(eq_L_int, DOWN, buff=0.25)
        i_L_sin.fix_in_frame()
        self.play(FadeIn(i_R_sin), FadeIn(i_C_sin), FadeIn(i_L_sin), run_time=1.0)  # ⏱️ t = 7:38.00
        self.wait(4.5)  # ⏱️ t = 7:39.00

        # Below each: V(t)/I(t) = (impedance for this circuit)
        v_over_i_R = Tex(r"\frac{V(t)}{I(t)} = R", font_size=36, color=WHITE, t2c={"V": TEAL, "R": PURPLE_A,"I": RED_A})
        v_over_i_R.next_to(i_R_sin, DOWN, buff=0.6)
        v_over_i_R.fix_in_frame()
        v_over_i_C = Tex(r"\frac{V(t)}{I(t)} = -j \frac{1}{\omega C}", font_size=36, color=WHITE,t2c={"V": TEAL, "R": PURPLE_A,"I": RED_A})
        v_over_i_C.next_to(i_C_sin, DOWN, buff=0.75)
        v_over_i_C.fix_in_frame()
        v_over_i_L = Tex(r"\frac{V(t)}{I(t)} = j \omega L", font_size=36, color=WHITE,t2c={"V": TEAL, "R": PURPLE_A,"I": RED_A})
        v_over_i_L.next_to(i_L_sin, DOWN, buff=0.6)
        v_over_i_L.fix_in_frame()
        self.play(FadeIn(v_over_i_R), FadeIn(v_over_i_C), FadeIn(v_over_i_L), run_time=1.5)  # ⏱️ t = 7:43.50
        self.wait(2)  # ⏱️ t = 7:45.00

        # --- 36. FlashAround the three impedance equations; fade out bottom/current/voltage/column lines ---
        self.play(
            FlashAround(z_R_col, color=YELLOW, buff=0.08, run_time=1.5),
            FlashAround(z_C_col, color=YELLOW, buff=0.08, run_time=1.5),
            FlashAround(z_L_eq_full, color=YELLOW, buff=0.08, run_time=1.5),
        )  # ⏱️ t = 7:47.00
        # self.wait(0.5)
        to_fade_cols = Group(
            v_over_i_R, v_over_i_C, v_over_i_L,
            i_R_sin, i_C_sin, i_L_sin,
            v_phasor_left, v_phasor_center, v_phasor_right,
            eq_R_col, eq_C_col, eq_L_int,
            line_vert_left, line_vert_right,
        )
        self.play(FadeOut(to_fade_cols), run_time=1.5)  # ⏱️ t = 7:48.50
        self.wait(6)  # ⏱️ t = 7:50.00

        # Two parentheses } rotated -90° below omega L and 1/(omega C) parts; fade in X_L and X_C
        # z_R_col at left, z_C_col center, z_L_eq_full right. We need braces under center (under -j 1/(omega C)) and right (under j omega L)
        brace_center_y = z_C_col.get_center()[1] - 0.7
        brace_right_y = z_L_eq_full.get_center()[1] - 0.5
        brace_left_rotated = Tex(r"\}", font_size=50)
        brace_left_rotated.rotate(-90 * DEGREES)
        brace_left_rotated.move_to(np.array([col_center_x[1], brace_center_y, 0])).shift(0.7*RIGHT+0.1*UP)
        brace_left_rotated.fix_in_frame()
        brace_right_rotated = Tex(r"\}", font_size=50)
        brace_right_rotated.rotate(-90 * DEGREES)
        brace_right_rotated.move_to(np.array([col_center_x[2], brace_right_y, 0])).shift(0.6*RIGHT+0.1*DOWN)
        brace_right_rotated.fix_in_frame()
        self.play(ShowCreation(brace_left_rotated), ShowCreation(brace_right_rotated), run_time=1)  # ⏱️ t = 7:56.00
        x_C_label = Tex(r"X_C", font_size=36, color=WHITE, t2c={"X": BLUE_B})
        x_C_label.next_to(brace_left_rotated, DOWN, buff=0.15)
        x_C_label.fix_in_frame()
        x_L_label = Tex(r"X_L", font_size=36, color=WHITE, t2c={"X": BLUE_B})
        x_L_label.next_to(brace_right_rotated, DOWN, buff=0.15)
        x_L_label.fix_in_frame()
        self.play(DrawBorderThenFill(x_C_label), DrawBorderThenFill(x_L_label), run_time=1)  # ⏱️ t = 7:57.00
        reactance_text_new = Tex(r"\text{Reactance}", font_size=38, color=WHITE)
        reactance_text_new.move_to(np.array([3.25, brace_center_y - 0.5, 0]))
        reactance_text_new.fix_in_frame()
        rect_reactance_new = SurroundingRectangle(reactance_text_new, color=BLUE_B, stroke_width=3, buff=0.12)
        rect_reactance_new.fix_in_frame()
        self.play(FadeIn(reactance_text_new), ShowCreation(rect_reactance_new), run_time=1)  # ⏱️ t = 7:58.00
        self.wait(5)  # ⏱️ t = 7:59.00
        self.play(FadeOut(reactance_text_new), FadeOut(rect_reactance_new), run_time=1)  # ⏱️ t = 8:04.00
        self.wait(0.5)  # ⏱️ t = 8:05.00
        v_eq_x_R = Tex(r"V(t) = I(t) Z_R", font_size=36, color=WHITE, t2c={"Z":GOLD,"V": TEAL, "R": PURPLE_A,"I": RED_A,"R": PURPLE_A,"X": BLUE_B})
        v_eq_x_R.next_to(z_R_col, DOWN, buff=1.6)
        v_eq_x_R.fix_in_frame()
        v_eq_x_C = Tex(r"V(t) = I(t) Z_C", font_size=36, color=WHITE, t2c={"Z":GOLD,"V": TEAL, "R": PURPLE_A,"I": RED_A,"R": PURPLE_A,"X": BLUE_B})
        v_eq_x_C.next_to(head_C, DOWN, buff=2.65)
        v_eq_x_C.fix_in_frame()
        v_eq_x_L = Tex(r"V(t) = I(t) Z_L", font_size=36, color=WHITE, t2c={"Z":GOLD,"V": TEAL, "R": PURPLE_A,"I": RED_A,"R": PURPLE_A,"X": BLUE_B})
        v_eq_x_L.next_to(head_L, DOWN, buff=2.7)
        v_eq_x_L.fix_in_frame()
        self.play(FadeIn(v_eq_x_R), FadeIn(v_eq_x_C), FadeIn(v_eq_x_L), run_time=1)  # ⏱️ t = 8:05.50
        self.wait(3)  # ⏱️ t = 8:06.50
        self.play(FlashAround(z_R_col[3], color=YELLOW, buff=0.06, run_time=1))  # ⏱️ t = 8:09.50
        self.wait(2)  # ⏱️ t = 8:10.50
        self.play(
            FlashAround(x_C_label, color=YELLOW, buff=0.08, run_time=1),
            FlashAround(x_L_label, color=YELLOW, buff=0.08, run_time=1),
        )  # ⏱️ t = 8:12.50
        self.wait(3.0)  # ⏱️ t = 8:13.50

        # Large text centre: Z = R + j X
        z_r_jx = Tex(r"Z = R + j X", font_size=56, color=WHITE, t2c={"Z": GOLD, "R": PURPLE_A, "X": BLUE_B})
        z_r_jx.move_to(np.array([0, -1, 0]))
        z_r_jx.fix_in_frame()
        self.play(DrawBorderThenFill(z_r_jx), run_time=1.5)  # ⏱️ t = 8:16.50
        self.wait(5)  # ⏱️ t = 8:18.00
        z_r_jx.generate_target()
        z_r_jx.target.shift(UP * 2.75)
        everything_else = VGroup(
            head_R, head_C, head_L, z_R_col, z_C_col, z_L_eq_full,
            brace_left_rotated, brace_right_rotated, x_C_label, x_L_label,
            v_eq_x_R, v_eq_x_C, v_eq_x_L,
        )
        self.play(FadeOut(everything_else),MoveToTarget(z_r_jx), run_time=1.5)  # ⏱️ t = 8:23.00
        # self.wait(0.5)

        # RLC circuit in lower half, identical to Phas1 (phasors1)
        circuit_center_rlc = np.array([0, -1.6, 0])
        wire_length_rlc = 5
        wire_spacing_rlc = 3.0
        wire_y_top_rlc = circuit_center_rlc[1] + wire_spacing_rlc / 2
        wire_y_bottom_rlc = circuit_center_rlc[1] - wire_spacing_rlc / 2
        wire_x_left_rlc = circuit_center_rlc[0] - wire_length_rlc / 2
        wire_x_right_rlc = circuit_center_rlc[0] + wire_length_rlc / 2
        ac_pos_rlc = np.array([wire_x_left_rlc, circuit_center_rlc[1], 0])
        resistor_pos_rlc = np.array([wire_x_right_rlc, circuit_center_rlc[1], 0])
        ac_radius_rlc = 0.4
        res_w_rlc = 0.4
        res_h_rlc = 0.8
        ac_circle_rlc = Circle(radius=ac_radius_rlc, stroke_color=WHITE, stroke_width=3, fill_opacity=0).move_to(ac_pos_rlc)
        wave_pts_rlc = []
        for i in range(50):
            t = i / 49
            wave_pts_rlc.append([(t - 0.5) * ac_radius_rlc * 1.6, 0.5 * ac_radius_rlc * np.sin(2 * PI * t), 0])
        ac_wave_rlc = VMobject().set_points_as_corners(wave_pts_rlc).set_stroke(color=TEAL, width=4).move_to(ac_pos_rlc)
        ac_source_rlc = VGroup(ac_circle_rlc, ac_wave_rlc)
        for m in ac_source_rlc:
            m.fix_in_frame()
        top_wire_rlc = Line(np.array([wire_x_left_rlc, wire_y_top_rlc, 0]), np.array([wire_x_right_rlc, wire_y_top_rlc, 0]), stroke_color=WHITE, stroke_width=3)
        bottom_wire_rlc = Line(np.array([wire_x_left_rlc, wire_y_bottom_rlc, 0]), np.array([wire_x_right_rlc, wire_y_bottom_rlc, 0]), stroke_color=WHITE, stroke_width=3)
        right_conn_top_rlc = Line(np.array([wire_x_right_rlc, wire_y_top_rlc, 0]), np.array([wire_x_right_rlc, resistor_pos_rlc[1] + res_h_rlc/2, 0]), stroke_color=WHITE, stroke_width=3)
        right_conn_bot_rlc = Line(np.array([wire_x_right_rlc, resistor_pos_rlc[1] - res_h_rlc/2, 0]), np.array([wire_x_right_rlc, wire_y_bottom_rlc, 0]), stroke_color=WHITE, stroke_width=3)
        left_conn_top_rlc = Line(np.array([wire_x_left_rlc, wire_y_top_rlc, 0]), np.array([wire_x_left_rlc, ac_pos_rlc[1] + ac_radius_rlc, 0]), stroke_color=WHITE, stroke_width=3)
        left_conn_bot_rlc = Line(np.array([wire_x_left_rlc, ac_pos_rlc[1] - ac_radius_rlc, 0]), np.array([wire_x_left_rlc, wire_y_bottom_rlc, 0]), stroke_color=WHITE, stroke_width=3)
        resistor_rlc = VGroup(
            Line(np.array([-res_w_rlc/2, -res_h_rlc/2, 0]), np.array([res_w_rlc/2, -res_h_rlc/2, 0]), stroke_color=WHITE, stroke_width=2),
            Line(np.array([-res_w_rlc/2, res_h_rlc/2, 0]), np.array([res_w_rlc/2, res_h_rlc/2, 0]), stroke_color=WHITE, stroke_width=2),
            Line(np.array([-res_w_rlc/2, -res_h_rlc/2, 0]), np.array([-res_w_rlc/2, res_h_rlc/2, 0]), stroke_color=WHITE, stroke_width=2),
            Line(np.array([res_w_rlc/2, -res_h_rlc/2, 0]), np.array([res_w_rlc/2, res_h_rlc/2, 0]), stroke_color=WHITE, stroke_width=2),
        )
        resistor_rlc.move_to(resistor_pos_rlc)
        cap_center_x_rlc = circuit_center_rlc[0]
        ind_center_x_rlc = circuit_center_rlc[0]
        cap_gap_rlc = 0.3
        ind_gap_rlc = 1
        plate_h_rlc = 0.5
        top_wire_left_rlc = Line(np.array([wire_x_left_rlc, wire_y_top_rlc, 0]), np.array([cap_center_x_rlc - cap_gap_rlc/2, wire_y_top_rlc, 0]), stroke_color=WHITE, stroke_width=3)
        top_wire_right_rlc = Line(np.array([cap_center_x_rlc + cap_gap_rlc/2, wire_y_top_rlc, 0]), np.array([wire_x_right_rlc, wire_y_top_rlc, 0]), stroke_color=WHITE, stroke_width=3)
        cap_line1_rlc = Line(np.array([cap_center_x_rlc - cap_gap_rlc/2, wire_y_top_rlc - plate_h_rlc/2, 0]), np.array([cap_center_x_rlc - cap_gap_rlc/2, wire_y_top_rlc + plate_h_rlc/2, 0]), stroke_color=WHITE, stroke_width=3)
        cap_line2_rlc = Line(np.array([cap_center_x_rlc + cap_gap_rlc/2, wire_y_top_rlc - plate_h_rlc/2, 0]), np.array([cap_center_x_rlc + cap_gap_rlc/2, wire_y_top_rlc + plate_h_rlc/2, 0]), stroke_color=WHITE, stroke_width=3)
        capacitor_rlc = VGroup(cap_line1_rlc, cap_line2_rlc)
        ind_r_rlc = ind_gap_rlc / 6
        bottom_wire_left_rlc = Line(np.array([wire_x_left_rlc, wire_y_bottom_rlc, 0]), np.array([ind_center_x_rlc - ind_gap_rlc/2, wire_y_bottom_rlc, 0]), stroke_color=WHITE, stroke_width=3)
        bottom_wire_right_rlc = Line(np.array([ind_center_x_rlc + ind_gap_rlc/2, wire_y_bottom_rlc, 0]), np.array([wire_x_right_rlc, wire_y_bottom_rlc, 0]), stroke_color=WHITE, stroke_width=3)
        arc_centers_rlc = [
            np.array([ind_center_x_rlc - ind_gap_rlc/2 + ind_r_rlc, wire_y_bottom_rlc, 0]),
            np.array([ind_center_x_rlc, wire_y_bottom_rlc, 0]),
            np.array([ind_center_x_rlc + ind_gap_rlc/2 - ind_r_rlc, wire_y_bottom_rlc, 0]),
        ]
        arcs_rlc = []
        for ac in arc_centers_rlc:
            arc = Arc(start_angle=0, angle=PI, radius=ind_r_rlc, n_components=12, arc_center=ac)
            arc.set_stroke(WHITE, width=3)
            arc.fix_in_frame()
            arcs_rlc.append(arc)
        inductor_rlc = VGroup(*arcs_rlc)
        for m in [top_wire_left_rlc, top_wire_right_rlc, cap_line1_rlc, cap_line2_rlc, bottom_wire_left_rlc, bottom_wire_right_rlc, right_conn_top_rlc, right_conn_bot_rlc, left_conn_top_rlc, left_conn_bot_rlc, resistor_rlc]:
            m.fix_in_frame()
        rlc_circuit = VGroup(ac_source_rlc, left_conn_top_rlc, left_conn_bot_rlc, top_wire_left_rlc, top_wire_right_rlc, capacitor_rlc, right_conn_top_rlc, right_conn_bot_rlc, resistor_rlc, bottom_wire_left_rlc, bottom_wire_right_rlc, inductor_rlc)
        self.play(DrawBorderThenFill(rlc_circuit), run_time=1.5)  # ⏱️ t = 8:24.50
        self.wait(1)  # ⏱️ t = 8:26.00

        # Labels R, X_L = omega L, X_C = 1/(omega C) next to resistor, inductor, capacitor
        label_R_rlc = Tex(r"R", font_size=32, color=WHITE, t2c={"R": PURPLE_A})
        label_R_rlc.next_to(resistor_rlc, RIGHT, buff=0.15)
        label_R_rlc.fix_in_frame()
        label_XL_rlc = Tex(r"X_L = \omega L", font_size=32, color=WHITE, t2c={"X": BLUE_B})
        label_XL_rlc.next_to(inductor_rlc, UP, buff=0.1)
        label_XL_rlc.fix_in_frame()
        label_XC_rlc = Tex(r"X_C = \frac{1}{\omega C}", font_size=32, color=WHITE, t2c={"X": BLUE_B})
        label_XC_rlc.next_to(capacitor_rlc, DOWN, buff=0.1)
        label_XC_rlc.fix_in_frame()
        self.play(FadeIn(label_R_rlc), FadeIn(label_XL_rlc), FadeIn(label_XC_rlc), run_time=1)  # ⏱️ t = 8:27.00

        self.wait(0.5)  # ⏱️ t = 8:28.00

        # Z = R + j(X_L - X_C) above circuit
        z_rlc_eq = Tex(r"Z = R + j(X_L - X_C)", font_size=42, color=WHITE, t2c={"Z": GOLD, "R": PURPLE_A, "X": BLUE_B, "X": BLUE_B})
        z_rlc_eq.next_to(rlc_circuit, UP, buff=0.4)
        z_rlc_eq.fix_in_frame()
        self.play(FadeIn(z_rlc_eq), run_time=1)  # ⏱️ t = 8:28.50
        self.wait(8.5)  # ⏱️ t = 8:29.50

        # Kirchhoff's laws: underlined heading, then V = V_R + V_L + V_C
        kirchhoff_heading = TexText("Kirchhoff's laws:", font_size=48, color=WHITE)
        kirchhoff_heading.move_to(np.array([wire_x_right_rlc + 2.4, wire_y_top_rlc + 1.4, 0]))
        kirchhoff_heading.fix_in_frame()
        kirchhoff_underline = Underline(kirchhoff_heading)
        
        kirchhoff_underline.fix_in_frame()
        v_kvl = Tex(r"V = V_R + V_L + V_C", font_size=40, color=WHITE,t2c={"V": TEAL})
        v_kvl.next_to(kirchhoff_heading, DOWN, buff=0.25)
        v_kvl.fix_in_frame()
        self.play(FadeIn(kirchhoff_heading), ShowCreation(kirchhoff_underline), run_time=1)  # ⏱️ t = 8:38.00
        self.play(FadeIn(v_kvl), run_time=1)  # ⏱️ t = 8:39.00
        self.wait(1)  # ⏱️ t = 8:40.00
        self.play(
            FadeOut(kirchhoff_heading),
            FadeOut(kirchhoff_underline),
            FadeOut(v_kvl),
            run_time=1
        )  # ⏱️ t = 8:41.00
        self.wait(1)  # ⏱️ t = 8:42.00

        # --- 37. Fade out Z = R+j(X_L-X_C), RLC circuit and labels; only Z = R + jX remains ---
        self.play(
            FadeOut(z_rlc_eq),
            FadeOut(rlc_circuit),
            FadeOut(label_R_rlc),
            FadeOut(label_XL_rlc),
            FadeOut(label_XC_rlc),
            run_time=1
        )  # ⏱️ t = 8:43.00
        self.wait(1)  # ⏱️ t = 8:44.00

        # Phasor diagram below Z = R + jX (same style as earlier in scene)
        phasor_diagram_y = z_r_jx.get_center()[1] - 2.8
        pd_width = 4
        pd_height = 4
        pd_center = np.array([0, phasor_diagram_y, 0])
        imp_phasor_axes = Axes(
            x_range=[-1.2, 1.2, 0.5],
            y_range=[-1.2, 1.2, 0.5],
            width=pd_width,
            height=pd_height,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        imp_phasor_axes.move_to(pd_center)
        imp_phasor_axes.fix_in_frame()
        imp_re_label = Tex(r"\text{Re}", font_size=32, color=WHITE).next_to(imp_phasor_axes.x_axis.get_end(), RIGHT, buff=0.08)
        imp_im_label = Tex(r"\text{Im}", font_size=32, color=WHITE).next_to(imp_phasor_axes.y_axis.get_end(), RIGHT, buff=0.08)
        imp_re_label.fix_in_frame()
        imp_im_label.fix_in_frame()
        self.play(
            DrawBorderThenFill(imp_phasor_axes),
            DrawBorderThenFill(imp_re_label),
            DrawBorderThenFill(imp_im_label),
            run_time=1
        )  # ⏱️ t = 8:45.00
        # self.wait(1)

        # Typical RLC: R=120, X_L - X_C = -88.5 -> Z magnitude ~149, phi = arctan(X/R) ~ -36.6°
        R_norm = 0.8
        X_over_R = -88.5 / 120.0
        X_norm = R_norm * X_over_R
        phi_rad = np.arctan2(X_norm, R_norm)
        pd_origin = imp_phasor_axes.coords_to_point(0, 0)
        tip_R_pd = imp_phasor_axes.coords_to_point(R_norm, 0)
        tip_Z_pd = imp_phasor_axes.coords_to_point(R_norm, X_norm)
        arrow_Z = Arrow(pd_origin, tip_Z_pd, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2, color=YELLOW).set_color(GOLD)
        arrow_Z.fix_in_frame()
        self.play(FlashAround(z_r_jx.get_part_by_tex("Z"), color=YELLOW, buff=0.06, run_time=1))  # ⏱️ t = 8:46.00
        # self.play(, run_time=1)
        label_Z_pd = Tex(r"Z", font_size=32, color=YELLOW).set_color(GOLD)
        label_Z_pd.next_to(arrow_Z, LEFT, buff=0.08).shift(0.5*RIGHT+0.2*DOWN)
        label_Z_pd.fix_in_frame()
        self.play(GrowArrow(arrow_Z),FadeIn(label_Z_pd), run_time=1)  # ⏱️ t = 8:47.00
        self.wait(0.5)  # ⏱️ t = 8:48.00

        self.play(FlashAround(z_r_jx.get_part_by_tex("R"), color=YELLOW, buff=0.06, run_time=1))  # ⏱️ t = 8:48.50
        arrow_R_pd = Arrow(pd_origin, tip_R_pd, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2, color=WHITE).set_color(PURPLE_A)
        arrow_R_pd.fix_in_frame()
        # self.play(, run_time=0.5)
        label_R_pd = Tex(r"R", font_size=32, color=WHITE).set_color(PURPLE_A)
        label_R_pd.next_to(arrow_R_pd, UP, buff=0.08)
        label_R_pd.fix_in_frame()
        self.play(GrowArrow(arrow_R_pd),FadeIn(label_R_pd), run_time=1)  # ⏱️ t = 8:49.50
        self.wait(0.5)  # ⏱️ t = 8:50.50

        self.play(FlashAround(z_r_jx.get_part_by_tex("X"), color=YELLOW, buff=0.06, run_time=1))  # ⏱️ t = 8:51.00
        arrow_X_pd = Arrow(tip_R_pd, tip_Z_pd, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2, color=TEAL).set_color(BLUE_B)
        arrow_X_pd.fix_in_frame()
        # self.play(, run_time=0.5)
        label_X_pd = Tex(r"X", font_size=32, color=TEAL).set_color(BLUE_B)
        label_X_pd.next_to(arrow_X_pd.get_center(), RIGHT, buff=0.08)
        label_X_pd.fix_in_frame()
        self.play(GrowArrow(arrow_X_pd),FadeIn(label_X_pd), run_time=1)  # ⏱️ t = 8:52.00
        self.wait(6.5)  # ⏱️ t = 8:53.00

        # Shift Z = R + jX up; below it Z = sqrt(R^2 + X^2) and phi = tan^-1(X/R); angle arc labelled phi
        z_r_jx.generate_target()
        z_r_jx.target.shift(UP * 1.2)
        self.play(MoveToTarget(z_r_jx), run_time=1)  # ⏱️ t = 8:59.50
        z_mag_eq = Tex(r"Z = \sqrt{R^2 + X^2}", font_size=36, color=WHITE, t2c={"Z": GOLD, "R": PURPLE_A, "X": BLUE_B})
        z_mag_eq.next_to(z_r_jx, DOWN, buff=0.35)
        z_mag_eq.fix_in_frame()
        phi_eq = Tex(r"\phi = \tan^{-1}\left(\frac{X}{R}\right)", font_size=36, color=WHITE,t2c={r"\phi":BLUE_B, "Z": GOLD, "R": PURPLE_A, "X": BLUE_B})
        phi_eq.next_to(z_mag_eq, DOWN, buff=0.3)
        phi_eq.fix_in_frame()
        arc_radius_phi = 0.4
        phi_arc = Arc(start_angle=0, angle=phi_rad, radius=arc_radius_phi, n_components=12, arc_center=pd_origin)
        phi_arc.set_stroke(YELLOW, width=2)
        phi_arc.fix_in_frame()
        phi_arc_label = Tex(r"\phi", font_size=32, color=YELLOW).set_color(BLUE_B)
        phi_arc_label.move_to(imp_phasor_axes.coords_to_point(arc_radius_phi * 0.7 * np.cos(phi_rad/2), arc_radius_phi * 0.7 * np.sin(phi_rad/2))).shift(0.1*RIGHT)
        phi_arc_label.fix_in_frame()
        self.play(FadeIn(z_mag_eq), FadeIn(phi_eq), FadeIn(phi_arc), FadeIn(phi_arc_label), run_time=1)  # ⏱️ t = 9:00.50
        self.wait(9.5)  # ⏱️ t = 9:01.50
        self.play(FadeOut(z_mag_eq), FadeOut(phi_eq), run_time=1)  # ⏱️ t = 9:11.00


        # Shift entire impedance phasor diagram left; fade in second phasor diagram (V and I)
        imp_phasor_group = VGroup(imp_phasor_axes, imp_re_label, imp_im_label, arrow_Z, arrow_R_pd, arrow_X_pd, label_Z_pd, label_R_pd, label_X_pd, phi_arc, phi_arc_label)
        imp_phasor_group.generate_target()
        imp_phasor_group.target.shift(LEFT * 2.8)
        self.play(MoveToTarget(imp_phasor_group), run_time=1)  # ⏱️ t = 9:12.00
        pd2_center = np.array([2.8, phasor_diagram_y, 0])
        vi_phasor_axes = Axes(
            x_range=[-1.2, 1.2, 0.5],
            y_range=[-1.2, 1.2, 0.5],
            width=pd_width,
            height=pd_height,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        vi_phasor_axes.move_to(pd2_center)
        vi_phasor_axes.fix_in_frame()
        vi_re_label = Tex(r"\text{Re}", font_size=32, color=WHITE).next_to(vi_phasor_axes.x_axis.get_end(), RIGHT, buff=0.08)
        vi_im_label = Tex(r"\text{Im}", font_size=32, color=WHITE).next_to(vi_phasor_axes.y_axis.get_end(), RIGHT, buff=0.08)
        vi_re_label.fix_in_frame()
        vi_im_label.fix_in_frame()
        self.play(
            DrawBorderThenFill(vi_phasor_axes),
            DrawBorderThenFill(vi_re_label),
            DrawBorderThenFill(vi_im_label),
            run_time=1
        )  # ⏱️ t = 9:13.00
        vi_origin = vi_phasor_axes.coords_to_point(0, 0)
        V_len = 1.0
        I_len = 0.75
        tip_V_vi = vi_phasor_axes.coords_to_point(V_len, 0)
        tip_I_vi = vi_phasor_axes.coords_to_point(I_len * np.cos(phi_rad), I_len * np.sin(phi_rad))
        arrow_V_vi = Arrow(vi_origin, tip_V_vi, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2, color=TEAL).set_color(TEAL)
        arrow_I_vi = Arrow(vi_origin, tip_I_vi, buff=0, stroke_width=2.5, max_tip_length_to_length_ratio=0.2, color=RED_A).set_color(RED_A)
        arrow_V_vi.fix_in_frame()
        arrow_I_vi.fix_in_frame()
        # self.play( run_time=1)
        label_V_vi = Tex(r"V", font_size=32, color=TEAL).next_to(arrow_V_vi, UP, buff=0.05).set_color(TEAL)
        label_I_vi = Tex(r"I", font_size=32, color=RED_A).next_to(arrow_I_vi, LEFT, buff=0.05).set_color(RED_A).shift(0.5*RIGHT+0.2*DOWN)
        label_V_vi.fix_in_frame()
        label_I_vi.fix_in_frame()
        self.play(GrowArrow(arrow_V_vi), GrowArrow(arrow_I_vi),FadeIn(label_V_vi), FadeIn(label_I_vi), run_time=1)  # ⏱️ t = 9:14.00
        phi_arc_vi_radius = 0.4
        phi_arc_vi = Arc(start_angle=0, angle=phi_rad, radius=phi_arc_vi_radius, n_components=12, arc_center=vi_origin)
        phi_arc_vi.set_stroke(YELLOW, width=2)
        phi_arc_vi.fix_in_frame()
        phi_label_vi = Tex(r"\phi", font_size=32, color=YELLOW).set_color(BLUE_B)
        phi_label_vi.move_to(vi_phasor_axes.coords_to_point(phi_arc_vi_radius * 0.8 * np.cos(phi_rad/2), phi_arc_vi_radius * 0.8 * np.sin(phi_rad/2))).shift(0.1*RIGHT)
        phi_label_vi.fix_in_frame()
        self.play(FadeIn(phi_arc_vi), FadeIn(phi_label_vi), run_time=1)  # ⏱️ t = 9:15.00
        self.wait(1.0)  # ⏱️ t = 9:16.00

        # Highlight three vectors in impedance diagram; fade out V,I phasor diagram
        self.play(
            FlashAround(VGroup(arrow_R_pd,arrow_X_pd,arrow_Z), color=WHITE, buff=0.05, run_time=2),
            # FlashAround(arrow_X_pd, color=TEAL, buff=0.05, run_time=2),
            # FlashAround(arrow_Z, color=YELLOW, buff=0.05, run_time=2),
        )  # ⏱️ t = 9:17.00
        self.wait(1)  # ⏱️ t = 9:19.00
        vi_phasor_diagram = VGroup(vi_phasor_axes, vi_re_label, vi_im_label, arrow_V_vi, arrow_I_vi, label_V_vi, label_I_vi, phi_arc_vi, phi_label_vi)
        self.play(FadeOut(vi_phasor_diagram), run_time=1)  # ⏱️ t = 9:20.00
        self.wait(1)  # ⏱️ t = 9:21.00

        # Summary: heading upper right, shift Z = R + jX below it; then bullet points and rects
        summary_heading = TexText("Summary", font_size=45, color=WHITE)
        summary_heading.move_to(np.array([3.5, 2.5, 0]))
        summary_heading.fix_in_frame()
        summary_underline = Underline(summary_heading)
        self.play(FadeIn(summary_heading),FadeIn(summary_underline), run_time=1)  # ⏱️ t = 9:22.00
        z_r_jx.generate_target()
        z_r_jx.target.next_to(summary_heading, DOWN, buff=0.4)
        self.play(MoveToTarget(z_r_jx), run_time=1)  # ⏱️ t = 9:23.00
        imp_Z_line = TexText(r"Impedance $Z$: Total opposition to current.", font_size=36, color=WHITE, t2c={"Z": GOLD})
        imp_Z_line.next_to(z_r_jx, DOWN, buff=0.4)
        imp_Z_line.fix_in_frame()
        self.play(FadeIn(imp_Z_line), run_time=1)  # ⏱️ t = 9:24.00
        rect_R_summary = SurroundingRectangle(z_r_jx.get_part_by_tex("R"), color=WHITE, stroke_width=2, buff=0.05)
        rect_R_summary.fix_in_frame()
        self.wait(2.5)  # ⏱️ t = 9:25.00
        self.play(FlashAround(z_r_jx[2]))  # ⏱️ t = 9:27.50
        # self.play(ShowCreation(rect_R_summary), run_time=0.4)
        res_R_line = TexText(r"Resistance $R$: Energy lost to heat.", font_size=36, color=WHITE, t2c={"R": PURPLE_A})
        res_R_line.next_to(imp_Z_line, DOWN, buff=0.3)
        res_R_line.fix_in_frame()
        res_R_line[0].set_color(WHITE)
        self.play(FadeIn(res_R_line), run_time=1)  # ⏱️ t = 9:28.50
        rect_X_summary = SurroundingRectangle(z_r_jx.get_part_by_tex("X"), color=TEAL, stroke_width=2, buff=0.05)
        rect_X_summary.fix_in_frame()
        # self.play(ShowCreation(rect_X_summary), run_time=0.4)
        self.wait(3)  # ⏱️ t = 9:29.50
        self.play(FlashAround(z_r_jx[5]))  # ⏱️ t = 9:32.50
        react_X_line = TexText(r"Reactance $X$: Energy flowing in and out of \\ electric and magnetic fields.", font_size=36, color=WHITE, t2c={"X": BLUE_B})
        react_X_line.next_to(res_R_line, DOWN, buff=0.25)
        react_X_line.fix_in_frame()
        self.play(FadeIn(react_X_line), run_time=1)  # ⏱️ t = 9:33.50
        self.wait(4)  # ⏱️ t = 9:34.50
        v_tilde_eq = Tex(r"Z = \frac{\tilde{V}}{\tilde{I}}", font_size=42, color=WHITE, t2c={"Z": GOLD, "V":TEAL,"I":RED_A})
        v_tilde_eq.next_to(react_X_line, DOWN, buff=0.2)
        v_tilde_eq.fix_in_frame()
        self.play(FadeIn(v_tilde_eq), run_time=1)  # ⏱️ t = 9:38.50
        self.wait(27)  # ⏱️ t = 9:39.50

        # Power text; then "Next lecture" with underline above Power
        power_text = TexText("Power", font_size=52, color=WHITE)
        power_text.next_to(v_tilde_eq,DOWN,buff=1)
        power_text.fix_in_frame()
        self.play(DrawBorderThenFill(power_text), run_time=1.5)  # ⏱️ t = 10:06.50
        self.wait(0.5)  # ⏱️ t = 10:08.00
        next_lecture = TexText("Next lecture", font_size=42, color=WHITE)
        next_lecture.next_to(power_text, UP, buff=0.3)
        next_lecture.fix_in_frame()
        next_lecture_underline = Underline(next_lecture)
        next_lecture_underline.fix_in_frame()
        self.play(FadeIn(next_lecture), ShowCreation(next_lecture_underline), run_time=1.5)  # ⏱️ t = 10:08.50
        self.wait(20)  # ⏱️ t = 10:10.00

        # Fade out everything on screen
        outro_group = Group(
            summary_heading, summary_underline, z_r_jx,
            imp_Z_line, res_R_line, react_X_line, v_tilde_eq,
            power_text, next_lecture, next_lecture_underline,
        )
        outro_group = list(self.mobjects)
        self.play(*(FadeOut(mob) for mob in outro_group), run_time=1.0)  # ⏱️ t = 10:30.00


class Impedance0(InteractiveScene):
    """Intro/overview: Z = R + jX, equations, then RLC circuit + 3D capacitor and inductor demos, then 'This lecture' points."""
    def construct(self):
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.0), 8.0)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_5_Impedance/audio/Impedance1.mp3')

        # --- 1. Large equation Z = R + j X upper centre ---
        z_eq_main = Tex(r"Z = R + j X", font_size=56, color=WHITE, t2c={"Z": GOLD, "R": PURPLE_A, "X": BLUE_B})
        z_eq_main.move_to(np.array([0, 0, 0]))
        z_eq_main.fix_in_frame()
        self.play(DrawBorderThenFill(z_eq_main), run_time=2)  # ⏱️ t = 0:00.00
        self.wait(5)  # ⏱️ t = 0:02.00

        # --- 2. |Z| = sqrt(R^2 + X^2) below ---
        z_mag_eq = Tex(r"|Z| = \sqrt{R^2 + X^2}", font_size=56, color=WHITE, t2c={"Z": GOLD, "R": PURPLE_A, "X": BLUE_B})
        z_mag_eq.next_to(z_eq_main, DOWN, buff=0.5)
        z_mag_eq.fix_in_frame()
        self.play(DrawBorderThenFill(z_mag_eq), run_time=2)  # ⏱️ t = 0:07.00
        self.wait(3.0)  # ⏱️ t = 0:09.00

        # --- 3. 'Impedance' with underline above first equation ---
        imp_title = TexText("Impedance", font_size=60, color=WHITE).set_color(GOLD)
        imp_title.next_to(z_eq_main, UP, buff=0.5)
        imp_title.fix_in_frame()
        imp_underline = Underline(imp_title)
        imp_underline.fix_in_frame()
        self.play(FadeIn(imp_title), FadeIn(imp_underline), run_time=2)  # ⏱️ t = 0:12.00
        self.wait(8.0)  # ⏱️ t = 0:14.00

        # --- 4. FlashAround R in each equation, then FlashAround j in first equation ---
        r_part1 = z_eq_main.get_part_by_tex("R")
        r_part2 = z_mag_eq.get_part_by_tex("R")
        self.play(FlashAround(r_part1, color=YELLOW, buff=0.06),FlashAround(r_part2, color=YELLOW, buff=0.06), run_time=1.5)  # ⏱️ t = 0:22.00
        j_part = z_eq_main.get_part_by_tex("j")
        self.wait(1)  # ⏱️ t = 0:23.50
        self.play(FlashAround(j_part, color=YELLOW, buff=0.06, run_time=1.5))  # ⏱️ t = 0:24.50
        self.wait(1)  # ⏱️ t = 0:26.00

        # --- 5. Shift all text left and up; fade in RLC circuit lower left ---
        text_group = VGroup(imp_title, imp_underline, z_eq_main, z_mag_eq)
        text_group.generate_target()
        text_group.target.shift(LEFT * 4 + UP * 1.75)
        self.play(MoveToTarget(text_group), run_time=1.5)  # ⏱️ t = 0:27.00
        # self.wait(0.5)

        # RLC circuit as in Impedance3, positioned lower left
        circuit_center_rlc = np.array([-3.7, -1.9, 0])
        wire_length_rlc = 4.2
        wire_spacing_rlc = 2.5
        wire_y_top_rlc = circuit_center_rlc[1] + wire_spacing_rlc / 2
        wire_y_bottom_rlc = circuit_center_rlc[1] - wire_spacing_rlc / 2
        wire_x_left_rlc = circuit_center_rlc[0] - wire_length_rlc / 2
        wire_x_right_rlc = circuit_center_rlc[0] + wire_length_rlc / 2
        ac_pos_rlc = np.array([wire_x_left_rlc, circuit_center_rlc[1], 0])
        resistor_pos_rlc = np.array([wire_x_right_rlc, circuit_center_rlc[1], 0])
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
        right_conn_top_rlc = Line(np.array([wire_x_right_rlc, wire_y_top_rlc, 0]), np.array([wire_x_right_rlc, resistor_pos_rlc[1] + res_h_rlc/2, 0]), stroke_color=WHITE, stroke_width=3)
        right_conn_bot_rlc = Line(np.array([wire_x_right_rlc, resistor_pos_rlc[1] - res_h_rlc/2, 0]), np.array([wire_x_right_rlc, wire_y_bottom_rlc, 0]), stroke_color=WHITE, stroke_width=3)
        left_conn_top_rlc = Line(np.array([wire_x_left_rlc, wire_y_top_rlc, 0]), np.array([wire_x_left_rlc, ac_pos_rlc[1] + ac_radius_rlc, 0]), stroke_color=WHITE, stroke_width=3)
        left_conn_bot_rlc = Line(np.array([wire_x_left_rlc, ac_pos_rlc[1] - ac_radius_rlc, 0]), np.array([wire_x_left_rlc, wire_y_bottom_rlc, 0]), stroke_color=WHITE, stroke_width=3)
        resistor_rlc = VGroup(
            Line(np.array([-res_w_rlc/2, -res_h_rlc/2, 0]), np.array([res_w_rlc/2, -res_h_rlc/2, 0]), stroke_color=WHITE, stroke_width=2),
            Line(np.array([-res_w_rlc/2, res_h_rlc/2, 0]), np.array([res_w_rlc/2, res_h_rlc/2, 0]), stroke_color=WHITE, stroke_width=2),
            Line(np.array([-res_w_rlc/2, -res_h_rlc/2, 0]), np.array([-res_w_rlc/2, res_h_rlc/2, 0]), stroke_color=WHITE, stroke_width=2),
            Line(np.array([res_w_rlc/2, -res_h_rlc/2, 0]), np.array([res_w_rlc/2, res_h_rlc/2, 0]), stroke_color=WHITE, stroke_width=2),
        )
        resistor_rlc.move_to(resistor_pos_rlc)
        cap_center_x_rlc = circuit_center_rlc[0]
        ind_center_x_rlc = circuit_center_rlc[0]
        cap_gap_rlc = 0.28
        ind_gap_rlc = 0.85
        plate_h_rlc = 0.45
        top_wire_left_rlc = Line(np.array([wire_x_left_rlc, wire_y_top_rlc, 0]), np.array([cap_center_x_rlc - cap_gap_rlc/2, wire_y_top_rlc, 0]), stroke_color=WHITE, stroke_width=3)
        top_wire_right_rlc = Line(np.array([cap_center_x_rlc + cap_gap_rlc/2, wire_y_top_rlc, 0]), np.array([wire_x_right_rlc, wire_y_top_rlc, 0]), stroke_color=WHITE, stroke_width=3)
        cap_line1_rlc = Line(np.array([cap_center_x_rlc - cap_gap_rlc/2, wire_y_top_rlc - plate_h_rlc/2, 0]), np.array([cap_center_x_rlc - cap_gap_rlc/2, wire_y_top_rlc + plate_h_rlc/2, 0]), stroke_color=WHITE, stroke_width=3)
        cap_line2_rlc = Line(np.array([cap_center_x_rlc + cap_gap_rlc/2, wire_y_top_rlc - plate_h_rlc/2, 0]), np.array([cap_center_x_rlc + cap_gap_rlc/2, wire_y_top_rlc + plate_h_rlc/2, 0]), stroke_color=WHITE, stroke_width=3)
        capacitor_rlc = VGroup(cap_line1_rlc, cap_line2_rlc)
        ind_r_rlc = ind_gap_rlc / 6
        bottom_wire_left_rlc = Line(np.array([wire_x_left_rlc, wire_y_bottom_rlc, 0]), np.array([ind_center_x_rlc - ind_gap_rlc/2, wire_y_bottom_rlc, 0]), stroke_color=WHITE, stroke_width=3)
        bottom_wire_right_rlc = Line(np.array([ind_center_x_rlc + ind_gap_rlc/2, wire_y_bottom_rlc, 0]), np.array([wire_x_right_rlc, wire_y_bottom_rlc, 0]), stroke_color=WHITE, stroke_width=3)
        arc_cents_rlc = [
            np.array([ind_center_x_rlc - ind_gap_rlc/2 + ind_r_rlc, wire_y_bottom_rlc, 0]),
            np.array([ind_center_x_rlc, wire_y_bottom_rlc, 0]),
            np.array([ind_center_x_rlc + ind_gap_rlc/2 - ind_r_rlc, wire_y_bottom_rlc, 0]),
        ]
        arcs_rlc = [Arc(start_angle=0, angle=PI, radius=ind_r_rlc, n_components=12, arc_center=ac).set_stroke(WHITE, width=3) for ac in arc_cents_rlc]
        inductor_rlc = VGroup(*arcs_rlc)
        for mob in [top_wire_left_rlc, top_wire_right_rlc, cap_line1_rlc, cap_line2_rlc, bottom_wire_left_rlc, bottom_wire_right_rlc, right_conn_top_rlc, right_conn_bot_rlc, left_conn_top_rlc, left_conn_bot_rlc, resistor_rlc] + arcs_rlc:
            mob.fix_in_frame()
        rlc_circuit = VGroup(ac_source_rlc, left_conn_top_rlc, left_conn_bot_rlc, top_wire_left_rlc, top_wire_right_rlc, capacitor_rlc, right_conn_top_rlc, right_conn_bot_rlc, resistor_rlc, bottom_wire_left_rlc, bottom_wire_right_rlc, inductor_rlc)
        self.play(DrawBorderThenFill(rlc_circuit), run_time=1.5)  # ⏱️ t = 0:28.50
        # self.wait(0.5)

        # --- 6. 3D capacitor upper right; 3D inductor lower right ---
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        metallic_silver = "#C0C0C0"
        cap_center_ur = np.array([3.5, 1.5, 0])
        plate_w_cap = 3.2
        plate_h_cap = 3.2
        plate_thick_cap = 0.12
        plate_sep_cap = 0.85

        def create_plate_box(w, h, thick, color):
            box = Group()
            for uv_func, u_r, v_r in [
                (lambda u, v: np.array([u, -thick/2, v]), (-w/2, w/2), (-h/2, h/2)),
                (lambda u, v: np.array([u, thick/2, v]), (-w/2, w/2), (-h/2, h/2)),
                (lambda u, v: np.array([u, v, h/2]), (-w/2, w/2), (-thick/2, thick/2)),
                (lambda u, v: np.array([u, v, -h/2]), (-w/2, w/2), (-thick/2, thick/2)),
                (lambda u, v: np.array([-w/2, u, v]), (-thick/2, thick/2), (-h/2, h/2)),
                (lambda u, v: np.array([w/2, u, v]), (-thick/2, thick/2), (-h/2, h/2)),
            ]:
                face = ParametricSurface(uv_func=uv_func, u_range=u_r, v_range=v_r, resolution=(8, 8), color=color)
                face.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
                box.add(face)
            return box

        top_plate_3d = create_plate_box(plate_w_cap, plate_h_cap, plate_thick_cap, metallic_silver)
        top_plate_3d.move_to(cap_center_ur + np.array([0, plate_sep_cap/2, 0]))
        bottom_plate_3d = create_plate_box(plate_w_cap, plate_h_cap, plate_thick_cap, metallic_silver)
        bottom_plate_3d.move_to(cap_center_ur + np.array([0, -plate_sep_cap/2, 0]))
        wire_len_cap = 0.5
        top_wire_3d = Cylinder(radius=0.06, height=wire_len_cap, axis=UP)
        top_wire_3d.move_to(top_plate_3d.get_center() + np.array([0, plate_thick_cap/2 + wire_len_cap/2, 0]))
        top_wire_3d.set_color(metallic_silver)
        bottom_wire_3d = Cylinder(radius=0.06, height=wire_len_cap, axis=DOWN)
        bottom_wire_3d.move_to(bottom_plate_3d.get_center() + np.array([0, -plate_thick_cap/2 - wire_len_cap/2, 0]))
        bottom_wire_3d.set_color(metallic_silver)
        # self.play(, run_time=1.5)
        # self.wait(0.3)

        # Inductor 3D lower right (cylinder + 3D spiral coil, as in Impedance3)
        ind_center_lr = np.array([4.0, -1.8, 0])
        ind_len = 3
        ind_rad = 0.65
        inductor_cylinder = Cylinder(height=ind_len, radius=ind_rad, axis=RIGHT, resolution=(24, 12), color="#808080")
        inductor_cylinder.move_to(ind_center_lr)
        inductor_cylinder.set_shading(reflectiveness=0.4, gloss=0.3, shadow=0.2)
        num_turns = 7
        wire_tube_r = 0.035
        copper_color = "#B87333"
        coil_opacity = 0.85
        spiral_r = ind_rad + wire_tube_r * 2
        x_left = ind_center_lr[0] - ind_len / 2
        x_right = ind_center_lr[0] + ind_len / 2
        num_spiral_segments = 600

        def get_helix_point(t):
            """t in [0, 1]: point along the helix (one full spiral path along x)."""
            x = x_left + t * (x_right - x_left)
            angle = num_turns * 2 * PI * t
            y = ind_center_lr[1] + spiral_r * np.cos(angle)
            z = ind_center_lr[2] + spiral_r * np.sin(angle)
            return np.array([x, y, z])

        coil_wire = Group()
        for i in range(num_spiral_segments - 1):
            t0 = i / (num_spiral_segments - 1)
            t1 = (i + 1) / (num_spiral_segments - 1)
            start_pt = get_helix_point(t0)
            end_pt = get_helix_point(t1)
            direction = end_pt - start_pt
            length = np.linalg.norm(direction)
            if length > 1e-6:
                direction = direction / length
                seg = Cylinder(radius=wire_tube_r, height=length * 1.02, axis=direction, resolution=(12, 6), color=copper_color)
                seg.move_to(start_pt + direction * length * 0.51)
                seg.set_opacity(coil_opacity)
                coil_wire.add(seg)
        self.play(DrawMeshThenFill3D(Group(top_plate_3d, bottom_plate_3d, top_wire_3d, bottom_wire_3d)),DrawMeshThenFill3D(inductor_cylinder),run_time=1)  # ⏱️ t = 0:30.00

        self.play(FadeIn(coil_wire), run_time=0.5)  # ⏱️ t = 0:31.00
        # self.wait(1)

        # --- 7. Capacitor charging animation once (plates red/blue, field lines in) ---
        plate_span_y = plate_sep_cap - plate_thick_cap
        edge_buf = 0.15
        n_ax, n_az = 5, 5
        arrow_sx = (plate_w_cap - 2*edge_buf) / max(1, n_ax - 1)
        arrow_sz = (plate_h_cap - 2*edge_buf) / max(1, n_az - 1)
        field_lines_3d = Group()
        for ix in range(n_ax):
            for iz in range(n_az):
                xo = -plate_w_cap/2 + edge_buf + ix * arrow_sx
                zo = -plate_h_cap/2 + edge_buf + iz * arrow_sz
                start_pt = cap_center_ur + np.array([xo, plate_sep_cap/2 - plate_thick_cap/2, zo])
                end_pt = start_pt - np.array([0, plate_span_y, 0])
                arr = Arrow3D(start=start_pt, end=end_pt, thickness=0.08, height=0.14, base_radius=0.1, color=YELLOW)
                if hasattr(arr, "shaft"):
                    arr.shaft.set_color(YELLOW)
                if hasattr(arr, "cone"):
                    arr.cone.set_color(YELLOW)
                field_lines_3d.add(arr)

        def set_arrow3d_opacity(arrow, opacity):
            arrow.set_opacity(opacity)
            if hasattr(arrow, "shaft") and arrow.shaft is not None:
                arrow.shaft.set_opacity(opacity)
            if hasattr(arrow, "cone") and arrow.cone is not None:
                arrow.cone.set_opacity(opacity)

        self.add(field_lines_3d)
        for arr in field_lines_3d:
            set_arrow3d_opacity(arr, 0)

        def update_charging(alpha):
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

        dummy_ch = Dot().set_opacity(0)
        self.wait(0.5)  # ⏱️ t = 0:31.50

        # --- 8. Fade out inductor cylinder and coil; B-field growing once; path blue ---
        self.play(FadeOut(inductor_cylinder), FadeOut(coil_wire), run_time=0.5)  # ⏱️ t = 0:32.00
        # self.wait(0.2)
        R = ind_rad
        L = ind_len
        cx, cy = ind_center_lr[0], ind_center_lr[1]
        B_color = PURPLE_A
        step_size = 0.02 * R
        max_steps = 500
        max_out = 2.2 * R

        def inside_sol(ux, uz):
            return abs(ux) <= R and abs(uz) <= L / 2

        def B_dipole(ux, uz):
            r_sq = ux*ux + uz*uz
            r = np.sqrt(r_sq)
            if r < 1e-10:
                return (0.0, 1.0)
            r5 = r_sq * r_sq * r
            Bx = 3.0 * ux * uz / r5
            Bz = (2.0 * uz*uz - ux*ux) / r5
            mag = np.sqrt(Bx*Bx + Bz*Bz)
            if mag < 1e-12:
                return (0.0, 1.0)
            return (Bx/mag, Bz/mag)

        def B_field_user(ux, uz):
            Bdx, Bdz = B_dipole(ux, uz)
            if not inside_sol(ux, uz):
                return (Bdx, Bdz)
            band_z = max(0.25 * (L/2), 1e-6)
            band_x = max(0.25 * R, 1e-6)
            dist_z = (L/2) - abs(uz)
            dist_x = R - abs(ux)
            blend = min(1.0, dist_z / band_z, dist_x / band_x)
            Bx = (1 - blend) * Bdx
            Bz = blend * 1.0 + (1 - blend) * Bdz
            mag = np.sqrt(Bx*Bx + Bz*Bz)
            if mag < 1e-12:
                return (0.0, 1.0)
            return (Bx/mag, Bz/mag)

        def trace_from_point(seed_ux, seed_uz, backward=False):
            points = [(seed_ux, seed_uz)]
            ux, uz = float(seed_ux), float(seed_uz)
            outside_len = 0.0
            mult = -1 if backward else 1
            for _ in range(max_steps - 1):
                Bx, Bz = B_field_user(ux, uz)
                ux += mult * step_size * Bx
                uz += mult * step_size * Bz
                points.append((ux, uz))
                if not inside_sol(ux, uz):
                    outside_len += step_size
                    if outside_len >= max_out:
                        break
            return points

        def user_to_our(ux, uz):
            return (cx + uz, cy + ux)

        def path_to_mobject(path_uxuz, arrow_interval=40, arrow_size=0.3):
            if len(path_uxuz) < 2:
                return VGroup()
            pts_our = [user_to_our(ux, uz) for (ux, uz) in path_uxuz]
            points_3d = [np.array([p[0], p[1], 0.0]) for p in pts_our]
            curve = VMobject()
            curve.set_points_smoothly(points_3d)
            curve.set_stroke(color=B_color, width=2.5)
            curve.set_fill(opacity=0)
            arrows = VGroup()
            for i in range(arrow_interval, len(points_3d) - 1, arrow_interval):
                start = points_3d[i]
                end = points_3d[i + 1]
                direction = end - start
                if np.linalg.norm(direction) > 1e-10:
                    angle = np.arctan2(direction[1], direction[0])
                    arrow = Polygon([0, 0.2, 0], [-0.2, -0.2, 0], [0.2, -0.2, 0])
                    arrow.scale(arrow_size).set_fill(B_color, opacity=1).set_stroke(width=0)
                    arrow.move_to((start + end) / 2)
                    arrow.rotate(angle - np.pi/2, about_point=arrow.get_center())
                    arrows.add(arrow)
            out = VGroup(curve, arrows)
            out.fix_in_frame()
            return out

        seeds_center = [(ux, 0.0) for ux in np.linspace(-R*0.6, R*0.6, 5)]
        field_loops = Group()
        for (sux, suz) in seeds_center:
            back_pts = trace_from_point(sux, suz, backward=True)
            fwd_pts = trace_from_point(sux, suz, backward=False)
            full = list(reversed(back_pts[:-1])) + fwd_pts
            if len(full) > 5:
                field_loops.add(path_to_mobject(full))
        for mob in field_loops:
            mob[0].set_stroke(opacity=0)
            mob[1].set_fill(opacity=0)
        self.add(*field_loops)
        def bfield_grow(alpha):
            for mob in field_loops:
                mob[0].set_stroke(opacity=alpha)
                mob[1].set_fill(opacity=alpha)
        dummy_bf = Dot().set_opacity(0)

        # self.wait(0.4)
        num_helix_pts = 200
        helix_pts = [np.array([x_left + (x_right - x_left) * k / (num_helix_pts - 1), ind_center_lr[1] + spiral_r * np.cos(num_turns * 2 * PI * k / (num_helix_pts - 1)), ind_center_lr[2] + spiral_r * np.sin(num_turns * 2 * PI * k / (num_helix_pts - 1))]) for k in range(num_helix_pts)]
        coil_path = VMobject()
        coil_path.set_points_smoothly(helix_pts)
        coil_path.set_stroke(color=vibrant_blue, width=4)
        coil_path.set_fill(opacity=0)
        self.add(coil_path)
        self.add(dummy_bf)
        self.add(dummy_ch)
        self.play(UpdateFromAlphaFunc(dummy_ch, lambda m, a: update_charging(a)),UpdateFromAlphaFunc(dummy_bf, lambda m, a: bfield_grow(a)),FadeIn(coil_path),run_time=3)  # ⏱️ t = 0:32.50
        self.remove(dummy_ch)
        self.remove(dummy_bf)
        self.wait(2)  # ⏱️ t = 0:35.50

        # --- 9. Left: fade out two equations; title -> 'This lecture' + underline; bullet points ---
        self.play(FadeOut(z_eq_main), FadeOut(z_mag_eq), run_time=1)  # ⏱️ t = 0:37.50
        this_lecture = TexText("This lecture", font_size=52, color=WHITE)
        this_lecture.move_to(imp_title.get_center())
        this_lecture.fix_in_frame()
        this_underline = Underline(this_lecture)
        this_underline.fix_in_frame()
        # self.play()
        # self.wait(0.3)
        bullet1 = TexText(r"1. What resistance really is", font_size=36, color=WHITE, t2c={"resistance": PURPLE_A})
        bullet1.fix_in_frame()
        bullet1.next_to(this_underline, DOWN, buff=0.35)
        bullet2 = TexText(r"2. Capacitors and inductors in AC circuits", font_size=36, color=WHITE, t2c={"Capacitors": BLUE_B, "inductors": BLUE_B})
        bullet2.fix_in_frame()
        bullet2.next_to(bullet1, DOWN, buff=0.2)
        bullet3 = TexText(r"3. The physical origin of phase shifts", font_size=36, color=WHITE, t2c={"phase shifts": BLUE_B})
        bullet3.fix_in_frame()
        bullet3.next_to(bullet2, DOWN, buff=0.2)
        bullet4 = TexText(r"4. The geometry of impedance", font_size=36, color=WHITE, t2c={"impedance": GOLD})
        bullet4.fix_in_frame()
        bullet4.next_to(bullet3, DOWN, buff=0.2)
        bullet_mobs = [bullet1, bullet2, bullet3, bullet4]
        self.play(ReplacementTransform(imp_title, this_lecture), ReplacementTransform(imp_underline, this_underline),DrawBorderThenFill(bullet1), run_time=1.5)  # ⏱️ t = 0:38.50
        self.wait(7.5)  # ⏱️ t = 0:40.00
        self.play(DrawBorderThenFill(bullet2), run_time=1.5)  # ⏱️ t = 0:47.50
        self.wait(6)  # ⏱️ t = 0:49.00
        self.play(DrawBorderThenFill(bullet3), run_time=1.5)  # ⏱️ t = 0:55.00
        self.wait(5)  # ⏱️ t = 0:56.50
        self.play(DrawBorderThenFill(bullet4), run_time=1.5)  # ⏱️ t = 1:01.50
        self.wait(8.5)  # ⏱️ t = 1:03.00

        # Fade out everything
        to_fade_final = Group(
            this_lecture, this_underline, *bullet_mobs,
            rlc_circuit, coil_path,
        )
        to_fade_final.add(*field_loops)
        to_fade_final.add(top_plate_3d, bottom_plate_3d, top_wire_3d, bottom_wire_3d, field_lines_3d)
        self.play(FadeOut(to_fade_final), run_time=1.5)  # ⏱️ t = 1:11.50
        self.wait(0.2)  # ⏱️ t = 1:13.00


class ImpedanceThumbnail(InteractiveScene):
    """Thumbnail: deep black background with subtle pattern, impedance triangle (Z, R, X), Z = R + jX, AC Ch.5 text, Decipher logo."""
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

        # Colours for triangle and labels
        gold_z = GOLD
        purple_r = "#C9A0DC"  # light purple
        blue_x = "#87CEEB"     # light blue (sky blue)

        # Impedance triangle: center shifted right by ~25% of frame
        shift_right = 0.25 * (1 * FRAME_X_RADIUS)
        tri_origin = np.array([-1.25, -1.25, 0])
        R_len = 6
        X_len = 4.5
        tip_R = tri_origin + np.array([R_len, 0, 0])
        tip_Z = tri_origin + np.array([R_len, X_len, 0])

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

        arrow_Z_grp = make_glow_arrow(tri_origin, tip_Z, gold_z)
        arrow_R_grp = make_glow_arrow(tri_origin, tip_R, purple_r)
        arrow_X_grp = make_glow_arrow(tip_R, tip_Z, blue_x)
        self.add(arrow_Z_grp, arrow_R_grp, arrow_X_grp)

        # Angle φ between Z and R
        phi_angle = np.arctan2(X_len, R_len)
        phi_arc_radius = 1.5
        phi_arc = Arc(start_angle=0, angle=phi_angle, radius=phi_arc_radius, n_components=16, arc_center=tri_origin)
        phi_arc.set_stroke(blue_x, width=2.5)
        phi_arc.set_stroke(opacity=0.9)
        phi_arc.fix_in_frame()
        phi_arc_glow = Arc(start_angle=0, angle=phi_angle, radius=phi_arc_radius, n_components=16, arc_center=tri_origin)
        phi_arc_glow.set_stroke(blue_x, width=6)
        phi_arc_glow.set_stroke(opacity=0.25)
        phi_arc_glow.fix_in_frame()
        self.add(phi_arc_glow, phi_arc)
        phi_label = Tex(r"\phi", font_size=100, color=blue_x)
        phi_label.move_to(tri_origin + phi_arc_radius * 0.65 * np.array([np.cos(phi_angle / 2)+1, np.sin(phi_angle / 2)+0.35, 0]) + 0.12 * RIGHT)
        phi_label.fix_in_frame()
        phi_label_glow = phi_label.copy().set_stroke(blue_x, width=8).set_fill(opacity=0)
        phi_label_glow.set_stroke(opacity=0.4)
        phi_label_glow.fix_in_frame()
        self.add(phi_label_glow, phi_label)

        # Labels Z, R, X with subtle glow
        label_Z_tex = Tex(r"Z", font_size=100, color=gold_z)
        label_Z_tex.next_to(arrow_Z_grp[1], LEFT, buff=0.15).shift(0.5*UP+3*RIGHT)
        label_Z_tex.fix_in_frame()
        label_Z_glow = label_Z_tex.copy().set_stroke(gold_z, width=6).set_fill(opacity=0)
        label_Z_glow.set_stroke(opacity=0.35)
        label_Z_glow.fix_in_frame()
        self.add(label_Z_glow, label_Z_tex)

        label_R_tex = Tex(r"R", font_size=100, color=purple_r)
        label_R_tex.next_to(arrow_R_grp[1], DOWN, buff=0.15)
        label_R_tex.fix_in_frame()
        label_R_glow = label_R_tex.copy().set_stroke(purple_r, width=6).set_fill(opacity=0)
        label_R_glow.set_stroke(opacity=0.35)
        label_R_glow.fix_in_frame()
        self.add(label_R_glow, label_R_tex)

        label_X_tex = Tex(r"X", font_size=100, color=blue_x)
        label_X_tex.next_to(arrow_X_grp[1], RIGHT, buff=0.15)
        label_X_tex.fix_in_frame()
        label_X_glow = label_X_tex.copy().set_stroke(blue_x, width=6).set_fill(opacity=0)
        label_X_glow.set_stroke(opacity=0.35)
        label_X_glow.fix_in_frame()
        self.add(label_X_glow, label_X_tex)

        # Z = R + jX above-left of triangle
        z_eq = Tex(r"Z = R + jX", font_size=100, color=WHITE, t2c={"Z": gold_z, "R": purple_r, "X": blue_x})
        z_eq.move_to(tri_origin + np.array([-2.6, 1.2, 0]))
        z_eq.fix_in_frame()
        z_eq_glow = z_eq.copy()
        z_eq_glow.set_stroke(WHITE, width=4).set_fill(opacity=0)
        z_eq_glow.set_stroke(opacity=0.2)
        z_eq_glow.fix_in_frame()
        self.add(z_eq_glow, z_eq)

        # Bottom: "AC Fundamentals Ch. 5" aligned left
        ac_ch5 = TexText("AC Fundamentals Ch. 5", font_size=110, color=WHITE)
        ac_ch5.to_corner(DL, buff=0.35)
        ac_ch5.fix_in_frame()
        self.add(ac_ch5)

        # Top left: black box + logo watermark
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
        import os
        logo_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo.png")
        if not os.path.isfile(logo_path):
            logo_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "Physics_App", "Electricity", "Logo", "Logo_white.png")
        if os.path.isfile(logo_path):
            logo = ImageMobject(logo_path)
            logo.fix_in_frame()
            logo.set_height(logo_corner_h * 3.5)
            logo.move_to(logo_black_box.get_center()).shift(0.5*RIGHT+0.5*DOWN)
            self.add(logo)
        else:
            # Fallback text if logo not found
            decipher_text = TexText("Decipher Physics", font_size=20, color=WHITE)
            decipher_text.fix_in_frame()
            decipher_text.move_to(logo_black_box.get_center())
            self.add(decipher_text)

        self.wait(0.5)

