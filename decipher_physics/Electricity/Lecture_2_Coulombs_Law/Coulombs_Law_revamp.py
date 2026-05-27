from manimlib import *
from gtts import gTTS
from contextlib import contextmanager
from pydub import AudioSegment
import numpy as np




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


class Coulomb(InteractiveScene):
    def construct(self):

        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_2_Coulombs_Law/audio/elec_2_Coulombs_audio1.mp3')

        # Enhanced visual design for charges (matching previous lecture)
        charge1 = GlowDot(radius=0.4, color=RED_C, glow_factor=2.5)
        charge1_label = TexText(r"\textbf{+}", font_size=48).set_color(WHITE)
        chargepos1 = Group(charge1, charge1_label).shift(2*LEFT)

        chargepos2 = chargepos1.copy().shift(4*RIGHT)

        charge2 = GlowDot(radius=0.4, color=BLUE_C, glow_factor=2.5)
        charge2_label = TexText(r"\textbf{-}", font_size=48).set_color(WHITE)
        chargeneg1 = Group(charge2, charge2_label).shift(2*LEFT)

        chargeneg2 = chargeneg1.copy().shift(2*RIGHT)

        # Enhanced arrows with better styling (matching previous lecture)
        Arrow1 = Arrow(
            start=[-2.45, 0, 0],
            end=[-3, 0, 0],
            stroke_color=YELLOW,
            stroke_width=10,
            buff=0,
            fill_color=YELLOW,
            max_tip_length_to_length_ratio=0.3
        )

        Arrow2 = Arrow(
            start=[2.45, 0, 0],
            end=[3, 0, 0],
            stroke_color=YELLOW,
            stroke_width=10,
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
            start=[-1.55, 0, 0],
            end=[-1, 0, 0],
            stroke_color=GREEN,
            stroke_width=10,
            buff=0,
            fill_color=GREEN,
            max_tip_length_to_length_ratio=0.3
        )

        Arrow4 = Arrow(
            start=[1.55, 0, 0],
            end=[1, 0, 0],
            stroke_color=GREEN,
            stroke_width=10,
            buff=0,
            fill_color=GREEN,
            max_tip_length_to_length_ratio=0.3
        )
        
        self.play(chargepos1.animate.shift(1.5*UP), chargepos2.animate.shift(1.5*UP), Arrow1.animate.shift(1.5*UP), Arrow2.animate.shift(1.5*UP), FadeIn(chargepos3), FadeIn(chargeneg3), DrawBorderThenFill(Arrow3), DrawBorderThenFill(Arrow4))
        
        # Enhanced question marks with better styling
        QuestionMark1 = TexText(r"?", font_size=48).next_to(Arrow1, UP).set_color_by_gradient(YELLOW, ORANGE)
        QuestionMark2 = QuestionMark1.copy().next_to(Arrow2, UP).set_color_by_gradient(YELLOW, ORANGE)
        QuestionMark3 = QuestionMark1.copy().next_to(Arrow3, UP).set_color_by_gradient(GREEN, TEAL)
        QuestionMark4 = QuestionMark1.copy().next_to(Arrow4, UP).set_color_by_gradient(GREEN, TEAL)
        QuestionMarks = Group(QuestionMark1, QuestionMark2, QuestionMark3, QuestionMark4)

        self.wait(4)
        self.play(FadeIn(*[QuestionMarks]))

        self.wait(13)
        
        # Enhanced fadeout with consistent styling
        self.play(FadeOutByLetter(likechargestext), FadeOutByLetter(oppositechargestext), FadeOut(*[QuestionMarks]), FadeOut(chargepos1), FadeOut(chargepos2), FadeOut(chargepos3), FadeOut(chargeneg3), FadeOut(Arrow1), FadeOut(Arrow2), FadeOut(Arrow3), FadeOut(Arrow4), FadeOutByLetter(PreviousLectureText))
        self.wait(1)

        # ForceText1 = TexText(r"$F =$",font_size=48).next_to(QuestionMark1,LEFT).set_color(GREY)
        # ForceText2 = ForceText1.copy().next_to(QuestionMark2,LEFT).set_color(GREY)
        # ForceText3 = ForceText1.copy().next_to(QuestionMark3,LEFT).set_color(GREY)
        # ForceText4 = ForceText1.copy().next_to(QuestionMark4,LEFT).set_color(GREY)
        # ForceTexts = VGroup(ForceText1,ForceText2,ForceText3,ForceText4)
        # self.play(FadeInByLetter(*[ForceTexts]))




        chargesphere5 = Dot(radius=0.3,fill_color=MAROON_D)
        charge5_label = TexText(r"$Q_1$",font_size=36)
        charge5 = VGroup(chargesphere5,charge5_label).shift(2.5*LEFT)


        chargesphere6 = Dot(radius=0.3,fill_color=MAROON_D)
        charge6_label = TexText(r"$Q_2$",font_size=36)
        charge6 = VGroup(chargesphere6,charge6_label).shift(2.5*RIGHT)
        chargedsphere_text = TexText(r"Charged spheres",font_size=40).shift(1*UP)

        self.play(DrawBorderThenFill(charge5),DrawBorderThenFill(charge6),FadeInByLetter(chargedsphere_text))
        self.wait(8)


        # distancearrow_1 = Arrow(start=[0, 0, 0], end=[-2.2, 0, 0],buff=0).set_color(GREY_B).shift(0.5*DOWN)



        # distancearrow_2 = Arrow(start=[0, 0, 0], end=[2.2, 0, 0],buff=0).set_color(GREY_B).shift(0.5*DOWN)

        distance_label = TexText(r"$r$",font_size=36).shift(0.2*DOWN)

        measure = MeasureLine(start = [-2.7,-0.6,0], end = [2.7,-0.6,0], tick_height=0.3, buff=0.2, color=WHITE).shift(1.5*DOWN)
        distance_label = TexText(r"$r$",font_size=36).next_to(measure,DOWN)



        ForceText1 = TexText(r"$\vec{F}_{12} =$ ?",font_size=36).next_to(charge5,LEFT+UP).set_color(GREY_A)
        ForceText2 = TexText(r"$\vec{F}_{21} =$ ?",font_size=36).next_to(charge6,RIGHT+UP).set_color(GREY_A)
        self.play(FadeInByLetter(ForceText1),FadeInByLetter(ForceText2),FadeOutByLetter(chargedsphere_text))
        self.wait(20)

        CharlesCoulombText = TexText(r"Charles Augustin de Coulomb (1780s):",font_size=48).shift(3*UP)
        self.play(FadeInByLetter(CharlesCoulombText))
        self.wait(5)
        self.play(charge5.animate.shift(1.5*DOWN),charge6.animate.shift(1.5*DOWN),charge5.animate.shift(1.5*DOWN),ForceText1.animate.shift(1.5*DOWN),ForceText2.animate.shift(1.5*DOWN))

        CoulombsLawText = Tex(r"\vec{F} = k \frac{Q_1 Q_2}{r^2} \hat{r}",font_size=48).shift(1.5*UP)
        self.play(FadeInByLetter(CoulombsLawText))

        CoulombsLawOutline = Rectangle(height=1.3,width=3.5).shift(1.5*UP)
        self.play(DrawBorderThenFill(CoulombsLawOutline),RefocusFlash(CoulombsLawText))
        self.wait(13)
        CoulombsLawLabelText = TexText(r"Coulomb's Law",font_size=48).next_to(CoulombsLawOutline,DOWN)
        self.play(FadeInByLetter(CoulombsLawLabelText))
        self.wait(1)
        self.play(FadeOutByLetter(CharlesCoulombText),CoulombsLawText.animate.shift(1*UP),CoulombsLawOutline.animate.shift(1*UP),CoulombsLawLabelText.animate.shift(1*UP))
        self.wait(1)
        self.play(CoulombsLawText.submobjects[3].animate.set_color(RED_D))
        self.wait(1)
        self.play(CoulombsLawText.submobjects[3].animate.set_color(WHITE))
        self.wait(1)
        self.play(CoulombsLawText.submobjects[9].animate.set_color(RED_D))
        distance_label.set_color(RED_D)
        self.wait(1)
        self.play(DrawBorderThenFill(measure),FadeInByLetter(distance_label))
        self.wait(1)
        self.play(CoulombsLawText.submobjects[9].animate.set_color(WHITE),distance_label.animate.set_color(WHITE))
        self.wait(1)

        DirectionText = TexText(r"Direction",font_size=48).shift(2.9*UP+3*RIGHT).set_color(RED_D)
        MagnitudeText = TexText(r"Magnitude",font_size=48).shift(2.1*UP+3*RIGHT).set_color(RED_D)
        # self.add(DirectionText,MagnitudeText)

        self.play(AnimationGroup(*[part.animate.set_color(RED_D) for part in CoulombsLawText.submobjects[11:13]]),FadeIn(DirectionText))
        self.wait(2)
        self.play(AnimationGroup(*[part.animate.set_color(WHITE) for part in CoulombsLawText.submobjects[11:13]]),FadeOut(DirectionText))
        self.wait(2)


        # self.play(ColorInByLetter(CoulombsLawText, target_color = RED_D, target_indices = [2,3,4,5,6,7,8,9]),FadeIn(MagnitudeText))
        # self.play(ColorInByLetter(CoulombsLawText, target_color = WHITE, target_indices = [2,3,4,5,6,7,8,9]),FadeOut(MagnitudeText))

        self.play(AnimationGroup(*[part.animate.set_color(RED_D) for part in CoulombsLawText.submobjects[3:11]]),FadeIn(MagnitudeText))
        self.wait(2)
        self.play(AnimationGroup(*[part.animate.set_color(WHITE) for part in CoulombsLawText.submobjects[3:11]]),FadeOut(MagnitudeText))
        self.wait(3)

        self.play(UnDrawBorderThenFadeFill(distance_label),UnDrawBorderThenFadeFill(ForceText1),UnDrawBorderThenFadeFill(ForceText2),UnDrawBorderThenFadeFill(measure))
        self.wait(1)


        UnitsOfChargeText1 = TexText(r"\underline{Units of charge $Q$}",font_size=36).shift(DOWN)
        UnitsOfChargeText2 = TexText(r"Elementary charges $e$",font_size=24).next_to(UnitsOfChargeText1,DOWN)
        UnitsOfChargeText3 = TexText(r"Coulombs C",font_size=24).next_to(UnitsOfChargeText2,DOWN)

        self.play(FadeInByLetter(UnitsOfChargeText1))
        self.wait(1)
        self.play(FadeInByLetter(UnitsOfChargeText2))
        self.wait(24)
        self.play(FadeInByLetter(UnitsOfChargeText3))
        # UnitsOfChargeText4 = TexText(r"Coulombs C = ",font_size=24).next_to(UnitsOfChargeText2,DOWN)
        CoulombsElementaryText = TexText(r"$\text{C} = 6.24 \times 10^{18} e$", font_size=36).next_to(UnitsOfChargeText3, DOWN, buff=1)
        self.wait(6)
        self.play(
            ReplacementTransform(UnitsOfChargeText2.copy(), CoulombsElementaryText[-1]),  # "e"
            ReplacementTransform(UnitsOfChargeText3.copy(), CoulombsElementaryText[0]),   # "C"
            FadeIn(CoulombsElementaryText[1:-1]),  # " = 6.24 x 10^18 "
        )
        self.wait(5)

        # Rearranged inverse equation
        ElementaryCoulombsText = TexText(r"$e = 1.60 \times 10^{-19} \text{C}$", font_size=36).next_to(UnitsOfChargeText3, DOWN, buff=1)
        self.play(Transform(CoulombsElementaryText, ElementaryCoulombsText))
        self.wait(7)

        UnitsText = TexText(r"\underline{Units}", font_size=36).shift(DOWN)
        ChargeUnitsText = TexText(r"Charge $Q$: Coulombs C", font_size=24).next_to(UnitsOfChargeText1,DOWN)
        DistanceUnitsText = TexText(r"Distance $r$: metres $m$", font_size=24).next_to(ChargeUnitsText,DOWN)
        ForceUnitsText = TexText(r"Force $|\vec{F}|$: Newtons N", font_size=24).next_to(DistanceUnitsText,DOWN)
        kUnitsText = TexText(r"Coulomb's constant $k$: N $m^2$ C$^{-2}$", font_size=24).next_to(ForceUnitsText,DOWN)

        self.play(ReplacementTransform(UnitsOfChargeText1,UnitsText),FadeOutByLetter(UnitsOfChargeText2),FadeOutByLetter(UnitsOfChargeText3),FadeOutByLetter(ElementaryCoulombsText),FadeOutByLetter(CoulombsElementaryText))
        self.play(FadeInByLetter(ChargeUnitsText))
        self.wait(1)
        self.play(FadeInByLetter(DistanceUnitsText))
        self.wait(1)
        self.play(FadeInByLetter(ForceUnitsText))
        self.wait(1)
        self.play(FadeInByLetter(kUnitsText))
        self.wait(5)
        k_value_text = TexText(r"$k \approx 8.99 \times 10^9$ N $m^2$ C$^{-2}$", font_size=40).next_to(CoulombsLawText,DOWN,buff=1.75)
        self.play(FadeInByLetter(k_value_text))

        # self.play(UnitsText.animate.shift(4.3*UP+5*RIGHT),ChargeUnitsText.animate.shift(4.3*UP+5*RIGHT),DistanceUnitsText.animate.shift(4.3*UP+5*RIGHT),ForceUnitsText.animate.shift(4.3*UP+5*RIGHT),kUnitsText.animate.shift(4.3*UP+5*RIGHT))



        # self.play(GlitchOut(CoulombsLawText, scene = self),GlitchOut(CoulombsLawLabelText, scene = self),GlitchOut(CharlesCoulombText, scene = self),GlitchOut(CoulombsLawOutline, scene = self))
        # self.play(FadeOutByLetter(CoulombsLawText),FadeOutByLetter(CoulombsLawLabelText),FadeOutByLetter(CharlesCoulombText),UnDrawBorderThenFadeFill(CoulombsLawOutline))

        self.wait(13)
        self.play(UnDrawBorderThenFadeFill(k_value_text),UnDrawBorderThenFadeFill(charge5),UnDrawBorderThenFadeFill(charge6),UnDrawBorderThenFadeFill(CoulombsLawText),UnDrawBorderThenFadeFill(CoulombsLawOutline),UnDrawBorderThenFadeFill(CoulombsLawLabelText),UnDrawBorderThenFadeFill(UnitsText),UnDrawBorderThenFadeFill(ChargeUnitsText),UnDrawBorderThenFadeFill(DistanceUnitsText),UnDrawBorderThenFadeFill(ForceUnitsText),UnDrawBorderThenFadeFill(kUnitsText))


