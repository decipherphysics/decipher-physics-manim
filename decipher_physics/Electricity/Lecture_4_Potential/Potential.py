from manimlib import *
from gtts import gTTS
from contextlib import contextmanager
from pydub import AudioSegment
import numpy as np
from matplotlib import cm
import matplotlib.pyplot as plt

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


class ElectricPotential1(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        # self.add_sound(sound_file = '/path/to/your/audio/electric_potential_1.mp3')
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_4_Potential/audio/elec_4_potential_1_descript.mp3')

        self.wait(1)
        
        # 1. Quick recap - electric field visualization
        recap_text = TexText(
            "Electric Fields",
            font_size=48,
            color=YELLOW
        ).to_edge(UP, buff=1)
        recap_rectangle = SurroundingRectangle(recap_text, color=BLACK, fill_opacity=0.5, fill_color=BLACK, buff=0.1)
        
        self.play(FadeInByLetter(recap_text))
        self.wait(2)
        
        # Create source charge
        source_charge_pos = np.array([-3, 0, 0])
        source_charge = Dot(source_charge_pos, radius=0.4, fill_color=RED_E)
        source_label = Tex(r"+Q", font_size=36, color=WHITE).move_to(source_charge_pos)
        
        # Create test charge
        test_charge_pos = np.array([2, 0, 0])
        test_charge = Dot(test_charge_pos, radius=0.3, fill_color=BLUE_E)
        test_label = Tex(r"+q", font_size=28, color=WHITE).move_to(test_charge_pos)
        
        # Show charges
        self.play(
            DrawBorderThenFill(source_charge),
            DrawBorderThenFill(test_charge),
            FadeIn(source_label),
            FadeIn(test_label)
        )
        self.wait(3)
        
        # Electric field functions (simplified from reference)
        def point_charge_field(pos, charge_pos, charge_val):
            r_vec = pos - charge_pos
            r_mag = np.linalg.norm(r_vec)
            if r_mag < 0.3:
                return np.array([0, 0, 0])
            r_hat = r_vec / r_mag
            k_scaled = 1.2
            return k_scaled * charge_val / (r_mag**2) * r_hat
        
        def create_field_line_from_point(start_point, charges, step_size=0.04, max_steps=200):
            points = [start_point]
            current_point = start_point.copy()
            
            for step in range(max_steps):
                field = np.array([0.0, 0.0, 0.0])
                for charge_pos, charge_val in charges:
                    field += point_charge_field(current_point, charge_pos, charge_val)
                
                if np.linalg.norm(field) < 0.01:
                    break
                
                field_normalized = field / np.linalg.norm(field)
                next_point = current_point + step_size * field_normalized
                
                if (abs(next_point[0]) > 7 or abs(next_point[1]) > 4):
                    break
                
                # Check if too close to any charge
                too_close = False
                for charge_pos, _ in charges:
                    if np.linalg.norm(next_point - charge_pos) < 0.35:
                        too_close = True
                        break
                
                if too_close and step > 5:
                    break
                
                points.append(next_point)
                current_point = next_point
            
            return points
        
        def create_field_line_mobject(points, arrow_interval=30, arrow_size=0.5):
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
                    arrow = Polygon(
                        [0, 0.12, 0],
                        [-0.12, -0.12, 0],
                        [0.12, -0.12, 0]
                    )
                    arrow.scale(arrow_size)
                    arrow.set_fill(WHITE, opacity=1).set_color(BLUE)
                    arrow.set_stroke(width=0)
                    midpoint = (start + end) / 2
                    arrow.move_to(midpoint)
                    arrow.rotate(angle - np.pi / 2, about_point=arrow.get_center())
                    arrows.add(arrow)

            return VGroup(line, arrows)
        
        # Generate field lines
        charges = [(source_charge_pos, 1.0)]
        field_lines = VGroup()
        
        for angle in np.linspace(0, 2*np.pi, 10, endpoint=False):
            start = source_charge_pos + 0.45 * np.array([np.cos(angle), np.sin(angle), 0])
            line_points = create_field_line_from_point(start, charges)
            if len(line_points) > 3:
                line_with_arrows = create_field_line_mobject(line_points)
                field_lines.add(line_with_arrows)
        
        # Show field lines
        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in field_lines], lag_ratio=0.08),
            run_time=2
        )
        self.wait(6)
        
        # 2. Force visualization
        force_arrow = Arrow(
            start=test_charge_pos+ np.array([0.1, 0, 0]),
            end=test_charge_pos + np.array([1.5, 0, 0]),
            color=ORANGE,
            stroke_width=6,
            max_tip_length_to_length_ratio=0.3
        )
        force_label = Tex(r"\vec{F}", font_size=32, color=ORANGE).next_to(force_arrow, UP)
        
        self.play(
            DrawBorderThenFill(force_arrow),
            FadeIn(force_label)
        )
        self.wait(3)
        
        # 3. Clear and transition to energy question
        self.play(
            UnDrawBorderThenFadeFill(force_arrow),
            FadeOut(force_label),
            # FadeOut(recap_rectangle),
            FadeOutByLetter(recap_text),
            run_time=1.5
        )
        
        # 4. Energy question - moving charge against field
        energy_text = TexText(
            "How do we move a charge against the electric field?",
            font_size=42,
            color=YELLOW
        ).to_edge(UP, buff=1)
        energy_rectangle = SurroundingRectangle(energy_text, color=BLACK, fill_opacity=0.5, fill_color=BLACK, buff=0.1)
        
        # self.wait(3)
        
        # Show pushing force against electric force
        push_arrow = Arrow(
            start=test_charge_pos + np.array([-0.1, 0, 0]),
            end=test_charge_pos + np.array([-1.5, 0, 0]),
            color=GREEN,
            stroke_width=6,
        )
        push_label = Tex(r"\vec{F}_{push}", font_size=28, color=GREEN).next_to(push_arrow, DOWN)
        
        electric_force_arrow = Arrow(
            start=test_charge_pos + np.array([0.1, 0, 0]),
            end=test_charge_pos + np.array([1.5, 0, 0]),
            color=RED,
            stroke_width=6,
        )
        electric_force_label = Tex(r"\vec{F}_{E}", font_size=28, color=RED).next_to(electric_force_arrow, UP)
        How_text = TexText(r"How did it get here\\in the first place?",font_size=32).next_to(test_charge_pos,DOWN,buff=0.5)
        self.play(FadeInByLetter(How_text))
        self.wait(5.5)
        self.play(FadeOutByLetter(How_text))
        self.play(
            DrawBorderThenFill(electric_force_arrow),
            DrawBorderThenFill(push_arrow),
            FadeIn(electric_force_label),
            FadeIn(push_label)
        )
        self.wait(10)
        self.play(FadeOut(push_arrow),FadeOutByLetter(push_label),run_time=1.5)
        # 5. Animate charge moving closer (doing work)
        work_path = []
        start_pos = test_charge_pos.copy()
        end_pos = np.array([3, 0, 0])
        
        # Create path points for smooth animation
        for t in np.linspace(0, 1, 50):
            pos = start_pos + t * (end_pos - start_pos)
            work_path.append(pos)
        
        # Animate the charge moving closer
        self.play(
            MoveAlongPath(test_charge, VMobject().set_points_as_corners(work_path)),
            MoveAlongPath(test_label, VMobject().set_points_as_corners(work_path)),
            electric_force_label.animate.shift(0.8*RIGHT),
            Transform(electric_force_arrow, Arrow(
                start=end_pos + np.array([0.1, 0, 0]),
                end=end_pos + np.array([1, 0, 0]),
                color=RED,
                stroke_width=6,
            )),
            run_time=3
        )
        Kinetic_text = TexText(r"Kinetic Energy",font_size=32).next_to(test_charge_pos,DOWN,buff=0.5).shift(1*RIGHT)
        self.play(FadeInByLetter(Kinetic_text))
        self.wait(9)
        Question_text = TexText(r"Energy = ?",font_size=32).next_to(test_charge_pos,DOWN,buff=0.5).shift(1*RIGHT)
        self.play(ReplacementTransform(Kinetic_text,Question_text))

        self.wait(16)

        
        final_text2 = TexText(
            "Electric Potential",
            font_size=56,
            color=GOLD
        )
        
        final_rectangle2 = SurroundingRectangle(final_text2, color=BLACK, fill_opacity=0.5, fill_color=BLACK, buff=0.1)
        self.play(*[UnDrawBorderThenFadeFill(line) for line in field_lines],UnDrawBorderThenFadeFill(source_charge),FadeOutByLetter(source_label),UnDrawBorderThenFadeFill(test_charge),FadeOutByLetter(test_label),UnDrawBorderThenFadeFill(electric_force_arrow),FadeOutByLetter(electric_force_label),FadeOutByLetter(Question_text))
            # FadeIn(final_rectangle1),
            # FadeInByLetter(final_text1),
        self.play(
            # FadeIn(final_rectangle2),
            FadeInByLetter(final_text2)
        )
        self.wait(2)
        
        # 12. Clear for next scene
        self.play(
            FadeOutByLetter(final_text2),
            run_time=1.5
        )
        self.wait(1)


