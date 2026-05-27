from manimlib import *
from gtts import gTTS
from contextlib import contextmanager
from pydub import AudioSegment
import numpy as np
from matplotlib import cm
import matplotlib.pyplot as plt

class DecipherPhysicsLogo(Scene):
    def construct(self):
        # Set white background
        background = Rectangle(height=8, width=15, fill_color=WHITE, fill_opacity=1)
        self.play(FadeIn(background))
        
        # Step 1: Draw black horizontal line with red dot tracer
        line_length = 6
        horizontal_line = Line(LEFT * line_length/2, RIGHT * line_length/2, color=BLUE_E, stroke_width=4)
        horizontal_line_half = Line(LEFT * line_length/4, RIGHT * 0, color=BLUE_E, stroke_width=4)
        
        # Create red dot tracer
        red_dot = Dot(fill_color=RED_D,stroke_color=RED_D, radius=0.08)
        red_dot.move_to(LEFT * line_length/2)
        
        # Add red dot and animate it following the line
        self.add(red_dot)
        
        # Create a path follower for the horizontal line
        def update_dot_position(mob, alpha):
            start_point = LEFT * line_length/2
            end_point = RIGHT * line_length/2
            current_point = start_point + alpha * (end_point - start_point)
            mob.move_to(current_point)
        
        self.play(
            ShowCreation(horizontal_line),
            UpdateFromAlphaFunc(red_dot, update_dot_position),
            run_time=0.25,rate_func=linear
        )
        
        # Fade out the red dot
        self.play(FadeOut(red_dot), run_time=0.1)
        
        # Create the arcs - first as hollow outlines only
        D1_outline = Arc(
            angle=PI,
            radius=line_length/4,
            stroke_color=BLUE_E,
            stroke_width=4,
            fill_opacity=0  # No fill initially
        ).shift(1.5*LEFT)

        D1_outline.reverse_points()
        
        D2_outline = Arc(
            angle=PI,
            radius=line_length/4,
            stroke_color=BLUE_E,
            stroke_width=4,
            fill_opacity=0  # No fill initially
        ).rotate(PI).shift(1.5*RIGHT+1.5*DOWN)
        
        # Create filled versions for later
        D1 = Arc(
            angle=PI,
            radius=line_length/4,
            stroke_color=BLUE_E,
            stroke_width=0,
            fill_color=BLUE_E,
            fill_opacity=1
        ).shift(1.5*LEFT)

        D1.reverse_points()
        
        D2 = D1.copy()
        D2.reverse_points()
        D2.rotate(PI).shift(3*RIGHT+1.5*DOWN)
        
        # Create new red dot for arc tracing
        red_dot = Dot(fill_color=RED_E,stroke_color=RED_E, radius=0.08)
        
        # Position red dot at start of D1 arc (leftmost point)
        start_point_d1 = D1_outline.get_start()
        red_dot.move_to(start_point_d1)
        
        self.add(red_dot)
        
        # Create path follower for D1 arc
        def update_dot_d1(mob, alpha):
            # Get the exact subpath that ShowCreation draws at this alpha
            partial_arc = D1_outline.pointwise_become_partial(D1_outline.copy(), 0, alpha)
            if partial_arc.get_num_points() > 0:
                last_point = partial_arc.get_points()[-1]
                mob.move_to(last_point)
        
        # Draw D1 outline with red dot following
        self.play(
            ShowCreation(D1_outline),
            UpdateFromAlphaFunc(red_dot, update_dot_d1),
            run_time=0.25,rate_func=linear
        )
        
        # Move red dot to start of D2 arc and draw D2 outline
        start_point_d2 = D2_outline.get_start()
        
        # Create path follower for D2 arc
        def update_dot_d2(mob, alpha):
            partial_arc = D2_outline.pointwise_become_partial(D2_outline.copy(), 0, alpha)
            if partial_arc.get_num_points() > 0:
                last_point = partial_arc.get_points()[-1]
                mob.move_to(last_point)
        
        self.play(
            ShowCreation(D2_outline),
            UpdateFromAlphaFunc(red_dot, update_dot_d2, rate_func=linear),Transform(D1_outline, D1),
            run_time=0.25,rate_func=linear
        )
        
        # Fade out red dot and fill the arcs
        
        # Replace outlines with filled versions
        self.play(
            Transform(D2_outline, D2),
            run_time=0.25,rate_func=linear
        )

        self.play(FadeOut(red_dot), run_time=0.1)

        
        # Update references for later use
        D1 = D1_outline
        D2 = D2_outline
        
        # Create hollow outlines of P1 and P2
        P1_outline = Arc(
            angle=PI,
            radius=line_length/8,
            stroke_width=4,
            stroke_color=BLUE_C,
            fill_opacity=0
        ).shift(2.25 * LEFT)
        P1_outline.reverse_points()

        P2_outline = P1_outline.copy()
        P2_outline.reverse_points()
        P2_outline.shift(4.5 * RIGHT).rotate(PI).shift(0.75 * DOWN)

        # Create filled versions
        P1 = Arc(
            angle=PI,
            radius=line_length/8,
            stroke_color=BLUE_C,
            stroke_width=4,
            fill_color=BLUE_C,
            fill_opacity=1
        ).shift(2.25 * LEFT)
        P1.reverse_points()

        P2 = P1.copy()
        P2.shift(4.5 * RIGHT).rotate(PI).shift(0.75 * DOWN)
        P2.reverse_points()

        # Add new red dot and position at start of P1
        red_dot = Dot(fill_color=RED_D, stroke_color=RED_D, radius=0.08)
        red_dot.move_to(P1_outline.get_start())
        self.add(red_dot)

        # Dot follows P1 outline
        def update_dot_p1(mob, alpha):
            partial_arc = P1_outline.pointwise_become_partial(P1_outline.copy(), 0, alpha)
            if partial_arc.get_num_points() > 0:
                mob.move_to(partial_arc.get_points()[-1])

        self.play(
            ShowCreation(P1_outline),
            UpdateFromAlphaFunc(red_dot, update_dot_p1),
            run_time=0.25,
            rate_func=linear
        )

        # Move red dot horizontally to P2 start
        self.play(
            red_dot.animate.move_to(P2_outline.get_start()),
            run_time=0.25
        )

        # Dot follows P2 outline
        def update_dot_p2(mob, alpha):
            partial_arc = P2_outline.pointwise_become_partial(P2_outline.copy(), 0, alpha)
            if partial_arc.get_num_points() > 0:
                mob.move_to(partial_arc.get_points()[-1])

        self.play(
            ShowCreation(P2_outline),
            UpdateFromAlphaFunc(red_dot, update_dot_p2),
            ReplacementTransform(P1_outline, P1),
            run_time=0.25,
            rate_func=linear
        )

        self.play(
            ReplacementTransform(P2_outline, P2),
            run_time=0.25,
            rate_func=linear
        )

        # Fade out the red dot
        self.play(FadeOut(red_dot), run_time=0.3)

        
        center_line_x = 0
        fold_point = [center_line_x, D2.get_center()[1], 0]
        fold_point_p2 = [center_line_x, P2.get_center()[1], 0]
        
        self.play(
            Rotate(D2, PI, axis=UP, about_point=fold_point),
            Rotate(P2, PI, axis=UP, about_point=fold_point_p2), 
            FadeOut(horizontal_line),
            # FadeIn(horizontal_line_half),
            run_time=0.5
        )
        
        d2_fold_axis = D2.get_top()
        p2_fold_axis = P2.get_top()
        
        self.play(
            Rotate(D2, PI, axis=RIGHT, about_point=d2_fold_axis),
            Rotate(P2, PI, axis=RIGHT, about_point=p2_fold_axis),
            run_time=0.5
        )
        
        self.remove(D2,P2)
        PD = Group(D1,P1)
        self.play(PD.animate.rotate(-PI/2),run_time=0.5)
        self.play(P1.animate.shift(2.75*RIGHT),D1.animate.shift(0.75*RIGHT),run_time=0.5)
        
        logo_text = TexText(r"DECIPHER PHYSICS",font_size=52).set_color(GREY_E).next_to(D1,DOWN).shift(1*DOWN+0.75*RIGHT)
        self.play(D1.animate.shift(RIGHT),P1.animate.shift(LEFT),FadeInByLetter(logo_text),run_time=0.5)
        self.wait(1)
        self.play(GlitchOut(D1, scene = self),GlitchOut(P1, scene = self),GlitchOut(logo_text, scene = self),FadeOut(background),run_time=0.25)
        self.wait(0.1)

