from manimlib import *
import numpy as np
import math

from typing import Tuple, Union
from itertools import zip_longest
from itertools import zip_longest


# Custom Sphere class without artifacts
class SphereNoArtifacts(Surface):
    """
    Custom Sphere class that avoids pole artifacts by using a tighter v_range
    and higher resolution. The v_range is chosen to be just tight enough to
    avoid the problematic pole regions while maintaining a visually complete sphere.
    """
    def __init__(
        self,
        radius: float = 1.0,
        resolution: Tuple[int, int] = (101, 51),
        **kwargs,
    ):
        # Use a very tight v_range that's just enough to avoid pole artifacts
        # but still looks complete (no visible holes)
        # 1e-3 radians = ~0.057 degrees - tight enough to avoid artifacts,
        # but loose enough to look complete
        v_range = (1e-3, PI - 1e-3)
        u_range = (0, TAU)
        
        self.radius = radius
        super().__init__(
            u_range=u_range,
            v_range=v_range,
            resolution=resolution,
            **kwargs
        )

    def uv_func(self, u: float, v: float) -> np.ndarray:
        return self.radius * np.array([
            math.cos(u) * math.sin(v),
            math.sin(u) * math.sin(v),
            -math.cos(v)
        ])



class CEnergy1(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_10_capacitor_energy/audio/Lecture_10_CEnergy_edited_1.mp3')

        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        
        # Color definitions
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        metallic_silver = "#808080"  # Silver color for initial state
        yellow_color = YELLOW
        
        # Capacitor dimensions
        plate_width = 3.5
        plate_height = 3.5
        plate_thickness = 0.18
        plate_separation = 1.2
        
        # Final colors (will be animated to later)
        charge_tinge_amount = 0.65
        base_color = "#555555"
        top_plate_color_final = interpolate_color(base_color, vibrant_red, charge_tinge_amount)
        bottom_plate_color_final = interpolate_color(base_color, vibrant_blue, charge_tinge_amount)
        
        # Start with silver for all mobjects
        initial_color = metallic_silver
        
        def create_plate_box(width, height, thickness, plate_color):
            box = Group()
            
            def front_face(u, v):
                return np.array([u, -thickness/2, v])
            front = ParametricSurface(
                uv_func=front_face,
                u_range=(-width/2, width/2),
                v_range=(-height/2, height/2),
                resolution=(16, 16),
                color=plate_color
            )
            front.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def back_face(u, v):
                return np.array([u, thickness/2, v])
            back = ParametricSurface(
                uv_func=back_face,
                u_range=(-width/2, width/2),
                v_range=(-height/2, height/2),
                resolution=(16, 16),
                color=plate_color
            )
            back.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def top_face(u, v):
                return np.array([u, v, height/2])
            top = ParametricSurface(
                uv_func=top_face,
                u_range=(-width/2, width/2),
                v_range=(-thickness/2, thickness/2),
                resolution=(16, 8),
                color=plate_color
            )
            top.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def bottom_face(u, v):
                return np.array([u, v, -height/2])
            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width/2, width/2),
                v_range=(-thickness/2, thickness/2),
                resolution=(16, 8),
                color=plate_color
            )
            bottom.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def left_face(u, v):
                return np.array([-width/2, u, v])
            left = ParametricSurface(
                uv_func=left_face,
                u_range=(-thickness/2, thickness/2),
                v_range=(-height/2, height/2),
                resolution=(8, 16),
                color=plate_color
            )
            left.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def right_face(u, v):
                return np.array([width/2, u, v])
            right = ParametricSurface(
                uv_func=right_face,
                u_range=(-thickness/2, thickness/2),
                v_range=(-height/2, height/2),
                resolution=(8, 16),
                color=plate_color
            )
            right.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            box.add(front, back, top, bottom, left, right)
            return box
        
        # Create capacitor plates on the left side
        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, initial_color)
        top_plate.move_to(np.array([-3.5, plate_separation/2, 0]))
        
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, initial_color)
        bottom_plate.move_to(np.array([-3.5, -plate_separation/2, 0]))
        
        # Add wire cylinders above and below plates
        wire_length = 0.75  # 50% shorter (was 1.5)
        wire_radius = 0.1
        
        top_wire = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire.move_to(top_plate.get_center() + np.array([0, plate_thickness/2 + wire_length/2, 0]))
        top_wire.set_color(initial_color)
        
        bottom_wire = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire.move_to(bottom_plate.get_center() + np.array([0, -plate_thickness/2 - wire_length/2, 0]))
        bottom_wire.set_color(initial_color)
        
        capacitor_plates = Group(top_plate, bottom_plate, top_wire, bottom_wire)
        
        # Create equations on the right side (smaller and more leftward)
        eq1 = Tex(r"U = \frac{1}{2} CV^2", font_size=32, color=WHITE)
        eq1.fix_in_frame()
        eq1[0].set_color(PURPLE)
        eq1[5].set_color(BLUE_B)
        eq1[6].set_color(TEAL)
        eq1.move_to(np.array([1.5, 1.5, 0]))
        
        eq2 = Tex(r"U = \frac{1}{2} QV", font_size=32, color=WHITE)
        eq2.fix_in_frame()
        eq2[0].set_color(PURPLE)
        eq2[5].set_color(vibrant_red)
        eq2[6].set_color(TEAL)
        eq2.next_to(eq1, DOWN, buff=0.3)
        
        eq3 = Tex(r"U = \frac{1}{2} \frac{Q^2}{C}", font_size=32, color=WHITE)
        eq3.fix_in_frame()
        eq3[0].set_color(PURPLE)
        eq3[5].set_color(vibrant_red)
        eq3[8].set_color(BLUE_B)
        eq3.next_to(eq2, DOWN, buff=0.3)
        
        # Create large curly brace to the right of equations (large enough to encompass all three)
        equations_group = VGroup(eq1, eq2, eq3)
        # Calculate the height needed for the brace
        equations_height = equations_group.get_height()
        # Use a larger font size for the brace to ensure it covers all equations
        curly_brace = Tex(r"\}", font_size=300, color=WHITE)
        curly_brace.fix_in_frame()
        # Scale the brace to match the equations height with some padding
        # curly_brace.set_height(equations_height * 1)
        # Position it to the right of the equations, vertically centered
        curly_brace.next_to(equations_group, RIGHT, buff=0.5)
        # Center it vertically with the equations
        # curly_brace.move_to(np.array([curly_brace.get_center()[0], equations_group.get_center()[1], 0]))
        
        # Create question text
        question_text = TexText(r"But where is \\ it stored?", font_size=40, color=WHITE)
        question_text.fix_in_frame()
        question_text.next_to(curly_brace, RIGHT, buff=0.3)
        
        # Step 1: Fade in by letter the first equation
        
        # Step 2: Fade in capacitor plates on the left
        self.play(DrawMeshThenFill3D(capacitor_plates), run_time=1)  # ⏱️ t = 0:00.00
        
        # Step 3: Quickly show color fade to vibrant red/blue
        def update_colors(mob, alpha: float):
            # Interpolate from initial_color (silver) to final colors
            # Top plate -> red
            for face in top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(initial_color, top_plate_color_final, alpha))
            top_wire.set_color(interpolate_color(initial_color, top_plate_color_final, alpha))
            
            # Bottom plate -> blue
            for face in bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(initial_color, bottom_plate_color_final, alpha))
            bottom_wire.set_color(interpolate_color(initial_color, bottom_plate_color_final, alpha))
        
        color_animation = UpdateFromAlphaFunc(capacitor_plates, update_colors, run_time=1.0)
        self.play(color_animation)  # ⏱️ t = 0:01.00
        self.play(FadeInByLetter(eq1), run_time=1)  # ⏱️ t = 0:02.00


        # Step 4: Fade in by letter the second equation
        self.play(FadeInByLetter(eq2), run_time=1)  # ⏱️ t = 0:03.00
        
        # Step 5: Fade in by letter the third equation
        self.play(FadeInByLetter(eq3), run_time=1)  # ⏱️ t = 0:04.00
        self.wait(2.5)  # ⏱️ t = 0:05.00

        self.play(FlashAround(eq2[5]),FlashAround(eq3[5]),run_time=0.75)  # ⏱️ t = 0:07.50
        self.wait(0.25)  # ⏱️ t = 0:08.25
        self.play(FlashAround(eq1[6]),FlashAround(eq2[6]),run_time=0.75)  # ⏱️ t = 0:08.50
        self.wait(0.25)  # ⏱️ t = 0:09.25
        self.play(FlashAround(eq1[5]),FlashAround(eq3[8]),run_time=0.75)  # ⏱️ t = 0:09.50
        self.wait(3.75)  # ⏱️ t = 0:10.25
        # Step 6: Draw border then fill the curly brace
        self.play(DrawBorderThenFill(curly_brace), run_time=1.0)  # ⏱️ t = 0:14.00
        
        # Step 7: Fade in the question text
        self.play(FadeIn(question_text), run_time=1)  # ⏱️ t = 0:15.00
        
        # Step 8: Short pause
        self.wait(3.5)  # ⏱️ t = 0:16.00
        
        # Step 9: Briefly highlight both plates by changing to yellow, then back
        def highlight_to_yellow(mob, alpha: float):
            # Interpolate to yellow
            for face in top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(top_plate_color_final, yellow_color, alpha))
            top_wire.set_color(interpolate_color(top_plate_color_final, yellow_color, alpha))
            for face in bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(bottom_plate_color_final, yellow_color, alpha))
            bottom_wire.set_color(interpolate_color(bottom_plate_color_final, yellow_color, alpha))
        
        def highlight_back(mob, alpha: float):
            # Interpolate back from yellow
            for face in top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(yellow_color, top_plate_color_final, alpha))
            top_wire.set_color(interpolate_color(yellow_color, top_plate_color_final, alpha))
            for face in bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(yellow_color, bottom_plate_color_final, alpha))
            bottom_wire.set_color(interpolate_color(yellow_color, bottom_plate_color_final, alpha))
        
        highlight_animation = UpdateFromAlphaFunc(capacitor_plates, highlight_to_yellow, run_time=1)
        self.play(highlight_animation)  # ⏱️ t = 0:19.50
        self.wait(1)  # ⏱️ t = 0:20.50
        highlight_back_animation = UpdateFromAlphaFunc(capacitor_plates, highlight_back, run_time=1)
        self.play(highlight_back_animation)  # ⏱️ t = 0:21.50
        
        self.wait(2)  # ⏱️ t = 0:22.50
        
        # Fade out equations, curly brace, and question text
        self.play(
            UnDrawBorderThenFadeFill(equations_group),
            UnDrawBorderThenFadeFill(curly_brace),
            UnDrawBorderThenFadeFill(question_text),
            run_time=1.5
        )  # ⏱️ t = 0:24.50
        self.wait(0.5)  # ⏱️ t = 0:26.00
        
        # Rotate plates to face-on view and fade in spherical plates
        left_center = np.array([-3.5, 0, 0])
        
        # Create spherical plates on the right side
        right_center = np.array([3.5, 0.0, 0.0])
        sphere_radius = 1.0
        sphere_separation = 3.0
        
        pos_center = right_center + np.array([0, sphere_separation / 2, 0])
        neg_center = right_center - np.array([0, sphere_separation / 2, 0])
        
        pos_sphere = SphereNoArtifacts(radius=sphere_radius, resolution=(72, 40))
        pos_sphere.move_to(pos_center)
        pos_sphere.set_color(top_plate_color_final)
        pos_sphere.set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
        
        neg_sphere = SphereNoArtifacts(radius=sphere_radius, resolution=(72, 40))
        neg_sphere.move_to(neg_center)
        neg_sphere.set_color(bottom_plate_color_final)
        neg_sphere.set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
        
        lead_radius = 0.08
        lead_length = 1.0
        
        pos_lead = Cylinder(radius=lead_radius, height=lead_length, axis=UP).set_color(top_plate_color_final)
        pos_lead.move_to(pos_center + np.array([0, sphere_radius + lead_length / 2, 0]))
        
        neg_lead = Cylinder(radius=lead_radius, height=lead_length, axis=DOWN).set_color(bottom_plate_color_final)
        neg_lead.move_to(neg_center - np.array([0, sphere_radius + lead_length / 2, 0]))
        
        spherical_group = Group(pos_sphere, neg_sphere, pos_lead, neg_lead)
        self.wait(1.5)  # ⏱️ t = 0:26.50
        # Rotate parallel plates to face-on and simultaneously fade in spherical plates
            # capacitor_plates.animate.rotate(PI/2, axis=UP, about_point=left_center),
        capacitor_plates2 = capacitor_plates.copy()
        self.play(
            FadeMeshThenUnDraw3D(capacitor_plates),
            DrawMeshThenFill3D(spherical_group),
            run_time=1
        )  # ⏱️ t = 0:28.00
        self.wait(1.5)  # ⏱️ t = 0:29.00
        
        # Add text below both capacitors
        u_different_text = TexText(r"$U$ is different for same $Q$…", font_size=40, color=WHITE)
        u_different_text.fix_in_frame()
        u_different_text[0].set_color(PURPLE)
        u_different_text[19].set_color(vibrant_red)
        u_different_text.move_to(np.array([0, -3.5, 0]))
        self.play(FadeInByLetter(u_different_text), run_time=1)  # ⏱️ t = 0:30.50
        
        self.wait(3.5)  # ⏱️ t = 0:31.50
        self.play(
            DrawMeshThenFill3D(capacitor_plates2),
            run_time=1
        )  # ⏱️ t = 0:35.00
        
        # Create field lines for parallel plates
        num_arrows_x = 5
        num_arrows_z = 5
        edge_buffer = 0.2
        arrow_spacing_x = (plate_width - 2 * edge_buffer) / (num_arrows_x - 1) if num_arrows_x > 1 else 0
        arrow_spacing_z = (plate_height - 2 * edge_buffer) / (num_arrows_z - 1) if num_arrows_z > 1 else 0
        plate_span_y = plate_separation - plate_thickness
        
        plate_field_lines = Group()
        for ix in range(num_arrows_x):
            for iz in range(num_arrows_z):
                x_offset = -plate_width / 2 + edge_buffer + ix * arrow_spacing_x
                z_offset = -plate_height / 2 + edge_buffer + iz * arrow_spacing_z
                
                start_point = left_center + np.array([x_offset, plate_separation / 2 - plate_thickness / 2, z_offset])
                end_point = start_point - np.array([0, plate_span_y, 0])
                
                arrow = Arrow3D(
                    start=start_point,
                    end=end_point,
                    thickness=0.08,
                    height=0.22,
                    base_radius=0.085,
                    color=yellow_color,
                )
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_color(yellow_color)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_color(yellow_color)
                # Set all arrow components to opacity 0 initially
                arrow.set_opacity(0.0)
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_opacity(0.0)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_opacity(0.0)
                plate_field_lines.add(arrow)
        
        # Create field lines for spherical plates
        def unit(vec):
            norm = np.linalg.norm(vec)
            return vec / norm if norm > 1e-8 else vec
        
        axis_dir = unit(neg_center - pos_center)
        reference = np.array([1.0, 0.0, 0.0])
        if np.linalg.norm(np.cross(axis_dir, reference)) < 1e-6:
            reference = np.array([0.0, 0.0, 1.0])
        u_dir = unit(np.cross(axis_dir, reference))
        v_dir = np.cross(axis_dir, u_dir)
        separation = np.linalg.norm(neg_center - pos_center)
        travel_length = separation - 2 * sphere_radius
        
        theta_vals = np.linspace(0.4, np.pi - 0.4, 5)
        phi_vals = np.linspace(0, TAU, 6, endpoint=False)
        
        def bezier_curve(points, t):
            pts = list(points)
            while len(pts) > 1:
                pts = [(1 - t) * pts[i] + t * pts[i + 1] for i in range(len(pts) - 1)]
            return pts[0]
        
        def generate_curved_path(start_dir, phi):
            direction = unit(start_dir)
            start_point = pos_center + direction * sphere_radius
            
            mirrored_direction = np.array([direction[0], -direction[1], direction[2]])
            mirrored_direction = unit(mirrored_direction)
            end_point = neg_center + mirrored_direction * (sphere_radius - 1e-2)
            
            mid1 = pos_center + direction * (sphere_radius + travel_length * 0.45)
            mid2 = neg_center + mirrored_direction * (sphere_radius + travel_length * 0.45)
            
            lateral = unit(np.cos(phi) * u_dir + np.sin(phi) * v_dir)
            curvature_strength = sphere_radius * (1 - abs(np.dot(direction, axis_dir))) * 1.2
            mid_offset = lateral * curvature_strength
            
            control_points = [
                start_point,
                mid1 + mid_offset,
                mid2 + mid_offset,
                end_point,
            ]
            
            samples = np.linspace(0, 1, 120)
            return [bezier_curve(control_points, t) for t in samples]
        
        spherical_field_lines = Group()
        line_thickness = 0.1
        
        for theta in theta_vals:
            if theta > np.pi / 2:
                continue
            for phi in phi_vals:
                direction = (
                    np.sin(theta) * np.cos(phi) * u_dir
                    + np.sin(theta) * np.sin(phi) * v_dir
                    + np.cos(theta) * axis_dir
                )
                direction = unit(direction)
                path_points = generate_curved_path(direction, phi)
                if len(path_points) < 4:
                    continue
                
                segments = Group()
                for p0, p1 in zip(path_points[:-1], path_points[1:]):
                    if np.linalg.norm(p1 - p0) < 1e-6:
                        continue
                    segment = Line3D(
                        start=p0,
                        end=p1,
                        width=line_thickness,
                        color=yellow_color,
                    )
                    segments.add(segment)
                
                mid_point = path_points[len(path_points) // 2]
                cone_height = 0.5
                cone_radius = line_thickness * 1.5
                arrow_cone = Cone(base_radius=cone_radius, height=cone_height).set_color(yellow_color)
                arrow_cone.rotate(PI / 2, axis=RIGHT)
                arrow_cone.move_to(mid_point)
                segments.add(arrow_cone)
                
                # Set initial opacity to 0 for fade in animation
                for seg in segments:
                    seg.set_opacity(0.0)
                
                spherical_field_lines.add(segments)
        
        # Add field lines to scene (they start invisible)
        self.add(plate_field_lines)
        self.add(spherical_field_lines)
        
        # Animate in field lines using UpdateFromAlphaFunc
        def fade_in_parallel_lines(mob, alpha):
            for arrow in plate_field_lines:
                arrow.set_opacity(alpha)
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_opacity(alpha)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_opacity(alpha)
        
        def fade_in_spherical_lines(mob, alpha):
            for line_group in spherical_field_lines:
                for seg in line_group:
                    seg.set_opacity(alpha)
        
        # Use dummy mobjects for the animation
        dummy_parallel = Dot().set_opacity(0)
        dummy_spherical = Dot().set_opacity(0)
        self.add(dummy_parallel, dummy_spherical)
        self.wait(3)  # ⏱️ t = 0:36.00
        # Animate both simultaneously with staggered effect
        self.play(
            UpdateFromAlphaFunc(dummy_parallel, fade_in_parallel_lines, run_time=2),
            UpdateFromAlphaFunc(dummy_spherical, fade_in_spherical_lines, run_time=2),
        )  # ⏱️ t = 0:39.00
        self.remove(dummy_parallel, dummy_spherical)
        
        # Add rotation updaters
        plate_rotation_speed = 12 * DEGREES
        sphere_rotation_speed = 10 * DEGREES
        
        def rotate_parallel_group(mob, dt):
            mob.rotate(plate_rotation_speed * dt, axis=UP, about_point=left_center)
        
        def rotate_parallel_lines(mob, dt):
            mob.rotate(plate_rotation_speed * dt, axis=UP, about_point=left_center)
        
        def rotate_sphere_group(mob, dt):
            mob.rotate(sphere_rotation_speed * dt, axis=UP, about_point=right_center)
        
        def rotate_sphere_lines(mob, dt):
            mob.rotate(sphere_rotation_speed * dt, axis=UP, about_point=right_center)
        
        capacitor_plates2.add_updater(rotate_parallel_group)
        plate_field_lines.add_updater(rotate_parallel_lines)
        spherical_group.add_updater(rotate_sphere_group)
        spherical_field_lines.add_updater(rotate_sphere_lines)
        
        self.wait(10.0)  # ⏱️ t = 0:41.00
        
        # Fade out "U is different..." text
        self.play(FadeOutByLetter(u_different_text), run_time=1.0)  # ⏱️ t = 0:51.00
        self.wait(2)  # ⏱️ t = 0:52.00
        # Add "This video:" text
        this_video_text = TexText(r"This video:", font_size=40, color=WHITE)
        this_video_text.fix_in_frame()
        this_video_text.move_to(np.array([0, -0.75, 0]))
        self.play(FadeInByLetter(this_video_text), run_time=1)  # ⏱️ t = 0:54.00
        
        # Add numbered list items one by one, left-aligned
        item1 = TexText(r"1. Recap electrical energy", font_size=36, color=WHITE)
        item1.fix_in_frame()
        item1.next_to(this_video_text, DOWN, buff=0.4)
        item1[7:23].set_color(PURPLE)
        # item1[7:23].set_color(PURPLE)
        # Align to left edge of "This video:" text
        # item1.align_to(this_video_text, LEFT).shift(1*LEFT)
        self.wait(3)  # ⏱️ t = 0:55.00
        self.play(FadeInByLetter(item1), run_time=1)  # ⏱️ t = 0:58.00
        
        item2 = TexText(r"2. Derive the capacitor energy formulae", font_size=36, color=WHITE)
        item2.fix_in_frame()
        item2.next_to(item1, DOWN, buff=0.3)
        item2[20:26].set_color(PURPLE)
        # item2.align_to(item1, LEFT)
        self.wait(6)  # ⏱️ t = 0:59.00
        self.play(FadeInByLetter(item2), run_time=1)  # ⏱️ t = 1:05.00
        
        item3 = TexText(r"3. Energy $\Leftrightarrow$ Electric field", font_size=36, color=WHITE)
        item3.fix_in_frame()
        item3.next_to(item2, DOWN, buff=0.3)
        item3[2:8].set_color(PURPLE)
        item3[9:22].set_color(YELLOW)
        # item3.align_to(item1, LEFT)
        self.wait(7)  # ⏱️ t = 1:06.00
        self.play(FadeInByLetter(item3), run_time=1)  # ⏱️ t = 1:13.00
        
        item4 = TexText(r"4. Generalise static electrical energy", font_size=36, color=WHITE)
        item4.fix_in_frame()
        item4.next_to(item3, DOWN, buff=0.3)
        item4[18:34].set_color(PURPLE)
        # item4.align_to(item1, LEFT)
        self.wait(5)  # ⏱️ t = 1:14.00
        self.play(FadeInByLetter(item4), run_time=1)  # ⏱️ t = 1:19.00
        
        self.wait(11)  # ⏱️ t = 1:20.00
        
        # Fade out everything at the end
        all_elements = Group(
            this_video_text,
            item1,
            item2,
            item3,
            item4
        )
        ThreeDElements = Group(
            capacitor_plates2,
            plate_field_lines,
            spherical_group,
            spherical_field_lines
        )


        self.play(FadeOut(all_elements),FadeMeshThenUnDraw3D(ThreeDElements) ,run_time=1.5)  # ⏱️ t = 1:31.00
        self.wait(0.1)  # ⏱️ t = 1:32.50


class CEnergy2(InteractiveScene):
    def construct(self):
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_10_capacitor_energy/audio/Lecture_10_CEnergy_edited_2.mp3')

        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        
        # Color definitions
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        metallic_silver = "#808080"
        teal_color = TEAL
        purple_color = PURPLE
        gold_color = GOLD
        gray_color = GREY
        
        # Step 1: Write heading "Electrical Energy $U$:"
        heading1 = TexText(r"Electrical Energy $U$:", font_size=42, color=WHITE)
        heading1.fix_in_frame()
        heading1.move_to(ORIGIN)
        heading1.set_color_by_tex("U", purple_color)  # Color the U
        heading1[0:16].set_color(purple_color)
        self.play(FadeInByLetter(heading1), run_time=1.5)  # ⏱️ t = 0:00.00
        self.wait(8.0)  # ⏱️ t = 0:01.50
        
        # Step 2: ReplacementTransform to full text
        heading2 = TexText(r"Electrical Energy $U$: Moving charge $Q$ \\ through Voltage $V$", font_size=42, color=WHITE)
        heading2.fix_in_frame()
        heading2.move_to(ORIGIN)
        heading2.set_color_by_tex("U", purple_color)  # Color the U
        heading2.set_color_by_tex("Q", vibrant_red)  # Color the Q
        heading2.set_color_by_tex("V", teal_color)  # Color the V
        heading2[0:16].set_color(purple_color)
        heading2[24:30].set_color(vibrant_red)
        heading2[38:45].set_color(TEAL)
        
        self.play(ReplacementTransform(heading1, heading2), run_time=1.5)  # ⏱️ t = 0:09.50
        self.wait(0.5)  # ⏱️ t = 0:11.00
        
        # Step 3: FlashAround
        self.play(FlashAround(heading2, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 0:11.50
        self.wait(1.0)  # ⏱️ t = 0:12.50
        
        # Step 4: Shrink and move to lower left
        heading2.generate_target()
        heading2.target.scale(0.7)
        heading2.target.move_to(np.array([0, -3, 0]))
        self.play(MoveToTarget(heading2), run_time=1.5)  # ⏱️ t = 0:13.50
        self.wait(1)  # ⏱️ t = 0:15.00
        
        # Step 5: DrawBorderThenFill the main scene from Capacitor2
        # Capacitor dimensions
        plate_width = 3.5
        plate_height = 3.5
        plate_thickness = 0.15
        plate_separation = 1.2
        
        def create_plate_box(width, height, thickness, plate_color):
            box = Group()
            
            def front_face(u, v):
                return np.array([u, -thickness/2, v])
            front = ParametricSurface(
                uv_func=front_face,
                u_range=(-width/2, width/2),
                v_range=(-height/2, height/2),
                resolution=(16, 16),
                color=plate_color
            )
            front.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def back_face(u, v):
                return np.array([u, thickness/2, v])
            back = ParametricSurface(
                uv_func=back_face,
                u_range=(-width/2, width/2),
                v_range=(-height/2, height/2),
                resolution=(16, 16),
                color=plate_color
            )
            back.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def top_face(u, v):
                return np.array([u, v, height/2])
            top = ParametricSurface(
                uv_func=top_face,
                u_range=(-width/2, width/2),
                v_range=(-thickness/2, thickness/2),
                resolution=(16, 8),
                color=plate_color
            )
            top.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def bottom_face(u, v):
                return np.array([u, v, -height/2])
            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width/2, width/2),
                v_range=(-thickness/2, thickness/2),
                resolution=(16, 8),
                color=plate_color
            )
            bottom.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def left_face(u, v):
                return np.array([-width/2, u, v])
            left = ParametricSurface(
                uv_func=left_face,
                u_range=(-thickness/2, thickness/2),
                v_range=(-height/2, height/2),
                resolution=(8, 16),
                color=plate_color
            )
            left.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def right_face(u, v):
                return np.array([width/2, u, v])
            right = ParametricSurface(
                uv_func=right_face,
                u_range=(-thickness/2, thickness/2),
                v_range=(-height/2, height/2),
                resolution=(8, 16),
                color=plate_color
            )
            right.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            box.add(front, back, top, bottom, left, right)
            return box
        
        # Create 3D capacitor plates on right side
        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        top_plate.move_to(np.array([4, plate_separation/2, 0]))
        
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        bottom_plate.move_to(np.array([4, -plate_separation/2, 0]))
        
        wire_length = 0.75  # 50% shorter (was 1.5)
        wire_radius = 0.08
        
        top_wire = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire.move_to(top_plate.get_center() + np.array([0, plate_thickness/2 + wire_length/2, 0]))
        top_wire.set_color(metallic_silver)
        
        bottom_wire = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire.move_to(bottom_plate.get_center() + np.array([0, -plate_thickness/2 - wire_length/2, 0]))
        bottom_wire.set_color(metallic_silver)
        
        capacitor_3d = Group(top_plate, bottom_plate, top_wire, bottom_wire)
        
        # Create circuit capacitor symbol on left side
        cap_line_left = Line(
            start=np.array([-2, 0.15, 0]),
            end=np.array([-1, 0.15, 0]),
            stroke_width=5,
            color=WHITE
        )
        cap_line_right = Line(
            start=np.array([-2, -0.15, 0]),
            end=np.array([-1, -0.15, 0]),
            stroke_width=5,
            color=WHITE
        )
        circuit_capacitor = VGroup(cap_line_left, cap_line_right)
        circuit_capacitor.fix_in_frame()
        
        # Draw 3D capacitor and circuit symbol simultaneously
        self.play(
            DrawMeshThenFill3D(capacitor_3d),
            DrawBorderThenFill(circuit_capacitor),
            run_time=2.0
        )  # ⏱️ t = 0:16.00
        self.wait(2)  # ⏱️ t = 0:18.00
        
        # Create battery
        battery_scale = 1.5
        battery_line1 = Line(
            start=np.array([-0.25 * battery_scale, -0.25 * battery_scale, 0]),
            end=np.array([0.25 * battery_scale, -0.25 * battery_scale, 0]),
            stroke_width=4,
            color=WHITE
        )
        battery_line2 = Line(
            start=np.array([-0.4 * battery_scale, -0.1 * battery_scale, 0]),
            end=np.array([0.4 * battery_scale, -0.1 * battery_scale, 0]),
            stroke_width=4,
            color=WHITE
        )
        battery_line3 = Line(
            start=np.array([-0.25 * battery_scale, 0.1 * battery_scale, 0]),
            end=np.array([0.25 * battery_scale, 0.1 * battery_scale, 0]),
            stroke_width=4,
            color=WHITE
        )
        battery_line4 = Line(
            start=np.array([-0.4 * battery_scale, 0.25 * battery_scale, 0]),
            end=np.array([0.4 * battery_scale, 0.25 * battery_scale, 0]),
            stroke_width=4,
            color=WHITE
        )
        battery_connecting_line = Line(
            start=np.array([0, -0.1 * battery_scale, 0]),
            end=np.array([0, 0.1 * battery_scale, 0]),
            stroke_width=3,
            color=WHITE
        )
        
        battery = VGroup(battery_line1, battery_line2, battery_line3, battery_line4, battery_connecting_line)
        battery.move_to(np.array([-5, 0, 0]))
        battery.fix_in_frame()
        
        # Add + and - labels
        plus_label = TexText("+", font_size=28).set_color(vibrant_red)
        plus_label.fix_in_frame()
        plus_label.move_to(np.array([-4.5, 0.4 * battery_scale, 0]))
        
        minus_label = TexText(r"$-$", font_size=28).set_color(vibrant_blue)
        minus_label.fix_in_frame()
        minus_label.move_to(np.array([-4.5, -0.4 * battery_scale, 0]))
        
        # Create wires
        wire_battery_top = Line(
            start=np.array([-5, 0.25 * battery_scale, 0]),
            end=np.array([-5, 2.5, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_battery_top.fix_in_frame()
        
        wire_battery_bottom = Line(
            start=np.array([-5, -0.25 * battery_scale, 0]),
            end=np.array([-5, -2.5, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_battery_bottom.fix_in_frame()
        
        wire_top_horizontal = Line(
            start=np.array([-5, 2.5, 0]),
            end=np.array([-2.5, 2.5, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_top_horizontal.fix_in_frame()
        
        wire_bottom_horizontal = Line(
            start=np.array([-5, -2.5, 0]),
            end=np.array([-2.5, -2.5, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_bottom_horizontal.fix_in_frame()
        
        wire_from_cap_top = Line(
            start=np.array([-1.5, 0.2, 0]),
            end=np.array([-1.5, 2.5, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_from_cap_top.fix_in_frame()
        
        wire_from_cap_bottom = Line(
            start=np.array([-1.5, -0.2, 0]),
            end=np.array([-1.5, -2.5, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_from_cap_bottom.fix_in_frame()
        
        wire_right_top = Line(
            start=np.array([-1.5, 2.5, 0]),
            end=np.array([-5, 2.5, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_top.fix_in_frame()
        
        wire_right_bottom = Line(
            start=np.array([-1.5, -2.5, 0]),
            end=np.array([-5, -2.5, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_bottom.fix_in_frame()
        
        circuit_wires = VGroup(
            wire_battery_top, wire_battery_bottom,
            wire_top_horizontal, wire_bottom_horizontal,
            wire_from_cap_top, wire_from_cap_bottom,
            wire_right_top, wire_right_bottom
        )
        
        # Create timer
        self.time_value = ValueTracker(0.0)
        
        pause_button = Circle(radius=0.25, color=BLUE, fill_opacity=0.8)
        pause_lines = VGroup(
            Line(start=UP*0.12 + LEFT*0.06, end=DOWN*0.12 + LEFT*0.06, stroke_width=4, color=WHITE),
            Line(start=UP*0.12 + RIGHT*0.06, end=DOWN*0.12 + RIGHT*0.06, stroke_width=4, color=WHITE)
        )
        pause_symbol = VGroup(pause_button, pause_lines)
        pause_symbol.move_to(np.array([0, 3.5, 0]))
        pause_symbol.fix_in_frame()
        
        self.time_display = always_redraw(lambda: TexText(
            f"$t = {self.time_value.get_value():.1f}$ s",
            font_size=32
        ).set_color(PURPLE_A).next_to(pause_symbol, DOWN, buff=0.2))
        self.time_display.fix_in_frame()
        
        time_display_initial = TexText(
            f"$t = {self.time_value.get_value():.1f}$ s",
            font_size=32
        ).set_color(PURPLE_A).next_to(pause_symbol, DOWN, buff=0.2)
        time_display_initial.fix_in_frame()
        
        self.time_label = TexText("time", font_size=24, color=WHITE)
        self.time_label.next_to(time_display_initial, DOWN, buff=0.15)
        self.time_label.fix_in_frame()
        
        # Fade in rest of circuit
        self.play(
            DrawBorderThenFill(circuit_wires),
            DrawBorderThenFill(battery),
            DrawBorderThenFill(plus_label),
            DrawBorderThenFill(minus_label),
            DrawBorderThenFill(pause_symbol),
            FadeInByLetter(time_display_initial),
            FadeInByLetter(self.time_label),
            run_time=2.0
        )  # ⏱️ t = 0:20.00
        
        # Replace static time display with updating version
        self.add(self.time_display)
        self.remove(time_display_initial)
        
        self.wait(4)  # ⏱️ t = 0:22.00
        
        # Transform pause to play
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
        play_symbol.fix_in_frame()
        
        self.play(ReplacementTransform(pause_symbol, play_symbol), run_time=0.5)  # ⏱️ t = 0:26.00
        
        # Charging animation
        def exponential_charge(t: float) -> float:
            k = 5.0
            return 1 - np.exp(-k * t)
        
        upper_wires = VGroup(wire_battery_top, wire_top_horizontal, wire_from_cap_top, wire_right_top)
        lower_wires = VGroup(wire_battery_bottom, wire_bottom_horizontal, wire_from_cap_bottom, wire_right_bottom)
        
        def update_charging(mob, alpha: float):
            exp_alpha = exponential_charge(alpha)
            
            for wire in upper_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            
            for wire in lower_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
            
            for face in top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_red, exp_alpha))
            
            for face in bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_blue, exp_alpha))
            
            top_wire.set_color(interpolate_color(metallic_silver, vibrant_red, exp_alpha))
            bottom_wire.set_color(interpolate_color(metallic_silver, vibrant_blue, exp_alpha))
            
            cap_line_left.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            cap_line_right.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
        
        charging_animation = UpdateFromAlphaFunc(upper_wires, update_charging)
        self.play(
            charging_animation,
            self.time_value.animate.set_value(3.0),
            rate_func=linear,
            run_time=3.0
        )  # ⏱️ t = 0:26.50
        
        # Transform play to pause
        pause_symbol_2 = VGroup(
            Circle(radius=0.25, color=BLUE, fill_opacity=0.8),
            VGroup(
                Line(start=UP*0.12 + LEFT*0.06, end=DOWN*0.12 + LEFT*0.06, stroke_width=4, color=WHITE),
                Line(start=UP*0.12 + RIGHT*0.06, end=DOWN*0.12 + RIGHT*0.06, stroke_width=4, color=WHITE)
            )
        )
        pause_symbol_2.move_to(play_symbol.get_center())
        pause_symbol_2.fix_in_frame()
        
        self.play(ReplacementTransform(play_symbol, pause_symbol_2), run_time=0.5)  # ⏱️ t = 0:29.50
        self.wait(1)  # ⏱️ t = 0:30.00
        
        # Replace battery with lightbulb
        lightbulb_circle = Circle(radius=0.3 * battery_scale, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        lightbulb_cross_1 = Line(
            start=np.array([-0.21 * battery_scale, -0.21 * battery_scale, 0]),
            end=np.array([0.21 * battery_scale, 0.21 * battery_scale, 0]),
            stroke_width=3,
            color=WHITE
        )
        lightbulb_cross_2 = Line(
            start=np.array([-0.21 * battery_scale, 0.21 * battery_scale, 0]),
            end=np.array([0.21 * battery_scale, -0.21 * battery_scale, 0]),
            stroke_width=3,
            color=WHITE
        )
        
        lightbulb = VGroup(lightbulb_circle, lightbulb_cross_1, lightbulb_cross_2)
        lightbulb.move_to(battery.get_center())
        lightbulb.fix_in_frame()
        
        self.play(
            FadeOut(battery),
            FadeOut(plus_label),
            FadeOut(minus_label),
            run_time=0.5
        )  # ⏱️ t = 0:31.00
        capcitor_reminder_text = TexText(r"$^*$capacitor is being \\ discharged", font_size=32)
        self.play(DrawBorderThenFill(lightbulb),FadeInByLetter(capcitor_reminder_text), run_time=1)  # ⏱️ t = 0:31.50
        self.play(FadeOutByLetter(capcitor_reminder_text),run_time=0.5)  # ⏱️ t = 0:32.50
        
        # Transform pause to play for discharging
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
        play_symbol_2.fix_in_frame()
        
        self.play(ReplacementTransform(pause_symbol_2, play_symbol_2), run_time=0.5)  # ⏱️ t = 0:33.00
        
        # Discharging animation
        def exponential_decay(t: float) -> float:
            k = 4.0
            return np.exp(-k * t)
        
        # Create glow effect for lightbulb
        glow_layers = VGroup()
        num_glow_layers = 8
        max_glow_radius = 1.0 * battery_scale
        
        for i in range(num_glow_layers):
            t = i / num_glow_layers
            radius = t * max_glow_radius
            base_opacity = np.exp(-t * 2.5)
            
            glow_layer = Circle(
                radius=radius,
                stroke_color=YELLOW,
                stroke_width=0,
                fill_color=YELLOW,
                fill_opacity=base_opacity
            )
            glow_layer.move_to(lightbulb.get_center())
            glow_layer.fix_in_frame()
            glow_layers.add(glow_layer)
        
        center_glow = Circle(
            radius=0.15 * battery_scale,
            fill_color=YELLOW,
            fill_opacity=1.0,
            stroke_width=0
        )
        center_glow.move_to(lightbulb.get_center())
        center_glow.fix_in_frame()
        glow_layers.add(center_glow)
        
        def update_discharging(mob, alpha: float):
            if alpha >= 1.0:
                decay_alpha = 0.0
            else:
                decay_alpha = exponential_decay(alpha)
            
            for wire in upper_wires:
                wire.set_color(interpolate_color(vibrant_red, WHITE, 1 - decay_alpha))
            
            for wire in lower_wires:
                wire.set_color(interpolate_color(vibrant_blue, WHITE, 1 - decay_alpha))
            
            for face in top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(vibrant_red, metallic_silver, 1 - decay_alpha))
            
            for face in bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(vibrant_blue, metallic_silver, 1 - decay_alpha))
            
            top_wire.set_color(interpolate_color(vibrant_red, metallic_silver, 1 - decay_alpha))
            bottom_wire.set_color(interpolate_color(vibrant_blue, metallic_silver, 1 - decay_alpha))
            
            cap_line_left.set_color(interpolate_color(vibrant_red, WHITE, 1 - decay_alpha))
            cap_line_right.set_color(interpolate_color(vibrant_blue, WHITE, 1 - decay_alpha))
            
            glow_intensity = decay_alpha
            
            for i, layer in enumerate(glow_layers):
                if i < num_glow_layers:
                    t = i / num_glow_layers
                    base_opacity = np.exp(-t * 2.5)
                    layer.set_fill(opacity=base_opacity * glow_intensity)
                else:
                    layer.set_fill(opacity=1.0 * glow_intensity)
            
            if glow_intensity > 0.15:
                yellow_tint = interpolate_color(WHITE, YELLOW, min(glow_intensity * 1.2, 1.0))
                lightbulb_circle.set_stroke(color=yellow_tint)
                lightbulb_cross_1.set_stroke(color=yellow_tint)
                lightbulb_cross_2.set_stroke(color=yellow_tint)
            else:
                lightbulb_circle.set_stroke(color=WHITE)
                lightbulb_cross_1.set_stroke(color=WHITE)
                lightbulb_cross_2.set_stroke(color=WHITE)
        
        self.add(glow_layers)
        
        discharging_animation = UpdateFromAlphaFunc(upper_wires, update_discharging)
        self.play(
            discharging_animation,
            self.time_value.animate.set_value(5.5),
            rate_func=linear,
            run_time=3
        )  # ⏱️ t = 0:33.50
        
        # Transform play to pause
        pause_symbol_3 = VGroup(
            Circle(radius=0.25, color=BLUE, fill_opacity=0.8),
            VGroup(
                Line(start=UP*0.12 + LEFT*0.06, end=DOWN*0.12 + LEFT*0.06, stroke_width=4, color=WHITE),
                Line(start=UP*0.12 + RIGHT*0.06, end=DOWN*0.12 + RIGHT*0.06, stroke_width=4, color=WHITE)
            )
        )
        pause_symbol_3.move_to(play_symbol_2.get_center())
        pause_symbol_3.fix_in_frame()
        
        self.play(ReplacementTransform(play_symbol_2, pause_symbol_3), run_time=0.5)  # ⏱️ t = 0:36.50
        self.play(FadeOut(glow_layers), run_time=0.5)  # ⏱️ t = 0:37.00
        
        self.wait(2)  # ⏱️ t = 0:37.50
        
        # Reset timer and put battery back
        self.play(
            self.time_value.animate.set_value(0.0),
            run_time=0.5
        )  # ⏱️ t = 0:39.50
        
        # Reset capacitor colors
        def reset_colors(mob, alpha: float):
            for wire in upper_wires:
                wire.set_color(interpolate_color(vibrant_red, WHITE, alpha))
            for wire in lower_wires:
                wire.set_color(interpolate_color(vibrant_blue, WHITE, alpha))
            for face in top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(vibrant_red, metallic_silver, alpha))
            for face in bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(vibrant_blue, metallic_silver, alpha))
            top_wire.set_color(interpolate_color(vibrant_red, metallic_silver, alpha))
            bottom_wire.set_color(interpolate_color(vibrant_blue, metallic_silver, alpha))
            cap_line_left.set_color(interpolate_color(vibrant_red, WHITE, alpha))
            cap_line_right.set_color(interpolate_color(vibrant_blue, WHITE, alpha))
        
            # UpdateFromAlphaFunc(Group(), reset_colors),
        self.play(
            FadeOut(lightbulb),
            run_time=0.5
        )  # ⏱️ t = 0:40.00
        
        # Put battery back
        self.play(
            DrawBorderThenFill(battery),
            DrawBorderThenFill(plus_label),
            DrawBorderThenFill(minus_label),
            run_time=1.0
        )  # ⏱️ t = 0:40.50
        
        # Initialize charge and voltage trackers
        self.charge_value = ValueTracker(0.0)
        self.voltage_value = ValueTracker(3.00)
        self.voltage_c_value = ValueTracker(0.0)
        
        # Helper function to format charge
        def format_charge(value):
            coeff_in_micro = value * 1e6
            coeff_rounded = round(coeff_in_micro, 2)
            if abs(coeff_rounded - 3.0) < 0.01:
                return "3.00"
            elif abs(coeff_rounded - 6.0) < 0.01:
                return "6.00"
            elif abs(coeff_rounded - 9.0) < 0.01:
                return "9.00"
            else:
                return f"{coeff_rounded:.2f}"
        
        # Create voltage label between plates (V = 0 initially)
        plate_separation = 1.2
        # Store position as instance variable so it can be updated
        self.v_label_position = np.array([4, 0, 0])  # Between plates
        
        v_label_initial = Tex("V = 0.00 \\text{ V}", font_size=32, color=TEAL).set_color(TEAL)
        v_label_initial.fix_in_frame()
        v_label_initial.move_to(self.v_label_position)
        
        self.v_label_capacitor = always_redraw(lambda: Tex(
            f"V = {self.voltage_c_value.get_value():.2f} \\text{{ V}}",
            font_size=32
        ).set_color(TEAL).move_to(self.v_label_position))
        # self.v_label_capacitor.fix_in_frame()
        
        # Create battery voltage label (V = 3 V)
        def get_battery_pos():
            return battery.get_center()
        
        voltage_label_initial = Tex("V = 3.00 \\text{ V}", font_size=28, color=TEAL).set_color(TEAL)
        voltage_label_initial.fix_in_frame()
        voltage_label_initial.move_to(get_battery_pos() + np.array([1.7, 0, 0]))
        
        self.voltage_label_battery = always_redraw(lambda: Tex(
            f"V = {self.voltage_value.get_value():.2f} \\text{{ V}}",
            font_size=28
        ).set_color(TEAL).move_to(get_battery_pos() + np.array([1.7, 0, 0])))
        self.voltage_label_battery.fix_in_frame()
        
        # Create charge labels (+Q and -Q)
        top_plate_pos = top_plate.get_center()
        bottom_plate_pos = bottom_plate.get_center()
        
        q_plus_label_initial = Tex(
            f"+Q = {format_charge(0.0)} \\times 10^{{-6}} \\text{{ C}}",
            font_size=28
        ).set_color(vibrant_red).move_to(top_plate_pos + np.array([1.5, 0.5, 0]))
        q_plus_label_initial.fix_in_frame()
        
        q_minus_label_initial = Tex(
            f"-Q = -{format_charge(0.0)} \\times 10^{{-6}} \\text{{ C}}",
            font_size=28
        ).set_color(vibrant_blue).move_to(bottom_plate_pos + np.array([1.5, -0.5, 0]))
        q_minus_label_initial.fix_in_frame()
        
        self.q_plus_label = always_redraw(lambda: Tex(
            f"+Q = {format_charge(self.charge_value.get_value())} \\times 10^{{-6}} \\text{{ C}}",
            font_size=28
        ).set_color(vibrant_red).move_to(top_plate_pos + np.array([1.5, 0.5, 0])))
        self.q_plus_label.fix_in_frame()
        
        self.q_minus_label = always_redraw(lambda: Tex(
            f"-Q = {format_charge(-self.charge_value.get_value())} \\times 10^{{-6}} \\text{{ C}}",
            font_size=28
        ).set_color(vibrant_blue).move_to(bottom_plate_pos + np.array([1.5, -0.5, 0])))
        self.q_minus_label.fix_in_frame()
        
        # Fade in all labels
        self.play(
            FadeInByLetter(v_label_initial),
            FadeInByLetter(voltage_label_initial),
            FadeInByLetter(q_plus_label_initial),
            FadeInByLetter(q_minus_label_initial),
            run_time=1.0
        )  # ⏱️ t = 0:41.50
        
        # Replace with updating versions
        self.add(self.v_label_capacitor, self.voltage_label_battery, self.q_plus_label, self.q_minus_label)
        self.remove(v_label_initial, voltage_label_initial, q_plus_label_initial, q_minus_label_initial)
        
        self.wait(0.5)  # ⏱️ t = 0:42.50
        
        # Transform pause to play
        play_symbol_4 = VGroup(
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
        play_symbol_4.move_to(pause_symbol_3.get_center())
        play_symbol_4.fix_in_frame()
        
        self.play(ReplacementTransform(pause_symbol_3, play_symbol_4), run_time=0.5)  # ⏱️ t = 0:43.00
        
        # Charging animation with voltage and charge increasing
        max_charge = 3e-6  # 3 × 10^-6 C
        max_voltage = 3.00  # 3.00 V
        
        def update_charging_with_values(mob, alpha: float):
            # Ensure we reach exactly 1.0 at the end
            if alpha >= 1.0:
                exp_alpha = 1.0
            else:
                exp_alpha = exponential_charge(alpha)
            
            # Update charge and voltage
            self.charge_value.set_value(max_charge * exp_alpha)
            self.voltage_c_value.set_value(max_voltage * exp_alpha)
            
            # Update colors
            for wire in upper_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            for wire in lower_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
            for face in top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_red, exp_alpha))
            for face in bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_blue, exp_alpha))
            top_wire.set_color(interpolate_color(metallic_silver, vibrant_red, exp_alpha))
            bottom_wire.set_color(interpolate_color(metallic_silver, vibrant_blue, exp_alpha))
            cap_line_left.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            cap_line_right.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
        
        charging_animation_2 = UpdateFromAlphaFunc(Group(), update_charging_with_values)
        self.play(
            charging_animation_2,
            self.time_value.animate.set_value(3.0),
            rate_func=linear,
            run_time=3.0
        )  # ⏱️ t = 0:43.50
        
        # Ensure exact final values
        self.charge_value.set_value(max_charge)
        self.voltage_c_value.set_value(max_voltage)
        
        # Transform play to pause
        pause_symbol_5 = VGroup(
            Circle(radius=0.25, color=BLUE, fill_opacity=0.8),
            VGroup(
                Line(start=UP*0.12 + LEFT*0.06, end=DOWN*0.12 + LEFT*0.06, stroke_width=4, color=WHITE),
                Line(start=UP*0.12 + RIGHT*0.06, end=DOWN*0.12 + RIGHT*0.06, stroke_width=4, color=WHITE)
            )
        )
        pause_symbol_5.move_to(play_symbol_4.get_center())
        pause_symbol_5.fix_in_frame()
        
        self.play(ReplacementTransform(play_symbol_4, pause_symbol_5), run_time=0.5)  # ⏱️ t = 0:46.50
        self.wait(7.0)  # ⏱️ t = 0:47.00
        
        # Store battery position before fading out
        battery_center_pos_2 = battery.get_center()
        
        # Replace battery with lightbulb
        voltage_label_battery_final = self.voltage_label_battery.copy()
        self.add(voltage_label_battery_final)
        self.remove(self.voltage_label_battery)

        self.play(
            FadeOut(battery),
            FadeOut(plus_label),
            FadeOut(minus_label),
            FadeOutByLetter(voltage_label_battery_final),
            run_time=1.0
        )  # ⏱️ t = 0:54.00
        
        # Create lightbulb (recreate components)
        lightbulb_circle_2 = Circle(radius=0.3 * battery_scale, stroke_color=WHITE, stroke_width=3, fill_opacity=0)
        lightbulb_cross_1_2 = Line(
            start=np.array([-0.21 * battery_scale, -0.21 * battery_scale, 0]),
            end=np.array([0.21 * battery_scale, 0.21 * battery_scale, 0]),
            stroke_width=3,
            color=WHITE
        )
        lightbulb_cross_2_2 = Line(
            start=np.array([-0.21 * battery_scale, 0.21 * battery_scale, 0]),
            end=np.array([0.21 * battery_scale, -0.21 * battery_scale, 0]),
            stroke_width=3,
            color=WHITE
        )
        
        lightbulb_2 = VGroup(lightbulb_circle_2, lightbulb_cross_1_2, lightbulb_cross_2_2)
        lightbulb_2.move_to(battery_center_pos_2)
        lightbulb_2.fix_in_frame()
        
        self.play(DrawBorderThenFill(lightbulb_2), run_time=1.0)  # ⏱️ t = 0:55.00
        self.wait(3)  # ⏱️ t = 0:56.00
        
        # Create large white glowdot for the charge
        very_light_blue = "#E6F3FF"  # Very light blue for tail
        
        charge_group = GlowDot(
            center=ORIGIN,
            radius=0.3,  # Large radius for visibility
            color=WHITE,
            glow_factor=3.0  # Strong glow effect
        )
        charge_group.fix_in_frame()
        
        # Start from bottom plate of circuit capacitor symbol
        circuit_cap_bottom_pos = np.array([-1.5, -0.15, 0])  # Bottom plate of circuit capacitor
        charge_group.move_to(circuit_cap_bottom_pos)
        
        dq_label = TexText(r"$dQ$", font_size=24, color=vibrant_red)
        dq_label.fix_in_frame()
        dq_label.next_to(charge_group, RIGHT, buff=0.1)
        
        self.play(
            FadeIn(charge_group),
            FadeIn(dq_label),
            run_time=1
        )  # ⏱️ t = 0:59.00
        

        
        # Create smooth fading tail using TracingTail (similar to FlashAround effect)
        tail = TracingTail(
            charge_group,
            time_traced=0.8,  # How long the tail is
            stroke_width=(0, 4),  # Width fades from 0 to 4
            stroke_opacity=(0, 0.7),  # Opacity fades from 0 to 0.7
            stroke_color=very_light_blue
        )
        tail.fix_in_frame()
        self.add(tail)
        
        # Move charge around circuit with smooth fading tail (slower animation)
        # Define path along the actual circuit wires (not 3D capacitor)
        # Path: bottom plate of circuit cap -> down wire -> bottom horizontal -> left side -> top horizontal -> up wire -> top plate
        path_points = [
            np.array([-1.5, -0.15, 0]),  # Start at bottom plate of circuit capacitor
            np.array([-1.5, -0.2, 0]),  # Just below capacitor
            np.array([-1.5, -2.5, 0]),  # Bottom vertical wire end
            np.array([-5, -2.5, 0]),  # Bottom horizontal wire (left side)
            np.array([-5, 2.5, 0]),  # Top horizontal wire (left side)
            np.array([-1.5, 2.5, 0]),  # Top horizontal wire (right side)
            np.array([-1.5, 0.2, 0]),  # Top vertical wire start
            np.array([-1.5, 0.15, 0]),  # End at top plate of circuit capacitor
        ]
        
        def update_charge_position(mob, alpha):
            # Calculate position along path
            total_length = sum(np.linalg.norm(path_points[i+1] - path_points[i]) for i in range(len(path_points)-1))
            current_length = alpha * total_length
            
            # Find which segment we're on and position charge
            accumulated = 0
            charge_pos = path_points[0].copy()
            
            for i in range(len(path_points) - 1):
                segment_length = np.linalg.norm(path_points[i+1] - path_points[i])
                if accumulated + segment_length >= current_length:
                    local_alpha_seg = (current_length - accumulated) / segment_length
                    charge_pos = interpolate(path_points[i], path_points[i+1], local_alpha_seg)
                    break
                accumulated += segment_length
            
            charge_group.move_to(charge_pos)
            dq_label.next_to(charge_group, RIGHT, buff=0.2)
        
        dummy_mob = Dot().set_opacity(0)
        self.add(dummy_mob)
        self.wait(1)  # ⏱️ t = 1:00.00
        self.play(
            UpdateFromAlphaFunc(dummy_mob, update_charge_position),
            run_time=3.0  # Slower animation
        )  # ⏱️ t = 1:01.00
        self.remove(dummy_mob)
        self.wait(1.5)  # ⏱️ t = 1:04.00

        # FlashAround the V between plates
        self.play(
            FlashAround(self.v_label_capacitor, color=YELLOW, stroke_width=5, run_time=1.0)
        )  # ⏱️ t = 1:05.50
        self.wait(2.5)  # ⏱️ t = 1:06.50
        
        # Store heading position before transforming
        heading_pos = heading2.get_center()
        
        # Move charge to above energy heading
        # Use an updater to keep dq_label to the right of charge_group during animation
        def update_dq_label(mob):
            mob.next_to(charge_group, RIGHT, buff=0.2)
        
        dq_label.add_updater(update_dq_label)
        
        charge_target_pos = heading_pos + np.array([0, 0.8, 0])
        self.play(
            charge_group.animate.move_to(charge_target_pos),
            FadeOut(tail),
            run_time=1.0
        )  # ⏱️ t = 1:09.00
        
        # Remove updater after animation
        dq_label.remove_updater(update_dq_label)
        
        # Transform heading to "Work done dU = V dQ"
        heading3 = TexText(r"Work done $dU = V \, dQ$", font_size=42, color=WHITE)
        heading3.fix_in_frame()
        heading3.move_to(heading_pos)
        heading3.set_color_by_tex("dU", purple_color)
        heading3.set_color_by_tex("V", teal_color)
        heading3.set_color_by_tex("dQ", vibrant_red)
        
        self.play(ReplacementTransform(heading2, heading3), run_time=1.5)  # ⏱️ t = 1:10.00
        self.wait(2.5)  # ⏱️ t = 1:11.50
        
        # Write "No matter the capacitor design" below
        design_text = TexText(r"No matter the capacitor design", font_size=32, color=WHITE)
        design_text.fix_in_frame()
        design_text.next_to(heading3, DOWN, buff=0.4)
        
        self.play(FadeInByLetter(design_text), run_time=1.0)  # ⏱️ t = 1:14.00
        
        self.wait(4)  # ⏱️ t = 1:15.00
        
        # Write "Total energy" above the dU = V dQ equation
        total_energy_text = TexText(r"Total energy", font_size=36, color=WHITE)
        total_energy_text.fix_in_frame()
        total_energy_text.next_to(heading3, UP, buff=0.3)
        self.play(FadeOut(charge_group),FadeOut(dq_label))  # ⏱️ t = 1:19.00
        self.wait(4)  # ⏱️ t = 1:20.00
        
        # Transform dU = V dQ to \int dU = \int V dQ
        heading4 = Tex(r"\int dU = \int V \, dQ", font_size=32, color=WHITE)
        heading4.fix_in_frame()
        heading4.move_to(heading3.get_center())
        heading4.set_color_by_tex("dU", purple_color)
        heading4.set_color_by_tex("V", teal_color)
        heading4.set_color_by_tex("dQ", vibrant_red)
        
        self.play(ReplacementTransform(heading3, heading4),FadeInByLetter(total_energy_text), run_time=1)  # ⏱️ t = 1:24.00
        self.wait(3.0)  # ⏱️ t = 1:25.00
        
        # Transform to U = \int V dQ
        heading5 = Tex(r"U = \int V \, dQ", font_size=32, color=WHITE)
        heading5.fix_in_frame()
        heading5.move_to(heading4.get_center())
        heading5.set_color_by_tex("U", purple_color)
        heading5.set_color_by_tex("V", teal_color)
        heading5.set_color_by_tex("dQ", vibrant_red)
        
        self.play(ReplacementTransform(heading4, heading5), run_time=1.5)  # ⏱️ t = 1:28.00
        self.wait(6.0)  # ⏱️ t = 1:29.50
        self.play(FlashAround(heading5[2:6]),run_time=0.75)  # ⏱️ t = 1:35.50
        self.wait(1.75)  # ⏱️ t = 1:36.25
        self.play(FlashAround(heading5[3]),run_time=0.5)  # ⏱️ t = 1:38.00
        self.wait(1)  # ⏱️ t = 1:38.50
        self.play(FlashAround(heading5[4:6]),run_time=0.5)  # ⏱️ t = 1:39.50
        self.wait(2)  # ⏱️ t = 1:40.00
        # Write C = Q/V to the right
        c_eq_qv = Tex(r"C = \frac{Q}{V}", font_size=32, color=WHITE)
        c_eq_qv.fix_in_frame()
        c_eq_qv.next_to(heading5, RIGHT, buff=1.0)
        c_eq_qv.set_color_by_tex("C", BLUE_B)
        c_eq_qv[2].set_color(vibrant_red)
        c_eq_qv.set_color_by_tex("V", teal_color)
        
        self.play(FadeInByLetter(c_eq_qv), run_time=1.0)  # ⏱️ t = 1:42.00
        self.wait(3.5)  # ⏱️ t = 1:43.00
        
        # Transform to V = Q/C
        v_eq_qc = Tex(r"V = \frac{Q}{C}", font_size=32, color=WHITE)
        v_eq_qc.fix_in_frame()
        v_eq_qc.move_to(c_eq_qv.get_center())
        v_eq_qc.set_color_by_tex("V", teal_color)
        v_eq_qc[2].set_color(vibrant_red)
        v_eq_qc.set_color_by_tex("C", BLUE_B)
        
        self.play(ReplacementTransform(c_eq_qv, v_eq_qc), run_time=1.5)  # ⏱️ t = 1:46.50
        self.wait(2)  # ⏱️ t = 1:48.00
        self.play(FlashAround(v_eq_qc[0]),FlashAround(heading5[3]),run_time=0.5)  # ⏱️ t = 1:50.00

        
        # Transform integral to U = \int Q/C dQ
        heading6 = Tex(r"U = \int \frac{Q}{C} \, dQ", font_size=32, color=WHITE)
        heading6.fix_in_frame()
        heading6.move_to(heading5.get_center())
        heading6.set_color_by_tex("U", purple_color)
        heading6[3].set_color(vibrant_red)
        heading6.set_color_by_tex("C", BLUE_B)
        heading6.set_color_by_tex("dQ", vibrant_red)
        
        self.play(ReplacementTransform(heading5, heading6), run_time=1.5)  # ⏱️ t = 1:50.50
        self.wait(0.5)  # ⏱️ t = 1:52.00
        
        # FadeOutByLetter the C = Q/V equation
        self.play(FadeOutByLetter(v_eq_qc), run_time=1.0)  # ⏱️ t = 1:52.50
        self.wait(6.5)  # ⏱️ t = 1:53.50
        
        # Transform to U = \int_0^{Q_{final}} Q/C dQ
        heading7 = Tex(r"U = \int_0^{Q_{\mathrm{final}}} \frac{Q}{C} \, dQ", font_size=32, color=WHITE)
        heading7.fix_in_frame()
        heading7.move_to(heading6.get_center())
        heading7.set_color_by_tex("U", purple_color)
        heading7[3:9].set_color(vibrant_red)
        heading7[10].set_color(vibrant_red)
        heading7[12].set_color(BLUE_B)
        heading7[13:15].set_color(vibrant_red)
        heading7.set_color_by_tex("dQ", vibrant_red)
        
        self.play(ReplacementTransform(heading6, heading7), run_time=1.5)  # ⏱️ t = 2:00.00
        self.wait(2.5)  # ⏱️ t = 2:01.50
        self.play(FlashAround(heading7[4:10]),run_time=0.5)  # ⏱️ t = 2:04.00
        self.wait(3)  # ⏱️ t = 2:04.50
        
        # Transform to U = \frac{1}{C} [Q^2/2]_0^{Q_{final}}
        heading8 = Tex(r"U = \frac{1}{C} \left[\frac{Q^2}{2}\right]_0^{Q_{\mathrm{final}}}", font_size=32, color=WHITE)
        heading8.fix_in_frame()
        heading8.move_to(heading7.get_center())
        heading8.set_color_by_tex("U", purple_color)
        heading8[4].set_color(BLUE_B)
        heading8[6].set_color(vibrant_red)
        heading8[11:17].set_color(vibrant_red)
        
        self.play(ReplacementTransform(heading7, heading8), run_time=1.5)  # ⏱️ t = 2:07.50
        self.wait(5.0)  # ⏱️ t = 2:09.00
        
        # Transform to U = \frac{1}{2} \frac{Q_{final}^2}{C}
        heading9 = Tex(r"U = \frac{1}{2} \frac{Q_{\mathrm{final}}^2}{C}", font_size=32, color=WHITE)
        heading9.fix_in_frame()
        heading9.move_to(heading8.get_center())
        heading9.set_color_by_tex("U", purple_color)
        heading9[5].set_color(vibrant_red)
        heading9[7:11].set_color(vibrant_red)
        heading9[12].set_color(BLUE_B)
        
        self.play(ReplacementTransform(heading8, heading9), run_time=1.5)  # ⏱️ t = 2:14.00
        self.wait(3.5)  # ⏱️ t = 2:15.50
        
        # Transform to U = \frac{Q^2}{2C}
        heading10 = Tex(r"U = \frac{Q^2}{2C}", font_size=32, color=WHITE)
        heading10.fix_in_frame()
        heading10.move_to(heading9.get_center())
        heading10.set_color_by_tex("U", purple_color)
        heading10[2].set_color(vibrant_red)
        heading10.set_color_by_tex("C", BLUE_B)
        
        self.play(ReplacementTransform(heading9, heading10), run_time=1.5)  # ⏱️ t = 2:19.00
        self.wait(3.5)  # ⏱️ t = 2:20.50
        self.play(FlashAround(heading10))  # ⏱️ t = 2:24.00
        
        # FadeOutByLetter "Total energy" text and the glowdot
            # FadeOut(charge_group),
            # FadeOut(dq_label),
        self.wait(2)  # ⏱️ t = 2:25.00
        self.play(
            FadeOutByLetter(total_energy_text),
            run_time=1.0
        )  # ⏱️ t = 2:27.00
        self.wait(0.5)  # ⏱️ t = 2:28.00
        
        # Move equation below the charged capacitor
        capacitor_3d_center = capacitor_3d.get_center()
        equation_below_cap_pos = np.array([capacitor_3d_center[0], capacitor_3d_center[1] - 2.5, 0])
        
        self.play(
            heading10.animate.shift(3*UP),
            run_time=1.0
        )  # ⏱️ t = 2:28.50
        self.wait(0.5)  # ⏱️ t = 2:29.50
        
        # Write Q = CV to the left and below the U equation
        q_eq_cv = Tex(r"Q = CV", font_size=32, color=WHITE)
        q_eq_cv.fix_in_frame()
        q_eq_cv.next_to(heading10, LEFT, buff=1.0)
        q_eq_cv.shift(1 * DOWN)
        q_eq_cv.set_color_by_tex("Q", vibrant_red)
        q_eq_cv.set_color_by_tex("C", BLUE_B)
        q_eq_cv.set_color_by_tex("V", teal_color)
        
        self.play(FadeInByLetter(q_eq_cv), run_time=1.0)  # ⏱️ t = 2:30.00
        self.wait(0.5)  # ⏱️ t = 2:31.00
        
        # Write U = \frac{C^2V^2}{2C} below the first U equation (while fading out Q = CV)
        heading11 = Tex(r"U = \frac{C^2V^2}{2C}", font_size=32, color=WHITE)
        heading11.fix_in_frame()
        heading11.next_to(heading10, DOWN, buff=0.3)
        heading11.set_color_by_tex("U", purple_color)
        heading11[2].set_color(BLUE_B)
        heading11[4].set_color(TEAL)
        heading11[8].set_color(BLUE_B)
        
        self.play(
            FadeInByLetter(heading11),
            FadeOutByLetter(q_eq_cv),
            run_time=1.5
        )  # ⏱️ t = 2:31.50
        self.wait(0.5)  # ⏱️ t = 2:33.00
        
        # Transform to U = \frac{1}{2} CV^2
        heading12 = Tex(r"U = \frac{1}{2} CV^2", font_size=32, color=WHITE)
        heading12.fix_in_frame()
        heading12.move_to(heading11.get_center())
        heading12.set_color_by_tex("U", purple_color)
        heading12[5].set_color(BLUE_B)
        heading12[6].set_color(TEAL)
        
        self.play(ReplacementTransform(heading11, heading12), run_time=1.5)  # ⏱️ t = 2:33.50
        self.wait(2)  # ⏱️ t = 2:35.00
        self.play(FlashAround(heading12))  # ⏱️ t = 2:37.00
        
        # Write C = Q/V below and left of the second U equation
        c_eq_qv_2 = Tex(r"C = \frac{Q}{V}", font_size=32, color=WHITE)
        c_eq_qv_2.fix_in_frame()
        c_eq_qv_2.next_to(heading12, LEFT, buff=1.0)
        c_eq_qv_2.shift(1 * DOWN)
        c_eq_qv_2[0].set_color(BLUE_B)
        c_eq_qv_2[2].set_color(vibrant_red)
        c_eq_qv_2[4].set_color(TEAL)
        self.wait(1.5)  # ⏱️ t = 2:38.00
        self.play(FadeInByLetter(c_eq_qv_2), run_time=1.0)  # ⏱️ t = 2:39.50
        self.wait(0.5)  # ⏱️ t = 2:40.50
        
        # Write U = \frac{1}{2} \frac{Q}{V} V^2 below the second U equation (simultaneously fade out C = Q/V)
        heading13 = Tex(r"U = \frac{1}{2} \frac{Q}{V} V^2", font_size=32, color=WHITE)
        heading13.fix_in_frame()
        heading13.next_to(heading12, DOWN, buff=0.3)
        heading13.set_color_by_tex("U", purple_color)
        heading13[5].set_color(vibrant_red)
        heading13[7].set_color(TEAL)
        heading13[8].set_color(TEAL)
        
        self.play(
            FadeInByLetter(heading13),
            FadeOutByLetter(c_eq_qv_2),
            run_time=1
        )  # ⏱️ t = 2:41.00
        self.wait(0.5)  # ⏱️ t = 2:42.00
        
        # Transform to U = \frac{1}{2} QV
        heading14 = Tex(r"U = \frac{1}{2} QV", font_size=32, color=WHITE)
        heading14.fix_in_frame()
        heading14.move_to(heading13.get_center())
        heading14.set_color_by_tex("U", purple_color)
        heading14[5].set_color(vibrant_red)
        heading14[6].set_color(TEAL)
        
        self.play(ReplacementTransform(heading13, heading14), run_time=1)  # ⏱️ t = 2:42.50
        self.play(FlashAround(heading14))  # ⏱️ t = 2:43.50
        self.wait(0.5)  # ⏱️ t = 2:44.50
        
        # FlashAround all three U equations
        all_u_equations = VGroup(heading10, heading12, heading14)
        self.play(
            FlashAround(heading10, color=YELLOW, stroke_width=5, run_time=1.0),
            FlashAround(heading12, color=YELLOW, stroke_width=5, run_time=1.0),
            FlashAround(heading14, color=YELLOW, stroke_width=5, run_time=1.0),
        )  # ⏱️ t = 2:45.00
        
        self.wait(7)  # ⏱️ t = 2:46.00
        
        # Fade out circuit diagram (wires, battery/lightbulb, circuit capacitor) but keep 3D plates and timer
        circuit_elements_to_fade = VGroup(
            circuit_wires,
            circuit_capacitor
        )
        # Check if lightbulb_2 exists and add it
        if 'lightbulb_2' in locals():
            circuit_elements_to_fade.add(lightbulb_2)
        
        self.play(FadeOut(circuit_elements_to_fade), run_time=1.0)  # ⏱️ t = 2:53.00
        # self.wait(0.5)
        
        # Move 3D capacitor to center with V and Q labels
        capacitor_3d_center_new = ORIGIN
        
        # Move timer to top left
        timer_group = VGroup(pause_symbol_5, self.time_display, self.time_label)
        timer_target_pos = np.array([-4, 2.5, 0])

        
        # Move three energy equations up and to the left
        equations_left_pos = np.array([-5, 0, 0])
        equations_group = VGroup(heading10, heading12, heading14)
        equations_group.generate_target()
        equations_group.target.arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        equations_group.target.move_to(equations_left_pos)
        
        # Update v_label_position to new location (this will automatically update the label via always_redraw)
        start_v_label_position = self.v_label_position.copy()
        new_v_label_position = capacitor_3d_center_new + np.array([0, 0, 0])
        
        def update_v_label_position(mob, alpha):
            self.v_label_position = interpolate(start_v_label_position, new_v_label_position, alpha)
        
            # Animate the position variable instead of the mobject directly
            # timer_group.animate.move_to(timer_target_pos),
        self.play(
            capacitor_3d.animate.move_to(capacitor_3d_center_new),
            FadeOutByLetter(design_text),
            UpdateFromAlphaFunc(Group(), update_v_label_position),
            self.q_plus_label.animate.move_to(capacitor_3d_center_new + np.array([1.5, 0.5, 0])),
            self.q_minus_label.animate.move_to(capacitor_3d_center_new + np.array([1.5, -0.5, 0])),
            MoveToTarget(equations_group),
            run_time=1
        )  # ⏱️ t = 2:54.00
        
        # Ensure final position is set
        self.v_label_position = new_v_label_position
        # self.wait(0.5)
        
        # Write "U = ∫ V dQ" to the top right of the capacitor plates
        u_int_vdq = Tex(r"U = \int V \, dQ", font_size=36, color=WHITE)
        u_int_vdq.fix_in_frame()
        u_int_vdq.next_to(capacitor_3d, UP, buff=0.5)
        u_int_vdq.shift(4.5 * RIGHT)
        u_int_vdq.set_color_by_tex("U", purple_color)
        u_int_vdq.set_color_by_tex("V", teal_color)
        u_int_vdq.set_color_by_tex("dQ", vibrant_red)
        
        self.play(FadeInByLetter(u_int_vdq), run_time=1.0)  # ⏱️ t = 2:55.00
        self.wait(2)  # ⏱️ t = 2:56.00
        
        # Create V vs Q graph below the capacitor
        # Graph dimensions
        graph_width = 3.0
        graph_height = 2.5
        graph_origin = u_int_vdq.get_center() + np.array([0.5, -2.5, 0])
        
        # Create axes (extend y_range to accommodate larger voltages when C is small)
        vq_axes = Axes(
            x_range=[0, 3.5,3.5],
            y_range=[0, 3.5,3.5],  # Extended to show V up to 6.0 when C = 0.5e-6
            width=graph_width,
            height=graph_height,
            # axis_config={"stroke_color": WHITE, "stroke_width": 2},
            x_axis_config={"include_tip": True},
            y_axis_config={"include_tip": True},
        )
        vq_axes.fix_in_frame()
        vq_axes.move_to(graph_origin)
        
        # Add axis labels
        q_label = Tex("Q", font_size=28, color=WHITE)
        q_label.fix_in_frame()
        q_label.next_to(vq_axes.get_x_axis().get_end(), DOWN, buff=0.2)
        q_label.set_color(vibrant_red)
        
        v_label_axis = Tex("V", font_size=28, color=WHITE)
        v_label_axis.fix_in_frame()
        v_label_axis.next_to(vq_axes.get_y_axis().get_end(), LEFT, buff=0.2)
        v_label_axis.set_color(teal_color)
        
        self.play(
            DrawBorderThenFill(vq_axes),
            FadeIn(q_label),
            FadeIn(v_label_axis),
            run_time=1.0
        )  # ⏱️ t = 2:58.00
        self.wait(0.5)  # ⏱️ t = 2:59.00
        
        # Draw line V = Q/C (straight line from origin with gradient 1/C)
        # C = Q/V, so V = Q/C. For a capacitor, C is constant, so V = (1/C) * Q
        # Use max charge = 3e-6 C, max voltage = 3.0 V, so C = 1e-6 F
        # So gradient = 1/C = 1e6 V/C, but we'll scale for visualization
        max_q_graph = 3.0  # Scaled Q value for graph
        max_v_graph = 3.0  # Scaled V value for graph
        
        line_start = vq_axes.coords_to_point(0, 0)
        line_end = vq_axes.coords_to_point(max_q_graph, max_v_graph)
        
        vq_line = Line(
            start=line_start,
            end=line_end,
            color=YELLOW,
            stroke_width=3
        )
        vq_line.fix_in_frame()
        
        self.play(DrawBorderThenFill(vq_line), run_time=1.0)  # ⏱️ t = 2:59.50
        self.wait(0.5)  # ⏱️ t = 3:00.50
        
        # Fade in white glowdot at the furthest point (maximally charged state)
        max_charge_dot = GlowDot(
            center=line_end,
            radius=0.15,
            color=WHITE,
            glow_factor=2.5
        )
        max_charge_dot.fix_in_frame()
        
        self.play(FadeIn(max_charge_dot), run_time=0.8)  # ⏱️ t = 3:01.00
        self.wait(2.2)  # ⏱️ t = 3:01.80
        gradientlabel = TexText(r"Gradient: $\frac{1}{C}$",font_size=32).shift(4.5*RIGHT+0.5*UP)
        gradientlabel[11].set_color(BLUE_B)

        self.play(FadeInByLetter(gradientlabel))  # ⏱️ t = 3:04.00
        self.wait(3)  # ⏱️ t = 3:05.00
        self.play(FadeOutByLetter(gradientlabel))  # ⏱️ t = 3:08.00
        # Fade in the area under the graph (triangle)
        area_points = [
            vq_axes.coords_to_point(0, 0),  # Origin
            vq_axes.coords_to_point(max_q_graph, max_v_graph),  # Point on line
            vq_axes.coords_to_point(max_q_graph, 0),  # Point on Q axis
        ]
        
        area_under_graph = Polygon(
            *area_points,
            color=TEAL,
            fill_opacity=0.4,
            stroke_width=0
        )
        area_under_graph.set_color_by_gradient(BLUE,PURPLE)
        area_under_graph.fix_in_frame()
        
        # Label the area "U" - will be updated dynamically
        u_area_label_base_font = 48
        u_area_label = Tex("U", font_size=u_area_label_base_font, color=WHITE)
        u_area_label.fix_in_frame()
        u_area_label.set_color(WHITE)  # White color
        # Store initial state for scaling reference
        u_area_label_initial_height = u_area_label.get_height()
        u_area_label._current_scale = 1.0  # Track current scale to avoid compounding
        
        # Calculate triangle centroid (not bounding box center)
        # For triangle with vertices (0,0), (max_q, max_v), (max_q, 0)
        # Centroid = (x1+x2+x3)/3, (y1+y2+y3)/3
        triangle_centroid = vq_axes.coords_to_point(
            (0 + max_q_graph + max_q_graph) / 3,
            (0 + max_v_graph + 0) / 3
        )
        u_area_label.move_to(triangle_centroid)
        
        self.wait(0.5)  # ⏱️ t = 3:09.00
        self.play(FlashAround(u_int_vdq[3]),run_time=0.5)  # ⏱️ t = 3:09.50
        self.wait(0.5)  # ⏱️ t = 3:10.00
        self.play(FlashAround(u_int_vdq[4:6]),run_time=0.5)  # ⏱️ t = 3:10.50
        self.wait(0.5)  # ⏱️ t = 3:11.00
        self.play(
            FadeIn(area_under_graph),
            FadeIn(u_area_label),
            run_time=1.5
        )  # ⏱️ t = 3:11.50
        self.wait(2.0)  # ⏱️ t = 3:13.00
        
        # Show discharging: glowdot moves back to origin, area shrinks, U label disappears
        def update_discharging_graph(mob, alpha):
            # Exponential decay
            decay_alpha = exponential_decay(alpha)
            
            # Current Q and V values (scaled for graph)
            current_q_graph = max_q_graph * decay_alpha
            current_v_graph = max_v_graph * decay_alpha
            
            # Convert to actual charge and voltage values
            max_charge_actual = 3e-6  # 3 × 10^-6 C
            max_voltage_actual = 3.00  # 3.00 V
            current_charge_actual = max_charge_actual * decay_alpha
            current_voltage_actual = max_voltage_actual * decay_alpha
            
            # Update charge and voltage trackers (this will update the labels automatically)
            self.charge_value.set_value(current_charge_actual)
            self.voltage_c_value.set_value(current_voltage_actual)
            
            # Update glowdot position
            current_point = vq_axes.coords_to_point(current_q_graph, current_v_graph)
            max_charge_dot.move_to(current_point)
            
            # Update area under graph
            new_area_points = [
                vq_axes.coords_to_point(0, 0),
                vq_axes.coords_to_point(current_q_graph, current_v_graph),
                vq_axes.coords_to_point(current_q_graph, 0),
            ]
            area_under_graph.set_points_as_corners(new_area_points)
            
            # Update capacitor plate colors
            for face in top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_red, decay_alpha))
            for face in bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_blue, decay_alpha))
            top_wire.set_color(interpolate_color(metallic_silver, vibrant_red, decay_alpha))
            bottom_wire.set_color(interpolate_color(metallic_silver, vibrant_blue, decay_alpha))
            
            # Update U label position and scale
            # Calculate triangle centroid (not bounding box center)
            # For triangle with vertices (0,0), (current_q, current_v), (current_q, 0)
            # Centroid = (x1+x2+x3)/3, (y1+y2+y3)/3
            triangle_centroid = vq_axes.coords_to_point(
                (0 + current_q_graph + current_q_graph) / 3,
                (0 + current_v_graph + 0) / 3
            )
            area_width = abs(current_q_graph)
            area_height = abs(current_v_graph)
            area_size = 0.5 * area_width * area_height  # Triangle area
            max_area_size = 0.5 * max_q_graph * max_v_graph
            scale_factor = np.clip(area_size / max_area_size, 0.0, 1.0) if max_area_size > 0 else 0.0
            
            if scale_factor > 0.05:
                u_area_label.move_to(triangle_centroid)
                # Scale based on area size (scale from initial height, avoiding compounding)
                target_scale = scale_factor
                # Reset to initial scale first, then apply new scale
                if hasattr(u_area_label, '_current_scale'):
                    u_area_label.scale(1.0 / u_area_label._current_scale)
                u_area_label.scale(target_scale)
                u_area_label._current_scale = target_scale
                u_area_label.set_opacity(1.0)
            else:
                # Gradually shrink to zero
                if hasattr(u_area_label, '_current_scale'):
                    u_area_label.scale(1.0 / u_area_label._current_scale)
                u_area_label.scale(0.01)
                u_area_label._current_scale = 0.01
                u_area_label.set_opacity(0.0)
        
        dummy_discharge = Dot().set_opacity(0)
        self.add(dummy_discharge)
        self.play(
            UpdateFromAlphaFunc(dummy_discharge, update_discharging_graph),
            run_time=3
        )  # ⏱️ t = 3:15.00
        self.remove(dummy_discharge)
        self.wait(0.5)  # ⏱️ t = 3:18.00
        
        # Charge back up: reverse animation
        def update_charging_graph(mob, alpha):
            # Exponential charge
            charge_alpha = exponential_charge(alpha)
            
            # Current Q and V values (scaled for graph)
            current_q_graph = max_q_graph * charge_alpha
            current_v_graph = max_v_graph * charge_alpha
            
            # Convert to actual charge and voltage values
            max_charge_actual = 3e-6  # 3 × 10^-6 C
            max_voltage_actual = 3.00  # 3.00 V
            current_charge_actual = max_charge_actual * charge_alpha
            current_voltage_actual = max_voltage_actual * charge_alpha
            
            # Update charge and voltage trackers (this will update the labels automatically)
            self.charge_value.set_value(current_charge_actual)
            self.voltage_c_value.set_value(current_voltage_actual)
            
            # Update glowdot position
            current_point = vq_axes.coords_to_point(current_q_graph, current_v_graph)
            max_charge_dot.move_to(current_point)
            
            # Update area under graph
            new_area_points = [
                vq_axes.coords_to_point(0, 0),
                vq_axes.coords_to_point(current_q_graph, current_v_graph),
                vq_axes.coords_to_point(current_q_graph, 0),
            ]
            area_under_graph.set_points_as_corners(new_area_points)
            
            # Update capacitor plate colors
            for face in top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_red, charge_alpha))
            for face in bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_blue, charge_alpha))
            top_wire.set_color(interpolate_color(metallic_silver, vibrant_red, charge_alpha))
            bottom_wire.set_color(interpolate_color(metallic_silver, vibrant_blue, charge_alpha))
            
            # Update U label position and scale
            # Calculate triangle centroid (not bounding box center)
            # For triangle with vertices (0,0), (current_q, current_v), (current_q, 0)
            # Centroid = (x1+x2+x3)/3, (y1+y2+y3)/3
            triangle_centroid = vq_axes.coords_to_point(
                (0 + current_q_graph + current_q_graph) / 3,
                (0 + current_v_graph + 0) / 3
            )
            area_width = abs(current_q_graph)
            area_height = abs(current_v_graph)
            area_size = 0.5 * area_width * area_height  # Triangle area
            max_area_size = 0.5 * max_q_graph * max_v_graph
            scale_factor = np.clip(area_size / max_area_size, 0.0, 1.0) if max_area_size > 0 else 0.0
            
            if scale_factor > 0.05:
                u_area_label.move_to(triangle_centroid)
                # Scale based on area size (scale from initial height, avoiding compounding)
                target_scale = scale_factor
                # Reset to initial scale first, then apply new scale
                if hasattr(u_area_label, '_current_scale'):
                    u_area_label.scale(1.0 / u_area_label._current_scale)
                u_area_label.scale(target_scale)
                u_area_label._current_scale = target_scale
                u_area_label.set_opacity(1.0)
            else:
                # Gradually shrink to zero
                if hasattr(u_area_label, '_current_scale'):
                    u_area_label.scale(1.0 / u_area_label._current_scale)
                u_area_label.scale(0.01)
                u_area_label._current_scale = 0.01
                u_area_label.set_opacity(0.0)
        
        dummy_charge = Dot().set_opacity(0)
        self.add(dummy_charge)
        self.play(
            UpdateFromAlphaFunc(dummy_charge, update_charging_graph),
            run_time=3
        )  # ⏱️ t = 3:18.50
        self.remove(dummy_charge)
        self.wait(7)  # ⏱️ t = 3:21.50
        
        # Draw white triangle outline highlighting the area
        triangle_outline = Polygon(
            *area_points,
            color=WHITE,
            fill_opacity=0,
            stroke_width=4
        )
        triangle_outline.fix_in_frame()
        
        self.play(DrawBorderThenFill(triangle_outline), run_time=1.0)  # ⏱️ t = 3:28.50
        self.wait(0.5)  # ⏱️ t = 3:29.50
        
        # Write "V" on the lower edge and "Q" on the far (right) edge
        v_edge_label = Tex("Q", font_size=24, color=WHITE)
        v_edge_label.fix_in_frame()
        v_edge_label.move_to(vq_axes.coords_to_point(max_q_graph / 2, 0))
        v_edge_label.shift(0.3 * DOWN)
        v_edge_label.set_color(vibrant_red)
        
        q_edge_label = Tex("V", font_size=24, color=WHITE)
        q_edge_label.fix_in_frame()
        q_edge_label.move_to(vq_axes.coords_to_point(max_q_graph, max_v_graph / 2))
        q_edge_label.shift(0.3 * RIGHT)
        q_edge_label.set_color(TEAL)
        
        # Add measure lines from labels to triangle edges
        # Line from V label to lower edge of triangle (horizontal line along Q axis)
        v_measure_start = vq_axes.coords_to_point(0, 0)  # Start of lower edge
        v_measure_end = vq_axes.coords_to_point(max_q_graph, 0)  # End of lower edge
        v_measure_line = DashedLine(
            start=v_measure_start,
            end=v_measure_end,
            color=WHITE,
            stroke_width=1.5,
            dash_length=0.08
        ).shift(0.1*DOWN)
        v_measure_line.fix_in_frame()
        
        # Line from Q label to right edge of triangle (vertical line along V axis)
        q_measure_start = vq_axes.coords_to_point(max_q_graph, 0)  # Start of right edge
        q_measure_end = vq_axes.coords_to_point(max_q_graph, max_v_graph)  # End of right edge
        q_measure_line = DashedLine(
            start=q_measure_start,
            end=q_measure_end,
            color=WHITE,
            stroke_width=1.5,
            dash_length=0.08
        ).shift(0.1*RIGHT)
        q_measure_line.fix_in_frame()
        
        self.play(
            FadeIn(v_edge_label),
            FadeIn(q_edge_label),
            DrawBorderThenFill(v_measure_line),
            DrawBorderThenFill(q_measure_line),
            run_time=1
        )  # ⏱️ t = 3:30.00
        self.wait(1)  # ⏱️ t = 3:31.00
        
        # FlashAround the U label on the graph
        self.play(
            FlashAround(u_area_label, color=YELLOW, stroke_width=5, run_time=0.5)
        )  # ⏱️ t = 3:32.00
        # self.wait(0.5)
        
        # Move a copy of U to just below the graph (keep main one unchanged)
        u_area_label_copy = u_area_label.copy()
        u_area_label_copy.move_to(vq_axes.get_center() + np.array([0, -2.5, 0])).set_color(PURPLE)
        u_area_label_copy.fix_in_frame()
        
        self.play(
            FadeIn(u_area_label_copy),
            run_time=1
        )  # ⏱️ t = 3:32.50
        self.wait(0.5)  # ⏱️ t = 3:33.50
        
        # FlashAround the Q and V labels on the triangle
        self.play(
            FlashAround(v_edge_label, color=YELLOW, stroke_width=5, run_time=0.5),
            FlashAround(q_edge_label, color=YELLOW, stroke_width=5, run_time=0.5),
        )  # ⏱️ t = 3:34.00
        self.wait(0.5)  # ⏱️ t = 3:34.50
        
        # Transform the U copy below the graph to say "U = 1/2 QV"
        u_half_qv_below = Tex(r"U = \frac{1}{2} QV", font_size=36, color=WHITE)
        u_half_qv_below.fix_in_frame()
        u_half_qv_below.move_to(u_area_label_copy.get_center())
        u_half_qv_below.set_color_by_tex("U", purple_color)
        u_half_qv_below.set_color_by_tex("Q", vibrant_red)
        u_half_qv_below.set_color_by_tex("V", teal_color)
        
        self.play(
            ReplacementTransform(u_area_label_copy, u_half_qv_below),
            run_time=1
        )  # ⏱️ t = 3:35.00
        # self.wait(0.5)
        
        # FlashAround both U = ½ QV equations (new one below graph and left side one)
        self.play(
            FlashAround(heading14, color=YELLOW, stroke_width=5, run_time=1.0),
            FlashAround(u_half_qv_below, color=YELLOW, stroke_width=5, run_time=1.0),
        )  # ⏱️ t = 3:36.00
        # self.wait(0.5)
        
        # FadeOutByLetter the U = ½ QV equation below the graph
        self.play(FadeOutByLetter(u_half_qv_below), run_time=1.0)  # ⏱️ t = 3:37.00
        
        self.wait(2)  # ⏱️ t = 3:38.00
        
        # Initialize capacitance tracker (starting at 1 × 10^-6 F)
        self.capacitance_value = ValueTracker(1e-6)  # 1 × 10^-6 F
        
        # Helper function to format capacitance
        def format_capacitance(value):
            coeff_in_micro = value * 1e6
            if abs(coeff_in_micro - 1.0) < 0.01:
                return "1.00"
            elif abs(coeff_in_micro - 0.5) < 0.01:
                return "0.50"
            elif abs(coeff_in_micro - 3.0) < 0.01:
                return "3.00"
            else:
                return f"{coeff_in_micro:.2f}"
        
        # Create C label below the graph (updater)
        c_label = always_redraw(lambda: Tex(
            f"C = {format_capacitance(self.capacitance_value.get_value())} \\times 10^{{-6}} \\text{{ F}}",
            font_size=28
        ).set_color(BLUE_B).move_to(vq_axes.get_center() + np.array([0, -2, 0])))
        c_label.fix_in_frame()
        # c_label.set_color_by_tex("C", BLUE_B)
        initial_c_label = c_label.copy()
        self.play(FadeInByLetter(initial_c_label), run_time=1)  # ⏱️ t = 3:40.00
        self.add(c_label)
        self.remove(initial_c_label)
        self.wait(0.5)  # ⏱️ t = 3:41.00
        
        # Create 1/C label above the line (updater)
        # Position it at the midpoint of the line
        def get_one_over_c_position():
            c_scaled = self.capacitance_value.get_value() / 1e6
            v_at_max_q = max_q_graph / c_scaled
            # Midpoint of line: (max_q_graph/2, v_at_max_q/2)
            mid_point = vq_axes.coords_to_point(max_q_graph / 2, v_at_max_q / 2)
            return mid_point + np.array([0, 0.3, 0])
        
        one_over_c_label = always_redraw(lambda: Tex(
            f"\\frac{{1}}{{C}}",
            font_size=24
        ).set_color(WHITE).move_to(get_one_over_c_position()))
        one_over_c_label.fix_in_frame()
        one_over_c_label.set_color_by_tex("C", TEAL)
        
        # self.add(one_over_c_label)  # Add to scene so it updates
        # self.play(FadeInByLetter(one_over_c_label), run_time=0.8)
        self.wait(0.5)  # ⏱️ t = 3:41.50
        
        # Flag to track if measure lines have been removed (use instance variable)
        self.measure_lines_removed = False
        
        # Function to update graph based on capacitance
        def update_graph_for_capacitance(c_value):
            nonlocal q_measure_line  # Allow modification of outer scope variable
            
            # Charge is constant at 3e-6 C
            constant_charge = 3e-6  # C
            
            # V = Q/C, so calculate actual voltage
            v_actual = constant_charge / c_value if c_value > 0 else 0
            
            # Update voltage tracker (this will automatically update the label via always_redraw)
            self.voltage_c_value.set_value(v_actual)
            
            # V = Q/C, so at Q = max_q_graph, V = max_q_graph / (C_scaled)
            # C_scaled = C_actual / 1e-6 (so C = 1e-6 → C_scaled = 1)
            c_scaled = c_value / 1e-6
            v_at_max_q = max_q_graph / c_scaled
            
            # Update line end point
            new_line_end = vq_axes.coords_to_point(max_q_graph, v_at_max_q)
            vq_line.put_start_and_end_on(line_start, new_line_end)
            
            # Update glowdot position (Q stays constant, V changes)
            max_charge_dot.move_to(new_line_end)
            
            # Update area under graph
            new_area_points = [
                vq_axes.coords_to_point(0, 0),
                vq_axes.coords_to_point(max_q_graph, v_at_max_q),
                vq_axes.coords_to_point(max_q_graph, 0),
            ]
            area_under_graph.set_points_as_corners(new_area_points)
            
            # Update triangle outline
            triangle_outline.set_points_as_corners(new_area_points)
            
            # Update U label position and scale based on area
            # Calculate triangle centroid (not bounding box center)
            # For triangle with vertices (0,0), (max_q, v_at_max_q), (max_q, 0)
            # Centroid = (x1+x2+x3)/3, (y1+y2+y3)/3
            triangle_centroid = vq_axes.coords_to_point(
                (0 + max_q_graph + max_q_graph) / 3,
                (0 + v_at_max_q + 0) / 3
            )
            area_width = abs(max_q_graph)
            area_height = abs(v_at_max_q)
            area_size = 0.5 * area_width * area_height  # Triangle area
            max_area_size = 0.5 * max_q_graph * max_v_graph
            scale_factor = np.clip(area_size / max_area_size, 0.0, 1.0) if max_area_size > 0 else 0.0
            
            if scale_factor > 0.05:
                u_area_label.move_to(triangle_centroid)
                # Scale based on area size (scale from initial height, avoiding compounding)
                target_scale = scale_factor
                # Reset to initial scale first, then apply new scale
                if hasattr(u_area_label, '_current_scale'):
                    u_area_label.scale(1.0 / u_area_label._current_scale)
                u_area_label.scale(target_scale)
                u_area_label._current_scale = target_scale
                u_area_label.set_opacity(1.0)
            else:
                # Gradually shrink to zero
                if hasattr(u_area_label, '_current_scale'):
                    u_area_label.scale(1.0 / u_area_label._current_scale)
                u_area_label.scale(0.01)
                u_area_label._current_scale = 0.01
                u_area_label.set_opacity(0.0)
            
            # Update measure lines only if they haven't been removed
            if not self.measure_lines_removed:
                try:
                    # Check if the measure line is still visible (opacity > 0.01)
                    if q_measure_line.get_opacity() > 0.01:
                        q_measure_end = vq_axes.coords_to_point(max_q_graph, v_at_max_q)
                        # Remove old line and create new one
                        if q_measure_line in self.mobjects:
                            self.remove(q_measure_line)
                        q_measure_line = DashedLine(
                            start=q_measure_start,
                            end=q_measure_end,
                            color=WHITE,
                            stroke_width=1.5,
                            dash_length=0.08
                        ).shift(0.1*RIGHT)
                        q_measure_line.fix_in_frame()
                        self.add(q_measure_line)
                except (AttributeError, ValueError):
                    # Measure line has been removed/faded out, skip update
                    pass
            
            # Update Q edge label position only if measure lines haven't been removed
            if not self.measure_lines_removed:
                try:
                    if q_edge_label.get_opacity() > 0.01:
                        q_edge_label.move_to(vq_axes.coords_to_point(max_q_graph, v_at_max_q / 2) + np.array([0.3, 0, 0]))
                except (AttributeError, ValueError):
                    # Label has been removed/faded out, skip update
                    pass
        
        # Set initial capacitance and update graph
        update_graph_for_capacitance(1e-6)
        self.wait(0.5)  # ⏱️ t = 3:42.00
        
        # Animate capacitance changes
        def update_capacitance_animation(mob, alpha):
            # This will be called for each animation step
            pass
        
        # Step 1: Increment to C = 3 × 10^-6 F (gradient flattens)
        def animate_c_to_3(mob, alpha):
            c_val = interpolate(1e-6, 3e-6, alpha)
            self.capacitance_value.set_value(c_val)
            update_graph_for_capacitance(c_val)
        
        dummy_c1 = Dot().set_opacity(0)
        self.add(dummy_c1)
        self.play(
            UpdateFromAlphaFunc(dummy_c1, animate_c_to_3),
            run_time=3.0
        )  # ⏱️ t = 3:42.50
        self.remove(dummy_c1)
        self.capacitance_value.set_value(3e-6)
        update_graph_for_capacitance(3e-6)
        self.wait(0.5)  # ⏱️ t = 3:45.50
        
        # Step 2: Increment to C = 0.5 × 10^-6 F (gradient increases hugely)
        def animate_c_to_0_5(mob, alpha):
            c_val = interpolate(3e-6, 0.5e-6, alpha)
            self.capacitance_value.set_value(c_val)
            update_graph_for_capacitance(c_val)
        
        dummy_c2 = Dot().set_opacity(0)
        self.add(dummy_c2)
        self.play(
            UpdateFromAlphaFunc(dummy_c2, animate_c_to_0_5),
            run_time=3.0
        )  # ⏱️ t = 3:46.00
        self.remove(dummy_c2)
        self.capacitance_value.set_value(0.5e-6)
        update_graph_for_capacitance(0.5e-6)
        self.wait(1.0)  # ⏱️ t = 3:49.00
        self.play(FlashAround(self.q_plus_label),FlashAround(self.q_minus_label),FlashAround(v_edge_label))  # ⏱️ t = 3:50.00
        self.wait(1)  # ⏱️ t = 3:51.00
        self.play(FlashAround(u_area_label))  # ⏱️ t = 3:52.00
        self.wait(4)  # ⏱️ t = 3:53.00
        # Step 3: Back to C = 3 × 10^-6 F
        def animate_c_to_3_again(mob, alpha):
            c_val = interpolate(0.5e-6, 3e-6, alpha)
            self.capacitance_value.set_value(c_val)
            update_graph_for_capacitance(c_val)
        
        dummy_c3 = Dot().set_opacity(0)
        self.add(dummy_c3)
        self.play(
            UpdateFromAlphaFunc(dummy_c3, animate_c_to_3_again),
            run_time=3
        )  # ⏱️ t = 3:57.00
        self.remove(dummy_c3)
        self.capacitance_value.set_value(3e-6)
        update_graph_for_capacitance(3e-6)
        self.wait(5)  # ⏱️ t = 4:00.00
        
        # Step 4: Back to C = 0.5 × 10^-6 F
        def animate_c_to_0_5_again(mob, alpha):
            c_val = interpolate(3e-6, 0.5e-6, alpha)
            self.capacitance_value.set_value(c_val)
            update_graph_for_capacitance(c_val)
        
        dummy_c4 = Dot().set_opacity(0)
        self.add(dummy_c4)
        self.play(
            UpdateFromAlphaFunc(dummy_c4, animate_c_to_0_5_again),
            run_time=3
        )  # ⏱️ t = 4:05.00
        self.remove(dummy_c4)
        self.capacitance_value.set_value(0.5e-6)
        update_graph_for_capacitance(0.5e-6)
        self.wait(0.5)  # ⏱️ t = 4:08.00
        
        # Step 5: Back to C = 1 × 10^-6 F
        def animate_c_to_1(mob, alpha):
            c_val = interpolate(0.5e-6, 1e-6, alpha)
            self.capacitance_value.set_value(c_val)
            update_graph_for_capacitance(c_val)
        
        dummy_c5 = Dot().set_opacity(0)
        self.add(dummy_c5)
        self.play(
            UpdateFromAlphaFunc(dummy_c5, animate_c_to_1),
            run_time=3
        )  # ⏱️ t = 4:08.50
        self.remove(dummy_c5)
        self.capacitance_value.set_value(1e-6)
        update_graph_for_capacitance(1e-6)
        
        self.wait(6.5)  # ⏱️ t = 4:11.50
        self.play(FlashAround(heading10),FlashAround(heading12),FlashAround(heading14))  # ⏱️ t = 4:18.00
        
        # FlashAround all C onscreen
        # Create copies of equations with only C highlighted, or flash around entire elements
        # C appears in: heading10 (U = Q²/(2C)), heading12 (U = ½ CV²), c_label, one_over_c_label
        all_c_elements = VGroup(heading10, heading12, c_label, one_over_c_label)
        self.wait(6.5)  # ⏱️ t = 4:19.00
            # FlashAround(one_over_c_label, color=YELLOW, stroke_width=5, run_time=1.0),
        self.play(
            FlashAround(heading10[6], color=YELLOW, stroke_width=5, run_time=0.5),
            FlashAround(heading12[5], color=YELLOW, stroke_width=5, run_time=0.5),
            FlashAround(c_label, color=YELLOW, stroke_width=5, run_time=0.5),
        )  # ⏱️ t = 4:25.50
        # self.wait(0.5)
        
        # FlashAround all Q onscreen
        # Q appears in: heading10 (U = Q²/(2C)), heading14 (U = ½ QV),
        # q_label (axis), v_edge_label (Q on triangle), q_plus_label, q_minus_label
            # FlashAround(q_label, color=YELLOW, stroke_width=5, run_time=0.5),
        self.play(
            FlashAround(heading10[2], color=YELLOW, stroke_width=5, run_time=0.5),
            FlashAround(heading14[5], color=YELLOW, stroke_width=5, run_time=0.5),
            FlashAround(v_edge_label, color=YELLOW, stroke_width=5, run_time=0.5),
            FlashAround(self.q_plus_label, color=YELLOW, stroke_width=5, run_time=0.5),
            FlashAround(self.q_minus_label, color=YELLOW, stroke_width=5, run_time=0.5),
        )  # ⏱️ t = 4:26.00
        # self.wait(0.5)
        
        # FlashAround all V onscreen
        # V appears in: heading12 (U = ½ CV²), heading14 (U = ½ QV),
        # v_label_axis (axis), q_edge_label (V on triangle), v_label_capacitor
            # FlashAround(v_label_axis, color=YELLOW, stroke_width=5, run_time=0.5),
        self.play(
            FlashAround(heading12[6], color=YELLOW, stroke_width=5, run_time=0.5),
            FlashAround(heading14[6], color=YELLOW, stroke_width=5, run_time=0.5),
            FlashAround(q_edge_label, color=YELLOW, stroke_width=5, run_time=0.5),
            FlashAround(self.v_label_capacitor, color=YELLOW, stroke_width=5, run_time=0.5),
        )  # ⏱️ t = 4:26.50
        self.wait(2)  # ⏱️ t = 4:27.00
        
        # FadeOutByLetter: u_int_vdq, measure lines, and V/Q labels on triangle
        # Simultaneously write heading and shift equations
        heading_energy = TexText(r"\underline{Capacitor energy} \\ \underline{equations:}", font_size=32, color=WHITE)
        heading_energy.fix_in_frame()
        heading_energy.move_to(np.array([-4.5, 3.5, 0]))  # Top left
        
        # Shift equations up to sit just below heading
        equations_group.generate_target()
        equations_group.target.arrange(DOWN, buff=0.4)
        equations_group.target.next_to(heading_energy, DOWN, buff=0.3)
        time_display_copy = self.time_display.copy()
        self.add(time_display_copy)
        self.remove(self.time_display)
        timer_group = Group(pause_symbol_5, time_display_copy, self.time_label)

        self.play(
            FadeOutByLetter(u_int_vdq),
            FadeOutByLetter(v_measure_line),
            FadeOutByLetter(q_measure_line),
            FadeOutByLetter(v_edge_label),
            FadeOutByLetter(q_edge_label),
            FadeInByLetter(heading_energy),
            MoveToTarget(equations_group),
            FadeOut(triangle_outline),
            FadeOut(timer_group),
            run_time=1
        )  # ⏱️ t = 4:29.00
        # Set flag to indicate measure lines have been removed
        self.measure_lines_removed = True
        self.wait(3.5)  # ⏱️ t = 4:30.00
        
        # Ensure capacitor is fully charged before discharging
        self.charge_value.set_value(3e-6)
        self.voltage_c_value.set_value(3.00)
        # Reset graph and area to full charge
        max_charge_dot.move_to(vq_axes.coords_to_point(max_q_graph, max_v_graph))
        area_points_full = [
            vq_axes.coords_to_point(0, 0),
            vq_axes.coords_to_point(max_q_graph, max_v_graph),
            vq_axes.coords_to_point(max_q_graph, 0),
        ]
        area_under_graph.set_points_as_corners(area_points_full)
        # Reset capacitor colors to fully charged
        for face in top_plate:
            if hasattr(face, 'set_color'):
                face.set_color(vibrant_red)
        for face in bottom_plate:
            if hasattr(face, 'set_color'):
                face.set_color(vibrant_blue)
        top_wire.set_color(vibrant_red)
        bottom_wire.set_color(vibrant_blue)
        # Reset U label
        triangle_centroid_full = vq_axes.coords_to_point(
            (0 + max_q_graph + max_q_graph) / 3,
            (0 + max_v_graph + 0) / 3
        )
        u_area_label.move_to(triangle_centroid_full)
        if hasattr(u_area_label, '_current_scale'):
            u_area_label.scale(1.0 / u_area_label._current_scale)
        u_area_label.scale(1.0)
        u_area_label._current_scale = 1.0
        u_area_label.set_opacity(1.0)
        
        # Show discharging process again
        def update_discharging_final(mob, alpha):
            decay_alpha = exponential_decay(alpha)
            
            # Current Q and V values (scaled for graph)
            current_q_graph = max_q_graph * decay_alpha
            current_v_graph = max_v_graph * decay_alpha
            
            # Convert to actual charge and voltage values
            max_charge_actual = 3e-6
            max_voltage_actual = 3.00
            current_charge_actual = max_charge_actual * decay_alpha
            current_voltage_actual = max_voltage_actual * decay_alpha
            
            # Update charge and voltage trackers
            self.charge_value.set_value(current_charge_actual)
            self.voltage_c_value.set_value(current_voltage_actual)
            
            # Update glowdot position
            current_point = vq_axes.coords_to_point(current_q_graph, current_v_graph)
            max_charge_dot.move_to(current_point)
            
            # Update area under graph
            new_area_points = [
                vq_axes.coords_to_point(0, 0),
                vq_axes.coords_to_point(current_q_graph, current_v_graph),
                vq_axes.coords_to_point(current_q_graph, 0),
            ]
            area_under_graph.set_points_as_corners(new_area_points)
            
            # Update capacitor plate colors
            for face in top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_red, decay_alpha))
            for face in bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_blue, decay_alpha))
            top_wire.set_color(interpolate_color(metallic_silver, vibrant_red, decay_alpha))
            bottom_wire.set_color(interpolate_color(metallic_silver, vibrant_blue, decay_alpha))
            
            # Update U label position and scale
            triangle_centroid = vq_axes.coords_to_point(
                (0 + current_q_graph + current_q_graph) / 3,
                (0 + current_v_graph + 0) / 3
            )
            area_size = 0.5 * abs(current_q_graph) * abs(current_v_graph)
            max_area_size = 0.5 * max_q_graph * max_v_graph
            scale_factor = np.clip(area_size / max_area_size, 0.0, 1.0) if max_area_size > 0 else 0.0
            
            if scale_factor > 0.05:
                u_area_label.move_to(triangle_centroid)
                target_scale = scale_factor
                if hasattr(u_area_label, '_current_scale'):
                    u_area_label.scale(1.0 / u_area_label._current_scale)
                u_area_label.scale(target_scale)
                u_area_label._current_scale = target_scale
                u_area_label.set_opacity(1.0)
            else:
                if hasattr(u_area_label, '_current_scale'):
                    u_area_label.scale(1.0 / u_area_label._current_scale)
                u_area_label.scale(0.01)
                u_area_label._current_scale = 0.01
                u_area_label.set_opacity(0.0)
        
        dummy_discharge_final = Dot().set_opacity(0)
        self.add(dummy_discharge_final)
        self.play(
            UpdateFromAlphaFunc(dummy_discharge_final, update_discharging_final),
            run_time=2.5
        )  # ⏱️ t = 4:33.50
        self.remove(dummy_discharge_final)
        self.wait(0.5)  # ⏱️ t = 4:36.00
        
        # Show recharging process again
        def update_charging_final(mob, alpha):
            charge_alpha = exponential_charge(alpha)
            
            # Current Q and V values (scaled for graph)
            current_q_graph = max_q_graph * charge_alpha
            current_v_graph = max_v_graph * charge_alpha
            
            # Convert to actual charge and voltage values
            max_charge_actual = 3e-6
            max_voltage_actual = 3.00
            current_charge_actual = max_charge_actual * charge_alpha
            current_voltage_actual = max_voltage_actual * charge_alpha
            
            # Update charge and voltage trackers
            self.charge_value.set_value(current_charge_actual)
            self.voltage_c_value.set_value(current_voltage_actual)
            
            # Update glowdot position
            current_point = vq_axes.coords_to_point(current_q_graph, current_v_graph)
            max_charge_dot.move_to(current_point)
            
            # Update area under graph
            new_area_points = [
                vq_axes.coords_to_point(0, 0),
                vq_axes.coords_to_point(current_q_graph, current_v_graph),
                vq_axes.coords_to_point(current_q_graph, 0),
            ]
            area_under_graph.set_points_as_corners(new_area_points)
            
            # Update capacitor plate colors
            for face in top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_red, charge_alpha))
            for face in bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_blue, charge_alpha))
            top_wire.set_color(interpolate_color(metallic_silver, vibrant_red, charge_alpha))
            bottom_wire.set_color(interpolate_color(metallic_silver, vibrant_blue, charge_alpha))
            
            # Update U label position and scale
            triangle_centroid = vq_axes.coords_to_point(
                (0 + current_q_graph + current_q_graph) / 3,
                (0 + current_v_graph + 0) / 3
            )
            area_size = 0.5 * abs(current_q_graph) * abs(current_v_graph)
            max_area_size = 0.5 * max_q_graph * max_v_graph
            scale_factor = np.clip(area_size / max_area_size, 0.0, 1.0) if max_area_size > 0 else 0.0
            
            if scale_factor > 0.05:
                u_area_label.move_to(triangle_centroid)
                target_scale = scale_factor
                if hasattr(u_area_label, '_current_scale'):
                    u_area_label.scale(1.0 / u_area_label._current_scale)
                u_area_label.scale(target_scale)
                u_area_label._current_scale = target_scale
                u_area_label.set_opacity(1.0)
            else:
                if hasattr(u_area_label, '_current_scale'):
                    u_area_label.scale(1.0 / u_area_label._current_scale)
                u_area_label.scale(0.01)
                u_area_label._current_scale = 0.01
                u_area_label.set_opacity(0.0)
        
        # Ensure we're at full charge
        self.charge_value.set_value(3e-6)
        self.voltage_c_value.set_value(3.00)
        
        dummy_charge_final = Dot().set_opacity(0)
        self.add(dummy_charge_final)
        self.play(
            UpdateFromAlphaFunc(dummy_charge_final, update_charging_final),
            run_time=2.5
        )  # ⏱️ t = 4:36.50
        self.remove(dummy_charge_final)
        self.wait(1.5)  # ⏱️ t = 4:39.00
        
        # Show large down arrow from U label in area under graph
        u_label_pos = u_area_label.get_center()
        down_arrow = Tex(r"\Downarrow", font_size=72, color=WHITE)
        down_arrow.fix_in_frame()
        down_arrow.move_to(u_label_pos + np.array([0, -1.2, 0]))
        
        # Write "But where is this energy?" below the arrow
        energy_question = TexText(r"But where is \\ this energy?", font_size=36, color=WHITE)
        energy_question.fix_in_frame()
        energy_question.next_to(down_arrow, DOWN, buff=0.3)
        
        self.play(
            FadeIn(down_arrow),
            FadeInByLetter(energy_question),
            run_time=1.5
        )  # ⏱️ t = 4:40.50
        self.wait(4.0)  # ⏱️ t = 4:42.00
        
        # Flash highlight of the two 3D plates - change color to yellow and back
        # Store current colors
        current_top_color = vibrant_red
        current_bottom_color = vibrant_blue
        
        def highlight_plates_to_yellow(mob, alpha: float):
            # Interpolate to yellow
            for face in top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(current_top_color, YELLOW, alpha))
            top_wire.set_color(interpolate_color(current_top_color, YELLOW, alpha))
            for face in bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(current_bottom_color, YELLOW, alpha))
            bottom_wire.set_color(interpolate_color(current_bottom_color, YELLOW, alpha))
        
        def highlight_plates_back(mob, alpha: float):
            # Interpolate back from yellow
            for face in top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(YELLOW, current_top_color, alpha))
            top_wire.set_color(interpolate_color(YELLOW, current_top_color, alpha))
            for face in bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(YELLOW, current_bottom_color, alpha))
            bottom_wire.set_color(interpolate_color(YELLOW, current_bottom_color, alpha))
        
        highlight_to_yellow_animation = UpdateFromAlphaFunc(capacitor_3d, highlight_plates_to_yellow, run_time=0.4)
        highlight_back_animation = UpdateFromAlphaFunc(capacitor_3d, highlight_plates_back, run_time=0.4)
        
        self.play(highlight_to_yellow_animation)  # ⏱️ t = 4:46.00
        self.play(highlight_back_animation)  # ⏱️ t = 4:47.00
        self.wait(3.5)  # ⏱️ t = 4:48.00
        
        # FlashAround the capacitance label below the graph
        self.play(
            FlashAround(c_label, color=YELLOW, stroke_width=5, run_time=1.0)
        )  # ⏱️ t = 4:51.50
        self.wait(1)  # ⏱️ t = 4:52.50
        
        # Show capacitance vary to a smaller value (with graph updating)
        def animate_c_to_smaller(mob, alpha):
            c_val = interpolate(1e-6, 0.5e-6, alpha)
            self.capacitance_value.set_value(c_val)
            update_graph_for_capacitance(c_val)
        
        dummy_c_smaller = Dot().set_opacity(0)
        self.add(dummy_c_smaller)
        self.play(
            UpdateFromAlphaFunc(dummy_c_smaller, animate_c_to_smaller),
            run_time=3.0
        )  # ⏱️ t = 4:53.50
        self.remove(dummy_c_smaller)
        self.capacitance_value.set_value(0.5e-6)
        update_graph_for_capacitance(0.5e-6)
        self.wait(3.5)  # ⏱️ t = 4:56.50
        
        # Write heading below energy equations on left
        heading_depends = TexText(r"(from previous lecture)\\ \underline{Capacitance depends on:}", font_size=32, color=WHITE)
        heading_depends.fix_in_frame()
        heading_depends.next_to(equations_group, DOWN, buff=0.4)
        heading_depends[21:32].set_color(BLUE_B)
        
        self.play(FadeInByLetter(heading_depends), run_time=1.0)  # ⏱️ t = 5:00.00
        self.wait(4.5)  # ⏱️ t = 5:01.00
        
        # Write the four points exactly as in Capacitor6/Capacitor7
        point1 = TexText(r"1. Maximise plate area", font_size=30, color=WHITE)
        point1.fix_in_frame()
        point1[15:19].set_color(GREY_B)
        point1.next_to(heading_depends, DOWN, buff=0.3, aligned_edge=LEFT)
        
        point2 = TexText(r"2. Straight field lines", font_size=30, color=WHITE)
        point2.fix_in_frame()
        point2[10:15].set_color(YELLOW)
        point2.next_to(point1, DOWN, buff=0.3, aligned_edge=LEFT)
        
        point3 = TexText(r"3. Minimise plate distance", font_size=30, color=WHITE)
        point3.fix_in_frame()
        point3[15:23].set_color(gold_color)
        point3.next_to(point2, DOWN, buff=0.3, aligned_edge=LEFT)
        
        point4 = TexText(r"4. Maximise insualtor permittivity", font_size=30, color=WHITE)
        point4.fix_in_frame()
        point4.next_to(point3, DOWN, buff=0.3, aligned_edge=LEFT)
        
        self.play(
            FadeInByLetter(point1),
            FadeInByLetter(point2),
            FadeInByLetter(point3),
            run_time=1.5
        )  # ⏱️ t = 5:05.50
        self.wait(0.5)  # ⏱️ t = 5:07.00
        self.play(
            FadeInByLetter(point4),
            run_time=1.5
        )  # ⏱️ t = 5:07.50
        self.wait(2)  # ⏱️ t = 5:09.00
        
        # Draw large parenthesis } to the right of the four points
        points_group = VGroup(point1, point2, point3, point4)
        large_brace = Tex(r"\}", font_size=200, color=WHITE)
        large_brace.fix_in_frame()
        large_brace.next_to(points_group, RIGHT, buff=0.3)
        # Center it vertically with the points
        large_brace.move_to(np.array([large_brace.get_center()[0], points_group.get_center()[1], 0]))
        
        # Write "Determines \\ Electric field \vec{E}" next to the parenthesis
        determines_text = TexText(r"Determines \\ Electric field $\vec{E}$", font_size=32, color=WHITE)
        determines_text.fix_in_frame()
        determines_text.next_to(large_brace, RIGHT, buff=0.3)
        determines_text[10:25].set_color(YELLOW)
        # Center it vertically with the brace
        determines_text.move_to(np.array([determines_text.get_center()[0], large_brace.get_center()[1], 0]))
        
        self.play(
            DrawBorderThenFill(large_brace),
            run_time=1.5
        )  # ⏱️ t = 5:11.00
        self.wait(2.5)  # ⏱️ t = 5:12.50
        self.play(
            FadeInByLetter(determines_text),
            run_time=1.5
        )  # ⏱️ t = 5:15.00
        self.wait(14)  # ⏱️ t = 5:16.50
        self.play(FlashAround(heading_depends[21:32]),FlashAround(c_label))  # ⏱️ t = 5:30.50
        self.play(FlashAround(determines_text[10:25]))  # ⏱️ t = 5:31.50

        ## Continue from here tomorrow--- add something in to fill the above space.
        self.wait(1)  # ⏱️ t = 5:32.50
        # FadeOutByLetter: determines_text, energy_question, and down_arrow
        self.play(
            FadeOutByLetter(determines_text),
            FadeOutByLetter(energy_question),
            FadeOut(down_arrow),
            run_time=1
        )  # ⏱️ t = 5:33.50
        self.wait(1)  # ⏱️ t = 5:34.50
        
        # FadeInByLetter capacitance equation for parallel plate capacitor
        # C = ε₀ A/d
        cap_eq_parallel = Tex(r"C = \varepsilon \frac{A}{d}", font_size=32, color=WHITE)
        cap_eq_parallel.fix_in_frame()
        cap_eq_parallel.next_to(large_brace, RIGHT, buff=0.3)
        # Center it vertically with the brace
        cap_eq_parallel.move_to(np.array([cap_eq_parallel.get_center()[0], large_brace.get_center()[1], 0]))
        cap_eq_parallel[0].set_color(BLUE_B)  # C
        # cap_eq_parallel.set_color_by_tex(r"\varepsilon_0", gray_color)
        cap_eq_parallel[3].set_color(GREY_B)
        cap_eq_parallel[5].set_color(gold_color)
        
        self.play(FadeInByLetter(cap_eq_parallel), run_time=1)  # ⏱️ t = 5:35.50
        self.wait(1.0)  # ⏱️ t = 5:36.50
        
        # FlashAround ε₀ in equation and point 4 simultaneously
        # eps0_parts = cap_eq_parallel.get_parts_by_tex(r"\varepsilon_0")
        # if len(eps0_parts) > 0:
        self.play(
            FlashAround(cap_eq_parallel[2], color=YELLOW, stroke_width=5, run_time=1.0),
            FlashAround(point4, color=YELLOW, stroke_width=5, run_time=1.0),
        )  # ⏱️ t = 5:37.50
        # else:
        #     self.play(
        #         FlashAround(point4, color=YELLOW, stroke_width=5, run_time=1.0),
        #     )
        self.wait(0.5)  # ⏱️ t = 5:38.50
        
        # FlashAround A in equation and point 1 simultaneously
        # a_parts = cap_eq_parallel.get_parts_by_tex("A")
        # if len(a_parts) > 0:
        self.play(
            FlashAround(cap_eq_parallel[3], color=YELLOW, stroke_width=5, run_time=1.0),
            FlashAround(point1, color=YELLOW, stroke_width=5, run_time=1.0),
        )  # ⏱️ t = 5:39.00
        # else:
            # self.play(
            #     FlashAround(point1, color=YELLOW, stroke_width=5, run_time=1.0),
            # )
        self.wait(0.5)  # ⏱️ t = 5:40.00
        
        # FlashAround d in equation and point 3 simultaneously
        # d_parts = cap_eq_parallel.get_parts_by_tex("d")
        # if len(d_parts) > 0:
        self.play(
            FlashAround(cap_eq_parallel[5], color=YELLOW, stroke_width=5, run_time=1.0),
            FlashAround(point3, color=YELLOW, stroke_width=5, run_time=1.0),
        )  # ⏱️ t = 5:40.50
        # else:
        #     self.play(
        #         FlashAround(point3, color=YELLOW, stroke_width=5, run_time=1.0),
        #     )
        self.wait(1)  # ⏱️ t = 5:41.50
        
        # FadeOut parenthesis and points 1-4
        self.play(
            UnDrawBorderThenFadeFill(large_brace),
            UnDrawBorderThenFadeFill(point1),
            UnDrawBorderThenFadeFill(point2),
            UnDrawBorderThenFadeFill(point3),
            UnDrawBorderThenFadeFill(point4),
            run_time=1.5
        )  # ⏱️ t = 5:42.50
        self.wait(0.5)  # ⏱️ t = 5:44.00
        
        # ReplacementTransform heading to "Parallel plate capacitor"
        heading_parallel = TexText(r"\underline{Parallel plate capacitor}", font_size=32, color=WHITE)
        heading_parallel.fix_in_frame()
        heading_parallel.move_to(heading_depends.get_center())
        
        self.play(ReplacementTransform(heading_depends, heading_parallel), run_time=1)  # ⏱️ t = 5:44.50
        # self.wait(0.5)
        
        # Shift capacitance equation to lie under the new heading
        cap_eq_parallel.generate_target()
        cap_eq_parallel.target.next_to(heading_parallel, DOWN, buff=0.3)
        
        self.play(MoveToTarget(cap_eq_parallel), run_time=1.0)  # ⏱️ t = 5:45.50
        self.wait(0.5)  # ⏱️ t = 5:46.50
        
        # Write E = V/d below the capacitance equation
        e_eq_vd = Tex(r"E = \frac{V}{d}", font_size=32, color=WHITE)
        e_eq_vd.fix_in_frame()
        e_eq_vd.next_to(cap_eq_parallel, DOWN, buff=0.3)
        e_eq_vd.set_color_by_tex("E", YELLOW)
        e_eq_vd[2].set_color(TEAL)
        e_eq_vd.set_color_by_tex("d", gold_color)
        
        self.play(FadeInByLetter(e_eq_vd), run_time=1.0)  # ⏱️ t = 5:47.00
        self.wait(4.0)  # ⏱️ t = 5:48.00
        
        # FlashAround U = ½ CV² equation
        self.play(
            FlashAround(heading12, color=YELLOW, stroke_width=5, run_time=0.5)
        )  # ⏱️ t = 5:52.00
        self.wait(0.5)  # ⏱️ t = 5:52.50
        
        # Make a copy of U = ½ CV² and shift it below E = V/d
        u_cv2_copy = heading12.copy()
        u_cv2_copy.generate_target()
        u_cv2_copy.target.next_to(e_eq_vd, DOWN, buff=0.3)
        
        self.play(MoveToTarget(u_cv2_copy), run_time=1.0)  # ⏱️ t = 5:53.00
        self.wait(0.5)  # ⏱️ t = 5:54.00
        
        # FlashAround C in the new U = ½ CV² equation and C = ε₀ A/d equation simultaneously
        c_in_u = u_cv2_copy.get_parts_by_tex("C")
        c_in_cap = cap_eq_parallel.get_parts_by_tex("C")
        
        flash_anims = []
        if len(c_in_u) > 0:
            flash_anims.append(FlashAround(c_in_u, color=YELLOW, stroke_width=5, run_time=1.0))
        if len(c_in_cap) > 0:
            flash_anims.append(FlashAround(c_in_cap, color=YELLOW, stroke_width=5, run_time=1.0))
        
        if flash_anims:
            self.play(*flash_anims,run_time=0.5)  # ⏱️ t = 5:54.50
        # else:
            # self.wait(1.0)
        self.wait(0.5)  # ⏱️ t = 5:55.00
        
        # ReplacementTransform U = ½ CV² to U = ½ ε₀ A/d V²
        u_eps_adv2 = Tex(r"U = \frac{1}{2} \varepsilon \frac{A}{d} V^2", font_size=36, color=WHITE)
        u_eps_adv2.fix_in_frame()
        u_eps_adv2.move_to(u_cv2_copy.get_center())
        u_eps_adv2[0].set_color(purple_color)  # U
        # u_eps_adv2.set_color_by_tex(r"\varepsilon_0", gray_color)
        u_eps_adv2[6].set_color(GREY_B)
        u_eps_adv2.set_color_by_tex("d", gold_color)
        u_eps_adv2.set_color_by_tex("V", teal_color)
        
        self.play(ReplacementTransform(u_cv2_copy, u_eps_adv2), run_time=1)  # ⏱️ t = 5:55.50
        # self.wait(0.5)
        
        # FlashAround E = V/d and V in the U = ½ ε₀ A/d V² equation simultaneously
        v_in_u = u_eps_adv2.get_parts_by_tex("V")
        
        flash_anims = [FlashAround(e_eq_vd, color=YELLOW, stroke_width=5, run_time=1.0)]
        if len(v_in_u) > 0:
            flash_anims.append(FlashAround(v_in_u, color=YELLOW, stroke_width=5, run_time=1.0))
        
        self.play(*flash_anims,run_time=0.5)  # ⏱️ t = 5:56.50
        self.wait(0.5)  # ⏱️ t = 5:57.00
        
        # Transform to U = ½ ε₀ A/d E² d²
        u_eps_aed2d2 = Tex(r"U = \frac{1}{2} \varepsilon \frac{A}{d} E^2 d^2", font_size=36, color=WHITE)
        u_eps_aed2d2.fix_in_frame()
        u_eps_aed2d2.move_to(u_eps_adv2.get_center())
        u_eps_aed2d2[0].set_color(purple_color)  # U
        # u_eps_aed2d2.set_color_by_tex(r"\varepsilon_0", gray_color)
        u_eps_aed2d2[6].set_color(GREY_B)
        u_eps_aed2d2.set_color_by_tex("d", gold_color)
        u_eps_aed2d2.set_color_by_tex("E", YELLOW)
        
        self.play(ReplacementTransform(u_eps_adv2, u_eps_aed2d2), run_time=1)  # ⏱️ t = 5:57.50
        self.wait(0.5)  # ⏱️ t = 5:58.50
        
        # ReplacementTransform to U = ½ ε₀ E² A d
        u_eps_e2ad = Tex(r"U = \frac{1}{2} \varepsilon E^2 A d", font_size=36, color=WHITE)
        u_eps_e2ad.fix_in_frame()
        u_eps_e2ad.move_to(u_eps_aed2d2.get_center())
        u_eps_e2ad[0].set_color(purple_color)  # U
        # u_eps_e2ad.set_color_by_tex(r"\varepsilon_0", gray_color)
        u_eps_e2ad.set_color_by_tex("E", YELLOW)
        u_eps_e2ad[8].set_color(GREY_B)
        u_eps_e2ad.set_color_by_tex("d", gold_color)
        
        self.play(ReplacementTransform(u_eps_aed2d2, u_eps_e2ad), run_time=1.5)  # ⏱️ t = 5:59.00
        self.wait(6.5)  # ⏱️ t = 6:00.50
        
        # Shift voltage updater mobject to the top left of capacitor, in line with +Q label but to the left
        # +Q label is at capacitor_3d_center_new + np.array([1.5, 0.5, 0])
        # So V label should be at capacitor_3d_center_new + np.array([-1.5, 0.5, 0]) or further left
        start_v_label_pos = self.v_label_position.copy()
        new_v_label_pos = capacitor_3d_center_new + np.array([-1.5, 1.05, 0])
        
        def update_v_label_shift(mob, alpha):
            self.v_label_position = interpolate(start_v_label_pos, new_v_label_pos, alpha)

        self.play(
            UpdateFromAlphaFunc(Group(), update_v_label_shift),
            run_time=1.0
        )  # ⏱️ t = 6:07.00
        # Ensure final position is set
        self.v_label_position = new_v_label_pos
        self.wait(1)  # ⏱️ t = 6:08.00
        
        # Fade in translucent parallelogram between the plates in 3D diagram
        # The parallelogram should be between the plates, representing the volume
        # Use the plate dimensions: plate_width = 3.5, plate_height = 3.5, plate_separation = 1.2
        # The parallelogram should span the gap between plates
        parallelogram_center = capacitor_3d_center_new  # ORIGIN
        parallelogram_width = plate_width
        parallelogram_height = plate_height
        parallelogram_depth = plate_separation - plate_thickness
        
        # Create a translucent box/parallelepiped between the plates
        def create_volume_box(width, height, depth, center_pos):
            box = Group()
            
            # Front face (facing positive y)
            def front_face(u, v):
                return np.array([u, depth/2, v])
            front = ParametricSurface(
                uv_func=front_face,
                u_range=(-width/2, width/2),
                v_range=(-height/2, height/2),
                resolution=(16, 16),
                color=TEAL
            )
            front.set_shading(reflectiveness=0.0, gloss=0.0, shadow=0.0)
            front.set_opacity(0.3)
            
            # Back face (facing negative y)
            def back_face(u, v):
                return np.array([u, -depth/2, v])
            back = ParametricSurface(
                uv_func=back_face,
                u_range=(-width/2, width/2),
                v_range=(-height/2, height/2),
                resolution=(16, 16),
                color=TEAL
            )
            back.set_shading(reflectiveness=0.0, gloss=0.0, shadow=0.0)
            back.set_opacity(0.3)
            
            # Top face
            def top_face(u, v):
                return np.array([u, v, height/2])
            top = ParametricSurface(
                uv_func=top_face,
                u_range=(-width/2, width/2),
                v_range=(-depth/2, depth/2),
                resolution=(16, 8),
                color=TEAL
            )
            top.set_shading(reflectiveness=0.0, gloss=0.0, shadow=0.0)
            top.set_opacity(0.3)
            
            # Bottom face
            def bottom_face(u, v):
                return np.array([u, v, -height/2])
            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width/2, width/2),
                v_range=(-depth/2, depth/2),
                resolution=(16, 8),
                color=TEAL
            )
            bottom.set_shading(reflectiveness=0.0, gloss=0.0, shadow=0.0)
            bottom.set_opacity(0.3)
            
            # Left face
            def left_face(u, v):
                return np.array([-width/2, u, v])
            left = ParametricSurface(
                uv_func=left_face,
                u_range=(-depth/2, depth/2),
                v_range=(-height/2, height/2),
                resolution=(8, 16),
                color=TEAL
            )
            left.set_shading(reflectiveness=0.0, gloss=0.0, shadow=0.0)
            left.set_opacity(0.3)
            
            # Right face
            def right_face(u, v):
                return np.array([width/2, u, v])
            right = ParametricSurface(
                uv_func=right_face,
                u_range=(-depth/2, depth/2),
                v_range=(-height/2, height/2),
                resolution=(8, 16),
                color=TEAL
            )
            right.set_shading(reflectiveness=0.0, gloss=0.0, shadow=0.0)
            right.set_opacity(0.3)
            
            box.add(front, back, top, bottom, left, right)
            box.move_to(center_pos)
            return box
        
        volume_box = create_volume_box(parallelogram_width, parallelogram_height, parallelogram_depth, parallelogram_center)
        
        # Add label Ω on the parallelogram (centered)
        omega_label = Tex(r"\Omega", font_size=52, color=WHITE)
        omega_label.move_to(parallelogram_center)
        omega_label.fix_in_frame()
        
        self.play(
            DrawMeshThenFill3D(volume_box),
            FadeIn(omega_label),
            run_time=1
        )  # ⏱️ t = 6:09.00
        self.wait(1.5)  # ⏱️ t = 6:10.00
        
        # Write Ω = A × d below the equation
        omega_eq = Tex(r"\Omega = A d", font_size=32, color=WHITE)
        omega_eq.fix_in_frame()
        omega_eq.next_to(u_eps_e2ad, RIGHT, buff=0.7)
        # omega_eq.set_color_by_tex(r"\Omega", TEAL)
        omega_eq[2].set_color(GREY_B)
        omega_eq.set_color_by_tex("d", gold_color)
        
        self.play(FadeInByLetter(omega_eq), run_time=1.0)  # ⏱️ t = 6:11.50
        self.wait(1.5)  # ⏱️ t = 6:12.50
        
        # FlashAround the Ω = A × d equation
        self.play(
            FlashAround(omega_eq[2:4], color=YELLOW, stroke_width=5, run_time=1.0),
            FlashAround(u_eps_e2ad[9:11], color=YELLOW, stroke_width=5, run_time=1.0)
        )  # ⏱️ t = 6:14.00
        self.wait(0.5)  # ⏱️ t = 6:15.00
        
        # ReplacementTransform energy equation to U = ½ ε₀ E² Ω
        u_eps_e2omega = Tex(r"U = \frac{1}{2} \varepsilon E^2 \Omega", font_size=32, color=WHITE)
        u_eps_e2omega.fix_in_frame()
        u_eps_e2omega.move_to(u_eps_e2ad.get_center())
        u_eps_e2omega[0].set_color(purple_color)  # U
        # u_eps_e2omega.set_color_by_tex(r"\varepsilon_0", gray_color)
        u_eps_e2omega.set_color_by_tex("E", YELLOW)
        # u_eps_e2omega.set_color_by_tex(r"\Omega", TEAL)
        
        self.play(ReplacementTransform(u_eps_e2ad, u_eps_e2omega), run_time=1)  # ⏱️ t = 6:15.50
        self.wait(8.5)  # ⏱️ t = 6:16.50
        
        # FadeOut the parallelogram and label
        self.play(
            FadeOut(volume_box),
            FadeOut(omega_label),
            run_time=1.0
        )  # ⏱️ t = 6:25.00
        self.wait(0.5)  # ⏱️ t = 6:26.00
        
        # ReplacementTransform to U/Ω = ½ ε₀ E²
        u_over_omega = Tex(r"\frac{U}{\Omega} = \frac{1}{2} \varepsilon E^2", font_size=32, color=WHITE)
        u_over_omega.fix_in_frame()
        u_over_omega.move_to(u_eps_e2omega.get_center())
        u_over_omega[0].set_color(purple_color)
        # u_over_omega[0].set_color(purple_color)
        # u_over_omega.set_color_by_tex("U", purple_color)
        # u_over_omega.set_color_by_tex(r"\Omega", TEAL)
        # u_over_omega.set_color_by_tex(r"\varepsilon_0", gray_color)
        u_over_omega.set_color_by_tex("E", YELLOW)
        

        
        # Animate in field lines between the plates (as in CEnergy1)
        # Use the same field line creation logic as in CEnergy1
        num_arrows_x = 5
        num_arrows_z = 5
        edge_buffer = 0.2
        arrow_spacing_x = (plate_width - 2 * edge_buffer) / (num_arrows_x - 1) if num_arrows_x > 1 else 0
        arrow_spacing_z = (plate_height - 2 * edge_buffer) / (num_arrows_z - 1) if num_arrows_z > 1 else 0
        plate_span_y = plate_separation - plate_thickness
        
        field_lines_3d = Group()
        for ix in range(num_arrows_x):
            for iz in range(num_arrows_z):
                x_offset = -plate_width / 2 + edge_buffer + ix * arrow_spacing_x
                z_offset = -plate_height / 2 + edge_buffer + iz * arrow_spacing_z
                
                start_point = capacitor_3d_center_new + np.array([x_offset, plate_separation / 2 - plate_thickness / 2, z_offset])
                end_point = start_point - np.array([0, plate_span_y, 0])
                
                arrow = Arrow3D(
                    start=start_point,
                    end=end_point,
                    thickness=0.08,
                    height=0.22,
                    base_radius=0.085,
                    color=YELLOW,
                )
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_color(YELLOW)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_color(YELLOW)
                # Set initial opacity to 0 for fade in
                arrow.set_opacity(0.0)
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_opacity(0.0)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_opacity(0.0)
                field_lines_3d.add(arrow)
        
        # Add field lines to scene
        self.add(field_lines_3d)
        
        # Animate in field lines using UpdateFromAlphaFunc
        def fade_in_field_lines(mob, alpha):
            for arrow in field_lines_3d:
                arrow.set_opacity(alpha)
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_opacity(alpha)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_opacity(alpha)
        
        dummy_field = Dot().set_opacity(0)
        self.wait(1.5)  # ⏱️ t = 6:26.50
        self.add(dummy_field)
        self.play(
            UpdateFromAlphaFunc(dummy_field, fade_in_field_lines, run_time=2)
        )  # ⏱️ t = 6:28.00
        self.remove(dummy_field)
        self.wait(2.0)  # ⏱️ t = 6:30.00

        self.play(ReplacementTransform(u_eps_e2omega, u_over_omega), run_time=1)  # ⏱️ t = 6:32.00
        self.wait(2)  # ⏱️ t = 6:33.00
        
        # FlashAround the equation
        self.play(
            FlashAround(u_over_omega, color=YELLOW, stroke_width=5, run_time=1.0)
        )  # ⏱️ t = 6:35.00
        self.wait(8.5)  # ⏱️ t = 6:36.00
        
        # Red highlight of each field line while simultaneously FlashAround the 'E' in the equation
        e_parts = u_over_omega.get_parts_by_tex("E")
        
        # Create red highlight animations for each field line
        # Use a helper function to avoid lambda closure issues
        def make_highlight_to_red(arrow):
            def update(mob, alpha):
                mob.set_color(interpolate_color(YELLOW, vibrant_red, alpha))
                if hasattr(mob, "shaft"):
                    mob.shaft.set_color(interpolate_color(YELLOW, vibrant_red, alpha))
                if hasattr(mob, "cone"):
                    mob.cone.set_color(interpolate_color(YELLOW, vibrant_red, alpha))
            return UpdateFromAlphaFunc(arrow, update, run_time=1)
        
        def make_highlight_to_yellow(arrow):
            def update(mob, alpha):
                mob.set_color(interpolate_color(vibrant_red, YELLOW, alpha))
                if hasattr(mob, "shaft"):
                    mob.shaft.set_color(interpolate_color(vibrant_red, YELLOW, alpha))
                if hasattr(mob, "cone"):
                    mob.cone.set_color(interpolate_color(vibrant_red, YELLOW, alpha))
            return UpdateFromAlphaFunc(arrow, update, run_time=1)
        
        highlight_anims = []
        for arrow in field_lines_3d:
            highlight_anims.append(make_highlight_to_red(arrow))
            highlight_anims.append(make_highlight_to_yellow(arrow))
        
        # FlashAround E in equation
        flash_e_anims = []
        if len(e_parts) > 0:
            flash_e_anims.append(FlashAround(e_parts, color=YELLOW, stroke_width=5, run_time=1))
        
        # Play all animations simultaneously
        all_anims = highlight_anims + flash_e_anims
        # if all_anims:
        self.play(*all_anims)  # ⏱️ t = 6:44.50
        
        self.wait(1.0)  # ⏱️ t = 6:45.50
        
        # Show discharging then charging process again
        # Field lines should become transparent, fade to invisible, then back to fully opaque
        
        # Discharging animation with field lines fading
        def update_discharging_with_field_lines(mob, alpha):
            decay_alpha = exponential_decay(alpha)
            
            # Get current capacitance value
            current_c = self.capacitance_value.get_value()
            c_scaled = current_c / 1e-6  # Convert to scaled value (C = 0.5e-6 -> c_scaled = 0.5)
            
            # Current Q value (scaled for graph)
            current_q_graph = max_q_graph * decay_alpha
            
            # Calculate V using V = Q/C relationship
            # At Q = max_q_graph, V = max_q_graph / c_scaled
            # So at current Q, V = current_q_graph / c_scaled
            current_v_graph = current_q_graph / c_scaled if c_scaled > 0 else 0
            
            # Convert to actual charge and voltage values
            max_charge_actual = 3e-6
            # Calculate max voltage using current capacitance: V = Q/C
            max_voltage_actual = max_charge_actual / current_c if current_c > 0 else 0
            current_charge_actual = max_charge_actual * decay_alpha
            current_voltage_actual = current_charge_actual / current_c if current_c > 0 else 0
            
            # Update charge and voltage trackers
            self.charge_value.set_value(current_charge_actual)
            self.voltage_c_value.set_value(current_voltage_actual)
            
            # Update glowdot position
            current_point = vq_axes.coords_to_point(current_q_graph, current_v_graph)
            max_charge_dot.move_to(current_point)
            
            # Update area under graph
            new_area_points = [
                vq_axes.coords_to_point(0, 0),
                vq_axes.coords_to_point(current_q_graph, current_v_graph),
                vq_axes.coords_to_point(current_q_graph, 0),
            ]
            area_under_graph.set_points_as_corners(new_area_points)
            
            # Update capacitor plate colors
            for face in top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_red, decay_alpha))
            for face in bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_blue, decay_alpha))
            top_wire.set_color(interpolate_color(metallic_silver, vibrant_red, decay_alpha))
            bottom_wire.set_color(interpolate_color(metallic_silver, vibrant_blue, decay_alpha))
            
            # Update field lines opacity (fade to transparent)
            field_line_opacity = decay_alpha
            for arrow in field_lines_3d:
                arrow.set_opacity(field_line_opacity)
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_opacity(field_line_opacity)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_opacity(field_line_opacity)
            
            # Update U label position and scale
            triangle_centroid = vq_axes.coords_to_point(
                (0 + current_q_graph + current_q_graph) / 3,
                (0 + current_v_graph + 0) / 3
            )
            area_size = 0.5 * abs(current_q_graph) * abs(current_v_graph)
            max_area_size = 0.5 * max_q_graph * max_v_graph
            scale_factor = np.clip(area_size / max_area_size, 0.0, 1.0) if max_area_size > 0 else 0.0
            
            if scale_factor > 0.05:
                u_area_label.move_to(triangle_centroid)
                target_scale = scale_factor
                if hasattr(u_area_label, '_current_scale'):
                    u_area_label.scale(1.0 / u_area_label._current_scale)
                u_area_label.scale(target_scale)
                u_area_label._current_scale = target_scale
                u_area_label.set_opacity(1.0)
            else:
                if hasattr(u_area_label, '_current_scale'):
                    u_area_label.scale(1.0 / u_area_label._current_scale)
                u_area_label.scale(0.01)
                u_area_label._current_scale = 0.01
                u_area_label.set_opacity(0.0)
        
        dummy_discharge_field = Dot().set_opacity(0)
        self.add(dummy_discharge_field)
        self.wait(10)  # ⏱️ t = 6:46.50
        self.play(
            UpdateFromAlphaFunc(dummy_discharge_field, update_discharging_with_field_lines),
            run_time=3
        )  # ⏱️ t = 6:56.50
        self.remove(dummy_discharge_field)
        self.wait(1)  # ⏱️ t = 6:59.50
        
        # Charging animation with field lines becoming opaque again
        def update_charging_with_field_lines(mob, alpha):
            charge_alpha = exponential_charge(alpha)
            
            # Get current capacitance value
            current_c = self.capacitance_value.get_value()
            c_scaled = current_c / 1e-6  # Convert to scaled value (C = 0.5e-6 -> c_scaled = 0.5)
            
            # Current Q value (scaled for graph)
            current_q_graph = max_q_graph * charge_alpha
            
            # Calculate V using V = Q/C relationship
            # At Q = max_q_graph, V = max_q_graph / c_scaled
            # So at current Q, V = current_q_graph / c_scaled
            current_v_graph = current_q_graph / c_scaled if c_scaled > 0 else 0
            
            # Convert to actual charge and voltage values
            max_charge_actual = 3e-6
            # Calculate max voltage using current capacitance: V = Q/C
            max_voltage_actual = max_charge_actual / current_c if current_c > 0 else 0
            current_charge_actual = max_charge_actual * charge_alpha
            current_voltage_actual = current_charge_actual / current_c if current_c > 0 else 0
            
            # Update charge and voltage trackers
            self.charge_value.set_value(current_charge_actual)
            self.voltage_c_value.set_value(current_voltage_actual)
            
            # Update glowdot position
            current_point = vq_axes.coords_to_point(current_q_graph, current_v_graph)
            max_charge_dot.move_to(current_point)
            
            # Update area under graph
            new_area_points = [
                vq_axes.coords_to_point(0, 0),
                vq_axes.coords_to_point(current_q_graph, current_v_graph),
                vq_axes.coords_to_point(current_q_graph, 0),
            ]
            area_under_graph.set_points_as_corners(new_area_points)
            
            # Update capacitor plate colors
            for face in top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_red, charge_alpha))
            for face in bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_blue, charge_alpha))
            top_wire.set_color(interpolate_color(metallic_silver, vibrant_red, charge_alpha))
            bottom_wire.set_color(interpolate_color(metallic_silver, vibrant_blue, charge_alpha))
            
            # Update field lines opacity (fade back to fully opaque)
            field_line_opacity = charge_alpha
            for arrow in field_lines_3d:
                arrow.set_opacity(field_line_opacity)
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_opacity(field_line_opacity)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_opacity(field_line_opacity)
            
            # Update U label position and scale
            triangle_centroid = vq_axes.coords_to_point(
                (0 + current_q_graph + current_q_graph) / 3,
                (0 + current_v_graph + 0) / 3
            )
            area_size = 0.5 * abs(current_q_graph) * abs(current_v_graph)
            max_area_size = 0.5 * max_q_graph * max_v_graph
            scale_factor = np.clip(area_size / max_area_size, 0.0, 1.0) if max_area_size > 0 else 0.0
            
            if scale_factor > 0.05:
                u_area_label.move_to(triangle_centroid)
                target_scale = scale_factor
                if hasattr(u_area_label, '_current_scale'):
                    u_area_label.scale(1.0 / u_area_label._current_scale)
                u_area_label.scale(target_scale)
                u_area_label._current_scale = target_scale
                u_area_label.set_opacity(1.0)
            else:
                if hasattr(u_area_label, '_current_scale'):
                    u_area_label.scale(1.0 / u_area_label._current_scale)
                u_area_label.scale(0.01)
                u_area_label._current_scale = 0.01
                u_area_label.set_opacity(0.0)
        
        # Ensure we're at zero charge before charging
        self.charge_value.set_value(0.0)
        self.voltage_c_value.set_value(0.0)
        
        dummy_charge_field = Dot().set_opacity(0)
        self.add(dummy_charge_field)
        self.play(
            UpdateFromAlphaFunc(dummy_charge_field, update_charging_with_field_lines),
            run_time=3
        )  # ⏱️ t = 7:00.50
        self.remove(dummy_charge_field)
        
        # Ensure final values
        self.charge_value.set_value(3e-6)
        self.voltage_c_value.set_value(3.00)
        # Reset field lines to fully opaque
        for arrow in field_lines_3d:
            arrow.set_opacity(1.0)
            if hasattr(arrow, "shaft"):
                arrow.shaft.set_opacity(1.0)
            if hasattr(arrow, "cone"):
                arrow.cone.set_opacity(1.0)
        
        self.wait(3.0)  # ⏱️ t = 7:03.50
        
        # Fade back in the parallelogram briefly
        self.play(
            DrawMeshThenFill3D(volume_box),
            FadeIn(omega_label),
            run_time=1
        )  # ⏱️ t = 7:06.50
        self.wait(1.0)  # ⏱️ t = 7:07.50
        
        # Fade it back out again
        self.play(
            FadeOut(volume_box),
            FadeOut(omega_label),
            run_time=1
        )  # ⏱️ t = 7:08.50
        self.wait(2.5)  # ⏱️ t = 7:09.50
        
        # FlashAround C = eps0 A/d and E = V/d simultaneously
        self.play(
            FlashAround(cap_eq_parallel, color=YELLOW, stroke_width=5, run_time=1.0),
            FlashAround(e_eq_vd, color=YELLOW, stroke_width=5, run_time=1.0),
        )  # ⏱️ t = 7:12.00
        self.wait(6.0)  # ⏱️ t = 7:13.00
        
        # FlashAround U/Omega = ... equation and simultaneously highlight electric field lines
        # Use the same highlight functions as before
        highlight_anims_2 = []
        for arrow in field_lines_3d:
            highlight_anims_2.append(make_highlight_to_red(arrow))
            highlight_anims_2.append(make_highlight_to_yellow(arrow))
        
        self.play(
            FlashAround(u_over_omega, color=YELLOW, stroke_width=5, run_time=1.0),
            *highlight_anims_2,
        )  # ⏱️ t = 7:19.00
        self.wait(1.0)  # ⏱️ t = 7:20.00
        
        # Clean up the scene
        # Animate out the entire graph on the right hand side
        graph_elements = Group(
            vq_axes,
            vq_line,
            max_charge_dot,
            area_under_graph,
            u_area_label,
            q_label,
            v_label_axis,
            one_over_c_label
        )
        
        # Fade out voltage label, charge labels, capacitance label, timer and everything linked to it
        # Create copies of always_redraw objects, add them, remove updaters, then fade out copies
        v_label_copy = self.v_label_capacitor.copy()
        q_plus_copy = self.q_plus_label.copy()
        q_minus_copy = self.q_minus_label.copy()
        c_label_copy = c_label.copy()
        
        
        # Add copies to scene
        self.add(v_label_copy, q_plus_copy, q_minus_copy, c_label_copy)
        
        # Remove updater versions
        self.remove(self.v_label_capacitor, self.q_plus_label, self.q_minus_label, c_label)
        
        # Timer group (pause_symbol_5 and time_label are not updaters)
        labels_to_fade = Group(v_label_copy, q_plus_copy, q_minus_copy, c_label_copy)
        
        self.play(
            FadeOut(graph_elements),
            FadeOut(labels_to_fade),
            FadeOutByLetter(cap_eq_parallel),
            FadeOutByLetter(e_eq_vd),
            FadeOutByLetter(omega_eq),
            run_time=1
        )  # ⏱️ t = 7:21.00
        # self.wait(0.5)
        
        # FadeOutByLetter: C = eps A/d, E = V/d, and Omega = Ad equations
        # self.play(

        #     run_time=1
        # )
        # self.wait(0.5)
        
        # ReplacementTransform 'Parallel plate capacitor' heading to 'Generally:'
        heading_generally = TexText(r"\underline{Generally:}", font_size=32, color=WHITE)
        heading_generally.fix_in_frame()
        # Move to the target position first (shifted down)
        heading_generally.move_to(heading_parallel.get_center() + np.array([0, -0.75, 0]))
        
        # Shift up the U/Omega = ½ eps E^2 equation to lie below U = ½ QV equation
        # Find U = ½ QV equation (heading14)
        u_over_omega.generate_target()
        u_over_omega.target.next_to(heading14, DOWN, buff=0.3)
        
        self.play(
            ReplacementTransform(heading_parallel, heading_generally),
            MoveToTarget(u_over_omega),
            run_time=1
        )  # ⏱️ t = 7:22.00
        # self.wait(1.0)
        
        # Create translucent parallelogram around the top plate (similar to capacitor4)
        gaussian_margin = 0.4
        gaussian_width = plate_width + 2 * gaussian_margin
        gaussian_height = plate_height + 2 * gaussian_margin
        gaussian_depth = plate_thickness + 2 * gaussian_margin * 0.5  # Smaller vertical thickness (50% of margin)
        
        def create_gaussian_box_around_plate(width, height, depth, center_pos):
            box = Group()
            
            # Front face (facing positive y)
            def front_face(u, v):
                return np.array([u, depth/2, v])
            front = ParametricSurface(
                uv_func=front_face,
                u_range=(-width/2, width/2),
                v_range=(-height/2, height/2),
                resolution=(12, 12),
                color=WHITE
            )
            front.set_opacity(0.15)  # Lower opacity (was 0.3)
            front.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
            
            # Back face (facing negative y)
            def back_face(u, v):
                return np.array([u, -depth/2, v])
            back = ParametricSurface(
                uv_func=back_face,
                u_range=(-width/2, width/2),
                v_range=(-height/2, height/2),
                resolution=(12, 12),
                color=WHITE
            )
            back.set_opacity(0.15)  # Lower opacity (was 0.3)
            back.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
            
            # Left face
            def left_face(u, v):
                return np.array([-width/2, u, v])
            left = ParametricSurface(
                uv_func=left_face,
                u_range=(-depth/2, depth/2),
                v_range=(-height/2, height/2),
                resolution=(8, 12),
                color=WHITE
            )
            left.set_opacity(0.15)  # Lower opacity (was 0.3)
            left.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
            
            # Right face
            def right_face(u, v):
                return np.array([width/2, u, v])
            right = ParametricSurface(
                uv_func=right_face,
                u_range=(-depth/2, depth/2),
                v_range=(-height/2, height/2),
                resolution=(8, 12),
                color=WHITE
            )
            right.set_opacity(0.15)  # Lower opacity (was 0.3)
            right.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
            
            # Top face
            def top_face(u, v):
                return np.array([u, v, height/2])
            top = ParametricSurface(
                uv_func=top_face,
                u_range=(-width/2, width/2),
                v_range=(-depth/2, depth/2),
                resolution=(12, 8),
                color=WHITE
            )
            top.set_opacity(0.15)  # Lower opacity (was 0.3)
            top.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
            
            # Bottom face
            def bottom_face(u, v):
                return np.array([u, v, -height/2])
            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width/2, width/2),
                v_range=(-depth/2, depth/2),
                resolution=(12, 8),
                color=WHITE
            )
            bottom.set_opacity(0.15)  # Lower opacity (was 0.3)
            bottom.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
            
            box.add(front, back, left, right, top, bottom)
            box.move_to(center_pos)
            
            # Add gridlines to each face
            box_mesh = Group()
            for face in box.submobjects:
                try:
                    mesh_grid = add_surface_grid(
                        face,
                        grid_resolution=(6, 6),
                        grid_color="#C0C0C0",
                        grid_opacity=0.8,
                        grid_stroke_width=0.3,
                        normal_nudge=1e-2,
                    )
                    box_mesh.add(mesh_grid)
                except Exception:
                    pass
            
            return box, box_mesh
        
        # Center the Gaussian surface at the top plate position
        top_plate_center = capacitor_3d_center_new + np.array([0, plate_separation/2, 0])
        gaussian_box_plate, gaussian_box_mesh = create_gaussian_box_around_plate(gaussian_width, gaussian_height, gaussian_depth, top_plate_center)
        
        self.play(
            DrawMeshThenFill3D(gaussian_box_plate),
            FadeIn(gaussian_box_mesh),
            run_time=1.0
        )  # ⏱️ t = 7:23.00
        self.wait(0.5)  # ⏱️ t = 7:24.00
        
        # Write Gauss law equation below the "Generally:" heading
        gauss_law_eq = Tex(r"Q = \varepsilon \oint_S \vec{E} \cdot d\vec{A}", font_size=32, color=WHITE)
        gauss_law_eq.fix_in_frame()
        gauss_law_eq.next_to(heading_generally, DOWN, buff=0.4)
        gauss_law_eq.set_color_by_tex("Q", vibrant_red)
        gauss_law_eq[8:11].set_color(GREY_B)
        gauss_law_eq.set_color_by_tex(r"\vec{E}", YELLOW)
        
        prev_lecture_text = TexText(r"(Previous lecture)", font_size=24, color=WHITE)
        prev_lecture_text.fix_in_frame()
        prev_lecture_text.next_to(gauss_law_eq, DOWN, buff=0.2)
        
        self.play(
            FadeInByLetter(gauss_law_eq),
            FadeInByLetter(prev_lecture_text),
            run_time=1
        )  # ⏱️ t = 7:24.50
        self.wait(0.5)  # ⏱️ t = 7:25.50
        
        # Fade out the parallelogram and (previous lecture) text
        self.play(
            FadeMeshThenUnDraw3D(gaussian_box_plate),
            FadeOut(gaussian_box_mesh),
            FadeOutByLetter(prev_lecture_text),
            run_time=1.0
        )  # ⏱️ t = 7:26.00
        self.wait(0.5)  # ⏱️ t = 7:27.00
        
        # Draw an arrow to the right of where the parallelogram will be, pointing down from top plate to bottom plate, labeling it \ell
        # Note: We don't fade in the volume parallelogram here - it will appear later
        # Arrow should point along y-axis (from top plate to bottom plate), not into the screen
        # Top of gap: y = plate_separation/2 - plate_thickness/2
        # Bottom of gap: y = -plate_separation/2 + plate_thickness/2
        arrow_start = parallelogram_center + np.array([parallelogram_width/2 + 0.5, plate_separation/2 - plate_thickness/2, 0])
        arrow_end = parallelogram_center + np.array([parallelogram_width/2 + 0.5, -plate_separation/2 + plate_thickness/2, 0])
        
        ell_arrow = Arrow3D(
            start=arrow_start,
            end=arrow_end,
            thickness=0.06,
            height=0.18,
            base_radius=0.07,
            color=gold_color
        ).set_color(gold_color)
        
        ell_label = Tex(r"\ell", font_size=32, color=gold_color).set_color(gold_color)
        ell_label.fix_in_frame()
        ell_label.move_to(parallelogram_center + np.array([parallelogram_width/2 + 0.8, 0, 0]))
        
        self.play(
            DrawMeshThenFill3D(ell_arrow),
            FadeIn(ell_label),
            run_time=1.0
        )  # ⏱️ t = 7:27.50
        # self.wait(0.5)
        
        # Write V = \int E d\ell below the Gauss law equation, with caption (lecture 4) to the right
        v_int_edl = Tex(r"V = \int \vec{E} \cdot d\vec{\ell}", font_size=32, color=WHITE)
        v_int_edl.fix_in_frame()
        v_int_edl.next_to(gauss_law_eq, DOWN, buff=0.4)
        v_int_edl.set_color_by_tex("V", teal_color)
        v_int_edl.set_color_by_tex(r"\vec{E}", YELLOW)
        v_int_edl[6:9].set_color(gold_color)
        
        lecture4_text = TexText(r"(Lecture 4: Potential)", font_size=24, color=WHITE)
        lecture4_text.fix_in_frame()
        lecture4_text.next_to(v_int_edl, RIGHT, buff=0.5)
        
        self.play(
            FadeInByLetter(v_int_edl),
            FadeInByLetter(lecture4_text),
            run_time=1
        )  # ⏱️ t = 7:28.50
        self.wait(0.5)  # ⏱️ t = 7:29.50
        
        # FadeOutByLetter the (lecture 4) text
        self.play(FadeOutByLetter(lecture4_text), run_time=1.0)  # ⏱️ t = 7:30.00
        self.wait(2.0)  # ⏱️ t = 7:31.00
        
        # Make a copy of U = ½ QV equation and move it to sit centrally below the 3D capacitor
        u_qv_copy = heading14.copy()
        u_qv_copy.generate_target()
        u_qv_copy.target.move_to(capacitor_3d_center_new + np.array([0, -1.85, 0]))  # Closer to capacitor (was -2.5)
        
        self.play(MoveToTarget(u_qv_copy), run_time=1.0)  # ⏱️ t = 7:33.00
        self.wait(2)  # ⏱️ t = 7:34.00
        
        # FlashAround the Gauss law equation and Q symbol in the U=1/2QV equation
        q_in_u_qv = u_qv_copy.get_parts_by_tex("Q")
        
        flash_anims = [FlashAround(gauss_law_eq, color=YELLOW, stroke_width=5, run_time=1.0)]
        if len(q_in_u_qv) > 0:
            flash_anims.append(FlashAround(q_in_u_qv, color=YELLOW, stroke_width=5, run_time=1.0))
        
        self.play(*flash_anims)  # ⏱️ t = 7:36.00
        self.wait(0.5)  # ⏱️ t = 7:37.00
        
        # ReplacementTransform the copy to show U = ½ (eps \oint E dA) V
        u_eps_oint_edav = Tex(r"U = \frac{1}{2} \left(\varepsilon \oint_S \vec{E} \cdot d\vec{A}\right) V", font_size=32, color=WHITE)
        u_eps_oint_edav.fix_in_frame()
        u_eps_oint_edav.move_to(u_qv_copy.get_center())
        u_eps_oint_edav[0].set_color(purple_color)  # U
        # u_eps_oint_edav.set_color_by_tex(r"\varepsilon_0", GREY_B)
        u_eps_oint_edav.set_color_by_tex(r"\vec{E}", YELLOW)
        u_eps_oint_edav.set_color_by_tex("V", teal_color)
        u_eps_oint_edav[12:15].set_color(GREY_B)
        
        self.play(ReplacementTransform(u_qv_copy, u_eps_oint_edav), run_time=1)  # ⏱️ t = 7:37.50
        self.wait(1)  # ⏱️ t = 7:38.50
        
        # FlashAround V in the new equation and V = \int E d\ell equation
        v_in_u = u_eps_oint_edav.get_parts_by_tex("V")
        
        flash_anims_v = [FlashAround(v_int_edl, color=YELLOW, stroke_width=5, run_time=1.0)]
        if len(v_in_u) > 0:
            flash_anims_v.append(FlashAround(v_in_u, color=YELLOW, stroke_width=5, run_time=1.0))
        
        self.play(*flash_anims_v)  # ⏱️ t = 7:39.50
        self.wait(0.5)  # ⏱️ t = 7:40.50
        
        # ReplacementTransform to show U = ½ eps \oint E dA \int E d\ell
        u_eps_oint_edl = Tex(r"U = \frac{1}{2} \varepsilon \oint_S \vec{E} \cdot d\vec{A} \int \vec{E} \cdot d\vec{\ell}", font_size=32, color=WHITE)
        u_eps_oint_edl.fix_in_frame()
        u_eps_oint_edl.move_to(u_eps_oint_edav.get_center())
        u_eps_oint_edl[0].set_color(purple_color)  # U
        # u_eps_oint_edl.set_color_by_tex(r"\varepsilon_0", GREY_B)
        u_eps_oint_edl.set_color_by_tex(r"\vec{E}", YELLOW)#.set_color(YELLOW)
        u_eps_oint_edl.set_color_by_tex(r"\ell", gold_color)#.set_color(gold_color)
        u_eps_oint_edl[11:14].set_color(GREY_B)
        u_eps_oint_edl[18:21].set_color(gold_color)

        self.play(ReplacementTransform(u_eps_oint_edav, u_eps_oint_edl), run_time=1)  # ⏱️ t = 7:41.00
        self.wait(5.5)  # ⏱️ t = 7:42.00
        
        # Fade in a rotated parenthesis } below the two integrals within this new U equation
        # Find the position below the integrals
        integral_brace = Tex(r"\}", font_size=240, color=WHITE)
        integral_brace.fix_in_frame()
        # Position it below the integrals in the equation
        integral_brace.move_to(u_eps_oint_edl.get_center() + np.array([0, -0.8, 0]))
        integral_brace.rotate(-PI/2)  # Rotate to be horizontal
        integral_brace.shift(0.6*RIGHT+0.05*DOWN)
        self.play(DrawBorderThenFill(integral_brace), run_time=1)  # ⏱️ t = 7:47.50
        self.wait(0.5)  # ⏱️ t = 7:48.50
        
        # Write triple \int\int\int E d\Omega below the parenthesis
        triple_int_eq = Tex(r"\iiint |\vec{E}|^2 \cdot d\Omega", font_size=32, color=WHITE)
        triple_int_eq.fix_in_frame()
        triple_int_eq.next_to(integral_brace, DOWN, buff=0.15)
        triple_int_eq.set_color_by_tex(r"\vec{E}", YELLOW)
        triple_int_eq[1:5].set_color(YELLOW)
        # triple_int_eq.set_color_by_tex(r"\Omega", TEAL)
        
        self.play(FadeInByLetter(triple_int_eq), run_time=1.0)  # ⏱️ t = 7:49.00
        self.wait(5)  # ⏱️ t = 7:50.00
        
        # FlashAround E in this integral, simultaneously highlighting the field lines
        e_in_triple = triple_int_eq.get_parts_by_tex(r"\vec{E}")
        
        highlight_anims_e = []
        for arrow in field_lines_3d:
            highlight_anims_e.append(make_highlight_to_red(arrow))
            highlight_anims_e.append(make_highlight_to_yellow(arrow))
        
        flash_anims_e = []
        if len(e_in_triple) > 0:
            flash_anims_e.append(FlashAround(e_in_triple, color=YELLOW, stroke_width=5, run_time=1.0))
        

        self.play(
            *flash_anims_e,
            *highlight_anims_e, run_time=1
        )  # ⏱️ t = 7:55.00
        self.wait(0.5)  # ⏱️ t = 7:56.00
        
        # FlashAround d\Omega in this equation, and simultaneously fade in then fade out the \Omega parallelogram
        domega_in_triple = triple_int_eq.get_parts_by_tex(r"\Omega")
        
        self.play(
            FlashAround(domega_in_triple, color=YELLOW, stroke_width=5),
            DrawMeshThenFill3D(volume_box),
            FadeIn(omega_label),
            run_time=1
        )  # ⏱️ t = 7:56.50
        self.wait(0.5)  # ⏱️ t = 7:57.50
        self.play(
            FadeOut(volume_box),
            FadeOut(omega_label),
            run_time=1
        )  # ⏱️ t = 7:58.00
        self.wait(5.5)  # ⏱️ t = 7:59.00
        
        # Fade in a \Rightarrow to the right of the parenthesis
        right_arrow = Tex(r"\Rightarrow", font_size=36, color=WHITE)
        right_arrow.fix_in_frame()
        right_arrow.next_to(integral_brace, RIGHT, buff=0.3)
        
        # Write "Not completely rigorous" to the right of the arrow
        not_rigorous_text = TexText(r"Not completely rigorous", font_size=28, color=WHITE)
        not_rigorous_text.fix_in_frame()
        not_rigorous_text.next_to(right_arrow, RIGHT, buff=0.3)
        
        self.play(
            FadeIn(right_arrow),
            FadeInByLetter(not_rigorous_text),
            run_time=1.0
        )  # ⏱️ t = 8:04.50
        self.wait(3)  # ⏱️ t = 8:05.50
        self.play(FlashAround(u_eps_oint_edl[11:14]),run_time=0.75)  # ⏱️ t = 8:08.50
        self.play(FlashAround(u_eps_oint_edl[18:21]),run_time=0.75)  # ⏱️ t = 8:09.25
        self.wait(2)  # ⏱️ t = 8:10.00
        self.play(FlashAround(domega_in_triple),run_time=0.5)  # ⏱️ t = 8:12.00

        # Do an \Uparrow above the "Not completely rigorous" text
        up_arrow = Tex(r"\Uparrow", font_size=48, color=WHITE)
        up_arrow.fix_in_frame()
        up_arrow.next_to(not_rigorous_text, UP, buff=0.3)
        self.wait(2)  # ⏱️ t = 8:12.50
        self.play(FadeIn(up_arrow), run_time=1)  # ⏱️ t = 8:14.50
        self.wait(0.5)  # ⏱️ t = 8:15.50
        
        # Draw a large rectangle to the right of the capacitor
        # Position it above the up_arrow
        rect_width = 8
        rect_height = 5
        rect_center = capacitor_3d_center_new + np.array([4.5, 1.5, 0])
        
        large_rectangle = Rectangle(
            width=rect_width,
            height=rect_height,
            color=WHITE,
            stroke_width=3,
            fill_opacity=0.95,
            fill_color='#111111'
        )
        large_rectangle.fix_in_frame()
        large_rectangle.next_to(up_arrow,UP,buff=0.4).shift(1.5*LEFT)
        
        # Create citation text above the rectangle
        citation_text = TexText(r"`Electric Field Energy in a Dielectric', Likharev, phys.libretexts.org", font_size=24, color=WHITE)
        citation_text.fix_in_frame()
        citation_text.next_to(large_rectangle, UP, buff=0.1)
        
        self.play(DrawBorderThenFill(large_rectangle), run_time=1.0)  # ⏱️ t = 8:16.00
        self.play(FadeInByLetter(citation_text), run_time=1)  # ⏱️ t = 8:17.00
        self.wait(11.5)  # Long pause  # ⏱️ t = 8:18.00
        
        # After a long pause, fade out all these elements
        self.play(
            FadeOut(large_rectangle),
            FadeOutByLetter(citation_text),
            FadeOut(up_arrow),
            FadeOut(not_rigorous_text),
            FadeOut(right_arrow),
            FadeOut(integral_brace),
            FadeOutByLetter(triple_int_eq),
            run_time=1.5
        )  # ⏱️ t = 8:29.50
        self.wait(2.5)  # ⏱️ t = 8:31.00
        
        # ReplacementTransform the U = eps \oint E dot dA \int E dot d\ell equation to show U = ½ eps \iiint E dot E d\Omega
        u_eps_triple_int = Tex(r"U = \frac{1}{2} \varepsilon \iiint |\vec{E}|^2 \, d\Omega", font_size=32, color=WHITE)
        u_eps_triple_int.fix_in_frame()
        u_eps_triple_int.move_to(u_eps_oint_edl.get_center())
        u_eps_triple_int[0].set_color(purple_color)  # U
        u_eps_triple_int.set_color_by_tex(r"\vec{E}", YELLOW)
        u_eps_triple_int[7:11].set_color(YELLOW)
        
        self.play(ReplacementTransform(u_eps_oint_edl, u_eps_triple_int), run_time=1.5)  # ⏱️ t = 8:33.50
        self.wait(0.5)  # ⏱️ t = 8:35.00
        
        # FadeOutByLetter the Gauss law equation and V = \int E d\ell equation
        self.play(
            FadeOutByLetter(gauss_law_eq),
            FadeOutByLetter(v_int_edl),
            run_time=1
        )  # ⏱️ t = 8:35.50
        # self.wait(0.5)
        
        # Move the equation U = ½ eps \iiint E dot d\Omega to lie below the Generally heading
        u_eps_triple_int.generate_target()
        u_eps_triple_int.target.next_to(heading_generally, DOWN, buff=0.4)
        
        self.play(MoveToTarget(u_eps_triple_int), run_time=1.0)  # ⏱️ t = 8:36.50
        # self.wait(0.5)
        
        # Do a flasharound of the generally heading and the equation below it (in one flasharound)
        generally_group = VGroup(heading_generally, u_eps_triple_int)
        self.play(
            FlashAround(generally_group, color=YELLOW, stroke_width=5, run_time=1.0)
        )  # ⏱️ t = 8:37.50
        # self.wait(0.5)
        
        # Write below that: "True for ANY \vec{E} field"
        true_any_e_text = TexText(r"True for ANY $\vec{E}$ field", font_size=28, color=WHITE)
        true_any_e_text.fix_in_frame()
        true_any_e_text.next_to(u_eps_triple_int, DOWN, buff=0.3)
        true_any_e_text.set_color_by_tex(r"\vec{E}", YELLOW)
        
        self.play(FadeInByLetter(true_any_e_text), run_time=1.0)  # ⏱️ t = 8:38.50
        self.wait(2.0)  # ⏱️ t = 8:39.50
        
        # FadeInByLetter the heading "Applied to parallel plate capacitor:" to the right of the capacitor
        applied_heading = TexText(r"Applied to parallel plate capacitor:", font_size=32, color=WHITE)
        applied_heading.fix_in_frame()
        applied_heading.move_to(capacitor_3d_center_new + np.array([4.5, 2.0, 0]))
        
        self.play(FadeInByLetter(applied_heading), run_time=1.0)  # ⏱️ t = 8:41.50
        self.wait(0.5)  # ⏱️ t = 8:42.50
        
        # Make a copy of the U = ½ eps \iiint E dot d\Omega equation, and move it to lie below this heading
        u_eps_triple_int_copy = u_eps_triple_int.copy()
        u_eps_triple_int_copy.generate_target()
        u_eps_triple_int_copy.target.next_to(applied_heading, DOWN, buff=0.4)
        
        self.play(MoveToTarget(u_eps_triple_int_copy), run_time=1.0)  # ⏱️ t = 8:43.00
        self.wait(2.5)  # ⏱️ t = 8:44.00
        
        # Write below this, "|\vec{E}| is constant, so:"
        e_constant_text = TexText(r"$|\vec{E}|$ is constant, so:", font_size=28, color=WHITE)
        e_constant_text.fix_in_frame()
        e_constant_text.next_to(u_eps_triple_int_copy, DOWN, buff=0.3)
        e_constant_text.set_color_by_tex(r"\vec{E}", YELLOW)
        e_constant_text[0:4].set_color(YELLOW)
        
        self.play(FadeInByLetter(e_constant_text), run_time=1.0)  # ⏱️ t = 8:46.50
        self.wait(3.5)  # ⏱️ t = 8:47.50
        
        # Then below that write U = ½ eps |\vec{E}|^2 \int d\Omega
        u_eps_e2_int_domega = Tex(r"U = \frac{1}{2} \varepsilon |\vec{E}|^2 \iiint d\Omega", font_size=32, color=WHITE)
        u_eps_e2_int_domega.fix_in_frame()
        u_eps_e2_int_domega.next_to(e_constant_text, DOWN, buff=0.3)
        u_eps_e2_int_domega[0].set_color(purple_color)  # U
        u_eps_e2_int_domega[6:10].set_color(YELLOW)  # U
        u_eps_e2_int_domega.set_color_by_tex(r"\vec{E}", YELLOW)
        
        self.play(FadeInByLetter(u_eps_e2_int_domega), run_time=1.0)  # ⏱️ t = 8:51.00
        self.wait(2.5)  # ⏱️ t = 8:52.00
        
        # Do a flasharound of the \int d\Omega part of the above equation, and simultaneously fade in then fade out the \Omega parallelogram
        int_domega_parts = u_eps_e2_int_domega.get_parts_by_tex(r"\int d\Omega")
        
        self.play(
            FlashAround(int_domega_parts, color=YELLOW, stroke_width=5),
            DrawMeshThenFill3D(volume_box),
            FadeIn(omega_label),
            run_time=1
        )  # ⏱️ t = 8:54.50
        self.wait(0.5)  # ⏱️ t = 8:55.50
        self.play(
            FadeOut(volume_box),
            FadeOut(omega_label),
            run_time=1
        )  # ⏱️ t = 8:56.00
        self.wait(0.5)  # ⏱️ t = 8:57.00
        
        # Then write U = ½ eps |\vec{E}|^2 \Omega below the equation
        u_eps_e2_omega = Tex(r"U = \frac{1}{2} \varepsilon |\vec{E}|^2 \Omega", font_size=32, color=WHITE)
        u_eps_e2_omega.fix_in_frame()
        u_eps_e2_omega.next_to(u_eps_e2_int_domega, DOWN, buff=0.3)
        u_eps_e2_omega[0].set_color(purple_color)  # U
        u_eps_e2_omega[6:10].set_color(YELLOW)
        u_eps_e2_omega.set_color_by_tex(r"\vec{E}", YELLOW)
        
        self.play(FadeInByLetter(u_eps_e2_omega), run_time=1.0)  # ⏱️ t = 8:57.50
        self.wait(1)  # ⏱️ t = 8:58.50
        
        # Do a flasharound of this equation, and the equation on the left hand side of the screen saying U/\Omega = ½ eps E^2
        self.play(
            FlashAround(u_eps_e2_omega, color=YELLOW, stroke_width=5, run_time=1.0),
            FlashAround(u_over_omega, color=YELLOW, stroke_width=5, run_time=1.0),
        )  # ⏱️ t = 8:59.50
        self.wait(1.0)  # ⏱️ t = 9:00.50
        
        # FadeOutByLetter all equations onscreen besides u_eps_e2_omega
        equations_to_fade = VGroup(
            heading_energy,  # "Capacitor energy equations:" heading
            equations_group,  # The three energy equations (heading10, heading12, heading14)
            heading_generally,
            u_eps_triple_int,
            true_any_e_text,
            applied_heading,
            u_eps_triple_int_copy,
            e_constant_text,
            u_eps_e2_int_domega,
            u_over_omega,
            ell_label,  # \ell label
        )
        
        self.play(
            FadeOutByLetter(equations_to_fade),
            FadeMeshThenUnDraw3D(ell_arrow),  # \ell arrow (3D)
            run_time=2
        )  # ⏱️ t = 9:01.50
        self.wait(0.5)  # ⏱️ t = 9:03.50
        
        # Enlarge and move u_eps_e2_omega below the capacitor plates
        u_eps_e2_omega.generate_target()
        u_eps_e2_omega.target.scale(1.25)  # Enlarge
        u_eps_e2_omega.target.move_to(capacitor_3d_center_new + np.array([0, -2.5, 0]))  # Below capacitor
        
        # Add subtitle "Parallel plate capacitor" above it
        parallel_plate_subtitle = TexText(r"Parallel plate capacitor", font_size=28, color=WHITE)
        parallel_plate_subtitle.fix_in_frame()
        parallel_plate_subtitle.next_to(u_eps_e2_omega.target, UP, buff=0.3)
        
        self.play(
            MoveToTarget(u_eps_e2_omega),
            FadeInByLetter(parallel_plate_subtitle),
            run_time=1.5
        )  # ⏱️ t = 9:04.00
        self.wait(0.5)  # ⏱️ t = 9:05.50
        
        # Fade back in the V-Q graph to the left of the capacitor and up
        # Graph dimensions
        graph_width = 3.0
        graph_height = 2.5
        graph_origin = capacitor_3d_center_new + np.array([-4.5, 2.0, 0])  # Left and up from capacitor
        
        # Create axes
        vq_axes_2 = Axes(
            x_range=[0, 3.5, 3.5],
            y_range=[0, 3.5, 3.5],
            width=graph_width,
            height=graph_height,
            x_axis_config={"include_tip": True},
            y_axis_config={"include_tip": True},
        )
        vq_axes_2.fix_in_frame()
        vq_axes_2.move_to(graph_origin)
        
        # Add axis labels
        q_label_2 = Tex("Q", font_size=28, color=WHITE)
        q_label_2.fix_in_frame()
        q_label_2.next_to(vq_axes_2.get_x_axis().get_end(), DOWN, buff=0.2)
        q_label_2.set_color(vibrant_red)
        
        v_label_axis_2 = Tex("V", font_size=28, color=WHITE)
        v_label_axis_2.fix_in_frame()
        v_label_axis_2.next_to(vq_axes_2.get_y_axis().get_end(), LEFT, buff=0.2)
        v_label_axis_2.set_color(teal_color)
        
        # Draw line V = Q/C
        max_q_graph = 3.0
        max_v_graph = 3.0
        line_start_2 = vq_axes_2.coords_to_point(0, 0)
        line_end_2 = vq_axes_2.coords_to_point(max_q_graph, max_v_graph)
        
        vq_line_2 = Line(
            start=line_start_2,
            end=line_end_2,
            color=YELLOW,
            stroke_width=3
        )
        vq_line_2.fix_in_frame()
        
        # Glowdot at max charge
        max_charge_dot_2 = GlowDot(
            center=line_end_2,
            radius=0.15,
            color=WHITE,
            glow_factor=2.5
        )
        max_charge_dot_2.fix_in_frame()
        
        # Area under graph
        area_points_2 = [
            vq_axes_2.coords_to_point(0, 0),
            vq_axes_2.coords_to_point(max_q_graph, max_v_graph),
            vq_axes_2.coords_to_point(max_q_graph, 0),
        ]
        
        area_under_graph_2 = Polygon(
            *area_points_2,
            color=TEAL,
            fill_opacity=0.4,
            stroke_width=0
        )
        area_under_graph_2.set_color_by_gradient(BLUE, PURPLE)
        area_under_graph_2.fix_in_frame()
        
        # U label on graph
        triangle_centroid_2 = vq_axes_2.coords_to_point(
            (0 + max_q_graph + max_q_graph) / 3,
            (0 + max_v_graph + 0) / 3
        )
        u_area_label_2 = Tex("U", font_size=48, color=WHITE)
        u_area_label_2.fix_in_frame()
        u_area_label_2.move_to(triangle_centroid_2)
        u_area_label_2.set_color(WHITE)
        u_area_label_2._current_scale = 1.0
        

        # self.wait(0.5)
        
        # Recreate updaters for voltage and charge labels
        # Voltage label between plates
        self.v_label_position = capacitor_3d_center_new + np.array([-1.5, 1.05, 0])
        self.voltage_c_value = ValueTracker(3.00)  # Start at fully charged
        
        self.v_label_capacitor = always_redraw(lambda: Tex(
            f"V = {self.voltage_c_value.get_value():.2f} \\text{{ V}}",
            font_size=32
        ).set_color(TEAL).move_to(self.v_label_position))
        self.v_label_capacitor.fix_in_frame()
        
        # Charge labels
        top_plate_pos = capacitor_3d_center_new + np.array([0, plate_separation/2, 0])
        bottom_plate_pos = capacitor_3d_center_new + np.array([0, -plate_separation/2, 0])
        
        self.charge_value = ValueTracker(3e-6)  # Start at fully charged
        
        def format_charge(value):
            coeff_in_micro = value * 1e6
            coeff_rounded = round(coeff_in_micro, 2)
            if abs(coeff_rounded - 3.0) < 0.01:
                return "3.00"
            else:
                return f"{coeff_rounded:.2f}"
        
        self.q_plus_label = always_redraw(lambda: Tex(
            f"+Q = {format_charge(self.charge_value.get_value())} \\times 10^{{-6}} \\text{{ C}}",
            font_size=28
        ).set_color(vibrant_red).move_to(top_plate_pos + np.array([1.5, 0.5, 0])))
        self.q_plus_label.fix_in_frame()
        
        self.q_minus_label = always_redraw(lambda: Tex(
            f"-Q = -{format_charge(self.charge_value.get_value())} \\times 10^{{-6}} \\text{{ C}}",
            font_size=28
        ).set_color(vibrant_blue).move_to(bottom_plate_pos + np.array([1.5, -0.5, 0])))
        self.q_minus_label.fix_in_frame()
        
        # Ensure plates are fully charged initially
        for face in top_plate:
            if hasattr(face, 'set_color'):
                face.set_color(vibrant_red)
        for face in bottom_plate:
            if hasattr(face, 'set_color'):
                face.set_color(vibrant_blue)
        top_wire.set_color(vibrant_red)
        bottom_wire.set_color(vibrant_blue)
        
        # Fade in initial copies of the updaters, then replace with updater versions
        v_label_initial_2 = Tex(
            f"V = {self.voltage_c_value.get_value():.2f} \\text{{ V}}",
            font_size=32
        ).set_color(TEAL).move_to(self.v_label_position)
        v_label_initial_2.fix_in_frame()
        
        q_plus_initial_2 = Tex(
            f"+Q = {format_charge(self.charge_value.get_value())} \\times 10^{{-6}} \\text{{ C}}",
            font_size=28
        ).set_color(vibrant_red).move_to(top_plate_pos + np.array([1.5, 0.5, 0]))
        q_plus_initial_2.fix_in_frame()
        
        q_minus_initial_2 = Tex(
            f"-Q = -{format_charge(self.charge_value.get_value())} \\times 10^{{-6}} \\text{{ C}}",
            font_size=28
        ).set_color(vibrant_blue).move_to(bottom_plate_pos + np.array([1.5, -0.5, 0]))
        q_minus_initial_2.fix_in_frame()
        
        self.play(
            DrawBorderThenFill(vq_axes_2),
            FadeIn(q_label_2),
            FadeIn(v_label_axis_2),
            DrawBorderThenFill(vq_line_2),
            FadeIn(max_charge_dot_2),
            FadeIn(area_under_graph_2),
            FadeIn(u_area_label_2),
            FadeInByLetter(v_label_initial_2),
            FadeInByLetter(q_plus_initial_2),
            FadeInByLetter(q_minus_initial_2),
            run_time=1
        )  # ⏱️ t = 9:06.00

        # self.play(
        #     FadeInByLetter(v_label_initial_2),
        #     FadeInByLetter(q_plus_initial_2),
        #     FadeInByLetter(q_minus_initial_2),
        #     run_time=1
        # )
        
        # Replace with updating versions
        self.add(self.v_label_capacitor, self.q_plus_label, self.q_minus_label)
        self.remove(v_label_initial_2, q_plus_initial_2, q_minus_initial_2)
        
        # self.wait(0.5)
        
        # Create second graph below V-Q graph: U vs |E|
        # For parallel plate: E = V/d, and U = ½ ε₀ E² Ω
        # So U is proportional to E² (quadratic)
        ue_graph_width = 3.0
        ue_graph_height = 2.5
        ue_graph_origin = vq_axes_2.get_center() + np.array([0, -3.5, 0])  # Below V-Q graph
        
        ue_axes = Axes(
            x_range=[0, 3.5, 3.5],
            y_range=[0, 4.5, 4.5],  # U can go up to ~4.5 (scaled)
            width=ue_graph_width,
            height=ue_graph_height,
            x_axis_config={"include_tip": True},
            y_axis_config={"include_tip": True},
        )
        ue_axes.fix_in_frame()
        ue_axes.move_to(ue_graph_origin)
        
        # Axis labels
        e_label_axis = Tex(r"|\vec{E}|", font_size=28, color=WHITE)
        e_label_axis.fix_in_frame()
        e_label_axis.next_to(ue_axes.get_x_axis().get_end(), DOWN, buff=0.2)
        e_label_axis.set_color(YELLOW)
        
        u_label_axis = Tex("U", font_size=28, color=WHITE)
        u_label_axis.fix_in_frame()
        u_label_axis.next_to(ue_axes.get_y_axis().get_end(), LEFT, buff=0.2)
        u_label_axis.set_color(purple_color)
        
        # Quadratic curve: U = k * E², where k is a constant
        # At max E (3.0 scaled), U = 4.5 (scaled)
        # So k = 4.5 / 9.0 = 0.5
        max_e_graph = 3.0
        max_u_graph = 4.5
        
        def ue_curve_func(e):
            # U = 0.5 * E² (scaled)
            return 0.5 * e * e
        
        ue_curve = ue_axes.get_graph(
            ue_curve_func,
            x_range=[0, max_e_graph],
            color=YELLOW,
            stroke_width=3
        )
        ue_curve.fix_in_frame()
        
        # Glowdot on curve (initially at max)
        max_e_point = ue_axes.coords_to_point(max_e_graph, max_u_graph)
        ue_glowdot = GlowDot(
            center=max_e_point,
            radius=0.15,
            color=WHITE,
            glow_factor=2.5
        )
        ue_glowdot.fix_in_frame()
        
        self.play(
            DrawBorderThenFill(ue_axes),
            FadeIn(e_label_axis),
            FadeIn(u_label_axis),
            DrawBorderThenFill(ue_curve),
            FadeIn(ue_glowdot),
            run_time=1
        )  # ⏱️ t = 9:07.00
        self.wait(0.5)  # ⏱️ t = 9:08.00
        
        # Discharging process - update all elements
        def update_discharging_all(mob, alpha):
            decay_alpha = exponential_decay(alpha)
            
            # Update charge and voltage
            max_charge_actual = 3e-6
            max_voltage_actual = 3.00
            current_charge_actual = max_charge_actual * decay_alpha
            current_voltage_actual = max_voltage_actual * decay_alpha
            
            self.charge_value.set_value(current_charge_actual)
            self.voltage_c_value.set_value(current_voltage_actual)
            
            # Update V-Q graph
            current_q_graph = max_q_graph * decay_alpha
            current_v_graph = max_v_graph * decay_alpha
            current_point_vq = vq_axes_2.coords_to_point(current_q_graph, current_v_graph)
            max_charge_dot_2.move_to(current_point_vq)
            
            new_area_points = [
                vq_axes_2.coords_to_point(0, 0),
                vq_axes_2.coords_to_point(current_q_graph, current_v_graph),
                vq_axes_2.coords_to_point(current_q_graph, 0),
            ]
            area_under_graph_2.set_points_as_corners(new_area_points)
            
            # Update U label on V-Q graph
            triangle_centroid = vq_axes_2.coords_to_point(
                (0 + current_q_graph + current_q_graph) / 3,
                (0 + current_v_graph + 0) / 3
            )
            area_size = 0.5 * abs(current_q_graph) * abs(current_v_graph)
            max_area_size = 0.5 * max_q_graph * max_v_graph
            scale_factor = np.clip(area_size / max_area_size, 0.0, 1.0) if max_area_size > 0 else 0.0
            
            if scale_factor > 0.05:
                u_area_label_2.move_to(triangle_centroid)
                target_scale = scale_factor
                if hasattr(u_area_label_2, '_current_scale'):
                    u_area_label_2.scale(1.0 / u_area_label_2._current_scale)
                u_area_label_2.scale(target_scale)
                u_area_label_2._current_scale = target_scale
                u_area_label_2.set_opacity(1.0)
            else:
                if hasattr(u_area_label_2, '_current_scale'):
                    u_area_label_2.scale(1.0 / u_area_label_2._current_scale)
                u_area_label_2.scale(0.01)
                u_area_label_2._current_scale = 0.01
                u_area_label_2.set_opacity(0.0)
            
            # Update capacitor plate colors
            for face in top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_red, decay_alpha))
            for face in bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_blue, decay_alpha))
            top_wire.set_color(interpolate_color(metallic_silver, vibrant_red, decay_alpha))
            bottom_wire.set_color(interpolate_color(metallic_silver, vibrant_blue, decay_alpha))
            
            # Update field lines opacity
            for arrow in field_lines_3d:
                arrow.set_opacity(decay_alpha)
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_opacity(decay_alpha)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_opacity(decay_alpha)
            
            # Update U-E graph
            # E = V/d, so E scales with V
            # At max: E = 3.0 (scaled), U = 4.5 (scaled)
            current_e_graph = max_e_graph * decay_alpha
            current_u_graph = ue_curve_func(current_e_graph)
            current_point_ue = ue_axes.coords_to_point(current_e_graph, current_u_graph)
            ue_glowdot.move_to(current_point_ue)
        
        dummy_discharge_all = Dot().set_opacity(0)
        self.add(dummy_discharge_all)
        self.play(
            UpdateFromAlphaFunc(dummy_discharge_all, update_discharging_all),
            run_time=3
        )  # ⏱️ t = 9:08.50
        self.remove(dummy_discharge_all)
        self.wait(1)  # ⏱️ t = 9:11.50
        
        # Recharging process
        def update_charging_all(mob, alpha):
            charge_alpha = exponential_charge(alpha)
            
            # Update charge and voltage
            max_charge_actual = 3e-6
            max_voltage_actual = 3.00
            current_charge_actual = max_charge_actual * charge_alpha
            current_voltage_actual = max_voltage_actual * charge_alpha
            
            self.charge_value.set_value(current_charge_actual)
            self.voltage_c_value.set_value(current_voltage_actual)
            
            # Update V-Q graph
            current_q_graph = max_q_graph * charge_alpha
            current_v_graph = max_v_graph * charge_alpha
            current_point_vq = vq_axes_2.coords_to_point(current_q_graph, current_v_graph)
            max_charge_dot_2.move_to(current_point_vq)
            
            new_area_points = [
                vq_axes_2.coords_to_point(0, 0),
                vq_axes_2.coords_to_point(current_q_graph, current_v_graph),
                vq_axes_2.coords_to_point(current_q_graph, 0),
            ]
            area_under_graph_2.set_points_as_corners(new_area_points)
            
            # Update U label on V-Q graph
            triangle_centroid = vq_axes_2.coords_to_point(
                (0 + current_q_graph + current_q_graph) / 3,
                (0 + current_v_graph + 0) / 3
            )
            area_size = 0.5 * abs(current_q_graph) * abs(current_v_graph)
            max_area_size = 0.5 * max_q_graph * max_v_graph
            scale_factor = np.clip(area_size / max_area_size, 0.0, 1.0) if max_area_size > 0 else 0.0
            
            if scale_factor > 0.05:
                u_area_label_2.move_to(triangle_centroid)
                target_scale = scale_factor
                if hasattr(u_area_label_2, '_current_scale'):
                    u_area_label_2.scale(1.0 / u_area_label_2._current_scale)
                u_area_label_2.scale(target_scale)
                u_area_label_2._current_scale = target_scale
                u_area_label_2.set_opacity(1.0)
            else:
                if hasattr(u_area_label_2, '_current_scale'):
                    u_area_label_2.scale(1.0 / u_area_label_2._current_scale)
                u_area_label_2.scale(0.01)
                u_area_label_2._current_scale = 0.01
                u_area_label_2.set_opacity(0.0)
            
            # Update capacitor plate colors
            for face in top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_red, charge_alpha))
            for face in bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_blue, charge_alpha))
            top_wire.set_color(interpolate_color(metallic_silver, vibrant_red, charge_alpha))
            bottom_wire.set_color(interpolate_color(metallic_silver, vibrant_blue, charge_alpha))
            
            # Update field lines opacity
            for arrow in field_lines_3d:
                arrow.set_opacity(charge_alpha)
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_opacity(charge_alpha)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_opacity(charge_alpha)
            
            # Update U-E graph
            current_e_graph = max_e_graph * charge_alpha
            current_u_graph = ue_curve_func(current_e_graph)
            current_point_ue = ue_axes.coords_to_point(current_e_graph, current_u_graph)
            ue_glowdot.move_to(current_point_ue)
        
        # Ensure we're at zero charge before charging
        self.charge_value.set_value(0.0)
        self.voltage_c_value.set_value(0.0)
        
        dummy_charge_all = Dot().set_opacity(0)
        self.add(dummy_charge_all)
        self.play(
            UpdateFromAlphaFunc(dummy_charge_all, update_charging_all),
            run_time=3
        )  # ⏱️ t = 9:12.50
        self.remove(dummy_charge_all)
        
        # Ensure final values
        self.charge_value.set_value(3e-6)
        self.voltage_c_value.set_value(3.00)
        for arrow in field_lines_3d:
            arrow.set_opacity(1.0)
            if hasattr(arrow, "shaft"):
                arrow.shaft.set_opacity(1.0)
            if hasattr(arrow, "cone"):
                arrow.cone.set_opacity(1.0)
        
        self.wait(3)  # ⏱️ t = 9:15.50
        
        # Show discharging process one more time
        dummy_discharge_all_2 = Dot().set_opacity(0)
        self.add(dummy_discharge_all_2)
        self.play(
            UpdateFromAlphaFunc(dummy_discharge_all_2, update_discharging_all),
            run_time=3
        )  # ⏱️ t = 9:18.50
        self.remove(dummy_discharge_all_2)
        self.wait(1)  # ⏱️ t = 9:21.50
        
        # Show recharging process one more time
        self.charge_value.set_value(0.0)
        self.voltage_c_value.set_value(0.0)
        
        dummy_charge_all_2 = Dot().set_opacity(0)
        self.add(dummy_charge_all_2)
        self.play(
            UpdateFromAlphaFunc(dummy_charge_all_2, update_charging_all),
            run_time=3
        )  # ⏱️ t = 9:22.50
        self.remove(dummy_charge_all_2)
        
        # Ensure final values
        self.charge_value.set_value(3e-6)
        self.voltage_c_value.set_value(3.00)
        for arrow in field_lines_3d:
            arrow.set_opacity(1.0)
            if hasattr(arrow, "shaft"):
                arrow.shaft.set_opacity(1.0)
            if hasattr(arrow, "cone"):
                arrow.cone.set_opacity(1.0)
        
        self.wait(4.0)  # ⏱️ t = 9:25.50
        
        # Write "For any \vec{E}-field:" to the right of the "Parallel plate capacitor" heading
        for_any_e_text = TexText(r"For any $\vec{E}$-field:", font_size=28, color=WHITE)
        for_any_e_text.fix_in_frame()
        for_any_e_text.next_to(parallel_plate_subtitle, RIGHT, buff=2)
        for_any_e_text.set_color_by_tex(r"\vec{E}", YELLOW)
        
        u_eps_triple_int_final = Tex(r"U = \frac{1}{2} \varepsilon \iiint |\vec{E}|^2 \, d\Omega", font_size=40, color=WHITE)
        u_eps_triple_int_final.fix_in_frame()
        u_eps_triple_int_final.next_to(for_any_e_text, DOWN, buff=0.3)  # Below the U equation
        u_eps_triple_int_final[0].set_color(purple_color)  # U
        u_eps_triple_int_final.set_color_by_tex(r"\vec{E}", YELLOW)
        u_eps_triple_int_final[7:11].set_color(YELLOW)
        
        self.play(
            FadeInByLetter(for_any_e_text),
            FadeInByLetter(u_eps_triple_int_final),
            run_time=1.5
        )  # ⏱️ t = 9:29.50
        self.wait(2.5)  # ⏱️ t = 9:31.00
        electrostatic_text = TexText(r"Energy in any electrostatic \\ system", font_size=32, color=WHITE).shift(4.5*RIGHT+0.5*DOWN)
        electrostatic_text_arrow = TexText(r"$\Uparrow$", font_size=42, color=WHITE).next_to(electrostatic_text,DOWN,buff=0.2)

        self.play(FadeInByLetter(electrostatic_text),FadeIn(electrostatic_text_arrow))  # ⏱️ t = 9:33.50
        self.wait(2.5)  # ⏱️ t = 9:34.50
        # self.play(FlashAround(electrostatic_text[11:24]),run_time=0.5)
        self.wait(1.5)  # ⏱️ t = 9:37.00
        self.play(FlashAround(u_eps_triple_int_final),run_time=1)  # ⏱️ t = 9:38.50
        self.play(FadeOutByLetter(electrostatic_text),FadeOut(electrostatic_text_arrow))  # ⏱️ t = 9:39.50

        self.wait(9)  # ⏱️ t = 9:40.50

        
        # Fade in subtitle "Last lecture:" in top right corner
        last_lecture_heading = TexText(r"\underline{Last lecture:}", font_size=36, color=WHITE)
        last_lecture_heading.fix_in_frame()
        last_lecture_heading.move_to(np.array([4.5, 3.5, 0]))  # Top right
        
        self.play(FadeInByLetter(last_lecture_heading), run_time=1.0)  # ⏱️ t = 9:49.50
        self.wait(0.5)  # ⏱️ t = 9:50.50
        
        # Write C = \frac{\varepsilon_0 \oint_S \vec{E} \cdot d\vec{A}}{\int \vec{E} \cdot d\vec{\ell}} below it
        c_equation_last = Tex(r"C = \frac{\varepsilon \oint_S \vec{E} \cdot d\vec{A}}{\int \vec{E} \cdot d\vec{\ell}}", font_size=32, color=WHITE)
        c_equation_last.fix_in_frame()
        c_equation_last.next_to(last_lecture_heading, DOWN, buff=0.4)
        c_equation_last[0].set_color(BLUE_B)  # C
        c_equation_last[5:7].set_color(YELLOW)
        c_equation_last[8:11].set_color(GREY_B)
        c_equation_last[13:15].set_color(YELLOW)
        c_equation_last[16:19].set_color(gold_color)

        # c_equation_last.set_color_by_tex(r"\varepsilon_0", GREY_B)
        # c_equation_last.set_color_by_tex(r"\vec{E}", YELLOW)
        # c_equation_last.set_color_by_tex(r"\ell", gold_color)
        
        self.play(FadeInByLetter(c_equation_last), run_time=1)  # ⏱️ t = 9:51.00
        # self.wait(1.0)
        
        # FadeOutByLetter the four lines below the 3D capacitor
        lines_below_capacitor = VGroup(
            parallel_plate_subtitle,
            u_eps_e2_omega,
            for_any_e_text,
            u_eps_triple_int_final
        )
        
        self.play(FadeOutByLetter(lines_below_capacitor), run_time=1)  # ⏱️ t = 9:52.00
        # self.wait(0.5)
        
        # Write heading "This lecture:" below the C equation
        this_lecture_heading = TexText(r"\underline{This lecture:}", font_size=36, color=WHITE)
        this_lecture_heading.fix_in_frame()
        this_lecture_heading.next_to(c_equation_last, DOWN, buff=0.4)
        
        self.play(FadeInByLetter(this_lecture_heading), run_time=1.0)  # ⏱️ t = 9:53.00
        # self.wait(0.5)
        
        # Rewrite the three equations for U in terms of Q, C and V as one combined equation
        u_combined = Tex(r"U = \frac{1}{2} \frac{Q^2}{C} = \frac{1}{2} CV^2 = \frac{1}{2} QV", font_size=32, color=WHITE)
        u_combined.fix_in_frame()
        u_combined.next_to(this_lecture_heading, DOWN, buff=0.3)
        u_combined.set_color_by_tex("U", purple_color)  # U
        u_combined[5].set_color(vibrant_red)
        u_combined[20].set_color(vibrant_red)
        # u_combined.set_color_by_tex("Q", vibrant_red)  # All Q instances
        u_combined.set_color_by_tex("C", vibrant_blue)  # All C instances
        u_combined.set_color_by_tex("V", teal_color)  # All V instances
        
        self.play(FadeInByLetter(u_combined), run_time=1)  # ⏱️ t = 9:54.00
        # self.wait(0.5)
        
        # Write the equation for U in terms of E for a parallel plate capacitor
        u_eps_e2_omega_final = Tex(r"U = \frac{1}{2} \varepsilon |\vec{E}|^2 \Omega", font_size=32, color=WHITE)
        u_eps_e2_omega_final.fix_in_frame()
        u_eps_e2_omega_final.next_to(u_combined, DOWN, buff=0.3)
        u_eps_e2_omega_final[0].set_color(purple_color)  # U
        u_eps_e2_omega_final.set_color_by_tex(r"\vec{E}", YELLOW)
        u_eps_e2_omega_final[6:10].set_color(YELLOW)
        
        self.play(FadeInByLetter(u_eps_e2_omega_final), run_time=1.0)  # ⏱️ t = 9:55.00
        self.wait(1.5)  # ⏱️ t = 9:56.00
        
        # Write "t = ?" below this (fair bit below)
        t_question = TexText(r"$t = ?$", font_size=32, color=WHITE).set_color(PURPLE_A)
        t_question.fix_in_frame()
        t_question.next_to(u_eps_e2_omega_final, DOWN, buff=1.2)
        
        # Write "I = ?" below that
        i_question = TexText(r"$I = ?$", font_size=32, color=WHITE).set_color(RED_A)
        i_question.fix_in_frame()
        i_question.next_to(t_question, DOWN, buff=0.3)
        
        # Write "Real circuits?" below that
        real_circuits_question = TexText(r"Real circuits?", font_size=32, color=WHITE)
        real_circuits_question.fix_in_frame()
        real_circuits_question.next_to(i_question, DOWN, buff=0.3)
        
        self.play(
            FadeInByLetter(t_question)
        )  # ⏱️ t = 9:57.50
        self.wait(3)  # ⏱️ t = 9:58.50
        self.play(
            FadeInByLetter(i_question)
        )  # ⏱️ t = 10:01.50
        self.wait(3)  # ⏱️ t = 10:02.50
        self.play(
            FadeInByLetter(real_circuits_question)
        )  # ⏱️ t = 10:05.50
        self.wait(2)  # ⏱️ t = 10:06.50
        
        # Write "Next lecture:" above those three lines
        next_lecture_heading = TexText(r"\underline{Next lecture:}", font_size=36, color=WHITE)
        next_lecture_heading.fix_in_frame()
        next_lecture_heading.next_to(t_question, UP, buff=0.4)
        
        self.play(FadeInByLetter(next_lecture_heading), run_time=1.0)  # ⏱️ t = 10:08.50
        self.wait(4.5)  # ⏱️ t = 10:09.50
        
        # ReplacementTransform the three points into "RC circuits"
        questions_group = VGroup(t_question, i_question, real_circuits_question)
        
        rc_circuits_text = TexText(r"RC circuits", font_size=56, color=WHITE).set_color_by_gradient(vibrant_red,BLUE_A)
        rc_circuits_text.fix_in_frame()
        rc_circuits_text.move_to(questions_group.get_center())  # Center at the group's center
        
        # Use ReplacementTransform - transform the group into the text
        self.play(ReplacementTransform(questions_group, rc_circuits_text), run_time=1)  # ⏱️ t = 10:14.00
        self.wait(1.0)  # ⏱️ t = 10:15.00
        
        # Animate out everything on screen
        # Separate 2D mobjects, glowdots, and 3D mobjects
        
        # 2D mobjects (text, equations, graphs, lines, etc.)
        two_d_mobjects_list = [
            # Graphs and graph elements (2D)
            vq_axes_2,
            q_label_2,
            v_label_axis_2,
            vq_line_2,
            area_under_graph_2,
            u_area_label_2,
            ue_axes,
            e_label_axis,
            u_label_axis,
            ue_curve,
            # Equations and text
            last_lecture_heading,
            c_equation_last,
            this_lecture_heading,
            u_combined,
            u_eps_e2_omega_final,
            next_lecture_heading,
            rc_circuits_text,
            # ell label (2D text)
            # ell_label
        ]
        
        # Glowdots (must be FadeOut)
        glowdots = Group(
            max_charge_dot_2,
            ue_glowdot
        )
        
        # Create copies of updaters and remove them
        v_label_copy_final = self.v_label_capacitor.copy()
        q_plus_copy_final = self.q_plus_label.copy()
        q_minus_copy_final = self.q_minus_label.copy()
        
        self.add(v_label_copy_final, q_plus_copy_final, q_minus_copy_final)
        self.remove(self.v_label_capacitor, self.q_plus_label, self.q_minus_label)
        
        two_d_mobjects_list.extend([v_label_copy_final, q_plus_copy_final, q_minus_copy_final])
        
        # Separate VMobjects from non-VMobjects
        from manimlib.mobject.types.vectorized_mobject import VMobject
        vmobjects_to_undraw = []
        non_vmobjects_to_fade = []
        
        for mob in two_d_mobjects_list:
            if isinstance(mob, VMobject):
                vmobjects_to_undraw.append(mob)
            else:
                non_vmobjects_to_fade.append(mob)
        
        # 3D mobjects
        three_d_mobjects = Group(
            capacitor_3d,
            field_lines_3d,
            # ell_arrow
        )
        
        # Create animations
        animations = []
        
        # UnDrawBorderThenFadeFill for VMobjects
        if len(vmobjects_to_undraw) > 0:
            animations.append(LaggedStartMap(
                UnDrawBorderThenFadeFill,
                VGroup(*vmobjects_to_undraw),
                lag_ratio=0.1,
                run_time=2.0
            ))
        
        # FadeOut for non-VMobjects
        if len(non_vmobjects_to_fade) > 0:
            animations.append(FadeOut(Group(*non_vmobjects_to_fade), run_time=1.5))
        
        # FadeOut for glowdots
        animations.append(FadeOut(glowdots, run_time=1.5))
        
        # FadeMeshThenUnDraw3D for 3D mobjects
        animations.append(FadeMeshThenUnDraw3D(three_d_mobjects, run_time=1.5))

        self.play(*animations)  # ⏱️ t = 10:16.00
        self.wait(0.5)


