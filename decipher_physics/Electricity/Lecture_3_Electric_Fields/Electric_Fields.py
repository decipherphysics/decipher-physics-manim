from manimlib import *
from gtts import gTTS
from contextlib import contextmanager
from pydub import AudioSegment
import numpy as np

class IntroScene(InteractiveScene):
    def construct(self):


        best_view_text_1 = TexText("Recommended for best learning",font_size=72).shift(UP*3.4).set_color(GREY_B)
        best_view_text_2 = TexText("experience",font_size=72).next_to(best_view_text_1,DOWN).set_color(GREY_B)

        self.play(FadeInByLetter(best_view_text_1),FadeInByLetter(best_view_text_2))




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
        self.play(DrawBorderThenFill(phone_1),DrawBorderThenFill(phone_2),DrawBorderThenFill(phone_3),FadeInByLetter(phone_text),FadeInByLetter(phone_text_2))

        # FullScreen
        fs1 = Rectangle(width=1.2,height=1.2,stroke_color=GREY_C, stroke_width=8,fill_opacity=1.0)
        fs2 = Rectangle(width=2.88,height=1.62,stroke_color=GREY_C, stroke_width=12).shift(UP*0.5+RIGHT*1)
        fs3 = Arrow(start = (0,0,0),end = (1.5,0.375,0),stroke_color = GREY_C,stroke_width=12).shift(0.7*RIGHT+0.5*UP)
        fs = VGroup(fs1,fs2,fs3).shift(0.7*LEFT+0.4*DOWN)
        FullScreen_text = TexText(r"View in full screen",font_size=48,color=GREY_C).next_to(fs,DOWN).set_color(GREY_C).shift(0.7*DOWN)
        self.play(DrawBorderThenFill(fs),FadeInByLetter(FullScreen_text))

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
        self.play(DrawBorderThenFill(notes_1),DrawBorderThenFill(notes_2),FadeInByLetter(notes_text_1),FadeInByLetter(notes_text_2))
        self.wait(2)
        self.play(UnDrawBorderThenFadeFill(best_view_text_1),UnDrawBorderThenFadeFill(best_view_text_2),UnDrawBorderThenFadeFill(phone_1),UnDrawBorderThenFadeFill(phone_2),UnDrawBorderThenFadeFill(phone_3),UnDrawBorderThenFadeFill(phone_text),UnDrawBorderThenFadeFill(phone_text_2),UnDrawBorderThenFadeFill(fs),UnDrawBorderThenFadeFill(FullScreen_text),UnDrawBorderThenFadeFill(notes_1),UnDrawBorderThenFadeFill(notes_2),UnDrawBorderThenFadeFill(notes_text_1),UnDrawBorderThenFadeFill(notes_text_2))
        self.wait(1)



class EField1(InteractiveScene):
    def construct(self):

        # Add audio file (adjust path as needed)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_3_Electric_Fields/audio/elec_3_EField_audio1.mp3')

        self.wait(2)
        
        # 1. Start with the same setup as Coulomb's law scene
        grid = NumberPlane(x_range=[-5, 5, 1], y_range=[-3, 3, 1])
        self.play(DrawBorderThenFill(grid))

        # 2. Define charge positions (same as Coulomb scene)
        p1 = np.array([0, 0, 0])         # Q1 at origin
        p2 = np.array([3, 2, 0])         # Q2 at (3, 2)

        # 3. Create charges (same style as Coulomb scene)
        q1_dot = Dot(p1, radius=0.3, fill_color=BLUE_E)
        q1_label = TexText(r"$Q_1$", font_size=36).move_to(p1)

        q2_dot = Dot(p2, radius=0.3, fill_color=MAROON_D)
        q2_label = TexText(r"$Q_2$", font_size=36).move_to(p2)

        # q1 = VGroup(q1_dot, q1_label)
        # q2 = VGroup(q2_dot, q2_label)

        self.play(DrawBorderThenFill(q1_dot), DrawBorderThenFill(q2_dot),FadeInByLetter(q1_label),FadeInByLetter(q2_label))
        self.wait(1)

        # 4. Show force arrows (similar to Coulomb scene)
        r_vec = p2 - p1
        r_mag = np.linalg.norm(r_vec)
        r_hat = r_vec / r_mag
        
        # Force arrows showing Coulomb interaction
        f1_arrow = Arrow(p1, p1 + r_hat * 1.5, fill_color=WHITE, buff=0.0)
        f2_arrow = Arrow(p2, p2 - r_hat * 1.5, fill_color=WHITE, buff=0.0)
        
        f1_label = Tex(r"\vec{F}_{12}", font_size=28).next_to(f1_arrow, UP)
        f2_label = Tex(r"\vec{F}_{21}", font_size=28).next_to(f2_arrow, UP)

        self.play(GrowArrow(f1_arrow), GrowArrow(f2_arrow))
        self.play(FadeInByLetter(f1_label), FadeInByLetter(f2_label))
        self.wait(3)

        # 5. Add text overlay explaining the recap
        recap_text = TexText(
            "Previous lecture: Coulomb's law",
            font_size=32,
            color=YELLOW
        ).to_edge(UP, buff=0.5)
        
        self.play(FadeInByLetter(recap_text))
        self.wait(4)

        # 6. Fade out force arrows and labels, keep charges
        self.play(
            UnDrawBorderThenFadeFill(f1_arrow), UnDrawBorderThenFadeFill(f2_arrow),
            FadeOutByLetter(f1_label), FadeOutByLetter(f2_label),
            FadeOutByLetter(recap_text)
        )
        self.remove(f1_label,f2_label,recap_text)
        self.wait(2)

        # 7. Transform to charged wires
        wire_text = TexText(
            "What about two charged wires?",
            font_size=32,
            color=YELLOW
        ).to_edge(UP, buff=0.5)
        
        self.play(FadeInByLetter(wire_text))
        self.wait(2)

        # Create wire representations (vertical lines with charge symbols)
        wire1_line = Line(start=[-1, -2, 0], end=[-1, 2, 0], stroke_width=8, color=BLUE_E)
        wire2_line = Line(start=[2, -2, 0], end=[2, 2, 0], stroke_width=8, color=MAROON_D)
        
        # Add charge symbols along wires
        wire1_charges = VGroup()
        wire2_charges = VGroup()
        
        for y in np.linspace(-1.5, 1.5, 7):
            charge1 = TexText("+", font_size=20, color=WHITE).move_to([-1, y, 0])
            charge2 = TexText("-", font_size=20, color=WHITE).move_to([2, y, 0])
            wire1_charges.add(charge1)
            wire2_charges.add(charge2)

        # wire1 = VGroup(wire1_charges, wire1_line)
        # wire2 = VGroup(wire2_charges, wire2_line)

        # Transform point charges to wires
        self.play(
            ReplacementTransform(q1_dot, wire1_line),
            ReplacementTransform(q2_dot, wire2_line),
            ReplacementTransform(q1_label, wire1_charges),
            ReplacementTransform(q2_label, wire2_charges),
            run_time=2
        )

        # 8. Show complexity with multiple force arrows between wire segments
        complex_arrows = VGroup()
        for i, y1 in enumerate(np.linspace(-1.5, 1.5, 4)):
            for j, y2 in enumerate(np.linspace(-1.5, 1.5, 4)):
                start_point = np.array([-1, y1, 0])
                end_point = np.array([2, y2, 0])
                direction = (end_point - start_point) / np.linalg.norm(end_point - start_point)
                
                # Create small arrows showing interactions
                arrow = Arrow(
                    start_point, start_point + direction * 0.3,
                    fill_color=GREY_B, stroke_width=2, buff=0.0,
                    # max_stroke_width_to_length_ratio=15,
                    # max_tip_length_to_length_ratio=0.5
                )
                complex_arrows.add(arrow)

        # self.play(LaggedStart(*[GrowArrow(arrow) for arrow in complex_arrows], lag_ratio=0.1))
        questionmark1 = TexText(r"?",font_size=48).next_to(wire1_line,RIGHT).shift(1.1*RIGHT).set_color(WHITE)
        self.play(FadeInByLetter(questionmark1))

        self.play(FadeOutByLetter(questionmark1))
        self.remove(questionmark1)


        # Show this is getting complex
        complex_text = TexText(
            "Many individual interactions!",
            font_size=28,
            color=RED
        ).next_to(wire_text, DOWN)
        
        # self.play(FadeInByLetter(complex_text))
        # self.wait(3)

        # 9. Clear and transition to large spheres
        # self.play(
        #     FadeOut(wire_text), 
        #     # FadeOut(complex_text),
        #     # FadeOut(complex_arrows), 
        #     FadeOut(wire1), FadeOut(wire2)
        # )
        # self.wait(1)

        sphere_text = TexText(
            "Or large charged spheres close together?",
            font_size=32,
            color=YELLOW
        ).to_edge(UP, buff=0.5)
        
        # self.play(FadeInByLetter(sphere_text))
        # self.wait(2)

        # Create large spheres
        large_sphere1 = Circle(radius=1.2, fill_color=BLUE_E, fill_opacity=0.3, stroke_color=BLUE_E, stroke_width=3)
        large_sphere2 = Circle(radius=1.0, fill_color=MAROON_D, fill_opacity=0.3, stroke_color=MAROON_D, stroke_width=3)
        
        large_sphere1.move_to([-1.5, 0, 0])
        large_sphere2.move_to([1.8, 0, 0])

        # Add charge labels
        sphere1_label = TexText(r"$+Q_1$", font_size=36, color=WHITE).move_to(large_sphere1.get_center())
        sphere2_label = TexText(r"$-Q_2$", font_size=36, color=WHITE).move_to(large_sphere2.get_center())

        # spheres = VGroup(large_sphere1, large_sphere2, sphere1_label, sphere2_label)
        
        self.play(ReplacementTransform(wire1_line,large_sphere1),ReplacementTransform(wire2_line,large_sphere2),ReplacementTransform(wire1_charges,sphere1_label),ReplacementTransform(wire2_charges,sphere2_label),ReplacementTransform(wire_text,sphere_text))
        self.wait(1)
        questionmark2 = TexText(r"?",font_size=48).next_to(large_sphere1,RIGHT).set_color(WHITE)
        self.play(FadeInByLetter(questionmark2))

        self.wait(1)
        self.play(FadeOutByLetter(questionmark2))
        self.remove(questionmark2)
        # 10. Show the need for a general approach
        # self.play(FadeOutByLetter(sphere_text))
        
        general_text = TexText(
            "We need a more general approach...",
            font_size=32,
            color=YELLOW
        ).to_edge(UP, buff=0.5)
        self.wait(3)
        
        self.play(ReplacementTransform(sphere_text,general_text))
        self.wait(3)

        # 11. Introduce electric field concept
        efield_intro = TexText(
            "Electric Field",
            font_size=48,
            color=GOLD
        ).move_to(ORIGIN)
        
        efield_desc = TexText(
            "A powerful framework for understanding\\\\how charges influence space around them",
            font_size=28,
            color=WHITE
        ).next_to(efield_intro, DOWN, buff=0.5)

        # Create backdrop
        backdrop = SurroundingRectangle(
            efield_intro,
            color=BLACK, fill_opacity=0.8, fill_color=BLACK,
            buff=0.5
        )

        self.play(DrawBorderThenFill(backdrop))
        self.play(FadeInByLetter(efield_intro))
        self.wait(2)
        # self.play(FadeInByLetter(efield_desc))
        self.wait(5)

        # 12. Clean exit
        self.play(
            UnDrawBorderThenFadeFill(general_text),
            UnDrawBorderThenFadeFill(backdrop),
            FadeOutByLetter(efield_intro),
            # FadeOut(efield_desc),
            UnDrawBorderThenFadeFill(large_sphere1),
            UnDrawBorderThenFadeFill(large_sphere2),
            FadeOutByLetter(sphere1_label),
            FadeOutByLetter(sphere2_label),            
            UnDrawBorderThenFadeFill(grid)
        )
        self.remove(efield_intro,sphere1_label,sphere2_label)
        self.wait(1)

