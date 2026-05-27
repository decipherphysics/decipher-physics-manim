from manimlib import *
import numpy as np


class FirstLaw1(Scene):
    def construct(self):
        vibrant_red = "#E63946"
        vibrant_blue = BLUE
        eq_color = "#766A9F"
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Thermodynamics/L3_firstlaw/audio/firstlaw1.mp3')

        block_size = 1.5
        y0 = 0.2
        left_sep_x = -2.2
        right_sep_x = 2.2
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

        # Opening: two iron blocks + title.
        b1 = make_block(vibrant_red, np.array([left_sep_x, y0, 0.0]))
        b2 = make_block(vibrant_blue, np.array([right_sep_x, y0, 0.0]))
        t1 = Tex(r"T", font_size=88, color=WHITE).move_to(b1.get_center())
        t2 = Tex(r"T", font_size=56, color=WHITE).move_to(b2.get_center())
        b1.set_z_index(2)
        b2.set_z_index(2)
        t1.set_z_index(10)
        t2.set_z_index(10)

        title = TexText("Two blocks of iron", font_size=56, color=WHITE)
        title.move_to(np.array([0.0, 3.0, 0.0]))
        title_ul = Underline(title, buff=0.08, stroke_width=2)

        self.play(
            FadeIn(VGroup(b1, b2, t1, t2)),
            FadeIn(title),
            ShowCreation(title_ul),
            run_time=1.5,
        )  # ⏱️ t = 0:00.00

        # Move together and equalize temperature.
        self.play(
            b1.animate.move_to(np.array([left_touch_x, y0, 0.0])),
            b2.animate.move_to(np.array([right_touch_x, y0, 0.0])),
            t1.animate.move_to(np.array([left_touch_x, y0, 0.0])),
            t2.animate.move_to(np.array([right_touch_x, y0, 0.0])),
            run_time=2,
            rate_func=linear,
        )  # ⏱️ t = 0:01.50
        t_eq_l = Tex(r"T", font_size=72, color=WHITE).move_to(b1.get_center())
        t_eq_r = Tex(r"T", font_size=72, color=WHITE).move_to(b2.get_center())
        self.play(
            b1.animate.set_fill(eq_color, opacity=1.0),
            b2.animate.set_fill(eq_color, opacity=1.0),
            Transform(t1, t_eq_l),
            Transform(t2, t_eq_r),
            run_time=3.0,
            rate_func=linear,
        )  # ⏱️ t = 0:03.50

        thermal_eq = TexText(r"Thermal Equilibrium", font_size=54, color=WHITE)
        thermal_eq.set_color_by_gradient(ORANGE, BLUE)
        thermal_eq.next_to(VGroup(b1, b2), DOWN, buff=0.45)
        self.play(DrawBorderThenFill(thermal_eq), run_time=1.5)  # ⏱️ t = 0:06.50
        self.wait(6)  # ⏱️ t = 0:08.00

        # Energy question + haze.
        energy_q = TexText(r"But where does energy \\ fit into all this?", font_size=40, color=WHITE)
        energy_q.next_to(VGroup(b1, b2), RIGHT, buff=1).shift(0.35 * UP)
        self.play(DrawBorderThenFill(energy_q), run_time=1.5)  # ⏱️ t = 0:14.00
        self.wait(2.5)  # ⏱️ t = 0:15.50
        self.play(HazeAround(b1), run_time=1.5)  # ⏱️ t = 0:18.00
        self.play(HazeAround(b2), run_time=1.5)  # ⏱️ t = 0:19.50
        self.wait(2)  # ⏱️ t = 0:21.00

        # Re-layout for lecture roadmap.
        blocks_grp = VGroup(b1, b2, t1, t2)
            # title.animate.shift(4.25 * LEFT), 
            # title_ul.animate.shift(4.25 * LEFT),
            # thermal_eq.animate.shift(4.25 * LEFT),
        self.play(
            FadeOut(VGroup(title, title_ul)),
            blocks_grp.animate.shift(4.5 * LEFT),
            FadeOut(thermal_eq),
            energy_q.animate.shift(0.5 * UP+0.25*LEFT),
            run_time=1.5,
        )  # ⏱️ t = 0:23.00

        lecture_title = TexText("This Lecture:", font_size=46, color=WHITE)
        lecture_title.next_to(energy_q, DOWN, buff=0.6)
        lecture_ul = Underline(lecture_title, buff=0.08, stroke_width=2)
        self.play(DrawBorderThenFill(lecture_title), ShowCreation(lecture_ul), run_time=1.5)  # ⏱️ t = 0:24.50
        self.wait(0.5)  # ⏱️ t = 0:26.00
        self.play(HazeAround(b1), run_time=1.0)  # ⏱️ t = 0:26.50
        self.play(HazeAround(b2), run_time=1.0)  # ⏱️ t = 0:27.50

        item1 = TexText(r"1. Heat $Q$", font_size=36, color=WHITE)
        item1.next_to(lecture_ul, DOWN, buff=0.25).align_to(lecture_title, LEFT).shift(0.25*LEFT)
        item1[2:7].set_color(vibrant_red)
        self.play(FadeIn(item1, shift=0.08 * DOWN), run_time=1.5)  # ⏱️ t = 0:28.50
        self.wait(4)  # ⏱️ t = 0:30.00
        item1_5 = TexText(r"2. Internal Energy $U$", font_size=36, color=WHITE)
        item1_5.next_to(item1, DOWN, buff=0.25).align_to(item1, LEFT)
        # item1_5[8:12].set_color(vibrant_red)
        self.play(FadeIn(item1_5, shift=0.08 * DOWN), run_time=1.5)  # ⏱️ t = 0:34.00
        self.wait(5)  # ⏱️ t = 0:35.50

        # Piston scene on the right.
        piston_cx = 0.0
        piston_bottom = -1.8
        piston_top = 1.8
        half_w = 1.45
        gas_top_y0 = 0.6

        left_wall = Line(
            np.array([piston_cx - half_w, piston_bottom, 0.0]),
            np.array([piston_cx - half_w, piston_top, 0.0]),
            stroke_width=6,
            color=WHITE,
        )
        right_wall = Line(
            np.array([piston_cx + half_w, piston_bottom, 0.0]),
            np.array([piston_cx + half_w, piston_top, 0.0]),
            stroke_width=6,
            color=WHITE,
        )
        bottom_wall = Line(
            np.array([piston_cx - half_w, piston_bottom, 0.0]),
            np.array([piston_cx + half_w, piston_bottom, 0.0]),
            stroke_width=6,
            color=WHITE,
        )
        piston_head = Rectangle(width=2 * half_w, height=0.3, stroke_width=0, fill_color=GREY_C, fill_opacity=1.0)
        piston_head.move_to(np.array([piston_cx, gas_top_y0 + 0.15, 0.0]))
        piston_rod = Rectangle(width=0.24, height=0.95, stroke_width=0, fill_color=GREY_C, fill_opacity=1.0)
        piston_rod.next_to(piston_head, UP, buff=0.0)

        gas_fill = Polygon(
            np.array([piston_cx - half_w, piston_bottom, 0.0]),
            np.array([piston_cx + half_w, piston_bottom, 0.0]),
            np.array([piston_cx + half_w, gas_top_y0, 0.0]),
            np.array([piston_cx - half_w, gas_top_y0, 0.0]),
            stroke_width=0,
            fill_color=vibrant_blue,
            fill_opacity=0.45,
        )
        gas_label = Tex(r"T", font_size=82, color=WHITE).move_to(
            np.array([piston_cx, 0.5 * (piston_bottom + gas_top_y0), 0.0])
        ).set_z_index(2)

        piston_title = TexText("Piston", font_size=46, color=WHITE)
        piston_title.next_to(np.array([piston_cx, piston_top, 0.0]), UP, buff=0.28)
        piston_ul = Underline(piston_title, buff=0.07, stroke_width=2)

        piston_scene = VGroup(left_wall, right_wall, bottom_wall, gas_fill, piston_head, piston_rod, gas_label)
            # FadeIn(piston_title, shift=0.08 * DOWN),
            # ShowCreation(piston_ul),
        self.play(
            FadeIn(piston_scene),
            run_time=1.5,
        )  # ⏱️ t = 0:40.50

        press_down = 0.55
        gas_top_y1 = gas_top_y0 - press_down
        gas_fill_hot = Polygon(
            np.array([piston_cx - half_w, piston_bottom, 0.0]),
            np.array([piston_cx + half_w, piston_bottom, 0.0]),
            np.array([piston_cx + half_w, gas_top_y1, 0.0]),
            np.array([piston_cx - half_w, gas_top_y1, 0.0]),
            stroke_width=0,
            fill_color=vibrant_red,
            fill_opacity=0.50,
        )
        piston_head_down = piston_head.copy().shift(press_down * DOWN)
        piston_rod_down = piston_rod.copy().shift(press_down * DOWN)
        gas_label_big = gas_label.copy().scale(1.35).move_to(
            np.array([piston_cx, 0.5 * (piston_bottom + gas_top_y1), 0.0])
        ).set_z_index(2)
        self.play(
            Transform(gas_fill, gas_fill_hot),
            Transform(piston_head, piston_head_down),
            Transform(piston_rod, piston_rod_down),
            Transform(gas_label, gas_label_big),
            run_time=2.0,
            rate_func=smooth,
        )  # ⏱️ t = 0:42.00

        item2 = TexText("3. Work", font_size=36, color=WHITE)
        item2.next_to(item1_5, DOWN, buff=0.25).align_to(item1, LEFT)
        item2[2:6].set_color(PURPLE)
        self.play(FadeIn(item2, shift=0.08 * DOWN), run_time=1.5)  # ⏱️ t = 0:44.00
        self.wait(7.5)  # ⏱️ t = 0:45.50

        # self.play(FlashAround(item1, color=YELLOW, buff=0.06), run_time=1.0)
        # self.play(FlashAround(item2, color=YELLOW, buff=0.06), run_time=1.0)

        item3 = TexText(r"4. The First Law of", font_size=36, color=WHITE)
        item3.next_to(item2, DOWN, buff=0.3).align_to(item2, LEFT)
        item3_2 = TexText(r"Thermodynamics", font_size=36, color=WHITE).set_color_by_gradient(ORANGE,BLUE)
        item3_2.next_to(item3, DOWN, buff=0.18).align_to(item3, LEFT).shift(0.4*RIGHT)
        self.play(FadeIn(item3, shift=0.08 * DOWN),FadeIn(item3_2, shift=0.08 * DOWN), run_time=1.5)  # ⏱️ t = 0:53.00
        self.wait(11.5)  # ⏱️ t = 0:54.50

        mobs = [m for m in self.mobjects if m is not self.camera.frame]
        if mobs:
            self.play(FadeOut(Group(*mobs)), run_time=2)  # ⏱️ t = 1:06.00




