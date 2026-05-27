from manimlib import *
from gtts import gTTS
from contextlib import contextmanager
from pydub import AudioSegment
import numpy as np
from scipy.integrate import odeint

class IntroScene(InteractiveScene):
    def construct(self):
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 04 s.mp3')


        best_view_text_1 = TexText("Tips for focus:",font_size=72).shift(UP*3.4).set_color(GREY_B)
        # best_view_text_2 = TexText("experience",font_size=72).next_to(best_view_text_1,DOWN).set_color(GREY_B)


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

        # FullScreen
        fs1 = Rectangle(width=1.2,height=1.2,stroke_color=GREY_C, stroke_width=8,fill_opacity=1.0)
        fs2 = Rectangle(width=2.88,height=1.62,stroke_color=GREY_C, stroke_width=12).shift(UP*0.5+RIGHT*1)
        fs3 = Arrow(start = (0,0,0),end = (1.5,0.375,0),stroke_color = GREY_C,stroke_width=12).shift(0.7*RIGHT+0.5*UP)
        fs = VGroup(fs1,fs2,fs3).shift(0.7*LEFT+0.4*DOWN)
        FullScreen_text = TexText(r"View in full screen",font_size=48,color=GREY_C).next_to(fs,DOWN).set_color(GREY_C).shift(0.7*DOWN)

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
        
        self.play(FadeIn(best_view_text_1),FadeIn(phone_1),FadeIn(phone_2),FadeIn(phone_3),FadeIn(phone_text),FadeIn(phone_text_2),FadeIn(fs),FadeIn(FullScreen_text),FadeIn(notes_1),FadeIn(notes_2),FadeIn(notes_text_1),FadeIn(notes_text_2),run_time=1)  # ⏱️ t = 0:00.00
        # self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 04 s.mp3')        
        # self.play(FadeInByLetter(timestamp_text))
        # self.wait(1)

        decipher_text_1 = TexText(r"DECIPHER PHYSICS",font_size=40,color=WHITE).to_edge(DOWN,buff=0.3).set_color(WHITE)
        decipher_text_2 = TexText(r"Weekly physics lectures",font_size=32,color=GREY_C).to_edge(DOWN,buff=0.3).set_color(GREY_C)
        # self.play(FadeInByLetter(decipher_text_1),FadeInByLetter(decipher_text_2))
        self.wait(1.5)  # ⏱️ t = 0:01.00
        self.play(FadeOut(best_view_text_1),FadeOut(phone_1),FadeOut(phone_2),FadeOut(phone_3),FadeOut(phone_text),FadeOut(phone_text_2),FadeOut(fs),FadeOut(FullScreen_text),FadeOut(notes_1),FadeOut(notes_2),FadeOut(notes_text_1),FadeOut(notes_text_2))  # ⏱️ t = 0:02.50
        # self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')        
        # self.wait(1)


        # Set black background
        self.camera.background_color = "#111111"
        
        # Method 1: Switch to orthographic projection (most similar to matplotlib)
        # Uncomment the next line to use orthographic projection
        # self.camera.frame.use_orthographic_projection()
        
        # Method 2: Reduce perspective effect by moving camera far away
        # This keeps perspective but minimizes the effect
        self.camera.frame.set_focal_distance(100)  # Much larger than default (~20)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 04 s.mp3')

        # Zoom out the camera to make Lorenz attractor appear smaller
        self.camera.frame.set_width(20)  # Default is ~14, increase to zoom out
        self.camera.frame.set_height(15)  # Maintain proportional height
        
        # Define the initial system state (aka x, y, z positions in space)
        initial_state = [-10, -10, 35]
        
        # Define the system parameters sigma, rho, and beta
        sigma = 10.
        rho = 28.
        beta = 8./3.
        
        # Define the time points to solve for, evenly spaced between the start and end times
        start_time = 1
        end_time = 120
        interval = 100  # Increased interval to get more points
        time_points = np.linspace(start_time, end_time, int(end_time * interval))
        
        # Define the Lorenz system
        def lorenz_system(current_state, t):
            x, y, z = current_state
            dx_dt = sigma * (y - x)
            dy_dt = x * (rho - z) - y
            dz_dt = x * y - beta * z
            return [dx_dt, dy_dt, dz_dt]
        
        # Return a list in iteratively larger chunks
        def get_chunks(full_list, size):
            size = max(1, size)
            chunks = [full_list[0:i] for i in range(1, len(full_list) + 1, size)]
            return chunks
        
        # Generate the frames for the animation
        chunks = get_chunks(time_points, size=150)  # Increased chunk size for more rapid iteration
        points = [odeint(lorenz_system, initial_state, chunk) for chunk in chunks]
        
        # Convert points to ManimGL format and scale appropriately
        def convert_to_manim_coords(xyz_array):
            # Scale down the coordinates to fit better in Manim's coordinate system
            # Original ranges: x,y in [-30,30], z in [0,50]
            # Manim typically uses coordinates in range [-8,8]
            scaled_points = []
            for point in xyz_array:
                x = point[0] * 0.25  # Scale x from [-30,30] to [-7.5,7.5]
                y = point[1] * 0.25  # Scale y from [-30,30] to [-7.5,7.5]
                z = point[2] * 0.15 - 3.75  # Scale z from [0,50] to [-3.75,3.75]
                scaled_points.append([x, y, z])
            return np.array(scaled_points)
        
        # Create initial empty path
        current_path = VMobject()
        current_path.set_stroke(color=YELLOW_C, width=1.5, opacity=1.0)
        self.add(current_path)
        
        # Calculate total animation duration and frame distribution
        total_duration = 1.0  # Total duration in seconds
        n_frames = len(points)
        
        # Camera animation function
        def get_camera_angles(frame_idx):
            progress = frame_idx / n_frames
            
            if progress < 0.25:  # First 25% of frames
                # From below to midway
                phi = -75  # Convert elev to phi (90° - elev)
                theta = -15   # Convert azim to theta (-azim)
                gamma = 165 + (progress / 0.25) * 15
            elif progress < 0.50:  # Next 25% of frames
                # Upper right side, pan to right
                local_progress = (progress - 0.25) / 0.25
                phi = -75  # elev = 15
                theta = -15 + local_progress * 15  # azim from 60 to 90
                gamma = 180
            elif progress < 0.75:  # Next 25% of frames
                # From upper right side to xz plane
                local_progress = (progress - 0.50) / 0.25
                phi = -75 - local_progress * 15  # elev from 15 to 0
                theta = 0  # azim = 90
                gamma = 180
            else:  # Last 25% of frames
                # Stay in xz plane
                phi = -90  # elev = 0
                theta = 0  # azim = 90
                gamma = 180
            
            return phi, theta, gamma
        
        # Animation loop
        frame_duration = total_duration / n_frames
        text_animated = False  # Flag to track if text has been animated
        
        # Prepare text for animation (but don't show it yet)
        title_text = TexText("DECIPHER PHYSICS", font_size=60, color=WHITE).fix_in_frame().shift(2.5*DOWN)
        subtitle_text = TexText("ANIMATED PHYSICS LECTURES", 
                           font_size=32, color=GREY_A).fix_in_frame().next_to(title_text, DOWN, buff=0.3)

        # Position text at the top of the screen
        # title_text.to_edge(UP, buff=1)
        
        for i, point_set in enumerate(points):
            # Convert coordinates
            manim_points = convert_to_manim_coords(point_set)
            
            # Create path from points
            if len(manim_points) > 1:
                # Create a smooth curve through the points
                new_path = VMobject()
                new_path.set_points_smoothly(manim_points)
                new_path.set_stroke(color=YELLOW_E, width=1.5, opacity=1.0)
                
                # Update the path
                self.remove(current_path)
                current_path = new_path
                self.add(current_path)
            
            # Update camera position
            phi, theta, gamma = get_camera_angles(i)
            self.camera.frame.reorient(theta, phi, gamma)
            
            # Animate in text after 75% of the animation
            # if i >= int(n_frames * 0.75) and not text_animated:

            #     text_animated = True
            
            # Wait for the frame duration
            self.wait(frame_duration)
        
        # Hold the final frame for a moment
        self.play(FadeInByLetter(title_text),FadeInByLetter(subtitle_text))  # ⏱️ t = 0:03.50
        self.wait(1)  # ⏱️ t = 0:04.50
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')
        self.play(FadeOut(title_text),FadeOut(subtitle_text),FadeOut(new_path),run_time=1)  # ⏱️ t = 0:05.50



class EField1(InteractiveScene):
    def construct(self):

        # Add audio file (adjust path as needed)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_3_Electric_Fields/audio_revamp/EField1.mp3')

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
        wire1_line = Line(start=[-1, -2, 0], end=[-1, 2, 0], stroke_width=8, color=MAROON_D)
        wire2_line = Line(start=[2, -2, 0], end=[2, 2, 0], stroke_width=8, color=BLUE_E)
        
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

        # Create test point charge (positioned to not overlap with wires)
        test_charge_pos = np.array([0.5, -1, 0])
        test_charge = Dot(test_charge_pos, radius=0.15, fill_color=MAROON_D)
        test_charge_label = TexText(r"$+q$", font_size=20, color=WHITE).move_to(test_charge_pos)
        
        # Field arrow pointing away from positive wire (wire1 at x=-1) and toward negative wire (wire2 at x=2)
        # Net field direction should be rightward (toward negative wire)
        field_arrow_wire = Arrow(test_charge_pos, test_charge_pos + np.array([0.8, 0, 0]), 
                                fill_color=WHITE, buff=0.0)
        field_question_wire = TexText(r"?", font_size=24, color=WHITE).next_to(field_arrow_wire, UP,buff=0.1)

        # Transform point charges to wires
        self.play(
            ReplacementTransform(q1_dot, wire1_line),
            ReplacementTransform(q2_dot, wire2_line),
            ReplacementTransform(q1_label, wire1_charges),
            ReplacementTransform(q2_label, wire2_charges),
            run_time=2
        )

        # Add test charge, field arrow, and question mark
        self.play(
            DrawBorderThenFill(test_charge),
            FadeInByLetter(test_charge_label),
            GrowArrow(field_arrow_wire),
            FadeInByLetter(field_question_wire)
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
                    fill_color=WHITE, stroke_width=2, buff=0.0,
                    # max_stroke_width_to_length_ratio=15,
                    # max_tip_length_to_length_ratio=0.5
                )
                complex_arrows.add(arrow)

        # self.play(LaggedStart(*[GrowArrow(arrow) for arrow in complex_arrows], lag_ratio=0.1))
        questionmark1 = TexText(r"?",font_size=48).next_to(wire1_line,RIGHT,buff=0.1).shift(1.1*RIGHT).set_color(WHITE)
        # self.play(FadeInByLetter(questionmark1))

        # self.play(FadeOutByLetter(questionmark1))
        # self.remove(questionmark1)
        self.wait(2)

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
        large_sphere1 = Circle(radius=1.2, fill_color=MAROON_D, fill_opacity=0.3, stroke_color=MAROON_D, stroke_width=3)
        large_sphere2 = Circle(radius=1.0, fill_color=BLUE_E, fill_opacity=0.3, stroke_color=BLUE_E, stroke_width=3)
        
        large_sphere1.move_to([-1.5, 0, 0])
        large_sphere2.move_to([1.8, 0, 0])

        # Add charge labels
        sphere1_label = TexText(r"$+Q_1$", font_size=36, color=WHITE).move_to(large_sphere1.get_center())
        sphere2_label = TexText(r"$-Q_2$", font_size=36, color=WHITE).move_to(large_sphere2.get_center())

        # Update field arrow direction for spheres (similar direction but adjusted)
        field_arrow_sphere = Arrow(test_charge_pos, test_charge_pos + np.array([0.6, 0.2, 0]), 
                                  fill_color=WHITE, buff=0.0)
        field_question_sphere = TexText(r"?", font_size=24, color=WHITE).next_to(field_arrow_sphere, UP,buff=0.1)

        # spheres = VGroup(large_sphere1, large_sphere2, sphere1_label, sphere2_label)
        
        self.play(
            ReplacementTransform(wire1_line,large_sphere1),
            ReplacementTransform(wire2_line,large_sphere2),
            ReplacementTransform(wire1_charges,sphere1_label),
            ReplacementTransform(wire2_charges,sphere2_label),
            ReplacementTransform(wire_text,sphere_text),
            ReplacementTransform(field_arrow_wire, field_arrow_sphere),
            ReplacementTransform(field_question_wire, field_question_sphere)
        )
        self.wait(1)
        questionmark2 = TexText(r"?",font_size=48).next_to(large_sphere1,RIGHT).set_color(WHITE)
        # self.play(FadeInByLetter(questionmark2))

        self.wait(3)
        # self.play(FadeOutByLetter(questionmark2))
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
            "Electric field",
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
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 02 s.mp3')

        # 12. Clean exit
            # FadeOut(efield_desc),
        self.play(
            UnDrawBorderThenFadeFill(general_text),
            UnDrawBorderThenFadeFill(backdrop),
            FadeOutByLetter(efield_intro),
            UnDrawBorderThenFadeFill(large_sphere1),
            UnDrawBorderThenFadeFill(large_sphere2),
            FadeOutByLetter(sphere1_label),
            FadeOutByLetter(sphere2_label),
            UnDrawBorderThenFadeFill(test_charge),
            FadeOutByLetter(test_charge_label),
            UnDrawBorderThenFadeFill(field_arrow_sphere),
            FadeOutByLetter(field_question_sphere),
            UnDrawBorderThenFadeFill(grid)
        )
        self.remove(efield_intro,sphere1_label,sphere2_label,test_charge_label,field_question_sphere)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')
        self.wait(1)

