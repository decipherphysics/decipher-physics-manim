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
        self.play(FadeInByLetter(title_text),FadeInByLetter(subtitle_text))  # ⏱️ t = 0:00.00
        self.wait(1)  # ⏱️ t = 0:01.00
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')
        self.play(FadeOut(title_text),FadeOut(subtitle_text),FadeOut(new_path),run_time=1)  # ⏱️ t = 0:02.00



class Batteries1(InteractiveScene):
    def construct(self):
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_5_Batteries/audio/batteries1.mp3')        

        # === PART 1: TWO CHARGE SYSTEM WITH FIELD AND EQUIPOTENTIAL LINES ===
        
        # Create dipole charges
        pos_charge_pos = np.array([-2, 0, 0])
        neg_charge_pos = np.array([2, 0, 0])
        
        pos_charge = Dot(pos_charge_pos, radius=0.25, fill_color=RED_E)
        neg_charge = Dot(neg_charge_pos, radius=0.25, fill_color=BLUE_E)
        pos_label = Tex(r"+Q", font_size=28, color=WHITE).move_to(pos_charge_pos)
        neg_label = Tex(r"-Q", font_size=28, color=WHITE).move_to(neg_charge_pos)
        
        # Set z_index properly
        # pos_charge.set_z_index(10)
        # neg_charge.set_z_index(10)
        # pos_label.set_z_index(10)
        # neg_label.set_z_index(10)
        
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
            points = [start_point.copy()]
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
                
                points.append(next_point.copy())
                current_point = next_point.copy()
            
            return points
        
        def trace_backward_from_point(start_point, charges, step_size=0.04, max_steps=300):
            """Create a field line by tracing backward from a given point"""
            points = [start_point.copy()]
            current_point = start_point.copy()
            
            for step in range(max_steps):
                field = calculate_field_at_point(current_point, charges)
                
                if np.linalg.norm(field) < 0.01:
                    break
                
                field_normalized = field / np.linalg.norm(field)
                # Move backward against the field
                next_point = current_point - step_size * field_normalized
                
                if (abs(next_point[0]) > 7 or abs(next_point[1]) > 4.5):
                    break
                
                too_close = any(np.linalg.norm(next_point - charge_pos) < 0.3 
                              for charge_pos, _ in charges)
                
                if too_close and step > 5:
                    break
                
                points.append(next_point.copy())
                current_point = next_point.copy()
            
            return points
        
        def create_field_line_mobject(points, arrow_interval=40, arrow_size=0.6):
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
            levels = [-4.0, -2.0, -1.0, -0.5, -0.25, -0.125, 0.125, 0.25, 0.5, 1.0, 2.0, 4.0]
            colors_mpl = ['#0000FF', '#0080FF', '#00FFFF', '#80FF80', '#FFFF80', '#FF8000', '#FF4000', '#FF0000']
            
            contours = ax.contour(X, Y, Z, levels=levels, colors=colors_mpl)
            plt.close(fig)
            
            # Convert to Manim objects
            equipotential_group = VGroup()
            color_map = {
                -4.0: BLUE, -2.0: BLUE, -1.0: BLUE_C, -0.5: TEAL, -0.25: GREEN_C, -0.125: GREEN_C, 0.125: GREEN_C,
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
                            line.set_stroke(WHITE, width=2, opacity=0.8)
                            line.set_z_index(5)
                            equipotential_group.add(line)
            
            return equipotential_group

        recap_text = TexText(
            "Previous lecture:",
            font_size=56,
            color=GOLD
        ).shift(3*UP).set_color_by_gradient(TEAL,GREY_A)
        
        # Show the charges first
        self.play(
            FadeInByLetter(recap_text),
            DrawBorderThenFill(pos_charge),
            DrawBorderThenFill(neg_charge),
            FadeInByLetter(pos_label),
            FadeInByLetter(neg_label),
            run_time=1.5
        )  # ⏱️ t = 0:00.00
        self.wait(3)  # ⏱️ t = 0:01.50
        potential_text = TexText(
            "Electric potential",
            font_size=56,
            color=GOLD
        ).shift(3*UP)
        potential_text.set_color_by_gradient(TEAL, GREY_A)
        potential_rectangle = SurroundingRectangle(potential_text, color='#111111', fill_opacity=0.5, fill_color=BLACK, buff=0.1)
        charges = [(pos_charge_pos, 1.0), (neg_charge_pos, -1.0)]

        
        # Generate and show field lines
        field_lines = VGroup()
        
        # Positive charge outward lines
        for angle in np.linspace(0, 2*np.pi, 12, endpoint=False):
            start = pos_charge_pos + 0.35 * np.array([np.cos(angle), np.sin(angle), 0])
            line_points = create_field_line_from_point(start, charges)
            if len(line_points) > 5:
                line_with_arrows = create_field_line_mobject(line_points)
                field_lines.add(line_with_arrows)
        
        # Negative charge incoming lines (trace backward)
        for angle in np.linspace(-np.pi/3, np.pi/3, 5):
            start = neg_charge_pos + 0.35 * np.array([np.cos(angle), np.sin(angle), 0])
            line_points = trace_backward_from_point(start, charges)
            if len(line_points) > 5:
                line_with_arrows = create_field_line_mobject(line_points)
                # Reverse arrow direction for incoming lines
                if len(line_with_arrows) > 1:
                    for arrow in line_with_arrows[1]:
                        arrow.rotate(np.pi)
                field_lines.add(line_with_arrows)
        
        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in field_lines], lag_ratio=0.03),
            run_time=3
        )  # ⏱️ t = 0:04.50
        self.wait(3)  # ⏱️ t = 0:07.50

        self.play(ReplacementTransform(recap_text,potential_text))  # ⏱️ t = 0:10.50
        # Create and show equipotential lines
        self.wait(6)  # ⏱️ t = 0:11.50
        self.play(FadeOutByLetter(potential_text))  # ⏱️ t = 0:17.50

        equipotential_lines = create_equipotential_lines_dipole(charges)
        
        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in equipotential_lines], lag_ratio=0.05),
            run_time=3
        )  # ⏱️ t = 0:18.50
        self.wait(8)  # ⏱️ t = 0:21.50

        # === PART 2: TEST CHARGE MOVEMENT ===
        
        # Show positive test charge movement
        pos_test_charge = Dot(radius=0.12, fill_color=RED_D)  # Darker red
        pos_test_label = Tex(r"+", font_size=20, color=WHITE)
        pos_test_group = VGroup(pos_test_charge, pos_test_label)
        
        # Start position on a field line emanating from positive charge
        start_pos = pos_charge_pos + 0.4 * np.array([0.8, 0.45, 0])
        pos_test_group.move_to(start_pos)
        pos_test_group.set_z_index(15)
        
        self.play(FadeIn(pos_test_group))  # ⏱️ t = 0:29.50
        self.wait(2)  # ⏱️ t = 0:30.50
        
        # Calculate the actual path the positive test charge should follow
        pos_path_points = create_field_line_from_point(start_pos, charges, step_size=0.03, max_steps=200)
        if len(pos_path_points) > 10:
            # Use the full calculated path
            path_curve = VMobject()
            path_curve.set_points_as_corners(pos_path_points)
            
            self.play(
                MoveAlongPath(pos_test_group, path_curve),
                run_time=4,
                rate_func=smooth
            )  # ⏱️ t = 0:32.50
        
        self.wait(1)  # ⏱️ t = 0:36.50
        self.play(FadeOut(pos_test_group))  # ⏱️ t = 0:37.50
        
        # Show negative test charge movement (opposite direction)
        neg_test_charge = Dot(radius=0.12, fill_color=BLUE_D)  # Darker blue
        neg_test_label = Tex(r"-", font_size=20, color=WHITE)
        neg_test_group = VGroup(neg_test_charge, neg_test_label)
        
        # Start position near negative charge
        neg_start_pos = neg_charge_pos + 0.4 * np.array([-0.8, -0.45, 0])
        neg_test_group.move_to(neg_start_pos)
        neg_test_group.set_z_index(15)
        self.wait(1.5)  # ⏱️ t = 0:38.50
        self.play(FadeIn(neg_test_group))  # ⏱️ t = 0:40.00
        self.wait(1)  # ⏱️ t = 0:41.00
        
        # Calculate the actual path the negative test charge should follow (backward)
        neg_path_points = trace_backward_from_point(neg_start_pos, charges, step_size=0.03, max_steps=200)
        if len(neg_path_points) > 10:
            # Use the full calculated path
            neg_path_curve = VMobject()
            neg_path_curve.set_points_as_corners(neg_path_points)
            
            self.play(
                MoveAlongPath(neg_test_group, neg_path_curve),
                run_time=4,
                rate_func=smooth
            )  # ⏱️ t = 0:42.00
        
        self.wait(1)  # ⏱️ t = 0:46.00
        self.play(FadeOut(neg_test_group))  # ⏱️ t = 0:47.00
        self.wait(1)  # ⏱️ t = 0:48.00
        
        # === PART 3: TRANSITION QUESTION ===
        
        question_text = TexText("How do we turn this into something useful?", 
                               font_size=36, color=YELLOW)
        question_text.to_edge(UP, buff=1)
        
        question_bg = SurroundingRectangle(question_text, color='#111111', fill_opacity=0.75, buff=0.15)
        question_bg.set_z_index(18)
        question_text.set_z_index(19)
        
        self.play(FadeIn(question_bg), FadeInByLetter(question_text))  # ⏱️ t = 0:49.00
        self.wait(3)  # ⏱️ t = 0:50.00
        
        # === PART 4: CONDUCTOR OVERLAY ===
        
        # Create much darker overlay background
        overlay = RoundedRectangle(
            width=8, height=5,
            fill_color=BLACK,
            fill_opacity=0.9,  # Much darker
            stroke_width=0,
            corner_radius=0.2
        ).shift(0.3*DOWN)
        # overlay.set_z_index(20)
        
        # Use the exact conductor implementation from Lecture 1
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

        # Create material boundary that fills better
        material_boundary = RoundedRectangle(
            width=8, height=5, 
            fill_opacity=0.15, fill_color=GREY_B,
            stroke_color=GREY_A, stroke_width=3,
            corner_radius=0.2
        )
        material_boundary.move_to(ORIGIN).shift(0.3*DOWN)
        material_boundary.set_z_index(21)

        # Store material boundaries for electron movement
        material_left = material_boundary.get_left()[0] + 0.2
        material_right = material_boundary.get_right()[0] - 0.2
        material_top = material_boundary.get_top()[1] - 0.2
        material_bottom = material_boundary.get_bottom()[1] + 0.2

        # Initialize arrays for tracking particles and movement state
        electrons = []
        electron_start_positions = []
        electron_movement_enabled = [False]  # Use list for mutable reference
        conductor_mode = [True]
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
                nucleus.set_z_index(22)
                nuclei.add(nucleus)
                
                # Create electrons closer to nuclei
                for k in range(electrons_per_atom):
                    electron = create_electron()
                    # Different positions for multiple electrons, closer to nucleus
                    offset_angle = k * TAU / electrons_per_atom
                    offset = 0.2 * np.array([np.cos(offset_angle), np.sin(offset_angle), 0])
                    electron_pos = base_pos + offset
                    electron.move_to(electron_pos)
                    electron.set_z_index(22)
                    
                    electrons.append(electron)

        # Group all particles and center them better in the material
        all_atoms = Group(nuclei, *electrons)
        all_atoms.move_to(material_boundary.get_center())
        
        # Store final electron start positions after centering
        for electron in electrons:
            pos = electron.get_center()
            # Ensure positions are within material bounds
            pos[0] = max(material_left, min(material_right, pos[0]))
            pos[1] = max(material_bottom, min(material_top, pos[1]))
            electron.move_to(pos)
            # Store a copy of the position
            electron_start_positions.append(np.array([pos[0], pos[1], pos[2]]))

        # Set up continuous electron movement system exactly like Lecture 1
        def setup_electron_updaters():
            for electron in electrons:
                def create_updater(e):
                    def electron_updater(mob, dt):
                        if electron_movement_enabled[0]:
                            # Different movement based on conductor vs insulator mode
                            if conductor_mode[0]:
                                drift_strength = 0.8  # Stronger movement for conductor
                            else:
                                drift_strength = 0.3  # Subtle movement for insulator
                            
                            # Random drift
                            dx = drift_strength * dt * (random.random() - 0.5)
                            dy = drift_strength * dt * (random.random() - 0.5)
                            new_pos = mob.get_center() + np.array([dx, dy, 0])
                            
                            # Keep within material boundaries
                            if (material_left < new_pos[0] < material_right and 
                                material_bottom < new_pos[1] < material_top):
                                mob.shift(np.array([dx, dy, 0]))
                    return electron_updater
                electron.add_updater(create_updater(electron))
        
        setup_electron_updaters()

        conductor_group = Group(material_boundary, all_atoms)
        
        self.play(FadeIn(overlay))  # ⏱️ t = 0:53.00
        self.play(FadeIn(conductor_group))  # ⏱️ t = 0:54.00
        
        # Start continuous electron movement for conductors like in Lecture 1
        electron_movement_enabled[0] = True
        conductor_mode[0] = True
        self.wait(4)  # Let electrons move freely like in the original scene  # ⏱️ t = 0:55.00
        
        self.wait(12)  # ⏱️ t = 0:59.00
        
        # Remove conductor overlay
        self.play(FadeOut(conductor_group), FadeOut(overlay))  # ⏱️ t = 1:11.00
        self.wait(1)  # ⏱️ t = 1:12.00
        
        # === PART 5: WIRE WITH GRADIENT AND QUESTION MARK ===
        
        # Create wire between the charges but not touching them
        wire_start = pos_charge_pos + 0.8 * RIGHT
        wire_end = neg_charge_pos + 0.8 * LEFT
        
        # Create thicker gradient wire
        wire = Line(wire_start, wire_end, stroke_width=12).set_color('#B87333')
        # Set gradient from blue (negative) to red (positive)
        wire.set_z_index(7)
        
        # Wire caption
        wire_text = TexText("Conducting wire:", font_size=32, color=WHITE)
        wire_text.next_to(wire, UP, buff=0.5)
        wire_bg = SurroundingRectangle(wire_text, color='#111111', fill_opacity=0.75, buff=0.15)
        wire_bg.set_z_index(23)
        wire_text.set_z_index(24)
        
        self.play(DrawBorderThenFill(wire),FadeIn(wire_bg), FadeInByLetter(wire_text))  # ⏱️ t = 1:13.00
        self.wait(1)  # ⏱️ t = 1:14.00
        self.play(wire.animate.set_stroke(color=[BLUE, RED], width=12))  # ⏱️ t = 1:15.00
        
        # Fade out caption and replace with question mark
        self.play(FadeOut(wire_bg), FadeOut(wire_text))  # ⏱️ t = 1:16.00
        
        # Add question mark over the wire
        question_mark = TexText("?", font_size=80, color=YELLOW)
        question_mark.move_to(wire.get_center() + 0.5*UP)
        question_mark.set_z_index(25)
        
        # self.play(FadeIn(question_mark))
        self.wait(3)  # ⏱️ t = 1:17.00
        
        # === PART 6: LECTURE OVERVIEW ===
        
        # Create properly sized overlay for lecture topics
        lecture_title = TexText("This lecture:", font_size=32, color=WHITE)
        batteries_text = TexText("Batteries", font_size=28, color=GREEN_A).set_color_by_gradient(YELLOW,GREEN)
        current_text = TexText("Electric current", font_size=28, color=BLUE_A).set_color_by_gradient(RED_A,BLUE_A)
        
        # Arrange text vertically
        batteries_text.next_to(lecture_title, DOWN, buff=0.3)
        current_text.next_to(batteries_text, DOWN, buff=0.2)
        
        # Group all text to measure total size
        lecture_content = VGroup(lecture_title, batteries_text, current_text)
        
        # Create overlay that fits all text properly
        lecture_overlay = SurroundingRectangle(
            lecture_content, 
            color=WHITE,
            fill_color=BLACK,
            fill_opacity=0.8,
            stroke_width=2,
            buff=0.3
        )
        lecture_overlay.shift(1.5*DOWN)
        lecture_overlay.set_z_index(30)
        
        # Move text to overlay position
        lecture_content.move_to(lecture_overlay.get_center())
        lecture_title.set_z_index(31)
        batteries_text.set_z_index(31)
        current_text.set_z_index(31)
        
        self.play(FadeIn(lecture_overlay),FadeInByLetter(lecture_title))  # ⏱️ t = 1:20.00
        self.wait(1)  # ⏱️ t = 1:21.00
        self.play(FadeInByLetter(batteries_text))  # ⏱️ t = 1:22.00
        self.wait(11)  # ⏱️ t = 1:23.00
        self.play(FadeInByLetter(current_text))  # ⏱️ t = 1:34.00
        self.wait(6)  # ⏱️ t = 1:35.00
        
        # === FINAL CLEANUP ===
        
            # FadeOut(question_mark),
        self.play(
            UnDrawBorderThenFadeFill(lecture_overlay),
            UnDrawBorderThenFadeFill(lecture_title),
            UnDrawBorderThenFadeFill(batteries_text),
            UnDrawBorderThenFadeFill(current_text),
            UnDrawBorderThenFadeFill(question_text),
            UnDrawBorderThenFadeFill(question_bg),
            UnDrawBorderThenFadeFill(wire),
            LaggedStart(*[UnDrawBorderThenFadeFill(line) for line in field_lines], lag_ratio=0.02),
            UnDrawBorderThenFadeFill(equipotential_lines),
            UnDrawBorderThenFadeFill(pos_charge),
            UnDrawBorderThenFadeFill(neg_charge),
            UnDrawBorderThenFadeFill(pos_label),
            UnDrawBorderThenFadeFill(neg_label),
            run_time=2
        )  # ⏱️ t = 1:41.00
        
        self.wait(0.5)  # ⏱️ t = 1:43.00