class ElectricPotential2(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_4_Potential/audio/elec_4_potential_2_descript.mp3')
        
        self.wait(1)
        
        # 1. Set up initial configuration - point charge and test charge
        source_charge_pos = np.array([-3.0, 0.0, 0.0])
        source_charge = Dot(source_charge_pos, radius=0.4, fill_color=RED_E)
        source_label = Tex(r"+Q_1", font_size=36, color=WHITE).move_to(source_charge_pos)
        
        test_charge_pos = np.array([2.0, 0.0, 0.0])
        test_charge = Dot(test_charge_pos, radius=0.3, fill_color=GREEN_E)
        test_label = Tex(r"+Q_2", font_size=28, color=WHITE).move_to(test_charge_pos)
        
        # Show charges
        self.play(
            DrawBorderThenFill(source_charge),
            DrawBorderThenFill(test_charge),
            FadeInByLetter(source_label),
            FadeInByLetter(test_label)
        )
        self.wait(8)
        
        # Electric field functions (from previous scene)
        def point_charge_field(pos, charge_pos, charge_val):
            r_vec = pos - charge_pos
            r_mag = np.linalg.norm(r_vec)
            if r_mag < 0.3:
                return np.array([0, 0, 0])
            r_hat = r_vec / r_mag
            k_scaled = 1.2
            return k_scaled * charge_val / (r_mag**2) * r_hat
        
        def create_field_line_from_point(start_point, charges, step_size=0.04, max_steps=200):
            points = [start_point]
            current_point = start_point.copy()
            
            for step in range(max_steps):
                field = np.array([0.0, 0.0, 0.0])
                for charge_pos, charge_val in charges:
                    field += point_charge_field(current_point, charge_pos, charge_val)
                
                if np.linalg.norm(field) < 0.01:
                    break
                
                field_normalized = field / np.linalg.norm(field)
                next_point = current_point + step_size * field_normalized
                
                if (abs(next_point[0]) > 7 or abs(next_point[1]) > 4):
                    break
                
                # Check if too close to any charge
                too_close = False
                for charge_pos, _ in charges:
                    if np.linalg.norm(next_point - charge_pos) < 0.35:
                        too_close = True
                        break
                
                if too_close and step > 5:
                    break
                
                points.append(next_point)
                current_point = next_point
            
            return points
        
        def create_field_line_mobject(points, arrow_interval=30, arrow_size=0.5):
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
                    arrow = Polygon(
                        [0, 0.12, 0],
                        [-0.12, -0.12, 0],
                        [0.12, -0.12, 0]
                    )
                    arrow.scale(arrow_size)
                    arrow.set_fill(WHITE, opacity=1).set_color(BLUE)
                    arrow.set_stroke(width=0)
                    midpoint = (start + end) / 2
                    arrow.move_to(midpoint)
                    arrow.rotate(angle - np.pi / 2, about_point=arrow.get_center())
                    arrows.add(arrow)

            return VGroup(line, arrows)
        
        # 2. Draw field lines
        charges = [(source_charge_pos, 1.0)]
        field_lines = VGroup()
        
        for angle in np.linspace(0, 2*np.pi, 8, endpoint=False):
            start = source_charge_pos + 0.45 * np.array([np.cos(angle), np.sin(angle), 0])
            line_points = create_field_line_from_point(start, charges)
            if len(line_points) > 3:
                line_with_arrows = create_field_line_mobject(line_points)
                field_lines.add(line_with_arrows)
        
        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in field_lines], lag_ratio=0.08),
            run_time=2
        )
        self.wait(2)
        
        # 3. Show charge being released and moving
        # Create trajectory path
        trajectory_points = []
        current_pos = test_charge_pos.copy()
        
        for i in range(40):
            trajectory_points.append(current_pos.copy())
            # Simple approximation of motion along field line
            direction = np.array([1, 0, 0])  # Moving away from source
            current_pos += 0.1 * direction
        
        trajectory = VMobject().set_points_as_corners(trajectory_points)
        
        # Animate charge moving and show kinetic energy
        self.play(
            MoveAlongPath(test_charge, trajectory),
            MoveAlongPath(test_label, trajectory),
            run_time=3
        )
        
        # Show kinetic energy indicator
        ke_label = TexText(r"Kinetic \\ Energy", font_size=32, color=YELLOW).next_to(test_charge, DOWN)
        self.play(FadeInByLetter(ke_label))
        self.wait(12)
        
        # 4. Reset charge position and introduce potential energy concept
        self.play(
            test_charge.animate.move_to(test_charge_pos),
            test_label.animate.move_to(test_charge_pos),
            FadeOutByLetter(ke_label)
        )
        self.wait(0.5)
        
        # Show hand holding the charge
        # hand_symbol = Tex(r"\curvearrowleft", font_size=48, color=GREEN).next_to(test_charge, UP, buff=0.3)
        holding_label = TexText(r"Held \\ fixed", font_size=24, color=GREEN).next_to(test_charge, UP, buff=0.3)
        
            # FadeIn(hand_symbol),
        self.play(
            FadeInByLetter(holding_label)
        )
        self.wait(2)
        
        # Introduce electrical potential energy
        upe_label = Tex(r"U_E", font_size=36, color=ORANGE).next_to(test_charge, DOWN)
        upe_text = TexText("Electrical Potential Energy", font_size=28, color=ORANGE).next_to(upe_label, DOWN)
        
        self.play(
            FadeInByLetter(upe_label),
            FadeInByLetter(upe_text)
        )
        self.wait(10)
        
        # 5. Clear and show gravitational analogy
        self.play(
            FadeOut(holding_label),
            FadeOut(upe_label),
            FadeOut(upe_text),
            *[FadeOut(line) for line in field_lines],
            FadeOut(source_charge),
            FadeOut(source_label),
            FadeOut(test_charge),
            FadeOut(test_label)
        )
        self.wait(1)
        
        # Gravitational analogy visualization
        ground = Line(np.array([-4, -2, 0]), np.array([4, -2, 0]), color=DARK_BROWN, stroke_width=8)
        ground_label = TexText(r"Surface of Earth", font_size=28, color=WHITE).next_to(ground, DOWN, buff=0.2)
        
        ball = Dot(np.array([0, 1, 0]), radius=0.3, fill_color=GREEN_E)
        ball_label = Tex(r"m", font_size=28, color=WHITE).move_to(ball)
        # h_vector = Arrow(start = [0,0.85,0], end = [0,-2,0], stroke_color = WHITE)
        h_vector = MeasureLine(start = [0,1,0], end = [0,-2,0], tick_height=0.3, color=WHITE).shift(RIGHT*0.5)
        h_label = Tex(r"h", font_size=32).next_to(h_vector,RIGHT).shift(0.2*LEFT)

        # Gravitational field lines (vertical)
        g_field_lines = VGroup()
        for x in np.linspace(-3, 3, 7):
            line = Line(
                start=np.array([x, 5, 0]),
                end=np.array([x, -2, 0]),
                color=PURPLE,
                stroke_width=3
            )
            # Add small arrows along the field lines
            arrow = Polygon(
                [0, 0.08, 0],
                [-0.08, -0.08, 0],
                [0.08, -0.08, 0]
            )
            # arrow.scale(0.4)
            arrow.set_fill(PURPLE, opacity=1)
            arrow.set_stroke(width=0)
            arrow.move_to(np.array([x, 0, 0]))
            arrow.rotate(-np.pi)
            
            g_field_lines.add(VGroup(line, arrow))
        
        g_label = Tex(r"g", font_size=32, color=PURPLE).move_to(np.array([3.5, 0, 0]))
        
        self.play(
            DrawBorderThenFill(ground),
            FadeInByLetter(ground_label),
            LaggedStart(*[DrawBorderThenFill(field_line) for field_line in g_field_lines], lag_ratio=0.1),
            DrawBorderThenFill(ball),
            FadeInByLetter(ball_label),
            FadeInByLetter(g_label),
            FadeInByLetter(h_vector),
            FadeInByLetter(h_label)
        )
        self.wait(28)
        
        # Show gravitational potential energy formula
        gpe_formula = Tex(r"U_g = mgh", font_size=40, color=YELLOW).to_edge(UP)
        self.play(FadeInByLetter(gpe_formula))
        self.wait(8)
        
        # 6. Transition to electrical case with parallel plates
        # Create electric field setup (parallel plates)
        # top_plate = Rectangle(width=8, height=0.3, color=RED, fill_opacity=1).shift(UP * 2)
        bottom_plate = Line(np.array([-4, -2, 0]), np.array([4, -2, 0]), color=BLUE_E, stroke_width=8)
        # top_plate_label = Tex(r"+", font_size=48, color=WHITE).move_to(top_plate)
        bottom_plate_label = Tex(r"-", font_size=48, color=WHITE).move_to(bottom_plate)
        
        # Electric field lines (vertical, between plates)
        e_field_lines = VGroup()
        for x in np.linspace(-3, 3, 7):
            line = Line(
                start=np.array([x, 5, 0]),
                end=np.array([x, -2, 0]),
                color=BLUE_B,
                stroke_width=3
            )
            # Add small arrows along the field lines pointing down
            arrow = Polygon(
                [0, 0.08, 0],
                [-0.08, -0.08, 0],
                [0.08, -0.08, 0]
            )
            # arrow.scale(0.4)
            arrow.set_fill(BLUE_B, opacity=1)
            arrow.set_stroke(width=0)
            arrow.move_to(np.array([x, 0, 0]))
            arrow.rotate(-np.pi)
            
            e_field_lines.add(VGroup(line, arrow))
        
        # Electric charge (replacing the mass)
        electric_charge = Dot(np.array([0, 1, 0]), radius=0.3, fill_color=GREEN_E)
        charge_label = Tex(r"+Q", font_size=28, color=WHITE).move_to(electric_charge)
        
        e_label = Tex(r"E", font_size=32, color=PURPLE).move_to(np.array([3.5, 0, 0]))
        
        # Show electrical potential energy formula
        epe_formula = Tex(r"U_E = QEr", font_size=40, color=ORANGE).to_edge(UP)
        r_vector = MeasureLine(start = [0,1,0], end = [0,-2,0], tick_height=0.3, color=WHITE).shift(RIGHT*0.5)
        r_label = Tex(r"r", font_size=32).next_to(r_vector,RIGHT).shift(0.2*LEFT)

        
            # FadeIn(top_plate),
            # FadeIn(top_plate_label),
        self.play(
            ReplacementTransform(ground, bottom_plate),
            ReplacementTransform(ground_label, bottom_plate_label),
            ReplacementTransform(ball, electric_charge),
            ReplacementTransform(ball_label, charge_label),
            *[ReplacementTransform(g_field_lines[i], e_field_lines[i]) for i in range(len(g_field_lines))],
            ReplacementTransform(g_label, e_label),
            ReplacementTransform(h_vector, r_vector),
            ReplacementTransform(h_label, r_label),
            ReplacementTransform(gpe_formula, epe_formula)
        )
        self.wait(2)
        
        # Show the components
        # formula_breakdown = VGroup(
        #     Tex(r"Q", font_size=36, color=BLUE).shift(LEFT * 2),
        #     Tex(r"\vec{E}", font_size=36, color=PURPLE).shift(LEFT * 0.5),
        #     Tex(r"\vec{r}", font_size=36, color=GREEN).shift(RIGHT * 1),
        # )
        
        # labels = VGroup(
        #     TexText("charge", font_size=24, color=BLUE).next_to(formula_breakdown[0], DOWN),
        #     TexText("electric field", font_size=24, color=PURPLE).next_to(formula_breakdown[1], DOWN),
        #     TexText("displacement", font_size=24, color=GREEN).next_to(formula_breakdown[2], DOWN)
        # )
        
        # self.play(
        #     LaggedStart(*[FadeIn(comp) for comp in formula_breakdown], lag_ratio=0.3),
        #     LaggedStart(*[FadeIn(label) for label in labels], lag_ratio=0.3)
        # )
        self.wait(16)
        
        # 7. Note about uniform field limitation
        uniform_note = TexText("Valid only for uniform fields", font_size=32, color=RED).next_to(epe_formula, DOWN)
        self.play(FadeInByLetter(uniform_note))
        self.wait(10)
        
        # 8. Clear and show general derivation
            # FadeOut(top_plate),
            # FadeOut(top_plate_label),
            # FadeOut(formula_breakdown),
            # FadeOut(labels),
        self.play(
            UnDrawBorderThenFadeFill(bottom_plate),
            FadeOutByLetter(bottom_plate_label),
            UnDrawBorderThenFadeFill(electric_charge),
            FadeOutByLetter(charge_label),
            *[UnDrawBorderThenFadeFill(field_line) for field_line in e_field_lines],
            FadeOutByLetter(e_label),
            FadeOutByLetter(epe_formula),
            UnDrawBorderThenFadeFill(r_vector),
            FadeOutByLetter(r_label),
            FadeOutByLetter(uniform_note)
        )
        self.wait(2)

            # FadeIn(upe_text),
        self.play(
            FadeInByLetter(holding_label),
            FadeInByLetter(upe_label),
            *[DrawBorderThenFill(line) for line in field_lines],
            DrawBorderThenFill(source_charge),
            FadeInByLetter(source_label),
            DrawBorderThenFill(test_charge),
            FadeInByLetter(test_label)
        )
        self.wait(5)
        epe_formula_vec = Tex(r"U_E = Q_2 \vec{E} \cdot \vec{r}", font_size=40, color=ORANGE).move_to(upe_label)

        self.play(ReplacementTransform(upe_label,epe_formula_vec))

        # Show dot product expansion
        # dot_product_step1 = Tex(r"U_E = Q \vec{E} \cdot \vec{r}", font_size=36).shift(UP * 2)
        dot_product_step2 = Tex(r"U_E = Q_2 |\vec{E}| |\vec{r}| \cos \theta", font_size=32).next_to(epe_formula_vec, DOWN)
        
        # self.play(FadeIn(dot_product_step1))
        # self.wait(2)
        self.wait(14)
        self.play(FadeInByLetter(dot_product_step2))
        self.wait(11.5)
        
        # Substitute E and r expressions
        substitution_step = Tex(r"U_E = Q_2 \frac{kQ_1}{r^2} r \cos 0°", font_size=32).next_to(dot_product_step2, DOWN)
        self.play(FadeInByLetter(substitution_step))
        self.wait(9)
        
        # Simplify
        simplification = Tex(r"U_E = Q_2 \frac{kQ_1}{r}", font_size=32)
        # self.play(FadeIn(simplification))
        # self.wait(2)
        
        # Final general formula
        final_formula = Tex(r"U_E = \frac{Q_1 Q_2}{4\pi\epsilon_0 r}", font_size=32, color=GOLD).next_to(substitution_step, DOWN)
        final_box = SurroundingRectangle(final_formula, color=GOLD, buff=0.2)
        
        self.play(
            FadeInByLetter(final_formula),
            DrawBorderThenFill(final_box)
        )
        self.wait(6)
        
        # 9. Show infinite separation concept
        self.play(
            FadeOutByLetter(dot_product_step2),
            FadeOutByLetter(substitution_step),
            final_formula.animate.shift(1.5*UP),
            final_box.animate.shift(1.5*UP),
        )
        self.play(final_formula.animate.shift(2*LEFT),
            final_box.animate.shift(2*LEFT),
            FadeOutByLetter(holding_label),
            FadeOutByLetter(upe_label),
            *[UnDrawBorderThenFadeFill(line) for line in field_lines],
            UnDrawBorderThenFadeFill(source_charge),
            FadeOutByLetter(source_label),
            UnDrawBorderThenFadeFill(test_charge),
            FadeOutByLetter(test_label),
            FadeOutByLetter(epe_formula_vec)
            )
        
        # Create visual showing charges getting infinitely far apart
        charge1 = Dot(np.array([-2, 2, 0]), radius=0.3, fill_color=RED_D)
        charge2 = Dot(np.array([2, 2, 0]), radius=0.3, fill_color=RED_D)
        charge1_label = Tex(r"+", font_size=24, color=WHITE).move_to(charge1)
        charge2_label = Tex(r"+", font_size=24, color=WHITE).move_to(charge2)
        
        self.play(
            DrawBorderThenFill(charge1),
            DrawBorderThenFill(charge2),
            FadeInByLetter(charge1_label),
            FadeInByLetter(charge2_label)
        )
        
        # Show them moving apart
        self.play(
            charge1.animate.shift(LEFT * 3),
            charge1_label.animate.shift(LEFT * 3),
            charge2.animate.shift(RIGHT * 3),
            charge2_label.animate.shift(RIGHT * 3),
            run_time=3
        )
        
        # Show U = 0 at infinity
        infinity_text = TexText(r"as $r \to \infty: \quad U_E \to 0$", font_size=36, color=YELLOW).next_to(final_formula, UP, buff=1)
        self.play(FadeInByLetter(infinity_text))
        self.wait(3)
        
        # 10. Universal interaction concept
        universe_text = TexText(
            r"Every charge interacts with\\every other charge in the universe",
            font_size=32,
            color=BLUE_B
        ).next_to(infinity_text, UP, buff=0.5)
        
        self.play(FadeInByLetter(universe_text))
        # self.wait(2)
        
        # Create multiple charges scattered around to show universal interaction
        universe_charges = VGroup()
        for i in range(8):
            angle = i * 2 * np.pi / 8
            pos = 2.5 * np.array([np.cos(angle), np.sin(angle), 0])
            charge = Dot(pos, radius=0.15, fill_color=random.choice([RED_E, BLUE_E]))
            universe_charges.add(charge)
        
        self.play(
            LaggedStart(*[DrawBorderThenFill(charge) for charge in universe_charges], lag_ratio=0.1),
            UnDrawBorderThenFadeFill(charge1),
            FadeOutByLetter(charge1_label),
            UnDrawBorderThenFadeFill(charge2),
            FadeOutByLetter(charge2_label)
        )
        
        # Show field lines connecting all charges (simplified)
        connection_lines = VGroup()
        for i in range(len(universe_charges)):
            for j in range(i+1, len(universe_charges)):
                line = DashedLine(
                    universe_charges[i].get_center(),
                    universe_charges[j].get_center(),
                    color=WHITE,
                    stroke_width=1,
                    stroke_opacity=0.3
                )
                connection_lines.add(line)
        
        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in connection_lines], lag_ratio=0.02),
            run_time=2
        )
        self.wait(4)
        
        # 11. Final cleanup
        self.play(
            *[UnDrawBorderThenFadeFill(charge) for charge in universe_charges],
            *[UnDrawBorderThenFadeFill(line) for line in connection_lines],
            UnDrawBorderThenFadeFill(final_formula),
            UnDrawBorderThenFadeFill(final_box),
            UnDrawBorderThenFadeFill(infinity_text),
            UnDrawBorderThenFadeFill(universe_text),
            run_time=2
        )
        self.wait(1)