class FirstLaw2(Scene):
    def construct(self):
        vibrant_red = "#E63946"
        vibrant_blue = BLUE
        eq_color = "#766A9F"
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Thermodynamics/L3_firstlaw/audio/firstlaw2.mp3')

        block_size = 1.5
        y0 = 0.2
        left_sep_x = -2.2
        right_sep_x = 2.2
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
            for k in range(9):
                t = k / 8
                y = y_lo + t * (y_hi - y_lo)
                ticks.add(
                    Line(np.array([x_left, y, 0.0]), np.array([x_left + tick_len, y, 0.0]), stroke_width=0.6 * sw, color=GREY_B),
                    Line(np.array([x_right, y, 0.0]), np.array([x_right - tick_len, y, 0.0]), stroke_width=0.6 * sw, color=GREY_B),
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
            body = VGroup(mercury_bulb, bulb_arc, mercury_line, tube).set_z_index(3)
            t_tex = Tex(r"T", color=WHITE, font_size=int(42 * np.sqrt(v_scale / 1.2)))
            t_tex.move_to(body.get_corner(UR))
            t_tex.set_z_index(10)
            return VGroup(body, t_tex), mercury_line, mercury_bulb, shaft_base, shaft_top

        # Initial separated blocks (without T labels).
        b1 = make_block(vibrant_red, np.array([left_sep_x, y0, 0.0]))
        b2 = make_block(vibrant_blue, np.array([right_sep_x, y0, 0.0]))
        b1.set_z_index(2)
        b2.set_z_index(2)
        self.play(FadeIn(VGroup(b1, b2)), run_time=1.5)  # ⏱️ t = 0:00.00

        # Thermometer above blocks, then probe hot/cold.
        thermo, mercury_line, mercury_bulb, sh_base, sh_top = make_thermometer_mobject(1.2)
        thermo.move_to(np.array([0.0, 2.05, 0.0]))
        thermo.set_z_index(8)
        self.play(FadeIn(thermo), run_time=1.5)  # ⏱️ t = 0:01.50

        stem_len = sh_top - sh_base

        def mercury_to_frac(frac):
            p_base = mercury_bulb.get_top()
            p_end = np.array([p_base[0], p_base[1] + frac * stem_len, p_base[2]])
            return mercury_line.animate.put_start_and_end_on(p_base, p_end)

        bulb_r = 0.34 * 1.2
        c1_left = b1.get_center()[0] - 0.5 * block_size
        target_bulb_l = np.array([c1_left - bulb_r, b1.get_center()[1], 0.0])
        self.wait(0.5)  # ⏱️ t = 0:03.00
        self.play(thermo.animate.shift(target_bulb_l - mercury_bulb.get_center()), run_time=1.5, rate_func=smooth)  # ⏱️ t = 0:03.50
        up_red = Tex(r"\uparrow", color=vibrant_red, font_size=46).next_to(thermo, LEFT, buff=0.01).set_z_index(11)
        self.add(up_red)
        self.play(mercury_to_frac(1.0), run_time=1.5, rate_func=smooth)  # ⏱️ t = 0:05.00
        # self.play(FadeOut(up_red), run_time=0.12)
        self.remove(up_red)
        t1 = Tex(r"T", font_size=88, color=WHITE).move_to(b1.get_center()).set_z_index(10)
        self.play(DrawBorderThenFill(t1), run_time=0.5)  # ⏱️ t = 0:06.50

        c2_right = b2.get_center()[0] + 0.5 * block_size
        target_bulb_r = np.array([c2_right + bulb_r, b2.get_center()[1], 0.0])
        self.play(thermo.animate.shift(target_bulb_r - mercury_bulb.get_center()), run_time=1.5, rate_func=smooth)  # ⏱️ t = 0:07.00
        dn_blue = Tex(r"\downarrow", color=vibrant_blue, font_size=46).next_to(thermo, RIGHT, buff=0.01).set_z_index(11)
        self.add(dn_blue)
        self.play(mercury_to_frac(0.2), run_time=1.5, rate_func=smooth)  # ⏱️ t = 0:08.50
        self.remove(dn_blue)
        # self.play(FadeOut(dn_blue), run_time=0.12)
        t2 = Tex(r"T", font_size=56, color=WHITE).move_to(b2.get_center()).set_z_index(10)
        self.play(DrawBorderThenFill(t2), run_time=0.5)  # ⏱️ t = 0:10.00
        self.wait(0.5)  # ⏱️ t = 0:10.50
        # Contact + equalization.
        # self.play( run_time=1)
        self.play(
            FadeOut(thermo),
            b1.animate.move_to(np.array([left_touch_x, y0, 0.0])),
            b2.animate.move_to(np.array([right_touch_x, y0, 0.0])),
            t1.animate.move_to(np.array([left_touch_x, y0, 0.0])),
            t2.animate.move_to(np.array([right_touch_x, y0, 0.0])),
            run_time=1.5,
            rate_func=linear,
        )  # ⏱️ t = 0:11.00
        t_eq_l = Tex(r"T", font_size=72, color=WHITE).move_to(b1.get_center())
        t_eq_r = Tex(r"T", font_size=72, color=WHITE).move_to(b2.get_center())
        self.play(
            b1.animate.set_fill(eq_color, opacity=1.0),
            b2.animate.set_fill(eq_color, opacity=1.0),
            Transform(t1, t_eq_l),
            Transform(t2, t_eq_r),
            run_time=2.0,
            rate_func=linear,
        )  # ⏱️ t = 0:12.50
        self.wait(5.5)  # ⏱️ t = 0:14.50
        t1.set_z_index(20)
        t2.set_z_index(20)
        self.play(FlashAround(t1, color=YELLOW, buff=0.08, stroke_width=8, z_index=200))  # ⏱️ t = 0:20.00
        self.play(FlashAround(t2, color=YELLOW, buff=0.08, stroke_width=8, z_index=200))  # ⏱️ t = 0:21.00
        self.wait(4.5)  # ⏱️ t = 0:22.00


        txt1 = TexText("Something is being transferred between the two systems...", font_size=40, color=WHITE)
        txt1.next_to(VGroup(b1, b2), DOWN, buff=0.55)
        self.play(DrawBorderThenFill(txt1), run_time=1.5)  # ⏱️ t = 0:26.50
        self.wait(1.5)  # ⏱️ t = 0:28.00

        temp_txt = TexText("Temperature?", font_size=44, color=WHITE)
        temp_txt.next_to(txt1, DOWN, buff=0.25)
        self.play(FadeIn(temp_txt, shift=0.08 * DOWN), run_time=1)  # ⏱️ t = 0:29.50
        # self.wait(0.8)

        strike = Line(temp_txt.get_left() + 0.1 * LEFT, temp_txt.get_right() + 0.1 * RIGHT, stroke_color=RED, stroke_width=6)
        self.play(ShowCreation(strike), run_time=1)  # ⏱️ t = 0:30.50
        self.wait(0.5)  # ⏱️ t = 0:31.50
        self.play(FadeOut(VGroup(temp_txt, strike)), run_time=1)  # ⏱️ t = 0:32.00
        self.wait(3)  # ⏱️ t = 0:33.00
        t1.set_z_index(20)
        t2.set_z_index(20)
        self.play(FlashAround(t1, color=YELLOW, buff=0.08, stroke_width=8, z_index=200))  # ⏱️ t = 0:36.00
        self.play(FlashAround(t2, color=YELLOW, buff=0.08, stroke_width=8, z_index=200))  # ⏱️ t = 0:37.00
        self.wait(7)  # ⏱️ t = 0:38.00

        energy_txt = TexText("Energy", font_size=52, color=WHITE)
        energy_txt.next_to(txt1, DOWN, buff=0.25)
        self.play(DrawBorderThenFill(energy_txt), run_time=1.5)  # ⏱️ t = 0:45.00
        self.wait(2.5)  # ⏱️ t = 0:46.50


        ##Edit in here

        overlay = Rectangle(
            width=FRAME_WIDTH - 2,
            height=FRAME_HEIGHT - 1,
            stroke_color=WHITE,
            stroke_width=4,
            fill_color='#111111',
            fill_opacity=0.95,
        ).move_to(ORIGIN).set_z_index(40)
        self.play(ShowCreation(overlay), run_time=1.0)  # ⏱️ t = 0:49.00

        phase_title = TexText("Phase changes", font_size=56, color=WHITE).set_z_index(41)
        phase_title.move_to(np.array([0.0, 2.8, 0.0]))
        phase_ul = Underline(phase_title, buff=0.08, stroke_width=2).set_z_index(41)
        self.play(FadeIn(phase_title, shift=0.08 * DOWN), ShowCreation(phase_ul), run_time=1.5)  # ⏱️ t = 0:50.00

        ph_size = 1.85
        ph1 = ImageMobject(
            "/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Thermodynamics/L3_firstlaw/images/clear-ice-cube-stockcake.jpg.webp"
        ).set_z_index(41)
        ph1.set_height(ph_size)
        ph1.move_to(np.array([-4.1, 0.6, 0.0]))
        ph1_box = SurroundingRectangle(ph1, buff=0.04, stroke_width=3, color=WHITE).set_z_index(41)
        self.play(FadeIn(ph1), ShowCreation(ph1_box), run_time=1.5)  # ⏱️ t = 0:51.50
        low_t = TexText(r"Low $T$", font_size=38, color=WHITE).set_z_index(41)
        low_t.next_to(ph1_box, DOWN, buff=0.2)
        self.play(FadeIn(low_t, shift=0.06 * DOWN), run_time=1)  # ⏱️ t = 0:53.00

        arr1 = Arrow(ph1_box.get_right() + 0.15 * RIGHT, ph1_box.get_right() + 1.5 * RIGHT, buff=0.0, stroke_width=5, color=WHITE).set_z_index(41).shift(0.3*RIGHT)
        self.play(FadeIn(arr1), run_time=1)  # ⏱️ t = 0:54.00

        ph2 = ImageMobject(
            "/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Thermodynamics/L3_firstlaw/images/7360.jpg.webp"
        ).set_z_index(41)
        ph2.set_height(ph_size)
        ph2.move_to(np.array([0.2, 0.6, 0.0]))
        ph2_box = SurroundingRectangle(ph2, buff=0.04, stroke_width=3, color=WHITE).set_z_index(41)
        self.play(FadeIn(ph2), ShowCreation(ph2_box), run_time=1.5)  # ⏱️ t = 0:55.00

        arr2 = Arrow(ph2_box.get_right() + 0.15 * RIGHT, ph2_box.get_right() + 1.5 * RIGHT, buff=0.0, stroke_width=5, color=WHITE).set_z_index(41).shift(0.3*RIGHT)
        self.play(FadeIn(arr2), run_time=1)  # ⏱️ t = 0:56.50

        ph3 = ImageMobject(
            "/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Thermodynamics/L3_firstlaw/images/6.jpg.webp"
        ).set_z_index(41)
        ph3.set_height(ph_size)
        ph3.set_width(ph_size, stretch=True)
        ph3.move_to(np.array([4.5, 0.6, 0.0]))
        ph3_box = SurroundingRectangle(ph3, buff=0.04, stroke_width=3, color=WHITE).set_z_index(41)
        self.play(FadeIn(ph3), ShowCreation(ph3_box), run_time=1.5)  # ⏱️ t = 0:57.50
        high_t = TexText(r"High $T$", font_size=38, color=WHITE).set_z_index(41)
        high_t.next_to(ph3_box, DOWN, buff=0.2)
        self.play(FadeIn(high_t, shift=0.06 * DOWN), run_time=1)  # ⏱️ t = 0:59.00

        less_e = TexText(r"Less energetic \\ (generally)", font_size=32, color=WHITE).set_z_index(41)
        more_e = TexText(r"More energetic \\ (generally)", font_size=32, color=WHITE).set_z_index(41)
        less_e.next_to(low_t, DOWN, buff=0.3)
        more_e.next_to(high_t, DOWN, buff=0.3)
        self.wait(9.5)  # ⏱️ t = 1:00.00
        self.play(DrawBorderThenFill(less_e), DrawBorderThenFill(more_e), run_time=1.5)  # ⏱️ t = 1:09.50
        self.wait(2)  # ⏱️ t = 1:11.00
        # Restore normal layering before removing the overlay stack
        b1.set_z_index(2)
        b2.set_z_index(2)
        t1.set_z_index(10)
        t2.set_z_index(10)
        self.play(
            FadeOut(overlay),
            FadeOut(phase_title),
            FadeOut(phase_ul),
            FadeOut(ph1),
            FadeOut(ph1_box),
            FadeOut(low_t),
            FadeOut(arr1),
            FadeOut(ph2),
            FadeOut(ph2_box),
            FadeOut(arr2),
            FadeOut(ph3),
            FadeOut(ph3_box),
            FadeOut(high_t),
            FadeOut(less_e),
            FadeOut(more_e),
            run_time=1.5,
        )  # ⏱️ t = 1:13.00

        # Replay initial block-contact equalization with heat arrow/caption.
        self.play(FadeOut(VGroup(b1, b2, t1, t2)), run_time=1)  # ⏱️ t = 1:14.50
        b1 = make_block(vibrant_red, np.array([left_sep_x, y0, 0.0])).set_z_index(2)
        b2 = make_block(vibrant_blue, np.array([right_sep_x, y0, 0.0])).set_z_index(2)
        t1 = Tex(r"T", font_size=88, color=WHITE).move_to(b1.get_center()).set_z_index(10)
        t2 = Tex(r"T", font_size=56, color=WHITE).move_to(b2.get_center()).set_z_index(10)
        self.play(FadeIn(VGroup(b1, b2, t1, t2)), run_time=1.0)  # ⏱️ t = 1:15.50
        self.play(
            b1.animate.move_to(np.array([left_touch_x, y0, 0.0])),
            b2.animate.move_to(np.array([right_touch_x, y0, 0.0])),
            t1.animate.move_to(np.array([left_touch_x, y0, 0.0])),
            t2.animate.move_to(np.array([right_touch_x, y0, 0.0])),
            run_time=1.5,
            rate_func=linear,
        )  # ⏱️ t = 1:16.50
        heat_flow_mid = TexText("Heat", font_size=44, color=vibrant_red).set_color(vibrant_red)
        heat_flow_mid.next_to(VGroup(b1, b2), UP, buff=0.35)
        flow_arrow_mid = Vector(1.2 * RIGHT, color=vibrant_red, stroke_width=6).set_color(vibrant_red)
        flow_arrow_mid.next_to(heat_flow_mid, DOWN, buff=0.1)
        self.add(heat_flow_mid, flow_arrow_mid)
        t_eq_l_mid = Tex(r"T", font_size=72, color=WHITE).move_to(b1.get_center())
        t_eq_r_mid = Tex(r"T", font_size=72, color=WHITE).move_to(b2.get_center())
        self.play(
            b1.animate.set_fill(eq_color, opacity=1.0),
            b2.animate.set_fill(eq_color, opacity=1.0),
            Transform(t1, t_eq_l_mid),
            Transform(t2, t_eq_r_mid),
            run_time=2.0,
            rate_func=linear,
        )  # ⏱️ t = 1:18.00
        self.remove(heat_flow_mid, flow_arrow_mid)

        # t1.set_z_index(20)
        # t2.set_z_index(20)
        # # self.play(FlashAround(t1, color=YELLOW, buff=0.08), run_time=1.0)
        # self.play(FlashAround(t2, color=YELLOW, buff=0.08), run_time=1.0)



        self.wait(6)  # ⏱️ t = 1:20.00


        heat_txt = TexText(r"Heat $Q$", font_size=52, color=WHITE).set_color(vibrant_red).move_to(energy_txt.get_center())
        self.play(Transform(energy_txt, heat_txt), run_time=1.5)  # ⏱️ t = 1:26.00
        self.wait(0.5)  # ⏱️ t = 1:27.50
        heat_def = TexText(r"$\Rightarrow$Energy transferred due to temperature differences", font_size=34, color=WHITE)
        heat_def.next_to(energy_txt, DOWN, buff=0.2)
        self.play(FadeIn(heat_def, shift=0.08 * DOWN), run_time=1.5)  # ⏱️ t = 1:28.00
        self.wait(6.5)  # ⏱️ t = 1:29.50
        # Replay initial hot/cold with labels.
        # self.play( run_time=0.8)
        b1r = make_block(vibrant_red, np.array([left_sep_x, y0, 0.0])).set_z_index(2)
        b2r = make_block(vibrant_blue, np.array([right_sep_x, y0, 0.0])).set_z_index(2)
        t1r = Tex(r"T", font_size=88, color=WHITE).move_to(b1r.get_center()).set_z_index(10)
        t2r = Tex(r"T", font_size=56, color=WHITE).move_to(b2r.get_center()).set_z_index(10)
        self.play(FadeOut(VGroup(b1, b2, t1, t2)),FadeIn(VGroup(b1r, b2r, t1r, t2r)), run_time=1.5)  # ⏱️ t = 1:36.00

        self.play(
            b1r.animate.move_to(np.array([left_touch_x, y0, 0.0])),
            b2r.animate.move_to(np.array([right_touch_x, y0, 0.0])),
            t1r.animate.move_to(np.array([left_touch_x, y0, 0.0])),
            t2r.animate.move_to(np.array([right_touch_x, y0, 0.0])),
            run_time=1.5,
            rate_func=linear,
        )  # ⏱️ t = 1:37.50

        heat_flow = TexText("Heat", font_size=44, color=vibrant_red).set_color(vibrant_red)
        heat_flow.next_to(VGroup(b1r, b2r), UP, buff=0.35)
        flow_arrow = Vector(1.2 * RIGHT, color=vibrant_red, stroke_width=6).set_color(vibrant_red)
        flow_arrow.next_to(heat_flow, DOWN, buff=0.1)
        # self.play(FadeIn(heat_flow, shift=0.06 * UP), GrowArrow(flow_arrow), run_time=0.5)
        self.add(heat_flow,flow_arrow)
        t_eq_l2 = Tex(r"T", font_size=72, color=WHITE).move_to(b1r.get_center())
        t_eq_r2 = Tex(r"T", font_size=72, color=WHITE).move_to(b2r.get_center())
        self.play(
            b1r.animate.set_fill(eq_color, opacity=1.0),
            b2r.animate.set_fill(eq_color, opacity=1.0),
            Transform(t1r, t_eq_l2),
            Transform(t2r, t_eq_r2),
            run_time=2.0,
            rate_func=linear,
        )  # ⏱️ t = 1:39.00
        self.remove(heat_flow,flow_arrow)
        self.wait(5)  # ⏱️ t = 1:41.00
        but_why = TexText(r"But why is this happening?", font_size=52, color=vibrant_red).move_to(np.array([3.8,2.2,0]))
        but_why_2 = TexText(r"$\Rightarrow$Second Law of Thermodynamics", font_size=40, color=vibrant_red).next_to(but_why,DOWN,buff=0.2)


        self.play(DrawBorderThenFill(but_why),run_time=1.5)  # ⏱️ t = 1:46.00
        self.wait(1.5)  # ⏱️ t = 1:47.50
        self.play(FadeIn(but_why_2),run_time=1.5)  # ⏱️ t = 1:49.00
        self.wait(1)  # ⏱️ t = 1:50.50
        self.play(FadeOut(but_why),FadeOut(but_why_2))  # ⏱️ t = 1:51.50


        ##Insert new code here
        self.wait(4)  # ⏱️ t = 1:52.50

        self.play(
            FadeOut(VGroup(b1r, b2r, t1r, t2r)),
            FadeOut(txt1),
            FadeOut(heat_def),
            run_time=1.5,
        )  # ⏱️ t = 1:56.50
        self.play(
            energy_txt.animate.shift(4 * UP + 3 * LEFT).scale(1.5),
            run_time=1.5,
        )  # ⏱️ t = 1:58.00
        self.wait(3.5)  # ⏱️ t = 1:59.50

        energy_arrow = Arrow(energy_txt.get_right() + 0.3 * RIGHT, energy_txt.get_right() + 2.0 * RIGHT, buff=0.0, stroke_width=5, color=WHITE)
        stored_txt = TexText(r"Must be stored somewhere...", font_size=40, color=WHITE)
        stored_txt.next_to(energy_arrow, RIGHT, buff=0.3)

        self.play(GrowArrow(energy_arrow), FadeIn(stored_txt), run_time=1.5)  # ⏱️ t = 2:03.00
        self.wait(2.5)  # ⏱️ t = 2:04.50

        internal_u_txt = TexText(r"Internal Energy $U$", font_size=40, color=WHITE).next_to(energy_arrow, RIGHT, buff=0.3)
        self.play(Transform(stored_txt, internal_u_txt), run_time=1.5)  # ⏱️ t = 2:07.00

        b1r = make_block(vibrant_red, np.array([left_sep_x, y0, 0.0])).set_z_index(2)
        b2r = make_block(vibrant_blue, np.array([right_sep_x, y0, 0.0])).set_z_index(2)
        t1r = Tex(r"T", font_size=88, color=WHITE).move_to(b1r.get_center()).set_z_index(10)
        t2r = Tex(r"T", font_size=56, color=WHITE).move_to(b2r.get_center()).set_z_index(10)
        u1 = Tex(r"U_1", font_size=88, color=WHITE).next_to(b1r, DOWN, buff=0.25)
        u2 = Tex(r"U_2", font_size=56, color=WHITE).next_to(b2r, DOWN, buff=0.25)
        self.wait(1)  # ⏱️ t = 2:08.50
        self.play(FadeIn(VGroup(b1r, b2r, t1r, t2r, u1, u2)), run_time=1.5)  # ⏱️ t = 2:09.50
        self.wait(11.5)  # ⏱️ t = 2:11.00
        self.play(
            FlashAround(u1, color=YELLOW, buff=0.08, stroke_width=8, z_index=200),
            FlashAround(u2, color=YELLOW, buff=0.08, stroke_width=8, z_index=200),
            run_time=1.5,
        )  # ⏱️ t = 2:22.50

        self.play(
            FlashAround(t1r, color=YELLOW, buff=0.08, stroke_width=8, z_index=200),
            FlashAround(t2r, color=YELLOW, buff=0.08, stroke_width=8, z_index=200),
            run_time=1.5,
        )  # ⏱️ t = 2:24.00

        rel_txt = TexText(
            r"(The relationship between $T$ and $U$ depends on the systems themselves "
            r"(via entropy $S$: $T = \left(\frac{\partial U}{\partial S}\right)_{V,N}$, if you're curious), "
            r"but this isn't important at this stage)",
            font_size=32,
            color=WHITE,
        )
        rel_txt.next_to(VGroup(b1r, b2r, u1, u2), DOWN, buff=0.5)
        self.wait(1)  # ⏱️ t = 2:25.50
        # rel_txt.set_width(FRAME_WIDTH - 1.2)
        self.play(FadeIn(rel_txt, shift=0.08 * DOWN), run_time=1.5)  # ⏱️ t = 2:26.50
        self.wait(2.5)  # ⏱️ t = 2:28.00
        self.play(FadeOut(rel_txt), run_time=1)  # ⏱️ t = 2:30.50

        self.wait(0.5)  # ⏱️ t = 2:31.50

        self.play(FadeOut(VGroup(b1r, b2r, t1r, t2r, u1, u2)), run_time=1.5)  # ⏱️ t = 2:32.00
        self.wait(0.5)  # ⏱️ t = 2:33.50
        u_probe_arrow = Arrow(
            stored_txt.get_bottom() + 1 * DOWN,
            stored_txt.get_bottom() + 0.15 * DOWN,
            buff=0.0,
            stroke_width=5,
            color=WHITE,
        )
        q_mark = TexText("?", font_size=100, color=WHITE).next_to(u_probe_arrow, DOWN, buff=0.2)
        self.play(FadeIn(u_probe_arrow), run_time=1.5)  # ⏱️ t = 2:34.00
        self.play(DrawBorderThenFill(q_mark), run_time=1.5)  # ⏱️ t = 2:35.50

        self.wait(2)  # ⏱️ t = 2:37.00

        mobs = [m for m in self.mobjects if m is not self.camera.frame]
        if mobs:
            self.play(FadeOut(Group(*mobs)), run_time=1.5)  # ⏱️ t = 2:39.00



        # # Reset blocks again, then transition to piston-around-blocks view.
        # self.play(FadeOut(VGroup(b1r, b2r, t1r, t2r)), run_time=0.9)
        # b1i = make_block(RED, np.array([left_sep_x, y0, 0.0])).set_z_index(2)
        # b2i = make_block(vibrant_blue, np.array([right_sep_x, y0, 0.0])).set_z_index(2)
        # t1i = Tex(r"T", font_size=88, color=WHITE).move_to(b1i.get_center()).set_z_index(10)
        # t2i = Tex(r"T", font_size=56, color=WHITE).move_to(b2i.get_center()).set_z_index(10)
        # self.play(FadeIn(VGroup(b1i, b2i, t1i, t2i)), run_time=0.9)
        # self.wait(0.6)

        # self.play(FadeOut(VGroup(txt1, energy_txt, heat_def)), run_time=0.8)
        # self.wait(0.6)

        # Piston around each block (snug fit).
        # pad = 0.02
        # head_h = 0.22

        # def block_piston(block):
        #     c = block.get_center()
        #     x0 = c[0] - 0.5 * block_size - pad
        #     x1 = c[0] + 0.5 * block_size + pad
        #     yb = c[1] - 0.5 * block_size - pad
        #     yt = c[1] + 0.5 * block_size + pad
        #     left = Line([x0, yb, 0], [x0, yt, 0], stroke_width=5, color=WHITE)
        #     right = Line([x1, yb, 0], [x1, yt, 0], stroke_width=5, color=WHITE)
        #     bot = Line([x0, yb, 0], [x1, yb, 0], stroke_width=5, color=WHITE)
        #     head = Rectangle(width=(x1 - x0), height=head_h, stroke_width=0, fill_color=GREY_C, fill_opacity=1.0)
        #     head.move_to(np.array([c[0], yt + 0.5 * head_h, 0.0]))
        #     return VGroup(left, right, bot, head), head

        # piston_l, phead_l = block_piston(b1i)
        # piston_r, phead_r = block_piston(b2i)
        # self.play(FadeIn(VGroup(piston_l, piston_r)), run_time=1.5)

        # d1 = Tex(r"\downarrow", font_size=54, color=WHITE).next_to(phead_l, UP, buff=0.04)
        # d2 = Tex(r"\downarrow", font_size=54, color=WHITE).next_to(phead_r, UP, buff=0.04)
        # self.play(FadeIn(d1), FadeIn(d2), run_time=0.5)

        # b1_hotter = b1i.copy().set_fill(vibrant_red, opacity=1.0).scale(np.array([1.0, 0.88, 1.0]))
        # b2_warmer = b2i.copy().set_fill("#FF9B3A", opacity=1.0).scale(np.array([1.0, 0.92, 1.0]))
        # b1_hotter.move_to(b1i.get_center() + 0.05 * DOWN)
        # b2_warmer.move_to(b2i.get_center() + 0.04 * DOWN)
        # t1i_hot = Tex(r"T", font_size=102, color=WHITE).move_to(b1_hotter.get_center()).set_z_index(10)
        # t2i_hot = Tex(r"T", font_size=74, color=WHITE).move_to(b2_warmer.get_center()).set_z_index(10)
        # phead_l_dn = phead_l.copy().shift(0.12 * DOWN)
        # phead_r_dn = phead_r.copy().shift(0.1 * DOWN)
        # self.play(
        #     Transform(b1i, b1_hotter),
        #     Transform(b2i, b2_warmer),
        #     Transform(t1i, t1i_hot),
        #     Transform(t2i, t2i_hot),
        #     Transform(phead_l, phead_l_dn),
        #     Transform(phead_r, phead_r_dn),
        #     run_time=2.2,
        #     rate_func=smooth,
        # )
        # self.play(FadeOut(d1), FadeOut(d2), run_time=0.2)
        # self.wait(0.8)
        # self.play(FadeOut(VGroup(b1i, b2i, t1i, t2i, piston_l, piston_r)), run_time=1.0)

        # Standalone piston scene (same style as FirstLaw1).
        piston_cx = 0.0
        piston_bottom = -1.8
        piston_top = 1.8
        half_w = 1.45
        gas_top_y0 = 0.6

        left_wall = Line([piston_cx - half_w, piston_bottom, 0], [piston_cx - half_w, piston_top, 0], stroke_width=6, color=WHITE)
        right_wall = Line([piston_cx + half_w, piston_bottom, 0], [piston_cx + half_w, piston_top, 0], stroke_width=6, color=WHITE)
        bottom_wall = Line([piston_cx - half_w, piston_bottom, 0], [piston_cx + half_w, piston_bottom, 0], stroke_width=6, color=WHITE)
        piston_head = Rectangle(width=2 * half_w, height=0.3, stroke_width=0, fill_color=GREY_C, fill_opacity=1.0)
        piston_head.move_to(np.array([piston_cx, gas_top_y0 + 0.15, 0.0]))
        piston_rod = Rectangle(width=0.24, height=0.95, stroke_width=0, fill_color=GREY_C, fill_opacity=1.0).next_to(piston_head, UP, buff=0.0)
        gas_fill = Polygon(
            np.array([piston_cx - half_w, piston_bottom, 0.0]),
            np.array([piston_cx + half_w, piston_bottom, 0.0]),
            np.array([piston_cx + half_w, gas_top_y0, 0.0]),
            np.array([piston_cx - half_w, gas_top_y0, 0.0]),
            stroke_width=0,
            fill_color=vibrant_blue,
            fill_opacity=0.45,
        )
        gas_T = Tex(r"T", font_size=82, color=WHITE).move_to(np.array([piston_cx, 0.5 * (piston_bottom + gas_top_y0), 0.0])).set_z_index(3)
        piston_scene = VGroup(left_wall, right_wall, bottom_wall, gas_fill, piston_head, piston_rod, gas_T)
        self.play(FadeIn(piston_scene), run_time=1.5)  # ⏱️ t = 2:40.50
        self.wait(2)  # ⏱️ t = 2:42.00
        # self.play(HazeAround(gas_fill))
        # self.wait(1)
        # self.play(HazeAround(VGroup(piston_head, piston_rod)))

        gas_lbl = TexText("Gas", font_size=40, color=WHITE).move_to(gas_fill.get_center()).shift(0.75*RIGHT+0.75*DOWN)
        cont_lbl = TexText("Container", font_size=36, color=WHITE).next_to(right_wall, RIGHT, buff=0.35)
        pist_lbl = TexText("Piston", font_size=36, color=WHITE).next_to(piston_head, UP, buff=1.1)
        # self.wait(2)
        self.play(FadeIn(gas_lbl), run_time=1.5)  # ⏱️ t = 2:44.00
        self.play(FadeIn(cont_lbl), run_time=1.5)  # ⏱️ t = 2:45.50
        self.play(FadeIn(pist_lbl), run_time=1.5)  # ⏱️ t = 2:47.00

        teq = TexText("Thermal Equilibrium", font_size=40, color=WHITE).set_color_by_gradient(ORANGE, BLUE)
        teq.next_to(bottom_wall, DOWN, buff=0.3)
        self.wait(7.5)  # ⏱️ t = 2:48.50
        self.play(DrawBorderThenFill(teq), run_time=2)  # ⏱️ t = 2:56.00
        self.wait(0.5)  # ⏱️ t = 2:58.00
        env_overlay = Rectangle(
            width=FRAME_WIDTH + 0.3,
            height=FRAME_HEIGHT + 0.3,
            fill_color=vibrant_blue,
            fill_opacity=0.18,
            stroke_width=0,
        ).move_to(ORIGIN).set_z_index(-20)
        ambient_t = Tex(r"T", font_size=82, color=WHITE).move_to(np.array([5.2, 1.2, 0.0])).set_z_index(2)
        self.play(FadeIn(env_overlay), FadeIn(ambient_t), run_time=1.5)  # ⏱️ t = 2:58.50
        self.wait(4)  # ⏱️ t = 3:00.00

        self.play(FadeOut(VGroup(gas_lbl, cont_lbl, pist_lbl,teq)), run_time=1)  # ⏱️ t = 3:04.00

        f_arrow = Arrow(piston_head.get_right() + 0.55 * UP, piston_head.get_right() + 0.05 * DOWN, buff=0.0, stroke_width=5, color=WHITE)
        f_lbl = Tex(r"\vec{F}", font_size=44, color=WHITE).next_to(f_arrow, RIGHT, buff=0.12)
        self.add(f_arrow, f_lbl)

        press_down = 0.55
        gas_top_y1 = gas_top_y0 - press_down
        gas_fill_hot = Polygon(
            np.array([piston_cx - half_w, piston_bottom, 0.0]),
            np.array([piston_cx + half_w, piston_bottom, 0.0]),
            np.array([piston_cx + half_w, gas_top_y1, 0.0]),
            np.array([piston_cx - half_w, gas_top_y1, 0.0]),
            stroke_width=0,
            fill_color=vibrant_red,
            fill_opacity=0.50,
        )
        piston_head_down = piston_head.copy().shift(press_down * DOWN)
        piston_rod_down = piston_rod.copy().shift(press_down * DOWN)
        gas_T_big = gas_T.copy().scale(1.35).move_to(np.array([piston_cx, 0.5 * (piston_bottom + gas_top_y1), 0.0]))
        self.play(
            Transform(gas_fill, gas_fill_hot),
            Transform(piston_head, piston_head_down),
            Transform(piston_rod, piston_rod_down),
            Transform(gas_T, gas_T_big),
            run_time=4.0,
            rate_func=smooth,
        )  # ⏱️ t = 3:05.00
        self.remove(f_arrow, f_lbl)
        self.wait(5)  # ⏱️ t = 3:09.00

        ##Insert new anims here

        # Reverse previous compression (piston up, gas resets cooler).
        gas_fill_cool = Polygon(
            np.array([piston_cx - half_w, piston_bottom, 0.0]),
            np.array([piston_cx + half_w, piston_bottom, 0.0]),
            np.array([piston_cx + half_w, gas_top_y0, 0.0]),
            np.array([piston_cx - half_w, gas_top_y0, 0.0]),
            stroke_width=0,
            fill_color=vibrant_blue,
            fill_opacity=0.45,
        )
        piston_head_up = piston_head.copy().shift(press_down * UP)
        piston_rod_up = piston_rod.copy().shift(press_down * UP)
        gas_T_small = Tex(r"T", font_size=82, color=WHITE).move_to(
            np.array([piston_cx, 0.5 * (piston_bottom + gas_top_y0), 0.0])
        )
        self.play(
            Transform(gas_fill, gas_fill_cool),
            Transform(piston_head, piston_head_up),
            Transform(piston_rod, piston_rod_up),
            Transform(gas_T, gas_T_small),
            run_time=4.0,
            rate_func=smooth,
        )  # ⏱️ t = 3:14.00
        self.wait(1)  # ⏱️ t = 3:18.00
        # Compress again as before.
        # self.add(f_arrow, f_lbl)

        self.play(
            Transform(gas_fill, gas_fill_hot.copy()),
            Transform(piston_head, piston_head_down.copy()),
            Transform(piston_rod, piston_rod_down.copy()),
            Transform(gas_T, gas_T_big.copy()),
            run_time=4.0,
            rate_func=smooth,
        )  # ⏱️ t = 3:19.00
        # self.remove(f_arrow, f_lbl)
        self.wait(5)  # ⏱️ t = 3:23.00

        heat_q_probe = TexText("Heat?", font_size=48, color=vibrant_red).set_color(vibrant_red)
        heat_q_probe.next_to(piston_scene, DOWN, buff=0.5)
        self.play(DrawBorderThenFill(heat_q_probe), run_time=1.5)  # ⏱️ t = 3:28.00
        heat_q_strike = Line(
            heat_q_probe.get_left() + 0.08 * LEFT,
            heat_q_probe.get_right() + 0.08 * RIGHT,
            stroke_color=RED,
            stroke_width=6,
        )
        self.play(ShowCreation(heat_q_strike), run_time=1)  # ⏱️ t = 3:29.50
        self.wait(2)  # ⏱️ t = 3:30.50
        self.play(FadeOut(VGroup(heat_q_probe, heat_q_strike)), run_time=1)  # ⏱️ t = 3:32.50




        mech_txt = TexText(r"$\Rightarrow$ Energy transferred by mechanical motion", font_size=34, color=WHITE)
        mech_txt.next_to(piston_scene, DOWN, buff=1)
        work_txt = TexText("Work $W$", font_size=48, color=PURPLE).set_color(PURPLE)
        work_txt.next_to(mech_txt, UP, buff=0.2)
        self.wait(4.5)  # ⏱️ t = 3:33.50
        self.play(FadeIn(mech_txt, shift=0.06 * DOWN), run_time=1.5)  # ⏱️ t = 3:38.00
        self.wait(0.5)  # ⏱️ t = 3:39.50
        self.play(DrawBorderThenFill(work_txt), run_time=1.5)  # ⏱️ t = 3:40.00
        self.wait(4.5)  # ⏱️ t = 3:41.50

        ##continue from here

        w_to_u_arrow = Arrow(
            work_txt.get_right() + 0.12 * RIGHT,
            work_txt.get_right() + 1.7 * RIGHT,
            buff=0.0,
            stroke_width=5,
            color=WHITE,
        )
        w_to_u_txt = TexText("Internal Energy $U$", font_size=40, color=WHITE)
        w_to_u_txt.next_to(w_to_u_arrow, RIGHT, buff=0.18)
        self.play(GrowArrow(w_to_u_arrow), FadeIn(w_to_u_txt, shift=0.05 * LEFT), run_time=1.5)  # ⏱️ t = 3:46.00
        self.wait(3)  # ⏱️ t = 3:47.50

        keep_work = VGroup(work_txt)
        fade_all_work = [
            m for m in self.mobjects
            if (m is not self.camera.frame and m not in keep_work.submobjects and m not in keep_work)
        ]
        self.play(*[FadeOut(m) for m in fade_all_work], run_time=1.5)  # ⏱️ t = 3:50.50

        self.play(
            work_txt.animate.scale(1.5).move_to(np.array([-3.4, 1.5, 0.0])),
            run_time=1.5,
        )  # ⏱️ t = 3:52.00

        ben_txt = TexText(
            r"Benjamin Thompson (18$^{\mathrm{th}}$ century):",
            font_size=34,
            color=WHITE,
        )
        ben_txt.next_to(work_txt, DOWN, buff=0.4).align_to(work_txt, LEFT)
        ben_txt_2 = TexText(
            r"Drilling (rotational work) can boil water",
            font_size=34,
            color=WHITE,
        )
        ben_txt_2.next_to(ben_txt, DOWN, buff=0.15).align_to(ben_txt, LEFT)
        elec_txt = TexText("Electrical Work", font_size=36, color=WHITE)
        elec_txt.next_to(ben_txt_2, DOWN, buff=0.4).align_to(ben_txt, LEFT)
        mag_txt = TexText("Magnetic Work", font_size=36, color=WHITE)
        mag_txt.next_to(elec_txt, DOWN, buff=0.4).align_to(ben_txt, LEFT)
        self.wait(2.5)  # ⏱️ t = 3:53.50
        self.play(FadeIn(ben_txt, shift=0.06 * DOWN), run_time=1.5)  # ⏱️ t = 3:56.00
        self.play(FadeIn(ben_txt_2, shift=0.06 * DOWN), run_time=1.5)  # ⏱️ t = 3:57.50

        self.wait(11.5)  # ⏱️ t = 3:59.00
        self.play(FadeIn(elec_txt, shift=0.06 * DOWN), run_time=1.5)  # ⏱️ t = 4:10.50
        self.play(FadeIn(mag_txt, shift=0.06 * DOWN), run_time=1.5)  # ⏱️ t = 4:12.00
        self.wait(1.5)  # ⏱️ t = 4:13.50
        self.play(FadeOut(VGroup(work_txt, ben_txt,ben_txt_2, elec_txt, mag_txt)), run_time=1.5)  # ⏱️ t = 4:15.00









        # gas_y = gas_fill.copy().set_fill(YELLOW, opacity=0.6)
        # self.play(Transform(gas_fill, gas_y), run_time=0.5)
        # self.play(Transform(gas_fill, gas_fill_hot.copy()), run_time=0.5)
        # self.play(HazeAround(gas_T), run_time=1.0)
        # self.wait(0.7)

        # # Reverse compression.
        # self.play(
        #     Transform(gas_fill, Polygon(
        #         np.array([piston_cx - half_w, piston_bottom, 0.0]),
        #         np.array([piston_cx + half_w, piston_bottom, 0.0]),
        #         np.array([piston_cx + half_w, gas_top_y0, 0.0]),
        #         np.array([piston_cx - half_w, gas_top_y0, 0.0]),
        #         stroke_width=0,
        #         fill_color=vibrant_blue,
        #         fill_opacity=0.45,
        #     )),
        #     Transform(piston_head, piston_head.copy().shift(press_down * UP)),
        #     Transform(piston_rod, piston_rod.copy().shift(press_down * UP)),
        #     Transform(gas_T, Tex(r"T", font_size=82, color=WHITE).move_to(np.array([piston_cx, 0.5 * (piston_bottom + gas_top_y0), 0.0]))),
        #     run_time=2.0,
        #     rate_func=smooth,
        # )

        # # Heat from contact block.
        # hot_rect = Rectangle(width=1.5, height=1.5, stroke_color=WHITE, stroke_width=3, fill_color=vibrant_red, fill_opacity=0.9).set_z_index(2)
        # hot_rect.next_to(piston_scene, DOWN, buff=0.7)
        # hot_T = Tex(r"T", font_size=122, color=WHITE).move_to(hot_rect.get_center()).set_z_index(12)
        # hot_grp = VGroup(hot_rect, hot_T)
        # self.play(FadeIn(hot_grp),FadeOut(mech_txt),FadeOut(work_txt), run_time=0.8)

        # self.play(hot_grp.animate.next_to(bottom_wall, DOWN, buff=0.03), run_time=1.0)
        # heat_q_txt = TexText("Heat $Q$", font_size=44, color=vibrant_red).next_to(hot_grp, RIGHT, buff=0.35).set_color(vibrant_red)
        # self.play(FadeIn(heat_q_txt, shift=0.05 * LEFT), run_time=0.7)

        # gas_eq = gas_fill.copy().set_fill(eq_color, opacity=0.48)
        # hot_eq = hot_rect.copy().set_fill(eq_color, opacity=0.9)
        # gas_T_eq = Tex(r"T", font_size=102, color=WHITE).move_to(gas_T.get_center()).set_z_index(2)
        # hot_T_eq = Tex(r"T", font_size=102, color=WHITE).move_to(hot_T.get_center()).set_z_index(12)
        # self.play(
        #     Transform(gas_fill, gas_eq),
        #     Transform(hot_rect, hot_eq),
        #     Transform(gas_T, gas_T_eq),
        #     Transform(hot_T, hot_T_eq),
        #     run_time=2.0,
        #     rate_func=linear,
        # )
        # self.play(hot_grp.animate.shift(1.2 * DOWN), run_time=0.8)
        # self.play(FadeOut(hot_grp), run_time=0.5)

        # work_w_txt = TexText("Work $W$", font_size=44, color=PURPLE).next_to(right_wall, RIGHT, buff=0.6).set_color(PURPLE)
        # self.play(FadeIn(work_w_txt, shift=0.05 * LEFT), run_time=0.7)

        # f_arrow2 = Arrow(piston_head.get_right() + 0.55 * UP, piston_head.get_right() + 0.05 * DOWN, buff=0.0, stroke_width=5, color=WHITE)
        # f_lbl2 = Tex(r"\vec{F}", font_size=44, color=WHITE).next_to(f_arrow2, RIGHT, buff=0.12)
        # self.play(GrowArrow(f_arrow2), FadeIn(f_lbl2), run_time=0.6)

        # gas_fill_hot2 = Polygon(
        #     np.array([piston_cx - half_w, piston_bottom, 0.0]),
        #     np.array([piston_cx + half_w, piston_bottom, 0.0]),
        #     np.array([piston_cx + half_w, gas_top_y1, 0.0]),
        #     np.array([piston_cx - half_w, gas_top_y1, 0.0]),
        #     stroke_width=0,
        #     fill_color=vibrant_red,
        #     fill_opacity=0.52,
        # )
        # piston_head_dn2 = piston_head.copy().shift(press_down * DOWN)
        # piston_rod_dn2 = piston_rod.copy().shift(press_down * DOWN)
        # gas_T_big2 = gas_T.copy().scale(1.25).move_to(np.array([piston_cx, 0.5 * (piston_bottom + gas_top_y1), 0.0]))
        # self.play(
        #     Transform(gas_fill, gas_fill_hot2),
        #     Transform(piston_head, piston_head_dn2),
        #     Transform(piston_rod, piston_rod_dn2),
        #     Transform(gas_T, gas_T_big2),
        #     run_time=2.0,
        #     rate_func=smooth,
        # )
        # self.play(FadeOut(f_arrow2), FadeOut(f_lbl2), run_time=0.2)
        # self.wait(1.0)

        # # Keep Heat Q and Work W only.
        # keep = VGroup(heat_q_txt, work_w_txt)
        # fade_all = [m for m in self.mobjects if (m is not self.camera.frame and m not in keep.submobjects and m not in keep)]
        # self.play(*[FadeOut(m) for m in fade_all], run_time=1.2)

        heat_q_txt = TexText("Heat $Q$", font_size=66, color=vibrant_red).set_color(vibrant_red)
        work_w_txt = TexText("Work $W$", font_size=66, color=PURPLE).set_color(PURPLE)
        heat_q_txt.move_to(np.array([-3.4, 1.5, 0.0]))
        work_w_txt.move_to(np.array([3.4, 1.5, 0.0]))
        # self.play( run_time=1.5)
        box_hq = SurroundingRectangle(heat_q_txt, buff=0.18, color=WHITE, stroke_width=3)
        box_ww = SurroundingRectangle(work_w_txt, buff=0.18, color=WHITE, stroke_width=3)
        self.play(DrawBorderThenFill(heat_q_txt), DrawBorderThenFill(work_w_txt),ShowCreation(box_hq), ShowCreation(box_ww), run_time=1.5)  # ⏱️ t = 4:16.50

        u_txt = TexText("Internal Energy $U$", font_size=58, color=WHITE).move_to(np.array([0.0, -1.5, 0.0]))
        box_u = SurroundingRectangle(u_txt, buff=0.16, color=WHITE, stroke_width=3)
        # self.wait(0.5)
        self.play(DrawBorderThenFill(u_txt), ShowCreation(box_u), run_time=1.5)  # ⏱️ t = 4:18.00

        u_def = TexText(r"$\Rightarrow$ Total energy stored in the system.", font_size=34, color=WHITE)
        u_def.next_to(u_txt, DOWN, buff=0.5)
        # self.play(FadeIn(u_def, shift=0.06 * DOWN), run_time=0.9)

        ar_l = Arrow(heat_q_txt.get_bottom() + 0.2 * DOWN, u_txt.get_top() + 1 * LEFT+ 0.2 * UP, buff=0.05, stroke_width=5, color=WHITE)
        ar_r = Arrow(work_w_txt.get_bottom() + 0.2 * DOWN, u_txt.get_top() + 1 * RIGHT+ 0.2 * UP, buff=0.05, stroke_width=5, color=WHITE)
        ch_l = TexText("Changes", font_size=40, color=WHITE).next_to(ar_l, LEFT, buff=0.12).shift(0.7*RIGHT)
        ch_r = TexText("Changes", font_size=40, color=WHITE).next_to(ar_r, RIGHT, buff=0.12).shift(0.7*LEFT)
        self.play(GrowArrow(ar_l), GrowArrow(ar_r), FadeIn(ch_l), FadeIn(ch_r), run_time=1)  # ⏱️ t = 4:19.50
        self.wait(1.5)  # ⏱️ t = 4:20.50

        self.play(FadeOut(VGroup(box_hq, box_ww, box_u, ar_l, ar_r, ch_l, ch_r)), run_time=1)  # ⏱️ t = 4:22.00

        u_change = TexText(r"Change in Internal Energy $\Delta U$", font_size=52, color=WHITE)
        u_change.move_to(np.array([-2.45, -0.2, 0.0]))
        self.play(Transform(u_txt, u_change), run_time=1.5)  # ⏱️ t = 4:23.00
        self.wait(1)  # ⏱️ t = 4:24.50
        eq_sym = Tex(r"=", font_size=64, color=WHITE).next_to(u_txt, RIGHT, buff=0.3)
        plus_sym = Tex(r"+", font_size=60, color=WHITE)
        self.play(FadeIn(eq_sym), run_time=0.5)  # ⏱️ t = 4:25.50

        heat_q_target = TexText("Heat $Q$", font_size=52, color=vibrant_red).set_color(vibrant_red)
        heat_q_target.next_to(eq_sym, RIGHT, buff=0.35)
        plus_sym.next_to(heat_q_target, RIGHT, buff=0.35)
        work_w_target = TexText("Work $W$", font_size=52, color=PURPLE).set_color(PURPLE)
        work_w_target.next_to(plus_sym, RIGHT, buff=0.35)

        self.play(Transform(heat_q_txt, heat_q_target), run_time=1)  # ⏱️ t = 4:26.00
        self.wait(0.5)  # ⏱️ t = 4:27.00
        self.play(FadeIn(plus_sym), run_time=0.5)  # ⏱️ t = 4:27.50
        self.play(Transform(work_w_txt, work_w_target), run_time=1)  # ⏱️ t = 4:28.00
        self.wait(3.5)  # ⏱️ t = 4:29.00



        law_title = TexText("The First Law of Thermodynamics", font_size=72, color=WHITE).set_color_by_gradient(ORANGE, BLUE)
        law_title.next_to(u_txt, DOWN, buff=1).align_to(u_txt, LEFT).shift(1*RIGHT)

        cons_text = TexText("Law of energy conservation", font_size=42, color=WHITE)
        cons_text.next_to(law_title, DOWN, buff=0.2)
        self.play(DrawBorderThenFill(cons_text), run_time=1.5)  # ⏱️ t = 4:32.50
        self.wait(4)  # ⏱️ t = 4:34.00

        self.play(DrawBorderThenFill(law_title), run_time=1.5)  # ⏱️ t = 4:38.00
        self.wait(2.5)  # ⏱️ t = 4:39.50

        ##CONTINUE FROM HERE

        top_eq_group = VGroup(u_txt, eq_sym, heat_q_txt, plus_sym, work_w_txt)
        law_pos_0 = law_title.get_center().copy()
        cons_pos_0 = cons_text.get_center().copy()
        self.play(
            top_eq_group.animate.shift(2.75 * UP),
            law_title.animate.shift(0.45 * DOWN),
            cons_text.animate.shift(0.45 * DOWN),
            run_time=1.5,
        )  # ⏱️ t = 4:42.00

        # Build alternate form from exact copies of the existing equation mobjects
        alt_u = u_txt.copy()
        alt_eq_sym = eq_sym.copy()
        alt_heat = heat_q_txt.copy()
        alt_minus = Tex(r"-", font_size=60, color=WHITE)
        alt_work = work_w_txt.copy()
        alt_eq_sym.next_to(alt_u, RIGHT, buff=0.3)
        alt_heat.next_to(alt_eq_sym, RIGHT, buff=0.35)
        alt_minus.next_to(alt_heat, RIGHT, buff=0.35)
        alt_work.next_to(alt_minus, RIGHT, buff=0.35)
        alt_eq = VGroup(alt_u, alt_eq_sym, alt_heat, alt_minus, alt_work)
        alt_eq.move_to(np.array([0.3, 0.0, 0.0]))
        also_written = TexText("Also written as:", font_size=44, color=WHITE)
        also_written.next_to(alt_eq, UP, buff=0.2).align_to(alt_eq,LEFT)

        self.play(FadeIn(VGroup(also_written, alt_eq)), run_time=1.5)  # ⏱️ t = 4:43.50
        self.wait(1)  # ⏱️ t = 4:45.00
        alt_work_box = SurroundingRectangle(alt_work, buff=0.08, color=PURPLE, stroke_width=3)
        alt_work_txt = TexText(r"Work done by the system \\ on surroundings", font_size=30, color=WHITE)
        alt_work_txt.next_to(alt_work_box, DOWN, buff=0.15)
        self.play(ShowCreation(alt_work_box), FadeIn(alt_work_txt), run_time=1.5)  # ⏱️ t = 4:46.00
        self.wait(4.5)  # ⏱️ t = 4:47.50
        top_work_box = SurroundingRectangle(work_w_txt, buff=0.08, color=PURPLE, stroke_width=3)
        top_work_txt = TexText(r"Work done on the system\\ by surroundings", font_size=30, color=WHITE)
        top_work_txt.next_to(top_work_box, DOWN, buff=0.15)
        self.play(ShowCreation(top_work_box), FadeIn(top_work_txt, shift=0.06 * DOWN), run_time=1.5)  # ⏱️ t = 4:52.00
        self.wait(8.5)  # ⏱️ t = 4:53.50
        self.play(FadeOut(VGroup(alt_eq, also_written, alt_work_box, alt_work_txt)), run_time=1.5)  # ⏱️ t = 5:02.00
        self.play(top_eq_group.animate.shift(1.2 * DOWN), top_work_box.animate.shift(1.2 * DOWN), top_work_txt.animate.shift(1.2 * DOWN), run_time=1.5)  # ⏱️ t = 5:03.50

        heat_box_top = SurroundingRectangle(heat_q_txt, buff=0.1, color=vibrant_red, stroke_width=3)
        heat_def_top = TexText(r"Energy transferred due to \\ temperature differences", font_size=30, color=WHITE)
        heat_def_top.next_to(heat_box_top, UP, buff=0.2)
        self.play(ShowCreation(heat_box_top), FadeIn(heat_def_top, shift=0.06 * DOWN), run_time=1.5)  # ⏱️ t = 5:05.00

        q_u1 = TexText(r"Are there other ways of changing $U$?", font_size=40, color=WHITE)
        q_u1.next_to(top_work_txt, DOWN, buff=0.45).align_to(u_txt, LEFT)
        q_u2 = TexText(r"$\Rightarrow$Yes, but only if matter leaves the system", font_size=38, color=WHITE)
        q_u2.next_to(q_u1, DOWN, buff=0.2).align_to(q_u1, LEFT)
        self.wait(0.5)  # ⏱️ t = 5:06.50
        self.play(FadeIn(q_u1, shift=0.08 * DOWN), run_time=1.5)  # ⏱️ t = 5:07.00
        self.wait(3.5)  # ⏱️ t = 5:08.50
        self.play(FadeIn(q_u2, shift=0.08 * DOWN), run_time=1.5)  # ⏱️ t = 5:12.00
        self.wait(8.5)  # ⏱️ t = 5:13.50
        self.play(FadeOut(VGroup(q_u1, q_u2)), run_time=1.5)  # ⏱️ t = 5:22.00
        self.wait(2)  # ⏱️ t = 5:23.50
        closed_txt = TexText("For closed systems:", font_size=44, color=WHITE)
        closed_txt.next_to(top_eq_group, UP, buff=0.28).align_to(u_txt, LEFT)
        self.play(FadeIn(closed_txt, shift=0.06 * DOWN), run_time=1.5)  # ⏱️ t = 5:25.50
        self.play(
            closed_txt.animate.shift(0.75 * DOWN),
            top_eq_group.animate.shift(0.75 * DOWN),
            heat_box_top.animate.shift(0.75 * DOWN),
            heat_def_top.animate.shift(0.75 * DOWN),
            top_work_box.animate.shift(0.75 * DOWN),
            top_work_txt.animate.shift(0.75 * DOWN),
            law_title.animate.move_to(law_pos_0),
            cons_text.animate.move_to(cons_pos_0),
            run_time=1.5,
        )  # ⏱️ t = 5:27.00
        self.wait(7.5)  # ⏱️ t = 5:28.50
        self.play(HazeAround(heat_q_txt))  # ⏱️ t = 5:36.00
        self.play(HazeAround(work_w_txt))  # ⏱️ t = 5:37.00
        mobs = [m for m in self.mobjects if m is not self.camera.frame]
        self.wait(2)  # ⏱️ t = 5:38.00
        if mobs:
            self.play(FadeOut(Group(*mobs)), run_time=2)  # ⏱️ t = 5:40.00

        # surround1 = SurroundingRectangle(heat_q_txt,buff=0.1,color=vibrant_red)
        # surround2 = SurroundingRectangle(work_w_txt,buff=0.1,color=PURPLE)

        # heat_def2 = TexText(r"Energy transferred due to \\ temperature differences", font_size=28, color=WHITE)
        # work_def2 = TexText(r"Energy transferred due to \\ forces and motion", font_size=28, color=WHITE)
        # heat_def2.next_to(heat_q_txt, UP, buff=0.2).shift(0.3*LEFT)
        # work_def2.next_to(work_w_txt, UP, buff=0.3).shift(0.2*RIGHT)
        # self.play(FadeIn(heat_def2, shift=0.06 * DOWN),ShowCreation(surround1), run_time=1.5)
        # self.wait(0.8)
        # self.play(FadeIn(work_def2, shift=0.06 * DOWN),ShowCreation(surround2), run_time=1.5)
        # self.wait(2.5)

        # mobs = [m for m in self.mobjects if m is not self.camera.frame]
        # if mobs:
        #     self.play(FadeOut(Group(*mobs)), run_time=1.5)



class FirstLaw3(Scene):
    def construct(self):
        vibrant_red = "#E63946"
        vibrant_blue = BLUE
        eq_color = "#766A9F"
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Thermodynamics/L3_firstlaw/audio/firstlaw3.mp3')

        # Left-side summary heading.
        summary_title = TexText("Summary", font_size=60, color=WHITE)
        summary_title.move_to(np.array([-2.5, 3.0, 0.0]))
        summary_ul = Underline(summary_title, buff=0.08)
        self.play(FadeIn(summary_title, shift=0.08 * DOWN), ShowCreation(summary_ul), run_time=1.5)  # ⏱️ t = 0:00.00

        # Right-side piston scene (same style as FirstLaw2).
        piston_cx = 4.75
        piston_bottom = -1.8
        piston_top = 1.8
        half_w = 1.45
        gas_top_y0 = 0.6

        left_wall = Line([piston_cx - half_w, piston_bottom, 0], [piston_cx - half_w, piston_top, 0], stroke_width=6, color=WHITE)
        right_wall = Line([piston_cx + half_w, piston_bottom, 0], [piston_cx + half_w, piston_top, 0], stroke_width=6, color=WHITE)
        bottom_wall = Line([piston_cx - half_w, piston_bottom, 0], [piston_cx + half_w, piston_bottom, 0], stroke_width=6, color=WHITE)
        piston_head = Rectangle(width=2 * half_w, height=0.3, stroke_width=0, fill_color=GREY_C, fill_opacity=1.0)
        piston_head.move_to(np.array([piston_cx, gas_top_y0 + 0.15, 0.0]))
        piston_rod = Rectangle(width=0.24, height=0.95, stroke_width=0, fill_color=GREY_C, fill_opacity=1.0).next_to(piston_head, UP, buff=0.0)
        gas_fill = Polygon(
            np.array([piston_cx - half_w, piston_bottom, 0.0]),
            np.array([piston_cx + half_w, piston_bottom, 0.0]),
            np.array([piston_cx + half_w, gas_top_y0, 0.0]),
            np.array([piston_cx - half_w, gas_top_y0, 0.0]),
            stroke_width=0,
            fill_color=vibrant_blue,
            fill_opacity=0.45,
        )
        gas_T = Tex(r"T", font_size=82, color=WHITE).move_to(np.array([piston_cx, 0.5 * (piston_bottom + gas_top_y0), 0.0])).set_z_index(3)
        piston_scene = VGroup(left_wall, right_wall, bottom_wall, gas_fill, piston_head, piston_rod, gas_T)
        self.wait(1)  # ⏱️ t = 0:01.50
        self.play(FadeIn(piston_scene), run_time=1.5)  # ⏱️ t = 0:02.50

        # Heat-Q contact process (same logic as near end of FirstLaw2).
        hot_rect = Rectangle(width=1.5, height=1.5, stroke_color=WHITE, stroke_width=3, fill_color=vibrant_red, fill_opacity=0.9).set_z_index(2)
        hot_rect.next_to(piston_scene, DOWN, buff=0.7)
        hot_T = Tex(r"T", font_size=122, color=WHITE).move_to(hot_rect.get_center()).set_z_index(12)
        hot_grp = VGroup(hot_rect, hot_T)
        self.play(FadeIn(hot_grp), run_time=1)  # ⏱️ t = 0:04.00

        self.play(hot_grp.animate.next_to(bottom_wall, DOWN, buff=0.03), run_time=1.0)  # ⏱️ t = 0:05.00
        heat_q_tag = TexText("Heat $Q$", font_size=40, color=vibrant_red).next_to(hot_grp, RIGHT, buff=0.4).set_color(vibrant_red)
        heat_q_arrow = Vector(0.7 * UP, color=vibrant_red, stroke_width=5).next_to(heat_q_tag, LEFT, buff=0.12).set_color(vibrant_red)
        self.add(heat_q_tag,heat_q_arrow)

        gas_eq = gas_fill.copy().set_fill(eq_color, opacity=0.48)
        hot_eq = hot_rect.copy().set_fill(eq_color, opacity=0.9)
        gas_T_eq = Tex(r"T", font_size=102, color=WHITE).move_to(gas_T.get_center()).set_z_index(3)
        hot_T_eq = Tex(r"T", font_size=102, color=WHITE).move_to(hot_T.get_center()).set_z_index(12)
        self.play(
            Transform(gas_fill, gas_eq),
            Transform(hot_rect, hot_eq),
            Transform(gas_T, gas_T_eq),
            Transform(hot_T, hot_T_eq),
            run_time=3.0,
            rate_func=linear,
        )  # ⏱️ t = 0:06.00
        self.remove(heat_q_tag, heat_q_arrow)

        p1 = TexText(r"1. Heat $Q$: Energy transferred due to temperature differences", font_size=36, color=WHITE)
        p1.next_to(summary_ul, DOWN, buff=0.4).align_to(summary_title, LEFT).shift(LEFT*3)
        p1[2:7].set_color(vibrant_red)
        self.play(FadeIn(p1, shift=0.08 * DOWN), run_time=1.5)  # ⏱️ t = 0:09.00
        self.wait(4.5)  # ⏱️ t = 0:10.50
        self.play(hot_grp.animate.shift(1.2 * DOWN), run_time=1)  # ⏱️ t = 0:15.00
        self.play(FadeOut(hot_grp), run_time=0.5)  # ⏱️ t = 0:16.00
        p1_5 = TexText(r"2. Thermodynamic systems have Internal Energy $U$", font_size=36, color=WHITE)
        p1_5.next_to(p1, DOWN, buff=0.4).align_to(p1, LEFT)
        p1_5[2:15].set_color_by_gradient(ORANGE,BLUE)
        self.wait(1.5)  # ⏱️ t = 0:16.50
        self.play(FadeIn(p1_5, shift=0.08 * DOWN), run_time=1.5)  # ⏱️ t = 0:18.00
        self.wait(5)  # ⏱️ t = 0:19.50
        self.play(FlashAround(gas_T))  # ⏱️ t = 0:24.50
        # Work compression part.
        work_lbl = TexText(r"Work $W$", font_size=40, color=PURPLE).next_to(piston_head, UP, buff=1).shift(0.75*RIGHT).set_color(PURPLE)
        down_arrow = Tex(r"\downarrow", font_size=56, color=WHITE).next_to(piston_head, UP, buff=0.24).shift(0.75*RIGHT)
        self.wait(3.5)  # ⏱️ t = 0:25.50
        self.play(FadeIn(work_lbl), FadeIn(down_arrow), run_time=0.5)  # ⏱️ t = 0:29.00

        press_down = 0.55
        gas_top_y1 = gas_top_y0 - press_down
        gas_fill_hot = Polygon(
            np.array([piston_cx - half_w, piston_bottom, 0.0]),
            np.array([piston_cx + half_w, piston_bottom, 0.0]),
            np.array([piston_cx + half_w, gas_top_y1, 0.0]),
            np.array([piston_cx - half_w, gas_top_y1, 0.0]),
            stroke_width=0,
            fill_color=vibrant_red,
            fill_opacity=0.52,
        )
        piston_head_dn = piston_head.copy().shift(press_down * DOWN)
        piston_rod_dn = piston_rod.copy().shift(press_down * DOWN)
        gas_T_big = gas_T.copy().scale(1.25).move_to(np.array([piston_cx, 0.5 * (piston_bottom + gas_top_y1), 0.0]))
        self.play(
            Transform(gas_fill, gas_fill_hot),
            Transform(piston_head, piston_head_dn),
            Transform(piston_rod, piston_rod_dn),
            Transform(gas_T, gas_T_big),
            run_time=3.0,
            rate_func=smooth,
        )  # ⏱️ t = 0:29.50
        self.play(FadeOut(work_lbl), FadeOut(down_arrow), run_time=0.5)  # ⏱️ t = 0:32.50
        self.wait(1)  # ⏱️ t = 0:33.00
        p2 = TexText(r"3. Work $W$: Energy transferred due to forces and motion", font_size=36, color=WHITE)
        p2.next_to(p1_5, DOWN, buff=0.4).align_to(p1, LEFT)
        p2[2:7].set_color(PURPLE)
        self.play(FadeIn(p2, shift=0.08 * DOWN), run_time=1.5)  # ⏱️ t = 0:34.00

        internal_u = TexText(r"Internal energy $U$", font_size=38, color=WHITE).move_to(gas_fill.get_center())
        # self.play(FadeIn(internal_u, shift=0.06 * DOWN), run_time=0.8)
        self.wait(5.5)  # ⏱️ t = 0:35.50

        p3 = TexText(
            r"4. First Law of Thermodynamics:",
            font_size=36,
            color=WHITE,
        )
        p3.next_to(p2, DOWN, buff=0.4).align_to(p2, LEFT)
        p3[12:26].set_color_by_gradient(ORANGE,BLUE)

        p3_2 = TexText(
            r"Change in internal energy $\Delta U = $ Heat $Q$ + Work $W$",
            font_size=36,
            color=WHITE,
        ).next_to(p3,DOWN,buff=0.1).shift(1.75*RIGHT)
        p3_2[25:30].set_color(vibrant_red)
        p3_2[31:36].set_color(PURPLE)
        self.play(FadeIn(p3),FadeIn(p3_2), run_time=1.5)  # ⏱️ t = 0:41.00
        self.wait(8.5)  # ⏱️ t = 0:42.00
        self.play(FlashAround(p3_2[22:36]),run_time=1.5)  # ⏱️ t = 0:51.00
        self.wait(22.5)  # ⏱️ t = 0:52.50
        why_q = TexText(r"But why does heat flow \\ from hot to cold?", font_size=44, color=WHITE)
        why_q.next_to(p3_2, DOWN, buff=0.55)
        why_q[10:14].set_color(vibrant_red)
        self.play(DrawBorderThenFill(why_q), run_time=1.5)  # ⏱️ t = 1:15.00
        self.wait(8.5)  # ⏱️ t = 1:16.50

        next_title = TexText(r"Next Lecture", font_size=50, color=WHITE)
        next_title.next_to(why_q, DOWN, buff=0.55)
        next_ul = Underline(next_title, buff=0.07)
        self.play(FadeIn(next_title, shift=0.08 * DOWN), ShowCreation(next_ul), run_time=1.5)  # ⏱️ t = 1:25.00
        self.wait(0.5)  # ⏱️ t = 1:26.50

        next_topic = TexText(r"The Second Law of Thermodynamics", font_size=40, color=WHITE)
        next_topic.next_to(next_ul, DOWN, buff=0.2)
        next_topic[14:28].set_color_by_gradient(ORANGE,BLUE)
        self.play(DrawBorderThenFill(next_topic), run_time=1.5)  # ⏱️ t = 1:27.00
        self.wait(3)  # ⏱️ t = 1:28.50

        mobs = [m for m in self.mobjects if m is not self.camera.frame]
        if mobs:
            self.play(FadeOut(Group(*mobs)), run_time=1.5)  # ⏱️ t = 1:31.50




