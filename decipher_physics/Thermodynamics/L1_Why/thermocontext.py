from manimlib import *
import numpy as np


class ThermoContext1_old(Scene):
    def construct(self):
        # --- Controllers ---
        n_ice_side = 6
        n_ice = n_ice_side * n_ice_side
        # Set to None to use all generated liquid lattice positions
        n_liquid = None

        # --- Geometry/layout ---
        cup_bottom_y = -2.4
        cup_top_y = 2.3
        # Narrower cup (~50% less width)
        cup_left_x = -1.7
        cup_right_x = 1.7
        water_level_y = 1.5
        cup_stroke = 8

        # Ice cube square: centred, top edge touching water level
        ice_side = 1.8
        ice_center = np.array([0.0, water_level_y - ice_side / 2, 0.0])
        ice_square = Square(side_length=ice_side, stroke_color=WHITE, stroke_width=6)
        ice_square.move_to(ice_center)

        # Cup shape |_| + water level line
        left_wall = Line(
            np.array([cup_left_x, cup_bottom_y, 0]),
            np.array([cup_left_x, cup_top_y, 0]),
            stroke_color=WHITE,
            stroke_width=cup_stroke,
        )
        right_wall = Line(
            np.array([cup_right_x, cup_bottom_y, 0]),
            np.array([cup_right_x, cup_top_y, 0]),
            stroke_color=WHITE,
            stroke_width=cup_stroke,
        )
        bottom_wall = Line(
            np.array([cup_left_x, cup_bottom_y, 0]),
            np.array([cup_right_x, cup_bottom_y, 0]),
            stroke_color=WHITE,
            stroke_width=cup_stroke,
        )
        water_level = Line(
            np.array([cup_left_x , water_level_y, 0]),
            np.array([cup_right_x , water_level_y, 0]),
            stroke_color=WHITE,
            stroke_width=5,
        )
        cup_group = VGroup(left_wall, right_wall, bottom_wall, water_level)

        # --- Particle setup ---
        rng = np.random.default_rng(11)
        particle_radius = 0.07
        blue, green, yellow = BLUE_B, GREEN_B, YELLOW
        max_speed = 1.05
        release_threshold = 0.26
        impact_to_lattice = 0.65

        def random_dir():
            a = rng.uniform(0, 2 * np.pi)
            return np.array([np.cos(a), np.sin(a), 0.0])

        # Ice lattice positions (arranged rows/columns in square)
        ice_positions = []
        # Pack lattice tightly: just a small gap between neighboring particles
        desired_gap = 0.01
        desired_spacing = 2 * particle_radius + desired_gap
        packed_span = desired_spacing * (n_ice_side - 1)
        margin = 0.5 * (ice_side - packed_span)
        x0 = ice_center[0] - ice_side / 2 + margin
        y0 = ice_center[1] - ice_side / 2 + margin
        span = ice_side - 2 * margin
        for row in range(n_ice_side):
            for col in range(n_ice_side):
                x = x0 + (col / max(1, n_ice_side - 1)) * span
                y = y0 + (row / max(1, n_ice_side - 1)) * span
                ice_positions.append(np.array([x, y, 0.0]))

        # Liquid lattice positions:
        # 1) full-width rows up to the bottom of the ice cube
        # 2) left and right side rows beside ice, aligned to same grid
        liquid_positions = []
        spacing = 4.0 * particle_radius
        x_candidates = np.arange(cup_left_x + 0.35, cup_right_x - 0.35 + 1e-6, spacing)
        y_candidates = np.arange(cup_bottom_y + 0.35, water_level_y - 0.35 + 1e-6, spacing)
        ice_x_min = ice_center[0] - ice_side / 2 - 0.02
        ice_x_max = ice_center[0] + ice_side / 2 + 0.02
        ice_y_min = ice_center[1] - ice_side / 2 - 0.02
        ice_y_max = ice_center[1] + ice_side / 2 + 0.02
        for y in y_candidates:
            for x in x_candidates:
                # Region A: below ice bottom -> full width
                if y <= ice_y_min:
                    liquid_positions.append(np.array([x, y, 0.0]))
                    continue
                # Region B: beside ice -> left/right arrays only
                if y < water_level_y and (x <= ice_x_min or x >= ice_x_max):
                    liquid_positions.append(np.array([x, y, 0.0]))

        if n_liquid is not None:
            liquid_positions = liquid_positions[:n_liquid]
            if len(liquid_positions) < n_liquid:
                raise ValueError("Not enough space to place requested liquid particles.")
        else:
            n_liquid = len(liquid_positions)

        total_n = n_ice + n_liquid
        positions = np.zeros((total_n, 3))
        velocities = np.zeros((total_n, 3))
        heat = np.zeros(total_n)  # 0.0=blue, 1.0=yellow
        is_bound = np.zeros(total_n, dtype=bool)
        bound_energy = np.zeros(total_n)
        anchor_positions = np.zeros((total_n, 3))
        osc_phase = rng.uniform(0, 2 * np.pi, size=total_n)
        osc_freq = rng.uniform(3.0, 4.6, size=total_n)
        osc_amp = rng.uniform(0.012, 0.024, size=total_n)

        # Ice particles: blue/static
        for i, p in enumerate(ice_positions):
            positions[i] = p
            anchor_positions[i] = p
            heat[i] = 0.0
            is_bound[i] = True

        # Liquid particles: yellow/moving
        for j, p in enumerate(liquid_positions):
            idx = n_ice + j
            positions[idx] = p
            anchor_positions[idx] = p
            heat[idx] = 1.0
            velocities[idx] = random_dir() * max_speed

        def color_from_heat(h):
            h = float(np.clip(h, 0.0, 1.0))
            # Two-stage gradient: blue -> green -> yellow
            if h < 0.5:
                return interpolate_color(blue, green, h / 0.5)
            return interpolate_color(green, yellow, (h - 0.5) / 0.5)

        dots = VGroup()
        for i in range(total_n):
            d = Dot(positions[i], radius=particle_radius, color=color_from_heat(heat[i]))
            d.set_stroke(width=0)
            dots.add(d)

        ice_dots = VGroup(*[dots[i] for i in range(n_ice)])
        liquid_dots = VGroup(*[dots[i] for i in range(n_ice, total_n)])

        # --- Intro visuals ---
        self.play(FadeIn(cup_group, scale=1.02), run_time=1.1)  # ⏱️ t = 0:00.00
        self.play(FadeIn(ice_square), run_time=0.6)  # ⏱️ t = 0:01.10
        self.play(FadeIn(ice_dots, lag_ratio=0.04), run_time=0.9)  # ⏱️ t = 0:01.70
        self.play(FadeIn(liquid_dots, lag_ratio=0.02), run_time=0.9)  # ⏱️ t = 0:02.60
        self.play(FadeOut(ice_square), run_time=0.45)  # ⏱️ t = 0:03.50

        # --- Particle dynamics ---
        x_min = cup_left_x + particle_radius
        x_max = cup_right_x - particle_radius
        y_min = cup_bottom_y + particle_radius
        y_max = water_level_y - particle_radius
        min_dist = 2.0 * particle_radius
        min_dist_sq = min_dist * min_dist

        def ensure_diagonal_motion(i):
            """Prevent wall/corner sticking by keeping both velocity components alive."""
            if is_bound[i]:
                return
            v = velocities[i].copy()
            speed = np.linalg.norm(v[:2])
            if speed < 1e-7:
                return
            # If either component is too small, inject a tangential component while preserving speed.
            min_comp = 0.18 * speed
            if abs(v[0]) < min_comp:
                v[0] = np.sign(v[0]) * min_comp if abs(v[0]) > 1e-6 else rng.choice([-1.0, 1.0]) * min_comp
            if abs(v[1]) < min_comp:
                v[1] = np.sign(v[1]) * min_comp if abs(v[1]) > 1e-6 else rng.choice([-1.0, 1.0]) * min_comp
            v[2] = 0.0
            v = v / (np.linalg.norm(v[:2]) + 1e-10) * speed
            velocities[i] = v

        sim_t = 0.0

        def step_system(dt):
            nonlocal sim_t
            sim_t += dt

            # Bound (solid) particles: small lattice oscillation around anchors.
            bound_ids = np.where(is_bound)[0]
            for i in bound_ids:
                positions[i] = anchor_positions[i] + osc_amp[i] * np.array([
                    np.sin(osc_freq[i] * sim_t + osc_phase[i]),
                    0.7 * np.cos(osc_freq[i] * sim_t + 0.3 * osc_phase[i]),
                    0.0,
                ])
                velocities[i] = np.zeros(3)

            # Free particles move.
            free_ids = np.where(~is_bound)[0]
            positions[free_ids] += velocities[free_ids] * dt

            # Boundary collisions for free particles
            for i in free_ids:
                hit_x = False
                hit_y = False
                if positions[i, 0] < x_min:
                    positions[i, 0] = x_min
                    velocities[i, 0] = abs(velocities[i, 0])
                    hit_x = True
                elif positions[i, 0] > x_max:
                    positions[i, 0] = x_max
                    velocities[i, 0] = -abs(velocities[i, 0])
                    hit_x = True
                if positions[i, 1] < y_min:
                    positions[i, 1] = y_min
                    velocities[i, 1] = abs(velocities[i, 1])
                    hit_y = True
                elif positions[i, 1] > y_max:
                    positions[i, 1] = y_max
                    velocities[i, 1] = -abs(velocities[i, 1])
                    hit_y = True
                if hit_x or hit_y:
                    # Corner hit: re-aim away from corner diagonally.
                    if hit_x and hit_y:
                        speed = np.linalg.norm(velocities[i][:2])
                        if speed < 1e-7:
                            speed = max(0.15, heat[i] * max_speed)
                        sx = 1.0 if positions[i, 0] <= (x_min + x_max) / 2 else -1.0
                        sy = 1.0 if positions[i, 1] <= (y_min + y_max) / 2 else -1.0
                        base = np.array([sx, sy, 0.0])
                        jitter = 0.35 * random_dir()
                        v = base + jitter
                        v = v / (np.linalg.norm(v[:2]) + 1e-10) * speed
                        velocities[i] = v
                    ensure_diagonal_motion(i)

            # Pair collisions: resolve overlap, bounce, then apply state rules
            for i in range(total_n - 1):
                for j in range(i + 1, total_n):
                    d = positions[j] - positions[i]
                    dist_sq = d[0] * d[0] + d[1] * d[1]
                    if dist_sq >= min_dist_sq:
                        continue

                    dist = np.sqrt(max(dist_sq, 1e-10))
                    if dist < 1e-6:
                        n = random_dir()
                    else:
                        n = np.array([d[0] / dist, d[1] / dist, 0.0])

                    overlap = min_dist - dist

                    i_free = not is_bound[i]
                    j_free = not is_bound[j]

                    if i_free and j_free:
                        positions[i] -= 0.5 * overlap * n
                        positions[j] += 0.5 * overlap * n
                    elif i_free and not j_free:
                        positions[i] -= overlap * n
                    elif j_free and not i_free:
                        positions[j] += overlap * n

                    # 2D elastic collisions (equal mass):
                    # free-free: swap normal velocity components (conserves momentum and KE)
                    # free-bound: reflect free particle (bound treated as very massive lattice site)
                    vi_n = np.dot(velocities[i], n)
                    vj_n = np.dot(velocities[j], n)
                    if i_free and j_free:
                        velocities[i] += (vj_n - vi_n) * n
                        velocities[j] += (vi_n - vj_n) * n
                    elif i_free and not j_free:
                        velocities[i] -= 2 * vi_n * n
                        bound_energy[j] += impact_to_lattice * 0.5 * (vi_n ** 2)
                    elif j_free and not i_free:
                        velocities[j] -= 2 * vj_n * n
                        bound_energy[i] += impact_to_lattice * 0.5 * (vj_n ** 2)

                    # Biased heat exchange: warmer pairs equilibrate more slowly.
                    # Conserves total heat, but avoids instant 50/50 mixing.
                    h_i = float(heat[i])
                    h_j = float(heat[j])
                    avg_h = 0.5 * (h_i + h_j)
                    # Exchange factor in [0.08, 0.46]:
                    # - colder interactions (low avg_h) mix faster
                    # - warmer interactions (high avg_h) mix slower
                    exchange = 0.08 + 0.38 * (1.0 - avg_h)
                    delta = h_j - h_i
                    heat[i] = np.clip(h_i + exchange * delta, 0.0, 1.0)
                    heat[j] = np.clip(h_j - exchange * delta, 0.0, 1.0)

                    # Lattice breaking: bound particles release when impact energy exceeds threshold.
                    if is_bound[i] and bound_energy[i] >= release_threshold:
                        is_bound[i] = False
                        bound_energy[i] = 0.0
                        velocities[i] = random_dir() * (0.35 + 0.65 * heat[i]) * max_speed
                    if is_bound[j] and bound_energy[j] >= release_threshold:
                        is_bound[j] = False
                        bound_energy[j] = 0.0
                        velocities[j] = random_dir() * (0.35 + 0.65 * heat[j]) * max_speed

                    ensure_diagonal_motion(i)
                    ensure_diagonal_motion(j)

            # Sync visuals
            for i, dot in enumerate(dots):
                dot.move_to(positions[i])
                dot.set_color(color_from_heat(heat[i]))

        dots.add_updater(lambda m, dt: step_system(dt))
        self.add(dots)

        # Requested active animation duration
        self.wait(10)  # ⏱️ t = 0:03.95

        dots.clear_updaters()