class Thumbnail1(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 9.00)
        
        # Color definitions
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        purple_color = PURPLE
        teal_color = TEAL
        
        # Capacitor dimensions
        plate_width = 3.5
        plate_height = 3.5
        plate_thickness = 0.15
        plate_separation = 1.5
        
        def create_plate_box(width, height, thickness, plate_color):
            box = Group()
            
            def front_face(u, v):
                return np.array([u, -thickness/2, v])
            front = ParametricSurface(
                uv_func=front_face,
                u_range=(-width/2, width/2),
                v_range=(-height/2, height/2),
                resolution=(16, 16),
                color=plate_color
            )
            front.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def back_face(u, v):
                return np.array([u, thickness/2, v])
            back = ParametricSurface(
                uv_func=back_face,
                u_range=(-width/2, width/2),
                v_range=(-height/2, height/2),
                resolution=(16, 16),
                color=plate_color
            )
            back.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def top_face(u, v):
                return np.array([u, v, height/2])
            top = ParametricSurface(
                uv_func=top_face,
                u_range=(-width/2, width/2),
                v_range=(-thickness/2, thickness/2),
                resolution=(16, 8),
                color=plate_color
            )
            top.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def bottom_face(u, v):
                return np.array([u, v, -height/2])
            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width/2, width/2),
                v_range=(-thickness/2, thickness/2),
                resolution=(16, 8),
                color=plate_color
            )
            bottom.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def left_face(u, v):
                return np.array([-width/2, u, v])
            left = ParametricSurface(
                uv_func=left_face,
                u_range=(-thickness/2, thickness/2),
                v_range=(-height/2, height/2),
                resolution=(8, 16),
                color=plate_color
            )
            left.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def right_face(u, v):
                return np.array([width/2, u, v])
            right = ParametricSurface(
                uv_func=right_face,
                u_range=(-thickness/2, thickness/2),
                v_range=(-height/2, height/2),
                resolution=(8, 16),
                color=plate_color
            )
            right.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            box.add(front, back, top, bottom, left, right)
            return box
        
        # Create 3D capacitor plates on left side
        capacitor_center = np.array([-2.75, 0, 0])
        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, vibrant_red)
        top_plate.move_to(capacitor_center + np.array([0, plate_separation/2, 0]))
        
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, vibrant_blue)
        bottom_plate.move_to(capacitor_center + np.array([0, -plate_separation/2, 0]))
        
        # Add wire cylinders above and below plates
        wire_length = 1
        wire_radius = 0.1
        
        top_wire = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire.move_to(top_plate.get_center() + np.array([0, plate_thickness/2 + wire_length/2, 0]))
        top_wire.set_color(vibrant_red)
        
        bottom_wire = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire.move_to(bottom_plate.get_center() + np.array([0, -plate_thickness/2 - wire_length/2, 0]))
        bottom_wire.set_color(vibrant_blue)
        
        capacitor_3d = Group(top_plate, bottom_plate, top_wire, bottom_wire)
        
        # Create field lines
        num_arrows_x = 5
        num_arrows_z = 5
        edge_buffer = 0.2
        arrow_spacing_x = (plate_width - 2 * edge_buffer) / (num_arrows_x - 1) if num_arrows_x > 1 else 0
        arrow_spacing_z = (plate_height - 2 * edge_buffer) / (num_arrows_z - 1) if num_arrows_z > 1 else 0
        plate_span_y = plate_separation - plate_thickness
        
        field_lines_3d = Group()
        for ix in range(num_arrows_x):
            for iz in range(num_arrows_z):
                x_offset = -plate_width / 2 + edge_buffer + ix * arrow_spacing_x
                z_offset = -plate_height / 2 + edge_buffer + iz * arrow_spacing_z
                
                start_point = capacitor_center + np.array([x_offset, plate_separation / 2 - plate_thickness / 2, z_offset])
                end_point = start_point - np.array([0, plate_span_y, 0])
                
                arrow = Arrow3D(
                    start=start_point,
                    end=end_point,
                    thickness=0.08,
                    height=0.22,
                    base_radius=0.085,
                    color=YELLOW,
                )
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_color(YELLOW)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_color(YELLOW)
                field_lines_3d.add(arrow)
        
        # Scale up the capacitor and field lines
        scale_factor = 1.5
        capacitor_3d.scale(scale_factor, about_point=capacitor_center)
        field_lines_3d.scale(scale_factor, about_point=capacitor_center)
        
        # Draw everything
        self.play(
            DrawMeshThenFill3D(capacitor_3d),
            DrawMeshThenFill3D(field_lines_3d),
            run_time=2.0
        )  # ⏱️ t = 0:00.00
        
        # Create equations on the right side
        # Top right: U = 1/2 QV
        u_qv_equation = Tex(r"U = \frac{1}{2} QV", font_size=120, color=WHITE)
        u_qv_equation.fix_in_frame()
        u_qv_equation.move_to(np.array([3.5, 1.5, 0]))
        u_qv_equation.set_color_by_tex("U", purple_color)  # Purple for U
        u_qv_equation.set_color_by_tex("Q", vibrant_red)  # Red for Q
        u_qv_equation.set_color_by_tex("V", teal_color)  # Teal for V
        
        # Lower right: U = 1/2 \eps \iiint E^2 d\Omega
        u_eps_equation = Tex(r"U = \frac{1}{2} \varepsilon_0 \iiint |\vec{E}|^2 \, d\Omega", font_size=100, color=WHITE)
        u_eps_equation.fix_in_frame()
        u_eps_equation.move_to(np.array([2.5, -2.5, 0]))
        u_eps_equation.set_color_by_tex("U", purple_color)  # Purple for U
        u_eps_equation.set_color_by_tex("E", YELLOW)  # Yellow for E
        # u_eps_equation.set_color_by_tex(r"\Omega", teal_color)  # Teal for Omega
        u_eps_equation[8:12].set_color(YELLOW)
        self.play(
            FadeInByLetter(u_qv_equation),
            FadeInByLetter(u_eps_equation),
            run_time=2.0
        )  # ⏱️ t = 0:02.00
        
        self.wait(2)  # ⏱️ t = 0:04.00


