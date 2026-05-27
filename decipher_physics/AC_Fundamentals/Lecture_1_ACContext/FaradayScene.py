from manimlib import *
import numpy as np
import math
from manimlib.mobject.three_dimensions import Arrow3D, Cylinder, Line3D, SurfaceMesh, add_surface_grid, SphereNoArtifacts
from manimlib.animation.indication import HazeAround, create_haze_around_mobject


class FaradayScene(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        
        # Color definitions
        vibrant_red = "#E63946"
        orange_color = "#FF8C42"
        copper_color = "#B87333"
        electron_color = BLUE_C
        
        # === TRANSFORMER SETUP (from ACContext1NEW) ===
        transformer_center = np.array([0, 0, 0])
        frame_size = 4.0
        frame_thickness = 1
        frame_depth = 1.0
        inner_hole_size = 1.5
        iron_core_color = "#1A1A1A"
        
        # Create iron core bars
        left_bar = Prism(
            width=frame_thickness,
            height=frame_size,
            depth=frame_depth,
            color=iron_core_color
        )
        left_bar.move_to(transformer_center + LEFT * (frame_size/2 - frame_thickness/2))
        left_bar.set_opacity(1.0)
        
        right_bar = Prism(
            width=frame_thickness,
            height=frame_size,
            depth=frame_depth,
            color=iron_core_color
        )
        right_bar.move_to(transformer_center + RIGHT * (frame_size/2 - frame_thickness/2))
        right_bar.set_opacity(1.0)
        
        top_bar = Prism(
            width=frame_size - 2*frame_thickness,
            height=frame_thickness,
            depth=frame_depth,
            color=iron_core_color
        )
        top_bar.move_to(transformer_center + UP * (frame_size/2 - frame_thickness/2))
        top_bar.set_opacity(1.0)
        
        bottom_bar = Prism(
            width=frame_size - 2*frame_thickness,
            height=frame_thickness,
            depth=frame_depth,
            color=iron_core_color
        )
        bottom_bar.move_to(transformer_center + DOWN * (frame_size/2 - frame_thickness/2))
        bottom_bar.set_opacity(1.0)
        
        iron_core = Group(left_bar, right_bar, top_bar, bottom_bar)
        iron_core.set_shading(reflectiveness=0.2, gloss=0.1, shadow=0.2)
        iron_core.set_opacity(1.0)
        
        # Create mesh grid for iron core
        from manimlib.mobject.types.surface import ParametricSurface
        
        core_mesh = Group()
        mesh_color = BLACK
        mesh_opacity = 0.6
        mesh_resolution = (8, 8)
        
        bars = [left_bar, right_bar, top_bar, bottom_bar]
        bar_positions = [
            transformer_center + LEFT * (frame_size/2 - frame_thickness/2),
            transformer_center + RIGHT * (frame_size/2 - frame_thickness/2),
            transformer_center + UP * (frame_size/2 - frame_thickness/2),
            transformer_center + DOWN * (frame_size/2 - frame_thickness/2)
        ]
        bar_dimensions = [
            (frame_thickness, frame_size, frame_depth),
            (frame_thickness, frame_size, frame_depth),
            (frame_size - 2*frame_thickness, frame_thickness, frame_depth),
            (frame_size - 2*frame_thickness, frame_thickness, frame_depth)
        ]
        
        for bar, pos, (w, h, d) in zip(bars, bar_positions, bar_dimensions):
            def front_face_func(u, v, width=w, height=h, depth=d):
                return np.array([
                    -width/2 + u * width,
                    -height/2 + v * height,
                    -depth/2
                ])
            front_face = ParametricSurface(
                uv_func=lambda u, v: front_face_func(u, v, w, h, d),
                u_range=(0, 1),
                v_range=(0, 1),
                resolution=mesh_resolution,
                color=iron_core_color
            )
            front_face.move_to(pos + OUT * d/2)
            front_face.set_opacity(0.3)
            mesh_front = add_surface_grid(
                front_face,
                grid_resolution=mesh_resolution,
                grid_color=mesh_color,
                grid_opacity=mesh_opacity,
                grid_stroke_width=0.8
            )
            core_mesh.add(mesh_front)
            
            def back_face_func(u, v, width=w, height=h, depth=d):
                return np.array([
                    -width/2 + u * width,
                    -height/2 + v * height,
                    depth/2
                ])
            back_face = ParametricSurface(
                uv_func=lambda u, v: back_face_func(u, v, w, h, d),
                u_range=(0, 1),
                v_range=(0, 1),
                resolution=mesh_resolution,
                color=iron_core_color
            )
            back_face.move_to(pos + IN * d/2)
            back_face.set_opacity(0.3)
            mesh_back = add_surface_grid(
                back_face,
                grid_resolution=mesh_resolution,
                grid_color=mesh_color,
                grid_opacity=mesh_opacity,
                grid_stroke_width=0.8
            )
            core_mesh.add(mesh_back)
        
        # Coil parameters
        num_coil_turns_left = 4
        num_coil_turns_right = 8
        coil_scale = 0.2
        coil_winding_height = frame_size * 0.3
        coil_winding_start_y = transformer_center[1] - coil_winding_height/2
        coil_opacity = 0.5
        wire_tube_radius = 0.03
        wire_tube_color = copper_color
        
        # Create spiral wire function
        def create_spiral_wire(side='left', num_turns=None):
            spiral_group = Group()
            if side == 'left':
                pillar_x = transformer_center[0] - frame_size/2 + frame_thickness/2
                if num_turns is None:
                    num_turns = num_coil_turns_left
            else:
                pillar_x = transformer_center[0] + frame_size/2 - frame_thickness/2
                if num_turns is None:
                    num_turns = num_coil_turns_right
            
            z_center = transformer_center[2]
            spiral_radius = (frame_thickness/2 + wire_tube_radius) * 1.4
            num_spiral_segments = 1000
            extension_length = 0.75
            
            y_bottom = coil_winding_start_y
            y_top = coil_winding_start_y + coil_winding_height
            total_height = y_top - y_bottom
            
            def get_spiral_point_local(t):
                y = y_bottom + t * total_height
                angle_offset = PI if side == 'left' else 0
                angle = angle_offset + num_turns * 2 * PI * t
                x = pillar_x + spiral_radius * np.cos(angle)
                z = z_center + spiral_radius * np.sin(angle)
                return np.array([x, y, z])
            
            overlap_factor = 1.2
            for i in range(num_spiral_segments):
                t = i / (num_spiral_segments - 1)
                if i < num_spiral_segments - 1:
                    t_next = (i + 1) / (num_spiral_segments - 1)
                    start_point = get_spiral_point_local(t)
                    end_point = get_spiral_point_local(t_next)
                    direction = end_point - start_point
                    length = np.linalg.norm(direction)
                    if length > 0:
                        direction = direction / length
                        extended_length = length * overlap_factor
                        segment = Cylinder(
                            radius=wire_tube_radius,
                            height=extended_length,
                            axis=direction,
                            color=wire_tube_color,
                            resolution=(16, 8)
                        )
                        segment.move_to(start_point + direction * extended_length/2)
                        segment.set_opacity(coil_opacity)
                        spiral_group.add(segment)
            
            # Add extensions
            top_extension_start = get_spiral_point_local(1.0)
            extension_dir_top = LEFT.copy() if side == 'left' else RIGHT.copy()
            top_extension_end = top_extension_start + extension_dir_top * extension_length
            top_extension = Cylinder(
                radius=wire_tube_radius,
                height=extension_length,
                axis=extension_dir_top,
                color=wire_tube_color,
                resolution=(16, 8)
            )
            top_extension.move_to((top_extension_start + top_extension_end) / 2)
            top_extension.set_opacity(coil_opacity)
            spiral_group.add(top_extension)
            
            bottom_extension_start = get_spiral_point_local(0.0)
            extension_dir_bottom = LEFT.copy() if side == 'left' else RIGHT.copy()
            bottom_extension_end = bottom_extension_start + extension_dir_bottom * extension_length
            bottom_extension = Cylinder(
                radius=wire_tube_radius,
                height=extension_length,
                axis=extension_dir_bottom,
                color=wire_tube_color,
                resolution=(16, 8)
            )
            bottom_extension.move_to((bottom_extension_start + bottom_extension_end) / 2)
            bottom_extension.set_opacity(coil_opacity)
            spiral_group.add(bottom_extension)
            
            return spiral_group
        
        primary_wire_tubes = create_spiral_wire('left')
        secondary_wire_tubes = create_spiral_wire('right')
        primary_wire_tubes.set_opacity(0)  # Hide wire coils, show only electrons
        secondary_wire_tubes.set_opacity(0)
        
        # Function to get point along spiral path
        def get_spiral_point(t, side='left'):
            if side == 'left':
                pillar_x = transformer_center[0] - frame_size/2 + frame_thickness/2
            else:
                pillar_x = transformer_center[0] + frame_size/2 - frame_thickness/2
            
            z_center = transformer_center[2]
            spiral_radius = (frame_thickness/2 + wire_tube_radius) * 1.4
            extension_length = 0.75
            y_bottom = coil_winding_start_y
            y_top = coil_winding_start_y + coil_winding_height
            
            if t < 0.1:
                extension_t = t / 0.1
                angle_offset = PI if side == 'left' else 0
                bottom_spiral_start = np.array([
                    pillar_x + spiral_radius * np.cos(angle_offset),
                    y_bottom,
                    z_center + spiral_radius * np.sin(angle_offset)
                ])
                extension_dir_bottom = LEFT.copy() if side == 'left' else RIGHT.copy()
                extension_end = bottom_spiral_start + extension_dir_bottom * extension_length
                return extension_end + (bottom_spiral_start - extension_end) * extension_t
            elif t > 0.9:
                extension_t = (t - 0.9) / 0.1
                angle_offset = PI if side == 'left' else 0
                num_turns = num_coil_turns_left if side == 'left' else num_coil_turns_right
                top_angle = angle_offset + num_turns * 2 * PI
                top_spiral_end = np.array([
                    pillar_x + spiral_radius * np.cos(top_angle),
                    y_top,
                    z_center + spiral_radius * np.sin(top_angle)
                ])
                extension_dir_top = LEFT.copy() if side == 'left' else RIGHT.copy()
                extension_end = top_spiral_end + extension_dir_top * extension_length
                return top_spiral_end + (extension_end - top_spiral_end) * extension_t
            else:
                spiral_t = (t - 0.1) / 0.8
                y = y_bottom + spiral_t * (y_top - y_bottom)
                angle_offset = PI if side == 'left' else 0
                num_turns = num_coil_turns_left if side == 'left' else num_coil_turns_right
                angle = angle_offset + num_turns * 2 * PI * spiral_t
                x = pillar_x + spiral_radius * np.cos(angle)
                z = z_center + spiral_radius * np.sin(angle)
                return np.array([x, y, z])
        
        # === SWITCH SETUP ===
        # Switch position: on the left coil's top extension wire
        left_top_extension_start = get_spiral_point(1.0, 'left')
        extension_dir_top = LEFT.copy()
        left_top_extension_end = left_top_extension_start + extension_dir_top * extension_length
        switch_position = left_top_extension_start + extension_dir_top * (extension_length * 0.5)
        
        # Switch components
        switch_terminal_radius = 0.05
        switch_node_radius = 0.08
        switch_lever_length = 0.3
        switch_lever_radius = 0.02
        
        # Switch terminals (two connection points)
        switch_top_terminal = Cylinder(radius=switch_terminal_radius, height=0.15, axis=UP)
        switch_top_terminal.move_to(switch_position + UP * 0.1)
        switch_top_terminal.set_color(copper_color)
        
        switch_bottom_terminal = Cylinder(radius=switch_terminal_radius, height=0.15, axis=UP)
        switch_bottom_terminal.move_to(switch_position + DOWN * 0.1)
        switch_bottom_terminal.set_color(copper_color)
        
        # Switch lever (can rotate to open/close)
        switch_is_closed = ValueTracker(0)  # 0 = open, 1 = closed
        
        switch_lever_center = switch_position
        switch_lever = Cylinder(radius=switch_lever_radius, height=switch_lever_length, axis=RIGHT)
        switch_lever.move_to(switch_lever_center)
        switch_lever.set_color(copper_color)
        
        # Initial rotation: open position (45 degrees)
        switch_lever.rotate(45 * DEGREES, axis=OUT, about_point=switch_lever_center)
        
        switch_group = Group(switch_top_terminal, switch_bottom_terminal, switch_lever)
        
        # === BATTERY SETUP ===
        # Battery position: below the switch
        battery_position = switch_position + DOWN * 1.5
        
        # Create battery symbol (from capacitor_copy.py pattern)
        battery_scale = 0.8
        battery_line1 = Line(
            start=np.array([-0.25 * battery_scale, -0.25 * battery_scale, 0]),
            end=np.array([0.25 * battery_scale, -0.25 * battery_scale, 0]),
            stroke_width=3,
            color=WHITE
        )
        battery_line2 = Line(
            start=np.array([-0.4 * battery_scale, -0.1 * battery_scale, 0]),
            end=np.array([0.4 * battery_scale, -0.1 * battery_scale, 0]),
            stroke_width=3,
            color=WHITE
        )
        battery_line3 = Line(
            start=np.array([-0.25 * battery_scale, 0.1 * battery_scale, 0]),
            end=np.array([0.25 * battery_scale, 0.1 * battery_scale, 0]),
            stroke_width=3,
            color=WHITE
        )
        battery_line4 = Line(
            start=np.array([-0.4 * battery_scale, 0.25 * battery_scale, 0]),
            end=np.array([0.4 * battery_scale, 0.25 * battery_scale, 0]),
            stroke_width=3,
            color=WHITE
        )
        battery_connecting_line = Line(
            start=np.array([0, -0.1 * battery_scale, 0]),
            end=np.array([0, 0.1 * battery_scale, 0]),
            stroke_width=2,
            color=WHITE
        )
        battery = VGroup(battery_line1, battery_line2, battery_line3, battery_line4, battery_connecting_line)
        battery.move_to(battery_position)
        battery.fix_in_frame()
        
        # === WIRE CONNECTIONS ===
        # Wire from switch bottom terminal down to battery top
        wire_switch_to_battery = Line3D(
            start=switch_bottom_terminal.get_center() + DOWN * 0.075,
            end=battery_position + UP * 0.3,
            color=copper_color,
            stroke_width=6
        )
        wire_switch_to_battery.fix_in_frame()
        
        # Wire from battery bottom down then right to connect to bottom of left coil
        left_bottom_extension_start = get_spiral_point(0.0, 'left')
        extension_dir_bottom = LEFT.copy()
        left_bottom_extension_end = left_bottom_extension_start + extension_dir_bottom * extension_length
        
        # Create path: battery bottom -> down -> right -> to coil bottom
        wire_down_length = 0.8
        wire_right_length = np.linalg.norm((battery_position + DOWN * 0.3 + RIGHT * wire_down_length) - left_bottom_extension_end)
        
        wire_battery_down = Line3D(
            start=battery_position + DOWN * 0.3,
            end=battery_position + DOWN * (0.3 + wire_down_length),
            color=copper_color,
            stroke_width=6
        )
        wire_battery_down.fix_in_frame()
        
        wire_battery_right = Line3D(
            start=battery_position + DOWN * (0.3 + wire_down_length),
            end=left_bottom_extension_end,
            color=copper_color,
            stroke_width=6
        )
        wire_battery_right.fix_in_frame()
        
        # Wire from switch top terminal left (continuing the top extension)
        wire_switch_left = Line3D(
            start=switch_top_terminal.get_center() + UP * 0.075,
            end=left_top_extension_end,
            color=copper_color,
            stroke_width=6
        )
        wire_switch_left.fix_in_frame()
        
        all_wires = Group(wire_switch_to_battery, wire_battery_down, wire_battery_right, wire_switch_left)
        
        # === ELECTRON PATH AROUND LOOP ===
        # Path: switch top -> left extension -> coil (t: 0.9 to 0.1) -> bottom extension -> battery -> switch bottom -> switch top
        # Total path length needs to be calculated
        num_electrons = 20
        electron_radius = 0.08
        
        primary_electrons = Group()
        primary_electron_positions = []
        primary_trails = Group()
        
        # Electron path parameterization
        # t = 0.0 to 0.1: switch top -> left extension start
        # t = 0.1 to 0.9: coil spiral
        # t = 0.9 to 1.0: bottom extension -> battery -> switch bottom -> switch top
        
        def get_electron_path_point(t):
            if t < 0.05:
                # Switch top to left extension start
                t_local = t / 0.05
                start = switch_top_terminal.get_center() + UP * 0.075
                end = left_top_extension_end
                return start + (end - start) * t_local
            elif t < 0.1:
                # Left extension
                t_local = (t - 0.05) / 0.05
                return get_spiral_point(0.9 + t_local * 0.1, 'left')
            elif t < 0.9:
                # Coil spiral (reverse direction: 0.9 -> 0.1)
                t_local = (t - 0.1) / 0.8
                coil_t = 0.9 - t_local * 0.8  # Reverse: 0.9 down to 0.1
                return get_spiral_point(coil_t, 'left')
            elif t < 0.95:
                # Bottom extension
                t_local = (t - 0.9) / 0.05
                return get_spiral_point(0.1 - t_local * 0.1, 'left')
            else:
                # Bottom extension end -> battery -> switch bottom -> switch top
                t_local = (t - 0.95) / 0.05
                if t_local < 0.33:
                    # To battery
                    t_seg = t_local / 0.33
                    start = left_bottom_extension_end
                    end = battery_position + DOWN * 0.3
                    return start + (end - start) * t_seg
                elif t_local < 0.67:
                    # Battery to switch bottom
                    t_seg = (t_local - 0.33) / 0.34
                    start = battery_position + DOWN * 0.3
                    end = switch_bottom_terminal.get_center() + DOWN * 0.075
                    return start + (end - start) * t_seg
                else:
                    # Switch bottom to switch top
                    t_seg = (t_local - 0.67) / 0.33
                    start = switch_bottom_terminal.get_center() + DOWN * 0.075
                    end = switch_top_terminal.get_center() + UP * 0.075
                    return start + (end - start) * t_seg
        
        buffer_zone = 0.02
        t_min = buffer_zone
        t_max = 1.0 - buffer_zone
        
        for i in range(num_electrons):
            if num_electrons > 1:
                t = t_min + (i / (num_electrons - 1)) * (t_max - t_min)
            else:
                t = 0.5
            
            electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=5.0)
            electron.move_to(get_electron_path_point(t))
            electron.apply_depth_test()
            primary_electrons.add(electron)
            primary_electron_positions.append({'t': t})
            
            trail = TracingTail(
                electron,
                time_traced=2.0,
                stroke_width=(0, 6),
                stroke_opacity=(0, 1),
                stroke_color=electron_color
            )
            trail.apply_depth_test()
            primary_trails.add(trail)
        
        # Time tracker and switch state
        circuit_time_tracker = ValueTracker(0)
        dc_speed = 0.15  # Speed of DC current flow
        
        # Electron updater (only moves when switch is closed)
        def update_primary_electrons(mob, dt):
            if switch_is_closed.get_value() == 0:
                return  # Switch open: no movement
            
            circuit_time_tracker.increment_value(dt)
            t = circuit_time_tracker.get_value()
            
            for i, electron in enumerate(mob):
                pos_info = primary_electron_positions[i]
                t_base = pos_info['t']
                t_current = (t_base + dc_speed * t) % 1.0
                t_current = np.clip(t_current, t_min, t_max)
                
                new_pos = get_electron_path_point(t_current)
                electron.move_to(new_pos)
        
        primary_electrons.add_updater(update_primary_electrons)
        
        # === RIGHT SIDE: SQUARE LOOP WITH METER ===
        # Square loop from one end of right coil to the other
        right_top_extension_start = get_spiral_point(1.0, 'right')
        extension_dir_top_right = RIGHT.copy()
        right_top_extension_end = right_top_extension_start + extension_dir_top_right * extension_length
        
        right_bottom_extension_start = get_spiral_point(0.0, 'right')
        extension_dir_bottom_right = RIGHT.copy()
        right_bottom_extension_end = right_bottom_extension_start + extension_dir_bottom_right * extension_length
        
        # Create square loop
        loop_size = 1.5
        loop_top_left = right_top_extension_end
        loop_top_right = loop_top_left + RIGHT * loop_size
        loop_bottom_right = loop_top_right + DOWN * loop_size
        loop_bottom_left = right_bottom_extension_end
        
        right_loop_top = Line3D(
            start=loop_top_left,
            end=loop_top_right,
            color=copper_color,
            stroke_width=6
        )
        right_loop_top.fix_in_frame()
        
        right_loop_right = Line3D(
            start=loop_top_right,
            end=loop_bottom_right,
            color=copper_color,
            stroke_width=6
        )
        right_loop_right.fix_in_frame()
        
        right_loop_bottom = Line3D(
            start=loop_bottom_right,
            end=loop_bottom_left,
            color=copper_color,
            stroke_width=6
        )
        right_loop_bottom.fix_in_frame()
        
        right_loop = Group(right_loop_top, right_loop_right, right_loop_bottom)
        
        # Meter rectangle in the middle of the loop
        meter_width = 0.8
        meter_height = 0.6
        meter_center = (loop_top_left + loop_bottom_right) / 2
        meter_rect = Rectangle(
            width=meter_width,
            height=meter_height,
            stroke_color=WHITE,
            stroke_width=3,
            fill_color=BLACK,
            fill_opacity=0.8
        )
        meter_rect.move_to(meter_center)
        meter_rect.fix_in_frame()
        
        meter_label = TexText("Meter", font_size=24, color=WHITE)
        meter_label.move_to(meter_center + UP * 0.15)
        meter_label.fix_in_frame()
        
        # Current measurer: color bar that oscillates left/right
        measurer_width = 0.6
        measurer_height = 0.15
        measurer_center = meter_center + DOWN * 0.1
        
        measurer_background = Rectangle(
            width=measurer_width,
            height=measurer_height,
            stroke_color=WHITE,
            stroke_width=2,
            fill_color=GREY_D,
            fill_opacity=0.5
        )
        measurer_background.move_to(measurer_center)
        measurer_background.fix_in_frame()
        
        # Color bar (oscillates from center)
        current_bar_width = 0.1
        current_bar_height = measurer_height * 0.8
        current_bar = Rectangle(
            width=current_bar_width,
            height=current_bar_height,
            fill_color=YELLOW,
            fill_opacity=1.0,
            stroke_width=0
        )
        current_bar.move_to(measurer_center)
        current_bar.fix_in_frame()
        
        # Current tracker for secondary coil
        secondary_current_tracker = ValueTracker(0.0)  # -1 to 1: negative = left, positive = right
        
        def update_current_bar(mob):
            current_value = secondary_current_tracker.get_value()
            # Clamp to -1 to 1
            current_value = np.clip(current_value, -1, 1)
            
            # Position bar: -1 = full left, 0 = center, 1 = full right
            max_offset = (measurer_width - current_bar_width) / 2
            x_offset = current_value * max_offset
            mob.move_to(measurer_center + RIGHT * x_offset)
            
            # Color: red for negative (left), green for positive (right)
            if current_value < 0:
                mob.set_fill(RED, opacity=1.0)
            elif current_value > 0:
                mob.set_fill(GREEN, opacity=1.0)
            else:
                mob.set_fill(YELLOW, opacity=1.0)
        
        current_bar.add_updater(update_current_bar)
        
        meter_group = Group(meter_rect, meter_label, measurer_background, current_bar)
        
        # === ANIMATION SEQUENCE ===
        # 1. Animate in the entire transformer
        self.play(
            *[DrawMeshThenFill3D(bar) for bar in iron_core],
            FadeIn(core_mesh),
            FadeIn(primary_wire_tubes),
            FadeIn(secondary_wire_tubes),
            FadeIn(primary_electrons),
            FadeIn(primary_trails),
            FadeIn(switch_group),
            FadeIn(battery),
            FadeIn(all_wires),
            FadeIn(right_loop),
            FadeIn(meter_group),
            run_time=2.0
        )
        self.wait(1.0)
        
        # 2. HazeAround components
        self.play(HazeAround(primary_wire_tubes, run_time=1.0))
        self.wait(0.3)
        self.play(HazeAround(secondary_wire_tubes, run_time=1.0))
        self.wait(0.3)
        self.play(HazeAround(iron_core, run_time=1.0))
        self.wait(0.3)
        self.play(HazeAround(battery, run_time=1.0))
        self.wait(0.3)
        # Generator rectangle (battery acts as generator)
        self.play(HazeAround(battery, haze_color=ORANGE, run_time=1.0))
        self.wait(1.0)
        
        # 3. Close switch and show DC current flowing
        self.play(
            Rotate(switch_lever, -45 * DEGREES, axis=OUT, about_point=switch_lever_center),
            switch_is_closed.animate.set_value(1),
            run_time=0.5
        )
        self.wait(0.1)  # Brief moment for switch to close
        
        # Start electron movement
        circuit_time_tracker.set_value(0)
        self.wait(0.5)
        
        # 4. Secondary coil current spike (brief, then disappear)
        # Spike happens when switch closes (current change)
        spike_amplitude = 0.8
        spike_duration = 0.3
        
        def spike_current_up():
            # Spike to positive (right)
            self.play(
                secondary_current_tracker.animate.set_value(spike_amplitude),
                run_time=spike_duration / 2
            )
            self.play(
                secondary_current_tracker.animate.set_value(0),
                run_time=spike_duration / 2
            )
        
        spike_current_up()
        
        # Continue showing DC current flowing
        self.wait(3.0)
        
        # 5. Open switch
        self.play(
            Rotate(switch_lever, 45 * DEGREES, axis=OUT, about_point=switch_lever_center),
            switch_is_closed.animate.set_value(0),
            run_time=0.5
        )
        self.wait(0.1)
        
        # 6. Secondary coil spike in opposite direction
        def spike_current_down():
            # Spike to negative (left)
            self.play(
                secondary_current_tracker.animate.set_value(-spike_amplitude),
                run_time=spike_duration / 2
            )
            self.play(
                secondary_current_tracker.animate.set_value(0),
                run_time=spike_duration / 2
            )
        
        spike_current_down()
        
        self.wait(2.0)
        
        # Fade out everything
        all_objects = list(self.mobjects)
        self.play(*[FadeOut(mob) for mob in all_objects], run_time=2.0)
        self.wait(0.5)

