from manimlib import *
import numpy as np
import math
from manimlib.mobject.types.surface import Surface
from manimlib.mobject.three_dimensions import SurfaceMesh, add_surface_grid, Arrow3D
from manimlib.animation.fading import FadeOut, FadeIn
from manimlib.animation.transform import Transform
from manimlib.animation.creation import UnDrawBorderThenFadeFill
from manimlib.animation.three_d import (
    DrawMeshThenFill3D,
    FadeMeshThenUnDraw3D,
    MeshTransform3D,
    draw_mesh_then_fill_3d,
    fade_mesh_then_undraw_3d,
    mesh_transform_3d
)
from typing import Tuple, Union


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


class Capacitor1(InteractiveScene):
    def construct(self):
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
        
        self.play(FadeInByLetter(capacitance_text), run_time=1)
        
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
        
        self.play(DrawMeshThenFill3D(capacitor_plates), run_time=2)

        rotation_speed = 10 * DEGREES
        capacitor_plates.add_updater(lambda m, dt: m.rotate(rotation_speed * dt, axis=UP))
        
        why_text = TexText("Why this shape?", font_size=56, color=WHITE)
        why_text.fix_in_frame()
        why_text.move_to(np.array([FRAME_WIDTH/2 - 2.5, -0.5, 0]))
        
        self.play(FadeInByLetter(why_text), run_time=1)
        self.wait(2)
        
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
            run_time=1
        )
        self.play(ReplacementTransform(why_text, not_this_text), DrawMeshThenFill3D(capacitor_spheres), run_time=1)
        self.wait(1)
        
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
            run_time=1
        )
        self.play(ReplacementTransform(not_this_text, or_this_text),DrawMeshThenFill3D(switch), run_time=1)
        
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
        
        self.play(FadeMeshThenUnDraw3D(switch), run_time=1)
        self.play(DrawMeshThenFill3D(separated_wires), run_time=1)
        self.wait(1)
        
        self.play(FadeOutByLetter(or_this_text), run_time=0.5)
                
        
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
        )
        
        # Animate colors from silver to red/blue
        color_animation = UpdateFromAlphaFunc(small_plates, update_colors, run_time=2.0)
        self.play(color_animation)
        
        self.wait(3)
        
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
        )
        self.wait(1)