class EField2(InteractiveScene):
    def construct(self):

        # Add audio file (adjust path as needed)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_3_Electric_Fields/audio/elec_3_EField_audio2.mp3')

        self.wait(2)
        
        # 1. Setup grid and coordinate system
        grid = NumberPlane(x_range=[-5, 5, 1], y_range=[-3, 3, 1])
        self.play(DrawBorderThenFill(grid))

        # 2. Create main charge Q1 at origin
        q1_pos = np.array([0, 0, 0])
        q1_dot = Dot(q1_pos, radius=0.3, fill_color=BLUE_E)
        q1_label = TexText(r"$Q_1$", font_size=36).move_to(q1_pos)
        q1 = VGroup(q1_dot, q1_label)

        self.play(DrawBorderThenFill(q1))
        self.wait(2)

        # 3. Add test charge Q2 at a specific point
        q2_pos = np.array([2, 1.5, 0])
        q2_dot = Dot(q2_pos, radius=0.2, fill_color=YELLOW_E, stroke_width=2)
        q2_label = TexText(r"$Q_2$", font_size=28).next_to(q2_dot, RIGHT)
        q2 = VGroup(q2_dot, q2_label)

        # Point label
        p2_label = TexText(r"$P_2$", font_size=28).next_to(q2_pos, DOWN)

        self.play(DrawBorderThenFill(q2), FadeInByLetter(p2_label))
        self.wait(2)

        # 4. Show charge values
        q1_val_label = TexText(r"$Q_1 = +2$ C", font_size=28).to_corner(UL).shift(DOWN * 0.2+0.2*LEFT)
        q2_val_label = TexText(r"$Q_2 = +5$ C", font_size=28).next_to(q1_val_label, DOWN, aligned_edge=LEFT)
        
        self.play(FadeInByLetter(q1_val_label), FadeInByLetter(q2_val_label))
        self.wait(3)

        # 5. Calculate and show force via Coulomb's law
        r_vec = q2_pos - q1_pos
        r_mag = np.linalg.norm(r_vec)
        r_hat = r_vec / r_mag

        # Draw force arrow
        force_arrow = Arrow(q2_pos, q2_pos + r_hat * 1, fill_color=WHITE, buff=0.0)
        force_label = Tex(r"\vec{F}_{12}", font_size=28).next_to(force_arrow, UP)

        self.play(GrowArrow(force_arrow), FadeInByLetter(force_label))
        self.wait(2)

        # 6. Show Coulomb's law equation
        coulomb_eq = Tex(
            r"\vec{F}_{12} = \frac{1}{4\pi\epsilon_0} \frac{Q_1 Q_2}{r^2} \hat{r}_{12}",
            font_size=32
        ).next_to(q1,DOWN, buff=0.5)

        division_eq = Tex(
            r"\vec{E} = \frac{\vec{F}_{12}}{Q_2}",
            font_size=32
        ).next_to(coulomb_eq, DOWN, buff=0.3)

        efield_eq = Tex(
            r"\vec{E} = \frac{1}{4\pi\epsilon_0} \frac{Q_1}{r^2} \hat{r}_{12}",
            font_size=32
        ).next_to(division_eq, DOWN, buff=0.3)
        equations = VGroup(coulomb_eq,division_eq,efield_eq)

        E_rectangle =SurroundingRectangle(equations,fill_opacity=0.8, fill_color=BLACK,buff=0.2)

        self.play(DrawBorderThenFill(E_rectangle),FadeInByLetter(coulomb_eq))
        self.wait(2)

        # 7. Introduce electric field definition
        efield_def_text = TexText(
            "Electric Field: Force per unit charge",
            font_size=32,
            color=YELLOW
        ).to_edge(UP, buff=0.5)

        self.play(FadeInByLetter(efield_def_text))
        self.wait(8)

        # 8. Show division by Q2

        self.play(FadeInByLetter(division_eq))
        self.wait(3)

        # 9. Derive electric field equation


        self.play(FadeInByLetter(efield_eq))
        self.play(RefocusFlash(efield_eq))

        self.wait(4)

        # 10. Highlight the key result
        # key_result = SurroundingRectangle(efield_eq, color=GOLD, buff=0.1)
        # self.play(DrawBorderThenFill(key_result))
        # self.wait(2)

        # 11. Clean up equations and show field vector
        self.play(
            FadeOut(coulomb_eq), FadeOut(division_eq), 
            FadeOut(E_rectangle), FadeOut(efield_def_text)
        )

        # Move field equation to corner
        efield_eq_corner = efield_eq.copy().scale(0.8).next_to(q2_val_label, DOWN, aligned_edge=LEFT)
        self.play(ReplacementTransform(efield_eq, efield_eq_corner))
        self.wait(3)

        # 12. Transform force arrow to field arrow
        field_arrow = Arrow(q2_pos, q2_pos + r_hat * 0.2, fill_color=GREEN, buff=0.0)
        field_label = Tex(r"\vec{E}", font_size=32, color=GREEN).next_to(field_arrow, UP)

        self.play(
            ReplacementTransform(force_arrow, field_arrow),
            ReplacementTransform(force_label, field_label),
            FadeOut(q2)  # Remove test charge
        )
        self.wait(18)



        # 13. Show that field exists without test charge
        field_explanation = TexText(
            "Field exists at this point\\\\independent of test charge",
            font_size=24,
            color=WHITE
        ).next_to(p2_label, DOWN, buff=0.3)

        # self.play(FadeInByLetter(field_explanation))
        # self.wait(3)

        # 14. Clean up and prepare for vector field
        self.play(
            # FadeOutBy(field_explanation),
            FadeOutByLetter(p2_label),
            FadeOutByLetter(q1_val_label),
            FadeOutByLetter(q2_val_label),
            FadeOutByLetter(efield_eq_corner),
            FadeOutByLetter(field_label),
            UnDrawBorderThenFadeFill(field_arrow)
        )
        self.remove(p2_label,q1_val_label,q2_val_label,efield_eq_corner,field_label)
        self.wait(1)

        # 15. Create vector field
        vector_field_text = TexText(
            "Electric field at multiple points:",
            font_size=32,
            color=YELLOW
        ).to_edge(UP, buff=0.5)

        self.play(FadeInByLetter(vector_field_text))
        self.wait(2)

        # 16. Calculate electric field at grid points
        def calculate_efield_vector(pos, source_pos=q1_pos, charge=1):
            """Calculate electric field vector at given position"""
            r_vec = pos - source_pos
            r_mag = np.linalg.norm(r_vec)
            if r_mag < 0.1:  # Avoid singularity at source
                return np.array([0, 0, 0])
            r_hat = r_vec / r_mag
            # Scale factor for visualization (not physical units)
            k_scaled = 0.8
            return k_scaled * charge / (r_mag**2) * r_hat

        # Create grid of field vectors
        field_vectors = VGroup()
        grid_points = []
        
        # Define grid (avoid too close to source)
        for x in np.arange(-4, 5, 1):
            for y in np.arange(-4, 5, 1):
                if x == 0 and y == 0:  # Skip source position
                    continue
                if np.sqrt(x**2 + y**2) < 0.8:  # Skip points too close to source
                    continue
                
                pos = np.array([x, y, 0])
                grid_points.append(pos)
                
                # Calculate field vector
                efield_vec = calculate_efield_vector(pos)
                
                # Create arrow (limit length for visualization)
                max_length = 0.4
                if np.linalg.norm(efield_vec) > max_length:
                    efield_vec = efield_vec / np.linalg.norm(efield_vec) * max_length
                
                if np.linalg.norm(efield_vec) > 0.05:  # Only show if significant
                    arrow = Arrow(
                        pos, pos + efield_vec,
                        fill_color=GREEN, stroke_color=GREEN,
                        buff=0.0, stroke_width=2,
                        # max_stroke_width_to_length_ratio=8,
                        # max_tip_length_to_length_ratio=0.3
                    )
                    field_vectors.add(arrow)

        # 17. Animate field vectors appearing
        # First show a few key vectors
        key_positions = [np.array([2, 0, 0]), np.array([0, 2, 0]), np.array([-2, 0, 0]), np.array([0, -2, 0])]
        key_vectors = VGroup()
        
        for pos in key_positions:
            efield_vec = calculate_efield_vector(pos)
            max_length = 0.6
            if np.linalg.norm(efield_vec) > max_length:
                efield_vec = efield_vec / np.linalg.norm(efield_vec) * max_length
            
            arrow = Arrow(
                pos, pos + efield_vec,
                fill_color=GREEN, stroke_color=GREEN,
                buff=0.0, stroke_width=3
            )
            key_vectors.add(arrow)

        # Show key vectors first
        self.play(LaggedStart(*[GrowArrow(arrow) for arrow in key_vectors], lag_ratio=0.3))
        self.wait(2)
        self.play(FadeOut(grid))


        # 18. Show complete vector field
        self.play(
            # FadeOut(field_arrow), FadeOut(field_label),  # Remove single field vector
            LaggedStart(*[GrowArrow(arrow) for arrow in field_vectors], lag_ratio=0.05),
            run_time=3
        )

        # 19. Add field description
        field_description = TexText(
            "Radial field pattern\\\\from positive point charge",
            font_size=28,
            color=WHITE
        ).to_corner(UR, buff=0.5)

        # self.play(FadeInByLetter(field_description))
        self.wait(4)

        # 20. Final emphasis on source charge
        source_highlight = Circle(radius=0.5, color=GOLD, stroke_width=3).move_to(q1_pos)
        # self.play(DrawBorderThenFill(source_highlight))
        # self.play(FadeOut(source_highlight))
        # self.wait(2)

        # 21. Clean exit
        self.play(
            UnDrawBorderThenFadeFill(vector_field_text),
            # FadeOut(field_description),
            *[UnDrawBorderThenFadeFill(arrow) for arrow in field_vectors],
            *[UnDrawBorderThenFadeFill(arrow) for arrow in key_vectors],
            UnDrawBorderThenFadeFill(q1),
            # FadeOut(grid)
        )
        self.remove(vector_field_text)
        self.wait(1)