class Batteries2(InteractiveScene):
    def construct(self):
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_5_Batteries/audio/batteries2.mp3')        

        # === PART 1: TWO CHARGE SYSTEM WITH FIELD AND EQUIPOTENTIAL LINES (FURTHER APART) ===
        
        # Create dipole charges - further apart than previous scene
        pos_charge_pos = np.array([-4.5, 0, 0])
        neg_charge_pos = np.array([4.5, 0, 0])
        
        pos_charge = Dot(pos_charge_pos, radius=0.25, fill_color=RED_E)
        neg_charge = Dot(neg_charge_pos, radius=0.25, fill_color=BLUE_E)
        pos_label = Tex(r"+Q", font_size=28, color=WHITE).move_to(pos_charge_pos)
        neg_label = Tex(r"-Q", font_size=28, color=WHITE).move_to(neg_charge_pos)
        
        # Field line calculation functions (same as before but adjusted for new positions)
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
            points = [start_point.copy()]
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
                
                points.append(next_point.copy())
                current_point = next_point.copy()
            
            return points
        
        def trace_backward_from_point(start_point, charges, step_size=0.04, max_steps=300):
            """Create a field line by tracing backward from a given point"""
            points = [start_point.copy()]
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
                
                points.append(next_point.copy())
                current_point = next_point.copy()
            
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
        
        def create_equipotential_lines_dipole(charges, resolution=200):
            """Create equipotential contours for dipole system"""
            x_range = np.linspace(-7.5, 7.5, resolution)
            y_range = np.linspace(-6, 6, resolution)
            
            X, Y = np.meshgrid(x_range, y_range)
            Z = np.zeros_like(X)
            
            for i in range(X.shape[0]):
                for j in range(X.shape[1]):
                    Z[i, j] = two_charge_potential(X[i, j], Y[i, j], charges)
            
            import matplotlib.pyplot as plt
            fig, ax = plt.subplots()
            
            levels = [-4.0, -2.0, -1.0, -0.5, -0.25, -0.125, 0.125, 0.25, 0.5, 1.0, 2.0, 4.0]
            colors_mpl = ['#0000FF', '#0080FF', '#00FFFF', '#80FF80', '#FFFF80', '#FF8000', '#FF4000', '#FF0000']
            
            contours = ax.contour(X, Y, Z, levels=levels, colors=colors_mpl)
            plt.close(fig)
            
            equipotential_group = VGroup()
            color_map = {
                -4.0: BLUE, -2.0: BLUE, -1.0: BLUE_C, -0.5: TEAL, -0.25: GREEN_C, -0.125: GREEN_C, 0.125: GREEN_C,
                0.25: GREEN_C, 0.5: YELLOW, 1.0: ORANGE, 2.0: RED, 4.0: RED
            }
            
            for level, collection in zip(levels, contours.collections):
                line_color = color_map.get(level, WHITE)
                for path in collection.get_paths():
                    vertices = path.vertices
                    if len(vertices) > 5:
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
                            line.set_stroke(WHITE, width=2, opacity=0.8)
                            line.set_z_index(5)
                            equipotential_group.add(line)
            
            return equipotential_group
        
        # Show the charges first
        self.play(
            DrawBorderThenFill(pos_charge),
            DrawBorderThenFill(neg_charge),
            FadeInByLetter(pos_label),
            FadeInByLetter(neg_label),
            run_time=1.5
        )  # ⏱️ t = 0:00.00
        # self.wait(1)
        
        # Create and show equipotential lines
        charges = [(pos_charge_pos, 1.0), (neg_charge_pos, -1.0)]
        equipotential_lines = create_equipotential_lines_dipole(charges)
        
        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in equipotential_lines], lag_ratio=0.05),
            run_time=2
        )  # ⏱️ t = 0:01.50
        # self.wait(1)
        
        # Generate and show field lines
        field_lines = VGroup()
        
        # Positive charge outward lines
        for angle in np.linspace(0, 2*np.pi, 12, endpoint=False):
            start = pos_charge_pos + 0.35 * np.array([np.cos(angle), np.sin(angle), 0])
            line_points = create_field_line_from_point(start, charges)
            if len(line_points) > 5:
                line_with_arrows = create_field_line_mobject(line_points)
                field_lines.add(line_with_arrows)
        
        # Negative charge incoming lines (trace backward)
        for angle in np.linspace(-np.pi/2, np.pi/2, 7):
            start = neg_charge_pos + 0.35 * np.array([np.cos(angle), np.sin(angle), 0])
            line_points = trace_backward_from_point(start, charges)
            if len(line_points) > 5:
                line_with_arrows = create_field_line_mobject(line_points)
                if len(line_with_arrows) > 1:
                    for arrow in line_with_arrows[1]:
                        arrow.rotate(np.pi)
                field_lines.add(line_with_arrows)
        
        self.play(
            LaggedStart(*[DrawBorderThenFill(line) for line in field_lines], lag_ratio=0.03),
            run_time=2
        )  # ⏱️ t = 0:03.50
        self.wait(0.5)  # ⏱️ t = 0:05.50
        
        # === PART 2: TEST CHARGE MOVEMENT ON CENTRAL FIELD LINE ===
        
        # Create central field line path (straight line between charges)
        central_start = pos_charge_pos + 0.4 * RIGHT
        central_end = neg_charge_pos + 0.4 * LEFT
        
        # Positive test charge movement
        pos_test_charge = Dot(radius=0.12, fill_color=RED_D)
        pos_test_label = Tex(r"+", font_size=20, color=WHITE)
        pos_test_group = VGroup(pos_test_charge, pos_test_label)
        pos_test_group.move_to(central_start)
        pos_test_group.set_z_index(15)
        
        self.play(FadeIn(pos_test_group))  # ⏱️ t = 0:06.00
        self.play(pos_test_group.animate.move_to(central_end), run_time=3, rate_func=smooth)  # ⏱️ t = 0:07.00
        
        # Negative test charge movement (opposite direction)
        neg_test_charge = Dot(radius=0.12, fill_color=BLUE_D)
        neg_test_label = Tex(r"-", font_size=20, color=WHITE)
        neg_test_group = VGroup(neg_test_charge, neg_test_label)
        neg_test_group.move_to(central_end)
        neg_test_group.set_z_index(15)
        self.play(FadeOut(pos_test_group),FadeIn(neg_test_group))  # ⏱️ t = 0:10.00

        self.play(neg_test_group.animate.move_to(central_start), run_time=3, rate_func=smooth)  # ⏱️ t = 0:11.00
        self.play(FadeOut(neg_test_group))  # ⏱️ t = 0:14.00
        self.wait(1)  # ⏱️ t = 0:15.00
        
        # === PART 3: CONDUCTING WIRE ===
        
        # Create wire between charges but not touching them
        wire_start = pos_charge_pos + 1.2 * RIGHT
        wire_end = neg_charge_pos + 1.2 * LEFT
        
        wire = Line(wire_start, wire_end, stroke_width=12, color='#B87333')
        wire.set_z_index(7)
        
        # Wire label
        wire_text = TexText("Copper wire", font_size=32, color=WHITE).set_color('#B87333')
        wire_text.next_to(wire, UP, buff=0.5)
        
        self.play(DrawBorderThenFill(wire))  # ⏱️ t = 0:16.00
        self.play(FadeInByLetter(wire_text))  # ⏱️ t = 0:17.00
        self.wait(8)  # ⏱️ t = 0:18.00
        
        # === PART 4: ATOM OVERLAY ===
        
        # Create overlay background - darker for better visibility
        overlay = Rectangle(
            width=6, height=6,
            fill_color='#111111',
            fill_opacity=0.95,  # Much darker
            stroke_color=WHITE,
            stroke_width=2
        )
        overlay.move_to(ORIGIN)
        overlay.set_z_index(20)
        
        # Atom components from the provided code
        def create_nucleus():
            nucleus_core = GlowDot(radius=0.15, color=RED_C, glow_factor=2.0)
            proton1 = GlowDot(radius=0.06, color=RED_C, glow_factor=1.5).shift(0.08*UP + 0.05*LEFT)
            proton2 = GlowDot(radius=0.06, color=RED_C, glow_factor=1.5).shift(0.08*DOWN + 0.05*RIGHT)
            proton3 = GlowDot(radius=0.06, color=RED_C, glow_factor=1.5).shift(0.05*UP + 0.08*RIGHT)
            neutron1 = GlowDot(radius=0.06, color=GREEN_C, glow_factor=1.5).shift(0.05*UP + 0.08*RIGHT)
            neutron2 = GlowDot(radius=0.06, color=GREEN_C, glow_factor=1.5).shift(0.08*DOWN + 0.05*LEFT)
            neutron3 = GlowDot(radius=0.06, color=GREEN_C, glow_factor=1.5).shift(0.05*DOWN + 0.08*LEFT)
            return Group(nucleus_core, proton1, proton2, proton3, neutron1, neutron2, neutron3)
        
        def create_electron():
            electron_dot = GlowDot(radius=0.08, color=BLUE_C, glow_factor=2.5)
            electron_symbol = TexText(r"-", font_size=16).set_color(WHITE)
            return Group(electron_dot, electron_symbol)
        
        # Create atom - larger size
        nucleus = create_nucleus()
        nucleus.move_to(ORIGIN + 0.5*UP)
        nucleus.set_z_index(25)  # Higher z_index for visibility
        
        # Create electrons with orbits - more orbits and constantly moving
        electrons = []
        orbits = []
        angle_trackers = []
        orbit_radii = [0.6, 0.9, 1.2, 1.5]
        orbit_speeds = [0.8, 0.6, 0.4, 0.3]
        
        for i, (radius, speed) in enumerate(zip(orbit_radii, orbit_speeds)):
            orbit = Circle(radius=radius, color=BLUE_A, stroke_opacity=0.6, stroke_width=2)
            orbit.move_to(nucleus.get_center())
            orbit.set_z_index(23)
            orbits.append(orbit)
            
            # Create electron with symbol
            electron = create_electron()
            electron.set_z_index(25)  # Higher z_index
            
            # Create angle tracker for continuous rotation
            angle_tracker = ValueTracker(i * PI / 2)  # Stagger initial positions
            angle_trackers.append(angle_tracker)
            
            def create_updater(track, r, electron_obj):
                def update_electron(mob, dt):
                    track.increment_value(dt * 2 * PI * speed)
                    angle = track.get_value()
                    new_x = r * np.cos(angle)
                    new_y = r * np.sin(angle)
                    electron_obj.move_to(nucleus.get_center() + np.array([new_x, new_y, 0]))
                return update_electron
            
            electron.add_updater(create_updater(angle_tracker, radius, electron))
            electrons.append(electron)
        
        atom_group = Group(nucleus, *orbits, *electrons)
        
        # Atom count text
        atom_title_text = TexText(r"Atom: protons, neutrons, electrons", font_size=32, color=WHITE).move_to(ORIGIN + 2.4*UP)
        atom_title_text.set_z_index(25)
        atom_title_text[5:12].set_color(RED_C)
        atom_title_text[13:21].set_color(GREEN_C)
        atom_title_text[22:31].set_color(BLUE_C)

        atom_text2 = TexText("$^*$in a conductor", font_size=24, color=WHITE).move_to(ORIGIN + 1.4*DOWN).set_z_index(25)

        atom_count_text = TexText(r"copper wire: $\sim10^{23}$ atoms", font_size=28, color=WHITE)
        atom_count_text[0:10].set_color('#B87333')
        atom_count_text.move_to(ORIGIN + 1.4*DOWN)
        atom_count_text.set_z_index(25)  # Higher z_index
        
        self.play(FadeIn(overlay))  # ⏱️ t = 0:26.00
        self.play(FadeInByLetter(atom_title_text))  # ⏱️ t = 0:27.00
        self.play(
            FadeIn(nucleus),
            *[DrawBorderThenFill(orbit) for orbit in orbits],
            *[FadeIn(electron) for electron in electrons]
        )  # ⏱️ t = 0:28.00
        self.wait(6)  # ⏱️ t = 0:29.00
        self.play(FadeInByLetter(atom_text2))  # ⏱️ t = 0:35.00
        self.wait(1)  # ⏱️ t = 0:36.00
        self.play(FadeOutByLetter(atom_text2))  # ⏱️ t = 0:37.00
        self.wait(1)  # ⏱️ t = 0:38.00
        self.play(FadeInByLetter(atom_count_text))  # ⏱️ t = 0:39.00
        self.wait(7)  # ⏱️ t = 0:40.00
        
        # Fade out overlay
        self.play(
            FadeOut(overlay),
            FadeOut(atom_group),
            FadeOut(atom_count_text),
            FadeOut(wire_text),
            FadeOutByLetter(atom_title_text)
        )  # ⏱️ t = 0:47.00
        self.wait(17)  # ⏱️ t = 0:48.00
        
        # === PART 5: WIRE COLOR GRADIENT ===
        
        # Change wire to gradient (red to blue, positive to negative)
        gradient_wire = Line(wire_start, wire_end, stroke_width=12)
        gradient_wire.set_stroke(color=[BLUE, RED], width=12)
        gradient_wire.set_z_index(7)
        
        self.play(Transform(wire, gradient_wire))  # ⏱️ t = 1:05.00
        self.wait(8)  # ⏱️ t = 1:06.00
        
        # === PART 6: ELECTRON BEHAVIOR OVERLAYS ===
        
        # Overlay 1: "electrons repel" at negative end
        repel_overlay = SurroundingRectangle(
            TexText("Electrons repel, \\\\ so cannot bunch up", font_size=24, color=WHITE),
            color=WHITE, fill_color=BLACK, fill_opacity=0.8, buff=0.1
        )
        repel_text = TexText("Electrons repel, \\\\ so cannot bunch up", font_size=24, color=WHITE)
        repel_text[0:9].set_color(BLUE_C)
        repel_text.move_to(repel_overlay.get_center())
        repel_group = VGroup(repel_overlay, repel_text)
        repel_group.next_to(wire_start, DOWN, buff=0.3).shift(0.5*RIGHT)
        repel_group.set_z_index(25)
        
        self.play(FadeIn(repel_group))  # ⏱️ t = 1:14.00
        self.wait(4)  # ⏱️ t = 1:15.00
        self.play(FadeOut(repel_group))  # ⏱️ t = 1:19.00
        
        # Overlay 2: "electrons attracted to positive nuclei" at positive end
        attract_text = TexText("Electrons attracted to \\\\ positive nuclei", font_size=24, color=WHITE)
        attract_overlay = SurroundingRectangle(
            attract_text, color=WHITE, fill_color=BLACK, fill_opacity=0.8, buff=0.1
        )
        attract_text[0:9].set_color(BLUE_C)
        attract_text[20:28].set_color(RED_C)
        attract_text.move_to(attract_overlay.get_center())
        attract_group = VGroup(attract_overlay, attract_text)
        attract_group.next_to(wire_end, DOWN, buff=0.3).shift(0.5*LEFT)
        attract_group.set_z_index(25)
        
        self.play(FadeIn(attract_group))  # ⏱️ t = 1:20.00
        self.wait(2)  # ⏱️ t = 1:21.00
        self.play(FadeOut(attract_group))  # ⏱️ t = 1:23.00
        
        # Overlay 3: "balance between all electric interactions" at center
        balance_text = TexText("Overall: \\\\ Balance between all \\\\ electrical interactions", font_size=24, color=WHITE)
        balance_overlay = SurroundingRectangle(
            balance_text, color=WHITE, fill_color=BLACK, fill_opacity=0.8, buff=0.1
        )
        balance_text.move_to(balance_overlay.get_center())
        balance_group = VGroup(balance_overlay, balance_text)
        balance_group.next_to(wire, DOWN, buff=0.3)
        balance_group.set_z_index(25)
        
        self.play(FadeIn(balance_group))  # ⏱️ t = 1:24.00
        self.wait(12)  # ⏱️ t = 1:25.00
        
        # Transform to "electrons drift in opposite direction to electric field"
        drift_text = TexText("Electrons drift in opposite \\\\ direction to electric field", font_size=24, color=WHITE)
        drift_overlay = SurroundingRectangle(
            drift_text, color=WHITE, fill_color=BLACK, fill_opacity=0.8, buff=0.1
        )
        drift_text[0:9].set_color(BLUE_C)
        drift_text[35:48].set_color(YELLOW)
        drift_text.move_to(drift_overlay.get_center())
        drift_group = VGroup(drift_overlay, drift_text)
        drift_group.next_to(wire, DOWN, buff=0.3)
        drift_group.set_z_index(25)
        
        self.play(Transform(balance_group, drift_group))  # ⏱️ t = 1:37.00
        self.wait(7)  # ⏱️ t = 1:38.00
        drift_text2 = TexText("Technically, these equipotential lines are \\\\ inaccurate for each individual electron...", font_size=24, color=WHITE).next_to(drift_text,DOWN,buff=0.3)
        drift_overlay2 = SurroundingRectangle(
            drift_text2, color=WHITE, fill_color=BLACK, fill_opacity=0.8, buff=0.1
        )
        drift_text2[17:35].set_color(TEAL)
        drift_text2[65:73].set_color(BLUE_C)
        self.play(FadeIn(drift_overlay2),FadeInByLetter(drift_text2))  # ⏱️ t = 1:45.00
        self.wait(8)  # ⏱️ t = 1:46.00
        self.play(FadeOut(drift_overlay2),FadeOutByLetter(drift_text2))  # ⏱️ t = 1:54.00
        self.wait(3)  # ⏱️ t = 1:55.00

        # Add "nuclei stay fixed" below
        nuclei_text = TexText("Nuclei always stay fixed", font_size=24, color=WHITE)
        nuclei_overlay = SurroundingRectangle(
            nuclei_text, color=WHITE, fill_color=BLACK, fill_opacity=0.8, buff=0.1
        )
        nuclei_text[0:6].set_color(RED_C)
        nuclei_text.move_to(nuclei_overlay.get_center())
        nuclei_group = VGroup(nuclei_overlay, nuclei_text)
        nuclei_group.next_to(balance_group, DOWN, buff=0.2)
        nuclei_group.set_z_index(25)
        
        self.play(FadeIn(nuclei_group))  # ⏱️ t = 1:58.00
        self.wait(21)  # ⏱️ t = 1:59.00
        
        # Final overlay: "what if we could get electrons to continuously flow?"
        flow_text = TexText("What if we could get electrons to continuously flow?", 
                          font_size=28, color=YELLOW)
        flow_text[16:25].set_color(BLUE_C)
        flow_overlay = SurroundingRectangle(
            flow_text, color=YELLOW, fill_color=BLACK, fill_opacity=0.8, buff=0.15
        )
        flow_text.move_to(flow_overlay.get_center())
        flow_group = VGroup(flow_overlay, flow_text)
        flow_group.to_edge(UP, buff=1)
        flow_group.set_z_index(30)
        
        self.play(FadeIn(flow_group))  # ⏱️ t = 2:20.00
        # self.wait(2)
        self.play(
            FadeOut(balance_group),
            FadeOut(nuclei_group),
            LaggedStart(*[FadeOut(line) for line in field_lines], lag_ratio=0.02),
            FadeOut(equipotential_lines),
            FadeOut(pos_charge),
            FadeOut(neg_charge),
            FadeOut(pos_label),
            FadeOut(neg_label),
            run_time=2.5
        )  # ⏱️ t = 2:21.00
        
        # === PART 7: ZOOMED-IN WIRE WITH ELECTRON DRIFT ===
        
        # Replace the wire with a zoomed-in rectangular section
        wire_box = Rectangle(
            width=15, height=1.5,
            fill_color=ORANGE, fill_opacity=0.3,
            stroke_color=ORANGE, stroke_width=3
        )
        wire_box.move_to(ORIGIN)
        wire_box.set_z_index(5)
        
        # Create nuclei functions (reuse from conductor demo)
        def create_nucleus():
            nucleus_core = GlowDot(radius=0.12, color=RED_C, glow_factor=2.0)
            proton1 = GlowDot(radius=0.04, color=RED_C, glow_factor=1.5).shift(0.05*UP + 0.03*LEFT)
            proton2 = GlowDot(radius=0.04, color=RED_C, glow_factor=1.5).shift(0.05*DOWN + 0.03*RIGHT)
            proton3 = GlowDot(radius=0.04, color=RED_C, glow_factor=1.5).shift(0.03*UP + 0.05*RIGHT)
            neutron1 = GlowDot(radius=0.04, color=GREEN_C, glow_factor=1.5).shift(0.05*UP + 0.03*RIGHT)
            neutron2 = GlowDot(radius=0.04, color=GREEN_C, glow_factor=1.5).shift(0.05*DOWN + 0.03*LEFT)
            neutron3 = GlowDot(radius=0.04, color=GREEN_C, glow_factor=1.5).shift(0.03*DOWN + 0.05*LEFT)
            return Group(nucleus_core, proton1, proton2, proton3, neutron1, neutron2, neutron3)
        
        # Create fixed nuclei in a lattice pattern
        nuclei_group = Group()
        nucleus_rows = 2
        nucleus_cols = 14
        nucleus_spacing_x = 1.2
        nucleus_spacing_y = 0.6
        
        for i in range(nucleus_rows):
            for j in range(nucleus_cols):
                nucleus = create_nucleus()
                x_pos = (j - nucleus_cols/2 + 0.5) * nucleus_spacing_x
                y_pos = (i - nucleus_rows/2 + 0.5) * nucleus_spacing_y
                nucleus.move_to(np.array([x_pos, y_pos, 0]))
                nucleus.set_z_index(10)
                nuclei_group.add(nucleus)
        
        # Create electrons as small glow dots
        electrons = []
        num_electrons = 28
        
        # Get wire boundaries
        wire_left = wire_box.get_left()[0] + 0.2
        wire_right = wire_box.get_right()[0] - 0.2
        wire_top = wire_box.get_top()[1] - 0.1
        wire_bottom = wire_box.get_bottom()[1] + 0.1
        
        for i in range(num_electrons):
            electron = GlowDot(radius=0.06, color=BLUE_C, glow_factor=2.0)
            # Random initial positions within the wire
            x_pos = np.random.uniform(wire_left, wire_right)
            y_pos = np.random.uniform(wire_bottom, wire_top)
            electron.move_to(np.array([x_pos, y_pos, 0]))
            electron.set_z_index(15)
            electrons.append(electron)
        
        # Replace the gradient wire with the zoomed-in demonstration
        self.play(
            FadeOut(wire),
            FadeIn(wire_box),
            FadeIn(nuclei_group),
            *[FadeIn(electron) for electron in electrons]
        )  # ⏱️ t = 2:23.50
        
        # Add "Not to scale" text
        scale_text = TexText(r"Not to scale", font_size=28, color=WHITE)
        scale_text.next_to(wire_box, DOWN, buff=0.3)
        scale_text.set_z_index(20)
        
        self.play(FadeIn(scale_text))  # ⏱️ t = 2:24.50
        
        # Set up continuous electron drift with random walk
        drift_speed = 0.4  # Overall drift velocity (left to right)
        random_strength = 0.6  # Random walk intensity
        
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
                
                # Wrap around horizontally when electron exits right side
                if new_x > wire_right:
                    new_x = wire_left + (new_x - wire_right)
                
                # Keep within vertical boundaries
                if new_y > wire_top:
                    new_y = wire_top - 0.05
                elif new_y < wire_bottom:
                    new_y = wire_bottom + 0.05
                
                mob.move_to(np.array([new_x, new_y, 0]))
            
            return electron_updater
        
        # Add updaters to all electrons
        for electron in electrons:
            electron.add_updater(create_electron_updater(electron))
        
        # Let the animation run for several seconds
        self.wait(20)  # ⏱️ t = 2:25.50
        
        # Clean up updaters
        for electron in electrons:
            electron.clear_updaters()
        
        # === PART 8: FINAL FADEOUT ===
        
        self.play(
            UnDrawBorderThenFadeFill(flow_group),
            UnDrawBorderThenFadeFill(wire_box),
            FadeOut(nuclei_group),
            *[FadeOut(electron) for electron in electrons],
            UnDrawBorderThenFadeFill(scale_text),
            run_time=1.5
        )  # ⏱️ t = 2:45.50
        
        self.wait(1)  # ⏱️ t = 2:47.00

