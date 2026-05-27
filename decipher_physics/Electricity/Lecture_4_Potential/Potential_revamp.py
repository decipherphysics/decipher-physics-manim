from manimlib import *
from gtts import gTTS
from contextlib import contextmanager
from pydub import AudioSegment
import numpy as np
from matplotlib import cm
import matplotlib.pyplot as plt
from scipy.integrate import odeint


class IntroScene(InteractiveScene):
    def construct(self):
        # self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 04 s.mp3')


        # best_view_text_1 = TexText("Tips for focus:",font_size=72).shift(UP*3.4).set_color(GREY_B)
        # # best_view_text_2 = TexText("experience",font_size=72).next_to(best_view_text_1,DOWN).set_color(GREY_B)


        # # Create Phone
        # phone1 = Rectangle(width=1.3,height=1.95,stroke_color=GREY_C)
        # phone2 = RoundedRectangle(width = 1.43,height = 2.47,stroke_color=GREY_C)
        # phone3 = Line(start = (-0.13,0,0), end = (0.13,0,0),stroke_color=GREY_C).shift(1.105*UP)
        # phone4 = Circle(radius=0.065,stroke_color=GREY_C).shift(1.105*DOWN)
        # phone_1 = VGroup(phone1,phone2,phone3,phone4).scale(0.8)

        # phone10 = Annulus(inner_radius = 1.5, outer_radius = 1.8, fill_opacity = 1, fill_color = GREY_C)
        # phone11 = Line(start = (-1.2,1.2,0), end = (1.2,-1.2,0),stroke_width=30,stroke_color = GREY_C)
        # phone_2 = VGroup(phone10,phone11).scale(0.8)
        # arc1 = Arc(start_angle = -PI/8,angle = PI/4,stroke_color=GREY_C,stroke_width = 10)
        # arc2 = Arc(start_angle = -PI/12,angle = PI/6,stroke_color=GREY_C,stroke_width = 10).shift(0.2*RIGHT)
        # arc3 = Arc(start_angle = -9*PI/8,angle = PI/4,stroke_color=GREY_C,stroke_width = 10)
        # arc4 = Arc(start_angle = -13*PI/12,angle = PI/6,stroke_color=GREY_C,stroke_width = 10).shift(0.2*LEFT)
        # phone_3 = VGroup(arc1,arc2,arc3,arc4).scale(0.8)
        # phone_text = TexText(r"Switch off",font_size=48,color=GREY_C).next_to(phone_2,DOWN).set_color(GREY_C)
        # phone_text_2 = TexText(r"distractions",font_size=48,color=GREY_C).next_to(phone_text,DOWN).set_color(GREY_C)
        # phone_1.shift(4.5*LEFT)
        # phone_2.shift(4.5*LEFT)
        # phone_3.shift(4.5*LEFT)
        # phone_text.shift(4.5*LEFT)
        # phone_text_2.shift(4.5*LEFT)

        # # FullScreen
        # fs1 = Rectangle(width=1.2,height=1.2,stroke_color=GREY_C, stroke_width=8,fill_opacity=1.0)
        # fs2 = Rectangle(width=2.88,height=1.62,stroke_color=GREY_C, stroke_width=12).shift(UP*0.5+RIGHT*1)
        # fs3 = Arrow(start = (0,0,0),end = (1.5,0.375,0),stroke_color = GREY_C,stroke_width=12).shift(0.7*RIGHT+0.5*UP)
        # fs = VGroup(fs1,fs2,fs3).shift(0.7*LEFT+0.4*DOWN)
        # FullScreen_text = TexText(r"View in full screen",font_size=48,color=GREY_C).next_to(fs,DOWN).set_color(GREY_C).shift(0.7*DOWN)

        # #Take Notes
        # notes1 = Rectangle(width=2,height=2.6,stroke_color=GREY_C, stroke_width=12)
        # notes2 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10).shift(UP*0.9)
        # notes3 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10).shift(UP*0.6)
        # notes4 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10).shift(UP*0.3)
        # notes5 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10)
        # notes6 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10).shift(DOWN*0.3)
        # notes7 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10).shift(DOWN*0.6)
        # notes8 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10).shift(DOWN*0.9)
        # notes_1 = VGroup(notes1,notes2,notes3,notes4,notes5,notes6,notes7,notes8)
        # notes9 = Rectangle(width=0.16,height=1,stroke_color=GREY_C, stroke_width=4)
        # notes10 = Triangle(radius=0.1,start_angle = 3*PI/2,stroke_color=GREY_C, stroke_width=4,fill_opacity=1).shift(0.55*DOWN)
        # notes_2 = VGroup(notes9,notes10)
        # notes_2.shift(RIGHT*1.3).scale(1.5)
        # notes_1.shift(RIGHT*5)
        # notes_2.shift(RIGHT*5)
        # notes_text_1 = TexText(r"Pause and",font_size=48,color=GREY_C).next_to(notes_1,DOWN).set_color(GREY_C)
        # notes_text_2 = TexText(r"take notes",font_size=48,color=GREY_C).next_to(notes_text_1,DOWN).set_color(GREY_C)
        # timestamp_text = TexText(r"Studying for exams? Check the pinned comment for timestamps showing what's essential for your exam board.",font_size=32,color=GREY_C).to_edge(DOWN,buff=0.3).set_color(GREY_C)
        
        # self.play(FadeIn(best_view_text_1),FadeIn(phone_1),FadeIn(phone_2),FadeIn(phone_3),FadeIn(phone_text),FadeIn(phone_text_2),FadeIn(fs),FadeIn(FullScreen_text),FadeIn(notes_1),FadeIn(notes_2),FadeIn(notes_text_1),FadeIn(notes_text_2),run_time=1)
        # # self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 04 s.mp3')        
        # # self.play(FadeInByLetter(timestamp_text))
        # # self.wait(1)

        decipher_text_1 = TexText(r"DECIPHER PHYSICS",font_size=40,color=WHITE).to_edge(DOWN,buff=0.3).set_color(WHITE)
        decipher_text_2 = TexText(r"Weekly physics lectures",font_size=32,color=GREY_C).to_edge(DOWN,buff=0.3).set_color(GREY_C)
        # # self.play(FadeInByLetter(decipher_text_1),FadeInByLetter(decipher_text_2))
        # self.wait(1.5)
        # self.play(FadeOut(best_view_text_1),FadeOut(phone_1),FadeOut(phone_2),FadeOut(phone_3),FadeOut(phone_text),FadeOut(phone_text_2),FadeOut(fs),FadeOut(FullScreen_text),FadeOut(notes_1),FadeOut(notes_2),FadeOut(notes_text_1),FadeOut(notes_text_2))
        # # self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')        
        # # self.wait(1)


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
        self.play(FadeInByLetter(title_text),FadeInByLetter(subtitle_text))  # ⏱️ t = 0:00.00
        self.wait(1)  # ⏱️ t = 0:01.00
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')
        self.play(FadeOut(title_text),FadeOut(subtitle_text),FadeOut(new_path),run_time=1)  # ⏱️ t = 0:02.00


# class IntroScene(InteractiveScene):
#     def construct(self):
#         self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 04 s.mp3')


#         best_view_text_1 = TexText("Recommended for best learning",font_size=72).shift(UP*3.4).set_color(GREY_B)
#         best_view_text_2 = TexText("experience",font_size=72).next_to(best_view_text_1,DOWN).set_color(GREY_B)

#         self.play(FadeInByLetter(best_view_text_1),FadeInByLetter(best_view_text_2))  # ⏱️ t = 0:00.00

#         # Create Phone
#         phone1 = Rectangle(width=1.3,height=1.95,stroke_color=GREY_C)
#         phone2 = RoundedRectangle(width = 1.43,height = 2.47,stroke_color=GREY_C)
#         phone3 = Line(start = (-0.13,0,0), end = (0.13,0,0),stroke_color=GREY_C).shift(1.105*UP)
#         phone4 = Circle(radius=0.065,stroke_color=GREY_C).shift(1.105*DOWN)
#         phone_1 = VGroup(phone1,phone2,phone3,phone4).scale(0.8)

#         phone10 = Annulus(inner_radius = 1.5, outer_radius = 1.8, fill_opacity = 1, fill_color = GREY_C)
#         phone11 = Line(start = (-1.2,1.2,0), end = (1.2,-1.2,0),stroke_width=30,stroke_color = GREY_C)
#         phone_2 = VGroup(phone10,phone11).scale(0.8)
#         arc1 = Arc(start_angle = -PI/8,angle = PI/4,stroke_color=GREY_C,stroke_width = 10)
#         arc2 = Arc(start_angle = -PI/12,angle = PI/6,stroke_color=GREY_C,stroke_width = 10).shift(0.2*RIGHT)
#         arc3 = Arc(start_angle = -9*PI/8,angle = PI/4,stroke_color=GREY_C,stroke_width = 10)
#         arc4 = Arc(start_angle = -13*PI/12,angle = PI/6,stroke_color=GREY_C,stroke_width = 10).shift(0.2*LEFT)
#         phone_3 = VGroup(arc1,arc2,arc3,arc4).scale(0.8)
#         phone_text = TexText(r"Switch off",font_size=48,color=GREY_C).next_to(phone_2,DOWN).set_color(GREY_C)
#         phone_text_2 = TexText(r"distractions",font_size=48,color=GREY_C).next_to(phone_text,DOWN).set_color(GREY_C)
#         phone_1.shift(4.5*LEFT)
#         phone_2.shift(4.5*LEFT)
#         phone_3.shift(4.5*LEFT)
#         phone_text.shift(4.5*LEFT)
#         phone_text_2.shift(4.5*LEFT)
#         self.play(DrawBorderThenFill(phone_1),DrawBorderThenFill(phone_2),DrawBorderThenFill(phone_3),FadeInByLetter(phone_text),FadeInByLetter(phone_text_2),run_time=1)  # ⏱️ t = 0:01.00

#         # FullScreen
#         fs1 = Rectangle(width=1.2,height=1.2,stroke_color=GREY_C, stroke_width=8,fill_opacity=1.0)
#         fs2 = Rectangle(width=2.88,height=1.62,stroke_color=GREY_C, stroke_width=12).shift(UP*0.5+RIGHT*1)
#         fs3 = Arrow(start = (0,0,0),end = (1.5,0.375,0),stroke_color = GREY_C,stroke_width=12).shift(0.7*RIGHT+0.5*UP)
#         fs = VGroup(fs1,fs2,fs3).shift(0.7*LEFT+0.4*DOWN)
#         FullScreen_text = TexText(r"View in full screen",font_size=48,color=GREY_C).next_to(fs,DOWN).set_color(GREY_C).shift(0.7*DOWN)
#         self.play(DrawBorderThenFill(fs),FadeInByLetter(FullScreen_text),run_time=1)  # ⏱️ t = 0:02.00

#         #Take Notes
#         notes1 = Rectangle(width=2,height=2.6,stroke_color=GREY_C, stroke_width=12)
#         notes2 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10).shift(UP*0.9)
#         notes3 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10).shift(UP*0.6)
#         notes4 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10).shift(UP*0.3)
#         notes5 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10)
#         notes6 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10).shift(DOWN*0.3)
#         notes7 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10).shift(DOWN*0.6)
#         notes8 = Line(start = (-0.8,0,0), end = (0.8,0,0),stroke_color=GREY_C,stroke_width=10).shift(DOWN*0.9)
#         notes_1 = VGroup(notes1,notes2,notes3,notes4,notes5,notes6,notes7,notes8)
#         notes9 = Rectangle(width=0.16,height=1,stroke_color=GREY_C, stroke_width=4)
#         notes10 = Triangle(radius=0.1,start_angle = 3*PI/2,stroke_color=GREY_C, stroke_width=4,fill_opacity=1).shift(0.55*DOWN)
#         notes_2 = VGroup(notes9,notes10)
#         notes_2.shift(RIGHT*1.3).scale(1.5)
#         notes_1.shift(RIGHT*5)
#         notes_2.shift(RIGHT*5)
#         notes_text_1 = TexText(r"Pause and",font_size=48,color=GREY_C).next_to(notes_1,DOWN).set_color(GREY_C)
#         notes_text_2 = TexText(r"take notes",font_size=48,color=GREY_C).next_to(notes_text_1,DOWN).set_color(GREY_C)
#         timestamp_text = TexText(r"Studying for exams? Check the pinned comment for timestamps showing what's essential for your exam board.",font_size=32,color=GREY_C).to_edge(DOWN,buff=0.3).set_color(GREY_C)
#         self.play(DrawBorderThenFill(notes_1),DrawBorderThenFill(notes_2),FadeInByLetter(notes_text_1),FadeInByLetter(notes_text_2),run_time=1)  # ⏱️ t = 0:03.00
#         self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 04 s.mp3')        
#         # self.play(FadeInByLetter(timestamp_text))
#         self.wait(2)  # ⏱️ t = 0:04.00
#         self.play(UnDrawBorderThenFadeFill(best_view_text_1),UnDrawBorderThenFadeFill(best_view_text_2),UnDrawBorderThenFadeFill(phone_1),UnDrawBorderThenFadeFill(phone_2),UnDrawBorderThenFadeFill(phone_3),UnDrawBorderThenFadeFill(phone_text),UnDrawBorderThenFadeFill(phone_text_2),UnDrawBorderThenFadeFill(fs),UnDrawBorderThenFadeFill(FullScreen_text),UnDrawBorderThenFadeFill(notes_1),UnDrawBorderThenFadeFill(notes_2),UnDrawBorderThenFadeFill(notes_text_1),UnDrawBorderThenFadeFill(notes_text_2))  # ⏱️ t = 0:06.00
#         # self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')        
#         self.wait(1)  # ⏱️ t = 0:07.00


class ElectricPotential1(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        # self.add_sound(sound_file = '/path/to/your/audio/electric_potential_1.mp3')
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_4_Potential/audio_revamp/Electric_Potential_revamp_1.mp3')

        self.wait(1)  # ⏱️ t = 0:00.00
        
        # 1. Quick recap - electric field visualization
        recap_text = TexText(
            "Electric fields",
            font_size=48,
            color=YELLOW
        ).to_edge(UP, buff=1)
        recap_text.set_color_by_gradient(BLUE, GREEN)
        recap_rectangle = SurroundingRectangle(recap_text, color=BLACK, fill_opacity=0.5, fill_color=BLACK, buff=0.1)
        
        self.play(FadeInByLetter(recap_text))  # ⏱️ t = 0:01.00
        self.wait(2)  # ⏱️ t = 0:02.00
        
        # Create source charge
        source_charge_pos = np.array([-3, 0, 0])
        source_charge = Dot(source_charge_pos, radius=0.4, fill_color=RED_E)
        source_label = Tex(r"+Q_1", font_size=36, color=WHITE).move_to(source_charge_pos)
        source_label.set_color_by_gradient(GOLD, WHITE)
        
        # Create test charge
        test_charge_pos = np.array([2, 0, 0])
        test_charge = Dot(test_charge_pos, radius=0.3, fill_color=BLUE_E)
        test_label = Tex(r"+Q_2", font_size=28, color=WHITE).move_to(test_charge_pos)
        
        # Show charges
        self.play(
            DrawBorderThenFill(source_charge),
            DrawBorderThenFill(test_charge),
            FadeIn(source_label),
            FadeIn(test_label)
        )  # ⏱️ t = 0:04.00
        self.wait(1)  # ⏱️ t = 0:05.00
        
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
                
                if np.linalg.norm(field) < 0.003:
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
            line.set_stroke(width=2)
            line.set_color_by_gradient(TEAL_E, BLUE_B)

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
                    arrow.set_fill(WHITE, opacity=1).set_color(TEAL_E)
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
        )  # ⏱️ t = 0:06.00
        self.wait(5)  # ⏱️ t = 0:08.00
        
        # 2. Force visualization
        force_arrow = Arrow(
            start=test_charge_pos+ np.array([0.1, 0, 0]),
            end=test_charge_pos + np.array([1.5, 0, 0]),
            color=RED,
            stroke_width=6,
            max_tip_length_to_length_ratio=0.3
        )
        force_label = Tex(r"\vec{F}_{\text{C}}", font_size=28, color=RED).set_color_by_gradient(RED, ORANGE).next_to(force_arrow, UP)
        
        self.play(
            DrawBorderThenFill(force_arrow),
            FadeIn(force_label)
        )  # ⏱️ t = 0:13.00
        self.wait(6)  # ⏱️ t = 0:14.00
        
        # 3. Clear and transition to energy question
            # FadeOut(recap_rectangle),
        self.play(
            UnDrawBorderThenFadeFill(force_arrow),
            FadeOut(force_label),
            FadeOutByLetter(recap_text),
            run_time=1
        )  # ⏱️ t = 0:20.00
        
        # 4. Energy question - moving charge against field
        energy_text = TexText(
            "How do we move a charge against the electric field?",
            font_size=42,
            color=YELLOW
        ).to_edge(UP, buff=1)
        energy_text.set_color_by_gradient(YELLOW, ORANGE)
        energy_rectangle = SurroundingRectangle(energy_text, color=BLACK, fill_opacity=0.5, fill_color=BLACK, buff=0.1)
        
        # self.wait(3)
        
        # Show pushing force against electric force
        push_arrow = Arrow(
            start=test_charge_pos + np.array([-0.1, 0, 0]),
            end=test_charge_pos + np.array([-1.5, 0, 0]),
            color=GREEN,
            stroke_width=6,
        )
        push_label = Tex(r"\vec{F}_{\text{external}}", font_size=28, color=GREEN).next_to(push_arrow, DOWN)
        push_label.set_color_by_gradient(GREEN, TEAL_E)
        
        electric_force_arrow = Arrow(
            start=test_charge_pos + np.array([0.1, 0, 0]),
            end=test_charge_pos + np.array([1.5, 0, 0]),
            color=RED,
            stroke_width=6,
        )
        electric_force_label = Tex(r"\vec{F}_{\text{C}}", font_size=28, color=RED).next_to(electric_force_arrow, UP)
        electric_force_label.set_color_by_gradient(RED, ORANGE)
        How_text = TexText(r"How did it get here\\in the first place?",font_size=32).next_to(test_charge_pos,DOWN,buff=0.5)
        How_text.set_color_by_gradient(WHITE, YELLOW)
        self.play(FadeInByLetter(How_text))  # ⏱️ t = 0:21.00
        self.wait(5.5)  # ⏱️ t = 0:22.00
        self.play(FadeOutByLetter(How_text))  # ⏱️ t = 0:27.50
        self.play(
            DrawBorderThenFill(electric_force_arrow),
            DrawBorderThenFill(push_arrow),
            FadeIn(electric_force_label),
            FadeIn(push_label)
        )  # ⏱️ t = 0:28.50
        self.wait(11)  # ⏱️ t = 0:29.50
        self.play(FadeOut(push_arrow),FadeOutByLetter(push_label),run_time=1.5)  # ⏱️ t = 0:40.50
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
        )  # ⏱️ t = 0:42.00
        self.wait(3)  # ⏱️ t = 0:45.00
        Kinetic_text = TexText(r"Kinetic energy",font_size=32).next_to(test_charge_pos,DOWN,buff=0.5).shift(1*RIGHT)
        Kinetic_text.set_color_by_gradient(WHITE, YELLOW)
        self.play(FadeInByLetter(Kinetic_text))  # ⏱️ t = 0:48.00
        self.wait(2)  # ⏱️ t = 0:49.00
        Question_text = TexText(r"Energy = ?",font_size=32).next_to(test_charge_pos,DOWN,buff=0.5).shift(1*RIGHT)
        Question_text.set_color_by_gradient(WHITE, YELLOW)
        self.play(ReplacementTransform(Kinetic_text,Question_text))  # ⏱️ t = 0:51.00

        self.wait(22.5)  # ⏱️ t = 0:52.00

        
        final_text2 = TexText(
            "Electric potential",
            font_size=56,
            color=GOLD
        )
        final_text2.set_color_by_gradient(TEAL, GREY_A)
        
        final_rectangle2 = SurroundingRectangle(final_text2, color=BLACK, fill_opacity=0.5, fill_color=BLACK, buff=0.1)
        self.play(*[UnDrawBorderThenFadeFill(line) for line in field_lines],UnDrawBorderThenFadeFill(source_charge),FadeOutByLetter(source_label),UnDrawBorderThenFadeFill(test_charge),FadeOutByLetter(test_label),UnDrawBorderThenFadeFill(electric_force_arrow),FadeOutByLetter(electric_force_label),FadeOutByLetter(Question_text))  # ⏱️ t = 1:14.50
            # FadeIn(final_rectangle1),
            # FadeInByLetter(final_text1),
            # FadeIn(final_rectangle2),
        self.play(
            FadeInByLetter(final_text2)
        )  # ⏱️ t = 1:15.50
        self.wait(2)  # ⏱️ t = 1:16.50
        
        # 12. Clear for next scene
        self.play(
            FadeOutByLetter(final_text2),
            run_time=1
        )  # ⏱️ t = 1:18.50
        self.wait(1)  # ⏱️ t = 1:19.50


