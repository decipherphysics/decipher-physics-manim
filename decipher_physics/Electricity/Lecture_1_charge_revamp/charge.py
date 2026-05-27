from manimlib import *
from gtts import gTTS
from contextlib import contextmanager
from pydub import AudioSegment
import numpy as np
from matplotlib import cm
import matplotlib.pyplot as plt
import random


class IntroScene(InteractiveScene):
    def construct(self):
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 04 s.mp3')


        best_view_text_1 = TexText("Recommended for best learning",font_size=72).shift(UP*3.4).set_color(GREY_B)
        best_view_text_2 = TexText("experience",font_size=72).next_to(best_view_text_1,DOWN).set_color(GREY_B)

        self.play(FadeInByLetter(best_view_text_1),FadeInByLetter(best_view_text_2))  # ⏱️ t = 0:00.00

        # Create Phone
        phone1 = Rectangle(width=1.3,height=1.95,stroke_color=GREY_C)
        phone2 = RoundedRectangle(width = 1.43,height = 2.47,stroke_color=GREY_C)
        phone3 = Line(start = (-0.13,0,0), end = (0.13,0,0),stroke_color=GREY_C).shift(1.105*UP)
        phone4 = Circle(radius=0.065,stroke_color=GREY_C).shift(1.105*DOWN)
        phone_1 = VGroup(phone1,phone2,phone3,phone4).scale(0.8)

        phone10 = Annulus(inner_radius = 1.5, outer_radius = 1.8, fill_opacity = 1, fill_color = GREY_C)
        phone11 = Line(start = (-1.2,1.2,0), end = (1.2,-1.2,0),stroke_width=30,stroke_color = GREY_C)
        phone_2 = VGroup(phone10,phone11).scale(0.8)
        arc1 = Arc(start_angle = -PI/8,angle = PI/4,stroke_color=GREY_C,stroke_width = 10)
        arc2 = Arc(start_angle = -PI/12,angle = PI/6,stroke_color=GREY_C,stroke_width = 10).shift(0.2*RIGHT)
        arc3 = Arc(start_angle = -9*PI/8,angle = PI/4,stroke_color=GREY_C,stroke_width = 10)
        arc4 = Arc(start_angle = -13*PI/12,angle = PI/6,stroke_color=GREY_C,stroke_width = 10).shift(0.2*LEFT)
        phone_3 = VGroup(arc1,arc2,arc3,arc4).scale(0.8)
        phone_text = TexText(r"Switch off",font_size=48,color=GREY_C).next_to(phone_2,DOWN).set_color(GREY_C)
        phone_text_2 = TexText(r"distractions",font_size=48,color=GREY_C).next_to(phone_text,DOWN).set_color(GREY_C)
        phone_1.shift(4.5*LEFT)
        phone_2.shift(4.5*LEFT)
        phone_3.shift(4.5*LEFT)
        phone_text.shift(4.5*LEFT)
        phone_text_2.shift(4.5*LEFT)
        self.play(DrawBorderThenFill(phone_1),DrawBorderThenFill(phone_2),DrawBorderThenFill(phone_3),FadeInByLetter(phone_text),FadeInByLetter(phone_text_2),run_time=1)  # ⏱️ t = 0:01.00

        # FullScreen
        fs1 = Rectangle(width=1.2,height=1.2,stroke_color=GREY_C, stroke_width=8,fill_opacity=1.0)
        fs2 = Rectangle(width=2.88,height=1.62,stroke_color=GREY_C, stroke_width=12).shift(UP*0.5+RIGHT*1)
        fs3 = Arrow(start = (0,0,0),end = (1.5,0.375,0),stroke_color = GREY_C,stroke_width=12).shift(0.7*RIGHT+0.5*UP)
        fs = VGroup(fs1,fs2,fs3).shift(0.7*LEFT+0.4*DOWN)
        FullScreen_text = TexText(r"View in full screen",font_size=48,color=GREY_C).next_to(fs,DOWN).set_color(GREY_C).shift(0.7*DOWN)
        self.play(DrawBorderThenFill(fs),FadeInByLetter(FullScreen_text),run_time=1)  # ⏱️ t = 0:02.00

        #Take Notes
        notes1 = Rectangle(width=2,height=2.6,stroke_color=GREY_C, stroke_width=12)
        notes2 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10).shift(UP*0.9)
        notes3 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10).shift(UP*0.6)
        notes4 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10).shift(UP*0.3)
        notes5 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10)
        notes6 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10).shift(DOWN*0.3)
        notes7 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10).shift(DOWN*0.6)
        notes8 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10).shift(DOWN*0.9)
        notes_1 = VGroup(notes1,notes2,notes3,notes4,notes5,notes6,notes7,notes8)
        notes9 = Rectangle(width=0.16,height=1,stroke_color=GREY_C, stroke_width=4)
        notes10 = Triangle(radius=0.1,start_angle = 3*PI/2,stroke_color=GREY_C, stroke_width=4,fill_opacity=1).shift(0.55*DOWN)
        notes_2 = VGroup(notes9,notes10)
        notes_2.shift(RIGHT*1.3).scale(1.5)
        notes_1.shift(RIGHT*5)
        notes_2.shift(RIGHT*5)
        notes_text_1 = TexText(r"Pause and",font_size=48,color=GREY_C).next_to(notes_1,DOWN).set_color(GREY_C)
        notes_text_2 = TexText(r"take notes",font_size=48,color=GREY_C).next_to(notes_text_1,DOWN).set_color(GREY_C)
        timestamp_text = TexText(r"Studying for exams? Check the pinned comment for timestamps showing what's essential for your exam board.",font_size=32,color=GREY_C).to_edge(DOWN,buff=0.3).set_color(GREY_C)
        self.play(DrawBorderThenFill(notes_1),DrawBorderThenFill(notes_2),FadeInByLetter(notes_text_1),FadeInByLetter(notes_text_2),run_time=1)  # ⏱️ t = 0:03.00
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 04 s.mp3')        
        # self.play(FadeInByLetter(timestamp_text))
        self.wait(2)  # ⏱️ t = 0:04.00
        self.play(UnDrawBorderThenFadeFill(best_view_text_1),UnDrawBorderThenFadeFill(best_view_text_2),UnDrawBorderThenFadeFill(phone_1),UnDrawBorderThenFadeFill(phone_2),UnDrawBorderThenFadeFill(phone_3),UnDrawBorderThenFadeFill(phone_text),UnDrawBorderThenFadeFill(phone_text_2),UnDrawBorderThenFadeFill(fs),UnDrawBorderThenFadeFill(FullScreen_text),UnDrawBorderThenFadeFill(notes_1),UnDrawBorderThenFadeFill(notes_2),UnDrawBorderThenFadeFill(notes_text_1),UnDrawBorderThenFadeFill(notes_text_2))  # ⏱️ t = 0:06.00
        # self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')        
        self.wait(1)  # ⏱️ t = 0:07.00


class WhatIsCharge(InteractiveScene):
    def construct(self):
        # New opening sequence for the charge introduction
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_1_charge_revamp/audio/scene1.mp3')

        # Central "Charge" text with gradient
        charge_title = TexText(r"Charge", font_size=80)
        charge_title.set_color_by_gradient(BLUE, RED)
        self.play(FadeInByLetter(charge_title))
        self.wait(4)
        
        
        # "It's the reason why atoms stick together to form molecules"
        # Create better-looking atoms with nucleus and electrons on LHS
        atom1_center = GlowDot(radius=0.2, color=RED, glow_factor=3.0).shift(5.5*LEFT + 0.5*UP)
        atom1_electrons = Group()
        for i in range(3):
            electron = GlowDot(radius=0.05, color=BLUE, glow_factor=2.0)
            electron.shift(5.5*LEFT + 0.5*UP + 0.4*np.array([np.cos(i*TAU/3), np.sin(i*TAU/3), 0]))
            atom1_electrons.add(electron)
        atom1 = Group(atom1_center, atom1_electrons)
        
        atom2_center = GlowDot(radius=0.18, color=BLUE, glow_factor=3.0).shift(3.5*LEFT + 0.5*UP)
        atom2_electrons = Group()
        for i in range(2):
            electron = GlowDot(radius=0.05, color=RED, glow_factor=2.0)
            electron.shift(3.5*LEFT + 0.5*UP + 0.35*np.array([np.cos(i*PI), np.sin(i*PI), 0]))
            atom2_electrons.add(electron)
        atom2 = Group(atom2_center, atom2_electrons)
        
        atoms_text = TexText(r"Molecule formation", font_size=32).shift(4.5*LEFT + 1*DOWN)
        
        self.play(charge_title.animate.scale(0.6).shift(3*UP))
        self.play(FadeIn(atom1), FadeIn(atom2), run_time=0.5)
        self.play(FadeInByLetter(atoms_text))
        
        # Animate atoms coming together quickly - move towards each other
        self.play(
            atom1.animate.shift(0.6*RIGHT),
            atom2.animate.shift(0.6*LEFT),
            run_time=0.5
        )
        self.wait(1)
        
        # "why lightning strikes" - smaller and faster
        lightning_main = Group()
        
        # Main lightning bolt - smaller vertically
        main_points = [
            [0, 1.5, 0], [0.2, 1, 0], [-0.1, 0.5, 0], [0.3, 0, 0], 
            [-0.2, -0.5, 0], [0.1, -1, 0], [0, -1.5, 0]
        ]
        main_bolt = VMobject()
        main_bolt.set_points_smoothly(main_points)
        main_bolt.set_stroke(YELLOW, width=6)
        
        # Add some branches
        branch1_points = [[0.1, 0.2, 0], [0.6, 0, 0], [0.8, -0.2, 0]]
        branch1 = VMobject()
        branch1.set_points_smoothly(branch1_points)
        branch1.set_stroke(YELLOW, width=3)
        
        branch2_points = [[-0.2, -0.3, 0], [-0.7, -0.6, 0], [-1.0, -0.8, 0]]
        branch2 = VMobject()
        branch2.set_points_smoothly(branch2_points)
        branch2.set_stroke(YELLOW, width=3)
        
        lightning_main.add(main_bolt, branch1, branch2)
        
        lightning_text = TexText(r"Lightning strikes", font_size=32).shift(2*DOWN)
        
        # Fast animation - everything in 1.5 seconds
        self.play(DrawBorderThenFill(main_bolt), DrawBorderThenFill(branch1), DrawBorderThenFill(branch2), FadeInByLetter(lightning_text), run_time=0.8)
        # Flash effect - apply to each element individually
        self.play(
            main_bolt.animate.set_stroke(width=10, color=WHITE),
            branch1.animate.set_stroke(width=6, color=WHITE),
            branch2.animate.set_stroke(width=6, color=WHITE),
            run_time=0.1
        )
        self.play(
            main_bolt.animate.set_stroke(width=6, color=YELLOW),
            branch1.animate.set_stroke(width=3, color=YELLOW),
            branch2.animate.set_stroke(width=3, color=YELLOW),
            run_time=0.1
        )
        self.wait(0.5)
        
        # "why your phone can charge wirelessly" - positioned on RHS and moved up
        phone_body = Rectangle(height=2, width=1.2, fill_color=GREY, fill_opacity=0.8, stroke_color=WHITE, stroke_width=2).shift(4*RIGHT + 1*UP)
        phone_screen = Rectangle(height=1.6, width=0.8, fill_color=BLACK, fill_opacity=0.9).shift(4*RIGHT + 1*UP)
        phone = VGroup(phone_body, phone_screen)
        
        charging_pad = RoundedRectangle(height=0.4, width=2.5, fill_color=BLACK, fill_opacity=0.8, stroke_color=WHITE, stroke_width=2, corner_radius=0.1).shift(4*RIGHT + 1*DOWN)
        
        # More elegant wireless charging waves
        wave1 = Arc(radius=0.8, angle=PI, stroke_color=BLUE, stroke_width=4).shift(4*RIGHT + 1*DOWN)
        wave2 = Arc(radius=1.2, angle=PI, stroke_color=BLUE, stroke_width=3).shift(4*RIGHT + 1*DOWN)
        wave3 = Arc(radius=1.6, angle=PI, stroke_color=BLUE, stroke_width=2).shift(4*RIGHT + 1*DOWN)
        
        wireless_text = TexText(r"Wireless charging", font_size=32).shift(4*RIGHT + 2*DOWN)
        
        self.play(DrawBorderThenFill(phone), DrawBorderThenFill(charging_pad), FadeInByLetter(wireless_text), run_time=1)
        self.play(
            FadeIn(wave1),
            FadeIn(wave2),
            FadeIn(wave3),
            run_time=0.5
        )
        self.wait(13)
        
        # "it underpins all of electricity and magnetism" - just pause
        
        # Move previous animations up to make space for doorknob and laptop
            # Move atoms up
            # Move lightning up (a little)
            # Move wireless charging up (a fair bit)
        self.play(
            atom1.animate.shift(0.5*UP),
            atom2.animate.shift(0.5*UP),
            atoms_text.animate.shift(0.5*UP),
            lightning_main.animate.shift(0.3*UP),
            lightning_text.animate.shift(0.3*UP),
            phone.animate.shift(0.8*UP),
            charging_pad.animate.shift(0.8*UP),
            wave1.animate.shift(0.8*UP),
            wave2.animate.shift(0.8*UP),
            wave3.animate.shift(0.8*UP),
            wireless_text.animate.shift(0.8*UP),
            run_time=1
        )
        
        # "From the static shock you get from a doorknob" - moved down and improved
        # Create a proper doorknob with label
        doorknob_base = Circle(radius=0.25, fill_color=GOLD, fill_opacity=0.9, stroke_color=YELLOW, stroke_width=2).shift(3*LEFT + 2.5*DOWN)
        doorknob_shine = Circle(radius=0.15, fill_color=YELLOW, fill_opacity=0.3).shift(3*LEFT + 2.5*DOWN + 0.05*UP + 0.05*LEFT)
        doorknob = Group(doorknob_base, doorknob_shine)
        doorknob_label = TexText(r"Metal \\ doorknob", font_size=20).shift(3*LEFT + 3*DOWN)
        
        # Create a realistic hand with label
        hand_palm = Ellipse(width=0.8, height=0.5, fill_color=LIGHT_BROWN, fill_opacity=0.8, stroke_color=GREY, stroke_width=1).shift(4.5*LEFT + 2.5*DOWN)
        # Add fingers
        finger1 = RoundedRectangle(width=0.15, height=0.6, fill_color=LIGHT_BROWN, fill_opacity=0.8, corner_radius=0.05).shift(4.2*LEFT + 2.3*DOWN)
        finger2 = RoundedRectangle(width=0.15, height=0.7, fill_color=LIGHT_BROWN, fill_opacity=0.8, corner_radius=0.05).shift(4.4*LEFT + 2.2*DOWN)
        finger3 = RoundedRectangle(width=0.15, height=0.6, fill_color=LIGHT_BROWN, fill_opacity=0.8, corner_radius=0.05).shift(4.6*LEFT + 2.3*DOWN)
        hand = Group(hand_palm, finger1, finger2, finger3)
        hand_label = TexText(r"Hand", font_size=20).shift(4.5*LEFT + 3*DOWN)
        
        # Create zigzag spark effect
        spark_group = Group()
        zigzag_points = [
            [-4.2, -2.5, 0], [-4.0, -2.4, 0], [-3.8, -2.6, 0], [-3.6, -2.4, 0], [-3.4, -2.5, 0]
        ]
        spark = VMobject()
        spark.set_points_as_corners(zigzag_points)
        spark.set_stroke(BLUE, width=4)
        spark_group.add(spark)
        
        static_text = TexText(r"Static shock", font_size=30).shift(3.3*LEFT + 1.8*DOWN)
        
        self.play(FadeIn(doorknob), FadeIn(hand), FadeInByLetter(doorknob_label), FadeInByLetter(hand_label), FadeInByLetter(static_text), run_time=1)
        self.play(FadeIn(spark_group), run_time=0.5)
        # Flash effect - apply to each spark individually
        self.play(
            *[spark.animate.set_stroke(width=8, color=WHITE) for spark in spark_group],
            run_time=0.1
        )
        self.play(
            *[spark.animate.set_stroke(width=4, color=BLUE) for spark in spark_group],
            run_time=0.1
        )
        self.wait(1.7)
        
        # "to the power running your laptop" - moved down and faster
        laptop_base = Rectangle(height=1.5, width=2.5, fill_color=GREY, fill_opacity=0.8, stroke_color=WHITE, stroke_width=2).shift(4*RIGHT + 2.5*DOWN)
        screen = Rectangle(height=1.2, width=2.2, fill_color=BLACK, fill_opacity=0.8).shift(4*RIGHT + 2.5*DOWN + 0.05*UP)
        # Add keyboard detail
        keyboard = Rectangle(height=0.3, width=2, fill_color=GREY_A, fill_opacity=0.9).shift(4*RIGHT + 2.5*DOWN + 0.4*DOWN)
        laptop = VGroup(laptop_base, screen, keyboard)
        
        # Power cord - adjusted for new position
        power_cord = Line([5.25, -3, 0], [6.5, -3, 0], stroke_color=BLACK, stroke_width=6)
        plug = RoundedRectangle(height=0.3, width=0.3, fill_color=BLACK, fill_opacity=0.8, corner_radius=0.05).shift([6.5, -3, 0])
        
        # Electricity flowing animation - adjusted for new position
        electricity_flow = Group()
        for i in range(5):
            dot = GlowDot(radius=0.05, color=YELLOW).shift([5.25 + i*0.25, -3, 0])
            electricity_flow.add(dot)
        
        laptop_text = TexText(r"Laptop power", font_size=30).shift(4*RIGHT + 3.5*DOWN)
        
        self.play(DrawBorderThenFill(laptop), DrawBorderThenFill(power_cord), DrawBorderThenFill(plug), FadeInByLetter(laptop_text), run_time=1)
        self.play(FadeIn(electricity_flow), run_time=0.5)
        
        # Animate electricity flowing - faster
        for i in range(1):
            self.play(electricity_flow.animate.shift(0.15*RIGHT), run_time=0.2)
            self.play(electricity_flow.animate.shift(0.15*LEFT), run_time=0.2)
        
        self.wait(1.5)
        
        # "charge is at the heart of it all" - clear everything with UnDrawBorderThenFadeFill
            # Clear atoms (LHS)
            # Clear lightning (center)
            # Clear wireless charging (RHS)
            # Clear doorknob (lower LHS)
            # Clear laptop (lower RHS)
        self.play(
            FadeOut(atom1), FadeOut(atom2), FadeOutByLetter(atoms_text),
            FadeOut(lightning_main), FadeOutByLetter(lightning_text),
            FadeOut(phone), FadeOut(charging_pad), FadeOut(wave1), FadeOut(wave2), FadeOut(wave3), FadeOutByLetter(wireless_text),
            FadeOut(doorknob), FadeOut(hand), FadeOutByLetter(doorknob_label), FadeOutByLetter(hand_label), FadeOut(spark_group), FadeOutByLetter(static_text),
            FadeOut(laptop), FadeOut(power_cord), FadeOut(plug), FadeOut(electricity_flow), FadeOutByLetter(laptop_text),
            run_time=0.5
        )
        
        # Final charge message - keep the gradient
        final_charge = TexText(r"Charge", font_size=80)
        final_charge.set_color_by_gradient(BLUE, RED)
        self.play(Transform(charge_title, final_charge))
        self.wait(1)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_1_charge_revamp/audio/scene2.mp3')
        self.wait(1)
        # Clear everything for the main scene
        self.play(FadeOutByLetter(charge_title))
        # self.wait(1)

        # Original content starts here

        # Improved amber with deeper color and clean appearance
        Ambershape = RoundedRectangle(height=8,width=5,fill_opacity=0.9,stroke_color=GOLD_D,stroke_width=3,corner_radius=0.3).shift(5*LEFT)
        Ambershape.set_color_by_gradient(GOLD_D, GOLD_E, GOLD_C)
        
        Ambertext1 = TexText(r"Amber",font_size=44).set_color(GOLD_A).shift(5*LEFT)
        Amber = VGroup(Ambershape,Ambertext1)

        # Improved fur with better contrast and clearer pattern
        Furbase = RoundedRectangle(height=4,width=4,fill_color=LIGHT_BROWN,stroke_color=GREY_B,stroke_width=2,fill_opacity=0.6,corner_radius=0.2).shift(0.5*LEFT)
        
        # Add fur texture with better contrast
        fur_strands = VGroup()
        for i in range(20):
            for j in range(20):
                if np.random.random() > 0.4:  # Random distribution of fur strands
                    strand = Line(
                        start=np.array([-1.8 + i*0.18, -1.8 + j*0.18, 0]),
                        end=np.array([-1.8 + i*0.18 + 0.03*np.random.randn(), -1.8 + j*0.18 + 0.08, 0]),
                        stroke_color=DARK_BROWN,
                        stroke_width=2
                    )
                    strand.shift(0.5*LEFT)
                    fur_strands.add(strand)
        
        Furtext = TexText(r"Fur",font_size=44).set_color(WHITE).shift(0.5*LEFT)
        Fur = VGroup(Furbase,fur_strands,Furtext)

        # Simple white scale ruler for black background
        Scale1 = Rectangle(stroke_color=WHITE,width=0.02,height=0.5,fill_opacity=1,fill_color=WHITE)
        Scale2 = Rectangle(stroke_color=WHITE,width=1,height=0.01,fill_opacity=1,fill_color=WHITE).shift(LEFT*0.5)
        Scale3 = Rectangle(stroke_color=WHITE,width=0.02,height=0.5,fill_opacity=1,fill_color=WHITE).shift(LEFT*1)
        Scale = VGroup(Scale1,Scale2,Scale3).shift(DOWN*3.5)
        ScaleText1 = TexText(r"1 cm",font_size=32).set_color(WHITE).next_to(Scale,UP).shift(0.4*DOWN)
        # Improved Ancient Greece text with elegant styling
        greecetext2 = TexText(r"Ancient Greece",font_size=52).set_color_by_gradient(GOLD_A, GOLD_C).shift(5*RIGHT+3*UP)
        greecetext1 = TexText(r"600 BC",font_size=42).set_color(GOLD_B).next_to(greecetext2,UP)
        self.wait(1)
        self.play(FadeInByLetter(greecetext1))
        self.play(FadeInByLetter(greecetext2))
        self.wait(2)
        self.play(DrawBorderThenFill(Amber),run_time=1)
        self.play(DrawBorderThenFill(Fur),run_time=1)
        self.play(DrawBorderThenFill(Scale),FadeInByLetter(ScaleText1),run_time=1)

        self.play(Fur.animate.shift(1.5*UP),run_time=0.5)
        self.play(Fur.animate.shift(3*DOWN),run_time=0.5)
        self.play(Fur.animate.shift(3*UP),run_time=0.5)
        self.play(Fur.animate.shift(3*DOWN),run_time=0.5)
        self.play(Fur.animate.shift(3*UP),run_time=0.5)
        self.play(Fur.animate.shift(1.5*DOWN),run_time=0.5)

        self.play(UnDrawBorderThenFadeFill(Fur),run_time=1)

        # Improved objects with better visual appeal
        # Paper - make it look more paper-like
        Object1block = RoundedRectangle(height=0.3,width=0.5,fill_color=WHITE,stroke_color=GREY_A,stroke_width=2,fill_opacity=0.9,corner_radius=0.02)
        paper_lines = VGroup()
        for i in range(3):
            line = Line(start=[-0.2, -0.08 + i*0.08, 0], end=[0.2, -0.08 + i*0.08, 0], stroke_color=BLUE, stroke_width=1)
            paper_lines.add(line)
        Object1block_with_lines = VGroup(Object1block, paper_lines)
        Object1text = TexText(r"Paper",font_size=32).set_color(BLUE).next_to(Object1block,RIGHT)
        Object1 = VGroup(Object1block_with_lines,Object1text).shift(DOWN*5+RIGHT)

        # Dust - simple dust particle without germ-like appearance
        Object2block = Circle(radius=0.3,fill_color=GREY_B,stroke_width=0,fill_opacity=0.75)
        Object2text = TexText(r"Dust",font_size=32).set_color(GREY_A).next_to(Object2block,RIGHT)
        Object2 = VGroup(Object2block,Object2text).shift(5*UP+RIGHT)

        # Hair - make it look more hair-like with texture
        Object3block = RoundedRectangle(height=0.7,width=0.1,fill_color=DARK_BROWN,stroke_color=LIGHT_BROWN,stroke_width=1,fill_opacity=0.9,corner_radius=0.05)
        hair_highlight = Rectangle(height=0.6,width=0.02,fill_color=LIGHT_BROWN,fill_opacity=0.5).shift(0.02*LEFT)
        Object3block_with_highlight = VGroup(Object3block, hair_highlight)
        Object3text = TexText(r"Hair",font_size=32).set_color(DARK_BROWN).next_to(Object3block,RIGHT)
        Object3 = VGroup(Object3block_with_highlight,Object3text).shift(RIGHT*7.5)

        self.add(Object1,Object2,Object3)
        self.play(Object1.animate.shift(3*UP+3.25*LEFT),Object2.animate.shift(3*DOWN+3.2*LEFT),Object3.animate.shift(9.95*LEFT),rate_func=linear,run_time=3)
        self.wait(8)

        # Atoms with amber-like colors to match the amber theme
        Atomtemplate = GlowDot(radius=0.15,color=GOLD_C,glow_factor=2.5)

        n_rows = 40
        n_cols = 25
        spacing = 0.2
        start_x = - (n_cols - 1) * spacing
        start_y = 2
        dots = Group()

        # Create atoms with amber-like colors
        colors = [GOLD_A, GOLD_B, GOLD_C, GOLD_D]
        for i in range(n_rows):
            for j in range(n_cols):
                dot = GlowDot(radius=0.2,color=colors[(i+j) % len(colors)],glow_factor=1.5)
                dot.move_to([start_x + j * spacing, start_y - i * spacing, 0])
                dots.add(dot)

        dots.shift(2.5*LEFT+1.9*UP)

        ScaleText2 = TexText(r"1 nm ",font_size=32).set_color(WHITE).next_to(Scale,UP).shift(0.4*DOWN)
        ScaleText3 = TexText(r"(= 1$\times 10^{-9}$ m)",font_size=32).set_color(WHITE).next_to(Scale,RIGHT)

        self.play(UnDrawBorderThenFadeFill(Amber),UnDrawBorderThenFadeFill(Object1),UnDrawBorderThenFadeFill(Object2),UnDrawBorderThenFadeFill(Object3),FadeOutByLetter(ScaleText1),FadeOutByLetter(greecetext1),FadeOutByLetter(greecetext2),run_time=1)
        self.play(FadeIn(dots),FadeInByLetter(ScaleText2),FadeInByLetter(ScaleText3),run_time=1)

        self.wait(5)

        # Single atom with amber color to match the theme
        SingleAtom = GlowDot(radius=0.2,color=GOLD_C,glow_factor=3.0)
        atomtext = TexText(r"Atom",font_size=36).set_color(GOLD_C).next_to(SingleAtom,DOWN)
        self.play(FadeOut(dots),FadeIn(SingleAtom))
        self.play(FadeInByLetter(atomtext))
        self.wait(2)
        # ScaleText4 = TexText(r"1 Å ",font_size=32).next_to(Scale,UP).shift(0.4*DOWN)
        # ScaleText5 = TexText(r"(= 1$\times 10^{-10}$ m)",font_size=32).next_to(Scale,RIGHT)

        self.play(FadeOut(SingleAtom),FadeOutByLetter(ScaleText2),FadeOutByLetter(ScaleText3),FadeOut(Scale),FadeOutByLetter(atomtext))
        # self.play(FadeIn(ScaleText4),FadeIn(ScaleText5))
        self.wait(1)

        
