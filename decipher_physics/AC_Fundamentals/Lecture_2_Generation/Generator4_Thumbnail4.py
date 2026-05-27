from manimlib import *
import numpy as np
from manimlib.mobject.three_dimensions import Arrow3D, Cylinder, add_surface_grid
from manimlib.mobject.types.surface import ParametricSurface
from manimlib.utils.space_ops import get_norm, normalize


class Generator4_Thumbnail4(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        # Camera angle as specified
        self.camera.frame.reorient(0, 71, 0, (-1.96, -0.32, -0.7), 5.70)
        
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
        
        # Add blocks
        self.add(n_block, n_text, s_block, s_text)
        
        # === CREATE MAGNETIC FIELD LINES ===
        num_field_lines_x = 3
        num_field_lines_z = 3
        spacing_multiplier = 1.5
        field_line_spacing_x = block_height / (num_field_lines_x + 1) * spacing_multiplier
        field_line_spacing_z = block_depth / (num_field_lines_z + 1) * spacing_multiplier
        
        field_lines = Group()
        n_right_face_center = left_block_center + np.array([block_width/2, 0, 0])
        s_left_face_center = right_block_center + np.array([-block_width/2, 0, 0])
        
        arrow_tip_height = 0.25
        arrow_tip_radius = 0.12
        shaft_thickness = 0.12
        shaft_radius = shaft_thickness / 2
        aligned_base_radius = max(arrow_tip_radius, shaft_radius * 1.6)
        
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
                
                field_arrow = Arrow3D(
                    start=start_pos,
                    end=end_pos,
                    thickness=shaft_thickness,
                    height=arrow_tip_height,
                    base_radius=aligned_base_radius,
                    color=cobalt_blue,
                    resolution=12
                ).set_color(cobalt_blue)
                field_arrow.apply_depth_test()
                field_arrow.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
                field_lines.add(field_arrow)
        
        # Show only center field line
        center_i = num_field_lines_x // 2
        center_j = num_field_lines_z // 2
        center_field_line = field_lines[center_i * num_field_lines_z + center_j]
        self.add(center_field_line)
        
        # === CREATE WIRE LOOP (FROM GENERATOR1) ===
        plane_center = scene_center.copy()
        half_size = plane_size / 2
        x_const = plane_center[0]
        
        # Wire parameters
        gap_size = 0.15
        wire_segments_new = Group()
        wire_radius = 0.03
        wire_color = WHITE
        
        # Rotation parameters - wire starts at PI/2, we want it at 90 degrees (PI/2)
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
        self.add(*wire_segments_new)
        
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
        self.add(wire1)
        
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
        self.add(wire2)
        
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
        self.add(small_wire1)
        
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
        self.add(short_wire)
        
        # === CREATE SLIP RINGS (3D ANNULUSES) ===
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
        self.add(*slip_ring1)
        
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
        self.add(*slip_ring2)
        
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
        self.add(perp_wire1)
        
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
        self.add(perp_wire2)
        
        # === CREATE ELECTRIC FIELD VECTORS AT 90 DEGREES ===
        # Parameters
        rotation_omega_new = 2 * PI / 4.0
        magnetic_field_B = 1.0
        loop_area = plane_size * plane_size
        loop_perimeter = 4 * plane_size
        num_wire_dots = 12
        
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
                    local_t = (t_param - cumulative) / seg_t
                    pos = path_points[i] + (path_points[i+1] - path_points[i]) * local_t
                    return pos
                cumulative += seg_t
            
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
        
        # Create electric field vectors at 90 degrees (PI/2)
        # Wire is already at 90 degrees, so we just need to calculate field vectors
        theta_90 = PI / 2
        cos_a = np.cos(theta_90)
        sin_a = np.sin(theta_90)
        
        e_field_magnitude = (magnetic_field_B * loop_area * rotation_omega_new * np.sin(theta_90)) / loop_perimeter
        max_e_field = (magnetic_field_B * loop_area * rotation_omega_new) / loop_perimeter
        opacity = abs(e_field_magnitude) / max_e_field if max_e_field > 0 else 0.0
        
        e_field_arrows = Group()
        arrow_thickness = 0.08
        arrow_height = 0.15
        arrow_base_radius = 0.08
        arrow_resolution = 12
        
        for i in range(num_wire_dots):
            dot_t = i / num_wire_dots
            electron_pos_unrotated = get_wire_path_position(dot_t)
            
            # Rotate electron position around gap_center_orig (unrotated center)
            # Then apply the same rotation that was applied to the wire
            relative_pos = electron_pos_unrotated - gap_center_orig
            rotated_x = relative_pos[0] * cos_a - relative_pos[1] * sin_a
            rotated_y = relative_pos[0] * sin_a + relative_pos[1] * cos_a
            electron_pos_rotated = np.array([
                rotated_x,
                rotated_y,
                relative_pos[2]
            ]) + gap_center
            
            # Get tangent direction
            tangent_unrotated = get_wire_tangent(dot_t)
            if get_norm(tangent_unrotated) < 0.001:
                tangent_unrotated = RIGHT.copy()
            else:
                tangent_unrotated = normalize(tangent_unrotated)
            
            # Rotate tangent
            rotated_tan_x = tangent_unrotated[0] * cos_a - tangent_unrotated[1] * sin_a
            rotated_tan_y = tangent_unrotated[0] * sin_a + tangent_unrotated[1] * cos_a
            tangent_rotated = normalize(np.array([
                rotated_tan_x,
                rotated_tan_y,
                tangent_unrotated[2]
            ]))
            
            # Electric field vector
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
                    color=YELLOW,
                    resolution=arrow_resolution
                ).set_color(YELLOW)
                arrow.set_opacity(opacity)
                e_field_arrows.add(arrow)
        
        self.add(*e_field_arrows)
        
        # === CREATE V VS T GRAPH WITH BOTH CURVES (LOWER RIGHT) ===
        graph_center_lower_right = np.array([3, -2.25, 0])  # Lower right position
        axes_big = Axes(
            x_range=[0, 2*PI, PI/4],
            y_range=[-1.2, 1.2, 0.4],
            width=6,
            height=3,
            axis_config={"color": WHITE, "stroke_width": 6, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        axes_big.move_to(graph_center_lower_right)
        axes_big.fix_in_frame()
        self.add(axes_big)
        
        # Add axis labels
        axes_labels_big = VGroup(
            Tex(r"t", font_size=60, color=WHITE).next_to(axes_big.x_axis.get_end(), DOWN, buff=0.1),
            Tex(r"V, \Phi_B", font_size=60, color=WHITE, t2c={r"V": TEAL, r"\Phi_B": PURPLE_A}).next_to(axes_big.y_axis.get_end(), RIGHT, buff=0.1)
        )
        axes_labels_big.fix_in_frame()
        self.add(axes_labels_big)
        
        # Voltage function: V = sin(theta)
        def voltage_func(theta):
            return np.sin(theta)
        
        sin_path = axes_big.get_graph(
            voltage_func,
            x_range=[0, 2*PI],
            color=TEAL,
            stroke_width=8
        )
        sin_path.fix_in_frame()
        self.add(sin_path)
        
        # Phi_B function: Phi_B = cos(theta)
        def phi_b_func(theta):
            return np.cos(theta)
        
        phi_b_path = axes_big.get_graph(
            phi_b_func,
            x_range=[0, 2*PI],
            color=PURPLE_A,
            stroke_width=8
        )
        phi_b_path.fix_in_frame()
        self.add(phi_b_path)
        
        # === ADD GLOWDOT AND VERTICAL LINE AT 90 DEGREES (PI/2) ===
        theta_graph = PI / 2
        y_val = voltage_func(theta_graph)
        white_dot = GlowDot(radius=0.12, color=TEAL, glow_factor=3.0)
        white_dot.move_to(axes_big.coords_to_point(theta_graph, y_val))
        white_dot.fix_in_frame()
        self.add(white_dot)
        
        # Vertical line from glowdot to x-axis
        dot_pos = white_dot.get_center()
        x_axis_point = axes_big.coords_to_point(theta_graph, 0)
        vertical_line = Line(
            start=dot_pos,
            end=x_axis_point,
            color=WHITE,
            stroke_width=6
        )
        vertical_line.fix_in_frame()
        self.add(vertical_line)
        
        # === ADD EQUATIONS AND HEADINGS ===
        # Upper left: "Why this:" heading
        why_heading = TexText(
            r"\underline{Why this:}",
            font_size=130,
            color=WHITE
        )
        why_heading.fix_in_frame()
        why_heading.move_to(np.array([-4, 3, 0]))  # Upper left
        self.add(why_heading)
        
        # Upper left equation: ∫ E · dℓ = E (below "Why this:")
        faraday_integral_text = Tex(
            r"\int \vec{E} \cdot d\vec{\ell} = \mathcal{E}",
            font_size=100,
            color=WHITE,
            t2c={r"\vec{E}": YELLOW, r"\mathcal{E}": TEAL, r"d\vec{\ell}": ORANGE}
        )
        faraday_integral_text.fix_in_frame()
        faraday_integral_text.next_to(why_heading, DOWN, buff=0.25)
        # self.add(faraday_integral_text)
        
        # Left of graph: "creates this:" heading
        creates_heading = TexText(
            r"\underline{creates this:}",
            font_size=130,
            color=WHITE
        )
        creates_heading.fix_in_frame()
        creates_heading.move_to(np.array([-3.75, -1.25, 0]))  # Left of graph, same vertical position
        self.add(creates_heading)
        
        # Left of graph equation: E = -dPhi_B/dt (below "creates this:")
        emf_dphi_dt_text = Tex(
            r"\mathcal{E} = -\frac{d\Phi_B}{dt}",
            font_size=100,
            color=WHITE,
            t2c={r"\mathcal{E}": TEAL, r"\Phi_B": PURPLE_A}
        )
        emf_dphi_dt_text.fix_in_frame()
        emf_dphi_dt_text.next_to(creates_heading, DOWN, buff=0.25)
        # self.add(emf_dphi_dt_text)
        
        self.wait(0.5)