class Capacitor2(InteractiveScene):
    def construct(self):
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
        self.play(DrawMeshThenFill3D(capacitor_3d), run_time=2)
        
        # Title "Parallel plate capacitor" fixed in frame, right side, above capacitor
        title_text = TexText("Parallel plate capacitor", font_size=48, color=WHITE)
        title_text.fix_in_frame()
        title_text.move_to(np.array([4, 3.5, 0]))
        self.play(FadeIn(title_text), run_time=1)
        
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
        self.play(FadeIn(circuit_capacitor), run_time=1)
        
        self.wait(0.5)
        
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
            run_time=1.5
        )
        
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
            run_time=1.5
        )
        
        # Replace static time display with updating version
        self.add(self.time_display)
        self.remove(time_display_initial)
        
        self.wait(1.5)
        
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
        self.play(ReplacementTransform(pause_symbol, play_symbol), run_time=0.5)
        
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
        )
        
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
        
        self.play(ReplacementTransform(play_symbol, pause_symbol_2), run_time=0.5)
        
        self.wait(1)
        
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
        )
        self.play(DrawBorderThenFill(lightbulb))
        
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
        
        self.play(ReplacementTransform(pause_symbol_2, play_symbol_2), run_time=0.5)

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
        )
        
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
        
        self.play(ReplacementTransform(play_symbol_2, pause_symbol_3), run_time=0.5)
        
        # Clean up glow
        self.play(FadeOut(glow_layers), run_time=0.3)
        
        self.wait(1)
        
        # === PART: SECOND CYCLE - HEART DEFIBRILLATOR ===
        
        # Reset timer
        self.play(self.time_value.animate.set_value(0.0), run_time=0.5)
        
        # Fade out lightbulb
        self.play(FadeOut(lightbulb), run_time=1.0)
        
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
        )
        
        self.wait(1.5)
        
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
        
        self.play(ReplacementTransform(pause_symbol_3, play_symbol_3), run_time=0.5)
        
        # Second charging animation (same as before)
        charging_animation_2 = UpdateFromAlphaFunc(upper_wires, update_charging)
        self.play(
            charging_animation_2,
            self.time_value.animate.set_value(3.0),
            rate_func=linear, run_time=3.0
        )
        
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
        
        self.play(ReplacementTransform(play_symbol_3, pause_symbol_4), run_time=0.5)
        
        self.wait(1)
        
        # Fade out battery and labels
        self.play(
            FadeOut(battery_2),
            FadeOut(plus_label_2),
            FadeOut(minus_label_2),
            run_time=1.0
        )
        
        # Fade in "Heart defibrillator" text where battery was
        defibrillator_text = TexText("Heart \\\\ defibrillator", font_size=36, color=WHITE)
        defibrillator_text.fix_in_frame()
        defibrillator_text.move_to(np.array([-5, 0, 0]))
        
        self.play(FadeInByLetter(defibrillator_text), run_time=1.0)
        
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
        
        self.play(ReplacementTransform(pause_symbol_4, play_symbol_4), run_time=0.5)
        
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
        )
        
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
        
        self.play(FadeOut(defibrillator_glow_layers),ReplacementTransform(play_symbol_4, pause_symbol_5), run_time=0.5)
        
        # Clean up glow        
        self.wait(1)
        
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
        self.play(
            ReplacementTransform(defibrillator_text, battery_3),
            run_time=1.0
        )
        self.play(
            DrawBorderThenFill(plus_label_3),
            DrawBorderThenFill(minus_label_3),
            run_time=0.5
        )
        
        # Reset timer to zero after transforming back to battery
        self.play(self.time_value.animate.set_value(0.0), run_time=0.5)
        
        # Fade out title and zoomed text
        self.play(
            FadeOutByLetter(title_text),
            FadeOutByLetter(zoomed_text),
            run_time=1.0
        )


        # Fade in "capacitance" caption (smaller font, below center, moved up and right)
        capacitance_caption = TexText("Capacitance", font_size=48, color=WHITE)
        capacitance_caption.fix_in_frame()
        capacitance_caption.move_to(np.array([0.5, -2.5, 0]))  # Moved up and right
        capacitance_caption.set_color_by_gradient(BLUE_B, PURPLE_B, PINK)
        
        self.play(FadeInByLetter(capacitance_caption), run_time=1)
        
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
        )
        
        self.wait(1)
        
        # === PART: RESET TIMER AND FIRST CHARGING CYCLE ===
        # Reset timer to zero after capacitance flash
        self.play(self.time_value.animate.set_value(0.0), run_time=0.5)
        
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
            self.play(ReplacementTransform(self.pause_symbol_5, play_symbol_first), run_time=0.5)
        else:
            self.play(DrawBorderThenFill(play_symbol_first), run_time=0.5)
        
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
        )
        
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
        
        self.play(ReplacementTransform(play_symbol_first, pause_symbol_after_first), run_time=0.5)
        
        self.wait(0.5)
        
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
        )
        
        # Replace with updating versions
        self.add(self.q_plus_label, self.q_minus_label)
        self.remove(q_plus_label_initial, q_minus_label_initial)
        
        self.wait(0.5)
        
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
        
        self.play(FadeInByLetter(voltage_label_initial), run_time=1.0)
        
        # Replace with updating version
        self.add(voltage_label)
        self.remove(voltage_label_initial)
        
        self.wait(0.3)
        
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
        
        self.wait(2)
        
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
        )
        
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
        )
        
        # Increment voltage from 3.00 V to 6.00 V in place
        self.play(
            self.voltage_value.animate.set_value(6.00),
            run_time=1.0
        )
        
        self.wait(0.5)
        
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
        
        self.play(ReplacementTransform(pause_symbol_after_first, play_symbol_second), run_time=0.5)
        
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
        )
        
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
        
        self.play(ReplacementTransform(play_symbol_second, pause_symbol_after_second), run_time=0.5)
        
        self.wait(0.3)
        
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
        )
        
        self.wait(1)
        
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
        )
        
        self.wait(0.5)
        
        # Transform V to "V = V_Battery"
        v_battery_label = Tex(r"V = V_{\text{Battery}}", font_size=32, color=TEAL).set_color(TEAL)
        v_battery_label.fix_in_frame()
        v_battery_label.move_to(v_label_initial.get_center()+ np.array([0.5, 0, 0]))
        
        self.play(ReplacementTransform(v_label_initial, v_battery_label), run_time=1.0)
        
        self.wait(0.5)
        
        # Transform to show "V = 6.00 V"
        v_value_label = Tex("V = 6.00 \\text{ V}", font_size=32, color=TEAL).set_color(TEAL)
        v_value_label.fix_in_frame()
        v_value_label.move_to(v_battery_label.get_center())
        
        self.play(ReplacementTransform(v_battery_label, v_value_label), run_time=1.0)
        
        self.wait(0.5)
        
        # Fade out measure line only - KEEP the capacitor voltage label V = 6.00 V
        self.play(
            FadeOut(measure_line_group),
            run_time=0.5
        )
        
        self.wait(0.5)
        
        # === PART: FADE OUT V_BATTERY, REPLACE BATTERY WITH LIGHTBULB, AND DISCHARGE ===
        
        # Create a final static copy of voltage_label (V_Battery) for FadeOutByLetter
        voltage_label_final_copy = Tex(r"V_{\text{Battery}} = 6.00 \text{ V}", font_size=28, color=TEAL).set_color(TEAL)
        voltage_label_final_copy.fix_in_frame()
        voltage_label_final_copy.move_to(get_battery_pos() + np.array([1.7, 0, 0]))
        
        # Remove the updating version and add the static copy
        self.remove(voltage_label)
        self.add(voltage_label_final_copy)
        
        # Fade out battery voltage label (V_Battery) using the final copy
        self.play(FadeOutByLetter(voltage_label_final_copy), run_time=1.0)
        
        # Get circuit battery and labels - use the stored instance variables
        # circuit_battery = self.battery
        # circuit_battery_plus = self.plus_label
        # circuit_battery_minus = self.minus_label
        
        # Store battery position
        battery_center_pos = battery_3.get_center()
        
        # Fade out circuit battery and labels, fade in lightbulb (EXACTLY like earlier in scene)
        self.play(
            FadeOut(battery_3),
            FadeOut(plus_label_3),
            FadeOut(minus_label_3),
            run_time=1.0
        )
        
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
        
        self.play(DrawBorderThenFill(lightbulb), run_time=1.0)
        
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
        
        if hasattr(self, 'pause_symbol_after_second'):
            self.play(ReplacementTransform(self.pause_symbol_after_second, play_symbol_discharge), run_time=0.5)
        else:
            self.play(DrawBorderThenFill(play_symbol_discharge), run_time=0.5)
        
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
        self.wait(0.5)
        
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
        )
        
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
        
        self.play(ReplacementTransform(play_symbol_discharge, pause_symbol_3_final), run_time=0.5)
        
        # Clean up glow
        self.play(FadeOut(glow_layers), run_time=0.3)
        
        self.wait(1)
        
        # === PART: FINAL CHARGING CYCLE ===
        
        # Reset timer to zero
        self.play(self.time_value.animate.set_value(0.0), run_time=0.5)
        
        # Fade out lightbulb
        self.play(FadeOut(lightbulb), run_time=1.0)
        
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
            run_time=1.0
        )
        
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
        
        self.play(ReplacementTransform(pause_symbol_3_final, play_symbol_final_charge), run_time=0.5)
        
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
        )
        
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
        
        self.play(ReplacementTransform(play_symbol_final_charge, pause_symbol_final_after_charge), run_time=0.5)
        
        self.wait(1)
        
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


        
        self.play(FadeInByLetter(capacitance_equation), run_time=1.0)
        self.wait(1)
        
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

        self.play(ReplacementTransform(capacitance_equation, capacitance_with_values), run_time=1.0)
        self.wait(0.5)
        
        # Transform to show calculated result: C = (3.00 × 10^-6 C)/(3.00 V) = 1.00 × 10^-6 F
        capacitance_with_calc = Tex(
            r"C = \frac{6.00 \times 10^{-6} \text{ C}}{6.00 \text{ V}} = 2.00 \times 10^{-6} \text{ F}",
            font_size=32,
            color=WHITE
        ).move_to(capacitance_equation.get_center())
        # Color code: C (gradient), C unit (red), V unit (teal), result (gradient)
        capacitance_with_calc[0].set_color(BLUE_B)  # C
        capacitance_with_calc[2:12].set_color(vibrant_red)  # C
        capacitance_with_calc[13:18].set_color(TEAL)  # C
        capacitance_with_calc[19:29].set_color(BLUE_B)  # C

        self.play(ReplacementTransform(capacitance_with_values, capacitance_with_calc), run_time=1.0)

        # Add "(unit F = Farads)" text to the right of capacitance calculation
        self.farads_unit_text = TexText("(unit F = Farads)", font_size=24, color=WHITE).set_color(BLUE_B)
        self.farads_unit_text.fix_in_frame()
        self.farads_unit_text.next_to(capacitance_with_calc, RIGHT, buff=0.3).shift(0.05*DOWN)
        self.play(FadeIn(self.farads_unit_text), run_time=0.8)

        self.wait(1)
        
        # === PART: FLASH AND INCREMENT CAPACITANCE AND CHARGE ===
        
        # Flash around the calculated capacitance value (2.00 × 10^-6 F)
        # Use substring indexing to get just the result part "2.00 × 10^{-6} \text{ F}"
        try:
            result_part = capacitance_with_calc["2.00"]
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
        )
        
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
            capacitance_result = (charge_coeff / 6.0) * 2.0  # Scale by 2 to match display
            # Ensure it shows exactly 2.00 or 3.00
            if abs(capacitance_result - 3.0) < 0.01:
                capacitance_str = "3.00"
            elif abs(capacitance_result - 2.0) < 0.01:
                capacitance_str = "2.00"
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
        self.play(increment_animation, run_time=2.0)
        
        # Ensure final values are exactly 9.00 and 3.00
        self.charge_increment_value.set_value(9.00e-6)
        self.charge_value.set_value(9.00e-6)
        
        self.wait(1)
        
        # === PART: ELECTRIC FIELD STORYBOARD ===
        
        # Fade in question mark next to capacitance label
        question_mark = TexText("?", font_size=56).set_color(WHITE)
        question_mark.fix_in_frame()
        question_mark.next_to(capacitance_caption, RIGHT, buff=0.2).shift(0.05*UP)
        
        self.play(DrawBorderThenFill(question_mark), run_time=1.0)
        
        self.wait(1)
        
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
            self.play(*transform_anims, run_time=1.0)
        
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
        
        self.play(*fade_animations, run_time=1.5)
        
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
            self.play(*shift_anims, run_time=1.0)
        
        self.wait(2)
        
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
        )
        
        self.wait(0.5)
        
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
        )
        
        self.wait(1)
        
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
        self.play(
            ReplacementTransform(large_question_mark, electric_field_text),
            # electric_field_text.animate.move_to(electric_field_final_pos),
            DrawMeshThenFill3D(field_arrows_3d),
            run_time=2.0
        )
        self.play(electric_field_text.animate.shift(1.5*LEFT),ReplacementTransform(double_arrow, VGroup(small_arrow_1, small_arrow_2)))
        
        # Add field arrows to the capacitor group AFTER they're drawn
        # This ensures they're properly added and will rotate together
        if hasattr(self, 'capacitor_3d_group'):
            # Add each arrow individually to ensure they're properly part of the group
            for arrow in field_arrows_3d:
                self.capacitor_3d_group.add(arrow)
        
        self.wait(1)
        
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
        )
        
        self.wait(1)
        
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
        )
        
        self.wait(1)
        
        # Fade out box and caption
        self.play(
            FadeOut(lecture_box),
            FadeOut(lecture_caption),
            run_time=1.0
        )
        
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
        self.wait(10)
        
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
        )
        self.wait(5)
        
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
            self.play(*all_animations, run_time=1.0)

        self.wait(0.1)