class Atoms(InteractiveScene):
    def construct(self):
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_1_charge_revamp/audio/scene3.mp3')

        # Improved nucleus components with glow effects
        proton = GlowDot(radius=0.12, color=RED_C, glow_factor=2.0)
        neutron = GlowDot(radius=0.12, color=GREEN_C, glow_factor=2.0)

        # Pack nucleus (2x2 grid layout) with better spacing
        nucleus_particles = Group()
        spacing = 0.25
        for i in range(2):
            for j in range(2):
                nucleus_particles.add(
                    proton.copy().shift([i * spacing - spacing/2, j * spacing - spacing/2, 0])
                )
                nucleus_particles.add(
                    neutron.copy().shift([i * spacing, j * spacing, 0])
                )
        nucleus_particles.move_to(ORIGIN)

        # Electron properties with improved visuals
        num_electrons = 4
        electron_radius = 0.06
        orbit_colors = [BLUE_A, TEAL_A, BLUE_B, BLUE_C]
        base_orbit_radius = 1.3
        orbit_spacing = 0.5
        electrons = []
        orbits = []

        for i in range(num_electrons):
            orbit_r = base_orbit_radius + i * orbit_spacing
            orbit = Circle(radius=orbit_r, color=orbit_colors[i % len(orbit_colors)], stroke_opacity=0.4, stroke_width=2)
            angle_tracker = ValueTracker(0)
            electron = GlowDot(radius=electron_radius, color=BLUE_D, glow_factor=1.5)

            # Give each electron a unique speed
            speed = 0.15 + i * 0.03  # Slightly slower for better visibility

            def updater_factory(tracker, radius, speed):
                def update_electron(mob, dt):
                    tracker.increment_value(dt * 2 * PI * speed)
                    angle = tracker.get_value()
                    new_x = radius * np.cos(angle)
                    new_y = radius * np.sin(angle)
                    mob.move_to([new_x, new_y, 0])
                return update_electron

            electron.add_updater(updater_factory(angle_tracker, orbit_r, speed))
            electrons.append(electron)
            orbits.append(orbit)

        # Optional sound cue
        atom_text = TexText(r"Atom",font_size=52).set_color_by_gradient(BLUE_A, TEAL_A).shift(3.5*UP)

        # Size comparison animation
        size_text = TexText(r"$10^{-10}$ m in size", font_size=36).shift(3*DOWN)
        comparison_text = TexText(r"(10 million times smaller than a millimetre)", font_size=28).shift(3.5*DOWN)
        
        # Animate all with improved sequence
        self.play(FadeInByLetter(atom_text))
        self.play(FadeIn(nucleus_particles), *[ShowCreation(orbit) for orbit in orbits], *[FadeIn(e) for e in electrons], run_time=2)
        self.play(FadeInByLetter(size_text))
        self.play(FadeInByLetter(comparison_text))
        self.wait(4)
        self.play(FadeOutByLetter(size_text), FadeOutByLetter(comparison_text))
        # self.wait(4)



        # Improved water scale demonstration
        watertext1 = TexText(r"1 Litre of Water", font_size=44).set_color(BLUE_A).shift(2.5*DOWN)
        watertext2 = TexText(r"$10^{26}$ atoms", font_size=44).set_color(YELLOW).shift(3*DOWN)
        watertext3 = TexText(r"(100 trillion trillion)", font_size=32).set_color(WHITE).shift(3.5*DOWN)
        
        # Three types of particles animation
        particle_text = TexText(r"Three types of particles", font_size=40).shift(2.5*UP)
        
        self.play(FadeInByLetter(watertext1))
        self.play(FadeInByLetter(watertext2))
        self.wait(2)
        self.play(FadeInByLetter(watertext3))
        self.wait(4)
        self.play(FadeOutByLetter(watertext1), FadeOutByLetter(watertext2), FadeOutByLetter(watertext3))
        self.wait(1)
        # Highlight the three types of particles
        self.play(FadeInByLetter(particle_text))
        self.wait(8)
        # Highlight nucleus
        nucleus_highlight = Circle(radius=0.6, color=YELLOW, stroke_width=4, stroke_opacity=0.8)
        nucleus_label = TexText(r"Nucleus: Protons \& Neutrons", font_size=32).shift(2*DOWN)
        nucleus_label[8:15].set_color(RED_C)  # Color "Protons" red
        nucleus_label[16:24].set_color(GREEN_C)
        self.play(ShowCreation(nucleus_highlight), FadeInByLetter(nucleus_label))
        self.wait(5)
        self.play(FadeOut(nucleus_highlight), FadeOutByLetter(nucleus_label))
        self.wait(1)
        # Highlight electrons
        electron_highlights = VGroup()
        for i, e in enumerate(electrons):
            highlight = Circle(radius=0.15, color=BLUE_A, stroke_width=3)
            highlight.move_to(e.get_center())
            
            # *** NEW: Add updater to make highlight follow electron ***
            def create_highlight_updater(electron):
                def update_highlight(highlight):
                    highlight.move_to(electron.get_center())
                return update_highlight
            
            highlight.add_updater(create_highlight_updater(e))
            electron_highlights.add(highlight)
        
        electron_label = TexText(r"Electrons", font_size=32).shift(2*DOWN)
        self.play(ShowCreation(electron_highlights), FadeInByLetter(electron_label))
        self.wait(4)
        self.play(FadeOut(electron_highlights), FadeOutByLetter(electron_label), FadeOutByLetter(particle_text))
        # self.wait(1)


        # num_points = 1000
        # max_radius = 3

        # def sample_point():
        #     # Sample using polar coordinates with Gaussian radial distribution
        #     r = np.random.normal(loc=0, scale=1.0)
        #     theta = np.random.uniform(0, 2 * np.pi)
        #     r = abs(r) * max_radius / 3  # scale to fit screen nicely
        #     x = r * np.cos(theta)
        #     y = r * np.sin(theta)
        #     return np.array([x, y, 0])

        # points = [sample_point() for _ in range(num_points)]
        
        # #dots = VGroup(*[
        # dots = GlowDots(points=points, radius=0.05) #fill_color=BLUE_C, stroke_width=0)
        #     #for pt in points
        # #])

        # Improved electron cloud representation
        cloud_text = TexText(r"Reality", font_size=36).shift(2.5*UP)
        simple_text = TexText(r"Simplified", font_size=36).shift(2.5*UP)
        
        center = ORIGIN
        inner_radius = 0.1
        outer_radius = 2.5
        num_layers = 30
        max_opacity = 0.15

        rings = VGroup()

        for i in range(num_layers):
            t = i / num_layers
            r = inner_radius + t * (outer_radius - inner_radius)
            # Opacity fades from center outward
            opacity = max_opacity * (1 - t**3)  # Improved fade
            
            ring = Circle(radius=r, color=BLUE_B, stroke_width=0)
            ring.set_fill(BLUE_B, opacity=opacity)
            rings.add(ring)

        # Improved individual particles
        protonv = GlowDot(radius=0.12, color=RED_C, glow_factor=2.0).shift(LEFT*3)
        neutronv = GlowDot(radius=0.12, color=GREEN_C, glow_factor=2.0)
        electronv = GlowDot(radius=0.08, color=BLUE_D, glow_factor=1.5).shift(RIGHT*3)

        # Cloud demonstration
        self.play(FadeInByLetter(cloud_text))
        self.play(*[FadeOut(o) for o in orbits],*[FadeOut(e) for e in electrons])
        self.play(FadeIn(rings), run_time=2)
        self.wait(3)
        
        # Back to simple model
        self.play(FadeOut(rings), FadeOutByLetter(cloud_text))
        # self.play(FadeInByLetter(simple_text))
        self.play(*[ShowCreation(o) for o in orbits],*[FadeIn(e) for e in electrons])
        self.wait(2)
        # self.play(FadeOutByLetter(simple_text))



        # Improved transition to individual particles
        properties_text = TexText(r"Interesting properties of particles", font_size=40).shift(2.5*UP)
        focus_text = TexText(r"Focus: electrical charge", font_size=36).set_color(YELLOW).shift(2*UP)
        
        # self.play(FadeInByLetter(properties_text))
        # self.play(FadeInByLetter(focus_text))
        self.wait(3)
        
        self.play(*[FadeOut(o) for o in orbits],*[FadeOut(e) for e in electrons],FadeOut(nucleus_particles),FadeOut(atom_text))
        self.play(FadeIn(protonv),FadeIn(neutronv),FadeIn(electronv), run_time=1)
        
        # Improved particle labels
        proton_text = TexText(r"Proton",font_size=32).set_color(RED_A).shift(3*LEFT+0.5*UP)
        neutron_text = TexText(r"Neutron",font_size=32).set_color(GREEN_A).shift(0.5*UP)        
        electron_text = TexText(r"Electron",font_size=32).set_color(BLUE_A).shift(3*RIGHT+0.5*UP)
        
        self.play(FadeInByLetter(proton_text),FadeInByLetter(neutron_text),FadeInByLetter(electron_text))
        self.play(protonv.animate.scale(2.5),neutronv.animate.scale(2.5),electronv.animate.scale(1.5), run_time=1.5)
        
        # Improved charge inquiry
        chargetext = TexText(R"Electrical charge?",font_size=32).set_color(YELLOW).shift(4.5*LEFT+0.75*DOWN)
        checkmark = TexText(R"$\checkmark$",font_size=32).set_color(GREEN).shift(0.75*DOWN+3*LEFT)
        checkmark2 = TexText(R"$\checkmark$",font_size=32).set_color(GREEN).shift(0.75*DOWN+3*RIGHT)
        
        self.wait(2)
        self.play(FadeInByLetter(chargetext))
        self.wait(2)
        self.play(FadeIn(checkmark),FadeIn(checkmark2))
        
        # Add fixed charge concept
        fixed_text = TexText(r"Fixed, non-zero charge", font_size=30).shift(2*DOWN)
        self.play(FadeInByLetter(fixed_text))
        self.wait(1.5)
        self.play(FadeOutByLetter(fixed_text))
        chargeconservedtext = TexText(r"$\Rightarrow$ Charge is conserved",font_size=52).set_color_by_gradient(YELLOW, GOLD).shift(2*DOWN)
        # self.play(FadeInByLetter(chargeconservedtext))
        # self.wait(3)
        # self.play(FadeOutByLetter(chargeconservedtext))
        
        # Benjamin Franklin convention
        franklin_text = TexText(r"Benjamin Franklin (18$^{\text{th}}$ century:)", font_size=32).shift(1.8*DOWN)
        convention_text = TexText(r"Electron: negative (-) \\ Proton: positive (+)", font_size=28).shift(2.5*DOWN)
        self.play(FadeInByLetter(convention_text))
        self.wait(3)
        self.play(FadeInByLetter(franklin_text))

        self.wait(4)
        self.play(FadeOutByLetter(franklin_text), FadeOutByLetter(convention_text))
        self.wait(1)
        # Elementary charge concept
        elem_charge_text = TexText(r"Elementary charge: $e$", font_size=36).set_color(GOLD).shift(2*DOWN)
        self.play(FadeInByLetter(elem_charge_text))
        self.wait(3)
        
        charge2text = TexText(R"Charge:",font_size=32).set_color(YELLOW).shift(4.5*LEFT+0.75*DOWN)
        proton2text = TexText(R"$+e$",font_size=32).set_color(RED_A).shift(0.75*DOWN+3*LEFT)
        electron2text = TexText(R"$-e$",font_size=32).set_color(BLUE_A).shift(0.75*DOWN+3*RIGHT)
        
        self.play(ReplacementTransform(chargetext,charge2text),ReplacementTransform(checkmark,proton2text),ReplacementTransform(checkmark2,electron2text))
        self.wait(8)
        self.play(FadeOutByLetter(elem_charge_text))
        
        # Charge carriers concept
        carriers_text = TexText(r"Charge carriers", font_size=36).set_color_by_gradient(RED_A, BLUE_A).shift(2*DOWN)
        self.play(FadeInByLetter(carriers_text))
        self.wait(3)
        self.play(FadeOutByLetter(carriers_text))
        self.wait(2)
        # Neutron explanation
        neutron_explanation = TexText(r"Neutron: neutral (zero charge)", font_size=32).shift(2*DOWN)
        self.play(FadeInByLetter(neutron_explanation))
        
        neutron2text = TexText(R"$0$",font_size=32).set_color(GREEN_A).shift(0.75*DOWN)
        self.play(FadeIn(neutron2text))
        self.wait(2)
        
        # Remove neutron as it's not important for charge
        self.play(FadeOutByLetter(neutron_explanation))
        self.play(FadeOut(neutron2text),FadeOut(neutronv),FadeOutByLetter(neutron_text),FadeOutByLetter(charge2text),
                  protonv.animate.shift(RIGHT*1.5),proton2text.animate.shift(RIGHT*1.5),proton_text.animate.shift(RIGHT*1.5),
                  electronv.animate.shift(LEFT*1.5),electron2text.animate.shift(LEFT*1.5),electron_text.animate.shift(LEFT*1.5),
                  run_time=1)
        
        
        # Simplified charge representation
        proton3text = TexText(R"+",font_size=40).set_color(RED_A).shift(0.75*DOWN+1.5*LEFT)
        electron3text = TexText(R"-",font_size=40).set_color(BLUE_A).shift(0.75*DOWN+1.5*RIGHT)
        
        self.play(ReplacementTransform(proton2text,proton3text),ReplacementTransform(electron2text,electron3text))
        self.play(proton3text.animate.shift(0.75*UP),electron3text.animate.shift(0.75*UP))
        self.wait(1)
        
        # Final cleanup
        self.play(FadeOutByLetter(proton_text),FadeOut(proton3text),FadeOut(protonv),
                  FadeOut(electronv),FadeOut(electron3text),FadeOutByLetter(electron_text))
        self.wait(1)

