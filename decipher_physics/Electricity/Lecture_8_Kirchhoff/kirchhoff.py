from manimlib import *
from gtts import gTTS
from contextlib import contextmanager
from pydub import AudioSegment
import numpy as np
from matplotlib import cm
import matplotlib.pyplot as plt
import random
from scipy.integrate import odeint



class Kirchhoff1(InteractiveScene):
    def construct(self):
        # === PART 1: COMPLEX PARALLEL CIRCUIT ===
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_8_Kirchhoff/audio/Lecture_8_Kirchhoff_1.mp3')        
        # Create main battery (vertical, matching previous style)
        line1 = Line(start=np.array([-0.25, -0.25, 0]), end=np.array([0.25, -0.25, 0]), stroke_width=3, color=WHITE)
        line2 = Line(start=np.array([-0.4, -0.1, 0]), end=np.array([0.4, -0.1, 0]), stroke_width=3, color=WHITE)
        line3 = Line(start=np.array([-0.25, 0.1, 0]), end=np.array([0.25, 0.1, 0]), stroke_width=3, color=WHITE)
        line4 = Line(start=np.array([-0.4, 0.25, 0]), end=np.array([0.4, 0.25, 0]), stroke_width=3, color=WHITE)
        connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), stroke_width=2, color=WHITE)
        
        main_battery = VGroup(line1, line2, line3, line4, connecting_line)
        main_battery.move_to(np.array([-4, 0, 0]))
        
        # Create resistors in parallel branches
        resistor1 = Rectangle(width=0.3, height=1, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor1.move_to(np.array([-1.5, 1.5, 0]))
        
        resistor2 = Rectangle(width=0.3, height=1, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor2.move_to(np.array([0, 1.5, 0]))
        
        resistor3 = Rectangle(width=0.3, height=1, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor3.move_to(np.array([1.5, 1.5, 0]))
        
        # Additional resistors in a second parallel branch
        resistor4 = Rectangle(width=0.3, height=1, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor4.move_to(np.array([-1.5, -1.5, 0]))
        
        resistor5 = Rectangle(width=0.3, height=1, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor5.move_to(np.array([0, -1.5, 0]))
        
        # Add a series resistor in one of the branches
        resistor6 = Rectangle(width=1, height=0.3, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor6.move_to(np.array([3, 0, 0]))
        
        # Create complex wiring system
        # Main horizontal wires (top and bottom rails)
        wire_top_main = Line(
            start=np.array([-4, 2.5, 0]),
            end=np.array([1.5, 2.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        wire_bottom_main = Line(
            start=np.array([-4, -2.5, 0]),
            end=np.array([-1.5, -2.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )

        wire_bottom_main_2 = Line(
            start=np.array([0, -2.5, 0]),
            end=np.array([4, -2.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        # Battery connections
        wire_battery_up = Line(
            start=np.array([-4, 0.25, 0]),
            end=np.array([-4, 2.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        wire_battery_down = Line(
            start=np.array([-4, -0.25, 0]),
            end=np.array([-4, -2.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        # Upper branch connections
        wire_to_r1_up = Line(
            start=np.array([-1.5, 2.5, 0]),
            end=np.array([-1.5, 2, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        wire_from_r1_down = Line(
            start=np.array([-1.5, 1, 0]),
            end=np.array([-1.5, 0.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        wire_to_r2_up = Line(
            start=np.array([0, 2.5, 0]),
            end=np.array([0, 2, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        wire_from_r2_down = Line(
            start=np.array([0, 1, 0]),
            end=np.array([0, 0.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        wire_to_r3_up = Line(
            start=np.array([1.5, 2.5, 0]),
            end=np.array([1.5, 2, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        wire_from_r3_down = Line(
            start=np.array([1.5, 1, 0]),
            end=np.array([1.5, 0.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        # Lower branch connections
        wire_to_r4_up = Line(
            start=np.array([-1.5, -0.5, 0]),
            end=np.array([-1.5, -1, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        wire_from_r4_down = Line(
            start=np.array([-1.5, -2, 0]),
            end=np.array([-1.5, -2.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        wire_to_r5_up = Line(
            start=np.array([0, -0.5, 0]),
            end=np.array([0, -1, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        wire_from_r5_down = Line(
            start=np.array([0, -2, 0]),
            end=np.array([0, -2.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        # Middle connecting wires
        wire_middle_horizontal = Line(
            start=np.array([-1.5, 0.5, 0]),
            end=np.array([1.5, 0.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        wire_middle_horizontal_lower = Line(
            start=np.array([-1.5, -0.5, 0]),
            end=np.array([0, -0.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )

        wire_to_r6_left = Line(
            start=np.array([2, 0, 0]),
            end=np.array([2.5, 0, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        wire_from_r6_right = Line(
            start=np.array([4, 0, 0]),
            end=np.array([3.5, 0, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        # Series resistor connections
        wire_to_series = Line(
            start=np.array([1.5, 0.5, 0]),
            end=np.array([2, 0.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        wire_series_vertical_up = Line(
            start=np.array([2, 0.5, 0]),
            end=np.array([2, 0, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        wire_series_vertical_down = Line(
            start=np.array([3.5, -0.15, 0]),
            end=np.array([3.5, -0.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        wire_from_series = Line(
            start=np.array([3.5, -0.5, 0]),
            end=np.array([4, -0.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        # Final connection to bottom rail
        wire_final_down = Line(
            start=np.array([4, 0, 0]),
            end=np.array([4, -2.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        # Group all wires
        complex_wires = VGroup(
            wire_top_main, wire_bottom_main, wire_battery_up, wire_battery_down,
            wire_to_r1_up, wire_from_r1_down, wire_to_r2_up, wire_from_r2_down,
            wire_to_r3_up, wire_from_r3_down, wire_to_r4_up, wire_from_r4_down,
            wire_to_r5_up, wire_from_r5_down, wire_middle_horizontal, wire_middle_horizontal_lower,
            wire_to_series, wire_series_vertical_up, wire_bottom_main_2,
            wire_final_down, wire_to_r6_left, wire_from_r6_right
        )
        
        # Battery + and - signs
        circuit_plus = TexText("+", font_size=18).set_color(RED)
        circuit_plus.next_to(line4, UP, buff=0.1).shift(0.12*RIGHT)
        
        circuit_minus = TexText(r"$-$", font_size=18).set_color(BLUE)
        circuit_minus.next_to(line1, DOWN, buff=0.1).shift(0.12*RIGHT)
        
        # Resistor labels with proper coloring
        r1_label = TexText("$R_1$", font_size=24, color=PURPLE).set_color(PURPLE)
        r1_label.next_to(resistor1, LEFT, buff=0.1)
        
        r2_label = TexText("$R_2$", font_size=24, color=PURPLE).set_color(PURPLE)
        r2_label.next_to(resistor2, LEFT, buff=0.1)
        
        r3_label = TexText("$R_3$", font_size=24, color=PURPLE).set_color(PURPLE)
        r3_label.next_to(resistor3, LEFT, buff=0.1)
        
        r4_label = TexText("$R_4$", font_size=24, color=PURPLE).set_color(PURPLE)
        r4_label.next_to(resistor4, LEFT, buff=0.1)
        
        r5_label = TexText("$R_5$", font_size=24, color=PURPLE).set_color(PURPLE)
        r5_label.next_to(resistor5, LEFT, buff=0.1)
        
        r6_label = TexText("$R_6$", font_size=24, color=PURPLE).set_color(PURPLE)
        r6_label.next_to(resistor6, UP, buff=0.1)
        
        # Create the complete circuit
        complete_circuit = VGroup(
            main_battery, resistor1, resistor2, resistor3, resistor4, resistor5, resistor6,
            complex_wires, circuit_plus, circuit_minus,
            r1_label, r2_label, r3_label, r4_label, r5_label, r6_label
        )
        
        # Scale and position the circuit (moved right and down)
        complete_circuit.move_to(np.array([-2.5, 0.5, 0]))
        
        # Animate circuit appearance
        self.play(
            ShowCreation(main_battery),
            ShowCreation(complex_wires),
            run_time=2
        )  # ⏱️ t = 0:00.00
        
        self.play(
            FadeIn(resistor1), FadeIn(resistor2), FadeIn(resistor3),
            FadeIn(resistor4), FadeIn(resistor5), FadeIn(resistor6),
            FadeIn(circuit_plus), FadeIn(circuit_minus),
            FadeIn(r1_label), FadeIn(r2_label), FadeIn(r3_label),
            FadeIn(r4_label), FadeIn(r5_label), FadeIn(r6_label),
            run_time=1.5
        )  # ⏱️ t = 0:02.00
        
        self.wait(1)  # ⏱️ t = 0:03.50
        
        # === PART 2: FUNDAMENTAL EQUATIONS ===
        
        # Create equations with proper color coding (with \text{} for subscripts)
        eq1 = TexText(r"$V = IR$", font_size=32)
        eq1[0].set_color(TEAL)      # V
        eq1[2].set_color(RED_A)     # I  
        eq1[3].set_color(PURPLE)    # R
        
        eq2 = TexText(r"$P = IV$", font_size=32)
        eq2[0].set_color(GREEN)     # P
        eq2[2].set_color(RED_A)     # I
        eq2[3].set_color(TEAL)      # V
        
        eq3 = TexText(r"$I_{\text{in}} = I_{\text{out}}$", font_size=32)
        eq3[0:3].set_color(RED_A)   # _{\text{in}}
        eq3[4:8].set_color(RED_A)     # I
        
        eq4 = TexText(r"$V_{\text{battery}} = V_{\text{loop}}$", font_size=32)
        eq4[0:8].set_color(TEAL)    # _{\text{battery}}
        eq4[9:14].set_color(TEAL)  # _{\text{circuit}}
        
        # Position equations to the left of circuit and centered vertically
        equations = VGroup(eq1, eq2, eq3, eq4)
        equations.arrange(DOWN, buff=0.4)
        equations.move_to(np.array([3.5, 0.5, 0]))
        
        # Animate equations appearance
        for eq in equations:
            self.play(FadeInByLetter(eq), run_time=0.5)  # ⏱️ t = 0:04.50
        
        
        # === PART 3: LARGE QUESTION MARK ===
        
        big_question = TexText("?", font_size=120, color=WHITE)
        big_question.set_color(YELLOW)
        big_question.move_to(np.array([3.5, -1.5, 0]))
        
        self.play(
            DrawBorderThenFill(big_question),
            run_time=1
        )  # ⏱️ t = 0:05.00
        
        self.wait(1)  # ⏱️ t = 0:06.00
        
        # === PART 4: FADE OUT EQUATIONS AND QUESTION MARK (KEEP CIRCUIT) ===
        
        # Fade out only equations and question mark, keep circuit
        self.play(
            *[FadeOut(obj) for obj in [equations, big_question]],
            run_time=1
        )  # ⏱️ t = 0:07.00
        
        self.wait(0.5)  # ⏱️ t = 0:08.00
        
        # === PART 5: "THIS LECTURE: HOW TO SOLVE ANY DC CIRCUIT" (BELOW CIRCUIT) ===
        
        first_title = TexText(
            "This lecture: current, power, and work done in any DC circuit \\\\(of batteries and resistors)", 
            font_size=42, 
            color=WHITE
        )
        first_title.set_color_by_gradient(BLUE, PURPLE, RED)
        first_title.move_to(np.array([0, -3, 0]))  # Below the circuit
        
        self.play(FadeInByLetter(first_title), run_time=2)  # ⏱️ t = 0:08.50
        self.wait(5)  # ⏱️ t = 0:10.50
        
        # === PART 6: TRANSFORM TO KIRCHHOFF'S LAWS ===
        
        kirchhoff_title = TexText(
            "This lecture: Kirchhoff's Laws", 
            font_size=42, 
            color=WHITE
        )
        kirchhoff_title.set_color_by_gradient(YELLOW, GOLD, ORANGE)
        kirchhoff_title.move_to(np.array([0, -3, 0]))  # Same position as first_title
        
        self.play(
            ReplacementTransform(first_title, kirchhoff_title),
            run_time=1.5
        )  # ⏱️ t = 0:15.50
        
        self.wait(3)  # ⏱️ t = 0:17.00
        
        # === PART 7: FINAL FADE OUT ===
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.play(
            UnDrawBorderThenFadeFill(complete_circuit),
            UnDrawBorderThenFadeFill(kirchhoff_title),
            run_time=1
        )  # ⏱️ t = 0:20.00
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.wait(1)  # ⏱️ t = 0:21.00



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
        # self.play(FadeInByLetter(title_text),FadeInByLetter(subtitle_text))  # ⏱️ t = 0:00.00
        self.wait(1)  # ⏱️ t = 0:01.00
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')
        self.play(FadeOut(title_text),FadeOut(subtitle_text),FadeOut(new_path),run_time=1)  # ⏱️ t = 0:02.00



class Kirchhoff2(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_8_Kirchhoff/audio/Lecture_8_Kirchhoff_2.mp3')        
        
        # === PART 1: TITLE ===
        title = TexText("Previous lecture:", font_size=48, color=WHITE).to_edge(UP, buff=0.5)
        title.set_color_by_gradient(YELLOW, GOLD)
        
        self.play(FadeInByLetter(title))  # ⏱️ t = 0:00.00
        
        # === PART 2: SERIES CIRCUIT (LEFT SIDE) ===
        
        # Create vertical battery symbol
        line1 = Line(start=np.array([-0.3, -0.3, 0]), end=np.array([0.3, -0.3, 0]), stroke_width=3, color=WHITE)
        line2 = Line(start=np.array([-0.5, -0.1, 0]), end=np.array([0.5, -0.1, 0]), stroke_width=3, color=WHITE)
        line3 = Line(start=np.array([-0.3, 0.1, 0]), end=np.array([0.3, 0.1, 0]), stroke_width=3, color=WHITE)
        line4 = Line(start=np.array([-0.5, 0.3, 0]), end=np.array([0.5, 0.3, 0]), stroke_width=3, color=WHITE)
        connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), stroke_width=2, color=WHITE)
        
        series_battery = VGroup(line1, line2, line3, line4, connecting_line)
        series_battery.move_to(np.array([-5, 0, 0]))
        
        # Create three resistors in series (vertically arranged)
        resistor1 = Rectangle(
            width=0.4, height=1.2,
            stroke_color=WHITE, stroke_width=3, fill_opacity=0
        ).move_to(np.array([-0.5, 1.5, 0]))
        
        resistor2 = Rectangle(
            width=0.4, height=1.2,
            stroke_color=WHITE, stroke_width=3, fill_opacity=0
        ).move_to(np.array([-0.5, -0.5, 0]))
        
        resistor3 = Rectangle(
            width=0.4, height=1.2,
            stroke_color=WHITE, stroke_width=3, fill_opacity=0
        ).move_to(np.array([-0.5, -2.5, 0]))
        
        # Create connecting wires for series circuit
        wire_top_from_battery = Line(
            start=np.array([-5, 0.3, 0]),
            end=np.array([-5, 2.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        wire_bottom_from_battery = Line(
            start=np.array([-5, -0.3, 0]),
            end=np.array([-5, -3.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        wire_top_horizontal = Line(
            start=np.array([-5, 2.5, 0]),
            end=np.array([-0.5, 2.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        wire_bottom_horizontal = Line(
            start=np.array([-5, -3.5, 0]),
            end=np.array([-0.5, -3.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        wire_r1_top = Line(
            start=np.array([-0.5, 2.5, 0]),
            end=np.array([-0.5, 2.1, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        wire_r1_r2 = Line(
            start=np.array([-0.5, 0.9, 0]),
            end=np.array([-0.5, 0.1, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        wire_r2_r3 = Line(
            start=np.array([-0.5, -1.1, 0]),
            end=np.array([-0.5, -1.9, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        wire_r3_bottom = Line(
            start=np.array([-0.5, -3.1, 0]),
            end=np.array([-0.5, -3.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        series_wires = VGroup(wire_top_from_battery, wire_bottom_from_battery, 
                             wire_top_horizontal, wire_bottom_horizontal,
                             wire_r1_top, wire_r1_r2, wire_r2_r3, wire_r3_bottom)
        
        # Battery + and - signs
        series_plus = TexText("+", font_size=16).set_color(RED)
        series_plus.next_to(line4, UP, buff=0.1).shift(0.15*RIGHT)
        
        series_minus = TexText(r"$-$", font_size=16).set_color(BLUE)
        series_minus.next_to(line1, DOWN, buff=0.1).shift(0.15*RIGHT)
        
        # Current arrow
        current_arrow = Arrow(
            start=np.array([-3, 2.8, 0]),
            end=np.array([-2, 2.8, 0]),
            stroke_width=3, color=RED_A
        ).set_color(RED_A)
        current_arrow_label = TexText(r"$I$",font_size=24).set_color(RED_A).next_to(current_arrow,UP)
        
        # Fade in series circuit
        self.play(
            FadeIn(series_battery),
            FadeIn(series_wires),
            FadeIn(series_plus),
            FadeIn(series_minus),
            FadeIn(resistor1),
            FadeIn(resistor2),
            FadeIn(resistor3),
            DrawBorderThenFill(current_arrow),
            FadeIn(current_arrow_label),
            run_time=1
        )  # ⏱️ t = 0:01.00
        
        # === PART 3: RIGHT SIDE LECTURE SUMMARIES ===
        
        # Lecture 7 section
        lecture7_title = Tex(r"\underline{\text{Lecture 7:}}", font_size=32, color=WHITE)
        lecture7_title.move_to(np.array([4, 2.5, 0]))
        
        battery_power_eq = Tex(r"\text{Battery: } P = IV", font_size=28)
        battery_power_eq[0:8].set_color(WHITE)  # "Battery: "
        battery_power_eq[8].set_color(GREEN)  # P
        battery_power_eq[10].set_color(RED_A)  # I
        battery_power_eq[11].set_color(TEAL)  # V
        battery_power_eq.next_to(lecture7_title, DOWN, buff=0.3)#.align_to(lecture7_title, LEFT)
        
        resistor_power_eq = Tex(r"\text{Resistor: } P = I^2R", font_size=28)
        resistor_power_eq[0:9].set_color(WHITE)  # "Resistor: "
        resistor_power_eq[9].set_color(GREEN)  # P
        resistor_power_eq[11].set_color(RED_A)  # I
        resistor_power_eq[13].set_color(PURPLE)  # R
        resistor_power_eq.next_to(battery_power_eq, DOWN, buff=0.2)#.align_to(lecture7_title, LEFT)
        
        work_eq = Tex(r"W = P\Delta t", font_size=28)
        work_eq[0].set_color(BLUE)  # W
        work_eq[2].set_color(GREEN)  # P
        work_eq[3:5].set_color(PURPLE_A)  # Δt
        work_eq.next_to(resistor_power_eq, DOWN, buff=0.3)#.align_to(lecture7_title, LEFT)
        
        self.play(FadeInByLetter(lecture7_title))  # ⏱️ t = 0:02.00
        
        self.play(FadeInByLetter(battery_power_eq),FadeInByLetter(resistor_power_eq))  # ⏱️ t = 0:03.00
                
        self.play(FadeInByLetter(work_eq))  # ⏱️ t = 0:04.00
        
        # Add power equations next to components
        battery_p_label = Tex(r"P = IV", font_size=24)
        battery_p_label[0].set_color(GREEN)  # P
        battery_p_label[2].set_color(RED_A)  # I
        battery_p_label[3].set_color(TEAL)  # V
        battery_p_label.next_to(series_battery, RIGHT, buff=0.3)
        
        p1_label = Tex(r"P_1 = I^2R_1", font_size=24)
        p1_label[0:2].set_color(GREEN)  # P_1
        p1_label[3].set_color(RED_A)  # I
        p1_label[5:7].set_color(PURPLE)  # R_1
        p1_label.next_to(resistor1, RIGHT, buff=0.2)
        
        p2_label = Tex(r"P_2 = I^2R_2", font_size=24)
        p2_label[0:2].set_color(GREEN)  # P_2
        p2_label[3].set_color(RED_A)  # I
        p2_label[5:7].set_color(PURPLE)  # R_2
        p2_label.next_to(resistor2, RIGHT, buff=0.2)
        
        p3_label = Tex(r"P_3 = I^2R_3", font_size=24)
        p3_label[0:2].set_color(GREEN)  # P_3
        p3_label[3].set_color(RED_A)  # I
        p3_label[5:7].set_color(PURPLE)  # R_3
        p3_label.next_to(resistor3, RIGHT, buff=0.2)
        
        self.play(
            FadeInByLetter(battery_p_label),
            FadeInByLetter(p1_label),
            FadeInByLetter(p2_label),
            FadeInByLetter(p3_label)
        )  # ⏱️ t = 0:05.00
        self.wait(1)  # ⏱️ t = 0:06.00
        
        # Lecture 6 section
        lecture6_title = Tex(r"\underline{\text{Lecture 6:}}", font_size=32, color=WHITE)
        lecture6_title.next_to(work_eq, DOWN, buff=0.5)#.align_to(lecture7_title, LEFT)
        
        current_concept = Tex(r"\text{Current } I", font_size=28)
        current_concept.set_color(RED_A)  # I
        current_concept.next_to(lecture6_title, DOWN, buff=0.3)#.align_to(lecture7_title, LEFT)
        
        resistance_concept = Tex(r"\text{Resistance } R", font_size=28)
        resistance_concept.set_color(PURPLE)  # R
        resistance_concept.next_to(current_concept, DOWN, buff=0.2)#.align_to(lecture7_title, LEFT)
        
        self.play(FadeInByLetter(lecture6_title))  # ⏱️ t = 0:07.00
        self.wait(1)  # ⏱️ t = 0:08.00
        
        self.play(FadeInByLetter(current_concept))  # ⏱️ t = 0:09.00
        
        self.play(FadeInByLetter(resistance_concept))  # ⏱️ t = 0:10.00
        self.wait(0.5)  # ⏱️ t = 0:11.00
        
        # Lecture 5 section
        lecture5_title = Tex(r"\underline{\text{Lecture 5:}}", font_size=28, color=WHITE)
        lecture5_title.next_to(resistance_concept, DOWN, buff=0.5)#.align_to(lecture7_title, LEFT)
        
        battery_concept = TexText(r"Batteries: $\sim$fixed potential \\ difference $V$", font_size=28)
        battery_concept[16:36].set_color(TEAL)  # "difference "
        battery_concept.next_to(lecture5_title, DOWN, buff=0.3)#.align_to(lecture7_title, LEFT)
        
        self.play(FadeInByLetter(lecture5_title))  # ⏱️ t = 0:11.50
        self.wait(0.5)  # ⏱️ t = 0:12.50
        self.play(FadeInByLetter(battery_concept))  # ⏱️ t = 0:13.00
        self.wait(3)  # ⏱️ t = 0:14.00
        
        # === PART 4: RECTANGLE AROUND RIGHT SIDE ===
        
        # Create rectangle around all right-side content
        right_content = VGroup(lecture7_title, battery_power_eq, resistor_power_eq, work_eq,
                              lecture6_title, current_concept, resistance_concept,
                              lecture5_title, battery_concept)
        
        content_rect = Rectangle(
            width=right_content.get_width() + 0.8,
            height=right_content.get_height() + 0.6,
            stroke_color=YELLOW,
            stroke_width=2,
            fill_opacity=0
        )
        content_rect.move_to(right_content.get_center())
        
        self.play(ShowCreation(content_rect))  # ⏱️ t = 0:17.00
        self.wait(1)  # ⏱️ t = 0:18.00
        
        # === PART 5: SUMMARY TEXT ===
        
        summary_text = TexText(r"$\Rightarrow$Everything we need to calculate DC circuits", font_size=32, color=WHITE)
        summary_text.set_color_by_gradient(BLUE, PURPLE, RED)
        summary_text.next_to(content_rect, DOWN, buff=0.5)
        
        self.play(FadeInByLetter(summary_text))  # ⏱️ t = 0:19.00
        self.wait(5)  # ⏱️ t = 0:20.00
        
        # Transform to question
        question_text = TexText("But how would we go about solving this?", font_size=32, color=WHITE)
        question_text.set_color_by_gradient(YELLOW, ORANGE, RED)
        question_text.move_to(summary_text.get_center())
        
        self.play(ReplacementTransform(summary_text, question_text))  # ⏱️ t = 0:25.00
        self.wait(5)  # ⏱️ t = 0:26.00
        
        # === PART 6: FADE OUT SERIES CIRCUIT AND POWER LABELS ===
        
        series_elements = [series_battery, series_wires, series_plus, series_minus,
                          resistor1, resistor2, resistor3, current_arrow,current_arrow_label,
                          battery_p_label, p1_label, p2_label, p3_label]
        
        self.play(*[FadeOut(element) for element in series_elements])  # ⏱️ t = 0:31.00
        
        # === PART 7: PARALLEL CIRCUIT (copied from Energy6 outro) ===
        
        # Create battery (matching Energy6 style)
        line1 = Line(start=np.array([-0.25, -0.25, 0]), end=np.array([0.25, -0.25, 0]), stroke_width=3, color=WHITE)
        line2 = Line(start=np.array([-0.4, -0.1, 0]), end=np.array([0.4, -0.1, 0]), stroke_width=3, color=WHITE)
        line3 = Line(start=np.array([-0.25, 0.1, 0]), end=np.array([0.25, 0.1, 0]), stroke_width=3, color=WHITE)
        line4 = Line(start=np.array([-0.4, 0.25, 0]), end=np.array([0.4, 0.25, 0]), stroke_width=3, color=WHITE)
        connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), stroke_width=2, color=WHITE)
        
        parallel_battery = VGroup(line1, line2, line3, line4, connecting_line)
        parallel_battery.move_to(np.array([-5, 0, 0]))
        
        # Create three vertical resistors in parallel
        par_resistor1 = Rectangle(width=0.3, height=1, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        par_resistor1.move_to(np.array([-2.5, 0.5, 0]))
        
        par_resistor2 = Rectangle(width=0.3, height=1, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        par_resistor2.move_to(np.array([-1, -0.5, 0]))
        
        par_resistor3 = Rectangle(width=0.3, height=1, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        par_resistor3.move_to(np.array([0.5, -1.5, 0]))
        
        # Create parallel circuit wires
        wire_from_pos_up = Line(
            start=np.array([-5, 0.25, 0]),
            end=np.array([-5, 1.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        wire_from_neg_down = Line(
            start=np.array([-5, -0.25, 0]),
            end=np.array([-5, -2.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        wire_top_horizontal = Line(
            start=np.array([-5, 1.5, 0]),
            end=np.array([0.5, 1.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        wire_bottom_horizontal = Line(
            start=np.array([-5, -2.5, 0]),
            end=np.array([0.5, -2.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        # Vertical connecting wires for each resistor
        wire_to_r1 = Line(
            start=np.array([-2.5, 1.5, 0]),
            end=np.array([-2.5, 1, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        wire_from_r1 = Line(
            start=np.array([-2.5, 0, 0]),
            end=np.array([-2.5, -2.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        wire_to_r2 = Line(
            start=np.array([-1, 1.5, 0]),
            end=np.array([-1, 0, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        wire_from_r2 = Line(
            start=np.array([-1, -1, 0]),
            end=np.array([-1, -2.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        wire_to_r3 = Line(
            start=np.array([0.5, 1.5, 0]),
            end=np.array([0.5, -1, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        wire_from_r3 = Line(
            start=np.array([0.5, -2, 0]),
            end=np.array([0.5, -2.5, 0]),
            stroke_color=ORANGE, stroke_width=4
        )
        
        parallel_wires = VGroup(
            wire_from_pos_up, wire_from_neg_down, wire_top_horizontal, wire_bottom_horizontal,
            wire_to_r1, wire_from_r1, wire_to_r2, wire_from_r2, wire_to_r3, wire_from_r3
        )
        
        # Battery + and - signs
        parallel_plus = TexText("+", font_size=16).set_color(RED)
        parallel_plus.next_to(line4, UP, buff=0.1).shift(0.12*RIGHT)
        
        parallel_minus = TexText(r"$-$", font_size=16).set_color(BLUE)
        parallel_minus.next_to(line1, DOWN, buff=0.1).shift(0.12*RIGHT)
        
        # Current arrow and label
        parallel_current_arrow = Arrow(
            start=np.array([-4.5, 1.8, 0]),
            end=np.array([-3.5, 1.8, 0]),
            stroke_width=3, color=RED_A
        ).set_color(RED_A)
        
        current_i_label = Tex("I", font_size=24).set_color(RED_A)
        current_i_label.next_to(parallel_current_arrow, UP, buff=0.1)
        
        # Fade in parallel circuit
        self.play(
            FadeIn(parallel_battery),
            FadeIn(parallel_wires),
            FadeIn(parallel_plus),
            FadeIn(parallel_minus),
            FadeIn(par_resistor1),
            FadeIn(par_resistor2),
            FadeIn(par_resistor3),
            DrawBorderThenFill(parallel_current_arrow),
            FadeInByLetter(current_i_label),
            run_time=2
        )  # ⏱️ t = 0:32.00
        self.wait(10)  # ⏱️ t = 0:34.00
        
        # === PART 8: VOLTAGE AND INTERNAL RESISTANCE ===
        
        # V = 3V next to battery
        voltage_3v_label = Tex("V = 3 \\text{ V}", font_size=24)
        voltage_3v_label.set_color(TEAL)  # V
        voltage_3v_label.next_to(parallel_battery, RIGHT, buff=0.3).shift(UP*0.2)
        
        self.play(FadeInByLetter(voltage_3v_label))  # ⏱️ t = 0:44.00
        self.wait(8)  # ⏱️ t = 0:45.00
        
        # Internal resistance
        r_internal_label = Tex(r"r_{\text{internal}}", font_size=24, color=PURPLE).set_color(PURPLE)
        r_internal_label.next_to(voltage_3v_label, DOWN, buff=0.3)
        
        self.play(FadeInByLetter(r_internal_label))  # ⏱️ t = 0:53.00
        self.wait(4)  # ⏱️ t = 0:54.00
        
        # Transform to r_internal ≈ 0
        r_internal_approx = Tex(r"r_{\text{internal}} \approx 0", font_size=24, color=PURPLE).set_color(PURPLE)
        r_internal_approx.move_to(r_internal_label.get_center())
        
        self.play(ReplacementTransform(r_internal_label, r_internal_approx),)  # ⏱️ t = 0:58.00
        self.wait(1.5)  # ⏱️ t = 0:59.00
        
        self.play(FadeOut(r_internal_approx))  # ⏱️ t = 1:00.50
        self.wait(0.5)  # ⏱️ t = 1:01.50
        
        # === PART 9: RESISTOR VALUES ===
        
        # Resistor labels
        r1_label = Tex("R_1 = 5 \\, \\Omega", font_size=24)
        r1_label.set_color(PURPLE)  # R_1
        r1_label.next_to(par_resistor1, RIGHT, buff=0.2)
        
        r2_label = Tex("R_2 = 3 \\, \\Omega", font_size=24)
        r2_label.set_color(PURPLE)  # 3
        r2_label.next_to(par_resistor2, RIGHT, buff=0.2)
        
        r3_label = Tex("R_3 = 1 \\, \\Omega", font_size=24)
        r3_label.set_color(PURPLE)  # R_3
        r3_label.next_to(par_resistor3, RIGHT, buff=0.2)
        
        self.play(
            FadeInByLetter(r1_label),
            FadeInByLetter(r2_label),
            FadeInByLetter(r3_label)
        )  # ⏱️ t = 1:02.00
        self.wait(1.5)  # ⏱️ t = 1:03.00
        
        # === PART 10: HIGHLIGHTING KNOWN VALUES ===
        
        # Yellow highlighting boxes
        v_highlight = Rectangle(
            width=voltage_3v_label.get_width() + 0.3,
            height=voltage_3v_label.get_height() + 0.2,
            stroke_color=YELLOW,
            stroke_width=3,
            fill_opacity=0
        )
        v_highlight.move_to(voltage_3v_label.get_center())
        
        r1_highlight = Rectangle(
            width=r1_label.get_width() + 0.3,
            height=r1_label.get_height() + 0.2,
            stroke_color=YELLOW,
            stroke_width=3,
            fill_opacity=0
        )
        r1_highlight.move_to(r1_label.get_center())
        
        r2_highlight = Rectangle(
            width=r2_label.get_width() + 0.3,
            height=r2_label.get_height() + 0.2,
            stroke_color=YELLOW,
            stroke_width=3,
            fill_opacity=0
        )
        r2_highlight.move_to(r2_label.get_center())
        
        r3_highlight = Rectangle(
            width=r3_label.get_width() + 0.3,
            height=r3_label.get_height() + 0.2,
            stroke_color=YELLOW,
            stroke_width=3,
            fill_opacity=0
        )
        r3_highlight.move_to(r3_label.get_center())
        
        known_text = TexText("Known beforehand", font_size=40, color=YELLOW).set_color(YELLOW)
        known_text.next_to(parallel_wires, DOWN, buff=0.8).shift(0.5*UP)
        T_text = TexText(r"Assume $T$ stays roughly fixed", font_size=32, color=YELLOW)
        T_text.next_to(known_text, DOWN, buff=0.2)
        T_text[6].set_color(RED)

        self.play(
            ShowCreation(v_highlight),
            ShowCreation(r1_highlight),
            ShowCreation(r2_highlight),
            ShowCreation(r3_highlight),
            FadeInByLetter(known_text)
        )  # ⏱️ t = 1:04.50
        self.wait(7)  # ⏱️ t = 1:05.50
        self.play(FadeInByLetter(T_text))  # ⏱️ t = 1:12.50
        self.wait(3.5)  # ⏱️ t = 1:13.50
        fixed_text = TexText(r"$V$, $R$ roughly fixed no matter circuit design", font_size=32, color=YELLOW).move_to(known_text.get_center())
        fixed_text[0].set_color(TEAL)
        fixed_text[2].set_color(PURPLE)
        self.play(FadeOutByLetter(T_text),ReplacementTransform(known_text,fixed_text))  # ⏱️ t = 1:17.00
        # Fade out highlights and known text
        self.wait(4)  # ⏱️ t = 1:18.00
        self.play(
            FadeOut(v_highlight),
            FadeOut(r1_highlight),
            FadeOut(r2_highlight),
            FadeOut(r3_highlight),
            FadeOut(fixed_text)
        )  # ⏱️ t = 1:22.00
        self.wait(1)  # ⏱️ t = 1:23.00
        
        # === PART 11: UNKNOWN VALUES ===
        
        # Transform current label to I = ?
        current_unknown = Tex(r"I =\text{ ?}", font_size=24, color=RED_A).set_color(RED_A)
        current_unknown.move_to(current_i_label.get_center())
        
        self.play(ReplacementTransform(current_i_label, current_unknown))  # ⏱️ t = 1:24.00
        
        # Add P = ? next to battery
        battery_p_unknown = Tex(r"P = \text{ ?}", font_size=24, color=GREEN).set_color(GREEN)
        battery_p_unknown.next_to(parallel_battery, RIGHT, buff=0.3)
        
        self.play(FadeInByLetter(battery_p_unknown),voltage_3v_label.animate.shift(0.15*UP))  # ⏱️ t = 1:25.00
        
        # Add P = ? next to each resistor
        p1_unknown = Tex(r"P = \text{ ?}", font_size=24, color=GREEN).set_color(GREEN)
        p1_unknown.next_to(par_resistor1, RIGHT)
        
        p2_unknown = Tex(r"P = \text{ ?}", font_size=24, color=GREEN).set_color(GREEN)
        p2_unknown.next_to(par_resistor2, RIGHT)
        
        p3_unknown = Tex(r"P = \text{ ?}", font_size=24, color=GREEN).set_color(GREEN)
        p3_unknown.next_to(par_resistor3, RIGHT)
        
        self.play(
            r1_label.animate.shift(0.3*UP),
            r2_label.animate.shift(0.3*UP),
            r3_label.animate.shift(0.3*UP),
            FadeInByLetter(p1_unknown),
            FadeInByLetter(p2_unknown),
            FadeInByLetter(p3_unknown)
        )  # ⏱️ t = 1:26.00
        
        # Add W = ? below each P = ?
        battery_w_unknown = Tex(r"W = \text{ ?}", font_size=24, color=BLUE).set_color(BLUE)
        battery_w_unknown.next_to(battery_p_unknown, DOWN, buff=0.2)
        
        w1_unknown = Tex(r"W = \text{ ?}", font_size=24, color=BLUE).set_color(BLUE)
        w1_unknown.next_to(p1_unknown, DOWN, buff=0.2)
        
        w2_unknown = Tex(r"W = \text{ ?}", font_size=24, color=BLUE).set_color(BLUE)
        w2_unknown.next_to(p2_unknown, DOWN, buff=0.2)
        
        w3_unknown = Tex(r"W = \text{ ?}", font_size=24, color=BLUE).set_color(BLUE)
        w3_unknown.next_to(p3_unknown, DOWN, buff=0.2)
        
        self.play(
            FadeInByLetter(battery_w_unknown),
            FadeInByLetter(w1_unknown),
            FadeInByLetter(w2_unknown),
            FadeInByLetter(w3_unknown)
        )  # ⏱️ t = 1:27.00
        self.wait(1)  # ⏱️ t = 1:28.00
        
        # === PART 12: FINAL SUMMARY TEXT ===
        
        unknown_summary = TexText("Unknown: current $I$, power $P$, work done $W$", font_size=28, color=WHITE).set_color(YELLOW)
        unknown_summary[8:16].set_color(RED_A)  # I
        unknown_summary[17:23].set_color(GREEN)  # P
        unknown_summary[24:33].set_color(BLUE)  # W
        unknown_summary.next_to(parallel_wires, DOWN, buff=0.8).shift(0.5*UP)
        
        self.play(FadeInByLetter(unknown_summary))  # ⏱️ t = 1:29.00
        self.wait(2)  # ⏱️ t = 1:30.00
        
        # === PART 13: FINAL FADE OUT ===
        
        # Collect all objects for fade out
        all_objects = [
            title, content_rect, right_content, question_text,
            parallel_battery, parallel_wires, parallel_plus, parallel_minus,
            par_resistor1, par_resistor2, par_resistor3, parallel_current_arrow,
            voltage_3v_label, r1_label, r2_label, r3_label,
            current_unknown, battery_p_unknown, p1_unknown, p2_unknown, p3_unknown,
            battery_w_unknown, w1_unknown, w2_unknown, w3_unknown, unknown_summary
        ]
        
        self.play(
            *[UnDrawBorderThenFadeFill(obj, run_time=2) for obj in all_objects if hasattr(obj, 'points')],
            *[UnDrawBorderThenFadeFill(obj, run_time=2) for obj in all_objects if not hasattr(obj, 'points')],
            run_time=1
        )  # ⏱️ t = 1:32.00
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.wait(1)  # ⏱️ t = 1:34.00


class Kirchhoff3(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_8_Kirchhoff/audio/Lecture_8_Kirchhoff_3.mp3')        
        
        # === PART 1: MAIN TITLE ===
        main_title = TexText("Kirchhoff's current law (KCL):", font_size=48, color=WHITE)
        main_title.set_color_by_gradient(YELLOW, GOLD)
        main_title.to_edge(UP, buff=0.5)
        main_title.set_z_index(30)
        
        self.play(FadeInByLetter(main_title))  # ⏱️ t = 0:00.00
        self.wait(1)  # ⏱️ t = 0:01.00
        
        # === PART 2: GUSTAV ROBERT KIRCHHOFF CAPTION ===
        gustav_caption = TexText(r"\underline{Gustav Robert Kirchhoff (1845):}", font_size=32, color=WHITE)
        gustav_caption.next_to(main_title, DOWN, buff=0.3).shift(3.5*LEFT)
        gustav_caption.set_z_index(30)
        
        self.play(FadeInByLetter(gustav_caption))  # ⏱️ t = 0:02.00
        self.wait(1)  # ⏱️ t = 0:03.00
        
        # === PART 3: WIRE JUNCTION WITH ELECTRON FLOW ===
        
        # Create wire junction with cleaner design - moved more centrally
        wire_width = 1.2
        junction_x = 2  # Moved junction more centrally
        
        # Create main horizontal wire (left part) - extended further left
        main_wire = Rectangle(
            width=12, height=wire_width,
            fill_color=ORANGE, fill_opacity=0.3,
            stroke_width=0  # No outline
        )
        main_wire.move_to(np.array([-3, 0, 0]))
        main_wire.set_z_index(5)
        
        # Create upper diagonal branch - extend it much further off screen
        upper_branch = Rectangle(
            width=10, height=wire_width,
            fill_color=ORANGE, fill_opacity=0.3,
            stroke_width=0  # No outline
        )
        upper_branch.rotate(PI/4)
        upper_branch.move_to(np.array([junction_x + 4.735, 3.935, 0]))
        upper_branch.set_z_index(5)
        
        # Create lower diagonal branch - extend it much further off screen
        lower_branch = Rectangle(
            width=10, height=wire_width,
            fill_color=ORANGE, fill_opacity=0.3,
            stroke_width=0  # No outline
        )
        lower_branch.rotate(-PI/4)
        lower_branch.move_to(np.array([junction_x + 4.735, -3.935, 0]))
        lower_branch.set_z_index(5)
        
        # Create clean junction outlines - simple =< shape
        # Main wire outline (extended left)
        main_wire_outline_top = Line(
            start=np.array([-9, wire_width/2, 0]),
            end=np.array([junction_x + 0.6, wire_width/2, 0]),
            stroke_color=ORANGE, stroke_width=3
        )
        main_wire_outline_bottom = Line(
            start=np.array([-9, -wire_width/2, 0]),
            end=np.array([junction_x + 0.6, -wire_width/2, 0]),
            stroke_color=ORANGE, stroke_width=3
        )
        
        # Upper branch outlines - extended further
        upper_start = np.array([2.25, wire_width/2, 0])
        upper_end = np.array([2.25 + 5, 5 + wire_width/2, 0])
        upper_outline_1 = Line(
            start=np.array([2.6, wire_width/2, 0]),
            end=np.array([2.6 + 5, 5 + wire_width/2, 0]),
            stroke_color=ORANGE, stroke_width=3
        )
        upper_outline_2 = Line(
            start=np.array([3.6, 0, 0]),
            end=np.array([3.6 + 5, 5, 0]),
            stroke_color=ORANGE, stroke_width=3
        )
        
        # Lower branch outlines - extended further
        lower_outline_1 = Line(
            start=np.array([2.6, -wire_width/2, 0]),
            end=np.array([2.6 + 5, -5 + -wire_width/2, 0]),
            stroke_color=ORANGE, stroke_width=3
        )
        lower_outline_2 = Line(
            start=np.array([3.6, 0, 0]),
            end=np.array([3.6 + 5, -5, 0]),
            stroke_color=ORANGE, stroke_width=3
        )
        
        # Create triangular fill areas for the empty spaces
        # Two small triangles above the right end of the horizontal rectangle
        small_triangle_upper = Polygon(
            np.array([3, -0.6, 0]),  # Top right of horizontal rectangle
            np.array([2.6, -0.6, 0]),  # Start of upper connecting line
            np.array([2.8 , -0.8, 0]),  # End of upper outline
            fill_color=ORANGE, fill_opacity=0.3,
            stroke_width=0
        )
        small_triangle_upper.set_z_index(4)
        
        small_triangle_lower = Polygon(
            np.array([3, 0.6, 0]),  # Bottom right of horizontal rectangle
            np.array([2.6, 0.6, 0]),  # Start of lower connecting line
            np.array([2.8 , 0.8, 0]),  # End of lower outline
            fill_color=ORANGE, fill_opacity=0.3,
            stroke_width=0
        )
        small_triangle_lower.set_z_index(4)
        
        # Larger triangle between the end of horizontal rectangle and connecting lines
        large_triangle = Polygon(
            np.array([3, wire_width/2, 0]),  # Top right of horizontal rectangle
            np.array([3, -wire_width/2, 0]),  # Bottom right of horizontal rectangle
            np.array([3.6, 0, 0]),  # Start of connecting lines
            fill_color=ORANGE, fill_opacity=0.3,
            stroke_width=0
        )
        large_triangle.set_z_index(4)
        
        junction_outlines = VGroup(
            main_wire_outline_top, main_wire_outline_bottom,
            upper_outline_1, upper_outline_2,
            lower_outline_1, lower_outline_2
        )
        junction_outlines.set_z_index(6)

        def create_nucleus():
            nucleus_core = GlowDot(radius=0.08, color=RED_C, glow_factor=2.0)
            proton1 = GlowDot(radius=0.025, color=RED_C, glow_factor=1.5).shift(0.03*UP + 0.02*LEFT)
            proton2 = GlowDot(radius=0.025, color=RED_C, glow_factor=1.5).shift(0.03*DOWN + 0.02*RIGHT)
            neutron1 = GlowDot(radius=0.025, color=GREEN_C, glow_factor=1.5).shift(0.03*UP + 0.02*RIGHT)
            neutron2 = GlowDot(radius=0.025, color=GREEN_C, glow_factor=1.5).shift(0.03*DOWN + 0.02*LEFT)
            return Group(nucleus_core, proton1, proton2, neutron1, neutron2)
        
        # Create nuclei in main wire (multiple rows) - more evenly distributed
        main_nuclei = Group()
        for i in range(18):  # More nuclei for longer wire
            for row in range(3):  # 3 rows of nuclei
                nucleus = create_nucleus()
                x_pos = -9 + i * 0.7  # Updated for longer wire
                y_pos = (row - 1) * 0.4  # Center row at y=0
                nucleus.move_to(np.array([x_pos, y_pos, 0]))
                nucleus.set_z_index(10)
                main_nuclei.add(nucleus)
        
        # Create nuclei in upper branch (three diagonal rows) - aligned with rectangle
        upper_nuclei = Group()
        for i in range(12):  # Nuclei for the diagonal branch
            for row in range(3):  # 3 diagonal rows of nuclei
                nucleus = create_nucleus()
                t = i / 11.0
                # Align with the upper diagonal rectangle geometry
                # The rectangle is rotated PI/4 and positioned at [junction_x + 4.735, 3.935, 0]
                # We need to position nuclei along the rectangle's length
                base_x = junction_x + 4.735 + (t - 0.5) * 6.57  # Along the rotated rectangle
                base_y = 3.935 + (t - 0.5) * 6.57  # Along the rotated rectangle
                # Create three rows by offsetting perpendicular to the diagonal (wire_width spacing)
                offset_x = (row - 1) * 0.4 * np.cos(PI/4 + PI/2)  # Perpendicular to diagonal
                offset_y = (row - 1) * 0.4 * np.sin(PI/4 + PI/2)  # Perpendicular to diagonal
                nucleus.move_to(np.array([base_x + offset_x, base_y + offset_y, 0]))
                nucleus.set_z_index(10)
                upper_nuclei.add(nucleus)
        
        # Create nuclei in lower branch (three diagonal rows) - aligned with rectangle
        lower_nuclei = Group()
        for i in range(12):  # Nuclei for the diagonal branch
            for row in range(3):  # 3 diagonal rows of nuclei
                nucleus = create_nucleus()
                t = i / 11.0
                # Align with the lower diagonal rectangle geometry
                # The rectangle is rotated -PI/4 and positioned at [junction_x + 4.735, -3.935, 0]
                base_x = junction_x + 4.735 + (t - 0.5) * 6.57  # Along the rotated rectangle
                base_y = -3.935 - (t - 0.5) * 6.57  # Along the rotated rectangle
                # Create three rows by offsetting perpendicular to the diagonal (wire_width spacing)
                offset_x = (row - 1) * 0.4 * np.cos(-PI/4 + PI/2)  # Perpendicular to diagonal
                offset_y = (row - 1) * 0.4 * np.sin(-PI/4 + PI/2)  # Perpendicular to diagonal
                nucleus.move_to(np.array([base_x + offset_x, base_y + offset_y, 0]))
                nucleus.set_z_index(10)
                lower_nuclei.add(nucleus)
        
        # ====== CHANGED: Create one electron per nucleus ======
        # Create electrons for main wire - one per nucleus
        main_electrons = []
        for nucleus in main_nuclei:
            electron = GlowDot(radius=0.04, color=BLUE_C, glow_factor=2.0)
            # Position electron slightly offset from its nucleus
            nucleus_pos = nucleus.get_center()
            offset = np.array([np.random.uniform(-0.15, 0.15), 
                             np.random.uniform(-0.15, 0.15), 0])
            electron.move_to(nucleus_pos + offset)
            electron.set_z_index(15)
            main_electrons.append(electron)
        
        # Create electrons for upper branch - one per nucleus
        upper_electrons = []
        for nucleus in upper_nuclei:
            electron = GlowDot(radius=0.04, color=BLUE_C, glow_factor=2.0)
            nucleus_pos = nucleus.get_center()
            offset = np.array([np.random.uniform(-0.15, 0.15), 
                             np.random.uniform(-0.15, 0.15), 0])
            electron.move_to(nucleus_pos + offset)
            electron.set_z_index(15)
            upper_electrons.append(electron)
        
        # Create electrons for lower branch - one per nucleus
        lower_electrons = []
        for nucleus in lower_nuclei:
            electron = GlowDot(radius=0.04, color=BLUE_C, glow_factor=2.0)
            nucleus_pos = nucleus.get_center()
            offset = np.array([np.random.uniform(-0.15, 0.15), 
                             np.random.uniform(-0.15, 0.15), 0])
            electron.move_to(nucleus_pos + offset)
            electron.set_z_index(15)
            lower_electrons.append(electron)
        # ====== END CHANGES ======
        
        not_to_scale_text = TexText(r"not to scale",font_size=20).shift(0.75*UP+5*LEFT)

        # Fade in the wire junction
        self.play(
            FadeIn(main_wire),
            FadeIn(upper_branch),
            FadeIn(lower_branch),
            FadeIn(small_triangle_upper),
            FadeIn(small_triangle_lower),
            FadeIn(large_triangle),
            DrawBorderThenFill(junction_outlines),
            FadeIn(main_nuclei),
            FadeIn(upper_nuclei),
            FadeIn(lower_nuclei),
            FadeInByLetter(not_to_scale_text),
            *[FadeIn(electron) for electron in main_electrons],
            *[FadeIn(electron) for electron in upper_electrons],
            *[FadeIn(electron) for electron in lower_electrons]
        )  # ⏱️ t = 0:04.00

        # === PART 4: ELECTRON MOTION UPDATERS ===
        
        drift_speed = 0.4
        random_strength = 0.2
        
        def create_main_electron_updater(electron_mob, electron_index):
            def electron_updater(mob, dt):
                current_pos = mob.get_center()
                
                # Drift component (left to right)
                drift_dx = drift_speed * dt
                
                # Random walk component
                random_dx = random_strength * dt * (np.random.random() - 0.5)
                random_dy = random_strength * dt * (np.random.random() - 0.5)
                
                new_x = current_pos[0] + drift_dx + random_dx
                new_y = current_pos[1] + random_dy
                
                # Keep within wire boundaries
                if new_y > 0.4:
                    new_y = 0.35
                elif new_y < -0.4:
                    new_y = -0.35
                
                # When electron reaches junction area, randomly choose path
                if new_x >= 2.6:  # Junction starts at 2.6
                    # Reset to start with some randomness
                    new_x = -9 + np.random.uniform(-0.5, 0.5)
                    new_y = np.random.uniform(-0.4, 0.4)
                    
                    # Randomly assign to upper or lower branch
                    if np.random.random() < 0.5:
                        # Move to upper branch
                        upper_electrons.append(electron_mob)
                        if electron_mob in main_electrons:
                            main_electrons.remove(electron_mob)
                        electron_mob.clear_updaters()
                        electron_mob.add_updater(create_upper_electron_updater(electron_mob))
                    else:
                        # Move to lower branch  
                        lower_electrons.append(electron_mob)
                        if electron_mob in main_electrons:
                            main_electrons.remove(electron_mob)
                        electron_mob.clear_updaters()
                        electron_mob.add_updater(create_lower_electron_updater(electron_mob))
                    return
                
                mob.move_to(np.array([new_x, new_y, 0]))
            
            return electron_updater
        
        def create_upper_electron_updater(electron_mob):
            def electron_updater(mob, dt):
                current_pos = mob.get_center()
                
                # Move along diagonal path from 3.6 to 8.6
                drift_dx = drift_speed * dt * np.cos(PI/4)
                drift_dy = drift_speed * dt * np.sin(PI/4)
                
                random_dx = random_strength * dt * (np.random.random() - 0.5)
                random_dy = random_strength * dt * (np.random.random() - 0.5)
                
                new_x = current_pos[0] + drift_dx + random_dx
                new_y = current_pos[1] + drift_dy + random_dy
                
                # If electron reaches end, move back to main wire start
                if new_x >= 8.6 or new_y >= 5:
                    new_x = -9 + np.random.uniform(-0.5, 0.5)
                    new_y = np.random.uniform(-0.3, 0.3)
                    if electron_mob in upper_electrons:
                        upper_electrons.remove(electron_mob)
                    main_electrons.append(electron_mob)
                    electron_mob.clear_updaters()
                    electron_mob.add_updater(create_main_electron_updater(electron_mob, len(main_electrons)))
                
                mob.move_to(np.array([new_x, new_y, 0]))
            
            return electron_updater
        
        def create_lower_electron_updater(electron_mob):
            def electron_updater(mob, dt):
                current_pos = mob.get_center()
                
                # Move along diagonal path from 3.6 to 8.6
                drift_dx = drift_speed * dt * np.cos(-PI/4)
                drift_dy = drift_speed * dt * np.sin(-PI/4)
                
                random_dx = random_strength * dt * (np.random.random() - 0.5)
                random_dy = random_strength * dt * (np.random.random() - 0.5)
                
                new_x = current_pos[0] + drift_dx + random_dx
                new_y = current_pos[1] + drift_dy + random_dy
                
                # If electron reaches end, move back to main wire start
                if new_x >= 8.6 or new_y <= -5:
                    new_x = -9 + np.random.uniform(-0.5, 0.5)
                    new_y = np.random.uniform(-0.3, 0.3)
                    if electron_mob in lower_electrons:
                        lower_electrons.remove(electron_mob)
                    main_electrons.append(electron_mob)
                    electron_mob.clear_updaters()
                    electron_mob.add_updater(create_main_electron_updater(electron_mob, len(main_electrons)))
                
                mob.move_to(np.array([new_x, new_y, 0]))
            
            return electron_updater
        
        # Add updaters to electrons
        for i, electron in enumerate(main_electrons):
            electron.add_updater(create_main_electron_updater(electron, i))
        
        for electron in upper_electrons:
            electron.add_updater(create_upper_electron_updater(electron))
            
        for electron in lower_electrons:
            electron.add_updater(create_lower_electron_updater(electron))
        
        self.wait(5)  # ⏱️ t = 0:05.00
        
        # === PART 5: CURRENT ARROWS AND LABELS ===
        
        # I1 arrow (opposite to electron flow) - horizontal as before
        i1_arrow = Arrow(
            start=np.array([0, -1.0, 0]),
            end=np.array([-3, -1.0, 0]),
            color=RED_A,
            stroke_width=3,
            max_tip_length_to_length_ratio=0.15
        ).set_color(RED_A)
        i1_arrow.set_z_index(25)
        
        i1_label = Tex("I_1", font_size=32, color=RED_A).set_color(RED_A)
        i1_label.next_to(i1_arrow, DOWN, buff=0.1)
        i1_label.set_z_index(25)
        
        # I2 arrow (upper branch) - moved further left to avoid wire overlap
        i2_arrow = Arrow(
            start=np.array([4, 2.5, 0]),
            end=np.array([3, 1.5, 0]),
            color=RED_A,
            stroke_width=3,
            max_tip_length_to_length_ratio=0.15
        ).set_color(RED_A)
        i2_arrow.set_z_index(25)
        
        i2_label = Tex("I_2", font_size=32, color=RED_A).set_color(RED_A)
        i2_label.next_to(i2_arrow, UP + LEFT, buff=0.1).shift(DOWN*0.5)
        i2_label.set_z_index(25)
        
        # I3 arrow (lower branch) - moved further left to avoid wire overlap
        i3_arrow = Arrow(
            start=np.array([4, -2.5, 0]),
            end=np.array([3, -1.5, 0]),
            color=RED_A,
            stroke_width=3,
            max_tip_length_to_length_ratio=0.15
        ).set_color(RED_A)
        i3_arrow.set_z_index(25)
        
        i3_label = Tex("I_3", font_size=32, color=RED_A).set_color(RED_A)
        i3_label.next_to(i3_arrow, DOWN + LEFT, buff=0.1).shift(UP*0.5)
        i3_label.set_z_index(25)
        
        # === PART 6: KCL TEXT EXPLANATION ===
        
        kcl_explanation = TexText(r"Current into junction $I_{\text{in}}$ = Current out of junction $I_{\text{out}}$", 
                                font_size=28, color=WHITE)
        kcl_explanation[0:7].set_color(RED_A)
        kcl_explanation[19:22].set_color(RED_A)
        kcl_explanation[23:30].set_color(RED_A)
        kcl_explanation[43:47].set_color(RED_A)
        kcl_explanation.next_to(gustav_caption, DOWN, buff=0.2)
        kcl_explanation.set_z_index(30)

        self.play(FadeInByLetter(kcl_explanation))  # ⏱️ t = 0:10.00
        self.wait(4.5)  # ⏱️ t = 0:11.00

        self.play(
            ShowCreation(i1_arrow),
        )  # ⏱️ t = 0:15.50
        self.wait(4.5)  # ⏱️ t = 0:16.50
        
        self.play(
            ShowCreation(i2_arrow),
            ShowCreation(i3_arrow),
        )  # ⏱️ t = 0:21.00
        self.wait(2)  # ⏱️ t = 0:22.00
        
        # === PART 7: KCL EQUATION ===
        kcl_equation0 = Tex(r"I_{\text{in}} = I_{\text{out}}", font_size=36, color=WHITE)
        kcl_equation0[0:3].set_color(RED_A)  # I_1
        kcl_equation0[4:8].set_color(RED_A)  # I_2
        kcl_equation0.move_to(np.array([0, -2.5, 0]))  # Moved up
        kcl_equation0.set_z_index(30)

        
        kcl_equation = Tex("I_1 = I_2 + I_3", font_size=36, color=WHITE)
        kcl_equation[0:2].set_color(RED_A)  # I_1
        kcl_equation[3:5].set_color(RED_A)  # I_2
        kcl_equation[6:8].set_color(RED_A) # I_3
        kcl_equation.move_to(np.array([0, -2.5, 0]))  # Moved up
        kcl_equation.set_z_index(30)
        
        self.play(FadeInByLetter(kcl_equation0))  # ⏱️ t = 0:24.00
        self.wait(5)  # ⏱️ t = 0:25.00
        self.play(FadeIn(i1_label))  # ⏱️ t = 0:30.00
        self.wait(3)  # ⏱️ t = 0:31.00
        self.play(FadeIn(i2_label),FadeIn(i3_label))  # ⏱️ t = 0:34.00
        self.wait(1)  # ⏱️ t = 0:35.00
        self.play(ReplacementTransform(kcl_equation0,kcl_equation))  # ⏱️ t = 0:36.00
        
        # === PART 8: FADE OUT JUNCTION DIAGRAM ===
        
        self.wait(11)  # ⏱️ t = 0:37.00
        # Stop electron motion
        for electron in main_electrons + upper_electrons + lower_electrons:
            electron.clear_updaters()
        
        junction_objects = [
            junction_outlines,
            i1_arrow, i2_arrow, i3_arrow, i1_label, i2_label, i3_label,
            kcl_equation, not_to_scale_text
        ] 
        fade_objects = [main_wire, upper_branch, lower_branch, large_triangle, small_triangle_lower, small_triangle_upper, main_nuclei, upper_nuclei, lower_nuclei] + main_electrons + upper_electrons + lower_electrons


        self.play(
            *[UnDrawBorderThenFadeFill(obj) for obj in junction_objects],
            *[FadeOut(obj2) for obj2 in fade_objects], run_time=1
        )  # ⏱️ t = 0:48.00
        self.wait(0.5)  # ⏱️ t = 0:49.00
        
        # === PART 9: PARALLEL CIRCUIT FROM PREVIOUS LECTURE ===
        
        # Create battery (matching previous style) - scaled up
        line1 = Line(start=np.array([-0.35, -0.35, 0]), end=np.array([0.35, -0.35, 0]), stroke_width=4, color=WHITE)
        line2 = Line(start=np.array([-0.5, -0.15, 0]), end=np.array([0.5, -0.15, 0]), stroke_width=4, color=WHITE)
        line3 = Line(start=np.array([-0.35, 0.15, 0]), end=np.array([0.35, 0.15, 0]), stroke_width=4, color=WHITE)
        line4 = Line(start=np.array([-0.5, 0.35, 0]), end=np.array([0.5, 0.35, 0]), stroke_width=4, color=WHITE)
        connecting_line = Line(start=np.array([0, -0.15, 0]), end=np.array([0, 0.15, 0]), stroke_width=3, color=WHITE)
        
        battery = VGroup(line1, line2, line3, line4, connecting_line)
        battery.move_to(np.array([-6, -0.5, 0]))  # Moved further left and down
        
        # Create three resistors - scaled up
        resistor1 = Rectangle(width=0.4, height=1.2, stroke_color=WHITE, stroke_width=4, fill_opacity=0)
        resistor1.move_to(np.array([-2.5, -0.5, 0]))
        
        resistor2 = Rectangle(width=0.4, height=1.2, stroke_color=WHITE, stroke_width=4, fill_opacity=0)
        resistor2.move_to(np.array([0, -0.5, 0]))
        
        resistor3 = Rectangle(width=0.4, height=1.2, stroke_color=WHITE, stroke_width=4, fill_opacity=0)
        resistor3.move_to(np.array([2.5, -0.5, 0]))
        
        # Create circuit wires - scaled up
        wire_from_pos_up = Line(
            start=np.array([-6, -0.15, 0]),
            end=np.array([-6, 1.5, 0]),
            stroke_color=ORANGE, stroke_width=5
        )
        
        wire_from_neg_down = Line(
            start=np.array([-6, -0.85, 0]),
            end=np.array([-6, -2.5, 0]),
            stroke_color=ORANGE, stroke_width=5
        )
        
        wire_top_horizontal = Line(
            start=np.array([-6, 1.5, 0]),
            end=np.array([2.5, 1.5, 0]),
            stroke_color=ORANGE, stroke_width=5
        )
        
        wire_bottom_horizontal = Line(
            start=np.array([-6, -2.5, 0]),
            end=np.array([2.5, -2.5, 0]),
            stroke_color=ORANGE, stroke_width=5
        )
        
        # Vertical connecting wires for each resistor - scaled up
        wire_to_r1 = Line(
            start=np.array([-2.5, 1.5, 0]),
            end=np.array([-2.5, 0.1, 0]),
            stroke_color=ORANGE, stroke_width=5
        )
        wire_from_r1 = Line(
            start=np.array([-2.5, -1.1, 0]),
            end=np.array([-2.5, -2.5, 0]),
            stroke_color=ORANGE, stroke_width=5
        )
        
        wire_to_r2 = Line(
            start=np.array([0, 1.5, 0]),
            end=np.array([0, 0.1, 0]),
            stroke_color=ORANGE, stroke_width=5
        )
        wire_from_r2 = Line(
            start=np.array([0, -1.1, 0]),
            end=np.array([0, -2.5, 0]),
            stroke_color=ORANGE, stroke_width=5
        )
        
        wire_to_r3 = Line(
            start=np.array([2.5, 1.5, 0]),
            end=np.array([2.5, 0.1, 0]),
            stroke_color=ORANGE, stroke_width=5
        )
        wire_from_r3 = Line(
            start=np.array([2.5, -1.1, 0]),
            end=np.array([2.5, -2.5, 0]),
            stroke_color=ORANGE, stroke_width=5
        )
        
        circuit_wires = VGroup(
            wire_from_pos_up, wire_from_neg_down, wire_top_horizontal, wire_bottom_horizontal,
            wire_to_r1, wire_from_r1, wire_to_r2, wire_from_r2, wire_to_r3, wire_from_r3
        )
        
        # Battery + and - signs
        circuit_plus = TexText("+", font_size=16).set_color(RED)
        circuit_plus.next_to(line4, UP, buff=0.1).shift(0.12*RIGHT)
        
        circuit_minus = TexText(r"$-$", font_size=16).set_color(BLUE)
        circuit_minus.next_to(line1, DOWN, buff=0.1).shift(0.12*RIGHT)
        
        # === PART 10: COMPONENT LABELS ===
        
        # Battery voltage label
        v_label = Tex(r"V_{\text{battery}} = 3\text{ V}", font_size=24, color=TEAL).set_color(TEAL)
        v_label.next_to(battery, RIGHT, buff=0.3)
        
        # Resistor labels
        r1_label = Tex("R_1 = 5\\Omega", font_size=24, color=PURPLE).set_color(PURPLE)
        r1_label.next_to(resistor1, RIGHT, buff=0.1)
        
        r2_label = Tex("R_2 = 3\\Omega", font_size=24, color=PURPLE).set_color(PURPLE)
        r2_label.next_to(resistor2, RIGHT, buff=0.1)
        
        r3_label = Tex("R_3 = 1\\Omega", font_size=24, color=PURPLE).set_color(PURPLE)
        r3_label.next_to(resistor3, RIGHT, buff=0.1)
        
        # Fade in the circuit
        self.play(
            DrawBorderThenFill(battery),
            DrawBorderThenFill(resistor1),
            DrawBorderThenFill(resistor2),
            DrawBorderThenFill(resistor3),
            DrawBorderThenFill(circuit_wires),
            DrawBorderThenFill(circuit_plus),
            DrawBorderThenFill(circuit_minus),
            FadeInByLetter(v_label),
            FadeInByLetter(r1_label),
            FadeInByLetter(r2_label),
            FadeInByLetter(r3_label)
        )  # ⏱️ t = 0:49.50
        self.wait(1)  # ⏱️ t = 0:50.50
        
        # === PART 11: JUNCTION POINTS ===
        
        # Four junction points - scaled up
        junction1 = Dot(point=np.array([-2.5, 1.5, 0]), radius=0.1, color=WHITE)
        junction2 = Dot(point=np.array([0, 1.5, 0]), radius=0.1, color=WHITE)
        # junction3 = Dot(point=np.array([2.5, 1.5, 0]), radius=0.1, color=WHITE)
        junction4 = Dot(point=np.array([-2.5, -2.5, 0]), radius=0.1, color=WHITE)
        junction5 = Dot(point=np.array([0, -2.5, 0]), radius=0.1, color=WHITE)
        # junction6 = Dot(point=np.array([2.5, -2.5, 0]), radius=0.1, color=WHITE)
        
        junctions = [junction1, junction2, junction4, junction5]
        
        self.play(
            *[FadeIn(junction) for junction in junctions]
        )  # ⏱️ t = 0:51.50
        self.wait(0.5)  # ⏱️ t = 0:52.50
        
        # === PART 12: CURRENT ARROWS AND LABELS ===
        
        # I1 - wire out of battery (vertical arrow, on wire) - scaled up
        i1_circuit_arrow = Arrow(
            start=np.array([-6, 0.1, 0]),
            end=np.array([-6, 0.9, 0]),
            color=RED_A, stroke_width=4,
            max_tip_length_to_length_ratio=0.25
        ).set_color(RED_A)
        i1_circuit_label = Tex("I_1", font_size=28, color=RED_A).set_color(RED_A)
        i1_circuit_label.next_to(i1_circuit_arrow, LEFT, buff=0.15)
        
        # I2 - to the right of first junction (larger arrow, on wire) - scaled up
        i2_circuit_arrow = Arrow(
            start=np.array([-1.9, 1.5, 0]),
            end=np.array([-1, 1.5, 0]),
            color=RED_A, stroke_width=4,
            max_tip_length_to_length_ratio=0.25
        ).set_color(RED_A)
        i2_circuit_label = Tex("I_2", font_size=28, color=RED_A).set_color(RED_A)
        i2_circuit_label.next_to(i2_circuit_arrow, UP, buff=0.15)
        
        # I3 - on wire above first resistor (pointing downward) - scaled up
        i3_circuit_arrow = Arrow(
            start=np.array([-2.5, 0.9, 0]),
            end=np.array([-2.5, 0.1, 0]),
            color=RED_A, stroke_width=4,
            max_tip_length_to_length_ratio=0.25
        ).set_color(RED_A)
        i3_circuit_label = Tex("I_3", font_size=28, color=RED_A).set_color(RED_A)
        i3_circuit_label.next_to(i3_circuit_arrow, RIGHT, buff=0.15)
        
        # I4 - to the right of second junction (larger arrow, on wire) - scaled up
        i4_circuit_arrow = Arrow(
            start=np.array([0.6, 1.5, 0]),
            end=np.array([1.5, 1.5, 0]),
            color=RED_A, stroke_width=4,
            max_tip_length_to_length_ratio=0.25
        ).set_color(RED_A)
        i4_circuit_label = Tex("I_4", font_size=28, color=RED_A).set_color(RED_A)
        i4_circuit_label.next_to(i4_circuit_arrow, UP, buff=0.15)
        
        # I5 - on wire above second resistor (pointing downward) - scaled up
        i5_circuit_arrow = Arrow(
            start=np.array([0, 0.9, 0]),
            end=np.array([0, 0.1, 0]),
            color=RED_A, stroke_width=4,
            max_tip_length_to_length_ratio=0.25
        ).set_color(RED_A)
        i5_circuit_label = Tex("I_5", font_size=28, color=RED_A).set_color(RED_A)
        i5_circuit_label.next_to(i5_circuit_arrow, RIGHT, buff=0.15)
        
        # I6 - moved to where I7 was (scaled up)
        i6_circuit_arrow = Arrow(
            start=np.array([-0.6, -2.5, 0]),
            end=np.array([-1.5, -2.5, 0]),
            color=RED_A, stroke_width=4,
            max_tip_length_to_length_ratio=0.25
        ).set_color(RED_A)
        i6_circuit_label = Tex("I_6", font_size=28, color=RED_A).set_color(RED_A)
        i6_circuit_label.next_to(i6_circuit_arrow, DOWN, buff=0.15)
        
        # I7 - moved much further left (scaled up)
        i7_circuit_arrow = Arrow(
            start=np.array([-3.4, -2.5, 0]),
            end=np.array([-4.3, -2.5, 0]),
            color=RED_A, stroke_width=4,
            max_tip_length_to_length_ratio=0.25
        ).set_color(RED_A)
        i7_circuit_label = Tex("I_7", font_size=28, color=RED_A).set_color(RED_A)
        i7_circuit_label.next_to(i7_circuit_arrow, DOWN, buff=0.15)
        
        current_arrows = [i1_circuit_arrow, i2_circuit_arrow, i3_circuit_arrow, 
                         i4_circuit_arrow, i5_circuit_arrow, i6_circuit_arrow, i7_circuit_arrow]
        current_labels = [i1_circuit_label, i2_circuit_label, i3_circuit_label,
                         i4_circuit_label, i5_circuit_label, i6_circuit_label, i7_circuit_label]
        

        self.wait(1)  # ⏱️ t = 0:53.00
        
        # === PART 13: KCL EQUATIONS ON RIGHT SIDE ===
        
        # KCL heading
        kcl_heading = TexText(r"\underline{KCL:}", font_size=32, color=WHITE)
        kcl_heading.move_to(np.array([5.5, 2.5, 0]))
        kcl_heading.set_z_index(30)
        
        self.play(FadeInByLetter(kcl_heading))  # ⏱️ t = 0:54.00
        self.wait(3.5)  # ⏱️ t = 0:55.00
        
        # First equation: I1 = I2 + I3
        eq1 = Tex("I_1 = I_2 + I_3", font_size=28, color=WHITE)
        eq1[0:2].set_color(RED_A)  # I_1
        eq1[3:5].set_color(RED_A)  # I_2
        eq1[6:8].set_color(RED_A) # I_3
        eq1.next_to(kcl_heading, DOWN, buff=0.3)
        eq1.set_z_index(30)
        
        # Highlight junction1 (where I1 splits into I2 and I3)
        junction1_highlight = Circle(radius=0.25, color=YELLOW, stroke_width=4).set_color(YELLOW)
        junction1_highlight.move_to(junction1.get_center())
        junction1_highlight.set_z_index(35)
        

        self.wait(4.5)  # ⏱️ t = 0:58.50

        self.play(
            *[ShowCreation(arrow) for arrow in current_arrows],
            *[FadeIn(label) for label in current_labels]
        )  # ⏱️ t = 1:03.00
        self.wait(6)  # ⏱️ t = 1:04.00
        # Fade out the highlight
        self.wait(5)  # ⏱️ t = 1:10.00
        self.play(
            ShowCreation(junction1_highlight),
            FadeInByLetter(eq1)
        )  # ⏱️ t = 1:15.00
        self.wait(1.5)  # ⏱️ t = 1:16.00
        self.play(FadeOut(junction1_highlight),run_time=0.5)  # ⏱️ t = 1:17.50

        
        # Second equation: I2 = I4 + I5
        eq2 = Tex("I_2 = I_4 + I_5", font_size=28, color=WHITE)
        eq2[0:2].set_color(RED_A)  # I_2
        eq2[3:5].set_color(RED_A)  # I_4
        eq2[6:8].set_color(RED_A) # I_5
        eq2.next_to(eq1, DOWN, buff=0.3)
        eq2.set_z_index(30)
        
        # Highlight junction2 (where I2 splits into I4 and I5)
        junction2_highlight = Circle(radius=0.25, color=YELLOW, stroke_width=4).set_color(YELLOW)
        junction2_highlight.move_to(junction2.get_center())
        junction2_highlight.set_z_index(35)
        
        self.play(
            ShowCreation(junction2_highlight),
            FadeInByLetter(eq2)
        )  # ⏱️ t = 1:18.00
        self.wait(1.5)  # ⏱️ t = 1:19.00
        
        # Fade out the highlight
        self.play(FadeOut(junction2_highlight),run_time=0.5)  # ⏱️ t = 1:20.50
        
        # Third equation: I6 = I4 + I5
        eq3 = Tex("I_6 = I_4 + I_5", font_size=28, color=WHITE)
        eq3[0:2].set_color(RED_A)  # I_6
        eq3[3:5].set_color(RED_A)  # I_4
        eq3[6:8].set_color(RED_A) # I_5
        eq3.next_to(eq2, DOWN, buff=0.3)
        eq3.set_z_index(30)
        
        # Highlight junction5 (where I4 and I5 combine into I6)
        junction5_highlight = Circle(radius=0.25, color=YELLOW, stroke_width=4).set_color(YELLOW)
        junction5_highlight.move_to(junction5.get_center())
        junction5_highlight.set_z_index(35)
        
        self.play(
            ShowCreation(junction5_highlight),
            FadeInByLetter(eq3)
        )  # ⏱️ t = 1:21.00
        self.wait(1)  # ⏱️ t = 1:22.00
        
        # Fade out the highlight
        self.play(FadeOut(junction5_highlight),run_time=0.5)  # ⏱️ t = 1:23.00
        
        # Fourth equation: I7 = I3 + I6
        eq4 = Tex("I_7 = I_3 + I_6", font_size=28, color=WHITE)
        eq4[0:2].set_color(RED_A)  # I_7
        eq4[3:5].set_color(RED_A)  # I_3
        eq4[6:8].set_color(RED_A) # I_6
        eq4.next_to(eq3, DOWN, buff=0.3)
        eq4.set_z_index(30)
        
        # Highlight junction4 (where I3 and I6 combine into I7)
        junction4_highlight = Circle(radius=0.25, color=YELLOW, stroke_width=4).set_color(YELLOW)
        junction4_highlight.move_to(junction4.get_center())
        junction4_highlight.set_z_index(35)
        
        self.play(
            ShowCreation(junction4_highlight),
            FadeInByLetter(eq4)
        )  # ⏱️ t = 1:23.50
        self.wait(1)  # ⏱️ t = 1:24.50
        
        # Fade out the highlight
        self.play(FadeOut(junction4_highlight))  # ⏱️ t = 1:25.50
        self.wait(6)  # ⏱️ t = 1:26.50
        
        # === PART 14: SIMPLIFY EQUATIONS ===
        
        # Replace I6 = I4 + I5 with I6 = I2
        eq3_simplified = Tex("I_6 = I_2", font_size=28, color=WHITE)
        eq3_simplified[0:2].set_color(RED_A)  # I_6
        eq3_simplified[3:5].set_color(RED_A)  # I_2
        eq3_simplified.move_to(eq3.get_center())
        eq3_simplified.set_z_index(30)
        
        self.play(ReplacementTransform(eq3, eq3_simplified))  # ⏱️ t = 1:32.50
        self.wait(0.5)  # ⏱️ t = 1:33.50
        
        # Replace I6 label on circuit with I2
        i6_new_label = Tex("I_2", font_size=28, color=RED_A).set_color(RED_A)
        i6_new_label.move_to(i6_circuit_label.get_center())
        
        self.play(ReplacementTransform(i6_circuit_label, i6_new_label))  # ⏱️ t = 1:34.00
        self.wait(2)  # ⏱️ t = 1:35.00
        
        # Replace I7 = I3 + I6 with I7 = I3 + I2
        eq4_step1 = Tex("I_7 = I_3 + I_2", font_size=28, color=WHITE)
        eq4_step1[0:2].set_color(RED_A)  # I_7
        eq4_step1[3:5].set_color(RED_A)  # I_3
        eq4_step1[6:8].set_color(RED_A) # I_2
        eq4_step1.move_to(eq4.get_center())
        eq4_step1.set_z_index(30)
        
        self.play(ReplacementTransform(eq4, eq4_step1))  # ⏱️ t = 1:37.00
        self.wait(3)  # ⏱️ t = 1:38.00
        
        # Replace I7 = I3 + I2 with I7 = I1 (since I1 = I2 + I3)
        eq4_step2 = Tex("I_7 = I_1", font_size=28, color=WHITE)
        eq4_step2[0:2].set_color(RED_A)  # I_7
        eq4_step2[3:5].set_color(RED_A)  # I_1
        eq4_step2.move_to(eq4_step1.get_center())
        eq4_step2.set_z_index(30)
        
        self.play(ReplacementTransform(eq4_step1, eq4_step2))  # ⏱️ t = 1:41.00
        self.wait(1)  # ⏱️ t = 1:42.00
        
        # Replace I7 label on circuit with I1
        i7_new_label = Tex("I_1", font_size=28, color=RED_A).set_color(RED_A)
        i7_new_label.move_to(i7_circuit_label.get_center())
        
        self.play(ReplacementTransform(i7_circuit_label, i7_new_label))  # ⏱️ t = 1:43.00
        self.wait(0.5)  # ⏱️ t = 1:44.00
        
        # Fade out the redundant equations
        self.play(
            FadeOutByLetter(eq3_simplified),
            FadeOutByLetter(eq4_step2)
        )  # ⏱️ t = 1:44.50
        self.wait(2.5)  # ⏱️ t = 1:45.50
        
        # === PART 15: RECTANGLE AROUND REMAINING EQUATIONS ===
        
        equations_group = VGroup(eq1, eq2)
        equations_rect = SurroundingRectangle(
            equations_group,
            color=YELLOW,
            stroke_width=3,
            buff=0.2
        )
        equations_rect.set_z_index(25)
        
        self.play(ShowCreation(equations_rect))  # ⏱️ t = 1:48.00
        self.wait(13)  # ⏱️ t = 1:49.00
        
        # === PART 16: EXTRA WIRE AND RESISTOR ===
        
        # Draw connecting wire between first and second parallel paths (below resistors) - scaled up
        extra_wire_horizontal = Line(
            start=np.array([-2.5, -1.5, 0]),
            end=np.array([0, -1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=5
        )
        extra_wire_horizontal.set_z_index(5)
        
        self.play(ShowCreation(extra_wire_horizontal))  # ⏱️ t = 2:02.00
        
        # Transform wire into two segments with gap for resistor - scaled up
        extra_wire_left = Line(
            start=np.array([-2.5, -1.5, 0]),
            end=np.array([-1.5, -1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=5
        )
        extra_wire_left.set_z_index(5)
        
        extra_wire_right = Line(
            start=np.array([-1.0, -1.5, 0]),
            end=np.array([0, -1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=5
        )
        extra_wire_right.set_z_index(5)
        
        # Create horizontal resistor symbol - scaled up
        horizontal_resistor = Rectangle(
            width=0.5, height=0.3, 
            stroke_color=WHITE, 
            stroke_width=4, 
            fill_opacity=0
        )
        horizontal_resistor.move_to(np.array([-1.25, -1.5, 0]))
        horizontal_resistor.set_z_index(10)
        
        self.play(
            ReplacementTransform(extra_wire_horizontal, VGroup(extra_wire_left, extra_wire_right)),
            DrawBorderThenFill(horizontal_resistor)
        )  # ⏱️ t = 2:03.00
        self.wait(0.5)  # ⏱️ t = 2:04.00
        
        # Current question
        current_question = Tex(r"I = \text{ ?}", font_size=24, color=RED_A)
        current_question[0].set_color(RED_A)
        current_question.next_to(horizontal_resistor, DOWN, buff=0.3)
        current_question.set_z_index(30)
        
        self.play(FadeInByLetter(current_question))  # ⏱️ t = 2:04.50
        self.wait(3)  # ⏱️ t = 2:05.50
        
        # === PART 17: FADE OUT EXTRA ELEMENTS ===
        
        extra_elements = [extra_wire_left, extra_wire_right, horizontal_resistor, current_question]
        
        self.play(*[FadeOut(element) for element in extra_elements])  # ⏱️ t = 2:08.50
        
        # === PART 18: FINAL ADVICE TEXT ===
        
        advice_text = TexText(
            r"If in doubt of direction, \\ just guess, if you're \\ wrong  you'll just get \\ a negative current", 
            font_size=24, 
            color=WHITE
        )
        advice_text[80:85].set_color(RED_A)
        advice_text.next_to(equations_rect, DOWN, buff=0.5)
        advice_text.set_z_index(30)
        
        self.play(FadeInByLetter(advice_text))  # ⏱️ t = 2:09.50
        self.wait(17)  # ⏱️ t = 2:10.50
        
        # === SCENE ENDS WITH EVERYTHING VISIBLE ===
        # All circuit elements, current arrows, labels, equations in rectangle,
        # and advice text remain on screen for continuation in next scene
        # Gustav caption and main title also remain visible

        # === PART 19: FADE OUT ADVICE TEXT ===

        self.play(FadeOutByLetter(advice_text))  # ⏱️ t = 2:27.50
        self.wait(0.5)  # ⏱️ t = 2:28.50

        # === PART 20: TRANSFORM TITLE TO KVL ===

        kvl_title = TexText("Kirchhoff's voltage law (KVL):", font_size=48, color=WHITE)
        kvl_title.set_color_by_gradient(YELLOW, GOLD)
        kvl_title.to_edge(UP, buff=0.5)
        kvl_title.set_z_index(30)

        self.play(ReplacementTransform(main_title, kvl_title))  # ⏱️ t = 2:29.00
        self.wait(2)  # ⏱️ t = 2:30.00

        # === PART 21: TRANSFORM EXPLANATION TEXT ===

        kvl_explanation = TexText("Sum of voltage gains and drops = 0 within a closed loop", 
                                font_size=28, color=WHITE)
        kvl_explanation[5:17].set_color(TEAL)
        kvl_explanation[20:25].set_color(TEAL)
        kvl_explanation.next_to(gustav_caption, DOWN, buff=0.2)
        kvl_explanation.set_z_index(30)

        self.play(ReplacementTransform(kcl_explanation, kvl_explanation))  # ⏱️ t = 2:32.00
        self.wait(13)  # ⏱️ t = 2:33.00

        # === PART 22: VOLTAGE SUM EQUATION BELOW CIRCUIT ===

        voltage_sum = Tex(r"\sum_i V_i = 0", font_size=36, color=WHITE)
        voltage_sum[2:4].set_color(TEAL)
        voltage_sum.move_to(np.array([0, -3.3, 0]))
        voltage_sum.set_z_index(30)

        self.play(FadeInByLetter(voltage_sum))  # ⏱️ t = 2:46.00
        self.wait(20)  # ⏱️ t = 2:47.00

        # === PART 23: KVL HEADING ON RIGHT SIDE ===

        kvl_heading = TexText(r"\underline{KVL:}", font_size=32, color=WHITE)
        kvl_heading.move_to(np.array([5.5, -0.5, 0]))
        kvl_heading.set_z_index(30)


        # Create path for first loop: battery up -> top wire to junction -> down through R1 -> bottom wire back to battery - scaled up
        loop1_path1 = Line(
            start=np.array([-6, -0.15, 0]),
            end=np.array([-6, 1.5, 0]),
            stroke_color=BLUE_C, stroke_width=8, stroke_opacity=0.7
        )

        loop1_path2 = Line(
            start=np.array([-6, 1.5, 0]),
            end=np.array([-2.5, 1.5, 0]),
            stroke_color=BLUE_C, stroke_width=8, stroke_opacity=0.7
        )

        loop1_path3 = Line(
            start=np.array([-2.5, 1.5, 0]),
            end=np.array([-2.5, 0.1, 0]),
            stroke_color=BLUE_C, stroke_width=8, stroke_opacity=0.7
        )

        loop1_path4 = Line(
            start=np.array([-2.5, -1.1, 0]),
            end=np.array([-2.5, -2.5, 0]),
            stroke_color=BLUE_C, stroke_width=8, stroke_opacity=0.7
        )

        loop1_path5 = Line(
            start=np.array([-2.5, -2.5, 0]),
            end=np.array([-6, -2.5, 0]),
            stroke_color=BLUE_C, stroke_width=8, stroke_opacity=0.7
        )

        loop1_path6 = Line(
            start=np.array([-6, -2.5, 0]),
            end=np.array([-6, -0.85, 0]),
            stroke_color=BLUE_C, stroke_width=8, stroke_opacity=0.7
        )

        loop1_highlight = VGroup(loop1_path1, loop1_path2, loop1_path3, loop1_path4, loop1_path5, loop1_path6)
        loop1_highlight.set_z_index(4)

                # Create path for second loop: battery up -> top wire to second junction -> down through R2 -> bottom wire back - scaled up
        loop2_path1 = Line(
            start=np.array([-6, -0.15, 0]),
            end=np.array([-6, 1.5, 0]),
            stroke_color=BLUE_C, stroke_width=8, stroke_opacity=0.7
        )

        loop2_path2 = Line(
            start=np.array([-6, 1.5, 0]),
            end=np.array([0, 1.5, 0]),
            stroke_color=BLUE_C, stroke_width=8, stroke_opacity=0.7
        )

        loop2_path3 = Line(
            start=np.array([0, 1.5, 0]),
            end=np.array([0, 0.1, 0]),
            stroke_color=BLUE_C, stroke_width=8, stroke_opacity=0.7
        )

        loop2_path4 = Line(
            start=np.array([0, -1.1, 0]),
            end=np.array([0, -2.5, 0]),
            stroke_color=BLUE_C, stroke_width=8, stroke_opacity=0.7
        )

        loop2_path5 = Line(
            start=np.array([0, -2.5, 0]),
            end=np.array([-6, -2.5, 0]),
            stroke_color=BLUE_C, stroke_width=8, stroke_opacity=0.7
        )

        loop2_path6 = Line(
            start=np.array([-6, -2.5, 0]),
            end=np.array([-6, -0.85, 0]),
            stroke_color=BLUE_C, stroke_width=8, stroke_opacity=0.7
        )

        loop2_highlight = VGroup(loop2_path1, loop2_path2, loop2_path3, loop2_path4, loop2_path5, loop2_path6)
        loop2_highlight.set_z_index(4)

                # Create path for third loop: battery up -> top wire to third junction -> down through R3 -> bottom wire back - scaled up
        loop3_path1 = Line(
            start=np.array([-6, -0.15, 0]),
            end=np.array([-6, 1.5, 0]),
            stroke_color=BLUE_C, stroke_width=8, stroke_opacity=0.7
        )

        loop3_path2 = Line(
            start=np.array([-6, 1.5, 0]),
            end=np.array([2.5, 1.5, 0]),
            stroke_color=BLUE_C, stroke_width=8, stroke_opacity=0.7
        )

        loop3_path3 = Line(
            start=np.array([2.5, 1.5, 0]),
            end=np.array([2.5, 0.1, 0]),
            stroke_color=BLUE_C, stroke_width=8, stroke_opacity=0.7
        )

        loop3_path4 = Line(
            start=np.array([2.5, -1.1, 0]),
            end=np.array([2.5, -2.5, 0]),
            stroke_color=BLUE_C, stroke_width=8, stroke_opacity=0.7
        )

        loop3_path5 = Line(
            start=np.array([2.5, -2.5, 0]),
            end=np.array([-6, -2.5, 0]),
            stroke_color=BLUE_C, stroke_width=8, stroke_opacity=0.7
        )

        loop3_path6 = Line(
            start=np.array([-6, -2.5, 0]),
            end=np.array([-6, -0.85, 0]),
            stroke_color=BLUE_C, stroke_width=8, stroke_opacity=0.7
        )

        loop3_highlight = VGroup(loop3_path1, loop3_path2, loop3_path3, loop3_path4, loop3_path5, loop3_path6)
        loop3_highlight.set_z_index(4)

        self.play(ShowCreation(loop1_highlight))  # ⏱️ t = 3:07.00
        self.wait(1)  # ⏱️ t = 3:08.00
        self.play(FadeOut(loop1_highlight))  # ⏱️ t = 3:09.00
        self.play(ShowCreation(loop2_highlight))  # ⏱️ t = 3:10.00
        self.wait(1)  # ⏱️ t = 3:11.00
        self.play(FadeOut(loop2_highlight))  # ⏱️ t = 3:12.00
        self.play(ShowCreation(loop3_highlight))  # ⏱️ t = 3:13.00
        self.wait(1)  # ⏱️ t = 3:14.00
        self.play(FadeOut(loop3_highlight))  # ⏱️ t = 3:15.00


        self.play(FadeInByLetter(kvl_heading))  # ⏱️ t = 3:16.00
        self.wait(0.5)  # ⏱️ t = 3:17.00

        # === PART 24: HIGHLIGHT FIRST LOOP (BATTERY -> R1) ===


        self.play(ShowCreation(loop1_highlight))  # ⏱️ t = 3:17.50
        self.wait(18.5)  # ⏱️ t = 3:18.50

        # === PART 25: FIRST LOOP EQUATION ===

        loop1_equation = Tex(r"V_{\text{battery}} = I_3 R_1", font_size=36, color=WHITE)
        loop1_equation[0:8].set_color(TEAL)
        loop1_equation[9:11].set_color(RED_A)
        loop1_equation[11:13].set_color(PURPLE)
        loop1_equation.move_to(voltage_sum.get_center())
        loop1_equation.set_z_index(30)

        self.play(ReplacementTransform(voltage_sum, loop1_equation))  # ⏱️ t = 3:37.00
        self.wait(2)  # ⏱️ t = 3:38.00

        # Move equation to below KVL heading with correct font size
        loop1_equation_final = Tex(r"V_{\text{battery}} = I_3 R_1", font_size=28, color=WHITE)
        loop1_equation_final[0:8].set_color(TEAL)
        loop1_equation_final[9:11].set_color(RED_A)
        loop1_equation_final[11:13].set_color(PURPLE)
        loop1_equation_final.next_to(kvl_heading, DOWN, buff=0.3)
        loop1_equation_final.set_z_index(30)

        self.play(ReplacementTransform(loop1_equation, loop1_equation_final))  # ⏱️ t = 3:40.00

        # === PART 26: HIGHLIGHT SECOND LOOP (BATTERY -> R2) ===

        # Fade out first loop highlight
        self.play(FadeOut(loop1_highlight),run_time=0.5)  # ⏱️ t = 3:41.00
        self.wait(0.5)  # ⏱️ t = 3:41.50



        self.play(ShowCreation(loop2_highlight))  # ⏱️ t = 3:42.00
        self.wait(1)  # ⏱️ t = 3:43.00

        # Second loop equation below circuit
        loop2_equation = Tex(r"V_{\text{battery}} = I_5 R_2", font_size=36, color=WHITE)
        loop2_equation[0:8].set_color(TEAL)
        loop2_equation[9:11].set_color(RED_A)
        loop2_equation[11:13].set_color(PURPLE)

        loop2_equation.move_to(voltage_sum.get_center())
        loop2_equation.set_z_index(30)

        self.play(FadeInByLetter(loop2_equation))  # ⏱️ t = 3:44.00

        # Move to below first equation with correct font size
        loop2_equation_final = Tex(r"V_{\text{battery}} = I_5 R_2", font_size=28, color=WHITE)
        loop2_equation_final[0:8].set_color(TEAL)
        loop2_equation_final[9:11].set_color(RED_A)
        loop2_equation_final[11:13].set_color(PURPLE)
        loop2_equation_final.next_to(loop1_equation_final, DOWN, buff=0.3)
        loop2_equation_final.set_z_index(30)

        self.play(ReplacementTransform(loop2_equation, loop2_equation_final))  # ⏱️ t = 3:45.00

        # === PART 27: HIGHLIGHT THIRD LOOP (BATTERY -> R3) ===

        # Fade out second loop highlight
        self.play(FadeOut(loop2_highlight),run_time=0.5)  # ⏱️ t = 3:46.00



        self.play(ShowCreation(loop3_highlight))  # ⏱️ t = 3:46.50

        # Third loop equation below circuit - note the correction to I_4 and R_3
        loop3_equation = Tex(r"V_{\text{battery}} = I_4 R_3", font_size=36, color=WHITE)
        loop3_equation[0:8].set_color(TEAL)
        loop3_equation[9:11].set_color(RED_A)
        loop3_equation[11:13].set_color(PURPLE)
        loop3_equation.move_to(voltage_sum.get_center())
        loop3_equation.set_z_index(30)

        self.play(FadeInByLetter(loop3_equation))  # ⏱️ t = 3:47.50

        # Move to below second equation with correct font size
        loop3_equation_final = Tex(r"V_{\text{battery}} = I_4 R_3", font_size=28, color=WHITE)
        loop3_equation_final[0:8].set_color(TEAL)
        loop3_equation_final[9:11].set_color(RED_A)
        loop3_equation_final[11:13].set_color(PURPLE)
        loop3_equation_final.next_to(loop2_equation_final, DOWN, buff=0.3)
        loop3_equation_final.set_z_index(30)

        self.play(ReplacementTransform(loop3_equation, loop3_equation_final))  # ⏱️ t = 3:48.50

        # Fade out third loop highlight

        # === PART 28: RECTANGLE AROUND KVL EQUATIONS ===

        kvl_equations_group = VGroup(loop1_equation_final, loop2_equation_final, loop3_equation_final)
        kvl_equations_rect = SurroundingRectangle(
            kvl_equations_group,
            color=YELLOW,
            stroke_width=3,
            buff=0.2
        )
        kvl_equations_rect.set_z_index(25)

        self.play(FadeOut(loop3_highlight),ShowCreation(kvl_equations_rect),run_time=0.5)  # ⏱️ t = 3:49.50
        self.wait(1)  # ⏱️ t = 3:50.00

        # === PART 29: UNDRAW BORDER THEN FADE FILL EVERYTHING ===

        # Get all objects that need to be removed
        all_objects = [
            kvl_title, gustav_caption, kvl_explanation,
            battery, resistor1, resistor2, resistor3,
            circuit_wires, circuit_plus, circuit_minus,
            v_label, r1_label, r2_label, r3_label,
            *junctions, *current_arrows, 
            i1_circuit_label, i2_circuit_label, i3_circuit_label,
            i4_circuit_label, i5_circuit_label, i6_new_label, i7_new_label,
            kcl_heading, eq1, eq2, equations_rect,
            kvl_heading, kvl_equations_group
        ]

        # First undraw all the borders/outlines
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.play(
            UnDrawBorderThenFadeFill(equations_rect),
            UnDrawBorderThenFadeFill(kvl_equations_rect),
            *[UnDrawBorderThenFadeFill(arrow) for arrow in current_arrows],
            *[UnDrawBorderThenFadeFill(obj) for obj in all_objects if obj is not None], run_time=1
        )  # ⏱️ t = 3:51.00
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.wait(1)  # ⏱️ t = 3:52.00




class Kirchhoff4(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_8_Kirchhoff/audio/Lecture_8_Kirchhoff_4.mp3')        
        
        # === PART 1: MAIN TITLE ===
        main_title = TexText("Solving the equations", font_size=48, color=WHITE)
        main_title.set_color_by_gradient(YELLOW, GOLD)
        main_title.to_edge(UP, buff=0.5)
        
        self.play(FadeInByLetter(main_title))  # ⏱️ t = 0:00.00
        self.wait(4.5)  # ⏱️ t = 0:01.00
        
        # === PART 2: KCL HEADING AND EQUATIONS ===
        kcl_heading = TexText(r"\underline{KCL:}", font_size=32, color=WHITE)
        kcl_heading.move_to(np.array([-4, 1, 0]))
        
        self.play(FadeInByLetter(kcl_heading))  # ⏱️ t = 0:05.50
        self.wait(0.5)  # ⏱️ t = 0:06.50
        
        # KCL equations
        kcl_eq1 = Tex("I_1 = I_2 + I_3", font_size=28, color=WHITE)
        kcl_eq1[0:2].set_color(RED_A)  # I_1
        kcl_eq1[3:5].set_color(RED_A)  # I_2
        kcl_eq1[6:8].set_color(RED_A) # I_3
        kcl_eq1.next_to(kcl_heading, DOWN, buff=0.3)
        
        kcl_eq2 = Tex("I_2 = I_4 + I_5", font_size=28, color=WHITE)
        kcl_eq2[0:2].set_color(RED_A)  # I_1
        kcl_eq2[3:5].set_color(RED_A)  # I_2
        kcl_eq2[6:8].set_color(RED_A) # I_3
        kcl_eq2.next_to(kcl_eq1, DOWN, buff=0.2)
        
        self.play(FadeInByLetter(kcl_eq1))  # ⏱️ t = 0:07.00
        self.wait(1.5)  # ⏱️ t = 0:08.00
        self.play(FadeInByLetter(kcl_eq2))  # ⏱️ t = 0:09.50
        self.wait(2)  # ⏱️ t = 0:10.50
        
        # === PART 3: KVL HEADING AND EQUATIONS ===
        kvl_heading = TexText(r"\underline{KVL:}", font_size=32, color=WHITE)
        kvl_heading.next_to(kcl_eq2, DOWN, buff=0.8)
        
        self.play(FadeInByLetter(kvl_heading))  # ⏱️ t = 0:12.50
        self.wait(0.5)  # ⏱️ t = 0:13.50
        
        # KVL equations
        kvl_eq1 = Tex(r"V_{\text{battery}} = I_3 R_1", font_size=28, color=WHITE)
        kvl_eq1[0:8].set_color(TEAL)  # V_battery
        kvl_eq1[9:11].set_color(RED_A)  # I_3
        kvl_eq1[11:13].set_color(PURPLE)  # R_1
        kvl_eq1.next_to(kvl_heading, DOWN, buff=0.3)
        
        kvl_eq2 = Tex(r"V_{\text{battery}} = I_5 R_2", font_size=28, color=WHITE)
        kvl_eq2[0:8].set_color(TEAL)  # V_battery
        kvl_eq2[9:11].set_color(RED_A)  # I_3
        kvl_eq2[11:13].set_color(PURPLE)  # R_1
        kvl_eq2.next_to(kvl_eq1, DOWN, buff=0.2)
        
        kvl_eq3 = Tex(r"V_{\text{battery}} = I_4 R_3", font_size=28, color=WHITE)
        kvl_eq3[0:8].set_color(TEAL)  # V_battery
        kvl_eq3[9:11].set_color(RED_A)  # I_3
        kvl_eq3[11:13].set_color(PURPLE)  # R_1
        kvl_eq3.next_to(kvl_eq2, DOWN, buff=0.2)
        
        self.play(FadeInByLetter(kvl_eq1))  # ⏱️ t = 0:14.00
        self.wait(1.5)  # ⏱️ t = 0:15.00
        self.play(FadeInByLetter(kvl_eq2))  # ⏱️ t = 0:16.50
        self.wait(2)  # ⏱️ t = 0:17.50
        self.play(FadeInByLetter(kvl_eq3))  # ⏱️ t = 0:19.50
        self.wait(2.5)  # ⏱️ t = 0:20.50
        
        # === PART 4: COMPONENT VALUES BELOW TITLE ===
        values_text = Tex(r"V = 3\text{ V}, \quad R_1 = 5 \text{ }\Omega, \quad R_2 = 3 \text{ }\Omega, \quad R_3 = 1\text{ }\Omega", font_size=28, color=WHITE)
        values_text[0:4].set_color(TEAL)  # V
        values_text[5:10].set_color(PURPLE)  # R_1
        values_text[11:16].set_color(PURPLE)  # R_2
        values_text[17:22].set_color(PURPLE)  # R_3
        values_text.next_to(main_title, DOWN, buff=0.5)
        
        self.play(FadeInByLetter(values_text))  # ⏱️ t = 0:23.00
        self.wait(9.5)  # ⏱️ t = 0:24.00
        
        # === PART 5: SOLVE FIRST KVL EQUATION (I_3) ===
        
        # Move first KVL equation to center
        kvl_eq1_center = kvl_eq1.copy()
        kvl_eq1_center.move_to(np.array([0, 0, 0]))
        
        self.play(ReplacementTransform(kvl_eq1, kvl_eq1_center))  # ⏱️ t = 0:33.50
        self.wait(9.5)  # ⏱️ t = 0:34.50
        
        # Rearrange to solve for I_3
        i3_rearranged = Tex(r"I_3 = \frac{V_{\text{battery}}}{R_1}", font_size=32, color=WHITE)
        i3_rearranged[0:2].set_color(RED_A)  # I_3
        i3_rearranged[3:11].set_color(TEAL)  # V_battery
        i3_rearranged[12:14].set_color(PURPLE)  # R_1
        i3_rearranged.move_to(np.array([0, 0, 0]))
        
        self.play(ReplacementTransform(kvl_eq1_center, i3_rearranged))  # ⏱️ t = 0:44.00
        
        # Substitute values
        i3_values = Tex(r"I_3 = \frac{V_{\text{battery}}}{R_1} = \frac{3}{5}", font_size=32, color=WHITE)
        i3_values[0:2].set_color(RED_A)  # I_3
        i3_values[3:11].set_color(TEAL)  # V_battery
        i3_values[12:14].set_color(PURPLE)  # R_1
        i3_values[15].set_color(TEAL)  # V_battery
        i3_values[17].set_color(PURPLE)  # R_1
        i3_values.move_to(np.array([0, 0, 0]))
        
        self.play(ReplacementTransform(i3_rearranged, i3_values))  # ⏱️ t = 0:45.00
        
        # Calculate result
        i3_calculated = Tex(r"I_3 = \frac{V_\text{battery}}{R_1} = \frac{3}{5} = 0.6 \text{ A}", font_size=32, color=WHITE)
        i3_calculated[0:2].set_color(RED_A)  # I_3
        i3_calculated[3:11].set_color(TEAL)  # V_battery
        i3_calculated[12:14].set_color(PURPLE)  # R_1
        i3_calculated[15].set_color(TEAL)  # V_battery
        i3_calculated[17].set_color(PURPLE)  # R_1
        i3_calculated[19:23].set_color(RED_A)
        i3_calculated.move_to(np.array([0, 0, 0]))
        
        self.play(ReplacementTransform(i3_values, i3_calculated))  # ⏱️ t = 0:46.00
        
        # Simplify to final result
        i3_final = Tex(r"I_3 = 0.6 \text{ A}", font_size=28, color=WHITE).set_color(RED_A)
        i3_final.move_to(np.array([0, 0, 0]))
        
        self.play(ReplacementTransform(i3_calculated, i3_final))  # ⏱️ t = 0:47.00
        self.wait(0.5)  # ⏱️ t = 0:48.00
        
        # Move to right side
        i3_final_rhs = i3_final.copy()
        i3_final_rhs.move_to(np.array([5, 1.5, 0]))
        
        self.play(ReplacementTransform(i3_final, i3_final_rhs))  # ⏱️ t = 0:48.50
        
        # === PART 6: SOLVE SECOND KVL EQUATION (I_5) ===
        
        # Move second KVL equation to center
        kvl_eq2_center = kvl_eq2.copy()
        kvl_eq2_center.move_to(np.array([0, 0, 0]))
        
        self.play(ReplacementTransform(kvl_eq2, kvl_eq2_center),run_time=0.5)  # ⏱️ t = 0:49.50
        
        # Rearrange to solve for I_5
        i5_rearranged = Tex(r"I_5 = \frac{V_{\text{battery}}}{R_2}", font_size=32, color=WHITE)
        i5_rearranged[0:2].set_color(RED_A)  # I_3
        i5_rearranged[3:11].set_color(TEAL)  # V_battery
        i5_rearranged[12:14].set_color(PURPLE)  # R_1
        i5_rearranged.move_to(np.array([0, 0, 0]))
        
        self.play(ReplacementTransform(kvl_eq2_center, i5_rearranged),run_time=0.5)  # ⏱️ t = 0:50.00
        
        # Substitute values
        i5_values = Tex(r"I_5 = \frac{V_{\text{battery}}}{R_2} = \frac{3}{3}", font_size=32, color=WHITE)
        i5_values[0:2].set_color(RED_A)  # I_3
        i5_values[3:11].set_color(TEAL)  # V_battery
        i5_values[12:14].set_color(PURPLE)  # R_1
        i5_values[15].set_color(TEAL)  # V_battery
        i5_values[17].set_color(PURPLE)  # R_1
        i5_values.move_to(np.array([0, 0, 0]))
        
        self.play(ReplacementTransform(i5_rearranged, i5_values),run_time=0.5)  # ⏱️ t = 0:50.50
        
        # Calculate result
        i5_calculated = Tex(r"I_5 = \frac{V_{\text{battery}}}{R_2} = \frac{3}{3} = 1 \text{ A}", font_size=32, color=WHITE)
        i5_calculated[0:2].set_color(RED_A)  # I_3
        i5_calculated[3:11].set_color(TEAL)  # V_battery
        i5_calculated[12:14].set_color(PURPLE)  # R_1
        i5_calculated[15].set_color(TEAL)  # V_battery
        i5_calculated[17].set_color(PURPLE)  # R_1
        i5_calculated[19:21].set_color(RED_A)
        i5_calculated.move_to(np.array([0, 0, 0]))
        
        self.play(ReplacementTransform(i5_values, i5_calculated),run_time=0.5)  # ⏱️ t = 0:51.00
        
        # Simplify to final result
        i5_final = Tex(r"I_5 = 1 \text{ A}", font_size=28, color=WHITE).set_color(RED_A)
        i5_final.move_to(np.array([0, 0, 0]))
        
        self.play(ReplacementTransform(i5_calculated, i5_final),run_time=0.5)  # ⏱️ t = 0:51.50
        
        # Move to right side below I_3
        i5_final_rhs = i5_final.copy()
        i5_final_rhs.move_to(np.array([5, 1, 0]))
        
        self.play(ReplacementTransform(i5_final, i5_final_rhs),run_time=0.5)  # ⏱️ t = 0:52.00
        
        # === PART 7: SOLVE THIRD KVL EQUATION (I_4) ===
        
        # Move third KVL equation to center
        kvl_eq3_center = kvl_eq3.copy()
        kvl_eq3_center.move_to(np.array([0, 0, 0]))
        
        self.play(ReplacementTransform(kvl_eq3, kvl_eq3_center),run_time=0.5)  # ⏱️ t = 0:52.50
        
        # Rearrange to solve for I_4
        i4_rearranged = Tex(r"I_4 = \frac{V_{\text{battery}}}{R_3}", font_size=32, color=WHITE)
        i4_rearranged[0:2].set_color(RED_A)  # I_3
        i4_rearranged[3:11].set_color(TEAL)  # V_battery
        i4_rearranged[12:14].set_color(PURPLE)  # R_1
        i4_rearranged.move_to(np.array([0, 0, 0]))
        
        self.play(ReplacementTransform(kvl_eq3_center, i4_rearranged),run_time=0.5)  # ⏱️ t = 0:53.00
        
        # Substitute values
        i4_values = Tex(r"I_4 = \frac{V_{\text{battery}}}{R_3} = \frac{3}{1}", font_size=32, color=WHITE)
        i4_values[0:2].set_color(RED_A)  # I_3
        i4_values[3:11].set_color(TEAL)  # V_battery
        i4_values[12:14].set_color(PURPLE)  # R_1
        i4_values[15].set_color(TEAL)  # V_battery
        i4_values[17].set_color(PURPLE)  # R_1
        i4_values.move_to(np.array([0, 0, 0]))
        
        self.play(ReplacementTransform(i4_rearranged, i4_values),run_time=0.5)  # ⏱️ t = 0:53.50
        
        # Calculate result
        i4_calculated = Tex(r"I_4 = \frac{V_{\text{battery}}}{R_3} = \frac{3}{1} = 3 \text{ A}", font_size=32, color=WHITE)
        i4_calculated[0:2].set_color(RED_A)  # I_3
        i4_calculated[3:11].set_color(TEAL)  # V_battery
        i4_calculated[12:14].set_color(PURPLE)  # R_1
        i4_calculated[15].set_color(TEAL)  # V_battery
        i4_calculated[17].set_color(PURPLE)  # R_1
        i4_calculated[19:21].set_color(RED_A)
        i4_calculated.move_to(np.array([0, 0, 0]))
        
        self.play(ReplacementTransform(i4_values, i4_calculated),run_time=0.5)  # ⏱️ t = 0:54.00
        
        # Simplify to final result
        i4_final = Tex(r"I_4 = 3 \text{ A}", font_size=28, color=WHITE).set_color(RED_A)
        i4_final.move_to(np.array([0, 0, 0]))
        
        self.play(ReplacementTransform(i4_calculated, i4_final),run_time=0.5)  # ⏱️ t = 0:54.50
        
        # Move to right side below I_5
        i4_final_rhs = i4_final.copy()
        i4_final_rhs.move_to(np.array([5, 0.5, 0]))
        
        self.play(ReplacementTransform(i4_final, i4_final_rhs),run_time=0.5)  # ⏱️ t = 0:55.00
        self.wait(3)  # ⏱️ t = 0:55.50
        
        # === PART 8: SOLVE SECOND KCL EQUATION (I_2) ===
        
        # Move second KCL equation to center
        kcl_eq2_center = kcl_eq2.copy()
        kcl_eq2_center.move_to(np.array([0, 0, 0]))
        
        self.play(ReplacementTransform(kcl_eq2, kcl_eq2_center))  # ⏱️ t = 0:58.50
        self.wait(3)  # ⏱️ t = 0:59.50
        
        # Substitute known values
        i2_substituted = Tex(r"I_2 = 3 \text{ A} + 1 \text{ A}", font_size=32, color=WHITE)
        i2_substituted.set_color(RED_A)  # I_2
        i2_substituted.move_to(np.array([0, 0, 0]))
        
        self.play(ReplacementTransform(kcl_eq2_center, i2_substituted))  # ⏱️ t = 1:02.50
        self.wait(1)  # ⏱️ t = 1:03.50
        
        # Calculate result
        i2_calculated = Tex(r"I_2 = 4 \text{ A}", font_size=32, color=WHITE)
        i2_calculated.set_color(RED_A)  # I_2
        i2_calculated.move_to(np.array([0, 0, 0]))
        
        self.play(ReplacementTransform(i2_substituted, i2_calculated))  # ⏱️ t = 1:04.50
        self.wait(0.5)  # ⏱️ t = 1:05.50
        
        # Move to right side below other equations
        i2_final = Tex(r"I_2 = 4 \text{ A}", font_size=28, color=WHITE)
        i2_final.set_color(RED_A)  # I_2
        i2_final.move_to(np.array([5, 0, 0]))
        
        self.play(ReplacementTransform(i2_calculated, i2_final),run_time=0.5)  # ⏱️ t = 1:06.00
        
        # === PART 9: SOLVE FIRST KCL EQUATION (I_1) ===
        
        # Move first KCL equation to center
        kcl_eq1_center = kcl_eq1.copy()
        kcl_eq1_center.move_to(np.array([0, 0, 0]))
        
        self.play(ReplacementTransform(kcl_eq1, kcl_eq1_center))  # ⏱️ t = 1:06.50
        self.wait(1)  # ⏱️ t = 1:07.50
        
        # Substitute known values
        i1_substituted = Tex(r"I_1 = 4 \text{ A} + 0.6 \text{ A}", font_size=32, color=WHITE)
        i1_substituted.set_color(RED_A)  # I_1
        i1_substituted.move_to(np.array([0, 0, 0]))
        
        self.play(ReplacementTransform(kcl_eq1_center, i1_substituted))  # ⏱️ t = 1:08.50
        self.wait(1)  # ⏱️ t = 1:09.50
        
        # Calculate result
        i1_calculated = Tex(r"I_1 = 4.6 \text{ A}", font_size=32, color=WHITE)
        i1_calculated.set_color(RED_A)  # I_1
        i1_calculated.move_to(np.array([0, 0, 0]))
        
        self.play(ReplacementTransform(i1_substituted, i1_calculated))  # ⏱️ t = 1:10.50
        self.wait(0.5)  # ⏱️ t = 1:11.50
        
        # Move to right side
        i1_final = Tex(r"I_1 = 4.6 \text{ A}", font_size=28, color=WHITE)
        i1_final.set_color(RED_A)  # I_1
        i1_final.move_to(np.array([5, -0.5, 0]))
        
        self.play(ReplacementTransform(i1_calculated, i1_final),run_time=0.5)  # ⏱️ t = 1:12.00
        self.wait(1)  # ⏱️ t = 1:12.50
        
        # === PART 10: FADE OUT HEADINGS AND VALUES ===
        
        self.play(
            FadeOutByLetter(kcl_heading),
            FadeOutByLetter(kvl_heading),
            FadeOutByLetter(values_text)
        )  # ⏱️ t = 1:13.50
        self.wait(3)  # ⏱️ t = 1:14.50
        
        # === PART 11: FADE IN CIRCUIT ===
        
        # Create battery (matching previous style) - scaled up
        line1 = Line(start=np.array([-0.35, -0.35, 0]), end=np.array([0.35, -0.35, 0]), stroke_width=4, color=WHITE)
        line2 = Line(start=np.array([-0.5, -0.15, 0]), end=np.array([0.5, -0.15, 0]), stroke_width=4, color=WHITE)
        line3 = Line(start=np.array([-0.35, 0.15, 0]), end=np.array([0.35, 0.15, 0]), stroke_width=4, color=WHITE)
        line4 = Line(start=np.array([-0.5, 0.35, 0]), end=np.array([0.5, 0.35, 0]), stroke_width=4, color=WHITE)
        connecting_line = Line(start=np.array([0, -0.15, 0]), end=np.array([0, 0.15, 0]), stroke_width=3, color=WHITE)
        
        battery = VGroup(line1, line2, line3, line4, connecting_line)
        battery.move_to(np.array([-6, 0, 0]))  # Moved further left and centered
        
        # Create three resistors - scaled up
        resistor1 = Rectangle(width=0.4, height=1.2, stroke_color=WHITE, stroke_width=4, fill_opacity=0)
        resistor1.move_to(np.array([-2.5, 0, 0]))
        
        resistor2 = Rectangle(width=0.4, height=1.2, stroke_color=WHITE, stroke_width=4, fill_opacity=0)
        resistor2.move_to(np.array([0, 0, 0]))
        
        resistor3 = Rectangle(width=0.4, height=1.2, stroke_color=WHITE, stroke_width=4, fill_opacity=0)
        resistor3.move_to(np.array([2.5, 0, 0]))
        
        # Create circuit wires - scaled up
        wire_from_pos_up = Line(
            start=np.array([-6, 0.35, 0]),
            end=np.array([-6, 2, 0]),
            stroke_color=ORANGE, stroke_width=5
        )
        
        wire_from_neg_down = Line(
            start=np.array([-6, -0.35, 0]),
            end=np.array([-6, -2, 0]),
            stroke_color=ORANGE, stroke_width=5
        )
        
        wire_top_horizontal = Line(
            start=np.array([-6, 2, 0]),
            end=np.array([2.5, 2, 0]),
            stroke_color=ORANGE, stroke_width=5
        )
        
        wire_bottom_horizontal = Line(
            start=np.array([-6, -2, 0]),
            end=np.array([2.5, -2, 0]),
            stroke_color=ORANGE, stroke_width=5
        )
        
        # Vertical connecting wires for each resistor - scaled up
        wire_to_r1 = Line(
            start=np.array([-2.5, 2, 0]),
            end=np.array([-2.5, 0.6, 0]),
            stroke_color=ORANGE, stroke_width=5
        )
        wire_from_r1 = Line(
            start=np.array([-2.5, -0.6, 0]),
            end=np.array([-2.5, -2, 0]),
            stroke_color=ORANGE, stroke_width=5
        )
        
        wire_to_r2 = Line(
            start=np.array([0, 2, 0]),
            end=np.array([0, 0.6, 0]),
            stroke_color=ORANGE, stroke_width=5
        )
        wire_from_r2 = Line(
            start=np.array([0, -0.6, 0]),
            end=np.array([0, -2, 0]),
            stroke_color=ORANGE, stroke_width=5
        )
        
        wire_to_r3 = Line(
            start=np.array([2.5, 2, 0]),
            end=np.array([2.5, 0.6, 0]),
            stroke_color=ORANGE, stroke_width=5
        )
        wire_from_r3 = Line(
            start=np.array([2.5, -0.6, 0]),
            end=np.array([2.5, -2, 0]),
            stroke_color=ORANGE, stroke_width=5
        )
        
        circuit_wires = VGroup(
            wire_from_pos_up, wire_from_neg_down, wire_top_horizontal, wire_bottom_horizontal,
            wire_to_r1, wire_from_r1, wire_to_r2, wire_from_r2, wire_to_r3, wire_from_r3
        )
        
        # Battery + and - signs
        circuit_plus = TexText("+", font_size=16).set_color(RED)
        circuit_plus.next_to(line4, UP, buff=0.1).shift(0.12*RIGHT)
        
        circuit_minus = TexText(r"$-$", font_size=16).set_color(BLUE)
        circuit_minus.next_to(line1, DOWN, buff=0.1).shift(0.12*RIGHT)
        
        # === PART 10: COMPONENT LABELS ===
        
        # Battery voltage label
        v_label = Tex(r"V_{\text{battery}} = 3\text{ V}", font_size=24, color=TEAL).set_color(TEAL)
        v_label.next_to(battery, RIGHT, buff=0.3)
        
        # Resistor labels
        r1_label = Tex(r"R_1 = 5\text{ }\Omega", font_size=24, color=PURPLE).set_color(PURPLE)
        r1_label.next_to(resistor1, RIGHT, buff=0.1)
        
        r2_label = Tex(r"R_2 = 3\text{ }\Omega", font_size=24, color=PURPLE).set_color(PURPLE)
        r2_label.next_to(resistor2, RIGHT, buff=0.1)
        
        r3_label = Tex(r"R_3 = 1\text{ }\Omega", font_size=24, color=PURPLE).set_color(PURPLE)
        r3_label.next_to(resistor3, RIGHT, buff=0.1)
        
        # Fade in the circuit
        self.play(
            DrawBorderThenFill(battery),
            DrawBorderThenFill(resistor1),
            DrawBorderThenFill(resistor2),
            DrawBorderThenFill(resistor3),
            DrawBorderThenFill(circuit_wires),
            DrawBorderThenFill(circuit_plus),
            DrawBorderThenFill(circuit_minus),
            FadeInByLetter(v_label),
            FadeInByLetter(r1_label),
            FadeInByLetter(r2_label),
            FadeInByLetter(r3_label)
        )  # ⏱️ t = 1:17.50
        self.wait(0.5)  # ⏱️ t = 1:18.50
        
        # === PART 11: JUNCTION POINTS ===
        
        # Four junction points - scaled up
        junction1 = Dot(point=np.array([-2.5, 2, 0]), radius=0.1, color=WHITE)
        junction2 = Dot(point=np.array([0, 2, 0]), radius=0.1, color=WHITE)
        junction3 = Dot(point=np.array([2.5, 2, 0]), radius=0.1, color=WHITE)
        junction4 = Dot(point=np.array([-2.5, -2, 0]), radius=0.1, color=WHITE)
        junction5 = Dot(point=np.array([0, -2, 0]), radius=0.1, color=WHITE)
        junction6 = Dot(point=np.array([2.5, -2, 0]), radius=0.1, color=WHITE)
        
        junctions = [junction1, junction2, junction3, junction4, junction5, junction6]
        
        self.play(
            *[FadeIn(junction) for junction in junctions]
        )  # ⏱️ t = 1:19.00
        self.wait(0.5)  # ⏱️ t = 1:20.00
        
        # === PART 12: CURRENT ARROWS AND LABELS ===
        
        # I1 - wire out of battery (vertical arrow, on wire) - scaled up
        i1_circuit_arrow = Arrow(
            start=np.array([-6, 0.6, 0]),
            end=np.array([-6, 1.4, 0]),
            color=RED_A, stroke_width=4,
            max_tip_length_to_length_ratio=0.25
        ).set_color(RED_A)
        i1_circuit_label = Tex("I_1", font_size=28, color=RED_A).set_color(RED_A)
        i1_circuit_label.next_to(i1_circuit_arrow, LEFT, buff=0.15)
        
        # I2 - to the right of first junction (larger arrow, on wire) - scaled up
        i2_circuit_arrow = Arrow(
            start=np.array([-1.9, 2, 0]),
            end=np.array([-1, 2, 0]),
            color=RED_A, stroke_width=4,
            max_tip_length_to_length_ratio=0.25
        ).set_color(RED_A)
        i2_circuit_label = Tex("I_2", font_size=28, color=RED_A).set_color(RED_A)
        i2_circuit_label.next_to(i2_circuit_arrow, UP, buff=0.15)
        
        # I3 - on wire above first resistor (pointing downward) - scaled up
        i3_circuit_arrow = Arrow(
            start=np.array([-2.5, 1.4, 0]),
            end=np.array([-2.5, 0.6, 0]),
            color=RED_A, stroke_width=4,
            max_tip_length_to_length_ratio=0.25
        ).set_color(RED_A)
        i3_circuit_label = Tex("I_3", font_size=28, color=RED_A).set_color(RED_A)
        i3_circuit_label.next_to(i3_circuit_arrow, RIGHT, buff=0.15)
        
        # I4 - to the right of second junction (larger arrow, on wire) - scaled up
        i4_circuit_arrow = Arrow(
            start=np.array([0.6, 2, 0]),
            end=np.array([1.5, 2, 0]),
            color=RED_A, stroke_width=4,
            max_tip_length_to_length_ratio=0.25
        ).set_color(RED_A)
        i4_circuit_label = Tex("I_4", font_size=28, color=RED_A).set_color(RED_A)
        i4_circuit_label.next_to(i4_circuit_arrow, UP, buff=0.15)
        
        # I5 - on wire above second resistor (pointing downward) - scaled up
        i5_circuit_arrow = Arrow(
            start=np.array([0, 1.4, 0]),
            end=np.array([0, 0.6, 0]),
            color=RED_A, stroke_width=4,
            max_tip_length_to_length_ratio=0.25
        ).set_color(RED_A)
        i5_circuit_label = Tex("I_5", font_size=28, color=RED_A).set_color(RED_A)
        i5_circuit_label.next_to(i5_circuit_arrow, RIGHT, buff=0.15)
        
        # I6 - moved to where I7 was (scaled up)
        i6_circuit_arrow = Arrow(
            start=np.array([-0.6, -2, 0]),
            end=np.array([-1.5, -2, 0]),
            color=RED_A, stroke_width=4,
            max_tip_length_to_length_ratio=0.25
        ).set_color(RED_A)
        i6_circuit_label = Tex("I_2", font_size=28, color=RED_A).set_color(RED_A)
        i6_circuit_label.next_to(i6_circuit_arrow, DOWN, buff=0.15)
        
        # I7 - moved much further left (scaled up)
        i7_circuit_arrow = Arrow(
            start=np.array([-3.4, -2, 0]),
            end=np.array([-4.3, -2, 0]),
            color=RED_A, stroke_width=4,
            max_tip_length_to_length_ratio=0.25
        ).set_color(RED_A)
        i7_circuit_label = Tex("I_1", font_size=28, color=RED_A).set_color(RED_A)
        i7_circuit_label.next_to(i7_circuit_arrow, DOWN, buff=0.15)
        
        current_arrows = [i1_circuit_arrow, i2_circuit_arrow, i3_circuit_arrow, 
                         i4_circuit_arrow, i5_circuit_arrow, i6_circuit_arrow, i7_circuit_arrow]
        current_labels = [i1_circuit_label, i2_circuit_label, i3_circuit_label,
                         i4_circuit_label, i5_circuit_label, i6_circuit_label, i7_circuit_label]
        
        self.play(
            *[ShowCreation(arrow) for arrow in current_arrows],
            *[FadeIn(label) for label in current_labels],run_time=0.5
        )  # ⏱️ t = 1:20.50
        self.wait(7.5)  # ⏱️ t = 1:21.00
        
        # === PART 13: POWER FORMULA ===
        
        power_formula = Tex(r"P_{\text{resistor}} = I^2 R", font_size=32, color=WHITE)
        power_formula[0:9].set_color(GREEN)  # P_resistor
        power_formula[10].set_color(RED_A)  # I
        power_formula[12].set_color(PURPLE)  # I
        power_formula.move_to(np.array([0, -3, 0]))
        
        self.play(FadeInByLetter(power_formula))  # ⏱️ t = 1:28.50
        self.wait(5)  # ⏱️ t = 1:29.50
        
        # === PART 14: INDIVIDUAL POWER CALCULATIONS ===
        
        # Power for R1 with proper color coding
        p1_label = Tex("P_1 = I_3^2 R_1", font_size=24, color=GREEN)
        p1_label[0:2].set_color(GREEN)  # I_3
        p1_label[3].set_color(RED_A)  # R_1
        p1_label[5].set_color(RED_A)  # R_1
        p1_label[6:8].set_color(PURPLE)  # R_1
        p1_label.next_to(resistor1, RIGHT, buff=0.1)
        
        # Power for R2 with proper color coding
        p2_label = Tex("P_2 = I_5^2 R_2", font_size=24, color=GREEN)
        p2_label[0:2].set_color(GREEN)  # I_3
        p2_label[3].set_color(RED_A)  # R_1
        p2_label[5].set_color(RED_A)  # R_1
        p2_label[6:8].set_color(PURPLE)  # R_1
        p2_label.next_to(resistor2, RIGHT, buff=0.1)
        
        # Power for R3 with proper color coding
        p3_label = Tex("P_3 = I_4^2 R_3", font_size=24, color=GREEN)
        p3_label[0:2].set_color(GREEN)  # I_3
        p3_label[3].set_color(RED_A)  # R_1
        p3_label[5].set_color(RED_A)  # R_1
        p3_label[6:8].set_color(PURPLE)  # R_1
        p3_label.next_to(resistor3, RIGHT, buff=0.1)
        
        self.play(
            FadeInByLetter(p1_label),
            FadeInByLetter(p2_label),
            FadeInByLetter(p3_label),
            r1_label.animate.shift(UP*0.3),
            r2_label.animate.shift(UP*0.3),
            r3_label.animate.shift(UP*0.3)
        )  # ⏱️ t = 1:34.50
        self.wait(9.5)  # ⏱️ t = 1:35.50
        
        # === PART 15: TRANSFORM TO CALCULATED POWER VALUES ===
        
        # Calculate P1 = I3^2 * R1 = (0.6)^2 * 5 = 0.36 * 5 = 1.8 W
        p1_calculated = Tex(r"P_1 = 1.8 \text{ W}", font_size=24, color=GREEN).set_color(GREEN)
        p1_calculated.move_to(p1_label.get_center())
        
        # Calculate P2 = I5^2 * R2 = (1)^2 * 3 = 1 * 3 = 3 W
        p2_calculated = Tex(r"P_2 = 3 \text{ W}", font_size=24, color=GREEN).set_color(GREEN)
        p2_calculated.move_to(p2_label.get_center()).shift(LEFT*0.05)
        
        # Calculate P3 = I4^2 * R3 = (3)^2 * 1 = 9 * 1 = 9 W
        p3_calculated = Tex(r"P_3 = 9 \text{ W}", font_size=24, color=GREEN).set_color(GREEN)
        p3_calculated.move_to(p3_label.get_center()).shift(LEFT*0.05)
        
        self.play(
            ReplacementTransform(p1_label, p1_calculated),
            ReplacementTransform(p2_label, p2_calculated),
            ReplacementTransform(p3_label, p3_calculated)
        )  # ⏱️ t = 1:45.00
        self.wait(4.5)  # ⏱️ t = 1:46.00
        
        # === PART 16: TRANSFORM TO BATTERY POWER FORMULA ===
        
        battery_power_formula = Tex(r"P_{\text{battery}} = I V_{\text{battery}}", font_size=32, color=WHITE)
        battery_power_formula[0:8].set_color(GREEN)  # P_battery
        battery_power_formula[9].set_color(RED_A)  # I
        battery_power_formula[10:18].set_color(TEAL)  # V_battery
        battery_power_formula.move_to(power_formula.get_center())
        
        self.play(ReplacementTransform(power_formula, battery_power_formula))  # ⏱️ t = 1:50.50
        self.wait(5)  # ⏱️ t = 1:51.50
        
        # === PART 17: BATTERY POWER CALCULATION ===
        
        # Add P = I1 * V_battery next to battery with proper color coding
        battery_p_label = Tex(r"P = I_1 V_{\text{battery}}", font_size=24, color=GREEN)
        battery_p_label[0].set_color(GREEN)  # P_battery
        battery_p_label[2:4].set_color(RED_A)  # I
        battery_p_label[4:12].set_color(TEAL)  # V_battery
        battery_p_label.next_to(battery, RIGHT, buff=0.3)
        
        self.play(
            FadeInByLetter(battery_p_label),
            v_label.animate.shift(UP*0.3)
        )  # ⏱️ t = 1:56.50
        self.wait(3)  # ⏱️ t = 1:57.50
        
        # Transform to calculated value: P = 4.6 * 3 = 13.8 W
        battery_p_calculated = Tex(r"P = 13.8 \text{ W}", font_size=24, color=GREEN).set_color(GREEN)
        battery_p_calculated.move_to(battery_p_label.get_center())
        
        self.play(ReplacementTransform(battery_p_label, battery_p_calculated))  # ⏱️ t = 2:00.50
        self.wait(2)  # ⏱️ t = 2:01.50
        
        # === PART 18: POWER BALANCE CHECK ===
        
        # Fade out the power formula at bottom
        self.play(FadeOutByLetter(battery_power_formula))  # ⏱️ t = 2:03.50
        self.wait(0.5)  # ⏱️ t = 2:04.50
        
        # Show battery power
        p_battery_text = Tex(r"P_{\text{battery}} = 13.8 \text{ W}", font_size=28, color=GREEN).set_color(GREEN)
        p_battery_text.move_to(np.array([0, -3, 0]))
        
        self.play(FadeInByLetter(p_battery_text))  # ⏱️ t = 2:05.00
        self.wait(4.5)  # ⏱️ t = 2:06.00
        
        # Show sum of resistor powers
        p_resistors_sum = Tex(r"P_{\text{resistors}} = P_1 + P_2 + P_3", font_size=28, color=GREEN)
        p_resistors_sum[0:10].set_color(GREEN)
        p_resistors_sum[11:13].set_color(GREEN)
        p_resistors_sum[14:16].set_color(GREEN)
        p_resistors_sum[17:19].set_color(GREEN)
        p_resistors_sum.next_to(p_battery_text, DOWN, buff=0.3)
        
        self.play(FadeInByLetter(p_resistors_sum))  # ⏱️ t = 2:10.50
        self.wait(2.5)  # ⏱️ t = 2:11.50
        
        # Transform to show values
        p_resistors_values = Tex(r"P_{\text{resistors}} = 1.8 + 3 + 9", font_size=28, color=GREEN)
        p_resistors_values[0:10].set_color(GREEN)
        p_resistors_values[11:14].set_color(GREEN)
        p_resistors_values[15].set_color(GREEN)
        p_resistors_values[17].set_color(GREEN)
        p_resistors_values.move_to(p_resistors_sum.get_center())
        
        self.play(ReplacementTransform(p_resistors_sum, p_resistors_values))  # ⏱️ t = 2:14.00
        self.wait(0.5)  # ⏱️ t = 2:15.00
        
        # Transform to show final sum
        p_resistors_final = Tex(r"P_{\text{resistors}} = 13.8 \text{ W}", font_size=28, color=GREEN).set_color(GREEN)
        p_resistors_final.move_to(p_resistors_values.get_center())
        
        self.play(ReplacementTransform(p_resistors_values, p_resistors_final))  # ⏱️ t = 2:15.50
        checkmark = TexText(r"$\checkmark$", font_size=80, color=YELLOW).set_color(WHITE).move_to(np.array([1.8,-3.1,0]))
        self.play(DrawBorderThenFill(checkmark))  # ⏱️ t = 2:16.50
        work_text_final = TexText(r"For work over time period $\Delta t$, \\ just multiply $P$ by $\Delta t$.", font_size=28, color=GREEN).shift(4.5*RIGHT+3*DOWN)
        work_text_final[3:7].set_color(BLUE)
        work_text_final[11:15].set_color(PURPLE_A)
        work_text_final[21:23].set_color(PURPLE_A)
        work_text_final[36].set_color(GREEN)
        work_text_final[39:41].set_color(PURPLE_A)
        self.wait(8.5)  # ⏱️ t = 2:17.50
        self.play(FadeInByLetter(work_text_final))  # ⏱️ t = 2:26.00

        # === PART 19: FADE OUT EVERYTHING ===
        
        # Collect all objects for final fade out
        all_objects = [
            main_title,
            battery, resistor1, resistor2, resistor3,
            circuit_wires, circuit_plus, circuit_minus,
            v_label, r1_label, r2_label, r3_label,
            *junctions, *current_arrows, *current_labels,
            p1_calculated, p2_calculated, p3_calculated, battery_p_calculated,
            i3_final_rhs, i5_final_rhs, i4_final_rhs, i2_final, i1_final,
            p_battery_text, p_resistors_final, checkmark, work_text_final
        ]
        self.wait(5.5)  # ⏱️ t = 2:27.00
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.play(
            *[UnDrawBorderThenFadeFill(obj, run_time=1) for obj in all_objects]
        )  # ⏱️ t = 2:32.50
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.wait(1)  # ⏱️ t = 2:33.50


class Kirchhoff5(InteractiveScene):
    def construct(self):
        # === PART 1: TITLE ===
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_8_Kirchhoff/audio/Lecture_8_Kirchhoff_5.mp3')        

        title = TexText(
            "How to determine current, power, and work done \\\\for any DC circuit:",
            font_size=48,
            color=WHITE
        )
        title.set_color_by_gradient(BLUE, PURPLE, RED)
        title.move_to(np.array([0, 3, 0]))
        
        self.play(FadeInByLetter(title), run_time=2)  # ⏱️ t = 0:00.00
        self.wait(14)  # ⏱️ t = 0:02.00
        
        # === PART 2: STEP-BY-STEP PROCEDURE ===
        
        # Step 1
        step1 = TexText(
            "Step 1: Identify junctions, then label current on every possible path. \\\\ Guess current directions.",
            font_size=32,
            color=WHITE
        )
        step1[0:6].set_color(YELLOW)  # "Step 1"
        step1[65:72].set_color(RED_A)  # "Step 1"
        step1[33:40].set_color(RED_A)  # "Step 1"
        step1.move_to(np.array([0, 1.8, 0]))
        
        self.play(FadeInByLetter(step1), run_time=1.5)  # ⏱️ t = 0:16.00
        self.wait(5)  # ⏱️ t = 0:17.50
        
        # Step 2
        step2 = TexText(
            "Step 2: Apply Kirchhoff's current law (KCL) to each junction. \\\\$(I_{\\text{in}} = I_{\\text{out}})$.",
            font_size=32,
            color=WHITE
        )
        step2[0:6].set_color(YELLOW)  # "Step 2"
        step2[22:29].set_color(RED_A)  # "Step 2"
        step2[53:56].set_color(RED_A)  # "Step 2"
        step2[57:61].set_color(RED_A)  # "Step 2"

        step2.move_to(np.array([0, 0.8, 0]))
        
        self.play(FadeInByLetter(step2), run_time=1.5)  # ⏱️ t = 0:22.50
        self.wait(3.5)  # ⏱️ t = 0:24.00
        
        # Step 3
        step3 = TexText(
            "Step 3: Apply Kirchhoff's voltage law (KVL) to each closed loop \\\\round the circuit. $V_{\\text{gained}} = V_{\\text{lost}})$.",
            font_size=32,
            color=WHITE
        )
        step3[0:6].set_color(YELLOW)  # "Step 3"
        step3[22:29].set_color(TEAL)  # "Step 3"
        step3[69:76].set_color(TEAL)  # "Step 3"
        step3[77:82].set_color(TEAL)  # "Step 3"

        step3.move_to(np.array([0, -0.2, 0]))
        
        self.play(FadeInByLetter(step3), run_time=1.5)  # ⏱️ t = 0:27.50
        self.wait(3.5)  # ⏱️ t = 0:29.00
        
        # Step 4
        step4 = TexText(
            "Step 4: Solve system of equations to obtain all values for current $I$.",
            font_size=32,
            color=WHITE
        )
        step4[0:6].set_color(YELLOW)  # "Step 4"
        step4[48:56].set_color(RED_A)  # "Step 4"

        step4.move_to(np.array([0, -1.2, 0]))
        
        self.play(FadeInByLetter(step4), run_time=1.5)  # ⏱️ t = 0:32.50
        self.wait(4)  # ⏱️ t = 0:34.00
        
        # Step 5
        step5 = TexText(
            "Step 5: (optional) Find the power dissipated through battery $(P_{\\text{battery}} = IV)$ \\\\and resistors $(P_{\\text{resistor}} = I^2 R)$. Work done $W = P \Delta t$ ",
            font_size=32,
            color=WHITE
        )
        step5[0:6].set_color(YELLOW)  # "Step 5"
        step5[23:28].set_color(GREEN)  # "Step 4"
        step5[53:61].set_color(GREEN)  # "Step 4"
        step5[62].set_color(RED_A)  # "Step 4"
        step5[63].set_color(TEAL)  # "Step 4"
        step5[78:87].set_color(GREEN)  # "Step 4"
        step5[88].set_color(RED_A)  # "Step 4"
        step5[90].set_color(PURPLE)  # "Step 4"
        step5[93:102].set_color(BLUE)
        step5[103].set_color(GREEN)
        step5[104:106].set_color(PURPLE_A)

        step5.move_to(np.array([0, -2.2, 0]))
        
        self.play(FadeInByLetter(step5), run_time=1.5)  # ⏱️ t = 0:38.00
        self.wait(12.5)  # ⏱️ t = 0:39.50
        
        # Group all steps for fadeout
        all_steps = VGroup(title, step1, step2, step3, step4, step5)
        
        # === PART 3: FADE OUT STEPS AND CREATE OVERLAY ===
        
        
        # Create overlay background
        overlay = Rectangle(
            width=12, height=7,
            stroke_color=YELLOW, stroke_width=3,
            fill_color='#111111', fill_opacity=0.95
        )
        overlay.move_to(ORIGIN)
        
        self.play(DrawBorderThenFill(overlay), run_time=1)  # ⏱️ t = 0:52.00
        
        # === PART 4: COMPLEX CIRCUIT DIAGRAM ===
        
        # Create two batteries
        # Battery 1 (left, vertical)
        bat1_line1 = Line(start=np.array([-0.15, -0.2, 0]), end=np.array([0.15, -0.2, 0]), stroke_width=3, color=WHITE)
        bat1_line2 = Line(start=np.array([-0.25, -0.05, 0]), end=np.array([0.25, -0.05, 0]), stroke_width=3, color=WHITE)
        bat1_line3 = Line(start=np.array([-0.15, 0.05, 0]), end=np.array([0.15, 0.05, 0]), stroke_width=3, color=WHITE)
        bat1_line4 = Line(start=np.array([-0.25, 0.2, 0]), end=np.array([0.25, 0.2, 0]), stroke_width=3, color=WHITE)
        
        battery1 = VGroup(bat1_line1, bat1_line2, bat1_line3, bat1_line4)
        battery1.move_to(np.array([-4, 0, 0]))
        
        # Battery 2 (right, vertical)  
        bat2_line1 = Line(start=np.array([-0.15, -0.2, 0]), end=np.array([0.15, -0.2, 0]), stroke_width=3, color=WHITE)
        bat2_line2 = Line(start=np.array([-0.25, -0.05, 0]), end=np.array([0.25, -0.05, 0]), stroke_width=3, color=WHITE)
        bat2_line3 = Line(start=np.array([-0.15, 0.05, 0]), end=np.array([0.15, 0.05, 0]), stroke_width=3, color=WHITE)
        bat2_line4 = Line(start=np.array([-0.25, 0.2, 0]), end=np.array([0.25, 0.2, 0]), stroke_width=3, color=WHITE)
        
        battery2 = VGroup(bat2_line1, bat2_line2, bat2_line3, bat2_line4)
        battery2.move_to(np.array([4, 0, 0]))
        
        # Create resistors
        resistor1 = Rectangle(width=0.8, height=0.3, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor1.move_to(np.array([-3.2, 2, 0]))
        
        resistor2 = Rectangle(width=0.8, height=0.3, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor2.move_to(np.array([-1.7, 2, 0]))
        
        resistor6 = Rectangle(width=0.3, height=0.8, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor6.move_to(np.array([3, 1, 0]))
        
        resistor3 = Rectangle(width=0.3, height=0.8, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor3.move_to(np.array([-1, 1, 0]))
        
        resistor5 = Rectangle(width=0.3, height=0.8, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor5.move_to(np.array([1, 0, 0]))
        
        resistor4 = Rectangle(width=0.3, height=0.8, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor4.move_to(np.array([-1, -1, 0]))
        
        resistor7 = Rectangle(width=0.3, height=0.8, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor7.move_to(np.array([3, -1, 0]))
        
        # Create complex wiring system
        # Top rail
        wire_top1 = Line(start=np.array([-4, 2, 0]), end=np.array([-3.6, 2, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_top2 = Line(start=np.array([-2.8, 2, 0]), end=np.array([-2.1, 2, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_top3 = Line(start=np.array([-1.3, 2, 0]), end=np.array([3, 2, 0]), stroke_color=ORANGE, stroke_width=4)
        # wire_top4 = Line(start=np.array([0.4, 2, 0]), end=np.array([1, 2, 0]), stroke_color=ORANGE, stroke_width=4)
        # wire_top5 = Line(start=np.array([1, 2, 0]), end=np.array([2.5, 2, 0]), stroke_color=ORANGE, stroke_width=4)
        # wire_top6 = Line(start=np.array([3.2, 2, 0]), end=np.array([3.5, 2, 0]), stroke_color=ORANGE, stroke_width=4)
        
        # Bottom rail
        wire_bottom1 = Line(start=np.array([-4, -2, 0]), end=np.array([3, -2, 0]), stroke_color=ORANGE, stroke_width=4)
        # wire_bottom2 = Line(start=np.array([0.4, -2, 0]), end=np.array([2.5, -2, 0]), stroke_color=ORANGE, stroke_width=4)
        
        # Battery connections
        wire_bat1_up = Line(start=np.array([-4, 0.2, 0]), end=np.array([-4, 2, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_bat1_down = Line(start=np.array([-4, -0.2, 0]), end=np.array([-4, -2, 0]), stroke_color=ORANGE, stroke_width=4)
        # wire_bat2_up = Line(start=np.array([4, 0.2, 0]), end=np.array([4, 2, 0]), stroke_color=ORANGE, stroke_width=4)
        # wire_bat2_down = Line(start=np.array([4, -0.2, 0]), end=np.array([4, -2, 0]), stroke_color=ORANGE, stroke_width=4)
        
        # Vertical connections for middle resistors
        wire_r4_up = Line(start=np.array([-1, 1.4, 0]), end=np.array([-1, 2, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_r4_down = Line(start=np.array([-1, 0.6, 0]), end=np.array([-1, -0.6, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_r5_up = Line(start=np.array([1, 0.4, 0]), end=np.array([1, 2, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_r5_down = Line(start=np.array([1, -0.4, 0]), end=np.array([1, -2, 0]), stroke_color=ORANGE, stroke_width=4)
        
        # R6 vertical connection (now in series with R4)
        wire_r6_up = Line(start=np.array([-1, -1.4, 0]), end=np.array([-1, -2, 0]), stroke_color=ORANGE, stroke_width=4)
        
        # R3 vertical connection (now above R7)
        wire_r3_up = Line(start=np.array([3, 1.4, 0]), end=np.array([3, 2, 0]), stroke_color=ORANGE, stroke_width=4)
        # wire_r3_down = Line(start=np.array([3.5, 0.1, 0]), end=np.array([3.5, -0.1, 0]), stroke_color=ORANGE, stroke_width=4)
        
        # R7 vertical connection (now below R3)
        wire_r7_up = Line(start=np.array([3, -0.6, 0]), end=np.array([3, 0.6, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_r7_down = Line(start=np.array([3, -1.4, 0]), end=np.array([3, -2, 0]), stroke_color=ORANGE, stroke_width=4)
        
        # Group all circuit elements
        complex_circuit = VGroup(
            battery1, resistor1, resistor2, resistor3, resistor4, resistor5, resistor6, resistor7,
            wire_top1, wire_top2, wire_top3,
            wire_bottom1,
            wire_bat1_up, wire_bat1_down,
            wire_r4_up, wire_r4_down, wire_r5_up, wire_r5_down, wire_r6_up,
            wire_r3_up, wire_r7_up, wire_r7_down
        )
        
        # Add battery labels
        bat1_plus = TexText("+", font_size=16, color=RED).set_color(RED)
        bat1_plus.next_to(battery1, UP, buff=0.1).shift(0.3*RIGHT)
        bat1_minus = TexText("-", font_size=16, color=BLUE).set_color(BLUE)
        bat1_minus.next_to(battery1, DOWN, buff=0.1).shift(0.3*RIGHT)
        
        # Add resistor labels
        r1_label = TexText("$R_1$", font_size=24, color=PURPLE).set_color(PURPLE)
        r1_label.next_to(resistor1, UP, buff=0.1)
        r2_label = TexText("$R_2$", font_size=24, color=PURPLE).set_color(PURPLE)
        r2_label.next_to(resistor2, UP, buff=0.1)
        r3_label = TexText("$R_3$", font_size=24, color=PURPLE).set_color(PURPLE)
        r3_label.next_to(resistor3, RIGHT, buff=0.1)
        r4_label = TexText("$R_4$", font_size=24, color=PURPLE).set_color(PURPLE)
        r4_label.next_to(resistor4, RIGHT, buff=0.1)
        r5_label = TexText("$R_5$", font_size=24, color=PURPLE).set_color(PURPLE)
        r5_label.next_to(resistor5, RIGHT, buff=0.1)
        r6_label = TexText("$R_6$", font_size=24, color=PURPLE).set_color(PURPLE)
        r6_label.next_to(resistor6, RIGHT, buff=0.1)
        r7_label = TexText("$R_7$", font_size=24, color=PURPLE).set_color(PURPLE)
        r7_label.next_to(resistor7, RIGHT, buff=0.1)
        
        labels = VGroup(bat1_plus, bat1_minus,
                       r1_label, r2_label, r3_label, r4_label, r5_label, r6_label, r7_label)
        
        # Scale and center the circuit
        complete_complex_circuit = VGroup(complex_circuit, labels)

        # Animate circuit creation
        self.play(ShowCreation(complex_circuit), run_time=2)  # ⏱️ t = 0:53.00
        self.play(FadeIn(labels), run_time=1)  # ⏱️ t = 0:55.00
        
        # === PART 5: WARNING TEXT ===
        
        warning_text = TexText(
            "This method can be long winded for more complex circuits...",
            font_size=32,
            color=RED
        )
        warning_text.move_to(np.array([0, -3, 0]))
        
        self.play(FadeInByLetter(warning_text), run_time=1.5)  # ⏱️ t = 0:56.00
        self.wait(2)  # ⏱️ t = 0:57.50
        
        # === PART 6: HIGHLIGHT CLOSED LOOPS ===
        

        
        
        # Loop 1: Battery → R1 → R2 → R3 → R4 → back to battery (nearest parallel loop)
        loop1 = VGroup(
            # Battery to top rail
            Line(np.array([-4, 0.2, 0]), np.array([-4, 2, 0]), stroke_color=BLUE_C, stroke_width=6),
            # Top rail through R1
            Line(np.array([-4, 2, 0]), np.array([-3.6, 2, 0]), stroke_color=BLUE_C, stroke_width=6),
            # Top rail through R2
            Line(np.array([-2.8, 2, 0]), np.array([-2.1, 2, 0]), stroke_color=BLUE_C, stroke_width=6),
            # Top rail to R3
            Line(np.array([-1.3, 2, 0]), np.array([-1, 2, 0]), stroke_color=BLUE_C, stroke_width=6),
            # R3 vertical connection
            Line(np.array([-1, 1.4, 0]), np.array([-1, 2, 0]), stroke_color=BLUE_C, stroke_width=6),
            # Line(np.array([-1, 1.4, 0]), np.array([-1, 0.6, 0]), stroke_color=YELLOW, stroke_width=6),
            # R4 vertical connection (R3 to R4)
            Line(np.array([-1, 0.6, 0]), np.array([-1, -0.6, 0]), stroke_color=BLUE_C, stroke_width=6),
            # R4 to bottom rail
            Line(np.array([-1, -1.4, 0]), np.array([-1, -2, 0]), stroke_color=BLUE_C, stroke_width=6),
            # Bottom rail back to battery
            Line(np.array([-1, -2, 0]), np.array([-4, -2, 0]), stroke_color=BLUE_C, stroke_width=6),
            Line(np.array([-4, -2, 0]), np.array([-4, -0.2, 0]), stroke_color=BLUE_C, stroke_width=6)
        )
        
        # Loop 2: Battery → R1 → R2 → R6 → R7 → back to battery
        loop3 = VGroup(
            # Battery to top rail
            Line(np.array([-4, 0.2, 0]), np.array([-4, 2, 0]), stroke_color=BLUE_C, stroke_width=6),
            # Top rail through R1
            Line(np.array([-4, 2, 0]), np.array([-3.6, 2, 0]), stroke_color=BLUE_C, stroke_width=6),
            # Top rail through R2
            Line(np.array([-2.8, 2, 0]), np.array([-2.1, 2, 0]), stroke_color=BLUE_C, stroke_width=6),
            # Top rail to R6
            Line(np.array([-1.3, 2, 0]), np.array([3, 2, 0]), stroke_color=BLUE_C, stroke_width=6),
            # R6 vertical connection
            Line(np.array([3, 2, 0]), np.array([3, 1.4, 0]), stroke_color=BLUE_C, stroke_width=6),
            # R7 vertical connection (R6 to R7)
            Line(np.array([3, 0.6, 0]), np.array([3, -0.6, 0]), stroke_color=BLUE_C, stroke_width=6),
            # R7 to bottom rail
            Line(np.array([3, -1.4, 0]), np.array([3, -2, 0]), stroke_color=BLUE_C, stroke_width=6),
            # Bottom rail back to battery
            Line(np.array([3, -2, 0]), np.array([-4, -2, 0]), stroke_color=BLUE_C, stroke_width=6),
            Line(np.array([-4, -2, 0]), np.array([-4, -0.2, 0]), stroke_color=BLUE_C, stroke_width=6)
        )
        
        # Loop 3: Battery → R1 → R2 → R5 → back to battery
        loop2 = VGroup(
            # Battery to top rail
            Line(np.array([-4, 0.2, 0]), np.array([-4, 2, 0]), stroke_color=BLUE_C, stroke_width=6),
            # Top rail through R1
            Line(np.array([-4, 2, 0]), np.array([-3.6, 2, 0]), stroke_color=BLUE_C, stroke_width=6),
            # Top rail through R2
            Line(np.array([-2.8, 2, 0]), np.array([-2.1, 2, 0]), stroke_color=BLUE_C, stroke_width=6),
            # Top rail to R5
            Line(np.array([-1.3, 2, 0]), np.array([1, 2, 0]), stroke_color=BLUE_C, stroke_width=6),
            # R5 vertical connection
            Line(np.array([1, 2, 0]), np.array([1, 0.4, 0]), stroke_color=BLUE_C, stroke_width=6),
            # R5 to bottom rail
            Line(np.array([1, -0.4, 0]), np.array([1, -2, 0]), stroke_color=BLUE_C, stroke_width=6),
            # Bottom rail back to battery
            Line(np.array([1, -2, 0]), np.array([-4, -2, 0]), stroke_color=BLUE_C, stroke_width=6),
            Line(np.array([-4, -2, 0]), np.array([-4, -0.2, 0]), stroke_color=BLUE_C, stroke_width=6)
        )
        
        all_loops = [loop1, loop2, loop3]
        
        # Animate each loop
        for i, loop in enumerate(all_loops):
            self.play(ShowCreation(loop), run_time=1)  # ⏱️ t = 0:59.50
            self.wait(0.5)  # ⏱️ t = 1:00.50
            
            # Fade out this loop before showing next (except keep last one visible briefly)
            if i < len(all_loops) - 1:
                self.play(FadeOut(loop), run_time=0.5)  # ⏱️ t = 1:01.00
            else:
                self.wait(0.5)  # ⏱️ t = 1:01.50
                self.play(FadeOut(loop), run_time=0.5)  # ⏱️ t = 1:02.00
        
        self.wait(1)  # ⏱️ t = 1:02.50
        
        # === PART 7: FINAL FADE OUT ===
        
        everything_to_fade = VGroup(overlay, complete_complex_circuit, warning_text)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.play(
            UnDrawBorderThenFadeFill(everything_to_fade),
            *[FadeOut(obj) for obj in all_steps],
            run_time=1
        )  # ⏱️ t = 1:03.50
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.wait(1)  # ⏱️ t = 1:04.50



class Kirchhoff6(InteractiveScene):
    def construct(self):
        # === PART 1: TITLE ===
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_8_Kirchhoff/audio/Lecture_8_Kirchhoff_6.mp3')        

        title = TexText("Shortcuts", font_size=48, color=WHITE)
        title.set_color_by_gradient(YELLOW, GOLD)
        title.to_edge(UP, buff=0.5)
        
        self.play(FadeIn(title))  # ⏱️ t = 0:00.00
        self.wait(1)  # ⏱️ t = 0:01.00
        
        # === PART 2: SERIES CIRCUIT ===
        
        # Create vertical battery symbol
        line1 = Line(start=np.array([-0.3, -0.3, 0]), end=np.array([0.3, -0.3, 0]), stroke_width=3, color=WHITE)
        line2 = Line(start=np.array([-0.5, -0.1, 0]), end=np.array([0.5, -0.1, 0]), stroke_width=3, color=WHITE)
        line3 = Line(start=np.array([-0.3, 0.1, 0]), end=np.array([0.3, 0.1, 0]), stroke_width=3, color=WHITE)
        line4 = Line(start=np.array([-0.5, 0.3, 0]), end=np.array([0.5, 0.3, 0]), stroke_width=3, color=WHITE)
        connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), stroke_width=2, color=WHITE)
        
        series_battery = VGroup(line1, line2, line3, line4, connecting_line)
        series_battery.move_to(np.array([-3, 0, 0]))
        
        # Create three resistors in series (smaller)
        resistor1 = Rectangle(width=0.3, height=0.8, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor1.move_to(np.array([0, 1.2, 0]))
        
        resistor2 = Rectangle(width=0.3, height=0.8, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor2.move_to(np.array([0, 0, 0]))
        
        resistor3 = Rectangle(width=0.3, height=0.8, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor3.move_to(np.array([0, -1.2, 0]))
        
        # Create connecting wires for series circuit (smaller)
        wire_top_from_battery = Line(start=np.array([-3, 0.3, 0]), end=np.array([-3, 1.8, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_bottom_from_battery = Line(start=np.array([-3, -0.3, 0]), end=np.array([-3, -1.8, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_top_horizontal = Line(start=np.array([-3, 1.8, 0]), end=np.array([0, 1.8, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_bottom_horizontal = Line(start=np.array([-3, -1.8, 0]), end=np.array([0, -1.8, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_r1_top = Line(start=np.array([0, 1.8, 0]), end=np.array([0, 1.6, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_r1_r2 = Line(start=np.array([0, 0.8, 0]), end=np.array([0, 0.4, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_r2_r3 = Line(start=np.array([0, -0.4, 0]), end=np.array([0, -0.8, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_r3_bottom = Line(start=np.array([0, -1.6, 0]), end=np.array([0, -1.8, 0]), stroke_color=ORANGE, stroke_width=4)
        
        series_wires = VGroup(wire_top_from_battery, wire_bottom_from_battery, 
                             wire_top_horizontal, wire_bottom_horizontal,
                             wire_r1_top, wire_r1_r2, wire_r2_r3, wire_r3_bottom)
        
        # Add + and - labels to battery
        battery_plus = TexText("+", font_size=16).set_color(RED)
        battery_plus.next_to(series_battery, UP, buff=0.1).shift(0.3*RIGHT)
        battery_minus = TexText("-", font_size=16).set_color(BLUE)
        battery_minus.next_to(series_battery, DOWN, buff=0.1).shift(0.3*RIGHT)
        
        # Battery and resistor labels
        v_label = Tex("V", font_size=24).set_color(TEAL)
        v_label.next_to(series_battery, RIGHT, buff=0.3)
        
        r1_label = Tex("R_1", font_size=24).set_color(PURPLE)
        r1_label.next_to(resistor1, RIGHT, buff=0.2)
        
        r2_label = Tex("R_2", font_size=24).set_color(PURPLE)
        r2_label.next_to(resistor2, RIGHT, buff=0.2)
        
        r3_label = Tex("R_3", font_size=24).set_color(PURPLE)
        r3_label.next_to(resistor3, RIGHT, buff=0.2)
        
        # Current arrow (on top wire)
        current_arrow = Arrow(start=np.array([-2.5, 1.8, 0]), end=np.array([-1.5, 1.8, 0]), stroke_width=3).set_color(RED_A)
        current_arrow_label = Tex("I", font_size=24).set_color(RED_A)
        current_arrow_label.next_to(current_arrow, UP, buff=0.1)
        
        # Create series circuit group
        series_circuit = VGroup(series_battery, series_wires, resistor1, resistor2, resistor3,
                               battery_plus, battery_minus, v_label, r1_label, r2_label, r3_label, current_arrow, current_arrow_label)
        
        self.play(DrawBorderThenFill(series_circuit), run_time=2)  # ⏱️ t = 0:02.00
        self.wait(1)  # ⏱️ t = 0:04.00
        
        # === PART 3: KCL DEMONSTRATION ===
        
        kcl_title = TexText("KCL:", font_size=40, color=WHITE)
        kcl_title.move_to(np.array([-5, 2.5, 0]))
        
        # White dot on wire
        junction_dot = Dot(point=np.array([-1.5, 1.8, 0]), color=WHITE, radius=0.08)
        
        # Current equation
        kcl_equation = Tex("I_{\\text{in}} = I_{\\text{out}}", font_size=24, color=WHITE)
        kcl_equation[0:3].set_color(RED_A)
        kcl_equation[4:8].set_color(RED_A)
        kcl_equation.next_to(junction_dot, DOWN, buff=0.1)
        
        self.play(
            FadeInByLetter(kcl_title)
            )  # ⏱️ t = 0:05.00
        self.play(
            FadeIn(junction_dot)
            )  # ⏱️ t = 0:06.00
        self.wait(1)  # ⏱️ t = 0:07.00
        self.play(
            FadeInByLetter(kcl_equation)
            )  # ⏱️ t = 0:08.00
        self.wait(5.5)  # ⏱️ t = 0:09.00
        
        # Fade out KCL elements
        self.play(FadeOutByLetter(kcl_title), FadeOut(junction_dot), FadeOutByLetter(kcl_equation))  # ⏱️ t = 0:14.50
        self.wait(1)  # ⏱️ t = 0:15.50
        
        # === PART 4: KVL DEMONSTRATION ===
        
        kvl_title = TexText("KVL:", font_size=40, color=WHITE)
        kvl_title.move_to(np.array([-5, 2.5, 0]))
        
        # Yellow highlighting loop around circuit (avoiding resistors)
        loop_points = [
            np.array([-3, 0.3, 0]), np.array([-3, 1.8, 0]), np.array([0, 1.8, 0]),
            np.array([0, 1.6, 0]), np.array([0, 0.4, 0]), np.array([0, -0.4, 0]),
            np.array([0, -0.8, 0]), np.array([0, -1.6, 0]), np.array([0, -1.8, 0]),
            np.array([-3, -1.8, 0]), np.array([-3, -0.3, 0])
        ]
        
        highlighting_loop = Polygon(*loop_points, stroke_color=BLUE_C, stroke_width=4, fill_opacity=0)
        
        self.play(FadeIn(kvl_title), ShowCreation(highlighting_loop))  # ⏱️ t = 0:16.50
        self.wait(1.5)  # ⏱️ t = 0:17.50
        
        # First voltage equation
        voltage_eq1 = Tex("V = IR_1 + IR_2 + IR_3", font_size=28, color=WHITE)
        voltage_eq1[0].set_color(TEAL)
        voltage_eq1[2].set_color(RED_A)
        voltage_eq1[3:5].set_color(PURPLE)
        voltage_eq1[6].set_color(RED_A)
        voltage_eq1[7:9].set_color(PURPLE)
        voltage_eq1[10].set_color(RED_A)
        voltage_eq1[11:13].set_color(PURPLE)
        voltage_eq1.next_to(wire_bottom_horizontal,DOWN,buff=0.2)
        
        self.play(FadeInByLetter(voltage_eq1))  # ⏱️ t = 0:19.00
        self.wait(4.5)  # ⏱️ t = 0:20.00
        
        # Factorized equation
        voltage_eq2 = Tex("V = I(R_1 + R_2 + R_3)", font_size=28, color=WHITE)
        voltage_eq2[0].set_color(TEAL)
        voltage_eq2[2].set_color(RED_A)
        voltage_eq2[4:6].set_color(PURPLE)
        voltage_eq2[7:9].set_color(PURPLE)
        voltage_eq2[10:12].set_color(PURPLE)
        voltage_eq2.next_to(wire_bottom_horizontal,DOWN,buff=0.2)
        
        self.play(ReplacementTransform(voltage_eq1, voltage_eq2))  # ⏱️ t = 0:24.50
        self.wait(4)  # ⏱️ t = 0:25.50
        
        # === PART 5: SHIFT TO LEFT AND CREATE EQUIVALENT CIRCUIT ===
        
        # Group everything to shift left
        left_group = VGroup(series_circuit, highlighting_loop, voltage_eq2)
        
        self.play(left_group.animate.shift(LEFT * 1.5))  # ⏱️ t = 0:29.50
        self.wait(0.5)  # ⏱️ t = 0:30.50
        
        # Create equivalent circuit on right
        equiv_battery = series_battery.copy()
        equiv_battery.move_to(np.array([2, 0, 0]))
        
        equiv_resistor = Rectangle(width=0.4, height=1.2, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        equiv_resistor.move_to(np.array([4, 0, 0]))
        
        # Wires for equivalent circuit
        equiv_wire_top = Line(start=np.array([2, 0.3, 0]), end=np.array([2, 1, 0]), stroke_color=ORANGE, stroke_width=4)
        equiv_wire_top2 = Line(start=np.array([2, 1, 0]), end=np.array([4, 1, 0]), stroke_color=ORANGE, stroke_width=4)
        equiv_wire_top3 = Line(start=np.array([4, 1, 0]), end=np.array([4, 0.6, 0]), stroke_color=ORANGE, stroke_width=4)
        equiv_wire_bottom = Line(start=np.array([2, -0.3, 0]), end=np.array([2, -1, 0]), stroke_color=ORANGE, stroke_width=4)
        equiv_wire_bottom2 = Line(start=np.array([2, -1, 0]), end=np.array([4, -1, 0]), stroke_color=ORANGE, stroke_width=4)
        equiv_wire_bottom3 = Line(start=np.array([4, -1, 0]), end=np.array([4, -0.6, 0]), stroke_color=ORANGE, stroke_width=4)
        
        equiv_wires = VGroup(equiv_wire_top, equiv_wire_top2, equiv_wire_top3,
                            equiv_wire_bottom, equiv_wire_bottom2, equiv_wire_bottom3)
        
        # Labels for equivalent circuit
        equiv_v_label = Tex("V", font_size=24).set_color(TEAL)
        equiv_v_label.next_to(equiv_battery, RIGHT, buff=0.3)
        battery_plus2 = TexText("+", font_size=16).set_color(RED)
        battery_plus2.next_to(equiv_battery, UP, buff=0.1).shift(0.3*RIGHT)
        battery_minus2 = TexText("-", font_size=16).set_color(BLUE)
        battery_minus2.next_to(equiv_battery, DOWN, buff=0.1).shift(0.3*RIGHT)
        
        equiv_current_arrow = Arrow(start=np.array([2.5, 1, 0]), end=np.array([3.5, 1, 0]), stroke_width=3).set_color(RED_A)
        equiv_current_label = Tex("I", font_size=24).set_color(RED_A)
        equiv_current_label.next_to(equiv_current_arrow, UP)
        
        equiv_circuit = VGroup(equiv_battery, equiv_resistor, equiv_wires, battery_plus2, battery_minus2,
                              equiv_v_label, equiv_current_arrow, equiv_current_label)
        
        # Create highlighting loop for equivalent circuit
        equiv_loop_points = [
            np.array([2, 0.3, 0]), np.array([2, 1, 0]), np.array([4, 1, 0]),
            np.array([4, 0.6, 0]), np.array([4, -0.6, 0]), np.array([4, -1, 0]),
            np.array([2, -1, 0]), np.array([2, -0.3, 0])
        ]
        
        equiv_highlighting_loop = Polygon(*equiv_loop_points, stroke_color=BLUE_C, stroke_width=4, fill_opacity=0)
        
        self.play(FadeIn(equiv_circuit), ShowCreation(equiv_highlighting_loop))  # ⏱️ t = 0:31.00
        self.wait(2.5)  # ⏱️ t = 0:32.00
        
        # R equation next to resistor
        r_equation = Tex(r"\text{Let } R = R_1 + R_2 + R_3", font_size=24)
        r_equation[3].set_color(PURPLE)
        r_equation[5:7].set_color(PURPLE)
        r_equation[8:10].set_color(PURPLE)
        r_equation[11:13].set_color(PURPLE)
        r_equation.next_to(equiv_resistor, RIGHT, buff=0.1)
        
        self.play(FadeInByLetter(r_equation))  # ⏱️ t = 0:34.50
        self.wait(1)  # ⏱️ t = 0:35.50
        
        # V = IR below circuit
        equiv_v_eq = Tex("V = IR", font_size=28, color=WHITE)
        equiv_v_eq[0].set_color(TEAL)
        equiv_v_eq[2].set_color(RED_A)
        equiv_v_eq[3].set_color(PURPLE)
        equiv_v_eq.next_to(voltage_eq2,RIGHT,buff=3.5)
        
        self.play(FadeInByLetter(equiv_v_eq))  # ⏱️ t = 0:36.50
        self.wait(1)  # ⏱️ t = 0:37.50
        
        # Transform to expanded form
        equiv_v_eq2 = Tex("V = I(R_1 + R_2 + R_3)", font_size=28, color=WHITE)
        equiv_v_eq2[0].set_color(TEAL)
        equiv_v_eq2[2].set_color(RED_A)
        equiv_v_eq2[4:6].set_color(PURPLE)
        equiv_v_eq2[7:9].set_color(PURPLE)
        equiv_v_eq2[10:12].set_color(PURPLE)
        equiv_v_eq2.next_to(voltage_eq2,RIGHT,buff=3.5)
        
        self.play(ReplacementTransform(equiv_v_eq, equiv_v_eq2))  # ⏱️ t = 0:38.50
        self.wait(1.5)  # ⏱️ t = 0:39.50
        
        # === PART 6: SHOW EQUIVALENCE ===
        
        # Fade out both equations and highlighting loops
        left_equation = voltage_eq2  # This is already positioned on left
        right_equation = equiv_v_eq2
        
        self.play(FadeOutByLetter(left_equation), FadeOutByLetter(right_equation), FadeOut(highlighting_loop), FadeOut(equiv_highlighting_loop))  # ⏱️ t = 0:41.00
        self.wait(0.5)  # ⏱️ t = 0:42.00
        
        # Show "Identical"
        identical_text = TexText("Identical", font_size=40).set_color_by_gradient(YELLOW,GREEN)
        identical_text.move_to(np.array([0, -2, 0]))
        
        self.play(FadeInByLetter(identical_text))  # ⏱️ t = 0:42.50
        self.wait(2)  # ⏱️ t = 0:43.50
        
        # Series rule
        series_rule = TexText("Series resistors: $R = R_1 + R_2 + ...$", font_size=32)
        series_rule.next_to(identical_text,DOWN,buff=0.3)
        series_rule[0:16].set_color(YELLOW)  # "Series resistors:"
        series_rule[16].set_color(PURPLE)
        series_rule[18:20].set_color(PURPLE)
        series_rule[21:23].set_color(PURPLE)
        # series_rule[24:26].set_color(PURPLE)
        # Yellow highlighting box
        series_highlight = Rectangle(
            width=series_rule.get_width() + 0.5,
            height=series_rule.get_height() + 0.3,
            stroke_color=YELLOW,
            stroke_width=3,
            fill_opacity=0
        )
        series_highlight.move_to(series_rule.get_center())
        
        self.play(FadeInByLetter(series_rule), ShowCreation(series_highlight))  # ⏱️ t = 0:45.50
        self.wait(4.5)  # ⏱️ t = 0:46.50
        
        # === PART 7: FADE OUT AND PREPARE PARALLEL CIRCUIT ===
        
        # Fade out everything
        everything_series = VGroup(kvl_title, series_circuit, equiv_circuit, r_equation, identical_text, series_rule, series_highlight)
        
        self.play(FadeOut(everything_series))  # ⏱️ t = 0:51.00
        self.wait(1)  # ⏱️ t = 0:52.00
        
        # === PART 8: PARALLEL CIRCUIT ===
        
        # Create battery
        par_battery = VGroup(line1.copy(), line2.copy(), line3.copy(), line4.copy(), connecting_line.copy())
        par_battery.move_to(np.array([-4, 0, 0]))
        
        # Create two vertical resistors in parallel
        par_resistor1 = Rectangle(width=0.3, height=1, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        par_resistor1.move_to(np.array([-2, 0, 0]))
        
        par_resistor2 = Rectangle(width=0.3, height=1, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        par_resistor2.move_to(np.array([0, 0, 0]))
        
        # Create parallel circuit wires
        wire_from_pos_up = Line(start=np.array([-4, 0.25, 0]), end=np.array([-4, 1.5, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_from_neg_down = Line(start=np.array([-4, -0.25, 0]), end=np.array([-4, -1.5, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_top_horizontal = Line(start=np.array([-4, 1.5, 0]), end=np.array([0, 1.5, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_bottom_horizontal = Line(start=np.array([-4, -1.5, 0]), end=np.array([0, -1.5, 0]), stroke_color=ORANGE, stroke_width=4)
        
        # Vertical connecting wires for each resistor
        wire_to_r1 = Line(start=np.array([-2, 1.5, 0]), end=np.array([-2, 0.5, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_from_r1 = Line(start=np.array([-2, -0.5, 0]), end=np.array([-2, -1.5, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_to_r2 = Line(start=np.array([0, 1.5, 0]), end=np.array([0, 0.5, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_from_r2 = Line(start=np.array([0, -0.5, 0]), end=np.array([0, -1.5, 0]), stroke_color=ORANGE, stroke_width=4)
        
        parallel_wires = VGroup(wire_from_pos_up, wire_from_neg_down, wire_top_horizontal, wire_bottom_horizontal,
                               wire_to_r1, wire_from_r1, wire_to_r2, wire_from_r2)
        
        # Resistor labels
        r1_par_label = Tex("R_1", font_size=24).set_color(PURPLE)
        r1_par_label.next_to(par_resistor1, RIGHT, buff=0.2)
        
        r2_par_label = Tex("R_2", font_size=24).set_color(PURPLE)
        r2_par_label.next_to(par_resistor2, RIGHT, buff=0.2)
        
        # Add + and - labels to battery
        par_battery_plus = TexText("+", font_size=16).set_color(RED)
        par_battery_plus.next_to(par_battery, UP, buff=0.1).shift(0.3*RIGHT)
        par_battery_minus = TexText("-", font_size=16).set_color(BLUE)
        par_battery_minus.next_to(par_battery, DOWN, buff=0.1).shift(0.3*RIGHT)
        
        # Battery label
        v_par_label = Tex("V", font_size=24).set_color(TEAL)
        v_par_label.next_to(par_battery, RIGHT, buff=0.3)
        
        parallel_circuit = VGroup(par_battery, parallel_wires, par_resistor1, par_resistor2,
                                 par_battery_plus, par_battery_minus, v_par_label, r1_par_label, r2_par_label)
        parallel_circuit.shift(LEFT * 1)
        
        self.play(DrawBorderThenFill(parallel_circuit))  # ⏱️ t = 0:53.00
        self.wait(3.5)  # ⏱️ t = 0:54.00
        
        # === PART 9: KCL FOR PARALLEL CIRCUIT ===
        
        kcl_par_title = TexText("KCL:", font_size=40, color=WHITE)
        kcl_par_title.move_to(np.array([-5, 2.5, 0]))
        
        # Junction dot
        junction_dot_par = Dot(point=np.array([-3, 1.5, 0]), color=WHITE, radius=0.08)
        
        self.play(FadeInByLetter(kcl_par_title), FadeIn(junction_dot_par))  # ⏱️ t = 0:57.50
        
        # Current arrows and labels (on wires)
        i_arrow = Arrow(start=np.array([-5, 1.5, 0]), end=np.array([-4, 1.5, 0]), stroke_width=3).set_color(RED_A)
        i_label = Tex("I", font_size=24).set_color(RED_A)
        i_label.next_to(i_arrow, UP, buff=0.1)
        
        i1_arrow = Arrow(start=np.array([-3, 1.5, 0]), end=np.array([-3, 0.5, 0]), stroke_width=3).set_color(RED_A)
        i1_label = Tex("I_1", font_size=24).set_color(RED_A)
        i1_label.next_to(i1_arrow, RIGHT, buff=0.1)
        
        i2_arrow = Arrow(start=np.array([-1, 1.5, 0]), end=np.array([-1, 0.5, 0]), stroke_width=3).set_color(RED_A)
        i2_label = Tex("I_2", font_size=24).set_color(RED_A)
        i2_label.next_to(i2_arrow, RIGHT, buff=0.1)
        
        self.play(
            DrawBorderThenFill(i_arrow), FadeIn(i_label),
            DrawBorderThenFill(i1_arrow), FadeIn(i1_label),
            DrawBorderThenFill(i2_arrow), FadeIn(i2_label)
        )  # ⏱️ t = 0:58.50
        
        # Current equation above junction
        current_eq = Tex("I = I_1 + I_2", font_size=24, color=WHITE)
        current_eq[0].set_color(RED_A)
        current_eq[2:4].set_color(RED_A)
        current_eq[5:7].set_color(RED_A)
        current_eq.next_to(junction_dot_par, UP, buff=0.1)
        current_eq_note = TexText(r"$^*$I meant to say $I = I_1 + I_2$", font_size=32, color=WHITE).shift(2.5*DOWN)
        self.play(FadeInByLetter(current_eq), FadeInByLetter(current_eq_note))  # ⏱️ t = 0:59.50
        self.wait(1)  # ⏱️ t = 1:00.50
        
        # Move equation below circuit
        current_eq_moved = Tex("I = I_1 + I_2", font_size=28, color=WHITE)
        current_eq_moved[0].set_color(RED_A)
        current_eq_moved[2:4].set_color(RED_A)
        current_eq_moved[5:7].set_color(RED_A)
        current_eq_moved.move_to(np.array([-5, -2, 0]))
        
        self.play(ReplacementTransform(current_eq, current_eq_moved),FadeOutByLetter(kcl_par_title),FadeOutByLetter(current_eq_note))  # ⏱️ t = 1:01.50
        
        # === PART 10: KVL FOR PARALLEL CIRCUIT ===
        
        # Fade out KCL, fade in KVL
        
        kvl_par_title = TexText("KVL:", font_size=40, color=WHITE)
        kvl_par_title.move_to(np.array([-5, 2.5, 0]))
        
        self.play(FadeInByLetter(kvl_par_title))  # ⏱️ t = 1:02.50
        
        # First loop (R1 path) - avoiding resistors
        loop1_points = [
            np.array([-5, 0.25, 0]), np.array([-5, 1.5, 0]), np.array([-3, 1.5, 0]),
            np.array([-3, 0.5, 0]), np.array([-3, -0.5, 0]), np.array([-3, -1.5, 0]),
            np.array([-5, -1.5, 0]), np.array([-5, -0.25, 0])
        ]
        
        loop1 = Polygon(*loop1_points, stroke_color=BLUE_C, stroke_width=4, fill_opacity=0)
        
        self.play(ShowCreation(loop1))  # ⏱️ t = 1:03.50
        
        # First voltage equation
        v_eq1 = Tex("V = I_1 R_1", font_size=28, color=WHITE)
        v_eq1[0].set_color(TEAL)
        v_eq1[2:4].set_color(RED_A)
        v_eq1[4:6].set_color(PURPLE)

        v_eq1.next_to(current_eq_moved,RIGHT,buff=1)
        
        self.play(FadeInByLetter(v_eq1))  # ⏱️ t = 1:04.50
        self.wait(0.5)  # ⏱️ t = 1:05.50
        
        # Second loop (R2 path) - avoiding resistors
        self.play(FadeOut(loop1),run_time=0.5)  # ⏱️ t = 1:06.00
        
        loop2_points = [
            np.array([-5, 0.25, 0]), np.array([-5, 1.5, 0]), np.array([-1, 1.5, 0]),
            np.array([-1, 0.5, 0]), np.array([-1, -0.5, 0]), np.array([-1, -1.5, 0]),
            np.array([-5, -1.5, 0]), np.array([-5, -0.25, 0])
        ]
        
        loop2 = Polygon(*loop2_points, stroke_color=BLUE_C, stroke_width=4, fill_opacity=0)
        
        self.play(ShowCreation(loop2))  # ⏱️ t = 1:06.50
        
        # Second voltage equation
        v_eq2 = Tex("V = I_2 R_2", font_size=28, color=WHITE)
        v_eq2[0].set_color(TEAL)
        v_eq2[2:4].set_color(RED_A)
        v_eq2[4:6].set_color(PURPLE)
        v_eq2.next_to(v_eq1,RIGHT,buff=1)
        
        self.play(FadeInByLetter(v_eq2))  # ⏱️ t = 1:07.50
        self.wait(0.5)  # ⏱️ t = 1:08.50
        
        self.play(FadeOut(loop2),run_time=0.5)  # ⏱️ t = 1:09.00
        self.wait(1.5)  # ⏱️ t = 1:09.50
        
        # === PART 11: REARRANGE EQUATIONS ===
        
        # Rearrange first equation
        i1_eq = Tex("I_1 = \\frac{V}{R_1}", font_size=28, color=WHITE)
        i1_eq.next_to(current_eq_moved,RIGHT,buff=1)
        i1_eq[0:2].set_color(RED_A)
        i1_eq[3].set_color(TEAL)
        i1_eq[5:7].set_color(PURPLE)
        self.play(ReplacementTransform(v_eq1, i1_eq))  # ⏱️ t = 1:11.00
        self.wait(1.5)  # ⏱️ t = 1:12.00
        
        # Rearrange second equation
        i2_eq = Tex("I_2 = \\frac{V}{R_2}", font_size=28, color=WHITE)
        i2_eq[0:2].set_color(RED_A)
        i2_eq[3].set_color(TEAL)
        i2_eq[5:7].set_color(PURPLE)
        i2_eq.next_to(v_eq1,RIGHT,buff=1)
        
        self.play(ReplacementTransform(v_eq2, i2_eq))  # ⏱️ t = 1:13.50
        self.wait(2.5)  # ⏱️ t = 1:14.50
        
        # Transform main current equation
        current_eq_expanded = Tex("I = \\frac{V}{R_1} + \\frac{V}{R_2}", font_size=28, color=WHITE)
        current_eq_expanded.move_to(np.array([-5, -2, 0]))
        current_eq_expanded[0].set_color(RED_A)
        current_eq_expanded[2].set_color(TEAL)
        current_eq_expanded[4:6].set_color(PURPLE)
        current_eq_expanded[7].set_color(TEAL)
        current_eq_expanded[9:11].set_color(PURPLE)
        
        self.play(ReplacementTransform(current_eq_moved, current_eq_expanded))  # ⏱️ t = 1:17.00
        self.wait(1)  # ⏱️ t = 1:18.00
        
        # Fade out individual current equations
        self.play(FadeOutByLetter(i1_eq), FadeOutByLetter(i2_eq))  # ⏱️ t = 1:19.00
        self.wait(0.5)  # ⏱️ t = 1:20.00
        
        # Move expanded equation to center
        current_eq_centered = Tex("I = \\frac{V}{R_1} + \\frac{V}{R_2}", font_size=28, color=WHITE)
        current_eq_centered.move_to(np.array([-3, -2.5, 0]))
        current_eq_centered[0].set_color(RED_A)
        current_eq_centered[2].set_color(TEAL)
        current_eq_centered[4:6].set_color(PURPLE)
        current_eq_centered[7].set_color(TEAL)
        current_eq_centered[9:11].set_color(PURPLE)
        
        self.play(ReplacementTransform(current_eq_expanded, current_eq_centered))  # ⏱️ t = 1:20.50
        self.wait(4.5)  # ⏱️ t = 1:21.50

        current_eq_centered2 = Tex("I = V\\left(\\frac{1}{R_1} + \\frac{1}{R_2}\\right)", font_size=28, color=WHITE)
        current_eq_centered2.move_to(np.array([-3, -2.5, 0]))
        current_eq_centered2[0].set_color(RED_A)
        current_eq_centered2[2].set_color(TEAL)
        current_eq_centered2[6:8].set_color(PURPLE)
        current_eq_centered2[11:13].set_color(PURPLE)
        self.play(ReplacementTransform(current_eq_centered, current_eq_centered2))  # ⏱️ t = 1:26.00
        self.wait(5)  # ⏱️ t = 1:27.00
        # Transform to final form
        final_parallel_eq = Tex("V = I\\left(\\frac{1}{\\frac{1}{R_1} + \\frac{1}{R_2}}\\right)", font_size=28, color=WHITE)
        final_parallel_eq.move_to(np.array([-3, -2.5, 0]))
        final_parallel_eq[0].set_color(TEAL)
        final_parallel_eq[2].set_color(RED_A)
        final_parallel_eq[8:10].set_color(PURPLE)
        final_parallel_eq[13:15].set_color(PURPLE)

        
        self.play(ReplacementTransform(current_eq_centered2, final_parallel_eq))  # ⏱️ t = 1:32.00
        self.wait(5.5)  # ⏱️ t = 1:33.00
        
        # === PART 12: EQUIVALENT PARALLEL CIRCUIT ===
        
        # Create equivalent circuit on right
        equiv_par_circuit = VGroup(equiv_battery, equiv_resistor, equiv_wires, battery_plus2, battery_minus2,
                        equiv_v_label, equiv_current_arrow, equiv_current_label)

        # equiv_par_circuit = equiv_circuit2.copy()
        
        # Create highlighting loop for RHS circuit
        equiv_par_loop_points = [
            np.array([2, 0.3, 0]), np.array([2, 1, 0]), np.array([4, 1, 0]),
            np.array([4, 0.6, 0]), np.array([4, -0.6, 0]), np.array([4, -1, 0]),
            np.array([2, -1, 0]), np.array([2, -0.3, 0])
        ]
        
        equiv_par_highlighting_loop = Polygon(*equiv_par_loop_points, stroke_color=YELLOW, stroke_width=4, fill_opacity=0)
        
        self.play(DrawBorderThenFill(equiv_par_circuit))#, ShowCreation(equiv_par_highlighting_loop))  # ⏱️ t = 1:38.50
        self.wait(2.5)  # ⏱️ t = 1:39.50
        
        # R equation for parallel
        r_par_equation = Tex(r"\text{Let } R = \frac{1}{\frac{1}{R_1} + \frac{1}{R_2}}", font_size=24, color=PURPLE)
        r_par_equation.next_to(equiv_par_circuit[1], RIGHT, buff=0.1)  # Next to resistor
        r_par_equation[3].set_color(PURPLE)
        r_par_equation[9:11].set_color(PURPLE)
        r_par_equation[14:16].set_color(PURPLE)

        self.play(FadeInByLetter(r_par_equation))  # ⏱️ t = 1:42.00
        self.wait(1)  # ⏱️ t = 1:43.00
        
        # V = IR below equivalent circuit
        equiv_par_v_eq = Tex("V = IR", font_size=28, color=WHITE)
        equiv_par_v_eq[0].set_color(TEAL)
        equiv_par_v_eq[2].set_color(RED_A)
        equiv_par_v_eq[3].set_color(PURPLE)
        equiv_par_v_eq.next_to(final_parallel_eq,RIGHT,buff=3.5)
        
        self.play(FadeInByLetter(equiv_par_v_eq))  # ⏱️ t = 1:44.00
        self.wait(1)  # ⏱️ t = 1:45.00
        
        # Transform to match left side
        equiv_par_v_eq2 = Tex("V = I\\left(\\frac{1}{\\frac{1}{R_1} + \\frac{1}{R_2}}\\right)", font_size=28, color=WHITE)
        equiv_par_v_eq2.next_to(final_parallel_eq,RIGHT,buff=3.5)
        equiv_par_v_eq2[0].set_color(TEAL)
        equiv_par_v_eq2[2].set_color(RED_A)
        equiv_par_v_eq2[8:10].set_color(PURPLE)
        equiv_par_v_eq2[13:15].set_color(PURPLE)
        
        self.play(ReplacementTransform(equiv_par_v_eq, equiv_par_v_eq2))  # ⏱️ t = 1:46.00
        
        # === PART 13: SHOW EQUIVALENCE ===
        
        # Fade out both equations
        
        # Show "Equivalent"
        equivalent_text = TexText("Identical", font_size=40, color=GREEN).set_color_by_gradient(YELLOW,GREEN)
        equivalent_text.move_to(np.array([0, -2, 0]))
        
        self.play(FadeInByLetter(equivalent_text))  # ⏱️ t = 1:47.00
        self.wait(1.5)  # ⏱️ t = 1:48.00
        self.play(FadeOutByLetter(final_parallel_eq), FadeOutByLetter(equiv_par_v_eq2))  # ⏱️ t = 1:49.50

        
        # Transform R equation
        r_par_simplified = Tex("\\frac{1}{R} = \\frac{1}{R_1} + \\frac{1}{R_2}", font_size=28, color=WHITE)
        r_par_simplified.move_to(r_par_equation.get_center())
        r_par_simplified[2].set_color(PURPLE)
        r_par_simplified[6:8].set_color(PURPLE)
        r_par_simplified[11:13].set_color(PURPLE)
        
        self.play(ReplacementTransform(r_par_equation, r_par_simplified))  # ⏱️ t = 1:50.50
        self.wait(3)  # ⏱️ t = 1:51.50
        
        # Parallel rule
        parallel_rule = TexText("Parallel resistors: $\\frac{1}{R} = \\frac{1}{R_1} + \\frac{1}{R_2} + ...$", font_size=32, color=WHITE)
        parallel_rule.next_to(equivalent_text, DOWN, buff=0.3)
        parallel_rule[0:18].set_color(YELLOW)  # "Parallel resistors:"
        parallel_rule[20].set_color(PURPLE)
        parallel_rule[24:26].set_color(PURPLE)
        parallel_rule[29:31].set_color(PURPLE)

        # Yellow highlighting box for parallel rule
        parallel_highlight = Rectangle(
            width=parallel_rule.get_width() + 0.5,
            height=parallel_rule.get_height() + 0.3,
            stroke_color=YELLOW,
            stroke_width=3,
            fill_opacity=0
        )
        parallel_highlight.move_to(parallel_rule.get_center())
        
        self.play(FadeInByLetter(parallel_rule), ShowCreation(parallel_highlight))  # ⏱️ t = 1:54.50
        self.wait(12)  # ⏱️ t = 1:55.50
        
        # === PART 14: FADE OUT AND SHOW SUMMARY RULES ===
        
        # Fade out everything except title
        everything_parallel = VGroup(parallel_circuit, kvl_par_title, junction_dot_par,
                                   i_arrow, i_label, i1_arrow, i1_label, i2_arrow, i2_label,
                                   equiv_par_circuit, r_par_simplified, equivalent_text,
                                   parallel_rule, parallel_highlight)
        
        self.play(FadeOut(everything_parallel))  # ⏱️ t = 2:07.50
        self.wait(1)  # ⏱️ t = 2:08.50
        
        # Show both rules side by side
        series_rule_final = TexText("Series resistors:", font_size=32, color=YELLOW)
        series_rule_final.move_to(np.array([-3, 2.5, 0]))
        
        series_eq_final = Tex("R = R_1 + R_2 + ...", font_size=28, color=WHITE)
        series_eq_final.next_to(series_rule_final, DOWN, buff=0.3)
        series_eq_final[0].set_color(PURPLE)
        series_eq_final[2:4].set_color(PURPLE)
        series_eq_final[5:7].set_color(PURPLE)
        
        parallel_rule_final = TexText("Parallel resistors:", font_size=32, color=YELLOW)
        parallel_rule_final.move_to(np.array([3, 2.5, 0]))
        
        parallel_eq_final = Tex("\\frac{1}{R} = \\frac{1}{R_1} + \\frac{1}{R_2} + ...", font_size=28, color=WHITE)
        parallel_eq_final.next_to(parallel_rule_final, DOWN, buff=0.3)
        parallel_eq_final[2].set_color(PURPLE)
        parallel_eq_final[6:8].set_color(PURPLE)
        parallel_eq_final[11:13].set_color(PURPLE)
        
        self.play(
            FadeInByLetter(series_rule_final), FadeInByLetter(series_eq_final),
            FadeInByLetter(parallel_rule_final), FadeInByLetter(parallel_eq_final)
        )  # ⏱️ t = 2:09.50
        self.wait(6)  # ⏱️ t = 2:10.50
        
        # === PART 15: COMPLEX CIRCUIT FROM PREVIOUS SCENE ===
        
        # Create the complex circuit (from Kirchhoff5)
        # Batteries
        bat1_line1 = Line(start=np.array([-0.15, -0.2, 0]), end=np.array([0.15, -0.2, 0]), stroke_width=3, color=WHITE)
        bat1_line2 = Line(start=np.array([-0.25, -0.05, 0]), end=np.array([0.25, -0.05, 0]), stroke_width=3, color=WHITE)
        bat1_line3 = Line(start=np.array([-0.15, 0.05, 0]), end=np.array([0.15, 0.05, 0]), stroke_width=3, color=WHITE)
        bat1_line4 = Line(start=np.array([-0.25, 0.2, 0]), end=np.array([0.25, 0.2, 0]), stroke_width=3, color=WHITE)
        
        battery_complex = VGroup(bat1_line1, bat1_line2, bat1_line3, bat1_line4)
        battery_complex.move_to(np.array([-4, 0, 0]))
        battery_plus3 = TexText("+", font_size=16).set_color(RED)
        battery_plus3.next_to(battery_complex, UP, buff=0.1).shift(0.3*RIGHT)
        battery_minus3 = TexText("-", font_size=16).set_color(BLUE)
        battery_minus3.next_to(battery_complex, DOWN, buff=0.1).shift(0.3*RIGHT)
        
        # Create resistors
        resistor_r1 = Rectangle(width=0.8, height=0.3, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor_r1.move_to(np.array([-3.2, 2, 0]))
        
        resistor_r2 = Rectangle(width=0.8, height=0.3, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor_r2.move_to(np.array([-1.7, 2, 0]))
        
        resistor_r3 = Rectangle(width=0.3, height=0.8, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor_r3.move_to(np.array([-1, 1, 0]))
        
        resistor_r4 = Rectangle(width=0.3, height=0.8, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor_r4.move_to(np.array([-1, -1, 0]))
        
        resistor_r5 = Rectangle(width=0.3, height=0.8, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor_r5.move_to(np.array([1, 0, 0]))
        
        resistor_r6 = Rectangle(width=0.3, height=0.8, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor_r6.move_to(np.array([3, 1, 0]))
        
        resistor_r7 = Rectangle(width=0.3, height=0.8, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor_r7.move_to(np.array([3, -1, 0]))
        
        # Create complex wiring system
        wire_top1 = Line(start=np.array([-4, 2, 0]), end=np.array([-3.6, 2, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_top2 = Line(start=np.array([-2.8, 2, 0]), end=np.array([-2.1, 2, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_top3 = Line(start=np.array([-1.3, 2, 0]), end=np.array([3, 2, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_bottom1 = Line(start=np.array([-4, -2, 0]), end=np.array([3, -2, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_bat1_up = Line(start=np.array([-4, 0.2, 0]), end=np.array([-4, 2, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_bat1_down = Line(start=np.array([-4, -0.2, 0]), end=np.array([-4, -2, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_r3_up = Line(start=np.array([-1, 1.4, 0]), end=np.array([-1, 2, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_r3_down = Line(start=np.array([-1, 0.6, 0]), end=np.array([-1, -0.6, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_r4_down = Line(start=np.array([-1, -1.4, 0]), end=np.array([-1, -2, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_r5_up = Line(start=np.array([1, 0.4, 0]), end=np.array([1, 2, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_r5_down = Line(start=np.array([1, -0.4, 0]), end=np.array([1, -2, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_r6_up = Line(start=np.array([3, 1.4, 0]), end=np.array([3, 2, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_r6_r7 = Line(start=np.array([3, 0.6, 0]), end=np.array([3, -0.6, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_r7_down = Line(start=np.array([3, -1.4, 0]), end=np.array([3, -2, 0]), stroke_color=ORANGE, stroke_width=4)
        
        complex_wires = VGroup(wire_top1, wire_top2, wire_top3, wire_bottom1,
                              wire_bat1_up, wire_bat1_down, wire_r3_up, wire_r3_down,
                              wire_r4_down, wire_r5_up, wire_r5_down, wire_r6_up,
                              wire_r6_r7, wire_r7_down, battery_plus3, battery_minus3)
        
        # Battery and resistor labels
        bat_v_label = TexText("$V$", font_size=24, color=TEAL).set_color(TEAL)
        bat_v_label.next_to(battery_complex, RIGHT, buff=0.2)
        
        r1_complex_label = TexText("$R_1$", font_size=24, color=PURPLE).set_color(PURPLE)
        r1_complex_label.next_to(resistor_r1, UP, buff=0.1)
        r2_complex_label = TexText("$R_2$", font_size=24, color=PURPLE).set_color(PURPLE)
        r2_complex_label.next_to(resistor_r2, UP, buff=0.1)
        r3_complex_label = TexText("$R_3$", font_size=24, color=PURPLE).set_color(PURPLE)
        r3_complex_label.next_to(resistor_r3, RIGHT, buff=0.1)
        r4_complex_label = TexText("$R_4$", font_size=24, color=PURPLE).set_color(PURPLE)
        r4_complex_label.next_to(resistor_r4, RIGHT, buff=0.1)
        r5_complex_label = TexText("$R_5$", font_size=24, color=PURPLE).set_color(PURPLE)
        r5_complex_label.next_to(resistor_r5, RIGHT, buff=0.1)
        r6_complex_label = TexText("$R_6$", font_size=24, color=PURPLE).set_color(PURPLE)
        r6_complex_label.next_to(resistor_r6, RIGHT, buff=0.1)
        r7_complex_label = TexText("$R_7$", font_size=24, color=PURPLE).set_color(PURPLE)
        r7_complex_label.next_to(resistor_r7, RIGHT, buff=0.1)
        
        complex_labels = VGroup(bat_v_label, r1_complex_label, r2_complex_label, r3_complex_label,
                               r4_complex_label, r5_complex_label, r6_complex_label, r7_complex_label)
        
        # Create complete complex circuit
        complete_complex = VGroup(battery_complex, resistor_r1, resistor_r2, resistor_r3, resistor_r4,
                                 resistor_r5, resistor_r6, resistor_r7, complex_wires, complex_labels)
        complete_complex#.scale(0.8)
        complete_complex.shift(1.5*DOWN)
        
        self.play(DrawBorderThenFill(complete_complex))  # ⏱️ t = 2:16.50
        self.wait(2)  # ⏱️ t = 2:17.50
        
        # === PART 16: SERIES SIMPLIFICATION ===
        
        # Highlight series rule
        series_highlight_final = Rectangle(
            width=series_eq_final.get_width() + series_rule_final.get_width(),
            height=series_rule_final.get_height() + series_eq_final.get_height() + 0.5,
            stroke_color=YELLOW,
            stroke_width=3,
            fill_opacity=0
        )
        series_highlight_final.move_to(VGroup(series_rule_final, series_eq_final).get_center())
        
        self.play(ShowCreation(series_highlight_final))  # ⏱️ t = 2:19.50
        self.wait(1)  # ⏱️ t = 2:20.50
        
        # Fade out R1 and R2, replace with R8
        r1_r2_group = VGroup(resistor_r1, resistor_r2, r1_complex_label, r2_complex_label,
                            wire_top1, wire_top2)
        
        # New combined resistor R8 (properly positioned)
        resistor_r8 = Rectangle(width=1, height=0.3, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor_r8.move_to(np.array([-2.5, 0.5, 0]))
        
        r8_label = TexText("$R_8 = R_1 + R_2$", font_size=24)
        r8_label[0:2].set_color(PURPLE)  # R_8
        r8_label[3:5].set_color(PURPLE)  # R_1
        r8_label[6:8].set_color(PURPLE)  # R_2
        r8_label.next_to(resistor_r8, UP, buff=0.1)
        
        # New wire to connect R8
        wire_r8_1 = Line(start=np.array([-4, 0.5, 0]), end=np.array([-3, 0.5, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_r8_2 = Line(start=np.array([-2, 0.5, 0]), end=np.array([-1, 0.5, 0]), stroke_color=ORANGE, stroke_width=4)

        
        self.play(
            FadeOut(r1_r2_group),
            FadeIn(resistor_r8),
            FadeInByLetter(r8_label),
            FadeIn(wire_r8_1),
            FadeIn(wire_r8_2)
        )  # ⏱️ t = 2:21.50
        self.wait(2)  # ⏱️ t = 2:22.50
        
        # Fade out R3 and R4, replace with R9
        r3_r4_group = VGroup(resistor_r3, resistor_r4, r3_complex_label, r4_complex_label,
                            wire_r3_up, wire_r3_down, wire_r4_down)
        
        # New combined resistor R9
        resistor_r9 = Rectangle(width=0.3, height=1, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor_r9.move_to(np.array([-1, -1.5, 0]))
        
        r9_label = TexText("$R_9 = R_3 + R_4$", font_size=24)
        r9_label[0:2].set_color(PURPLE)  # R_9
        r9_label[3:5].set_color(PURPLE)  # R_3
        r9_label[6:8].set_color(PURPLE)  # R_4
        r9_label.next_to(resistor_r9, RIGHT, buff=0.1)
        
        # New wires to connect R9
        wire_r9_up = Line(start=np.array([-1, 0.5, 0]), end=np.array([-1, -1, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_r9_down = Line(start=np.array([-1, -2, 0]), end=np.array([-1, -3.5, 0]), stroke_color=ORANGE, stroke_width=4)
        
        self.play(
            FadeOut(r3_r4_group),
            FadeIn(resistor_r9),
            FadeInByLetter(r9_label),
            FadeIn(wire_r9_up),
            FadeIn(wire_r9_down)
        )  # ⏱️ t = 2:24.50
        self.wait(1.5)  # ⏱️ t = 2:25.50
        
        # Fade out R6 and R7, replace with R10
        r6_r7_group = VGroup(resistor_r6, resistor_r7, r6_complex_label, r7_complex_label,
                            wire_r6_up, wire_r6_r7, wire_r7_down)
        
        # New combined resistor R10
        resistor_r10 = Rectangle(width=0.3, height=1, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor_r10.move_to(np.array([3, -1.5, 0]))
        
        r10_label = TexText("$R_{10} = R_6 + R_7$", font_size=24)
        r10_label[0:3].set_color(PURPLE)  # R_{10}
        r10_label[4:6].set_color(PURPLE)  # R_6
        r10_label[7:9].set_color(PURPLE) # R_7
        r10_label.next_to(resistor_r10, RIGHT, buff=0.1)
        
        # New wires to connect R10
        wire_r10_up = Line(start=np.array([3, 0.5, 0]), end=np.array([3, -1, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_r10_down = Line(start=np.array([3, -2, 0]), end=np.array([3, -3.5, 0]), stroke_color=ORANGE, stroke_width=4)
        
        self.play(
            FadeOut(r6_r7_group),
            FadeIn(resistor_r10),
            FadeInByLetter(r10_label),
            FadeIn(wire_r10_up),
            FadeIn(wire_r10_down)
        )  # ⏱️ t = 2:27.00
        self.wait(1)  # ⏱️ t = 2:28.00
        
        # === PART 17: MOVE EQUATIONS TO RIGHT SIDE ===
        
        # Move the three equations to right side
        equations_group = VGroup(r8_label, r9_label, r10_label)
        
        # Create new positions on right side
        r8_eq_right = TexText("$R_8 = R_1 + R_2$", font_size=24)
        r8_eq_right[0:2].set_color(PURPLE)  # R_8
        r8_eq_right[3:5].set_color(PURPLE)  # R_1
        r8_eq_right[6:8].set_color(PURPLE)  # R_2
        r8_eq_right.move_to(np.array([5.5, 1, 0]))
        
        r9_eq_right = TexText("$R_9 = R_3 + R_4$", font_size=24)
        r9_eq_right[0:2].set_color(PURPLE)  # R_9
        r9_eq_right[3:5].set_color(PURPLE)  # R_3
        r9_eq_right[6:8].set_color(PURPLE)  # R_4
        r9_eq_right.move_to(np.array([5.5, 0.5, 0]))
        
        r10_eq_right = TexText("$R_{10} = R_6 + R_7$", font_size=24)
        r10_eq_right[0:3].set_color(PURPLE)  # R_{10}
        r10_eq_right[4:6].set_color(PURPLE)  # R_6
        r10_eq_right[7:9].set_color(PURPLE) # R_7
        r10_eq_right.move_to(np.array([5.5, 0, 0]))

        r8_label_copy = TexText("$R_{8}$", font_size=24, color=PURPLE).move_to(r8_label).set_color(PURPLE)
        r9_label_copy = TexText("$R_{9}$", font_size=24, color=PURPLE).move_to(r9_label).shift(0.5*LEFT).set_color(PURPLE)
        r10_label_copy = TexText("$R_{10}$", font_size=24, color=PURPLE).move_to(r10_label).shift(0.5*LEFT).set_color(PURPLE)
        
        self.play(
            ReplacementTransform(r8_label.copy(), r8_eq_right),
            ReplacementTransform(r9_label.copy(), r9_eq_right),
            ReplacementTransform(r10_label.copy(), r10_eq_right)
        )  # ⏱️ t = 2:29.00
        
        # Remove original labels
        self.play(FadeOut(VGroup(r8_label, r9_label, r10_label)), FadeIn(r8_label_copy),FadeIn(r9_label_copy),FadeIn(r10_label_copy))  # ⏱️ t = 2:30.00
        self.wait(1)  # ⏱️ t = 2:31.00
        
        # === PART 18: PARALLEL SIMPLIFICATION ===
        
        # Fade out series highlighting, highlight parallel rule
        
        parallel_highlight_final = Rectangle(
            width=parallel_eq_final.get_width() + parallel_rule_final.get_width(),
            height=parallel_rule_final.get_height() + parallel_eq_final.get_height() + 0.5,
            stroke_color=YELLOW,
            stroke_width=3,
            fill_opacity=0
        )
        parallel_highlight_final.move_to(VGroup(parallel_rule_final, parallel_eq_final).get_center())
        
        self.play(FadeOut(series_highlight_final),ShowCreation(parallel_highlight_final))  # ⏱️ t = 2:32.00
        
        # Transform three parallel resistors into one
        parallel_group = VGroup(resistor_r9, resistor_r5, resistor_r10, r5_complex_label,
                               wire_r9_up, wire_r9_down, wire_r5_up, wire_r5_down,
                               wire_r10_up, wire_r10_down, r9_label_copy, r10_label_copy)
        
        # New combined resistor R11
        resistor_r11 = Rectangle(width=0.3, height=1, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor_r11.move_to(np.array([1, -1.5, 0]))
        
        # New wires for R11
        wire_r11_up = Line(start=np.array([1, 0.5, 0]), end=np.array([1, -1, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_r11_down = Line(start=np.array([1, -2, 0]), end=np.array([1, -3.5, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_up_new = Line(start=np.array([-1, 0.5, 0]), end=np.array([1, 0.5, 0]), stroke_color=ORANGE, stroke_width=4)
        wire_bottom_new = Line(start=np.array([-4, -3.5, 0]), end=np.array([1, -3.5, 0]), stroke_color=ORANGE, stroke_width=4)

        r11_label = TexText("$R_{11} = \\frac{1}{\\frac{1}{R_9} + \\frac{1}{R_5} + \\frac{1}{R_{10}}}$", font_size=32)
        r11_label[0:3].set_color(PURPLE)  # R_{11}
        r11_label[8:10].set_color(PURPLE) # R_9
        r11_label[13:15].set_color(PURPLE) # R_5
        r11_label[18:21].set_color(PURPLE) # R_{10}
        r11_label.next_to(resistor_r11, RIGHT, buff=0.2)


        # Move R11 equation to right side
        r11_eq_right = TexText("$R_{11} = \\frac{1}{\\frac{1}{R_9} + \\frac{1}{R_5} + \\frac{1}{R_{10}}}$", font_size=28)
        r11_eq_right[0:3].set_color(PURPLE)  # R_{11}
        r11_eq_right[8:10].set_color(PURPLE) # R_9
        r11_eq_right[13:15].set_color(PURPLE) # R_5
        r11_eq_right[18:21].set_color(PURPLE) # R_{10}
        r11_eq_right.move_to(np.array([5.5, -0.5, 0]))
        
        
        self.play(
            FadeOut(parallel_group),
            FadeIn(resistor_r11),
            FadeIn(wire_r11_up),
            FadeIn(wire_r11_down),
            FadeIn(r11_label),
            FadeIn(wire_up_new),
            FadeIn(wire_bottom_new),
            FadeOut(wire_top3),
            FadeOut(wire_bottom1)
        )  # ⏱️ t = 2:33.00
        self.wait(2.5)  # ⏱️ t = 2:34.00
        self.play(
            ReplacementTransform(r11_label.copy(), r11_eq_right),
            FadeOut(r11_label)
        )  # ⏱️ t = 2:36.50
        self.wait(1)  # ⏱️ t = 2:37.50
        # === PART 19: FINAL SERIES COMBINATION ===
        
        # Unhighlight parallel, rehighlight series
        self.play(FadeOut(parallel_highlight_final))  # ⏱️ t = 2:38.50
        self.play(ShowCreation(series_highlight_final))  # ⏱️ t = 2:39.50
        self.wait(1.5)  # ⏱️ t = 2:40.50


        
        # Transform circuit to final single resistor
        remaining_circuit = VGroup(resistor_r8, resistor_r11, r8_label_copy,
                                  wire_r8_1, wire_r8_2,
                                  wire_r11_up, wire_r11_down)
        
        # Final circuit with one resistor
        final_resistor = Rectangle(width=0.5, height=1.5, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        final_resistor.move_to(np.array([1, -1.5, 0]))
        
        final_wire_top = Line(start=np.array([-4, 0.5, 0]), end=np.array([1, 0.5, 0]), stroke_color=ORANGE, stroke_width=4)
        final_wire_top2 = Line(start=np.array([1, 0.5, 0]), end=np.array([1, -0.75, 0]), stroke_color=ORANGE, stroke_width=4)
        final_wire_bottom = Line(start=np.array([-4, -3.5, 0]), end=np.array([1, -3.5, 0]), stroke_color=ORANGE, stroke_width=4)
        final_wire_bottom2 = Line(start=np.array([1, -3.5, 0]), end=np.array([1, -2.25, 0]), stroke_color=ORANGE, stroke_width=4)
        
        final_wires = VGroup(final_wire_top, final_wire_top2, final_wire_bottom, final_wire_bottom2)
        
        final_r_label = TexText("$R = R_8 + R_{11}$", font_size=28)
        final_r_label[0].set_color(PURPLE)  # R
        final_r_label[2:4].set_color(PURPLE)  # R_8
        final_r_label[5:9].set_color(PURPLE)  # R_{11}
        final_r_label.next_to(final_resistor, RIGHT, buff=0.3)
        
        final_circuit_group = VGroup(final_resistor, final_wires)
        
        self.play(
            FadeOut(remaining_circuit),
            FadeIn(final_circuit_group),
            FadeInByLetter(final_r_label)
        )  # ⏱️ t = 2:42.00
        self.wait(3.5)  # ⏱️ t = 2:43.00
        
        # === PART 20: FINAL EQUATIONS ===
        
        # Combine all equations into final expression
        # Calculate the final expression: R = (R1+R2) + 1/(1/(R3+R4) + 1/R5 + 1/(R6+R7))
        final_expanded = TexText(
            "$R = (R_1 + R_2) + \\frac{1}{\\frac{1}{R_3 + R_4} + \\frac{1}{R_5} + \\frac{1}{R_6 + R_7}}$",
            font_size=32
        )
        # Color all R subscripts
        final_expanded[0].set_color(PURPLE)  # R
        final_expanded[3:5].set_color(PURPLE)  # R_1
        final_expanded[6:8].set_color(PURPLE)  # R_2
        final_expanded[14:16].set_color(PURPLE)  # R_3
        final_expanded[17:19].set_color(PURPLE)  # R_4
        final_expanded[22:24].set_color(PURPLE)  # R_5
        final_expanded[27:29].set_color(PURPLE)  # R_6
        final_expanded[30:32].set_color(PURPLE)  # R_7
        final_expanded.move_to(np.array([4.5, -1.5, 0]))
        
        
        # Add V = IR
        v_ir_eq = Tex("V = IR", font_size=32).set_color(WHITE)
        v_ir_eq[0].set_color(TEAL)  # V
        v_ir_eq[2].set_color(RED_A)  # I
        v_ir_eq[3].set_color(PURPLE)  # R
        v_ir_eq.next_to(final_expanded,DOWN,buff=0.5)
        
        self.play(FadeInByLetter(v_ir_eq))  # ⏱️ t = 2:46.50
        self.wait(5.5)  # ⏱️ t = 2:47.50
        self.play(ReplacementTransform(final_r_label, final_expanded))  # ⏱️ t = 2:53.00
        self.wait(4.5)  # ⏱️ t = 2:54.00
        self.play(FadeOutByLetter(r8_eq_right),FadeOutByLetter(r9_eq_right),FadeOutByLetter(r10_eq_right),FadeOutByLetter(r11_eq_right))  # ⏱️ t = 2:58.50

        
        # Add P = I²R
        power_eq = Tex("P = I^2 R", font_size=32).set_color(WHITE)
        power_eq[0].set_color(GREEN)  # P
        power_eq[2].set_color(RED_A)  # I
        power_eq[4].set_color(PURPLE)  # R
        power_eq.next_to(v_ir_eq,DOWN,buff=0.3)
        
        self.play(FadeInByLetter(power_eq))  # ⏱️ t = 2:59.50
        self.wait(2)  # ⏱️ t = 3:00.50
        
        # === PART 21: FINAL FADE OUT ===
        
        # Collect everything to fade out - including all remaining mobjects
        everything_final = VGroup(
            title, series_rule_final, series_eq_final, parallel_rule_final, parallel_eq_final,
            series_highlight_final, final_circuit_group, 
            final_expanded, 
            v_ir_eq, power_eq, battery_complex, bat_v_label, final_resistor, final_wires, final_r_label,
            # Include any remaining wires that might still be visible
            wire_up_new, wire_bottom_new, final_wire_top, 
            final_wire_top2, final_wire_bottom, final_wire_bottom2,
            # Include any remaining labels
            wire_bat1_down,wire_bat1_up, battery_plus3, battery_minus3
        )
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')
        self.play(UnDrawBorderThenFadeFill(everything_final, run_time=1))  # ⏱️ t = 3:02.50
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')
        self.wait(1)  # ⏱️ t = 3:03.50



class Kirchhoff7(InteractiveScene):
    def construct(self):
        # Add audio file (adjust path as needed)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_8_Kirchhoff/audio/Lecture_8_Kirchhoff_7.mp3')        
        
        # === PART 1: SUMMARY TITLE ===
        summary_title = TexText("Summary", font_size=48, color=WHITE).to_edge(UP, buff=0.5)
        summary_title.set_color_by_gradient(YELLOW, GOLD)
        
        self.play(FadeInByLetter(summary_title))  # ⏱️ t = 0:00.00
        self.wait(2)  # ⏱️ t = 0:01.00
        
        # === PART 2: SUMMARY BULLET POINTS ===
        
        # First bullet point - Kirchhoff's Current Law
        bullet1 = TexText(
            r"1. Kirchhoff's current law: Current into a junction equals current out of it", 
            font_size=36
        )
        bullet1[13:20].set_color(RED_A)   # "Current"
        bullet1[24:31].set_color(RED_A)   # "Current"
        bullet1[50:57].set_color(RED_A)   # "current"
        bullet1.next_to(summary_title, DOWN, buff=0.7).to_edge(LEFT, buff=1)
        
        self.play(FadeInByLetter(bullet1))  # ⏱️ t = 0:03.00
        self.wait(4.5)  # ⏱️ t = 0:04.00
        
        # Second bullet point - Kirchhoff's Voltage Law
        bullet2 = TexText(
            r"2. Kirchhoff's voltage law: Sum of voltage gains and drops in a closed loop = 0", 
            font_size=36
        )
        bullet2[29:36].set_color(TEAL)    # "voltage"
        bullet2[13:20].set_color(TEAL)    # "voltage"
        bullet2.next_to(bullet1, DOWN, buff=0.4).align_to(bullet1, LEFT)
        
        self.play(FadeInByLetter(bullet2))  # ⏱️ t = 0:08.50
        self.wait(7)  # ⏱️ t = 0:09.50
        
        # Third bullet point - Any DC circuit method
        bullet3 = TexText(
            r"3. Any DC circuit can be solved using this 5-step method:", 
            font_size=36
        )
        bullet3.next_to(bullet2, DOWN, buff=0.4).align_to(bullet1, LEFT)
        
        self.play(FadeInByLetter(bullet3))  # ⏱️ t = 0:16.50
        self.wait(5.5)  # ⏱️ t = 0:17.50
        
        # Sub-steps for the 5-step method (indented and smaller)
        step_i = TexText(
            r"(i) Label currents on each circuit segment, guess directions", 
            font_size=28
        )
        step_i[8:16].set_color(RED_A)    # "currents"
        step_i.next_to(bullet3, DOWN, buff=0.2).shift(0.5*RIGHT)
        
        step_ii = TexText(
            r"(ii) Apply KCL to each junction", 
            font_size=28
        )
        step_ii.next_to(step_i, DOWN, buff=0.15).align_to(step_i, LEFT)
        
        step_iii = TexText(
            r"(iii) Apply KVL to each closed loop", 
            font_size=28
        )
        step_iii.next_to(step_ii, DOWN, buff=0.15).align_to(step_i, LEFT)
        
        step_iv = TexText(
            r"(iv) Solve system of equations for all currents", 
            font_size=28
        )
        step_iv[32:40].set_color(RED_A)   # "currents"
        step_iv.next_to(step_iii, DOWN, buff=0.15).align_to(step_i, LEFT)
        
        step_v = TexText(
            r"(v) Calculate power: $P_{\text{battery}} = IV$, $P_{\text{resistor}} = I^2R$", 
            font_size=28
        )
        step_v[18:26].set_color(GREEN)       # "P" in P_battery
        step_v[27].set_color(RED_A)       # "I" in IV
        step_v[28].set_color(TEAL)        # "V" in IV
        step_v[30:39].set_color(GREEN)       # "P" in P_resistor
        step_v[40].set_color(RED_A)
        step_v[42].set_color(PURPLE)
        step_v.next_to(step_iv, DOWN, buff=0.15).align_to(step_i, LEFT)
        
        self.play(FadeInByLetter(step_i),run_time=0.5)  # ⏱️ t = 0:23.00
        self.wait(0.5)  # ⏱️ t = 0:23.50
        self.play(FadeInByLetter(step_ii),run_time=0.5)  # ⏱️ t = 0:24.00
        self.wait(0.5)  # ⏱️ t = 0:24.50
        self.play(FadeInByLetter(step_iii),run_time=0.5)  # ⏱️ t = 0:25.00
        self.wait(0.5)  # ⏱️ t = 0:25.50
        self.play(FadeInByLetter(step_iv),run_time=0.5)  # ⏱️ t = 0:26.00
        self.wait(0.5)  # ⏱️ t = 0:26.50
        self.play(FadeInByLetter(step_v),run_time=0.5)  # ⏱️ t = 0:27.00
        self.wait(1)  # ⏱️ t = 0:27.50
        
        # Fourth bullet point - Shortcut equations
        bullet4 = TexText(
            r"4. Shortcuts: $R_{\text{series}} = R_1 + R_2 + ... \quad$, $\frac{1}{R_{\text{parallel}}} = \frac{1}{R_1} + \frac{1}{R_2} + ...$", 
            font_size=36
        )
        bullet4[12:19].set_color(PURPLE)     # "R" in R_series
        bullet4[20:22].set_color(PURPLE)     # "R" in R_1
        bullet4[23:25].set_color(PURPLE)     # "R" in R_2
        bullet4[32:41].set_color(PURPLE)     # "R" in R_parallel
        bullet4[44:46].set_color(PURPLE)     # "R" in first R_1
        bullet4[49:51].set_color(PURPLE)     # "R" in first R_2
        bullet4.next_to(step_v, DOWN, buff=0.5).align_to(bullet1, LEFT)
        
        self.play(FadeInByLetter(bullet4))  # ⏱️ t = 0:28.50
        self.wait(11.5)  # ⏱️ t = 0:29.50
        
        # === PART 3: CREATE OVERLAY ===
        overlay = Rectangle(
            width=10, height=6,
            fill_color='#111111',
            fill_opacity=0.95,
            stroke_color=WHITE,
            stroke_width=3
        ).move_to(ORIGIN)
        
        self.play(DrawBorderThenFill(overlay))  # ⏱️ t = 0:41.00
        self.wait(0.5)  # ⏱️ t = 0:42.00
        
        # Next lecture title
        next_lecture_label = TexText(r"Next lecture:", font_size=36)
        next_lecture_label.set_color_by_gradient(YELLOW, GOLD)
        next_lecture_label.move_to(np.array([0, 2.5, 0]))
        
        # self.play(FadeInByLetter(next_lecture_label))
        self.wait(1.5)  # ⏱️ t = 0:42.50
        
        # === PART 4: SIMPLE CIRCUIT WITH BATTERY AND RESISTOR ===
        
        # Create battery (vertical)
        line1 = Line(start=np.array([-0.25, -0.25, 0]), end=np.array([0.25, -0.25, 0]), stroke_width=3, color=WHITE)
        line2 = Line(start=np.array([-0.4, -0.1, 0]), end=np.array([0.4, -0.1, 0]), stroke_width=3, color=WHITE)
        line3 = Line(start=np.array([-0.25, 0.1, 0]), end=np.array([0.25, 0.1, 0]), stroke_width=3, color=WHITE)
        line4 = Line(start=np.array([-0.4, 0.25, 0]), end=np.array([0.4, 0.25, 0]), stroke_width=3, color=WHITE)
        
        battery = VGroup(line1, line2, line3, line4)
        battery.move_to(np.array([-3, 0, 0]))
        
        # Create resistor (vertical)
        resistor = Rectangle(width=0.3, height=0.8, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        resistor.move_to(np.array([3, 0, 0]))
        
        # Create connecting wires
        wire_top_from_battery = Line(
            start=np.array([-3, 0.25, 0]),
            end=np.array([-3, 1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_bottom_from_battery = Line(
            start=np.array([-3, -0.25, 0]),
            end=np.array([-3, -1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_top_horizontal = Line(
            start=np.array([-3, 1.5, 0]),
            end=np.array([3, 1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        wire_bottom_horizontal = Line(
            start=np.array([-3, -1.5, 0]),
            end=np.array([3, -1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        # wire_right_top = Line(
        #     start=np.array([0, 0.4, 0]),
        #     end=np.array([0, 1.5, 0]),
        #     stroke_color=ORANGE,
        #     stroke_width=4
        # )
        
        # wire_right_bottom = Line(
        #     start=np.array([0, -0.4, 0]),
        #     end=np.array([0, -1.5, 0]),
        #     stroke_color=ORANGE,
        #     stroke_width=4
        # )
        
        wire_final_right = Line(
            start=np.array([3, 1.5, 0]),
            end=np.array([3, 0.4, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )

        wire_final_right2 = Line(
            start=np.array([3, -0.4, 0]),
            end=np.array([3, -1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        circuit_wires = VGroup(wire_top_from_battery, wire_bottom_from_battery, 
                              wire_top_horizontal, wire_bottom_horizontal,
                              wire_final_right, wire_final_right2)
        
        # Add + and - signs to battery
        circuit_plus = TexText("+", font_size=16).set_color(RED)
        circuit_plus.next_to(line4, UP, buff=0.1).shift(0.12*RIGHT)
        
        circuit_minus = TexText(r"$-$", font_size=16).set_color(BLUE)
        circuit_minus.next_to(line1, DOWN, buff=0.1).shift(0.12*RIGHT)
        
        # Resistor label
        r_label = TexText("$R$", font_size=24, color=PURPLE).set_color(PURPLE)
        r_label.next_to(resistor, RIGHT, buff=0.2)
        
        # Fade in the circuit
        self.play(
            FadeIn(battery),
            FadeIn(resistor),
            FadeIn(circuit_wires),
            FadeIn(circuit_plus),
            FadeIn(circuit_minus),
            FadeInByLetter(r_label)
        )  # ⏱️ t = 0:44.00
        self.wait(3)  # ⏱️ t = 0:45.00
        
        # === PART 5: RESISTANCE TEXT ===
        resistance_text = TexText("Resistance: fundamental property of conductors", font_size=32, color=WHITE)
        resistance_text.move_to(np.array([0, -2, 0]))
        resistance_text[0:10].set_color(PURPLE)
        
        self.play(FadeInByLetter(resistance_text))  # ⏱️ t = 0:48.00
        self.wait(2)  # ⏱️ t = 0:49.00
        
        # Add superconductors exception
        superconductor_text = TexText("(besides superconductors)", font_size=28, color=GREY)
        superconductor_text.next_to(resistance_text, DOWN, buff=0.1)
        
        self.play(FadeInByLetter(superconductor_text))  # ⏱️ t = 0:51.00
        self.wait(2)  # ⏱️ t = 0:52.00
        
        # === PART 6: FADE OUT AND INTRODUCE CAPACITANCE/INDUCTANCE ===
        self.wait(6)  # ⏱️ t = 0:55.00
        
        # New text about other properties
        other_properties_text = TexText("But there is also capacitance and inductance...", font_size=32, color=WHITE)
        other_properties_text.move_to(np.array([0, 2, 0]))
        self.play(FadeOutByLetter(resistance_text), FadeOutByLetter(superconductor_text))  # ⏱️ t = 0:54.00

        self.play(FadeInByLetter(other_properties_text))  # ⏱️ t = 1:01.00
        self.wait(19)  # ⏱️ t = 1:02.00
        
        # === PART 7: TRANSFORM TO CAPACITOR ===
        
        # Create capacitor symbol (two vertical lines with smaller gap) - centered on top wire
        cap_line1 = Line(start=np.array([-0.1, 1.7, 0]), end=np.array([-0.1, 1.3, 0]), stroke_width=4, color=WHITE)
        cap_line2 = Line(start=np.array([0.1, 1.7, 0]), end=np.array([0.1, 1.3, 0]), stroke_width=4, color=WHITE)
        capacitor_symbol = VGroup(cap_line1, cap_line2)
        capacitor_symbol.move_to(np.array([0, 1.5, 0]))
        
        # New wire segments for capacitor circuit (replacing top horizontal wire)
        new_wire_left_to_cap = Line(
            start=np.array([-3, 1.5, 0]),
            end=np.array([-0.1, 1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        new_wire_right_from_cap = Line(
            start=np.array([0.1, 1.5, 0]),
            end=np.array([3, 1.5, 0]),
            stroke_color=ORANGE,
            stroke_width=4
        )
        
        # Capacitor label
        capacitor_label = TexText("Capacitor", font_size=24, color=WHITE)
        capacitor_label.next_to(capacitor_symbol, DOWN, buff=0.2).set_color_by_gradient(PINK,YELLOW)
        
        # Transform top horizontal wire to capacitor circuit
        self.play(
            ReplacementTransform(wire_top_horizontal, VGroup(new_wire_left_to_cap, new_wire_right_from_cap)),
            FadeIn(capacitor_symbol),
            FadeIn(capacitor_label)
        )  # ⏱️ t = 1:21.00
        self.wait(1)  # ⏱️ t = 1:22.00
        
        # === PART 8: TRANSFORM TITLE TO CAPACITORS ===
        capacitor_title = TexText(r"Next lecture: Capacitors", font_size=36)
        capacitor_title.set_color_by_gradient(YELLOW, GOLD)
        capacitor_title.move_to(next_lecture_label.get_center())
        
        self.play(FadeInByLetter(capacitor_title))  # ⏱️ t = 1:23.00
        self.wait(10)  # ⏱️ t = 1:24.00
        
        # === PART 9: FINAL DESCRIPTION TEXT ===
        final_text = TexText(
            "We'll discuss the physics behind them, how they control \\\\the current, and the clever devices we can make from them.", 
            font_size=30, 
            color=WHITE
        )
        final_text[50:57].set_color(RED_A)   # "current"
        final_text.move_to(np.array([0, -2, 0]))
        
        # Transform other_properties_text to final_text
        self.play(ReplacementTransform(other_properties_text, final_text))  # ⏱️ t = 1:34.00
        self.wait(6)  # ⏱️ t = 1:35.00
        
        # === PART 10: FINAL FADE OUT ===
        
        # Collect all overlay objects
        overlay_objects = [
            battery, resistor, capacitor_symbol, circuit_wires, 
            new_wire_left_to_cap, new_wire_right_from_cap,
            circuit_plus, circuit_minus, r_label, capacitor_label, final_text,
            wire_final_right, wire_final_right2
        ]
        
        # Fade out overlay and its contents
        self.play(
            *[UnDrawBorderThenFadeFill(obj, run_time=1) for obj in overlay_objects],
            UnDrawBorderThenFadeFill(overlay, run_time=1),
            UnDrawBorderThenFadeFill(capacitor_title, run_time=1),
            run_time=1
        )  # ⏱️ t = 1:41.00
        
        # Fade out summary bullet points
        summary_objects = [bullet1, bullet2, bullet3, step_i, step_ii, step_iii, step_iv, step_v, bullet4, summary_title]
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.play(
            *[UnDrawBorderThenFadeFill(obj, run_time=1) for obj in summary_objects],
            run_time=1
        )  # ⏱️ t = 1:42.00
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.wait(1)  # ⏱️ t = 1:43.00

class KirchhoffThumbnail(InteractiveScene):
    def construct(self):
        # === TITLE ===
        title = TexText("Kirchhoff's Laws", font_size=200)
        # title.set_color_by_gradient(YELLOW, GREEN)
        title.to_edge(UP, buff=0.3)
        title.set_z_index(30)
        
        # === HELPER FUNCTIONS FOR GLOWING ELEMENTS ===
        def create_glowing_battery(scale=1.0):
            """Create a glowing battery symbol"""
            line1 = Line(start=np.array([-0.3, -0.3, 0]), end=np.array([0.3, -0.3, 0]), 
                        stroke_width=4*scale, color=WHITE)
            line2 = Line(start=np.array([-0.5, -0.1, 0]), end=np.array([0.5, -0.1, 0]), 
                        stroke_width=4*scale, color=WHITE)
            line3 = Line(start=np.array([-0.3, 0.1, 0]), end=np.array([0.3, 0.1, 0]), 
                        stroke_width=4*scale, color=WHITE)
            line4 = Line(start=np.array([-0.5, 0.3, 0]), end=np.array([0.5, 0.3, 0]), 
                        stroke_width=4*scale, color=WHITE)
            connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), 
                                  stroke_width=3*scale, color=WHITE)
            
            # Teal glow layers
            glow_layers = []
            for i in range(3):
                glow_width = (8 + i * 6) * scale
                glow_opacity = 0.6 - i * 0.15
                
                glow_line1 = Line(start=np.array([-0.3, -0.3, 0]), end=np.array([0.3, -0.3, 0]), 
                                 stroke_width=glow_width, color=TEAL, stroke_opacity=glow_opacity)
                glow_line2 = Line(start=np.array([-0.5, -0.1, 0]), end=np.array([0.5, -0.1, 0]), 
                                 stroke_width=glow_width, color=TEAL, stroke_opacity=glow_opacity)
                glow_line3 = Line(start=np.array([-0.3, 0.1, 0]), end=np.array([0.3, 0.1, 0]), 
                                 stroke_width=glow_width, color=TEAL, stroke_opacity=glow_opacity)
                glow_line4 = Line(start=np.array([-0.5, 0.3, 0]), end=np.array([0.5, 0.3, 0]), 
                                 stroke_width=glow_width, color=TEAL, stroke_opacity=glow_opacity)
                glow_connecting = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), 
                                      stroke_width=(glow_width-1), color=TEAL, stroke_opacity=glow_opacity)
                
                glow_layer = VGroup(glow_line1, glow_line2, glow_line3, glow_line4, glow_connecting)
                glow_layer.set_z_index(10 - i)
                glow_layers.append(glow_layer)
            
            main_battery = VGroup(line1, line2, line3, line4, connecting_line)
            main_battery.set_z_index(15)
            
            return VGroup(*glow_layers, main_battery)
        
        def create_glowing_resistor(width=0.8, height=0.3, scale=1.0):
            """Create a glowing resistor"""
            # Main resistor
            main_rect = Rectangle(width=width*scale, height=height*scale, 
                                 stroke_color=WHITE, stroke_width=3*scale, fill_opacity=0)
            main_rect.set_z_index(15)
            
            # Yellow glow layers
            glow_layers = []
            for i in range(3):
                glow_width = (6 + i * 4) * scale
                glow_opacity = 0.6 - i * 0.15
                
                glow_rect = Rectangle(width=width*scale, height=height*scale,
                                     stroke_color=YELLOW, stroke_width=glow_width,
                                     stroke_opacity=glow_opacity, fill_opacity=0)
                glow_rect.set_z_index(10 - i)
                glow_layers.append(glow_rect)
            
            return VGroup(*glow_layers, main_rect)
        
        def create_glowing_wire(start, end, color=ORANGE, scale=1.0):
            """Create a glowing wire"""
            # Main wire
            main_wire = Line(start=start, end=end, stroke_color=WHITE, stroke_width=6*scale)
            main_wire.set_z_index(15)
            
            # Glow layers
            glow_layers = []
            for i in range(3):
                glow_width = (10 + i * 6) * scale
                glow_opacity = 0.5 - i * 0.12
                
                glow_wire = Line(start=start, end=end,
                               stroke_color=color, stroke_width=glow_width,
                               stroke_opacity=glow_opacity)
                glow_wire.set_z_index(10 - i)
                glow_layers.append(glow_wire)
            
            return VGroup(*glow_layers, main_wire)
        
        # === COMPLEX CIRCUIT (LEFT SIDE) ===
        complex_scale = 1.2
        
        # Battery for complex circuit
        complex_battery = create_glowing_battery(scale=complex_scale)
        complex_battery.move_to(np.array([-6, -0.5, 0]))
        
        # Resistors for complex circuit
        resistor_r1 = create_glowing_resistor(width=0.8, height=0.3, scale=complex_scale)
        resistor_r1.move_to(np.array([-5.2, 1.5, 0]))
        
        resistor_r2 = create_glowing_resistor(width=0.8, height=0.3, scale=complex_scale)
        resistor_r2.move_to(np.array([-3.7, 1.5, 0]))
        
        resistor_r3 = create_glowing_resistor(width=0.3, height=0.8, scale=complex_scale)
        resistor_r3.move_to(np.array([-3, 0.5, 0]))
        
        resistor_r4 = create_glowing_resistor(width=0.3, height=0.8, scale=complex_scale)
        resistor_r4.move_to(np.array([-3, -1.5, 0]))
        
        resistor_r5 = create_glowing_resistor(width=0.3, height=0.8, scale=complex_scale)
        resistor_r5.move_to(np.array([-1, -0.5, 0]))
        
        resistor_r6 = create_glowing_resistor(width=0.3, height=0.8, scale=complex_scale)
        resistor_r6.move_to(np.array([1, 0.5, 0]))
        
        resistor_r7 = create_glowing_resistor(width=0.3, height=0.8, scale=complex_scale)
        resistor_r7.move_to(np.array([1, -1.5, 0]))
        
        # Wires for complex circuit
        wire_top1 = create_glowing_wire(np.array([-6, 1.5, 0]), np.array([-5.6, 1.5, 0]), scale=complex_scale)
        wire_top2 = create_glowing_wire(np.array([-4.8, 1.5, 0]), np.array([-4.1, 1.5, 0]), scale=complex_scale)
        wire_top3 = create_glowing_wire(np.array([-3.3, 1.5, 0]), np.array([1, 1.5, 0]), scale=complex_scale)
        wire_bottom1 = create_glowing_wire(np.array([-6, -2.5, 0]), np.array([1, -2.5, 0]), scale=complex_scale)
        wire_bat_up = create_glowing_wire(np.array([-6, -0.2, 0]), np.array([-6, 1.5, 0]), scale=complex_scale)
        wire_bat_down = create_glowing_wire(np.array([-6, -0.8, 0]), np.array([-6, -2.5, 0]), scale=complex_scale)
        wire_r3_up = create_glowing_wire(np.array([-3, 0.9, 0]), np.array([-3, 1.5, 0]), scale=complex_scale)
        wire_r3_down = create_glowing_wire(np.array([-3, 0.1, 0]), np.array([-3, -1.1, 0]), scale=complex_scale)
        wire_r4_down = create_glowing_wire(np.array([-3, -1.9, 0]), np.array([-3, -2.5, 0]), scale=complex_scale)
        wire_r5_up = create_glowing_wire(np.array([-1, -0.1, 0]), np.array([-1, 1.5, 0]), scale=complex_scale)
        wire_r5_down = create_glowing_wire(np.array([-1, -0.9, 0]), np.array([-1, -2.5, 0]), scale=complex_scale)
        wire_r6_up = create_glowing_wire(np.array([1, 0.9, 0]), np.array([1, 1.5, 0]), scale=complex_scale)
        wire_r6_r7 = create_glowing_wire(np.array([1, 0.1, 0]), np.array([1, -1.1, 0]), scale=complex_scale)
        wire_r7_down = create_glowing_wire(np.array([1, -1.9, 0]), np.array([1, -2.5, 0]), scale=complex_scale)
        
        complex_circuit = VGroup(
            complex_battery, resistor_r1, resistor_r2, resistor_r3, resistor_r4,
            resistor_r5, resistor_r6, resistor_r7,
            wire_top1, wire_top2, wire_top3, wire_bottom1,
            wire_bat_up, wire_bat_down, wire_r3_up, wire_r3_down,
            wire_r4_down, wire_r5_up, wire_r5_down, wire_r6_up,
            wire_r6_r7, wire_r7_down
        )
        
        # === SIMPLE CIRCUIT (RIGHT SIDE) ===
        simple_scale = 1.5
        
        # Battery for simple circuit (on left wire)
        simple_battery = create_glowing_battery(scale=simple_scale)
        simple_battery.move_to(np.array([4, -0.5, 0]))
        
        # Single resistor (on right wire)
        simple_resistor = create_glowing_resistor(width=0.4, height=1.2, scale=simple_scale)
        simple_resistor.move_to(np.array([6, -0.5, 0]))
        
        # Wires for simple circuit - rectangular layout matching series circuit
        # Top horizontal wire
        simple_wire_top = create_glowing_wire(np.array([4, -0.1, 0]), np.array([4, 1.5, 0]), scale=simple_scale)
        simple_wire_top_horiz = create_glowing_wire(np.array([4, 1.5, 0]), np.array([6, 1.5, 0]), scale=simple_scale)
        simple_wire_r_top = create_glowing_wire(np.array([6, 1.5, 0]), np.array([6, 0.4, 0]), scale=simple_scale)
        
        # Bottom horizontal wire
        simple_wire_bat_bottom = create_glowing_wire(np.array([4, -0.9, 0]), np.array([4, -2.5, 0]), scale=simple_scale)
        simple_wire_bottom_horiz = create_glowing_wire(np.array([4, -2.5, 0]), np.array([6, -2.5, 0]), scale=simple_scale)
        simple_wire_r_bottom = create_glowing_wire(np.array([6, -2.5, 0]), np.array([6, -1.4, 0]), scale=simple_scale)
        
        simple_circuit = VGroup(
            simple_battery, simple_resistor,
            simple_wire_top, simple_wire_top_horiz, simple_wire_r_top,
            simple_wire_bat_bottom, simple_wire_bottom_horiz, simple_wire_r_bottom
        )
        
        # === "IDENTICAL" TEXT ===
        identical_text = TexText("Identical", font_size=120).shift(2.5*RIGHT)
        identical_text2 = TexText("=", font_size=240).shift(2.5*RIGHT+0.5*DOWN)
        # identical_text.set_color_by_gradient(YELLOW, GREEN)
        identical_text.to_edge(DOWN, buff=0.3)
        identical_text.set_z_index(30)
        
        # === ADD EVERYTHING TO SCENE ===
        self.add(title)
        self.add(complex_circuit)
        self.add(simple_circuit)
        self.add(identical_text,identical_text2)
        
        self.wait(2)

class KirchhoffThumbnail(InteractiveScene):
    def construct(self):
        # === TITLE ===
        title = TexText("Kirchhoff's Laws", font_size=200)
        # title.set_color_by_gradient(YELLOW, GREEN)
        title.to_edge(UP, buff=0.3)
        title.set_z_index(30)
        
        # === HELPER FUNCTIONS FOR GLOWING ELEMENTS ===
        def create_glowing_battery(scale=1.0):
            """Create a glowing battery symbol"""
            line1 = Line(start=np.array([-0.3, -0.3, 0]), end=np.array([0.3, -0.3, 0]), 
                        stroke_width=4*scale, color=WHITE)
            line2 = Line(start=np.array([-0.5, -0.1, 0]), end=np.array([0.5, -0.1, 0]), 
                        stroke_width=4*scale, color=WHITE)
            line3 = Line(start=np.array([-0.3, 0.1, 0]), end=np.array([0.3, 0.1, 0]), 
                        stroke_width=4*scale, color=WHITE)
            line4 = Line(start=np.array([-0.5, 0.3, 0]), end=np.array([0.5, 0.3, 0]), 
                        stroke_width=4*scale, color=WHITE)
            connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), 
                                  stroke_width=3*scale, color=WHITE)
            
            # Teal glow layers
            glow_layers = []
            for i in range(3):
                glow_width = (8 + i * 6) * scale
                glow_opacity = 0.6 - i * 0.15
                
                glow_line1 = Line(start=np.array([-0.3, -0.3, 0]), end=np.array([0.3, -0.3, 0]), 
                                 stroke_width=glow_width, color=TEAL, stroke_opacity=glow_opacity)
                glow_line2 = Line(start=np.array([-0.5, -0.1, 0]), end=np.array([0.5, -0.1, 0]), 
                                 stroke_width=glow_width, color=TEAL, stroke_opacity=glow_opacity)
                glow_line3 = Line(start=np.array([-0.3, 0.1, 0]), end=np.array([0.3, 0.1, 0]), 
                                 stroke_width=glow_width, color=TEAL, stroke_opacity=glow_opacity)
                glow_line4 = Line(start=np.array([-0.5, 0.3, 0]), end=np.array([0.5, 0.3, 0]), 
                                 stroke_width=glow_width, color=TEAL, stroke_opacity=glow_opacity)
                glow_connecting = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), 
                                      stroke_width=(glow_width-1), color=TEAL, stroke_opacity=glow_opacity)
                
                glow_layer = VGroup(glow_line1, glow_line2, glow_line3, glow_line4, glow_connecting)
                glow_layer.set_z_index(10 - i)
                glow_layers.append(glow_layer)
            
            main_battery = VGroup(line1, line2, line3, line4, connecting_line)
            main_battery.set_z_index(15)
            
            return VGroup(*glow_layers, main_battery)
        
        def create_glowing_resistor(width=0.8, height=0.3, scale=1.0):
            """Create a glowing resistor"""
            # Main resistor
            main_rect = Rectangle(width=width*scale, height=height*scale, 
                                 stroke_color=WHITE, stroke_width=3*scale, fill_opacity=0)
            main_rect.set_z_index(15)
            
            # Yellow glow layers
            glow_layers = []
            for i in range(3):
                glow_width = (6 + i * 4) * scale
                glow_opacity = 0.6 - i * 0.15
                
                glow_rect = Rectangle(width=width*scale, height=height*scale,
                                     stroke_color=YELLOW, stroke_width=glow_width,
                                     stroke_opacity=glow_opacity, fill_opacity=0)
                glow_rect.set_z_index(10 - i)
                glow_layers.append(glow_rect)
            
            return VGroup(*glow_layers, main_rect)
        
        def create_glowing_wire(start, end, color=ORANGE, scale=1.0):
            """Create a glowing wire"""
            # Main wire
            main_wire = Line(start=start, end=end, stroke_color=WHITE, stroke_width=6*scale)
            main_wire.set_z_index(15)
            
            # Glow layers
            glow_layers = []
            for i in range(3):
                glow_width = (10 + i * 6) * scale
                glow_opacity = 0.5 - i * 0.12
                
                glow_wire = Line(start=start, end=end,
                               stroke_color=color, stroke_width=glow_width,
                               stroke_opacity=glow_opacity)
                glow_wire.set_z_index(10 - i)
                glow_layers.append(glow_wire)
            
            return VGroup(*glow_layers, main_wire)
        
        # === COMPLEX CIRCUIT (LEFT SIDE) ===
        complex_scale = 1.2
        
        # Battery for complex circuit
        complex_battery = create_glowing_battery(scale=complex_scale)
        complex_battery.move_to(np.array([-6, -0.5, 0]))
        
        # Resistors for complex circuit
        resistor_r1 = create_glowing_resistor(width=0.8, height=0.3, scale=complex_scale)
        resistor_r1.move_to(np.array([-5.2, 1.5, 0]))
        
        resistor_r2 = create_glowing_resistor(width=0.8, height=0.3, scale=complex_scale)
        resistor_r2.move_to(np.array([-3.7, 1.5, 0]))
        
        resistor_r3 = create_glowing_resistor(width=0.3, height=0.8, scale=complex_scale)
        resistor_r3.move_to(np.array([-3, 0.5, 0]))
        
        resistor_r4 = create_glowing_resistor(width=0.3, height=0.8, scale=complex_scale)
        resistor_r4.move_to(np.array([-3, -1.5, 0]))
        
        resistor_r5 = create_glowing_resistor(width=0.3, height=0.8, scale=complex_scale)
        resistor_r5.move_to(np.array([-1, -0.5, 0]))
        
        resistor_r6 = create_glowing_resistor(width=0.3, height=0.8, scale=complex_scale)
        resistor_r6.move_to(np.array([1, 0.5, 0]))
        
        resistor_r7 = create_glowing_resistor(width=0.3, height=0.8, scale=complex_scale)
        resistor_r7.move_to(np.array([1, -1.5, 0]))
        
        # Wires for complex circuit
        wire_top1 = create_glowing_wire(np.array([-6, 1.5, 0]), np.array([-5.6, 1.5, 0]), scale=complex_scale)
        wire_top2 = create_glowing_wire(np.array([-4.8, 1.5, 0]), np.array([-4.1, 1.5, 0]), scale=complex_scale)
        wire_top3 = create_glowing_wire(np.array([-3.3, 1.5, 0]), np.array([1, 1.5, 0]), scale=complex_scale)
        wire_bottom1 = create_glowing_wire(np.array([-6, -2.5, 0]), np.array([1, -2.5, 0]), scale=complex_scale)
        wire_bat_up = create_glowing_wire(np.array([-6, -0.2, 0]), np.array([-6, 1.5, 0]), scale=complex_scale)
        wire_bat_down = create_glowing_wire(np.array([-6, -0.8, 0]), np.array([-6, -2.5, 0]), scale=complex_scale)
        wire_r3_up = create_glowing_wire(np.array([-3, 0.9, 0]), np.array([-3, 1.5, 0]), scale=complex_scale)
        wire_r3_down = create_glowing_wire(np.array([-3, 0.1, 0]), np.array([-3, -1.1, 0]), scale=complex_scale)
        wire_r4_down = create_glowing_wire(np.array([-3, -1.9, 0]), np.array([-3, -2.5, 0]), scale=complex_scale)
        wire_r5_up = create_glowing_wire(np.array([-1, -0.1, 0]), np.array([-1, 1.5, 0]), scale=complex_scale)
        wire_r5_down = create_glowing_wire(np.array([-1, -0.9, 0]), np.array([-1, -2.5, 0]), scale=complex_scale)
        wire_r6_up = create_glowing_wire(np.array([1, 0.9, 0]), np.array([1, 1.5, 0]), scale=complex_scale)
        wire_r6_r7 = create_glowing_wire(np.array([1, 0.1, 0]), np.array([1, -1.1, 0]), scale=complex_scale)
        wire_r7_down = create_glowing_wire(np.array([1, -1.9, 0]), np.array([1, -2.5, 0]), scale=complex_scale)
        
        complex_circuit = VGroup(
            complex_battery, resistor_r1, resistor_r2, resistor_r3, resistor_r4,
            resistor_r5, resistor_r6, resistor_r7,
            wire_top1, wire_top2, wire_top3, wire_bottom1,
            wire_bat_up, wire_bat_down, wire_r3_up, wire_r3_down,
            wire_r4_down, wire_r5_up, wire_r5_down, wire_r6_up,
            wire_r6_r7, wire_r7_down
        )
        
        # === SIMPLE CIRCUIT (RIGHT SIDE) ===
        simple_scale = 1.5
        
        # Battery for simple circuit (on left wire)
        simple_battery = create_glowing_battery(scale=simple_scale)
        simple_battery.move_to(np.array([4, -0.5, 0]))
        
        # Single resistor (on right wire)
        simple_resistor = create_glowing_resistor(width=0.4, height=1.2, scale=simple_scale)
        simple_resistor.move_to(np.array([6, -0.5, 0]))
        
        # Wires for simple circuit - rectangular layout matching series circuit
        # Top horizontal wire
        simple_wire_top = create_glowing_wire(np.array([4, -0.1, 0]), np.array([4, 1.5, 0]), scale=simple_scale)
        simple_wire_top_horiz = create_glowing_wire(np.array([4, 1.5, 0]), np.array([6, 1.5, 0]), scale=simple_scale)
        simple_wire_r_top = create_glowing_wire(np.array([6, 1.5, 0]), np.array([6, 0.4, 0]), scale=simple_scale)
        
        # Bottom horizontal wire
        simple_wire_bat_bottom = create_glowing_wire(np.array([4, -0.9, 0]), np.array([4, -2.5, 0]), scale=simple_scale)
        simple_wire_bottom_horiz = create_glowing_wire(np.array([4, -2.5, 0]), np.array([6, -2.5, 0]), scale=simple_scale)
        simple_wire_r_bottom = create_glowing_wire(np.array([6, -2.5, 0]), np.array([6, -1.4, 0]), scale=simple_scale)
        
        simple_circuit = VGroup(
            simple_battery, simple_resistor,
            simple_wire_top, simple_wire_top_horiz, simple_wire_r_top,
            simple_wire_bat_bottom, simple_wire_bottom_horiz, simple_wire_r_bottom
        )
        
        # === "IDENTICAL" TEXT ===
        identical_text = TexText("These Are Identical", font_size=120)
        identical_text2 = TexText("=", font_size=240).shift(2.5*RIGHT+0.5*DOWN)
        # identical_text.set_color_by_gradient(YELLOW, GREEN)
        identical_text.to_edge(DOWN, buff=0.3)
        identical_text.set_z_index(30)
        
        # === ADD EVERYTHING TO SCENE ===
        self.add(title)
        self.add(complex_circuit)
        self.add(simple_circuit)
        self.add(identical_text,identical_text2)
        
        self.wait(2)


class KirchhoffThumbnailV2(InteractiveScene):
    def construct(self):
        # === TITLE with more dynamic styling ===
        title = TexText("Kirchhoff's Laws", font_size=200)
        title.set_color_by_gradient(YELLOW, TEAL)
        title.to_edge(UP, buff=0.2)
        title.set_z_index(30)
        
        # Add glow to title
        title_glow = TexText("Kirchhoff's Laws", font_size=200)
        title_glow.set_color(YELLOW)
        title_glow.set_stroke(YELLOW, width=8, opacity=0.4)
        title_glow.move_to(title.get_center())
        title_glow.set_z_index(29)
        
        # === HELPER FUNCTIONS FOR GLOWING ELEMENTS ===
        def create_glowing_battery(scale=1.0):
            """Create a glowing battery symbol"""
            line1 = Line(start=np.array([-0.3, -0.3, 0]), end=np.array([0.3, -0.3, 0]), 
                        stroke_width=4*scale, color=WHITE)
            line2 = Line(start=np.array([-0.5, -0.1, 0]), end=np.array([0.5, -0.1, 0]), 
                        stroke_width=4*scale, color=WHITE)
            line3 = Line(start=np.array([-0.3, 0.1, 0]), end=np.array([0.3, 0.1, 0]), 
                        stroke_width=4*scale, color=WHITE)
            line4 = Line(start=np.array([-0.5, 0.3, 0]), end=np.array([0.5, 0.3, 0]), 
                        stroke_width=4*scale, color=WHITE)
            connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), 
                                  stroke_width=3*scale, color=WHITE)
            
            # Enhanced teal glow layers
            glow_layers = []
            for i in range(4):
                glow_width = (10 + i * 7) * scale
                glow_opacity = 0.7 - i * 0.15
                
                glow_line1 = Line(start=np.array([-0.3, -0.3, 0]), end=np.array([0.3, -0.3, 0]), 
                                 stroke_width=glow_width, color=TEAL, stroke_opacity=glow_opacity)
                glow_line2 = Line(start=np.array([-0.5, -0.1, 0]), end=np.array([0.5, -0.1, 0]), 
                                 stroke_width=glow_width, color=TEAL, stroke_opacity=glow_opacity)
                glow_line3 = Line(start=np.array([-0.3, 0.1, 0]), end=np.array([0.3, 0.1, 0]), 
                                 stroke_width=glow_width, color=TEAL, stroke_opacity=glow_opacity)
                glow_line4 = Line(start=np.array([-0.5, 0.3, 0]), end=np.array([0.5, 0.3, 0]), 
                                 stroke_width=glow_width, color=TEAL, stroke_opacity=glow_opacity)
                glow_connecting = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), 
                                      stroke_width=(glow_width-1), color=TEAL, stroke_opacity=glow_opacity)
                
                glow_layer = VGroup(glow_line1, glow_line2, glow_line3, glow_line4, glow_connecting)
                glow_layer.set_z_index(10 - i)
                glow_layers.append(glow_layer)
            
            main_battery = VGroup(line1, line2, line3, line4, connecting_line)
            main_battery.set_z_index(15)
            
            return VGroup(*glow_layers, main_battery)
        
        def create_glowing_resistor(width=0.8, height=0.3, scale=1.0):
            """Create a glowing resistor"""
            # Main resistor
            main_rect = Rectangle(width=width*scale, height=height*scale, 
                                 stroke_color=WHITE, stroke_width=3*scale, fill_opacity=0)
            main_rect.set_z_index(15)
            
            # Enhanced yellow glow layers
            glow_layers = []
            for i in range(4):
                glow_width = (7 + i * 5) * scale
                glow_opacity = 0.7 - i * 0.15
                
                glow_rect = Rectangle(width=width*scale, height=height*scale,
                                     stroke_color=YELLOW, stroke_width=glow_width,
                                     stroke_opacity=glow_opacity, fill_opacity=0)
                glow_rect.set_z_index(10 - i)
                glow_layers.append(glow_rect)
            
            return VGroup(*glow_layers, main_rect)
        
        def create_glowing_wire(start, end, color=ORANGE, scale=1.0):
            """Create a glowing wire"""
            # Main wire
            main_wire = Line(start=start, end=end, stroke_color=WHITE, stroke_width=7*scale)
            main_wire.set_z_index(15)
            
            # Enhanced glow layers
            glow_layers = []
            for i in range(4):
                glow_width = (12 + i * 7) * scale
                glow_opacity = 0.6 - i * 0.12
                
                glow_wire = Line(start=start, end=end,
                               stroke_color=color, stroke_width=glow_width,
                               stroke_opacity=glow_opacity)
                glow_wire.set_z_index(10 - i)
                glow_layers.append(glow_wire)
            
            return VGroup(*glow_layers, main_wire)
        
        # === COMPLEX CIRCUIT (LEFT SIDE) - Slightly larger ===
        complex_scale = 1.3
        
        # Battery for complex circuit
        complex_battery = create_glowing_battery(scale=complex_scale)
        complex_battery.move_to(np.array([-6, -0.5, 0]))
        
        # Resistors for complex circuit
        resistor_r1 = create_glowing_resistor(width=0.8, height=0.3, scale=complex_scale)
        resistor_r1.move_to(np.array([-5.2, 1.5, 0]))
        
        resistor_r2 = create_glowing_resistor(width=0.8, height=0.3, scale=complex_scale)
        resistor_r2.move_to(np.array([-3.7, 1.5, 0]))
        
        resistor_r3 = create_glowing_resistor(width=0.3, height=0.8, scale=complex_scale)
        resistor_r3.move_to(np.array([-3, 0.5, 0]))
        
        resistor_r4 = create_glowing_resistor(width=0.3, height=0.8, scale=complex_scale)
        resistor_r4.move_to(np.array([-3, -1.5, 0]))
        
        resistor_r5 = create_glowing_resistor(width=0.3, height=0.8, scale=complex_scale)
        resistor_r5.move_to(np.array([-1, -0.5, 0]))
        
        resistor_r6 = create_glowing_resistor(width=0.3, height=0.8, scale=complex_scale)
        resistor_r6.move_to(np.array([1, 0.5, 0]))
        
        resistor_r7 = create_glowing_resistor(width=0.3, height=0.8, scale=complex_scale)
        resistor_r7.move_to(np.array([1, -1.5, 0]))
        
        # Wires for complex circuit
        wire_top1 = create_glowing_wire(np.array([-6, 1.5, 0]), np.array([-5.6, 1.5, 0]), scale=complex_scale)
        wire_top2 = create_glowing_wire(np.array([-4.8, 1.5, 0]), np.array([-4.1, 1.5, 0]), scale=complex_scale)
        wire_top3 = create_glowing_wire(np.array([-3.3, 1.5, 0]), np.array([1, 1.5, 0]), scale=complex_scale)
        wire_bottom1 = create_glowing_wire(np.array([-6, -2.5, 0]), np.array([1, -2.5, 0]), scale=complex_scale)
        wire_bat_up = create_glowing_wire(np.array([-6, -0.2, 0]), np.array([-6, 1.5, 0]), scale=complex_scale)
        wire_bat_down = create_glowing_wire(np.array([-6, -0.8, 0]), np.array([-6, -2.5, 0]), scale=complex_scale)
        wire_r3_up = create_glowing_wire(np.array([-3, 0.9, 0]), np.array([-3, 1.5, 0]), scale=complex_scale)
        wire_r3_down = create_glowing_wire(np.array([-3, 0.1, 0]), np.array([-3, -1.1, 0]), scale=complex_scale)
        wire_r4_down = create_glowing_wire(np.array([-3, -1.9, 0]), np.array([-3, -2.5, 0]), scale=complex_scale)
        wire_r5_up = create_glowing_wire(np.array([-1, -0.1, 0]), np.array([-1, 1.5, 0]), scale=complex_scale)
        wire_r5_down = create_glowing_wire(np.array([-1, -0.9, 0]), np.array([-1, -2.5, 0]), scale=complex_scale)
        wire_r6_up = create_glowing_wire(np.array([1, 0.9, 0]), np.array([1, 1.5, 0]), scale=complex_scale)
        wire_r6_r7 = create_glowing_wire(np.array([1, 0.1, 0]), np.array([1, -1.1, 0]), scale=complex_scale)
        wire_r7_down = create_glowing_wire(np.array([1, -1.9, 0]), np.array([1, -2.5, 0]), scale=complex_scale)
        
        complex_circuit = VGroup(
            complex_battery, resistor_r1, resistor_r2, resistor_r3, resistor_r4,
            resistor_r5, resistor_r6, resistor_r7,
            wire_top1, wire_top2, wire_top3, wire_bottom1,
            wire_bat_up, wire_bat_down, wire_r3_up, wire_r3_down,
            wire_r4_down, wire_r5_up, wire_r5_down, wire_r6_up,
            wire_r6_r7, wire_r7_down
        )
        
        # === SIMPLE CIRCUIT (RIGHT SIDE) - Slightly larger ===
        simple_scale = 1.6
        
        # Battery for simple circuit (on left wire)
        simple_battery = create_glowing_battery(scale=simple_scale)
        simple_battery.move_to(np.array([4, -0.5, 0]))
        
        # Single resistor (on right wire)
        simple_resistor = create_glowing_resistor(width=0.4, height=1.2, scale=simple_scale)
        simple_resistor.move_to(np.array([6, -0.5, 0]))
        
        # Wires for simple circuit - rectangular layout matching series circuit
        # Top horizontal wire
        simple_wire_top = create_glowing_wire(np.array([4, -0.1, 0]), np.array([4, 1.5, 0]), scale=simple_scale)
        simple_wire_top_horiz = create_glowing_wire(np.array([4, 1.5, 0]), np.array([6, 1.5, 0]), scale=simple_scale)
        simple_wire_r_top = create_glowing_wire(np.array([6, 1.5, 0]), np.array([6, 0.4, 0]), scale=simple_scale)
        
        # Bottom horizontal wire
        simple_wire_bat_bottom = create_glowing_wire(np.array([4, -0.9, 0]), np.array([4, -2.5, 0]), scale=simple_scale)
        simple_wire_bottom_horiz = create_glowing_wire(np.array([4, -2.5, 0]), np.array([6, -2.5, 0]), scale=simple_scale)
        simple_wire_r_bottom = create_glowing_wire(np.array([6, -2.5, 0]), np.array([6, -1.4, 0]), scale=simple_scale)
        
        simple_circuit = VGroup(
            simple_battery, simple_resistor,
            simple_wire_top, simple_wire_top_horiz, simple_wire_r_top,
            simple_wire_bat_bottom, simple_wire_bottom_horiz, simple_wire_r_bottom
        )
        
        # === ENHANCED EQUALS SIGN with glow ===
        equals_text = TexText("=", font_size=280).move_to(np.array([2.5, -0.5, 0]))
        equals_text.set_color_by_gradient(YELLOW, GREEN)
        equals_text.set_z_index(30)
        
        # Add glow to equals sign
        equals_glow = TexText("=", font_size=280).move_to(equals_text.get_center())
        equals_glow.set_color(GREEN)
        equals_glow.set_stroke(GREEN, width=12, opacity=0.5)
        equals_glow.set_z_index(29)
        
        # === BOTTOM TEXT with more impact ===
        identical_text = TexText("THESE ARE IDENTICAL", font_size=100)
        identical_text.set_color_by_gradient(ORANGE, YELLOW)
        identical_text.to_edge(DOWN, buff=0.25)
        identical_text.set_z_index(30)
        
        # Add glow to bottom text
        identical_glow = TexText("THESE ARE IDENTICAL", font_size=100)
        identical_glow.set_color(ORANGE)
        identical_glow.set_stroke(ORANGE, width=6, opacity=0.4)
        identical_glow.move_to(identical_text.get_center())
        identical_glow.set_z_index(29)
        
        # === ADD EVERYTHING TO SCENE ===
        self.add(title_glow, title)
        self.add(complex_circuit)
        self.add(simple_circuit)
        self.add(equals_glow, equals_text)
        self.add(identical_glow, identical_text)
        
        self.wait(2)


