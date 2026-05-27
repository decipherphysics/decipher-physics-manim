from manimlib import *
from gtts import gTTS
from contextlib import contextmanager
from pydub import AudioSegment
import numpy as np
from matplotlib import cm
import matplotlib.pyplot as plt
import random
from manimlib.mobject.three_dimensions import Cylinder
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
        
        self.play(FadeIn(best_view_text_1),FadeIn(phone_1),FadeIn(phone_2),FadeIn(phone_3),FadeIn(phone_text),FadeIn(phone_text_2),FadeIn(fs),FadeIn(FullScreen_text),FadeIn(notes_1),FadeIn(notes_2),FadeIn(notes_text_1),FadeIn(notes_text_2),run_time=1)
        # self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 04 s.mp3')        
        # self.play(FadeInByLetter(timestamp_text))
        # self.wait(1)

        decipher_text_1 = TexText(r"DECIPHER PHYSICS",font_size=40,color=WHITE).to_edge(DOWN,buff=0.3).set_color(WHITE)
        decipher_text_2 = TexText(r"Weekly physics lectures",font_size=32,color=GREY_C).to_edge(DOWN,buff=0.3).set_color(GREY_C)
        # self.play(FadeInByLetter(decipher_text_1),FadeInByLetter(decipher_text_2))
        self.wait(1.5)
        self.play(FadeOut(best_view_text_1),FadeOut(phone_1),FadeOut(phone_2),FadeOut(phone_3),FadeOut(phone_text),FadeOut(phone_text_2),FadeOut(fs),FadeOut(FullScreen_text),FadeOut(notes_1),FadeOut(notes_2),FadeOut(notes_text_1),FadeOut(notes_text_2))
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
        # self.play(FadeInByLetter(title_text),FadeInByLetter(subtitle_text))
        self.wait(1)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')
        # self.play(FadeOut(title_text),FadeOut(subtitle_text),FadeOut(new_path),run_time=1)


class YTBG(InteractiveScene):
    def construct(self):
        image = ImageMobject('/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_6_Ohm/Image_2.png').scale(0.45)

        title_text = TexText("DECIPHER PHYSICS", font_size=60, color=WHITE).fix_in_frame()
        subtitle_text = TexText("ANIMATED PHYSICS LECTURES", 
                           font_size=32, color=GREY_A).fix_in_frame().next_to(title_text, DOWN, buff=0.3)
        image.next_to(title_text,UP,buff=0.1).shift(0.5*DOWN)
        self.play(FadeIn(image),FadeIn(title_text),FadeIn(subtitle_text))