class ElectricPotential2(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_4_Potential/audio_revamp/Electric_Potential_revamp_2.mp3')
        
        self.wait(1)  # ⏱️ t = 0:00.00
        
        # 1. Point charge system setup
        source_charge_pos = np.array([-3.0, 0.0, 0.0])
        source_charge = Dot(source_charge_pos, radius=0.4, fill_color=MAROON_D)
        source_label = Tex(r"Q_1", font_size=36, color=WHITE).move_to(source_charge_pos)
        
        test_charge_pos = np.array([2.0, 0.0, 0.0])
        test_charge = Dot(test_charge_pos, radius=0.3, fill_color=BLUE_E)
        test_label = Tex(r"Q_2", font_size=28, color=WHITE).move_to(test_charge_pos)
        # Placeholder to prevent NameError in downstream embed pipeline
        mass_label = VGroup()
        
        # Show charges
        self.play(
            DrawBorderThenFill(source_charge),
            FadeInByLetter(source_label)
        )  # ⏱️ t = 0:01.00
        self.wait(2)  # ⏱️ t = 0:02.00
        
        # Electric field functions
        def point_charge_field(pos, charge_pos, charge_val):
            r_vec = pos - charge_pos
            r_mag = np.linalg.norm(r_vec)
            if r_mag < 0.3:
                return np.array([0, 0, 0])
            r_hat = r_vec / r_mag
            k_scaled = 1.0
            return k_scaled * charge_val / (r_mag**2) * r_hat
        
        def create_field_line_from_point(start_point, charges, step_size=0.03, max_steps=400):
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
                
                if (abs(next_point[0]) > 8.5 or abs(next_point[1]) > 5):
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
        
        def create_field_line_mobject(points, arrow_interval=25, arrow_size=0.55):
            if len(points) < 2:
                return VGroup()
                
            line = VMobject()
            line.set_points_as_corners(points)
            line.set_stroke(BLUE, width=2.5)

            arrows = VGroup()
            for i in range(arrow_interval, len(points) - 1, arrow_interval):
                start = points[i]
                end = points[i + 1]
                direction = end - start
                if np.linalg.norm(direction) > 0:
                    angle = np.arctan2(direction[1], direction[0])
                    arrow = Polygon(
                        [0, 0.08, 0],
                        [-0.08, -0.08, 0],
                        [0.08, -0.08, 0]
                    )
                    arrow.scale(1.5 * arrow_size)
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
        
        for angle in np.linspace(0, 2*np.pi, 12, endpoint=False):
            start = source_charge_pos + 0.45 * np.array([np.cos(angle), np.sin(angle), 0])
            line_points = create_field_line_from_point(start, charges)
            if len(line_points) > 3:
                line_with_arrows = create_field_line_mobject(line_points)
                field_lines.add(line_with_arrows)
        
        # Show field lines
        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in field_lines], lag_ratio=0.05),
            run_time=2.5
        )  # ⏱️ t = 0:04.00
        self.wait(4)  # ⏱️ t = 0:06.50
        
        # Add test charge
        self.play(
            DrawBorderThenFill(test_charge),
            FadeInByLetter(test_label)
        )  # ⏱️ t = 0:10.50
        
        # Coulomb force arrow (initial + updater) shown as soon as Q2 appears
        def get_force_start_end_initial():
            pos = test_charge.get_center()
            r_vec = pos - source_charge_pos
            r_mag = np.linalg.norm(r_vec)
            if r_mag < 0.3:
                r_mag = 0.3
            r_hat = r_vec / r_mag
            start_pt = pos + 0.3 * r_hat  # start at edge of Q2 (radius ~ 0.3)
            mag = 1.0 / (r_mag ** 2)
            length = np.clip(1.2 * mag, 0.25, 1.2)
            end_pt = start_pt + length * r_hat
            return start_pt, end_pt


        def get_force_vec_at_initial(pos):
            r_vec = pos - source_charge_pos
            r_mag = np.linalg.norm(r_vec)
            # if r_mag < 0.3:
            #     return np.array([0.0, 0.0, 0.0])
            r_hat = r_vec / r_mag
            magnitude = 1.0 / (r_mag ** 2)
            length = np.clip(2.0 * magnitude, 0.4, 2.0)  # Increased magnitude and range
            return r_hat * magnitude *12

        force_arrow_initial = always_redraw(lambda: Arrow(
            start=test_charge.get_center() + 0.3 * (test_charge.get_center() - source_charge_pos) / np.linalg.norm(test_charge.get_center() - source_charge_pos),
            end=test_charge.get_center() + 0.3 * (test_charge.get_center() - source_charge_pos) / np.linalg.norm(test_charge.get_center() - source_charge_pos) + get_force_vec_at_initial(test_charge.get_center()),
            color=RED,
            stroke_width=6,
            buff=0,
            max_tip_length_to_length_ratio=0.25
        ))
        # Coulomb force label (moves with arrow)
        force_label_initial = always_redraw(
            lambda: Tex(r"\vec{F}_{\text{C}}", font_size=24).set_color(RED)
                .next_to(
                    force_arrow_initial.get_end(), UR, buff=0.08
                )
        )

        init_force_arrow = force_arrow_initial.copy()
        init_force_label = force_label_initial.copy()
        self.play(DrawBorderThenFill(init_force_arrow), FadeIn(init_force_label))  # ⏱️ t = 0:11.50
        self.add(force_arrow_initial, force_label_initial)
        self.remove(init_force_arrow, init_force_label)
        
        self.wait(6)  # ⏱️ t = 0:12.50
        
        # 2. Show freeze frame concept with refined pause/play control
        control_pos = np.array([0, 2.5, 0])
        pause_bar1 = Rectangle(width=0.10, height=0.36, fill_color=WHITE, fill_opacity=1)
        pause_bar2 = pause_bar1.copy().shift(RIGHT * 0.16)
        pause_icon = VGroup(pause_bar1, pause_bar2).move_to(control_pos)

        self.play(FadeIn(pause_icon))  # ⏱️ t = 0:18.50

        # Play triangle (pointing right, similar size to pause)
        play_triangle = Triangle(fill_color=WHITE, fill_opacity=1).scale(0.24).move_to(control_pos)
        play_triangle.rotate(-PI/2)
        play_icon = VGroup(play_triangle)
        self.wait(5)  # ⏱️ t = 0:19.50
        # Quick transform to play (under 1 second)
        self.play(ReplacementTransform(pause_icon, play_icon), run_time=0.4)  # ⏱️ t = 0:24.50

        # 3. Prepare motion path (will start after symbols appear)
        motion_points = []
        current_pos = test_charge_pos.copy()
        for i in range(30):
            motion_points.append(current_pos.copy())
            displacement = 0.05 + i * 0.008
            current_pos += np.array([displacement, 0, 0])
            if current_pos[0] > 5:
                break
        motion_path = VMobject().set_points_as_corners(motion_points)

        # ->>-
        def make_fast_forward_bar(color=GOLD):
            left_bar = Line(ORIGIN, RIGHT * 0.12, color=color, stroke_width=3)
            tri1 = Polygon([0, 0.07, 0], [0, -0.07, 0], [0.14, 0, 0]).shift(0.09*RIGHT).set_fill(color, 1).set_stroke(width=0)
            tri2 = tri1.copy().shift(RIGHT * 0.13)
            right_bar = Line(ORIGIN, RIGHT * 0.08, color=color, stroke_width=3).shift(RIGHT * 0.35)
            symbol = VGroup(left_bar, tri1, tri2, right_bar)
            return symbol

        # Initial non-updating versions to animate in (workaround for manimgl updater bug)
        init_ff = make_fast_forward_bar().move_to(test_charge.get_center() + 0.55 * DOWN)
        init_accel = TexText(r"$\vec{a}$", font_size=26).set_color(GOLD).next_to(init_ff, DOWN, buff=0.1)
        self.play(FadeIn(init_ff), FadeInByLetter(init_accel), run_time=0.3)  # ⏱️ t = 0:24.90

        # Updater-attached versions
        fast_forward = always_redraw(lambda: make_fast_forward_bar().move_to(test_charge.get_center() + 0.55 * DOWN))
        accel_label = always_redraw(lambda: TexText(r"$\vec{a}$", font_size=26, color=GOLD).next_to(fast_forward, DOWN, buff=0.1))
        self.add(fast_forward, accel_label)
        self.remove(init_ff, init_accel)

        # (force arrow already created above and persists through motion)

        # Now move the charge
        self.play(
            MoveAlongPath(test_charge, motion_path),
            MoveAlongPath(test_label, motion_path),
            run_time=3
        )  # ⏱️ t = 0:25.20
        pause_bar1b = Rectangle(width=0.10, height=0.36, fill_color=WHITE, fill_opacity=1)
        pause_bar2b = pause_bar1b.copy().shift(RIGHT * 0.16)
        pause_icon_back = VGroup(pause_bar1b, pause_bar2b).move_to(control_pos)

        # Create static snapshots of the updater-driven mobjects for proper fade (manimgl updater bug workaround)
        ff_static = make_fast_forward_bar().move_to(test_charge.get_center() + 0.55 * DOWN)
        accel_static = TexText(r"$\vec{a}$", font_size=26).set_color(GOLD).next_to(ff_static, DOWN, buff=0.1)
        self.add(ff_static, accel_static)
        self.remove(fast_forward, accel_label)

        # Immediately transform play -> pause and fade both snapshots simultaneously (keep force arrow visible)
        self.play(ReplacementTransform(play_icon, pause_icon_back), FadeOut(ff_static), FadeOut(accel_static), run_time=0.3)  # ⏱️ t = 0:28.20
        
        self.wait(1)  # ⏱️ t = 0:28.50
        


        # 4. Styled Newton's second law block
        newton_text = TexText("Newton's second law", font_size=28).next_to(test_charge, DOWN, buff=0.5)
        newton_text.set_color_by_gradient(BLUE, TEAL_E)
        fma_text = TexText(r"$\vec{F} = m\vec{a}$", font_size=36, color=YELLOW).next_to(newton_text, DOWN, buff=0.2)
        eq_group = VGroup(newton_text, fma_text)
        eq_bg = SurroundingRectangle(eq_group, color='#222222', fill_opacity=0.6, fill_color='#222222', buff=0.18)
        self.play(FadeInByLetter(newton_text), FadeInByLetter(fma_text))  # ⏱️ t = 0:29.50
        self.wait(15)  # ⏱️ t = 0:30.50
        
        # 5. Transform to a = F/m and show mass edge case
        a_text = TexText(r"$\vec{a} = \frac{\vec{F}}{m}$", font_size=36, color=GREEN).next_to(newton_text, DOWN, buff=0.2)
        self.play(ReplacementTransform(fma_text, a_text))  # ⏱️ t = 0:45.50
        self.wait(1)  # ⏱️ t = 0:46.50
        cond_text = TexText(r"if $m = 0$, $a \rightarrow \infty$", font_size=28).next_to(a_text, DOWN, buff=0.2)
        self.play(FadeInByLetter(cond_text))  # ⏱️ t = 0:47.50
        self.wait(3.5)  # ⏱️ t = 0:48.50
        cond_text2 = TexText(r"$m \neq 0$", font_size=28).move_to(cond_text)
        self.play(ReplacementTransform(cond_text, cond_text2))  # ⏱️ t = 0:52.00
        self.wait(9)  # ⏱️ t = 0:53.00
        self.play(newton_text.animate.shift(0.6 * DOWN), a_text.animate.shift(0.6 * DOWN), cond_text2.animate.shift(0.6 * DOWN))  # ⏱️ t = 1:02.00

        # 6. Brief gravitational force example
        g_arrow = Arrow(
            start=test_charge.get_center(),
            end=test_charge.get_center() + np.array([0, -1, 0]),
            color=PURPLE,
            stroke_width=4
        )
        g_label = TexText(r"Gravitational \\ force", font_size=24).next_to(g_arrow, LEFT, buff=0.2)
        g_eq = TexText(r"$\vec{F}_{g} = m\vec{g}$", font_size=28).next_to(g_label, DOWN, buff=0.1)
        self.play(GrowArrow(g_arrow), FadeInByLetter(g_label), FadeInByLetter(g_eq))  # ⏱️ t = 1:03.00
        self.wait(7)  # ⏱️ t = 1:04.00
        self.play(FadeOut(g_arrow), FadeOutByLetter(g_label), FadeOutByLetter(g_eq))  # ⏱️ t = 1:11.00
        self.wait(5)  # ⏱️ t = 1:12.00
        # Clean up and continue with KE
        self.play(
            FadeOutByLetter(newton_text),
            FadeOutByLetter(a_text),
            FadeOutByLetter(cond_text2),
        )  # ⏱️ t = 1:17.00
        self.wait(6)  # ⏱️ t = 1:18.00
        # Velocity indicator and kinetic energy stack
        v_ff2 = make_fast_forward_bar(color=YELLOW).move_to(test_charge.get_center() + 0.55 * DOWN)
        v_label2 = TexText(r"$\vec{v}$", font_size=26, color=YELLOW).next_to(v_ff2, DOWN, buff=0.1)
        ke_text2 = TexText(r"Kinetic \\ energy", font_size=24, color=GREEN).next_to(v_label2, DOWN, buff=0.12)
        ke_formula = TexText(r"$= \frac{1}{2} m |\vec{v}|^2$", font_size=24, color=GREEN).next_to(ke_text2, DOWN, buff=0.12)
        self.play(FadeIn(v_ff2), FadeInByLetter(v_label2))  # ⏱️ t = 1:24.00
        self.wait(3)  # ⏱️ t = 1:25.00
        self.play(FadeInByLetter(ke_text2), FadeInByLetter(ke_formula))  # ⏱️ t = 1:28.00
        self.wait(2)  # ⏱️ t = 1:29.00
        self.play(FadeOut(v_ff2), FadeOutByLetter(v_label2), FadeOutByLetter(ke_text2), FadeOutByLetter(ke_formula))  # ⏱️ t = 1:31.00
        
        # 7. Rewind animation - move charge back
        # Create << rewind icon (two left-pointing triangles)
        rewind_tri1 = Polygon([0.12, 0.12, 0], [0.12, -0.12, 0], [-0.12, 0.0, 0]).set_fill(WHITE, 1).set_stroke(width=0)
        rewind_tri2 = rewind_tri1.copy().shift(LEFT * 0.16)
        rewind_icon = VGroup(rewind_tri1, rewind_tri2).move_to(control_pos)
        
        # Create reverse motion path
        reverse_points = motion_points[::-1]  # Reverse the points
        reverse_path = VMobject().set_points_as_corners(reverse_points)
        
        self.play(ReplacementTransform(pause_icon_back, rewind_icon), run_time=0.2)  # ⏱️ t = 1:32.00
        self.play(
            MoveAlongPath(test_charge, reverse_path),
            MoveAlongPath(test_label, reverse_path),
            run_time=2
        )  # ⏱️ t = 1:32.20
        pause_bar1c = Rectangle(width=0.10, height=0.36, fill_color=WHITE, fill_opacity=1)
        pause_bar2c = pause_bar1c.copy().shift(RIGHT * 0.16)
        pause_icon_back2 = VGroup(pause_bar1c, pause_bar2c).move_to(control_pos)
        self.play(ReplacementTransform(rewind_icon, pause_icon_back2), run_time=0.2)  # ⏱️ t = 1:34.20
        
        # Energy question
        energy_question = TexText(r"Energy = ?", font_size=32, color=YELLOW).next_to(test_charge, DOWN)
        self.play(FadeInByLetter(energy_question))  # ⏱️ t = 1:34.40
        self.wait(6)  # ⏱️ t = 1:35.40
        
        # Potential energy concept
        pe_text = TexText("Electrical potential energy $U$", font_size=28, color=ORANGE).next_to(test_charge, DOWN).set_color_by_gradient(PURPLE,RED)
        pe_description = TexText(r"Energy a charge has due to its\\position in an electric field", font_size=20, color=ORANGE).next_to(pe_text, DOWN, buff=0.3)
        pe_description[24:32].set_color(GOLD)
        pe_description[36:50].set_color(YELLOW)
        pe_units = TexText("Units: Joules J", font_size=24, color=ORANGE).next_to(pe_description, DOWN, buff=0.2)
        
        self.play(ReplacementTransform(energy_question,pe_text))  # ⏱️ t = 1:41.40
        self.wait(6.6)  # ⏱️ t = 1:42.40
        self.play(FadeInByLetter(pe_description))  # ⏱️ t = 1:49.00
        self.wait(7)  # ⏱️ t = 1:50.00
        self.play(FadeInByLetter(pe_units))  # ⏱️ t = 1:57.00
        self.wait(3)  # ⏱️ t = 1:58.00
        
        # Fade out potential energy text
        self.play(
            FadeOutByLetter(pe_text),
            FadeOutByLetter(pe_description),
            FadeOutByLetter(pe_units)
        )  # ⏱️ t = 2:01.00
        self.wait(0.5)  # ⏱️ t = 2:02.00
        
        # Play again: move charge a bit (force arrow auto-updates), then pause
        play_triangle2 = Triangle(fill_color=WHITE, fill_opacity=1).scale(0.24).move_to(control_pos)
        play_triangle2.rotate(-PI/2)
        play_icon2 = VGroup(play_triangle2)
        self.play(ReplacementTransform(pause_icon_back2, play_icon2), run_time=0.3)  # ⏱️ t = 2:02.50
        # Small forward move
        current_pos_2 = test_charge.get_center().copy()
        forward_end_pos2 = current_pos_2 + np.array([2.0, 0.0, 0.0])
        forward_path2 = VMobject().set_points_as_corners([current_pos_2, forward_end_pos2])
        self.play(
            MoveAlongPath(test_charge, forward_path2),
            MoveAlongPath(test_label, forward_path2),
            run_time=1.5
        )  # ⏱️ t = 2:02.80
        pause_bar1d = Rectangle(width=0.10, height=0.36, fill_color=WHITE, fill_opacity=1)
        pause_bar2d = pause_bar1d.copy().shift(RIGHT * 0.16)
        pause_icon_back3 = VGroup(pause_bar1d, pause_bar2d).move_to(control_pos)
        self.play(ReplacementTransform(play_icon2, pause_icon_back3), run_time=0.3)  # ⏱️ t = 2:04.30
        self.wait(5.4)  # ⏱️ t = 2:04.60
        # KE up and PE down indicators
        ke_up = TexText(r"Kinetic energy $\uparrow$", font_size=26, color=GREEN).next_to(test_charge, DOWN, buff=0.5).set_color(GREEN)
        pe_down = TexText(r"Electrical potential energy $\downarrow$", font_size=24, color=ORANGE).next_to(ke_up, DOWN, buff=0.15).set_color(PURPLE)
        self.play(FadeInByLetter(ke_up))  # ⏱️ t = 2:10.00
        self.wait(0.6)  # ⏱️ t = 2:11.00
        self.play(FadeInByLetter(pe_down))  # ⏱️ t = 2:11.60
        self.wait(1.0)  # ⏱️ t = 2:12.60
        self.play(FadeOutByLetter(ke_up), FadeOutByLetter(pe_down))  # ⏱️ t = 2:13.60
        
        # Rewind back to previous position and pause again
        rewind_tri1b = Polygon([0.12, 0.12, 0], [0.12, -0.12, 0], [-0.12, 0.0, 0]).set_fill(WHITE, 1).set_stroke(width=0)
        rewind_tri2b = rewind_tri1b.copy().shift(LEFT * 0.16)
        rewind_icon2 = VGroup(rewind_tri1b, rewind_tri2b).move_to(control_pos)
        self.play(ReplacementTransform(pause_icon_back3, rewind_icon2), run_time=0.2)  # ⏱️ t = 2:14.60
        reverse_path2 = VMobject().set_points_as_corners([forward_end_pos2, current_pos_2])
        self.play(
            MoveAlongPath(test_charge, reverse_path2),
            MoveAlongPath(test_label, reverse_path2), FadeOut(pe_text),
            run_time=1.2
        )  # ⏱️ t = 2:14.80
        pause_bar1e = Rectangle(width=0.10, height=0.36, fill_color=WHITE, fill_opacity=1)
        pause_bar2e = pause_bar1e.copy().shift(RIGHT * 0.16)
        pause_icon_back4 = VGroup(pause_bar1e, pause_bar2e).move_to(control_pos)
        self.play(ReplacementTransform(rewind_icon2, pause_icon_back4), run_time=0.2)  # ⏱️ t = 2:16.00
        
        
        # Mark points P1 and P2 (P1 = current, P2 = recent position)
        p1_pos = test_charge.get_center().copy()
        p2_pos = forward_end_pos2.copy()
        
        p1_dot = Dot(p1_pos, radius=0.1, color=YELLOW)
        p2_dot = Dot(p2_pos, radius=0.1, color=YELLOW)
        p1_label = Tex(r"r_{\text{initial}}", font_size=28).next_to(p1_pos, UP, buff=0.25).set_color(GOLD)
        p2_label = Tex(r"r_{\text{final}}", font_size=28).next_to(p2_pos, UP, buff=0.25).set_color(GOLD)
        
        self.play(
            FadeIn(p1_dot),
            FadeIn(p2_dot),
            FadeIn(p1_label),
            FadeIn(p2_label)
        )  # ⏱️ t = 2:16.20
        self.wait(4)  # ⏱️ t = 2:17.20
        
        # Show charge moving from P1 to P2
        # path_p1_p2 = Line(p1_pos, p2_pos, color=YELLOW, stroke_width=4)
        # self.play(DrawBorderThenFill(path_p1_p2))
        
        # Play: move from P1 to P2 with inequalities
        play_triangle3 = Triangle(fill_color=WHITE, fill_opacity=1).scale(0.24).move_to(control_pos)
        play_triangle3.rotate(-PI/2)
        play_icon3 = VGroup(play_triangle3)
        self.play(ReplacementTransform(pause_icon_back4, play_icon3), run_time=0.2)  # ⏱️ t = 2:21.20
        p1_to_p2_path = VMobject().set_points_as_corners([p1_pos, p2_pos])
        u_ineq = Tex(r"U(r_{\text{initial}}) > U(r_{\text{final}})", font_size=28, color=ORANGE).next_to(test_charge, DOWN, buff=0.6)
        u_ineq[0].set_color(PURPLE)
        u_ineq[2:10].set_color(GOLD)
        u_ineq[12].set_color(PURPLE)
        u_ineq[14:20].set_color(GOLD)
        self.play(FadeInByLetter(u_ineq))  # ⏱️ t = 2:21.40
        self.play(
            MoveAlongPath(test_charge, p1_to_p2_path),
            MoveAlongPath(test_label, p1_to_p2_path),
            run_time=2
        )  # ⏱️ t = 2:22.40
        pause_bar1f = Rectangle(width=0.10, height=0.36, fill_color=WHITE, fill_opacity=1)
        pause_bar2f = pause_bar1f.copy().shift(RIGHT * 0.16)
        pause_icon_back5 = VGroup(pause_bar1f, pause_bar2f).move_to(control_pos)
        self.play(ReplacementTransform(play_icon3, pause_icon_back5), run_time=0.2)  # ⏱️ t = 2:24.40
        delta_u_text = Tex(r"\Delta U = U(r_{\text{final}}) - U(r_{\text{initial}})", font_size=28, color=ORANGE).next_to(u_ineq, DOWN, buff=0.2)
        delta_u_text[0:2].set_color(PURPLE)
        delta_u_text[3].set_color(PURPLE)
        delta_u_text[5:11].set_color(GOLD)
        delta_u_text[13].set_color(PURPLE)
        delta_u_text[15:23].set_color(GOLD)
        self.wait(8)  # ⏱️ t = 2:24.60
        self.play(FadeInByLetter(delta_u_text))  # ⏱️ t = 2:32.60
        self.wait(14.4)  # ⏱️ t = 2:33.60
        work_text = TexText(r"Work $W$", font_size=24, color=WHITE).next_to(delta_u_text, DOWN, buff=0.3).set_color_by_gradient(BLUE,GREEN)
        # Work statements
        self.play(FadeInByLetter(work_text))  # ⏱️ t = 2:48.00
        self.wait(4)  # ⏱️ t = 2:49.00
        work_stmt = TexText(r"\textit{Work} $W$ has been done by \\ electric field on our test charge.", font_size=24, color=WHITE).next_to(delta_u_text, DOWN, buff=0.3)
        work_stmt[0:5].set_color_by_gradient(BLUE,GREEN)
        work_stmt[18:31].set_color(YELLOW)
        work_eq_text = Tex(r"W = -\Delta U", font_size=30, color=GOLD).next_to(work_stmt, DOWN, buff=0.25)
        work_eq_text[0].set_color_by_gradient(BLUE,GREEN)
        work_eq_text[3:5].set_color(PURPLE)
        # Rewind to r_1, pause, then play to r_2 again with ReplacementTransform(work_text, work_stmt)
        rewind_tri1c = Polygon([0.12, 0.12, 0], [0.12, -0.12, 0], [-0.12, 0.0, 0]).set_fill(WHITE, 1).set_stroke(width=0)
        rewind_tri2c = rewind_tri1c.copy().shift(LEFT * 0.16)
        rewind_icon3 = VGroup(rewind_tri1c, rewind_tri2c).move_to(control_pos)
        self.play(ReplacementTransform(pause_icon_back5, rewind_icon3), run_time=0.2)  # ⏱️ t = 2:53.00
        self.play(
            MoveAlongPath(test_charge, VMobject().set_points_as_corners([p2_pos, p1_pos])),
            MoveAlongPath(test_label, VMobject().set_points_as_corners([p2_pos, p1_pos])),
            run_time=1.2
        )  # ⏱️ t = 2:53.20
        self.wait(2.5)  # ⏱️ t = 2:54.40


        pause_bar1g = Rectangle(width=0.10, height=0.36, fill_color=WHITE, fill_opacity=1)
        pause_bar2g = pause_bar1g.copy().shift(RIGHT * 0.16)
        pause_icon_back6 = VGroup(pause_bar1g, pause_bar2g).move_to(control_pos)
        self.play(ReplacementTransform(rewind_icon3, pause_icon_back6), run_time=0.2)  # ⏱️ t = 2:56.90
        
        play_triangle4 = Triangle(fill_color=WHITE, fill_opacity=1).scale(0.24).move_to(control_pos)
        play_triangle4.rotate(-PI/2)
        play_icon4 = VGroup(play_triangle4)
        self.play(ReplacementTransform(pause_icon_back6, play_icon4), run_time=0.2)  # ⏱️ t = 2:57.10
        
        self.play(
            MoveAlongPath(test_charge, VMobject().set_points_as_corners([p1_pos, p2_pos])),
            MoveAlongPath(test_label, VMobject().set_points_as_corners([p1_pos, p2_pos])),
            ReplacementTransform(work_text,work_stmt),
            run_time=1.6
        )  # ⏱️ t = 2:57.30
        pause_bar1h = Rectangle(width=0.10, height=0.36, fill_color=WHITE, fill_opacity=1)
        pause_bar2h = pause_bar1h.copy().shift(RIGHT * 0.16)
        pause_icon_back7 = VGroup(pause_bar1h, pause_bar2h).move_to(control_pos)
        self.play(ReplacementTransform(play_icon4, pause_icon_back7), run_time=0.2)  # ⏱️ t = 2:58.90
        self.wait(9)  # ⏱️ t = 2:59.10

        self.play(FadeIn(work_eq_text))  # ⏱️ t = 3:08.10
        self.wait(3)  # ⏱️ t = 3:09.10

        final_coulomb_arrow = force_arrow_initial.copy()
        final_force_label = force_label_initial.copy()
        self.add(final_coulomb_arrow, final_force_label)
        self.remove(force_arrow_initial, force_label_initial)
        
        self.play(
            FadeOutByLetter(u_ineq),
            FadeOutByLetter(delta_u_text),
            FadeOutByLetter(work_stmt),
            FadeOut(work_eq_text)
        )  # ⏱️ t = 3:12.10
        # 13. Clear scene
        self.play(
            *[FadeOut(mob) for mob in [
                p1_dot, p2_dot, p1_label, p2_label, final_coulomb_arrow, final_force_label,
                test_charge, test_label, source_charge, source_label, pause_icon_back7, 
            ]],
            *[UnDrawBorderThenFadeFill(line) for line in field_lines],
            run_time=1
        )  # ⏱️ t = 3:13.10
        self.wait(1)  # ⏱️ t = 3:14.10