class BasicRuleOfCharge(InteractiveScene):
    def construct(self):

        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_1_charge_revamp/audio/scene4.mp3')

        # Enhanced visual design for charges
        charge1 = GlowDot(radius=0.4, color=RED_C, glow_factor=2.5)
        charge1_label = TexText(r"\textbf{+}", font_size=48).set_color(WHITE)
        chargepos1 = Group(charge1, charge1_label).shift(1*LEFT)

        chargepos2 = chargepos1.copy().shift(2*RIGHT)

        charge2 = GlowDot(radius=0.4, color=BLUE_C, glow_factor=2.5)
        charge2_label = TexText(r"\textbf{-}", font_size=48).set_color(WHITE)
        chargeneg1 = Group(charge2, charge2_label).shift(1*LEFT)

        chargeneg2 = chargeneg1.copy().shift(2*RIGHT)

        # Enhanced arrows with better styling
        Arrow1 = Arrow(
            start=[-1.45, 0, 0],
            end=[-2, 0, 0],
            stroke_color=YELLOW,
            stroke_width=10,
            buff=0,
            fill_color=YELLOW,
            max_tip_length_to_length_ratio=0.3
        )

        Arrow2 = Arrow(
            start=[1.45, 0, 0],
            end=[2, 0, 0],
            stroke_color=YELLOW,
            stroke_width=10,
            buff=0,
            fill_color=YELLOW,
            max_tip_length_to_length_ratio=0.3
        )
        # Enhanced text with better styling
        likechargestext = TexText(r"Like charges repel,", font_size=48).set_color_by_gradient(RED_A, BLUE_A).shift(1.5*DOWN)
        oppositechargestext = TexText(r"Opposite charges attract", font_size=48).set_color_by_gradient(BLUE_A, RED_A).next_to(likechargestext, DOWN)
        
        # Add title
        title_text = TexText(r"The basic rule of charge", font_size=52).set_color_by_gradient(YELLOW, GOLD).shift(3*UP)
        
        self.wait(3)
        self.play(FadeInByLetter(title_text))
        self.wait(1)
        self.play(FadeInByLetter(likechargestext))
        self.wait(1)
        self.play(FadeInByLetter(oppositechargestext))

        # Enhanced repulsion demonstrations
        self.play(FadeIn(chargepos1), FadeIn(chargepos2), run_time=1)
        self.play(DrawBorderThenFill(Arrow1), DrawBorderThenFill(Arrow2))
        self.play(chargepos1.animate.shift(2*LEFT), chargepos2.animate.shift(2*RIGHT), FadeOut(Arrow1), FadeOut(Arrow2), run_time=1.5)
        self.play(FadeOut(chargepos1), FadeOut(chargepos2), FadeIn(chargeneg1), FadeIn(chargeneg2), DrawBorderThenFill(Arrow1), DrawBorderThenFill(Arrow2))

        self.play(chargeneg1.animate.shift(2*LEFT), chargeneg2.animate.shift(2*RIGHT), FadeOut(Arrow1), FadeOut(Arrow2), run_time=1.5)
        self.play(FadeOut(chargeneg1), FadeOut(chargeneg2))

        # Enhanced attraction demonstration
        chargepos3 = chargepos1.copy()
        chargeneg3 = chargeneg1.copy().shift(6*RIGHT)

        # Better attraction arrows
        Arrow3 = Arrow(
            start=[-2.55, 0, 0],
            end=[-2.1, 0, 0],
            stroke_color=GREEN,
            stroke_width=10,
            buff=0,
            fill_color=GREEN,
            max_tip_length_to_length_ratio=0.3
        )

        Arrow4 = Arrow(
            start=[2.55, 0, 0],
            end=[2.1, 0, 0],
            stroke_color=GREEN,
            stroke_width=10,
            buff=0,
            fill_color=GREEN,
            max_tip_length_to_length_ratio=0.3
        )
        
        # Add background highlight for attraction
        attraction_bg = Rectangle(width=14, height=2, fill_color=GREEN, fill_opacity=0.1, stroke_width=0)
        # self.play(FadeIn(attraction_bg))
        self.play(FadeIn(chargepos3), FadeIn(chargeneg3), DrawBorderThenFill(Arrow3), DrawBorderThenFill(Arrow4))
        self.play(chargepos3.animate.shift(2.6*RIGHT), chargeneg3.animate.shift(2.6*LEFT), FadeOut(Arrow3), FadeOut(Arrow4), run_time=2)
        
        # Add fundamental rule text with enhanced animations
        fundamental_text = TexText(r"Basic rule of the universe", font_size=36).set_color(GOLD).shift(2.5*DOWN)
        # self.play(FadeInByLetter(fundamental_text))
        self.wait(3)
        
        # During the 23-second pause, add gentle demonstrations and cosmic background
        # Create subtle cosmic background
        cosmic_bg = Rectangle(width=16, height=10, fill_color=PURPLE, fill_opacity=0.03, stroke_width=0)
        self.play(FadeIn(cosmic_bg))
        
        # Create additional charge pairs for continuous demonstration
        demo_pos1 = GlowDot(radius=0.25, color=RED_C, glow_factor=2.0).shift(3*UP + 2*LEFT)
        demo_pos2 = GlowDot(radius=0.25, color=RED_C, glow_factor=2.0).shift(3*UP + 2*RIGHT)
        demo_neg1 = GlowDot(radius=0.25, color=BLUE_C, glow_factor=2.0).shift(1*UP + 3*LEFT)
        demo_neg2 = GlowDot(radius=0.25, color=BLUE_C, glow_factor=2.0).shift(1*UP + 3*RIGHT)
        
        # Attraction pair
        demo_pos3 = GlowDot(radius=0.25, color=RED_C, glow_factor=2.0).shift(1*DOWN + 2*LEFT)
        demo_neg3 = GlowDot(radius=0.25, color=BLUE_C, glow_factor=2.0).shift(1*DOWN + 2*RIGHT)
        
        # Show the demonstration charges
        # self.play(FadeIn(demo_pos1), FadeIn(demo_pos2), FadeIn(demo_neg1), FadeIn(demo_neg2), 
        #           FadeIn(demo_pos3), FadeIn(demo_neg3), run_time=1)
        
        # Gentle repulsion demonstrations
        # self.play(
        #     demo_pos1.animate.shift(0.5*LEFT), demo_pos2.animate.shift(0.5*RIGHT),
        #     demo_neg1.animate.shift(0.5*LEFT), demo_neg2.animate.shift(0.5*RIGHT),
        #     run_time=2
        # )
        
        # # Attraction demonstration
        # self.play(
        #     demo_pos3.animate.shift(0.5*RIGHT), demo_neg3.animate.shift(0.5*LEFT),
        #     run_time=2
        # )
        self.wait(4)
        
        # Add "universal law" emphasis
        universal_text = TexText(r"No deeper reason needed", font_size=32).set_color(WHITE).shift(3.5*DOWN)
        # self.play(FadeInByLetter(universal_text))
        self.wait(1)
        # self.play(FadeOutByLetter(universal_text))
        
        # Hint about next lecture
        next_lecture_text = TexText(r"Next lecture: quantifying the force", font_size=28).set_color_by_gradient(YELLOW, ORANGE).shift(3.5*DOWN)
        self.play(FadeInByLetter(next_lecture_text))
        self.wait(3)
        
        # Continue gentle motion to reinforce the rule
        # self.play(
        #     demo_pos1.animate.shift(0.3*RIGHT), demo_pos2.animate.shift(0.3*LEFT),
        #     demo_neg1.animate.shift(0.3*RIGHT), demo_neg2.animate.shift(0.3*LEFT),
        #     demo_pos3.animate.shift(0.3*LEFT), demo_neg3.animate.shift(0.3*RIGHT),
        #     run_time=1.5
        # )
        
        # Add final emphasis
        enough_text = TexText(r"This one rule is enough", font_size=32).set_color_by_gradient(GOLD, YELLOW).shift(3.5*DOWN)
        # self.play(FadeInByLetter(enough_text))
        # self.wait(2)
        
        # Clean up demonstration elements
        # self.play(FadeOut(demo_pos1), FadeOut(demo_pos2), FadeOut(demo_neg1), FadeOut(demo_neg2),
        #           FadeOut(demo_pos3), FadeOut(demo_neg3), FadeOut(cosmic_bg)
        #           )
        
        # Small remaining wait for timing
        # self.wait(3)
        self.play(FadeOut(chargepos3),FadeOut(chargeneg3),FadeOutByLetter(likechargestext), FadeOutByLetter(oppositechargestext),FadeOutByLetter(next_lecture_text), FadeOutByLetter(title_text))

        # # Enhanced industrial revolution section
        # electronictext = TexText(r"$\Rightarrow$ Electronic Devices", font_size=48).set_color_by_gradient(YELLOW, GOLD).shift(1.5*DOWN)
        # industrialtext = TexText(r"Industrial Revolution", font_size=50).set_color_by_gradient(GOLD, YELLOW).shift(1.5*UP)
        
        # # Enhanced invention styling
        # industrev1 = TexText(r"Light Bulb", font_size=40).set_color(YELLOW).shift(-0.03*UP+5*RIGHT)
        # industrev2 = TexText(r"Electric Generator", font_size=40).set_color(BLUE_A).shift(1.5*RIGHT)
        # industrev3 = TexText(r"Telephone", font_size=40).set_color(GREEN_A).shift(-0.03*UP+2*LEFT)
        # industrev4 = TexText(r"Electric Motor", font_size=40).set_color(RED_A).shift(5*LEFT)
        
        # # Add connecting lines for visual appeal
        # line1 = DashedLine(industrialtext.get_bottom(), industrev1.get_top(), stroke_color=YELLOW, stroke_width=2)
        # line2 = DashedLine(industrialtext.get_bottom(), industrev2.get_top(), stroke_color=BLUE_A, stroke_width=2)
        # line3 = DashedLine(industrialtext.get_bottom(), industrev3.get_top(), stroke_color=GREEN_A, stroke_width=2)
        # line4 = DashedLine(industrialtext.get_bottom(), industrev4.get_top(), stroke_color=RED_A, stroke_width=2)
        
        # # Enhanced background effect
        # industrial_bg = Rectangle(width=16, height=10, fill_color=GOLD, fill_opacity=0.05, stroke_width=0)
        # self.play(FadeIn(industrial_bg))
        
        # self.play(chargepos3.animate.shift(2.75*UP), chargeneg3.animate.shift(2.75*UP), FadeInByLetter(industrialtext))
        # self.wait(2)
        # self.play(ShowCreation(line1), ShowCreation(line2), ShowCreation(line3), ShowCreation(line4))
        # self.play(FadeInByLetter(industrev1), FadeInByLetter(industrev2), FadeInByLetter(industrev3), FadeInByLetter(industrev4))
        # self.wait(3)
        # self.play(FadeInByLetter(electronictext))
        # self.wait(6)
        
        # # Enhanced cleanup
        # self.play(FadeOut(line1), FadeOut(line2), FadeOut(line3), FadeOut(line4), 
        #           FadeOutByLetter(industrev1), FadeOutByLetter(industrev2), FadeOutByLetter(industrev3), FadeOutByLetter(industrev4),
        #           FadeOut(chargepos3), FadeOut(chargeneg3), FadeOutByLetter(electronictext), FadeOutByLetter(industrialtext), FadeOut(industrial_bg))
        # self.wait(1)

        