class ElectricPotential3(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_4_Potential/audio/elec_4_potential_3.mp3')
        
        # self.wait(1)
        
        # 1. Initial setup - source charge and test charge
        source_charge_pos = np.array([-3.0, 0.0, 0.0])
        source_charge = Dot(source_charge_pos, radius=0.4, fill_color=RED_E)
        source_label = Tex(r"+Q_1", font_size=36, color=WHITE).move_to(source_charge_pos)
        
        test_charge_pos = np.array([2.0, 0.0, 0.0])
        test_charge = Dot(test_charge_pos, radius=0.3, fill_color=GREEN_E)
        test_label = Tex(r"+Q_2", font_size=28, color=WHITE).move_to(test_charge_pos)
        
        # Show charges
        self.play(
            DrawBorderThenFill(source_charge),
            FadeInByLetter(source_label)
        )
        # self.wait(2)
        
        # Electric field functions
        def point_charge_field(pos, charge_pos, charge_val):
            r_vec = pos - charge_pos
            r_mag = np.linalg.norm(r_vec)
            if r_mag < 0.3:
                return np.array([0, 0, 0])
            r_hat = r_vec / r_mag
            k_scaled = 1.2
            return k_scaled * charge_val / (r_mag**2) * r_hat
        
        def create_field_line_from_point(start_point, charges, step_size=0.04, max_steps=200):
            points = [start_point]
            current_point = start_point.copy()
            
            for step in range(max_steps):
                field = np.array([0.0, 0.0, 0.0])
                for charge_pos, charge_val in charges:
                    field += point_charge_field(current_point, charge_pos, charge_val)
                
                if np.linalg.norm(field) < 0.01:
                    break
                
                field_normalized = field / np.linalg.norm(field)
                next_point = current_point + step_size * field_normalized
                
                if (abs(next_point[0]) > 7 or abs(next_point[1]) > 4):
                    break
                
                # Check if too close to any charge
                too_close = False
                for charge_pos, _ in charges:
                    if np.linalg.norm(next_point - charge_pos) < 0.35:
                        too_close = True
                        break
                
                if too_close and step > 5:
                    break
                
                points.append(next_point)
                current_point = next_point
            
            return points
        
        def create_field_line_mobject(points, arrow_interval=30, arrow_size=0.5):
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
                    arrow = Polygon(
                        [0, 0.12, 0],
                        [-0.12, -0.12, 0],
                        [0.12, -0.12, 0]
                    )
                    arrow.scale(arrow_size)
                    arrow.set_fill(WHITE, opacity=1).set_color(BLUE)
                    arrow.set_stroke(width=0)
                    midpoint = (start + end) / 2
                    arrow.move_to(midpoint)
                    arrow.rotate(angle - np.pi / 2, about_point=arrow.get_center())
                    arrows.add(arrow)

            return VGroup(line, arrows)
        
        # Draw field lines
        charges = [(source_charge_pos, 1.0)]
        field_lines = VGroup()
        
        for angle in np.linspace(0, 2*np.pi, 8, endpoint=False):
            start = source_charge_pos + 0.45 * np.array([np.cos(angle), np.sin(angle), 0])
            line_points = create_field_line_from_point(start, charges)
            if len(line_points) > 3:
                line_with_arrows = create_field_line_mobject(line_points)
                field_lines.add(line_with_arrows)
        
        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in field_lines], lag_ratio=0.08),
            run_time=2
        )
        # self.wait(1)
        self.play(DrawBorderThenFill(test_charge),FadeInByLetter(test_label))
        
        # 2. Show question about varying potential energy
        question_text = TexText("How do we vary the potential energy?", font_size=32, color=YELLOW).to_edge(UP)
        self.play(FadeInByLetter(question_text))
        self.wait(4)
        
        # 3. Show work being done - moving charge closer (against field)
        self.play(FadeOutByLetter(question_text))
        
        # Helper function to calculate force magnitude based on distance
        def get_force_scale(charge_pos, source_pos, base_scale=1.0):
            distance = np.linalg.norm(charge_pos - source_pos)
            # Force scales as 1/r^2, but we'll use a modified scaling for visualization
            scale_factor = base_scale * (5.0 / distance) ** 1.5  # Adjusted for better visual effect
            return min(scale_factor, 3.0)  # Cap the maximum size
        
        # Create initial force arrows
        initial_scale = get_force_scale(test_charge_pos, source_charge_pos, 1)
        
        # External force arrow pointing toward source charge
        ext_force_arrow = Arrow(
            start=test_charge_pos + np.array([-0.3, 0, 0]),
            end=test_charge_pos + np.array([-0.3 - initial_scale, 0, 0]),
            color=ORANGE,
            stroke_width=6,
            buff=0
        )
        ext_force_label = Tex(r"\vec{F}_{\text{ext}}", font_size=28, color=ORANGE).next_to(ext_force_arrow, UP)
        
        # Coulomb force arrow pointing away from source charge
        coulomb_arrow = Arrow(
            start=test_charge_pos + np.array([0.3, 0, 0]),
            end=test_charge_pos + np.array([0.3 + initial_scale, 0, 0]),
            color=RED,
            stroke_width=6,
            buff=0
        )
        coulomb_label = Tex(r"\vec{F}_{\text{C}}", font_size=28, color=RED).next_to(coulomb_arrow, DOWN)
        
        self.play(
            DrawBorderThenFill(ext_force_arrow),
            FadeInByLetter(ext_force_label),
            DrawBorderThenFill(coulomb_arrow),
            FadeInByLetter(coulomb_label)
        )
        self.wait(5)
        
        # Show movement closer to source charge with scaling arrows
        new_pos_closer = np.array([1.0, 0.0, 0.0])
        new_scale = get_force_scale(new_pos_closer, source_charge_pos, 1)
        
        # Create new arrows with updated scale
        new_ext_arrow = Arrow(
            start=new_pos_closer + np.array([-0.3, 0, 0]),
            end=new_pos_closer + np.array([-0.3 - new_scale, 0, 0]),
            color=ORANGE,
            stroke_width=6,
            buff=0
        )
        new_coulomb_arrow = Arrow(
            start=new_pos_closer + np.array([0.3, 0, 0]),
            end=new_pos_closer + np.array([0.3 + new_scale, 0, 0]),
            color=RED,
            stroke_width=6,
            buff=0
        )
        
        self.play(
            test_charge.animate.move_to(new_pos_closer),
            test_label.animate.move_to(new_pos_closer),
            Transform(ext_force_arrow, new_ext_arrow),
            Transform(coulomb_arrow, new_coulomb_arrow),
            ext_force_label.animate.next_to(new_ext_arrow, UP),
            coulomb_label.animate.next_to(new_coulomb_arrow, DOWN),
            run_time=2
        )
        
        # Show potential energy increase
        pe_increase_text = TexText(r"Potential Energy $\uparrow$", font_size=28, color=GREEN).next_to(test_charge, DOWN, buff=0.5)
        self.play(FadeInByLetter(pe_increase_text))
        self.wait(2)
        
        # 4. Show opposite case - letting field do work
        self.play(
            UnDrawBorderThenFadeFill(ext_force_arrow),
            FadeOutByLetter(ext_force_label),
            FadeOutByLetter(pe_increase_text)
        )
        
        # Move charge to farther position with scaling Coulomb force
        new_pos_farther = np.array([3.0, 0.0, 0.0])
        far_scale = get_force_scale(new_pos_farther, source_charge_pos, 1)
        
        # Create new Coulomb arrow with updated scale for farther position
        far_coulomb_arrow = Arrow(
            start=new_pos_farther + np.array([0.3, 0, 0]),
            end=new_pos_farther + np.array([0.3 + far_scale, 0, 0]),
            color=RED,
            stroke_width=6,
            buff=0
        )
        
        self.play(
            test_charge.animate.move_to(new_pos_farther),
            test_label.animate.move_to(new_pos_farther),
            Transform(coulomb_arrow, far_coulomb_arrow),
            coulomb_label.animate.next_to(far_coulomb_arrow, DOWN),
            run_time=2
        )
        
        # Show potential energy decrease
        pe_decrease_text = TexText(r"Potential Energy $\downarrow$", font_size=28, color=RED).next_to(test_charge, DOWN, buff=0.5)
        self.play(FadeInByLetter(pe_decrease_text))
        self.wait(5)
        
        # Clean up force arrows and PE text
        self.play(
            UnDrawBorderThenFadeFill(coulomb_arrow),
            FadeOutByLetter(coulomb_label),
            FadeOutByLetter(pe_decrease_text)
        )

       
        # 5. Introduce work formula
        work_formula1 = Tex(r"W = F_{\text{net}} r", font_size=32, color=YELLOW).to_edge(UP).shift(3*RIGHT)

        self.play(FadeInByLetter(work_formula1))
        self.wait(10)
        work_formula = Tex(r"W = F_{\text{C}} r", font_size=32, color=YELLOW).to_edge(UP).shift(3*RIGHT)
        self.play(ReplacementTransform(work_formula1,work_formula))
        # 6. Show simple example - field doing work from P1 to P2
        # Set up P1 and P2 positions
        p1_pos = np.array([1.5, 0.0, 0.0])
        p2_pos = np.array([3.5, 0.0, 0.0])
        
        # Move test charge to P1
        self.play(
            test_charge.animate.move_to(p1_pos),
            test_label.animate.move_to(p1_pos)
        )
        self.wait(4)
        
        # Label P1 and P2
        p1_label = Tex("P_1", font_size=24, color=WHITE).next_to(p1_pos, DOWN,buff=0.5)
        p2_label = Tex("P_2", font_size=24, color=WHITE).next_to(p2_pos, DOWN,buff=0.5)
        
        self.play(FadeInByLetter(p1_label), FadeInByLetter(p2_label))
        self.wait(2)
        
        # Show movement with distance line
        distance_line = Line(p1_pos, p2_pos, color=PURPLE, stroke_width=4)
        distance_arrow = Arrow(p1_pos, p2_pos, color=PURPLE, stroke_width=4, buff=0.1)
        distance_label = Tex("r", font_size=28, color=PURPLE).next_to(distance_line, UP)
        
        # Show Coulomb force
        # Move charge to farther position with scaling Coulomb force
        new_pos_farther2 = p2_pos
        far_scale2 = get_force_scale(new_pos_farther2, source_charge_pos, 1)
        
        # Create new Coulomb arrow with updated scale for farther position
        # coulomb_force1 = Arrow(
        #     start=new_pos_farther2 + np.array([0.3, 0, 0]),
        #     end=new_pos_farther2 + np.array([0.3 , 0, 0]),
        #     color=RED,
        #     stroke_width=6,
        #     buff=0
        # )
        coulomb_force1 = Arrow(
            start=p1_pos + np.array([0.3, 0, 0]),
            end=p1_pos + np.array([0.3 + initial_scale, 0, 0]),
            color=RED,
            stroke_width=6,
            buff=0
        )
        coulomb_force2 = Arrow(
            start=new_pos_farther2 + np.array([0.3, 0, 0]),
            end=new_pos_farther2 + np.array([0.3 + far_scale2, 0, 0]),
            color=RED,
            stroke_width=6,
            buff=0
        )
        force_label = Tex(r"F_{\text{C}}", font_size=24, color=RED).next_to(coulomb_force1, UP)

        self.play(
            DrawBorderThenFill(coulomb_force1),
            FadeInByLetter(force_label)
        )
        
        self.play(
            test_charge.animate.move_to(new_pos_farther2),
            test_label.animate.move_to(new_pos_farther2),
            force_label.animate.next_to(coulomb_force2, UP),
            GrowArrow(distance_arrow),
            FadeInByLetter(distance_label),
            Transform(coulomb_force1, coulomb_force2),
            run_time=2
        )
        

        self.wait(1)
        
        # Animate charge moving from P1 to P2 with distance line
        # self.play(
        #     test_charge.animate.move_to(p2_pos),
        #     test_label.animate.move_to(p2_pos),

        #     coulomb_force.animate.shift(RIGHT * 2),
        #     force_label.animate.shift(RIGHT * 2),
        #     run_time=2
        # )
        self.wait(19)
        
        # 7. Show vector form limitation
        self.play(UnDrawBorderThenFadeFill(coulomb_force1),UnDrawBorderThenFadeFill(coulomb_force2), FadeOutByLetter(force_label))
        
        vector_formula = Tex(r"W = \vec{F}_{\text{C}} \cdot \vec{r}", font_size=32, color=YELLOW).to_edge(UP).shift(3*RIGHT)
        self.play(ReplacementTransform(work_formula, vector_formula))
        self.wait(1)
        
        # Update distance label to vector form
        vector_distance_label = Tex(r"\vec{r}", font_size=28, color=PURPLE).next_to(distance_line, UP)
        self.play(Transform(distance_label, vector_distance_label))
        self.wait(16)
        
        # 8. Show varying force problem
        varying_force_text = TexText("Force varies with displacement!", font_size=28, color=RED).next_to(vector_formula, DOWN)
        self.play(FadeInByLetter(varying_force_text))
        self.wait(2)
        
        # Show multiple force arrows at different positions to illustrate varying force
        # pos1 = p1_pos + np.array([0.5, 0, 0])
        # pos2 = p1_pos + np.array([1.0, 0, 0])
        # pos3 = p1_pos + np.array([1.5, 0, 0])
        
        # force1 = Arrow(pos1, pos1 + np.array([0.8, 0, 0]), color=RED, stroke_width=4)
        # force2 = Arrow(pos2, pos2 + np.array([0.6, 0, 0]), color=RED, stroke_width=4)
        # force3 = Arrow(pos3, pos3 + np.array([0.4, 0, 0]), color=RED, stroke_width=4)
        
        # self.play(
        #     DrawBorderThenFill(force1),
        #     DrawBorderThenFill(force2),
        #     DrawBorderThenFill(force3)
        # )
        self.wait(15)
        
        # 9. Show path division into segments
            # FadeOut(force1),
            # FadeOut(force2),
            # FadeOut(force3),
            # FadeOut(distance_arrow),
            # FadeOut(distance_label)
        self.play(
            FadeOutByLetter(varying_force_text),
        )

        def create_brace_between_points(p1, p2, direction=DOWN, buff=0.3, **kwargs):
            dummy_line = Line(p1, p2)
            return Brace(dummy_line, direction=direction, buff=buff, **kwargs)
        


        segment_x = 0.5
        segment_width = 0.3
        segment = Rectangle(
            width=segment_width * 1, #axes.x_axis.get_unit_size(),
            height=0.15,
            color=YELLOW,
            fill_opacity=0.8,
            fill_color=YELLOW
        ).move_to(p1_pos + np.array([0.2, 0.3, 0])).shift(0.3*DOWN)
        
        delta_x_brace = create_brace_between_points(
            (segment_x - segment_width/2, 0),
            (segment_x + segment_width/2, 0),
            direction=UP,
            buff=0.2
        ).next_to(segment,UP,buff = 0.1)
        delta_x_label = Tex(r"\Delta r", font_size=24).next_to(delta_x_brace, UP, buff=0.1)
        self.wait(1)
        self.play(
            DrawBorderThenFill(segment),
            DrawBorderThenFill(delta_x_brace),
            FadeInByLetter(delta_x_label)
        )
        self.wait(3)
        sum_formula = Tex(r"W = \sum_{\vec{r} = \vec{r}_1}^{\vec{r}_2} \vec{F} \cdot \Delta \vec{r}", font_size=32, color=ORANGE).next_to(vector_formula, DOWN)
        self.play(FadeInByLetter(sum_formula))
        
        # Animate segment getting smaller
        smaller_segments = []
        smaller_braces = []
        smaller_labels = []
        
        for i, width in enumerate([0.2, 0.1, 0.05]):
            new_segment = Rectangle(
                width=width * 1,
                height=0.15,
                color=YELLOW,
                fill_opacity=0.8,
                fill_color=YELLOW
            ).move_to(p1_pos + np.array([0.2, 0.3, 0])).shift(0.3*DOWN)
            
            new_brace = create_brace_between_points(
                (segment_x - width/2, 0),
                (segment_x + width/2, 0),
                direction=UP,
                buff=0.2
            ).next_to(new_segment,UP,buff=0.1)
            
            if i == 2:
                new_label = Tex(r"dr", font_size=28, color=GREEN).next_to(new_brace, UP, buff=0.1)
            else:
                new_label = Tex(r"\Delta r", font_size=28).next_to(new_brace, UP, buff=0.1)
            
            smaller_segments.append(new_segment)
            smaller_braces.append(new_brace)
            smaller_labels.append(new_label)

        self.wait(39)
        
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
        self.wait(1)

        # 10. Show sum formula


        
        # Show integral formula
        integral_formula = Tex(r"W = \int_{r_1}^{r_2} \vec{F} \cdot d\vec{r}", font_size=32, color=ORANGE)
        integral_formula.next_to(sum_formula, DOWN)
        self.play(FadeInByLetter(integral_formula))
        self.wait(8)
        
        # 12. Evaluate for our system
            # *[FadeOut(seg) for seg in segments],
            # *[FadeOut(arrow) for arrow in segment_arrows],
            # FadeOut(dr_label),
            # FadeOut(p1_label),
            # FadeOut(p2_label),
            # FadeOut(distance_arrow),
            # FadeOut(distance_label)
        self.play(
            FadeOutByLetter(sum_formula),
            integral_formula.animate.shift(2*UP),
            FadeOutByLetter(vector_formula),
            FadeOut(smaller_segments[2]),
            FadeOut(smaller_braces[2]),
            FadeOutByLetter(smaller_labels[2]),
        )
        
        # Show force substitution
        force_substitution = Tex(r"\vec{F} = \frac{Q_1 Q_2}{4\pi\epsilon_0 r^2} \hat{r}", 
                               font_size=28, color=BLUE).next_to(integral_formula, DOWN)
        self.play(FadeInByLetter(force_substitution))
        self.wait(2)
        
        # Show dr vector form
        dr_vector = Tex(r"d\vec{r} = dr \hat{r}", font_size=28, color=GREEN).next_to(force_substitution, DOWN)
        self.play(FadeInByLetter(dr_vector))
        self.wait(10)
        
        # Show dot product simplification
        dot_product = Tex(r"\hat{r} \cdot \hat{r} = 1", font_size=28, color=PURPLE).next_to(dr_vector, DOWN)
        self.play(FadeInByLetter(dot_product))
        self.wait(4.5)
        
        # 13. Show final integral
        self.play(
            FadeOutByLetter(force_substitution),
            FadeOutByLetter(dr_vector),
            FadeOutByLetter(dot_product)
        )
        
        final_integral = Tex(r"W = \frac{Q_1 Q_2}{4\pi\epsilon_0} \int_{r_1}^{r_2} \frac{1}{r^2} dr", 
                           font_size=28, color=YELLOW).next_to(integral_formula, DOWN)
        self.play(FadeInByLetter(final_integral))
        self.wait(12)
        
        # Show antiderivative
        antiderivative = Tex(r"= \frac{Q_1 Q_2}{4\pi\epsilon_0} \left[-\frac{1}{r}\right]_{r_1}^{r_2}", 
                           font_size=28, color=ORANGE).next_to(final_integral, DOWN)
        self.play(FadeInByLetter(antiderivative))
        self.wait(2)
        
        # Show final result
        final_result_0 = Tex(r"W = \frac{Q_1 Q_2}{4\pi\epsilon_0} \left(\frac{1}{r_1} - \frac{1}{r_2}\right)", 
                         font_size=28, color=GOLD).next_to(final_integral, DOWN)
        final_result = Tex(r"W = \frac{Q_1 Q_2}{4\pi\epsilon_0 r_1} - \frac{Q_1 Q_2}{4\pi\epsilon_0 r_2}", 
                         font_size=28, color=GOLD).next_to(final_integral, DOWN)
        result_box = SurroundingRectangle(final_result, color=GOLD, buff=0.2)
        
            # DrawBorderThenFill(result_box)
        self.play(
            ReplacementTransform(antiderivative,final_result_0),
        )
        self.wait(4)
        self.play(ReplacementTransform(final_result_0,final_result))
        self.wait(4)
           
        # 14. Connect to potential energy
            # FadeOut(vector_formula),
            # final_result.animate.shift(2*UP),
            # result_box.animate.to_edge(UP)
            # FadeOutByLetter(antiderivative)
        self.play(
            FadeOutByLetter(integral_formula),
            FadeOutByLetter(final_integral),
        )
        
        # Show potential energy expressions
        pe_r1 = Tex(r"U_E(r_1) = \frac{Q_1 Q_2}{4\pi\epsilon_0 r_1}", font_size=28, color=BLUE).shift(DOWN * 1.5 +3*RIGHT)
        pe_r2 = Tex(r"U_E(r_2) = \frac{Q_1 Q_2}{4\pi\epsilon_0 r_2}", font_size=28, color=BLUE).next_to(pe_r1, DOWN)
        
        self.play(FadeInByLetter(pe_r1), FadeInByLetter(pe_r2))
        self.wait(3)
        
        # Show work equals potential energy difference
        work_pe_relation = Tex(r"W = U_E(r_1) - U_E(r_2)", font_size=28, color=GREEN).next_to(pe_r2, DOWN, buff=0.2)
        self.play(FadeInByLetter(work_pe_relation))
        self.wait(10)
        
        # 15. Show change in potential energy
        delta_pe = Tex(r"\Delta U_E = U_E(r_2) - U_E(r_1)", font_size=28, color=ORANGE).next_to(work_pe_relation, DOWN)
        self.play(FadeInByLetter(delta_pe))
        self.wait(8)
        
        # Show negative work relationship
        negative_work = Tex(r"\Delta U_E = -W", font_size=32, color=RED).next_to(pe_r2, DOWN, buff=0.5)
        negative_work_box = SurroundingRectangle(negative_work, color=RED, buff=0.2)
        
        self.play(
            FadeInByLetter(negative_work),
            FadeOutByLetter(work_pe_relation),
            FadeOutByLetter(delta_pe),
            DrawBorderThenFill(negative_work_box)
        )
        self.wait(12)
        
        # 16. Key principles
            # FadeOut(result_box),
        self.play(
            FadeOutByLetter(pe_r1),
            FadeOutByLetter(pe_r2),
            negative_work.animate.shift(2*UP),
            negative_work_box.animate.shift(2*UP),
            FadeOutByLetter(final_result),
            UnDrawBorderThenFadeFill(distance_arrow),
            FadeOutByLetter(distance_label),
            FadeOutByLetter(p1_label),
            FadeOutByLetter(p2_label)
        )
        self.wait(2)
        
        principle1 = TexText("Field does work → $U_E$ DECREASES", 
                           font_size=28, color=GREEN).next_to(negative_work_box,DOWN,buff=0.5)
        principle2 = TexText("Work against field → $U_E$ INCREASES", 
                           font_size=28, color=BLUE).next_to(principle1, DOWN, buff=0.2)
        
        self.play(FadeInByLetter(principle1), FadeInByLetter(principle2))
        self.wait(12)
        self.play(FadeOutByLetter(principle1), FadeOutByLetter(principle2),negative_work.animate.shift(4*UP),FadeOut(negative_work_box))
        deltaU_text = Tex(r"\Delta U_E = - Q_2 \int_{r_1}^{r_2}\vec{E} \cdot d\vec{r}", font_size=32, color=GREEN).move_to(negative_work)
        U_text = Tex(r"U_E(r_i) = - Q_2 \int_{\infty}^{r_i}\vec{E} \cdot d\vec{r}", font_size=32, color=GREEN).next_to(deltaU_text,DOWN,buff=0.5)
        U_text_box = SurroundingRectangle(U_text, color=GOLD, buff=0.1)
        self.wait(6)
        self.play(ReplacementTransform(negative_work,deltaU_text))
        self.wait(31)
        self.play(FadeInByLetter(U_text),DrawBorderThenFill(U_text_box))
        self.play(RefocusFlash(U_text))
        self.wait(5)
        
        # Clean up
        self.play(
            UnDrawBorderThenFadeFill(test_charge),
            UnDrawBorderThenFadeFill(test_label),
            UnDrawBorderThenFadeFill(deltaU_text),
            UnDrawBorderThenFadeFill(U_text),
            UnDrawBorderThenFadeFill(U_text_box),
            LaggedStart(*[UnDrawBorderThenFadeFill(line) for line in field_lines], lag_ratio=0.08),
            UnDrawBorderThenFadeFill(source_charge),
            UnDrawBorderThenFadeFill(source_label),
            run_time=2
        )
        self.wait(1)