class Capacitor3(InteractiveScene):
    def construct(self):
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
        self.play(DrawMeshThenFill3D(capacitor_3d), run_time=2)
        
        self.wait(1)
        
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
        self.play(DrawMeshThenFill3D(field_arrows_3d), run_time=2.0)
        
        self.wait(1)
        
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
            run_time=1.5
        )
        self.remove(dummy_color_tracker)
        
        # Set initial colors (charge = 6.0, intensity = 0.4)
        update_plate_colors_from_charge()
        
        self.wait(0.5)
        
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
            run_time=1.0
        )
        
        self.wait(1)
        
        # Flash highlight the two charge variables
        self.play(
            FlashAround(self.q_plus_label, color=YELLOW, run_time=0.8),
            FlashAround(self.q_minus_label, color=YELLOW, run_time=0.8),
        )
        
        self.wait(0.5)
        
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
            run_time=duration
        )
        
        self.remove(dummy_tracker)
        
        # Ensure final values
        self.charge_value.set_value(end_charge)
        update_plate_colors_from_charge()  # Update plate colors to match final charge
        for arrow in self.field_arrows_3d_second:
            arrow.set_opacity(1.0)
        
        self.wait(1)
        
        # === PART: LARGER CHARGE Q AND ELECTRIC FIELD E ===
        
        # Fade in "Larger charge Q" text
        larger_charge_text = TexText(r"Larger \\ charge $Q$", font_size=48, color=vibrant_red).set_color(vibrant_red)
        larger_charge_text.fix_in_frame()
        larger_charge_text.move_to(np.array([-FRAME_WIDTH/2 + 2, 2.5, 0]))  # Left side, upper
        
        self.play(FadeInByLetter(larger_charge_text), run_time=1.5)
        
        self.wait(0.5)
        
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
        
        self.play(DrawBorderThenFill(larger_charge_arrow), run_time=1.0)
        
        self.wait(0.5)
        
        # Write "Larger electric field E" below the arrow
        larger_field_text = TexText("Larger \\\\ electric field $\\vec{E}$", font_size=48, color=YELLOW).set_color(YELLOW)
        larger_field_text.fix_in_frame()
        larger_field_text.move_to(arrow_end + np.array([0, -0.8, 0]))
        
        self.play(FadeInByLetter(larger_field_text), run_time=1.5)
        
        self.wait(1)
        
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
            FadeInByLetter(v_equation),
            run_time=2.0
        )
        
        self.wait(1)
        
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
        )
        
        self.wait(0.5)
        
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
        
        self.play(DrawBorderThenFill(e_line_graph), run_time=1.0)
        
        self.wait(0.5)
        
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
        )
        
        self.wait(1)
        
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
            run_time=duration_decrease
        )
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
        
        self.wait(1)
        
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
            run_time=duration_increase
        )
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
        
        self.wait(1)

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
        )
        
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
        )

        self.wait(1)

        self.play(
            FlashAround(
                larger_charge_text,
                color=YELLOW,
                stroke_width=4,
                buff=0.15,
                time_width=0.3,
                run_time=0.8
            )
        )
        self.wait(1)
        self.play(
            FlashAround(
                larger_field_text,
                color=YELLOW,
                stroke_width=4,
                buff=0.15,
                time_width=0.3,
                run_time=0.8
            )
        )
        self.wait(1)
        self.play(
            FlashAround(
                larger_voltage_text,
                color=YELLOW,
                stroke_width=4,
                buff=0.15,
                time_width=0.3,
                run_time=0.8
            )
        )
        
        self.wait(1)
        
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
            FadeIn(exact_def_label),
            run_time=1.5
        )
        
        self.wait(0.5)
        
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
        )
        
        self.wait(1)
        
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
        )
        
        self.wait(1)
        
        # === PART: ADD QUESTION MARK TO ARROW FROM CHARGE TO FIELD ===
        
        # Create large question mark to the right of the arrow from charge to electric field
        question_mark = TexText("?", font_size=72, color=YELLOW).set_color(YELLOW)
        question_mark.fix_in_frame()
        # Position to the right of the larger_charge_arrow
        arrow_midpoint_charge = (arrow_start + arrow_end) / 2
        question_mark.move_to(arrow_midpoint_charge + np.array([1.5, 0, 0]))
        
        self.play(FadeIn(question_mark), run_time=1.0)
        
        self.wait(1)
        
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
        if 'lecture4_title' in locals():
            known_2d_objects_list.append(lecture4_title)
        if 'v_equation' in locals():
            known_2d_objects_list.append(v_equation)
        if 'v_equation_with_minus' in locals():
            known_2d_objects_list.append(v_equation_with_minus)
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
            self.play(*all_animations, run_time=1.0)
        
        self.wait(0.5)
        
        # === PART: DECREASE CHARGE TO ZERO AND FADE COLORS BACK ===
        
        # Decrease charge from current value (should be 12.00) back to 0
        charge_decrease_to_zero_start = self.charge_value.get_value()
        charge_decrease_to_zero_end = 0.0
        duration_decrease_to_zero = 3.0
        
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
            run_time=duration_decrease_to_zero
        )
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
        
        self.wait(1)
        