class ElectricPotential3(InteractiveScene):
    def construct(self):

        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_4_Potential/audio_revamp/Electric_Potential_revamp_3.mp3')

        
        # 1. Title and point charge system setup (matching previous scene style)
        title = TexText("Work done", font_size=48, color=WHITE).to_edge(UP, buff=0.8).set_color_by_gradient(BLUE,GREEN)
        self.play(FadeIn(title))  # ⏱️ t = 0:00.00
        self.wait(1)  # ⏱️ t = 0:01.00
        
        # Point charge system setup (exactly matching previous scene)
        source_charge_pos = np.array([-3.0, 0, 0.0])
        source_charge = Dot(source_charge_pos, radius=0.4, fill_color=MAROON_D)
        source_label = Tex(r"Q_1", font_size=36, color=WHITE).move_to(source_charge_pos)
        
        test_charge_pos = np.array([1.0, 0, 0.0])
        test_charge = Dot(test_charge_pos, radius=0.3, fill_color=BLUE_E)
        test_label = Tex(r"Q_2", font_size=28, color=WHITE).move_to(test_charge_pos)
        
        # Show charges
        self.play(
            DrawBorderThenFill(source_charge),
            FadeInByLetter(source_label),
            DrawBorderThenFill(test_charge),
            FadeInByLetter(test_label)
        )  # ⏱️ t = 0:02.00
        
        # Electric field functions (exactly from previous scene)
        def point_charge_field(pos, charge_pos, charge_val):
            r_vec = pos - charge_pos
            r_mag = np.linalg.norm(r_vec)
            if r_mag < 0.3:
                return np.array([0, 0, 0])
            r_hat = r_vec / r_mag
            k_scaled = 1.0
            return k_scaled * charge_val / (r_mag**2) * r_hat
        
        def create_field_line_from_point(start_point, charges, step_size=0.03, max_steps=400):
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
                
                if (abs(next_point[0]) > 8.5 or abs(next_point[1]) > 5):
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
        
        def create_field_line_mobject(points, arrow_interval=25, arrow_size=0.55):
            if len(points) < 2:
                return VGroup()
                
            line = VMobject()
            line.set_points_as_corners(points)
            line.set_stroke(BLUE, width=2.5)

            arrows = VGroup()
            for i in range(arrow_interval, len(points) - 1, arrow_interval):
                start = points[i]
                end = points[i + 1]
                direction = end - start
                if np.linalg.norm(direction) > 0:
                    angle = np.arctan2(direction[1], direction[0])
                    arrow = Polygon(
                        [0, 0.08, 0],
                        [-0.08, -0.08, 0],
                        [0.08, -0.08, 0]
                    )
                    arrow.scale(1.5 * arrow_size)
                    arrow.set_fill(WHITE, opacity=1).set_color(BLUE)
                    arrow.set_stroke(width=0)
                    midpoint = (start + end) / 2
                    arrow.move_to(midpoint)
                    arrow.rotate(angle - np.pi / 2, about_point=arrow.get_center())
                    arrows.add(arrow)

            return VGroup(line, arrows)
        
        # Generate field lines (exactly from previous scene)
        charges = [(source_charge_pos, 1.0)]
        field_lines = VGroup()
        
        for angle in np.linspace(0, 2*np.pi, 12, endpoint=False):
            start = source_charge_pos + 0.45 * np.array([np.cos(angle), np.sin(angle), 0])
            line_points = create_field_line_from_point(start, charges)
            if len(line_points) > 3:
                line_with_arrows = create_field_line_mobject(line_points)
                field_lines.add(line_with_arrows)
        
        # Show field lines
        # self.play(
        #     LaggedStart(*[DrawBorderThenFill(line) for line in field_lines], lag_ratio=0.05),
        #     run_time=2.5
        # )
        
        # Coulomb force arrow (matching previous scene style)
        def get_force_vec_at_pos(pos):
            r_vec = pos - source_charge_pos
            r_mag = np.linalg.norm(r_vec)
            if r_mag < 0.3:
                r_mag = 0.3
            r_hat = r_vec / r_mag
            magnitude = 1.0 / (r_mag ** 2)
            length = np.clip(2.0 * magnitude, 0.4, 2.0)
            return r_hat * magnitude * 12

        force_arrow = always_redraw(lambda: Arrow(
            start=test_charge.get_center() + 0.3 * (test_charge.get_center() - source_charge_pos) / np.linalg.norm(test_charge.get_center() - source_charge_pos),
            end=test_charge.get_center() + 0.3 * (test_charge.get_center() - source_charge_pos) / np.linalg.norm(test_charge.get_center() - source_charge_pos) + get_force_vec_at_pos(test_charge.get_center()),
            color=RED,
            stroke_width=6,
            buff=0,
            max_tip_length_to_length_ratio=0.25
        ))
        
        force_label = always_redraw(
            lambda: Tex(r"\vec{F}_{\text{C}}", font_size=24).set_color(RED)
                .next_to(
                    force_arrow.get_end(), UR, buff=0.08
                )
        )
        self.wait(2)  # ⏱️ t = 0:03.00
        init_force_arrow = force_arrow.copy()
        init_force_label = force_label.copy()
        self.play(DrawBorderThenFill(init_force_arrow), FadeIn(init_force_label))  # ⏱️ t = 0:05.00
        self.add(force_arrow, force_label)
        self.remove(init_force_arrow, init_force_label)
        
        # Show movement path and displacement arrow
        start_pos = test_charge.get_center().copy()
        end_pos = np.array([3.5, 0.0, 0.0])
        
        # Create displacement arrow below the path
        displacement_start = start_pos + np.array([0, -0.5, 0])
        displacement_end = displacement_start.copy()
        displacement_arrow = Arrow(
            start=displacement_start,
            end=displacement_end,
            color=GOLD,
            stroke_width=4,
            buff=0
        )
        
        # Show initial displacement arrow (just a dot)
        self.add(displacement_arrow)
        
        # Animate charge movement with growing displacement arrow (in sync with charge motion)
        def update_displacement(mob, alpha):
            # Get the current charge position to sync the arrow growth
            current_charge_pos = start_pos + alpha * (end_pos - start_pos)
            current_end = displacement_start + alpha * (end_pos - start_pos)
            
            if np.linalg.norm(current_end - displacement_start) > 0.1:  # Only show if significant length
                new_arrow = Arrow(
                    start=displacement_start,
                    end=current_end,
                    color=GOLD,
                    stroke_width=4,
            buff=0
        )
                mob.become(new_arrow)
            return mob
        
        # Move charge and grow displacement arrow (perfectly synchronized)
        self.play(
            MoveAlongPath(test_charge, Line(start_pos, end_pos)),
            MoveAlongPath(test_label, Line(start_pos, end_pos)),
            UpdateFromAlphaFunc(displacement_arrow, update_displacement),
            run_time=2, rate_func=linear
        )  # ⏱️ t = 0:06.00
        
        # Add displacement label
        displacement_label = Tex(r"\Delta \vec{r}", font_size=28).next_to(displacement_arrow, DOWN, buff=0.1).set_color(GOLD)
        self.play(FadeInByLetter(displacement_label))  # ⏱️ t = 0:08.00
        # self.wait(1)
        
        # Show initial work equation
        work_eq = Tex(r"W = F \Delta r", font_size=36, color=WHITE).next_to(displacement_label, DOWN, buff=0.4)
        work_eq[0].set_color_by_gradient(BLUE,GREEN)
        work_eq[2].set_color(RED)
        work_eq[3:5].set_color(GOLD)
        self.play(FadeInByLetter(work_eq))  # ⏱️ t = 0:09.00
        self.wait(3)  # ⏱️ t = 0:10.00
        
        # Vector question
        vector_question = TexText("But force and displacement are vectors?", font_size=28, color=ORANGE).next_to(work_eq, DOWN, buff=0.8)
        self.play(FadeInByLetter(vector_question))  # ⏱️ t = 0:13.00
        self.wait(3)  # ⏱️ t = 0:14.00
        
        # Transform to dot product with colored components
        work_eq_vector = Tex(r"W = \vec{F} \cdot \Delta \vec{r}", font_size=36, color=WHITE).move_to(work_eq)
        work_eq_vector[0].set_color_by_gradient(BLUE,GREEN)
        work_eq_vector[2:4].set_color(RED)  # F in red (index 3: \vec{F})
        work_eq_vector[5:10].set_color(GOLD)  # Δr in light orange
        self.play(ReplacementTransform(work_eq, work_eq_vector))  # ⏱️ t = 0:17.00
        self.wait(1)  # ⏱️ t = 0:18.00
        
        # Point to dot product
        dot_pointer = Arrow(
            start=work_eq_vector.get_center() + np.array([0.3, -0.0, 0]),
            end=work_eq_vector.get_center() + np.array([0.3, -0.8, 0]),
            color=GREEN,
            stroke_width=4,
            max_tip_length_to_length_ratio=0.3
        )
        dot_label = TexText("Dot product", font_size=20, color=GREEN).next_to(dot_pointer.get_end(), DOWN, buff=0.1)
        
        self.play(GrowArrow(dot_pointer), FadeInByLetter(dot_label))  # ⏱️ t = 0:19.00
        self.wait(2.5)  # ⏱️ t = 0:20.00
        
        # Dot product explanation overlay
        overlay = Rectangle(
            width=10, height=7,
            fill_color='#111111',
            fill_opacity=0.95,
            stroke_color=ORANGE,
            stroke_width=3
        ).move_to(ORIGIN)
        
        overlay_title = TexText("Dot product", font_size=40, color=WHITE).move_to(overlay.get_top() + DOWN * 0.5).set_color_by_gradient(RED,GOLD)
        
        self.play(FadeIn(overlay), FadeInByLetter(overlay_title))  # ⏱️ t = 0:22.50
        self.wait(1)  # ⏱️ t = 0:23.50
        
        # Create grid for vectors
        grid = NumberPlane(
            x_range=[-2, 2, 0.5],
            y_range=[-2, 2, 0.5],
            background_line_style={
                "stroke_color": GREY,
                "stroke_width": 1,
                "stroke_opacity": 0.4
            }
        ).move_to(overlay.get_center()).shift(0.5*UP)
        
        # Two example vectors
        vec_a = Arrow(
            start=grid.get_center(),
            end=grid.get_center() + np.array([1.5, 1, 0]),
            color=RED,
            stroke_width=2,buff=0
        )
        vec_b = Arrow(
            start=grid.get_center(),
            end=grid.get_center() + np.array([2, 0, 0]),
            color=GOLD,
            stroke_width=2,buff=0
        )
        
        vec_a_label = Tex(r"\vec{F}", font_size=24, color=BLUE).next_to(vec_a.get_end(), UR, buff=0.1).set_color(RED)
        vec_b_label = Tex(r"\Delta\vec{r}", font_size=24, color=RED).next_to(vec_b.get_end(), UR, buff=0.1).set_color(GOLD)
        
        self.play(
            DrawBorderThenFill(grid),
            GrowArrow(vec_a), FadeInByLetter(vec_a_label),
            GrowArrow(vec_b), FadeInByLetter(vec_b_label)
        )  # ⏱️ t = 0:24.50
        self.wait(4.5)  # ⏱️ t = 0:25.50
        
        # Show projection - "how much one vector maps onto another"
        b_unit = (vec_b.get_end() - vec_b.get_start()) / np.linalg.norm(vec_b.get_end() - vec_b.get_start())
        a_vec = vec_a.get_end() - vec_a.get_start()
        projection_length = np.dot(a_vec, b_unit)
        projection_end = vec_b.get_start() + projection_length * b_unit
        
        projection_line = Line(
            start=vec_b.get_start(),
            end=projection_end,
            color=GREEN,
            stroke_width=8
        )
        
        # Dotted line from vec_a end to projection
        dotted_line = DashedLine(
            start=vec_a.get_end(),
            end=projection_end,
            color=GREY,
            stroke_width=3
        )
        
        mapping_text = TexText("How much $\\vec{F}$ maps onto $\\Delta\\vec{r}$", font_size=22, color=GREEN).next_to(projection_line, DOWN, buff=0.2)
        mapping_text[7:9].set_color(RED)
        mapping_text[17:21].set_color(GOLD)
        self.play(
            DrawBorderThenFill(projection_line),
            DrawBorderThenFill(dotted_line),
            FadeInByLetter(mapping_text)
        )  # ⏱️ t = 0:30.00
        self.wait(4)  # ⏱️ t = 0:31.00
        
        # Show component-wise multiplication
        component_text = Tex(r"\vec{F} \cdot \Delta\vec{r} = \begin{bmatrix} F_x \\ F_y \end{bmatrix} \cdot \begin{bmatrix} \Delta r_x \\ \Delta r_y \end{bmatrix} = F_x \Delta r_x + F_y \Delta r_y", font_size=26, color=WHITE).move_to(grid.get_bottom() + DOWN*0.4)
        component_text[0:2].set_color(RED)
        component_text[3:6].set_color(GOLD)
        component_text[8:12].set_color(RED)
        component_text[15:21].set_color(GOLD)
        component_text[23:25].set_color(RED)
        component_text[25:28].set_color(GOLD)
        component_text[29:31].set_color(RED)
        component_text[31:34].set_color(GOLD)


        self.play(FadeInByLetter(component_text))  # ⏱️ t = 0:35.00
        self.wait(8)  # ⏱️ t = 0:36.00
        
        # Show magnitude and angle formula
        magnitude_text = Tex(r"= |\vec{F}||\Delta\vec{r}|\cos\theta", font_size=22, color=WHITE).next_to(component_text, DOWN, buff=0.3)
        magnitude_text[1:5].set_color(RED)
        magnitude_text[5:10].set_color(GOLD)
        # Show angle between vectors
        angle_arc = Arc(
            start_angle=np.arctan2(0, 2),
            angle=np.arctan2(1, 1.5) - np.arctan2(0, 2),
            radius=0.5,
            color=YELLOW,
            stroke_width=3
        ).move_to(grid.get_center()).shift(0.15*UP+0.5*RIGHT)
        
        theta_label = Tex(r"\theta", font_size=20, color=YELLOW).move_to(grid.get_center() + np.array([0.7, 0.2, 0]))
        
        self.play(
            DrawBorderThenFill(angle_arc),
            FadeInByLetter(theta_label),
            FadeInByLetter(magnitude_text)
        )  # ⏱️ t = 0:44.00
        self.wait(10)  # ⏱️ t = 0:45.00
        
        # Special case: same direction
        same_direction_text = TexText("In our example: $\\vec{F}$ and $\\Delta\\vec{r}$ same direction, so $\\theta = 0$.", font_size=22, color=ORANGE).next_to(magnitude_text, DOWN, buff=0.2)
        simplified_text = Tex(r"\vec{F} \cdot \Delta\vec{r} = F \Delta r", font_size=24, color=ORANGE).next_to(same_direction_text, DOWN, buff=0.2)
        condition_text = TexText("(Only when force and displacement are parallel)", font_size=16, color=ORANGE).next_to(simplified_text, DOWN, buff=0.1)
        same_direction_text[13:15].set_color(RED)
        same_direction_text[18:21].set_color(GOLD)

        self.play(FadeInByLetter(same_direction_text))#, FadeInByLetter(simplified_text), FadeInByLetter(condition_text))  # ⏱️ t = 0:55.00
        self.wait(2)  # ⏱️ t = 0:56.00
        
        # Fade out overlay
        overlay_group = VGroup(overlay, overlay_title, grid, vec_a, vec_b, vec_a_label, vec_b_label, 
                              projection_line, dotted_line, mapping_text, component_text, 
                              magnitude_text, angle_arc, theta_label, same_direction_text)
        self.play(FadeOut(overlay_group))  # ⏱️ t = 0:58.00
        
        # Animate out the vector text, dot product text, and arrow
        self.play(
            FadeOutByLetter(vector_question),
            FadeOutByLetter(dot_label),
            FadeOut(dot_pointer)
        )  # ⏱️ t = 0:59.00
        
        # Move test charge Q2 and force arrow back to its original starting position
        original_test_pos = np.array([1.0, 0.0, 0.0])  # The actual starting position from the scene
        self.play(
            test_charge.animate.move_to(original_test_pos),
            test_label.animate.move_to(original_test_pos),
            run_time=1
        )  # ⏱️ t = 1:00.00
        
        # Position delta r arrow to lie exactly on the Coulomb force arrow line
        # Force arrow starts at edge of charge and points right, so align displacement arrow with it
        force_start_offset = 0.3 * np.array([1, 0, 0])  # Edge of charge towards Q1
        new_displacement_start = original_test_pos + force_start_offset
        new_displacement_end = new_displacement_start + (end_pos - start_pos)
        
        new_displacement_arrow = Arrow(
            start=new_displacement_start,
            end=new_displacement_end,
            color=ORANGE,
            stroke_width=4,
            buff=0
        )
        new_displacement_label = Tex(r"\Delta \vec{r}", font_size=28).next_to(new_displacement_arrow, DOWN, buff=0.1).set_color(GOLD)
        
        self.play(
            ReplacementTransform(displacement_arrow, new_displacement_arrow),
            ReplacementTransform(displacement_label, new_displacement_label)
        )  # ⏱️ t = 1:01.00
        displacement_arrow = new_displacement_arrow
        displacement_label = new_displacement_label
        self.wait(1)  # ⏱️ t = 1:02.00
        
        # Transform work equation: W = F⋅Δr → W = |F||Δr|cos(θ)
        work_eq_magnitude = Tex(r"W = |\vec{F}||\Delta \vec{r}|\cos(\theta)", font_size=36, color=WHITE).move_to(work_eq_vector)
        work_eq_magnitude[0].set_color_by_gradient(BLUE,GREEN)
        work_eq_magnitude[2:6].set_color(RED)  # F in red (index 4: F in |\vec{F}|)
        work_eq_magnitude[6:11].set_color(GOLD)  # Δr in light orange
        self.play(ReplacementTransform(work_eq_vector, work_eq_magnitude),run_time=0.5)  # ⏱️ t = 1:03.00
        self.wait(1.5)  # ⏱️ t = 1:03.50
        
        # Transform to W = |F||Δr|cos(0)
        work_eq_zero = Tex(r"W = |\vec{F}||\Delta \vec{r}|\cos(0)", font_size=36, color=WHITE).move_to(work_eq_magnitude)
        work_eq_zero[0].set_color_by_gradient(BLUE,GREEN)
        work_eq_zero[2:6].set_color(RED)  # F in red (index 4: F in |\vec{F}|)
        work_eq_zero[6:11].set_color(GOLD)  # Δr in light orange
        self.play(ReplacementTransform(work_eq_magnitude, work_eq_zero),run_time=0.5)  # ⏱️ t = 1:05.00
        self.wait(1.5)  # ⏱️ t = 1:05.50
        
        # Transform to W = |F||Δr|
        work_eq_simplified = Tex(r"W = |\vec{F}||\Delta \vec{r}|", font_size=36, color=WHITE).move_to(work_eq_zero)
        work_eq_simplified[0].set_color_by_gradient(BLUE,GREEN)
        work_eq_simplified[2:6].set_color(RED)  # F in red (index 4: F in |\vec{F}|)
        work_eq_simplified[6:11].set_color(GOLD)  # Δr in light orange
        self.play(ReplacementTransform(work_eq_zero, work_eq_simplified),run_time=0.5)  # ⏱️ t = 1:07.00
        self.wait(1)  # ⏱️ t = 1:07.50
        
        # Small pause, then write "but what force do we use?"
        self.wait(3.5)  # ⏱️ t = 1:08.50
        problem_text = TexText("But what force do we use?", font_size=28, color=RED).next_to(work_eq_simplified, DOWN, buff=0.8)
        self.play(FadeInByLetter(problem_text))  # ⏱️ t = 1:12.00
        self.wait(9)  # ⏱️ t = 1:13.00
        # Show charge and force arrow moving to end of delta r arrow, then back
        end_position = new_displacement_end
        self.play(
            test_charge.animate.move_to(end_position),
            test_label.animate.move_to(end_position),
            run_time=1.5
        )  # ⏱️ t = 1:22.00
        self.wait(0.5)  # ⏱️ t = 1:23.50
        self.play(
            test_charge.animate.move_to(original_test_pos),
            test_label.animate.move_to(original_test_pos),
            run_time=1.5
        )  # ⏱️ t = 1:24.00
        self.wait(3.5)  # ⏱️ t = 1:25.50
        final_work_eq = TexText(r"$\Rightarrow$ Only true when $|\vec{F}|$ stays fixed", font_size=24).next_to(work_eq_simplified,RIGHT,buff=0.1)
        final_work_eq[13:17].set_color(RED)
        self.play(FadeInByLetter(final_work_eq))  # ⏱️ t = 1:29.00

        # Brace-based segmentation animation
        def create_brace_between_points(p1, p2, direction=UP, buff=0.3, **kwargs):
            dummy_line = Line(p1, p2)
            return Brace(dummy_line, direction=direction, buff=buff, **kwargs)
        
        # Define path along displacement arrow line
        path_start = original_test_pos + force_start_offset
        path_end = path_start + (end_pos - start_pos)
        
        # 1. Show 5 braces above the delta r arrow
        num_segments = 3
        braces_5 = VGroup()
        brace_labels_5 = VGroup()
        
        for i in range(num_segments):
            segment_start = path_start + i/num_segments * (path_end - path_start)
            segment_end = path_start + (i+1)/num_segments * (path_end - path_start)
            
            brace = create_brace_between_points(segment_start, segment_end, direction=UP, buff=0.2)
            brace_label = Tex(f"W_{{{i+1}}}", font_size=20, color=ORANGE).next_to(brace, UP, buff=0.1).set_color_by_gradient(BLUE,GREEN)
            
            braces_5.add(brace)
            brace_labels_5.add(brace_label)
        self.wait(5)  # ⏱️ t = 1:30.00
        self.play(
            LaggedStart(*[DrawBorderThenFill(brace) for brace in braces_5], lag_ratio=0.1),
            LaggedStart(*[FadeInByLetter(label) for label in brace_labels_5], lag_ratio=0.1),
            run_time=2
        )  # ⏱️ t = 1:35.00
        self.wait(4)  # ⏱️ t = 1:37.00
        
        # 2. Build the work equation step by step
        # Start with W =
        w_equals = Tex(r"W = ", font_size=24, color=WHITE).next_to(brace_labels_5[0], LEFT, buff=0.5)
        w_equals[0].set_color_by_gradient(BLUE,GREEN)
        self.play(FadeIn(w_equals))  # ⏱️ t = 1:41.00
        self.wait(0.5)  # ⏱️ t = 1:42.00
        # Transform first Delta r_1 to F_1 · Delta r_1 with measuring line
        # Show measuring line for segment 1
        segment_1_start = path_start
        segment_1_end = path_start + 1/num_segments * (path_end - path_start)
        measure_line_1 = Line(segment_1_start, segment_1_end, color=YELLOW, stroke_width=3).shift(DOWN * 0.3)
        measure_label_1 = Tex(r"\Delta r_1", font_size=16).next_to(measure_line_1, DOWN, buff=0.1)
        
        self.play(
            DrawBorderThenFill(measure_line_1),
            FadeIn(measure_label_1),
            run_time=0.4
        )  # ⏱️ t = 1:42.50
        self.wait(0.2)  # ⏱️ t = 1:42.90
        
        f1_term = Tex(r"\vec{F}_1 \cdot \Delta\vec{r}_1", font_size=20, color=WHITE)
        f1_term[0:3].set_color(RED)  # F_1 (indices 1-2: F_1)
        f1_term[4:9].set_color(GOLD)  # Δr_1 (indices 5-8: \Delta\vec{r}_1)
        f1_term.move_to(brace_labels_5[0])

        self.play(
            ReplacementTransform(brace_labels_5[0], f1_term),
            FadeOut(measure_line_1),
            FadeOut(measure_label_1),
            run_time=0.5
        )  # ⏱️ t = 1:43.10
        self.wait(0.5)  # ⏱️ t = 1:43.60
        
        # Move charge to start of segment 2
        segment_2_start = path_start + 1/num_segments * (path_end - path_start)
        self.play(
            test_charge.animate.move_to(segment_2_start),
            test_label.animate.move_to(segment_2_start),
            run_time=0.5
        )  # ⏱️ t = 1:44.10
        
        # Show measuring line for segment 2
        segment_2_end = path_start + 2/num_segments * (path_end - path_start)
        measure_line_2 = Line(segment_2_start, segment_2_end, color=YELLOW, stroke_width=3).shift(DOWN * 0.3)
        measure_label_2 = Tex(r"\Delta r_2", font_size=16, color=YELLOW).next_to(measure_line_2, DOWN, buff=0.1)
        
        self.play(
            DrawBorderThenFill(measure_line_2),
            FadeIn(measure_label_2),
            run_time=0.4
        )  # ⏱️ t = 1:44.60
        self.wait(0.2)  # ⏱️ t = 1:45.00
        
        # Add + F_2 · Delta r_2
        plus_f2 = Tex(r" + \vec{F}_2 \cdot \Delta\vec{r}_2", font_size=20, color=WHITE)
        plus_f2[1:4].set_color(RED)  # F_2 (indices 3-4: F_2)
        plus_f2[5:11].set_color(GOLD)  # Δr_2 (indices 7-10: \Delta\vec{r}_2)
        plus_f2.next_to(f1_term, RIGHT, buff=0.1)
        
        self.play(
            ReplacementTransform(brace_labels_5[1], plus_f2),
            FadeOut(measure_line_2),
            FadeOut(measure_label_2),
            run_time=0.5
        )  # ⏱️ t = 1:45.20
        self.wait(0.5)  # ⏱️ t = 1:45.70
        
        # Continue for segments 3, 4, 5
        current_terms = VGroup(f1_term, plus_f2)
        
        for i in range(2, 3):
            # Move charge to next segment
            segment_start = path_start + i/num_segments * (path_end - path_start)
            self.play(
                test_charge.animate.move_to(segment_start),
                test_label.animate.move_to(segment_start),
                run_time=0.6
            )  # ⏱️ t = 1:46.20
            
            # Show measuring line for this segment
            segment_end = path_start + (i+1)/num_segments * (path_end - path_start)
            measure_line = Line(segment_start, segment_end, color=YELLOW, stroke_width=3).shift(DOWN * 0.3)
            measure_label = Tex(f"\\Delta r_{{{i+1}}}", font_size=16, color=YELLOW).next_to(measure_line, DOWN, buff=0.1)
            
            self.play(
                DrawBorderThenFill(measure_line),
                FadeIn(measure_label),
                run_time=0.4
            )  # ⏱️ t = 1:46.80
            self.wait(0.2)  # ⏱️ t = 1:47.20
            
            # Add next term
            plus_fi = Tex(f" + \\vec{{F}}_{{{i+1}}} \\cdot \\Delta\\vec{{r}}_{{{i+1}}}", font_size=20, color=WHITE)
            plus_fi[1:4].set_color(RED)  # F_i (indices 3-4: F_i)
            plus_fi[5:11].set_color(GOLD)  # Δr_i (indices 7-10: \Delta\vec{r}_i)
            plus_fi.next_to(current_terms, RIGHT, buff=0.1)
            
            self.play(
                ReplacementTransform(brace_labels_5[i], plus_fi),
                FadeOut(measure_line),
                FadeOut(measure_label),
                run_time=0.6
            )  # ⏱️ t = 1:47.40
            current_terms.add(plus_fi)
            self.wait(0.3)  # ⏱️ t = 1:48.00
        
        # Move charge to end
        self.play(
            test_charge.animate.move_to(path_end),
            test_label.animate.move_to(path_end),
            run_time=0.5
        )  # ⏱️ t = 1:48.30
        
        # 3. Add summation notation and mark r_1, r_2
        equals_sum = Tex(r" = \sum_{i=1}^{3} \vec{F}_i \cdot \Delta\vec{r}_i", font_size=24, color=WHITE)
        equals_sum[6:9].set_color(RED)  # F_i (indices 7-8: F_i)
        equals_sum[10:15].set_color(GOLD)  # Δr_i (indices 11-14: \Delta\vec{r}_i)
        equals_sum.next_to(current_terms, RIGHT, buff=0.5)
        
        self.play(FadeIn(equals_sum))  # ⏱️ t = 1:48.80
        
        # Mark r_1 and r_2 positions
        r1_dot = Dot(path_start, radius=0.08, color=WHITE)
        r2_dot = Dot(path_end, radius=0.08, color=WHITE)
        r1_label = Tex(r"r_{\text{initial}}", font_size=24, color=WHITE).next_to(r1_dot, DOWN, buff=0.2).set_color(GOLD)
        r2_label = Tex(r"r_{\text{final}}", font_size=24, color=WHITE).next_to(r2_dot, DOWN, buff=0.2).set_color(GOLD)
        self.play(FadeOutByLetter(problem_text),FadeOutByLetter(work_eq_simplified),FadeOutByLetter(final_work_eq))  # ⏱️ t = 1:49.80

        self.play(
            FadeIn(r1_dot), FadeIn(r1_label),
            FadeIn(r2_dot), FadeIn(r2_label)
        )  # ⏱️ t = 1:50.80
        
        # 4. Show the graph first with 3 segments, then fade out individual terms
        # Create axes for the graph - positioned to align with displacement path
        axes = Axes(
            x_range=[0, 2.5],  # Simplified range for aesthetic alignment
            y_range=[0, 1.0],  # F range
            axis_config={"color": WHITE, "stroke_width": 2, "include_ticks": False},
            # x_length=3,
            # y_length=2.5
        ).shift(RIGHT * 2.5 + DOWN * 2.5)
        
        # Add axis labels
        x_label = Tex(r"|\vec{r}|", font_size=22, color=WHITE).next_to(axes.x_axis, DOWN, buff=0.2).set_color(GOLD)
        y_label = Tex(r"|\vec{F}|", font_size=22, color=WHITE).next_to(axes.y_axis, LEFT, buff=0.2).set_color(RED)
        
        self.play(
            DrawBorderThenFill(axes),
            FadeIn(x_label), FadeIn(y_label),
            run_time=1.0
        )  # ⏱️ t = 1:51.80
        
        # Draw Coulomb force curve - simplified for aesthetic alignment
        def coulomb_force_aesthetic(x):
            # Simplified decreasing force function for visual appeal
            return 0.8 / (0.5 + x)**1.5  # Modified to look good on our axes
        
        # Create points for the Coulomb curve across the full x-range
        x_values = np.linspace(0, 2.5, 100)  # Full range of x-axis
        curve_points = []
        for x in x_values:
            point = axes.c2p(x, coulomb_force_aesthetic(x))
            curve_points.append(point)
        
        coulomb_curve = VMobject()
        coulomb_curve.set_points_as_corners(curve_points)
        coulomb_curve.set_color(BLUE)
        coulomb_curve.set_stroke(width=3)
        
        self.play(DrawBorderThenFill(coulomb_curve),run_time=0.5)  # ⏱️ t = 1:52.80
        
        # Draw 3 segment rectangles initially (matching current braces)
        def create_segment_rectangles(num_segs, axes_ref):
            rectangles = VGroup()
            for i in range(num_segs):
                x_left = i * 2.5 / num_segs  # Divide x-axis evenly
                x_right = (i + 1) * 2.5 / num_segs
                x_mid = (x_left + x_right) / 2
                
                # Height is force at midpoint of segment
                height = coulomb_force_aesthetic(x_mid)
                
                # Create rectangle using proper coordinates
                bottom_left = axes_ref.c2p(x_left, 0)
                top_right = axes_ref.c2p(x_right, height)
                
                rect = Rectangle(
                    width=top_right[0] - bottom_left[0],
                    height=top_right[1] - bottom_left[1],
                color=YELLOW,
                    fill_opacity=0.4,
                    stroke_width=2
                )
                rect.move_to(axes_ref.c2p(x_mid, height/2))
                rectangles.add(rect)
            return rectangles
        
        # Draw 3 rectangles initially
        rectangles_3 = create_segment_rectangles(3, axes)
        self.play(DrawBorderThenFill(rectangles_3))  # ⏱️ t = 1:53.30
        self.wait(28.5)  # ⏱️ t = 1:54.30
        
        # Now fade out individual terms and start progressive transformation
        self.play(FadeOut(current_terms))  # ⏱️ t = 2:22.80
        
        # Progressive transformation: 3 → 20 → 50 braces
        def create_braces_for_segments(num_segs, scale_factor=1.0, buff=0.15):
            braces = VGroup()
            for i in range(num_segs):
                seg_start = path_start + i/num_segs * (path_end - path_start)
                seg_end = path_start + (i+1)/num_segs * (path_end - path_start)
                brace = create_brace_between_points(seg_start, seg_end, direction=UP, buff=buff)
                brace.scale(scale_factor)
                braces.add(brace)
            return braces
        
        # Stage 1: Transform to 20 braces
        braces_20 = create_braces_for_segments(20, scale_factor=0.8, buff=0.12)
        sum_20 = Tex(r"W = \sum_{i=1}^{20} \vec{F}_i \cdot \Delta\vec{r}_i", font_size=24, color=WHITE)
        sum_20[0].set_color_by_gradient(BLUE,GREEN)
        sum_20[8:11].set_color(RED)  # F_i (indices 5-6: F_i)
        sum_20[11:16].set_color(GOLD)  # Δr_i (indices 9-12: \Delta\vec{r}_i)
        sum_20.next_to(braces_20, UP, buff=0.3)
        
        # Transform to 20 rectangles
        rectangles_20 = create_segment_rectangles(20, axes)
        
        self.play(
            FadeOutByLetter(w_equals),
            Transform(braces_5, braces_20),
            Transform(rectangles_3, rectangles_20),
            ReplacementTransform(equals_sum, sum_20),
            run_time=1.5
        )  # ⏱️ t = 2:23.80
        self.wait(3)  # ⏱️ t = 2:25.30
        
        # Stage 2: Transform to 50 braces
        braces_50 = create_braces_for_segments(50, scale_factor=0.6, buff=0.10)
        sum_50 = Tex(r"W =\sum_{i=1}^{50} \vec{F}_i \cdot \Delta\vec{r}_i", font_size=24, color=WHITE)
        sum_50[0].set_color_by_gradient(BLUE,GREEN)
        sum_50[8:11].set_color(RED)  # F_i (indices 5-6: F_i)
        sum_50[11:16].set_color(GOLD)  # Δr_i (indices 9-12: \Delta\vec{r}_i)
        sum_50.next_to(braces_50, UP, buff=0.3)
        rectangles_50 = create_segment_rectangles(50, axes)
        self.play(
            Transform(braces_5, braces_50),
            Transform(rectangles_3, rectangles_50),
            ReplacementTransform(sum_20, sum_50),
            run_time=1.2
        )  # ⏱️ t = 2:28.30
        self.wait(3)  # ⏱️ t = 2:29.50

        # 5. Add limit text and transform to integral
        limit_text = Tex(r"\text{Let } \Delta r \rightarrow 0", font_size=24, color=TEAL_E).next_to(sum_50, UP, buff=0.8)
        limit_text[3:5].set_color(GOLD)
        self.play(FadeInByLetter(limit_text))  # ⏱️ t = 2:32.50
        self.wait(1)  # ⏱️ t = 2:33.50
        
        # Fade out rectangles and replace with highlighted area under curve
        # Create area under curve manually using the aesthetic function
        area_points = []
        # Start from bottom left
        area_points.append(axes.c2p(0, 0))
        # Add curve points
        for x in x_values:
            area_points.append(axes.c2p(x, coulomb_force_aesthetic(x)))
        # End at bottom right
        area_points.append(axes.c2p(2.5, 0))
        
        area_under_curve = Polygon(*area_points, color=YELLOW, fill_opacity=0.6, stroke_width=0).set_color_by_gradient(BLUE,GREEN)
        work_label = Tex("W", font_size=32, color=RED).move_to(area_under_curve.get_center()).shift(0.8*LEFT+0.8*DOWN)
        
        self.play(
            FadeOut(rectangles_3),  # This will fade the transformed rectangles
            FadeOut(braces_5),      # Fade the transformed braces
            FadeIn(area_under_curve),
            FadeIn(work_label)
        )  # ⏱️ t = 2:34.50
        self.wait(1)  # ⏱️ t = 2:35.50
        
        # Transform sum to integral and move it next to W =
        integral_final = Tex(r"W = \int_{r_{\text{initial}}}^{r_{\text{final}}} \vec{F} \cdot d\vec{r}", font_size=24, color=WHITE)
        integral_final[0].set_color_by_gradient(BLUE,GREEN)
        integral_final[3:17].set_color(GOLD)  # F (index 7: F in \vec{F})
        integral_final[17:19].set_color(RED)  # F (index 7: F in \vec{F})
        integral_final[20:23].set_color(GOLD)  # dr (indices 10-11: d\vec{r})
        integral_final.next_to(braces_50, UP, buff=0.3)


        self.play(
            ReplacementTransform(sum_50, integral_final),
            FadeOut(limit_text)
        )  # ⏱️ t = 2:36.50
        # Draw box around it
        final_box = SurroundingRectangle(
            integral_final,
            stroke_width=4,
            buff=0.1
        ).set_color_by_gradient(BLUE,GREEN)
        self.wait(5.5)  # ⏱️ t = 2:37.50
        self.play(
            DrawBorderThenFill(final_box)
        )  # ⏱️ t = 2:43.00
        self.wait(2)  # ⏱️ t = 2:44.00
        
        # ===== CONTINUATION: EVALUATING FOR POINT CHARGE SYSTEM =====
        
        # Shift existing scene elements up to make room
        final_force_arrow = force_arrow.copy()
        final_force_label = force_label.copy()
        self.add(final_force_label,final_force_arrow)
        self.remove(force_label,force_arrow)


        existing_elements = VGroup(
            source_charge, source_label, test_charge, test_label,
            displacement_arrow, displacement_label, final_force_arrow, final_force_label,
            w_equals, integral_final, final_box,
            r1_dot, r1_label, r2_dot, r2_label,
            axes, x_label, y_label, coulomb_curve, area_under_curve, work_label
        )
        self.play(existing_elements.animate.shift(UP*1.5), run_time=1)  # ⏱️ t = 2:46.00
        self.wait(6)  # ⏱️ t = 2:47.00
        
        # Clear some space and add evaluation text in lower left
        evaluation_text = TexText(r"\underline{Application to a point charge system:}", 
                                font_size=30, color=YELLOW).to_corner(DL).shift(UP*4)
        self.play(FadeIn(evaluation_text))  # ⏱️ t = 2:53.00
        self.wait(3)  # ⏱️ t = 2:54.00
        
        # dr as vector decomposition in lower left
        dr_explanation = VGroup(
            TexText("As $d\\vec{r}$ is a vector:", font_size=22, color=WHITE),
            Tex(r"d\vec{r} = |d\vec{r}| \cdot \hat{r}", font_size=22, color=WHITE),
            Tex(r"d\vec{r} = dr \cdot \hat{r}", font_size=22, color=WHITE)
        ).arrange(DOWN, buff=0.1).next_to(evaluation_text,DOWN,buff=0.3)        
        # Color the vector components
        dr_explanation[0][2:5].set_color(GOLD)
        dr_explanation[1][0:3].set_color(GOLD)  # d\vec{r}
        dr_explanation[1][4:9].set_color(GOLD)      # |d\vec{r}|
        dr_explanation[1][10:12].set_color(GOLD)      # |d\vec{r}|

        # dr_explanation[1][13:15].set_color(RED)      # \hat{r}
        dr_explanation[2][0:3].set_color(GOLD)  # d\vec{r}
        dr_explanation[2][4:6].set_color(GOLD)       # dr
        dr_explanation[2][7:9].set_color(GOLD)       # dr
        # dr_explanation[2][10:12].set_color(RED)      # \hat{r}
        dr_explanation[2].shift(0.3*UP)
        self.play(FadeIn(dr_explanation[0]))  # ⏱️ t = 2:57.00
        self.wait(4)  # ⏱️ t = 2:58.00
        self.play(FadeIn(dr_explanation[1]))  # ⏱️ t = 3:02.00
        self.wait(2)  # ⏱️ t = 3:03.00
        self.play(ReplacementTransform(dr_explanation[1], dr_explanation[2]))  # ⏱️ t = 3:05.00
        self.wait(2)  # ⏱️ t = 3:06.00
        
        # Direction alignment explanation
        direction_text = TexText("Direction: $\\hat{r} = \\vec{F}$ direction", 
                               font_size=18).next_to(dr_explanation[2], DOWN, buff=0.25)
        # self.play(FadeIn(direction_text))
        self.wait(6)  # ⏱️ t = 3:08.00
        
        # Show field lines temporarily to illustrate the concept
        field_lines_demo = VGroup()
        for line in field_lines:
            field_lines_demo.add(line.copy().set_stroke(BLUE, width=2, opacity=0.6))
        
        # Highlight that force and displacement are parallel
        parallel_text = TexText("Along field lines: $\\vec{F} \\parallel d\\vec{r}$", 
                              font_size=22, color=GREEN).next_to(direction_text, DOWN, buff=0.1)
        parallel_text[16:18].set_color(RED)
        parallel_text[19:23].set_color(GOLD)

        for line in field_lines:
            line.shift(1.5*UP)

        self.play(
            LaggedStart(*[FadeIn(line) for line in field_lines], lag_ratio=0.05),
            FadeIn(parallel_text)
        )  # ⏱️ t = 3:14.00
        self.wait(16)  # ⏱️ t = 3:15.00
        
        # Fade out field lines
        self.play(LaggedStart(*[FadeOut(line) for line in field_lines], lag_ratio=0.05))  # ⏱️ t = 3:31.00
        self.wait(1)  # ⏱️ t = 3:32.00
        
        # Dot product simplification - make smaller and more compact
        dot_product_explanation = VGroup(
            Tex(r"\vec{F} \cdot d\vec{r} = |\vec{F}| |d\vec{r}| \cos(\theta)", font_size=22, color=WHITE),
            Tex(r"\vec{F} \cdot d\vec{r} = |\vec{F}| dr \cos(0)", font_size=22, color=WHITE),
            Tex(r"\vec{F} \cdot d\vec{r} = |\vec{F}| dr \times 1", font_size=22, color=WHITE),
            Tex(r"\vec{F} \cdot d\vec{r} = |\vec{F}| dr", font_size=22, color=WHITE)
        ).next_to(parallel_text, DOWN, buff=0.3)
        
        # Color the components consistently
        for eq in dot_product_explanation:
            eq[0:2].set_color(RED)      # F
            eq[3:6].set_color(GOLD)  # d\vec{r} or dr
            eq[7:11].set_color(RED)

        dot_product_explanation[0][11:16].set_color(GOLD)
        dot_product_explanation[1][11:13].set_color(GOLD)
        dot_product_explanation[2][11:13].set_color(GOLD)
        dot_product_explanation[3][11:13].set_color(GOLD)
        self.play(FadeIn(dot_product_explanation[0]))  # ⏱️ t = 3:33.00
        self.wait(1)  # ⏱️ t = 3:34.00
        self.play(ReplacementTransform(dot_product_explanation[0], dot_product_explanation[1]))  # ⏱️ t = 3:35.00
        self.wait(1)  # ⏱️ t = 3:36.00
        self.play(ReplacementTransform(dot_product_explanation[1], dot_product_explanation[2]))  # ⏱️ t = 3:37.00
        self.wait(1)  # ⏱️ t = 3:38.00
        self.play(ReplacementTransform(dot_product_explanation[2], dot_product_explanation[3]))  # ⏱️ t = 3:39.00
        self.wait(2)  # ⏱️ t = 3:40.00
        
        # Clear explanation text to make room for main derivation
            # FadeOut(evaluation_text),
            # FadeOut(direction_text),
        self.play(
            FadeOut(dr_explanation[0]),
            FadeOut(dr_explanation[2]),
            FadeOut(parallel_text),
            dot_product_explanation[3].animate.shift(1.5*UP)
        )  # ⏱️ t = 3:42.00
        self.wait(1)  # ⏱️ t = 3:43.00
        
        # ===== MAIN MATHEMATICAL DERIVATION =====
        
        # Transform the integral equation to show specific Coulomb force - move to center-left
        
        integral_copy = integral_final.copy().next_to(dot_product_explanation[3],DOWN,buff=0.2)
        self.play(FadeInByLetter(integral_copy))  # ⏱️ t = 3:44.00
        self.wait(2)  # ⏱️ t = 3:45.00
        work_integral_2 = Tex(r"W = \int_{r_{\text{initial}}}^{r_{\text{final}}} |\vec{F}| dr", font_size=24, color=WHITE).move_to(integral_copy)
        work_integral_2[0].set_color_by_gradient(BLUE,GREEN)

        work_integral_2[3:17].set_color(GOLD)
        work_integral_2[17:21].set_color(RED)
        work_integral_2[21:24].set_color(GOLD)

        self.play(ReplacementTransform(integral_copy,work_integral_2),FadeOutByLetter(dot_product_explanation[3]))  # ⏱️ t = 3:47.00
        self.wait(4)  # ⏱️ t = 3:48.00
        self.play(work_integral_2.animate.shift(0.5*UP))  # ⏱️ t = 3:52.00
        coulomb_integral = Tex(
            r"W = \int_{r_{\text{initial}}}^{r_{\text{final}}} \frac{Q_1 Q_2}{4\pi \varepsilon_0 r^2} dr", 
            font_size=24, color=WHITE
        ).next_to(work_integral_2,DOWN,buff=0.2)

        # Color coding
        coulomb_integral[0].set_color_by_gradient(BLUE, GREEN)  # W
        coulomb_integral[3:17].set_color(GOLD)
        coulomb_integral[26].set_color(GOLD)
        coulomb_integral[28:30].set_color(GOLD)

        
        self.play(FadeInByLetter(coulomb_integral))  # ⏱️ t = 3:53.00
        self.wait(5)  # ⏱️ t = 3:54.00
        
        # Factor out constants
        factored_form = Tex(
            r"W = \frac{Q_1 Q_2}{4\pi\varepsilon_0} \int_{r_{\text{initial}}}^{r_{\text{final}}} \frac{1}{r^2} dr", 
            font_size=24, color=WHITE
        ).move_to(coulomb_integral)
        
        # Color the factored version
        factored_form[0].set_color_by_gradient(BLUE, GREEN)  # W

        factored_form[12:26].set_color(GOLD)  # dr
        factored_form[28].set_color(GOLD)  # dr
        factored_form[30:32].set_color(GOLD)  # dr


        self.play(ReplacementTransform(coulomb_integral, factored_form))  # ⏱️ t = 3:59.00
        self.wait(14)  # ⏱️ t = 4:00.00
        
        # Show the integration step
        integration_step = Tex(
            r"\int \frac{1}{r^2} dr = -\frac{1}{r}", 
            font_size=20, color=YELLOW
        ).next_to(factored_form, DOWN, buff=0.4)
        integration_step[3].set_color(GOLD)
        integration_step[5:7].set_color(GOLD)
        integration_step[11].set_color(GOLD)

        self.play(FadeIn(integration_step))  # ⏱️ t = 4:14.00
        self.wait(3)  # ⏱️ t = 4:15.00
        
        # Apply limits
        with_limits = Tex(
            r"W = \frac{Q_1 Q_2}{4\pi\varepsilon_0} \left[-\frac{1}{r}\right]_{r_{\text{initial}}}^{r_{\text{final}}}", 
            font_size=20, color=WHITE
        ).next_to(integration_step, DOWN, buff=0.3)
        
        # Color the result
        with_limits[0].set_color_by_gradient(BLUE, GREEN)  # W
        with_limits[15].set_color(GOLD)
        with_limits[17:31].set_color(GOLD)

        # with_limits[4:6].set_color(RED)      # Q_1
        # with_limits[6:8].set_color(BLUE)     # Q_2
        
        self.play(FadeIn(with_limits))  # ⏱️ t = 4:18.00
        self.play(FadeOutByLetter(integration_step),with_limits.animate.move_to(integration_step))  # ⏱️ t = 4:19.00
        self.wait(3)  # ⏱️ t = 4:20.00
        
        # Expand the brackets
        expanded_form = Tex(
            r"W = \frac{Q_1 Q_2}{4\pi\varepsilon_0} \left(-\frac{1}{r_{\text{final}}} + \frac{1}{r_{\text{initial}}}\right)", 
            font_size=20, color=WHITE
        ).next_to(with_limits, DOWN, buff=0.3)
        
        # Color the expanded form
        expanded_form[0].set_color_by_gradient(BLUE, GREEN)  # W
        # expanded_form[4:6].set_color(RED)      # Q_1
        # expanded_form[6:8].set_color(BLUE)     # Q_2
        expanded_form[15:21].set_color(GOLD)
        expanded_form[24:32].set_color(GOLD)

        
        self.play(FadeIn(expanded_form))  # ⏱️ t = 4:23.00
        self.wait(1)  # ⏱️ t = 4:24.00
        
        # Final simplified form
        final_work_form = Tex(
            r"W = \frac{Q_1 Q_2}{4\pi\varepsilon_0} \left(\frac{1}{r_{\text{initial}}} - \frac{1}{r_{\text{final}}}\right)", 
            font_size=22, color=WHITE
        ).next_to(expanded_form, DOWN, buff=0.3)
        final_work_form[14:22].set_color(GOLD)
        final_work_form[25:31].set_color(GOLD)
        
        # Color and highlight the final form
        final_work_form[0].set_color_by_gradient(BLUE, GREEN)  # W
        # final_work_form[4:6].set_color(RED)      # Q_1
        # final_work_form[6:8].set_color(BLUE)     # Q_2
        
        # Add a box around final work expression
        work_box = SurroundingRectangle(final_work_form, stroke_width=3, buff=0.1).set_color_by_gradient(BLUE,GREEN)
        
        self.play(
            FadeIn(final_work_form),
            DrawBorderThenFill(work_box)
        )  # ⏱️ t = 4:25.00
        self.wait(8)  # ⏱️ t = 4:26.00
        
        # ===== POTENTIAL ENERGY DERIVATION =====
        
        # Clear some equations to make room
        self.play(
            FadeOutByLetter(with_limits), 
            FadeOutByLetter(expanded_form),
            FadeOutByLetter(work_integral_2),
            FadeOutByLetter(integral_copy),
            FadeOutByLetter(factored_form),
            final_work_form.animate.shift(3.3*UP),
            work_box.animate.shift(3.3*UP)
        )  # ⏱️ t = 4:34.00
        self.wait(7)  # ⏱️ t = 4:35.00
        
        # Change in potential energy relationship
        pe_relationship = Tex(
            r"\Delta U = -W", 
            font_size=22, color=ORANGE
        ).next_to(final_work_form, DOWN, buff=0.5)
        pe_relationship[0:2].set_color(PURPLE)
        pe_relationship[4].set_color_by_gradient(BLUE,GREEN)

        
        self.play(FadeIn(pe_relationship))  # ⏱️ t = 4:42.00
        self.wait(5)  # ⏱️ t = 4:43.00
        
        # Substitute the work expression
        # delta_u_expression = Tex(
        #     r"\Delta U = -\frac{k Q_1 Q_2}{4\pi\varepsilon_0} \left(\frac{1}{r_1} - \frac{1}{r_2}\right)", 
        #     font_size=20, color=ORANGE
        # ).next_to(pe_relationship, DOWN, buff=0.3)
        
        # delta_u_expression[3:5].set_color(RED)      # Q_1
        # delta_u_expression[5:7].set_color(BLUE)     # Q_2
        
        # self.play(FadeIn(delta_u_expression))
        # self.wait(2)
        
        # Rearrange to show the form we expect
        rearranged_form = Tex(
            r"\Delta U = \frac{Q_1 Q_2}{4\pi\varepsilon_0} \left(\frac{1}{r_{\text{final}}} - \frac{1}{r_{\text{initial}}}\right)", 
            font_size=20, color=ORANGE
        ).next_to(pe_relationship, DOWN, buff=0.3)
        rearranged_form[0:2].set_color(PURPLE)
        rearranged_form[15:21].set_color(GOLD)
        rearranged_form[24:32].set_color(GOLD)

        # rearranged_form[3:5].set_color(RED)      # Q_1
        # rearranged_form[5:7].set_color(BLUE)     # Q_2
        
        self.play(FadeIn(rearranged_form))  # ⏱️ t = 4:48.00
        self.wait(7)  # ⏱️ t = 4:49.00
        
        # Show that Delta U = U(P2) - U(P1)
        delta_u_definition = Tex(
            r"\Delta U = U(r_{\text{final}}) - U(r_{\text{initial}})", 
            font_size=20, color=WHITE
        ).next_to(rearranged_form, DOWN, buff=0.4)
        delta_u_definition[0:2].set_color(PURPLE)
        delta_u_definition[3].set_color(PURPLE)
        delta_u_definition[5:11].set_color(GOLD)
        delta_u_definition[13].set_color(PURPLE)
        delta_u_definition[15:23].set_color(GOLD)



        
        self.play(FadeIn(delta_u_definition))  # ⏱️ t = 4:56.00
        self.wait(13)  # ⏱️ t = 4:57.00
        
        # Identify the potential energies at each point
        u_at_p1 = Tex(
            r"U(r_{\text{initial}}) = \frac{Q_1 Q_2}{4\pi\varepsilon_0 r_{\text{initial}}},", 
            font_size=18, color=TEAL
        ).next_to(delta_u_definition, DOWN, buff=0.3)
        
        u_at_p2 = Tex(
            r"U(r_{\text{final}}) = \frac{Q_1 Q_2}{4\pi\varepsilon_0 r_{\text{final}}}", 
            font_size=18, color=TEAL
        ).next_to(u_at_p1, DOWN, buff=0.2)

        u_at_p1[0].set_color(PURPLE)
        u_at_p1[2:10].set_color(GOLD)
        u_at_p1[21:29].set_color(GOLD)
        u_at_p2[0].set_color(PURPLE)
        u_at_p2[2:8].set_color(GOLD)
        u_at_p2[19:26].set_color(GOLD)
        
        # Color the individual potential energies
        # u_at_p1[3:5].set_color(RED)      # Q_1
        # u_at_p1[5:7].set_color(BLUE)     # Q_2
        # u_at_p2[3:5].set_color(RED)      # Q_1
        # u_at_p2[5:7].set_color(BLUE)     # Q_2
        
        self.play(FadeInByLetter(u_at_p1))  # ⏱️ t = 5:10.00
        self.wait(5)  # ⏱️ t = 5:11.00
        self.play(FadeInByLetter(u_at_p2))  # ⏱️ t = 5:16.00
        self.wait(7)  # ⏱️ t = 5:17.00
        
        # General expression for potential energy
        general_u = Tex(
            r"U(r) = \frac{Q_1 Q_2}{4\pi\varepsilon_0 r}", 
            font_size=22, color=GOLD
        ).next_to(delta_u_definition, DOWN, buff=0.4)

        general_u[0].set_color(PURPLE)
        general_u[2].set_color(GOLD)
        general_u[14].set_color(GOLD)

        # general_u[3:5].set_color(RED)      # Q_1
        # general_u[5:7].set_color(BLUE)     # Q_2
        
        # Add a special box around the general expression
        general_u_box = SurroundingRectangle(general_u, stroke_width=3, buff=0.1).set_color_by_gradient(PURPLE,RED)
        
        self.play(
            FadeInByLetter(general_u),
            DrawBorderThenFill(general_u_box),FadeOutByLetter(u_at_p1),FadeOutByLetter(u_at_p2)
        )  # ⏱️ t = 5:24.00
        self.wait(3)  # ⏱️ t = 5:25.00
        self.play(FadeOutByLetter(delta_u_definition),FadeOutByLetter(rearranged_form),FadeOutByLetter(pe_relationship),FadeOutByLetter(final_work_form),FadeOut(work_box),general_u.animate.shift(3*UP),general_u_box.animate.shift(3*UP))  # ⏱️ t = 5:28.00
        
        # Final explanation text
        final_explanation = TexText(
            "Electrical potential energy of a test charge $Q_2$\\\\in a point charge $Q_1$'s electric field.", 
            font_size=24, color=YELLOW
        ).next_to(general_u_box, DOWN, buff=0.3)
        
        self.play(FadeIn(final_explanation))  # ⏱️ t = 5:29.00
        self.wait(3)  # ⏱️ t = 5:30.00
        
        # Hint at more general derivation
        general_hint = TexText(
            "A more general expression can be derived\\\\using a very neat trick...", 
            font_size=24
        ).next_to(final_explanation, DOWN, buff=0.5)
        # Transform title to "Electrical Potential Energy" and fade out work definition
        new_title = TexText("Electrical potential energy", font_size=48, color=WHITE).to_edge(UP, buff=0.8)
        new_title.set_color_by_gradient(PURPLE, RED)
        
        self.play(
            ReplacementTransform(title, new_title),
            FadeOut(integral_final),
            FadeOut(final_box)
        )  # ⏱️ t = 5:33.00
        self.wait(3)  # ⏱️ t = 5:34.00
        self.play(FadeIn(general_hint))  # ⏱️ t = 5:37.00
        self.wait(7)  # ⏱️ t = 5:38.00
        # Clear some space and add evaluation text in lower left
        evaluation_text_2 = TexText(r"\underline{Electrical potential energy, generally:}", 
                                font_size=30, color=YELLOW).to_corner(DL).shift(UP*4)
        self.play(ReplacementTransform(evaluation_text,evaluation_text_2),FadeOutByLetter(general_hint),FadeOutByLetter(final_explanation),FadeOutByLetter(general_u),FadeOut(general_u_box))  # ⏱️ t = 5:45.00


        # Return to work integral
        work_integral = Tex(
            r"W = \int_{r_{\text{initial}}}^{r_{\text{final}}} \vec{F} \cdot d\vec{r}",
            font_size=32, color=WHITE
        ).next_to(evaluation_text_2,DOWN,buff=0.2)
        work_integral[0].set_color_by_gradient(BLUE, GREEN)  # W
        work_integral[3:17].set_color(GOLD)
        work_integral[17:19].set_color(RED)
        work_integral[20:23].set_color(GOLD)  # dr
        
        self.play(
            FadeInByLetter(work_integral)
        )  # ⏱️ t = 5:46.00
        self.wait(8)  # ⏱️ t = 5:47.00

        # Show F = Q2E substitution
        force_eq = Tex(
            r"\vec{F} = Q_2\vec{E}",
            font_size=28, color=WHITE
        ).next_to(work_integral, DOWN, buff=0.4)
        force_eq[0:2].set_color(RED)  # F
        # force_eq[3:5].set_color(BLUE)  # Q2
        force_eq[5:7].set_color(YELLOW)  # E

        self.play(FadeIn(force_eq))  # ⏱️ t = 5:55.00
        self.wait(6)  # ⏱️ t = 5:56.00

        # Transform work equation
        work_with_field = Tex(
            r"W = Q_2\int_{r_{\text{initial}}}^{r_{\text{final}}} \vec{E} \cdot d\vec{r}",
            font_size=32, color=WHITE
        ).move_to(work_integral)
        work_with_field[0].set_color_by_gradient(BLUE, GREEN)  # W
        work_with_field[5:19].set_color(GOLD)  # Q2
        work_with_field[19:21].set_color(YELLOW)  # E
        work_with_field[22:25].set_color(GOLD)  # dr

        self.play(ReplacementTransform(work_integral, work_with_field))  # ⏱️ t = 6:02.00
        self.wait(5)  # ⏱️ t = 6:03.00

        # Show ΔU = -W relationship
        delta_u_eq = Tex(
            r"\Delta U = -Q_2\int_{r_{\text{initial}}}^{r_{\text{final}}} \vec{E} \cdot d\vec{r}",
            font_size=32, color=WHITE
        ).next_to(work_with_field, DOWN, buff=0.4)
        delta_u_eq[0:2].set_color(PURPLE)  # ΔU
        delta_u_eq[7:21].set_color(GOLD)  # Q2
        delta_u_eq[21:23].set_color(YELLOW)  # E
        delta_u_eq[24:27].set_color(GOLD)  # dr

        self.play(
            FadeOut(force_eq),
            FadeIn(delta_u_eq)
        )  # ⏱️ t = 6:08.00
        self.wait(3)  # ⏱️ t = 6:09.00

        # Show U(r2) - U(r1) relationship
        u_diff_eq = Tex(
            r"\Delta U = U(r_{\text{final}}) - U(r_{\text{initial}})",
            font_size=32, color=WHITE
        ).next_to(delta_u_eq, DOWN, buff=0.4)
        u_diff_eq[0:2].set_color(PURPLE)  # ΔU
        u_diff_eq[3].set_color(PURPLE)  # U
        u_diff_eq[5:11].set_color(GOLD)  # r2
        u_diff_eq[13].set_color(PURPLE)  # U
        u_diff_eq[15:23].set_color(GOLD)  # r1

        self.play(FadeIn(u_diff_eq))  # ⏱️ t = 6:12.00
        self.wait(2)  # ⏱️ t = 6:13.00

        # Animate r_initial moving to infinity with visual demonstration
        # First show the infinity transformation text
        infinity_text = Tex(
            r"r_{\text{initial}} \rightarrow \infty \\ U(r_{\text{initial}}) \rightarrow 0",
            font_size=24
        ).next_to(u_diff_eq, RIGHT, buff=0.5)
        infinity_text[0:8].set_color(GOLD)
        infinity_text[10].set_color(PURPLE)
        infinity_text[12:20].set_color(GOLD)
        # self.add(infinity_text)
        # Get current positions from existing scene elements
        current_r1_pos = r1_dot.get_center()
        current_r2_pos = r2_dot.get_center()
        
        # Create animation for r1 dot moving off screen to the right (positive infinity)
        offscreen_pos = current_r1_pos + RIGHT * 7  # Move far off screen to the right
        
        # Create new displacement arrow that will update during animation
        def get_updated_displacement_arrow():
            start_pos = r1_dot.get_center()
            end_pos = current_r2_pos
            return Arrow(
                start=start_pos,
                end=end_pos,
                color=GOLD,
                stroke_width=4,
                buff=0
            )
        
        # Update the graph to show extended x-axis and new area
        # First, let's extend the x-axis of the existing graph to the right
        extended_x_range = [0, 8]  # Extend right to accommodate r1 → +∞
        new_axes = Axes(
            x_range=extended_x_range,
            y_range=[0, 1.0],
            axis_config={"color": WHITE, "stroke_width": 2, "include_ticks": False},
        ).shift(5.2*RIGHT+DOWN)
        
        # Create extended Coulomb curve
        def coulomb_force_extended(x):
            if x >= 7:  # Far right region (approaching infinity)
                return 0.8 / (x + 1)**1.5
            else:
                return 0.8 / (0.5 + x)**1.5
        
        # Create points for the extended Coulomb curve
        x_values_extended = np.linspace(2.6, 7, 200)
        extended_curve_points = []
        for x in x_values_extended:
            point = new_axes.c2p(x, coulomb_force_extended(x))
            extended_curve_points.append(point)
        
        extended_coulomb_curve = VMobject()
        extended_coulomb_curve.set_points_as_corners(extended_curve_points)
        extended_coulomb_curve.set_color(BLUE)
        extended_coulomb_curve.set_stroke(width=3)
        
        # Create new area under curve from r2 to far right (representing +∞)
        r2_x_coord = 2.6  # Approximate x-coordinate for r2 on the graph
        right_limit = 7    # Far right representing positive infinity
        
        new_area_points = []
        new_area_points.append(new_axes.c2p(r2_x_coord, 0))  # Start from bottom at r2
        
        # Add curve points from r2 to right (infinity)
        x_vals_for_area = np.linspace(r2_x_coord, right_limit, 100)
        for x in x_vals_for_area:
            new_area_points.append(new_axes.c2p(x, coulomb_force_extended(x)))
        
        # Close the area
        new_area_points.append(new_axes.c2p(right_limit, 0))
        
        new_area_under_curve = Polygon(*new_area_points, color=YELLOW, fill_opacity=0.6, stroke_width=0).set_color_by_gradient(BLUE, GREEN)
        new_work_label = Tex("W", font_size=32, color=RED).move_to(new_area_under_curve.get_center())
        
        # First, fade in the infinity text
        self.wait(21)  # ⏱️ t = 6:15.00
        self.play(FadeInByLetter(infinity_text))  # ⏱️ t = 6:36.00
        self.wait(5)  # ⏱️ t = 6:37.00
        
        # Create the coordinated animation
            # Move r1 dot off screen
            # Transform the graph elements
            # Update displacement arrow to follow r1
        self.play(
            r1_dot.animate.move_to(offscreen_pos),
            r1_label.animate.move_to(offscreen_pos),
            displacement_label.animate.shift(3*RIGHT),
            ReplacementTransform(axes, new_axes),
            ReplacementTransform(coulomb_curve, extended_coulomb_curve),
            ReplacementTransform(area_under_curve, new_area_under_curve),
            ReplacementTransform(work_label, new_work_label),
            UpdateFromAlphaFunc(displacement_arrow, lambda mob, alpha: mob.become(
                Arrow(
                    start=current_r1_pos + alpha * (offscreen_pos - current_r1_pos),
                    end=current_r2_pos,
                    color=GOLD,
                    stroke_width=4,
                    buff=0
                )
            )),
            run_time=3
        )  # ⏱️ t = 6:42.00
        
        # Update the references for later use
        axes = new_axes
        coulomb_curve = extended_coulomb_curve
        area_under_curve = new_area_under_curve
        work_label = new_work_label
        
        self.wait(3)  # ⏱️ t = 6:45.00
        
        # Transform the three equations to their infinity versions
        # Updated Work equation with infinity limit
        work_infinity = Tex(
            r"W = Q_2\int_{\infty}^{r_{\text{final}}} \vec{E} \cdot d\vec{r}",
            font_size=32, color=WHITE
        ).move_to(work_with_field)
        work_infinity[0].set_color_by_gradient(BLUE, GREEN)  # W
        work_infinity[5:12].set_color(GOLD)  # E
        work_infinity[12:14].set_color(YELLOW)  # dr
        work_infinity[15:18].set_color(GOLD)  # E


        # Updated Delta U equation with infinity limit
        delta_u_infinity = Tex(
            r"\Delta U = -Q_2\int_{\infty}^{r_{\text{final}}} \vec{E} \cdot d\vec{r}",
            font_size=32, color=WHITE
        ).move_to(delta_u_eq)
        delta_u_infinity[0:2].set_color(PURPLE)  # ΔU
        delta_u_infinity[7:14].set_color(GOLD)  # E
        delta_u_infinity[14:16].set_color(YELLOW)  # dr
        delta_u_infinity[17:20].set_color(GOLD)  # E
        
        # Updated U difference equation (simplified to just U(r_final))
        u_final_only = Tex(
            r"\Delta U = U(r_{\text{final}})",
            font_size=32, color=WHITE
        ).move_to(u_diff_eq)
        u_final_only[0:2].set_color(PURPLE)  # ΔU
        u_final_only[3].set_color(PURPLE)  # U
        u_final_only[5:11].set_color(GOLD)  # r_final
        
        self.play(
            ReplacementTransform(work_with_field, work_infinity),
            ReplacementTransform(delta_u_eq, delta_u_infinity),
            ReplacementTransform(u_diff_eq, u_final_only)
        )  # ⏱️ t = 6:48.00
        self.wait(6)  # ⏱️ t = 6:49.00

        # Fade in the final U(r) equation below the other equations
        final_u_eq = Tex(
            r"U(r_{\text{final}}) = -Q_2\int_{\infty}^{r_{\text{final}}} \vec{E} \cdot d\vec{r}",
            font_size=32, color=WHITE
        ).next_to(u_final_only, DOWN, buff=0.6)
        final_u_eq[0].set_color(PURPLE)  # U
        final_u_eq[2:8].set_color(GOLD)  # r
        final_u_eq[14:21].set_color(GOLD)  # r
        final_u_eq[21:23].set_color(YELLOW)  # E
        final_u_eq[24:27].set_color(GOLD)  # dr
        
        self.play(FadeInByLetter(final_u_eq))  # ⏱️ t = 6:55.00
        self.wait(1)  # ⏱️ t = 6:56.00
        
        # Draw box around final equation
        final_u_box = SurroundingRectangle(
            final_u_eq,
            stroke_width=3,
            buff=0.1
        ).set_color_by_gradient(PURPLE,RED)
        
        self.play(DrawBorderThenFill(final_u_box))  # ⏱️ t = 6:57.00
        self.wait(7)  # ⏱️ t = 6:58.00
        
        # Fade out the three transformed equations above
        self.play(
            FadeOutByLetter(work_infinity),
            FadeOutByLetter(delta_u_infinity),
            FadeOutByLetter(u_final_only),
            FadeOutByLetter(infinity_text)
        )  # ⏱️ t = 7:05.00
        
        # Shift up the final equation and its box
        self.play(
            final_u_eq.animate.shift(UP * 3),
            final_u_box.animate.shift(UP * 3)
        )  # ⏱️ t = 7:06.00
        self.wait(3)  # ⏱️ t = 7:07.00
        
        # Add explanation text
        explanation = TexText(
            r"Energy required to move a point charge $Q_2$ \\ from $\infty$ to a position $r$ in the field $\vec{E}$.",
            font_size=24,
            color=YELLOW
        ).next_to(final_u_box, DOWN, buff=0.4)
        explanation[50].set_color(GOLD)
        explanation[61:63].set_color(YELLOW)

        self.play(FadeInByLetter(explanation))  # ⏱️ t = 7:10.00
        self.wait(15)  # ⏱️ t = 7:11.00
        
        # Final comprehensive fade out of all remaining objects
        self.play(
            FadeOut(source_charge),
            FadeOut(source_label),
            FadeOut(test_charge),
            FadeOut(test_label),
            FadeOut(displacement_arrow),
            FadeOut(displacement_label),
            FadeOut(final_force_arrow),
            FadeOut(final_force_label),
            FadeOut(r2_dot),
            FadeOut(r2_label),
            FadeOut(axes),
            FadeOut(x_label),
            FadeOut(y_label),
            FadeOut(coulomb_curve),
            FadeOut(area_under_curve),
            FadeOut(work_label),
            FadeOut(final_u_eq),
            FadeOut(final_u_box),
            FadeOut(explanation),
            FadeOutByLetter(new_title),
            FadeOutByLetter(evaluation_text_2),
            run_time=1
        )  # ⏱️ t = 7:26.00
        
        self.wait(1)  # ⏱️ t = 7:27.00


