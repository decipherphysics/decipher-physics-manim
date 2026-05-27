from manimlib import *
import numpy as np


def warmth_cooling_hermite(t, t_eq, w_eq, w_start=1.0, d_w_ds0=-1.58):
    """
    C^1 join to a constant tail: equals w_start at t=0, w_eq at t=t_eq with zero slope there,
    then w_eq for t > t_eq. d_w_ds0 is d(w)/ds at s=0 with s = t / t_eq in [0, 1].
    """
    if t >= t_eq:
        return float(w_eq)
    s = float(t) / float(t_eq)
    p0, p1 = float(w_start), float(w_eq)
    m0, m1 = float(d_w_ds0), 0.0
    s2 = s * s
    s3 = s2 * s
    return (
        (2 * s3 - 3 * s2 + 1) * p0
        + (s3 - 2 * s2 + s) * m0
        + (-2 * s3 + 3 * s2) * p1
        + (s3 - s2) * m1
    )


class Temperature1(Scene):
    def construct(self):
        vibrant_red = "#E63946"
        cold_blue = BLUE

        block_w = 3.0
        block_h = 3.0
        left_start = np.array([-4.2, 0.0, 0.0])
        right_start = np.array([4.2, 0.0, 0.0])
        left_touch = np.array([-block_w / 2, 0.0, 0.0])
        right_touch = np.array([block_w / 2, 0.0, 0.0])

        # Temperature state parameter:
        # p = 0.0  -> left hot, right cold
        # p = 0.5  -> equilibrium
        # p = 1.0  -> left cold, right hot (reverse/impossible direction)
        temp_p = ValueTracker(0.0)

        left_rect = Rectangle(width=block_w, height=block_h, stroke_width=0)
        right_rect = Rectangle(width=block_w, height=block_h, stroke_width=0)
        left_rect.move_to(left_start)
        right_rect.move_to(right_start)

        def update_colors(_):
            p = float(temp_p.get_value())
            left_rect.set_fill(interpolate_color(vibrant_red, cold_blue, p), opacity=1.0)
            right_rect.set_fill(interpolate_color(cold_blue, vibrant_red, p), opacity=1.0)

        left_rect.add_updater(update_colors)
        right_rect.add_updater(update_colors)
        update_colors(None)

        left_T = Tex(r"T", color=WHITE)
        right_T = Tex(r"T", color=WHITE)

        def update_left_T(m):
            p = float(temp_p.get_value())
            # Left T goes from large -> equal -> small.
            scale_now = 2.0 - 1.0 * p
            m.become(Tex(r"T", color=WHITE).scale(scale_now))
            m.move_to(left_rect.get_center())

        def update_right_T(m):
            p = float(temp_p.get_value())
            # Right T goes from small -> equal -> large.
            scale_now = 1.0 + 1.0 * p
            m.become(Tex(r"T", color=WHITE).scale(scale_now))
            m.move_to(right_rect.get_center())

        left_T.add_updater(update_left_T)
        right_T.add_updater(update_right_T)
        update_left_T(left_T)
        update_right_T(right_T)

        self.add(left_rect, right_rect, left_T, right_T)

        # Bring boxes together until touching.
        self.play(
            left_rect.animate.move_to(left_touch),
            right_rect.animate.move_to(right_touch),
            run_time=2.0,
        )  # ⏱️ t = 0:00.00

        # Heat flows to equilibrium over 10 seconds.
        self.play(temp_p.animate.set_value(0.5), run_time=10.0, rate_func=linear)  # ⏱️ t = 0:02.00
        self.wait(1.0)  # ⏱️ t = 0:12.00

        # Reverse direction (never happens) over 3 seconds.
        self.play(temp_p.animate.set_value(1.0), run_time=3.0, rate_func=linear)  # ⏱️ t = 0:13.00

        never_x = TexText("X", font_size=220, color=vibrant_red)
        never_x.next_to(right_rect, RIGHT, buff=1.0).shift(0.5 * UP)
        never_label = TexText("Never happens", font_size=58, color=WHITE)
        never_label.next_to(never_x, DOWN, buff=0.2)
        never_group = VGroup(never_x, never_label)

        self.play(FadeIn(never_group), run_time=0.8)  # ⏱️ t = 0:16.00
        self.wait(1.2)  # ⏱️ t = 0:16.80

        # Return to equilibrium and remove "Never happens" annotation.
        self.play(
            temp_p.animate.set_value(0.5),
            FadeOut(never_group),
            run_time=3.0,
            rate_func=linear,
        )  # ⏱️ t = 0:18.00
        self.wait(1.0)  # ⏱️ t = 0:21.00

        left_rect.clear_updaters()
        right_rect.clear_updaters()
        left_T.clear_updaters()
        right_T.clear_updaters()


class Temperature0(Scene):
    def construct(self):
        vibrant_red = "#E63946"
        coffee_warm = "#CF6B45"
        eq_blue = "#4E6E9E"
        colder_blue = "#8FB6E8"
        hot_red = "#FF4A1C"

        # Cup geometry (matching thermocontext styling, but no particles/T labels).
        cup_bottom_y = -2.0
        cup_top_y = 1.9
        water_level_y = 0.72
        cx = -3.2
        half_w_bot = 1.05
        half_w_top = 1.35
        bl = np.array([cx - half_w_bot, cup_bottom_y, 0])
        br = np.array([cx + half_w_bot, cup_bottom_y, 0])
        tl = np.array([cx - half_w_top, cup_top_y, 0])
        tr = np.array([cx + half_w_top, cup_top_y, 0])

        left_wall = Line(bl, tl, stroke_width=7)
        right_wall = Line(br, tr, stroke_width=7)
        cup_bottom = Line(bl, br, stroke_width=7)
        t_w = (water_level_y - cup_bottom_y) / (cup_top_y - cup_bottom_y)
        wx0 = bl[0] + (tl[0] - bl[0]) * t_w
        wx1 = br[0] + (tr[0] - br[0]) * t_w
        water_line = Line(np.array([wx0, water_level_y, 0.0]), np.array([wx1, water_level_y, 0.0]), stroke_width=5)

        surface_y = cup_bottom_y
        surface_line = Line(
            np.array([-FRAME_X_RADIUS + 0.35, surface_y, 0]),
            np.array([FRAME_X_RADIUS - 0.35, surface_y, 0]),
            stroke_width=6,
        )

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
        cup_group = VGroup(left_wall, right_wall, cup_bottom, water_line)

        # Full-frame environment tint and coffee fill.
        env_overlay = Rectangle(
            width=FRAME_WIDTH + 0.3,
            height=FRAME_HEIGHT + 0.3,
            fill_color=eq_blue,
            fill_opacity=0.18,
            stroke_width=0,
        ).move_to(ORIGIN)
        coffee_fill = Polygon(
            bl,
            br,
            np.array([wx1, water_level_y, 0.0]),
            np.array([wx0, water_level_y, 0.0]),
            fill_color=coffee_warm,
            fill_opacity=0.30,
            stroke_width=0,
        )
        env_overlay.set_z_index(-20)
        coffee_fill.set_z_index(-19)

        cup_label = TexText("Cup of coffee", font_size=40)
        cup_label.next_to(cup_group, DOWN, buff=0.35)

        # Right-side warmth-vs-time graph, with post-equilibrium flattening.
        graph_origin = np.array([3, 0, 0.0])
        graph_w = 4.0
        graph_h = 3
        t_max = 10.0
        t_equilibrium = 5.0
        warmth_min = 0.18
        warmth_max = 1.05
        warmth_eq = 0.42

        axes = Axes(
            x_range=[0, t_max, 2.0],
            y_range=[warmth_min, warmth_max, 0.2],
            width=graph_w,
            height=graph_h,
            axis_config={
                "color": WHITE,
                "stroke_width": 3,
                "include_tip": True,
                "include_ticks": False,
                "include_numbers": False,
            },
        )
        axes.move_to(graph_origin)
        x_axis = axes.x_axis
        y_axis = axes.y_axis
        axis_group = VGroup(axes)

        x_label = TexText("time", font_size=28)
        x_label.next_to(x_axis, DOWN, buff=0.18)
        y_label = TexText("`warmth'", font_size=28)
        y_label.next_to(y_axis, LEFT, buff=0.18)
        axis_labels = VGroup(x_label, y_label)

        def c2p_graph(t, w):
            return axes.c2p(t, w)

        def warmth_curve(t):
            return warmth_cooling_hermite(t, t_equilibrium, warmth_eq, w_start=1.0, d_w_ds0=-1.58)

        curve_bg = VMobject(stroke_color=GREY_B, stroke_width=4, stroke_opacity=0.45)
        curve_bg.set_points_smoothly([c2p_graph(t, warmth_curve(t)) for t in np.linspace(0.0, t_max, 220)])

        time_tracker = ValueTracker(0.0)
        curve_fg = VMobject(stroke_color=YELLOW, stroke_width=5)

        def update_curve_fg(m):
            t_now = max(0.0, float(time_tracker.get_value()))
            n_pts = max(2, int(180 * (t_now / t_max)) + 2)
            ts = np.linspace(0.0, t_now, n_pts)
            m.set_points_smoothly([c2p_graph(t, warmth_curve(t)) for t in ts])
            return m

        curve_fg.add_updater(update_curve_fg)
        update_curve_fg(curve_fg)

        guide_line = Line(c2p_graph(0.0, 0.0), c2p_graph(0.0, warmth_curve(0.0)), stroke_color=YELLOW, stroke_width=3)

        def update_guide_line(m):
            t_now = float(time_tracker.get_value())
            m.become(
                Line(
                    c2p_graph(t_now, warmth_min),
                    c2p_graph(t_now, warmth_curve(t_now)),
                    stroke_color=YELLOW,
                    stroke_width=3,
                )
            )
            return m


        glow_dot = GlowDot(c2p_graph(0.0, warmth_curve(0.0)), color=YELLOW, radius=0.14)

        def update_glow_dot(m):
            t_now = float(time_tracker.get_value())
            m.move_to(c2p_graph(t_now, warmth_curve(t_now)))
            return m


        graph_group = Group(axis_group, axis_labels, curve_bg, curve_fg, guide_line, glow_dot)

        coffee_scene = Group(env_overlay, coffee_fill, cup_group, surface_line, surface_hatch, cup_label)
        self.play(
            FadeIn(coffee_scene, lag_ratio=0.06),
            FadeIn(graph_group, lag_ratio=0.06),
            run_time=2.0
        )  # ⏱️ t = 0:00.00

        glow_dot.add_updater(update_glow_dot)
        guide_line.add_updater(update_guide_line)


        def animate_coffee_and_graph(target_fill, dt, rt):
            t_new = min(t_max, float(time_tracker.get_value()) + dt)
            self.play(
                Transform(coffee_fill, target_fill),
                time_tracker.animate.set_value(t_new),
                run_time=rt,
                rate_func=linear,
            )  # ⏱️ t = 0:02.00

        # Equilibrate: coffee color approaches surroundings.
        coffee_eq = coffee_fill.copy().set_fill(eq_blue, opacity=0.24)
        animate_coffee_and_graph(coffee_eq, dt=5.6, rt=4.0)
        self.wait(0.8)  # ⏱️ t = 0:03.00

        # Impossible color history.
        coffee_colder = coffee_fill.copy().set_fill(colder_blue, opacity=0.30)
        coffee_hot = coffee_fill.copy().set_fill(hot_red, opacity=0.42)
        animate_coffee_and_graph(coffee_colder, dt=1.9, rt=1.8)
        animate_coffee_and_graph(coffee_hot, dt=1.7, rt=1.8)

        red_x = TexText(r"$\times$", font_size=170, color=RED).set_color(RED)
        red_x.move_to(np.array([3.9, 0.9, 0.0]))
        never_happens = TexText("Never happens", font_size=48, color=WHITE)
        never_happens.next_to(red_x, DOWN, buff=0.2)
        but_why = TexText("But why?", font_size=52, color=WHITE)
        but_why.next_to(never_happens, DOWN, buff=0.5)
        impossible_text = VGroup(red_x, never_happens)
        self.play(DrawBorderThenFill(red_x),FadeIn(never_happens), run_time=1.5)  # ⏱️ t = 0:03.80
        self.wait(1.5)  # ⏱️ t = 0:05.30
        self.play(DrawBorderThenFill(but_why),run_time=1.5)  # ⏱️ t = 0:06.80
        self.wait(1)  # ⏱️ t = 0:08.30
        # Return to equilibrium while removing impossible annotation.
        self.play(
            Transform(coffee_fill, coffee_eq.copy()),
            time_tracker.animate.set_value(t_max),
            FadeOut(impossible_text),
            run_time=2.0,
            rate_func=linear,
        )  # ⏱️ t = 0:09.30
        self.play(FadeOut(graph_group), run_time=0.8)  # ⏱️ t = 0:11.30

        curve_fg.clear_updaters()
        guide_line.clear_updaters()
        glow_dot.clear_updaters()

        # Right-side conceptual prompt sequence.
        q1 = TexText("What is actually happening here?", font_size=44, color=WHITE)
        q1.move_to(np.array([3.05, 1.45, 0.0]))
        self.play(FadeIn(q1), run_time=1.5)  # ⏱️ t = 0:12.10

        q2 = TexText(r"What even is `warmth'?", font_size=48, color=WHITE)
        q2.move_to(q1.get_center())
        self.play(Transform(q1, q2), run_time=1.0)  # ⏱️ t = 0:13.60

        warm_word = q2.get_part_by_tex("`warmth'")
        warm_box = SurroundingRectangle(warm_word, buff=0.08, stroke_width=3, color=YELLOW)
        m1 = TexText(r"Measurable?", font_size=36, color=WHITE)
        m2 = TexText(r"Part of the coffee?", font_size=36, color=WHITE)
        m3 = TexText(r"A sensation?", font_size=36, color=WHITE)
        prompt_list = VGroup(m1, m2, m3).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        prompt_list.next_to(q1, DOWN, buff=0.35).align_to(q1, LEFT)
        self.play(ShowCreation(warm_box), FadeIn(prompt_list, lag_ratio=0.12), run_time=1.5)  # ⏱️ t = 0:14.60
        self.wait(1.0)  # ⏱️ t = 0:16.10

        q3 = TexText("Is everyone's idea of warm the same?", font_size=34, color=WHITE)
        q3.next_to(prompt_list, DOWN, buff=0.3).align_to(prompt_list, LEFT)
        self.play(FadeIn(q3, shift=0.08 * DOWN), run_time=1.0)  # ⏱️ t = 0:17.10
        self.wait(1.2)  # ⏱️ t = 0:18.10

        right_block = VGroup(q1, warm_box, prompt_list, q3)
        self.play(FadeOut(right_block), run_time=1.0)  # ⏱️ t = 0:19.30

        # Transition to lecture focus.
        what_temp = TexText("What is temperature?", font_size=50, color=WHITE)
        what_temp.move_to(np.array([3.0, 1.5, 0.0]))
        self.play(FadeIn(what_temp, shift=0.1 * DOWN), run_time=1.0)  # ⏱️ t = 0:20.30
        self.wait(0.9)  # ⏱️ t = 0:21.30
        self.play(what_temp.animate.shift(0.75 * UP), run_time=0.8)  # ⏱️ t = 0:22.20

        lecture_title = TexText("This lecture:", font_size=44, color=WHITE)
        lecture_title.next_to(what_temp, DOWN, buff=0.35).align_to(what_temp, LEFT)
        lecture_ul = Underline(lecture_title, buff=0.08, stroke_width=2)
        self.play(FadeIn(lecture_title, shift=0.08 * DOWN), ShowCreation(lecture_ul), run_time=1.0)  # ⏱️ t = 0:23.00

        # Replay cup temperature change: warm then back to equilibrium.
        self.play(Transform(coffee_fill, coffee_hot.copy()), run_time=2.0, rate_func=linear)  # ⏱️ t = 0:24.00
        self.play(Transform(coffee_fill, coffee_eq.copy()), run_time=2.0, rate_func=linear)  # ⏱️ t = 0:26.00

        item1 = TexText("1. Thermal Equilibrium", font_size=34, color=WHITE)
        item2 = TexText("2. Define Temperature properly", font_size=34, color=WHITE)
        item3 = TexText("3. Zeroth Law of Thermodynamics", font_size=34, color=WHITE)
        items = VGroup(item1, item2, item3).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        items.next_to(lecture_ul, DOWN, buff=0.24).align_to(lecture_title, LEFT)

        self.play(FadeIn(item1, shift=0.08 * DOWN), run_time=0.9)  # ⏱️ t = 0:28.00
        self.wait(0.5)  # ⏱️ t = 0:28.90
        self.play(FadeIn(item2, shift=0.08 * DOWN), run_time=0.9)  # ⏱️ t = 0:29.40
        self.wait(0.5)  # ⏱️ t = 0:30.30
        self.play(FadeIn(item3, shift=0.08 * DOWN), run_time=0.9)  # ⏱️ t = 0:30.80
        self.wait(1.2)  # ⏱️ t = 0:31.70

        self.play(
            FadeOut(Group(coffee_scene, what_temp, lecture_title, lecture_ul, items)),
            run_time=1.5,
        )  # ⏱️ t = 0:32.90