class ElectricPotential4(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_4_Potential/audio/elec_4_potential_4.mp3')
        
        self.wait(1)
        
        # 1. Start with dipole setup (positive and negative charges)
        pos_charge_pos = np.array([-2, 0, 0])
        neg_charge_pos = np.array([2, 0, 0])
        
        # Create charge objects
        pos_charge = Dot(pos_charge_pos, radius=0.3, fill_color=RED_E)
        neg_charge = Dot(neg_charge_pos, radius=0.3, fill_color=BLUE_E)
        pos_label = Tex(r"+Q_1", font_size=32, color=WHITE).move_to(pos_charge_pos)
        neg_label = Tex(r"-Q_2", font_size=32, color=WHITE).move_to(neg_charge_pos)
        
        # Show charges
        self.play(
            DrawBorderThenFill(pos_charge),
            DrawBorderThenFill(neg_charge),
            FadeInByLetter(pos_label),
            FadeInByLetter(neg_label)
        )
        # self.wait(1)
        
        # 2. Field line calculation functions (reusing from previous scene)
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
        
        # 3. Generate dipole field lines
        charges = [(pos_charge_pos, 1.0), (neg_charge_pos, -1.0)]
        field_lines = VGroup()
        
        # Positive charge - outward lines
        for angle in np.linspace(0, 2*np.pi, 12, endpoint=False):
            start = pos_charge_pos + 0.35 * np.array([np.cos(angle), np.sin(angle), 0])
            line_points = create_field_line_from_point(start, charges)
            if len(line_points) > 3:
                line_with_arrows = create_field_line_mobject(line_points)
                field_lines.add(line_with_arrows)
        
        # Negative charge - incoming lines (trace backward)
        for angle in np.linspace(-np.pi / 3, np.pi / 3, 5):  # Right side only
            start = neg_charge_pos + 0.35 * np.array([np.cos(angle), np.sin(angle), 0])
            
            # Trace backward along the field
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
        # self.wait(2)
        
        # 4. Add test charge
        test_charge_pos = np.array([0, 1.8, 0])
        test_charge = Dot(test_charge_pos, radius=0.25, fill_color=GREEN_E)
        test_label = Tex(r"+Q_3", font_size=28, color=WHITE).move_to(test_charge_pos)
        
        self.play(
            DrawBorderThenFill(test_charge),
            FadeInByLetter(test_label)
        )
        self.wait(2)
        
        # 5. Show potential energy depends on test charge size
        # pe_formula = Tex(r"U_E = \frac{Q_1 Q_2}{4\pi\epsilon_0 r}", font_size=32, color=YELLOW).to_edge(UP)
        pe_formula = Tex(r"U_E = Q_3 \left[ -\int_{\infty}^{r_3}\vec{E}\cdot d \vec{r} \right]", font_size=32, color=YELLOW).to_edge(UP)
        pe_underlay = SurroundingRectangle(pe_formula,color=BLACK, fill_opacity=0.75, fill_color=BLACK,buff=0.1)
        self.play(FadeIn(pe_underlay),FadeInByLetter(pe_formula))
        self.wait(21)
        
        # Highlight Q2 dependence
        # pe_formula[6,7,8,9,10,11,12,13,14,15,16].set_color(RED)
        q2_highlight = SurroundingRectangle(pe_formula[5:18], color=GREEN, buff=0.05)
        potential_text = TexText(r"Electric \\ Potential",font_size=24).next_to(q2_highlight,DOWN,buff=0.1)

        self.play(DrawBorderThenFill(q2_highlight))
        self.wait(1)
        self.play(FadeInByLetter(potential_text))
        # 6. Show different test charge sizes
        # Make test charge larger
        larger_test = Dot(test_charge_pos, radius=0.35, fill_color=GREEN_E)
        larger_label = Tex(r"+2Q_2", font_size=28, color=WHITE).move_to(test_charge_pos)
        
        # self.play(
        #     ReplacementTransform(test_charge, larger_test),
        #     ReplacementTransform(test_label, larger_label)
        # )
        
        # Show doubled potential energy
        pe_formula2 = Tex(r"U_E = \frac{Q_1 (2Q_2)}{4\pi\epsilon_0 r} = 2 \times \frac{Q_1 Q_2}{4\pi\epsilon_0 r}", 
                         font_size=28, color=YELLOW).to_edge(UP)
        # self.play(ReplacementTransform(pe_formula, pe_formula2),FadeOutByLetter(potential_text))
        self.wait(5)
        
        # 7. Introduce electric potential concept
            # FadeOutByLetter(pe_formula2),
            # ReplacementTransform(larger_test, test_charge),
            # ReplacementTransform(larger_label, test_label)
        self.play(
            FadeOut(q2_highlight),
            FadeOutByLetter(potential_text)
        )
        
        # Show generalization concept
        generalize_text = TexText("Generalize independent of test charge size", 
                                font_size=28, color=ORANGE).to_edge(UP)
        # self.play(FadeInByLetter(generalize_text))
        # self.wait(2)
        
        # 8. Define electric potential
        # self.play(FadeOutByLetter(generalize_text))
        potential_def1 = Tex(r"\frac{U_E}{Q_3} = -\int_{\infty}^{r_3}\vec{E}\cdot d \vec{r}", font_size=36, color=GOLD).to_edge(UP)

        potential_def = Tex(r"V = -\int_{\infty}^{r_3}\vec{E}\cdot d \vec{r}", font_size=36, color=GOLD).to_edge(UP)
        potential_box = SurroundingRectangle(potential_def, color=GOLD, buff=0.2)
        self.play(ReplacementTransform(pe_formula,potential_def1))
        self.wait(8)
        self.play(
            ReplacementTransform(potential_def1,potential_def),
            DrawBorderThenFill(potential_box)
        )
        self.wait(2)
        
        # 9. Show substitution
        potential_expanded = Tex(r"V = \frac{1}{Q_2} \cdot Q_3 \int \vec{E} \cdot d\vec{r}", 
                               font_size=32, color=BLUE).next_to(potential_def, DOWN, buff=0.5)
        # self.play(FadeInByLetter(potential_expanded))
        self.wait(2)
        
        # Simplify
        potential_simple = Tex(r"V = \int \vec{E} \cdot d\vec{r}", 
                             font_size=36, color=BLUE).next_to(potential_def, DOWN, buff=0.5)
        potential_simple_box = SurroundingRectangle(potential_simple, color=BLUE, buff=0.2)
        
        # self.play(
        #     ReplacementTransform(potential_expanded, potential_simple),
        #     DrawBorderThenFill(potential_simple_box)
        # )
        # self.wait(2)
        
        # 10. Show units
        units_text = Tex(r"\text{Units: Volts (V) = } \frac{\text{J}}{\text{C}}", 
                        font_size=28, color=WHITE).next_to(potential_def, DOWN, buff=0.5)
        units_underlay = SurroundingRectangle(units_text,color=BLACK, fill_opacity=0.75, fill_color=BLACK,buff=0.1)
        self.play(FadeIn(units_underlay),FadeInByLetter(units_text))
        self.wait(26)
        
        # 11. Show voltage (potential difference)
            # FadeOutByLetter(potential_simple),
            # FadeOut(potential_simple_box),
        self.play(
            FadeOutByLetter(potential_def),
            FadeOut(potential_box),
            FadeOut(pe_underlay),
            FadeOutByLetter(units_text),
            FadeOut(units_underlay)
        )
        
        # Add two points P1 and P2
        p1_pos = np.array([-1, 1.4, 0])
        p2_pos = np.array([1, 1.4, 0])
        
        p1_dot = Dot(p1_pos, radius=0.05, fill_color=PURPLE)
        p2_dot = Dot(p2_pos, radius=0.05, fill_color=PURPLE)
        p1_label = Tex(r"P_1", font_size=24, color=WHITE).next_to(p1_pos, UP, buff=0.2)
        p2_label = Tex(r"P_2", font_size=24, color=WHITE).next_to(p2_pos, DOWN, buff=0.2)
        
        self.play(
            DrawBorderThenFill(p1_dot),
            DrawBorderThenFill(p2_dot),
            FadeInByLetter(p1_label),
            FadeInByLetter(p2_label)
        )
        # self.wait(1)
        
        # Move test charge from P1 to P2
        self.remove(test_charge,test_label)
        self.add(test_charge,test_label)
        self.play(
            test_charge.animate.move_to(p1_pos),
            test_label.animate.move_to(p1_pos)
        )
        # self.wait(1)
        
        # Show voltage definition
        voltage_def = Tex(r"\Delta V = V(P_2) - V(P_1)", font_size=32, color=ORANGE).to_edge(UP)
        voltage_box = SurroundingRectangle(voltage_def, color=ORANGE, buff=0.2)
        voltage_label = TexText(r"Potential difference, \\ or voltage", font_size=24).next_to(voltage_def,DOWN)
        voltage_underlay = SurroundingRectangle(voltage_def,color=BLACK, fill_opacity=0.75, fill_color=BLACK,buff=0.2)
        self.play(
            FadeIn(voltage_underlay),
            FadeInByLetter(voltage_def),
            DrawBorderThenFill(voltage_box)            
        )
        # self.wait(2)
        self.play(FadeInByLetter(voltage_label))
        voltage_def2 = Tex(r"\Delta V = -\left[ \int_{\infty}^{r_2}\vec{E}\cdot d \vec{r} - \int_{\infty}^{r_1}\vec{E}\cdot d \vec{r} \right]", font_size=32, color=ORANGE).to_edge(UP)
        voltage_def3 = Tex(r"\Delta V = - \int_{r_1}^{r_2}\vec{E}\cdot d \vec{r}", font_size=32, color=ORANGE).to_edge(UP)
        self.wait(11)
        self.play(FadeOut(voltage_box),ReplacementTransform(voltage_def,voltage_def2),FadeOutByLetter(voltage_label))

        self.wait(4)
        self.play(ReplacementTransform(voltage_def2,voltage_def3))
        self.wait(5)
        # Show alternative form
        voltage_alt = Tex(r"\Delta V = -\frac{W}{Q_3}", font_size=32, color=GREEN).to_edge(UP)
        voltage_alt_box = SurroundingRectangle(voltage_alt, color=ORANGE, buff=0.2)
        self.play(ReplacementTransform(voltage_def3,voltage_alt),DrawBorderThenFill(voltage_alt_box))
        self.wait(2)
        # self.play(
        #     FadeInByLetter(voltage_alt),
        #     DrawBorderThenFill(voltage_alt_box)
        # )
        
        # === 1. Generate a field line starting from P1 ===
        full_path_points = create_field_line_from_point(p1_pos, charges)

        # === 2. Truncate field line at or just before reaching P2 ===
        # We will find the segment closest to P2 and stop there
        truncated_points = []
        for pt in full_path_points:
            truncated_points.append(pt)
            if np.linalg.norm(pt - p2_pos) < 0.05:  # close enough
                break
        else:
            print("⚠️ Warning: field line never gets close to P2 — using full line")
            # fallback to full line
            truncated_points = full_path_points

        # Optional: force final point to be exactly P2 for precision
        if np.linalg.norm(truncated_points[-1] - p2_pos) > 1e-3:
            truncated_points.append(p2_pos)


        # Create a VMobject for path-following
        if len(truncated_points) >= 2:
            path_curve = VMobject()
            path_curve.set_points_as_corners(truncated_points)
            path_curve.set_stroke(PURPLE, width=3)
            
            # Optionally show the path
            # self.play(ShowCreation(path_curve), run_time=1)

            # === 2. Animate test charge along path ===
            self.play(
                MoveAlongPath(test_charge, path_curve),
                MoveAlongPath(test_label, path_curve),
                run_time=3
            )
            # self.wait(2)

        self.wait(2)
        
        # 13. Final summary visualization
            # FadeOutByLetter(voltage_def),
            # FadeOut(voltage_box),
            # FadeOut(path_arrow),
        self.play(
            FadeOutByLetter(voltage_alt),
            FadeOut(voltage_alt_box),
            FadeOut(voltage_underlay)
        )
        
        # Show key relationships
        # summary1 = Tex(r"V = \frac{U_E}{Q} \text{ (independent of test charge)}", 
        #               font_size=28, color=GOLD).to_edge(UP)
        # summary2 = Tex(r"\Delta V = \text{voltage (potential difference)}", 
        #               font_size=28, color=ORANGE).next_to(summary1, DOWN, buff=0.3)
        # summary3 = Tex(r"V \text{ describes position in electric field}", 
        #               font_size=28, color=BLUE).next_to(summary2, DOWN, buff=0.3)
        
        # self.play(
        #     FadeInByLetter(summary1),
        #     FadeInByLetter(summary2),
        #     FadeInByLetter(summary3)
        # )
        # self.wait(3)
        
        # 14. Clean up
            # FadeOutByLetter(summary1),
            # FadeOutByLetter(summary2),
            # FadeOutByLetter(summary3),
        self.play(
            UnDrawBorderThenFadeFill(test_charge),
            FadeOutByLetter(test_label),
            UnDrawBorderThenFadeFill(p1_dot),
            UnDrawBorderThenFadeFill(p2_dot),
            FadeOutByLetter(p1_label),
            FadeOutByLetter(p2_label),
            LaggedStart(*[UnDrawBorderThenFadeFill(line) for line in field_lines], lag_ratio=0.03),
            UnDrawBorderThenFadeFill(pos_charge),
            UnDrawBorderThenFadeFill(neg_charge),
            FadeOutByLetter(pos_label),
            FadeOutByLetter(neg_label),
            run_time=1
        )
        self.wait(1)




class ElectricPotential5(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_4_Potential/audio/elec_4_potential_5.mp3')
        
        self.wait(1)
        
        # 1. Start with dipole setup (positive and negative charges)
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
        self.wait(1)
        
        # 2. Optimized field line calculation functions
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
        
        def create_field_line_from_point(start_point, charges, step_size=0.05, max_steps=200):
            """Create a field line starting from a given point - optimized"""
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
        
        # 3. Generate dipole field lines (reduced number for speed)
        charges = [(pos_charge_pos, 1.0), (neg_charge_pos, -1.0)]
        field_lines = VGroup()
        
        # Positive charge - outward lines (reduced from 12 to 8)
        for angle in np.linspace(0, 2*np.pi, 8, endpoint=False):
            start = pos_charge_pos + 0.35 * np.array([np.cos(angle), np.sin(angle), 0])
            line_points = create_field_line_from_point(start, charges)
            if len(line_points) > 3:
                line_with_arrows = create_field_line_mobject(line_points)
                field_lines.add(line_with_arrows)
        
        # Negative charge - incoming lines (trace backward)
        for angle in np.linspace(-np.pi / 3, np.pi / 3, 3):  # Reduced from 5 to 3
            start = neg_charge_pos + 0.35 * np.array([np.cos(angle), np.sin(angle), 0])
            
            # Trace backward along the field
            def trace_backward(start_point, charges, step_size=0.05, max_steps=200):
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
        self.wait(7)
        
        # 4. Optimized equipotential lines calculation
        def calculate_potential_at_point(pos, charges):
            """Calculate total potential from multiple charges"""
            total_potential = 0.0
            k_scaled = 0.8  # Same scaling as field
            for charge_pos, charge_val in charges:
                r_vec = pos - charge_pos
                r_mag = np.linalg.norm(r_vec)
                if r_mag < 0.25:  # Avoid singularity
                    continue
                total_potential += k_scaled * charge_val / r_mag
            return total_potential
        
        def create_equipotential_contour(charges, potential_value, resolution=80):
            """Create equipotential contour using optimized grid search"""
            # Create grid
            x_range = np.linspace(-6, 6, resolution)
            y_range = np.linspace(-4, 4, int(resolution * 0.67))
            
            # Calculate potential on grid
            X, Y = np.meshgrid(x_range, y_range)
            Z = np.zeros_like(X)
            
            for i in range(X.shape[0]):
                for j in range(X.shape[1]):
                    pos = np.array([X[i, j], Y[i, j], 0])
                    Z[i, j] = calculate_potential_at_point(pos, charges)
            
            # Find contour points using matplotlib's contour algorithm
            import matplotlib.pyplot as plt
            fig, ax = plt.subplots()
            contours = ax.contour(X, Y, Z, levels=[potential_value])
            plt.close(fig)
            
            contour_points = []
            for collection in contours.collections:
                for path in collection.get_paths():
                    vertices = path.vertices
                    if len(vertices) > 5:  # Only keep substantial contours
                        # Convert to 3D points
                        points_3d = []
                        for v in vertices:
                            pos = np.array([v[0], v[1], 0])
                            too_close = any(np.linalg.norm(pos - charge_pos) < 0.4 for charge_pos, _ in charges)
                            if not too_close:
                                points_3d.append(pos)

                        if len(points_3d) > 10:
                            contour_points.append(points_3d)
            
            return contour_points
        
        # Create equipotential lines at different potential values
        equipotential_lines = VGroup()
        potential_values = [0.6, 0.3, 0.15, -0.15, -0.3, -0.6]
        colors = [RED_E, ORANGE, YELLOW, GREEN, TEAL, PURPLE]
        
        for pot_val, color in zip(potential_values, colors):
            try:
                contour_groups = create_equipotential_contour(charges, pot_val)
                for points in contour_groups:
                    if len(points) > 5:
                        # Create smooth curve through points
                        line = VMobject()
                        line.set_points_as_corners(points + [points[0]])  # Close the loop
                        line.set_stroke(color, width=3, opacity=0.8)
                        equipotential_lines.add(line)
            except:
                # Skip if contour calculation fails
                continue
        
        # Show equipotential lines
        Equipotential_text = TexText(r"Equipotential lines").fix_in_frame().to_edge(UP)
        Equipotential_background = SurroundingRectangle(Equipotential_text, color=BLACK, fill_opacity=0.75, fill_color=BLACK, buff=0.1)
        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in equipotential_lines], lag_ratio=0.1), FadeIn(Equipotential_background), FadeInByLetter(Equipotential_text),
            run_time=2
        )
        self.wait(10)
        
        # 5. Add visual indicator showing perpendicularity
        # Pick a point on field line and show perpendicular equipotential
        if len(field_lines) > 3 and len(field_lines[3]) > 0:
            sample_field_line = field_lines[3][0]  # First component is the line
            if len(sample_field_line.get_points()) > 20:
                points_array = sample_field_line.get_points()
                mid_point = points_array[int(len(points_array) * 0.26)]
                
                # Create small perpendicular indicator
                field_direction = calculate_field_at_point(mid_point, charges)
                if np.linalg.norm(field_direction) > 0:
                    field_normalized = field_direction / np.linalg.norm(field_direction)
                    perp_direction = np.array([-field_normalized[1], field_normalized[0], 0])
                    
                    # Small line segments showing perpendicularity
                    field_segment = Line(
                        mid_point - 0.5 * field_normalized,
                        mid_point + 0.5 * field_normalized,
                        color=BLUE, stroke_width=4
                    )
                    equipot_segment = Line(
                        mid_point - 0.5 * perp_direction,
                        mid_point + 0.5 * perp_direction,
                        color=YELLOW, stroke_width=4
                    )
                    
                    # Right angle indicator
                    corner_size = 0.15
                    corner = VGroup(
                        Line(mid_point + corner_size * field_normalized, 
                             mid_point + corner_size * field_normalized + corner_size * perp_direction),
                        Line(mid_point + corner_size * field_normalized + corner_size * perp_direction,
                             mid_point + corner_size * perp_direction)
                    ).set_stroke(WHITE, width=2)
                    
                    perpendicular_demo = VGroup(equipot_segment, corner)
                    
                    self.play(DrawBorderThenFill(perpendicular_demo))
                    self.wait(4)
                    self.play(UnDrawBorderThenFadeFill(perpendicular_demo))
        
        self.wait(1)
        
        # 6. Transition to 3D view
        # Fade out 2D elements
        self.play(
            *[UnDrawBorderThenFadeFill(line) for line in field_lines],
            *[UnDrawBorderThenFadeFill(line) for line in equipotential_lines],
            UnDrawBorderThenFadeFill(pos_charge),
            UnDrawBorderThenFadeFill(neg_charge),
            UnDrawBorderThenFadeFill(pos_label),
            UnDrawBorderThenFadeFill(neg_label),
            UnDrawBorderThenFadeFill(Equipotential_background),
            FadeOutByLetter(Equipotential_text),
            run_time=1
        )
        
        # 7. Create 3D potential surface with optimizations
        # Set up 3D coordinate system
        axes = ThreeDAxes(
            x_range=[-4, 4, 1],
            y_range=[-2, 2, 1],
            z_range=[-2, 2, 0.5],
        )
        
        # Create 3D charges
        pos_charge_3d = Sphere(radius=0.2, resolution=(32, 32)).set_color(RED_E)
        neg_charge_3d = Sphere(radius=0.2, resolution=(32, 32)).set_color(BLUE_E)
        pos_charge_3d.move_to(axes.coords_to_point(-2, 0, 0))
        neg_charge_3d.move_to(axes.coords_to_point(2, 0, 0))
        
        # Optimized potential function with proper clamping
        def potential_func(x, y):
            pos = np.array([x, y, 0])
            charges_3d = [(np.array([-2, 0, 0]), 1.0), (np.array([2, 0, 0]), -1.0)]
            potential = 0.0
            k_scaled = 0.3  # Further reduced scaling for stability
            
            for charge_pos, charge_val in charges_3d:
                r_vec = pos - charge_pos
                r_mag = np.linalg.norm(r_vec)
                
                # Increased minimum distance to avoid singularities
                if r_mag > 0.3:  
                    potential += k_scaled * charge_val / r_mag
                else:
                    # Smooth clamping near charges
                    if charge_val > 0:
                        potential += 1.0  # Max positive potential
                    else:
                        potential -= 1.0  # Max negative potential
            
            # Smooth clamping to avoid glitches
            return np.sign(potential) * np.log1p(abs(potential))  # Smooth S-curve clamping
        
        # Create potential surface with reduced resolution for speed
        surface = ParametricSurface(
            lambda u, v: axes.coords_to_point(u, v, potential_func(u, v)),
            u_range=[-4, 4],
            v_range=[-2, 2],
            resolution=(400, 400)  # Reduced from (40, 30) for speed
        )
        color_scale = [BLUE,GREEN, YELLOW, ORANGE,RED]

        # Sample the potential function on the surface grid
        u_vals = np.linspace(-4, 4, 400)
        v_vals = np.linspace(-2, 2, 400)
        potential_vals = np.array([
            potential_func(u, v)
            for u in u_vals
            for v in v_vals
        ])

        # Normalize potentials to [0, 1]
        min_pot = np.min(potential_vals)
        max_pot = np.max(potential_vals)
        normalized = (potential_vals - min_pot) / (max_pot - min_pot)

        # Use Manim's color_gradient to map potentials to colors
        gradient = color_gradient(color_scale, 1000)

        interp_colors = np.array([
            color_to_rgba(gradient[int(alpha * (len(gradient) - 1))])
            for alpha in normalized
        ])
        # colors = color_gradient(color_scale, len(potential_vals))
        # colors_array = np.array([color_to_rgba(c) for c in colors])

        # # Interpolate colors using normalized values
        # interp_colors = np.array([
        #     color_to_rgba(interpolate_color(color_scale[0], color_scale[-1], alpha))
        #     for alpha in normalized
        # ])

        # Set the colors directly on the surface
        surface.data["rgba"][:, :] = interp_colors

        
        # Color the surface based on potential with gradient
        # surface.set_color_by_gradient(RED, YELLOW, TEAL, BLUE)
        # surface.set_stroke(width=0.3, opacity=0.2)
        # surface.set_fill(opacity=0.7)
        
        # Set camera angle for 3D view
        self.camera.frame.set_euler_angles(theta=45 * DEGREES, phi=70 * DEGREES)
        self.camera.frame.set_height(6)  # Adjust zoom level
        
        # Add fixed text labels that stay on screen
        title_text = TexText("Electric potential surface", font_size=36).to_edge(UP).fix_in_frame()
        title_text.fix_in_frame()
        description_text = VGroup(
            # TexText("Field lines: Blue curves", font_size=24),
            # TexText("Equipotential lines: Colored contours", font_size=24),
            # TexText("Surface height $\propto$ Electric Potential", font_size=24)
        ).arrange(DOWN, aligned_edge=LEFT).next_to(title_text, DOWN, buff=0.3)
        description_text.fix_in_frame()
        # Show text first
        # self.add(title_text, description_text)

        
        # Show 3D scene
        self.play(
            FadeIn(axes),
            FadeIn(pos_charge_3d),
            FadeIn(neg_charge_3d),
        )
        self.wait(1)
        
        self.play(FadeOut(axes),FadeIn(surface),FadeInByLetter(title_text), run_time=2)
        self.wait(2)

        
        # 8. Add 3D equipotential contours on the surface
        def create_3d_equipotential_lines_marching(charges, potential_values, colors, axes, resolution=100):
            """Create smooth 3D equipotential lines using marching-squares-like approach"""
            lines_3d = VGroup()

            x_vals = np.linspace(-4, 4, resolution)
            y_vals = np.linspace(-2, 2, resolution)

            # Calculate the potential grid
            potential_grid = np.zeros((resolution, resolution))
            for i, x in enumerate(x_vals):
                for j, y in enumerate(y_vals):
                    potential_grid[j, i] = potential_func(x, y)

            dx = x_vals[1] - x_vals[0]
            dy = y_vals[1] - y_vals[0]

            for pot_val, color in zip(potential_values, colors):
                contour_lines = []

                # Loop over grid squares
                for i in range(resolution - 1):
                    for j in range(resolution - 1):
                        # Grid cell corners
                        corners = [
                            (x_vals[i],     y_vals[j],     potential_grid[j, i]),
                            (x_vals[i + 1], y_vals[j],     potential_grid[j, i + 1]),
                            (x_vals[i + 1], y_vals[j + 1], potential_grid[j + 1, i + 1]),
                            (x_vals[i],     y_vals[j + 1], potential_grid[j + 1, i]),
                        ]

                        # Find edges where the potential crosses the target value
                        pts = []
                        for k in range(4):
                            p1 = corners[k]
                            p2 = corners[(k + 1) % 4]
                            if (p1[2] - pot_val) * (p2[2] - pot_val) < 0:  # Sign change → crossing
                                t = (pot_val - p1[2]) / (p2[2] - p1[2])
                                x_interp = p1[0] + t * (p2[0] - p1[0])
                                y_interp = p1[1] + t * (p2[1] - p1[1])
                                pts.append((x_interp, y_interp))

                        if len(pts) == 2:
                            contour_lines.append(pts)

                # Group points into VMobjects
                segments = VGroup()
                for p1, p2 in contour_lines:
                    z1 = potential_func(p1[0], p1[1])
                    z2 = potential_func(p2[0], p2[1])
                    line = Line(
                        axes.coords_to_point(p1[0], p1[1], z1),
                        axes.coords_to_point(p2[0], p2[1], z2),
                        stroke_color=color,
                        stroke_width=3,
                        stroke_opacity=0.9
                    )
                    segments.add(line)

                lines_3d.add(segments)

            return lines_3d

        
        # Create 3D equipotential lines
        # equipot_3d_values = [1.0, 0.5, 0.0, -0.5, -1.0]
        equipot_3d_values = [0.5, 0.375, 0.25,0.125,-0.125, -0.25,-0.375,-0.5]
        equipot_3d_colors = [BLACK,BLACK,BLACK,BLACK,BLACK,BLACK,BLACK,BLACK]
        equipotential_lines_3d = create_3d_equipotential_lines_marching(charges, equipot_3d_values, equipot_3d_colors, axes)


        
        # Show 3D equipotential lines
        if len(equipotential_lines_3d) > 0:
            self.play(
                LaggedStart(*[DrawBorderThenFill(line) for line in equipotential_lines_3d], lag_ratio=0.1),
                run_time=2
            )
        self.wait(14)
        self.play(FadeOutByLetter(title_text))
        
        # 9. Add optimized 3D field lines
        # field_lines_3d = VGroup()
        
        # def create_3d_field_line(start_point_2d, charges_3d, step_size=0.08, max_steps=150):
        #     """Optimized 3D field line creation"""
        #     start_point_3d = np.array([start_point_2d[0], start_point_2d[1], 0.0])
        #     charges_3d_formatted = [(np.array([cp[0], cp[1], 0.0]), q) for cp, q in charges_3d]

        #     points_2d = create_field_line_from_point(start_point_3d, charges_3d_formatted, step_size, max_steps)
        #     points_3d = []
        #     for point_2d in points_2d:
        #         x, y = point_2d[0], point_2d[1]
        #         z = potential_func(x, y)
        #         points_3d.append(axes.coords_to_point(x, y, z))
        #     return points_3d
        
        # # Generate fewer 3D field lines for better performance
        # charges_for_3d = [(np.array([-2, 0, 0]), 1.0), (np.array([2, 0, 0]), -1.0)]
        
        # for angle in np.linspace(0, 2*np.pi, 6, endpoint=False):  # Reduced from 8
        #     start_2d = np.array([-2, 0, 0]) + 0.4 * np.array([np.cos(angle), np.sin(angle), 0])
        #     points_3d = create_3d_field_line(start_2d[:2], charges_for_3d)
        #     if len(points_3d) > 5:
        #         line_3d = VMobject()
        #         line_3d.set_points_as_corners(points_3d)
        #         line_3d.set_stroke(WHITE, width=3, opacity=0.9)
        #         field_lines_3d.add(line_3d)
        
        # # Show 3D field lines
        # self.play(
        #     LaggedStart(*[DrawBorderThenFill(line) for line in field_lines_3d], lag_ratio=0.1),
        #     run_time=2
        # )
        # self.wait(2)
        
        # 10. Test charge animation (simplified)
        # Select a specific equipotential line (e.g., the second one)
        # === Select one smooth equipotential line for the test charge ===
        # Get all segments as (start, end) points
        segments = []
        for segment in equipotential_lines_3d[2]:
            segments.append((segment.get_start(), segment.get_end()))

        # Simple function to order segments into a smooth path
        def order_segments(segments):
            if not segments:
                return []

            path = [segments[0][0], segments[0][1]]
            used = [False] * len(segments)
            used[0] = True

            while len(path) < len(segments) + 1:
                last_point = path[-1]
                found = False
                for i, (start, end) in enumerate(segments):
                    if used[i]:
                        continue
                    if np.linalg.norm(start - last_point) < 1e-2:
                        path.append(end)
                        used[i] = True
                        found = True
                        break
                    elif np.linalg.norm(end - last_point) < 1e-2:
                        path.append(start)
                        used[i] = True
                        found = True
                        break
                if not found:
                    break
            return path

        test_path_points = order_segments(segments)

        if len(test_path_points) > 10:
            test_path = VMobject()
            test_path.set_points_smoothly(test_path_points + [test_path_points[0]])  # close loop
            test_path.set_stroke(GOLD, width=4, opacity=0.0)

            test_charge = Sphere(radius=0.15, resolution=(30, 30)).set_color(GREEN)
            test_charge.move_to(test_path_points[0])

            self.play(FadeIn(test_charge))

            self.play(
                self.camera.frame.animate.set_euler_angles(theta=0, phi=0).set_height(5),
                run_time=2
            )

            no_work_text = TexText("$W=0$", font_size=36, color=WHITE).to_edge(UP).shift(DOWN).fix_in_frame()
            no_work_bg = SurroundingRectangle(no_work_text, color=BLACK, fill_opacity=0.7, buff=0.2).fix_in_frame()
            self.wait(1)
            self.play(FadeIn(no_work_bg), FadeIn(no_work_text))
            # self.wait(1)

            self.play(
                MoveAlongPath(test_charge, test_path),
                run_time=3,
                rate_func=linear
            )
            self.wait(5)
            self.play(FadeOut(no_work_bg), FadeOutByLetter(no_work_text),FadeOut(test_charge))

        self.play(FadeOut(surface),LaggedStart(*[FadeOut(line) for line in equipotential_lines_3d], lag_ratio=0.1))
        self.play(FadeOut(pos_charge_3d),FadeOut(neg_charge_3d))
        # Final camera rotation and scene cleanup
        # self.play(
        #     self.camera.frame.animate.increment_theta(2 * PI),
        #     run_time=4,
        #     rate_func=linear
        # )

        self.wait(1)