class EField3(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        # self.add_sound(sound_file = '/path/to/your/audio/efield_3_multiple_charges.mp3')
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_3_Electric_Fields/audio/elec_3_EField_audio3.mp3')

        self.wait(2)
        
        # 1. Setup grid and coordinate system
        grid = NumberPlane(x_range=[-5, 5, 1], y_range=[-3, 3, 1])
        self.play(DrawBorderThenFill(grid))

        # 2. Create three charges at different positions
        q1_pos = np.array([-2, 0, 0])
        q2_pos = np.array([2, 0, 0])
        q3_pos = np.array([0, 2, 0])

        # Charge trackers for animation
        q1_tracker = ValueTracker(2.0)
        q2_tracker = ValueTracker(-1.0)
        q3_tracker = ValueTracker(1.5)

        # Create charge objects
        def create_charge_display(pos, tracker, label_text, color_positive=RED_E, color_negative=BLUE_E):
            dot = always_redraw(lambda: Dot(
                pos, 
                radius=0.25 + 0.05 * abs(tracker.get_value()),
                fill_color=color_positive if tracker.get_value() > 0 else color_negative
            ))
            label = Tex(label_text, font_size=32).move_to(pos)
            return VGroup(dot, label)

        q1_dot = Dot(q1_pos, radius=0.25 + 0.05 * 2,fill_color=RED_E)
        q2_dot = Dot(q2_pos, radius=0.25 + 0.05 * 1,fill_color=BLUE_E)
        q3_dot = Dot(q3_pos, radius=0.25 + 0.05 * 1.5,fill_color=RED_E)



        q1 = create_charge_display(q1_pos, q1_tracker, r"Q_1")
        q2 = create_charge_display(q2_pos, q2_tracker, r"Q_2")
        q3 = create_charge_display(q3_pos, q3_tracker, r"Q_3")
        q1_label = Tex(r"Q_1", font_size=32).move_to(q1_pos)
        q2_label = Tex(r"Q_3", font_size=32).move_to(q2_pos)
        q3_label = Tex(r"Q_3", font_size=32).move_to(q3_pos)

        # Draw charges
        self.play(
            DrawBorderThenFill(q1_dot),
            DrawBorderThenFill(q2_dot),
            DrawBorderThenFill(q3_dot),
            FadeInByLetter(q1_label),
            FadeInByLetter(q2_label),
            FadeInByLetter(q3_label)
        )
        self.remove(q1_dot,q2_dot,q3_dot,q1_label,q2_label,q3_label)
        self.add(q1,q2,q3)
        self.wait(2)
        initial_charge_label1 = TexText(r"$Q_1 = +2.0$ C", font_size=24).to_corner(UL).shift(DOWN * 0.5)
        initial_charge_label2 = TexText(r"$Q_2 = -1.0$ C", font_size=24).to_corner(UL).shift(DOWN * 0.8)
        initial_charge_label3 = TexText(r"$Q_3 = +1.5$ C", font_size=24).to_corner(UL).shift(DOWN * 1.1)

        # 3. Show charge values in corner
        charge_labels = always_redraw(lambda: VGroup(
            TexText(f"$Q_1 = {q1_tracker.get_value():+.1f}$ C", font_size=24).to_corner(UL).shift(DOWN * 0.5),
            TexText(f"$Q_2 = {q2_tracker.get_value():+.1f}$ C", font_size=24).to_corner(UL).shift(DOWN * 0.8),
            TexText(f"$Q_3 = {q3_tracker.get_value():+.1f}$ C", font_size=24).to_corner(UL).shift(DOWN * 1.1)
        ))

        self.play(FadeInByLetter(initial_charge_label1),FadeInByLetter(initial_charge_label2),FadeInByLetter(initial_charge_label3))
        self.wait(2)

        # 4. Show superposition principle
        superposition_text = TexText(
            "Total field = Sum of individual fields",
            font_size=32,
            color=YELLOW
        ).to_edge(UP, buff=0.5)

        self.play(FadeInByLetter(superposition_text))
        self.wait(10)

        # 5. Calculate electric field function
        def calculate_total_efield(pos, q1_val, q2_val, q3_val):
            """Calculate total electric field at given position from all three charges"""
            def single_charge_field(charge_pos, charge_val):
                r_vec = pos - charge_pos
                r_mag = np.linalg.norm(r_vec)
                if r_mag < 0.3:  # Avoid singularity
                    return np.array([0, 0, 0])
                r_hat = r_vec / r_mag
                k_scaled = 0.6  # Scaling factor for visualization
                return k_scaled * charge_val / (r_mag**2) * r_hat
            
            # Sum fields from all charges
            field1 = single_charge_field(q1_pos, q1_val)
            field2 = single_charge_field(q2_pos, q2_val)
            field3 = single_charge_field(q3_pos, q3_val)
            
            return field1 + field2 + field3

        # 6. Create animated vector field
        def create_field_vectors():
            field_vectors = VGroup()
            
            # Define grid points
            for x in np.arange(-7, 7, 0.8):
                for y in np.arange(-4, 4, 0.8):
                    pos = np.array([x, y, 0])
                    
                    # Skip positions too close to charges
                    if (np.linalg.norm(pos - q1_pos) < 0.4 or 
                        np.linalg.norm(pos - q2_pos) < 0.4 or 
                        np.linalg.norm(pos - q3_pos) < 0.4):
                        continue
                    
                    # Calculate total field
                    efield_vec = calculate_total_efield(
                        pos, 
                        q1_tracker.get_value(),
                        q2_tracker.get_value(),
                        q3_tracker.get_value()
                    )
                    
                    # Limit arrow length for visualization
                    max_length = 0.5
                    if np.linalg.norm(efield_vec) > max_length:
                        efield_vec = efield_vec / np.linalg.norm(efield_vec) * max_length
                    
                    if np.linalg.norm(efield_vec) > 0.05:  # Only show significant vectors
                        arrow = Arrow(
                            pos, pos + efield_vec,
                            fill_color=GREEN, stroke_color=GREEN,
                            buff=0.0, stroke_width=2
                        )
                        field_vectors.add(arrow)
            
            return field_vectors

        # Create initial field vectors
        initial_field_vectors = create_field_vectors()
        field_vectors = always_redraw(create_field_vectors)
        
        # 7. Animate field appearing
        self.play(FadeOut(grid),FadeOut(initial_charge_label1),FadeOut(initial_charge_label2),FadeOut(initial_charge_label3),FadeOut(superposition_text))
        self.play(DrawBorderThenFill(initial_field_vectors),run_time = 2)
        self.remove(initial_field_vectors)
        self.add(field_vectors)
        charge_labels_surround = SurroundingRectangle(charge_labels, color=BLACK, fill_opacity=0.8, fill_color=BLACK,buff=0.1)
        title_surround = SurroundingRectangle(superposition_text, color=BLACK, fill_opacity=0.8, fill_color=BLACK,buff=0.1)
        self.play(
        	FadeInByLetter(initial_charge_label1),FadeInByLetter(initial_charge_label2),FadeInByLetter(initial_charge_label3),
        	FadeIn(superposition_text))
        self.remove(initial_charge_label1,initial_charge_label2,initial_charge_label3)
        self.add(charge_labels)
        self.wait(3)

        # 8. Animate charge values changing to show field variation
        self.play(
            q1_tracker.animate.set_value(5.0),
            run_time=2
        )
        self.wait(3)

        self.play(
            q2_tracker.animate.set_value(-3),
            run_time=2
        )
        self.wait(3)

        self.play(
            q3_tracker.animate.set_value(-3.0),
            run_time=2
        )
        self.wait(3)

        # 9. Reset to good values for field lines
        self.play(
            q1_tracker.animate.set_value(2.0),
            q2_tracker.animate.set_value(-1.0),
            q3_tracker.animate.set_value(1.5),
            run_time=2
        )
        self.wait(5)

        # 10. Introduce field lines concept
        fieldline_text = TexText(
            "Field lines follow the electric field direction",
            font_size=32,
            color=YELLOW
        ).to_edge(UP, buff=0.5)

        self.play(ReplacementTransform(superposition_text, fieldline_text))
        # self.wait(2)

        # 11. Create field lines (simplified approach)
        def create_field_line_from_point(start_point, step_size=0.05, max_steps=200):
            """Create a field line starting from a given point"""
            points = [start_point]
            current_point = start_point.copy()
            
            for step in range(max_steps):
                # Calculate field at current point
                field = calculate_total_efield(
                    current_point,
                    q1_tracker.get_value(),
                    q2_tracker.get_value(),
                    q3_tracker.get_value()
                )
                
                if np.linalg.norm(field) < 0.01:  # Field too weak
                    break
                
                # Normalize and step
                field_normalized = field / np.linalg.norm(field)
                next_point = current_point + step_size * field_normalized
                
                # Check bounds
                if (abs(next_point[0]) > 7 or abs(next_point[1]) > 4):
                    break
                
                # Check if too close to charges
                if step > 5:
                    if (np.linalg.norm(next_point - q1_pos) < 0.35 or 
                        np.linalg.norm(next_point - q2_pos) < 0.3 or 
                        np.linalg.norm(next_point - q3_pos) < 0.325):
                        break
                
                points.append(next_point)
                current_point = next_point
            
            return points

        def create_field_line_mobject(points, arrow_interval=30, arrow_size=0.4, reverse_arrows=False):
            """Creates a VMobject for the field line and adds solid, centered arrows along the path"""
            line = VMobject()
            line.set_points_as_corners(points)
            line.set_stroke(BLUE, width=2)

            arrows = VGroup()
            for i in range(arrow_interval, len(points) - 1, arrow_interval):
                start = points[i]
                end = points[i + 1]
                direction = end - start
                angle = np.arctan2(direction[1], direction[0])
                if reverse_arrows:
                    angle += np.pi  # flip direction

                # Custom triangle (arrowhead) centered on the shaft
                arrow = Polygon(
                    [0, 0.2, 0],     # Tip
                    [-0.2, -0.2, 0],  # Left base
                    [0.2, -0.2, 0]    # Right base
                )
                arrow.scale(arrow_size)
                arrow.set_fill(WHITE, opacity=1)
                arrow.set_stroke(width=0)

                # Centered positioning and correct rotation
                midpoint = (start + end) / 2
                arrow.move_to(midpoint)
                arrow.rotate(angle - np.pi / 2, about_point=arrow.get_center())

                arrows.add(arrow)

            return VGroup(line, arrows)



        # 12. Generate field lines from multiple starting points
        field_lines = VGroup()
        
        # Starting points around positive charges (outward)
        positive_starts = []
        if q1_tracker.get_value() > 0:
            for angle in np.linspace(0, 2*np.pi, 8, endpoint=False):
                start = q1_pos + 0.3 * np.array([np.cos(angle), np.sin(angle), 0])
                positive_starts.append(start)
        
        if q3_tracker.get_value() > 0:
            for angle in np.linspace(0, 2*np.pi, 7, endpoint=False):
                start = q3_pos + 0.3 * np.array([np.cos(angle), np.sin(angle), 0])
                positive_starts.append(start)

        # Create field lines

        for start_point in positive_starts:
            line_points = create_field_line_from_point(start_point)
            if len(line_points) > 3:
                line_with_arrows = create_field_line_mobject(line_points)
                line_with_arrows.set_color(BLUE)
                field_lines.add(line_with_arrows)

                # Starting points near the negative charge to trace backward into it
        if q2_tracker.get_value() < 0:
            negative_starts = []

            # Add sample angles for field lines entering from right and below
            angles = np.linspace(0, 4* np.pi / 4, 1)  # right & bottom
            for angle in angles:
                start = q2_pos + 0.4 * np.array([np.cos(angle), np.sin(angle), 0])
                negative_starts.append(start)

            def trace_backward(start_point, step_size=0.05, max_steps=200):
                """Trace a field line backward into a negative charge"""
                points = [start_point]
                current_point = start_point.copy()

                for step in range(max_steps):
                    field = calculate_total_efield(
                        current_point,
                        q1_tracker.get_value(),
                        q2_tracker.get_value(),
                        q3_tracker.get_value()
                    )

                    if np.linalg.norm(field) < 0.01:
                        break

                    field_normalized = field / np.linalg.norm(field)
                    next_point = current_point - step_size * field_normalized  # Trace backward

                    if abs(next_point[0]) > 7 or abs(next_point[1]) > 4:
                        break

                    if step > 5:
                        if (np.linalg.norm(next_point - q1_pos) < 0.35 or 
                            np.linalg.norm(next_point - q2_pos) < 0.3 or 
                            np.linalg.norm(next_point - q3_pos) < 0.325):
                            break

                    points.append(next_point)
                    current_point = next_point

                return points

            # Create field lines entering the negative charge
            for start_point in negative_starts:
                line_points = trace_backward(start_point)
                if len(line_points) > 3:
                    line_with_arrows = create_field_line_mobject(line_points,reverse_arrows=True)
                    line_with_arrows.set_color(BLUE)
                    field_lines.add(line_with_arrows)


        # 13. Transition from vectors to field lines
        self.remove(charge_labels,field_vectors)
        self.add(initial_charge_label1,initial_charge_label2,initial_charge_label3,initial_field_vectors)
        self.play(
            UnDrawBorderThenFadeFill(initial_field_vectors),
            FadeOutByLetter(initial_charge_label1),
            FadeOutByLetter(initial_charge_label2),
            FadeOutByLetter(initial_charge_label3),
            # FadeOut(charge_labels_surround),
            run_time=1.5
        )
        
        # Draw field lines with animation
        self.play(
            LaggedStart(*[ShowCreation(line) for line in field_lines], lag_ratio=0.1),
            run_time=3
        )
        self.wait(20)

        # 14. Show single charge field lines for comparison
        single_charge_text = TexText(
            "Single charge field lines (radial pattern)",
            font_size=28,
            color=YELLOW
        ).to_edge(UP, buff=0.5)

        # 16. Final cleanup
        self.remove(q1,q2,q3)
        self.add(q1_dot,q2_dot,q3_dot,q1_label,q2_label,q3_label)

        self.play(
            # FadeOut(fieldline_text),
            *[UnDrawBorderThenFadeFill(line) for line in field_lines],
            UnDrawBorderThenFadeFill(q1_dot), UnDrawBorderThenFadeFill(q2_dot), UnDrawBorderThenFadeFill(q3_dot), 
            FadeOutByLetter(q1_label),FadeOutByLetter(q2_label),FadeOutByLetter(q3_label), FadeOutByLetter(fieldline_text)
            # FadeOut(title_surround)
        )
        self.wait(1)

class EField4(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        # self.add_sound(sound_file = '/path/to/your/audio/efield_4_continuous_distributions.mp3')
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_3_Electric_Fields/audio/elec_3_EField_audio4.mp3')

        self.wait(2)
        
        # 1. Start with single positive and negative point charges
        pos_charge_pos = np.array([-2, 0, 0])
        neg_charge_pos = np.array([2, 0, 0])
        
        # Create charge objects
        pos_charge = Dot(pos_charge_pos, radius=0.3, fill_color=RED_E)
        neg_charge = Dot(neg_charge_pos, radius=0.3, fill_color=BLUE_E)
        pos_label = Tex(r"+Q", font_size=32, color=WHITE).move_to(pos_charge_pos)
        neg_label = Tex(r"-Q", font_size=32, color=WHITE).move_to(neg_charge_pos)
        
        # Show charges
        self.play(
            DrawBorderThenFill(pos_charge),
            DrawBorderThenFill(neg_charge),
            FadeInByLetter(pos_label),
            FadeInByLetter(neg_label)
        )
        self.wait(2)
        
        # 2. Field line calculation functions
        def point_charge_field(pos, charge_pos, charge_val):
            """Calculate electric field at position due to point charge"""
            r_vec = pos - charge_pos
            r_mag = np.linalg.norm(r_vec)
            if r_mag < 0.25:  # Avoid singularity
                return np.array([0, 0, 0])
            r_hat = r_vec / r_mag
            k_scaled = 0.8  # Scaling factor for visualization
            return k_scaled * charge_val / (r_mag**2) * r_hat
        
        def calculate_field_at_point(pos, charges):
            """Calculate total field from multiple charges"""
            total_field = np.array([0.0, 0.0, 0.0])
            for charge_pos, charge_val in charges:
                total_field += point_charge_field(pos, charge_pos, charge_val)
            return total_field
        
        def create_field_line_from_point(start_point, charges, step_size=0.03, max_steps=300):
            """Create a field line starting from a given point"""
            points = [start_point]
            current_point = start_point.copy()
            
            for step in range(max_steps):
                field = calculate_field_at_point(current_point, charges)
                
                if np.linalg.norm(field) < 0.01:  # Field too weak
                    break
                
                # Normalize and step
                field_normalized = field / np.linalg.norm(field)
                next_point = current_point + step_size * field_normalized
                
                # Check bounds
                if (abs(next_point[0]) > 8 or abs(next_point[1]) > 5):
                    break
                
                # Check if too close to any charge
                too_close = False
                for charge_pos, _ in charges:
                    if np.linalg.norm(next_point - charge_pos) < 0.3:
                        too_close = True
                        break
                
                if too_close and step > 5:
                    break
                
                points.append(next_point)
                current_point = next_point
            
            return points
        
        def create_field_line_mobject(points, arrow_interval=25, arrow_size=0.4, reversed=False):
            """Creates a VMobject for the field line with arrows"""
            if len(points) < 2:
                return VGroup()
                
            line = VMobject()
            line.set_points_as_corners(points)
            line.set_stroke(BLUE, width=2)

            arrows = VGroup()
            for i in range(arrow_interval, len(points) - 1, arrow_interval):
                if reversed:
                    start = points[i + 1]
                    end = points[i]
                else:
                    start = points[i]
                    end = points[i + 1]
                
                direction = end - start
                if np.linalg.norm(direction) > 0:
                    angle = np.arctan2(direction[1], direction[0])

                    # Custom triangle (arrowhead)
                    arrow = Polygon(
                        [0, 0.15, 0],     # Tip
                        [-0.15, -0.15, 0],  # Left base
                        [0.15, -0.15, 0]    # Right base
                    )
                    arrow.scale(arrow_size)
                    arrow.set_fill(WHITE, opacity=1).set_color(BLUE)
                    arrow.set_stroke(width=0)

                    # Position and rotate
                    midpoint = (start + end) / 2
                    arrow.move_to(midpoint)
                    arrow.rotate(angle - np.pi / 2, about_point=arrow.get_center())

                    arrows.add(arrow)

            return VGroup(line, arrows)

        
        # 3. Generate field lines for point charges
        charges = [(pos_charge_pos, 1.0), (neg_charge_pos, -1.0)]
        field_lines = VGroup()
        
        # Positive charge - outward lines
        for angle in np.linspace(0, 2*np.pi, 12, endpoint=False):
            start = pos_charge_pos + 0.35 * np.array([np.cos(angle), np.sin(angle), 0])
            line_points = create_field_line_from_point(start, charges)
            if len(line_points) > 3:
                line_with_arrows = create_field_line_mobject(line_points)
                field_lines.add(line_with_arrows)
        # Negative charge - outgoing lines (trace backward along field)
        for angle in np.linspace(-np.pi / 3, np.pi / 3, 5):  # Right side only
            start = neg_charge_pos + 0.35 * np.array([np.cos(angle), np.sin(angle), 0])
            
            # Trace *backward* along the field to show it terminating at the negative charge
            def trace_backward(start_point, charges, step_size=0.03, max_steps=300):
                points = [start_point]
                current_point = start_point.copy()
                for step in range(max_steps):
                    field = calculate_field_at_point(current_point, charges)
                    if np.linalg.norm(field) < 0.01:
                        break
                    field_normalized = field / np.linalg.norm(field)
                    next_point = current_point - step_size * field_normalized  # Note the minus sign
                    
                    if (abs(next_point[0]) > 8 or abs(next_point[1]) > 5):
                        break
                    too_close = False
                    for charge_pos, _ in charges:
                        if np.linalg.norm(next_point - charge_pos) < 0.3:
                            too_close = True
                            break
                    if too_close and step > 5:
                        break
                    
                    points.append(next_point)
                    current_point = next_point
                return points
            
            line_points = trace_backward(start, charges)
            if len(line_points) > 3:
                line_with_arrows = create_field_line_mobject(line_points, reversed=True)
                field_lines.add(line_with_arrows)


        
        # Show field lines
        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in field_lines], lag_ratio=0.05),
            run_time=2
        )
        self.wait(14)
        
        # 4. Transition to discrete vs continuous concept
        discrete_text = TexText(
            "Discrete charge distribution",
            font_size=52,
            color=YELLOW
        ).to_edge(UP, buff=1)
        discrete_rectangle = SurroundingRectangle(discrete_text,color=BLACK, fill_opacity=0.5, fill_color=BLACK,buff=0.1)
        
        self.play(FadeIn(discrete_rectangle),FadeInByLetter(discrete_text))
        self.wait(13)
        
        continuous_text = TexText(
            "Continuous charge distributions",
            font_size=52,
            color=YELLOW
        ).to_edge(UP, buff=1)
        continuous_rectangle = SurroundingRectangle(continuous_text,color=BLACK, fill_opacity=0.5, fill_color=BLACK,buff=0.1)


        
        # 5. Clear scene for continuous distributions
        self.play(
            *[UnDrawBorderThenFadeFill(line) for line in field_lines],
            UnDrawBorderThenFadeFill(pos_charge),
            UnDrawBorderThenFadeFill(neg_charge),
            FadeOutByLetter(pos_label),
            FadeOutByLetter(neg_label),
            run_time=1.5
        )
        self.play(FadeOut(discrete_rectangle),ReplacementTransform(discrete_text, continuous_text))
        self.wait(8)
        
        # # 6. CHARGED LINE/WIRE
        def generate_discrete_line_charge(start, end, num_points=50, total_charge=1.0):
            """Returns list of (position, charge) pairs simulating a charged wire"""
            charges = []
            positions = np.linspace(start, end, num_points)
            dq = total_charge / num_points
            for pos in positions:
                charges.append((np.array([pos, 0.0, 0.0]), dq))
            return charges

        # Text label
        line_text = TexText("Positively charged line (wire)", font_size=36, color=YELLOW).to_edge(UP,buff=0.5)
        line_text_rectangle = SurroundingRectangle(line_text,color=BLACK, fill_opacity=0.5, fill_color=BLACK,buff=0.1)
        xyplane_text = TexText("(Viewing from $xy$ plane)", font_size=36, color=YELLOW).to_corner(UR,buff=0.5)
        xyplane_text_rectangle = SurroundingRectangle(xyplane_text,color=BLACK, fill_opacity=0.5, fill_color=BLACK,buff=0.1)

        # Create charged wire
        line_length = 6
        wire_start = -line_length / 2
        wire_end = line_length / 2
        charged_line = Line(
            start=np.array([wire_start, 0, 0]),
            end=np.array([wire_end, 0, 0]),
            color=RED_E,
            stroke_width=6
        )

        # Show line and label
        self.play(FadeOutByLetter(continuous_text),FadeInByLetter(line_text),FadeInByLetter(xyplane_text),DrawBorderThenFill(charged_line))
        self.wait(37)

        # Simulate continuous line charge with discrete charges
        charges = generate_discrete_line_charge(wire_start, wire_end, num_points=80, total_charge=1.0)

        field_lines = VGroup()
        for y in np.linspace(0.4, 2.5, 1):
            epsilon = 0.2
            for x in np.linspace(wire_start + 0.05, wire_end - 0.05, 8):
                for direction in [+1, -1]:  # Top and bottom
                    start_point = np.array([x, direction * epsilon, 0])
                    points = create_field_line_from_point(start_point, charges)
                    if len(points) > 3:
                        field_lines.add(create_field_line_mobject(points))

        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in field_lines], lag_ratio=0.05),
            run_time=3
        )
        self.wait(23)
        twoline_text = TexText("Two charged lines (wire)", font_size=36, color=YELLOW).to_edge(UP,buff=0.5)
        twoline_text_rectangle = SurroundingRectangle(line_text,color=BLACK, fill_opacity=0.5, fill_color=BLACK,buff=0.1)


        self.play(
            *[UnDrawBorderThenFadeFill(line) for line in field_lines],
            # FadeIn(twoline_text_rectangle),
            ReplacementTransform(line_text,twoline_text),
            # FadeOut(line_text_rectangle),
            UnDrawBorderThenFadeFill(charged_line),
            run_time=1.5
        )

        def generate_discrete_line_charge(start, end, y_offset=0.0, num_points=50, total_charge=1.0):
            """Returns list of (position, charge) pairs simulating a charged wire at given y offset"""
            charges = []
            positions = np.linspace(start, end, num_points)
            dq = total_charge / num_points
            for pos in positions:
                charges.append((np.array([pos, y_offset, 0.0]), dq))
            return charges

        def point_charge_field(pos, charge_pos, charge_val):
            r_vec = pos - charge_pos
            r_mag = np.linalg.norm(r_vec)
            if r_mag < 0.1:
                return np.array([0.0, 0.0, 0.0])
            r_hat = r_vec / r_mag
            k_scaled = 1.0
            return k_scaled * charge_val / (r_mag**2) * r_hat

        def calculate_field_at_point(pos, charges):
            field = np.zeros(3)
            for cpos, cval in charges:
                field += point_charge_field(pos, cpos, cval)
            return field

        def create_field_line_from_point(start_point, charges, step_size=0.03, max_steps=300, backward=False):
            points = [start_point]
            current_point = start_point.copy()
            for _ in range(max_steps):
                field = calculate_field_at_point(current_point, charges)
                norm = np.linalg.norm(field)
                if norm < 0.01:
                    break
                direction = (-1 if backward else 1) * field / norm
                next_point = current_point + step_size * direction

                if np.any(np.abs(next_point[:2]) > [8, 5]):
                    break

                too_close = any(np.linalg.norm(next_point - cpos) < 0.2 for cpos, _ in charges)
                if too_close and len(points) > 5:
                    break

                points.append(next_point)
                current_point = next_point
            return points

        def create_field_line_mobject(points, arrow_interval=25, arrow_size=0.4, backward=False):
            if len(points) < 2:
                return VGroup()
            line = VMobject()
            line.set_points_as_corners(points)
            line.set_stroke(BLUE, width=2)

            arrows = VGroup()
            for i in range(arrow_interval, len(points) - 1, arrow_interval):
                start = points[i]
                end = points[i + 1]
                direction = end - start
                if np.linalg.norm(direction) > 0:
                    angle = np.arctan2(direction[1], direction[0])
                    if backward:
                        angle += np.pi  # flip direction for reverse-traced lines

                    arrow = Polygon(
                        [0, 0.15, 0],
                        [-0.15, -0.15, 0],
                        [0.15, -0.15, 0]
                    ).scale(arrow_size).set_fill(opacity=1).set_color(BLUE).set_stroke(width=1)

                    arrow.move_to((start + end) / 2)
                    arrow.rotate(angle - np.pi / 2, about_point=arrow.get_center())
                    arrows.add(arrow)
            return VGroup(line, arrows)


        # === WIRE SETUP ===
        line_length = 5
        wire_start = -line_length / 2
        wire_end = line_length / 2
        offset = 1.5  # vertical offset between wires

        # Top (positive) line
        pos_wire = Line(
            start=np.array([wire_start, offset, 0]),
            end=np.array([wire_end, offset, 0]),
            color=RED_E, stroke_width=6
        )
        pos_label = Tex("+\lambda", color=WHITE).next_to(pos_wire, UP, buff=0.3)

        # Bottom (negative) line
        neg_wire = Line(
            start=np.array([wire_start, -offset, 0]),
            end=np.array([wire_end, -offset, 0]),
            color=BLUE_E, stroke_width=6
        )
        neg_label = Tex("-\lambda", color=WHITE).next_to(neg_wire, DOWN, buff=0.3)

        self.play(
            DrawBorderThenFill(pos_wire),
            DrawBorderThenFill(neg_wire),
            FadeIn(pos_label),
            FadeIn(neg_label)
        )
        self.wait(4)

        # Discretize both lines
        charges_pos = generate_discrete_line_charge(wire_start, wire_end, y_offset=offset, total_charge=1.0, num_points=60)
        charges_neg = generate_discrete_line_charge(wire_start, wire_end, y_offset=-offset, total_charge=-1.0, num_points=60)
        charges = charges_pos + charges_neg

        # === FIELD LINES ===
        field_lines = VGroup()
        epsilon = 0.2
        for x in np.linspace(wire_start + 0.2, wire_end - 0.2, 10):
            # Field lines from positive (top) wire — ABOVE
            start_point_above = np.array([x, epsilon + offset, 0])
            points_above = create_field_line_from_point(start_point_above, charges)
            if len(points_above) > 3:
                field_lines.add(create_field_line_mobject(points_above))

            # Field lines from positive (top) wire — BELOW
            start_point_below = np.array([x, -epsilon + offset, 0])
            points_below = create_field_line_from_point(start_point_below, charges)
            if len(points_below) > 3:
                field_lines.add(create_field_line_mobject(points_below))

            # Field lines from negative (bottom) wire — BELOW only (reverse direction)
            start_point_neg = np.array([x, -epsilon - offset, 0])
            points_neg = create_field_line_from_point(start_point_neg, charges, backward=True)
            if len(points_neg) > 3:
                field_lines.add(create_field_line_mobject(points_neg, backward=True))


        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in field_lines], lag_ratio=0.05),
            run_time=3
        )
        self.wait(50)


        self.play(
            *[UnDrawBorderThenFadeFill(line) for line in field_lines],
            UnDrawBorderThenFadeFill(pos_wire),
            UnDrawBorderThenFadeFill(neg_wire),
            FadeOutByLetter(pos_label),
            FadeOutByLetter(neg_label),
            FadeOutByLetter(twoline_text),
            FadeOutByLetter(xyplane_text),
            # FadeOut(twoline_text_rectangle),
            # FadeOut(xyplane_text_rectangle),
            run_time=1.5
        )
        self.wait(1)