class Coulomb2(InteractiveScene):
    def construct(self):

        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_2_Coulombs_Law/audio/elec_2_Coulombs_audio2.mp3')

        self.wait(2)
        # 1. Add Grid and coordinate system
        grid = NumberPlane(x_range=[-5, 5, 1], y_range=[-3, 3, 1])
        self.play(DrawBorderThenFill(grid))

        # 2. Define charge positions
        p1 = np.array([0, 0, 0])         # Q1 at origin
        p2 = np.array([3, 2, 0])         # Q2 at (3, 2)

        p1_dot = Dot(p1, radius=0.1, fill_color=WHITE)
        p2_dot = Dot(p2, radius=0.1, fill_color=WHITE)
        p1_dot_label = TexText(r"$P_1 (0, 0)$", font_size=36).next_to(p1_dot, RIGHT)
        p2_dot_label = TexText(r"$P_2 (3, 2)$", font_size=36).next_to(p2_dot, RIGHT)

        # 3. Create charges
        q1_dot = Dot(p1, radius=0.3, fill_color=MAROON_D)
        q1_label = TexText(r"$Q_1$", font_size=36)#.next_to(q1_dot, DOWN)

        q2_dot = Dot(p2, radius=0.3, fill_color=MAROON_D)
        q2_label = TexText(r"$Q_2$", font_size=36).move_to(p2)#.next_to(q2_dot, DOWN)

        q1 = VGroup(q1_dot, q1_label)
        q2 = VGroup(q2_dot, q2_label)

        self.play(DrawBorderThenFill(p1_dot), DrawBorderThenFill(p2_dot), FadeInByLetter(p1_dot_label), FadeInByLetter(p2_dot_label))
        self.wait(1)

        # 5. Show coordinates
        p1_coords = Tex(r"P_1 = (0, 0)", font_size=28).to_corner(UL).shift(0.2*LEFT)
        p2_coords = Tex(r"P_2 = (3, 2)", font_size=28).next_to(p1_coords, DOWN, aligned_edge=LEFT)
        self.play(DrawBorderThenFill(q1), DrawBorderThenFill(q2), FadeOut(p1_dot), FadeOut(p2_dot), FadeOutByLetter(p1_dot_label),FadeOutByLetter(p2_dot_label))

        # 4. Draw vector r_12
        r_arrow = Arrow(p1, p2, buff=0.0, fill_color=YELLOW)#(start = p1, end = p2, tick_height=0.3, buff=0.0, color=YELLOW)
        r_label = Tex(r"\vec{r}_{12}", font_size=32).next_to(r_arrow, UP).shift(DOWN)
        
        self.wait(4)

        self.play(FadeInByLetter(p1_coords), FadeInByLetter(p2_coords))
        self.wait(13)
        self.play(GrowArrow(r_arrow))
        self.play(FadeInByLetter(r_label))
        self.wait(2)

        # 6. Step-by-step derivation of \vec{r}_{12}, |\vec{r}_{12}|, and \hat{r}_{12}
        r_vec = p2 - p1
        r_mag = np.linalg.norm(r_vec)
        r_hat = r_vec / r_mag
        r_hat21 = - r_vec / r_mag



        # Working overlay in center
        overlay_eqs = VGroup()
        step1 = Tex(r"\vec{r}_{12} = \vec{P}_2 - \vec{P}_1", font_size=36)
        step2 = Tex(r"\vec{r}_{12} = \begin{bmatrix}3 \\ 2\end{bmatrix} - \begin{bmatrix}0 \\ 0\end{bmatrix}", font_size=32).next_to(step1, DOWN)
        step3 = Tex(r"\vec{r}_{12} = \begin{bmatrix}3 \\ 2\end{bmatrix}", font_size=32).next_to(step2, DOWN)
        step35 = TexText(r"\underline{Magnitude: $|\vec{r}_{12}|$ $(\equiv r_{12})$}", font_size=32).next_to(step3, DOWN,buff=0.2)
        step4 = Tex(r"|\vec{r}_{12}| = \sqrt{3^2 + 2^2} = \sqrt{13}", font_size=32).next_to(step35, DOWN)
        step45 = TexText(r"\underline{Direction: $\hat{r}_{12}$}", font_size=32).next_to(step4, DOWN,buff=0.2)
        step5 = Tex(r"\hat{r}_{12} = \frac{\vec{r}_{12}}{|\vec{r}_{12}|} = \frac{\begin{bmatrix}3 \\ 2\end{bmatrix}}{\sqrt{13}}", font_size=32).next_to(step45, DOWN)
        step6 = TexText(r"(Feel free to pause the video and \\ try to work through this yourself!)", font_size=22).next_to(step5, DOWN,buff=0.2)
        overlay_eqs.add(step1, step2, step3, step35, step4, step45, step5,step6)
        overlay_eqs.move_to(ORIGIN)
        underlay_rect = SurroundingRectangle(overlay_eqs, color=BLACK, fill_opacity=0.75, fill_color=BLACK, buff=0.4)
        # self.add(underlay_rect)  # Ensure it's underneath
        self.play(DrawBorderThenFill(underlay_rect))
        self.play(FadeInByLetter(step35))
        self.wait(2)
        self.play(FadeInByLetter(step45))
        self.wait(5)

        self.play(FadeInByLetter(step1))
        self.play(FadeInByLetter(step2))
        self.play(FadeInByLetter(step3))
        self.play(FadeInByLetter(step4))
        self.play(FadeInByLetter(step5),run_time=0.5)
        self.play(FadeInByLetter(step6),run_time=0.5)
        self.wait(4)

        # Move final results to LHS (below P2 label)


        # final_r = step3.copy().scale(0.8).next_to(p2_coords, DOWN, aligned_edge=LEFT)
        final_mag = Tex(r"|\vec{r}_{12}| = \sqrt{13}", font_size=36).scale(0.8).next_to(p2_coords, DOWN, aligned_edge=LEFT).shift(1.5*DOWN)
        final_rhat = Tex(r"\hat{r}_{12} = \begin{bmatrix}\frac{3}{\sqrt{13}} \\ \frac{2}{\sqrt{13}}\end{bmatrix}", font_size=36).scale(0.8).next_to(final_mag, DOWN, aligned_edge=LEFT)

        self.play(FadeInByLetter(final_mag), FadeInByLetter(final_rhat))
        self.play(FadeOutByLetter(overlay_eqs),UnDrawBorderThenFadeFill(underlay_rect))



        # 7. Add Q1 and Q2 value trackers
        # Static initial labels for Q1 and Q2
        initial_q1_val_tex = TexText(r"$Q_1 = 3.0 \mu$C", font_size=28).next_to(p2_coords, DOWN, aligned_edge=LEFT).shift(DOWN * 0.2)
        initial_q2_val_tex = TexText(r"$Q_2 = 2.0 \mu$C", font_size=28).next_to(initial_q1_val_tex, DOWN, aligned_edge=LEFT)
        # initial_qval_label_box = VGroup(initial_q1_val_tex, initial_q2_val_tex)
        self.wait(5)
        self.play(FadeInByLetter(initial_q1_val_tex), FadeInByLetter(initial_q2_val_tex))

        # Trackers
        q1_tracker = ValueTracker(3)
        q2_tracker = ValueTracker(2)

        # Redrawable, dynamically updating versions
        q1_val_tex = always_redraw(
            lambda: TexText(f"$Q_1 = {q1_tracker.get_value():.1f} \mu$C", font_size=28)
                .next_to(p2_coords, DOWN, aligned_edge=LEFT).shift(DOWN * 0.2)
        )
        q2_val_tex = always_redraw(
            lambda: TexText(f"$Q_2 = {q2_tracker.get_value():.1f} \mu$C", font_size=28)
                .next_to(q1_val_tex, DOWN, aligned_edge=LEFT)
        )
        # qval_label_box = VGroup(q1_val_tex, q2_val_tex)

        # Replace static ones with dynamic ones




        # Remove r_arrow and rhat equations
        self.play(FadeOut(r_arrow), FadeOutByLetter(r_label))

        # 8. Force vectors (Case 1: same sign = repulsive)

        def get_force_vector(q1_sign=1, q2_sign=1):
            force_magnitude =1 * q1_tracker.get_value() * q2_tracker.get_value() / (r_mag**2)
            direction = r_hat if q1_sign * q2_sign > 0 else -r_hat
            return direction * force_magnitude

        # Create static versions for first animation
        initial_f1_arrow = Arrow(p1, p1 - get_force_vector(), fill_color=WHITE, buff=0.0)
        initial_f1_arrow2 = Arrow(p1, p1 + get_force_vector(), fill_color=WHITE, buff=0.0)

        initial_f2_arrow = Arrow(p2, p2 + get_force_vector(), fill_color=WHITE, buff=0.0)

        initial_f1_label = Tex(r"\vec{F}_{12}", font_size=28).next_to(initial_f1_arrow, LEFT)
        initial_f2_label = Tex(r"\vec{F}_{21}", font_size=28).next_to(initial_f2_arrow, RIGHT)

        self.play(DrawBorderThenFill(initial_f1_arrow), DrawBorderThenFill(initial_f1_label))
        self.wait(8)
        initial_q1_val_tex2 = TexText(r"$Q_1 = -3.0 \mu$C", font_size=28).next_to(p2_coords, DOWN, aligned_edge=LEFT).shift(DOWN * 0.2)
        initial_q1_val_tex3 = TexText(r"$Q_1 = 3.0 \mu$C", font_size=28).next_to(p2_coords, DOWN, aligned_edge=LEFT).shift(DOWN * 0.2)
        initial_f1_arrow3 = Arrow(p1, p1 - get_force_vector(), fill_color=WHITE, buff=0.0)
        self.remove(q1_label)
        self.play(ReplacementTransform(initial_q1_val_tex,initial_q1_val_tex2),ReplacementTransform(initial_f1_arrow,initial_f1_arrow2),q1_dot.animate.set_color(BLUE_E),DrawBorderThenFill(q1_label))
        self.wait(4)
        self.remove(q1_label)
        self.play(ReplacementTransform(initial_q1_val_tex2,initial_q1_val_tex3),ReplacementTransform(initial_f1_arrow2,initial_f1_arrow3),q1_dot.animate.set_color(MAROON_D),DrawBorderThenFill(q1_label))
        self.wait(3)
        # Now replace with always_redraw versions
        f1_arrow = always_redraw(lambda: Arrow(
            p1, p1 - get_force_vector(), fill_color=WHITE, buff=0.0))
        f2_arrow = always_redraw(lambda: Arrow(
            p2, p2 + get_force_vector(), fill_color=WHITE, buff=0.0))

        # f1_label = always_redraw(lambda: Tex(r"\vec{F}_{12}", font_size=28).next_to(f1_arrow, LEFT))
        # f2_label = always_redraw(lambda: Tex(r"\vec{F}_{21}", font_size=28).next_to(f2_arrow, RIGHT))


        # self.play(initial_q1_val_tex.animate.set_color(RED_D))


        # Coulomb constant (in suitable units, assuming we're using µC and meters)
        k = 9e9  # Coulomb's constant in N·m²/C²
        r_squared = r_mag**2  # 13.0 from earlier computation

        # Display real numerical vector for force
        def format_sci(x):
            """Convert a float to LaTeX scientific notation like 1.23 × 10^{-3}"""
            base = f"{x:.2e}".split("e")[0]
            exp = int(f"{x:.2e}".split("e")[1])
            return rf"{base} \times 10^{{{exp}}}"

        def format_force_vector1():
            force_mag = k * q1_tracker.get_value() * 1e-12 * q2_tracker.get_value() / r_squared
            fx = force_mag * r_hat[0]
            fy = force_mag * r_hat[1]
            return Tex(
                rf"\vec{{F}}_{{12}} = \begin{{bmatrix}} {format_sci(fx)} \\ {format_sci(fy)} \end{{bmatrix}}",
                font_size=28
            ).shift(3.5*DOWN+ 2*LEFT)

        def format_force_vector2():
            force_mag = k * q1_tracker.get_value() * 1e-12 * q2_tracker.get_value() / r_squared
            fx = force_mag * r_hat21[0]
            fy = force_mag * r_hat21[1]
            return Tex(
                rf"\vec{{F}}_{{21}} = \begin{{bmatrix}} {format_sci(fx)} \\ {format_sci(fy)} \end{{bmatrix}}",
                font_size=28
            ).shift(3.5*DOWN+ 2*RIGHT)

        # Static version for fade-in
        initial_force_vector_tex1 = format_force_vector1()
        initial_force_vector_tex2 = format_force_vector2()


        # Dynamic updating version
        force_vector_tex1 = always_redraw(format_force_vector1)
        force_vector_tex2 = always_redraw(format_force_vector2)


        # Show static version first

        self.wait(2)
        self.play(FadeOutByLetter(initial_f1_label))
        self.play(FadeInByLetter(initial_force_vector_tex1))
        self.wait(6)



        # 10. Show r̂_{21} = - r̂_{12}

        rhat21 = Tex(r"\hat{r}_{21} = -\hat{r}_{12}", font_size=32).next_to(final_rhat, DOWN, aligned_edge=LEFT)
        self.play(FadeInByLetter(rhat21))
        rhat21_calc = Tex(r"\hat{r}_{21} = \begin{bmatrix}\frac{-3}{\sqrt{13}} \\ \frac{-2}{\sqrt{13}}\end{bmatrix}", font_size=36).scale(0.8).next_to(final_rhat, DOWN, aligned_edge=LEFT)
        self.wait(1)
        self.play(ReplacementTransform(rhat21,rhat21_calc))
        self.play(DrawBorderThenFill(initial_f2_arrow), DrawBorderThenFill(initial_f2_label),FadeInByLetter(initial_force_vector_tex2))
        self.wait(24)


        self.play(FadeOutByLetter(initial_f2_label))

        self.remove(initial_q1_val_tex3,initial_q2_val_tex,initial_f1_arrow3, initial_f2_arrow)
        self.add(f1_arrow, f2_arrow, q1_val_tex, q2_val_tex)
        # self.play(RefocusFlash(initial_qval_label_box))

        # Replace with live-updating version
        self.remove(initial_force_vector_tex1,initial_force_vector_tex2)
        self.add(force_vector_tex1,force_vector_tex2)




        self.play(RefocusFlash(q2))
        self.remove(q2_label)
        self.remove(f1_arrow)
        self.add(f1_arrow)
        self.play(q2_dot.animate.set_color(BLUE_E),DrawBorderThenFill(q2_label), q2_tracker.animate.set_value(-4), run_time=2)
        self.wait(1)
        self.play(RefocusFlash(q1))
        self.remove(q1_label)
        self.remove(f1_arrow)
        self.add(f1_arrow)
        self.play(q1_dot.animate.set_color(BLUE_E),DrawBorderThenFill(q1_label),q1_tracker.animate.set_value(-2), run_time=2)
        self.wait(2)
        self.remove(q1_label,q2_label)
        self.remove(f1_arrow)
        self.add(f1_arrow)
        self.play(q1_dot.animate.set_color(MAROON_D),q2_dot.animate.set_color(MAROON_D),DrawBorderThenFill(q1_label),DrawBorderThenFill(q2_label),q1_tracker.animate.set_value(3),q2_tracker.animate.set_value(2), run_time=2)


        # 9. Case 2: Opposite sign = attractive
        # Force directions automatically handled by sign change above
        # f1_label_attract = always_redraw(lambda: Tex(r"\vec{F}_{12}", font_size=28).next_to(f1_arrow, RIGHT))
        # f2_label_attract = always_redraw(lambda: Tex(r"\vec{F}_{21}", font_size=28).next_to(f2_arrow, LEFT))

        # self.play(FadeOut(f1_label), FadeOut(f2_label))
        # self.play(FadeIn(f1_label_attract), FadeIn(f2_label_attract))
        initial_f1_arrow2 = Arrow(p1, p1 - get_force_vector(), fill_color=WHITE, buff=0.0)


        self.wait(10)
        self.remove(q1_val_tex, q2_val_tex,force_vector_tex1,force_vector_tex2,f1_arrow, f2_arrow)
        self.add(initial_q1_val_tex,initial_q2_val_tex,initial_force_vector_tex1,initial_force_vector_tex2,initial_f1_arrow2, initial_f2_arrow)
        self.play(UnDrawBorderThenFadeFill(q1),UnDrawBorderThenFadeFill(q2),UnDrawBorderThenFadeFill(grid),UnDrawBorderThenFadeFill(initial_force_vector_tex1),UnDrawBorderThenFadeFill(initial_force_vector_tex2),UnDrawBorderThenFadeFill(initial_q1_val_tex),UnDrawBorderThenFadeFill(initial_q2_val_tex),UnDrawBorderThenFadeFill(final_rhat),UnDrawBorderThenFadeFill(rhat21_calc),UnDrawBorderThenFadeFill(final_mag),UnDrawBorderThenFadeFill(p1_coords),UnDrawBorderThenFadeFill(p2_coords),UnDrawBorderThenFadeFill(initial_f1_arrow2),UnDrawBorderThenFadeFill(initial_f2_arrow))
        self.wait(1)
        #Is it worth adding variation wrt positions of Q1, Q2? Decide after making 3D version--- could include 3D here by just writing 0 as third column of vectors.