class Batteries3(InteractiveScene):
    def construct(self):
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_5_Batteries/audio/batteries3.mp3')        

        # === PART 1: ELECTROCHEMICAL CELL TITLE ===
        
        # Create title with gradient fill
        cell_title = TexText("Electrochemical cell", font_size=48)
        cell_title.set_color_by_gradient(YELLOW, GREEN)
        
        # Create surrounding rectangle
        title_rect = SurroundingRectangle(
            cell_title, 
            color=YELLOW, 
            fill_color=GREEN, 
            fill_opacity=0.2,
            buff=0.2
        )
        title_group = VGroup(title_rect, cell_title)
        self.wait(7)  # ⏱️ t = 0:00.00
        self.play(FadeIn(title_group))  # ⏱️ t = 0:07.00
        self.wait(1.5)  # ⏱️ t = 0:08.00
        
        # Transform to "Cell"
        cell_text = TexText("Cell", font_size=48)
        cell_text.set_color_by_gradient(YELLOW, GREEN)
        cell_rect = SurroundingRectangle(
            cell_text,
            color=YELLOW,
            fill_color=GREEN,
            fill_opacity=0.2,
            buff=0.2
        )
        new_title_group = VGroup(cell_rect, cell_text)
        
        self.play(Transform(title_group, new_title_group))  # ⏱️ t = 0:09.50
        self.wait(7.5)  # ⏱️ t = 0:10.50
        
        # Move to top of screen
        self.play(title_group.animate.to_edge(UP, buff=0.5))  # ⏱️ t = 0:18.00
        self.wait(1)  # ⏱️ t = 0:19.00
        
        # === PART 2: ELECTRODES ===
        
        # Create zinc electrode (dark silver)
        zinc_electrode = Rectangle(
            width=0.6, height=3,
            fill_color=GREY_C,
            fill_opacity=1,
            stroke_color=GREY_A,
            stroke_width=2
        )
        zinc_electrode.shift(2.5*LEFT+1.5*DOWN)
        
        # Create copper electrode (copper colored)
        copper_electrode = Rectangle(
            width=0.6, height=3,
            fill_color="#B87333",  # Copper color
            fill_opacity=1,
            stroke_color="#A0522D",
            stroke_width=2
        )
        copper_electrode.shift(2.5*RIGHT+1.5*DOWN)
        
        self.play(
            FadeIn(zinc_electrode),
            FadeIn(copper_electrode)
        )  # ⏱️ t = 0:20.00
        self.wait(11)  # ⏱️ t = 0:21.00
        
        # === PART 3: ATOM OVERLAY ANIMATION ===
        
        # Create overlay background
        overlay = Rectangle(
            width=8, height=4.5,
            fill_color='#111111',
            fill_opacity=0.85,
            stroke_color=WHITE,
            stroke_width=2
        )
        overlay.move_to(ORIGIN)
        overlay.set_z_index(20)
        
        # Atom components (reusing from previous scene)
        def create_nucleus():
            nucleus_core = GlowDot(radius=0.15, color=RED_C, glow_factor=2.0)
            proton1 = GlowDot(radius=0.06, color=RED_C, glow_factor=1.5).shift(0.08*UP + 0.05*LEFT)
            proton2 = GlowDot(radius=0.06, color=RED_C, glow_factor=1.5).shift(0.08*DOWN + 0.05*RIGHT)
            proton3 = GlowDot(radius=0.06, color=RED_C, glow_factor=1.5).shift(0.05*UP + 0.08*RIGHT)
            neutron1 = GlowDot(radius=0.06, color=GREEN_C, glow_factor=1.5).shift(0.05*UP + 0.08*RIGHT)
            neutron2 = GlowDot(radius=0.06, color=GREEN_C, glow_factor=1.5).shift(0.08*DOWN + 0.05*LEFT)
            neutron3 = GlowDot(radius=0.06, color=GREEN_C, glow_factor=1.5).shift(0.05*DOWN + 0.08*LEFT)
            return Group(nucleus_core, proton1, proton2, proton3, neutron1, neutron2, neutron3)
        
        def create_electron():
            electron_dot = GlowDot(radius=0.08, color=BLUE_C, glow_factor=2.5)
            electron_symbol = TexText(r"-", font_size=16).set_color(WHITE)
            return Group(electron_dot, electron_symbol)
        
        # Create atom
        nucleus = create_nucleus()
        nucleus.move_to(ORIGIN)
        nucleus.set_z_index(25)
        
        # Create electrons with orbits
        electrons = []
        orbits = []
        angle_trackers = []
        orbit_radii = [0.8, 1.2, 1.6]
        orbit_speeds = [0.8, 0.6, 0.4]
        
        for i, (radius, speed) in enumerate(zip(orbit_radii, orbit_speeds)):
            orbit = Circle(radius=radius, color=BLUE_A, stroke_opacity=0.6, stroke_width=2)
            orbit.move_to(nucleus.get_center())
            orbit.set_z_index(23)
            orbits.append(orbit)
            
            electron = create_electron()
            electron.set_z_index(25)
            
            angle_tracker = ValueTracker(i * PI / 2)
            angle_trackers.append(angle_tracker)
            
            def create_updater(track, r, electron_obj, spd):
                def update_electron(mob, dt):
                    track.increment_value(dt * 2 * PI * spd)
                    angle = track.get_value()
                    new_x = r * np.cos(angle)
                    new_y = r * np.sin(angle)
                    electron_obj.move_to(nucleus.get_center() + np.array([new_x, new_y, 0]))
                return update_electron
            
            electron.add_updater(create_updater(angle_tracker, radius, electron, speed))
            electrons.append(electron)
        
        atom_group = Group(nucleus, *orbits, *electrons)
        atom_text = TexText("Atom", font_size=32, color=WHITE).next_to(atom_group,UP,buff=0.3).set_z_index(23)

        self.play(FadeIn(overlay))  # ⏱️ t = 0:32.00
        self.play(FadeInByLetter(atom_text))  # ⏱️ t = 0:33.00
        self.play(
            FadeIn(nucleus),
            *[ShowCreation(orbit) for orbit in orbits],
            *[FadeIn(electron) for electron in electrons]
        )  # ⏱️ t = 0:34.00
        self.wait(17)  # ⏱️ t = 0:35.00
        
        # Pause electron motion
        for electron in electrons:
            electron.clear_updaters()
        
        # Remove outermost electron
        electron_to_remove = electrons[-1]
        orbit_to_remove = orbits[-1]
        
        # Add "electron removed" text
        electron_removed_text = TexText("electron removed", font_size=24, color=WHITE)
        electron_removed_text.next_to(electron_to_remove, DOWN, buff=0.2)
        electron_removed_text.set_z_index(26)
        electron_removed_text[0:9].set_color(BLUE_C)
        ion_text = TexText("Positive ion", font_size=32, color=WHITE).next_to(atom_group,UP,buff=0.3).set_z_index(23).set_color(RED_C)
        self.play(FadeIn(electron_removed_text))  # ⏱️ t = 0:52.00
        self.wait(1)  # ⏱️ t = 0:53.00
        
        self.play(
            FadeOut(electron_to_remove),
            FadeOut(orbit_to_remove),
            FadeOut(electron_removed_text),
            ReplacementTransform(atom_text,ion_text)
        )  # ⏱️ t = 0:54.00
        
        # Add positive ion brackets
        positive_brackets1 = TexText(r"[", font_size=200, color=RED)
        positive_brackets2 = TexText(r"]$^+$", font_size=200, color=RED)

        positive_brackets1.move_to(nucleus.get_center()).shift(1.3*LEFT)
        positive_brackets2.move_to(nucleus.get_center()).shift(2*RIGHT+0.1*UP)
        positive_brackets1.set_z_index(24)
        positive_brackets2.set_z_index(24)
        
        self.play(FadeIn(positive_brackets1),FadeIn(positive_brackets2))  # ⏱️ t = 0:55.00
        self.wait(2)  # ⏱️ t = 0:56.00
        
        # Remove brackets and add electrons back
        self.play(FadeOut(positive_brackets1),FadeOut(positive_brackets2))  # ⏱️ t = 0:58.00
        ion_text2 = TexText("Negative ion", font_size=32, color=WHITE).next_to(atom_group,UP,buff=0.3).set_z_index(23).set_color(BLUE_C)

        # Restore the removed orbit and electron
        orbit_restored = Circle(radius=orbit_radii[-1], color=BLUE_A, stroke_opacity=0.6, stroke_width=2)
        orbit_restored.move_to(nucleus.get_center())
        orbit_restored.set_z_index(23)
        
        electron_restored = create_electron()
        electron_restored.move_to(nucleus.get_center() + np.array([orbit_radii[-1], 0, 0]))
        electron_restored.set_z_index(25)
        
        # Add extra orbit and electron
        extra_orbit = Circle(radius=2.0, color=BLUE_A, stroke_opacity=0.6, stroke_width=2)
        extra_orbit.move_to(nucleus.get_center())
        extra_orbit.set_z_index(23)
        
        extra_electron = create_electron()
        extra_electron.move_to(nucleus.get_center() + np.array([2.0, 0, 0]))
        extra_electron.set_z_index(25)
        
        # Add "electron added" text for each
        electron_added_text1 = TexText("electrons added", font_size=20, color=WHITE)
        electron_added_text1.next_to(electron_restored, DOWN, buff=0.1).shift(0.25*RIGHT)
        electron_added_text1.set_z_index(26)
        electron_added_text1[0:9].set_color(BLUE_C)
        
        electron_added_text2 = TexText("electron added", font_size=20, color=WHITE)
        electron_added_text2.next_to(extra_electron, DOWN, buff=0.1)
        electron_added_text2.set_z_index(26)
        
            # FadeIn(electron_added_text2)
        self.play(
            FadeIn(orbit_restored),
            FadeIn(electron_restored),
            FadeIn(electron_added_text1),
            FadeIn(extra_orbit),
            FadeIn(extra_electron),
            ReplacementTransform(ion_text,ion_text2)
        )  # ⏱️ t = 0:59.00
        # self.wait(1)
        
            # FadeOut(electron_added_text2)
        self.play(
            FadeOut(electron_added_text1)
        )  # ⏱️ t = 1:00.00
        
        # Add negative ion brackets
        negative_brackets1 = TexText(r"[", font_size=200, color=RED)
        negative_brackets2 = TexText(r"]$^-$", font_size=200, color=RED)

        negative_brackets1.move_to(nucleus.get_center()).shift(2.2*LEFT)
        negative_brackets2.move_to(nucleus.get_center()).shift(2.9*RIGHT+0.1*UP)
        negative_brackets1.set_z_index(24)
        negative_brackets2.set_z_index(24)
        
        self.play(FadeIn(negative_brackets1),FadeIn(negative_brackets2))  # ⏱️ t = 1:01.00
        self.wait(2)  # ⏱️ t = 1:02.00
        
        # Fade out entire overlay
        self.play(FadeOut(overlay), FadeOut(atom_group), FadeOut(negative_brackets1),FadeOut(negative_brackets2), 
                  FadeOut(orbit_restored), FadeOut(electron_restored), 
                  FadeOut(extra_orbit), FadeOut(extra_electron),FadeOutByLetter(ion_text2))  # ⏱️ t = 1:04.00
        self.wait(4.5)  # ⏱️ t = 1:05.00
        
        # === PART 4: ELECTRODE LABELS AND POTENTIAL AXIS ===
        
        # Zinc labels
        zinc_text = TexText("Zinc", font_size=32, color=WHITE).set_color(GREY_C)
        zinc_text.next_to(zinc_electrode, UP, buff=0.3)
        
        zinc_desc = TexText("Electrons less tightly bound", font_size=24, color=WHITE)
        zinc_desc.next_to(zinc_text, DOWN, buff=0.1)
        zinc_desc[0:9].set_color(BLUE_C)
        
        # Copper labels  
        copper_text = TexText("Copper", font_size=32, color=WHITE).set_color('#B87333')
        copper_text.next_to(copper_electrode, UP, buff=0.3)
        
        copper_desc = TexText("Electrons more tightly held", font_size=24, color=WHITE)
        copper_desc.next_to(copper_text, DOWN, buff=0.1)
        copper_desc[0:9].set_color(BLUE_C)
        self.play(
            FadeIn(zinc_text)
            )  # ⏱️ t = 1:09.50
        self.play(
            FadeIn(zinc_desc)
        )  # ⏱️ t = 1:10.50
        self.wait(0.5)  # ⏱️ t = 1:11.50

        
        # Potential axis
        potential_axis = Arrow(
            start=np.array([-5.5, 0.5, 0]),
            end=np.array([-5.5, 3, 0]),
            stroke_width=3,
            color=WHITE
        )
        potential_axis2 = Line(
            start=np.array([-5.5, 0.75, 0]),
            end=np.array([5.5, 0.75, 0]),
            stroke_width=3,
            color=WHITE
        )
        
        potential_label = TexText("Potential", font_size=28, color=WHITE).set_color_by_gradient(TEAL,GREY_A)
        potential_label.next_to(potential_axis, LEFT, buff=0.1)
        potential_label.rotate(PI/2)
        
        self.play(
            DrawBorderThenFill(potential_axis),
            DrawBorderThenFill(potential_axis2),
            FadeIn(potential_label)
        )  # ⏱️ t = 1:12.00
        
        # Initial potential crosses
        zinc_cross = TexText(r"$\times$", font_size=36).set_color(GREY_C)
        zinc_cross.move_to(np.array([-2.5, 2.5, 0]))  # High potential
        
        copper_cross = TexText(r"$\times$", font_size=36).set_color("#B87333")
        copper_cross.move_to(np.array([2.5, 1, 0]))  # Lower potential
        
        self.play(
            FadeIn(zinc_cross)
        )  # ⏱️ t = 1:13.00
        self.wait(3)  # ⏱️ t = 1:14.00

        self.play(
            FadeIn(copper_text)
        )  # ⏱️ t = 1:17.00
        self.play(
            FadeIn(copper_desc)
        )  # ⏱️ t = 1:18.00
        self.wait(1.5)  # ⏱️ t = 1:19.00
        self.play(
            FadeIn(copper_cross)
        )  # ⏱️ t = 1:20.50
        self.wait(22)  # ⏱️ t = 1:21.50
        
        # === PART 5: WIRE AND ELECTRON FLOW ===
        
        # Connect electrodes with copper wire
        # wire_left = Line(
        #     start=zinc_electrode.get_top(),
        #     end=np.array([-1, 2.5, 0]),
        #     stroke_width=8,
        #     color="#B87333"
        # )
        
        wire = Line(
            start=np.array([-2.2, -0.5, 0]),
            end=np.array([2.2, -0.5, 0]),
            stroke_width=10,
            color="#B87333"
        )
        
        # wire_right = Line(
        #     start=np.array([1, 2.5, 0]),
        #     end=copper_electrode.get_top(),
        #     stroke_width=8,
        #     color="#B87333"
        # )
        
        # wire = VGroup(wire_left, wire_top, wire_right)
        
        self.play(DrawBorderThenFill(wire))  # ⏱️ t = 1:43.50
        self.wait(3.5)  # ⏱️ t = 1:44.50
        
        # Electron flow animation (5 iterations)
        original_zinc_color = zinc_electrode.get_fill_color()
        original_copper_color = copper_electrode.get_fill_color()
        
        zinc_cross_original_y = zinc_cross.get_center()[1]
        copper_cross_original_y = copper_cross.get_center()[1]
        
        for iteration in range(7):
            # Create moving electron
            electron_dot = GlowDot(radius=0.15, color=BLUE_C, glow_factor=2.0)
            electron_dot.move_to(np.array([-2.2, -0.5, 0]))
            electron_dot.set_z_index(15)
            
            # Create path for electron
            path_points = []
            for t in np.linspace(0, 1, 50):
                # if t < 0.33:
                #     # Left vertical part
                #     point = zinc_electrode.get_top() + t * 3 * (np.array([-1, 2.5, 0]) - zinc_electrode.get_top())
                # elif t < 0.67:
                    # Top horizontal part  
                point = np.array([-2.2, -0.5, 0]) + t * (np.array([2.2, -0.5, 0]) - np.array([-2.2, -0.5, 0]))
                # else:
                #     # Right vertical part
                #     point = np.array([1, 2.5, 0]) + (t - 0.67) * 3 * (copper_electrode.get_top() - np.array([1, 2.5, 0]))
                path_points.append(point)
            
            electron_path = VMobject()
            electron_path.set_points_as_corners(path_points)
            
            # Animation speed decreases with each iteration
            speed = 0.8 + iteration * 0.5
            
            self.play(FadeIn(electron_dot),run_time=0.5)  # ⏱️ t = 1:48.00
                # Change electrode colors gradually
                # Move potential crosses closer
            self.play(
                MoveAlongPath(electron_dot, electron_path),
                zinc_electrode.animate.set_fill(
                    interpolate_color(original_zinc_color, RED, (iteration + 1) / 7)
                ),
                copper_electrode.animate.set_fill(
                    interpolate_color(original_copper_color, BLUE, (iteration + 1) / 7)
                ),
                zinc_cross.animate.move_to(np.array([
                    -2.5, 
                    zinc_cross_original_y - (iteration + 1) * 0.11,
                    0
                ])),
                copper_cross.animate.move_to(np.array([
                    2.5,
                    copper_cross_original_y + (iteration + 1) * 0.11,
                    0
                ])),
                run_time=speed,
                rate_func=smooth
            )  # ⏱️ t = 1:48.50
            self.play(FadeOut(electron_dot))  # ⏱️ t = 1:49.50
            self.wait(0.5)  # ⏱️ t = 1:50.50
        
        # Add "Potentials equalised" text
        equalised_text = TexText("Potentials equalised", font_size=28, color=WHITE).set_color_by_gradient(TEAL,GREY_A)
        equalised_text.shift(1.75*UP)
        equalised_text2 = TexText("Potential gradient $\\rightarrow$ 0", font_size=24, color=WHITE).next_to(equalised_text,DOWN,buff=0.1).set_color_by_gradient(TEAL,GREY_A)
        equalised_text3 = TexText("Electric field $\\rightarrow$ 0", font_size=24, color=WHITE).next_to(equalised_text2,DOWN,buff=0.1).set_color(YELLOW)

        # t = 2:16.5 (diff = 25s)
        self.play(FadeIn(equalised_text))  # ⏱️ t = 1:51.00
        self.wait(0.5)  # ⏱️ t = 1:52.00
        self.play(FadeIn(equalised_text2))  # ⏱️ t = 1:52.50
        self.wait(0.5)  # ⏱️ t = 1:53.50
        self.play(FadeIn(equalised_text3))  # ⏱️ t = 1:54.00

        self.wait(13)  # ⏱️ t = 1:55.00
        # Replace electrode descriptions with Anode/Cathode
        electrode_text = TexText("Electrodes", font_size=36, color=WHITE).shift(DOWN*2)
        self.play(FadeInByLetter(electrode_text))  # ⏱️ t = 2:08.00

        anode_text = TexText("Anode", font_size=24, color=WHITE)
        anode_text.move_to(zinc_desc.get_center())
        
        cathode_text = TexText("Cathode", font_size=24, color=WHITE)
        cathode_text.move_to(copper_desc.get_center())
        self.wait(6)  # ⏱️ t = 2:09.00
        self.play(
            ReplacementTransform(zinc_desc,anode_text)
        )  # ⏱️ t = 2:15.00
        self.wait(3)  # ⏱️ t = 2:16.00
        self.play(
            ReplacementTransform(copper_desc,cathode_text)
        )  # ⏱️ t = 2:19.00
        self.wait(3)  # ⏱️ t = 2:20.00

        # === PART 6: ELECTROLYTE ===
        
        # Create electrolyte container
        container_walls = VGroup(
            Line(np.array([-3.5, -2, 0]), np.array([-3.5, -3.5, 0]), stroke_width=3, color=WHITE),
            Line(np.array([-3.5, -3.5, 0]), np.array([3.5, -3.5, 0]), stroke_width=3, color=WHITE),
            Line(np.array([3.5, -3.5, 0]), np.array([3.5, -2, 0]), stroke_width=3, color=WHITE)
        )
        
        electrolyte = Rectangle(
            width=7, height=1.5,
            fill_color=GREEN,
            fill_opacity=0.3,
            stroke_width=0
        )
        electrolyte.move_to(np.array([0, -2.75, 0]))
        electrolyte_text = TexText("Electrolyte:", font_size=32, color=WHITE).next_to(electrolyte,UP,buff=0.1)

        not_to_scale_text = TexText("Not to scale", font_size=24, color=WHITE)
        not_to_scale_text.next_to(electrolyte, DOWN, buff=0.2)
        self.play(FadeOutByLetter(electrode_text))  # ⏱️ t = 2:23.00
        self.play(
            FadeIn(container_walls),
            FadeIn(electrolyte),
            FadeInByLetter(not_to_scale_text),
            FadeInByLetter(electrolyte_text)
        )  # ⏱️ t = 2:24.00
        self.wait(4)  # ⏱️ t = 2:25.00
        self.play(FadeOutByLetter(electrolyte_text))  # ⏱️ t = 2:29.00
        
        # Create ions in electrolyte
        positive_ions = []
        negative_ions = []
        
        for i in range(14):
            # Positive ions
            pos_ion = Circle(radius=0.1, fill_color=RED, fill_opacity=1, stroke_width=1, stroke_color=RED)
            pos_symbol = TexText("+", font_size=28, color=WHITE)
            pos_group = VGroup(pos_ion, pos_symbol)
            
            # Random position in electrolyte
            x_pos = np.random.uniform(-3.2, 3.2)
            y_pos = np.random.uniform(-3.4, -2.1)
            pos_group.move_to(np.array([x_pos, y_pos, 0]))
            pos_group.set_z_index(10)
            positive_ions.append(pos_group)
            
            # Negative ions
            neg_ion = Circle(radius=0.1, fill_color=BLUE, fill_opacity=1, stroke_width=1, stroke_color=BLUE)
            neg_symbol = TexText("-", font_size=28, color=WHITE)
            neg_group = VGroup(neg_ion, neg_symbol)
            
            x_pos = np.random.uniform(-3.2, 3.2)
            y_pos = np.random.uniform(-3.4, -2.1)
            neg_group.move_to(np.array([x_pos, y_pos, 0]))
            neg_group.set_z_index(10)
            negative_ions.append(neg_group)
        
        all_ions = VGroup(*positive_ions, *negative_ions)
        
        self.play(FadeIn(all_ions))  # ⏱️ t = 2:30.00
        
        # Add random motion to ions
        def create_ion_updater(ion_group, bounds):
            def ion_updater(mob, dt):
                current_pos = mob.get_center()
                dx = 0.5 * dt * (np.random.random() - 0.5)
                dy = 0.5 * dt * (np.random.random() - 0.5)
                new_pos = current_pos + np.array([dx, dy, 0])
                
                # Keep within bounds
                if bounds[0] < new_pos[0] < bounds[1] and bounds[2] < new_pos[1] < bounds[3]:
                    mob.move_to(new_pos)
            return ion_updater
        
        bounds = [-3.2, 3.2, -3.4, -2.1]
        for ion in all_ions:
            ion.add_updater(create_ion_updater(ion, bounds))
        
        self.wait(12)  # ⏱️ t = 2:31.00
        
        # Move specific ions to electrodes
        selected_pos_ions = positive_ions[:7]
        selected_neg_ions = negative_ions[:7]
        
        # Clear updaters for selected ions
        for ion in selected_pos_ions + selected_neg_ions:
            ion.clear_updaters()
        
        # Animate ion movement and potential restoration
        pos_targets = [copper_electrode.get_center() + np.array([0.15, i*0.3 - 1.4, 0]) for i in range(7)]
        neg_targets = [zinc_electrode.get_center() + np.array([0.15, i*0.3 - 1.4, 0]) for i in range(7)]
        
            # Move ions to electrodes
            # Restore potentials
            # Restore electrode colors
            # Fade out equalised text
        self.play(
            *[selected_pos_ions[i].animate.move_to(pos_targets[i]) for i in range(7)],
            *[selected_neg_ions[i].animate.move_to(neg_targets[i]) for i in range(7)],
            zinc_cross.animate.move_to(np.array([-2.5, zinc_cross_original_y, 0])),
            copper_cross.animate.move_to(np.array([2.5, copper_cross_original_y, 0])),
            zinc_electrode.animate.set_fill(original_zinc_color),
            copper_electrode.animate.set_fill(original_copper_color),
            FadeOutByLetter(equalised_text),FadeOutByLetter(equalised_text2),FadeOutByLetter(equalised_text3),
            run_time=3
        )  # ⏱️ t = 2:43.00
        self.wait(2)  # ⏱️ t = 2:46.00
        
        # === PART 7: CONTINUOUS ELECTRON FLOW WITH IONS ===
        
        # Start continuous electron flow with ion movement
        for flow_iteration in range(12):
            # Create moving electron
            electron_dot2 = GlowDot(radius=0.15, color=BLUE_C, glow_factor=2.0)
            electron_dot2.move_to(np.array([-2.2, -0.5, 0]))
            electron_dot2.set_z_index(15)
            
            # Select an ion of each type from remaining ions
            remaining_pos_ions = [ion for ion in positive_ions[7:] if ion in all_ions]
            remaining_neg_ions = [ion for ion in negative_ions[7:] if ion in all_ions]

            # Create path for electron
            path_points = []
            for t in np.linspace(0, 1, 50):
                point = np.array([-2.2, -0.5, 0]) + t * (np.array([2.2, -0.5, 0]) - np.array([-2.2, -0.5, 0]))
                path_points.append(point)
            
            electron_path2 = VMobject()
            electron_path2.set_points_as_corners(path_points)
            
            if remaining_pos_ions and remaining_neg_ions:
                moving_pos_ion = remaining_pos_ions[0]
                moving_neg_ion = remaining_neg_ions[0]
                
                # Clear their updaters
                moving_pos_ion.clear_updaters()
                moving_neg_ion.clear_updaters()
                
                # New targets
                pos_target = copper_electrode.get_center() + np.array([-0.15, (flow_iteration) * 0.3 - 1.4, 0])
                neg_target = zinc_electrode.get_center() + np.array([-0.15, (flow_iteration) * 0.3 - 1.4, 0])
                self.play(FadeIn(electron_dot2),run_time=0.5)  # ⏱️ t = 2:48.00
                self.play(
                    MoveAlongPath(electron_dot2, electron_path2),
                    moving_pos_ion.animate.move_to(pos_target),
                    moving_neg_ion.animate.move_to(neg_target),
                    run_time=2.5,
                    rate_func=smooth
                )  # ⏱️ t = 2:48.50
                self.play(FadeOut(electron_dot2),run_time=0.5)  # ⏱️ t = 2:51.00
                
                # Remove moved ions from random motion group
                all_ions.remove(moving_pos_ion)
                all_ions.remove(moving_neg_ion)
            else:
                # Just show electron flow
                speed = 2.5 + (flow_iteration-7) * 0.5
                self.play(FadeIn(electron_dot2),run_time=0.5)  # ⏱️ t = 2:51.50
                self.play(
                    MoveAlongPath(electron_dot2, electron_path2),
                    zinc_electrode.animate.set_fill(
                    interpolate_color(original_zinc_color, RED, ((flow_iteration-7) + 1) / 7)
                ),
                copper_electrode.animate.set_fill(
                    interpolate_color(original_copper_color, BLUE, ((flow_iteration-7) + 1) / 7)
                ),
                zinc_cross.animate.move_to(np.array([
                    -2.5, 
                    zinc_cross_original_y - ((flow_iteration-7) + 1) * 0.15,
                    0
                ])),
                copper_cross.animate.move_to(np.array([
                    2.5,
                    copper_cross_original_y + ((flow_iteration-7) + 1) * 0.15,
                    0
                ])),
                    run_time=speed,
                    rate_func=smooth
                )  # ⏱️ t = 2:52.00
                self.play(FadeOut(electron_dot2),run_time=0.5)  # ⏱️ t = 2:53.00
        
        # === PART 8: "AFTER A WHILE" OVERLAY ===
        
        # Clear all ion updaters
        for ion in all_ions:
            ion.clear_updaters()
        
        # Create "After a while" overlay
        after_while_text = TexText("After a while...", font_size=36, color=WHITE)
        after_while_rect = SurroundingRectangle(
            after_while_text,
            color=WHITE,
            fill_color=BLACK,
            fill_opacity=0.8,
            buff=0.2
        )
        after_while_group = VGroup(after_while_rect, after_while_text)
        after_while_group.move_to(ORIGIN)
        after_while_group.set_z_index(30)
        
        self.play(FadeInByLetter(after_while_text),FadeInByLetter(equalised_text))  # ⏱️ t = 2:53.50
        self.wait(8)  # ⏱️ t = 2:54.50
        self.play(FadeOutByLetter(after_while_text),FadeOutByLetter(equalised_text))  # ⏱️ t = 3:02.50
        
        
        # === PART 9: FINAL FADEOUT ===
        
        self.play(
            FadeOut(title_group),
            UnDrawBorderThenFadeFill(zinc_electrode),
            UnDrawBorderThenFadeFill(copper_electrode),
            FadeOutByLetter(zinc_text),
            FadeOutByLetter(copper_text),
            FadeOutByLetter(anode_text),
            FadeOutByLetter(cathode_text),
            UnDrawBorderThenFadeFill(potential_axis),
            FadeOutByLetter(potential_label),
            UnDrawBorderThenFadeFill(potential_axis2),
            FadeOut(zinc_cross),
            FadeOut(copper_cross),
            UnDrawBorderThenFadeFill(wire),
            UnDrawBorderThenFadeFill(container_walls),
            UnDrawBorderThenFadeFill(electrolyte),
            FadeOutByLetter(not_to_scale_text),
            FadeOut(all_ions),
            *[FadeOut(ion) for ion in selected_pos_ions + selected_neg_ions],
            *[FadeOut(ion) for ion in positive_ions + negative_ions],
            run_time=2
        )  # ⏱️ t = 3:03.50
        
        self.wait(1)  # ⏱️ t = 3:05.50