class ElectricPotential4(InteractiveScene):
    def construct(self):

        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_4_Potential/audio_revamp/Electric_Potential_revamp_4.mp3')

        self.wait(1)  # ⏱️ t = 0:00.00
        
        # Title matching previous scene style
        title = TexText("Parallel plate capacitor", font_size=48, color=WHITE).to_edge(UP, buff=0.8)
        title.set_color_by_gradient(PURPLE, RED)
        self.play(FadeInByLetter(title))  # ⏱️ t = 0:01.00
        self.wait(1)  # ⏱️ t = 0:02.00
        
        # Helper functions for field lines (from electric fields scene)
        def generate_discrete_line_charge(x_start, x_end, y_offset, total_charge, num_points):
            charges = []
            x_positions = np.linspace(x_start, x_end, num_points)
            charge_per_point = total_charge / num_points
            for x in x_positions:
                charges.append((np.array([x, y_offset, 0]), charge_per_point))
            return charges
        
        def point_charge_field(pos, charge_pos, charge_val):
            r_vec = pos - charge_pos
            r_mag = np.linalg.norm(r_vec)
            if r_mag < 0.1:
                return np.array([0, 0, 0])
            r_hat = r_vec / r_mag
            k_scaled = 0.8
            return k_scaled * charge_val / (r_mag**2) * r_hat
        
        def calculate_field_at_point(pos, charges):
            total_field = np.array([0.0, 0.0, 0.0])
            for charge_pos, charge_val in charges:
                total_field += point_charge_field(pos, charge_pos, charge_val)
            return total_field
        
        def create_field_line_from_point(start_point, charges, step_size=0.05, max_steps=200, backward=False):
            points = [start_point]
            current_point = start_point.copy()
            
            for step in range(max_steps):
                field = calculate_field_at_point(current_point, charges)
                
                if np.linalg.norm(field) < 0.01:
                    break
                
                field_normalized = field / np.linalg.norm(field)
                if backward:
                    field_normalized = -field_normalized
                    
                next_point = current_point + step_size * field_normalized
                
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
        
        def create_field_line_mobject(points, arrow_interval=25, arrow_size=0.4, reverse_arrows=False):
            if len(points) < 2:
                return VGroup()
                
            line = VMobject()
            line.set_points_as_corners(points)
            line.set_stroke(BLUE, width=2)
            arrows = VGroup()
            for i in range(arrow_interval, len(points) - 1, arrow_interval):
                if reverse_arrows:
                    start = points[i + 1]
                    end = points[i]
                else:
                    start = points[i]
                    end = points[i + 1]
                
                direction = end - start
                if np.linalg.norm(direction) > 0:
                    angle = np.arctan2(direction[1], direction[0])
                    arrow = Polygon(
                        [0, 0.15, 0],
                        [-0.15, -0.15, 0],
                        [0.15, -0.15, 0]
                    )
                    arrow.scale(arrow_size)
                    arrow.set_fill(WHITE, opacity=1).set_color(BLUE)
                    arrow.set_stroke(width=0)
                    midpoint = (start + end) / 2
                    arrow.move_to(midpoint)
                    arrow.rotate(angle - np.pi / 2, about_point=arrow.get_center())
                    arrows.add(arrow)
            return VGroup(line, arrows)
        
        # Create finite parallel plate capacitor (from electric fields scene)
        line_length = 5
        wire_start = -line_length / 2
        wire_end = line_length / 2
        offset = 1.5
        plate_height = 0.15
        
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
        )  # ⏱️ t = 0:03.00
        self.wait(1)  # ⏱️ t = 0:04.00
        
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
            
            # # Above negative plate
            # start_point_above_neg = np.array([x, -offset + epsilon, 0])
            # points_above_neg = create_field_line_from_point(start_point_above_neg, charges, backward=True)
            # if len(points_above_neg) > 3:
            #     field_lines.add(create_field_line_mobject(points_above_neg, reverse_arrows=True))
        
        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in field_lines], lag_ratio=0.05),
            run_time=3
        )  # ⏱️ t = 0:05.00
        self.wait(10)  # ⏱️ t = 0:08.00
        
        # Highlight uniform field region between plates
        uniform_region = Rectangle(
            width=line_length - 2,
            height=2 * offset - 1,
            color=YELLOW,
            stroke_color=YELLOW,
            fill_opacity=0.1
        ).move_to(np.array([0, 0, 0]))
        
        uniform_text = TexText("Approximately uniform field", font_size=24, color=YELLOW)
        
        self.play(
            DrawBorderThenFill(uniform_region),
            FadeInByLetter(uniform_text)
        )  # ⏱️ t = 0:18.00
        self.wait(4)  # ⏱️ t = 0:19.00
        
        # Highlight non-uniform regions outside
        outside_text = TexText("Non-uniform field outside", font_size=24, color=ORANGE).shift(3*DOWN)
        non_uniform_region = uniform_region.copy().shift(3*DOWN)

        
        self.play(
            FadeInByLetter(outside_text),
            FadeIn(non_uniform_region)
        )  # ⏱️ t = 0:23.00
        self.wait(2)  # ⏱️ t = 0:24.00
        
        self.play(
            FadeOut(outside_text),
            FadeOut(uniform_region),
            FadeOutByLetter(uniform_text),
            FadeOut(non_uniform_region)
        )  # ⏱️ t = 0:26.00
        
        # Add test charge for potential energy calculation
        test_charge = Dot(np.array([-0.25, 1.3, 0]), radius=0.1, fill_color=MAROON)
        test_label = Tex(r"Q_2", font_size=24, color=WHITE).next_to(test_charge,RIGHT,buff=0.05)
        force_arrow = Arrow(
            start=test_charge.get_bottom()+ np.array([0, 0.25, 0]),
            end=test_charge.get_bottom()+ np.array([0, -1, 0]),
            color=RED,
            stroke_width=2
        )
        force_arrow_label = Tex(r"\vec{F}", font_size=24, color=WHITE).next_to(force_arrow,RIGHT,buff=0.05).set_color(RED)
        self.play(
            DrawBorderThenFill(test_charge),
            FadeInByLetter(test_label)
        )  # ⏱️ t = 0:27.00
        self.play(FadeIn(force_arrow),FadeIn(force_arrow_label))  # ⏱️ t = 0:28.00
        self.wait(2)  # ⏱️ t = 0:29.00
        self.play(test_charge.animate.shift(2.65*DOWN),test_label.animate.shift(2.65*DOWN),force_arrow.animate.shift(2.65*DOWN),force_arrow_label.animate.shift(2.65*DOWN))  # ⏱️ t = 0:31.00
        self.play(FadeOut(force_arrow),FadeOut(force_arrow_label),FadeOut(test_charge),FadeOut(test_label),run_time=0.3)  # ⏱️ t = 0:32.00
        test_charge.shift(2.65*UP)
        test_label.shift(2.65*UP)
        force_arrow.shift(2.65*UP)
        force_arrow_label.shift(2.65*UP)
        self.play(FadeIn(force_arrow),FadeIn(force_arrow_label),FadeIn(test_charge),FadeIn(test_label),run_time=0.3)  # ⏱️ t = 0:32.30

        # Show coordinate system with r = 0 at positive plate
        r_zero_marker = Dot(np.array([0, offset, 0]), radius=0.08, color=WHITE)
        r_zero_label = Tex(r"r = 0", font_size=24, color=WHITE).next_to(r_zero_marker, UP, buff=0.2)
        r_zero_label[0].set_color(GOLD)
        r_d_marker = Dot(np.array([0, -offset, 0]), radius=0.08, color=WHITE)
        r_d_label = Tex(r"r = d", font_size=24, color=WHITE).next_to(r_d_marker, DOWN, buff=0.2)
        r_d_label[0].set_color(GOLD)

        delta_u_eq = Tex(
            r"\Delta U = -Q_2\int_{r_{\text{initial}}}^{r_{\text{final}}} \vec{E} \cdot d\vec{r}",
            font_size=32, color=WHITE
        ).shift(5*RIGHT+1*UP)
        delta_u_eq[0:2].set_color(PURPLE)  # ΔU
        delta_u_eq[7:21].set_color(GOLD)  # Q2
        delta_u_eq[21:23].set_color(YELLOW)  # E
        delta_u_eq[24:27].set_color(GOLD)  # dr
        self.wait(3.4)  # ⏱️ t = 0:32.60
        self.play(FadeInByLetter(delta_u_eq))  # ⏱️ t = 0:36.00
        self.wait(6)  # ⏱️ t = 0:37.00
        self.play(
            FadeIn(r_zero_marker), FadeInByLetter(r_zero_label),
            FadeIn(r_d_marker), FadeInByLetter(r_d_label)
        )  # ⏱️ t = 0:43.00
        self.wait(10)  # ⏱️ t = 0:44.00
        
        # Show potential energy calculation
        pe_eq_start = Tex(
            r"\Delta U = -Q_2 \int_0^d \vec{E} \cdot d\vec{r}",
            font_size=32, color=WHITE
        ).move_to(delta_u_eq)
        pe_eq_start[0:2].set_color(PURPLE)  # ΔU
        pe_eq_start[7:9].set_color(GOLD)   # dr

        pe_eq_start[9:11].set_color(YELLOW) # E
        pe_eq_start[12:15].set_color(GOLD)   # dr
        
        self.play(ReplacementTransform(delta_u_eq,pe_eq_start))  # ⏱️ t = 0:54.00
        self.wait(6)  # ⏱️ t = 0:55.00
        
        # Show that E is constant and parallel to dr
        e_constant_eq = Tex(
            r"\vec{E} = E \hat{r}, \quad \vec{E} \cdot d\vec{r} = E \, dr",
            font_size=28, color=WHITE
        ).next_to(pe_eq_start, UP, buff=0.2)
        e_constant_eq[0:2].set_color(YELLOW)  # E vector
        e_constant_eq[3].set_color(YELLOW)    # E scalar
        e_constant_eq[4:6].set_color(GOLD)
        e_constant_eq[7:9].set_color(YELLOW) # E vector
        e_constant_eq[10:13].set_color(GOLD)   # dr
        e_constant_eq[14].set_color(YELLOW)    # E scalar
        e_constant_eq[15:17].set_color(GOLD)   # dr
        
        self.play(FadeInByLetter(e_constant_eq))  # ⏱️ t = 1:01.00
        self.wait(8)  # ⏱️ t = 1:02.00
        
        # Transform to simplified integral
        pe_eq_simple = Tex(
            r"\Delta U = -Q_2 E \int_0^d dr",
            font_size=32, color=WHITE
        ).move_to(pe_eq_start)
        pe_eq_simple[0:2].set_color(PURPLE)  # ΔU
        pe_eq_simple[6].set_color(YELLOW)    # E
        pe_eq_simple[8:12].set_color(GOLD)  # dr
        
        self.play(ReplacementTransform(pe_eq_start, pe_eq_simple))  # ⏱️ t = 1:10.00
        self.wait(10)  # ⏱️ t = 1:11.00
        
        # Show integration result
        pe_eq_result = Tex(
            r"\Delta U = -Q_2 E d",
            font_size=36, color=WHITE
        ).move_to(pe_eq_simple)
        pe_eq_result[0:2].set_color(PURPLE)  # ΔU
        pe_eq_result[6].set_color(YELLOW)    # E
        pe_eq_result[7].set_color(GOLD)      # d
        
        self.play(ReplacementTransform(pe_eq_simple, pe_eq_result))  # ⏱️ t = 1:21.00
        self.wait(2)  # ⏱️ t = 1:22.00
        # Add box around result
        pe_box = SurroundingRectangle(pe_eq_result, color=GOLD, stroke_width=3, buff=0.1).set_color_by_gradient(PURPLE,RED)
        self.play(DrawBorderThenFill(pe_box))  # ⏱️ t = 1:24.00
        self.wait(5)  # ⏱️ t = 1:25.00
        self.play(FadeOutByLetter(e_constant_eq))  # ⏱️ t = 1:30.00
        self.wait(4)  # ⏱️ t = 1:31.00
        # Show work done equation
        work_eq = Tex(
            r"W = Q_2 E d",
            font_size=36, color=WHITE
        ).next_to(pe_box, DOWN, buff=0.3)
        work_eq[0].set_color_by_gradient(BLUE, GREEN)  # W
        work_eq[4].set_color(YELLOW)    # E
        work_eq[5].set_color(GOLD)      # d
        
        # work_label = TexText("Work done by field:", font_size=24, color=WHITE).next_to(work_eq, UP, buff=0.1)
        work_box = SurroundingRectangle(work_eq, stroke_width=3, buff=0.1).set_color_by_gradient(BLUE,GREEN)

            # FadeInByLetter(work_label),
        self.play(
            FadeInByLetter(work_eq)
        )  # ⏱️ t = 1:35.00
        self.play(DrawBorderThenFill(work_box))  # ⏱️ t = 1:36.00
        self.wait(6)  # ⏱️ t = 1:37.00
        pe_eq_2 = Tex(
            r"U(r) = -Q_2 E \int_0^d dr",
            font_size=36, color=WHITE
        ).next_to(work_eq, DOWN, buff=0.15)
        pe_eq_2[0].set_color(PURPLE)  # ΔU
        pe_eq_2[2].set_color(GOLD)
        pe_eq_2[8].set_color(YELLOW)    # E
        pe_eq_2[10:14].set_color(GOLD)  # dr
        
        self.play(FadeInByLetter(pe_eq_2))  # ⏱️ t = 1:43.00
        self.wait(4)  # ⏱️ t = 1:44.00
        
        # Show integration result
        pe_eq_3 = Tex(
            r"U(r) = -Q_2 E r",
            font_size=36, color=WHITE
        ).move_to(pe_eq_2)
        pe_eq_3[0].set_color(PURPLE)  # ΔU
        pe_eq_3[2].set_color(GOLD)
        pe_eq_3[8].set_color(YELLOW)    # E
        pe_eq_3[9].set_color(GOLD)      # d
        self.play(ReplacementTransform(pe_eq_2,pe_eq_3))  # ⏱️ t = 1:48.00
        pe_eq_3_box = SurroundingRectangle(pe_eq_3, stroke_width=3, buff=0.1).set_color_by_gradient(PURPLE,RED)
        self.play(DrawBorderThenFill(pe_eq_3_box))  # ⏱️ t = 1:49.00




        self.wait(2)  # ⏱️ t = 1:50.00
        # Show problem with infinite field assumption

        
        # Transform to infinite plates scenario
        infinite_text = TexText("If field were uniform everywhere...", font_size=28, color=ORANGE).next_to(pe_eq_3_box, DOWN, buff=0.5)
        
        self.play(FadeInByLetter(infinite_text))  # ⏱️ t = 1:52.00
        
        # Show infinite plates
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
        
        infinite_plus_symbols = VGroup()
        infinite_minus_symbols = VGroup()
        
        for x in np.linspace(-screen_width/2 + 0.5, screen_width/2 - 0.5, 20):
            plus = Tex("+", color=WHITE).scale(0.6).move_to(np.array([x, offset, 0]))
            minus = Tex("-", color=WHITE).scale(0.8).move_to(np.array([x, -offset, 0]))
            infinite_plus_symbols.add(plus)
            infinite_minus_symbols.add(minus)
        self.wait(5)  # ⏱️ t = 1:53.00
        self.play(
            ReplacementTransform(pos_plate, infinite_pos_plate),
            ReplacementTransform(neg_plate, infinite_neg_plate),
            ReplacementTransform(pos_symbols, infinite_plus_symbols),
            ReplacementTransform(neg_symbols, infinite_minus_symbols),
            *[UnDrawBorderThenFadeFill(line) for line in field_lines],
            infinite_text.animate.shift(5*LEFT+1*DOWN),
            FadeOutByLetter(pe_eq_result),
            FadeOut(pe_box),
            FadeOut(work_box),
            FadeOutByLetter(work_eq),
            pe_eq_3.animate.shift(5*LEFT+2.5*DOWN),
            pe_eq_3_box.animate.shift(5*LEFT+2.5*DOWN)
        )  # ⏱️ t = 1:58.00
        self.wait(2)  # ⏱️ t = 1:59.00
        
        # Show uniform field lines everywhere
        uniform_field_lines = VGroup()
        line_spacing = 0.8
        
        for x in np.arange(-screen_width/2 + 0.5, screen_width/2 - 0.5, line_spacing):
            # Lines above positive plate
            start_above = np.array([x, offset + 0.1, 0])
            end_above = np.array([x, 4, 0])
            line_above = Line(start_above, end_above, stroke_width=2, color=BLUE)
            
            # Lines between plates
            start_between = np.array([x, offset - 0.1, 0])
            end_between = np.array([x, -offset + 0.1, 0])
            line_between = Line(start_between, end_between, stroke_width=2, color=BLUE)
            
            # Lines below negative plate
            start_below = np.array([x, -offset - 0.1, 0])
            end_below = np.array([x, -4, 0])
            line_below = Line(start_below, end_below, stroke_width=2, color=BLUE)
            
            # Add arrows
            for line in [line_above, line_between, line_below]:
                arrow = Polygon(
                    [0, 0.15, 0],
                    [-0.15, -0.15, 0],
                    [0.15, -0.15, 0]
                )
                arrow.scale(0.5)
                arrow.set_fill(BLUE, opacity=1)
                arrow.set_stroke(width=0)
                midpoint = (line.get_start() + line.get_end()) / 2
                arrow.move_to(midpoint)
                # Only rotate for the 'between plates' line
                if np.isclose(line.get_start()[1], offset - 0.1) and np.isclose(line.get_end()[1], -offset + 0.1):
                    arrow.rotate(-np.pi )
                uniform_field_lines.add(VGroup(line, arrow))
        
        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in uniform_field_lines], lag_ratio=0.02),
            run_time=2
        )  # ⏱️ t = 2:01.00
        self.wait(2)  # ⏱️ t = 2:03.00
        
        # Show infinity problem
        infinity_eq = Tex(
            r"U(\infty) = -Q_2 E \cdot \infty = -\infty",
            font_size=36, color=RED
        ).move_to(pe_eq_3)
        infinity_eq[0].set_color(PURPLE)
        infinity_eq[2].set_color(GOLD)
        infinity_eq[8].set_color(YELLOW)
        infinity_eq[10].set_color(GOLD)



        problem_text = TexText("Mathematics tells us our field equation is wrong!", font_size=24, color=RED).next_to(infinity_eq, DOWN, buff=0.3)
        
            # FadeInByLetter(problem_text)
        self.play(
            FadeOut(pe_eq_3_box),
            ReplacementTransform(pe_eq_3,infinity_eq)
        )  # ⏱️ t = 2:05.00
        self.wait(13)  # ⏱️ t = 2:06.00
        
        # Summary section
        self.play(
            *[FadeOut(mob) for mob in [
                infinite_pos_plate, infinite_neg_plate, infinite_plus_symbols, infinite_minus_symbols,
                test_charge, test_label, r_zero_marker, r_zero_label, r_d_marker, r_d_label,
                infinity_eq, infinite_text,force_arrow,force_arrow_label
            ]],
            *[UnDrawBorderThenFadeFill(line) for line in uniform_field_lines],
            FadeOutByLetter(title),run_time=2
        )  # ⏱️ t = 2:19.00
        self.wait(1)  # ⏱️ t = 2:21.00
        
        # # Clear existing equations and show summary
        # self.play(
        #     FadeOut(pe_eq_result),
        #     FadeOut(pe_box)
        # )
        
        # Transform title to summary
        summary_title = TexText("Summary so far", font_size=48, color=WHITE).to_edge(UP, buff=0.5)
        summary_title.set_color_by_gradient(YELLOW, GOLD)
        
        self.play(ReplacementTransform(title, summary_title))  # ⏱️ t = 2:22.00
        self.wait(1)  # ⏱️ t = 2:23.00
        
        # Create table with equations
        # Table structure: 4 columns x 4 rows
        # Headers: Quantity, General, Point charge, Capacitor
        # Rows: Work done by field, Change in potential energy, Electrical potential energy
        
        # Define table dimensions and positioning
        table_width = 12
        table_height = 6
        col_width = table_width / 4
        row_height = table_height / 4
        table_center = ORIGIN + DOWN * 0.5
        
        # Create table border
        table_border = Rectangle(
            width=table_width, 
            height=table_height,
            stroke_color=WHITE,
            stroke_width=2,
            fill_opacity=0
        ).move_to(table_center)
        
        # Create grid lines
        grid_lines = VGroup()
        
        # Vertical lines
        for i in range(1, 4):
            x_pos = table_center[0] - table_width/2 + i * col_width
            line = Line(
                start=[x_pos, table_center[1] + table_height/2, 0],
                end=[x_pos, table_center[1] - table_height/2, 0],
                stroke_color=WHITE,
                stroke_width=1
            )
            grid_lines.add(line)
        
        # Horizontal lines
        for i in range(1, 4):
            y_pos = table_center[1] + table_height/2 - i * row_height
            line = Line(
                start=[table_center[0] - table_width/2, y_pos, 0],
                end=[table_center[0] + table_width/2, y_pos, 0],
                stroke_color=WHITE,
                stroke_width=1
            )
            grid_lines.add(line)
        
        # Create table content
        # Helper function to get cell center
        def get_cell_center(row, col):
            x = table_center[0] - table_width/2 + (col + 0.5) * col_width
            y = table_center[1] + table_height/2 - (row + 0.5) * row_height
            return np.array([x, y, 0])
        
        # Headers (row 0)
        header_quantity = TexText("Quantity", font_size=32, color=YELLOW).move_to(get_cell_center(0, 0))
        header_general = TexText("General", font_size=32, color=YELLOW).move_to(get_cell_center(0, 1))
        header_point = TexText("Point charge", font_size=32, color=YELLOW).move_to(get_cell_center(0, 2))
        header_capacitor = TexText("Capacitor", font_size=32, color=YELLOW).move_to(get_cell_center(0, 3))
        
        # Row labels (column 0)
        label_work = TexText(r"Work done $W$ by electric \\ field on a test charge:", font_size=28).move_to(get_cell_center(1, 0))
        label_work.set_color_by_gradient(BLUE, GREEN)
        
        label_delta_u = TexText(r"Change in electrical \\ potential energy $\Delta U$:", font_size=28).move_to(get_cell_center(2, 0)).set_color_by_gradient(PURPLE,RED)
        
        label_u = TexText(r"Electrical potential \\ energy $U$:", font_size=28, color=PURPLE).move_to(get_cell_center(3, 0)).set_color_by_gradient(PURPLE,RED)
        
        # Equations
        # Row 1: Work done by field
        work_general = Tex(r"Q \int_{r_{\text{initial}}}^{r_{\text{final}}} \vec{E} \cdot d\vec{r}", font_size=28).move_to(get_cell_center(1, 1))
        work_general[2:16].set_color(GOLD)  # E
        work_general[16:18].set_color(YELLOW)  # dr
        work_general[19:22].set_color(GOLD)  # dr

        work_point = Tex(r"\frac{Q_1 Q_2}{4\pi\varepsilon_0}\left(\frac{1}{r_{\text{initial}}} - \frac{1}{r_{\text{final}}}\right)", font_size=28).move_to(get_cell_center(1, 2))
        work_point[12:20].set_color(GOLD)  # r2
        work_point[23:29].set_color(GOLD)
        
        work_capacitor = Tex(r"Q_2 E (r_{\text{final}} - r_{\text{initial}})", font_size=28).move_to(get_cell_center(1, 3))
        work_capacitor[2].set_color(YELLOW)  # E
        work_capacitor[4:10].set_color(GOLD)  # d
        work_capacitor[11:19].set_color(GOLD)  # d

        # Row 2: Change in potential energy
        delta_u_general = Tex(r"-W", font_size=28).move_to(get_cell_center(2, 1))
        delta_u_general[1].set_color_by_gradient(BLUE, GREEN)  # W
        
        delta_u_point = Tex(r"-\frac{Q_1 Q_2}{4\pi\varepsilon_0}\left(\frac{1}{r_{\text{initial}}} - \frac{1}{r_{\text{final}}}\right)", font_size=28).move_to(get_cell_center(2, 2))
        delta_u_point[13:21].set_color(GOLD)  # r1
        delta_u_point[24:30].set_color(GOLD)  # r2
        
        delta_u_capacitor = Tex(r"-Q_2 E (r_{\text{final}} - r_{\text{initial}})", font_size=28).move_to(get_cell_center(2, 3))
        delta_u_capacitor[3].set_color(YELLOW)  # E
        delta_u_capacitor[5:11].set_color(GOLD)  # d
        delta_u_capacitor[12:20].set_color(GOLD)  # d

        # Row 3: Electrical potential energy
        u_general = Tex(r"-Q \int_{\infty}^{r_{\text{final}}} \vec{E} \cdot d\vec{r}", font_size=28).move_to(get_cell_center(3, 1))
        u_general[3:10].set_color(GOLD)  # r
        u_general[10:12].set_color(YELLOW)  # E
        u_general[13:16].set_color(GOLD)  # dr
        
        u_point = Tex(r"\frac{Q_1 Q_2}{4\pi\varepsilon_0 r_{\text{final}}}", font_size=28).move_to(get_cell_center(3, 2))
        u_point[9:15].set_color(GOLD)  # r
        
        u_capacitor = Tex(r"-Q_2 E r_{\text{final}}", font_size=28).move_to(get_cell_center(3, 3))
        u_capacitor[3].set_color(YELLOW)  # E
        u_capacitor[4:10].set_color(GOLD)  # r
        
        # Draw table structure first
        self.play(DrawBorderThenFill(table_border))  # ⏱️ t = 2:24.00
        self.play(LaggedStart(*[DrawBorderThenFill(line) for line in grid_lines], lag_ratio=0.1))  # ⏱️ t = 2:25.00
        self.wait(1)  # ⏱️ t = 2:26.00
        
        # Add headers
        self.play(
            FadeInByLetter(header_quantity),
            FadeInByLetter(header_general),
            FadeInByLetter(header_point),
            FadeInByLetter(header_capacitor)
        )  # ⏱️ t = 2:27.00
        self.wait(1)  # ⏱️ t = 2:28.00
        
        # Add row labels
        self.play(
            FadeInByLetter(label_work),
            FadeInByLetter(label_delta_u),
            FadeInByLetter(label_u)
        )  # ⏱️ t = 2:29.00
        self.wait(9)  # ⏱️ t = 2:30.00
        
        # Add equations row by row
        # Work row
        self.play(FadeInByLetter(work_general))  # ⏱️ t = 2:39.00
        self.wait(11)  # ⏱️ t = 2:40.00
        self.play(FadeInByLetter(delta_u_general))  # ⏱️ t = 2:51.00
        self.wait(6)  # ⏱️ t = 2:52.00
        self.play(FadeInByLetter(u_general))  # ⏱️ t = 2:58.00

        self.wait(5)  # ⏱️ t = 2:59.00
        self.play(FadeInByLetter(work_point),FadeInByLetter(delta_u_point),FadeInByLetter(u_point))  # ⏱️ t = 3:04.00
        self.wait(1)  # ⏱️ t = 3:05.00
        self.play(FadeInByLetter(work_capacitor),FadeInByLetter(delta_u_capacitor),FadeInByLetter(u_capacitor))  # ⏱️ t = 3:06.00

        self.wait(9)  # ⏱️ t = 3:07.00
        
        # Final note
        final_note = TexText(
            r"All you only need is the equation for $\vec{E}$ for your system",
            font_size=28
        ).next_to(summary_title, DOWN, buff=0.1)
        final_note[30:32].set_color(YELLOW)
        
        self.play(FadeInByLetter(final_note))  # ⏱️ t = 3:16.00
        self.wait(6)  # ⏱️ t = 3:17.00
        
        # Final fade out
        self.play(
            FadeOutByLetter(summary_title),
            FadeOut(table_border),
            *[FadeOut(line) for line in grid_lines],
            FadeOutByLetter(header_quantity),
            FadeOutByLetter(header_general),
            FadeOutByLetter(header_point),
            FadeOutByLetter(header_capacitor),
            FadeOutByLetter(label_work),
            FadeOutByLetter(label_delta_u),
            FadeOutByLetter(label_u),
            FadeOutByLetter(work_general),
            FadeOutByLetter(work_point),
            FadeOutByLetter(work_capacitor),
            FadeOutByLetter(delta_u_general),
            FadeOutByLetter(delta_u_point),
            FadeOutByLetter(delta_u_capacitor),
            FadeOutByLetter(u_general),
            FadeOutByLetter(u_point),
            FadeOutByLetter(u_capacitor),
            FadeOutByLetter(final_note),
            run_time=2
        )  # ⏱️ t = 3:23.00
        self.wait(1)  # ⏱️ t = 3:25.00