class EField2(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_3_Electric_Fields/audio_revamp/EField2.mp3')

        # Initialize with standard setup
        grid = NumberPlane(x_range=[-5, 5, 1], y_range=[-3, 3, 1])
        
        # Create a gradient text title that transitions 
        title = TexText("Electric field:", font_size=48)
        title.set_color_by_gradient(BLUE, GREEN)
        title.to_edge(UP, buff=1)

        # title_rect = SurroundingRectangle(title, fill_color=BLACK, fill_opacity=0.5, buff=0.2)

        self.play(DrawBorderThenFill(grid))
        # self.play(FadeInByLetter(title), FadeIn(title_rect))
        
        efield_def = TexText("The force per unit charge that a \\\\ positive test charge experiences.", font_size=28)
        efield_def.next_to(title, DOWN, buff=0.3)
        # efield_def_rect = SurroundingRectangle(efield_def, fill_color=BLACK, fill_opacity=0.5, buff=0.2)

        # Initial charge setup with improved visuals
        q1_pos = np.array([0, 0, 0])
        charge_tracker = ValueTracker(2.0)  # Tracker for Q1
        q2_charge_tracker = ValueTracker(2.0)  # Tracker for Q2

        # Interpolate color based on charge value
        def get_charge_color(value):
            if value >= 0:
                return interpolate_color(GREEN, MAROON_E, min(abs(value)/2, 1))
            else:
                return interpolate_color(GREEN, BLUE_E, min(abs(value)/2, 1))

        q1_dot = always_redraw(
            lambda: Dot(q1_pos, radius=0.3, fill_color=get_charge_color(charge_tracker.get_value()))
        )
        initial_q1_dot = Dot(q1_pos, radius=0.3, fill_color=get_charge_color(charge_tracker.get_value()))
        q1_label = TexText(r"$Q_1$", font_size=36).move_to(q1_pos)
        initial_q1_label = TexText(r"$Q_1$", font_size=36).move_to(q1_pos)

        q1_val_label = always_redraw(
            lambda: TexText(f"$Q_1 = {charge_tracker.get_value():+.1f}$ C", font_size=28)
            .to_corner(UL).shift(DOWN*0.2+0.1*LEFT)
            .set_color(get_charge_color(charge_tracker.get_value()))
        )

        q1 = VGroup(q1_dot, q1_label)
        initial_q1_val_label = TexText(f"$Q_1 = {charge_tracker.get_value():+.1f}$ C", font_size=28).to_corner(UL).shift(DOWN*0.2+0.1*LEFT).set_color(get_charge_color(charge_tracker.get_value()))
        self.play(
            DrawBorderThenFill(q1),
            FadeInByLetter(initial_q1_val_label)
        )
        self.add(q1_val_label)
        self.remove(initial_q1_val_label)
        self.wait(2)

        # Test charge with improved animation
        q2_pos = np.array([2, 1.5, 0])
        q2_dot = always_redraw(
            lambda: Dot(q2_pos, radius=0.2, fill_color=get_charge_color(q2_charge_tracker.get_value()))
        )
        q2_label = TexText(r"$Q_2$", font_size=28).next_to(q2_dot, RIGHT)
        q2_val_label = always_redraw(
            lambda: TexText(f"$Q_2 = {q2_charge_tracker.get_value():+.1f}$ C", font_size=28)
            .next_to(q1_val_label, DOWN)
            .set_color(get_charge_color(q2_charge_tracker.get_value()))
        )
        p2_label = TexText(r"$Q_2$", font_size=28).next_to(q2_pos, DOWN)
        q2 = VGroup(q2_dot, q2_label)
        initial_q2_val_label = TexText(f"$Q_2 = {q2_charge_tracker.get_value():+.1f}$ C", font_size=28).next_to(q1_val_label, DOWN).set_color(get_charge_color(q2_charge_tracker.get_value()))
        initial_q2_dot = Dot(q2_pos, radius=0.2, fill_color=get_charge_color(q2_charge_tracker.get_value()))
        self.play(
            DrawBorderThenFill(initial_q2_dot),
            FadeInByLetter(initial_q2_val_label),
            FadeInByLetter(p2_label)
        )
        self.add(q2_val_label,q2_dot)
        self.remove(initial_q2_val_label,initial_q2_dot)
        self.wait(3)

        # Force vector with improved visuals
        r_vec = q2_pos - q1_pos
        r_mag = np.linalg.norm(r_vec)
        r_hat = r_vec / r_mag
        force_arrow = Arrow(q2_pos, q2_pos + r_hat, fill_color=WHITE, buff=0.0)
        force_label = Tex(r"\vec{F}_{12}", font_size=28).next_to(force_arrow, UP)

        self.play(
            GrowArrow(force_arrow),
            FadeInByLetter(force_label)
        )
        self.wait(2)

        # Electric field equations with black semi-opaque rectangles
        
        # First equation: E = F/Q
        general_subtitle = TexText(r"\underline{Generally:}", font_size=24, color=YELLOW).next_to(efield_def,DOWN,buff=0.3)
        field_def = Tex(r"\vec{E} = \frac{\vec{F}}{Q_2}", font_size=30).next_to(general_subtitle,DOWN,buff=0.1).set_color_by_gradient(TEAL_E, GREEN)

        # Units
        units_text = Tex(r"\text{Units: } \frac{\text{N}}{\text{C}}", font_size=32).next_to(field_def,DOWN,buff=0.3)
        # units_rect = SurroundingRectangle(units_text).next_to(field_def, DOWN, buff=0.3)
        units_text.set_color_by_gradient(YELLOW,ORANGE)
        # units_rect = SurroundingRectangle(units_text, color=WHITE, buff=0.2)
        pointcharge_subtitle = TexText(r"\underline{Field due to a} \\ \underline{point charge:}", font_size=24, color=YELLOW).next_to(units_text,DOWN,buff=0.5)

        field_eq = Tex(
            r"\vec{E} = \frac{Q_1}{4\pi\epsilon_0 r^2} \hat{r}",
            font_size=30
        ).next_to(pointcharge_subtitle,DOWN,buff=0.1)
        field_eq.set_color_by_gradient(BLUE, GREEN)
        equation_group = VGroup(title,efield_def,general_subtitle,field_def,units_text,pointcharge_subtitle,field_eq).shift(0.3*DOWN)
        equation_group_rect = SurroundingRectangle(equation_group,fill_color=BLACK, fill_opacity=0.75,buff=0.2)


        self.play(
            DrawBorderThenFill(equation_group_rect),
            FadeInByLetter(title)
        )
        self.wait(2)

        self.play(FadeInByLetter(efield_def))

        self.wait(4)

        self.play(FadeInByLetter(general_subtitle))
        self.play(FadeInByLetter(field_def))
        self.wait(11)
        self.play(FadeInByLetter(units_text))
        self.wait(15)
        self.play(FadeInByLetter(pointcharge_subtitle))
        self.play(FadeInByLetter(field_eq))


        self.wait(6)
        self.play(FadeOutByLetter(title),FadeOutByLetter(efield_def), FadeOutByLetter(units_text), UnDrawBorderThenFadeFill(equation_group_rect), general_subtitle.animate.shift(6*LEFT),field_def.animate.shift(6*LEFT),pointcharge_subtitle.animate.shift(6*LEFT),field_eq.animate.shift(6*LEFT))
        self.play(general_subtitle.animate.shift(1*UP),field_def.animate.shift(1*UP),pointcharge_subtitle.animate.shift(2*UP),field_eq.animate.shift(2*UP))
        self.wait(13)
        # Vector field visualization with dynamic updating
        def calculate_efield(pos, q1_value):
            r_vec = pos - q1_pos
            r_mag = np.linalg.norm(r_vec)
            if r_mag < 0.1:
                return np.array([0, 0, 0])
            k = 1.2  # Visualization constant for aesthetics
            return k * (q1_value / (r_mag**2)) * (r_vec / r_mag)

        # Create a VGroup that will store our field arrows
        field_arrows = VGroup()

        def create_field_arrows(charge_value):
            arrows = VGroup()
            for x in np.arange(-4, 4.1, 0.8):
                for y in np.arange(-2, 2.1, 0.8):
                    pos = np.array([x, y, 0])
                    if np.linalg.norm(pos - q1_pos) < 0.35:
                        continue
                    field = calculate_efield(pos, charge_value)
                    magnitude = np.linalg.norm(field)
                    if magnitude > 0.01:
                        # Scale for aesthetics: limit max length, keep min visible
                        max_length = 0.5
                        min_length = 0.08
                        length = np.clip(magnitude, min_length, max_length)
                        direction = field / magnitude
                        arrow = Arrow(
                            pos,
                            pos + direction * length,
                            buff=0,
                            color=get_charge_color(charge_value)
                        )
                        arrows.add(arrow)
            return arrows

        # Initial field arrows
        field_arrows = create_field_arrows(charge_tracker.get_value())
        
        # Add initial field arrows
        self.play(
            LaggedStart(*[GrowArrow(arrow) for arrow in field_arrows], lag_ratio=0.05),
            run_time=3
        )
        self.add(initial_q2_val_label,initial_q2_dot)
        self.remove(q2_val_label,q2_dot)
        self.wait(14)

        
        magnitude_label = TexText(r"Magnitude", font_size=24).set_color(RED).next_to(field_eq, DOWN, buff=0.3)
        self.play(
            *[submob.animate.set_color(RED) for submob in field_eq.submobjects[3:12]],
            FadeInByLetter(magnitude_label)
        )
        self.wait(0.5)
        # self.play(
        #     *[submob.animate.set_color_by_gradient(BLUE, GREEN) for submob in field_eq.submobjects[3:9]],
        #     FadeOutByLetter(magnitude_label)
        # )
        self.play(
            FadeOutByLetter(magnitude_label),field_eq.animate.set_color_by_gradient(BLUE, GREEN)
        )

        self.wait(0.5)
        
        # Highlight direction part: r̂
        direction_label = TexText(r"Direction", font_size=24).set_color(RED).next_to(field_eq, DOWN, buff=0.3)
        self.play(
            *[submob.animate.set_color(RED) for submob in field_eq.submobjects[12:14]],
            FadeInByLetter(direction_label)
        )
        self.wait(0.5)
        self.play(
            FadeOutByLetter(direction_label),field_eq.animate.set_color_by_gradient(BLUE, GREEN)
        )
        self.wait(1)




        # Electric field calculation overlay
        # Calculate values for the specific point P_2

        calc_r_vec = q2_pos - q1_pos  # [2, 1.5, 0]
        calc_r_mag = np.linalg.norm(calc_r_vec)
        calc_r_hat = calc_r_vec / calc_r_mag
        
        # Create overlay equations
        overlay_eqs = VGroup()
        
        # Position vector calculation
        step1 = Tex(r"\text{Example: Electric field at point } P_2", font_size=32, color=YELLOW)
        step2 = Tex(r"\vec{r} = \vec{P}_2 - \vec{P}_1", font_size=32).next_to(step1, DOWN, buff=0.2)
        step3 = Tex(r"\vec{r} = \begin{bmatrix}2 \\ 1.5\end{bmatrix} - \begin{bmatrix}0 \\ 0\end{bmatrix}", font_size=30).next_to(step2, DOWN)
        step4 = Tex(r"\vec{r} = \begin{bmatrix}2 \\ 1.5\end{bmatrix}", font_size=30).next_to(step3, DOWN)
        
        # Magnitude calculation
        step5 = TexText(r"\underline{Magnitude: $r$}", font_size=28, color=BLUE).next_to(step4, DOWN, buff=0.2)
        step6 = Tex(r"r = |\vec{r}| = \sqrt{2^2 + 1.5^2} = \sqrt{6.25} = 2.5", font_size=30).next_to(step5, DOWN)
        
        # Direction calculation  
        step7 = TexText(r"\underline{Direction: $\hat{r}$}", font_size=28, color=BLUE).next_to(step6, DOWN, buff=0.2)
        step8 = Tex(r"\hat{r} = \frac{\vec{r}}{|\vec{r}|} = \frac{\begin{bmatrix}2 \\ 1.5\end{bmatrix}}{2.5} = \begin{bmatrix}0.8 \\ 0.6\end{bmatrix}", font_size=28).next_to(step7, DOWN)
        
        # Electric field calculation
        step9 = TexText(r"\underline{Electric field:}", font_size=28, color=GREEN).next_to(step8, DOWN, buff=0.2)
        step10 = Tex(r"\vec{E} = \frac{Q_1}{4\pi\epsilon_0 r^2} \hat{r}", font_size=30).next_to(step9, DOWN)
        step11 = Tex(r"\vec{E} = \frac{2.0}{4\pi\epsilon_0 (2.5)^2} \begin{bmatrix}0.8 \\ 0.6\end{bmatrix}", font_size=26).next_to(step10, DOWN)
        
        overlay_eqs.add(step1, step2, step3, step4, step5, step6, step7, step8, step9, step10, step11)
        overlay_eqs.move_to(ORIGIN)
        underlay_rect = SurroundingRectangle(overlay_eqs, color=BLACK, fill_opacity=0.8, fill_color=BLACK, buff=0.4)
        
        # Show overlay with step-by-step animation
        self.play(DrawBorderThenFill(underlay_rect),FadeInByLetter(step1))
        self.play(FadeInByLetter(step2),FadeInByLetter(step3),FadeInByLetter(step4))
        self.play(FadeInByLetter(step5),FadeInByLetter(step6))

        self.play(FadeInByLetter(step7),FadeInByLetter(step8))

        self.play(FadeInByLetter(step9),FadeInByLetter(step10),FadeInByLetter(step11))
        self.wait(2)
        # Remove overlay
        self.play(FadeOutByLetter(overlay_eqs), UnDrawBorderThenFadeFill(underlay_rect))
        
        self.play(UnDrawBorderThenFadeFill(initial_q2_dot),FadeOutByLetter(q2_label),FadeOutByLetter(initial_q2_val_label),FadeOutByLetter(p2_label), UnDrawBorderThenFadeFill(force_arrow),FadeOutByLetter(force_label))
        self.wait(6)

        # Create and transition to new field arrows for negative charge
        negative_arrows = create_field_arrows(-2.0)
        self.play(
            *[Transform(field_arrows[i], negative_arrows[i]) 
              for i in range(min(len(field_arrows), len(negative_arrows)))],
            charge_tracker.animate.set_value(-2.0),
            run_time=2
        )
        self.wait(4)

        # Create and transition to new field arrows for positive charge
        positive_arrows = create_field_arrows(2.0)
        self.play(
            *[Transform(field_arrows[i], positive_arrows[i]) 
              for i in range(min(len(field_arrows), len(positive_arrows)))],
            charge_tracker.animate.set_value(2.0),
            run_time=2
        )
        self.wait(21)

        # Final force-field relationship with surrounding rectangle
        force_field_rel = Tex(
            r"\vec{F} = Q_2\vec{E}",
            font_size=36
        ).next_to(general_subtitle, DOWN, buff=0.1)
        force_field_rel.set_color_by_gradient(TEAL_E, GREEN)

        self.play(ReplacementTransform(field_def,force_field_rel))
        self.wait(2)

        # Add test charge at a field arrow position
        test_pos = np.array([-2, 1, 0])  # Position of one of the field arrows
        test_charge = always_redraw(
            lambda: Dot(test_pos, radius=0.2, fill_color=get_charge_color(q2_charge_tracker.get_value()))
        )
        test_label = TexText(r"$Q_2$", font_size=28).next_to(test_charge, RIGHT)
        test_val_label = always_redraw(
            lambda: TexText(f"$Q_2 = {q2_charge_tracker.get_value():+.1f}$ C", font_size=28)
            .next_to(q1_val_label, DOWN)
            .set_color(get_charge_color(q2_charge_tracker.get_value()))
        )
        test_pos_initial = Dot(test_pos, radius=0.2, fill_color=get_charge_color(q2_charge_tracker.get_value()))
        test_val_label_initial = TexText(f"$Q_2 = {q2_charge_tracker.get_value():+.1f}$ C", font_size=28).next_to(q1_val_label, DOWN).set_color(get_charge_color(q2_charge_tracker.get_value()))
        self.play(
            DrawBorderThenFill(test_pos_initial),
            FadeInByLetter(test_label),
            FadeInByLetter(test_val_label_initial)
        )
        self.add(test_charge,test_val_label)
        self.remove(test_pos_initial,test_val_label_initial)
        self.wait(3.5)

        # Calculate and draw force arrow (dynamically update as Q2 changes)
        force_arrow = always_redraw(
            lambda: (
                lambda ef: Arrow(
                    test_pos,
                    test_pos + (ef / np.linalg.norm(ef) * np.linalg.norm(ef) * q2_charge_tracker.get_value()) if np.linalg.norm(ef) > 1e-8 else test_pos,
                    buff=0,  # Use RED for force arrow to distinguish from field arrows
                ).set_color(GREEN)
            )(calculate_efield(test_pos, charge_tracker.get_value()))
        )
        force_label = always_redraw(
            lambda: Tex(r"\vec{F}_2", font_size=28).next_to(force_arrow, UP).set_color(GREEN)
        )
        force_arrow_initial = (lambda ef: Arrow(
                    test_pos,
                    test_pos + (ef / np.linalg.norm(ef) * np.linalg.norm(ef) * q2_charge_tracker.get_value()) if np.linalg.norm(ef) > 1e-8 else test_pos,
                    buff=0).set_color(GREEN))(calculate_efield(test_pos, charge_tracker.get_value()))
        force_label_initial = Tex(r"\vec{F}_2", font_size=28).next_to(force_arrow, UP).set_color(GREEN)
        self.play(
            GrowArrow(force_arrow_initial),
            FadeInByLetter(force_label_initial)
        )
        self.add(force_arrow,force_label)
        self.remove(force_arrow_initial,force_label_initial)

        self.wait(3)

        # Vary Q2 from positive to negative
        self.play(q2_charge_tracker.animate.set_value(-2.0), run_time=2)
        self.wait(1)
        self.play(q2_charge_tracker.animate.set_value(-4.0), run_time=2)
        self.wait(1)
        self.play(q2_charge_tracker.animate.set_value(4.0), run_time=2)
        self.wait(1)
        self.play(q2_charge_tracker.animate.set_value(2.0), run_time=2)
        self.wait(2)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')
        self.wait(1)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 02 s.mp3')

        # Remove updater before cleanup
        field_arrows.clear_updaters()

        # Clean exit
        self.add(force_label_initial,force_arrow_initial,test_pos_initial,test_val_label_initial,q1_val_label,initial_q1_val_label,initial_q1_dot,initial_q1_label)
        self.remove(test_charge,test_val_label,force_arrow,force_label,q1,q1_val_label)

        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=2
        )
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.wait(1)