class EField5(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        # self.add_sound(sound_file = '/path/to/your/audio/efield_5_derivation.mp3')
        
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_3_Electric_Fields/audio/elec_3_EField_audio5.mp3')

        self.wait(2)
        
        # 1. Setup - Title and coordinate system
        title = TexText("Calculating the electric field from continuous distributions", 
                       font_size=48, color=YELLOW).to_edge(UP, buff=0.5)
        title_rect = SurroundingRectangle(title, color=BLACK, fill_opacity=0.7, 
                                        fill_color=BLACK, buff=0.2)
        
        self.play(FadeInByLetter(title))
        self.wait(2)
        
        # 2. Create coordinate system and wire
        axes = NumberPlane(
            x_range=[-3, 3, 1],
            y_range=[-3, 3, 1],
        ).shift(3.5*LEFT)
        
        x_label = Tex("x", font_size=32).next_to(axes.x_axis.get_end(), DOWN)
        y_label = Tex("y", font_size=32).next_to(axes.y_axis.get_end(), LEFT)
        def create_brace_between_points(p1, p2, direction=DOWN, buff=0.3, **kwargs):
            dummy_line = Line(p1, p2)
            return Brace(dummy_line, direction=direction, buff=buff, **kwargs)
        
        # Wire along x-axis
        wire_length = 3
        wire = Line(
            start=axes.c2p(-wire_length/2, 0),
            end=axes.c2p(wire_length/2, 0),
            color=RED_E,
            stroke_width=8
        )
        
        # Length label
        length_brace = create_brace_between_points(
            axes.c2p(-wire_length/2, 0),
            axes.c2p(wire_length/2, 0),
            direction=DOWN,
            buff=0.3
        )
        length_label = Tex("L", font_size=32).next_to(length_brace, DOWN)
        
        self.play(
            FadeOutByLetter(title),
            DrawBorderThenFill(axes),
            FadeInByLetter(x_label), FadeInByLetter(y_label)
        )
        self.wait(1)
        
        self.play(
            DrawBorderThenFill(wire),
            DrawBorderThenFill(length_brace),
            FadeInByLetter(length_label)
        )
        self.wait(13)
        
        # Mathematical derivation box
        derivation_box = Rectangle(
            width=7,
            height=6,
            color=WHITE,
            fill_opacity=0.85,
            fill_color=BLACK,
            stroke_width=2
        ).next_to(axes, RIGHT, buff=0.5)
        
        self.play(DrawBorderThenFill(derivation_box))
        self.wait(1)
        
        # Animate a moving dx segment across the wire
        dx_height = 0.15
        dx_marker = Line(
            start=axes.c2p(0, -dx_height/2),
            end=axes.c2p(0, dx_height/2),
            stroke_color=YELLOW,
            stroke_width=6
        )
        dx_label = Tex("dx", font_size=24).next_to(dx_marker, UP, buff=0.1)
        dx_group = VGroup(dx_marker, dx_label)
        dx_group.move_to(axes.c2p(-wire_length / 2, 0.125))
        
        # Step explanation
        steps_text = TexText(r"\underline{Steps}",font_size=36).move_to(derivation_box.get_top() + DOWN*0.5)
        Breakdown_text = TexText(r"1. Break down into infinitesimally small \\ points $dx$ with charge $dQ$",font_size=32).next_to(steps_text,DOWN,buff=0.3)
        coulomb_law_eq = TexText(r"2. Find field contributions $d\vec{E} = \frac{1}{4\pi\varepsilon_0} \frac{dQ}{r^2} \hat{r}$",
            font_size=32
        ).next_to(Breakdown_text, DOWN, buff=0.6)
        
        self.play(FadeInByLetter(steps_text))
        self.wait(2)
        self.play(FadeInByLetter(Breakdown_text))
        self.play(DrawBorderThenFill(dx_group))
        self.wait(2)
        
        # Animate motion across the wire
        self.play(
            dx_group.animate.move_to(axes.c2p(wire_length / 2, 0.125)),
            run_time=1,
            rate_func=linear
        )
        self.play(UnDrawBorderThenFadeFill(dx_group))
        self.wait(6)

        
        note = TexText(r"3. Integrate to find the total field $\vec{E} = \int d\vec{E}$", 
            font_size=32
        ).next_to(coulomb_law_eq, DOWN, buff=0.6)
        self.play(FadeInByLetter(coulomb_law_eq))
        self.wait(5)
        self.play(FadeInByLetter(note))
        self.wait(5)
        self.play(FadeOutByLetter(steps_text),FadeOutByLetter(coulomb_law_eq),FadeOutByLetter(Breakdown_text),FadeOutByLetter(note))
        self.wait(2)
        
        # 3. Show uniform charge distribution concept
        charge_density_text = Tex(r"\text{Linear charge density: } \lambda = \frac{Q}{L}", 
                                font_size=32).move_to(derivation_box.get_top() + DOWN * 0.5)
        Uniform_text = TexText(r"Uniformly charged line", font_size=32).next_to(axes, UP,buff=0.1).shift(3*DOWN)
        
        self.play(FadeInByLetter(charge_density_text),FadeInByLetter(Uniform_text))
        self.wait(15)
        self.play(FadeOutByLetter(Uniform_text))
        
        # NEW ANIMATIONS START HERE - Following your narration exactly
        
        # Show small chunk delta x with charge delta Q
        segment_x = 0.5
        segment_width = 0.3
        segment = Rectangle(
            width=segment_width * axes.x_axis.get_unit_size(),
            height=0.15,
            color=YELLOW,
            fill_opacity=0.8,
            fill_color=YELLOW
        ).move_to(axes.c2p(segment_x, 0))
        
        delta_x_brace = create_brace_between_points(
            axes.c2p(segment_x - segment_width/2, 0),
            axes.c2p(segment_x + segment_width/2, 0),
            direction=UP,
            buff=0.2
        )
        delta_x_label = Tex(r"\Delta x", font_size=24).next_to(delta_x_brace, UP, buff=0.1)
        
        self.play(
            DrawBorderThenFill(segment),
            DrawBorderThenFill(delta_x_brace),
            FadeInByLetter(delta_x_label)
        )
        self.wait(2)
        
        # Show delta Q equation
        delta_q_eq = Tex(r"\Delta Q = \lambda \Delta x", font_size=32, color=YELLOW).next_to(charge_density_text, DOWN, buff=0.3)
        self.play(FadeInByLetter(delta_q_eq))
        self.wait(6)
        
        # Show delta E contribution
        delta_e_eq = Tex(r"\Delta \vec{E} \approx \frac{1}{4\pi\varepsilon_0} \frac{\Delta Q}{r^2} \hat{r}", 
                        font_size=32, color=YELLOW).next_to(delta_q_eq, DOWN, buff=0.3)
        self.play(FadeInByLetter(delta_e_eq))
        self.wait(26)
        
        # Show summation concept
        sum_eq = Tex(r"\vec{E} = \sum \Delta \vec{E}", font_size=32, color=GREEN).next_to(delta_e_eq, DOWN, buff=0.3)
        self.play(FadeInByLetter(sum_eq))
        self.wait(4)
        
        # Rewrite in terms of delta x
        sum_detailed = Tex(r"\vec{E} = \sum_{x=-L/2}^{L/2} \frac{1}{4\pi\varepsilon_0} \frac{\lambda \Delta x}{r^2} \hat{r}", 
                          font_size=32, color=GREEN).next_to(sum_eq, DOWN, buff=0.3)
        self.play(FadeInByLetter(sum_detailed))
        self.wait(34)
        
        # Clear for limiting process explanation
        self.play(FadeOutByLetter(delta_q_eq), FadeOutByLetter(delta_e_eq), FadeOutByLetter(sum_eq), FadeOutByLetter(sum_detailed), FadeOutByLetter(charge_density_text))
        
        # Show the limiting process - Delta x -> dx
        limit_text = TexText(r"Taking the limit as $\Delta x \to 0$:", font_size=32, color=BLUE).move_to(derivation_box.get_top() + DOWN * 0.5)
        self.play(FadeInByLetter(limit_text))
        self.wait(1)
        
        # Animate segment getting smaller
        smaller_segments = []
        smaller_braces = []
        smaller_labels = []
        
        for i, width in enumerate([0.2, 0.1, 0.05]):
            new_segment = Rectangle(
                width=width * axes.x_axis.get_unit_size(),
                height=0.15,
                color=YELLOW,
                fill_opacity=0.8,
                fill_color=YELLOW
            ).move_to(axes.c2p(segment_x, 0))
            
            new_brace = create_brace_between_points(
                axes.c2p(segment_x - width/2, 0),
                axes.c2p(segment_x + width/2, 0),
                direction=UP,
                buff=0.2
            )
            
            if i == 2:
                new_label = Tex(r"dx", font_size=28, color=GREEN).next_to(new_brace, UP, buff=0.1)
            else:
                new_label = Tex(r"\Delta x", font_size=28).next_to(new_brace, UP, buff=0.1)
            
            smaller_segments.append(new_segment)
            smaller_braces.append(new_brace)
            smaller_labels.append(new_label)
        
        # Animate the shrinking
        for i in range(len(smaller_segments)):
            if i == 0:
                self.play(
                    ReplacementTransform(segment, smaller_segments[i]),
                    ReplacementTransform(delta_x_brace, smaller_braces[i]),
                    ReplacementTransform(delta_x_label, smaller_labels[i])
                )
            else:
                self.play(
                    ReplacementTransform(smaller_segments[i-1], smaller_segments[i]),
                    ReplacementTransform(smaller_braces[i-1], smaller_braces[i]),
                    ReplacementTransform(smaller_labels[i-1], smaller_labels[i])
                )
            self.wait(0.5)
        
        # Show limiting equations
        limit_eqs = VGroup(
            Tex(r"\Delta x \to dx", font_size=28, color=GREEN),
            Tex(r"\Delta Q \to dQ = \lambda dx", font_size=28, color=GREEN),
            Tex(r"\Delta \vec{E} \to d\vec{E} = \frac{1}{4\pi\varepsilon_0} \frac{\lambda dx}{r^2} \hat{r}", font_size=24, color=GREEN)
        ).arrange(DOWN, buff=0.2).next_to(limit_text, DOWN, buff=0.3)
        
        for eq in limit_eqs:
            self.play(FadeInByLetter(eq))
            self.wait(2)
        
        # Show integral transformation
        integral_text = TexText(r"Sum becomes integral:", font_size=32, color=BLUE).next_to(limit_eqs, DOWN, buff=0.3)
        integral_eq = Tex(r"\vec{E} = \int_{-L/2}^{L/2} \frac{1}{4\pi\varepsilon_0} \frac{\lambda dx}{r^2} \hat{r}", 
                         font_size=28, color=GREEN).next_to(integral_text, DOWN, buff=0.2)
        self.wait(12)
        self.play(FadeInByLetter(integral_text))
        self.wait(1)
        self.play(FadeInByLetter(integral_eq))
        self.wait(8)
        
        # Clear for vector setup
        self.play(
            UnDrawBorderThenFadeFill(smaller_segments[-1]), UnDrawBorderThenFadeFill(smaller_braces[-1]), FadeOutByLetter(smaller_labels[-1]),
            FadeOutByLetter(limit_text), FadeOutByLetter(limit_eqs), FadeOutByLetter(integral_text), FadeOutByLetter(integral_eq)
        )
        
        # Show vector r definition
        # Add test point P
        test_point = axes.c2p(1, 2, 0)  # Point P at (x', y', z')
        point_P = Dot(test_point, radius=0.1, color=WHITE)
        point_label = Tex("P(x_P, y_P, z_P)", font_size=28, color=WHITE).next_to(point_P, UR, buff=0.1)
        
        # Show small element at position x on line
        element_x = 0.5
        element_dot = Dot(axes.c2p(element_x, 0), radius=0.08, color=YELLOW)
        element_label = Tex("(x,0,0)", font_size=24, color=YELLOW).next_to(element_dot, DOWN, buff=0.1)
        
        self.play(FadeIn(point_P), FadeInByLetter(point_label))
        self.play(FadeIn(element_dot), FadeInByLetter(element_label))
        self.wait(1)
        
        # Show r vector
        r_vector = Arrow(
            start=axes.c2p(element_x, 0),
            end=test_point,
            color=ORANGE,
            buff=0.05,
            stroke_width=3
        )
        r_label = Tex(r"\vec{r}", font_size=28, color=ORANGE).move_to(
            (axes.c2p(element_x, 0) + test_point) / 2 + LEFT * 0.2
        )
        
        self.play(DrawBorderThenFill(r_vector), FadeInByLetter(r_label))
        self.wait(5)
        
        # Vector definition equations
        vector_def = VGroup(
            Tex(r"\vec{r} = \begin{bmatrix}x_P\\ y_P\\ z_P\end{bmatrix} - \begin{bmatrix} x\\ 0\\ 0 \end{bmatrix} = \begin{bmatrix} x'-x \\ y' \\ z' \end{bmatrix}", font_size=28, color=ORANGE),
            Tex(r"|\vec{r}| = \sqrt{(x_P -x)^2 + y_P^2 + z_P^2}", font_size=28, color=ORANGE),
            Tex(r"\hat{r} =  \frac{1}{\sqrt{(x_P -x)^2 + y_P^2 + z_P^2}}\begin{bmatrix} x_P -x \\ y_P \\ z_P \end{bmatrix} ", font_size=28, color=ORANGE)
        ).arrange(DOWN, buff=0.2).move_to(derivation_box.get_top() + DOWN * 1.75)
        
        for eq in vector_def:
            self.play(FadeInByLetter(eq))
            self.wait(2)
        
        self.wait(7)
        # self.play(FadeOut(vector_def))
        
        # Show vector components
        component_text = TexText(r"Writing $\vec{E}$ in components:", font_size=32, color=BLUE).next_to(vector_def, DOWN, buff=0.3)
        component_eq = Tex(r"\vec{E} = \int_{-L/2}^{L/2} \frac{1}{4\pi\varepsilon_0} \frac{\lambda dx}{[(x_P - x)^2 + y_P^2 + z_P^2]^{\frac{3}{2}}} \begin{bmatrix}x_P - x \\ y_P \\ z_P  \end{bmatrix}", 
                          font_size=28, color=GREEN).next_to(component_text, DOWN, buff=0.3)
        component_eq2 = Tex(r"\begin{bmatrix} E_x \\ E_y \\ E_z \end{bmatrix} = \int_{-L/2}^{L/2} \frac{1}{4\pi\varepsilon_0} \frac{\lambda dx}{[(x_P - x)^2 + y_P^2 + z_P^2]^{\frac{3}{2}}} \begin{bmatrix}x_P - x \\ y_P \\ z_P  \end{bmatrix}", 
                          font_size=28, color=GREEN).next_to(component_text, DOWN, buff=0.3)

        self.play(FadeInByLetter(component_text))
        self.play(FadeInByLetter(component_eq))
        self.wait(1)
        self.play(ReplacementTransform(component_eq,component_eq2))
        self.wait(5)
        
        # Clear for E_x calculation

        self.play(FadeOutByLetter(vector_def),FadeOutByLetter(component_text), component_eq2.animate.shift(4*UP),UnDrawBorderThenFadeFill(r_vector),FadeOutByLetter(r_label),UnDrawBorderThenFadeFill(point_P),FadeOutByLetter(point_label),UnDrawBorderThenFadeFill(element_dot),FadeOutByLetter(element_label))
        
        # E_x component calculation - STEP BY STEP
        ex_title = TexText(r"Calculating $E_x$ component:", font_size=32, color=BLUE).next_to(component_eq2, DOWN, buff=0.3)
        self.play(FadeInByLetter(ex_title))
        self.wait(1)
        
        # Step 1: Write the integral for E_x
        ex_step1 = Tex(r"E_x = \int_{-L/2}^{L/2} \frac{1}{4\pi\varepsilon_0} \frac{\lambda dx}{r^2} \frac{x_P-x}{r}", 
                      font_size=26, color=GREEN).next_to(ex_title, DOWN, buff=0.2)
        # self.play(FadeIn(ex_step1))
        self.wait(2)
        
        # Step 2: Substitute r
        ex_step2 = Tex(r"E_x = \frac{\lambda}{4\pi\varepsilon_0} \int_{-L/2}^{L/2} \frac{(x_P-x)}{[(x_P-x)^2 + y_P^2 + z_P^2]^{3/2}}dx", 
                      font_size=28, color=GREEN).next_to(ex_title, DOWN, buff=0.5)
        self.play(FadeInByLetter(ex_step2))
        self.wait(8)
        
        
        # Show integral evaluation hint
        integral_hint = TexText(r"This integral evaluates to:", font_size=28, color=BLUE).next_to(ex_step2, DOWN, buff=0.3)
        self.play(FadeInByLetter(integral_hint))
        self.wait(1)
        
        # Final E_x result
        ex_final = VGroup(
            Tex(r"E_x = \frac{\lambda}{4\pi\varepsilon_0} \left[ \frac{1}{\sqrt{(x_P - L/2)^2 + \rho^2}} - \frac{1}{\sqrt{(x_P + L/2)^2 + \rho^2}} \right]",
                font_size=28, color=GREEN),
            TexText(r"(where $\rho^2 = y_P^2 + z_P^2$)", font_size=28, color=WHITE)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(integral_hint, DOWN, buff=0.2)
        ex_final[1].shift(2.5*RIGHT)
        self.play(FadeInByLetter(ex_final))
        self.wait(3)
        
        # Clear for E_y calculation
        self.play(FadeOutByLetter(ex_title), FadeOutByLetter(ex_step2), FadeOutByLetter(integral_hint), FadeOutByLetter(ex_final))
        
        # E_y component calculation
        ey_title = TexText(r"Calculating $E_y$ component:", font_size=32, color=BLUE).next_to(component_eq2, DOWN, buff=0.3)
        self.play(FadeInByLetter(ey_title))
        self.wait(2)
        
        # E_y integral
        ey_step1 = Tex(r"E_y = \frac{\lambda y_P}{4\pi\varepsilon_0} \int_{-L/2}^{L/2} \frac{1}{[(x_P-x)^2 + y_P^2 + z_P^2]^{3/2}}dx", 
                      font_size=28, color=GREEN).next_to(ey_title, DOWN, buff=0.2)
        self.play(FadeInByLetter(ey_step1))
        self.wait(2)
        
        # E_y result
        ey_final = VGroup(
            Tex(
                r"E_y = \frac{\lambda y_P}{4\pi\varepsilon_0 \rho^2} "
                r"\left[ \frac{x_P + L/2}{\sqrt{(x_P + L/2)^2 + \rho^2}} "
                r"- \frac{x_P - L/2}{\sqrt{(x_P - L/2)^2 + \rho^2}} \right]",
                font_size=26, color=GREEN
            ),
            TexText(r"(where $\rho^2 = y_P^2 + z_P^2$)", font_size=28, color=WHITE)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(ey_step1, DOWN, buff=0.2)

        ey_final[1].shift(2.5 * RIGHT)
        self.play(FadeInByLetter(ey_final))
        self.wait(2)
        
        # E_z by symmetry
        ez_text = TexText(r"Equivalently,", font_size=32, color=BLUE).next_to(ey_final, DOWN, buff=0.3)
        ez_final = VGroup(
            Tex(
                r"E_z = \frac{\lambda z_P}{4\pi\varepsilon_0 \rho^2} "
                r"\left[ \frac{x_P + L/2}{\sqrt{(x_P + L/2)^2 + \rho^2}} "
                r"- \frac{x_P - L/2}{\sqrt{(x_P - L/2)^2 + \rho^2}} \right]",
                font_size=26, color=GREEN
            )
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(ez_text, DOWN, buff=0.2)
        
        self.play(FadeInByLetter(ez_text))
        self.play(FadeInByLetter(ez_final))
        self.wait(2)
        
        # Clear for final result
        self.play(FadeOutByLetter(component_eq2),FadeOutByLetter(ey_title), FadeOutByLetter(ey_step1), FadeOutByLetter(ey_final), FadeOutByLetter(ez_text), FadeOutByLetter(ez_final))
        
        # Show final brutal expression
        final_title = TexText(r"Final expression for electric field:", font_size=32, color=YELLOW).move_to(derivation_box.get_top() + DOWN * 0.5)
        
        final_result = VGroup(
            Tex(r"E_x = \frac{\lambda}{4\pi\varepsilon_0} \left[ \frac{1}{\sqrt{(x_P - L/2)^2 + \rho^2}} - \frac{1}{\sqrt{(x_P + L/2)^2 + \rho^2}} \right]",
                font_size=26, color=GREEN),
            Tex(r"E_y = \frac{\lambda y_P}{4\pi\varepsilon_0 \rho^2} \left[ \frac{x_P + L/2}{\sqrt{(x_P + L/2)^2 + \rho^2}} - \frac{x_P - L/2}{\sqrt{(x_P - L/2)^2 + \rho^2}} \right]",
                font_size=26, color=GREEN),
            Tex(r"E_z = \frac{\lambda z_P}{4\pi\varepsilon_0 \rho^2} \left[ \frac{x_P + L/2}{\sqrt{(x_P + L/2)^2 + \rho^2}} - \frac{x_P - L/2}{\sqrt{(x_P - L/2)^2 + \rho^2}} \right]",
                font_size=26, color=GREEN),
            TexText(r"(where $\rho^2 = y_P^2 + z_P^2$)",font_size=26, color=GREEN)
        ).arrange(DOWN, buff=0.15).next_to(final_title, DOWN, buff=0.2)
        
        self.play(FadeInByLetter(final_title))
        self.play(FadeInByLetter(final_result))
        
        self.wait(7)

        # Add this code after showing the final expressions and before the observations section

        # Parameters for vector field
        L = 4  # Length of the wire
        Q = 3  # Total charge in Coulons
        lambda_charge = Q / L  # Linear charge density
        k = 2 / (4 * np.pi * 8.854e-12)  # Coulomb's constant (simplified for visualization)
        
        # Fade out axis labels to make field easier to see
        self.play(UnDrawBorderThenFadeFill(length_brace),FadeOutByLetter(length_label))
        self.wait(1)
        
        # Add vector field title
        field_title = TexText(r"Vector field visualization:", font_size=28, color=BLUE_E).next_to(final_result, DOWN, buff=0.5)
        # self.play(FadeIn(field_title))
        self.wait(1)
        
        def calculate_efield_from_line(x_p, y_p, z_p=0, L=4, lambda_val=0.75, num_points=100):
            """
            Numerical integration of the electric field at (x_p, y_p, z_p) from a line charge along x-axis.
            """
            epsilon_0 = 1  # Visualisation constant
            k = 2 / (4 * np.pi * epsilon_0)
            
            x_prime_vals = np.linspace(-L/2, L/2, num_points)
            dx = x_prime_vals[1] - x_prime_vals[0]
            
            E = np.zeros(3)
            
            for x_prime in x_prime_vals:
                r_vec = np.array([x_p - x_prime, y_p, z_p])
                r_mag = np.linalg.norm(r_vec)
                if r_mag < 1e-3:
                    continue  # avoid singularity
                dE = (k * lambda_val * dx / r_mag**3) * r_vec
                E += dE
                
            return E

        
        # Create vector field
        field_vectors = VGroup()
        
        # Define grid points for field calculation
        x_range = np.arange(-2.5, 3, 0.5)
        y_range = np.arange(-2.5, 3, 0.5)
        
        for x_grid in x_range:
            for y_grid in y_range:
                # Skip points too close to the wire
                if abs(y_grid) < 0.01:
                    continue
                    
                # Calculate field at this point
                E_field = calculate_efield_from_line(x_grid, y_grid, 0, L, lambda_charge)
                
                # Convert to screen coordinates
                pos = axes.c2p(x_grid, y_grid, 0)
                
                # Limit arrow length for visualization
                max_length = 0.4
                E_magnitude = np.linalg.norm(E_field)
                if E_magnitude > 0.02:  # Only show significant fields
                    if E_magnitude > max_length:
                        E_field = E_field / E_magnitude * max_length
                    
                    # Create field vector arrow
                    end_pos = pos + np.array([E_field[0] * axes.x_axis.get_unit_size(), 
                                            E_field[1] * axes.y_axis.get_unit_size(), 0])
                    
                    arrow = Arrow(
                        pos, end_pos,
                        fill_color=ORANGE, stroke_color=ORANGE,
                        buff=0.0, stroke_width=2
                    )
                    field_vectors.add(arrow)
        
        # Animate field vectors appearing
        self.play(
            LaggedStart(*[GrowArrow(arrow) for arrow in field_vectors], lag_ratio=0.05),
            run_time=4
        )
        self.wait(5)
        
        # Add field description
        field_description = TexText(
            r"Field vectors show direction and\\relative magnitude at each point",
            font_size=24,
            color=WHITE
        ).next_to(field_title, DOWN, buff=0.3)
        
        # self.play(FadeIn(field_description))
        # self.wait(3)
        
        # Highlight some key features
        # Show field is stronger closer to the wire
        close_point = axes.c2p(0, 0.8, 0)
        far_point = axes.c2p(0, 2, 0)
        
        close_circle = Circle(radius=0.15, color=YELLOW, stroke_width=3).move_to(close_point)
        far_circle = Circle(radius=0.15, color=YELLOW, stroke_width=3).move_to(far_point)
        
        strength_text = TexText(
            r"Field strength decreases\\with distance from wire",
            font_size=22,
            color=YELLOW
        ).next_to(far_circle, RIGHT, buff=0.3)
        
        # self.play(
        #     DrawBorderThenFill(close_circle),
        #     DrawBorderThenFill(far_circle),
        #     FadeIn(strength_text)
        # )
        # self.wait(3)
        
        # Clean up field visualization
        # self.play(
        #     FadeOut(close_circle),
        #     FadeOut(far_circle), 
        #     FadeOut(strength_text),
        #     FadeOut(field_description),
        #     FadeOut(field_title)
        # )
        
        # Keep field vectors for a moment longer
        
        # Continue with the observations section...
        # (Your existing observations code would go here)
        
        # When ready to clean up everything, include the field vectors:
        # self.play(*[FadeOut(arrow) for arrow in field_vectors])

        
        # Replace the observations section in your script with this enhanced version:

        # Show interesting observations with visual highlights
        observations_title = TexText(r"Interesting observations:", font_size=32, color=YELLOW).next_to(final_result, DOWN, buff=0.5)
        self.play(FadeInByLetter(observations_title))
        self.wait(1)

        # OBSERVATION 1: If x_P = 0, E_x = 0 (symmetry)
        obs1 = TexText(r"If $x_P = 0$: $E_x = 0$ (symmetry)", font_size=28, color=BLUE).next_to(observations_title, DOWN, buff=0.3)
        self.play(FadeInByLetter(obs1))

        # Highlight the y-axis (where x_P = 0)
        y_axis_highlight = Line(
            axes.c2p(0, -2.5), axes.c2p(0, 2.5),
            color=BLUE, stroke_width=6, stroke_opacity=0.8
        )
        self.play(DrawBorderThenFill(y_axis_highlight))

        # Show specific points on y-axis with their field vectors
        test_points_y = [axes.c2p(0, 1), axes.c2p(0, -1), axes.c2p(0, 1.5), axes.c2p(0, -1.5)]
        y_axis_dots = VGroup()
        y_axis_vectors = VGroup()

        for point in test_points_y:
            # Add dots
            dot = Dot(point, radius=0.08, color=BLUE)
            y_axis_dots.add(dot)
            
            # Calculate field at this point (should be purely in y-direction for x_P=0)
            x_coord, y_coord = axes.p2c(point)[:2]
            E_field = calculate_efield_from_line(0, y_coord, 0, L, lambda_charge)
            
            # Create arrow showing only y-component (E_x should be 0)
            if abs(E_field[1]) > 0.01:
                end_pos = point + np.array([0, E_field[1] * axes.y_axis.get_unit_size() * 0.5, 0])
                arrow = Arrow(point, end_pos, color=GREEN, stroke_width=3, buff=0.0)
                y_axis_vectors.add(arrow)

        # self.play(*[FadeIn(dot) for dot in y_axis_dots], lag_ratio=0.2)
        # self.play(*[GrowArrow(arrow) for arrow in y_axis_vectors], lag_ratio=0.2)

        # Add explanatory text
        symmetry_text1 = TexText(
            r"Vectors point purely vertically\\(no horizontal component)",
            font_size=22, color=BLUE
        ).next_to(axes, RIGHT, buff=2).shift(UP)

        # self.play(FadeIn(symmetry_text1))
        self.wait(17)

        # Clean up observation 1
        self.play(FadeOutByLetter(obs1), FadeOut(y_axis_highlight))

        # OBSERVATION 2: If y_P = 0, E_y = 0 (symmetry)
        obs2 = TexText(r"If $y_P = 0$: $E_y = 0$ (symmetry)", font_size=28, color=GREEN).next_to(observations_title, DOWN, buff=0.3)
        self.play(FadeInByLetter(obs2))

        # Highlight the x-axis (where y_P = 0, but exclude the wire itself)
        x_axis_left = Line(axes.c2p(-2.5, 0), axes.c2p(0, 0), color=GREEN, stroke_width=6, stroke_opacity=0.8)
        x_axis_right = Line(axes.c2p(0, 0), axes.c2p(2.5, 0), color=GREEN, stroke_width=6, stroke_opacity=0.8)
        # self.play(DrawBorderThenFill(x_axis_left), DrawBorderThenFill(x_axis_right))

        # Show points on x-axis with field vectors
        test_points_x = [axes.c2p(-2, 0), axes.c2p(2, 0), axes.c2p(-2.5, 0), axes.c2p(2.5, 0)]
        x_axis_dots = VGroup()
        x_axis_vectors = VGroup()

        for point in test_points_x:
            dot = Dot(point, radius=0.08, color=GREEN)
            x_axis_dots.add(dot)
            
            # Calculate field (should be purely in x-direction for y_P=0)
            x_coord, y_coord = axes.p2c(point)[:2]
            E_field = calculate_efield_from_line(x_coord, 0, 0, L, lambda_charge)
            
            if abs(E_field[0]) > 0.01:
                end_pos = point + np.array([E_field[0] * 0.2, 0, 0])
                arrow = Arrow(point, end_pos, color=GREEN, stroke_width=3, buff=0.0)
                x_axis_vectors.add(arrow)

        # self.play(*[FadeIn(dot) for dot in x_axis_dots], lag_ratio=0.2)
        # self.play(*[GrowArrow(arrow) for arrow in x_axis_vectors], lag_ratio=0.2)
        x_axis_highlight = Line(
            axes.c2p(-2.5,0), axes.c2p(2.5,0),
            color=BLUE, stroke_width=6, stroke_opacity=0.8
        )
        self.play(DrawBorderThenFill(x_axis_highlight))

        symmetry_text2 = TexText(
            r"Vectors point purely horizontally\\(no vertical component)",
            font_size=22, color=GREEN
        ).next_to(axes, RIGHT, buff=2)

        # self.play(FadeIn(symmetry_text2))
        self.wait(1)

        # Clean up observation 2
        self.play(FadeOutByLetter(obs2), FadeOut(x_axis_highlight))

        # OBSERVATION 3: If z_P = 0, E_z = 0 (we're already in xy-plane)
        obs3 = TexText(r"If $z_P = 0$: $E_z = 0$ (in xy-plane)", font_size=28, color=PURPLE).next_to(observations_title, DOWN, buff=0.3)
        self.play(FadeInByLetter(obs3))

        # Create a visual representation of the xy-plane
        plane_outline = Rectangle(
            width=axes.x_axis.get_length(),
            height=axes.y_axis.get_length(),
            color=PURPLE,
            stroke_width=4,
            stroke_opacity=0.6,
            fill_opacity=0.0,
            fill_color=PURPLE
        ).move_to(axes.get_center())

        self.play(DrawBorderThenFill(plane_outline))

        # Show that all our field vectors are in this plane
        plane_text = TexText(
            r"All field vectors lie in\\the xy-plane (no z-component)",
            font_size=22, color=PURPLE
        ).next_to(axes, RIGHT, buff=2).shift(DOWN)

        # Highlight some field vectors to show they're 2D
        highlight_vectors = VGroup()
        for i in range(0, len(field_vectors), 4):  # Select every 4th vector
            original_color = field_vectors[i].get_color()
            highlight_vectors.add(field_vectors[i])

        # Temporarily change color of selected vectors
        # self.play(
        #     *[vector.animate.set_color(PURPLE) for vector in highlight_vectors],
        #     FadeIn(plane_text)
        # )
        # self.wait(2)

        # Restore original colors
        # self.play(*[vector.animate.set_color(ORANGE) for vector in highlight_vectors])
        # self.wait(2)

        # Clean up observation 3
        self.wait(1)
        self.play(FadeOut(obs3), FadeOut(plane_outline))

        # OBSERVATION 4: For infinite line (L → ∞), E_x → 0
        obs4 = TexText(r"For infinite line ($L \to \infty$): $E_x \to 0$", font_size=28, color=RED).next_to(observations_title, DOWN, buff=0.2)
        self.play(FadeIn(obs4))
        self.wait(9)

        def calculate_efield_infinite_line(x_p, y_p, z_p=0, lambda_val=0.75):
            """
            Calculate electric field from an infinite line charge along x-axis.
            For infinite line: E = (λ/2πε₀) * (ρ̂/ρ) where ρ is perpendicular distance from line
            """
            epsilon_0 = 1  # Visualization constant
            k_inf = 2 / (2 * np.pi * epsilon_0)  # Constant for infinite line
            
            # For line along x-axis, perpendicular distance is sqrt(y² + z²)
            rho = np.sqrt(y_p**2 + z_p**2)
            
            if rho < 1e-6:  # Avoid singularity on the line
                return np.array([0, 0, 0])
            
            # Field only has y and z components (no x component)
            E_y = k_inf * lambda_val * y_p / rho**2
            E_z = k_inf * lambda_val * z_p / rho**2
            
            return np.array([0, E_y, E_z])

        # Animate wire getting longer with corresponding field transformations
        longer_wires = []
        wire_lengths = [4, 6, 8, 12]  # Progressive lengths

        for length in wire_lengths:
            longer_wire = Line(
                start=axes.c2p(-length/2, 0),
                end=axes.c2p(length/2, 0),
                color=RED_E,
                stroke_width=8
            )
            longer_wires.append(longer_wire)


        infinite_components = VGroup(
            Tex(r"E_x = 0",
                font_size=32, color=GREEN),
            Tex(r"E_y = \frac{\lambda y_P}{2\pi\varepsilon_0(y_P^2 + z_P^2)}",
                font_size=32, color=GREEN),
            Tex(r"E_z = \frac{\lambda z_P}{2\pi\varepsilon_0(y_P^2 + z_P^2)}",
                font_size=32, color=GREEN)
        ).arrange(DOWN, buff=0.15).next_to(final_title, DOWN, buff=0.2)

        for item in infinite_components:
            item.align_to(infinite_components[0], LEFT)
        infinite_components.shift(1*LEFT)

        self.play(ReplacementTransform(final_result,infinite_components))

        # Show transformation of vector field as wire gets longer
        current_wire = wire
        for i, length in enumerate(wire_lengths):
            # Transform the wire
            self.play(Transform(current_wire, longer_wires[i]), run_time=0.8)
            
            # Calculate new field vectors for this length
            new_field_vectors = VGroup()
            
            # Define grid points for field calculation
            x_range = np.arange(-2.5, 3, 0.5)
            y_range = np.arange(-2.5, 3, 0.5)
            
            for x_grid in x_range:
                for y_grid in y_range:
                    # Skip points too close to the wire
                    if abs(y_grid) < 0.01:
                        continue
                    
                    # Calculate field at this point using current wire length
                    if i < len(wire_lengths) - 1:  # Still finite length
                        E_field = calculate_efield_from_line(x_grid, y_grid, 0, length, lambda_charge)
                    else:  # Final iteration - use infinite line formula
                        E_field = calculate_efield_infinite_line(x_grid, y_grid, 0, lambda_charge)
                    
                    # Convert to screen coordinates
                    pos = axes.c2p(x_grid, y_grid, 0)
                    
                    # Limit arrow length for visualization
                    max_length = 0.4
                    E_magnitude = np.linalg.norm(E_field)
                    if E_magnitude > 0.02:  # Only show significant fields
                        if E_magnitude > max_length:
                            E_field = E_field / E_magnitude * max_length
                        
                        # Create field vector arrow
                        end_pos = pos + np.array([E_field[0] * axes.x_axis.get_unit_size(), 
                                                E_field[1] * axes.y_axis.get_unit_size(), 0])
                        
                        arrow = Arrow(
                            pos, end_pos,
                            fill_color=ORANGE if i < len(wire_lengths) - 1 else GREEN,
                            stroke_color=ORANGE if i < len(wire_lengths) - 1 else GREEN,
                            buff=0.0, stroke_width=2
                        )
                        new_field_vectors.add(arrow)
            
            # Transform field vectors to new configuration
            if i == 0:
                # First iteration - transform existing field vectors
                self.play(
                    *[Transform(field_vectors[j], new_field_vectors[j]) 
                      for j in range(min(len(field_vectors), len(new_field_vectors)))],
                    run_time=1.2
                )
            else:
                # Subsequent iterations - continue transforming
                self.play(
                    *[Transform(field_vectors[j], new_field_vectors[j]) 
                      for j in range(min(len(field_vectors), len(new_field_vectors)))],
                    run_time=1.2
                )
            
            self.wait(0.5)

        # Add explanatory text for the infinite case
        infinite_explanation = TexText(
            r"Infinite line: Field becomes\\purely radial (perpendicular to line)",
            font_size=24, color=GREEN
        ).next_to(axes, RIGHT, buff=1.5).shift(UP*0.5)

        # self.play(FadeIn(infinite_explanation))

        # Highlight the radial nature with some test points
        test_points = [
            axes.c2p(0, 1.5),
            axes.c2p(0, -1.5), 
            axes.c2p(1, 1),
            axes.c2p(-1, 1)
        ]

        test_dots = VGroup()
        radial_arrows = VGroup()

        for point in test_points:
            # Add test point
            dot = Dot(point, radius=0.08, color=GREEN)
            test_dots.add(dot)
            
            # Calculate infinite line field at this point
            x_coord, y_coord = axes.p2c(point)[:2]
            E_field = calculate_efield_infinite_line(x_coord, y_coord, 0, lambda_charge)
            
            # Create radial arrow (should have no x-component)
            if np.linalg.norm(E_field) > 0.01:
                end_pos = point + np.array([
                    E_field[0] * axes.x_axis.get_unit_size() * 0.6,
                    E_field[1] * axes.y_axis.get_unit_size() * 0.6,
                    0
                ])
                arrow = Arrow(point, end_pos, color=RED, stroke_width=3, buff=0.0)
                radial_arrows.add(arrow)

        # self.play(
        #     # *[FadeIn(dot) for dot in test_dots],
        #     *[GrowArrow(arrow) for arrow in radial_arrows],
        #     lag_ratio=0.1
        # )

        # Show that E_x = 0 for all points
        ex_zero_text = TexText(
            r"$E_x = 0$ everywhere\\(purely perpendicular field)",
            font_size=22, color=RED
        ).next_to(infinite_explanation, DOWN, buff=0.3)

        # self.play(FadeIn(ex_zero_text))
        self.wait(3)

        # Show the mathematical expression for infinite line
        # infinite_formula = Tex(
        #     r"\vec{E}_{\text{infinite}} = \frac{\lambda}{2\pi\varepsilon_0} \frac{\vec{\rho}}{\rho^2}",
        #     font_size=28, color=GREEN
        # ).next_to(obs4, DOWN, buff=0.4)

        # infinite_components = Tex(
        #     r"E_x = 0, \quad E_y = \frac{\lambda y_P}{2\pi\varepsilon_0(y_P^2 + z_P^2)}, \quad E_z = \frac{\lambda z_P}{2\pi\varepsilon_0(y_P^2 + z_P^2)}",
        #     font_size=24, color=GREEN
        # ).next_to(infinite_formula, DOWN, buff=0.2)

        # self.play(FadeIn(infinite_formula))
        # self.wait(2)
        # self.play(FadeIn(infinite_components))
        self.wait(3)
        wire2 = Line(
            start=axes.c2p(-wire_length/2, 0),
            end=axes.c2p(wire_length/2, 0),
            color=RED_E,
            stroke_width=8
        )

        # Clean up observation 4
        self.play(
            FadeOut(obs4),
            FadeOut(observations_title),
            FadeOut(final_title),
            # FadeOut(infinite_formula),
            FadeOut(infinite_components),
            # *[FadeOut(dot) for dot in test_dots],
            # *[FadeOut(arrow) for arrow in radial_arrows],
            Transform(current_wire, wire2)  # Return to original wire
        )

        # Reset field vectors to original finite line configuration
        original_field_vectors = VGroup()
        x_range = np.arange(-2.5, 3, 0.5)
        y_range = np.arange(-2.5, 3, 0.5)

        for x_grid in x_range:
            for y_grid in y_range:
                if abs(y_grid) < 0.01:
                    continue
                    
                E_field = calculate_efield_from_line(x_grid, y_grid, 0, L, lambda_charge)
                pos = axes.c2p(x_grid, y_grid, 0)
                
                max_length = 0.4
                E_magnitude = np.linalg.norm(E_field)
                if E_magnitude > 0.02:
                    if E_magnitude > max_length:
                        E_field = E_field / E_magnitude * max_length
                    
                    end_pos = pos + np.array([E_field[0] * axes.x_axis.get_unit_size(), 
                                            E_field[1] * axes.y_axis.get_unit_size(), 0])
                    
                    arrow = Arrow(
                        pos, end_pos,
                        fill_color=ORANGE, stroke_color=ORANGE,
                        buff=0.0, stroke_width=2
                    )
                    original_field_vectors.add(arrow)

        # Transform back to original field
        self.play(
            *[Transform(field_vectors[j], original_field_vectors[j]) 
              for j in range(min(len(field_vectors), len(original_field_vectors)))],
            run_time=1
        )


        self.wait(4)

        # steps_text = TexText(r"\underline{Steps}",font_size=36).move_to(derivation_box.get_top() + DOWN*0.5)
        # Breakdown_text = TexText(r"1. Break down into infinitesimally small \\ points $dx$ with charge $dQ$",font_size=32).next_to(steps_text,DOWN,buff=0.3)
        # coulomb_law_eq = TexText(r"2. Find field contributions $d\vec{E} = \frac{1}{4\pi\varepsilon_0} \frac{dQ}{r^2} \hat{r}$",
        #     font_size=32
        # ).next_to(Breakdown_text, DOWN, buff=0.6)
        
        self.play(FadeInByLetter(steps_text))
        self.wait(1)
        self.play(FadeInByLetter(Breakdown_text))
        self.wait(4)
        self.play(FadeInByLetter(coulomb_law_eq))
        self.wait(4)
        self.play(FadeInByLetter(note))
        self.wait(34)

        
        # note = TexText(r"3. Integrate to find the total field $\vec{E} = \int d\vec{E}$", 
        #     font_size=32
        # ).next_to(coulomb_law_eq, DOWN, buff=0.6)



        # Final summary
        # self.play(FadeOut(observations_title))

        summary_text = TexText(
            "Complete derivation of electric field\\\\from a finite charged line",
            font_size=40,
            color=YELLOW
        ).move_to(derivation_box.get_center())

        # Clean up and show field visualization
        self.play(
            *[UnDrawBorderThenFadeFill(arrow) for arrow in field_vectors],
            UnDrawBorderThenFadeFill(axes),
            UnDrawBorderThenFadeFill(wire),
            FadeOutByLetter(x_label),
            FadeOutByLetter(y_label),
            UnDrawBorderThenFadeFill(derivation_box),
            FadeOutByLetter(steps_text),
            FadeOutByLetter(Breakdown_text),
            FadeOutByLetter(coulomb_law_eq),
            FadeOutByLetter(note),
        )
        self.wait(1)


class EField6(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        # self.add_sound(sound_file = '/path/to/your/audio/efield_6_summary.mp3')
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_3_Electric_Fields/audio/elec_3_EField_audio6.mp3')

        # self.wait(2)
        
        # # Opening statement about deriving expressions
        # opening_text = TexText(
        #     "We can derive expressions for the electric field\\\\due to all sorts of different charged objects",
        #     font_size=48,
        #     color=YELLOW
        # ).to_edge(UP, buff=1)
        # opening_rect = SurroundingRectangle(opening_text, color=BLACK, 
        #                                   fill_opacity=0.8, fill_color=BLACK, buff=0.2)
        
        # self.play(FadeIn(opening_rect), FadeInByLetter(opening_text))
        # self.wait(3)
        
        # # Visual examples of different charge distributions
        # examples_group = VGroup()
        
        # # Point charge
        # point_charge = Dot(radius=0.15, color=RED).shift(LEFT * 4 + UP * 0.5)
        # point_label = Tex("Point", font_size=24).next_to(point_charge, DOWN, buff=0.2)
        
        # # Line charge
        # line_charge = Line(start=LEFT * 0.5, end=RIGHT * 0.5, color=RED, stroke_width=6).shift(LEFT * 1.5 + UP * 0.5)
        # line_label = Tex("Line", font_size=24).next_to(line_charge, DOWN, buff=0.2)
        
        # # Ring charge
        # ring_charge = Circle(radius=0.3, color=RED, stroke_width=6).shift(RIGHT * 1.5 + UP * 0.5)
        # ring_label = Tex("Ring", font_size=24).next_to(ring_charge, DOWN, buff=0.2)
        
        # # Sphere charge
        # sphere_charge = Circle(radius=0.3, color=RED, fill_opacity=0.3, fill_color=RED).shift(RIGHT * 4 + UP * 0.5)
        # sphere_label = Tex("Sphere", font_size=24).next_to(sphere_charge, DOWN, buff=0.2)
        
        # examples_group.add(point_charge, point_label, line_charge, line_label, 
        #                   ring_charge, ring_label, sphere_charge, sphere_label)
        
        # self.play(
        #     LaggedStart(*[DrawBorderThenFill(obj) for obj in examples_group], lag_ratio=0.2),
        #     run_time=2
        # )
        # self.wait(2)
        
        # # Force calculation reminder
        # force_text = TexText(
        #     "Force on test charge: $\\vec{F} = q_{test} \\vec{E}$",
        #     font_size=40,
        #     color=GREEN
        # ).next_to(examples_group, DOWN, buff=0.8)
        # force_rect = SurroundingRectangle(force_text, color=BLACK, 
        #                                 fill_opacity=0.8, fill_color=BLACK, buff=0.2)
        
        # self.play(FadeIn(force_rect), FadeInByLetter(force_text))
        # self.wait(3)
        
        # # Clear for summary
        # self.play(
        #     FadeOut(opening_text), FadeOut(opening_rect),
        #     FadeOut(examples_group), FadeOut(force_text), FadeOut(force_rect)
        # )
        # self.wait(1)
        
        # Main Summary
        summarytext = TexText(r"Summary", font_size=52, color=YELLOW).shift(3*UP)
        
        summary_lines = [
            TexText(r"1. Electric field: force per unit test charge.", font_size=32),
            TexText(r"2. $\vec{E} = \frac{\vec{F}}{Q_{\text{test}}}$", font_size=32),
            TexText(r"3. Point charge field: $\vec{E} = \frac{1}{4\pi\varepsilon_0} \frac{Q}{r^2} \hat{r}$", font_size=32),
            TexText(r"4. Field lines show the direction of force on a positive test charge", font_size=32),
            TexText(r"5. Field lines are useful for predicting the field of continuous charged systems", font_size=32),
            TexText(r"6. To calculate the field for continuous charged systems, break into infinitesimally", font_size=32),
            TexText(r"small segments, then sum the field contributions to get the total field", font_size=32),
        ]

        # Position summary lines
        summary_lines[0].next_to(summarytext, DOWN, buff=0.5).shift(2*LEFT)
        for i in range(1, len(summary_lines)):
            summary_lines[i].next_to(summary_lines[i-1], DOWN, buff=0.4)
            summary_lines[i].align_to(summary_lines[0], LEFT)
        summary_lines[6].shift(0.4*RIGHT+0.25*UP)
        # Animate summary
        self.play(FadeInByLetter(summarytext))
        self.wait(2)
        
        # Animate each summary point with appropriate timing
        self.play(FadeInByLetter(summary_lines[0]))
        self.wait(10)
        
        self.play(FadeInByLetter(summary_lines[1]))
        self.wait(8)
        
        self.play(FadeInByLetter(summary_lines[2]))
        self.wait(8)
        
        self.play(FadeInByLetter(summary_lines[3]))
        self.wait(8)
        
        self.play(FadeInByLetter(summary_lines[4]))
        self.wait(11)
        
        self.play(FadeInByLetter(summary_lines[5]),FadeInByLetter(summary_lines[6]))
        self.wait(16)
        
        # # Transition to applications
        # applications_text = TexText(
        #     "Framework for understanding real charged systems:\\\\electrical circuits and electronic components",
        #     font_size=42,
        #     color=BLUE
        # ).to_edge(DOWN, buff=1.5)
        # applications_rect = SurroundingRectangle(applications_text, color=BLACK, 
        #                                        fill_opacity=0.8, fill_color=BLACK, buff=0.2)
        
        # self.play(FadeIn(applications_rect), FadeInByLetter(applications_text))
        # self.wait(5)
        
        # # Transition to energy concept
        # self.play(FadeOut(applications_text), FadeOut(applications_rect))
        
        # energy_text = TexText(
        #     "But why do we care about these interactions?\\\\The key lies in the energy...",
        #     font_size=44,
        #     color=ORANGE
        # ).to_edge(DOWN, buff=1.5)
        # energy_rect = SurroundingRectangle(energy_text, color=BLACK, 
        #                                  fill_opacity=0.8, fill_color=BLACK, buff=0.2)
        
        # self.play(FadeIn(energy_rect), FadeInByLetter(energy_text))
        # self.wait(4)
        
        # # Energy explanation
        # self.play(FadeOut(energy_text), FadeOut(energy_rect))
        
        # energy_explanation = TexText(
        #     "Moving charges transfers energy\\\\— this is how electronic devices work",
        #     font_size=44,
        #     color=ORANGE
        # ).to_edge(DOWN, buff=1.5)
        # energy_explanation_rect = SurroundingRectangle(energy_explanation, color=BLACK, 
        #                                              fill_opacity=0.8, fill_color=BLACK, buff=0.2)
        
        # self.play(FadeIn(energy_explanation_rect), FadeInByLetter(energy_explanation))
        # self.wait(4)
        
        # # Clear for next lecture announcement
        # self.play(FadeOut(energy_explanation), FadeOut(energy_explanation_rect))
        
        # Next lecture teaser
        Nexttimetext2 = TexText(r"Electric Potential", font_size=52).to_edge(BOTTOM).shift(DOWN*1.75)
        Nexttimetext1 = TexText(r"Next Lecture:", font_size=32).next_to(Nexttimetext2, UP,aligned_edge=LEFT)

        # potential_explanation = TexText(
        #     "Understanding energy in electric fields",
        #     font_size=32,
        #     color=GREEN
        # ).next_to(Nexttimetext2, DOWN, buff=0.3)
        
        self.play(FadeInByLetter(Nexttimetext1))
        self.wait(0.5)
        self.play(FadeInByLetter(Nexttimetext2))
        # self.wait(0.5)
        # self.play(FadeInByLetter(potential_explanation))
        self.wait(40)
        
        # # Visual enhancement for next lecture - show potential energy concept
        # # Simple visualization of potential energy surface
        # potential_surface = VGroup()
        
        # # Create a simple 3D-like representation of potential energy
        # for i in range(-3, 4):
        #     for j in range(-2, 3):
        #         if i*i + j*j <= 9:  # Circular boundary
        #             height = 0.5 * np.exp(-(i*i + j*j)/4)  # Gaussian-like potential
        #             dot = Dot(
        #                 point=np.array([i*0.3, j*0.3 + height, 0]),
        #                 radius=0.05,
        #                 color=interpolate_color(BLUE, RED, height)
        #             )
        #             potential_surface.add(dot)
        
        # potential_surface.scale(0.8).shift(UP * 1.5)
        
        # self.play(
        #     LaggedStart(*[FadeIn(dot) for dot in potential_surface], lag_ratio=0.02),
        #     run_time=2
        # )
        # self.wait(3)
        
        # Fade out everything
        # all_objects = [
        #     summarytext, *summary_lines, Nexttimetext1, Nexttimetext2, 
        #     potential_explanation, potential_surface
        # ]
        
        # self.play(
        #     LaggedStart(*[FadeOut(obj) for obj in all_objects], lag_ratio=0.1),
        #     run_time=3
        # )
        self.play(UnDrawBorderThenFadeFill(summarytext),UnDrawBorderThenFadeFill(summary_lines[0]),UnDrawBorderThenFadeFill(summary_lines[1]),UnDrawBorderThenFadeFill(summary_lines[2]),UnDrawBorderThenFadeFill(summary_lines[3]),UnDrawBorderThenFadeFill(summary_lines[4]),UnDrawBorderThenFadeFill(summary_lines[5]),UnDrawBorderThenFadeFill(summary_lines[6]),UnDrawBorderThenFadeFill(Nexttimetext1),UnDrawBorderThenFadeFill(Nexttimetext2))
        self.wait(1)