class ElectricPotential6(InteractiveScene):
    def construct(self):

        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_4_Potential/audio/elec_4_potential_6.mp3')

        # Initial pause
        # self.wait(1)
        
        # 1. Show the three key expressions we've established
        title = TexText("So far:", font_size=36).to_edge(UP)
        self.play(FadeInByLetter(title))
        self.wait(1)
        
        # Expression 1: Force to electric field
        expr1 = Tex(r"\vec{F} = Q\vec{E}", font_size=32).shift(UP * 1.5)
        expr1_label = TexText("Force to Electric Field", font_size=24).next_to(expr1, DOWN, buff=0.2)
        
        self.play(FadeInByLetter(expr1))
        # self.play(Write(expr1_label))
        self.wait(3)
        
        # Expression 2: Field/Force to potential energy
        expr2 = Tex(r"U(\vec{r}_i) = -Q\int_{\infty}^{r_i} \vec{E} \cdot d\vec{r}", font_size=32).next_to(expr1, DOWN, buff=1)
        expr2_label = Text("Field to Potential Energy", font_size=24).next_to(expr2, DOWN, buff=0.2)
        
        self.play(FadeInByLetter(expr2))
        # self.play(Write(expr2_label))
        self.wait(3)
        
        # Expression 3: Potential energy to potential
        expr3 = Tex(r"V = \frac{U}{Q}", font_size=32).next_to(expr2, DOWN, buff=1)
        expr3_label = Text("Potential Energy to Potential", font_size=24).next_to(expr3, DOWN, buff=0.2)
        
        self.play(FadeInByLetter(expr3))
        # self.play(Write(expr3_label))
        self.wait(8)
        
        # Clear the screen
        self.play(
            FadeOutByLetter(title), FadeOutByLetter(expr1), FadeOutByLetter(expr2), FadeOutByLetter(expr3)
        )
        self.wait(1)
        
        # 2. Now derive the potential to field relationship
        derive_title = TexText("Deriving: Potential to Electric Field", font_size=36).to_edge(UP)
        # self.play(Write(derive_title))
        self.wait(1)
        
        # Start with work done by field
        work_eq = Tex(r"W = Q \int_{r_1}^{r_2} \vec{E} \cdot d\vec{r}", font_size=28).shift(UP * 2)
        work_label = TexText("Work done by field", font_size=20).next_to(work_eq, RIGHT, buff=0.5)
        
        self.play(FadeInByLetter(work_eq))
        # self.play(Write(work_label))
        self.wait(4)
        
        # Change in potential energy is minus this
        delta_u_eq = Tex(r"\Delta U = -W = -Q \int_{r_1}^{r_2} \vec{E} \cdot d\vec{r}", font_size=28).next_to(work_eq, DOWN, buff=0.8)
        delta_u_label = TexText("Change in potential energy", font_size=20).next_to(delta_u_eq, RIGHT, buff=0.3)
        
        self.play(FadeInByLetter(delta_u_eq))
        # self.play(Write(delta_u_label))
        self.wait(4)
        
        # Potential difference is delta U divided by Q
        delta_v_eq = Tex(r"\Delta V = \frac{\Delta U}{Q} = -\int_{r_1}^{r_2} \vec{E} \cdot d\vec{r}", font_size=28).next_to(delta_u_eq, DOWN, buff=0.8)
        delta_v_label = TexText("Potential difference", font_size=20).next_to(delta_v_eq, RIGHT, buff=0.3)
        delta_v_eq2 = Tex(r"\Delta V = -\int_{r_1}^{r_2} \vec{E} \cdot d\vec{r}", font_size=28).next_to(delta_u_eq, DOWN, buff=0.8)

        self.play(FadeInByLetter(delta_v_eq))
        # self.play(Write(delta_v_label))
        self.wait(7)
        self.play(FadeOutByLetter(work_eq),FadeOutByLetter(delta_u_eq),ReplacementTransform(delta_v_eq,delta_v_eq2))
        self.play(delta_v_eq2.animate.shift(3*UP))
        # Clear labels for cleaner look
        # self.play(FadeOut(VGroup(work_label, delta_u_label, delta_v_label)))
        self.wait(1)
        
        # 3. Introduce gradient concept
        grad_text = Text("Advanced Mathematics: Vector Calculus", font_size=28, color=YELLOW).next_to(delta_v_eq, DOWN, buff=1)
        # self.play(Write(grad_text))
        self.wait(6)
        
        # Show gradient operation
        grad_eq = Tex(r"\vec{E} = -\nabla V", font_size=36, color=GREEN).next_to(delta_v_eq2, DOWN, buff=0.8)
        grad_box = SurroundingRectangle(grad_eq, color=GREEN, buff=0.3)
        
        self.play(FadeInByLetter(grad_eq))
        self.play(DrawBorderThenFill(grad_box))
        self.wait(1)
        
        # 4. Explain nabla symbol
        nabla_explanation = TexText(r"$\nabla$ (nabla) is the gradient operator", font_size=24).next_to(grad_box, DOWN, buff=0.5)
        self.play(FadeInByLetter(nabla_explanation))
        self.wait(6)
        
        # Show nabla components
        nabla_components = Tex(r"\nabla = \left[ \frac{\partial}{\partial x} , \frac{\partial}{\partial y} , \frac{\partial}{\partial z} \right]", font_size=24).next_to(nabla_explanation, DOWN, buff=0.5)
        self.play(FadeInByLetter(nabla_components))
        self.wait(10)
        
        # Expand the gradient
        expanded_grad = Tex(r"\vec{E} = - \left[ \frac{\partial V}{\partial x} , \frac{\partial V}{\partial y} , \frac{\partial V}{\partial z} \right]", font_size=24).next_to(nabla_components, DOWN, buff=0.5)
        self.play(FadeInByLetter(expanded_grad))
        self.wait(7)
        
        # Clear everything for 1D visualization
        self.play(
            FadeOutByLetter(delta_v_eq2),FadeOutByLetter(nabla_explanation),FadeOutByLetter(nabla_components), FadeOutByLetter(expanded_grad)
        )
        # self.wait(1)
        
        # Keep the main relationship visible
        main_eq = Tex(r"\vec{E} = -\nabla V", font_size=32, color=GREEN).to_edge(UP)
        main_box = SurroundingRectangle(main_eq, color=GREEN, buff=0.2)
        self.play(
            Transform(grad_eq, main_eq),
            Transform(grad_box, main_box)
        )
        # self.wait(1)
        
        # 5. Simplify to 1D case
        one_d_title = TexText("In 1 dimension:", font_size=28).next_to(main_box, DOWN, buff=0.5)
        self.play(FadeInByLetter(one_d_title))
        # self.wait(1)
        
        one_d_eq = Tex(r"E = -\frac{dV}{dx}", font_size=32, color=BLUE).next_to(one_d_title, DOWN, buff=0.5)
        one_d_box = SurroundingRectangle(one_d_eq, color=BLUE, buff=0.2)
        
        self.play(FadeInByLetter(one_d_eq))
        self.play(DrawBorderThenFill(one_d_box))
        self.wait(1)
        
        # Add interpretation
        interpretation = TexText("Electric field points downhill in potential", font_size=24, color=ORANGE).next_to(one_d_box, DOWN, buff=0.5)
        # self.play(Write(interpretation))
        # self.wait(2)
        
        # 6. Create 2D visualization
        # Clear text but keep equations
            # FadeOut(interpretation),
        self.play(
            one_d_title.animate.shift(UP * 0.35),
            one_d_eq.animate.shift(UP * 0.5),
            one_d_box.animate.shift(UP * 0.5)
        )
        # self.wait(1)
        
        # Create axes for potential plot
        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[-3, 1, 1],
            # x_length=8,
            # y_length=4,
            # axis_config={"color": GREY, "stroke_width": 2},
            # tips=True
        ).shift(DOWN * 1.5)
        
        # Labels
        x_label = Tex("x", font_size=24).next_to(axes.get_x_axis().get_end(), RIGHT)
        y_label = Tex("V(x)", font_size=24).next_to(axes.get_y_axis().get_end(), UP)
        
        self.play(DrawBorderThenFill(axes),FadeInByLetter(x_label), FadeInByLetter(y_label))
        # self.wait(1)
        
        # Add negative point charge at origin
        charge_sphere = Sphere(radius=0.1,resolution=[30,30], color=BLUE_E).move_to(axes.coords_to_point(0, 0, 0))
        charge_label = Tex("-Q", font_size=20, color=WHITE).next_to(charge_sphere, DOWN, buff=0.1)
        
        self.play(FadeIn(charge_sphere))
        self.play(FadeInByLetter(charge_label))
        self.wait(1)
        
        # 7. Define and plot potential function for negative point charge
        k = 1.0  # Proportionality constant (we'll hide the actual value)
        
        def potential_func(x):
            """Potential function for negative point charge: V = -k|Q|/|r|"""
            # Avoid division by zero, use small offset
            r = abs(x) if abs(x) > 0.1 else 0.1
            return -k / r
        
        def electric_field_func(x):
            """Electric field: E = -dV/dx for negative point charge"""
            # E = -k|Q| * sign(x) / x^2 for negative charge
            if abs(x) < 0.1:
                return 0  # Field is zero at the charge location
            return -k * np.sign(x) / (x**2)
        
        # Plot potential curve (split into left and right parts to avoid singularity)
        potential_curve_left = axes.get_graph(
            potential_func, 
            x_range=[-3.5, -0.2], 
            color=GREEN, 
            stroke_width=3
        )
        potential_curve_right = axes.get_graph(
            potential_func, 
            x_range=[0.2, 3.5], 
            color=GREEN, 
            stroke_width=3
        )
        
        self.play(DrawBorderThenFill(potential_curve_left), run_time=1)
        self.play(DrawBorderThenFill(potential_curve_right), run_time=1)
        self.wait(1)
        
        # 8. Create interactive point with tangent line
        x_tracker = ValueTracker(-2)
        
        # Point on curve
        curve_dot = always_redraw(lambda:
            Dot(axes.coords_to_point(x_tracker.get_value(), potential_func(x_tracker.get_value())),
                radius=0.08, color=YELLOW)
        )
        initial_curve_dot = Dot(axes.coords_to_point(x_tracker.get_value(), potential_func(x_tracker.get_value())),radius=0.08, color=YELLOW)
        
        # Tangent line
        def get_tangent_line():
            x_val = x_tracker.get_value()
            if abs(x_val) < 0.1:
                x_val = 0.1 if x_val >= 0 else -0.1
            
            # Calculate derivative (slope): dV/dx = k|Q|/x^2 * sign(x)
            slope = k / (x_val**2) * np.sign(x_val)
            
            # Create tangent line
            delta_x = 0.8
            x1, x2 = x_val - delta_x, x_val + delta_x
            y1 = potential_func(x_val) + slope * (x1 - x_val)
            y2 = potential_func(x_val) + slope * (x2 - x_val)
            
            return Line(
                axes.coords_to_point(x1, y1),
                axes.coords_to_point(x2, y2),
                color=RED,
                stroke_width=3
            )
        
        tangent_line = always_redraw(get_tangent_line)
        initial_tangent_line = get_tangent_line()
        self.wait(1)
        self.play(DrawBorderThenFill(initial_curve_dot))
        self.play(DrawBorderThenFill(initial_tangent_line))
        self.remove(initial_tangent_line,initial_curve_dot)
        self.add(tangent_line,curve_dot)
        self.wait(1)
        
        # 9. Show slope measurement
        def get_slope_triangle():
            x_val = x_tracker.get_value()
            if abs(x_val) < 0.1:
                x_val = 0.1 if x_val >= 0 else -0.1
            
            slope = k / (x_val**2) * np.sign(x_val)
            
            # Triangle showing rise over run
            base_point = axes.coords_to_point(x_val, potential_func(x_val))
            run_distance = 0.3 * np.sign(x_val)  # Run in same direction as x
            run_point = axes.coords_to_point(x_val + run_distance, potential_func(x_val))
            rise_point = axes.coords_to_point(x_val + run_distance, potential_func(x_val) + slope * run_distance)
            
            triangle = Polygon(base_point, run_point, rise_point,
                             fill_color=GREEN, fill_opacity=0.3,
                             stroke_color=GREEN, stroke_width=2)
            
            # Labels
            run_label = Tex("dx", font_size=16, color=GREEN).next_to(
                Line(base_point, run_point).get_center(), DOWN, buff=0.1)
            dV_dir = RIGHT if slope > 0 else LEFT
            rise_label = Tex("dV", font_size=16, color=GREEN).next_to(
                Line(run_point, rise_point).get_center(), dV_dir, buff=0.1
            )
            
            return VGroup(triangle, run_label, rise_label)
        
        slope_indicator = always_redraw(get_slope_triangle)
        initial_slope_indicator = get_slope_triangle()
        
        self.play(DrawBorderThenFill(initial_slope_indicator))
        self.remove(initial_slope_indicator)
        self.add(slope_indicator)
        self.wait(1)
        
        # 10. Show gradient value and field value
        def get_gradient_text():
            x_val = x_tracker.get_value()
            if abs(x_val) < 0.1:
                x_val = 0.1 if x_val >= 0 else -0.1
            
            gradient = k / (x_val**2) * np.sign(x_val)
            field = -gradient
            
            grad_text = Tex(f"\\frac{{dV}}{{dx}} = {gradient:.2f}", font_size=20, color=RED).to_edge(LEFT).shift(DOWN * 2)
            field_text = Tex(f"\\vec{{E}} = {field:.2f} \\hat{{x}}", font_size=20, color=ORANGE).next_to(grad_text, DOWN, buff=0.2)
            
            return VGroup(grad_text, field_text)
        
        gradient_display = always_redraw(get_gradient_text)
        initial_gradient_display = get_gradient_text()
        
        self.play(DrawBorderThenFill(initial_gradient_display))
        self.remove(initial_gradient_display)
        self.add(gradient_display)
        self.wait(2)
        
        # 11. Animate the point moving to show relationship
        positions = [-2, -1, -0.5, 0.5, 1, 2]
        
        for pos in positions[1:]:
            self.play(x_tracker.animate.set_value(pos), run_time=1)
            self.wait(0.5)
        
        # 12. Add field direction arrows
        arrow_positions = [-3, -2.5, -2, -1.5, -1, 1, 1.5, 2, 2.5, 3]
        field_arrows = VGroup()
        
        for x_pos in arrow_positions:
            if abs(x_pos) < 0.2:  # Skip positions too close to the charge
                continue
                
            field_val = electric_field_func(x_pos)
            arrow_start = axes.coords_to_point(x_pos, -2.8)
            
            # Arrow direction and length based on field strength
            arrow_length = min(abs(field_val) * 0.3 + 0.1, 0.4)  # Cap the length
            if field_val > 0:
                arrow_end = arrow_start + RIGHT * arrow_length
            else:
                arrow_end = arrow_start + LEFT * arrow_length
            
            arrow = Arrow(arrow_start, arrow_end, color=ORANGE, stroke_width=2, buff=0)
            field_arrows.add(arrow)
        
        field_label = TexText("Field direction:", font_size=20, color=ORANGE).to_edge(DOWN).shift(4*LEFT+0.15*UP) #.next_to(axes.get_x_axis(), DOWN, buff=0.8)
        
        self.play(
            LaggedStart(*[GrowArrow(arrow) for arrow in field_arrows], lag_ratio=0.1),
            Write(field_label),
            run_time=2
        )
        self.wait(2)
        
        # 13. Final emphasis on "downhill" concept
        downhill_text = TexText("Field always points downhill", font_size=24, color=YELLOW).to_edge(RIGHT).shift(DOWN * 2)
        self.play(FadeInByLetter(downhill_text))
        self.wait(1)
        
        # 14. One final sweep to show the relationship
        self.play(x_tracker.animate.set_value(-2), run_time=2)
        # self.play(x_tracker.animate.set_value(2.5), run_time=3, rate_func=smooth)
        self.wait(1)
        
        # 15. Fade out demonstration, keep key equations
        self.remove(gradient_display,slope_indicator,tangent_line,curve_dot)
        self.add(initial_gradient_display,initial_slope_indicator,initial_tangent_line,initial_curve_dot)
        self.play(
            UnDrawBorderThenFadeFill(axes), FadeOutByLetter(x_label), FadeOutByLetter(y_label), UnDrawBorderThenFadeFill(potential_curve_left), UnDrawBorderThenFadeFill(potential_curve_right), 
                UnDrawBorderThenFadeFill(initial_curve_dot), UnDrawBorderThenFadeFill(initial_tangent_line), UnDrawBorderThenFadeFill(initial_slope_indicator), UnDrawBorderThenFadeFill(initial_gradient_display), 
                UnDrawBorderThenFadeFill(field_arrows), FadeOutByLetter(field_label), FadeOutByLetter(downhill_text), FadeOut(charge_sphere), FadeOutByLetter(charge_label),
            run_time=1
        )
        # self.wait(1)
        
        # Final emphasis on the key relationships
        final_text = TexText("Key Relationship:", font_size=28).next_to(one_d_box, DOWN, buff=0.5)
        final_interpretation = TexText("Electric field = negative gradient of potential", font_size=24, color=ORANGE).next_to(final_text, DOWN, buff=0.3)
        
        # self.play(Write(final_text))
        # self.play(Write(final_interpretation))
        # self.wait(3)
        
        # Final fade out
        self.play(
            FadeOutByLetter(grad_eq), UnDrawBorderThenFadeFill(grad_box), FadeOutByLetter(one_d_eq), UnDrawBorderThenFadeFill(one_d_box), FadeOutByLetter(one_d_title),
            run_time=1
        )
        
        self.wait(1)