class EField3(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_3_Electric_Fields/audio_revamp/EField3.mp3')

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
        q4_tracker = ValueTracker(1.0)  # Test charge tracker

        # Create charges with labels
        q1_dot = always_redraw(
            lambda: Dot(q1_pos, radius=0.3, fill_color=MAROON_D if q1_tracker.get_value() > 0 else BLUE_E)
        )
        q2_dot = always_redraw(
            lambda: Dot(q2_pos, radius=0.3, fill_color=MAROON_D if q2_tracker.get_value() > 0 else BLUE_E)
        )
        q3_dot = always_redraw(
            lambda: Dot(q3_pos, radius=0.3, fill_color=MAROON_D if q3_tracker.get_value() > 0 else BLUE_E)
        )
        
        q1_label = Tex("Q_1", font_size=36).move_to(q1_pos)
        q2_label = Tex("Q_2", font_size=36).move_to(q2_pos)
        q3_label = Tex("Q_3", font_size=36).move_to(q3_pos)

        initial_q1_dot = Dot(q1_pos, radius=0.3, fill_color=MAROON_D)
        initial_q2_dot = Dot(q2_pos, radius=0.3, fill_color=BLUE_E)
        initial_q3_dot = Dot(q3_pos, radius=0.3, fill_color=MAROON_D)

        # Draw charges
        self.play(
            DrawBorderThenFill(initial_q1_dot), DrawBorderThenFill(initial_q2_dot), DrawBorderThenFill(initial_q3_dot),
            FadeInByLetter(q1_label), FadeInByLetter(q2_label), FadeInByLetter(q3_label)
        )
        self.add(q1_dot, q2_dot, q3_dot,q1_label,q2_label,q3_label)
        self.remove(initial_q1_dot, initial_q2_dot, initial_q3_dot)
        self.wait(2)

        # Show charge values
        charge_labels = VGroup()
        label1 = always_redraw(
            lambda: TexText(f"$Q_1 = {q1_tracker.get_value():+.1f}$ C", font_size=28)
            .to_corner(UL).shift(DOWN * 0.2 + LEFT * 0.1)
            .set_color(MAROON_D if q1_tracker.get_value() > 0 else BLUE_E)
        )
        charge_labels.add(label1)
        label2 = always_redraw(
            lambda: TexText(f"$Q_2 = {q2_tracker.get_value():+.1f}$ C", font_size=28)
            .next_to(label1, DOWN)
            .set_color(MAROON_D if q2_tracker.get_value() > 0 else BLUE_E)
        )
        charge_labels.add(label2)
        label3 = always_redraw(
            lambda: TexText(f"$Q_3 = {q3_tracker.get_value():+.1f}$ C", font_size=28)
            .next_to(label2, DOWN)
            .set_color(MAROON_D if q3_tracker.get_value() > 0 else BLUE_E)
        )
        charge_labels.add(label3)

        initial_label1 = TexText(f"$Q_1 = {q1_tracker.get_value():+.1f}$ C", font_size=28).to_corner(UL).shift(DOWN * 0.2 + LEFT * 0.1).set_color(MAROON_D)
        initial_label2 = TexText(f"$Q_2 = {q2_tracker.get_value():+.1f}$ C", font_size=28).next_to(initial_label1, DOWN).set_color(BLUE_E)
        initial_label3 = TexText(f"$Q_3 = {q3_tracker.get_value():+.1f}$ C", font_size=28).next_to(initial_label2, DOWN).set_color(MAROON_D)

        self.play(FadeInByLetter(initial_label1), FadeInByLetter(initial_label2), FadeInByLetter(initial_label3))
        self.add(charge_labels)
        self.remove(initial_label1, initial_label2, initial_label3)
        self.wait(2)

        # Show superposition principle
        superposition_text = TexText(
            "Total field = Sum of individual fields",
            font_size=36,
            color=YELLOW
        ).to_edge(UP, buff=0.5)
        
        self.play(FadeInByLetter(superposition_text))
        self.wait(2)

        # Fade out grid
        self.play(FadeOut(grid))
        self.wait(1)

        # Calculate total electric field
        def calculate_total_efield(pos, q1_val, q2_val, q3_val):
            def single_charge_field(charge_pos, charge_val):
                r_vec = pos - charge_pos
                r_mag = np.linalg.norm(r_vec)
                if r_mag < 0.3:
                    return np.array([0, 0, 0])
                r_hat = r_vec / r_mag
                k_scaled = 1.2  # Match EField2's scale
                return k_scaled * charge_val / (r_mag**2) * r_hat
            
            return (single_charge_field(q1_pos, q1_val) + 
                   single_charge_field(q2_pos, q2_val) + 
                   single_charge_field(q3_pos, q3_val))

        def create_field_arrows(q1_val, q2_val, q3_val):
            arrows = VGroup()
            for x in np.arange(-5, 5.1, 0.8):
                for y in np.arange(-3, 3.1, 0.8):
                    pos = np.array([x, y, 0])
                    if (np.linalg.norm(pos - q1_pos) < 0.35 or 
                        np.linalg.norm(pos - q2_pos) < 0.35 or 
                        np.linalg.norm(pos - q3_pos) < 0.35):
                        continue
                    field = calculate_total_efield(
                        pos,
                        q1_val,
                        q2_val,
                        q3_val
                    )
                    magnitude = np.linalg.norm(field)
                    if magnitude > 0.01:
                        max_length = 0.5
                        min_length = 0.08
                        length = np.clip(magnitude, min_length, max_length)
                        direction = field / magnitude
                        arrow = Arrow(
                            pos,
                            pos + direction * length,
                            buff=0,
                            color=WHITE
                        )
                        arrows.add(arrow)
            return arrows

        # Create a static group for the initial animation
        initial_field_arrows = create_field_arrows(
            q1_tracker.get_value(),
            q2_tracker.get_value(),
            q3_tracker.get_value()
        )
        self.play(
            LaggedStart(*[GrowArrow(arrow) for arrow in initial_field_arrows], 
                        lag_ratio=0.05, run_time=3)
        )
        self.wait(3)

        # Now replace with always_redraw group for dynamic updating
        field_arrows = always_redraw(
            lambda: create_field_arrows(
                q1_tracker.get_value(),
                q2_tracker.get_value(),
                q3_tracker.get_value()
            )
        )
        self.add(field_arrows)
        self.remove(initial_field_arrows)

        # Vary charge values
        self.play(q1_tracker.animate.set_value(-2.0), run_time=1)
        self.wait(0.5)
        self.play(q1_tracker.animate.set_value(2.0), run_time=1)
        self.wait(0.5)
        self.play(q2_tracker.animate.set_value(2.0), run_time=1)
        self.wait(1)
        self.play(q2_tracker.animate.set_value(-1.0),q3_tracker.animate.set_value(-1.5),q3_tracker.animate.set_value(1.5), run_time=1)
        self.wait(1)

        # Add test charge
        test_pos = np.array([0.6, -1.4, 0])  # Position for test charge
        test_charge = always_redraw(
            lambda: Dot(test_pos, radius=0.1, fill_color=MAROON_D if q4_tracker.get_value() > 0 else BLUE_E)
        )
        test_label = Tex("Q_4", font_size=28).next_to(test_charge, UP, buff=0.1)
        test_text = TexText(r"(test charge)", font_size=20).next_to(test_charge, DOWN, buff=0.1)
        test_val_label = always_redraw(
            lambda: TexText(f"$Q_4 = {q4_tracker.get_value():+.1f}$ C", font_size=28)
            .next_to(charge_labels[2], DOWN)
            .set_color(MAROON_D if q4_tracker.get_value() > 0 else BLUE_E)
        )
        initial_test_charge = Dot(test_pos, radius=0.1, fill_color=MAROON_D)
        initial_test_val_label = TexText(f"$Q_4 = {q4_tracker.get_value():+.1f}$ C", font_size=28).next_to(charge_labels[2], DOWN).set_color(MAROON_D)

        # Calculate and show force on test charge
        force_arrow = always_redraw(
            lambda: Arrow(
                test_pos,
                test_pos + calculate_total_efield(test_pos, 
                                               q1_tracker.get_value(),
                                               q2_tracker.get_value(),
                                               q3_tracker.get_value()) * q4_tracker.get_value(),
                buff=0,
                color=GREEN
            ).set_color(ORANGE)
        )
        force_label = always_redraw(
            lambda: Tex(r"\vec{F}_4", font_size=28).next_to(force_arrow, UP).set_color(ORANGE)
        )

        initial_force_arrow = Arrow(
            test_pos,
            test_pos + calculate_total_efield(test_pos, 
                                           q1_tracker.get_value(),
                                           q2_tracker.get_value(),
                                           q3_tracker.get_value()) * q4_tracker.get_value(),
            buff=0,
            color=GREEN
        ).set_color(ORANGE)
        initial_force_label = Tex(r"\vec{F}_4", font_size=28).next_to(initial_force_arrow, UP).set_color(ORANGE)

        # Add test charge and force
        self.play(
            DrawBorderThenFill(initial_test_charge),
            FadeInByLetter(test_label),
            FadeInByLetter(test_text),
            FadeInByLetter(initial_test_val_label),
            GrowArrow(initial_force_arrow),
            FadeInByLetter(initial_force_label)
        )
        self.add(test_charge, test_val_label, force_arrow, force_label)
        self.remove(initial_test_charge, initial_test_val_label, initial_force_arrow, initial_force_label)
        self.wait(3.5)
        self.play(FadeOutByLetter(test_text))
        # Vary test charge value
        self.play(q4_tracker.animate.set_value(-2.0), run_time=2)
        self.wait(2.5)
        self.play(q4_tracker.animate.set_value(1.0), run_time=1)

        # Add back initial versions for clean removal
        # initial_test_charge = Dot(test_pos, radius=0.2, fill_color=MAROON_D)
        # initial_test_val_label = Tex(f"Q_4 = {q4_tracker.get_value():+.1f}\ C", font_size=28).next_to(charge_labels[2], DOWN).set_color(MAROON_D)

        self.add(initial_test_charge, initial_test_val_label, initial_force_arrow, initial_force_label)
        self.remove(test_charge, test_val_label, force_arrow, force_label)
        self.wait(1)
        # Clean up before field lines
        self.play(
            UnDrawBorderThenFadeFill(initial_test_charge),
            FadeOutByLetter(test_label),
            FadeOutByLetter(initial_test_val_label),
            UnDrawBorderThenFadeFill(initial_force_arrow),
            FadeOutByLetter(initial_force_label),
            *[UnDrawBorderThenFadeFill(arrow) for arrow in field_arrows]
        )
        # 10. Introduce field lines concept
        fieldline_text = TexText(
            "Field lines follow the electric field direction",
            font_size=32,
            color=YELLOW
        ).to_edge(UP, buff=0.5)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_3_Electric_Fields/audio_revamp/EField4.mp3')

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

        # 12. Generate field lines from multiple starting points for three charges
        field_lines = VGroup()
        
        # Starting points around positive charges (outward) - increased density to 12 lines
        positive_starts = []
        if q1_tracker.get_value() > 0:
            for angle in np.linspace(0, 2*np.pi, 8, endpoint=False):
                start = q1_pos + 0.3 * np.array([np.cos(angle), np.sin(angle), 0])
                positive_starts.append(start)
        
        if q3_tracker.get_value() > 0:
            for angle in np.linspace(0, 2*np.pi, 8, endpoint=False):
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
            angles = np.linspace(0, 2*np.pi, 2)  # Increased density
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
                    line_with_arrows = create_field_line_mobject(line_points, reverse_arrows=True)
                    line_with_arrows.set_color(BLUE)
                    field_lines.add(line_with_arrows)

        # Draw field lines with animation
        self.play(
            LaggedStart(*[ShowCreation(line) for line in field_lines], lag_ratio=0.1),
            run_time=3
        )
        self.wait(7)

        # Add and animate test charge along a field line
        test_charge = Dot(radius=0.1, fill_color=MAROON_D)
        test_charge.move_to(positive_starts[0])  # Start at first field line
        test_charge_label = TexText(r'(Test charge)',font_size=20).next_to(test_charge,DOWN,buff=0.1)

        self.play(FadeIn(test_charge),FadeInByLetter(test_charge_label))
        self.wait(2)
        self.play(FadeOutByLetter(test_charge_label))

        # Create animation path along first field line
        first_line_points = create_field_line_from_point(positive_starts[0])
        self.play(
            MoveAlongPath(test_charge, VMobject().set_points_as_corners(first_line_points)),
            rate_func=linear,
            run_time=3
        )
        self.play(FadeOut(test_charge))
        self.wait(22)

        # Clean up three-charge system
        self.add(initial_q3_dot,initial_label3)
        self.remove(q3_dot,label3)

            # UnDrawBorderThenFadeFill(initial_q1_dot),
            # UnDrawBorderThenFadeFill(initial_q2_dot),
            # FadeOutByLetter(q1_label),
            # FadeOutByLetter(q2_label),
        self.play(
            *[UnDrawBorderThenFadeFill(line) for line in field_lines],
            UnDrawBorderThenFadeFill(initial_q3_dot),
            FadeOutByLetter(q3_label),
            FadeOutByLetter(fieldline_text),
            FadeOutByLetter(initial_label3)
        )
        self.wait(1)

        # Create two-charge system
        pos_charge_pos = np.array([-2, 0, 0])
        neg_charge_pos = np.array([2, 0, 0])
        
        pos_charge = Dot(pos_charge_pos, radius=0.3, color=RED_E)
        neg_charge = Dot(neg_charge_pos, radius=0.3, color=BLUE_E)
        pos_label = Tex("+Q").next_to(pos_charge, UP)
        neg_label = Tex("-Q").next_to(neg_charge, UP)

        # Generate field lines for two-charge system
        two_charge_lines = VGroup()
        
        # Field lines from positive charge (outward)
        for angle in np.linspace(0, 2*np.pi, 16, endpoint=False):  # 16 field lines
            start = pos_charge_pos + 0.4 * np.array([np.cos(angle), np.sin(angle), 0])
            line_points = []
            current_point = start.copy()
            
            for _ in range(200):
                r1 = current_point - pos_charge_pos
                r2 = current_point - neg_charge_pos

                if np.linalg.norm(r1) < 0.3 or np.linalg.norm(r2) < 0.3:
                    break

                E1 = r1 / np.linalg.norm(r1)**3  # Field from positive charge
                E2 = -r2 / np.linalg.norm(r2)**3  # Field from negative charge
                E_total = E1 + E2

                if np.linalg.norm(E_total) < 0.01:
                    break

                E_normalized = E_total / np.linalg.norm(E_total)
                next_point = current_point + 0.1 * E_normalized

                if abs(next_point[0]) > 7 or abs(next_point[1]) > 4:
                    break

                line_points.append(current_point)
                current_point = next_point

            if len(line_points) > 3:
                # Create line with matching arrow parameters
                line = VMobject()
                line.set_points_as_corners(line_points)
                line.set_stroke(BLUE, width=2)

                arrows = VGroup()
                for i in range(25, len(line_points) - 1, 25):  # Match arrow spacing (25)
                    start = line_points[i]
                    end = line_points[i + 1]
                    direction = end - start
                    
                    if np.linalg.norm(direction) > 0:
                        angle = np.arctan2(direction[1], direction[0])
                
                # Match arrow style
                arrow = Polygon(
                    [0, 0.15, 0],     # Tip
                    [-0.15, -0.15, 0],  # Left base
                    [0.15, -0.15, 0]    # Right base
                ).scale(0.4)  # Match arrow size (0.4)
                arrow.set_fill(BLUE, opacity=1)  # Match color (BLUE)
                arrow.set_stroke(width=1)

                arrow.move_to((start + end) / 2)
                arrow.rotate(angle - np.pi / 2, about_point=arrow.get_center())
                arrows.add(arrow)

            two_charge_lines.add(VGroup(line, arrows))

        # Field lines into negative charge (traced backward)
        for angle in np.linspace(-np.pi/3, np.pi/3, 7):
            start = neg_charge_pos + 0.4 * np.array([np.cos(angle), np.sin(angle), 0])
            line_points = []
            current_point = start.copy()
            
            for _ in range(200):
                r1 = current_point - pos_charge_pos
                r2 = current_point - neg_charge_pos

                if np.linalg.norm(r1) < 0.3 or np.linalg.norm(r2) < 0.3:
                    break

                E1 = r1 / np.linalg.norm(r1)**3
                E2 = -r2 / np.linalg.norm(r2)**3
                E_total = E1 + E2

                if np.linalg.norm(E_total) < 0.01:
                    break

                E_normalized = E_total / np.linalg.norm(E_total)
                next_point = current_point - 0.1 * E_normalized

                if abs(next_point[0]) > 7 or abs(next_point[1]) > 4:
                    break

                line_points.append(current_point)
                current_point = next_point

            if len(line_points) > 3:
                # Create line with matching arrow parameters
                line = VMobject()
                line.set_points_as_corners(line_points)
                line.set_stroke(BLUE, width=2)

                arrows = VGroup()
                for i in range(25, len(line_points) - 1, 25):  # Match arrow spacing (25)
                    start = line_points[i]
                    end = line_points[i + 1]
                    direction = end - start
                    
                    if np.linalg.norm(direction) > 0:
                        angle = np.arctan2(direction[1], direction[0])
                angle += np.pi  # Reverse arrow direction
                
                # Match arrow style
                arrow = Polygon(
                    [0, 0.15, 0],     # Tip
                    [-0.15, -0.15, 0],  # Left base
                    [0.15, -0.15, 0]    # Right base
                ).scale(0.4)  # Match arrow size (0.4)
                arrow.set_fill(BLUE, opacity=1)  # Match color (BLUE)
                arrow.set_stroke(width=1)

                arrow.move_to((start + end) / 2)
                arrow.rotate(angle - np.pi / 2, about_point=arrow.get_center())
                arrows.add(arrow)

            two_charge_lines.add(VGroup(line, arrows))

        # Animate field lines for two charges
        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in two_charge_lines], lag_ratio=0.1),
            run_time=5
        )
        self.wait(20)

        # Add Faraday caption
        faraday_text = TexText("Michael Faraday\\\\1830s-1840s", font_size=36)
        faraday_box = SurroundingRectangle(faraday_text, color=WHITE, fill_color='#222222', 
                          fill_opacity=0.8, buff=0.3)
        # faraday_group = VGroup(faraday_box, faraday_text).to_corner(UR)

        self.play(
            DrawBorderThenFill(faraday_box),
            FadeInByLetter(faraday_text)
        )
        self.wait(4)
        self.play(
            UnDrawBorderThenFadeFill(faraday_box),
            FadeOutByLetter(faraday_text)
        )

        # Highlight field strength regions
        strong_field_region = Circle(radius=0.8, color=YELLOW, stroke_color=YELLOW).set_opacity(0.2)
        strong_field_region.move_to((pos_charge_pos + neg_charge_pos) / 2)
        strong_field_text = TexText("Larger field strength", font_size=28, color=YELLOW)
        strong_field_text.next_to(strong_field_region, DOWN)

        weak_field_region = Circle(radius=0.8, color=YELLOW, stroke_color=YELLOW).set_opacity(0.2)
        weak_field_region.move_to(pos_charge_pos + np.array([-2, 2, 0]))
        weak_field_text = TexText("Smaller field strength", font_size=28, color=BLUE)
        weak_field_text.next_to(weak_field_region, DOWN)
        dense_lines_text = TexText(r"Higher field line density \\ $\Rightarrow$ Stronger field", font_size=32)
        dense_lines_rectangle = SurroundingRectangle(dense_lines_text,buff=0.2).set_color('#222222').set_opacity(0.75)
        self.wait(4)
        self.play(FadeIn(dense_lines_rectangle),FadeInByLetter(dense_lines_text))
        self.wait(4)
        self.play(FadeOut(dense_lines_rectangle),FadeOutByLetter(dense_lines_text))
        self.wait(6)
        self.play(
            FadeIn(strong_field_region),
            FadeInByLetter(strong_field_text)
        )
        self.wait(2)
        self.play(
            FadeIn(weak_field_region),
            FadeInByLetter(weak_field_text)
        )
        self.wait(15)
        self.wait(1)
        # Final cleanup
        self.add(initial_q1_dot,initial_label1,initial_q2_dot,initial_label2)
        self.remove(q1_dot,label1,q2_dot,label2)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 02 s.mp3')

        self.play(
            *[UnDrawBorderThenFadeFill(line) for line in two_charge_lines],
            UnDrawBorderThenFadeFill(initial_q1_dot),
            UnDrawBorderThenFadeFill(initial_q2_dot),
            FadeOutByLetter(initial_label1),
            FadeOutByLetter(initial_label2),
            FadeOutByLetter(q1_label),
            FadeOutByLetter(q2_label),
            FadeOut(strong_field_region),
            FadeOut(weak_field_region),
            FadeOutByLetter(strong_field_text),
            FadeOutByLetter(weak_field_text),
        )
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')
        self.wait(1)