class Thumbnail2(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 9.00)
        
        # Color definitions
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        purple_color = PURPLE
        teal_color = TEAL
        
        # Capacitor dimensions
        plate_width = 3.5
        plate_height = 3.5
        plate_thickness = 0.15
        plate_separation = 1.5
        
        def create_plate_box(width, height, thickness, plate_color):
            box = Group()
            
            def front_face(u, v):
                return np.array([u, -thickness/2, v])
            front = ParametricSurface(
                uv_func=front_face,
                u_range=(-width/2, width/2),
                v_range=(-height/2, height/2),
                resolution=(16, 16),
                color=plate_color
            )
            front.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def back_face(u, v):
                return np.array([u, thickness/2, v])
            back = ParametricSurface(
                uv_func=back_face,
                u_range=(-width/2, width/2),
                v_range=(-height/2, height/2),
                resolution=(16, 16),
                color=plate_color
            )
            back.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def top_face(u, v):
                return np.array([u, v, height/2])
            top = ParametricSurface(
                uv_func=top_face,
                u_range=(-width/2, width/2),
                v_range=(-thickness/2, thickness/2),
                resolution=(16, 8),
                color=plate_color
            )
            top.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def bottom_face(u, v):
                return np.array([u, v, -height/2])
            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width/2, width/2),
                v_range=(-thickness/2, thickness/2),
                resolution=(16, 8),
                color=plate_color
            )
            bottom.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def left_face(u, v):
                return np.array([-width/2, u, v])
            left = ParametricSurface(
                uv_func=left_face,
                u_range=(-thickness/2, thickness/2),
                v_range=(-height/2, height/2),
                resolution=(8, 16),
                color=plate_color
            )
            left.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def right_face(u, v):
                return np.array([width/2, u, v])
            right = ParametricSurface(
                uv_func=right_face,
                u_range=(-thickness/2, thickness/2),
                v_range=(-height/2, height/2),
                resolution=(8, 16),
                color=plate_color
            )
            right.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            box.add(front, back, top, bottom, left, right)
            return box
        
        # Create 3D capacitor plates on left side
        capacitor_center = np.array([-2.75, 0, 0])
        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, vibrant_red)
        top_plate.move_to(capacitor_center + np.array([0, plate_separation/2, 0]))
        
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, vibrant_blue)
        bottom_plate.move_to(capacitor_center + np.array([0, -plate_separation/2, 0]))
        
        # Add wire cylinders above and below plates
        wire_length = 1
        wire_radius = 0.1
        
        top_wire = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire.move_to(top_plate.get_center() + np.array([0, plate_thickness/2 + wire_length/2, 0]))
        top_wire.set_color(vibrant_red)
        
        bottom_wire = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire.move_to(bottom_plate.get_center() + np.array([0, -plate_thickness/2 - wire_length/2, 0]))
        bottom_wire.set_color(vibrant_blue)
        
        capacitor_3d = Group(top_plate, bottom_plate, top_wire, bottom_wire)
        
        # Create field lines
        num_arrows_x = 5
        num_arrows_z = 5
        edge_buffer = 0.2
        arrow_spacing_x = (plate_width - 2 * edge_buffer) / (num_arrows_x - 1) if num_arrows_x > 1 else 0
        arrow_spacing_z = (plate_height - 2 * edge_buffer) / (num_arrows_z - 1) if num_arrows_z > 1 else 0
        plate_span_y = plate_separation - plate_thickness
        
        field_lines_3d = Group()
        for ix in range(num_arrows_x):
            for iz in range(num_arrows_z):
                x_offset = -plate_width / 2 + edge_buffer + ix * arrow_spacing_x
                z_offset = -plate_height / 2 + edge_buffer + iz * arrow_spacing_z
                
                start_point = capacitor_center + np.array([x_offset, plate_separation / 2 - plate_thickness / 2, z_offset])
                end_point = start_point - np.array([0, plate_span_y, 0])
                
                arrow = Arrow3D(
                    start=start_point,
                    end=end_point,
                    thickness=0.08,
                    height=0.22,
                    base_radius=0.085,
                    color=YELLOW,
                )
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_color(YELLOW)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_color(YELLOW)
                field_lines_3d.add(arrow)
        
        # Scale up the capacitor and field lines
        scale_factor = 1.5
        capacitor_3d.scale(scale_factor, about_point=capacitor_center)
        field_lines_3d.scale(scale_factor, about_point=capacitor_center)
        
        # Draw everything
        self.play(
            DrawMeshThenFill3D(capacitor_3d),
            DrawMeshThenFill3D(field_lines_3d),
            run_time=2.0
        )  # ⏱️ t = 0:00.00
        
        # Create equations on the right side
        # Top right: U = 1/2 QV
        u_qv_equation = Tex(r"U = \frac{1}{2} QV", font_size=120, color=WHITE)
        u_qv_equation.fix_in_frame()
        u_qv_equation.move_to(np.array([3.5, 1.5, 0]))
        u_qv_equation.set_color_by_tex("U", purple_color)  # Purple for U
        u_qv_equation.set_color_by_tex("Q", vibrant_red)  # Red for Q
        u_qv_equation.set_color_by_tex("V", teal_color)  # Teal for V
        
        # Text "It's this:" above top equation
        its_this_text = TexText(r"It's this:", font_size=100, color=WHITE).set_color_by_gradient(RED_B,BLUE_B)
        its_this_text.fix_in_frame()
        its_this_text.next_to(u_qv_equation, UP, buff=0.3)
        
        # Lower right: U = 1/2 \eps \iiint E^2 d\Omega
        u_eps_equation = Tex(r"U = \frac{1}{2} \varepsilon_0 \iiint |\vec{E}|^2 \, d\Omega", font_size=100, color=WHITE)
        u_eps_equation.fix_in_frame()
        u_eps_equation.move_to(np.array([2.5, -2.5, 0]))
        u_eps_equation.set_color_by_tex("U", purple_color)  # Purple for U
        u_eps_equation.set_color_by_tex("E", YELLOW)  # Yellow for E
        # u_eps_equation.set_color_by_tex(r"\Omega", teal_color)  # Teal for Omega
        u_eps_equation[8:12].set_color(YELLOW)
        
        # Text "But also this:" above second equation
        but_also_text = TexText(r"But also this:", font_size=100, color=WHITE).set_color_by_gradient(RED_B,BLUE_B)
        but_also_text.fix_in_frame()
        but_also_text.next_to(u_eps_equation, UP, buff=0.3).shift(RIGHT)
        
        self.play(
            FadeInByLetter(its_this_text),
            FadeInByLetter(u_qv_equation),
            FadeInByLetter(but_also_text),
            FadeInByLetter(u_eps_equation),
            run_time=2.0
        )  # ⏱️ t = 0:02.00
        
        self.wait(2)  # ⏱️ t = 0:04.00