class Coulomb3(InteractiveScene):
    def construct(self):

        frame = self.frame
        frame.reorient(23, 78, 0, (-0.02, -0.62, 0.13), 5.60)

        # 1. Axes
        axes = ThreeDAxes(x_range=[-4, 4], y_range=[-4, 4], z_range=[-2, 2])
        self.play(DrawBorderThenFill(axes))

        # 2. Positions
        p1 = np.array([-2, -1, 0])
        p2 = np.array([2, 1.5, 0])
        p3 = np.array([1, -2, 1])

        # 3. Charges
        q1 = Sphere(radius=0.15, color=BLUE_E).move_to(p1)
        q2 = Sphere(radius=0.15, color=MAROON_D).move_to(p2)
        q3 = Sphere(radius=0.15, color=GREEN_D).move_to(p3)

        q1_val, q2_val, q3_val = 3e-6, 2e-6, -2e-6  # in Coulombs

        # 4. Labels
        q_labels = [
            Tex(r"Q_1", font_size=36).next_to(q1, DOWN),
            Tex(r"Q_2", font_size=36).next_to(q2, UP),
            Tex(r"Q_3", font_size=36).next_to(q3, RIGHT),
        ]
        pos_labels = [
            TexText(r"$P_1 (-2, -1, 0)$", font_size=36).to_corner(UL).shift(DOWN * 0.5),
            TexText(r"$P_2 (2, 1.5, 0)$", font_size=36),
            TexText(r"$P_3 (1, -2, 1)$", font_size=36),
        ]
        pos_labels[1].next_to(pos_labels[0], DOWN, aligned_edge=LEFT)
        pos_labels[2].next_to(pos_labels[1], DOWN, aligned_edge=LEFT)

        charge_labels = [
            TexText(r"$Q_1 = 3.0 \mu$C", font_size=36).next_to(pos_labels[2], DOWN, aligned_edge=LEFT).shift(DOWN * 0.5),
            TexText(r"$Q_2 = 2.0 \mu$C", font_size=36),
            TexText(r"$Q_3 = -2.0 \mu$C", font_size=36),
        ]
        charge_labels[1].next_to(charge_labels[0], DOWN, aligned_edge=LEFT)
        charge_labels[2].next_to(charge_labels[1], DOWN, aligned_edge=LEFT)

        self.play(FadeIn(q1), FadeIn(q2), FadeIn(q3))
        self.wait(1)
        self.play(frame.animate.reorient(0, 0, 0))
        self.wait(1)
        self.play(FadeInByLetter(q_labels[0]),FadeInByLetter(q_labels[1]),FadeInByLetter(q_labels[2]), FadeInByLetter(pos_labels[0]),FadeInByLetter(pos_labels[1]),FadeInByLetter(pos_labels[2]), FadeInByLetter(charge_labels[0]),FadeInByLetter(charge_labels[1]),FadeInByLetter(charge_labels[2]))

        # 5. Compute Coulomb Forces
        k = 8.988e9
        def coulomb_force(qi, qj, pi, pj):
            r_vec = pj - pi
            r_mag = np.linalg.norm(r_vec)
            return k * qi * qj / r_mag**3 * r_vec

        F12_vec = coulomb_force(q1_val, q2_val, p1, p2)
        F13_vec = coulomb_force(q1_val, q3_val, p1, p3)
        F1_net = F12_vec + F13_vec

        # 6. Display vector equations
        def vec_to_tex(vec, name):
            return rf"\vec{{{name}}} = \left({vec[0]:.1e}, {vec[1]:.1e}, {vec[2]:.1e}\right)"

        eq_f12 = Tex(vec_to_tex(F12_vec, "F_{12}"), font_size=30).to_corner(UR).shift(DOWN * 0.5)
        eq_f13 = Tex(vec_to_tex(F13_vec, "F_{13}"), font_size=30).next_to(eq_f12, DOWN, aligned_edge=LEFT)
        eq_f1 = Tex(vec_to_tex(F1_net, "F_1"), font_size=30).next_to(eq_f13, DOWN, aligned_edge=LEFT)

        self.play(Write(eq_f12), Write(eq_f13))
        self.wait(1)

        # 7. Draw force arrows from q1
        def arrow_from_vec(start, vec, color=YELLOW, label=None):
            arrow = Arrow3D(start=start, end=start + vec * -2e2, color=color, thickness=0.04)
            if label:
                label_obj = Tex(label, font_size=28).next_to(arrow, UP)
                return arrow, label_obj
            return arrow

        f12, f12_lbl = arrow_from_vec(p1, F12_vec, YELLOW, r"\vec{F}_{12}")
        f13, f13_lbl = arrow_from_vec(p1, F13_vec, ORANGE, r"\vec{F}_{13}")

        self.play(GrowArrow(f12), FadeIn(f12_lbl))
        self.play(GrowArrow(f13), FadeIn(f13_lbl))

        # 8. Tip-to-tail + Resultant
        tip_f12 = f12.get_end()
        f13_shifted = Arrow3D(start=tip_f12, end=tip_f12 + (F13_vec * 2e-7), color=ORANGE, thickness=0.025)
        f13_shifted_lbl = Tex(r"\vec{F}_{13}", font_size=28).next_to(f13_shifted, DOWN)
        resultant = Arrow3D(start=p1, end=p1 + (F1_net * 2e-7), color=WHITE, thickness=0.03)
        resultant_lbl = Tex(r"\vec{F}_1", font_size=28).next_to(resultant, RIGHT)

        self.play(GrowArrow(f13_shifted), FadeIn(f13_shifted_lbl))
        self.wait(0.5)
        self.play(GrowArrow(resultant), FadeIn(resultant_lbl))
        self.play(Write(eq_f1))

        # 9. Forces on Q2 and Q3
        F21_vec = coulomb_force(q2_val, q1_val, p2, p1)
        F23_vec = coulomb_force(q2_val, q3_val, p2, p3)
        F2_net = F21_vec + F23_vec

        F31_vec = coulomb_force(q3_val, q1_val, p3, p1)
        F32_vec = coulomb_force(q3_val, q2_val, p3, p2)
        F3_net = F31_vec + F32_vec

        f2_arrow = arrow_from_vec(p2, F2_net, GREEN_B)
        f3_arrow = arrow_from_vec(p3, F3_net, RED_B)

        eq_f2 = Tex(vec_to_tex(F2_net, "F_2"), font_size=30).next_to(eq_f1, DOWN, aligned_edge=LEFT).shift(DOWN * 0.5)
        eq_f3 = Tex(vec_to_tex(F3_net, "F_3"), font_size=30).next_to(eq_f2, DOWN, aligned_edge=LEFT)

        self.play(GrowArrow(f2_arrow), Write(eq_f2))
        self.play(GrowArrow(f3_arrow), Write(eq_f3))

        self.wait(4)

        # Fade out
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=2)
        self.wait(1)