class Batteries4(InteractiveScene):
    def construct(self):
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_5_Batteries/audio/batteries4.mp3')        

        # === PART 1: TITLE ===
        
        # Create main title with gradient fill
        main_title = TexText("Batteries", font_size=48)
        main_title.set_color_by_gradient(YELLOW, GREEN)
        
        # Create surrounding rectangle
        title_rect = SurroundingRectangle(
            main_title, 
            color=YELLOW, 
            fill_color=GREEN, 
            fill_opacity=0.2,
            buff=0.2
        )
        title_group = VGroup(title_rect, main_title)
        title_group.to_edge(UP, buff=0.5)
        
        self.play(FadeIn(title_group))  # ⏱️ t = 0:00.00
        self.wait(1)  # ⏱️ t = 0:01.00
        
        # === PART 2: ALESSANDRO VOLTA SECTION ===
        
        # Volta heading
        volta_heading = TexText("Alessandro Volta (1800):", font_size=32, color=WHITE)
        volta_heading.to_edge(LEFT, buff=1).shift(UP*2+0.5*RIGHT)
        
        self.play(FadeIn(volta_heading))  # ⏱️ t = 0:02.00
        self.wait(2)  # ⏱️ t = 0:03.00
        
        # Create copper coin (bottom)
        copper_coin = Rectangle(
            width=1.2, height=0.3,
            fill_color="#B87333",  # Copper color
            fill_opacity=1,
            stroke_color="#A0522D",
            stroke_width=2
        )
        copper_coin.move_to(np.array([-4, -0.675, 0]))  # Snug fit with electrolyte
        
        copper_label = TexText("Copper coin", font_size=24, color=WHITE)
        copper_label.next_to(copper_coin, DOWN, buff=0.2)
        
        self.play(
            DrawBorderThenFill(copper_coin),
            FadeInByLetter(copper_label),run_time=1
        )  # ⏱️ t = 0:05.00
        # self.wait(1)
        
        # Create zinc coin (top) with no gap
        zinc_coin = Rectangle(
            width=1.2, height=0.3,
            fill_color=GREY_C,  # Zinc color
            fill_opacity=1,
            stroke_color=GREY_A,
            stroke_width=2
        )
        zinc_coin.move_to(np.array([-4, -0.075, 0]))  # Snug fit with electrolyte
        
        zinc_label = TexText("Zinc coin", font_size=24, color=WHITE)
        zinc_label.next_to(zinc_coin, UP, buff=0.2)
        
        self.play(
            DrawBorderThenFill(zinc_coin),
            FadeInByLetter(zinc_label),run_time=1
        )  # ⏱️ t = 0:06.00
        self.wait(1)  # ⏱️ t = 0:07.00
        
        # Create electrolyte (thin white rectangle between coins, snug fit)
        electrolyte = Rectangle(
            width=1.2, height=0.225,
            fill_color=BLUE_A,
            fill_opacity=1,
            stroke_color=GREY_A,
            stroke_width=1
        )
        electrolyte.move_to(np.array([-4, -0.375, 0]))  # Between zinc and copper
        
        electrolyte_label = TexText("Cloth soaked\\\\in seawater", font_size=20, color=WHITE)
        electrolyte_label.next_to(electrolyte, RIGHT, buff=0.3)
        
        self.play(
            DrawBorderThenFill(electrolyte),
            FadeInByLetter(electrolyte_label),run_time=1
        )  # ⏱️ t = 0:08.00
        self.wait(6)  # ⏱️ t = 0:09.00
        
        # Transform labels to electrode names
        cathode_label = TexText("Cathode", font_size=24, color=WHITE)
        cathode_label.move_to(copper_label.get_center())
        
        anode_label = TexText("Anode", font_size=24, color=WHITE)
        anode_label.move_to(zinc_label.get_center())
        
        electrolyte_new_label = TexText("Electrolyte", font_size=20, color=WHITE)
        electrolyte_new_label.move_to(electrolyte_label.get_center())
        
        self.play(
            ReplacementTransform(copper_label, cathode_label)
        )  # ⏱️ t = 0:15.00
        self.wait(3)  # ⏱️ t = 0:16.00
        self.play(
            ReplacementTransform(zinc_label, anode_label)
        )  # ⏱️ t = 0:19.00
        self.wait(3)  # ⏱️ t = 0:20.00
        
        self.play(ReplacementTransform(electrolyte_label, electrolyte_new_label))  # ⏱️ t = 0:23.00
        self.wait(2)  # ⏱️ t = 0:24.00
        
        # Move labels to the right to make room for wire
        # self.play(
        #     copper_label.animate.shift(RIGHT*0.8),
        #     zinc_label.animate.shift(RIGHT*0.8),
        #     electrolyte_label.animate.shift(RIGHT*0.8)
        # )
        self.wait(1)  # ⏱️ t = 0:26.00
        
        # Draw copper wire connecting the coins (to the left)
        wire_points = [
            copper_coin.get_left(),  # Start from copper
            copper_coin.get_left() + np.array([-0.5, 0, 0]),  # Go left
            zinc_coin.get_left() + np.array([-0.5, 0, 0]),  # Go to zinc level
            zinc_coin.get_left()  # End at zinc
        ]
        
        wire = VMobject()
        wire.set_points_as_corners(wire_points)
        wire.set_stroke(color="#B87333", width=8)
        self.wait(14)  # ⏱️ t = 0:27.00
        self.play(DrawBorderThenFill(wire))  # ⏱️ t = 0:41.00
        # self.wait(1)
        
        # Fade out labels
        self.play(
            FadeOutByLetter(cathode_label),
            FadeOutByLetter(anode_label),
            FadeOutByLetter(electrolyte_new_label)
        )  # ⏱️ t = 0:42.00
        
        # Add + and - signs
        plus_sign = TexText("+", font_size=36, color=RED)
        plus_sign.next_to(copper_coin, RIGHT, buff=0.2)
        
        minus_sign = TexText(r"$-$", font_size=36, color=BLUE)
        minus_sign.next_to(zinc_coin, RIGHT, buff=0.2)
        
        self.play(
            FadeIn(plus_sign),
            FadeIn(minus_sign)
        )  # ⏱️ t = 0:43.00
        self.wait(2)  # ⏱️ t = 0:44.00
        
        # === PART 3: OVERLAY WITH VOLTAGE EQUATION ===
        
        # Create overlay on right side
        overlay_rect = Rectangle(
            width=3.5, height=2,
            fill_color='#222222',
            fill_opacity=0.8,
            stroke_color=WHITE,
            stroke_width=2
        )
        overlay_rect.move_to(np.array([2.5, 0.5, 0]))
        
        prev_lecture_text = TexText("Previous lecture:", font_size=28, color=WHITE)
        prev_lecture_text.move_to(overlay_rect.get_center() + np.array([0, 0.5, 0]))
        
        voltage_eq = TexText(r"$V = V_1 + V_2 + V_3...$", font_size=24, color=WHITE).set_color_by_gradient(TEAL,GREY_A)
        voltage_eq.move_to(overlay_rect.get_center() + np.array([0, 0, 0]))
        
        overlay_group = VGroup(overlay_rect, prev_lecture_text, voltage_eq)
        
        self.play(FadeIn(overlay_group))  # ⏱️ t = 0:46.00
        self.wait(8)  # ⏱️ t = 0:47.00
        
        # === PART 4: MULTIPLE CELLS (BATTERY) ===
        
        # Fade out wire and cell labels
        self.play(
            UnDrawBorderThenFadeFill(wire),
            FadeOut(plus_sign),
            FadeOut(minus_sign),run_time=1
        )  # ⏱️ t = 0:55.00
        
        # Create additional cells above (proper zinc-electrolyte-copper sequence)
        cells_above = []
        for i in range(2):
            y_offset = (i + 1) * 0.95  # Stack cells snugly
            
            # Each cell: zinc on top, electrolyte in middle, copper on bottom
            zinc_above = Rectangle(
                width=1.2, height=0.3,
                fill_color=GREY_C,
                fill_opacity=1,
                stroke_color=GREY_A,
                stroke_width=2
            )
            zinc_above.move_to(np.array([-4, -0.075 + y_offset, 0]))
            
            electrolyte_above = Rectangle(
                width=1.2, height=0.22,
                fill_color=BLUE_A,
                fill_opacity=1,
                stroke_color=GREY_A,
                stroke_width=1
            )
            electrolyte_above.move_to(np.array([-4, -0.375 + y_offset, 0]))
            
            copper_above = Rectangle(
                width=1.2, height=0.3,
                fill_color="#B87333",
                fill_opacity=1,
                stroke_color="#A0522D",
                stroke_width=2
            )
            copper_above.move_to(np.array([-4, -0.675 + y_offset, 0]))
            
            cell_above = VGroup(zinc_above, electrolyte_above, copper_above)
            cells_above.append(cell_above)
        
        # Create additional cells below (proper zinc-electrolyte-copper sequence)
        cells_below = []
        for i in range(2):
            y_offset = -(i + 1) * 0.95  # Stack cells snugly
            
            # Each cell: zinc on top, electrolyte in middle, copper on bottom
            zinc_below = Rectangle(
                width=1.2, height=0.3,
                fill_color=GREY_C,
                fill_opacity=1,
                stroke_color=GREY_A,
                stroke_width=2
            )
            zinc_below.move_to(np.array([-4, -0.075 + y_offset, 0]))
            
            electrolyte_below = Rectangle(
                width=1.2, height=0.22,
                fill_color=BLUE_A,
                fill_opacity=1,
                stroke_color=GREY_A,
                stroke_width=1
            )
            electrolyte_below.move_to(np.array([-4, -0.375 + y_offset, 0]))
            
            copper_below = Rectangle(
                width=1.2, height=0.3,
                fill_color="#B87333",
                fill_opacity=1,
                stroke_color="#A0522D",
                stroke_width=2
            )
            copper_below.move_to(np.array([-4, -0.675 + y_offset, 0]))
            
            cell_below = VGroup(zinc_below, electrolyte_below, copper_below)
            cells_below.append(cell_below)
        
        # Animate in all additional cells
        self.play(
            volta_heading.animate.shift(0.5*UP),
            *[FadeIn(cell) for cell in cells_above],
            *[FadeIn(cell) for cell in cells_below]
        )  # ⏱️ t = 0:56.00
        self.wait(1)  # ⏱️ t = 0:57.00
        
        # Create wire connecting the battery ends
        battery_wire_points = [
            np.array([-4.6, 1.825, 0]),  # Top of battery (top zinc)
            np.array([-5.5, 1.825, 0]),  # Right
            np.array([-5.5, -2.575, 0]), # Down to bottom copper
            np.array([-4.6, -2.575, 0])  # Bottom of battery
        ]
        
        battery_wire = VMobject()
        battery_wire.set_points_as_corners(battery_wire_points)
        battery_wire.set_stroke(color="#B87333", width=6)
        
        self.play(DrawBorderThenFill(battery_wire),run_time=1)  # ⏱️ t = 0:58.00
        
        # Add + and - signs at battery ends
        battery_plus = TexText(r"$+$", font_size=32, color=RED)
        battery_plus.next_to(np.array([-3.3, -2.575, 0]), RIGHT, buff=0.2)  # At bottom copper
        
        battery_minus = TexText(r"$-$", font_size=32, color=BLUE)
        battery_minus.next_to(np.array([-3.3, 1.825, 0]), RIGHT, buff=0.2)  # At top zinc
        
        self.play(
            FadeIn(battery_plus),
            FadeIn(battery_minus)
        )  # ⏱️ t = 0:59.00
        self.wait(1)  # ⏱️ t = 1:00.00
        
        # Move voltage equation below the battery
        voltage_eq_new = TexText(r"$V = V_1 + V_2 + V_3...$", font_size=24, color=WHITE).set_color_by_gradient(TEAL,GREY_A)
        voltage_eq_new.move_to(np.array([-4, -3.2, 0]))
        
        self.play(
            FadeOut(prev_lecture_text),
            FadeOut(overlay_rect),
            ReplacementTransform(voltage_eq, voltage_eq_new)
        )  # ⏱️ t = 1:01.00
        self.wait(12)  # ⏱️ t = 1:02.00
        
        # === PART 5: GALVANI SECTION ===
        
        # Galvani heading
        galvani_heading = TexText("Luigi Galvani (1780s):", font_size=32, color=WHITE)
        galvani_heading.move_to(np.array([2.5, 1.5, 0]))
        
        self.play(FadeIn(galvani_heading))  # ⏱️ t = 1:14.00
        self.wait(10)  # ⏱️ t = 1:15.00
        
        # Create improved frog leg (more realistic shape)
        # Upper thigh - thicker, curved
        upper_thigh_points = [
            np.array([1.8, 0.4, 0]),
            np.array([2.2, 0.6, 0]),
            np.array([2.6, 0.6, 0]),
            np.array([3.0, 0.5, 0])
        ]
        upper_thigh = VMobject()
        upper_thigh.set_points_smoothly(upper_thigh_points)
        upper_thigh.set_stroke(width=16, color=GREEN_D)
        
        # Lower leg (initially at 135 degrees)
        lower_leg_start = np.array([3.0, 0.5, 0])
        # 135 degrees from horizontal (pointing up and left)
        angle_135 = -135 * DEGREES
        lower_leg_end_bent = lower_leg_start + 0.8 * np.array([np.cos(angle_135), np.sin(angle_135), 0])
        
        lower_leg = Line(
            start=lower_leg_start,
            end=lower_leg_end_bent,
            stroke_width=14,
            color=GREEN_D
        )

        frog_leg = VGroup(upper_thigh, lower_leg)
        frog_leg_text = TexText("Dead frog's leg", font_size=28, color=WHITE).next_to(frog_leg,DOWN,buff=0.2)

        
        self.play(DrawBorderThenFill(frog_leg),FadeInByLetter(frog_leg_text))  # ⏱️ t = 1:25.00
        self.wait(2.5)  # ⏱️ t = 1:26.00
        
        # Create small rectangular coins (not circles)
        small_copper_coin = Rectangle(
            width=0.2, height=0.1,
            fill_color="#B87333",
            fill_opacity=1,
            stroke_color="#A0522D",
            stroke_width=2
        )
        small_copper_coin.move_to(np.array([1.5, 1, 0]))
        
        small_zinc_coin = Rectangle(
            width=0.2, height=0.1,
            fill_color=GREY_C,
            fill_opacity=1,
            stroke_color=GREY_A,
            stroke_width=2
        )
        small_zinc_coin.move_to(np.array([3.5, 1, 0]))
        
        self.play(
            FadeIn(small_copper_coin),
            FadeIn(small_zinc_coin)
        )  # ⏱️ t = 1:28.50
        self.play(FadeOutByLetter(frog_leg_text))  # ⏱️ t = 1:29.50
        
        # Move coins to left and right sides of the thigh
        copper_target = np.array([1.8, 0.65, 0])  # Left side of thigh
        zinc_target = np.array([3, 0.65, 0])   # Right side of thigh
        
        self.play(
            small_copper_coin.animate.move_to(copper_target),
            small_zinc_coin.animate.move_to(zinc_target)
        )  # ⏱️ t = 1:30.50
        self.wait(1)  # ⏱️ t = 1:31.50
        
        # Rotate frog leg from 135 degrees to 45 degrees (slight movement)
        angle_45 = -45 * DEGREES
        lower_leg_end_extended = lower_leg_start + 0.8 * np.array([np.cos(angle_45), np.sin(angle_45), 0])
        
        extended_lower_leg = Line(
            start=lower_leg_start,
            end=lower_leg_end_extended,
            stroke_width=14,
            color=GREEN_D
        )
        
        self.play(Transform(lower_leg, extended_lower_leg))  # ⏱️ t = 1:32.50
        self.wait(4.5)  # ⏱️ t = 1:33.50
        
        # Create caption pointing to original cell
        arrow_to_cell = Arrow(
            start=np.array([0, -0.6, 0]),
            end=np.array([-3.4, -0.375, 0]),  # Point to middle cell
            stroke_width=3,
            color=YELLOW
        )
        
        galvanic_caption = TexText("Galvanic cell", font_size=28, color=YELLOW)
        galvanic_caption.next_to(arrow_to_cell.get_start(), DOWN, buff=0.1)
        
        # Highlight the middle cell
        highlight_box = SurroundingRectangle(
            VGroup(zinc_coin, electrolyte, copper_coin),
            color=YELLOW,
            stroke_width=3,
            buff=0.1
        )
        
        self.play(
            DrawBorderThenFill(highlight_box),
            DrawBorderThenFill(arrow_to_cell),
            FadeInByLetter(galvanic_caption)
        )  # ⏱️ t = 1:38.00
        self.wait(2)  # ⏱️ t = 1:39.00
        
        # === PART 6: HOW TO MAKE A BATTERY ===
        
        # Fade out frog experiment
        self.play(
            UnDrawBorderThenFadeFill(frog_leg),
            UnDrawBorderThenFadeFill(small_copper_coin),
            UnDrawBorderThenFadeFill(small_zinc_coin),
            UnDrawBorderThenFadeFill(arrow_to_cell),
            UnDrawBorderThenFadeFill(galvanic_caption),
            UnDrawBorderThenFadeFill(highlight_box),
            run_time=1
        )  # ⏱️ t = 1:41.00
        
        # Transform Galvani heading
        how_to_heading = TexText("How to make a battery:", font_size=32, color=WHITE)
        how_to_heading.move_to(galvani_heading.get_center())
        
        self.play(Transform(galvani_heading, how_to_heading))  # ⏱️ t = 1:42.00
        self.wait(1)  # ⏱️ t = 1:43.00
        
        # List the components
        component_list = VGroup(
            TexText("1. Anode", font_size=28, color=WHITE).set_color(GREY_C),
            TexText("2. Cathode", font_size=28, color=WHITE).set_color('#B87333'),
            TexText("3. Connecting wire (+circuit)", font_size=28, color=WHITE).set_color('#B87333'),
            TexText("4. Electrolyte", font_size=28, color=WHITE).set_color(BLUE_A)
        )
        
        component_list.arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        component_list.next_to(how_to_heading, DOWN, buff=0.5)
        
        # Animate each component in sequence
        for component in component_list:
            self.play(FadeInByLetter(component))  # ⏱️ t = 1:44.00
            self.wait(1)  # ⏱️ t = 1:45.00
        
        self.wait(2)  # ⏱️ t = 1:46.00
        
        # Add "Types of batteries" section
        types_heading = TexText("Other types of batteries \\\\ (which all work in the same way):", font_size=28, color=WHITE)
        types_heading.next_to(component_list, DOWN, buff=0.6)
        
        battery_types = VGroup(
            TexText("• Alkaline batteries", font_size=24, color=WHITE),
            TexText("• Lithium-ion batteries", font_size=24, color=WHITE),
            TexText("• Lead-acid batteries", font_size=24, color=WHITE)
        )
        
        battery_types.arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        battery_types.next_to(types_heading, DOWN, buff=0.3)
        
        self.play(FadeInByLetter(types_heading))  # ⏱️ t = 1:48.00
        self.wait(0.5)  # ⏱️ t = 1:49.00
        
        for battery_type in battery_types:
            self.play(FadeInByLetter(battery_type))  # ⏱️ t = 1:49.50
            self.wait(0.5)  # ⏱️ t = 1:50.50
        
        self.wait(19)  # ⏱️ t = 1:51.00
        
        # === PART 8: NEW CIRCUIT SECTION ===
        
        # First, fade out specific text elements by letter
        self.play(FadeOutByLetter(voltage_eq_new),FadeOutByLetter(volta_heading),FadeOutByLetter(voltage_eq),FadeOutByLetter(galvani_heading),*[FadeOutByLetter(component) for component in component_list],FadeOutByLetter(types_heading),*[FadeOutByLetter(battery_type) for battery_type in battery_types])  # ⏱️ t = 2:10.00


        
        # Move battery and wire to center
        all_cells = [VGroup(zinc_coin, electrolyte, copper_coin)] + cells_above + cells_below
        battery_group = VGroup(*all_cells)
        
        center_shift = np.array([4, 0, 0])  # Move right to center
        
        self.play(
            battery_group.animate.shift(center_shift),
            battery_wire.animate.shift(center_shift),
            battery_plus.animate.shift(center_shift),
            battery_minus.animate.shift(center_shift)
        )  # ⏱️ t = 2:11.00
        
        # Fade out a chunk of the wire (middle section) and add "Circuit components" text
        # Create separate wire segments
        wire_top = Line(
            start=np.array([-0.6, 1.825, 0]),
            end=np.array([-1.5, 1.825, 0]),
            stroke_color="#B87333", 
            stroke_width=6
        )
        
        wire_side = Line(
            start=np.array([-1.5, 1.825, 0]),
            end=np.array([-1.5, 0.5, 0]),
            stroke_color="#B87333", 
            stroke_width=6
        )
        
        wire_gap_top = Line(
            start=np.array([-1.5, 0.5, 0]),
            end=np.array([-1.5, -0.5, 0]),
            stroke_color="#B87333", 
            stroke_width=6
        )
        
        wire_side_bottom = Line(
            start=np.array([-1.5, -0.5, 0]),
            end=np.array([-1.5, -2.575, 0]),
            stroke_color="#B87333", 
            stroke_width=6
        )
        
        wire_bottom = Line(
            start=np.array([-1.5, -2.575, 0]),
            end=np.array([-0.6, -2.575, 0]),
            stroke_color="#B87333", 
            stroke_width=6
        )
        
        # Replace the original wire with segments
        self.play(
            FadeOut(battery_wire),
            FadeIn(wire_top),
            FadeIn(wire_side),
            FadeIn(wire_gap_top),
            FadeIn(wire_side_bottom),
            FadeIn(wire_bottom)
        )  # ⏱️ t = 2:12.00
        
        # Fade out the middle segment and add text
        circuit_components_text = TexText("Circuit\\\\components", font_size=24, color=WHITE)
        circuit_components_text.move_to(np.array([-1.5, 0, 0]))
        
        self.play(
            FadeOut(wire_gap_top),
            FadeInByLetter(circuit_components_text)
        )  # ⏱️ t = 2:13.00
        self.wait(4)  # ⏱️ t = 2:14.00
        
        # Transform title to "Electrical Circuits"
        electrical_circuits_title = TexText("Electrical circuits", font_size=48)
        electrical_circuits_title.set_color_by_gradient(YELLOW, GREEN)
        
        new_title_rect = SurroundingRectangle(
            electrical_circuits_title,
            color=YELLOW,
            fill_color=GREEN,
            fill_opacity=0.2,
            buff=0.2
        )
        new_title_group = VGroup(new_title_rect, electrical_circuits_title)
        new_title_group.to_edge(UP, buff=0.5)
        
        self.play(ReplacementTransform(title_group, new_title_group))  # ⏱️ t = 2:18.00
        self.wait(6)  # ⏱️ t = 2:19.00
        
        # Transform to circuit diagram representation
        # Create vertical circuit diagram battery symbol (4 horizontal lines, smaller and vertical orientation)
        line1 = Line(start=np.array([-0.3, -0.3, 0]), end=np.array([0.3, -0.3, 0]), stroke_width=3, color=WHITE)  # Small line (negative)
        line2 = Line(start=np.array([-0.5, -0.1, 0]), end=np.array([0.5, -0.1, 0]), stroke_width=3, color=WHITE)   # Large line (positive)
        line3 = Line(start=np.array([-0.3, 0.1, 0]), end=np.array([0.3, 0.1, 0]), stroke_width=3, color=WHITE)     # Small line
        line4 = Line(start=np.array([-0.5, 0.3, 0]), end=np.array([0.5, 0.3, 0]), stroke_width=3, color=WHITE)     # Large line
        
        # Small connecting line between the two middle lines
        connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), stroke_width=2, color=WHITE)
        
        circuit_battery = VGroup(line1, line2, line3, line4, connecting_line).rotate(PI)
        circuit_battery.move_to(np.array([0, 0, 0]))
        
        # Create connecting wires for vertical circuit diagram
        wire_top_from_battery = Line(
            start=np.array([0, 0.3, 0]),  # From top of battery
            end=np.array([0, 1, 0]),     # To circuit components area
            stroke_color=WHITE,
            stroke_width=4
        )
        
        wire_bottom_from_battery = Line(
            start=np.array([0, -0.3, 0]),  # From bottom of battery
            end=np.array([0, -2, 0]),    # Down from battery
            stroke_color=WHITE,
            stroke_width=4
        )
        
        wire_bottom_horizontal = Line(
            start=np.array([0, -2, 0]),
            end=np.array([-2, -2, 0]),
            stroke_color=WHITE,
            stroke_width=4
        )
        
        wire_right_vertical1 = Line(
            start=np.array([-2, -2, 0]),
            end=np.array([-2, -0.5, 0]),
            stroke_color=WHITE,
            stroke_width=4
        )

        wire_right_vertical2 = Line(
            start=np.array([-2, 0.5, 0]),
            end=np.array([-2, 2, 0]),
            stroke_color=WHITE,
            stroke_width=4
        )
        
        wire_top_horizontal = Line(
            start=np.array([-2, 2, 0]),
            end=np.array([0, 2, 0]),
            stroke_color=WHITE,
            stroke_width=4
        )
        
        wire_top_down_to_components = Line(
            start=np.array([0, 2, 0]),
            end=np.array([0, 0.3, 0]),
            stroke_color=WHITE,
            stroke_width=4
        )
        
        circuit_wires = VGroup(wire_top_from_battery, wire_bottom_from_battery, wire_bottom_horizontal, 
                              wire_right_vertical1, wire_right_vertical2, wire_top_horizontal, wire_top_down_to_components)
        
        # Transform battery and wires to circuit diagram
        self.play(
            ReplacementTransform(battery_group, circuit_battery),
            ReplacementTransform(VGroup(wire_top, wire_side, wire_side_bottom, wire_bottom), circuit_wires),
            FadeOut(battery_plus),
            FadeOut(battery_minus),
            circuit_components_text.animate.shift(0.5*LEFT)
        )  # ⏱️ t = 2:25.00
        self.wait(13)  # ⏱️ t = 2:26.00
        
        # Add + and - signs to circuit diagram (correctly positioned)
        circuit_plus = TexText("+", font_size=20, color=RED)
        circuit_plus.next_to(line4, DOWN, buff=0.1).shift(0.2*RIGHT)  # Next to top large line (positive)
        
        circuit_minus = TexText(r"$-$", font_size=20, color=BLUE)
        circuit_minus.next_to(line1, UP, buff=0.1).shift(0.2*RIGHT)  # Next to bottom small line (negative)
        
        self.play(
            FadeIn(circuit_plus),
            FadeIn(circuit_minus)
        )  # ⏱️ t = 2:39.00
        self.wait(3)  # ⏱️ t = 2:40.00
        
        # Fade out circuit components text and connect the gap
        gap_wire = Line(
            start=np.array([-2, 0.5, 0]),   # From where circuit components text was
            end=np.array([-2, -0.5, 0]),    # To the other part of the circuit
            stroke_color=WHITE,
            stroke_width=4
        )
        
        self.play(
            FadeOutByLetter(circuit_components_text),
            DrawBorderThenFill(gap_wire)
        )  # ⏱️ t = 2:43.00
        self.play(gap_wire.animate.shift(RIGHT),circuit_battery.animate.shift(RIGHT),circuit_wires.animate.shift(RIGHT),circuit_plus.animate.shift(RIGHT),circuit_minus.animate.shift(RIGHT))  # ⏱️ t = 2:44.00
        
        # Add warning text (moved down closer to circuit)
        warning_top = TexText("Do not build this!", font_size=28, color=RED)
        warning_top.move_to(np.array([0, 2.2, 0]))  # Just above the circuit
        
        self.play(FadeInByLetter(warning_top))  # ⏱️ t = 2:45.00
        self.wait(1)  # ⏱️ t = 2:46.00
        
        # Change circuit color to orange-red
        orange_red = "#FF4500"
        
        all_circuit_elements = VGroup(
            circuit_battery, 
            circuit_wires,
            gap_wire
        )
        
        self.play(
            all_circuit_elements.animate.set_color(orange_red),circuit_plus.animate.set_color(orange_red),circuit_minus.animate.set_color(orange_red),
            run_time=3
        )  # ⏱️ t = 2:47.00
        self.wait(1)  # ⏱️ t = 2:50.00
        
        # Add the second warning text
        warning_bottom = TexText(r"$\Rightarrow$ Overheating, fires, and explosions", font_size=28).set_color(orange_red)
        warning_bottom.move_to(np.array([0, -2.5, 0]))
        
        self.play(FadeIn(warning_bottom))  # ⏱️ t = 2:51.00
        self.wait(15)  # ⏱️ t = 2:52.00
        
        # === FINAL FADEOUT ===
        
        self.play(
            UnDrawBorderThenFadeFill(title_group),
            UnDrawBorderThenFadeFill(circuit_battery),
            UnDrawBorderThenFadeFill(circuit_wires),
            UnDrawBorderThenFadeFill(gap_wire),
            UnDrawBorderThenFadeFill(circuit_plus),
            UnDrawBorderThenFadeFill(circuit_minus),
            UnDrawBorderThenFadeFill(warning_top),
            UnDrawBorderThenFadeFill(warning_bottom),
            UnDrawBorderThenFadeFill(all_circuit_elements),
            UnDrawBorderThenFadeFill(circuit_wires),
            UnDrawBorderThenFadeFill(electrical_circuits_title),
            UnDrawBorderThenFadeFill(new_title_rect),
            run_time=2
        )  # ⏱️ t = 3:07.00
        
        self.wait(1)  # ⏱️ t = 3:09.00