class EField4(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_3_Electric_Fields/audio_revamp/EField5.mp3')

        self.wait(2)
        
        # 1. Start with discrete point charges recap
        pos_charge_pos = np.array([-2, 0, 0])
        neg_charge_pos = np.array([2, 0, 0])
        
        # Create charge objects
        pos_charge = Dot(pos_charge_pos, radius=0.3, fill_color=MAROON_D)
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
        
        # Field line calculation functions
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
        
        def create_field_line_from_point(start_point, charges, step_size=0.03, max_steps=300, backward=False):
            """Create a field line starting from a given point"""
            points = [start_point]
            current_point = start_point.copy()
            
            for step in range(max_steps):
                field = calculate_field_at_point(current_point, charges)
                
                if np.linalg.norm(field) < 0.01:  # Field too weak
                    break
                
                # Normalize and step
                field_normalized = field / np.linalg.norm(field)
                # Apply backward direction if needed
                direction_multiplier = -1 if backward else 1
                next_point = current_point + direction_multiplier * step_size * field_normalized
                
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
        
        def create_field_line_mobject(points, arrow_interval=70, arrow_size=0.4, reverse_arrows=False):
            """Creates a VMobject for the field line with arrows"""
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
                    if reverse_arrows:
                        angle += np.pi

                    # Custom triangle (arrowhead)
                    arrow = Polygon(
                        [0, 0.2, 0],        # Tip
                        [-0.2, -0.2, 0],    # Left base
                        [0.2, -0.2, 0]      # Right base
                    )
                    arrow.scale(arrow_size)
                    arrow.set_fill(BLUE, opacity=1)
                    arrow.set_stroke(width=0)

                    # Position and rotate
                    midpoint = (start + end) / 2
                    arrow.move_to(midpoint)
                    arrow.rotate(angle - np.pi / 2, about_point=arrow.get_center())

                    arrows.add(arrow)

            return VGroup(line, arrows)

        # Generate field lines for point charges
        charges = [(pos_charge_pos, 1.0), (neg_charge_pos, -1.0)]
        field_lines = VGroup()
        
        # Positive charge - outward lines
        for angle in np.linspace(0, 2*np.pi, 12, endpoint=False):
            start = pos_charge_pos + 0.35 * np.array([np.cos(angle), np.sin(angle), 0])
            line_points = create_field_line_from_point(start, charges)
            if len(line_points) > 3:
                line_with_arrows = create_field_line_mobject(line_points)
                field_lines.add(line_with_arrows)
        
        # Negative charge - lines entering it
        for angle in np.linspace(-np.pi / 3, np.pi / 3, 5):
            start = neg_charge_pos + 0.35 * np.array([np.cos(angle), np.sin(angle), 0])
            
            def trace_backward(start_point, charges, step_size=0.03, max_steps=300):
                points = [start_point]
                current_point = start_point.copy()
                for step in range(max_steps):
                    field = calculate_field_at_point(current_point, charges)
                    if np.linalg.norm(field) < 0.01:
                        break
                    field_normalized = field / np.linalg.norm(field)
                    next_point = current_point - step_size * field_normalized
                    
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
                line_with_arrows = create_field_line_mobject(line_points, reverse_arrows=True)
                field_lines.add(line_with_arrows)

        # Show field lines
        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in field_lines], lag_ratio=0.05),
            run_time=2
        )
        self.wait(14)
        
        # 2. Discrete vs continuous concept
        discrete_text = TexText(
            "Discrete charge distribution",
            font_size=48,
            color=YELLOW
        ).to_edge(UP, buff=0.5)
        
        self.play(FadeInByLetter(discrete_text))
        self.wait(7)
        
        continuous_text = TexText(
            "Continuous charge distributions",
            font_size=48,
            color=YELLOW
        ).to_edge(UP, buff=0.5)
        
        # Clear scene for continuous distributions
        self.play(
            *[UnDrawBorderThenFadeFill(line) for line in field_lines],
            UnDrawBorderThenFadeFill(pos_charge),
            UnDrawBorderThenFadeFill(neg_charge),
            FadeOutByLetter(pos_label),
            FadeOutByLetter(neg_label),
            FadeOutByLetter(discrete_text),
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

        # Text label
        line_text = TexText("Positively charged wire", font_size=36, color=YELLOW).next_to(continuous_text, DOWN, buff=0.2)
        xyplane_text = TexText("(Viewing from $xy$ plane)", font_size=36, color=YELLOW).to_corner(UR, buff=0.5)

        # Create charged wire as a thin plate
        line_length = 6
        wire_start = -line_length / 2
        wire_end = line_length / 2
        plate_height = 0.15  # Very thin plate
        
        charged_plate = Rectangle(
            width=line_length,
            height=plate_height,
            fill_color=RED_E,
            fill_opacity=0.8,
            stroke_width=0  # No border
        ).move_to(ORIGIN)
        
        # Add plus symbols within plate
        plus_symbols = VGroup()
        for x in np.linspace(wire_start + 0.3, wire_end - 0.3, 8):
            plus = Tex("+", color=WHITE).scale(0.6).move_to(np.array([x, 0, 0]))
            plus_symbols.add(plus)

        # Show line and label
        self.play(
            FadeInByLetter(line_text),
            DrawBorderThenFill(charged_plate),
            *[FadeIn(plus) for plus in plus_symbols]
        )
        self.wait(5.5)
        self.play(FadeInByLetter(continuous_text))

        # Simulate continuous line charge with discrete charges
        charges = generate_discrete_line_charge(wire_start, wire_end, num_points=80, total_charge=1.0)

        field_lines = VGroup()
        epsilon = 0.2
        for x in np.linspace(wire_start + 0.05, wire_end - 0.05, 8):
            for direction in [+1, -1]:  # Top and bottom
                start_point = np.array([x, direction * epsilon, 0])
                points = create_field_line_from_point(start_point, charges)
                if len(points) > 3:
                    field_lines.add(create_field_line_mobject(points))

        self.wait(26)
        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in field_lines], lag_ratio=0.05),
            run_time=3
        )
        self.wait(12)

        # Transition to parallel plate capacitor
        plate_text = TexText("Parallel plate capacitor", font_size=42, color=YELLOW).next_to(continuous_text, DOWN, buff=0.2)

        self.play(
            *[UnDrawBorderThenFadeFill(line) for line in field_lines],
            ReplacementTransform(line_text, plate_text),
            UnDrawBorderThenFadeFill(charged_plate),
            *[FadeOut(plus) for plus in plus_symbols],
            run_time=1.5
        )
        
        # Regular parallel plate capacitor
        line_length = 5
        wire_start = -line_length / 2
        wire_end = line_length / 2
        offset = 1.5  # vertical offset between plates
        plate_height = 0.15  # Thin plates

        # Top (positive) plate
        pos_plate = Rectangle(
            width=line_length,
            height=plate_height,
            fill_color=RED_E,
            fill_opacity=0.8,
            stroke_width=0
        ).move_to(np.array([0, offset, 0]))

        # Plus symbols for top plate
        pos_symbols = VGroup()
        for x in np.linspace(wire_start + 0.3, wire_end - 0.3, 8):
            plus = Tex("+", color=WHITE).scale(0.6).move_to(np.array([x, offset, 0]))
            pos_symbols.add(plus)

        # Bottom (negative) plate
        neg_plate = Rectangle(
            width=line_length,
            height=plate_height,
            fill_color=BLUE_E,
            fill_opacity=0.8,
            stroke_width=0
        ).move_to(np.array([0, -offset, 0]))

        # Minus symbols for bottom plate
        neg_symbols = VGroup()
        for x in np.linspace(wire_start + 0.3, wire_end - 0.3, 8):
            minus = Tex("-", color=WHITE).scale(0.8).move_to(np.array([x, -offset, 0]))
            neg_symbols.add(minus)

        self.play(
            DrawBorderThenFill(pos_plate),
            DrawBorderThenFill(neg_plate),
            *[FadeIn(plus) for plus in pos_symbols],
            *[FadeIn(minus) for minus in neg_symbols]
        )
        self.wait(28)

        # Generate field lines for finite plates
        charges_pos = generate_discrete_line_charge(wire_start, wire_end, y_offset=offset, total_charge=1.0, num_points=60)
        charges_neg = generate_discrete_line_charge(wire_start, wire_end, y_offset=-offset, total_charge=-1.0, num_points=60)
        charges = charges_pos + charges_neg

        field_lines = VGroup()
        epsilon = 0.2
        
        # Lines from positive plate (above and below)
        for x in np.linspace(wire_start + 0.2, wire_end - 0.2, 10):
            # Above positive plate
            start_point_above = np.array([x, offset + epsilon, 0])
            points_above = create_field_line_from_point(start_point_above, charges)
            if len(points_above) > 3:
                field_lines.add(create_field_line_mobject(points_above))

            # Below positive plate
            start_point_below = np.array([x, offset - epsilon, 0])
            points_below = create_field_line_from_point(start_point_below, charges)
            if len(points_below) > 3:
                field_lines.add(create_field_line_mobject(points_below))

            # Below negative plate
            start_point_below_neg = np.array([x, -offset - epsilon, 0])
            points_below_neg = create_field_line_from_point(start_point_below_neg, charges, backward=True)
            if len(points_below_neg) > 3:
                field_lines.add(create_field_line_mobject(points_below_neg, reverse_arrows=True))
            
            # Above negative plate
            start_point_above_neg = np.array([x, -offset + epsilon, 0])
            points_above_neg = create_field_line_from_point(start_point_above_neg, charges, backward=True)
            if len(points_above_neg) > 3:
                field_lines.add(create_field_line_mobject(points_above_neg, reverse_arrows=True))
        
        self.play(FadeOutByLetter(continuous_text))

        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in field_lines], lag_ratio=0.05),
            run_time=3
        )
        self.wait(4)

        # Highlight non-uniform field regions for finite plates
        strong_field_region = Circle(radius=0.8, color=YELLOW, stroke_color=YELLOW).set_opacity(0.2)
        strong_field_region.move_to(np.array([0, 0, 0]))
        strong_field_text = TexText("Stronger field", font_size=20).next_to(strong_field_region, DOWN)

        weak_field_region = Circle(radius=0.8, color=YELLOW, stroke_color=YELLOW).set_opacity(0.2)
        weak_field_region.move_to(np.array([3, 0, 0]))
        weak_field_text = TexText("Weaker field", font_size=20).next_to(weak_field_region, DOWN)

        self.play(FadeIn(strong_field_region), FadeInByLetter(strong_field_text))
        self.wait(5)
        self.play(FadeIn(weak_field_region), FadeInByLetter(weak_field_text))
        self.wait(5)
        self.play(
            FadeOut(strong_field_region), FadeOut(weak_field_region),
            FadeOutByLetter(strong_field_text), FadeOutByLetter(weak_field_text)
        )

        # Transform to infinite parallel plates
        infinite_text = TexText("Infinitely large capacitor", font_size=42, color=YELLOW).next_to(continuous_text, DOWN, buff=0.2)
        
        # First fade out field lines
        self.play(
            *[UnDrawBorderThenFadeFill(line) for line in field_lines],
            FadeOutByLetter(plate_text),
            FadeInByLetter(infinite_text)
        )

        # Create infinite plates
        screen_width = 14
        
        infinite_pos_plate = Rectangle(
            width=screen_width,
            height=plate_height,
            fill_color=RED_E,
            fill_opacity=0.8,
            stroke_width=0
        ).move_to(np.array([0, offset, 0]))

        infinite_neg_plate = Rectangle(
            width=screen_width,
            height=plate_height,
            fill_color=BLUE_E,
            fill_opacity=0.8,
            stroke_width=0
        ).move_to(np.array([0, -offset, 0]))

        # Add charge symbols along infinite plates
        infinite_plus_symbols = VGroup()
        infinite_minus_symbols = VGroup()
        
        for x in np.linspace(-screen_width/2 + 0.5, screen_width/2 - 0.5, 20):
            plus = Tex("+", color=WHITE).scale(0.6).move_to(np.array([x, offset, 0]))
            minus = Tex("-", color=WHITE).scale(0.8).move_to(np.array([x, -offset, 0]))
            infinite_plus_symbols.add(plus)
            infinite_minus_symbols.add(minus)

        # Transform finite to infinite plates
        self.play(
            ReplacementTransform(pos_plate, infinite_pos_plate),
            ReplacementTransform(neg_plate, infinite_neg_plate),
            ReplacementTransform(pos_symbols, infinite_plus_symbols),
            ReplacementTransform(neg_symbols, infinite_minus_symbols)
        )
        self.wait(6)

        # Create uniform field lines for infinite plates
        uniform_field_lines = VGroup()
        line_spacing = 0.6
        
        # Lines above positive plate
        for x in np.arange(-screen_width/2 + 0.5, screen_width/2 - 0.5, line_spacing):
            start_above = np.array([x, offset + 1, 0])
            end_above = np.array([x, offset + plate_height-0.05, 0])
            line_above = Line(start_above, end_above, stroke_width=2, color=BLUE)
            arrow = Polygon(
                [0, 0.2, 0],        # Tip
                [-0.2, -0.2, 0],    # Left base
                [0.2, -0.2, 0]      # Right base
            )
            arrow.scale(0.4)
            arrow.set_fill(BLUE, opacity=1)
            arrow.set_stroke(width=0)

            # Position and rotate
            midpoint = (start_above + end_above) / 2
            arrow.move_to(midpoint)
            arrow.rotate(angle - np.pi / 3, about_point=arrow.get_center())

            uniform_field_lines.add(VGroup(line_above, arrow))

        # Lines between plates
        for x in np.arange(-screen_width/2 + 0.5, screen_width/2 - 0.5, line_spacing):
            start = np.array([x, offset - plate_height/2, 0])
            end = np.array([x, -offset + plate_height/2, 0])
            line = Line(start, end, stroke_width=2, color=BLUE)
            arrow = Polygon(
                [0, 0.2, 0],        # Tip
                [-0.2, -0.2, 0],    # Left base
                [0.2, -0.2, 0]      # Right base
            )
            arrow.scale(0.4)
            arrow.set_fill(BLUE, opacity=1)
            arrow.set_stroke(width=0)

            # Position and rotate
            midpoint = (start + end) / 2
            arrow.move_to(midpoint)
            arrow.rotate(angle - 4*np.pi / 3, about_point=arrow.get_center())

            uniform_field_lines.add(VGroup(line, arrow))

        # Lines below negative plate
        for x in np.arange(-screen_width/2 + 0.5, screen_width/2 - 0.5, line_spacing):
            start_below = np.array([x, -offset - plate_height/2, 0])
            end_below = np.array([x, -offset - 2, 0])
            line_below = Line(start_below, end_below, stroke_width=2, color=BLUE)
            arrow = Polygon(
                [0, 0.2, 0],        # Tip
                [-0.2, -0.2, 0],    # Left base
                [0.2, -0.2, 0]      # Right base
            )
            arrow.scale(0.4)
            arrow.set_fill(BLUE, opacity=1)
            arrow.set_stroke(width=0)

            # Position and rotate
            midpoint = (start_below + end_below) / 2
            arrow.move_to(midpoint)
            arrow.rotate(angle - np.pi / 3, about_point=arrow.get_center())

            uniform_field_lines.add(VGroup(line_below, arrow))

        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in uniform_field_lines[22:44]], lag_ratio=0.05),
            run_time=2
        )
        self.wait(7.5)



        # Highlight uniform field regions for infinite plates
        uniform_region_1 = Circle(radius=0.8, color=YELLOW, stroke_color=YELLOW).set_opacity(0.2)
        uniform_region_1.move_to(np.array([-2, 0, 0]))
        
        uniform_region_2 = Circle(radius=0.8, color=YELLOW, stroke_color=YELLOW).set_opacity(0.2)
        uniform_region_2.move_to(np.array([2, 0, 0]))
        
        uniform_field_text = TexText("Uniform electric field", font_size=32)
        uniform_rectangle = SurroundingRectangle(uniform_field_text,buff=0.2).set_color('#222222').set_opacity(0.75)
        # uniform_field_text.next_to(uniform_region_1, UP)

        self.play(
            FadeIn(uniform_region_1),
            FadeIn(uniform_region_2),
        )
        self.wait(7)
        self.play(
            FadeOut(uniform_region_1),
            FadeOut(uniform_region_2),
            FadeIn(uniform_rectangle),
            FadeInByLetter(uniform_field_text)
        )
        self.wait(2)
        self.wait(6)
        # self.play(*[UnDrawBorderThenFadeFill(line) for line in uniform_field_lines[0:22]],*[UnDrawBorderThenFadeFill(line) for line in uniform_field_lines[44:66]])
        self.wait(10)
        only_valid_text = TexText("Only valid for evenly charged plates", font_size=26).next_to(uniform_field_text,DOWN)
        self.play(FadeInByLetter(only_valid_text))
        self.wait(29)
        self.play(FadeOutByLetter(only_valid_text))

        const_E_text = TexText(r"$\vec{E} = E \hat{r}$", font_size=42).shift(0.9*UP)
        const_E_rectangle = SurroundingRectangle(const_E_text,buff=0.2).set_color('#222222').set_opacity(0.75)
        if_curious_text1 = TexText(r"where $E$ is \\ constant", font_size=32).next_to(const_E_text,DOWN,buff=0.5)

        if_curious_text2 = TexText(r"where $E = \frac{\sigma}{\varepsilon_0}$ \\ is constant", font_size=32).next_to(const_E_text,DOWN,buff=0.5)
        gauss_text = TexText(r"(Gauss, 1835)", font_size=28).next_to(if_curious_text2,DOWN,buff=0.2)
        curious_text_rectangle = SurroundingRectangle(VGroup(if_curious_text2,gauss_text), buff = 0.2).set_color('#222222').set_opacity(0.75)
        sigma_text = TexText(r"($\sigma$: charge density of each plate)", font_size=28).shift(2.2*DOWN)
        self.play(ReplacementTransform(uniform_rectangle,const_E_rectangle),ReplacementTransform(uniform_field_text,const_E_text))
        self.play(FadeIn(curious_text_rectangle),FadeInByLetter(if_curious_text1))
        # Return to finite plates to compare
        self.wait(10)
        self.play(ReplacementTransform(if_curious_text1,if_curious_text2),FadeInByLetter(gauss_text))
        self.play(FadeInByLetter(sigma_text))
        # Top (positive) plate
        pos_plate = Rectangle(
            width=line_length,
            height=plate_height,
            fill_color=RED_E,
            fill_opacity=0.8,
            stroke_width=0
        ).move_to(np.array([0, offset, 0]))

        # Plus symbols for top plate
        pos_symbols = VGroup()
        for x in np.linspace(wire_start + 0.3, wire_end - 0.3, 8):
            plus = Tex("+", color=WHITE).scale(0.6).move_to(np.array([x, offset, 0]))
            pos_symbols.add(plus)

        # Bottom (negative) plate
        neg_plate = Rectangle(
            width=line_length,
            height=plate_height,
            fill_color=BLUE_E,
            fill_opacity=0.8,
            stroke_width=0
        ).move_to(np.array([0, -offset, 0]))

        # Minus symbols for bottom plate
        neg_symbols = VGroup()
        for x in np.linspace(wire_start + 0.3, wire_end - 0.3, 8):
            minus = Tex("-", color=WHITE).scale(0.8).move_to(np.array([x, -offset, 0]))
            neg_symbols.add(minus)

        # # Generate field lines for finite plates
        # charges_pos = generate_discrete_line_charge(wire_start, wire_end, y_offset=offset, total_charge=1.0, num_points=60)
        # charges_neg = generate_discrete_line_charge(wire_start, wire_end, y_offset=-offset, total_charge=-1.0, num_points=60)
        # charges = charges_pos + charges_neg

        self.wait(24)

        self.play(
            *[UnDrawBorderThenFadeFill(line) for line in uniform_field_lines[22:44]],
            ReplacementTransform(infinite_pos_plate, pos_plate),
            ReplacementTransform(infinite_neg_plate, neg_plate),
            ReplacementTransform(infinite_plus_symbols, pos_symbols),
            ReplacementTransform(infinite_minus_symbols, neg_symbols),
            ReplacementTransform(infinite_text,plate_text),
            FadeOut(const_E_rectangle),
            FadeOutByLetter(const_E_text),
            FadeOut(curious_text_rectangle),
            FadeOutByLetter(if_curious_text2),
            FadeOutByLetter(gauss_text),
            FadeOutByLetter(sigma_text)
        )



        field_lines = VGroup()
        epsilon = 0.2
        
        # Lines from positive plate (above and below)
        for x in np.linspace(wire_start + 0.2, wire_end - 0.2, 10):
            # Above positive plate
            start_point_above = np.array([x, offset + epsilon, 0])
            points_above = create_field_line_from_point(start_point_above, charges)
            if len(points_above) > 3:
                field_lines.add(create_field_line_mobject(points_above))

            # Below positive plate
            start_point_below = np.array([x, offset - epsilon, 0])
            points_below = create_field_line_from_point(start_point_below, charges)
            if len(points_below) > 3:
                field_lines.add(create_field_line_mobject(points_below))

            # Below negative plate
            start_point_below_neg = np.array([x, -offset - epsilon, 0])
            points_below_neg = create_field_line_from_point(start_point_below_neg, charges, backward=True)
            if len(points_below_neg) > 3:
                field_lines.add(create_field_line_mobject(points_below_neg, reverse_arrows=True))
            
            # Above negative plate
            start_point_above_neg = np.array([x, -offset + epsilon, 0])
            points_above_neg = create_field_line_from_point(start_point_above_neg, charges, backward=True)
            if len(points_above_neg) > 3:
                field_lines.add(create_field_line_mobject(points_above_neg, reverse_arrows=True))
        

        # Redraw finite plate field lines
        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in field_lines], lag_ratio=0.05),
            run_time=3
        )
        self.wait(3)
        # Show non-uniform field regions again
        self.play(FadeIn(strong_field_region))
        self.wait(2)
        approx_uniform_text = TexText(r'Approximately \\ uniform field',font_size=26)
        approx_uniform_text_2 = TexText(r'$\vec{E} \approx E \hat{r}$, where \\ $E$ is constant',font_size=26)
        self.play(FadeInByLetter(approx_uniform_text))
        self.wait(8)
        self.play(ReplacementTransform(approx_uniform_text,approx_uniform_text_2))
        # self.play(FadeIn(weak_field_region), FadeInByLetter(weak_field_text))
        self.wait(4)

        self.play(FadeOutByLetter(approx_uniform_text_2),FadeOut(strong_field_region))
        self.wait(21)
        iron_rectangle = Rectangle(height=2.8,width=5).set_color(GREY_C).set_opacity(0.5)
        iron_text = TexText(r'Iron',font_size = 24).shift(1.2*UP+2.2*LEFT)
        self.play(FadeIn(iron_rectangle),FadeInByLetter(iron_text))
        self.wait(2)
        E_iron_text = TexText(r'$\vec{E}_{\text{Iron}} = \frac{1}{\varepsilon_{\text{Iron}}} \vec{E}_{\text{vacuum}}$',font_size=32)
        E_iron_text2 = TexText(r'(where $\varepsilon_{\text{Iron}}$ is the permittivity of iron)',font_size=26).next_to(E_iron_text,DOWN)

        self.play(FadeInByLetter(E_iron_text),FadeInByLetter(E_iron_text2))
        self.wait(3)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')
        self.wait(1)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 02 s.mp3')

        # Final cleanup
        self.play(
            *[UnDrawBorderThenFadeFill(line) for line in field_lines],
            UnDrawBorderThenFadeFill(pos_plate),
            UnDrawBorderThenFadeFill(neg_plate),
            *[FadeOut(plus) for plus in pos_symbols],
            *[FadeOut(minus) for minus in neg_symbols],
            FadeOutByLetter(E_iron_text),
            FadeOutByLetter(E_iron_text2),
            FadeOut(iron_rectangle),
            FadeOutByLetter(iron_text),
            run_time=1.5
        )
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.wait(1)