class ElectricPotential7(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_4_Potential/audio/elec_4_potential_7.mp3')
        
        summarytext = TexText(r"Summary", font_size=52).shift(3*UP)
        summary_lines = VGroup(
            TexText(r"1. Electric potential energy $U$: energy due to a charges position in an electric field: $U(\vec{r}_i) = -Q\int_{\infty}^{r_i} \vec{E} \cdot d\vec{r}$", font_size=32),
            TexText(r"2. Work done $W$ by electric field: minus the change in potential energy, $-\Delta U$", font_size=32),
            TexText(r"3. Potential $V$: potential energy per unit charge, $\frac{U}{Q}$", font_size=32),
            TexText(r"4. Voltage, potential difference $\Delta V$: difference in potential between two points, $-\int_{r_1}^{r_2} \vec{E} \cdot d\vec{r}$", font_size=32),
            TexText(r"5. Equipotential lines indicate equal potential, and are perpendicular to field lines", font_size=32),
            TexText(r"6. The electric field is negative gradient of potential: $\vec{E} = -\nabla V$", font_size=32),
        )

        
        # Position summary lines
        summary_lines[0].next_to(summarytext, DOWN, buff=0.8).shift(1*LEFT)
        for i in range(1, len(summary_lines)):
            summary_lines[i].next_to(summary_lines[i-1], DOWN, buff=0.3)
            summary_lines[i].align_to(summary_lines[0], LEFT)
        


        # Animate summary
        self.play(FadeInByLetter(summarytext))
        self.wait(2)
        
        # Animate each summary point with appropriate timing
        self.play(FadeInByLetter(summary_lines[0]))
        self.wait(23)
        
        self.play(FadeInByLetter(summary_lines[1]))
        self.wait(10)
        
        self.play(FadeInByLetter(summary_lines[2]))
        self.wait(4)
        
        self.play(FadeInByLetter(summary_lines[3]))
        self.wait(7)
        
        self.play(FadeInByLetter(summary_lines[4]))
        self.wait(9)
        
        self.play(FadeInByLetter(summary_lines[5]))
        self.wait(9)
        
        # Next lecture teaser
        Nexttimetext2 = TexText(r"Capacitors", font_size=52).to_edge(BOTTOM).shift(DOWN*1.75)
        Nexttimetext1 = TexText(r"Next Lecture:", font_size=32).next_to(Nexttimetext2, UP, aligned_edge=LEFT)
        
        self.play(FadeInByLetter(Nexttimetext1))
        self.wait(0.5)
        self.play(FadeInByLetter(Nexttimetext2))
        self.wait(45)
        
        self.play(
            UnDrawBorderThenFadeFill(summarytext),
            UnDrawBorderThenFadeFill(summary_lines[0]),
            UnDrawBorderThenFadeFill(summary_lines[1]),
            UnDrawBorderThenFadeFill(summary_lines[2]),
            UnDrawBorderThenFadeFill(summary_lines[3]),
            UnDrawBorderThenFadeFill(summary_lines[4]),
            UnDrawBorderThenFadeFill(summary_lines[5]),
            UnDrawBorderThenFadeFill(Nexttimetext1),
            UnDrawBorderThenFadeFill(Nexttimetext2)
        )
        self.wait(1)


