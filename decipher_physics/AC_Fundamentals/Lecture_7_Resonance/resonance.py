"""Resonance lecture (Ch. 7): Reactance overview — Resistance, Capacitance, Inductance columns."""
from manimlib import *
import numpy as np
from manimlib.mobject.mobject_update_utils import always_redraw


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


def set_arrow3d_opacity(arrow, opacity):
    """Set opacity on every part of an Arrow3D (avoids 3D bug)."""
    arrow.set_opacity(opacity)
    if hasattr(arrow, "shaft") and arrow.shaft is not None:
        arrow.shaft.set_opacity(opacity)
    if hasattr(arrow, "cone") and arrow.cone is not None:
        arrow.cone.set_opacity(opacity)
        if hasattr(arrow.cone, "cone_surface"):
            arrow.cone.cone_surface.set_opacity(opacity)
        if hasattr(arrow.cone, "base_cap"):
            arrow.cone.base_cap.set_opacity(opacity)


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

def create_plate_box(width, height, thickness, plate_color):
    """Create a 3D box for a capacitor plate (Impedance2 style)."""
    box = Group()

    def front_face(u, v):
        return np.array([u, -thickness / 2, v])

    def back_face(u, v):
        return np.array([u, thickness / 2, v])

    def top_face(u, v):
        return np.array([u, v, height / 2])

    def bottom_face(u, v):
        return np.array([u, v, -height / 2])

    def left_face(u, v):
        return np.array([-width / 2, u, v])

    def right_face(u, v):
        return np.array([width / 2, u, v])

    for uv_func, u_r, v_r in [
        (front_face, (-width / 2, width / 2), (-height / 2, height / 2)),
        (back_face, (-width / 2, width / 2), (-height / 2, height / 2)),
        (top_face, (-width / 2, width / 2), (-thickness / 2, thickness / 2)),
        (bottom_face, (-width / 2, width / 2), (-thickness / 2, thickness / 2)),
        (left_face, (-thickness / 2, thickness / 2), (-height / 2, height / 2)),
        (right_face, (-thickness / 2, thickness / 2), (-height / 2, height / 2)),
    ]:
        face = ParametricSurface(
            uv_func=uv_func, u_range=u_r, v_range=v_r,
            resolution=(12, 12), color=plate_color
        )
        face.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
        box.add(face)
    return box


