from manimlib import *
from gtts import gTTS
from contextlib import contextmanager
from pydub import AudioSegment
import numpy as np
from matplotlib import cm
import matplotlib.pyplot as plt
import random
from scipy.integrate import odeint


class IntroScene(InteractiveScene):
    def construct(self):

        decipher_text_1 = TexText(r"DECIPHER PHYSICS",font_size=40,color=WHITE).to_edge(DOWN,buff=0.3).set_color(WHITE)
        decipher_text_2 = TexText(r"Weekly physics lectures",font_size=32,color=GREY_C).to_edge(DOWN,buff=0.3).set_color(GREY_C)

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
        self.play(FadeInByLetter(title_text),FadeInByLetter(subtitle_text))
        self.wait(1)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')
        self.play(FadeOut(title_text),FadeOut(subtitle_text),FadeOut(new_path),run_time=1)



class Energy1(InteractiveScene):
    def construct(self):
        # === PART 1: RECREATE CIRCUIT DIAGRAM FROM PREVIOUS LECTURE ===
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_7_Energy/audio/Lecture_7_energy_audacity_1.mp3')        

        # Create vertical circuit diagram battery symbol
        line1 = Line(start=np.array([-0.3, -0.3, 0]), end=np.array([0.3, -0.3, 0]), stroke_width=3, color=WHITE)
        line2 = Line(start=np.array([-0.5, -0.1, 0]), end=np.array([0.5, -0.1, 0]), stroke_width=3, color=WHITE)
        line3 = Line(start=np.array([-0.3, 0.1, 0]), end=np.array([0.3, 0.1, 0]), stroke_width=3, color=WHITE)
        line4 = Line(start=np.array([-0.5, 0.3, 0]), end=np.array([0.5, 0.3, 0]), stroke_width=3, color=WHITE)
        
        connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), stroke_width=2, color=WHITE)
        
        circuit_battery = VGroup(line1, line2, line3, line4, connecting_line)
        circuit_battery.move_to(np.array([-2, 0.5, 0]))
        
        # Create connecting wires for circuit diagram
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
        
        wire_right_top = Line(
            start=np.array([1, 0.6, 0]),
            end=np.array([1, 2, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_right_bottom = Line(
            start=np.array([1, -0.6, 0]),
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
                              wire_right_top, wire_right_bottom, wire_top_horizontal)
        
        # Add + and - signs to circuit diagram
        circuit_plus = TexText("+", font_size=16).set_color(RED)
        circuit_plus.next_to(line4, UP, buff=0.1).shift(0.15*RIGHT)
        
        circuit_minus = TexText(r"$-$", font_size=16).set_color(BLUE)
        circuit_minus.next_to(line1, DOWN, buff=0.1).shift(0.15*RIGHT)
        
        # Create resistor symbol
        resistor_symbol = Rectangle(
            width=0.4,
            height=1.2,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        ).move_to(np.array([1, 0, 0]))
        
        # === PART 2: CREATE ZOOM BOX AND INSET ===
        
        # Mark a point on the resistor for zoom
        measurement_point = np.array([1, 0.3, 0])
        point_marker = TexText(r"$\times$", font_size=24).set_color(YELLOW)
        point_marker.move_to(measurement_point)
        point_marker.set_z_index(15)
        
        # Create zoom box on left side
        zoom_box_center = np.array([-4.5, 0, 0])
        zoom_box = Rectangle(
            width=3.5, height=3.5,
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
        
        # === PART 3: CREATE ZOOMED-IN CONDUCTOR WITH ELECTRONS ===
        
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
        nucleus_rows = 8
        nucleus_cols = 6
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
        num_zoom_electrons = 30
        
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
        
        # === PART 4: ADD THERMAL VIBRATION TO NUCLEI ===
        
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
        
        # === PART 5: SET UP ELECTRON DRIFT ANIMATION ===
        
        base_drift_speed = 0.3
        current_drift_multiplier = 1.5
        random_strength = 0.12
        
        def create_zoom_electron_updater(electron_mob):
            def electron_updater(mob, dt):
                current_pos = mob.get_center()
                
                # Drift component (upward for resistor inset)
                drift_dy = base_drift_speed * current_drift_multiplier * dt
                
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
        
        # === PART 6: FADE IN CIRCUIT DIAGRAM ===
        
        self.play(
            FadeIn(circuit_battery),
            FadeIn(circuit_wires),
            FadeIn(circuit_plus),
            FadeIn(circuit_minus),
            FadeIn(resistor_symbol),
            run_time=0.5
        )
        
        self.play(
            FadeIn(point_marker),
            ShowCreation(diagonal_line1),
            ShowCreation(diagonal_line2),
            ShowCreation(zoom_box),
            FadeIn(nuclei_group),
            *[FadeIn(electron) for electron in zoom_electrons],
            run_time=0.5
        )

        # self.wait(1)
        
        # === PART 7: ADD TITLE AND SUBTITLE ===
        
        # Main title
        main_title = TexText("Electronic circuits:", font_size=72).set_color_by_gradient(YELLOW,WHITE)
        main_title.move_to(np.array([0, 3.5, 0]))
        
        self.play(FadeInByLetter(main_title))
        self.wait(1.5)
        
        # Subtitle
        subtitle = TexText("Converting energy into something useful", font_size=56).set_color_by_gradient(BLUE_A, GREEN_A)
        subtitle.move_to(np.array([0, -2.8, 0]))
        
        self.play(FadeInByLetter(subtitle))
        self.wait(2)
        
        # === PART 8: TRANSFORM TITLE AND REMOVE SUBTITLE ===
        
        # Fade out subtitle and transform title
        this_lecture = TexText("This lecture:", font_size=72).set_color_by_gradient(YELLOW,WHITE)
        this_lecture.move_to(np.array([0, 3.5, 0]))
        
        self.play(
            FadeOutByLetter(subtitle),
            ReplacementTransform(main_title, this_lecture),
            run_time=1
        )
        self.wait(0.5)
        
        # === PART 9: HIGHLIGHT BATTERY AND ADD TEXT ===
        
        # Create highlighting box around battery
        battery_highlight = Rectangle(
            width=1.5, height=1.0,
            stroke_color=YELLOW,
            stroke_width=4,
            fill_opacity=0
        ).move_to(circuit_battery.get_center())
        
        
        # Add text below battery
        battery_text = TexText("1. How batteries provide energy", font_size=40).set_color_by_gradient(BLUE_A, GREEN_A)
        battery_text.move_to(np.array([0, -2, 0]))
        
        self.play(ShowCreation(battery_highlight),FadeInByLetter(battery_text))
        self.wait(2.5)
        self.play(FadeOut(battery_highlight),run_time=0.5)
        
        # === PART 10: HIGHLIGHT RESISTOR AND ADD TEXT ===
        
        # Create highlighting box around resistor
        resistor_highlight = Rectangle(
            width=0.8, height=1.6,
            stroke_color=YELLOW,
            stroke_width=4,
            fill_opacity=0
        ).move_to(resistor_symbol.get_center())
        
        
        # Add second text
        resistor_text = TexText("2. Where the energy goes", font_size=40).set_color_by_gradient(BLUE_A, GREEN_A)
        resistor_text.next_to(battery_text, DOWN, buff=0.3, aligned_edge=LEFT)
        
        self.play(ShowCreation(resistor_highlight),FadeInByLetter(resistor_text))
        self.wait(2)
        self.play(FadeOut(resistor_highlight),run_time=0.5)
        
        # === PART 11: ADD QUESTION MARK AND FINAL TEXT ===
        
        # Create yellow question mark over resistor
        question_mark = TexText("?", font_size=60).set_color(YELLOW)
        question_mark.move_to(resistor_symbol.get_center())
        
        
        # Add third text
        usefulness_text = TexText("3. How much is useful", font_size=40).set_color_by_gradient(BLUE_A, GREEN_A)
        usefulness_text.next_to(resistor_text, DOWN, buff=0.3, aligned_edge=LEFT)
        
        self.play(FadeIn(question_mark, scale=0.5),FadeInByLetter(usefulness_text))
        self.wait(2)
        self.play(FadeOut(question_mark, scale=0.5),run_time=0.5)
        
        # === PART 12: REPLACE WITH FINAL CONCEPTS ===
        
        # Fade out the numbered items and replace with concepts
        final_concepts = TexText("Work, Power, Efficiency", font_size=56).set_color_by_gradient(BLUE, GREEN, YELLOW)
        final_concepts.move_to(np.array([0, -2.75, 0]))
        self.wait(1)
        self.play(
            FadeOutByLetter(battery_text),
            FadeOutByLetter(resistor_text),
            FadeOutByLetter(usefulness_text),
            run_time=1
        )
        
        self.play(FadeInByLetter(final_concepts))
        self.wait(3)
        
        # === PART 13: CLEAN UP UPDATERS AND PREPARE FOR FADE OUT ===
        
        # Clean up updaters for final fade
        for electron in zoom_electrons:
            electron.clear_updaters()
        
        for nucleus in nuclei_group:
            nucleus.clear_updaters()
        
        # === PART 14: FINAL FADE OUT ===
        
        # Collect all non-glow objects for undrawing
        circuit_objects = [
            circuit_battery, circuit_wires, circuit_plus, circuit_minus, resistor_symbol,
            point_marker, diagonal_line1, diagonal_line2, zoom_box,
            this_lecture, final_concepts
        ]
        
        # Collect all glow objects for fading
        glow_objects = zoom_electrons.copy()
        for nucleus in nuclei_group:
            glow_objects.extend(nucleus)
        
        self.play(
            *[UnDrawBorderThenFadeFill(obj) for obj in circuit_objects],
            *[FadeOut(glow_obj) for glow_obj in glow_objects],
            run_time=1
        )
        
        self.wait(1)



# class Energy1(InteractiveScene):
#     def construct(self):
#         # === PART 1: RECREATE CIRCUIT DIAGRAM FROM PREVIOUS LECTURE ===
        
#         # Create vertical circuit diagram battery symbol
#         line1 = Line(start=np.array([-0.3, -0.3, 0]), end=np.array([0.3, -0.3, 0]), stroke_width=3, color=WHITE)
#         line2 = Line(start=np.array([-0.5, -0.1, 0]), end=np.array([0.5, -0.1, 0]), stroke_width=3, color=WHITE)
#         line3 = Line(start=np.array([-0.3, 0.1, 0]), end=np.array([0.3, 0.1, 0]), stroke_width=3, color=WHITE)
#         line4 = Line(start=np.array([-0.5, 0.3, 0]), end=np.array([0.5, 0.3, 0]), stroke_width=3, color=WHITE)
        
#         connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), stroke_width=2, color=WHITE)
        
#         circuit_battery = VGroup(line1, line2, line3, line4, connecting_line)
#         circuit_battery.move_to(np.array([-2, 0.5, 0]))
        
#         # Create connecting wires for circuit diagram
#         wire_top_from_battery = Line(
#             start=np.array([-2, 0.8, 0]),
#             end=np.array([-2, 2, 0]),
#             stroke_color=ORANGE,
#             stroke_width=4
#         )
        
#         wire_bottom_from_battery = Line(
#             start=np.array([-2, 0.2, 0]),
#             end=np.array([-2, -1.5, 0]),
#             stroke_color=ORANGE,
#             stroke_width=4
#         )
        
#         wire_bottom_horizontal = Line(
#             start=np.array([-2, -1.5, 0]),
#             end=np.array([1, -1.5, 0]),
#             stroke_color=ORANGE,
#             stroke_width=4
#         )
        
#         wire_right_top = Line(
#             start=np.array([1, 0.6, 0]),
#             end=np.array([1, 2, 0]),
#             stroke_color=ORANGE,
#             stroke_width=4
#         )
        
#         wire_right_bottom = Line(
#             start=np.array([1, -0.6, 0]),
#             end=np.array([1, -1.5, 0]),
#             stroke_color=ORANGE,
#             stroke_width=4
#         )
        
#         wire_top_horizontal = Line(
#             start=np.array([1, 2, 0]),
#             end=np.array([-2, 2, 0]),
#             stroke_color=ORANGE,
#             stroke_width=4
#         )
        
#         circuit_wires = VGroup(wire_top_from_battery, wire_bottom_from_battery, wire_bottom_horizontal, 
#                               wire_right_top, wire_right_bottom, wire_top_horizontal)
        
#         # Add + and - signs to circuit diagram
#         circuit_plus = TexText("+", font_size=16).set_color(RED)
#         circuit_plus.next_to(line4, UP, buff=0.1).shift(0.15*RIGHT)
        
#         circuit_minus = TexText(r"$-$", font_size=16).set_color(BLUE)
#         circuit_minus.next_to(line1, DOWN, buff=0.1).shift(0.15*RIGHT)
        
#         # Create resistor symbol
#         resistor_symbol = Rectangle(
#             width=0.4,
#             height=1.2,
#             stroke_color=WHITE,
#             stroke_width=3,
#             fill_opacity=0
#         ).move_to(np.array([1, 0, 0]))
        
#         # === PART 2: CREATE ZOOM BOX AND INSET ===
        
#         # Mark a point on the resistor for zoom
#         measurement_point = np.array([1, 0.3, 0])
#         point_marker = TexText(r"$\times$", font_size=24).set_color(YELLOW)
#         point_marker.move_to(measurement_point)
#         point_marker.set_z_index(15)
        
#         # Create zoom box on left side
#         zoom_box_center = np.array([-4.5, 0, 0])
#         zoom_box = Rectangle(
#             width=3.5, height=3.5,
#             stroke_color=YELLOW,
#             stroke_width=3,
#             fill_opacity=0
#         )
#         zoom_box.move_to(zoom_box_center)
        
#         # Diagonal lines to zoom box
#         diagonal_line1 = Line(
#             start=measurement_point,
#             end=zoom_box.get_corner(DR),
#             stroke_color=YELLOW,
#             stroke_width=2
#         )
        
#         diagonal_line2 = Line(
#             start=measurement_point,
#             end=zoom_box.get_corner(UR),
#             stroke_color=YELLOW,
#             stroke_width=2
#         )
        
#         # === PART 3: CREATE ZOOMED-IN CONDUCTOR WITH ELECTRONS ===
        
#         # Create nuclei functions
#         def create_nucleus():
#             nucleus_core = GlowDot(radius=0.08, color=RED_C, glow_factor=1.5)
#             proton1 = GlowDot(radius=0.03, color=RED_C, glow_factor=1.2).shift(0.04*UP + 0.02*LEFT)
#             proton2 = GlowDot(radius=0.03, color=RED_C, glow_factor=1.2).shift(0.04*DOWN + 0.02*RIGHT)
#             neutron1 = GlowDot(radius=0.03, color=GREEN_C, glow_factor=1.2).shift(0.02*UP + 0.04*RIGHT)
#             neutron2 = GlowDot(radius=0.03, color=GREEN_C, glow_factor=1.2).shift(0.04*DOWN + 0.02*LEFT)
#             return Group(nucleus_core, proton1, proton2, neutron1, neutron2)
        
#         # Create fixed nuclei in lattice
#         nuclei_group = Group()
#         nucleus_rows = 8
#         nucleus_cols = 6
#         nucleus_spacing_x = 0.5
#         nucleus_spacing_y = 0.4
        
#         for i in range(nucleus_rows):
#             for j in range(nucleus_cols):
#                 nucleus = create_nucleus()
#                 x_pos = zoom_box_center[0] + (j - nucleus_cols/2 + 0.5) * nucleus_spacing_x
#                 y_pos = zoom_box_center[1] + (i - nucleus_rows/2 + 0.5) * nucleus_spacing_y
#                 nucleus.move_to(np.array([x_pos, y_pos, 0]))
#                 nucleus.set_z_index(12)
#                 nuclei_group.add(nucleus)
        
#         # Create electrons in zoom box
#         zoom_electrons = []
#         num_zoom_electrons = 30
        
#         conductor_left_x = zoom_box.get_left()[0] + 0.2
#         conductor_right_x = zoom_box.get_right()[0] - 0.2
#         conductor_top_y = zoom_box.get_top()[1] - 0.2
#         conductor_bottom_y = zoom_box.get_bottom()[1] + 0.2
        
#         for i in range(num_zoom_electrons):
#             electron = GlowDot(radius=0.06, color=BLUE_C, glow_factor=1.8)
#             x_pos = np.random.uniform(conductor_left_x, conductor_right_x)
#             y_pos = np.random.uniform(conductor_bottom_y, conductor_top_y)
#             electron.move_to(np.array([x_pos, y_pos, 0]))
#             electron.set_z_index(15)
#             zoom_electrons.append(electron)
        
#         # === PART 4: ADD THERMAL VIBRATION TO NUCLEI ===
        
#         def create_realistic_vibrating_updater(nucleus, amplitude=0.003):
#             original_pos = nucleus.get_center()
#             freq_x = 8 + 4 * np.random.random()
#             freq_y = 8 + 4 * np.random.random()
#             phase_x = 2 * PI * np.random.random()
#             phase_y = 2 * PI * np.random.random()
            
#             def vibrate(mob, dt):
#                 current_time = self.time
#                 vibration = amplitude * np.array([
#                     np.sin(freq_x * current_time + phase_x),
#                     np.sin(freq_y * current_time + phase_y),
#                     0
#                 ])
#                 mob.move_to(original_pos + vibration)
#             return vibrate
        
#         for nucleus in nuclei_group:
#             nucleus.add_updater(create_realistic_vibrating_updater(nucleus, amplitude=0.003))
        
#         # === PART 5: SET UP PHYSICS VALUES WITH UPDATERS ===
        
#         # Physics values
#         voltage = 3.0  # V
#         self.resistance_value = ValueTracker(5.0)  # Ohms
#         self.current_value = ValueTracker(voltage / 5.0)  # A
        
#         # Voltage label
#         voltage_label = TexText("$V = 3.0$ V", font_size=24).set_color(TEAL)
#         voltage_label.move_to(np.array([-0.8, 0.5, 0]))
        
#         current_arrow = Arrow(
#             start=np.array([-0.5, 2.5, 0]),
#             end=np.array([0.5, 2.5, 0]),
#             stroke_width=3,
#             color=RED_A
#         ).set_color(RED_A)
        
#         # Initial static versions for animation
#         current_label_initial = TexText(
#             f"$I = {self.current_value.get_value():.2f}$ A", 
#             font_size=24
#         ).set_color(RED_A)
#         current_label_initial.next_to(current_arrow, UP, buff=0.1)
        
#         resistance_label_initial = TexText(
#             f"$R = {self.resistance_value.get_value():.1f}$ $\\Omega$", 
#             font_size=24
#         ).set_color(PURPLE)
#         resistance_label_initial.next_to(resistor_symbol, RIGHT, buff=0.3)
        
#         # Updating versions (will be added later)
#         current_label = always_redraw(lambda: TexText(
#             f"$I = {self.current_value.get_value():.2f}$ A", 
#             font_size=24
#         ).set_color(RED_A).next_to(current_arrow, UP, buff=0.1))
        
#         resistance_label = always_redraw(lambda: TexText(
#             f"$R = {self.resistance_value.get_value():.1f}$ $\\Omega$", 
#             font_size=24
#         ).set_color(PURPLE).next_to(resistor_symbol, RIGHT, buff=0.3))
        
#         # === PART 6: SET UP ELECTRON DRIFT ANIMATION ===
        
#         self.base_drift_speed = 0.5
#         self.current_drift_multiplier = self.current_value.get_value() * 2.5
#         random_strength = 0.15
        
#         def create_zoom_electron_updater(electron_mob):
#             def electron_updater(mob, dt):
#                 current_pos = mob.get_center()
                
#                 # Drift component (upward for resistor inset)
#                 drift_dy = self.base_drift_speed * self.current_drift_multiplier * dt
                
#                 # Random walk component
#                 random_dx = random_strength * dt * (np.random.random() - 0.5)
#                 random_dy = random_strength * dt * (np.random.random() - 0.5)
                
#                 new_x = current_pos[0] + random_dx
#                 new_y = current_pos[1] + drift_dy + random_dy
                
#                 # Wrap around vertically
#                 if new_y > conductor_top_y:
#                     new_y = conductor_bottom_y + (new_y - conductor_top_y)
#                 elif new_y < conductor_bottom_y:
#                     new_y = conductor_top_y + (new_y - conductor_bottom_y)
                
#                 # Keep within horizontal boundaries
#                 if new_x > conductor_right_x:
#                     new_x = conductor_right_x - 0.05
#                 elif new_x < conductor_left_x:
#                     new_x = conductor_left_x + 0.05
                
#                 mob.move_to(np.array([new_x, new_y, 0]))
            
#             return electron_updater
        
#         # Add updaters to electrons
#         for electron in zoom_electrons:
#             electron.add_updater(create_zoom_electron_updater(electron))
        
#         # Function to update physics values
#         def update_physics():
#             current = voltage / self.resistance_value.get_value()
#             self.current_value.set_value(current)
#             self.current_drift_multiplier = current * 2.5
        
#         # === PART 7: FADE IN CIRCUIT DIAGRAM ===
        
#         self.play(
#             FadeIn(circuit_battery),
#             FadeIn(circuit_wires),
#             FadeIn(circuit_plus),
#             FadeInByLetter(circuit_minus),
#             FadeIn(resistor_symbol),
#             FadeInByLetter(voltage_label),
#             run_time=1
#         )
#         self.wait(1)
        
#         self.play(
#             FadeIn(point_marker),
#             ShowCreation(diagonal_line1),
#             ShowCreation(diagonal_line2),
#             ShowCreation(zoom_box),
#             run_time=2
#         )
#         self.wait(0.5)
        
#         self.play(
#             FadeIn(nuclei_group),
#             *[FadeIn(electron) for electron in zoom_electrons],
#             run_time=2
#         )
#         self.wait(1)
        
#         self.play(
#             DrawBorderThenFill(current_arrow),
#             FadeInByLetter(current_label_initial),
#             FadeInByLetter(resistance_label_initial),
#             run_time=1.5
#         )
#         self.wait(2)
        
#         # Replace with updating versions before varying
#         self.add(current_label, resistance_label)
#         self.remove(current_label_initial, resistance_label_initial)
        
#         # === PART 8: DEMONSTRATE RESISTANCE CHANGE ===
        
#         # Increase resistance - electrons slow down
#         self.play(
#             self.resistance_value.animate.set_value(10.0),
#             UpdateFromFunc(VGroup(), lambda v: update_physics()),
#             run_time=2
#         )
#         self.wait(3)
        
#         # Return resistance to original value
#         self.play(
#             self.resistance_value.animate.set_value(5.0),
#             UpdateFromFunc(VGroup(), lambda v: update_physics()),
#             run_time=2
#         )
#         self.wait(2)
        
#         # === PART 9: INTRODUCE ENERGY CONCEPT ===
        
#         # Write "Energy?" to the right
#         energy_question = TexText("Energy?", font_size=36).set_color(WHITE)
#         energy_question.move_to(np.array([4, 1, 0]))
        
#         self.play(FadeInByLetter(energy_question))
#         self.wait(3)
        
#         # Transform to lecture outline
#         lecture_heading = TexText("\\underline{This lecture:}", font_size=32).set_color(WHITE)
#         lecture_heading.move_to(np.array([4.5, 2, 0]))
        
#         self.play(ReplacementTransform(energy_question, lecture_heading))
#         self.wait(1)
        
#         # Add topics one by one with proper colors
#         electrical_energy = TexText("Potential energy", font_size=26).set_color_by_gradient(RED,PURPLE)
#         electrical_energy.next_to(lecture_heading, DOWN, buff=0.4, aligned_edge=LEFT)
        
#         work_text = TexText("Work", font_size=26).set_color(BLUE)
#         work_text.next_to(electrical_energy, DOWN, buff=0.3, aligned_edge=LEFT)
        
#         power_text = TexText("Power", font_size=26).set_color(GREEN)
#         power_text.next_to(work_text, DOWN, buff=0.3, aligned_edge=LEFT)
        
#         efficiency_text = TexText("Efficiency", font_size=26).set_color_by_gradient(WHITE,YELLOW)
#         efficiency_text.next_to(power_text, DOWN, buff=0.3, aligned_edge=LEFT)
        
#         self.play(FadeInByLetter(electrical_energy))
#         self.wait(1.5)
        
#         self.play(FadeInByLetter(work_text))
#         self.wait(1.5)
        
#         self.play(FadeInByLetter(power_text))
#         self.wait(1.5)
        
#         self.play(FadeInByLetter(efficiency_text))
#         self.wait(3)
        
#         # === PART 10: CLEAN UP ===
        
#         # Clean up updaters for final fade
#         for electron in zoom_electrons:
#             electron.clear_updaters()
        
#         for nucleus in nuclei_group:
#             nucleus.clear_updaters()
        
#         # Create final static versions of updating objects
#         current_label_final = TexText(
#             f"$I = {self.current_value.get_value():.2f}$ A", 
#             font_size=24
#         ).set_color(RED_A)
#         current_label_final.next_to(current_arrow, UP, buff=0.1)
        
#         resistance_label_final = TexText(
#             f"$R = {self.resistance_value.get_value():.1f}$ $\\Omega$", 
#             font_size=24
#         ).set_color(PURPLE)
#         resistance_label_final.next_to(resistor_symbol, RIGHT, buff=0.3)
        
#         # Replace with static versions
#         self.add(current_label_final, resistance_label_final)
#         self.remove(current_label, resistance_label)
        
#         # Final fade out
#         all_objects = [
#             circuit_battery, circuit_wires, circuit_plus, circuit_minus, resistor_symbol, 
#             voltage_label, point_marker, diagonal_line1, diagonal_line2, zoom_box,
#             nuclei_group, current_arrow, current_label_final, resistance_label_final,
#             lecture_heading, electrical_energy, work_text, power_text, efficiency_text
#         ]
        
#         glow_objects = zoom_electrons
#         for nucleus in nuclei_group:
#             glow_objects.extend(nucleus)
        
#         self.play(
#             *[FadeOut(obj) for obj in all_objects],
#             *[FadeOut(glow_obj) for glow_obj in glow_objects],
#             run_time=2
#         )
        
#         self.wait(1)



class Energy2(InteractiveScene):
    def construct(self):
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_7_Energy/audio/Lecture_7_energy_audacity_2.mp3')        

        # === PART 1: RECREATE CIRCUIT DIAGRAM FROM PREVIOUS LECTURE ===
        lecture_heading = TexText("\\underline{Previous lecture:}", font_size=52).set_color_by_gradient(YELLOW,WHITE)
        lecture_heading.move_to(np.array([0, 3.5, 0]))
        # Create vertical circuit diagram battery symbol
        line1 = Line(start=np.array([-0.3, -0.3, 0]), end=np.array([0.3, -0.3, 0]), stroke_width=3, color=WHITE)
        line2 = Line(start=np.array([-0.5, -0.1, 0]), end=np.array([0.5, -0.1, 0]), stroke_width=3, color=WHITE)
        line3 = Line(start=np.array([-0.3, 0.1, 0]), end=np.array([0.3, 0.1, 0]), stroke_width=3, color=WHITE)
        line4 = Line(start=np.array([-0.5, 0.3, 0]), end=np.array([0.5, 0.3, 0]), stroke_width=3, color=WHITE)
        
        connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), stroke_width=2, color=WHITE)
        
        circuit_battery = VGroup(line1, line2, line3, line4, connecting_line)
        circuit_battery.move_to(np.array([-2, 0.5, 0]))
        
        # Create connecting wires for circuit diagram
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
        
        wire_right_top = Line(
            start=np.array([1, 0.6, 0]),
            end=np.array([1, 2, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_right_bottom = Line(
            start=np.array([1, -0.6, 0]),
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
                              wire_right_top, wire_right_bottom, wire_top_horizontal)
        
        # Add + and - signs to circuit diagram
        circuit_plus = TexText("+", font_size=16).set_color(RED)
        circuit_plus.next_to(line4, UP, buff=0.1).shift(0.15*RIGHT)
        
        circuit_minus = TexText(r"$-$", font_size=16).set_color(BLUE)
        circuit_minus.next_to(line1, DOWN, buff=0.1).shift(0.15*RIGHT)
        
        # Create resistor symbol
        resistor_symbol = Rectangle(
            width=0.4,
            height=1.2,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        ).move_to(np.array([1, 0, 0]))
        
        # === PART 2: CREATE ZOOM BOX AND INSET ===
        
        # Mark a point on the resistor for zoom
        measurement_point = np.array([1, 0.3, 0])
        point_marker = TexText(r"$\times$", font_size=24).set_color(YELLOW)
        point_marker.move_to(measurement_point)
        point_marker.set_z_index(15)
        
        # Create zoom box on left side
        zoom_box_center = np.array([-4.5, 0, 0])
        zoom_box = Rectangle(
            width=3.5, height=3.5,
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
        
        # === PART 3: CREATE ZOOMED-IN CONDUCTOR WITH ELECTRONS ===
        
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
        nucleus_rows = 8
        nucleus_cols = 6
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
        num_zoom_electrons = 30
        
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
        
        # === PART 4: ADD THERMAL VIBRATION TO NUCLEI ===
        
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
        
        # === PART 5: SET UP PHYSICS VALUES WITH UPDATERS ===
        
        # Physics values
        voltage = 3.0  # V
        self.resistance_value = ValueTracker(5.0)  # Ohms
        self.current_value = ValueTracker(voltage / 5.0)  # A
        
        # Voltage label
        voltage_label = TexText("$V = 3.0$ V", font_size=24).set_color(TEAL)
        voltage_label.move_to(np.array([-0.8, 0.5, 0]))
        
        current_arrow = Arrow(
            start=np.array([-0.5, 2.5, 0]),
            end=np.array([0.5, 2.5, 0]),
            stroke_width=3,
            color=RED_A
        ).set_color(RED_A)
        
        # Initial static versions for animation
        current_label_initial = TexText(
            f"$I = {self.current_value.get_value():.2f}$ A", 
            font_size=24
        ).set_color(RED_A)
        current_label_initial.next_to(current_arrow, UP, buff=0.1)
        
        resistance_label_initial = TexText(
            f"$R = {self.resistance_value.get_value():.1f}$ $\\Omega$", 
            font_size=24
        ).set_color(PURPLE)
        resistance_label_initial.next_to(resistor_symbol, RIGHT, buff=0.3)
        
        # Updating versions (will be added later)
        current_label = always_redraw(lambda: TexText(
            f"$I = {self.current_value.get_value():.2f}$ A", 
            font_size=24
        ).set_color(RED_A).next_to(current_arrow, UP, buff=0.1))
        
        resistance_label = always_redraw(lambda: TexText(
            f"$R = {self.resistance_value.get_value():.1f}$ $\\Omega$", 
            font_size=24
        ).set_color(PURPLE).next_to(resistor_symbol, RIGHT, buff=0.3))
        
        # === PART 6: SET UP ELECTRON DRIFT ANIMATION ===
        
        self.base_drift_speed = 0.5
        self.current_drift_multiplier = self.current_value.get_value() * 2.5
        random_strength = 0.15
        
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
        
        # Function to update physics values
        def update_physics():
            current = voltage / self.resistance_value.get_value()
            self.current_value.set_value(current)
            self.current_drift_multiplier = current * 2.5
        
        # === PART 7: FADE IN CIRCUIT DIAGRAM ===
        self.play(FadeInByLetter(lecture_heading))
        
        self.play(
            FadeIn(circuit_battery),
            FadeIn(circuit_wires),
            FadeIn(circuit_plus),
            FadeInByLetter(circuit_minus),
            FadeIn(resistor_symbol),
            FadeInByLetter(voltage_label),
            run_time=1
        )
        self.wait(1)
        
        self.play(
            FadeIn(point_marker),
            ShowCreation(diagonal_line1),
            ShowCreation(diagonal_line2),
            ShowCreation(zoom_box),
            run_time=2
        )
        self.wait(0.5)
        
        self.play(
            FadeIn(nuclei_group),
            *[FadeIn(electron) for electron in zoom_electrons],
            run_time=2
        )
        self.wait(0.5)
        
        self.play(
            DrawBorderThenFill(current_arrow),
            FadeInByLetter(current_label_initial),
            FadeInByLetter(resistance_label_initial),
            run_time=1.5
        )
        self.wait(1)
        
        # Replace with updating versions before varying
        self.add(current_label, resistance_label)
        self.remove(current_label_initial, resistance_label_initial)
        
        # === PART 8: DEMONSTRATE RESISTANCE CHANGE ===
        
        # Increase resistance - electrons slow down
        self.play(
            self.resistance_value.animate.set_value(10.0),
            UpdateFromFunc(VGroup(), lambda v: update_physics()),
            run_time=2
        )
        self.wait(1)
        Energy_text = TexText(r"Energy $= $ ?", font_size=36).set_color(BLUE).shift(3*RIGHT+UP)
        self.wait(6)
        self.play(FadeInByLetter(Energy_text))
        self.wait(1)

                # Clean up updaters for final fade
        for electron in zoom_electrons:
            electron.clear_updaters()
        
        for nucleus in nuclei_group:
            nucleus.clear_updaters()
        
        # Create final static versions of updating objects
        current_label_final = TexText(
            f"$I = {self.current_value.get_value():.2f}$ A", 
            font_size=24
        ).set_color(RED_A)
        current_label_final.next_to(current_arrow, UP, buff=0.1)
        
        resistance_label_final = TexText(
            f"$R = {self.resistance_value.get_value():.1f}$ $\\Omega$", 
            font_size=24
        ).set_color(PURPLE)
        resistance_label_final.next_to(resistor_symbol, RIGHT, buff=0.3)
        
        # Replace with static versions
        self.add(current_label_final, resistance_label_final)
        self.remove(current_label, resistance_label)
        
        # Final fade out
        all_objects = [
            circuit_battery, circuit_wires, circuit_plus, circuit_minus, resistor_symbol, 
            voltage_label, point_marker, diagonal_line1, diagonal_line2, zoom_box,
            nuclei_group, current_arrow, current_label_final, resistance_label_final,
            lecture_heading, Energy_text
        ]
        glow_objects = zoom_electrons
        for nucleus in nuclei_group:
            glow_objects.extend(nucleus)
        
        self.play(
            *[FadeOut(obj) for obj in all_objects],
            *[FadeOut(glow_obj) for glow_obj in glow_objects],
            run_time=1
        )
        self.wait(0.5)
        

        # === PART 1: BRIEF FADE IN OF POINT CHARGES SCENE ===
        
        # Create dipole charges (same as previous scene)
        pos_charge_pos = np.array([-2, 0, 0])
        neg_charge_pos = np.array([2, 0, 0])
        
        pos_charge = Dot(pos_charge_pos, radius=0.25, fill_color=RED_E)
        neg_charge = Dot(neg_charge_pos, radius=0.25, fill_color=BLUE_E)
        pos_label = Tex(r"+Q_1", font_size=28, color=WHITE).move_to(pos_charge_pos)
        # pos_label[1:3].set_color(BLUE)  # Q_1
        neg_label = Tex(r"-Q_2", font_size=28, color=WHITE).move_to(neg_charge_pos)
        # neg_label[1:3].set_color(BLUE)  # Q_2
        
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
                
                if r < 0.25:
                    total_potential += np.sign(charge_val) * k_scale / 0.25
                else:
                    total_potential += k_scale * charge_val / r
            
            return total_potential
        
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
            
            # Create contour lines using matplotlib
            import matplotlib.pyplot as plt
            fig, ax = plt.subplots()
            
            levels = [-4.0,-2.0, -1.0, -0.5, -0.25,-0.125, 0.125, 0.25, 0.5, 1.0, 2.0, 4.0]
            contours = ax.contour(X, Y, Z, levels=levels)
            plt.close(fig)
            
            # Convert to Manim objects
            equipotential_group = VGroup()
            
            for level, collection in zip(levels, contours.collections):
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
        
        # Field line calculation functions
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
        
        # Create charges and field system
        charges = [(pos_charge_pos, 1.0), (neg_charge_pos, -1.0)]
        equipotential_dipole = create_equipotential_lines_dipole(charges)
        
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
                line_with_arrows = create_field_line_mobject(line_points)
                # Reverse arrow direction for incoming lines
                if len(line_with_arrows) > 1:
                    for arrow in line_with_arrows[1]:
                        arrow.rotate(np.pi)
                field_lines.add(line_with_arrows)
        
        # Add test charge
        test_charge_pos = np.array([-1.7, 0, 0])
        test_charge = Dot(test_charge_pos, radius=0.1, fill_color=RED)
        test_label = Tex(r"+", font_size=24, color=WHITE).move_to(test_charge)
        test_charge.set_z_index(10)
        test_label.set_z_index(10)
        
        # Create the equation text
        delta_u_equation = TexText(r"Change in electrical potential energy $\Delta U = Q_{\text{test}} \times V$", font_size=40, color=WHITE)
        delta_u_equation.to_edge(UP).shift(DOWN*0.3)
        delta_u_equation[33:35].set_color(RED)  # ΔU
        delta_u_equation[36:41].set_color(GOLD)  # Q_test
        delta_u_equation[42].set_color(TEAL)  # V
        
        v_clarification = TexText(r"(Using $V$ to denote potential difference)", 
                             font_size=28, color=GREY).next_to(delta_u_equation, DOWN, buff=0.2)
        v_clarification[6].set_color(TEAL)
        v_clarification[15:34].set_color_by_gradient(TEAL,GREY_A)
        # Brief fade in of the point charges scene
        self.play(
            FadeIn(pos_charge, run_time=1),
            FadeIn(neg_charge, run_time=1),
            FadeIn(pos_label, run_time=1),
            FadeIn(neg_label, run_time=1),
            LaggedStart(*[DrawBorderThenFill(line, run_time=1) for line in equipotential_dipole], lag_ratio=0.02),
            LaggedStart(*[DrawBorderThenFill(line, run_time=1) for line in field_lines], lag_ratio=0.02),
            FadeIn(test_charge, run_time=1),
            FadeIn(test_label, run_time=1),
        )
        self.wait(2.5)
        self.play(FadeInByLetter(delta_u_equation, run_time=1),FadeInByLetter(v_clarification, run_time=1))
        self.wait(1)
        # Show test charge moving along field line
        self.play(
            test_charge.animate.shift(3.4*RIGHT),
            test_label.animate.shift(3.4*RIGHT),
            run_time=2,
            rate_func=smooth
        )
        self.wait(0.5)
        
        # Fade out the whole diagram
        all_point_charge_objects = [
            pos_charge, neg_charge, pos_label, neg_label, test_charge, test_label,
            delta_u_equation, v_clarification
        ]
        all_point_charge_objects.extend(equipotential_dipole)
        all_point_charge_objects.extend(field_lines)
        
        self.play(
            *[FadeOut(obj, run_time=1) for obj in all_point_charge_objects]
        )
        
        # === PART 1: RECREATE CIRCUIT DIAGRAM FROM PREVIOUS LECTURE ===
        
        # Create vertical circuit diagram battery symbol
        line1 = Line(start=np.array([-0.3, -0.3, 0]), end=np.array([0.3, -0.3, 0]), stroke_width=3, color=WHITE)
        line2 = Line(start=np.array([-0.5, -0.1, 0]), end=np.array([0.5, -0.1, 0]), stroke_width=3, color=WHITE)
        line3 = Line(start=np.array([-0.3, 0.1, 0]), end=np.array([0.3, 0.1, 0]), stroke_width=3, color=WHITE)
        line4 = Line(start=np.array([-0.5, 0.3, 0]), end=np.array([0.5, 0.3, 0]), stroke_width=3, color=WHITE)
        
        connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), stroke_width=2, color=WHITE)
        
        circuit_battery = VGroup(line1, line2, line3, line4, connecting_line)
        circuit_battery.move_to(np.array([-2, 0.5, 0]))
        
        # Create connecting wires for circuit diagram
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
        
        wire_right_top = Line(
            start=np.array([1, 0.6, 0]),
            end=np.array([1, 2, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_right_bottom = Line(
            start=np.array([1, -0.6, 0]),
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
                              wire_right_top, wire_right_bottom, wire_top_horizontal)
        
        # Add + and - signs to circuit diagram
        circuit_plus = TexText("+", font_size=16).set_color(RED)
        circuit_plus.next_to(line4, UP, buff=0.1).shift(0.15*RIGHT)
        
        circuit_minus = TexText(r"$-$", font_size=16).set_color(BLUE)
        circuit_minus.next_to(line1, DOWN, buff=0.1).shift(0.15*RIGHT)
        
        # Create resistor symbol
        resistor_symbol = Rectangle(
            width=0.4,
            height=1.2,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        ).move_to(np.array([1, 0, 0]))
        
        # === PART 2: CREATE ZOOM BOX AND INSET ===
        
        # Mark a point on the resistor for zoom
        measurement_point = np.array([1, 0.3, 0])
        point_marker = TexText(r"$\times$", font_size=24).set_color(YELLOW)
        point_marker.move_to(measurement_point)
        point_marker.set_z_index(15)
        
        # Create zoom box on left side
        zoom_box_center = np.array([-4.5, 0, 0])
        zoom_box = Rectangle(
            width=3.5, height=3.5,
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
        
        # === PART 3: CREATE ZOOMED-IN CONDUCTOR WITH ELECTRONS ===
        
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
        nucleus_rows = 8
        nucleus_cols = 6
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
        num_zoom_electrons = 30
        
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
        
        # === PART 4: ADD THERMAL VIBRATION TO NUCLEI ===
        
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
        
        # === PART 5: SET UP PHYSICS VALUES WITH UPDATERS ===
        
        # Physics values
        voltage = 3.0  # V
        self.resistance_value = ValueTracker(5.0)  # Ohms
        self.current_value = ValueTracker(voltage / 5.0)  # A
        
        # Voltage label
        voltage_label = TexText("$V = 3.0$ V", font_size=24).set_color(TEAL)
        voltage_label.move_to(np.array([-0.8, 0.5, 0]))
        
        current_arrow = Arrow(
            start=np.array([-0.5, 2.5, 0]),
            end=np.array([0.5, 2.5, 0]),
            stroke_width=3,
            color=RED_A
        ).set_color(RED_A)
        
        # Initial static versions for animation
        current_label_initial = TexText(
            f"$I = {self.current_value.get_value():.2f}$ A", 
            font_size=24
        ).set_color(RED_A)
        current_label_initial.next_to(current_arrow, UP, buff=0.1)
        
        resistance_label_initial = TexText(
            f"$R = {self.resistance_value.get_value():.1f}$ $\\Omega$", 
            font_size=24
        ).set_color(PURPLE)
        resistance_label_initial.next_to(resistor_symbol, RIGHT, buff=0.3)
        
        # Updating versions (will be added later)
        current_label = always_redraw(lambda: TexText(
            f"$I = {self.current_value.get_value():.2f}$ A", 
            font_size=24
        ).set_color(RED_A).next_to(current_arrow, UP, buff=0.1))
        
        resistance_label = always_redraw(lambda: TexText(
            f"$R = {self.resistance_value.get_value():.1f}$ $\\Omega$", 
            font_size=24
        ).set_color(PURPLE).next_to(resistor_symbol, RIGHT, buff=0.3))
        
        # === PART 6: SET UP ELECTRON DRIFT ANIMATION ===
        
        self.base_drift_speed = 0.5
        self.current_drift_multiplier = self.current_value.get_value() * 2.5
        random_strength = 0.15
        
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
        
        # Function to update physics values
        def update_physics():
            current = voltage / self.resistance_value.get_value()
            self.current_value.set_value(current)
            self.current_drift_multiplier = current * 2.5
        
        # === PART 7: FADE IN CIRCUIT DIAGRAM ===
        
        self.play(
            FadeIn(circuit_battery),
            FadeIn(circuit_wires),
            FadeIn(circuit_plus),
            FadeIn(circuit_minus),
            FadeIn(resistor_symbol),
            FadeInByLetter(voltage_label),
            FadeIn(point_marker),
            ShowCreation(diagonal_line1),
            ShowCreation(diagonal_line2),
            ShowCreation(zoom_box),
            FadeIn(nuclei_group),
            *[FadeIn(electron) for electron in zoom_electrons],
                DrawBorderThenFill(current_arrow),
            FadeInByLetter(current_label_initial),
            FadeInByLetter(resistance_label_initial),
            run_time=1
        )


        self.wait(0.5)
        
        # Replace with updating versions before varying
        self.add(current_label, resistance_label)
        self.remove(current_label_initial, resistance_label_initial)
        
        # === PART 3: ADD GLOW DOT AND MOVE IT ===
        
        # Create glow dot at negative terminal
        glow_dot = GlowDot(radius=0.2, color=BLUE_C, glow_factor=2)
        glow_dot.move_to(np.array([-2, 0.2, 0]))
        glow_dot.set_z_index(15)
        
        self.play(FadeIn(glow_dot),run_time=0.5)

        highlight_circle = Circle(radius=0.12, color=RED, stroke_width=3)
        highlight_circle.set_z_index(25)
        
        # Add updater to follow the highlighted electron
        def circle_updater(mob, dt):
            mob.move_to(glow_dot.get_center())
        highlight_circle.add_updater(circle_updater)
        highlight_label = TexText(r'Electron', font_size=16)
        def circle_updater2(mob, dt):
            mob.next_to(highlight_circle,DOWN,buff=0.1)

        highlight_label.add_updater(circle_updater2)

        self.play(DrawBorderThenFill(highlight_circle),FadeInByLetter(highlight_label),run_time=0.5)  # ⏱️ t = 1:10.00        self.wait(0.5)
        
        # Move glow dot from negative to positive terminal
        path_points = [
            np.array([-2, 0.2, 0]),
            np.array([-2, 0, 0]),
            np.array([-2, -1.5, 0]),
            np.array([0, -1.5, 0]),
            np.array([1, -1.5, 0]),
            np.array([1, 0, 0]),
            np.array([1, 2, 0]),
            np.array([0, 2, 0]),
            np.array([-2, 2, 0]),
            np.array([-2, 0.8, 0])
        ]
        
        path = VMobject()
        path.set_points_as_corners(path_points)
        
        self.play(
            MoveAlongPath(glow_dot, path),
            run_time=3,
            rate_func=linear
        )
        self.wait(0.5)
        
        self.play(FadeOut(glow_dot),FadeOut(highlight_circle),FadeOutByLetter(highlight_label),run_time=0.5)
        
        # === PART 4: RIGHT-HAND SIDE TEXT DERIVATIONS ===
        
        # Position all text on right side of screen
        text_x_pos = 4.5
        
        # "Change in potential energy of electron:"
        change_pe_text = Tex(r"\text{Change in potential energy of electron:}", 
                           font_size=24, color=WHITE)
        change_pe_text.move_to(np.array([text_x_pos, 2.5, 0]))
        change_pe_text[8:23].set_color_by_gradient(RED,PURPLE)
        
        # ΔU = Q × V
        delta_u_qv = Tex(r"\Delta U = Q \times V", font_size=28, color=WHITE)
        delta_u_qv[0:2].set_color(RED)  # ΔU
        delta_u_qv[3].set_color(GOLD)  # Q
        delta_u_qv[5].set_color(TEAL)  # V
        delta_u_qv.next_to(change_pe_text, DOWN, buff=0.3)
        
        # "when moving from negative terminal to positive terminal"
        terminal_text = Tex(r"\text{when moving from negative terminal to positive terminal}", 
                          font_size=20, color=GREY)
        terminal_text.next_to(delta_u_qv, DOWN, buff=0.2)
        
        self.play(
            FadeInByLetter(change_pe_text),
            run_time=1
        )
        self.wait(8.5)
        
        self.play(
            FadeInByLetter(delta_u_qv),
            run_time=1
        )
        self.wait(2)
        
        # Q = -e
        q_equals_minus_e = Tex(r"Q = -e", font_size=26, color=WHITE)
        q_equals_minus_e[0].set_color(GOLD)  # Q
        q_equals_minus_e.next_to(terminal_text, DOWN, buff=0.4)
        
        self.play(FadeInByLetter(q_equals_minus_e))
        self.wait(1)

        # Fade out Q = -e and transform ΔU equation
        
        # Transform to ΔU = -eV
        delta_u_ev = Tex(r"\Delta U = -eV", font_size=28, color=WHITE)
        delta_u_ev[0:2].set_color(RED)  # ΔU
        delta_u_ev[5].set_color(TEAL)  # V
        delta_u_ev.move_to(delta_u_qv.get_center())
        
        self.play(FadeOutByLetter(q_equals_minus_e),ReplacementTransform(delta_u_qv, delta_u_ev))
        self.play(
            FadeInByLetter(terminal_text),
            run_time=1
        )
        self.wait(2)
        # V clarification
        v_clarification_2 = Tex(r"\text{(To be clear again, I am using } V \text{ to denote}", 
                               font_size=20, color=GREY)
        v_clarification_2[24].set_color(TEAL)
        v_clarification_2b = Tex(r"\text{the potential difference here rather than } \Delta V)", 
                                font_size=20, color=GREY)
        v_clarification_2b[3:22].set_color(TEAL)
        # v_clarification_2b[36:38].set_color(TEAL)
        v_clarification_2.next_to(delta_u_qv, DOWN, buff=0.7)
        v_clarification_2b.next_to(v_clarification_2, DOWN, buff=0.1)
        
        self.play(
            FadeInByLetter(v_clarification_2),
            FadeInByLetter(v_clarification_2b)
        )
        self.wait(13)
        
        # Fade out clarification
        self.play(
            FadeOutByLetter(v_clarification_2),
            FadeOutByLetter(v_clarification_2b)
        )
        self.wait(4)
        
        # Fade out all text besides ΔU = -eV and move equation up
        self.play(
            FadeOutByLetter(change_pe_text),
            FadeOutByLetter(terminal_text)
        )
        
        # Move equation up and add "One electron:" heading
        new_delta_u_pos = np.array([text_x_pos, 1.8, 0])
        one_electron_heading = Tex(r"\text{One electron:}", font_size=24, color=WHITE)
        one_electron_heading.move_to(np.array([text_x_pos, 2.2, 0]))
        
        self.play(
            delta_u_ev.animate.move_to(new_delta_u_pos),
            FadeInByLetter(one_electron_heading)
        )
        self.wait(5)
        
        # Work done on one electron: W = -ΔU
        work_text = Tex(r"\text{Work done on one electron: } W = -\Delta U", 
                       font_size=24, color=WHITE)
        work_text[0:8].set_color(BLUE) 
        work_text[22].set_color(BLUE)  # W
        work_text[25:27].set_color(RED)  # ΔU
        work_text.next_to(delta_u_qv, DOWN, buff=0.4)
        
        self.play(FadeInByLetter(work_text))
        self.wait(4)
        
        # Transform to W = eV
        work_ev = Tex(r"W = eV", font_size=26, color=WHITE)
        work_ev[0].set_color(BLUE)  # W
        work_ev[3].set_color(TEAL)  # V
        work_ev.move_to(work_text.get_center())
        
        self.play(ReplacementTransform(work_text, work_ev))
        self.wait(3)
        
        # Work done by battery text
        battery_work_text = Tex(r"\text{Work done by battery to move electron}", 
                               font_size=20, color=GREY)
        battery_work_text2 = Tex(r"\text{from negative terminal to positive terminal}", 
                                font_size=20, color=GREY)
        battery_work_text[0:8].set_color(BLUE)
        battery_work_text.next_to(work_text, DOWN, buff=0.2)
        battery_work_text2.next_to(battery_work_text, DOWN, buff=0.1)
        
        self.play(
            FadeInByLetter(battery_work_text),
            FadeInByLetter(battery_work_text2)
        )
        self.wait(9)
        
        # Fade out battery work explanation
        self.play(
            FadeOutByLetter(battery_work_text),
            FadeOutByLetter(battery_work_text2)
        )
        self.wait(1)
        
        # Previous two lectures text and I = ΔQ/Δt
        prev_lectures_text = TexText("Previous two lectures:", font_size=24)
        prev_lectures_text.set_color(WHITE)
        prev_lectures_text.next_to(battery_work_text2, DOWN, buff=0.6)
        
        current_formula = Tex(r"I = \frac{\Delta Q}{\Delta t}", font_size=26)
        current_formula[0].set_color(RED_A)  # I
        current_formula[2:4].set_color(GOLD)  # ΔQ
        current_formula[5:7].set_color(PURPLE_A)  # Δt
        current_formula.next_to(prev_lectures_text, DOWN, buff=0.3)
        
        self.play(FadeInByLetter(prev_lectures_text))
        self.wait(1)
        self.play(FadeInByLetter(current_formula))
        self.wait(6)
        
        # Transform to rearranged form
        delta_q_formula = Tex(r"\Delta Q = I \Delta t", font_size=26)
        delta_q_formula[0:2].set_color(GOLD)  # ΔQ
        delta_q_formula[3].set_color(RED_A)  # I
        delta_q_formula[4:6].set_color(PURPLE_A)  # Δt
        delta_q_formula.move_to(current_formula.get_center())
        
        self.play(ReplacementTransform(current_formula, delta_q_formula))
        self.wait(2)
        
        # Fade out "Previous two lectures:" and move ΔQ formula to top
        self.play(FadeOutByLetter(prev_lectures_text))
        
        new_top_pos = np.array([text_x_pos, 2.8, 0])
        self.play(delta_q_formula.animate.move_to(new_top_pos))
        
        # Fade out "One electron:" text and ΔU = -eV
        self.play(
            FadeOutByLetter(one_electron_heading),
            FadeOutByLetter(delta_u_ev),
            FadeOutByLetter(work_ev)
        )
        self.wait(1)
        
        # Transform work text to work on ΔQ
        work_delta_q_text = TexText("Work done on $\Delta Q$: \\ $W = \Delta Q \: V$", font_size=24)
        work_delta_q_text[0:8].set_color(BLUE)  # ΔQ
        work_delta_q_text[10:12].set_color(GOLD)  # W
        work_delta_q_text[13].set_color(BLUE)  # ΔQ
        work_delta_q_text[15:17].set_color(GOLD)  # ΔQ
        work_delta_q_text[17].set_color(TEAL)  # V
        # work_delta_q_var = Tex(r"\Delta Q", font_size=24)
        # work_delta_q_colon = TexText(": ", font_size=24)
        # work_delta_q_formula = Tex(r"W = \Delta Q V", font_size=24)
        
        # work_delta_q_text.set_color(WHITE)
        # work_delta_q_var[0].set_color(BLUE)  # ΔQ
        # work_delta_q_colon.set_color(WHITE)
        # work_delta_q_formula[0].set_color_by_gradient(BLUE, GREEN)  # W
        # work_delta_q_formula[2:4].set_color(BLUE)  # ΔQ
        # work_delta_q_formula[4].set_color(TEAL)  # V
        
        # work_delta_q_combined = VGroup(work_delta_q_text, work_delta_q_var, work_delta_q_colon, work_delta_q_formula).arrange(RIGHT, buff=0.05)
        work_delta_q_text.move_to(np.array([text_x_pos, 2.2, 0]))
        
        self.play(FadeInByLetter(work_delta_q_text))
        self.wait(3.5)
        
        # Add W = IVΔt
        work_ivt = Tex(r"W = IV\Delta t", font_size=26)
        work_ivt[0].set_color(BLUE)  # W
        work_ivt[2].set_color(RED_A)  # I
        work_ivt[3].set_color(TEAL)  # V
        work_ivt[4:6].set_color(PURPLE_A)  # Δt
        work_ivt.next_to(work_delta_q_text, DOWN, buff=0.4)
        
        self.play(FadeInByLetter(work_ivt))
        self.wait(2.5)
        
        # Fade out W = ΔQV and shift W = IVΔt up
        self.play(FadeOutByLetter(work_delta_q_text))
        self.play(work_ivt.animate.move_to(np.array([text_x_pos, 2.2, 0])))
        
        # Work done by battery explanation
        battery_explanation = TexText("Work done by battery on circuit", font_size=20)
        battery_explanation2 = TexText("over a period of time $\Delta t$", font_size=20)
        battery_explanation[0:8].set_color(BLUE)
        battery_explanation2[17:19].set_color(PURPLE_A)  # Δt
        # battery_explanation.set_color(GREY)
        # battery_explanation2.set_color(GREY)
        battery_explanation.next_to(work_ivt, DOWN, buff=0.3)
        battery_explanation2.next_to(battery_explanation, DOWN, buff=0.1)

        self.play(
            FadeInByLetter(battery_explanation),
            FadeInByLetter(battery_explanation2),
            FadeOutByLetter(delta_q_formula)
        )
        self.wait(22)
        
        # Energy expended per unit time
        energy_per_time = Tex(r"\text{\underline{Energy expended per unit time:}}", font_size=24, color=WHITE)
        energy_per_time.next_to(battery_explanation2, DOWN, buff=0.7)
        energy_per_time[0:14].set_color(BLUE)
        energy_per_time[17:25].set_color(PURPLE_A)
        self.play(FadeInByLetter(energy_per_time))
        self.wait(10)
        
        # = W/Δt
        w_over_dt = Tex(r"= \frac{W}{\Delta t}", font_size=26, color=WHITE)
        w_over_dt[1].set_color(BLUE)  # W
        w_over_dt[3:5].set_color(PURPLE_A)  # Δt
        w_over_dt.next_to(energy_per_time, DOWN, buff=0.3)
        
        self.play(FadeInByLetter(w_over_dt))
        self.wait(2)
        
        # = IV
        equals_iv = Tex(r"= IV", font_size=26, color=WHITE)
        equals_iv[1].set_color(RED_A)  # I
        equals_iv[2].set_color(TEAL)  # V
        equals_iv.next_to(w_over_dt, DOWN, buff=0.3)
        
        self.play(FadeInByLetter(equals_iv))
        self.wait(6)
        
        # Transform to Power P = IV
        power_formula = Tex(r"\text{Power } P = IV", font_size=28, color=WHITE)
        power_formula[0:6].set_color(GREEN)  # P
        power_formula[7].set_color(RED_A)  # I
        power_formula[8].set_color(TEAL)  # V
        power_formula.move_to(equals_iv.get_center())
        
        self.play(ReplacementTransform(equals_iv, power_formula))
        self.wait(1)
        
        # Fade out =W/Δt and move power up
        self.play(FadeOutByLetter(w_over_dt))
        self.play(power_formula.animate.move_to(w_over_dt.get_center()))
        self.wait(7)
        # Units: Joules/Second
        units_js = Tex(r"\text{Units: } \frac{\text{Joules (J)}}{\text{Second (s)}}", font_size=24, color=WHITE)
        units_js.next_to(power_formula, DOWN, buff=0.4)
        units_js[6:15].set_color(BLUE)
        units_js[16:25].set_color(PURPLE_A)
        self.play(FadeInByLetter(units_js))
        self.wait(2.5)
        
        # Transform to include Volt⋅Amps
        units_js_va = Tex(r"\text{Units: } \frac{\text{Joules (J)}}{\text{Second (s)}} \equiv \text{Volt (V)} \cdot \text{Amp (A)}", 
                         font_size=24, color=WHITE)
        units_js_va[6:15].set_color(BLUE)
        units_js_va[16:25].set_color(PURPLE_A)
        units_js_va[26:33].set_color(TEAL)
        units_js_va[34:40].set_color(RED_A)
        units_js_va.move_to(units_js.get_center())
        
        self.play(ReplacementTransform(units_js, units_js_va))
        self.wait(6.5)
        
        # Expand Volt⋅Amps
        units_expanded = Tex(r"\text{V} \cdot \text{A} \equiv \frac{\text{J}}{\text{C}} \times \frac{\text{C}}{\text{s}}", 
                            font_size=22, color=WHITE)
        units_expanded[0].set_color(TEAL)  # V
        units_expanded[2].set_color(RED_A)  # A
        units_expanded[4].set_color(BLUE)  # s
        units_expanded[6].set_color(GOLD)  # s
        units_expanded[8].set_color(GOLD)  # s
        units_expanded[10].set_color(PURPLE_A)  # s
        units_expanded.next_to(units_js, DOWN, buff=0.3)
        
        self.play(FadeInByLetter(units_expanded))
        self.wait(6)
        
        # Transform to show cancellation
        # units_cancel = Tex(r"\text{V} \cdot \text{A} \equiv \frac{\text{J} \times \text{C}}{\text{C} \times \text{s}}", 
        #                   font_size=22, color=WHITE)
        # units_cancel.move_to(units_expanded.get_center())
        
        # self.play(Transform(units_expanded, units_cancel))
        # self.wait(0.8)
        
        # Final simplification
        units_final = Tex(r"\text{V} \cdot \text{A} \equiv \frac{\text{J}}{\text{s}}", font_size=24, color=WHITE)
        units_final[0].set_color(TEAL)  # V
        units_final[2].set_color(RED_A)  # A
        units_final[4].set_color(BLUE)  # s
        units_final[6].set_color(PURPLE_A)  # s
        units_final.move_to(units_expanded.get_center())
        
        self.play(ReplacementTransform(units_expanded, units_final))
        self.wait(4)
        
        # Fade out the expanded units
        self.play(FadeOutByLetter(units_final))
        
        # Transform main units to include Watts
        units_with_watts = Tex(r"\text{Units: } \frac{\text{J}}{\text{s}} \equiv \text{V} \cdot \text{A} \equiv \text{Watts (W)}", 
                              font_size=24, color=WHITE)
        units_with_watts.move_to(units_js.get_center())
        units_with_watts[6].set_color(BLUE)  # V
        units_with_watts[8].set_color(PURPLE_A)  # V
        units_with_watts[10].set_color(TEAL)  # V
        units_with_watts[12].set_color(RED_A)  # V
        units_with_watts[14:22].set_color(GREEN_C)  # V

        
        self.play(ReplacementTransform(units_js_va, units_with_watts))
        self.wait(2)
        
        # James Watt
        james_watt = Tex(r"\text{James Watt}", font_size=22, color=GREY)
        james_watt.next_to(units_js, DOWN, buff=0.3)
        
        self.play(FadeInByLetter(james_watt))
        self.wait(8)
        
        # Fade out James Watt and units, replace with power explanation
        self.play(
            FadeOutByLetter(james_watt),
        )
        
        power_explanation = Tex(r"\text{Power: how much energy our battery}", font_size=22, color=WHITE)
        power_explanation2 = Tex(r"\text{is expending per second}", font_size=22, color=WHITE)
        power_explanation.next_to(units_with_watts,DOWN,buff=0.5)
        power_explanation2.next_to(power_explanation, DOWN, buff=0.1)
        
        # self.play(
        #     FadeIn(power_explanation),
        #     FadeIn(power_explanation2)
        # )
        self.wait(6)
        
        # === NEW ANIMATIONS FOR ENERGY FLOW VISUALIZATION ===
        
        # Create final static versions of updating objects first
        current_label_final = TexText(
            f"$I = {self.current_value.get_value():.2f}$ A", 
            font_size=24
        ).set_color(RED_A)
        current_label_final.next_to(current_arrow, UP, buff=0.1)
        
        resistance_label_final = TexText(
            f"$R = {self.resistance_value.get_value():.1f}$ $\\Omega$", 
            font_size=24
        ).set_color(PURPLE)
        resistance_label_final.next_to(resistor_symbol, RIGHT, buff=0.3)
        
        # Replace with static versions
        self.add(current_label_final, resistance_label_final)
        self.remove(current_label, resistance_label)
        
        # Fade out right-hand side text objects and move power formula up
        right_side_texts = [work_ivt, battery_explanation, battery_explanation2, energy_per_time, units_with_watts]
        
        self.play(
            *[FadeOutByLetter(text) for text in right_side_texts],
            power_formula.animate.move_to(np.array([text_x_pos, 2.5, 0]))
        )
        self.wait(1)
        
        # Add "But where is the energy going?" text
        energy_question = TexText("But where is the energy going?", font_size=24, color=WHITE)
        energy_question.next_to(power_formula, DOWN, buff=0.4)
        energy_question[13:19].set_color(BLUE)
        
        self.play(FadeInByLetter(energy_question))
        self.wait(2)
        
        # Create highlighting circles for electrons
        electron_highlights = []
        for i, electron in enumerate(zoom_electrons):
            highlight = Circle(radius=0.12, color=YELLOW, stroke_width=3, fill_opacity=0)
            highlight.move_to(electron.get_center())
            highlight.set_z_index(20)
            
            # Add updater to follow electron
            def create_electron_updater(electron_mob, highlight_mob):
                def updater(mob, dt):
                    highlight_mob.move_to(electron_mob.get_center())
                return updater
            
            highlight.add_updater(create_electron_updater(electron, highlight))
            electron_highlights.append(highlight)
        
        # Draw highlighting circles around electrons
        self.play(*[DrawBorderThenFill(highlight) for highlight in electron_highlights])
        self.wait(8)
        
        # Undraw electron circles and draw nuclei circles
        nucleus_highlights = []
        for nucleus in nuclei_group:
            highlight = Circle(radius=0.15, color=RED, stroke_width=3, fill_opacity=0)
            highlight.move_to(nucleus.get_center())
            highlight.set_z_index(20)
            
            # Add updater to follow nucleus
            def create_nucleus_updater(nucleus_mob, highlight_mob):
                def updater(mob, dt):
                    highlight_mob.move_to(nucleus_mob.get_center())
                return updater
            
            highlight.add_updater(create_nucleus_updater(nucleus, highlight))
            nucleus_highlights.append(highlight)
        self.play(
            *[DrawBorderThenFill(highlight) for highlight in nucleus_highlights], run_time=1
        )
        self.wait(1)
        self.play(
            *[UnDrawBorderThenFadeFill(highlight) for highlight in electron_highlights],
            *[UnDrawBorderThenFadeFill(highlight) for highlight in nucleus_highlights], run_time=1
        )
        self.wait(1.5)
        
        # Draw highlighting box around resistance label
        resistance_highlight = Rectangle(
            width=2.5, height=0.8,
            stroke_color=YELLOW,
            stroke_width=4,
            fill_opacity=0
        )
        resistance_highlight.surround(resistance_label_final, buff=0.1)
        resistance_highlight.set_z_index(20)
        
        self.play(ShowCreation(resistance_highlight))
        self.wait(3.5)
        
        # Transform energy question text
        energy_answer = TexText("Electrons expend energy to move through \\\\ circuit (which resists).", 
                              font_size=22, color=WHITE)
        energy_answer[15:21].set_color(BLUE)
        energy_answer.move_to(energy_question.get_center())
        
        self.play(ReplacementTransform(energy_question, energy_answer))
        self.wait(2)
        
        # Clear updaters and fade out highlighting elements and text
        for highlight in electron_highlights:
            highlight.clear_updaters()
        for highlight in nucleus_highlights:
            highlight.clear_updaters()
            
        self.play(
            *[FadeOut(highlight) for highlight in nucleus_highlights],
            FadeOut(resistance_highlight),
            FadeOutByLetter(energy_answer)
        )
        
        # === FINAL FADE OUT ===
        
        # Collect all remaining objects for fade out
        remaining_circuit_objects = [
            circuit_battery, circuit_wires, circuit_plus, circuit_minus, resistor_symbol,
            point_marker, diagonal_line1, diagonal_line2, zoom_box, current_arrow
        ]
        
        remaining_text_objects = [
            power_formula, current_label_final, resistance_label_final, voltage_label
        ]

        glow_objects = zoom_electrons
        for nucleus in nuclei_group:
            glow_objects.extend(nucleus)

        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.play(
            *[UnDrawBorderThenFadeFill(obj, run_time=1) for obj in remaining_circuit_objects],
            *[UnDrawBorderThenFadeFill(obj, run_time=1) for obj in remaining_text_objects],
            *[FadeOut(obj, run_time=1) for obj in glow_objects]
        )
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.wait(1)


class Energy3(InteractiveScene):
    def construct(self):
        # === PART 1: CREATE EXTENDED CIRCUIT DIAGRAM WITH THREE RESISTORS ===
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_7_Energy/audio/Lecture_7_energy_audacity_3.mp3')        

        # Create vertical circuit diagram battery symbol
        line1 = Line(start=np.array([-0.3, -0.3, 0]), end=np.array([0.3, -0.3, 0]), stroke_width=3, color=WHITE)
        line2 = Line(start=np.array([-0.5, -0.1, 0]), end=np.array([0.5, -0.1, 0]), stroke_width=3, color=WHITE)
        line3 = Line(start=np.array([-0.3, 0.1, 0]), end=np.array([0.3, 0.1, 0]), stroke_width=3, color=WHITE)
        line4 = Line(start=np.array([-0.5, 0.3, 0]), end=np.array([0.5, 0.3, 0]), stroke_width=3, color=WHITE)
        
        connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), stroke_width=2, color=WHITE)
        
        circuit_battery = VGroup(line1, line2, line3, line4, connecting_line)
        circuit_battery.move_to(np.array([-3, 0, 0]))
        
        # Create three resistor symbols (vertically arranged on right side)
        resistor1 = Rectangle(
            width=0.4,
            height=1.2,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        ).move_to(np.array([2, 2, 0]))
        
        resistor2 = Rectangle(
            width=0.4,
            height=1.2,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        ).move_to(np.array([2, 0, 0]))
        
        resistor3 = Rectangle(
            width=0.4,
            height=1.2,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        ).move_to(np.array([2, -2, 0]))
        
        # Create extended connecting wires
        wire_top_from_battery = Line(
            start=np.array([-3, 0.3, 0]),
            end=np.array([-3, 3, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_bottom_from_battery = Line(
            start=np.array([-3, -0.3, 0]),
            end=np.array([-3, -3, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_top_horizontal = Line(
            start=np.array([-3, 3, 0]),
            end=np.array([2, 3, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_bottom_horizontal = Line(
            start=np.array([-3, -3, 0]),
            end=np.array([2, -3, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_right_top = Line(
            start=np.array([2, 2.6, 0]),
            end=np.array([2, 3, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_r1_r2 = Line(
            start=np.array([2, 1.4, 0]),
            end=np.array([2, 0.6, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_r2_r3 = Line(
            start=np.array([2, -0.6, 0]),
            end=np.array([2, -1.4, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_right_bottom = Line(
            start=np.array([2, -2.6, 0]),
            end=np.array([2, -3, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        circuit_wires = VGroup(wire_top_from_battery, wire_bottom_from_battery, 
                              wire_top_horizontal, wire_bottom_horizontal,
                              wire_right_top, wire_r1_r2, wire_r2_r3, wire_right_bottom)
        
        # Add + and - signs to circuit diagram
        circuit_plus = TexText("+", font_size=16).set_color(RED)
        circuit_plus.next_to(line4, UP, buff=0.1).shift(0.15*RIGHT)
        
        circuit_minus = TexText(r"$-$", font_size=16).set_color(BLUE)
        circuit_minus.next_to(line1, DOWN, buff=0.1).shift(0.15*RIGHT)
        
        # === PART 2: CREATE ZOOM BOX AND INSET (pointing to R1) ===
        
        measurement_point = np.array([2, 2.3, 0])
        point_marker = TexText(r"$\times$", font_size=24).set_color(YELLOW)
        point_marker.move_to(measurement_point)
        point_marker.set_z_index(15)
        
        zoom_box_center = np.array([-5.5, 0, 0])
        zoom_box = Rectangle(
            width=2.5, height=3.5,
            stroke_color=YELLOW,
            stroke_width=3,
            fill_opacity=0
        )
        zoom_box.move_to(zoom_box_center)
        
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
        
        # === PART 3: CREATE ZOOMED-IN CONDUCTOR WITH ELECTRONS (same as previous scene) ===
        
        def create_nucleus():
            nucleus_core = GlowDot(radius=0.08, color=RED_C, glow_factor=1.5)
            proton1 = GlowDot(radius=0.03, color=RED_C, glow_factor=1.2).shift(0.04*UP + 0.02*LEFT)
            proton2 = GlowDot(radius=0.03, color=RED_C, glow_factor=1.2).shift(0.04*DOWN + 0.02*RIGHT)
            neutron1 = GlowDot(radius=0.03, color=GREEN_C, glow_factor=1.2).shift(0.02*UP + 0.04*RIGHT)
            neutron2 = GlowDot(radius=0.03, color=GREEN_C, glow_factor=1.2).shift(0.04*DOWN + 0.02*LEFT)
            return Group(nucleus_core, proton1, proton2, neutron1, neutron2)
        
        nuclei_group = Group()
        nucleus_rows = 8
        nucleus_cols = 4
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
        
        zoom_electrons = []
        num_zoom_electrons = 20
        
        conductor_left_x = zoom_box.get_left()[0] + 0.15
        conductor_right_x = zoom_box.get_right()[0] - 0.15
        conductor_top_y = zoom_box.get_top()[1] - 0.15
        conductor_bottom_y = zoom_box.get_bottom()[1] + 0.15
        
        # Create more evenly distributed electrons
        electron_cols = 4
        electron_rows = 5
        for i in range(num_zoom_electrons):
            electron = GlowDot(radius=0.06, color=BLUE_C, glow_factor=1.8)
            
            # Use grid-based positioning with small random offsets
            col = i % electron_cols
            row = i // electron_cols
            
            base_x = conductor_left_x + (conductor_right_x - conductor_left_x) * (col + 0.5) / electron_cols
            base_y = conductor_bottom_y + (conductor_top_y - conductor_bottom_y) * (row + 0.5) / electron_rows
            
            # Add small random offset to avoid perfect grid
            x_pos = base_x + np.random.uniform(-0.1, 0.1)
            y_pos = base_y + np.random.uniform(-0.1, 0.1)
            
            # Ensure electrons stay within bounds
            x_pos = np.clip(x_pos, conductor_left_x + 0.05, conductor_right_x - 0.05)
            y_pos = np.clip(y_pos, conductor_bottom_y + 0.05, conductor_top_y - 0.05)
            
            electron.move_to(np.array([x_pos, y_pos, 0]))
            electron.set_z_index(15)
            zoom_electrons.append(electron)
        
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
        
        # === PART 4: SET UP PHYSICS VALUES WITH UPDATERS ===
        
        voltage = 3.0  # V
        self.r1_value = ValueTracker(1.0)  # Ohms
        self.r2_value = ValueTracker(3.0)  # Ohms  
        self.r3_value = ValueTracker(5.0)  # Ohms
        self.r_internal_value = ValueTracker(0.1)  # Ohms
        self.r_wire_values = [ValueTracker(0.05) for _ in range(4)]  # Wire resistances
        
        self.current_value = ValueTracker(voltage / (1.0 + 3.0 + 5.0))  # A
        self.time_value = ValueTracker(0.0)  # Time tracker for work calculations
        
        # Voltage label
        voltage_label = TexText("$V = 3.0$ V", font_size=24).set_color(TEAL)
        voltage_label.next_to(circuit_battery, RIGHT, buff=0.3)
        
        # Current arrow
        current_arrow = Arrow(
            start=np.array([-1, 3.5, 0]),
            end=np.array([1, 3.5, 0]),
            stroke_width=3,
            color=RED_A
        ).set_color(RED_A)
        
        # Initial static versions for animation
        r1_label_initial = TexText(
            f"$R_1 = {self.r1_value.get_value():.1f}$ $\\Omega$", 
            font_size=24
        ).set_color(PURPLE).next_to(resistor1, RIGHT, buff=0.1).shift(0.4*UP)
        
        r2_label_initial = TexText(
            f"$R_2 = {self.r2_value.get_value():.1f}$ $\\Omega$", 
            font_size=24
        ).set_color(PURPLE).next_to(resistor2, RIGHT, buff=0.1).shift(0.4*UP)
        
        r3_label_initial = TexText(
            f"$R_3 = {self.r3_value.get_value():.1f}$ $\\Omega$", 
            font_size=24
        ).set_color(PURPLE).next_to(resistor3, RIGHT, buff=0.1).shift(0.4*UP)
        
        current_label_initial = TexText(
            f"$I = {self.current_value.get_value():.2f}$ A", 
            font_size=24
        ).set_color(RED_A).next_to(current_arrow, UP, buff=0.1)
        
        # Updating versions (will be added later)
        r1_label = always_redraw(lambda: TexText(
            f"$R_1 = {self.r1_value.get_value():.1f}$ $\\Omega$", 
            font_size=24
        ).set_color(PURPLE).next_to(resistor1, RIGHT, buff=0.1).shift(0.4*UP))
        
        r2_label = always_redraw(lambda: TexText(
            f"$R_2 = {self.r2_value.get_value():.1f}$ $\\Omega$", 
            font_size=24
        ).set_color(PURPLE).next_to(resistor2, RIGHT, buff=0.1).shift(0.4*UP))
        
        r3_label = always_redraw(lambda: TexText(
            f"$R_3 = {self.r3_value.get_value():.1f}$ $\\Omega$", 
            font_size=24
        ).set_color(PURPLE).next_to(resistor3, RIGHT, buff=0.1).shift(0.4*UP))
        
        current_label = always_redraw(lambda: TexText(
            f"$I = {self.current_value.get_value():.2f}$ A", 
            font_size=24
        ).set_color(RED_A).next_to(current_arrow, UP, buff=0.1))
        
        # Function to update current based on resistances
        def update_current():
            total_resistance = (self.r1_value.get_value() + 
                              self.r2_value.get_value() + 
                              self.r3_value.get_value())
            current = voltage / total_resistance
            self.current_value.set_value(current)
            self.current_drift_multiplier = current * 2.5
        
        # === PART 5: SET UP ELECTRON DRIFT ANIMATION ===
        
        self.base_drift_speed = 0.5
        self.current_drift_multiplier = self.current_value.get_value() * 2.5
        random_strength = 0.15
        
        def create_zoom_electron_updater(electron_mob):
            def electron_updater(mob, dt):
                current_pos = mob.get_center()
                
                drift_dy = self.base_drift_speed * self.current_drift_multiplier * dt
                random_dx = random_strength * dt * (np.random.random() - 0.5)
                random_dy = random_strength * dt * (np.random.random() - 0.5)
                
                new_x = current_pos[0] + random_dx
                new_y = current_pos[1] + drift_dy + random_dy
                
                if new_y > conductor_top_y:
                    new_y = conductor_bottom_y + (new_y - conductor_top_y)
                elif new_y < conductor_bottom_y:
                    new_y = conductor_top_y + (new_y - conductor_bottom_y)
                
                if new_x > conductor_right_x:
                    new_x = conductor_right_x - 0.05
                elif new_x < conductor_left_x:
                    new_x = conductor_left_x + 0.05
                
                mob.move_to(np.array([new_x, new_y, 0]))
            
            return electron_updater
        
        for electron in zoom_electrons:
            electron.add_updater(create_zoom_electron_updater(electron))
        
        # === PART 6: FADE IN INITIAL CIRCUIT ===
        
        self.play(
            FadeIn(circuit_battery),
            FadeIn(circuit_wires),
            FadeIn(circuit_plus),
            FadeIn(circuit_minus),
            FadeIn(resistor1),
            FadeIn(resistor2),
            FadeIn(resistor3),
            FadeInByLetter(voltage_label),
            FadeIn(point_marker),
            ShowCreation(diagonal_line1),
            ShowCreation(diagonal_line2),
            ShowCreation(zoom_box),
            FadeIn(nuclei_group),
            *[FadeIn(electron) for electron in zoom_electrons],
            DrawBorderThenFill(current_arrow),
            FadeInByLetter(current_label_initial),
            run_time=1
        )

        self.wait(8)
        
        self.play(
            FadeInByLetter(r1_label_initial),
            FadeInByLetter(r2_label_initial),
            FadeInByLetter(r3_label_initial),
            run_time=1.5
        )
        self.wait(2)
        
        # Replace with updating versions before varying resistances
        self.add(current_label, r1_label, r2_label, r3_label)
        self.remove(current_label_initial, r1_label_initial, r2_label_initial, r3_label_initial)
        
        # === PART 7: ADD RESISTANCE LABELS ===
        
        # Internal resistance label
        r_internal_label = TexText(r"$r_{\text{internal}}$", font_size=28).set_color(PURPLE)
        r_internal_label.next_to(circuit_battery, RIGHT, buff=0.2).shift(RIGHT*0.2+DOWN*0.3)
        
        # Wire resistance labels
        r1_wire_label = TexText("$r_1$", font_size=28).set_color(PURPLE)
        r1_wire_label.next_to(wire_top_horizontal, UP, buff=0.1)#.shift(LEFT*1.5)
        
        r2_wire_label = TexText("$r_2$", font_size=28).set_color(PURPLE)
        r2_wire_label.next_to(wire_r1_r2, RIGHT, buff=0.1)
        
        r3_wire_label = TexText("$r_3$", font_size=28).set_color(PURPLE)
        r3_wire_label.next_to(wire_r2_r3, RIGHT, buff=0.1)
        
        r4_wire_label = TexText("$r_4$", font_size=28).set_color(PURPLE)
        r4_wire_label.next_to(wire_bottom_horizontal, DOWN, buff=0.1)#.shift(LEFT*1.5)
        

        self.wait(5.5)
        
        # === PART 8: SHOW VOLTAGE EQUATIONS ===
        
        # Position equations on the upper right
        eq_x_pos = 4
        eq_y_pos = 3
        
        # V = IR_total
        v_ir_total = Tex(r"V = IR_{\text{total}}", font_size=30)
        v_ir_total[0].set_color(TEAL)  # V
        v_ir_total[2].set_color(RED_A)  # I
        v_ir_total[3:].set_color(PURPLE)  # R_total
        v_ir_total.move_to(np.array([eq_x_pos, eq_y_pos, 0]))
        
        self.play(FadeInByLetter(v_ir_total))
        self.wait(2.5)
        self.play(
            FadeInByLetter(r_internal_label),
            FadeInByLetter(r1_wire_label),
            FadeInByLetter(r2_wire_label),
            FadeInByLetter(r3_wire_label),
            FadeInByLetter(r4_wire_label),
            run_time=1.5
        )
        
        # Fade out zoom inset and everything in it
        zoom_objects = [point_marker, diagonal_line1, diagonal_line2, zoom_box, nuclei_group]
        zoom_objects.extend(zoom_electrons)
        
        self.play(*[FadeOut(obj) for obj in zoom_objects])
        self.wait(0.5)
        
        # Shift entire circuit diagram left
        circuit_shift_objects = [
            circuit_battery, circuit_wires, circuit_plus, circuit_minus,
            resistor1, resistor2, resistor3, current_arrow, voltage_label,
            current_label, r1_label, r2_label, r3_label, r_internal_label, r1_wire_label, r2_wire_label, r3_wire_label, r4_wire_label
        ]
        
        self.play(*[obj.animate.shift(LEFT*2.5) for obj in circuit_shift_objects])
        self.wait(0.5)
        
        # Expanded equation
        v_expanded = Tex(r"V = I(R_1 + R_2 + R_3 + r_1 + r_2 + r_3 + r_4 + r_{\text{internal}})", 
                        font_size=24)
        v_expanded[0].set_color(TEAL)  # V
        v_expanded[2].set_color(RED_A)  # I
        v_expanded[4:6].set_color(PURPLE)  # R_1
        v_expanded[7:9].set_color(PURPLE)  # R_2
        v_expanded[10:12].set_color(PURPLE)  # R_3
        v_expanded[13:15].set_color(PURPLE)  # R_3
        v_expanded[16:18].set_color(PURPLE)  # R_3
        v_expanded[19:21].set_color(PURPLE)  # R_3
        v_expanded[22:24].set_color(PURPLE)  # R_3
        v_expanded[25:34].set_color(PURPLE)  # R_3
        v_expanded.next_to(v_ir_total, DOWN, buff=0.3)
        
        self.play(FadeInByLetter(v_expanded))
        self.wait(7)
        
        # === PART 9: INTERNAL RESISTANCE OVERLAY ===
        
        # Create overlay background
        overlay = Rectangle(
            width=8, height=7,
            fill_color='#111111',
            fill_opacity=0.9,
            stroke_opacity=1,
            stroke_color = YELLOW_C
        )
        overlay.set_z_index(20)
        
        # Overlay title
        overlay_title = Tex(r"\text{\underline{Internal resistance (of the battery)}}", 
                           font_size=28, color=WHITE)
        overlay_title[0:18].set_color(PURPLE)
        overlay_title.set_z_index(25)
        overlay_title.move_to(UP*2.5)
        
        # Overlay text
        overlay_text1 = Tex(r"\text{Technically, all batteries have } r_{\text{internal}}", 
                           font_size=24, color=WHITE)
        overlay_text1[28:37].set_color(PURPLE)  # r_internal
        overlay_text1.set_z_index(25)
        overlay_text1.next_to(overlay_title, DOWN, buff=0.5)
        
        overlay_text2 = Tex(r"\text{So far, we assumed } r_{\text{internal}} \approx 0", 
                           font_size=24, color=WHITE)
        overlay_text2[15:24].set_color(PURPLE)  # r_internal
        overlay_text2.set_z_index(25)
        overlay_text2.next_to(overlay_text1, DOWN, buff=0.3)
        
        battery_text = Tex(r"\text{3V Battery}", font_size=24, color=WHITE)
        battery_text[0:2].set_color(TEAL)
        battery_condition = Tex(r"\Rightarrow \text{only when no current flows}", font_size=24, color=WHITE)
        battery_condition[11:18].set_color(RED_A)
        battery_text.set_z_index(25)
        battery_condition.set_z_index(25)
        battery_combined = VGroup(battery_text, battery_condition).arrange(RIGHT, buff=0.3).set_z_index(25)
        battery_combined.next_to(overlay_text2, DOWN, buff=0.4)
        
        emf_text = Tex(r"\text{Electromotive force (emf) } \mathcal{E}\text{: overall motion of electrons around entire circuit}", 
                      font_size=22, color=WHITE)
        emf_text.set_z_index(25)
        emf_text[0:24].set_color(TEAL)
        emf_text.next_to(battery_combined, DOWN, buff=0.4)
        
        emf_equation1 = Tex(r"\mathcal{E} = IR_{\text{total}}", font_size=24, color=WHITE)
        emf_equation1[0].set_color(TEAL)  # E (EMF)
        emf_equation1[2].set_color(RED_A)  # I
        emf_equation1[3:10].set_color(PURPLE)  # R_total
        emf_equation1.set_z_index(25)
        emf_equation1.next_to(emf_text, DOWN, buff=0.3)
        
        self.play(DrawBorderThenFill(overlay))
        self.wait(1)
        
        self.play(FadeInByLetter(overlay_title))
        self.wait(3)
        
        self.play(FadeInByLetter(overlay_text1))
        self.wait(2)
        
        self.play(FadeInByLetter(overlay_text2))
        self.wait(8)
        
        self.play(FadeInByLetter(battery_combined[0]))
        self.wait(3)
        self.play(FadeInByLetter(battery_combined[1]))
        self.wait(3)
        self.play(FadeInByLetter(emf_text))
        self.wait(13)
        
        self.play(FadeInByLetter(emf_equation1))
        self.wait(1)
        
        # Transform to expanded EMF equation
        emf_expanded = Tex(r"\mathcal{E} = I(R_1 + R_2 + R_3 + r_{\text{internal}} + r_1 + r_2 + r_3 + r_4)", 
                          font_size=20, color=WHITE)
        emf_expanded[0].set_color(TEAL)  # E (EMF)
        emf_expanded[2].set_color(RED_A)  # I
        emf_expanded[4:6].set_color(PURPLE)  # R_1
        emf_expanded[7:9].set_color(PURPLE)  # R_2
        emf_expanded[10:12].set_color(PURPLE)  # R_3
        emf_expanded[13:22].set_color(PURPLE)  # r_internal
        emf_expanded[23:25].set_color(PURPLE)  # r_1
        emf_expanded[26:28].set_color(PURPLE)  # r_2
        emf_expanded[29:31].set_color(PURPLE)  # r_3
        emf_expanded[32:34].set_color(PURPLE)  # r_4
        emf_expanded.set_z_index(25)
        emf_expanded.move_to(emf_equation1.get_center())
        
        self.play(ReplacementTransform(emf_equation1, emf_expanded))
        self.wait(5)
        
        # Rearrange equation
        emf_rearranged = Tex(r"\mathcal{E} - Ir_{\text{internal}} = I(R_1 + R_2 + R_3 + r_1 + r_2 + r_3 + r_4)", 
                            font_size=20, color=WHITE)
        emf_rearranged[0].set_color(TEAL)  # E (EMF)
        emf_rearranged[2].set_color(RED_A)  # I
        emf_rearranged[3:13].set_color(PURPLE)  # r_internal
        emf_rearranged[13].set_color(RED_A)  # I
        emf_rearranged[15:17].set_color(PURPLE)  # R_1
        emf_rearranged[18:20].set_color(PURPLE)  # R_2
        emf_rearranged[21:23].set_color(PURPLE)  # R_3
        emf_rearranged[24:26].set_color(PURPLE)  # r_1
        emf_rearranged[27:29].set_color(PURPLE)  # r_2
        emf_rearranged[30:32].set_color(PURPLE)  # r_3
        emf_rearranged[33:35].set_color(PURPLE)  # r_4
        emf_rearranged.set_z_index(25)
        emf_rearranged.move_to(emf_expanded.get_center())
        
        self.play(ReplacementTransform(emf_expanded, emf_rearranged))
        self.wait(10)
        
        # Add bracket and label
        bracket = Tex(r"\{", font_size=100, color=WHITE)
        bracket.set_z_index(25)
        bracket.rotate(PI/2)
        bracket.next_to(emf_rearranged, DOWN, buff=0.1).shift(LEFT*1.7)
        
        voltage_applied_text = Tex(r"\text{Voltage applied to circuit}", font_size=20, color=WHITE)
        voltage_applied_text.set_z_index(25)
        voltage_applied_text.next_to(bracket, DOWN, buff=0.1)
        voltage_applied_text[0:7].set_color(TEAL)
        
        self.play(
            DrawBorderThenFill(bracket),
            FadeInByLetter(voltage_applied_text)
        )
        self.wait(25)
        
        # Add assumption text
        assumption_text = Tex(r"\text{For now, we'll assume: } r_{\text{internal}} \approx 0", 
                             font_size=22, color=WHITE)
        assumption_text[19:28].set_color(PURPLE)  # r_internal
        assumption_text.set_z_index(25)
        assumption_text.next_to(voltage_applied_text, DOWN, buff=0.5)
        
        self.play(FadeInByLetter(assumption_text))
        self.wait(16)
        
        # Fade out overlay
        overlay_objects = [overlay, overlay_title, overlay_text1, overlay_text2, 
                          battery_combined, emf_text, emf_rearranged, bracket, 
                          voltage_applied_text, assumption_text]
        
        self.play(*[FadeOut(obj) for obj in overlay_objects])
        self.wait(4)
        
        # === PART 10: CROSS OUT RESISTANCES ===
        
        # Draw lines through resistances in equation
        internal_line = Line(
            start=v_expanded.get_part_by_tex(r"r_{\text{internal}}").get_left(),
            end=v_expanded.get_part_by_tex(r"r_{\text{internal}}").get_right(),
            stroke_color=RED,
            stroke_width=3
        )
        
        self.play(ShowCreation(internal_line),run_time=1)
        self.wait(4)
        
        # Cross out wire resistances
        wire_lines = []
        for r_wire in ["r_1", "r_2", "r_3", "r_4"]:
            try:
                wire_part = v_expanded.get_part_by_tex(r_wire)
                wire_line = Line(
                    start=wire_part.get_left(),
                    end=wire_part.get_right(),
                    stroke_color=RED,
                    stroke_width=3
                )
                wire_lines.append(wire_line)
            except:
                # If exact match doesn't work, create approximate line
                pass
        
        if wire_lines:
            self.play(*[ShowCreation(line) for line in wire_lines],run_time=1)
        self.wait(9)
        
        # Transform to simplified equation
        v_simplified = Tex(r"V = IR_1 + IR_2 + IR_3", font_size=24)
        v_simplified[0].set_color(TEAL)  # V
        v_simplified[2].set_color(RED_A)  # I
        v_simplified[3:5].set_color(PURPLE)  # R_1
        v_simplified[6].set_color(RED_A)  # I
        v_simplified[7:9].set_color(PURPLE)  # R_2
        v_simplified[10].set_color(RED_A)  # I
        v_simplified[11:13].set_color(PURPLE)  # R_3
        v_simplified.move_to(v_expanded.get_center())
        
        self.play(
            ReplacementTransform(v_expanded, v_simplified),
            FadeOut(internal_line),
            *[FadeOut(line) for line in wire_lines]
        )
        
        # Fade out resistance labels from circuit
        self.play(
            FadeOutByLetter(r_internal_label),
            FadeOutByLetter(r1_wire_label),
            FadeOutByLetter(r2_wire_label),
            FadeOutByLetter(r3_wire_label),
            FadeOutByLetter(r4_wire_label)
        )
        self.wait(8)
        
        # === PART 11: POWER EQUATIONS ===
        
        # "Multiply by I:"
        multiply_text = Tex(r"\text{Multiply by } I\text{:}", font_size=22, color=WHITE)
        multiply_text[10].set_color(RED_A)  # I
        multiply_text.next_to(v_simplified, DOWN, buff=0.4)
        
        self.play(FadeInByLetter(multiply_text))
        self.wait(1)
        
        # IV = I²R₁ + I²R₂ + I²R₃
        power_equation = Tex(r"IV = I^2R_1 + I^2R_2 + I^2R_3", font_size=24)
        power_equation[0].set_color(RED_A)  # I
        power_equation[1].set_color(TEAL)  # V
        power_equation[3].set_color(RED_A)  # I
        power_equation[5:7].set_color(PURPLE)  # R_1
        power_equation[8].set_color(RED_A)  # I
        power_equation[10:12].set_color(PURPLE)  # R_2
        power_equation[13].set_color(RED_A)  # I
        power_equation[15:17].set_color(PURPLE)  # R_3
        power_equation.next_to(multiply_text, DOWN, buff=0.3)
        
        self.play(FadeInByLetter(power_equation))
        self.wait(1)
        
        # Fade out multiply text and voltage equation
        self.play(
            FadeOutByLetter(multiply_text),
            FadeOutByLetter(v_simplified)
        )
        
        # Move power equation up
        self.play(power_equation.animate.move_to(v_simplified.get_center()))
        self.wait(4)
        
        # P = P₁ + P₂ + P₃
        power_sum = Tex(r"P = P_1 + P_2 + P_3", font_size=24)
        power_sum[0].set_color(GREEN)  # P
        power_sum[2:4].set_color(GREEN)  # P_1
        power_sum[5:7].set_color(GREEN)  # P_2
        power_sum[8:10].set_color(GREEN)  # P_3
        power_sum.next_to(power_equation, DOWN, buff=0.4)
        
        self.play(FadeInByLetter(power_sum))
        self.wait(7)
        
        # Add P_1 = I^2 R_1 equation briefly
        p1_equation = Tex(r"(P_1 = I^2 R_1, \text{etc.})", font_size=20, color=GREY)
        p1_equation[1:3].set_color(GREEN)  # P_1
        p1_equation[4].set_color(RED_A)  # I
        p1_equation[6:8].set_color(PURPLE)  # R_1
        p1_equation.next_to(power_sum, DOWN, buff=0.3)
        
        self.play(FadeInByLetter(p1_equation))
        self.wait(12)
        
        self.play(FadeOutByLetter(p1_equation))
        self.wait(1)
        self.play(voltage_label.animate.shift(0.3*UP))

        
        # === PART 12: ADD POWER LABELS TO CIRCUIT ===
        
        # Initial static versions for power labels
        battery_power_label_initial = TexText(
            f"$P = {self.current_value.get_value() * voltage:.2f}$ W", 
            font_size=24
        ).set_color(GREEN).next_to(voltage_label, DOWN, buff=0.2)
        
        p1_label_initial = TexText(
            f"$P_1 = {self.current_value.get_value()**2 * self.r1_value.get_value():.2f}$ W", 
            font_size=24
        ).set_color(GREEN).next_to(r1_label, DOWN, buff=0.2)
        
        p2_label_initial = TexText(
            f"$P_2 = {self.current_value.get_value()**2 * self.r2_value.get_value():.2f}$ W", 
            font_size=24
        ).set_color(GREEN).next_to(r2_label, DOWN, buff=0.2)
        
        p3_label_initial = TexText(
            f"$P_3 = {self.current_value.get_value()**2 * self.r3_value.get_value():.2f}$ W", 
            font_size=24
        ).set_color(GREEN).next_to(r3_label, DOWN, buff=0.2)
        
        # Updating versions (will be added later)
        battery_power_label = always_redraw(lambda: TexText(
            f"$P = {self.current_value.get_value() * voltage:.2f}$ W", 
            font_size=24
        ).set_color(GREEN).next_to(voltage_label, DOWN, buff=0.2))
        
        p1_label = always_redraw(lambda: TexText(
            f"$P_1 = {self.current_value.get_value()**2 * self.r1_value.get_value():.2f}$ W", 
            font_size=24
        ).set_color(GREEN).next_to(r1_label, DOWN, buff=0.2))
        
        p2_label = always_redraw(lambda: TexText(
            f"$P_2 = {self.current_value.get_value()**2 * self.r2_value.get_value():.2f}$ W", 
            font_size=24
        ).set_color(GREEN).next_to(r2_label, DOWN, buff=0.2))
        
        p3_label = always_redraw(lambda: TexText(
            f"$P_3 = {self.current_value.get_value()**2 * self.r3_value.get_value():.2f}$ W", 
            font_size=24
        ).set_color(GREEN).next_to(r3_label, DOWN, buff=0.2))
        
        self.play(
            FadeInByLetter(battery_power_label_initial),
        )
        self.wait(1)
        self.play(
            FadeInByLetter(p1_label_initial),
            FadeInByLetter(p2_label_initial),
            FadeInByLetter(p3_label_initial)
        )
        self.wait(10)
        # Replace with updating versions before varying resistances
        self.add(battery_power_label, p1_label, p2_label, p3_label)
        self.remove(battery_power_label_initial, p1_label_initial, p2_label_initial, p3_label_initial)
        
        # === PART 13: VARY RESISTANCES ===
        
        # Highlight R1 and vary
        r1_highlight = Rectangle(
            width=3.5, height=0.8,
            stroke_color=YELLOW,
            stroke_width=3,
            fill_opacity=0
        )
        r1_highlight.surround(r1_label, buff=0.1)
        
        self.play(ShowCreation(r1_highlight))
        self.wait(0.5)
        
        # Update current calculation function
        def update_current_and_drift():
            total_resistance = (self.r1_value.get_value() + 
                              self.r2_value.get_value() + 
                              self.r3_value.get_value())
            current = voltage / total_resistance
            self.current_value.set_value(current)
            self.current_drift_multiplier = current * 2.5
        
        # Vary R1 from 1.0 to 2.5
        def r1_updater(mob, dt):
            update_current_and_drift()
        
        self.r1_value.add_updater(r1_updater)
        
        self.play(
            self.r1_value.animate.set_value(2.5),
            run_time=2,
            rate_func=smooth
        )
        self.wait(1)
        
        self.play(FadeOut(r1_highlight))
        self.wait(0.5)
        
        # Highlight R2 and vary
        r2_highlight = Rectangle(
            width=3.5, height=0.8,
            stroke_color=YELLOW,
            stroke_width=3,
            fill_opacity=0
        )
        r2_highlight.surround(r2_label, buff=0.1)
        
        self.play(ShowCreation(r2_highlight))
        self.wait(0.5)
        
        # Vary R2 from 3.0 to 1.5
        self.play(
            self.r2_value.animate.set_value(1.5),
            run_time=2,
            rate_func=smooth
        )
        self.wait(1)
        
        self.play(FadeOut(r2_highlight))
        self.wait(0.5)

        # Highlight R2 and vary
        r3_highlight = Rectangle(
            width=3.5, height=0.8,
            stroke_color=YELLOW,
            stroke_width=3,
            fill_opacity=0
        )
        r3_highlight.surround(r3_label, buff=0.1)
        
        self.play(ShowCreation(r3_highlight))
        self.wait(0.5)
        
        # Vary R2 from 3.0 to 1.5
        self.play(
            self.r3_value.animate.set_value(10),
            run_time=2,
            rate_func=smooth
        )
        self.wait(1)
        
        self.play(FadeOut(r3_highlight))
        self.wait(6)
        
        # Remove updater
        self.r1_value.remove_updater(r1_updater)
        
        # === PART 14: WORK AND ENERGY OVER TIME ===
        
        # Energy equations
        energy_equation = Tex(r"P\Delta t = P_1\Delta t + P_2\Delta t + P_3\Delta t", font_size=22)
        energy_equation[0].set_color(GREEN)  # P
        energy_equation[1:3].set_color(PURPLE_A)  # \Delta t
        energy_equation[4:6].set_color(GREEN)  # P_1
        energy_equation[6:8].set_color(PURPLE_A)  # \Delta t
        energy_equation[9:11].set_color(GREEN)  # P_2
        energy_equation[11:13].set_color(PURPLE_A)  # \Delta t
        energy_equation[14:16].set_color(GREEN)  # P_3
        energy_equation[16:18].set_color(PURPLE_A)  # \Delta t
        energy_equation.next_to(power_sum, DOWN, buff=0.4)
        
        self.play(FadeInByLetter(energy_equation))
        self.wait(2)
        
        work_equation = Tex(r"W = W_1 + W_2 + W_3", font_size=24)
        work_equation[0].set_color(BLUE)  # W
        work_equation[2:4].set_color(BLUE)  # W_1
        work_equation[5:7].set_color(BLUE)  # W_2
        work_equation[8:10].set_color(BLUE)  # W_3
        work_equation.next_to(energy_equation, DOWN, buff=0.3)
        
        self.play(FadeInByLetter(work_equation))
        self.wait(0.5)
        
        # Add W_1 = P_1 \Delta t equation briefly
        w1_equation = Tex(r"(W_1 = P_1 \Delta t, \text{etc.})", font_size=20, color=GREY)
        w1_equation[1:3].set_color(BLUE)  # W_1
        w1_equation[4:6].set_color(GREEN)  # P_1
        w1_equation[6:8].set_color(PURPLE_A)  # \Delta t
        w1_equation.next_to(work_equation, DOWN, buff=0.3)
        
        self.play(FadeInByLetter(w1_equation))
        self.wait(1)
        
        self.play(FadeOutByLetter(w1_equation))
        self.wait(1)
        
        # === PART 15: TIME CONTROL AND WORK CALCULATION ===
        
        # Pause/Play button in center of circuit
        pause_button = Circle(radius=0.3, color=BLUE, fill_opacity=0.8)
        pause_lines = VGroup(
            Line(start=UP*0.15 + LEFT*0.08, end=DOWN*0.15 + LEFT*0.08, stroke_width=4, color=WHITE),
            Line(start=UP*0.15 + RIGHT*0.08, end=DOWN*0.15 + RIGHT*0.08, stroke_width=4, color=WHITE)
        )
        pause_symbol = VGroup(pause_button, pause_lines)
        pause_symbol.move_to(np.array([-2, 0, 0]))
        
        # Time display
        time_display = always_redraw(lambda: TexText(
            f"$t = {self.time_value.get_value():.1f}$ s", 
            font_size=32
        ).set_color(PURPLE_A).next_to(pause_symbol, DOWN, buff=0.3))

        time_display_initial = TexText(
            f"$t = {self.time_value.get_value():.1f}$ s", 
            font_size=32
        ).set_color(PURPLE_A).next_to(pause_symbol, DOWN, buff=0.3)
        


        self.play(
            DrawBorderThenFill(pause_symbol),
            FadeInByLetter(time_display_initial)
        )
        self.add(time_display)
        self.remove(time_display_initial)
        
        # Initial static versions for work labels
        w1_label_initial = TexText(
            f"$W_1 = {(self.current_value.get_value()**2 * self.r1_value.get_value() * self.time_value.get_value()):.2f}$ J", 
            font_size=24
        ).set_color(BLUE).next_to(p1_label, DOWN, buff=0.2)
        
        w2_label_initial = TexText(
            f"$W_2 = {(self.current_value.get_value()**2 * self.r2_value.get_value() * self.time_value.get_value()):.2f}$ J", 
            font_size=24
        ).set_color(BLUE).next_to(p2_label, DOWN, buff=0.2)
        
        w3_label_initial = TexText(
            f"$W_3 = {(self.current_value.get_value()**2 * self.r3_value.get_value() * self.time_value.get_value()):.2f}$ J", 
            font_size=24
        ).set_color(BLUE).next_to(p3_label, DOWN, buff=0.2)
        
        # Battery work label
        battery_work_label_initial = TexText(
            f"$W = {(self.current_value.get_value() * voltage * self.time_value.get_value()):.2f}$ J", 
            font_size=24
        ).set_color(BLUE).next_to(battery_power_label, DOWN, buff=0.2)
        
        # Updating versions (will be added later)
        w1_label = always_redraw(lambda: TexText(
            f"$W_1 = {(self.current_value.get_value()**2 * self.r1_value.get_value() * self.time_value.get_value()):.2f}$ J", 
            font_size=24
        ).set_color(BLUE).next_to(p1_label, DOWN, buff=0.2))
        
        w2_label = always_redraw(lambda: TexText(
            f"$W_2 = {(self.current_value.get_value()**2 * self.r2_value.get_value() * self.time_value.get_value()):.2f}$ J", 
            font_size=24
        ).set_color(BLUE).next_to(p2_label, DOWN, buff=0.2))
        
        w3_label = always_redraw(lambda: TexText(
            f"$W_3 = {(self.current_value.get_value()**2 * self.r3_value.get_value() * self.time_value.get_value()):.2f}$ J", 
            font_size=24
        ).set_color(BLUE).next_to(p3_label, DOWN, buff=0.2))
        
        battery_work_label = always_redraw(lambda: TexText(
            f"$W = {(self.current_value.get_value() * voltage * self.time_value.get_value()):.2f}$ J", 
            font_size=24
        ).set_color(BLUE).next_to(battery_power_label, DOWN, buff=0.2))
        
        self.play(
            FadeInByLetter(w1_label_initial),
            FadeInByLetter(w2_label_initial),
            FadeInByLetter(w3_label_initial),
            FadeInByLetter(battery_work_label_initial)
        )
        self.wait(0.5)
        
        # Replace with updating versions before starting timer
        self.add(w1_label, w2_label, w3_label, battery_work_label)
        self.remove(w1_label_initial, w2_label_initial, w3_label_initial, battery_work_label_initial)
        
        # Transform pause to play button
        play_button = Circle(radius=0.3, color=GREEN, fill_opacity=0.8)
        play_triangle = Polygon(
            LEFT*0.1 + DOWN*0.15,
            LEFT*0.1 + UP*0.15,
            RIGHT*0.2,
            fill_color=WHITE,
            fill_opacity=1,
            stroke_width=0
        )
        play_symbol = VGroup(play_button, play_triangle)
        play_symbol.move_to(pause_symbol.get_center())

        pause_button2 = Circle(radius=0.3, color=BLUE, fill_opacity=0.8)
        pause_lines2 = VGroup(
            Line(start=UP*0.15 + LEFT*0.08, end=DOWN*0.15 + LEFT*0.08, stroke_width=4, color=WHITE),
            Line(start=UP*0.15 + RIGHT*0.08, end=DOWN*0.15 + RIGHT*0.08, stroke_width=4, color=WHITE)
        )
        pause_symbol2 = VGroup(pause_button2, pause_lines2)
        pause_symbol2.move_to(np.array([-2, 0, 0]))
        
        self.play(ReplacementTransform(pause_symbol, play_symbol),run_time=0.5)
        # self.wait(0.5)
        
        # Start timer - time increases for 3 seconds
        self.play(
            self.time_value.animate.set_value(4.0),
            rate_func=linear,
            run_time=4
        )
        
        # Stop timer and transform back to pause
        self.play(ReplacementTransform(play_symbol, pause_symbol2),run_time=0.5)
        self.wait(1)
        
        # === PART 16: FINAL FADE OUT ===
        
        # Create final static versions of updating objects
        current_label_final = TexText(
            f"$I = {self.current_value.get_value():.2f}$ A", 
            font_size=24
        ).set_color(RED_A).next_to(current_arrow, UP, buff=0.1)
        
        r1_label_final = TexText(
            f"$R_1 = {self.r1_value.get_value():.1f}$ $\\Omega$", 
            font_size=24
        ).set_color(PURPLE).next_to(resistor1, RIGHT, buff=0.1).shift(0.4*UP)
        
        r2_label_final = TexText(
            f"$R_2 = {self.r2_value.get_value():.1f}$ $\\Omega$", 
            font_size=24
        ).set_color(PURPLE).next_to(resistor2, RIGHT, buff=0.1).shift(0.4*UP)
        
        r3_label_final = TexText(
            f"$R_3 = {self.r3_value.get_value():.1f}$ $\\Omega$", 
            font_size=24
        ).set_color(PURPLE).next_to(resistor3, RIGHT, buff=0.1).shift(0.4*UP)
        
        battery_power_label_final = TexText(
            f"$P = {self.current_value.get_value() * voltage:.2f}$ W", 
            font_size=24
        ).set_color(GREEN).next_to(voltage_label, DOWN, buff=0.2)
        
        p1_label_final = TexText(
            f"$P_1 = {self.current_value.get_value()**2 * self.r1_value.get_value():.2f}$ W", 
            font_size=24
        ).set_color(GREEN).next_to(r1_label, DOWN, buff=0.2)
        
        p2_label_final = TexText(
            f"$P_2 = {self.current_value.get_value()**2 * self.r2_value.get_value():.2f}$ W", 
            font_size=24
        ).set_color(GREEN).next_to(r2_label, DOWN, buff=0.2)
        
        p3_label_final = TexText(
            f"$P_3 = {self.current_value.get_value()**2 * self.r3_value.get_value():.2f}$ W", 
            font_size=24
        ).set_color(GREEN).next_to(r3_label, DOWN, buff=0.2)
        
        w1_label_final = TexText(
            f"$W_1 = {(self.current_value.get_value()**2 * self.r1_value.get_value() * self.time_value.get_value()):.2f}$ J", 
            font_size=24
        ).set_color(BLUE).next_to(p1_label, DOWN, buff=0.2)
        
        w2_label_final = TexText(
            f"$W_2 = {(self.current_value.get_value()**2 * self.r2_value.get_value() * self.time_value.get_value()):.2f}$ J", 
            font_size=24
        ).set_color(BLUE).next_to(p2_label, DOWN, buff=0.2)
        
        w3_label_final = TexText(
            f"$W_3 = {(self.current_value.get_value()**2 * self.r3_value.get_value() * self.time_value.get_value()):.2f}$ J", 
            font_size=24
        ).set_color(BLUE).next_to(p3_label, DOWN, buff=0.2)
        
        battery_work_label_final = TexText(
            f"$W = {(self.current_value.get_value() * voltage * self.time_value.get_value()):.2f}$ J", 
            font_size=24
        ).set_color(BLUE).next_to(battery_power_label, DOWN, buff=0.2)
        
        time_display_final = TexText(
            f"$t = {self.time_value.get_value():.1f}$ s", 
            font_size=32
        ).set_color(PURPLE_A).next_to(pause_symbol, DOWN, buff=0.3)
        
        # Replace updating objects with final static versions
        self.add(current_label_final, r1_label_final, r2_label_final, r3_label_final,
                battery_power_label_final, p1_label_final, p2_label_final, p3_label_final,
                w1_label_final, w2_label_final, w3_label_final, battery_work_label_final, time_display_final)
        self.remove(current_label, r1_label, r2_label, r3_label,
                   battery_power_label, p1_label, p2_label, p3_label,
                   w1_label, w2_label, w3_label, battery_work_label, time_display)
        
        # Collect all objects for fade out
        circuit_objects = [
            circuit_battery, circuit_wires, circuit_plus, circuit_minus,
            resistor1, resistor2, resistor3, current_arrow, voltage_label,
            pause_symbol2
        ]
        
        text_objects = [
            v_ir_total, power_equation, power_sum, energy_equation,
            work_equation, current_label_final, r1_label_final, r2_label_final, r3_label_final,
            battery_power_label_final, p1_label_final, p2_label_final, p3_label_final,
            w1_label_final, w2_label_final, w3_label_final, battery_work_label_final, time_display_final
        ]
        
        self.play(
            *[UnDrawBorderThenFadeFill(obj, run_time=1.5) for obj in circuit_objects],
            *[UnDrawBorderThenFadeFill(obj, run_time=1.5) for obj in text_objects]
        )
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.wait(1)


class Energy4(InteractiveScene):
    def construct(self):
        # Initialize electron motion control
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_7_Energy/audio/Lecture_7_energy_audacity_4.mp3')        

        self.electron_motion_enabled = False
        
        # === PART 0: ADD TITLE ===
        
        title = TexText("Where does the Work $W$ go?", font_size=42, color=WHITE)
        title[12:17].set_color(BLUE)
        title.to_edge(UP, buff=0.5)
        
        self.play(FadeInByLetter(title))
        self.wait(1)
        
        # === PART 1: CREATE SINGLE RESISTOR CIRCUIT ===
        
        # Create vertical circuit diagram battery symbol
        line1 = Line(start=np.array([-0.25, -0.25, 0]), end=np.array([0.25, -0.25, 0]), stroke_width=3, color=WHITE)
        line2 = Line(start=np.array([-0.4, -0.1, 0]), end=np.array([0.4, -0.1, 0]), stroke_width=3, color=WHITE)
        line3 = Line(start=np.array([-0.25, 0.1, 0]), end=np.array([0.25, 0.1, 0]), stroke_width=3, color=WHITE)
        line4 = Line(start=np.array([-0.4, 0.25, 0]), end=np.array([0.4, 0.25, 0]), stroke_width=3, color=WHITE)
        
        connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), stroke_width=2, color=WHITE)
        
        circuit_battery = VGroup(line1, line2, line3, line4, connecting_line)
        circuit_battery.move_to(np.array([-2.5, 0, 0]))
        
        # Create single resistor symbol
        resistor = Rectangle(
            width=0.4,
            height=1.0,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        ).move_to(np.array([2.5, 0, 0]))
        
        # Create connecting wires for smaller circuit
        wire_top_from_battery = Line(
            start=np.array([-2.5, 0.25, 0]),
            end=np.array([-2.5, 1.5, 0]),
            stroke_color=WHITE,
            stroke_width=4
        )
        
        wire_bottom_from_battery = Line(
            start=np.array([-2.5, -0.25, 0]),
            end=np.array([-2.5, -1.5, 0]),
            stroke_color=WHITE,
            stroke_width=4
        )
        
        wire_top_horizontal = Line(
            start=np.array([-2.5, 1.5, 0]),
            end=np.array([2.5, 1.5, 0]),
            stroke_color=WHITE,
            stroke_width=4
        )
        
        wire_bottom_horizontal = Line(
            start=np.array([-2.5, -1.5, 0]),
            end=np.array([2.5, -1.5, 0]),
            stroke_color=WHITE,
            stroke_width=4
        )
        
        wire_right_top = Line(
            start=np.array([2.5, 0.5, 0]),
            end=np.array([2.5, 1.5, 0]),
            stroke_color=WHITE,
            stroke_width=4
        )
        
        wire_right_bottom = Line(
            start=np.array([2.5, -0.5, 0]),
            end=np.array([2.5, -1.5, 0]),
            stroke_color=WHITE,
            stroke_width=4
        )
        
        circuit_wires = VGroup(wire_top_from_battery, wire_bottom_from_battery, 
                              wire_top_horizontal, wire_bottom_horizontal,
                              wire_right_top, wire_right_bottom)
        
        # Add + and - signs to circuit diagram
        circuit_plus = TexText("+", font_size=16).set_color(RED)
        circuit_plus.next_to(line4, UP, buff=0.1).shift(0.12*RIGHT)
        
        circuit_minus = TexText(r"$-$", font_size=16).set_color(BLUE)
        circuit_minus.next_to(line1, DOWN, buff=0.1).shift(0.12*RIGHT)
        
        # === PART 2: CREATE ZOOM BOX AND LARGER INSET ===
        
        measurement_point = np.array([2.5, 0.3, 0])
        point_marker = TexText(r"$\times$", font_size=24).set_color(YELLOW)
        point_marker.move_to(measurement_point)
        point_marker.set_z_index(15)
        
        zoom_box_center = np.array([-5, -1, 0])
        zoom_box = Rectangle(
            width=3.5, height=4.0,  # Larger than previous scene
            stroke_color=YELLOW,
            stroke_width=3,
            fill_opacity=0
        )
        zoom_box.move_to(zoom_box_center)
        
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
        
        # === PART 3: CREATE ZOOMED-IN CONDUCTOR WITH ELECTRONS ===
        
        def create_nucleus():
            nucleus_core = GlowDot(radius=0.08, color=RED_C, glow_factor=1.5)
            proton1 = GlowDot(radius=0.03, color=RED_C, glow_factor=1.2).shift(0.04*UP + 0.02*LEFT)
            proton2 = GlowDot(radius=0.03, color=RED_C, glow_factor=1.2).shift(0.04*DOWN + 0.02*RIGHT)
            neutron1 = GlowDot(radius=0.03, color=GREEN_C, glow_factor=1.2).shift(0.02*UP + 0.04*RIGHT)
            neutron2 = GlowDot(radius=0.03, color=GREEN_C, glow_factor=1.2).shift(0.04*DOWN + 0.02*LEFT)
            return Group(nucleus_core, proton1, proton2, neutron1, neutron2)
        
        nuclei_group = Group()
        nucleus_rows = 9
        nucleus_cols = 5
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
        
        zoom_electrons = []
        num_zoom_electrons = 25
        
        conductor_left_x = zoom_box.get_left()[0] + 0.2
        conductor_right_x = zoom_box.get_right()[0] - 0.2
        conductor_top_y = zoom_box.get_top()[1] - 0.2
        conductor_bottom_y = zoom_box.get_bottom()[1] + 0.2
        
        # Create more evenly distributed electrons
        electron_cols = 5
        electron_rows = 5
        for i in range(num_zoom_electrons):
            electron = GlowDot(radius=0.06, color=BLUE_C, glow_factor=1.8)
            
            # Use grid-based positioning with small random offsets
            col = i % electron_cols
            row = i // electron_cols
            
            base_x = conductor_left_x + (conductor_right_x - conductor_left_x) * (col + 0.5) / electron_cols
            base_y = conductor_bottom_y + (conductor_top_y - conductor_bottom_y) * (row + 0.5) / electron_rows
            
            # Add small random offset to avoid perfect grid
            x_pos = base_x + np.random.uniform(-0.1, 0.1)
            y_pos = base_y + np.random.uniform(-0.1, 0.1)
            
            # Ensure electrons stay within bounds
            x_pos = np.clip(x_pos, conductor_left_x + 0.05, conductor_right_x - 0.05)
            y_pos = np.clip(y_pos, conductor_bottom_y + 0.05, conductor_top_y - 0.05)
            
            electron.move_to(np.array([x_pos, y_pos, 0]))
            electron.set_z_index(15)
            zoom_electrons.append(electron)
        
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
        
        # === PART 4: SET UP PHYSICS VALUES WITH UPDATERS ===
        
        voltage = 3.0  # V
        self.resistance_value = ValueTracker(2.0)  # Ohms
        self.current_value = ValueTracker(voltage / 2.0)  # A
        self.time_value = ValueTracker(0.0)  # Time tracker for work calculations
        
        # Initial static versions for animation
        voltage_label_initial = TexText("$V = 3.0$ V", font_size=24).set_color(TEAL)
        voltage_label_initial.next_to(circuit_battery, RIGHT, buff=0.3).shift(0.25*UP)
        
        battery_power_label_initial = TexText(
            f"$P = {self.current_value.get_value() * voltage:.2f}$ W", 
            font_size=24
        ).set_color(GREEN).next_to(voltage_label_initial, DOWN, buff=0.1)
        
        battery_work_label_initial = TexText(
            f"$W = {(self.current_value.get_value() * voltage * self.time_value.get_value()):.2f}$ J", 
            font_size=24
        ).set_color(BLUE).next_to(battery_power_label_initial, DOWN, buff=0.1)
        
        resistance_label_initial = TexText(
            f"$R = {self.resistance_value.get_value():.2f}$ $\\Omega$", 
            font_size=24
        ).set_color(PURPLE).next_to(resistor, RIGHT, buff=0.3).shift(0.25*UP)
        
        resistor_power_label_initial = TexText(
            f"$P = {self.current_value.get_value()**2 * self.resistance_value.get_value():.2f}$ W", 
            font_size=24
        ).set_color(GREEN).next_to(resistance_label_initial, DOWN, buff=0.1)
        
        resistor_work_label_initial = TexText(
            f"$W = {(self.current_value.get_value()**2 * self.resistance_value.get_value() * self.time_value.get_value()):.2f}$ J", 
            font_size=24
        ).set_color(BLUE).next_to(resistor_power_label_initial, DOWN, buff=0.1)
        
        current_arrow = Arrow(
            start=np.array([-1, 2, 0]),
            end=np.array([1, 2, 0]),
            stroke_width=3,
            color=RED_A
        ).set_color(RED_A)
        
        current_label_initial = TexText(
            f"$I = {self.current_value.get_value():.2f}$ A", 
            font_size=24
        ).set_color(RED_A).next_to(current_arrow, UP, buff=0.1)
        
        # Updating versions (will be added later)
        voltage_label = always_redraw(lambda: TexText(
            "$V = 3.0$ V", 
            font_size=24
        ).set_color(TEAL).next_to(circuit_battery, RIGHT, buff=0.3).shift(0.25*UP))
        
        battery_power_label = always_redraw(lambda: TexText(
            f"$P = {self.current_value.get_value() * voltage:.2f}$ W", 
            font_size=24
        ).set_color(GREEN).next_to(voltage_label, DOWN, buff=0.1))
        
        battery_work_label = always_redraw(lambda: TexText(
            f"$W = {(self.current_value.get_value() * voltage * self.time_value.get_value()):.2f}$ J", 
            font_size=24
        ).set_color(BLUE).next_to(battery_power_label, DOWN, buff=0.1))
        
        resistance_label = always_redraw(lambda: TexText(
            f"$R = {self.resistance_value.get_value():.2f}$ $\\Omega$", 
            font_size=24
        ).set_color(PURPLE).next_to(resistor, RIGHT, buff=0.3).shift(0.25*UP))
        
        resistor_power_label = always_redraw(lambda: TexText(
            f"$P = {self.current_value.get_value()**2 * self.resistance_value.get_value():.2f}$ W", 
            font_size=24
        ).set_color(GREEN).next_to(resistance_label, DOWN, buff=0.1))
        
        resistor_work_label = always_redraw(lambda: TexText(
            f"$W = {(self.current_value.get_value()**2 * self.resistance_value.get_value() * self.time_value.get_value()):.2f}$ J", 
            font_size=24
        ).set_color(BLUE).next_to(resistor_power_label, DOWN, buff=0.1))
        
        current_label = always_redraw(lambda: TexText(
            f"$I = {self.current_value.get_value():.2f}$ A", 
            font_size=24
        ).set_color(RED_A).next_to(current_arrow, UP, buff=0.1))
        
        # Function to update current based on resistance
        def update_current():
            current = voltage / self.resistance_value.get_value()
            self.current_value.set_value(current)
            self.current_drift_multiplier = current * 2.5
        
        # === PART 5: SET UP ELECTRON DRIFT ANIMATION ===
        
        self.base_drift_speed = 0.5
        self.current_drift_multiplier = self.current_value.get_value()
        random_strength = 0.15
        self.electron_motion_enabled = False
        
        def create_zoom_electron_updater(electron_mob):
            def electron_updater(mob, dt):
                current_pos = mob.get_center()
                if self.electron_motion_enabled == True:
                    drift_dy = self.base_drift_speed * self.current_drift_multiplier * dt
                else:
                    # ZERO drift when paused - only random movement
                    drift_dy = 0

                random_dx = random_strength * dt * (np.random.random() - 0.5)
                random_dy = random_strength * dt * (np.random.random() - 0.5)
                
                new_x = current_pos[0] + random_dx
                new_y = current_pos[1] + drift_dy + random_dy
                
                if new_y > conductor_top_y:
                    new_y = conductor_bottom_y + (new_y - conductor_top_y)
                elif new_y < conductor_bottom_y:
                    new_y = conductor_top_y + (new_y - conductor_bottom_y)
                
                if new_x > conductor_right_x:
                    new_x = conductor_right_x - 0.05
                elif new_x < conductor_left_x:
                    new_x = conductor_left_x + 0.05
                
                mob.move_to(np.array([new_x, new_y, 0]))
            
            return electron_updater
        
        for electron in zoom_electrons:
            electron.add_updater(create_zoom_electron_updater(electron))
        
        # === PART 6: FADE IN INITIAL CIRCUIT ===
        
        self.play(
            FadeIn(circuit_battery),
            FadeIn(circuit_wires),
            FadeIn(circuit_plus),
            FadeIn(circuit_minus),
            FadeIn(resistor),
            run_time=1
        )
        
        self.play(
            FadeIn(point_marker),
            ShowCreation(diagonal_line1),
            ShowCreation(diagonal_line2),
            ShowCreation(zoom_box),
            FadeIn(nuclei_group),
            *[FadeIn(electron) for electron in zoom_electrons],
            run_time=1
        )
        self.wait(0.5)
        

        
        # === PART 7: PAUSE/PLAY BUTTON AND TIME DISPLAY ===
        
        pause_button = Circle(radius=0.25, color=BLUE, fill_opacity=0.8)
        pause_lines = VGroup(
            Line(start=UP*0.12 + LEFT*0.06, end=DOWN*0.12 + LEFT*0.06, stroke_width=4, color=WHITE),
            Line(start=UP*0.12 + RIGHT*0.06, end=DOWN*0.12 + RIGHT*0.06, stroke_width=4, color=WHITE)
        )
        pause_symbol = VGroup(pause_button, pause_lines)
        pause_symbol.move_to(np.array([0, 0, 0]))
        
        # Time display
        time_display = always_redraw(lambda: TexText(
            f"$t = {self.time_value.get_value():.1f}$ s", 
            font_size=32
        ).set_color(PURPLE_A).next_to(pause_symbol, DOWN, buff=0.2))
        time_display_initial = TexText(
            f"$t = {self.time_value.get_value():.1f}$ s", 
            font_size=32
        ).set_color(PURPLE_A).next_to(pause_symbol, DOWN, buff=0.2)

        self.play(
            DrawBorderThenFill(current_arrow),
            FadeInByLetter(current_label_initial),
            FadeInByLetter(voltage_label_initial),
            FadeInByLetter(battery_power_label_initial),
            FadeInByLetter(battery_work_label_initial),
            FadeInByLetter(resistance_label_initial),
            FadeInByLetter(resistor_power_label_initial),
            FadeInByLetter(resistor_work_label_initial),
            DrawBorderThenFill(pause_symbol),
            FadeInByLetter(time_display_initial),
            run_time=1.5
        )
        self.wait(5)
        
        # Replace with updating versions
        self.add(current_label, voltage_label, battery_power_label, battery_work_label,
                resistance_label, resistor_power_label, resistor_work_label)
        self.remove(current_label_initial, voltage_label_initial, battery_power_label_initial, 
                   battery_work_label_initial, resistance_label_initial, resistor_power_label_initial, 
                   resistor_work_label_initial)

        self.add(time_display)
        self.remove(time_display_initial)
        self.wait(1)
        
        # === PART 8: TRANSFORM TO PLAY AND START TIMER ===
        
        play_button = Circle(radius=0.25, color=GREEN, fill_opacity=0.8)
        play_triangle = Polygon(
            LEFT*0.08 + DOWN*0.12,
            LEFT*0.08 + UP*0.12,
            RIGHT*0.15,
            fill_color=WHITE,
            fill_opacity=1,
            stroke_width=0
        )
        play_symbol = VGroup(play_button, play_triangle)
        play_symbol.move_to(pause_symbol.get_center())
        
        # Create pause button copies for transformations
        pause_button2 = Circle(radius=0.3, color=BLUE, fill_opacity=0.8)
        pause_lines2 = VGroup(
            Line(start=UP*0.12 + LEFT*0.06, end=DOWN*0.12 + LEFT*0.06, stroke_width=4, color=WHITE),
            Line(start=UP*0.12 + RIGHT*0.06, end=DOWN*0.12 + RIGHT*0.06, stroke_width=4, color=WHITE)
        )
        pause_symbol2 = VGroup(pause_button2, pause_lines2)
        pause_symbol2.move_to(pause_symbol.get_center())
        
        pause_button3 = Circle(radius=0.3, color=BLUE, fill_opacity=0.8)
        pause_lines3 = VGroup(
            Line(start=UP*0.12 + LEFT*0.06, end=DOWN*0.12 + LEFT*0.06, stroke_width=4, color=WHITE),
            Line(start=UP*0.12 + RIGHT*0.06, end=DOWN*0.12 + RIGHT*0.06, stroke_width=4, color=WHITE)
        )
        pause_symbol3 = VGroup(pause_button3, pause_lines3)
        pause_symbol3.move_to(pause_symbol.get_center())
        
        # Create second play button copy for second timer
        play_button2 = Circle(radius=0.3, color=GREEN, fill_opacity=0.8)
        play_triangle2 = Polygon(
            LEFT*0.08 + DOWN*0.12,
            LEFT*0.08 + UP*0.12,
            RIGHT*0.15,
            fill_color=WHITE,
            fill_opacity=1,
            stroke_width=0
        )
        play_symbol2 = VGroup(play_button2, play_triangle2)
        play_symbol2.move_to(pause_symbol.get_center())
        
        # Create final pause button copy
        pause_button4 = Circle(radius=0.3, color=BLUE, fill_opacity=0.8)
        pause_lines4 = VGroup(
            Line(start=UP*0.12 + LEFT*0.06, end=DOWN*0.12 + LEFT*0.06, stroke_width=4, color=WHITE),
            Line(start=UP*0.12 + RIGHT*0.06, end=DOWN*0.12 + RIGHT*0.06, stroke_width=4, color=WHITE)
        )
        pause_symbol4 = VGroup(pause_button4, pause_lines4)
        pause_symbol4.move_to(pause_symbol.get_center())
        
        self.play(ReplacementTransform(pause_symbol, play_symbol))
        
        # Enable electron motion when play button is active
        self.electron_motion_enabled = True
        
        # Create gradual heating effect during timer - affect zoom box, resistor, and circuit
        def create_heating_updater(mob, max_intensity=0.3):
            def heating_updater(mob_inner, dt):
                progress = self.time_value.get_value() / 5.0  # 5 second timer
                heat_color = interpolate_color('#111111', interpolate_color(ORANGE, RED, 0.3), min(progress * max_intensity, 1))
                mob_inner.set_fill(heat_color, opacity=0.3)
            return heating_updater
        
        def create_circuit_heating_updater(mob, max_intensity=0.3):
            def heating_updater(mob_inner, dt):
                progress = self.time_value.get_value() / 5.0  # 5 second timer
                heat_color = interpolate_color(WHITE, interpolate_color(ORANGE, RED, 0.3), min(progress * max_intensity, 1))
                mob_inner.set_color(heat_color)
            return heating_updater
        
        # Add heating updaters - to zoom box, resistor, and circuit
        zoom_box.add_updater(create_heating_updater(zoom_box))
        resistor.add_updater(create_heating_updater(resistor))
        
        # Add circuit heating
        circuit_objects = [circuit_battery, circuit_wires, circuit_plus, circuit_minus]
        for obj in circuit_objects:
            if hasattr(obj, 'set_color'):
                obj.add_updater(create_circuit_heating_updater(obj))
        # Start timer for 5 seconds
        self.play(
            self.time_value.animate.set_value(5.0),
            rate_func=linear,
            run_time=5
        )
        self.electron_motion_enabled = False

        # Stop timer and transform back to pause
        self.play(ReplacementTransform(play_symbol, pause_symbol2))
        self.wait(1)
        
        # Disable electron motion when paused
        
        # Remove heating updaters
        zoom_box.clear_updaters()
        resistor.clear_updaters()
        
        # Clear circuit heating updaters
        circuit_objects = [circuit_battery, circuit_wires, circuit_plus, circuit_minus]
        for obj in circuit_objects:
            if hasattr(obj, 'clear_updaters'):
                obj.clear_updaters()
        
        # === PART 9: ADD HEAT LABEL AND ARROW ===
        
        heat_label = TexText("Energy lost as heat", font_size=24, color=RED_A)
        heat_label[0:6].set_color(BLUE)
        heat_label.next_to(zoom_box, DOWN, buff=0.3)
        
        # Create heat arrow pointing from W label (left to right)
        heat_arrow_initial = Arrow(
            start=resistor_work_label.get_right() + np.array([0.2, 0, 0]),
            end=resistor_work_label.get_right() + np.array([1.0, 0, 0]),
            stroke_width=3,
            color=interpolate_color(RED, ORANGE, 0.3),
        ).set_color(interpolate_color(RED, ORANGE, 0.3))
        
        # Create initial heat label (static version for animation)
        heat_arrow_label_initial = TexText(
            "Heat", 
            font_size=20
        ).set_color(interpolate_color(RED, ORANGE, 0.3)).next_to(heat_arrow_initial, DOWN, buff=0.1)
        
        # Create growing heat label (updating version)
        heat_arrow_label = always_redraw(lambda: TexText(
            "Heat", 
            font_size=20 + self.time_value.get_value() * 2
        ).set_color(interpolate_color(RED, ORANGE, 0.3)).next_to(heat_arrow_initial, DOWN, buff=0.1))

        self.play(
            FadeInByLetter(heat_label),
            ShowCreation(heat_arrow_initial),
            FadeInByLetter(heat_arrow_label_initial)
        )
        self.wait(0.5)
        
        # Move work label under arrow
        self.play(
            resistor_work_label.animate.next_to(heat_arrow_initial, DOWN, buff=0.1)
        )
        self.wait(0.5)
        
        # Change circuit color to light orange
        circuit_objects = [circuit_battery, circuit_wires, circuit_plus, circuit_minus]
        
        self.play(
            *[obj.animate.set_color(interpolate_color(obj.get_color(), ORANGE, 0.3)) 
              for obj in circuit_objects if hasattr(obj, 'set_color')]
        )
        self.wait(16)
        
        # === PART 10: ADD POWER EQUATIONS ===
        
        power_equation = Tex(r"P = I^2 R", font_size=28)
        power_equation[0].set_color(GREEN)  # P
        power_equation[2].set_color(RED_A)  # I
        power_equation[4].set_color(PURPLE)  # R
        power_equation.move_to(np.array([5, 2, 0]))
        
        large_current_text = Tex(r"\text{large } I \Rightarrow \text{large } P", font_size=24)
        large_current_text[5].set_color(RED_A)  # I
        large_current_text[12].set_color(GREEN)  # P
        large_current_text.next_to(power_equation, DOWN, buff=0.4)
        
        self.play(FadeInByLetter(power_equation))
        self.wait(3)
        
        self.play(FadeInByLetter(large_current_text))
        self.wait(1.5)
        
        # === PART 11: RESET TIME AND CHANGE RESISTANCE ===
        
        # Reset time and colors
        self.play(
            self.time_value.animate.set_value(0.0),
            zoom_box.animate.set_color(YELLOW).set_fill(WHITE, opacity=0),
            resistor.animate.set_fill(WHITE, opacity=0),
            *[obj.animate.set_color(WHITE) for obj in circuit_objects if hasattr(obj, 'set_color')],
            FadeOut(heat_arrow_initial),
            run_time=1.5
        )
        
        # # Reset nucleus colors
        # for nucleus in nuclei_group:
        #     for sub_nucleus in nucleus:
        #         if hasattr(sub_nucleus, 'set_color'):
        #             if sub_nucleus in [n for n in nucleus if hasattr(n, 'get_color') and n.get_color() == np.array([1., 0., 0., 1.])]:  # Red protons
        #                 sub_nucleus.set_color(RED_C)
        #             elif hasattr(sub_nucleus, 'get_color') and np.allclose(sub_nucleus.get_color()[:3], np.array([0., 1., 0.])):  # Green neutrons
        #                 sub_nucleus.set_color(GREEN_C)
        
        self.wait(6)
        
        # Create updating heat arrow (initially invisible) - pointing from W label, using scaling
        heat_arrow = always_redraw(lambda: Arrow(
            start=resistor_work_label.get_right() + np.array([0.2, 0, 0]),
            end=resistor_work_label.get_right() + np.array([1.0, 0, 0]),
            stroke_width=14,
            color=interpolate_color(RED, ORANGE, 0.2),
            # max_tip_length_to_length_ratio=0.3
        ).set_color(interpolate_color(RED, '#8B0000', 0.7)).scale(self.time_value.get_value()*0.6+0.7))
        
        # Add invisible initial version for animation
        heat_arrow_invisible = Arrow(
            start=np.array([2.1, 0, 0]),
            end=np.array([2.1, 0, 0]),
            stroke_width=0.1,
            color=WHITE
        ).set_color(interpolate_color(RED, '#8B0000', 0.7))
        
        # self.add(heat_arrow_invisible)
        
        # Change resistance to very low value
        def resistance_updater(mob, dt):
            update_current()
        
        self.resistance_value.add_updater(resistance_updater)
        
        # Create highlighting box around resistor label
        resistance_highlight = Rectangle(
            width=2.0, height=0.6,
            stroke_color=YELLOW,
            stroke_width=3,
            fill_opacity=0
        )
        resistance_highlight.surround(resistance_label, buff=0.1)
        self.play(ShowCreation(resistance_highlight))
        self.play(
            self.resistance_value.animate.set_value(0.05),
            run_time=2,
            rate_func=smooth
        )
        self.wait(0.5)
        
        self.play(FadeOut(resistance_highlight))
        self.wait(2.5)
        
        # Replace with updating arrow and heat label
        
        
        # === PART 12: SECOND TIMER WITH INTENSE HEATING ===
        
        self.play(ReplacementTransform(pause_symbol2, play_symbol2))
        self.add(heat_arrow, heat_arrow_label)
        self.remove(heat_arrow_label_initial)
        
        # Enable electron motion for second timer
        
        # Create more intense heating effect - affect zoom box, resistor, and circuit
        def create_intense_heating_updater(mob, max_intensity=3.0):
            def heating_updater(mob_inner, dt):
                progress = self.time_value.get_value() / 5.0  # 5 second timer
                # Much more intense and faster heating
                heat_intensity = min(progress * max_intensity * 3, 1.0)
                heat_color = interpolate_color('#111111', interpolate_color(RED, "#8B0000", 0.7), heat_intensity)
                mob_inner.set_fill(heat_color, opacity=0.5)
            return heating_updater
        
        def create_intense_circuit_heating_updater(mob, max_intensity=3.0):
            def heating_updater(mob_inner, dt):
                progress = self.time_value.get_value() / 5.0  # 5 second timer
                # Much more intense and faster heating
                heat_intensity = min(progress * max_intensity * 3, 1.0)
                heat_color = interpolate_color(WHITE, interpolate_color(RED, "#8B0000", 0.7), heat_intensity)
                mob_inner.set_color(heat_color)
            return heating_updater
        
        # Add intense heating updaters - to zoom box, resistor, and circuit
        zoom_box.add_updater(create_intense_heating_updater(zoom_box, 1.0))
        resistor.add_updater(create_intense_heating_updater(resistor, 1.0))
        
        # Add intense circuit heating
        circuit_objects = [circuit_battery, circuit_wires, circuit_plus, circuit_minus]
        for obj in circuit_objects:
            if hasattr(obj, 'set_color'):
                obj.add_updater(create_intense_circuit_heating_updater(obj))
        

        self.electron_motion_enabled = True

        # Start second timer for 5 seconds
        self.play(
            self.time_value.animate.set_value(5.0),
            heat_arrow_label.animate.set_color(interpolate_color(RED, "#8B0000", 0.7)),
            rate_func=linear,
            run_time=5
        )
        self.electron_motion_enabled = False
        
        # Stop timer and transform back to pause
        self.play(ReplacementTransform(play_symbol2, pause_symbol4))
        self.wait(1)
        
        # Disable electron motion when paused
        
        
        # Remove all heating updaters
        zoom_box.clear_updaters()
        resistor.clear_updaters()
        self.resistance_value.clear_updaters()
        
        # Clear all circuit heating updaters
        circuit_objects = [circuit_battery, circuit_wires, circuit_plus, circuit_minus]
        for obj in circuit_objects:
            if hasattr(obj, 'clear_updaters'):
                obj.clear_updaters()
        
        # === PART 13: FINAL STATIC VERSIONS AND FADE OUT ===
        
        # Create final static versions of updating objects
        current_label_final = TexText(
            f"$I = {self.current_value.get_value():.2f}$ A", 
            font_size=24
        ).set_color(RED_A).next_to(current_arrow, UP, buff=0.1)
        
        voltage_label_final = TexText(
            "$V = 3.0$ V", 
            font_size=24
        ).set_color(TEAL).next_to(circuit_battery, RIGHT, buff=0.3).shift(0.25*UP)
        
        battery_power_label_final = TexText(
            f"$P = {self.current_value.get_value() * voltage:.2f}$ W", 
            font_size=24
        ).set_color(GREEN).next_to(voltage_label_final, DOWN, buff=0.1)
        
        battery_work_label_final = TexText(
            f"$W = {(self.current_value.get_value() * voltage * self.time_value.get_value()):.2f}$ J", 
            font_size=24
        ).set_color(BLUE).next_to(battery_power_label_final, DOWN, buff=0.1)
        
        resistance_label_final = TexText(
            f"$R = {self.resistance_value.get_value():.2f}$ $\\Omega$", 
            font_size=24
        ).set_color(PURPLE).next_to(resistor, RIGHT, buff=0.3).shift(0.25*UP)
        
        resistor_power_label_final = TexText(
            f"$P = {self.current_value.get_value()**2 * self.resistance_value.get_value():.2f}$ W", 
            font_size=24
        ).set_color(GREEN).next_to(resistance_label_final, DOWN, buff=0.1)
        
        resistor_work_label_final = TexText(
            f"$W = {(self.current_value.get_value()**2 * self.resistance_value.get_value() * self.time_value.get_value()):.2f}$ J", 
            font_size=24
        ).set_color(BLUE).next_to(resistor_power_label_final, DOWN, buff=0.1)
        
        time_display_final = TexText(
            f"$t = {self.time_value.get_value():.1f}$ s", 
            font_size=32
        ).set_color(PURPLE_A).next_to(pause_symbol, DOWN, buff=0.2)
        
        heat_arrow_final = Arrow(
            start=resistor_work_label.get_right() + np.array([0.2, 0, 0]),
            end=resistor_work_label.get_right() + np.array([1.0, 0, 0]),
            stroke_width=14,
            color=interpolate_color(RED, ORANGE, 0.2),
            # max_tip_length_to_length_ratio=0.3
        ).set_color(interpolate_color(RED, '#8B0000', 0.7)).scale(self.time_value.get_value()*0.6+0.7)
        
        heat_arrow_label_final = TexText(
            "Heat", 
            font_size=20 + self.time_value.get_value() * 2
        ).set_color(interpolate_color(RED, '#8B0000', 0.3)).next_to(heat_arrow_final, DOWN, buff=0.1)
        
        # Replace updating objects with final static versions
        self.add(current_label_final, voltage_label_final, battery_power_label_final, 
                battery_work_label_final, resistance_label_final, resistor_power_label_final,
                resistor_work_label_final, time_display_final, heat_arrow_final, heat_arrow_label_final)
        self.remove(current_label, voltage_label, battery_power_label, battery_work_label,
                   resistance_label, resistor_power_label, resistor_work_label, time_display, heat_arrow, heat_arrow_label)
        
        self.wait(6)
        
        # === PART 14: FADE OUT ALL OBJECTS ===
        
        # Collect all non-GlowDot objects for UnDrawBorderThenFadeFill
        circuit_objects = [
            circuit_battery, circuit_wires, circuit_plus, circuit_minus,
            resistor, current_arrow, pause_symbol4, point_marker,
            diagonal_line1, diagonal_line2, zoom_box
        ]
        
        # Collect all text and equation objects for FadeOut
        text_objects = [
            current_label_final, voltage_label_final, battery_power_label_final,
            battery_work_label_final, resistance_label_final, resistor_power_label_final,
            resistor_work_label_final, time_display_final, heat_arrow_final, heat_arrow_label_final,
            heat_label, power_equation, large_current_text, title
        ]
        
        # Collect all GlowDot objects for FadeOut
        glow_dot_objects = []
        for nucleus in nuclei_group:
            for sub_nucleus in nucleus:
                if isinstance(sub_nucleus, GlowDot):
                    glow_dot_objects.append(sub_nucleus)
        glow_dot_objects.extend(zoom_electrons)
        
        # Fade out all objects
        self.play(
            *[UnDrawBorderThenFadeFill(obj, run_time=2) for obj in circuit_objects],
            *[UnDrawBorderThenFadeFill(obj, run_time=2) for obj in text_objects],
            *[FadeOut(obj, run_time=2) for obj in glow_dot_objects],
            run_time=2
        )
        
        self.wait(1)


class Energy5(InteractiveScene):
    def construct(self):
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_7_Energy/audio/Lecture_7_energy_audacity_5.mp3')        

        title = TexText("How can we make this useful?", font_size=52, color=WHITE).set_color_by_gradient(WHITE,YELLOW)
        title.to_edge(UP, buff=0.5)
        
        self.play(FadeInByLetter(title))
        self.wait(1)
        
        # === PART 1: CREATE SIMPLE CIRCUIT WITH BATTERY AND RESISTOR ===
        
        # Create vertical circuit diagram battery symbol
        line1 = Line(start=np.array([-0.25, -0.25, 0]), end=np.array([0.25, -0.25, 0]), stroke_width=3, color=WHITE)
        line2 = Line(start=np.array([-0.4, -0.1, 0]), end=np.array([0.4, -0.1, 0]), stroke_width=3, color=WHITE)
        line3 = Line(start=np.array([-0.25, 0.1, 0]), end=np.array([0.25, 0.1, 0]), stroke_width=3, color=WHITE)
        line4 = Line(start=np.array([-0.4, 0.25, 0]), end=np.array([0.4, 0.25, 0]), stroke_width=3, color=WHITE)
        
        connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), stroke_width=2, color=WHITE)
        
        circuit_battery = VGroup(line1, line2, line3, line4, connecting_line)
        circuit_battery.move_to(np.array([-2, 0, 0]))
        
        # Create initial resistor symbol
        resistor = Rectangle(
            width=0.4,
            height=1.0,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        ).move_to(np.array([2, 0, 0]))
        
        # Create connecting wires
        wire_top_from_battery = Line(
            start=np.array([-2, 0.25, 0]),
            end=np.array([-2, 1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_bottom_from_battery = Line(
            start=np.array([-2, -0.25, 0]),
            end=np.array([-2, -1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_top_horizontal = Line(
            start=np.array([-2, 1.5, 0]),
            end=np.array([2, 1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_bottom_horizontal = Line(
            start=np.array([-2, -1.5, 0]),
            end=np.array([2, -1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_right_top = Line(
            start=np.array([2, 0.5, 0]),
            end=np.array([2, 1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_right_bottom = Line(
            start=np.array([2, -0.5, 0]),
            end=np.array([2, -1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        circuit_wires = VGroup(wire_top_from_battery, wire_bottom_from_battery, 
                              wire_top_horizontal, wire_bottom_horizontal,
                              wire_right_top, wire_right_bottom)
        
        # Add + and - signs to circuit diagram
        circuit_plus = TexText("+", font_size=16).set_color(RED)
        circuit_plus.next_to(line4, UP, buff=0.1).shift(0.12*RIGHT)
        
        circuit_minus = TexText(r"$-$", font_size=16).set_color(BLUE)
        circuit_minus.next_to(line1, DOWN, buff=0.1).shift(0.12*RIGHT)
        
        # === PART 2: SET UP PHYSICS VALUES ===
        
        voltage = 3.0  # V
        resistance_value = 2.0  # Ohms
        current_value = voltage / resistance_value  # A
        self.time_value = ValueTracker(0.0)  # Time tracker
        self.efficiency = ValueTracker(0.8)  # Efficiency tracker
        
        # Create labels for circuit values
        voltage_label = TexText("$V = 3.0$ V", font_size=24).set_color(TEAL)
        voltage_label.next_to(circuit_battery, RIGHT, buff=0.3).shift(0.3*UP)
        
        resistance_label = TexText(f"$R = {resistance_value:.2f}$ $\\Omega$", font_size=24).set_color(PURPLE)
        resistance_label.next_to(resistor, RIGHT, buff=0.3)
        
        current_arrow = Arrow(
            start=np.array([-1, 2, 0]),
            end=np.array([1, 2, 0]),
            stroke_width=3,
            color=RED_A
        ).set_color(RED_A)
        
        current_label = TexText(f"$I = {current_value:.2f}$ A", font_size=24).set_color(RED_A)
        current_label.next_to(current_arrow, UP, buff=0.1)
        
        power_label = TexText(f"$P = {current_value**2 * resistance_value:.2f}$ W", font_size=24).set_color(GREEN)
        power_label.next_to(voltage_label,DOWN,buff=0.1)
        
        work_label = TexText(f"$W = {0:.2f}$ J", font_size=24).set_color(BLUE)
        work_label.next_to(power_label, DOWN, buff=0.1)
        
        # Time display and pause button
        pause_button = Circle(radius=0.25, color=BLUE, fill_opacity=0.8)
        pause_lines = VGroup(
            Line(start=UP*0.12 + LEFT*0.06, end=DOWN*0.12 + LEFT*0.06, stroke_width=4, color=WHITE),
            Line(start=UP*0.12 + RIGHT*0.06, end=DOWN*0.12 + RIGHT*0.06, stroke_width=4, color=WHITE)
        )
        pause_symbol = VGroup(pause_button, pause_lines)
        pause_symbol.move_to(np.array([0, -2, 0]))
        
        time_display = TexText(f"$t = {0:.1f}$ s", font_size=32).set_color(PURPLE_A)
        time_display.next_to(pause_symbol, DOWN, buff=0.2)
        
        # === PART 3: FADE IN INITIAL CIRCUIT ===
        
        self.play(
            FadeIn(circuit_battery),
            FadeIn(circuit_wires),
            FadeIn(circuit_plus),
            FadeIn(circuit_minus),
            FadeIn(resistor),
            FadeInByLetter(voltage_label),
            FadeInByLetter(resistance_label),
            DrawBorderThenFill(current_arrow),
            FadeInByLetter(current_label),
            FadeInByLetter(power_label),
            FadeInByLetter(work_label),
            FadeIn(pause_symbol),
            FadeInByLetter(time_display),
            run_time=1
        )

        self.wait(9)
        
        # === PART 4: TRANSFORM RESISTOR TO LIGHT BULB ===
        
        # Create light bulb symbol (circle with cross)
        lightbulb_circle = Circle(radius=0.3, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        lightbulb_cross_1 = Line(
            start=np.array([-0.21, -0.21, 0]), 
            end=np.array([0.21, 0.21, 0]), 
            stroke_width=3, 
            color=WHITE
        )
        lightbulb_cross_2 = Line(
            start=np.array([-0.21, 0.21, 0]), 
            end=np.array([0.21, -0.21, 0]), 
            stroke_width=3, 
            color=WHITE
        )
        
        lightbulb = VGroup(lightbulb_circle, lightbulb_cross_1, lightbulb_cross_2)
        lightbulb.move_to(resistor.get_center())

        wire_right_top2 = Line(
            start=np.array([2, 0.3, 0]),
            end=np.array([2, 1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_right_bottom2 = Line(
            start=np.array([2, -0.3, 0]),
            end=np.array([2, -1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        # Light bulb label
        lightbulb_label = TexText("Light bulb", font_size=24, color=WHITE)
        lightbulb_label.next_to(lightbulb, LEFT, buff=0.3)
        
        self.play(
            ReplacementTransform(resistor, lightbulb),
            ReplacementTransform(wire_right_top, wire_right_top2),
            ReplacementTransform(wire_right_bottom, wire_right_bottom2),
            run_time=1.5
        )
        self.wait(0.5)
        
        self.play(FadeInByLetter(lightbulb_label))
        self.wait(5)
        
        # === PART 5: CREATE LIGHT BULB EXPLANATION OVERLAY ===
        
        # Create translucent overlay
        overlay = Rectangle(
            width=7, height=6.5,
            fill_color='#111111',
            fill_opacity=0.95,
            stroke_color=YELLOW,
            stroke_width=2
        ).move_to(ORIGIN)
        
        overlay_title = TexText("Light bulbs", font_size=32, color=WHITE)
        overlay_title.move_to(np.array([0, 2.75, 0]))
        
        self.play(
            DrawBorderThenFill(overlay),
            FadeInByLetter(overlay_title),
            run_time=1
        )
        self.wait(1)
        
        # Symbol explanation
        symbol_text = TexText("Symbol:", font_size=24, color=WHITE)
        symbol_text.move_to(np.array([-0.5, 2, 0]))
        
        symbol_lightbulb = VGroup(
            Circle(radius=0.2, stroke_color=WHITE, stroke_width=2, fill_opacity=0),
            Line(start=np.array([-0.14, -0.14, 0]), end=np.array([0.14, 0.14, 0]), stroke_width=2, color=WHITE),
            Line(start=np.array([-0.14, 0.14, 0]), end=np.array([0.14, -0.14, 0]), stroke_width=2, color=WHITE)
        )
        symbol_lightbulb.next_to(symbol_text, RIGHT, buff=0.3)
        
        self.play(
            FadeInByLetter(symbol_text),
            FadeIn(symbol_lightbulb)
        )
        self.wait(3)
        
        # Inside the bulb explanation
        inside_text = TexText("Inside the bulb:", font_size=24, color=WHITE)
        inside_text.move_to(np.array([0, 1, 0]))
        
        self.play(FadeInByLetter(inside_text))
        self.wait(2)
        
        # Draw filament line
        filament_line = Line(
            start=np.array([-1.5, -0.4, 0]),
            end=np.array([1.5, -0.4, 0]),
            stroke_width=4,
            color=WHITE
        )
        
        filament_center = Line(
            start=np.array([-0.5, -0.4, 0]),
            end=np.array([0.5, -0.4, 0]),
            stroke_width=6,
            color=BLUE_C
        )
        
        filament_label = TexText("Filament", font_size=20, color=WHITE)
        filament_label.next_to(filament_center, DOWN, buff=0.2)
        
        self.play(
            ShowCreation(filament_line),
            ShowCreation(filament_center),
            FadeInByLetter(filament_label)
        )
        self.wait(0.5)
        
        # Create moving electrons along the filament
        electrons = []
        num_electrons = 6
        
        for i in range(num_electrons):
            electron = GlowDot(radius=0.15, color=BLUE_C, glow_factor=1.5)
            start_x = -1.5 + i * (3.0 / (num_electrons - 1))
            electron.move_to(np.array([start_x, -0.4, 0]))
            electrons.append(electron)
        
        def create_electron_updater(electron_mob, delay=0):
            def electron_updater(mob, dt):
                current_pos = mob.get_center()
                new_x = current_pos[0] + 1.5 * dt
                
                if new_x > 1.5:
                    new_x = -1.5 + (new_x - 1.5)
                
                mob.move_to(np.array([new_x, current_pos[1], 0]))
            
            return electron_updater
        
        # Add electron updaters
        for i, electron in enumerate(electrons):
            electron.add_updater(create_electron_updater(electron, i * 0.1))
        
        self.play(*[FadeIn(electron) for electron in electrons])
        self.wait(2.5)
        
        # Create light and heat arrows
        light_arrow = Arrow(
            start=np.array([0, -0.4, 0]),
            end=np.array([-0.8, 0, 0]),
            stroke_width=4,
            color=YELLOW,
            max_tip_length_to_length_ratio=0.2
        ).set_color(YELLOW)
        
        heat_arrow = Arrow(
            start=np.array([0, -0.4, 0]),
            end=np.array([0.8, 0, 0]),
            stroke_width=4,
            color="#FF4500",
            max_tip_length_to_length_ratio=0.2
        ).set_color('#8B0000')
        
        light_text = TexText("Light", font_size=24, color=YELLOW).set_color(YELLOW)
        light_text.next_to(light_arrow.get_end(), LEFT, buff=0.1)
        
        heat_text = TexText("Heat", font_size=24, color="#FF4500").set_color('#8B0000')
        heat_text.next_to(heat_arrow.get_end(), RIGHT, buff=0.1)
        
        self.play(
            ShowCreation(light_arrow),
            ShowCreation(heat_arrow),
            FadeInByLetter(light_text),
            FadeInByLetter(heat_text)
        )
        self.voltage_value = ValueTracker(0)
        note_text = TexText(r"Note: I’m treating the light bulb as a resistor \\ for simplicity, but in reality it heats \\ up significantly, and the resistance varies. \\ Here is a typical $I-V$ curve for reference: \\ (where $R = \frac{dV}{dI}$)", font_size=20, color="#FF4500").next_to(filament_line,DOWN,buff=0.7).shift(1.5*LEFT)
        note_text[31:39].set_color(PURPLE)
        note_text[94:104].set_color(PURPLE)
        note_text[125].set_color(RED_A)
        note_text[127].set_color(TEAL)
        note_text[152].set_color(PURPLE)
        note_text[154:156].set_color(TEAL)
        note_text[157:159].set_color(RED_A)
        # Axes for IV curve
        axes = Axes(
            x_range=[0, 1.5],
            y_range=[0, 1.5],
        ).next_to(note_text, RIGHT, buff=0.75)


        # Light bulb I-V function (nonlinear)
        def bulb_current(voltage):
            return voltage - 0.14*voltage**3  # Example: current rises faster at high voltage

        # Update line and marker
        def update_iv_line():
            voltage = self.voltage_value.get_value()
            current = bulb_current(voltage)
            start_point = axes.coords_to_point(0, 0)
            end_point = axes.coords_to_point(voltage, current)
            iv_line.set_points_as_corners([start_point, end_point])
        
        # Add axis labels
        x_label = TexText(r"$V$ (\text{V})", font_size=20).set_color(TEAL)
        x_label.next_to(axes.get_x_axis(), DOWN).shift(0.2*UP+0.5*RIGHT)
        y_label = TexText(r"$I$ (\text{A})", font_size=20).set_color(RED_A)
        y_label.next_to(axes.get_y_axis(), LEFT).shift(0.2*RIGHT+0.5*UP)    

        iv_line_permanent = VMobject()
        iv_line_permanent.set_stroke(YELLOW, width=3)
        iv_line_permanent.set_z_index(8)

        permanent_points = [axes.coords_to_point(v, bulb_current(v)) for v in np.linspace(0, 1.5, 50)]
        iv_line_permanent.set_points_as_corners(permanent_points)
        # self.add(iv_line_permanent)
        
        # Optional: small dot at a typical point
        # dot = Dot(axes.c2p(2, bulb_iv_curve(2)), color=RED)

        self.wait(1)
        self.play(FadeInByLetter(note_text),FadeIn(axes),FadeInByLetter(x_label),FadeInByLetter(y_label),ShowCreation(iv_line_permanent))

        self.wait(13)
        
        # === PART 6: FADE OUT OVERLAY ===
        
        overlay_objects = [
            overlay, overlay_title, symbol_text, symbol_lightbulb, 
            inside_text, filament_line, filament_center, filament_label,
            light_arrow, heat_arrow, light_text, heat_text, note_text, x_label, y_label, axes, iv_line_permanent
        ] + electrons
        
        # Clear electron updaters before fading out
        for electron in electrons:
            electron.clear_updaters()
        
        self.play(
            *[FadeOut(obj) for obj in overlay_objects],
            run_time=1.5
        )
        self.wait(1)
        
        # === PART 7: ADD ARROWS TO CIRCUIT LIGHT BULB ===
        
        # Create arrows coming from the light bulb
        circuit_light_arrow = Arrow(
            start=lightbulb.get_center() + np.array([0.1, 0.1, 0]),
            end=lightbulb.get_center() + np.array([0.6, 0.6, 0]),
            stroke_width=3,
            color=YELLOW,
            max_tip_length_to_length_ratio=0.2
        ).set_color(YELLOW)
        
        circuit_heat_arrow = Arrow(
            start=lightbulb.get_center() + np.array([0.1, -0.1, 0]),
            end=lightbulb.get_center() + np.array([0.6, -0.6, 0]),
            stroke_width=3,
            color="#FF4500",
            max_tip_length_to_length_ratio=0.2
        ).set_color('#8B0000')
        
        # Move resistance label to right of light bulb
        new_resistance_pos = lightbulb.get_center() + np.array([-1.1, 0.3, 0])
        
        # Move power label next to resistance
        new_power_pos = new_resistance_pos + np.array([0, -0.3, 0])
        
        self.play(
            FadeOutByLetter(lightbulb_label),
            ShowCreation(circuit_light_arrow),
            ShowCreation(circuit_heat_arrow),
            resistance_label.animate.move_to(new_resistance_pos),
            power_label.animate.move_to(new_power_pos),
            FadeOutByLetter(work_label)
        )
        self.wait(0.5)
        
        # Add Light and Heat labels
        circuit_light_text = TexText("Light", font_size=20, color=YELLOW).set_color(YELLOW)
        circuit_light_text.next_to(circuit_light_arrow.get_end(), RIGHT, buff=0.1)
        
        circuit_heat_text = TexText("Heat", font_size=20, color="#FF4500").set_color('#8B0000')
        circuit_heat_text.next_to(circuit_heat_arrow.get_end(), RIGHT, buff=0.1)
        
        self.play(
            FadeInByLetter(circuit_light_text),
            FadeInByLetter(circuit_heat_text)
        )
        self.wait(10)

        # Total power equation
        total_power_eq = Tex(r"P_{\text{total}} = I^2 R", font_size=32)
        total_power_eq[0:6].set_color(GREEN)      # "P"
        total_power_eq[7].set_color(RED_A)      # "I"
        total_power_eq[9].set_color(PURPLE)    # "R"
        total_power_eq.move_to(np.array([-4.5, 1.5, 0]))
        
        self.play(FadeInByLetter(total_power_eq))
        self.wait(6)
        
        # === PART 8: ADD POWER AND WORK LABELS FOR LIGHT AND HEAT ===
        
        # Light power and work labels (above light arrow)
        p_light_label = TexText("$P_{\\text{light}} = ?$", font_size=24, color=YELLOW).set_color(GREEN)
        p_light_label.move_to(circuit_light_text.get_center() + np.array([0.5, 0.85, 0]))
        
        w_light_label = TexText("$W_{\\text{light}} = ?$", font_size=24, color=YELLOW).set_color(BLUE)
        w_light_label.next_to(p_light_label, DOWN, buff=0.1)
        
        # Heat power and work labels (below heat arrow)
        p_heat_label = TexText("$P_{\\text{heat}} = ?$", font_size=24, color="#FF4500").set_color(GREEN)
        p_heat_label.move_to(circuit_heat_text.get_center() + np.array([0.5, -0.5, 0]))
        
        w_heat_label = TexText("$W_{\\text{heat}} = ?$", font_size=24, color="#FF4500").set_color(BLUE)
        w_heat_label.next_to(p_heat_label, DOWN, buff=0.1)
        
        self.play(
            FadeInByLetter(p_light_label),
            FadeInByLetter(w_light_label),
            FadeInByLetter(p_heat_label),
            FadeInByLetter(w_heat_label)
        )
        
        # === PART 9: ADD EFFICIENCY EQUATIONS ===
        

        self.wait(5)
        
        # Efficiency title
        efficiency_title = TexText("Efficiency:", font_size=24, color=WHITE).set_color_by_gradient(WHITE,YELLOW)
        efficiency_title.next_to(total_power_eq, DOWN, buff=0.5)
        
        # Efficiency definition
        efficiency_def = Tex(r"\frac{\text{Useful energy expended}}{\text{Total energy expended}}", font_size=24)
        efficiency_def[0:20].set_color(BLUE)  # "energy" in numerator
        efficiency_def[21:40].set_color(BLUE)  # "energy" in denominator
        efficiency_def.next_to(efficiency_title, DOWN, buff=0.3)
        
        self.play(
            FadeInByLetter(efficiency_title),
            FadeInByLetter(efficiency_def)
        )
        self.wait(2)
        
        # Transform to work-based efficiency
        efficiency_work = Tex(r"\text{eff} = \frac{W_{\text{useful}}}{W_{\text{useful}} + W_{\text{wasted}}}", font_size=24)
        efficiency_work[0:3].set_color_by_gradient(WHITE,YELLOW)  # "eff"
        efficiency_work[4:11].set_color(BLUE)    # "W" in numerator
        efficiency_work[12:19].set_color(BLUE) # "useful" in numerator
        efficiency_work[20:27].set_color(BLUE)   # "W" in denominator
        efficiency_work.next_to(efficiency_def, DOWN, buff=0.3)
        
        self.play(FadeInByLetter(efficiency_work))
        self.wait(10)
        
        # Transform to power-based efficiency (with delta t)
        efficiency_power_dt = Tex(r"\text{eff} = \frac{P_{\text{useful}} \Delta t}{P_{\text{useful}} \Delta t + P_{\text{wasted}} \Delta t}", font_size=24)
        efficiency_power_dt[0:3].set_color_by_gradient(WHITE,YELLOW)  # "eff"
        efficiency_power_dt[4:11].set_color(GREEN)     # "P" in numerator
        efficiency_power_dt[11:13].set_color(PURPLE_A)  # "useful" in numerator
        efficiency_power_dt[14:21].set_color(GREEN) # "Δt" in numerator
        efficiency_power_dt[21:23].set_color(PURPLE_A)    # "P" in denominator
        efficiency_power_dt[24:31].set_color(GREEN) # "useful" in denominator
        efficiency_power_dt[31:33].set_color(PURPLE_A) # "Δt" in denominator
        efficiency_power_dt.move_to(efficiency_work.get_center())
        
        self.play(ReplacementTransform(efficiency_work, efficiency_power_dt))
        self.wait(2.5)
        
        # Simplify to power-based efficiency
        efficiency_power = Tex(r"\text{eff} = \frac{P_{\text{useful}}}{P_{\text{total}}}", font_size=24)
        efficiency_power[0:3].set_color_by_gradient(WHITE,YELLOW)  # "eff"
        efficiency_power[4:11].set_color(GREEN)     # "P" in numerator
        efficiency_power[12:18].set_color(GREEN)  # "useful" in numerator
        efficiency_power.move_to(efficiency_power_dt.get_center())
        
        self.play(
            ReplacementTransform(efficiency_power_dt, efficiency_power),
            FadeOutByLetter(efficiency_def)
        )
        self.wait(0.5)
        
        # Move efficiency equation up
        new_eff_pos = efficiency_title.get_center() + np.array([0, -0.75, 0])
        
        self.play(
            efficiency_power.animate.move_to(new_eff_pos),
        )
        self.wait(0.5)
        
        # Transform efficiency title and equation for light bulb
        efficiency_title_bulb = TexText("Efficiency of light bulb", font_size=24, color=WHITE)
        efficiency_title_bulb.move_to(efficiency_title.get_center())
        
        efficiency_bulb = Tex(r"\text{eff} = \frac{P_{\text{light}}}{P_{\text{light}} + P_{\text{heat}}}", font_size=24)
        efficiency_bulb[0:3].set_color_by_gradient(WHITE,YELLOW)  # "eff"
        efficiency_bulb[4:10].set_color(GREEN)     # "P" in numerator
        efficiency_bulb[11:17].set_color(GREEN)  # "light" in numerator
        efficiency_bulb[18:23].set_color(GREEN)    # "P" in denominator
        efficiency_bulb.move_to(efficiency_power.get_center())
        
        self.play(
            ReplacementTransform(efficiency_title, efficiency_title_bulb),
            ReplacementTransform(efficiency_power, efficiency_bulb)
        )
        self.wait(1.5)
        
        # Add efficiency value
        efficiency_value_static = TexText("Let eff = 0.80", font_size=32, color=GREEN).set_color_by_gradient(WHITE,YELLOW)
        efficiency_value_static.next_to(efficiency_bulb, DOWN, buff=0.6)
        
        self.play(FadeInByLetter(efficiency_value_static))
        self.wait(1)
        
        # === PART 10: CREATE UPDATING VERSIONS ===
        
        # Create updating efficiency value
        efficiency_value = always_redraw(lambda: TexText(
            f"Let eff = {self.efficiency.get_value():.2f}", 
            font_size=32, color=GREEN
        ).set_color_by_gradient(WHITE,YELLOW).next_to(efficiency_bulb, DOWN, buff=0.6))
        
        # Replace static with updating
        self.add(efficiency_value)
        self.remove(efficiency_value_static)
        
        # Create updating power labels
        total_power_val = current_value**2 * resistance_value
        
        p_light_updating = always_redraw(lambda: TexText(
            f"$P_{{\\text{{light}}}} = {self.efficiency.get_value() * total_power_val:.2f}$ W", 
            font_size=24, color=YELLOW
        ).move_to(p_light_label.get_center()).set_color(GREEN))
        
        p_heat_updating = always_redraw(lambda: TexText(
            f"$P_{{\\text{{heat}}}} = {(1 - self.efficiency.get_value()) * total_power_val:.2f}$ W", 
            font_size=24, color="#FF4500"
        ).move_to(p_heat_label.get_center()).set_color(GREEN))
        
        # Create updating work labels
        w_light_updating = always_redraw(lambda: TexText(
            f"$W_{{\\text{{light}}}} = {self.efficiency.get_value() * total_power_val * self.time_value.get_value():.2f}$ J", 
            font_size=24, color=YELLOW
        ).move_to(w_light_label.get_center()).set_color(BLUE))
        
        w_heat_updating = always_redraw(lambda: TexText(
            f"$W_{{\\text{{heat}}}} = {(1 - self.efficiency.get_value()) * total_power_val * self.time_value.get_value():.2f}$ J", 
            font_size=24, color="#FF4500"
        ).move_to(w_heat_label.get_center()).set_color(BLUE))
        
        # Create updating time display
        time_updating = always_redraw(lambda: TexText(
            f"$t = {self.time_value.get_value():.1f}$ s", 
            font_size=32, color=YELLOW
        ).next_to(pause_symbol, DOWN, buff=0.2).set_color(PURPLE_A))
        
        # Create scaling arrows
        base_light_arrow_scale = 1.0
        base_heat_arrow_scale = 1.0
        
        def create_scaling_light_arrow():
            scale_factor = self.efficiency.get_value() / 0.5  # Scale relative to 50% efficiency
            return Arrow(
                start=lightbulb.get_center() + np.array([0.1, 0.1, 0]),
                end=lightbulb.get_center() + np.array([0.1, 0.1, 0]) + np.array([0.6 * scale_factor, 0.6 * scale_factor, 0]),
                stroke_width=3 * scale_factor,
                color=YELLOW,
                max_tip_length_to_length_ratio=0.2
            ).set_color(YELLOW)
        
        def create_scaling_heat_arrow():
            scale_factor = (1 - self.efficiency.get_value()) / 0.5  # Scale relative to 50% efficiency
            return Arrow(
                start=lightbulb.get_center() + np.array([0.1, -0.1, 0]),
                end=lightbulb.get_center() + np.array([0.1, -0.1, 0]) + np.array([0.6 * scale_factor, -0.6 * scale_factor, 0]),
                stroke_width=3 * scale_factor,
                color="#FF4500",
                max_tip_length_to_length_ratio=0.2
            ).set_color('#8B0000')
        
        circuit_light_arrow_updating = always_redraw(create_scaling_light_arrow)
        circuit_heat_arrow_updating = always_redraw(create_scaling_heat_arrow)
        
        # Replace static versions with updating versions
        self.play(
            ReplacementTransform(p_light_label, p_light_updating),
            ReplacementTransform(p_heat_label, p_heat_updating),
            ReplacementTransform(w_light_label, w_light_updating),
            ReplacementTransform(w_heat_label, w_heat_updating),
            ReplacementTransform(time_display, time_updating),
            ReplacementTransform(circuit_light_arrow, circuit_light_arrow_updating),
            ReplacementTransform(circuit_heat_arrow, circuit_heat_arrow_updating),
            run_time=1
        )
        
        # === PART 11: FIRST TIMER RUN (EFFICIENCY = 0.8) ===
        
        # Create play button
        play_button = Circle(radius=0.25, color=GREEN, fill_opacity=0.8)
        play_triangle = Polygon(
            LEFT*0.08 + DOWN*0.12,
            LEFT*0.08 + UP*0.12,
            RIGHT*0.15,
            fill_color=WHITE,
            fill_opacity=1,
            stroke_width=0
        )
        play_symbol = VGroup(play_button, play_triangle)
        play_symbol.move_to(pause_symbol.get_center())
        
        self.play(ReplacementTransform(pause_symbol, play_symbol),run_time=0.5)
        
        # Start first timer
        self.play(
            self.time_value.animate.set_value(5.0),
            rate_func=linear,
            run_time=5
        )
        
        # Transform back to pause
        pause_symbol_2 = VGroup(
            Circle(radius=0.25, color=BLUE, fill_opacity=0.8),
            VGroup(
                Line(start=UP*0.12 + LEFT*0.06, end=DOWN*0.12 + LEFT*0.06, stroke_width=4, color=WHITE),
                Line(start=UP*0.12 + RIGHT*0.06, end=DOWN*0.12 + RIGHT*0.06, stroke_width=4, color=WHITE)
            )
        )
        pause_symbol_2.move_to(play_symbol.get_center())
        
        self.play(ReplacementTransform(play_symbol, pause_symbol_2),run_time=0.5)
        self.wait(1)
        
        # === PART 12: RESET AND CHANGE EFFICIENCY ===
        
        # Reset timer
        self.play(self.time_value.animate.set_value(0.0), run_time=1)
        
        # Change efficiency to 0.4
        self.play(
            self.efficiency.animate.set_value(0.4),
            run_time=2
        )
        self.wait(0.5)
        
        # === PART 13: SECOND TIMER RUN (EFFICIENCY = 0.4) ===
        
        play_symbol_2 = VGroup(
            Circle(radius=0.25, color=GREEN, fill_opacity=0.8),
            Polygon(
                LEFT*0.08 + DOWN*0.12,
                LEFT*0.08 + UP*0.12,
                RIGHT*0.15,
                fill_color=WHITE,
                fill_opacity=1,
                stroke_width=0
            )
        )
        play_symbol_2.move_to(pause_symbol_2.get_center())
        
        self.play(ReplacementTransform(pause_symbol_2, play_symbol_2),run_time=0.5)
        
        # Start second timer
        self.play(
            self.time_value.animate.set_value(5.0),
            rate_func=linear,
            run_time=5
        )
        
        # Transform back to pause
        pause_symbol_3 = VGroup(
            Circle(radius=0.25, color=BLUE, fill_opacity=0.8),
            VGroup(
                Line(start=UP*0.12 + LEFT*0.06, end=DOWN*0.12 + LEFT*0.06, stroke_width=4, color=WHITE),
                Line(start=UP*0.12 + RIGHT*0.06, end=DOWN*0.12 + RIGHT*0.06, stroke_width=4, color=WHITE)
            )
        )
        pause_symbol_3.move_to(play_symbol_2.get_center())
        
        self.play(ReplacementTransform(play_symbol_2, pause_symbol_3),run_time=0.5)
        self.wait(1)
        
        # === PART 14: CREATE FINAL STATIC VERSIONS AND FADE OUT ===
        
        # Create final static versions of all updating objects
        efficiency_value_final = TexText(
            f"Let eff = {self.efficiency.get_value():.2f}", 
            font_size=32, color=GREEN
        ).set_color_by_gradient(WHITE,YELLOW).next_to(efficiency_bulb, DOWN, buff=0.6)
        
        p_light_final = TexText(
            f"$P_{{\\text{{light}}}} = {self.efficiency.get_value() * total_power_val:.2f}$ W", 
            font_size=24, color=YELLOW
        ).move_to(p_light_updating.get_center()).set_color(GREEN)
        
        p_heat_final = TexText(
            f"$P_{{\\text{{heat}}}} = {(1 - self.efficiency.get_value()) * total_power_val:.2f}$ W", 
            font_size=24, color="#FF4500"
        ).move_to(p_heat_updating.get_center()).set_color(GREEN)
        
        w_light_final = TexText(
            f"$W_{{\\text{{light}}}} = {self.efficiency.get_value() * total_power_val * self.time_value.get_value():.2f}$ J", 
            font_size=24, color=YELLOW
        ).move_to(w_light_updating.get_center()).set_color(BLUE)
        
        w_heat_final = TexText(
            f"$W_{{\\text{{heat}}}} = {(1 - self.efficiency.get_value()) * total_power_val * self.time_value.get_value():.2f}$ J", 
            font_size=24, color="#FF4500"
        ).move_to(w_heat_updating.get_center()).set_color(BLUE)
        
        time_final = TexText(
            f"$t = {self.time_value.get_value():.1f}$ s", 
            font_size=32, color=YELLOW
        ).next_to(pause_symbol, DOWN, buff=0.2).set_color(PURPLE_A)
        
        # Create final static arrows
        light_scale_factor = self.efficiency.get_value() / 0.5
        heat_scale_factor = (1 - self.efficiency.get_value()) / 0.5
        
        circuit_light_arrow_final = Arrow(
            start=lightbulb.get_center() + np.array([0.1, 0.1, 0]),
            end=lightbulb.get_center() + np.array([0.1, 0.1, 0]) + np.array([0.6 * light_scale_factor, 0.6 * light_scale_factor, 0]),
            stroke_width=3 * light_scale_factor,
            color=YELLOW,
            max_tip_length_to_length_ratio=0.2
        ).set_color(YELLOW)
        
        circuit_heat_arrow_final = Arrow(
            start=lightbulb.get_center() + np.array([0.1, -0.1, 0]),
            end=lightbulb.get_center() + np.array([0.1, -0.1, 0]) + np.array([0.6 * heat_scale_factor, -0.6 * heat_scale_factor, 0]),
            stroke_width=3 * heat_scale_factor,
            color="#FF4500",
            max_tip_length_to_length_ratio=0.2
        ).set_color('#8B0000')
        
        # Replace updating objects with final static versions
        self.add(
            efficiency_value_final, p_light_final, p_heat_final, 
            w_light_final, w_heat_final, time_final,
            circuit_light_arrow_final, circuit_heat_arrow_final
        )
        self.remove(
            efficiency_value, p_light_updating, p_heat_updating, 
            w_light_updating, w_heat_updating, time_updating,
            circuit_light_arrow_updating, circuit_heat_arrow_updating
        )
        
        
        # === PART 15: FADE OUT ALL OBJECTS ===
        
        # Collect all objects for fade out
        circuit_objects = [
            circuit_battery, circuit_wires, circuit_plus, circuit_minus,
            lightbulb, current_arrow, pause_symbol_3, 
            circuit_light_arrow_final, circuit_heat_arrow_final, wire_right_bottom2, wire_right_top2
        ]
        
        text_objects = [
            title, voltage_label, resistance_label, current_label, 
            power_label, circuit_light_text, circuit_heat_text,
            p_light_final, p_heat_final, w_light_final, w_heat_final,
            time_final, total_power_eq, efficiency_title_bulb, 
            efficiency_bulb, efficiency_value_final
        ]
        
        # Fade out all objects
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 02 s.mp3')

        self.play(
            *[UnDrawBorderThenFadeFill(obj, run_time=2) for obj in circuit_objects],
            *[UnDrawBorderThenFadeFill(obj, run_time=2) for obj in text_objects],
            run_time=2
        )
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.wait(1)



class Energy6(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_7_Energy/audio/Lecture_7_energy_audacity_6.mp3')        
        
        # === PART 1: SUMMARY TITLE ===
        summary_title = TexText("Summary", font_size=48, color=WHITE).to_edge(UP, buff=0.5)
        summary_title.set_color_by_gradient(YELLOW, GOLD)
        
        self.play(FadeInByLetter(summary_title))
        self.wait(1)
        
        # === PART 2: SUMMARY BULLET POINTS ===
        
        # First bullet point - Electrical energy definition
        bullet1 = TexText(
            r"1. Electrical energy is work done moving charge through potential difference: $W = \Delta Q \cdot V = IV \Delta t$", 
            font_size=30
        )
        bullet1[2:18].set_color(BLUE)     # "Electrical energy"
        bullet1[20:28].set_color(BLUE)  # "work"
        bullet1[34:40].set_color(GOLD)   # "charge"
        bullet1[47:66].set_color(TEAL)    # "potential difference"
        bullet1[67].set_color(BLUE)     # "W"
        bullet1[69:71].set_color(GOLD)    # "ΔQ"
        bullet1[72].set_color(TEAL)       # "V"
        bullet1[74].set_color(RED_A)       # "V"

        bullet1[75].set_color(TEAL)       # "V"
        bullet1[76:78].set_color(PURPLE_A)       # "V"

        # bullet1[77].set_color(RED_A)      # "I"
        # bullet1[78].set_color(TEAL)       # "V"
        # bullet1[79].set_color(YELLOW)     # "t"
        bullet1.next_to(summary_title, DOWN, buff=0.7).to_edge(LEFT, buff=1)
        
        self.play(FadeInByLetter(bullet1))
        self.wait(15)
        
        # Second bullet point - Power definition
        bullet2 = TexText(
            r"2. Power is rate of energy transfer: $P = \frac{W}{t} = IV$ (battery), $P = I^2R$ (resistor)", 
            font_size=30
        )
        bullet2[2:7].set_color(GREEN)     # "Power"
        bullet2[15:21].set_color(BLUE)    # "energy"
        bullet2[30].set_color(GREEN)      # "P"
        bullet2[32].set_color(BLUE)     # "W"
        bullet2[34].set_color(PURPLE_A)     # "t"
        bullet2[36].set_color(RED_A)      # "I"
        bullet2[37].set_color(TEAL)       # "V"
        bullet2[48].set_color(GREEN)      # "P"
        bullet2[50].set_color(RED_A)      # "I"
        bullet2[52].set_color(PURPLE)      # "^2"
        bullet2.next_to(bullet1, DOWN, buff=0.4).align_to(bullet1, LEFT)
        
        self.play(FadeInByLetter(bullet2))
        self.wait(15)
        
        # Third bullet point - Energy dissipation
        bullet3 = TexText(
            r"3. Energy dissipated as heat in resistors due to electron-nucleus collisions", 
            font_size=30
        )
        bullet3[2:8].set_color(BLUE)      # "Energy"
        bullet3[20:24].set_color(RED)      # "dissipated"
        # bullet3[23:27].set_color(ORANGE)  # "heat"
        bullet3[26:35].set_color(PURPLE)  # "resistors"
        # bullet3[48:56].set_color(BLUE_C)  # "electron"
        # bullet3[57:64].set_color(GREEN)   # "nucleus"
        bullet3.next_to(bullet2, DOWN, buff=0.4).align_to(bullet1, LEFT)
        
        self.play(FadeInByLetter(bullet3))
        self.wait(4.5)
        
        # Fourth bullet point - Efficiency definition
        bullet4 = TexText(
            r"4. Efficiency = $\frac{\text{useful power}}{\text{total power}}$ or $\frac{\text{useful work}}{\text{total work}}$", 
            font_size=30
        )
        bullet4[2:12].set_color_by_gradient(WHITE,YELLOW)   # "Efficiency"
        bullet4[13:24].set_color(GREEN)   # "useful"
        bullet4[25:35].set_color(GREEN)   # "power"
        bullet4[37:47].set_color(BLUE)   # "power"
        bullet4[48:57].set_color(BLUE)   # "useful"
        # bullet4[65:69].set_color(PURPLE_A)    # "energy"
        bullet4.next_to(bullet3, DOWN, buff=0.4).align_to(bullet1, LEFT)
        
        self.play(FadeInByLetter(bullet4))
        self.wait(10.5)
        
        # Fifth bullet point - Real devices
        bullet5 = TexText(
            r"5. Real devices convert electrical energy into light, heat, motion—but always have waste", 
            font_size=30
        )
        bullet5[20:36].set_color(BLUE)    # "electrical energy"
        bullet5[40:45].set_color(YELLOW)  # "light"
        bullet5[46:50].set_color(RED)  # "heat"
        bullet5.next_to(bullet4, DOWN, buff=0.4).align_to(bullet1, LEFT)
        
        self.play(FadeInByLetter(bullet5))
        self.wait(6)
        
        
        # === PART 3: CREATE OVERLAY ===
        overlay = Rectangle(
            width=10, height=6,
            fill_color='#111111',
            fill_opacity=0.85,
            stroke_color=WHITE,
            stroke_width=3
        ).move_to(ORIGIN)
        
        self.play(FadeIn(overlay))
        self.wait(0.5)
        
        # Next lecture title
        next_lecture_label = TexText(r"Next lecture:", font_size=36)
        next_lecture_label.set_color_by_gradient(YELLOW, GOLD)
        next_lecture_label.move_to(np.array([0, 2.5, 0]))
        
        self.play(FadeInByLetter(next_lecture_label))
        self.wait(1)
        
        # === PART 4: SIMPLE CIRCUIT WITH BATTERY AND LIGHTBULB ===
        
        # Create vertical circuit diagram battery symbol (matching Energy5)
        line1 = Line(start=np.array([-0.25, -0.25, 0]), end=np.array([0.25, -0.25, 0]), stroke_width=3, color=WHITE)
        line2 = Line(start=np.array([-0.4, -0.1, 0]), end=np.array([0.4, -0.1, 0]), stroke_width=3, color=WHITE)
        line3 = Line(start=np.array([-0.25, 0.1, 0]), end=np.array([0.25, 0.1, 0]), stroke_width=3, color=WHITE)
        line4 = Line(start=np.array([-0.4, 0.25, 0]), end=np.array([0.4, 0.25, 0]), stroke_width=3, color=WHITE)
        
        connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), stroke_width=2, color=WHITE)
        
        battery = VGroup(line1, line2, line3, line4, connecting_line)
        battery.move_to(np.array([-2, 0, 0]))
        
        # Create light bulb symbol (matching Energy5)
        lightbulb_circle = Circle(radius=0.3, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        lightbulb_cross_1 = Line(
            start=np.array([-0.21, -0.21, 0]), 
            end=np.array([0.21, 0.21, 0]), 
            stroke_width=3, 
            color=WHITE
        )
        lightbulb_cross_2 = Line(
            start=np.array([-0.21, 0.21, 0]), 
            end=np.array([0.21, -0.21, 0]), 
            stroke_width=3, 
            color=WHITE
        )
        
        lightbulb = VGroup(lightbulb_circle, lightbulb_cross_1, lightbulb_cross_2)
        lightbulb.move_to(np.array([2, 0, 0]))
        
        # Create connecting wires (matching Energy5)
        wire_top_from_battery = Line(
            start=np.array([-2, 0.25, 0]),
            end=np.array([-2, 1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_bottom_from_battery = Line(
            start=np.array([-2, -0.25, 0]),
            end=np.array([-2, -1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_top_horizontal = Line(
            start=np.array([-2, 1.5, 0]),
            end=np.array([2, 1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_bottom_horizontal = Line(
            start=np.array([-2, -1.5, 0]),
            end=np.array([2, -1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_right_top = Line(
            start=np.array([2, 0.3, 0]),
            end=np.array([2, 1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_right_bottom = Line(
            start=np.array([2, -0.3, 0]),
            end=np.array([2, -1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        circuit_wires = VGroup(wire_top_from_battery, wire_bottom_from_battery, 
                              wire_top_horizontal, wire_bottom_horizontal,
                              wire_right_top, wire_right_bottom)
        
        # Add + and - signs to circuit diagram (matching Energy5)
        circuit_plus = TexText("+", font_size=16).set_color(RED)
        circuit_plus.next_to(line4, UP, buff=0.1).shift(0.12*RIGHT)
        
        circuit_minus = TexText(r"$-$", font_size=16).set_color(BLUE)
        circuit_minus.next_to(line1, DOWN, buff=0.1).shift(0.12*RIGHT)
        
        # Create arrows from lightbulb
        light_arrow = Arrow(
            start=lightbulb.get_center() + np.array([0.1, 0.1, 0]),
            end=lightbulb.get_center() + np.array([1, 1, 0]),
            stroke_width=3,
            color=YELLOW,
            max_tip_length_to_length_ratio=0.2
        ).set_color(YELLOW)
        
        heat_arrow = Arrow(
            start=lightbulb.get_center() + np.array([0.1, -0.1, 0]),
            end=lightbulb.get_center() + np.array([1, -1, 0]),
            stroke_width=3,
            color='#8B0000',
            max_tip_length_to_length_ratio=0.2
        ).set_color('#8B0000')
        
        # Arrow labels
        light_text = TexText("Light", font_size=24, color=YELLOW)
        light_text.next_to(light_arrow.get_end(), RIGHT, buff=0.1).set_color(YELLOW)
        
        heat_text = TexText("Heat", font_size=24, color="#FF4500")
        heat_text.next_to(heat_arrow.get_end(), RIGHT, buff=0.1).set_color('#8B0000')
        
        # Fade in the circuit
        self.play(
            FadeIn(battery),
            FadeIn(lightbulb),
            FadeIn(circuit_wires),
            FadeIn(circuit_plus),
            FadeIn(circuit_minus),
            ShowCreation(light_arrow),
            ShowCreation(heat_arrow),
            FadeInByLetter(light_text),
            FadeInByLetter(heat_text)
        )
        self.wait(13.5)
        
        # === PART 5: "THIS IS JUST THE BEGINNING..." ===
        beginning_text = TexText("This is just the beginning...", font_size=42, color=WHITE).set_color_by_gradient(BLUE,PURPLE,RED)
        beginning_text.move_to(np.array([0, -2, 0]))
        
        self.play(FadeInByLetter(beginning_text))
        self.wait(3)
        
        # === PART 6: FADE OUT CIRCUIT AND TRANSFORM TITLE ===
        
        # Fade out the entire circuit
        circuit_elements = [battery, lightbulb, circuit_wires, circuit_plus, circuit_minus,
                          light_arrow, heat_arrow, light_text, heat_text, beginning_text]
        
        self.play(
            *[FadeOut(element) for element in circuit_elements],
            run_time=1
        )
        self.wait(1.5)
        
        # Transform title to Kirchoff's Laws
        kirchoff_title = TexText(r"Next lecture: Kirchhoff's Laws", font_size=36)
        kirchoff_title.set_color_by_gradient(YELLOW, GOLD)
        kirchoff_title.move_to(next_lecture_label.get_center())
        
        self.play(ReplacementTransform(next_lecture_label, kirchoff_title))
        self.wait(1)
        
        # === PART 7: PARALLEL CIRCUIT WITH THREE RESISTORS ===
        
        # Create battery (matching Energy5 style)
        line1 = Line(start=np.array([-0.25, -0.25, 0]), end=np.array([0.25, -0.25, 0]), stroke_width=3, color=WHITE)
        line2 = Line(start=np.array([-0.4, -0.1, 0]), end=np.array([0.4, -0.1, 0]), stroke_width=3, color=WHITE)
        line3 = Line(start=np.array([-0.25, 0.1, 0]), end=np.array([0.25, 0.1, 0]), stroke_width=3, color=WHITE)
        line4 = Line(start=np.array([-0.4, 0.25, 0]), end=np.array([0.4, 0.25, 0]), stroke_width=3, color=WHITE)
        connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), stroke_width=2, color=WHITE)
        
        main_battery = VGroup(line1, line2, line3, line4, connecting_line)
        main_battery.move_to(np.array([-3, 0, 0]))
        
        # Create three vertical resistors in parallel with battery
        resistor1 = Rectangle(width=0.3, height=1, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor1.move_to(np.array([-1, 0, 0]))
        
        resistor2 = Rectangle(width=0.3, height=1, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor2.move_to(np.array([0.5, 0, 0]))
        
        resistor3 = Rectangle(width=0.3, height=1, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor3.move_to(np.array([2, 0, 0]))
        
        # Create parallel circuit wires
        # From battery positive terminal up
        wire_from_pos_up = Line(
            start=np.array([-3, 0.25, 0]),
            end=np.array([-3, 1.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        # From battery negative terminal down
        wire_from_neg_down = Line(
            start=np.array([-3, -0.25, 0]),
            end=np.array([-3, -1.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        # Long horizontal wire on top
        wire_top_horizontal = Line(
            start=np.array([-3, 1.5, 0]),
            end=np.array([2, 1.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        # Long horizontal wire on bottom
        wire_bottom_horizontal = Line(
            start=np.array([-3, -1.5, 0]),
            end=np.array([2, -1.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        # Vertical connecting wires for each resistor
        # Wire to R1 (top resistor)
        wire_to_r1 = Line(
            start=np.array([-1, 1.5, 0]),
            end=np.array([-1, 0.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        wire_from_r1 = Line(
            start=np.array([-1, -0.5, 0]),
            end=np.array([-1, -1.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        # Wire to R2 (middle resistor)
        wire_to_r2 = Line(
            start=np.array([0.5, 1.5, 0]),
            end=np.array([0.5, 0.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        wire_from_r2 = Line(
            start=np.array([0.5, -0.5, 0]),
            end=np.array([0.5, -1.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        # Wire to R3 (bottom resistor)
        wire_to_r3 = Line(
            start=np.array([2, 1.5, 0]),
            end=np.array([2, 0.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        wire_from_r3 = Line(
            start=np.array([2, -0.5, 0]),
            end=np.array([2, -1.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        complex_wires = VGroup(
            wire_from_pos_up, wire_from_neg_down, wire_top_horizontal, wire_bottom_horizontal,
            wire_to_r1, wire_from_r1, wire_to_r2, wire_from_r2, wire_to_r3, wire_from_r3
        )
        
        # Battery + and - signs
        complex_plus = TexText("+", font_size=16).set_color(RED)
        complex_plus.next_to(line4, UP, buff=0.1).shift(0.12*RIGHT)
        
        complex_minus = TexText(r"$-$", font_size=16).set_color(BLUE)
        complex_minus.next_to(line1, DOWN, buff=0.1).shift(0.12*RIGHT)
        
        # Resistor labels (positioned above each resistor)
        r1_label = TexText("$R_1$", font_size=24, color=PURPLE)
        r1_label[0].set_color(PURPLE)  # "R"
        r1_label[1].set_color(PURPLE)  # "1"
        r1_label.next_to(resistor1, RIGHT, buff=0.2)
        
        r2_label = TexText("$R_2$", font_size=24, color=PURPLE)
        r2_label[0].set_color(PURPLE)  # "R"
        r2_label[1].set_color(PURPLE)  # "2"
        r2_label.next_to(resistor2, RIGHT, buff=0.2)
        
        r3_label = TexText("$R_3$", font_size=24, color=PURPLE)
        r3_label[0].set_color(PURPLE)  # "R"
        r3_label[1].set_color(PURPLE)  # "3"
        r3_label.next_to(resistor3, RIGHT, buff=0.2)
        
        # Fade in complex circuit
        self.play(
            FadeIn(main_battery),
            FadeIn(complex_wires),
            FadeIn(complex_plus),
            FadeIn(complex_minus),
            FadeIn(resistor1),
            FadeIn(resistor2),
            FadeIn(resistor3),
            FadeInByLetter(r1_label),
            FadeInByLetter(r2_label),
            FadeInByLetter(r3_label),
            run_time=2
        )
        self.wait(1)
        
        # === PART 8: QUESTIONS AND PROMISE ===
        
        # Add questions next to circuit (made bigger)
        current_question = TexText("$I = ?$", font_size=32, color=RED_A)
        current_question[0].set_color(RED_A)  # "I"
        current_question.move_to(np.array([3.5, 0.5, 0]))
        
        resistance_question = TexText("$R = ?$", font_size=32, color=PURPLE)
        resistance_question[0].set_color(PURPLE)  # "R"
        resistance_question.move_to(np.array([3.5, -0.5, 0]))
        
        self.play(
            FadeInByLetter(current_question),
            FadeInByLetter(resistance_question)
        )
        self.wait(2.5)
        
        # Promise text
        promise_text = TexText(
            "We'll generate a set of rules \\\\ for dealing with ANY DC circuit", 
            font_size=42, 
            color=WHITE
        ).set_color_by_gradient(BLUE,PURPLE,RED)
        promise_text.move_to(np.array([0, -2.25, 0]))
        
        self.play(FadeInByLetter(promise_text))
        self.wait(13)
        
        # === PART 9: FINAL FADE OUT ===
        
        # Collect all overlay objects
        overlay_objects = [
            main_battery, complex_wires, complex_plus, complex_minus,
            resistor1, resistor2, resistor3, r1_label, r2_label, r3_label,
            current_question, resistance_question, promise_text
        ]
        
        # Fade out overlay and its contents
        self.play(
            *[UnDrawBorderThenFadeFill(obj, run_time=1) for obj in overlay_objects if hasattr(obj, 'points')],
            *[UnDrawBorderThenFadeFill(obj, run_time=1) for obj in overlay_objects if not hasattr(obj, 'points')],
            UnDrawBorderThenFadeFill(overlay, run_time=1),
            UnDrawBorderThenFadeFill(kirchoff_title, run_time=1),
            run_time=1
        )
        
        # Fade out summary bullet points
        summary_objects = [bullet1, bullet2, bullet3, bullet4, bullet5, summary_title]
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.play(
            *[UnDrawBorderThenFadeFill(obj, run_time=1) for obj in summary_objects],
            run_time=1
        )
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.wait(1)


class Thumbnail(InteractiveScene):
    def construct(self):

        title = TexText("How can we make this useful?", font_size=52, color=WHITE).set_color_by_gradient(WHITE,YELLOW)
        title.to_edge(UP, buff=0.5)
        
        # === PART 1: CREATE SIMPLE CIRCUIT WITH BATTERY AND RESISTOR ===
        
        # Create vertical circuit diagram battery symbol
        line1 = Line(start=np.array([-0.25, -0.25, 0]), end=np.array([0.25, -0.25, 0]), stroke_width=3, color=WHITE)
        line2 = Line(start=np.array([-0.4, -0.1, 0]), end=np.array([0.4, -0.1, 0]), stroke_width=3, color=WHITE)
        line3 = Line(start=np.array([-0.25, 0.1, 0]), end=np.array([0.25, 0.1, 0]), stroke_width=3, color=WHITE)
        line4 = Line(start=np.array([-0.4, 0.25, 0]), end=np.array([0.4, 0.25, 0]), stroke_width=3, color=WHITE)
        
        connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), stroke_width=2, color=WHITE)
        
        circuit_battery = VGroup(line1, line2, line3, line4, connecting_line)
        circuit_battery.move_to(np.array([-2, 0, 0]))
        
        # Create initial resistor symbol
        resistor = Rectangle(
            width=0.4,
            height=1.0,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        ).move_to(np.array([2, 0, 0]))
        
        # Create connecting wires
        wire_top_from_battery = Line(
            start=np.array([-2, 0.25, 0]),
            end=np.array([-2, 1, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        
        wire_bottom_from_battery = Line(
            start=np.array([-2, -0.25, 0]),
            end=np.array([-2, -1, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        
        wire_top_horizontal = Line(
            start=np.array([-2, 1, 0]),
            end=np.array([2, 1, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        
        wire_bottom_horizontal = Line(
            start=np.array([-2, -1, 0]),
            end=np.array([2, -1, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        
        wire_right_top = Line(
            start=np.array([2, 0.5, 0]),
            end=np.array([2, 1, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        
        wire_right_bottom = Line(
            start=np.array([2, -0.5, 0]),
            end=np.array([2, -1, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        
        circuit_wires = VGroup(wire_top_from_battery, wire_bottom_from_battery, 
                              wire_top_horizontal, wire_bottom_horizontal,
                              wire_right_top, wire_right_bottom)
        
        # Add + and - signs to circuit diagram
        circuit_plus = TexText("+", font_size=22).set_color(WHITE)
        circuit_plus.next_to(line4, UP, buff=0.1).shift(0.12*RIGHT)
        
        circuit_minus = TexText(r"$-$", font_size=22).set_color(WHITE)
        circuit_minus.next_to(line1, DOWN, buff=0.1).shift(0.12*RIGHT)
        
        # === CREATE GLOWING EFFECTS USING SURFACE METHOD ===
        
        def create_glow_surface(resolution=200):
            """Create glow surface using grid-based color interpolation"""
            x_range = np.linspace(-7, 7, resolution)
            y_range = np.linspace(-4.5, 4.5, resolution)
            
            # Define glow centers
            battery_center = np.array([-2, 0, 0])
            lightbulb_center = np.array([2, 0, 0])
            
            # Calculate intensity grid for each glow source
            intensity_grid = np.zeros((resolution, resolution, 3))  # RGB channels
            
            for i, x in enumerate(x_range):
                for j, y in enumerate(y_range):
                    pos = np.array([x, y, 0])
                    
                    # Teal glow from battery (extend more to the left)
                    dx_battery = pos[0] - battery_center[0]
                    dy_battery = pos[1] - battery_center[1]
                    # Stretch horizontally to the left
                    r_battery = np.sqrt((dx_battery / 1.5)**2 + dy_battery**2)
                    battery_intensity = np.exp(-r_battery / 2.5) * 1.4
                    if x < 0:
                        intensity_grid[j, i, 0] += battery_intensity * 0.0   # R
                        intensity_grid[j, i, 1] += battery_intensity * 0.8   # G (TEAL)
                        intensity_grid[j, i, 2] += battery_intensity * 0.8   # B (TEAL)
                    
                    # Yellow glow from lightbulb center upward (extend right and up)
                    dx_light = pos[0] - lightbulb_center[0]
                    dy_light = pos[1] - lightbulb_center[1]
                    # Stretch horizontally to the right and vertically upward
                    r_light = np.sqrt((dx_light / 1.8)**2 + (dy_light / 1.8)**2)
                    light_intensity = np.exp(-r_light / 1.8) * 1.2
                    # Apply to upper right (from center upward)
                    if x > 0 and y >= 0:
                        intensity_grid[j, i, 0] += light_intensity * 1.0   # R (YELLOW)
                        intensity_grid[j, i, 1] += light_intensity * 1.0   # G (YELLOW)
                        intensity_grid[j, i, 2] += light_intensity * 0.0   # B
                    
                    # Red/heat glow from lightbulb center downward (extend right and down)
                    dx_heat = pos[0] - lightbulb_center[0]
                    dy_heat = pos[1] - lightbulb_center[1]
                    # Stretch horizontally to the right and vertically downward
                    r_heat = np.sqrt((dx_heat / 1.8)**2 + (dy_heat / 1.8)**2)
                    heat_intensity = np.exp(-r_heat / 1.8) * 1.5
                    # Apply to lower right (from center downward)
                    if x > 0 and y <= 0:
                        intensity_grid[j, i, 0] += heat_intensity * 1.0   # R (RED-ORANGE)
                        intensity_grid[j, i, 1] += heat_intensity * 0.25  # G
                        intensity_grid[j, i, 2] += heat_intensity * 0.0   # B
            
            # Normalize to create fade to #111111 effect
            # Calculate total intensity for each pixel
            total_intensity = np.sqrt(np.sum(intensity_grid**2, axis=2))
            
            # Apply dark grey fade - pixels with low total intensity fade to #111111
            dark_grey = 0.067  # #111111 in RGB (17/255 ≈ 0.067)
            for i in range(resolution):
                for j in range(resolution):
                    total = total_intensity[j, i]
                    if total > 0:
                        # Blend with dark grey based on distance from glow centers
                        blend_factor = min(total / 1.5, 1.0)  # How much of the glow color to keep
                        intensity_grid[j, i, :] = (
                            intensity_grid[j, i, :] * blend_factor + 
                            dark_grey * (1 - blend_factor)
                        )
            
            # Clip values to [0, 1] range
            intensity_grid = np.clip(intensity_grid, 0, 1)
            
            # Create surface as grid of rectangles
            surface_group = VGroup()
            dx = 14.0 / resolution
            dy = 9.0 / resolution
            
            # Sample every 3rd point for performance
            sample_rate = 3
            for i in range(0, resolution, sample_rate):
                for j in range(0, resolution, sample_rate):
                    x = x_range[i]
                    y = y_range[j]
                    
                    # Get RGB values
                    r, g, b = intensity_grid[j, i]
                    
                    # Skip nearly transparent pixels
                    if r + g + b < 0.05:
                        continue
                    
                    # Create color from RGB
                    color = rgb_to_color([r, g, b])
                    opacity = min((r + g + b) / 2.0, 0.7)
                    
                    rect = Rectangle(
                        width=dx * sample_rate + 0.01,
                        height=dy * sample_rate + 0.01,
                        fill_color=color,
                        fill_opacity=opacity,
                        stroke_width=0
                    ).move_to([x, y, 0])
                    rect.set_z_index(1)
                    
                    surface_group.add(rect)
            
            return surface_group
        
        # Create glow surface
        glow_surface = create_glow_surface(resolution=400)
        
        # === PART 4: TRANSFORM RESISTOR TO LIGHT BULB ===
        
        # Create light bulb symbol (circle with cross)
        lightbulb_circle = Circle(radius=0.3, stroke_color=WHITE, stroke_width=5, fill_opacity=0)
        lightbulb_cross_1 = Line(
            start=np.array([-0.21, -0.21, 0]), 
            end=np.array([0.21, 0.21, 0]), 
            stroke_width=5, 
            color=WHITE
        )
        lightbulb_cross_2 = Line(
            start=np.array([-0.21, 0.21, 0]), 
            end=np.array([0.21, -0.21, 0]), 
            stroke_width=5, 
            color=WHITE
        )
        
        lightbulb = VGroup(lightbulb_circle, lightbulb_cross_1, lightbulb_cross_2)
        lightbulb.move_to(resistor.get_center())

        wire_right_top2 = Line(
            start=np.array([2, 0.3, 0]),
            end=np.array([2, 1, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        
        wire_right_bottom2 = Line(
            start=np.array([2, -0.3, 0]),
            end=np.array([2, -1, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        
        # === FADE IN WITH GLOWS ===
        
        # Add glow surface first (behind everything)
        self.add(glow_surface)
        
        self.play(
            FadeIn(circuit_battery),
            FadeIn(circuit_wires),
            FadeIn(circuit_plus),
            FadeIn(circuit_minus),
            run_time=1
        )

        self.play(
            FadeIn(lightbulb),
            ReplacementTransform(wire_right_top, wire_right_top2),
            ReplacementTransform(wire_right_bottom, wire_right_bottom2),
            run_time=1.5
        )

        energy_text = TexText(r"Energy", font_size= 300).shift(2.5*UP)

        energy_text2 = TexText(r"\& Power", font_size= 300).shift(2.5*DOWN)
        energy_text3 = TexText(r"$P=$ ?", font_size= 140).shift(4.5*RIGHT)

        self.add(energy_text,energy_text2,energy_text3)
        
        self.wait(2)










