from manimlib import *
import numpy as np
import math
from typing import TYPE_CHECKING
from manimlib.mobject.three_dimensions import Arrow3D, Cylinder, Prism, add_surface_grid
from manimlib.mobject.types.surface import ParametricSurface
from manimlib.utils.space_ops import get_norm, normalize
from manimlib.animation.indication import HazeAround


class Generator4(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        
        # Color definitions
        red_block_color = "#E63946"  # Vibrant red
        blue_block_color = "#219EBC"  # Vibrant blue
        purple_field_color = PURPLE_A
        orange_vector_color = "#FF8C42"  # Orange
        
        # Block dimensions
        block_width = 1.5
        block_height = 1.5
        block_depth = 1.5
        block_separation = 4.0
        scene_center = np.array([0, 0, 0])
        
        # Left block (N - red)
        left_block_center = scene_center + LEFT * (block_separation / 2 + block_width / 2)
        
        def create_block_with_text(width, height, depth, color, text_char):
            """Create a 3D block with text on all 6 faces"""
            block = Group()
            
            # Front face (facing camera, positive y)
            def front_face(u, v):
                return np.array([u, depth/2, v])
            front = ParametricSurface(
                uv_func=front_face,
                u_range=(-width/2, width/2),
                v_range=(-height/2, height/2),
                resolution=(16, 16),
                color=color
            )
            front.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            block.add(front)
            
            # Back face (negative y)
            def back_face(u, v):
                return np.array([u, -depth/2, v])
            back = ParametricSurface(
                uv_func=back_face,
                u_range=(-width/2, width/2),
                v_range=(-height/2, height/2),
                resolution=(16, 16),
                color=color
            )
            back.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            block.add(back)
            
            # Top face
            def top_face(u, v):
                return np.array([u, v, height/2])
            top = ParametricSurface(
                uv_func=top_face,
                u_range=(-width/2, width/2),
                v_range=(-depth/2, depth/2),
                resolution=(16, 8),
                color=color
            )
            top.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            block.add(top)
            
            # Bottom face
            def bottom_face(u, v):
                return np.array([u, v, -height/2])
            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width/2, width/2),
                v_range=(-depth/2, depth/2),
                resolution=(16, 8),
                color=color
            )
            bottom.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            block.add(bottom)
            
            # Left face (negative x)
            def left_face(u, v):
                return np.array([-width/2, u, v])
            left = ParametricSurface(
                uv_func=left_face,
                u_range=(-depth/2, depth/2),
                v_range=(-height/2, height/2),
                resolution=(8, 16),
                color=color
            )
            left.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            block.add(left)
            
            # Right face (positive x)
            def right_face(u, v):
                return np.array([width/2, u, v])
            right = ParametricSurface(
                uv_func=right_face,
                u_range=(-depth/2, depth/2),
                v_range=(-height/2, height/2),
                resolution=(8, 16),
                color=color
            )
            right.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            block.add(right)
            
            # Create text labels for all 6 faces
            # Front face (y = depth/2)
            front_text = Tex(text_char, font_size=48, color=WHITE)
            front_text.fix_in_frame()
            
            # Back face (y = -depth/2)
            back_text = Tex(text_char, font_size=48, color=WHITE)
            back_text.fix_in_frame()
            
            # Top face (z = height/2)
            top_text = Tex(text_char, font_size=48, color=WHITE)
            top_text.fix_in_frame()
            
            # Bottom face (z = -height/2)
            bottom_text = Tex(text_char, font_size=48, color=WHITE)
            bottom_text.fix_in_frame()
            
            # Left face (x = -width/2)
            left_text = Tex(text_char, font_size=48, color=WHITE)
            left_text.fix_in_frame()
            
            # Right face (x = width/2)
            right_text = Tex(text_char, font_size=48, color=WHITE)
            right_text.fix_in_frame()
            
            text_labels = Group(front_text, back_text, top_text, bottom_text, left_text, right_text)
            
            return block, text_labels
        
        # Create blocks
        n_block, n_text_labels = create_block_with_text(block_width, block_height, block_depth, red_block_color, "N")
        n_block.move_to(left_block_center)
        n_text_group = Group(*n_text_labels)
        
        # Right block (S - blue)
        right_block_center = scene_center + RIGHT * (block_separation / 2 + block_width / 2)
        s_block, s_text_labels = create_block_with_text(block_width, block_height, block_depth, blue_block_color, "S")
        s_block.move_to(right_block_center)
        s_text_group = Group(*s_text_labels)
        
        # Position text labels relative to block centers
        frame = self.camera.frame
        
        # N block text labels - position relative to block center
        n_center_3d = left_block_center
        n_text_labels_list = list(n_text_labels)
        
        # Front face (positive y)
        n_text_labels_list[0].move_to(frame.from_fixed_frame_point(n_center_3d + np.array([0, block_depth/2 + 0.1, 0])))
        # Back face (negative y)
        n_text_labels_list[1].move_to(frame.from_fixed_frame_point(n_center_3d + np.array([0, -block_depth/2 - 0.1, 0])))
        # Top face (positive z)
        n_text_labels_list[2].move_to(frame.from_fixed_frame_point(n_center_3d + np.array([0, 0, block_height/2 + 0.1])))
        # Bottom face (negative z)
        n_text_labels_list[3].move_to(frame.from_fixed_frame_point(n_center_3d + np.array([0, 0, -block_height/2 - 0.1])))
        # Left face (negative x)
        n_text_labels_list[4].move_to(frame.from_fixed_frame_point(n_center_3d + np.array([-block_width/2 - 0.1, 0, 0])))
        # Right face (positive x)
        n_text_labels_list[5].move_to(frame.from_fixed_frame_point(n_center_3d + np.array([block_width/2 + 0.1, 0, 0])))
        
        # S block text labels
        s_center_3d = right_block_center
        s_text_labels_list = list(s_text_labels)
        
        # Front face (positive y)
        s_text_labels_list[0].move_to(frame.from_fixed_frame_point(s_center_3d + np.array([0, block_depth/2 + 0.1, 0])))
        # Back face (negative y)
        s_text_labels_list[1].move_to(frame.from_fixed_frame_point(s_center_3d + np.array([0, -block_depth/2 - 0.1, 0])))
        # Top face (positive z)
        s_text_labels_list[2].move_to(frame.from_fixed_frame_point(s_center_3d + np.array([0, 0, block_height/2 + 0.1])))
        # Bottom face (negative z)
        s_text_labels_list[3].move_to(frame.from_fixed_frame_point(s_center_3d + np.array([0, 0, -block_height/2 - 0.1])))
        # Left face (negative x)
        s_text_labels_list[4].move_to(frame.from_fixed_frame_point(s_center_3d + np.array([-block_width/2 - 0.1, 0, 0])))
        # Right face (positive x)
        s_text_labels_list[5].move_to(frame.from_fixed_frame_point(s_center_3d + np.array([block_width/2 + 0.1, 0, 0])))
        
        # Fade in blocks with text
        self.play(
            DrawMeshThenFill3D(n_block),
            DrawMeshThenFill3D(s_block),
            FadeIn(n_text_group),
            FadeIn(s_text_group),
            run_time=1.5
        )
        self.wait(1.0)
        
        # === ANIMATE DRAWING OF FIELD LINES ===
        # Field lines from N block (left) to S block (right)
        # Field lines go from the right face of N block to left face of S block
        num_field_lines_x = 5
        num_field_lines_z = 5
        field_line_spacing_x = block_height / (num_field_lines_x + 1)
        field_line_spacing_z = block_depth / (num_field_lines_z + 1)
        
        field_lines = Group()
        
        # Calculate start and end positions for field lines
        n_right_face_center = left_block_center + np.array([block_width/2, 0, 0])
        s_left_face_center = right_block_center + np.array([-block_width/2, 0, 0])
        
        for i in range(num_field_lines_x):
            for j in range(num_field_lines_z):
                # Offset from center of face
                z_offset = -block_height/2 + (i + 1) * field_line_spacing_x
                y_offset = -block_depth/2 + (j + 1) * field_line_spacing_z
                
                start_pos = n_right_face_center + np.array([0, y_offset, z_offset])
                end_pos = s_left_face_center + np.array([0, y_offset, z_offset])
                
                # Create field line as Cylinder (like in CEnergy)
                field_line_length = np.linalg.norm(end_pos - start_pos)
                direction = normalize(end_pos - start_pos)
                
                field_line = Cylinder(
                    radius=0.06,
                    height=field_line_length,
                    axis=direction,
                    color=purple_field_color,
                    resolution=(8, 4)
                )
                field_line.move_to(start_pos + direction * field_line_length / 2)
                field_line.set_opacity(0.0)  # Start invisible for animation
                field_lines.add(field_line)
        
        self.add(field_lines)
        
        # Animate drawing field lines (fade in)
        def fade_in_field_lines(mob, alpha):
            for line in field_lines:
                line.set_opacity(alpha)
        
        dummy_field = Dot().set_opacity(0)
        self.add(dummy_field)
        self.play(
            UpdateFromAlphaFunc(dummy_field, fade_in_field_lines, run_time=2.0)
        )
        self.remove(dummy_field)
        self.wait(1.0)
        
        # === FADE IN VERTICAL PLANE WITH MESH ===
        plane_center = scene_center
        plane_size = 1.5
        plane_normal_initial = RIGHT.copy()  # Plane initially vertical, normal pointing right (along field)
        
        def auxiliary_plane(u, v):
            # Plane in y-z plane (vertical), centered at origin
            # u goes along y, v goes along z
            return plane_center + np.array([0, u, v])
        
        surface_plane_obj = ParametricSurface(
            uv_func=auxiliary_plane,
            u_range=(-plane_size / 2, plane_size / 2),
            v_range=(-plane_size / 2, plane_size / 2),
            resolution=(10, 10),
            color=WHITE
        )
        surface_plane_obj.set_opacity(0.35)
        surface_plane_obj.set_shading(reflectiveness=0.2, gloss=0.1, shadow=0.1)
        
        surface_mesh = add_surface_grid(
            surface_plane_obj,
            grid_resolution=(4, 4),
            grid_color=WHITE,
            grid_opacity=0.5,
            grid_stroke_width=0.4,
            normal_nudge=1e-2
        )
        
        self.play(
            DrawMeshThenFill3D(surface_plane_obj),
            FadeIn(surface_mesh),
            run_time=1.0
        )
        self.wait(0.5)
        
        # === FADE IN EQUATION ===
        flux_equation = Tex(
            r"\Phi_B = \int_S \vec{B} \cdot \vec{dA}",
            font_size=36,
            color=WHITE,
            t2c={r"\Phi_B": PURPLE_A, r"\vec{B}": PURPLE_A, r"\vec{dA}": ORANGE}
        )
        flux_equation.fix_in_frame()
        flux_equation.move_to(np.array([4.5, 2.5, 0]))  # Upper right
        self.play(FadeInByLetter(flux_equation), run_time=1.0)
        self.wait(0.5)
        
        # === FADE OUT ALL FIELD LINES EXCEPT CENTER ONE ===
        center_field_line = field_lines[num_field_lines_x * (num_field_lines_x // 2) + (num_field_lines_z // 2)]
        
        field_lines_to_fade = Group(*[line for line in field_lines if line != center_field_line])
        self.play(FadeOut(field_lines_to_fade), run_time=1.0)
        self.wait(0.5)
        
        # === FADE IN ORANGE NORMAL VECTOR ===
        area_vector_length = 0.6
        initial_normal = RIGHT.copy()  # Normal points along field direction (right)
        area_vector_arrow = Arrow3D(
            start=plane_center,
            end=plane_center + initial_normal * area_vector_length,
            thickness=0.09,
            height=0.18,
            base_radius=0.09,
            color=orange_vector_color
        )
        area_vector_arrow.set_color(orange_vector_color)
        
        self.play(DrawMeshThenFill3D(area_vector_arrow), run_time=1.0)
        self.wait(1.0)
        
        # === "How to vary Φ_B:" TEXT ===
        how_to_vary_text = TexText("How to vary $\\Phi_B$:", font_size=32, color=WHITE)
        how_to_vary_text.fix_in_frame()
        how_to_vary_text.next_to(flux_equation, DOWN, buff=0.5)
        self.play(FadeInByLetter(how_to_vary_text), run_time=1.0)
        self.wait(0.5)
        
        # === HIGHLIGHT FIELD LINES AND BLOCKS, WRITE "Vary B" ===
        blocks_group = Group(n_block, s_block, center_field_line)
        
        self.play(HazeAround(blocks_group, run_time=1.0))
        vary_b_text = TexText("Vary $B$", font_size=28, color=WHITE)
        vary_b_text.fix_in_frame()
        vary_b_text.next_to(how_to_vary_text, DOWN, buff=0.4)
        self.play(
            FadeInByLetter(vary_b_text),
            run_time=1.0
        )
        self.wait(0.5)
        
        # Unhighlight
        self.wait(1.0)  # Pause to show highlight
        
        # === HIGHLIGHT PLANE AND VECTOR, WRITE "Vary A" ===
        plane_group = Group(surface_plane_obj, surface_mesh, area_vector_arrow)
        self.play(HazeAround(plane_group, run_time=1.0))
        vary_a_text = TexText("Vary $A$", font_size=28, color=WHITE)
        vary_a_text.fix_in_frame()
        vary_a_text.next_to(vary_b_text, DOWN, buff=0.3)
        self.play(
            FadeInByLetter(vary_a_text),
            run_time=1.0
        )
        self.wait(0.5)
        
        # === ROTATE PLANE 90 DEGREES CLOCKWISE (PERPENDICULAR TO FIELD) ===
        # Rotate plane and arrow around UP axis (clockwise when viewed from above)
        rotation_axis = UP
        rotation_angle = -90 * DEGREES  # Negative for clockwise
        
        # Store rotation center
        rotation_center = plane_center
        
        self.play(
            Rotate(surface_plane_obj, rotation_angle, axis=rotation_axis, about_point=rotation_center),
            Rotate(surface_mesh, rotation_angle, axis=rotation_axis, about_point=rotation_center),
            Rotate(area_vector_arrow, rotation_angle, axis=rotation_axis, about_point=rotation_center),
            run_time=2.0
        )
        self.wait(0.5)
        
        # === WRITE "Vary θ" TEXT ===
        vary_theta_text = TexText(
            r"Vary $\theta$ (angle between $\vec{B}$ and $\vec{A}$)",
            font_size=28,
            color=WHITE,
            t2c={r"$\vec{B}$": PURPLE_A, r"$\vec{A}$": ORANGE}
        )
        vary_theta_text.fix_in_frame()
        vary_theta_text.next_to(vary_a_text, DOWN, buff=0.3)
        self.play(FadeInByLetter(vary_theta_text), run_time=1.0)
        self.wait(0.5)
        
        # === ROTATE PLANE AND VECTOR BACK ===
        self.play(
            Rotate(surface_plane_obj, -rotation_angle, axis=rotation_axis, about_point=rotation_center),
            Rotate(surface_mesh, -rotation_angle, axis=rotation_axis, about_point=rotation_center),
            Rotate(area_vector_arrow, -rotation_angle, axis=rotation_axis, about_point=rotation_center),
            run_time=2.0
        )
        self.wait(1.0)
        
        # === DRAW PARENTHESES AND LABELS ===
        # Large parenthesis } to the right of "Vary B" and "Vary A"
        vary_b_a_group = VGroup(vary_b_text, vary_a_text)
        large_brace = Tex(r"\}", font_size=200, color=WHITE)
        large_brace.fix_in_frame()
        large_brace.next_to(vary_b_a_group, RIGHT, buff=0.3)
        # Center vertically with the group
        large_brace.move_to(np.array([large_brace.get_center()[0], vary_b_a_group.get_center()[1], 0]))
        
        difficult_text = TexText("Difficult", font_size=28, color=WHITE)
        difficult_text.fix_in_frame()
        difficult_text.next_to(large_brace, RIGHT, buff=0.3)
        
        self.play(
            DrawBorderThenFill(large_brace),
            FadeInByLetter(difficult_text),
            run_time=1.0
        )
        self.wait(0.5)
        
        # Smaller parenthesis } to the right of "Vary θ"
        small_brace = Tex(r"\}", font_size=120, color=WHITE)
        small_brace.fix_in_frame()
        small_brace.next_to(vary_theta_text, RIGHT, buff=0.3)
        # Align with vary_theta_text center
        small_brace.move_to(np.array([small_brace.get_center()[0], vary_theta_text.get_center()[1], 0]))
        
        easy_text = TexText("Easy", font_size=28, color=WHITE)
        easy_text.fix_in_frame()
        easy_text.next_to(small_brace, RIGHT, buff=0.3)
        
        self.play(
            DrawBorderThenFill(small_brace),
            FadeInByLetter(easy_text),
            run_time=1.0
        )
        self.wait(1.0)
        
        # === FULL ROTATION OF PLANE AND VECTOR (2π) ===
        full_rotation_angle = 2 * PI
        self.play(
            Rotate(surface_plane_obj, full_rotation_angle, axis=rotation_axis, about_point=rotation_center),
            Rotate(surface_mesh, full_rotation_angle, axis=rotation_axis, about_point=rotation_center),
            Rotate(area_vector_arrow, full_rotation_angle, axis=rotation_axis, about_point=rotation_center),
            run_time=4.0
        )
        self.wait(1.0)
        
        # === FADE OUT EVERYTHING ===
        all_objects = list(self.mobjects)
        self.play(
            *[FadeOut(mob) for mob in all_objects],
            run_time=1.0
        )
        self.wait(0.5)