class ElectricPotential5(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_4_Potential/audio_revamp/Electric_Potential_revamp_5.mp3')
        
        self.wait(1)  # ⏱️ t = 0:00.00
        
        # 1. Start with dipole setup (positive and negative charges)
        pos_charge_pos = np.array([-2.5, 0, 0])
        neg_charge_pos = np.array([2.5, 0, 0])
        
        # Create charge objects
        pos_charge = Dot(pos_charge_pos, radius=0.3, fill_color=MAROON_D)
        neg_charge = Dot(neg_charge_pos, radius=0.3, fill_color=BLUE_E)
        pos_label = Tex(r"+Q_1", font_size=32, color=WHITE).move_to(pos_charge_pos)
        neg_label = Tex(r"-Q_2", font_size=32, color=WHITE).move_to(neg_charge_pos)
        
        # Show charges
        self.play(
            DrawBorderThenFill(pos_charge),
            DrawBorderThenFill(neg_charge),
            FadeInByLetter(pos_label),
            FadeInByLetter(neg_label),
            run_time=1
        )  # ⏱️ t = 0:01.00
        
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
        
        def create_field_line_from_point(start_point, charges, step_size=0.03, max_steps=400):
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
        
        # 3. Generate dipole field lines (same as original)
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
        )  # ⏱️ t = 0:02.00
        self.wait(10)  # "Now. You might be wondering where we are going..."  # ⏱️ t = 0:04.00
        
        # 4. Add test charge
        test_charge_pos = np.array([0, 2.2, 0])
        test_charge = Dot(test_charge_pos, radius=0.25, fill_color=MAROON_D)
        test_label = Tex(r"+Q_3", font_size=28, color=WHITE).move_to(test_charge_pos)
        
        self.play(
            DrawBorderThenFill(test_charge),
            FadeInByLetter(test_label)
        )  # ⏱️ t = 0:14.00
        self.wait(15)  # "Well it turns out that considering..."  # ⏱️ t = 0:15.00
        self.play(
            LaggedStart(*[FadeOut(line) for line in field_lines], lag_ratio=0.05),
            run_time=2
        )  # ⏱️ t = 0:30.00
        # 5. Show electric field definition (brief reminder) - with color coding
        e_field_def = Tex(r"\vec{E} = \frac{\vec{F}}{Q_3}", font_size=36).to_edge(UP)
        e_field_def[0:2].set_color(YELLOW)  # E vector
        e_field_def[3:5].set_color(RED)     # F vector  
        e_field_underlay = SurroundingRectangle(e_field_def, color=BLACK, fill_opacity=0.75, fill_color=BLACK, buff=0.1)
        self.wait(1)  # ⏱️ t = 0:32.00
            # FadeIn(e_field_underlay),
        self.play(
            FadeInByLetter(e_field_def)
        )  # ⏱️ t = 0:33.00
        self.wait(9)  # "If you remember..."  # ⏱️ t = 0:34.00
        
        # 6. Transform to electric potential definition - with color coding
        potential_def = Tex(r"V = \frac{U_E}{Q_3}", font_size=36).to_edge(UP)
        potential_def[0].set_color(TEAL)     # V (new color for potential)
        potential_def[2:4].set_color(PURPLE) # U_E
        potential_underlay = SurroundingRectangle(potential_def, color=BLACK, fill_opacity=0.75, fill_color=BLACK, buff=0.1)
        
            # ReplacementTransform(e_field_underlay, potential_underlay)
        self.play(
            ReplacementTransform(e_field_def, potential_def),
        )  # ⏱️ t = 0:43.00
        self.wait(7)  # "We can similarly define..."  # ⏱️ t = 0:44.00
        
        # 7. Show substitution with integral - with color coding
        potential_integral = Tex(r"V(r_{\text{final}}) = \frac{-Q_3 \int_{\infty}^{r_{\text{final}}}\vec{E}\cdot d \vec{r}}{Q_3}", font_size=32).to_edge(UP)
        potential_integral[0].set_color(TEAL)      # V
        potential_integral[2:8].set_color(GOLD)    # integral bounds
        potential_integral[14:21].set_color(GOLD)    # integral bounds

        potential_integral[21:23].set_color(YELLOW) # E vector
        potential_integral[24:27].set_color(GOLD)   # dr
        
            # FadeOut(potential_underlay)
        self.play(
            ReplacementTransform(potential_def, potential_integral),
        )  # ⏱️ t = 0:51.00
        self.wait(4)  # "As U = -Q3 times the integral..."  # ⏱️ t = 0:52.00
        
        # 8. Simplify to final form - with color coding
        potential_final = Tex(r"V(r_{\text{final}}) = -\int_{\infty}^{r_{\text{final}}}\vec{E}\cdot d \vec{r}", font_size=36).to_edge(UP)
        potential_final[0].set_color(TEAL)      # V
        potential_final[2:8].set_color(GOLD)    # integral bounds
        potential_final[12:19].set_color(GOLD)    # integral bounds

        potential_final[19:21].set_color(YELLOW)  # E vector
        potential_final[22:25].set_color(GOLD)  # dr
        potential_box = SurroundingRectangle(potential_final, color=TEAL, buff=0.1)
        
        self.play(
            ReplacementTransform(potential_integral, potential_final),
            DrawBorderThenFill(potential_box)
        )  # ⏱️ t = 0:56.00
        # self.play(potential_final.animate.shift(3*DOWN),potential_box.animate.shift(3*DOWN))
        self.wait(8)  # "the potential is just the integral..."  # ⏱️ t = 0:57.00
        
        # 9. Show units
        units_text = Tex(r"\text{Units: } \frac{\text{J}}{\text{C}} = \text{V (Volts)}", font_size=32, color=WHITE).next_to(potential_final, DOWN, buff=1)
        units_underlay = SurroundingRectangle(units_text, color=BLACK, fill_opacity=0.75, fill_color=BLACK, buff=0.1)
        
            # FadeIn(units_underlay),
        self.play(
            FadeInByLetter(units_text)
        )  # ⏱️ t = 1:05.00
        self.wait(13)  # "As the units of potential energy are Joules..."  # ⏱️ t = 1:06.00
        
        # 10. Highlight Alessandro Volta tribute
        volta_text = TexText("Named after Alessandro Volta", font_size=24).next_to(units_text, DOWN, buff=0.3)
        self.play(FadeInByLetter(volta_text))  # ⏱️ t = 1:19.00
        self.wait(10)  # "If you were curious, the Volt is named..."  # ⏱️ t = 1:20.00
        
        # 11. Clean up and emphasize key concept
            # FadeOutByLetter(potential_final),
            # FadeOut(potential_box),
        self.play(
            FadeOutByLetter(units_text),
            FadeOutByLetter(volta_text)
        )  # ⏱️ t = 1:30.00
        
        # Show key concept: position in electric field
        position_text = TexText(r"Electric potential describes a charge's \\ \textit{position} in an electric field", 
                               font_size=36, color=ORANGE).next_to(potential_final,DOWN,buff=1.1)
        position_text[0:17].set_color(TEAL)
        position_text[35:43].set_color(GOLD)
        position_text[47:60].set_color(YELLOW)

        position_underlay = SurroundingRectangle(position_text, color=BLACK, fill_opacity=0.75, fill_color=BLACK, buff=0.2)
        
            # FadeIn(position_underlay),
        self.play(
            FadeInByLetter(position_text)
        )  # ⏱️ t = 1:31.00
        self.wait(5)  # "The electric potential simply describes..."  # ⏱️ t = 1:32.00
        
        # 12. Add two points to show potential difference
            # FadeOut(position_underlay)
        self.play(
            FadeOutByLetter(position_text)
        )  # ⏱️ t = 1:37.00
        
        p1_pos = np.array([-1.5, 1.5, 0])
        p2_pos = np.array([1.5, 1.5, 0])
        
        p1_dot = Dot(p1_pos, radius=0.08, fill_color=WHITE)
        p2_dot = Dot(p2_pos, radius=0.08, fill_color=WHITE)
        p1_label = Tex(r"r_{\text{initial}}", font_size=24, color=WHITE).next_to(p1_pos, UP, buff=0.2).set_color(GOLD)
        p2_label = Tex(r"r_{\text{final}}", font_size=24, color=WHITE).next_to(p2_pos, UP, buff=0.2).set_color(GOLD)
        
        self.play(
            DrawBorderThenFill(p1_dot),
            DrawBorderThenFill(p2_dot),
            FadeInByLetter(p1_label),
            FadeInByLetter(p2_label)
        )  # ⏱️ t = 1:38.00
        self.wait(2)  # "We can also define..."  # ⏱️ t = 1:39.00
        
        # 13. Show voltage definition - with color coding
        voltage_def = Tex(r"\Delta V = V(r_{\text{final}}) - V(r_{\text{initial}})", font_size=32).to_edge(UP)
        voltage_def[0:2].set_color(TEAL)  # Delta V
        voltage_def[3].set_color(TEAL)      # V
        voltage_def[5:11].set_color(GOLD)
        voltage_def[13].set_color(TEAL)     # V
        voltage_def[15:23].set_color(GOLD)

        voltage_box = SurroundingRectangle(voltage_def, color=TEAL, buff=0.1)
        voltage_label = TexText(r"Potential difference (Voltage)", font_size=28, color=TEAL_A).next_to(voltage_def, DOWN, buff=0.3)
        voltage_underlay = SurroundingRectangle(VGroup(voltage_def, voltage_label), color=BLACK, fill_opacity=0.75, fill_color=BLACK, buff=0.2)
        
            # FadeIn(voltage_underlay),
            # DrawBorderThenFill(voltage_box),
        self.play(
            ReplacementTransform(potential_final,voltage_def),
            ReplacementTransform(potential_box,voltage_box),
            FadeInByLetter(voltage_label)
        )  # ⏱️ t = 1:41.00
        self.wait(2)  # "which as you might have guessed..."  # ⏱️ t = 1:42.00
        pe_relation = Tex(r"\Delta V = \frac{\Delta U}{Q_3}", font_size=32).next_to(voltage_def,DOWN,buff=1.5)
        pe_relation[0:2].set_color(TEAL_A)  # Delta V
        pe_relation[3:5].set_color(PURPLE)  # W (gradient)
        # self.play(FadeInByLetter(pe_relation))
        # 14. Show integral form - with color coding
        voltage_integral = Tex(r"\Delta V = -\int_{r_{\text{initial}}}^{r_{\text{final}}}\vec{E}\cdot d \vec{r}", font_size=32).to_edge(UP)
        voltage_integral[0:2].set_color(TEAL_A)  # Delta V
        voltage_integral[5:19].set_color(GOLD)    # integral bounds
        voltage_integral[19:21].set_color(YELLOW) # E vector
        voltage_integral[22:25].set_color(GOLD)  # dr
        self.wait(17)  # ⏱️ t = 1:44.00
        self.play(
            ReplacementTransform(voltage_def, voltage_integral),
            FadeOut(voltage_box),
            FadeOutByLetter(voltage_label),
        )  # ⏱️ t = 2:01.00
        self.wait(2)  # "In terms of the electric field..."  # ⏱️ t = 2:02.00
        
        # 15. Show work relation - with color coding
        work_relation = Tex(r"\Delta V = -\frac{W}{Q_3}", font_size=32).next_to(pe_relation, DOWN, buff=0.5)
        work_relation[0:2].set_color(TEAL_A)         # Delta V
        work_relation[4].set_color_by_gradient(BLUE, GREEN)  # W (gradient)
        work_underlay = SurroundingRectangle(work_relation, color=BLACK, fill_opacity=0.75, fill_color=BLACK, buff=0.1)
        
        # self.play(
        #     # FadeIn(work_underlay),
        # )
        
        # 16. Animate test charge moving from P1 to P2 along field line
        # Move test charge to P1 first
        self.play(
            test_charge.animate.move_to(p1_pos),
            test_label.animate.move_to(p1_pos),
            run_time=1
        )  # ⏱️ t = 2:04.00
        self.play(
            LaggedStart(*[FadeIn(line) for line in field_lines], lag_ratio=0.05),
            run_time=1
        )  # ⏱️ t = 2:05.00
        self.wait(1)  # ⏱️ t = 2:06.00
        
        # Create electric field graph (similar to ElectricPotential3 style)
        # Calculate distances for proper alignment
        r_initial_dist = np.linalg.norm(p1_pos)  # Distance from origin to p1
        r_final_dist = np.linalg.norm(p2_pos)    # Distance from origin to p2
        
        # Position graph aligned with charges horizontally, in lower half vertically
        field_axes = Axes(
            x_range=[0, 3.0],  # Distance range to match path
            y_range=[0, 1.0],  # Electric field magnitude range
            axis_config={"color": WHITE, "stroke_width": 2, "include_ticks": False},
            # x_length=4,
            # y_length=2.5
        ).shift(DOWN * 2.5)  # Center horizontally, position in lower half
        
        # Add axis labels
        x_field_label = Tex(r"|\vec{r}|", font_size=22, color=WHITE).next_to(field_axes.x_axis, DOWN, buff=0.2).set_color(GOLD)
        y_field_label = Tex(r"|\vec{E}|", font_size=22, color=WHITE).next_to(field_axes.y_axis, LEFT, buff=0.2).set_color(YELLOW)
        
        # Create appropriately sized overlay background
        graph_overlay = Rectangle(
            width=4.5, height=2.2,
            fill_color=BLACK, fill_opacity=0.7,
            stroke_color=WHITE, stroke_width=2
        ).move_to(field_axes.get_center())
        
        self.play(
            FadeIn(graph_overlay),
            DrawBorderThenFill(field_axes),
            FadeIn(x_field_label), FadeIn(y_field_label),
            run_time=1.0
        )  # ⏱️ t = 2:08.00s  # ⏱️ t = 2:07.00
        self.wait(1)  # ⏱️ t = 2:08.00

        # Generate a field line starting from P1
        full_path_points = create_field_line_from_point(p1_pos, charges)

        # Truncate field line at or just before reaching P2
        truncated_points = []
        for pt in full_path_points:
            truncated_points.append(pt)
            if np.linalg.norm(pt - p2_pos) < 0.05:  # close enough
                break
        else:
            # fallback to full line if never gets close to P2
            truncated_points = full_path_points

        # Force final point to be exactly P2 for precision
        if len(truncated_points) >= 2 and np.linalg.norm(truncated_points[-1] - p2_pos) > 1e-3:
            truncated_points.append(p2_pos)

        # Calculate actual field values along the path using the real physics
        field_values_along_path = []
        
        # Sample the field at points along the actual field line path
        for i in range(len(truncated_points)):
            pos = truncated_points[i]
            # Use the same calculate_field_at_point function from earlier
            field_vector = calculate_field_at_point(pos, charges)
            field_magnitude = np.linalg.norm(field_vector)
            field_values_along_path.append(field_magnitude)
        
        # Find min and max for proper scaling
        if field_values_along_path:
            min_field = min(field_values_along_path)
            max_field = max(field_values_along_path)
            field_range = max_field - min_field
            
            # Scale to graph range [0.1, 0.9]
            def get_scaled_field(t):
                # Get index along path
                index = int(t * (len(field_values_along_path) - 1))
                index = min(index, len(field_values_along_path) - 1)
                
                raw_field = field_values_along_path[index]
                
                # Scale to [0.1, 0.9] range for visibility
                if field_range > 0:
                    scaled = 0.1 + 0.8 * (raw_field - min_field) / field_range
                else:
                    scaled = 0.5
                
                return scaled
        else:
            # Fallback if no path
            def get_scaled_field(t):
                return 0.5

        # Create a VMobject for path-following
        if len(truncated_points) >= 2:
            path_curve = VMobject()
            path_curve.set_points_as_corners(truncated_points)
            path_curve.set_stroke(PURPLE, width=3)
            
            # Show the path briefly
            # self.play(ShowCreation(path_curve), run_time=1)

            # Create points for the electric field curve along the path
            path_length = len(truncated_points)
            curve_points = []
            area_points = []
            
            # Create x values that span from 0 to 3 on the graph
            x_values = np.linspace(0, 3.0, path_length)
            
            # Map path points to graph coordinates
            for i, path_point in enumerate(truncated_points):
                t = i / max(1, path_length - 1)  # Parameter from 0 to 1 (fixed)
                x_graph = x_values[i]  # Use pre-calculated x values
                y_field = get_scaled_field(t)
                
                graph_point = field_axes.c2p(x_graph, y_field)
                curve_points.append(graph_point)
            
            # Create the curve that will be drawn as charge moves
            field_curve = VMobject()
            field_curve.set_points_as_corners(curve_points)
            field_curve.set_color(YELLOW)
            field_curve.set_stroke(width=3)
            
            # Create area under curve points
            area_points = []
            area_points.append(field_axes.c2p(0, 0))  # Bottom left
            area_points.extend(curve_points)  # Follow the curve
            area_points.append(field_axes.c2p(3.0, 0))  # Bottom right
            
            # Create area under curve with proper gradient
            field_area = Polygon(*area_points, color=YELLOW, fill_opacity=0.6, stroke_width=0)
            field_area.set_color_by_gradient(BLUE, GREEN)  # Same style as ElectricPotential3
            potential_label = Tex(r"- \Delta V", font_size=32, color=WHITE).move_to(field_area.get_center()).shift(LEFT*1.1+0.3*DOWN)

            # Animate test charge along path while drawing curve and area under curve
            self.play(
                MoveAlongPath(test_charge, path_curve),
                MoveAlongPath(test_label, path_curve),
                ShowCreation(field_curve),
                FadeIn(field_area),
                FadeIn(potential_label),
                run_time=3
            )  # ⏱️ t = 2:09.00
            
            # Remove the path
            # self.play(FadeOut(path_curve))

        self.play(FadeInByLetter(pe_relation))  # ⏱️ t = 2:12.00
        self.wait(9)  # ⏱️ t = 2:13.00
        self.play(FadeInByLetter(work_relation))  # ⏱️ t = 2:22.00

        self.wait(2)  # ⏱️ t = 2:23.00
        
        # 17. Final cleanup
        self.play(
            FadeOutByLetter(voltage_integral),
            FadeOutByLetter(work_relation),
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
            FadeOutByLetter(pe_relation),
            FadeOut(graph_overlay),
            UnDrawBorderThenFadeFill(field_axes),
            FadeOutByLetter(x_field_label),
            FadeOutByLetter(y_field_label),
            UnDrawBorderThenFadeFill(field_curve),
            FadeOut(field_area),
            FadeOutByLetter(potential_label),
            run_time=2
        )  # ⏱️ t = 2:25.00
        self.wait(1)  # ⏱️ t = 2:27.00