class Temperature0_v2(Scene):
    def construct(self):
        warm_red = "#CF6B45"
        vibrant_red = "#E63946"
        eq_blue = "#4E6E9E"
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Thermodynamics/L2_temp/audio/temperature1.mp3')

        # Cup geometry (same visual style as thermocontext scene, no particles/T labels).
        cup_bottom_y = -2.0
        cup_top_y = 1.9
        water_level_y = 0.72
        cx = -3.2
        half_w_bot = 1.05
        half_w_top = 1.35
        bl = np.array([cx - half_w_bot, cup_bottom_y, 0])
        br = np.array([cx + half_w_bot, cup_bottom_y, 0])
        tl = np.array([cx - half_w_top, cup_top_y, 0])
        tr = np.array([cx + half_w_top, cup_top_y, 0])

        left_wall = Line(bl, tl, stroke_width=7)
        right_wall = Line(br, tr, stroke_width=7)
        cup_bottom = Line(bl, br, stroke_width=7)
        t_w = (water_level_y - cup_bottom_y) / (cup_top_y - cup_bottom_y)
        wx0 = bl[0] + (tl[0] - bl[0]) * t_w
        wx1 = br[0] + (tr[0] - br[0]) * t_w
        water_line = Line(np.array([wx0, water_level_y, 0.0]), np.array([wx1, water_level_y, 0.0]), stroke_width=5)

        surface_y = cup_bottom_y
        surface_line = Line(
            np.array([-FRAME_X_RADIUS + 0.35, surface_y, 0]),
            np.array([FRAME_X_RADIUS - 0.35, surface_y, 0]),
            stroke_width=6,
        )

        def hatch_backslash_under_line(line, n=36, slash_len=0.11, gap=0.05):
            a, b = line.get_start(), line.get_end()
            x0, x1 = min(a[0], b[0]), max(a[0], b[0])
            y_line = 0.5 * (a[1] + b[1])
            y0 = y_line - gap
            g = VGroup()
            for k in range(n):
                s = (k + 0.5) / n
                cx_ = x0 + s * (x1 - x0)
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

        env_overlay = Rectangle(
            width=FRAME_WIDTH + 0.3,
            height=FRAME_HEIGHT + 0.3,
            fill_color=eq_blue,
            fill_opacity=0.18,
            stroke_width=0,
        ).move_to(ORIGIN)
        env_overlay.set_z_index(-20)

        coffee_fill = Polygon(
            bl,
            br,
            np.array([wx1, water_level_y, 0.0]),
            np.array([wx0, water_level_y, 0.0]),
            fill_color=vibrant_red,
            fill_opacity=0.30,
            stroke_width=0,
        )
        coffee_fill.set_z_index(-19)

        cup_group = VGroup(left_wall, right_wall, cup_bottom, water_line)
        surface_hatch = hatch_backslash_under_line(surface_line)
        cup_label = TexText("Cup of coffee", font_size=40).next_to(cup_group, DOWN, buff=0.35)
        coffee_scene = VGroup(env_overlay, cup_group, surface_line, surface_hatch, cup_label)

        # Graph setup (resonance-like aesthetic with Axes mobject).
        t_max = 10.0
        t_equilibrium = 7.0
        w_min = 0.0
        w_max = 1.05
        w_eq = 0.3
        graph_origin = np.array([3.0, 0.0, 0.0])
        lighter_cold_blue = "#C5DCF5"

        axes = Axes(
            x_range=[0, t_max, 2.0],
            y_range=[0, w_max, 0.2],
            width=4.0,
            height=3.0,
            axis_config={
                "color": WHITE,
                "stroke_width": 3,
                "include_tip": True,
                "include_ticks": False,
                "include_numbers": False,
            },
        ).move_to(graph_origin)

        x_label = TexText("time", font_size=28).next_to(axes.x_axis, DOWN, buff=0.05)
        y_label = TexText("`warmth'", font_size=28).next_to(axes.y_axis, LEFT, buff=0.1)

        def curve_warmth(t):
            return warmth_cooling_hermite(t, t_equilibrium, w_eq, w_start=1.0, d_w_ds0=-1.58)

        curve = axes.get_graph(curve_warmth, x_range=[0, t_max], color=YELLOW, stroke_width=5)

        time_tracker = ValueTracker(0.0)
        coffee_warmth = ValueTracker(1.0)
        mode_override = ValueTracker(0.0)   # 0=follow curve, 1=manual vertical motion.
        graph_warmth_manual = ValueTracker(1.0)

        def graph_warmth_now():
            t = float(time_tracker.get_value())
            w_curve = curve_warmth(t)
            m = float(mode_override.get_value())
            w_manual = float(graph_warmth_manual.get_value())
            return (1.0 - m) * w_curve + m * w_manual

        def color_from_warmth(w):
            w = float(w)
            if w < w_eq:
                span = max(w_eq - w_min, 1e-6)
                u = np.clip((w - w_min) / span, 0.0, 1.0)
                return interpolate_color(lighter_cold_blue, eq_blue, u)
            span_hot = max(1.0 - w_eq, 1e-6)
            u = np.clip((w - w_eq) / span_hot, 0.0, 1.0)
            return interpolate_color(eq_blue, vibrant_red, u)

        def update_coffee_fill(m):
            m.set_fill(color_from_warmth(float(coffee_warmth.get_value())), opacity=0.30)
            return m


        dot = GlowDot(axes.c2p(0.0, curve_warmth(0.0)), color=vibrant_red, radius=0.13)
        vline = Line(
            axes.c2p(0.0, w_min),
            axes.c2p(0.0, curve_warmth(0.0)),
            stroke_width=4,
            stroke_color=vibrant_red,
        )

        def update_dot(m):
            t = float(time_tracker.get_value())
            w = graph_warmth_now()
            c = color_from_warmth(w)
            m.move_to(axes.c2p(t, w))
            m.set_color(c)
            return m

        def update_vline(m):
            t = float(time_tracker.get_value())
            w = graph_warmth_now()
            c = color_from_warmth(w)
            m.become(Line(axes.c2p(t, w_min), axes.c2p(t, w), stroke_width=4, stroke_color=c))
            return m

        dot.add_updater(update_dot)
        vline.add_updater(update_vline)
        update_dot(dot)
        update_vline(vline)

        graph_group = Group(axes, x_label, y_label, curve, vline, dot)
        coffee_fill_copy = coffee_fill.copy()


        # Intro: coffee and graph fade in.
        self.play(FadeIn(coffee_scene),FadeIn(coffee_fill_copy), run_time=2)  # ⏱️ t = 0:00.00
        coffee_fill.add_updater(update_coffee_fill)
        update_coffee_fill(coffee_fill)

        self.add(coffee_fill)
        self.remove(coffee_fill_copy)
        self.play(
            FadeIn(VGroup(axes, x_label, y_label), lag_ratio=0.04),
            ShowCreation(curve),
            FadeIn(Group(dot, vline)),
            run_time=2.0,
        )  # ⏱️ t = 0:02.00

        # Cooling to equilibrium on the curve.
        self.play(
            time_tracker.animate.set_value(t_equilibrium),
            coffee_warmth.animate.set_value(w_eq),
            mode_override.animate.set_value(0.0),
            graph_warmth_manual.animate.set_value(w_eq),
            run_time=6.0,
            rate_func=linear,
        )  # ⏱️ t = 0:04.00
        self.wait(5)  # ⏱️ t = 0:10.00
        self.play(Indicate(curve),run_time=2)  # ⏱️ t = 0:15.00
        self.wait(3)  # ⏱️ t = 0:17.00
        self.play(
            coffee_warmth.animate.set_value(0.10),
            graph_warmth_manual.animate.set_value(0.10),
            run_time=1,
            rate_func=linear,
        )  # ⏱️ t = 0:20.00
        self.wait(0.5)  # ⏱️ t = 0:21.00
        self.play(
            coffee_warmth.animate.set_value(w_eq),
            graph_warmth_manual.animate.set_value(w_eq),
            run_time=1,
            rate_func=linear,
        )  # ⏱️ t = 0:21.50

        # Retrace the cooling curve: marker and line move back toward t=0 on the curve, coffee warms again.
        self.play(
            time_tracker.animate.set_value(0.0),
            coffee_warmth.animate.set_value(1.0),
            run_time=2.0,
            rate_func=linear,
        )  # ⏱️ t = 0:22.50
        # self.wait(0.5)

        graph_top_y = axes.c2p(0.0, w_max)[1]
        cx_graph = graph_origin[0]
        red_x = TexText(r"$\times$", font_size=150, color=RED).set_color(RED).move_to(np.array([cx_graph, graph_top_y + 0.95, 0.0]))
        never_happens = TexText("Never happens", font_size=44, color=WHITE).next_to(red_x, DOWN, buff=0.14)
        but_why = TexText(r"But why?", font_size=48, color=WHITE).next_to(never_happens, DOWN, buff=0.32)

        self.play(DrawBorderThenFill(red_x), FadeIn(never_happens), run_time=1.5)  # ⏱️ t = 0:24.50
        self.wait(2.5)  # ⏱️ t = 0:26.00
        self.play(DrawBorderThenFill(but_why), run_time=1.5)  # ⏱️ t = 0:28.50
        self.wait(3.5)  # ⏱️ t = 0:30.00

        self.play(FadeOut(VGroup(red_x, never_happens)),but_why.animate.shift(1.5 * UP), run_time=1.5)  # ⏱️ t = 0:33.50

        why_part = but_why.get_part_by_tex("why")
        why_box = SurroundingRectangle(why_part, buff=0.06, stroke_width=3, color=RED)
        later_series = TexText("Later in the series", font_size=34, color=WHITE)
        later_series.next_to(why_box, DOWN, buff=0.1)
        self.play(ShowCreation(why_box), FadeIn(later_series), run_time=1.5)  # ⏱️ t = 0:35.00
        self.wait(4)  # ⏱️ t = 0:36.50

        what_happening = TexText(r"What is happening?", font_size=48, color=WHITE)
        what_happening.next_to(later_series, DOWN, buff=0.5).align_to(later_series, LEFT)
        self.play(DrawBorderThenFill(what_happening), run_time=1.5)  # ⏱️ t = 0:40.50
        self.wait(0.5)  # ⏱️ t = 0:42.00

        what_part = what_happening.get_part_by_tex("What")
        what_box = SurroundingRectangle(what_part, buff=0.06, stroke_width=3, color=GREEN)
        this_video = TexText(r"This video", font_size=34, color=WHITE)
        this_video.next_to(what_box, DOWN, buff=0.2).align_to(what_happening, LEFT)
        self.play(ShowCreation(what_box), FadeIn(this_video), run_time=1.5)  # ⏱️ t = 0:42.50
        # self.wait(0.9)

        why_branch = Group(
            but_why,
            why_box,
            later_series,
            what_happening,
            what_box,
            this_video,
        )
        self.play(
            FadeOut(why_branch),
            time_tracker.animate.set_value(t_equilibrium),
            coffee_warmth.animate.set_value(w_eq),
            run_time=4.0,
            rate_func=linear,
        )  # ⏱️ t = 0:44.00
        self.wait(0.5)  # ⏱️ t = 0:48.00

        # Questioning "warmth" axis meaning.
        warm_box = SurroundingRectangle(y_label, buff=0.08, stroke_width=3, color=YELLOW)
        warm_arrow = Arrow(warm_box.get_top() + 0.02 * UP, warm_box.get_top() + 0.9 * UP, buff=0.02, stroke_width=4)
        warm_q = TexText(r"What actually \\ is this?", font_size=36, color=WHITE).next_to(warm_arrow.get_end(), UP, buff=0.12)
        self.play(ShowCreation(warm_box), GrowArrow(warm_arrow), FadeIn(warm_q), run_time=1.5)  # ⏱️ t = 0:48.50
        # self.wait(1.0)
        # self.play(Indicate(curve, scale_factor=1.04, color=YELLOW), run_time=2)
        self.wait(4.5)  # ⏱️ t = 0:50.00
        # self.play(FlashAround(coffee_fill, color=YELLOW), run_time=2)

        self.wait(3.35)  # ⏱️ t = 0:54.50

        # Brief reheating, then marker returns to equilibrium on-curve point.
        self.play(mode_override.animate.set_value(1.0), run_time=0.15)  # ⏱️ t = 0:57.85
        self.play(
            coffee_warmth.animate.set_value(0.90),
            graph_warmth_manual.animate.set_value(0.90),
            run_time=1.5,
            rate_func=linear,
        )  # ⏱️ t = 0:58.00
        self.play(
            coffee_warmth.animate.set_value(w_eq),
            graph_warmth_manual.animate.set_value(w_eq),
            run_time=1.5,
            rate_func=linear,
        )  # ⏱️ t = 0:59.50
        self.play(mode_override.animate.set_value(0.0), run_time=0.15)  # ⏱️ t = 1:01.00
        self.wait(4.35)  # ⏱️ t = 1:01.15

        # Fade out all right-side content.
        right_side = Group(graph_group, warm_box, warm_arrow, warm_q)
        self.play(FadeOut(right_side), run_time=2)  # ⏱️ t = 1:05.50
        self.wait(5)  # ⏱️ t = 1:07.50
        # Lecture setup text on right.
        what_temp = TexText(r"What is Temperature?", font_size=64, color=WHITE).move_to(np.array([2.5, 1.5, 0.0]))
        what_temp[6:17].set_color_by_gradient(vibrant_red,BLUE)
        self.play(DrawBorderThenFill(what_temp), run_time=2)  # ⏱️ t = 1:12.50
        self.wait(1.5)  # ⏱️ t = 1:14.50

        temp_word = what_temp.get_part_by_tex("Temperature")
        tw_bottom = temp_word.get_bottom()
        tw_center_x = temp_word.get_center()[0]
        d_dl = normalize(np.array([-1.15, -1.0, 0.0]))
        d_dn = np.array([0.0, -1.0, 0.0])
        d_dr = normalize(np.array([1.15, -1.0, 0.0]))
        len_dl, len_dn, len_dr = 1.55, 1.65, 1.55

        start_dl = tw_bottom + 0.06 * DOWN + 0.8 * LEFT
        end_dl = start_dl + len_dl * d_dl
        arrow_td = Arrow(start_dl, end_dl, buff=0.0, stroke_width=3)
        lab_td = TexText(r"Thermodynamics \\ Definition", font_size=32, color=WHITE)
        lab_td.next_to(end_dl, LEFT, buff=0.12)
        lab_td[0:14].set_color_by_gradient(ORANGE,BLUE)


        start_dn = np.array([tw_center_x, tw_bottom[1] - 0.06, 0.0])
        end_dn = start_dn + len_dn * d_dn
        arrow_stat = Arrow(start_dn, end_dn, buff=0.0, stroke_width=3)
        lab_stat = TexText(r"Statistical Physics \\ Definition", font_size=32, color=WHITE)
        lab_stat.next_to(end_dn, DOWN, buff=0.12)
        lab_stat[0:18].set_color_by_gradient(YELLOW,PINK)

        start_dr = tw_bottom + 0.06 * DOWN + 0.8 * RIGHT
        end_dr = start_dr + len_dr * d_dr
        arrow_ent = Arrow(start_dr, end_dr, buff=0.0, stroke_width=3)
        lab_ent = TexText(r"Entropy \\ Definition", font_size=32, color=WHITE)
        lab_ent.next_to(end_dr, RIGHT, buff=0.12)
        lab_ent[0:7].set_color(GREEN)

        self.play(GrowArrow(arrow_td), run_time=1)  # ⏱️ t = 1:16.00
        self.play(GrowArrow(arrow_stat), run_time=1)  # ⏱️ t = 1:17.00
        self.play(GrowArrow(arrow_ent), run_time=1)  # ⏱️ t = 1:18.00
        self.wait(0.5)  # ⏱️ t = 1:19.00
        self.play(FadeIn(lab_td, shift=0.06 * LEFT), run_time=1.5)  # ⏱️ t = 1:19.50
        self.play(FadeIn(lab_stat, shift=0.06 * DOWN), run_time=1.5)  # ⏱️ t = 1:21.00
        self.wait(1.5)  # ⏱️ t = 1:22.50
        self.play(FadeIn(lab_ent, shift=0.06 * RIGHT), run_time=1.5)  # ⏱️ t = 1:24.00
        self.wait(3.5)  # ⏱️ t = 1:25.50
        self.play(
            FadeOut(
                Group(arrow_stat, arrow_ent, lab_stat, lab_ent),
            ),
            run_time=1.5,
        )  # ⏱️ t = 1:29.00
        self.wait(13.5)  # ⏱️ t = 1:30.50
        self.play(
            FadeOut(
                Group(arrow_td, lab_td),
            ),
            run_time=1.5,
        )  # ⏱️ t = 1:44.00
        self.wait(1)  # ⏱️ t = 1:45.50

        lecture_title = TexText(r"This Lecture:", font_size=44, color=WHITE)
        lecture_title.next_to(what_temp, DOWN, buff=0.35).align_to(what_temp, LEFT)
        lecture_ul = Underline(lecture_title, buff=0.08, stroke_width=2)
        self.play(FadeIn(lecture_title, shift=0.08 * DOWN), ShowCreation(lecture_ul), run_time=1.5)  # ⏱️ t = 1:46.50
        self.wait(5.5)  # ⏱️ t = 1:48.00

        item1 = TexText("1. Thermal Equilibrium", font_size=34, color=WHITE)
        item1[2:20].set_color_by_gradient(ORANGE,BLUE)
        item2 = TexText("2. Define Temperature", font_size=34, color=WHITE)
        item2[8:20].set_color_by_gradient(vibrant_red,BLUE)
        item3 = TexText("3. Zeroth Law of Thermodynamics", font_size=34, color=WHITE)
        item3[13:27].set_color_by_gradient(ORANGE,BLUE)
        item4 = TexText("4. Fahrenheit, Celsius, Kelvin", font_size=34, color=WHITE)

        items = VGroup(item1, item2, item3,item4).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        items.next_to(lecture_ul, DOWN, buff=0.24).align_to(lecture_title, LEFT)

        self.play(FadeIn(item1, shift=0.08 * DOWN), run_time=1.5)  # ⏱️ t = 1:53.50
        self.wait(2)  # ⏱️ t = 1:55.00
        self.play(FadeIn(item2, shift=0.08 * DOWN), run_time=1.5)  # ⏱️ t = 1:57.00
        self.wait(4.5)  # ⏱️ t = 1:58.50
        self.play(FadeIn(item3, shift=0.08 * DOWN), run_time=1.5)  # ⏱️ t = 2:03.00
        self.wait(6.5)  # ⏱️ t = 2:04.50
        self.play(FadeIn(item4, shift=0.08 * DOWN), run_time=1.5)  # ⏱️ t = 2:11.00


        # Coffee-only reheating/cooling replay (graph already hidden).
        # self.play(coffee_warmth.animate.set_value(0.95), run_time=2.0, rate_func=linear)
        # self.play(coffee_warmth.animate.set_value(w_eq), run_time=2.0, rate_func=linear)
        self.wait(2)  # ⏱️ t = 2:12.50
        coffee_fill.clear_updaters()
        dot.clear_updaters()
        vline.clear_updaters()

        # End scene.
        coffee_fill_copy = coffee_fill.copy()

        self.add(coffee_fill_copy)
        self.remove(coffee_fill)

        self.play(FadeOut(Group(coffee_scene,coffee_fill_copy, what_temp, lecture_title, lecture_ul, items)), run_time=1.5)  # ⏱️ t = 2:14.50