class Coulomb3_2D(InteractiveScene):
    def construct(self):

        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_2_Coulombs_Law/audio/elec_2_Coulombs_audio3.mp3')

        # 1. Axes (2D grid)
        grid = NumberPlane(x_range=[-5, 5], y_range=[-3, 3])#, background_line_style={"stroke_opacity": 0.4}
        self.play(DrawBorderThenFill(grid))

        # 2. Positions (all z=0)
        p1 = np.array([-2, -1, 0])
        p2 = np.array([2, 1.5, 0])
        p3 = np.array([1, -2, 0])  # flattened from z=1 to z=0

        # 3. Charges (Dots instead of Spheres)
        q1 = Dot(p1, radius=0.3, fill_color=BLUE_E)
        q2 = Dot(p2, radius=0.3, fill_color=MAROON_D)
        q3 = Dot(p3, radius=0.3, fill_color=GREEN_D)
        confusion_text = TexText(r"(The colours of charges are kept fixed in this example, and have no significance)",font_size=24).to_edge(UP,buff=0.2)
        q1_val = 3e-6
        q2_val = 2e-6
        q3_val = -2e-6
        # 4. Labels
        q_labels = [
            Tex(r"Q_1", font_size=36).next_to(q1, LEFT),
            Tex(r"Q_2", font_size=36).next_to(q2, LEFT),
            Tex(r"Q_3", font_size=36).next_to(q3, RIGHT),
        ]
        pos_labels = [
            TexText(r"$P_1 = (-2, -1)$", font_size=28).to_corner(UL).shift(DOWN * 0.5+LEFT*0.2),
            TexText(r"$P_2 = (2, 1.5)$", font_size=28),
            TexText(r"$P_3 = (1, -2)$", font_size=28),
        ]
        pos_labels[1].next_to(pos_labels[0], DOWN, aligned_edge=LEFT)
        pos_labels[2].next_to(pos_labels[1], DOWN, aligned_edge=LEFT)

        charge_labels = [
            TexText(r"$Q_1 = 3.0 \mu$C", font_size=28).next_to(pos_labels[2], DOWN, aligned_edge=LEFT).shift(DOWN * 0.5).set_color(BLUE_E),
            TexText(r"$Q_2 = 2.0 \mu$C", font_size=28).set_color(MAROON_D),
            TexText(r"$Q_3 = -2.0 \mu$C", font_size=28).set_color(GREEN_D),
        ]
        charge_labels[1].next_to(charge_labels[0], DOWN, aligned_edge=LEFT)
        charge_labels[2].next_to(charge_labels[1], DOWN, aligned_edge=LEFT)

        self.play(DrawBorderThenFill(q1), DrawBorderThenFill(q2), DrawBorderThenFill(q3),FadeInByLetter(confusion_text))
        self.wait(1)
        self.play(FadeInByLetter(q_labels[0]),FadeInByLetter(q_labels[1]),FadeInByLetter(q_labels[2]),FadeInByLetter(pos_labels[0]),FadeInByLetter(pos_labels[1]),FadeInByLetter(pos_labels[2]),FadeInByLetter(charge_labels[0]),FadeInByLetter(charge_labels[1]),FadeInByLetter(charge_labels[2]))
        self.wait(1)
        self.play(FadeOutByLetter(q_labels[0]),FadeOutByLetter(q_labels[1]),FadeOutByLetter(q_labels[2]))
        self.remove(q_labels[0],q_labels[1],q_labels[2])

        overlay_eqs = VGroup()
        step1 = Tex(r"\vec{F}_{1} = \vec{F}_{12} + \vec{F}_{13}", font_size=32)
        step1b = Tex(r"\vec{F}_{2} = \vec{F}_{21} + \vec{F}_{23}", font_size=32)
        step1c = Tex(r"\vec{F}_{3} = \vec{F}_{31} + \vec{F}_{32}", font_size=32)

        step1d = Tex(r"\vec{F}_{i} = \sum_{j\neq i}^{N_Q} \vec{F}_{ij}", font_size=32)
        step2 = TexText(r"$N_Q$: Number of charges", font_size=32).next_to(step1d, DOWN)
        step3 = TexText(r"In other words, the total force on a charge \\is the sum of the forces from every other charge", font_size=20).next_to(step2, DOWN)


        overlay_eqs.add(step1, step1b, step1c, step1d, step2,step3)
        overlay_eqs.move_to(ORIGIN).shift(2.5*LEFT+1.5*UP)
        underlay_rect = SurroundingRectangle(overlay_eqs, color=BLACK, fill_opacity=0.75, fill_color=BLACK, buff=0.4)
        # self.add(underlay_rect)  # Ensure it's underneath
        self.wait(10)
        self.play(FadeOutByLetter(confusion_text))
        self.remove(confusion_text)
        # self.play(FadeInByLetter(step2))

        # 5. Coulomb force computation
        k = 8.988e9
        def coulomb_force(qi, qj, pi, pj):
            r_vec = pi - pj
            r_mag = np.linalg.norm(r_vec)
            return k * qi * qj / r_mag**3 * r_vec

        F12_vec = coulomb_force(q1_val, q2_val, p1, p2)
        F13_vec = coulomb_force(q1_val, q3_val, p1, p3)
        F1_net = F12_vec + F13_vec

        # 6. Vector equations
        # def vec_to_tex(vec, name):
        #     return rf"\vec{{{name}}} = \left({vec[0]:.1e}, {vec[1]:.1e}\right)"
        def vec_to_tex(vec, name):
            def format_sci(val):
                if val == 0:
                    return "0"
                mantissa, exp = f"{val:.2e}".split("e")
                exp = int(exp)  # removes '+' and leading zeros
                return rf"{mantissa} \times 10^{{{exp}}}"

            x_str = format_sci(vec[0])
            y_str = format_sci(vec[1])
            return (
                rf"\vec{{{name}}} = \begin{{bmatrix}} {x_str} \\ {y_str} \end{{bmatrix}}"
            )


        eq_f12 = Tex(vec_to_tex(F12_vec, "F_{12}"), font_size=28).shift(3.5 * DOWN + 4 * LEFT)
        eq_f13 = Tex(vec_to_tex(F13_vec, "F_{13}"), font_size=28).next_to(eq_f12, RIGHT, buff=1.5)
        eq_f1 = Tex(vec_to_tex(F1_net, "F_1"), font_size=28).next_to(eq_f13, RIGHT, buff=1.5)

        self.play(FadeInByLetter(eq_f12), FadeInByLetter(eq_f13))

        # 7. Arrows (2D)
        def arrow_from_vec(start, vec, color=YELLOW, label=None, scale=2e2):
            end = start + vec * scale
            arrow = Arrow(start, end, fill_color=color, buff=0.0)
            label_obj = Tex(label, font_size=28).next_to(arrow, UP) if label else None
            return (arrow, label_obj) if label else arrow

        f12, f12_lbl = arrow_from_vec(p1, F12_vec * 2, MAROON_D, r"\vec{F}_{12}")
        f13, f13_lbl = arrow_from_vec(p1, F13_vec * 2, GREEN_D, r"\vec{F}_{13}")
        f12_lbl.set_color(MAROON_D).shift(LEFT*0.4+DOWN*0.5)
        f13_lbl.shift(0.5*DOWN).set_color(GREEN_D)

        self.play(GrowArrow(f12), FadeInByLetter(f12_lbl))
        self.play(GrowArrow(f13), FadeInByLetter(f13_lbl))

        # 8. Tip-to-tail & resultant
        f13_shifted = Arrow(f12.get_end(), f12.get_end() + F13_vec * 4e2, color=ORANGE, buff=0.0)
        f13_shifted_lbl = Tex(r"\vec{F}_{13}", font_size=28).next_to(f13_shifted, DOWN)

        resultant = Arrow(p1, p1 + F1_net * 4e2, color=WHITE, buff=0.0)
        resultant_lbl = Tex(r"\vec{F}_1", font_size=28).next_to(resultant, RIGHT).shift(0.5*LEFT)
        # self.play(f13.animate.move_to)

        self.wait(6)


        self.play(
            f13.animate.put_start_and_end_on(
                f12.get_end(),
                f12.get_end() + F13_vec * 4e2
            ),
            f13_lbl.animate.shift(0.7*DOWN+0.5*LEFT),
        )
        self.wait(1)

        # self.play(GrowArrow(f13_shifted), FadeIn(f13_shifted_lbl))
        self.play(GrowArrow(resultant), FadeInByLetter(resultant_lbl))

        self.play(DrawBorderThenFill(underlay_rect))

        self.play(FadeInByLetter(step1))
        self.wait(1)
        self.play(FadeInByLetter(eq_f1))

        # 9. Other net forces
        self.wait(2)

        self.play(
            FadeOutByLetter(eq_f12),
            FadeOutByLetter(eq_f13),
            FadeOut(f12),
            FadeOut(f13),
            FadeOutByLetter(f12_lbl),
            FadeOutByLetter(f13_lbl),
        )
        self.remove(eq_f12,eq_f13,f12,f13,f12_lbl,f13_lbl)
        self.play(eq_f1.animate.move_to(eq_f12.get_center()))


        F2_net = coulomb_force(q2_val, q1_val, p2, p1) * 2 + coulomb_force(q2_val, q3_val, p2, p3) * 2
        F3_net = coulomb_force(q3_val, q1_val, p3, p1) * 2 + coulomb_force(q3_val, q2_val, p3, p2) * 2

        f2_arrow, f2_arrow_lbl = arrow_from_vec(p2, F2_net, WHITE, r"\vec{F}_{2}")
        f2_arrow_lbl.shift(0.2*RIGHT+0.5*DOWN)
        f3_arrow, f3_arrow_lbl = arrow_from_vec(p3, F3_net, WHITE, r"\vec{F}_{3}")
        f3_arrow_lbl.shift(0.8*DOWN)



        eq_f2 = Tex(vec_to_tex(F2_net, "F_2"), font_size=30).next_to(eq_f1, RIGHT, buff=1.5)
        eq_f3 = Tex(vec_to_tex(F3_net, "F_3"), font_size=30).next_to(eq_f2, RIGHT, buff=1.5)
        self.play(ReplacementTransform(step1,step1b))
        self.play(GrowArrow(f2_arrow), FadeInByLetter(eq_f2), FadeInByLetter(f2_arrow_lbl))
        self.play(ReplacementTransform(step1b,step1c))
        self.play(GrowArrow(f3_arrow), FadeInByLetter(eq_f3), FadeInByLetter(f3_arrow_lbl))
        self.wait(16)
        self.play(ReplacementTransform(step1c,step1d))
        self.play(FadeInByLetter(step2))
        self.play(FadeInByLetter(step3))
        self.wait(15)

        # Fade out everything
        self.play(*[
            UnDrawBorderThenFadeFill(m) for m in self.mobjects
            if isinstance(m, VMobject)
        ], run_time=2)
        self.wait(1)