class ElectricPotential6(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_4_Potential/audio_revamp/Electric_Potential_revamp_6.mp3')
        
        self.wait(1)  # ⏱️ t = 0:00.00
        
        # === PART 1: SINGLE POINT CHARGE SYSTEM ===
        
        # Create single point charge
        charge_pos = np.array([0, 0, 0])
        charge = Dot(charge_pos, radius=0.25, fill_color=RED_E,stroke_color=BLACK)
        charge_label = Tex(r"Q_1", font_size=32, color=WHITE).move_to(charge_pos)
        
        # Optimized potential function for single charge
        def single_charge_potential(x, y, charge_pos, charge_val, k_scale=2.0):
            """Calculate potential at (x,y) due to single point charge"""
            dx = x - charge_pos[0]
            dy = y - charge_pos[1]
            r = np.sqrt(dx*dx + dy*dy)
            
            # Avoid singularity with smooth clamping
            if r < 0.3:
                return np.sign(charge_val) * k_scale / 0.3
            return k_scale * charge_val / r
        
        # Create high-resolution potential surface for single charge
        def create_potential_surface_single(resolution=400): #change to higher when finalising scene
            """Create 2D potential surface with color mapping"""
            x_range = np.linspace(-7, 7, resolution)
            y_range = np.linspace(-7, 7, resolution)
            
            # Calculate potential grid
            potential_grid = np.zeros((resolution, resolution))
            for i, x in enumerate(x_range):
                for j, y in enumerate(y_range):
                    potential_grid[j, i] = single_charge_potential(x, y, charge_pos, 1.0)
            
            # Create surface using ImShow-style approach
            # Convert potential values to colors
            min_pot = np.min(potential_grid)
            max_pot = np.max(potential_grid)
            
            # Normalize to [0, 1] for color mapping
            if max_pot > min_pot:
                normalized_pot = (potential_grid - min_pot) / (max_pot - min_pot)
            else:
                normalized_pot = np.ones_like(potential_grid) * 0.5
            
            # Create color gradient from blue (low) through green (neutral) to red (high)
            def potential_to_color(norm_val):
                # if norm_val < 0.5:
                #     # Blue to Green
                t = norm_val 
                return interpolate_color(GREEN, RED, t)
                # else:
                #     # Green to Red
                #     t = (norm_val - 0.5) * 2
                #     return interpolate_color(GREEN, RED, t)
            
            # Create surface as grid of small rectangles
            surface_group = VGroup()
            dx = 14.0 / resolution  # x spans from -6 to 6
            dy = 14.0 / resolution   # y spans from -4 to 4
            
            # Sample every 4th point to reduce complexity while maintaining quality
            sample_rate = 3
            for i in range(0, resolution, sample_rate):
                for j in range(0, resolution, sample_rate):
                    x = x_range[i]
                    y = y_range[j]
                    
                    color = potential_to_color(normalized_pot[j, i])
                    
                    rect = Rectangle(
                        width=dx * sample_rate+0.01,
                        height=dy * sample_rate+0.01,
                        fill_color=color,
                        fill_opacity=0.8,
                        stroke_width=0
                    ).move_to([x, y, 0])
                    rect.set_z_index(1)
                    
                    surface_group.add(rect)
            
            return surface_group, min_pot, max_pot
        
        # Create potential surface for single charge
        surface_single, min_pot_single, max_pot_single = create_potential_surface_single()
        
        # Show single charge and surface
        self.play(
            FadeIn(surface_single, run_time=2),
            DrawBorderThenFill(charge),
            FadeInByLetter(charge_label),
            run_time=2
        )  # ⏱️ t = 0:01.00
        self.wait(1)  # ⏱️ t = 0:03.00
        # Create color legend for single charge
        def create_color_legend(min_val, max_val, position=RIGHT*5.5):
            """Create color legend bar"""
            legend_height = 4
            legend_width = 0.3
            num_segments = 50
            
            legend_group = VGroup()
            
            # Create color bar segments
            segment_height = legend_height / num_segments
            for i in range(num_segments):
                t = i / (num_segments - 1)
                if t < 0.5:
                    color = interpolate_color(RED, GREEN, t * 2)
                else:
                    color = interpolate_color(GREEN, BLUE, (t - 0.5) * 2)
                
                segment = Rectangle(
                    width=legend_width,
                    height=segment_height,
                    fill_color=color,
                    fill_opacity=1.0,
                    stroke_width=0
                ).move_to(position + UP * (legend_height/2 - i * segment_height - segment_height/2))
                
                legend_group.add(segment)
            
            # Add labels
            high_label = Tex(f"+", font_size=24, color=WHITE).next_to(legend_group, UP)
            low_label = Tex(f"-", font_size=24, color=WHITE).next_to(legend_group, DOWN)
            title_label = Tex("V", font_size=28, color=WHITE).next_to(high_label, UP, buff=0.2)
            
            # Background for legend
            legend_bg = Rectangle(
                width=legend_width + 0.6,
                height=legend_height + 1.5,
                fill_color=BLACK,
                fill_opacity=0.7,
                stroke_color=WHITE,
                stroke_width=1
            ).move_to(VGroup(legend_group, high_label, low_label, title_label).get_center())
            
            return VGroup(legend_bg, legend_group, high_label, low_label, title_label)
        
        legend_single = create_color_legend(min_pot_single, max_pot_single)
        
        self.play(FadeIn(legend_single))  # ⏱️ t = 0:04.00
        self.wait(38)  # ⏱️ t = 0:05.00
        
        # Create equipotential lines for single charge
        def create_equipotential_lines_single(charge_pos, charge_val):
            """Create concentric equipotential circles for single charge"""
            equipotential_group = VGroup()
            
            # Different radii for equipotential circles
            radii = [0.2, 0.4, 0.8, 1.6, 3.2, 6.4]
            colors = [RED_C, ORANGE, YELLOW, GREEN_C, TEAL, BLUE_C]
            
            for radius, color in zip(radii, colors):
                circle = Circle(
                    radius=radius,
                    stroke_color=WHITE,
                    stroke_width=3,
                    stroke_opacity=0.9,
                    fill_opacity=0
                ).move_to(charge_pos)
                circle.set_z_index(5)
                
                equipotential_group.add(circle)
            
            return equipotential_group
        
        equipotential_single = create_equipotential_lines_single(charge_pos, 1.0)
        
        # Add text with background
        equipotential_text = TexText("Equipotential lines", font_size=28, color=WHITE).to_edge(UP).shift(DOWN*0.3)
        equipotential_text.set_z_index(9)
        equipotential_bg = SurroundingRectangle(equipotential_text, color=BLACK, fill_opacity=0.75, buff=0.15)
        equipotential_bg.set_z_index(8)
        
        self.play(
            LaggedStart(*[DrawBorderThenFill(circle) for circle in equipotential_single], lag_ratio=0.2),
            run_time=3
        )  # ⏱️ t = 0:43.00
        self.wait(17)  # ⏱️ t = 0:46.00
        self.play(
            FadeIn(equipotential_bg),
            FadeInByLetter(equipotential_text)
            )  # ⏱️ t = 1:03.00
        self.wait(18)  # "If we were to locate these regions... tends to zero"  # ⏱️ t = 1:04.00
        
        # === TRANSITION TO TWO CHARGE SYSTEM ===
        
        # Fade out single charge system
        self.play(
            FadeOut(surface_single),
            FadeOut(legend_single),
            FadeOut(equipotential_single),
            FadeOut(charge),
            FadeOut(charge_label),
            FadeOut(equipotential_bg),
            FadeOut(equipotential_text),
            run_time=1.5
        )  # ⏱️ t = 1:22.00
        
        # === PART 2: TWO CHARGE SYSTEM ===
        
        # Create dipole charges
        pos_charge_pos = np.array([-2, 0, 0])
        neg_charge_pos = np.array([2, 0, 0])
        
        pos_charge = Dot(pos_charge_pos, radius=0.25, fill_color=RED_E)
        neg_charge = Dot(neg_charge_pos, radius=0.25, fill_color=BLUE_E)
        pos_label = Tex(r"+Q_1", font_size=28, color=WHITE).move_to(pos_charge_pos)
        neg_label = Tex(r"-Q_2", font_size=28, color=WHITE).move_to(neg_charge_pos)
        
        # Set z_index properly
        pos_charge.set_z_index(10)
        neg_charge.set_z_index(10)
        pos_label.set_z_index(10)
        neg_label.set_z_index(10)
        
        # Optimized potential function for two charges
        def two_charge_potential(x, y, charges, k_scale=1.5):
            """Calculate potential at (x,y) due to multiple point charges"""
            total_potential = 0.0
            
            for charge_pos, charge_val in charges:
                dx = x - charge_pos[0]
                dy = y - charge_pos[1]
                r = np.sqrt(dx*dx + dy*dy)
                
                # Avoid singularity with smooth clamping
                if r < 0.25:
                    total_potential += np.sign(charge_val) * k_scale / 0.25
                else:
                    total_potential += k_scale * charge_val / r
            
            return total_potential
        
        # Create potential surface for two charges
        def create_potential_surface_dipole(resolution=400):
            """Create 2D potential surface for dipole"""
            x_range = np.linspace(-7, 7, resolution)
            y_range = np.linspace(-7, 7, resolution)
            
            charges = [(pos_charge_pos, 1.0), (neg_charge_pos, -1.0)]
            
            # Calculate potential grid
            potential_grid = np.zeros((resolution, resolution))
            for i, x in enumerate(x_range):
                for j, y in enumerate(y_range):
                    potential_grid[j, i] = two_charge_potential(x, y, charges)
            
            # Smooth clamping to avoid extreme values
            potential_grid = np.clip(potential_grid, -3.0, 3.0)
            
            # Create surface
            surface_group = VGroup()
            dx = 14.0 / resolution
            dy = 14.0 / resolution
            
            # Normalize for color mapping
            min_pot = np.min(potential_grid)
            max_pot = np.max(potential_grid)
            
            if max_pot > min_pot:
                normalized_pot = (potential_grid - min_pot) / (max_pot - min_pot)
            else:
                normalized_pot = np.ones_like(potential_grid) * 0.5
            
            # Sample every 3rd point for good quality and performance
            sample_rate = 3
            for i in range(0, resolution, sample_rate):
                for j in range(0, resolution, sample_rate):
                    x = x_range[i]
                    y = y_range[j]
                    
                    norm_val = normalized_pot[j, i]
                    
                    # Color mapping: Blue (negative) -> Green (zero) -> Red (positive)
                    if norm_val < 0.5:
                        color = interpolate_color(BLUE, GREEN, norm_val * 2)
                    else:
                        color = interpolate_color(GREEN, RED, (norm_val - 0.5) * 2)
                    
                    rect = Rectangle(
                        width=dx * sample_rate+0.01,
                        height=dy * sample_rate+0.01,
                        fill_color=color,
                        fill_opacity=0.8,
                        stroke_width=0
                    ).move_to([x, y, 0])
                    rect.set_z_index(1)
                    
                    surface_group.add(rect)
            
            return surface_group, min_pot, max_pot
        
        # Create dipole surface and legend
        surface_dipole, min_pot_dipole, max_pot_dipole = create_potential_surface_dipole()
        legend_dipole = create_color_legend(min_pot_dipole, max_pot_dipole)
        
        # Show dipole system
        more_interesting_text = TexText("Two point charges", font_size=28, color=WHITE).to_edge(UP).shift(DOWN*0.3)
        more_interesting_text.set_z_index(9)
        more_interesting_bg = SurroundingRectangle(more_interesting_text, color=BLACK, fill_opacity=0.75, buff=0.15)
        more_interesting_bg.set_z_index(8)
        
        self.play(
            FadeIn(surface_dipole, run_time=2),
            FadeIn(legend_dipole),
            DrawBorderThenFill(pos_charge),
            DrawBorderThenFill(neg_charge),
            FadeInByLetter(pos_label),
            FadeInByLetter(neg_label),
            FadeIn(more_interesting_bg),
            FadeInByLetter(more_interesting_text),
            run_time=2.5
        )  # ⏱️ t = 1:23.50
        self.wait(3.5)  # "Here's a slightly more interesting plot..."  # ⏱️ t = 1:25.50
        
        # Create equipotential lines for dipole using contour method
        def create_equipotential_lines_dipole(charges, resolution=200):
            """Create equipotential contours for dipole system"""
            x_range = np.linspace(-7.5, 7.5, resolution)
            y_range = np.linspace(-4.5, 4.5, resolution)
            
            # Calculate potential grid
            X, Y = np.meshgrid(x_range, y_range)
            Z = np.zeros_like(X)
            
            for i in range(X.shape[0]):
                for j in range(X.shape[1]):
                    Z[i, j] = two_charge_potential(X[i, j], Y[i, j], charges)
            
            # Create contour lines
            import matplotlib.pyplot as plt
            fig, ax = plt.subplots()
            
            # Define contour levels
            levels = [-4.0,-2.0, -1.0, -0.5, -0.25,-0.125, 0.125, 0.25, 0.5, 1.0, 2.0, 4.0]
            colors_mpl = ['#0000FF', '#0080FF', '#00FFFF', '#80FF80', '#FFFF80', '#FF8000', '#FF4000', '#FF0000']
            
            contours = ax.contour(X, Y, Z, levels=levels, colors=colors_mpl)
            plt.close(fig)
            
            # Convert to Manim objects
            equipotential_group = VGroup()
            color_map = {
                -4.0: BLUE, -2.0: BLUE, -1.0: BLUE_C, -0.5: TEAL, -0.25: GREEN_C,-0.125: GREEN_C,0.125: GREEN_C,
                0.25: GREEN_C, 0.5: YELLOW, 1.0: ORANGE, 2.0: RED, 4.0: RED
            }
            
            for level, collection in zip(levels, contours.collections):
                line_color = color_map.get(level, WHITE)
                for path in collection.get_paths():
                    vertices = path.vertices
                    if len(vertices) > 5:
                        # Filter points too close to charges
                        filtered_vertices = []
                        for v in vertices:
                            pos = np.array([v[0], v[1], 0])
                            too_close = any(np.linalg.norm(pos - charge_pos) < 0.3 
                                          for charge_pos, _ in charges)
                            if not too_close:
                                filtered_vertices.append(pos)
                        
                        if len(filtered_vertices) > 5:
                            line = VMobject()
                            line.set_points_as_corners(filtered_vertices + [filtered_vertices[0]])
                            line.set_stroke(WHITE, width=3, opacity=0.9)
                            line.set_z_index(5)
                            equipotential_group.add(line)
            
            return equipotential_group
        
        # Create and show equipotential lines
        charges = [(pos_charge_pos, 1.0), (neg_charge_pos, -1.0)]
        equipotential_dipole = create_equipotential_lines_dipole(charges)
        
        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in equipotential_dipole], lag_ratio=0.1),
            run_time=2.5
        )  # ⏱️ t = 1:29.00
        self.play(
            FadeOut(more_interesting_bg),
            FadeOut(more_interesting_text)
        )  # ⏱️ t = 1:31.50


        self.wait(4)  # "Here we find that the potential is more positive..."  # ⏱️ t = 1:32.50
        
        # === ADD FIELD LINES ===
        
        # Field line calculation functions (from previous scene)
        def point_charge_field(pos, charge_pos, charge_val):
            """Calculate electric field at position due to point charge"""
            r_vec = pos - charge_pos
            r_mag = np.linalg.norm(r_vec)
            if r_mag < 0.25:
                return np.array([0, 0, 0])
            r_hat = r_vec / r_mag
            k_scaled = 0.8
            return k_scaled * charge_val / (r_mag**2) * r_hat
        
        def calculate_field_at_point(pos, charges):
            """Calculate total field from multiple charges"""
            total_field = np.array([0.0, 0.0, 0.0])
            for charge_pos, charge_val in charges:
                total_field += point_charge_field(pos, charge_pos, charge_val)
            return total_field
        
        def create_field_line_from_point(start_point, charges, step_size=0.04, max_steps=300):
            """Create a field line starting from a given point"""
            points = [start_point]
            current_point = start_point.copy()
            
            for step in range(max_steps):
                field = calculate_field_at_point(current_point, charges)
                
                if np.linalg.norm(field) < 0.01:
                    break
                
                field_normalized = field / np.linalg.norm(field)
                next_point = current_point + step_size * field_normalized
                
                if (abs(next_point[0]) > 7 or abs(next_point[1]) > 4.5):
                    break
                
                too_close = any(np.linalg.norm(next_point - charge_pos) < 0.3 
                              for charge_pos, _ in charges)
                
                if too_close and step > 5:
                    break
                
                points.append(next_point)
                current_point = next_point
            
            return points
        
        def create_field_line_mobject(points, arrow_interval=30, arrow_size=0.6):
            """Creates a VMobject for the field line with arrows"""
            if len(points) < 2:
                return VGroup()
                
            line = VMobject()
            line.set_points_as_corners(points)
            line.set_stroke(BLUE_B, width=2.5, opacity=0.9)
            line.set_z_index(6)
            
            arrows = VGroup()
            for i in range(arrow_interval, len(points) - 1, arrow_interval):
                start = points[i]
                end = points[i + 1]
                
                direction = end - start
                if np.linalg.norm(direction) > 0:
                    angle = np.arctan2(direction[1], direction[0])
                    arrow = Polygon(
                        [0, 0.12, 0], [-0.12, -0.12, 0], [0.12, -0.12, 0]
                    )
                    arrow.scale(arrow_size)
                    arrow.set_fill(BLUE_B, opacity=1)
                    arrow.set_stroke(width=0)
                    arrow.set_z_index(6)
                    
                    midpoint = (start + end) / 2
                    arrow.move_to(midpoint)
                    arrow.rotate(angle - np.pi / 2, about_point=arrow.get_center())
                    arrows.add(arrow)
            
            return VGroup(line, arrows)
        
        # Generate field lines
        field_lines = VGroup()
        
        # Positive charge outward lines
        for angle in np.linspace(0, 2*np.pi, 10, endpoint=False):
            start = pos_charge_pos + 0.35 * np.array([np.cos(angle), np.sin(angle), 0])
            line_points = create_field_line_from_point(start, charges)
            if len(line_points) > 5:
                line_with_arrows = create_field_line_mobject(line_points)
                field_lines.add(line_with_arrows)
        
        # Negative charge incoming lines (trace backward)
        def trace_backward(start_point, charges, step_size=0.04, max_steps=300):
            points = [start_point]
            current_point = start_point.copy()
            for step in range(max_steps):
                field = calculate_field_at_point(current_point, charges)
                if np.linalg.norm(field) < 0.01:
                    break
                field_normalized = field / np.linalg.norm(field)
                next_point = current_point - step_size * field_normalized
                
                if (abs(next_point[0]) > 7 or abs(next_point[1]) > 4.5):
                    break
                too_close = any(np.linalg.norm(next_point - charge_pos) < 0.3 
                              for charge_pos, _ in charges)
                if too_close and step > 5:
                    break
                
                points.append(next_point)
                current_point = next_point
            return points
        
        for angle in np.linspace(-np.pi/2.5, np.pi/2.5, 4):
            start = neg_charge_pos + 0.35 * np.array([np.cos(angle), np.sin(angle), 0])
            line_points = trace_backward(start, charges)
            if len(line_points) > 5:
                # Reverse arrows for incoming lines
                line_with_arrows = create_field_line_mobject(line_points)
                # Reverse arrow direction by flipping the arrow components
                if len(line_with_arrows) > 1:  # Has arrows
                    for arrow in line_with_arrows[1]:  # Arrows group
                        arrow.rotate(np.pi)
                field_lines.add(line_with_arrows)
        
        # Show field lines
        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in field_lines], lag_ratio=0.05),
            run_time=2
        )  # ⏱️ t = 1:36.50
        self.wait(1.5)  # ⏱️ t = 1:38.50
        # Demonstrate perpendicularity
        perpendicular_text = TexText("Always perpendicular", font_size=26, color=WHITE).to_edge(UP).shift(DOWN*0.3)
        perpendicular_text.set_z_index(9)
        perpendicular_bg = SurroundingRectangle(perpendicular_text, color=BLACK, fill_opacity=0.75, buff=0.15)
        perpendicular_bg.set_z_index(8)
        
        self.play(
            FadeIn(perpendicular_bg),
            FadeInByLetter(perpendicular_text)
        )  # ⏱️ t = 1:40.00
        
        # Highlight perpendicularity at a specific point
        if len(field_lines) > 3:
            sample_field_line = field_lines[3]
            if len(sample_field_line[0].get_points()) > 30:
                points_array = sample_field_line[0].get_points()
                mid_point = points_array[int(len(points_array) * 0.346)]
                
                field_direction = calculate_field_at_point(mid_point, charges)
                if np.linalg.norm(field_direction) > 0:
                    field_normalized = field_direction / np.linalg.norm(field_direction)
                    perp_direction = np.array([-field_normalized[1], field_normalized[0], 0])
                    
                    # Create perpendicular indicator
                    field_segment = Line(
                        mid_point - 0.4 * field_normalized,
                        mid_point + 0.4 * field_normalized,
                        color=BLACK, stroke_width=3
                    )
                    field_segment.set_z_index(7)
                    equipot_segment = Line(
                        mid_point - 0.4 * perp_direction,
                        mid_point + 0.4 * perp_direction,
                        color=BLACK, stroke_width=2
                    )
                    equipot_segment.set_z_index(3)
                    
                    # Right angle indicator
                    corner_size = 0.12
                    corner_line1 = Line(mid_point + corner_size * field_normalized, 
                             mid_point + corner_size * field_normalized + corner_size * perp_direction)
                    corner_line2 = Line(mid_point + corner_size * field_normalized + corner_size * perp_direction,
                             mid_point + corner_size * perp_direction)
                    corner_line1.set_z_index(7)
                    corner_line2.set_z_index(7)
                    corner = VGroup(corner_line1, corner_line2).set_stroke(BLACK, width=1)
                    
                    perpendicular_demo = VGroup(field_segment, equipot_segment, corner)
                    self.wait(3)  # ⏱️ t = 1:41.00
                    self.play(DrawBorderThenFill(perpendicular_demo))  # ⏱️ t = 1:44.00
                    self.wait(4)  # ⏱️ t = 1:45.00
                    self.play(FadeOut(perpendicular_demo))  # ⏱️ t = 1:49.00
        
        self.wait(24)  # "I find it really aesthetically pleasing..."  # ⏱️ t = 1:50.00
        
        # Clean up text
        self.play(
            FadeOut(perpendicular_bg),
            FadeOut(perpendicular_text)
        )  # ⏱️ t = 2:14.00
        
        # === SHOW TEST CHARGE MOVEMENT ===
        self.wait(3)  # ⏱️ t = 2:15.00
        # Add test charge
        test_charge_pos = np.array([-2, 0, 0])
        test_charge = Dot(test_charge_pos, radius=0.1, fill_color=RED).shift(0.3*RIGHT)
        test_label = Tex(r"+", font_size=24, color=WHITE).move_to(test_charge)
        test_charge.set_z_index(10)
        test_label.set_z_index(10)
        
        # Movement text
        movement_text = TexText("Test charge movement", font_size=26, color=WHITE).to_edge(UP).shift(DOWN*0.3)
        movement_text.set_z_index(9)
        movement_bg = SurroundingRectangle(movement_text, color=BLACK, fill_opacity=0.75, buff=0.15)
        movement_bg.set_z_index(8)
        
        self.play(
            DrawBorderThenFill(test_charge),
            FadeInByLetter(test_label),
            FadeIn(movement_bg),
            FadeInByLetter(movement_text)
        )  # ⏱️ t = 2:18.00
        self.wait(1)  # "It is important to remember..."  # ⏱️ t = 2:19.00
        
        # Find appropriate field line to follow
        start_pos = test_charge_pos
        path_points = create_field_line_from_point(start_pos, charges, step_size=0.03, max_steps=200)
        
        # if len(path_points) > 10:
        #     # Create path curve
        #     path_curve = VMobject()
        #     path_curve.set_points_as_corners(path_points[:min(len(path_points), 80)])  # Limit length
            
        #     # Animate test charge following the field line
            # MoveAlongPath(test_charge, path_curve),
            # MoveAlongPath(test_label, path_curve),
        self.play(
            test_charge.animate.shift(3.4*RIGHT),
            test_label.animate.shift(3.4*RIGHT),
            run_time=4,
            rate_func=smooth
        )  # ⏱️ t = 2:20.00
        self.wait(1)  # ⏱️ t = 2:24.00
        self.play(FadeOut(test_charge),FadeOut(test_label))  # ⏱️ t = 2:25.00
        
        self.wait(6)  # "When we let go of a positive test charge..."  # ⏱️ t = 2:26.00
        
        # === SUPERPOSITION PRINCIPLE FOR POTENTIALS ===
        
        # Create background underlay near bottom
        underlay = Rectangle(
            width=6, height=4,
            fill_color=BLACK,
            fill_opacity=0.8,
            stroke_color=YELLOW,
            stroke_width=2
        ).to_edge(DOWN, buff=0.3)
        

        self.wait(10)  # "There's one more really neat trick we should mention..."  # ⏱️ t = 2:32.00
        
        # Title for this section
        superposition_title = TexText("Superposition principle:", font_size=28, color=YELLOW).next_to(underlay.get_top(), DOWN, buff=0.1)
        superposition_title.set_color_by_gradient(YELLOW, GOLD)
        

        # Show the derivation step by step
        step1 = Tex(r"V = -\int_{\infty}^{r} \vec{E} \cdot d\vec{r}", font_size=24, color=WHITE).next_to(superposition_title, DOWN, buff=0.3)
        step1[0].set_color(TEAL)     # V
        step1[4:6].set_color(GOLD)   # r
        step1[6:8].set_color(YELLOW)   # E
        step1[9:12].set_color(GOLD) # dr
        
        # Show E as sum of individual fields
        step2 = Tex(r"\vec{E} = \vec{E_1} + \vec{E_2}", font_size=24, color=BLUE).next_to(step1, DOWN, buff=0.2)
        step2[0:2].set_color(YELLOW)    # E
        step2[3:6].set_color(YELLOW)  # E1
        step2[7:10].set_color(YELLOW)  # E2
        
        self.play(DrawBorderThenFill(underlay))  # ⏱️ t = 2:42.00
        self.wait(3)  # ⏱️ t = 2:43.00
        self.play(FadeInByLetter(step2))  # ⏱️ t = 2:46.00
        self.wait(6)  # ⏱️ t = 2:47.00

        self.play(FadeInByLetter(superposition_title))  # ⏱️ t = 2:53.00
        self.wait(8)  # "If you remember from before, for a system of multiple point charges..."  # ⏱️ t = 2:54.00

        
        self.play(FadeInByLetter(step1))  # ⏱️ t = 3:02.00
        self.wait(9)  # "If we wanted to find the potential at this point, we would write minus the integral..."  # ⏱️ t = 3:03.00
        

        # Show the substitution
        step3 = Tex(r"V = -\int_{\infty}^{r} (\vec{E_1} + \vec{E_2}) \cdot d\vec{r}", font_size=24, color=WHITE).next_to(step2, DOWN, buff=0.2)
        step3[0].set_color(TEAL)      # V
        step3[4:6].set_color(GOLD)    # r
        step3[7:10].set_color(YELLOW) # E1
        step3[11:14].set_color(YELLOW) # E2
        step3[16:19].set_color(GOLD) # E3
        
        self.play(FadeInByLetter(step3))  # ⏱️ t = 3:12.00
        self.wait(4)  # "we can write our integral like so"  # ⏱️ t = 3:13.00
        
        # Split into separate integrals
        step4 = Tex(r"V = -\int_{\infty}^{r} \vec{E_1} \cdot d\vec{r} - \int_{\infty}^{r} \vec{E_2} \cdot d\vec{r}", 
                   font_size=24, color=WHITE).next_to(step3, DOWN, buff=0.2)
        step4[0].set_color(TEAL)       # V
        step4[4:6].set_color(GOLD)     # r (first integral)
        step4[6:9].set_color(YELLOW)  # E1
        step4[10:13].set_color(GOLD)   # dr (first integral)
        step4[15:17].set_color(GOLD)   # r (second integral)
        step4[17:20].set_color(YELLOW)  # E2
        step4[21:24].set_color(GOLD)   # dr (second integral)

        
        self.play(FadeInByLetter(step4))  # ⏱️ t = 3:17.00
        self.wait(9)  # "We can rewrite this expression like so, splitting it into an integral over each field component"  # ⏱️ t = 3:18.00
        
        # Final result
        step5 = Tex(r"V = V_1 + V_2", font_size=32, color=WHITE).next_to(step4, DOWN, buff=0.3)
        step5[0].set_color(TEAL)      # V
        step5[2:4].set_color(TEAL)  # V1
        step5[5:7].set_color(TEAL)   # V2
        
        # Add a box around the final result for emphasis
        result_box = SurroundingRectangle(step5, color=TEAL, buff=0.1)
        
        self.play(
            FadeInByLetter(step5),
            DrawBorderThenFill(result_box)
        )  # ⏱️ t = 3:27.00
        self.wait(3)  # "As you can see, each of these integrals represents the potential contribution due to each point charge..."  # ⏱️ t = 3:28.00
        self.play(FadeOutByLetter(step1), FadeOutByLetter(step2), FadeOutByLetter(step3), FadeOutByLetter(step4), step5.animate.shift(2.75*UP),result_box.animate.shift(2.75*UP))  # ⏱️ t = 3:31.00
        self.wait(4)  # Brief pause before cleanup  # ⏱️ t = 3:32.00
        
        # Fade out the superposition section
        self.play(
            FadeOut(underlay),
            FadeOut(superposition_title),
            FadeOut(step5), FadeOut(result_box),
            run_time=1
        )  # ⏱️ t = 3:36.00
        
        # === FINAL CLEANUP ===
        
            # FadeOut(test_charge),
            # FadeOut(test_label),
        self.play(
            FadeOut(movement_bg),
            FadeOut(movement_text),
            LaggedStart(*[FadeOut(line) for line in field_lines], lag_ratio=0.03),
            FadeOut(equipotential_dipole),
            FadeOut(surface_dipole),
            FadeOut(legend_dipole),
            FadeOut(pos_charge),
            FadeOut(neg_charge),
            FadeOut(pos_label),
            FadeOut(neg_label),
            run_time=2
        )  # ⏱️ t = 3:37.00
        
        self.wait(1)  # ⏱️ t = 3:39.00