class ThermoContext1(Scene):
    def construct(self):
        # ---------------------------
        # Part 1: Thermodynamics text sequence
        # ---------------------------

        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Thermodynamics/L1_Why/audio/ThermoContext1.mp3')
        vibrant_red = "#E63946"

        title = TexText("Thermodynamics", font_size=92).set_color_by_gradient(ORANGE,BLUE)
        self.play(DrawBorderThenFill(title), run_time=1.5)  # ⏱️ t = 0:00.00

        # Half the previous upward shift (was 2.5 from centre).
        title_target_y = 1.25
        arrow = Arrow(
            start=np.array([0.0, title_target_y - 0.4, 0.0]),
            end=np.array([0.0, 0.15, 0.0]),
            buff=0,
            stroke_width=8,
        )
        study_of = TexText("Study of:", font_size=58).next_to(arrow, DOWN, buff=0.35)
        heat_temp = TexText(r"Heat \& Temperature", font_size=62).next_to(study_of, DOWN, buff=0.3)
        heat_temp[0:4].set_color(ORANGE)
        heat_temp[5:16].set_color_by_gradient(vibrant_red,BLUE)
        self.play(
            title.animate.move_to(np.array([0.0, title_target_y, 0.0])),
            FadeIn(arrow, shift=0.1 * DOWN),
            run_time=1.1,
        )  # ⏱️ t = 0:01.50
        self.play(FadeIn(study_of, shift=0.15 * DOWN), run_time=0.7)  # ⏱️ t = 0:02.60
        self.play(FadeIn(heat_temp, shift=0.15 * DOWN), run_time=0.8)  # ⏱️ t = 0:03.30
        self.wait(5.5)  # ⏱️ t = 0:04.10

        strike = Line(
            heat_temp.get_left() + 0.08 * LEFT,
            heat_temp.get_right() + 0.08 * RIGHT,
            color=RED,
            stroke_width=6,
        )
        not_possible = TexText(r"What is and isn't possible in the universe", font_size=44)
        not_possible.next_to(heat_temp, DOWN, buff=0.2)

        self.play(ShowCreation(strike), run_time=1)  # ⏱️ t = 0:09.60
        self.play(FadeIn(not_possible, shift=0.15 * DOWN), run_time=1.0)  # ⏱️ t = 0:10.60
        self.wait(3.4)  # ⏱️ t = 0:11.60

        part1_group = VGroup(title, arrow, study_of, heat_temp, strike, not_possible)
        self.play(FadeOut(part1_group), run_time=1.5)  # ⏱️ t = 0:15.00

        # ---------------------------
        # Part 2: Cliff + cannon + projectile
        # ---------------------------
        cliff_top_y = 0.6
        ground_y = -2.1
        cliff_left_x = -6.1
        cliff_edge_x = -3.9
        ground_right_x = 6.4

        cliff_top = Line(
            np.array([cliff_left_x, cliff_top_y, 0]),
            np.array([cliff_edge_x, cliff_top_y, 0]),
            stroke_width=8,
        ).set_color(LIGHT_BROWN)
        cliff_drop = Line(
            np.array([cliff_edge_x, cliff_top_y, 0]),
            np.array([cliff_edge_x, ground_y, 0]),
            stroke_width=8,
        ).set_color(LIGHT_BROWN)
        ground_line = Line(
            np.array([cliff_edge_x, ground_y, 0]),
            np.array([ground_right_x, ground_y, 0]),
            stroke_width=8,
        ).set_color(LIGHT_BROWN)

        def diagonal_hatch_under_line(line, n: int = 24, slash_len: float = 0.12, gap_below: float = 0.06):
            """Short '/' marks just under a horizontal segment (aesthetic only)."""
            a, b = line.get_start(), line.get_end()
            x0, x1 = min(a[0], b[0]), max(a[0], b[0])
            y_line = 0.5 * (a[1] + b[1])
            y0 = y_line - gap_below
            group = VGroup()
            if n < 2:
                n = 2
            for k in range(n):
                t = (k + 0.5) / n
                cx = x0 + t * (x1 - x0)
                # '/' : lower-left to upper-right
                dx = slash_len / np.sqrt(2.0)
                dy = slash_len / np.sqrt(2.0)
                group.add(
                    Line(
                        [cx - dx * 0.5, y0 - dy * 0.5, 0],
                        [cx + dx * 0.5, y0 + dy * 0.5, 0],
                        stroke_width=2.5,
                    ).set_color(LIGHT_BROWN)
                )
            return group

        cliff_hatch = diagonal_hatch_under_line(cliff_top)
        ground_hatch = diagonal_hatch_under_line(ground_line)

        cliff_label = TexText("Cliff", font_size=40).next_to(cliff_top, DOWN, buff=0.2).set_color(LIGHT_BROWN)

        # Cannon: top, bottom, left edge (open on right), plus two supports to cliff top
        cannon_w = 0.8
        cannon_h = 0.4
        cannon_left = cliff_edge_x - 0.95
        cannon_bottom = cliff_top_y + 0.2
        c_tl = np.array([cannon_left, cannon_bottom + cannon_h, 0])
        c_tr = np.array([cannon_left + cannon_w, cannon_bottom + cannon_h, 0])
        c_bl = np.array([cannon_left, cannon_bottom, 0])
        c_br = np.array([cannon_left + cannon_w, cannon_bottom, 0])

        cannon_top = Line(c_tl, c_tr, stroke_width=6).set_color(GREY_A)
        cannon_left_edge = Line(c_tl, c_bl, stroke_width=6).set_color(GREY_A)
        cannon_bottom = Line(c_bl, c_br, stroke_width=6).set_color(GREY_A)
        support_1 = Line(c_bl, np.array([cannon_left - 0.12, cliff_top_y, 0]), stroke_width=5)
        support_2 = Line(
            np.array([cannon_left + 0.36, cannon_bottom.get_y(), 0]),
            np.array([cannon_left + 0.48, cliff_top_y, 0]),
            stroke_width=5,
        ).set_color(GREY_A)
        cannon_group = VGroup(cannon_top, cannon_left_edge, cannon_bottom, support_1, support_2)

        ball_start = np.array([cannon_left + 0.72, cannon_bottom.get_y() + 0.2, 0])
        cannon_ball = Dot(ball_start, radius=0.15).set_color(GREY_A)
        cannon_ball.set_color("#B8B8B0")
        cannon_ball.set_stroke("#E8E8E0", width=1.2, opacity=0.65)
        ball_label = TexText(r"Cannon \\ ball", font_size=32).set_color(GREY_B)
        ball_label.next_to(cannon_ball, UP, buff=0.2)
        ball_label.add_updater(lambda m: m.next_to(cannon_ball, UP, buff=0.2))

        self.play(
            FadeIn(cliff_top),
            FadeIn(cliff_drop),
            FadeIn(ground_line),
            FadeIn(cliff_hatch),
            FadeIn(ground_hatch),
            DrawBorderThenFill(cliff_label),
            FadeIn(cannon_group),
            FadeIn(cannon_ball),
            DrawBorderThenFill(ball_label),
            run_time=3,
        )  # ⏱️ t = 0:16.50

        # Physics integration (2D projectile with quadratic drag).
        # Dense dt so playback can follow true v(t) with simple time interpolation.
        g = 9.81
        v0 = 9.0  # mostly horizontal launch
        ball_mass = 24.0  # kg (relative scale); larger mass → weaker drag acceleration (F_drag / m)
        k_drag_coeff = 0.06  # strength at reference mass; effective k = k_drag_coeff / ball_mass
        k_drag = k_drag_coeff / ball_mass
        dt_sim = 1 / 480.0
        meters_to_scene = 0.55

        p = cannon_ball.get_center().copy()
        v = np.array([v0, 0.0, 0.0])
        traj_pts = [p.copy()]
        speed0 = np.linalg.norm(v[:2])
        drag0 = -k_drag * speed0 * v[:2]
        a_xy = np.array([drag0[0], -g + drag0[1]])
        traj_acc = [a_xy.copy()]

        while p[1] > ground_y and len(traj_pts) < 12000:
            v[0] += a_xy[0] * dt_sim
            v[1] += a_xy[1] * dt_sim
            p[0] += v[0] * dt_sim * meters_to_scene
            p[1] += v[1] * dt_sim * meters_to_scene
            if p[1] <= ground_y:
                p[1] = ground_y
                traj_pts.append(p.copy())
                speed = np.linalg.norm(v[:2])
                drag = -k_drag * speed * v[:2]
                a_xy = np.array([drag[0], -g + drag[1]])
                traj_acc.append(a_xy.copy())
                break
            traj_pts.append(p.copy())
            speed = np.linalg.norm(v[:2])
            drag = -k_drag * speed * v[:2]
            a_xy = np.array([drag[0], -g + drag[1]])
            traj_acc.append(a_xy.copy())

        # True ballistic path in scene space (no spline smoothing — that warped the motion).
        traj_np = np.array(traj_pts, dtype=float)
        n_pts = len(traj_np)
        flight_path = VMobject(stroke_color=GREY_B, stroke_width=0)
        if n_pts >= 2:
            flight_path.set_points_as_corners(traj_np)
        else:
            flight_path.set_points_as_corners(np.vstack([traj_np[0], traj_np[0] + 0.01 * RIGHT]))

        n_seg = max(n_pts - 1, 1)
        sim_duration = n_seg * dt_sim

        def sample_at_tau(tau: float):
            """Position at simulation time tau (seconds); linear in time between dense samples."""
            tau = float(np.clip(tau, 0.0, sim_duration))
            if tau >= sim_duration - 1e-15:
                return traj_np[-1].copy()
            idx_f = tau / dt_sim
            i = int(np.floor(idx_f))
            if i >= n_pts - 1:
                return traj_np[-1].copy()
            frac = idx_f - i
            return (1.0 - frac) * traj_np[i] + frac * traj_np[i + 1]

        flight_time = 3
        tail = TracingTail(
            cannon_ball,
            time_traced=0.85,
            stroke_width=(0.0, 4.0),
            stroke_opacity=(0.15, 0.85),
            stroke_color=GREY_B,
        )
        self.add(tail)
        self.wait(0.5)  # ⏱️ t = 0:19.50

        # traj_arr = traj_np[:, :2]
        # acc_arr = np.array([[a[0], a[1]] for a in traj_acc])
        # arrow_len = 0.95
        #
        # def acc_to_scene(a2):
        #     return np.array([a2[0] * meters_to_scene, a2[1] * meters_to_scene, 0.0])
        #
        # force_arrow = Arrow(ORIGIN, RIGHT, buff=0, thickness=4, fill_color=YELLOW, stroke_width=0)
        #
        # def update_force_arrow(mob):
        #     pos = cannon_ball.get_center()
        #     d2 = np.sum((traj_arr - pos[:2]) ** 2, axis=1)
        #     k = int(np.argmin(d2))
        #     a_scene = acc_to_scene(acc_arr[k])
        #     mag = np.linalg.norm(a_scene[:2])
        #     if mag < 1e-8:
        #         mob.set_opacity(0)
        #         return
        #     mob.set_opacity(1)
        #     u = a_scene[:2] / mag
        #     end = pos + np.array([u[0], u[1], 0.0]) * arrow_len
        #     mob.put_start_and_end_on(pos, end)
        #
        # force_arrow.add_updater(update_force_arrow)
        # self.add(force_arrow)

        # Motion follows simulated time tau(t): wall clock stretched/compressed to [0, sim_duration].
        # Driven by real frame dt (not animation alpha / rate_func), so speed matches v(t) from the ODE.
        wall_clock = [0.0]

        def ball_flight(mob, dt):
            wall_clock[0] += dt
            tau = min(wall_clock[0] / flight_time * sim_duration, sim_duration)
            mob.move_to(sample_at_tau(tau))

        cannon_ball.add_updater(ball_flight)
        self.wait(3)  # ⏱️ t = 0:20.00
        cannon_ball.clear_updaters()
        cannon_ball.move_to(traj_np[-1])

        # force_arrow.clear_updaters()
        # self.remove(force_arrow)

        self.wait(0.5)  # ⏱️ t = 0:23.00

        # Dashed trajectory reveal, then reset ball to cannon
        dashed = DashedVMobject(flight_path.copy().set_stroke(GREY_B, 4), num_dashes=34)
        dashed.set_stroke(opacity=0.8)
        self.play(FadeIn(dashed), run_time=1.5)  # ⏱️ t = 0:23.50
        self.wait(8.5)  # ⏱️ t = 0:25.00
        self.play(HazeAround(cannon_ball),run_time=2)  # ⏱️ t = 0:33.50
        self.wait(1)  # ⏱️ t = 0:35.50

        # Freeze dynamic updaters before mass fade-out to avoid point-count mismatches.
        ball_label.clear_updaters()
        tail.clear_updaters()
        self.remove(tail)
        self.play(
            FadeOut(
                VGroup(
                    cliff_top,
                    cliff_drop,
                    ground_line,
                    cliff_hatch,
                    ground_hatch,
                    cliff_label,
                    cannon_group,
                    cannon_ball,
                    ball_label,
                    dashed,
                )
            ),
            run_time=2,
        )  # ⏱️ t = 0:36.50

        # ---------------------------
        # Part 3: Glass of water + many particles + macro temperature transition
        # ---------------------------
        cup_bottom_y = -2.0
        cup_top_y = 1.9
        half_w_bottom = 1.0
        half_w_top = 1.23
        cx = 0.0

        bl = np.array([cx - half_w_bottom, cup_bottom_y, 0.0])
        br = np.array([cx + half_w_bottom, cup_bottom_y, 0.0])
        tl = np.array([cx - half_w_top, cup_top_y, 0.0])
        tr = np.array([cx + half_w_top, cup_top_y, 0.0])

        left_wall = Line(bl, tl, stroke_width=7)
        right_wall = Line(br, tr, stroke_width=7)
        bottom_wall = Line(bl, br, stroke_width=7)
        water_level_y = 0.72
        t_w = (water_level_y - cup_bottom_y) / (cup_top_y - cup_bottom_y)
        wx0 = bl[0] + t_w * (tl[0] - bl[0])
        wx1 = br[0] + t_w * (tr[0] - br[0])
        water_level = Line(np.array([wx0, water_level_y, 0.0]), np.array([wx1, water_level_y, 0.0]), stroke_width=5).set_color(BLUE_B)
        cup_group = VGroup(left_wall, right_wall, bottom_wall, water_level)

        surface_line = Line(
            np.array([-FRAME_X_RADIUS + 0.25, cup_bottom_y, 0.0]),
            np.array([FRAME_X_RADIUS - 0.25, cup_bottom_y, 0.0]),
            stroke_width=5,
        ).set_color(LIGHT_BROWN)

        def backslash_hatch_under_line(line, n=44, slash_len=0.12, gap=0.06):
            a, b = line.get_start(), line.get_end()
            x0, x1 = min(a[0], b[0]), max(a[0], b[0])
            y_line = 0.5 * (a[1] + b[1])
            y0 = y_line - gap
            h = VGroup()
            for k in range(n):
                s = (k + 0.5) / n
                cx_ = x0 + s * (x1 - x0)
                dx = slash_len / np.sqrt(2.0)
                dy = slash_len / np.sqrt(2.0)
                h.add(
                    Line(
                        [cx_ + dx * 0.5, y0 - dy * 0.5, 0.0],
                        [cx_ - dx * 0.5, y0 + dy * 0.5, 0.0],
                        stroke_width=2.0,
                        stroke_color=GREY_B,
                    ).set_color(LIGHT_BROWN)
                )
            return h

        surface_hatch = backslash_hatch_under_line(surface_line)
        cup_label = TexText(r"Glass of \\ water", font_size=42)
        cup_label[7:12].set_color(BLUE_B)
        cup_label.next_to(cup_group, RIGHT, buff=0.6).align_to(water_level, UP).shift(0.2 * DOWN)

        self.play(
            FadeIn(cup_group, scale=1.02),
            FadeIn(surface_line),
            FadeIn(surface_hatch),
            DrawBorderThenFill(cup_label),
            run_time=2,
        )  # ⏱️ t = 0:38.50

        # Particles in the cup (count / radius swapped mid-scene via sim dict)
        rng = np.random.default_rng(303)

        def x_left_at_y(y):
            t = (y - cup_bottom_y) / (cup_top_y - cup_bottom_y)
            return bl[0] + t * (tl[0] - bl[0])

        def x_right_at_y(y):
            t = (y - cup_bottom_y) / (cup_top_y - cup_bottom_y)
            return br[0] + t * (tr[0] - br[0])

        def random_dir():
            a = rng.uniform(0, 2 * np.pi)
            return np.array([np.cos(a), np.sin(a), 0.0])

        def place_particles(n_target, pr, max_attempts=300000):
            min_dist = 2.0 * pr
            min_dist_sq = min_dist * min_dist
            positions = np.zeros((n_target, 3))
            velocities = np.zeros((n_target, 3))
            placed = 0
            attempts = 0
            while placed < n_target and attempts < max_attempts:
                attempts += 1
                y = rng.uniform(cup_bottom_y + 0.18, water_level_y - 0.18)
                x = rng.uniform(x_left_at_y(y) + 0.12, x_right_at_y(y) - 0.12)
                p = np.array([x, y, 0.0])
                ok = True
                for j in range(placed):
                    d = positions[j] - p
                    if d[0] * d[0] + d[1] * d[1] < min_dist_sq:
                        ok = False
                        break
                if not ok:
                    continue
                positions[placed] = p
                velocities[placed] = random_dir() * rng.uniform(0.45, 0.9)
                placed += 1
            if placed < n_target:
                n_target = placed
                positions = positions[:n_target]
                velocities = velocities[:n_target]
            min_dist = 2.0 * pr
            min_dist_sq = min_dist * min_dist
            dots = VGroup(*[
                Dot(
                    positions[i],
                    radius=pr,
                    color=interpolate_color("#B85A2B", "#D89A62", rng.uniform(0.1, 0.9)),
                ).set_stroke(width=0).set_color(BLUE_B)
                for i in range(n_target)
            ])
            return n_target, positions, velocities, min_dist_sq, min_dist, dots

        n0, positions, velocities, min_dist_sq, min_dist, dots = place_particles(100, 0.05)
        sim = {
            "n": n0,
            "pr": 0.05,
            "min_dist": min_dist,
            "min_dist_sq": min_dist_sq,
            "positions": positions,
            "velocities": velocities,
            "dots": dots,
        }

        moving = {"value": False}

        def particle_step(dt):
            if dt == 0 or not moving["value"] or sim["n"] == 0:
                return
            n = sim["n"]
            pr = sim["pr"]
            md2 = sim["min_dist_sq"]
            min_d = sim["min_dist"]
            pos = sim["positions"]
            vel = sim["velocities"]
            pos[:] += vel * dt

            for i in range(n):
                if pos[i, 1] < cup_bottom_y + pr:
                    pos[i, 1] = cup_bottom_y + pr
                    vel[i, 1] = abs(vel[i, 1])
                elif pos[i, 1] > water_level_y - pr:
                    pos[i, 1] = water_level_y - pr
                    vel[i, 1] = -abs(vel[i, 1])
                xl = x_left_at_y(pos[i, 1]) + pr
                xr = x_right_at_y(pos[i, 1]) - pr
                if pos[i, 0] < xl:
                    pos[i, 0] = xl
                    vel[i, 0] = abs(vel[i, 0])
                elif pos[i, 0] > xr:
                    pos[i, 0] = xr
                    vel[i, 0] = -abs(vel[i, 0])

            for i in range(n - 1):
                for j in range(i + 1, n):
                    d = pos[j] - pos[i]
                    dsq = d[0] * d[0] + d[1] * d[1]
                    if dsq >= md2:
                        continue
                    dist = np.sqrt(max(dsq, 1e-10))
                    nvec = d / dist if dist > 1e-6 else random_dir()
                    overlap = min_d - dist
                    pos[i] -= 0.5 * overlap * nvec
                    pos[j] += 0.5 * overlap * nvec
                    vi_n = np.dot(vel[i], nvec)
                    vj_n = np.dot(vel[j], nvec)
                    vel[i] += (vj_n - vi_n) * nvec
                    vel[j] += (vi_n - vj_n) * nvec

            for i, dot in enumerate(sim["dots"]):
                dot.move_to(pos[i])

        particles_label = TexText("100 particles", font_size=36, color=WHITE)
        particles_label.next_to(water_level, UP, buff=0.28)

        dots.add_updater(lambda m, dt: particle_step(dt))
        self.play(
            FadeIn(dots, lag_ratio=0.015),
            FadeIn(particles_label, shift=0.08 * DOWN),
            run_time=1.0,
        )  # ⏱️ t = 0:40.50
        self.add(dots)
        moving["value"] = True

        # self.wait(10)

        text_10_23 = TexText(r"In real life, \\ 1 glass of water $\approx 10^{23}$ particles", font_size=34)
        text_10_23.to_edge(DOWN, buff=0.45)
        text_10_23[19:24].set_color(BLUE_B)
        ants_text = TexText(r"$2\times10^{16}$ ants on planet earth", font_size=32)
        ants_text.to_edge(RIGHT, buff=0.5).shift(1.0 * UP+1.4*LEFT)
        ants_compare = TexText(r"$10^{23}$ = 10 million Earths worth of ants!", font_size=32)
        ants_compare.next_to(ants_text, DOWN, aligned_edge=LEFT, buff=0.3)
        quantum_text = TexText(r"not to mention quantum ", font_size=32)
        quantum_text.next_to(ants_compare, DOWN, aligned_edge=LEFT, buff=0.3)
        quantum_text2 = TexText(r"mechanical interactions...", font_size=32)
        quantum_text2.next_to(quantum_text, DOWN, aligned_edge=LEFT, buff=0.1)
        self.wait(0.5)  # ⏱️ t = 0:41.50
        self.play(FadeIn(text_10_23), run_time=1.5)  # ⏱️ t = 0:42.00
        wait_100_phase = 14.0
        fade_swap_out_rt = 0.85
        fade_swap_in_rt = 1.2
        wait_1000_phase = 30.5 - wait_100_phase - fade_swap_out_rt - fade_swap_in_rt
        self.wait(14)  # ⏱️ t = 0:43.50

        label_anchor = particles_label.get_center().copy()
        moving["value"] = False
        dots.clear_updaters()
        self.play(
            FadeOut(particles_label),
            FadeOut(dots),
            run_time=fade_swap_out_rt,
        )  # ⏱️ t = 0:57.50

        pr_1k = 0.016
        n1, pos1, vel1, md2_1, min_d_1, dots_1 = place_particles(200, pr_1k, max_attempts=600000)
        sim["n"] = n1
        sim["pr"] = pr_1k
        sim["min_dist"] = min_d_1
        sim["min_dist_sq"] = md2_1
        sim["positions"] = pos1
        sim["velocities"] = vel1
        sim["dots"] = dots_1
        dots = dots_1

        particles_label = TexText(r"200 particles", font_size=36, color=WHITE)
        particles_label.move_to(label_anchor)

        self.add(dots)
        dots.add_updater(lambda m, dt: particle_step(dt))
        moving["value"] = True
        self.play(
            FadeIn(particles_label, shift=0.06 * DOWN),
            FadeIn(dots, lag_ratio=0.004),
            run_time=fade_swap_in_rt,
        )  # ⏱️ t = 0:58.50
        self.wait(12)  # ⏱️ remainder of former 30.5s beat  # ⏱️ t = 0:59.50
        self.play(
            FadeOut(cup_label),
            FadeIn(ants_text, shift=0.08 * LEFT,run_time=1.5)
        )  # ⏱️ t = 1:11.50
        self.wait(7.5)  # ⏱️ t = 1:13.00
        self.play(
            FadeIn(ants_compare, shift=0.08 * LEFT,run_time=1.5)
        )  # ⏱️ t = 1:20.50
        self.wait(8.5)  # ⏱️ t = 1:22.00
        self.play(
            FadeIn(quantum_text, shift=0.08 * LEFT),
            FadeIn(quantum_text2, shift=0.08 * LEFT),
            run_time=1.5
        )  # ⏱️ t = 1:30.50
        self.wait(9.5)  # ⏱️ t = 1:32.00
        self.play(FadeOut(VGroup(ants_text, ants_compare, quantum_text,quantum_text2)), run_time=1.5)  # ⏱️ t = 1:41.50
        self.wait(13)  # ⏱️ t = 1:43.00

        # Stop particle motion, clear particles + bottom text
        moving["value"] = False
        dots.clear_updaters()
        self.play(
            FadeOut(dots),
            FadeOut(particles_label),
            FadeOut(text_10_23),
            run_time=2
        )  # ⏱️ t = 1:56.00

        # Macro-temperature view: T labels + warm/cold shading
        coffee_fill = Polygon(
            bl,
            br,
            np.array([wx1, water_level_y, 0.0]),
            np.array([wx0, water_level_y, 0.0]),
            fill_color="#CF6B45",
            fill_opacity=0.26,
            stroke_width=0,
        )
        cold_overlay = Rectangle(
            width=FRAME_WIDTH + 0.3,
            height=FRAME_HEIGHT + 0.3,
            fill_color="#4E6E9E",
            fill_opacity=0.18,
            stroke_width=0,
        )
        cold_overlay.move_to(ORIGIN)
        cold_overlay.set_z_index(-20)
        coffee_fill.set_z_index(-19)

        t_hot = Tex("T", font_size=120, color=WHITE).move_to(np.array([cx, -0.35, 0.0]))
        t_cold = Tex("T", font_size=52, color=WHITE).move_to(np.array([3.25, 1.55, 0.0]))

        self.play(
            FadeIn(cold_overlay),
            FadeIn(coffee_fill),
            FadeIn(t_hot),
            FadeIn(t_cold),
            run_time=2,
        )  # ⏱️ t = 1:58.00

        coffee_fill_cold = coffee_fill.copy().set_fill("#5A7CAD", opacity=0.23)
        t_hot_target = t_hot.copy().scale(0.45)
        self.play(
            Transform(coffee_fill, coffee_fill_cold),
            Transform(t_hot, t_hot_target),
            run_time=12,
            rate_func=linear,
        )  # ⏱️ t = 2:00.00
        self.wait(7)  # ⏱️ t = 2:12.00

        # Cool, slow particles return in the coffee region
        n_cool = 100
        cool_positions = np.zeros((n_cool, 3))
        cool_velocities = np.zeros((n_cool, 3))
        cool_radius = 0.042
        cool_min_dist = 2.0 * cool_radius
        cool_min_dist_sq = cool_min_dist * cool_min_dist

        placed = 0
        attempts = 0
        while placed < n_cool and attempts < 70000:
            attempts += 1
            y = rng.uniform(cup_bottom_y + 0.18, water_level_y - 0.18)
            x = rng.uniform(x_left_at_y(y) + 0.14, x_right_at_y(y) - 0.14)
            p = np.array([x, y, 0.0])
            ok = True
            for j in range(placed):
                d = cool_positions[j] - p
                if d[0] * d[0] + d[1] * d[1] < cool_min_dist_sq:
                    ok = False
                    break
            if not ok:
                continue
            cool_positions[placed] = p
            cool_velocities[placed] = random_dir() * rng.uniform(0.16, 0.3)
            placed += 1

        if placed < n_cool:
            n_cool = placed
            cool_positions = cool_positions[:n_cool]
            cool_velocities = cool_velocities[:n_cool]

        cool_color = interpolate_color("#4D78B8", "#7EA2D4", 0.25)
        cool_dots = VGroup(*[
            Dot(cool_positions[i], radius=cool_radius, color=cool_color).set_stroke(width=0)
            for i in range(n_cool)
        ])

        cool_move = {"value": False}

        def cool_particle_step(dt):
            if dt == 0 or not cool_move["value"] or n_cool == 0:
                return
            cool_positions[:] += cool_velocities * dt

            for i in range(n_cool):
                if cool_positions[i, 1] < cup_bottom_y + cool_radius:
                    cool_positions[i, 1] = cup_bottom_y + cool_radius
                    cool_velocities[i, 1] = abs(cool_velocities[i, 1])
                elif cool_positions[i, 1] > water_level_y - cool_radius:
                    cool_positions[i, 1] = water_level_y - cool_radius
                    cool_velocities[i, 1] = -abs(cool_velocities[i, 1])

                xl = x_left_at_y(cool_positions[i, 1]) + cool_radius
                xr = x_right_at_y(cool_positions[i, 1]) - cool_radius
                if cool_positions[i, 0] < xl:
                    cool_positions[i, 0] = xl
                    cool_velocities[i, 0] = abs(cool_velocities[i, 0])
                elif cool_positions[i, 0] > xr:
                    cool_positions[i, 0] = xr
                    cool_velocities[i, 0] = -abs(cool_velocities[i, 0])

            for i in range(n_cool - 1):
                for j in range(i + 1, n_cool):
                    d = cool_positions[j] - cool_positions[i]
                    dsq = d[0] * d[0] + d[1] * d[1]
                    if dsq >= cool_min_dist_sq:
                        continue
                    dist = np.sqrt(max(dsq, 1e-10))
                    nvec = d / dist if dist > 1e-6 else random_dir()
                    overlap = cool_min_dist - dist
                    cool_positions[i] -= 0.5 * overlap * nvec
                    cool_positions[j] += 0.5 * overlap * nvec
                    vi_n = np.dot(cool_velocities[i], nvec)
                    vj_n = np.dot(cool_velocities[j], nvec)
                    cool_velocities[i] += (vj_n - vi_n) * nvec
                    cool_velocities[j] += (vi_n - vj_n) * nvec

            for i, dot in enumerate(cool_dots):
                dot.move_to(cool_positions[i])

        cool_dots.add_updater(lambda m, dt: cool_particle_step(dt))

        # self.wait(0.6)
        self.play(FadeOut(t_hot),FadeOut(t_cold), FadeIn(cool_dots, lag_ratio=0.012), run_time=1.0)  # ⏱️ t = 2:19.00
        self.add(cool_dots)
        cool_move["value"] = True

        self.wait(0.5)  # ⏱️ t = 2:20.00
        self.play(
            LaggedStart(*[FlashAround(dot, stroke_width=1.8, color=WHITE, run_time=0.15) for dot in cool_dots], lag_ratio=0.01),
            run_time=3,
        )  # ⏱️ t = 2:20.50
        self.wait(8.5)  # ⏱️ t = 2:20.65
        # self.wait(2.85)   ##REMOVE LATER  # ⏱️ t = 2:29.15
        self.play(FadeIn(t_hot),FadeIn(t_cold))  # ⏱️ t = 2:32.00
        self.wait(2)  # ⏱️ t = 2:33.00
        self.play(FadeOut(t_hot),FadeOut(t_cold))  # ⏱️ t = 2:35.00



        # self.play(
        #     Indicate(t_hot, color=WHITE, scale_factor=1.08),
        #     Indicate(t_cold, color=WHITE, scale_factor=1.08),
        #     run_time=1.0,
        # )

        # ---------------------------
        # Part 4: Macroscopic vs Microscopic split view
        # ---------------------------
        self.wait(13)  # ⏱️ t = 2:36.00

        cool_move["value"] = False
        cool_dots.clear_updaters()
        self.play(
            FadeOut(VGroup(cup_group, surface_line, surface_hatch, coffee_fill, cold_overlay, cool_dots)),
            run_time=2,
        )  # ⏱️ t = 2:49.00

        divider = Line(
            np.array([0.0, -FRAME_Y_RADIUS + 0.3, 0.0]),
            np.array([0.0, FRAME_Y_RADIUS - 0.3, 0.0]),
            stroke_width=4,
            stroke_color=GREY_A,
        )
        macro_title = TexText("Macroscopic", font_size=54).move_to(np.array([-3.55, 3.15, 0.0]))
        micro_title = TexText("Microscopic", font_size=54).move_to(np.array([3.55, 3.15, 0.0]))
        macro_ul = Underline(macro_title, buff=0.07, stroke_width=2)
        micro_ul = Underline(micro_title, buff=0.07, stroke_width=2)

        self.play(
            ShowCreation(divider),
            FadeIn(macro_title, shift=0.1 * DOWN),
            FadeIn(micro_title, shift=0.1 * DOWN),
            ShowCreation(macro_ul),
            ShowCreation(micro_ul),
            run_time=2.0,
        )  # ⏱️ t = 2:51.00


        def make_small_cup(center, scale=0.62):
            c_bottom_y = -1.55
            c_top_y = 1.2
            c_half_w_bottom = 0.9
            c_half_w_top = 1.08
            c_cx = 0.0
            c_bl = np.array([c_cx - c_half_w_bottom, c_bottom_y, 0.0])
            c_br = np.array([c_cx + c_half_w_bottom, c_bottom_y, 0.0])
            c_tl = np.array([c_cx - c_half_w_top, c_top_y, 0.0])
            c_tr = np.array([c_cx + c_half_w_top, c_top_y, 0.0])
            c_left = Line(c_bl, c_tl, stroke_width=6)
            c_right = Line(c_br, c_tr, stroke_width=6)
            c_bottom = Line(c_bl, c_br, stroke_width=6)
            c_water_y = 0.35
            tt = (c_water_y - c_bottom_y) / (c_top_y - c_bottom_y)
            c_wx0 = c_bl[0] + tt * (c_tl[0] - c_bl[0])
            c_wx1 = c_br[0] + tt * (c_tr[0] - c_br[0])
            c_water = Line(np.array([c_wx0, c_water_y, 0.0]), np.array([c_wx1, c_water_y, 0.0]), stroke_width=4)
            c_surface = Line(
                np.array([-FRAME_X_RADIUS/2 + 0.5, c_bottom_y, 0.0]),
                np.array([FRAME_X_RADIUS/2 - 0.5, c_bottom_y, 0.0]),
                stroke_width=4,
            ).set_color(LIGHT_BROWN)
            cup_outline = VGroup(c_left, c_right, c_bottom, c_water, c_surface)
            cup_outline.scale(scale)
            cup_outline.move_to(center)
            return cup_outline

        # Left (macroscopic): cup + warm/cold shades, no particles
        macro_cup_center = np.array([-4.5, 0.7, 0.0])
        macro_cup = make_small_cup(macro_cup_center, scale=0.62)
        macro_left, macro_right, macro_bottom, macro_water, macro_surface = macro_cup
        macro_poly = Polygon(
            macro_bottom.get_start(),
            macro_bottom.get_end(),
            macro_water.get_end(),
            macro_water.get_start(),
            stroke_width=0,
            fill_color="#CF6B45",
            fill_opacity=0.25,
        )
        macro_blue = Rectangle(
            width=FRAME_WIDTH,
            height=FRAME_HEIGHT,
            stroke_width=0,
            fill_color="#4E6E9E",
            fill_opacity=0.16,
        ).move_to(ORIGIN)
        macro_blue.set_z_index(-30)
        macro_poly.set_z_index(-29)

        macro_bullets = VGroup(
            TexText(r"$\bullet$ Temperature", font_size=36),
            TexText(r"$\bullet$ Pressure", font_size=36),
            TexText(r"$\bullet$ Volume", font_size=36),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        macro_bullets.next_to(macro_cup, RIGHT, buff=0.05)
        self.wait(1)  # ⏱️ t = 2:53.00
        self.play(
            FadeIn(macro_blue),
            FadeIn(macro_poly),
            FadeIn(macro_cup),
            run_time=2,
        )  # ⏱️ t = 2:54.00

        # Right (microscopic): cup + 100 static particles
        micro_cup_center = np.array([2.25, 0.7, 0.0])
        micro_cup = make_small_cup(micro_cup_center, scale=0.62)
        micro_left, micro_right, micro_bottom, micro_water, micro_surface = micro_cup

        # Approximate liquid area with a small trapezoid for particle placement
        m_bl = micro_bottom.get_start()
        m_br = micro_bottom.get_end()
        m_tl = micro_water.get_start()
        m_tr = micro_water.get_end()

        def m_x_left(y):
            dy = (m_tl[1] - m_bl[1]) if abs(m_tl[1] - m_bl[1]) > 1e-9 else 1.0
            t = (y - m_bl[1]) / dy
            return m_bl[0] + t * (m_tl[0] - m_bl[0])

        def m_x_right(y):
            dy = (m_tr[1] - m_br[1]) if abs(m_tr[1] - m_br[1]) > 1e-9 else 1.0
            t = (y - m_br[1]) / dy
            return m_br[0] + t * (m_tr[0] - m_br[0])

        micro_n = 100
        micro_pr = 0.018
        micro_min_d2 = (2.0 * micro_pr) ** 2
        micro_positions = []
        tries = 0
        while len(micro_positions) < micro_n and tries < 30000:
            tries += 1
            y = rng.uniform(m_bl[1] + 0.06, m_tl[1] - 0.06)
            x = rng.uniform(m_x_left(y) + 0.05, m_x_right(y) - 0.05)
            p = np.array([x, y, 0.0])
            good = True
            for q in micro_positions:
                d = q - p
                if d[0] * d[0] + d[1] * d[1] < micro_min_d2:
                    good = False
                    break
            if good:
                micro_positions.append(p)

        micro_dots = VGroup(*[
            Dot(p, radius=micro_pr, color=interpolate_color("#5E84BD", "#86A8D7", rng.uniform(0.15, 0.65))).set_stroke(width=0)
            for p in micro_positions
        ])

        micro_bullets = VGroup(
            TexText(r"$\bullet$ Particle momentum", font_size=34),
            TexText(r"$\bullet$ Kinetic energies", font_size=34),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        micro_bullets.next_to(micro_cup, RIGHT, buff=0.15).shift(0.3*LEFT)

        self.wait(4)  # ⏱️ t = 2:56.00
        self.play(
            FadeIn(macro_bullets[0], lag_ratio=0.12)
        )  # ⏱️ t = 3:00.00
        self.play(
            FadeIn(macro_bullets[1], lag_ratio=0.12)
        )  # ⏱️ t = 3:01.00
        self.play(
            FadeIn(macro_bullets[2], lag_ratio=0.12)
        )  # ⏱️ t = 3:02.00
        self.wait(7)  # ⏱️ t = 3:03.00
        self.play(
            FadeIn(micro_cup),
            FadeIn(micro_dots, lag_ratio=0.01),
            run_time=2,
        )  # ⏱️ t = 3:10.00
        self.wait(1)  # ⏱️ t = 3:12.00
        self.play(
            FadeIn(micro_bullets[0], lag_ratio=0.15)
        )  # ⏱️ t = 3:13.00
        self.play(
            FadeIn(micro_bullets[1], lag_ratio=0.15)
        )  # ⏱️ t = 3:14.00
        self.wait(8)  # ⏱️ t = 3:15.00
        self.play(
            LaggedStart(*[FlashAround(dot, stroke_width=1.8, color=WHITE, run_time=0.15) for dot in micro_dots], lag_ratio=0.01),
            run_time=2,
        )  # ⏱️ t = 3:23.00
        # self.wait(1.85) ##COMMENT OUT  # ⏱️ t = 3:23.15
        self.wait(2.5)  # ⏱️ t = 3:25.00
        self.play(
            FlashAround(macro_bullets, color=WHITE, stroke_width=3),
            run_time=2,
        )  # ⏱️ t = 3:27.50
        self.wait(2.5)  # ⏱️ t = 3:29.50
        thermo_text = TexText("Thermodynamics", font_size=78).set_color_by_gradient(ORANGE,BLUE)
        thermo_text.move_to(np.array([-3.35, -2.05, 0.0]))
        self.play(DrawBorderThenFill(thermo_text), run_time=3)  # ⏱️ t = 3:32.00
        self.wait(7)  # ⏱️ t = 3:35.00

        # ---------------------------
        # Part 5: Impossible heating + history on macro panel
        # ---------------------------
        part4_group = VGroup(
            divider,
            macro_title,
            micro_title,
            macro_ul,
            micro_ul,
            macro_blue,
            macro_poly,
            macro_cup,
            macro_bullets,
            micro_cup,
            micro_dots,
            micro_bullets,
            thermo_text,
        )

        self.play(FadeOut(part4_group), run_time=2)  # ⏱️ t = 3:42.00

        # Large glass + surface (same geometry as earlier cup section)
        coffee_fill_scene = Polygon(
            bl,
            br,
            np.array([wx1, water_level_y, 0.0]),
            np.array([wx0, water_level_y, 0.0]),
            fill_color="#CF6B45",
            fill_opacity=0.28,
            stroke_width=0,
        )
        cold_overlay_scene = Rectangle(
            width=FRAME_WIDTH + 0.3,
            height=FRAME_HEIGHT + 0.3,
            fill_color="#4E6E9E",
            fill_opacity=0.18,
            stroke_width=0,
        ).move_to(ORIGIN)
        cold_overlay_scene.set_z_index(-20)
        coffee_fill_scene.set_z_index(-19)

        t_hot_scene = Tex("T", font_size=120, color=WHITE).move_to(np.array([cx, -0.35, 0.0]))
        t_cold_scene = Tex("T", font_size=52, color=WHITE).move_to(np.array([3.25, 1.55, 0.0]))

        coffee_scene_group = VGroup(
            cold_overlay_scene,
            coffee_fill_scene,
            cup_group,
            surface_line,
            surface_hatch,
            t_hot_scene,
            t_cold_scene,
        )
        self.play(FadeIn(coffee_scene_group, lag_ratio=0.05), run_time=2)  # ⏱️ t = 3:44.00

        coffee_fill_hotter = coffee_fill_scene.copy().set_fill("#FF4A1C", opacity=0.42)
        t_hot_hotter = t_hot_scene.copy().scale(1.38).shift(0.12 * UP)
        self.play(
            Transform(coffee_fill_scene, coffee_fill_hotter),
            Transform(t_hot_scene, t_hot_hotter),
            run_time=3.0,
            rate_func=smooth,
        )  # ⏱️ t = 3:46.00

        x_size = 1.35
        red_x = VGroup(
            Line(np.array([-1, -1, 0]), np.array([1, 1, 0]), color=RED, stroke_width=14),
            Line(np.array([-1, 1, 0]), np.array([1, -1, 0]), color=RED, stroke_width=14),
        )
        red_x.scale(x_size / 2)
        red_x.move_to(np.array([4.35, 0.55, 0.0]))
        never_happens = TexText(r"Never \\ happens", font_size=40, color=WHITE)
        never_happens.next_to(red_x, DOWN, buff=0.38)

        self.play(
            ShowCreation(red_x, run_time=1.0),
            FadeIn(never_happens, shift=0.12 * UP),
            run_time=1.0,
        )  # ⏱️ t = 3:49.00
        self.wait(10)  # ⏱️ t = 3:50.00

        energy_question = TexText("But energy would still be conserved?", font_size=34, color=WHITE)
        energy_question.next_to(surface_line, DOWN, buff=0.4)
        self.play(FadeIn(energy_question, shift=0.1 * UP), run_time=1.5)  # ⏱️ t = 4:00.00
        self.wait(1.5)  # ⏱️ t = 4:01.50

        impossible_group = VGroup(
            coffee_scene_group,
            red_x,
            never_happens,
            energy_question,
        )
        self.play(FadeOut(impossible_group), run_time=1.5)  # ⏱️ t = 4:03.00

        self.play(FadeIn(part4_group), run_time=2)  # ⏱️ t = 4:04.50
        self.wait(3.5)  # ⏱️ t = 4:06.50
        macro_history = TexText("Discovered in early/mid 19th century,", font_size=30, color=WHITE)
        macro_history.next_to(macro_ul, DOWN, buff=0.22)
        self.play(FadeIn(macro_history, shift=0.08 * DOWN), run_time=1.5)  # ⏱️ t = 4:10.00
        self.wait(6)  # ⏱️ t = 4:11.50

        macro_shift_block = VGroup(macro_cup, macro_poly, macro_bullets)
        # self.play(macro_shift_block.animate.shift(0.75 * DOWN), run_time=1.0)

        via_experiment = TexText("via experiment.", font_size=30, color=WHITE)
        via_experiment.next_to(macro_history, DOWN, buff=0.2).align_to(macro_history, LEFT)
        self.play(FadeIn(via_experiment, shift=0.08 * DOWN), run_time=1.5)  # ⏱️ t = 4:17.50
        self.wait(3)  # ⏱️ t = 4:19.00

        # ---------------------------
        # Part 6: Statistical physics contrast + series outline
        # ---------------------------
        atoms_discovered = TexText("Only after atoms discovered", font_size=30, color=WHITE)
        atoms_discovered.next_to(micro_ul, DOWN, buff=0.22)
        late_19th = TexText("(late 19th century)", font_size=28, color=WHITE)
        late_19th.next_to(atoms_discovered, DOWN, buff=0.2).align_to(atoms_discovered, LEFT)
        self.play(
            FadeIn(atoms_discovered, shift=0.08 * DOWN),
            run_time=1.5,
        )  # ⏱️ t = 4:22.00
        self.play(
            FadeIn(late_19th, shift=0.08 * DOWN),
            run_time=1.5,
        )  # ⏱️ t = 4:23.50
        self.wait(5)  # ⏱️ t = 4:25.00

        statistical_text = TexText("Statistical Physics", font_size=78, color=WHITE).set_color_by_gradient(YELLOW,PINK)
        statistical_text.move_to(np.array([3.35, -2.05, 0.0]))
        self.play(DrawBorderThenFill(statistical_text), run_time=3)  # ⏱️ t = 4:30.00
        self.play(
            LaggedStart(*[FlashAround(dot, stroke_width=1.8, color=WHITE, run_time=0.15) for dot in micro_dots], lag_ratio=0.01),
            run_time=2,
        )  # ⏱️ t = 4:33.00
        # self.wait(1.85) ##REMOVE  # ⏱️ t = 4:33.15
        self.wait(7)  # ⏱️ t = 4:35.00

        what_happens = TexText("What happens", font_size=42, color=WHITE)
        what_happens.next_to(thermo_text, DOWN, buff=0.25)
        why_happens = TexText("Why it happens", font_size=42, color=WHITE)
        why_happens.next_to(statistical_text, DOWN, buff=0.25)
        self.play(
            FadeIn(what_happens, shift=0.08 * DOWN),
            run_time=1.5,
        )  # ⏱️ t = 4:42.00
        self.wait(1.5)  # ⏱️ t = 4:43.50
        self.play(
            FadeIn(why_happens, shift=0.08 * DOWN),
            run_time=1.5,
        )  # ⏱️ t = 4:45.00
        self.wait(4.5)  # ⏱️ t = 4:46.50

        pre_series_group = VGroup(
            divider,
            macro_title,
            micro_title,
            macro_ul,
            micro_ul,
            macro_blue,
            macro_poly,
            macro_cup,
            macro_bullets,
            micro_cup,
            micro_dots,
            micro_bullets,
            thermo_text,
            macro_history,
            via_experiment,
            atoms_discovered,
            late_19th,
            statistical_text,
            what_happens,
            why_happens,
        )
        self.play(FadeOut(pre_series_group), run_time=2)  # ⏱️ t = 4:51.00

        series_title = TexText("This series: Thermodynamics", font_size=56, color=WHITE)
        series_title.to_edge(UP, buff=0.4)
        series_title[11:25].set_color_by_gradient(ORANGE,BLUE)
        series_ul = Underline(series_title, buff=0.08, stroke_width=2)

        series_items = VGroup(
            TexText(r"$\bullet$ Temperature", font_size=34),
            TexText(r"$\bullet$ Heat", font_size=34),
            TexText(r"$\bullet$ Zeroth Law of Thermodynamics", font_size=34),
            TexText(r"$\bullet$ Work", font_size=34),
            TexText(r"$\bullet$ First Law of Thermodynamics", font_size=34),
            TexText(r"$\bullet$ Second Law of Thermodynamics", font_size=34),
            TexText(r"$\bullet$ Systems, States", font_size=34),
            TexText(r"$\bullet$ Thermodynamic Processes", font_size=34),
            TexText(r"$\bullet$ Thermodynamic Cycles", font_size=34),
            TexText(r"$\bullet$ Entropy", font_size=34),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        series_items.next_to(series_ul, DOWN, buff=0.35)
        series_items[0][1:12].set_color_by_gradient(vibrant_red,BLUE)
        series_items[1][1:6].set_color(vibrant_red)
        series_items[2][12:26].set_color_by_gradient(ORANGE,BLUE)
        series_items[3][1:6].set_color(PURPLE_A)
        series_items[4][11:25].set_color_by_gradient(ORANGE,BLUE)
        series_items[5][12:26].set_color_by_gradient(ORANGE,BLUE)
        series_items[7][1:14].set_color_by_gradient(ORANGE,BLUE)
        series_items[8][1:14].set_color_by_gradient(ORANGE,BLUE)
        series_items[9][1:9].set_color(TEAL_B)


        stat_ref = TexText(r"Statistical Physics \\ referenced when useful", font_size=40, color=WHITE)
        stat_ref.next_to(series_items, DOWN, buff=0.5)
        stat_ref[0:18].set_color_by_gradient(YELLOW,PINK)
        stat_box = SurroundingRectangle(stat_ref, buff=0.18, stroke_width=3, color=WHITE)
        # self.wait(0.5)
        self.play(
            FadeIn(series_title, shift=0.08 * DOWN),
            ShowCreation(series_ul),
            run_time=1.5,
        )  # ⏱️ t = 4:53.00
        self.play(FadeIn(series_items, lag_ratio=0.1), run_time=3)  # ⏱️ t = 4:54.50
        self.wait(2.5)  # ⏱️ t = 4:57.50
        self.play(
            FadeInByLetter(stat_ref),
            ShowCreation(stat_box),
            run_time=2,
        )  # ⏱️ t = 5:00.00
        self.wait(5.5)  # ⏱️ t = 5:02.00

        # ---------------------------
        # Part 7: This series -> This lecture / Next lecture
        # ---------------------------
        short_series_title = TexText("This series", font_size=56, color=WHITE)
        short_series_title.move_to(series_title.get_center())
        short_series_ul = Underline(short_series_title, buff=0.08, stroke_width=2)
        short_series_ul.move_to(series_ul.get_center())

        self.play(
            Transform(series_title, short_series_title),
            Transform(series_ul, short_series_ul),
            FadeOut(stat_ref),
            FadeOut(stat_box),
            run_time=1.5,
        )  # ⏱️ t = 5:07.50

        series_panel = VGroup(series_title, series_ul, series_items)
        self.play(series_panel.animate.shift(4 * RIGHT), run_time=1.5)  # ⏱️ t = 5:09.00

        lecture_title = TexText("This lecture:", font_size=52, color=WHITE)
        lecture_title.move_to(np.array([-3.25, series_title.get_y(), 0.0]))
        lecture_ul = Underline(lecture_title, buff=0.08, stroke_width=2)
        self.play(
            DrawBorderThenFill(lecture_title),
            ShowCreation(lecture_ul),
            run_time=1.5,
        )  # ⏱️ t = 5:10.50

        lecture_points = VGroup(
            TexText(r"1. Thermodynamics: What can and", font_size=36, color=WHITE),
            TexText(r"cannot happen", font_size=36, color=WHITE),
            TexText(r"2. Real systems: $10^{23}$+ moving parts", font_size=36, color=WHITE),
            TexText(r"3. Thermodynamics: macroscopic;", font_size=36, color=WHITE),
            TexText(r"Statistical Physics: microscopic", font_size=36, color=WHITE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.6)
        lecture_points.next_to(lecture_ul, DOWN, buff=0.28)
        lecture_points[1].shift(0.4*RIGHT+0.5*UP)
        lecture_points[4].shift(0.4*RIGHT+0.4*UP)
        lecture_points[2].shift(0.7*UP)
        lecture_points[3].shift(0.9*UP)
        lecture_points[4].shift(1*UP)
        lecture_points[0][2:16].set_color_by_gradient(ORANGE,BLUE)
        lecture_points[3][2:16].set_color_by_gradient(ORANGE,BLUE)
        lecture_points[4][0:18].set_color_by_gradient(YELLOW,PINK)

        self.play(FadeInByLetter(lecture_points[0]), run_time=1.5)  # ⏱️ t = 5:12.00
        self.play(FadeInByLetter(lecture_points[1]), run_time=1)  # ⏱️ t = 5:13.50

        self.wait(6.5)  # ⏱️ t = 5:14.50
        self.play(FadeInByLetter(lecture_points[2]), run_time=1.5)  # ⏱️ t = 5:21.00
        self.wait(14.5)  # ⏱️ t = 5:22.50
        self.play(FadeInByLetter(lecture_points[3]), run_time=1.5)  # ⏱️ t = 5:37.00
        self.play(FadeInByLetter(lecture_points[4]), run_time=1)  # ⏱️ t = 5:38.50
        self.wait(12.5)  # ⏱️ t = 5:39.50

        # self.wait(1.0)
        self.play(LaggedStart(*[FlashAround(series_item, stroke_width=1.8, color=WHITE, run_time=0.15) for series_item in series_items], lag_ratio=0.01),run_time=3)  # ⏱️ t = 5:52.00
        # self.wait(2.85) ##REMOVE  # ⏱️ t = 5:52.15
        self.wait(3)  # ⏱️ t = 5:55.00
        next_title = TexText("Next Lecture:", font_size=52, color=WHITE)
        next_title.next_to(lecture_points, DOWN, buff=0.8)
        next_ul = Underline(next_title, buff=0.08, stroke_width=2)
        self.play(
            FadeIn(next_title, shift=0.08 * DOWN),
            ShowCreation(next_ul),
            run_time=1.5,
        )  # ⏱️ t = 5:58.00
        self.wait(0.5)  # ⏱️ t = 5:59.50

        next_topic = TexText("Temperature", font_size=64, color=WHITE).set_color_by_gradient(vibrant_red,BLUE)
        next_topic.next_to(next_ul, DOWN, buff=0.3)
        self.play(DrawBorderThenFill(next_topic), run_time=2)  # ⏱️ t = 6:00.00
        self.wait(10.0)  # ⏱️ t = 6:02.00

        final_group = VGroup(
            series_panel,
            lecture_title,
            lecture_ul,
            lecture_points,
            next_title,
            next_ul,
            next_topic,
        )
        self.play(FadeOut(final_group), run_time=2)  # ⏱️ t = 6:12.00


        logo = ImageMobject('/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Logo/Logo_white.png')
        # logo.scale(0.5)
        logo.fix_in_frame()
        logo.shift(3*UP+2.5*RIGHT)

        logo_text = TexText(r"DECIPHER PHYSICS", font_size=36).set_color(WHITE)
        logo_text.fix_in_frame()
        logo_text.next_to(logo, DOWN, buff=0.05).shift(1*UP)

        # self.wait(1)
        self.play(FadeIn(logo), DrawBorderThenFill(logo_text), run_time=1.5)  # ⏱️ t = 6:14.00
        self.wait(0.5)  # ⏱️ t = 6:15.50

        bullet_strings = [
            r"$\bullet$ 200+ Practice questions for channel videos \\ \& GCSE physics",
            r"$\bullet$ Interactive Lessons on this video and more",
            r"$\bullet$ Completely free",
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
            self.play(animation, run_time=1.0)  # ⏱️ t = 6:16.00
            self.wait(0.2)  # ⏱️ t = 6:17.00

        app_store_text = TexText(r"iOS App Store: Decipher Physics (link in desc.)", font_size=32).set_color(GREY_B)
        app_store_text.fix_in_frame()

        website_text = TexText(r"Website version: www.decipherphysics.com", font_size=32).set_color(GREY_B)
        website_text.fix_in_frame()
        website_text.next_to(bullets, DOWN, aligned_edge=LEFT, buff=1)
        app_store_text.next_to(website_text, DOWN, aligned_edge=LEFT, buff=0.35)

        self.play(FadeIn(app_store_text), run_time=1.0)  # ⏱️ t = 6:17.20
        self.play(FadeIn(website_text), run_time=1.0)  # ⏱️ t = 6:18.20
        self.wait(3.4)  # ⏱️ t = 6:19.20

        outro_group = Group(logo, logo_text, bullets, app_store_text, website_text)
        self.play(*(FadeOut(mob) for mob in outro_group), run_time=2.0)  # ⏱️ t = 6:22.60
        self.wait(0.5)  # ⏱️ t = 6:24.60



class ThermoContext2(Scene):
    """Coffee cup + atmospheric gas: heat-colour coupling, elastic collisions, cold top boundary."""

    def construct(self):
        rng = np.random.default_rng(202)
        particle_radius = 0.065
        max_speed = 1.02
        min_speed = 0.14
        gas_speed_scale = 1.65  # gas moves faster than coffee at same heat
        pr = particle_radius
        min_dist = 2.0 * pr
        min_dist_sq = min_dist * min_dist

        cold_blue = "#153A8C"
        hot_red = "#C41E1E"
        bar_cold = "#0A1F55"
        bar_hot = "#8B0000"

        cup_bottom_y = -2.05
        cup_top_y = 2.05
        water_level_y = 0.75
        cx = 0.0
        half_w_bot = 1.05
        half_w_top = 1.35
        bl = np.array([cx - half_w_bot, cup_bottom_y, 0])
        br = np.array([cx + half_w_bot, cup_bottom_y, 0])
        tl = np.array([cx - half_w_top, cup_top_y, 0])
        tr = np.array([cx + half_w_top, cup_top_y, 0])

        left_wall = Line(bl, tl, stroke_width=7)
        right_wall = Line(br, tr, stroke_width=7)
        cup_bottom_seg = Line(bl, br, stroke_width=7)
        surface_y = cup_bottom_y
        surface_left = -FRAME_X_RADIUS + 0.35
        surface_right = FRAME_X_RADIUS - 0.35
        surface_line = Line(
            np.array([surface_left, surface_y, 0]),
            np.array([surface_right, surface_y, 0]),
            stroke_width=6,
        )
        water_x0 = bl[0] + (tl[0] - bl[0]) * (water_level_y - cup_bottom_y) / (cup_top_y - cup_bottom_y)
        water_x1 = br[0] + (tr[0] - br[0]) * (water_level_y - cup_bottom_y) / (cup_top_y - cup_bottom_y)
        water_level = Line(
            np.array([water_x0, water_level_y, 0]),
            np.array([water_x1, water_level_y, 0]),
            stroke_width=5,
        )
        cup_mobs = VGroup(left_wall, right_wall, cup_bottom_seg, water_level)

        def x_left_at_y(y):
            t = (y - cup_bottom_y) / (cup_top_y - cup_bottom_y)
            return bl[0] + t * (tl[0] - bl[0])

        def x_right_at_y(y):
            t = (y - cup_bottom_y) / (cup_top_y - cup_bottom_y)
            return br[0] + t * (tr[0] - br[0])

        def in_liquid_xy(x, y, margin=0.0):
            if y < cup_bottom_y + margin or y > water_level_y - margin:
                return False
            return x_left_at_y(y) + margin <= x <= x_right_at_y(y) - margin

        def hatch_backslash_under_line(line, n=36, slash_len=0.11, gap=0.05):
            a, b = line.get_start(), line.get_end()
            x0, x1 = min(a[0], b[0]), max(a[0], b[0])
            y_line = 0.5 * (a[1] + b[1])
            y0 = y_line - gap
            g = VGroup()
            for k in range(n):
                t = (k + 0.5) / n
                cx_ = x0 + t * (x1 - x0)
                dx = slash_len / np.sqrt(2.0)
                dy = slash_len / np.sqrt(2.0)
                g.add(
                    Line(
                        [cx_ + dx * 0.5, y0 - dy * 0.5, 0],
                        [cx_ - dx * 0.5, y0 + dy * 0.5, 0],
                        stroke_width=2.2,
                        stroke_color=GREY_B,
                    )
                )
            return g

        surface_hatch = hatch_backslash_under_line(surface_line)

        cup_title = VGroup(
            TexText("Cup of", font_size=38),
            TexText("coffee", font_size=38),
        ).arrange(DOWN, buff=0.06)
        cup_title.next_to(cup_mobs, RIGHT, buff=0.55).align_to(water_level, UP).shift(0.35 * DOWN)

        n_segments = 48
        bar_w = FRAME_WIDTH - 1.2
        bar_h = 0.38
        bar_left_x = -bar_w / 2
        bar_y = -FRAME_Y_RADIUS + 0.55
        spectrum = VGroup()
        for s in range(n_segments):
            t = s / max(1, n_segments - 1)
            c = interpolate_color(bar_cold, bar_hot, t)
            seg = Rectangle(
                width=bar_w / n_segments,
                height=bar_h,
                stroke_width=0,
                fill_color=c,
                fill_opacity=1,
            )
            seg.move_to(np.array([bar_left_x + (s + 0.5) * bar_w / n_segments, bar_y, 0]))
            spectrum.add(seg)
        cold_lbl = TexText("Cold", font_size=34).next_to(spectrum, LEFT, buff=0.25)
        hot_lbl = TexText("Hot", font_size=34).next_to(spectrum, RIGHT, buff=0.25)
        bar_group = VGroup(spectrum, cold_lbl, hot_lbl)

        imagine = TexText(r"Imagine this, but $10^{21}$ times as large", font_size=34)

        n_coffee = 56
        n_gas = 100
        total_n = n_coffee + n_gas
        positions = np.zeros((total_n, 3))
        velocities = np.zeros((total_n, 3))
        heat = np.zeros(total_n)
        is_gas = np.zeros(total_n, dtype=bool)

        def random_dir():
            ang = rng.uniform(0, 2 * np.pi)
            return np.array([np.cos(ang), np.sin(ang), 0.0])

        def speed_from_heat(h, is_gas_particle=False):
            h = float(np.clip(h, 0.0, 1.0))
            base = min_speed + h * (max_speed - min_speed)
            if is_gas_particle:
                sp = base * gas_speed_scale
                return float(np.clip(sp, min_speed * 1.15, max_speed * 1.45))
            return base

        def enforce_speed(i):
            sp = speed_from_heat(heat[i], is_gas_particle=is_gas[i])
            v = velocities[i]
            m = np.linalg.norm(v[:2])
            if m < 1e-8:
                velocities[i] = random_dir() * sp
            else:
                velocities[i] = np.array([v[0] / m * sp, v[1] / m * sp, 0.0])

        def color_from_heat(h):
            h = float(np.clip(h, 0.0, 1.0))
            return interpolate_color(cold_blue, hot_red, h)

        spacing = 3.6 * pr
        coffee_positions = []
        y = cup_bottom_y + 0.22
        while y < water_level_y - 0.22 and len(coffee_positions) < n_coffee + 80:
            x = x_left_at_y(y) + 0.2
            while x < x_right_at_y(y) - 0.2 and len(coffee_positions) < n_coffee + 80:
                if in_liquid_xy(x, y, 0.08):
                    coffee_positions.append(np.array([x, y, 0.0]))
                x += spacing
            y += spacing
        rng.shuffle(coffee_positions)
        coffee_positions = coffee_positions[:n_coffee]

        gas_positions = []
        attempts = 0
        while len(gas_positions) < n_gas and attempts < 12000:
            attempts += 1
            x = rng.uniform(-FRAME_X_RADIUS + 0.45, FRAME_X_RADIUS - 0.45)
            y = rng.uniform(surface_y + 0.35, FRAME_Y_RADIUS - 0.45)
            if in_liquid_xy(x, y, 0.0):
                continue
            gas_positions.append(np.array([x, y, 0.0]))
        gas_positions = gas_positions[:n_gas]

        for i, p in enumerate(coffee_positions):
            positions[i] = p
            heat[i] = 1.0
            is_gas[i] = False
            velocities[i] = random_dir() * speed_from_heat(heat[i], is_gas_particle=False)
        for j, p in enumerate(gas_positions):
            idx = n_coffee + j
            positions[idx] = p
            heat[idx] = 0.0
            is_gas[idx] = True
            velocities[idx] = random_dir() * speed_from_heat(heat[idx], is_gas_particle=True)

        dots = VGroup()
        for i in range(total_n):
            d = Dot(positions[i], radius=pr, color=color_from_heat(heat[i]))
            d.set_stroke(width=0)
            dots.add(d)

        x_screen_lo = -FRAME_X_RADIUS + 0.38
        x_screen_hi = FRAME_X_RADIUS - 0.38
        y_screen_lo = surface_y + pr
        y_screen_hi = FRAME_Y_RADIUS - 0.38

        def push_gas_out_of_liquid(i):
            if not in_liquid_xy(positions[i, 0], positions[i, 1], -0.02):
                return
            positions[i, 1] = max(positions[i, 1], water_level_y + min_dist)
            if in_liquid_xy(positions[i, 0], positions[i, 1], 0.0):
                positions[i, 0] += rng.choice([-1.0, 1.0]) * min_dist * 1.2
            velocities[i, 1] = abs(velocities[i, 1])

        def clip_coffee(i):
            x, y = positions[i, 0], positions[i, 1]
            if y < cup_bottom_y + pr:
                positions[i, 1] = cup_bottom_y + pr
                velocities[i, 1] = abs(velocities[i, 1])
            elif y > water_level_y - pr:
                positions[i, 1] = water_level_y - pr
                velocities[i, 1] = -abs(velocities[i, 1])
            xl, xr = x_left_at_y(positions[i, 1]), x_right_at_y(positions[i, 1])
            if positions[i, 0] < xl + pr:
                positions[i, 0] = xl + pr
                velocities[i, 0] = abs(velocities[i, 0])
            elif positions[i, 0] > xr - pr:
                positions[i, 0] = xr - pr
                velocities[i, 0] = -abs(velocities[i, 0])

        def exchange_heat(i, j):
            h_i, h_j = float(heat[i]), float(heat[j])
            avg_h = 0.5 * (h_i + h_j)
            exchange = 0.08 + 0.38 * (1.0 - avg_h)
            delta = h_j - h_i
            heat[i] = np.clip(h_i + exchange * delta, 0.0, 1.0)
            heat[j] = np.clip(h_j - exchange * delta, 0.0, 1.0)

        def ensure_diag(i):
            v = velocities[i].copy()
            sp = np.linalg.norm(v[:2])
            if sp < 1e-7:
                return
            mc = 0.16 * sp
            if abs(v[0]) < mc:
                v[0] = np.sign(v[0]) * mc if abs(v[0]) > 1e-6 else rng.choice([-1.0, 1.0]) * mc
            if abs(v[1]) < mc:
                v[1] = np.sign(v[1]) * mc if abs(v[1]) > 1e-6 else rng.choice([-1.0, 1.0]) * mc
            v[2] = 0.0
            velocities[i] = v / (np.linalg.norm(v[:2]) + 1e-10) * sp

        sim_on = {"value": False}

        def step_system(dt):
            if dt == 0 or not sim_on["value"]:
                return
            positions[:] += velocities * dt

            for i in range(total_n):
                if is_gas[i]:
                    if positions[i, 0] < x_screen_lo:
                        positions[i, 0] = x_screen_lo
                        velocities[i, 0] = abs(velocities[i, 0])
                    elif positions[i, 0] > x_screen_hi:
                        positions[i, 0] = x_screen_hi
                        velocities[i, 0] = -abs(velocities[i, 0])
                    if positions[i, 1] < y_screen_lo:
                        positions[i, 1] = y_screen_lo
                        velocities[i, 1] = abs(velocities[i, 1])
                    elif positions[i, 1] > y_screen_hi:
                        positions[i, 1] = y_screen_hi
                        velocities[i, 1] = -abs(velocities[i, 1])
                        heat[i] = 0.0
                    if positions[i, 0] <= x_screen_lo + 0.02 and positions[i, 1] > water_level_y + 0.35:
                        heat[i] = 0.0
                    if positions[i, 0] >= x_screen_hi - 0.02 and positions[i, 1] > water_level_y + 0.35:
                        heat[i] = 0.0
                    push_gas_out_of_liquid(i)
                    enforce_speed(i)
                else:
                    clip_coffee(i)
                    enforce_speed(i)

            for i in range(total_n - 1):
                for j in range(i + 1, total_n):
                    d = positions[j] - positions[i]
                    dsq = d[0] * d[0] + d[1] * d[1]
                    if dsq >= min_dist_sq:
                        continue
                    dist = np.sqrt(max(dsq, 1e-10))
                    nvec = d / dist if dist > 1e-6 else random_dir()
                    overlap = min_dist - dist
                    positions[i] -= 0.5 * overlap * nvec
                    positions[j] += 0.5 * overlap * nvec
                    vi_n = np.dot(velocities[i], nvec)
                    vj_n = np.dot(velocities[j], nvec)
                    velocities[i] += (vj_n - vi_n) * nvec
                    velocities[j] += (vi_n - vj_n) * nvec
                    exchange_heat(i, j)
                    enforce_speed(i)
                    enforce_speed(j)
                    ensure_diag(i)
                    ensure_diag(j)

            # Gas–coffee surface coupling: nearest coffee to each gas that is close to the
            # liquid top (wider band than before; works even after gas has warmed a bit).
            surface_couple_r = 0.42
            surface_couple_r_sq = surface_couple_r * surface_couple_r
            mix_strength = 0.72
            for g in np.where(is_gas)[0]:
                xg, yg = positions[g, 0], positions[g, 1]
                xl_s = x_left_at_y(water_level_y) - 0.12
                xr_s = x_right_at_y(water_level_y) + 0.12
                if xg < xl_s or xg > xr_s:
                    continue
                # Near the coffee top (include slight vertical overlap with top liquid row)
                if yg < water_level_y - 0.18 or yg > water_level_y + 0.55:
                    continue
                best = -1
                best_d = 1e9
                for c in range(n_coffee):
                    dd = np.sum((positions[g, :2] - positions[c, :2]) ** 2)
                    if dd < best_d:
                        best_d = dd
                        best = c
                if best < 0 or best_d > surface_couple_r_sq:
                    continue
                hg, hc = float(heat[g]), float(heat[best])
                if hg >= hc - 1e-6:
                    continue
                mix = 0.5 * (hg + hc)
                heat[g] = np.clip(hg + mix_strength * (mix - hg), 0.0, 1.0)
                heat[best] = np.clip(hc + mix_strength * (mix - hc), 0.0, 1.0)
                enforce_speed(g)
                enforce_speed(best)

            for i, dot in enumerate(dots):
                dot.move_to(positions[i])
                dot.set_color(color_from_heat(heat[i]))

        dots.add_updater(lambda m, dt: step_system(dt))

        self.play(FadeIn(cup_mobs, scale=1.02), run_time=1.0)  # ⏱️ t = 0:00.00
        self.play(FadeIn(surface_line), FadeIn(surface_hatch), run_time=0.85)  # ⏱️ t = 0:01.00
        self.play(FadeIn(cup_title, shift=0.1 * LEFT), run_time=0.7)  # ⏱️ t = 0:01.85
        label_anchor = cup_title.get_center().copy()
        imagine.move_to(label_anchor)
        self.play(
            FadeIn(bar_group, shift=0.15 * UP),
            FadeIn(dots, lag_ratio=0.02),
            run_time=1.0,
        )  # ⏱️ t = 0:02.55
        self.play(
            FadeOut(cup_title),
            FadeIn(imagine, shift=0.08 * DOWN),
            run_time=0.85,
        )  # ⏱️ t = 0:03.55
        sim_on["value"] = True
        self.add(dots)
        self.wait(20)  # ⏱️ t = 0:04.40
        sim_on["value"] = False
        dots.clear_updaters()
        self.play(FadeOut(VGroup(cup_mobs, surface_line, surface_hatch, bar_group, imagine, dots)), run_time=1.0)  # ⏱️ t = 0:24.40


class ThermoContextThumbnail(Scene):
    """Thumbnail scene for Thermodynamics Fundamentals Ch. 1."""

    def construct(self):
        rng = np.random.default_rng(707)
        vibrant_red = "#E63946"
        self.camera.frame.move_to(ORIGIN)
        self.camera.frame.set_height(FRAME_HEIGHT)

        # Background to match existing thumbnail style.
        bg = Rectangle(
            width=2 * FRAME_X_RADIUS + 0.5,
            height=2 * FRAME_Y_RADIUS + 0.5,
            fill_color=BLACK,
            fill_opacity=1.0,
            stroke_width=0,
        )
        self.add(bg)

        # Top-left logo.
        logo_corner_w = 1.8
        logo_corner_h = 1.0
        logo_black_box = Rectangle(
            width=logo_corner_w,
            height=logo_corner_h,
            fill_color=BLACK,
            fill_opacity=1.0,
            stroke_width=0,
        )
        logo_black_box.to_corner(UL, buff=0)
        self.add(logo_black_box)
        logo = ImageMobject("/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Logo/Logo_white.png")
        logo.set_height(logo_corner_h * 3.5)
        logo.move_to(logo_black_box.get_center()).shift(0.5 * RIGHT + 0.5 * DOWN)
        self.add(logo)

        # Bottom title block (same style/size as AC thumbnails).
        thermo_text = TexText("Thermodynamics", font_size=110, color=WHITE)
        fundamentals_text = TexText("Fundamentals", font_size=110, color=WHITE)
        title_block = VGroup(thermo_text, fundamentals_text).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        title_block.to_corner(DL, buff=0.35)

        ch_text = TexText("Ch. 1", font_size=160, color=WHITE)
        ch_text.to_corner(DR, buff=0.35).shift(0.25*UP+0.15*LEFT)

        self.add(title_block, ch_text)

        # Cup geometry helper: open top cup with \_/ shape.
        def make_cup(center_x, center_y, scale=1.0):
            cup_top_y = center_y + 1.6 * scale
            cup_bottom_y = center_y - 1.6 * scale
            half_top = 1.25 * scale
            half_bottom = 0.85 * scale
            water_y = center_y + 0.75 * scale

            bl = np.array([center_x - half_bottom, cup_bottom_y, 0.0])
            br = np.array([center_x + half_bottom, cup_bottom_y, 0.0])
            tl = np.array([center_x - half_top, cup_top_y, 0.0])
            tr = np.array([center_x + half_top, cup_top_y, 0.0])

            left_wall = Line(bl, tl, stroke_color=WHITE, stroke_width=8)
            right_wall = Line(br, tr, stroke_color=WHITE, stroke_width=8)
            bottom_wall = Line(bl, br, stroke_color=WHITE, stroke_width=8)

            t_w = (water_y - cup_bottom_y) / (cup_top_y - cup_bottom_y)
            wx0 = bl[0] + (tl[0] - bl[0]) * t_w
            wx1 = br[0] + (tr[0] - br[0]) * t_w
            water_line = Line(
                np.array([wx0, water_y, 0.0]),
                np.array([wx1, water_y, 0.0]),
                stroke_color=WHITE,
                stroke_width=5,
            )

            # Stable horizontal gradient fill using many thin strips.
            # In manimlib, this is more reliable than a single polygon gradient.
            top_l = np.array([wx0, water_y, 0.0])
            top_r = np.array([wx1, water_y, 0.0])
            n_grad = 120
            water_shape = VGroup()
            for k in range(n_grad):
                s0 = k / n_grad
                s1 = (k + 1) / n_grad
                tm = 0.5 * (s0 + s1)
                p_top_l = (1 - s0) * top_l + s0 * top_r
                p_top_r = (1 - s1) * top_l + s1 * top_r
                p_bot_l = (1 - s0) * bl + s0 * br
                p_bot_r = (1 - s1) * bl + s1 * br
                strip = Polygon(
                    p_top_l,
                    p_top_r,
                    p_bot_r,
                    p_bot_l,
                    stroke_width=0,
                    fill_opacity=1.0,
                )
                strip.set_fill(interpolate_color(vibrant_red, BLUE, tm), opacity=1.0)
                water_shape.add(strip)

            cup_group = VGroup(left_wall, right_wall, bottom_wall, water_line)
            return cup_group, water_shape, (bl, br, tl, tr), water_y, cup_bottom_y

        left_cup, left_water, _, _, _ = make_cup(center_x=-2.9, center_y=0.30, scale=1.2)
        right_cup, right_water, right_geom, right_water_y, right_bottom_y = make_cup(center_x=2.9, center_y=0.30, scale=1.2)
        self.add(left_water, right_water, left_cup, right_cup)

        # White "T" in left cup, below water line.
        temp_tex = Tex(r"T", font_size=150, color=WHITE)
        temp_tex.move_to(np.array([-2.9, -0.30, 0.0]))
        self.add(temp_tex)

        # Right cup particle field with random motion + tails.
        r_bl, r_br, r_tl, r_tr = right_geom
        particle_radius = 0.035
        n_particles = 90
        min_dist = 0.095
        min_dist_sq = min_dist * min_dist
        max_speed = 0.55
        positions = []
        velocities = []

        def x_left_at_y(y):
            # Use geometric cup top from slanted walls.
            t = np.clip((y - right_bottom_y) / ((r_tl[1]) - right_bottom_y), 0.0, 1.0)
            return r_bl[0] + t * (r_tl[0] - r_bl[0])

        def x_right_at_y(y):
            t = np.clip((y - right_bottom_y) / ((r_tr[1]) - right_bottom_y), 0.0, 1.0)
            return r_br[0] + t * (r_tr[0] - r_br[0])

        def random_dir():
            a = rng.uniform(0, 2 * np.pi)
            return np.array([np.cos(a), np.sin(a), 0.0])

        attempts = 0
        while len(positions) < n_particles and attempts < 50000:
            attempts += 1
            y = rng.uniform(right_bottom_y + 0.15, right_water_y - 0.15)
            xl = x_left_at_y(y) + 0.12
            xr = x_right_at_y(y) - 0.12
            if xr <= xl:
                continue
            x = rng.uniform(xl, xr)
            p = np.array([x, y, 0.0])
            ok = True
            for q in positions:
                if np.sum((p - q) ** 2) < min_dist_sq:
                    ok = False
                    break
            if ok:
                positions.append(p)
                velocities.append(random_dir() * rng.uniform(0.25, max_speed))

        if len(positions) < n_particles:
            raise ValueError("Could not place requested thumbnail particles without overlap.")

        pos = np.array(positions)
        vel = np.array(velocities)
        dots = VGroup()
        tails = VGroup()
        for i in range(n_particles):
            d = Dot(pos[i], radius=particle_radius, color=WHITE)
            d.set_stroke(width=0)
            dots.add(d)
            tails.add(
                TracingTail(
                    d,
                    time_traced=0.6,
                    stroke_width=(0.0, 1.9),
                    stroke_opacity=(0.0, 0.85),
                    stroke_color=WHITE,
                )
            )

        def step_particles(dt):
            if dt <= 0:
                return
            pos[:] += vel * dt

            # Keep particles inside cup liquid region.
            for i in range(n_particles):
                y = pos[i, 1]
                if y < right_bottom_y + particle_radius:
                    pos[i, 1] = right_bottom_y + particle_radius
                    vel[i, 1] = abs(vel[i, 1])
                elif y > right_water_y - particle_radius:
                    pos[i, 1] = right_water_y - particle_radius
                    vel[i, 1] = -abs(vel[i, 1])

                xl = x_left_at_y(pos[i, 1]) + particle_radius
                xr = x_right_at_y(pos[i, 1]) - particle_radius
                if pos[i, 0] < xl:
                    pos[i, 0] = xl
                    vel[i, 0] = abs(vel[i, 0])
                elif pos[i, 0] > xr:
                    pos[i, 0] = xr
                    vel[i, 0] = -abs(vel[i, 0])

                # Gentle random walk perturbation.
                vel[i] += 0.22 * random_dir() * dt
                sp = np.linalg.norm(vel[i, :2])
                if sp > 1e-8:
                    vel[i] = vel[i] / sp * np.clip(sp, 0.18, max_speed)

            # Light particle-particle collisions for spacing.
            for i in range(n_particles - 1):
                for j in range(i + 1, n_particles):
                    d = pos[j] - pos[i]
                    dsq = d[0] * d[0] + d[1] * d[1]
                    if dsq >= min_dist_sq:
                        continue
                    dist = np.sqrt(max(dsq, 1e-10))
                    nvec = d / dist if dist > 1e-6 else random_dir()
                    overlap = min_dist - dist
                    pos[i] -= 0.5 * overlap * nvec
                    pos[j] += 0.5 * overlap * nvec
                    vi_n = np.dot(vel[i], nvec)
                    vj_n = np.dot(vel[j], nvec)
                    vel[i] += (vj_n - vi_n) * nvec
                    vel[j] += (vi_n - vj_n) * nvec

            for i, d in enumerate(dots):
                d.move_to(pos[i])

        dots.add_updater(lambda m, dt: step_particles(dt))
        self.add(tails, dots)

        # Show and hold animation for a few seconds.
        self.wait(4.0)
        dots.clear_updaters()
        for tail in tails:
            tail.clear_updaters()