from manimlib import *
import numpy as np
import math
from typing import TYPE_CHECKING
from manimlib.mobject.three_dimensions import Arrow3D, Cylinder, Prism, add_surface_grid
from manimlib.mobject.types.surface import ParametricSurface
from manimlib.utils.space_ops import get_norm, normalize


class Generator1(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 71, 0, (0.0, 0.0, 0.34), 4.88)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_2_Generation/audio/AC_2_Generator_1.mp3')

        # Color definitions
        red_block_color = "#E63946"  # Vibrant red
        blue_block_color = "#219EBC"  # Vibrant blue
        cobalt_blue = "#2E5C8A"  # Lighter cobalt blue for magnetic field
        orange_vector_color = "#FF8C42"  # Orange
        
        # Block dimensions
        block_width = 1.5
        block_height = 1.5
        block_depth = 1.5
        plane_size = 1.5  # Define plane size first
        block_separation = plane_size + 0.2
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
            front.set_shading(reflectiveness=0.2, gloss=0.1, shadow=0.2)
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
            back.set_shading(reflectiveness=0.2, gloss=0.1, shadow=0.2)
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
            top.set_shading(reflectiveness=0.2, gloss=0.1, shadow=0.2)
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
            bottom.set_shading(reflectiveness=0.2, gloss=0.1, shadow=0.2)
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
            left.set_shading(reflectiveness=0.2, gloss=0.1, shadow=0.2)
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
            right.set_shading(reflectiveness=0.2, gloss=0.1, shadow=0.2)
            block.add(right)
            
            # Create text label only on front face
            front_text = Tex(text_char, font_size=48, color=WHITE)
            front_text.move_to(np.array([0, depth/2 + 0.01, 0]))
            
            return block, front_text
        
        # Create blocks
        n_block, n_text = create_block_with_text(block_width, block_height, block_depth, red_block_color, "N")
        n_block.move_to(left_block_center)
        n_text.move_to(left_block_center + np.array([0, 0, block_depth/2]))
        n_text.set_z_index(1000)
        
        # Right block (S - blue)
        right_block_center = scene_center + RIGHT * (block_separation / 2 + block_width / 2)
        s_block, s_text = create_block_with_text(block_width, block_height, block_depth, blue_block_color, "S")
        s_block.move_to(right_block_center)
        s_text.move_to(right_block_center + np.array([0, 0, block_depth/2]))
        s_text.set_z_index(1000)
        
        # Fade in blocks and text
        self.play(
            DrawMeshThenFill3D(n_block),
            DrawMeshThenFill3D(s_block),
            FadeIn(n_text),
            FadeIn(s_text),
            run_time=1.5
        )  # ⏱️ t = 0:00.00
        # self.wait(1.0)
        
        # === CREATE MAGNETIC FIELD LINES ===
        num_field_lines_x = 3
        num_field_lines_z = 3
        spacing_multiplier = 1.5
        field_line_spacing_x = block_height / (num_field_lines_x + 1) * spacing_multiplier
        field_line_spacing_z = block_depth / (num_field_lines_z + 1) * spacing_multiplier
        
        field_lines = Group()
        
        # Calculate start and end positions for field lines
        n_right_face_center = left_block_center + np.array([block_width/2, 0, 0])
        s_left_face_center = right_block_center + np.array([-block_width/2, 0, 0])
        
        # Arrowhead size
        arrow_tip_height = 0.25
        arrow_tip_radius = 0.12
        
        # Store field line info for later animation
        field_line_info = []
        
        for i in range(num_field_lines_x):
            for j in range(num_field_lines_z):
                face_range_x = block_height * 0.7
                face_range_z = block_depth * 0.7
                
                if num_field_lines_x > 1:
                    z_offset = -face_range_x/2 + (i / (num_field_lines_x - 1)) * face_range_x
                else:
                    z_offset = 0
                    
                if num_field_lines_z > 1:
                    y_offset = -face_range_z/2 + (j / (num_field_lines_z - 1)) * face_range_z
                else:
                    y_offset = 0
                
                start_pos = n_right_face_center + np.array([0, y_offset, z_offset])
                end_pos = s_left_face_center + np.array([0, y_offset, z_offset])
                
                direction = normalize(end_pos - start_pos)
                field_line_length = np.linalg.norm(end_pos - start_pos)
                
                shaft_thickness = 0.12
                shaft_radius = shaft_thickness / 2
                aligned_base_radius = max(arrow_tip_radius, shaft_radius * 1.6)
                
                field_arrow = Arrow3D(
                    start=start_pos,
                    end=end_pos,
                    thickness=shaft_thickness,
                    height=arrow_tip_height,
                    base_radius=aligned_base_radius,
                    color=cobalt_blue,
                    resolution=14
                ).set_color(cobalt_blue)
                
                field_arrow.apply_depth_test()
                field_arrow.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
                
                field_lines.add(field_arrow)
                field_line_info.append({
                    'arrow': field_arrow,
                    'is_center': (i == num_field_lines_x // 2 and j == num_field_lines_z // 2)
                })
        
        # Initially show all field lines
        center_i = num_field_lines_x // 2
        center_j = num_field_lines_z // 2
        center_field_line = field_lines[center_i * num_field_lines_z + center_j]
        
        self.play(
            *[DrawMeshThenFill3D(arrow) for arrow in field_lines],
            run_time=2.0
        )  # ⏱️ t = 0:01.50
        # self.wait(0.5)
        
        # === CREATE WIRE LOOP (NEW WIRE FROM LATE GENERATOR4) ===
        # Wire parameters
        plane_center = scene_center.copy()
        half_size = plane_size / 2
        x_const = plane_center[0]  # x position is constant
        
        # === CREATE NEW WIRE SQUARE WITH GAP (FROM LATE GENERATOR4) ===
        gap_size = 0.15
        wire_segments_new = Group()
        wire_radius = 0.03
        wire_color = WHITE  # White
        
        # Rotation parameters
        rotation_angle_new = PI / 2
        rotation_axis_new = OUT
        rotation_center_new = plane_center
        
        # Rotation matrix for rotation around OUT (z-axis) by PI/2
        cos_angle = np.cos(rotation_angle_new)
        sin_angle = np.sin(rotation_angle_new)
        
        def rotate_point_around_z(point, center):
            """Rotate a point around z-axis (OUT) by rotation_angle_new"""
            relative = point - center
            rotated_relative = np.array([
                cos_angle * relative[0] - sin_angle * relative[1],
                sin_angle * relative[0] + cos_angle * relative[1],
                relative[2]
            ])
            return center + rotated_relative
        
        def rotate_vector_around_z(vec):
            """Rotate a vector around z-axis (OUT) by rotation_angle_new"""
            return np.array([
                cos_angle * vec[0] - sin_angle * vec[1],
                sin_angle * vec[0] + cos_angle * vec[1],
                vec[2]
            ])
        
        # Create path with gap on top edge
        gap_half = gap_size / 2
        
        # Path points in original orientation
        top_right_orig = np.array([x_const, plane_center[1] + half_size, plane_center[2] + half_size])
        gap_start_orig = np.array([x_const, plane_center[1] + gap_half, plane_center[2] + half_size])
        gap_end_orig = np.array([x_const, plane_center[1] - gap_half, plane_center[2] + half_size])
        bottom_right_orig = np.array([x_const, plane_center[1] - half_size, plane_center[2] + half_size])
        bottom_left_orig = np.array([x_const, plane_center[1] - half_size, plane_center[2] - half_size])
        top_left_orig = np.array([x_const, plane_center[1] + half_size, plane_center[2] - half_size])
        
        # Apply rotation to all points
        top_right = rotate_point_around_z(top_right_orig, rotation_center_new)
        gap_start = rotate_point_around_z(gap_start_orig, rotation_center_new)
        gap_end = rotate_point_around_z(gap_end_orig, rotation_center_new)
        bottom_right = rotate_point_around_z(bottom_right_orig, rotation_center_new)
        bottom_left = rotate_point_around_z(bottom_left_orig, rotation_center_new)
        top_left = rotate_point_around_z(top_left_orig, rotation_center_new)
        
        # Create wire segments
        if get_norm(gap_start - top_right) > 0.01:
            seg1 = Cylinder(
                radius=wire_radius,
                height=get_norm(gap_start - top_right),
                axis=normalize(gap_start - top_right),
                color=wire_color,
                resolution=(8, 4),
            )
            seg1.move_to((top_right + gap_start) / 2)
            wire_segments_new.add(seg1)
        
        seg2 = Cylinder(
            radius=wire_radius,
            height=get_norm(bottom_right - gap_end),
            axis=normalize(bottom_right - gap_end),
            color=wire_color,
            resolution=(8, 4),
        )
        seg2.move_to((gap_end + bottom_right) / 2)
        wire_segments_new.add(seg2)
        
        seg3 = Cylinder(
            radius=wire_radius,
            height=get_norm(bottom_left - bottom_right),
            axis=normalize(bottom_left - bottom_right),
            color=wire_color,
            resolution=(8, 4),
        )
        seg3.move_to((bottom_right + bottom_left) / 2)
        wire_segments_new.add(seg3)
        
        seg4 = Cylinder(
            radius=wire_radius,
            height=get_norm(top_left - bottom_left),
            axis=normalize(top_left - bottom_left),
            color=wire_color,
            resolution=(8, 4),
        )
        seg4.move_to((bottom_left + top_left) / 2)
        wire_segments_new.add(seg4)
        
        wire_connection_point_orig = np.array([x_const, plane_center[1] + half_size, plane_center[2] + half_size])
        wire_connection_point = rotate_point_around_z(wire_connection_point_orig, rotation_center_new)
        seg5 = Cylinder(
            radius=wire_radius,
            height=get_norm(wire_connection_point - top_left),
            axis=normalize(wire_connection_point - top_left),
            color=wire_color,
            resolution=(8, 4),
        )
        seg5.move_to((top_left + wire_connection_point) / 2)
        wire_segments_new.add(seg5)
        
        wire_loop_new = wire_segments_new
        wire_loop_new.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
        

        # self.wait(0.5)
        
        # === ADD TWO PERPENDICULAR WIRES FROM GAP ===
        gap_center_y = plane_center[1]
        gap_center_z = plane_center[2] + half_size
        gap_center_orig = np.array([x_const, gap_center_y, gap_center_z])
        gap_center = rotate_point_around_z(gap_center_orig, rotation_center_new)
        
        # Wire 1: shorter wire
        wire1_length = 0.4
        wire1_start = gap_start.copy()
        wire1_end_offset = rotate_vector_around_z(np.array([0, 0, wire1_length]))
        wire1_end = wire1_start + wire1_end_offset
        wire1 = Cylinder(
            radius=wire_radius,
            height=wire1_length,
            axis=normalize(wire1_end - wire1_start),
            color=wire_color,
            resolution=(8, 4),
        )
        wire1.move_to((wire1_start + wire1_end) / 2)
        wire1.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
        
        # Wire 2: longer wire
        wire2_length = wire1_length * 2.5
        wire2_start = gap_end.copy()
        wire2_end_offset = rotate_vector_around_z(np.array([0, 0, wire2_length]))
        wire2_end = wire2_start + wire2_end_offset
        wire2 = Cylinder(
            radius=wire_radius,
            height=wire2_length,
            axis=normalize(wire2_end - wire2_start),
            color=wire_color,
            resolution=(8, 4),
        )
        wire2.move_to((wire2_start + wire2_end) / 2)
        wire2.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)

        
        # === ADD SMALL WIRES AT END OF WIRE1 ===
        small_wire1_length = 0.12
        small_wire1_start = wire1_end.copy()
        small_wire1_dir_orig = np.array([0, small_wire1_length, 0])
        small_wire1_dir = rotate_vector_around_z(small_wire1_dir_orig)
        small_wire1_end = small_wire1_start + small_wire1_dir
        small_wire1 = Cylinder(
            radius=wire_radius,
            height=small_wire1_length,
            axis=normalize(small_wire1_end - small_wire1_start),
            color=wire_color,
            resolution=(8, 4),
        )
        small_wire1.move_to((small_wire1_start + small_wire1_end) / 2)
        small_wire1.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
        
        # Short wire at end of wire2
        short_wire_length = 0.12
        short_wire_start = wire2_end.copy()
        short_wire_dir_orig = np.array([0, -small_wire1_length, 0])
        short_wire_dir = rotate_vector_around_z(short_wire_dir_orig)
        short_wire_end = short_wire_start + short_wire_dir
        short_wire = Cylinder(
            radius=wire_radius,
            height=short_wire_length,
            axis=normalize(short_wire_end - short_wire_start),
            color=wire_color,
            resolution=(8, 4),
        )
        short_wire.move_to((short_wire_start + short_wire_end) / 2)
        short_wire.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
        

        
        # === CREATE SLIP RINGS (3D ANNULUSES) ===
        # Helper function to create a 3D annulus (hollow cylinder)
        def create_annulus_3d(inner_radius, outer_radius, height, center_pos, axis_direction=OUT, resolution=(32, 8)):
            """Create a 3D annulus (hollow cylinder) using ParametricSurface."""
            annulus_group = Group()
            
            axis = normalize(axis_direction)
            
            if abs(np.dot(axis, UP)) < 0.9:
                v1 = normalize(np.cross(axis, UP))
            else:
                v1 = normalize(np.cross(axis, RIGHT))
            v2 = normalize(np.cross(axis, v1))
            
            # Outer cylindrical surface
            def outer_cylinder_func(u, v):
                angle = u
                cos_a = np.cos(angle)
                sin_a = np.sin(angle)
                point_on_circle = outer_radius * (cos_a * v1 + sin_a * v2)
                height_offset = v * axis
                return center_pos + point_on_circle + height_offset
            
            outer_cylinder = ParametricSurface(
                uv_func=outer_cylinder_func,
                u_range=(0, TAU),
                v_range=(-height/2, height/2),
                resolution=resolution,
                color=GREY,
            )
            annulus_group.add(outer_cylinder)
            
            # Inner cylindrical surface
            def inner_cylinder_func(u, v):
                angle = u
                cos_a = np.cos(angle)
                sin_a = np.sin(angle)
                point_on_circle = inner_radius * (cos_a * v1 + sin_a * v2)
                height_offset = v * axis
                return center_pos + point_on_circle + height_offset
            
            inner_cylinder = ParametricSurface(
                uv_func=inner_cylinder_func,
                u_range=(0, TAU),
                v_range=(-height/2, height/2),
                resolution=resolution,
                color=GREY,
            )
            annulus_group.add(inner_cylinder)
            
            # Top annular surface
            def top_ring_func(u, v):
                angle = u
                r = inner_radius + v * (outer_radius - inner_radius)
                cos_a = np.cos(angle)
                sin_a = np.sin(angle)
                point_on_circle = r * (cos_a * v1 + sin_a * v2)
                height_offset = (height/2) * axis
                return center_pos + point_on_circle + height_offset
            
            top_ring = ParametricSurface(
                uv_func=top_ring_func,
                u_range=(0, TAU),
                v_range=(0, 1),
                resolution=resolution,
                color=GREY,
            )
            annulus_group.add(top_ring)
            
            # Bottom annular surface
            def bottom_ring_func(u, v):
                angle = u
                r = inner_radius + v * (outer_radius - inner_radius)
                cos_a = np.cos(angle)
                sin_a = np.sin(angle)
                point_on_circle = r * (cos_a * v1 + sin_a * v2)
                height_offset = (-height/2) * axis
                return center_pos + point_on_circle + height_offset
            
            bottom_ring = ParametricSurface(
                uv_func=bottom_ring_func,
                u_range=(0, TAU),
                v_range=(0, 1),
                resolution=resolution,
                color=GREY,
            )
            annulus_group.add(bottom_ring)
            
            return annulus_group
        
        # Slip ring 1: around both wires at the base
        slip_ring1_inner_radius = 0.2
        slip_ring1_outer_radius = 0.4
        slip_ring1_height = 0.3
        slip_ring1_z_pos = gap_center_z + 0.6
        slip_ring1_center = np.array([x_const, gap_center_y, slip_ring1_z_pos])
        
        slip_ring1 = create_annulus_3d(
            inner_radius=slip_ring1_inner_radius,
            outer_radius=slip_ring1_outer_radius,
            height=slip_ring1_height,
            center_pos=slip_ring1_center,
            axis_direction=OUT,
            resolution=(32, 8)
        )
        for surf in slip_ring1:
            surf.set_shading(reflectiveness=0.5, gloss=0.4, shadow=0.2)
        
        # Slip ring 2: further up, only around the longer wire (wire2)
        slip_ring2_inner_radius = 0.1
        slip_ring2_outer_radius = 0.3
        slip_ring2_height = 0.3
        slip_ring2_z_pos = gap_center_z + wire2_length
        slip_ring2_center = np.array([x_const, gap_center_y, slip_ring2_z_pos])
        
        slip_ring2 = create_annulus_3d(
            inner_radius=slip_ring2_inner_radius,
            outer_radius=slip_ring2_outer_radius,
            height=slip_ring2_height,
            center_pos=slip_ring2_center,
            axis_direction=OUT,
            resolution=(32, 8)
        )
        for surf in slip_ring2:
            surf.set_shading(reflectiveness=0.5, gloss=0.4, shadow=0.2)
        

        self.wait(0.5)  # ⏱️ t = 0:03.50
        
        # === ADD PERPENDICULAR WIRES FROM ANNULUSES ===
        perpendicular_wire_length = 0.6
        
        # Wire from slip ring 1
        perp_wire1_start = slip_ring1_center + np.array([slip_ring1_outer_radius, 0, 0])
        perp_wire1_end = perp_wire1_start + np.array([perpendicular_wire_length, 0, 0])
        perp_wire1 = Cylinder(
            radius=wire_radius,
            height=perpendicular_wire_length,
            axis=normalize(perp_wire1_end - perp_wire1_start),
            color=wire_color,
            resolution=(8, 4),
        )
        perp_wire1.move_to((perp_wire1_start + perp_wire1_end) / 2)
        perp_wire1.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
        
        # Wire from slip ring 2
        perp_wire2_start = slip_ring2_center + np.array([slip_ring2_outer_radius, 0, 0])
        perp_wire2_end = perp_wire2_start + np.array([perpendicular_wire_length, 0, 0])
        perp_wire2 = Cylinder(
            radius=wire_radius,
            height=perpendicular_wire_length,
            axis=normalize(perp_wire2_end - perp_wire2_start),
            color=wire_color,
            resolution=(8, 4),
        )
        perp_wire2.move_to((perp_wire2_start + perp_wire2_end) / 2)
        perp_wire2.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
        
        self.play(
            *[DrawMeshThenFill3D(seg) for seg in wire_segments_new],
            DrawMeshThenFill3D(wire1),
            DrawMeshThenFill3D(wire2),
            DrawMeshThenFill3D(small_wire1),
            DrawMeshThenFill3D(short_wire),
            *[DrawMeshThenFill3D(surf) for surf in slip_ring1],
            *[DrawMeshThenFill3D(surf) for surf in slip_ring2],
            DrawMeshThenFill3D(perp_wire1),
            DrawMeshThenFill3D(perp_wire2),
            run_time=3
        )  # ⏱️ t = 0:04.00
        self.wait(1)  # ⏱️ t = 0:07.00
        
        # === ROTATE WIRE TO 0 DEGREES ===
        # Measure current rotation and rotate back to 0
        gap_start_orig_unrotated = np.array([x_const, plane_center[1] + gap_half, plane_center[2] + half_size])
        current_gap_start_pos = gap_start.copy()
        
        expected_vec = gap_start_orig_unrotated[:2] - gap_center[:2]
        current_vec = current_gap_start_pos[:2] - gap_center[:2]
        
        if get_norm(expected_vec) > 0.001 and get_norm(current_vec) > 0.001:
            expected_vec_norm = normalize(expected_vec)
            current_vec_norm = normalize(current_vec)
            
            cos_angle_meas = np.clip(np.dot(expected_vec_norm, current_vec_norm), -1.0, 1.0)
            angle_between = np.arccos(cos_angle_meas)
            
            cross_z = expected_vec_norm[0] * current_vec_norm[1] - expected_vec_norm[1] * current_vec_norm[0]
            if cross_z < 0:
                angle_between = -angle_between
            
            current_rotation_angle = angle_between
        else:
            current_rotation_angle = PI / 2
        
        wire_group_to_reset = Group(wire_loop_new, wire1, wire2, small_wire1, short_wire)
        self.play(
            Rotate(
                wire_group_to_reset,
                -current_rotation_angle,
                axis=rotation_axis_new,
                about_point=gap_center
            ),
            run_time=1.0
        )  # ⏱️ t = 0:08.00
        # self.wait(0.5)
        
        # === SET UP WIRE PATH AND ELECTRONS ===
        # Define path points for wire loop (square with gap)
        path_points = [
            top_right_orig,  # Start at top-right
            gap_start_orig,   # Gap start
            gap_end_orig,     # Gap end (skip gap)
            bottom_right_orig,
            bottom_left_orig,
            top_left_orig,
            wire_connection_point_orig  # Back to top
        ]
        
        # Function to get position along wire path
        def get_wire_path_position(t_param):
            """Get position along wire path, t_param from 0 to 1"""
            t_param = t_param % 1.0
            # Map t to segments (accounting for gap)
            total_length = 0.0
            segment_lengths = []
            for i in range(len(path_points) - 1):
                seg_len = get_norm(path_points[i+1] - path_points[i])
                segment_lengths.append(seg_len)
                total_length += seg_len
            
            # Find which segment t_param falls into
            cumulative = 0.0
            for i, seg_len in enumerate(segment_lengths):
                seg_t = seg_len / total_length
                if cumulative + seg_t >= t_param:
                    local_t = (t_param - cumulative) / seg_t
                    pos = path_points[i] + (path_points[i+1] - path_points[i]) * local_t
                    return pos
                cumulative += seg_t
            
            # Fallback
            return path_points[0]
        
        # Function to get tangent direction
        def get_wire_tangent(t_param):
            """Get tangent direction (unit vector) along wire path at t_param"""
            t_param = t_param % 1.0
            total_length = 0.0
            segment_lengths = []
            for i in range(len(path_points) - 1):
                seg_len = get_norm(path_points[i+1] - path_points[i])
                segment_lengths.append(seg_len)
                total_length += seg_len
            
            cumulative = 0.0
            for i, seg_len in enumerate(segment_lengths):
                seg_t = seg_len / total_length
                if cumulative + seg_t >= t_param:
                    tangent = normalize(path_points[i+1] - path_points[i])
                    return tangent
                cumulative += seg_t
            
            return normalize(path_points[1] - path_points[0])
        
        # === SET UP ROTATION AND GRAPH ===
        rotation_omega_new = 2 * PI / 4.0  # 4 seconds per rotation
        rotation_time_tracker_new = ValueTracker(0.0)
        magnetic_field_B = 1.0
        loop_area = plane_size * plane_size
        loop_perimeter = 4 * plane_size
        
        # Number of wire dots for electric field vectors (matches Generator4)
        num_wire_dots = 12
        
        # Create V vs t graph in upper half of screen
        graph_center_upper = np.array([0, 2.0, 0])  # Upper half
        axes_big = Axes(
            x_range=[0, 2*PI, PI/4],
            y_range=[-1.2, 1.2, 0.4],
            width=6,
            height=3,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        axes_big.move_to(graph_center_upper)
        axes_big.fix_in_frame()
        
        # Add axis labels
        axes_labels_big = VGroup(
            Tex(r"t", font_size=36, color=WHITE).next_to(axes_big.x_axis.get_end(), DOWN, buff=0.1),
            Tex(r"V", font_size=36, color=WHITE).set_color(TEAL).next_to(axes_big.y_axis.get_end(), LEFT, buff=0.1)
        )
        axes_labels_big.fix_in_frame()

        # === REORIENT CAMERA BEFORE STARTING ROTATION ===
        self.play(
            self.camera.frame.animate.reorient(0, 71, 0, (0, 0.53, 1.77), 6.25),
            run_time=1
        )  # ⏱️ t = 0:09.00
        # self.wait(0.5)
        
        
        self.play(
            DrawBorderThenFill(axes_big),
            DrawBorderThenFill(axes_labels_big),
            run_time=1.0
        )  # ⏱️ t = 0:10.00
        # self.wait(0.5)
        
        # Voltage function
        def voltage_func(theta):
            return np.sin(theta)
        
        sin_path = axes_big.get_graph(
            voltage_func,
            x_range=[0, 2*PI],
            color=TEAL,
            stroke_width=4
        )
        sin_path.fix_in_frame()
        
        self.play(DrawBorderThenFill(sin_path), run_time=1.0)  # ⏱️ t = 0:11.00
        # self.wait(0.5)
        
        # Create glowdot and vertical line
        white_dot = GlowDot(radius=0.12, color=WHITE, glow_factor=3.0)
        white_dot.fix_in_frame()
        white_dot.move_to(axes_big.coords_to_point(0, voltage_func(0)))
        
        def get_vertical_line():
            dot_pos = white_dot.get_center()
            x_val = axes_big.point_to_coords(dot_pos)[0]
            x_axis_point = axes_big.coords_to_point(x_val, 0)
            return Line(
                x_axis_point,
                dot_pos,
                color=WHITE,
                stroke_width=2,
                stroke_opacity=1
            ).fix_in_frame()
        
        vertical_line = always_redraw(get_vertical_line)
        vertical_line.fix_in_frame()
        
        self.add(vertical_line)
        self.play(FadeIn(white_dot), run_time=0.5)  # ⏱️ t = 0:12.00
        # self.wait(0.5)
        

        # === CONTINUOUS ROTATION UPDATER ===
        def update_wire_rotation_and_graph(mob, dt):
            rotation_time_tracker_new.increment_value(dt)
            t = rotation_time_tracker_new.get_value()
            rotation_angle = rotation_omega_new * t
            
            cos_a = np.cos(rotation_angle)
            sin_a = np.sin(rotation_angle)
            
            # Rotate wire (slip rings and perpendicular wires do NOT rotate)
            wire_group_to_rotate = Group(wire_loop_new, wire1, wire2, small_wire1, short_wire)
            wire_group_to_rotate.rotate(
                rotation_omega_new * dt,
                axis=rotation_axis_new,
                about_point=gap_center
            )
            
            # Update graph dot
            theta_graph = rotation_angle % (2 * PI)
            y_val = voltage_func(theta_graph)
            white_dot.move_to(axes_big.coords_to_point(theta_graph, y_val))
        
        rotation_updater_dummy = Dot().set_opacity(0)
        self.add(rotation_updater_dummy)
        rotation_updater_dummy.add_updater(update_wire_rotation_and_graph)
        
        # Long pause while rotating
        self.wait(8.0)  # ⏱️ t = 0:12.50
        
        # === STOP AT THETA = 0 ===
        # Wait for complete cycle
        current_t = rotation_time_tracker_new.get_value()
        current_theta = rotation_omega_new * current_t
        current_theta_mod = current_theta % (2 * PI)
        
        if current_theta_mod < 1e-6:
            time_to_next_cycle = (2 * PI) / rotation_omega_new
        else:
            angle_remaining = (2 * PI) - current_theta_mod
            time_to_next_cycle = angle_remaining / rotation_omega_new
        
        self.wait(time_to_next_cycle + 0.0)
        
        # Snap to exactly 0
        cycles_completed = round(current_theta / (2 * PI))
        exact_theta = cycles_completed * (2 * PI)
        exact_t = exact_theta / rotation_omega_new
        rotation_time_tracker_new.set_value(exact_t)
        
        current_theta_mod = current_theta % (2 * PI)
        if abs(current_theta_mod) > 1e-6:
            correction_angle = -current_theta_mod
            wire_group_to_snap = Group(wire_loop_new, wire1, wire2, small_wire1, short_wire)
            wire_group_to_snap.rotate(
                correction_angle,
                axis=rotation_axis_new,
                about_point=gap_center
            )
        
        # Pause rotation
        rotation_updater_dummy.clear_updaters()
        self.remove(rotation_updater_dummy)
        
        self.wait(0.5)  # ⏱️ t = 0:20.50
        
        # === FADE OUT ALL B FIELD LINES EXCEPT CENTER ===
        field_lines_to_fade = Group(*[line for line in field_lines if line != center_field_line])
        
        # === CREATE ELECTRIC FIELD VECTORS ===
        arrow_thickness = 0.08
        arrow_height = 0.15
        arrow_base_radius = 0.08
        arrow_resolution = 12
        arrow_color = YELLOW
        
        e_field_arrows_new = Group()
        for i in range(num_wire_dots):
            dot_t = i / num_wire_dots
            
            def make_arrow_func(t_param, dot_idx):
                def arrow_func():
                    t = rotation_time_tracker_new.get_value()
                    rotation_angle = rotation_omega_new * t
                    cos_a = np.cos(rotation_angle)
                    sin_a = np.sin(rotation_angle)
                    
                    electron_pos_unrotated = get_wire_path_position(t_param)
                    
                    relative_pos = electron_pos_unrotated - gap_center
                    rotated_x = relative_pos[0] * cos_a - relative_pos[1] * sin_a
                    rotated_y = relative_pos[0] * sin_a + relative_pos[1] * cos_a
                    electron_pos_rotated = np.array([
                        rotated_x,
                        rotated_y,
                        relative_pos[2]
                    ]) + gap_center
                    
                    tangent_unrotated = get_wire_tangent(t_param)
                    if get_norm(tangent_unrotated) < 0.001:
                        tangent_unrotated = RIGHT.copy()
                    else:
                        tangent_unrotated = normalize(tangent_unrotated)
                    
                    rotated_tan_x = tangent_unrotated[0] * cos_a - tangent_unrotated[1] * sin_a
                    rotated_tan_y = tangent_unrotated[0] * sin_a + tangent_unrotated[1] * cos_a
                    tangent_rotated = normalize(np.array([
                        rotated_tan_x,
                        rotated_tan_y,
                        tangent_unrotated[2]
                    ]))
                    
                    e_field_magnitude = (magnetic_field_B * loop_area * rotation_omega_new * np.sin(rotation_omega_new * t)) / loop_perimeter
                    max_e_field = (magnetic_field_B * loop_area * rotation_omega_new) / loop_perimeter
                    opacity = abs(e_field_magnitude) / max_e_field if max_e_field > 0 else 0.0
                    
                    e_field_length = abs(e_field_magnitude) * 0.5
                    e_field_direction = tangent_rotated if e_field_magnitude >= 0 else -tangent_rotated
                    
                    arrow_start = electron_pos_rotated
                    arrow_end = electron_pos_rotated + e_field_direction * e_field_length
                    
                    if get_norm(arrow_end - arrow_start) > 0.001:
                        arrow = Arrow3D(
                            start=arrow_start,
                            end=arrow_end,
                            thickness=arrow_thickness,
                            height=arrow_height,
                            base_radius=arrow_base_radius,
                            color=arrow_color,
                            resolution=arrow_resolution
                        ).set_color(YELLOW)
                        arrow.set_opacity(opacity)
                        return arrow
                    else:
                        arrow = Arrow3D(
                            start=arrow_start,
                            end=arrow_start + tangent_rotated * 0.01,
                            thickness=arrow_thickness,
                            height=arrow_height,
                            base_radius=arrow_base_radius,
                            color=arrow_color,
                            resolution=arrow_resolution
                        ).set_color(YELLOW)
                        arrow.set_opacity(0.0)
                        return arrow
                return arrow_func
            
            arrow_mob = always_redraw(make_arrow_func(dot_t, i))
            e_field_arrows_new.add(arrow_mob)
        
        # self.add(e_field_arrows_new)
        
        # Simultaneously fade out non-center field lines and animate in electric field vectors
        self.play(
            FadeOut(field_lines_to_fade, run_time=1.0),
            *[FadeIn(arrow, run_time=0.5) for arrow in e_field_arrows_new],
            run_time=1.5
        )  # ⏱️ t = 0:21.00
        self.wait(0.5)  # ⏱️ t = 0:22.00
        
        # === RESUME ROTATION WITH E FIELD VECTORS ===
        # E field vectors update automatically via always_redraw
        def update_wire_graph_e_field(mob, dt):
            rotation_time_tracker_new.increment_value(dt)
            t = rotation_time_tracker_new.get_value()
            rotation_angle = rotation_omega_new * t
            
            # Rotate wire (slip rings and perpendicular wires do NOT rotate)
            wire_group_to_rotate = Group(wire_loop_new, wire1, wire2, small_wire1, short_wire)
            wire_group_to_rotate.rotate(
                rotation_omega_new * dt,
                axis=rotation_axis_new,
                about_point=gap_center
            )
            
            # Update graph dot
            theta_graph = rotation_angle % (2 * PI)
            y_val = voltage_func(theta_graph)
            white_dot.move_to(axes_big.coords_to_point(theta_graph, y_val))
        
        rotation_updater_dummy = Dot().set_opacity(0)
        self.add(rotation_updater_dummy)
        rotation_updater_dummy.add_updater(update_wire_graph_e_field)
        
        # Long pause while rotating with E field vectors
        self.wait(10)  # ⏱️ t = 0:22.50
        
        # === PAUSE ANIMATION ===
        rotation_updater_dummy.clear_updaters()
        self.remove(rotation_updater_dummy)
        white_dot.clear_updaters()
        vertical_line.clear_updaters()
        
        self.wait(0.5)  # ⏱️ t = 0:32.50
        
        # === SHIFT GRAPH TO UPPER RIGHT AND UPDATE CAMERA ===
        graph_center_upper_right = np.array([3, 2, 0])
        
        # Calculate shift vector
        graph_shift = graph_center_upper_right - graph_center_upper
        
        self.play(
            axes_big.animate.shift(graph_shift),
            axes_labels_big.animate.shift(graph_shift),
            sin_path.animate.shift(graph_shift),
            white_dot.animate.shift(graph_shift),
            vertical_line.animate.shift(graph_shift),
            self.camera.frame.animate.reorient(0, 71, 0, (-2.3, 0.53, 1.77), 6.25),
            run_time=1
        )  # ⏱️ t = 0:33.00
        self.wait(0.5)  # ⏱️ t = 0:34.00
        
        # === WRITE TEXT ON LHS ===
        this_lecture_heading = TexText(
            r"\underline{This lecture:}",
            font_size=40,
            color=WHITE
        )
        this_lecture_heading.fix_in_frame()
        this_lecture_heading.move_to(np.array([-4, 2.5, 0]))
        self.play(FadeIn(this_lecture_heading), run_time=1.0)  # ⏱️ t = 0:34.50
        self.wait(0.5)  # ⏱️ t = 0:35.50
        
        build_generator_text = TexText(
            r"1. Build an AC generator, \\ from first principles",
            font_size=36,
            color=WHITE
        )
        build_generator_text.fix_in_frame()
        build_generator_text.next_to(this_lecture_heading, DOWN, buff=0.4)
        self.play(FadeInByLetter(build_generator_text), run_time=1)  # ⏱️ t = 0:36.00
        self.wait(0.5)  # ⏱️ t = 0:37.00
        
        by_investigating_text = TexText(
            r"2. Derive $V(t), \Phi_B(t)$",
            font_size=36,
            color=WHITE,t2c={r"\Phi_B": PURPLE_A, r"V": TEAL}
        )
        by_investigating_text.fix_in_frame()
        by_investigating_text.next_to(build_generator_text, DOWN, buff=0.3).shift(0.25*LEFT)
        self.play(FadeInByLetter(by_investigating_text), run_time=1)  # ⏱️ t = 0:37.50
        self.wait(2)  # ⏱️ t = 0:38.50
        
        why_text = TexText(
            r"Derive $V(t), \Phi_B(t)$",
            font_size=36,
            color=WHITE,t2c={r"\Phi_B": PURPLE_A, r"V": TEAL}
        )
        why_text.fix_in_frame()
        why_text.next_to(by_investigating_text, DOWN, buff=0.3)
        # self.play(FadeIn(why_text), run_time=0.8)
        
        # Long pause
        self.wait(5.0)  # ⏱️ t = 0:40.50
        
        # === FADE OUT EVERYTHING ===
        all_objects = list(self.mobjects)
        self.play(
            *[FadeOut(mob) for mob in all_objects],
            run_time=1.0
        )  # ⏱️ t = 0:45.50
        self.wait(0.5)  # ⏱️ t = 0:46.50