class ElectricPotential7(InteractiveScene):
    def construct(self):

        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_4_Potential/audio_revamp/Electric_Potential_revamp_7.mp3')

        
        # Title matching the newer scene style
        title = TexText("Parallel plate capacitor", font_size=48, color=WHITE).to_edge(UP, buff=0.8)
        title.set_color_by_gradient(PURPLE, RED)
        self.play(FadeInByLetter(title))  # ⏱️ t = 0:00.00
        self.wait(1)  # ⏱️ t = 0:01.00
        
        # Helper functions for field lines (from the capacitor scene)
        def generate_discrete_line_charge(x_start, x_end, y_offset, total_charge, num_points):
            charges = []
            x_positions = np.linspace(x_start, x_end, num_points)
            charge_per_point = total_charge / num_points
            for x in x_positions:
                charges.append((np.array([x, y_offset, 0]), charge_per_point))
            return charges
        
        def point_charge_field(pos, charge_pos, charge_val):
            r_vec = pos - charge_pos
            r_mag = np.linalg.norm(r_vec)
            if r_mag < 0.1:
                return np.array([0, 0, 0])
            r_hat = r_vec / r_mag
            k_scaled = 0.8
            return k_scaled * charge_val / (r_mag**2) * r_hat
        
        def calculate_field_at_point(pos, charges):
            total_field = np.array([0.0, 0.0, 0.0])
            for charge_pos, charge_val in charges:
                total_field += point_charge_field(pos, charge_pos, charge_val)
            return total_field
        
        def create_field_line_from_point(start_point, charges, step_size=0.05, max_steps=200, backward=False):
            points = [start_point]
            current_point = start_point.copy()
            
            for step in range(max_steps):
                field = calculate_field_at_point(current_point, charges)
                
                if np.linalg.norm(field) < 0.01:
                    break
                
                field_normalized = field / np.linalg.norm(field)
                if backward:
                    field_normalized = -field_normalized
                    
                next_point = current_point + step_size * field_normalized
                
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
        
        def create_field_line_mobject(points, arrow_interval=25, arrow_size=0.4, reverse_arrows=False):
            if len(points) < 2:
                return VGroup()
                
            line = VMobject()
            line.set_points_as_corners(points)
            line.set_stroke(BLUE, width=2)
            arrows = VGroup()
            for i in range(arrow_interval, len(points) - 1, arrow_interval):
                if reverse_arrows:
                    start = points[i + 1]
                    end = points[i]
                else:
                    start = points[i]
                    end = points[i + 1]
                
                direction = end - start
                if np.linalg.norm(direction) > 0:
                    angle = np.arctan2(direction[1], direction[0])
                    arrow = Polygon(
                        [0, 0.15, 0],
                        [-0.15, -0.15, 0],
                        [0.15, -0.15, 0]
                    )
                    arrow.scale(arrow_size)
                    arrow.set_fill(WHITE, opacity=1).set_color(BLUE)
                    arrow.set_stroke(width=0)
                    midpoint = (start + end) / 2
                    arrow.move_to(midpoint)
                    arrow.rotate(angle - np.pi / 2, about_point=arrow.get_center())
                    arrows.add(arrow)
            return VGroup(line, arrows)
        
        # 1. Create parallel plate capacitor
        line_length = 5
        wire_start = -line_length / 2
        wire_end = line_length / 2
        offset = 1.5
        plate_height = 0.15
        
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
            *[FadeIn(minus) for minus in neg_symbols],run_time=1
        )  # ⏱️ t = 0:02.00
        
        # Generate field lines for finite plates
        charges_pos = generate_discrete_line_charge(wire_start, wire_end, y_offset=offset, total_charge=1.0, num_points=60)
        charges_neg = generate_discrete_line_charge(wire_start, wire_end, y_offset=-offset, total_charge=-1.0, num_points=60)
        charges = charges_pos + charges_neg
        
        field_lines = VGroup()
        epsilon = 0.2
        
        # Lines from positive plate
        for x in np.linspace(wire_start + 0.21, wire_end - 0.2, 10):
            # Above positive plate
            start_point_above = np.array([x, offset + epsilon, 0])
            points_above = create_field_line_from_point(start_point_above, charges)
            if len(points_above) > 3:
                field_lines.add(create_field_line_mobject(points_above))
            
            # Below positive plate (between plates)
            start_point_below = np.array([x, offset - epsilon, 0])
            points_below = create_field_line_from_point(start_point_below, charges)
            if len(points_below) > 3:
                field_lines.add(create_field_line_mobject(points_below))
            
            # Below negative plate
            start_point_below_neg = np.array([x, -offset - epsilon, 0])
            points_below_neg = create_field_line_from_point(start_point_below_neg, charges, backward=True)
            if len(points_below_neg) > 3:
                field_lines.add(create_field_line_mobject(points_below_neg, reverse_arrows=True))
        
        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in field_lines], lag_ratio=0.05),
            run_time=1
        )  # ⏱️ t = 0:03.00
        
        # Highlight the field lines only between the plates
        field_lines_between = VGroup()
        field_lines_outside = VGroup()
        
        for line in field_lines:
            # Check if field line is primarily between plates
            line_points = line[0].get_points() if len(line) > 0 else []
            if len(line_points) > 0:
                mid_point = line_points[len(line_points)//2]
                if -offset + 0.1 < mid_point[1] < offset - 0.1:  # Between plates
                    field_lines_between.add(line)
                else:
                    field_lines_outside.add(line)
        
        # Fade out field lines outside the capacitor
        if len(field_lines_outside) > 0:
            self.play(*[FadeOut(line, run_time=1) for line in field_lines_outside])  # ⏱️ t = 0:04.00
        
        # 2. Create simple equipotential lines for uniform field (only between plates)
        equipotential_lines = VGroup()
        num_lines = 4
        
        # Only create lines between the plates in the uniform field region
        for i in range(num_lines):
            # Evenly space lines between plates, avoiding the plate edges
            y_pos = offset - 0.2 - (2 * (offset - 0.2) * i / (num_lines - 1))
            line = Line(
                start=np.array([wire_start + 0.4, y_pos, 0]),  # Start inside plates
                end=np.array([wire_end - 0.4, y_pos, 0]),      # End inside plates
                color=WHITE,
                stroke_width=2,
                stroke_opacity=0.8
            )
            equipotential_lines.add(line)
        
        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in equipotential_lines], lag_ratio=0.1),
            run_time=2
        )  # ⏱️ t = 0:05.00
        self.wait(1)  # "We can sketch equipotential lines..."  # ⏱️ t = 0:07.00
        
        # 3. Create coordinate system and graphs aligned with capacitor
        # Shift everything left to make room for graphs
        capacitor_group = VGroup(pos_plate, neg_plate, pos_symbols, neg_symbols, field_lines_between, equipotential_lines)
        self.play(
            capacitor_group.animate.shift(LEFT * 3.5)
        )  # ⏱️ t = 0:08.00
        
        # Create r coordinate axis aligned with plates (vertical)
        r_axis_start = np.array([-6, offset, 0])
        r_axis_end = np.array([-6, -offset, 0])
        r_arrow = Arrow(r_axis_start, r_axis_end, color=GOLD, stroke_width=3)
        r_label = Tex("r", font_size=24, color=GOLD).next_to(r_arrow, LEFT, buff=0.2).set_color(GOLD)
        
        # Position markers
        r_zero_marker = Dot(r_axis_start, radius=0.08, color=GOLD)
        r_zero_label = Tex("r = 0", font_size=20).next_to(r_zero_marker, LEFT, buff=0.1).set_color(GOLD)
        r_d_marker = Dot(r_axis_end, radius=0.08, color=GOLD)
        r_d_label = Tex("r = d", font_size=20).next_to(r_d_marker, LEFT, buff=0.1).set_color(GOLD)
        
        self.play(
            GrowArrow(r_arrow),
            FadeInByLetter(r_label),
            FadeIn(r_zero_marker), FadeInByLetter(r_zero_label),
            FadeIn(r_d_marker), FadeInByLetter(r_d_label)
        )  # ⏱️ t = 0:09.00
        self.wait(1)  # ⏱️ t = 0:10.00
        self.play(FadeOut(r_arrow),FadeOut(r_label))  # ⏱️ t = 0:11.00
        
        # Create aligned graphs to the right - VERTICALLY oriented with r on y-axis
        # Position E graph aligned with the capacitor gap
        e_graph_x_pos = 1.5  # To the right of capacitor
        v_graph_x_pos = 5  # To the right of E graph
        
        # Electric field graph (constant between plates) - r vs E
        # Align the r-axis with the actual capacitor gap
        e_axes = Axes(
            x_range=[0, 3, 1],  # E values
            y_range=[-3, 0, 1],  # r values (vertical, 0 to d)
            axis_config={"color": GREY, "stroke_width": 2},
        ).move_to([e_graph_x_pos, 0, 0])  # Center vertically with capacitor
        
        e_label_x = Tex(r"|\vec{E}|", font_size=20, color=BLUE).next_to(e_axes.get_x_axis().get_end(), DOWN).set_color(YELLOW)
        e_label_y = Tex(r"|\vec{r}|", font_size=20, color=GOLD).next_to(e_axes.get_y_axis().get_start(), DOWN).set_color(GOLD)
        
        # Constant E field line (vertical line since E is constant)
        e_line = Line(
            start=e_axes.coords_to_point(1, -3),
            end=e_axes.coords_to_point(1, 0),
            color=YELLOW,
            stroke_width=3
        )
        
        # Potential graph (linear decrease) - r vs V  
        v_axes = Axes(
            x_range=[0, 3, 1],  # V values
            y_range=[-3, 0, 1],  # r values (vertical, 0 to d)
            axis_config={"color": GREY, "stroke_width": 2},
        ).move_to([v_graph_x_pos, 0, 0])  # Center vertically with capacitor
        
        v_label_x = Tex(r"V", font_size=20).next_to(v_axes.get_x_axis().get_end(), DOWN).set_color(TEAL)
        v_label_y = Tex(r"|\vec{r}|", font_size=20).next_to(v_axes.get_y_axis().get_start(), DOWN).set_color(GOLD)
        
        # Linear V decrease from high to low potential (diagonal line)
        v_line = Line(
            start=v_axes.coords_to_point(0, -3),  # High potential at r=0
            end=v_axes.coords_to_point(1.8, 0),    # Low potential at r=d
            color=TEAL,
            stroke_width=3
        )
        
        self.play(
            DrawBorderThenFill(e_axes), FadeInByLetter(e_label_x), FadeInByLetter(e_label_y),
            DrawBorderThenFill(v_axes), FadeInByLetter(v_label_x), FadeInByLetter(v_label_y),run_time=1
        )  # ⏱️ t = 0:12.00
        
        self.play(
            DrawBorderThenFill(e_line),
            DrawBorderThenFill(v_line)
        )  # ⏱️ t = 0:13.00
        self.wait(3.5)  # "In this neat example, the potential decreases linearly..."  # ⏱️ t = 0:14.00
        
        # Show equations below the V graph with proper color coding
        delta_u_eq = Tex(r"\Delta U = -QEd", font_size=24, color=ORANGE).next_to(v_axes, DOWN, buff=0.5)
        delta_u_eq[0:2].set_color(PURPLE)  # ΔU
        delta_u_eq[5].set_color(YELLOW)      # E
        delta_u_eq[6].set_color(GOLD)      # d
        
        self.play(FadeInByLetter(delta_u_eq))  # ⏱️ t = 0:17.50
        self.wait(4)  # "potential difference across the plates is just minus E times d"  # ⏱️ t = 0:18.50
        
        # Transform to potential difference
        delta_v_eq = Tex(r"\Delta V = -Ed", font_size=24, color=ORANGE).move_to(delta_u_eq.get_center())
        delta_v_eq[0:2].set_color(TEAL)    # ΔV
        delta_v_eq[4].set_color(YELLOW)      # E
        delta_v_eq[5].set_color(GOLD)      # d
        
        self.play(ReplacementTransform(delta_u_eq, delta_v_eq))  # ⏱️ t = 0:22.50
        self.wait(4)  # ⏱️ t = 0:23.50
        
        # Show general form below
        u_r_eq = Tex(r"U(r) = -QEr", font_size=24, color=GREEN).next_to(delta_v_eq, DOWN, buff=0.3)
        u_r_eq[0].set_color(PURPLE)      # U(r)
        u_r_eq[2].set_color(GOLD)      # U(r)
        u_r_eq[7].set_color(YELLOW)        # Q
        u_r_eq[8].set_color(GOLD)          # r
        
        self.play(FadeInByLetter(u_r_eq))  # ⏱️ t = 0:27.50
        self.wait(2)  # "for any point between the plates"  # ⏱️ t = 0:28.50
        
        # Transform to potential form
        v_r_eq = Tex(r"V(r) = -Er", font_size=24, color=GREEN).move_to(u_r_eq.get_center())
        v_r_eq[0].set_color(TEAL)        # V(r)
        v_r_eq[2].set_color(GOLD)          # r
        v_r_eq[6].set_color(YELLOW)          # E
        v_r_eq[7].set_color(GOLD)          # r
        
        self.play(ReplacementTransform(u_r_eq, v_r_eq))  # ⏱️ t = 0:30.50
        self.wait(3)  # "the potential is just minus E times r"  # ⏱️ t = 0:31.50
        
        # Pause and then add the general equations
        self.wait(10)  # Pause  # ⏱️ t = 0:34.50
        
        # Fade out the specific equations
        self.play(
            FadeOut(delta_v_eq),
            FadeOut(v_r_eq)
        )  # ⏱️ t = 0:44.50
        
        # Add general V equation under E graph
        v_general_eq = Tex(r"V = -\int_{\infty}^{r} \vec{E} \cdot d\vec{r}", font_size=32, color=PURPLE).next_to(e_axes, DOWN, buff=0.3)
        v_general_eq[0].set_color(TEAL)
        v_general_eq[4:6].set_color(GOLD)
        v_general_eq[6:8].set_color(YELLOW)
        v_general_eq[9:12].set_color(GOLD)



        self.play(FadeInByLetter(v_general_eq))  # ⏱️ t = 0:45.50
        self.wait(17)  # ⏱️ t = 0:46.50
        
        # Add E equation under potential graph
        e_from_v_eq = Tex(r"\vec{E} = -\frac{dV}{dr} \hat{r}", font_size=32, color=RED).next_to(v_axes, DOWN, buff=0.3)
        e_from_v_eq[0:2].set_color(YELLOW)      # E
        e_from_v_eq[4:6].set_color(TEAL)    # dV/dr
        e_from_v_eq[7:11].set_color(GOLD)    # r̂
        
        self.play(FadeInByLetter(e_from_v_eq))  # ⏱️ t = 1:03.50
        self.wait(6)  # ⏱️ t = 1:04.50
        
        # Add brief explanation below
        brief_explanation = Tex(r"\text{(in this system, } = -\frac{\Delta V}{d} \hat{r}\text{)}", 
                               font_size=24).next_to(e_from_v_eq, DOWN, buff=0.2)
        brief_explanation[16:18].set_color(TEAL)  # ΔV/d
        brief_explanation[19:22].set_color(GOLD)     # r̂
        
        self.play(FadeInByLetter(brief_explanation))  # ⏱️ t = 1:10.50
        self.wait(6)  # ⏱️ t = 1:11.50
        
        # 4. Transition to point charge system
        # Fade out everything except E = -dV/dr equation
        self.play(
            FadeOut(capacitor_group),
            FadeOut(r_zero_marker), FadeOut(r_zero_label),
            FadeOut(r_d_marker), FadeOut(r_d_label),
            FadeOut(e_axes), FadeOut(e_label_x), FadeOut(e_label_y), FadeOut(e_line),
            FadeOut(v_axes), FadeOut(v_label_x), FadeOut(v_label_y), FadeOut(v_line),
            FadeOut(v_general_eq), FadeOut(brief_explanation),FadeOutByLetter(e_from_v_eq)
        )  # ⏱️ t = 1:17.50
        
        # Move the E = -dV/dr equation to upper right for next scene  
        e_from_v_eq_moved = e_from_v_eq.copy().move_to([3, 2.5, 0])
            # Transform(e_from_v_eq, e_from_v_eq_moved)
        self.play(
            FadeOutByLetter(title),
        )  # ⏱️ t = 1:18.50
        
        # Add new title
        new_title = TexText("Point charge in one dimension", font_size=36, color=YELLOW).to_edge(UP)
        new_title.set_color_by_gradient(YELLOW, GOLD)
        
        self.play(FadeInByLetter(new_title))  # ⏱️ t = 1:19.50
        self.wait(1)  # "But lets go to a more complex example"  # ⏱️ t = 1:20.50
        
        # Create 2D point charge in center
        point_charge = Dot(ORIGIN, radius=0.3, fill_color=RED_E)
        charge_label = Tex("+Q", font_size=32, color=WHITE).move_to(point_charge.get_center())
        
        self.play(
            DrawBorderThenFill(point_charge),
            FadeInByLetter(charge_label)
        )  # ⏱️ t = 1:21.50
        self.wait(4)  # "such as a positive point charge"  # ⏱️ t = 1:22.50
        
        # Create axes for potential plot - adapted from Potential.py ElectricPotential6
        axes = Axes(
            x_range=[-4, 4, 1],
            y_range=[-3, 1, 1],
        ).shift(DOWN)
        
        # Labels
        x_label = Tex("x", font_size=24, color=GOLD).next_to(axes.get_x_axis().get_end(), RIGHT).set_color(GOLD)
        y_label = Tex("V", font_size=24, color=GREEN).next_to(axes.get_y_axis().get_end(), UP).set_color(TEAL)
        
        self.play(
            DrawBorderThenFill(axes),
            FadeInByLetter(x_label), 
            FadeInByLetter(y_label)
        )  # ⏱️ t = 1:26.50
        self.wait(2)  # "We'll consider the field along one dimension"  # ⏱️ t = 1:27.50
        
        # Define and plot potential function for positive point charge  
        k = 1.0  # Proportionality constant
        
        def potential_func(x):
            """Potential function for positive point charge: V = k|Q|/|r|"""
            # Avoid division by zero, use small offset
            r = abs(x) if abs(x) > 0.1 else 0.1
            return k / r
        
        def electric_field_func(x):
            """Electric field: E = -dV/dx for positive point charge"""
            if abs(x) < 0.1:
                return 0  # Field is zero at the charge location
            return k * np.sign(x) / (x**2)
        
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
        
        self.wait(2)  # "If we plot the electric potential, we'll get this"  # ⏱️ t = 1:29.50
        self.play(DrawBorderThenFill(potential_curve_right), run_time=1)  # ⏱️ t = 1:31.50
        self.play(DrawBorderThenFill(potential_curve_left), run_time=1)  # ⏱️ t = 1:32.50
        
        # Create interactive point with perfect gradient animation from Potential.py
        x_tracker = ValueTracker(2)
        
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
            
            # Calculate derivative (slope): dV/dx = -k|Q|/x^2 * sign(x)
            slope = -k / (x_val**2) * np.sign(x_val)
            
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
        
        self.wait(1)  # "Likewise, the electric field, is minus the gradient of the potential curve"  # ⏱️ t = 1:33.50
        self.play(DrawBorderThenFill(initial_curve_dot),DrawBorderThenFill(initial_tangent_line),run_time=1)  # ⏱️ t = 1:34.50
        self.remove(initial_tangent_line,initial_curve_dot)
        self.add(tangent_line,curve_dot)
        
        # Show slope measurement
        def get_slope_triangle():
            x_val = x_tracker.get_value()
            if abs(x_val) < 0.1:
                x_val = 0.1 if x_val >= 0 else -0.1
            
            slope = -k / (x_val**2) * np.sign(x_val)
            
            # Triangle showing rise over run
            base_point = axes.coords_to_point(x_val, potential_func(x_val))
            run_distance = 0.3 * np.sign(x_val)  # Run in same direction as x
            run_point = axes.coords_to_point(x_val + run_distance, potential_func(x_val))
            rise_point = axes.coords_to_point(x_val + run_distance, potential_func(x_val) + slope * run_distance)
            
            triangle = Polygon(base_point, run_point, rise_point,
                             fill_color=GREEN, fill_opacity=0.3,
                             stroke_color=GREEN, stroke_width=2)
            
            # Labels
            run_label = Tex("dx", font_size=18).next_to(
                Line(base_point, run_point).get_center(), UP, buff=0.1)
            dV_dir = LEFT if slope > 0 else RIGHT
            rise_label = Tex("dV", font_size=18).next_to(
                Line(run_point, rise_point).get_center(), dV_dir, buff=0.1
            )
            
            return VGroup(triangle, run_label, rise_label)
        
        slope_indicator = always_redraw(get_slope_triangle)
        initial_slope_indicator = get_slope_triangle()
        
        self.play(DrawBorderThenFill(initial_slope_indicator),run_time=1)  # ⏱️ t = 1:35.50
        self.remove(initial_slope_indicator)
        self.add(slope_indicator)
        
        # Show gradient value and field value
        def get_gradient_text():
            x_val = x_tracker.get_value()
            if abs(x_val) < 0.1:
                x_val = 0.1 if x_val >= 0 else -0.1
            
            gradient = -k / (x_val**2) * np.sign(x_val)
            field = -gradient
            
            grad_text = Tex(f"\\frac{{dV}}{{dx}} = {gradient:.2f}", font_size=20, color=RED).to_edge(LEFT).shift(DOWN * 2)
            grad_text[0:2].set_color(TEAL)
            grad_text[3:5].set_color(GOLD)
            field_text = Tex(f"\\vec{{E}} = {field:.2f} \\hat{{x}}", font_size=20, color=ORANGE).next_to(grad_text, DOWN, buff=0.2).set_color(YELLOW)
            field_text[0:2].set_color(YELLOW)
            return VGroup(grad_text, field_text)
        
        gradient_display = always_redraw(get_gradient_text)
        initial_gradient_display = get_gradient_text()
        
        self.play(DrawBorderThenFill(initial_gradient_display),run_time=1)  # ⏱️ t = 1:36.50
        self.remove(initial_gradient_display)
        self.add(gradient_display)
        self.wait(3)  # ⏱️ t = 1:37.50
        
        # Show the key equation
        one_d_eq = Tex(r"E = -\frac{dV}{dx}\hat{x}", font_size=28, color=BLUE).to_edge(UP).shift(2*RIGHT+2*DOWN)
        one_d_eq.set_color_by_gradient(BLUE, PURPLE)
        
        self.play(FadeInByLetter(one_d_eq))  # ⏱️ t = 1:40.50
        self.wait(4)  # ⏱️ t = 1:41.50
        # Animate the point moving to show relationship
        positions = [2, 1, 0.5, -0.5, -1, -2]
        
        # First animate out the E = -dV/dr equation
        self.play(FadeOut(e_from_v_eq),FadeOut(one_d_eq))  # ⏱️ t = 1:45.50
        
        # Show nabla notation in its place with 3D subtitle
        three_d_subtitle = TexText("In 3 dimensions:", font_size=24).move_to([4.5, 3, 0])
        nabla_eq = Tex(r"\vec{E} = -\nabla V", font_size=32).move_to([4.5, 2.5, 0])
        nabla_eq[0:2].set_color(YELLOW)
        nabla_eq[5].set_color(TEAL)
        nabla_box = SurroundingRectangle(nabla_eq, color=PURPLE, buff=0.2)
        
        expanded_nabla = Tex(
            r"\nabla = \begin{bmatrix} \frac{\partial}{\partial x} \\ \frac{\partial}{\partial y} \\ \frac{\partial}{\partial z}\end{bmatrix}",
            font_size=32, color=PURPLE
        ).next_to(nabla_box, DOWN, buff=0.3)
        nabla_eq_note = TexText(r"($\nabla$: nabla)", font_size=20).next_to(expanded_nabla,DOWN,buff=0.1)

        
        # self.wait(5)  # "If we were to consider all three dimensions"
        
        self.play(FadeInByLetter(three_d_subtitle))  # ⏱️ t = 1:46.50
        self.wait(3)  # ⏱️ t = 1:47.50
        self.play(
            FadeInByLetter(nabla_eq),
            DrawBorderThenFill(nabla_box),run_time=1
        )  # ⏱️ t = 1:50.50
        self.wait(4)  # ⏱️ t = 1:51.50
        self.play(FadeInByLetter(expanded_nabla))  # ⏱️ t = 1:55.50
        self.wait(1)  # ⏱️ t = 1:56.50
        self.play(FadeInByLetter(nabla_eq_note))  # ⏱️ t = 1:57.50
        self.wait(41)  # "Don't get too intimidated by this..."  # ⏱️ t = 1:58.50
        self.play(FadeOutByLetter(three_d_subtitle),FadeOut(nabla_box),FadeOutByLetter(nabla_eq),FadeOutByLetter(expanded_nabla),FadeOutByLetter(nabla_eq_note))  # ⏱️ t = 2:39.50
        self.wait(1)  # ⏱️ t = 2:40.50
        self.play(FadeInByLetter(one_d_eq))  # ⏱️ t = 2:41.50
        
        # Final message with field arrows
        final_text = TexText("Field always points towards more negative potential", font_size=24, color=YELLOW).to_edge(DOWN)
        final_text[0:5].set_color(YELLOW)
        final_text[36:45].set_color(TEAL)
        # Create field arrows above the text showing magnitude variation
        arrows = VGroup()
        arrow_positions = [-2.5, -1.5, -0.5, 0.5, 1.5, 2.5]
        
        for i, x_pos in enumerate(arrow_positions):
            # Make arrows larger near center (charge location), smaller away
            distance_from_center = abs(x_pos)
            # Inverse relationship: closer = larger field
            arrow_length = 0.8 / (1 + distance_from_center * 0.5)
            
            if x_pos < 0:
                # Arrows pointing left (toward center)
                arrow = Arrow(
                    start=np.array([x_pos + arrow_length/2, -1.8, 0]),
                    end=np.array([x_pos - arrow_length/2, -1.8, 0]),
                    color=YELLOW,
                    stroke_width=3,
                    buff=0
                )
            else:
                # Arrows pointing right (away from center)  
                arrow = Arrow(
                    start=np.array([x_pos - arrow_length/2, -1.8, 0]),
                    end=np.array([x_pos + arrow_length/2, -1.8, 0]),
                    color=YELLOW,
                    stroke_width=3,
                    buff=0
                )
            arrows.add(arrow)
        
        self.play(FadeInByLetter(final_text))  # ⏱️ t = 2:42.50
        self.play(
            LaggedStart(*[GrowArrow(arrow) for arrow in arrows], lag_ratio=0.1),
            run_time=1
        )  # ⏱️ t = 2:43.50

        for pos in positions[1:]:
            self.play(x_tracker.animate.set_value(pos), run_time=1)  # ⏱️ t = 2:44.50
            self.wait(0.5)  # ⏱️ t = 2:45.50
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 04 s.mp3')        

        # One final sweep to show the relationship
        self.play(x_tracker.animate.set_value(2), run_time=2)  # ⏱️ t = 2:46.00
        self.wait(1)  # ⏱️ t = 2:48.00
        
        # Fade out demonstration
        self.remove(gradient_display,slope_indicator,tangent_line,curve_dot)
        self.add(initial_gradient_display,initial_slope_indicator,initial_tangent_line,initial_curve_dot)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 02 s.mp3')        

        self.play(
            FadeOut(axes), FadeOut(x_label), FadeOut(y_label), 
            FadeOut(potential_curve_left), FadeOut(potential_curve_right), 
            FadeOut(initial_curve_dot), FadeOut(initial_tangent_line), 
            FadeOut(initial_slope_indicator), FadeOut(initial_gradient_display), 
            FadeOut(point_charge), FadeOut(charge_label), FadeOut(new_title),
            FadeOut(final_text), FadeOut(arrows),FadeOut(one_d_eq),
            run_time=1
        )  # ⏱️ t = 2:49.00
        
        self.wait(1)  # ⏱️ t = 2:50.00




class ElectricPotential6_3(InteractiveScene):
    def construct(self):


        # Initial pause
        # self.wait(1)
        
        # 1. Show the three key expressions we've established
        title = TexText("So far:", font_size=36).to_edge(UP)
        self.play(FadeInByLetter(title))  # ⏱️ t = 0:00.00
        self.wait(1)  # ⏱️ t = 0:01.00
        
        # Expression 1: Force to electric field
        expr1 = Tex(r"\vec{F} = Q\vec{E}", font_size=32).shift(UP * 1.5)
        expr1_label = TexText("Force to Electric Field", font_size=24).next_to(expr1, DOWN, buff=0.2)
        
        self.play(FadeInByLetter(expr1))  # ⏱️ t = 0:02.00
        # self.play(Write(expr1_label))
        self.wait(3)  # ⏱️ t = 0:03.00
        
        # Expression 2: Field/Force to potential energy
        expr2 = Tex(r"U(\vec{r}_i) = -Q\int_{\infty}^{r_i} \vec{E} \cdot d\vec{r}", font_size=32).next_to(expr1, DOWN, buff=1)
        expr2_label = Text("Field to Potential Energy", font_size=24).next_to(expr2, DOWN, buff=0.2)
        
        self.play(FadeInByLetter(expr2))  # ⏱️ t = 0:06.00
        # self.play(Write(expr2_label))
        self.wait(3)  # ⏱️ t = 0:07.00
        
        # Expression 3: Potential energy to potential
        expr3 = Tex(r"V = \frac{U}{Q}", font_size=32).next_to(expr2, DOWN, buff=1)
        expr3_label = Text("Potential Energy to Potential", font_size=24).next_to(expr3, DOWN, buff=0.2)
        
        self.play(FadeInByLetter(expr3))  # ⏱️ t = 0:10.00
        # self.play(Write(expr3_label))
        self.wait(8)  # ⏱️ t = 0:11.00
        
        # Clear the screen
        self.play(
            FadeOutByLetter(title), FadeOutByLetter(expr1), FadeOutByLetter(expr2), FadeOutByLetter(expr3)
        )  # ⏱️ t = 0:19.00
        self.wait(1)  # ⏱️ t = 0:20.00
        
        # 2. Now derive the potential to field relationship
        derive_title = TexText("Deriving: Potential to Electric Field", font_size=36).to_edge(UP)
        # self.play(Write(derive_title))
        self.wait(1)  # ⏱️ t = 0:21.00
        
        # Start with work done by field
        work_eq = Tex(r"W = Q \int_{r_1}^{r_2} \vec{E} \cdot d\vec{r}", font_size=28).shift(UP * 2)
        work_label = TexText("Work done by field", font_size=20).next_to(work_eq, RIGHT, buff=0.5)
        
        self.play(FadeInByLetter(work_eq))  # ⏱️ t = 0:22.00
        # self.play(Write(work_label))
        self.wait(4)  # ⏱️ t = 0:23.00
        
        # Change in potential energy is minus this
        delta_u_eq = Tex(r"\Delta U = -W = -Q \int_{r_1}^{r_2} \vec{E} \cdot d\vec{r}", font_size=28).next_to(work_eq, DOWN, buff=0.8)
        delta_u_label = TexText("Change in potential energy", font_size=20).next_to(delta_u_eq, RIGHT, buff=0.3)
        
        self.play(FadeInByLetter(delta_u_eq))  # ⏱️ t = 0:27.00
        # self.play(Write(delta_u_label))
        self.wait(4)  # ⏱️ t = 0:28.00
        
        # Potential difference is delta U divided by Q
        delta_v_eq = Tex(r"\Delta V = \frac{\Delta U}{Q} = -\int_{r_1}^{r_2} \vec{E} \cdot d\vec{r}", font_size=28).next_to(delta_u_eq, DOWN, buff=0.8)
        delta_v_label = TexText("Potential difference", font_size=20).next_to(delta_v_eq, RIGHT, buff=0.3)
        delta_v_eq2 = Tex(r"\Delta V = -\int_{r_1}^{r_2} \vec{E} \cdot d\vec{r}", font_size=28).next_to(delta_u_eq, DOWN, buff=0.8)

        self.play(FadeInByLetter(delta_v_eq))  # ⏱️ t = 0:32.00
        # self.play(Write(delta_v_label))
        self.wait(7)  # ⏱️ t = 0:33.00
        self.play(FadeOutByLetter(work_eq),FadeOutByLetter(delta_u_eq),ReplacementTransform(delta_v_eq,delta_v_eq2))  # ⏱️ t = 0:40.00
        self.play(delta_v_eq2.animate.shift(3*UP))  # ⏱️ t = 0:41.00
        # Clear labels for cleaner look
        # self.play(FadeOut(VGroup(work_label, delta_u_label, delta_v_label)))
        self.wait(1)  # ⏱️ t = 0:42.00
        
        # 3. Introduce gradient concept
        grad_text = Text("Advanced Mathematics: Vector Calculus", font_size=28, color=YELLOW).next_to(delta_v_eq, DOWN, buff=1)
        # self.play(Write(grad_text))
        self.wait(6)  # ⏱️ t = 0:43.00
        
        # Show gradient operation
        grad_eq = Tex(r"\vec{E} = -\nabla V", font_size=36, color=GREEN).next_to(delta_v_eq2, DOWN, buff=0.8)
        grad_box = SurroundingRectangle(grad_eq, color=GREEN, buff=0.3)
        
        self.play(FadeInByLetter(grad_eq))  # ⏱️ t = 0:49.00
        self.play(DrawBorderThenFill(grad_box))  # ⏱️ t = 0:50.00
        self.wait(1)  # ⏱️ t = 0:51.00
        
        # 4. Explain nabla symbol
        nabla_explanation = TexText(r"$\nabla$ (nabla) is the gradient operator", font_size=24).next_to(grad_box, DOWN, buff=0.5)
        self.play(FadeInByLetter(nabla_explanation))  # ⏱️ t = 0:52.00
        self.wait(6)  # ⏱️ t = 0:53.00
        
        # Show nabla components
        nabla_components = Tex(r"\nabla = \left[ \frac{\partial}{\partial x} , \frac{\partial}{\partial y} , \frac{\partial}{\partial z} \right]", font_size=24).next_to(nabla_explanation, DOWN, buff=0.5)
        self.play(FadeInByLetter(nabla_components))  # ⏱️ t = 0:59.00
        self.wait(10)  # ⏱️ t = 1:00.00
        
        # Expand the gradient
        expanded_grad = Tex(r"\vec{E} = - \left[ \frac{\partial V}{\partial x} , \frac{\partial V}{\partial y} , \frac{\partial V}{\partial z} \right]", font_size=24).next_to(nabla_components, DOWN, buff=0.5)
        self.play(FadeInByLetter(expanded_grad))  # ⏱️ t = 1:10.00
        self.wait(7)  # ⏱️ t = 1:11.00
        
        # Clear everything for 1D visualization
        self.play(
            FadeOutByLetter(delta_v_eq2),FadeOutByLetter(nabla_explanation),FadeOutByLetter(nabla_components), FadeOutByLetter(expanded_grad)
        )  # ⏱️ t = 1:18.00
        # self.wait(1)
        
        # Keep the main relationship visible
        main_eq = Tex(r"\vec{E} = -\nabla V", font_size=32, color=GREEN).to_edge(UP)
        main_box = SurroundingRectangle(main_eq, color=GREEN, buff=0.2)
        self.play(
            Transform(grad_eq, main_eq),
            Transform(grad_box, main_box)
        )  # ⏱️ t = 1:19.00
        # self.wait(1)
        
        # 5. Simplify to 1D case
        one_d_title = TexText("In 1 dimension:", font_size=28).next_to(main_box, DOWN, buff=0.5)
        self.play(FadeInByLetter(one_d_title))  # ⏱️ t = 1:20.00
        # self.wait(1)
        
        one_d_eq = Tex(r"E = -\frac{dV}{dx}", font_size=32, color=BLUE).next_to(one_d_title, DOWN, buff=0.5)
        one_d_box = SurroundingRectangle(one_d_eq, color=BLUE, buff=0.2)
        
        self.play(FadeInByLetter(one_d_eq))  # ⏱️ t = 1:21.00
        self.play(DrawBorderThenFill(one_d_box))  # ⏱️ t = 1:22.00
        self.wait(1)  # ⏱️ t = 1:23.00
        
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
        )  # ⏱️ t = 1:24.00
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
        
        self.play(DrawBorderThenFill(axes),FadeInByLetter(x_label), FadeInByLetter(y_label))  # ⏱️ t = 1:25.00
        # self.wait(1)
        
        # Add negative point charge at origin
        charge_sphere = Sphere(radius=0.1,resolution=[30,30], color=BLUE_E).move_to(axes.coords_to_point(0, 0, 0))
        charge_label = Tex("-Q", font_size=20, color=WHITE).next_to(charge_sphere, DOWN, buff=0.1)
        
        self.play(FadeIn(charge_sphere))  # ⏱️ t = 1:26.00
        self.play(FadeInByLetter(charge_label))  # ⏱️ t = 1:27.00
        self.wait(1)  # ⏱️ t = 1:28.00
        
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
        
        self.play(DrawBorderThenFill(potential_curve_left), run_time=1)  # ⏱️ t = 1:29.00
        self.play(DrawBorderThenFill(potential_curve_right), run_time=1)  # ⏱️ t = 1:30.00
        self.wait(1)  # ⏱️ t = 1:31.00
        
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
        self.wait(1)  # ⏱️ t = 1:32.00
        self.play(DrawBorderThenFill(initial_curve_dot))  # ⏱️ t = 1:33.00
        self.play(DrawBorderThenFill(initial_tangent_line))  # ⏱️ t = 1:34.00
        self.remove(initial_tangent_line,initial_curve_dot)
        self.add(tangent_line,curve_dot)
        self.wait(1)  # ⏱️ t = 1:35.00
        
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
        
        self.play(DrawBorderThenFill(initial_slope_indicator))  # ⏱️ t = 1:36.00
        self.remove(initial_slope_indicator)
        self.add(slope_indicator)
        self.wait(1)  # ⏱️ t = 1:37.00
        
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
        
        self.play(DrawBorderThenFill(initial_gradient_display))  # ⏱️ t = 1:38.00
        self.remove(initial_gradient_display)
        self.add(gradient_display)
        self.wait(2)  # ⏱️ t = 1:39.00
        
        # 11. Animate the point moving to show relationship
        positions = [-2, -1, -0.5, 0.5, 1, 2]
        
        for pos in positions[1:]:
            self.play(x_tracker.animate.set_value(pos), run_time=1)  # ⏱️ t = 1:41.00
            self.wait(0.5)  # ⏱️ t = 1:42.00
        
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
        )  # ⏱️ t = 1:42.50
        self.wait(2)  # ⏱️ t = 1:44.50
        
        # 13. Final emphasis on "downhill" concept
        downhill_text = TexText("Field always points downhill", font_size=24, color=YELLOW).to_edge(RIGHT).shift(DOWN * 2)
        self.play(FadeInByLetter(downhill_text))  # ⏱️ t = 1:46.50
        self.wait(1)  # ⏱️ t = 1:47.50
        
        # 14. One final sweep to show the relationship
        self.play(x_tracker.animate.set_value(-2), run_time=2)  # ⏱️ t = 1:48.50
        # self.play(x_tracker.animate.set_value(2.5), run_time=3, rate_func=smooth)
        self.wait(1)  # ⏱️ t = 1:50.50
        
        # 15. Fade out demonstration, keep key equations
        self.remove(gradient_display,slope_indicator,tangent_line,curve_dot)
        self.add(initial_gradient_display,initial_slope_indicator,initial_tangent_line,initial_curve_dot)
        self.play(
            UnDrawBorderThenFadeFill(axes), FadeOutByLetter(x_label), FadeOutByLetter(y_label), UnDrawBorderThenFadeFill(potential_curve_left), UnDrawBorderThenFadeFill(potential_curve_right), 
                UnDrawBorderThenFadeFill(initial_curve_dot), UnDrawBorderThenFadeFill(initial_tangent_line), UnDrawBorderThenFadeFill(initial_slope_indicator), UnDrawBorderThenFadeFill(initial_gradient_display), 
                UnDrawBorderThenFadeFill(field_arrows), FadeOutByLetter(field_label), FadeOutByLetter(downhill_text), FadeOut(charge_sphere), FadeOutByLetter(charge_label),
            run_time=1
        )  # ⏱️ t = 1:51.50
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
        )  # ⏱️ t = 1:52.50
        
        self.wait(1)  # ⏱️ t = 1:53.50