class Coulomb4(InteractiveScene):
    def construct(self):

        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_2_Coulombs_Law/audio/elec_2_Coulombs_audio4.mp3')

        # 1. Initial setup with two charges (no grid)
        p1 = np.array([-2.5, 0, 0])
        p2 = np.array([2.5, 0, 0])
        
        # Start with point-like charges
        q1 = Dot(p1, radius=0.15, fill_color=BLUE_E)
        q2 = Dot(p2, radius=0.15, fill_color=MAROON_D)
        
        # Labels
        q1_label = Tex(r"Q_1", font_size=36).next_to(q1, DOWN, buff=0.3)
        q2_label = Tex(r"Q_2", font_size=36).next_to(q2, DOWN, buff=0.3)
        
        # Distance line and label
        distance_line = DashedLine(p1, p2, color=YELLOW_A)
        r_label = Tex(r"r", font_size=32).move_to((p1 + p2) / 2).shift(UP * 0.4)
        
        self.play(
            DrawBorderThenFill(q1), 
            DrawBorderThenFill(q2),
            FadeInByLetter(q1_label),
            FadeInByLetter(q2_label)
        )
        self.play(DrawBorderThenFill(distance_line), FadeInByLetter(r_label))
        
        # 2. Coulomb's law equation
        coulomb_eq = Tex(
            r"\vec{F} = k \frac{Q_1 Q_2}{r^2} \hat{r}",
            font_size=48
        ).to_edge(UP, buff=1.5)
        spherepoint_text = TexText(
            "What even are these charged spheres?",
            font_size=36
        ).to_edge(UP, buff=0.5)
        self.play(FadeInByLetter(coulomb_eq))
        self.wait(18)
        
        # 3. Transition to discussing electrons and protons
        electron_proton_text = TexText(
            "What about electrons and protons?",
            font_size=36
        ).to_edge(UP, buff=0.5)
        
        self.play(FadeInByLetter(electron_proton_text),FadeOutByLetter(coulomb_eq))
        self.remove(coulomb_eq)
        # Create tiny electron and proton representations
        electron = GlowDot(np.array([-1, -1.5, 0]), radius=0.15, color=BLUE)
        proton = GlowDot(np.array([1, -1.5, 0]), radius=0.15, color=RED)
        
        electron_label = Tex(r"e^-", font_size=24).next_to(electron, DOWN)
        proton_label = Tex(r"p^+", font_size=24).next_to(proton, DOWN)
        
        complexity_text = TexText(
            "Coulomb's law applies, alongside\\\\quantum mechanical effects",
            font_size=28
        ).next_to(proton, RIGHT, buff=1.5)

        self.wait(17)
        
        self.play(
            FadeIn(electron), FadeIn(proton),
            FadeInByLetter(electron_label), FadeInByLetter(proton_label)
        )
        self.wait(4)
        self.play(FadeIn(complexity_text))
        self.wait(10)
        
        # 4. Fade out electron/proton discussion and return to macroscopic charges
        self.play(
            FadeOut(electron), FadeOut(proton),
            FadeOutByLetter(electron_label), FadeOutByLetter(proton_label),
            FadeOutByLetter(complexity_text)
        )
        self.remove(complexity_text,electron_label,proton_label)
        
        macroscopic_text = TexText(
            "Macroscopic charged spheres",
            font_size=36
        ).to_edge(UP, buff=0.5)
        self.wait(1)
        
        self.play(ReplacementTransform(electron_proton_text, macroscopic_text))
        self.wait(2)
        
        # 5. Transform point charges to spheres
        sphere1 = Circle(radius=0.4, fill_color=BLUE_E, fill_opacity=0.7, stroke_color=BLUE_E)
        sphere2 = Circle(radius=0.4, fill_color=MAROON_D, fill_opacity=0.7, stroke_color=MAROON_D)
        sphere1.move_to(p1)
        sphere2.move_to(p2)
        
        # Add charge distribution indicators (+ and - signs)
        plus_signs = VGroup(*[
            Tex("+", font_size=16).move_to(sphere2.get_center() + 0.2 * np.array([np.cos(i*PI/3), np.sin(i*PI/3), 0]))
            for i in range(6)
        ]).set_color(WHITE)
        
        minus_signs = VGroup(*[
            Tex("-", font_size=16).move_to(sphere1.get_center() + 0.2 * np.array([np.cos(i*PI/3 + PI/6), np.sin(i*PI/3 + PI/6), 0]))
            for i in range(6)
        ]).set_color(WHITE)
        
        description_text = TexText(
            "Conducting spheres with\\\\surplus/shortage of electrons",
            font_size=28
        ).to_corner(DR, buff=1)
        
        self.play(
            Transform(q1, sphere1),
            Transform(q2, sphere2),
        )
        self.wait(4)
        self.play(
            DrawBorderThenFill(plus_signs), DrawBorderThenFill(minus_signs),
            FadeInByLetter(description_text)
        )
        self.wait(9)
        
        # 6. Key condition: r >> radius
        condition_text = TexText(
            "Key condition for Coulomb's law:",
            font_size=32
        ).to_edge(UP, buff=0.5)
        
        condition_eq = Tex(
            r"r \gg R_1, R_2",
            font_size=40
        ).next_to(condition_text, DOWN, buff=0.2)
        
        condition_explanation = TexText(
            "Distance must be much greater\\\\than sphere radii\\\\ (so they are effectively point charges!)",
            font_size=28
        ).next_to(condition_eq, DOWN, buff=0.2)
        
        self.play(
            ReplacementTransform(macroscopic_text, condition_text),
            FadeOutByLetter(description_text)
        )
        self.remove(description_text)
        self.wait(3)
        self.play(FadeInByLetter(condition_eq))
        self.play(FadeInByLetter(condition_explanation))
        
        # 7. Animation showing the radius condition
        # Add radius indicators
        radius1_line = Line(sphere1.get_center(), sphere1.get_center() + np.array([0.4, 0, 0]), color=YELLOW)
        radius2_line = Line(sphere2.get_center(), sphere2.get_center() + np.array([0.4, 0, 0]), color=YELLOW)
        R1_label = Tex(r"R_1", font_size=24).next_to(radius1_line, UP, buff=0.1)
        R2_label = Tex(r"R_2", font_size=24).next_to(radius2_line, UP, buff=0.1)
        
        self.play(
            DrawBorderThenFill(radius1_line), DrawBorderThenFill(radius2_line),
            FadeInByLetter(R1_label), FadeInByLetter(R2_label)
        )
        self.wait(1)
        
        # 8. Animate violation of the condition (spheres getting larger)
        violation_text = TexText(
            "When $r \\approx R$: Charge distribution\\\\within spheres complicates interaction",
            font_size=28,
            color=YELLOW
        ).to_corner(DL, buff=1)
        
        # Scale up the spheres to show violation
        large_sphere1 = Circle(radius=1.2, fill_color=BLUE_E, fill_opacity=0.7, stroke_color=BLUE_E)
        large_sphere2 = Circle(radius=1.2, fill_color=MAROON_D, fill_opacity=0.7, stroke_color=MAROON_D)
        large_sphere1.move_to(p1)
        large_sphere2.move_to(p2)
        
        # Adjust charge signs for larger spheres
        large_plus_signs = VGroup(*[
            Tex("+", font_size=20).move_to(large_sphere2.get_center() + 0.8 * np.array([np.cos(i*PI/4), np.sin(i*PI/4), 0]))
            for i in range(8)
        ]).set_color(WHITE)
        
        large_minus_signs = VGroup(*[
            Tex("-", font_size=20).move_to(large_sphere1.get_center() + 0.8 * np.array([np.cos(i*PI/4 + PI/8), np.sin(i*PI/4 + PI/8), 0]))
            for i in range(8)
        ]).set_color(WHITE)
        
        # New radius lines
        large_radius1_line = Line(large_sphere1.get_center(), large_sphere1.get_center() + np.array([1.2, 0, 0]), color=YELLOW)
        large_radius2_line = Line(large_sphere2.get_center(), large_sphere2.get_center() + np.array([1.2, 0, 0]), color=YELLOW)
        
        self.play(FadeInByLetter(violation_text))
            # Keep labels in roughly the same position
        self.play(
            Transform(q1, large_sphere1),
            Transform(q2, large_sphere2),
            Transform(plus_signs, large_plus_signs),
            Transform(minus_signs, large_minus_signs),
            Transform(radius1_line, large_radius1_line),
            Transform(radius2_line, large_radius2_line),
            R1_label.animate.next_to(large_radius1_line.get_end(), RIGHT, buff=0.1),
            R2_label.animate.next_to(large_radius2_line.get_end(), RIGHT, buff=0.1),
        )
        
        # Add warning indicator
        warning_symbol = Tex(r"\times", font_size=60, color=RED).move_to(ORIGIN).shift(UP * 1)
        self.play(DrawBorderThenFill(warning_symbol))
        self.wait(2)
        
        # 9. Return to valid condition
        valid_text = TexText(
            "Valid: $r \\gg R$",
            font_size=28,
            color=GREEN
        ).to_corner(DL, buff=1)
        
            # ReplacementTransform(violation_text, valid_text),
        self.play(
            FadeOutByLetter(violation_text),
            UnDrawBorderThenFadeFill(warning_symbol)
        )
        self.remove(violation_text)
        
        # Return to smaller spheres
        self.play(
            Transform(q1, sphere1),
            Transform(q2, sphere2),
            Transform(plus_signs, VGroup(*[
                Tex("+", font_size=16).move_to(sphere2.get_center() + 0.2 * np.array([np.cos(i*PI/3), np.sin(i*PI/3), 0]))
                for i in range(6)
            ]).set_color(WHITE)),
            Transform(minus_signs, VGroup(*[
                Tex("-", font_size=16).move_to(sphere1.get_center() + 0.2 * np.array([np.cos(i*PI/3 + PI/6), np.sin(i*PI/3 + PI/6), 0]))
                for i in range(6)
            ]).set_color(WHITE)),
            Transform(radius1_line, Line(sphere1.get_center(), sphere1.get_center() + np.array([0.4, 0, 0]), color=BLUE_E)),
            Transform(radius2_line, Line(sphere2.get_center(), sphere2.get_center() + np.array([0.4, 0, 0]), color=MAROON_D)),
            R1_label.animate.next_to(sphere1.get_center() + np.array([0.4, 0, 0]), UP, buff=0.1),
            R2_label.animate.next_to(sphere2.get_center() + np.array([0.4, 0, 0]), UP, buff=0.1),
        )
        
        # Add checkmark
        check_symbol = Tex(r"\checkmark", font_size=60, color=GREEN).move_to(ORIGIN).shift(UP * 1)
        self.play(DrawBorderThenFill(check_symbol))
        self.wait(15)
        
        # 10. Final summary
        summary_text = TexText(
            "This foundation enables us to analyze\\\\wires, plates, and other geometries",
            font_size=32
        ).to_edge(DOWN, buff=1)
        
        self.play(
            UnDrawBorderThenFadeFill(check_symbol),
            FadeInByLetter(summary_text)
        )
        self.wait(10)
        
        # 11. Fade out everything

        def is_visible(mobject):
            return (
                (hasattr(mobject, "get_fill_opacity") and mobject.get_fill_opacity() > 0) or
                (hasattr(mobject, "get_stroke_opacity") and mobject.get_stroke_opacity() > 0)
            )

        self.play(*[
            UnDrawBorderThenFadeFill(m) for m in self.mobjects
            if isinstance(m, VMobject) and is_visible(m)
        ], run_time=2)

        self.wait(1)