class Batteries5(InteractiveScene):
    def construct(self):
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_5_Batteries/audio/batteries5.mp3')        

        # === PART 1: TITLE ===
        
        # Create title with gradient fill (same format as previous scenes)
        title = TexText("Electrical circuits", font_size=48)
        title.set_color_by_gradient(YELLOW, GREEN)
        
        # Create surrounding rectangle
        title_rect = SurroundingRectangle(
            title, 
            color=YELLOW, 
            fill_color=GREEN, 
            fill_opacity=0.2,
            buff=0.2
        )
        title_group = VGroup(title_rect, title)
        title_group.to_edge(UP, buff=0.5)
        
        self.play(FadeIn(title_group))  # ⏱️ t = 0:00.00
        self.wait(2)  # ⏱️ t = 0:01.00
        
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
        
        # Right vertical wire with gap for circuit components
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
        
        wire_top_horizontal = Line(
            start=np.array([1.5, 2, 0]),
            end=np.array([-2.5, 2, 0]),
            stroke_color=WHITE,
            stroke_width=4
        )
        
        circuit_wires = VGroup(wire_top_from_battery, wire_bottom_from_battery, wire_bottom_horizontal, 
                              wire_right_vertical_bottom, wire_right_vertical_top, wire_top_horizontal)
        
        # Circuit components text with white box around it
        circuit_components_text = TexText("Circuit \\\\ components", font_size=20, color=BLACK)
        components_box = SurroundingRectangle(
            circuit_components_text,
            color=WHITE,
            fill_color=WHITE,
            fill_opacity=0,
            buff=0.2
        )
        components_group = VGroup(components_box, circuit_components_text)
        components_group.move_to(np.array([1.5, 0, 0]))  # In the gap on right wire
        
        # Add + and - signs to circuit diagram
        circuit_plus = TexText("+", font_size=16, color=RED)
        circuit_plus.next_to(line4, UP, buff=0.1).shift(0.15*RIGHT)
        
        circuit_minus = TexText(r"$-$", font_size=16, color=BLUE)
        circuit_minus.next_to(line1, DOWN, buff=0.1).shift(0.15*RIGHT)
        
        # Show circuit
        self.play(
            FadeIn(circuit_battery),
            FadeIn(circuit_wires),
            FadeIn(components_group),
            FadeIn(circuit_plus),
            FadeIn(circuit_minus)
        )  # ⏱️ t = 0:03.00
        self.wait(2)  # ⏱️ t = 0:04.00
        
        # === PART 3: TRANSFORM TITLE TO "ELECTRIC CURRENTS" ===
        
        # Transform title when introducing current
        current_title = TexText("Electric currents", font_size=48)
        current_title.set_color_by_gradient(RED_A,BLUE_A)
        current_title_rect = SurroundingRectangle(
            current_title,
            color=YELLOW,
            fill_color=GREEN,
            fill_opacity=0.2,
            buff=0.2
        ).set_color_by_gradient(RED_A,BLUE_A)
        new_title_group = VGroup(current_title_rect, current_title)
        new_title_group.to_edge(UP, buff=0.5)
        
        self.play(Transform(title_group, new_title_group))  # ⏱️ t = 0:06.00
        self.wait(1)  # ⏱️ t = 0:07.00
        
        # === PART 4: MARK POINT AND CREATE ZOOM INSET ===
        
        # Mark a point on the left vertical wire (not top horizontal)
        measurement_point = np.array([-2.5, 1.4, 0])  # On vertical part of left wire
        point_marker = TexText(r"$\times$", font_size=24, color=YELLOW)
        point_marker.move_to(measurement_point)
        point_marker.set_z_index(15)
        
        self.play(FadeIn(point_marker))  # ⏱️ t = 0:08.00
        self.wait(0.5)  # ⏱️ t = 0:09.00
        
        # Create zoom box on left side (larger)
        zoom_box_center = np.array([-5, 0, 0])
        zoom_box = Rectangle(
            width=4, height=3,  # Larger dimensions
            stroke_color=YELLOW,
            stroke_width=3,
            fill_opacity=0
        )
        zoom_box.move_to(zoom_box_center)
        
        # Create diagonal lines that meet exactly at the X (no buffer/overshoot)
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
        )  # ⏱️ t = 0:09.50
        self.wait(1)  # ⏱️ t = 0:10.50
        
        # Add "Not to scale" text below the zoom overlay
        scale_text = TexText(r"Not to scale", font_size=28, color=WHITE)
        scale_text.next_to(zoom_box, DOWN, buff=0.2)
        
        self.play(FadeInByLetter(scale_text))  # ⏱️ t = 0:11.50
        self.wait(0.5)  # ⏱️ t = 0:12.50
        
        # === PART 5: ZOOMED-IN CONDUCTOR ANIMATION ===
        
        # Create conductor box (no top/bottom, longer and wider)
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
        
        # Create nuclei functions (larger for better visibility)
        def create_nucleus():
            nucleus_core = GlowDot(radius=0.12, color=RED_C, glow_factor=2.0)
            proton1 = GlowDot(radius=0.04, color=RED_C, glow_factor=1.5).shift(0.05*UP + 0.03*LEFT)
            proton2 = GlowDot(radius=0.04, color=RED_C, glow_factor=1.5).shift(0.05*DOWN + 0.03*RIGHT)
            neutron1 = GlowDot(radius=0.04, color=GREEN_C, glow_factor=1.5).shift(0.03*UP + 0.05*RIGHT)
            neutron2 = GlowDot(radius=0.04, color=GREEN_C, glow_factor=1.5).shift(0.05*DOWN + 0.03*LEFT)
            return Group(nucleus_core, proton1, proton2, neutron1, neutron2)
        
        # Create fixed nuclei in lattice (adjusted for larger box)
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
        
        # Create drifting electrons in zoom box (larger and more)
        zoom_electrons = []
        num_zoom_electrons = 32 #NOTE INCREASE THIS WHEN MAKING FINAL VERSION
        
        # Get conductor boundaries (adjusted for larger conductor)
        conductor_left_x = zoom_box.get_left()[0] + 0.1
        conductor_right_x = zoom_box.get_right()[0] - 0.1
        conductor_top_y = zoom_box.get_top()[1] - 0.1
        conductor_bottom_y = zoom_box.get_bottom()[1] + 0.1
        
        for i in range(num_zoom_electrons):
            electron = GlowDot(radius=0.08, color=BLUE_C, glow_factor=2.0)  # Larger electrons
            # Random initial positions
            x_pos = np.random.uniform(conductor_left_x, conductor_right_x)
            y_pos = np.random.uniform(conductor_bottom_y, conductor_top_y)
            electron.move_to(np.array([x_pos, y_pos, 0]))
            electron.set_z_index(15)
            zoom_electrons.append(electron)
        
            # FadeIn(conductor_walls),
        self.play(
            FadeIn(nuclei_group),
            *[FadeIn(electron) for electron in zoom_electrons]
        )  # ⏱️ t = 0:13.00
        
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
        
        self.wait(2)  # ⏱️ t = 0:14.00
        
        # === PART 6: CURRENT DEFINITION AND EQUATIONS ===
        
        # Current definition text (positioned to fit on screen, above zoom box)
        current_def = TexText(
            "Electric current $I$: amount of charge $\\Delta Q$ that flows \\\\ through a point per unit time $\\Delta t$",
            font_size=32,
            color=WHITE
        )
        current_def.move_to(np.array([0, -2.1, 0]))
        current_def[0:16].set_color(RED_A)
        current_def[31:33].set_color(GOLD)
        current_def[66:68].set_color(PURPLE_A)
        
        self.play(FadeInByLetter(current_def))  # ⏱️ t = 0:16.00
        self.wait(6)  # ⏱️ t = 0:17.00
        
        # Current equation (positioned on right side of screen)
        current_eq = TexText("$I = \\frac{\\Delta Q}{\\Delta t}$", font_size=28, color=WHITE)
        current_eq.next_to(current_def,DOWN,buff=0.1)
        current_eq[0].set_color(RED_A)
        current_eq[2:4].set_color(GOLD)
        current_eq[5:7].set_color(PURPLE_A)
        self.play(FadeInByLetter(current_eq))  # ⏱️ t = 0:23.00
        self.wait(4)  # ⏱️ t = 0:24.00
        
        # Units text (next to equation)
        units_text = TexText(r"Units: $\frac{\text{Coulombs C}}{\text{second s}}$", font_size=28, color=WHITE)
        units_text.next_to(current_eq, DOWN, buff=0.2).shift(0.5*LEFT)
        units_text[6:15].set_color(GOLD)
        units_text[16:23].set_color(PURPLE_A)
        amps_text = TexText("$\\equiv$ Amps A", font_size=28, color=WHITE)
        amps_text[1:6].set_color(RED_A)
        amps_text.next_to(units_text, RIGHT, buff=0.1)
        
        self.play(FadeInByLetter(units_text))  # ⏱️ t = 0:28.00
        self.wait(2)  # ⏱️ t = 0:29.00
        self.play(FadeInByLetter(amps_text))  # ⏱️ t = 0:31.00
        self.wait(3)  # ⏱️ t = 0:32.00
        
        # === PART 7: AMPÈRE SECTION ===
        
        ampere_heading = TexText(r"\underline{André-Marie Ampère}", font_size=32, color=WHITE)
        ampere_heading.move_to(np.array([4.5, 1, 0]))
        
        ampere_desc = TexText("First to measure \\\\ the Amp precisely.", font_size=28, color=WHITE)
        ampere_desc[17:20].set_color(RED_A)
        ampere_desc.next_to(ampere_heading, DOWN, buff=0.2)
        ampere_desc2 = TexText("We have since measured it in \\\\ terms of elementary charges e.", font_size=22, color=WHITE).next_to(ampere_desc,DOWN,buff=0.4)
        ampere_desc2[19:21].set_color(RED_A)

        self.play(
            FadeInByLetter(ampere_heading),
            FadeInByLetter(ampere_desc)
        )  # ⏱️ t = 0:35.00
        self.wait(10)  # ⏱️ t = 0:36.00
        self.play(FadeInByLetter(ampere_desc2))  # ⏱️ t = 0:46.00
        self.wait(7)  # ⏱️ t = 0:47.00
        
        self.play(
            FadeOutByLetter(ampere_heading),
            FadeOutByLetter(ampere_desc),
            FadeOutByLetter(ampere_desc2)
        )  # ⏱️ t = 0:54.00
        self.wait(4)  # ⏱️ t = 0:55.00
        
        # === PART 8: CALCULUS FORM AND CURRENT DIRECTION ===
        
        # Transform to calculus form
        calculus_eq = TexText("$I = \\frac{dQ}{dt}$", font_size=28, color=WHITE)
        calculus_eq.move_to(current_eq.get_center())
        calculus_eq[0].set_color(RED_A)
        calculus_eq[2:4].set_color(GOLD)
        calculus_eq[5:7].set_color(PURPLE_A)

        current_def2 = TexText(
            "Electric current $I$: rate of change of charge $Q$ \\\\ with respect to time $t$",
            font_size=32,
            color=WHITE
        ).move_to(current_def.get_center())
        current_def2[0:16].set_color(RED_A)
        current_def2[31:38].set_color(GOLD)
        current_def2[51:56].set_color(PURPLE_A)
        
        self.play(
            ReplacementTransform(current_eq, calculus_eq),
            ReplacementTransform(current_def, current_def2),
            FadeOutByLetter(units_text),
            FadeOutByLetter(amps_text)
        )  # ⏱️ t = 0:59.00
        self.wait(30)  # ⏱️ t = 1:00.00
        
        # Current direction explanation (positioned to fit)
        direction_text = TexText("$\\Rightarrow$ Current always in the opposite \\\\ direction to electron motion", font_size=28, color=WHITE)
        direction_text.move_to(np.array([4, 1, 0]))
        direction_text[1:8].set_color(RED_A)
        direction_text[38:46].set_color(BLUE_C)


        self.play(FadeInByLetter(direction_text))  # ⏱️ t = 1:30.00
        self.wait(1)  # ⏱️ t = 1:31.00
        
        # Add current arrows (opposite to electron motion)
        # Main circuit arrow (pointing clockwise, opposite to electron flow)
        main_current_arrow = Arrow(
            start=np.array([-1, 2.2, 0]),
            end=np.array([1, 2.2, 0]),
            stroke_width=3,
            color=RED
        ).set_color(RED_A)
        main_current_label = TexText("$I$", font_size=24, color=RED).set_color(RED_A)
        main_current_label.next_to(main_current_arrow, UP, buff=0.1)
        
        # Zoom current arrow (pointing downward, opposite to electron drift)
        zoom_current_arrow = Arrow(
            start=np.array([zoom_box_center[0] - 1.8, zoom_box_center[1] - 1, 0]),
            end=np.array([zoom_box_center[0] - 1.8, zoom_box_center[1] + 1, 0]),
            stroke_width=3,
            color=RED
        ).set_color(RED_A)
        zoom_current_label = TexText("$I$", font_size=24, color=RED).set_color(RED_A)
        zoom_current_label.next_to(zoom_current_arrow, RIGHT, buff=0.1)
        
        self.play(
            DrawBorderThenFill(main_current_arrow),
            FadeIn(main_current_label),
            DrawBorderThenFill(zoom_current_arrow),
            FadeIn(zoom_current_label)
        )  # ⏱️ t = 1:32.00
        self.wait(6)  # ⏱️ t = 1:33.00
        
        self.play(FadeOutByLetter(direction_text),run_time=1)  # ⏱️ t = 1:39.00
        self.wait(1)  # ⏱️ t = 1:40.00
        
        # === PART 9: MOVING MEASUREMENT POINT ===
        
        # Define path points - stop at battery, go reverse, return to start
        measurement_path_points = [
            np.array([-2.5, 1.4, 0]),      # Current position (left vertical wire)
            np.array([-2.5, 2, 0]),        # Top of left wire
            np.array([1.5, 2, 0]),         # Top right
            np.array([1.5, 0.5, 0]),       # Top of right wire (stop before battery gap)
            np.array([1.5, -0.5, 0]),      # Bottom of right wire (after battery gap)
            np.array([1.5, -1.5, 0]),      # Bottom right
            np.array([-2.5, -1.5, 0]),     # Bottom left
            np.array([-2.5, 0.2, 0]),      # Bottom of battery (stop at battery)
            # Now reverse direction
            np.array([-2.5, -1.5, 0]),     # Back to bottom left
            np.array([1.5, -1.5, 0]),      # Back to bottom right
            np.array([1.5, -0.5, 0]),      # Back to bottom of right wire
            np.array([1.5, 0.5, 0]),       # Back to top of right wire
            np.array([1.5, 2, 0]),         # Back to top right
            np.array([-2.5, 2, 0]),        # Back to top left
            np.array([-2.5, 1.4, 0])       # Back to start position
        ]
        
        # Create path for measurement point
        measurement_path = VMobject()
        measurement_path.set_points_as_corners(measurement_path_points)
        
        # Animate measurement point moving around circuit
        def update_diagonal_lines(mob):
            current_point_pos = point_marker.get_center()
            diagonal_line1.put_start_and_end_on(
                current_point_pos,  # Exact position, no buffer
                zoom_box.get_corner(DR)
            )
            diagonal_line2.put_start_and_end_on(
                current_point_pos,  # Exact position, no buffer
                zoom_box.get_corner(UR)
            )
        
        diagonal_line1.add_updater(update_diagonal_lines)
        diagonal_line2.add_updater(update_diagonal_lines)
        
        self.play(
            MoveAlongPath(point_marker, measurement_path),
            run_time=12,
            rate_func=linear
        )  # ⏱️ t = 1:41.00
        
        # Remove updaters
        diagonal_line1.clear_updaters()
        diagonal_line2.clear_updaters()
        
        self.wait(19)  # ⏱️ t = 1:53.00
        
        # === PART 10: SERIES VS PARALLEL CIRCUITS ===
        
        series_text = TexText("Series circuits: current fixed", font_size=32, color=WHITE)
        series_text.move_to(np.array([4.5, 0, 0]))
        series_text[15:22].set_color(RED_A)
        parallel_text = TexText("Parallel circuits: current varies", font_size=32, color=WHITE)
        parallel_text.next_to(series_text, DOWN, buff=0.3)
        parallel_text[17:24].set_color(RED_A)
        self.play(
            FadeInByLetter(series_text)
        )  # ⏱️ t = 2:12.00
        self.wait(4)  # ⏱️ t = 2:13.00
        self.play(
            FadeInByLetter(parallel_text)
        )  # ⏱️ t = 2:17.00
        self.wait(9)  # ⏱️ t = 2:18.00
        
        # === PART 11: FINAL FADEOUT ===
        
        # Clean up all electron updaters
        for electron in zoom_electrons:
            electron.clear_updaters()
        
        # Fade everything out
        all_objects = [
            title_group, circuit_battery, circuit_wires, components_group, circuit_plus, circuit_minus,
            point_marker, diagonal_line1, diagonal_line2, zoom_box, scale_text,
            conductor_walls, nuclei_group, current_def2, calculus_eq,
            series_text, parallel_text
        ]
        
        # Add remaining electrons to fadeout
        all_objects.extend(zoom_electrons)
        
        self.play(
            *[FadeOut(obj) for obj in all_objects if obj in self.mobjects],
            UnDrawBorderThenFadeFill(main_current_label),
            UnDrawBorderThenFadeFill(zoom_current_arrow),
            UnDrawBorderThenFadeFill(zoom_current_label),
            UnDrawBorderThenFadeFill(main_current_arrow),
            run_time=2
        )  # ⏱️ t = 2:27.00
        
        self.wait(1)  # ⏱️ t = 2:29.00

