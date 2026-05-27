from manimlib import *
import numpy as np
from manimlib.mobject.three_dimensions import Arrow3D, Cylinder
from manimlib.mobject.types.surface import ParametricSurface
from manimlib.utils.space_ops import get_norm, normalize


class Generator4_Thumbnail5(InteractiveScene):
    """Thumbnail: large AC generator diagram only, placed in the upper left."""
    def construct(self):
        # Set up camera and lighting — frame centred on generator
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 71, 0, (0, 0, 0), 8.0)

        # Enlargement factor (other thumbnails use 1.5 blocks / 1.5 plane)
        scale = 2.2

        # Color definitions
        red_block_color = "#E63946"
        blue_block_color = "#219EBC"
        cobalt_blue = "#2E5C8A"
        wire_color = WHITE

        # Scaled dimensions
        block_width = 1.5 * scale
        block_height = 1.5 * scale
        block_depth = 1.5 * scale
        plane_size = 1.5 * scale
        block_separation = plane_size + 0.2 * scale
        scene_center = np.array([0, 0, 0])

        left_block_center = scene_center + LEFT * (block_separation / 2 + block_width / 2)
        right_block_center = scene_center + RIGHT * (block_separation / 2 + block_width / 2)

        def create_block_with_text(width, height, depth, color, text_char):
            block = Group()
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
            front_text = Tex(text_char, font_size=int(48 * scale / 1.5), color=WHITE)
            front_text.move_to(np.array([0, depth/2 + 0.01, 0]))
            return block, front_text

        n_block, n_text = create_block_with_text(block_width, block_height, block_depth, red_block_color, "N")
        n_block.move_to(left_block_center)
        n_text.move_to(left_block_center + np.array([0, 0, block_depth/2]))
        n_text.set_z_index(1000)
        s_block, s_text = create_block_with_text(block_width, block_height, block_depth, blue_block_color, "S")
        s_block.move_to(right_block_center)
        s_text.move_to(right_block_center + np.array([0, 0, block_depth/2]))
        s_text.set_z_index(1000)

        # Center magnetic field line
        shaft_thickness = 0.12 * scale
        arrow_tip_height = 0.25 * scale
        arrow_base_radius = max(0.12 * scale, shaft_thickness * 0.8)
        n_right_face_center = left_block_center + np.array([block_width/2, 0, 0])
        s_left_face_center = right_block_center + np.array([-block_width/2, 0, 0])
        center_field_line = Arrow3D(
            start=n_right_face_center,
            end=s_left_face_center,
            thickness=shaft_thickness,
            height=arrow_tip_height,
            base_radius=arrow_base_radius,
            color=cobalt_blue,
            resolution=12
        ).set_color(cobalt_blue)
        center_field_line.apply_depth_test()
        center_field_line.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)

        # Wire loop
        plane_center = scene_center.copy()
        half_size = plane_size / 2
        x_const = plane_center[0]
        gap_size = 0.15 * scale
        wire_radius = 0.03 * scale
        rotation_angle_new = PI / 2
        rotation_center_new = plane_center
        cos_angle = np.cos(rotation_angle_new)
        sin_angle = np.sin(rotation_angle_new)

        def rotate_point_around_z(point, center):
            relative = point - center
            rotated_relative = np.array([
                cos_angle * relative[0] - sin_angle * relative[1],
                sin_angle * relative[0] + cos_angle * relative[1],
                relative[2]
            ])
            return center + rotated_relative

        def rotate_vector_around_z(vec):
            return np.array([
                cos_angle * vec[0] - sin_angle * vec[1],
                sin_angle * vec[0] + cos_angle * vec[1],
                vec[2]
            ])

        gap_half = gap_size / 2
        top_right_orig = np.array([x_const, plane_center[1] + half_size, plane_center[2] + half_size])
        gap_start_orig = np.array([x_const, plane_center[1] + gap_half, plane_center[2] + half_size])
        gap_end_orig = np.array([x_const, plane_center[1] - gap_half, plane_center[2] + half_size])
        bottom_right_orig = np.array([x_const, plane_center[1] - half_size, plane_center[2] + half_size])
        bottom_left_orig = np.array([x_const, plane_center[1] - half_size, plane_center[2] - half_size])
        top_left_orig = np.array([x_const, plane_center[1] + half_size, plane_center[2] - half_size])

        top_right = rotate_point_around_z(top_right_orig, rotation_center_new)
        gap_start = rotate_point_around_z(gap_start_orig, rotation_center_new)
        gap_end = rotate_point_around_z(gap_end_orig, rotation_center_new)
        bottom_right = rotate_point_around_z(bottom_right_orig, rotation_center_new)
        bottom_left = rotate_point_around_z(bottom_left_orig, rotation_center_new)
        top_left = rotate_point_around_z(top_left_orig, rotation_center_new)

        wire_segments_new = Group()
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
        wire_segments_new.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)

        gap_center_y = plane_center[1]
        gap_center_z = plane_center[2] + half_size
        gap_center_orig = np.array([x_const, gap_center_y, gap_center_z])
        gap_center = rotate_point_around_z(gap_center_orig, rotation_center_new)

        wire1_length = 0.4 * scale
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

        small_wire1_length = 0.12 * scale
        small_wire1_start = wire1_end.copy()
        small_wire1_dir = rotate_vector_around_z(np.array([0, small_wire1_length, 0]))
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

        short_wire_length = 0.12 * scale
        short_wire_start = wire2_end.copy()
        short_wire_dir = rotate_vector_around_z(np.array([0, -small_wire1_length, 0]))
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

        def create_annulus_3d(inner_radius, outer_radius, height, center_pos, axis_direction=OUT, resolution=(32, 8)):
            annulus_group = Group()
            axis = normalize(axis_direction)
            if abs(np.dot(axis, UP)) < 0.9:
                v1 = normalize(np.cross(axis, UP))
            else:
                v1 = normalize(np.cross(axis, RIGHT))
            v2 = normalize(np.cross(axis, v1))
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

        slip_ring1_inner_radius = 0.2 * scale
        slip_ring1_outer_radius = 0.4 * scale
        slip_ring1_height = 0.3 * scale
        slip_ring1_z_pos = gap_center_z + 0.6 * scale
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

        slip_ring2_inner_radius = 0.1 * scale
        slip_ring2_outer_radius = 0.3 * scale
        slip_ring2_height = 0.3 * scale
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

        perpendicular_wire_length = 0.6 * scale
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

        # Group entire diagram and rotate 90° about horizontal (y) axis
        diagram_group = Group(
            n_block, n_text, s_block, s_text,
            center_field_line,
            *wire_segments_new,
            wire1, wire2, small_wire1, short_wire,
            *slip_ring1, *slip_ring2,
            perp_wire1, perp_wire2,
        )
        diagram_group.rotate(90 * DEGREES, axis=UP)
        self.add(diagram_group)

        self.wait(0.5)