class ChargeQuantization(InteractiveScene):
    def construct(self):
        # Optional sound cue - you can add the path to your audio file
        # self.add_sound(sound_file = '/path/to/your/audio/file.mp3')
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_1_charge_revamp/audio/scene5.mp3')

        # Scene title
        title = TexText(r"Charge quantization", font_size=52).set_color_by_gradient(BLUE, PURPLE)
        title.shift(3*UP)
        self.wait(2)
        self.play(FadeInByLetter(title))
        self.wait(3)
        
        # Elementary charge concept
        elem_charge_text = TexText(r"Elementary charge: $e$", font_size=40).set_color(GOLD)
        self.play(FadeInByLetter(elem_charge_text))
        self.wait(2)
        
        # Visual representation of elementary charge - like previous scenes
        elementary_charge = GlowDot(radius=0.25, color=RED_C, glow_factor=2.5)
        e_label = TexText(r"+", font_size=20).set_color(WHITE)
        elementary_unit = Group(elementary_charge, e_label)
        elementary_unit.shift(1*UP)
        
        self.play(FadeIn(elementary_unit))
        self.wait(4)
        
        # Move text to bottom and show discrete nature
        discrete_text = TexText(r"Charge comes in discrete units", font_size=36).set_color(WHITE)
        discrete_text.shift(3*DOWN)
        self.play(ReplacementTransform(elem_charge_text, discrete_text),FadeOut(elementary_unit))
        self.wait(1)
        
        # Show valid integer multiples with + and - symbols
        valid_examples = TexText(r"Valid:", font_size=32).set_color(GREEN_A).shift(1*UP+2*LEFT)
        self.play(FadeInByLetter(valid_examples))
        
        # Create charge examples with proper + and - symbols
        # +2e (2 protons)
        charge_2e = Group()
        for i in range(2):
            dot = GlowDot(radius=0.2, color=RED_C, glow_factor=2.0)
            plus_symbol = TexText(r"+", font_size=20).set_color(WHITE)
            charge_unit = Group(dot, plus_symbol)
            charge_unit.shift(4*LEFT + i*0.5*RIGHT)
            charge_2e.add(charge_unit)
        label_2e = TexText(r"$+2e$", font_size=28).set_color(RED_A).shift(3.8*LEFT + 0.6*DOWN)
        example_2e = Group(charge_2e, label_2e)
        
        # -3e (3 electrons)
        charge_3e = Group()
        for i in range(3):
            dot = GlowDot(radius=0.2, color=BLUE_C, glow_factor=2.0)
            minus_symbol = TexText(r"-", font_size=20).set_color(WHITE)
            charge_unit = Group(dot, minus_symbol)
            charge_unit.shift(i*0.4*RIGHT)
            charge_3e.add(charge_unit)
        charge_3e.shift(0.5*LEFT)
        label_3e = TexText(r"$-3e$", font_size=28).set_color(BLUE_A).shift(0.6*DOWN)
        example_3e = Group(charge_3e, label_3e)
        
        # 0e (neutral - no charge)
        # charge_0e = Circle(radius=0.2, stroke_color=GREY, stroke_width=3, fill_opacity=0)
        # label_0e = TexText(r"$0e$", font_size=28).set_color(GREY).shift(3*LEFT + 0.6*DOWN)
        # example_0e = Group(charge_0e, label_0e).shift(3*LEFT)
        
        self.play(FadeIn(example_2e), FadeIn(example_3e))
        self.wait(3)
        
        # Show invalid non-integer example - positioned to the right of -3e
        invalid_text = TexText(r"Invalid:", font_size=32).set_color(RED).shift(3.5*RIGHT + 1*UP)
        self.play(FadeInByLetter(invalid_text))
        
        # 1.5e with visual half-blocking
        full_dot = GlowDot(radius=0.2, color=RED_C, glow_factor=2.0).shift(3*RIGHT)
        plus_symbol = TexText(r"+", font_size=20).set_color(WHITE).shift(3*RIGHT)
        
        # Half charge shown with black overlay
        half_dot = GlowDot(radius=0.2, color=RED_C, glow_factor=2.0).shift(3*RIGHT + 0.4*RIGHT)
        minus_symbol = TexText(r"+", font_size=20).set_color(WHITE).shift(3*RIGHT + 0.4*RIGHT)
        # Black box covering half of the second dot
        black_box = Rectangle(width=0.2, height=0.5, fill_color="#111111", fill_opacity=1, stroke_width=0)
        black_box.shift(3*RIGHT + 0.5*RIGHT)
        
        charge_1_5e = Group(full_dot, plus_symbol, half_dot, minus_symbol, black_box)
        label_1_5e = TexText(r"$+1.5e$", font_size=28).set_color(RED_C).shift(3*RIGHT + 0.4*RIGHT + 0.6*DOWN)
        
        # Big red X over the invalid charge
        invalid_x = TexText(r"$\times$", font_size=60).set_color(RED).shift(3*RIGHT + 0.4*RIGHT)
        
        self.play(FadeIn(charge_1_5e), FadeInByLetter(label_1_5e))
        self.wait(1)
        self.play(FadeIn(invalid_x))
        self.wait(1)
        
        # Clear examples
        self.play(FadeOut(example_2e), FadeOut(example_3e),
                  FadeOut(charge_1_5e), FadeOutByLetter(label_1_5e), FadeOut(invalid_x),
                  FadeOutByLetter(valid_examples), FadeOutByLetter(invalid_text))
        
        # Show reason - discrete particles (clear previous text first)
        self.play(FadeOutByLetter(discrete_text))
        reason_text = TexText(r"Carried by discrete particles", font_size=36).set_color(WHITE)
        # self.play(FadeInByLetter(reason_text))
        
        # Show electron and proton
        electron = GlowDot(radius=0.25, color=BLUE_C, glow_factor=2.5).shift(2*LEFT)
        electron_symbol = TexText(r"-", font_size=32).set_color(WHITE).shift(2*LEFT)
        electron_unit = Group(electron, electron_symbol)
        electron_label = TexText(r"Electron: $-e$", font_size=28).set_color(BLUE_A).shift(2*LEFT + 0.8*DOWN)
        
        proton = GlowDot(radius=0.25, color=RED_C, glow_factor=2.5).shift(2*RIGHT)
        proton_symbol = TexText(r"+", font_size=32).set_color(WHITE).shift(2*RIGHT)
        proton_unit = Group(proton, proton_symbol)
        proton_label = TexText(r"Proton: $+e$", font_size=28).set_color(RED_A).shift(2*RIGHT + 0.8*DOWN)
        
        self.play(FadeIn(electron_unit), FadeIn(proton_unit))
        self.play(FadeInByLetter(electron_label), FadeInByLetter(proton_label))
        self.wait(3)
        
        # Clear particles and reason
        self.play(FadeOut(electron_unit), FadeOut(proton_unit),
                  FadeOutByLetter(electron_label), FadeOutByLetter(proton_label)
                  )
        
        # Scale problem - stacked text properly
        scale_text = TexText(r"Everyday objects: $\sim 10^{23}$ atoms", font_size=36).set_color(WHITE).shift(2*UP)
        impractical_text = TexText(r"$\Rightarrow$ Impractical to count electrons", font_size=32).set_color(RED_A).shift(1.5*UP)
        solution_text = TexText(r"Solution: Coulombs", font_size=40).set_color_by_gradient(BLUE, GREEN).shift(0.5*UP)
        
        self.play(FadeInByLetter(scale_text))
        self.wait(4)
        self.play(FadeInByLetter(impractical_text))
        self.wait(4)
        self.play(FadeInByLetter(solution_text))
        self.wait(7.5)
        
        # Show conversion - better positioned
        conversion_text = TexText(r"$1$ C $\approx 6.24 \times 10^{18}$ $e$", font_size=32).set_color(GOLD)
        
        self.play(FadeInByLetter(conversion_text))
        self.wait(2)
        # self.play(FadeInByLetter(reverse_conversion))
        self.wait(3)
        
        # Clear all text
        self.play(FadeOutByLetter(scale_text), FadeOutByLetter(impractical_text),
                  FadeOutByLetter(solution_text), FadeOutByLetter(conversion_text),
                  )
        
        # Two perspectives - properly aligned and captioned
        perspective_text = TexText(r"Two perspectives:", font_size=36).set_color(WHITE).shift(2*UP)
        self.play(FadeInByLetter(perspective_text))
        
        # Macroscopic vs atomic - properly aligned
        macro_text = TexText(r"Macroscopic view: C", font_size=32).set_color(GREEN_A).shift(0.5*UP + 3*LEFT)
        atomic_text = TexText(r"Atomic view: $e$", font_size=32).set_color(BLUE_A).shift(0.5*UP + 3*RIGHT)
        
        # Continuous representation - like a charged capacitor plate
        continuous_bar = Rectangle(width=4, height=0.8, fill_opacity=0.8, stroke_width=2, stroke_color=WHITE)
        continuous_bar.set_color_by_gradient(RED, BLUE)
        continuous_bar.shift(0.5*DOWN + 3*LEFT)
        continuous_caption = TexText(r"Continuous distribution", font_size=24).set_color(WHITE).shift(1.2*DOWN + 3*LEFT)
        
        # Discrete representation - individual charge carriers
        discrete_dots = Group()
        for i in range(15):
            dot = GlowDot(radius=0.08, color=BLUE_C if i % 2 == 0 else RED_C, glow_factor=1.5)
            symbol = TexText(r"-" if i % 2 == 0 else "+", font_size=12).set_color(WHITE)
            charge_unit = Group(dot, symbol)
            charge_unit.shift(1.5*RIGHT + 3*RIGHT + (i % 5)*0.3*RIGHT + (i // 5)*0.3*UP)
            discrete_dots.add(charge_unit)
        discrete_dots.shift(0.7*DOWN + 2.1*LEFT)
        discrete_caption = TexText(r"Individual charges", font_size=24).set_color(WHITE).shift(1.2*DOWN + 3*RIGHT)
        reverse_conversion = TexText(r"($1$ $e$ $\approx 1.6 \times 10^{-19}$ C)", font_size=32).shift(2*DOWN).set_color(YELLOW)

        self.play(FadeInByLetter(macro_text), FadeInByLetter(atomic_text))
        self.play(FadeIn(continuous_bar), FadeIn(discrete_dots))
        self.play(FadeInByLetter(continuous_caption), FadeInByLetter(discrete_caption))
        self.wait(13)
        self.play(FadeInByLetter(reverse_conversion))
        self.wait(4)
        # Final cleanup - remove everything
        self.play(FadeOutByLetter(title), FadeOutByLetter(perspective_text),
                  FadeOutByLetter(macro_text), FadeOutByLetter(atomic_text),
                  FadeOut(continuous_bar), FadeOut(discrete_dots),
                  FadeOutByLetter(continuous_caption), FadeOutByLetter(discrete_caption), FadeOutByLetter(reverse_conversion))
        self.wait(1)


class ConductorsInsulators(InteractiveScene):
    def construct(self):

        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_1_charge_revamp/audio/scene6.mp3')

        # Create improved nuclei and electrons using GlowDots like previous scenes
        def create_nucleus():
            # Create a compact nucleus with overlapping protons and neutrons
            nucleus_core = GlowDot(radius=0.15, color=RED_C, glow_factor=2.0)
            # Add tightly packed protons and neutrons
            proton1 = GlowDot(radius=0.05, color=RED_C, glow_factor=1.5).shift(0.06*UP + 0.04*LEFT)
            proton2 = GlowDot(radius=0.05, color=RED_C, glow_factor=1.5).shift(0.06*DOWN + 0.04*RIGHT)
            proton3 = GlowDot(radius=0.05, color=RED_C, glow_factor=1.5).shift(0.04*UP + 0.06*RIGHT)
            neutron1 = GlowDot(radius=0.05, color=GREEN_C, glow_factor=1.5).shift(0.06*UP + 0.04*RIGHT)
            neutron2 = GlowDot(radius=0.05, color=GREEN_C, glow_factor=1.5).shift(0.06*DOWN + 0.04*LEFT)
            neutron3 = GlowDot(radius=0.05, color=GREEN_C, glow_factor=1.5).shift(0.04*DOWN + 0.06*LEFT)
            return Group(nucleus_core, proton1, proton2, proton3, neutron1, neutron2, neutron3)

        def create_electron():
            electron_dot = GlowDot(radius=0.08, color=BLUE_C, glow_factor=2.5)
            electron_symbol = TexText(r"-", font_size=16).set_color(WHITE)
            return Group(electron_dot, electron_symbol)

        # Create smaller material boundary that fills better
        material_boundary = RoundedRectangle(
            width=8, height=5, 
            fill_opacity=0.15, fill_color=GREY_B,
            stroke_color=GREY_A, stroke_width=3,
            corner_radius=0.2
        )
        material_boundary.move_to(ORIGIN).shift(0.3*DOWN)

        # Store material boundaries for electron movement
        self.material_left = material_boundary.get_left()[0] + 0.2
        self.material_right = material_boundary.get_right()[0] - 0.2
        self.material_top = material_boundary.get_top()[1] - 0.2
        self.material_bottom = material_boundary.get_bottom()[1] + 0.2

        # Initialize arrays for tracking particles and movement state
        self.electrons = []
        self.electron_start_positions = []
        self.electron_movement_enabled = False
        self.conductor_mode = False
        nuclei = Group()

        # Create atomic lattice that fills the space better
        rows = 5
        cols = 8
        spacing = 0.9
        electrons_per_atom = 4  # More electrons per atom

        for i in range(rows):
            for j in range(cols):
                base_pos = RIGHT * j * spacing + DOWN * i * spacing
                
                # Create nucleus at lattice position
                nucleus = create_nucleus()
                nucleus.move_to(base_pos)
                nuclei.add(nucleus)
                
                # Create electrons closer to nuclei
                for k in range(electrons_per_atom):
                    electron = create_electron()
                    # Different positions for multiple electrons, closer to nucleus
                    offset_angle = k * TAU / electrons_per_atom
                    offset = 0.2 * np.array([np.cos(offset_angle), np.sin(offset_angle), 0])
                    electron_pos = base_pos + offset
                    electron.move_to(electron_pos)
                    
                    self.electrons.append(electron)

        # Group all particles and center them better in the material
        all_atoms = Group(nuclei, *self.electrons)
        all_atoms.move_to(material_boundary.get_center())
        
        # Store final electron start positions after centering
        self.electron_start_positions = []
        for electron in self.electrons:
            pos = electron.get_center()
            # Ensure positions are within material bounds
            pos[0] = max(self.material_left, min(self.material_right, pos[0]))
            pos[1] = max(self.material_bottom, min(self.material_top, pos[1]))
            electron.move_to(pos)
            # Store a copy of the position
            self.electron_start_positions.append(np.array([pos[0], pos[1], pos[2]]))

        # Set up continuous electron movement system
        def setup_electron_updaters():
            for electron in self.electrons:
                def create_updater(e):
                    def electron_updater(mob, dt):
                        if self.electron_movement_enabled:
                            # Different movement based on conductor vs insulator mode
                            if self.conductor_mode:
                                drift_strength = 0.8  # Stronger movement for conductor
                            else:
                                drift_strength = 0.3  # Subtle movement for insulator
                            
                            # Random drift
                            dx = drift_strength * dt * (random.random() - 0.5)
                            dy = drift_strength * dt * (random.random() - 0.5)
                            new_pos = mob.get_center() + np.array([dx, dy, 0])
                            
                            # Keep within material boundaries
                            if (self.material_left < new_pos[0] < self.material_right and 
                                self.material_bottom < new_pos[1] < self.material_top):
                                mob.shift(np.array([dx, dy, 0]))
                    return electron_updater
                electron.add_updater(create_updater(electron))
        
        setup_electron_updaters()

        # Create smaller legend/key positioned to avoid text overlap
        legend_bg = Rectangle(width=2, height=1.2, fill_color=BLACK, fill_opacity=0.8, stroke_color=WHITE, stroke_width=2)
        legend_bg.to_corner(UL, buff=0.3)
        
        # Legend items - smaller and more compact
        nucleus_example = create_nucleus().scale(0.6)
        nucleus_example.move_to(legend_bg.get_center() + 0.2*UP + 0.4*LEFT)
        nucleus_label = TexText(r"Nucleus", font_size=16).set_color(WHITE)
        nucleus_label.next_to(nucleus_example, RIGHT, buff=0.1)
        
        electron_example = create_electron().scale(0.6)
        electron_example.move_to(legend_bg.get_center() + 0.2*DOWN + 0.4*LEFT)
        electron_label = TexText(r"Electron", font_size=16).set_color(WHITE)
        electron_label.next_to(electron_example, RIGHT, buff=0.1)
        
        legend = Group(legend_bg, nucleus_example, nucleus_label, electron_example, electron_label)
        scale = TexText(r"(not to scale)", font_size=24).set_color(WHITE).next_to(material_boundary,DOWN)

        # Add material boundary, atoms, and legend
        self.play(DrawBorderThenFill(material_boundary))
        self.play(FadeIn(all_atoms))
        self.play(FadeIn(legend),FadeInByLetter(scale))
        
        # Introduction - "Let's look a little closer at some everyday solid materials"
        intro_text = TexText(r"Solids", font_size=44).set_color_by_gradient(BLUE_A, TEAL_A)
        intro_text.to_edge(UP, buff=0.5)
        self.play(FadeInByLetter(intro_text))
        self.wait(6)
        
        # Clear intro text
        self.play(FadeOutByLetter(intro_text))
        
        # "Some solids, known as insulators, don't allow electrons to move freely"
        insulator_text = TexText(r"Insulator", font_size=48).set_color_by_gradient(RED_A, ORANGE)
        insulator_text.to_edge(UP, buff=0.8)
        
        electron_restriction_text = TexText(r"Electrons cannot move freely", font_size=32).set_color(RED_A)
        electron_restriction_text.next_to(insulator_text, DOWN, buff=0.3)
        
        self.play(FadeInByLetter(insulator_text))
        self.play(FadeInByLetter(electron_restriction_text))
        self.wait(3)
        
        # "while others known as conductors, do"
        conductor_text = TexText(r"Conductor", font_size=48).set_color_by_gradient(BLUE_A, GREEN)
        conductor_text.to_edge(UP, buff=0.8)
        
        electron_freedom_text = TexText(r"Electrons can move freely", font_size=32).set_color(GREEN_A)
        electron_freedom_text.next_to(conductor_text, DOWN, buff=0.3)
        
        self.play(ReplacementTransform(insulator_text, conductor_text),ReplacementTransform(electron_restriction_text, electron_freedom_text))

        # "Most electronic devices are made primarily from conductors, where charges are free to move"
        # Start continuous electron movement for conductors
        self.electron_movement_enabled = True
        self.conductor_mode = True
        self.wait(7)  # Let electrons move freely while narration continues

        # "Examples of conductors include copper and aluminium"
        copper_text = TexText(r"Copper", font_size=32).set_color(GOLD_B)
        copper_text.next_to(material_boundary, UP, buff=0.3).shift(2*LEFT)
        
        aluminium_text = TexText(r"Aluminium", font_size=32).set_color(GREY_A)
        aluminium_text.next_to(material_boundary, UP, buff=0.3).shift(2*RIGHT)
        
        # Electrons continue moving in background during text changes
        self.play(FadeOutByLetter(electron_freedom_text))
        self.play(FadeInByLetter(copper_text), FadeInByLetter(aluminium_text))
        
        # Continue showing conductor examples with background movement
        self.wait(3)  # Electrons keep moving continuously

        # "while insulators include things like wood or rubber"
        wood_text = TexText(r"Wood", font_size=32).set_color(LIGHT_BROWN)
        wood_text.next_to(material_boundary, UP, buff=0.3).shift(2*LEFT)
        
        rubber_text = TexText(r"Rubber", font_size=32).set_color(PURPLE_A)
        rubber_text.next_to(material_boundary, UP, buff=0.3).shift(2*RIGHT)

        insulator_text2 = TexText(r"Insulator", font_size=48).set_color_by_gradient(RED_A, ORANGE)
        insulator_text2.to_edge(UP, buff=0.8)

        # Electrons continue moving in background during text transition
        self.play(
            ReplacementTransform(conductor_text, insulator_text2),
            ReplacementTransform(copper_text, wood_text), 
            ReplacementTransform(aluminium_text, rubber_text),
            run_time=0.8
        )
        
        # Now disable movement and snap electrons back to original positions for insulator
        self.electron_movement_enabled = False  # Stop continuous movement
        self.conductor_mode = False
        
        # Create animations to snap electrons back to original positions
        electron_reset_animations = []
        for i, electron in enumerate(self.electrons):
            if i < len(self.electron_start_positions):
                original_pos = self.electron_start_positions[i]
                electron_reset_animations.append(electron.animate.move_to(original_pos))
        
        # Snap electrons back to original positions
        if electron_reset_animations:
            self.play(
                AnimationGroup(*electron_reset_animations, lag_ratio=0),
                run_time=0.5
            )
        
        # Keep electrons fixed during insulator phase (no movement)
        self.wait(3)

        # "In this course—we'll mostly focus on conductors"
        conductor_focus_text = TexText(r"Course focus: Conductors", font_size=48).set_color_by_gradient(BLUE_A, GREEN)
        conductor_focus_text.to_edge(UP, buff=0.8)
        
        self.play(FadeOutByLetter(wood_text), FadeOutByLetter(rubber_text))
        self.play(ReplacementTransform(insulator_text2, conductor_focus_text))

        # Return to conductor mode - enable movement again
        self.electron_movement_enabled = True
        self.conductor_mode = True
        self.wait(13)  # Show final conductor movement demonstration

        # Clean up - disable movement before fadeout
        self.electron_movement_enabled = False
        self.play(UnDrawBorderThenFadeFill(material_boundary), FadeOut(all_atoms), FadeOut(legend),
                  FadeOutByLetter(conductor_focus_text),FadeOutByLetter(scale))
        self.wait(1)


        


class ReturnToAmber(InteractiveScene):
    def construct(self):
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_1_charge_revamp/audio/scene7.mp3')

        # "Let's go back to the experiment we mentioned at the start"
        intro_text = TexText(r"Rubbing fur on amber", font_size=48).set_color_by_gradient(GOLD_A, GOLD_C)
        intro_text.to_edge(UP, buff=0.5)
        self.play(FadeInByLetter(intro_text))
        self.wait(2)

        # Amber and fur styled exactly like WhatIsCharge scene
        amber_shape = RoundedRectangle(height=8, width=5, fill_opacity=0.9, stroke_color=GOLD_D, stroke_width=3, corner_radius=0.3)
        amber_shape.set_color_by_gradient(GOLD_D, GOLD_E, GOLD_C).shift(5*LEFT)
        
        amber_text = TexText(r"Amber", font_size=44).set_color(GOLD_A).shift(5*LEFT)
        amber = Group(amber_shape, amber_text)

        # Fur styled exactly like WhatIsCharge scene  
        fur_base = RoundedRectangle(height=4, width=4, fill_color=LIGHT_BROWN, stroke_color=GREY_B, stroke_width=2, fill_opacity=0.6, corner_radius=0.2)
        fur_base.shift(0.5*LEFT)
        
        # Add fur texture exactly like WhatIsCharge
        fur_strands = Group()
        for i in range(20):
            for j in range(20):
                if np.random.random() > 0.4:
                    strand = Line(
                        start=np.array([-1.8 + i*0.18, -1.8 + j*0.18, 0]),
                        end=np.array([-1.8 + i*0.18 + 0.03*np.random.randn(), -1.8 + j*0.18 + 0.08, 0]),
                        stroke_color=DARK_BROWN,
                        stroke_width=2
                    )
                    strand.shift(0.5*LEFT)
                    fur_strands.add(strand)
        
        fur_text = TexText(r"Fur", font_size=44).set_color(WHITE).shift(0.5*LEFT)
        fur = Group(fur_base, fur_strands, fur_text)

        self.play(FadeOutByLetter(intro_text))
        self.play(FadeIn(amber), FadeIn(fur))
        
        # Rubbing animation exactly like WhatIsCharge
        self.play(fur.animate.shift(1.5*UP), run_time=0.5)
        self.play(fur.animate.shift(3*DOWN), run_time=0.5)
        self.play(fur.animate.shift(3*UP), run_time=0.5)
        self.play(fur.animate.shift(3*DOWN), run_time=0.5)
        self.play(fur.animate.shift(3*UP), run_time=0.5)
        self.play(fur.animate.shift(1.5*DOWN), run_time=0.5)
        self.wait(1)

        # "try to understand what is really going on when we rub fur on tree amber"
        explanation_text = TexText(r"What really happens when we rub?", font_size=36).set_color(WHITE)
        explanation_text.to_edge(UP, buff=0.5)
        # self.play(FadeInByLetter(explanation_text))
        self.wait(1)

        # "It turns out that all this time we were manipulating electrons without even knowing it"
        revelation_text = TexText(r"We were manipulating electrons!", font_size=36).set_color_by_gradient(BLUE_A, BLUE_C)
        revelation_text.next_to(explanation_text, DOWN, buff=0.5)
        # self.play(FadeInByLetter(revelation_text))

        # Clear previous content first to avoid overlap
        # self.play(FadeOutByLetter(explanation_text), FadeOutByLetter(revelation_text))
        self.play(FadeOut(amber), FadeOut(fur))

        # Create charge visualization using exact nucleus model from ConductorsInsulators
        def create_nucleus():
            # Create a compact nucleus with overlapping protons and neutrons
            nucleus_core = GlowDot(radius=0.15, color=RED_C, glow_factor=2.0)
            # Add tightly packed protons and neutrons
            proton1 = GlowDot(radius=0.05, color=RED_C, glow_factor=1.5).shift(0.06*UP + 0.04*LEFT)
            proton2 = GlowDot(radius=0.05, color=RED_C, glow_factor=1.5).shift(0.06*DOWN + 0.04*RIGHT)
            proton3 = GlowDot(radius=0.05, color=RED_C, glow_factor=1.5).shift(0.04*UP + 0.06*RIGHT)
            neutron1 = GlowDot(radius=0.05, color=GREEN_C, glow_factor=1.5).shift(0.06*UP + 0.04*RIGHT)
            neutron2 = GlowDot(radius=0.05, color=GREEN_C, glow_factor=1.5).shift(0.06*DOWN + 0.04*LEFT)
            neutron3 = GlowDot(radius=0.05, color=GREEN_C, glow_factor=1.5).shift(0.04*DOWN + 0.06*LEFT)
            return Group(nucleus_core, proton1, proton2, proton3, neutron1, neutron2, neutron3)

        def create_electron():
            return GlowDot(radius=0.08, color=BLUE_D, glow_factor=2.5)

        # Grid origins - positioned to fill overlays completely
        amber_origin = 4.5*LEFT      # Center of amber overlay
        fur_origin = 4*RIGHT       # Center of fur overlay  
        offset = UP * 0.3 + RIGHT * 0.3

        def create_charge_grid(origin, rows, cols, offset):
            electrons = [[None for _ in range(cols)] for _ in range(rows)]
            nuclei = Group()
            
            spacing = 0.4  # Tighter spacing to fill overlays

            for i in range(rows):
                for j in range(cols):
                    base_pos = origin + RIGHT * (j - cols//2) * spacing + DOWN * (i - rows//2) * spacing
                    nucleus = create_nucleus().move_to(base_pos)
                    electron = create_electron().move_to(base_pos + offset)
                    nuclei.add(nucleus)
                    electrons[i][j] = electron
            
            return nuclei, electrons

        # Create larger grids to completely fill their overlay areas  
        # For 8×10 overlays with 0.4 spacing: need 21 cols (8/0.4+1) and 26 rows (10/0.4+1)
        nucleiAmber, electronsAmber = create_charge_grid(amber_origin, rows=26, cols=21, offset=UP * 0.1 + RIGHT * 0.1)
        nucleiFur, electronsFur = create_charge_grid(fur_origin, rows=26, cols=21, offset=UP * 0.2 + RIGHT * 0.2)

        flat_electronsAmber = [e for row in electronsAmber for e in row]
        flat_electronsFur = [e for row in electronsFur for e in row]
        columnsFur = list(zip(*electronsFur))

        # Make overlays touch but not overlap
        amber_overlay = Rectangle(width=8, height=10, fill_color=GOLD_C, fill_opacity=0.25, stroke_width=0)
        amber_overlay.shift(4.25*LEFT)  # Center at x = -4, spans from -8 to 0
        
        fur_overlay = Rectangle(width=8, height=10, fill_color=DARK_BROWN, fill_opacity=0.25, stroke_width=0)
        fur_overlay.shift(3.75*RIGHT)   # Center at x = 4, spans from 0 to 8 (touching amber)
        
        # Position captions at overlay centers
        amber_caption = TexText(r"Amber", font_size=48).set_color(GOLD_A).shift(4*LEFT + 2.5*UP)
        fur_caption = TexText(r"Fur", font_size=48).set_color(LIGHT_BROWN).shift(3.5*RIGHT + 2.5*UP)
        
        # Show atomic arrays - amber and fur both visible now
        self.play(FadeIn(nucleiAmber), *[FadeIn(e) for e in flat_electronsAmber],run_time=0.5)
        self.play(FadeIn(nucleiFur), *[FadeIn(e) for e in flat_electronsFur],run_time=0.5)
        self.play(FadeIn(amber_overlay), FadeIn(fur_overlay),FadeInByLetter(amber_caption), FadeInByLetter(fur_caption))
        self.wait(1)

        # Remove captions for cleaner scraping animation
        self.play(FadeOutByLetter(amber_caption), FadeOutByLetter(fur_caption))

        # Set up oscillation exactly like original - significant movement
        osc = ValueTracker(0)
        num_cols = len(columnsFur)
        frozen_flags = [False] * num_cols

        # Store electrons that will transfer to amber surface
        transferred_electrons = Group()
        
        # Add updaters for realistic movement - oscillation + leftward drift
        for col_idx, column in enumerate(columnsFur):
            for row_idx, electron in enumerate(column):
                def updater(e, col_idx=col_idx, row_idx=row_idx):
                    if not frozen_flags[col_idx]:
                        # Significant oscillation (0.5 for more dramatic effect) + leftward scraping
                        e.move_to(e.get_center() + 0.5 * np.sin(osc.get_value()) * UP + 0.008 * LEFT)
                        
                        # Mark surface electrons for transfer (leftmost columns, some electrons)
                        if col_idx == 0 and row_idx % 3 == 0 and e not in transferred_electrons:
                            # If electron has moved far enough left, transfer it to amber surface
                            if e.get_center()[0] < 0.5:  # Crossed toward amber boundary
                                transferred_electrons.add(e)
                                # Move to amber surface position (at the boundary between materials)
                                amber_surface_x = 0.1  # Just into amber side at boundary
                                target_y = e.get_center()[1] + np.random.uniform(-0.2, 0.2)
                                e.move_to([amber_surface_x, target_y, 0])
                                
                electron.add_updater(updater)

        # Fur atoms oscillate significantly
        nucleiFur.add_updater(lambda m: m.shift(0.5 * np.sin(osc.get_value()) * UP))

        # Start scraping with significant oscillation - 9 cycles
        for i in range(5):
            self.play(osc.animate.set_value(2*TAU * (i + 1)), run_time=0.7, rate_func=linear)

        # Progressively freeze columns as electrons transfer
        frozen_flags[0] = True        
        for i in range(3):
            self.play(osc.animate.increment_value(2*TAU), run_time=0.7, rate_func=linear)

        frozen_flags[1] = True
        for i in range(1):
            self.play(osc.animate.increment_value(2*TAU), run_time=0.7, rate_func=linear)

        frozen_flags = [True] * num_cols  # Stop all movement

        # Clear all updaters to stop electron movement during fade out
        for electron in flat_electronsFur:
            electron.clear_updaters()
        for electron in flat_electronsAmber:
            electron.clear_updaters()

        # Clean up - keep transferred electrons visible on amber surface
        cols_to_keep = [0, 1, 2]
        electrons_to_fade = [
            row[j] for row in electronsFur for j in range(len(row)) 
            if j not in cols_to_keep and row[j] not in transferred_electrons
        ]

        self.play(FadeOut(nucleiFur), *[FadeOut(e) for e in electrons_to_fade], FadeOut(fur_overlay))
        self.wait(1)
        
        # Fade most atoms but keep transferred electrons visible
        remaining_fur_electrons = [
            row[j] for row in electronsFur for j in cols_to_keep 
            if row[j] not in transferred_electrons
        ]
        
        self.play(
            FadeOut(nucleiAmber), FadeOut(amber_overlay),
            *[FadeOut(e) for row in electronsAmber for e in row],
            *[FadeOut(e) for e in remaining_fur_electrons],
            *[FadeOut(e) for e in transferred_electrons],  # Also fade out transferred electrons
        )
        # All electrons now removed

        # Return to macroscopic view with proper gradient like original
        # Create amber with gradient overlay exactly like original
        amber_base = Rectangle(fill_color=GOLD_C, width=5, height=8, fill_opacity=1, stroke_width=0).shift(5*LEFT)
        
        def create_horizontal_gradient(width, height, left_color, right_color, resolution=100):
            bars = Group()
            for i in range(resolution):
                alpha = i / (resolution - 1)
                color = interpolate_color(right_color, left_color, alpha)  # Note: right → left
                bar = Rectangle(
                    width=width / resolution,
                    height=height,
                    fill_color=color,
                    fill_opacity=1,
                    stroke_width=0
                )
                bar.move_to(LEFT * (width / 2) + RIGHT * (width * (i + 0.5) / resolution))
                bars.add(bar)
            return bars
        
        # Create gradient overlay showing electron accumulation
        gradient_overlay = create_horizontal_gradient(
            width=5,  # match amber width
            height=8, # match amber height
            left_color=BLUE_D,  # Blue on the left (where rubbed)
            right_color=GOLD_C,  # Gold on the right
            resolution=100
        ).shift(5*LEFT)  # match amber position

        # Add minus signs to show negative charge
        minuses = Group(*[TexText(r"-", font_size=48).set_color(BLUE_A) for _ in range(11)])
        minuses.arrange(DOWN, buff=0.6).shift(2.8*LEFT)

        charged_amber_text = TexText(r"Amber", font_size=44).set_color(GOLD_A).shift(5*LEFT)
        charged_amber = Group(amber_base, gradient_overlay, minuses, charged_amber_text)

        # Simple fur without random rectangles - just the base shape
        final_fur_base = RoundedRectangle(height=4, width=4, fill_color=LIGHT_BROWN, stroke_color=GREY_B, stroke_width=2, fill_opacity=0.6, corner_radius=0.2)
        final_fur_base.shift(0.5*LEFT)
        
        final_fur_strands = Group()
        for i in range(20):
            for j in range(20):
                if np.random.random() > 0.4:
                    strand = Line(
                        start=np.array([-1.8 + i*0.18, -1.8 + j*0.18, 0]),
                        end=np.array([-1.8 + i*0.18 + 0.03*np.random.randn(), -1.8 + j*0.18 + 0.08, 0]),
                        stroke_color=DARK_BROWN,
                        stroke_width=2
                    )
                    strand.shift(0.5*LEFT)
                    final_fur_strands.add(strand)
        
        final_fur_text = TexText(r"Fur", font_size=44).set_color(WHITE).shift(0.5*LEFT)
        final_fur = Group(final_fur_base, final_fur_strands, final_fur_text)

        self.play(FadeIn(charged_amber))
        self.wait(1)

        # "As a result, the amber attracts small neutrally charged objects, which is why they stick to it"
        attraction_text = TexText(r"Amber attracts neutral objects", font_size=36).set_color_by_gradient(GOLD_A, WHITE)
        attraction_text.to_edge(UP, buff=0.5)
        # self.play(FadeInByLetter(attraction_text))

        # Create neutral objects with proper green glow like original
        def add_gradient_glow(shape, base_color, layers=5, scale_factor=2, gradient_strips=20):
            glows = Group()
            
            for i in range(layers):
                opacity = 0.15 * (1 - i / layers)  # Decreasing opacity
                scale = 1 + (i + 1) * (scale_factor - 1) / layers  # Increasing size
                
                # Create the scaled reference shape to get dimensions
                scaled_shape = shape.copy().scale(scale)
                left_bound = scaled_shape.get_left()[0]
                right_bound = scaled_shape.get_right()[0]
                top_bound = scaled_shape.get_top()[1]
                bottom_bound = scaled_shape.get_bottom()[1]
                
                width = right_bound - left_bound
                height = top_bound - bottom_bound
                strip_width = width / gradient_strips
                
                # Create gradient strips from left (red) to right (blue)
                for j in range(gradient_strips):
                    # Calculate position and color for this strip
                    strip_x = left_bound + (j + 0.5) * strip_width
                    strip_center = [strip_x, (top_bound + bottom_bound) / 2, 0]
                    
                    # Interpolate color from red (left) to blue (right)
                    t = j / (gradient_strips - 1)  # 0 to 1 from left to right
                    fade_red = interpolate_color(RED, WHITE, 0.3)  # Faded red
                    fade_blue = interpolate_color(BLUE, WHITE, 0.3)  # Faded blue
                    strip_color = interpolate_color(fade_red, fade_blue, t)
                    
                    # Create a thin rectangle for this strip
                    strip = Rectangle(
                        width=strip_width * 1.2,  # Slight overlap to avoid gaps
                        height=height * 1.2,      # Slightly taller to ensure coverage
                        fill_color=strip_color,
                        fill_opacity=opacity,
                        stroke_width=0
                    ).move_to(strip_center)
                    
                    glows.add(strip)
            
            shape.set_fill(base_color)  # Reset the fill color of the original shape
            return glows

        # Object 1: Paper - exactly like original with green glow
        Object1block = Rectangle(height=0.3, width=0.5, fill_color=GREY_C, stroke_width=0, fill_opacity=0.75)
        Object1glow = add_gradient_glow(Object1block, GREY_C)
        Object1text = TexText(r"Paper", font_size=32).next_to(Object1block, RIGHT)
        Object1 = Group(Object1glow, Object1block, Object1text).shift(DOWN * 5 + RIGHT)

        # Object 2: Dust - exactly like original with green glow
        Object2block = Circle(radius=0.3, fill_color=GREY_B, stroke_width=0, fill_opacity=0.75)
        Object2glow = add_gradient_glow(Object2block, GREY_B)
        Object2text = TexText(r"Dust", font_size=32).next_to(Object2block, RIGHT)
        Object2 = Group(Object2glow, Object2block, Object2text).shift(5 * UP + RIGHT)

        # Object 3: Hair - exactly like original with green glow
        Object3block = Rectangle(height=0.7, width=0.1, fill_color=LIGHT_BROWN, stroke_width=0, fill_opacity=0.75)
        Object3glow = add_gradient_glow(Object3block, LIGHT_BROWN)
        Object3text = TexText(r"Hair", font_size=32).next_to(Object3block, RIGHT)
        Object3 = Group(Object3glow, Object3block, Object3text).shift(RIGHT * 7.5)

        # Show objects appearing
        self.play(FadeIn(Object1), FadeIn(Object2), FadeIn(Object3))
        self.wait(1)

        # Objects move to amber surface and rest there
        self.play(
            Object1.animate.shift(3*UP + 3.25*LEFT),
            Object2.animate.shift(3*DOWN + 3.2*LEFT),  
            Object3.animate.shift(9.95*LEFT),
            rate_func=linear,
            run_time=3
        )
        self.wait(4)


        # Clear attraction demo
        self.play(FadeOut(Object1), FadeOut(Object2), FadeOut(Object3))
                  # FadeOutByLetter(attraction_text))

        # "Now you might be wondering why electrons move from the fur to the amber and not the other way round"
        why_text = TexText(r"Why not the other way around?", font_size=36).set_color(WHITE)
        why_text.to_edge(UP, buff=0.5).shift(1.5*RIGHT)
        self.play(FadeInByLetter(why_text))
        self.wait(5)

        # "The answer is that amber can hold on to electrons more easily than fur can"
        answer_text = TexText(r"$\Rightarrow$ Amber holds electrons more strongly", font_size=32).set_color_by_gradient(GOLD_A, BLUE_A)
        answer_text.next_to(why_text, DOWN, buff=0.5)
        self.play(FadeInByLetter(answer_text))
        self.wait(5)

        # "In other words, the amber has a higher electron affinity than fur"
        affinity_text = TexText(r"Electron affinity", font_size=32).shift(1.5*RIGHT).set_color(BLUE_A)
        affinity_comparison = TexText(r"Amber > Fur", font_size=40).set_color_by_gradient(GOLD_A, LIGHT_BROWN)
        affinity_comparison.next_to(affinity_text, DOWN, buff=0.3)
        
        self.play(FadeInByLetter(affinity_text))
        self.play(FadeInByLetter(affinity_comparison))
        self.wait(4)

        # Clear for Greek etymology
        self.play(FadeOutByLetter(why_text), FadeOutByLetter(answer_text), 
                  FadeOutByLetter(affinity_text), FadeOutByLetter(affinity_comparison))

        # "By the way, amber translates to elektron in ancient Greek"
        greek_intro = TexText(r"Etymology:", font_size=36).set_color_by_gradient(GOLD_A, GOLD_C)
        greek_intro.shift(1*UP+1.5*RIGHT)

        amber_greek = TexText(r"Amber", font_size=40).set_color(GOLD_A)
        arrow = TexText(r"$\Leftrightarrow$", font_size=40).set_color(WHITE).next_to(amber_greek,RIGHT,buff=0.5)
        elektron_greek = Text(r"ηλεκτρον", font_size=36).set_color_by_gradient(BLUE_A, BLUE_C).next_to(arrow,RIGHT,buff=0.5)
        elektron_english = TexText(r"(elektron)", font_size=32).set_color(GREY_A).next_to(elektron_greek, DOWN)

        self.play(FadeInByLetter(greek_intro))
        self.play(FadeInByLetter(amber_greek), FadeIn(arrow), FadeInByLetter(elektron_greek))
        self.play(FadeInByLetter(elektron_english))
        self.wait(4)


        # "If you are curious about electron affinities, you can look up the triboelectric series"
        triboelectric_text = TexText(r"Triboelectric series:", font_size=32).set_color_by_gradient(BLUE_A, GREEN_A)
        triboelectric_text.shift(2*DOWN+1.5*RIGHT)
        info_text = TexText(r"List of electron affinities", font_size=28).set_color(WHITE)
        info_text.next_to(triboelectric_text, DOWN, buff=0.3)

        self.play(FadeInByLetter(triboelectric_text))
        self.play(FadeInByLetter(info_text))
        self.wait(18)


        # "This method of charging an object is more generally known as charging by friction"
        friction_title = TexText(r"Friction", font_size=52).set_color_by_gradient(RED_A, ORANGE)
        friction_title.to_edge(UP).shift(1*DOWN+1.5*RIGHT)
        friction_surround = SurroundingRectangle(friction_title).set_color_by_gradient(RED_A, ORANGE)

        self.play(FadeInByLetter(friction_title),DrawBorderThenFill(friction_surround))
        self.wait(5)

        self.play(FadeOutByLetter(friction_title),FadeOut(friction_surround),FadeOut(charged_amber),FadeOutByLetter(greek_intro), FadeOutByLetter(amber_greek), FadeOut(arrow), FadeOutByLetter(elektron_greek), FadeOutByLetter(elektron_english),FadeOutByLetter(triboelectric_text), FadeOutByLetter(info_text))
        

        # NEW SECTION: "There are other ways to charge objects as well"
        other_methods_text = TexText(r"Other charging methods:", font_size=40).set_color_by_gradient(PURPLE_A, PURPLE_C)
        other_methods_text.to_edge(UP, buff=0.5)
        self.play(FadeInByLetter(other_methods_text))
        self.wait(1)


        # Create charged rectangle with red tint and + signs filling to edges
        charged_rect = Rectangle(width=3, height=2, fill_color=RED_D, fill_opacity=0.8, 
                               stroke_color=RED_A, stroke_width=3).shift(2*UP + 3*LEFT)
        
        # Create initial + signs for charged rectangle (filling to edges)
        plus_signs_charged = Group()
        for i in range(5):  # 5 columns
            for j in range(4):  # 4 rows - filling to edges
                plus = TexText(r"+", font_size=20).set_color(RED_A)
                plus.move_to(charged_rect.get_center() + 
                           (i-2)*0.5*RIGHT + (j-1.5)*0.4*UP)
                plus_signs_charged.add(plus)
        
        # Create uncharged rectangle (neutral green initially)
        uncharged_rect = Rectangle(width=3, height=2, fill_color=GREEN_C, fill_opacity=0.4,
                                 stroke_color=GREEN_A, stroke_width=2).shift(2*UP + 3*RIGHT)
        
        # Add labels for the rectangles
        charged_label = TexText(r"Charged conductor", font_size=24).set_color(RED_A)
        charged_label.next_to(charged_rect, DOWN, buff=0.3)
        
        uncharged_label = TexText(r"Neutral conductor", font_size=24).set_color(GREEN_A)
        uncharged_label.next_to(uncharged_rect, DOWN, buff=0.3)
        
        # Create charge vs time graph
        axes = Axes(
            x_range=[0, 4, 1],
            y_range=[0, 10, 2],
            width=6,
            height=3,
            axis_config={"color": BLUE},
        ).shift(1.5*DOWN)
        
        # Graph labels
        # x_label = axes.get_x_axis_label(r"\text{Time} (s)", direction=DOWN, font_size=20)
        # y_label = axes.get_y_axis_label(r"\text{Charge} (\text{C})", direction=LEFT,font_size=20)
        # graph_title = TexText(r"Charge Distribution Over Time", font_size=20).next_to(axes, UP, buff=0.2)
        x_axis_label = TexText(r"Time ($s$)", font_size=20).next_to(axes,DOWN,buff=0.2).shift(2*RIGHT)
        y_axis_label = TexText(r"Charge (C)", font_size=20).next_to(axes,LEFT,buff=0.2).shift(1*UP)

        # Initial charge functions (before contact)
        def charged_initial(t):
            return 8
        
        def uncharged_initial(t):
            return 0
        
        def charged_after_contact(t):
            if t < 2:
                return 8
            else:
                return 4 + 4 * np.exp(-(t-2)*4)
        
        def uncharged_after_contact(t):
            if t < 2:
                return 0
            else:
                return 4 - 4 * np.exp(-(t-2)*4)
        
        # Create initial graphs (will be updated)
        charged_graph = axes.get_graph(charged_initial, x_range=[0, 2], color=RED)
        uncharged_graph = axes.get_graph(uncharged_initial, x_range=[0, 2], color=GREEN)
        
        # Graph legend
        legend_charged = TexText(r"Charged conductor", font_size=16).set_color(RED)
        legend_uncharged = TexText(r"Neutral conductor", font_size=16).set_color(GREEN)
        legend_group = Group(legend_charged, legend_uncharged).arrange(DOWN, buff=0.7)
        legend_group.next_to(axes, RIGHT, buff=0.3).shift(0.2*DOWN)

        # Show initial setup
        contact_title = TexText(r"Contact", font_size=52).set_color_by_gradient(RED_A, ORANGE)
        contact_title.to_edge(UP, buff=0.4)
        contact_surround = SurroundingRectangle(contact_title).set_color_by_gradient(RED_A, ORANGE)
        self.play(FadeOutByLetter(other_methods_text))
        self.play(
            FadeIn(charged_rect), FadeIn(plus_signs_charged),
            FadeIn(uncharged_rect), 
            FadeIn(charged_label), FadeIn(uncharged_label),
            FadeIn(axes), FadeIn(x_axis_label), FadeIn(y_axis_label),
            FadeIn(charged_graph), FadeIn(uncharged_graph), FadeIn(legend_group),
            FadeInByLetter(contact_title), DrawBorderThenFill(contact_surround)
        )
        # Move rectangles together until touching
        self.play(
            charged_rect.animate.shift(1.5*RIGHT),
            plus_signs_charged.animate.shift(1.5*RIGHT),
            charged_label.animate.shift(1.5*RIGHT),
            uncharged_rect.animate.shift(1.5*LEFT),
            uncharged_label.animate.shift(1.5*LEFT),
            run_time=2
        )

        # Separate the existing plus signs into those that stay and those that move
        signs_to_remove = Group()
        plus_signs_remaining = Group()
        
        # Define the alternating pattern: True = +, False = empty
        left_pattern = [
            [True, False, True, False, True],    # Row 1: +, _, +, _, +
            [False, True, False, True, False],   # Row 2: _, +, _, +, _
            [True, False, True, False, True],    # Row 3: +, _, +, _, +
            [False, True, False, True, False]    # Row 4: _, +, _, +, _
        ]
        
        # Process existing plus signs based on pattern
        sign_index = 0
        for i in range(5):  # 5 columns
            for j in range(4):  # 4 rows
                if sign_index < len(plus_signs_charged):
                    current_sign = plus_signs_charged[sign_index]
                    if left_pattern[j][i]:  # Keep the sign on left
                        plus_signs_remaining.add(current_sign)
                    else:  # Remove/transfer the sign
                        signs_to_remove.add(current_sign)
                sign_index += 1
        
        # Create intermediate rectangles for gradual color transition
        intermediate_rects_uncharged = []
        intermediate_rects_charged = []
        
        # Create 5 intermediate states for smooth transition
        for i in range(5):
            progress = (i + 1) / 5.0
            
            # Uncharged rectangle gradually becomes more red
            green_opacity = 0.4 * (1 - progress)
            red_opacity = 0.4 * progress
            intermediate_color = interpolate_color(GREEN_C, RED_D, progress)
            intermediate_stroke = interpolate_color(GREEN_A, RED_A, progress)
            
            rect_uncharged = Rectangle(width=3, height=2, fill_color=intermediate_color, 
                                     fill_opacity=0.4, stroke_color=intermediate_stroke, 
                                     stroke_width=2).move_to(uncharged_rect.get_center())
            intermediate_rects_uncharged.append(rect_uncharged)
            
            # Charged rectangle gradually becomes less opaque
            rect_charged = Rectangle(width=3, height=2, fill_color=RED_D, 
                                   fill_opacity=0.8 - 0.4 * progress,
                                   stroke_color=RED_A, stroke_width=2).move_to(charged_rect.get_center())
            intermediate_rects_charged.append(rect_charged)
        
        # Create new + signs for the originally uncharged rectangle (opposite pattern)
        plus_signs_right = Group()
        for i in range(5):  # 5 columns
            for j in range(4):  # 4 rows
                if not left_pattern[j][i]:  # Where left has empty, right has +
                    plus_right = TexText(r"+", font_size=20).set_color(RED_A)
                    plus_right.move_to(uncharged_rect.get_center() + 
                                     (i-2)*0.5*RIGHT + (j-1.5)*0.4*UP)
                    plus_signs_right.add(plus_right)

        # Update graph to show charge transfer
        full_charged_graph = axes.get_graph(charged_after_contact, x_range=[2, 4], color=RED)
        full_uncharged_graph = axes.get_graph(uncharged_after_contact, x_range=[2, 4], color=GREEN)
        
        # Animate gradual color transition and charge redistribution
        for i, (rect_uncharged, rect_charged) in enumerate(zip(intermediate_rects_uncharged, intermediate_rects_charged)):
            animations = [
                Transform(uncharged_rect, rect_uncharged),
                Transform(charged_rect, rect_charged),
            ]
            
            # Add plus signs gradually
            if i == 2:  # Halfway through, start showing some + signs on right
                partial_plus_right = Group()
                for j, plus in enumerate(plus_signs_right):
                    if j < len(plus_signs_right) // 2:
                        partial_plus_right.add(plus)
                animations.append(FadeIn(partial_plus_right))
                
            if i == 4:  # At the end, show all + signs and remove some from left
                animations.extend([
                    FadeOut(signs_to_remove),
                    FadeIn(plus_signs_right),
                    # FadeOut(charged_graph),
                    FadeIn(full_charged_graph),
                    # FadeOut(uncharged_graph), 
                    FadeIn(full_uncharged_graph),
                ])
            
            self.play(*animations, run_time=1)
        
        # Update labels to reflect new state
        new_charged_label = TexText(r"Partially charged", font_size=24).set_color(RED_A)
        new_charged_label.move_to(charged_label.get_center())
        
        new_uncharged_label = TexText(r"Partially charged", font_size=24).set_color(RED_A)
        new_uncharged_label.move_to(uncharged_label.get_center())
        
        self.play(
            Transform(charged_label, new_charged_label),
            Transform(uncharged_label, new_uncharged_label),
            run_time=0.5
        )
        
        # Move potential text up to avoid overlap with graph
        potential_text = TexText(r"$\Rightarrow$ Due to repulsion, charges naturally \\ spread out (potentials equalised)", font_size=26).next_to(uncharged_rect,RIGHT,buff=0.1).shift(0.5*UP)
        potential_text2 = TexText(r"(Also, when the charge build up is large \\ enough (such that there is a large enough \\ potential difference), electrons can even jump \\ through air to the uncharged object. \\ This is how lightning works!)", font_size=20).next_to(potential_text,DOWN,buff=0.5)
        
        self.play(FadeInByLetter(potential_text))
        self.wait(5)
        self.play(FadeInByLetter(potential_text2))
        self.wait(16)
        
        # Fade out contact demonstration
        self.play(
            UnDrawBorderThenFadeFill(charged_rect), UnDrawBorderThenFadeFill(uncharged_rect),
            FadeOut(plus_signs_remaining), FadeOut(plus_signs_right),
            UnDrawBorderThenFadeFill(charged_label), UnDrawBorderThenFadeFill(uncharged_label),
            UnDrawBorderThenFadeFill(axes), FadeOutByLetter(x_axis_label), FadeOutByLetter(y_axis_label),
            FadeOut(legend_group),
            FadeOutByLetter(contact_title), UnDrawBorderThenFadeFill(contact_surround),
            FadeOutByLetter(potential_text), FadeOutByLetter(potential_text2), FadeOut(charged_graph), FadeOut(full_charged_graph), FadeOut(uncharged_graph), FadeOut(full_uncharged_graph), run_time = 1
        )
        self.wait(1)

        # Create negatively charged rectangle with - signs filling the whole area
        neg_charged_rect = Rectangle(width=2.5, height=2, fill_color=BLUE_D, fill_opacity=0.8,
                                   stroke_color=BLUE_A, stroke_width=3).shift(4*LEFT)
        
        # Create - signs for negative rectangle (filling whole area)
        minus_signs = Group()
        for i in range(5):  # 5 columns
            for j in range(4):  # 4 rows - filling the rectangle
                minus = TexText(r"$-$", font_size=20).set_color(BLUE_A)
                minus.move_to(neg_charged_rect.get_center() + 
                            (i-2)*0.4*RIGHT + (j-1.5)*0.4*UP)
                minus_signs.add(minus)
        
        # Create uncharged rectangle (neutral gray initially)
        uncharged_rect = Rectangle(width=3, height=2, fill_color=GREY_C, fill_opacity=0.4,
                                 stroke_color=GREY_A, stroke_width=2).shift(2*RIGHT)
        
        # Create labels
        charged_label = TexText(r"Charged object", font_size=24).set_color(BLUE_A)
        charged_label.next_to(neg_charged_rect, DOWN, buff=0.3)
        
        uncharged_label = TexText(r"Conductor", font_size=24).set_color(GREY_A)
        uncharged_label.next_to(uncharged_rect, DOWN, buff=0.3)
        
        # Show initial setup with title
        induction_title = TexText(r"Induction", font_size=52).set_color_by_gradient(RED_A, ORANGE)
        induction_title.to_edge(UP, buff=0.5).shift(DOWN)
        induction_surround = SurroundingRectangle(induction_title).set_color_by_gradient(RED_A, ORANGE)
        
        self.play(
            FadeIn(neg_charged_rect), FadeIn(minus_signs),
            FadeIn(uncharged_rect), 
            FadeIn(charged_label), FadeIn(uncharged_label),
            FadeInByLetter(induction_title), DrawBorderThenFill(induction_surround)
        )
        self.wait(2)
        
        # Step 1: Move charged object closer and show charge redistribution (red/blue gradient)
        self.play(
            neg_charged_rect.animate.shift(1.5*RIGHT),
            minus_signs.animate.shift(1.5*RIGHT),
            charged_label.animate.shift(1.5*RIGHT),
            run_time=2
        )
        self.wait(0.5)
        
        # Create red/blue gradient (red on left near negative charge, blue on right)
        redblue_gradient_bars = Group()
        for i in range(30):  # 30 thin bars for smooth gradient
            alpha = i / 29  # 0 to 1
            color = interpolate_color(RED_D, BLUE_D, alpha)
            opacity = 0.6
            
            bar = Rectangle(
                width=3/30, height=2,
                fill_color=color, fill_opacity=opacity,
                stroke_width=0
            )
            bar.move_to(uncharged_rect.get_center() + (-1.5 + i*3/30 + 3/60)*RIGHT)
            redblue_gradient_bars.add(bar)
        
        # Show charge redistribution without contact
        self.play(
            FadeOut(uncharged_rect),
            FadeIn(redblue_gradient_bars),
            uncharged_label.animate.set_color_by_gradient(RED_A,BLUE_A),
            run_time=1.5
        )
        self.wait(1.5)
        
        # Step 2: Move objects apart and reset colors
        self.play(
            neg_charged_rect.animate.shift(1.5*LEFT),
            minus_signs.animate.shift(1.5*LEFT),
            charged_label.animate.shift(1.5*LEFT),
            FadeOut(redblue_gradient_bars),
            FadeIn(uncharged_rect),
            uncharged_label.animate.set_color(GREY_A),
            run_time=2
        )
        self.wait(9)
        
        # Step 3: Add ground source to uncharged object
        ground_line = Line(start=uncharged_rect.get_right() + 0.3*RIGHT+0.3*UP, 
                          end=uncharged_rect.get_right() + 0.3*RIGHT + 0.3*DOWN)
        ground_dash = Line(start=ground_line.get_start() + 0.15*LEFT,
                          end=ground_line.get_start() + 0.15*RIGHT).set_stroke(width=3).shift(0.15*LEFT)
        line1 = Line(start=ground_line.get_end() + (i-1.5)*0.15*RIGHT,
                    end=ground_line.get_end() + (i-1.5)*0.15*RIGHT + (0.3 - 1*0.05)*DOWN)
        line1.next_to(ground_line,RIGHT,buff=0.1)
        line2 = Line(start=ground_line.get_end() + (i-1.5)*0.15*RIGHT,
                    end=ground_line.get_end() + (i-1.5)*0.15*RIGHT + (0.3 - 3*0.05)*DOWN)
        line2.next_to(line1,RIGHT,buff=0.1)
        ground_dash.shift(0.3*DOWN)

        ground_symbol = Group(ground_dash, ground_line, line1, line2).set_color(GREY_A)
        ground_label = TexText(r"Ground", font_size=20).set_color(GREY_A)
        ground_label.next_to(ground_symbol, RIGHT, buff=0.2)
        
        self.play(
            FadeIn(ground_symbol),
            FadeIn(ground_label)
        )
        self.wait(1)
        
        # Step 4: Move charged object near again and show red/green gradient
        self.play(
            neg_charged_rect.animate.shift(1.5*RIGHT),
            minus_signs.animate.shift(1.5*RIGHT),
            charged_label.animate.shift(1.5*RIGHT),
            run_time=2
        )
        self.wait(0.5)
        
        # Create red/green gradient (red on left, green on right)
        redgreen_gradient_bars = Group()
        for i in range(30):  # 30 thin bars for smooth gradient
            alpha = i / 29  # 0 to 1
            color = interpolate_color(RED_D, GREEN_C, alpha)
            opacity = interpolate(0.6, 0.4, alpha)
            
            bar = Rectangle(
                width=3/30, height=2,
                fill_color=color, fill_opacity=opacity,
                stroke_width=0
            )
            bar.move_to(uncharged_rect.get_center() + (-1.5 + i*3/30 + 3/60)*RIGHT)
            redgreen_gradient_bars.add(bar)
        
        # Create + signs on the left side of conductor (near negative charge)
        induced_plus_signs = Group()
        for i in range(2):
            for j in range(3):
                plus = TexText(r"+", font_size=20).set_color(RED_A)
                plus.move_to(uncharged_rect.get_center() + 
                           (-1 + i*0.4)*RIGHT + (j-1)*0.5*UP)
                induced_plus_signs.add(plus)
        
        # Show induction effect with electrons escaping to ground
        self.play(
            FadeOut(uncharged_rect),
            FadeIn(redgreen_gradient_bars),
            ground_symbol.animate.set_color(BLUE_D),
            ground_label.animate.set_color(BLUE_D),
            FadeIn(induced_plus_signs),
            run_time=1.5
        )
        self.wait(1.5)
        
        # Step 5: Remove grounding connection
        self.play(
            FadeOut(ground_symbol),
            FadeOut(ground_label),
            run_time=1
        )
        self.wait(0.5)
        
        # Step 6: Move charged object away
        self.play(
            neg_charged_rect.animate.shift(1.5*LEFT),
            minus_signs.animate.shift(1.5*LEFT),
            charged_label.animate.shift(1.5*LEFT),
            run_time=2
        )
        self.wait(0.5)
        
        # Step 7: Show final positively charged state (dull red with + signs)
        final_charged_rect = Rectangle(width=3, height=2, fill_color=RED_D, fill_opacity=0.4,
                                     stroke_color=RED_A, stroke_width=2).move_to(uncharged_rect.get_center())
        
        final_plus_signs = Group()
        for i in range(3):
            for j in range(3):
                plus = TexText(r"+", font_size=18).set_color(RED_A)
                plus.move_to(uncharged_rect.get_center() + 
                           (i-1)*0.6*RIGHT + (j-1)*0.5*UP)
                final_plus_signs.add(plus)
        
        # Update label
        final_label = TexText(r"Positively charged \\ conductor", font_size=24).set_color(RED_A)
        final_label.next_to(final_charged_rect, DOWN, buff=0.3)
        
        self.play(
            FadeOut(redgreen_gradient_bars),
            FadeOut(induced_plus_signs), 
            FadeIn(final_charged_rect),
            FadeIn(final_plus_signs),
            FadeOut(uncharged_label),
            FadeIn(final_label),
            run_time=1
        )
        self.wait(3)
        
        # Fade out everything
        self.play(
            FadeOut(neg_charged_rect), FadeOut(minus_signs), FadeOut(charged_label),
            FadeOut(final_charged_rect), FadeOut(final_plus_signs), FadeOut(final_label),
            FadeOutByLetter(induction_title), FadeOut(induction_surround)
        )
        # self.wait(0.5)
        
        summary_title = TexText(r"Methods of charging", font_size=48).set_color_by_gradient(GOLD_A, BLUE_A)
        summary_title.to_edge(UP, buff=0.8)
        
        # Create three methods list
        method1 = TexText(r"1. Friction", font_size=36).set_color_by_gradient(RED_A, ORANGE)
        method1_desc = TexText(r"Scrape electrons via friction", font_size=28).set_color(WHITE)
        
        method2 = TexText(r"2. Contact", font_size=36).set_color_by_gradient(RED_A, ORANGE)  
        method2_desc = TexText(r"Electrons move to minimise charge imbalance (potential difference)", font_size=28).set_color(WHITE)
        
        method3 = TexText(r"3. Induction", font_size=36).set_color_by_gradient(RED_A, ORANGE)
        method3_desc = TexText(r"Redistribute electrons without contact", font_size=28).set_color(WHITE)
        
        # Position methods with left alignment, shifted away from edge
        left_alignment_x = -5.5  # Distance from left edge of screen
        
        # Position method 1
        method1.move_to([left_alignment_x, 1, 0])
        method1.align_to([left_alignment_x, 0, 0], LEFT)
        method1_desc.next_to(method1, DOWN, buff=0.2)
        method1_desc.align_to(method1, LEFT).shift(0.5*RIGHT)
        
        # Position method 2
        method2.next_to(method1_desc, DOWN, buff=0.6)
        method2.align_to(method1, LEFT)
        method2_desc.next_to(method2, DOWN, buff=0.2)
        method2_desc.align_to(method1_desc, LEFT)
        
        # Position method 3
        method3.next_to(method2_desc, DOWN, buff=0.6)
        method3.align_to(method1, LEFT)
        method3_desc.next_to(method3, DOWN, buff=0.2)
        method3_desc.align_to(method1_desc, LEFT)
        everydayobjects_text = TexText(r"Most everyday objects are charge-neutral", font_size=36).set_color_by_gradient(RED_A, BLUE_A)
        everydayobjects_text.next_to(method3_desc, DOWN, buff=0.5)
        everydayobjects_text.align_to(method1, LEFT)
        
        # Show summary
        self.play(FadeInByLetter(summary_title))
        # self.wait(1)
        
        self.play(
            FadeInByLetter(method1),
            FadeInByLetter(method1_desc),
            FadeInByLetter(method2),
            FadeInByLetter(method2_desc),
            FadeInByLetter(method3),
            FadeInByLetter(method3_desc)
        )
        self.wait(4)
        self.play(FadeInByLetter(everydayobjects_text))
        self.wait(15)
        self.play(FadeOutByLetter(everydayobjects_text))
        also_text = TexText(r"Also:", font_size=36).set_color_by_gradient(PURPLE_A, PURPLE_C)
        also_text.next_to(method3_desc, DOWN, buff=0.5)
        also_text.align_to(method1, LEFT)
        
        charge_conserved = TexText(r"Charge is conserved", font_size=36).set_color_by_gradient(BLUE_A, GREEN_A)
        charge_conserved.next_to(also_text, DOWN, buff=0.3)
        charge_conserved.align_to(method1, LEFT)
        
        self.play(FadeInByLetter(also_text))
        self.wait(0.5)
        self.play(FadeInByLetter(charge_conserved))
        self.wait(1.5)
        
        # Create large brace around the three methods
        # Calculate the top and bottom positions for the brace
        top_point = method1.get_top()
        bottom_point = method3_desc.get_bottom()
        
        # Create brace to the right of the methods
        brace = Brace(
            Group(method1, method1_desc, method2, method2_desc, method3, method3_desc), 
            direction=RIGHT,
            buff=0.5
        ).set_color_by_gradient(GOLD_A, GOLD_C)
        
        # Add explanatory text next to the brace
        brace_text = TexText(r"Total charge in the\\system remains unchanged", font_size=24).set_color(WHITE)
        brace_text.next_to(brace, RIGHT, buff=0.3)
        
        self.play(DrawBorderThenFill(brace))
        self.wait(0.5)
        self.play(FadeInByLetter(brace_text))
        self.wait(15)
        
        # Final fadeout (including new elements)
        self.play(
            FadeOutByLetter(summary_title),
            FadeOutByLetter(method1), FadeOutByLetter(method1_desc),
            FadeOutByLetter(method2), FadeOutByLetter(method2_desc),
            FadeOutByLetter(method3), FadeOutByLetter(method3_desc),
            FadeOutByLetter(also_text), FadeOutByLetter(charge_conserved),
            UnDrawBorderThenFadeFill(brace), FadeOutByLetter(brace_text)
        )
        self.wait(1)




class Conservation(InteractiveScene):
    def construct(self):
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_1_charge_revamp/audio/scene8.mp3')

        conservation_title = TexText(r"Conservation of Charge", font_size=48).set_color_by_gradient(PURPLE_A, PURPLE_C)
        conservation_title.to_edge(UP, buff=0.8)
        
        # "There's one more thing we should note about each of these scenarios involving charging"
        intro_text = TexText(r"One more important principle...", font_size=36).set_color(WHITE)
        intro_text.next_to(conservation_title, DOWN, buff=0.8)
        
        self.play(FadeInByLetter(conservation_title))
        self.play(FadeInByLetter(intro_text))
        self.wait(2)
        
        # Clear intro
        self.play(FadeOutByLetter(intro_text))
        
        # "Charge is conserved. Charge cannot be created nor destroyed. It can only be moved around."
        conservation_principle = TexText(r"Charge cannot be created or destroyed", font_size=36).set_color_by_gradient(GOLD_A, GOLD_C)
        conservation_principle.shift(UP)
        
        moved_around = TexText(r"It can only be moved around", font_size=32).set_color(WHITE)
        moved_around.next_to(conservation_principle, DOWN, buff=0.5)
        
        self.play(FadeInByLetter(conservation_principle))
        self.play(FadeInByLetter(moved_around))
        self.wait(3)
        
        # Clear for demonstration
        self.play(FadeOutByLetter(conservation_principle), FadeOutByLetter(moved_around))
        
        # Demonstration with two neutral objects becoming charged
        # "For example, when you rub two neutral objects together"
        example_text = TexText(r"Example: Rubbing two neutral objects", font_size=32).set_color_by_gradient(BLUE_A, GREEN_A)
        example_text.to_edge(UP, buff=1.5)
        self.play(FadeInByLetter(example_text))
        
        # Create two neutral rectangles (green with no charge signs)
        object_a = Rectangle(width=2.5, height=2, fill_color=GREEN_C, fill_opacity=0.6,
                           stroke_color=GREEN_A, stroke_width=2).shift(3*LEFT)
        object_b = Rectangle(width=2.5, height=2, fill_color=GREEN_C, fill_opacity=0.6,
                           stroke_color=GREEN_A, stroke_width=2).shift(3*RIGHT)
        
        # Labels for objects
        label_a = TexText(r"Object A", font_size=28).set_color(WHITE).next_to(object_a, UP, buff=0.3)
        label_b = TexText(r"Object B", font_size=28).set_color(WHITE).next_to(object_b, UP, buff=0.3)
        
        # Neutral indicators (0)
        neutral_a = TexText(r"0", font_size=40).set_color(GREEN_A).move_to(object_a.get_center())
        neutral_b = TexText(r"0", font_size=40).set_color(GREEN_A).move_to(object_b.get_center())
        
        # Total charge counter
        total_before = TexText(r"Total charge: 0 + 0 = 0", font_size=32).set_color(WHITE)
        total_before.shift(2.5*DOWN)
        
        self.play(
            FadeIn(object_a), FadeIn(object_b),
            FadeInByLetter(label_a), FadeInByLetter(label_b),
            FadeIn(neutral_a), FadeIn(neutral_b),
            FadeInByLetter(total_before)
        )
        self.wait(2)
        
        # Rubbing animation - move objects together briefly
        self.play(
            object_a.animate.shift(1*RIGHT), label_a.animate.shift(1*RIGHT), neutral_a.animate.shift(1*RIGHT),
            object_b.animate.shift(1*LEFT), label_b.animate.shift(1*LEFT), neutral_b.animate.shift(1*LEFT),
            run_time=1
        )
        
        # Brief contact with some friction indication


        
        # Separate objects and transform to charged states
        self.play(
            object_a.animate.shift(2*LEFT), label_a.animate.shift(2*LEFT), neutral_a.animate.shift(2*LEFT),
            object_b.animate.shift(2*RIGHT), label_b.animate.shift(2*RIGHT), neutral_b.animate.shift(2*RIGHT),
            run_time=1.5
        )
        
        # Transform to charged objects
        # Object A becomes positively charged (red)
        charged_object_a = Rectangle(width=2.5, height=2, fill_color=RED_D, fill_opacity=0.6,
                                   stroke_color=RED_A, stroke_width=2).move_to(object_a.get_center())
        
        plus_signs_a = Group()
        for i in range(3):
            for j in range(2):
                plus = TexText(r"+", font_size=24).set_color(RED_A)
                plus.move_to(charged_object_a.get_center() + (i-1)*0.6*RIGHT + (j-0.5)*0.6*UP)
                plus_signs_a.add(plus)
        
        positive_charge_a = TexText(r"+3", font_size=32).set_color(RED_A).next_to(charged_object_a, DOWN, buff=0.2)
        
        # Object B becomes negatively charged (blue)
        charged_object_b = Rectangle(width=2.5, height=2, fill_color=BLUE_D, fill_opacity=0.6,
                                   stroke_color=BLUE_A, stroke_width=2).move_to(object_b.get_center())
        
        minus_signs_b = Group()
        for i in range(3):
            for j in range(2):
                minus = TexText(r"$-$", font_size=24).set_color(BLUE_A)
                minus.move_to(charged_object_b.get_center() + (i-1)*0.6*RIGHT + (j-0.5)*0.6*UP)
                minus_signs_b.add(minus)
        
        negative_charge_b = TexText(r"$-3$", font_size=32).set_color(BLUE_A).next_to(charged_object_b, DOWN, buff=0.2)
        
        # Total charge after
        total_after = TexText(r"Total charge: (+3) + ($-3$) = 0", font_size=32).set_color(WHITE)
        total_after.move_to(total_before.get_center())
        
        self.play(
            Transform(object_a, charged_object_a),
            Transform(object_b, charged_object_b),
            FadeOut(neutral_a), FadeOut(neutral_b),
            FadeIn(plus_signs_a), FadeIn(minus_signs_b),
            FadeInByLetter(positive_charge_a), FadeInByLetter(negative_charge_b),
            Transform(total_before, total_after)
        )
        self.wait(3)
        
        # Highlight the conservation - total charge remains zero
        conservation_highlight = SurroundingRectangle(total_before, color=GOLD_A, stroke_width=3)
        self.play(DrawBorderThenFill(conservation_highlight))
        self.wait(2)
        
        # Clear demonstration
        self.play(
            FadeOut(object_a), FadeOut(object_b),
            FadeOut(plus_signs_a), FadeOut(minus_signs_b),
            FadeOutByLetter(label_a), FadeOutByLetter(label_b),
            FadeOutByLetter(positive_charge_a), FadeOutByLetter(negative_charge_b),
            FadeOut(total_before), FadeOut(conservation_highlight),
            FadeOutByLetter(example_text)
        )
        
        # "This conservation law is fundamental and holds in all known physical processes"
        fundamental_text = TexText(r"This law is fundamental", font_size=36).set_color_by_gradient(PURPLE_A, PURPLE_C)
        fundamental_text.shift(UP)
        
        universal_text = TexText(r"It holds in ALL known physical processes", font_size=32).set_color(WHITE)
        universal_text.next_to(fundamental_text, DOWN, buff=0.5)
        
        self.play(FadeInByLetter(fundamental_text))
        self.play(FadeInByLetter(universal_text))
        self.wait(2)
        
        # Clear for scale demonstration
        self.play(FadeOutByLetter(fundamental_text), FadeOutByLetter(universal_text))
        
        # "from the atomic scale to the human scale"
        scale_text = TexText(r"From atomic scale to human scale", font_size=32).set_color_by_gradient(BLUE_A, GREEN_A)
        scale_text.to_edge(UP, buff=1.5)
        self.play(FadeInByLetter(scale_text))
        
        # Visual representation of different scales
        # Atomic scale (left side)
        atom_title = TexText(r"Atomic Scale", font_size=28).set_color(BLUE_A).shift(3*LEFT + 1.5*UP)
        
        # Simple atom representation
        nucleus = GlowDot(radius=0.1, color=RED_C, glow_factor=2.0).shift(3*LEFT)
        electron_orbit = Circle(radius=0.8, color=BLUE_A, stroke_width=1).move_to(nucleus.get_center())
        electron = GlowDot(radius=0.05, color=BLUE_D, glow_factor=1.5)
        
        # Animate electron in orbit
        electron.move_to(nucleus.get_center() + 0.8*RIGHT)
        
        # Human scale (right side)  
        human_title = TexText(r"Human Scale", font_size=28).set_color(GREEN_A).shift(3*RIGHT + 1.5*UP)
        
        # Simple representation of charged objects
        large_positive = Circle(radius=0.6, fill_color=RED_D, fill_opacity=0.6, stroke_color=RED_A).shift(2.5*RIGHT + 0.5*UP)
        large_negative = Circle(radius=0.6, fill_color=BLUE_D, fill_opacity=0.6, stroke_color=BLUE_A).shift(3.5*RIGHT + 0.5*DOWN)
        
        large_plus = TexText(r"+", font_size=40).set_color(RED_A).move_to(large_positive.get_center())
        large_minus = TexText(r"$-$", font_size=40).set_color(BLUE_A).move_to(large_negative.get_center())
        
        self.play(
            FadeInByLetter(atom_title), FadeInByLetter(human_title),
            FadeIn(nucleus), FadeIn(electron_orbit), FadeIn(electron),
            FadeIn(large_positive), FadeIn(large_negative),
            FadeIn(large_plus), FadeIn(large_minus)
        )
        
        # Animate electron orbit
        def electron_updater(mob, dt):
            angle = 2 * dt  # Rotation speed
            center = nucleus.get_center()
            radius = 0.8
            current_angle = np.arctan2(mob.get_center()[1] - center[1], mob.get_center()[0] - center[0])
            new_angle = current_angle + angle
            new_pos = center + radius * np.array([np.cos(new_angle), np.sin(new_angle), 0])
            mob.move_to(new_pos)
        
        electron.add_updater(electron_updater)
        self.wait(3)
        electron.clear_updaters()
        
        # Clear scale demonstration
        self.play(
            FadeOutByLetter(atom_title), FadeOutByLetter(human_title), FadeOutByLetter(scale_text),
            FadeOut(nucleus), FadeOut(electron_orbit), FadeOut(electron),
            FadeOut(large_positive), FadeOut(large_negative),
            FadeOut(large_plus), FadeOut(large_minus)
        )
        
        # Final statement about the universe
        # "The total amount of charge in the universe is therefore constant"
        universe_text1 = TexText(r"The total charge in the universe", font_size=36).set_color_by_gradient(PURPLE_A, GOLD_A)
        universe_text1.shift(0.5*UP)
        
        universe_text2 = TexText(r"is constant and will never change", font_size=36).set_color_by_gradient(GOLD_A, PURPLE_C)
        universe_text2.next_to(universe_text1, DOWN, buff=0.3)
        

        self.play(FadeInByLetter(universe_text1))
        self.play(FadeInByLetter(universe_text2))
        self.wait(3)
        
        # Final emphasis box around the conservation title
        final_emphasis = SurroundingRectangle(conservation_title, color=GOLD_A, stroke_width=4)
        self.play(DrawBorderThenFill(final_emphasis))
        self.wait(2)
        
        # Final fade out
        self.play(
            FadeOutByLetter(conservation_title), FadeOut(final_emphasis),
            FadeOutByLetter(universe_text1), FadeOutByLetter(universe_text2)
        )
        self.wait(1)


class Outro(InteractiveScene):
    def construct(self):
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_1_charge_revamp/audio/scene8.mp3')

        summarytext = TexText(r"Summary", font_size=52).set_color_by_gradient(GOLD_A, BLUE_A).shift(3*UP)
        
        summary_lines = [
            TexText(r"1. Charge: protons $+e$, neutrons 0, electrons $-e$", font_size=42),
            TexText(r"2. Units: Coulombs C, elementary charge $e$", font_size=42),
            TexText(r"3. Like charges repel, opposites attract", font_size=42),
            TexText(r"4. Conductors: mobile charge carriers, insulators: fixed", font_size=42),
            TexText(r"5. Methods of charging: friction, contact, induction", font_size=42),
            TexText(r"6. Charge is conserved", font_size=42),
        ]
        
        # Apply logical color schemes to each line
        # Line 1: Charge properties - color particles by their traditional colors
        summary_lines[0].set_color_by_gradient(RED_A, BLUE_A)  # Red to blue gradient for charge spectrum
        
        # Line 2: Units - golden/yellow for measurement/standards
        summary_lines[1].set_color_by_gradient(RED_A, BLUE_A)
        
        # Line 3: Forces - green gradient for interactions/physics laws
        summary_lines[2].set_color_by_gradient(RED_A, BLUE_A)
        
        # Line 4: Materials - purple gradient for material properties
        summary_lines[3].set_color_by_gradient(RED_A, BLUE_A)
        
        # Line 5: Methods - orange gradient for processes/techniques
        summary_lines[4].set_color_by_gradient(RED_A, BLUE_A)
        
        # Line 6: Conservation - blue gradient for fundamental laws
        summary_lines[5].set_color_by_gradient(RED_A, BLUE_A)
        
        summary_lines[0].next_to(summarytext, DOWN, buff=0.8).shift(2*LEFT)
        for i in range(1, len(summary_lines)):
            summary_lines[i].next_to(summary_lines[i-1], DOWN, buff=0.3)
            summary_lines[i].align_to(summary_lines[0], LEFT)
        summary_group = VGroup(summarytext, *summary_lines)

        # Then animate:
        self.wait(1)
        self.play(FadeInByLetter(summarytext))
        self.wait(2)
        self.play(FadeInByLetter(summary_lines[0]))
        self.wait(12)
        self.play(FadeInByLetter(summary_lines[1]))
        self.wait(12)
        self.play(FadeInByLetter(summary_lines[2]))
        self.wait(5)
        self.play(FadeInByLetter(summary_lines[3]))
        self.wait(7)
        self.play(FadeInByLetter(summary_lines[4]))
        self.wait(5)
        self.play(FadeInByLetter(summary_lines[5]))

        self.wait(17)
        
        Nexttimetext2 = TexText(r"Coulomb's Law", font_size=52).set_color_by_gradient(GOLD_A, BLUE_A).to_edge(BOTTOM).shift(DOWN*1.75)
        Nexttimetext1 = TexText(r"Next Lecture:", font_size=32).set_color_by_gradient(BLUE_A, GREEN_A).next_to(Nexttimetext2,UP).shift(0.8*LEFT)
        
        self.play(FadeInByLetter(Nexttimetext1))
        self.play(FadeInByLetter(Nexttimetext2))
        self.wait(5)
        self.play(FadeOutByLetter(summarytext))
        for line in summary_lines: 
            self.play(FadeOutByLetter(line), run_time=0.4)

        self.play(FadeOutByLetter(Nexttimetext1),FadeOutByLetter(Nexttimetext2))
        self.wait(1)



class Thumbnail(InteractiveScene):
    def construct(self):
        # Basic image loading
        image = ImageMobject("/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_1_charge_revamp/Image.png")
        
        # Scale and position the image
        image.scale(2)  # Make it 2x larger
        # image.shift(0.25*LEFT+0.5*DOWN)
        
        # You can also chain methods
        # image2 = ImageMobject("path/to/another/image.jpg").scale(0.5).shift(RIGHT * 3)
        
        Decipher_text2 = TexText(r'Charge',font_size=220).shift(RIGHT*3+0.5*DOWN)
        Decipher_text1 = TexText(r'Basic Electricity I:',font_size=72).next_to(Decipher_text2,UP).shift(0.5*LEFT)

        self.play(FadeIn(image),FadeInByLetter(Decipher_text2),FadeInByLetter(Decipher_text1))
        self.wait(1)



class Thumbnail_final(InteractiveScene):
    def construct(self):

        # self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_2_Coulombs_Law/audio/elec_2_Coulombs_audio1.mp3')

        # Enhanced visual design for charges (matching previous lecture)
        charge1 = GlowDot(radius=0.4, color=RED_C, glow_factor=2.5).scale(4)
        charge1_label = TexText(r"\textbf{+}", font_size=100).set_color(WHITE)
        chargepos1 = Group(charge1, charge1_label).shift(2*LEFT)

        chargepos2 = chargepos1.copy().shift(4*RIGHT)

        charge2 = GlowDot(radius=0.4, color=BLUE_C, glow_factor=2.5).scale(4)
        charge2_label = TexText(r"\textbf{-}", font_size=100).set_color(WHITE)
        chargeneg1 = Group(charge2, charge2_label).shift(2*LEFT)

        chargeneg2 = chargeneg1.copy().shift(2*RIGHT)

        # Enhanced arrows with better styling (matching previous lecture)
        Arrow1 = Arrow(
            start=[-2.85, 0, 0],
            end=[-4.5, 0, 0],
            stroke_color=YELLOW,
            stroke_width=30,
            buff=0,
            fill_color=YELLOW,
            max_tip_length_to_length_ratio=0.3
        )

        Arrow2 = Arrow(
            start=[2.85, 0, 0],
            end=[4.5, 0, 0],
            stroke_color=YELLOW,
            stroke_width=30,
            buff=0,
            fill_color=YELLOW,
            max_tip_length_to_length_ratio=0.3
        )
        
        # Enhanced text with gradient styling (matching previous lecture)
        likechargestext = TexText(r"Like charges repel,", font_size=48).set_color_by_gradient(RED_A, BLUE_A).shift(1.5*DOWN)
        oppositechargestext = TexText(r"Opposite charges attract.", font_size=48).set_color_by_gradient(BLUE_A, RED_A).next_to(likechargestext, DOWN)
        
        # Enhanced title text (matching previous lecture style)
        PreviousLectureText = TexText(r"Previous lecture:", font_size=52).set_color_by_gradient(YELLOW, GOLD).shift(3*UP)
        
        self.wait(3)
        self.play(FadeInByLetter(PreviousLectureText))
        self.wait(6)
        self.play(FadeInByLetter(likechargestext))

        self.play(FadeIn(chargepos1), FadeIn(chargepos2), run_time=1)
        self.play(DrawBorderThenFill(Arrow1), DrawBorderThenFill(Arrow2), run_time=1)
        
        self.play(FadeInByLetter(oppositechargestext))

        chargepos3 = chargepos2.copy()
        chargeneg3 = chargeneg1.copy()

        # Enhanced attraction arrows (matching previous lecture)
        Arrow3 = Arrow(
            start=[-1.25, 0, 0],
            end=[-0.5, 0, 0],
            stroke_color=GREEN,
            stroke_width=30,
            buff=0,
            fill_color=GREEN,
            max_tip_length_to_length_ratio=0.3
        )

        Arrow4 = Arrow(
            start=[1.25, 0, 0],
            end=[0.5, 0, 0],
            stroke_color=GREEN,
            stroke_width=30,
            buff=0,
            fill_color=GREEN,
            max_tip_length_to_length_ratio=0.3
        )
        
        self.play(chargepos1.animate.shift(1.5*UP), chargepos2.animate.shift(1.5*UP), Arrow1.animate.shift(1.5*UP), Arrow2.animate.shift(1.5*UP), FadeIn(chargepos3), FadeIn(chargeneg3), DrawBorderThenFill(Arrow3), DrawBorderThenFill(Arrow4))
        
        # Enhanced question marks with better styling
        QuestionMark1 = TexText(r"?", font_size=100).next_to(Arrow1, UP).set_color_by_gradient(YELLOW, ORANGE)
        QuestionMark2 = QuestionMark1.copy().next_to(Arrow2, UP).set_color_by_gradient(YELLOW, ORANGE)
        QuestionMark3 = QuestionMark1.copy().next_to(Arrow3, UP).set_color_by_gradient(GREEN, TEAL)
        QuestionMark4 = QuestionMark1.copy().next_to(Arrow4, UP).set_color_by_gradient(GREEN, TEAL)
        QuestionMarks = Group(QuestionMark1, QuestionMark2, QuestionMark3, QuestionMark4)

        self.wait(4)
        self.play(FadeIn(*[QuestionMarks]))
        self.remove(PreviousLectureText,likechargestext,oppositechargestext)
        Decipher_text2 = TexText(r"Charge",font_size=300).to_edge(BOTTOM).shift(2*DOWN)
        Decipher_text1 = TexText(r'What is',font_size=72).next_to(Decipher_text2,UP).shift(1.25*LEFT)
        # underlay_rect = SurroundingRectangle(VGroup(Decipher_text2,Decipher_text1), fill_opacity=0.75, fill_color='#111111', color='#111111', buff=0.2)
        self.play(FadeInByLetter(Decipher_text2))

        self.wait(13)
        
        # # Enhanced fadeout with consistent styling
        # self.play(FadeOutByLetter(likechargestext), FadeOutByLetter(oppositechargestext), FadeOut(*[QuestionMarks]), FadeOut(chargepos1), FadeOut(chargepos2), FadeOut(chargepos3), FadeOut(chargeneg3), FadeOut(Arrow1), FadeOut(Arrow2), FadeOut(Arrow3), FadeOut(Arrow4), FadeOutByLetter(PreviousLectureText))
        # self.wait(1)

        # # ForceText1 = TexText(r"$F =$",font_size=48).next_to(QuestionMark1,LEFT).set_color(GREY)
        # # ForceText2 = ForceText1.copy().next_to(QuestionMark2,LEFT).set_color(GREY)
        # # ForceText3 = ForceText1.copy().next_to(QuestionMark3,LEFT).set_color(GREY)
        # # ForceText4 = ForceText1.copy().next_to(QuestionMark4,LEFT).set_color(GREY)
        # # ForceTexts = VGroup(ForceText1,ForceText2,ForceText3,ForceText4)
        # # self.play(FadeInByLetter(*[ForceTexts]))




        # chargesphere5 = Dot(radius=0.3,fill_color=MAROON_D)
        # charge5_label = TexText(r"$Q_1$",font_size=36)
        # charge5 = VGroup(chargesphere5,charge5_label).shift(2.5*LEFT)


        # chargesphere6 = Dot(radius=0.3,fill_color=MAROON_D)
        # charge6_label = TexText(r"$Q_2$",font_size=36)
        # charge6 = VGroup(chargesphere6,charge6_label).shift(2.5*RIGHT)
        # chargedsphere_text = TexText(r"Charged spheres",font_size=40).shift(1*UP)

        # self.play(DrawBorderThenFill(charge5),DrawBorderThenFill(charge6),FadeInByLetter(chargedsphere_text))
        # self.wait(8)


        # # distancearrow_1 = Arrow(start=[0, 0, 0], end=[-2.2, 0, 0],buff=0).set_color(GREY_B).shift(0.5*DOWN)



        # # distancearrow_2 = Arrow(start=[0, 0, 0], end=[2.2, 0, 0],buff=0).set_color(GREY_B).shift(0.5*DOWN)

        # distance_label = TexText(r"$r$",font_size=36).shift(0.2*DOWN)

        # measure = MeasureLine(start = [-2.7,-0.6,0], end = [2.7,-0.6,0], tick_height=0.3, buff=0.2, color=WHITE).shift(1.5*DOWN)
        # distance_label = TexText(r"$r$",font_size=36).next_to(measure,DOWN)



        # ForceText1 = TexText(r"$\vec{F}_{12} =$ ?",font_size=36).next_to(charge5,LEFT+UP).set_color(GREY_A)
        # ForceText2 = TexText(r"$\vec{F}_{21} =$ ?",font_size=36).next_to(charge6,RIGHT+UP).set_color(GREY_A)
        # self.play(FadeInByLetter(ForceText1),FadeInByLetter(ForceText2),FadeOutByLetter(chargedsphere_text))
        # self.wait(20)

        # CharlesCoulombText = TexText(r"Charles Augustin de Coulomb (1780s):",font_size=48).shift(3*UP)
        # self.play(FadeInByLetter(CharlesCoulombText))
        # self.wait(5)
        # self.play(charge5.animate.shift(1.5*DOWN),charge6.animate.shift(1.5*DOWN),charge5.animate.shift(1.5*DOWN),ForceText1.animate.shift(1.5*DOWN),ForceText2.animate.shift(1.5*DOWN))

        # CoulombsLawText = Tex(r"\vec{F} = k \frac{Q_1 Q_2}{r^2} \hat{r}",font_size=48).shift(1.5*UP)
        # self.play(FadeInByLetter(CoulombsLawText))

        # CoulombsLawOutline = Rectangle(height=1.3,width=3.5).shift(1.5*UP)
        # self.play(DrawBorderThenFill(CoulombsLawOutline),RefocusFlash(CoulombsLawText))
        # self.wait(13)
        # CoulombsLawLabelText = TexText(r"Coulomb's Law",font_size=48).next_to(CoulombsLawOutline,DOWN)
        # self.play(FadeInByLetter(CoulombsLawLabelText))
        # self.wait(1)
        # self.play(FadeOutByLetter(CharlesCoulombText),CoulombsLawText.animate.shift(1*UP),CoulombsLawOutline.animate.shift(1*UP),CoulombsLawLabelText.animate.shift(1*UP))
        # self.wait(1)
        # self.play(CoulombsLawText.submobjects[3].animate.set_color(RED_D))
        # self.wait(1)
        # self.play(CoulombsLawText.submobjects[3].animate.set_color(WHITE))
        # self.wait(1)
        # self.play(CoulombsLawText.submobjects[9].animate.set_color(RED_D))
        # distance_label.set_color(RED_D)
        # self.wait(1)
        # self.play(DrawBorderThenFill(measure),FadeInByLetter(distance_label))
        # self.wait(1)
        # self.play(CoulombsLawText.submobjects[9].animate.set_color(WHITE),distance_label.animate.set_color(WHITE))
        # self.wait(1)

        # DirectionText = TexText(r"Direction",font_size=48).shift(2.9*UP+3*RIGHT).set_color(RED_D)
        # MagnitudeText = TexText(r"Magnitude",font_size=48).shift(2.1*UP+3*RIGHT).set_color(RED_D)
        # # self.add(DirectionText,MagnitudeText)

        # self.play(AnimationGroup(*[part.animate.set_color(RED_D) for part in CoulombsLawText.submobjects[11:13]]),FadeIn(DirectionText))
        # self.wait(2)
        # self.play(AnimationGroup(*[part.animate.set_color(WHITE) for part in CoulombsLawText.submobjects[11:13]]),FadeOut(DirectionText))
        # self.wait(2)


        # # self.play(ColorInByLetter(CoulombsLawText, target_color = RED_D, target_indices = [2,3,4,5,6,7,8,9]),FadeIn(MagnitudeText))
        # # self.play(ColorInByLetter(CoulombsLawText, target_color = WHITE, target_indices = [2,3,4,5,6,7,8,9]),FadeOut(MagnitudeText))

        # self.play(AnimationGroup(*[part.animate.set_color(RED_D) for part in CoulombsLawText.submobjects[3:11]]),FadeIn(MagnitudeText))
        # self.wait(2)
        # self.play(AnimationGroup(*[part.animate.set_color(WHITE) for part in CoulombsLawText.submobjects[3:11]]),FadeOut(MagnitudeText))
        # self.wait(3)

        # self.play(UnDrawBorderThenFadeFill(distance_label),UnDrawBorderThenFadeFill(ForceText1),UnDrawBorderThenFadeFill(ForceText2),UnDrawBorderThenFadeFill(measure))
        # self.wait(1)


        # UnitsOfChargeText1 = TexText(r"\underline{Units of charge $Q$}",font_size=36).shift(DOWN)
        # UnitsOfChargeText2 = TexText(r"Elementary charges $e$",font_size=24).next_to(UnitsOfChargeText1,DOWN)
        # UnitsOfChargeText3 = TexText(r"Coulombs C",font_size=24).next_to(UnitsOfChargeText2,DOWN)

        # self.play(FadeInByLetter(UnitsOfChargeText1))
        # self.wait(1)
        # self.play(FadeInByLetter(UnitsOfChargeText2))
        # self.wait(24)
        # self.play(FadeInByLetter(UnitsOfChargeText3))
        # # UnitsOfChargeText4 = TexText(r"Coulombs C = ",font_size=24).next_to(UnitsOfChargeText2,DOWN)
        # CoulombsElementaryText = TexText(r"$\text{C} = 6.24 \times 10^{18} e$", font_size=36).next_to(UnitsOfChargeText3, DOWN, buff=1)
        # self.wait(6)
        # self.play(
        #     ReplacementTransform(UnitsOfChargeText2.copy(), CoulombsElementaryText[-1]),  # "e"
        #     ReplacementTransform(UnitsOfChargeText3.copy(), CoulombsElementaryText[0]),   # "C"
        #     FadeIn(CoulombsElementaryText[1:-1]),  # " = 6.24 x 10^18 "
        # )
        # self.wait(5)

        # # Rearranged inverse equation
        # ElementaryCoulombsText = TexText(r"$e = 1.60 \times 10^{-19} \text{C}$", font_size=36).next_to(UnitsOfChargeText3, DOWN, buff=1)
        # self.play(Transform(CoulombsElementaryText, ElementaryCoulombsText))
        # self.wait(7)

        # UnitsText = TexText(r"\underline{Units}", font_size=36).shift(DOWN)
        # ChargeUnitsText = TexText(r"Charge $Q$: Coulombs C", font_size=24).next_to(UnitsOfChargeText1,DOWN)
        # DistanceUnitsText = TexText(r"Distance $r$: metres $m$", font_size=24).next_to(ChargeUnitsText,DOWN)
        # ForceUnitsText = TexText(r"Force $|\vec{F}|$: Newtons N", font_size=24).next_to(DistanceUnitsText,DOWN)
        # kUnitsText = TexText(r"Coulomb's constant $k$: N $m^2$ C$^{-2}$", font_size=24).next_to(ForceUnitsText,DOWN)

        # self.play(ReplacementTransform(UnitsOfChargeText1,UnitsText),FadeOutByLetter(UnitsOfChargeText2),FadeOutByLetter(UnitsOfChargeText3),FadeOutByLetter(ElementaryCoulombsText),FadeOutByLetter(CoulombsElementaryText))
        # self.play(FadeInByLetter(ChargeUnitsText))
        # self.wait(1)
        # self.play(FadeInByLetter(DistanceUnitsText))
        # self.wait(1)
        # self.play(FadeInByLetter(ForceUnitsText))
        # self.wait(1)
        # self.play(FadeInByLetter(kUnitsText))
        # self.wait(5)
        # k_value_text = TexText(r"$k \approx 8.99 \times 10^9$ N $m^2$ C$^{-2}$", font_size=40).next_to(CoulombsLawText,DOWN,buff=1.75)
        # self.play(FadeInByLetter(k_value_text))

        # # self.play(UnitsText.animate.shift(4.3*UP+5*RIGHT),ChargeUnitsText.animate.shift(4.3*UP+5*RIGHT),DistanceUnitsText.animate.shift(4.3*UP+5*RIGHT),ForceUnitsText.animate.shift(4.3*UP+5*RIGHT),kUnitsText.animate.shift(4.3*UP+5*RIGHT))



        # # self.play(GlitchOut(CoulombsLawText, scene = self),GlitchOut(CoulombsLawLabelText, scene = self),GlitchOut(CharlesCoulombText, scene = self),GlitchOut(CoulombsLawOutline, scene = self))
        # # self.play(FadeOutByLetter(CoulombsLawText),FadeOutByLetter(CoulombsLawLabelText),FadeOutByLetter(CharlesCoulombText),UnDrawBorderThenFadeFill(CoulombsLawOutline))

        # self.wait(13)
        # self.play(UnDrawBorderThenFadeFill(k_value_text),UnDrawBorderThenFadeFill(charge5),UnDrawBorderThenFadeFill(charge6),UnDrawBorderThenFadeFill(CoulombsLawText),UnDrawBorderThenFadeFill(CoulombsLawOutline),UnDrawBorderThenFadeFill(CoulombsLawLabelText),UnDrawBorderThenFadeFill(UnitsText),UnDrawBorderThenFadeFill(ChargeUnitsText),UnDrawBorderThenFadeFill(DistanceUnitsText),UnDrawBorderThenFadeFill(ForceUnitsText),UnDrawBorderThenFadeFill(kUnitsText))