class Batteries6 (InteractiveScene):
    def construct(self):
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_5_Batteries/audio/batteries6.mp3')        

        # Add audio file (adjust path as needed)
        # self.add_sound(sound_file = '/path/to/your/audio/file.mp3')
        
        # Transform title to summary
        summary_title = TexText("Summary", font_size=48, color=WHITE).to_edge(UP, buff=0.5)
        summary_title.set_color_by_gradient(YELLOW, GOLD)
        
        self.play(FadeInByLetter(summary_title))  # ⏱️ t = 0:00.00
        self.wait(8)  # ⏱️ t = 0:01.00
        
        # First bullet point - Electrochemical cell
        bullet1 = TexText(
            r"1. An electrochemical cell consists of an anode, a cathode, a connecting wire and an electrolyte.", 
            font_size=32
        )#.set_color_by_gradient(WHITE, BLUE_B)
        bullet1[4:23].set_color_by_gradient(YELLOW, GREEN)
        bullet1[35:40].set_color(GREY_B)
        bullet1[42:49].set_color('#B87333')
        bullet1[51:65].set_color('#B87333')
        bullet1[70:81].set_color(BLUE_B)
        bullet1.next_to(summary_title, DOWN, buff=0.7).to_edge(LEFT, buff=1)
        
        bullet1_part2 = TexText(
            r"2. Cells allows us to apply a constant electric potential across the wire.", 
            font_size=32
        )#.set_color_by_gradient(WHITE, BLUE_B)
        bullet1_part2[2:7].set_color_by_gradient(YELLOW,GREEN)
        bullet1_part2[31:48].set_color_by_gradient(TEAL,GREY_A)
        bullet1_part2[57:61].set_color('#B87333')

        bullet1_part2.next_to(bullet1, DOWN, buff=0.2).align_to(bullet1, LEFT)
        
        self.play(FadeInByLetter(bullet1))  # ⏱️ t = 0:09.00
        self.wait(5)  # ⏱️ t = 0:10.00
        self.play(FadeInByLetter(bullet1_part2))  # ⏱️ t = 0:15.00
        self.wait(4)  # ⏱️ t = 0:16.00
        
        # Second bullet point - Battery
        bullet2 = TexText(
            r"3. A battery is several cells added in series.", 
            font_size=32
        )#.set_color_by_gradient(WHITE, BLUE_B)

        bullet2[3:10].set_color_by_gradient(YELLOW,GREEN)
        bullet2[19:24].set_color_by_gradient(YELLOW,GREEN)
        bullet2.next_to(bullet1_part2, DOWN, buff=0.5).align_to(bullet1, LEFT)
        
        self.play(FadeInByLetter(bullet2))  # ⏱️ t = 0:20.00
        self.wait(3)  # ⏱️ t = 0:21.00
        
        # Third bullet point - Current flow
        bullet3 = TexText(
            r"4. Constant potential difference $\Rightarrow$ constant electron flow around the circuit.", 
            font_size=32
        )
        bullet3[10:29].set_color_by_gradient(TEAL,GREY_A)
        bullet3[38:46].set_color(BLUE_C)
        bullet3.next_to(bullet2, DOWN, buff=0.5).align_to(bullet1, LEFT)
        
        self.play(FadeInByLetter(bullet3))  # ⏱️ t = 0:24.00
        self.wait(6)  # ⏱️ t = 0:25.00
        
        # Fourth bullet point - Current definition (part 1)
        bullet4 = TexText(
            r"5. Electric current: amount of charge $\Delta Q$ flowing through a point over a time period $\Delta t$.", 
            font_size=32
        )
        bullet4[2:17].set_color(RED_A)
        bullet4[26:34].set_color(GOLD)
        bullet4[59:371].set_color(PURPLE_A)
        bullet4.next_to(bullet3, DOWN, buff=0.5).align_to(bullet1, LEFT)
        
        bullet4_part2 = TexText(
            r"  over a time period $\Delta t$", 
            font_size=32
        )#.set_color_by_gradient(WHITE, BLUE_B)

        bullet4_part2.next_to(bullet4, DOWN, buff=0.2).align_to(bullet1, LEFT)
        
        self.play(FadeInByLetter(bullet4))  # ⏱️ t = 0:31.00
        self.wait(7)  # ⏱️ t = 0:32.00
        # self.play(FadeInByLetter(bullet4_part2))
        # self.wait(2)
        
        # Fifth bullet point - General current equation
        bullet5 = TexText(
            r"6. More generally: $I = \frac{dQ}{dt}$, measured in Amps.", 
            font_size=32
        )#.set_color_by_gradient(WHITE, BLUE_B)
        bullet5[16].set_color(RED_A)
        bullet5[18:20].set_color(GOLD)
        bullet5[21:23].set_color(PURPLE_A)
        bullet5[34:38].set_color(RED_A)
        bullet5.next_to(bullet4, DOWN, buff=0.5).align_to(bullet1, LEFT)
        
        # # Highlight the equation
        # bullet5[15:16].set_color(WHITE)  # I
        # bullet5[17:18].set_color(WHITE)  # =
        # bullet5[19:21].set_color(WHITE)  # dQ
        # bullet5[22:24].set_color(WHITE)  # dt
        
        self.play(FadeInByLetter(bullet5))  # ⏱️ t = 0:39.00
        # self.wait(5)
        
        # Wait before transitioning to next lecture preview
        self.wait(6)  # ⏱️ t = 0:40.00
        
        # Fade out bullet points before showing next lecture

        
        # Next lecture preview bullets
        preview_title = TexText("Next Lecture:", font_size=36, color=WHITE).set_color_by_gradient(YELLOW, GOLD)
        preview_title.to_edge(LEFT, buff=1).shift(UP * 1.5)
        
        # self.play(FadeInByLetter(preview_title))
        # self.wait(2)
        
        # Preview bullet points
        preview1 = TexText(
            r"• Microscopic picture of current and individual electrons", 
            font_size=30
        ).set_color_by_gradient(TEAL, GREEN)
        preview1.next_to(preview_title, DOWN, buff=0.8).align_to(preview_title, LEFT)
        
        preview2 = TexText(
            r"• Electrical resistance and Ohm's law", 
            font_size=30
        ).set_color_by_gradient(TEAL, GREEN)
        preview2.next_to(preview1, DOWN, buff=0.4).align_to(preview1, LEFT)
        
        # self.play(FadeInByLetter(preview1))
        # self.wait(3)
        
        # self.play(FadeInByLetter(preview2))
        # self.wait(3)
        
        # Enhanced next lecture title
        next_lecture_title = TexText(r"Current, Resistance and Ohm's Law", font_size=44)
        next_lecture_title.set_color_by_gradient(YELLOW, GOLD)
        next_lecture_title.to_edge(BOTTOM).shift(DOWN*1.75)
        
        next_lecture_label = TexText(r"Next Lecture:", font_size=28)
        next_lecture_label.set_color_by_gradient(YELLOW, GOLD)
        next_lecture_label.next_to(next_lecture_title, UP, aligned_edge=LEFT, buff=0.3)
        
        # Fade out preview content and show next lecture title
        # self.play(
        #     FadeOut(preview_title),
        #     FadeOut(preview1),
        #     FadeOut(preview2)
        # )
        
        self.play(FadeInByLetter(next_lecture_label))  # ⏱️ t = 0:46.00
        self.wait(1)  # ⏱️ t = 0:47.00
        self.play(FadeInByLetter(next_lecture_title))  # ⏱️ t = 0:48.00
        self.wait(32)  # ⏱️ t = 0:49.00
        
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
        )  # ⏱️ t = 1:21.00
        self.wait(1)  # ⏱️ t = 1:22.00




class Batteries0(InteractiveScene):
    def construct(self):
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_5_Batteries/audio/batteries_intro_new.mp3')        

        # === PART 1: TITLE ===
        
        # Create title with gradient fill
        title = TexText("Batteries", font_size=48)
        title.set_color_by_gradient(YELLOW, GREEN)
        
        # Create surrounding rectangle
        title_rect = SurroundingRectangle(
            title, 
            color=YELLOW, 
            fill_color=GREEN, 
            fill_opacity=0.2,
            buff=0.2
        )
        title_group = VGroup(title_rect, title)
        title_group.to_edge(UP, buff=0.5)
        
        self.play(FadeIn(title_group))  # ⏱️ t = 0:00.00
        self.wait(1)  # ⏱️ t = 0:01.00
        
        # === PART 2: BATTERY SYMBOL AND CAPTION ===
        
        # Create vertical circuit diagram battery symbol
        line1 = Line(start=np.array([-0.3, -0.3, 0]), end=np.array([0.3, -0.3, 0]), stroke_width=3, color=WHITE)  # Small line (negative)
        line2 = Line(start=np.array([-0.5, -0.1, 0]), end=np.array([0.5, -0.1, 0]), stroke_width=3, color=WHITE)   # Large line (positive)
        line3 = Line(start=np.array([-0.3, 0.1, 0]), end=np.array([0.3, 0.1, 0]), stroke_width=3, color=WHITE)     # Small line
        line4 = Line(start=np.array([-0.5, 0.3, 0]), end=np.array([0.5, 0.3, 0]), stroke_width=3, color=WHITE)     # Large line
        
        # Small connecting line between the two middle lines
        connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), stroke_width=2, color=WHITE)
        
        circuit_battery = VGroup(line1, line2, line3, line4, connecting_line)
        circuit_battery.move_to(np.array([-2.5, 0.5, 0]))  # On left wire
        
        # Battery caption
        battery_caption = TexText("Battery", font_size=32, color=WHITE).set_color_by_gradient(YELLOW,GREEN)
        battery_caption.next_to(circuit_battery, RIGHT, buff=0.2)
        
        # Add + and - signs to battery
        circuit_plus = TexText("+", font_size=16, color=RED).set_color(RED)
        circuit_plus.next_to(line4, UP, buff=0.1).shift(0.15*RIGHT)
        
        circuit_minus = TexText(r"$-$", font_size=16, color=BLUE).set_color(BLUE)
        circuit_minus.next_to(line1, DOWN, buff=0.1).shift(0.15*RIGHT)
        
        # Show battery first
        self.play(
            FadeIn(circuit_battery),
            FadeIn(battery_caption),
            FadeIn(circuit_plus),
            FadeIn(circuit_minus)
        )  # ⏱️ t = 0:03.00
        self.wait(2)  # ⏱️ t = 0:04.00
        
        # === PART 3: COMPLETE CIRCUIT ===
        
        # Create connecting wires for circuit diagram
        wire_top_from_battery = Line(
            start=np.array([-2.5, 0.8, 0]),  # From top of battery
            end=np.array([-2.5, 2, 0]),     # Up from battery
            stroke_color=WHITE,
            stroke_width=4
        ).set_color(ORANGE)
        
        wire_bottom_from_battery = Line(
            start=np.array([-2.5, 0.2, 0]),  # From bottom of battery
            end=np.array([-2.5, -1.5, 0]),    # Down from battery
            stroke_color=WHITE,
            stroke_width=4
        ).set_color(ORANGE)
        
        wire_bottom_horizontal = Line(
            start=np.array([-2.5, -1.5, 0]),
            end=np.array([1.5, -1.5, 0]),   # Horizontal wire
            stroke_color=WHITE,
            stroke_width=4
        ).set_color(ORANGE)
        
        # Right vertical wire with gap for circuit components
        wire_right_vertical_bottom = Line(
            start=np.array([1.5, -1.5, 0]),
            end=np.array([1.5, -0.5, 0]),
            stroke_color=WHITE,
            stroke_width=4
        ).set_color(ORANGE)
        
        wire_right_vertical_top = Line(
            start=np.array([1.5, 0.5, 0]),
            end=np.array([1.5, 2, 0]),
            stroke_color=WHITE,
            stroke_width=4
        ).set_color(ORANGE)
        
        wire_top_horizontal = Line(
            start=np.array([1.5, 2, 0]),
            end=np.array([-2.5, 2, 0]),
            stroke_color=WHITE,
            stroke_width=4
        ).set_color(ORANGE)
        
        circuit_wires = VGroup(wire_top_from_battery, wire_bottom_from_battery, wire_bottom_horizontal, 
                              wire_right_vertical_bottom, wire_right_vertical_top, wire_top_horizontal)
        
        # Circuit components text with white box around it
        circuit_components_text = TexText("Circuit \\\\ components", font_size=24, color=BLACK)
        components_box = SurroundingRectangle(
            circuit_components_text,
            color=WHITE,
            fill_color=WHITE,
            fill_opacity=0,
            buff=0.2
        )
        components_group = VGroup(components_box, circuit_components_text)
        components_group.move_to(np.array([1.5, 0, 0]))  # In the gap on right wire
        battery_power_text = TexText("How does this \\\\ power things?", font_size=32, color=WHITE)
        battery_power_text.next_to(circuit_battery, LEFT, buff=0.3)

        # Show rest of circuit
        self.wait(1)  # ⏱️ t = 0:05.00
        self.play(
            FadeIn(circuit_wires),
            FadeIn(components_group),
            FadeInByLetter(battery_power_text)
        )  # ⏱️ t = 0:06.00
        self.wait(3)  # ⏱️ t = 0:07.00
        self.play(FadeOutByLetter(battery_power_text))  # ⏱️ t = 0:10.00
        self.wait(3)  # ⏱️ t = 0:11.00
        
        # === PART 4: "BUT WHY DOES IT MAKE ELECTRONS MOVE" TEXT ===
        
        question_text = TexText("But why does it make \\\\ electrons move...", font_size=32, color=WHITE)
        question_text.move_to(np.array([4, 1.5, 0]))
        question_text[16:25].set_color(BLUE_C)  # Color "electrons"
        
        self.play(FadeInByLetter(question_text))  # ⏱️ t = 0:14.00
        
        # === PART 5: ZOOM INSET (IDENTICAL TO REFERENCE) ===
        
        # Mark a point on the left vertical wire
        measurement_point = np.array([-2.5, 1.4, 0])  # On vertical part of left wire
        point_marker = TexText(r"$\times$", font_size=24, color=YELLOW)
        point_marker.move_to(measurement_point)
        point_marker.set_z_index(15)
        
        self.play(FadeIn(point_marker))  # ⏱️ t = 0:15.00
        
        # Create zoom box on left side
        zoom_box_center = np.array([-5, 0, 0])
        zoom_box = Rectangle(
            width=4, height=3,
            stroke_color=YELLOW,
            stroke_width=3,
            fill_opacity=0
        )
        zoom_box.move_to(zoom_box_center)
        
        # Create diagonal lines that meet exactly at the X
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
        
        self.play(
            ShowCreation(diagonal_line1),
            ShowCreation(diagonal_line2),
            ShowCreation(zoom_box),run_time=1
        )  # ⏱️ t = 0:16.00
        
        # Add "Not to scale" text below the zoom overlay
        scale_text = TexText(r"Not to scale", font_size=28, color=WHITE)
        scale_text.next_to(zoom_box, DOWN, buff=0.2)
        
        self.play(FadeInByLetter(scale_text))  # ⏱️ t = 0:17.00
        
        # === PART 6: ZOOMED-IN CONDUCTOR WITH MOVING ELECTRONS ===
        
        # Create conductor walls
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
        )  # ⏱️ t = 0:18.00
        
        # Set up electron drift with random walk (from negative to positive terminal)
        drift_speed = -0.8  # Positive direction (bottom to top)
        random_strength = 0.4
        
        def create_zoom_electron_updater(electron_mob):
            def electron_updater(mob, dt):
                current_pos = mob.get_center()
                
                # Drift component (bottom to top - from negative to positive)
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
        
        
        # === PART 7: "AT A CONSTANT RATE?" TEXT ===
        
        constant_rate_text = TexText("at a constant rate?", font_size=32, color=WHITE)
        constant_rate_text.next_to(question_text, DOWN, buff=0.2)
        
        self.play(FadeInByLetter(constant_rate_text))  # ⏱️ t = 0:19.00
        self.wait(3)  # ⏱️ t = 0:20.00
        
        # === PART 8: FADEOUT QUESTIONS AND REPLACE WITH LECTURE OUTLINE ===
        
        self.play(
            FadeOutByLetter(question_text),
            FadeOutByLetter(constant_rate_text)
        )  # ⏱️ t = 0:23.00
        
        # This lecture text
        lecture_text = TexText(r"\underline{This lecture:}", font_size=36, color=WHITE)
        lecture_text.move_to(np.array([4, 1.5, 0]))
        
        # How a battery works
        battery_works_text = TexText("How a battery works", font_size=32, color=WHITE)
        battery_works_text.next_to(lecture_text, DOWN, buff=0.4)
        battery_works_text[4:11].set_color_by_gradient(YELLOW,GREEN)
        
        # Electric Current
        current_text = TexText("Electric current", font_size=32, color=WHITE)
        current_text.next_to(battery_works_text, DOWN, buff=0.3)
        current_text.set_color(RED_A)
        
        self.play(FadeInByLetter(lecture_text))  # ⏱️ t = 0:24.00
        self.wait(0.5)  # ⏱️ t = 0:25.00
        
        self.play(FadeInByLetter(battery_works_text))  # ⏱️ t = 0:25.50
        self.wait(0.5)  # ⏱️ t = 0:26.50
        
        self.play(FadeInByLetter(current_text))  # ⏱️ t = 0:27.00
        self.wait(3)  # ⏱️ t = 0:28.00
        
        # === PART 9: FINAL FADEOUT ===
        
        # Clean up all electron updaters
        for electron in zoom_electrons:
            electron.clear_updaters()
        
        # Fade everything out
        regular_objects = [
            title_group, circuit_battery, battery_caption, circuit_plus, circuit_minus,
            circuit_wires, components_group, point_marker, diagonal_line1, diagonal_line2,
            zoom_box, scale_text, lecture_text, battery_works_text, current_text
        ]
        
        # GlowDot objects need FadeOut (they can't use UnDrawBorderThenFadeFill)
        glow_objects = []
        glow_objects.extend(zoom_electrons)
        glow_objects.append(nuclei_group)  # Add the entire nuclei_group directly
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')

        self.play(
            *[UnDrawBorderThenFadeFill(obj) for obj in regular_objects if obj in self.mobjects],
            *[FadeOut(obj) for obj in glow_objects if obj in self.mobjects],
            run_time=1
        )  # ⏱️ t = 0:31.00
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/SilenceMp3s/Silence 01 s.mp3')
        self.wait(1)  # ⏱️ t = 0:32.00