class Thumbnail3(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 9.00)
        
        # Color definitions
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        purple_color = PURPLE
        teal_color = TEAL
        
        # Capacitor dimensions
        plate_width = 3.5
        plate_height = 3.5
        plate_thickness = 0.15
        plate_separation = 1.5
        
        def create_plate_box(width, height, thickness, plate_color):
            box = Group()
            
            def front_face(u, v):
                return np.array([u, -thickness/2, v])
            front = ParametricSurface(
                uv_func=front_face,
                u_range=(-width/2, width/2),
                v_range=(-height/2, height/2),
                resolution=(16, 16),
                color=plate_color
            )
            front.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def back_face(u, v):
                return np.array([u, thickness/2, v])
            back = ParametricSurface(
                uv_func=back_face,
                u_range=(-width/2, width/2),
                v_range=(-height/2, height/2),
                resolution=(16, 16),
                color=plate_color
            )
            back.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def top_face(u, v):
                return np.array([u, v, height/2])
            top = ParametricSurface(
                uv_func=top_face,
                u_range=(-width/2, width/2),
                v_range=(-thickness/2, thickness/2),
                resolution=(16, 8),
                color=plate_color
            )
            top.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def bottom_face(u, v):
                return np.array([u, v, -height/2])
            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width/2, width/2),
                v_range=(-thickness/2, thickness/2),
                resolution=(16, 8),
                color=plate_color
            )
            bottom.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def left_face(u, v):
                return np.array([-width/2, u, v])
            left = ParametricSurface(
                uv_func=left_face,
                u_range=(-thickness/2, thickness/2),
                v_range=(-height/2, height/2),
                resolution=(8, 16),
                color=plate_color
            )
            left.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def right_face(u, v):
                return np.array([width/2, u, v])
            right = ParametricSurface(
                uv_func=right_face,
                u_range=(-thickness/2, thickness/2),
                v_range=(-height/2, height/2),
                resolution=(8, 16),
                color=plate_color
            )
            right.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            box.add(front, back, top, bottom, left, right)
            return box
        
        # Create 3D capacitor plates on left side
        capacitor_center = np.array([-2.75, 0, 0])
        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, vibrant_red)
        top_plate.move_to(capacitor_center + np.array([0, plate_separation/2, 0]))
        
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, vibrant_blue)
        bottom_plate.move_to(capacitor_center + np.array([0, -plate_separation/2, 0]))
        
        # Add wire cylinders above and below plates
        wire_length = 1
        wire_radius = 0.1
        
        top_wire = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire.move_to(top_plate.get_center() + np.array([0, plate_thickness/2 + wire_length/2, 0]))
        top_wire.set_color(vibrant_red)
        
        bottom_wire = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire.move_to(bottom_plate.get_center() + np.array([0, -plate_thickness/2 - wire_length/2, 0]))
        bottom_wire.set_color(vibrant_blue)
        
        capacitor_3d = Group(top_plate, bottom_plate, top_wire, bottom_wire)
        
        # Create field lines
        num_arrows_x = 5
        num_arrows_z = 5
        edge_buffer = 0.2
        arrow_spacing_x = (plate_width - 2 * edge_buffer) / (num_arrows_x - 1) if num_arrows_x > 1 else 0
        arrow_spacing_z = (plate_height - 2 * edge_buffer) / (num_arrows_z - 1) if num_arrows_z > 1 else 0
        plate_span_y = plate_separation - plate_thickness
        
        field_lines_3d = Group()
        for ix in range(num_arrows_x):
            for iz in range(num_arrows_z):
                x_offset = -plate_width / 2 + edge_buffer + ix * arrow_spacing_x
                z_offset = -plate_height / 2 + edge_buffer + iz * arrow_spacing_z
                
                start_point = capacitor_center + np.array([x_offset, plate_separation / 2 - plate_thickness / 2, z_offset])
                end_point = start_point - np.array([0, plate_span_y, 0])
                
                arrow = Arrow3D(
                    start=start_point,
                    end=end_point,
                    thickness=0.08,
                    height=0.22,
                    base_radius=0.085,
                    color=YELLOW,
                )
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_color(YELLOW)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_color(YELLOW)
                field_lines_3d.add(arrow)
        
        # Scale up the capacitor and field lines
        scale_factor = 1.5
        capacitor_3d.scale(scale_factor, about_point=capacitor_center)
        field_lines_3d.scale(scale_factor, about_point=capacitor_center)
        
        # Draw everything
        self.play(
            DrawMeshThenFill3D(capacitor_3d),
            DrawMeshThenFill3D(field_lines_3d),
            run_time=2.0
        )  # ⏱️ t = 0:00.00
        
        # Create equation on the right side, vertically centered
        # U = 1/2 QV
        u_qv_equation = Tex(r"U = \frac{1}{2} QV", font_size=120, color=WHITE)
        u_qv_equation.fix_in_frame()
        u_qv_equation.move_to(np.array([3.5, 0, 0]))  # Vertically centered at y=0
        u_qv_equation.set_color_by_tex("U", purple_color)  # Purple for U
        u_qv_equation.set_color_by_tex("Q", vibrant_red)  # Red for Q
        u_qv_equation.set_color_by_tex("V", teal_color)  # Teal for V
        
        # Text "It's this:" above equation
        its_this_text = TexText(r"It's this:", font_size=120, color=WHITE).set_color_by_gradient(RED_B,BLUE_B)
        its_this_text.fix_in_frame()
        its_this_text.next_to(u_qv_equation, UP, buff=0.3)
        
        # Text "But..." below equation
        but_text = TexText(r"But...", font_size=120, color=WHITE).set_color_by_gradient(RED_B,BLUE_B)
        but_text.fix_in_frame()
        but_text.next_to(u_qv_equation, DOWN, buff=0.3)
        
        self.play(
            FadeInByLetter(its_this_text),
            FadeInByLetter(u_qv_equation),
            FadeInByLetter(but_text),
            run_time=2.0
        )  # ⏱️ t = 0:02.00
        
        self.wait(2)  # ⏱️ t = 0:04.00