class Coulomb5(InteractiveScene):
    def construct(self):

        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_2_Coulombs_Law/audio/elec_2_Coulombs_audio5.mp3')

        # 1. Setup with two charges and Coulomb's law
        p1 = np.array([-2.5, 0, 0])
        p2 = np.array([2.5, 0, 0])
        
        # Charges as spheres (consistent with end of Coulomb4)
        q1 = Circle(radius=0.4, fill_color=BLUE_E, fill_opacity=0.7, stroke_color=BLUE_E).move_to(p1)
        q2 = Circle(radius=0.4, fill_color=MAROON_D, fill_opacity=0.7, stroke_color=MAROON_D).move_to(p2)
        
        # Labels
        q1_label = Tex(r"Q_1", font_size=36).next_to(q1, DOWN, buff=0.3)
        q2_label = Tex(r"Q_2", font_size=36).next_to(q2, DOWN, buff=0.3)
        
        # Distance line and label
        distance_line = DashedLine(p1, p2, color=YELLOW_A)
        r_label = Tex(r"r", font_size=32).move_to((p1 + p2) / 2).shift(UP * 0.4)
        
        # Coulomb's law equation
        coulomb_eq = Tex(
            r"\vec{F} = k \frac{Q_1 Q_2}{r^2} \hat{r}",
            font_size=48
        ).to_edge(UP, buff=1.5)
        
        self.play(
            DrawBorderThenFill(q1), DrawBorderThenFill(q2),
            FadeInByLetter(q1_label), FadeInByLetter(q2_label),
            DrawBorderThenFill(distance_line), FadeInByLetter(r_label),
            FadeInByLetter(coulomb_eq)
        )
        self.wait(2)
        
        # 2. Question about the origin
        origin_text = TexText(
            "Where does this expression come from?",
            font_size=36
        ).to_edge(UP, buff=0.5)
        
        self.play(FadeInByLetter(origin_text))
        self.wait(12)
        
        # 3. Historical context
        historical_text = TexText(
            "Originally demonstrated experimentally\\\\by Charles-Augustin de Coulomb",
            font_size=32
        ).to_edge(UP, buff=0.5)
        
        experimental_note = TexText(
            "1780s: Demonstrated experimentally\\\\from charged sphere interactions",
            font_size=28
        ).to_corner(UR, buff=1.75).shift(0.75*RIGHT)
        
        # self.play(ReplacementTransform(origin_text, historical_text))
        # self.play(FadeInByLetter(experimental_note))
        # self.wait(2)
        
        # 4. Modern derivation from Gauss's law
        gauss_text = TexText(
            "1860s: Derived from Gauss's law\\\\",
            font_size=28
        ).next_to(experimental_note,DOWN, buff=0.5)
        
        # self.play(
        #     ReplacementTransform(historical_text, gauss_text),
        #     FadeOutByLetter(experimental_note)
        # )
        # self.remove(experimental_note)
        self.play(ReplacementTransform(origin_text, experimental_note))
        self.wait(14)
        self.play(FadeInByLetter(gauss_text))
        self.wait(18)
        
        # 5. Focus on the constant k
        k_focus_text = TexText(
            "What does the constant $k$ actually mean?",
            font_size=36
        ).to_edge(UP, buff=0.5)
        self.play(coulomb_eq[3].animate.set_color(RED_D),FadeInByLetter(k_focus_text),FadeOutByLetter(experimental_note),FadeOutByLetter(gauss_text))
        self.remove(experimental_note,gauss_text)
        # self.play(ReplacementTransform(gauss_text, k_focus_text))
        
        # Highlight k in a separate equation
        k_eq = Tex(
            r"k = \frac{1}{4\pi\varepsilon_0}",
            font_size=44
        ).next_to(coulomb_eq,RIGHT).shift(2.5*RIGHT)
        k_eq[0].set_color(RED_D)
        self.wait(1)
        
        self.play(FadeInByLetter(k_eq))
        self.wait(2)
        
        # 6. Explain epsilon_0
        epsilon_text = TexText(
            "$\\varepsilon_0$: permittivity of free space",
            font_size=28
        ).next_to(k_eq,DOWN, buff=0.5)
        
        epsilon_explanation = TexText(
            "$\Rightarrow$ Decides how large the force is\\\\in a vacuum (empty space)",
            font_size=24
        ).next_to(k_eq, DOWN, buff=1)
        
        epsilon_value = Tex(
            r"\varepsilon_0 \approx 8.85 \times 10^{-12} \text{ C}^2\text{N}^{-1}\text{m}^{-2}",
            font_size=28
        ).next_to(k_eq, DOWN, buff=0.5)
        JCM_text = TexText(
            r"James Clerk Maxwell (1860s)",
            font_size=24
        ).next_to(epsilon_value, DOWN, buff=0.3)
        
        self.play(ReplacementTransform(k_focus_text, epsilon_text))
        self.play(FadeInByLetter(epsilon_explanation))
        self.wait(31)
        self.play(ReplacementTransform(epsilon_text,epsilon_value),FadeOutByLetter(epsilon_explanation))
        self.wait(12)
        self.play(FadeInByLetter(JCM_text))
        self.wait(5)
        # 7. Clear and focus on the 1/4π factor
            # FadeOutByLetter(epsilon_text),
            # FadeOutByLetter(epsilon_explanation),
        self.play(
            FadeOutByLetter(epsilon_value),FadeOutByLetter(JCM_text)
        )
        self.remove(epsilon_text, epsilon_explanation, epsilon_value, JCM_text)
        
        fourpi_text = TexText(
            "But where does $\\frac{1}{4\\pi}$ come from?",
            font_size=36
        ).to_edge(UP, buff=0.5)
        
        self.play(FadeInByLetter(fourpi_text))
        self.wait(6)
        
        # 8. Rewrite Coulomb's law with new k
        new_coulomb_eq = Tex(
            r"\vec{F} = \frac{Q_1 Q_2}{\varepsilon_0 4\pi r^2} \hat{r}",
            font_size=40
        ).move_to(coulomb_eq)
        
        self.play(ReplacementTransform(coulomb_eq, new_coulomb_eq),FadeOutByLetter(k_eq))
        self.remove(k_eq)
        self.wait(7)
        
        # 9. Highlight the denominator
        denominator_highlight = SurroundingRectangle(
            new_coulomb_eq[10:14],  # Highlighting "4πε₀r²"
            color=YELLOW,
            buff=0.1
        )
        
        surface_area_text = TexText(
            # "$4\\pi r^2$ is the surface area of a sphere!",
            "Surface area of a sphere",
            font_size=32
        ).next_to(new_coulomb_eq[14], RIGHT, buff=0.5).shift(0.45*DOWN).set_color(RED_D)

        
        # self.play(DrawBorderThenFill(denominator_highlight))
        self.play(new_coulomb_eq[10:14].animate.set_color(RED_D),FadeInByLetter(surface_area_text))
        self.wait(5)
        
        # 10. Animate the spherical spreading concept
            # UnDrawBorderThenFadeFill(denominator_highlight)
        self.play(
            FadeOutByLetter(fourpi_text),
            FadeOutByLetter(surface_area_text),
            FadeOutByLetter(new_coulomb_eq),
        )
        self.remove(fourpi_text, surface_area_text, new_coulomb_eq)
        
        spreading_text = TexText(
            "Force weakens as it spreads\\\\out in all directions",
            font_size=32
        ).to_edge(UP, buff=0.5)
        
        # self.play(FadeInByLetter(spreading_text))
        
        # Create expanding spheres centered at q1
        sphere_radii = [1, 2, 3, 4]
        colors = [YELLOW_A, YELLOW_B, YELLOW_C, YELLOW_D]
        
        # Start with small sphere
        expanding_sphere = Circle(
            radius=1, 
            stroke_color=YELLOW_A, 
            stroke_width=3,
            fill_opacity=0
        ).move_to(p1)
        
        # Move Q2 to the edge of the initial sphere
        new_p2 = p1 + np.array([1, 0, 0])  # radius=1 to the right of q1
        # q2.move_to(new_p2)
        # q2_label.next_to(q2, DOWN, buff=0.3)
        
        # Update distance line and label for initial position
        distance_line_2 = DashedLine(p1, new_p2, color=YELLOW_A)
        r_label_2 = Tex(r"r", font_size=32).move_to((p1 + new_p2) / 2).shift(UP * 0.4)
        
        # Area label that will update
        area_label = Tex(
            r"A = 4\pi r^2 = 4\pi \cdot 1^2 = 4\pi",
            font_size=28
        ).to_corner(DR, buff=1)
        # distance_line_new = DashedLine(p1, new_p2, color=YELLOW_A)
        # r_label_new = Tex(r"r", font_size=32).move_to((p1 + new_p2) / 2).shift(UP * 0.4)
        
        self.play(
            DrawBorderThenFill(expanding_sphere),
            q2.animate.move_to(new_p2),
            q2_label.animate.move_to(new_p2).shift(1*RIGHT),
            UnDrawBorderThenFadeFill(distance_line),
            DrawBorderThenFill(distance_line_2),
            FadeOutByLetter(r_label),
            FadeInByLetter(r_label_2)
        )
        self.remove(r_label)
        self.play(FadeInByLetter(area_label))
        self.wait(1)
        
        # Animate expanding sphere with changing area
        for i, (radius, color) in enumerate(zip(sphere_radii[1:], colors[1:]), 1):
            new_sphere = Circle(
                radius=radius,
                stroke_color=color,
                stroke_width=3,
                fill_opacity=0
            ).move_to(p1)
            
            # Calculate new position for Q2 at the edge of the sphere
            new_p2 = p1 + np.array([radius, 0, 0])
            
            new_area_label = Tex(
                f"A = 4\\pi r^2 = 4\\pi \\cdot {radius}^2 = {4*radius**2}\\pi",
                font_size=28
            ).to_corner(DR, buff=1)
            
            new_distance_line = DashedLine(p1, new_p2, color=YELLOW_A)
            new_r_label = Tex(r"r", font_size=32).move_to((p1 + new_p2) / 2).shift(UP * 0.4)
            
            self.play(
                Transform(expanding_sphere, new_sphere),
                Transform(area_label, new_area_label),
                q2.animate.move_to(new_p2),
                q2_label.animate.move_to(new_p2).shift(1*RIGHT),
                Transform(distance_line_2, new_distance_line),
                Transform(r_label_2, new_r_label),
                run_time=1.5
            )
            self.wait(1)
        
        # 11. Show inverse square relationship
        inverse_square_text = TexText(
            "This is the inverse square law:\\\\Force $\\propto \\frac{1}{r^2}$",
            font_size=32
        ).to_edge(UP, buff=0.5)
        
        physics_note = TexText(
            "Appears throughout physics:\\\\gravity, light intensity, sound...",
            font_size=28
        ).to_corner(UL, buff=1)
        
        # self.play(ReplacementTransform(spreading_text, inverse_square_text))
        # self.play(FadeInByLetter(inverse_square_text))
        self.wait(3)
        
        # 12. Final summary with original equation
        final_eq = Tex(
            r"\vec{F} = \frac{1}{4\pi\varepsilon_0} \frac{Q_1 Q_2}{r^2} \hat{r}",
            font_size=40
        ).move_to(new_coulomb_eq)
        
        summary_text = TexText(
            "The $\\frac{1}{4\\pi}$ factor reflects the\\\\three-dimensional spreading of force",
            font_size=28
        ).next_to(final_eq, DOWN, buff=0.8)
        
        # self.play(
        #     ReplacementTransform(new_coulomb_eq, final_eq),
        #     Transform(area_label, summary_text)
        # )
        
        # 13. Fade out everything
        def is_visible(mobject):
            return (
                (hasattr(mobject, "get_fill_opacity") and mobject.get_fill_opacity() > 0) or
                (hasattr(mobject, "get_stroke_opacity") and mobject.get_stroke_opacity() > 0)
            )

        self.play(*[
            UnDrawBorderThenFadeFill(m) for m in self.mobjects
            if isinstance(m, VMobject) and is_visible(m)
        ], run_time=2)

        self.wait(1)

