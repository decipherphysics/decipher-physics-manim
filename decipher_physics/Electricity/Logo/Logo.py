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
        current_path.set_stroke(color='#111111', width=1.5, opacity=1.0)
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
                new_path.set_stroke(color='#FFFFFF', width=1.5, opacity=1.0)
                
                # Update the path
                self.remove(current_path)
                current_path = new_path
                self.add(current_path)
            
            # Update camera position
            phi, theta, gamma = get_camera_angles(i)
            self.camera.frame.reorient(theta, phi, gamma)
            
            # Animate in text after 75% of the animation
            if i >= int(n_frames * 0.75) and not text_animated:

                text_animated = True
            
            # Wait for the frame duration
            self.wait(frame_duration)
        
        self.add(new_path)
        # Hold the final frame for a moment
        # self.play(FadeInByLetter(title_text),FadeInByLetter(subtitle_text))  # ⏱️ t = 0:00.00
        self.wait(1)  # ⏱️ t = 0:01.00
        # self.play(FadeOut(title_text),FadeOut(subtitle_text),FadeOut(new_path),run_time=1)  # ⏱️ t = 0:02.00


class IntroSceneSimple(InteractiveScene):
    def construct(self):
        # Set black background
        self.camera.background_color = "#111111"
        
        # Set up camera similar to Introscene
        self.camera.frame.set_focal_distance(100)
        self.camera.frame.set_width(20)
        self.camera.frame.set_height(15)
        
        # Create text (same as Introscene)
        title_text = TexText("DECIPHER PHYSICS", font_size=60, color=WHITE).fix_in_frame().shift(2.5*DOWN)
        subtitle_text = TexText("PHYSICS VISUALISED", 
                           font_size=32, color=GREY_A).fix_in_frame().next_to(title_text, DOWN, buff=0.3)
        
        # Import logo image
        logo_image = ImageMobject("Logo_white.png")
        logo_image.fix_in_frame()
        logo_image.scale(0.5)  # Scale it down
        logo_image.next_to(title_text, UP, buff=0.1).shift(0.5*DOWN)  # Position just above the text
        
        # Fade in everything

        group = Group(title_text,subtitle_text,logo_image).shift(2.25*UP)

        self.add(group)
        # self.play(
        #     FadeIn(logo_image),
        #     FadeInByLetter(title_text),
        #     FadeInByLetter(subtitle_text),
        #     run_time=2.0
        # )
        self.wait(1)