class Thumbnail4(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 9.00)
        
        # Color definitions
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        purple_color = PURPLE
        teal_color = TEAL
        
        # Capacitor dimensions
        plate_width = 3.5
        plate_height = 3.5
        plate_thickness = 0.15
        plate_separation = 1.5
        
        def create_plate_box(width, height, thickness, plate_color):
            box = Group()
            
            def front_face(u, v):
                return np.array([u, -thickness/2, v])
            front = ParametricSurface(
                uv_func=front_face,
                u_range=(-width/2, width/2),
                v_range=(-height/2, height/2),
                resolution=(16, 16),
                color=plate_color
            )
            front.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def back_face(u, v):
                return np.array([u, thickness/2, v])
            back = ParametricSurface(
                uv_func=back_face,
                u_range=(-width/2, width/2),
                v_range=(-height/2, height/2),
                resolution=(16, 16),
                color=plate_color
            )
            back.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def top_face(u, v):
                return np.array([u, v, height/2])
            top = ParametricSurface(
                uv_func=top_face,
                u_range=(-width/2, width/2),
                v_range=(-thickness/2, thickness/2),
                resolution=(16, 8),
                color=plate_color
            )
            top.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def bottom_face(u, v):
                return np.array([u, v, -height/2])
            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width/2, width/2),
                v_range=(-thickness/2, thickness/2),
                resolution=(16, 8),
                color=plate_color
            )
            bottom.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def left_face(u, v):
                return np.array([-width/2, u, v])
            left = ParametricSurface(
                uv_func=left_face,
                u_range=(-thickness/2, thickness/2),
                v_range=(-height/2, height/2),
                resolution=(8, 16),
                color=plate_color
            )
            left.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            def right_face(u, v):
                return np.array([width/2, u, v])
            right = ParametricSurface(
                uv_func=right_face,
                u_range=(-thickness/2, thickness/2),
                v_range=(-height/2, height/2),
                resolution=(8, 16),
                color=plate_color
            )
            right.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
            box.add(front, back, top, bottom, left, right)
            return box
        
        # Create 3D capacitor plates on left side
        capacitor_center = np.array([-2.75, 0, 0])
        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, vibrant_red)
        top_plate.move_to(capacitor_center + np.array([0, plate_separation/2, 0]))
        
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, vibrant_blue)
        bottom_plate.move_to(capacitor_center + np.array([0, -plate_separation/2, 0]))
        
        # Add wire cylinders above and below plates
        wire_length = 1
        wire_radius = 0.1
        
        top_wire = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire.move_to(top_plate.get_center() + np.array([0, plate_thickness/2 + wire_length/2, 0]))
        top_wire.set_color(vibrant_red)
        
        bottom_wire = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire.move_to(bottom_plate.get_center() + np.array([0, -plate_thickness/2 - wire_length/2, 0]))
        bottom_wire.set_color(vibrant_blue)
        
        capacitor_3d = Group(top_plate, bottom_plate, top_wire, bottom_wire)
        
        # Create field lines
        num_arrows_x = 5
        num_arrows_z = 5
        edge_buffer = 0.2
        arrow_spacing_x = (plate_width - 2 * edge_buffer) / (num_arrows_x - 1) if num_arrows_x > 1 else 0
        arrow_spacing_z = (plate_height - 2 * edge_buffer) / (num_arrows_z - 1) if num_arrows_z > 1 else 0
        plate_span_y = plate_separation - plate_thickness
        
        field_lines_3d = Group()
        for ix in range(num_arrows_x):
            for iz in range(num_arrows_z):
                x_offset = -plate_width / 2 + edge_buffer + ix * arrow_spacing_x
                z_offset = -plate_height / 2 + edge_buffer + iz * arrow_spacing_z
                
                start_point = capacitor_center + np.array([x_offset, plate_separation / 2 - plate_thickness / 2, z_offset])
                end_point = start_point - np.array([0, plate_span_y, 0])
                
                arrow = Arrow3D(
                    start=start_point,
                    end=end_point,
                    thickness=0.08,
                    height=0.22,
                    base_radius=0.085,
                    color=YELLOW,
                )
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_color(YELLOW)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_color(YELLOW)
                field_lines_3d.add(arrow)
        
        # Scale up the capacitor and field lines
        scale_factor = 1.5
        capacitor_3d.scale(scale_factor, about_point=capacitor_center)
        field_lines_3d.scale(scale_factor, about_point=capacitor_center)
        
        # Draw capacitor and field lines
        self.play(
            DrawMeshThenFill3D(capacitor_3d),
            DrawMeshThenFill3D(field_lines_3d),
            run_time=2.0
        )  # ⏱️ t = 0:00.00
        
        # Create V vs Q graph on the right
        graph_width = 4.0  # Scaled up
        graph_height = 3.3  # Scaled up
        vq_graph_origin = np.array([2.5, 1.7, 0])  # Top right area
        
        vq_axes = Axes(
            x_range=[0, 3.5, 3.5],
            y_range=[0, 3.5, 3.5],
            width=graph_width,
            height=graph_height,
            x_axis_config={"include_tip": True},
            y_axis_config={"include_tip": True},
        )
        vq_axes.fix_in_frame()
        vq_axes.move_to(vq_graph_origin)
        
        # Axis labels
        q_label = Tex("Q", font_size=28, color=WHITE)
        q_label.fix_in_frame()
        q_label.next_to(vq_axes.get_x_axis().get_end(), DOWN, buff=0.2)
        q_label.set_color(vibrant_red)
        
        v_label_axis = Tex("V", font_size=28, color=WHITE)
        v_label_axis.fix_in_frame()
        v_label_axis.next_to(vq_axes.get_y_axis().get_end(), LEFT, buff=0.2)
        v_label_axis.set_color(teal_color)
        
        # Draw line V = Q/C (straight line from origin)
        max_q_graph = 3.0
        max_v_graph = 3.0
        
        line_start = vq_axes.coords_to_point(0, 0)
        line_end = vq_axes.coords_to_point(max_q_graph, max_v_graph)
        
        vq_line = Line(
            start=line_start,
            end=line_end,
            color=YELLOW,
            stroke_width=3
        )
        vq_line.fix_in_frame()
        
        # Glowdot at max point
        max_charge_dot = GlowDot(
            center=line_end,
            radius=0.15,
            color=WHITE,
            glow_factor=2.5
        )
        max_charge_dot.fix_in_frame()
        
        # Area under graph (triangle)
        area_points = [
            vq_axes.coords_to_point(0, 0),
            vq_axes.coords_to_point(max_q_graph, max_v_graph),
            vq_axes.coords_to_point(max_q_graph, 0),
        ]
        
        area_under_graph = Polygon(
            *area_points,
            color=TEAL,
            fill_opacity=0.4,
            stroke_width=0
        )
        area_under_graph.set_color_by_gradient(BLUE, PURPLE)
        area_under_graph.fix_in_frame()
        
        # U label in area
        triangle_centroid = vq_axes.coords_to_point(
            (0 + max_q_graph + max_q_graph) / 3,
            (0 + max_v_graph + 0) / 3
        )
        u_area_label = Tex("U", font_size=80, color=WHITE)
        u_area_label.fix_in_frame()
        u_area_label.move_to(triangle_centroid)
        
        # Equation to the right of V-Q graph line
        u_qv_equation = Tex(r"U = \frac{1}{2} QV", font_size=60, color=WHITE)
        u_qv_equation.fix_in_frame()
        u_qv_equation.next_to(line_end, RIGHT, buff=0.5).shift(1.5*DOWN)
        u_qv_equation.set_color_by_tex("U", purple_color)
        u_qv_equation.set_color_by_tex("Q", vibrant_red)
        u_qv_equation.set_color_by_tex("V", teal_color)
        
        # Create U vs E graph below V-Q graph
        ue_graph_width = 4.0  # Scaled up
        ue_graph_height = 3.3  # Scaled up
        ue_graph_origin = vq_axes.get_center() + np.array([0, -3.6, 0])  # Moved up slightly
        
        ue_axes = Axes(
            x_range=[0, 3.5, 3.5],
            y_range=[0, 4.5, 4.5],
            width=ue_graph_width,
            height=ue_graph_height,
            x_axis_config={"include_tip": True},
            y_axis_config={"include_tip": True},
        )
        ue_axes.fix_in_frame()
        ue_axes.move_to(ue_graph_origin)
        
        # Axis labels
        e_label_axis = Tex(r"|\vec{E}|", font_size=40, color=WHITE)
        e_label_axis.fix_in_frame()
        e_label_axis.next_to(ue_axes.get_x_axis().get_end(), RIGHT, buff=0.2)
        e_label_axis.set_color(YELLOW)
        
        u_label_axis = Tex("U", font_size=40, color=WHITE)
        u_label_axis.fix_in_frame()
        u_label_axis.next_to(ue_axes.get_y_axis().get_end(), LEFT, buff=0.2)
        u_label_axis.set_color(purple_color)
        
        # Quadratic curve: U = k * E²
        max_e_graph = 3.0
        max_u_graph = 4.5
        
        def ue_curve_func(e):
            return 0.5 * e * e
        
        ue_curve = ue_axes.get_graph(
            ue_curve_func,
            x_range=[0, max_e_graph],
            color=YELLOW,
            stroke_width=3
        )
        ue_curve.fix_in_frame()
        
        # Glowdot on curve at max
        max_e_point = ue_axes.coords_to_point(max_e_graph, max_u_graph)
        ue_glowdot = GlowDot(
            center=max_e_point,
            radius=0.15,
            color=WHITE,
            glow_factor=2.5
        )
        ue_glowdot.fix_in_frame()
        
        # Equation to the right of U-E graph curve
        u_eps_equation = Tex(r"U = \frac{1}{2} \varepsilon_0 \iiint |\vec{E}|^2 \, d\Omega", font_size=48, color=WHITE)
        u_eps_equation.fix_in_frame()
        u_eps_equation.next_to(max_e_point, RIGHT, buff=0.5).shift(2.3*DOWN+1.7*LEFT)
        u_eps_equation.set_color_by_tex("U", purple_color)
        u_eps_equation.set_color_by_tex("E", YELLOW)
        u_eps_equation[8:12].set_color(YELLOW)
        
        # Draw everything
        self.play(
            DrawBorderThenFill(vq_axes),
            # FadeIn(q_label),
            # FadeIn(v_label_axis),
            DrawBorderThenFill(vq_line),
            FadeIn(max_charge_dot),
            FadeIn(area_under_graph),
            # FadeIn(u_area_label),
            FadeInByLetter(u_qv_equation),
            DrawBorderThenFill(ue_axes),
            # FadeIn(e_label_axis),
            # FadeIn(u_label_axis),
            DrawBorderThenFill(ue_curve),
            FadeIn(ue_glowdot),
            FadeInByLetter(u_eps_equation),
            run_time=2.0
        )  # ⏱️ t = 0:02.00
        
        self.wait(2)  # ⏱️ t = 0:04.00

        