class Coulomb6(InteractiveScene):
    def construct(self):
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_2_Coulombs_Law/audio/elec_2_Coulombs_audio6.mp3')


        # 1. Add Grid and coordinate system
        # grid = NumberPlane(x_range=[-5, 5, 1], y_range=[-3, 3, 1])
        # self.play(DrawBorderThenFill(grid))

        # 2. Define charge positions
        p1 = np.array([-2, 0, 0])         # Q1 at (-2, 0)
        p2 = np.array([2, 0, 0])          # Q2 at (2, 0)
        overlay_center = (p1 + p2) / 2

        # 3. Create charges
        q1_dot = Dot(p1, radius=0.3, fill_color=GREEN_E)
        q1_label = TexText(r"$Q_1$", font_size=36).move_to(p1)

        q2_dot = Dot(p2, radius=0.3, fill_color=MAROON_D)
        q2_label = TexText(r"$Q_2$", font_size=36).move_to(p2)

        q1 = VGroup(q1_dot, q1_label)
        q2 = VGroup(q2_dot, q2_label)

        self.play(DrawBorderThenFill(q1), DrawBorderThenFill(q2))


        # 4. Show Coulomb's law with relative permittivity
        coulomb_eq_old = Tex(r"\vec{F} = \frac{1}{4\pi\varepsilon_0} \frac{Q_1 Q_2}{r^2}\hat{r}", font_size=40)
        coulomb_eq_old.move_to(ORIGIN).shift(UP * 2)


        coulomb_eq = Tex(r"\vec{F} = \frac{1}{4\pi\varepsilon_0 \varepsilon_r} \frac{Q_1 Q_2}{r^2}\hat{r}", font_size=40)
        coulomb_eq.move_to(ORIGIN).shift(UP * 2)
        
        self.play(FadeInByLetter(coulomb_eq_old))
        self.wait(22)
        self.play(ReplacementTransform(coulomb_eq_old,coulomb_eq))
        rel_perm_text = TexText(r"$\varepsilon_r$: Relative Permittivity", font_size=32).next_to(coulomb_eq,DOWN,buff = 0.2)
        self.wait(1)
        self.play(FadeInByLetter(rel_perm_text))

        eff_perm_text = TexText(r"$\varepsilon = \varepsilon_0 \varepsilon_r$", font_size=40).next_to(coulomb_eq,RIGHT,buff = 1).shift(0.3*UP)
        eff_perm_text2 = TexText(r"$\varepsilon$: Effective Permittivity", font_size=32).next_to(eff_perm_text,DOWN, aligned_edge=LEFT)
        self.wait(4)
        self.play(FadeInByLetter(eff_perm_text))
        self.play(FadeInByLetter(eff_perm_text2))
        self.wait(1)



        # Move equation to corner and fade
        # self.play(coulomb_eq.animate.scale(0.6).to_corner(UR))
        # self.play(coulomb_eq.animate.set_opacity(0.3))

        # 5. Medium and epsilon_r display
        medium_label = TexText(r"Medium:", font_size=32).to_corner(UL).shift(DOWN * 0.5)
        medium_value = TexText(r"Vacuum", font_size=32).next_to(medium_label, RIGHT, buff=0.3)
        
        eps_r_label = Tex(r"\varepsilon_r =", font_size=32).next_to(medium_label, DOWN, aligned_edge=LEFT)
        eps_r_value = Tex(r"1.0", font_size=32).next_to(eps_r_label, RIGHT, buff=0.3)

        q1_val_tex = TexText(r"$Q_1 =3\mu$C", font_size=32).next_to(eps_r_label, DOWN, aligned_edge=LEFT,buff = 0.5)
        q2_val_tex = TexText(r"$Q_2 =2\mu$C", font_size=32).next_to(q1_val_tex, DOWN, aligned_edge=LEFT)
        r_val_tex = TexText(r"$r = 4$ $m$", font_size=32).next_to(q2_val_tex, DOWN, aligned_edge=LEFT,buff = 0.5)


        self.play(FadeInByLetter(medium_label), FadeInByLetter(medium_value),FadeInByLetter(eps_r_label), FadeInByLetter(eps_r_value),FadeInByLetter(q1_val_tex),FadeInByLetter(q2_val_tex),FadeInByLetter(r_val_tex))


        # 6. Setup force calculation parameters
        q1_val = 3.0  # µC
        q2_val = 2.0  # µC
        r_distance = 4.0  # meters (distance between charges)
        k = 9e9  # Coulomb's constant in N·m²/C²

        # Value tracker for relative permittivity
        eps_r_tracker = ValueTracker(1.0)

        # Dynamic epsilon_r value display
        eps_r_dynamic = always_redraw(
            lambda: Tex(f"{eps_r_tracker.get_value():.3f}", font_size=32)
                .next_to(eps_r_label, RIGHT, buff=0.3)
        )

        # Replace static with dynamic
        self.remove(eps_r_value)
        self.add(eps_r_dynamic)
        def get_fullscreen_overlay(color):
            overlay = Rectangle(width=FRAME_WIDTH + 1, height=FRAME_HEIGHT + 1)
            overlay.set_fill(color, opacity=1)
            overlay.set_stroke(width=0)
            overlay.z_index = -10  # Ensure it renders behind everything
            return overlay




        # 7. Force calculation function
        def get_force_magnitude():
            return k * q1_val * 1e-12 * q2_val / (eps_r_tracker.get_value() * r_distance**2)

        def get_force_vector_left():
            force_mag = get_force_magnitude()*6e2
            return np.array([-force_mag, 0, 0])  # Scale for visualization

        def get_force_vector_right():
            force_mag = get_force_magnitude()*6e2
            return np.array([force_mag, 0, 0])  # Scale for visualization

        # 8. Force arrows (repulsive forces)
        f1_arrow = always_redraw(lambda: Arrow(
            p1, p1 + get_force_vector_left(), fill_color=WHITE, stroke_width=0.1, buff=0.0))
        f2_arrow = always_redraw(lambda: Arrow(
            p2, p2 + get_force_vector_right(), fill_color=WHITE, stroke_width=0.1, buff=0.0))

        initial_f1_arrow = Arrow(p1, p1 + get_force_vector_left(), fill_color=WHITE, stroke_width=0.1, buff=0.0)
        initial_f2_arrow = Arrow(p2, p2 + get_force_vector_right(), fill_color=WHITE, stroke_width=0.1, buff=0.0)




        # f1_label = always_redraw(lambda: Tex(r"\vec{F}_{12}", font_size=28).next_to(f1_arrow, LEFT))
        # f2_label = always_redraw(lambda: Tex(r"\vec{F}_{21}", font_size=28).next_to(f2_arrow, RIGHT))



        # 9. Force vector displays at bottom
        def format_sci(x):
            """Convert a float to LaTeX scientific notation"""
            if abs(x) < 1e-10:
                return "0"
            base = f"{x:.2e}".split("e")[0]
            exp = int(f"{x:.2e}".split("e")[1])
            return rf"{base} \times 10^{{{exp}}}"

        def format_force_vector1():
            force_mag = get_force_magnitude()
            return Tex(
                rf"|\vec{{F}}_{{12}}| = {format_sci(force_mag)} \text{{ N}}",
                font_size=28
            ).shift(3*DOWN + 2*LEFT)

        def format_force_vector2():
            force_mag = get_force_magnitude()
            return Tex(
                rf"|\vec{{F}}_{{21}}| = {format_sci(force_mag)} \text{{ N}}",
                font_size=28
            ).shift(3*DOWN + 2*RIGHT)

        # Dynamic force displays
        initial_force_display1 = format_force_vector1()
        initial_force_display2 = format_force_vector2()


        force_display1 = always_redraw(format_force_vector1)
        force_display2 = always_redraw(format_force_vector2)

        self.play(DrawBorderThenFill(initial_f1_arrow), DrawBorderThenFill(initial_f2_arrow),DrawBorderThenFill(initial_force_display1), DrawBorderThenFill(initial_force_display2))
        self.remove(initial_force_display1,initial_force_display2,initial_f1_arrow, initial_f2_arrow)
        self.add(force_display1,force_display2,f1_arrow, f2_arrow)

        self.wait(2)
        self.play(FadeOutByLetter(eff_perm_text2),FadeOutByLetter(eff_perm_text),FadeOutByLetter(rel_perm_text))
        self.remove(eff_perm_text2)

        # 10. Change to different mediums
        
        # Initial overlay for Vacuum
        overlay = get_fullscreen_overlay("#111111")
        self.add(overlay)

        # Air (εᵣ = 1.006)
        new_medium_air = TexText(r"Air", font_size=32).next_to(medium_label, RIGHT, buff=0.3)
        air_overlay = get_fullscreen_overlay(GREY_E)
        self.play(
        ReplacementTransform(medium_value, new_medium_air),
        Transform(overlay, air_overlay),
        eps_r_tracker.animate.set_value(1.006),
        run_time=2
        )
        self.wait(6)

        # Concrete (εᵣ = 4.0)
        new_medium_concrete = TexText(r"Concrete", font_size=32).next_to(medium_label, RIGHT, buff=0.3)
        concrete_overlay = get_fullscreen_overlay(GREY_D)
        self.play(
        ReplacementTransform(new_medium_air, new_medium_concrete),
        Transform(overlay, concrete_overlay),
        eps_r_tracker.animate.set_value(4.0),
        run_time=2
        )
        self.wait(5)

        # Water (εᵣ = 80.0)
        new_medium_water = TexText(r"Water", font_size=32).next_to(medium_label, RIGHT, buff=0.3)
        water_overlay = get_fullscreen_overlay('#052D68')
        self.play(
        ReplacementTransform(new_medium_concrete, new_medium_water),
        Transform(overlay, water_overlay),
        eps_r_tracker.animate.set_value(80.0),
        run_time=3
        )
        self.wait(11)

        # Return to Vacuum (εᵣ = 1.0)
        new_medium_vacuum = TexText(r"Vacuum", font_size=32).next_to(medium_label, RIGHT, buff=0.3)
        vacuum_overlay = get_fullscreen_overlay("#111111")
        self.play(
        ReplacementTransform(new_medium_water, new_medium_vacuum),
        Transform(overlay, vacuum_overlay),
        eps_r_tracker.animate.set_value(1.0),
        run_time=2
        )


        # 11. Return to vacuum for comparison
        # new_medium_vacuum = TexText(r"Vacuum", font_size=32).next_to(medium_label, RIGHT, buff=0.3)
        # self.play(ReplacementTransform(new_medium_water, new_medium_vacuum))
        # self.play(eps_r_tracker.animate.set_value(1.0), run_time=2)
        # self.wait(2)

        # 12. Fade out everything
        self.remove(eps_r_dynamic,f1_arrow,f2_arrow,force_display1,force_display2)
        self.add(eps_r_value,initial_f1_arrow,initial_f2_arrow,initial_force_display1,initial_force_display2)


            # UnDrawBorderThenFadeFill(grid)
        self.play(
            UnDrawBorderThenFadeFill(coulomb_eq),
            UnDrawBorderThenFadeFill(medium_label),
            UnDrawBorderThenFadeFill(new_medium_vacuum),
            UnDrawBorderThenFadeFill(eps_r_label),
            UnDrawBorderThenFadeFill(eps_r_value),
            UnDrawBorderThenFadeFill(initial_force_display1),
            UnDrawBorderThenFadeFill(initial_force_display2),
            UnDrawBorderThenFadeFill(initial_f1_arrow),
            UnDrawBorderThenFadeFill(initial_f2_arrow),
            UnDrawBorderThenFadeFill(q1_val_tex),
            UnDrawBorderThenFadeFill(q2_val_tex),
            UnDrawBorderThenFadeFill(r_val_tex),
            UnDrawBorderThenFadeFill(q1),
            UnDrawBorderThenFadeFill(q2),
        )
        self.wait(1)


class Coulomb7(InteractiveScene):
    def construct(self):
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_2_Coulombs_Law/audio/elec_2_Coulombs_audio7.mp3')
        
        # Enhanced summary title with gradient and shadow effect
        summarytext = TexText(r"Summary", font_size=52).set_color_by_gradient(YELLOW, GOLD).shift(3*UP)
        
        # Enhanced summary lines with gradient coloring and visual emphasis
        summary_lines = [
            TexText(r"1. Coulomb's Law: $\vec{F} = k \frac{Q_1 Q_2}{r^2} \hat{r}$ or $\vec{F} = \frac{1}{4\pi\varepsilon_0} \frac{Q_1 Q_2}{r^2} \hat{r}$", font_size=42).set_color_by_gradient(WHITE,MAROON_A),
            TexText(r"2. Force is attractive for opposite charges, repulsive for like charges", font_size=42).set_color_by_gradient(WHITE,MAROON_A),
            TexText(r"3. Direction captured using unit vectors", font_size=42).set_color_by_gradient(WHITE,MAROON_A),
            TexText(r"4. Multi-charge systems: use principle of superposition", font_size=42).set_color_by_gradient(WHITE,MAROON_A),
            TexText(r"5. $\varepsilon_0$ is permittivity of free space; $\varepsilon_r$ is relative permittivity", font_size=42).set_color_by_gradient(WHITE,MAROON_A),
            TexText(r"6. For materials other than free space, include factor $\frac{1}{\varepsilon_r}$", font_size=42).set_color_by_gradient(WHITE,MAROON_A),
        ]
        
        summary_lines[0].next_to(summarytext, DOWN, buff=0.8).shift(2*LEFT)
        for i in range(1, len(summary_lines)):
            summary_lines[i].next_to(summary_lines[i-1], DOWN, buff=0.3)
            summary_lines[i].align_to(summary_lines[0], LEFT)
        summary_group = VGroup(summarytext, *summary_lines)
        
        # Animate summary points
        self.wait(6)
        self.play(FadeInByLetter(summarytext))
        self.wait(1)
        self.play(FadeInByLetter(summary_lines[0]))
        self.wait(21)
        self.play(FadeInByLetter(summary_lines[1]))
        self.wait(5)
        self.play(FadeInByLetter(summary_lines[2]))
        self.wait(5)
        self.play(FadeInByLetter(summary_lines[3]))
        self.wait(10)
        self.play(FadeInByLetter(summary_lines[4]))
        self.wait(8)
        self.play(FadeInByLetter(summary_lines[5]))
        self.wait(8)
        
        # Enhanced next lecture teaser with matching theme
        Nexttimetext2 = TexText(r"Electric Fields", font_size=52).set_color_by_gradient(YELLOW, GOLD).to_edge(BOTTOM).shift(DOWN*1.75)
        Nexttimetext1 = TexText(r"Next Lecture:", font_size=32).set_color_by_gradient(YELLOW, GOLD).next_to(Nexttimetext2, UP, aligned_edge=LEFT)
        
        self.play(FadeInByLetter(Nexttimetext1))
        self.play(FadeInByLetter(Nexttimetext2))
        self.wait(38)
        self.play(FadeOutByLetter(summarytext), FadeOutByLetter(summary_lines[0]), FadeOutByLetter(summary_lines[1]), FadeOutByLetter(summary_lines[2]), FadeOutByLetter(summary_lines[3]), FadeOutByLetter(summary_lines[4]), FadeOutByLetter(summary_lines[5]), FadeOutByLetter(Nexttimetext1), FadeOutByLetter(Nexttimetext2))
        
        self.wait(1)