class Temperature2(Scene):
    def construct(self):
        vibrant_red = "#E63946"
        vibrant_blue = BLUE
        eq_color = "#766A9F"

        block_size = 1.4
        left_sep_x = -2.1
        right_sep_x = 2.1
        left_touch_x = -block_size / 2
        right_touch_x = block_size / 2

        def make_block(color, center):
            return Square(
                side_length=block_size,
                stroke_color=WHITE,
                stroke_width=4,
                fill_color=color,
                fill_opacity=1.0,
            ).move_to(center)

        # First experiment setup.
        y0 = 0.25
        b1 = make_block(vibrant_red, np.array([left_sep_x, y0, 0]))
        b2 = make_block(vibrant_blue, np.array([right_sep_x, y0, 0]))

        title = TexText("Experiment: two blocks of iron", font_size=54, color=WHITE)
        title.move_to(np.array([0.0, 2.4, 0.0]))
        title_ul = Underline(title, buff=0.08, stroke_width=2)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Thermodynamics/L2_temp/audio/temperature2.mp3')

            # FadeIn(VGroup(b1, b2)),
        self.play(
            FadeIn(title),
            ShowCreation(title_ul),
            run_time=2,
        )  # ⏱️ t = 0:00.00
        self.wait(3)  # ⏱️ t = 0:02.00
        self.play(DrawBorderThenFill(b1),run_time=1.5)  # ⏱️ t = 0:05.00
        self.play(DrawBorderThenFill(b2),run_time=1.5)  # ⏱️ t = 0:06.50

        warm_lbl = TexText("Warm", font_size=40, color=WHITE).next_to(b1, UP, buff=0.32).set_color(RED)
        cold_lbl = TexText("Cold", font_size=40, color=WHITE).next_to(b2, UP, buff=0.32).set_color(BLUE)
        self.play(FadeIn(VGroup(warm_lbl, cold_lbl)), run_time=1.5)  # ⏱️ t = 0:08.00
        self.wait(1.5)  # ⏱️ t = 0:09.50
        # Move together first (no colour change); fade out Warm/Cold during the move.
        self.play(
            b1.animate.move_to(np.array([left_touch_x, y0, 0])),
            b2.animate.move_to(np.array([right_touch_x, y0, 0])),
            FadeOut(VGroup(warm_lbl, cold_lbl)),
            run_time=2.5,
            rate_func=linear,
        )  # ⏱️ t = 0:11.00
        # Equalise colours only after they are touching.
        # self.wait(2.5)
        self.play(
            b1.animate.set_fill(eq_color, opacity=1.0),
            b2.animate.set_fill(eq_color, opacity=1.0),
            run_time=3.0,
            rate_func=linear,
        )  # ⏱️ t = 0:13.50
        mildly_warm = TexText("Mildly warm", font_size=42, color=WHITE).set_color(eq_color)
        mildly_warm.move_to(
            np.array([0.0, y0 + 0.5 * block_size + 0.48, 0.0])
        )
        self.play(FadeIn(mildly_warm, shift=0.08 * DOWN), run_time=1.5)  # ⏱️ t = 0:16.50
        self.wait(17)  # ⏱️ t = 0:18.00
        self.play(HazeAround(b1),run_time=1)  # ⏱️ t = 0:35.00
        self.play(HazeAround(b2),run_time=1)  # ⏱️ t = 0:36.00


        stable_text = TexText("If isolated, no further changes will occur.", font_size=40, color=WHITE)
        stable_text.next_to(VGroup(b1, b2), DOWN, buff=0.55)
        self.wait(1)  # ⏱️ t = 0:37.00
        self.play(FadeIn(stable_text), run_time=1.5)  # ⏱️ t = 0:38.00
        self.wait(1.5)  # ⏱️ t = 0:39.50

        exp_box = SurroundingRectangle(VGroup(b1, b2), buff=0.35, stroke_width=4, color=RED)
        thermal_eq = TexText("Thermal Equilibrium", font_size=54, color=WHITE)
        thermal_eq.next_to(exp_box, DOWN, buff=0.35)
        thermal_eq.set_color_by_gradient(ORANGE,BLUE)
        self.play(FadeOut(stable_text),FadeOut(mildly_warm), ShowCreation(exp_box), run_time=1.5)  # ⏱️ t = 0:41.00
        self.play(DrawBorderThenFill(thermal_eq), run_time=1.5)  # ⏱️ t = 0:42.50

        thermal_word = thermal_eq.get_part_by_tex("Thermal")
        thermal_word_box = SurroundingRectangle(thermal_word, buff=0.08, stroke_width=3, color=YELLOW)
        etym1 = Text(r"θερμός", font_size=36, color=WHITE)
        etym2 = TexText(r"(Homer, 8$^{\mathrm{th}}$ century BC, Ancient Greece)", font_size=32, color=WHITE)
        etym1.next_to(thermal_eq, DOWN, buff=0.28).shift(1.5*LEFT)
        etym1_5 = TexText(r"(thermos): warmth", font_size=36, color=WHITE).next_to(etym1,RIGHT,buff=0.15)

        etym2.next_to(etym1, DOWN, buff=0.16).shift(1.5*RIGHT)
        self.wait(0.5)  # ⏱️ t = 0:44.00
        self.play(ShowCreation(thermal_word_box), run_time=1)  # ⏱️ t = 0:44.50
        self.play(FadeIn(etym1, shift=0.08 * DOWN), FadeIn(etym1_5, shift=0.08 * DOWN), run_time=1.5)  # ⏱️ t = 0:45.50
        self.play(FadeIn(etym2, shift=0.08 * DOWN), run_time=1.5)  # ⏱️ t = 0:47.00

        self.wait(5.5)  # ⏱️ t = 0:48.50
        self.play(FadeOut(VGroup(etym1, etym2,etym1_5)),FadeOut(VGroup(thermal_word_box, exp_box)), run_time=1.5)  # ⏱️ t = 0:54.00


        # self.play(HazeAround(b1), run_time=1.0)
        # self.play(HazeAround(b2), run_time=1.0)
        # self.wait(0.7)

        # self.play(
        #     b1.animate.move_to(np.array([left_sep_x, y0, 0])),
        #     b2.animate.move_to(np.array([right_sep_x, y0, 0])),
        #     run_time=1.3,
        #     rate_func=linear,
        # )
        # self.wait(0.7)
        # self.play(
        #     b1.animate.move_to(np.array([left_touch_x, y0, 0])),
        #     b2.animate.move_to(np.array([right_touch_x, y0, 0])),
        #     run_time=1.3,
        #     rate_func=linear,
        # )
        self.play(FlashAround(thermal_eq, color=YELLOW, buff=0.10), run_time=1.5)  # ⏱️ t = 0:55.50
        # self.wait(0.8)

        # Promote heading and clear first experiment blocks.
        top_target = np.array([0.0, 3.0, 0.0])
        top_ul = Underline(thermal_eq, buff=0.05, stroke_width=2).move_to(np.array([0.0, 2.6, 0.0]))
        self.play(
            thermal_eq.animate.move_to(top_target),
            FadeOut(VGroup(b1, b2)),
            ShowCreation(top_ul),
            FadeOut(title),
            FadeOut(title_ul),
            run_time=2,
        )  # ⏱️ t = 0:57.00
        # self.wait(0.8)

        ##EDIT from here onwards

        # Second experiment: upper middle, repeat equilibration.
        y_top = 0.85
        t1 = make_block(vibrant_red, np.array([left_sep_x, y_top, 0]))
        t2 = make_block(vibrant_blue, np.array([right_sep_x, y_top, 0]))
        self.play(FadeIn(VGroup(t1, t2)), run_time=1.5)  # ⏱️ t = 0:59.00
        warm2 = TexText("Warm", font_size=40, color=WHITE).next_to(t1, UP, buff=0.32).set_color(RED)
        cold2 = TexText("Cold", font_size=40, color=WHITE).next_to(t2, UP, buff=0.32).set_color(BLUE)
        self.play(FadeIn(VGroup(warm2, cold2)), run_time=1.5)  # ⏱️ t = 1:00.50
        self.wait(8.5)  # ⏱️ t = 1:02.00
        self.play(
            t1.animate.move_to(np.array([left_touch_x, y_top, 0])),
            t2.animate.move_to(np.array([right_touch_x, y_top, 0])),
            FadeOut(VGroup(warm2, cold2)),
            run_time=2,
            rate_func=linear,
        )  # ⏱️ t = 1:10.50
        self.play(
            t1.animate.set_fill(eq_color, opacity=1.0),
            t2.animate.set_fill(eq_color, opacity=1.0),
            run_time=3.0,
            rate_func=linear,
        )  # ⏱️ t = 1:12.50
        mildly2 = TexText("Mildly warm", font_size=42, color=WHITE).set_color(eq_color)
        mildly2.move_to(np.array([0.0, y_top + 0.5 * block_size + 0.48, 0.0]))
        self.play(FadeIn(mildly2, shift=0.08 * DOWN), run_time=1.5)  # ⏱️ t = 1:15.50
        self.wait(3.5)  # ⏱️ t = 1:17.00
        self.play(HazeAround(t1),run_time=1.5)  # ⏱️ t = 1:20.50
        self.play(HazeAround(t2),run_time=1.5)  # ⏱️ t = 1:22.00
        self.wait(1)  # ⏱️ t = 1:23.50

        self.play(HazeAround(thermal_eq), run_time=1.0)  # ⏱️ t = 1:24.50

        self.wait(5)  # ⏱️ t = 1:25.50

        # Third experiment: lower pair already in final state, move together with no further change.
        y_bottom = -1.75
        btm1 = make_block(eq_color, np.array([left_sep_x, y_bottom, 0]))
        btm2 = make_block(eq_color, np.array([right_sep_x, y_bottom, 0]))
        # self.play( run_time=1.0)
        mild_btm_l = TexText("Mildly warm", font_size=30, color=WHITE).next_to(btm1, UP, buff=0.28).set_color(eq_color)
        mild_btm_r = TexText("Mildly warm", font_size=30, color=WHITE).next_to(btm2, UP, buff=0.28).set_color(eq_color)
        self.play(FadeIn(VGroup(btm1, btm2)),FadeIn(VGroup(mild_btm_l, mild_btm_r)), run_time=1)  # ⏱️ t = 1:30.50

        mildly3 = TexText("Mildly warm", font_size=42, color=WHITE).set_color(eq_color)
        mildly3.move_to(np.array([0.0, y_bottom + 0.5 * block_size + 0.48, 0.0]))
        self.play(
            btm1.animate.move_to(np.array([left_touch_x, y_bottom, 0])),
            btm2.animate.move_to(np.array([right_touch_x, y_bottom, 0])),
            FadeOut(VGroup(mild_btm_l, mild_btm_r)),
            FadeIn(mildly3, shift=0.08 * DOWN),
            run_time=1.5,
            rate_func=linear,
        )  # ⏱️ t = 1:31.50
        # self.play( run_time=0.5)
        self.wait(1.5)  # ⏱️ t = 1:33.00

        self.play(HazeAround(t1),HazeAround(t2),HazeAround(btm1),HazeAround(btm2))  # ⏱️ t = 1:34.50
        # self.play()
        # self.play()
        # self.play()
        self.wait(2.5)  # ⏱️ t = 1:35.50
        self.play(FadeOut(VGroup(mildly2, mildly3)))  # ⏱️ t = 1:38.00
        self.wait(5)  # ⏱️ t = 1:39.00

        temp_title = TexText(r"Temperature $T$", font_size=72)
        temp_title.set_color_by_gradient(vibrant_red, vibrant_blue)
        temp_title.move_to(np.array([4.5,-0.5,0]))


        t_labels = VGroup(
            Tex(r"T", color=WHITE).scale(1.3).move_to(t1.get_center()),
            Tex(r"T", color=WHITE).scale(1.3).move_to(t2.get_center()),
            Tex(r"T", color=WHITE).scale(1.3).move_to(btm1.get_center()),
            Tex(r"T", color=WHITE).scale(1.3).move_to(btm2.get_center()),
        )
        self.play(
            DrawBorderThenFill(temp_title),
            LaggedStart(*[DrawBorderThenFill(lbl) for lbl in t_labels], lag_ratio=0.12),
            run_time=1.5,
        )  # ⏱️ t = 1:44.00
        # self.play( run_time=1.5)
        self.wait(0.5)  # ⏱️ t = 1:45.50

        # --- Temperature2 continued (four cubes + T replay, scale, zeroth law) ---
        self.play(
            FadeOut(VGroup(t1, t2, btm1, btm2, t_labels)),
            run_time=1,
        )  # ⏱️ t = 1:46.00

        t1b = make_block(vibrant_red, np.array([left_sep_x, y_top, 0]))
        t2b = make_block(vibrant_blue, np.array([right_sep_x, y_top, 0]))
        btm1b = make_block(eq_color, np.array([left_sep_x, y_bottom, 0]))
        btm2b = make_block(eq_color, np.array([right_sep_x, y_bottom, 0]))

        t1_T = Tex(r"T", color=WHITE, font_size=110).move_to(t1b.get_center())
        t2_T = Tex(r"T", color=WHITE, font_size=52).move_to(t2b.get_center())
        b1_T = Tex(r"T", color=WHITE, font_size=76).move_to(btm1b.get_center())
        b2_T = Tex(r"T", color=WHITE, font_size=76).move_to(btm2b.get_center())

        self.play(
            FadeIn(VGroup(t1b, t2b, btm1b, btm2b)),
            LaggedStart(
                *[FadeIn(m) for m in [t1_T, t2_T, b1_T, b2_T]],
            ),
            run_time=1,
        )  # ⏱️ t = 1:47.00
        # self.wait(1)

        t1_touch = np.array([left_touch_x, y_top, 0])
        t2_touch = np.array([right_touch_x, y_top, 0])
        b1_touch = np.array([left_touch_x, y_bottom, 0])
        b2_touch = np.array([right_touch_x, y_bottom, 0])

        self.play(
            t1b.animate.move_to(t1_touch),
            t2b.animate.move_to(t2_touch),
            btm1b.animate.move_to(b1_touch),
            btm2b.animate.move_to(b2_touch),
            t1_T.animate.move_to(t1_touch),
            t2_T.animate.move_to(t2_touch),
            b1_T.animate.move_to(b1_touch),
            b2_T.animate.move_to(b2_touch),
            run_time=2.0,
            rate_func=linear,
        )  # ⏱️ t = 1:48.00
        t_T_eq = Tex(r"T", color=WHITE, font_size=76)
        t_T_eq1 = t_T_eq.copy().move_to(t1_touch)
        t_T_eq2 = t_T_eq.copy().move_to(t2_touch)
        self.play(
            t1b.animate.set_fill(eq_color, opacity=1.0),
            t2b.animate.set_fill(eq_color, opacity=1.0),
            Transform(t1_T, t_T_eq1),
            Transform(t2_T, t_T_eq2),
            run_time=3,
            rate_func=linear,
        )  # ⏱️ t = 1:50.00
        self.wait(4)  # ⏱️ t = 1:53.00

        # self.play(
        #     run_time=1.5,
        # )

        te_anchor = thermal_eq.get_center()
        self.play(
            FadeOut(
                VGroup(t1b, t2b, btm1b, btm2b, t1_T, t2_T, b1_T, b2_T),
            ),
            FadeOut(VGroup(thermal_eq, top_ul)),
            temp_title.animate.move_to(te_anchor),
            run_time=1.5,
        )  # ⏱️ t = 1:57.00
        self.wait(3)  # ⏱️ t = 1:58.50

        scale_h = 4.4
        scale_x = -1.35
        scale_bottom = np.array([scale_x, -0.5 * scale_h, 0.0])
        scale_top = np.array([scale_x, 0.5 * scale_h, 0.0])
        scale_main = Line(scale_bottom, scale_top, stroke_width=4, color=WHITE)
        n_inc = 17
        scale_ticks = VGroup()
        for k in range(n_inc):
            u = k / (n_inc - 1)
            p = interpolate(scale_bottom, scale_top, u)
            tick = Line(p + 0.11 * LEFT, p + 0.11 * RIGHT, stroke_width=2, color=WHITE)
            scale_ticks.add(tick)
        measure_group = VGroup(scale_main, scale_ticks).move_to(np.array([scale_x, 0.0, 0.0]))

        lab_cold = TexText("Cold", font_size=40, color=vibrant_blue).set_color(vibrant_blue)
        lab_cold.next_to(scale_bottom, RIGHT, buff=0.28)
        lab_hot = TexText("Hot", font_size=40, color=vibrant_red).set_color(vibrant_red)
        lab_hot.next_to(scale_top, RIGHT, buff=0.28)
        lab_mild = TexText("Mildly warm", font_size=38, color=eq_color).set_color(eq_color)
        lab_mild.next_to(measure_group.get_center(), RIGHT, buff=0.32)
        big_q = TexText("?", font_size=130, color=WHITE)
        big_q.next_to(lab_mild, DR, buff=0.25)

        self.play(FadeIn(measure_group, lag_ratio=0.05), run_time=1.5)  # ⏱️ t = 2:01.50
        self.play(
            FadeIn(lab_cold, shift=0.08 * RIGHT),
            FadeIn(lab_hot, shift=0.08 * RIGHT),
            FadeIn(lab_mild, shift=0.08 * RIGHT),
            run_time=1.5,
        )  # ⏱️ t = 2:03.00
        self.wait(2)  # ⏱️ t = 2:04.50
        self.play(DrawBorderThenFill(big_q), run_time=2)  # ⏱️ t = 2:06.50
        self.wait(2.5)  # ⏱️ t = 2:08.50
        self.play(
            FadeOut(VGroup(measure_group, lab_cold, lab_hot, lab_mild, big_q)),
            run_time=1.5,
        )  # ⏱️ t = 2:11.00

        cy = -1.45
        cx1 = -2.45
        cx2 = 2.45
        lbl_in = 0.36 * RIGHT + 0.12 * UP

        z_blk = 0
        z_tex = 12

        c1 = make_block(vibrant_red, np.array([cx1, cy, 0]))
        c2 = make_block(eq_color, np.array([cx2, cy, 0]))
        c1.set_z_index(z_blk)
        c2.set_z_index(z_blk)
        c1_T = Tex(r"T", color=WHITE, font_size=100).move_to(c1.get_center())
        c2_T = Tex(r"T", color=WHITE, font_size=72).move_to(c2.get_center())
        c1_T.set_z_index(z_tex)
        c2_T.set_z_index(z_tex)
        c1_lbl = TexText("Cube 1", font_size=22, color=WHITE).move_to(c1.get_corner(DL) + lbl_in)
        c2_lbl = TexText("Cube 2", font_size=22, color=WHITE).move_to(c2.get_corner(DL) + lbl_in)
        c1_lbl.set_z_index(z_tex + 1)
        c2_lbl.set_z_index(z_tex + 1)

        def stick_c1_lbl(m):
            m.move_to(c1.get_corner(DL) + lbl_in)

        def stick_c2_lbl(m):
            m.move_to(c2.get_corner(DL) + lbl_in)

        c1_lbl.add_updater(stick_c1_lbl)
        c2_lbl.add_updater(stick_c2_lbl)
        self.wait(0.5)  # ⏱️ t = 2:12.50
        self.play(
            FadeIn(VGroup(c1, c2, c1_T, c2_T, c1_lbl, c2_lbl)),
            run_time=1.5,
        )  # ⏱️ t = 2:13.00
        self.wait(1)  # ⏱️ t = 2:14.50

        c3_y0 = cy + block_size + 1.15
        c3 = make_block(vibrant_blue, np.array([0.0, c3_y0, 0.0]))
        c3.set_z_index(z_blk)
        c3_T = Tex(r"T", color=WHITE, font_size=50).move_to(c3.get_center())
        c3_T.set_z_index(z_tex)
        c3_lbl = TexText("Cube 3", font_size=22, color=WHITE).move_to(c3.get_corner(DL) + lbl_in)
        c3_lbl.set_z_index(z_tex + 1)

        def stick_c3_lbl(m):
            m.move_to(c3.get_corner(DL) + lbl_in)

        c3_lbl.add_updater(stick_c3_lbl)
        self.play(FadeIn(VGroup(c3, c3_T, c3_lbl)), run_time=1.5)  # ⏱️ t = 2:15.50
        self.wait(6.5)  # ⏱️ t = 2:17.00
        c3_on1 = np.array([cx1, cy + block_size, 0.0])
        self.play(
            c3.animate.move_to(c3_on1),
            c3_T.animate.move_to(c3_on1),
            run_time=1.5,
            rate_func=smooth,
        )  # ⏱️ t = 2:23.50

        c1_T_tgt = Tex(r"T", color=WHITE, font_size=76).move_to(c1.get_center())
        c3_T_tgt = Tex(r"T", color=WHITE, font_size=76).move_to(c3_on1)
        c1_T_tgt.set_z_index(z_tex)
        c3_T_tgt.set_z_index(z_tex)
        self.play(
            c1.animate.set_fill(eq_color, opacity=1.0),
            c3.animate.set_fill(eq_color, opacity=1.0),
            Transform(c1_T, c1_T_tgt),
            Transform(c3_T, c3_T_tgt),
            run_time=2.0,
            rate_func=linear,
        )  # ⏱️ t = 2:25.00
        c1_T.set_z_index(z_tex)
        c3_T.set_z_index(z_tex)

        eq13 = TexText("System 1, System 3 in equilibrium", font_size=34, color=WHITE)
        eq13.set_z_index(8)
        eq13.move_to(np.array([0.0, cy - 1.15, 0.0]))
        self.play(FadeIn(eq13, shift=0.08 * UP), run_time=1.0)  # ⏱️ t = 2:27.00
        self.wait(1)  # ⏱️ t = 2:28.00

        c3_above = np.array([0.0, c3_y0, 0.0])
        self.play(
            c3.animate.move_to(c3_above),
            c3_T.animate.move_to(c3_above),
            run_time=1.5,
            rate_func=smooth,
        )  # ⏱️ t = 2:29.00
        # self.wait(0.35)

        c3_on2 = np.array([cx2, cy + block_size, 0.0])
        self.play(
            c3.animate.move_to(c3_on2),
            c3_T.animate.move_to(c3_on2),
            run_time=1.5,
            rate_func=smooth,
        )  # ⏱️ t = 2:30.50
        self.wait(1)  # ⏱️ t = 2:32.00

        eq23 = TexText("System 2, System 3 in equilibrium", font_size=34, color=WHITE)
        eq23.set_z_index(8)
        eq23.next_to(eq13, DOWN, buff=0.22).align_to(eq13, LEFT)
        self.play(FadeIn(eq23, shift=0.08 * UP), run_time=1.0)  # ⏱️ t = 2:33.00
        self.wait(9.5)  # ⏱️ t = 2:34.00

        imply12 = TexText(r"$\Rightarrow$ So System 1, System 2 in equilibrium", font_size=32, color=WHITE)
        imply12.set_z_index(8)
        imply12.next_to(eq23, DOWN, buff=0.22)
        self.play(FadeIn(imply12, shift=0.08 * UP), run_time=1.0)  # ⏱️ t = 2:43.50
        self.wait(8.5)  # ⏱️ t = 2:44.50

        self.play(HazeAround(c1), run_time=1.5)  # ⏱️ t = 2:53.00
        self.play(HazeAround(c2), run_time=1.5)  # ⏱️ t = 2:54.50
        self.wait(9)  # ⏱️ t = 2:56.00

        zlaw = TexText(
            "(Specifically: If System 1 is in ",
            "thermal equilibrium",
            " with System 3,\nand System 2 is in ",
            "thermal equilibrium",
            " with System 3,\nthen System 1 is in ",
            "thermal equilibrium",
            " with System 2.)",
            font_size=25,
            color=WHITE,
        )
        for te in zlaw.get_parts_by_tex("thermal equilibrium"):
            te.set_color_by_gradient(ORANGE, BLUE)
        zlaw.set_z_index(8)

        # self.play( run_time=1)

        c3_below_init = np.array([0.0, c3_y0 - 0.68, 0.0])
        self.play(
            FadeOut(VGroup(eq13, eq23, imply12)),
            c3.animate.move_to(c3_below_init),
            c3_T.animate.move_to(c3_below_init),
            run_time=1,
            rate_func=smooth,
        )  # ⏱️ t = 3:05.00

        cube_lift = 1.2 * UP
        self.play(
            c1.animate.shift(cube_lift),
            c2.animate.shift(cube_lift),
            c3.animate.shift(cube_lift),
            c1_T.animate.shift(cube_lift),
            c2_T.animate.shift(cube_lift),
            c3_T.animate.shift(cube_lift),
            FadeOut(temp_title),
            run_time=1,
            rate_func=smooth,
        )  # ⏱️ t = 3:06.00
        # self.wait(0.35)

        z0_title = TexText(r"Zeroth Law of Thermodynamics", font_size=52, color=WHITE)
        z0_title[11:26].set_color_by_gradient(ORANGE,BLUE)
        z0_title.set_z_index(9)
        z0_title.move_to(np.array([0.0, -1.72, 0.0]))
        zlaw.next_to(z0_title, DOWN, buff=0.38)
        zlaw.set_x(0.0)

        self.play(DrawBorderThenFill(z0_title), run_time=1.5)  # ⏱️ t = 3:07.00
        # self.wait(0.5)
        self.play(FadeIn(zlaw, shift=0.08 * DOWN), run_time=1)  # ⏱️ t = 3:08.50
        self.wait(5)  # ⏱️ t = 3:09.50

        self.play(FadeOut(zlaw), FadeOut(z0_title))  # ⏱️ t = 3:14.50

        eq_question = TexText(
            r"But how do we know if systems \\ are in thermal equilibrium?",
            font_size=32,
            color=WHITE,
        )
        eq_question[28:46].set_color_by_gradient(ORANGE,BLUE)
        eq_question.set_z_index(10)
        eq_question.next_to(c3, UR, buff=0.2).shift(0.15 * RIGHT)
        self.play(FadeIn(eq_question), run_time=1)  # ⏱️ t = 3:15.50
        self.wait(15.5)  # ⏱️ t = 3:16.50

        use_therm = TexText(r"$\Rightarrow$ Use a thermometer", font_size=34, color=WHITE)
        use_therm.set_z_index(10)
        use_therm.next_to(eq_question, DOWN, buff=0.28)
        self.play(FadeIn(use_therm, shift=0.08 * DOWN), run_time=1.0)  # ⏱️ t = 3:32.00
        self.wait(4)  # ⏱️ t = 3:33.00

        c3_anchor = c3.get_center().copy()

        c3_lbl.clear_updaters()
        self.play(
            FadeOut(VGroup(c3, c3_T, c3_lbl)),
            run_time=1.0,
        )  # ⏱️ t = 3:37.00

        def make_thermometer_mobject(base_scale=1.2):
            v_scale = base_scale
            sw = max(2.0, 2.5 * (v_scale / 1.2))
            bulb_c = np.array([0.0, -0.62 * v_scale, 0.0])
            bulb_r = 0.34 * v_scale
            gap_deg = 42.0
            arc_span = 360.0 - gap_deg
            bulb_arc = Arc(
                radius=bulb_r,
                start_angle=np.deg2rad(90 + gap_deg / 2),
                angle=np.deg2rad(arc_span),
                arc_center=bulb_c,
                stroke_color=WHITE,
                stroke_width=sw,
            )
            mercury_bulb = Circle(
                radius=bulb_r * 0.78,
                stroke_width=0,
                fill_color=RED,
                fill_opacity=0.92,
            ).move_to(bulb_c)

            p_left = bulb_arc.get_start()
            p_right = bulb_arc.get_end()
            stem_span = (0.88 - (-0.62)) * v_scale
            y_cap = bulb_c[1] + stem_span
            left_rail = Line(p_left, np.array([p_left[0], y_cap, 0.0]), stroke_width=0.85 * sw, color=WHITE)
            right_rail = Line(p_right, np.array([p_right[0], y_cap, 0.0]), stroke_width=0.85 * sw, color=WHITE)
            top_bar = Line(left_rail.get_end(), right_rail.get_end(), stroke_width=0.85 * sw, color=WHITE)

            y_lo = left_rail.get_start()[1] + 0.08 * v_scale
            y_hi = left_rail.get_end()[1] - 0.08 * v_scale
            x_left = p_left[0]
            x_right = p_right[0]
            tick_len = 0.1 * v_scale
            ticks = VGroup()
            n_t = 9
            for k in range(n_t):
                t = k / (n_t - 1)
                y = y_lo + t * (y_hi - y_lo)
                ticks.add(
                    Line(
                        np.array([x_left, y, 0.0]),
                        np.array([x_left + tick_len, y, 0.0]),
                        stroke_width=0.6 * sw,
                        color=GREY_B,
                    ),
                    Line(
                        np.array([x_right, y, 0.0]),
                        np.array([x_right - tick_len, y, 0.0]),
                        stroke_width=0.6 * sw,
                        color=GREY_B,
                    ),
                )

            shaft_top = y_cap - 0.06 * v_scale
            shaft_bot = bulb_c[1] + 0.06 * v_scale
            shaft_base = bulb_c[1] + (bulb_r * 0.78)
            shaft_mid = 0.5 * (shaft_base + shaft_top)
            mercury_line = Line(
                np.array([0.0, shaft_base, 0.0]),
                np.array([0.0, shaft_mid, 0.0]),
                stroke_color=RED,
                stroke_width=max(4.0, 4.5 * (v_scale / 1.2)),
            )

            tube = VGroup(left_rail, right_rail, top_bar, ticks)
            inner = VGroup(mercury_bulb, bulb_arc, mercury_line)
            body = VGroup(inner, tube).set_z_index(2)
            t_tex = Tex(r"T", color=WHITE, font_size=int(42 * np.sqrt(v_scale / 1.2)))
            t_tex.move_to(body.get_corner(UR))
            t_tex.set_z_index(11)
            thermo_grp = VGroup(body, t_tex)
            return thermo_grp, mercury_line, mercury_bulb, t_tex, shaft_base, shaft_top, shaft_mid

        thermo_all, mercury_line, mercury_bulb, t_thermo, sh_base, sh_top, sh_mid = make_thermometer_mobject()
        thermo_word_part = use_therm.get_part_by_tex("thermometer")
        thermo_word_box = SurroundingRectangle(
            thermo_word_part,
            buff=0.06,
            stroke_width=3,
            color=RED,
        )
        thermo_word_box.set_z_index(10)
        thermo_all.move_to(c3_anchor)
        thermo_all.set_z_index(10)

            # ShowCreation(thermo_word_box),
        self.play(
            FadeIn(thermo_all),
            run_time=1,
        )  # ⏱️ t = 3:38.00
        self.wait(0.5)  # ⏱️ t = 3:39.00

        mercury_haze = VGroup(mercury_line, mercury_bulb)
        self.play(HazeAround(mercury_haze), run_time=1)  # ⏱️ t = 3:39.50
        self.wait(2)  # ⏱️ t = 3:40.50

        up_red = Tex(r"\uparrow", color=vibrant_red, font_size=48).set_color(vibrant_red)
        up_red.next_to(t_thermo, RIGHT, buff=0.12)
        up_red.set_z_index(12)
        stem_len = sh_top - sh_base

        def mercury_segment_to(target_y):
            p_base = mercury_bulb.get_top()
            p_end = np.array([p_base[0], target_y, p_base[2]])
            return mercury_line.animate.put_start_and_end_on(p_base, p_end)

        p_base_now = mercury_bulb.get_top()
        p_top_y = p_base_now[1] + stem_len
        self.add(up_red)
            # FadeIn(up_red, shift=0.06 * LEFT),
        self.play(
            mercury_segment_to(p_top_y),
            run_time=1.5,
            rate_func=smooth,
        )  # ⏱️ t = 3:42.50
        self.remove(up_red)
        # self.play(FadeOut(up_red), run_time=0.12)

        self.wait(1)  # ⏱️ t = 3:44.00
        dn_blue = Tex(r"\downarrow", color=vibrant_blue, font_size=48).set_color(vibrant_blue)
        dn_blue.next_to(t_thermo, RIGHT, buff=0.12)
        dn_blue.set_z_index(12)
        p_base_now = mercury_bulb.get_top()
        p_low_y = p_base_now[1] + 0.2 * stem_len
        self.add(dn_blue)
            # FadeIn(dn_blue, shift=0.06 * LEFT),
        self.play(
            mercury_segment_to(p_low_y),
            run_time=1.5,
            rate_func=smooth,
        )  # ⏱️ t = 3:45.00
        self.remove(dn_blue)
        # self.play(FadeOut(dn_blue), run_time=0.12)

        self.wait(5)  # ⏱️ t = 3:46.50
        grey_fill = "#8A8A8A"
        self.play(
            FadeOut(c1_T),
            FadeOut(c2_T),
            c1.animate.set_fill(grey_fill, opacity=1.0),
            c2.animate.set_fill(grey_fill, opacity=1.0),
            FadeOut(eq_question),
            FadeOut(use_therm),
            run_time=1.5,
        )  # ⏱️ t = 3:51.50
        self.wait(2)  # ⏱️ t = 3:53.00
        bulb_r = 0.34 * 1.2
        c1_left = c1.get_center()[0] - 0.5 * block_size
        bulb_touch_y = c1.get_center()[1]
        target_bulb = np.array([c1_left - bulb_r, bulb_touch_y, 0.0])
        self.play(thermo_all.animate.shift(target_bulb - mercury_bulb.get_center()), run_time=1.5, rate_func=smooth)  # ⏱️ t = 3:55.00
        # self.wait(0.35)

        up_red2 = Tex(r"\uparrow", color=vibrant_red, font_size=48).set_color(vibrant_red)
        up_red2.next_to(t_thermo, RIGHT, buff=0.12)
        up_red2.set_z_index(12)
        p_base_now = mercury_bulb.get_top()
        p_mid_y = p_base_now[1] + 0.5 * stem_len
        self.add(up_red2)
            # FadeIn(up_red2, shift=0.06 * LEFT),
        self.play(
            mercury_segment_to(p_mid_y),
            run_time=1.5,
            rate_func=smooth,
        )  # ⏱️ t = 3:56.50
        self.remove(up_red2)
        # self.play(FadeOut(up_red2), run_time=0.12)
        self.wait(4)  # ⏱️ t = 3:58.00
        c2_right = c2.get_center()[0] + 0.5 * block_size
        target_bulb2 = np.array([c2_right + bulb_r, bulb_touch_y, 0.0])
        self.play(thermo_all.animate.shift(target_bulb2 - mercury_bulb.get_center()), run_time=1.5, rate_func=smooth)  # ⏱️ t = 4:02.00
        self.wait(3.5)  # ⏱️ t = 4:03.50

        c1_T_new = Tex(r"T", color=WHITE, font_size=76).move_to(c1.get_center())
        c2_T_new = Tex(r"T", color=WHITE, font_size=76).move_to(c2.get_center())
        c1_T_new.set_z_index(z_tex)
        c2_T_new.set_z_index(z_tex)
        same_eq = TexText(r"Same Temperature, \\ Thermal Equilibrium", font_size=48, color=WHITE)
        same_eq[16:].set_color_by_gradient(ORANGE, BLUE)
        same_eq[4:15].set_color_by_gradient(vibrant_red,vibrant_blue)
        same_eq.set_z_index(10)
        same_eq.move_to(np.array([0.0, -2.55, 0.0]))
        self.play(
            c1.animate.set_fill(eq_color, opacity=1.0),
            c2.animate.set_fill(eq_color, opacity=1.0),
            FadeIn(c1_T_new),
            FadeIn(c2_T_new),
            FadeIn(same_eq, shift=0.08 * UP),
            run_time=1.5,
        )  # ⏱️ t = 4:07.00
        self.wait(5)  # ⏱️ t = 4:08.50

        c1_lbl.clear_updaters()
        c2_lbl.clear_updaters()

        # def fade_out_all_except_frame(run_time=1.5):
        mobs = [m for m in self.mobjects if m is not self.camera.frame]
        if not mobs:
            return
        self.play(FadeOut(Group(*mobs)), run_time=1.5)  # ⏱️ t = 4:13.50

        # fade_out_all_except_frame()

        thermo_hist, *_ = make_thermometer_mobject(3.25)
        thermo_hist.move_to(ORIGIN + LEFT)
        thermo_hist.set_z_index(10)
        self.play(FadeIn(thermo_hist, shift=0.05 * UP), run_time=1.5)  # ⏱️ t = 4:15.00
        self.wait(5)  # ⏱️ t = 4:16.50

        fa_title = TexText("1714: Daniel Fahrenheit", font_size=42, color=WHITE)
        fa_title.set_z_index(11)
        fa_title.next_to(thermo_hist, RIGHT, buff=1).shift(1.75 * UP)
        fa_ul = Underline(fa_title, buff=0.06)
        fa_ul.set_z_index(11)
        fa_line = TexText(r"0$^\circ$ F: Freezing point of salt water", font_size=32, color=WHITE)
        fa_line.set_z_index(11)
        fa_line.next_to(fa_ul, DOWN, buff=0.12).align_to(fa_title, LEFT)

        self.play(FadeIn(fa_title, shift=0.06 * LEFT), ShowCreation(fa_ul), run_time=1.0)  # ⏱️ t = 4:21.50
        self.wait(1.5)  # ⏱️ t = 4:22.50
        self.play(FadeIn(fa_line, shift=0.05 * DOWN), run_time=1)  # ⏱️ t = 4:24.00
        self.wait(2.5)  # ⏱️ t = 4:25.00

        ce_title = TexText("1742: Anders Celsius", font_size=42, color=WHITE)
        ce_title.set_z_index(11)
        ce_title.next_to(fa_line, DOWN, buff=1).align_to(fa_title, LEFT)
        ce_ul = Underline(ce_title, buff=0.06)
        ce_ul.set_z_index(11)
        ce_l1 = TexText(r"0$^\circ$ C: Freezing point of water;", font_size=32, color=WHITE)
        ce_l2 = TexText(r"100$^\circ$ C: Boiling point of water", font_size=32, color=WHITE)
        ce_l1.set_z_index(11)
        ce_l2.set_z_index(11)
        ce_l1.next_to(ce_ul, DOWN, buff=0.12).align_to(ce_title, LEFT)
        ce_l2.next_to(ce_l1, DOWN, buff=0.08).align_to(ce_title, LEFT)

        self.play(
            FadeIn(ce_title, shift=0.06 * LEFT),
            ShowCreation(ce_ul),
            run_time=1.0,
        )  # ⏱️ t = 4:27.50
        self.wait(0.5)  # ⏱️ t = 4:28.50
        self.play(
            FadeIn(ce_l1, shift=0.05 * DOWN),
            FadeIn(ce_l2, shift=0.05 * DOWN),
            run_time=1,
        )  # ⏱️ t = 4:29.00
        self.wait(6)  # ⏱️ t = 4:30.00

        wt_title = TexText("1848: William Thomson", font_size=42, color=WHITE)
        wt_title.set_z_index(11)
        wt_title.next_to(ce_l2, DOWN, buff=1).align_to(fa_title, LEFT)
        wt_ul = Underline(wt_title, buff=0.06)
        wt_ul.set_z_index(11)
        wt_line = TexText(r"0 K: $-273.15^\circ$C", font_size=32, color=WHITE)
        wt_line.set_z_index(11)
        wt_line.next_to(wt_ul, DOWN, buff=0.12).align_to(wt_title, LEFT)

        self.play(FadeIn(wt_title, shift=0.06 * LEFT), ShowCreation(wt_ul), run_time=1.0)  # ⏱️ t = 4:36.00
        self.wait(3)  # ⏱️ t = 4:37.00
        self.play(FadeIn(wt_line, shift=0.05 * DOWN), run_time=1)  # ⏱️ t = 4:40.00
        self.wait(10.5)  # ⏱️ t = 4:41.00

        mobs = [m for m in self.mobjects if m is not self.camera.frame]
        if not mobs:
            return
        self.play(FadeOut(Group(*mobs)), run_time=1.5)  # ⏱️ t = 4:51.50


        # fade_out_all_except_frame()

        ## App plug here


        logo = ImageMobject('/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Logo/Logo_white.png')
        # logo.scale(0.5)
        logo.fix_in_frame()
        logo.shift(3*UP+2.5*RIGHT)

        logo_text = TexText(r"DECIPHER PHYSICS", font_size=36).set_color(WHITE)
        logo_text.fix_in_frame()
        logo_text.next_to(logo, DOWN, buff=0.05).shift(1*UP)

        # self.wait(1)
        self.play(FadeIn(logo), DrawBorderThenFill(logo_text), run_time=1)  # ⏱️ t = 4:53.00
        # self.wait(0.5)

        bullet_strings = [
            r"$\bullet$ Interactive lessons on this video and more",
            r"$\bullet$ 200+ Practice questions for channel videos \\ \& GCSE physics",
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
            self.play(animation, run_time=1.0)  # ⏱️ t = 4:54.00
            # self.wait(0.2)

        app_store_text = TexText(r"iOS App Store: Decipher Physics (link in desc.)", font_size=32).set_color(GREY_B)
        app_store_text.fix_in_frame()

        website_text = TexText(r"Website version: www.decipherphysics.com", font_size=32).set_color(GREY_B)
        website_text.fix_in_frame()
        website_text.next_to(bullets, DOWN, aligned_edge=LEFT, buff=1)
        app_store_text.next_to(website_text, DOWN, aligned_edge=LEFT, buff=0.35)

        self.play(FadeIn(app_store_text),FadeIn(website_text), run_time=1.0)  # ⏱️ t = 4:55.00
        # self.play( run_time=1.0)
        self.wait(5)  # ⏱️ t = 4:56.00

        outro_group = Group(logo, logo_text, bullets, app_store_text, website_text)

        self.play(*(FadeOut(mob) for mob in outro_group), run_time=1.5)  # ⏱️ t = 5:01.00
        # self.wait(0.5)


        ## End of app plug


        summary_title = TexText("Summary", font_size=60, color=WHITE)
        summary_title.to_edge(UP, buff=0.35).shift(2.5*LEFT)
        summary_ul = Underline(summary_title, buff=0.08)
        self.play(FadeIn(summary_title, shift=0.08 * DOWN), ShowCreation(summary_ul), run_time=1.5)  # ⏱️ t = 5:02.50

        left_x = -6.5
        p1 = TexText(
            "1. Systems always evolve toward thermal equilibrium",
            font_size=36,
            color=WHITE,
        )
        p1[27:45].set_color_by_gradient(ORANGE,BLUE)
        p1.move_to(np.array([left_x, 2.7, 0.0]), aligned_edge=LEFT)
        self.wait(2)  # ⏱️ t = 5:04.00
        self.play(FadeIn(p1, shift=0.08 * DOWN), run_time=1.0)  # ⏱️ t = 5:06.00

        eq_blue = "#4E6E9E"
        warm_red = "#CF6B45"

        cup_bottom_y = -2.0
        cup_top_y = 1.9
        water_level_y = 0.72
        cx = 3.35
        half_w_bot = 1.05
        half_w_top = 1.35
        bl = np.array([cx - half_w_bot, cup_bottom_y, 0.0])
        br = np.array([cx + half_w_bot, cup_bottom_y, 0.0])
        tl = np.array([cx - half_w_top, cup_top_y, 0.0])
        tr = np.array([cx + half_w_top, cup_top_y, 0.0])

        left_wall = Line(bl, tl, stroke_width=7)
        right_wall = Line(br, tr, stroke_width=7)
        cup_bottom = Line(bl, br, stroke_width=7)
        t_w = (water_level_y - cup_bottom_y) / (cup_top_y - cup_bottom_y)
        wx0 = bl[0] + (tl[0] - bl[0]) * t_w
        wx1 = br[0] + (tr[0] - br[0]) * t_w
        water_line = Line(
            np.array([wx0, water_level_y, 0.0]),
            np.array([wx1, water_level_y, 0.0]),
            stroke_width=5,
        )

        surface_y = cup_bottom_y
        surface_line = Line(
            np.array([-FRAME_X_RADIUS + 0.35, surface_y, 0.0]),
            np.array([FRAME_X_RADIUS - 0.35, surface_y, 0.0]),
            stroke_width=6,
        )

        def hatch_backslash_under_line(line, n=36, slash_len=0.11, gap=0.05):
            a, b = line.get_start(), line.get_end()
            x0, x1 = min(a[0], b[0]), max(a[0], b[0])
            y_line = 0.5 * (a[1] + b[1])
            y0 = y_line - gap
            g = VGroup()
            for k in range(n):
                s = (k + 0.5) / n
                cx_ = x0 + s * (x1 - x0)
                dx = slash_len / np.sqrt(2.0)
                dy = slash_len / np.sqrt(2.0)
                g.add(
                    Line(
                        [cx_ + dx * 0.5, y0 - dy * 0.5, 0.0],
                        [cx_ - dx * 0.5, y0 + dy * 0.5, 0.0],
                        stroke_width=2.2,
                        stroke_color=GREY_B,
                    )
                )
            return g

        cold_overlay = Rectangle(
            width=FRAME_WIDTH + 0.3,
            height=FRAME_HEIGHT + 0.3,
            fill_color=eq_blue,
            fill_opacity=0.18,
            stroke_width=0,
        ).move_to(ORIGIN)
        cold_overlay.set_z_index(-20)
        coffee_fill = Polygon(
            bl,
            br,
            np.array([wx1, water_level_y, 0.0]),
            np.array([wx0, water_level_y, 0.0]),
            fill_color=warm_red,
            fill_opacity=0.26,
            stroke_width=0,
        )
        coffee_fill.set_z_index(-19)

        surface_hatch = hatch_backslash_under_line(surface_line)
        cup_group = VGroup(left_wall, right_wall, cup_bottom, water_line)
        cup_label = TexText("Cup of coffee", font_size=38, color=WHITE).next_to(cup_group, DOWN, buff=0.25)
        coffee_scene = VGroup(cold_overlay, coffee_fill, cup_group, surface_line, surface_hatch, cup_label)

        t_hot = Tex(r"T", font_size=108, color=WHITE).move_to(np.array([cx, -0.35, 0.0]))
        t_room = Tex(r"T", font_size=52, color=WHITE).move_to(np.array([5.6, 1.55, 0.0]))
        t_hot.set_z_index(12)
        t_room.set_z_index(12)
        self.wait(3)  # ⏱️ t = 5:07.00
        self.play(FadeIn(coffee_scene), FadeIn(t_hot), FadeIn(t_room), run_time=1.5)  # ⏱️ t = 5:10.00
        coffee_fill_cold = coffee_fill.copy().set_fill("#5A7CAD", opacity=0.23)
        t_hot_target = t_hot.copy().scale(0.48)
        self.play(
            Transform(coffee_fill, coffee_fill_cold),
            Transform(t_hot, t_hot_target),
            run_time=4,
            rate_func=linear,
        )  # ⏱️ t = 5:11.50
        self.wait(11)  # ⏱️ t = 5:15.50

        p2 = TexText("2. Temperature: property of nature", font_size=36, color=WHITE)
        p2.next_to(p1, DOWN, buff=0.4).align_to(p1, LEFT)
        p2[2:13].set_color_by_gradient(vibrant_red,BLUE)
        self.play(FadeIn(p2, shift=0.08 * DOWN), run_time=1.0)  # ⏱️ t = 5:26.50
        # self.wait(4)
        self.play(
            FlashAround(t_hot, color=YELLOW, buff=0.08),
            FlashAround(t_room, color=YELLOW, buff=0.08),
            run_time=1.5,
        )  # ⏱️ t = 5:27.50
        self.wait(0.5)  # ⏱️ t = 5:29.00

        p3 = TexText(
            r"3. If two objects in thermal equilibrium,",
            font_size=36,
            color=WHITE,
        )
        p3[16:34].set_color_by_gradient(ORANGE,BLUE)
        # p3[40:52].set_color_by_gradient(vibrant_red,BLUE)

        p3.next_to(p2, DOWN, buff=0.4).align_to(p1, LEFT)
        p3_2 = TexText(
            r"their temperatures are equal",
            font_size=36,
            color=WHITE,
        ).next_to(p3, DOWN, buff=0.15).shift(0.5*LEFT)
        p3_2[5:17].set_color_by_gradient(vibrant_red,BLUE)



        self.play(FadeIn(p3, shift=0.08 * DOWN), run_time=1.0)  # ⏱️ t = 5:29.50
        self.wait(0.5)  # ⏱️ t = 5:30.50
        self.play(FadeIn(p3_2, shift=0.08 * DOWN), run_time=1.0)  # ⏱️ t = 5:31.00

        self.wait(5)  # ⏱️ t = 5:32.00

        p4 = TexText(
            r"4. Temperature is a consistent quantity \\ (Zeroth Law of Thermodynamics)",
            font_size=36,
            color=WHITE,
        )
        p4[2:13].set_color_by_gradient(vibrant_red,BLUE)
        p4[46:60].set_color_by_gradient(ORANGE,BLUE)

        p4.next_to(p3_2, DOWN, buff=0.4).align_to(p1, LEFT)
        self.play(FadeIn(p4, shift=0.08 * DOWN), run_time=1.0)  # ⏱️ t = 5:37.00
        self.wait(5)  # ⏱️ t = 5:38.00

        self.play(FadeOut(VGroup(coffee_scene, t_hot, t_room)), run_time=1.5)  # ⏱️ t = 5:45.50

        thermo_sum, mercury_sum, mercury_bulb_sum, t_sum, sh_base2, sh_top2, _ = make_thermometer_mobject(3.25)
        thermo_sum.move_to(np.array([3.35, -0.05, 0.0]))
        thermo_sum.set_z_index(10)
        self.play(FadeIn(thermo_sum, shift=0.06 * UP), run_time=1.5)  # ⏱️ t = 5:47.00

        stem_len2 = sh_top2 - sh_base2

        def mercury_segment_to_sum(frac):
            p_base = mercury_bulb_sum.get_top()
            p_end = np.array([p_base[0], p_base[1] + frac * stem_len2, p_base[2]])
            return mercury_sum.animate.put_start_and_end_on(p_base, p_end)

        self.play(mercury_segment_to_sum(0.5), run_time=1)  # ⏱️ t = 5:48.50
        up_s = Tex(r"\uparrow", color=vibrant_red, font_size=58).next_to(t_sum, RIGHT, buff=0.12).set_z_index(12).set_color(vibrant_red)
        self.add(up_s)
            # FadeIn(up_s, shift=0.06 * LEFT), 
        self.play(
            mercury_segment_to_sum(1.0), run_time=1, rate_func=smooth
        )  # ⏱️ t = 5:49.50
        self.remove(up_s)

        # self.play(FadeOut(up_s), run_time=0.12)

        dn_s = Tex(r"\downarrow", color=vibrant_blue, font_size=58).next_to(t_sum, RIGHT, buff=0.12).set_z_index(12).set_color(vibrant_blue)
        self.add(dn_s)
            # FadeIn(dn_s, shift=0.06 * LEFT), 
        self.play(
            mercury_segment_to_sum(0.2), run_time=1, rate_func=smooth
        )  # ⏱️ t = 5:50.50
        self.remove(dn_s)

        # self.play(FadeOut(dn_s), run_time=0.12)
        self.add(up_s)
        self.play(mercury_segment_to_sum(0.5), run_time=1.0, rate_func=smooth)  # ⏱️ t = 5:51.50
        self.remove(up_s)

        p5 = TexText(
            r"5. Thermometer: anything that responds to ",
            font_size=36,
            color=WHITE,
        )
        # p5[36:47].set_color_by_gradient(vibrant_red,BLUE)
        p5.next_to(p4, DOWN, buff=0.4).align_to(p1, LEFT)

        p5_2 = TexText(
            r"temperature in a visible way",
            font_size=36,
            color=WHITE,
        )
        p5_2[0:11].set_color_by_gradient(vibrant_red,BLUE)
        p5_2.next_to(p5, DOWN, buff=0.15).shift(0.6*LEFT)
        self.wait(3)  # ⏱️ t = 5:52.50



        self.play(FadeIn(p5, shift=0.08 * DOWN),FadeIn(p5_2, shift=0.08 * DOWN), run_time=1.0)  # ⏱️ t = 5:55.50
        self.wait(8)  # ⏱️ t = 5:56.50

        self.play(FadeOut(thermo_sum), run_time=1.0)  # ⏱️ t = 6:04.50

        y_cubes = -0.15
        left_sep_r = 2.2
        right_sep_r = 5.25
        left_touch_r = 3.05
        right_touch_r = 4.45
        c_warm = Square(
            side_length=block_size,
            stroke_color=WHITE,
            stroke_width=4,
            fill_color=vibrant_red,
            fill_opacity=1.0,
        ).move_to(np.array([left_sep_r, y_cubes, 0.0]))
        c_cold = Square(
            side_length=block_size,
            stroke_color=WHITE,
            stroke_width=4,
            fill_color=vibrant_blue,
            fill_opacity=1.0,
        ).move_to(np.array([right_sep_r, y_cubes, 0.0]))

        t_warm = Tex(r"T", color=WHITE, font_size=88).move_to(c_warm.get_center()).set_z_index(11)
        t_cold = Tex(r"T", color=WHITE, font_size=56).move_to(c_cold.get_center()).set_z_index(11)
        cubes_rhs = VGroup(c_warm, c_cold, t_warm, t_cold)
        self.play(FadeIn(cubes_rhs), run_time=1.5)  # ⏱️ t = 6:05.50

        exch_q = TexText("What is being exchanged here?", font_size=34, color=WHITE)
        exch_q.next_to(VGroup(c_warm, c_cold), DOWN, buff=0.45).align_to(c_warm, LEFT)
        self.play(
            c_warm.animate.move_to(np.array([left_touch_r, y_cubes, 0.0])),
            c_cold.animate.move_to(np.array([right_touch_r, y_cubes, 0.0])),
            t_warm.animate.move_to(np.array([left_touch_r, y_cubes, 0.0])),
            t_cold.animate.move_to(np.array([right_touch_r, y_cubes, 0.0])),
            run_time=2.0,
            rate_func=linear,
        )  # ⏱️ t = 6:07.00

        t_eq_l = Tex(r"T", color=WHITE, font_size=72).move_to(c_warm.get_center())
        t_eq_r = Tex(r"T", color=WHITE, font_size=72).move_to(c_cold.get_center())
        self.play(
            c_warm.animate.set_fill(eq_color, opacity=1.0),
            c_cold.animate.set_fill(eq_color, opacity=1.0),
            Transform(t_warm, t_eq_l),
            Transform(t_cold, t_eq_r),
            FadeIn(exch_q, shift=0.06 * DOWN),
            run_time=2.0,
            rate_func=linear,
        )  # ⏱️ t = 6:09.00
        self.wait(7.5)  # ⏱️ t = 6:11.00
        # self.play(FadeOut(VGroup(cubes_rhs, exch_q)), run_time=1.0)
        # self.wait(12.9)

        next_lect = TexText("Next Lecture:", font_size=52, color=WHITE)
        next_lect.next_to(p5_2, DOWN, buff=0.5).shift(1.5*RIGHT)
        next_ul = Underline(next_lect, buff=0.07)
        heat_txt = TexText("Heat", font_size=50, color=WHITE).set_color(vibrant_red)
        heat_txt.next_to(next_ul, DOWN, buff=0.2)
        self.play(FadeIn(next_lect, shift=0.08 * DOWN), ShowCreation(next_ul), run_time=1.5)  # ⏱️ t = 6:18.50
        self.wait(3)  # ⏱️ t = 6:20.00
        self.play(DrawBorderThenFill(heat_txt), run_time=2)  # ⏱️ t = 6:23.00
        self.wait(1)  # ⏱️ t = 6:25.00

        mobs = [m for m in self.mobjects if m is not self.camera.frame]
        if not mobs:
            return
        self.play(FadeOut(Group(*mobs)), run_time=1)  # ⏱️ t = 6:26.00


class Temperature2Thumbnail(Scene):
    """Thumbnail scene for Thermodynamics Fundamentals Ch. 2."""

    def construct(self):
        vibrant_red = "#E63946"
        vibrant_blue = BLUE
        purple_mix = interpolate_color(vibrant_red, vibrant_blue, 0.5)

        self.camera.frame.move_to(ORIGIN)
        self.camera.frame.set_height(FRAME_HEIGHT)

        # Background matches Ch. 1 thumbnail style.
        bg = Rectangle(
            width=2 * FRAME_X_RADIUS + 0.5,
            height=2 * FRAME_Y_RADIUS + 0.5,
            fill_color=BLACK,
            fill_opacity=1.0,
            stroke_width=0,
        )
        self.add(bg)

        # Decipher Physics logo, mirrored to top-right as requested.
        logo_corner_w = 1.8
        logo_corner_h = 1.0
        logo_black_box = Rectangle(
            width=logo_corner_w,
            height=logo_corner_h,
            fill_color=BLACK,
            fill_opacity=1.0,
            stroke_width=0,
        )
        logo_black_box.to_corner(UR, buff=0)
        self.add(logo_black_box)

        logo = ImageMobject(
            "/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Logo/Logo_white.png"
        )
        logo.set_height(logo_corner_h * 3.5)
        logo.move_to(logo_black_box.get_center()).shift(0.5 * LEFT + 0.5 * DOWN)
        self.add(logo)

        # Bottom text block identical style to Ch. 1 thumbnail.
        thermo_text = TexText("Thermodynamics", font_size=110, color=WHITE)
        fundamentals_text = TexText("Fundamentals", font_size=110, color=WHITE)
        title_block = VGroup(thermo_text, fundamentals_text).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        title_block.to_corner(DL, buff=0.35)

        ch_text = TexText("Ch. 2", font_size=160, color=WHITE)
        ch_text.to_corner(DR, buff=0.35).shift(0.25 * UP + 0.15 * LEFT)
        self.add(title_block, ch_text)

        # New central visual: three outlined squares with different temperatures.
        sq_side = 2.15
        left_sq = Square(
            side_length=sq_side,
            stroke_color=WHITE,
            stroke_width=6,
            fill_color=vibrant_red,
            fill_opacity=1.0,
        ).move_to(np.array([-3.0, 0.35, 0.0]))
        right_sq = Square(
            side_length=sq_side,
            stroke_color=WHITE,
            stroke_width=6,
            fill_color=purple_mix,
            fill_opacity=1.0,
        ).move_to(np.array([3.0, 0.35, 0.0]))
        top_sq = Square(
            side_length=sq_side,
            stroke_color=WHITE,
            stroke_width=6,
            fill_color=vibrant_blue,
            fill_opacity=1.0,
        ).move_to(np.array([0.0, 2.65, 0.0]))

        t_left = Tex(r"T", font_size=175, color=WHITE).move_to(left_sq.get_center())
        t_top = Tex(r"T", font_size=95, color=WHITE).move_to(top_sq.get_center())
        t_right = Tex(r"T", font_size=135, color=WHITE).move_to(right_sq.get_center())

        self.add(left_sq, right_sq, top_sq, t_left, t_top, t_right)

        

class Temperature2ThumbnailV2(Scene):
    """Alternate thumbnail scene for Thermodynamics Fundamentals Ch. 2."""

    def construct(self):
        vibrant_red = "#E63946"
        vibrant_blue = BLUE
        eq_color = "#766A9F"

        purple_mix = interpolate_color(vibrant_red, vibrant_blue, 0.5)

        self.camera.frame.move_to(ORIGIN)
        self.camera.frame.set_height(FRAME_HEIGHT)

        # Background: same as Thermodynamics Ch. 1 thumbnail.
        bg = Rectangle(
            width=2 * FRAME_X_RADIUS + 0.5,
            height=2 * FRAME_Y_RADIUS + 0.5,
            fill_color=BLACK,
            fill_opacity=1.0,
            stroke_width=0,
        )
        self.add(bg)

        # Top-left logo block identical placement/style to Ch. 1.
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

        logo = ImageMobject(
            "/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Logo/Logo_white.png"
        )
        logo.set_height(logo_corner_h * 3.5)
        logo.move_to(logo_black_box.get_center()).shift(0.5 * RIGHT + 0.5 * DOWN)
        self.add(logo)

        # Bottom text block identical to Ch. 1 styling.
        thermo_text = TexText("Thermodynamics", font_size=110, color=WHITE)
        fundamentals_text = TexText("Fundamentals", font_size=110, color=WHITE)
        title_block = VGroup(thermo_text, fundamentals_text).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        title_block.to_corner(DL, buff=0.35)

        ch_text = TexText("Ch. 2", font_size=160, color=WHITE)
        ch_text.to_corner(DR, buff=0.35).shift(0.25 * UP + 0.15 * LEFT)
        self.add(title_block, ch_text)

        # Three-square visual (positions per requested layout).
        sq_side = 1.95
        left_sq = Square(
            side_length=sq_side,
            stroke_color=WHITE,
            stroke_width=6,
            fill_color=vibrant_red,
            fill_opacity=1.0,
        ).move_to(np.array([-5.55, 0.25, 0.0]))
        right_sq = Square(
            side_length=sq_side,
            stroke_color=WHITE,
            stroke_width=6,
            fill_color=eq_color,
            fill_opacity=1.0,
        ).move_to(np.array([1.05, 0.35, 0.0]))
        top_sq = Square(
            side_length=sq_side,
            stroke_color=WHITE,
            stroke_width=6,
            fill_color=vibrant_blue,
            fill_opacity=1.0,
        ).move_to(np.array([-2.25, 2.55, 0.0]))

        t_left = Tex(r"T", color=WHITE, font_size=160).move_to(left_sq.get_center())
        t_top = Tex(r"T", color=WHITE, font_size=90).move_to(top_sq.get_center())
        t_right = Tex(r"T", color=WHITE, font_size=125).move_to(right_sq.get_center())
        self.add(left_sq, right_sq, top_sq, t_left, t_top, t_right)

        # Right-side thermometer model with the same details used in Temperature2.
        def make_thumb_thermometer(base_scale=2.35):
            v_scale = base_scale
            sw = max(2.0, 2.5 * (v_scale / 1.2))
            bulb_c = np.array([0.0, -0.62 * v_scale, 0.0])
            bulb_r = 0.34 * v_scale
            gap_deg = 42.0
            arc_span = 360.0 - gap_deg
            bulb_arc = Arc(
                radius=bulb_r,
                start_angle=np.deg2rad(90 + gap_deg / 2),
                angle=np.deg2rad(arc_span),
                arc_center=bulb_c,
                stroke_color=WHITE,
                stroke_width=sw,
            )
            mercury_bulb = Circle(
                radius=bulb_r * 0.78,
                stroke_width=0,
                fill_color=RED,
                fill_opacity=0.92,
            ).move_to(bulb_c)

            p_left = bulb_arc.get_start()
            p_right = bulb_arc.get_end()
            stem_span = (0.88 - (-0.62)) * v_scale
            y_cap = bulb_c[1] + stem_span
            left_rail = Line(p_left, np.array([p_left[0], y_cap, 0.0]), stroke_width=0.85 * sw, color=WHITE)
            right_rail = Line(p_right, np.array([p_right[0], y_cap, 0.0]), stroke_width=0.85 * sw, color=WHITE)
            top_bar = Line(left_rail.get_end(), right_rail.get_end(), stroke_width=0.85 * sw, color=WHITE)

            y_lo = left_rail.get_start()[1] + 0.08 * v_scale
            y_hi = left_rail.get_end()[1] - 0.08 * v_scale
            x_left = p_left[0]
            x_right = p_right[0]
            tick_len = 0.1 * v_scale
            ticks = VGroup()
            for k in range(9):
                t = k / 8
                y = y_lo + t * (y_hi - y_lo)
                ticks.add(
                    Line(
                        np.array([x_left, y, 0.0]),
                        np.array([x_left + tick_len, y, 0.0]),
                        stroke_width=0.6 * sw,
                        color=GREY_B,
                    ),
                    Line(
                        np.array([x_right, y, 0.0]),
                        np.array([x_right - tick_len, y, 0.0]),
                        stroke_width=0.6 * sw,
                        color=GREY_B,
                    ),
                )

            shaft_top = y_cap - 0.06 * v_scale
            shaft_base = bulb_c[1] + (bulb_r * 0.78)
            shaft_mid = 0.5 * (shaft_base + shaft_top)
            mercury_line = Line(
                np.array([0.0, shaft_base, 0.0]),
                np.array([0.0, shaft_mid, 0.0]),
                stroke_color=RED,
                stroke_width=max(4.0, 4.5 * (v_scale / 1.2)),
            )

            tube = VGroup(left_rail, right_rail, top_bar, ticks)
            inner = VGroup(mercury_bulb, bulb_arc, mercury_line)
            body = VGroup(inner, tube)
            t_tex = Tex(r"T", color=WHITE, font_size=int(42 * np.sqrt(v_scale / 1.2)))
            t_tex.move_to(body.get_corner(UR))
            return VGroup(body, t_tex)

        thermo = make_thumb_thermometer(2.45)
        thermo.move_to(np.array([4.85, 0.85, 0.0]))
        self.add(thermo)
        self.wait(1)