class EField5(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        # self.add_sound(sound_file = '/path/to/your/audio/efield_6_summary.mp3')
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_3_Electric_Fields/audio_revamp/EField6.mp3')
        
        # Enhanced summary title with gradient and shadow effect
        summarytext = TexText(r"Summary", font_size=52).set_color_by_gradient(YELLOW, GOLD).shift(3*UP)
        
        # Enhanced summary lines with gradient coloring and visual emphasis
        summary_lines = [
            TexText(r"1. Electric field: force per unit test charge.", font_size=32).set_color_by_gradient(WHITE,MAROON_A),
            TexText(r"2. $\vec{E} = \frac{\vec{F}}{Q_{\text{test}}}$", font_size=32).set_color_by_gradient(WHITE,MAROON_A),
            TexText(r"3. Point charge field: $\vec{E} = \frac{1}{4\pi\varepsilon_0} \frac{Q}{r^2} \hat{r}$", font_size=32).set_color_by_gradient(WHITE,MAROON_A),
            TexText(r"4. Electric fields from multiple points sum vectorially", font_size=32).set_color_by_gradient(WHITE,MAROON_A),
            TexText(r"5. Field lines show the direction of force on a positive test charge", font_size=32).set_color_by_gradient(WHITE,MAROON_A),
            TexText(r"6. Denser field lines indicate a stronger field", font_size=32).set_color_by_gradient(WHITE,MAROON_A),
            TexText(r"7. Field lines are useful for predicting the field of continuous charged systems", font_size=32).set_color_by_gradient(WHITE,MAROON_A),
            TexText(r"8. The field between a parallel plate capacitor is approximately uniform", font_size=32).set_color_by_gradient(WHITE,MAROON_A),
            TexText(r"9. $\vec{E}_{\text{medium}} = \frac{1}{\varepsilon_{\text{medium}}} \vec{E}_{\text{vacuum}}$", font_size=32).set_color_by_gradient(WHITE,MAROON_A),
        ]
        
        # Position summary lines
        summary_lines[0].next_to(summarytext, DOWN, buff=0.8).shift(2*LEFT)
        for i in range(1, len(summary_lines)):
            summary_lines[i].next_to(summary_lines[i-1], DOWN, buff=0.3)
            summary_lines[i].align_to(summary_lines[0], LEFT)

        # Animate summary
        self.play(FadeInByLetter(summarytext))
        self.wait(2)
        
        # Animate each summary point with appropriate timing
        self.play(FadeInByLetter(summary_lines[0]))
        self.wait(9)
        
        self.play(FadeInByLetter(summary_lines[1]))
        self.wait(4)
        
        self.play(FadeInByLetter(summary_lines[2]))
        self.wait(8.5)
        
        self.play(FadeInByLetter(summary_lines[3]))
        self.wait(4.5)
        
        self.play(FadeInByLetter(summary_lines[4]))
        self.wait(12)
        
        self.play(FadeInByLetter(summary_lines[5]))
        self.wait(2)
        # Fade out first 6 points to make room for the last 3
        self.play(
            FadeOutByLetter(summary_lines[0]),
            FadeOutByLetter(summary_lines[1]),
            FadeOutByLetter(summary_lines[2]),
            FadeOutByLetter(summary_lines[3]),
            FadeOutByLetter(summary_lines[4]),
            FadeOutByLetter(summary_lines[5])
        )
        
        # Reposition the last 3 points to start from the top
        summary_lines[6].next_to(summarytext, DOWN, buff=0.8).shift(0.3*RIGHT)
        summary_lines[7].next_to(summary_lines[6], DOWN, buff=0.3).align_to(summary_lines[6], LEFT)
        summary_lines[8].next_to(summary_lines[7], DOWN, buff=0.3).align_to(summary_lines[6], LEFT)
        
        # Animate the last 3 points
        self.play(FadeInByLetter(summary_lines[6]))
        self.wait(4)
        self.play(FadeInByLetter(summary_lines[7]))
        self.wait(8)
        self.play(FadeInByLetter(summary_lines[8]))
        self.wait(45)
        
        # Enhanced next lecture teaser with matching theme
        Nexttimetext2 = TexText(r"Electric Potential", font_size=52).set_color_by_gradient(YELLOW, GOLD).to_edge(BOTTOM).shift(DOWN*1.75)
        Nexttimetext1 = TexText(r"Next Lecture:", font_size=32).set_color_by_gradient(YELLOW, GOLD).next_to(Nexttimetext2, UP, aligned_edge=LEFT)
        
        self.play(FadeInByLetter(Nexttimetext1))
        self.wait(0.5)
        self.play(FadeInByLetter(Nexttimetext2))
        self.wait(6.5)
        
        # Enhanced fade out with consistent styling
        self.play(
            FadeOutByLetter(summarytext),
            FadeOutByLetter(summary_lines[6]),
            FadeOutByLetter(summary_lines[7]),
            FadeOutByLetter(summary_lines[8]),
            FadeOutByLetter(Nexttimetext1),
            FadeOutByLetter(Nexttimetext2)
        )
        self.wait(1)



class Thumbnail(InteractiveScene):
    def construct(self):
        # Basic image loading
        image = ImageMobject("/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_3_Electric_Fields/Image.png")
        
        # Scale and position the image
        image.scale(2)  # Make it 2x larger
        # image.shift(0.25*LEFT+0.5*DOWN)
        
        # You can also chain methods
        # image2 = ImageMobject("path/to/another/image.jpg").scale(0.5).shift(RIGHT * 3)
        
        Decipher_text2 = TexText(r"Electric Fields",font_size=140).shift(RIGHT*1.8+0.5*DOWN)
        Decipher_text1 = TexText(r'Basic Electricity III:',font_size=72).next_to(Decipher_text2,UP).shift(1.75*LEFT)
        underlay_rect = SurroundingRectangle(VGroup(Decipher_text2,Decipher_text1), fill_opacity=0.75, fill_color='#111111', color='#111111', buff=0.2)
        self.play(FadeIn(image),FadeIn(underlay_rect),FadeInByLetter(Decipher_text2),FadeInByLetter(Decipher_text1))
        self.wait(1)





class Thumbnail_final(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_3_Electric_Fields/audio_revamp/EField3.mp3')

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
        q4_tracker = ValueTracker(1.0)  # Test charge tracker

        # Create charges with labels - enhanced with glow effect
        q1_dot = always_redraw(
            lambda: GlowDot(radius=0.25, glow_factor=2.5, color=RED if q1_tracker.get_value() > 0 else BLUE, 
                          ).move_to(q1_pos).scale(4)
        )
        q2_dot = always_redraw(
            lambda: GlowDot(radius=0.25, glow_factor=2.5, color=RED if q2_tracker.get_value() > 0 else BLUE, 
                          ).move_to(q2_pos).scale(4)
        )
        q3_dot = always_redraw(
            lambda: GlowDot(radius=0.25, glow_factor=2.5, color=RED if q3_tracker.get_value() > 0 else BLUE, 
                          ).move_to(q3_pos).scale(4)
        )
        
        q1_label = Tex("Q_1", font_size=36, color=WHITE).move_to(q1_pos)
        q2_label = Tex("Q_2", font_size=36, color=WHITE).move_to(q2_pos)
        q3_label = Tex("Q_3", font_size=36, color=WHITE).move_to(q3_pos)

        initial_q1_dot = Circle(radius=0.25, fill_color=RED, fill_opacity=0.9, stroke_color=WHITE, stroke_width=2).move_to(q1_pos)
        initial_q2_dot = Circle(radius=0.25, fill_color=BLUE, fill_opacity=0.9, stroke_color=WHITE, stroke_width=2).move_to(q2_pos)
        initial_q3_dot = Circle(radius=0.25, fill_color=RED, fill_opacity=0.9, stroke_color=WHITE, stroke_width=2).move_to(q3_pos)

        # Draw charges
        self.play(
            DrawBorderThenFill(initial_q1_dot), DrawBorderThenFill(initial_q2_dot), DrawBorderThenFill(initial_q3_dot),
            FadeInByLetter(q1_label), FadeInByLetter(q2_label), FadeInByLetter(q3_label)
        )
        self.add(q1_dot, q2_dot, q3_dot,q1_label,q2_label,q3_label)
        self.remove(initial_q1_dot, initial_q2_dot, initial_q3_dot)
        self.wait(2)

        # Show charge values
        charge_labels = VGroup()
        label1 = always_redraw(
            lambda: TexText(f"$Q_1 = {q1_tracker.get_value():+.1f}$ C", font_size=28)
            .to_corner(UL).shift(DOWN * 0.2 + LEFT * 0.1)
            .set_color(RED if q1_tracker.get_value() > 0 else BLUE)
        )
        charge_labels.add(label1)
        label2 = always_redraw(
            lambda: TexText(f"$Q_2 = {q2_tracker.get_value():+.1f}$ C", font_size=28)
            .next_to(label1, DOWN)
            .set_color(RED if q2_tracker.get_value() > 0 else BLUE)
        )
        charge_labels.add(label2)
        label3 = always_redraw(
            lambda: TexText(f"$Q_3 = {q3_tracker.get_value():+.1f}$ C", font_size=28)
            .next_to(label2, DOWN)
            .set_color(RED if q3_tracker.get_value() > 0 else BLUE)
        )
        charge_labels.add(label3)

        initial_label1 = TexText(f"$Q_1 = {q1_tracker.get_value():+.1f}$ C", font_size=28).to_corner(UL).shift(DOWN * 0.2 + LEFT * 0.1).set_color(RED)
        initial_label2 = TexText(f"$Q_2 = {q2_tracker.get_value():+.1f}$ C", font_size=28).next_to(initial_label1, DOWN).set_color(BLUE)
        initial_label3 = TexText(f"$Q_3 = {q3_tracker.get_value():+.1f}$ C", font_size=28).next_to(initial_label2, DOWN).set_color(RED)

        self.play(FadeInByLetter(initial_label1), FadeInByLetter(initial_label2), FadeInByLetter(initial_label3))
        self.add(charge_labels)
        self.remove(initial_label1, initial_label2, initial_label3)
        self.wait(2)

        # Show superposition principle
        superposition_text = TexText(
            "Total field = Sum of individual fields",
            font_size=36,
            color=YELLOW
        ).to_edge(UP, buff=0.5)
        
        self.play(FadeInByLetter(superposition_text))
        self.wait(2)

        # Fade out grid
        self.play(FadeOut(grid))
        self.wait(1)

        # Enhanced field calculation with individual contributions
        def calculate_individual_fields(pos, q1_val, q2_val, q3_val):
            def single_charge_field(charge_pos, charge_val):
                r_vec = pos - charge_pos
                r_mag = np.linalg.norm(r_vec)
                if r_mag < 0.3:
                    return np.array([0, 0, 0])
                r_hat = r_vec / r_mag
                k_scaled = 1.2
                return k_scaled * charge_val / (r_mag**2) * r_hat
            
            field1 = single_charge_field(q1_pos, q1_val)
            field2 = single_charge_field(q2_pos, q2_val)
            field3 = single_charge_field(q3_pos, q3_val)
            total_field = field1 + field2 + field3
            
            return field1, field2, field3, total_field

        def get_rainbow_color(magnitude, max_mag=2.0):
            """Convert field magnitude to rainbow color"""
            # Normalize magnitude to 0-1 range
            normalized = np.clip(magnitude / max_mag, 0, 1)
            
            # Create rainbow gradient: Red -> Orange -> Yellow -> Green -> Blue -> Purple
            if normalized < 0.2:
                # Red to Orange
                t = normalized / 0.2
                return interpolate_color(RED, ORANGE, t)
            elif normalized < 0.4:
                # Orange to Yellow
                t = (normalized - 0.2) / 0.2
                return interpolate_color(ORANGE, YELLOW, t)
            elif normalized < 0.6:
                # Yellow to Green
                t = (normalized - 0.4) / 0.2
                return interpolate_color(YELLOW, GREEN, t)
            elif normalized < 0.8:
                # Green to Blue
                t = (normalized - 0.6) / 0.2
                return interpolate_color(GREEN, BLUE, t)
            else:
                # Blue to Purple
                t = (normalized - 0.8) / 0.2
                return interpolate_color(BLUE, PURPLE, t)

        def get_charge_color(charge_val, field_magnitude):
            """Get color based on charge type but with intensity based on field strength"""
            base_color = RED if charge_val > 0 else BLUE
            # Fade the base color based on field strength for nice blending
            alpha = np.clip(field_magnitude / 1.5, 0.3, 1.0)
            return interpolate_color(WHITE, base_color, alpha)

        def create_enhanced_field_arrows(q1_val, q2_val, q3_val):
            arrows = VGroup()
            for x in np.arange(-6, 6.1, 0.7):  # Slightly denser grid
                for y in np.arange(-4, 4.1, 0.7):
                    pos = np.array([x, y, 0])
                    if (np.linalg.norm(pos - q1_pos) < 0.35 or 
                        np.linalg.norm(pos - q2_pos) < 0.35 or 
                        np.linalg.norm(pos - q3_pos) < 0.35):
                        continue
                    
                    field1, field2, field3, total_field = calculate_individual_fields(
                        pos, q1_val, q2_val, q3_val
                    )
                    
                    magnitude = np.linalg.norm(total_field)
                    if magnitude > 0.01:
                        max_length = 0.4
                        min_length = 0.06
                        length = np.clip(magnitude * 0.3, min_length, max_length)
                        direction = total_field / magnitude
                        
                        # Get rainbow color based on field magnitude
                        arrow_color = get_rainbow_color(magnitude)
                        
                        # Create arrow with enhanced styling
                        arrow = Arrow(
                            pos,
                            pos + direction * length,
                            buff=0,
                            color=arrow_color,
                            stroke_width=8,  # Slightly thicker arrows
                            max_tip_length_to_length_ratio=0.35,  # Proportional arrow heads
                            # max_stroke_width_to_length_ratio=8
                        )
                        
                        # Add subtle glow effect for strong fields
                        if magnitude > 1.0:
                            arrow.set_stroke(width=8)
                        
                        arrows.add(arrow)
            return arrows

        # Create enhanced field visualization
        initial_field_arrows = create_enhanced_field_arrows(
            q1_tracker.get_value(),
            q2_tracker.get_value(),
            q3_tracker.get_value()
        )

        # Add a legend for the color scheme
        legend_title = Text("Field Strength", font_size=24, color=WHITE).to_corner(DR).shift(UP * 2.5)
        legend_arrows = VGroup()
        
        colors = [RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE]
        labels = ["Weak", "", "", "", "", "Strong"]
        
        for i, (color, label) in enumerate(zip(colors, labels)):
            legend_arrow = Arrow(
                ORIGIN, RIGHT * 0.3, 
                color=color, 
                stroke_width=3,
                max_tip_length_to_length_ratio=0.4
            ).scale(0.8)
            legend_arrow.next_to(legend_title, DOWN * (i + 1) * 0.4)
            legend_arrows.add(legend_arrow)
            
            if label:  # Only add text for "Weak" and "Strong"
                label_text = Text(label, font_size=18, color=color)
                label_text.next_to(legend_arrow, RIGHT, buff=0.1)
                legend_arrows.add(label_text)

        # Animate the enhanced field
        self.play(
            LaggedStart(*[GrowArrow(arrow) for arrow in initial_field_arrows], 
                        lag_ratio=0.03, run_time=4),
            FadeIn(legend_title),
            LaggedStart(*[FadeIn(obj) for obj in legend_arrows], 
                        lag_ratio=0.1, run_time=2)
        )
        
        self.remove(q1_label,q2_label,q3_label,charge_labels, superposition_text, legend_title, legend_arrows)
        Decipher_text2 = TexText(r"Electric Fields",font_size=240).shift(2.5*DOWN)
        Decipher_text1 = TexText(r'Basic Electricity III:',font_size=72).next_to(Decipher_text2,UP).shift(1.25*LEFT)
        underlay_rect = SurroundingRectangle(VGroup(Decipher_text2,Decipher_text1), fill_opacity=0.75, fill_color='#111111', color='#111111', buff=0.2)
        self.play(FadeInByLetter(Decipher_text2))


        self.wait(3)