class Thumbnail(InteractiveScene):
    def construct(self):
        # Basic image loading
        image = ImageMobject("/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_2_Coulombs_Law/images/Image.png")
        
        # Scale and position the image
        image.scale(2)  # Make it 2x larger
        # image.shift(0.25*LEFT+0.5*DOWN)
        
        # You can also chain methods
        # image2 = ImageMobject("path/to/another/image.jpg").scale(0.5).shift(RIGHT * 3)
        
        Decipher_text2 = TexText(r"Coulomb's Law",font_size=140).shift(RIGHT*2.3+0.5*DOWN)
        Decipher_text1 = TexText(r'Basic Electricity II:',font_size=72).next_to(Decipher_text2,UP).shift(1.75*LEFT)
        underlay_rect = SurroundingRectangle(VGroup(Decipher_text2,Decipher_text1), fill_opacity=0.75, fill_color='#111111', color='#111111', buff=0.2)
        self.play(FadeIn(image),FadeIn(underlay_rect),FadeInByLetter(Decipher_text2),FadeInByLetter(Decipher_text1))
        self.wait(1)

class Thumbnail_final(InteractiveScene):
    def construct(self):

        # self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_2_Coulombs_Law/audio/elec_2_Coulombs_audio3.mp3')

        # 1. Axes (2D grid)
        grid = NumberPlane(x_range=[-5, 5], y_range=[-3, 3])#, background_line_style={"stroke_opacity": 0.4}
        self.play(DrawBorderThenFill(grid))

        # 2. Positions (all z=0)
        p1 = np.array([-2, -2, 0])
        p2 = np.array([2, 0.5, 0])
        p3 = np.array([1, -3, 0])  # flattened from z=1 to z=0

        # 3. Charges (Dots instead of Spheres)
        q1 = GlowDot(p1, radius=0.3, color=RED, glow_factor=2.5).scale(4)
        q2 = GlowDot(p2, radius=0.3, color=RED, glow_factor=2.5).scale(4)
        q3 = GlowDot(p3, radius=0.3, color=BLUE, glow_factor=2.5).scale(4)
        confusion_text = TexText(r"(The colours of charges are kept fixed in this example, and have no significance)",font_size=24).to_edge(UP,buff=0.2)
        q1_val = 3e-6
        q2_val = 2e-6
        q3_val = -2e-6
        # 4. Labels
        q_labels = [
            Tex(r"Q_1", font_size=36).next_to(q1, LEFT),
            Tex(r"Q_2", font_size=36).next_to(q2, LEFT),
            Tex(r"Q_3", font_size=36).next_to(q3, RIGHT),
        ]
        pos_labels = [
            TexText(r"$P_1 = (-2, -1)$", font_size=28).to_corner(UL).shift(DOWN * 0.5+LEFT*0.2),
            TexText(r"$P_2 = (2, 1.5)$", font_size=28),
            TexText(r"$P_3 = (1, -2)$", font_size=28),
        ]
        pos_labels[1].next_to(pos_labels[0], DOWN, aligned_edge=LEFT)
        pos_labels[2].next_to(pos_labels[1], DOWN, aligned_edge=LEFT)

        charge_labels = [
            TexText(r"$Q_1 = 3.0 \mu$C", font_size=28).next_to(pos_labels[2], DOWN, aligned_edge=LEFT).shift(DOWN * 0.5).set_color(BLUE_E),
            TexText(r"$Q_2 = 2.0 \mu$C", font_size=28).set_color(MAROON_D),
            TexText(r"$Q_3 = -2.0 \mu$C", font_size=28).set_color(GREEN_D),
        ]
        charge_labels[1].next_to(charge_labels[0], DOWN, aligned_edge=LEFT)
        charge_labels[2].next_to(charge_labels[1], DOWN, aligned_edge=LEFT)

        self.play(FadeIn(q1), FadeIn(q2), FadeIn(q3),FadeInByLetter(confusion_text))
        self.wait(1)
        self.play(FadeInByLetter(q_labels[0]),FadeInByLetter(q_labels[1]),FadeInByLetter(q_labels[2]),FadeInByLetter(pos_labels[0]),FadeInByLetter(pos_labels[1]),FadeInByLetter(pos_labels[2]),FadeInByLetter(charge_labels[0]),FadeInByLetter(charge_labels[1]),FadeInByLetter(charge_labels[2]))
        self.wait(1)
        self.play(FadeOutByLetter(q_labels[0]),FadeOutByLetter(q_labels[1]),FadeOutByLetter(q_labels[2]))
        self.remove(q_labels[0],q_labels[1],q_labels[2])

        overlay_eqs = VGroup()
        step1 = Tex(r"\vec{F}_{1} = \vec{F}_{12} + \vec{F}_{13}", font_size=32)
        step1b = Tex(r"\vec{F}_{2} = \vec{F}_{21} + \vec{F}_{23}", font_size=32)
        step1c = Tex(r"\vec{F}_{3} = \vec{F}_{31} + \vec{F}_{32}", font_size=32)

        step1d = Tex(r"\vec{F}_{i} = \sum_{j\neq i}^{N_Q} \vec{F}_{ij}", font_size=32)
        step2 = TexText(r"$N_Q$: Number of charges", font_size=32).next_to(step1d, DOWN)
        step3 = TexText(r"In other words, the total force on a charge \\is the sum of the forces from every other charge", font_size=20).next_to(step2, DOWN)


        overlay_eqs.add(step1, step1b, step1c, step1d, step2,step3)
        overlay_eqs.move_to(ORIGIN).shift(2.5*LEFT+1.5*UP)
        underlay_rect = SurroundingRectangle(overlay_eqs, color=BLACK, fill_opacity=0.75, fill_color=BLACK)
        # self.add(underlay_rect)  # Ensure it's underneath
        self.wait(10)
        self.play(FadeOutByLetter(confusion_text))
        self.remove(confusion_text)
        # self.play(FadeInByLetter(step2))

        # 5. Coulomb force computation
        k = 8.988e9
        def coulomb_force(qi, qj, pi, pj):
            r_vec = pi - pj
            r_mag = np.linalg.norm(r_vec)
            return k * qi * qj / r_mag**3 * r_vec

        F12_vec = coulomb_force(q1_val, q2_val, p1, p2)
        F13_vec = coulomb_force(q1_val, q3_val, p1, p3)
        F1_net = F12_vec + F13_vec

        # 6. Vector equations
        # def vec_to_tex(vec, name):
        #     return rf"\vec{{{name}}} = \left({vec[0]:.1e}, {vec[1]:.1e}\right)"
        def vec_to_tex(vec, name):
            def format_sci(val):
                if val == 0:
                    return "0"
                mantissa, exp = f"{val:.2e}".split("e")
                exp = int(exp)  # removes '+' and leading zeros
                return rf"{mantissa} \times 10^{{{exp}}}"

            x_str = format_sci(vec[0])
            y_str = format_sci(vec[1])
            return (
                rf"\vec{{{name}}} = \begin{{bmatrix}} {x_str} \\ {y_str} \end{{bmatrix}}"
            )


        eq_f12 = Tex(vec_to_tex(F12_vec, "F_{12}"), font_size=28).shift(3.5 * DOWN + 4 * LEFT)
        eq_f13 = Tex(vec_to_tex(F13_vec, "F_{13}"), font_size=28).next_to(eq_f12, RIGHT, buff=1.5)
        eq_f1 = Tex(vec_to_tex(F1_net, "F_1"), font_size=28).next_to(eq_f13, RIGHT, buff=1.5)

        self.play(FadeInByLetter(eq_f12), FadeInByLetter(eq_f13))

        # 7. Arrows (2D)
        def arrow_from_vec(start, vec, color=YELLOW, label=None, scale=2e2):
            end = start + vec * scale
            arrow = Arrow(start, end, fill_color=color, stroke_color=color, stroke_width=20).set_color(YELLOW)
            label_obj = Tex(label, font_size=28).next_to(arrow, UP) if label else None
            return (arrow, label_obj) if label else arrow

        f12, f12_lbl = arrow_from_vec(p1, F12_vec * 2, MAROON_D, r"\vec{F}_{12}")
        f13, f13_lbl = arrow_from_vec(p1, F13_vec * 2, GREEN_D, r"\vec{F}_{13}")
        f12_lbl.set_color(MAROON_D).shift(LEFT*0.4+DOWN*0.5)
        f13_lbl.shift(0.5*DOWN).set_color(GREEN_D)

        self.play(GrowArrow(f12), FadeInByLetter(f12_lbl))
        self.play(GrowArrow(f13), FadeInByLetter(f13_lbl))

        # 8. Tip-to-tail & resultant
        f13_shifted = Arrow(f12.get_end(), f12.get_end() + F13_vec * 4e2, color=ORANGE, buff=0.0)
        f13_shifted_lbl = Tex(r"\vec{F}_{13}", font_size=28).next_to(f13_shifted, DOWN)

        resultant = Arrow(p1, p1 + F1_net * 4e2, color=WHITE,stroke_color=WHITE, stroke_width=20, buff=0.0).set_color(YELLOW)
        resultant_lbl = Tex(r"\vec{F}_1", font_size=28).next_to(resultant, RIGHT).shift(0.5*LEFT)
        # self.play(f13.animate.move_to)

        self.wait(6)


        self.play(
            f13.animate.put_start_and_end_on(
                f12.get_end(),
                f12.get_end() + F13_vec * 4e2
            ),
            f13_lbl.animate.shift(0.7*DOWN+0.5*LEFT),
        )
        self.wait(1)

        # self.play(GrowArrow(f13_shifted), FadeIn(f13_shifted_lbl))
        self.play(GrowArrow(resultant), FadeInByLetter(resultant_lbl))

        self.play(DrawBorderThenFill(underlay_rect))

        self.play(FadeInByLetter(step1))
        self.wait(1)
        self.play(FadeInByLetter(eq_f1))

        # 9. Other net forces
        self.wait(2)

        self.play(
            FadeOutByLetter(eq_f12),
            FadeOutByLetter(eq_f13),
            # FadeOut(f12),
            # FadeOut(f13),
            FadeOutByLetter(f12_lbl),
            FadeOutByLetter(f13_lbl),
        )
        # self.remove(eq_f12,eq_f13,f12,f13,f12_lbl,f13_lbl)
        self.play(eq_f1.animate.move_to(eq_f12.get_center()))


        F2_net = coulomb_force(q2_val, q1_val, p2, p1) * 2 + coulomb_force(q2_val, q3_val, p2, p3) * 2
        F3_net = coulomb_force(q3_val, q1_val, p3, p1) * 2 + coulomb_force(q3_val, q2_val, p3, p2) * 2

        f2_arrow, f2_arrow_lbl = arrow_from_vec(p2, F2_net, WHITE, r"\vec{F}_{2}")
        f2_arrow_lbl.shift(0.2*RIGHT+0.5*DOWN)
        f3_arrow, f3_arrow_lbl = arrow_from_vec(p3, F3_net, WHITE, r"\vec{F}_{3}")
        f3_arrow_lbl.shift(0.8*DOWN)



        eq_f2 = Tex(vec_to_tex(F2_net, "F_2"), font_size=30).next_to(eq_f1, RIGHT, buff=1.5)
        eq_f3 = Tex(vec_to_tex(F3_net, "F_3"), font_size=30).next_to(eq_f2, RIGHT, buff=1.5)
        self.play(ReplacementTransform(step1,step1b))
        self.play(GrowArrow(f2_arrow), FadeInByLetter(eq_f2), FadeInByLetter(f2_arrow_lbl))
        self.play(ReplacementTransform(step1b,step1c))
        self.play(GrowArrow(f3_arrow), FadeInByLetter(eq_f3), FadeInByLetter(f3_arrow_lbl))
        Decipher_text2 = TexText(r"Coulomb's",font_size=300).shift(2.5*UP)
        Decipher_text1 = TexText(r'Law',font_size=300).next_to(Decipher_text2,DOWN).shift(3.75*LEFT+0.5*DOWN)
        # underlay_rect = SurroundingRectangle(VGroup(Decipher_text2,Decipher_text1), fill_opacity=0.75, fill_color='#111111', color='#111111', buff=0.2)
        self.play(FadeInByLetter(Decipher_text2),FadeInByLetter(Decipher_text1))
        force_label = TexText(r"$\vec{F} =$ ?", font_size=160).shift(4*RIGHT+2*DOWN)
        self.add(force_label)

        self.remove(f12,f13,charge_labels[0],charge_labels[1],charge_labels[2],pos_labels[0],pos_labels[1],pos_labels[2],grid,eq_f1,eq_f2,eq_f3,step1c,resultant_lbl,f2_arrow_lbl,f3_arrow_lbl,underlay_rect)
        self.wait(16)
        # self.play(ReplacementTransform(step1c,step1d))
        # self.play(FadeInByLetter(step2))
        # self.play(FadeInByLetter(step3))
        # self.wait(15)

        # # Fade out everything
        # self.play(*[
        #     UnDrawBorderThenFadeFill(m) for m in self.mobjects
        #     if isinstance(m, VMobject)
        # ], run_time=2)
        self.wait(1)