class Thumbnail(InteractiveScene):
    def construct(self):
        # self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_5_Batteries/audio/batteries_intro_new.mp3')        

        # === PART 1: TITLE ===
        
        # Create title with gradient fill
        title = TexText("Batteries", font_size=48)
        title.set_color_by_gradient(YELLOW, GREEN)
        
        # Create surrounding rectangle
        title_rect = SurroundingRectangle(
            title, 
            color=YELLOW, 
            fill_color=GREEN, 
            fill_opacity=0.2,
            buff=0.2
        )
        title_group = VGroup(title_rect, title)
        title_group.to_edge(UP, buff=0.5)
        
        self.play(FadeIn(title_group))  # ⏱️ t = 0:00.00
        self.wait(1)  # ⏱️ t = 0:01.00
        
        # === PART 2: BATTERY SYMBOL AND CAPTION ===
        
        def create_glowing_battery():
            # Base battery lines
            line1 = Line(start=np.array([-0.3, -0.3, 0]), end=np.array([0.3, -0.3, 0]), stroke_width=4, color=WHITE)
            line2 = Line(start=np.array([-0.5, -0.1, 0]), end=np.array([0.5, -0.1, 0]), stroke_width=4, color=WHITE)
            line3 = Line(start=np.array([-0.3, 0.1, 0]), end=np.array([0.3, 0.1, 0]), stroke_width=4, color=WHITE)
            line4 = Line(start=np.array([-0.5, 0.3, 0]), end=np.array([0.5, 0.3, 0]), stroke_width=4, color=WHITE)
            connecting_line = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), stroke_width=3, color=WHITE)
            
            # Create glow layers (multiple copies with increasing width and decreasing opacity)
            glow_layers = []
            glow_colors = [YELLOW, GREEN, BLUE_C]
            
            for i, glow_color in enumerate(glow_colors):
                glow_width = 8 + i * 6  # Increasing width for outer layers
                glow_opacity = 0.6 - i * 0.1  # Decreasing opacity
                
                glow_line1 = Line(start=np.array([-0.3, -0.3, 0]), end=np.array([0.3, -0.3, 0]), 
                                 stroke_width=glow_width, color=glow_color, stroke_opacity=glow_opacity)
                glow_line2 = Line(start=np.array([-0.5, -0.1, 0]), end=np.array([0.5, -0.1, 0]), 
                                 stroke_width=glow_width, color=glow_color, stroke_opacity=glow_opacity)
                glow_line3 = Line(start=np.array([-0.3, 0.1, 0]), end=np.array([0.3, 0.1, 0]), 
                                 stroke_width=glow_width, color=glow_color, stroke_opacity=glow_opacity)
                glow_line4 = Line(start=np.array([-0.5, 0.3, 0]), end=np.array([0.5, 0.3, 0]), 
                                 stroke_width=glow_width, color=glow_color, stroke_opacity=glow_opacity)
                glow_connecting = Line(start=np.array([0, -0.1, 0]), end=np.array([0, 0.1, 0]), 
                                      stroke_width=glow_width-1, color=glow_color, stroke_opacity=glow_opacity)
                
                glow_layer = VGroup(glow_line1, glow_line2, glow_line3, glow_line4, glow_connecting)
                glow_layer.set_z_index(10 - i)  # Lower z-index for glow layers
                glow_layers.append(glow_layer)
            
            # Main battery (highest z-index)
            main_battery = VGroup(line1, line2, line3, line4, connecting_line)
            main_battery.set_z_index(15)
            
            # Combine all layers
            glowing_battery = VGroup(*glow_layers, main_battery)
            return glowing_battery

        # Create glowing battery
        circuit_battery = create_glowing_battery()
        circuit_battery.move_to(np.array([-2.5, 0.5, 0]))
        
        # Battery caption
        battery_caption = TexText("Battery", font_size=32, color=WHITE).set_color_by_gradient(YELLOW,GREEN)
        battery_caption.next_to(circuit_battery, RIGHT, buff=0.2)
        
        # Enhanced glowing + and - signs
        def create_glowing_text(text, font_size=20, color=RED, glow_layers=3):
            """Create glowing text with multiple layers"""
            layers = []
            
            for i in range(glow_layers):
                glow_text = TexText(text, font_size=font_size + i*2, color=color)
                glow_text.set_stroke(width=2+i, opacity=0.6-i*0.15)
                glow_text.set_fill(opacity=0.8-i*0.2)
                glow_text.set_z_index(15-i)
                layers.append(glow_text)
            
            return VGroup(*layers)

        circuit_plus = create_glowing_text("+", 20, RED)
        circuit_plus.next_to(circuit_battery, UP, buff=0.3).shift(0.15*RIGHT)

        circuit_minus = create_glowing_text("-", 20, BLUE)  
        circuit_minus.next_to(circuit_battery, DOWN, buff=0.3).shift(0.15*RIGHT)
        
        # Add background glow around battery area
        def create_area_glow(center, width, height, color=BLUE_C, opacity=0.1):
            """Create a large, subtle glow around an area"""
            glow_rect = Rectangle(
                width=width*1.5, 
                height=height*1.5,
                fill_color=color,
                fill_opacity=opacity,
                stroke_opacity=0
            )
            glow_rect.move_to(center)
            glow_rect.set_z_index(1)  # Behind everything
            return glow_rect

        battery_area_glow = create_area_glow(circuit_battery.get_center(), 2, 2, YELLOW, 0.05)
        # self.add(battery_area_glow)
        
        # Pulsing glow updater for battery
        def create_pulsing_glow_updater(mob, base_glow=2.0, pulse_amplitude=1.0, pulse_frequency=2.0):
            """Create an updater that makes objects pulse with glow"""
            def pulse_updater(obj, dt):
                # Calculate pulsing glow factor
                time = self.time if hasattr(self, 'time') else 0  # Access scene time
                glow_factor = base_glow + pulse_amplitude * np.sin(pulse_frequency * 2 * np.pi * time)
                
                # Apply to all components that have stroke opacity
                def apply_glow_recursive(mobject, factor):
                    if hasattr(mobject, 'set_stroke') and hasattr(mobject, 'stroke_opacity'):
                        current_opacity = mobject.stroke_opacity
                        if current_opacity > 0:
                            mobject.set_stroke(opacity=min(1.0, current_opacity * factor))
                    
                    if hasattr(mobject, 'submobjects'):
                        for submob in mobject.submobjects:
                            apply_glow_recursive(submob, factor)
                
                apply_glow_recursive(obj, max(0.3, glow_factor / base_glow))
            
            return pulse_updater

        # Apply pulsing to battery 
        circuit_battery.add_updater(create_pulsing_glow_updater(circuit_battery, base_glow=2.0, pulse_amplitude=0.8, pulse_frequency=1.0))
        
        # Show battery first
        self.play(
            FadeIn(circuit_battery),
            FadeIn(battery_caption),
            # FadeIn(circuit_plus),
            # FadeIn(circuit_minus)
        )  # ⏱️ t = 0:03.00
        self.wait(2)  # ⏱️ t = 0:04.00
        
        # === PART 3: COMPLETE CIRCUIT ===
        
        # Create connecting wires for circuit diagram
        wire_top_from_battery = Line(
            start=np.array([-2.5, 0.8, 0]),  # From top of battery
            end=np.array([-2.5, 1.6, 0]),     # Up from battery
            stroke_color=WHITE,
            stroke_width=8
        ).set_color(ORANGE)
        
        wire_bottom_from_battery = Line(
            start=np.array([-2.5, 0.2, 0]),  # From bottom of battery
            end=np.array([-2.5, -1.5, 0]),    # Down from battery
            stroke_color=WHITE,
            stroke_width=8
        ).set_color(ORANGE)
        
        wire_bottom_horizontal = Line(
            start=np.array([-2.5, -1.5, 0]),
            end=np.array([1.5, -1.5, 0]),   # Horizontal wire
            stroke_color=WHITE,
            stroke_width=8
        ).set_color(ORANGE)
        
        # Right vertical wire with gap for circuit components
        wire_right_vertical_bottom = Line(
            start=np.array([1.5, -1.5, 0]),
            end=np.array([1.5, -1, 0]),
            stroke_color=WHITE,
            stroke_width=8
        ).set_color(ORANGE)
        
        wire_right_vertical_top = Line(
            start=np.array([1.5, 1, 0]),
            end=np.array([1.5, 1.6, 0]),
            stroke_color=WHITE,
            stroke_width=8
        ).set_color(ORANGE)
        
        wire_top_horizontal = Line(
            start=np.array([1.5, 1.6, 0]),
            end=np.array([-2.5, 1.6, 0]),
            stroke_color=WHITE,
            stroke_width=8
        ).set_color(ORANGE)
        
        circuit_wires = VGroup(wire_top_from_battery, wire_bottom_from_battery, wire_bottom_horizontal, 
                              wire_right_vertical_bottom, wire_right_vertical_top, wire_top_horizontal)
        
        # Circuit components text with white box around it
        circuit_components_text = TexText("Circuit \\\\ components", font_size=24, color=BLACK)
        components_box = Rectangle(
            height =1,
            width = 0.3,
            color=WHITE,
            fill_color=WHITE,
            fill_opacity=0
        )
        components_group = VGroup(components_box)
        components_group.move_to(np.array([1.5, 0, 0]))  # In the gap on right wire
        battery_power_text = TexText("How does this \\\\ power things?", font_size=32, color=WHITE)
        battery_power_text.next_to(circuit_battery, LEFT, buff=0.3)

        # Show rest of circuit
        self.wait(1)  # ⏱️ t = 0:05.00
        self.play(
            FadeIn(circuit_wires),
            FadeIn(components_group),
            FadeInByLetter(battery_power_text)
        )  # ⏱️ t = 0:06.00
        self.wait(3)  # ⏱️ t = 0:07.00
        self.play(FadeOutByLetter(battery_power_text))  # ⏱️ t = 0:10.00
        self.wait(3)  # ⏱️ t = 0:11.00
        
        # === PART 4: "BUT WHY DOES IT MAKE ELECTRONS MOVE" TEXT ===
        
        question_text = TexText("But why does it make \\\\ electrons move...", font_size=32, color=WHITE)
        question_text.move_to(np.array([4, 1.5, 0]))
        question_text[16:25].set_color(BLUE_C)  # Color "electrons"
        
        self.play(FadeInByLetter(question_text))  # ⏱️ t = 0:14.00
        
        # === PART 5: ZOOM INSET (IDENTICAL TO REFERENCE) ===
        
        # Mark a point on the left vertical wire
        measurement_point = np.array([-2.5, 1.4, 0])  # On vertical part of left wire
        point_marker = TexText(r"$\times$", font_size=24, color=YELLOW)
        point_marker.move_to(measurement_point)
        point_marker.set_z_index(15)
        
        self.play(FadeIn(point_marker))  # ⏱️ t = 0:15.00
        
        def create_glowing_zoom_box(center, width=4, height=3):
            # Base box
            main_box = Rectangle(width=width, height=height, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
            main_box.move_to(center)
            main_box.set_z_index(20)
            
            # Glow layers
            glow_boxes = []
            glow_colors = [YELLOW, GREEN, BLUE_C]
            
            for i, glow_color in enumerate(glow_colors):
                glow_width = 6 + i * 6
                glow_opacity = 0.7 - i * 0.2
                
                glow_box = Rectangle(
                    width=width, height=height,
                    stroke_color=glow_color,
                    stroke_width=glow_width,
                    stroke_opacity=glow_opacity,
                    fill_opacity=0
                )
                glow_box.move_to(center)
                glow_box.set_z_index(19 - i)
                glow_boxes.append(glow_box)
            
            return VGroup(*glow_boxes, main_box)

        # Create glowing zoom box
        zoom_box_center = np.array([-5, 0, 0])
        zoom_box = create_glowing_zoom_box(zoom_box_center)
        
        # Add background glow around zoom area
        zoom_area_glow = create_area_glow(zoom_box_center, 5, 4, BLUE_C, 0.05)
        # self.add(zoom_area_glow)
        
        # Create diagonal lines that meet exactly at the X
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
        
        self.play(
            ShowCreation(diagonal_line1),
            ShowCreation(diagonal_line2),
            ShowCreation(zoom_box),run_time=1
        )  # ⏱️ t = 0:16.00
        
        # Add "Not to scale" text below the zoom overlay
        scale_text = TexText(r"Not to scale", font_size=28, color=WHITE)
        scale_text.next_to(zoom_box, DOWN, buff=0.2)
        
        self.play(FadeInByLetter(scale_text))  # ⏱️ t = 0:17.00
        
        # === PART 6: ZOOMED-IN CONDUCTOR WITH MOVING ELECTRONS ===
        
        # Create conductor walls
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
        
        # Enhanced super glowing electrons
        def create_super_glowing_electron(radius=0.08):
            """Create electron with enhanced glow effect"""
            # Multiple glow layers
            glow_layers = []
            
            # Outer glow (largest, most transparent)
            outer_glow = GlowDot(radius=radius*3, color=BLUE_C, glow_factor=1.0)
            # outer_glow.set_fill(opacity=0.1)
            # outer_glow.set_stroke(opacity=0.2)
            
            # Middle glow
            middle_glow = GlowDot(radius=radius*2, color=BLUE_C, glow_factor=1.5)
            # middle_glow.set_fill(opacity=0.3)
            # middle_glow.set_stroke(opacity=0.4)
            
            # Inner glow
            inner_glow = GlowDot(radius=radius*1.5, color=BLUE_B, glow_factor=2.0)
            # inner_glow.set_fill(opacity=0.5)
            # inner_glow.set_stroke(opacity=0.6)
            
            # Core electron
            core_electron = GlowDot(radius=radius, color=BLUE_A, glow_factor=3.0)
            # core_electron.set_fill(opacity=0.9)
            # core_electron.set_stroke(opacity=1.0)
            
            # Set z-indices
            outer_glow.set_z_index(12)
            middle_glow.set_z_index(13)
            inner_glow.set_z_index(14)
            core_electron.set_z_index(15)
            
            return Group(outer_glow, middle_glow, inner_glow, core_electron)
        
        # Create drifting electrons in zoom box
        zoom_electrons = []
        num_zoom_electrons = 32
        
        # Get conductor boundaries
        conductor_left_x = zoom_box.get_left()[0] + 0.1
        conductor_right_x = zoom_box.get_right()[0] - 0.1
        conductor_top_y = zoom_box.get_top()[1] - 0.1
        conductor_bottom_y = zoom_box.get_bottom()[1] + 0.1
        
        for i in range(num_zoom_electrons):
            electron = create_super_glowing_electron()
            # Random initial positions
            x_pos = np.random.uniform(conductor_left_x, conductor_right_x)
            y_pos = np.random.uniform(conductor_bottom_y, conductor_top_y)
            electron.move_to(np.array([x_pos, y_pos, 0]))
            zoom_electrons.append(electron)
        
        self.play(
            FadeIn(nuclei_group),
            *[FadeIn(electron) for electron in zoom_electrons]
        )  # ⏱️ t = 0:18.00
        
        # Set up electron drift with random walk (from negative to positive terminal)
        drift_speed = -0.8  # Positive direction (bottom to top)
        random_strength = 0.4
        
        def create_zoom_electron_updater(electron_mob):
            def electron_updater(mob, dt):
                current_pos = mob.get_center()
                
                # Drift component (bottom to top - from negative to positive)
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
        
        # Electron pulsing glow updater
        def create_electron_pulsing_updater(electron_mob, base_glow=2.5, pulse_amplitude=1.0, pulse_frequency=1.5):
            def electron_pulse_updater(mob, dt):
                time = self.time if hasattr(self, 'time') else 0
                glow_factor = base_glow + pulse_amplitude * np.sin(pulse_frequency * 2 * np.pi * time + np.random.random() * 0.5)
                
                # Apply to all GlowDot components in the electron group
                for component in mob.submobjects if hasattr(mob, 'submobjects') else [mob]:
                    if hasattr(component, 'glow_factor'):
                        component.glow_factor = max(0.5, glow_factor)
                        
            return electron_pulse_updater
        
        # Add updaters to zoom electrons
        for electron in zoom_electrons:
            electron.add_updater(create_zoom_electron_updater(electron))
            electron.add_updater(create_electron_pulsing_updater(electron))
        
        # Enhanced title texts with glow
        def create_glowing_title(text, font_size=200, gradient_colors=[YELLOW, GREEN]):
            """Create glowing title text"""
            # Base text
            base_text = TexText(text, font_size=font_size, color=WHITE)
            base_text.set_color_by_gradient(*gradient_colors)
            base_text.set_z_index(20)
            
            # Glow layers
            glow_layers = []
            glow_colors = [YELLOW, GREEN, BLUE_C]
            
            for i, glow_color in enumerate(glow_colors):
                glow_text = TexText(text, font_size=font_size + i*4, color=glow_color)
                glow_text.set_stroke(width=4+i*2, opacity=0.4-i*0.1)
                glow_text.set_fill(opacity=0.1-i*0.03)
                glow_text.set_z_index(19-i)
                glow_layers.append(glow_text)
            
            return VGroup(*glow_layers, base_text)
        
        batteries_text1 = TexText(r"Batteries \&", font_size= 220)
        batteries_text1.to_edge(UP)
        batteries_text3 = TexText(r"$V, I=$ ?", font_size= 140).shift(4*RIGHT)
        batteries_text3[0].set_color(TEAL)
        batteries_text3[2].set_color(RED_A)

        batteries_text4 = TexText(r"$I=$ ?", font_size= 140).shift(2.5*RIGHT+0.5*DOWN)

        self.add(batteries_text3)
        
        batteries_text2 = TexText(r"Electric Current", font_size =220) 
        batteries_text2.to_edge(DOWN)
        
        # Add pulsing to title texts
        # batteries_text1.add_updater(create_pulsing_glow_updater(batteries_text1, base_glow=1.5, pulse_amplitude=0.5, pulse_frequency=0.8))
        # batteries_text2.add_updater(create_pulsing_glow_updater(batteries_text2, base_glow=1.5, pulse_amplitude=0.5, pulse_frequency=0.8))
        circuit_and_zoom_group = Group(
            circuit_battery,
            circuit_wires,
            components_group,
            point_marker,
            zoom_box,
            diagonal_line1,
            diagonal_line2,
            nuclei_group,
            zoom_electrons  # Unpack the electron list
        )

        for electron in zoom_electrons:
            electron.clear_updaters()

        self.play(circuit_battery.animate.shift(2.5*RIGHT),circuit_wires.animate.shift(2.5*RIGHT),components_group.animate.shift(2.5*RIGHT),point_marker.animate.shift(2.5*RIGHT),zoom_box.animate.shift(2.5*RIGHT),diagonal_line1.animate.shift(2.5*RIGHT),diagonal_line2.animate.shift(2.5*RIGHT),*[nuclei.animate.shift(2.5*RIGHT) for nuclei in nuclei_group],*[electron.animate.shift(2.5*RIGHT) for electron in zoom_electrons])
        self.remove(components_group,scale_text, battery_caption, question_text, title, title_rect)
        self.add(batteries_text1, batteries_text2)
        self.wait(1)





class Thumbnail2(InteractiveScene):
    def construct(self):
        # self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_5_Batteries/audio/batteries_intro_new.mp3')        

        # === PART 1: TITLE ===
        
        # Create title with gradient fill
        title = TexText("Batteries", font_size=48)
        title.set_color_by_gradient(YELLOW, GREEN)
        
        # Create surrounding rectangle
        title_rect = SurroundingRectangle(
            title, 
            color=YELLOW, 
            fill_color=GREEN, 
            fill_opacity=0.2,
            buff=0.2
        )
        title_group = VGroup(title_rect, title)
        title_group.to_edge(UP, buff=0.5)
        
        self.play(FadeIn(title_group))  # ⏱️ t = 0:00.00
        self.wait(1)  # ⏱️ t = 0:01.00
        
        # === PART 2: BATTERY SYMBOL AND CAPTION ===
        
        def create_glowing_battery():
            # Base battery lines
            line1 = Line(start=np.array([-0.5, -0.75, 0]), end=np.array([0.5, -0.75, 0]), stroke_width=12, color=WHITE)
            line2 = Line(start=np.array([-0.75, -0.25, 0]), end=np.array([0.75, -0.25, 0]), stroke_width=12, color=WHITE)
            line3 = Line(start=np.array([-0.5, 0.25, 0]), end=np.array([0.5, 0.25, 0]), stroke_width=12, color=WHITE)
            line4 = Line(start=np.array([-0.75, 0.75, 0]), end=np.array([0.75, 0.75, 0]), stroke_width=12, color=WHITE)
            connecting_line = Line(start=np.array([0, -0.25, 0]), end=np.array([0, 0.25, 0]), stroke_width=10, color=WHITE)
            line5 = Line(start=np.array([0, 0.75, 0]), end=np.array([0, 1.75, 0]), stroke_width=12, color=WHITE)
            line6 = Line(start=np.array([0, -0.75, 0]), end=np.array([0, -1.75, 0]), stroke_width=12, color=WHITE)
            # Create glow layers (multiple copies with increasing width and decreasing opacity)
            glow_layers = []
            glow_colors = [YELLOW, GREEN, BLUE_C]
            
            for i, glow_color in enumerate(glow_colors):
                glow_width = 15 + i * 12  # Increasing width for outer layers
                glow_opacity = 0.6 - i * 0.1  # Decreasing opacity
                
                glow_line1 = Line(start=np.array([-0.5, -0.75, 0]), end=np.array([0.5, -0.75, 0]), 
                                 stroke_width=glow_width, color=glow_color, stroke_opacity=glow_opacity)
                glow_line2 = Line(start=np.array([-0.75, -0.25, 0]), end=np.array([0.75, -0.25, 0]), 
                                 stroke_width=glow_width, color=glow_color, stroke_opacity=glow_opacity)
                glow_line3 = Line(start=np.array([-0.5, 0.25, 0]), end=np.array([0.5, 0.25, 0]), 
                                 stroke_width=glow_width, color=glow_color, stroke_opacity=glow_opacity)
                glow_line4 = Line(start=np.array([-0.75, 0.75, 0]), end=np.array([0.75, 0.75, 0]), 
                                 stroke_width=glow_width, color=glow_color, stroke_opacity=glow_opacity)
                glow_connecting = Line(start=np.array([0, -0.25, 0]), end=np.array([0, 0.25, 0]), 
                                      stroke_width=glow_width-1, color=glow_color, stroke_opacity=glow_opacity)
                glow_line5 = Line(start=np.array([0, 0.75, 0]), end=np.array([0, 1.75, 0]), 
                                 stroke_width=glow_width, color=glow_color, stroke_opacity=glow_opacity)
                glow_line6 = Line(start=np.array([0, -0.75, 0]), end=np.array([0, -1.75, 0]), 
                                 stroke_width=glow_width, color=glow_color, stroke_opacity=glow_opacity)
                glow_layer = VGroup(glow_line1, glow_line2, glow_line3, glow_line4, glow_line5, glow_line6, glow_connecting)
                glow_layer.set_z_index(10 - i)  # Lower z-index for glow layers
                glow_layers.append(glow_layer)
            
            # Main battery (highest z-index)
            main_battery = VGroup(line1, line2, line3, line4, line5, line6, connecting_line)
            main_battery.set_z_index(15)
            
            # Combine all layers
            glowing_battery = VGroup(*glow_layers, main_battery)
            return glowing_battery

        # Create glowing battery
        circuit_battery = create_glowing_battery().rotate(PI/2)
        circuit_battery.move_to(np.array([-2.5, 0.5, 0]))
        
        # Battery caption
        battery_caption = TexText("Battery", font_size=32, color=WHITE).set_color_by_gradient(YELLOW,GREEN)
        battery_caption.next_to(circuit_battery, RIGHT, buff=0.2)
        
        # Enhanced glowing + and - signs
        def create_glowing_text(text, font_size=20, color=RED, glow_layers=3):
            """Create glowing text with multiple layers"""
            layers = []
            
            for i in range(glow_layers):
                glow_text = TexText(text, font_size=font_size + i*2, color=color)
                glow_text.set_stroke(width=2+i, opacity=0.6-i*0.15)
                glow_text.set_fill(opacity=0.8-i*0.2)
                glow_text.set_z_index(15-i)
                layers.append(glow_text)
            
            return VGroup(*layers)

        circuit_plus = create_glowing_text("+", 20, RED)
        circuit_plus.next_to(circuit_battery, UP, buff=0.3).shift(0.15*RIGHT)

        circuit_minus = create_glowing_text("-", 20, BLUE)  
        circuit_minus.next_to(circuit_battery, DOWN, buff=0.3).shift(0.15*RIGHT)
        
        # Add background glow around battery area
        def create_area_glow(center, width, height, color=BLUE_C, opacity=0.1):
            """Create a large, subtle glow around an area"""
            glow_rect = Rectangle(
                width=width*1.5, 
                height=height*1.5,
                fill_color=color,
                fill_opacity=opacity,
                stroke_opacity=0
            )
            glow_rect.move_to(center)
            glow_rect.set_z_index(1)  # Behind everything
            return glow_rect

        battery_area_glow = create_area_glow(circuit_battery.get_center(), 2, 2, YELLOW, 0.05)
        # self.add(battery_area_glow)
        
        # Pulsing glow updater for battery
        def create_pulsing_glow_updater(mob, base_glow=2.0, pulse_amplitude=1.0, pulse_frequency=2.0):
            """Create an updater that makes objects pulse with glow"""
            def pulse_updater(obj, dt):
                # Calculate pulsing glow factor
                time = self.time if hasattr(self, 'time') else 0  # Access scene time
                glow_factor = base_glow + pulse_amplitude * np.sin(pulse_frequency * 2 * np.pi * time)
                
                # Apply to all components that have stroke opacity
                def apply_glow_recursive(mobject, factor):
                    if hasattr(mobject, 'set_stroke') and hasattr(mobject, 'stroke_opacity'):
                        current_opacity = mobject.stroke_opacity
                        if current_opacity > 0:
                            mobject.set_stroke(opacity=min(1.0, current_opacity * factor))
                    
                    if hasattr(mobject, 'submobjects'):
                        for submob in mobject.submobjects:
                            apply_glow_recursive(submob, factor)
                
                apply_glow_recursive(obj, max(0.3, glow_factor / base_glow))
            
            return pulse_updater

        # Apply pulsing to battery 
        circuit_battery.add_updater(create_pulsing_glow_updater(circuit_battery, base_glow=2.0, pulse_amplitude=0.8, pulse_frequency=1.0))
        
        # Show battery first
        self.play(
            FadeIn(circuit_battery),
            FadeIn(battery_caption),
            # FadeIn(circuit_plus),
            # FadeIn(circuit_minus)
        )  # ⏱️ t = 0:03.00
        self.wait(2)  # ⏱️ t = 0:04.00
        
        # === PART 3: COMPLETE CIRCUIT ===
        
        # Create connecting wires for circuit diagram
        wire_top_from_battery = Line(
            start=np.array([-2.5, 0.8, 0]),  # From top of battery
            end=np.array([-2.5, 1.6, 0]),     # Up from battery
            stroke_color=WHITE,
            stroke_width=4
        ).set_color(ORANGE)
        
        wire_bottom_from_battery = Line(
            start=np.array([-2.5, 0.2, 0]),  # From bottom of battery
            end=np.array([-2.5, -1.5, 0]),    # Down from battery
            stroke_color=WHITE,
            stroke_width=4
        ).set_color(ORANGE)
        
        wire_bottom_horizontal = Line(
            start=np.array([-2.5, -1.5, 0]),
            end=np.array([1.5, -1.5, 0]),   # Horizontal wire
            stroke_color=WHITE,
            stroke_width=4
        ).set_color(ORANGE)
        
        # Right vertical wire with gap for circuit components
        wire_right_vertical_bottom = Line(
            start=np.array([1.5, -1.5, 0]),
            end=np.array([1.5, -0.5, 0]),
            stroke_color=WHITE,
            stroke_width=4
        ).set_color(ORANGE)
        
        wire_right_vertical_top = Line(
            start=np.array([1.5, 0.5, 0]),
            end=np.array([1.5, 1.6, 0]),
            stroke_color=WHITE,
            stroke_width=4
        ).set_color(ORANGE)
        
        wire_top_horizontal = Line(
            start=np.array([1.5, 1.6, 0]),
            end=np.array([-2.5, 1.6, 0]),
            stroke_color=WHITE,
            stroke_width=4
        ).set_color(ORANGE)
        
        circuit_wires = VGroup(wire_top_from_battery, wire_bottom_from_battery)
        
        # Circuit components text with white box around it
        circuit_components_text = TexText("Circuit \\\\ components", font_size=24, color=BLACK)
        components_box = Rectangle(
            height =1,
            width = 0.3,
            color=WHITE,
            fill_color=WHITE,
            fill_opacity=0
        )
        components_group = VGroup(components_box)
        components_group.move_to(np.array([1.5, 0, 0]))  # In the gap on right wire
        battery_power_text = TexText("How does this \\\\ power things?", font_size=32, color=WHITE)
        battery_power_text.next_to(circuit_battery, LEFT, buff=0.3)

        # Show rest of circuit
        self.wait(1)  # ⏱️ t = 0:05.00
        self.play(
            # FadeIn(circuit_wires),
            # FadeIn(components_group),
            FadeInByLetter(battery_power_text)
        )  # ⏱️ t = 0:06.00
        self.wait(3)  # ⏱️ t = 0:07.00
        self.play(FadeOutByLetter(battery_power_text))  # ⏱️ t = 0:10.00
        self.wait(3)  # ⏱️ t = 0:11.00
        
        # === PART 4: "BUT WHY DOES IT MAKE ELECTRONS MOVE" TEXT ===
        
        question_text = TexText("But why does it make \\\\ electrons move...", font_size=32, color=WHITE)
        question_text.move_to(np.array([4, 1.5, 0]))
        question_text[16:25].set_color(BLUE_C)  # Color "electrons"
        
        self.play(FadeInByLetter(question_text))  # ⏱️ t = 0:14.00
        
        # === PART 5: ZOOM INSET (IDENTICAL TO REFERENCE) ===
        
        # Mark a point on the left vertical wire
        measurement_point = np.array([0.5, 0, 0])  # On vertical part of left wire
        point_marker = TexText(r"$\times$", font_size=48, color=YELLOW)
        point_marker.move_to(measurement_point)
        point_marker.set_z_index(15)
        
        self.play(FadeIn(point_marker))  # ⏱️ t = 0:15.00
        
        def create_glowing_zoom_box(center, width=4, height=3):
            # Base box
            main_box = Rectangle(width=width, height=height, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
            main_box.move_to(center)
            main_box.set_z_index(20)
            
            # Glow layers
            glow_boxes = []
            glow_colors = [YELLOW, GREEN, BLUE_C]
            
            for i, glow_color in enumerate(glow_colors):
                glow_width = 6 + i * 6
                glow_opacity = 0.7 - i * 0.2
                
                glow_box = Rectangle(
                    width=width, height=height,
                    stroke_color=glow_color,
                    stroke_width=glow_width,
                    stroke_opacity=glow_opacity,
                    fill_opacity=0
                )
                glow_box.move_to(center)
                glow_box.set_z_index(19 - i)
                glow_boxes.append(glow_box)
            
            return VGroup(*glow_boxes, main_box)

        # Create glowing zoom box
        zoom_box_center = np.array([4, 0, 0])
        zoom_box = create_glowing_zoom_box(zoom_box_center)
        
        # Add background glow around zoom area
        zoom_area_glow = create_area_glow(zoom_box_center, 5, 4, BLUE_C, 0.05)
        self.add(zoom_area_glow)
        
        # Create diagonal lines that meet exactly at the X
        diagonal_line1 = Line(
            start=measurement_point,
            end=zoom_box.get_corner(DL),
            stroke_color=YELLOW,
            stroke_width=12
        )
        
        diagonal_line2 = Line(
            start=measurement_point,
            end=zoom_box.get_corner(UL),
            stroke_color=YELLOW,
            stroke_width=12
        )
        
        self.play(
            ShowCreation(diagonal_line1),
            ShowCreation(diagonal_line2),
            ShowCreation(zoom_box),run_time=1
        )  # ⏱️ t = 0:16.00
        
        # Add "Not to scale" text below the zoom overlay
        scale_text = TexText(r"Not to scale", font_size=28, color=WHITE)
        scale_text.next_to(zoom_box, DOWN, buff=0.2)
        
        self.play(FadeInByLetter(scale_text))  # ⏱️ t = 0:17.00
        
        # === PART 6: ZOOMED-IN CONDUCTOR WITH MOVING ELECTRONS ===
        
        # Create conductor walls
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
        
        # Enhanced super glowing electrons
        def create_super_glowing_electron(radius=0.08):
            """Create electron with enhanced glow effect"""
            # Multiple glow layers
            glow_layers = []
            
            # Outer glow (largest, most transparent)
            outer_glow = GlowDot(radius=radius*3, color=BLUE_C, glow_factor=1.0)
            # outer_glow.set_fill(opacity=0.1)
            # outer_glow.set_stroke(opacity=0.2)
            
            # Middle glow
            middle_glow = GlowDot(radius=radius*2, color=BLUE_C, glow_factor=1.5)
            # middle_glow.set_fill(opacity=0.3)
            # middle_glow.set_stroke(opacity=0.4)
            
            # Inner glow
            inner_glow = GlowDot(radius=radius*1.5, color=BLUE_B, glow_factor=2.0)
            # inner_glow.set_fill(opacity=0.5)
            # inner_glow.set_stroke(opacity=0.6)
            
            # Core electron
            core_electron = GlowDot(radius=radius, color=BLUE_A, glow_factor=3.0)
            # core_electron.set_fill(opacity=0.9)
            # core_electron.set_stroke(opacity=1.0)
            
            # Set z-indices
            outer_glow.set_z_index(12)
            middle_glow.set_z_index(13)
            inner_glow.set_z_index(14)
            core_electron.set_z_index(15)
            
            return Group(outer_glow, middle_glow, inner_glow, core_electron)
        
        # Create drifting electrons in zoom box
        zoom_electrons = []
        num_zoom_electrons = 32
        
        # Get conductor boundaries
        conductor_left_x = zoom_box.get_left()[0] + 0.1
        conductor_right_x = zoom_box.get_right()[0] - 0.1
        conductor_top_y = zoom_box.get_top()[1] - 0.1
        conductor_bottom_y = zoom_box.get_bottom()[1] + 0.1
        
        for i in range(num_zoom_electrons):
            electron = create_super_glowing_electron()
            # Random initial positions
            x_pos = np.random.uniform(conductor_left_x, conductor_right_x)
            y_pos = np.random.uniform(conductor_bottom_y, conductor_top_y)
            electron.move_to(np.array([x_pos, y_pos, 0]))
            zoom_electrons.append(electron)
        
        self.play(
            FadeIn(nuclei_group),
            *[FadeIn(electron) for electron in zoom_electrons]
        )  # ⏱️ t = 0:18.00
        
        # Set up electron drift with random walk (from negative to positive terminal)
        drift_speed = -0.8  # Positive direction (bottom to top)
        random_strength = 0.4
        
        def create_zoom_electron_updater(electron_mob):
            def electron_updater(mob, dt):
                current_pos = mob.get_center()
                
                # Drift component (bottom to top - from negative to positive)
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
        
        # Electron pulsing glow updater
        def create_electron_pulsing_updater(electron_mob, base_glow=2.5, pulse_amplitude=1.0, pulse_frequency=1.5):
            def electron_pulse_updater(mob, dt):
                time = self.time if hasattr(self, 'time') else 0
                glow_factor = base_glow + pulse_amplitude * np.sin(pulse_frequency * 2 * np.pi * time + np.random.random() * 0.5)
                
                # Apply to all GlowDot components in the electron group
                for component in mob.submobjects if hasattr(mob, 'submobjects') else [mob]:
                    if hasattr(component, 'glow_factor'):
                        component.glow_factor = max(0.5, glow_factor)
                        
            return electron_pulse_updater
        
        # Add updaters to zoom electrons
        for electron in zoom_electrons:
            electron.add_updater(create_zoom_electron_updater(electron))
            electron.add_updater(create_electron_pulsing_updater(electron))
        
        # Enhanced title texts with glow
        def create_glowing_title(text, font_size=200, gradient_colors=[YELLOW, GREEN]):
            """Create glowing title text"""
            # Base text
            base_text = TexText(text, font_size=font_size, color=WHITE)
            base_text.set_color_by_gradient(*gradient_colors)
            base_text.set_z_index(20)
            
            # Glow layers
            glow_layers = []
            glow_colors = [YELLOW, GREEN, BLUE_C]
            
            for i, glow_color in enumerate(glow_colors):
                glow_text = TexText(text, font_size=font_size + i*4, color=glow_color)
                glow_text.set_stroke(width=4+i*2, opacity=0.4-i*0.1)
                glow_text.set_fill(opacity=0.1-i*0.03)
                glow_text.set_z_index(19-i)
                glow_layers.append(glow_text)
            
            return VGroup(*glow_layers, base_text)
        
        batteries_text1 = TexText(r"Batteries \&", font_size= 220)
        batteries_text1.to_edge(UP)
        batteries_text3 = TexText(r"$V=$ ?", font_size= 220)

        
        batteries_text2 = TexText(r"Electric Current", font_size =220) 
        batteries_text2.to_edge(DOWN)
        
        # Add pulsing to title texts
        # batteries_text1.add_updater(create_pulsing_glow_updater(batteries_text1, base_glow=1.5, pulse_amplitude=0.5, pulse_frequency=0.8))
        # batteries_text2.add_updater(create_pulsing_glow_updater(batteries_text2, base_glow=1.5, pulse_amplitude=0.5, pulse_frequency=0.8))
        circuit_and_zoom_group = Group(
            battery_area_glow,
            zoom_area_glow,
            circuit_battery,
            circuit_wires,
            components_group,
            point_marker,
            zoom_box,
            diagonal_line1,
            diagonal_line2,
            nuclei_group,
            zoom_electrons  # Unpack the electron list
        )

        for electron in zoom_electrons:
            electron.clear_updaters()

        self.wait(1)
        self.play(battery_area_glow.animate.shift(2.5*RIGHT),zoom_area_glow.animate.shift(2.5*RIGHT),circuit_battery.animate.shift(2.5*RIGHT),circuit_wires.animate.shift(2.5*RIGHT),components_group.animate.shift(2.5*RIGHT),point_marker.animate.shift(2.5*RIGHT),zoom_box.animate.shift(2.5*RIGHT),diagonal_line1.animate.shift(2.5*RIGHT),diagonal_line2.animate.shift(2.5*RIGHT),*[nuclei.animate.shift(2.5*RIGHT) for nuclei in nuclei_group],*[electron.animate.shift(2.5*RIGHT) for electron in zoom_electrons])
        self.remove(scale_text, battery_caption, question_text, title, title_rect)
        self.add(batteries_text1, batteries_text2)
        self.wait(1)

