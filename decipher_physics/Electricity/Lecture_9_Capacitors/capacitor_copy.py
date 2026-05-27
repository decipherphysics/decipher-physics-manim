from manimlib import *
import numpy as np
import math
# from manimlib.mobject.types.surface import Surface
# from manimlib.mobject.three_dimensions import SurfaceMesh, add_surface_grid, Arrow3D, Line3D
# from manimlib.animation.fading import FadeOut, FadeIn
# from manimlib.animation.transform import Transform, TransformFromCopy
# from manimlib.animation.creation import UnDrawBorderThenFadeFill, Create
# from manimlib.animation.three_d import (
#     DrawMeshThenFill3D,
#     FadeMeshThenUnDraw3D,
#     MeshTransform3D,
#     draw_mesh_then_fill_3d,
#     fade_mesh_then_undraw_3d,
#     mesh_transform_3d
# )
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


# Custom Ellipsoid class
class Ellipsoid(Surface):
    """
    Custom Ellipsoid class for creating 3D ellipsoid shapes.
    Parametric form: x = a*sin(v)*cos(u), y = c*cos(v), z = b*sin(v)*sin(u)
    """
    def __init__(
        self,
        a: float = 1.0,  # Semi-axis in x direction
        b: float = 1.0,  # Semi-axis in z direction
        c: float = 1.0,  # Semi-axis in y direction
        resolution: Tuple[int, int] = (32, 20),
        **kwargs,
    ):
        # u: azimuthal angle [0, 2π]
        # v: polar angle [0, π]
        u_range = (0, TAU)
        v_range = (1e-5, PI - 1e-5)  # Avoid pole artifacts like Sphere
        
        self.a = a
        self.b = b
        self.c = c
        super().__init__(
            u_range=u_range,
            v_range=v_range,
            resolution=resolution,
            **kwargs
        )

    def uv_func(self, u: float, v: float) -> np.ndarray:
        """
        Parametric form of ellipsoid:
        x = a * sin(v) * cos(u)
        y = c * cos(v)
        z = b * sin(v) * sin(u)
        """
        return np.array([
            self.a * math.cos(u) * math.sin(v),
            self.c * math.cos(v),
            self.b * math.sin(u) * math.sin(v)
        ])


class Capacitor1(InteractiveScene):
    def construct(self):
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_9_Capacitors/audio/Lecture_9_capacitance_1.mp3')        

        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        metallic_silver = "#808080"  # Silver color for initial state
        
        capacitance_text = TexText("Capacitance", font_size=72, color=WHITE)
        capacitance_text.fix_in_frame()
        capacitance_text.center()
        capacitance_text.move_to(np.array([0, 3, 0]))
        capacitance_text.set_color_by_gradient(BLUE_B, PURPLE_B, PINK)
        
        self.play(FadeInByLetter(capacitance_text), run_time=1)  # ⏱️ t = 0:00.00
        
        plate_width = 5.5
        plate_height = 5.5
        plate_thickness = 0.2
        plate_separation = 1.6
        
        # Final colors (will be animated to later)
        charge_tinge_amount = 0.65
        base_color = "#555555"
        top_plate_color_final = interpolate_color(base_color, vibrant_red, charge_tinge_amount)
        bottom_plate_color_final = interpolate_color(base_color, vibrant_blue, charge_tinge_amount)
        
        top_sphere_color_final = top_plate_color_final
        bottom_sphere_color_final = bottom_plate_color_final
        top_switch_color_final = top_plate_color_final
        bottom_switch_color_final = bottom_plate_color_final
        
        # Start with silver for all mobjects
        initial_color = metallic_silver
        
        def create_plate_box(width, height, thickness, plate_color):
            box = Group()
            
            # Front face
            def front_face(u, v):
                return np.array([u, -thickness/2, v])
            front = ParametricSurface(
                uv_func=front_face,
                u_range=(-width/2, width/2),
                v_range=(-height/2, height/2),
                resolution=(16, 16),
                color=plate_color
            )
            front.set_shading(reflectiveness=0.8, gloss=0.7, shadow=0.4)
            
            def back_face(u, v):
                return np.array([u, thickness/2, v])
            back = ParametricSurface(
                uv_func=back_face,
                u_range=(-width/2, width/2),
                v_range=(-height/2, height/2),
                resolution=(16, 16),
                color=plate_color
            )
            back.set_shading(reflectiveness=0.8, gloss=0.7, shadow=0.4)
            
            def top_face(u, v):
                return np.array([u, v, height/2])
            top = ParametricSurface(
                uv_func=top_face,
                u_range=(-width/2, width/2),
                v_range=(-thickness/2, thickness/2),
                resolution=(16, 8),
                color=plate_color
            )
            top.set_shading(reflectiveness=0.8, gloss=0.7, shadow=0.4)
            
            def bottom_face(u, v):
                return np.array([u, v, -height/2])
            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width/2, width/2),
                v_range=(-thickness/2, thickness/2),
                resolution=(16, 8),
                color=plate_color
            )
            bottom.set_shading(reflectiveness=0.8, gloss=0.7, shadow=0.4)
            
            def left_face(u, v):
                return np.array([-width/2, u, v])
            left = ParametricSurface(
                uv_func=left_face,
                u_range=(-thickness/2, thickness/2),
                v_range=(-height/2, height/2),
                resolution=(8, 16),
                color=plate_color
            )
            left.set_shading(reflectiveness=0.8, gloss=0.7, shadow=0.4)
            
            def right_face(u, v):
                return np.array([width/2, u, v])
            right = ParametricSurface(
                uv_func=right_face,
                u_range=(-thickness/2, thickness/2),
                v_range=(-height/2, height/2),
                resolution=(8, 16),
                color=plate_color
            )
            right.set_shading(reflectiveness=0.8, gloss=0.7, shadow=0.4)
            
            box.add(front, back, top, bottom, left, right)
            return box
        
        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, initial_color)
        top_plate.move_to(np.array([0, plate_separation/2 - 0.5, 0]))
        
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, initial_color)
        bottom_plate.move_to(np.array([0, -plate_separation/2 - 0.5, 0]))
        
        wire_length = 2
        wire_radius = 0.1
        
        top_wire = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire.move_to(top_plate.get_center() + np.array([0, plate_thickness/2 + wire_length/2, 0]))
        top_wire.set_color(initial_color)
        
        bottom_wire = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire.move_to(bottom_plate.get_center() + np.array([0, -plate_thickness/2 - wire_length/2, 0]))
        bottom_wire.set_color(initial_color)
        
        capacitor_plates = Group(top_plate, bottom_plate, top_wire, bottom_wire)
        
        self.play(DrawMeshThenFill3D(capacitor_plates), run_time=2)  # ⏱️ t = 0:01.00

        rotation_speed = 10 * DEGREES
        capacitor_plates.add_updater(lambda m, dt: m.rotate(rotation_speed * dt, axis=UP))
        
        why_text = TexText("Why this shape?", font_size=56, color=WHITE)
        why_text.fix_in_frame()
        why_text.move_to(np.array([FRAME_WIDTH/2 - 2.5, -0.5, 0]))
        self.wait(4.5)  # ⏱️ t = 0:03.00
        self.play(FadeInByLetter(why_text), run_time=1)  # ⏱️ t = 0:07.50
        self.wait(1)  # ⏱️ t = 0:08.50
        
        sphere_radius = 0.75
        sphere_separation = 2.5
        
        top_sphere = SphereNoArtifacts(radius=sphere_radius, resolution=(101, 51))
        top_sphere.move_to(np.array([0, sphere_separation/2 - 0.5, 0]))
        top_sphere.set_color(initial_color)
        top_sphere.set_shading(reflectiveness=0.6, gloss=0.5, shadow=0.3)
        
        bottom_sphere = SphereNoArtifacts(radius=sphere_radius, resolution=(101, 51))
        bottom_sphere.move_to(np.array([0, -sphere_separation/2 - 0.5, 0]))
        bottom_sphere.set_color(initial_color)
        bottom_sphere.set_shading(reflectiveness=0.6, gloss=0.5, shadow=0.3)
        
        longer_wire_length = 1
        top_sphere_wire = Cylinder(radius=wire_radius, height=longer_wire_length, axis=UP)
        top_sphere_wire.move_to(top_sphere.get_center() + np.array([0, sphere_radius + longer_wire_length/2, 0]))
        top_sphere_wire.set_color(initial_color)
        
        bottom_sphere_wire = Cylinder(radius=wire_radius, height=longer_wire_length, axis=DOWN)
        bottom_sphere_wire.move_to(bottom_sphere.get_center() + np.array([0, -sphere_radius - longer_wire_length/2, 0]))
        bottom_sphere_wire.set_color(initial_color)
        
        capacitor_spheres = Group(top_sphere, bottom_sphere, top_sphere_wire, bottom_sphere_wire)
        capacitor_spheres.add_updater(lambda m, dt: m.rotate(rotation_speed * dt, axis=UP))
        
        not_this_text = TexText("and not this?", font_size=56, color=WHITE)
        not_this_text.fix_in_frame()
        not_this_text.move_to(why_text.get_center())
        
        self.play(
            FadeMeshThenUnDraw3D(capacitor_plates), 
            run_time=0.5
        )  # ⏱️ t = 0:09.50
        self.play(ReplacementTransform(why_text, not_this_text), DrawMeshThenFill3D(capacitor_spheres), run_time=0.5)  # ⏱️ t = 0:10.00
        self.wait(1)  # ⏱️ t = 0:10.50
        
        switch_terminal_height = 1.2
        switch_terminal_radius = 0.08
        switch_node_radius = 0.12
        switch_lever_length = 1.2
        switch_lever_radius = 0.04
        
        switch_top_terminal = Cylinder(radius=switch_terminal_radius, height=switch_terminal_height, axis=UP)
        switch_top_terminal.move_to(np.array([0, sphere_separation/2 - 0.5, 0]))
        switch_top_terminal.set_color(initial_color)
        
        switch_top_node = SphereNoArtifacts(radius=switch_node_radius, resolution=(16, 8))
        switch_top_node.move_to(switch_top_terminal.get_center() + np.array([0, -switch_terminal_height/2, 0]))
        switch_top_node.set_color(initial_color)
        switch_top_node.set_shading(reflectiveness=0.6, gloss=0.5, shadow=0.3)
        
        switch_bottom_terminal = Cylinder(radius=switch_terminal_radius, height=switch_terminal_height, axis=UP)
        switch_bottom_terminal.move_to(np.array([0, -sphere_separation/2 - 0.5, 0]))
        switch_bottom_terminal.set_color(initial_color)
        
        switch_bottom_node = SphereNoArtifacts(radius=switch_node_radius, resolution=(16, 8))
        switch_bottom_node.move_to(switch_bottom_terminal.get_center() + np.array([0, switch_terminal_height/2, 0]))
        switch_bottom_node.set_color(initial_color)
        switch_bottom_node.set_shading(reflectiveness=0.6, gloss=0.5, shadow=0.3)
        
        lever_angle = 45 * DEGREES
        lever_start = switch_bottom_node.get_center()
        lever_dir = normalize(np.array([np.sin(lever_angle), np.cos(lever_angle), 0]))
        switch_lever = Cylinder(radius=switch_lever_radius, height=switch_lever_length, axis=lever_dir)
        switch_lever.move_to(lever_start + switch_lever_length/2 * lever_dir)
        switch_lever.set_color(initial_color)
        
        switch = Group(
            switch_top_terminal, switch_top_node,
            switch_bottom_terminal, switch_bottom_node,
            switch_lever
        ).scale(1.25)
        switch.add_updater(lambda m, dt: m.rotate(rotation_speed * dt, axis=UP))
        
        or_this_text = TexText("or this?", font_size=56, color=WHITE)
        or_this_text.fix_in_frame()
        or_this_text.move_to(not_this_text.get_center())
        
        self.play(
            FadeMeshThenUnDraw3D(capacitor_spheres), 
            run_time=0.5
        )  # ⏱️ t = 0:11.50
        self.play(ReplacementTransform(not_this_text, or_this_text),DrawMeshThenFill3D(switch), run_time=0.5)  # ⏱️ t = 0:12.00
        
        wire_height = 2
        wire_separation = 3.0
        
        wire1 = Cylinder(radius=wire_radius, height=wire_height, axis=UP)
        wire1.move_to(np.array([0, wire_separation/2 - 0.5, 0]))
        wire1.set_color(initial_color)
        
        wire2 = Cylinder(radius=wire_radius, height=wire_height, axis=DOWN)
        wire2.move_to(np.array([0, -wire_separation/2 - 0.5, 0]))
        wire2.set_color(initial_color)
        
        separated_wires = Group(wire1, wire2)
        separated_wires.add_updater(lambda m, dt: m.rotate(rotation_speed * dt, axis=UP))
        self.wait(0.5)  # ⏱️ t = 0:12.50
        self.play(FadeMeshThenUnDraw3D(switch), run_time=0.5)  # ⏱️ t = 0:13.00
        self.play(DrawMeshThenFill3D(separated_wires), run_time=0.5)  # ⏱️ t = 0:13.50
        self.wait(1)  # ⏱️ t = 0:14.00
        
        self.play(FadeOutByLetter(or_this_text), run_time=0.5)  # ⏱️ t = 0:15.00
                
        
        plates_scale_factor = 0.5
        other_scale_factor = 0.65
        
        x_positions = [-4.5, -1.5, 1.5, 4.5]
        y_offset = -0.5
        
        def create_scaled_plate_box(width, height, thickness, color):
            return create_plate_box(width, height, thickness, color)
        
        small_top_plate = create_scaled_plate_box(
            plate_width*plates_scale_factor, 
            plate_height*plates_scale_factor, 
            plate_thickness*plates_scale_factor,
            initial_color
        )
        small_top_plate.move_to(np.array([x_positions[0], plate_separation*plates_scale_factor/2 + y_offset, 0]))
        
        small_bottom_plate = create_scaled_plate_box(
            plate_width*plates_scale_factor, 
            plate_height*plates_scale_factor, 
            plate_thickness*plates_scale_factor,
            initial_color
        )
        small_bottom_plate.move_to(np.array([x_positions[0], -plate_separation*plates_scale_factor/2 + y_offset, 0]))
        
        plates_wire1 = Cylinder(radius=wire_radius*plates_scale_factor, height=wire_length*plates_scale_factor, axis=UP)
        plates_wire1.move_to(small_top_plate.get_center() + np.array([0, plate_thickness*plates_scale_factor/2 + wire_length*plates_scale_factor/2, 0]))
        plates_wire1.set_color(initial_color)
        plates_wire2 = Cylinder(radius=wire_radius*plates_scale_factor, height=wire_length*plates_scale_factor, axis=DOWN)
        plates_wire2.move_to(small_bottom_plate.get_center() + np.array([0, -plate_thickness*plates_scale_factor/2 - wire_length*plates_scale_factor/2, 0]))
        plates_wire2.set_color(initial_color)
        
        small_plates = Group(small_top_plate, small_bottom_plate, plates_wire1, plates_wire2)
        small_plates.add_updater(lambda m, dt: m.rotate(rotation_speed * dt, axis=UP))
        small_top_sphere = SphereNoArtifacts(
            radius=sphere_radius*other_scale_factor, 
            resolution=(101, 51)
        )
        small_top_sphere.move_to(np.array([x_positions[1], sphere_separation*other_scale_factor/2 + y_offset, 0]))
        small_top_sphere.set_color(initial_color)
        small_top_sphere.set_shading(reflectiveness=0.6, gloss=0.5, shadow=0.3)
        
        small_bottom_sphere = SphereNoArtifacts(
            radius=sphere_radius*other_scale_factor,
            resolution=(101, 51)
        )
        small_bottom_sphere.move_to(np.array([x_positions[1], -sphere_separation*other_scale_factor/2 + y_offset, 0]))
        small_bottom_sphere.set_color(initial_color)
        small_bottom_sphere.set_shading(reflectiveness=0.6, gloss=0.5, shadow=0.3)
        
        small_sphere_wire1 = Cylinder(radius=wire_radius*other_scale_factor, height=longer_wire_length*other_scale_factor, axis=UP)
        small_sphere_wire1.move_to(small_top_sphere.get_center() + np.array([0, sphere_radius*other_scale_factor + longer_wire_length*other_scale_factor/2, 0]))
        small_sphere_wire1.set_color(initial_color)
        small_sphere_wire2 = Cylinder(radius=wire_radius*other_scale_factor, height=longer_wire_length*other_scale_factor, axis=DOWN)
        small_sphere_wire2.move_to(small_bottom_sphere.get_center() + np.array([0, -sphere_radius*other_scale_factor - longer_wire_length*other_scale_factor/2, 0]))
        small_sphere_wire2.set_color(initial_color)
        
        small_spheres = Group(small_top_sphere, small_bottom_sphere, small_sphere_wire1, small_sphere_wire2)
        small_spheres.add_updater(lambda m, dt: m.rotate(rotation_speed * dt, axis=UP))
        small_switch_terminal_height = switch_terminal_height * other_scale_factor
        small_switch_terminal_radius = switch_terminal_radius * other_scale_factor
        small_switch_node_radius = switch_node_radius * other_scale_factor
        small_switch_lever_length = switch_lever_length * other_scale_factor
        small_switch_lever_radius = switch_lever_radius * other_scale_factor
        
        small_switch_top_terminal = Cylinder(radius=small_switch_terminal_radius, height=small_switch_terminal_height, axis=UP)
        small_switch_top_terminal.move_to(np.array([x_positions[2], sphere_separation*other_scale_factor/2 + y_offset, 0]))
        small_switch_top_terminal.set_color(initial_color)
        
        small_switch_bottom_terminal = Cylinder(radius=small_switch_terminal_radius, height=small_switch_terminal_height, axis=UP)
        small_switch_bottom_terminal.move_to(np.array([x_positions[2], -sphere_separation*other_scale_factor/2 + y_offset, 0]))
        small_switch_bottom_terminal.set_color(initial_color)
        
        small_switch_top_node = SphereNoArtifacts(radius=small_switch_node_radius, resolution=(16, 8))
        small_switch_top_node.move_to(small_switch_top_terminal.get_center() + np.array([0, -small_switch_terminal_height/2, 0]))
        small_switch_top_node.set_color(initial_color)
        small_switch_top_node.set_shading(reflectiveness=0.6, gloss=0.5, shadow=0.3)
        
        small_switch_bottom_node = SphereNoArtifacts(radius=small_switch_node_radius, resolution=(16, 8))
        small_switch_bottom_node.move_to(small_switch_bottom_terminal.get_center() + np.array([0, small_switch_terminal_height/2, 0]))
        small_switch_bottom_node.set_color(initial_color)
        small_switch_bottom_node.set_shading(reflectiveness=0.6, gloss=0.5, shadow=0.3)
        
        small_lever_start = small_switch_bottom_node.get_center()
        small_lever_dir = normalize(np.array([np.sin(lever_angle), np.cos(lever_angle), 0]))
        small_switch_lever = Cylinder(radius=small_switch_lever_radius, height=small_switch_lever_length, axis=small_lever_dir)
        small_switch_lever.move_to(small_lever_start + small_switch_lever_length/2 * small_lever_dir)
        small_switch_lever.set_color(initial_color)
        
        small_switch = Group(
            small_switch_top_terminal, small_switch_top_node,
            small_switch_bottom_terminal, small_switch_bottom_node,
            small_switch_lever
        ).scale(1.5)
        small_switch.add_updater(lambda m, dt: m.rotate(rotation_speed * dt, axis=UP))
        separated_wires.clear_updaters()
        small_wire_height = wire_height * other_scale_factor
        small_wire_separation = wire_separation * other_scale_factor
        
        small_wire1 = Cylinder(radius=wire_radius*other_scale_factor, height=small_wire_height, axis=UP)
        small_wire1.move_to(np.array([x_positions[3], small_wire_separation/2 + y_offset, 0]))
        small_wire1.set_color(initial_color)
        
        small_wire2 = Cylinder(radius=wire_radius*other_scale_factor, height=small_wire_height, axis=DOWN)
        small_wire2.move_to(np.array([x_positions[3], -small_wire_separation/2 + y_offset, 0]))
        small_wire2.set_color(initial_color)
        
        separated_wires2 = Group(small_wire1, small_wire2)
        separated_wires2.add_updater(lambda m, dt: m.rotate(rotation_speed * dt, axis=UP))
        
        all_capacitors_text = TexText("These are all capacitors...", font_size=72, color=WHITE)
        all_capacitors_text.fix_in_frame()
        all_capacitors_text.move_to([0,3,0])
        all_capacitors_text.set_color_by_gradient(vibrant_red, vibrant_blue)

        # Animation function to change colors from silver to red/blue
        def update_colors(mob, alpha: float):
            # Interpolate from initial_color (silver) to final colors
            # Top elements -> red
            for face in small_top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(initial_color, top_plate_color_final, alpha))
            plates_wire1.set_color(interpolate_color(initial_color, top_plate_color_final, alpha))
            
            # Bottom elements -> blue
            for face in small_bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(initial_color, bottom_plate_color_final, alpha))
            plates_wire2.set_color(interpolate_color(initial_color, bottom_plate_color_final, alpha))
            
            # Spheres
            small_top_sphere.set_color(interpolate_color(initial_color, top_sphere_color_final, alpha))
            small_bottom_sphere.set_color(interpolate_color(initial_color, bottom_sphere_color_final, alpha))
            small_sphere_wire1.set_color(interpolate_color(initial_color, top_sphere_color_final, alpha))
            small_sphere_wire2.set_color(interpolate_color(initial_color, bottom_sphere_color_final, alpha))
            
            # Switch
            small_switch_top_terminal.set_color(interpolate_color(initial_color, top_switch_color_final, alpha))
            small_switch_bottom_terminal.set_color(interpolate_color(initial_color, bottom_switch_color_final, alpha))
            small_switch_top_node.set_color(interpolate_color(initial_color, top_switch_color_final, alpha))
            small_switch_bottom_node.set_color(interpolate_color(initial_color, bottom_switch_color_final, alpha))
            small_switch_lever.set_color(interpolate_color(initial_color, bottom_switch_color_final, alpha))
            
            # Separated wires
            small_wire1.set_color(interpolate_color(initial_color, top_plate_color_final, alpha))
            small_wire2.set_color(interpolate_color(initial_color, bottom_plate_color_final, alpha))

        self.play(
            FadeMeshThenUnDraw3D(separated_wires, run_time=1.5),
            DrawMeshThenFill3D(small_plates, run_time=1.5),
            DrawMeshThenFill3D(small_spheres, run_time=1.5),
            DrawMeshThenFill3D(small_switch, run_time=1.5),
            DrawMeshThenFill3D(separated_wires2, run_time=1.5),
            ReplacementTransform(capacitance_text,all_capacitors_text)
        )  # ⏱️ t = 0:15.50
        
        # Animate colors from silver to red/blue
        color_animation = UpdateFromAlphaFunc(small_plates, update_colors, run_time=2.0)
        self.play(color_animation)  # ⏱️ t = 0:17.00
        
        self.wait(17)  # ⏱️ t = 0:18.00
        
        small_plates.clear_updaters()
        small_spheres.clear_updaters()
        small_switch.clear_updaters()
        separated_wires2.clear_updaters()
        
        self.play(
            FadeOut(all_capacitors_text),
            FadeMeshThenUnDraw3D(small_plates, run_time=1.5),
            FadeMeshThenUnDraw3D(small_spheres, run_time=1.5),
            FadeMeshThenUnDraw3D(small_switch, run_time=1.5),
            FadeMeshThenUnDraw3D(separated_wires2, run_time=1.5),
        )  # ⏱️ t = 0:35.00
        self.wait(0.5)  # ⏱️ t = 0:36.50

        
class Capacitor2(InteractiveScene):
    def construct(self):

        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_9_Capacitors/audio/Lecture_9_capacitance_2.mp3')        

        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        
        # Darker silvery grey metallic color for initial capacitor plates
        metallic_silver = "#808080"
        
        # Create 3D parallel plate capacitor for right side (zoomed)
        # Square plates: same width and height (depth)
        plate_width = 3.5
        plate_height = 3.5  # Same as width for square plates
        plate_thickness = 0.15
        plate_separation = 1.2
        # Store as instance variables for later access
        self.plate_separation = plate_separation
        self.plate_height = plate_height
        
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
        
        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        top_plate.move_to(np.array([4, plate_separation/2, 0]))
        
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        bottom_plate.move_to(np.array([4, -plate_separation/2, 0]))
        
        wire_length = 1.5
        wire_radius = 0.08
        
        top_wire = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire.move_to(top_plate.get_center() + np.array([0, plate_thickness/2 + wire_length/2, 0]))
        top_wire.set_color(metallic_silver)
        
        bottom_wire = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire.move_to(bottom_plate.get_center() + np.array([0, -plate_thickness/2 - wire_length/2, 0]))
        bottom_wire.set_color(metallic_silver)
        
        capacitor_3d = Group(top_plate, bottom_plate, top_wire, bottom_wire)
        
        # Fade in capacitor on right side with mesh animation
        self.play(DrawMeshThenFill3D(capacitor_3d), run_time=2)  # ⏱️ t = 0:00.00
        self.wait(4)  # ⏱️ t = 0:02.00
        # Title "Parallel plate capacitor" fixed in frame, right side, above capacitor
        title_text = TexText("Parallel plate capacitor", font_size=48, color=WHITE).set_color_by_gradient(BLUE_B,PURPLE_A,PINK)
        title_text.fix_in_frame()
        title_text.move_to(np.array([4, 3.5, 0]))
        self.play(FadeInByLetter(title_text), run_time=1)  # ⏱️ t = 0:06.00
        
        # Rotate capacitor to side-on view (vertical: wire up -> upper plate -> gap -> lower plate -> wire down)
        # This means we need to rotate around the Z-axis by 90 degrees so plates are viewed edge-on
        # self.play(
        #     Rotate(capacitor_3d, PI/2, axis=OUT, about_point=np.array([4, 0, 0])),
        #     run_time=1.5
        # )
        
        # Colors from Capacitor1 scene
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        
        # Create circuit capacitor symbol (horizontal lines for vertical circuit)
        # Capacitor is at center-left, with horizontal lines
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
        
        # Draw capacitor plates first
        self.play(FadeIn(circuit_capacitor), run_time=1)  # ⏱️ t = 0:07.00
        
        self.wait(0.5)  # ⏱️ t = 0:08.00
        
        # Create battery with + and - labels (vertical orientation, larger scale)
        battery_scale = 1.5
        # Store as instance variable for later access
        self.battery_scale = battery_scale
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
        # Store as instance variable for later access
        self.battery = battery
        
        # Add + and - labels to the right of battery
        plus_label = TexText("+", font_size=28).set_color(vibrant_red)
        plus_label.fix_in_frame()
        plus_label.move_to(np.array([-4.5, 0.4 * battery_scale, 0]))
        # Store as instance variable for later access
        self.plus_label = plus_label
        
        minus_label = TexText(r"$-$", font_size=28).set_color(vibrant_blue)
        minus_label.fix_in_frame()
        minus_label.move_to(np.array([-4.5, -0.4 * battery_scale, 0]))
        # Store as instance variable for later access
        self.minus_label = minus_label
        
        # Create wires connecting battery to capacitor in parallel (vertical circuit, larger scale)
        # Wire from battery top to top horizontal rail
        wire_battery_top = Line(
            start=np.array([-5, 0.25 * battery_scale, 0]),
            end=np.array([-5, 2.5, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_battery_top.fix_in_frame()
        
        # Wire from battery bottom to bottom horizontal rail
        wire_battery_bottom = Line(
            start=np.array([-5, -0.25 * battery_scale, 0]),
            end=np.array([-5, -2.5, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_battery_bottom.fix_in_frame()
        
        # Top horizontal wire connecting battery to capacitor
        wire_top_horizontal = Line(
            start=np.array([-5, 2.5, 0]),
            end=np.array([-2.5, 2.5, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_top_horizontal.fix_in_frame()
        
        # Bottom horizontal wire connecting battery to capacitor
        wire_bottom_horizontal = Line(
            start=np.array([-5, -2.5, 0]),
            end=np.array([-2.5, -2.5, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_bottom_horizontal.fix_in_frame()
        
        # Also need vertical wires on the right side of capacitor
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
        
        # Right side horizontal wires to complete the circuit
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
        
        # "(zoomed in)" text below title
        zoomed_text = TexText("(zoomed in)", font_size=32, color=GREY)
        zoomed_text.fix_in_frame()
        zoomed_text.move_to(np.array([4, 2.5, 0]))
        
        # Draw the rest of the circuit around the capacitor
        self.play(
            DrawBorderThenFill(circuit_wires),
            FadeInByLetter(zoomed_text),
            run_time=1
        )  # ⏱️ t = 0:08.50
        
        # === PART: CREATE PAUSE/PLAY TIMER ===
        # Initialize time tracker
        self.time_value = ValueTracker(0.0)
        
        # Create pause button (upper center)
        pause_button = Circle(radius=0.25, color=BLUE, fill_opacity=0.8)
        pause_lines = VGroup(
            Line(start=UP*0.12 + LEFT*0.06, end=DOWN*0.12 + LEFT*0.06, stroke_width=4, color=WHITE),
            Line(start=UP*0.12 + RIGHT*0.06, end=DOWN*0.12 + RIGHT*0.06, stroke_width=4, color=WHITE)
        )
        pause_symbol = VGroup(pause_button, pause_lines)
        pause_symbol.move_to(np.array([0, 3.5, 0]))
        pause_symbol.fix_in_frame()
        
        # Create time display (updating version)
        self.time_display = always_redraw(lambda: TexText(
            f"$t = {self.time_value.get_value():.1f}$ s",
            font_size=32
        ).set_color(PURPLE_A).next_to(pause_symbol, DOWN, buff=0.2))
        self.time_display.fix_in_frame()
        
        # Initial static time display for animation
        time_display_initial = TexText(
            f"$t = {self.time_value.get_value():.1f}$ s",
            font_size=32
        ).set_color(PURPLE_A).next_to(pause_symbol, DOWN, buff=0.2)
        time_display_initial.fix_in_frame()
        
        # "time" label below timer
        self.time_label = TexText("time", font_size=24, color=WHITE)
        self.time_label.next_to(time_display_initial, DOWN, buff=0.15)
        self.time_label.fix_in_frame()
        
        # Fade in battery, labels, and timer (initially paused)
        self.play(
            DrawBorderThenFill(battery),
            DrawBorderThenFill(plus_label),
            DrawBorderThenFill(minus_label),
            DrawBorderThenFill(pause_symbol),
            FadeInByLetter(time_display_initial),
            FadeInByLetter(self.time_label),
            run_time=1
        )  # ⏱️ t = 0:09.50
        
        # Replace static time display with updating version
        self.add(self.time_display)
        self.remove(time_display_initial)
        
        self.wait(0.5)  # ⏱️ t = 0:10.50
        
        # === PART: TRANSFORM PAUSE TO PLAY AND START CHARGING ===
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
        play_symbol.fix_in_frame()
        
        # Transform pause to play
        self.play(ReplacementTransform(pause_symbol, play_symbol), run_time=0.5)  # ⏱️ t = 0:11.00
        
        # === PART: CHARGE ANIMATION - Exponential charging ===
        # Exponential rate function for charging - more exponential (faster at start)
        def exponential_charge(t: float) -> float:
            """Exponential growth: 1 - exp(-kt) where k controls speed"""
            k = 5.0  # Higher k = faster charging at start (more exponential)
            return 1 - np.exp(-k * t)
        
        # Store initial wire colors
        upper_wires = VGroup(wire_battery_top, wire_top_horizontal, wire_from_cap_top, wire_right_top)
        lower_wires = VGroup(wire_battery_bottom, wire_bottom_horizontal, wire_from_cap_bottom, wire_right_bottom)
        # Store as instance variables so they can be accessed later
        self.upper_wires = upper_wires
        self.lower_wires = lower_wires
        self.top_plate = top_plate
        self.bottom_plate = bottom_plate
        self.top_wire = top_wire
        self.bottom_wire = bottom_wire
        self.cap_line_left = cap_line_left
        self.cap_line_right = cap_line_right
        
        # Animate charging: upper circuit turns red, lower turns blue (exponentially)
        def update_charging(mob, alpha: float):
            # Exponential interpolation
            exp_alpha = exponential_charge(alpha)
            
            # Interpolate upper wires to red
            for wire in upper_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            
            # Interpolate lower wires to blue
            for wire in lower_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
            
            # Interpolate capacitor plates
            # Top plate (in 3D capacitor) turns red
            for face in top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_red, exp_alpha))
            
            # Bottom plate (in 3D capacitor) turns blue
            for face in bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_blue, exp_alpha))
            
            # Top wire (3D) turns red
            top_wire.set_color(interpolate_color(metallic_silver, vibrant_red, exp_alpha))
            
            # Bottom wire (3D) turns blue
            bottom_wire.set_color(interpolate_color(metallic_silver, vibrant_blue, exp_alpha))
            
            # Circuit capacitor plates also change color
            cap_line_left.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            cap_line_right.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
        
        # Animate charging with timer running
        charging_animation = UpdateFromAlphaFunc(upper_wires, update_charging)
        self.play(
            charging_animation,
            self.time_value.animate.set_value(3.0),
            rate_func=linear,run_time=3.0
        )  # ⏱️ t = 0:11.50
        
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
        
        self.play(ReplacementTransform(play_symbol, pause_symbol_2), run_time=0.5)  # ⏱️ t = 0:14.50
        
        self.wait(5)  # ⏱️ t = 0:15.00
        
        # === PART: REPLACE BATTERY WITH LIGHTBULB ===
        # Create lightbulb symbol (circle with x in middle)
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
        
        # Fade out battery and labels, fade in lightbulb (timer still paused)
        self.play(
            FadeOut(battery),
            FadeOut(plus_label),
            FadeOut(minus_label),
            run_time=1.0
        )  # ⏱️ t = 0:20.00
        self.play(DrawBorderThenFill(lightbulb))  # ⏱️ t = 0:21.00
        self.wait(1)  # ⏱️ t = 0:22.00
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
        
        self.play(ReplacementTransform(pause_symbol_2, play_symbol_2), run_time=0.5)  # ⏱️ t = 0:23.00

        # === PART: DISCHARGE ANIMATION - Colors fade out, lightbulb glows then dims ===
        # Faster exponential decay rate function
        def exponential_decay(t: float) -> float:
            """Exponential decay for discharge - faster"""
            k = 4.0  # Faster decay
            return np.exp(-k * t)
        
        # Create radial glow effect - multiple concentric circles fading from center
        glow_layers = VGroup()
        num_glow_layers = 8
        max_glow_radius = 1.0 * battery_scale
        
        for i in range(num_glow_layers):
            # Create concentric circles that fade outward
            t = i / num_glow_layers
            radius = t * max_glow_radius
            # Opacity fades from center outward (using exponential falloff)
            base_opacity = np.exp(-t * 2.5)  # Exponential fade from center
            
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
        
        # Add bright center dot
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
            # Exponential decay interpolation - faster
            # Ensure it reaches exactly 0 at the end (alpha = 1.0)
            if alpha >= 1.0:
                decay_alpha = 0.0
            else:
                decay_alpha = exponential_decay(alpha)
            
            # Fade wires back to white
            for wire in upper_wires:
                wire.set_color(interpolate_color(vibrant_red, WHITE, 1 - decay_alpha))
            
            for wire in lower_wires:
                wire.set_color(interpolate_color(vibrant_blue, WHITE, 1 - decay_alpha))
            
            # Fade capacitor plates back to silver
            for face in top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(vibrant_red, metallic_silver, 1 - decay_alpha))
            
            for face in bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(vibrant_blue, metallic_silver, 1 - decay_alpha))
            
            top_wire.set_color(interpolate_color(vibrant_red, metallic_silver, 1 - decay_alpha))
            bottom_wire.set_color(interpolate_color(vibrant_blue, metallic_silver, 1 - decay_alpha))
            
            # Circuit capacitor plates fade back
            cap_line_left.set_color(interpolate_color(vibrant_red, WHITE, 1 - decay_alpha))
            cap_line_right.set_color(interpolate_color(vibrant_blue, WHITE, 1 - decay_alpha))
            
            # Lightbulb glow: starts at full brightness, decays exponentially
            # Decay intensity using the same exponential decay as colors
            glow_intensity = decay_alpha  # Starts at 1.0, decays to 0
            
            # Update all glow layers with decay intensity
            for i, layer in enumerate(glow_layers):
                if i < num_glow_layers:
                    # Regular glow layers
                    t = i / num_glow_layers
                    base_opacity = np.exp(-t * 2.5)
                    layer.set_fill(opacity=base_opacity * glow_intensity)
                else:
                    # Center glow
                    layer.set_fill(opacity=1.0 * glow_intensity)
            
            # Lightbulb itself - yellow when glowing, white when dim
            if glow_intensity > 0.15:
                yellow_tint = interpolate_color(WHITE, YELLOW, min(glow_intensity * 1.2, 1.0))
                lightbulb_circle.set_stroke(color=yellow_tint)
                lightbulb_cross_1.set_stroke(color=yellow_tint)
                lightbulb_cross_2.set_stroke(color=yellow_tint)
            else:
                lightbulb_circle.set_stroke(color=WHITE)
                lightbulb_cross_1.set_stroke(color=WHITE)
                lightbulb_cross_2.set_stroke(color=WHITE)
        
        # Add glow to scene (starts at full brightness)
        self.add(glow_layers)
        
        # Animate discharge - faster overall (with timer running)
        discharging_animation = UpdateFromAlphaFunc(upper_wires, update_discharging)
        self.play(
            discharging_animation,
            self.time_value.animate.set_value(5.5),  # Continue from 3.0 to 5.5
            rate_func=linear,run_time=2.5
        )  # ⏱️ t = 0:23.50
        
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
        
        self.play(ReplacementTransform(play_symbol_2, pause_symbol_3), run_time=0.5)  # ⏱️ t = 0:26.00
        
        # Clean up glow
        self.play(FadeOut(glow_layers), run_time=0.1)  # ⏱️ t = 0:26.50
        
        
        # === PART: SECOND CYCLE - HEART DEFIBRILLATOR ===
        
        # Reset timer
        self.play(self.time_value.animate.set_value(0.0), run_time=0.4)  # ⏱️ t = 0:26.60
        
        # Fade out lightbulb
        self.play(FadeOut(lightbulb), run_time=1.0)  # ⏱️ t = 0:27.00
        
        # Fade back in battery and labels (recreate battery components)
        battery_line1_2 = Line(
            start=np.array([-0.25 * battery_scale, -0.25 * battery_scale, 0]),
            end=np.array([0.25 * battery_scale, -0.25 * battery_scale, 0]),
            stroke_width=4,
            color=WHITE
        )
        battery_line2_2 = Line(
            start=np.array([-0.4 * battery_scale, -0.1 * battery_scale, 0]),
            end=np.array([0.4 * battery_scale, -0.1 * battery_scale, 0]),
            stroke_width=4,
            color=WHITE
        )
        battery_line3_2 = Line(
            start=np.array([-0.25 * battery_scale, 0.1 * battery_scale, 0]),
            end=np.array([0.25 * battery_scale, 0.1 * battery_scale, 0]),
            stroke_width=4,
            color=WHITE
        )
        battery_line4_2 = Line(
            start=np.array([-0.4 * battery_scale, 0.25 * battery_scale, 0]),
            end=np.array([0.4 * battery_scale, 0.25 * battery_scale, 0]),
            stroke_width=4,
            color=WHITE
        )
        battery_connecting_line_2 = Line(
            start=np.array([0, -0.1 * battery_scale, 0]),
            end=np.array([0, 0.1 * battery_scale, 0]),
            stroke_width=3,
            color=WHITE
        )
        
        battery_2 = VGroup(battery_line1_2, battery_line2_2, battery_line3_2, battery_line4_2, battery_connecting_line_2)
        battery_2.move_to(np.array([-5, 0, 0]))
        battery_2.fix_in_frame()
        
        plus_label_2 = TexText("+", font_size=28).set_color(vibrant_red)
        plus_label_2.fix_in_frame()
        plus_label_2.move_to(np.array([-4.5, 0.4 * battery_scale, 0]))
        
        minus_label_2 = TexText(r"$-$", font_size=28).set_color(vibrant_blue)
        minus_label_2.fix_in_frame()
        minus_label_2.move_to(np.array([-4.5, -0.4 * battery_scale, 0]))
        
        self.play(
            DrawBorderThenFill(battery_2),
            DrawBorderThenFill(plus_label_2),
            DrawBorderThenFill(minus_label_2),
            run_time=1.0
        )  # ⏱️ t = 0:28.00
        
        
        # Transform pause to play for second charging cycle
        play_symbol_3 = VGroup(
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
        play_symbol_3.move_to(pause_symbol_3.get_center())
        play_symbol_3.fix_in_frame()
        
        self.play(ReplacementTransform(pause_symbol_3, play_symbol_3), run_time=0.1)  # ⏱️ t = 0:29.00
        
        # Second charging animation (same as before)
        charging_animation_2 = UpdateFromAlphaFunc(upper_wires, update_charging)
        self.play(
            charging_animation_2,
            self.time_value.animate.set_value(3.0),
            rate_func=linear, run_time=3.0
        )  # ⏱️ t = 0:29.10
        
        # Transform play to pause
        pause_symbol_4 = VGroup(
            Circle(radius=0.25, color=BLUE, fill_opacity=0.8),
            VGroup(
                Line(start=UP*0.12 + LEFT*0.06, end=DOWN*0.12 + LEFT*0.06, stroke_width=4, color=WHITE),
                Line(start=UP*0.12 + RIGHT*0.06, end=DOWN*0.12 + RIGHT*0.06, stroke_width=4, color=WHITE)
            )
        )
        pause_symbol_4.move_to(play_symbol_3.get_center())
        pause_symbol_4.fix_in_frame()
        
        self.play(ReplacementTransform(play_symbol_3, pause_symbol_4), run_time=0.1)  # ⏱️ t = 0:32.10
        
        
        # Fade out battery and labels
        self.play(
            FadeOut(battery_2),
            FadeOut(plus_label_2),
            FadeOut(minus_label_2),
            run_time=0.5
        )  # ⏱️ t = 0:32.20
        
        # Fade in "Heart defibrillator" text where battery was
        defibrillator_text = TexText("Heart \\\\ defibrillator", font_size=36, color=WHITE)
        defibrillator_text.fix_in_frame()
        defibrillator_text.move_to(np.array([-5, 0, 0]))
        
        self.play(FadeInByLetter(defibrillator_text), run_time=0.5)  # ⏱️ t = 0:32.70
        # Transform pause to play for second discharge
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
        play_symbol_4.move_to(pause_symbol_4.get_center())
        play_symbol_4.fix_in_frame()
        
        self.play(ReplacementTransform(pause_symbol_4, play_symbol_4), run_time=0.1)  # ⏱️ t = 0:33.20
        
        # Create square-like glow effect around defibrillator text (reduced size)
        defibrillator_glow_layers = VGroup()
        num_glow_layers_2 = 6  # Fewer layers for smaller glow
        max_glow_size_2 = 0.4  # Significantly reduced from 1.2 * battery_scale
        
        # Get text bounding box dimensions for square glow
        text_width = 2.5  # Approximate width for "Heart defibrillator" text
        text_height = 1.0  # Approximate height for two-line text
        
        for i in range(num_glow_layers_2):
            # Create concentric squares that fade outward
            t = i / num_glow_layers_2
            width = text_width + t * max_glow_size_2 * 2
            height = text_height + t * max_glow_size_2 * 2
            # Opacity fades from center outward (using exponential falloff)
            base_opacity = np.exp(-t * 2.5)  # Exponential fade from center
            
            glow_layer = Rectangle(
                width=width,
                height=height,
                stroke_color=YELLOW,
                stroke_width=0,
                fill_color=YELLOW,
                fill_opacity=base_opacity
            )
            glow_layer.move_to(defibrillator_text.get_center())
            glow_layer.fix_in_frame()
            defibrillator_glow_layers.add(glow_layer)
        
        # Add bright center square (smaller)
        center_glow_2 = Rectangle(
            width=text_width * 0.2,
            height=text_height * 0.2,
            fill_color=YELLOW,
            fill_opacity=1.0,
            stroke_width=0
        )
        center_glow_2.move_to(defibrillator_text.get_center())
        center_glow_2.fix_in_frame()
        defibrillator_glow_layers.add(center_glow_2)
        
        # Second discharge animation (with text flash and glow effect for defibrillator)
        def update_discharging_2(mob, alpha: float):
            # Exponential decay interpolation - faster
            # Ensure it reaches exactly 0 at the end (alpha = 1.0)
            if alpha >= 1.0:
                decay_alpha = 0.0
            else:
                decay_alpha = exponential_decay(alpha)
            
            # Fade wires back to white
            for wire in upper_wires:
                wire.set_color(interpolate_color(vibrant_red, WHITE, 1 - decay_alpha))
            
            for wire in lower_wires:
                wire.set_color(interpolate_color(vibrant_blue, WHITE, 1 - decay_alpha))
            
            # Fade capacitor plates back to silver
            for face in top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(vibrant_red, metallic_silver, 1 - decay_alpha))
            
            for face in bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(vibrant_blue, metallic_silver, 1 - decay_alpha))
            
            top_wire.set_color(interpolate_color(vibrant_red, metallic_silver, 1 - decay_alpha))
            bottom_wire.set_color(interpolate_color(vibrant_blue, metallic_silver, 1 - decay_alpha))
            
            # Circuit capacitor plates fade back
            cap_line_left.set_color(interpolate_color(vibrant_red, WHITE, 1 - decay_alpha))
            cap_line_right.set_color(interpolate_color(vibrant_blue, WHITE, 1 - decay_alpha))
            
            # Defibrillator text flash and glow: starts bright yellow, decays exponentially
            # Decay intensity using the same exponential decay as colors
            flash_intensity = decay_alpha  # Starts at 1.0, decays to 0
            
            # Update all glow layers with decay intensity
            for i, layer in enumerate(defibrillator_glow_layers):
                if i < num_glow_layers_2:
                    # Regular glow layers
                    t = i / num_glow_layers_2
                    base_opacity = np.exp(-t * 2.5)
                    layer.set_fill(opacity=base_opacity * flash_intensity)
                else:
                    # Center glow
                    layer.set_fill(opacity=1.0 * flash_intensity)
            
            # Flash the text yellow - bright at start, then fade
            if flash_intensity > 0.15:
                # Bright yellow flash
                yellow_tint = interpolate_color(WHITE, YELLOW, min(flash_intensity * 1.2, 1.0))
                defibrillator_text.set_color(yellow_tint)
            else:
                # Fade back to white
                defibrillator_text.set_color(WHITE)
        
        # Add glow to scene (starts at full brightness)
        self.add(defibrillator_glow_layers)
        
        discharging_animation_2 = UpdateFromAlphaFunc(upper_wires, update_discharging_2)
        self.play(
            discharging_animation_2,
            self.time_value.animate.set_value(5.5),  # Continue from 3.0 to 5.5
            rate_func=linear,run_time=2.5
        )  # ⏱️ t = 0:33.30
        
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
        
        self.play(FadeOut(defibrillator_glow_layers),ReplacementTransform(play_symbol_4, pause_symbol_5), run_time=0.5)  # ⏱️ t = 0:35.80
        
        # Clean up glow        
        self.wait(1)  # ⏱️ t = 0:36.30
        
        # === PART: TRANSFORM DEFIBRILLATOR BACK TO BATTERY ===
        
        # Recreate battery components
        battery_line3 = Line(
            start=np.array([-0.25 * battery_scale, -0.25 * battery_scale, 0]),
            end=np.array([0.25 * battery_scale, -0.25 * battery_scale, 0]),
            stroke_width=4,
            color=WHITE
        )
        battery_line4 = Line(
            start=np.array([-0.4 * battery_scale, -0.1 * battery_scale, 0]),
            end=np.array([0.4 * battery_scale, -0.1 * battery_scale, 0]),
            stroke_width=4,
            color=WHITE
        )
        battery_line5 = Line(
            start=np.array([-0.25 * battery_scale, 0.1 * battery_scale, 0]),
            end=np.array([0.25 * battery_scale, 0.1 * battery_scale, 0]),
            stroke_width=4,
            color=WHITE
        )
        battery_line6 = Line(
            start=np.array([-0.4 * battery_scale, 0.25 * battery_scale, 0]),
            end=np.array([0.4 * battery_scale, 0.25 * battery_scale, 0]),
            stroke_width=4,
            color=WHITE
        )
        battery_connecting_line3 = Line(
            start=np.array([0, -0.1 * battery_scale, 0]),
            end=np.array([0, 0.1 * battery_scale, 0]),
            stroke_width=3,
            color=WHITE
        )
        
        battery_3 = VGroup(battery_line3, battery_line4, battery_line5, battery_line6, battery_connecting_line3)
        battery_3.move_to(np.array([-5, 0, 0]))
        battery_3.fix_in_frame()
        
        plus_label_3 = TexText("+", font_size=28).set_color(vibrant_red)
        plus_label_3.fix_in_frame()
        plus_label_3.move_to(np.array([-4.5, 0.4 * battery_scale, 0]))
        
        minus_label_3 = TexText(r"$-$", font_size=28).set_color(vibrant_blue)
        minus_label_3.fix_in_frame()
        minus_label_3.move_to(np.array([-4.5, -0.4 * battery_scale, 0]))
        
        # Transform defibrillator back to battery
        self.wait(5.7)  # ⏱️ t = 0:37.30

        self.play(
            ReplacementTransform(defibrillator_text, battery_3),
            run_time=1.0
        )  # ⏱️ t = 0:43.00
        self.play(
            DrawBorderThenFill(plus_label_3),
            DrawBorderThenFill(minus_label_3),
            run_time=0.5
        )  # ⏱️ t = 0:44.00
        
        # Reset timer to zero after transforming back to battery
        self.play(self.time_value.animate.set_value(0.0), run_time=0.5)  # ⏱️ t = 0:44.50
        
        # Fade out title and zoomed text
        self.play(
            FadeOutByLetter(title_text),
            FadeOutByLetter(zoomed_text),
            run_time=1.0
        )  # ⏱️ t = 0:45.00


        # Fade in "capacitance" caption (smaller font, below center, moved up and right)
        capacitance_caption = TexText("Capacitance", font_size=48, color=WHITE)
        capacitance_caption.fix_in_frame()
        capacitance_caption.move_to(np.array([0.5, -2.5, 0]))  # Moved up and right
        capacitance_caption.set_color_by_gradient(BLUE_B, PURPLE_B, PINK)
        self.play(FadeInByLetter(capacitance_caption), run_time=1)  # ⏱️ t = 0:46.00
        
        # Brief yellow rectangle border flash with fading tail surrounding the caption
        # FlashAround creates a highlight that moves around with a fading tail
        self.play(
            FlashAround(
                capacitance_caption,
                color=YELLOW,
                stroke_width=4,
                buff=0.15,
                time_width=0.3,
                run_time=0.8
            )
        )  # ⏱️ t = 0:47.00
        
        self.wait(2)  # ⏱️ t = 0:47.80
        
        # === PART: RESET TIMER AND FIRST CHARGING CYCLE ===
        # Reset timer to zero after capacitance flash
        self.play(self.time_value.animate.set_value(0.0), run_time=0.5)  # ⏱️ t = 0:49.80
        
        # Exponential rate function for charging
        def exponential_charge(t: float) -> float:
            """Exponential growth: 1 - exp(-kt) where k controls speed"""
            k = 5.0  # Higher k = faster charging at start (more exponential)
            return 1 - np.exp(-k * t)
        
        # Initialize time tracker if not already initialized
        if not hasattr(self, 'time_value'):
            self.time_value = ValueTracker(0.0)
        
        # Create charge value tracker
        self.charge_value = ValueTracker(0.0)
        max_charge = 3e-6  # 3 * 10^-6 C
        
        # Colors
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        metallic_silver = "#808080"
        
        # Get pause symbol position (should exist from Capacitor2)
        pause_pos = np.array([0, 3.5, 0]) if not hasattr(self, 'pause_symbol_5') else self.pause_symbol_5.get_center()
        
        # Transform pause to play for first charging
        play_symbol_first = VGroup(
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
        play_symbol_first.move_to(pause_pos)
        play_symbol_first.fix_in_frame()
        
        if hasattr(self, 'pause_symbol_5'):
            self.play(ReplacementTransform(self.pause_symbol_5, play_symbol_first), run_time=0.5)  # ⏱️ t = 0:50.30
        else:
            self.play(DrawBorderThenFill(play_symbol_first), run_time=0.5)  # ⏱️ t = 0:50.80
        
        # First charging animation (same as before)
        # Objects are stored as instance variables in Capacitor2, so access them directly
        def update_charging_first(mob, alpha: float):
            # Exponential interpolation
            exp_alpha = exponential_charge(alpha)
            
            # Update charge value (exponential growth)
            # Ensure it reaches exactly max_charge at the end (fix for floating point precision)
            if alpha >= 1.0:
                self.charge_value.set_value(max_charge)
            else:
                self.charge_value.set_value(max_charge * exp_alpha)
            
            # Interpolate upper wires to red
            for wire in self.upper_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            
            # Interpolate lower wires to blue
            for wire in self.lower_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
            
            # Interpolate capacitor plates
            for face in self.top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_red, exp_alpha))
            
            for face in self.bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_blue, exp_alpha))
            
            # Top wire (3D) turns red
            self.top_wire.set_color(interpolate_color(metallic_silver, vibrant_red, exp_alpha))
            
            # Bottom wire (3D) turns blue
            self.bottom_wire.set_color(interpolate_color(metallic_silver, vibrant_blue, exp_alpha))
            
            # Circuit capacitor plates also change color
            self.cap_line_left.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            self.cap_line_right.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
        
        # Animate first charging with timer running from 0 to 3.0
        # Use self.upper_wires as the mobject parameter like in the earlier working version
        charging_animation_first = UpdateFromAlphaFunc(self.upper_wires, update_charging_first, run_time=3.0)
        self.play(
            charging_animation_first,
            self.time_value.animate.set_value(3.0),
            rate_func=linear,
            run_time=3.0
        )  # ⏱️ t = 0:51.30
        
        # Transform play to pause
        pause_symbol_after_first = VGroup(
            Circle(radius=0.25, color=BLUE, fill_opacity=0.8),
            VGroup(
                Line(start=UP*0.12 + LEFT*0.06, end=DOWN*0.12 + LEFT*0.06, stroke_width=4, color=WHITE),
                Line(start=UP*0.12 + RIGHT*0.06, end=DOWN*0.12 + RIGHT*0.06, stroke_width=4, color=WHITE)
            )
        )
        pause_symbol_after_first.move_to(play_symbol_first.get_center())
        pause_symbol_after_first.fix_in_frame()
        
        self.play(ReplacementTransform(play_symbol_first, pause_symbol_after_first), run_time=0.5)  # ⏱️ t = 0:54.30
        
        self.wait(0.5)  # ⏱️ t = 0:54.80
        
        # === PART: FADE IN CHARGE LABELS ===
        
        # Helper function to format charge in LaTeX format (always in units of 10^-6 C)
        def format_charge(value):
            # Always convert to units of 10^-6 C
            # Divide by 10^-6 (multiply by 10^6) to get the coefficient
            coeff_in_micro = value * 1e6  # Convert to microcoulombs
            
            # Round to 2 decimal places
            coeff_rounded = round(coeff_in_micro, 2)
            
            # Special cases: if we're close to 3.0, 6.0, or 9.0, show exactly that
            if abs(coeff_rounded - 3.0) < 0.01:
                return "3.00"
            elif abs(coeff_rounded - 6.0) < 0.01:
                return "6.00"
            elif abs(coeff_rounded - 9.0) < 0.01:
                return "9.00"
            # Always format with 2 decimal places, even for zero
            else:
                return f"{coeff_rounded:.2f}"
        
        # Create updating charge labels (closer to plates)
        # Need plate positions - assume they exist from Capacitor2 or use defaults
        plate_height = 3.5 if not hasattr(self, 'plate_height') else self.plate_height
        top_plate_pos = np.array([4, 0.6, 0]) if not hasattr(self, 'top_plate') else self.top_plate.get_center()
        bottom_plate_pos = np.array([4, -0.6, 0]) if not hasattr(self, 'bottom_plate') else self.bottom_plate.get_center()
        
        # +Q label right above top plate
        self.q_plus_label = always_redraw(lambda: Tex(
            f"+Q = {format_charge(self.charge_value.get_value())} \\times 10^{{-6}} \\text{{ C}}",
            font_size=28
        ).set_color(vibrant_red).move_to(top_plate_pos + np.array([1.5, 0.5, 0])))
        self.q_plus_label.fix_in_frame()
        
        # -Q label right below bottom plate
        self.q_minus_label = always_redraw(lambda: Tex(
            f"-Q = {format_charge(-self.charge_value.get_value())} \\times 10^{{-6}} \\text{{ C}}",
            font_size=28
        ).set_color(vibrant_blue).move_to(bottom_plate_pos + np.array([1.5, - 0.5, 0])))
        self.q_minus_label.fix_in_frame()
        
        # Initial static versions for fade-in (at current charge value - 3.00 × 10^-6 C)
        self.charge_value.set_value(max_charge)  # Set to full charge for static display
        q_plus_label_initial = Tex(
            f"+Q = {format_charge(self.charge_value.get_value())} \\times 10^{{-6}} \\text{{ C}}",
            font_size=28
        ).set_color(vibrant_red).move_to(top_plate_pos + np.array([1.5, 0.5, 0]))
        q_plus_label_initial.fix_in_frame()
        
        q_minus_label_initial = Tex(
            f"-Q = {format_charge(-self.charge_value.get_value())} \\times 10^{{-6}} \\text{{ C}}",
            font_size=28
        ).set_color(vibrant_blue).move_to(bottom_plate_pos + np.array([1.5, - 0.5, 0]))
        q_minus_label_initial.fix_in_frame()
        
        # Fade in charge labels
        self.play(
            FadeInByLetter(q_plus_label_initial),
            FadeInByLetter(q_minus_label_initial),
            run_time=1.0
        )  # ⏱️ t = 0:55.30
        
        # Replace with updating versions
        self.add(self.q_plus_label, self.q_minus_label)
        self.remove(q_plus_label_initial, q_minus_label_initial)
        
        self.wait(0.5)  # ⏱️ t = 0:56.30
        
        # === PART: FADE IN VOLTAGE LABEL AND FLASH ===
        
        # Initialize voltage value tracker
        self.voltage_value = ValueTracker(3.00)
        
        # Battery position (assume it exists from Capacitor2)
        # Get battery position inside lambda to ensure it always tracks battery position
        def get_battery_pos():
            if hasattr(self, 'battery_3'):
                return self.battery_3.get_center()
            return np.array([-5, 0, 0])
        
        # Fade in "V = 3.00 V" to the right of the battery
        # Position it in the lambda to ensure it always stays to the right of battery
        voltage_label = always_redraw(lambda: Tex(
            f"V_{{\\text{{Battery}}}} = {self.voltage_value.get_value():.2f} \\text{{ V}}",
            font_size=28
        ).move_to(get_battery_pos() + np.array([1.7, 0, 0])).set_color(TEAL))
        voltage_label.fix_in_frame()
        
        # Initial static version for fade-in
        battery_pos_initial = get_battery_pos()
        voltage_label_initial = Tex("V_{\\text{{Battery}}} = 3.00 \\text{ V}", font_size=28, color=WHITE).set_color(TEAL)
        voltage_label_initial.fix_in_frame()
        voltage_label_initial.move_to(battery_pos_initial + np.array([1.7, 0, 0]))
        self.wait(4)  # ⏱️ t = 0:56.80
        self.play(FadeInByLetter(voltage_label_initial), run_time=1.0)  # ⏱️ t = 1:00.80
        
        # Replace with updating version
        self.add(voltage_label)
        self.remove(voltage_label_initial)
        
        
        # Flash around battery voltage label
        # self.play(
        #     FlashAround(
        #         voltage_label,
        #         color=YELLOW,
        #         stroke_width=4,
        #         buff=0.15,
        #         time_width=0.3,
        #         run_time=0.8
        #     )
        # )
        
        self.wait(1)  # ⏱️ t = 1:01.80
        
        # === PART: RESET TO ZERO AND FLASH AGAIN ===
        
        # Reset timer to zero and discharge capacitor (reset colors)
        def reset_capacitor_colors(mob, alpha: float):
            # Reset wires back to white
            if hasattr(self, 'upper_wires'):
                for wire in self.upper_wires:
                    wire.set_color(interpolate_color(vibrant_red, WHITE, alpha))
            if hasattr(self, 'lower_wires'):
                for wire in self.lower_wires:
                    wire.set_color(interpolate_color(vibrant_blue, WHITE, alpha))
            
            # Reset capacitor plates back to silver
            if hasattr(self, 'top_plate'):
                for face in self.top_plate:
                    if hasattr(face, 'set_color'):
                        face.set_color(interpolate_color(vibrant_red, metallic_silver, alpha))
            if hasattr(self, 'bottom_plate'):
                for face in self.bottom_plate:
                    if hasattr(face, 'set_color'):
                        face.set_color(interpolate_color(vibrant_blue, metallic_silver, alpha))
            
            if hasattr(self, 'top_wire'):
                self.top_wire.set_color(interpolate_color(vibrant_red, metallic_silver, alpha))
            if hasattr(self, 'bottom_wire'):
                self.bottom_wire.set_color(interpolate_color(vibrant_blue, metallic_silver, alpha))
            
            # Reset circuit capacitor plates
            if hasattr(self, 'cap_line_left'):
                self.cap_line_left.set_color(interpolate_color(vibrant_red, WHITE, alpha))
            if hasattr(self, 'cap_line_right'):
                self.cap_line_right.set_color(interpolate_color(vibrant_blue, WHITE, alpha))
            
            # Reset charge value
            self.charge_value.set_value(max_charge * (1 - alpha))
        
        self.play(
            self.time_value.animate.set_value(0.0),
            UpdateFromAlphaFunc(Group(), reset_capacitor_colors),
            run_time=0.5
        )  # ⏱️ t = 1:02.80
        
        # Immediately flash around battery voltage again
        self.play(
            FlashAround(
                voltage_label,
                color=YELLOW,
                stroke_width=4,
                buff=0.15,
                time_width=0.3,
                run_time=0.8
            )
        )  # ⏱️ t = 1:03.30
        
        # Increment voltage from 3.00 V to 6.00 V in place
        self.play(
            self.voltage_value.animate.set_value(6.00),
            run_time=1.0
        )  # ⏱️ t = 1:04.10
        
        self.wait(0.5)  # ⏱️ t = 1:05.10
        
        # === PART: SECOND CHARGING CYCLE TO 6 × 10^-6 C ===
        
        # Update max_charge to 6.00 × 10^-6 C
        max_charge_6 = 6e-6  # 6 * 10^-6 C
        
        # Reset charge to zero
        self.charge_value.set_value(0.0)
        
        # Transform pause to play for second charging
        play_symbol_second = VGroup(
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
        play_symbol_second.move_to(pause_symbol_after_first.get_center())
        play_symbol_second.fix_in_frame()
        
        self.play(ReplacementTransform(pause_symbol_after_first, play_symbol_second), run_time=0.5)  # ⏱️ t = 1:05.60
        
        # Second charging animation with charge going to 6.00 × 10^-6 C
        # Objects are stored as instance variables in Capacitor2, so access them directly
        def update_charging_6(mob, alpha: float):
            # Exponential interpolation
            exp_alpha = exponential_charge(alpha)
            
            # Update charge value (exponential growth to 6.00 × 10^-6 C)
            # Ensure it reaches exactly max_charge_6 at the end (fix for floating point precision)
            if alpha >= 1.0:
                self.charge_value.set_value(max_charge_6)
            else:
                self.charge_value.set_value(max_charge_6 * exp_alpha)
            
            # Interpolate upper wires to red
            for wire in self.upper_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            
            # Interpolate lower wires to blue
            for wire in self.lower_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
            
            # Interpolate capacitor plates
            for face in self.top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_red, exp_alpha))
            
            for face in self.bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_blue, exp_alpha))
            
            # Top wire (3D) turns red
            self.top_wire.set_color(interpolate_color(metallic_silver, vibrant_red, exp_alpha))
            
            # Bottom wire (3D) turns blue
            self.bottom_wire.set_color(interpolate_color(metallic_silver, vibrant_blue, exp_alpha))
            
            # Circuit capacitor plates also change color
            self.cap_line_left.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            self.cap_line_right.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
        
        # Animate second charging with timer running
        # Use self.upper_wires as the mobject parameter like in the earlier working version
        charging_animation_6 = UpdateFromAlphaFunc(self.upper_wires, update_charging_6, run_time=3.0)
        self.play(
            charging_animation_6,
            self.time_value.animate.set_value(3.0),
            rate_func=linear,
            run_time=3.0
        )  # ⏱️ t = 1:06.10
        
        # Transform play to pause
        pause_symbol_after_second = VGroup(
            Circle(radius=0.25, color=BLUE, fill_opacity=0.8),
            VGroup(
                Line(start=UP*0.12 + LEFT*0.06, end=DOWN*0.12 + LEFT*0.06, stroke_width=4, color=WHITE),
                Line(start=UP*0.12 + RIGHT*0.06, end=DOWN*0.12 + RIGHT*0.06, stroke_width=4, color=WHITE)
            )
        )
        pause_symbol_after_second.move_to(play_symbol_second.get_center())
        pause_symbol_after_second.fix_in_frame()
        # Store as instance variable for later access
        self.pause_symbol_after_second = pause_symbol_after_second
        
        self.play(ReplacementTransform(play_symbol_second, pause_symbol_after_second), run_time=0.5)  # ⏱️ t = 1:09.10
        
        self.wait(0.8)  # ⏱️ t = 1:09.60
        
        # === PART: FLASH AROUND CHARGE VALUES ===
        
        # Flash around both charge labels
        self.play(
            FlashAround(
                self.q_plus_label,
                color=YELLOW,
                stroke_width=4,
                buff=0.15,
                time_width=0.3,
                run_time=0.8
            ),
            FlashAround(
                self.q_minus_label,
                color=YELLOW,
                stroke_width=4,
                buff=0.15,
                time_width=0.3,
                run_time=0.8
            )
        )  # ⏱️ t = 1:10.40
        self.wait(0.4)  # ⏱️ t = 1:11.20
        self.play(
            FlashAround(
                voltage_label,
                color=YELLOW,
                stroke_width=4,
                buff=0.15,
                time_width=0.3,
                run_time=0.8
            )
        )  # ⏱️ t = 1:11.60
        
        self.wait(2.6)  # ⏱️ t = 1:12.40
        
        # === PART: MEASURE LINE AND VOLTAGE LABEL BETWEEN PLATES ===
        
        # Get plate separation and positions
        plate_separation = 1.0# if not hasattr(self, 'plate_separation') else self.plate_separation
        capacitor_center = np.array([4, 0, 0]) if not hasattr(self, 'top_plate') else self.top_plate.get_center() + np.array([0, -plate_separation/2, 0])
        
        # Draw measure line between the plates (on the 3D diagram)
        measure_line_start = np.array([4, plate_separation/2, 0])  # At top plate center
        measure_line_end = np.array([4, -plate_separation/2, 0])  # At bottom plate center
        
        measure_line = Line(
            start=measure_line_start,
            end=measure_line_end,
            stroke_color=WHITE,
            stroke_width=5
        )
        measure_line.fix_in_frame()
        
        # Add tick marks at top and bottom
        tick_length = 0.15
        tick_top = Line(
            start=measure_line_start + np.array([-tick_length/2, 0, 0]),
            end=measure_line_start + np.array([tick_length/2, 0, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        tick_top.fix_in_frame()
        
        tick_bottom = Line(
            start=measure_line_end + np.array([-tick_length/2, 0, 0]),
            end=measure_line_end + np.array([tick_length/2, 0, 0]),
            stroke_color=WHITE,
            stroke_width=3
        )
        tick_bottom.fix_in_frame()
        
        measure_line_group = VGroup(measure_line, tick_top, tick_bottom)
        
        # Fade in "V" label in Teal next to the measure line
        v_label_initial = Tex("V", font_size=32, color=TEAL).set_color(TEAL)
        v_label_initial.fix_in_frame()
        v_label_initial.move_to(measure_line_group.get_center() + np.array([0.5, 0, 0]))  # To the right of measure line
        
        self.play(
            DrawBorderThenFill(measure_line_group),
            FadeInByLetter(v_label_initial),
            run_time=1.0
        )  # ⏱️ t = 1:15.00
        
        self.wait(4.5)  # ⏱️ t = 1:16.00
        
        # Transform V to "V = V_Battery"
        v_battery_label = Tex(r"V = V_{\text{Battery}}", font_size=32, color=TEAL).set_color(TEAL)
        v_battery_label.fix_in_frame()
        v_battery_label.move_to(v_label_initial.get_center()+ np.array([0.5, 0, 0]))
        
        self.play(ReplacementTransform(v_label_initial, v_battery_label), run_time=1.0)  # ⏱️ t = 1:20.50
        
        self.wait(0.5)  # ⏱️ t = 1:21.50
        
        # Transform to show "V = 6.00 V"
        v_value_label = Tex("V = 6.00 \\text{ V}", font_size=32, color=TEAL).set_color(TEAL)
        v_value_label.fix_in_frame()
        v_value_label.move_to(v_battery_label.get_center())
        
        self.play(ReplacementTransform(v_battery_label, v_value_label), run_time=1.0)  # ⏱️ t = 1:22.00
        
        self.wait(0.5)  # ⏱️ t = 1:23.00
        
        # Fade out measure line only - KEEP the capacitor voltage label V = 6.00 V
        self.play(
            FadeOut(measure_line_group),
            run_time=0.5
        )  # ⏱️ t = 1:23.50
        
        self.wait(2)  # ⏱️ t = 1:24.00
        
        # === PART: FADE OUT V_BATTERY, REPLACE BATTERY WITH LIGHTBULB, AND DISCHARGE ===
        
        # Create a final static copy of voltage_label (V_Battery) for FadeOutByLetter
        voltage_label_final_copy = Tex(r"V_{\text{Battery}} = 6.00 \text{ V}", font_size=28, color=TEAL).set_color(TEAL)
        voltage_label_final_copy.fix_in_frame()
        voltage_label_final_copy.move_to(get_battery_pos() + np.array([1.7, 0, 0]))
        
        # Remove the updating version and add the static copy
        self.remove(voltage_label)
        self.add(voltage_label_final_copy)
        
        # Fade out battery voltage label (V_Battery) using the final copy
        
        # Get circuit battery and labels - use the stored instance variables
        # circuit_battery = self.battery
        # circuit_battery_plus = self.plus_label
        # circuit_battery_minus = self.minus_label
        
        # Store battery position
        battery_center_pos = battery_3.get_center()
        
        # Fade out circuit battery and labels, fade in lightbulb (EXACTLY like earlier in scene)
        self.play(FadeOutByLetter(voltage_label_final_copy),
            FadeOut(battery_3),
            FadeOut(plus_label_3),
            FadeOut(minus_label_3),
            run_time=1.0
        )  # ⏱️ t = 1:26.00
        
        # Create lightbulb symbol (EXACTLY like earlier in scene)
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
        lightbulb.move_to(battery_center_pos)
        lightbulb.fix_in_frame()
        
        self.play(DrawBorderThenFill(lightbulb), run_time=0.5)  # ⏱️ t = 1:27.00
        
        # Replace the capacitor plate voltage label V = 6.00 V with an updating version (WITH SAME FORMATTING)
        # Get the position where V label was (same as measure line position)
        plate_separation_discharge = self.plate_separation if hasattr(self, 'plate_separation') else 1.2
        measure_line_end_discharge = np.array([4, -plate_separation_discharge/2, 0])
        v_label_position = measure_line_group.get_center() + np.array([0.5, 0, 0])  # Same position as V between plates
        
        # Initialize voltage_c_value tracker for capacitor voltage
        if not hasattr(self, 'voltage_c_value'):
            self.voltage_c_value = ValueTracker(6.00)
        else:
            self.voltage_c_value.set_value(6.00)
        
        # Create updating V label (capacitor voltage between plates) - SAME FORMATTING as v_value_label
        self.v_label_discharge = always_redraw(lambda: Tex(
            f"V = {self.voltage_c_value.get_value():.2f} \\text{{ V}}",
            font_size=32
        ).set_color(TEAL).move_to(v_label_position + np.array([0.5, 0, 0])))
        self.v_label_discharge.fix_in_frame()
        
        # Replace the static v_value_label with the updating version
        self.remove(v_value_label)
        self.add(self.v_label_discharge)
        
        # Get pause symbol position
        pause_symbol_pos = self.pause_symbol_after_second.get_center() if hasattr(self, 'pause_symbol_after_second') else np.array([0, 3.5, 0])
        
        # Transform pause to play for discharging
        play_symbol_discharge = VGroup(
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
        play_symbol_discharge.move_to(pause_symbol_pos)
        play_symbol_discharge.fix_in_frame()
        
        self.play(ReplacementTransform(self.pause_symbol_after_second, play_symbol_discharge), run_time=0.5)  # ⏱️ t = 1:27.50
        
        # === PART: DISCHARGE ANIMATION - Identical to earlier in scene ===
        # Exponential decay rate function
        def exponential_decay(t: float) -> float:
            """Exponential decay for discharge - faster"""
            k = 4.0  # Faster decay
            return np.exp(-k * t)
        
        # Create radial glow effect - multiple concentric circles fading from center
        glow_layers = VGroup()
        num_glow_layers = 8
        max_glow_radius = 1.0 * battery_scale
        
        for i in range(num_glow_layers):
            # Create concentric circles that fade outward
            t = i / num_glow_layers
            radius = t * max_glow_radius
            # Opacity fades from center outward (using exponential falloff)
            base_opacity = np.exp(-t * 2.5)  # Exponential fade from center
            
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
        
        # Add bright center dot
        center_glow = Circle(
            radius=0.15 * battery_scale,
            fill_color=YELLOW,
            fill_opacity=1.0,
            stroke_width=0
        )
        center_glow.move_to(lightbulb.get_center())
        center_glow.fix_in_frame()
        glow_layers.add(center_glow)
        # Wait a moment before starting discharge
        # Discharge animation with Q, -Q, and V decreasing exponentially
        # Note: Q and -Q labels should already be in the scene from earlier and will update automatically
        # via always_redraw when self.charge_value changes
        max_charge_6 = 6e-6  # 6 * 10^-6 C
        def update_discharging(mob, alpha: float):
            # Exponential decay interpolation
            if alpha >= 1.0:
                decay_alpha = 0.0
            else:
                decay_alpha = exponential_decay(alpha)
            
            # Update charge value (exponential decay) - Q and -Q will update automatically via always_redraw
            self.charge_value.set_value(max_charge_6 * decay_alpha)
            
            # Update capacitor voltage (V) proportionally with charge
            self.voltage_c_value.set_value(6.00 * decay_alpha)
            
            # Fade wires back to white
            for wire in self.upper_wires:
                wire.set_color(interpolate_color(vibrant_red, WHITE, 1 - decay_alpha))
            
            for wire in self.lower_wires:
                wire.set_color(interpolate_color(vibrant_blue, WHITE, 1 - decay_alpha))
            
            # Fade capacitor plates back to silver
            for face in self.top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(vibrant_red, metallic_silver, 1 - decay_alpha))
            
            for face in self.bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(vibrant_blue, metallic_silver, 1 - decay_alpha))
            
            self.top_wire.set_color(interpolate_color(vibrant_red, metallic_silver, 1 - decay_alpha))
            self.bottom_wire.set_color(interpolate_color(vibrant_blue, metallic_silver, 1 - decay_alpha))
            
            # Circuit capacitor plates fade back
            self.cap_line_left.set_color(interpolate_color(vibrant_red, WHITE, 1 - decay_alpha))
            self.cap_line_right.set_color(interpolate_color(vibrant_blue, WHITE, 1 - decay_alpha))
            
            # Lightbulb glow: starts at full brightness, decays exponentially
            glow_intensity = decay_alpha
            
            # Update all glow layers with decay intensity
            for i, layer in enumerate(glow_layers):
                if i < num_glow_layers:
                    t = i / num_glow_layers
                    base_opacity = np.exp(-t * 2.5)
                    layer.set_fill(opacity=base_opacity * glow_intensity)
                else:
                    layer.set_fill(opacity=1.0 * glow_intensity)
            
            # Lightbulb itself - yellow when glowing, white when dim
            if glow_intensity > 0.15:
                yellow_tint = interpolate_color(WHITE, YELLOW, min(glow_intensity * 1.2, 1.0))
                lightbulb_circle.set_stroke(color=yellow_tint)
                lightbulb_cross_1.set_stroke(color=yellow_tint)
                lightbulb_cross_2.set_stroke(color=yellow_tint)
            else:
                lightbulb_circle.set_stroke(color=WHITE)
                lightbulb_cross_1.set_stroke(color=WHITE)
                lightbulb_cross_2.set_stroke(color=WHITE)
        
        # Add glow to scene (starts at full brightness)
        self.add(glow_layers)
        
        # Animate discharge - faster overall (with timer running)
        discharging_animation = UpdateFromAlphaFunc(self.upper_wires, update_discharging)
        self.play(
            discharging_animation,
            self.time_value.animate.set_value(self.time_value.get_value() + 2.5),  # Continue from current time
            rate_func=linear,
            run_time=2.5
        )  # ⏱️ t = 1:28.00
        
        # Transform play to pause
        pause_symbol_3_final = VGroup(
            Circle(radius=0.25, color=BLUE, fill_opacity=0.8),
            VGroup(
                Line(start=UP*0.12 + LEFT*0.06, end=DOWN*0.12 + LEFT*0.06, stroke_width=4, color=WHITE),
                Line(start=UP*0.12 + RIGHT*0.06, end=DOWN*0.12 + RIGHT*0.06, stroke_width=4, color=WHITE)
            )
        )
        pause_symbol_3_final.move_to(play_symbol_discharge.get_center())
        pause_symbol_3_final.fix_in_frame()
        
        self.play(ReplacementTransform(play_symbol_discharge, pause_symbol_3_final), run_time=0.5)  # ⏱️ t = 1:30.50
        
        # Clean up glow
        self.play(FadeOut(glow_layers), run_time=0.1)  # ⏱️ t = 1:31.00
        
        
        # === PART: FINAL CHARGING CYCLE ===
        
        # Reset timer to zero
        self.play(self.time_value.animate.set_value(0.0), run_time=0.5)  # ⏱️ t = 1:31.10
        
        # Fade out lightbulb
        self.play(FadeOut(lightbulb), run_time=0.5)  # ⏱️ t = 1:31.60
        
        # Recreate battery and labels (exactly like earlier in scene)
        battery_line1_final = Line(
            start=np.array([-0.25 * battery_scale, -0.25 * battery_scale, 0]),
            end=np.array([0.25 * battery_scale, -0.25 * battery_scale, 0]),
            stroke_width=4,
            color=WHITE
        )
        battery_line2_final = Line(
            start=np.array([-0.4 * battery_scale, -0.1 * battery_scale, 0]),
            end=np.array([0.4 * battery_scale, -0.1 * battery_scale, 0]),
            stroke_width=4,
            color=WHITE
        )
        battery_line3_final = Line(
            start=np.array([-0.25 * battery_scale, 0.1 * battery_scale, 0]),
            end=np.array([0.25 * battery_scale, 0.1 * battery_scale, 0]),
            stroke_width=4,
            color=WHITE
        )
        battery_line4_final = Line(
            start=np.array([-0.4 * battery_scale, 0.25 * battery_scale, 0]),
            end=np.array([0.4 * battery_scale, 0.25 * battery_scale, 0]),
            stroke_width=4,
            color=WHITE
        )
        battery_connecting_line_final = Line(
            start=np.array([0, -0.1 * battery_scale, 0]),
            end=np.array([0, 0.1 * battery_scale, 0]),
            stroke_width=3,
            color=WHITE
        )
        
        battery_final = VGroup(battery_line1_final, battery_line2_final, battery_line3_final, battery_line4_final, battery_connecting_line_final)
        battery_final.move_to(battery_center_pos)
        battery_final.fix_in_frame()
        
        plus_label_final = TexText("+", font_size=28).set_color(vibrant_red)
        plus_label_final.fix_in_frame()
        plus_label_final.move_to(np.array([-4.5, 0.4 * battery_scale, 0]))
        
        minus_label_final = TexText(r"$-$", font_size=28).set_color(vibrant_blue)
        minus_label_final.fix_in_frame()
        minus_label_final.move_to(np.array([-4.5, -0.4 * battery_scale, 0]))
        
        self.play(
            DrawBorderThenFill(battery_final),
            DrawBorderThenFill(plus_label_final),
            DrawBorderThenFill(minus_label_final),
            run_time=0.5
        )  # ⏱️ t = 1:32.10
        
        # Transform pause to play for final charging
        play_symbol_final_charge = VGroup(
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
        play_symbol_final_charge.move_to(pause_symbol_3_final.get_center())
        play_symbol_final_charge.fix_in_frame()
        
        self.play(ReplacementTransform(pause_symbol_3_final, play_symbol_final_charge), run_time=0.5)  # ⏱️ t = 1:32.60
        
        # Reset charge and voltage to zero before charging
        self.charge_value.set_value(0.0)
        self.voltage_c_value.set_value(0.0)
        
        # Exponential rate function for charging
        def exponential_charge(t: float) -> float:
            """Exponential growth: 1 - exp(-kt) where k controls speed"""
            k = 5.0  # Higher k = faster charging at start (more exponential)
            return 1 - np.exp(-k * t)
        
        # Final charging animation with Q, -Q, and V incrementing
        max_charge_final = 6e-6  # 6 * 10^-6 C
        
        def update_charging_final(mob, alpha: float):
            # Exponential interpolation
            exp_alpha = exponential_charge(alpha)
            
            # Update charge value (exponential growth)
            # Ensure it reaches exactly max_charge_final at the end (fix for floating point precision)
            if alpha >= 1.0:
                self.charge_value.set_value(max_charge_final)
            else:
                self.charge_value.set_value(max_charge_final * exp_alpha)
            
            # Update capacitor voltage (V) proportionally with charge
            if alpha >= 1.0:
                self.voltage_c_value.set_value(6.00)
            else:
                self.voltage_c_value.set_value(6.00 * exp_alpha)
            
            # Interpolate upper wires to red
            for wire in self.upper_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            
            # Interpolate lower wires to blue
            for wire in self.lower_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
            
            # Interpolate capacitor plates
            for face in self.top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_red, exp_alpha))
            
            for face in self.bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_blue, exp_alpha))
            
            # Top wire (3D) turns red
            self.top_wire.set_color(interpolate_color(metallic_silver, vibrant_red, exp_alpha))
            
            # Bottom wire (3D) turns blue
            self.bottom_wire.set_color(interpolate_color(metallic_silver, vibrant_blue, exp_alpha))
            
            # Circuit capacitor plates also change color
            self.cap_line_left.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            self.cap_line_right.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
        
        # Animate final charging with timer running from 0 to 3.0
        charging_animation_final = UpdateFromAlphaFunc(self.upper_wires, update_charging_final, run_time=3.0)
        self.play(
            charging_animation_final,
            self.time_value.animate.set_value(3.0),
            rate_func=linear,
            run_time=3.0
        )  # ⏱️ t = 1:33.10
        
        # Transform play to pause
        pause_symbol_final_after_charge = VGroup(
            Circle(radius=0.25, color=BLUE, fill_opacity=0.8),
            VGroup(
                Line(start=UP*0.12 + LEFT*0.06, end=DOWN*0.12 + LEFT*0.06, stroke_width=4, color=WHITE),
                Line(start=UP*0.12 + RIGHT*0.06, end=DOWN*0.12 + RIGHT*0.06, stroke_width=4, color=WHITE)
            )
        )
        pause_symbol_final_after_charge.move_to(play_symbol_final_charge.get_center())
        pause_symbol_final_after_charge.fix_in_frame()
        
        self.play(ReplacementTransform(play_symbol_final_charge, pause_symbol_final_after_charge), run_time=0.5)  # ⏱️ t = 1:36.10
        
        self.wait(0.5)  # ⏱️ t = 1:36.60
        
        # === PART: C = Q/V EQUATION STUFF (MOVED TO END) ===
        
        # Write the capacitance equation below the capacitance caption
        # Show as one line that transforms: C = Q/V_C -> C = (Q)/(V_C) -> C = (Q)/(V_C) = (C)
        capacitance_equation = Tex(
            r"C = \frac{Q}{V}",
            font_size=32,
            color=WHITE
        )
        # Color code: C (gradient), Q (red), V (teal)
        capacitance_equation[0].set_color(BLUE_B)  # C
        capacitance_equation[2].set_color(vibrant_red)  # C
        capacitance_equation[4].set_color(TEAL)  # C
        capacitance_equation.next_to(capacitance_caption,DOWN,buff=0.25)


        
        self.play(FadeInByLetter(capacitance_equation), run_time=1.0)  # ⏱️ t = 1:37.10
        self.wait(3)  # ⏱️ t = 1:38.10
        
        # Transform to show actual values: C = (3.00 × 10^-6 C)/(3.00 V)
        capacitance_with_values = Tex(
            r"C = \frac{6.00 \times 10^{-6} \text{ C}}{6.00 \text{ V}}",
            font_size=32,
            color=WHITE
        )
        # Color code: C (gradient), C unit (red), V unit (teal)
        capacitance_with_values[0].set_color(BLUE_B)  # C
        capacitance_with_values[2:12].set_color(vibrant_red)  # C
        capacitance_with_values[13:18].set_color(TEAL)  # C
        capacitance_with_values.move_to(capacitance_equation.get_center())

        self.play(ReplacementTransform(capacitance_equation, capacitance_with_values), run_time=1.0)  # ⏱️ t = 1:41.10
        self.wait(3)  # ⏱️ t = 1:42.10
        
        # Transform to show calculated result: C = (3.00 × 10^-6 C)/(3.00 V) = 1.00 × 10^-6 F
        capacitance_with_calc = Tex(
            r"C = \frac{6.00 \times 10^{-6} \text{ C}}{6.00 \text{ V}} = 1.00 \times 10^{-6} \text{ F}",
            font_size=32,
            color=WHITE
        ).move_to(capacitance_equation.get_center())
        # Color code: C (gradient), C unit (red), V unit (teal), result (gradient)
        capacitance_with_calc[0].set_color(BLUE_B)  # C
        capacitance_with_calc[2:12].set_color(vibrant_red)  # C
        capacitance_with_calc[13:18].set_color(TEAL)  # C
        capacitance_with_calc[19:29].set_color(BLUE_B)  # C

        self.play(ReplacementTransform(capacitance_with_values, capacitance_with_calc), run_time=1.0)  # ⏱️ t = 1:45.10

        # Add "(unit F = Farads)" text to the right of capacitance calculation
        self.farads_unit_text = TexText("(unit F = Farads)", font_size=24, color=WHITE).set_color(BLUE_B)
        self.farads_unit_text.fix_in_frame()
        self.farads_unit_text.next_to(capacitance_with_calc, RIGHT, buff=0.3).shift(0.05*DOWN)
        self.play(FadeIn(self.farads_unit_text), run_time=0.8)  # ⏱️ t = 1:46.10

        self.wait(1)  # ⏱️ t = 1:46.90
        
        # === PART: FLASH AND INCREMENT CAPACITANCE AND CHARGE ===
        
        # Flash around the calculated capacitance value (2.00 × 10^-6 F)
        # Use substring indexing to get just the result part "2.00 × 10^{-6} \text{ F}"
        try:
            result_part = capacitance_with_calc["1.00"]
            # If we got just the "2.00" part, we need to get the full result
            # Try to get a larger substring
            if len(result_part) == 1:
                # Get all parts after "= "
                result_part = VGroup(*capacitance_with_calc[len(capacitance_with_calc)-10:])
        except:
            # Fallback: get the last part of the equation
            result_part = VGroup(*capacitance_with_calc[len(capacitance_with_calc)-10:])
        
        result_part.fix_in_frame()
        
        # Flash around the result part
        self.play(
            FlashAround(
                result_part,
                color=YELLOW,
                stroke_width=4,
                buff=0.15,
                time_width=0.3,
                run_time=0.8
            )
        )  # ⏱️ t = 1:47.90
        
        # Initialize a charge increment tracker starting from 6.00 × 10^-6 C
        if not hasattr(self, 'charge_increment_value'):
            self.charge_increment_value = ValueTracker(6.00e-6)  # Start at 6.00 × 10^-6 C
        else:
            self.charge_increment_value.set_value(6.00e-6)
        
        # Helper function to format charge for display
        def format_charge_for_calc(value):
            coeff_in_micro = value * 1e6
            coeff_rounded = round(coeff_in_micro, 2)
            if abs(coeff_rounded - 6.0) < 0.01:
                return "6.00"
            elif abs(coeff_rounded - 9.0) < 0.01:
                return "9.00"
            else:
                return f"{coeff_rounded:.2f}"
        
        # Create updating capacitance equation with both charge and result varying
        # C = (Q × 10^-6 C)/(6.00 V) = (C_result) × 10^-6 F
        def create_updating_capacitance():
            charge_str = format_charge_for_calc(self.charge_increment_value.get_value())
            # Calculate capacitance: C = Q/V, but scale by factor of 2 to match display
            # When Q = 6.00, we show C = 2.00, so scale factor = 2
            # When Q = 9.00, we want to show C = 3.00
            charge_coeff = self.charge_increment_value.get_value() * 1e6
            capacitance_result = (charge_coeff / 6.0)  # Scale by 2 to match display
            # Ensure it shows exactly 2.00 or 3.00
            if abs(capacitance_result - 1.5) < 0.01:
                capacitance_str = "1.50"
            elif abs(capacitance_result - 1.0) < 0.01:
                capacitance_str = "1.00"
            else:
                capacitance_str = f"{capacitance_result:.2f}"
            
            tex = Tex(
                r"C = \frac{" + charge_str + r" \times 10^{-6} \text{ C}}{6.00 \text{ V}} = " + 
                capacitance_str + r" \times 10^{-6} \text{ F}",
                font_size=32,
                color=WHITE
            )
            tex.move_to(capacitance_with_calc.get_center())
            tex.fix_in_frame()
            
            # Color code: C (BLUE_B), charge value and C unit (vibrant_red), V unit (TEAL), result (BLUE_B)
            # Same pattern as capacitance_with_calc earlier
            if len(tex) > 0:
                tex[0].set_color(BLUE_B)  # C (first character)
            if len(tex) > 2:
                # Charge value and C unit: indices 2:12 (approximately)
                tex[2:12].set_color(vibrant_red)  # 6.00 or 9.00 × 10^{-6} \text{ C}
            if len(tex) > 13:
                # V unit: indices 13:18 (approximately)
                tex[13:18].set_color(TEAL)  # 6.00 \text{ V}
            if len(tex) > 19:
                # Result: indices 19:29 (approximately)
                tex[19:29].set_color(BLUE_B)  # 2.00 or 3.00 × 10^{-6} \text{ F}
            
            return tex
        
        self.capacitance_updating = always_redraw(create_updating_capacitance)
        self.capacitance_updating.fix_in_frame()
        
        # Update farads_unit_text position to be next to updating capacitance
        # We'll need to update its position as the capacitance updates
        def update_farads_position(mob):
            mob.next_to(self.capacitance_updating, RIGHT, buff=0.3).shift(0.05*DOWN)
        
        self.farads_unit_text.add_updater(update_farads_position)
        
        # Replace static version with updating version
        self.remove(capacitance_with_calc)
        self.add(self.capacitance_updating)
        
        # Also update the charge labels on the plates (Q and -Q)
        # These should already exist and update via always_redraw when charge_value changes
        # But we need to update charge_value to match charge_increment_value
        
        # Animate the increment: charge goes from 6.00 to 9.00, capacitance from 2.00 to 3.00
        def update_increment(mob, alpha: float):
            # Linear interpolation from 6.00 to 9.00
            new_charge = 6.00e-6 + (9.00e-6 - 6.00e-6) * alpha
            
            # Update charge increment tracker
            self.charge_increment_value.set_value(new_charge)
            
            # Update the charge labels on plates (they use self.charge_value)
            self.charge_value.set_value(new_charge)
        
        # Animate the increment
        increment_animation = UpdateFromAlphaFunc(Group(), update_increment, run_time=2.0)
        self.play(increment_animation, run_time=2.0)  # ⏱️ t = 1:48.70
        
        # Ensure final values are exactly 9.00 and 3.00
        self.charge_increment_value.set_value(9.00e-6)
        self.charge_value.set_value(9.00e-6)
        
        self.wait(6.3)  # ⏱️ t = 1:50.70
        
        # === PART: ELECTRIC FIELD STORYBOARD ===
        
        # Fade in question mark next to capacitance label
        question_mark = TexText("?", font_size=56).set_color(WHITE)
        question_mark.fix_in_frame()
        question_mark.next_to(capacitance_caption, RIGHT, buff=0.2).shift(0.05*UP)
        
        self.play(DrawBorderThenFill(question_mark), run_time=1.0)  # ⏱️ t = 1:57.00
        
        self.wait(6)  # ⏱️ t = 1:58.00
        
        # Create final copies of updater mobjects
        if hasattr(self, 'time_display'):
            time_display_final = self.time_display.copy()
            self.remove(self.time_display)
            self.add(time_display_final)
        else:
            time_display_final = None
        
        if hasattr(self, 'capacitance_updating'):
            capacitance_final = self.capacitance_updating.copy()
            self.remove(self.capacitance_updating)
            self.add(capacitance_final)
        else:
            capacitance_final = None
        
        # Remove updater from farads_unit_text and create static copy
        if hasattr(self, 'farads_unit_text'):
            self.farads_unit_text.remove_updater(update_farads_position)
            farads_unit_text_final = self.farads_unit_text.copy()
            if capacitance_final is not None:
                farads_unit_text_final.next_to(capacitance_final, RIGHT, buff=0.3).shift(0.05*DOWN)
            # Remove the updater version and add the static copy
            self.remove(self.farads_unit_text)
            self.add(farads_unit_text_final)
        else:
            farads_unit_text_final = None
        
        # Create static copies of labels and transform them to simple versions BEFORE fade out
        top_plate_center = self.top_plate.get_center()
        bottom_plate_center = self.bottom_plate.get_center()
        q_plus_final_pos = top_plate_center + np.array([-2.5, 0.5, 0])
        q_minus_final_pos = bottom_plate_center + np.array([-2.5, -0.5, 0])
        v_final_pos = (top_plate_center + bottom_plate_center) / 2 + np.array([-2.5, 0, 0])
        
        # Create static copies of the current rendered state
        q_plus_static = None
        q_minus_static = None
        v_label_static = None
        
        if hasattr(self, 'q_plus_label') and self.q_plus_label in self.mobjects:
            # Get current state by copying
            q_plus_static = self.q_plus_label.copy()
            # Remove the updater version
            self.remove(self.q_plus_label)
            # Add the static copy
            self.add(q_plus_static)
        
        if hasattr(self, 'q_minus_label') and self.q_minus_label in self.mobjects:
            q_minus_static = self.q_minus_label.copy()
            self.remove(self.q_minus_label)
            self.add(q_minus_static)
        
        if hasattr(self, 'v_label_discharge') and self.v_label_discharge in self.mobjects:
            v_label_static = self.v_label_discharge.copy()
            self.remove(self.v_label_discharge)
            self.add(v_label_static)
        
        # Create simple versions with same color coding (DO NOT add to scene yet)
        q_plus_simple = Tex("+Q", font_size=36).set_color(vibrant_red)
        q_plus_simple.fix_in_frame()
        
        q_minus_simple = Tex("-Q", font_size=36).set_color(vibrant_blue)
        q_minus_simple.fix_in_frame()
        
        v_simple = Tex("V", font_size=36).set_color(TEAL)
        v_simple.fix_in_frame()
        
        # Transform labels BEFORE fade out
        # Position simple versions at the same location as static copies
        transform_anims = []
        if q_plus_static is not None:
            q_plus_simple.move_to(q_plus_static.get_center())
            transform_anims.append(ReplacementTransform(q_plus_static, q_plus_simple))
        if q_minus_static is not None:
            q_minus_simple.move_to(q_minus_static.get_center())
            transform_anims.append(ReplacementTransform(q_minus_static, q_minus_simple))
        if v_label_static is not None:
            v_simple.move_to(v_label_static.get_center())
            transform_anims.append(ReplacementTransform(v_label_static, v_simple))
        
        if transform_anims:
            self.play(*transform_anims, run_time=1.0)  # ⏱️ t = 2:04.00
        
        # Get all mobjects except plates and transformed labels
        plates_group = Group(self.top_plate, self.bottom_plate, self.top_wire, self.bottom_wire)
        plates_family = set(plates_group.get_family())
        labels_to_keep = [q_plus_simple, q_minus_simple, v_simple]
        labels_family = set()
        for label in labels_to_keep:
            if label is not None:
                labels_family.update(label.get_family() if hasattr(label, 'get_family') else [label])
        
        # Exclude mobjects that were already removed earlier
        # These should already be gone, but exclude them explicitly to be safe
        excluded_mobjects = set()
        
        # Check for title_text, zoomed_text, and voltage_label_final_copy if they still exist
        # Look for mobjects by checking their text content using get_tex() or get_text()
        for mob in self.mobjects:
            mob_family = set(mob.get_family() if hasattr(mob, 'get_family') else [mob])
            # Check if this mobject might be one of the excluded texts
            text_to_check = ""
            try:
                # Try get_tex() for Tex/TexText objects
                if hasattr(mob, 'get_tex'):
                    text_to_check = mob.get_tex()
                # Try get_text() for Text objects
                elif hasattr(mob, 'get_text'):
                    text_to_check = mob.get_text()
                # Try tex_string attribute
                elif hasattr(mob, 'tex_string'):
                    text_to_check = mob.tex_string
            except:
                pass
            
            # Check if this matches any of the excluded texts
            if (text_to_check and 
                ("Parallel plate capacitor" in text_to_check or 
                 "(zoomed in)" in text_to_check or 
                 "zoomed in" in text_to_check or
                 "V_{\\text{Battery}}" in text_to_check or 
                 "V_\\text{Battery}" in text_to_check or 
                 "V_Battery" in text_to_check)):
                excluded_mobjects.update(mob_family)
        
        objects_to_fade = []
        for mob in self.mobjects:
            mob_family = set(mob.get_family() if hasattr(mob, 'get_family') else [mob])
            # Skip if it's in excluded mobjects, plates, or labels to keep
            if (not mob_family.intersection(plates_family) and 
                not mob_family.intersection(labels_family) and
                not mob_family.intersection(excluded_mobjects)):
                objects_to_fade.append(mob)
        
        # Add final copies to fade list
        if time_display_final is not None:
            objects_to_fade.append(time_display_final)
        if capacitance_final is not None:
            objects_to_fade.append(capacitance_final)
        if 'farads_unit_text_final' in locals() and farads_unit_text_final is not None:
            objects_to_fade.append(farads_unit_text_final)
        
        # Fade out all objects - use UnDrawBorderThenFadeFill for VMobjects, FadeOut for others
        from manimlib.mobject.types.vectorized_mobject import VMobject
        fade_animations = []
        for obj in objects_to_fade:
            if obj is not None:
                try:
                    if isinstance(obj, VMobject):
                        fade_animations.append(UnDrawBorderThenFadeFill(obj, run_time=1.5))
                    else:
                        fade_animations.append(FadeOut(obj, run_time=1.5))
                except:
                    fade_animations.append(FadeOut(obj, run_time=1.5))
        
        self.play(*fade_animations, run_time=1.5)  # ⏱️ t = 2:05.00
        
        # Group plates and wires for later rotation (but don't start rotation yet)
        # Remove individual components from scene if they're there
        if self.top_plate in self.mobjects:
            self.remove(self.top_plate)
        if self.bottom_plate in self.mobjects:
            self.remove(self.bottom_plate)
        if self.top_wire in self.mobjects:
            self.remove(self.top_wire)
        if self.bottom_wire in self.mobjects:
            self.remove(self.bottom_wire)
        
        # Create group with all capacitor components (rotation will be added later)
        self.capacitor_3d_group = Group(self.top_plate, self.bottom_plate, self.top_wire, self.bottom_wire)
        
        # Add the group to the scene
        self.add(self.capacitor_3d_group)
        
        # Shift labels to left of plates AFTER fade out
        shift_anims = []
        if q_plus_simple is not None:
            shift_anims.append(q_plus_simple.animate.move_to(q_plus_final_pos))
        if q_minus_simple is not None:
            shift_anims.append(q_minus_simple.animate.move_to(q_minus_final_pos))
        if v_simple is not None:
            shift_anims.append(v_simple.animate.move_to(v_final_pos))
        
        if shift_anims:
            self.play(*shift_anims, run_time=1.0)  # ⏱️ t = 2:06.50
        
        self.wait(2.5)  # ⏱️ t = 2:07.50
        
        # Fade in "Charge Q" on left side of screen
        charge_q_caption = TexText("Charge $Q$", font_size=56).set_color(vibrant_red)
        charge_q_caption.fix_in_frame()
        charge_q_caption.move_to(np.array([-FRAME_WIDTH/2 + 2, 2.5, 0]))  # Left side, upper
        
        # Fade in "Voltage V" near bottom of screen (left side)
        voltage_v_caption = TexText("Voltage $V$", font_size=56, color=TEAL).set_color(TEAL)
        voltage_v_caption.fix_in_frame()
        voltage_v_caption.move_to(np.array([-FRAME_WIDTH/2 + 2, -2.5, 0]))  # Left side, lower
        
        self.play(
            FadeIn(charge_q_caption),
            FadeIn(voltage_v_caption),
            run_time=1.0
        )  # ⏱️ t = 2:10.00
        
        self.wait(1)  # ⏱️ t = 2:11.00
        
        # Draw a 2D double-sided arrow pointing from charge to voltage and vice versa
        # Position arrow between the two captions (on left side now)
        arrow_start = charge_q_caption.get_bottom()
        arrow_end = voltage_v_caption.get_top()
        
        # Create double-sided arrow (two arrows pointing in opposite directions)
        arrow_down = Arrow(
            start=arrow_start + np.array([0,-0.5,0]),
            end=arrow_end,
            stroke_width=5,
            color=WHITE,
            buff=0.1
        )
        arrow_down.fix_in_frame()
        
        arrow_up = Arrow(
            start=arrow_end+ np.array([0,0.5,0]),
            end=arrow_start,
            stroke_width=5,
            color=WHITE,
            buff=0.1
        )
        arrow_up.fix_in_frame()
        
        double_arrow = VGroup(arrow_down, arrow_up)
        
        # Large question mark to the right of the arrow (further right since arrows are on left)
        large_question_mark = TexText("?", font_size=72, color=YELLOW)
        large_question_mark.fix_in_frame()
        large_question_mark.move_to((arrow_start + arrow_end) / 2 + np.array([0.5, 0, 0]))
        
        self.play(
            DrawBorderThenFill(arrow_down),
            DrawBorderThenFill(arrow_up),
            FadeIn(large_question_mark),
            run_time=1.5
        )  # ⏱️ t = 2:12.00
        
        self.wait(3.5)  # ⏱️ t = 2:13.50
        
        # ReplaceTransform the large question mark into "electric field"
        electric_field_text = TexText(r"Electric field $\vec{E}$", font_size=56, color=YELLOW).set_color(YELLOW)
        electric_field_text.fix_in_frame()
        electric_field_text.move_to(large_question_mark.get_center()+np.array([1,0,0]))
        
        # Animate out the large arrow into two small arrows
        # Small arrow from "Charge Q" to "electric field" (on left side)
        small_arrow_1 = Arrow(
            start=charge_q_caption.get_bottom(),
            end=charge_q_caption.get_bottom()+np.array([0,-2,0]),
            stroke_width=4,
            color=WHITE,
            buff=0.1
        )
        small_arrow_1.fix_in_frame()
        
        # Small arrow from "electric field" to "Voltage V" (on left side)
        small_arrow_2 = Arrow(
            start=charge_q_caption.get_bottom()+np.array([0,-2.6,0]),
            end=charge_q_caption.get_bottom()+np.array([0,-4.5,0]),
            stroke_width=4,
            color=WHITE,
            buff=0.1
        )
        small_arrow_2.fix_in_frame()
        
        # Shift electric field text right slightly (further right since on left side)
        electric_field_final_pos = electric_field_text.get_center() + np.array([0.5, 0, 0])
        
        # Generate vertical 3D arrows pointing from upper plate to lower plate
        # Arrange them in a grid over the surface of the plates
        plate_width = 3.5
        plate_height = 3.5
        plate_separation_arrows = self.plate_separation if hasattr(self, 'plate_separation') else 1.2
        plate_thickness = 0.15
        
        # Create a grid of arrows across the plate surface
        num_arrows_x = 5
        num_arrows_y = 5
        # Use smaller buffer from edges by dividing by num_arrows instead of (num_arrows + 1)
        # This positions arrows closer to plate edges
        edge_buffer = 0.15  # Small buffer from plate edges
        arrow_spacing_x = (plate_width - 2 * edge_buffer) / (num_arrows_x - 1) if num_arrows_x > 1 else 0
        arrow_spacing_y = (plate_height - 2 * edge_buffer) / (num_arrows_y - 1) if num_arrows_y > 1 else 0
        
        field_arrows_3d = Group()
        for i in range(num_arrows_x):
            for j in range(num_arrows_y):
                # Calculate position on top plate bottom surface (facing down)
                # x is along the plate width (horizontal), z is along plate height (depth)
                # Position arrows from edge to edge with small buffer
                x_offset = -plate_width/2 + edge_buffer + i * arrow_spacing_x
                z_offset = -plate_height/2 + edge_buffer + j * arrow_spacing_y
                
                # Position relative to top plate center
                # Top plate center is at [4, plate_separation/2, 0]
                # Arrow starts from bottom of top plate (y = plate_separation/2 - plate_thickness/2)
                # Arrow ends at top of bottom plate (y = -plate_separation/2 + plate_thickness/2)
                arrow_start_y = plate_separation_arrows/2 - plate_thickness/2
                arrow_end_y = -plate_separation_arrows/2 + plate_thickness/2
                
                arrow_start_3d = np.array([4 + x_offset, arrow_start_y, z_offset])
                arrow_end_3d = np.array([4 + x_offset, arrow_end_y, z_offset])
                
                # Create 3D arrow pointing downward (from top plate to bottom plate)
                field_arrow = Arrow3D(
                    start=arrow_start_3d,
                    end=arrow_end_3d,
                    thickness=0.05,
                    height=0.15,
                    base_radius=0.06,
                    color=YELLOW,
                    resolution=16
                )
                # Set color and add shading to field arrows
                field_arrow.set_color(YELLOW)
                # Apply shading to the arrow components if they exist
                if hasattr(field_arrow, 'shaft'):
                    field_arrow.shaft.set_color(YELLOW)
                    field_arrow.shaft.set_shading(reflectiveness=0.5, gloss=0.3, shadow=0.2)
                if hasattr(field_arrow, 'cone'):
                    field_arrow.cone.set_color(YELLOW)
                    field_arrow.cone.set_shading(reflectiveness=0.5, gloss=0.3, shadow=0.2)
                
                field_arrows_3d.add(field_arrow)
        
        # Animate all transformations simultaneously
            # electric_field_text.animate.move_to(electric_field_final_pos),
        self.play(
            ReplacementTransform(large_question_mark, electric_field_text),
            DrawMeshThenFill3D(field_arrows_3d),
            run_time=2.0
        )  # ⏱️ t = 2:17.00
        self.play(electric_field_text.animate.shift(1.5*LEFT),ReplacementTransform(double_arrow, VGroup(small_arrow_1, small_arrow_2)))  # ⏱️ t = 2:19.00
        self.wait(3)  # ⏱️ t = 2:20.00
        # Add field arrows to the capacitor group AFTER they're drawn
        # This ensures they're properly added and will rotate together
        if hasattr(self, 'capacitor_3d_group'):
            # Add each arrow individually to ensure they're properly part of the group
            for arrow in field_arrows_3d:
                self.capacitor_3d_group.add(arrow)
        # === PART: LECTURE 3 BOX AND CAPTION ===
        # Calculate aspect ratio of video screen
        aspect_ratio = FRAME_WIDTH / FRAME_HEIGHT
        box_width = 4.0  # Smaller width
        box_height = box_width / aspect_ratio
        
        # Create white box centered and positioned down
        lecture_box = Rectangle(
            width=box_width,
            height=box_height,
            color=WHITE,
            stroke_width=3
        )
        lecture_box.move_to(np.array([-1, -2.5, 0]))
        lecture_box.fix_in_frame()
        
        # Create caption above box
        lecture_caption = TexText("Lecture 3: Electric fields", font_size=36, color=WHITE)
        lecture_caption.fix_in_frame()
        lecture_caption.next_to(lecture_box, UP, buff=0.2)
        
        # Draw box and fade in caption simultaneously
        self.play(
            DrawBorderThenFill(lecture_box),
            FadeInByLetter(lecture_caption),
            run_time=1.5
        )  # ⏱️ t = 2:23.00
        
        self.wait(1)  # ⏱️ t = 2:24.50
        
        # Flash around electric field text
        # Field arrows are already yellow, so no need to change their color
        self.play(
            FlashAround(
                electric_field_text,
                color=YELLOW,
                stroke_width=4,
                buff=0.2,
                time_width=0.3,
                run_time=1.0
            ),
            run_time=1.0
        )  # ⏱️ t = 2:25.50
        
        self.wait(27.5)  # ⏱️ t = 2:26.50
        self.play(
            DrawMeshThenFill3D(field_arrows_3d),
            run_time=2.0
        )  # ⏱️ t = 2:54.00
        self.wait(4)  # ⏱️ t = 2:56.00
        
        # Fade out box and caption
        self.play(
            FadeOut(lecture_box),
            FadeOutByLetter(lecture_caption),
            run_time=1.0
        )  # ⏱️ t = 3:00.00
        
        # Start rotating capacitor plates and field lines together
        # Use the same rotation speed as Capacitor1 scene (10 * DEGREES per second)
        if hasattr(self, 'capacitor_3d_group'):
            rotation_speed = 10 * DEGREES
            def rotate_capacitor(m, dt):
                m.rotate(rotation_speed * dt, axis=UP)
            self.capacitor_3d_group.add_updater(rotate_capacitor)
            # Force an initial update to ensure rotation starts
            self.capacitor_3d_group.update(dt=0)
        
        # Rotate for 10 seconds
        self.wait(2)  # ⏱️ t = 3:01.00
        
        # === PART: HIGHLIGHT ARROWS FROM CHARGE TO FIELD AND FIELD TO VOLTAGE ===
        
        # Create question marks to the right of each arrow
        # Store as instance variables to ensure they can be removed later
        self.question_mark_1 = TexText("?", font_size=48, color=YELLOW)
        self.question_mark_1.fix_in_frame()
        self.question_mark_1.next_to(small_arrow_1, RIGHT, buff=0.2)
        
        self.question_mark_2 = TexText("?", font_size=48, color=YELLOW)
        self.question_mark_2.fix_in_frame()
        self.question_mark_2.next_to(small_arrow_2, RIGHT, buff=0.2)
        
        # Flash around both arrows and fade in question marks
        self.play(
            FlashAround(
                small_arrow_1,
                color=YELLOW,
                stroke_width=4,
                buff=0.15,
                time_width=0.3,
                run_time=1.0
            ),
            FlashAround(
                small_arrow_2,
                color=YELLOW,
                stroke_width=4,
                buff=0.15,
                time_width=0.3,
                run_time=1.0
            ),
            FadeIn(self.question_mark_1),
            FadeIn(self.question_mark_2),
        )  # ⏱️ t = 3:03.00
        self.wait(5)  # ⏱️ t = 3:04.00
        
        # === PART: FADE OUT ALL OBJECTS TO END SCENE ===
        
        from manimlib.mobject.types.vectorized_mobject import VMobject
        
        fade_animations_2d = []
        
        # Get capacitor group family to exclude
        capacitor_family = set()
        if hasattr(self, 'capacitor_3d_group'):
            capacitor_family = set(self.capacitor_3d_group.get_family())
        
        # Explicitly collect all 2D objects we know should be on screen
        # These variables should still be in scope
        objects_to_fade = []
        
        # Try to get the objects directly if they're in scope
        try:
            objects_to_fade.extend([charge_q_caption, voltage_v_caption, electric_field_text, 
                                   q_plus_simple, q_minus_simple, v_simple, small_arrow_1, small_arrow_2])
        except NameError:
            pass
        
        # Explicitly add question marks if they exist
        if hasattr(self, 'question_mark_1'):
            if self.question_mark_1 not in objects_to_fade:
                objects_to_fade.append(self.question_mark_1)
        if hasattr(self, 'question_mark_2'):
            if self.question_mark_2 not in objects_to_fade:
                objects_to_fade.append(self.question_mark_2)
        
        # Also check all mobjects in scene for any 2D VMobjects we might have missed
        all_mobjects = list(self.mobjects)
        for mob in all_mobjects:
            # Skip the capacitor group itself
            if hasattr(self, 'capacitor_3d_group') and mob == self.capacitor_3d_group:
                continue
            
            # Get mobject family
            mob_family = set(mob.get_family() if hasattr(mob, 'get_family') else [mob])
            
            # Skip if it's part of the capacitor group family
            if mob_family.intersection(capacitor_family):
                continue
            
            # Skip 3D objects
            if hasattr(mob, 'dim') and mob.dim == 3:
                continue
            
            # For VMobjects, add to list if not already there
            if isinstance(mob, VMobject):
                if mob not in objects_to_fade:
                    objects_to_fade.append(mob)
            # For Groups/VGroups, process their members if they're 2D
            elif isinstance(mob, (Group, VGroup)):
                # Check if this group contains 3D objects
                has_3d = False
                for submob in mob.get_family():
                    if submob in capacitor_family:
                        has_3d = True
                        break
                    if hasattr(submob, 'dim') and submob.dim == 3:
                        has_3d = True
                        break
                
                # If it's a 2D group, add its VMobject members
                if not has_3d:
                    for submob in mob.get_family():
                        if submob in capacitor_family:
                            continue
                        if hasattr(submob, 'dim') and submob.dim == 3:
                            continue
                        if isinstance(submob, VMobject) and submob not in objects_to_fade:
                            objects_to_fade.append(submob)
        
        # Create fade animations for all collected objects
        for obj in objects_to_fade:
            if obj is not None and isinstance(obj, VMobject):
                fade_animations_2d.append(UnDrawBorderThenFadeFill(obj, run_time=1.0))
        
        # Add 3D capacitor group fade out
        fade_animation_3d = None
        if hasattr(self, 'capacitor_3d_group'):
            fade_animation_3d = FadeMeshThenUnDraw3D(self.capacitor_3d_group, run_time=1.0)
        
        # Play all animations simultaneously in 1 second
        all_animations = fade_animations_2d
        if fade_animation_3d is not None:
            all_animations.append(fade_animation_3d)
        
        if all_animations:
            self.play(*all_animations, run_time=1.0)  # ⏱️ t = 3:09.00

        self.wait(0.5)  # ⏱️ t = 3:10.00


class Capacitor3(InteractiveScene):
    def construct(self):

        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_9_Capacitors/audio/Lecture_9_capacitance_3.mp3')        

        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        
        # Darker silvery grey metallic color for capacitor plates (same as Capacitor2)
        metallic_silver = "#808080"
        
        # Color scheme (same vibrant colors as Capacitor2)
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        
        # Capacitor dimensions
        plate_width = 3.5
        plate_height = 3.5
        plate_thickness = 0.15
        plate_separation = 1.2
        self.plate_separation = plate_separation
        self.plate_height = plate_height
        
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
        
        # Create capacitor in center of page
        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        top_plate.move_to(np.array([0, plate_separation/2, 0]))
        
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        bottom_plate.move_to(np.array([0, -plate_separation/2, 0]))
        
        wire_length = 1.5
        wire_radius = 0.08
        
        top_wire = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire.move_to(top_plate.get_center() + np.array([0, plate_thickness/2 + wire_length/2, 0]))
        top_wire.set_color(metallic_silver)
        
        bottom_wire = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire.move_to(bottom_plate.get_center() + np.array([0, -plate_thickness/2 - wire_length/2, 0]))
        bottom_wire.set_color(metallic_silver)
        
        capacitor_3d = Group(top_plate, bottom_plate, top_wire, bottom_wire)
        
        # Store as instance variables
        self.top_plate = top_plate
        self.bottom_plate = bottom_plate
        self.top_wire = top_wire
        self.bottom_wire = bottom_wire
        
        # Fade in capacitor in center with mesh animation
        self.play(DrawMeshThenFill3D(capacitor_3d), run_time=2)  # ⏱️ t = 0:00.00
        
        
        # Create field lines (first set - 5x5 grid)
        num_arrows_x = 5
        num_arrows_y = 5
        edge_buffer = 0.15
        arrow_spacing_x = (plate_width - 2 * edge_buffer) / (num_arrows_x - 1) if num_arrows_x > 1 else 0
        arrow_spacing_y = (plate_height - 2 * edge_buffer) / (num_arrows_y - 1) if num_arrows_y > 1 else 0
        
        field_arrows_3d = Group()
        for i in range(num_arrows_x):
            for j in range(num_arrows_y):
                x_offset = -plate_width/2 + edge_buffer + i * arrow_spacing_x
                z_offset = -plate_height/2 + edge_buffer + j * arrow_spacing_y
                
                arrow_start_y = plate_separation/2 - plate_thickness/2
                arrow_end_y = -plate_separation/2 + plate_thickness/2
                
                arrow_start_3d = np.array([0 + x_offset, arrow_start_y, z_offset])
                arrow_end_3d = np.array([0 + x_offset, arrow_end_y, z_offset])
                
                field_arrow = Arrow3D(
                    start=arrow_start_3d,
                    end=arrow_end_3d,
                    thickness=0.05,
                    height=0.15,
                    base_radius=0.06,
                    color=YELLOW,
                    resolution=16
                )
                field_arrow.set_color(YELLOW)
                if hasattr(field_arrow, 'shaft'):
                    field_arrow.shaft.set_color(YELLOW)
                    field_arrow.shaft.set_shading(reflectiveness=0.5, gloss=0.3, shadow=0.2)
                if hasattr(field_arrow, 'cone'):
                    field_arrow.cone.set_color(YELLOW)
                    field_arrow.cone.set_shading(reflectiveness=0.5, gloss=0.3, shadow=0.2)
                
                field_arrows_3d.add(field_arrow)
        
        # Store first set of field arrows for later fade out
        self.field_arrows_3d = field_arrows_3d
        
        # Draw first set of field lines
        self.play(DrawMeshThenFill3D(field_arrows_3d), run_time=2.0)  # ⏱️ t = 0:02.00
        
        
        # Create charge value tracker - start at 6.00
        self.charge_value = ValueTracker(6.00)
        
        def format_charge(value):
            return f"{abs(value):.2f}"
        
        # Create Q labels with updaters (same as Capacitor2)
        top_plate_pos = np.array([0, plate_separation/2, 0])
        bottom_plate_pos = np.array([0, -plate_separation/2, 0])
        
        # Create initial static versions for FadeInByLetter
        initial_charge = 6.00
        q_plus_label_initial = Tex(
            f"+Q = {format_charge(initial_charge)} \\times 10^{{-6}} \\text{{ C}}",
            font_size=28
        ).set_color(vibrant_red).move_to(top_plate_pos + np.array([1.5, 0.5, 0]))
        q_plus_label_initial.fix_in_frame()
        
        q_minus_label_initial = Tex(
            f"-Q = {format_charge(-initial_charge)} \\times 10^{{-6}} \\text{{ C}}",
            font_size=28
        ).set_color(vibrant_blue).move_to(bottom_plate_pos + np.array([1.5, -0.5, 0]))
        q_minus_label_initial.fix_in_frame()
        
        # Store plate references for dynamic color updates
        self.top_plate = top_plate
        self.bottom_plate = bottom_plate
        self.top_wire = top_wire
        self.bottom_wire = bottom_wire
        base_color = metallic_silver
        
        # Function to update plate colors based on charge value
        # Charge ranges from 6 to 12, map to color intensity from 0.4 to 0.8
        def update_plate_colors_from_charge():
            current_charge = self.charge_value.get_value()
            # Map charge from 6-12 to intensity from 0.4-0.8
            # At charge 6: intensity = 0.4, at charge 12: intensity = 0.8
            min_charge = 6.0
            max_charge = 12.0
            min_intensity = 0.4
            max_intensity = 0.8
            
            if current_charge <= min_charge:
                intensity = min_intensity
            elif current_charge >= max_charge:
                intensity = max_intensity
            else:
                # Linear interpolation
                intensity = min_intensity + (max_intensity - min_intensity) * ((current_charge - min_charge) / (max_charge - min_charge))
            
            top_color = interpolate_color(base_color, vibrant_red, intensity)
            bottom_color = interpolate_color(base_color, vibrant_blue, intensity)
            
            # Update all surfaces in top plate
            for surface in self.top_plate.submobjects:
                if hasattr(surface, 'set_color'):
                    surface.set_color(top_color)
            
            # Update all surfaces in bottom plate
            for surface in self.bottom_plate.submobjects:
                if hasattr(surface, 'set_color'):
                    surface.set_color(bottom_color)
            
            # Update wires
            if hasattr(self.top_wire, 'set_color'):
                self.top_wire.set_color(top_color)
            if hasattr(self.bottom_wire, 'set_color'):
                self.bottom_wire.set_color(bottom_color)
        
        # Initial color animation (charge starts at 6.0, so intensity = 0.4)
        def update_plate_colors_initial(mob, alpha):
            # Start with silver, animate to charge 6.0 colors (intensity 0.4)
            intensity = 0.4 * alpha
            top_color = interpolate_color(base_color, vibrant_red, intensity)
            bottom_color = interpolate_color(base_color, vibrant_blue, intensity)
            
            # Update all surfaces in top plate
            for surface in self.top_plate.submobjects:
                if hasattr(surface, 'set_color'):
                    surface.set_color(top_color)
            
            # Update all surfaces in bottom plate
            for surface in self.bottom_plate.submobjects:
                if hasattr(surface, 'set_color'):
                    surface.set_color(bottom_color)
            
            # Update wires
            if hasattr(self.top_wire, 'set_color'):
                self.top_wire.set_color(top_color)
            if hasattr(self.bottom_wire, 'set_color'):
                self.bottom_wire.set_color(bottom_color)
        
        # Animate plate colors simultaneously with showing labels
        dummy_color_tracker = Dot().set_opacity(0)
        self.add(dummy_color_tracker)
        
        # Fade in initial labels by letter and animate plate colors simultaneously
        self.play(
            FadeInByLetter(q_plus_label_initial),
            FadeInByLetter(q_minus_label_initial),
            UpdateFromAlphaFunc(dummy_color_tracker, update_plate_colors_initial),
            run_time=1
        )  # ⏱️ t = 0:04.00
        self.remove(dummy_color_tracker)
        
        # Set initial colors (charge = 6.0, intensity = 0.4)
        update_plate_colors_from_charge()
        
        
        # Create updater versions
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
        
        # Replace static versions with updater versions
        self.play(
            ReplacementTransform(q_plus_label_initial, self.q_plus_label),
            ReplacementTransform(q_minus_label_initial, self.q_minus_label),
            run_time=0.1
        )  # ⏱️ t = 0:05.00
        
        self.wait(1)  # ⏱️ t = 0:05.10
        
        # Flash highlight the two charge variables
        self.play(
            FlashAround(self.q_plus_label, color=YELLOW, run_time=0.8),
            FlashAround(self.q_minus_label, color=YELLOW, run_time=0.8),
        )  # ⏱️ t = 0:06.10
        self.wait(1)  # ⏱️ t = 0:06.90

        
        # Create second set of field lines (offset grid for increased density)
        # This will be faded in as charge increases
        field_arrows_3d_second = Group()
        # Offset the second grid by half spacing to interleave with first set
        for i in range(num_arrows_x):
            for j in range(num_arrows_y):
                # Offset by half spacing
                x_offset = -plate_width/2 + edge_buffer + i * arrow_spacing_x + arrow_spacing_x / 2
                z_offset = -plate_height/2 + edge_buffer + j * arrow_spacing_y + arrow_spacing_y / 2
                
                # Clamp to plate boundaries
                x_offset = max(-plate_width/2 + edge_buffer, min(plate_width/2 - edge_buffer, x_offset))
                z_offset = max(-plate_height/2 + edge_buffer, min(plate_height/2 - edge_buffer, z_offset))
                
                arrow_start_y = plate_separation/2 - plate_thickness/2
                arrow_end_y = -plate_separation/2 + plate_thickness/2
                
                arrow_start_3d = np.array([0 + x_offset, arrow_start_y, z_offset])
                arrow_end_3d = np.array([0 + x_offset, arrow_end_y, z_offset])
                
                field_arrow = Arrow3D(
                    start=arrow_start_3d,
                    end=arrow_end_3d,
                    thickness=0.05,
                    height=0.15,
                    base_radius=0.06,
                    color=YELLOW,
                    resolution=16
                )
                field_arrow.set_color(YELLOW)
                field_arrow.set_opacity(0)  # Start invisible
                if hasattr(field_arrow, 'shaft'):
                    field_arrow.shaft.set_color(YELLOW)
                    field_arrow.shaft.set_shading(reflectiveness=0.5, gloss=0.3, shadow=0.2)
                if hasattr(field_arrow, 'cone'):
                    field_arrow.cone.set_color(YELLOW)
                    field_arrow.cone.set_shading(reflectiveness=0.5, gloss=0.3, shadow=0.2)
                
                field_arrows_3d_second.add(field_arrow)
        
        # Store as instance variable for later updates
        self.field_arrows_3d_second = field_arrows_3d_second
        
        # Add second set to scene (but invisible)
        self.add(field_arrows_3d_second)
        
        # Incrementally increase charge and simultaneously fade in second set of field lines
        start_charge = 6.00
        end_charge = 12.00
        duration = 3.0
        
        def update_charge_and_field_lines(mob, alpha):
            # Update charge value
            current_charge = interpolate(start_charge, end_charge, alpha)
            self.charge_value.set_value(current_charge)
            
            # Update plate colors based on charge
            update_plate_colors_from_charge()
            
            # Update opacity of second set of field lines
            for arrow in self.field_arrows_3d_second:
                arrow.set_opacity(alpha)
        
        # Create a dummy mobject to track the animation
        dummy_tracker = Dot().set_opacity(0)
        self.add(dummy_tracker)
        
        self.play(
            UpdateFromAlphaFunc(dummy_tracker, update_charge_and_field_lines),
            run_time=3.0
        )  # ⏱️ t = 0:07.90
        
        self.remove(dummy_tracker)
        
        # Ensure final values
        self.charge_value.set_value(end_charge)
        update_plate_colors_from_charge()  # Update plate colors to match final charge
        for arrow in self.field_arrows_3d_second:
            arrow.set_opacity(1.0)
        
        self.wait(1)  # ⏱️ t = 0:10.90
        
        # === PART: LARGER CHARGE Q AND ELECTRIC FIELD E ===
        
        # Fade in "Larger charge Q" text
        larger_charge_text = TexText(r"Larger \\ charge $Q$", font_size=48, color=vibrant_red).set_color(vibrant_red)
        larger_charge_text.fix_in_frame()
        larger_charge_text.move_to(np.array([-FRAME_WIDTH/2 + 2, 2.5, 0]))  # Left side, upper
        
        self.play(FadeInByLetter(larger_charge_text), run_time=1)  # ⏱️ t = 0:11.90
        
        
        # Draw arrow pointing down
        arrow_start = larger_charge_text.get_bottom()+ np.array([0, -0.15, 0])
        arrow_end = larger_charge_text.get_bottom() + np.array([0, -1.5, 0])
        larger_charge_arrow = Arrow(
            start=arrow_start,
            end=arrow_end,
            stroke_width=5,
            color=WHITE,
            buff=0.1
        )
        larger_charge_arrow.fix_in_frame()
        
        self.play(DrawBorderThenFill(larger_charge_arrow), run_time=1.0)  # ⏱️ t = 0:12.90
        
        
        # Write "Larger electric field E" below the arrow
        larger_field_text = TexText("Larger \\\\ electric field $\\vec{E}$", font_size=48, color=YELLOW).set_color(YELLOW)
        larger_field_text.fix_in_frame()
        larger_field_text.move_to(arrow_end + np.array([0, -0.8, 0]))
        
        self.play(FadeInByLetter(larger_field_text), run_time=1)  # ⏱️ t = 0:13.90
        
        self.wait(4)  # ⏱️ t = 0:14.90
        
        # === PART: LECTURE 4 AND EQUATION ===
        
        # Write "Lecture 4: Potential:" in upper right
        lecture4_title = TexText(r"Size of voltage:", font_size=36, color=WHITE)
        lecture4_title.fix_in_frame()
        lecture4_title.move_to(np.array([FRAME_WIDTH/2 - 2, FRAME_HEIGHT/2 - 1, 0]))
        
        # Write equation V = -\int E \cdot dr below title
        v_equation = Tex(r"V = \int \vec{E} \cdot d\vec{r}", font_size=32, color=WHITE)
        v_equation.fix_in_frame()
        v_equation.next_to(lecture4_title, DOWN, buff=0.3)
        
        
        # Color code the equation
        if len(v_equation) > 0:
            v_equation[0].set_color(TEAL)  # V
        if len(v_equation) > 3:
            v_equation[3:5].set_color(YELLOW)  # E
        if len(v_equation) > 6:
            v_equation[6:9].set_color(GOLD)  # r
        
        self.play(
            FadeInByLetter(lecture4_title),
            run_time=1.0
        )  # ⏱️ t = 0:18.90
        self.play(FadeInByLetter(v_equation), run_time=1)  # ⏱️ t = 0:19.90
        
        self.wait(6.6)  # ⏱️ t = 0:20.90
        
        # === PART: CREATE GRAPH AXES ===
        
        # Position axes to the right of capacitor plates
        # Capacitor center is at x=0, so place axes to the right
        axes_x_pos = 4.5  # To the right of capacitor (moved further right)
        axes_center = np.array([axes_x_pos, 0, 0])
        
        # Plate separation is 1.2, so r axis should be that length, pointing down
        # Create axes: E (horizontal, pointing right) and r (vertical, pointing down)
        # Create axes with r on y-axis (vertical, pointing down) and E on x-axis (horizontal)
        # y_range should be negative to represent r going from 0 (top) to d (bottom)
        e_r_axes = Axes(
            x_range=[0, 3, 1],  # E values (horizontal, pointing right)
            y_range=[-plate_separation, 0, 0.5],  # r values (vertical, pointing down, length = plate_separation)
            axis_config={"color": GREY, "stroke_width": 2},
            width=2.0,
            height=plate_separation,
        ).move_to(axes_center)
        
        e_r_axes.fix_in_frame()
        
        # Label axes: E (x-axis, pointing right) and r (y-axis, pointing down)
        e_label = Tex(r"|\vec{E}|", font_size=24, color=YELLOW).set_color(YELLOW)
        e_label.fix_in_frame()
        e_label.next_to(e_r_axes.get_x_axis().get_end(), DOWN, buff=0.2)
        
        r_label = Tex(r"|\vec{r}|", font_size=24, color=GOLD).set_color(GOLD)
        r_label.fix_in_frame()
        r_label.next_to(e_r_axes.get_y_axis().get_start(), DOWN, buff=0.2)
        
        self.play(
            DrawBorderThenFill(e_r_axes),
            FadeInByLetter(e_label),
            FadeInByLetter(r_label),
            run_time=1.5
        )  # ⏱️ t = 0:27.50
        
        self.wait(0.5)  # ⏱️ t = 0:29.00
        
        # Draw electric field line on graph (vertical line, constant E)
        # For parallel plates, E is constant, so it's a vertical line
        # Initial E value is double (2.0) - will decrease to 1.0 later
        e_constant_value_initial = 2.0  # Double the initial size
        e_line_start = e_r_axes.coords_to_point(e_constant_value_initial, -plate_separation)
        e_line_end = e_r_axes.coords_to_point(e_constant_value_initial, 0)
        
        e_line_graph = Line(
            start=e_line_start,
            end=e_line_end,
            color=YELLOW,
            stroke_width=3
        )
        e_line_graph.fix_in_frame()
        self.e_line_graph = e_line_graph  # Store for later updates
        self.e_r_axes = e_r_axes  # Store axes reference
        self.plate_separation_graph = plate_separation  # Store for later
        
        self.play(DrawBorderThenFill(e_line_graph), run_time=1.0)  # ⏱️ t = 0:29.50
        
        self.wait(0.5)  # ⏱️ t = 0:30.50
        
        # Fill area between the curve and axes with Teal/Blue gradient
        # Area points: bottom left, along the line, top right, back to origin
        area_points = []
        area_points.append(e_r_axes.coords_to_point(0, 0))  # Top left (origin)
        area_points.append(e_r_axes.coords_to_point(e_constant_value_initial, 0))  # Top right
        area_points.append(e_r_axes.coords_to_point(e_constant_value_initial, -plate_separation))  # Bottom right
        area_points.append(e_r_axes.coords_to_point(0, -plate_separation))  # Bottom left
        
        area_under_curve = Polygon(*area_points, color=TEAL, fill_opacity=0.6, stroke_width=0)
        area_under_curve.set_color_by_gradient(TEAL, BLUE)
        area_under_curve.fix_in_frame()
        self.area_under_curve = area_under_curve  # Store for later updates
        
        # Create V symbol to fade in the area
        v_symbol = Tex("V", font_size=36, color=TEAL).set_color(WHITE)
        v_symbol.fix_in_frame()
        v_symbol.move_to(area_under_curve.get_center())
        self.v_symbol = v_symbol  # Store for later updates
        
        # Simultaneously fade in area and V symbol
        self.play(
            FadeIn(area_under_curve),
            FadeIn(v_symbol),
            run_time=1.5
        )  # ⏱️ t = 0:31.00
        
        self.wait(2.5)  # ⏱️ t = 0:32.50
        
        # === PART: DECREASE CHARGE, FIELD LINES, AND GRAPH ===
        
        # Decrease charge from 12 to 6, fade out extra field lines, decrease graph
        charge_decrease_start = 12.00
        charge_decrease_end = 6.00
        e_decrease_start = 2.0
        e_decrease_end = 1.0
        duration_decrease = 3.0
        
        def update_decrease(mob, alpha):
            # Update charge value (from 12 to 6)
            current_charge = interpolate(charge_decrease_start, charge_decrease_end, alpha)
            self.charge_value.set_value(current_charge)
            
            # Update plate colors based on charge
            update_plate_colors_from_charge()
            
            # Update opacity of second set of field lines (fade out)
            current_opacity = interpolate(1.0, 0.0, alpha)
            for arrow in self.field_arrows_3d_second:
                arrow.set_opacity(current_opacity)
            
            # Update E value on graph (from 2.0 to 1.0)
            current_e = interpolate(e_decrease_start, e_decrease_end, alpha)
            
            # Update E line position
            new_start = self.e_r_axes.coords_to_point(current_e, -self.plate_separation_graph)
            new_end = self.e_r_axes.coords_to_point(current_e, 0)
            self.e_line_graph.put_start_and_end_on(new_start, new_end)
            
            # Update area under curve
            new_area_points = []
            new_area_points.append(self.e_r_axes.coords_to_point(0, 0))
            new_area_points.append(self.e_r_axes.coords_to_point(current_e, 0))
            new_area_points.append(self.e_r_axes.coords_to_point(current_e, -self.plate_separation_graph))
            new_area_points.append(self.e_r_axes.coords_to_point(0, -self.plate_separation_graph))
            
            # Create new polygon with updated points
            self.area_under_curve.set_points_as_corners(new_area_points)
            
            # Update V symbol position
            self.v_symbol.move_to(self.area_under_curve.get_center())
        
        dummy_decrease = Dot().set_opacity(0)
        self.add(dummy_decrease)
        self.play(
            UpdateFromAlphaFunc(dummy_decrease, update_decrease),
            run_time=3.0
        )  # ⏱️ t = 0:35.00
        self.remove(dummy_decrease)
        
        # Ensure final values
        self.charge_value.set_value(charge_decrease_end)
        update_plate_colors_from_charge()  # Update plate colors to match final charge
        for arrow in self.field_arrows_3d_second:
            arrow.set_opacity(0.0)
        
        # Set final graph positions
        final_e_start = self.e_r_axes.coords_to_point(e_decrease_end, -self.plate_separation_graph)
        final_e_end = self.e_r_axes.coords_to_point(e_decrease_end, 0)
        self.e_line_graph.put_start_and_end_on(final_e_start, final_e_end)
        
        final_area_points = []
        final_area_points.append(self.e_r_axes.coords_to_point(0, 0))
        final_area_points.append(self.e_r_axes.coords_to_point(e_decrease_end, 0))
        final_area_points.append(self.e_r_axes.coords_to_point(e_decrease_end, -self.plate_separation_graph))
        final_area_points.append(self.e_r_axes.coords_to_point(0, -self.plate_separation_graph))
        self.area_under_curve.set_points_as_corners(final_area_points)
        self.v_symbol.move_to(self.area_under_curve.get_center())
        
        self.wait(1)  # ⏱️ t = 0:38.00
        
        # === PART: REVERSE - INCREASE CHARGE, FIELD LINES, AND GRAPH ===
        
        # Increase charge from 6 to 12, fade in extra field lines, increase graph
        charge_increase_start = 6.00
        charge_increase_end = 12.00
        e_increase_start = 1.0
        e_increase_end = 2.0
        duration_increase = 3.0
        
        def update_increase(mob, alpha):
            # Update charge value (from 6 to 12)
            current_charge = interpolate(charge_increase_start, charge_increase_end, alpha)
            self.charge_value.set_value(current_charge)
            
            # Update plate colors based on charge
            update_plate_colors_from_charge()
            
            # Update opacity of second set of field lines (fade in)
            current_opacity = interpolate(0.0, 1.0, alpha)
            for arrow in self.field_arrows_3d_second:
                arrow.set_opacity(current_opacity)
            
            # Update E value on graph (from 1.0 to 2.0)
            current_e = interpolate(e_increase_start, e_increase_end, alpha)
            
            # Update E line position
            new_start = self.e_r_axes.coords_to_point(current_e, -self.plate_separation_graph)
            new_end = self.e_r_axes.coords_to_point(current_e, 0)
            self.e_line_graph.put_start_and_end_on(new_start, new_end)
            
            # Update area under curve
            new_area_points = []
            new_area_points.append(self.e_r_axes.coords_to_point(0, 0))
            new_area_points.append(self.e_r_axes.coords_to_point(current_e, 0))
            new_area_points.append(self.e_r_axes.coords_to_point(current_e, -self.plate_separation_graph))
            new_area_points.append(self.e_r_axes.coords_to_point(0, -self.plate_separation_graph))
            
            self.area_under_curve.set_points_as_corners(new_area_points)
            
            # Update V symbol position
            self.v_symbol.move_to(self.area_under_curve.get_center())
        
        dummy_increase = Dot().set_opacity(0)
        self.add(dummy_increase)
        self.play(
            UpdateFromAlphaFunc(dummy_increase, update_increase),
            run_time=3.0
        )  # ⏱️ t = 0:39.00
        self.remove(dummy_increase)
        
        # Ensure final values
        self.charge_value.set_value(charge_increase_end)
        update_plate_colors_from_charge()  # Update plate colors to match final charge (maximum intensity at 12.0)
        for arrow in self.field_arrows_3d_second:
            arrow.set_opacity(1.0)
        
        # Set final graph positions
        final_e_start = self.e_r_axes.coords_to_point(e_increase_end, -self.plate_separation_graph)
        final_e_end = self.e_r_axes.coords_to_point(e_increase_end, 0)
        self.e_line_graph.put_start_and_end_on(final_e_start, final_e_end)
        
        final_area_points = []
        final_area_points.append(self.e_r_axes.coords_to_point(0, 0))
        final_area_points.append(self.e_r_axes.coords_to_point(e_increase_end, 0))
        final_area_points.append(self.e_r_axes.coords_to_point(e_increase_end, -self.plate_separation_graph))
        final_area_points.append(self.e_r_axes.coords_to_point(0, -self.plate_separation_graph))
        self.area_under_curve.set_points_as_corners(final_area_points)
        self.v_symbol.move_to(self.area_under_curve.get_center())
        

        
        # === PART: LARGER VOLTAGE V TEXT ===
        
        # Fade in "Larger Voltage V" text below "Larger electric field E"
        larger_voltage_text = TexText("Larger \\\\ voltage $V$", font_size=48, color=TEAL).set_color(TEAL)
        larger_voltage_text.fix_in_frame()
        # Position below the "Larger electric field E" text
        larger_voltage_text.move_to(larger_field_text.get_bottom() + np.array([0, -2.5, 0]))
        
        # Draw arrow pointing down to the voltage text
        voltage_arrow_start = larger_field_text.get_bottom()+np.array([0,-0.25,0])
        voltage_arrow_end = larger_voltage_text.get_top()
        larger_voltage_arrow = Arrow(
            start=voltage_arrow_start,
            end=voltage_arrow_end,
            stroke_width=5,
            color=WHITE,
            buff=0.1
        )
        larger_voltage_arrow.fix_in_frame()
        
        self.play(
            DrawBorderThenFill(larger_voltage_arrow),
            FadeInByLetter(larger_voltage_text),
            run_time=1.5
        )  # ⏱️ t = 0:42.00
        self.wait(2.5)  # ⏱️ t = 0:43.50

        self.play(
            FlashAround(
                self.q_plus_label,
                color=YELLOW,
                stroke_width=4,
                buff=0.15,
                time_width=0.3,
                run_time=0.8
            ),
            FlashAround(
                self.q_minus_label,
                color=YELLOW,
                stroke_width=4,
                buff=0.15,
                time_width=0.3,
                run_time=0.8
            )
        )  # ⏱️ t = 0:46.00


        self.wait(6.2)  # ⏱️ t = 0:46.80

        self.play(
            FlashAround(
                larger_charge_text,
                color=YELLOW,
                stroke_width=4,
                buff=0.15,
                time_width=0.3,
                run_time=0.8
            )
        )  # ⏱️ t = 0:53.00
        self.wait(1.2)  # ⏱️ t = 0:53.80
        self.play(
            FlashAround(
                larger_field_text,
                color=YELLOW,
                stroke_width=4,
                buff=0.15,
                time_width=0.3,
                run_time=0.8
            )
        )  # ⏱️ t = 0:55.00
        self.wait(0.7)  # ⏱️ t = 0:55.80
        self.play(
            FlashAround(
                larger_voltage_text,
                color=YELLOW,
                stroke_width=4,
                buff=0.15,
                time_width=0.3,
                run_time=0.8
            )
        )  # ⏱️ t = 0:56.50
        
        self.wait(11.7)  # ⏱️ t = 0:57.30
        
        # === PART: MOVE EQUATION AND SHOW TRANSFORMATIONS ===
        
        # Calculate position closer to the arrow (further left)
        # The arrow goes from larger_field_text to larger_voltage_text
        # Position equation closer to this arrow
        arrow_midpoint = (voltage_arrow_start + voltage_arrow_end) / 2
        equation_target_pos = arrow_midpoint + np.array([1.5, 0, 0])  # Closer to arrow (moved left from 2.5 to 1.0)
        
        # Move equation to new position
        v_equation_new_pos = v_equation.copy()
        v_equation_new_pos.move_to(equation_target_pos)
        
        # Create "Exact definition:" label
        exact_def_label = TexText("Exact definition:", font_size=24, color=WHITE)
        exact_def_label.fix_in_frame()
        exact_def_label.next_to(v_equation_new_pos, UP, buff=0.2)
        
        self.play(
            Transform(v_equation, v_equation_new_pos),
            FadeOutByLetter(lecture4_title),
            FadeInByLetter(exact_def_label),
            run_time=1.5
        )  # ⏱️ t = 1:09.00
        
        self.wait(1.5)  # ⏱️ t = 1:10.50
        
        # Transform equation to include minus sign (at same position)
        v_equation_with_minus = Tex(r"V = -\int \vec{E} \cdot d\vec{r}", font_size=32, color=WHITE)
        v_equation_with_minus.fix_in_frame()
        v_equation_with_minus.move_to(equation_target_pos)  # Use same position
        
        # Color code the equation with minus
        if len(v_equation_with_minus) > 0:
            v_equation_with_minus[0].set_color(TEAL)  # V
        if len(v_equation_with_minus) > 4:
            v_equation_with_minus[4:6].set_color(YELLOW)  # E
        if len(v_equation_with_minus) > 7:
            v_equation_with_minus[7:10].set_color(GOLD)  # r
        
        self.play(
            ReplacementTransform(v_equation, v_equation_with_minus),
            run_time=1.0
        )  # ⏱️ t = 1:12.00
        
        self.wait(4)  # ⏱️ t = 1:13.00
        
        # Transform "Exact definition:" to "Conventionally:" and remove minus sign
        conventional_label = TexText("Conventionally:", font_size=24, color=WHITE)
        conventional_label.fix_in_frame()
        conventional_label.move_to(exact_def_label.get_center())
        
        # Transform back to equation without minus (at same position)
        v_equation_final = Tex(r"V = \int \vec{E} \cdot d\vec{r}", font_size=32, color=WHITE)
        v_equation_final.fix_in_frame()
        v_equation_final.move_to(equation_target_pos)  # Use same position
        
        # Color code the final equation
        if len(v_equation_final) > 0:
            v_equation_final[0].set_color(TEAL)  # V
        if len(v_equation_final) > 3:
            v_equation_final[3:5].set_color(YELLOW)  # E
        if len(v_equation_final) > 6:
            v_equation_final[6:9].set_color(GOLD)  # r
        
        self.play(
            ReplacementTransform(exact_def_label, conventional_label),
            ReplacementTransform(v_equation_with_minus, v_equation_final),
            run_time=1.5
        )  # ⏱️ t = 1:17.00
        
        self.wait(1)  # ⏱️ t = 1:18.50
        
        # === PART: ADD QUESTION MARK TO ARROW FROM CHARGE TO FIELD ===
        
        # Create large question mark to the right of the arrow from charge to electric field
        question_mark = TexText("?", font_size=72, color=YELLOW).set_color(YELLOW)
        question_mark.fix_in_frame()
        # Position to the right of the larger_charge_arrow
        arrow_midpoint_charge = (arrow_start + arrow_end) / 2
        question_mark.move_to(arrow_midpoint_charge + np.array([1.5, 0, 0]))
        
        self.play(FadeIn(question_mark), run_time=1.0)  # ⏱️ t = 1:19.50
        
        self.wait(1)  # ⏱️ t = 1:20.50
        
        # === PART: REMOVE EVERYTHING EXCEPT BOTTOM PLATE AND -Q LABEL ===
        
        # Collect all 2D objects to fade out, EXCEPT q_minus_label
        objects_to_fade = []
        fade_animations_2d = []
        
        # Get objects to keep (bottom plate, bottom wire, and -Q label)
        objects_to_keep = set()
        if hasattr(self, 'bottom_plate'):
            objects_to_keep.update(self.bottom_plate.get_family() if hasattr(self.bottom_plate, 'get_family') else [self.bottom_plate])
        if hasattr(self, 'bottom_wire'):
            objects_to_keep.update(self.bottom_wire.get_family() if hasattr(self.bottom_wire, 'get_family') else [self.bottom_wire])
        if hasattr(self, 'q_minus_label'):
            # Get the actual mobject family for q_minus_label
            q_minus_family = set()
            # Since q_minus_label is an always_redraw, we need to get its current state
            # We'll identify it by checking if it's in the scene and matches the label pattern
            objects_to_keep.add(self.q_minus_label)
            q_minus_family.update(self.q_minus_label.get_family() if hasattr(self.q_minus_label, 'get_family') else [self.q_minus_label])
            objects_to_keep.update(q_minus_family)
        
        # Get all 3D objects (to exclude from 2D fade)
        # Note: bottom_plate and bottom_wire are in objects_to_keep, so they're excluded separately
        all_3d_family = set()
        if hasattr(self, 'top_plate'):
            all_3d_family.update(self.top_plate.get_family() if hasattr(self.top_plate, 'get_family') else [self.top_plate])
        if hasattr(self, 'bottom_plate'):
            all_3d_family.update(self.bottom_plate.get_family() if hasattr(self.bottom_plate, 'get_family') else [self.bottom_plate])
        if hasattr(self, 'top_wire'):
            all_3d_family.update(self.top_wire.get_family() if hasattr(self.top_wire, 'get_family') else [self.top_wire])
        if hasattr(self, 'bottom_wire'):
            all_3d_family.update(self.bottom_wire.get_family() if hasattr(self.bottom_wire, 'get_family') else [self.bottom_wire])
        if hasattr(self, 'field_arrows_3d_second'):
            for arrow in self.field_arrows_3d_second:
                all_3d_family.update(arrow.get_family() if hasattr(arrow, 'get_family') else [arrow])
        if hasattr(self, 'field_arrows_3d'):
            for arrow in self.field_arrows_3d:
                all_3d_family.update(arrow.get_family() if hasattr(arrow, 'get_family') else [arrow])
        
        # Iterate through all mobjects in scene
        for mob in self.mobjects:
            # Skip if it's in objects_to_keep (bottom plate or -Q label)
            if mob in objects_to_keep:
                continue
            
            # Get mobject family
            mob_family = set(mob.get_family() if hasattr(mob, 'get_family') else [mob])
            
            # Skip if it's part of objects_to_keep
            if mob_family.intersection(objects_to_keep):
                continue
            
            # Skip if it's a 3D object (we'll handle those separately)
            if mob in all_3d_family:
                continue
            if mob_family.intersection(all_3d_family):
                continue
            if hasattr(mob, 'dim') and mob.dim == 3:
                continue
            
            # For VMobjects, add to list if not already there
            if isinstance(mob, VMobject):
                if mob not in objects_to_fade:
                    objects_to_fade.append(mob)
            # For Groups/VGroups, process their members if they're 2D
            elif isinstance(mob, (Group, VGroup)):
                # Check if this group contains 3D objects or objects to keep
                has_3d_or_keep = False
                for submob in mob.get_family():
                    if submob in all_3d_family or submob in objects_to_keep:
                        has_3d_or_keep = True
                        break
                    if hasattr(submob, 'dim') and submob.dim == 3:
                        has_3d_or_keep = True
                        break
                
                # If it's a 2D group without objects to keep, add its VMobject members
                if not has_3d_or_keep:
                    for submob in mob.get_family():
                        if submob in objects_to_keep:
                            continue
                        if submob in all_3d_family:
                            continue
                        if hasattr(submob, 'dim') and submob.dim == 3:
                            continue
                        if isinstance(submob, VMobject) and submob not in objects_to_fade:
                            objects_to_fade.append(submob)
        
        # Also explicitly add known 2D objects that might be missed
        # Check each object individually and add if it exists
        known_2d_objects_list = []
        if 'v_equation_final' in locals():
            known_2d_objects_list.append(v_equation_final)
        if 'exact_def_label' in locals():
            known_2d_objects_list.append(exact_def_label)
        if 'conventional_label' in locals():
            known_2d_objects_list.append(conventional_label)
        if 'larger_charge_text' in locals():
            known_2d_objects_list.append(larger_charge_text)
        if 'larger_charge_arrow' in locals():
            known_2d_objects_list.append(larger_charge_arrow)
        if 'larger_field_text' in locals():
            known_2d_objects_list.append(larger_field_text)
        if 'larger_voltage_text' in locals():
            known_2d_objects_list.append(larger_voltage_text)
        if 'larger_voltage_arrow' in locals():
            known_2d_objects_list.append(larger_voltage_arrow)
        if 'question_mark' in locals():
            known_2d_objects_list.append(question_mark)
        if 'e_r_axes' in locals():
            known_2d_objects_list.append(e_r_axes)
        if 'e_label' in locals():
            known_2d_objects_list.append(e_label)
        if 'r_label' in locals():
            known_2d_objects_list.append(r_label)
        if 'e_line_graph' in locals():
            known_2d_objects_list.append(e_line_graph)
        if 'area_under_curve' in locals():
            known_2d_objects_list.append(area_under_curve)
        if 'v_symbol' in locals():
            known_2d_objects_list.append(v_symbol)
        
        # Add all known 2D objects if they exist and aren't in objects_to_keep
        for obj in known_2d_objects_list:
            if obj is not None:
                obj_family = set(obj.get_family() if hasattr(obj, 'get_family') else [obj])
                if not obj_family.intersection(objects_to_keep):
                    if isinstance(obj, VMobject) and obj not in objects_to_fade:
                        objects_to_fade.append(obj)
                    elif isinstance(obj, (Group, VGroup)):
                        for submob in obj.get_family():
                            if isinstance(submob, VMobject) and submob not in objects_to_fade:
                                if submob not in objects_to_keep:
                                    objects_to_fade.append(submob)
        
        # Also check for q_plus_label and remove it (we only want q_minus_label)
        if hasattr(self, 'q_plus_label'):
            q_plus_family = set(self.q_plus_label.get_family() if hasattr(self.q_plus_label, 'get_family') else [self.q_plus_label])
            for obj in q_plus_family:
                if isinstance(obj, VMobject) and obj not in objects_to_fade:
                    objects_to_fade.append(obj)
        
        # Create fade animations for all collected objects
        for obj in objects_to_fade:
            if obj is not None and isinstance(obj, VMobject):
                fade_animations_2d.append(UnDrawBorderThenFadeFill(obj, run_time=1.0))
        
        # Create 3D group for fade out (everything EXCEPT bottom plate and bottom wire)
        capacitor_3d_group = Group()
        if hasattr(self, 'top_plate'):
            capacitor_3d_group.add(self.top_plate)
        if hasattr(self, 'top_wire'):
            capacitor_3d_group.add(self.top_wire)
        # Note: bottom_wire is kept, so don't add it to fade group
        
        # Add field arrows to 3D group
        if hasattr(self, 'field_arrows_3d_second'):
            for arrow in self.field_arrows_3d_second:
                capacitor_3d_group.add(arrow)
        
        # Add first set of field arrows
        if hasattr(self, 'field_arrows_3d'):
            for arrow in self.field_arrows_3d:
                capacitor_3d_group.add(arrow)
        
        # Add 3D capacitor group fade out
        fade_animation_3d = None
        if len(capacitor_3d_group) > 0:
            fade_animation_3d = FadeMeshThenUnDraw3D(capacitor_3d_group, run_time=1.0)
        
        # Play all animations simultaneously in 1 second
        all_animations = fade_animations_2d
        if fade_animation_3d is not None:
            all_animations.append(fade_animation_3d)
        
        if all_animations:
            self.play(*all_animations, run_time=1.0)  # ⏱️ t = 1:21.50
        
        
        # === PART: DECREASE CHARGE TO ZERO AND FADE COLORS BACK ===
        
        # Decrease charge from current value (should be 12.00) back to 0
        charge_decrease_to_zero_start = self.charge_value.get_value()
        charge_decrease_to_zero_end = 0.0
        duration_decrease_to_zero = 1.0
        
        def update_charge_to_zero(mob, alpha):
            # Update charge value (to 0)
            current_charge = interpolate(charge_decrease_to_zero_start, charge_decrease_to_zero_end, alpha)
            self.charge_value.set_value(current_charge)
            
            # Update plate and wire colors based on charge
            # As charge goes to 0, colors should fade back to metallic_silver
            current_charge_val = self.charge_value.get_value()
            # Map charge from 0-12 to intensity from 0-0.8
            # At charge 0: intensity = 0 (silver), at charge 12: intensity = 0.8 (blue)
            max_charge_for_color = 12.0
            if current_charge_val <= 0:
                intensity = 0.0
            elif current_charge_val >= max_charge_for_color:
                intensity = 0.8
            else:
                intensity = (current_charge_val / max_charge_for_color) * 0.8
            
            # Use the same color definitions as earlier in the scene
            base_color_silver = "#808080"  # metallic_silver
            vibrant_blue_color = "#219EBC"  # vibrant_blue
            bottom_color = interpolate_color(base_color_silver, vibrant_blue_color, intensity)
            
            # Update all surfaces in bottom plate
            for surface in self.bottom_plate.submobjects:
                if hasattr(surface, 'set_color'):
                    surface.set_color(bottom_color)
            
            # Update bottom wire
            if hasattr(self.bottom_wire, 'set_color'):
                self.bottom_wire.set_color(bottom_color)
        
        dummy_charge_zero = Dot().set_opacity(0)
        self.add(dummy_charge_zero)
        self.play(
            UpdateFromAlphaFunc(dummy_charge_zero, update_charge_to_zero),
            run_time=1
        )  # ⏱️ t = 1:22.50
        self.remove(dummy_charge_zero)
        
        # Ensure final values
        self.charge_value.set_value(charge_decrease_to_zero_end)
        
        # Set final colors to metallic_silver
        final_silver = "#808080"  # metallic_silver
        for surface in self.bottom_plate.submobjects:
            if hasattr(surface, 'set_color'):
                surface.set_color(final_silver)
        if hasattr(self.bottom_wire, 'set_color'):
            self.bottom_wire.set_color(final_silver)
        




class Capacitor4(InteractiveScene):
    def construct(self):

        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_9_Capacitors/audio/Lecture_9_capacitance_4.mp3')

        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        
        # Darker silvery grey metallic color for capacitor plates (same as Capacitor3)
        metallic_silver = "#808080"
        
        # Color scheme (same vibrant colors as Capacitor3)
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        
        # Capacitor dimensions (same as Capacitor3)
        plate_width = 3.5
        plate_height = 3.5
        plate_thickness = 0.15
        plate_separation = 1.2
        
        # Create plate box function (same as Capacitor3)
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
            
            box.add(front, back, left, right, top, bottom)
            return box
        
        # Create bottom plate (negative plate) in same position as Capacitor3 ended
        # Capacitor3 ended with plate at center, with charge at 0
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        bottom_plate.move_to(np.array([0, -plate_separation/2, 0]))
        self.bottom_plate = bottom_plate
        
        # Create bottom wire (cylinder) connected to negative plate
        wire_radius = 0.08
        wire_length = 1.0
        bottom_wire = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire.move_to(bottom_plate.get_center() + np.array([0, -plate_thickness/2 - wire_length/2, 0]))
        bottom_wire.set_color(metallic_silver)
        self.bottom_wire = bottom_wire
        
        # Add plate and wire to scene instantly (no animation)
        self.add(bottom_plate, bottom_wire)
        
        # Create charge value tracker starting at 0 (as Capacitor3 ended)
        self.charge_value = ValueTracker(0.0)
        
        def format_charge(value):
            return f"{abs(value):.2f}"
        
        # Create -Q label in same position as Capacitor3 (will be moved to right later)
        bottom_plate_pos = np.array([0, -plate_separation/2, 0])
        self.q_minus_label = always_redraw(lambda: Tex(
            f"-Q = {format_charge(-self.charge_value.get_value())} \\times 10^{{-6}} \\text{{ C}}",
            font_size=28
        ).set_color(vibrant_blue).move_to(bottom_plate_pos + np.array([1.5, -0.5, 0])))
        self.q_minus_label.fix_in_frame()
        
        # Add label instantly (no animation)
        self.add(self.q_minus_label)
        
        # Charge is at zero
        self.charge_value.set_value(0.0)
        
        self.wait(0.5)  # ⏱️ t = 0:00.00
        
        # Create static copy of charge label for fade out (before camera reorientation)
        q_minus_label_static = Tex(
            f"-Q = {format_charge(-self.charge_value.get_value())} \\times 10^{{-6}} \\text{{ C}}",
            font_size=28
        ).set_color(vibrant_blue).move_to(self.q_minus_label.get_center())
        q_minus_label_static.fix_in_frame()
        
        # Remove updater version and add static copy, then fade it out
        self.remove(self.q_minus_label)
        self.add(q_minus_label_static)
        self.play(FadeOut(q_minus_label_static), run_time=1.0)  # ⏱️ t = 0:00.50
        self.remove(q_minus_label_static)
        
        # Rotate camera to view plate head-on (plate does NOT rotate)
        # The plate's main face (front face) is at y = -thickness/2 relative to plate center
        # Plate is at [0, -plate_separation/2, 0], so front face is at y = -plate_separation/2 - thickness/2
        # To view head-on, camera should look from positive y direction toward the plate
        # Rotate camera to view plate head-on and zoom in
        # Camera reorient: (theta_degrees, phi_degrees, gamma_degrees, center_point, height)
        # For head-on view of the front face, adjust camera angles
        # The front face normal points in +y direction, so we want camera looking from +y
        # Adjust theta to 90 degrees to view from the side, then adjust as needed
        
        # Darker grey color for better contrast with glow dots
        darker_grey = "#404040"  # Darker grey than metallic_silver (#808080)
        
        # Function to darken plate color during camera rotation
        def update_plate_darkening(mob, alpha):
            # Interpolate from metallic_silver to darker_grey
            current_color = interpolate_color(metallic_silver, darker_grey, alpha)
            
            # Update all surfaces in bottom plate
            for surface in bottom_plate.submobjects:
                if hasattr(surface, 'set_color'):
                    surface.set_color(current_color)
            
            # Update bottom wire
            if hasattr(bottom_wire, 'set_color'):
                bottom_wire.set_color(current_color)
        
        dummy_darken = Dot().set_opacity(0)
        self.add(dummy_darken)
        self.play(
            self.camera.frame.animate.reorient(180, 90, 0, (0.0, -plate_separation/2, 0.00), 4.0),  # Rotate camera to view head-on and zoom in
            UpdateFromAlphaFunc(dummy_darken, update_plate_darkening),  # Simultaneously darken plate
            run_time=2.0
        )  # ⏱️ t = 0:01.50
        self.remove(dummy_darken)
        
        # Ensure final dark color is set
        for surface in bottom_plate.submobjects:
            if hasattr(surface, 'set_color'):
                surface.set_color(darker_grey)
        if hasattr(bottom_wire, 'set_color'):
            bottom_wire.set_color(darker_grey)
        
        self.wait(0.5)  # ⏱️ t = 0:03.50
        
        # Fade in charge counter in top right corner (after camera rotation)
        # Create charge label in top right corner that will update during charging
        # Use explicit frame coordinates for top right positioning
        from manimlib.constants import FRAME_X_RADIUS, FRAME_Y_RADIUS
        top_right_pos = np.array([5.3,3,0])
        
        self.q_minus_label = always_redraw(lambda: Tex(
            f"-Q = {format_charge(-self.charge_value.get_value())} \\times 10^{{-6}} \\text{{ C}}",
            font_size=28
        ).set_color(vibrant_blue).move_to(top_right_pos).fix_in_frame())
        self.q_minus_label.fix_in_frame()
        
        # Create initial static version for FadeInByLetter
        q_minus_label_initial = Tex(
            f"-Q = {format_charge(-self.charge_value.get_value())} \\times 10^{{-6}} \\text{{ C}}",
            font_size=28
        ).set_color(vibrant_blue).move_to(top_right_pos)
        q_minus_label_initial.fix_in_frame()
        
        self.add(q_minus_label_initial)  # Add it first so it's visible
        self.play(FadeInByLetter(q_minus_label_initial), run_time=1.0)  # ⏱️ t = 0:04.00
        
        # Replace with updater version
        self.remove(q_minus_label_initial)
        self.add(self.q_minus_label)
        
        self.wait(4.5)  # ⏱️ t = 0:05.00
        
        # Now animate charge increasing and show glow dots flowing from center
        # Charge increases from 0 to a target value (e.g., 12.00)
        target_charge = 12.00
        charge_duration = 7.0  # Longer duration for smoother animation
        
        # Create many glow dots that will flow from center outward
        # Use a much denser grid for comprehensive coverage
        # TEMPORARY: Reduced for testing/development (less laggy)
        # FOR FINAL RENDER: Change back to num_dots_x = 50, num_dots_y = 50
        num_dots_x = 30  # Number of dots in x direction (reduced for testing)
        num_dots_y = 30  # Number of dots in y direction (reduced for testing)
        total_dots = num_dots_x * num_dots_y
        
        # Calculate target positions on the plate surface (evenly spaced grid)
        # Glow dots appear on the BACK face of the plate (the other side)
        # The back face is at y = thickness/2 relative to plate center
        # Plate is at [0, -plate_separation/2, 0], so back face is at y = -plate_separation/2 + plate_thickness/2
        dot_y_position = -plate_separation/2 + plate_thickness/2 + 0.02  # Slightly behind surface (on back face)
        
        # Create grid of target positions with edge buffer
        edge_buffer = 0.1  # Buffer from plate edges
        target_positions = []
        x_spacing = (plate_width - 2*edge_buffer) / (num_dots_x - 1) if num_dots_x > 1 else 0
        z_spacing = (plate_height - 2*edge_buffer) / (num_dots_y - 1) if num_dots_y > 1 else 0
        
        for i in range(num_dots_x):
            for j in range(num_dots_y):
                x_pos = -plate_width/2 + edge_buffer + i * x_spacing
                z_pos = -plate_height/2 + edge_buffer + j * z_spacing
                target_positions.append(np.array([x_pos, dot_y_position, z_pos]))
        
        # Start all dots at center of plate
        center_position = np.array([0, dot_y_position, 0])
        
        # Create glow dots starting at center
        glow_dots = Group()
        dot_positions = [center_position.copy() for _ in range(total_dots)]  # Track current positions
        
        # Use a brighter, higher contrast color for better visibility on plate surface
        # Bright cyan/light blue for high contrast against metallic silver
        bright_blue = "#00D9FF"  # Bright cyan-blue for high contrast
        for i in range(total_dots):
            glow_dot = GlowDot(radius=0.08, color=bright_blue, glow_factor=4.5)  # Smaller radius for higher density
            glow_dot.move_to(center_position)
            glow_dot.set_opacity(0)  # Start invisible
            glow_dots.add(glow_dot)
        
        self.add(glow_dots)
        
        # Function to update charge and animate dots with realistic repulsion
        def update_charge_and_dots(mob, alpha):
            # Update charge value
            current_charge = interpolate(0.0, target_charge, alpha)
            self.charge_value.set_value(current_charge)
            
            # Note: Plate color changes removed - plates stay metallic silver during charging
            
            # Animate dots flowing from center outward with repulsion
            # Calculate positions considering repulsion between nearby dots
            
            # First, determine which dots should be visible based on alpha
            # Dots closer to center appear first
            max_dist = np.linalg.norm(np.array([plate_width/2, 0, plate_height/2]))
            
            # Calculate base positions (interpolation from center to target)
            for idx, (dot, target_pos) in enumerate(zip(glow_dots, target_positions)):
                dist_from_center = np.linalg.norm(target_pos - center_position)
                norm_dist = dist_from_center / max_dist if max_dist > 0 else 0
                
                # Dots appear progressively from center outward
                appearance_delay = norm_dist * 0.4  # Further dots appear later
                dot_alpha = max(0, min(1, (alpha - appearance_delay) / (1 - appearance_delay + 0.01)))
                
                # Fade in dot
                dot.set_opacity(dot_alpha)
                
                if dot_alpha > 0:
                    # Base position: interpolate from center to target
                    base_progress = dot_alpha * 0.8 + 0.2  # Start moving at 20% of dot_alpha
                    base_pos = center_position + (target_pos - center_position) * base_progress
                    
                    # Apply repulsion from nearby dots
                    repulsion_force = np.array([0.0, 0.0, 0.0])
                    repulsion_strength = 0.08  # Reduced for smaller dots
                    min_repulsion_dist = 0.06  # Minimum distance between dots (reduced for smaller dots)
                    
                    for other_idx, other_target in enumerate(target_positions):
                        if other_idx != idx:
                            # Calculate repulsion from other dots
                            other_base_progress = max(0, min(1, (alpha - (np.linalg.norm(other_target - center_position) / max_dist) * 0.4) / 0.6))
                            if other_base_progress > 0:
                                other_base_pos = center_position + (other_target - center_position) * (other_base_progress * 0.8 + 0.2)
                                vec_to_other = base_pos - other_base_pos
                                dist_to_other = np.linalg.norm(vec_to_other)
                                
                                if dist_to_other > 0.01 and dist_to_other < min_repulsion_dist * 2:
                                    # Repulsion force (inverse square, but capped)
                                    repulsion_magnitude = repulsion_strength * (min_repulsion_dist / (dist_to_other + 0.01))**2
                                    repulsion_force += (vec_to_other / dist_to_other) * repulsion_magnitude
                    
                    # Apply repulsion and boundary constraints
                    final_pos = base_pos + repulsion_force * dot_alpha
                    
                    # Keep within plate boundaries
                    final_pos[0] = max(-plate_width/2 + edge_buffer, min(plate_width/2 - edge_buffer, final_pos[0]))
                    final_pos[2] = max(-plate_height/2 + edge_buffer, min(plate_height/2 - edge_buffer, final_pos[2]))
                    final_pos[1] = dot_y_position  # Keep y position fixed
                    
                    dot_positions[idx] = final_pos
                    dot.move_to(final_pos)
        
        dummy_charge_dots = Dot().set_opacity(0)
        self.add(dummy_charge_dots)
        self.play(
            UpdateFromAlphaFunc(dummy_charge_dots, update_charge_and_dots),
            run_time=7
        )  # ⏱️ t = 0:09.50
        self.remove(dummy_charge_dots)
        
        # Ensure all dots are fully visible at their final positions
        for dot in glow_dots:
            dot.set_opacity(1.0)
        
        # Ensure final values
        self.charge_value.set_value(target_charge)
        
        # Note: Plate colors remain metallic silver (no color change)
        
        rotation_center = bottom_plate.get_center()
        rotating_elements = [bottom_plate, bottom_wire, glow_dots]
        rotation_speed = TAU / 14.0

        rotation_dummy = Dot().set_opacity(0)
        self.add(rotation_dummy)

        def rotate_plate_and_dots(mob, dt):
            angle = -rotation_speed * dt
            for target in rotating_elements:
                target.rotate(angle, axis=UP, about_point=rotation_center)

        # rotation_dummy.add_updater(rotate_plate_and_dots)
        self.wait(14)  # ⏱️ t = 0:16.50
        # rotation_dummy.remove_updater(rotate_plate_and_dots)
        self.remove(rotation_dummy)

        
        # === PART: CHARGE DENSITY EQUATION AND FLASHES ===
        
        # Write charge density equation on right side of screen with color coding
        # Use Tex to allow color coding of specific parts
        # Create equation with color coding: "Total charge Q" in red, "Area A" in grey
        charge_density_eq = Tex(
            r"\text{Area } A",
            font_size=28  # Smaller font size
        )
        charge_density_eq.fix_in_frame()
        charge_density_eq.set_color(GREY)
        # Position further to the right side of screen
        charge_density_eq.move_to(np.array([5.25, 1.5, 0]))
        # charge_density_eq[2:14].set_color(vibrant_blue)
        # charge_density_eq[15:20].set_color(GREY)
        
        # Color code specific parts using set_color_by_tex
        # Color "Q" in red (vibrant_red) and "A" in grey (metallic_silver)
        self.wait(1.5)  # ⏱️ t = 0:30.50

        
        # Flash around charge updater label and "Total charge Q" in equation simultaneously
        # Extract the "Total charge Q" part using get_parts_by_tex
        q_part = VGroup()
        try:
            # Use get_parts_by_tex to find parts containing "Q"
            q_parts = charge_density_eq.get_parts_by_tex("Q")
            if len(q_parts) > 0:
                # Get the Q part and try to include surrounding text parts
                # Find the index of Q and include nearby parts for "Total charge Q"
                q_idx = None
                for i, part in enumerate(charge_density_eq.submobjects):
                    try:
                        tex_str = part.get_tex_string() if hasattr(part, 'get_tex_string') else str(part)
                        if 'Q' in tex_str:
                            q_idx = i
                            break
                    except:
                        pass
                
                if q_idx is not None:
                    # Include a few parts before Q to get "Total charge Q"
                    start_idx = max(0, q_idx - 3)
                    end_idx = min(len(charge_density_eq.submobjects), q_idx + 1)
                    q_part = VGroup(*charge_density_eq.submobjects[start_idx:end_idx])
                else:
                    q_part = VGroup(*q_parts)
            else:
                # Fallback: try to find manually
                for part in charge_density_eq.submobjects:
                    try:
                        tex_str = part.get_tex_string() if hasattr(part, 'get_tex_string') else str(part)
                        if 'Q' in tex_str:
                            q_part.add(part)
                    except:
                        pass
        except:
            pass
        
        # If q_part is empty, use a fallback
        if len(q_part) == 0:
            try:
                # Try to get parts by tex "Q"
                q_part = charge_density_eq.get_parts_by_tex("Q")
            except:
                q_part = charge_density_eq
        
        # Ensure q_part is a VGroup and fix in frame
        if not isinstance(q_part, VGroup):
            q_part = VGroup(q_part)
        q_part.fix_in_frame()
        
        self.play(
            FlashAround(self.q_minus_label, color=YELLOW, run_time=0.8)
        )  # ⏱️ t = 0:32.00

        self.play(FadeInByLetter(charge_density_eq), run_time=1)  # ⏱️ t = 0:32.80
        

        
        
        # Highlight the plate surface in yellow briefly
        # The back face is at y = -plate_separation/2 + plate_thickness/2
        plate_face_y = -plate_separation/2 + plate_thickness/2
        back_face_surface = None
        if len(bottom_plate.submobjects) > 1:
            back_face_surface = bottom_plate.submobjects[1]
            try:
                if hasattr(back_face_surface, 'uv_func'):
                    test_point = back_face_surface.uv_func(0, 0)
                    if abs(test_point[1] - plate_thickness/2) > 0.01:
                        back_face_surface = None
                        for surface in bottom_plate.submobjects:
                            if hasattr(surface, 'uv_func'):
                                test_pt = surface.uv_func(0, 0)
                                if abs(test_pt[1] - plate_thickness/2) < 0.01:
                                    back_face_surface = surface
                                    break
            except:
                pass
        
        # Function to highlight plate surface in yellow
        def highlight_plate_surface(mob, alpha):
            if back_face_surface is not None:
                if alpha <= 0.5:
                    # Fade to yellow
                    yellow_alpha = alpha * 2
                    current_color = interpolate_color(darker_grey, YELLOW, yellow_alpha)
                else:
                    # Fade back to darker grey
                    grey_alpha = (alpha - 0.5) * 2
                    current_color = interpolate_color(YELLOW, darker_grey, grey_alpha)
                
                if hasattr(back_face_surface, 'set_color'):
                    back_face_surface.set_color(current_color)
        
        dummy_highlight = Dot().set_opacity(0)
        self.add(dummy_highlight)
        
        # Flash around "Area A" text and highlight plate surface simultaneously
        self.play(
            FlashAround(charge_density_eq, color=YELLOW, run_time=0.8),
            UpdateFromAlphaFunc(dummy_highlight, highlight_plate_surface),
            run_time=1
        )  # ⏱️ t = 0:33.80
        self.remove(dummy_highlight)
        
        # Ensure plate surface is back to darker grey
        if back_face_surface is not None and hasattr(back_face_surface, 'set_color'):
            back_face_surface.set_color(darker_grey)
        
        self.wait(1.4)  # ⏱️ t = 0:34.60
        
        # === PART: ELECTRIC FIELD EQUATION ===
        
        # Write E = ? to the right, below charge density equation
        e_field_eq = Tex(r"\vec{E} = ?", font_size=32).set_color(YELLOW)  # Smaller font
        e_field_eq.fix_in_frame()
        e_field_eq.move_to(np.array([5.4, 0.5, 0]))  # Positioned to the right, below charge density
        self.play(FadeInByLetter(e_field_eq), run_time=1.0)  # ⏱️ t = 0:36.00
        
        self.wait(0.5)  # ⏱️ t = 0:37.00
        
        q_minus_label_static_for_fade = None
        if getattr(self, 'q_minus_label', None) is not None:
            q_minus_label_static_for_fade = self.q_minus_label.copy()
            q_minus_label_static_for_fade.fix_in_frame()
            self.remove(self.q_minus_label)
            self.add(q_minus_label_static_for_fade)

        # Fade out charge density, E = ?, and -Q text by letter
        fade_out_animations = [
            FadeOutByLetter(charge_density_eq),
            FadeOutByLetter(e_field_eq)
        ]
        if q_minus_label_static_for_fade is not None:
            fade_out_animations.append(FadeOutByLetter(q_minus_label_static_for_fade))
        self.play(*fade_out_animations, run_time=1.5)  # ⏱️ t = 0:37.50

        if q_minus_label_static_for_fade is not None:
            self.remove(q_minus_label_static_for_fade)
            self.q_minus_label = None
        
        self.wait(0.5)  # ⏱️ t = 0:39.00
        
        # === PART: GAUSS'S LAW WITH RECTANGLE AND MESH GRID ===
        
        # Write "Gauss's Law" with surrounding rectangle
        gauss_law_text = TexText("Gauss's Law", font_size=40).set_color(WHITE)
        gauss_law_text.fix_in_frame()
        gauss_law_text.move_to(np.array([5.5, 0, 0]))  # Position to the right, below E = ?
        
        # Create rectangle around Gauss's Law text
        gauss_rect = Rectangle(
            width=gauss_law_text.get_width() + 0.4,
            height=gauss_law_text.get_height() + 0.3,
            stroke_color=WHITE,
            stroke_width=2,
            fill_opacity=0
        )
        gauss_rect.fix_in_frame()
        gauss_rect.move_to(gauss_law_text.get_center())
        
        # Draw mesh grid on the plate surface (back face - the visible one)
        # The back face is the second surface in bottom_plate (index 1)
        # Based on create_plate_box: front=0, back=1, left=2, right=3, top=4, bottom=5
        back_face_surface = None
        if len(bottom_plate.submobjects) > 1:
            # The back face should be at index 1
            back_face_surface = bottom_plate.submobjects[1]
            # Verify it's the back face by checking a test point
            try:
                if hasattr(back_face_surface, 'uv_func'):
                    test_point = back_face_surface.uv_func(0, 0)
                    # Back face should have y = thickness/2
                    if abs(test_point[1] - plate_thickness/2) > 0.01:
                        # If not, search for it
                        back_face_surface = None
                        for surface in bottom_plate.submobjects:
                            if hasattr(surface, 'uv_func'):
                                test_pt = surface.uv_func(0, 0)
                                if abs(test_pt[1] - plate_thickness/2) < 0.01:
                                    back_face_surface = surface
                                    break
            except:
                pass
        
        # Note: Mesh grid on plate surface removed per user request
        self.wait(2.5)  # ⏱️ t = 0:39.50
        # Animate Gauss's Law text and rectangle
        self.play(
            FadeIn(gauss_law_text),
            DrawBorderThenFill(gauss_rect),
            run_time=1.5
        )  # ⏱️ t = 0:42.00
        
        self.wait(3.5)  # ⏱️ t = 0:43.50

        self.play(
            FadeOutByLetter(gauss_law_text),
            FadeOut(gauss_rect),
            run_time=1
        )  # ⏱️ t = 0:47.00

        self.wait(0.5)  # ⏱️ t = 0:48.00
        
        # === PART: ROTATE CAMERA, BRING BACK TOP PLATE, FADE OUT GLOW DOTS, RESTORE BLUE COLOR ===
        
        # Rotate camera to 45 degree angle (adjust theta and phi for 45 degree view)
        # Current camera is at (180, 90, 0), need to rotate to show both plates
        # For 45 degree angle, adjust to something like (135, 45, 0) or similar
        camera_target_theta = 75  # Adjust for 45 degree view
        camera_target_phi = 45
        camera_target_gamma = 0
        camera_center = (0.0, 0, 0.00)  # Center on both plates
        camera_height = 6.0  # Slightly zoomed out to see both plates
        
        # Create top plate (positive plate) - same as Capacitor3
        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        top_plate.move_to(np.array([0, plate_separation/2, 0]))
        self.top_plate = top_plate
        
        # Set top plate to red color (positive charge)
        # At charge 12.00, intensity should be 0.8
        intensity = 0.8
        top_color = interpolate_color(metallic_silver, vibrant_red, intensity)
        for surface in top_plate.submobjects:
            if hasattr(surface, 'set_color'):
                surface.set_color(top_color)
        
        # Create top wire - same red color as the plate
        top_wire = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire.move_to(top_plate.get_center() + np.array([0, plate_thickness/2 + wire_length/2, 0]))
        top_wire.set_color(top_color)  # Same red as the plate
        self.top_wire = top_wire
        
        # Function to fade out glow dots and fade in blue color on bottom plate
        def update_fade_dots_and_color(mob, alpha):
            # Fade out glow dots
            for dot in glow_dots:
                dot.set_opacity(1.0 - alpha)
            
            # Fade in blue color on bottom plate
            # Interpolate from darker_grey to vibrant_blue
            current_color = interpolate_color(darker_grey, vibrant_blue, alpha * intensity)
            
            for surface in bottom_plate.submobjects:
                if hasattr(surface, 'set_color'):
                    surface.set_color(current_color)
            if hasattr(bottom_wire, 'set_color'):
                bottom_wire.set_color(current_color)
        
        dummy_fade = Dot().set_opacity(0)
        self.add(dummy_fade)
        
        # Animate camera rotation, bring in top plate, fade dots, restore blue color
        self.play(
            self.camera.frame.animate.reorient(camera_target_theta, camera_target_phi, camera_target_gamma, camera_center, camera_height),
            DrawMeshThenFill3D(Group(top_plate, top_wire)),
            UpdateFromAlphaFunc(dummy_fade, update_fade_dots_and_color),
            run_time=3.0
        )  # ⏱️ t = 0:48.50
        self.remove(dummy_fade)
        
        # Ensure final states
        for dot in glow_dots:
            dot.set_opacity(0)
        # Remove glow dots from scene
        self.remove(glow_dots)
        
        # Set final blue color on bottom plate
        final_bottom_color = interpolate_color(darker_grey, vibrant_blue, intensity)
        for surface in bottom_plate.submobjects:
            if hasattr(surface, 'set_color'):
                surface.set_color(final_bottom_color)
        if hasattr(bottom_wire, 'set_color'):
            bottom_wire.set_color(final_bottom_color)
        
        # self.wait(0.5)
        
        # === PART: DRAW FIELD LINES FROM POSITIVE TO NEGATIVE PLATE ===
        
        # Create field lines exactly as in Capacitor3
        num_arrows_x = 5
        num_arrows_y = 5
        edge_buffer = 0.15
        arrow_spacing_x = (plate_width - 2 * edge_buffer) / (num_arrows_x - 1) if num_arrows_x > 1 else 0
        arrow_spacing_y = (plate_height - 2 * edge_buffer) / (num_arrows_y - 1) if num_arrows_y > 1 else 0
        
        field_arrows_3d = Group()
        for i in range(num_arrows_x):
            for j in range(num_arrows_y):
                x_offset = -plate_width/2 + edge_buffer + i * arrow_spacing_x
                z_offset = -plate_height/2 + edge_buffer + j * arrow_spacing_y
                
                arrow_start_y = plate_separation/2 - plate_thickness/2
                arrow_end_y = -plate_separation/2 + plate_thickness/2
                
                arrow_start_3d = np.array([0 + x_offset, arrow_start_y, z_offset])
                arrow_end_3d = np.array([0 + x_offset, arrow_end_y, z_offset])
                
                field_arrow = Arrow3D(
                    start=arrow_start_3d,
                    end=arrow_end_3d,
                    thickness=0.05,
                    height=0.15,
                    base_radius=0.06,
                    color=YELLOW,
                    resolution=16
                )
                field_arrow.set_color(YELLOW)
                if hasattr(field_arrow, 'shaft'):
                    field_arrow.shaft.set_color(YELLOW)
                    field_arrow.shaft.set_shading(reflectiveness=0.5, gloss=0.3, shadow=0.2)
                if hasattr(field_arrow, 'cone'):
                    field_arrow.cone.set_color(YELLOW)
                    field_arrow.cone.set_shading(reflectiveness=0.5, gloss=0.3, shadow=0.2)
                
                field_arrows_3d.add(field_arrow)
        
        self.field_arrows_3d = field_arrows_3d
        
        # Draw field lines
        self.play(DrawMeshThenFill3D(field_arrows_3d), run_time=2.0)  # ⏱️ t = 0:51.50
        
        self.wait(0.5)  # ⏱️ t = 0:53.50
        
        # === PART: CREATE TRANSLUCENT PARALLELOGRAM (GAUSSIAN SURFACE) AROUND POSITIVE PLATE ===
        
        # Create a box/parallelogram that encloses ONLY the positive (top) plate
        # The parallelogram should extend slightly beyond the plate
        gaussian_margin = 0.4  # Increased margin around plate for wider parallelogram
        gaussian_width = plate_width + 2 * gaussian_margin
        gaussian_height = plate_height + 2 * gaussian_margin
        gaussian_depth = plate_thickness + 2 * gaussian_margin  # Depth only around the top plate thickness
        
        # Create Gaussian surface as a box (parallelepiped)
        def create_gaussian_box(width, height, depth, center_pos):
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
            front.set_opacity(0.3)  # More translucent so red plate is visible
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
            back.set_opacity(0.3)  # More translucent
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
            left.set_opacity(0.3)  # More translucent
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
            right.set_opacity(0.3)  # More translucent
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
            top.set_opacity(0.3)  # More translucent
            top.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
            
            # Bottom face (the face that field lines pass through - horizontal face between plates)
            def bottom_face(u, v):
                return np.array([u, v, -height/2])
            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width/2, width/2),
                v_range=(-depth/2, depth/2),
                resolution=(12, 8),
                color=WHITE
            )
            bottom.set_opacity(0.3)  # More translucent
            bottom.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
            
            box.add(front, back, left, right, top, bottom)
            box.move_to(center_pos)
            # Store reference to back face for highlighting (the main face between plates that field lines pass through)
            # Field lines go from positive plate (y = plate_separation/2) to negative plate (y = -plate_separation/2)
            # So they pass through the back face (facing negative y direction)
            box.back_face = back
            return box
        # Center the Gaussian surface at the top plate position (only around positive plate)
        gaussian_center = np.array([0, plate_separation/2, 0])  # Center at top plate position
        gaussian_box = create_gaussian_box(gaussian_width, gaussian_height, gaussian_depth, gaussian_center)
        self.gaussian_surface_box = gaussian_box

        # Create a flat Gaussian plane (the back face) to use initially
        gaussian_plane = gaussian_box.back_face.copy()
        gaussian_plane.set_color(WHITE)
        gaussian_plane.set_opacity(0.3)
        gaussian_plane.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
        gaussian_plane.back_face = gaussian_plane  # For highlight helper compatibility

        light_grey_mesh = "#C0C0C0"

        # Mesh for the plane (single face)
        plane_mesh = add_surface_grid(
            gaussian_plane,
            grid_resolution=(6, 6),
            grid_color=light_grey_mesh,
            grid_opacity=0.8,
            grid_stroke_width=0.3,
            normal_nudge=1e-2,
        )
        gaussian_plane_mesh = Group(plane_mesh)

        # Prepare mesh for the full Gaussian box (used later)
        gaussian_box_mesh = Group()
        for surface in gaussian_box.submobjects:
            try:
                mesh_grid = add_surface_grid(
                    surface,
                    grid_resolution=(6, 6),
                    grid_color=light_grey_mesh,
                    grid_opacity=0.8,
                    grid_stroke_width=0.3,
                    normal_nudge=1e-2
                )
                gaussian_box_mesh.add(mesh_grid)
            except Exception as e:
                print(f"Warning: Could not create mesh for Gaussian box face: {e}")

        self.gaussian_surface_box_mesh = gaussian_box_mesh
        self.gaussian_plane = gaussian_plane
        self.gaussian_plane_mesh = gaussian_plane_mesh

        gaussian_surface = gaussian_plane
        gaussian_mesh_grids = gaussian_plane_mesh
        self.gaussian_surface = gaussian_surface
        self.gaussian_mesh_grids = gaussian_mesh_grids
        
        # Draw Gaussian surface with mesh
        self.play(
            DrawMeshThenFill3D(gaussian_surface),
            FadeIn(gaussian_mesh_grids),
            run_time=2.0
        )  # ⏱️ t = 0:54.00
        
        self.wait(0.5)  # ⏱️ t = 0:56.00
        
        # === PART: ROTATE CAMERA TO SIDE-ON VIEW FOR HIGHLIGHTS ===
        # Rotate camera to view plates side-on before highlighting field lines and surface
        side_view_theta = 90  # Look from the side
        side_view_phi = 90    # Look down the separation axis
        side_view_gamma = 0
        side_view_center = (0.0, 0, 0.00)
        side_view_height = 6.0
        
        self.play(
            self.camera.frame.animate.reorient(side_view_theta, side_view_phi, side_view_gamma, 
                                               side_view_center, side_view_height),
            run_time=2.0
        )  # ⏱️ t = 0:56.50
        
        self.wait(2)  # ⏱️ t = 0:58.50
        
        # === PART: HIGHLIGHT FIELD LINES AND GAUSSIAN SURFACE ===
        
        # Highlight field line vectors by making them white briefly, then fade back to yellow
        def highlight_field_lines_white(mob, alpha):
            for arrow in field_arrows_3d:
                if alpha <= 0.5:
                    # Fade to white
                    white_alpha = alpha * 2
                    current_color = interpolate_color(YELLOW, vibrant_red, white_alpha)
                else:
                    # Fade back to yellow
                    yellow_alpha = (alpha - 0.5) * 2
                    current_color = interpolate_color(vibrant_red, YELLOW, yellow_alpha)
                
                arrow.set_color(current_color)
                if hasattr(arrow, 'shaft'):
                    arrow.shaft.set_color(current_color)
                if hasattr(arrow, 'cone'):
                    arrow.cone.set_color(current_color)
        
        dummy_highlight = Dot().set_opacity(0)

        self.add(dummy_highlight)
        self.play(
            UpdateFromAlphaFunc(dummy_highlight, highlight_field_lines_white),
            run_time=1.5
        )  # ⏱️ t = 1:00.50
        self.remove(dummy_highlight)
        
        # Ensure field lines are back to yellow
        for arrow in field_arrows_3d:
            arrow.set_color(YELLOW)
            if hasattr(arrow, 'shaft'):
                arrow.shaft.set_color(YELLOW)
            if hasattr(arrow, 'cone'):
                arrow.cone.set_color(YELLOW)
        
        self.wait(0.5)  # ⏱️ t = 1:02.00
        
        # Highlight only the back face of Gaussian surface (the main large face between plates that field lines pass through)
        # by making it white briefly, then fade back to translucent
        # Field lines go from positive plate (y = plate_separation/2) to negative plate (y = -plate_separation/2)
        # So they pass through the back face (facing negative y direction, at y = -depth/2 relative to center)
        def highlight_gaussian_white(mob, alpha):
            if alpha <= 0.5:
                # Fade to white (increase opacity)
                white_alpha = alpha * 2
                current_opacity = interpolate(0.3, 0.8, white_alpha)  # Start from 0.1 instead of 0.2
            else:
                # Fade back to translucent
                trans_alpha = (alpha - 0.5) * 2
                current_opacity = interpolate(0.8, 0.3, trans_alpha)  # End at 0.1 instead of 0.2
            
            # Update opacity only for the back face (the face that field lines pass through)
            # The back face is the large horizontal face facing negative y direction
            if hasattr(gaussian_surface, 'back_face'):
                back_face = gaussian_surface.back_face
                if hasattr(back_face, 'set_opacity'):
                    back_face.set_opacity(current_opacity)
            else:
                # Fallback: find the back face by checking which face is at y = -depth/2
                # The back face should be the second one added (index 1) or we can identify it
                # by checking its position - it should have negative y coordinate relative to center
                for surface in gaussian_surface.submobjects:
                    try:
                        # Check if this is the back face by testing a point
                        if hasattr(surface, 'uv_func'):
                            test_point = surface.uv_func(0, 0)
                            # Back face should have y coordinate at -depth/2 relative to center
                            # Since center is at (0, plate_separation/2, 0), back face y should be less than center y
                            # The back face is defined as y = -depth/2, so test_point[1] should be negative
                            if test_point[1] < 0:
                                if hasattr(surface, 'set_opacity'):
                                    surface.set_opacity(current_opacity)
                                break
                    except:
                        pass
        
        # # Rotate camera slightly to the left before highlighting surface
        # current_theta = self.camera.frame.get_theta()
        # current_phi = self.camera.frame.get_phi()
        # current_gamma = self.camera.frame.get_gamma()
        # current_center = self.camera.frame.get_center()
        # current_height = self.camera.frame.get_height()
        
        # # Rotate slightly to the left (decrease theta by about 15 degrees)
        # left_rotation_theta = current_theta - 15 * DEGREES
        
        self.play(
            self.camera.frame.animate.reorient(side_view_theta-15, side_view_phi, side_view_gamma, 
                                               side_view_center, side_view_height),
            run_time=1.0
        )  # ⏱️ t = 1:02.50
        
        self.wait(0.3)  # ⏱️ t = 1:03.50
        
        dummy_highlight_gauss = Dot().set_opacity(0)
        self.add(dummy_highlight_gauss)
        self.play(
            UpdateFromAlphaFunc(dummy_highlight_gauss, highlight_gaussian_white),
            run_time=2
        )  # ⏱️ t = 1:03.80
        self.remove(dummy_highlight_gauss)
        
        # Ensure back face is back to translucent (more translucent now)
        if hasattr(gaussian_surface, 'back_face'):
            gaussian_surface.back_face.set_opacity(0.3)
        else:
            # Fallback: find and reset back face
            for surface in gaussian_surface.submobjects:
                try:
                    if hasattr(surface, 'uv_func'):
                        test_point = surface.uv_func(0, 0)
                        if test_point[1] < 0:
                            if hasattr(surface, 'set_opacity'):
                                surface.set_opacity(0.3)
                            break
                except:
                    pass
        
        self.wait(1)  # ⏱️ t = 1:05.80
        
        
        # # Create a curved plate function - same dimensions but with outward curvature
        # def create_curved_plate_box(width, height, thickness, plate_color, curvature_radius=2.0):
        #     """
        #     Create a curved plate box with the same dimensions as the flat plate.
        #     The curvature is outward (convex) from the positive plate.
        #     curvature_radius: radius of curvature (smaller = more curved)
        #     """
        #     box = Group()
            
        #     # The main curved face (back face - facing negative y, curved outward)
        #     # Use a parabolic/spherical curvature
        #     def curved_back_face(u, v):
        #         # u: x coordinate, v: z coordinate
        #         # Create outward curvature in the y direction
        #         # Use a parabolic curve: y = curvature_factor * (u^2 + v^2)
        #         curvature_factor = 1.0 / (2 * curvature_radius)  # Controls curvature strength
        #         max_dist = np.sqrt((width/2)**2 + (height/2)**2)
        #         dist_from_center = np.sqrt(u**2 + v**2)
        #         # Normalize and apply curvature
        #         curvature_amount = curvature_factor * (dist_from_center**2) / (max_dist**2 + 0.1)
        #         # Curved outward means positive y offset
        #         y_offset = thickness/2 + curvature_amount * 0.3  # 0.3 controls max curvature height
        #         return np.array([u, y_offset, v])
            
        #     curved_back = ParametricSurface(
        #         uv_func=curved_back_face,
        #         u_range=(-width/2, width/2),
        #         v_range=(-height/2, height/2),
        #         resolution=(16, 16),
        #         color=plate_color
        #     )
        #     curved_back.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
        #     # Front face (facing positive y) - also slightly curved to match
        #     def curved_front_face(u, v):
        #         curvature_factor = 1.0 / (2 * curvature_radius)
        #         max_dist = np.sqrt((width/2)**2 + (height/2)**2)
        #         dist_from_center = np.sqrt(u**2 + v**2)
        #         curvature_amount = curvature_factor * (dist_from_center**2) / (max_dist**2 + 0.1)
        #         y_offset = -thickness/2 - curvature_amount * 0.3
        #         return np.array([u, y_offset, v])
            
        #     curved_front = ParametricSurface(
        #         uv_func=curved_front_face,
        #         u_range=(-width/2, width/2),
        #         v_range=(-height/2, height/2),
        #         resolution=(16, 16),
        #         color=plate_color
        #     )
        #     curved_front.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
        #     # Side faces need to connect the curved front and back
        #     # Left face
        #     def left_face_curved(u, v):
        #         # u: y coordinate, v: z coordinate
        #         # Interpolate between front and back curves
        #         x_pos = -width/2
        #         # Get y positions from front and back curves at this z
        #         curvature_factor = 1.0 / (2 * curvature_radius)
        #         max_dist = np.sqrt((width/2)**2 + (height/2)**2)
        #         dist_from_center = np.sqrt((width/2)**2 + v**2)
        #         curvature_amount = curvature_factor * (dist_from_center**2) / (max_dist**2 + 0.1)
        #         # Interpolate y based on u (which goes from -thickness/2 to thickness/2)
        #         y_back = thickness/2 + curvature_amount * 0.3
        #         y_front = -thickness/2 - curvature_amount * 0.3
        #         # Map u from [-thickness/2, thickness/2] to [y_front, y_back]
        #         t = (u + thickness/2) / thickness
        #         y_pos = y_front + t * (y_back - y_front)
        #         return np.array([x_pos, y_pos, v])
            
        #     left = ParametricSurface(
        #         uv_func=left_face_curved,
        #         u_range=(-thickness/2, thickness/2),
        #         v_range=(-height/2, height/2),
        #         resolution=(8, 16),
        #         color=plate_color
        #     )
        #     left.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
        #     # Right face
        #     def right_face_curved(u, v):
        #         x_pos = width/2
        #         curvature_factor = 1.0 / (2 * curvature_radius)
        #         max_dist = np.sqrt((width/2)**2 + (height/2)**2)
        #         dist_from_center = np.sqrt((width/2)**2 + v**2)
        #         curvature_amount = curvature_factor * (dist_from_center**2) / (max_dist**2 + 0.1)
        #         y_back = thickness/2 + curvature_amount * 0.3
        #         y_front = -thickness/2 - curvature_amount * 0.3
        #         t = (u + thickness/2) / thickness
        #         y_pos = y_front + t * (y_back - y_front)
        #         return np.array([x_pos, y_pos, v])
            
        #     right = ParametricSurface(
        #         uv_func=right_face_curved,
        #         u_range=(-thickness/2, thickness/2),
        #         v_range=(-height/2, height/2),
        #         resolution=(8, 16),
        #         color=plate_color
        #     )
        #     right.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
        #     # Top and bottom faces - also curved
        #     def top_face_curved(u, v):
        #         z_pos = height/2
        #         curvature_factor = 1.0 / (2 * curvature_radius)
        #         max_dist = np.sqrt((width/2)**2 + (height/2)**2)
        #         dist_from_center = np.sqrt(u**2 + (height/2)**2)
        #         curvature_amount = curvature_factor * (dist_from_center**2) / (max_dist**2 + 0.1)
        #         y_back = thickness/2 + curvature_amount * 0.3
        #         y_front = -thickness/2 - curvature_amount * 0.3
        #         t = (v + thickness/2) / thickness
        #         y_pos = y_front + t * (y_back - y_front)
        #         return np.array([u, y_pos, z_pos])
            
        #     top = ParametricSurface(
        #         uv_func=top_face_curved,
        #         u_range=(-width/2, width/2),
        #         v_range=(-thickness/2, thickness/2),
        #         resolution=(16, 8),
        #         color=plate_color
        #     )
        #     top.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
        #     def bottom_face_curved(u, v):
        #         z_pos = -height/2
        #         curvature_factor = 1.0 / (2 * curvature_radius)
        #         max_dist = np.sqrt((width/2)**2 + (height/2)**2)
        #         dist_from_center = np.sqrt(u**2 + (height/2)**2)
        #         curvature_amount = curvature_factor * (dist_from_center**2) / (max_dist**2 + 0.1)
        #         y_back = thickness/2 + curvature_amount * 0.3
        #         y_front = -thickness/2 - curvature_amount * 0.3
        #         t = (v + thickness/2) / thickness
        #         y_pos = y_front + t * (y_back - y_front)
        #         return np.array([u, y_pos, z_pos])
            
        #     bottom = ParametricSurface(
        #         uv_func=bottom_face_curved,
        #         u_range=(-width/2, width/2),
        #         v_range=(-thickness/2, thickness/2),
        #         resolution=(16, 8),
        #         color=plate_color
        #     )
        #     bottom.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
            
        #     box.add(curved_front, curved_back, left, right, top, bottom)
        #     return box
        
        # === PART: ADD ELECTRIC FLUX TEXT ===
        self.wait(5.2)  # ⏱️ t = 1:06.80
        # Write "Electric flux \phi_E" fixed in frame
        electric_flux_text = Tex(r"\text{Electric flux } \phi_E", font_size=36).set_color(WHITE)
        electric_flux_text.fix_in_frame()
        electric_flux_text[13].set_color(YELLOW)
        electric_flux_text.move_to(np.array([4.8, -1.5, 0]))  # Position to the right, below Gauss's Law
        self.play(FadeInByLetter(electric_flux_text), run_time=1.0)  # ⏱️ t = 1:12.00
        
        self.wait(1)  # ⏱️ t = 1:13.00
        
        # === PART: ROTATE CAMERA TO SIDE-ON VIEW ===
        # Rotate camera to view plates side-on before tilting parallelogram
        side_view_theta = 90  # Look from the side
        side_view_phi = 90    # Look down the separation axis
        side_view_gamma = 0
        side_view_center = (0.0, 0, 0.00)
        side_view_height = 6.0
        
        self.play(
            self.camera.frame.animate.reorient(side_view_theta, side_view_phi, side_view_gamma, 
                                               side_view_center, side_view_height),
            run_time=2.0
        )  # ⏱️ t = 1:14.00
        
        self.wait(0.5)  # ⏱️ t = 1:16.00
        
        # === PART: TILT PARALLELOGRAM WITH FLUX VISUALIZATION ===
        tilt_angle = PI / 14  # ~22.5 degrees tilt (PI/8 radians)
        rotation_point = gaussian_surface.get_center()
        
        # Create flux visualization: a meter showing flux magnitude
        # Flux is proportional to cos(angle) where angle is the tilt
        flux_meter_base = Rectangle(width=2.0, height=0.3, stroke_color=WHITE, stroke_width=2, fill_opacity=0)
        flux_meter_base.fix_in_frame()
        flux_meter_base.move_to(np.array([4.8, -2.2, 0]))
        
        # Flux labels
        flux_min_label = Tex(r"\text{Min}", font_size=20).set_color(WHITE)
        flux_min_label.fix_in_frame()
        flux_min_label.move_to(flux_meter_base.get_left() + np.array([-0.1, -0.5, 0]))
        
        flux_max_label = Tex(r"\text{Max}", font_size=20).set_color(WHITE)
        flux_max_label.fix_in_frame()
        flux_max_label.move_to(flux_meter_base.get_right() + np.array([0.1, -0.5, 0]))
        
        # Initial flux value display
        tilt_tracker = ValueTracker(0)

        def get_flux_factor(angle):
            return np.clip(np.cos(angle), 0.0, 1.0)

        def create_flux_value_tex():
            flux_tex = Tex(
                r"\phi_E = " + f"{get_flux_factor(tilt_tracker.get_value()):.2f}" + r" \times \phi_E^{\text{Max}}",
                font_size=24
            )
            flux_tex.set_color(WHITE)

            flux_tex[1].set_color(YELLOW)
            flux_tex[12].set_color(YELLOW)
            # parts = flux_tex.submobjects
            # for part in parts:
            #     try:
            #         if 'E' in part.get_tex_string():
            #             part.set_color(YELLOW)
            #     except AttributeError:
            #         pass
            flux_tex.fix_in_frame()
            flux_tex.move_to(flux_meter_base.get_center() + np.array([0, 0.4, 0]))
            return flux_tex

        initial_flux_value_text = create_flux_value_tex()
        
        # Flux indicator bar that changes with angle (using always_redraw)
        def get_flux_bar():
            flux_factor = get_flux_factor(tilt_tracker.get_value())
            
            # Calculate bar width
            max_width = 2.0
            bar_width = flux_factor * max_width
            
            # Create bar rectangle
            bar = Rectangle(width=bar_width, height=0.25, fill_opacity=0.0, stroke_width=0)
            bar.fix_in_frame()
            
            # Position bar at left edge of meter, centered vertically
            bar.move_to(flux_meter_base.get_left() + np.array([bar_width/2, 0, 0]))
            
            # Update bar color: green for high flux, yellow for medium, red for low
            if flux_factor > 0.5:
                bar_color = interpolate_color(YELLOW, GREEN, (flux_factor - 0.5) * 2)
            else:
                bar_color = interpolate_color(RED, YELLOW, flux_factor * 2)
            bar.set_fill(color=bar_color, opacity=0.8)
            
            return bar
        
        initial_flux_bar = get_flux_bar()

        # Animate initial appearances
        self.play(
            DrawBorderThenFill(flux_meter_base),
            DrawBorderThenFill(initial_flux_bar),
            DrawBorderThenFill(flux_min_label),
            DrawBorderThenFill(flux_max_label),
            DrawBorderThenFill(initial_flux_value_text),
            run_time=1.0
        )  # ⏱️ t = 1:16.50

        self.wait(0.3)  # ⏱️ t = 1:17.50

        # Introduce updater-based versions
        flux_value_text = always_redraw(create_flux_value_tex)
        flux_bar = always_redraw(get_flux_bar)

        flux_value_text_snapshot = create_flux_value_tex()
        flux_bar_snapshot = get_flux_bar()

        self.play(
            ReplacementTransform(initial_flux_value_text, flux_value_text_snapshot),
            ReplacementTransform(initial_flux_bar, flux_bar_snapshot),
            run_time=0.6
        )  # ⏱️ t = 1:17.80

        self.remove(flux_value_text_snapshot, flux_bar_snapshot)
        self.add(flux_bar, flux_value_text)

        self.wait(1.6)  # ⏱️ t = 1:18.40
        
        
        # Animate rotation of parallelogram with flux updates
        from manimlib.animation.rotation import Rotate
        
        def update_flux_during_tilt(mob, alpha):
            current_angle = alpha * tilt_angle
            tilt_tracker.set_value(current_angle)
        
        dummy_flux_updater = Dot().set_opacity(0)
        self.add(dummy_flux_updater)
        
        self.play(
            Rotate(gaussian_surface, tilt_angle, axis=RIGHT, about_point=rotation_point),
            *[Rotate(mesh_grid, tilt_angle, axis=RIGHT, about_point=rotation_point) for mesh_grid in gaussian_mesh_grids],
            UpdateFromAlphaFunc(dummy_flux_updater, update_flux_during_tilt),
            run_time=1.5
        )  # ⏱️ t = 1:20.00
        self.remove(dummy_flux_updater)
        
        # Ensure final values are set
        tilt_tracker.set_value(tilt_angle)
        
        # Briefly rotate camera left and highlight surface
        # current_theta = self.camera.frame.get_theta()
        # current_phi = self.camera.frame.get_phi()
        # current_gamma = self.camera.frame.get_gamma()
        # current_center = self.camera.frame.get_center()
        # current_height = self.camera.frame.get_height()
        
        # left_theta = current_theta - 10 * DEGREES

        self.play(
            self.camera.frame.animate.reorient(side_view_theta-15, side_view_phi, side_view_gamma, 
                                               side_view_center, side_view_height),
            run_time=1.0
        )  # ⏱️ t = 1:21.50
        
        short_dummy_highlight = Dot().set_opacity(0)
        self.add(short_dummy_highlight)
        self.play(
            UpdateFromAlphaFunc(short_dummy_highlight, highlight_gaussian_white),
            run_time=1.0
        )  # ⏱️ t = 1:22.50
        self.remove(short_dummy_highlight)
        self.wait(2)  # ⏱️ t = 1:23.50
        
        self.play(
            self.camera.frame.animate.reorient(side_view_theta, side_view_phi, side_view_gamma, 
                                               side_view_center, side_view_height),
            run_time=1.0
        )  # ⏱️ t = 1:25.50
        
        self.wait(0.5)  # ⏱️ t = 1:26.50
        
        # Rotate parallelogram back to original position with flux updates
        def update_flux_during_return(mob, alpha):
            current_angle = tilt_angle * (1 - alpha)
            tilt_tracker.set_value(current_angle)
        
        dummy_flux_updater2 = Dot().set_opacity(0)
        self.add(dummy_flux_updater2)
        
        self.play(
            Rotate(gaussian_surface, -tilt_angle, axis=RIGHT, about_point=rotation_point),
            *[Rotate(mesh_grid, -tilt_angle, axis=RIGHT, about_point=rotation_point) for mesh_grid in gaussian_mesh_grids],
            UpdateFromAlphaFunc(dummy_flux_updater2, update_flux_during_return),
            run_time=1.5
        )  # ⏱️ t = 1:27.00
        self.remove(dummy_flux_updater2)
        
        # Ensure final values are set
        tilt_tracker.set_value(0)
        self.wait(3.5)  # ⏱️ t = 1:28.50
        self.play(
            self.camera.frame.animate.reorient(89, 89, 0, (-2.0, 1.81, 0.3), 7.81),
            run_time=1.5
        )  # ⏱️ t = 1:32.00

        # Compute screen directions for rearranging elements
        frame = self.camera.frame

        def get_screen_vector(direction):
            vec = frame.from_fixed_frame_point(np.array(direction), relative=True)
            norm = np.linalg.norm(vec)
            return vec / norm if norm > 1e-8 else vec

        screen_right_dir = get_screen_vector([1, 0, 0])
        screen_left_dir = -screen_right_dir
        screen_up_dir = get_screen_vector([0, 1, 0])
        screen_back_dir = get_screen_vector([0, 0, -1])

        # Freeze flux value text before repositioning
        flux_value_text_static = flux_value_text.copy()
        flux_value_text_static.clear_updaters()
        flux_value_text_static.move_to(flux_meter_base.get_center() + np.array([0, 0.4, 0]))
        self.remove(flux_value_text)
        flux_value_text = flux_value_text_static
        self.add(flux_value_text)

        flux_shift = screen_left_dir * 0.7 - screen_up_dir * 0.3
        small_diagram_shift = screen_right_dir * 3.5 + screen_up_dir * 0.2 - screen_back_dir * 1.0

        self.play(
            electric_flux_text.animate.shift(flux_shift),
            flux_meter_base.animate.shift(flux_shift),
            flux_min_label.animate.shift(flux_shift),
            flux_max_label.animate.shift(flux_shift),
            flux_value_text.animate.shift(flux_shift),
            run_time=1.5
        )  # ⏱️ t = 1:33.50

        # Update electric flux headline to include dot product form
        electric_flux_equation = Tex(r"\text{Electric flux } \phi_E = \vec{E}\cdot\vec{A}", font_size=32).set_color(WHITE)
        electric_flux_equation.fix_in_frame()
        electric_flux_equation.move_to(electric_flux_text.get_center())
        electric_flux_equation[13].set_color(YELLOW)
        electric_flux_equation[15:17].set_color(YELLOW)
        electric_flux_equation[18:20].set_color(GREY)
        self.play(ReplacementTransform(electric_flux_text, electric_flux_equation), run_time=1.0)  # ⏱️ t = 1:35.00
        self.wait(0.5)  # ⏱️ t = 1:36.00
        electric_flux_text = electric_flux_equation

        # Auxiliary area element matching the parallelogram orientation
        small_plane_center = gaussian_surface.get_center() + small_diagram_shift
        plane_size = 1.2

        def auxiliary_plane(u, v):
            return np.array([u, 0, v]) + small_plane_center

        gaussian_center_3d = gaussian_surface.get_center()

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

        small_area_caption = TexText('Small chunk of area:', font_size=28).set_color(WHITE)
        small_area_caption.fix_in_frame()
        small_area_caption.move_to(np.array([4.0, 1.8, 0]))

        self.play(
            DrawMeshThenFill3D(surface_plane_obj),
            FadeIn(surface_mesh),
            FadeInByLetter(small_area_caption),
            run_time=1.0
        )  # ⏱️ t = 1:36.50
        
        # Electric field line through auxiliary plane
        field_line_length = 1.8
        field_line_arrow = Arrow3D(
            start=small_plane_center + np.array([0, field_line_length / 2, 0]),
            end=small_plane_center + np.array([0, -field_line_length / 2, 0]),
            thickness=0.08,
            height=0.2,
            base_radius=0.08,
            color=YELLOW
        )
        field_line_arrow.set_color(YELLOW)

        frame = self.camera.frame

        def create_e_label():
            label = Tex(r"\vec{E}", font_size=28).set_color(YELLOW)
            label.fix_in_frame()
            label.move_to(frame.from_fixed_frame_point(small_plane_center + np.array([0.45, 0.1, 0])))
            return label

        e_label_initial = create_e_label()

        # Area vector perpendicular to plane
        area_vector_length = 0.6
        initial_normal = np.array([0, -1, 0])
        area_vector_arrow = Arrow3D(
            start=small_plane_center,
            end=small_plane_center + initial_normal * area_vector_length,
            thickness=0.09,
            height=0.18,
            base_radius=0.09,
            color=GREY_B
        )
        area_vector_arrow.set_color(GREY_B)

        def create_da_label():
            tip_point = area_vector_arrow.get_end()
            label = Tex(r"\vec{A}", font_size=26).set_color(GREY_B)
            label.fix_in_frame()
            label.move_to(frame.from_fixed_frame_point(tip_point) + np.array([0.25, 0.18, 0]))
            return label

        da_label_initial = create_da_label()

        self.play(
            DrawMeshThenFill3D(field_line_arrow),
            FadeIn(e_label_initial),
            DrawMeshThenFill3D(area_vector_arrow),
            FadeIn(da_label_initial),
            run_time=1.5
        )  # ⏱️ t = 1:37.50

        e_label = always_redraw(create_e_label)
        da_label = always_redraw(create_da_label)
        self.add(e_label, da_label)
        self.remove(e_label_initial, da_label_initial)
        self.wait(3)  # ⏱️ t = 1:39.00
        # Remove numeric flux readout in preparation for analytic form
        self.play(FadeOutByLetter(flux_value_text), run_time=0.6)  # ⏱️ t = 1:42.00
        flux_value_text = None

        electric_flux_magnitude_text = Tex(
            r"\text{Electric flux } \phi_E = |\vec{E}||\vec{A}| \cos(\theta)",
            font_size=32
        ).set_color(WHITE)
        electric_flux_magnitude_text[13].set_color(YELLOW)
        electric_flux_magnitude_text[16:18].set_color(YELLOW)
        electric_flux_magnitude_text[20:22].set_color(GREY_B)

        electric_flux_magnitude_text.fix_in_frame()
        electric_flux_magnitude_text.move_to(electric_flux_text.get_center())
        self.play(ReplacementTransform(electric_flux_text, electric_flux_magnitude_text), run_time=1.0)  # ⏱️ t = 1:42.60
        electric_flux_text = electric_flux_magnitude_text

        # Display cos(theta) updater beneath formula
        theta_tracker = ValueTracker(0)
        cos_text_anchor = electric_flux_text.get_center() + np.array([0, -0.45, 0])
        cos_text = always_redraw(
            lambda: Tex(
                r"\cos(" + f"{np.degrees(theta_tracker.get_value()):.0f}" + r"^\circ) = "
                + f"{np.cos(theta_tracker.get_value()):.3f}",
                font_size=24
            ).set_color(WHITE).fix_in_frame().move_to(cos_text_anchor)
        )

        cos_text_initial = Tex(r"\cos(0^\circ) = 1.000", font_size=24).set_color(WHITE)
        cos_text_initial.fix_in_frame()
        cos_text_initial.move_to(cos_text_anchor)
        self.wait(6.4)  # ⏱️ t = 1:43.60
        self.play(FadeInByLetter(cos_text_initial), run_time=0.8)  # ⏱️ t = 1:50.00
        self.add(cos_text)
        self.remove(cos_text_initial)

        self.wait(6.2)  # ⏱️ t = 1:50.80

        max_rotation_angle = PI / 2  # 90 degrees total rotation

        rotation_dummy = Dot().set_opacity(0)
        self.add(rotation_dummy)

        def update_rotation(mob, alpha):
            current_angle = alpha * max_rotation_angle
            theta_tracker.set_value(current_angle)
            tilt_tracker.set_value(current_angle)

        self.play(
            Rotate(gaussian_surface, max_rotation_angle, axis=RIGHT, about_point=gaussian_center_3d),
            *[Rotate(mesh_grid, max_rotation_angle, axis=RIGHT, about_point=gaussian_center_3d) for mesh_grid in gaussian_mesh_grids],
            Rotate(surface_plane_obj, max_rotation_angle, axis=RIGHT, about_point=small_plane_center),
            Rotate(surface_mesh, max_rotation_angle, axis=RIGHT, about_point=small_plane_center),
            Rotate(area_vector_arrow, max_rotation_angle, axis=RIGHT, about_point=small_plane_center),
            UpdateFromAlphaFunc(rotation_dummy, update_rotation),
            run_time=3.0
        )  # ⏱️ t = 1:57.00
        self.remove(rotation_dummy)

        self.wait(1.5)  # ⏱️ t = 1:60.00

        # Rotate auxiliary plane back to original orientation in sync with gaussian surface
        rotation_dummy_back = Dot().set_opacity(0)
        self.add(rotation_dummy_back)

        def update_rotation_back(mob, alpha):
            current_angle = max_rotation_angle * (1 - alpha)
            theta_tracker.set_value(current_angle)
            tilt_tracker.set_value(current_angle)

        self.play(
            Rotate(gaussian_surface, -max_rotation_angle, axis=RIGHT, about_point=gaussian_center_3d),
            *[Rotate(mesh_grid, -max_rotation_angle, axis=RIGHT, about_point=gaussian_center_3d) for mesh_grid in gaussian_mesh_grids],
            Rotate(surface_plane_obj, -max_rotation_angle, axis=RIGHT, about_point=small_plane_center),
            Rotate(surface_mesh, -max_rotation_angle, axis=RIGHT, about_point=small_plane_center),
            Rotate(area_vector_arrow, -max_rotation_angle, axis=RIGHT, about_point=small_plane_center),
            UpdateFromAlphaFunc(rotation_dummy_back, update_rotation_back),
            run_time=3.0
        )  # ⏱️ t = 2:01.50
        self.remove(rotation_dummy_back)

        # Ensure trackers reset to initial values
        theta_tracker.set_value(0)
        tilt_tracker.set_value(0)

        self.wait(0.5)  # ⏱️ t = 2:04.50

        # Replace the Gaussian plane with the full Gaussian box before introducing the flux integral
        self.play(
            FadeMeshThenUnDraw3D(self.gaussian_surface),
            FadeOut(self.gaussian_mesh_grids),
            run_time=1.0,
        )  # ⏱️ t = 2:05.00
        gaussian_surface = self.gaussian_surface_box
        gaussian_mesh_grids = self.gaussian_surface_box_mesh
        self.gaussian_surface = gaussian_surface
        self.gaussian_mesh_grids = gaussian_mesh_grids
        self.add(gaussian_surface, gaussian_mesh_grids)
        self.play(
            DrawMeshThenFill3D(gaussian_surface),
            FadeIn(gaussian_mesh_grids),
            run_time=1.0,
        )  # ⏱️ t = 2:06.00
        self.wait(5)  # ⏱️ t = 2:07.00

        # Highlight the auxiliary diagram
        # inset_group = Group(surface_plane_obj, surface_mesh, field_line_arrow, area_vector_arrow)
        highlight_color = '#C0C0C0'
        # original_colors = []
        # for mob in inset_group:
        #     if hasattr(mob, 'get_color'):
        #         original_colors.append(mob.get_color())
        #     else:
        #         original_colors.append(None)

        # def set_inset_color(color):
        #     for submob in inset_group:
        #         if hasattr(submob, 'set_color'):
        #             submob.set_color(color)

        # set_inset_color(highlight_color)
        # self.wait(0.2)
        # for submob, color in zip(inset_group, original_colors):
        #     if color is not None:
        #         submob.set_color(color)

            # surface_plane_obj.animate.set_color(vibrant_red),
            # surface_mesh.animate.set_color(vibrant_red),
            # area_vector_arrow.animate.set_color(vibrant_red),
        # self.play(
        #     field_line_arrow.animate.set_color(vibrant_red),
        #     run_time=0.5
        # )
        #     # surface_plane_obj.animate.set_color(WHITE),
        #     # surface_mesh.animate.set_color(WHITE),
        #     # area_vector_arrow.animate.set_color(GREY_B),
        # self.play(
        #     field_line_arrow.animate.set_color(YELLOW),
        #     run_time=0.5
        # )


        # Swing the electric field vector about its center point
        def apply_rotation(angle, duration):
            start_angle = theta_tracker.get_value()

            def update_theta(mob, alpha):
                theta_tracker.set_value(start_angle + alpha * angle)

            rotation_tracker = Dot().set_opacity(0)
            self.add(rotation_tracker)
            self.play(
                Rotate(field_line_arrow, angle, axis=RIGHT, about_point=small_plane_center),
                UpdateFromAlphaFunc(rotation_tracker, update_theta),
                run_time=duration
            )  # ⏱️ t = 2:12.00
            self.remove(rotation_tracker)

        field_rotation_angle = PI / 4
        apply_rotation(field_rotation_angle, 1)
        apply_rotation(-2 * field_rotation_angle, 1)
        apply_rotation(field_rotation_angle, 1)
        # self.wait(2)
        ####COMMENT OUT AT END, THIS IS JUST A TIME PLACEHOLDER
        self.wait(1)  # ⏱️ t = 2:13.00
        # Freeze updater-driven elements for fade out
        cos_text_static = cos_text.copy()
        cos_text_static.clear_updaters()
        cos_text_static.move_to(cos_text.get_center())
        self.remove(cos_text)
        cos_text = None

        flux_elements = [flux_meter_base, flux_min_label, flux_max_label]

        if flux_bar is not None:
            flux_bar_static = flux_bar.copy()
            flux_bar_static.clear_updaters()
            flux_bar_static.move_to(flux_bar.get_center())
            self.remove(flux_bar)
            flux_bar = flux_bar_static
            self.add(flux_bar)
            flux_elements.append(flux_bar)

        flux_group = VGroup(*flux_elements)
        self.play(
            FadeOut(flux_group),
            UnDrawBorderThenFadeFill(cos_text_static),
            run_time=1
        )  # ⏱️ t = 2:14.00
        for mob in flux_group:
            if mob in self.mobjects:
                self.remove(mob)
        if cos_text_static in self.mobjects:
            self.remove(cos_text_static)

        flux_bar = None



        # Transform the electric flux headline into integral form
        flux_integral_text = Tex(
            r"\text{Total electric flux } \Phi_E = \oint_S \vec{E}\cdot \vec{dA}",
            font_size=32
        ).set_color(WHITE)
        flux_integral_text[18].set_color(YELLOW)
        flux_integral_text[22:24].set_color(YELLOW)
        flux_integral_text[25:28].set_color(GREY_B)
        flux_integral_text.fix_in_frame()
        flux_integral_text.move_to(electric_flux_text.get_center())
        self.play(ReplacementTransform(electric_flux_text, flux_integral_text), run_time=1.0)  # ⏱️ t = 2:15.00
        electric_flux_text = flux_integral_text
        self.wait(5)  # ⏱️ t = 2:16.00

        self.play(FlashAround(flux_integral_text[20:22], color=YELLOW))  # ⏱️ t = 2:21.00
        self.wait(1.5)  # ⏱️ t = 2:22.00
        self.play(
            FlashAround(flux_integral_text[22:24], color=YELLOW),
            field_line_arrow.animate.set_color(vibrant_red),
            run_time=0.8,
        )  # ⏱️ t = 2:23.50
        self.play(field_line_arrow.animate.set_color(YELLOW), run_time=0.2)  # ⏱️ t = 2:24.30
        self.wait(0.5)  # ⏱️ t = 2:24.50
        self.play(
            FlashAround(flux_integral_text[25:28], color=YELLOW),
            area_vector_arrow.animate.set_color(vibrant_red),
            run_time=0.8
        )  # ⏱️ t = 2:25.00
        self.play(area_vector_arrow.animate.set_color(GREY_B), run_time=0.2)  # ⏱️ t = 2:25.80
        self.wait(7)  # ⏱️ t = 2:26.00
        gauss_label = TexText("Gauss:", font_size=30).set_color(YELLOW)
        gauss_label.fix_in_frame()
        gauss_label.next_to(electric_flux_text, DOWN, buff=0.4)

        proportional_text = Tex(r"\Phi_E \propto Q", font_size=30).set_color(WHITE)
        proportional_text.fix_in_frame()
        proportional_text[1].set_color(YELLOW)
        proportional_text[3].set_color(vibrant_red)
        proportional_text.next_to(gauss_label, DOWN, buff=0.25)

        self.play(FadeInByLetter(gauss_label), FadeInByLetter(proportional_text), run_time=1.0)  # ⏱️ t = 2:33.00
        self.wait(11.0)  # ⏱️ t = 2:34.00


        
        flux_equals_charge_text = Tex(r"\Phi_E = \dfrac{Q}{\varepsilon_0}", font_size=32).set_color(WHITE)
        flux_equals_charge_text.fix_in_frame()
        flux_equals_charge_text[1].set_color(YELLOW)
        flux_equals_charge_text[3].set_color(vibrant_red)
        flux_equals_charge_text.move_to(proportional_text.get_center())

        self.play(ReplacementTransform(proportional_text, flux_equals_charge_text), run_time=1)  # ⏱️ t = 2:45.00
        self.wait(1.0)  # ⏱️ t = 2:46.00

        self.play(FadeOutByLetter(electric_flux_text), run_time=1)  # ⏱️ t = 2:47.00
        electric_flux_text = None

        integral_equals_text = Tex(r"\oint_S \vec{E}\cdot \vec{dA} = \dfrac{Q}{\varepsilon_0}", font_size=32).set_color(WHITE)
        integral_equals_text.fix_in_frame()
        integral_equals_text[2:4].set_color(YELLOW)
        integral_equals_text[5:8].set_color(GREY_B)
        integral_equals_text[9].set_color(vibrant_red)
        integral_equals_text.move_to(flux_equals_charge_text.get_center())

        self.play(ReplacementTransform(flux_equals_charge_text, integral_equals_text), run_time=1)  # ⏱️ t = 2:48.00
        self.wait(1.0)  # ⏱️ t = 2:49.00

        charge_equals_text = Tex(r"Q = \varepsilon_0 \oint_S \vec{E}\cdot \vec{dA}", font_size=32).set_color(WHITE)
        charge_equals_text.fix_in_frame()
        charge_equals_text[0].set_color(vibrant_red)
        charge_equals_text[6:8].set_color(YELLOW)
        charge_equals_text[9:12].set_color(GREY_B)
        charge_equals_text.move_to(integral_equals_text.get_center())

        self.play(ReplacementTransform(integral_equals_text, charge_equals_text), run_time=1)  # ⏱️ t = 2:50.00

        final_flash_target = SurroundingRectangle(charge_equals_text, color=YELLOW, buff=0.3)
        final_flash_target.fix_in_frame()
        self.play(FlashAround(final_flash_target,color=YELLOW), run_time=1)  # ⏱️ t = 2:51.00

        # Sequentially highlight each electric field arrow in the main diagram
        def set_arrow_color(arrow, color):
            arrow.set_color(color)
            if hasattr(arrow, 'shaft'):
                arrow.shaft.set_color(color)
            if hasattr(arrow, 'cone'):
                arrow.cone.set_color(color)

        if hasattr(self, 'field_arrows_3d'):
            for arrow in self.field_arrows_3d:
                self.play(arrow.animate.set_color(vibrant_red), run_time=0.18)  # ⏱️ t = 2:52.00
                set_arrow_color(arrow, vibrant_red)
                self.play(arrow.animate.set_color(YELLOW), run_time=0.18)  # ⏱️ t = 2:52.18
                set_arrow_color(arrow, YELLOW)

        self.wait(0.5)  # ⏱️ t = 2:52.36

        three_d_candidates = []

        maybe_capacitor_group = locals().get('capacitor_group', None)
        if maybe_capacitor_group is not None:
            three_d_candidates.append(maybe_capacitor_group)

        for attr_name in (
            'capacitor_3d_group',
            'capacitor_3d',
            'top_plate',
            'bottom_plate',
            'top_wire',
            'bottom_wire',
            'field_arrows_3d',
            'field_arrows_3d_second'
        ):
            attr_value = getattr(self, attr_name, None)
            if attr_value is not None:
                three_d_candidates.append(attr_value)

        three_d_candidates.extend(
            [
                gaussian_surface,
                *gaussian_mesh_grids,
                surface_plane_obj,
                surface_mesh,
                field_line_arrow,
                area_vector_arrow
            ]
        )
        three_d_mobjects = Group(*[mob for mob in three_d_candidates if mob is not None])

        text_mobjects = [gauss_label, charge_equals_text, final_flash_target, small_area_caption]
        if electric_flux_text is not None and electric_flux_text in self.mobjects:
            text_mobjects.append(electric_flux_text)
        if e_label in self.mobjects:
            text_mobjects.append(e_label)
        if da_label in self.mobjects:
            text_mobjects.append(da_label)

        self.play(
            FadeMeshThenUnDraw3D(three_d_mobjects),
            *[
                UnDrawBorderThenFadeFill(mob) if mob not in (e_label, da_label) else FadeOutByLetter(mob)
                for mob in text_mobjects
                if mob in self.mobjects
            ],
            run_time=1
        )  # ⏱️ t = 2:52.86
        self.wait(0.1)  # ⏱️ t = 2:53.86


class Capacitor5(InteractiveScene):
    def construct(self):

        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_9_Capacitors/audio/Lecture_9_capacitance_5.mp3')

        vibrant_red = "#E63946"
        vibrant_blue = "#457B9D"
        teal_color = TEAL
        yellow_color = YELLOW
        gray_color = GREY_B
        gold_color = GOLD

        # --- Recreate summary diagram ---
        right_column_x = -5
        charge_text = TexText("Charge $Q$", font_size=56).set_color(vibrant_red)
        charge_text.fix_in_frame()
        charge_text.move_to(np.array([right_column_x, 2.4, 0]))

        electric_field_text = TexText(r"Electric field $\vec{E}$", font_size=56).set_color(yellow_color)
        electric_field_text.fix_in_frame()
        electric_field_text.move_to(np.array([right_column_x, 0.5, 0]))

        voltage_text = TexText("Voltage $V$", font_size=56).set_color(teal_color)
        voltage_text.fix_in_frame()
        voltage_text.move_to(np.array([right_column_x, -1.9, 0]))

        arrow_q_to_e = Arrow(
            start=charge_text.get_bottom() + np.array([0, -0.15, 0]),
            end=electric_field_text.get_top() + np.array([0, 0.15, 0]),
            stroke_width=5,
            color=WHITE,
            buff=0.0
        )
        arrow_q_to_e.fix_in_frame()

        arrow_e_to_v = Arrow(
            start=electric_field_text.get_bottom() + np.array([0, -0.15, 0]),
            end=voltage_text.get_top() + np.array([0, 0.15, 0]),
            stroke_width=5,
            color=WHITE,
            buff=0.0
        )
        arrow_e_to_v.fix_in_frame()

        voltage_equation = Tex(r"V = \int \vec{E} \cdot d\vec{r}", font_size=32)
        voltage_equation.fix_in_frame()
        voltage_equation.next_to(arrow_e_to_v, RIGHT, buff=0.45)
        voltage_equation.set_color(WHITE)
        voltage_equation.set_color_by_tex("V", teal_color)
        voltage_equation.set_color_by_tex(r"\vec{E}", yellow_color)
        voltage_equation.set_color_by_tex(r"d\vec{r}", gold_color)

        gauss_law_equation = Tex(r"Q = \varepsilon_0 \int \vec{E}\cdot d\vec{A}", font_size=32)
        gauss_law_equation.fix_in_frame()
        gauss_law_equation.next_to(arrow_q_to_e, RIGHT, buff=0.45)
        gauss_law_equation.set_color(WHITE)
        gauss_law_equation.set_color_by_tex("Q", vibrant_red)
        # gauss_law_equation.set_color_by_tex(r"\varepsilon_0", gray_color)
        gauss_law_equation.set_color_by_tex(r"\vec{E}", yellow_color)
        gauss_law_equation.set_color_by_tex(r"d\vec{A}", GREY_B)

        question_mark = TexText("?", font_size=72, color=YELLOW)
        question_mark.fix_in_frame()
        arrow_midpoint = (arrow_q_to_e.get_start() + arrow_q_to_e.get_end()) / 2
        question_mark.move_to(arrow_midpoint + np.array([0.6, 0, 0]))

        self.play(
            FadeIn(charge_text),
            FadeIn(electric_field_text),
            FadeIn(voltage_text),
            run_time=1.5
        )  # ⏱️ t = 0:00.00
        self.play(
            DrawBorderThenFill(arrow_q_to_e),
            DrawBorderThenFill(arrow_e_to_v),
            FadeIn(question_mark),
            FadeIn(voltage_equation),
            run_time=1.3
        )  # ⏱️ t = 0:01.50
        self.wait(0.7)  # ⏱️ t = 0:02.80

        self.play(ReplacementTransform(question_mark, gauss_law_equation), run_time=1.2)  # ⏱️ t = 0:03.50
        self.wait(1.8)  # ⏱️ t = 0:04.70

        # --- Capacitance chain of substitutions ---
        capacitance_base = Tex(r"C = \frac{Q}{V}", font_size=64)
        capacitance_base.fix_in_frame()
        capacitance_base.move_to(np.array([2, 0, 0]))
        capacitance_base[0].set_color(vibrant_blue)
        capacitance_base[2].set_color(vibrant_red)
        capacitance_base[4].set_color(TEAL)


        self.play(FadeInByLetter(capacitance_base), run_time=1.5)  # ⏱️ t = 0:06.50
        self.wait(0.7)  # ⏱️ t = 0:08.00

        capacitance_with_gauss = Tex(
            r"C = \frac{\varepsilon_0 \oint_S \vec{E}\cdot d\vec{A}}{V}",
            font_size=60
        )
        capacitance_with_gauss.fix_in_frame()
        capacitance_with_gauss.move_to(capacitance_base.get_center())
        capacitance_with_gauss.set_color(WHITE)
        capacitance_with_gauss[0].set_color(vibrant_blue)
        capacitance_with_gauss[6:8].set_color(YELLOW)
        capacitance_with_gauss[9:12].set_color(GREY)
        capacitance_with_gauss[13].set_color(TEAL)


        self.play(ReplacementTransform(capacitance_base, capacitance_with_gauss), run_time=1)  # ⏱️ t = 0:08.70
        self.wait(0.7)  # ⏱️ t = 0:09.70

        capacitance_all_field = Tex(
            r"C = \frac{\varepsilon_0 \oint_S \vec{E}\cdot d\vec{A}}{\int \vec{E}\cdot d\vec{r}}",
            font_size=60
        )
        capacitance_all_field.fix_in_frame()
        capacitance_all_field.move_to(capacitance_with_gauss.get_center())
        capacitance_all_field.set_color(WHITE)
        capacitance_all_field[0].set_color(vibrant_blue)
        capacitance_all_field[6:8].set_color(YELLOW)
        capacitance_all_field[9:12].set_color(GREY)
        capacitance_all_field[14:16].set_color(YELLOW)
        capacitance_all_field[17:20].set_color(gold_color)
        # capacitance_all_field.set_color_by_tex("C", vibrant_blue)
        # capacitance_all_field.set_color_by_tex(r"\varepsilon_0", gray_color)
        # capacitance_all_field.set_color_by_tex(r"\vec{E}", yellow_color)
        # capacitance_all_field.set_color_by_tex(r"d\vec{A}", vibrant_blue)
        # capacitance_all_field.set_color_by_tex(r"d\vec{\ell}", gold_color)

        self.play(ReplacementTransform(capacitance_with_gauss, capacitance_all_field), run_time=1)  # ⏱️ t = 0:10.40
        self.wait(1.6)  # ⏱️ t = 0:11.40

        self.play(FlashAround(capacitance_all_field, time_width=0.6, stroke_width=6, color=YELLOW), run_time=0.6)  # ⏱️ t = 0:13.00
        self.wait(2.4)  # ⏱️ t = 0:13.60
        self.wait(9)  # ⏱️ t = 0:16.00

        fade_targets = []
        for obj in [charge_text, electric_field_text, voltage_text, arrow_q_to_e, arrow_e_to_v, gauss_law_equation, voltage_equation]:
            if obj in self.mobjects:
                fade_targets.append(obj)

        fade_anims = []
        for target in fade_targets:
            if isinstance(target, Arrow):
                fade_anims.append(FadeOut(target))
            else:
                fade_anims.append(UnDrawBorderThenFadeFill(target))
        if fade_anims:
            self.play(*fade_anims, run_time=1.0)  # ⏱️ t = 0:25.00
        self.wait(1)  # ⏱️ t = 0:26.00
        self.play(capacitance_all_field.animate.move_to(np.array([-3.6, 2, 0])), run_time=1.0)  # ⏱️ t = 0:27.00
        self.wait(0.3)  # ⏱️ t = 0:28.00

        # --- Auxiliary 3D field lines (bottom-left quadrant) ---
        def create_field_lines(
            num_cols,
            num_rows,
            length,
            horizontal_spacing,
            depth_spacing,
            curvature,
            straight,
            center,
        ):
            shaft_thickness = 0.1
            arrow_head_full_length = 0.5
            arrow_base_radius = shaft_thickness * 1.1
            arrow_color = YELLOW
            line_color = YELLOW

            top_y = center[1] + length / 2
            bottom_y = center[1] - length / 2

            max_horizontal_range = max(horizontal_spacing * (num_cols - 1) / 2, 1e-6)
            max_depth_range = max(depth_spacing * (num_rows - 1) / 2, 1e-6)

            def smoothstep(t):
                t = np.clip(t, 0.0, 1.0)
                return t * t * (3 - 2 * t)

            def build_curved_segments(points):
                segments = Group()

                head_start = points[-1]
                head_start_segment_index = len(points) - 2
                accumulated = 0.0
                for idx in range(len(points) - 1, 0, -1):
                    seg_vec = points[idx] - points[idx - 1]
                    seg_len = np.linalg.norm(seg_vec)
                    if seg_len < 1e-6:
                        continue
                    if accumulated + seg_len >= arrow_head_full_length:
                        remaining = arrow_head_full_length - accumulated
                        ratio = remaining / seg_len if seg_len > 1e-6 else 0.0
                        head_start = points[idx] - seg_vec * ratio
                        head_start_segment_index = idx - 1
                        break
                    accumulated += seg_len
                else:
                    head_start = points[0]
                    head_start_segment_index = 0

                shaft_points = [points[0]]
                for idx in range(1, len(points)):
                    if idx <= head_start_segment_index:
                        shaft_points.append(points[idx])
                    else:
                        shaft_points.append(head_start)
                        break

                for idx in range(len(shaft_points) - 1):
                    start = shaft_points[idx]
                    end = shaft_points[idx + 1]
                    if np.linalg.norm(end - start) < 1e-6:
                        continue
                    line_segment = Line3D(
                        start=start,
                        end=end,
                        width=shaft_thickness,
                        color=line_color,
                    )
                    segments.add(line_segment)

                arrow_direction = points[-1] - head_start
                arrow_dir_norm = np.linalg.norm(arrow_direction)
                if arrow_dir_norm < 1e-6:
                    arrow_direction = np.array([0, arrow_head_full_length, 0])
                    arrow_dir_norm = np.linalg.norm(arrow_direction)
                arrow_direction_unit = arrow_direction / arrow_dir_norm
                arrow_end = points[-1]
                head_length_actual = arrow_head_full_length if arrow_dir_norm >= arrow_head_full_length else arrow_dir_norm

                arrow_segment = Arrow3D(
                    start=head_start,
                    end=arrow_end,
                    thickness=shaft_thickness,
                    height=head_length_actual,
                    base_radius=arrow_base_radius,
                    color=arrow_color,
                )
                if hasattr(arrow_segment, "shaft"):
                    arrow_segment.shaft.set_color(arrow_color)
                if hasattr(arrow_segment, "cone"):
                    arrow_segment.cone.set_color(arrow_color)
                segments.add(arrow_segment)
                return segments

            field_lines = Group()

            for i in range(num_cols):
                for j in range(num_rows):
                    x_offset = (i - (num_cols - 1) / 2) * horizontal_spacing
                    z_offset = (j - (num_rows - 1) / 2) * depth_spacing

                    start_point = np.array([center[0] + x_offset, top_y, center[2] + z_offset])
                    end_point = np.array([center[0] + x_offset, bottom_y, center[2] + z_offset])

                    horizontal_ratio = smoothstep(abs(x_offset) / max_horizontal_range)
                    depth_ratio = smoothstep(abs(z_offset) / max_depth_range)
                    edge_weight = max(horizontal_ratio, depth_ratio)
                    local_curvature = 0.0 if straight else curvature * edge_weight
                    lateral_sign = np.sign(x_offset) if abs(x_offset) >= 1e-6 else 0.0
                    depth_sign = np.sign(z_offset) if abs(z_offset) >= 1e-6 else 0.0

                    if straight or local_curvature < 1e-4:
                        arrow = Arrow3D(
                            start=start_point,
                            end=end_point,
                            thickness=shaft_thickness,
                            height=arrow_head_full_length,
                            base_radius=arrow_base_radius,
                            color=arrow_color,
                        )
                        if hasattr(arrow, "shaft"):
                            arrow.shaft.set_color(arrow_color)
                        if hasattr(arrow, "cone"):
                            arrow.cone.set_color(arrow_color)
                        field_lines.add(arrow)
                        continue

                    samples = np.linspace(0, 1, 20)
                    curve_points = []
                    for t in samples:
                        bend_profile = np.sin(np.pi * t)
                        lateral_bend = local_curvature * bend_profile * lateral_sign
                        depth_bend = local_curvature * 0.5 * bend_profile * depth_sign
                        y_val = top_y - t * length
                        x_val = center[0] + x_offset + lateral_bend
                        z_val = center[2] + z_offset + depth_bend
                        curve_points.append(np.array([x_val, y_val, z_val]))

                    segments = build_curved_segments(curve_points)
                    field_lines.add(segments)

            return field_lines

        field_line_params = dict(
            num_cols=3,
            num_rows=3,
            length=2.0,
            horizontal_spacing=1.0,
            depth_spacing=1.0,
            curvature=0.7,
            straight=False,
            center=np.array([-4.2, -1.2, 0.0]),
        )
        base_field_line_params = field_line_params.copy()

        def compute_dense_params(base_count, base_spacing):
            if base_count <= 1:
                return base_count, base_spacing
            dense_count = base_count * 2 - 1
            base_span = base_spacing * (base_count - 1)
            if dense_count <= 1 or base_span <= 1e-6:
                dense_spacing = base_spacing
            else:
                dense_spacing = base_span / (dense_count - 1)
            return dense_count, dense_spacing

        def compute_thinned_params(current_count, current_spacing):
            if current_count <= 2:
                return current_count, current_spacing
            new_count = (current_count + 1) // 2
            if new_count < 2:
                new_count = 2
            span = current_spacing * (current_count - 1)
            if new_count > 1 and span > 1e-6:
                new_spacing = span / (new_count - 1)
            else:
                new_spacing = current_spacing
            return new_count, new_spacing

        field_lines_group = create_field_lines(**field_line_params)
        field_rotation_center = field_line_params["center"].copy()

        def field_rotation_updater(mob, dt):
            mob.rotate(0.35 * dt, axis=UP, about_point=field_rotation_center)

        self.play(DrawMeshThenFill3D(field_lines_group), run_time=1.2)  # ⏱️ t = 0:28.30
        field_lines_group.add_updater(field_rotation_updater)
        self.add(field_lines_group)

        def get_field_line_target(overrides=None):
            updated = field_line_params.copy()
            if overrides:
                updated.update(overrides)
            target_group = create_field_lines(**updated)
            return updated, target_group

        def animate_field_lines_update(overrides=None, run_time=1.0, fade=False, extra_animations=()):
            nonlocal field_lines_group, field_line_params
            updated_params, target_group = get_field_line_target(overrides)
            needs_fade = fade or len(field_lines_group.submobjects) != len(target_group.submobjects)

            field_lines_group.clear_updaters()
            if needs_fade:
                self.play(FadeMeshThenUnDraw3D(field_lines_group), *extra_animations, run_time=run_time * 0.5)  # ⏱️ t = 0:29.50
                self.remove(field_lines_group)
                field_lines_group = target_group
                field_line_params = updated_params
                self.add(field_lines_group)
                self.play(DrawMeshThenFill3D(field_lines_group), run_time=run_time * 0.5)  # ⏱️ t = 0:30.50
            else:
                self.play(
                    *extra_animations,
                    field_lines_group.animate.become(target_group),
                    run_time=run_time
                )  # ⏱️ t = 0:31.50
                field_line_params = updated_params
            field_lines_group.add_updater(field_rotation_updater)

        integral_parts = list(capacitance_all_field.get_parts_by_tex("\\oint"))
        integral_parts.sort(key=lambda m: m.get_center()[1], reverse=True)
        numerator_integral = VGroup(*integral_parts[:1])
        denominator_integral = VGroup(*integral_parts[-1:]) if len(integral_parts) > 1 else VGroup()

        def parts_by_tex(tex):
            group = capacitance_all_field.get_parts_by_tex(tex)
            return list(group) if group else []

        numerator_parts = VGroup()
        numerator_parts.add(*numerator_integral)
        numerator_parts.add(*parts_by_tex("\\varepsilon_0"))
        numerator_parts.add(*parts_by_tex("\\vec{E}\\cdot d\\vec{A}"))

        denominator_parts = VGroup()
        denominator_parts.add(*denominator_integral)
        denominator_parts.add(*parts_by_tex("\\vec{E}\\cdot d\\vec{r}"))

        numerator_anchor = numerator_parts.get_center()
        denominator_anchor = denominator_parts.get_center()

        maximise_text = TexText("Maximise", font_size=34).set_color(YELLOW)
        maximise_text.fix_in_frame()
        maximise_text.move_to(np.array([1, 2.45, 0]))

        max_arrow = Arrow(
            start=numerator_anchor + np.array([1.4, 0, 0]),
            end=maximise_text.get_left() + np.array([0, 0, 0]),
            stroke_width=4,
            color=YELLOW
        ).set_color(YELLOW)
        max_arrow.fix_in_frame()

        minimise_text = TexText("Minimise", font_size=34).set_color(YELLOW)
        minimise_text.fix_in_frame()
        minimise_text.move_to(np.array([1, 1.6, 0]))

        min_arrow = Arrow(
            start=denominator_anchor + np.array([1.1, 0, 0]),
            end=minimise_text.get_left() ,
            stroke_width=4,
            color=YELLOW
        ).set_color(YELLOW)
        min_arrow.fix_in_frame()
        title_text = TexText(r"\underline{To maximise capacitance:}", font_size=42).set_color(WHITE)
        title_text.fix_in_frame()
        title_text[10:21].set_color(vibrant_blue)
        title_text.move_to(np.array([2.7, 0.5, 0]))
        self.wait(2.5)  # ⏱️ t = 0:32.50
        self.play(
            FlashAround(numerator_parts, time_width=0.4, stroke_width=5, color=YELLOW),
            GrowArrow(max_arrow),
            FadeInByLetter(maximise_text),
            run_time=1
        )  # ⏱️ t = 0:35.00
        self.wait(0.5)  # ⏱️ t = 0:36.00

        self.play(
            FlashAround(capacitance_all_field[13:20], time_width=0.4, stroke_width=5, color=YELLOW),
            GrowArrow(min_arrow),
            FadeInByLetter(minimise_text),
            run_time=1
        )  # ⏱️ t = 0:36.50
        self.wait(2)  # ⏱️ t = 0:37.50


        self.play(FadeInByLetter(title_text), run_time=1.0)  # ⏱️ t = 0:39.50
        self.wait(0.5)  # ⏱️ t = 0:40.50

        self.play(
            FlashAround(numerator_parts, time_width=0.4, stroke_width=5, color=YELLOW),
            FadeOutByLetter(minimise_text),
            FadeOut(min_arrow),
            run_time=1.0
        )  # ⏱️ t = 0:41.00

        equation_center_y = capacitance_all_field.get_center()[1]
        e_parts = parts_by_tex("\\vec{E}")
        numerator_e_parts = VGroup(*[p for p in e_parts if p.get_center()[1] > equation_center_y])
        denominator_e_parts = VGroup(*[p for p in e_parts if p not in numerator_e_parts])
        numerator_dA_parts = VGroup(*parts_by_tex("d\\vec{A}"))
        numerator_dot_parts = VGroup(*parts_by_tex("\\vec{E}\\cdot d\\vec{A}"))
        denominator_dl_parts = VGroup(*parts_by_tex("d\\vec{r}"))
        denominator_dot_parts = VGroup(*parts_by_tex("\\vec{E}\\cdot d\\vec{r}"))

        dense_num_cols, dense_horizontal_spacing = compute_dense_params(
            base_field_line_params["num_cols"],
            base_field_line_params["horizontal_spacing"],
        )
        dense_num_rows, dense_depth_spacing = compute_dense_params(
            base_field_line_params["num_rows"],
            base_field_line_params["depth_spacing"],
        )

        bullet1 = TexText(r"1. Maximise $|\vec{E}|$", font_size=34).set_color(WHITE)
        bullet1.set_color_by_tex(r"\vec{E}", YELLOW)
        bullet1.fix_in_frame()
        bullet1.move_to(np.array([2.5, 0.0, 0]))

        bullet2 = TexText(r"2. Maximise $A$", font_size=34).set_color(WHITE)
        bullet2.set_color_by_tex("A", GREY)
        bullet2.fix_in_frame()
        bullet2.move_to(np.array([2.5, -0.6, 0]))

        bullet3 = TexText(r"3. Straight field lines", font_size=34).set_color(WHITE)
        bullet3.fix_in_frame()
        bullet3.move_to(np.array([2.5, -1.2, 0]))

        bullet4 = TexText(r"4. Minimise $|\vec{E}|$", font_size=34).set_color(WHITE)
        bullet4.set_color_by_tex(r"\vec{E}", YELLOW)
        bullet4.fix_in_frame()
        bullet4.move_to(np.array([2.5, -1.8, 0]))

        bullet5 = TexText(r"5. Minimise $r$", font_size=34).set_color(WHITE)
        bullet5.set_color_by_tex("r", gold_color)
        bullet5.fix_in_frame()
        bullet5.move_to(np.array([2.5, -2.4, 0]))

        density_overrides = {
            "num_cols": dense_num_cols,
            "num_rows": dense_num_rows,
        }
        if dense_num_cols > 1:
            density_overrides["horizontal_spacing"] = dense_horizontal_spacing
        if dense_num_rows > 1:
            density_overrides["depth_spacing"] = dense_depth_spacing

        self.wait(7)  # ⏱️ t = 0:42.00
        animate_field_lines_update(
            overrides={
                **density_overrides
            },
            run_time=3,
            extra_animations=(
                FlashAround(numerator_e_parts, time_width=0.4, stroke_width=5, color=YELLOW),
                FadeInByLetter(bullet1),
            ),
        )
        self.wait(9)  # ⏱️ t = 0:49.00

        expanded_num_cols = field_line_params["num_cols"] + 2 if field_line_params["num_cols"] > 1 else field_line_params["num_cols"] + 1
        expanded_num_rows = field_line_params["num_rows"] + 2 if field_line_params["num_rows"] > 1 else field_line_params["num_rows"] + 1

        animate_field_lines_update(
            overrides={
                "num_cols": expanded_num_cols,
                "num_rows": expanded_num_rows,
            },
            run_time=3,
            extra_animations=(
                FlashAround(capacitance_all_field[9:12], time_width=0.4, stroke_width=5, color=YELLOW),
                FadeInByLetter(bullet2),
            ),
        )
        self.wait(4)  # ⏱️ t = 0:58.00

        straight_target_params = field_line_params.copy()

        straight_overrides = straight_target_params.copy()
        straight_overrides["straight"] = True
        straight_overrides["curvature"] = 0.0

        animate_field_lines_update(
            overrides={
                **straight_overrides,
            },
            run_time=3,
            fade=True,
            extra_animations=(
                FlashAround(capacitance_all_field[4:12], time_width=0.4, stroke_width=5, color=YELLOW),
                FadeInByLetter(bullet3),
            ),
        )
        self.wait(9)  # ⏱️ t = 1:02.00

        self.play(
            FlashAround(capacitance_all_field[13:20], time_width=0.4, stroke_width=5, color=YELLOW),
            FadeOutByLetter(maximise_text),
            FadeOut(max_arrow),
            FadeInByLetter(minimise_text),
            FadeIn(min_arrow),
            run_time=1.0
        )  # ⏱️ t = 1:11.00
        self.wait(11)  # ⏱️ t = 1:12.00

        thinned_num_cols, thinned_horizontal_spacing = compute_thinned_params(
            straight_target_params["num_cols"],
            straight_target_params["horizontal_spacing"],
        )
        thinned_num_rows, thinned_depth_spacing = compute_thinned_params(
            straight_target_params["num_rows"],
            straight_target_params["depth_spacing"],
        )

        thinned_overrides = {
            "num_cols": thinned_num_cols,
            "num_rows": thinned_num_rows,
            "horizontal_spacing": thinned_horizontal_spacing if thinned_num_cols > 1 else straight_target_params["horizontal_spacing"],
            "depth_spacing": thinned_depth_spacing if thinned_num_rows > 1 else straight_target_params["depth_spacing"],
            "straight": True,
            "curvature": 0.0,
        }

        animate_field_lines_update(
            overrides={
                **thinned_overrides,
            },
            run_time=3,
            extra_animations=(
                FlashAround(denominator_e_parts if len(denominator_e_parts) > 0 else denominator_parts, time_width=0.4, stroke_width=5, color=YELLOW),
                FadeInByLetter(bullet4),
            ),
        )
        self.wait(7)  # ⏱️ t = 1:23.00

        strike_color = vibrant_red
        bullet1_strike = Line(
            bullet1.get_left() + np.array([-0.2, 0.0, 0]),
            bullet1.get_right() + np.array([0.2, 0.0, 0])
        ).set_color(strike_color)
        bullet1_strike.fix_in_frame()

        bullet4_strike = Line(
            bullet4.get_left() + np.array([-0.2, 0.0, 0]),
            bullet4.get_right() + np.array([0.2, 0.0, 0])
        ).set_color(strike_color)
        bullet4_strike.fix_in_frame()

        self.play(ShowCreation(bullet1_strike), ShowCreation(bullet4_strike), run_time=1)  # ⏱️ t = 1:30.00
        self.wait(8)  # ⏱️ t = 1:31.00

        c_recap = Tex(r"C = \dfrac{Q}{V}", font_size=32).set_color(WHITE)
        c_recap[0].set_color(vibrant_blue)
        c_recap[2].set_color(vibrant_red)
        c_recap[4].set_color(TEAL)
        c_recap.fix_in_frame()
        c_recap.next_to(bullet4, DOWN, aligned_edge=LEFT, buff=0.25)
        self.play(FadeInByLetter(c_recap), run_time=0.8)  # ⏱️ t = 1:39.00
        self.wait(3)  # ⏱️ t = 1:39.80

        # if len(q_part) == 0:
        #     q_part = c_recap
        self.play(FlashAround(c_recap[2], time_width=0.4, stroke_width=5, color=YELLOW), run_time=0.6)  # ⏱️ t = 1:42.80
        self.wait(1.5)  # ⏱️ t = 1:43.40

        # if len(v_part) == 0:
        #     v_part = c_recap
        self.play(FlashAround(c_recap[4], time_width=0.4, stroke_width=5, color=YELLOW), run_time=0.6)  # ⏱️ t = 1:44.90
        self.wait(3)  # ⏱️ t = 1:45.50

        self.play(
            FadeOutByLetter(c_recap),
            FadeOutByLetter(bullet1),
            FadeOut(bullet1_strike),
            FadeOutByLetter(bullet4),
            FadeOut(bullet4_strike),
            run_time=1.0
        )  # ⏱️ t = 1:48.50

        point1_target = title_text.get_bottom() + np.array([0, -0.35, 0])
        point2_target = point1_target + np.array([0, -0.6, 0])

        new_bullet1 = TexText(r"1. Maximise $A$", font_size=34).set_color(WHITE)
        new_bullet1.set_color_by_tex("A", GREY)
        new_bullet1.fix_in_frame()
        new_bullet1.move_to(bullet2.get_center())

        new_bullet2 = TexText(r"2. Straight field lines", font_size=34).set_color(WHITE)
        new_bullet2.fix_in_frame()
        new_bullet2.move_to(bullet3.get_center())

        self.play(
            ReplacementTransform(bullet2, new_bullet1),
            ReplacementTransform(bullet3, new_bullet2),
            run_time=1
        )  # ⏱️ t = 1:49.50
        self.play(
            new_bullet1.animate.move_to(point1_target),
            new_bullet2.animate.move_to(point2_target),
            run_time=1
        )  # ⏱️ t = 1:50.50

        bullet2 = new_bullet1
        bullet3 = new_bullet2

        bullet5_target = point2_target + np.array([0, -0.6, 0])

        bullet5 = TexText(r"3. Minimise $r$", font_size=34).set_color(WHITE)
        bullet5.set_color_by_tex("r", gold_color)
        bullet5.fix_in_frame()
        bullet5.move_to(bullet5_target)

        animate_field_lines_update(
            overrides={
                "length": base_field_line_params["length"] * 0.4,
                "straight": True,
                "curvature": 0.0,
            },
            run_time=3,
            extra_animations=(
                FlashAround(denominator_dl_parts if len(denominator_dl_parts) > 0 else denominator_parts, time_width=0.4, stroke_width=5, color=YELLOW),
                FadeInByLetter(bullet5),
            ),
        )
        self.wait(6)  # ⏱️ t = 1:51.50

        self.play(
            FadeOut(min_arrow),
            FadeOutByLetter(minimise_text),
            run_time=1
        )  # ⏱️ t = 1:57.50
        self.wait(13)  # ⏱️ t = 1:58.50

        remaining_points = VGroup(bullet2, bullet3, bullet5)

        brace_tex = Tex(r"\left.\rule{0pt}{3em}\right\}", font_size=120).set_color(WHITE)
        brace_tex.fix_in_frame()
        brace_tex.match_height(remaining_points, stretch=True)
        brace_tex.next_to(remaining_points, RIGHT, buff=0.25)

        system_geometry_text = TexText(r"System \\ geometry", font_size=34).set_color(WHITE)
        system_geometry_text.fix_in_frame()
        system_geometry_text.next_to(brace_tex, RIGHT, buff=0.35)

        self.play(DrawBorderThenFill(brace_tex), FadeInByLetter(system_geometry_text), run_time=1.0)  # ⏱️ t = 2:11.50
        self.wait(6)  # ⏱️ t = 2:12.50

        fade_text_targets = [
            capacitance_all_field,
            title_text,
            bullet2,
            bullet3,
            bullet5,
            brace_tex,
            system_geometry_text,
        ]

        field_lines_group.clear_updaters()
        self.play(
            FadeMeshThenUnDraw3D(field_lines_group),
            *[
                UnDrawBorderThenFadeFill(mob)
                for mob in fade_text_targets
                if mob in self.mobjects
            ],
            run_time=1
        )  # ⏱️ t = 2:18.50
        self.wait(0.5)  # ⏱️ t = 2:19.50




class Capacitor6(InteractiveScene):
    def construct(self):

        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_9_Capacitors/audio/Lecture_9_capacitance_6.mp3')

        vibrant_red = "#E63946"
        vibrant_blue = "#457B9D"
        teal_color = TEAL
        yellow_color = YELLOW
        gray_color = GREY_B
        gold_color = GOLD
        metallic_silver = "#808080"  # Silver color for initial state


        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(
            0,
            0,
            0,
            (0.0, 0.0, 0.0),
            12.0,
        )

        # --- Parallel-plate capacitor on the left ---
        plate_width = 3.5
        plate_height = 3.5
        plate_thickness = 0.18
        plate_separation = 1.2
        left_center = np.array([-4.5, 0.0, 0.0])

        def create_plate_box(width, height, thickness, plate_color):
            box = Group()

            def front_face(u, v):
                return np.array([u, -thickness / 2, v])

            front = ParametricSurface(
                uv_func=front_face,
                u_range=(-width / 2, width / 2),
                v_range=(-height / 2, height / 2),
                resolution=(16, 16),
                color=plate_color,
            )
            front.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)

            def back_face(u, v):
                return np.array([u, thickness / 2, v])

            back = ParametricSurface(
                uv_func=back_face,
                u_range=(-width / 2, width / 2),
                v_range=(-height / 2, height / 2),
                resolution=(16, 16),
                color=plate_color,
            )
            back.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)

            def top_face(u, v):
                return np.array([u, v, height / 2])

            top = ParametricSurface(
                uv_func=top_face,
                u_range=(-width / 2, width / 2),
                v_range=(-thickness / 2, thickness / 2),
                resolution=(16, 8),
                color=plate_color,
            )
            top.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)

            def bottom_face(u, v):
                return np.array([u, v, -height / 2])

            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width / 2, width / 2),
                v_range=(-thickness / 2, thickness / 2),
                resolution=(16, 8),
                color=plate_color,
            )
            bottom.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)

            def left_face(u, v):
                return np.array([-width / 2, u, v])

            left = ParametricSurface(
                uv_func=left_face,
                u_range=(-thickness / 2, thickness / 2),
                v_range=(-height / 2, height / 2),
                resolution=(8, 16),
                color=plate_color,
            )
            left.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)

            def right_face(u, v):
                return np.array([width / 2, u, v])

            right = ParametricSurface(
                uv_func=right_face,
                u_range=(-thickness / 2, thickness / 2),
                v_range=(-height / 2, height / 2),
                resolution=(8, 16),
                color=plate_color,
            )
            right.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)

            box.add(front, back, top, bottom, left, right)
            return box

        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)

        top_plate.move_to(left_center + np.array([0, plate_separation / 2, 0]))
        bottom_plate.move_to(left_center + np.array([0, -plate_separation / 2, 0]))

        wire_radius = 0.08
        wire_length = 1.0

        top_wire = Cylinder(radius=wire_radius, height=wire_length, axis=UP).set_color(metallic_silver)
        top_wire.move_to(top_plate.get_center() + np.array([0, plate_thickness / 2 + wire_length / 2, 0]))

        bottom_wire = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN).set_color(metallic_silver)
        bottom_wire.move_to(bottom_plate.get_center() + np.array([0, -plate_thickness / 2 - wire_length / 2, 0]))

        parallel_group = Group(top_plate, bottom_plate, top_wire, bottom_wire)

        gaussian_margin = 0.4
        gaussian_width = plate_width + 2 * gaussian_margin
        gaussian_height = plate_height + 2 * gaussian_margin
        gaussian_depth = plate_thickness + 2 * gaussian_margin

        def create_highlight_box(width, height, depth, center_pos=ORIGIN):
            box = Group()

            def front_face(u, v):
                return np.array([u, depth / 2, v])

            front = ParametricSurface(
                uv_func=front_face,
                u_range=(-width / 2, width / 2),
                v_range=(-height / 2, height / 2),
                resolution=(12, 12),
                color=WHITE,
            )
            front.set_opacity(0.3)
            front.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)

            def back_face(u, v):
                return np.array([u, -depth / 2, v])

            back = ParametricSurface(
                uv_func=back_face,
                u_range=(-width / 2, width / 2),
                v_range=(-height / 2, height / 2),
                resolution=(12, 12),
                color=WHITE,
            )
            back.set_opacity(0.3)
            back.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)

            def left_face(u, v):
                return np.array([-width / 2, u, v])

            left = ParametricSurface(
                uv_func=left_face,
                u_range=(-depth / 2, depth / 2),
                v_range=(-height / 2, height / 2),
                resolution=(8, 12),
                color=WHITE,
            )
            left.set_opacity(0.3)
            left.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)

            def right_face(u, v):
                return np.array([width / 2, u, v])

            right = ParametricSurface(
                uv_func=right_face,
                u_range=(-depth / 2, depth / 2),
                v_range=(-height / 2, height / 2),
                resolution=(8, 12),
                color=WHITE,
            )
            right.set_opacity(0.3)
            right.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)

            def top_face(u, v):
                return np.array([u, v, height / 2])

            top = ParametricSurface(
                uv_func=top_face,
                u_range=(-width / 2, width / 2),
                v_range=(-depth / 2, depth / 2),
                resolution=(12, 8),
                color=WHITE,
            )
            top.set_opacity(0.3)
            top.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)

            def bottom_face(u, v):
                return np.array([u, v, -height / 2])

            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width / 2, width / 2),
                v_range=(-depth / 2, depth / 2),
                resolution=(12, 8),
                color=WHITE,
            )
            bottom.set_opacity(0.3)
            bottom.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)

            box.add(front, back, left, right, top, bottom)
            box.move_to(center_pos)
            box.back_face = back
            return box

        gaussian_surface_box = create_highlight_box(gaussian_width, gaussian_height, gaussian_depth)
        gaussian_surface_box_mesh = Group()
        for face in gaussian_surface_box.submobjects:
            try:
                mesh_grid = add_surface_grid(
                    face,
                    grid_resolution=(6, 6),
                    grid_color="#C0C0C0",
                    grid_opacity=0.8,
                    grid_stroke_width=0.3,
                    normal_nudge=1e-2,
                )
                gaussian_surface_box_mesh.add(mesh_grid)
            except Exception:
                pass

        self.gaussian_surface_box = gaussian_surface_box
        self.gaussian_surface_box_mesh = gaussian_surface_box_mesh

        self.play(DrawMeshThenFill3D(parallel_group), run_time=1.8)  # ⏱️ t = 0:00.00
        self.wait(0.2)  # ⏱️ t = 0:01.80

        # Field lines between the plates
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
                arrow.set_opacity(0.0)
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_opacity(0.0)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_opacity(0.0)
                plate_field_lines.add(arrow)

        self.add(plate_field_lines)

        def update_parallel_charging(mob, alpha):
            top_color = interpolate_color(metallic_silver, vibrant_red, alpha)
            bottom_color = interpolate_color(metallic_silver, vibrant_blue, alpha)
            for surface in top_plate.submobjects:
                if hasattr(surface, "set_color"):
                    surface.set_color(top_color)
            for surface in bottom_plate.submobjects:
                if hasattr(surface, "set_color"):
                    surface.set_color(bottom_color)
            top_wire.set_color(top_color)
            bottom_wire.set_color(bottom_color)
            for arrow in plate_field_lines:
                arrow.set_opacity(alpha)
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_opacity(alpha)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_opacity(alpha)

        dummy_parallel = Dot().set_opacity(0)
        self.add(dummy_parallel)
        self.play(
            UpdateFromAlphaFunc(dummy_parallel, update_parallel_charging),
            run_time=2.0
        )  # ⏱️ t = 0:02.00
        self.remove(dummy_parallel)
        self.wait(0.5)  # ⏱️ t = 0:04.00

        plate_rotation_speed = 12 * DEGREES

        def rotate_parallel_group(mob, dt):
            mob.rotate(plate_rotation_speed * dt, axis=UP, about_point=left_center)

        def rotate_parallel_lines(mob, dt):
            mob.rotate(plate_rotation_speed * dt, axis=UP, about_point=left_center)

        parallel_group.add_updater(rotate_parallel_group)
        plate_field_lines.add_updater(rotate_parallel_lines)


        # --- Spherical capacitor on the right (separated spheres) ---
        right_center = np.array([4.8, 0.0, 0.0])
        sphere_radius = 1.0
        sphere_separation = 3.0

        pos_center = right_center + np.array([0, sphere_separation / 2, 0])
        neg_center = right_center - np.array([0, sphere_separation / 2, 0])

        pos_sphere = SphereNoArtifacts(radius=sphere_radius, resolution=(72, 40))
        pos_sphere.move_to(pos_center)
        pos_sphere.set_color(metallic_silver)
        pos_sphere.set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
        pos_sphere_surface = pos_sphere.copy()

        neg_sphere = SphereNoArtifacts(radius=sphere_radius, resolution=(72, 40))
        neg_sphere.move_to(neg_center)
        neg_sphere.set_color(metallic_silver)
        neg_sphere.set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
        neg_sphere_surface = neg_sphere.copy()

        lead_radius = 0.08
        pos_lead = Cylinder(radius=lead_radius, height=1.6, axis=UP).set_color(metallic_silver)
        pos_lead.move_to(pos_center + np.array([0, sphere_radius + 0.8, 0]))

        neg_lead = Cylinder(radius=lead_radius, height=1.6, axis=DOWN).set_color(metallic_silver)
        neg_lead.move_to(neg_center - np.array([0, sphere_radius + 0.8, 0]))

        spherical_group = Group(pos_sphere_surface, neg_sphere_surface, pos_lead, neg_lead)
        self.wait(11)  # ⏱️ t = 0:04.50

        parallel_group.update(0)
        plate_field_lines.update(0)

        self.play(DrawMeshThenFill3D(spherical_group), run_time=2)  # ⏱️ t = 0:15.50
        self.wait(0.5)  # ⏱️ t = 0:17.50

        # Helper to build arrow segments from sampled points
        def build_arrow_from_points(points):
            shaft_thickness = 0.08
            arrow_head_full_length = 0.45
            arrow_base_radius = shaft_thickness * 1.1

            segments = Group()
            head_start = points[-1]
            head_start_segment_index = len(points) - 2
            accumulated = 0.0
            for idx in range(len(points) - 1, 0, -1):
                seg_vec = points[idx] - points[idx - 1]
                seg_len = np.linalg.norm(seg_vec)
                if seg_len < 1e-6:
                    continue
                if accumulated + seg_len >= arrow_head_full_length:
                    remaining = arrow_head_full_length - accumulated
                    ratio = remaining / seg_len if seg_len > 1e-6 else 0.0
                    head_start = points[idx] - seg_vec * ratio
                    head_start_segment_index = idx - 1
                    break
                accumulated += seg_len

            shaft_points = [points[0]]
            for idx in range(1, len(points)):
                if idx <= head_start_segment_index:
                    shaft_points.append(points[idx])
                else:
                    shaft_points.append(head_start)
                    break

            for idx in range(len(shaft_points) - 1):
                start = shaft_points[idx]
                end = shaft_points[idx + 1]
                if np.linalg.norm(end - start) < 1e-6:
                    continue
                line_segment = Line3D(
                    start=start,
                    end=end,
                    width=shaft_thickness,
                    color=yellow_color,
                )
                segments.add(line_segment)

            arrow_direction = points[-1] - head_start
            arrow_dir_norm = np.linalg.norm(arrow_direction)
            if arrow_dir_norm < 1e-6:
                arrow_direction = np.array([0, -arrow_head_full_length, 0])
                arrow_dir_norm = np.linalg.norm(arrow_direction)
            arrow_direction_unit = arrow_direction / arrow_dir_norm
            arrow_end = points[-1]
            head_length_actual = arrow_head_full_length if arrow_dir_norm >= arrow_head_full_length else arrow_dir_norm

            arrow_segment = Arrow3D(
                start=head_start,
                end=arrow_end,
                thickness=shaft_thickness,
                height=head_length_actual,
                base_radius=arrow_base_radius,
                color=yellow_color,
            )
            if hasattr(arrow_segment, "shaft"):
                arrow_segment.shaft.set_color(yellow_color)
            if hasattr(arrow_segment, "cone"):
                arrow_segment.cone.set_color(yellow_color)
            segments.add(arrow_segment)
            return segments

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
            while len(points) > 1:
                points = [
                    (1 - t) * points[i] + t * points[i + 1]
                    for i in range(len(points) - 1)
                ]
            return points[0]

        def generate_curved_path(start_dir, phi):
            direction = unit(start_dir)
            start_point = pos_center + direction * sphere_radius

            mirrored_direction = np.array([direction[0], -direction[1], direction[2]])
            mirrored_direction = unit(mirrored_direction)
            end_point = neg_center + mirrored_direction * (sphere_radius - 1e-2)

            mid1 = pos_center + direction * (sphere_radius + travel_length * 0.45)
            mid2 = neg_center + mirrored_direction * (sphere_radius + travel_length * 0.45)

            lateral_start = np.cos(phi) * u_dir + np.sin(phi) * v_dir
            lateral_start = unit(lateral_start)
            lateral_end = np.cos(phi) * u_dir + np.sin(phi) * v_dir
            lateral_end = unit(lateral_end)

            curvature_strength = sphere_radius * (1 - abs(np.dot(direction, axis_dir))) * 1.2
            mid_offset_start = lateral_start * curvature_strength
            mid_offset_end = lateral_end * curvature_strength

            control_points = [
                start_point,
                mid1 + mid_offset_start,
                mid2 + mid_offset_end,
                end_point,
            ]

            samples = np.linspace(0, 1, 120)
            path_points = [bezier_curve(control_points, t) for t in samples]
            return path_points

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
                start_dir = direction.copy()
                path_points = generate_curved_path(start_dir, phi)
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

                mid_index = len(path_points) // 2
                mid_point = path_points[mid_index]
                cone_height = 0.5
                cone_radius = line_thickness * 1.5
                arrow_cone = Cone(
                    base_radius=cone_radius,
                    height=cone_height,
                ).set_color(YELLOW)
                arrow_cone.rotate(PI / 2, axis=RIGHT)
                arrow_cone.move_to(mid_point)
                arrow_cone.set_color(yellow_color)
                arrow_cone.set_opacity(0.0)
                segments.add(arrow_cone)

                for seg in segments:
                    seg.set_opacity(0.0)
                    if hasattr(seg, "shaft"):
                        seg.shaft.set_opacity(0.0)
                    if hasattr(seg, "cone"):
                        seg.cone.set_opacity(0.0)

                spherical_field_lines.add(segments)

        self.add(spherical_field_lines)

        sphere_rotation_speed = 10 * DEGREES

        def rotate_sphere_group(mob, dt):
            mob.rotate(sphere_rotation_speed * dt, axis=UP, about_point=right_center)

        def rotate_sphere_lines(mob, dt):
            mob.rotate(sphere_rotation_speed * dt, axis=UP, about_point=right_center)

        spherical_group.add_updater(rotate_sphere_group)
        spherical_field_lines.add_updater(rotate_sphere_lines)
        spherical_group.update(0)
        spherical_field_lines.update(0)

        def update_spherical_charging(mob, alpha):
            pos_color = interpolate_color(metallic_silver, vibrant_red, alpha)
            neg_color = interpolate_color(metallic_silver, vibrant_blue, alpha)
            pos_sphere_surface.set_color(pos_color)
            if hasattr(pos_sphere_surface, "set_fill"):
                pos_sphere_surface.set_fill(pos_color, opacity=1.0)
            neg_sphere_surface.set_color(neg_color)
            if hasattr(neg_sphere_surface, "set_fill"):
                neg_sphere_surface.set_fill(neg_color, opacity=1.0)
            pos_lead.set_color(pos_color)
            neg_lead.set_color(neg_color)
            for arrow in spherical_field_lines:
                for seg in arrow:
                    seg.set_opacity(alpha)
                    if hasattr(seg, "shaft"):
                        seg.shaft.set_opacity(alpha)
                    if hasattr(seg, "cone"):
                        seg.cone.set_opacity(alpha)

        dummy_spherical = Dot().set_opacity(0)
        self.add(dummy_spherical)
        self.play(
            UpdateFromAlphaFunc(dummy_spherical, update_spherical_charging),
            run_time=2
        )  # ⏱️ t = 0:18.00
        self.remove(dummy_spherical)
        self.wait(1.0)  # ⏱️ t = 0:20.00

        # Pause rotations before highlighting
        parallel_group.clear_updaters()
        plate_field_lines.clear_updaters()
        spherical_group.clear_updaters()
        spherical_field_lines.clear_updaters()

        def set_group_color(group, color):
            for sub in group:
                if hasattr(sub, "set_color"):
                    sub.set_color(color)

        def colorize_anims(group, color):
            anims = []
            for sub in group:
                if hasattr(sub, "animate"):
                    anims.append(sub.animate.set_color(color))
            return anims

        set_group_color(plate_field_lines, yellow_color)
        set_group_color(spherical_field_lines, yellow_color)

        plate_arrows = list(plate_field_lines.submobjects)
        sphere_arrows = list(spherical_field_lines.submobjects)

        for plate_arrow, sphere_arrow in zip_longest(plate_arrows, sphere_arrows):
            highlight_anims = []
            if plate_arrow is not None:
                highlight_anims.extend(colorize_anims(plate_arrow, vibrant_red))
            if sphere_arrow is not None:
                highlight_anims.extend(colorize_anims(sphere_arrow, vibrant_red))
            if highlight_anims:
                self.play(*highlight_anims, run_time=0.18)  # ⏱️ t = 0:21.00

            reset_anims = []
            if plate_arrow is not None:
                reset_anims.extend(colorize_anims(plate_arrow, yellow_color))
            if sphere_arrow is not None:
                reset_anims.extend(colorize_anims(sphere_arrow, yellow_color))
            if reset_anims:
                self.play(*reset_anims, run_time=0.18)  # ⏱️ t = 0:21.18

        self.wait(1)  # ⏱️ t = 0:21.36

        def opacity_anims_for_group(group, target_opacity):
            anims = []
            for sub in group:
                if hasattr(sub, "animate"):
                    anims.append(sub.animate.set_opacity(target_opacity))
            return anims

        sphere_fade_anims = [
            pos_sphere_surface.animate.set_opacity(0.1),
            neg_sphere_surface.animate.set_opacity(0.1),
            pos_lead.animate.set_opacity(0.1),
            neg_lead.animate.set_opacity(0.1),
        ]
        for arrow in spherical_field_lines:
            sphere_fade_anims.extend(opacity_anims_for_group(arrow, 0.5))
        self.play(*sphere_fade_anims, run_time=1)  # ⏱️ t = 0:22.36

        # def style_cap_equation(eq):
        #     eq.set_color(WHITE)
            # eq[0].set_color(vibrant_blue)
            # eq.set_color_by_tex(r"\varepsilon_0", gray_color)
            # eq.set_color_by_tex(r"\oint_S", yellow_color)
            # eq.set_color_by_tex(r"\int", yellow_color)
            # eq.set_color_by_tex(r"\vec{E}", yellow_color)
            # eq.set_color_by_tex(r"d\vec{A}", vibrant_blue)
            # eq.set_color_by_tex(r"d\vec{r}", gold_color)

        main_cap_eq = Tex(
            r"C = \frac{\varepsilon_0 \oint_S \vec{E}\cdot d\vec{A}}{\int \vec{E}\cdot d\vec{r}}",
            font_size=56
        )
        main_cap_eq.fix_in_frame()
        main_cap_eq.move_to(np.array([-3.6, 2.5, 0]))
        main_cap_eq[0].set_color(vibrant_blue)
        main_cap_eq[6:8].set_color(YELLOW)
        main_cap_eq[9:12].set_color(GREY)
        main_cap_eq[14:16].set_color(YELLOW)
        main_cap_eq[17:20].set_color(gold_color)
        # style_cap_equation(main_cap_eq)
        self.wait(2)  # ⏱️ t = 0:23.36
        self.play(FadeInByLetter(main_cap_eq), run_time=1.0)  # ⏱️ t = 0:25.36
        self.wait(3)  # ⏱️ t = 0:26.36
        copy_cap_eq = Tex(
            r"C = \frac{\varepsilon_0 \oint_S \vec{E}\cdot d\vec{A}}{\int \vec{E}\cdot d\vec{r}}",
            font_size=48
        )
        copy_cap_eq[0].set_color(vibrant_blue)
        copy_cap_eq[6:8].set_color(YELLOW)
        copy_cap_eq[9:12].set_color(GREY)
        copy_cap_eq[14:16].set_color(YELLOW)
        copy_cap_eq[17:20].set_color(gold_color)
        copy_cap_eq.fix_in_frame()
        copy_cap_eq.move_to(np.array([-3.6, -2.2, 0]))
        self.play(TransformFromCopy(main_cap_eq, copy_cap_eq), run_time=1.0)  # ⏱️ t = 0:29.36
        self.wait(6.5)  # ⏱️ t = 0:30.36
        numerator_group = VGroup(
            *copy_cap_eq.get_parts_by_tex(r"\varepsilon_0"),
            *copy_cap_eq.get_parts_by_tex(r"\oint_S"),
            *copy_cap_eq.get_parts_by_tex(r"\vec{E}\cdot d\vec{A}")
        )
        self.play(FlashAround(numerator_group, color=YELLOW, stroke_width=5, run_time=1))  # ⏱️ t = 0:36.86
        self.wait(0.5)  # ⏱️ t = 0:37.86
        numerator_es = copy_cap_eq.get_parts_by_tex(r"\vec{E}")
        numerator_e = numerator_es[0] if numerator_es else VGroup()
        highlight_plate_all = []
        for plate_arrow in plate_arrows:
            highlight_plate_all.extend(colorize_anims(plate_arrow, vibrant_red))
        if highlight_plate_all:
            self.play(
                FlashAround(copy_cap_eq[6:8], color=YELLOW, stroke_width=5, run_time=1),
                *highlight_plate_all,
                run_time=1
            )  # ⏱️ t = 0:38.36
        reset_plate_all = []
        for plate_arrow in plate_arrows:
            reset_plate_all.extend(colorize_anims(plate_arrow, yellow_color))
        if reset_plate_all:
            self.play(*reset_plate_all, run_time=1)  # ⏱️ t = 0:39.36

        highlight_surface = self.gaussian_surface_box.copy()
        highlight_mesh = self.gaussian_surface_box_mesh.copy()
        highlight_surface.move_to(top_plate.get_center())
        highlight_mesh.move_to(top_plate.get_center())
        for face in highlight_surface.submobjects:
            if hasattr(face, "set_opacity"):
                face.set_opacity(0.25)
            if hasattr(face, "set_color"):
                face.set_color(GREY_B)
        highlight_group = Group(highlight_surface, highlight_mesh)
        highlight_group.rotate(4*PI/36, axis=UP, about_point=left_center)
        self.wait(1)  # ⏱️ t = 0:40.36
        self.play(DrawMeshThenFill3D(highlight_surface), FadeIn(highlight_mesh), run_time=1)  # ⏱️ t = 0:41.36
        self.wait(0.5)  # ⏱️ t = 0:42.36

        original_top_color = vibrant_red
        da_parts = copy_cap_eq.get_parts_by_tex(r"d\vec{A}")
        self.play(
            FlashAround(copy_cap_eq[9:12], color=YELLOW, stroke_width=5, run_time=1),
            *[
                sub.animate.set_color(WHITE)
                for sub in top_plate.submobjects
                if hasattr(sub, "animate")
            ]
        )  # ⏱️ t = 0:42.86
        self.play(
            *[
                sub.animate.set_color(original_top_color)
                for sub in top_plate.submobjects
                if hasattr(sub, "animate")
            ],
            run_time=1
        )  # ⏱️ t = 0:43.86
        self.wait(5)  # ⏱️ t = 0:44.86
        self.play(FadeMeshThenUnDraw3D(highlight_surface), FadeOut(highlight_mesh), run_time=1)  # ⏱️ t = 0:49.86

        area_equation = Tex(
            r"C = \frac{\varepsilon_0 |\vec{E}|A}{\int \vec{E}\cdot d\vec{r}}",
            font_size=48
        )
        area_equation.fix_in_frame()
        area_equation.move_to(copy_cap_eq.get_center())
        area_equation.set_color(WHITE)
        area_equation[0].set_color(vibrant_blue)
        area_equation[5:7].set_color(YELLOW)
        area_equation[8].set_color(GREY)
        area_equation[11:13].set_color(YELLOW)
        area_equation[14:17].set_color(gold_color)

        self.play(ReplacementTransform(copy_cap_eq, area_equation), run_time=1.0)  # ⏱️ t = 0:50.86
        copy_cap_eq = area_equation

        denominator_group = VGroup(
            *copy_cap_eq.get_parts_by_tex(r"\oint_S"),
            *copy_cap_eq.get_parts_by_tex(r"\vec{E}\cdot d\vec{r}")
        )
        self.wait(6)  # ⏱️ t = 0:51.86



        self.play(FlashAround(area_equation[10:17], color=YELLOW, stroke_width=5, run_time=1))  # ⏱️ t = 0:57.86

        denominator_es = copy_cap_eq.get_parts_by_tex(r"\vec{E}")
        denominator_e = denominator_es[-1] if denominator_es else VGroup()
        highlight_plate_all = []
        for plate_arrow in plate_arrows:
            highlight_plate_all.extend(colorize_anims(plate_arrow, vibrant_red))
        if highlight_plate_all:
            self.play(
                FlashAround(area_equation[11:13], color=YELLOW, stroke_width=5, run_time=1),
                *highlight_plate_all,
                run_time=1
            )  # ⏱️ t = 0:58.86
        reset_plate_all = []
        for plate_arrow in plate_arrows:
            reset_plate_all.extend(colorize_anims(plate_arrow, yellow_color))
        if reset_plate_all:
            self.play(*reset_plate_all, run_time=0.2)  # ⏱️ t = 0:59.86


        measure_line_start = left_center + np.array([0, plate_separation / 2 -0.2, 0])
        measure_line_end = left_center + np.array([0, -plate_separation / 2 +0.2, 0])
        measure_line = Line(
            left_center + np.array([0, plate_separation / 2 -0.2, 0]),
            left_center + np.array([0, -plate_separation / 2 +0.2, 0]),
            color=WHITE
        )
        measure_line.fix_in_frame()

        tick_length = 0.15
        tick_top = Line(
            start=measure_line_start + np.array([-tick_length/2, 0, 0]),
            end=measure_line_start + np.array([tick_length/2, 0, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        tick_top.fix_in_frame()
        
        tick_bottom = Line(
            start=measure_line_end + np.array([-tick_length/2, 0, 0]),
            end=measure_line_end + np.array([tick_length/2, 0, 0]),
            stroke_color=WHITE,
            stroke_width=3
        )
        tick_bottom.fix_in_frame()
        d_label = Tex("d", font_size=36).set_color(gold_color)
        d_label.fix_in_frame()
        d_label.next_to(measure_line, LEFT, buff=0.1)
        self.wait(1)  # ⏱️ t = 1:00.06
        self.play(ShowCreation(measure_line), ShowCreation(tick_bottom), ShowCreation(tick_top), FadeIn(d_label), run_time=0.8)  # ⏱️ t = 1:01.06
        # self.wait(10)##remove later
        final_equation = Tex(
            r"C = \frac{\varepsilon_0 |\vec{E}| A}{|\vec{E}| d}",
            font_size=48
        )
        final_equation.fix_in_frame()
        final_equation.move_to(copy_cap_eq.get_center())
        final_equation.set_color(WHITE)
        final_equation[0].set_color(vibrant_blue)
        final_equation[5:7].set_color(YELLOW)
        final_equation[8].set_color(GREY)
        final_equation[11:13].set_color(YELLOW)
        final_equation[14].set_color(gold_color)
        self.wait(3)  # ⏱️ t = 1:01.86
        self.play(ReplacementTransform(copy_cap_eq, final_equation), run_time=1.0)  # ⏱️ t = 1:04.86

        self.wait(1.0)  # ⏱️ t = 1:05.86
        # self.play(FlashAround(final_equation[10:14]))
        # self.wait(0.5)
        self.play(FlashAround(final_equation[14]),FlashAround(d_label))  # ⏱️ t = 1:06.86
        self.wait(3.14)  # ⏱️ t = 1:07.86
        self.play(FlashAround(final_equation[4:8]),FlashAround(final_equation[11:13]))  # ⏱️ t = 1:11.00
        self.wait(1)  # ⏱️ t = 1:12.00
        # numerator_e_parts = final_equation.get_parts_by_tex(r"|\vec{E}|")
        # red_line = Line(color=vibrant_red, stroke_width=6)
        # if numerator_e_parts:
        #     target = numerator_e_parts[0]
        #     red_line = Line(target.get_left()+0.1*LEFT, target.get_right()+0.1*RIGHT, color=vibrant_red, stroke_width=6)
        #     self.play(ShowCreation(red_line), run_time=1)
        #     self.wait(1)
        red_line1 = Line(np.array([-5,-2.75,0]), np.array([-4.05,-2.75,0]), color=vibrant_red, stroke_width=6)
        red_line2 = Line(np.array([-5.3,-3.85,0]), np.array([-4.35,-3.85,0]), color=vibrant_red, stroke_width=6)
        self.play(ShowCreation(red_line1),ShowCreation(red_line2))  # ⏱️ t = 1:13.00
        self.wait(2)  # ⏱️ t = 1:14.00

        simplified_equation = Tex(
            r"C = \varepsilon_0 \frac{A}{d}",
            font_size=48
        )
        simplified_equation.fix_in_frame()
        simplified_equation.move_to(final_equation.get_center())
        simplified_equation.set_color(WHITE)
        simplified_equation[0].set_color(vibrant_blue)
        simplified_equation[4].set_color(GREY)
        simplified_equation[6].set_color(gold_color)

        self.play(ReplacementTransform(final_equation, simplified_equation), FadeOut(red_line1),FadeOut(red_line2), run_time=1.0)  # ⏱️ t = 1:16.00

        def rotate_parallel_group(m, dt):
            m.rotate(plate_rotation_speed * dt, axis=UP, about_point=left_center)

        def rotate_parallel_lines(m, dt):
            m.rotate(plate_rotation_speed * dt, axis=UP, about_point=left_center)

        # parallel_group.add_updater(rotate_parallel_group)
        # plate_field_lines.add_updater(rotate_parallel_lines)
        self.wait(15.0)  # ⏱️ t = 1:17.00

        compare_equation = Tex(
            r"C = \varepsilon_0 \frac{A}{d} = \frac{Q}{V}",
            font_size=48
        )
        compare_equation.fix_in_frame()
        compare_equation.move_to(final_equation.get_center())
        compare_equation.set_color(WHITE)
        compare_equation[0].set_color(vibrant_blue)
        compare_equation[4].set_color(GREY)
        compare_equation[6].set_color(gold_color)
        compare_equation[8].set_color(vibrant_red)
        compare_equation[10].set_color(TEAL)


        self.play(ReplacementTransform(simplified_equation, compare_equation), run_time=1.0)  # ⏱️ t = 1:32.00

        self.wait(8)  # ⏱️ t = 1:33.00
        self.play(FlashAround(compare_equation[0:7]))  # ⏱️ t = 1:41.00
        parallel_group.clear_updaters()
        plate_field_lines.clear_updaters()
        self.wait(3)  # ⏱️ t = 1:42.00

        left_side_objects = [
            parallel_group,
            plate_field_lines,
            measure_line,
            d_label,
            main_cap_eq,
            compare_equation,
            tick_top,
            tick_bottom
        ]
        left_fade_anims = [
            obj.animate.set_opacity(0.1)
            for obj in left_side_objects
            if hasattr(obj, "animate")
        ]
        right_restore_anims = [
            pos_sphere_surface.animate.set_opacity(1.0),
            neg_sphere_surface.animate.set_opacity(1.0),
            pos_lead.animate.set_opacity(1.0),
            neg_lead.animate.set_opacity(1.0),
        ]
        for arrow in spherical_field_lines:
            right_restore_anims.extend(opacity_anims_for_group(arrow, 1.0))
        self.play(*(left_fade_anims + right_restore_anims), run_time=1)  # ⏱️ t = 1:45.00

        def rotate_sphere_group(m, dt):
            m.rotate(sphere_rotation_speed * dt, axis=UP, about_point=right_center)

        def rotate_sphere_lines(m, dt):
            m.rotate(sphere_rotation_speed * dt, axis=UP, about_point=right_center)

        spherical_group.add_updater(rotate_sphere_group)
        spherical_field_lines.add_updater(rotate_sphere_lines)


        overlay_rect = Rectangle(width=6.5, height=6.5, fill_color='#111111', fill_opacity=0.9, stroke_width=0)
        overlay_rect.fix_in_frame()
        overlay_rect.move_to(np.array([-3.0, 0.0, 0.0]))
        overlay_title = TexText("(taken from the Capacitance Wikipedia page)", font_size=32).set_color(WHITE)
        overlay_title.fix_in_frame()
        overlay_title.next_to(overlay_rect.get_top(), DOWN, buff=0.4)

        self.play(FadeIn(overlay_rect), FadeInByLetter(overlay_title), run_time=1.0)  # ⏱️ t = 1:46.00
        self.wait(14.0)  # ⏱️ t = 1:47.00
        brace2 = Tex(r"\left.\rule{0pt}{3em}\right\}", font_size=70).set_color(WHITE).next_to(overlay_rect,RIGHT,buff=0.90).shift(1.5*UP)
        brace2_label = TexText(r"Equation for \\ two spheres...", font_size=32).next_to(brace2,RIGHT,buff=0.1)
        self.play(FadeInByLetter(brace2_label),DrawBorderThenFill(brace2))  # ⏱️ t = 2:01.00
        self.wait(5)  # ⏱️ t = 2:02.00
        self.play(FadeOut(overlay_rect), FadeOutByLetter(overlay_title), FadeOut(brace2),FadeOutByLetter(brace2_label), run_time=1)  # ⏱️ t = 2:07.00

        spherical_group.clear_updaters()
        spherical_field_lines.clear_updaters()

        sphere_hide_anims = [
            pos_sphere_surface.animate.set_opacity(0.0),
            neg_sphere_surface.animate.set_opacity(0.0),
            pos_lead.animate.set_opacity(0.0),
            neg_lead.animate.set_opacity(0.0),
        ]
        for arrow in sphere_arrows:
            sphere_hide_anims.extend(opacity_anims_for_group(arrow, 0.0))
        self.play(*sphere_hide_anims, run_time=1)  # ⏱️ t = 2:08.00

        left_reset_anims = [
            obj.animate.set_opacity(1.0)
            for obj in left_side_objects
            if hasattr(obj, "animate")
        ]
        if left_reset_anims:
            self.play(*left_reset_anims, run_time=1)  # ⏱️ t = 2:09.00

        # sphere_restore_anims = [
        #     pos_sphere_surface.animate.set_opacity(1.0),
        #     neg_sphere_surface.animate.set_opacity(1.0),
        #     pos_lead.animate.set_opacity(1.0),
        #     neg_lead.animate.set_opacity(1.0),
        # ]
        # for arrow in sphere_arrows:
        #     sphere_restore_anims.extend(opacity_anims_for_group(arrow, 1.0))
        # self.play(*sphere_restore_anims, run_time=0.6)

        spherical_group.add_updater(rotate_sphere_group)
        spherical_field_lines.add_updater(rotate_sphere_lines)
        spherical_group.update(0)
        spherical_field_lines.update(0)
        self.wait(1.0)  # ⏱️ t = 2:10.00

        # --- Dielectric highlight sequence at scene end ---
        spherical_group.clear_updaters()
        spherical_field_lines.clear_updaters()

        parallel_group.clear_updaters()
        plate_field_lines.clear_updaters()

        center_shift = -left_center
        self.play(
            parallel_group.animate.shift(center_shift),
            plate_field_lines.animate.shift(center_shift), UnDrawBorderThenFadeFill(measure_line), FadeOut(tick_top), FadeOut(tick_bottom), FadeOut(d_label),
            run_time=1.0
        )  # ⏱️ t = 2:11.00
        left_center = np.zeros(3)

        self.play(
            self.camera.frame.animate.reorient(
                0,
                0,
                0,
                (0.0, 0.0, 0.0),
                8.0,
            ),
            run_time=1.0
        )  # ⏱️ t = 2:12.00
        self.wait(1)  # ⏱️ t = 2:13.00
        # Align plates so their side faces the camera
        self.play(
            parallel_group.animate.rotate(-29*PI / 288, axis=UP, about_point=ORIGIN),
            plate_field_lines.animate.rotate(-29*PI / 288, axis=UP, about_point=ORIGIN),
            run_time=1
        )  # ⏱️ t = 2:14.00

        dielectric_thickness = plate_span_y
        dielectric_parallelogram = create_plate_box(
            plate_width,
            plate_height,
            dielectric_thickness,
            GREY_E,
        )
        dielectric_parallelogram.move_to(ORIGIN)
        for submob in dielectric_parallelogram.submobjects:
            if hasattr(submob, "set_fill"):
                submob.set_fill(color=interpolate_color(GREY_E, BLACK, 0.25), opacity=0.8)
            if hasattr(submob, "set_opacity"):
                submob.set_opacity(0.8)
            if hasattr(submob, "set_sheen"):
                submob.set_sheen(0.0, direction=UP)
            if hasattr(submob, "set_shading"):
                submob.set_shading(reflectiveness=0.0, gloss=0.0, shadow=0.1)

        self.play(DrawMeshThenFill3D(dielectric_parallelogram), run_time=2)  # ⏱️ t = 2:15.00

        # dielectric_rotation_speed = 10 * DEGREES

        # def rotate_centered_parallel(mob, dt):
        #     mob.rotate(dielectric_rotation_speed * dt, axis=UP, about_point=ORIGIN)

        # parallel_group.add_updater(rotate_centered_parallel)
        # plate_field_lines.add_updater(rotate_centered_parallel)
        # dielectric_parallelogram.add_updater(rotate_centered_parallel)
        # self.wait(1.2)
        # self.wait(10)  # ⏱️ t = 2:17.00
        ##REMOVE ABOVE

        def tint_dielectric(color, opacity):
            anims = []
            for submob in dielectric_parallelogram.submobjects:
                if hasattr(submob, "animate"):
                    anims.append(submob.animate.set_color(color).set_opacity(opacity))
            return anims


        self.wait(3)  # ⏱️ t = 2:27.00
        self.play(*tint_dielectric(WHITE, 0.0), run_time=1)  # ⏱️ t = 2:30.00
        self.wait(4)  # ⏱️ t = 2:31.00


        # eps0_main = VGroup(*main_cap_eq.get_parts_by_tex(r"\varepsilon_0"))
        # eps0_final = VGroup(*final_equation.get_parts_by_tex(r"\varepsilon_0"))


        self.play(
            FlashAround(main_cap_eq[2:4], color=YELLOW, stroke_width=5, run_time=1),
            FlashAround(compare_equation[2:4], color=YELLOW, stroke_width=5, run_time=1)
        )  # ⏱️ t = 2:35.00
        self.wait(2)  # ⏱️ t = 2:36.00


        self.play(*tint_dielectric(GREY_E, 0.8), run_time=1)  # ⏱️ t = 2:38.00
        self.wait(2)  # ⏱️ t = 2:39.00


        main_cap_eq_epsr = Tex(
            r"C = \frac{\varepsilon_r \varepsilon_0 \oint_S \vec{E}\cdot d\vec{A}}{\int \vec{E}\cdot d\vec{r}}",
            font_size=56
        )
        main_cap_eq_epsr.fix_in_frame()
        main_cap_eq_epsr.move_to(main_cap_eq.get_center())
        main_cap_eq_epsr.set_color(WHITE)
        main_cap_eq_epsr[0].set_color(vibrant_blue)
        main_cap_eq_epsr[8:10].set_color(YELLOW)
        main_cap_eq_epsr[11:14].set_color(GREY)
        main_cap_eq_epsr[16:18].set_color(YELLOW)
        main_cap_eq_epsr[19:22].set_color(gold_color)


        final_equation_epsr = Tex(
            r"C = \varepsilon_r \varepsilon_0 \frac{A}{d} = \frac{Q}{V}",
            font_size=48
        )
        final_equation_epsr.fix_in_frame()
        final_equation_epsr.move_to(final_equation.get_center())
        final_equation_epsr.set_color(WHITE)
        final_equation_epsr[0].set_color(vibrant_blue)
        final_equation_epsr[6].set_color(GREY)
        final_equation_epsr[8].set_color(gold_color)
        final_equation_epsr[10].set_color(vibrant_red)
        final_equation_epsr[12].set_color(TEAL)


        self.play(
            ReplacementTransform(main_cap_eq, main_cap_eq_epsr),
            ReplacementTransform(compare_equation, final_equation_epsr),
            run_time=1.0
        )  # ⏱️ t = 2:41.00
        self.play(
            FlashAround(main_cap_eq_epsr[2:4], color=YELLOW, stroke_width=5, run_time=1),
            FlashAround(final_equation_epsr[2:4], color=YELLOW, stroke_width=5, run_time=1)
        )  # ⏱️ t = 2:42.00
        self.wait(1)  # ⏱️ t = 2:43.00

        # epsr_main = VGroup(*main_cap_eq.get_parts_by_tex(r"\varepsilon_r"))
        # epsr_final = VGroup(*final_equation.get_parts_by_tex(r"\varepsilon_r"))
        # self.play(
        #     FlashAround(epsr_main, color=YELLOW, stroke_width=5, run_time=0.6),
        #     FlashAround(epsr_final, color=YELLOW, stroke_width=5, run_time=0.6)
        # )

        parallel_group.clear_updaters()
        plate_field_lines.clear_updaters()
        dielectric_parallelogram.clear_updaters()
        self.wait(8.0)  # ⏱️ t = 2:44.00

        # self.play(
        #     FadeOutByLetter(main_cap_eq, run_time=1.0),
        #     FadeOutByLetter(final_equation, run_time=1.0)
        # )

        self.play(
            self.camera.frame.animate.reorient(
                0,
                0,
                0,
                (0.0, 0.0, 0.0),
                5.5,
            ),
            run_time=1
        )  # ⏱️ t = 2:52.00

        not_to_scale = TexText("(not to scale)", font_size=36)
        not_to_scale.move_to(parallel_group.get_center() + 1.5 * UP + 2 * RIGHT)
        not_to_scale.fix_in_frame()
        self.play(FadeInByLetter(not_to_scale), run_time=1)  # ⏱️ t = 2:53.00

        num_mesh_lines_x = 18
        num_mesh_lines_z = 18

        width_vec = dielectric_parallelogram.get_corner(RIGHT + UP) - dielectric_parallelogram.get_corner(LEFT + UP)
        height_vec = dielectric_parallelogram.get_corner(RIGHT + UP) - dielectric_parallelogram.get_corner(RIGHT + DOWN)
        width_mag = np.linalg.norm(width_vec)
        height_mag = np.linalg.norm(height_vec)
        width_unit = width_vec / width_mag
        height_unit = height_vec / height_mag
        normal_unit = np.cross(width_unit, height_unit)
        normal_unit /= np.linalg.norm(normal_unit)

        x_offsets = np.linspace(-0.5, 0.5, num_mesh_lines_x)
        z_offsets = np.linspace(-0.5, 0.5, num_mesh_lines_z)

        face_offset = normal_unit * (dielectric_thickness / 2 + plate_thickness * 6)
        center_point = dielectric_parallelogram.get_center()
        top_height_value = 0.5 * height_mag
        bottom_height_value = -0.5 * height_mag
        left_width_value = -0.5 * width_mag
        right_width_value = 0.5 * width_mag

        dielectric_mesh_grid = VGroup()
        for sx in x_offsets:
            start = (
                center_point
                + width_unit * (sx * width_mag)
                + height_unit * top_height_value
                + face_offset
            )
            end = (
                center_point
                + width_unit * (sx * width_mag)
                + height_unit * bottom_height_value
                + face_offset
            )
            vertical_line = Line(start, end, color=GREY_C, stroke_width=1.2)
            vertical_line.set_opacity(0.4)
            vertical_line.set_shading(reflectiveness=0.0, gloss=0.0, shadow=0.0)
            dielectric_mesh_grid.add(vertical_line)

        for sz in z_offsets:
            start = (
                center_point
                + width_unit * left_width_value
                + height_unit * (sz * height_mag)
                + face_offset
            )
            end = (
                center_point
                + width_unit * right_width_value
                + height_unit * (sz * height_mag)
                + face_offset
            )
            horizontal_line = Line(start, end, color=GREY_C, stroke_width=1.2)
            horizontal_line.set_opacity(0.4)
            horizontal_line.set_shading(reflectiveness=0.0, gloss=0.0, shadow=0.0)
            dielectric_mesh_grid.add(horizontal_line)


        self.play(LaggedStartMap(ShowCreation, dielectric_mesh_grid, lag_ratio=0.02), run_time=1)  # ⏱️ t = 2:54.00

        red_charges = Group()
        blue_charges = Group()
        red_base_positions = []
        blue_base_positions = []
        red_params = []
        blue_params = []

        glow_x_indices = np.arange(0, num_mesh_lines_x, 1)
        glow_z_indices = np.arange(0, num_mesh_lines_z, 2)

        for ix in glow_x_indices:
            for iz in glow_z_indices:
                sx = x_offsets[ix]
                sz = z_offsets[iz]
                position = (
                    center_point
                    + width_unit * (sx * width_mag)
                    + height_unit * (sz * height_mag)
                    + face_offset
                )
                if ((ix) + (iz // 2)) % 2 == 0:
                    charge = GlowDot(center=position, radius=0.08, color=vibrant_red)
                    red_charges.add(charge)
                    red_base_positions.append(position.copy())
                    red_params.append((sx, sz))
                else:
                    charge = GlowDot(center=position, radius=0.08, color=vibrant_blue)
                    blue_charges.add(charge)
                    blue_base_positions.append(position.copy())
                    blue_params.append((sx, sz))

        self.play(
            LaggedStartMap(FadeIn, red_charges, lag_ratio=0.01),
            LaggedStartMap(FadeIn, blue_charges, lag_ratio=0.01),
            run_time=2
        )  # ⏱️ t = 2:55.00
        self.wait(4)  # ⏱️ t = 2:57.00

        displacement_amount = 0.15

        def clamp_position(target_point):
            relative = target_point - center_point - face_offset
            width_component = np.dot(relative, width_unit)
            height_component = np.dot(relative, height_unit)
            clamped_height = np.clip(height_component, bottom_height_value, top_height_value)
            return center_point + face_offset + width_unit * width_component + height_unit * clamped_height

        def shift_with_clamp(mob, direction):
            target = clamp_position(mob.get_center() + direction)
            return mob.animate.move_to(target)

        self.play(
            LaggedStartMap(
                lambda mob: shift_with_clamp(mob, displacement_amount * UP),
                blue_charges,
                lag_ratio=0.01
            ),
            LaggedStartMap(
                lambda mob: shift_with_clamp(mob, displacement_amount * DOWN),
                red_charges,
                lag_ratio=0.01
            ),
            run_time=1.5
        )  # ⏱️ t = 3:01.00
        self.wait(6.5)  # ⏱️ t = 3:02.50



        # self.play(
        #     FlashAround(main_cap_eq_epsr[2:4], color=YELLOW, stroke_width=5, run_time=1),
        #     FlashAround(final_equation_epsr[2:4], color=YELLOW, stroke_width=5, run_time=1)
        # )
        # self.wait(0.5)
        # self.play(
        #     FlashAround(main_cap_eq_epsr[0], color=YELLOW, stroke_width=5, run_time=1),
        #     FlashAround(final_equation_epsr[0], color=YELLOW, stroke_width=5, run_time=1)
        # )
        # self.wait(2.5)


        red_displaced_positions = [clamp_position(dot.get_center()) for dot in red_charges]
        blue_displaced_positions = [clamp_position(dot.get_center()) for dot in blue_charges]

        red_extreme_positions = []
        blue_extreme_positions = []
        for sx, sz in red_params:
            red_extreme_positions.append(
                center_point
                + width_unit * (sx * width_mag)
                + height_unit * bottom_height_value
                + face_offset
            )
        for sx, sz in blue_params:
            blue_extreme_positions.append(
                center_point
                + width_unit * (sx * width_mag)
                + height_unit * top_height_value
                + face_offset
            )

        def move_group_to_targets(group, targets, lag=0.01):
            anims = [
                mob.animate.move_to(pos)
                for mob, pos in zip(group, targets)
            ]
            return AnimationGroup(*anims, lag_ratio=lag)

        # self.wait(1)

        discharge_plate_anims = []
        for sub in top_plate.submobjects:
            if hasattr(sub, "animate"):
                discharge_plate_anims.append(sub.animate.set_color(metallic_silver))
        for sub in bottom_plate.submobjects:
            if hasattr(sub, "animate"):
                discharge_plate_anims.append(sub.animate.set_color(metallic_silver))
        fieldline_fade_out = []
        for arrow in plate_field_lines:
            fieldline_fade_out.extend(opacity_anims_for_group(arrow, 0.0))

        blue_reset_anim = move_group_to_targets(blue_charges, blue_base_positions)
        red_reset_anim = move_group_to_targets(red_charges, red_base_positions)

        # self.play(
        #     *discharge_plate_anims,
        #     *fieldline_fade_out,
        #     blue_reset_anim,
        #     red_reset_anim,
        #     run_time=2
        # )

        # self.wait(1)

        recharge_plate_anims = []
        for sub in top_plate.submobjects:
            if hasattr(sub, "animate"):
                recharge_plate_anims.append(sub.animate.set_color(vibrant_red))
        for sub in bottom_plate.submobjects:
            if hasattr(sub, "animate"):
                recharge_plate_anims.append(sub.animate.set_color(vibrant_blue))
        fieldline_fade_in = []
        for arrow in plate_field_lines:
            fieldline_fade_in.extend(opacity_anims_for_group(arrow, 1.0))

        blue_displace_anim = move_group_to_targets(blue_charges, blue_displaced_positions)
        red_displace_anim = move_group_to_targets(red_charges, red_displaced_positions)

        # self.play(
        #     *recharge_plate_anims,
        #     *fieldline_fade_in,
        #     blue_displace_anim,
        #     red_displace_anim,
        #     run_time=1.6
        # )

        # self.wait(0.6)

        eps_text_static = Tex(r"\varepsilon_r = 10", font_size=42).set_color(WHITE)
        eps_text_static.fix_in_frame()
        eps_text_static.to_corner(UR, buff=1.1)
        self.play(FadeInByLetter(eps_text_static), run_time=1)  # ⏱️ t = 3:09.00

        eps_text_position = eps_text_static.get_center()
        eps_value_tracker = ValueTracker(10)

        def create_eps_text(value):
            if value >= 999.5:
                tex = Tex(r"\varepsilon_r = \infty", font_size=42)
            else:
                tex = Tex(r"\varepsilon_r = %d" % round(value), font_size=42)
            tex.set_color(WHITE)
            tex.fix_in_frame()
            tex.move_to(eps_text_position)
            return tex

        eps_text_dynamic = always_redraw(lambda: create_eps_text(eps_value_tracker.get_value()))
        self.add(eps_text_dynamic)
        self.remove(eps_text_static)

        self.wait(2)  # ⏱️ t = 3:10.00

        self.play(eps_value_tracker.animate.set_value(60),
            LaggedStartMap(
                lambda mob: shift_with_clamp(mob, displacement_amount *2 * UP),
                blue_charges,
                lag_ratio=0.01
            ),
            LaggedStartMap(
                lambda mob: shift_with_clamp(mob, displacement_amount*2 * DOWN),
                red_charges,
                lag_ratio=0.01
            ),run_time=3)  # ⏱️ t = 3:12.00

        blue_extreme_anim = move_group_to_targets(blue_charges, blue_extreme_positions)
        red_extreme_anim = move_group_to_targets(red_charges, red_extreme_positions)
        self.wait(6)  # ⏱️ t = 3:15.00
        self.play(
            eps_value_tracker.animate.set_value(1200),
            LaggedStartMap(
                lambda mob: shift_with_clamp(mob, displacement_amount *50 * UP),
                blue_charges,
                lag_ratio=0.01
            ),
            LaggedStartMap(
                lambda mob: shift_with_clamp(mob, displacement_amount*50 * DOWN),
                red_charges,
                lag_ratio=0.01
            ),
            run_time=3
        )  # ⏱️ t = 3:21.00

        self.wait(6)  # ⏱️ t = 3:24.00

        blue_restore_anim = move_group_to_targets(blue_charges, blue_displaced_positions)
        red_restore_anim = move_group_to_targets(red_charges, red_displaced_positions)
        self.play(
            eps_value_tracker.animate.set_value(10),
            blue_restore_anim,
            red_restore_anim,
            run_time=3
        )  # ⏱️ t = 3:30.00
        self.wait(2)  # ⏱️ t = 3:33.00
        eps_text_final = create_eps_text(eps_value_tracker.get_value())
        self.add(eps_text_final)
        self.remove(eps_text_dynamic)

        everything_to_fade = [
            dielectric_mesh_grid,
            not_to_scale,
            eps_text_final,
            main_cap_eq_epsr,
            final_equation_epsr
        ]

        ThreeD_to_fade = [
            parallel_group,
            plate_field_lines,
            dielectric_parallelogram
        ]

        charges_fade = [
            red_charges,
            blue_charges
        ]
        self.play(*(FadeMeshThenUnDraw3D(mob) for mob in ThreeD_to_fade), *(UnDrawBorderThenFadeFill(mob) for mob in everything_to_fade), *(FadeOut(mob) for mob in charges_fade), run_time=1)  # ⏱️ t = 3:34.00
        self.wait(0.5)  # ⏱️ t = 3:35.00




class Capacitor7(InteractiveScene):
    def construct(self):
        self.add_sound(sound_file='/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_9_Capacitors/audio/Lecture_9_capacitance_7.mp3')

        vibrant_red = "#E63946"
        vibrant_blue = "#457B9D"
        teal_color = TEAL
        yellow_color = YELLOW
        gray_color = GREY_B
        gold_color = GOLD

        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0.0, 0.0), 12.0)

        cap_eq = Tex(
            r"C = \varepsilon_r \varepsilon_0 \frac{ \oint_S \vec{E} \cdot \vec{dA}}{\int \vec{E}\cdot d\vec{r}}",
            font_size=48,
        )
        cap_eq.set_color(WHITE)
        cap_eq.fix_in_frame()
        cap_eq.move_to(np.array([-4.5, 2.0, 0]))
        cap_eq[0].set_color(vibrant_blue)
        # cap_eq.set_color_by_tex(r"\varepsilon_r", gray_color)
        # cap_eq.set_color_by_tex(r"\varepsilon_0", gray_color)
        cap_eq[8:10].set_color(YELLOW)
        cap_eq[11:14].set_color(GREY)
        cap_eq[16:18].set_color(YELLOW)
        cap_eq[19:22].set_color(gold_color)


        title_text = TexText(r"\underline{To maximise capacitance:}", font_size=42).set_color(WHITE)
        title_text.fix_in_frame()
        title_text[10:21].set_color(vibrant_blue)
        title_text.move_to(np.array([2.7, 0.5, 0]))

        point1_target = title_text.get_bottom() + np.array([0, -0.35, 0])
        point2_target = point1_target + np.array([0, -0.6, 0])
        point3_target = point2_target + np.array([0, -0.6, 0])

        bullet1 = TexText(r"1. Maximise $A$", font_size=34).set_color(WHITE)
        bullet1.set_color_by_tex("A", gray_color)
        bullet1.fix_in_frame()
        bullet1.move_to(point1_target)

        bullet2 = TexText(r"2. Straight field lines", font_size=34).set_color(WHITE)
        bullet2.fix_in_frame()
        bullet2.move_to(point2_target)

        bullet3 = TexText(r"3. Minimise $r$", font_size=34).set_color(WHITE)
        bullet3.set_color_by_tex("r", gold_color)
        bullet3.fix_in_frame()
        bullet3.move_to(point3_target)

        bullet4 = TexText(r"4. Maximise $\varepsilon_r$", font_size=34).set_color(WHITE)
        # bullet4.set_color_by_tex(r"\varepsilon_r", gray_color)
        bullet4.fix_in_frame()
        bullet4.move_to(point3_target + np.array([0, -0.6, 0]))

        self.play(FadeInByLetter(cap_eq), run_time=1.2)  # ⏱️ t = 0:00.00
        self.play(FadeInByLetter(title_text), run_time=1.0)  # ⏱️ t = 0:01.20
        self.play(
            FadeInByLetter(bullet1),
            FadeInByLetter(bullet2),
            FadeInByLetter(bullet3),
            run_time=1.4,
        )  # ⏱️ t = 0:02.20
        self.wait(0.8)  # ⏱️ t = 0:03.60
        self.play(FadeInByLetter(bullet4), run_time=1.0)  # ⏱️ t = 0:04.40
        self.wait(2.0)  # ⏱️ t = 0:05.40

        shift_vector = np.array([-7, -1, 0])
            # cap_eq.animate.move_to(cap_eq.get_center() + np.array([0.0, -0.5, 0])),
        self.play(
            title_text.animate.move_to(title_text.get_center() + shift_vector),
            bullet1.animate.move_to(bullet1.get_center() + shift_vector),
            bullet2.animate.move_to(bullet2.get_center() + shift_vector),
            bullet3.animate.move_to(bullet3.get_center() + shift_vector),
            bullet4.animate.move_to(bullet4.get_center() + shift_vector),
            run_time=1.2,
        )  # ⏱️ t = 0:07.40
        self.wait(0.6)  # ⏱️ t = 0:08.60
        self.play(FlashAround(VGroup(bullet1,bullet2,bullet3)))  # ⏱️ t = 0:09.20
        self.wait(0.5)  # ⏱️ t = 0:10.20
        self.play(FlashAround(bullet4))  # ⏱️ t = 0:10.70
        self.wait(2)  # ⏱️ t = 0:11.70
        def create_plate_box(width, height, thickness, plate_color):
            box = Group()

            def front_face(u, v):
                return np.array([u, -thickness / 2, v])

            front = ParametricSurface(
                uv_func=front_face,
                u_range=(-width / 2, width / 2),
                v_range=(-height / 2, height / 2),
                resolution=(16, 16),
                color=plate_color,
            )
            front.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)

            def back_face(u, v):
                return np.array([u, thickness / 2, v])

            back = ParametricSurface(
                uv_func=back_face,
                u_range=(-width / 2, width / 2),
                v_range=(-height / 2, height / 2),
                resolution=(16, 16),
                color=plate_color,
            )
            back.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)

            def top_face(u, v):
                return np.array([u, v, height / 2])

            top = ParametricSurface(
                uv_func=top_face,
                u_range=(-width / 2, width / 2),
                v_range=(-thickness / 2, thickness / 2),
                resolution=(16, 8),
                color=plate_color,
            )
            top.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)

            def bottom_face(u, v):
                return np.array([u, v, -height / 2])

            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width / 2, width / 2),
                v_range=(-thickness / 2, thickness / 2),
                resolution=(16, 8),
                color=plate_color,
            )
            bottom.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)

            def left_face(u, v):
                return np.array([-width / 2, u, v])

            left = ParametricSurface(
                uv_func=left_face,
                u_range=(-thickness / 2, thickness / 2),
                v_range=(-height / 2, height / 2),
                resolution=(8, 16),
                color=plate_color,
            )
            left.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)

            def right_face(u, v):
                return np.array([width / 2, u, v])

            right = ParametricSurface(
                uv_func=right_face,
                u_range=(-thickness / 2, thickness / 2),
                v_range=(-height / 2, height / 2),
                resolution=(8, 16),
                color=plate_color,
            )
            right.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)

            box.add(front, back, top, bottom, left, right)
            return box

        # Parallel plate capacitor
        plate_width = 3.5
        plate_height = 3.5
        plate_thickness = 0.18
        plate_separation = 1.2
        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, GREY_E)
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, GREY_E)
        top_plate.move_to(np.array([0, plate_separation / 2, 0]))
        bottom_plate.move_to(np.array([0, -plate_separation / 2, 0]))
        wire_radius = 0.08
        wire_length = 1.0
        top_wire = Cylinder(radius=wire_radius, height=wire_length, axis=UP).set_color(GREY_E)
        bottom_wire = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN).set_color(GREY_E)
        top_wire.move_to(top_plate.get_center() + np.array([0, plate_thickness / 2 + wire_length / 2, 0]))
        bottom_wire.move_to(bottom_plate.get_center() + np.array([0, -plate_thickness / 2 - wire_length / 2, 0]))
        parallel_group = Group(top_plate, bottom_plate, top_wire, bottom_wire)

        plate_field_lines = Group()
        num_arrows = 5
        edge_buffer = 0.2
        span_y = plate_separation - plate_thickness
        spacing_x = (plate_width - 2 * edge_buffer) / (num_arrows - 1)
        spacing_z = (plate_height - 2 * edge_buffer) / (num_arrows - 1)
        for i in range(num_arrows):
            for j in range(num_arrows):
                x = -plate_width / 2 + edge_buffer + i * spacing_x
                z = -plate_height / 2 + edge_buffer + j * spacing_z
                start = np.array([x, plate_separation / 2 - plate_thickness / 2, z])
                end = start - np.array([0, span_y, 0])
                arrow = Arrow3D(
                    start=start,
                    end=end,
                    thickness=0.08,
                    height=0.22,
                    base_radius=0.085,
                    color=yellow_color,
                )
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_color(yellow_color)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_color(yellow_color)
                arrow.set_opacity(0.0)
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_opacity(0.0)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_opacity(0.0)
                plate_field_lines.add(arrow)

        # Spherical capacitor
        right_center = np.array([6.5, 0.0, 0.0])
        sphere_radius = 1.0
        sphere_separation = 3.0
        pos_center = right_center + np.array([0, sphere_separation / 2, 0])
        neg_center = right_center - np.array([0, sphere_separation / 2, 0])
        pos_sphere_surface = SphereNoArtifacts(radius=sphere_radius, resolution=(72, 40)).move_to(pos_center)
        neg_sphere_surface = SphereNoArtifacts(radius=sphere_radius, resolution=(72, 40)).move_to(neg_center)
        pos_sphere_surface.set_color(GREY_E)
        neg_sphere_surface.set_color(GREY_E)
        pos_sphere_surface.set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
        neg_sphere_surface.set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
        pos_lead = Cylinder(radius=0.06, height=1.0, axis=UP).move_to(pos_center + np.array([0, sphere_radius + 0.5, 0]))
        neg_lead = Cylinder(radius=0.06, height=1.0, axis=DOWN).move_to(neg_center + np.array([0, -sphere_radius - 0.5, 0]))
        pos_lead.set_color(GREY_E)
        neg_lead.set_color(GREY_E)
        spherical_group = Group(pos_sphere_surface, neg_sphere_surface, pos_lead, neg_lead)

        self.play(
            DrawMeshThenFill3D(parallel_group),
            DrawMeshThenFill3D(spherical_group),
            run_time=2.0,
        )  # ⏱️ t = 0:13.70
        self.wait(1.3)  # ⏱️ t = 0:15.70
        



        self.add(parallel_group, spherical_group, plate_field_lines)

        def charge_parallel(mob, alpha):
            top_color = interpolate_color(GREY_E, vibrant_red, alpha)
            bottom_color = interpolate_color(GREY_E, vibrant_blue, alpha)
            for surface in top_plate.submobjects:
                if hasattr(surface, "set_color"):
                    surface.set_color(top_color)
            for surface in bottom_plate.submobjects:
                if hasattr(surface, "set_color"):
                    surface.set_color(bottom_color)
            top_wire.set_color(top_color)
            bottom_wire.set_color(bottom_color)
            for arrow in plate_field_lines:
                arrow.set_opacity(alpha)
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_opacity(alpha)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_opacity(alpha)

        dummy_parallel = Dot().set_opacity(0)
        self.add(dummy_parallel)
        self.play(UpdateFromAlphaFunc(dummy_parallel, charge_parallel), run_time=1.0)  # ⏱️ t = 0:17.00
        self.remove(dummy_parallel)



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
            pts = points[:]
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
            control_points = [start_point, mid1 + mid_offset, mid2 + mid_offset, end_point]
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
                    segment = Line3D(start=p0, end=p1, width=line_thickness, color=yellow_color)
                    segments.add(segment)
                mid_point = path_points[len(path_points) // 2]
                cone_height = 0.5
                cone_radius = line_thickness * 1.5
                arrow_cone = Cone(base_radius=cone_radius, height=cone_height).set_color(yellow_color)
                arrow_cone.rotate(PI / 2, axis=RIGHT)
                arrow_cone.move_to(mid_point)
                arrow_cone.set_opacity(0.0)
                segments.add(arrow_cone)
                for seg in segments:
                    seg.set_opacity(0.0)
                    if hasattr(seg, "shaft"):
                        seg.shaft.set_opacity(0.0)
                    if hasattr(seg, "cone"):
                        seg.cone.set_opacity(0.0)
                spherical_field_lines.add(segments)

        self.add(spherical_field_lines)

        sphere_rotation_speed = 10 * DEGREES

        def rotate_parallel_group(mob, dt):
            mob.rotate(12 * DEGREES * dt, axis=UP, about_point=ORIGIN)

        def rotate_parallel_lines(mob, dt):
            mob.rotate(12 * DEGREES * dt, axis=UP, about_point=ORIGIN)

        def rotate_sphere_group(mob, dt):
            mob.rotate(sphere_rotation_speed * dt, axis=UP, about_point=right_center)

        def rotate_sphere_lines(mob, dt):
            mob.rotate(sphere_rotation_speed * dt, axis=UP, about_point=right_center)

        parallel_group.add_updater(rotate_parallel_group)
        plate_field_lines.add_updater(rotate_parallel_lines)
        spherical_group.add_updater(rotate_sphere_group)
        spherical_field_lines.add_updater(rotate_sphere_lines)

        def update_spherical(mob, alpha):
            pos_color = interpolate_color(GREY_E, vibrant_red, alpha)
            neg_color = interpolate_color(GREY_E, vibrant_blue, alpha)
            pos_sphere_surface.set_color(pos_color)
            neg_sphere_surface.set_color(neg_color)
            pos_lead.set_color(pos_color)
            neg_lead.set_color(neg_color)
            for arrow in spherical_field_lines:
                for seg in arrow:
                    seg.set_opacity(alpha)
                    if hasattr(seg, "shaft"):
                        seg.shaft.set_opacity(alpha)
                    if hasattr(seg, "cone"):
                        seg.cone.set_opacity(alpha)

        dummy_spherical = Dot().set_opacity(0)
        self.add(dummy_spherical)
        self.play(UpdateFromAlphaFunc(dummy_spherical, update_spherical), run_time=1.0)  # ⏱️ t = 0:18.00
        self.remove(dummy_spherical)
        self.wait(2)  # ⏱️ t = 0:19.00
        fade_to_half = [
            pos_sphere_surface.animate.set_opacity(0.1),
            neg_sphere_surface.animate.set_opacity(0.1),
            pos_lead.animate.set_opacity(0.1),
            neg_lead.animate.set_opacity(0.1),
            spherical_field_lines.animate.set_opacity(0.1)
        ]
        self.play(*fade_to_half, run_time=1)  # ⏱️ t = 0:21.00
        self.wait(6)  # ⏱️ t = 0:22.00
        self.play(
            FlashAround(VGroup(bullet1, bullet2, bullet3), color=YELLOW, stroke_width=5, run_time=1),
        )  # ⏱️ t = 0:28.00
        self.wait(0.8)  # ⏱️ t = 0:29.00
        self.play(FlashAround(bullet4, color=YELLOW, stroke_width=5, run_time=1))  # ⏱️ t = 0:29.80
        self.wait(3.2)  # ⏱️ t = 0:30.80

        heading_text = TexText(r"Capacitance is everywhere...", font_size=52).set_color(WHITE)
        heading_text.fix_in_frame()
        heading_text.move_to(np.array([2.5, -3.25, 0]))
        heading_text[0:11].set_color_by_gradient(BLUE_B,PURPLE_A,PINK)
        self.play(FadeInByLetter(heading_text), run_time=1.2)  # ⏱️ t = 0:34.00
        self.wait(26.0)  # ⏱️ t = 0:35.20

        next_heading = TexText(r"But what about energy?", font_size=52).set_color(WHITE)
        next_heading.fix_in_frame()
        next_heading.move_to(heading_text.get_center())
        next_heading[12:18].set_color_by_gradient(BLUE_B,TEAL)
        self.play(ReplacementTransform(heading_text, next_heading), run_time=1.0)  # ⏱️ t = 1:01.20
        heading_text = next_heading
        self.wait(6.0)  # ⏱️ t = 1:02.20

        final_heading = TexText(r"Next time: Where is energy \\ stored in a capacitor?", font_size=52).set_color(WHITE)
        final_heading.fix_in_frame()
        final_heading.move_to(heading_text.get_center())
        final_heading[16:22].set_color_by_gradient(BLUE_B,TEAL)
        final_heading[31:40].set_color_by_gradient(BLUE_B,PURPLE_A,PINK)
        self.play(ReplacementTransform(heading_text, final_heading), run_time=1.0)  # ⏱️ t = 1:08.20
        heading_text = final_heading
        self.wait(3.5)  # ⏱️ t = 1:09.20

        fade_targets = [
            cap_eq,
            title_text,
            bullet1,
            bullet2,
            bullet3,
            bullet4,
            heading_text,
        ]

        parallel_group.clear_updaters()
        plate_field_lines.clear_updaters()
        spherical_group.clear_updaters()
        spherical_field_lines.clear_updaters()

        self.play(
            FadeMeshThenUnDraw3D(parallel_group),
            FadeMeshThenUnDraw3D(plate_field_lines),
            FadeMeshThenUnDraw3D(spherical_group),
            FadeMeshThenUnDraw3D(spherical_field_lines),
            *[UnDrawBorderThenFadeFill(target) for target in fade_targets],
            run_time=1,
        )  # ⏱️ t = 1:12.70
        self.wait(0.5)  # ⏱️ t = 1:13.70




class Capacitor8(InteractiveScene):
    def construct(self):
        self.add_sound(sound_file='/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_9_Capacitors/audio/Lecture_9_capacitance_8.mp3')

        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0.0, 0.0), 12.0)

        logo = ImageMobject('/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Logo/Logo_white.png')
        # logo.scale(0.5)
        logo.fix_in_frame()
        logo.shift(3*UP+2.5*RIGHT)

        logo_text = TexText(r"DECIPHER PHYSICS", font_size=36).set_color(WHITE)
        logo_text.fix_in_frame()
        logo_text.next_to(logo, DOWN, buff=0.05).shift(1*UP)

        self.wait(1)  # ⏱️ t = 0:00.00
        self.play(FadeIn(logo), FadeInByLetter(logo_text), run_time=1.0)  # ⏱️ t = 0:01.00
        self.wait(0.6)  # ⏱️ t = 0:02.00

        bullet_strings = [
            r"$\cdot$ Over 100 physics questions to work through",
            r"$\cdot$ Completely free",
            r"$\cdot$ GCSE physics (UK) exam-specific questions (for now)",
        ]

        bullets = VGroup()
        for text in bullet_strings:
            bullet = TexText(text, font_size=34).set_color(WHITE)
            bullet.fix_in_frame()
            bullets.add(bullet)

        bullets.arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        bullets.move_to(np.array([2.7, 0, 0]))

        bullet_animations = [FadeInByLetter(bullet) for bullet in bullets]
        for animation in bullet_animations:
            self.play(animation, run_time=1.0)  # ⏱️ t = 0:02.60
            self.wait(0.2)  # ⏱️ t = 0:03.60

        app_store_text = TexText(r"iOS App Store: Decipher Physics GCSE Revision", font_size=32).set_color(GREY_B)
        app_store_text.fix_in_frame()
        app_store_text.next_to(bullets, DOWN, aligned_edge=LEFT, buff=1)

        website_text = TexText(r"Website: www.decipherphysics.com", font_size=32).set_color(GREY_B)
        website_text.fix_in_frame()
        website_text.next_to(app_store_text, DOWN, aligned_edge=LEFT, buff=0.35)

        self.play(FadeInByLetter(app_store_text), run_time=1.0)  # ⏱️ t = 0:03.80
        self.play(FadeInByLetter(website_text), run_time=1.0)  # ⏱️ t = 0:04.80
        self.wait(2.0)  # ⏱️ t = 0:05.80

        outro_group = Group(logo, logo_text, bullets, app_store_text, website_text)
        self.play(*(FadeOut(mob) for mob in outro_group), run_time=1.0)  # ⏱️ t = 0:07.80
        self.wait(0.5)  # ⏱️ t = 0:08.80

class Thumbnail1(InteractiveScene):
    def construct(self):
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0.0, 0.0), 12.0)
        self.camera.frame.set_width(16)

        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        metallic_silver = "#808080"

        plate_width = 5.0
        plate_height = 5.0
        plate_thickness = 0.2
        plate_separation = 1.6
        wire_length = 0.9
        wire_radius = 0.09

        def create_plate_box(width, height, thickness, plate_color):
            box = Group()

            def front_face(u, v):
                return np.array([u, -thickness / 2, v])

            front = ParametricSurface(
                uv_func=front_face,
                u_range=(-width / 2, width / 2),
                v_range=(-height / 2, height / 2),
                resolution=(16, 16),
                color=plate_color,
            )

            def back_face(u, v):
                return np.array([u, thickness / 2, v])

            back = ParametricSurface(
                uv_func=back_face,
                u_range=(-width / 2, width / 2),
                v_range=(-height / 2, height / 2),
                resolution=(16, 16),
                color=plate_color,
            )

            def top_face(u, v):
                return np.array([u, v, height / 2])

            top = ParametricSurface(
                uv_func=top_face,
                u_range=(-width / 2, width / 2),
                v_range=(-thickness / 2, thickness / 2),
                resolution=(16, 8),
                color=plate_color,
            )

            def bottom_face(u, v):
                return np.array([u, v, -height / 2])

            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width / 2, width / 2),
                v_range=(-thickness / 2, thickness / 2),
                resolution=(16, 8),
                color=plate_color,
            )

            def left_face(u, v):
                return np.array([-width / 2, u, v])

            left = ParametricSurface(
                uv_func=left_face,
                u_range=(-thickness / 2, thickness / 2),
                v_range=(-height / 2, height / 2),
                resolution=(8, 16),
                color=plate_color,
            )

            def right_face(u, v):
                return np.array([width / 2, u, v])

            right = ParametricSurface(
                uv_func=right_face,
                u_range=(-thickness / 2, thickness / 2),
                v_range=(-height / 2, height / 2),
                resolution=(8, 16),
                color=plate_color,
            )

            for surface in (front, back, top, bottom, left, right):
                surface.set_shading(reflectiveness=0.7, gloss=0.5, shadow=0.2)
                box.add(surface)
            return box

        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, interpolate_color(metallic_silver, vibrant_red, 0.65))
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, interpolate_color(metallic_silver, vibrant_blue, 0.65))
        top_plate.move_to(np.array([0, plate_separation / 2, 0]))
        bottom_plate.move_to(np.array([0, -plate_separation / 2, 0]))

        top_wire = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire.set_color(interpolate_color(metallic_silver, vibrant_red, 0.65))
        top_wire.move_to(top_plate.get_center() + np.array([0, plate_thickness / 2 + wire_length / 2, 0]))
        bottom_wire = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire.set_color(interpolate_color(metallic_silver, vibrant_blue, 0.65))
        bottom_wire.move_to(bottom_plate.get_center() + np.array([0, -plate_thickness / 2 - wire_length / 2, 0]))

        parallel_group = Group(top_plate, bottom_plate, top_wire, bottom_wire)
        parallel_group.shift(LEFT * 3.5 + 1.5 * DOWN)
        parallel_group.rotate(12 * DEGREES, axis=UP, about_point=parallel_group.get_center())

        sphere_radius = 1.2
        sphere_separation = 3.2
        sphere_wire_length = 0.9

        top_sphere = SphereNoArtifacts(radius=sphere_radius, resolution=(101, 51))
        top_sphere.set_color(interpolate_color(metallic_silver, vibrant_red, 0.65))
        top_sphere.set_shading(reflectiveness=0.6, gloss=0.4, shadow=0.2)
        top_sphere.move_to(np.array([0, sphere_separation / 2, 0]))

        bottom_sphere = SphereNoArtifacts(radius=sphere_radius, resolution=(101, 51))
        bottom_sphere.set_color(interpolate_color(metallic_silver, vibrant_blue, 0.65))
        bottom_sphere.set_shading(reflectiveness=0.6, gloss=0.4, shadow=0.2)
        bottom_sphere.move_to(np.array([0, -sphere_separation / 2, 0]))

        top_sphere_wire = Cylinder(radius=wire_radius, height=sphere_wire_length, axis=UP)
        top_sphere_wire.set_color(interpolate_color(metallic_silver, vibrant_red, 0.65))
        top_sphere_wire.move_to(top_sphere.get_center() + np.array([0, sphere_radius + sphere_wire_length / 2, 0]))
        bottom_sphere_wire = Cylinder(radius=wire_radius, height=sphere_wire_length, axis=DOWN)
        bottom_sphere_wire.set_color(interpolate_color(metallic_silver, vibrant_blue, 0.65))
        bottom_sphere_wire.move_to(bottom_sphere.get_center() + np.array([0, -sphere_radius - sphere_wire_length / 2, 0]))

        sphere_group = Group(top_sphere, bottom_sphere, top_sphere_wire, bottom_sphere_wire)
        sphere_group.shift(RIGHT * 4 + 1.5 * DOWN).scale(0.75)
        sphere_group.rotate(-12 * DEGREES, axis=UP, about_point=sphere_group.get_center())

        left_label = TexText(r"Why we \\ use this:", font_size=140).set_color(WHITE)
        right_label = TexText(r"and not \\ this:", font_size=140).set_color(WHITE)
        left_label.fix_in_frame()
        right_label.fix_in_frame()
        left_label.move_to(np.array([-3.5, 2.5, 0]))
        right_label.move_to(np.array([3.5, 2.5, 0]))

        self.play(
            DrawMeshThenFill3D(parallel_group),
            DrawMeshThenFill3D(sphere_group),
            run_time=1.5,
        )
        self.play(FadeIn(left_label), FadeIn(right_label), run_time=0.8)
        self.wait(4)


class Thumbnail2(InteractiveScene):
    def construct(self):
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0.0, 0.0), 12.0)
        self.camera.frame.set_width(16)

        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        metallic_silver = "#808080"

        plate_width = 5.0
        plate_height = 5.0
        plate_thickness = 0.2
        plate_separation = 1.6
        wire_length = 0.9
        wire_radius = 0.09

        def create_plate_box(width, height, thickness, plate_color):
            box = Group()

            def front_face(u, v):
                return np.array([u, -thickness / 2, v])

            front = ParametricSurface(
                uv_func=front_face,
                u_range=(-width / 2, width / 2),
                v_range=(-height / 2, height / 2),
                resolution=(16, 16),
                color=plate_color,
            )

            def back_face(u, v):
                return np.array([u, thickness / 2, v])

            back = ParametricSurface(
                uv_func=back_face,
                u_range=(-width / 2, width / 2),
                v_range=(-height / 2, height / 2),
                resolution=(16, 16),
                color=plate_color,
            )

            def top_face(u, v):
                return np.array([u, v, height / 2])

            top = ParametricSurface(
                uv_func=top_face,
                u_range=(-width / 2, width / 2),
                v_range=(-thickness / 2, thickness / 2),
                resolution=(16, 8),
                color=plate_color,
            )

            def bottom_face(u, v):
                return np.array([u, v, -height / 2])

            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width / 2, width / 2),
                v_range=(-thickness / 2, thickness / 2),
                resolution=(16, 8),
                color=plate_color,
            )

            def left_face(u, v):
                return np.array([-width / 2, u, v])

            left = ParametricSurface(
                uv_func=left_face,
                u_range=(-thickness / 2, thickness / 2),
                v_range=(-height / 2, height / 2),
                resolution=(8, 16),
                color=plate_color,
            )

            def right_face(u, v):
                return np.array([width / 2, u, v])

            right = ParametricSurface(
                uv_func=right_face,
                u_range=(-thickness / 2, thickness / 2),
                v_range=(-height / 2, height / 2),
                resolution=(8, 16),
                color=plate_color,
            )

            for surface in (front, back, top, bottom, left, right):
                surface.set_shading(reflectiveness=0.7, gloss=0.5, shadow=0.2)
                box.add(surface)
            return box

        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, interpolate_color(metallic_silver, vibrant_red, 0.65))
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, interpolate_color(metallic_silver, vibrant_blue, 0.65))
        top_plate.move_to(np.array([0, plate_separation / 2, 0]))
        bottom_plate.move_to(np.array([0, -plate_separation / 2, 0]))

        top_wire = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire.set_color(interpolate_color(metallic_silver, vibrant_red, 0.65))
        top_wire.move_to(top_plate.get_center() + np.array([0, plate_thickness / 2 + wire_length / 2, 0]))
        bottom_wire = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire.set_color(interpolate_color(metallic_silver, vibrant_blue, 0.65))
        bottom_wire.move_to(bottom_plate.get_center() + np.array([0, -plate_thickness / 2 - wire_length / 2, 0]))

        parallel_group = Group(top_plate, bottom_plate, top_wire, bottom_wire)
        parallel_group.shift(LEFT * 3.5+1.5*DOWN)
        parallel_group.rotate(12 * DEGREES, axis=UP, about_point=parallel_group.get_center())

        sphere_radius = 1.2
        sphere_separation = 3.2
        sphere_wire_length = 0.9

        top_sphere = SphereNoArtifacts(radius=sphere_radius, resolution=(101, 51))
        top_sphere.set_color(interpolate_color(metallic_silver, vibrant_red, 0.65))
        top_sphere.set_shading(reflectiveness=0.6, gloss=0.4, shadow=0.2)
        top_sphere.move_to(np.array([0, sphere_separation / 2, 0]))

        bottom_sphere = SphereNoArtifacts(radius=sphere_radius, resolution=(101, 51))
        bottom_sphere.set_color(interpolate_color(metallic_silver, vibrant_blue, 0.65))
        bottom_sphere.set_shading(reflectiveness=0.6, gloss=0.4, shadow=0.2)
        bottom_sphere.move_to(np.array([0, -sphere_separation / 2, 0]))

        top_sphere_wire = Cylinder(radius=wire_radius, height=sphere_wire_length, axis=UP)
        top_sphere_wire.set_color(interpolate_color(metallic_silver, vibrant_red, 0.65))
        top_sphere_wire.move_to(top_sphere.get_center() + np.array([0, sphere_radius + sphere_wire_length / 2, 0]))
        bottom_sphere_wire = Cylinder(radius=wire_radius, height=sphere_wire_length, axis=DOWN)
        bottom_sphere_wire.set_color(interpolate_color(metallic_silver, vibrant_blue, 0.65))
        bottom_sphere_wire.move_to(bottom_sphere.get_center() + np.array([0, -sphere_radius - sphere_wire_length / 2, 0]))

        sphere_group = Group(top_sphere, bottom_sphere, top_sphere_wire, bottom_sphere_wire)
        sphere_group.shift(RIGHT * 4+1.5*DOWN).scale(0.75)
        sphere_group.rotate(-12 * DEGREES, axis=UP, about_point=sphere_group.get_center())

        left_label = TexText(r"Why we \\ use this:", font_size=140).set_color(WHITE)
        right_label = TexText(r"and not \\ this:", font_size=140).set_color(WHITE)
        left_label.fix_in_frame()
        right_label.fix_in_frame()
        left_label.move_to(np.array([-3.5, 2.5, 0]))
        right_label.move_to(np.array([3.5, 2.5, 0]))

        self.play(
            DrawMeshThenFill3D(parallel_group),
            DrawMeshThenFill3D(sphere_group),
            run_time=1.5,
        )
        self.play(FadeIn(left_label), FadeIn(right_label), run_time=0.8)
        self.wait(4)

        
class Thumbnail3(InteractiveScene):
    def construct(self):
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 1.5, 0), 11.0)
        self.camera.frame.set_width(16)

        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        metallic_silver = "#808080"
        yellow_color = YELLOW

        plate_width = 5.0
        plate_height = 5.0
        plate_thickness = 0.2
        plate_separation = 1.6
        wire_length = 0.9
        wire_radius = 0.09


        def create_plate_box(width, height, thickness, plate_color):
            box = Group()

            def front_face(u, v):
                return np.array([u, -thickness / 2, v])

            front = ParametricSurface(
                uv_func=front_face,
                u_range=(-width / 2, width / 2),
                v_range=(-height / 2, height / 2),
                resolution=(16, 16),
                color=plate_color,
            )

            def back_face(u, v):
                return np.array([u, thickness / 2, v])

            back = ParametricSurface(
                uv_func=back_face,
                u_range=(-width / 2, width / 2),
                v_range=(-height / 2, height / 2),
                resolution=(16, 16),
                color=plate_color,
            )

            def top_face(u, v):
                return np.array([u, v, height / 2])

            top = ParametricSurface(
                uv_func=top_face,
                u_range=(-width / 2, width / 2),
                v_range=(-thickness / 2, thickness / 2),
                resolution=(16, 8),
                color=plate_color,
            )

            def bottom_face(u, v):
                return np.array([u, v, -height / 2])

            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width / 2, width / 2),
                v_range=(-thickness / 2, thickness / 2),
                resolution=(16, 8),
                color=plate_color,
            )

            def left_face(u, v):
                return np.array([-width / 2, u, v])

            left = ParametricSurface(
                uv_func=left_face,
                u_range=(-thickness / 2, thickness / 2),
                v_range=(-height / 2, height / 2),
                resolution=(8, 16),
                color=plate_color,
            )

            def right_face(u, v):
                return np.array([width / 2, u, v])

            right = ParametricSurface(
                uv_func=right_face,
                u_range=(-thickness / 2, thickness / 2),
                v_range=(-height / 2, height / 2),
                resolution=(8, 16),
                color=plate_color,
            )

            for surface in (front, back, top, bottom, left, right):
                surface.set_shading(reflectiveness=0.7, gloss=0.5, shadow=0.2)
                box.add(surface)
            return box
        left_center = np.array([-4, 0.0, 0.0])

        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        top_plate.move_to(left_center + np.array([0, plate_separation / 2, 0]))
        bottom_plate.move_to(left_center + np.array([0, -plate_separation / 2, 0]))

        top_plate_color = interpolate_color(metallic_silver, vibrant_red, 0.65)
        bottom_plate_color = interpolate_color(metallic_silver, vibrant_blue, 0.65)
        for surface in top_plate.submobjects:
            if hasattr(surface, "set_color"):
                surface.set_color(top_plate_color)
            if hasattr(surface, "set_shading"):
                surface.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
        for surface in bottom_plate.submobjects:
            if hasattr(surface, "set_color"):
                surface.set_color(bottom_plate_color)
            if hasattr(surface, "set_shading"):
                surface.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)

        top_wire = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire.set_color(top_plate_color)
        top_wire.move_to(top_plate.get_center() + np.array([0, plate_thickness / 2 + wire_length / 2, 0]))
        bottom_wire = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire.set_color(bottom_plate_color)
        bottom_wire.move_to(bottom_plate.get_center() + np.array([0, -plate_thickness / 2 - wire_length / 2, 0]))

        parallel_group = Group(top_plate, bottom_plate, top_wire, bottom_wire)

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
                arrow.set_opacity(0.0)
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_opacity(1.0)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_opacity(1.0)
                plate_field_lines.add(arrow)

        right_center = np.array([4, 0.0, 0.0])
        sphere_radius = 1.0
        sphere_separation = 3.0
        lead_radius = 0.08
        lead_length = 0.5


        pos_center = right_center + np.array([0, sphere_separation / 2, 0])
        neg_center = right_center - np.array([0, sphere_separation / 2, 0])
        pos_color = interpolate_color(metallic_silver, vibrant_red, 0.65)
        neg_color = interpolate_color(metallic_silver, vibrant_blue, 0.65)

        top_sphere = SphereNoArtifacts(radius=sphere_radius, resolution=(72, 40))
        top_sphere.set_color(pos_color)
        top_sphere.set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
        top_sphere.move_to(pos_center)

        bottom_sphere = SphereNoArtifacts(radius=sphere_radius, resolution=(72, 40))
        bottom_sphere.set_color(neg_color)
        bottom_sphere.set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
        bottom_sphere.move_to(neg_center)

        top_sphere_wire = Cylinder(radius=lead_radius, height=lead_length, axis=UP).set_color(pos_color)
        top_sphere_wire.move_to(pos_center + np.array([0, sphere_radius + lead_length / 2, 0]))
        bottom_sphere_wire = Cylinder(radius=lead_radius, height=lead_length, axis=DOWN).set_color(neg_color)
        bottom_sphere_wire.move_to(neg_center - np.array([0, sphere_radius + lead_length / 2, 0]))

        sphere_group = Group(top_sphere, bottom_sphere, top_sphere_wire, bottom_sphere_wire)
        spherical_field_lines = Group()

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

                spherical_field_lines.add(segments)

        left_label = TexText(r"Why we \\ use this:", font_size=140).set_color(WHITE)
        right_label = TexText(r"and not \\ this:", font_size=140).set_color(WHITE)
        left_label.fix_in_frame()
        right_label.fix_in_frame()
        left_label.move_to(np.array([-3.5, 2.5, 0]))
        right_label.move_to(np.array([3.5, 2.5, 0]))
        CapacitanceText = TexText(r"CAPACITANCE", font_size=250).set_color(WHITE).to_edge(UP)
        CapacitanceText.shift(3*UP)
        CapacitanceText.set_color_by_gradient(BLUE_B,PURPLE,PINK,RED)
        left_label = TexText(r"Why we \\ use this:", font_size=140).set_color(WHITE)
        right_label = TexText(r"and not \\ this:", font_size=140).set_color(WHITE)
        self.play(
            DrawMeshThenFill3D(parallel_group),
            DrawMeshThenFill3D(sphere_group),
            run_time=1.8,
        )
        self.play(
            LaggedStartMap(FadeIn, plate_field_lines, lag_ratio=0.05),
            LaggedStartMap(FadeIn, spherical_field_lines, lag_ratio=0.05),
            run_time=1.2,
        )
        self.camera.frame.reorient(0, 0, 0, (0.0, 1.5, 0), 11.0)
        # selfreorient(0, 0, 0, (-0.63, 1.33, 0.0), 8.93)
        self.camera.frame.reorient(0, 0, 0, (-0.76, 0.18, 0.0), 8.93)
        # self.add(CapacitanceText)
        self.play(FadeIn(left_label), FadeIn(right_label), run_time=0.8)
        self.wait(4)


        
class Thumbnail4(InteractiveScene):
    def construct(self):
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 3, 2), 11.0)
        self.camera.frame.set_width(16)

        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        metallic_silver = "#808080"
        yellow_color = YELLOW

        plate_width = 5.0
        plate_height = 5.0
        plate_thickness = 0.2
        plate_separation = 1.6
        wire_length = 0.9
        wire_radius = 0.09

        def create_plate_box(width, height, thickness, plate_color):
            box = Group()

            def front_face(u, v):
                return np.array([u, -thickness / 2, v])

            front = ParametricSurface(
                uv_func=front_face,
                u_range=(-width / 2, width / 2),
                v_range=(-height / 2, height / 2),
                resolution=(16, 16),
                color=plate_color,
            )

            def back_face(u, v):
                return np.array([u, thickness / 2, v])

            back = ParametricSurface(
                uv_func=back_face,
                u_range=(-width / 2, width / 2),
                v_range=(-height / 2, height / 2),
                resolution=(16, 16),
                color=plate_color,
            )

            def top_face(u, v):
                return np.array([u, v, height / 2])

            top = ParametricSurface(
                uv_func=top_face,
                u_range=(-width / 2, width / 2),
                v_range=(-thickness / 2, thickness / 2),
                resolution=(16, 8),
                color=plate_color,
            )

            def bottom_face(u, v):
                return np.array([u, v, -height / 2])

            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width / 2, width / 2),
                v_range=(-thickness / 2, thickness / 2),
                resolution=(16, 8),
                color=plate_color,
            )

            def left_face(u, v):
                return np.array([-width / 2, u, v])

            left = ParametricSurface(
                uv_func=left_face,
                u_range=(-thickness / 2, thickness / 2),
                v_range=(-height / 2, height / 2),
                resolution=(8, 16),
                color=plate_color,
            )

            def right_face(u, v):
                return np.array([width / 2, u, v])

            right = ParametricSurface(
                uv_func=right_face,
                u_range=(-thickness / 2, thickness / 2),
                v_range=(-height / 2, height / 2),
                resolution=(8, 16),
                color=plate_color,
            )

            for surface in (front, back, top, bottom, left, right):
                surface.set_shading(reflectiveness=0.7, gloss=0.5, shadow=0.2)
                box.add(surface)
            return box

        left_center = np.array([-4.5, 0.0, 0.0])

        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        top_plate.move_to(left_center + np.array([0, plate_separation / 2, 0]))
        bottom_plate.move_to(left_center + np.array([0, -plate_separation / 2, 0]))

        top_plate_color = interpolate_color(metallic_silver, vibrant_red, 0.65)
        bottom_plate_color = interpolate_color(metallic_silver, vibrant_blue, 0.65)
        for surface in top_plate.submobjects:
            if hasattr(surface, "set_color"):
                surface.set_color(top_plate_color)
            if hasattr(surface, "set_shading"):
                surface.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
        for surface in bottom_plate.submobjects:
            if hasattr(surface, "set_color"):
                surface.set_color(bottom_plate_color)
            if hasattr(surface, "set_shading"):
                surface.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)

        top_wire = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire.set_color(top_plate_color)
        top_wire.move_to(top_plate.get_center() + np.array([0, plate_thickness / 2 + wire_length / 2, 0]))
        bottom_wire = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire.set_color(bottom_plate_color)
        bottom_wire.move_to(bottom_plate.get_center() + np.array([0, -plate_thickness / 2 - wire_length / 2, 0]))

        parallel_group = Group(top_plate, bottom_plate, top_wire, bottom_wire)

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
                plate_field_lines.add(arrow)

        right_center = np.array([4.8, 0.0, 0.0])
        sphere_radius = 1.0
        sphere_separation = 3.0
        lead_radius = 0.08
        lead_length = 0.5

        pos_center = right_center + np.array([0, sphere_separation / 2, 0])
        neg_center = right_center - np.array([0, sphere_separation / 2, 0])
        pos_color = interpolate_color(metallic_silver, vibrant_red, 0.65)
        neg_color = interpolate_color(metallic_silver, vibrant_blue, 0.65)

        top_sphere = SphereNoArtifacts(radius=sphere_radius, resolution=(72, 40))
        top_sphere.set_color(pos_color)
        top_sphere.set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
        top_sphere.move_to(pos_center)

        bottom_sphere = SphereNoArtifacts(radius=sphere_radius, resolution=(72, 40))
        bottom_sphere.set_color(neg_color)
        bottom_sphere.set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
        bottom_sphere.move_to(neg_center)

        top_sphere_wire = Cylinder(radius=lead_radius, height=lead_length, axis=UP).set_color(pos_color)
        top_sphere_wire.move_to(pos_center + np.array([0, sphere_radius + lead_length / 2, 0]))
        bottom_sphere_wire = Cylinder(radius=lead_radius, height=lead_length, axis=DOWN).set_color(neg_color)
        bottom_sphere_wire.move_to(neg_center - np.array([0, sphere_radius + lead_length / 2, 0]))

        sphere_group = Group(top_sphere, bottom_sphere, top_sphere_wire, bottom_sphere_wire)
        spherical_field_lines = Group()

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

                spherical_field_lines.add(segments)

        left_label = TexText(r"It's this", font_size=140).set_color(WHITE)
        left_label.fix_in_frame()
        left_label.move_to(np.array([-3.5, 3, 0]))

        main_eq = Tex(
            r"C = \frac{\varepsilon_0 \oint_S \vec{E}\cdot d\vec{A}}{\int \vec{E}\cdot d\vec{r}}",
            font_size=68,
        ).set_color(WHITE)
        main_eq[0].set_color(BLUE_B)
        main_eq[6:8].set_color(YELLOW)
        main_eq[9:12].set_color(GREY)
        main_eq[14:16].set_color(YELLOW)
        main_eq[17:20].set_color(GOLD)
        # main_eq.set_color_by_tex(r"\varepsilon_0", GREY_B)
        # main_eq.set_color_by_tex(r"\oint_S", YELLOW)
        # main_eq.set_color_by_tex(r"\int", YELLOW)
        # main_eq.set_color_by_tex(r"\vec{E}", YELLOW)
        # main_eq.set_color_by_tex(r"d\vec{A}", BLUE_E)
        # main_eq.set_color_by_tex(r"d\vec{r}", GOLD)
        main_eq.fix_in_frame()
        main_eq.next_to(left_label, DOWN, buff=0.4)

        right_label = TexText(r"not this", font_size=140).set_color(WHITE)
        right_label.fix_in_frame()
        right_label.move_to(np.array([3.5, 3, 0]))

        simple_eq = Tex(
            r"C = \frac{Q}{V}",
            font_size=72,
        ).set_color(WHITE)
        simple_eq[2].set_color(vibrant_red)
        simple_eq.set_color_by_tex("C", BLUE_B)
        simple_eq.set_color_by_tex("V", TEAL)
        simple_eq.fix_in_frame()
        simple_eq.next_to(right_label, DOWN, buff=0.4)
        self.add(parallel_group,sphere_group,plate_field_lines,spherical_field_lines,left_label,main_eq,right_label,simple_eq)
        # self.play(
        #     DrawMeshThenFill3D(parallel_group),
        #     DrawMeshThenFill3D(sphere_group),
        #     run_time=1.8,
        # )
        # self.play(
        #     LaggedStartMap(FadeIn, plate_field_lines, lag_ratio=0.05),
        #     LaggedStartMap(FadeIn, spherical_field_lines, lag_ratio=0.05),
        #     run_time=1.2,
        # )
        self.camera.frame.reorient(0, 0, 0, (0.0, 3, 2), 11.0)

        # self.play(
        #     FadeIn(left_label),
        #     FadeIn(main_eq),
        #     FadeIn(right_label),
        #     FadeIn(simple_eq),
        #     run_time=0.8,
        # )
        self.wait(4)


class Thumbnail5(InteractiveScene):
    def construct(self):
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 3, 2), 11.0)
        self.camera.frame.set_width(16)

        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        metallic_silver = "#808080"
        yellow_color = YELLOW

        plate_width = 5.0
        plate_height = 5.0
        plate_thickness = 0.2
        plate_separation = 1.6
        wire_length = 0.9
        wire_radius = 0.09

        def create_plate_box(width, height, thickness, plate_color):
            box = Group()

            def front_face(u, v):
                return np.array([u, -thickness / 2, v])

            front = ParametricSurface(
                uv_func=front_face,
                u_range=(-width / 2, width / 2),
                v_range=(-height / 2, height / 2),
                resolution=(16, 16),
                color=plate_color,
            )

            def back_face(u, v):
                return np.array([u, thickness / 2, v])

            back = ParametricSurface(
                uv_func=back_face,
                u_range=(-width / 2, width / 2),
                v_range=(-height / 2, height / 2),
                resolution=(16, 16),
                color=plate_color,
            )

            def top_face(u, v):
                return np.array([u, v, height / 2])

            top = ParametricSurface(
                uv_func=top_face,
                u_range=(-width / 2, width / 2),
                v_range=(-thickness / 2, thickness / 2),
                resolution=(16, 8),
                color=plate_color,
            )

            def bottom_face(u, v):
                return np.array([u, v, -height / 2])

            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width / 2, width / 2),
                v_range=(-thickness / 2, thickness / 2),
                resolution=(16, 8),
                color=plate_color,
            )

            def left_face(u, v):
                return np.array([-width / 2, u, v])

            left = ParametricSurface(
                uv_func=left_face,
                u_range=(-thickness / 2, thickness / 2),
                v_range=(-height / 2, height / 2),
                resolution=(8, 16),
                color=plate_color,
            )

            def right_face(u, v):
                return np.array([width / 2, u, v])

            right = ParametricSurface(
                uv_func=right_face,
                u_range=(-thickness / 2, thickness / 2),
                v_range=(-height / 2, height / 2),
                resolution=(8, 16),
                color=plate_color,
            )

            for surface in (front, back, top, bottom, left, right):
                surface.set_shading(reflectiveness=0.7, gloss=0.5, shadow=0.2)
                box.add(surface)
            return box

        left_center = np.array([-4.5, 0.0, 0.0])

        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        top_plate.move_to(left_center + np.array([0, plate_separation / 2, 0]))
        bottom_plate.move_to(left_center + np.array([0, -plate_separation / 2, 0]))

        top_plate_color = interpolate_color(metallic_silver, vibrant_red, 0.65)
        bottom_plate_color = interpolate_color(metallic_silver, vibrant_blue, 0.65)
        for surface in top_plate.submobjects:
            if hasattr(surface, "set_color"):
                surface.set_color(top_plate_color)
            if hasattr(surface, "set_shading"):
                surface.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
        for surface in bottom_plate.submobjects:
            if hasattr(surface, "set_color"):
                surface.set_color(bottom_plate_color)
            if hasattr(surface, "set_shading"):
                surface.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)

        top_wire = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire.set_color(top_plate_color)
        top_wire.move_to(top_plate.get_center() + np.array([0, plate_thickness / 2 + wire_length / 2, 0]))
        bottom_wire = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire.set_color(bottom_plate_color)
        bottom_wire.move_to(bottom_plate.get_center() + np.array([0, -plate_thickness / 2 - wire_length / 2, 0]))

        parallel_group = Group(top_plate, bottom_plate, top_wire, bottom_wire)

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
                plate_field_lines.add(arrow)

        right_center = np.array([4.8, 0.0, 0.0])
        sphere_radius = 1.0
        sphere_separation = 3.0
        lead_radius = 0.08
        lead_length = 0.5

        pos_center = right_center + np.array([0, sphere_separation / 2, 0])
        neg_center = right_center - np.array([0, sphere_separation / 2, 0])
        pos_color = interpolate_color(metallic_silver, vibrant_red, 0.65)
        neg_color = interpolate_color(metallic_silver, vibrant_blue, 0.65)

        top_sphere = SphereNoArtifacts(radius=sphere_radius, resolution=(72, 40))
        top_sphere.set_color(pos_color)
        top_sphere.set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
        top_sphere.move_to(pos_center)

        bottom_sphere = SphereNoArtifacts(radius=sphere_radius, resolution=(72, 40))
        bottom_sphere.set_color(neg_color)
        bottom_sphere.set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
        bottom_sphere.move_to(neg_center)

        top_sphere_wire = Cylinder(radius=lead_radius, height=lead_length, axis=UP).set_color(pos_color)
        top_sphere_wire.move_to(pos_center + np.array([0, sphere_radius + lead_length / 2, 0]))
        bottom_sphere_wire = Cylinder(radius=lead_radius, height=lead_length, axis=DOWN).set_color(neg_color)
        bottom_sphere_wire.move_to(neg_center - np.array([0, sphere_radius + lead_length / 2, 0]))

        sphere_group = Group(top_sphere, bottom_sphere, top_sphere_wire, bottom_sphere_wire)
        spherical_field_lines = Group()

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

                spherical_field_lines.add(segments)

        left_label = TexText(r"Why it's this", font_size=180).set_color(WHITE)
        left_label.fix_in_frame()
        left_label.move_to(np.array([-3.5, 1.5, 0]))

        main_eq = Tex(
            r"C = \frac{\varepsilon_0 \oint_S \vec{E}\cdot d\vec{A}}{\int \vec{E}\cdot d\vec{r}}",
            font_size=80,
        ).set_color(WHITE)
        main_eq[0].set_color(BLUE_B)
        main_eq[6:8].set_color(YELLOW)
        main_eq[9:12].set_color(GREY)
        main_eq[14:16].set_color(YELLOW)
        main_eq[17:20].set_color(GOLD)
        # main_eq.set_color_by_tex(r"\varepsilon_0", GREY_B)
        # main_eq.set_color_by_tex(r"\oint_S", YELLOW)
        # main_eq.set_color_by_tex(r"\int", YELLOW)
        # main_eq.set_color_by_tex(r"\vec{E}", YELLOW)
        # main_eq.set_color_by_tex(r"d\vec{A}", BLUE_E)
        # main_eq.set_color_by_tex(r"d\vec{r}", GOLD)
        main_eq.fix_in_frame()
        main_eq.next_to(left_label, DOWN, buff=0.4)

        right_label = TexText(r"and not this", font_size=180).set_color(WHITE)
        right_label.fix_in_frame()
        right_label.move_to(np.array([3.5, 1.5, 0]))

        simple_eq = Tex(
            r"C = \frac{Q}{V}",
            font_size=80,
        ).set_color(WHITE)
        simple_eq[2].set_color(vibrant_red)
        simple_eq.set_color_by_tex("C", BLUE_B)
        simple_eq.set_color_by_tex("V", TEAL)
        simple_eq.fix_in_frame()
        simple_eq.next_to(right_label, DOWN, buff=0.4)
        # self.add(parallel_group,sphere_group,plate_field_lines,spherical_field_lines)
        self.add(left_label,main_eq,right_label,simple_eq)
        # self.play(
        #     DrawMeshThenFill3D(parallel_group),
        #     DrawMeshThenFill3D(sphere_group),
        #     run_time=1.8,
        # )
        # self.play(
        #     LaggedStartMap(FadeIn, plate_field_lines, lag_ratio=0.05),
        #     LaggedStartMap(FadeIn, spherical_field_lines, lag_ratio=0.05),
        #     run_time=1.2,
        # )
        self.camera.frame.reorient(0, 0, 0, (0.0, 3, 2), 11.0)

        # self.play(
        #     FadeIn(left_label),
        #     FadeIn(main_eq),
        #     FadeIn(right_label),
        #     FadeIn(simple_eq),
        #     run_time=0.8,
        # )
        self.wait(4)



class Thumbnail5(InteractiveScene):
    def construct(self):
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 3, 2), 11.0)
        self.camera.frame.set_width(16)

        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        metallic_silver = "#808080"
        yellow_color = YELLOW

        plate_width = 5.0
        plate_height = 5.0
        plate_thickness = 0.2
        plate_separation = 1.6
        wire_length = 0.9
        wire_radius = 0.09

        def create_plate_box(width, height, thickness, plate_color):
            box = Group()

            def front_face(u, v):
                return np.array([u, -thickness / 2, v])

            front = ParametricSurface(
                uv_func=front_face,
                u_range=(-width / 2, width / 2),
                v_range=(-height / 2, height / 2),
                resolution=(16, 16),
                color=plate_color,
            )

            def back_face(u, v):
                return np.array([u, thickness / 2, v])

            back = ParametricSurface(
                uv_func=back_face,
                u_range=(-width / 2, width / 2),
                v_range=(-height / 2, height / 2),
                resolution=(16, 16),
                color=plate_color,
            )

            def top_face(u, v):
                return np.array([u, v, height / 2])

            top = ParametricSurface(
                uv_func=top_face,
                u_range=(-width / 2, width / 2),
                v_range=(-thickness / 2, thickness / 2),
                resolution=(16, 8),
                color=plate_color,
            )

            def bottom_face(u, v):
                return np.array([u, v, -height / 2])

            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width / 2, width / 2),
                v_range=(-thickness / 2, thickness / 2),
                resolution=(16, 8),
                color=plate_color,
            )

            def left_face(u, v):
                return np.array([-width / 2, u, v])

            left = ParametricSurface(
                uv_func=left_face,
                u_range=(-thickness / 2, thickness / 2),
                v_range=(-height / 2, height / 2),
                resolution=(8, 16),
                color=plate_color,
            )

            def right_face(u, v):
                return np.array([width / 2, u, v])

            right = ParametricSurface(
                uv_func=right_face,
                u_range=(-thickness / 2, thickness / 2),
                v_range=(-height / 2, height / 2),
                resolution=(8, 16),
                color=plate_color,
            )

            for surface in (front, back, top, bottom, left, right):
                surface.set_shading(reflectiveness=0.7, gloss=0.5, shadow=0.2)
                box.add(surface)
            return box

        left_center = np.array([-4.5, 0.0, 0.0])

        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        top_plate.move_to(left_center + np.array([0, plate_separation / 2, 0]))
        bottom_plate.move_to(left_center + np.array([0, -plate_separation / 2, 0]))

        top_plate_color = interpolate_color(metallic_silver, vibrant_red, 0.65)
        bottom_plate_color = interpolate_color(metallic_silver, vibrant_blue, 0.65)
        for surface in top_plate.submobjects:
            if hasattr(surface, "set_color"):
                surface.set_color(top_plate_color)
            if hasattr(surface, "set_shading"):
                surface.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
        for surface in bottom_plate.submobjects:
            if hasattr(surface, "set_color"):
                surface.set_color(bottom_plate_color)
            if hasattr(surface, "set_shading"):
                surface.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)

        top_wire = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire.set_color(top_plate_color)
        top_wire.move_to(top_plate.get_center() + np.array([0, plate_thickness / 2 + wire_length / 2, 0]))
        bottom_wire = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire.set_color(bottom_plate_color)
        bottom_wire.move_to(bottom_plate.get_center() + np.array([0, -plate_thickness / 2 - wire_length / 2, 0]))

        parallel_group = Group(top_plate, bottom_plate, top_wire, bottom_wire)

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
                plate_field_lines.add(arrow)

        right_center = np.array([4.8, 0.0, 0.0])
        sphere_radius = 1.0
        sphere_separation = 3.0
        lead_radius = 0.08
        lead_length = 0.5

        pos_center = right_center + np.array([0, sphere_separation / 2, 0])
        neg_center = right_center - np.array([0, sphere_separation / 2, 0])
        pos_color = interpolate_color(metallic_silver, vibrant_red, 0.65)
        neg_color = interpolate_color(metallic_silver, vibrant_blue, 0.65)

        top_sphere = SphereNoArtifacts(radius=sphere_radius, resolution=(72, 40))
        top_sphere.set_color(pos_color)
        top_sphere.set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
        top_sphere.move_to(pos_center)

        bottom_sphere = SphereNoArtifacts(radius=sphere_radius, resolution=(72, 40))
        bottom_sphere.set_color(neg_color)
        bottom_sphere.set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
        bottom_sphere.move_to(neg_center)

        top_sphere_wire = Cylinder(radius=lead_radius, height=lead_length, axis=UP).set_color(pos_color)
        top_sphere_wire.move_to(pos_center + np.array([0, sphere_radius + lead_length / 2, 0]))
        bottom_sphere_wire = Cylinder(radius=lead_radius, height=lead_length, axis=DOWN).set_color(neg_color)
        bottom_sphere_wire.move_to(neg_center - np.array([0, sphere_radius + lead_length / 2, 0]))

        sphere_group = Group(top_sphere, bottom_sphere, top_sphere_wire, bottom_sphere_wire)
        spherical_field_lines = Group()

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

                spherical_field_lines.add(segments)

        left_label = TexText(r"Why it's this", font_size=180).set_color(WHITE)
        left_label.fix_in_frame()
        left_label.move_to(np.array([0, 2, 0]))

        main_eq = Tex(
            r"C = \frac{\varepsilon_0 \oint_S \vec{E}\cdot d\vec{A}}{\int \vec{E}\cdot d\vec{r}}",
            font_size=160,
        ).set_color(WHITE)
        main_eq[0].set_color(BLUE_B)
        main_eq[6:8].set_color(YELLOW)
        main_eq[9:12].set_color(GREY)
        main_eq[14:16].set_color(YELLOW)
        main_eq[17:20].set_color(GOLD)
        # main_eq.set_color_by_tex(r"\varepsilon_0", GREY_B)
        # main_eq.set_color_by_tex(r"\oint_S", YELLOW)
        # main_eq.set_color_by_tex(r"\int", YELLOW)
        # main_eq.set_color_by_tex(r"\vec{E}", YELLOW)
        # main_eq.set_color_by_tex(r"d\vec{A}", BLUE_E)
        # main_eq.set_color_by_tex(r"d\vec{r}", GOLD)
        main_eq.fix_in_frame()
        main_eq.move_to(np.array([0, 0, 0]))

        right_label = TexText(r"and not this", font_size=180).set_color(WHITE)
        right_label.fix_in_frame()
        right_label.move_to(np.array([3.5, 1.5, 0]))

        simple_eq = Tex(
            r"C = \frac{Q}{V}",
            font_size=80,
        ).set_color(WHITE)
        simple_eq[2].set_color(vibrant_red)
        simple_eq.set_color_by_tex("C", BLUE_B)
        simple_eq.set_color_by_tex("V", TEAL)
        simple_eq.fix_in_frame()
        simple_eq.next_to(right_label, DOWN, buff=0.4)
        # self.add(parallel_group,sphere_group,plate_field_lines,spherical_field_lines)
        # self.add(left_label,main_eq,right_label,simple_eq)
        self.add(main_eq)
        # self.play(
        #     DrawMeshThenFill3D(parallel_group),
        #     DrawMeshThenFill3D(sphere_group),
        #     run_time=1.8,
        # )
        # self.play(
        #     LaggedStartMap(FadeIn, plate_field_lines, lag_ratio=0.05),
        #     LaggedStartMap(FadeIn, spherical_field_lines, lag_ratio=0.05),
        #     run_time=1.2,
        # )
        self.camera.frame.reorient(0, 0, 0, (0.0, 3, 2), 11.0)

        # self.play(
        #     FadeIn(left_label),
        #     FadeIn(main_eq),
        #     FadeIn(right_label),
        #     FadeIn(simple_eq),
        #     run_time=0.8,
        # )
        self.wait(4)


class Thumbnail6(InteractiveScene):
    def construct(self):
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 1.5, 0), 11.0)
        self.camera.frame.set_width(16)

        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        metallic_silver = "#808080"
        yellow_color = YELLOW

        plate_width = 5.0
        plate_height = 5.0
        plate_thickness = 0.2
        plate_separation = 1.6
        wire_length = 1.5
        wire_radius = 0.15


        def create_plate_box(width, height, thickness, plate_color):
            box = Group()

            def front_face(u, v):
                return np.array([u, -thickness / 2, v])

            front = ParametricSurface(
                uv_func=front_face,
                u_range=(-width / 2, width / 2),
                v_range=(-height / 2, height / 2),
                resolution=(16, 16),
                color=plate_color,
            )

            def back_face(u, v):
                return np.array([u, thickness / 2, v])

            back = ParametricSurface(
                uv_func=back_face,
                u_range=(-width / 2, width / 2),
                v_range=(-height / 2, height / 2),
                resolution=(16, 16),
                color=plate_color,
            )

            def top_face(u, v):
                return np.array([u, v, height / 2])

            top = ParametricSurface(
                uv_func=top_face,
                u_range=(-width / 2, width / 2),
                v_range=(-thickness / 2, thickness / 2),
                resolution=(16, 8),
                color=plate_color,
            )

            def bottom_face(u, v):
                return np.array([u, v, -height / 2])

            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width / 2, width / 2),
                v_range=(-thickness / 2, thickness / 2),
                resolution=(16, 8),
                color=plate_color,
            )

            def left_face(u, v):
                return np.array([-width / 2, u, v])

            left = ParametricSurface(
                uv_func=left_face,
                u_range=(-thickness / 2, thickness / 2),
                v_range=(-height / 2, height / 2),
                resolution=(8, 16),
                color=plate_color,
            )

            def right_face(u, v):
                return np.array([width / 2, u, v])

            right = ParametricSurface(
                uv_func=right_face,
                u_range=(-thickness / 2, thickness / 2),
                v_range=(-height / 2, height / 2),
                resolution=(8, 16),
                color=plate_color,
            )

            for surface in (front, back, top, bottom, left, right):
                surface.set_shading(reflectiveness=0.7, gloss=0.5, shadow=0.2)
                box.add(surface)
            return box
        left_center = np.array([-4, -0.5, 0.0])

        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        top_plate.move_to(left_center + np.array([0, plate_separation / 2, 0]))
        bottom_plate.move_to(left_center + np.array([0, -plate_separation / 2, 0]))

        top_plate_color = vibrant_red
        bottom_plate_color = vibrant_blue
        for surface in top_plate.submobjects:
            if hasattr(surface, "set_color"):
                surface.set_color(top_plate_color)
            if hasattr(surface, "set_shading"):
                surface.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
        for surface in bottom_plate.submobjects:
            if hasattr(surface, "set_color"):
                surface.set_color(bottom_plate_color)
            if hasattr(surface, "set_shading"):
                surface.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)

        top_wire = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire.set_color(top_plate_color)
        top_wire.move_to(top_plate.get_center() + np.array([0, plate_thickness / 2 + wire_length / 2, 0]))
        bottom_wire = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire.set_color(bottom_plate_color)
        bottom_wire.move_to(bottom_plate.get_center() + np.array([0, -plate_thickness / 2 - wire_length / 2, 0]))

        parallel_group = Group(top_plate, bottom_plate, top_wire, bottom_wire)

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
                    thickness=0.15,
                    height=0.22,
                    base_radius=0.15,
                    color=yellow_color,
                ).set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_color(yellow_color)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_color(yellow_color)
                arrow.set_opacity(0.0)
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_opacity(1.0)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_opacity(1.0)
                plate_field_lines.add(arrow)

        right_center = np.array([4, 0.0, 0.0])
        sphere_radius = 1.0
        sphere_separation = 3.0
        lead_radius = 0.15
        lead_length = 0.5


        pos_center = right_center + np.array([0, sphere_separation / 2, 0])
        neg_center = right_center - np.array([0, sphere_separation / 2, 0])
        pos_color = vibrant_red
        neg_color = vibrant_blue

        top_sphere = SphereNoArtifacts(radius=sphere_radius, resolution=(72, 40))
        top_sphere.set_color(pos_color)
        top_sphere.set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
        top_sphere.move_to(pos_center)

        bottom_sphere = SphereNoArtifacts(radius=sphere_radius, resolution=(72, 40))
        bottom_sphere.set_color(neg_color)
        bottom_sphere.set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
        bottom_sphere.move_to(neg_center)

        top_sphere_wire = Cylinder(radius=lead_radius, height=lead_length, axis=UP).set_color(pos_color)
        top_sphere_wire.move_to(pos_center + np.array([0, sphere_radius + lead_length / 2, 0]))
        bottom_sphere_wire = Cylinder(radius=lead_radius, height=lead_length, axis=DOWN).set_color(neg_color)
        bottom_sphere_wire.move_to(neg_center - np.array([0, sphere_radius + lead_length / 2, 0]))

        sphere_group = Group(top_sphere, bottom_sphere, top_sphere_wire, bottom_sphere_wire)
        spherical_field_lines = Group()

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
                    ).set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
                    segments.add(segment)

                mid_point = path_points[len(path_points) // 2]
                cone_height = 0.5
                cone_radius = line_thickness * 1.5
                arrow_cone = Cone(base_radius=cone_radius, height=cone_height).set_color(yellow_color)
                arrow_cone.rotate(PI / 2, axis=RIGHT)
                arrow_cone.move_to(mid_point).set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
                segments.add(arrow_cone)

                spherical_field_lines.add(segments)

        left_label = TexText(r"Why we", font_size=200).set_color(WHITE)
        left_label2 = TexText(r"use this", font_size=200).set_color(WHITE)
        right_label = TexText(r"not this", font_size=180).set_color(WHITE)
        left_label.fix_in_frame()
        right_label.fix_in_frame()
        left_label.move_to(np.array([-3.5, 3, 0]))
        right_label.move_to(np.array([4, 2.5, 0]))
        left_label2.move_to(np.array([-4.5, 3.3, 0]))
        CapacitanceText = TexText(r"CAPACITANCE", font_size=250).set_color(WHITE).to_edge(UP)
        CapacitanceText.shift(3*UP)
        CapacitanceText.set_color_by_gradient(BLUE_B,PURPLE,PINK,RED)
        arrow_text = TexText(r"$\Rightarrow$", font_size=180)
        arrow_text.move_to(np.array([-2.75,1.5,0])).rotate(-PI/2)
        # left_label = TexText(r"Why we \\ use this:", font_size=140).set_color(WHITE)
        # right_label = TexText(r"and not \\ this:", font_size=140).set_color(WHITE)
        self.play(
            DrawMeshThenFill3D(parallel_group),
            DrawMeshThenFill3D(sphere_group),
            run_time=1.8,
        )
        self.play(
            LaggedStartMap(FadeIn, plate_field_lines, lag_ratio=0.05),
            LaggedStartMap(FadeIn, spherical_field_lines, lag_ratio=0.05),
            run_time=1.2,
        )
        self.camera.frame.reorient(0, 0, 0, (0.0, 1.5, 0), 11.0)
        # selfreorient(0, 0, 0, (-0.63, 1.33, 0.0), 8.93)
        self.camera.frame.reorient(0, 0, 0, (-0.76, 1.25, 0.0), 8.93)
        self.add(arrow_text)
        self.play(FadeIn(left_label),FadeIn(left_label2), FadeIn(right_label), run_time=0.8)
        self.wait(4)


class Thumbnail7(InteractiveScene):
    def construct(self):
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 1.5, 0), 11.0)
        self.camera.frame.set_width(16)

        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        metallic_silver = "#808080"
        yellow_color = YELLOW

        plate_width = 5.0
        plate_height = 5.0
        plate_thickness = 0.2
        plate_separation = 1.6
        wire_length = 1.5
        wire_radius = 0.15


        def create_plate_box(width, height, thickness, plate_color):
            box = Group()

            def front_face(u, v):
                return np.array([u, -thickness / 2, v])

            front = ParametricSurface(
                uv_func=front_face,
                u_range=(-width / 2, width / 2),
                v_range=(-height / 2, height / 2),
                resolution=(16, 16),
                color=plate_color,
            )

            def back_face(u, v):
                return np.array([u, thickness / 2, v])

            back = ParametricSurface(
                uv_func=back_face,
                u_range=(-width / 2, width / 2),
                v_range=(-height / 2, height / 2),
                resolution=(16, 16),
                color=plate_color,
            )

            def top_face(u, v):
                return np.array([u, v, height / 2])

            top = ParametricSurface(
                uv_func=top_face,
                u_range=(-width / 2, width / 2),
                v_range=(-thickness / 2, thickness / 2),
                resolution=(16, 8),
                color=plate_color,
            )

            def bottom_face(u, v):
                return np.array([u, v, -height / 2])

            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width / 2, width / 2),
                v_range=(-thickness / 2, thickness / 2),
                resolution=(16, 8),
                color=plate_color,
            )

            def left_face(u, v):
                return np.array([-width / 2, u, v])

            left = ParametricSurface(
                uv_func=left_face,
                u_range=(-thickness / 2, thickness / 2),
                v_range=(-height / 2, height / 2),
                resolution=(8, 16),
                color=plate_color,
            )

            def right_face(u, v):
                return np.array([width / 2, u, v])

            right = ParametricSurface(
                uv_func=right_face,
                u_range=(-thickness / 2, thickness / 2),
                v_range=(-height / 2, height / 2),
                resolution=(8, 16),
                color=plate_color,
            )

            for surface in (front, back, top, bottom, left, right):
                surface.set_shading(reflectiveness=0.7, gloss=0.5, shadow=0.2)
                box.add(surface)
            return box
        left_center = np.array([-4, -0.5, 0.0])

        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        top_plate.move_to(left_center + np.array([0, plate_separation / 2, 0]))
        bottom_plate.move_to(left_center + np.array([0, -plate_separation / 2, 0]))

        top_plate_color = vibrant_red
        bottom_plate_color = vibrant_blue
        for surface in top_plate.submobjects:
            if hasattr(surface, "set_color"):
                surface.set_color(top_plate_color)
            if hasattr(surface, "set_shading"):
                surface.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
        for surface in bottom_plate.submobjects:
            if hasattr(surface, "set_color"):
                surface.set_color(bottom_plate_color)
            if hasattr(surface, "set_shading"):
                surface.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)

        top_wire = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire.set_color(top_plate_color)
        top_wire.move_to(top_plate.get_center() + np.array([0, plate_thickness / 2 + wire_length / 2, 0]))
        bottom_wire = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire.set_color(bottom_plate_color)
        bottom_wire.move_to(bottom_plate.get_center() + np.array([0, -plate_thickness / 2 - wire_length / 2, 0]))

        parallel_group = Group(top_plate, bottom_plate, top_wire, bottom_wire)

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
                    thickness=0.15,
                    height=0.22,
                    base_radius=0.15,
                    color=yellow_color,
                ).set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_color(yellow_color)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_color(yellow_color)
                arrow.set_opacity(0.0)
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_opacity(1.0)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_opacity(1.0)
                plate_field_lines.add(arrow)

        right_center = np.array([4, 0.0, 0.0])
        sphere_radius = 1.0
        sphere_separation = 3.0
        lead_radius = 0.15
        lead_length = 0.5


        pos_center = right_center + np.array([0, sphere_separation / 2, 0])
        neg_center = right_center - np.array([0, sphere_separation / 2, 0])
        pos_color = vibrant_red
        neg_color = vibrant_blue

        top_sphere = SphereNoArtifacts(radius=sphere_radius, resolution=(72, 40))
        top_sphere.set_color(pos_color)
        top_sphere.set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
        top_sphere.move_to(pos_center)

        bottom_sphere = SphereNoArtifacts(radius=sphere_radius, resolution=(72, 40))
        bottom_sphere.set_color(neg_color)
        bottom_sphere.set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
        bottom_sphere.move_to(neg_center)

        top_sphere_wire = Cylinder(radius=lead_radius, height=lead_length, axis=UP).set_color(pos_color)
        top_sphere_wire.move_to(pos_center + np.array([0, sphere_radius + lead_length / 2, 0]))
        bottom_sphere_wire = Cylinder(radius=lead_radius, height=lead_length, axis=DOWN).set_color(neg_color)
        bottom_sphere_wire.move_to(neg_center - np.array([0, sphere_radius + lead_length / 2, 0]))

        sphere_group = Group(top_sphere, bottom_sphere, top_sphere_wire, bottom_sphere_wire)
        spherical_field_lines = Group()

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
                    ).set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
                    segments.add(segment)

                mid_point = path_points[len(path_points) // 2]
                cone_height = 0.5
                cone_radius = line_thickness * 1.5
                arrow_cone = Cone(base_radius=cone_radius, height=cone_height).set_color(yellow_color)
                arrow_cone.rotate(PI / 2, axis=RIGHT)
                arrow_cone.move_to(mid_point).set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
                segments.add(arrow_cone)

                spherical_field_lines.add(segments)

        left_label = TexText(r"Why we", font_size=200).set_color(WHITE)
        left_label2 = TexText(r"use this", font_size=200).set_color(WHITE)
        right_label = TexText(r"not this", font_size=180).set_color(WHITE)
        left_label.fix_in_frame()
        right_label.fix_in_frame()
        left_label.move_to(np.array([-3.5, 3, 0]))
        right_label.move_to(np.array([4, 2.5, 0]))
        left_label2.move_to(np.array([-4.5, 3.3, 0]))
        CapacitanceText = TexText(r"CAPACITANCE", font_size=250).set_color(WHITE).to_edge(UP)
        CapacitanceText.shift(3*UP)
        CapacitanceText.set_color_by_gradient(BLUE_B,PURPLE,PINK,RED)
        arrow_text = TexText(r"$\Rightarrow$", font_size=180)
        arrow_text.move_to(np.array([-2.75,1.5,0])).rotate(-PI/2)
        # left_label = TexText(r"Why we \\ use this:", font_size=140).set_color(WHITE)
        # right_label = TexText(r"and not \\ this:", font_size=140).set_color(WHITE)
        self.play(
            DrawMeshThenFill3D(parallel_group),
            DrawMeshThenFill3D(sphere_group),
            run_time=1.8,
        )
        # self.play(
        #     LaggedStartMap(FadeIn, plate_field_lines, lag_ratio=0.05),
        #     LaggedStartMap(FadeIn, spherical_field_lines, lag_ratio=0.05),
        #     run_time=1.2,
        # )
        self.camera.frame.reorient(0, 0, 0, (0.0, 1.5, 0), 11.0)
        # selfreorient(0, 0, 0, (-0.63, 1.33, 0.0), 8.93)
        self.camera.frame.reorient(0, 0, 0, (-0.76, 1.25, 0.0), 8.93)
        self.add(arrow_text)
        self.play(FadeIn(left_label),FadeIn(left_label2), FadeIn(right_label), run_time=0.8)
        self.wait(4)


class Thumbnail8(InteractiveScene):
    def construct(self):
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 1.5, 0), 11.0)
        self.camera.frame.set_width(16)

        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        metallic_silver = "#808080"
        yellow_color = YELLOW

        plate_width = 5.0
        plate_height = 5.0
        plate_thickness = 0.2
        plate_separation = 1.6
        wire_length = 1.5
        wire_radius = 0.15


        def create_plate_box(width, height, thickness, plate_color):
            box = Group()

            def front_face(u, v):
                return np.array([u, -thickness / 2, v])

            front = ParametricSurface(
                uv_func=front_face,
                u_range=(-width / 2, width / 2),
                v_range=(-height / 2, height / 2),
                resolution=(16, 16),
                color=plate_color,
            )

            def back_face(u, v):
                return np.array([u, thickness / 2, v])

            back = ParametricSurface(
                uv_func=back_face,
                u_range=(-width / 2, width / 2),
                v_range=(-height / 2, height / 2),
                resolution=(16, 16),
                color=plate_color,
            )

            def top_face(u, v):
                return np.array([u, v, height / 2])

            top = ParametricSurface(
                uv_func=top_face,
                u_range=(-width / 2, width / 2),
                v_range=(-thickness / 2, thickness / 2),
                resolution=(16, 8),
                color=plate_color,
            )

            def bottom_face(u, v):
                return np.array([u, v, -height / 2])

            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width / 2, width / 2),
                v_range=(-thickness / 2, thickness / 2),
                resolution=(16, 8),
                color=plate_color,
            )

            def left_face(u, v):
                return np.array([-width / 2, u, v])

            left = ParametricSurface(
                uv_func=left_face,
                u_range=(-thickness / 2, thickness / 2),
                v_range=(-height / 2, height / 2),
                resolution=(8, 16),
                color=plate_color,
            )

            def right_face(u, v):
                return np.array([width / 2, u, v])

            right = ParametricSurface(
                uv_func=right_face,
                u_range=(-thickness / 2, thickness / 2),
                v_range=(-height / 2, height / 2),
                resolution=(8, 16),
                color=plate_color,
            )

            for surface in (front, back, top, bottom, left, right):
                surface.set_shading(reflectiveness=0.7, gloss=0.5, shadow=0.2)
                box.add(surface)
            return box
        left_center = np.array([-4, 0, 0.0])

        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        top_plate.move_to(left_center + np.array([0, plate_separation / 2, 0]))
        bottom_plate.move_to(left_center + np.array([0, -plate_separation / 2, 0]))

        top_plate_color = vibrant_red
        bottom_plate_color = vibrant_blue
        for surface in top_plate.submobjects:
            if hasattr(surface, "set_color"):
                surface.set_color(top_plate_color)
            if hasattr(surface, "set_shading"):
                surface.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
        for surface in bottom_plate.submobjects:
            if hasattr(surface, "set_color"):
                surface.set_color(bottom_plate_color)
            if hasattr(surface, "set_shading"):
                surface.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)

        top_wire = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire.set_color(top_plate_color)
        top_wire.move_to(top_plate.get_center() + np.array([0, plate_thickness / 2 + wire_length / 2, 0]))
        bottom_wire = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire.set_color(bottom_plate_color)
        bottom_wire.move_to(bottom_plate.get_center() + np.array([0, -plate_thickness / 2 - wire_length / 2, 0]))

        parallel_group = Group(top_plate, bottom_plate, top_wire, bottom_wire)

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
                    thickness=0.15,
                    height=0.22,
                    base_radius=0.15,
                    color=yellow_color,
                ).set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_color(yellow_color)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_color(yellow_color)
                arrow.set_opacity(0.0)
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_opacity(1.0)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_opacity(1.0)
                plate_field_lines.add(arrow)

        right_center = np.array([4, 0.0, 0.0])
        sphere_radius = 1.0
        sphere_separation = 3.0
        lead_radius = 0.15
        lead_length = 0.5


        pos_center = right_center + np.array([0, sphere_separation / 2, 0])
        neg_center = right_center - np.array([0, sphere_separation / 2, 0])
        pos_color = vibrant_red
        neg_color = vibrant_blue

        top_sphere = SphereNoArtifacts(radius=sphere_radius, resolution=(72, 40))
        top_sphere.set_color(pos_color)
        top_sphere.set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
        top_sphere.move_to(pos_center)

        bottom_sphere = SphereNoArtifacts(radius=sphere_radius, resolution=(72, 40))
        bottom_sphere.set_color(neg_color)
        bottom_sphere.set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
        bottom_sphere.move_to(neg_center)

        top_sphere_wire = Cylinder(radius=lead_radius, height=lead_length, axis=UP).set_color(pos_color)
        top_sphere_wire.move_to(pos_center + np.array([0, sphere_radius + lead_length / 2, 0]))
        bottom_sphere_wire = Cylinder(radius=lead_radius, height=lead_length, axis=DOWN).set_color(neg_color)
        bottom_sphere_wire.move_to(neg_center - np.array([0, sphere_radius + lead_length / 2, 0]))

        sphere_group = Group(top_sphere, bottom_sphere, top_sphere_wire, bottom_sphere_wire)
        spherical_field_lines = Group()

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
                    ).set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
                    segments.add(segment)

                mid_point = path_points[len(path_points) // 2]
                cone_height = 0.5
                cone_radius = line_thickness * 1.5
                arrow_cone = Cone(base_radius=cone_radius, height=cone_height).set_color(yellow_color)
                arrow_cone.rotate(PI / 2, axis=RIGHT)
                arrow_cone.move_to(mid_point).set_shading(reflectiveness=0.8, gloss=0.6, shadow=0.3)
                segments.add(arrow_cone)

                spherical_field_lines.add(segments)

        left_label = TexText(r"It's this", font_size=220).set_color(WHITE)
        left_label2 = TexText(r"this", font_size=200).set_color(WHITE)
        right_label = TexText(r"not this", font_size=180).set_color(WHITE)
        left_label.fix_in_frame()
        right_label.fix_in_frame()
        left_label.move_to(np.array([0, 3, 0]))
        right_label.move_to(np.array([4, 2.5, 0]))
        left_label2.move_to(np.array([-4.5, 3.3, 0]))
        CapacitanceText = TexText(r"CAPACITANCE", font_size=250).set_color(WHITE).to_edge(UP)
        CapacitanceText.shift(3*UP)
        CapacitanceText.set_color_by_gradient(BLUE_B,PURPLE,PINK,RED)
        arrow_text = TexText(r"$\Rightarrow$", font_size=180).fix_in_frame()
        arrow_text.move_to(np.array([1.9,1.25,0]))
        arrow_text.rotate(-PI/2)
        # left_label = TexText(r"Why we \\ use this:", font_size=140).set_color(WHITE)
        # right_label = TexText(r"and not \\ this:", font_size=140).set_color(WHITE)
        main_eq = Tex(
            r"\frac{\varepsilon_0 \oint_S \vec{E}\cdot d\vec{A}}{\int \vec{E}\cdot d\vec{r}}",
            font_size=120,
        ).set_color(WHITE)
        # main_eq[0].set_color(BLUE_B)
        main_eq[4:6].set_color(YELLOW)
        main_eq[7:10].set_color(GREY_A)
        main_eq[12:14].set_color(YELLOW)
        main_eq[15:18].set_color(GOLD)
        # main_eq.set_color_by_tex(r"\varepsilon_0", GREY_B)
        # main_eq.set_color_by_tex(r"\oint_S", YELLOW)D
        # main_eq.set_color_by_tex(r"\int", YELLOW)
        # main_eq.set_color_by_tex(r"\vec{E}", YELLOW)
        # main_eq.set_color_by_tex(r"d\vec{A}", BLUE_E)
        # main_eq.set_color_by_tex(r"d\vec{r}", GOLD)
        main_eq.fix_in_frame()
        main_eq.move_to(np.array([3.7, -1.5, 0]))

        self.add(main_eq)
        self.add(parallel_group)
        self.add(plate_field_lines)
        
        # self.camera.frame.reorient(0, 0, 0, (0.0, 1.5, 0), 11.0)
        # selfreorient(0, 0, 0, (-0.63, 1.33, 0.0), 8.93)
        # self.camera.frame.reorient(0, 0, 0, (-0.76, 1.25, 0.0), 8.93)
        self.camera.frame.reorient(0, 0, 0, (-1.26, 0.8, 0.0), 8.41)
        self.add(arrow_text)
        self.play(FadeIn(left_label))#,FadeIn(left_label2))#, FadeIn(right_label), run_time=0.8)
        self.wait(1)