class Resonance1(InteractiveScene):
    """Three columns: Resistance (resistor + zoomed electrons + heat), Capacitance (3D cap charging), Inductance (3D inductor charging). Then uncharge/recharge both; Reactance title."""

    def construct(self):
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.0), 8.0)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_7_Resonance/audio/Resonance1.mp3')

        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        metallic_silver = "#C0C0C0"

        # Column boundaries (three equal columns)
        x_left = -FRAME_X_RADIUS
        x_right = FRAME_X_RADIUS
        div1_x = -FRAME_X_RADIUS / 3
        div2_x = FRAME_X_RADIUS / 3
        col1_center = (x_left + div1_x) / 2
        col2_center = (div1_x + div2_x) / 2
        col3_center = (div2_x + x_right) / 2
        y_top = FRAME_Y_RADIUS
        y_bottom = -FRAME_Y_RADIUS
        title_y = FRAME_Y_RADIUS - 0.6

        # --- 1. Animate in two vertical dividing lines ---
        line1 = Line(
            np.array([div1_x, y_top, 0]),
            np.array([div1_x, y_bottom, 0]),
            stroke_color=WHITE,
            stroke_width=2,
        )
        line2 = Line(
            np.array([div2_x, y_top, 0]),
            np.array([div2_x, y_bottom, 0]),
            stroke_color=WHITE,
            stroke_width=2,
        )
        line1.fix_in_frame()
        line2.fix_in_frame()
        self.play(ShowCreation(line1), ShowCreation(line2), run_time=1.5)  # ⏱️ t = 0:00.00
        # self.wait(0.3)

        # --- 2. Fade in underlined titles: Resistance, Capacitance, Inductance ---
        title_R = TexText("Resistance", font_size=48, color=WHITE)
        title_R.move_to(np.array([col1_center, title_y, 0]))
        title_R.fix_in_frame()
        ul_R = Underline(title_R, buff=0.08)
        ul_R.fix_in_frame()

        title_C = TexText("Capacitance", font_size=48, color=WHITE)
        title_C.move_to(np.array([col2_center, title_y, 0]))
        title_C.fix_in_frame()
        ul_C = Underline(title_C, buff=0.08)
        ul_C.fix_in_frame()

        title_L = TexText("Inductance", font_size=48, color=WHITE)
        title_L.move_to(np.array([col3_center, title_y, 0]))
        title_L.fix_in_frame()
        ul_L = Underline(title_L, buff=0.08)
        ul_L.fix_in_frame()

        self.play(
            DrawBorderThenFill(title_R), ShowCreation(ul_R),
            DrawBorderThenFill(title_C), ShowCreation(ul_C),
            DrawBorderThenFill(title_L), ShowCreation(ul_L),
            run_time=1.5,
        )  # ⏱️ t = 0:01.50
        self.wait(3.5)  # ⏱️ t = 0:03.00

        # --- 3. Resistance column: vertical resistor with two small wires (Impedance2 style), scaled 1.5x ---
        scale_R = 1.4
        wire_x_R = col1_center - 1.4 * scale_R
        resistor_width = 0.28 * scale_R
        resistor_height = 0.7 * scale_R
        resistor_center_y = 0.0
        wire_half = 0.35 * scale_R
        wire_R_bottom = Line(
            np.array([wire_x_R, wire_half*0.5, 0]),
            np.array([wire_x_R, resistor_center_y - resistor_height / 2, 0]),
            stroke_color=WHITE,
            stroke_width=3,
        ).shift(0.8*DOWN)
        wire_R_top = Line(
            np.array([wire_x_R, resistor_center_y + resistor_height / 2, 0]),
            np.array([wire_x_R, -wire_half*0.5, 0]),
            stroke_color=WHITE,
            stroke_width=3,
        ).shift(0.8*UP)
        resistor_symbol = Rectangle(
            width=resistor_width,
            height=resistor_height,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0,
        )
        resistor_symbol.move_to(np.array([wire_x_R, resistor_center_y, 0]))
        for m in [wire_R_bottom, wire_R_top, resistor_symbol]:
            m.fix_in_frame()

        # self.wait(0.3)

        # Zoomed inset to the right of resistor (ions + electrons drifting, Impedance2 style), scaled 1.5x
        measurement_point = np.array([wire_x_R, resistor_center_y, 0])
        zoom_box_center = np.array([col1_center + 0.5 * scale_R, 0, 0])
        zoom_box_w, zoom_box_h = 2.2 * scale_R, 1.7 * scale_R
        zoom_box = Rectangle(
            width=zoom_box_w,
            height=zoom_box_h,
            stroke_color=YELLOW,
            stroke_width=2.5,
            fill_opacity=0,
        )
        zoom_box.move_to(zoom_box_center)
        diagonal_line1 = Line(
            measurement_point,
            zoom_box.get_corner(DL),
            stroke_color=YELLOW,
            stroke_width=1.5,
        )
        diagonal_line2 = Line(
            measurement_point,
            zoom_box.get_corner(UL),
            stroke_color=YELLOW,
            stroke_width=1.5,
        )
        for m in [zoom_box, diagonal_line1, diagonal_line2]:
            m.fix_in_frame()

        # self.wait(0.2)

        # Nuclei and electrons in zoom box (scaled 1.5x)
        def create_nucleus():
            return GlowDot(radius=0.055 * scale_R, color=RED_C, glow_factor=1.8)

        nr, nc = 8, 7
        sx, sy = 0.28 * scale_R, 0.22 * scale_R
        nuclei_group = Group()
        for i in range(nr):
            for j in range(nc):
                nuc = create_nucleus()
                nuc.move_to(
                    zoom_box_center
                    + np.array([(j - nc / 2 + 0.5) * sx, (i - nr / 2 + 0.5) * sy, 0])
                )
                nuc.set_z_index(12)
                nuc.fix_in_frame()
                nuclei_group.add(nuc)

        ne_r, ne_c = 6, 6
        ex, ey = 0.32 * scale_R, 0.26 * scale_R
        dev = 0.045 * scale_R
        zoom_electrons = []
        for i in range(ne_r):
            for j in range(ne_c):
                electron = GlowDot(radius=0.055 * scale_R, color=BLUE_C, glow_factor=2.0)
                base_x = zoom_box_center[0] + (j - ne_c / 2 + 0.5) * ex
                base_y = zoom_box_center[1] + (i - ne_r / 2 + 0.5) * ey
                x_pos = base_x + np.random.uniform(-dev, dev)
                y_pos = base_y + np.random.uniform(-dev, dev)
                electron.move_to(np.array([x_pos, y_pos, 0]))
                electron.set_z_index(15)
                electron.fix_in_frame()
                zoom_electrons.append(electron)

        electron_trails = []
        for e in zoom_electrons:
            trail = TracingTail(
                e,
                time_traced=0.35,
                stroke_width=(0, 1.2),
                stroke_opacity=(0, 0.7),
                stroke_color=BLUE_C,
            )
            trail.set_z_index(14)
            trail.fix_in_frame()
            electron_trails.append(trail)
        self.add(*electron_trails)
        self.play(
            DrawBorderThenFill(wire_R_bottom),
            DrawBorderThenFill(wire_R_top),
            DrawBorderThenFill(resistor_symbol),
            ShowCreation(diagonal_line1),
            ShowCreation(diagonal_line2),
            ShowCreation(zoom_box),
            FadeIn(nuclei_group),
            *[FadeIn(e) for e in zoom_electrons],
            run_time=1.5,
        )  # ⏱️ t = 0:06.50
        # self.wait(0.2)

        conductor_left_x = zoom_box_center[0] - zoom_box_w / 2 + 0.1
        conductor_right_x = zoom_box_center[0] + zoom_box_w / 2 - 0.1
        conductor_top_y = zoom_box_center[1] + zoom_box_h / 2 - 0.1
        conductor_bottom_y = zoom_box_center[1] - zoom_box_h / 2 + 0.1
        drift_speed = 0.5
        random_strength = 0.25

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

        # Subtle orange overlay on zoom inset + "⇒ Heat" below (fade in gradually with overlay)
        heat_overlay = Rectangle(
            width=zoom_box_w + 0.08,
            height=zoom_box_h + 0.08,
            fill_color=interpolate_color(RED, ORANGE, 0.5),
            fill_opacity=0.2,
            stroke_width=0,
        )
        heat_overlay.move_to(zoom_box_center)
        heat_overlay.set_z_index(11)
        heat_overlay.fix_in_frame()

        heat_text = Tex(r"\Rightarrow \text{Heat}", font_size=36, color=WHITE)
        heat_text.next_to(zoom_box, DOWN, buff=0.25)
        heat_text.fix_in_frame()

        self.play(FadeIn(heat_overlay),FadeIn(heat_text), run_time=1.5)  # ⏱️ t = 0:08.00
        # self.wait(0.5)

        # --- 4. Capacitance column: 3D capacitor + one charging animation (Impedance2 style), scaled 1.5x ---
        scale_cap = 1.4
        plate_width = 2.4 * scale_cap
        plate_height = 2.4 * scale_cap
        plate_thickness = 0.12 * scale_cap
        plate_separation = 0.95 * scale_cap
        cap_center_x = col2_center

        top_plate_3d = create_plate_box(
            plate_width, plate_height, plate_thickness, metallic_silver
        )
        top_plate_3d.move_to(np.array([cap_center_x, plate_separation / 2, 0]))
        bottom_plate_3d = create_plate_box(
            plate_width, plate_height, plate_thickness, metallic_silver
        )
        bottom_plate_3d.move_to(np.array([cap_center_x, -plate_separation / 2, 0]))
        wire_length = 0.5 * scale_cap
        wire_radius = 0.06 * scale_cap
        top_wire_3d = Cylinder(
            radius=wire_radius, height=wire_length, axis=UP
        )
        top_wire_3d.move_to(
            top_plate_3d.get_center()
            + np.array([0, plate_thickness / 2 + wire_length / 2, 0])
        )
        top_wire_3d.set_color(metallic_silver)
        bottom_wire_3d = Cylinder(
            radius=wire_radius, height=wire_length, axis=DOWN
        )
        bottom_wire_3d.move_to(
            bottom_plate_3d.get_center()
            + np.array([0, -plate_thickness / 2 - wire_length / 2, 0])
        )
        bottom_wire_3d.set_color(metallic_silver)
        capacitor_3d_group = Group(
            top_plate_3d, bottom_plate_3d, top_wire_3d, bottom_wire_3d
        )
        self.play(DrawMeshThenFill3D(capacitor_3d_group), run_time=1.5)  # ⏱️ t = 0:09.50
        # self.wait(0.3)

        # Field lines (initially invisible), scaled 1.5x
        plate_span_y = plate_separation - plate_thickness
        edge_buffer = 0.15 * scale_cap
        num_ax, num_az = 4, 4
        arrow_sx = (plate_width - 2 * edge_buffer) / max(num_ax - 1, 1)
        arrow_sz = (plate_height - 2 * edge_buffer) / max(num_az - 1, 1)
        field_lines_3d = Group()
        cap_center_pt = np.array([cap_center_x, 0, 0])
        for ix in range(num_ax):
            for iz in range(num_az):
                xo = -plate_width / 2 + edge_buffer + ix * arrow_sx
                zo = -plate_height / 2 + edge_buffer + iz * arrow_sz
                start_pt = cap_center_pt + np.array(
                    [xo, plate_separation / 2 - plate_thickness / 2, zo]
                )
                end_pt = start_pt - np.array([0, plate_span_y, 0])
                arrow = Arrow3D(
                    start=start_pt,
                    end=end_pt,
                    thickness=0.06 * scale_cap,
                    height=0.18 * scale_cap,
                    base_radius=0.07 * scale_cap,
                    color=YELLOW,
                )
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_color(YELLOW)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_color(YELLOW)
                field_lines_3d.add(arrow)
        # Downward field lines are part of the early charging animation, so add them now
        self.add(field_lines_3d)
        for arr in field_lines_3d:
            set_arrow3d_opacity(arr, 0)
        # Upward E-field (bottom to top) for opposite polarity charging (Q3/Q4)
        field_lines_3d_up = Group()
        for ix in range(num_ax):
            for iz in range(num_az):
                xo = -plate_width / 2 + edge_buffer + ix * arrow_sx
                zo = -plate_height / 2 + edge_buffer + iz * arrow_sz
                start_pt = cap_center_pt + np.array(
                    [xo, plate_separation / 2 - plate_thickness / 2, zo]
                )
                end_pt = start_pt - np.array([0, plate_span_y, 0])
                arrow_up = Arrow3D(
                    start=end_pt,
                    end=start_pt,
                    thickness=0.06 * scale_cap,
                    height=0.18 * scale_cap,
                    base_radius=0.07 * scale_cap,
                    color=YELLOW,
                )
                if hasattr(arrow_up, "shaft"):
                    arrow_up.shaft.set_color(YELLOW)
                if hasattr(arrow_up, "cone"):
                    arrow_up.cone.set_color(YELLOW)
                field_lines_3d_up.add(arrow_up)
        # Note: upward field lines are only added to the scene later when needed

        def set_plates_red_blue(alpha):
            for face in top_plate_3d:
                if hasattr(face, "set_color"):
                    face.set_color(
                        interpolate_color(metallic_silver, vibrant_red, alpha)
                    )
            for face in bottom_plate_3d:
                if hasattr(face, "set_color"):
                    face.set_color(
                        interpolate_color(metallic_silver, vibrant_blue, alpha)
                    )
            top_wire_3d.set_color(
                interpolate_color(metallic_silver, vibrant_red, alpha)
            )
            bottom_wire_3d.set_color(
                interpolate_color(metallic_silver, vibrant_blue, alpha)
            )
            for arr in field_lines_3d:
                set_arrow3d_opacity(arr, alpha)

        dummy_cap = Dot().set_opacity(0)
        self.add(dummy_cap)
        self.play(
            UpdateFromAlphaFunc(dummy_cap, lambda m, a: set_plates_red_blue(a)),
            run_time=2.5,
        )  # ⏱️ t = 0:11.00
        self.remove(dummy_cap)
        # self.wait(0.3)

        # --- 5. Inductance column: 3D inductor then charging (glowing wire + field lines, power.py style) ---
        scale_3d = 1.0
        ind_center = np.array([col3_center, 0.0, 0.0])
        ind_length = 2.2 * scale_3d
        ind_radius = 0.45 * scale_3d
        core_color = "#808080"
        inductor_cylinder = Cylinder(
            height=ind_length,
            radius=ind_radius,
            axis=RIGHT,
            resolution=(32, 16),
            color=core_color,
        )
        inductor_cylinder.move_to(ind_center)
        inductor_cylinder.set_shading(
            reflectiveness=0.4, gloss=0.3, shadow=0.2
        )
        wire_tube_radius = 0.035 * scale_3d
        copper_color = "#B87333"
        coil_opacity = 0.85
        num_spiral_segments = 600
        x_left = ind_center[0] - ind_length / 2
        x_right = ind_center[0] + ind_length / 2
        spiral_radius = ind_radius + wire_tube_radius * 2.5
        num_turns = 6

        def get_helix_point(t):
            x = x_left + t * (x_right - x_left)
            angle = num_turns * 2 * np.pi * t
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
                seg = Cylinder(
                    radius=wire_tube_radius,
                    height=length * 1.02,
                    axis=direction,
                    resolution=(12, 6),
                    color=copper_color,
                )
                seg.move_to(start_pt + direction * length * 0.51)
                seg.set_opacity(coil_opacity)
                coil_wire.add(seg)

        self.play(DrawMeshThenFill3D(inductor_cylinder),FadeIn(coil_wire), run_time=1)  # ⏱️ t = 0:13.50
        self.play(FadeOut(inductor_cylinder),FadeOut(coil_wire))  # ⏱️ t = 0:14.50
        # Fade out 3D inductor; add field lines and glowing coil (opacity 0), then fade in (charging)


        B_color_ind = PURPLE_A
        R_ind = ind_radius
        L_ind = ind_length
        cx_ind = ind_center[0]
        cy_ind = ind_center[1]
        step_size_ind = 0.025 * R_ind
        max_steps_ind = 600
        max_outside_ind = 2.5 * R_ind

        def inside_solenoid_ind(ux, uz):
            return abs(ux) <= R_ind and abs(uz) <= L_ind / 2

        def B_dipole_ind(ux, uz):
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

        def B_field_ind(ux, uz):
            Bdx, Bdz = B_dipole_ind(ux, uz)
            if not inside_solenoid_ind(ux, uz):
                return (Bdx, Bdz)
            band_z = max(0.25 * (L_ind / 2), 1e-6)
            band_x = max(0.25 * R_ind, 1e-6)
            dist_z = (L_ind / 2) - abs(uz)
            dist_x = R_ind - abs(ux)
            blend = min(1.0, dist_z / band_z, dist_x / band_x)
            Bx = blend * 0.0 + (1 - blend) * Bdx
            Bz = blend * 1.0 + (1 - blend) * Bdz
            mag = np.sqrt(Bx * Bx + Bz * Bz)
            if mag < 1e-12:
                return (0.0, 1.0)
            return (Bx / mag, Bz / mag)

        def trace_from_point_ind(seed_ux, seed_uz, backward=False):
            points = [(seed_ux, seed_uz)]
            ux, uz = float(seed_ux), float(seed_uz)
            outside_length = 0.0
            mult = -1 if backward else 1
            for _ in range(max_steps_ind - 1):
                Bx, Bz = B_field_ind(ux, uz)
                ux += mult * step_size_ind * Bx
                uz += mult * step_size_ind * Bz
                points.append((ux, uz))
                if not inside_solenoid_ind(ux, uz):
                    outside_length += step_size_ind
                    if outside_length >= max_outside_ind:
                        break
            return points

        def user_to_our_ind(ux, uz):
            return (cx_ind + uz, cy_ind + ux)

        def path_to_mobject_ind(path_uxuz, reverse_arrows=False):
            if len(path_uxuz) < 2:
                return VGroup()
            pts_our = [user_to_our_ind(ux, uz) for (ux, uz) in path_uxuz]
            points_3d = [np.array([p[0], p[1], 0.0]) for p in pts_our]
            curve = VMobject()
            curve.set_points_smoothly(points_3d)
            curve.set_stroke(color=B_color_ind, width=3)
            curve.set_fill(opacity=0)
            arrows = VGroup()
            arrow_interval = 50
            arrow_size = 0.35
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
                    arrow.set_fill(B_color_ind, opacity=1)
                    arrow.set_stroke(width=0)
                    midpoint = (start + end) / 2
                    arrow.move_to(midpoint)
                    arrow.rotate(
                        angle - np.pi / 2,
                        about_point=arrow.get_center(),
                    )
                    arrows.add(arrow)
            return VGroup(curve, arrows)

        n_seeds_ind = 5
        seeds_ind = [
            (ux, 0.0)
            for ux in np.linspace(-R_ind * 0.6, R_ind * 0.6, n_seeds_ind)
        ]
        field_line_loops_ind = Group()
        field_line_loops_rev_ind = Group()
        for (sux, suz) in seeds_ind:
            back_pts = trace_from_point_ind(sux, suz, backward=True)
            fwd_pts = trace_from_point_ind(sux, suz, backward=False)
            full_path = list(reversed(back_pts[:-1])) + fwd_pts
            if len(full_path) > 5:
                field_line_loops_ind.add(
                    path_to_mobject_ind(full_path, reverse_arrows=False)
                )
                field_line_loops_rev_ind.add(
                    path_to_mobject_ind(full_path, reverse_arrows=True)
                )

        coil_color_ind = BLUE_C
        for mob in field_line_loops_ind:
            mob[0].set_stroke(opacity=0)
            mob[0].set_fill(opacity=0)
            mob[1].set_fill(opacity=0)
        for mob in field_line_loops_rev_ind:
            mob[0].set_stroke(opacity=0)
            mob[0].set_fill(opacity=0)
            mob[1].set_fill(opacity=0)

        num_coil_segments_ind = 250
        coil_glow_path_ind = Group()
        for i in range(num_coil_segments_ind - 1):
            t0 = i / (num_coil_segments_ind - 1)
            t1 = (i + 1) / (num_coil_segments_ind - 1)
            start_pt = get_helix_point(t0)
            end_pt = get_helix_point(t1)
            direction = end_pt - start_pt
            length = np.linalg.norm(direction)
            if length > 1e-6:
                direction = direction / length
                seg = Cylinder(
                    radius=wire_tube_radius / 2,
                    height=length * 1.02,
                    axis=direction,
                    resolution=(8, 4),
                    color=coil_color_ind,
                )
                seg.move_to(start_pt + direction * length * 0.51)
                seg.set_opacity(0)
                coil_glow_path_ind.add(seg)

        self.add(field_line_loops_ind, coil_glow_path_ind)
        self.add(field_line_loops_rev_ind)

        def inductor_charge_in(alpha):
            for mob in field_line_loops_ind:
                mob[0].set_stroke(opacity=alpha)
                mob[1].set_fill(opacity=alpha)
            coil_glow_path_ind.set_opacity(alpha)

        dummy_ind = Dot().set_opacity(0)
        self.add(dummy_ind)
        self.play(
            UpdateFromAlphaFunc(dummy_ind, lambda m, a: inductor_charge_in(a)),
            run_time=1.5,
        )  # ⏱️ t = 0:15.50
        self.remove(dummy_ind)
        # self.wait(0.3)

        # --- 6. Simultaneously: capacitor and inductor uncharge (reverse), then both charge again ---
        def set_plates_silver(alpha):
            for face in top_plate_3d:
                if hasattr(face, "set_color"):
                    face.set_color(
                        interpolate_color(vibrant_red, metallic_silver, alpha)
                    )
            for face in bottom_plate_3d:
                if hasattr(face, "set_color"):
                    face.set_color(
                        interpolate_color(
                            vibrant_blue, metallic_silver, alpha
                        )
                    )
            top_wire_3d.set_color(
                interpolate_color(vibrant_red, metallic_silver, alpha)
            )
            bottom_wire_3d.set_color(
                interpolate_color(vibrant_blue, metallic_silver, alpha)
            )
            for arr in field_lines_3d:
                set_arrow3d_opacity(arr, 1 - alpha)

        def inductor_uncharge(alpha):
            op = 1 - alpha
            for mob in field_line_loops_ind:
                mob[0].set_stroke(opacity=op)
                mob[1].set_fill(opacity=op)
            coil_glow_path_ind.set_opacity(op)

        dummy_rev_cap = Dot().set_opacity(0)
        dummy_rev_ind = Dot().set_opacity(0)
        self.wait(4)  # ⏱️ t = 0:17.00
        self.add(dummy_rev_cap, dummy_rev_ind)
        self.play(
            UpdateFromAlphaFunc(
                dummy_rev_cap, lambda m, a: set_plates_silver(a)
            ),
            UpdateFromAlphaFunc(
                dummy_rev_ind, lambda m, a: inductor_uncharge(a)
            ),
            run_time=2,
        )  # ⏱️ t = 0:21.00
        self.remove(dummy_rev_cap, dummy_rev_ind)
        # self.wait(1)

        # Both charge again (simultaneously)
        dummy_charge_cap = Dot().set_opacity(0)
        dummy_charge_ind = Dot().set_opacity(0)
        self.add(dummy_charge_cap, dummy_charge_ind)
        self.play(
            UpdateFromAlphaFunc(
                dummy_charge_cap, lambda m, a: set_plates_red_blue(a)
            ),
            UpdateFromAlphaFunc(
                dummy_charge_ind, lambda m, a: inductor_charge_in(a)
            ),
            run_time=2.0,
        )  # ⏱️ t = 0:23.00
        self.remove(dummy_charge_cap, dummy_charge_ind)
        self.wait(1)  # ⏱️ t = 0:25.00

        # --- 7. Fade out column lines; animate in "Reactance" (BLUE_B) between capacitor and inductor, below center ---
        for e in zoom_electrons:
            e.clear_updaters()
        self.play(FadeOut(line1), FadeOut(line2), run_time=1.0)  # ⏱️ t = 0:26.00
        # self.wait(0.2)

        reactance_text = TexText("Reactance", font_size=72, color=BLUE_B).set_color(BLUE_B)
        reactance_text.move_to(np.array([2, -2, 0]))
        reactance_text.fix_in_frame()
        self.play(DrawBorderThenFill(reactance_text), run_time=2.0)  # ⏱️ t = 0:27.00
        self.wait(5)  # Pause  # ⏱️ t = 0:29.00

        # --- 8. Fade everything out except 3D capacitor and 3D inductor (field lines + coil) ---
        to_fade = Group(
            title_R, ul_R, title_C, ul_C, title_L, ul_L,
            wire_R_bottom, wire_R_top, resistor_symbol,
            zoom_box, diagonal_line1, diagonal_line2,
            nuclei_group, heat_overlay, heat_text, reactance_text, *zoom_electrons
        )
        # to_fade.add(*zoom_electrons)
        # to_fade.add(*electron_trails)
        self.play(FadeOut(to_fade), run_time=1.5)  # ⏱️ t = 0:34.00
        self.remove(*electron_trails)

        # --- 9. Move capacitor to upper right quadrant, inductor to lower right quadrant ---
        cap_target = np.array([3.5, 1.75, 0])
        ind_target = np.array([3.5, -2.0, 0])
        cap_shift = cap_target - np.array([cap_center_x, 0, 0])
        ind_shift = ind_target - ind_center

        cap_group = Group(
            top_plate_3d, bottom_plate_3d, top_wire_3d, bottom_wire_3d,
            field_lines_3d,
            field_lines_3d_up,
        )
        ind_group = Group(field_line_loops_ind, coil_glow_path_ind)
        ind_group.add(*field_line_loops_rev_ind)
        field_lines_3d_up.set_opacity(0)
        self.play(
            cap_group.animate.shift(cap_shift),
            ind_group.animate.shift(ind_shift),
            run_time=1.5,
        )  # ⏱️ t = 0:35.50
        # self.wait(0.3)

        # --- 10. Animate in series RLC circuit in upper left (impedance.py / power.py style) ---
        circuit_center_rlc = np.array([-3.2, 1.5, 0])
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
            stroke_color=WHITE,
            stroke_width=3,
        )
        right_conn_bot_rlc = Line(
            np.array([wire_x_right_rlc, resistor_pos_rlc[1] - res_h_rlc / 2, 0]),
            np.array([wire_x_right_rlc, wire_y_bottom_rlc, 0]),
            stroke_color=WHITE,
            stroke_width=3,
        )
        left_conn_top_rlc = Line(
            np.array([wire_x_left_rlc, wire_y_top_rlc, 0]),
            np.array([wire_x_left_rlc, ac_pos_rlc[1] + ac_radius_rlc, 0]),
            stroke_color=WHITE,
            stroke_width=3,
        )
        left_conn_bot_rlc = Line(
            np.array([wire_x_left_rlc, ac_pos_rlc[1] - ac_radius_rlc, 0]),
            np.array([wire_x_left_rlc, wire_y_bottom_rlc, 0]),
            stroke_color=WHITE,
            stroke_width=3,
        )
        resistor_rlc = VGroup(
            Line(
                np.array([-res_w_rlc / 2, -res_h_rlc / 2, 0]),
                np.array([res_w_rlc / 2, -res_h_rlc / 2, 0]),
                stroke_color=WHITE,
                stroke_width=2,
            ),
            Line(
                np.array([-res_w_rlc / 2, res_h_rlc / 2, 0]),
                np.array([res_w_rlc / 2, res_h_rlc / 2, 0]),
                stroke_color=WHITE,
                stroke_width=2,
            ),
            Line(
                np.array([-res_w_rlc / 2, -res_h_rlc / 2, 0]),
                np.array([-res_w_rlc / 2, res_h_rlc / 2, 0]),
                stroke_color=WHITE,
                stroke_width=2,
            ),
            Line(
                np.array([res_w_rlc / 2, -res_h_rlc / 2, 0]),
                np.array([res_w_rlc / 2, res_h_rlc / 2, 0]),
                stroke_color=WHITE,
                stroke_width=2,
            ),
        )
        resistor_rlc.move_to(resistor_pos_rlc)
        cap_center_x_rlc = circuit_center_rlc[0]
        ind_center_x_rlc = circuit_center_rlc[0]
        cap_gap_rlc = 0.28
        ind_gap_rlc = 0.85
        plate_h_rlc = 0.45
        top_wire_left_rlc = Line(
            np.array([wire_x_left_rlc, wire_y_top_rlc, 0]),
            np.array([cap_center_x_rlc - cap_gap_rlc / 2, wire_y_top_rlc, 0]),
            stroke_color=WHITE,
            stroke_width=3,
        )
        top_wire_right_rlc = Line(
            np.array([cap_center_x_rlc + cap_gap_rlc / 2, wire_y_top_rlc, 0]),
            np.array([wire_x_right_rlc, wire_y_top_rlc, 0]),
            stroke_color=WHITE,
            stroke_width=3,
        )
        cap_line1_rlc = Line(
            np.array([cap_center_x_rlc - cap_gap_rlc / 2, wire_y_top_rlc - plate_h_rlc / 2, 0]),
            np.array([cap_center_x_rlc - cap_gap_rlc / 2, wire_y_top_rlc + plate_h_rlc / 2, 0]),
            stroke_color=WHITE,
            stroke_width=3,
        )
        cap_line2_rlc = Line(
            np.array([cap_center_x_rlc + cap_gap_rlc / 2, wire_y_top_rlc - plate_h_rlc / 2, 0]),
            np.array([cap_center_x_rlc + cap_gap_rlc / 2, wire_y_top_rlc + plate_h_rlc / 2, 0]),
            stroke_color=WHITE,
            stroke_width=3,
        )
        capacitor_rlc = VGroup(cap_line1_rlc, cap_line2_rlc)
        ind_r_rlc = ind_gap_rlc / 6
        bottom_wire_left_rlc = Line(
            np.array([wire_x_left_rlc, wire_y_bottom_rlc, 0]),
            np.array([ind_center_x_rlc - ind_gap_rlc / 2, wire_y_bottom_rlc, 0]),
            stroke_color=WHITE,
            stroke_width=3,
        )
        bottom_wire_right_rlc = Line(
            np.array([ind_center_x_rlc + ind_gap_rlc / 2, wire_y_bottom_rlc, 0]),
            np.array([wire_x_right_rlc, wire_y_bottom_rlc, 0]),
            stroke_color=WHITE,
            stroke_width=3,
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
        rlc_circuit = Group(
            ac_source_rlc,
            left_conn_top_rlc,
            left_conn_bot_rlc,
            top_wire_left_rlc,
            top_wire_right_rlc,
            capacitor_rlc,
            right_conn_top_rlc,
            right_conn_bot_rlc,
            resistor_rlc,
            bottom_wire_left_rlc,
            bottom_wire_right_rlc,
            inductor_rlc,
        )
        self.play(DrawBorderThenFillVGroup(rlc_circuit), run_time=2)  # ⏱️ t = 0:37.00
        # self.wait(0.2)

        # RLC parameters and frequency-dependent I(ω), φ(ω) — defined early so initial graph matches slider at ω₀
        # Slightly higher reactance effect (lower R, higher L/C) so P(t) dips below zero more visibly off resonance
        V_0_rlc = 1.0
        R_rlc = 0.95
        L_rlc = 0.22
        C_rlc = 1.8
        omega_0 = 1.0  # initial frequency (used for first V,I curves and later slider)

        def I_0_omega(omega):
            if omega < 0.05:
                return 0.0
            X = omega * L_rlc - 1.0 / (omega * C_rlc)
            return V_0_rlc / np.sqrt(R_rlc ** 2 + X ** 2)

        def phi_omega(omega):
            if omega < 0.05:
                return 0.0
            X = omega * L_rlc - 1.0 / (omega * C_rlc)
            return -np.arctan(X / R_rlc)

        # Values at omega_0 for quarter-cycle current and consistency with slider
        I_0_rlc = I_0_omega(omega_0)
        phi_rlc = phi_omega(omega_0)

        # --- 11. Animate in V,I vs t graph in lower left; voltage curve then current curve ---
        graph_width_vi = 5.0
        graph_height_vi = 2.6
        graph_center_vi = np.array([-3.2, -1.8, 0])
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
        t_label_vi = Tex("t", font_size=32, color=WHITE).next_to(
            axes_vi.x_axis.get_end(), DOWN, buff=0.08
        )
        t_label_vi.fix_in_frame()
        vi_label_vi = Tex(
            r"V,\;I",
            font_size=32,
            color=WHITE,
            t2c={"V": TEAL, "I": RED_A},
        ).next_to(axes_vi.y_axis.get_end(), LEFT, buff=0.08)
        vi_label_vi.fix_in_frame()
        # V(t) = sin(ω₀ t), I(t) = I₀(ω₀) sin(ω₀ t + φ(ω₀)) so slider at ω₀ later matches
        voltage_curve_vi = axes_vi.get_graph(
            lambda t: np.sin(omega_0 * t),
            x_range=[0, 2 * PI],
            color=TEAL,
            stroke_width=4,
        )
        voltage_curve_vi.fix_in_frame()
        current_curve_vi = axes_vi.get_graph(
            lambda t: I_0_rlc * np.sin(omega_0 * t + phi_rlc),
            x_range=[0, 2 * PI],
            color=RED_A,
            stroke_width=4,
        )
        current_curve_vi.fix_in_frame()
        self.wait(1)  # ⏱️ t = 0:39.00
        self.play(
            DrawBorderThenFill(axes_vi),
            FadeIn(t_label_vi),
            FadeIn(vi_label_vi),
            run_time=1.5,
        )  # ⏱️ t = 0:40.00
        self.play(ShowCreation(voltage_curve_vi), run_time=1.5)  # ⏱️ t = 0:41.50
        self.play(ShowCreation(current_curve_vi), run_time=1.5)  # ⏱️ t = 0:43.00
        self.wait(1.0)  # ⏱️ t = 0:44.50

        # --- 12. Smooth transition from end-of-cycle (t=2π) to t=0, then glowdot + line at t=0 ---
        def current_func_vi(t):
            return I_0_rlc * np.sin(t + phi_rlc)

        # Helper for inductor field: amplitude ∝ |I(t)|; direction from sign of I(t)
        def set_inductor_field_from_current(t_val):
            I_val = current_func_vi(t_val)
            amp = abs(I_val) / I_0_rlc if I_0_rlc > 0 else 0.0
            if I_val >= 0:
                for mob in field_line_loops_ind:
                    mob[0].set_stroke(opacity=amp)
                    mob[1].set_fill(opacity=amp)
                for mob in field_line_loops_rev_ind:
                    mob[0].set_stroke(opacity=0)
                    mob[1].set_fill(opacity=0)
            else:
                for mob in field_line_loops_ind:
                    mob[0].set_stroke(opacity=0)
                    mob[1].set_fill(opacity=0)
                for mob in field_line_loops_rev_ind:
                    mob[0].set_stroke(opacity=amp)
                    mob[1].set_fill(opacity=amp)
            coil_glow_path_ind.set_opacity(amp)

        # Helper: set capacitor (plates + field lines) from V(t) = sin(t)
        def set_capacitor_state_from_t(t_val):
            V_val = np.sin(t_val)
            if V_val >= 0:
                # Top red, bottom blue, down field
                a = min(1.0, max(0.0, V_val))
                # Ensure only downward field lines are present
                if field_lines_3d not in self.mobjects:
                    self.add(field_lines_3d)
                if field_lines_3d_up in self.mobjects:
                    self.remove(field_lines_3d_up)
                for face in top_plate_3d:
                    if hasattr(face, "set_color"):
                        face.set_color(
                            interpolate_color(metallic_silver, vibrant_red, a)
                        )
                for face in bottom_plate_3d:
                    if hasattr(face, "set_color"):
                        face.set_color(
                            interpolate_color(metallic_silver, vibrant_blue, a)
                        )
                top_wire_3d.set_color(
                    interpolate_color(metallic_silver, vibrant_red, a)
                )
                bottom_wire_3d.set_color(
                    interpolate_color(metallic_silver, vibrant_blue, a)
                )
                for arr in field_lines_3d:
                    set_arrow3d_opacity(arr, a)
            else:
                # Top blue, bottom red, up field
                a = min(1.0, max(0.0, -V_val))
                # Ensure only upward field lines are present
                if field_lines_3d_up not in self.mobjects:
                    self.add(field_lines_3d_up)
                if field_lines_3d in self.mobjects:
                    self.remove(field_lines_3d)
                for face in top_plate_3d:
                    if hasattr(face, "set_color"):
                        face.set_color(
                            interpolate_color(metallic_silver, vibrant_blue, a)
                        )
                for face in bottom_plate_3d:
                    if hasattr(face, "set_color"):
                        face.set_color(
                            interpolate_color(metallic_silver, vibrant_red, a)
                        )
                top_wire_3d.set_color(
                    interpolate_color(metallic_silver, vibrant_blue, a)
                )
                bottom_wire_3d.set_color(
                    interpolate_color(metallic_silver, vibrant_red, a)
                )
                for arr in field_lines_3d_up:
                    set_arrow3d_opacity(arr, a)

        # Re-add field lines to scene if removed (for Q2/Q4 we remove them)
        if field_lines_3d not in self.mobjects:
            self.add(field_lines_3d)
        for arr in field_lines_3d:
            set_arrow3d_opacity(arr, 0)
        if field_lines_3d_up not in self.mobjects:
            self.add(field_lines_3d_up)
        for arr in field_lines_3d_up:
            set_arrow3d_opacity(arr, 0)

        # Set 3D capacitor and inductor directly to their t=0 state (no extra motion)
        set_capacitor_state_from_t(0.0)
        set_inductor_field_from_current(0.0)
        # self.wait(0.2)

        # Glowdot and vertical line at t=0 on current curve
        glowdot_vi = GlowDot(radius=0.14, color=RED_A, glow_factor=2.5)
        glowdot_vi.move_to(axes_vi.coords_to_point(0, current_func_vi(0)))
        glowdot_vi.fix_in_frame()
        vert_line_vi = Line(
            axes_vi.coords_to_point(0, 0),
            axes_vi.coords_to_point(0, current_func_vi(0)),
            stroke_color=WHITE,
            stroke_width=2,
        )
        vert_line_vi.fix_in_frame()
        self.wait(3.5)  # ⏱️ t = 0:45.50
        self.play(FadeIn(glowdot_vi), FadeIn(vert_line_vi), run_time=1)  # ⏱️ t = 0:49.00
        # self.wait(0.3)

        # --- 13. First quarter (t=0 → π/2): capacitor charges (down field); inductor reversed→0, forward→1; glowdot moves ---
        run_q = 3.5

        def first_quarter(mob, alpha):
            t_val = (PI / 2) * alpha
            i_val = current_func_vi(t_val)
            pt = axes_vi.coords_to_point(t_val, i_val)
            glowdot_vi.move_to(pt)
            vert_line_vi.put_start_and_end_on(
                axes_vi.coords_to_point(t_val, 0), pt
            )
            # Capacitor: follow V(t) = sin(t) (plates + field lines)
            set_capacitor_state_from_t(t_val)
            # Inductor: follow I(t) exactly (amplitude and direction)
            set_inductor_field_from_current(t_val)

        dummy_q1 = Dot().set_opacity(0)
        self.add(dummy_q1)
        self.play(UpdateFromAlphaFunc(dummy_q1, first_quarter, run_time=3.5))  # ⏱️ t = 0:50.00
        self.remove(dummy_q1)
        self.wait(1)  # ⏱️ t = 0:53.50

        # --- 14. Second quarter (t=π/2 → π): capacitor discharges; inductor forward→op_at_0; glowdot moves ---
        def second_quarter(mob, alpha):
            t_val = PI / 2 + (PI / 2) * alpha
            i_val = current_func_vi(t_val)
            pt = axes_vi.coords_to_point(t_val, i_val)
            glowdot_vi.move_to(pt)
            vert_line_vi.put_start_and_end_on(
                axes_vi.coords_to_point(t_val, 0), pt
            )
            # Capacitor: follow V(t) = sin(t) (plates + field lines)
            set_capacitor_state_from_t(t_val)
            # Inductor: follow I(t) exactly (amplitude and direction)
            set_inductor_field_from_current(t_val)

        dummy_q2 = Dot().set_opacity(0)
        self.add(dummy_q2)
        self.play(UpdateFromAlphaFunc(dummy_q2, second_quarter, run_time=3.5))  # ⏱️ t = 0:54.50
        self.remove(dummy_q2)
        # After second quarter, down field lines are fully invisible; remove them
        for arr in field_lines_3d:
            set_arrow3d_opacity(arr, 0)
        if field_lines_3d in self.mobjects:
            self.remove(field_lines_3d)
        self.wait(1)  # ⏱️ t = 0:58.00

        # --- 15. Third quarter (t=π → 3π/2): capacitor charges opposite (top blue, bottom red, up field); inductor reversed→1 ---
        def third_quarter(mob, alpha):
            t_val = PI + (PI / 2) * alpha
            i_val = current_func_vi(t_val)
            pt = axes_vi.coords_to_point(t_val, i_val)
            glowdot_vi.move_to(pt)
            vert_line_vi.put_start_and_end_on(
                axes_vi.coords_to_point(t_val, 0), pt
            )
            # Capacitor: follow V(t) = sin(t) (plates + field lines)
            set_capacitor_state_from_t(t_val)
            # Inductor: follow I(t) exactly (amplitude and direction)
            set_inductor_field_from_current(t_val)

        dummy_q3 = Dot().set_opacity(0)
        self.add(dummy_q3)
        self.play(UpdateFromAlphaFunc(dummy_q3, third_quarter, run_time=3.5))  # ⏱️ t = 0:59.00
        self.remove(dummy_q3)
        self.wait(1)  # ⏱️ t = 1:02.50

        # --- 16. Fourth quarter (t=3π/2 → 2π): capacitor discharges; inductor reversed→op_at_0 ---
        def fourth_quarter(mob, alpha):
            t_val = 3 * PI / 2 + (PI / 2) * alpha
            i_val = current_func_vi(t_val)
            pt = axes_vi.coords_to_point(t_val, i_val)
            glowdot_vi.move_to(pt)
            vert_line_vi.put_start_and_end_on(
                axes_vi.coords_to_point(t_val, 0), pt
            )
            # Capacitor: follow V(t) = sin(t) (plates + field lines)
            set_capacitor_state_from_t(t_val)
            # Inductor: follow I(t) exactly (amplitude and direction)
            set_inductor_field_from_current(t_val)

        dummy_q4 = Dot().set_opacity(0)
        self.add(dummy_q4)
        self.play(UpdateFromAlphaFunc(dummy_q4, fourth_quarter, run_time=3.5))  # ⏱️ t = 1:03.50
        self.remove(dummy_q4)
        # After fourth quarter, up field lines are fully invisible; remove them
        for arr in field_lines_3d_up:
            set_arrow3d_opacity(arr, 0)
        if field_lines_3d_up in self.mobjects:
            self.remove(field_lines_3d_up)
        self.wait(9.0)  # ⏱️ t = 1:07.00

        # --- 17. Fade out glowdot and line; animate out 3D capacitor and inductor; center circuit and graph ---
        self.play(
            FadeOut(glowdot_vi),
            FadeOut(vert_line_vi),
            run_time=1,
        )  # ⏱️ t = 1:16.00
        self.play(
            FadeOut(cap_group),
            FadeOut(ind_group),
            run_time=1.5,
        )  # ⏱️ t = 1:17.00
        shift_to_center = np.array([3.2, 0, 0])
        left_group = Group(
            rlc_circuit,
            axes_vi,
            t_label_vi,
            vi_label_vi,
            voltage_curve_vi,
            current_curve_vi,
        )
        self.play(left_group.animate.shift(shift_to_center), run_time=1.5)  # ⏱️ t = 1:18.50
        # self.wait(0.3)

        # --- 18. Vertical ω slider on the right (RLC params and I_0_omega, phi_omega already defined) ---
        omega_min = 0.5
        omega_max = 5.0
        omega_tracker = ValueTracker(omega_0)

        # Slider: vertical line with ruler ticks, block, label ω
        slider_center_x = 5.2
        slider_y_bottom = -2.2
        slider_y_top = 2.2
        slider_line = Line(
            np.array([slider_center_x, slider_y_bottom, 0]),
            np.array([slider_center_x, slider_y_top, 0]),
            stroke_color=WHITE,
            stroke_width=2,
        )
        slider_line.fix_in_frame()
        num_ticks = 11
        tick_len_end = 0.12   # length from center for first/last tick
        tick_len_mid = 0.055  # shorter for middle ticks
        ticks = VGroup()
        for i in range(num_ticks):
            y = slider_y_bottom + (slider_y_top - slider_y_bottom) * i / (num_ticks - 1)
            length = tick_len_end if i in (0, num_ticks - 1) else tick_len_mid
            tick = Line(
                np.array([slider_center_x - length, y, 0]),
                np.array([slider_center_x + length, y, 0]),
                stroke_color=WHITE,
                stroke_width=1.5,
            )
            tick.fix_in_frame()
            ticks.add(tick)
        # Slider handle: rounded rect with fill and grip lines
        slider_block = RoundedRectangle(
            width=0.48,
            height=0.32,
            corner_radius=0.08,
            fill_color=YELLOW,
            fill_opacity=0.95,
            stroke_color=WHITE,
            stroke_width=1.5,
        )
        grip_left = Line(
            np.array([-0.08, 0, 0]),
            np.array([0.08, 0, 0]),
            stroke_color=YELLOW_E,
            stroke_width=2,
        ).shift(UP * 0.04)
        grip_right = grip_left.copy().shift(DOWN * 0.08)
        slider_block.add(grip_left, grip_right)
        slider_block.fix_in_frame()

        def slider_block_updater(mob):
            omega = omega_tracker.get_value()
            frac = (omega - omega_min) / (omega_max - omega_min)
            frac = np.clip(frac, 0, 1)
            y = slider_y_bottom + (slider_y_top - slider_y_bottom) * frac
            mob.move_to(np.array([slider_center_x, y, 0]))

        slider_block.add_updater(slider_block_updater)
        slider_block_updater(slider_block)

        omega_label = Tex(r"\omega", font_size=40, color=WHITE)
        omega_label.next_to(slider_line, RIGHT, buff=0.35)
        omega_label.fix_in_frame()

        self.play(
            FadeIn(slider_line),
            FadeIn(ticks),
            FadeIn(slider_block),
            FadeIn(omega_label),
            run_time=1.5,
        )  # ⏱️ t = 1:20.00
        self.add(slider_block)
        # self.wait(0.3)

        # --- 19. Connect frequency to V(t) and I(t): replace curves with always_redraw tied to omega_tracker ---
        self.remove(voltage_curve_vi, current_curve_vi)

        def get_voltage_curve():
            om = omega_tracker.get_value()
            return axes_vi.get_graph(
                lambda t: np.sin(om * t),
                x_range=[0, 2 * PI, 0.25],
                color=TEAL,
                stroke_width=4,
            ).fix_in_frame()

        def get_current_curve():
            om = omega_tracker.get_value()
            I0 = I_0_omega(om)
            ph = phi_omega(om)
            return axes_vi.get_graph(
                lambda t: I0 * np.sin(om * t + ph),
                x_range=[0, 2 * PI, 0.25],
                color=RED_A,
                stroke_width=4,
            ).fix_in_frame()

        voltage_curve_vi = always_redraw(get_voltage_curve)
        current_curve_vi = always_redraw(get_current_curve)
        self.add(voltage_curve_vi, current_curve_vi)
        self.wait(10.5)  # ⏱️ t = 1:21.50

        # --- 20. Animate slider to maximum ω; graphs update to higher frequency ---
        self.play(omega_tracker.animate.set_value(omega_max), run_time=5.0)  # ⏱️ t = 1:32.00
        self.wait(2)  # ⏱️ t = 1:37.00

        # --- 21. Animate slider to minimum ω; graphs update to lower frequency ---
        self.play(omega_tracker.animate.set_value(omega_min), run_time=5.0)  # ⏱️ t = 1:39.00
        self.wait(2)  # ⏱️ t = 1:44.00
        self.play(omega_tracker.animate.set_value(omega_max), run_time=3.0)  # ⏱️ t = 1:46.00
        self.play(omega_tracker.animate.set_value(omega_min), run_time=3.0)  # ⏱️ t = 1:49.00
        self.wait(2)  # ⏱️ t = 1:52.00

        # --- 22. Fade out slider and label; shift circuit and graph back to the left ---
        slider_group = VGroup(slider_line, ticks, slider_block, omega_label)
        slider_block.clear_updaters()
        self.play(FadeOut(slider_group), run_time=1.0)  # ⏱️ t = 1:54.00
        # self.wait(0.2)
        shift_back_left = np.array([-3.2, 0, 0])
        left_group_back = Group(
            rlc_circuit,
            axes_vi,
            t_label_vi,
            vi_label_vi,
            voltage_curve_vi,
            current_curve_vi,
        )
        self.play(left_group_back.animate.shift(shift_back_left), run_time=1.5)  # ⏱️ t = 1:55.00
        # self.wait(0.3)

        # --- 23. Second graph: |I| vs ω to the right of V,I vs t (aligned); plot resonance curve ---
        graph_width_I = 4.0
        graph_height_I = graph_height_vi
        # First graph (after shift back) is at (-3.2, -1.8); place second graph to its right
        graph_center_I = np.array([2.5, graph_center_vi[1], 0])
        axes_I = Axes(
            x_range=[0, omega_max, 0.5],
            y_range=[0, 1.1, 0.5],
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
        axes_I.move_to(graph_center_I)
        axes_I.fix_in_frame()
        omega_axis_label = Tex(r"\omega", font_size=32, color=WHITE).next_to(
            axes_I.x_axis.get_end(), DOWN, buff=0.08
        )
        omega_axis_label.fix_in_frame()
        I_mag_label = Tex(r"|I|", font_size=32, color=WHITE, t2c={"I": RED_A}).next_to(
            axes_I.y_axis.get_end(), LEFT, buff=0.08
        )
        I_mag_label.fix_in_frame()

        # |I|(ω) = V_0 / sqrt(R² + (ωL - 1/(ωC))²)
        def I_mag_func(omega):
            if omega < 0.05:
                return 0.0
            X = omega * L_rlc - 1.0 / (omega * C_rlc)
            return V_0_rlc / np.sqrt(R_rlc ** 2 + X ** 2)

        resonance_curve = axes_I.get_graph(
            I_mag_func,
            x_range=[omega_min, omega_max, 0.08],
            color=RED_A,
            stroke_width=4,
        )
        resonance_curve.fix_in_frame()
        self.play(
            DrawBorderThenFill(axes_I),
            FadeIn(omega_axis_label),
            FadeIn(I_mag_label),
            run_time=1.5,
        )  # ⏱️ t = 1:56.50
        self.play(ShowCreation(resonance_curve), run_time=1.5)  # ⏱️ t = 1:58.00
        self.wait(1.5)  # ⏱️ t = 1:59.50

        # --- 24. Glowdot and vertical line on |I| vs ω at current ω (omega_tracker); then move glowdot along curve, V and I update ---
        current_omega = omega_tracker.get_value()

        glowdot_I = GlowDot(radius=0.12, color=RED_A, glow_factor=2.5)
        glowdot_I.move_to(axes_I.coords_to_point(current_omega, I_mag_func(current_omega)))
        glowdot_I.fix_in_frame()
        vert_line_I = Line(
            axes_I.coords_to_point(current_omega, 0),
            axes_I.coords_to_point(current_omega, I_mag_func(current_omega)),
            stroke_color=WHITE,
            stroke_width=2,
        )
        vert_line_I.fix_in_frame()
        self.play(FadeIn(glowdot_I), FadeIn(vert_line_I), run_time=1)  # ⏱️ t = 2:01.00
        self.wait(2.5)  # ⏱️ t = 2:02.00

        # Animate glowdot along |I|(ω) from current (omega_min) to omega_max and back; omega_tracker drives V,I curves
        run_sweep = 6
        # Sweep ω from min to max
        def sweep_omega_up(mob, alpha):
            om = omega_min + (omega_max - omega_min) * alpha
            omega_tracker.set_value(om)
            pt = axes_I.coords_to_point(om, I_mag_func(om))
            glowdot_I.move_to(pt)
            vert_line_I.put_start_and_end_on(axes_I.coords_to_point(om, 0), pt)

        dummy_sweep_up = Dot().set_opacity(0)
        self.add(dummy_sweep_up)
        self.play(UpdateFromAlphaFunc(dummy_sweep_up, sweep_omega_up, run_time=6))  # ⏱️ t = 2:04.50
        self.remove(dummy_sweep_up)
        self.wait(0.5)  # ⏱️ t = 2:10.50

        # Sweep ω from max back to min
        def sweep_omega_down(mob, alpha):
            om = omega_max + (omega_min - omega_max) * alpha
            omega_tracker.set_value(om)
            pt = axes_I.coords_to_point(om, I_mag_func(om))
            glowdot_I.move_to(pt)
            vert_line_I.put_start_and_end_on(axes_I.coords_to_point(om, 0), pt)

        dummy_sweep_down = Dot().set_opacity(0)
        self.add(dummy_sweep_down)
        self.play(UpdateFromAlphaFunc(dummy_sweep_down, sweep_omega_down, run_time=6))  # ⏱️ t = 2:11.00
        self.remove(dummy_sweep_down)
        self.wait(5)  # ⏱️ t = 2:17.00

        # --- 22b. Fade out circuit; animate in V = I Z and Z definitions in upper left ---
        self.play(FadeOut(rlc_circuit), run_time=1.5)  # ⏱️ t = 2:22.00
        # self.wait(0.2)
        eq_anchor_ul = np.array([-4.75, 3, 0])
        eq_V_IZ = Tex(
            r"V = I Z",
            font_size=42,
            color=WHITE,
            t2c={"V": TEAL, "I": RED_A, "Z": GOLD},
        )
        eq_V_IZ.move_to(eq_anchor_ul)
        eq_V_IZ.fix_in_frame()
        self.play(DrawBorderThenFill(eq_V_IZ), run_time=1.5)  # ⏱️ t = 2:23.50
        self.wait(2.5)  # ⏱️ t = 2:25.00

        z_def_left = Tex(r"Z = ", font_size=42, color=WHITE, t2c={"Z": GOLD})
        z_def_left.next_to(eq_V_IZ, DOWN, buff=0.35)
        align_by_tex(z_def_left,eq_V_IZ,"=")
        z_def_right = TexText("Total opposition to current", font_size=42, color=WHITE)
        z_def_right.next_to(z_def_left, RIGHT, buff=0.12)
        z_def_line = VGroup(z_def_left, z_def_right)
        # z_def_line.next_to(eq_V_IZ, DOWN, buff=0.35)
        # align_by_tex(z_def_line, eq_V_IZ, "=")
        z_def_line.fix_in_frame()
        self.play(FadeIn(z_def_line), run_time=1.5)  # ⏱️ t = 2:27.50
        self.wait(7)  # ⏱️ t = 2:29.00

        z_sqrt_R2X2 = Tex(
            r"Z = \sqrt{R^2 + X^2}",
            font_size=42,
            color=WHITE,
            t2c={"Z": GOLD, "R": PURPLE_A, "X": BLUE_B},
        )
        z_sqrt_R2X2.move_to(z_def_line.get_center()).shift(0.5*LEFT)
        align_by_tex(z_sqrt_R2X2, eq_V_IZ, "=")
        z_sqrt_R2X2.fix_in_frame()
        self.play(Transform(z_def_line, z_sqrt_R2X2), run_time=1.5)  # ⏱️ t = 2:36.00
        self.wait(5.5)  # ⏱️ t = 2:37.50

        z_sqrt_R2_XL_XC = Tex(
            r"Z = \sqrt{R^2 + (X_L - X_C)^2}",
            font_size=42,
            color=WHITE,
            t2c={"Z": GOLD, "R": PURPLE_A, "X": BLUE_B, "L": YELLOW,"C": RED},
        )
        z_sqrt_R2_XL_XC.move_to(z_sqrt_R2X2.get_center())
        align_by_tex(z_sqrt_R2_XL_XC, eq_V_IZ, "=")
        z_sqrt_R2_XL_XC.fix_in_frame()
        self.play(Transform(z_def_line, z_sqrt_R2_XL_XC), run_time=1.5)  # ⏱️ t = 2:43.00
        self.wait(10)  # ⏱️ t = 2:44.50

        # --- 25. Rectangle around X_L; large rectangle to the right; Inductor heading + Resists changes in current ---
        # z_def_line may be a VGroup after Transform; get part from the Tex and match position to on-screen equation
        z_eq_ref = z_sqrt_R2_XL_XC.copy().move_to(z_def_line.get_center())
        part_X_L = z_eq_ref.get_part_by_tex("X_L")
        rect_X_L = SurroundingRectangle(part_X_L, color=YELLOW, buff=0.06, stroke_width=2)
        rect_X_L.fix_in_frame()
        box_L_right = np.array([2.5, 2.8, 0])
        box_L_width = 4.0
        box_L_height = 1.75
        large_rect_L = Rectangle(
            width=box_L_width,
            height=box_L_height,
            stroke_color=YELLOW,
            stroke_width=2,
            fill_opacity=0,
        ).move_to(box_L_right)
        large_rect_L.fix_in_frame()
        inductor_heading = Tex(r"\text{Inductor}", font_size=40, color=WHITE)
        inductor_heading.move_to(large_rect_L.get_top() + DOWN * 0.25)
        inductor_heading.fix_in_frame()
        underline_L = Underline(inductor_heading)
        underline_L.fix_in_frame()
        resists_current_text = TexText("Resists changes in current", font_size=28, color=WHITE,t2c={"current":RED_A})
        resists_current_text.next_to(underline_L, DOWN, buff=0.15)
        resists_current_text.fix_in_frame()

        self.play(ShowCreation(rect_X_L), ShowCreation(large_rect_L), run_time=1.5)  # ⏱️ t = 2:54.50
        self.play(DrawBorderThenFill(inductor_heading), ShowCreation(underline_L), run_time=1)  # ⏱️ t = 2:56.00
        self.play(FadeIn(resists_current_text), run_time=1)  # ⏱️ t = 2:57.00
        self.wait(2)  # ⏱️ t = 2:58.00

        # Frequency to max then back to min (same as before)
        dummy_L1 = Dot().set_opacity(0)
        self.add(dummy_L1)
        self.play(UpdateFromAlphaFunc(dummy_L1, sweep_omega_up, run_time=6))  # ⏱️ t = 3:00.00
        self.remove(dummy_L1)
        self.wait(0.5)  # ⏱️ t = 3:06.00
        dummy_L2 = Dot().set_opacity(0)
        self.add(dummy_L2)
        self.play(UpdateFromAlphaFunc(dummy_L2, sweep_omega_down, run_time=6))  # ⏱️ t = 3:06.50
        self.remove(dummy_L2)
        self.wait(9)  # ⏱️ t = 3:12.50

        eq_X_L = Tex(r"X_L = \omega L", font_size=32, color=WHITE, t2c={"X": BLUE_B, r"\omega": WHITE, "L": YELLOW,"C": RED})
        eq_X_L.next_to(resists_current_text, DOWN, buff=0.15)
        eq_X_L.fix_in_frame()
        self.play(FadeIn(eq_X_L), run_time=2)  # ⏱️ t = 3:21.50
        self.wait(1.0)  # ⏱️ t = 3:23.50

        # --- 26. Rectangle around X_C (different colour); large rectangle below first; Capacitor + Resists voltage; freq sweep; X_C = 1/(ωC) ---
        part_X_C = z_eq_ref.get_part_by_tex("X_C")
        rect_X_C = SurroundingRectangle(part_X_C, color=RED, buff=0.06, stroke_width=2)
        rect_X_C.fix_in_frame()
        box_C_center = np.array([2.5, 0.9, 0])
        large_rect_C = Rectangle(
            width=box_L_width,
            height=box_L_height,
            stroke_color=RED,
            stroke_width=2,
            fill_opacity=0,
        ).move_to(box_C_center)
        large_rect_C.fix_in_frame()
        capacitor_heading = Tex(r"\text{Capacitor}", font_size=40, color=WHITE)
        capacitor_heading.move_to(large_rect_C.get_top() + DOWN * 0.25)
        capacitor_heading.fix_in_frame()
        underline_C = Underline(capacitor_heading,buff=0.07)
        underline_C.fix_in_frame()
        resists_voltage_text = TexText("Resists changes in voltage", font_size=28, color=WHITE,t2c={"voltage":TEAL})
        resists_voltage_text.next_to(underline_C, DOWN, buff=0.15)
        resists_voltage_text.fix_in_frame()
        self.wait(6)  # ⏱️ t = 3:24.50
        self.play(ShowCreation(rect_X_C), ShowCreation(large_rect_C), run_time=1.5)  # ⏱️ t = 3:30.50
        self.play(FadeIn(capacitor_heading), ShowCreation(underline_C), run_time=1)  # ⏱️ t = 3:32.00
        self.wait(1.5)  # ⏱️ t = 3:33.00
        self.play(FadeIn(resists_voltage_text), run_time=1)  # ⏱️ t = 3:34.50
        self.wait(5)  # ⏱️ t = 3:35.50

        dummy_C1 = Dot().set_opacity(0)
        self.add(dummy_C1)
        self.play(UpdateFromAlphaFunc(dummy_C1, sweep_omega_up, run_time=6))  # ⏱️ t = 3:40.50
        self.remove(dummy_C1)
        self.wait(0.5)  # ⏱️ t = 3:46.50
        dummy_C2 = Dot().set_opacity(0)
        self.add(dummy_C2)
        self.play(UpdateFromAlphaFunc(dummy_C2, sweep_omega_down, run_time=6))  # ⏱️ t = 3:47.00
        self.remove(dummy_C2)
        self.wait(10.5)  # ⏱️ t = 3:53.00

        eq_X_C = Tex(r"X_C = \frac{1}{\omega C}", font_size=32, color=WHITE, t2c={"X": BLUE_B, r"\omega": WHITE, "L": YELLOW,"C": RED})
        eq_X_C.next_to(resists_voltage_text, DOWN, buff=0.1)
        eq_X_C.fix_in_frame()
        self.play(FadeIn(eq_X_C), run_time=2)  # ⏱️ t = 4:03.50
        self.wait(4.5)  # ⏱️ t = 4:05.50

        # --- 27. FlashAround X_L and X_C equations; fade out boxes and extra text; move X_L, X_C below Z equation ---
        self.play(
            FlashAround(eq_X_L, color=BLUE_B, buff=0.08, run_time=2),
            FlashAround(eq_X_C, color=TEAL, buff=0.08, run_time=2),
        )  # ⏱️ t = 4:10.00
        self.wait(0.5)  # ⏱️ t = 4:12.00
        to_fade_boxes = VGroup(
            rect_X_L, rect_X_C, large_rect_L, large_rect_C,
            inductor_heading, underline_L, resists_current_text,
            capacitor_heading, underline_C, resists_voltage_text,
        )
        self.play(FadeOut(to_fade_boxes), run_time=1)  # ⏱️ t = 4:12.50
        # self.wait(0.2)
        # Move X_L and X_C equations in line below Z equation
        eq_X_L.generate_target()
        eq_X_L.target.next_to(z_def_line, DOWN, buff=0.3).align_to(z_def_line, LEFT)
        eq_X_C.generate_target()
        eq_X_C.target.next_to(eq_X_L.target, RIGHT, buff=0.8)
        self.play(MoveToTarget(eq_X_L), MoveToTarget(eq_X_C), run_time=1)  # ⏱️ t = 4:13.50
        self.wait(1.0)  # ⏱️ t = 4:14.50

        # --- 28. X vs ω graph above |I| vs ω; same size; plot X(ω), then X_L(ω) and X_C(ω) with labels ---
        graph_center_X = np.array([graph_center_I[0], graph_center_I[1] + graph_height_I + 0.35, 0])
        axes_X = Axes(
            x_range=[0, omega_max, 0.5],
            y_range=[0, 1.5, 0.5],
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
        axes_X.move_to(graph_center_X)
        axes_X.fix_in_frame()
        omega_label_X = Tex(r"\omega", font_size=32, color=WHITE).next_to(axes_X.x_axis.get_end(), DOWN, buff=0.08)
        omega_label_X.fix_in_frame()
        X_axis_label = Tex(r"|X|", font_size=32, color=WHITE,t2c={"X":BLUE_B}).next_to(axes_X.y_axis.get_end(), LEFT, buff=0.08)
        X_axis_label.fix_in_frame()
        self.play(DrawBorderThenFill(axes_X), FadeIn(omega_label_X), FadeIn(X_axis_label), run_time=2)  # ⏱️ t = 4:15.50
        # self.wait(0.5)

        def X_reactance(omega):
            if omega < 0.05:
                return 0.0
            return np.abs(omega * L_rlc - 1.0 / (omega * C_rlc))

        curve_X = axes_X.get_graph(X_reactance, x_range=[omega_min, omega_max, 0.08], color=BLUE_B, stroke_width=4)
        curve_X.fix_in_frame()
        self.play(ShowCreation(curve_X), run_time=1.5)  # ⏱️ t = 4:17.50
        self.wait(1)  # ⏱️ t = 4:19.00

        def X_L_func(omega):
            return omega * L_rlc

        def X_C_func(omega):
            if omega < 0.05:
                return 2.0
            return 1.0 / (omega * C_rlc)

        curve_X_L = axes_X.get_graph(X_L_func, x_range=[omega_min, omega_max, 0.08], color=YELLOW, stroke_width=3)
        curve_X_C = axes_X.get_graph(X_C_func, x_range=[omega_min, omega_max, 0.08], color=RED, stroke_width=3)
        curve_X_L.fix_in_frame()
        curve_X_C.fix_in_frame()
        label_X_L = Tex(r"X_L", font_size=28, t2c = {"X":BLUE_B,"L": YELLOW,"C": RED}).next_to(curve_X_L.get_end(), RIGHT, buff=0.1)
        label_X_C = Tex(r"X_C", font_size=28, t2c = {"X":BLUE_B,"L": YELLOW,"C": RED}).next_to(curve_X_C.get_end(), RIGHT, buff=0.1)
        label_X_L.fix_in_frame()
        label_X_C.fix_in_frame()
        self.play(ShowCreation(curve_X_L), ShowCreation(curve_X_C), FadeIn(label_X_L), FadeIn(label_X_C), run_time=2)  # ⏱️ t = 4:20.00
        self.wait(1.0)  # ⏱️ t = 4:22.00

        # --- 29. Glowdot and line on reactance curve; frequency animation (max, min, then resonant) ---
        current_omega = omega_tracker.get_value()
        glowdot_X = GlowDot(radius=0.1, color=YELLOW, glow_factor=2.0)
        glowdot_X.move_to(axes_X.coords_to_point(current_omega, X_reactance(current_omega)))
        glowdot_X.fix_in_frame()
        vert_line_X = Line(
            axes_X.coords_to_point(current_omega, 0),
            axes_X.coords_to_point(current_omega, X_reactance(current_omega)),
            stroke_color=WHITE,
            stroke_width=2,
        )
        vert_line_X.fix_in_frame()
        self.play(FadeIn(glowdot_X), FadeIn(vert_line_X), run_time=1)  # ⏱️ t = 4:23.00
        # self.wait(0.5)
        run_sweep=4

        def sweep_omega_up_with_X(mob, alpha):
            om = omega_min + (omega_max - omega_min) * alpha
            omega_tracker.set_value(om)
            pt_I = axes_I.coords_to_point(om, I_mag_func(om))
            glowdot_I.move_to(pt_I)
            vert_line_I.put_start_and_end_on(axes_I.coords_to_point(om, 0), pt_I)
            pt_X = axes_X.coords_to_point(om, X_reactance(om))
            glowdot_X.move_to(pt_X)
            vert_line_X.put_start_and_end_on(axes_X.coords_to_point(om, 0), pt_X)

        def sweep_omega_down_with_X(mob, alpha):
            om = omega_max + (omega_min - omega_max) * alpha
            omega_tracker.set_value(om)
            pt_I = axes_I.coords_to_point(om, I_mag_func(om))
            glowdot_I.move_to(pt_I)
            vert_line_I.put_start_and_end_on(axes_I.coords_to_point(om, 0), pt_I)
            pt_X = axes_X.coords_to_point(om, X_reactance(om))
            glowdot_X.move_to(pt_X)
            vert_line_X.put_start_and_end_on(axes_X.coords_to_point(om, 0), pt_X)

        omega_res = 1.0 / np.sqrt(L_rlc * C_rlc)

        def sweep_omega_res_to_max(mob, alpha):
            om = omega_res + (omega_max - omega_res) * alpha
            omega_tracker.set_value(om)
            pt_I = axes_I.coords_to_point(om, I_mag_func(om))
            glowdot_I.move_to(pt_I)
            vert_line_I.put_start_and_end_on(axes_I.coords_to_point(om, 0), pt_I)
            pt_X = axes_X.coords_to_point(om, X_reactance(om))
            glowdot_X.move_to(pt_X)
            vert_line_X.put_start_and_end_on(axes_X.coords_to_point(om, 0), pt_X)

        def sweep_omega_to_resonant(mob, alpha):
            om = omega_min + (omega_res - omega_min) * alpha
            omega_tracker.set_value(om)
            pt_I = axes_I.coords_to_point(om, I_mag_func(om))
            glowdot_I.move_to(pt_I)
            vert_line_I.put_start_and_end_on(axes_I.coords_to_point(om, 0), pt_I)
            pt_X = axes_X.coords_to_point(om, X_reactance(om))
            glowdot_X.move_to(pt_X)
            vert_line_X.put_start_and_end_on(axes_X.coords_to_point(om, 0), pt_X)

        dummy = Dot().set_opacity(0)
        self.add(dummy)
        self.play(UpdateFromAlphaFunc(dummy, sweep_omega_up_with_X, run_time=4))  # ⏱️ t = 4:24.00
        self.remove(dummy)
        dummy = Dot().set_opacity(0)
        self.add(dummy)
        self.play(UpdateFromAlphaFunc(dummy, sweep_omega_down_with_X, run_time=4))  # ⏱️ t = 4:28.00
        self.remove(dummy)
        dummy = Dot().set_opacity(0)
        self.add(dummy)
        self.play(UpdateFromAlphaFunc(dummy, sweep_omega_to_resonant, run_time=4))  # ⏱️ t = 4:32.00
        self.remove(dummy)
        self.wait(7.5)  # ⏱️ t = 4:36.00

        # --- 29b. FlashAround Z equation; dashed line at resonance on |I| graph; then tick + ω_0 and Resonant Frequency on both graphs ---
        self.play(FlashAround(z_def_line, color=GOLD, buff=0.08, run_time=2))  # ⏱️ t = 4:43.50
        self.wait(2)  # ⏱️ t = 4:45.50

        # Horizontal dashed line at resonant |I| on the |I| vs ω graph (tangent at peak)
        I_at_res = I_mag_func(omega_res)
        dash_start_I = axes_I.coords_to_point(omega_min, I_at_res)
        dash_end_I = axes_I.coords_to_point(omega_max, I_at_res)
        dashed_line_res_I = DashedLine(dash_start_I, dash_end_I, dash_length=0.15, color=YELLOW, stroke_width=2)
        dashed_line_res_I.fix_in_frame()
        self.play(FadeIn(dashed_line_res_I), run_time=1.5)  # ⏱️ t = 4:47.50
        self.wait(1.0)  # ⏱️ t = 4:49.00
        self.play(FadeOut(dashed_line_res_I), run_time=1.5)  # ⏱️ t = 4:50.00
        self.wait(4)  # ⏱️ t = 4:51.50

        # Tick at ω_res on both graphs with label ω_0 below; "Resonant Frequency" to the right of ω_0 on X graph
        tick_height = 0.1
        tick_I = Line(
            axes_I.coords_to_point(omega_res, 0),
            axes_I.coords_to_point(omega_res, -tick_height),
            stroke_color=WHITE,
            stroke_width=2,
        )
        tick_I.fix_in_frame()
        tick_X = Line(
            axes_X.coords_to_point(omega_res, 0),
            axes_X.coords_to_point(omega_res, -tick_height),
            stroke_color=WHITE,
            stroke_width=2,
        )
        tick_X.fix_in_frame()
        omega_0_label_I = Tex(r"\omega_0", font_size=36, color=WHITE).next_to(axes_I.coords_to_point(omega_res, 0), DOWN, buff=0.2)
        omega_0_label_I.fix_in_frame()
        omega_0_label_X = Tex(r"\omega_0", font_size=36, color=WHITE).next_to(axes_X.coords_to_point(omega_res, 0), DOWN, buff=0.2)
        omega_0_label_X.fix_in_frame()
        resonant_freq_label = TexText("Resonant Frequency", font_size=28, color=YELLOW).next_to(omega_0_label_X, RIGHT, buff=0.35)
        resonant_freq_label.fix_in_frame()
        self.play(ShowCreation(tick_I), ShowCreation(tick_X), FadeIn(omega_0_label_I), FadeIn(omega_0_label_X), run_time=1.5)  # ⏱️ t = 4:55.50
        self.play(FadeIn(resonant_freq_label), run_time=1.5)  # ⏱️ t = 4:57.00
        self.wait(8.5)  # ⏱️ t = 4:58.50


        # --- 30. Power curve on V,I vs t graph; y-axis V,I,P; omega sweep max, min, resonant ---
        # Update y-axis label to V, I, P
        vi_label_vi_new = Tex(
            r"V,\;I,\;P",
            font_size=32,
            color=WHITE,
            t2c={"V": TEAL, "I": RED_A, "P": GREEN},
        ).next_to(axes_vi.y_axis.get_end(), LEFT, buff=0.12)
        vi_label_vi_new.fix_in_frame()
        vi_label_vi_new.move_to(vi_label_vi.get_center())
        self.play(Transform(vi_label_vi, vi_label_vi_new), FadeOut(curve_X_L), FadeOut(curve_X_C), FadeOut(label_X_L), FadeOut(label_X_C), run_time=1)  # ⏱️ t = 5:07.00
        # self.wait(0.2)

        # P(t) = V(t)*I(t) for RLC: V(t)=V_0 sin(ωt), I(t)=I_0 sin(ωt+φ) => P(t)=V_0 I_0 sin(ωt) sin(ωt+φ)
        def get_power_curve():
            om = omega_tracker.get_value()
            I0 = I_0_omega(om)
            ph = phi_omega(om)
            return axes_vi.get_graph(
                lambda t: V_0_rlc * np.sin(om * t) * I0 * np.sin(om * t + ph),
                x_range=[0, 2 * PI, 0.25],
                color=GREEN,
                stroke_width=4,
            ).fix_in_frame()

        # Animate in a static power curve at current ω, then replace with updater version
        om_now = omega_tracker.get_value()
        I0_now = I_0_omega(om_now)
        ph_now = phi_omega(om_now)
        power_curve_vi_initial = axes_vi.get_graph(
            lambda t: V_0_rlc * np.sin(om_now * t) * I0_now * np.sin(om_now * t + ph_now),
            x_range=[0, 2 * PI],
            color=GREEN,
            stroke_width=4,
        )
        power_curve_vi_initial.fix_in_frame()
        self.add(power_curve_vi_initial)
        self.play(ShowCreation(power_curve_vi_initial), run_time=1.5)  # ⏱️ t = 5:08.00
        self.remove(power_curve_vi_initial)
        power_curve_vi = always_redraw(get_power_curve)
        self.add(power_curve_vi)
        # self.wait(0.3)
        self.wait(3.5)  # ⏱️ t = 5:09.50

        # Omega from resonant to max (slowly); V, I, P and all glowdots update
        dummy_p1 = Dot().set_opacity(0)
        self.add(dummy_p1)
        self.play(UpdateFromAlphaFunc(dummy_p1, sweep_omega_res_to_max, run_time=4))  # ⏱️ t = 5:13.00
        self.remove(dummy_p1)
        self.wait(1)  # ⏱️ t = 5:17.00
        # Omega to min
        dummy_p2 = Dot().set_opacity(0)
        self.add(dummy_p2)
        self.play(UpdateFromAlphaFunc(dummy_p2, sweep_omega_down_with_X, run_time=4))  # ⏱️ t = 5:18.00
        self.remove(dummy_p2)
        self.wait(1)  # ⏱️ t = 5:22.00
        # Omega back to resonant
        dummy_p3 = Dot().set_opacity(0)
        self.add(dummy_p3)
        self.play(UpdateFromAlphaFunc(dummy_p3, sweep_omega_to_resonant, run_time=4))  # ⏱️ t = 5:23.00
        self.remove(dummy_p3)
        self.wait(3.5)  # ⏱️ t = 5:27.00

        # --- 31. Text above V,I vs t graph: Capacitor/Electric Field <==> Energy <==> Inductor/Magnetic Field; long pause; fade out ---
        above_graph = axes_vi.get_top() + UP * 0.8
        cap_label = TexText("Capacitor\\\\Electric Field", font_size=28, color=WHITE)
        cap_label.move_to(above_graph + LEFT * 1.5)
        cap_label.fix_in_frame()
        leftright_arrow = Tex(r"\Leftrightarrow", font_size=72, color=WHITE)
        leftright_arrow.move_to(above_graph)
        leftright_arrow.fix_in_frame()
        energy_label = Tex(r"\text{Energy}", font_size=28, color=YELLOW)
        energy_label.next_to(leftright_arrow, UP, buff=0.15)
        energy_label.fix_in_frame()
        ind_label = TexText("Inductor\\\\Magnetic Field", font_size=28, color=WHITE)
        ind_label.move_to(above_graph + RIGHT * 1.5)
        ind_label.fix_in_frame()
        self.play(
            FadeIn(cap_label),
            FadeIn(leftright_arrow),
            FadeIn(energy_label),
            FadeIn(ind_label),
            run_time=1.5,
        )  # ⏱️ t = 5:30.50
        self.wait(3.0)  # ⏱️ t = 5:32.00
        energy_cap_ind_group = VGroup(cap_label, leftright_arrow, energy_label, ind_label)
        self.wait(23.5)  # ⏱️ t = 5:35.00
        self.play(FadeOut(energy_cap_ind_group), run_time=1.5)  # ⏱️ t = 5:58.50
        # self.wait(0.5)

        # --- 32. Fade out equations, V/I/P curves, resonant text; multi-frequency voltages then superposition; Resistor vs RLC current ---
        equations_ul = VGroup(eq_V_IZ, z_def_line, eq_X_L, eq_X_C)
        # curves_left = VGroup(voltage_curve_vi, current_curve_vi, power_curve_vi)
        voltage_curve_vi_final = voltage_curve_vi.copy()
        current_curve_vi_final = current_curve_vi.copy()
        power_curve_vi_final = power_curve_vi.copy()
        self.add(voltage_curve_vi_final,current_curve_vi_final,power_curve_vi_final)
        self.remove(voltage_curve_vi,current_curve_vi,power_curve_vi)
        self.play(
            FadeOut(equations_ul),
            FadeOut(voltage_curve_vi_final),
            FadeOut(current_curve_vi_final),
            FadeOut(power_curve_vi_final),
            FadeOut(resonant_freq_label),
            run_time=1.5,
        )  # ⏱️ t = 6:00.00
        self.wait(1.5)  # ⏱️ t = 6:01.50

        # Five sine components: one at resonance ω₀, others off-resonance; comparable amplitudes → messy input
        # ω₀ = 2π (f₀ = 1), so resonance is clearly visible when we filter
        omega_0_res = 2 * PI
        # (frequency ratio, amplitude): 0.3ω₀, 0.55ω₀, 1.0ω₀, 1.6ω₀, 2.3ω₀
        freq_ratios = [0.3, 0.55, 1.0, 1.6, 2.3]
        V_amps = [1.0, 0.7, 1.0, 0.8, 0.5]
        omega_freqs = np.array([r * omega_0_res for r in freq_ratios])
        voltage_multi = []
        for i in range(len(omega_freqs)):
            om = omega_freqs[i]
            amp = V_amps[i]
            curve = axes_vi.get_graph(
                lambda t, o=om, a=amp: a * np.sin(o * t),
                x_range=[0, 2 * PI],
                color=TEAL,
                stroke_width=3,
            )
            curve.fix_in_frame()
            voltage_multi.append(curve)
            self.play(FadeIn(curve), run_time=1.2)  # ⏱️ t = 6:03.00
            self.wait(0.8)  # ⏱️ t = 6:04.20
        # self.wait(8.0) #REMOVE LATER

        # V(t) = sin(0.3ω₀ t) + 0.7 sin(0.55ω₀ t) + sin(ω₀ t) + 0.8 sin(1.6ω₀ t) + 0.5 sin(2.3ω₀ t); scale to fit axes
        def V_super(t):
            return sum(V_amps[k] * np.sin(omega_freqs[k] * t) for k in range(len(omega_freqs)))

        t_vals = np.linspace(0, 2 * PI, 200)
        super_vals = np.array([V_super(t) for t in t_vals])
        super_max = np.max(np.abs(super_vals))
        scale_super = 1.0 / super_max if super_max > 0.01 else 1.0  # scale to fit in [-1.2, 1.2]

        def V_super_scaled(t):
            return V_super(t) * scale_super

        superposition_curve = axes_vi.get_graph(
            V_super_scaled,
            x_range=[0, 2 * PI],
            color=TEAL,
            stroke_width=4,
        )
        superposition_curve.fix_in_frame()
        radio_antenna_text = TexText(r"Radio Antenna",font_size=42).next_to(superposition_curve,UP,buff=0.5)
        radio_antenna_text_ul = Underline(radio_antenna_text,buff=0.1)
        self.play(*[FadeOut(c) for c in voltage_multi], run_time=1)  # ⏱️ t = 6:05.00
        self.play(DrawBorderThenFill(radio_antenna_text),ShowCreation(radio_antenna_text_ul), ShowCreation(superposition_curve), run_time=2.0)  # ⏱️ t = 6:06.00
        self.wait(4)  # ⏱️ t = 6:08.00

        # Fade out the two right graphs entirely; fade in "Resistor Circuit" (with underline) above the left graph, then resistive current
        right_graphs_group = Group(
            axes_I,
            axes_X,
            resonance_curve,
            curve_X,
            glowdot_I,
            vert_line_I,
            glowdot_X,
            vert_line_X,
            tick_I,
            tick_X,
            omega_0_label_I,
            omega_0_label_X,
            omega_axis_label,
            I_mag_label,
            omega_label_X,
            X_axis_label,
        )
        self.play(FadeOut(right_graphs_group), run_time=1.0)  # ⏱️ t = 6:12.00
        # self.wait(0.3)

        resistor_title = Tex(r"\text{Resistor Circuit}", font_size=36, color=WHITE)
        resistor_title.move_to(axes_vi.get_top() + UP * 0.5)
        resistor_title.fix_in_frame()
        underline_resistor = Underline(resistor_title)
        underline_resistor.fix_in_frame()
        self.play(FadeOut(radio_antenna_text),FadeOut(radio_antenna_text_ul),FadeIn(resistor_title), ShowCreation(underline_resistor), run_time=1)  # ⏱️ t = 6:13.00
        # Resistive current I(t) = V_super(t)/R: same shape as voltage for resistor
        R_resistor = 1.0
        current_resistor_curve = axes_vi.get_graph(
            lambda t: V_super_scaled(t) / R_resistor,
            x_range=[0, 2 * PI],
            color=RED_A,
            stroke_width=4,
        )
        current_resistor_curve.fix_in_frame()
        self.wait(2)  # ⏱️ t = 6:14.00
        self.play(ShowCreation(current_resistor_curve), run_time=1.5)  # ⏱️ t = 6:16.00
        self.wait(1.5)  # ⏱️ t = 6:17.50

        # RLC at resonance ω₀ = 2π: L=1, C=1/(4π²), R=0.3 → high Q ≈ 20, narrow peak; current extracts resonant component
        R_rlc2 = 0.3
        L_rlc2 = 1.0
        C_rlc2 = 1.0 / (omega_0_res ** 2)  # 1/(4π²) so ω₀ = 1/√(LC) = 2π

        def Z_mag_omega2(omega):
            if omega < 0.05:
                return 1e6
            X2 = omega * L_rlc2 - 1.0 / (omega * C_rlc2)
            return np.sqrt(R_rlc2 ** 2 + X2 ** 2)

        def phi_omega2(omega):
            if omega < 0.05:
                return 0.0
            X2 = omega * L_rlc2 - 1.0 / (omega * C_rlc2)
            return np.arctan(X2 / R_rlc2)  # tan φ = X/R → I ∝ sin(ωt − φ)

        # I(t) = Σ_k (V_k/|Z(ω_k)|) sin(ω_k t − φ_k); V_k from V_amps (input has comparable amplitudes)
        n_f = len(omega_freqs)
        comp_amps = np.array([V_amps[k] / Z_mag_omega2(omega_freqs[k]) for k in range(n_f)])
        comp_phases = np.array([phi_omega2(omega_freqs[k]) for k in range(n_f)])

        def I_rlc_super(t):
            return np.sum([comp_amps[i] * np.sin(omega_freqs[i] * t - comp_phases[i]) for i in range(n_f)])

        I_rlc_vals = np.array([I_rlc_super(t) for t in t_vals])
        I_rlc_max = np.max(np.abs(I_rlc_vals))
        scale_I_rlc = 1.0 / I_rlc_max if I_rlc_max > 0.01 else 1.0

        def I_rlc_super_scaled(t):
            return I_rlc_super(t) * scale_I_rlc

        rlc_title = Tex(r"\text{RLC circuit}", font_size=36, color=WHITE)
        rlc_title.move_to(resistor_title.get_center())
        rlc_title.fix_in_frame()
        underline_rlc = Underline(rlc_title)
        underline_rlc.fix_in_frame()
        current_rlc_curve_copy = axes_vi.get_graph(
            I_rlc_super_scaled,
            x_range=[0, 2 * PI],
            color=RED_A,
            stroke_width=4,
        )
        current_rlc_curve_copy.fix_in_frame()
        self.wait(2.5)  # ⏱️ t = 6:19.00
        self.play(FadeOut(current_resistor_curve), run_time=1)  # ⏱️ t = 6:21.50
        self.play(
            Transform(resistor_title, rlc_title),
            Transform(underline_resistor, underline_rlc),
            run_time=1,
        )  # ⏱️ t = 6:22.50
        self.play(ShowCreation(current_rlc_curve_copy), run_time=1.5)  # ⏱️ t = 6:23.50
        self.wait(1.0)  # ⏱️ t = 6:25.00

        # Remake |I| vs ω and X vs ω axes for the new RLC (ω₀=2π, R=0.3, L=1, C=1/(4π²)) so curves and peak are visible
        def X_reactance2(omega):
            if omega < 0.05:
                return 0.0
            return np.abs(omega * L_rlc2 - 1.0 / (omega * C_rlc2))

        def I_mag_func2(omega):
            if omega < 0.05:
                return 0.0
            return 1.0 / Z_mag_omega2(omega)

        omega_min_2 = 0.5
        omega_max_2 = 7.5  # includes ω₀ = 2π ≈ 6.28; peak |I| = 1/R ≈ 3.33, so y up to 4
        # X(ω) = |ωL - 1/(ωC)|; over [0.5, 7.5] reaches ~0 at ω₀ and grows toward edges; cap y for visibility
        X_sample = [X_reactance2(om) for om in np.linspace(omega_min_2, omega_max_2, 50)]
        X_max_2 = min(np.max(X_sample), 50)  # cap so axis isn't huge; 50 shows shape well

        axes_I2 = Axes(
            x_range=[0, omega_max_2*1.5, 1],
            y_range=[0, 7, 1],  # 7 so peak 1/R visible when R is varied down to ~0.15
            width=graph_width_I*1.25,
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
            x_range=[0, omega_max_2*1.5, 1],
            y_range=[0, X_max_2, max(1, X_max_2 // 5)],
            width=graph_width_I*1.25,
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

        resonance_curve2_copy = axes_I2.get_graph(
            I_mag_func2,
            x_range=[omega_min_2, omega_max_2*1.5, 0.08],
            color=RED_A,
            stroke_width=4,
        )
        resonance_curve2_copy.fix_in_frame()
        curve_X2_copy = axes_X2.get_graph(
            X_reactance2,
            x_range=[omega_min_2, omega_max_2*1.5, 0.08],
            color=BLUE_B,
            stroke_width=4,
        )
        curve_X2_copy.fix_in_frame()
        self.wait(26)  # ⏱️ t = 6:26.00
        self.play(
            FadeIn(axes_I2),
            FadeIn(axes_X2),
            FadeIn(omega_axis_label2),
            FadeIn(I_mag_label2),
            FadeIn(omega_label_X2),
            FadeIn(X_axis_label2),
            run_time=1.5,
        )  # ⏱️ t = 6:52.00
        # self.wait(0.5)
        self.play(ShowCreation(resonance_curve2_copy), ShowCreation(curve_X2_copy), run_time=1.5)  # ⏱️ t = 6:53.50
        self.wait(30)  # ⏱️ t = 6:55.00

        # --- 33. Fade out RLC heading; three horizontal R, C, L sliders (upper left); curves and ω₀ update with sliders ---
        self.play(FadeOut(resistor_title), FadeOut(underline_resistor), run_time=1)  # ⏱️ t = 7:25.00
        # self.wait(0.2)

        # Parameter ranges (initial = current R_rlc2, L_rlc2, C_rlc2)
        R_init, R_min, R_max = R_rlc2, 0.15, 0.8
        C_init, C_min, C_max = C_rlc2, 0.01, 0.05
        L_init, L_min, L_max = L_rlc2, 0.5, 2.0
        R_tracker = ValueTracker(R_init)
        C_tracker = ValueTracker(C_init)
        L_tracker = ValueTracker(L_init)

        # Slider geometry: upper left quadrant; horizontal sliders stacked
        slider_left_x = -4.8
        slider_right_x = -2.4
        slider_width = slider_right_x - slider_left_x
        slider_y_R = 2.2
        slider_y_C = 1.35
        slider_y_L = 0.5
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
            label = TexText(label_text, font_size=28, color=WHITE)
            label.next_to(line, LEFT, buff=0.25)
            label.fix_in_frame()
            return VGroup(line, ticks, block, label), block

        slider_R_group, block_R = make_horizontal_slider(slider_y_R, "Resistance", R_tracker, R_min, R_max)
        slider_C_group, block_C = make_horizontal_slider(slider_y_C, "Capacitance", C_tracker, C_min, C_max)
        slider_L_group, block_L = make_horizontal_slider(slider_y_L, "Inductance", L_tracker, L_min, L_max)
        self.play(
            FadeIn(slider_R_group),
            FadeIn(slider_C_group),
            FadeIn(slider_L_group),
            run_time=1.5,
        )  # ⏱️ t = 7:26.00
        self.add(block_R, block_C, block_L)
        # self.wait(0.3)

        # Current I(t) on axes_vi: depends on R, L, C via Z and φ for each ω in omega_freqs; scale to fit
        def get_Z_mag(omega, R, L, C):
            if omega < 0.05:
                return 1e6
            X = omega * L - 1.0 / (omega * C)
            return np.sqrt(R ** 2 + X ** 2)

        def get_phi(omega, R, L, C):
            if omega < 0.05:
                return 0.0
            X = omega * L - 1.0 / (omega * C)
            return np.arctan(X / R)

        def get_current_curve_vi():
            R = R_tracker.get_value()
            L = L_tracker.get_value()
            C = C_tracker.get_value()
            n_f = len(omega_freqs)
            comp_amps = np.array([V_amps[k] / get_Z_mag(omega_freqs[k], R, L, C) for k in range(n_f)])
            comp_phases = np.array([get_phi(omega_freqs[k], R, L, C) for k in range(n_f)])

            def I_t(t):
                return np.sum([comp_amps[i] * np.sin(omega_freqs[i] * t - comp_phases[i]) for i in range(n_f)])

            t_sample = np.linspace(0, 2 * PI, 150)
            I_vals = np.array([I_t(tt) for tt in t_sample])
            I_max = np.max(np.abs(I_vals))
            scale = 1.0 / I_max if I_max > 0.01 else 1.0

            def I_scaled(t):
                return I_t(t) * scale

            return axes_vi.get_graph(
                I_scaled,
                x_range=[0, 2 * PI, 0.25],
                color=RED_A,
                stroke_width=4,
            ).fix_in_frame()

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
                x_range=[omega_min_2, omega_max_2*1.5, 0.08],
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
                x_range=[omega_min_2, omega_max_2*1.5, 0.08],
                color=BLUE_B,
                stroke_width=4,
            ).fix_in_frame()

        def get_omega_0():
            L = L_tracker.get_value()
            C = C_tracker.get_value()
            if L <= 0 or C <= 0:
                return omega_min_2
            return 1.0 / np.sqrt(L * C)

        tick_height_2 = 0.08

        def get_tick_I():
            om0 = get_omega_0()
            om0 = np.clip(om0, omega_min_2, omega_max_2*1.5)
            return Line(
                axes_I2.coords_to_point(om0, 0),
                axes_I2.coords_to_point(om0, -tick_height_2),
                stroke_color=WHITE,
                stroke_width=2,
            ).fix_in_frame()

        def get_tick_X():
            om0 = get_omega_0()
            om0 = np.clip(om0, omega_min_2, omega_max_2*1.5)
            return Line(
                axes_X2.coords_to_point(om0, 0),
                axes_X2.coords_to_point(om0, -tick_height_2),
                stroke_color=WHITE,
                stroke_width=2,
            ).fix_in_frame()

        # Omega_0 labels: create Tex once, updater only moves (avoids expensive Tex rebuild every frame)
        omega_0_label_I2 = Tex(r"\omega_0", font_size=32, color=WHITE)
        omega_0_label_I2.fix_in_frame()

        def update_omega_0_label_I_r1(mob):
            om0 = np.clip(get_omega_0(), omega_min_2, omega_max_2 * 1.5)
            pt = axes_I2.coords_to_point(om0, 0)
            mob.move_to(pt + (tick_height_2 + 0.2) * DOWN)

        omega_0_label_I2.add_updater(update_omega_0_label_I_r1)
        update_omega_0_label_I_r1(omega_0_label_I2)

        omega_0_label_X2 = Tex(r"\omega_0", font_size=32, color=WHITE)
        omega_0_label_X2.fix_in_frame()

        def update_omega_0_label_X_r1(mob):
            om0 = np.clip(get_omega_0(), omega_min_2, omega_max_2 * 1.5)
            pt = axes_X2.coords_to_point(om0, 0)
            mob.move_to(pt + (tick_height_2 + 0.2) * DOWN)

        omega_0_label_X2.add_updater(update_omega_0_label_X_r1)
        update_omega_0_label_X_r1(omega_0_label_X2)

        current_rlc_curve = always_redraw(get_current_curve_vi)
        resonance_curve2 = always_redraw(get_resonance_curve_I)
        curve_X2 = always_redraw(get_reactance_curve_X)
        tick_omega0_I = always_redraw(get_tick_I)
        tick_omega0_X = always_redraw(get_tick_X)
        omega_0_label_I2_copy = omega_0_label_I2.copy()
        omega_0_label_X2_copy = omega_0_label_X2.copy()
        tick_omega0_I_copy = tick_omega0_I.copy()
        tick_omega0_X_copy = tick_omega0_X.copy()
        self.wait(4.5)  # ⏱️ t = 7:27.50
        self.play(FadeIn(omega_0_label_I2_copy),FadeIn(omega_0_label_X2_copy),FadeIn(tick_omega0_I_copy),FadeIn(tick_omega0_X_copy))  # ⏱️ t = 7:32.00
        self.add(current_rlc_curve, resonance_curve2, curve_X2, tick_omega0_I, tick_omega0_X, omega_0_label_I2, omega_0_label_X2)
        self.remove(current_rlc_curve_copy,resonance_curve2_copy,curve_X2_copy, omega_0_label_I2_copy,omega_0_label_X2_copy,tick_omega0_I_copy,tick_omega0_X_copy)

        # Animate R: max -> min -> initial
        self.play(R_tracker.animate.set_value(R_max), run_time=4.0)  # ⏱️ t = 7:33.00
        self.wait(0.5)  # ⏱️ t = 7:37.00
        self.play(R_tracker.animate.set_value(R_min), run_time=4.0)  # ⏱️ t = 7:37.50
        self.wait(0.5)  # ⏱️ t = 7:41.50
        self.play(R_tracker.animate.set_value(R_init), run_time=2.0)  # ⏱️ t = 7:42.00
        self.wait(1)  # ⏱️ t = 7:44.00

        # Animate C: max -> min -> initial
        self.play(C_tracker.animate.set_value(C_max), run_time=4.0)  # ⏱️ t = 7:45.00
        self.wait(0.5)  # ⏱️ t = 7:49.00
        self.play(C_tracker.animate.set_value(C_min), run_time=4.0)  # ⏱️ t = 7:49.50
        self.wait(0.5)  # ⏱️ t = 7:53.50
        self.play(C_tracker.animate.set_value(C_init), run_time=2.0)  # ⏱️ t = 7:54.00
        self.wait(3)  # ⏱️ t = 7:56.00

        # Animate L: max -> min -> initial
        self.play(L_tracker.animate.set_value(L_max), run_time=4.0)  # ⏱️ t = 7:59.00
        self.wait(0.5)  # ⏱️ t = 8:03.00
        self.play(L_tracker.animate.set_value(L_min), run_time=4.0)  # ⏱️ t = 8:03.50
        self.wait(0.5)  # ⏱️ t = 8:07.50
        self.play(L_tracker.animate.set_value(L_init), run_time=2.0)  # ⏱️ t = 8:08.00
        self.wait(1)  # ⏱️ t = 8:10.00
        self.play(C_tracker.animate.set_value(C_max), run_time=3.0)  # ⏱️ t = 8:11.00
        self.wait(1)  # ⏱️ t = 8:14.00
        self.play(C_tracker.animate.set_value(C_init), run_time=3.0)  # ⏱️ t = 8:15.00
        self.wait(21.5)  # ⏱️ t = 8:18.00

        current_rlc_curve_copy = current_rlc_curve.copy()
        resonance_curve2_copy = resonance_curve2.copy()
        curve_X2_copy = curve_X2.copy()
        tick_omega0_I_copy = tick_omega0_I.copy()
        tick_omega0_X_copy = tick_omega0_X.copy()
        omega_0_label_I2_copy = omega_0_label_I2.copy()
        omega_0_label_X2_copy = omega_0_label_X2.copy()


        self.add(current_rlc_curve_copy,resonance_curve2_copy,curve_X2_copy,tick_omega0_I_copy,tick_omega0_X_copy,omega_0_label_I2_copy,omega_0_label_X2_copy)
        self.remove(current_rlc_curve,resonance_curve2,curve_X2,tick_omega0_I,tick_omega0_X,omega_0_label_I2,omega_0_label_X2)

        outro_group = list(self.mobjects)
        self.play(*(FadeOut(mob) for mob in outro_group), run_time=2.0)  # ⏱️ t = 8:39.50



class Resonance2(Scene):
    """X vs ω and |I| vs ω graphs (shifted right), R/C/L sliders in a box (bottom left),
    equations top left; C, L, L, R slider animations; then half-power measure line and labels."""
    def construct(self):
        # --- Parameters (same as previous scene) ---
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_7_Resonance/audio/Resonance2.mp3')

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
                x_range=[omega_min_2, omega_max_2, 0.08],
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
                x_range=[omega_min_2, omega_max_2, 0.08],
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

        # Omega_0 labels: create Tex once, updater only moves (avoids expensive Tex rebuild every frame)
        omega_0_label_I2 = Tex(r"\omega_0", font_size=32, color=WHITE)
        omega_0_label_I2.fix_in_frame()

        def update_omega_0_label_I(mob):
            om0 = np.clip(get_omega_0_val(), omega_min_2, omega_max_2)
            pt = axes_I2.coords_to_point(om0, 0)
            mob.move_to(pt + (tick_height_2 + 0.2) * DOWN)

        omega_0_label_I2.add_updater(update_omega_0_label_I)
        update_omega_0_label_I(omega_0_label_I2)

        omega_0_label_X2 = Tex(r"\omega_0", font_size=32, color=WHITE)
        omega_0_label_X2.fix_in_frame()

        def update_omega_0_label_X(mob):
            om0 = np.clip(get_omega_0_val(), omega_min_2, omega_max_2)
            pt = axes_X2.coords_to_point(om0, 0)
            mob.move_to(pt + (tick_height_2 + 0.2) * DOWN)

        omega_0_label_X2.add_updater(update_omega_0_label_X)
        update_omega_0_label_X(omega_0_label_X2)

        resonance_curve2 = always_redraw(get_resonance_curve_I)
        curve_X2 = always_redraw(get_reactance_curve_X)
        tick_omega0_I = always_redraw(get_tick_I)
        tick_omega0_X = always_redraw(get_tick_X)


        resonance_curve2_copy = resonance_curve2.copy()
        curve_X2_copy = curve_X2.copy()
        tick_omega0_I_copy = tick_omega0_I.copy()
        tick_omega0_X_copy = tick_omega0_X.copy()
        omega_0_label_I2_copy = omega_0_label_I2.copy()
        omega_0_label_X2_copy = omega_0_label_X2.copy()



        self.play(
            FadeIn(axes_I2),
            FadeIn(axes_X2),
            FadeIn(omega_axis_label2),
            FadeIn(I_mag_label2),
            FadeIn(omega_label_X2),
            FadeIn(X_axis_label2),
            FadeIn(resonance_curve2_copy),
            FadeIn(curve_X2_copy),
            FadeIn(tick_omega0_I_copy),
            FadeIn(tick_omega0_X_copy),
            FadeIn(omega_0_label_I2_copy),
            FadeIn(omega_0_label_X2_copy),
            run_time=1.5,
        )  # ⏱️ t = 0:00.00

        self.add(resonance_curve2, curve_X2, tick_omega0_I, tick_omega0_X, omega_0_label_I2, omega_0_label_X2)
        self.remove(resonance_curve2_copy,curve_X2_copy,tick_omega0_I_copy,tick_omega0_X_copy,omega_0_label_I2_copy,omega_0_label_X2_copy)

        # self.wait(0.5)

        # --- Sliders at bottom left with surrounding rectangle ---
        slider_left_x = -5
        slider_right_x = -2.2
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
        slider_box.move_to(np.array([(slider_left_x + slider_right_x) / 2 , (slider_y_R + slider_y_L) / 2, 0]))
        slider_box.fix_in_frame()

        # self.play(FadeIn(slider_box), run_time=0.5)
        self.play(
            FadeIn(slider_R_group),
            FadeIn(slider_C_group),
            FadeIn(slider_L_group),
            run_time=1.0,
        )  # ⏱️ t = 0:01.50
        self.add(block_R, block_C, block_L)
        self.wait(1)  # ⏱️ t = 0:02.50

        # --- Equations top left: X = X_L - X_C; At resonance: X_L = X_C; ω₀ L = 1/(ω₀ C); ω₀ = 1/√(LC) ---
        eq_anchor = np.array([-5.5, 2.9, 0])
        eq_X = Tex(r"X = X_L - X_C", font_size=36, color=WHITE, t2c={"X": BLUE_B, "L": YELLOW, "C": RED})
        eq_X.move_to(eq_anchor)
        eq_X.shift(RIGHT * eq_X.get_width() / 2)
        eq_X.fix_in_frame()
        self.play(FadeIn(eq_X), run_time=1)  # ⏱️ t = 0:03.50
        self.wait(4.5)  # ⏱️ t = 0:04.50

        at_res_text = TexText("At resonance:", font_size=32, color=WHITE)
        at_res_text.next_to(eq_X, DOWN, buff=0.4).shift(1.5*LEFT)
        # at_res_text.align_to(eq_X, LEFT)
        at_res_text.fix_in_frame()
        eq_XL_XC = Tex(r"X_L = X_C", font_size=36, color=WHITE, t2c={"X": BLUE_B, "L": YELLOW, "C": RED})
        eq_XL_XC.next_to(at_res_text, RIGHT, buff=0.2)
        # align_by_tex(eq_XL_XC, eq_X, "=")
        eq_XL_XC.fix_in_frame()
        self.play(FadeIn(at_res_text), run_time=1.5)  # ⏱️ t = 0:09.00
        self.play(FadeIn(eq_XL_XC), run_time=1.5)  # ⏱️ t = 0:10.50

        self.wait(6)  # ⏱️ t = 0:12.00

        eq_omegaL = Tex(r"\omega_0 L = \frac{1}{\omega_0 C}", font_size=36, color=WHITE, t2c={"L": YELLOW, "C": RED})
        eq_omegaL.next_to(at_res_text, DOWN, buff=0.25)
        align_by_tex(eq_omegaL, eq_X, "=")
        eq_omegaL.fix_in_frame()
        self.play(FadeIn(eq_omegaL), run_time=1)  # ⏱️ t = 0:18.00
        self.wait(5.5)  # ⏱️ t = 0:19.00

        eq_omega0 = Tex(r"\omega_0 = \frac{1}{\sqrt{LC}}", font_size=36, color=WHITE, t2c={"L": YELLOW, "C": RED})
        eq_omega0.next_to(eq_omegaL, DOWN, buff=0.25)
        align_by_tex(eq_omega0, eq_X, "=")
        eq_omega0.fix_in_frame()
        self.play(FadeIn(eq_omega0), run_time=1)  # ⏱️ t = 0:24.50
        self.wait(15.5)  # ⏱️ t = 0:25.50

        # --- Animate C: max -> min -> initial ---
        self.play(C_tracker.animate.set_value(C_max), run_time=2.0)  # ⏱️ t = 0:41.00
        # self.wait(0.5)
        self.play(C_tracker.animate.set_value(C_min), run_time=2.0)  # ⏱️ t = 0:43.00
        # self.wait(0.5)
        self.play(C_tracker.animate.set_value(C_init), run_time=1.5)  # ⏱️ t = 0:45.00
        self.wait(0.5)  # ⏱️ t = 0:46.50

        # --- Animate L: max -> min -> initial ---
        self.play(L_tracker.animate.set_value(L_max), run_time=2.0)  # ⏱️ t = 0:47.00
        # self.wait(0.5)
        self.play(L_tracker.animate.set_value(L_min), run_time=2.0)  # ⏱️ t = 0:49.00
        # self.wait(0.5)
        self.play(L_tracker.animate.set_value(L_init), run_time=1.5)  # ⏱️ t = 0:51.00
        self.wait(8.0)  # ⏱️ t = 0:52.50

        # --- Same again with L ---
        self.play(L_tracker.animate.set_value(L_max), run_time=2.0)  # ⏱️ t = 1:00.50
        # self.wait(0.5)
        self.play(L_tracker.animate.set_value(L_min), run_time=2.0)  # ⏱️ t = 1:02.50
        # self.wait(0.5)
        self.play(L_tracker.animate.set_value(L_init), run_time=1.5)  # ⏱️ t = 1:04.50
        self.wait(1.5)  # ⏱️ t = 1:06.00

        # --- Fade out left text except ω₀ = 1/√(LC); move it to top; fade in "Resonant Frequency" subtitle ---
        self.play(
            FadeOut(eq_X),
            FadeOut(at_res_text),
            FadeOut(eq_XL_XC),
            FadeOut(eq_omegaL),
            run_time=1,
        )  # ⏱️ t = 1:07.50
        # self.wait(0.5)
        eq_omega0_target = np.array([-4.25, 2.75, 0])
        resonant_freq_subtitle = TexText(r"\underline{Resonant Frequency}", font_size=28, color=YELLOW)
        resonant_freq_subtitle.fix_in_frame()
        self.play(eq_omega0.animate.move_to(eq_omega0_target), run_time=1)  # ⏱️ t = 1:08.50
        resonant_freq_subtitle.next_to(eq_omega0, UP, buff=0.2)
        self.wait(3)  # ⏱️ t = 1:09.50
        self.play(FadeIn(resonant_freq_subtitle), run_time=1)  # ⏱️ t = 1:12.50
        self.wait(1.5)  # ⏱️ t = 1:13.50

        # --- Animate R: max -> min -> initial ---
        self.play(R_tracker.animate.set_value(R_max), run_time=4.0)  # ⏱️ t = 1:15.00
        self.wait(1)  # ⏱️ t = 1:19.00
        self.play(R_tracker.animate.set_value(R_min), run_time=4.0)  # ⏱️ t = 1:20.00
        self.wait(1)  # ⏱️ t = 1:24.00
        self.play(R_tracker.animate.set_value(R_init), run_time=3)  # ⏱️ t = 1:25.00
        self.wait(2.0)  # ⏱️ t = 1:28.00

        # --- Fade out entire reactance plot (copy always_redraw mobjects, add copies, remove updaters, fade out copies + axes) ---
        curve_X2_snap = curve_X2.copy()
        tick_omega0_X_snap = tick_omega0_X.copy()
        omega_0_label_X2_snap = omega_0_label_X2.copy()
        self.add(curve_X2_snap, tick_omega0_X_snap, omega_0_label_X2_snap)
        self.remove(curve_X2, tick_omega0_X, omega_0_label_X2)
        self.play(
            FadeOut(curve_X2_snap),
            FadeOut(tick_omega0_X_snap),
            FadeOut(omega_0_label_X2_snap),
            FadeOut(axes_X2),
            FadeOut(omega_label_X2),
            FadeOut(X_axis_label2),
            run_time=1.0,
        )  # ⏱️ t = 1:30.00
        # self.wait(0.3)

        # --- Scale up |I| vs ω by 1.75 in lower right: copy I updaters out, remove them, fade out axes/labels; create big axes; add new updaters ---
        resonance_curve2_snap = resonance_curve2.copy()
        tick_omega0_I_snap = tick_omega0_I.copy()
        omega_0_label_I2_snap = omega_0_label_I2.copy()
        self.add(resonance_curve2_snap, tick_omega0_I_snap, omega_0_label_I2_snap)
        self.remove(resonance_curve2, tick_omega0_I, omega_0_label_I2)
        self.play(
            FadeOut(resonance_curve2_snap),
            FadeOut(tick_omega0_I_snap),
            FadeOut(omega_0_label_I2_snap),
            FadeOut(axes_I2),
            FadeOut(omega_axis_label2),
            FadeOut(I_mag_label2),
            run_time=1.0,
        )  # ⏱️ t = 1:31.00
        # self.wait(0.2)

        # Enlarged |I| vs ω graph in lower right (scale 1.75); sliders now drive only this plot
        scale_I = 1.75
        graph_center_I_big = np.array([2.5, -1, 0])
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

        resonance_curve2 = always_redraw(get_resonance_curve_I)
        tick_omega0_I = always_redraw(get_tick_I)
        omega_0_label_I2 = Tex(r"\omega_0", font_size=32, color=WHITE)
        omega_0_label_I2.fix_in_frame()

        def update_omega_0_label_I_big(mob):
            om0 = np.clip(get_omega_0_val(), omega_min_2, omega_max_2)
            pt = axes_I2.coords_to_point(om0, 0)
            mob.move_to(pt + (tick_height_2 + 0.2) * DOWN)

        omega_0_label_I2.add_updater(update_omega_0_label_I_big)
        update_omega_0_label_I_big(omega_0_label_I2)
        self.play(
            FadeIn(axes_I2),
            FadeIn(omega_axis_label2),
            FadeIn(I_mag_label2),
            run_time=1.0,
        )  # ⏱️ t = 1:32.00
        resonance_curve2_copy = resonance_curve2.copy()
        tick_omega0_I_copy = tick_omega0_I.copy()
        omega_0_label_I2_copy = omega_0_label_I2.copy()
        self.play(ShowCreation(resonance_curve2_copy), FadeIn(tick_omega0_I_copy), FadeIn(omega_0_label_I2_copy))  # ⏱️ t = 1:33.00
        self.add(resonance_curve2,tick_omega0_I,omega_0_label_I2)
        self.remove(resonance_curve2_copy,tick_omega0_I_copy,omega_0_label_I2_copy)

        self.wait(0.5)  # ⏱️ t = 1:34.00

        # --- Half-power: I_{P/2} = I_max/√2; find ω₁, ω₂ where |I|(ω) = I_max/√2 (uses enlarged |I| axes) ---
        R = R_tracker.get_value()
        L = L_tracker.get_value()
        C = C_tracker.get_value()
        I_max = 1.0 / R
        I_P2 = I_max / np.sqrt(2)

        def I_mag_at(omega):
            if omega < 0.05:
                return 0.0
            return 1.0 / get_Z_mag(omega, R, L, C)

        om_vals = np.linspace(omega_min_2, omega_max_2, 200)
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
        measure_line = MeasureLine(pt1_I, pt2_I, stroke_color=YELLOW, stroke_width=3).set_color(YELLOW)
        measure_line.fix_in_frame()
        delta_omega_label = Tex(r"\Delta \omega", font_size=32, color=YELLOW)
        delta_omega_label.next_to(measure_line.get_center(), UP, buff=0.15).shift(0.3*RIGHT)
        delta_omega_label.fix_in_frame()
        self.wait(2)  # ⏱️ t = 1:34.50
        self.play(ShowCreation(measure_line), run_time=1)  # ⏱️ t = 1:36.50
        self.play(FadeIn(delta_omega_label), run_time=1)  # ⏱️ t = 1:37.50
        self.wait(4)  # ⏱️ t = 1:38.50

        # Y-axis tick at I_P2 with label I_{P/2}
        y_axis_start = axes_I2.coords_to_point(0, 0)
        y_axis_end = axes_I2.y_axis.get_end()
        tick_I_P2_len = 0.12
        pt_I_P2 = axes_I2.coords_to_point(0, I_P2)
        tick_I_P2 = Line(
            pt_I_P2,
            pt_I_P2 - tick_I_P2_len * RIGHT,
            stroke_color=YELLOW,
            stroke_width=2,
        )
        tick_I_P2.fix_in_frame()
        label_I_P2 = Tex(r"I_{P/2}", font_size=28, color=YELLOW,t2c={"I":RED_A, "P":GREEN})
        label_I_P2.next_to(tick_I_P2, LEFT, buff=0.08)
        label_I_P2.fix_in_frame()
        self.play(ShowCreation(tick_I_P2), FadeIn(label_I_P2), run_time=1)  # ⏱️ t = 1:42.50
        self.wait(14.5)  # ⏱️ t = 1:43.50
        self.play(FlashAround(label_I_P2),run_time=1.5)  # ⏱️ t = 1:58.00
        self.wait(2)  # ⏱️ t = 1:59.50
        # Vertical lines from (ω₁, I_P2) and (ω₂, I_P2) down to x-axis
        pt_omega1_bottom = axes_I2.coords_to_point(omega_1, 0)
        pt_omega2_bottom = axes_I2.coords_to_point(omega_2, 0)
        vert_1 = Line(pt1_I, pt_omega1_bottom, stroke_color=WHITE, stroke_width=1.5)
        vert_2 = Line(pt2_I, pt_omega2_bottom, stroke_color=WHITE, stroke_width=1.5)
        vert_1.fix_in_frame()
        vert_2.fix_in_frame()
        omega_1_label = Tex(r"\omega_1", font_size=28, color=WHITE)
        omega_1_label.next_to(pt_omega1_bottom, UP, buff=0.05).shift(LEFT*0.2)
        omega_1_label.fix_in_frame()
        omega_2_label = Tex(r"\omega_2", font_size=28, color=WHITE)
        omega_2_label.next_to(pt_omega2_bottom, UP, buff=0.05).shift(RIGHT*0.2)
        omega_2_label.fix_in_frame()

        self.play(ShowCreation(vert_1), ShowCreation(vert_2), run_time=1)  # ⏱️ t = 2:01.50
        self.play(FadeIn(omega_1_label), FadeIn(omega_2_label), run_time=1)  # ⏱️ t = 2:02.50
        self.wait(10.5)  # ⏱️ t = 2:03.50

        # --- Power and half-power algebra (top left) ---
        P_max_eq = Tex(
            r"P_{\max} = I_{\mathrm{RMS}}^2 R",
            font_size=32,
            color=WHITE,
            t2c={"I": RED_A, "R": PURPLE_A,"P":GREEN},
        )
        P_max_eq[7].set_color(WHITE)
        P_max_eq.next_to(eq_omega0, DOWN, buff=0.3)
        # P_max_eq.align_to(eq_omega0, LEFT)
        P_max_eq.fix_in_frame()
        align_by_tex(P_max_eq,eq_omega0,"=")
        self.play(FadeIn(P_max_eq), run_time=1)  # ⏱️ t = 2:14.00
        self.wait(4.5)  # ⏱️ t = 2:15.00

        # Y-axis tick at I_RMS at the peak of |I|(ω)
        R_now = R_tracker.get_value()
        L_now = L_tracker.get_value()
        C_now = C_tracker.get_value()
        omega0_now = get_omega_0_val()
        I_max_now = 1.0 / get_Z_mag(omega0_now, R_now, L_now, C_now)
        I_RMS = I_max_now  # interpret |I|(ω) as RMS magnitude
        pt_I_RMS = axes_I2.coords_to_point(0, I_RMS)
        tick_I_RMS_len = 0.12
        tick_I_RMS = Line(
            pt_I_RMS,
            pt_I_RMS - tick_I_RMS_len * RIGHT,
            stroke_color=WHITE,
            stroke_width=2,
        )
        tick_I_RMS.fix_in_frame()
        label_I_RMS = Tex(
            r"I_{\mathrm{RMS}}",
            font_size=28,
            color=WHITE,
            t2c={"I": RED_A},
        )
        label_I_RMS.next_to(tick_I_RMS, LEFT, buff=0.08)
        label_I_RMS.fix_in_frame()
        self.play(ShowCreation(tick_I_RMS), FadeIn(label_I_RMS), run_time=1)  # ⏱️ t = 2:19.50
        self.wait(3)  # ⏱️ t = 2:20.50

        eq_half1 = Tex(
            r"\frac{1}{2} P_{\max} = \frac{1}{2} I_{\mathrm{RMS}}^2 R",
            font_size=32,
            color=WHITE,
            t2c={"I": RED_A, "R": PURPLE_A,"P":GREEN},
        )
        eq_half1[13].set_color(WHITE)
        eq_half1.next_to(P_max_eq, DOWN, buff=0.25)
        # eq_half1.align_to(P_max_eq, LEFT)
        align_by_tex(eq_half1,eq_omega0,"=")
        eq_half1.fix_in_frame()
        self.wait(5)  # ⏱️ t = 2:23.50
        self.play(FadeIn(eq_half1), run_time=1.5)  # ⏱️ t = 2:28.50
        self.wait(0.5)  # ⏱️ t = 2:30.00

        eq_half2 = Tex(
            r"P_{\text{max}/2} = \left( \frac{I_{\mathrm{RMS}}}{\sqrt{2}} \right)^2 R",
            font_size=32,
            color=WHITE,
            t2c={"I": RED_A, "R": PURPLE_A, "P":GREEN},
        )
        eq_half2[9].set_color(WHITE)
        eq_half2.next_to(eq_half1, DOWN, buff=0.25)
        align_by_tex(eq_half2,eq_omega0,"=")
        eq_half2.fix_in_frame()
        self.play(FadeIn(eq_half2), run_time=1)  # ⏱️ t = 2:30.50
        self.wait(1.5)  # ⏱️ t = 2:31.50

        eq_IP2 = Tex(
            r"I_{P/2} = \frac{I_{\mathrm{RMS}}}{\sqrt{2}}",
            font_size=32,
            color=WHITE,
            t2c={"I": RED_A, "R": PURPLE_A, "P":GREEN},
        )
        eq_IP2[6].set_color(WHITE)
        eq_IP2.next_to(eq_half2, DOWN, buff=0.25)
        # eq_IP2.align_to(P_max_eq, LEFT)
        align_by_tex(eq_IP2,eq_omega0,"=")
        eq_IP2.fix_in_frame()
        self.play(FadeIn(eq_IP2), run_time=1)  # ⏱️ t = 2:33.00
        # self.wait(0.5)

        # Transform I_{P/2} label on graph to I_RMS / sqrt(2)
        new_label_IP2 = Tex(
            r"\frac{I_{\mathrm{RMS}}}{\sqrt{2}}",
            font_size=28,
            color=YELLOW,
            t2c={"I": RED_A},
        )
        new_label_IP2.move_to(label_I_P2.get_center())
        new_label_IP2.fix_in_frame()
        self.play(FlashAround(label_I_P2))  # ⏱️ t = 2:34.00
        # self.play(Transform(label_I_P2, new_label_IP2), run_time=0.8)
        self.wait(0.5)  # ⏱️ t = 2:35.00

        # Fade out working except I_{P/2} = I_RMS/√2; move that line up under ω₀; add "Half-Power Current"
        self.play(FadeOut(P_max_eq), FadeOut(eq_half1), FadeOut(eq_half2), run_time=1)  # ⏱️ t = 2:35.50
        # self.wait(0.2)
        eq_IP2.generate_target()
        eq_IP2.target.next_to(eq_omega0, DOWN, buff=0.8)
        eq_IP2.target.align_to(eq_omega0, LEFT)
        # self.play(run_time=1)

        self.play(MoveToTarget(eq_IP2), run_time=1)  # ⏱️ t = 2:36.50
        half_power_subtitle = TexText(r"\underline{Half-Power Current:}", font_size=28, color=YELLOW)
        half_power_subtitle.next_to(eq_IP2, UP, buff=0.2)
        half_power_subtitle.fix_in_frame()

        self.play(FadeIn(half_power_subtitle),run_time=1)  # ⏱️ t = 2:37.50
        self.wait(0.5)  # ⏱️ t = 2:38.50

        # Quality factor Q = ω₀ / Δω
        eq_Q = Tex(
            r"Q = \frac{\omega_0}{\Delta \omega}",
            font_size=32,
            color=WHITE,
        )
        eq_Q.next_to(eq_IP2, DOWN, buff=1)
        # eq_Q.align_to(eq_IP2, LEFT)
        align_by_tex(eq_Q,eq_IP2,"=")
        eq_Q.fix_in_frame()
        self.play(FadeIn(eq_Q), run_time=1)  # ⏱️ t = 2:39.00
        QF_subtitle = TexText(r"\underline{Quality Factor:}", font_size=28, color=YELLOW)
        QF_subtitle.next_to(eq_Q, UP, buff=0.2)
        QF_subtitle.fix_in_frame()
        self.play(FadeIn(QF_subtitle), run_time=1)  # ⏱️ t = 2:40.00

        self.wait(18)  # ⏱️ t = 2:41.00

        # Fade out ω₁, ω₂ labels, their verticals, and I_RMS tick + label
        self.play(
            FadeOut(omega_1_label),
            FadeOut(omega_2_label),
            FadeOut(vert_1),
            FadeOut(vert_2),
            FadeOut(label_I_RMS),
            FadeOut(tick_I_RMS),
            run_time=1.5,
        )  # ⏱️ t = 2:59.00
        # self.wait(0.3)

        # Helpers for dynamic half-power quantities as R varies
        def get_Imax_and_IP2():
            R_loc = R_tracker.get_value()
            L_loc = L_tracker.get_value()
            C_loc = C_tracker.get_value()
            omega0_loc = get_omega_0_val()
            I_max_loc = 1.0 / get_Z_mag(omega0_loc, R_loc, L_loc, C_loc)
            I_P2_loc = I_max_loc / np.sqrt(2.0)
            return I_max_loc, I_P2_loc

        def get_half_power_points():
            R_loc = R_tracker.get_value()
            L_loc = L_tracker.get_value()
            C_loc = C_tracker.get_value()
            _, I_P2_loc = get_Imax_and_IP2()

            def I_mag_loc(omega):
                if omega < 0.05:
                    return 0.0
                return 1.0 / get_Z_mag(omega, R_loc, L_loc, C_loc)

            # Use the same extended omega range as the plotted curves (200 points for reliable half-power detection during slider moves)
            om_vals_loc = np.linspace(omega_min_2, omega_max_2 * 1.5, 200)
            I_vals_loc = np.array([I_mag_loc(om) for om in om_vals_loc])
            omega0_loc = get_omega_0_val()
            omega_1_loc = omega_min_2
            omega_2_loc = omega_max_2 * 1.5
            for i in range(len(om_vals_loc) - 1):
                if I_vals_loc[i] <= I_P2_loc <= I_vals_loc[i + 1] and om_vals_loc[i] < omega0_loc:
                    t_loc = (I_P2_loc - I_vals_loc[i]) / (I_vals_loc[i + 1] - I_vals_loc[i]) if I_vals_loc[i + 1] != I_vals_loc[i] else 0
                    omega_1_loc = om_vals_loc[i] + t_loc * (om_vals_loc[i + 1] - om_vals_loc[i])
                    break
            for i in range(len(om_vals_loc) - 1):
                if I_vals_loc[i] >= I_P2_loc >= I_vals_loc[i + 1] and om_vals_loc[i] >= omega0_loc:
                    t_loc = (I_vals_loc[i] - I_P2_loc) / (I_vals_loc[i] - I_vals_loc[i + 1]) if I_vals_loc[i] != I_vals_loc[i + 1] else 0
                    omega_2_loc = om_vals_loc[i] + t_loc * (om_vals_loc[i + 1] - om_vals_loc[i])
                    break
            return omega_1_loc, omega_2_loc, I_P2_loc

        # Replace static measure line, Δω label, and I_{P/2} tick/label with one VGroup + updater.
        # Measure line: use always_redraw so a fresh MeasureLine is created each frame (avoids
        # put_start_and_end_on on MeasureLine, which does not update correctly in this codebase).
        self.remove(measure_line, delta_omega_label, tick_I_P2, label_I_P2)
        omega_1_init, omega_2_init, I_P2_init = get_half_power_points()
        pt1_init = axes_I2.coords_to_point(omega_1_init, I_P2_init)
        pt2_init = axes_I2.coords_to_point(omega_2_init, I_P2_init)

        def get_measure_line_dyn():
            o1, o2, I_P2_loc = get_half_power_points()
            p1 = axes_I2.coords_to_point(o1, I_P2_loc)
            p2 = axes_I2.coords_to_point(o2, I_P2_loc)
            return MeasureLine(p1, p2, color=YELLOW, stroke_width=3).set_color(YELLOW).fix_in_frame()

        measure_line_dyn = always_redraw(get_measure_line_dyn)
        delta_omega_label_dyn = Tex(r"\Delta \omega", font_size=32, color=YELLOW)
        delta_omega_label_dyn.fix_in_frame()
        pt_tick_init = axes_I2.coords_to_point(0, I_P2_init)
        tick_I_P2_dyn = Line(pt_tick_init, pt_tick_init - tick_I_P2_len * RIGHT, stroke_color=YELLOW, stroke_width=2)
        tick_I_P2_dyn.fix_in_frame()
        label_I_P2_dyn = Tex(r"I_{P/2}", font_size=28, color=YELLOW, t2c={"I": RED_A, "P": GREEN})
        label_I_P2_dyn.fix_in_frame()

        def update_half_power_group(mob):
            omega_1_loc, omega_2_loc, I_P2_loc = get_half_power_points()
            pt1 = axes_I2.coords_to_point(omega_1_loc, I_P2_loc)
            pt2 = axes_I2.coords_to_point(omega_2_loc, I_P2_loc)
            # mob[0] is the measure line (always_redraw), updated by always_redraw; only update label and tick
            mob[1].move_to(0.5 * (pt1 + pt2) + 0.25 * UP + 0.3 * RIGHT)
            pt_tick = axes_I2.coords_to_point(0, I_P2_loc)
            mob[2].put_start_and_end_on(pt_tick, pt_tick - tick_I_P2_len * RIGHT)
            if len(mob) >= 4:
                mob[3].move_to(pt_tick - tick_I_P2_len * RIGHT + 0.35 * LEFT)

        half_power_group = VGroup(measure_line_dyn, delta_omega_label_dyn, tick_I_P2_dyn, label_I_P2_dyn)
        half_power_group.add_updater(update_half_power_group)
        update_half_power_group(half_power_group)
        self.add(half_power_group)
        # self.wait(0.3)

        # Vary resistance again: max -> min -> initial, with dynamic half-power bandwidth and I_{P/2}
        self.play(R_tracker.animate.set_value(R_max), run_time=2.0)  # ⏱️ t = 3:00.50
        # self.wait(0.5)
        self.play(R_tracker.animate.set_value(R_min), run_time=2.0)  # ⏱️ t = 3:02.50
        # self.wait(0.5)
        self.play(R_tracker.animate.set_value(R_init), run_time=1.5)  # ⏱️ t = 3:04.50
        # self.wait(1.0)
        self.wait(2)  # ⏱️ t = 3:06.00
        # --- Bandwidth section: fade out resonant/half-power headings and equations; "Bandwidth" at top ---
        self.play(
            FadeOut(resonant_freq_subtitle),
            FadeOut(eq_omega0),
            FadeOut(half_power_subtitle),
            FadeOut(eq_IP2),
            FadeOut(eq_Q),
            FadeOut(QF_subtitle),
            run_time=1,
        )  # ⏱️ t = 3:08.00
        # self.wait(2)
        bandwidth_heading = TexText(r"Bandwidth", font_size=36, color=YELLOW)
        bandwidth_heading.move_to(np.array([-4.25, 3.25, 0]))
        bandwidth_heading.fix_in_frame()
        bandwidth_heading_ul = Underline(bandwidth_heading)
        self.play(DrawBorderThenFill(bandwidth_heading),ShowCreation(bandwidth_heading_ul), run_time=1.5)  # ⏱️ t = 3:09.00
        # self.wait(0.5)

        # Fade out Q equation; fade in Δω = ω₂ - ω₁ and verticals + ω₁, ω₂ labels
        # self.play(, run_time=1)
        # self.wait(0.2)
        omega_1_now, omega_2_now, I_P2_now = get_half_power_points()
        pt1_now = axes_I2.coords_to_point(omega_1_now, I_P2_now)
        pt2_now = axes_I2.coords_to_point(omega_2_now, I_P2_now)
        pt_omega1_bot = axes_I2.coords_to_point(omega_1_now, 0)
        pt_omega2_bot = axes_I2.coords_to_point(omega_2_now, 0)
        vert_1_bw = Line(pt1_now, pt_omega1_bot, stroke_color=WHITE, stroke_width=1.5)
        vert_2_bw = Line(pt2_now, pt_omega2_bot, stroke_color=WHITE, stroke_width=1.5)
        vert_1_bw.fix_in_frame()
        vert_2_bw.fix_in_frame()
        omega_1_lab_bw = Tex(r"\omega_1", font_size=28, color=WHITE)
        omega_1_lab_bw.next_to(pt_omega1_bot, UP, buff=0.05).shift(LEFT * 0.2)
        omega_1_lab_bw.fix_in_frame()
        omega_2_lab_bw = Tex(r"\omega_2", font_size=28, color=WHITE)
        omega_2_lab_bw.next_to(pt_omega2_bot, UP, buff=0.05).shift(RIGHT * 0.2)
        omega_2_lab_bw.fix_in_frame()

        eq_delta_omega = Tex(
            r"\Delta \omega = \omega_2 - \omega_1",
            font_size=32,
            color=WHITE,
        )
        eq_delta_omega.next_to(bandwidth_heading_ul,DOWN,buff=0.2)
        eq_delta_omega.fix_in_frame()
        self.play(
            FadeIn(eq_delta_omega),
            FadeIn(vert_1_bw),
            FadeIn(vert_2_bw),
            FadeIn(omega_1_lab_bw),
            FadeIn(omega_2_lab_bw),
            run_time=1
        )  # ⏱️ t = 3:10.50
        self.wait(2)  # ⏱️ t = 3:11.50

        # FlashAround I_P/2 label on graph, then transform to I_RMS/√2 (label is half_power_group[3])
        label_I_P2_snap = half_power_group[3].copy()
        self.add(label_I_P2_snap)
        half_power_group.remove(half_power_group[3])
        self.play(FlashAround(label_I_P2_snap), run_time=1.5)  # ⏱️ t = 3:13.50
        label_IRMS_sqrt2 = Tex(
            r"\frac{I_{\mathrm{RMS}}}{\sqrt{2}}",
            font_size=28,
            color=YELLOW,
            t2c={"I": RED_A},
        )
        label_IRMS_sqrt2.move_to(label_I_P2_snap.get_center())
        label_IRMS_sqrt2.fix_in_frame()
        self.play(Transform(label_I_P2_snap, label_IRMS_sqrt2), run_time=1)  # ⏱️ t = 3:15.00
        self.remove(label_I_P2_snap)
        half_power_group.add(label_IRMS_sqrt2)
        self.wait(5)  # ⏱️ t = 3:16.00

        # Below Δω equation: I = V/Z, then I_{P/2} = V/√(R²+X²), then I_RMS = V/R
        eq_I_VZ = Tex(r"I = \frac{V}{Z}", font_size=32, color=WHITE, t2c={"I": RED_A, "V": TEAL, "Z": GOLD})
        eq_I_VZ.next_to(eq_delta_omega, DOWN, buff=0.3)
        # eq_I_VZ.align_to(eq_delta_omega, LEFT)
        eq_I_VZ.fix_in_frame()
        self.play(FadeIn(eq_I_VZ), run_time=1)  # ⏱️ t = 3:21.00
        self.wait(3)  # ⏱️ t = 3:22.00

        eq_IP2_VZ = Tex(
            r"I_{P/2} = \frac{V}{\sqrt{R^2 + X^2}}",
            font_size=32,
            color=WHITE,
            t2c={"I": RED_A, "V": TEAL, "R": PURPLE_A, "X": BLUE_B, "P":GREEN},
        )
        eq_IP2_VZ.next_to(eq_I_VZ, DOWN, buff=0.25)
        # eq_IP2_VZ.align_to(eq_delta_omega, LEFT)
        align_by_tex(eq_IP2_VZ,eq_I_VZ,"=")
        eq_IP2_VZ.fix_in_frame()
        self.play(FadeIn(eq_IP2_VZ), run_time=1)  # ⏱️ t = 3:25.00
        self.wait(12.5)  # ⏱️ t = 3:26.00

        eq_IRMS_VR = Tex(r"I_{\mathrm{RMS}} = \frac{V}{R}", font_size=32, color=WHITE, t2c={"I": RED_A, "V": TEAL, "R": PURPLE_A})
        eq_IRMS_VR.next_to(eq_IP2_VZ, DOWN, buff=0.25).shift(LEFT*0.7)
        eq_IRMS_VR[1].set_color(WHITE)
        # eq_IRMS_VR.align_to(eq_delta_omega, LEFT)
        # align_by_tex(eq_IRMS_VR,eq_I_VZ,"=")
        eq_IRMS_VR.fix_in_frame()
        self.play(FadeIn(eq_IRMS_VR), run_time=1)  # ⏱️ t = 3:38.50
        self.wait(9)  # ⏱️ t = 3:39.50

        # Transform I_RMS = V/R to (I_RMS/√2) = V/(√2 R)
        eq_IRMS_sqrt2 = Tex(
            r"\frac{I_{\mathrm{RMS}}}{\sqrt{2}} = \frac{V}{\sqrt{2} R}",
            font_size=32,
            color=WHITE,
            t2c={"I": RED_A, "V": TEAL, "R": PURPLE_A},
        )
        eq_IRMS_sqrt2[1].set_color(WHITE)
        eq_IRMS_sqrt2.move_to(eq_IRMS_VR.get_center()).shift(0.3*RIGHT)
        # align_by_tex(eq_IRMS_sqrt2,eq_IP2_VZ,"=")
        eq_IRMS_sqrt2.fix_in_frame()
        self.play(Transform(eq_IRMS_VR, eq_IRMS_sqrt2), run_time=1)  # ⏱️ t = 3:48.50
        self.wait(2)  # ⏱️ t = 3:49.50

        # Transform to I_{P/2} = V/(√2 R)
        eq_IP2_Vsqrt2R = Tex(
            r"I_{P/2} = \frac{V}{\sqrt{2} R}",
            font_size=32,
            color=WHITE,
            t2c={"I": RED_A, "V": TEAL, "R": PURPLE_A, "P":GREEN},
        )
        eq_IP2_Vsqrt2R.next_to(eq_IP2_VZ, DOWN, buff=0.25)
        # eq_IP2_Vsqrt2R.align_to(eq_delta_omega, LEFT)
        eq_IP2_Vsqrt2R.fix_in_frame()
        align_by_tex(eq_IP2_Vsqrt2R,eq_IP2_VZ,"=")
        self.play(Transform(eq_IRMS_VR, eq_IP2_Vsqrt2R), run_time=1)  # ⏱️ t = 3:51.50
        self.wait(4.5)  # ⏱️ t = 3:52.50

        # FlashAround both equations, fade both out, fade in V/(√2 R) = V/√(R²+X²)
        self.play(
            FlashAround(eq_IRMS_VR),
            FlashAround(eq_IP2_VZ),
            run_time=1.5,
        )  # ⏱️ t = 3:57.00
        eq_equal = Tex(
            r"\frac{V}{\sqrt{2} R} = \frac{V}{\sqrt{R^2 + X^2}}",
            font_size=32,
            color=WHITE,
            t2c={"V": TEAL, "R": PURPLE_A, "X": BLUE_B},
        )
        eq_equal.next_to(eq_I_VZ, DOWN, buff=0.25)
        # eq_equal.align_to(eq_delta_omega, LEFT)
        eq_equal.fix_in_frame()
        align_by_tex(eq_equal,eq_I_VZ,"=")
        self.play(FadeOut(eq_IRMS_VR), FadeOut(eq_IP2_VZ), FadeIn(eq_equal), run_time=1)  # ⏱️ t = 3:58.50
        # self.wait(2)

        # Horizontal red lines through V on each side
        line_V1 = line_V2 = None
        try:
            v_parts = eq_equal.get_parts_by_tex("V")
            v_parts = list(v_parts) if hasattr(v_parts, "__iter__") else [v_parts]
        except Exception:
            v_parts = []
        if len(v_parts) >= 2:
            v1_center = v_parts[0].get_center()
            v2_center = v_parts[1].get_center()
            stroke_w = 2
            line_V1 = Line(
                v1_center + 0.15 * LEFT,
                v1_center + 0.15 * RIGHT,
                stroke_color=RED,
                stroke_width=stroke_w,
            )
            line_V2 = Line(
                v2_center + 0.15 * LEFT,
                v2_center + 0.15 * RIGHT,
                stroke_color=RED,
                stroke_width=stroke_w,
            )
            line_V1.fix_in_frame()
            line_V2.fix_in_frame()
            self.play(ShowCreation(line_V1), ShowCreation(line_V2), run_time=0.7)  # ⏱️ t = 3:59.50
        # self.wait(0.5)

        # Fade out red lines simultaneously with transforming equation to √2 R = √(R² + X²)
        eq_sqrt2R = Tex(
            r"\sqrt{2} R = \sqrt{R^2 + X^2}",
            font_size=32,
            color=WHITE,
            t2c={"R": PURPLE_A, "X": BLUE_B},
        )
        eq_sqrt2R.move_to(eq_equal.get_center())
        align_by_tex(eq_sqrt2R,eq_equal,"=")
        # eq_sqrt2R.align_to(eq_equal, LEFT)

        eq_sqrt2R.fix_in_frame()
        # if line_V1 is not None and line_V2 is not None:
        self.play(
            Transform(eq_equal, eq_sqrt2R),
            FadeOut(line_V1),
            FadeOut(line_V2),
            run_time=0.8,
        )  # ⏱️ t = 4:00.20
        # else:
        #     self.play(Transform(eq_equal, eq_sqrt2R), run_time=0.8)
        self.wait(7)  # ⏱️ t = 4:01.00

        # Transform to R² = X²
        eq_R2_X2 = Tex(r"R^2 = X^2", font_size=32, color=WHITE, t2c={"R": PURPLE_A, "X": BLUE_B})
        eq_R2_X2.move_to(eq_equal.get_center())
        # eq_R2_X2.align_to(eq_equal, LEFT)
        align_by_tex(eq_R2_X2,eq_equal,"=")
        eq_R2_X2.fix_in_frame()
        self.play(Transform(eq_equal, eq_R2_X2), run_time=1)  # ⏱️ t = 4:08.00
        self.wait(1)  # ⏱️ t = 4:09.00

        # self.play(FlashAround(eq_equal), run_time=1.5)
        # self.wait(0.3)

        # Fade out all equations above except Bandwidth; shift R² = X² below Bandwidth
        self.play(
            FadeOut(eq_delta_omega),
            FadeOut(eq_I_VZ),
            FadeOut(vert_1_bw),
            FadeOut(vert_2_bw),
            FadeOut(omega_1_lab_bw),
            FadeOut(omega_2_lab_bw),
            run_time=1,
        )  # ⏱️ t = 4:10.00
        eq_equal.generate_target()
        eq_equal.target.next_to(bandwidth_heading, DOWN, buff=0.35)
        self.play(MoveToTarget(eq_equal), run_time=1)  # ⏱️ t = 4:11.00
        # self.wait(0.5)

        # --- True for ω₁,₂: FlashAround R²=X²; fade in "True for ω₁,₂" and verticals + ω₁, ω₂ labels ---
        bandwidth_heading_ul.fix_in_frame()
        # self.play(FlashAround(eq_equal), run_time=0.6)
        self.wait(1.5)  # ⏱️ t = 4:12.00
        true_for_text = TexText("True for $\\omega_{1,2}$", font_size=28, color=WHITE)
        true_for_text.next_to(eq_equal, DOWN, buff=0.25)
        align_by_tex(true_for_text, eq_equal, "=")
        true_for_text.fix_in_frame()
        omega_1_now2, omega_2_now2, _ = get_half_power_points()
        pt1_bw2 = axes_I2.coords_to_point(omega_1_now2, get_Imax_and_IP2()[1])
        pt2_bw2 = axes_I2.coords_to_point(omega_2_now2, get_Imax_and_IP2()[1])
        pt_om1_bot2 = axes_I2.coords_to_point(omega_1_now2, 0)
        pt_om2_bot2 = axes_I2.coords_to_point(omega_2_now2, 0)
        vert_1_bw2 = Line(pt1_bw2, pt_om1_bot2, stroke_color=WHITE, stroke_width=1.5)
        vert_2_bw2 = Line(pt2_bw2, pt_om2_bot2, stroke_color=WHITE, stroke_width=1.5)
        vert_1_bw2.fix_in_frame()
        vert_2_bw2.fix_in_frame()
        omega_1_lab_bw2 = Tex(r"\omega_1", font_size=28, color=WHITE).next_to(pt_om1_bot2, UP, buff=0.05).shift(LEFT * 0.2)
        omega_2_lab_bw2 = Tex(r"\omega_2", font_size=28, color=WHITE).next_to(pt_om2_bot2, UP, buff=0.05).shift(RIGHT * 0.2)
        omega_1_lab_bw2.fix_in_frame()
        omega_2_lab_bw2.fix_in_frame()
        self.play(
            FadeIn(true_for_text),
            FadeIn(vert_1_bw2),
            FadeIn(vert_2_bw2),
            FadeIn(omega_1_lab_bw2),
            FadeIn(omega_2_lab_bw2),
            run_time=1.5,
        )  # ⏱️ t = 4:13.50
        self.wait(0.5)  # ⏱️ t = 4:15.00
        self.play(
            FadeOut(omega_1_lab_bw2),
            FadeOut(omega_2_lab_bw2),
            FadeOut(vert_1_bw2),
            FadeOut(vert_2_bw2),
            FadeOut(true_for_text),
            run_time=1.5,
        )  # ⏱️ t = 4:15.50
        self.wait(0.5)  # ⏱️ t = 4:17.00

        # R² = (ωL - 1/(ωC))²; ±R = ωL - 1/(ωC); 0 = Lω² ∓ Rω - 1/C (align_by_tex for all)
        eq_R2_X2_exp = Tex(
            r"R^2 = \left( \omega L - \frac{1}{\omega C} \right)^2",
            font_size=30,
            color=WHITE,
            t2c={"R": PURPLE_A, "L": YELLOW, "C": RED},
        )
        eq_R2_X2_exp.next_to(eq_equal, DOWN, buff=0.25)
        align_by_tex(eq_R2_X2_exp, eq_equal, "=")
        eq_R2_X2_exp.fix_in_frame()
        self.play(FadeIn(eq_R2_X2_exp), run_time=1)  # ⏱️ t = 4:17.50
        self.wait(3.5)  # ⏱️ t = 4:18.50
        eq_pm_R = Tex(
            r"\pm R = \omega L - \frac{1}{\omega C}",
            font_size=30,
            color=WHITE,
            t2c={"R": PURPLE_A, "L": YELLOW, "C": RED},
        )
        eq_pm_R.next_to(eq_R2_X2_exp, DOWN, buff=0.2)
        align_by_tex(eq_pm_R, eq_equal, "=")
        eq_pm_R.fix_in_frame()
        self.play(FadeIn(eq_pm_R), run_time=1)  # ⏱️ t = 4:22.00
        self.wait(6)  # ⏱️ t = 4:23.00
        eq_quadratic = Tex(
            r"0 = L \omega^2 \mp R \omega - \frac{1}{C}",
            font_size=30,
            color=WHITE,
            t2c={"L": YELLOW, "R": PURPLE_A, "C": RED},
        )
        eq_quadratic.next_to(eq_pm_R, DOWN, buff=0.2)
        # align_by_tex(eq_quadratic, eq_equal, "=")
        eq_quadratic.fix_in_frame()
        self.play(FadeIn(eq_quadratic), run_time=1)  # ⏱️ t = 4:29.00
        self.wait(10.5)  # ⏱️ t = 4:30.00

        # Quadratic formula ω₁,₂ = (±R ± √(R² + 4L/C))/(2L) — show below quadratic first
        eq_quad_form = Tex(
            r"\omega_{1,2} = \frac{\pm R \pm \sqrt{R^2 + \frac{4L}{C}}}{2 L}",
            font_size=28,
            color=WHITE,
            t2c={"R": PURPLE_A, "L": YELLOW, "C": RED},
        )
        eq_quad_form.next_to(eq_quadratic, DOWN, buff=0.25)
        align_by_tex(eq_quad_form, eq_quadratic, "=")
        eq_quad_form.fix_in_frame()
        self.play(FadeIn(eq_quad_form), run_time=1)  # ⏱️ t = 4:40.50
        self.wait(4.5)  # ⏱️ t = 4:41.50

        # Fade out everything except the quadratic formula, then shift it up
        self.play(
            FadeOut(eq_equal),
            FadeOut(eq_R2_X2_exp),
            FadeOut(eq_pm_R),
            FadeOut(eq_quadratic),
            run_time=1,
        )  # ⏱️ t = 4:46.00
        eq_quad_form.generate_target()
        eq_quad_form.target.next_to(bandwidth_heading_ul, DOWN, buff=0.25)
        align_by_tex(eq_quad_form.target, eq_quad_form, "=")
        self.play(MoveToTarget(eq_quad_form), run_time=1)  # ⏱️ t = 4:47.00
        self.wait(2)  # ⏱️ t = 4:48.00

        # Fade out quadratic formula and fade in the four solutions in its place (no horizontal line)
        sol_pp = Tex(r"\omega_{1,2} = \frac{+ R + \sqrt{R^2 + \frac{4L}{C}}}{2 L}", font_size=24, color=WHITE, t2c={"R": PURPLE_A, "L": YELLOW, "C": RED})
        sol_pm = Tex(r"\omega_{1,2} = \frac{+ R - \sqrt{R^2 + \frac{4L}{C}}}{2 L}", font_size=24, color=WHITE, t2c={"R": PURPLE_A, "L": YELLOW, "C": RED})
        sol_mp = Tex(r"\omega_{1,2} = \frac{- R + \sqrt{R^2 + \frac{4L}{C}}}{2 L}", font_size=24, color=WHITE, t2c={"R": PURPLE_A, "L": YELLOW, "C": RED})
        sol_mm = Tex(r"\omega_{1,2} = \frac{- R - \sqrt{R^2 + \frac{4L}{C}}}{2 L}", font_size=24, color=WHITE, t2c={"R": PURPLE_A, "L": YELLOW, "C": RED})
        for s in (sol_pp, sol_pm, sol_mp, sol_mm):
            s.fix_in_frame()
        sol_pp.next_to(bandwidth_heading_ul, DOWN, buff=0.25)
        align_by_tex(sol_pp, eq_quad_form, "=")
        sol_pm.next_to(sol_pp, DOWN, buff=0.1)
        align_by_tex(sol_pm, eq_quad_form, "=")
        sol_mp.next_to(sol_pm, DOWN, buff=0.1)
        align_by_tex(sol_mp, eq_quad_form, "=")
        sol_mm.next_to(sol_mp, DOWN, buff=0.1)
        align_by_tex(sol_mm, eq_quad_form, "=")
        self.play(FadeOut(eq_quad_form), FadeIn(sol_pp), FadeIn(sol_pm), FadeIn(sol_mp), FadeIn(sol_mm), run_time=1.5)  # ⏱️ t = 4:50.00
        self.wait(8)  # ⏱️ t = 4:51.50

        # Two diagonal red lines: first through sol_mm only, then through sol_pm only (animate one after the other)
        diag_line_mm = Line(
            sol_mm.get_corner(UL) + 0.05 * UL,
            sol_mm.get_corner(DR) + 0.05 * DR,
            stroke_color=RED,
            stroke_width=2,
        )
        diag_line_mm.fix_in_frame()
        diag_line_pm = Line(
            sol_pm.get_corner(UL) + 0.05 * UL,
            sol_pm.get_corner(DR) + 0.05 * DR,
            stroke_color=RED,
            stroke_width=2,
        )
        diag_line_pm.fix_in_frame()
        self.play(ShowCreation(diag_line_mm), run_time=1)  # ⏱️ t = 4:59.50
        self.wait(2.5)  # ⏱️ t = 5:00.50
        self.play(ShowCreation(diag_line_pm), run_time=1)  # ⏱️ t = 5:03.00
        self.wait(7)  # ⏱️ t = 5:04.00
        self.play(
            FadeOut(sol_mm),
            FadeOut(sol_pm),
            FadeOut(diag_line_mm),
            FadeOut(diag_line_pm),
            run_time=1,
        )  # ⏱️ t = 5:11.00
        sol_pp.generate_target()
        sol_pp.target.next_to(bandwidth_heading_ul, DOWN, buff=0.25)
        align_by_tex(sol_pp.target, eq_quad_form, "=")
        sol_mp.generate_target()
        sol_mp.target.next_to(sol_pp.target, DOWN, buff=0.15)
        align_by_tex(sol_mp.target, eq_quad_form, "=")
        self.play(MoveToTarget(sol_pp), MoveToTarget(sol_mp), run_time=1)  # ⏱️ t = 5:12.00
        self.wait(4)  # ⏱️ t = 5:13.00

        # Second horizontal line, then Δω = ... - ... then Δω = R/L
        hline2 = Line(sol_pp.get_left() + 0.3 * LEFT, sol_pp.get_right() + 0.3 * RIGHT, stroke_color=WHITE, stroke_width=1)
        hline2.next_to(sol_mp, DOWN, buff=0.2)
        hline2.fix_in_frame()
        self.play(ShowCreation(hline2), run_time=1)  # ⏱️ t = 5:17.00
        eq_delta_exp = Tex(
            r"\Delta \omega = \frac{R + \sqrt{R^2 + \frac{4L}{C}}}{2 L} - \frac{- R + \sqrt{R^2 + \frac{4L}{C}}}{2 L}",
            font_size=24,
            color=WHITE,
            t2c={"R": PURPLE_A, "L": YELLOW, "C": RED},
        )
        eq_delta_exp.next_to(hline2, DOWN, buff=0.2)
        # align_by_tex(eq_delta_exp, eq_quad_form, "=")
        eq_delta_exp.fix_in_frame()
        self.play(FadeIn(eq_delta_exp), run_time=1)  # ⏱️ t = 5:18.00
        self.wait(6)  # ⏱️ t = 5:19.00
        eq_delta_RL = Tex(r"\Delta \omega = \frac{R}{L}", font_size=32, color=WHITE, t2c={"R": PURPLE_A, "L": YELLOW})
        eq_delta_RL.next_to(eq_delta_exp, DOWN, buff=0.2)
        # align_by_tex(eq_delta_RL, eq_quad_form, "=")
        eq_delta_RL.fix_in_frame()
        self.play(FadeIn(eq_delta_RL), run_time=1)  # ⏱️ t = 5:25.00
        self.wait(0.5)  # ⏱️ t = 5:26.00

        # Fade out all except bandwidth heading & underline and Δω = R/L; fade out hline; shift Δω = R/L up
        self.play(
            FadeOut(hline2),
            FadeOut(sol_pp),
            FadeOut(sol_mp),
            FadeOut(eq_delta_exp),
            run_time=1,
        )  # ⏱️ t = 5:26.50
        eq_delta_RL.generate_target()
        eq_delta_RL.target.next_to(bandwidth_heading_ul, DOWN, buff=0.25)
        # align_by_tex(eq_delta_RL.target, eq_delta_RL, "=")
        self.play(MoveToTarget(eq_delta_RL), run_time=1)  # ⏱️ t = 5:27.50
        # self.wait(0.5)

        # Sliders: R to max then initial, L to min then initial, C to max then initial
        self.play(R_tracker.animate.set_value(R_max), run_time=1.5)  # ⏱️ t = 5:28.50
        # self.wait(0.3)
        self.play(R_tracker.animate.set_value(R_init), run_time=1)  # ⏱️ t = 5:30.00
        # self.wait(0.5)
        self.play(L_tracker.animate.set_value(L_min), run_time=1.5)  # ⏱️ t = 5:31.00
        # self.wait(0.3)
        self.play(L_tracker.animate.set_value(L_init), run_time=1)  # ⏱️ t = 5:32.50
        # self.wait(0.5)
        self.play(C_tracker.animate.set_value(C_max), run_time=1.5)  # ⏱️ t = 5:33.50
        # self.wait(0.3)
        self.play(C_tracker.animate.set_value(C_init), run_time=1)  # ⏱️ t = 5:35.00
        # self.wait(0.8)

        # Shift bandwidth block down ~1.25; fade in "Resonant frequency" + underline and ω₀ = 1/√(LC) in old top spot
        shift_down = 1.5 * DOWN
        top_pos_before_shift = np.array(bandwidth_heading.get_center())
        self.play(
            bandwidth_heading.animate.shift(shift_down),
            bandwidth_heading_ul.animate.shift(shift_down),
            eq_delta_RL.animate.shift(shift_down),
            run_time=1,
        )  # ⏱️ t = 5:36.00
        resonant_heading = TexText("Resonant frequency", font_size=32, color=YELLOW)
        resonant_heading.move_to(top_pos_before_shift)
        resonant_heading.fix_in_frame()
        resonant_ul = Underline(resonant_heading)
        resonant_ul.fix_in_frame()
        eq_omega0_final = Tex(r"\omega_0 = \frac{1}{\sqrt{LC}}", font_size=32, color=WHITE, t2c={"L": YELLOW, "C": RED})
        eq_omega0_final.next_to(resonant_ul, DOWN, buff=0.2)
        align_by_tex(eq_omega0_final, eq_delta_RL, "=")
        eq_omega0_final.fix_in_frame()
        eq_omega0_final.shift(0.2*LEFT)
        self.play(
            FadeIn(resonant_heading),
            ShowCreation(resonant_ul),
            FadeIn(eq_omega0_final),
            run_time=1,
        )  # ⏱️ t = 5:37.00
        self.wait(1.5)  # ⏱️ t = 5:38.00

        # Below bandwidth: "Q Factor" + underline, then Q = ω₀/Δω
        q_heading = TexText("Quality Factor", font_size=32, color=YELLOW)
        q_heading.next_to(eq_delta_RL, DOWN, buff=0.4)
        # q_heading.align_to(bandwidth_heading, LEFT)
        q_heading.fix_in_frame()
        q_ul = Underline(q_heading)
        q_ul.fix_in_frame()
        eq_Q_final = Tex(r"Q = \frac{\omega_0}{\Delta \omega}", font_size=32, color=WHITE)
        eq_Q_final.next_to(q_ul, DOWN, buff=0.2)
        # align_by_tex(eq_Q_final, eq_delta_RL, "=")
        eq_Q_final.fix_in_frame()
        self.play(FadeIn(q_heading), ShowCreation(q_ul), FadeIn(eq_Q_final), run_time=1)  # ⏱️ t = 5:39.50
        self.wait(1.5)  # ⏱️ t = 5:40.50
        eq_Q_LR = Tex(r"Q = \frac{L}{R\sqrt{LC}}", font_size=32, color=WHITE, t2c={"R": PURPLE_A, "L": YELLOW, "C": RED})
        eq_Q_LR.move_to(eq_Q_final.get_center())
        eq_Q_LR_note = TexText(r"$^*$I meant this $\Uparrow$",font_size=28)
        eq_Q_LR_note.next_to(eq_Q_LR,DOWN,buff=0.1)
        # align_by_tex(eq_Q_LR, eq_delta_RL, "=")
        eq_Q_LR.fix_in_frame()
        self.play(Transform(eq_Q_final, eq_Q_LR),FadeIn(eq_Q_LR_note), run_time=1)  # ⏱️ t = 5:42.00
        self.wait(3.5)  # ⏱️ t = 5:43.00
        eq_Q_sqrt = Tex(r"Q = \frac{1}{R}\sqrt{\frac{L}{C}}", font_size=32, color=WHITE, t2c={"R": PURPLE_A, "L": YELLOW, "C": RED})
        eq_Q_sqrt.move_to(eq_Q_final.get_center())
        # align_by_tex(eq_Q_sqrt, eq_delta_RL, "=")
        eq_Q_sqrt.fix_in_frame()
        self.play(Transform(eq_Q_final, eq_Q_sqrt),FadeOut(eq_Q_LR_note), run_time=1)  # ⏱️ t = 5:46.50
        self.wait(19)  # ⏱️ t = 5:47.50

        # Resistance to 75% of max, then capacitance to near minimum (ensure bandwidth measure line stays updating)
        update_half_power_group(half_power_group)
        self.bring_to_front(half_power_group)
        R_75 = R_min + 0.75 * (R_max - R_min)
        R_25 = -R_max + 0.75 * (R_max - R_min)
        self.play(R_tracker.animate.set_value(R_max), run_time=4)  # ⏱️ t = 6:06.50
        # self.wait(0.5)
        self.play(R_tracker.animate.set_value(R_min), run_time=4)  # ⏱️ t = 6:10.50
        C_near_min = C_min + 0.1 * (C_max - C_min)
        C_near_max = C_max + 0.1 * (C_max - C_min)
        # self.play(C_tracker.animate.set_value(C_near_min), run_time=2.5)
        # # self.wait(0.5)
        # self.play(C_tracker.animate.set_value(C_init), run_time=1.5)

        # current_rlc_curve_copy = current_rlc_curve.copy()
        # tick_omega0_I_copy = tick_omega0_I.copy()
        # tick_omega0_X_copy = tick_omega0_X.copy()
        # omega_0_label_I2_copy = omega_0_label_I2.copy()
        # omega_0_label_X2_copy = omega_0_label_X2.copy()


        # self.add(current_rlc_curve_copy,resonance_curve2_copy,curve_X2_copy,tick_omega0_I_copy,tick_omega0_X_copy,omega_0_label_I2_copy,omega_0_label_X2_copy)
        # self.remove(current_rlc_curve,resonance_curve2,curve_X2,tick_omega0_I,tick_omega0_X,omega_0_label_I2,omega_0_label_X2)
        resonance_curve2_copy = resonance_curve2.copy()
        tick_omega0_I_copy = tick_omega0_I.copy()

        measure_line_dyn_copy = measure_line_dyn.copy()
        self.add(resonance_curve2_copy,tick_omega0_I_copy,measure_line_dyn_copy)
        self.remove(resonance_curve2,tick_omega0_I,measure_line_dyn)
        outro_group = list(self.mobjects)
        self.play(*(FadeOut(mob) for mob in outro_group), run_time=1.0)  # ⏱️ t = 6:14.50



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
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_7_Resonance/audio/Resonance3.mp3')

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
        summary_heading = TexText("Summary", font_size=48, color=YELLOW)
        summary_heading.move_to(np.array([-4, 3.25, 0]))
        summary_heading.fix_in_frame()
        summary_ul = Underline(summary_heading)
        summary_ul.fix_in_frame()
        self.wait(0.5)  # ⏱️ t = 0:00.00
        self.play(DrawBorderThenFill(summary_heading), ShowCreation(summary_ul), run_time=1.5)  # ⏱️ t = 0:00.50
        self.wait(4)  # ⏱️ t = 0:02.00

        # --- 2. RLC circuit in upper right ---
        circuit_center = np.array([3.2, 1.5, 0])
        rlc_circuit = build_rlc_circuit(circuit_center)
        self.play(DrawBorderThenFillVGroup(rlc_circuit), run_time=2)  # ⏱️ t = 0:06.00
        self.wait(1)  # ⏱️ t = 0:08.00

        # --- 3. Bullet 1: Resonance when X_L = X_C ---
        bullet1 = TexText(
            r"1. Resonance achieved when $X_L = X_C$.",
            font_size=36,
            color=WHITE, t2c= {"X":BLUE_B,"L": YELLOW, "C": RED}
        )
        bullet1.next_to(summary_ul, DOWN, buff=0.4).shift(0.2*RIGHT)
        # bullet1.align_to(summary_heading, LEFT)
        bullet1.fix_in_frame()
        self.play(FadeIn(bullet1), run_time=1.5)  # ⏱️ t = 0:09.00
        self.wait(9)  # ⏱️ t = 0:10.50

        # --- 4. Bullet 2: Resonant frequency ---
        bullet2 = TexText(
            r"2. Resonant frequency $\omega_0 = \frac{1}{\sqrt{LC}}$",
            font_size=36,
            color=WHITE,
            t2c={"L": YELLOW, "C": RED},
        )
        bullet2.next_to(bullet1, DOWN, buff=0.3)
        bullet2.align_to(bullet1, LEFT)
        bullet2.fix_in_frame()
        self.play(FadeIn(bullet2), run_time=1.5)  # ⏱️ t = 0:19.50
        self.wait(7)  # ⏱️ t = 0:21.00

        # --- 5. Enlarged |I| vs ω graph (same as latter part of Resonance2) ---
        graph_width_I = 4.0
        graph_height_I = 2.6
        scale_I = 1.65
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

        resonance_curve2_copy = resonance_curve2.copy()
        tick_omega0_I_copy = tick_omega0_I.copy()

        self.play(
            FadeIn(axes_I2),
            FadeIn(omega_axis_label2),
            FadeIn(I_mag_label2),
            run_time=1.5,
        )  # ⏱️ t = 0:28.00
        self.play(
            FadeIn(resonance_curve2_copy),
            FadeIn(tick_omega0_I_copy),
            FadeIn(omega_0_label_I2),
            run_time=1,
        )  # ⏱️ t = 0:29.50
        self.add(tick_omega0_I,resonance_curve2)
        self.remove(resonance_curve2_copy,tick_omega0_I_copy)
        self.wait(5.5)  # ⏱️ t = 0:30.50

        # --- 6. Bullet 3: Bandwidth Δω ---
        bullet3 = TexText(r"3. Bandwidth $\Delta \omega$", font_size=36, color=WHITE)
        bullet3.next_to(bullet2, DOWN, buff=0.3)
        bullet3.align_to(bullet1, LEFT)
        bullet3.fix_in_frame()
        self.play(FadeIn(bullet3), run_time=1.5)  # ⏱️ t = 0:36.00
        self.wait(0.5)  # ⏱️ t = 0:37.50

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
            run_time=1.5,
        )  # ⏱️ t = 0:38.00
        self.wait(4)  # ⏱️ t = 0:39.50

        # --- 8. "= R/L" to the right of "3. Bandwidth Δω" ---
        eq_delta_RL = TexText(r"$= \frac{R}{L}$", font_size=36, color=WHITE, t2c={"R": PURPLE_A, "L": YELLOW})
        eq_delta_RL.next_to(bullet3, RIGHT, buff=0.15)
        eq_delta_RL.fix_in_frame()
        self.play(FadeIn(eq_delta_RL), run_time=1)  # ⏱️ t = 0:43.50
        self.wait(3.5)  # ⏱️ t = 0:44.50

        # --- 9. Bullet 4: Quality factor Q ---
        bullet4 = TexText(
            r"4. Quality Factor $Q = \frac{\omega_0}{\Delta \omega} = \frac{1}{R}\sqrt{\frac{L}{C}}$",
            font_size=36,
            color=WHITE,
            t2c={"R": PURPLE_A, "L": YELLOW, "C": RED},
        )
        bullet4.next_to(bullet3, DOWN, buff=0.3)
        bullet4.align_to(bullet1, LEFT)
        bullet4.fix_in_frame()
        self.play(FadeIn(bullet4), run_time=1.5)  # ⏱️ t = 0:48.00
        self.wait(27.0)  # ⏱️ t = 0:49.50
        self.add(resonance_curve2_copy,tick_omega0_I_copy)
        self.remove(tick_omega0_I,resonance_curve2)

        # --- 10. Fade everything out ---
        all_mobs = list(self.mobjects)
        self.play(*(FadeOut(mob) for mob in all_mobs), run_time=1)  # ⏱️ t = 1:16.50






class Resonance0(Scene):
    """Intro: V,I vs t with superposed voltage and RLC current; Radio Dial (C) slider; Resonance + RLC circuit; equations; lecture outline."""
    def construct(self):
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_7_Resonance/audio/Resonance0.mp3')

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
        graph_width_vi = 5.0 * 1.4
        graph_height_vi = 2.6 * 1.4
        graph_center_vi = np.array([-2.8, 0.0, 0])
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
            run_time=2.0,
        )  # ⏱️ t = 0:00.00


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
            ShowCreation(current_curve_init),
            FadeIn(slider_line),
            FadeIn(ticks),
            FadeIn(block),
            FadeIn(radio_dial_label),
            run_time=1.5,
        )  # ⏱️ t = 0:02.00
        self.remove(current_curve_init)
        self.add(current_curve_vi)

        # self.add(block)

        # --- Slowly vary dial: max -> min -> start (current curve updates); then show voltage ---
        self.play(C_tracker.animate.set_value(C_max), run_time=3)  # ⏱️ t = 0:03.50
        # self.wait(0.5)
        self.play(C_tracker.animate.set_value(C_min), run_time=3)  # ⏱️ t = 0:06.50
        # self.wait(0.5)
        self.play(C_tracker.animate.set_value(C_init), run_time=1.5)  # ⏱️ t = 0:09.50
        self.wait(2)  # ⏱️ t = 0:11.00
        self.play(ShowCreation(superposition_curve), run_time=1.5)  # ⏱️ t = 0:13.00
        self.wait(1)  # ⏱️ t = 0:14.50
        self.play(C_tracker.animate.set_value(C_min), run_time=2)  # ⏱️ t = 0:15.50
        self.play(C_tracker.animate.set_value(C_init), run_time=2)  # ⏱️ t = 0:17.50
        self.wait(3.0)  # ⏱️ t = 0:19.50

        # --- Fade in "Resonance" to the right of the graph ---
        resonance_title = TexText("Resonance", font_size=56, color=YELLOW)
        resonance_title.move_to(np.array([4, 0, 0]))
        resonance_title.fix_in_frame()
        self.play(DrawBorderThenFill(resonance_title), run_time=2.0)  # ⏱️ t = 0:22.50
        self.wait(1.5)  # ⏱️ t = 0:24.50

        # --- Shift Resonance down and animate in RLC circuit upper right ---
        circuit_center = np.array([4.0, 2, 0])
        rlc_circuit = build_rlc_circuit(circuit_center)
        resonance_title.generate_target()
        resonance_title.target.move_to(np.array([4, -0.8, 0]))
        resonance_title.target.fix_in_frame()
        self.play(
            MoveToTarget(resonance_title),
            DrawBorderThenFillVGroup(rlc_circuit),
            run_time=2,
        )  # ⏱️ t = 0:26.00
        self.wait(0.5)  # ⏱️ t = 0:28.00

        # --- Fade in "Capacitance" to the right of the slider ---
        capacitance_label = TexText("Capacitance", font_size=28, color=WHITE)
        capacitance_label.next_to(slider_line, RIGHT, buff=0.35)
        capacitance_label.fix_in_frame()
        self.play(FadeIn(capacitance_label), run_time=1)  # ⏱️ t = 0:28.50
        self.wait(2)  # ⏱️ t = 0:29.50
        self.play(C_tracker.animate.set_value(C_max), run_time=2.5)  # ⏱️ t = 0:31.50
        # self.wait(0.2)
        self.play(C_tracker.animate.set_value(C_init), run_time=2.5)  # ⏱️ t = 0:34.00
        self.wait(8)  # ⏱️ t = 0:36.50

        # --- Below Resonance: ω₀ = 1/√(LC), then X_L = X_C ---
        eq_omega0 = Tex(r"\omega_0 = \frac{1}{\sqrt{LC}}", font_size=42, color=WHITE, t2c={"L": YELLOW, "C": RED})
        eq_omega0.next_to(resonance_title, DOWN, buff=0.35)
        eq_omega0.fix_in_frame()
        eq_XL_XC = Tex(r"X_L = X_C", font_size=42, color=WHITE, t2c={"X": BLUE_B, "L": YELLOW, "C": RED})
        eq_XL_XC.next_to(eq_omega0, DOWN, buff=0.25)
        align_by_tex(eq_XL_XC,eq_omega0,"=")
        eq_XL_XC.fix_in_frame()
        self.play(DrawBorderThenFill(eq_omega0), run_time=1.5)  # ⏱️ t = 0:44.50
        self.play(DrawBorderThenFill(eq_XL_XC), run_time=1.5)  # ⏱️ t = 0:46.00
        self.wait(5)  # ⏱️ t = 0:47.50

        # --- FlashAround ω₀, then C, then L ---
        part_omega0 = eq_omega0.get_part_by_tex(r"\omega_0")
        if part_omega0 is not None:
            self.play(FlashAround(part_omega0), run_time=1)  # ⏱️ t = 0:52.50
        part_C = eq_omega0.get_part_by_tex("C")
        if part_C is not None:
            self.play(FlashAround(part_C), run_time=1)  # ⏱️ t = 0:53.50
        part_L = eq_omega0.get_part_by_tex("L")
        if part_L is not None:
            self.play(FlashAround(part_L), run_time=1)  # ⏱️ t = 0:54.50
        self.wait(7)  # ⏱️ t = 0:55.50

        # --- Fade out all text on the right; fade in "This lecture" below RLC + bullets ---
        right_side = VGroup(resonance_title, eq_omega0, eq_XL_XC)
        self.play(FadeOut(right_side), run_time=1.5)  # ⏱️ t = 1:02.50
        # self.wait(1)

        this_lecture = TexText("This lecture", font_size=48, color=YELLOW)
        this_lecture.next_to(rlc_circuit, DOWN, buff=0.5)
        this_lecture.move_to(np.array([rlc_circuit.get_center()[0], this_lecture.get_center()[1], 0]))
        this_lecture.fix_in_frame()
        this_lecture_ul = Underline(this_lecture)
        this_lecture_ul.fix_in_frame()
        self.play(DrawBorderThenFill(this_lecture), ShowCreation(this_lecture_ul), run_time=1.5)  # ⏱️ t = 1:04.00
        self.wait(4.5)  # ⏱️ t = 1:05.50

        bullet1 = TexText(
            r"1. How capacitors and inductors respond \\ to frequency $\omega$",
            font_size=32,
            color=WHITE,
        )
        bullet1.next_to(this_lecture_ul, DOWN, buff=0.25)
        # bullet1.align_to(this_lecture, LEFT)
        bullet1.fix_in_frame()
        self.play(FadeIn(bullet1), run_time=1.5)  # ⏱️ t = 1:10.00
        self.wait(4.5)  # ⏱️ t = 1:11.50

        bullet2 = TexText(
            r"2. Energy oscillation between electric \\ and magnetic fields",
            font_size=32,
            color=WHITE,
        )
        bullet2.next_to(bullet1, DOWN, buff=0.18)
        bullet2.align_to(bullet1, LEFT)
        bullet2.fix_in_frame()
        self.play(FadeIn(bullet2), run_time=1.5)  # ⏱️ t = 1:16.00
        self.wait(8)  # ⏱️ t = 1:17.50

        bullet3 = TexText(
            r"3. Resonance curves, bandwidth, \\ and quality factor",
            font_size=32,
            color=WHITE,
        )
        bullet3.next_to(bullet2, DOWN, buff=0.18)
        bullet3.align_to(bullet1, LEFT)
        bullet3.fix_in_frame()
        self.play(FadeIn(bullet3), run_time=1.5)  # ⏱️ t = 1:25.50
        self.wait(4.5)  # ⏱️ t = 1:27.00

        bullet4 = TexText(
            r"4. How circuits select specific frequencies \\ (radio tuning)",
            font_size=32,
            color=WHITE,
        )
        bullet4.next_to(bullet3, DOWN, buff=0.18)
        bullet4.align_to(bullet1, LEFT)
        bullet4.fix_in_frame()
        self.play(FadeIn(bullet4), run_time=1.5)  # ⏱️ t = 1:31.50
        self.wait(14.0)  # ⏱️ t = 1:33.00
        current_curve_copy = current_curve_vi.copy()

        self.add(current_curve_copy)
        self.remove(current_curve_vi)


        # --- Fade out everything ---
        all_mobs = list(self.mobjects)
        self.play(*(FadeOut(mob) for mob in all_mobs), run_time=1)  # ⏱️ t = 1:47.00