class Ohm1(InteractiveScene):
    def construct(self):

        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_6_Ohm/audio/Lecture_6_Ohm_1.mp3')        

        # === PART 1: TITLE ===
        
        # Create title
        title = TexText("Previous lecture:", font_size=42).set_color_by_gradient(YELLOW,GREEN)
        title.to_edge(UP, buff=0.5)
        
        self.play(FadeInByLetter(title))
        self.wait(1)
        
        # === PART 2: CIRCUIT DIAGRAM SETUP ===
        
        # Create vertical circuit diagram battery symbol (moved to left wire)
        line1 = Line(start=np.array([-0.3, -0.3, 0]), end=np.array([0.3, -0.3, 0]), stroke_width=3, color=WHITE)  # Small line (negative)
        line2 = Line(start=np.array([-0.5, -0.1, 0]), end=np.array([0.5, -0.1, 0]), stroke_width=3, color=WHITE)   # Large line (positive)
        line3 = Line(start=np.array([-0.3, 0.1, 0]), end=np.array([0.3, 0.1, 0]), stroke_width=3, color=WHITE)     # Small line
        line4 = Line(start=np.array([-0.5, 0.3, 0]), end=np.array([0.5, 0.3, 0]), stroke_width=3, color=WHITE)     # Large line
        
        # Small connecting line between the two middle lines
        connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), stroke_width=2, color=WHITE)
        
        circuit_battery = VGroup(line1, line2, line3, line4, connecting_line)
        circuit_battery.move_to(np.array([-2.5, 0.5, 0]))  # On left wire
        
        # Create connecting wires for circuit diagram (smaller and more compact)
        wire_top_from_battery = Line(
            start=np.array([-2.5, 0.8, 0]),  # From top of battery
            end=np.array([-2.5, 2, 0]),     # Up from battery
            stroke_color=WHITE,
            stroke_width=4
        )
        
        wire_bottom_from_battery = Line(
            start=np.array([-2.5, 0.2, 0]),  # From bottom of battery
            end=np.array([-2.5, -1.5, 0]),    # Down from battery
            stroke_color=WHITE,
            stroke_width=4
        )
        
        wire_bottom_horizontal = Line(
            start=np.array([-2.5, -1.5, 0]),
            end=np.array([1.5, -1.5, 0]),   # Shorter horizontal wire
            stroke_color=WHITE,
            stroke_width=4
        )
        
        # Right vertical wire (complete initially)
        wire_right_vertical = Line(
            start=np.array([1.5, -1.5, 0]),
            end=np.array([1.5, 2, 0]),
            stroke_color=WHITE,
            stroke_width=4
        )
        
        wire_top_horizontal = Line(
            start=np.array([1.5, 2, 0]),
            end=np.array([-2.5, 2, 0]),
            stroke_color=WHITE,
            stroke_width=4
        )
        
        circuit_wires = VGroup(wire_top_from_battery, wire_bottom_from_battery, wire_bottom_horizontal, 
                              wire_right_vertical, wire_top_horizontal)
        
        # Add + and - signs to circuit diagram
        circuit_plus = TexText("+", font_size=16, color=RED)
        circuit_plus.next_to(line4, UP, buff=0.1).shift(0.15*RIGHT)
        
        circuit_minus = TexText(r"$-$", font_size=16, color=BLUE)
        circuit_minus.next_to(line1, DOWN, buff=0.1).shift(0.15*RIGHT)
        
        # Add Delta V symbol to the right of the battery
        delta_v = TexText(r"$\Delta V$", font_size=28, color=WHITE)
        delta_v.move_to(np.array([-1.5, 0.5, 0]))
        delta_v.set_color(TEAL)
        
        # Show circuit
        self.play(
            DrawBorderThenFill(circuit_battery),
            DrawBorderThenFill(circuit_wires),
            DrawBorderThenFill(circuit_plus),
            DrawBorderThenFill(circuit_minus),
            DrawBorderThenFill(delta_v)
        )
        self.wait(1)
        
        # === PART 2: MARK POINT AND CREATE ZOOM INSET ===
        
        # Mark a point on the left vertical wire
        measurement_point = np.array([-2.5, 1.4, 0])  # On vertical part of left wire
        point_marker = TexText(r"$\times$", font_size=24, color=YELLOW)
        point_marker.move_to(measurement_point)
        point_marker.set_z_index(15)
        
        self.play(FadeIn(point_marker))
        self.wait(0.5)
        
        # Create zoom box on left side (larger)
        zoom_box_center = np.array([-5, 0, 0])
        zoom_box = Rectangle(
            width=4, height=3,  # Larger dimensions
            stroke_color=YELLOW,
            stroke_width=3,
            fill_opacity=0
        )
        zoom_box.move_to(zoom_box_center)
        
        # Create diagonal lines that meet exactly at the X
        diagonal_line1 = Line(
            start=measurement_point,  # Exact position of X
            end=zoom_box.get_corner(DR),  # Bottom right of zoom box
            stroke_color=YELLOW,
            stroke_width=2
        )
        
        diagonal_line2 = Line(
            start=measurement_point,  # Exact position of X
            end=zoom_box.get_corner(UR),  # Top right of zoom box
            stroke_color=YELLOW,
            stroke_width=2
        )
        
        self.play(
            ShowCreation(diagonal_line1),
            ShowCreation(diagonal_line2),
            ShowCreation(zoom_box)
        )
        self.wait(0.5)
        
        # Add "Not to scale" text below the zoom overlay
        scale_text = TexText(r"Not to scale", font_size=28, color=WHITE)
        scale_text.next_to(zoom_box, DOWN, buff=0.2)
        
        self.play(FadeInByLetter(scale_text))
        self.wait(0.5)
        
        # === PART 3: ZOOMED-IN CONDUCTOR ANIMATION ===
        
        # Create conductor walls (no top/bottom)
        conductor_left = Line(
            start=zoom_box.get_corner(DL) + np.array([0.3, 0.4, 0]),
            end=zoom_box.get_corner(UL) + np.array([0.3, -0.4, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        conductor_right = Line(
            start=zoom_box.get_corner(DR) + np.array([-0.3, 0.4, 0]),
            end=zoom_box.get_corner(UR) + np.array([-0.3, -0.4, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        conductor_walls = VGroup(conductor_left, conductor_right)
        
        # Create nuclei functions
        def create_nucleus():
            nucleus_core = GlowDot(radius=0.12, color=RED_C, glow_factor=2.0)
            proton1 = GlowDot(radius=0.04, color=RED_C, glow_factor=1.5).shift(0.05*UP + 0.03*LEFT)
            proton2 = GlowDot(radius=0.04, color=RED_C, glow_factor=1.5).shift(0.05*DOWN + 0.03*RIGHT)
            neutron1 = GlowDot(radius=0.04, color=GREEN_C, glow_factor=1.5).shift(0.03*UP + 0.05*RIGHT)
            neutron2 = GlowDot(radius=0.04, color=GREEN_C, glow_factor=1.5).shift(0.05*DOWN + 0.03*LEFT)
            return Group(nucleus_core, proton1, proton2, neutron1, neutron2)
        
        # Create fixed nuclei in lattice
        nuclei_group = Group()
        nucleus_rows = 8
        nucleus_cols = 7
        nucleus_spacing_x = 0.6
        nucleus_spacing_y = 0.4
        
        for i in range(nucleus_rows):
            for j in range(nucleus_cols):
                nucleus = create_nucleus()
                x_pos = zoom_box_center[0] + (j - nucleus_cols/2 + 0.5) * nucleus_spacing_x
                y_pos = zoom_box_center[1] + (i - nucleus_rows/2 + 0.5) * nucleus_spacing_y
                nucleus.move_to(np.array([x_pos, y_pos, 0]))
                nucleus.set_z_index(12)
                nuclei_group.add(nucleus)
        
        # Create drifting electrons in zoom box
        zoom_electrons = []
        num_zoom_electrons = 32
        
        # Get conductor boundaries
        conductor_left_x = zoom_box.get_left()[0] + 0.1
        conductor_right_x = zoom_box.get_right()[0] - 0.1
        conductor_top_y = zoom_box.get_top()[1] - 0.1
        conductor_bottom_y = zoom_box.get_bottom()[1] + 0.1
        
        for i in range(num_zoom_electrons):
            electron = GlowDot(radius=0.08, color=BLUE_C, glow_factor=2.0)
            # Random initial positions
            x_pos = np.random.uniform(conductor_left_x, conductor_right_x)
            y_pos = np.random.uniform(conductor_bottom_y, conductor_top_y)
            electron.move_to(np.array([x_pos, y_pos, 0]))
            electron.set_z_index(15)
            zoom_electrons.append(electron)
        
        self.play(
            FadeIn(nuclei_group),
            *[FadeIn(electron) for electron in zoom_electrons]
        )
        
        # Set up electron drift with random walk
        drift_speed = -0.8  # Upward drift
        random_strength = 0.4
        
        def create_zoom_electron_updater(electron_mob):
            def electron_updater(mob, dt):
                current_pos = mob.get_center()
                
                # Drift component (bottom to top)
                drift_dy = drift_speed * dt
                
                # Random walk component
                random_dx = random_strength * dt * (np.random.random() - 0.5)
                random_dy = random_strength * dt * (np.random.random() - 0.5)
                
                # Total displacement
                new_x = current_pos[0] + random_dx
                new_y = current_pos[1] + drift_dy + random_dy
                
                # Wrap around vertically when electron exits top
                if new_y < conductor_bottom_y:
                    new_y = conductor_top_y + (new_y - conductor_bottom_y)
                
                # Keep within horizontal boundaries
                if new_x > conductor_right_x:
                    new_x = conductor_right_x - 0.05
                elif new_x < conductor_left_x:
                    new_x = conductor_left_x + 0.05
                
                mob.move_to(np.array([new_x, new_y, 0]))
            
            return electron_updater
        
        # Add updaters to zoom electrons
        for electron in zoom_electrons:
            electron.add_updater(create_zoom_electron_updater(electron))
        
        self.wait(6.5)
        
        # === PART 4: ADD GAP AND ELECTRICAL COMPONENTS TEXT ===
        
        # Create gap in the right vertical wire
        wire_right_vertical_bottom = Line(
            start=np.array([1.5, -1.5, 0]),
            end=np.array([1.5, -0.5, 0]),
            stroke_color=WHITE,
            stroke_width=4
        )
        
        wire_right_vertical_top = Line(
            start=np.array([1.5, 0.5, 0]),
            end=np.array([1.5, 2, 0]),
            stroke_color=WHITE,
            stroke_width=4
        )
        
        # Transform the complete wire into two parts with a gap
        self.play(
            Transform(wire_right_vertical, VGroup(wire_right_vertical_bottom, wire_right_vertical_top))
        )
        
        # Circuit components text with transparent box
        circuit_components_text = TexText("Electrical \\\\ components", font_size=20, color=BLACK)
        components_box = SurroundingRectangle(
            circuit_components_text,
            color=WHITE,
            fill_color=WHITE,
            fill_opacity=0.0,
            buff=0.2
        )
        components_group = VGroup(components_box, circuit_components_text)
        components_group.move_to(np.array([1.5, 0, 0]))  # In the gap on right wire
        
        self.play(FadeIn(components_group))
        self.wait(5)
        
        # === PART 5: ADD CURRENT ARROWS AND EQUATION ===
        
        # Add current arrows (opposite to electron motion)
        # Main circuit arrow (pointing clockwise, opposite to electron flow)
        main_current_arrow = Arrow(
            start=np.array([-1, 2.2, 0]),
            end=np.array([1, 2.2, 0]),
            stroke_width=3,
            color=RED_A
        ).set_color(RED_A)
        main_current_label = TexText("$I$", font_size=24, color=WHITE)
        main_current_label.set_color(RED_A)
        main_current_label.next_to(main_current_arrow, UP, buff=0.1)
        
        # Zoom current arrow (pointing downward, opposite to electron drift)
        zoom_current_arrow = Arrow(
            start=np.array([zoom_box_center[0] - 1.8, zoom_box_center[1] - 1, 0]),
            end=np.array([zoom_box_center[0] - 1.8, zoom_box_center[1] + 1, 0]),
            stroke_width=3,
            color=RED_A
        ).set_color(RED_A)
        zoom_current_label = TexText("$I$", font_size=24, color=WHITE)
        zoom_current_label.set_color(RED_A)
        zoom_current_label.next_to(zoom_current_arrow, RIGHT, buff=0.1)
        
        # Current equation (positioned on right side of screen)
        current_eq = TexText("Current $I = \\frac{\\Delta Q}{\\Delta t}$", font_size=32, color=WHITE)
        current_eq.move_to(np.array([4.5, 1, 0]))
        current_eq[0:8].set_color(RED_A)  # "Current"
        current_eq[9:11].set_color(GOLD)                     # "ΔQ"
        current_eq[12:14].set_color(PURPLE_A)                 # "Δt"
        
        self.play(
            DrawBorderThenFill(main_current_arrow),
            FadeIn(main_current_label),
            DrawBorderThenFill(zoom_current_arrow),
            FadeIn(zoom_current_label),
            FadeIn(current_eq)
        )
        self.wait(18)
        
        # === PART 6: ADD QUESTION TEXT ===
        
        question_text = TexText("But how large is the current, \\\\ and why?", font_size=36, color=WHITE)
        question_text.next_to(current_eq, DOWN, buff=0.5)
        question_text[16:23].set_color(RED_A)  # "current"
        
        self.play(FadeInByLetter(question_text))
        self.wait(12)
        
        # === PART 7: FINAL FADEOUT ===
        
        # Clean up all electron updaters
        for electron in zoom_electrons:
            electron.clear_updaters()
        
        # Fade out GlowDots separately (electrons and nuclei)
        glow_objects = []
        glow_objects.extend(zoom_electrons)
        for nucleus in nuclei_group:
            glow_objects.extend(nucleus)
        
        # Undraw/Fade other objects
        other_objects = [
            title, circuit_battery, circuit_wires, circuit_plus, circuit_minus, delta_v,
            point_marker, diagonal_line1, diagonal_line2, zoom_box, scale_text,
            components_group, current_eq, question_text
        ]
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 02 s.mp3')

        self.play(
            *[UnDrawBorderThenFadeFill(obj) if hasattr(obj, 'get_stroke_width') and obj.get_stroke_width() > 0 
              else UnDrawBorderThenFadeFill(obj) for obj in other_objects],
            UnDrawBorderThenFadeFill(main_current_arrow),
            UnDrawBorderThenFadeFill(zoom_current_arrow),
            UnDrawBorderThenFadeFill(main_current_label),
            UnDrawBorderThenFadeFill(zoom_current_label),
            *[FadeOut(glow_obj) for glow_obj in glow_objects],
            run_time=2
        )
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.wait(1)


class Ohm2(InteractiveScene):
    def construct(self):
        # === PART 1: FADE IN CONDUCTING WIRE WITH ELECTRONS AND NUCLEI ===
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_6_Ohm/audio/Lecture_6_Ohm_2.mp3')        

        # Create the wire - extended to fill screen
        wire_box = Rectangle(
            width=16, height=1.2,
            fill_color=ORANGE, fill_opacity=0.3,
            stroke_color=ORANGE, stroke_width=3
        )
        wire_box.move_to(ORIGIN + 1*UP)  # Shifted up
        wire_box.set_z_index(5)
        
        # Create nuclei function
        def create_nucleus():
            nucleus_core = GlowDot(radius=0.10, color=RED_C, glow_factor=2.0)
            proton1 = GlowDot(radius=0.035, color=RED_C, glow_factor=1.5).shift(0.04*UP + 0.025*LEFT)
            proton2 = GlowDot(radius=0.035, color=RED_C, glow_factor=1.5).shift(0.04*DOWN + 0.025*RIGHT)
            proton3 = GlowDot(radius=0.035, color=RED_C, glow_factor=1.5).shift(0.025*UP + 0.04*RIGHT)
            neutron1 = GlowDot(radius=0.035, color=GREEN_C, glow_factor=1.5).shift(0.04*UP + 0.025*RIGHT)
            neutron2 = GlowDot(radius=0.035, color=GREEN_C, glow_factor=1.5).shift(0.04*DOWN + 0.025*LEFT)
            neutron3 = GlowDot(radius=0.035, color=GREEN_C, glow_factor=1.5).shift(0.025*DOWN + 0.04*LEFT)
            return Group(nucleus_core, proton1, proton2, proton3, neutron1, neutron2, neutron3)
        
        # Create fixed nuclei in a lattice pattern
        nuclei_group = Group()
        nucleus_rows = 2
        nucleus_cols = 15  # Increased for wider wire
        nucleus_spacing_x = 1.0
        nucleus_spacing_y = 0.5
        
        for i in range(nucleus_rows):
            for j in range(nucleus_cols):
                nucleus = create_nucleus()
                x_pos = (j - nucleus_cols/2 + 0.5) * nucleus_spacing_x
                y_pos = (i - nucleus_rows/2 + 0.5) * nucleus_spacing_y + 1*UP[1]  # Shifted up
                nucleus.move_to(np.array([x_pos, y_pos, 0]))
                nucleus.set_z_index(10)
                nuclei_group.add(nucleus)
        
        # Create electrons
        electrons = []
        num_electrons = 30  # Increased for wider wire
        
        # Get wire boundaries
        wire_left = wire_box.get_left()[0] + 0.2
        wire_right = wire_box.get_right()[0] - 0.2
        wire_top = wire_box.get_top()[1] - 0.08
        wire_bottom = wire_box.get_bottom()[1] + 0.08
        
        for i in range(num_electrons):
            electron = GlowDot(radius=0.05, color=BLUE_C, glow_factor=2.0)
            # Random initial positions within the wire
            x_pos = np.random.uniform(wire_left, wire_right)
            y_pos = np.random.uniform(wire_bottom, wire_top)
            electron.move_to(np.array([x_pos, y_pos, 0]))
            electron.set_z_index(15)
            electrons.append(electron)
        
        # Fade in the conducting wire scene
        self.play(
            FadeIn(wire_box),
            FadeIn(nuclei_group),
            *[FadeIn(electron) for electron in electrons]
        )
        not_to_scale_label = TexText("Not to scale", color=WHITE, font_size=20).next_to(wire_top,UP,buff=0.1).shift(3.5*RIGHT)
        self.play(FadeInByLetter(not_to_scale_label))
        # Set up continuous electron drift
        drift_speed = 0.3
        random_strength = 0.4
        
        def create_electron_updater(electron_mob):
            def electron_updater(mob, dt):
                current_pos = mob.get_center()
                
                # Drift component (left to right)
                drift_dx = drift_speed * dt
                
                # Random walk component
                random_dx = random_strength * dt * (np.random.random() - 0.5)
                random_dy = random_strength * dt * (np.random.random() - 0.5)
                
                # Total displacement
                new_x = current_pos[0] + drift_dx + random_dx
                new_y = current_pos[1] + random_dy
                
                # Wrap around horizontally
                if new_x > wire_right:
                    new_x = wire_left + (new_x - wire_right)
                
                # Keep within vertical boundaries
                if new_y > wire_top:
                    new_y = wire_top - 0.03
                elif new_y < wire_bottom:
                    new_y = wire_bottom + 0.03
                
                mob.move_to(np.array([new_x, new_y, 0]))
            
            return electron_updater
        
        # Add updaters to all electrons
        for electron in electrons:
            electron.add_updater(create_electron_updater(electron))
        
        self.wait(5)
        
        # === PART 2: CURRENT ARROW AND FORMULA ===
        
        # Current arrow along the wire - normal sized, just above wire
        current_arrow = Arrow(
            start=np.array([1,0,0]) + 1.8*UP,
            end=np.array([-1,0,0]) + 1.8*UP,
            color=RED_A,
            stroke_width=2
        ).set_color(RED_A)
        current_arrow.set_z_index(20)
        
        # Current formula - color coded
        current_formula = Tex(r"I = \frac{\Delta Q}{\Delta t}", font_size=36, color=WHITE)
        current_formula.next_to(current_arrow, UP, buff=0.3)
        current_formula.set_z_index(20)
        # Color code the formula
        current_formula[0].set_color(RED_A)  # "I"
        current_formula[2:4].set_color(GOLD)                      # "ΔQ"
        current_formula[5:7].set_color(PURPLE_A)                   # "Δt"
        
        self.play(
            DrawBorderThenFill(current_arrow),
            FadeInByLetter(current_formula)
        )
        self.wait(6)
        
        # === PART 3: ELECTRON CHARGE NOTATION ===
        
        # Electron charge text - centered on screen
        charge_text = TexText("Charge of an electron: ", font_size=28, color=WHITE)
        charge_value = Tex("-e", font_size=32, color=BLUE_C)
        charge_group = VGroup(charge_text, charge_value)
        charge_group.arrange(RIGHT, buff=0.1)
        charge_group.move_to(wire_box.get_bottom() + 0.8*DOWN)
        charge_group.set_z_index(20)
        
        self.play(FadeIn(charge_group))
        self.wait(19)
        
        # === PART 4: DRIFT VELOCITY TEXT ===
        
        # First line of text - centered on screen
        drift_text1 = TexText("On average, electrons move at the same velocity,", 
                             font_size=28, color=WHITE)
        drift_text1.next_to(charge_group, DOWN, buff=1.2)
        drift_text1.set_z_index(20)
        
        # Drift velocity label - moved down further
        drift_velocity_label = Tex(r"v_d", font_size=32, color=YELLOW)
        drift_velocity_text = TexText(": drift velocity", font_size=28, color=WHITE)
        drift_velocity_group = VGroup(drift_velocity_label, drift_velocity_text)
        drift_velocity_group.arrange(RIGHT, buff=0.1)
        drift_velocity_group.next_to(drift_text1, DOWN, buff=0.1)
        drift_velocity_group.set_z_index(20)
        
        self.play(FadeInByLetter(drift_text1))
        self.wait(19)
        self.play(FadeInByLetter(drift_velocity_group))
        self.wait(4)
        
        # === PART 5: DIRECTION CLARIFICATION ===
        
        direction_text = TexText("We are only concerned with drift \\\\ in the direction of the wire", 
                               font_size=26, color=WHITE)
        direction_text.next_to(drift_velocity_group, DOWN, buff=0.3)
        direction_text.set_z_index(20)
        
        self.play(FadeInByLetter(direction_text))
        self.wait(8)
        self.play(FadeOutByLetter(direction_text))
        self.wait(1)
        
        # === PART 6: HIGHLIGHT ONE ELECTRON ===
        
        # Pick one electron to highlight
        highlighted_electron = electrons[10]  # Pick one from the middle
        
        # Create red circle around it
        highlight_circle = Circle(radius=0.12, color=RED, stroke_width=3)
        highlight_circle.set_z_index(25)
        
        # Add updater to follow the highlighted electron
        def circle_updater(mob, dt):
            mob.move_to(highlighted_electron.get_center())
        highlight_circle.add_updater(circle_updater)
        
        self.play(DrawBorderThenFill(highlight_circle))
        self.wait(1)
        
        # === PART 6.5: REORGANIZE BEFORE CYLINDER ===
        
        # Fade out "On average..." text
        self.play(FadeOutByLetter(drift_text1))
        
        # Move charge group to left of screen
        self.play(charge_group.animate.scale(0.8).to_edge(LEFT).shift(UP*0.5))
        
        # Move drift velocity group to just below charge group
        self.play(drift_velocity_group.animate.scale(0.8).next_to(charge_group, DOWN, buff=0.2))
        
        # === PART 7: PAUSE SYMBOL AND STOP MOTION ===
        
        # Pause symbol - shifted to the right and filled
        pause_symbol = VGroup(
            Rectangle(height=0.6, width=0.15, fill_color=WHITE, stroke_color=WHITE, fill_opacity=1.0),
            Rectangle(height=0.6, width=0.15, fill_color=WHITE, stroke_color=WHITE, fill_opacity=1.0)
        )
        pause_symbol.arrange(RIGHT, buff=0.1)
        pause_symbol.move_to(current_formula.get_center() + 5*LEFT)
        pause_symbol.set_z_index(25)
        
        self.play(FadeIn(pause_symbol))
        
        # Stop electron motion
        for electron in electrons:
            electron.clear_updaters()
        highlight_circle.clear_updaters()
        
        # self.wait(1)
        
        # === PART 8: 3D CYLINDER AROUND WIRE CHUNK ===
        
        # Create actual 3D hollow cylinder
        cylinder_start_x = highlighted_electron.get_center()[0]
        cylinder_width = 2.0
        cylinder_end_x = cylinder_start_x + cylinder_width
        
        # Create transparent 3D cylinder with visible outline
        cylinder = Cylinder(
            height=cylinder_width,
            radius=0.6,
            axis=RIGHT,
            color=GREEN,
            resolution=(50, 20)
        )
        # Make it transparent by setting opacity to very low
        cylinder.set_opacity(0.5)
        cylinder_center_x = (cylinder_start_x + cylinder_end_x) / 2
        cylinder.move_to([cylinder_center_x, wire_box.get_center()[1], 0])
        cylinder.set_z_index(30)
        
        self.play(FadeIn(cylinder))
        # self.wait(0.5)
        
        # === PART 9: DELTA L MEASUREMENT ===
        
        # Measure line below cylinder
        measure_line = Line(
            start=[cylinder_start_x, wire_box.get_bottom()[1] - 0.4, 0],
            end=[cylinder_end_x, wire_box.get_bottom()[1] - 0.4, 0],
            color=WHITE,
            stroke_width=2
        )
        
        # Measure line end marks
        left_mark = Line(
            start=[cylinder_start_x, wire_box.get_bottom()[1] - 0.35, 0],
            end=[cylinder_start_x, wire_box.get_bottom()[1] - 0.45, 0],
            color=WHITE,
            stroke_width=2
        )
        right_mark = Line(
            start=[cylinder_end_x, wire_box.get_bottom()[1] - 0.35, 0],
            end=[cylinder_end_x, wire_box.get_bottom()[1] - 0.45, 0],
            color=WHITE,
            stroke_width=2
        )
        
        measure_group = VGroup(measure_line, left_mark, right_mark)
        measure_group.set_z_index(25)
        
        # Delta L label
        delta_L_label = Tex(r"\Delta L", font_size=28, color=WHITE)
        delta_L_label.next_to(measure_line, DOWN, buff=0.2)
        delta_L_label.set_z_index(25)
        
        self.play(
            DrawBorderThenFill(measure_group),
            FadeIn(delta_L_label)
        )
        # self.wait(0.5)
        
        # === PART 10: CYLINDER ROTATION AND CROSS-SECTIONAL AREA ===
        
        # Shift cylinder down and rotate (with measure line and label)
        self.play(
            cylinder.animate.shift(0.8*DOWN).rotate(PI/4, axis=UP),
            measure_group.animate.shift(0.8*DOWN).rotate(PI/4, axis=UP),
            delta_L_label.animate.shift(0.8*DOWN).rotate(PI/4, axis=UP)
        )
        
        # Highlight circular face as oval aligned with cylinder end (yellow translucent)
        circular_face = Ellipse(
            width=1.1,
            height=1.3,
            color=YELLOW,
            stroke_width=0,
            fill_color=YELLOW,
            fill_opacity=0.5
        ).set_color(YELLOW)
        # Position and rotate to align with cylinder end
        circular_face.move_to(cylinder.get_left() + 0.4*RIGHT)
        circular_face.rotate(PI/4, axis=UP)
        circular_face.set_z_index(35)
        
        # Cross-sectional area label
        area_label = TexText("Cross-sectional area ", color=WHITE, font_size=26)
        area_A = Tex("A", color=GREEN, font_size=32)
        area_group = VGroup(area_label, area_A)
        area_group.arrange(RIGHT, buff=0.1)
        area_group.next_to(circular_face, LEFT, buff=0.3)
        area_group.set_z_index(35)
        
        self.play(
            DrawBorderThenFill(circular_face),
            FadeIn(area_group)
        )
        self.wait(1)
        
        # Un-highlight circular face
        self.play(FadeOut(circular_face))
        self.wait(0.5)
        
        # === PART 11: VOLUME FORMULA ===
        
        # Highlight whole cylinder with opaque highlight
        cylinder_highlight = cylinder.copy()
        cylinder_highlight.set_color(YELLOW).set_opacity(0.8)
        # cylinder_highlight.set_stroke(color=YELLOW, width=6)
        cylinder_highlight.set_z_index(32)
        self.play(cylinder.animate.set_color(YELLOW))
        # self.play(FadeIn(cylinder_highlight))
        
        # Volume text
        volume_text = TexText("Volume ", font_size=28, color=WHITE)
        delta_V = Tex(r"\Delta V_{\text{wire}}", font_size=32, color=YELLOW)
        volume_group1 = VGroup(volume_text, delta_V)
        volume_group1.arrange(RIGHT, buff=0.1)
        volume_group1.next_to(delta_L_label, DOWN, buff=0.4)
        volume_group1.set_z_index(25)
        
        self.play(FadeIn(volume_group1),run_time=0.5)
        
        # Add equals sign and formula
        equals_sign = Tex("=", font_size=32, color=WHITE)
        A_term = Tex("A", font_size=32, color=GREEN)
        times_sign = Tex(r"\times", font_size=28, color=WHITE)
        delta_L_term = Tex(r"\Delta L", font_size=32, color=WHITE)
        
        volume_formula = VGroup(equals_sign, A_term, times_sign, delta_L_term)
        volume_formula.arrange(RIGHT, buff=0.1)
        volume_formula.next_to(volume_group1, RIGHT, buff=0.1)
        volume_formula.set_z_index(25)
        
        self.play(FadeIn(volume_formula),run_time=0.5)
        # self.wait(1.5)
        
        # Fade out the opaque highlight
        self.play(cylinder.animate.set_color(GREEN),run_time=0.5)
        # self.play(FadeOut(cylinder_highlight))
        # self.wait(0.5)
        
        # === PART 12: SHRINK AND MOVE FORMULAS TO LEFT ===
        
        # Shrink volume formula and move to below drift velocity definition
        volume_complete = VGroup(volume_group1, volume_formula)
        self.play(
            volume_complete.animate.scale(0.8).next_to(drift_velocity_group, DOWN, buff=0.2),run_time=0.5
        )
        Area_text = Tex("A", color=GREEN, font_size=32).move_to(area_A.get_center())
        self.play(ReplacementTransform(area_group,Area_text),run_time=0.5)
        # Return cylinder to original position (with measure line and label)
        self.play(
            cylinder.animate.shift(0.8*UP).rotate(-PI/4, axis=UP),
            Area_text.animate.shift(0.8*UP),
            measure_group.animate.shift(0.8*UP).rotate(-PI/4, axis=UP),
            delta_L_label.animate.shift(0.8*UP).rotate(-PI/4, axis=UP)
        )

        
        # Create the graph
        graph_axes = Axes(
            x_range=[0, 8, 1],
            y_range=[0, 4, 1],
            height=3,
            width=4,
            axis_config={"color": WHITE}
        )
        graph_axes.to_corner(DR)
        
        # Add axis labels
        x_label = Tex("t", font_size=24)
        x_label.next_to(graph_axes.get_x_axis(), DOWN).shift(1.8*RIGHT)
        y_label = Tex("L", font_size=24)
        y_label.next_to(graph_axes.get_y_axis(), LEFT).shift(1.3*UP)
        
        # Draw the graph
        self.play(
            DrawBorderThenFill(graph_axes),
            FadeIn(x_label),
            FadeIn(y_label)
        )
        
        # self.wait(0.5)
        
        # === PART 13: RESUME MOTION WITH GRAPH PLOTTING ===
        
        # Transform pause to play symbol (filled)
        play_symbol = Polygon(
            [0, 0.3, 0], [0.5, 0, 0], [0, -0.3, 0],
            fill_color=WHITE,
            stroke_color=WHITE,
            fill_opacity=1.0
        )
        play_symbol.move_to(pause_symbol.get_center())
        play_symbol.set_z_index(25)
        
        # Start time tracking

        start_time = self.time
        initial_electron_x = highlighted_electron.get_center()[0]
        
        # Create graph line that will be drawn progressively
        graph_line_points = []
        graph_line = VMobject()
        graph_line.set_stroke(YELLOW, width=3)
        graph_line.set_z_index(30)
        
        def update_graph(mob, dt):
            current_time = self.time - start_time
            current_electron_x = highlighted_electron.get_center()[0]
            relative_position = (current_electron_x - initial_electron_x) / cylinder_width * 4  # Scale to graph
            
            # Only start measuring AFTER motion has resumed (small delay to ensure motion started)
            if current_time > 1 and len(graph_line_points) < 250:  # Limit points
                graph_point = graph_axes.coords_to_point(current_time - 1, relative_position)
                graph_line_points.append(graph_point)
                
                if len(graph_line_points) >= 2:
                    mob.set_points_as_corners(graph_line_points)
        
        graph_line.add_updater(update_graph)
        self.add(graph_line)
        self.play(Transform(pause_symbol, play_symbol),run_time=0.5)

        
        # Resume electron motion
        for electron in electrons:
            electron.add_updater(create_electron_updater(electron))
        
        # Resume highlight circle following
        def circle_updater_resumed(mob, dt):
            mob.move_to(highlighted_electron.get_center())
        highlight_circle.add_updater(circle_updater_resumed)
        
        # Wait until highlighted electron reaches cylinder end
        while highlighted_electron.get_center()[0] < cylinder_end_x - 0.01:
            self.wait(0.1)
            if self.time - start_time > 8:  # Safety timeout
                break
        
        # === PART 14: PAUSE AGAIN AND ADD GRADIENT TRIANGLE ===
        
        # Stop motion again
        for electron in electrons:
            electron.clear_updaters()
        highlight_circle.clear_updaters()
        graph_line.clear_updaters()
        
        # Transform play back to pause (filled)
        pause_symbol_filled = VGroup(
            Rectangle(height=0.6, width=0.15, fill_color=WHITE, stroke_color=WHITE, fill_opacity=1.0),
            Rectangle(height=0.6, width=0.15, fill_color=WHITE, stroke_color=WHITE, fill_opacity=1.0)
        )
        pause_symbol_filled.arrange(RIGHT, buff=0.1)
        pause_symbol_filled.move_to(pause_symbol.get_center())
        pause_symbol_filled.set_z_index(25)
        
        self.play(Transform(pause_symbol, pause_symbol_filled),run_time=0.5)
        
        # Create gradient triangle on the graph (larger)
        if len(graph_line_points) >= 2:
            # Get start and end points of the line (larger span)
            start_point = graph_line_points[0]#len(graph_line_points)//6]
            end_point = graph_line_points[len(graph_line_points)-1]#5*len(graph_line_points)//6]
            
            # Create triangle vertices
            triangle_start = start_point
            triangle_corner = np.array([end_point[0], start_point[1], 0])
            triangle_end = end_point
            
            gradient_triangle = Polygon(
                triangle_start, triangle_corner, triangle_end,
                stroke_color=BLUE,
                fill_color=BLUE,
                fill_opacity=0.3,
                stroke_width=3
            )
            
            # Labels for triangle sides
            delta_t_label = Tex(r"\Delta t", font_size=20, color=BLUE).set_color(PURPLE_A)
            delta_t_label.next_to(
                Line(triangle_start, triangle_corner).get_center(),
                DOWN, buff=0.1
            )
            
            delta_L_graph_label = Tex(r"\Delta L", font_size=20, color=BLUE)
            delta_L_graph_label.next_to(
                Line(triangle_corner, triangle_end).get_center(),
                RIGHT, buff=0.1
            )
            
            self.play(
                DrawBorderThenFill(gradient_triangle),
                FadeIn(delta_t_label),
                FadeIn(delta_L_graph_label)
            )
        
        # Add velocity formula near the graph
        velocity_formula1 = Tex(r"v_d = \frac{\Delta L}{\Delta t}", font_size=28, color=YELLOW)
        velocity_formula1[6:8].set_color(PURPLE_A)
        velocity_formula1.next_to(graph_axes, UP, buff=0.2).shift(1.2*DOWN+0.8*LEFT)
        velocity_formula1.set_z_index(25)
        
        self.play(FadeIn(velocity_formula1))
        self.wait(1.5)
        
        # === PART 15: VECTOR NOTATION ===
        
        # Transform to vector notation
        velocity_formula2 = Tex(r"v_d = \frac{\Delta L}{\Delta t} \hat{L}", font_size=28, color=YELLOW)
        velocity_formula2[6:8].set_color(PURPLE_A)
        velocity_formula2.next_to(graph_axes, UP, buff=0.2).shift(1.2*DOWN+0.8*LEFT)
        velocity_formula2.set_z_index(25)
        
        self.play(ReplacementTransform(velocity_formula1, velocity_formula2))
        self.wait(1.5)
        
        # === PART 16: DIRECTION TEXT ===
        
        direction_final = TexText("Electrons drift from negative battery \\\\ terminal to positive terminal", 
                                font_size=28, color=WHITE)
        direction_final.shift(2*DOWN)
        direction_final.set_z_index(25)
        
        self.play(FadeInByLetter(direction_final))
        self.wait(3)

        velocity_formula3 = Tex(r"v_d = \frac{\Delta L}{\Delta t}", font_size=28, color=YELLOW)
        velocity_formula3.next_to(graph_axes, UP, buff=0.2).shift(1.2*DOWN+0.8*LEFT)
        velocity_formula3.set_z_index(25)
        velocity_formula3[6:8].set_color(PURPLE_A)
        self.play(ReplacementTransform(velocity_formula2, velocity_formula3))

        self.play(FadeOutByLetter(direction_final), FadeOut(highlight_circle))
        
        # === PART 17: CHARGE DENSITY DERIVATION ===
        
        # Write ΔQ = ? below the wire in center of screen
        delta_q_question = Tex(r"\underline{\Delta Q = ?}", font_size=32, color=WHITE)
        delta_q_question.move_to(wire_box.get_center() + 2*DOWN)
        delta_q_question[0:2].set_color(GOLD)
        delta_q_question.set_z_index(25)
        
        self.play(FadeInByLetter(delta_q_question))
        self.wait(10)
        
        # Write number density equation below that
        number_density_text = TexText("Number density of electrons ", font_size=28, color=WHITE)
        n_symbol = Tex("n = ", font_size=32, color=WHITE)
        number_density_group = VGroup(number_density_text, n_symbol)
        number_density_group.arrange(RIGHT, buff=0.1)
        number_density_group.next_to(delta_q_question, DOWN, buff=0.4).shift(0.5*LEFT)
        number_density_group.set_z_index(25)
        #7s ahead in reality
        self.play(FadeIn(number_density_group))
        self.wait(9)
        
        # Highlight all electrons when showing N symbol
        electron_highlights = []
        for electron in electrons:
            highlight = Circle(radius=0.08, color=BLUE_C, stroke_width=2)
            highlight.move_to(electron.get_center())
            highlight.set_z_index(20)
            electron_highlights.append(highlight)
        
        # Create N symbol positioned next to n =
        N_symbol = Tex("N", font_size=32, color=BLUE_C)
        N_symbol.next_to(n_symbol, RIGHT, buff=0.1)
        N_symbol.set_z_index(25)
        
        # Highlight electrons and show N symbol
        self.play(
            *[ShowCreation(highlight) for highlight in electron_highlights],
            FadeIn(N_symbol)
        )
        self.wait(1)
        
        # Remove electron highlights
        self.play(*[FadeOut(highlight) for highlight in electron_highlights])
        
        # Highlight entire wire when showing /V
        wire_highlight = wire_box.copy()
        wire_highlight.set_fill(color=RED, opacity=0.3)
        wire_highlight.set_stroke(color=RED, width=4)
        wire_highlight.set_z_index(20)
        
        # Create /V symbol
        over_V = TexText(r"/ $V_{\text{wire}}$", font_size=32, color=GREEN)
        over_V.next_to(N_symbol, RIGHT, buff=0.1)
        over_V.set_z_index(25)
        
        # Highlight wire and show /V symbol
        self.play(
            FadeIn(wire_highlight),
            FadeIn(over_V)
        )
        self.wait(1)
        
        # Remove wire highlight
        self.play(FadeOut(wire_highlight))
        
        # Transform all parts into unified equation
        unified_equation = Tex(r"n = \frac{N}{V_{\text{wire}}}", font_size=32, color=WHITE)
        unified_equation.move_to(number_density_group.get_center())
        unified_equation.set_z_index(25)
        # Color code: n in white, N in blue, V in green
        # unified_equation[0].set_color(WHITE)  # n
        # unified_equation[2].set_color(BLUE_C)  # N
        # unified_equation[4].set_color(GREEN)  # V
        
        # Create new number density text
        new_density_text = TexText(r"Number density of electrons $n = \frac{N}{V_{\text{wire}}}$", font_size=28, color=WHITE).next_to(delta_q_question, DOWN, buff=0.4).shift(0.3*LEFT)
        # new_density_text.next_to(unified_equation, LEFT, buff=0.3)
        new_density_text.set_z_index(25)
        
        self.play(
            ReplacementTransform(number_density_group, new_density_text),
            FadeOut(N_symbol),
            FadeOut(over_V)
        )
        
        # Write caption below
        caption_text = TexText(r"(Number of electrons $N$ in volume $V_{\text{wire}}$)", font_size=24, color=GREY_B)
        caption_text.next_to(unified_equation, DOWN, buff=0.3)
        caption_text.set_z_index(25)
        
        self.play(FadeIn(caption_text))
        self.wait(2)
        
        # Fade out caption, keep equation
        self.play(FadeOut(caption_text))
        self.wait(5)
        # Write number of electrons in δV equation
        electrons_in_delta_v = Tex(r"\Rightarrow \text{Number of electrons in } \Delta V_{\text{wire}}: n \times \Delta V_{\text{wire}}", font_size=28, color=WHITE)
        electrons_in_delta_v.next_to(unified_equation, DOWN, buff=0.5)
        electrons_in_delta_v.set_z_index(25)
        
        self.play(FadeIn(electrons_in_delta_v))
        self.wait(9)
        
        # Transform to include A and ΔL
        electrons_in_delta_V = Tex(r"\text{Number of electrons in } \Delta V_{\text{wire}}: n \times A \times \Delta L", font_size=28, color=WHITE)
        electrons_in_delta_V.move_to(electrons_in_delta_v.get_center())
        electrons_in_delta_V.set_z_index(25)
        # Color code A as green
        # electrons_in_delta_V[-3].set_color(GREEN)  # A
        
        self.play(Transform(electrons_in_delta_v, electrons_in_delta_V))
        self.wait(4)
        
        # Briefly highlight charge of electron text
        charge_highlight = SurroundingRectangle(charge_group, color=YELLOW, buff=0.1)
        self.play(ShowCreation(charge_highlight))
        self.wait(2)
        self.play(FadeOut(charge_highlight))
        self.wait(3)
        # Write final charge equation
        final_charge_eq = Tex(r"\Delta Q = -e \, n \, A \, \Delta L", font_size=32, color=WHITE)
        final_charge_eq.next_to(electrons_in_delta_v, DOWN, buff=0.5)
        final_charge_eq.set_z_index(25)
        # Color code: -e in blue, n in white, A in green, ΔL in white
        final_charge_eq[0:2].set_color(GOLD)  # -e
        # final_charge_eq[4].set_color(WHITE)     # n
        # final_charge_eq[5].set_color(GREEN)     # A
        
        self.play(FadeInByLetter(final_charge_eq))
        self.wait(4)
        
        # === PART 18: CURRENT EQUATION DERIVATION ===
        
        # Fade out center equations except final charge equation
        self.play(
            FadeOut(delta_q_question),
            FadeOut(new_density_text),
            FadeOut(electrons_in_delta_v)
        )
        
        # Move current formula down below charge equation
        self.play(final_charge_eq.animate.shift(2.5*UP))
        current_formula_moved = current_formula.copy()
        current_formula_moved.next_to(final_charge_eq, DOWN, buff=0.5)
        self.wait(1)
        self.play(
            Transform(current_formula, current_formula_moved)
        )
        self.wait(2)
        # Move velocity formula below current formula
        velocity_formula_moved = velocity_formula3.copy()
        velocity_formula_moved.next_to(current_formula, DOWN, buff=0.4)
        
        self.play(
            Transform(velocity_formula3, velocity_formula_moved)
        )
        self.wait(3)
        
        # Transform velocity formula to show Δt = ΔL/v_d
        delta_t_formula = Tex(r"\Delta t = \frac{\Delta L}{v_d}", font_size=28, color=YELLOW)
        delta_t_formula.move_to(velocity_formula3.get_center())
        delta_t_formula.set_z_index(25)
        delta_t_formula[0:2].set_color(PURPLE_A)
        
        self.play(Transform(velocity_formula3, delta_t_formula))
        self.wait(2)
        
        # Write substitution formula
        substitution_formula = Tex(r"= \frac{-e \, n \, A \, \Delta L}{\frac{\Delta L}{v_d}}", font_size=32, color=WHITE)
        substitution_formula.next_to(current_formula_moved, RIGHT, buff=0.1).shift(0.05*DOWN)
        substitution_formula.set_z_index(25)
        # Color code similar to previous
        # substitution_formula[2:4].set_color(BLUE_C)  # -e
        # substitution_formula[4].set_color(WHITE)     # n
        # substitution_formula[5].set_color(GREEN)     # A
        # substitution_formula[11].set_color(YELLOW)   # v_d
        
        self.play(FadeInByLetter(substitution_formula))
        self.wait(2)
        
        # Transform to final microscopic formula
        microscopic_formula = Tex(r"= -n e v_d A", font_size=32, color=WHITE)
        microscopic_formula.move_to(substitution_formula.get_center())
        microscopic_formula.set_z_index(25)
        # Color code: n in white, e in blue, v_d in yellow, A in green
        # microscopic_formula[2].set_color(WHITE)     # n
        # microscopic_formula[3].set_color(BLUE_C)    # e
        # microscopic_formula[4].set_color(YELLOW)    # v_d
        # microscopic_formula[5].set_color(GREEN)     # A
        
        self.play(Transform(substitution_formula, microscopic_formula))
        self.wait(13)
        
        # === PART 19: MICROSCOPIC VS MACROSCOPIC FORMULAS ===
        
        # Fade out intermediate equations
        self.play(
            FadeOut(final_charge_eq),
            FadeOut(current_formula),
            FadeOut(velocity_formula3)
        )
        
        # Move microscopic formula up and add macroscopic formula below
        microscopic_final = Tex(r"I = -n e v_d A", font_size=32, color=WHITE)
        microscopic_final.move_to(ORIGIN + 1*DOWN)
        microscopic_final[0].set_color(RED_A)
        
        macroscopic_final = Tex(r"I = \frac{\Delta Q}{\Delta t}", font_size=32, color=WHITE)
        macroscopic_final.move_to(ORIGIN + 2.5*DOWN)
        macroscopic_final.set_z_index(25)
        # Color code similar to original
        macroscopic_final[0].set_color(RED_A)  # "I"
        macroscopic_final[2:4].set_color(GOLD)                     # "ΔQ"
        macroscopic_final[5:7].set_color(PURPLE_A)                 # "Δt"
        
        self.play(
            Transform(substitution_formula, microscopic_final),
            FadeIn(macroscopic_final)
        )
        
        # Add headings
        microscopic_heading = TexText("Microscopic formula:", font_size=24, color=GREY_B)
        microscopic_heading.next_to(microscopic_final, UP, buff=0.2)
        microscopic_heading.set_z_index(25)
        
        macroscopic_heading = TexText("Macroscopic formula:", font_size=24, color=GREY_B)
        macroscopic_heading.next_to(macroscopic_final, UP, buff=0.2)
        macroscopic_heading.set_z_index(25)
        
        self.play(
            FadeIn(microscopic_heading),
            FadeIn(macroscopic_heading)
        )
        self.wait(22)
        
        # Highlight components of microscopic formula
        # n_highlight = SurroundingRectangle(microscopic_final[3], color=YELLOW, buff=0.05)
        # self.play(ShowCreation(n_highlight))
        # self.wait(6)
        # self.play(FadeOut(n_highlight))


        minus_highlight = SurroundingRectangle(microscopic_final[2], color=YELLOW, buff=0.05)
        self.play(ShowCreation(minus_highlight))
        self.wait(6)
        self.play(FadeOut(minus_highlight))
        self.wait(11)
        # Write current direction explanation
        current_direction_text = TexText("Current always points from the positive battery \\\\ terminal to the negative terminal", 
                                       font_size=26, color=WHITE)
        current_direction_text.move_to(ORIGIN + 3.5*DOWN)
        current_direction_text.set_z_index(25)
        current_direction_text[0:7].set_color(RED_A)
        
        self.play(FadeInByLetter(current_direction_text))
        self.wait(15)

        # Fade out headings and macroscopic formula
        self.play(
            FadeOutByLetter(microscopic_heading),
            FadeOutByLetter(macroscopic_heading),
            FadeOutByLetter(macroscopic_final),
            FadeOutByLetter(current_direction_text)
        )


        # Move microscopic formula below wire
        final_formula_position = wire_box.get_center() + 1.2*DOWN
        self.play(
            substitution_formula.animate.shift(0.3*UP)
        )

        # vd_highlight = SurroundingRectangle(microscopic_final[5:7], color=YELLOW, buff=0.05)
        # self.play(ShowCreation(vd_highlight))
        # self.wait(0.5)
        # self.play(FadeOut(vd_highlight))
        

        
        # === PART 20: FINAL PRACTICAL SECTION ===
        


        
        # Write known quantities
        known_text = TexText(r"Known: $e$", font_size=28, color=WHITE).next_to(substitution_formula, DOWN, buff=0.4)
        e_text = Tex("e", font_size=28, color=BLUE_C)
        known_group = VGroup(known_text, e_text)
        known_group.arrange(RIGHT, buff=0.1)
        known_group.next_to(substitution_formula, DOWN, buff=0.4)
        known_group.set_z_index(25)
        

        # Write measurable quantities
        measurable_text = TexText("Measurable through other means: $I$, $n$, $A$", font_size=28, color=WHITE).next_to(known_group, DOWN, buff=0.3)
        measurable_text[28].set_color(RED_A)
        # I_text = Tex("I", font_size=28, color=RED_A)
        # comma1 = Tex(",", font_size=28, color=WHITE)
        # A_text = Tex("A", font_size=28, color=GREEN)
        # comma2 = Tex(",", font_size=28, color=WHITE)
        # n_text = Tex("n", font_size=28, color=WHITE)
        
        # measurable_group = VGroup(measurable_text, I_text, comma1, A_text, comma2, n_text)
        # measurable_group.arrange(RIGHT, buff=0.1)
        # measurable_group.next_to(known_group, DOWN, buff=0.3)
        # measurable_group.set_z_index(25)
        
        self.play(FadeInByLetter(measurable_text))
        self.wait(6)
        self.play(FadeInByLetter(known_text))
        self.wait(15)
        # Write conclusion
        arrow_symbol = Tex(r"\Rightarrow v_d \text{ can be calculated}", font_size=32, color=WHITE).next_to(measurable_text, DOWN, buff=0.4)
        # conclusion_text = Tex(r"v_d \text{ can be calculated}", font_size=28, color=YELLOW)
        # conclusion_group = VGroup(arrow_symbol, conclusion_text)
        # conclusion_group.arrange(RIGHT, buff=0.3)
        # conclusion_group.next_to(measurable_group, DOWN, buff=0.4)
        # conclusion_group.set_z_index(25)
        
        self.play(FadeInByLetter(arrow_symbol))
        self.wait(7)
        vd_I_text = TexText(r"Note: $v_d$ depends on $A$, so can vary throughout \\ circuit even if $I$ remains fixed", font_size=22, color=WHITE).next_to(arrow_symbol, DOWN, buff=0.3)
        vd_I_text[50].set_color(RED_A)
        
        self.play(FadeInByLetter(vd_I_text))
        # === PART 21: FINAL CLEANUP ===
        
        # Collect all objects except electrons for cleanup
        cleanup_objects = [
            wire_box, nuclei_group, current_arrow, pause_symbol,
            cylinder, measure_group, delta_L_label, charge_group, drift_velocity_group,
            volume_complete, Area_text, graph_axes, x_label, y_label, graph_line,
            substitution_formula, known_text, measurable_text, arrow_symbol, not_to_scale_label, vd_I_text
        ]
        
        # Add any remaining triangles or gradient elements if they exist
        try:
            if 'gradient_triangle' in locals():
                cleanup_objects.append(gradient_triangle)
            if 'delta_t_label' in locals():
                cleanup_objects.append(delta_t_label)
            if 'delta_L_graph_label' in locals():
                cleanup_objects.append(delta_L_graph_label)
        except:
            pass
        
        # Undraw/fade everything except electrons
        undraw_animations = []
        for obj in cleanup_objects:
            try:
                if hasattr(obj, 'get_stroke_width') and obj.get_stroke_width() > 0:
                    undraw_animations.append(UnDrawBorderThenFadeFill(obj))
                else:
                    undraw_animations.append(UnDrawBorderThenFadeFill(obj))
            except:
                undraw_animations.append(FadeOut(obj))
        
        # Fade out electrons separately
        electron_fadeout = [FadeOut(electron) for electron in electrons]
        self.wait(12)
        # Execute cleanup
        self.play(*undraw_animations, *electron_fadeout,run_time=1.5)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.wait(1)
        
        # End of scene - everything cleaned up


class Ohm3(InteractiveScene):
    def construct(self):
        # === PART 1: TITLE ===
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_6_Ohm/audio/Lecture_6_Ohm_3.mp3')        

        # Create title
        title = TexText("What determines $I$?", font_size=42).set_color_by_gradient(YELLOW,GREEN)
        title.to_edge(UP, buff=0.5)
        # title[15].set_color_by_gradient(RED_A, BLUE_A)  # "I"
        
        self.play(FadeInByLetter(title))
        self.wait(1)
        
        # === PART 2: RECREATE CIRCUIT DIAGRAM ===
        
        # Create vertical circuit diagram battery symbol (moved to left wire)
        line1 = Line(start=np.array([-0.3, -0.3, 0]), end=np.array([0.3, -0.3, 0]), stroke_width=3, color=WHITE)  # Small line (negative)
        line2 = Line(start=np.array([-0.5, -0.1, 0]), end=np.array([0.5, -0.1, 0]), stroke_width=3, color=WHITE)   # Large line (positive)
        line3 = Line(start=np.array([-0.3, 0.1, 0]), end=np.array([0.3, 0.1, 0]), stroke_width=3, color=WHITE)     # Small line
        line4 = Line(start=np.array([-0.5, 0.3, 0]), end=np.array([0.5, 0.3, 0]), stroke_width=3, color=WHITE)     # Large line
        
        # Small connecting line between the two middle lines
        connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), stroke_width=2, color=WHITE)
        
        circuit_battery = VGroup(line1, line2, line3, line4, connecting_line)
        circuit_battery.move_to(np.array([-1.5, 0.5, 0]))  # Moved closer to center
        
        # Create connecting wires for circuit diagram (smaller horizontal wires)
        wire_top_from_battery = Line(
            start=np.array([-1.5, 0.8, 0]),  # From top of battery
            end=np.array([-1.5, 1.5, 0]),     # Up from battery
            stroke_color=ORANGE,  # Copper color
            stroke_width=4
        )
        
        wire_bottom_from_battery = Line(
            start=np.array([-1.5, 0.2, 0]),  # From bottom of battery
            end=np.array([-1.5, -1, 0]),    # Down from battery
            stroke_color=ORANGE,  # Copper color
            stroke_width=4
        )
        
        wire_bottom_horizontal = Line(
            start=np.array([-1.5, -1, 0]),
            end=np.array([1, -1, 0]),   # Shorter horizontal wire
            stroke_color=ORANGE,  # Copper color
            stroke_width=4
        )
        
        # Right vertical wire (complete, no gap)
        wire_right_vertical = Line(
            start=np.array([1, -1, 0]),
            end=np.array([1, 1.5, 0]),
            stroke_color=ORANGE,  # Copper color
            stroke_width=4
        )
        
        wire_top_horizontal = Line(
            start=np.array([1, 1.5, 0]),
            end=np.array([-1.5, 1.5, 0]),
            stroke_color=ORANGE,  # Copper color
            stroke_width=4
        )
        
        circuit_wires = VGroup(wire_top_from_battery, wire_bottom_from_battery, wire_bottom_horizontal, 
                              wire_right_vertical, wire_top_horizontal)
        
        # Add + and - signs to circuit diagram
        circuit_plus = TexText("+", font_size=16, color=RED)
        circuit_plus.next_to(line4, UP, buff=0.1).shift(0.15*RIGHT)
        
        circuit_minus = TexText(r"$-$", font_size=16, color=BLUE)
        circuit_minus.next_to(line1, DOWN, buff=0.1).shift(0.15*RIGHT)
        
        # Add Delta V symbol to the right of the battery
        delta_v = TexText(r"$V$", font_size=28, color=WHITE)
        delta_v.move_to(np.array([-0.5, 0.5, 0]))
        delta_v.set_color(TEAL)
        delta_v2 = TexText(r"From here on, we'll just use $V$ to denote \\ voltage rather than $\Delta V$, to avoid confusion.", font_size=20, color=WHITE).move_to(np.array([-0.25,-1.5,0]))
        delta_v2[23].set_color(TEAL)
        delta_v2[23].set_color(TEAL)
        
        # Mark a point on the left vertical wire
        measurement_point = np.array([-1.5, 1.2, 0])  # On vertical part of left wire
        point_marker = TexText(r"$\times$", font_size=24, color=YELLOW)
        point_marker.move_to(measurement_point)
        point_marker.set_z_index(15)
        
        # Create zoom box on left side
        zoom_box_center = np.array([-4.5, 0, 0])
        zoom_box = Rectangle(
            width=4, height=4,  # Bigger dimensions
            stroke_color=YELLOW,
            stroke_width=3,
            fill_opacity=0
        )
        zoom_box.move_to(zoom_box_center)
        
        # Create diagonal lines that meet exactly at the X
        diagonal_line1 = Line(
            start=measurement_point,  # Exact position of X
            end=zoom_box.get_corner(DR),  # Bottom right of zoom box
            stroke_color=YELLOW,
            stroke_width=2
        )
        
        diagonal_line2 = Line(
            start=measurement_point,  # Exact position of X
            end=zoom_box.get_corner(UR),  # Top right of zoom box
            stroke_color=YELLOW,
            stroke_width=2
        )
        
        # Add "Not to scale" text below the zoom overlay
        scale_text = TexText(r"Not to scale", font_size=20, color=WHITE)
        scale_text.next_to(zoom_box, DOWN, buff=0.2)
        
        # Show circuit
        self.play(
            FadeIn(circuit_battery),
            FadeIn(circuit_wires),
            FadeIn(circuit_plus),
            FadeIn(circuit_minus),
            FadeIn(delta_v), FadeInByLetter(delta_v2)
        )
        self.wait(1)
        
        self.play(FadeIn(point_marker))
        self.wait(0.5)
        
        self.play(
            ShowCreation(diagonal_line1),
            ShowCreation(diagonal_line2),
            ShowCreation(zoom_box)
        )
        self.wait(0.5)
        
        self.play(FadeInByLetter(scale_text))
        self.wait(0.5)
        
        # === PART 2: CREATE ZOOMED-IN CONDUCTOR ===
        
        # Create nuclei functions (bigger for larger box)
        def create_nucleus():
            nucleus_core = GlowDot(radius=0.08, color=RED_C, glow_factor=1.5)
            proton1 = GlowDot(radius=0.03, color=RED_C, glow_factor=1.2).shift(0.04*UP + 0.02*LEFT)
            proton2 = GlowDot(radius=0.03, color=RED_C, glow_factor=1.2).shift(0.04*DOWN + 0.02*RIGHT)
            neutron1 = GlowDot(radius=0.03, color=GREEN_C, glow_factor=1.2).shift(0.02*UP + 0.04*RIGHT)
            neutron2 = GlowDot(radius=0.03, color=GREEN_C, glow_factor=1.2).shift(0.04*DOWN + 0.02*LEFT)
            return Group(nucleus_core, proton1, proton2, neutron1, neutron2)
        
        # Create fixed nuclei in lattice (more for bigger box)
        nuclei_group = Group()
        nucleus_rows = 9  # Increased for bigger box
        nucleus_cols = 7
        nucleus_spacing_x = 0.5
        nucleus_spacing_y = 0.4
        
        for i in range(nucleus_rows):
            for j in range(nucleus_cols):
                nucleus = create_nucleus()
                x_pos = zoom_box_center[0] + (j - nucleus_cols/2 + 0.5) * nucleus_spacing_x
                y_pos = zoom_box_center[1] + (i - nucleus_rows/2 + 0.5) * nucleus_spacing_y
                nucleus.move_to(np.array([x_pos, y_pos, 0]))
                nucleus.set_z_index(12)
                nuclei_group.add(nucleus)
        
        # Create drifting electrons in zoom box (more for bigger box)
        zoom_electrons = []
        num_zoom_electrons = 35  # Increased for bigger box
        
        # Get conductor boundaries (no walls, just the zoom box boundaries)
        conductor_left_x = zoom_box.get_left()[0] + 0.2
        conductor_right_x = zoom_box.get_right()[0] - 0.2
        conductor_top_y = zoom_box.get_top()[1] - 0.2
        conductor_bottom_y = zoom_box.get_bottom()[1] + 0.2
        
        for i in range(num_zoom_electrons):
            electron = GlowDot(radius=0.06, color=BLUE_C, glow_factor=1.8)
            # Random initial positions
            x_pos = np.random.uniform(conductor_left_x, conductor_right_x)
            y_pos = np.random.uniform(conductor_bottom_y, conductor_top_y)
            electron.move_to(np.array([x_pos, y_pos, 0]))
            electron.set_z_index(15)
            zoom_electrons.append(electron)
        
        # Show conductor and particles (no conductor walls)
        self.play(
            FadeIn(nuclei_group),
            *[FadeIn(electron) for electron in zoom_electrons]
        )
        
        # Add initial realistic thermal vibration from the start (room temperature 20°C)
        def create_realistic_vibrating_updater(nucleus, amplitude=0.003):
            original_pos = nucleus.get_center()
            # Each nucleus gets its own random frequencies and phases (set once)
            freq_x = 8 + 4 * np.random.random()  # Random frequency between 8-12 Hz
            freq_y = 8 + 4 * np.random.random()  # Random frequency between 8-12 Hz
            phase_x = 2 * PI * np.random.random()  # Random phase
            phase_y = 2 * PI * np.random.random()  # Random phase
            
            def vibrate(mob, dt):
                # Very subtle oscillation in x-y plane around original position
                current_time = self.time
                
                # Sinusoidal oscillation around original position
                vibration = amplitude * np.array([
                    np.sin(freq_x * current_time + phase_x),
                    np.sin(freq_y * current_time + phase_y),
                    0
                ])
                mob.move_to(original_pos + vibration)
            return vibrate
        
        # Add very subtle initial vibration to all nuclei (20°C baseline)
        for nucleus in nuclei_group:
            nucleus.add_updater(create_realistic_vibrating_updater(nucleus, amplitude=0.003))
        
        # Set up electron drift with random walk - start flowing constantly
        self.base_drift_speed = -0.5  # Upward drift (negative for upward)
        self.current_drift_multiplier = 1.0  # Start with constant motion
        random_strength = 0.2
        
        def create_zoom_electron_updater(electron_mob):
            def electron_updater(mob, dt):
                current_pos = mob.get_center()
                
                # Drift component (bottom to top) - controllable
                drift_dy = self.base_drift_speed * self.current_drift_multiplier * dt
                
                # Random walk component
                random_dx = random_strength * dt * (np.random.random() - 0.5)
                random_dy = random_strength * dt * (np.random.random() - 0.5)
                
                # Total displacement
                new_x = current_pos[0] + random_dx
                new_y = current_pos[1] + drift_dy + random_dy
                
                # Wrap around vertically when electron exits
                if new_y > conductor_top_y:
                    new_y = conductor_bottom_y + (new_y - conductor_top_y)
                elif new_y < conductor_bottom_y:
                    new_y = conductor_top_y + (new_y - conductor_bottom_y)
                
                # Keep within horizontal boundaries
                if new_x > conductor_right_x:
                    new_x = conductor_right_x - 0.05
                elif new_x < conductor_left_x:
                    new_x = conductor_left_x + 0.05
                
                mob.move_to(np.array([new_x, new_y, 0]))
            
            return electron_updater
        
        # Add updaters to zoom electrons
        for electron in zoom_electrons:
            electron.add_updater(create_zoom_electron_updater(electron))
        
        # Add main current arrow only (no zoom inset arrow)
        main_current_arrow = Arrow(
            start=np.array([-0.5, 2, 0]),
            end=np.array([0.5, 2, 0]),
            stroke_width=3,
            color=RED_A
        ).set_color(RED_A)
        main_current_label = TexText("$I$", font_size=24, color=WHITE)
        main_current_label.set_color(RED_A)
        main_current_label.next_to(main_current_arrow, UP, buff=0.1)
        
        self.play(
            DrawBorderThenFill(main_current_arrow),
            FadeIn(main_current_label), FadeOutByLetter(delta_v2)
        )
        self.wait(12)
        
        # === PART 3: HIGHLIGHT ALL ELECTRONS BRIEFLY ===
        
        # Create highlights for all electrons that follow them
        electron_highlights = []
        for electron in zoom_electrons:
            highlight = Circle(radius=0.08, color=YELLOW, stroke_width=2)
            highlight.move_to(electron.get_center())
            highlight.set_z_index(20)
            
            # Add updater to follow the electron
            def create_highlight_updater(electron_mob, highlight_mob):
                def follow_electron(mob, dt):
                    mob.move_to(electron_mob.get_center())
                return follow_electron
            
            highlight.add_updater(create_highlight_updater(electron, highlight))
            electron_highlights.append(highlight)
        
        self.play(*[ShowCreation(highlight) for highlight in electron_highlights])
        self.wait(4)
        
        # Clear updaters and fade out highlights
        for highlight in electron_highlights:
            highlight.clear_updaters()
        self.play(*[FadeOut(highlight) for highlight in electron_highlights])
        self.wait(2.5)
        
        # === PART 5: HIGHLIGHT ALL NUCLEI ===
        
        # Create highlights for all nuclei
        nuclei_highlights = []
        for nucleus in nuclei_group:
            highlight = Circle(radius=0.20, color=YELLOW, stroke_width=3)
            highlight.move_to(nucleus.get_center())
            highlight.set_z_index(11)  # Behind electrons but in front of nuclei
            nuclei_highlights.append(highlight)
        
        self.play(*[ShowCreation(highlight) for highlight in nuclei_highlights])
        self.wait(5)
        
        self.play(*[FadeOut(highlight) for highlight in nuclei_highlights])
        self.wait(7)
        
        # === PART 6: RIGHT SIDE TEXT SEQUENCE ===
        in_reality_text = TexText("(In reality it's way more \\\\ chaotic than this)", font_size=24, color=WHITE).next_to(zoom_box,DOWN,buff=0.6)
        self.play(FadeInByLetter(in_reality_text))
        # Fade out question text first
        # self.play(FadeOut(question_text))
        self.wait(5)
        self.play(FadeOutByLetter(in_reality_text))

        self.wait(2)
        # Create text elements
        copper_text = TexText("Copper: good conductor", font_size=32, color=WHITE)
        copper_text.move_to(np.array([4, 2, 0]))
        copper_text[0:6].set_color(ORANGE)  # "Copper"
        
        zinc_text = TexText("Zinc: weaker conductor", font_size=32, color=WHITE)
        zinc_text.next_to(copper_text, DOWN, buff=0.3)
        zinc_text[0:4].set_color(GREY)  # "Zinc"
        
        self.play(FadeInByLetter(copper_text))
        self.wait(4)
        
        # Change circuit to zinc color and slow electrons as zinc text fades in
        zinc_circuit_wires = circuit_wires.copy().set_stroke(GREY)
        original_multiplier = self.current_drift_multiplier
        
        self.play(
            FadeInByLetter(zinc_text),
            Transform(circuit_wires, zinc_circuit_wires)
        )
        
        # Slow down electrons by 3x
        self.current_drift_multiplier = original_multiplier / 3
        self.wait(6)
        
        # Velocity comparison
        velocity_comparison = TexText("Copper $v_d >$ Zinc $v_d$", font_size=32, color=WHITE)
        velocity_comparison.next_to(zinc_text, DOWN, buff=0.3)
        velocity_comparison[0:6].set_color(ORANGE)  # "Copper"
        # velocity_comparison[7:9].set_color(BLUE)    # "v_d"
        velocity_comparison[9:13].set_color(GREY)  # "Zinc"
        # velocity_comparison[17:19].set_color(BLUE)  # "v_d"
        
        self.play(FadeInByLetter(velocity_comparison))
        self.wait(1)
        
        # "For the same applied V"
        applied_v_text = TexText("for the same applied $V$", font_size=28, color=WHITE)
        applied_v_text.next_to(velocity_comparison, DOWN, buff=0.2)
        applied_v_text[17].set_color(TEAL)  # "V"
        
        self.play(FadeInByLetter(applied_v_text))
        self.wait(3)
        
        # Transition back to copper color and restore electron speed
        copper_circuit_wires = circuit_wires.copy().set_stroke(ORANGE)
        
        self.play(Transform(circuit_wires, copper_circuit_wires))
        # Restore original electron speed
        self.current_drift_multiplier = original_multiplier
        self.wait(0.5)
        
        # Electrical Resistance
        resistance_text = TexText("Electrical Resistance $R$", font_size=32, color=WHITE)
        resistance_text.next_to(applied_v_text, DOWN, buff=0.5)
        resistance_text[-1].set_color(PURPLE)  # "R"
        
        self.play(FadeInByLetter(resistance_text))
        self.wait(0.5)
        
        # Transform copper and zinc text
        copper_resistance = TexText("Copper: Low $R$", font_size=32, color=WHITE)
        copper_resistance.move_to(copper_text.get_center())
        copper_resistance[0:6].set_color(ORANGE)  # "Copper"
        copper_resistance[-1].set_color(PURPLE)   # "R"
        
        zinc_resistance = TexText("Zinc: Higher $R$", font_size=32, color=WHITE)
        zinc_resistance.move_to(zinc_text.get_center())
        zinc_resistance[0:4].set_color(GREY)     # "Zinc"
        zinc_resistance[-1].set_color(PURPLE)    # "R"
        
        self.play(
            Transform(copper_text, copper_resistance),
            Transform(zinc_text, zinc_resistance)
        )
        self.wait(1)
        
        # Fade out velocity comparison and shift up resistance text
        self.play(FadeOutByLetter(velocity_comparison), FadeOutByLetter(applied_v_text))
        self.play(resistance_text.animate.shift(UP*0.8))
        self.wait(3)
        
        # Ohm's Law
        ohms_law = TexText(r"Ohm's Law: $R = \frac{V}{I}$", font_size=32, color=WHITE)
        ohms_law.next_to(resistance_text, DOWN, buff=0.4)
        # ohms_law[0:9].set_color(GOLD)           # "Ohm's Law"
        # Color the equation parts correctly
        ohms_law[9].set_color(PURPLE)          # "R"
        ohms_law[11].set_color(TEAL)            # "V"
        ohms_law[13].set_color(RED_A)  # "I"
        
        self.play(FadeInByLetter(ohms_law))
        self.wait(9.5)
        
        # Georg Ohm credit
        georg_ohm = TexText("Georg Ohm (1827)", font_size=24, color=GREY)
        georg_ohm.next_to(ohms_law, DOWN, buff=0.3)
        
        self.play(FadeInByLetter(georg_ohm))
        self.wait(10)

        georg_ohm2 = TexText(r"$\Rightarrow$ Ohmic material: $\frac{V}{I}$ constant", font_size=24, color=GREY)
        georg_ohm2.next_to(georg_ohm, DOWN, buff=0.3)
        georg_ohm2[15].set_color(TEAL)
        georg_ohm2[17].set_color(RED_A)
        georg_ohm3 = TexText(r"As long as temperature $T$ fixed", font_size=24, color=GREY).next_to(georg_ohm2, DOWN, buff=0.1)
        georg_ohm3[8:20].set_color(RED)

        self.play(FadeInByLetter(georg_ohm2))
        self.wait(4)
        self.play(FadeInByLetter(georg_ohm3))
        self.wait(1)
        # Fade out most text except R = V/I and shift it up
        self.play(
            FadeOutByLetter(copper_text),
            FadeOutByLetter(zinc_text),
            FadeOutByLetter(resistance_text),
            FadeOutByLetter(georg_ohm),
            FadeOutByLetter(georg_ohm2),
            FadeOutByLetter(georg_ohm3)
        )
        
        # Just keep the equation part of Ohm's law with ΔV/ΔI (moved up)
        equation_only = TexText("$R = \\frac{V}{I}$", font_size=36, color=WHITE)
        equation_only.move_to(np.array([4, 2.0, 0]))  # Moved up
        equation_only[0].set_color(PURPLE)          # "R"
        equation_only[2].set_color(TEAL)          # "ΔV"
        equation_only[4].set_color(RED_A)  # "ΔI"
        
        self.play(Transform(ohms_law, equation_only))
        self.wait(0.5)
        
        # === PART 7: CREATE SMALLER V-I GRAPH BELOW EQUATION ===
        
        # === PART 8: SETUP DYNAMIC VALUES FIRST ===
        
        # Create dynamic voltage and current values

        self.voltage_value = ValueTracker(3)  # Start at 3V (current flowing)
        self.current_value = ValueTracker(0)  # Will be calculated
        
        # Copper wire resistance (approximate)
        wire_resistance = 1.5  # Ohms (for visualization purposes)
        
        # Calculate initial current
        initial_current = self.voltage_value.get_value() / wire_resistance
        self.current_value.set_value(initial_current)
        
        # Update existing circuit labels with value displays
        # Make the existing I label bigger and add value updater
        bigger_current_label = always_redraw(lambda:
            TexText(f"$I = {self.current_value.get_value():.2f}$ A", font_size=32, color=WHITE)
            .set_color(RED_A)
            .next_to(main_current_arrow, UP, buff=0.1)
        )
        
        # Update the existing ΔV label with value updater
        updated_delta_v = always_redraw(lambda:
            TexText(f"$V = {self.voltage_value.get_value():.2f}$ V", font_size=28).set_color(TEAL)
            .move_to(np.array([-0.2, 0.5, 0]))
        )
        
        # Replace the old labels
        self.play(
            ReplacementTransform(main_current_label, bigger_current_label),
            ReplacementTransform(delta_v, updated_delta_v)
        )
        self.wait(0.5)
        
        # Set voltage to 0 and show everything go to zero
        correction1_text = TexText(r"$^*$Plots of Current $I$ vs Potential difference $V$", font_size=24).next_to(equation_only,DOWN,buff=0.3)
        correction1_text[8:16].set_color(RED_A)
        correction1_text[18:38].set_color(TEAL)
        self.play(FadeInByLetter(correction1_text))
        self.play(
            self.voltage_value.animate.set_value(0),
            self.current_value.animate.set_value(0),
            rate_func=smooth,
            run_time=1.5
        )
        self.play(FadeOutByLetter(correction1_text))

        # Calculate and update current to 0
        self.current_value.set_value(0)
        
        # Update electron speed to zero
        self.current_drift_multiplier = 0.0
        
        self.wait(1.5)
        
        # === PART 8.5: ADD HYPOTHETICAL WIRE TEXT AND CHANGE COLOR ===
        
        # Add text about hypothetical high resistance wire
        hypothetical_text = TexText("Hypothetical high resistance wire", font_size=24, color=WHITE)
        hypothetical_text.move_to(np.array([-0.2, -1.5, 0]))  # Below the circuit
        
        # Change circuit wires to grey color to represent high resistance
        grey_circuit_wires = circuit_wires.copy().set_stroke(GREY)
        
        self.play(
            FadeInByLetter(hypothetical_text),
            Transform(circuit_wires, grey_circuit_wires)
        )
        self.wait(2)
        
        # Fade out the hypothetical text
        self.play(FadeOutByLetter(hypothetical_text))
        self.wait(0.5)
        
        # === PART 9: CREATE SMALLER I-V GRAPH ===
        
        # Create larger axes below the equation
        axes = Axes(
            x_range=[0, 4, 1],  # Same range but larger display
            y_range=[0, 3, 1],  # Same range but larger display
            height=4.5,  # 3x larger (was 1.5)
            width=4,     # 2x larger (was 2)
            axis_config={"color": WHITE, "stroke_width": 2},
        )
        axes.move_to(np.array([4, -0.8, 0]))
        
        # Labels
        x_label = TexText("$V$ (V)", font_size=22, color=WHITE).set_color(TEAL)
        x_label.next_to(axes.x_axis, DOWN, buff=0.15)
        
        y_label = TexText("$I$ (A)", font_size=22, color=WHITE).set_color(RED_A)
        y_label.next_to(axes.y_axis, LEFT, buff=0.15).rotate(PI/2)
        
        self.play(
            DrawBorderThenFill(axes),
            FadeIn(x_label),
            FadeIn(y_label)
        )
        # self.wait(1)
        
        # === PART 10: ANIMATE VOLTAGE VARIATION AND PLOT I-V CURVE WITH INSTANT DRAWING ===
        
        # Create current marker on graph
        current_marker = Dot(radius=0.05, color=YELLOW)
        current_marker.move_to(axes.coords_to_point(0, 0))
        current_marker.set_z_index(10)
        
        self.play(FadeIn(current_marker))
        
        # Create line that will be drawn as voltage varies
        iv_line = VMobject()
        iv_line.set_stroke(GREEN, width=3)
        iv_line.set_z_index(8)
        
        # Create permanent line for first curve (will stay on screen)
        iv_line_permanent = VMobject()
        iv_line_permanent.set_stroke(GREEN, width=3)
        iv_line_permanent.set_z_index(8)
        
        def update_iv_line():
            voltage = self.voltage_value.get_value()
            current = voltage / wire_resistance
            # Create line from origin to current point
            start_point = axes.coords_to_point(0, 0)
            end_point = axes.coords_to_point(voltage, current)
            iv_line.set_points_as_corners([start_point, end_point])
        
        # Function to update electron speed and current based on voltage
        def update_electron_speed():
            voltage = self.voltage_value.get_value()
            current = voltage / wire_resistance
            self.current_value.set_value(current)
            # Scale electron speed with current
            self.current_drift_multiplier = 0.0 + (current / 2) * 1.0
            # Update marker position
            marker_point = axes.coords_to_point(voltage, current)
            current_marker.move_to(marker_point)
            # Update line
            update_iv_line()
        
        # Add the line to the scene
        self.add(iv_line)
        
        # Initialize at zero
        update_electron_speed()
        
        # Animate voltage from 0 to 4V continuously (adjusted for smaller range)
        self.play(
            self.voltage_value.animate.set_value(4),
            UpdateFromFunc(current_marker, lambda m: update_electron_speed()),
            rate_func=smooth,
            run_time=3
        )
        
        # Create permanent copy of the first curve
        final_voltage = 4
        final_current = final_voltage / wire_resistance
        permanent_points = [axes.coords_to_point(0, 0), axes.coords_to_point(final_voltage, final_current)]
        iv_line_permanent.set_points_as_corners(permanent_points)
        self.add(iv_line_permanent)
        
        self.wait(2.5)
        
        # === PART 11: ADD GRADIENT TRIANGLE TO MEASURE RESISTANCE (BRIEFLY) ===
        
        # Create gradient triangle on the line (adjusted for smaller range)
        voltage_point1 = 1.5
        voltage_point2 = 3.0
        current_point1 = voltage_point1 / wire_resistance
        current_point2 = voltage_point2 / wire_resistance
        
        # Triangle vertices
        triangle_start = axes.coords_to_point(voltage_point1, current_point1)
        triangle_corner = axes.coords_to_point(voltage_point2, current_point1)
        triangle_end = axes.coords_to_point(voltage_point2, current_point2)
        
        gradient_triangle = Polygon(
            triangle_start, triangle_corner, triangle_end,
            stroke_color=BLUE,
            fill_color=BLUE,
            fill_opacity=0.3,
            stroke_width=2
        )

        correction2_text = TexText(r"$^*R$ = $\frac{1}{\text{gradient of this plot}}$", font_size=24).next_to(equation_only,DOWN,buff=0.3)
        correction2_text[1].set_color(PURPLE)

        
        # Labels for triangle sides
        delta_v_label = TexText("$\\Delta V$", font_size=14, color=BLUE).set_color(TEAL)
        delta_v_label.next_to(
            Line(triangle_start, triangle_corner).get_center(),
            DOWN, buff=0.05
        )
        delta_v_label[0:2].set_color(TEAL)
        
        delta_i_label = TexText("$\\Delta I$", font_size=14, color=BLUE).set_color(RED_A)
        delta_i_label.next_to(
            Line(triangle_corner, triangle_end).get_center(),
            RIGHT, buff=0.05
        )

        small_v_caption = TexText("often non-linear \\\\ for small $V$", font_size=18, color=GREY_A)
        small_v_caption.move_to(axes.coords_to_point(0.8, 0.4))
        small_v_caption[23].set_color(TEAL)  # ΔV
        
        # Caption near end of curve (large ΔV) - larger text, adjusted for smaller range
        large_v_caption = TexText("often non-linear \\\\ for large $V$", font_size=18, color=GREY_A)
        large_v_caption.move_to(axes.coords_to_point(3.2, 2.5))
        large_v_caption[23].set_color(TEAL)  # ΔV
        
        self.play(FadeInByLetter(small_v_caption), FadeInByLetter(large_v_caption))
        self.wait(5)  # Show for a few seconds
        
        # Fade them out again
        self.play(FadeOutByLetter(small_v_caption), FadeOutByLetter(large_v_caption))
        self.wait(1.5)
        self.play(FadeInByLetter(correction2_text))
        self.play(
            DrawBorderThenFill(gradient_triangle),
            FadeIn(delta_v_label),
            FadeIn(delta_i_label)
        )
        self.wait(1)
        self.play(FadeOutByLetter(correction2_text))
        # Fade out the triangle briefly
        self.play(
            FadeOut(gradient_triangle),
            FadeOut(delta_v_label),
            FadeOut(delta_i_label)
        )
        
        # === PART 12: REDUCE VOLTAGE BACK TO LOWER VALUE ===
        
        # Reduce voltage back to 2V
        self.play(
            self.voltage_value.animate.set_value(2),
            UpdateFromFunc(current_marker, lambda m: update_electron_speed()),
            rate_func=smooth,
            run_time=1
        )
        
        
        # === PART 13: ADD CAPTIONS ABOUT NON-LINEAR BEHAVIOR ===
        
        # Caption near start of curve (small ΔV) - larger text

        
        # === PART 14: ADD RESISTANCE UNITS EXPLANATION ===
        
        # Add simplified units text below R = V/I
        units_text = TexText("Units: $\\Omega$ (Ohm) $\\equiv \\frac{\\text{Volts} V}{\\text{Amps} A}$", font_size=22, color=WHITE)
        units_text.next_to(equation_only, DOWN, buff=0.3)
        # units_text[0:5].set_color(PURPLE)   # "Units"
        units_text[6].set_color(PURPLE)     # Ω symbol
        units_text[8:11].set_color(PURPLE)  # "Ohm"
        units_text[13:19].set_color(TEAL)
        units_text[20:25].set_color(RED_A)


        self.play(FadeInByLetter(units_text))
        self.wait(4)
        
        # Fade out after a pause
        self.play(FadeOutByLetter(units_text))
        self.wait(0.5)
        
        # === PART 14B: ADD DIFFERENTIAL OVERLAY ===
        
        # Create small overlay over the graph
        overlay_box = Rectangle(
            width=3, height=2,
            stroke_color=WHITE,
            stroke_width=2,
            fill_color='#111111',
            fill_opacity=0.9
        )
        overlay_box.move_to(axes.get_center() + 0.5*UP).set_z_index(40)
        
        self.play(DrawBorderThenFill(overlay_box))
        self.wait(0.5)
        
        # "More generally:" text
        more_generally_text = TexText("More generally:", font_size=20, color=WHITE)
        more_generally_text.next_to(overlay_box.get_top(), DOWN, buff=0.2).set_z_index(41)
        
        self.play(FadeInByLetter(more_generally_text))
        self.wait(1)
        
        # Differential form
        differential_form = TexText("$R = \\frac{dV}{dI}$", font_size=24, color=WHITE)
        differential_form.next_to(more_generally_text, DOWN, buff=0.3).set_z_index(41)
        differential_form[0].set_color(PURPLE)      # R
        differential_form[2:4].set_color(TEAL)      # dV
        differential_form[5:7].set_color(RED_A)  # dI
        
        self.play(FadeInByLetter(differential_form))
        self.wait(9)
        
        # Gradient explanation
        gradient_explanation = TexText(r"$^*R$: $\frac{1}{\text{Gradient of }I-V\text{ curve}}$", font_size=24, color=WHITE)
        gradient_explanation.next_to(differential_form, DOWN, buff=0.3).set_z_index(41)
        gradient_explanation[1].set_color(PURPLE)  # R
        gradient_explanation[15].set_color(RED_A)
        gradient_explanation[17].set_color(TEAL)
        
        self.play(FadeInByLetter(gradient_explanation))
        self.wait(5)
        gradient_explanation2 = TexText("(For any material)", font_size=18, color=WHITE)
        gradient_explanation2.next_to(gradient_explanation, DOWN, buff=0.2).set_z_index(41)

        gradient_explanation3 = TexText("(For Ohmic (linear) materials)", font_size=18, color=WHITE)
        gradient_explanation3.next_to(equation_only, DOWN, buff=0.2).set_z_index(41)

        self.play(FadeInByLetter(gradient_explanation3))
        self.wait(2)
        self.play(FadeInByLetter(gradient_explanation2))
  

        # Fade out overlay and everything in it
        self.play(
            UnDrawBorderThenFadeFill(overlay_box),
            FadeOutByLetter(more_generally_text),
            FadeOutByLetter(differential_form),
            FadeOutByLetter(gradient_explanation),
            FadeOutByLetter(gradient_explanation2),
            FadeOutByLetter(gradient_explanation3),
            run_time=1
        )
        self.wait(0.5)
        
        # === PART 15: SHOW MOVING DOT ALONG CURVE ===
        
        # Animate the dot moving along the curve
        self.play(
            self.voltage_value.animate.set_value(1),
            UpdateFromFunc(current_marker, lambda m: update_electron_speed()),
            rate_func=smooth,
            run_time=1
        )
        self.wait(1.5)
        
        self.play(
            self.voltage_value.animate.set_value(4),
            UpdateFromFunc(current_marker, lambda m: update_electron_speed()),
            rate_func=smooth,
            run_time=1.5
        )
        self.wait(0.5)
        
        self.play(
            self.voltage_value.animate.set_value(6),
            UpdateFromFunc(current_marker, lambda m: update_electron_speed()),
            rate_func=smooth,
            run_time=1
        )
        self.wait(7)
        
        # === PART 16: ADD TEMPERATURE EFFECTS ===
        
        # Add temperature label at top of graph (larger)
        temp_label = TexText("$T$: Temperature", font_size=38, color=WHITE)
        temp_label.move_to(np.array([0,-2,0]))
        temp_label[0].set_color(RED)  # T
        
        # Create temperature value tracker and dynamic display
        self.temperature_value = ValueTracker(20)  # Start at room temperature
        
        # Dynamic temperature display
        temp_value_display_initial = TexText(f"$T =$ {self.temperature_value.get_value():.0f}$^o$C", font_size=36, color=WHITE).next_to(temp_label, DOWN, buff=0.3).set_color(WHITE)
        temp_value_display = always_redraw(lambda:
            TexText(f"$T =$ {self.temperature_value.get_value():.0f}$^o$C", font_size=36, color=WHITE)
            .next_to(temp_label, DOWN, buff=0.3)
            .set_color(WHITE)
        )
        
        self.play(FadeInByLetter(temp_label))
        self.wait(0.5)
        self.play(FadeInByLetter(temp_value_display_initial))
        self.add(temp_value_display)
        self.remove(temp_value_display_initial)
        # self.wait(1)
        
        # Add current temperature label
        temp_20_label = TexText("$T = 20^{\circ}$C", font_size=20, color=WHITE).set_color(GREEN_C)
        temp_20_label.move_to(axes.coords_to_point(4, 2.25))
        temp_20_label[0].set_color(RED)  # T
        
        self.play(FadeIn(temp_20_label))
        
        # === PART 17: MOVE TO ZERO AND SHOW HIGHER TEMPERATURE ===
        
        # Move dot to bottom (zero voltage)
        self.play(
            self.voltage_value.animate.set_value(0),
            UpdateFromFunc(current_marker, lambda m: update_electron_speed()),
            rate_func=smooth,
            run_time=0.5
        )
        self.wait(0.5)
        
        # Update temperature tracker to 50°C
        self.play(self.temperature_value.animate.set_value(50), run_time=1)
        
        # Update nuclei vibration for 50°C (slightly increased)
        for nucleus in nuclei_group:
            nucleus.clear_updaters()
            nucleus.add_updater(create_realistic_vibrating_updater(nucleus, amplitude=0.006))
        
        # Add 50°C temperature label
        temp_50_label = TexText("$T = 50^{\circ}$C", font_size=20, color=ORANGE).set_color(ORANGE)
        temp_50_label.move_to(axes.coords_to_point(4, 1.5))
        temp_50_label[0].set_color(RED)  # T
        
        self.play(FadeIn(temp_50_label))
        self.wait(2.5)
        
        # === PART 18: DRAW SECOND CURVE FOR 50°C ===
        
        # Higher resistance for 50°C
        wire_resistance_50 = 2.2  # Increased resistance
        
        # Create second line for 50°C
        iv_line_50 = VMobject()
        iv_line_50.set_stroke(ORANGE, width=3)
        iv_line_50.set_z_index(8)
        
        # Create permanent line for 50°C curve
        iv_line_50_permanent = VMobject()
        iv_line_50_permanent.set_stroke(ORANGE, width=3)
        iv_line_50_permanent.set_z_index(8)
        
        def update_iv_line_50():
            voltage = self.voltage_value.get_value()
            current = voltage / wire_resistance_50
            start_point = axes.coords_to_point(0, 0)
            end_point = axes.coords_to_point(voltage, current)
            iv_line_50.set_points_as_corners([start_point, end_point])
        
        # Function to update for 50°C curve
        def update_electron_speed_50():
            voltage = self.voltage_value.get_value()
            current = voltage / wire_resistance_50
            self.current_value.set_value(current)
            self.current_drift_multiplier = 0.0 + (current / 2) * 1.0
            marker_point = axes.coords_to_point(voltage, current)
            current_marker.move_to(marker_point)
            update_iv_line_50()
        
        # Add the second line
        self.add(iv_line_50)
        
        # Animate voltage from 0 to 4V for 50°C curve (adjusted for smaller range)
        self.play(
            self.voltage_value.animate.set_value(4),
            UpdateFromFunc(current_marker, lambda m: update_electron_speed_50()),
            rate_func=smooth,
            run_time=2
        )
        
        # Create permanent copy of the 50°C curve
        final_current_50 = 4 / wire_resistance_50
        permanent_points_50 = [axes.coords_to_point(0, 0), axes.coords_to_point(4, final_current_50)]
        iv_line_50_permanent.set_points_as_corners(permanent_points_50)
        self.add(iv_line_50_permanent)
        
        self.wait(0.5)
        
        # === PART 19: THIRD CURVE FOR 80°C ===
        
        # Move back to zero
        self.play(
            self.voltage_value.animate.set_value(0),
            UpdateFromFunc(current_marker, lambda m: update_electron_speed_50()),
            rate_func=smooth,
            run_time=1
        )
        
        # Update temperature tracker to 80°C
        self.play(self.temperature_value.animate.set_value(80), run_time=1)
        
        # Increase nuclei vibration for 80°C (moderately increased)
        for nucleus in nuclei_group:
            nucleus.clear_updaters()
            nucleus.add_updater(create_realistic_vibrating_updater(nucleus, amplitude=0.010))
        
        # Add 80°C temperature label (adjusted position for smaller range)
        temp_80_label = TexText("$T = 80^{\circ}$C", font_size=20).set_color(PURPLE)
        temp_80_label.move_to(axes.coords_to_point(4, 1.0))
        temp_80_label[0].set_color(RED)  # T
        
        self.play(FadeIn(temp_80_label))
        self.wait(0.5)
        
        # Even higher resistance for 80°C
        wire_resistance_80 = 2.8
        
        # Create third line for 80°C
        iv_line_80 = VMobject()
        iv_line_80.set_stroke(PURPLE, width=3)
        iv_line_80.set_z_index(8)
        
        # Create permanent line for 80°C curve
        iv_line_80_permanent = VMobject()
        iv_line_80_permanent.set_stroke(PURPLE, width=3)
        iv_line_80_permanent.set_z_index(8)
        
        def update_iv_line_80():
            voltage = self.voltage_value.get_value()
            current = voltage / wire_resistance_80
            start_point = axes.coords_to_point(0, 0)
            end_point = axes.coords_to_point(voltage, current)
            iv_line_80.set_points_as_corners([start_point, end_point])
        
        def update_electron_speed_80():
            voltage = self.voltage_value.get_value()
            current = voltage / wire_resistance_80
            self.current_value.set_value(current)
            self.current_drift_multiplier = 0.0 + (current / 2) * 1.0
            marker_point = axes.coords_to_point(voltage, current)
            current_marker.move_to(marker_point)
            update_iv_line_80()
        
        # Add the third line
        self.add(iv_line_80)
        
        # Animate voltage from 0 to 4V for 80°C curve (adjusted for smaller range)
        self.play(
            self.voltage_value.animate.set_value(4),
            UpdateFromFunc(current_marker, lambda m: update_electron_speed_80()),
            rate_func=smooth,
            run_time=2
        )
        
        # Create permanent copy of the 80°C curve
        final_current_80 = 4 / wire_resistance_80
        permanent_points_80 = [axes.coords_to_point(0, 0), axes.coords_to_point(4, final_current_80)]
        iv_line_80_permanent.set_points_as_corners(permanent_points_80)
        self.add(iv_line_80_permanent)
        
        self.wait(0.5)
        
        # === PART 20: ANIMATE -10°C CURVE ===
        
        # Move back to zero for -10°C
        self.play(
            self.voltage_value.animate.set_value(0),
            UpdateFromFunc(current_marker, lambda m: update_electron_speed_80()),
            rate_func=smooth,
            run_time=1
        )
        
        # Update temperature tracker to -10°C
        self.play(self.temperature_value.animate.set_value(-10), run_time=1)
        
        # Reduce nuclei vibration for -10°C (cooler temperature)
        for nucleus in nuclei_group:
            nucleus.clear_updaters()
            nucleus.add_updater(create_realistic_vibrating_updater(nucleus, amplitude=0.002))
        
        # Add -10°C temperature label
        temp_neg10_label = TexText("$T = -10^{\circ}$C", font_size=20, color=BLUE).set_color(BLUE)
        temp_neg10_label.move_to(axes.coords_to_point(4, 3))
        temp_neg10_label[0].set_color(RED)  # T
        
        self.play(FadeIn(temp_neg10_label))
        self.wait(0.5)
        
        # Lower resistance for -10°C
        wire_resistance_neg10 = 1.0
        
        # Create line for -10°C
        iv_line_neg10 = VMobject()
        iv_line_neg10.set_stroke(BLUE, width=3)
        iv_line_neg10.set_z_index(8)
        
        # Create permanent line for -10°C curve
        iv_line_neg10_permanent = VMobject()
        iv_line_neg10_permanent.set_stroke(BLUE, width=3)
        iv_line_neg10_permanent.set_z_index(8)
        
        def update_iv_line_neg10():
            voltage = self.voltage_value.get_value()
            current = voltage / wire_resistance_neg10
            start_point = axes.coords_to_point(0, 0)
            end_point = axes.coords_to_point(voltage, current)
            iv_line_neg10.set_points_as_corners([start_point, end_point])
        
        def update_electron_speed_neg10():
            voltage = self.voltage_value.get_value()
            current = voltage / wire_resistance_neg10
            self.current_value.set_value(current)
            self.current_drift_multiplier = 0.0 + (current / 2) * 1.0
            marker_point = axes.coords_to_point(voltage, current)
            current_marker.move_to(marker_point)
            update_iv_line_neg10()
        
        # Add the -10°C line
        self.add(iv_line_neg10)
        
        # Animate voltage from 0 to 4V for -10°C curve
        self.play(
            self.voltage_value.animate.set_value(4),
            UpdateFromFunc(current_marker, lambda m: update_electron_speed_neg10()),
            rate_func=smooth,
            run_time=2
        )
        
        # Create permanent copy of the -10°C curve
        final_current_neg10 = 4 / wire_resistance_neg10
        permanent_points_neg10 = [axes.coords_to_point(0, 0), axes.coords_to_point(4, final_current_neg10)]
        iv_line_neg10_permanent.set_points_as_corners(permanent_points_neg10)
        self.add(iv_line_neg10_permanent)
        
        self.wait(0.5)
        
        # === PART 21: ANIMATE -40°C CURVE ===
        
        # Move back to zero for -40°C
        self.play(
            self.voltage_value.animate.set_value(0),
            UpdateFromFunc(current_marker, lambda m: update_electron_speed_neg10()),
            rate_func=smooth,
            run_time=1
        )
        
        # Update temperature tracker to -40°C
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 04 s.mp3')        
        self.play(self.temperature_value.animate.set_value(-40), run_time=1)
        
        # Minimal nuclei vibrations for coldest temperature (-40°C)
        for nucleus in nuclei_group:
            nucleus.clear_updaters()
            nucleus.add_updater(create_realistic_vibrating_updater(nucleus, amplitude=0.001))
        
        # Add -40°C temperature label
        temp_neg40_label = TexText("$T = -40°$C", font_size=20, color=TEAL_A).set_color(TEAL_A)
        temp_neg40_label.move_to(axes.coords_to_point(4.0, 4.24))
        temp_neg40_label[0].set_color(RED)  # T
        
        self.play(FadeIn(temp_neg40_label))
        self.wait(0.5)
        
        # Even lower resistance for -40°C
        wire_resistance_neg40 = 0.8
        
        # Create line for -40°C
        iv_line_neg40 = VMobject()
        iv_line_neg40.set_stroke(TEAL_A, width=3)
        iv_line_neg40.set_z_index(8)
        
        # Create permanent line for -40°C curve
        iv_line_neg40_permanent = VMobject()
        iv_line_neg40_permanent.set_stroke(TEAL_A, width=3)
        iv_line_neg40_permanent.set_z_index(8)
        
        def update_iv_line_neg40():
            voltage = self.voltage_value.get_value()
            current = voltage / wire_resistance_neg40
            start_point = axes.coords_to_point(0, 0)
            end_point = axes.coords_to_point(voltage, current)
            iv_line_neg40.set_points_as_corners([start_point, end_point])
        
        def update_electron_speed_neg40():
            voltage = self.voltage_value.get_value()
            current = voltage / wire_resistance_neg40
            self.current_value.set_value(current)
            self.current_drift_multiplier = 0.0 + (current / 2) * 1.0
            marker_point = axes.coords_to_point(voltage, current)
            current_marker.move_to(marker_point)
            update_iv_line_neg40()
        
        # Add the -40°C line
        self.add(iv_line_neg40)
        
        # Animate voltage from 0 to 4V for -40°C curve
        self.play(
            self.voltage_value.animate.set_value(4),
            UpdateFromFunc(current_marker, lambda m: update_electron_speed_neg40()),
            rate_func=smooth,
            run_time=1.5
        )

        
        # Create permanent copy of the -40°C curve
        final_current_neg40 = 4 / wire_resistance_neg40
        permanent_points_neg40 = [axes.coords_to_point(0, 0), axes.coords_to_point(4, final_current_neg40)]
        iv_line_neg40_permanent.set_points_as_corners(permanent_points_neg40)
        self.add(iv_line_neg40_permanent)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 04 s.mp3')        

        self.wait(2.5)
        
        # === PART 21: CLEAN UP ===
        
        # Clean up all electron updaters
        for electron in zoom_electrons:
            electron.clear_updaters()
        
        # Fade out everything for next scene
        glow_objects = []
        glow_objects.extend(zoom_electrons)
        for nucleus in nuclei_group:
            glow_objects.extend(nucleus)
        
        temp_value_display_initial2 = TexText(f"$T =$ {self.temperature_value.get_value():.0f}$^o$C", font_size=36, color=WHITE).next_to(temp_label, DOWN, buff=0.3).set_color(WHITE)
        bigger_current_label_initial = TexText(f"$I = {self.current_value.get_value():.2f}$ A", font_size=32, color=WHITE).set_color(RED_A).next_to(main_current_arrow, UP, buff=0.1)
        updated_delta_v_initial = TexText(f"$\\Delta V = {self.voltage_value.get_value():.1f}$ V", font_size=28).set_color(TEAL).move_to(np.array([-0.2, 0.5, 0]))

        self.add(temp_value_display_initial2,bigger_current_label_initial,updated_delta_v_initial)
        self.remove(temp_value_display,bigger_current_label,updated_delta_v)
        other_objects = [
            title, circuit_battery, grey_circuit_wires, circuit_wires, circuit_plus, circuit_minus, updated_delta_v_initial,
            point_marker, diagonal_line1, diagonal_line2, zoom_box, scale_text,
            bigger_current_label_initial, axes, x_label, y_label, current_marker,
            iv_line, iv_line_permanent, main_current_arrow, ohms_law, temp_label, temp_value_display_initial2,
            temp_20_label, temp_50_label, temp_80_label, temp_neg10_label, temp_neg40_label,
            iv_line_50, iv_line_80, iv_line_neg10, iv_line_neg40,
            iv_line_50_permanent, iv_line_80_permanent, iv_line_neg10_permanent, iv_line_neg40_permanent
        ]


        self.play(
            *[UnDrawBorderThenFadeFill(obj) if hasattr(obj, 'get_stroke_width') and obj.get_stroke_width() > 0 
              else UnDrawBorderThenFadeFill(obj) for obj in other_objects],
            *[FadeOut(glow_obj) for glow_obj in glow_objects],
            run_time=1
        )
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.wait(1)


class Ohm4(InteractiveScene):
    def construct(self):
        # === PART 1: TITLE ===
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_6_Ohm/audio/Lecture_6_Ohm_4.mp3')        

        # Create new title
        title = TexText("Short circuiting", font_size=42).set_color_by_gradient(YELLOW, RED_A)
        title.to_edge(UP, buff=0.5)
        
        self.play(FadeInByLetter(title))
        self.wait(2)
        
        # === PART 2: RECREATE CIRCUIT DIAGRAM FROM PREVIOUS SCENE ===
        
        # Create vertical circuit diagram battery symbol (moved to left wire)
        line1 = Line(start=np.array([-0.3, -0.3, 0]), end=np.array([0.3, -0.3, 0]), stroke_width=3, color=WHITE)  # Small line (negative)
        line2 = Line(start=np.array([-0.5, -0.1, 0]), end=np.array([0.5, -0.1, 0]), stroke_width=3, color=WHITE)   # Large line (positive)
        line3 = Line(start=np.array([-0.3, 0.1, 0]), end=np.array([0.3, 0.1, 0]), stroke_width=3, color=WHITE)     # Small line
        line4 = Line(start=np.array([-0.5, 0.3, 0]), end=np.array([0.5, 0.3, 0]), stroke_width=3, color=WHITE)     # Large line
        
        # Small connecting line between the two middle lines
        connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), stroke_width=2, color=WHITE)
        
        circuit_battery = VGroup(line1, line2, line3, line4, connecting_line)
        circuit_battery.move_to(np.array([-1.5, 0.5, 0]))
        
        # Create connecting wires for circuit diagram
        wire_top_from_battery = Line(
            start=np.array([-1.5, 0.8, 0]),
            end=np.array([-1.5, 1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_bottom_from_battery = Line(
            start=np.array([-1.5, 0.2, 0]),
            end=np.array([-1.5, -1, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_bottom_horizontal = Line(
            start=np.array([-1.5, -1, 0]),
            end=np.array([1, -1, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        # Right vertical wire (complete, no gap for now)
        wire_right_vertical = Line(
            start=np.array([1, -1, 0]),
            end=np.array([1, 1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_top_horizontal = Line(
            start=np.array([1, 1.5, 0]),
            end=np.array([-1.5, 1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        circuit_wires = VGroup(wire_top_from_battery, wire_bottom_from_battery, wire_bottom_horizontal, 
                              wire_right_vertical, wire_top_horizontal)
        
        # Add + and - signs to circuit diagram
        circuit_plus = TexText("+", font_size=16, color=RED)
        circuit_plus.next_to(line4, UP, buff=0.1).shift(0.15*RIGHT)
        
        circuit_minus = TexText(r"$-$", font_size=16, color=BLUE)
        circuit_minus.next_to(line1, DOWN, buff=0.1).shift(0.15*RIGHT)
        
        # Add Delta V symbol to the right of the battery
        delta_v = TexText(r"$V$", font_size=28, color=TEAL).set_color(TEAL)
        delta_v.move_to(np.array([-0.5, 0.5, 0]))
        
        # Mark a point on the left vertical wire
        measurement_point = np.array([-1.5, 1.2, 0])
        point_marker = TexText(r"$\times$", font_size=24, color=YELLOW)
        point_marker.move_to(measurement_point)
        point_marker.set_z_index(15)


        
        # Create zoom box on left side
        zoom_box_center = np.array([-4.5, 0, 0])
        zoom_box = Rectangle(
            width=4, height=4,
            stroke_color=YELLOW,
            stroke_width=3,
            fill_opacity=0
        )
        zoom_box.move_to(zoom_box_center)
        
        # Diagonal lines to zoom box
        diagonal_line1 = Line(
            start=measurement_point,
            end=zoom_box.get_corner(DR),
            stroke_color=YELLOW,
            stroke_width=2
        )
        
        diagonal_line2 = Line(
            start=measurement_point,
            end=zoom_box.get_corner(UR),
            stroke_color=YELLOW,
            stroke_width=2
        )
        
        # Add "Not to scale" text
        scale_text = TexText(r"Not to scale", font_size=20, color=WHITE)
        scale_text.next_to(zoom_box, DOWN, buff=0.2)
        
        # Show circuit
        self.play(
            FadeIn(circuit_battery),
            FadeIn(circuit_wires),
            FadeIn(circuit_plus),
            FadeIn(circuit_minus),
            FadeIn(delta_v)
        )
        self.wait(1)
        
        self.play(FadeIn(point_marker))
        self.wait(0.5)
        
        self.play(
            ShowCreation(diagonal_line1),
            ShowCreation(diagonal_line2),
            ShowCreation(zoom_box)
        )
        self.wait(0.5)
        
        self.play(FadeInByLetter(scale_text))
        self.wait(0.5)
        
        # === PART 3: CREATE ZOOMED-IN CONDUCTOR WITH STATIC ELECTRONS ===
        
        # Create nuclei functions
        def create_nucleus():
            nucleus_core = GlowDot(radius=0.08, color=RED_C, glow_factor=1.5)
            proton1 = GlowDot(radius=0.03, color=RED_C, glow_factor=1.2).shift(0.04*UP + 0.02*LEFT)
            proton2 = GlowDot(radius=0.03, color=RED_C, glow_factor=1.2).shift(0.04*DOWN + 0.02*RIGHT)
            neutron1 = GlowDot(radius=0.03, color=GREEN_C, glow_factor=1.2).shift(0.02*UP + 0.04*RIGHT)
            neutron2 = GlowDot(radius=0.03, color=GREEN_C, glow_factor=1.2).shift(0.04*DOWN + 0.02*LEFT)
            return Group(nucleus_core, proton1, proton2, neutron1, neutron2)
        
        # Create fixed nuclei in lattice
        nuclei_group = Group()
        nucleus_rows = 9
        nucleus_cols = 7
        nucleus_spacing_x = 0.5
        nucleus_spacing_y = 0.4
        
        for i in range(nucleus_rows):
            for j in range(nucleus_cols):
                nucleus = create_nucleus()
                x_pos = zoom_box_center[0] + (j - nucleus_cols/2 + 0.5) * nucleus_spacing_x
                y_pos = zoom_box_center[1] + (i - nucleus_rows/2 + 0.5) * nucleus_spacing_y
                nucleus.move_to(np.array([x_pos, y_pos, 0]))
                nucleus.set_z_index(12)
                nuclei_group.add(nucleus)
        
        # Create static electrons in zoom box
        zoom_electrons = []
        num_zoom_electrons = 35
        
        # Get conductor boundaries
        conductor_left_x = zoom_box.get_left()[0] + 0.2
        conductor_right_x = zoom_box.get_right()[0] - 0.2
        conductor_top_y = zoom_box.get_top()[1] - 0.2
        conductor_bottom_y = zoom_box.get_bottom()[1] + 0.2
        
        for i in range(num_zoom_electrons):
            electron = GlowDot(radius=0.06, color=BLUE_C, glow_factor=1.8)
            # Random initial positions
            x_pos = np.random.uniform(conductor_left_x, conductor_right_x)
            y_pos = np.random.uniform(conductor_bottom_y, conductor_top_y)
            electron.move_to(np.array([x_pos, y_pos, 0]))
            electron.set_z_index(15)
            zoom_electrons.append(electron)
        
        # Show conductor and particles
        self.play(
            FadeIn(nuclei_group),
            *[FadeIn(electron) for electron in zoom_electrons]
        )
        
        # Add realistic thermal vibration (same as Ohm3 initial temperature)
        def create_realistic_vibrating_updater(nucleus, amplitude=0.003):
            original_pos = nucleus.get_center()
            # Each nucleus gets its own random frequencies and phases (set once)
            freq_x = 8 + 4 * np.random.random()  # Random frequency between 8-12 Hz
            freq_y = 8 + 4 * np.random.random()  # Random frequency between 8-12 Hz
            phase_x = 2 * PI * np.random.random()  # Random phase
            phase_y = 2 * PI * np.random.random()  # Random phase
            
            def vibrate(mob, dt):
                # Very subtle oscillation in x-y plane around original position
                current_time = self.time
                
                # Sinusoidal oscillation around original position
                vibration = amplitude * np.array([
                    np.sin(freq_x * current_time + phase_x),
                    np.sin(freq_y * current_time + phase_y),
                    0
                ])
                mob.move_to(original_pos + vibration)
            return vibrate
        
        # Add realistic vibration to all nuclei (room temperature baseline)
        for nucleus in nuclei_group:
            nucleus.add_updater(create_realistic_vibrating_updater(nucleus, amplitude=0.003))
        
        # Add main current arrow
        main_current_arrow = Arrow(
            start=np.array([-0.5, 2, 0]),
            end=np.array([0.5, 2, 0]),
            stroke_width=3,
            color=RED_A
        ).set_color(RED_A)

        main_current_label = TexText("$I$", font_size=24, color=WHITE)
        main_current_label.set_color(RED_A)
        main_current_label.next_to(main_current_arrow, UP, buff=0.1)
        
        self.play(DrawBorderThenFill(main_current_arrow),FadeIn(main_current_label))
        self.wait(1)
        
        # === PART 4: CREATE I-V GRAPH ===
        
        # Create axes with better scaling for dramatic difference
        axes = Axes(
            x_range=[0, 3, 0.5],
            y_range=[0, 6, 1],  # Much higher range for short circuit current
            height=4.5,
            width=4,
            axis_config={"color": WHITE, "stroke_width": 2},
        )
        axes.move_to(np.array([4, -0.8, 0]))
        
        # Labels
        x_label = TexText("$V$ (V)", font_size=16, color=WHITE)
        x_label.next_to(axes.x_axis, DOWN, buff=0.15)
        x_label.set_color(TEAL)
        
        y_label = TexText("$I$ (A)", font_size=16, color=WHITE)
        y_label.next_to(axes.y_axis, LEFT, buff=0.15).rotate(PI/2)
        y_label.set_color(RED_A)
        
        self.play(
            ShowCreation(axes),
            FadeIn(x_label),
            FadeIn(y_label)
        )
        self.wait(1)
        
        # === PART 5: ADD COPPER WIRE TEXT AND RESISTANCE VALUE ===
        
        # Text stating this is just a copper wire
        copper_wire_text = TexText("Copper wire", font_size=28, color=ORANGE).set_color(ORANGE)
        copper_wire_text.move_to(np.array([-0.25, -1.25, 0]))
        
        # Temperature text
        temp_text = TexText(r"$T = 20^{\circ}$C", font_size=24, color=WHITE)
        temp_text.next_to(copper_wire_text, DOWN, buff=0.3)
        temp_text[0].set_color(RED)
        
        # Copper wire resistance (based on search results: 1.68×10^-8 Ω⋅m resistivity)
        # For a typical wire: 1 meter length, 1 mm diameter (cross-section area ≈ π×(0.5×10^-3)^2 = 7.85×10^-7 m²)
        # R = ρL/A = 1.68×10^-8 × 1 / 7.85×10^-7 ≈ 0.0214 Ω
        resistance_text = TexText("$r = 0.021$ $\\Omega$", font_size=24, color=WHITE)
        resistance_text.next_to(temp_text, DOWN, buff=0.3)
        resistance_text[0].set_color(ORANGE)
        
        self.play(FadeIn(copper_wire_text))
        self.wait(0.5)
        self.play(FadeIn(temp_text))
        self.wait(0.5)
        self.play(FadeIn(resistance_text))
        self.wait(1)
        
        # === PART 6: SETUP DYNAMIC VALUES ===
        
        self.voltage_value = ValueTracker(0)
        self.current_value = ValueTracker(0)
        
        # Copper wire resistance (very low)
        wire_resistance = 0.021  # Ohms
        
        # Update labels with value displays
        current_label = always_redraw(lambda:
            TexText(f"$I = {self.current_value.get_value():.1f}$ A", font_size=32, color=WHITE)
            .set_color(RED_A)
            .next_to(main_current_arrow, UP, buff=0.1)
        )
        
        updated_delta_v = always_redraw(lambda:
            TexText(f"$V = {self.voltage_value.get_value():.1f}$ V", font_size=28).set_color(TEAL)
            .move_to(np.array([-0.2, 0.5, 0]))
        )
        
        self.play(
            ReplacementTransform(main_current_label,current_label),
            ReplacementTransform(delta_v, updated_delta_v)
        )
        self.wait(1)
        
        # === PART 7: SET UP ELECTRON DRIFT ANIMATION ===
        
        self.base_drift_speed = -0.5
        self.current_drift_multiplier = 0.0  # Start with no motion
        random_strength = 0.2
        
        def create_zoom_electron_updater(electron_mob):
            def electron_updater(mob, dt):
                current_pos = mob.get_center()
                
                # Drift component (bottom to top) - controllable
                drift_dy = self.base_drift_speed * self.current_drift_multiplier * dt
                
                # Random walk component
                random_dx = random_strength * dt * (np.random.random() - 0.5)
                random_dy = random_strength * dt * (np.random.random() - 0.5)
                
                # Total displacement
                new_x = current_pos[0] + random_dx
                new_y = current_pos[1] + drift_dy + random_dy
                
                # Wrap around vertically
                if new_y > conductor_top_y:
                    new_y = conductor_bottom_y + (new_y - conductor_top_y)
                elif new_y < conductor_bottom_y:
                    new_y = conductor_top_y + (new_y - conductor_bottom_y)
                
                # Keep within horizontal boundaries
                if new_x > conductor_right_x:
                    new_x = conductor_right_x - 0.05
                elif new_x < conductor_left_x:
                    new_x = conductor_left_x + 0.05
                
                mob.move_to(np.array([new_x, new_y, 0]))
            
            return electron_updater
        
        # Add updaters to zoom electrons
        for electron in zoom_electrons:
            electron.add_updater(create_zoom_electron_updater(electron))
        
        # === PART 8: CREATE CURRENT MARKER AND I-V LINE ===
        
        current_marker = Dot(radius=0.05, color=YELLOW)
        current_marker.move_to(axes.coords_to_point(0, 0))
        current_marker.set_z_index(10)
        
        self.play(FadeIn(current_marker))
        
        # Create line that will be drawn
        iv_line = VMobject()
        iv_line.set_stroke(GREEN, width=3)
        iv_line.set_z_index(8)
        
        def update_iv_line():
            voltage = self.voltage_value.get_value()
            current = voltage / wire_resistance
            start_point = axes.coords_to_point(0, 0)
            end_point = axes.coords_to_point(voltage, current)
            iv_line.set_points_as_corners([start_point, end_point])
        
        def update_electron_speed():
            voltage = self.voltage_value.get_value()
            current = voltage / wire_resistance
            self.current_value.set_value(current)
            # Scale electron speed with current - make it extreme for high current
            self.current_drift_multiplier = 0.0 + (current / 50) * 10.0  # Much faster scaling
            # Update marker position
            marker_point = axes.coords_to_point(voltage, min(current, 200))  # Cap display at 200A
            current_marker.move_to(marker_point)
            # Update line
            update_iv_line()
        
        self.add(iv_line)
        
        # === PART 9: GRADUALLY INCREASE VOLTAGE AND SHOW MASSIVE CURRENT ===
        
        # Animate voltage increase - show the ridiculously steep I-V curve
        self.play(
            self.voltage_value.animate.set_value(2.0),  # Only 2.0V but huge current (adjusted for new range)
            UpdateFromFunc(current_marker, lambda m: update_electron_speed()),
            rate_func=smooth,
            run_time=4
        )
        
        self.wait(2)  # Show electrons moving extremely fast
        
        # === PART 10: SHOW OVERHEATING WARNING ===
        
        # Fade circuit to red to show overheating
        red_circuit_battery = circuit_battery.copy().set_color(RED)
        red_circuit_wires = circuit_wires.copy().set_stroke(RED)
        red_circuit_plus = circuit_plus.copy().set_color(RED)
        red_circuit_minus = circuit_minus.copy().set_color(RED)
        
        self.play(
            Transform(circuit_battery, red_circuit_battery),
            Transform(circuit_wires, red_circuit_wires),
            Transform(circuit_plus, red_circuit_plus),
            Transform(circuit_minus, red_circuit_minus),
            run_time=1
        )
        
        # Add warning text
        warning_text = TexText("$\\Rightarrow$ overheating, fires, explosions", font_size=28, color=RED).set_color(RED)
        warning_text.move_to(np.array([0, -2.75, 0]))
        
        self.play(FadeIn(warning_text))
        self.wait(3)
        
        # === PART 11: RESET THE CIRCUIT ===
        
        # Reduce voltage back to zero
        self.play(
            self.voltage_value.animate.set_value(0),
            UpdateFromFunc(current_marker, lambda m: update_electron_speed()),
            rate_func=smooth,
            run_time=2
        )
        
        # Restore white circuit color
        self.play(
            Transform(circuit_battery, circuit_battery.copy().set_color(WHITE)),
            Transform(circuit_wires, circuit_wires.copy().set_stroke(ORANGE)),
            Transform(circuit_plus, circuit_plus.copy().set_color(RED)),
            Transform(circuit_minus, circuit_minus.copy().set_color(BLUE)),
            FadeOut(warning_text),
            run_time=1
        )
        
        self.wait(1)
        
        # === PART 12: FADE OUT I-V GRAPH ===
        
        self.play(FadeOut(iv_line))
        self.wait(0.5)
        
        # === PART 13: ADD RESISTOR TO CIRCUIT ===
        
        # Create resistor symbol (vertical rectangle that looks like a resistor)
        resistor_symbol = Rectangle(
            width=0.3,
            height=0.8,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        )
        resistor_symbol.move_to(np.array([1, 0, 0]))
        
        # Modify the right vertical wire to have a gap for the resistor
        wire_right_top = Line(
            start=np.array([1, 0.4, 0]),
            end=np.array([1, 1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_right_bottom = Line(
            start=np.array([1, -0.4, 0]),
            end=np.array([1, -1, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        # Replace the continuous right wire with two segments and a resistor
        self.play(
            Transform(wire_right_vertical, VGroup(wire_right_top, wire_right_bottom)),
            FadeIn(resistor_symbol)
        )
        
        # Label the resistor with proper notation
        resistor_label = TexText(r"$R_{\text{resistor}}$", font_size=24, color=WHITE)
        resistor_label.next_to(resistor_symbol, RIGHT, buff=0.1)
        resistor_label.set_color(PURPLE)
        
        self.play(FadeInByLetter(resistor_label))
        self.wait(1)
        
        # === PART 14: UPDATE RESISTANCE VALUES ===
        
        # Fade out copper resistance and add higher resistor value
        self.play(FadeOut(resistance_text))
        
        resistor_resistance_text = TexText("$R_{\\text{resistor}} = 10$ $\\Omega$", font_size=24, color=WHITE)
        resistor_resistance_text.move_to(resistance_text.get_center())
        resistor_resistance_text[0:9].set_color(PURPLE)  # "R_resistor"
        
        self.play(FadeInByLetter(resistor_resistance_text))
        self.wait(6)
        
        # === PART 15: SHOW TOTAL RESISTANCE CALCULATION ===
        
        # Total resistance explanation
        total_resistance_text = TexText("$R_{\\text{total}} = R_1 + R_2 + R_{\\text{internal}} + R_{\\text{resistor}}$", font_size=20, color=WHITE)
        total_resistance_text.next_to(resistor_resistance_text, DOWN, buff=0.3)
        total_resistance_text[0:6].set_color(PURPLE)   # R_total
        total_resistance_text[7:9].set_color(ORANGE)  # r₁
        total_resistance_text[10:12].set_color(ORANGE)  # r₂
        total_resistance_text[13:22].set_color(TEAL) # R_resistor
        total_resistance_text[23:32].set_color(PURPLE) # R_resistor
        
        # self.wait(1)
        
        # Briefly label wires on circuit
        wire1_label = TexText("$R_1$", font_size=22, color=ORANGE).set_color(ORANGE)
        wire1_label.next_to(wire_top_horizontal, DOWN, buff=0.1)
        
        wire2_label = TexText("$R_2$", font_size=22, color=ORANGE).set_color(ORANGE)
        wire2_label.next_to(wire_bottom_horizontal, UP, buff=0.1)

        wire3_label = TexText(r"$R_{\text{internal}}$", font_size=22, color=ORANGE).set_color(TEAL)
        wire3_label.next_to(circuit_battery, RIGHT, buff=0.1).shift(0.3*DOWN)

        
        self.play(FadeIn(wire1_label), FadeIn(wire2_label),FadeIn(wire3_label))
        self.wait(11)
        self.play(FadeInByLetter(total_resistance_text))
        self.wait(3)
        self.play(FadeOut(wire1_label), FadeOut(wire2_label),FadeOut(wire3_label))
        self.wait(5)
        # Show R_resistor >> r₁, r₂
        dominance_text = TexText(r"$R_{\text{resistor}} \gg R_1, R_2, R_{\text{internal}}$", font_size=20, color=WHITE)
        dominance_text.next_to(total_resistance_text, DOWN, buff=0.2)
        dominance_text[0:9].set_color(PURPLE)  # R_resistor
        dominance_text[10:12].set_color(ORANGE)  # r₁
        dominance_text[13:15].set_color(ORANGE)  # r₂
        dominance_text[16:25].set_color(TEAL)  # r₂
        self.play(FadeIn(dominance_text))
        self.wait(11)
        
        # Transform to approximation
        approx_text = TexText(r"$R_{\text{total}} \approx R_{\text{resistor}}$", font_size=20, color=WHITE)
        approx_text.move_to(total_resistance_text.get_center())
        approx_text[0:6].set_color(PURPLE)   # R_total
        approx_text[7:16].set_color(PURPLE) # R_resistor
        
        self.play(
            Transform(total_resistance_text, approx_text),
            FadeOutByLetter(dominance_text)
        )
        self.wait(4)
        
        # === PART 16: DRAW NEW I-V CURVE WITH HIGHER RESISTANCE ===
        
        # Update resistance to the higher value
        total_resistance = 10.021  # Ohms (resistor + wire resistance)
        
        # Create new I-V line for higher resistance
        iv_line_resistor = VMobject()
        iv_line_resistor.set_stroke(BLUE, width=3)
        iv_line_resistor.set_z_index(8)
        
        def update_iv_line_resistor():
            voltage = self.voltage_value.get_value()
            current = voltage / total_resistance
            start_point = axes.coords_to_point(0, 0)
            end_point = axes.coords_to_point(voltage, current)
            iv_line_resistor.set_points_as_corners([start_point, end_point])
        
        def update_electron_speed_resistor():
            voltage = self.voltage_value.get_value()
            current = voltage / total_resistance
            self.current_value.set_value(current)
            # Much more reasonable electron speed
            self.current_drift_multiplier = 0.0 + (current / 2) * 1.0
            # Update marker position
            marker_point = axes.coords_to_point(voltage, current)
            current_marker.move_to(marker_point)
            # Update line
            update_iv_line_resistor()
        
        self.add(iv_line_resistor)
        
        # Animate voltage increase with much shallower gradient
        self.play(
            self.voltage_value.animate.set_value(3),  # Adjusted for new axis range
            UpdateFromFunc(current_marker, lambda m: update_electron_speed_resistor()),
            rate_func=smooth,
            run_time=3
        )
        
        self.wait(3)  # Show much more reasonable electron movement and current
        
        # === PART 17: CLEAN UP ===
        
        # Clean up all electron updaters
        for electron in zoom_electrons:
            electron.clear_updaters()
        
        # Clean up nuclei updaters
        for nucleus in nuclei_group:
            nucleus.clear_updaters()
        
        current_label_initial = TexText(f"$I = {self.current_value.get_value():.1f}$ A", font_size=32, color=WHITE).set_color(RED_A).next_to(main_current_arrow, UP, buff=0.1)
        updated_delta_v_initial = TexText(f"$V = {self.voltage_value.get_value():.1f}$ V", font_size=28).set_color(TEAL).move_to(np.array([-0.2, 0.5, 0]))

        self.add(current_label_initial,updated_delta_v_initial)
        self.remove(current_label,updated_delta_v)



        # Collect all objects to fade out (including GlowDots)
        objects_to_fade = [
            title, circuit_battery, circuit_wires, circuit_plus, circuit_minus, 
            updated_delta_v_initial, point_marker, diagonal_line1, diagonal_line2, 
            zoom_box, scale_text, resistor_symbol, resistor_label,
            current_label_initial, axes, x_label, y_label, current_marker,
            iv_line_resistor, main_current_arrow, copper_wire_text, temp_text,
            resistor_resistance_text, total_resistance_text
        ]

        # Fade out all GlowDots (electrons and nuclei)
        glow_objects = []
        glow_objects.extend(zoom_electrons)
        for nucleus in nuclei_group:
            glow_objects.extend(nucleus)
        
        # UnDrawBorderThenFadeFill everything except GlowDots first
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 02 s.mp3')        
        self.play(
            *[UnDrawBorderThenFadeFill(obj) if hasattr(obj, 'get_stroke_width') and obj.get_stroke_width() > 0 
              else UnDrawBorderThenFadeFill(obj) for obj in objects_to_fade],
            *[FadeOut(glow_obj) for glow_obj in glow_objects],
            run_time=1.5
        )
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.wait(1)


class Ohm5(InteractiveScene):
    def construct(self):
        # === PART 1: TITLE ===
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_6_Ohm/audio/Lecture_6_Ohm_5.mp3')        

        # Create title
        title = TexText("Resistivity", font_size=42).set_color_by_gradient(YELLOW, RED_A)
        title.to_edge(UP, buff=0.5)
        
        self.play(FadeInByLetter(title))
        self.wait(2)
        
        # === PART 2: RECREATE CIRCUIT DIAGRAM WITH RESISTOR ===
        
        # Create vertical circuit diagram battery symbol
        line1 = Line(start=np.array([-0.3, -0.3, 0]), end=np.array([0.3, -0.3, 0]), stroke_width=3, color=WHITE)
        line2 = Line(start=np.array([-0.5, -0.1, 0]), end=np.array([0.5, -0.1, 0]), stroke_width=3, color=WHITE)
        line3 = Line(start=np.array([-0.3, 0.1, 0]), end=np.array([0.3, 0.1, 0]), stroke_width=3, color=WHITE)
        line4 = Line(start=np.array([-0.5, 0.3, 0]), end=np.array([0.5, 0.3, 0]), stroke_width=3, color=WHITE)
        
        connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), stroke_width=2, color=WHITE)
        
        circuit_battery = VGroup(line1, line2, line3, line4, connecting_line)
        circuit_battery.move_to(np.array([-2, 0.5, 0]))
        
        # Create connecting wires for circuit diagram (will adjust with resistor)
        wire_top_from_battery = Line(
            start=np.array([-2, 0.8, 0]),
            end=np.array([-2, 2, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_bottom_from_battery = Line(
            start=np.array([-2, 0.2, 0]),
            end=np.array([-2, -1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_bottom_horizontal = Line(
            start=np.array([-2, -1.5, 0]),
            end=np.array([1, -1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        # Right vertical wires with gap for resistor
        self.resistor_height = ValueTracker(1.2)  # Start with 1.2 height
        
        # Create initial static versions to avoid manim updating bug
        wire_right_top_initial = Line(
            start=np.array([1, 0.6, 0]),  # 1.2/2 = 0.6
            end=np.array([1, 2, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_right_bottom_initial = Line(
            start=np.array([1, -0.6, 0]),  # -1.2/2 = -0.6
            end=np.array([1, -1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_top_horizontal = Line(
            start=np.array([1, 2, 0]),
            end=np.array([-2, 2, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        circuit_wires = VGroup(wire_top_from_battery, wire_bottom_from_battery, wire_bottom_horizontal, 
                              wire_right_top_initial, wire_right_bottom_initial, wire_top_horizontal)
        
        # Add + and - signs to circuit diagram
        circuit_plus = TexText("+", font_size=16, color=RED)
        circuit_plus.next_to(line4, UP, buff=0.1).shift(0.15*RIGHT)
        
        circuit_minus = TexText(r"$-$", font_size=16, color=BLUE)
        circuit_minus.next_to(line1, DOWN, buff=0.1).shift(0.15*RIGHT)
        
        # Create initial static resistor symbol
        self.resistor_width = ValueTracker(0.4)  # Start with 0.4 width
        
        resistor_symbol_initial = Rectangle(
            width=0.4,
            height=1.2,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        ).move_to(np.array([1, 0, 0]))
        
        # Add Delta V symbol (static)
        delta_v_initial = TexText(r"$\Delta V = 3.0$ V", font_size=24, color=TEAL).set_color(TEAL)
        delta_v_initial.move_to(np.array([-0.8, 0.5, 0]))
        
        # Show circuit
        self.play(
            FadeIn(circuit_battery),
            FadeIn(circuit_wires),
            FadeIn(circuit_plus),
            FadeIn(circuit_minus),
            FadeIn(resistor_symbol_initial),
            FadeIn(delta_v_initial)
        )
        self.wait(1)
        
        # === PART 3: CREATE ZOOM BOX AND INSET ===
        
        # Mark a point on the resistor for zoom
        measurement_point = np.array([1, 0.3, 0])
        point_marker = TexText(r"$\times$", font_size=24, color=YELLOW)
        point_marker.move_to(measurement_point)
        point_marker.set_z_index(15)
        
        # Create zoom box on left side
        zoom_box_center = np.array([-4.5, 0, 0])
        zoom_box = Rectangle(
            width=4, height=4,
            stroke_color=YELLOW,
            stroke_width=3,
            fill_opacity=0
        )
        zoom_box.move_to(zoom_box_center)
        
        # Diagonal lines to zoom box
        diagonal_line1 = Line(
            start=measurement_point,
            end=zoom_box.get_corner(DR),
            stroke_color=YELLOW,
            stroke_width=2
        )
        
        diagonal_line2 = Line(
            start=measurement_point,
            end=zoom_box.get_corner(UR),
            stroke_color=YELLOW,
            stroke_width=2
        )
        
        # Add "Not to scale" text
        scale_text = TexText(r"Not to scale", font_size=20, color=WHITE)
        scale_text.next_to(zoom_box, DOWN, buff=0.2)
        
        self.play(FadeIn(point_marker))
        self.wait(0.5)
        
        self.play(
            ShowCreation(diagonal_line1),
            ShowCreation(diagonal_line2),
            ShowCreation(zoom_box)
        )
        self.wait(0.5)
        
        self.play(FadeInByLetter(scale_text))
        self.wait(0.5)
        
        # === PART 4: CREATE ZOOMED-IN CONDUCTOR WITH ELECTRONS ===
        
        # Create nuclei functions
        def create_nucleus():
            nucleus_core = GlowDot(radius=0.08, color=RED_C, glow_factor=1.5)
            proton1 = GlowDot(radius=0.03, color=RED_C, glow_factor=1.2).shift(0.04*UP + 0.02*LEFT)
            proton2 = GlowDot(radius=0.03, color=RED_C, glow_factor=1.2).shift(0.04*DOWN + 0.02*RIGHT)
            neutron1 = GlowDot(radius=0.03, color=GREEN_C, glow_factor=1.2).shift(0.02*UP + 0.04*RIGHT)
            neutron2 = GlowDot(radius=0.03, color=GREEN_C, glow_factor=1.2).shift(0.04*DOWN + 0.02*LEFT)
            return Group(nucleus_core, proton1, proton2, neutron1, neutron2)
        
        # Create fixed nuclei in lattice
        nuclei_group = Group()
        nucleus_rows = 9
        nucleus_cols = 7
        nucleus_spacing_x = 0.5
        nucleus_spacing_y = 0.4
        
        for i in range(nucleus_rows):
            for j in range(nucleus_cols):
                nucleus = create_nucleus()
                x_pos = zoom_box_center[0] + (j - nucleus_cols/2 + 0.5) * nucleus_spacing_x
                y_pos = zoom_box_center[1] + (i - nucleus_rows/2 + 0.5) * nucleus_spacing_y
                nucleus.move_to(np.array([x_pos, y_pos, 0]))
                nucleus.set_z_index(12)
                nuclei_group.add(nucleus)
        
        # Create electrons in zoom box
        zoom_electrons = []
        num_zoom_electrons = 35
        
        conductor_left_x = zoom_box.get_left()[0] + 0.2
        conductor_right_x = zoom_box.get_right()[0] - 0.2
        conductor_top_y = zoom_box.get_top()[1] - 0.2
        conductor_bottom_y = zoom_box.get_bottom()[1] + 0.2
        
        for i in range(num_zoom_electrons):
            electron = GlowDot(radius=0.06, color=BLUE_C, glow_factor=1.8)
            x_pos = np.random.uniform(conductor_left_x, conductor_right_x)
            y_pos = np.random.uniform(conductor_bottom_y, conductor_top_y)
            electron.move_to(np.array([x_pos, y_pos, 0]))
            electron.set_z_index(15)
            zoom_electrons.append(electron)
        
        # Show conductor and particles
        self.play(
            FadeIn(nuclei_group),
            *[FadeIn(electron) for electron in zoom_electrons]
        )
        
        # Add thermal vibration to nuclei
        def create_realistic_vibrating_updater(nucleus, amplitude=0.003):
            original_pos = nucleus.get_center()
            freq_x = 8 + 4 * np.random.random()
            freq_y = 8 + 4 * np.random.random()
            phase_x = 2 * PI * np.random.random()
            phase_y = 2 * PI * np.random.random()
            
            def vibrate(mob, dt):
                current_time = self.time
                vibration = amplitude * np.array([
                    np.sin(freq_x * current_time + phase_x),
                    np.sin(freq_y * current_time + phase_y),
                    0
                ])
                mob.move_to(original_pos + vibration)
            return vibrate
        
        for nucleus in nuclei_group:
            nucleus.add_updater(create_realistic_vibrating_updater(nucleus, amplitude=0.003))
        
        # === PART 5: ADD DIMENSIONAL MEASUREMENTS ===
        
        # Length measurement (vertical) - static initially
        length_line_initial = DashedLine(
            start=np.array([0.6, -self.resistor_height.get_value()/2, 0]),
            end=np.array([0.6, self.resistor_height.get_value()/2, 0]),
            stroke_color=GREEN,
            stroke_width=2
        )
        
        length_brace_initial = Brace(
            Line(
                start=np.array([0.6, -self.resistor_height.get_value()/2, 0]),
                end=np.array([0.6, self.resistor_height.get_value()/2, 0])
            ),
            LEFT,
            buff=0.1
        ).set_color(GREEN)
        
        # Initial length value
        self.length_value = ValueTracker(1.0)  # cm
        
        length_label_initial = TexText(
            f"$L = {self.length_value.get_value():.1f}$ cm", 
            font_size=20, 
            color=GREEN
        ).next_to(length_brace_initial, LEFT, buff=0.1).set_color(GREEN)
        
        # Area measurement (horizontal) - static initially
        area_line_initial = DashedLine(
            start=np.array([1 - self.resistor_width.get_value()/2, -0.8, 0]),
            end=np.array([1 + self.resistor_width.get_value()/2, -0.8, 0]),
            stroke_color=BLUE,
            stroke_width=2
        )
        
        area_brace_initial = Brace(
            Line(
                start=np.array([1 - self.resistor_width.get_value()/2, -0.8, 0]),
                end=np.array([1 + self.resistor_width.get_value()/2, -0.8, 0])
            ),
            DOWN,
            buff=0.1
        ).set_color(BLUE)
        
        # Initial area value
        self.area_value = ValueTracker(0.1)  # cm²
        
        area_label_initial = TexText(
            f"$A = {self.area_value.get_value():.1f}$ cm²", 
            font_size=20, 
            color=BLUE
        ).next_to(area_brace_initial, DOWN, buff=0.1).set_color(BLUE)
        self.wait(3.5)
        self.play(
            ShowCreation(length_line_initial),
            ShowCreation(length_brace_initial),
            FadeIn(length_label_initial)
        )
        self.wait(0.5)
        
        self.play(
            ShowCreation(area_line_initial),
            ShowCreation(area_brace_initial),
            FadeIn(area_label_initial)
        )
        self.wait(1)
        
        # Now create updating versions
        length_line = always_redraw(lambda: DashedLine(
            start=np.array([0.6, -self.resistor_height.get_value()/2, 0]),
            end=np.array([0.6, self.resistor_height.get_value()/2, 0]),
            stroke_color=GREEN,
            stroke_width=2
        ))
        
        length_brace = always_redraw(lambda: Brace(
            Line(
                start=np.array([0.6, -self.resistor_height.get_value()/2, 0]),
                end=np.array([0.6, self.resistor_height.get_value()/2, 0])
            ),
            LEFT,
            buff=0.1
        ).set_color(GREEN))
        
        length_label = always_redraw(lambda: TexText(
            f"$L = {self.length_value.get_value():.1f}$ cm", 
            font_size=20, 
            color=GREEN
        ).set_color(GREEN).next_to(length_brace, LEFT, buff=0.1))
        
        area_line = always_redraw(lambda: DashedLine(
            start=np.array([1 - self.resistor_width.get_value()/2, -0.8, 0]),
            end=np.array([1 + self.resistor_width.get_value()/2, -0.8, 0]),
            stroke_color=BLUE,
            stroke_width=2
        ))
        
        area_brace = always_redraw(lambda: Brace(
            Line(
                start=np.array([1 - self.resistor_width.get_value()/2, -0.8, 0]),
                end=np.array([1 + self.resistor_width.get_value()/2, -0.8, 0])
            ),
            DOWN,
            buff=0.1
        ).set_color(BLUE))
        
        area_label = always_redraw(lambda: TexText(
            f"$A = {self.area_value.get_value():.1f}$ cm²", 
            font_size=20, 
            color=BLUE
        ).next_to(area_brace, DOWN, buff=0.1).set_color(BLUE))
        
        # Create updating versions of resistor and wires
        resistor_symbol = always_redraw(lambda: Rectangle(
            width=self.resistor_width.get_value(),
            height=self.resistor_height.get_value(),
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        ).move_to(np.array([1, 0, 0])))
        
        wire_right_top = always_redraw(lambda: Line(
            start=np.array([1, self.resistor_height.get_value()/2, 0]),
            end=np.array([1, 2, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        ))
        
        wire_right_bottom = always_redraw(lambda: Line(
            start=np.array([1, -self.resistor_height.get_value()/2, 0]),
            end=np.array([1, -1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        ))
        
        # Replace with updating versions
        self.add(length_line, length_brace, length_label, area_line, area_brace, area_label,
                resistor_symbol, wire_right_top, wire_right_bottom)
        self.remove(length_line_initial, length_brace_initial, length_label_initial, 
                   area_line_initial, area_brace_initial, area_label_initial,
                   resistor_symbol_initial, wire_right_top_initial, wire_right_bottom_initial)
        
        
        # === PART 6: SET UP PHYSICS CALCULATIONS ===
        
        # Material properties (realistic resistor material - carbon composite)
        resistivity = 5e-3  # Ω⋅m for carbon composite resistor
        voltage = 3.0  # V
        
        # Current calculation and display - static initially
        self.current_value = ValueTracker(0)
        self.resistance_value = ValueTracker(0)
        
        current_arrow = Arrow(
            start=np.array([-0.5, 2.5, 0]),
            end=np.array([0.5, 2.5, 0]),
            stroke_width=3,
            color=RED_A
        ).set_color(RED_A)
        
        current_label_initial = TexText(
            f"$I = {self.current_value.get_value():.2f}$ A", 
            font_size=24, 
            color=RED_A
        ).next_to(current_arrow, UP, buff=0.1).set_color(RED_A)
        
        # Resistance display below circuit
        resistance_label_initial = TexText(
            f"$R_{{\\text{{circuit}}}} = {self.resistance_value.get_value():.1f}$ $\\Omega$", 
            font_size=24, 
            color=PURPLE
        ).move_to(np.array([0, -2.2, 0])).set_color(PURPLE)
        
        self.play(DrawBorderThenFill(current_arrow), FadeIn(current_label_initial))
        self.play(FadeIn(resistance_label_initial))
        self.wait(1)
        
        # Create updating versions
        current_label = always_redraw(lambda: TexText(
            f"$I = {self.current_value.get_value():.2f}$ A", 
            font_size=24, 
            color=RED_A
        ).set_color(RED_A).next_to(current_arrow, UP, buff=0.1))
        
        resistance_label = always_redraw(lambda: TexText(
            f"$R_{{\\text{{circuit}}}} = {self.resistance_value.get_value():.1f}$ $\\Omega$", 
            font_size=24, 
            color=PURPLE
        ).set_color(PURPLE).move_to(np.array([0, -2.2, 0])))
        
        # Replace with updating versions
        self.add(current_label, resistance_label)
        self.remove(current_label_initial, resistance_label_initial)
        
        # === PART 7: SET UP ELECTRON DRIFT ANIMATION ===
        
        self.base_drift_speed = 0.5  # Positive for upward drift (resistor view)
        self.current_drift_multiplier = 0.0
        random_strength = 0.2
        
        def create_zoom_electron_updater(electron_mob):
            def electron_updater(mob, dt):
                current_pos = mob.get_center()
                
                # Drift component (upward for resistor inset)
                drift_dy = self.base_drift_speed * self.current_drift_multiplier * dt
                
                # Random walk component
                random_dx = random_strength * dt * (np.random.random() - 0.5)
                random_dy = random_strength * dt * (np.random.random() - 0.5)
                
                new_x = current_pos[0] + random_dx
                new_y = current_pos[1] + drift_dy + random_dy
                
                # Wrap around vertically
                if new_y > conductor_top_y:
                    new_y = conductor_bottom_y + (new_y - conductor_top_y)
                elif new_y < conductor_bottom_y:
                    new_y = conductor_top_y + (new_y - conductor_bottom_y)
                
                # Keep within horizontal boundaries
                if new_x > conductor_right_x:
                    new_x = conductor_right_x - 0.05
                elif new_x < conductor_left_x:
                    new_x = conductor_left_x + 0.05
                
                mob.move_to(np.array([new_x, new_y, 0]))
            
            return electron_updater
        
        # Add updaters to electrons
        for electron in zoom_electrons:
            electron.add_updater(create_zoom_electron_updater(electron))
        
        # Function to update all physics
        def update_physics():
            length_m = self.length_value.get_value() / 100  # Convert cm to m
            area_m2 = self.area_value.get_value() / 10000   # Convert cm² to m²
            resistance = resistivity * length_m / area_m2
            current = voltage / resistance
            self.current_value.set_value(current)
            self.resistance_value.set_value(resistance)
            # Update electron drift speed (halved for 5 Ohm resistance)
            self.current_drift_multiplier = current * 2.5  # Scale for visibility, half speed for resistance
            
            # Update resistor dimensions
            # Scale height with length (visual representation)
            height_scale = self.length_value.get_value() / 1.0  # Relative to initial 1cm
            self.resistor_height.set_value(1.2 * height_scale)
            
            # Scale width with area (visual representation) 
            width_scale = np.sqrt(self.area_value.get_value() / 0.1)  # Relative to initial 0.1cm²
            self.resistor_width.set_value(0.4 * width_scale)
        
        # Initial update
        update_physics()
        # self.wait(1)
        
        # === PART 8: VARY LENGTH ===
        
        # Increase length
        self.play(
            self.length_value.animate.set_value(2.0),
            UpdateFromFunc(VGroup(), lambda v: update_physics()),
            run_time=3
        )
        self.wait(4)
        
        # Return length to original
        self.play(
            self.length_value.animate.set_value(1.0),
            UpdateFromFunc(VGroup(), lambda v: update_physics()),
            run_time=2
        )
        self.wait(3)
        
        # === PART 9: VARY AREA ===
        
        self.play(
            self.area_value.animate.set_value(0.3),
            UpdateFromFunc(VGroup(), lambda v: update_physics()),
            run_time=3
        )
        self.wait(6.5)
        
        self.play(
            self.area_value.animate.set_value(0.05),
            UpdateFromFunc(VGroup(), lambda v: update_physics()),
            run_time=3
        )
        self.wait(1)
        
        # Return to original area
        self.play(
            self.area_value.animate.set_value(0.1),
            UpdateFromFunc(VGroup(), lambda v: update_physics()),
            run_time=1
        )
        self.wait(1)
        
        # === PART 10: WRITE PROPORTIONALITY RELATIONSHIPS ===
        
        # Below the circuit
        r_prop_l = TexText("$R \\propto L$", font_size=28, color=WHITE)
        r_prop_l.move_to(np.array([0, -2.7, 0]))
        r_prop_l[0].set_color(PURPLE)  # R
        r_prop_l[2].set_color(GREEN)   # L
        
        r_prop_a = TexText("$R \\propto \\frac{1}{A}$", font_size=28, color=WHITE)
        r_prop_a.next_to(r_prop_l, DOWN, buff=0.2)
        r_prop_a[0].set_color(PURPLE)  # R
        r_prop_a[4].set_color(BLUE)    # A
        
        resistivity_text = TexText("resistivity $\\rho$", font_size=28, color=WHITE)
        resistivity_text.next_to(r_prop_a, DOWN, buff=0.2)
        # resistivity_text[1].set_color(YELLOW)  # ρ
        
        self.play(FadeIn(r_prop_l))
        self.wait(1)
        self.play(FadeIn(r_prop_a))
        self.wait(4.5)
        self.play(FadeIn(resistivity_text))
        self.wait(5)
        
        # === PART 11: MOVE TO RIGHT SIDE AND COMBINE ===
        
        # Move to right side, centered
        right_side_group = VGroup(r_prop_l, r_prop_a, resistivity_text)
        target_position = np.array([4.5, 1.5, 0])
        
        self.play(
            right_side_group.animate.arrange(DOWN, buff=0.3).move_to(target_position),
            run_time=2
        )
        self.wait(1)
        
        # Combine proportionalities
        combined_prop = TexText("$R \\propto \\frac{L}{A}$", font_size=28, color=WHITE)
        combined_prop[0].set_color(PURPLE)  # R
        combined_prop[2].set_color(GREEN)   # L
        combined_prop[4].set_color(BLUE)    # A
        combined_prop.move_to(r_prop_l.get_center())
        
        self.play(
            ReplacementTransform(VGroup(r_prop_l, r_prop_a), combined_prop),
            run_time=2
        )
        self.wait(5)
        
        # Transform to full equation
        resistance_equation = TexText("$R = \\rho \\frac{L}{A}$", font_size=28, color=WHITE)
        resistance_equation[0].set_color(PURPLE)  # R
        # resistance_equation[2].set_color(YELLOW) # ρ
        resistance_equation[3].set_color(GREEN)  # L
        resistance_equation[5].set_color(BLUE)   # A
        resistance_equation.move_to(combined_prop.get_center())
        
        self.play(
            ReplacementTransform(combined_prop, resistance_equation),
            run_time=2
        )
        self.wait(4)
        
        # === PART 12: ADD DEFINITIONS AND UNITS WITH HEADINGS ===
        
        # Resistivity heading
        resistivity_heading = TexText("\\underline{Resistivity}", font_size=24, color=WHITE)
        resistivity_heading.next_to(resistance_equation, DOWN, buff=0.4)
        
        # Transform resistivity text
        resistivity_definition = TexText(
            "resistivity $\\rho$: resistance independent\\\\of component dimensions", 
            font_size=20, color=WHITE
        )
        # resistivity_definition[1].set_color(YELLOW)  # ρ
        resistivity_definition.next_to(resistivity_heading, DOWN, buff=0.2)
        
        self.play(FadeInByLetter(resistivity_heading))
        self.play(ReplacementTransform(resistivity_text, resistivity_definition))
        self.wait(9)
        
        # Units of resistivity
        rho_units = TexText("Units: $\\Omega$ m", font_size=20, color=WHITE)
        rho_units.next_to(resistivity_definition, DOWN, buff=0.2)
        
        self.play(FadeInByLetter(rho_units))
        self.wait(5)
        
        # Conductance heading
        conductance_heading = TexText("\\underline{Conductance}", font_size=24, color=WHITE)
        conductance_heading.next_to(rho_units, DOWN, buff=0.4)
        
        # Conductance
        conductance_eq = TexText("$G = \\frac{1}{R}$", font_size=28, color=WHITE)
        # conductance_eq[0].set_color(ORANGE)  # G
        conductance_eq[4].set_color(PURPLE) # R
        conductance_eq.next_to(conductance_heading, DOWN, buff=0.2)
        self.play(FadeInByLetter(conductance_heading))
        self.wait(1.5)
        self.play(FadeInByLetter(conductance_eq))
        self.wait(7)
        
        # Conductance units
        g_units = TexText("Units: Siemens S $\\equiv \\Omega^{-1}$", font_size=20, color=WHITE)
        g_units.next_to(conductance_eq, DOWN, buff=0.2)
        
        self.play(FadeInByLetter(g_units))
        self.wait(5)
        
        # Conductivity heading
        conductivity_heading = TexText("\\underline{Conductivity}", font_size=24, color=WHITE)
        conductivity_heading.next_to(g_units, DOWN, buff=0.4)
        
        # Conductivity
        conductivity_eq = TexText("$\\sigma = \\frac{1}{\\rho}$", font_size=28, color=WHITE)
        # conductivity_eq[0].set_color(TEAL)    # σ
        # conductivity_eq[3].set_color(YELLOW)  # ρ
        conductivity_eq.next_to(conductivity_heading, DOWN, buff=0.2)
        
        self.play(FadeInByLetter(conductivity_heading))
        self.play(FadeInByLetter(conductivity_eq))
        self.wait(8)
        
        # Conductance in terms of conductivity
        g_sigma_eq = TexText("$G = \\sigma \\frac{A}{L}$", font_size=28, color=WHITE)
        # g_sigma_eq[0].set_color(ORANGE)  # G
        # g_sigma_eq[2].set_color(TEAL)   # σ
        g_sigma_eq[3].set_color(BLUE)   # A
        g_sigma_eq[5].set_color(GREEN)  # L
        g_sigma_eq.next_to(conductivity_eq, DOWN, buff=0.2)
        
        self.play(FadeInByLetter(g_sigma_eq))
        self.wait(6.5)
        
        # Conductivity units
        sigma_units = TexText("Units of $\\sigma$: $\\frac{\\text{Siemens S}}{\\text{meter m}}$", font_size=20, color=WHITE)
        # sigma_units[2].set_color(TEAL)  # σ
        sigma_units.next_to(g_sigma_eq, DOWN, buff=0.2)
        
        self.play(FadeInByLetter(sigma_units))
        self.wait(2.5)
        
        # === PART 13: ADD SURROUNDING RECTANGLE ===
        
        # Get all equation objects
        equation_objects = VGroup(
            resistance_equation, resistivity_heading, resistivity_definition, rho_units,
            conductance_heading, conductance_eq, g_units, 
            conductivity_heading, conductivity_eq, g_sigma_eq, sigma_units
        )
        
        # Create surrounding rectangle
        equation_rect = SurroundingRectangle(
            equation_objects,
            buff=0.3,
            stroke_color=WHITE,
            stroke_width=2,
            fill_opacity=0.05,
            fill_color=WHITE
        )
        
        self.play(ShowCreation(equation_rect))
        self.wait(18.5)
        
        # === PART 14: CLEAN UP ===
        
        # Clean up all updaters and replace with static versions for fade out
        for electron in zoom_electrons:
            electron.clear_updaters()
        
        for nucleus in nuclei_group:
            nucleus.clear_updaters()
        
        # Create final static versions of updating objects
        length_line_final = DashedLine(
            start=np.array([0.6, -self.resistor_height.get_value()/2, 0]),
            end=np.array([0.6, self.resistor_height.get_value()/2, 0]),
            stroke_color=GREEN,
            stroke_width=2
        )
        
        length_brace_final = Brace(
            Line(
                start=np.array([0.6, -self.resistor_height.get_value()/2, 0]),
                end=np.array([0.6, self.resistor_height.get_value()/2, 0])
            ),
            LEFT,
            buff=0.1
        ).set_color(GREEN)
        
        length_label_final = TexText(
            f"$L = {self.length_value.get_value():.1f}$ cm", 
            font_size=20, 
            color=GREEN
        ).next_to(length_brace_final, LEFT, buff=0.1)
        
        area_line_final = DashedLine(
            start=np.array([1 - self.resistor_width.get_value()/2, -0.8, 0]),
            end=np.array([1 + self.resistor_width.get_value()/2, -0.8, 0]),
            stroke_color=BLUE,
            stroke_width=2
        )
        
        area_brace_final = Brace(
            Line(
                start=np.array([1 - self.resistor_width.get_value()/2, -0.8, 0]),
                end=np.array([1 + self.resistor_width.get_value()/2, -0.8, 0])
            ),
            DOWN,
            buff=0.1
        ).set_color(BLUE)
        
        area_label_final = TexText(
            f"$A = {self.area_value.get_value():.1f}$ cm²", 
            font_size=20, 
            color=BLUE
        ).next_to(area_brace_final, DOWN, buff=0.1)
        
        resistor_symbol_final = Rectangle(
            width=self.resistor_width.get_value(),
            height=self.resistor_height.get_value(),
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        ).move_to(np.array([1, 0, 0]))
        
        wire_right_top_final = Line(
            start=np.array([1, self.resistor_height.get_value()/2, 0]),
            end=np.array([1, 2, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_right_bottom_final = Line(
            start=np.array([1, -self.resistor_height.get_value()/2, 0]),
            end=np.array([1, -1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        current_label_final = TexText(
            f"$I = {self.current_value.get_value():.2f}$ A", 
            font_size=24, 
            color=RED_A
        ).next_to(current_arrow, UP, buff=0.1)
        
        resistance_label_final = TexText(
            f"$R_{{\\text{{circuit}}}} = {self.resistance_value.get_value():.1f}$ $\\Omega$", 
            font_size=24, 
            color=PURPLE
        ).move_to(np.array([0, -2.2, 0]))
        
        # Replace updating objects with final static versions
        self.add(length_line_final, length_brace_final, length_label_final,
                area_line_final, area_brace_final, area_label_final,
                resistor_symbol_final, wire_right_top_final, wire_right_bottom_final,
                current_label_final, resistance_label_final)
        
        self.remove(length_line, length_brace, length_label,
                   area_line, area_brace, area_label,
                   resistor_symbol, wire_right_top, wire_right_bottom,
                   current_label, resistance_label)
        
        # Collect all objects to fade out
        objects_to_fade = [
            title, circuit_battery, wire_top_from_battery, wire_bottom_from_battery, 
            wire_bottom_horizontal, wire_top_horizontal, 
            circuit_plus, circuit_minus, resistor_symbol_final, delta_v_initial, 
            point_marker, diagonal_line1, diagonal_line2, zoom_box, scale_text, 
            length_line_final, length_brace_final, length_label_final,
            area_line_final, area_brace_final, area_label_final, current_arrow, current_label_final,
            resistance_label_final, wire_right_top_final, wire_right_bottom_final,
            resistance_equation, resistivity_heading, resistivity_definition, rho_units,
            conductance_heading, conductance_eq, g_units, 
            conductivity_heading, conductivity_eq, g_sigma_eq, sigma_units,
            equation_rect
        ]
        
        # Fade out all GlowDots
        glow_objects = []
        glow_objects.extend(zoom_electrons)
        for nucleus in nuclei_group:
            glow_objects.extend(nucleus)
        
        self.play(
            *[UnDrawBorderThenFadeFill(obj) if hasattr(obj, 'get_stroke_width') and obj.get_stroke_width() > 0 
              else UnDrawBorderThenFadeFill(obj) for obj in objects_to_fade],
            *[FadeOut(glow_obj) for glow_obj in glow_objects],
            run_time=2
        )
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.wait(1)



class Ohm6 (InteractiveScene):
    def construct(self):
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_6_Ohm/audio/Lecture_6_Ohm_6.mp3')        

        # Add audio file (adjust path as needed)
        # self.add_sound(sound_file = '/path/to/your/audio/file.mp3')
        
        # Transform title to summary
        summary_title = TexText("Summary", font_size=48, color=WHITE).to_edge(UP, buff=0.5)
        summary_title.set_color_by_gradient(YELLOW, GOLD)
        
        self.play(FadeInByLetter(summary_title))
        self.wait(2.5)
        
        # First bullet point - Current definition  
        bullet1 = TexText(
            r"1. In series circuits, current is constant: $I = \frac{\Delta Q}{\Delta t}$ or $I = -nev_dA$", 
            font_size=30
        )
        bullet1[19:26].set_color(RED_A)  # "current"
        bullet1[37].set_color(RED_A)  # "I"
        bullet1[39:41].set_color(GOLD)   # "ΔQ" 
        bullet1[42:44].set_color(PURPLE_A) # "Δt"
        bullet1[46].set_color(RED_A)     # "I"
        bullet1[53].set_color(BLUE)     # "I"

        # bullet1[55].set_color(WHITE)     # "n"
        # bullet1[56].set_color(BLUE_C)    # "e"
        # bullet1[57:59].set_color(YELLOW) # "v_d"
        # bullet1[59].set_color(GREEN)     # "A"
        bullet1.next_to(summary_title, DOWN, buff=0.7).to_edge(LEFT, buff=1)
        
        bullet1_part2 = TexText(
            r"2. Drift velocity depends on cross-sectional area when current is fixed.", 
            font_size=30
        )
        # bullet1_part2[2:16].set_color(YELLOW)  # "Drift velocity"
        # bullet1_part2[27:52].set_color(GREEN)  # "cross-sectional area"
        bullet1_part2[47:54].set_color(RED_A)  # "current"
        bullet1_part2[24:43].set_color(BLUE)  # "current"
        bullet1_part2.next_to(bullet1, DOWN, buff=0.4).align_to(bullet1, LEFT)
        
        self.play(FadeInByLetter(bullet1))
        self.wait(15)
        self.play(FadeInByLetter(bullet1_part2))
        self.wait(8.5)
        
        # Second bullet point - Resistance definition
        bullet2 = TexText(
            r"3. Resistance measures how easily electrons pass through: $R = \frac{dV}{dI}$ (general), $R = \frac{V}{I}$ (Ohm's law).", 
            font_size=30
        )
        bullet2[2:12].set_color(PURPLE)   # "Resistance"
        # bullet2[30:39].set_color(BLUE_C)  # "electrons"
        bullet2[50].set_color(PURPLE)     # "R"
        bullet2[52:54].set_color(TEAL)    # "dV"
        bullet2[55:57].set_color(RED_A)   # "dI"
        bullet2[67].set_color(PURPLE)     # "R"
        bullet2[69].set_color(TEAL)       # "V"
        bullet2[71].set_color(RED_A)      # "I"
        # bullet2[80:89].set_color(GOLD)    # "Ohm's law"
        bullet2.next_to(bullet1_part2, DOWN, buff=0.4).align_to(bullet1, LEFT)
        
        self.play(FadeInByLetter(bullet2))
        self.wait(19)
        
        # Third bullet point - Total resistance and temperature
        bullet3 = TexText(
            r"4. In series: total resistance = sum of component resistances. Resistance varies with temperature.", 
            font_size=30
        )
        bullet3[11:26].set_color(PURPLE)     # "total resistance"
        bullet3[41:52].set_color(PURPLE)     # "component" 
        bullet3[53:63].set_color(PURPLE)     # "resistances"
        bullet3[73:84].set_color(RED)        # "temperature"
        bullet3.next_to(bullet2, DOWN, buff=0.4).align_to(bullet1, LEFT)
        
        self.play(FadeInByLetter(bullet3))
        self.wait(14)
        
        # Fourth bullet point - Resistivity
        bullet4 = TexText(
            r"5. Resistivity: $R = \rho \frac{L}{A}$, where $\rho$ is material resistivity, $L$ is length, $A$ is cross-sectional area.", 
            font_size=30
        )
        # bullet4[2:13].set_color(YELLOW)      # "Resistivity"
        bullet4[14].set_color(PURPLE)        # "R"
        bullet4[17].set_color(GREEN)         # "L"
        bullet4[19].set_color(BLUE)          # "A"
        bullet4[49].set_color(GREEN)         # "L"
        bullet4[52:58].set_color(GREEN)         # "L"
        bullet4[59].set_color(BLUE)          # "A"
        bullet4[62:81].set_color(BLUE)       # "cross-sectional area"
        bullet4.next_to(bullet3, DOWN, buff=0.4).align_to(bullet1, LEFT)
        
        self.play(FadeInByLetter(bullet4))
        self.wait(15.5)
        
        # Fifth bullet point - Conductivity
        bullet5 = TexText(
            r"6. Conductivity $\sigma = \frac{1}{\rho}$ and conductance $G = \frac{1}{R}$ are inverse relationships.", 
            font_size=30
        )
        # bullet5[2:14].set_color(TEAL)        # "Conductivity"
        # bullet5[15].set_color(TEAL)          # "σ"
        # bullet5[19].set_color(YELLOW)        # "ρ"
        # bullet5[25:36].set_color(ORANGE)     # "conductance"
        # bullet5[37].set_color(ORANGE)        # "G"
        bullet5[37].set_color(PURPLE)        # "R"
        bullet5.next_to(bullet4, DOWN, buff=0.4).align_to(bullet1, LEFT)
        
        self.play(FadeInByLetter(bullet5))
        self.wait(8)
        
        # Wait before transitioning to next lecture preview
        self.wait(9.5)
        
        # Enhanced next lecture title
        next_lecture_title = TexText(r"Electrical Energy, Power and Efficiency", font_size=40)
        next_lecture_title.set_color_by_gradient(YELLOW, GOLD)
        next_lecture_title.to_edge(BOTTOM).shift(DOWN*1.75)
        
        next_lecture_label = TexText(r"Next Lecture:", font_size=28)
        next_lecture_label.set_color_by_gradient(YELLOW, GOLD)
        next_lecture_label.next_to(next_lecture_title, UP, aligned_edge=LEFT, buff=0.2)
        
        self.play(FadeInByLetter(next_lecture_label))
        self.wait(1)
        self.play(FadeInByLetter(next_lecture_title))
        self.wait(13.5)
        
        # Final fade out
        self.play(
            FadeOutByLetter(bullet1),
            FadeOutByLetter(bullet1_part2),
            FadeOutByLetter(bullet2),
            FadeOutByLetter(bullet3),
            FadeOutByLetter(bullet4),
            FadeOutByLetter(bullet5),
            FadeOutByLetter(summary_title),
            FadeOutByLetter(next_lecture_label),
            FadeOutByLetter(next_lecture_title)
        )
        self.wait(0.5)



class Thumbnail(InteractiveScene):
    def construct(self):
        # === PART 1: FADE IN CONDUCTING WIRE WITH ELECTRONS AND NUCLEI ===

        # Create the wire - extended to fill screen
        wire_box = Rectangle(
            width=16, height=1.2,
            fill_color=ORANGE, fill_opacity=0.3,
            stroke_color=ORANGE, stroke_width=0
        )
        wire_box.move_to(ORIGIN + 1*UP)  # Shifted up
        wire_box.set_z_index(5)
        
        # Create nuclei function
        def create_nucleus():
            nucleus_core = GlowDot(radius=0.3, color=RED_C, glow_factor=2.0)
            proton1 = GlowDot(radius=0.035, color=RED_C, glow_factor=1.5).shift(0.04*UP + 0.025*LEFT)
            proton2 = GlowDot(radius=0.035, color=RED_C, glow_factor=1.5).shift(0.04*DOWN + 0.025*RIGHT)
            proton3 = GlowDot(radius=0.035, color=RED_C, glow_factor=1.5).shift(0.025*UP + 0.04*RIGHT)
            neutron1 = GlowDot(radius=0.035, color=GREEN_C, glow_factor=1.5).shift(0.04*UP + 0.025*RIGHT)
            neutron2 = GlowDot(radius=0.035, color=GREEN_C, glow_factor=1.5).shift(0.04*DOWN + 0.025*LEFT)
            neutron3 = GlowDot(radius=0.035, color=GREEN_C, glow_factor=1.5).shift(0.025*DOWN + 0.04*LEFT)
            return Group(nucleus_core, proton1, proton2, proton3, neutron1, neutron2, neutron3)
        
        # Create fixed nuclei in a lattice pattern
        nuclei_group = Group()
        nucleus_rows = 2
        nucleus_cols = 15  # Increased for wider wire
        nucleus_spacing_x = 1.0
        nucleus_spacing_y = 0.5
        
        for i in range(nucleus_rows):
            for j in range(nucleus_cols):
                nucleus = create_nucleus()
                x_pos = (j - nucleus_cols/2 + 0.5) * nucleus_spacing_x
                y_pos = (i - nucleus_rows/2 + 0.5) * nucleus_spacing_y + 1*UP[1]  # Shifted up
                nucleus.move_to(np.array([x_pos, y_pos, 0]))
                nucleus.set_z_index(10)
                nuclei_group.add(nucleus)
        
        # Create electrons
        electrons = []
        num_electrons = 30  # Increased for wider wire
        
        # Get wire boundaries
        wire_left = wire_box.get_left()[0] + 0.2
        wire_right = wire_box.get_right()[0] - 0.2
        wire_top = wire_box.get_top()[1] - 0.08
        wire_bottom = wire_box.get_bottom()[1] + 0.08
        
        for i in range(num_electrons):
            electron = GlowDot(radius=0.5, color=BLUE_C, glow_factor=2.0)
            # Random initial positions within the wire
            x_pos = np.random.uniform(wire_left, wire_right)
            y_pos = np.random.uniform(wire_bottom, wire_top)
            electron.move_to(np.array([x_pos, y_pos, 0]))
            electron.set_z_index(15)
            electrons.append(electron)
        
        # Fade in the conducting wire scene
        self.play(
            FadeIn(wire_box),
            FadeIn(nuclei_group),
            *[FadeIn(electron) for electron in electrons]
        )
        not_to_scale_label = TexText("Not to scale", color=WHITE, font_size=20).next_to(wire_top,UP,buff=0.1).shift(3.5*RIGHT)
        self.play(FadeInByLetter(not_to_scale_label))
        # Set up continuous electron drift
        drift_speed = 0.3
        random_strength = 0.4
        
        def create_electron_updater(electron_mob):
            def electron_updater(mob, dt):
                current_pos = mob.get_center()
                
                # Drift component (left to right)
                drift_dx = drift_speed * dt
                
                # Random walk component
                random_dx = random_strength * dt * (np.random.random() - 0.5)
                random_dy = random_strength * dt * (np.random.random() - 0.5)
                
                # Total displacement
                new_x = current_pos[0] + drift_dx + random_dx
                new_y = current_pos[1] + random_dy
                
                # Wrap around horizontally
                if new_x > wire_right:
                    new_x = wire_left + (new_x - wire_right)
                
                # Keep within vertical boundaries
                if new_y > wire_top:
                    new_y = wire_top - 0.03
                elif new_y < wire_bottom:
                    new_y = wire_bottom + 0.03
                
                mob.move_to(np.array([new_x, new_y, 0]))
            
            return electron_updater
        
        # Add updaters to all electrons
        for electron in electrons:
            electron.add_updater(create_electron_updater(electron))
        
        self.wait(5)
        
        # === PART 2: CURRENT ARROW AND FORMULA ===
        
        # Current arrow along the wire - normal sized, just above wire
        current_arrow = Arrow(
            start=np.array([1,0,0]) + 1.8*UP,
            end=np.array([-1,0,0]) + 1.8*UP,
            color=RED_A,
            stroke_width=2
        ).set_color(RED_A)
        current_arrow.set_z_index(20)
        
        # Current formula - color coded
        current_formula = Tex(r"I = \frac{\Delta Q}{\Delta t}", font_size=36, color=WHITE)
        current_formula.next_to(current_arrow, UP, buff=0.3)
        current_formula.set_z_index(20)
        # Color code the formula
        current_formula[0].set_color(RED_A)  # "I"
        current_formula[2:4].set_color(GOLD)                      # "ΔQ"
        current_formula[5:7].set_color(PURPLE_A)                   # "Δt"
        
        self.play(
            DrawBorderThenFill(current_arrow),
            FadeInByLetter(current_formula)
        )
        self.wait(6)
        
        # === PART 3: ELECTRON CHARGE NOTATION ===
        
        # Electron charge text - centered on screen
        charge_text = TexText("Charge of an electron: ", font_size=28, color=WHITE)
        charge_value = Tex("-e", font_size=32, color=BLUE_C)
        charge_group = VGroup(charge_text, charge_value)
        charge_group.arrange(RIGHT, buff=0.1)
        charge_group.move_to(wire_box.get_bottom() + 0.8*DOWN)
        charge_group.set_z_index(20)
        
        self.play(FadeIn(charge_group))
        self.wait(19)
        
        # === PART 4: DRIFT VELOCITY TEXT ===
        
        # First line of text - centered on screen
        drift_text1 = TexText("On average, electrons move at the same velocity,", 
                             font_size=28, color=WHITE)
        drift_text1.next_to(charge_group, DOWN, buff=1.2)
        drift_text1.set_z_index(20)
        
        # Drift velocity label - moved down further
        drift_velocity_label = Tex(r"v_d", font_size=32, color=YELLOW)
        drift_velocity_text = TexText(": drift velocity", font_size=28, color=WHITE)
        drift_velocity_group = VGroup(drift_velocity_label, drift_velocity_text)
        drift_velocity_group.arrange(RIGHT, buff=0.1)
        drift_velocity_group.next_to(drift_text1, DOWN, buff=0.1)
        drift_velocity_group.set_z_index(20)
        
        self.play(FadeInByLetter(drift_text1))
        self.wait(19)
        self.play(FadeInByLetter(drift_velocity_group))
        self.wait(4)
        
        # === PART 5: DIRECTION CLARIFICATION ===
        
        direction_text = TexText("We are only concerned with drift \\\\ in the direction of the wire", 
                               font_size=26, color=WHITE)
        direction_text.next_to(drift_velocity_group, DOWN, buff=0.3)
        direction_text.set_z_index(20)
        
        self.play(FadeInByLetter(direction_text))
        self.wait(8)
        self.play(FadeOutByLetter(direction_text))
        self.wait(1)
        
        # === PART 6: HIGHLIGHT ONE ELECTRON ===
        
        # Pick one electron to highlight
        highlighted_electron = electrons[10]  # Pick one from the middle
        
        # Create red circle around it
        highlight_circle = Circle(radius=0.12, color=RED, stroke_width=3)
        highlight_circle.set_z_index(25)
        
        # Add updater to follow the highlighted electron
        def circle_updater(mob, dt):
            mob.move_to(highlighted_electron.get_center())
        highlight_circle.add_updater(circle_updater)
        
        self.play(DrawBorderThenFill(highlight_circle))
        self.wait(1)
        
        # === PART 6.5: REORGANIZE BEFORE CYLINDER ===
        
        # Fade out "On average..." text
        self.play(FadeOutByLetter(drift_text1))
        
        # Move charge group to left of screen
        self.play(charge_group.animate.scale(0.8).to_edge(LEFT).shift(UP*0.5))
        
        # Move drift velocity group to just below charge group
        self.play(drift_velocity_group.animate.scale(0.8).next_to(charge_group, DOWN, buff=0.2))
        
        # === PART 7: PAUSE SYMBOL AND STOP MOTION ===
        
        # Pause symbol - shifted to the right and filled
        pause_symbol = VGroup(
            Rectangle(height=0.6, width=0.15, fill_color=WHITE, stroke_color=WHITE, fill_opacity=1.0),
            Rectangle(height=0.6, width=0.15, fill_color=WHITE, stroke_color=WHITE, fill_opacity=1.0)
        )
        pause_symbol.arrange(RIGHT, buff=0.1)
        pause_symbol.move_to(current_formula.get_center() + 5*LEFT)
        pause_symbol.set_z_index(25)
        
        self.play(FadeIn(pause_symbol))
        
        # Stop electron motion
        for electron in electrons:
            electron.clear_updaters()
        highlight_circle.clear_updaters()
        
        # self.wait(1)
        
        # === PART 8: 3D CYLINDER AROUND WIRE CHUNK ===
        
        # Create actual 3D hollow cylinder
        cylinder_start_x = highlighted_electron.get_center()[0]
        cylinder_width = 2.0
        cylinder_end_x = cylinder_start_x + cylinder_width
        
        # Create transparent 3D cylinder with visible outline
        cylinder = Cylinder(
            height=cylinder_width,
            radius=0.6,
            axis=RIGHT,
            color=GREEN,
            resolution=(50, 20)
        )
        # Make it transparent by setting opacity to very low
        cylinder.set_opacity(0.5)
        cylinder_center_x = (cylinder_start_x + cylinder_end_x) / 2
        cylinder.move_to([cylinder_center_x, wire_box.get_center()[1], 0])
        cylinder.set_z_index(30)
        
        self.play(FadeIn(cylinder))
        # self.wait(0.5)
        
        # === PART 9: DELTA L MEASUREMENT ===
        
        # Measure line below cylinder
        measure_line = Line(
            start=[cylinder_start_x, wire_box.get_bottom()[1] - 0.4, 0],
            end=[cylinder_end_x, wire_box.get_bottom()[1] - 0.4, 0],
            color=WHITE,
            stroke_width=2
        )
        
        # Measure line end marks
        left_mark = Line(
            start=[cylinder_start_x, wire_box.get_bottom()[1] - 0.35, 0],
            end=[cylinder_start_x, wire_box.get_bottom()[1] - 0.45, 0],
            color=WHITE,
            stroke_width=2
        )
        right_mark = Line(
            start=[cylinder_end_x, wire_box.get_bottom()[1] - 0.35, 0],
            end=[cylinder_end_x, wire_box.get_bottom()[1] - 0.45, 0],
            color=WHITE,
            stroke_width=2
        )
        
        measure_group = VGroup(measure_line, left_mark, right_mark)
        measure_group.set_z_index(25)
        
        # Delta L label
        delta_L_label = Tex(r"\Delta L", font_size=28, color=WHITE)
        delta_L_label.next_to(measure_line, DOWN, buff=0.2)
        delta_L_label.set_z_index(25)
        
        self.play(
            DrawBorderThenFill(measure_group),
            FadeIn(delta_L_label)
        )
        # self.wait(0.5)
        
        # === PART 10: CYLINDER ROTATION AND CROSS-SECTIONAL AREA ===
        
        # Shift cylinder down and rotate (with measure line and label)
        self.play(
            cylinder.animate.shift(0.8*DOWN).rotate(PI/4, axis=UP),
            measure_group.animate.shift(0.8*DOWN).rotate(PI/4, axis=UP),
            delta_L_label.animate.shift(0.8*DOWN).rotate(PI/4, axis=UP)
        )
        
        # Highlight circular face as oval aligned with cylinder end (yellow translucent)
        circular_face = Ellipse(
            width=1.1,
            height=1.3,
            color=YELLOW,
            stroke_width=0,
            fill_color=YELLOW,
            fill_opacity=0.5
        ).set_color(YELLOW)
        # Position and rotate to align with cylinder end
        circular_face.move_to(cylinder.get_left() + 0.4*RIGHT)
        circular_face.rotate(PI/4, axis=UP)
        circular_face.set_z_index(35)
        
        # Cross-sectional area label
        area_label = TexText("Cross-sectional area ", color=WHITE, font_size=26)
        area_A = Tex("A", color=GREEN, font_size=32)
        area_group = VGroup(area_label, area_A)
        area_group.arrange(RIGHT, buff=0.1)
        area_group.next_to(circular_face, LEFT, buff=0.3)
        area_group.set_z_index(35)
        
        self.play(
            DrawBorderThenFill(circular_face),
            FadeIn(area_group)
        )
        self.wait(1)
        
        # Un-highlight circular face
        self.play(FadeOut(circular_face))
        self.wait(0.5)
        
        # === PART 11: VOLUME FORMULA ===
        
        # Highlight whole cylinder with opaque highlight
        cylinder_highlight = cylinder.copy()
        cylinder_highlight.set_color(YELLOW).set_opacity(0.8)
        # cylinder_highlight.set_stroke(color=YELLOW, width=6)
        cylinder_highlight.set_z_index(32)
        self.play(cylinder.animate.set_color(YELLOW))
        # self.play(FadeIn(cylinder_highlight))
        
        # Volume text
        volume_text = TexText("Volume ", font_size=28, color=WHITE)
        delta_V = Tex(r"\Delta V_{\text{wire}}", font_size=32, color=YELLOW)
        volume_group1 = VGroup(volume_text, delta_V)
        volume_group1.arrange(RIGHT, buff=0.1)
        volume_group1.next_to(delta_L_label, DOWN, buff=0.4)
        volume_group1.set_z_index(25)
        
        self.play(FadeIn(volume_group1),run_time=0.5)
        
        # Add equals sign and formula
        equals_sign = Tex("=", font_size=32, color=WHITE)
        A_term = Tex("A", font_size=32, color=GREEN)
        times_sign = Tex(r"\times", font_size=28, color=WHITE)
        delta_L_term = Tex(r"\Delta L", font_size=32, color=WHITE)
        
        volume_formula = VGroup(equals_sign, A_term, times_sign, delta_L_term)
        volume_formula.arrange(RIGHT, buff=0.1)
        volume_formula.next_to(volume_group1, RIGHT, buff=0.1)
        volume_formula.set_z_index(25)
        
        self.play(FadeIn(volume_formula),run_time=0.5)
        # self.wait(1.5)
        
        # Fade out the opaque highlight
        self.play(cylinder.animate.set_color(GREEN),run_time=0.5)
        # self.play(FadeOut(cylinder_highlight))
        # self.wait(0.5)
        
        # === PART 12: SHRINK AND MOVE FORMULAS TO LEFT ===
        
        # Shrink volume formula and move to below drift velocity definition
        volume_complete = VGroup(volume_group1, volume_formula)
        self.play(
            volume_complete.animate.scale(0.8).next_to(drift_velocity_group, DOWN, buff=0.2),run_time=0.5
        )
        Area_text = Tex("A", color=GREEN, font_size=32).move_to(area_A.get_center())
        self.play(ReplacementTransform(area_group,Area_text),run_time=0.5)
        # Return cylinder to original position (with measure line and label)
        self.play(
            cylinder.animate.shift(0.8*UP).rotate(-PI/4, axis=UP),
            Area_text.animate.shift(0.8*UP),
            measure_group.animate.shift(0.8*UP).rotate(-PI/4, axis=UP),
            delta_L_label.animate.shift(0.8*UP).rotate(-PI/4, axis=UP)
        )

        
        # Create the graph
        graph_axes = Axes(
            x_range=[0, 8, 1],
            y_range=[0, 4, 1],
            height=3,
            width=4,
            axis_config={"color": WHITE}
        )
        graph_axes.to_corner(DR)
        
        # Add axis labels
        x_label = Tex("t", font_size=24)
        x_label.next_to(graph_axes.get_x_axis(), DOWN).shift(1.8*RIGHT)
        y_label = Tex("L", font_size=24)
        y_label.next_to(graph_axes.get_y_axis(), LEFT).shift(1.3*UP)
        
        # Draw the graph
        self.play(
            DrawBorderThenFill(graph_axes),
            FadeIn(x_label),
            FadeIn(y_label)
        )
        
        # self.wait(0.5)
        
        # === PART 13: RESUME MOTION WITH GRAPH PLOTTING ===
        
        # Transform pause to play symbol (filled)
        play_symbol = Polygon(
            [0, 0.3, 0], [0.5, 0, 0], [0, -0.3, 0],
            fill_color=WHITE,
            stroke_color=WHITE,
            fill_opacity=1.0
        )
        play_symbol.move_to(pause_symbol.get_center())
        play_symbol.set_z_index(25)
        
        # Start time tracking

        start_time = self.time
        initial_electron_x = highlighted_electron.get_center()[0]
        
        # Create graph line that will be drawn progressively
        graph_line_points = []
        graph_line = VMobject()
        graph_line.set_stroke(YELLOW, width=3)
        graph_line.set_z_index(30)
        
        def update_graph(mob, dt):
            current_time = self.time - start_time
            current_electron_x = highlighted_electron.get_center()[0]
            relative_position = (current_electron_x - initial_electron_x) / cylinder_width * 4  # Scale to graph
            
            # Only start measuring AFTER motion has resumed (small delay to ensure motion started)
            if current_time > 1 and len(graph_line_points) < 250:  # Limit points
                graph_point = graph_axes.coords_to_point(current_time - 1, relative_position)
                graph_line_points.append(graph_point)
                
                if len(graph_line_points) >= 2:
                    mob.set_points_as_corners(graph_line_points)
        
        graph_line.add_updater(update_graph)
        self.add(graph_line)
        self.play(Transform(pause_symbol, play_symbol),run_time=0.5)

        
        # Resume electron motion
        for electron in electrons:
            electron.add_updater(create_electron_updater(electron))
        
        # Resume highlight circle following
        def circle_updater_resumed(mob, dt):
            mob.move_to(highlighted_electron.get_center())
        highlight_circle.add_updater(circle_updater_resumed)
        
        # Wait until highlighted electron reaches cylinder end
        # while highlighted_electron.get_center()[0] < cylinder_end_x - 0.01:
        #     self.wait(0.1)
        #     if self.time - start_time > 8:  # Safety timeout
        #         break
        
        # === PART 14: PAUSE AGAIN AND ADD GRADIENT TRIANGLE ===
        
        # Stop motion again
        for electron in electrons:
            electron.clear_updaters()
        highlight_circle.clear_updaters()
        graph_line.clear_updaters()
        
        # Transform play back to pause (filled)
        pause_symbol_filled = VGroup(
            Rectangle(height=0.6, width=0.15, fill_color=WHITE, stroke_color=WHITE, fill_opacity=1.0),
            Rectangle(height=0.6, width=0.15, fill_color=WHITE, stroke_color=WHITE, fill_opacity=1.0)
        )
        pause_symbol_filled.arrange(RIGHT, buff=0.1)
        pause_symbol_filled.move_to(pause_symbol.get_center())
        pause_symbol_filled.set_z_index(25)
        
        self.play(Transform(pause_symbol, pause_symbol_filled),run_time=0.5)
        
        # Create gradient triangle on the graph (larger)
        if len(graph_line_points) >= 2:
            # Get start and end points of the line (larger span)
            start_point = graph_line_points[0]#len(graph_line_points)//6]
            end_point = graph_line_points[len(graph_line_points)-1]#5*len(graph_line_points)//6]
            
            # Create triangle vertices
            triangle_start = start_point
            triangle_corner = np.array([end_point[0], start_point[1], 0])
            triangle_end = end_point
            
            gradient_triangle = Polygon(
                triangle_start, triangle_corner, triangle_end,
                stroke_color=BLUE,
                fill_color=BLUE,
                fill_opacity=0.3,
                stroke_width=3
            )
            
            # Labels for triangle sides
            delta_t_label = Tex(r"\Delta t", font_size=20, color=BLUE).set_color(PURPLE_A)
            delta_t_label.next_to(
                Line(triangle_start, triangle_corner).get_center(),
                DOWN, buff=0.1
            )
            
            delta_L_graph_label = Tex(r"\Delta L", font_size=20, color=BLUE)
            delta_L_graph_label.next_to(
                Line(triangle_corner, triangle_end).get_center(),
                RIGHT, buff=0.1
            )
            
            self.play(
                DrawBorderThenFill(gradient_triangle),
                FadeIn(delta_t_label),
                FadeIn(delta_L_graph_label)
            )
        
        self.remove(x_label,y_label,delta_L_label,not_to_scale_label,volume_formula,pause_symbol_filled,Area_text,volume_group1,charge_group,drift_velocity_group,current_formula,current_arrow,measure_group,pause_symbol)
        self.remove(graph_axes,graph_line,highlight_circle)
        self.play(cylinder.animate.shift(1*DOWN),*[electron.animate.shift(1*DOWN) for electron in electrons],nuclei_group.animate.shift(1*DOWN),wire_box.animate.shift(1*DOWN))
        ohm_text = TexText(r"Electrical", font_size= 300).shift(2.5*UP)

        ohm_text2 = TexText(r"Resistance", font_size= 300).shift(2.5*DOWN)
        ohm_text3 = TexText(r"$R=$ ?", font_size= 160).shift(3*RIGHT)

        self.add(ohm_text,ohm_text2,ohm_text3)


        self.wait(1)


        