class ElectricPotential8(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_4_Potential/audio_revamp/Electric_Potential_revamp_8.mp3')
        
        # Transform title to summary
        summary_title = TexText("Summary", font_size=48, color=WHITE).to_edge(UP, buff=0.5)
        summary_title.set_color_by_gradient(YELLOW, GOLD)
        
        self.play(FadeInByLetter(summary_title))  # ⏱️ t = 0:00.00
        
        # Create first table with equations (Energy table)
        # Table structure: 4 columns x 4 rows
        # Headers: Quantity, General, Point charge, Capacitor
        # Rows: Work done by field, Change in potential energy, Electrical potential energy
        
        # Define table dimensions and positioning
        table_width = 12
        table_height = 6
        col_width = table_width / 4
        row_height = table_height / 4
        table_center = ORIGIN + DOWN * 0.5
        
        # Create table border
        table_border = Rectangle(
            width=table_width, 
            height=table_height,
            stroke_color=WHITE,
            stroke_width=2,
            fill_opacity=0
        ).move_to(table_center)
        
        # Create grid lines
        grid_lines = VGroup()
        
        # Vertical lines
        for i in range(1, 4):
            x_pos = table_center[0] - table_width/2 + i * col_width
            line = Line(
                start=[x_pos, table_center[1] + table_height/2, 0],
                end=[x_pos, table_center[1] - table_height/2, 0],
                stroke_color=WHITE,
                stroke_width=1
            )
            grid_lines.add(line)
        
        # Horizontal lines
        for i in range(1, 4):
            y_pos = table_center[1] + table_height/2 - i * row_height
            line = Line(
                start=[table_center[0] - table_width/2, y_pos, 0],
                end=[table_center[0] + table_width/2, y_pos, 0],
                stroke_color=WHITE,
                stroke_width=1
            )
            grid_lines.add(line)
        
        # Helper function to get cell center
        def get_cell_center(row, col):
            x = table_center[0] - table_width/2 + (col + 0.5) * col_width
            y = table_center[1] + table_height/2 - (row + 0.5) * row_height
            return np.array([x, y, 0])

        def get_cell_center2(row, col):
            x = table_center[0] - table_width/2 + (col + 0.5) * col_width
            y = table_center[1] + table_height2/2 - (row + 0.5) * row_height2
            return np.array([x, y, 0])
        
        # Headers (row 0)
        header_quantity = TexText("Quantity", font_size=32, color=YELLOW).move_to(get_cell_center(0, 0))
        header_general = TexText("General", font_size=32, color=YELLOW).move_to(get_cell_center(0, 1))
        header_point = TexText("Point charge", font_size=32, color=YELLOW).move_to(get_cell_center(0, 2))
        header_capacitor = TexText("Capacitor", font_size=32, color=YELLOW).move_to(get_cell_center(0, 3))
        
        # Row labels (column 0)
        label_work = TexText(r"Work done $W$ by electric \\ field on a test charge:", font_size=28).move_to(get_cell_center(1, 0))
        label_work.set_color_by_gradient(BLUE, GREEN)
        
        label_delta_u = TexText(r"Change in electrical \\ potential energy $\Delta U$:", font_size=28).move_to(get_cell_center(2, 0)).set_color_by_gradient(PURPLE,RED)
        
        label_u = TexText(r"Electrical potential \\ energy $U$:", font_size=28, color=PURPLE).move_to(get_cell_center(3, 0)).set_color_by_gradient(PURPLE,RED)
        
        # Equations
        # Row 1: Work done by field
        work_general = Tex(r"Q \int_{r_{\text{initial}}}^{r_{\text{final}}} \vec{E} \cdot d\vec{r}", font_size=28).move_to(get_cell_center(1, 1))
        work_general[2:16].set_color(GOLD)  # E
        work_general[16:18].set_color(YELLOW)  # dr
        work_general[19:22].set_color(GOLD)  # dr

        work_point = Tex(r"\frac{Q_1 Q_2}{4\pi\varepsilon_0}\left(\frac{1}{r_{\text{initial}}} - \frac{1}{r_{\text{final}}}\right)", font_size=28).move_to(get_cell_center(1, 2))
        work_point[12:20].set_color(GOLD)  # r2
        work_point[23:29].set_color(GOLD)
        
        work_capacitor = Tex(r"Q_2 E (r_{\text{final}} - r_{\text{initial}})", font_size=28).move_to(get_cell_center(1, 3))
        work_capacitor[2].set_color(YELLOW)  # E
        work_capacitor[4:10].set_color(GOLD)  # d
        work_capacitor[11:19].set_color(GOLD)  # d

        # Row 2: Change in potential energy
        delta_u_general = Tex(r"-W", font_size=28).move_to(get_cell_center(2, 1))
        delta_u_general[1].set_color_by_gradient(BLUE, GREEN)  # W
        
        delta_u_point = Tex(r"-\frac{Q_1 Q_2}{4\pi\varepsilon_0}\left(\frac{1}{r_{\text{initial}}} - \frac{1}{r_{\text{final}}}\right)", font_size=28).move_to(get_cell_center(2, 2))
        delta_u_point[13:21].set_color(GOLD)  # r1
        delta_u_point[24:30].set_color(GOLD)  # r2
        
        delta_u_capacitor = Tex(r"-Q_2 E (r_{\text{final}} - r_{\text{initial}})", font_size=28).move_to(get_cell_center(2, 3))
        delta_u_capacitor[3].set_color(YELLOW)  # E
        delta_u_capacitor[5:11].set_color(GOLD)  # d
        delta_u_capacitor[12:20].set_color(GOLD)  # d

        # Row 3: Electrical potential energy
        u_general = Tex(r"-Q \int_{\infty}^{r_{\text{final}}} \vec{E} \cdot d\vec{r}", font_size=28).move_to(get_cell_center(3, 1))
        u_general[3:10].set_color(GOLD)  # r
        u_general[10:12].set_color(YELLOW)  # E
        u_general[13:16].set_color(GOLD)  # dr
        
        u_point = Tex(r"\frac{Q_1 Q_2}{4\pi\varepsilon_0 r_{\text{final}}}", font_size=28).move_to(get_cell_center(3, 2))
        u_point[9:15].set_color(GOLD)  # r
        
        u_capacitor = Tex(r"-Q_2 E r_{\text{final}}", font_size=28).move_to(get_cell_center(3, 3))
        u_capacitor[3].set_color(YELLOW)  # E
        u_capacitor[4:10].set_color(GOLD)  # r
        
        # Draw first table structure
        self.play(DrawBorderThenFill(table_border))  # ⏱️ t = 0:01.00
        self.play(LaggedStart(*[DrawBorderThenFill(line) for line in grid_lines], lag_ratio=0.1))  # ⏱️ t = 0:02.00
        
        # Add headers
        self.play(
            FadeInByLetter(header_quantity),
            FadeInByLetter(header_general),
            FadeInByLetter(header_point),
            FadeInByLetter(header_capacitor)
        )  # ⏱️ t = 0:03.00
        self.wait(1)  # ⏱️ t = 0:04.00
        
        # Add row labels
        self.play(
            FadeInByLetter(label_work),
            FadeInByLetter(label_delta_u),
            FadeInByLetter(label_u)
        )  # ⏱️ t = 0:05.00
        
        # Add equations for first table
        self.play(
            FadeInByLetter(work_general),
            FadeInByLetter(delta_u_general),
            FadeInByLetter(u_general)
        )  # ⏱️ t = 0:06.00
        self.wait(12)  # "Here are the general equations for the electrical potential energy..."  # ⏱️ t = 0:07.00
        
        self.play(
            FadeInByLetter(work_point),
            FadeInByLetter(delta_u_point),
            FadeInByLetter(u_point)
        )  # ⏱️ t = 0:19.00
        self.wait(1)  # ⏱️ t = 0:20.00
        
        self.play(
            FadeInByLetter(work_capacitor),
            FadeInByLetter(delta_u_capacitor),
            FadeInByLetter(u_capacitor)
        )  # ⏱️ t = 0:21.00
        self.wait(3)  # "Applying this to a point charge system..."  # ⏱️ t = 0:22.00
        
        # Fade out first table
        self.play(
            FadeOut(table_border),
            *[FadeOut(line) for line in grid_lines],
            FadeOutByLetter(header_quantity),
            FadeOutByLetter(header_general),
            FadeOutByLetter(header_point),
            FadeOutByLetter(header_capacitor),
            FadeOutByLetter(label_work),
            FadeOutByLetter(label_delta_u),
            FadeOutByLetter(label_u),
            FadeOutByLetter(work_general),
            FadeOutByLetter(work_point),
            FadeOutByLetter(work_capacitor),
            FadeOutByLetter(delta_u_general),
            FadeOutByLetter(delta_u_point),
            FadeOutByLetter(delta_u_capacitor),
            FadeOutByLetter(u_general),
            FadeOutByLetter(u_point),
            FadeOutByLetter(u_capacitor)
        )  # ⏱️ t = 0:25.00
        
        # Create second table for potential equations
        # New table border (3 rows instead of 4)
        table_height2 = 4.5
        row_height2 = table_height2 / 3
        
        table_border2 = Rectangle(
            width=table_width, 
            height=table_height2,
            stroke_color=WHITE,
            stroke_width=2,
            fill_opacity=0
        ).move_to(table_center)
        
        # New grid lines
        grid_lines2 = VGroup()
        
        # Vertical lines
        for i in range(1, 4):
            x_pos = table_center[0] - table_width/2 + i * col_width
            line = Line(
                start=[x_pos, table_center[1] + table_height/2 *3/4, 0],
                end=[x_pos, table_center[1] - table_height/2 * 3/4, 0],
                stroke_color=WHITE,
                stroke_width=1
            )
            grid_lines2.add(line)
        
        # Horizontal lines
        for i in range(1, 3):  # Only 2 horizontal lines for 3 rows
            y_pos = table_center[1] + table_height2/2 - i * row_height2
            line = Line(
                start=[table_center[0] - table_width/2, y_pos, 0],
                end=[table_center[0] + table_width/2, y_pos, 0],
                stroke_color=WHITE,
                stroke_width=1
            )
            grid_lines2.add(line)
        
        # Headers for second table (same)
        header_quantity2 = TexText("Quantity", font_size=32, color=YELLOW).move_to(get_cell_center2(0, 0))
        header_general2 = TexText("General", font_size=32, color=YELLOW).move_to(get_cell_center2(0, 1))
        header_point2 = TexText("Point charge", font_size=32, color=YELLOW).move_to(get_cell_center2(0, 2))
        header_capacitor2 = TexText("Capacitor", font_size=32, color=YELLOW).move_to(get_cell_center2(0, 3))
        
        # New row labels for potential table
        label_potential_diff = TexText(r"Potential difference \\ $V_{\text{final}} - V_{\text{initial}}$:", font_size=28).move_to(get_cell_center2(1, 0))
        label_potential_diff.set_color_by_gradient(TEAL, GREY_A)
        
        label_potential = TexText(r"Electric potential \\ $V$:", font_size=28).move_to(get_cell_center2(2, 0))
        label_potential.set_color_by_gradient(TEAL, GREY_A)
        
        # Potential difference equations
        pot_diff_general = Tex(r"\int_{r_{\text{initial}}}^{r_{\text{final}}} \vec{E} \cdot d\vec{r}", font_size=28).move_to(get_cell_center2(1, 1))
        pot_diff_general[1:15].set_color(GOLD)  # integral
        pot_diff_general[15:17].set_color(YELLOW)  # E
        pot_diff_general[18:21].set_color(GOLD)  # dr
        
        pot_diff_point = Tex(r"\frac{Q}{4\pi\varepsilon_0}\left(\frac{1}{r_{\text{final}}} - \frac{1}{r_{\text{initial}}}\right)", font_size=28).move_to(get_cell_center2(1, 2))
        pot_diff_point[9:15].set_color(GOLD)  # r_final
        pot_diff_point[18:26].set_color(GOLD)  # r_initial
        
        pot_diff_capacitor = Tex(r"E d", font_size=28).move_to(get_cell_center2(1, 3))
        pot_diff_capacitor[0].set_color(YELLOW)  # E
        pot_diff_capacitor[1].set_color(GOLD)  # d
        
        # Potential equations
        potential_general = Tex(r"\int_{\infty}^{r_{\text{final}}} \vec{E} \cdot d\vec{r}", font_size=28).move_to(get_cell_center2(2, 1))
        potential_general[1:8].set_color(GOLD)  # integral
        potential_general[8:10].set_color(YELLOW)  # E
        potential_general[11:14].set_color(GOLD)  # dr
        
        potential_point = Tex(r"\frac{Q}{4\pi\varepsilon_0 r_{\text{final}}}", font_size=28).move_to(get_cell_center2(2, 2))
        potential_point[6:12].set_color(GOLD)  # r
        
        potential_capacitor = Tex(r"E r_{\text{final}}", font_size=28).move_to(get_cell_center2(2, 3))
        potential_capacitor[0].set_color(YELLOW)  # E
        potential_capacitor[1:7].set_color(GOLD)  # x
        
        # Draw second table
        self.play(DrawBorderThenFill(table_border2),LaggedStart(*[DrawBorderThenFill(line) for line in grid_lines2], lag_ratio=0.1),run_time=1)  # ⏱️ t = 0:26.00
        
        # Add headers
        self.play(
            FadeInByLetter(header_quantity2),
            FadeInByLetter(header_general2),
            FadeInByLetter(header_point2),
            FadeInByLetter(header_capacitor2)
        )  # ⏱️ t = 0:27.00
        
        # Add row labels
        self.play(
            FadeInByLetter(label_potential_diff),
            FadeInByLetter(label_potential)
        )  # ⏱️ t = 0:28.00
        self.wait(4)  # ⏱️ t = 0:29.00
        
        # Add potential equations
        self.play(
            FadeInByLetter(pot_diff_general),
            FadeInByLetter(potential_general)
        )  # ⏱️ t = 0:33.00
        self.wait(4)  # "The general expressions for the potential and potential difference..."  # ⏱️ t = 0:34.00
        
        self.play(
            FadeInByLetter(pot_diff_point),
            FadeInByLetter(potential_point)
        )  # ⏱️ t = 0:38.00
        self.wait(1)  # ⏱️ t = 0:39.00
        
        self.play(
            FadeInByLetter(pot_diff_capacitor),
            FadeInByLetter(potential_capacitor)
        )  # ⏱️ t = 0:40.00
        self.wait(2)  # "Applying these expressions to a point charge system..."  # ⏱️ t = 0:41.00
        
        # Fade out second table
        self.play(
            FadeOut(table_border2),
            *[FadeOut(line) for line in grid_lines2],
            FadeOutByLetter(header_quantity2),
            FadeOutByLetter(header_general2),
            FadeOutByLetter(header_point2),
            FadeOutByLetter(header_capacitor2),
            FadeOutByLetter(label_potential_diff),
            FadeOutByLetter(label_potential),
            FadeOutByLetter(pot_diff_general),
            FadeOutByLetter(pot_diff_point),
            FadeOutByLetter(pot_diff_capacitor),
            FadeOutByLetter(potential_general),
            FadeOutByLetter(potential_point),
            FadeOutByLetter(potential_capacitor)
        )  # ⏱️ t = 0:43.00
        self.wait(1)  # ⏱️ t = 0:44.00
        
        # Add bullet points about equipotential lines and gradient
        equipotential_bullet = TexText(r"• Equipotential lines/surfaces: regions with equal potential, perpendicular to field lines", font_size=32).set_color_by_gradient(TEAL, GREY_A)
        equipotential_bullet.next_to(summary_title, DOWN, buff=1.5).shift(0.5*LEFT)
        
        gradient_bullet = TexText(r"• Electric field is the negative gradient of potential: $\vec{E} = -\nabla V$", font_size=32).set_color_by_gradient(TEAL, GREY_A)
        gradient_bullet.next_to(equipotential_bullet, DOWN, buff=0.3).align_to(equipotential_bullet, LEFT)
        
        self.play(FadeInByLetter(equipotential_bullet))  # ⏱️ t = 0:45.00
        self.wait(9)  # "We should also note that there are regions in space..."  # ⏱️ t = 0:46.00
        
        self.play(FadeInByLetter(gradient_bullet))  # ⏱️ t = 0:55.00
        self.wait(35)  # Additional time for gradient explanation  # ⏱️ t = 0:56.00
        
        # Enhanced next lecture teaser
        Nexttimetext2 = TexText(r"Electrical circuits", font_size=52).set_color_by_gradient(YELLOW, GOLD).to_edge(BOTTOM).shift(DOWN*1.75)
        Nexttimetext1 = TexText(r"Next Lecture:", font_size=32).set_color_by_gradient(YELLOW, GOLD).next_to(Nexttimetext2, UP, aligned_edge=LEFT)
        
        self.play(FadeInByLetter(Nexttimetext1))  # ⏱️ t = 1:31.00
        self.wait(0.5)  # ⏱️ t = 1:32.00
        self.play(FadeInByLetter(Nexttimetext2))  # ⏱️ t = 1:32.50
        self.wait(15)  # "In the next lecture, we'll see that the potential difference..."  # ⏱️ t = 1:33.50
        
        # Final fade out
        self.play(
            FadeOutByLetter(summary_title),
            FadeOutByLetter(equipotential_bullet),
            FadeOutByLetter(gradient_bullet),
            FadeOutByLetter(Nexttimetext1),
            FadeOutByLetter(Nexttimetext2)
        )  # ⏱️ t = 1:48.50
        self.wait(1)  # ⏱️ t = 1:49.50





class Thumbnail(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        # self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_4_Potential/audio_revamp/Electric_Potential_revamp_6.mp3')
        
        # self.wait(1)  # ⏱️ t = 0:00.00
        
        # # === PART 1: SINGLE POINT CHARGE SYSTEM ===
        
        # # Create single point charge
        # charge_pos = np.array([0, 0, 0])
        # charge = Dot(charge_pos, radius=0.25, fill_color=RED_E,stroke_color=BLACK)
        # charge_label = Tex(r"Q_1", font_size=32, color=WHITE).move_to(charge_pos)
        
        # # Optimized potential function for single charge
        # def single_charge_potential(x, y, charge_pos, charge_val, k_scale=2.0):
        #     """Calculate potential at (x,y) due to single point charge"""
        #     dx = x - charge_pos[0]
        #     dy = y - charge_pos[1]
        #     r = np.sqrt(dx*dx + dy*dy)
            
        #     # Avoid singularity with smooth clamping
        #     if r < 0.3:
        #         return np.sign(charge_val) * k_scale / 0.3
        #     return k_scale * charge_val / r
        
        # Create high-resolution potential surface for single charge
        # def create_potential_surface_single(resolution=400): #change to higher when finalising scene
        #     """Create 2D potential surface with color mapping"""
        #     x_range = np.linspace(-7, 7, resolution)
        #     y_range = np.linspace(-7, 7, resolution)
            
        #     # Calculate potential grid
        #     potential_grid = np.zeros((resolution, resolution))
        #     for i, x in enumerate(x_range):
        #         for j, y in enumerate(y_range):
        #             potential_grid[j, i] = single_charge_potential(x, y, charge_pos, 1.0)
            
        #     # Create surface using ImShow-style approach
        #     # Convert potential values to colors
        #     min_pot = np.min(potential_grid)
        #     max_pot = np.max(potential_grid)
            
        #     # Normalize to [0, 1] for color mapping
        #     if max_pot > min_pot:
        #         normalized_pot = (potential_grid - min_pot) / (max_pot - min_pot)
        #     else:
        #         normalized_pot = np.ones_like(potential_grid) * 0.5
            
            # Create color gradient from blue (low) through green (neutral) to red (high)
            # def potential_to_color(norm_val):
            #     # if norm_val < 0.5:
            #     #     # Blue to Green
            #     t = norm_val 
            #     return interpolate_color(GREEN, RED, t)
                # else:
                #     # Green to Red
                #     t = (norm_val - 0.5) * 2
                #     return interpolate_color(GREEN, RED, t)
            
            # # Create surface as grid of small rectangles
            # surface_group = VGroup()
            # dx = 14.0 / resolution  # x spans from -6 to 6
            # dy = 14.0 / resolution   # y spans from -4 to 4
            
            # # Sample every 4th point to reduce complexity while maintaining quality
            # sample_rate = 3
            # for i in range(0, resolution, sample_rate):
            #     for j in range(0, resolution, sample_rate):
            #         x = x_range[i]
            #         y = y_range[j]
                    
            #         color = potential_to_color(normalized_pot[j, i])
                    
            #         rect = Rectangle(
            #             width=dx * sample_rate+0.01,
            #             height=dy * sample_rate+0.01,
            #             fill_color=color,
            #             fill_opacity=0.8,
            #             stroke_width=0
            #         ).move_to([x, y, 0])
            #         rect.set_z_index(1)
                    
            #         surface_group.add(rect)
            
            # return surface_group, min_pot, max_pot
        
        # Create potential surface for single charge
        # surface_single, min_pot_single, max_pot_single = create_potential_surface_single()
        
        # # Show single charge and surface
        # self.play(
        #     FadeIn(surface_single, run_time=2),
        #     DrawBorderThenFill(charge),
        #     FadeInByLetter(charge_label),
        #     run_time=2
        # )  # ⏱️ t = 0:01.00
        # self.wait(1)  # ⏱️ t = 0:03.00
        # Create color legend for single charge

        def create_color_legend(min_val, max_val, position=RIGHT*5.5):
            """Create color legend bar"""
            legend_height = 4
            legend_width = 0.3
            num_segments = 50
            
            legend_group = VGroup()
            
            # Create color bar segments
            segment_height = legend_height / num_segments
            for i in range(num_segments):
                t = i / (num_segments - 1)
                if t < 0.5:
                    color = interpolate_color(RED, GREEN, t * 2)
                else:
                    color = interpolate_color(GREEN, BLUE, (t - 0.5) * 2)
                
                segment = Rectangle(
                    width=legend_width,
                    height=segment_height,
                    fill_color=color,
                    fill_opacity=1.0,
                    stroke_width=0
                ).move_to(position + UP * (legend_height/2 - i * segment_height - segment_height/2))
                
                legend_group.add(segment)
            
            # Add labels
            high_label = Tex(f"+", font_size=24, color=WHITE).next_to(legend_group, UP)
            low_label = Tex(f"-", font_size=24, color=WHITE).next_to(legend_group, DOWN)
            title_label = Tex("V", font_size=28, color=WHITE).next_to(high_label, UP, buff=0.2)
            
            # Background for legend
            legend_bg = Rectangle(
                width=legend_width + 0.6,
                height=legend_height + 1.5,
                fill_color=BLACK,
                fill_opacity=0.7,
                stroke_color=WHITE,
                stroke_width=1
            ).move_to(VGroup(legend_group, high_label, low_label, title_label).get_center())
            
            return VGroup(legend_bg, legend_group, high_label, low_label, title_label)
        
        # legend_single = create_color_legend(min_pot_single, max_pot_single)
        
        # self.play(FadeIn(legend_single))  # ⏱️ t = 0:04.00
        # self.wait(38)  # ⏱️ t = 0:05.00
        
        # # Create equipotential lines for single charge
        # def create_equipotential_lines_single(charge_pos, charge_val):
        #     """Create concentric equipotential circles for single charge"""
        #     equipotential_group = VGroup()
            
        #     # Different radii for equipotential circles
        #     radii = [0.2, 0.4, 0.8, 1.6, 3.2, 6.4]
        #     colors = [RED_C, ORANGE, YELLOW, GREEN_C, TEAL, BLUE_C]
            
        #     for radius, color in zip(radii, colors):
        #         circle = Circle(
        #             radius=radius,
        #             stroke_color=WHITE,
        #             stroke_width=3,
        #             stroke_opacity=0.9,
        #             fill_opacity=0
        #         ).move_to(charge_pos)
        #         circle.set_z_index(5)
                
        #         equipotential_group.add(circle)
            
        #     return equipotential_group
        
        # equipotential_single = create_equipotential_lines_single(charge_pos, 1.0)
        
        # # Add text with background
        # equipotential_text = TexText("Equipotential lines", font_size=28, color=WHITE).to_edge(UP).shift(DOWN*0.3)
        # equipotential_text.set_z_index(9)
        # equipotential_bg = SurroundingRectangle(equipotential_text, color=BLACK, fill_opacity=0.75, buff=0.15)
        # equipotential_bg.set_z_index(8)
        
        # self.play(
        #     LaggedStart(*[DrawBorderThenFill(circle) for circle in equipotential_single], lag_ratio=0.2),
        #     run_time=3
        # )  # ⏱️ t = 0:43.00
        # self.wait(17)  # ⏱️ t = 0:46.00
        # self.play(
        #     FadeIn(equipotential_bg),
        #     FadeInByLetter(equipotential_text)
        #     )  # ⏱️ t = 1:03.00
        # self.wait(18)  # "If we were to locate these regions... tends to zero"  # ⏱️ t = 1:04.00
        
        # === TRANSITION TO TWO CHARGE SYSTEM ===
        
        # Fade out single charge system
        # self.play(
        #     FadeOut(surface_single),
        #     FadeOut(legend_single),
        #     FadeOut(equipotential_single),
        #     FadeOut(charge),
        #     FadeOut(charge_label),
        #     FadeOut(equipotential_bg),
        #     FadeOut(equipotential_text),
        #     run_time=1.5
        # )  # ⏱️ t = 1:22.00
        
        # === PART 2: TWO CHARGE SYSTEM ===
        
        # Create dipole charges
        pos_charge_pos = np.array([-2, 0, 0])
        neg_charge_pos = np.array([2, 0, 0])
        
        pos_charge = Dot(pos_charge_pos, radius=0.25, fill_color=RED_E)
        neg_charge = Dot(neg_charge_pos, radius=0.25, fill_color=BLUE_E)
        pos_label = Tex(r"+Q_1", font_size=28, color=WHITE).move_to(pos_charge_pos)
        neg_label = Tex(r"-Q_2", font_size=28, color=WHITE).move_to(neg_charge_pos)
        
        # Set z_index properly
        pos_charge.set_z_index(10)
        neg_charge.set_z_index(10)
        pos_label.set_z_index(10)
        neg_label.set_z_index(10)
        
        # Optimized potential function for two charges
        def two_charge_potential(x, y, charges, k_scale=1.5):
            """Calculate potential at (x,y) due to multiple point charges"""
            total_potential = 0.0
            
            for charge_pos, charge_val in charges:
                dx = x - charge_pos[0]
                dy = y - charge_pos[1]
                r = np.sqrt(dx*dx + dy*dy)
                
                # Avoid singularity with smooth clamping
                if r < 0.25:
                    total_potential += np.sign(charge_val) * k_scale / 0.25
                else:
                    total_potential += k_scale * charge_val / r
            
            return total_potential
        
        # Create potential surface for two charges
        def create_potential_surface_dipole(resolution=400):
            """Create 2D potential surface for dipole"""
            x_range = np.linspace(-7, 7, resolution)
            y_range = np.linspace(-7, 7, resolution)
            
            charges = [(pos_charge_pos, 1.0), (neg_charge_pos, -1.0)]
            
            # Calculate potential grid
            potential_grid = np.zeros((resolution, resolution))
            for i, x in enumerate(x_range):
                for j, y in enumerate(y_range):
                    potential_grid[j, i] = two_charge_potential(x, y, charges)
            
            # Smooth clamping to avoid extreme values
            potential_grid = np.clip(potential_grid, -3.0, 3.0)
            
            # Create surface
            surface_group = VGroup()
            dx = 14.0 / resolution
            dy = 14.0 / resolution
            
            # Normalize for color mapping
            min_pot = np.min(potential_grid)
            max_pot = np.max(potential_grid)
            
            if max_pot > min_pot:
                normalized_pot = (potential_grid - min_pot) / (max_pot - min_pot)
            else:
                normalized_pot = np.ones_like(potential_grid) * 0.5
            
            # Sample every 3rd point for good quality and performance
            sample_rate = 3
            for i in range(0, resolution, sample_rate):
                for j in range(0, resolution, sample_rate):
                    x = x_range[i]
                    y = y_range[j]
                    
                    norm_val = normalized_pot[j, i]
                    
                    # Color mapping: Blue (negative) -> Green (zero) -> Red (positive)
                    if norm_val < 0.5:
                        color = interpolate_color(BLUE_B, '#111111', norm_val * 2)
                    else:
                        color = interpolate_color('#111111', RED_B, (norm_val - 0.5) * 2)
                    
                    rect = Rectangle(
                        width=dx * sample_rate+0.01,
                        height=dy * sample_rate+0.01,
                        fill_color=color,
                        fill_opacity=0.8,
                        stroke_width=0
                    ).move_to([x, y, 0])
                    rect.set_z_index(1)
                    
                    surface_group.add(rect)
            
            return surface_group, min_pot, max_pot
        
        # Create dipole surface and legend
        surface_dipole, min_pot_dipole, max_pot_dipole = create_potential_surface_dipole()
        legend_dipole = create_color_legend(min_pot_dipole, max_pot_dipole)
        
        # Show dipole system
        # more_interesting_text = TexText("Two point charges", font_size=28, color=WHITE).to_edge(UP).shift(DOWN*0.3)
        # more_interesting_text.set_z_index(9)
        # more_interesting_bg = SurroundingRectangle(more_interesting_text, color=BLACK, fill_opacity=0.75, buff=0.15)
        # more_interesting_bg.set_z_index(8)

        potential_text1 = TexText(r"Electric", font_size=300, color=BLACK).set_color(WHITE).to_edge(UP)#.shift(DOWN*1)
        potential_text2 = TexText(r"Potential", font_size=300, color=BLACK).set_color(WHITE).to_edge(DOWN)#.shift(UP*1)
        potential_text1_rect = SurroundingRectangle(potential_text1, color=BLACK, fill_opacity=0.75, buff=0.15)
        potential_text2_rect = SurroundingRectangle(potential_text2, color=BLACK, fill_opacity=0.75, buff=0.15)

        self.play(
            FadeIn(surface_dipole, run_time=2),
            # FadeIn(legend_dipole),
            # DrawBorderThenFill(pos_charge),
            # DrawBorderThenFill(neg_charge),
            # FadeInByLetter(pos_label),
            # FadeInByLetter(neg_label),
            run_time=2.5
        )  # ⏱️ t = 1:23.50
        self.wait(3.5)  # "Here's a slightly more interesting plot..."  # ⏱️ t = 1:25.50
        
        # Create equipotential lines for dipole using contour method
        def create_equipotential_lines_dipole(charges, resolution=200):
            """Create equipotential contours for dipole system"""
            x_range = np.linspace(-7.5, 7.5, resolution)
            y_range = np.linspace(-4.5, 4.5, resolution)
            
            # Calculate potential grid
            X, Y = np.meshgrid(x_range, y_range)
            Z = np.zeros_like(X)
            
            for i in range(X.shape[0]):
                for j in range(X.shape[1]):
                    Z[i, j] = two_charge_potential(X[i, j], Y[i, j], charges)
            
            # Create contour lines
            import matplotlib.pyplot as plt
            fig, ax = plt.subplots()
            
            # Define contour levels
            levels = [-4.0,-2.0, -1.0, -0.5, -0.25,-0.125, 0.125, 0.25, 0.5, 1.0, 2.0, 4.0]
            colors_mpl = ['#0000FF', '#0080FF', '#00FFFF', '#80FF80', '#FFFF80', '#FF8000', '#FF4000', '#FF0000']
            
            contours = ax.contour(X, Y, Z, levels=levels, colors=colors_mpl)
            plt.close(fig)
            
            # Convert to Manim objects
            equipotential_group = VGroup()
            color_map = {
                -4.0: BLUE, -2.0: BLUE, -1.0: BLUE_C, -0.5: TEAL, -0.25: GREEN_C,-0.125: GREEN_C,0.125: GREEN_C,
                0.25: GREEN_C, 0.5: YELLOW, 1.0: ORANGE, 2.0: RED, 4.0: RED
            }
            
            for level, collection in zip(levels, contours.collections):
                line_color = color_map.get(level, WHITE)
                for path in collection.get_paths():
                    vertices = path.vertices
                    if len(vertices) > 5:
                        # Filter points too close to charges
                        filtered_vertices = []
                        for v in vertices:
                            pos = np.array([v[0], v[1], 0])
                            too_close = any(np.linalg.norm(pos - charge_pos) < 0.3 
                                          for charge_pos, _ in charges)
                            if not too_close:
                                filtered_vertices.append(pos)
                        
                        if len(filtered_vertices) > 5:
                            line = VMobject()
                            line.set_points_as_corners(filtered_vertices + [filtered_vertices[0]])
                            line.set_stroke(GREEN_A, width=3, opacity=0.9)
                            line.set_z_index(5)
                            equipotential_group.add(line)
            
            return equipotential_group
        
        # Create and show equipotential lines
        charges = [(pos_charge_pos, 1.0), (neg_charge_pos, -1.0)]
        equipotential_dipole = create_equipotential_lines_dipole(charges)
        
        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in equipotential_dipole], lag_ratio=0.1),
            run_time=2.5
        )  # ⏱️ t = 1:29.00
        # self.play(
        #     FadeOut(more_interesting_bg),
        #     FadeOut(more_interesting_text)
        # )  # ⏱️ t = 1:31.50


        self.wait(4)  # "Here we find that the potential is more positive..."  # ⏱️ t = 1:32.50
        
        # === ADD FIELD LINES ===
        
        # Field line calculation functions (from previous scene)
        def point_charge_field(pos, charge_pos, charge_val):
            """Calculate electric field at position due to point charge"""
            r_vec = pos - charge_pos
            r_mag = np.linalg.norm(r_vec)
            if r_mag < 0.25:
                return np.array([0, 0, 0])
            r_hat = r_vec / r_mag
            k_scaled = 0.8
            return k_scaled * charge_val / (r_mag**2) * r_hat
        
        def calculate_field_at_point(pos, charges):
            """Calculate total field from multiple charges"""
            total_field = np.array([0.0, 0.0, 0.0])
            for charge_pos, charge_val in charges:
                total_field += point_charge_field(pos, charge_pos, charge_val)
            return total_field
        
        def create_field_line_from_point(start_point, charges, step_size=0.04, max_steps=300):
            """Create a field line starting from a given point"""
            points = [start_point]
            current_point = start_point.copy()
            
            for step in range(max_steps):
                field = calculate_field_at_point(current_point, charges)
                
                if np.linalg.norm(field) < 0.01:
                    break
                
                field_normalized = field / np.linalg.norm(field)
                next_point = current_point + step_size * field_normalized
                
                if (abs(next_point[0]) > 7 or abs(next_point[1]) > 4.5):
                    break
                
                too_close = any(np.linalg.norm(next_point - charge_pos) < 0.3 
                              for charge_pos, _ in charges)
                
                if too_close and step > 5:
                    break
                
                points.append(next_point)
                current_point = next_point
            
            return points
        
        def create_field_line_mobject(points, arrow_interval=30, arrow_size=0.6):
            """Creates a VMobject for the field line with arrows"""
            if len(points) < 2:
                return VGroup()
                
            line = VMobject()
            line.set_points_as_corners(points)
            line.set_stroke(BLUE_B, width=2.5, opacity=0.9)
            line.set_z_index(6)
            
            arrows = VGroup()
            for i in range(arrow_interval, len(points) - 1, arrow_interval):
                start = points[i]
                end = points[i + 1]
                
                direction = end - start
                if np.linalg.norm(direction) > 0:
                    angle = np.arctan2(direction[1], direction[0])
                    arrow = Polygon(
                        [0, 0.12, 0], [-0.12, -0.12, 0], [0.12, -0.12, 0]
                    )
                    arrow.scale(arrow_size)
                    arrow.set_fill(BLUE_B, opacity=1)
                    arrow.set_stroke(width=0)
                    arrow.set_z_index(6)
                    
                    midpoint = (start + end) / 2
                    arrow.move_to(midpoint)
                    arrow.rotate(angle - np.pi / 2, about_point=arrow.get_center())
                    arrows.add(arrow)
            
            return VGroup(line, arrows)
        
        # Generate field lines
        field_lines = VGroup()
        
        # Positive charge outward lines
        for angle in np.linspace(0, 2*np.pi, 10, endpoint=False):
            start = pos_charge_pos + 0.35 * np.array([np.cos(angle), np.sin(angle), 0])
            line_points = create_field_line_from_point(start, charges)
            if len(line_points) > 5:
                line_with_arrows = create_field_line_mobject(line_points)
                field_lines.add(line_with_arrows)
        
        # Negative charge incoming lines (trace backward)
        def trace_backward(start_point, charges, step_size=0.04, max_steps=300):
            points = [start_point]
            current_point = start_point.copy()
            for step in range(max_steps):
                field = calculate_field_at_point(current_point, charges)
                if np.linalg.norm(field) < 0.01:
                    break
                field_normalized = field / np.linalg.norm(field)
                next_point = current_point - step_size * field_normalized
                
                if (abs(next_point[0]) > 7 or abs(next_point[1]) > 4.5):
                    break
                too_close = any(np.linalg.norm(next_point - charge_pos) < 0.3 
                              for charge_pos, _ in charges)
                if too_close and step > 5:
                    break
                
                points.append(next_point)
                current_point = next_point
            return points
        
        for angle in np.linspace(-np.pi/2.5, np.pi/2.5, 4):
            start = neg_charge_pos + 0.35 * np.array([np.cos(angle), np.sin(angle), 0])
            line_points = trace_backward(start, charges)
            if len(line_points) > 5:
                # Reverse arrows for incoming lines
                line_with_arrows = create_field_line_mobject(line_points)
                # Reverse arrow direction by flipping the arrow components
                if len(line_with_arrows) > 1:  # Has arrows
                    for arrow in line_with_arrows[1]:  # Arrows group
                        arrow.rotate(np.pi)
                field_lines.add(line_with_arrows)
        
        # Show field lines
        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in field_lines], lag_ratio=0.05),
            run_time=2
        )  # ⏱️ t = 1:36.50
        self.wait(1.5)  # ⏱️ t = 1:38.50
        # Demonstrate perpendicularity
        perpendicular_text = TexText("Always perpendicular", font_size=26, color=WHITE).to_edge(UP).shift(DOWN*0.3)
        perpendicular_text.set_z_index(9)
        perpendicular_bg = SurroundingRectangle(perpendicular_text, color=BLACK, fill_opacity=0.75, buff=0.15)
        perpendicular_bg.set_z_index(8)
        potential_text2_rect
        self.play(
            # FadeIn(potential_text1_rect),
            # FadeIn(potential_text2_rect),
            FadeInByLetter(potential_text1),
            FadeInByLetter(potential_text2),
        )  # ⏱️ t = 1:40.00
        self.wait(1)



