from manimlib import *
import numpy as np
# from manimlib.mobject.three_dimensions import Cylinder, Prism, add_surface_grid

class Thumbnail2(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        
        # === EDISON AND TESLA IMAGES (LEFT SIDE) ===
        # Edison image (upper left)
        edison_image = ImageMobject("Thomas_Edison.jpg")
        edison_image.fix_in_frame()
        edison_image.set_height(3.75)
        edison_image.move_to(np.array([-5.25, 2, 0]))  # Swapped: now where DC graph was
        
        edison_caption = TexText("Thomas Edison", font_size=32, color=WHITE)
        edison_caption.fix_in_frame()
        edison_caption.next_to(edison_image, UP, buff=0.2)
        
        # Tesla image (lower left)
        tesla_image = ImageMobject("NikolaTesla.jpeg")
        tesla_image.fix_in_frame()
        tesla_image.set_height(3.75)
        tesla_image.move_to(np.array([-5.25, -2, 0]))  # Swapped: now where AC graph was
        
        tesla_caption = TexText("Nikola Tesla", font_size=32, color=WHITE)
        tesla_caption.fix_in_frame()
        tesla_caption.next_to(tesla_image, UP, buff=0.2)
        
        # === TRANSFORMER SETUP (RIGHT SIDE - LARGE) ===
        # Scale factor to make transformer larger
        transformer_scale = 1.25
        transformer_center = np.array([3.5, 0, 0])  # Right side of screen
        frame_size = 4.0 * transformer_scale
        frame_thickness = 1 * transformer_scale
        frame_depth = 1.0 * transformer_scale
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
        from manimlib.mobject.three_dimensions import add_surface_grid, SurfaceMesh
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
        copper_color = "#B87333"
        coil_winding_height = frame_size * 0.3
        coil_winding_start_y = transformer_center[1] - coil_winding_height/2
        coil_opacity = 0.5
        wire_tube_radius = 0.03 * transformer_scale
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
            extension_length = 0.75 * transformer_scale
            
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
            top_extension.move_to(top_extension_start + extension_dir_top * extension_length/2)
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
            bottom_extension.move_to(bottom_extension_start + extension_dir_bottom * extension_length/2)
            bottom_extension.set_opacity(coil_opacity)
            spiral_group.add(bottom_extension)
            
            return spiral_group
        
        primary_wire_tubes = create_spiral_wire('left', num_coil_turns_left)
        secondary_wire_tubes = create_spiral_wire('right', num_coil_turns_right)
        primary_wire_tubes.set_opacity(1.0)
        secondary_wire_tubes.set_opacity(1.0)
        
        # Function to get point along spiral path
        def get_spiral_point(t, side='left'):
            if side == 'left':
                pillar_x = transformer_center[0] - frame_size/2 + frame_thickness/2
                num_turns = num_coil_turns_left
                angle_offset = PI
            else:
                pillar_x = transformer_center[0] + frame_size/2 - frame_thickness/2
                num_turns = num_coil_turns_right
                angle_offset = 0
            
            z_center = transformer_center[2]
            spiral_radius = (frame_thickness/2 + wire_tube_radius) * 1.4
            extension_length = 0.75 * transformer_scale
            y_bottom = coil_winding_start_y
            y_top = coil_winding_start_y + coil_winding_height
            
            # Calculate coil bottom and top positions
            bottom_spiral_start = np.array([
                pillar_x + spiral_radius * np.cos(angle_offset),
                y_bottom,
                z_center + spiral_radius * np.sin(angle_offset)
            ])
            
            top_angle = angle_offset + num_turns * 2 * PI
            top_spiral_end = np.array([
                pillar_x + spiral_radius * np.cos(top_angle),
                y_top,
                z_center + spiral_radius * np.sin(top_angle)
            ])
            
            extension_dir_top = LEFT.copy() if side == 'left' else RIGHT.copy()
            extension_dir_bottom = LEFT.copy() if side == 'left' else RIGHT.copy()
            
            bottom_extension_end = bottom_spiral_start + extension_dir_bottom * extension_length
            top_extension_end = top_spiral_end + extension_dir_top * extension_length
            
            # Segment 1: Bottom extension end → Coil bottom (t=0.00-0.05)
            if t < 0.05:
                t_local = t / 0.05
                return bottom_extension_end + (bottom_spiral_start - bottom_extension_end) * t_local
            
            # Segment 2: Coil bottom → Coil top (t=0.05-0.95)
            elif t < 0.95:
                t_local = (t - 0.05) / 0.9
                spiral_t = t_local
                y = y_bottom + spiral_t * (y_top - y_bottom)
                angle = angle_offset + num_turns * 2 * PI * spiral_t
                x = pillar_x + spiral_radius * np.cos(angle)
                z = z_center + spiral_radius * np.sin(angle)
                return np.array([x, y, z])
            
            # Segment 3: Coil top → Top extension end (t=0.95-1.00)
            else:
                t_local = (t - 0.95) / 0.05
                return top_spiral_end + (top_extension_end - top_spiral_end) * t_local
        
        # Create electrons with trails
        num_electrons = 40
        electron_radius = 0.08 * transformer_scale
        electron_color = BLUE_C
        
        primary_electrons = Group()
        secondary_electrons = Group()
        primary_electron_positions = []
        secondary_electron_positions = []
        primary_trails = Group()
        secondary_trails = Group()
        
        buffer_zone = 0.001
        t_min = buffer_zone
        t_max = 1.0 - buffer_zone
        
        for i in range(num_electrons):
            if num_electrons > 1:
                t = t_min + (i / (num_electrons - 1)) * (t_max - t_min)
            else:
                t = 0.5
            
            # Primary coil electron
            electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=5.0)
            electron.move_to(get_spiral_point(t, 'left'))
            electron.apply_depth_test()
            primary_electrons.add(electron)
            primary_electron_positions.append({'t': t})
            
            trail = TracingTail(
                electron,
                time_traced=4.0,
                stroke_width=(0, 6),
                stroke_opacity=(0, 1),
                stroke_color=electron_color
            )
            trail.apply_depth_test()
            primary_trails.add(trail)
            
            # Secondary coil electron
            electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=5.0)
            electron.move_to(get_spiral_point(t, 'right'))
            electron.apply_depth_test()
            secondary_electrons.add(electron)
            secondary_electron_positions.append({'t': t})
            
            trail = TracingTail(
                electron,
                time_traced=4.0,
                stroke_width=(0, 6),
                stroke_opacity=(0, 1),
                stroke_color=electron_color
            )
            trail.apply_depth_test()
            secondary_trails.add(trail)
        
        # Time tracker and AC mode
        transformer_time_tracker = ValueTracker(0)
        omega_transformer = 4.0
        current_mode = ValueTracker(1)  # AC mode
        
        # AC updater for primary coil
        def update_primary_electrons_AC(mob, dt):
            transformer_time_tracker.increment_value(dt)
            t = transformer_time_tracker.get_value()
            charge_phase = -np.cos(omega_transformer * t)
            oscillation_amplitude = 0.03
            
            if not hasattr(update_primary_electrons_AC, '_redistributed'):
                update_primary_electrons_AC._redistributed = True
            
            for i, electron in enumerate(mob):
                pos_info = primary_electron_positions[i]
                t_base = pos_info['t']
                t_offset = oscillation_amplitude * charge_phase
                t_current = t_base + t_offset
                if t_current < t_min:
                    t_current = t_max - (t_min - t_current)
                elif t_current > t_max:
                    t_current = t_min + (t_current - t_max)
                
                new_pos = get_spiral_point(t_current, 'left')
                electron.move_to(new_pos)
        
        # AC updater for secondary coil
        def update_secondary_electrons_AC(mob, dt):
            transformer_time_tracker.increment_value(dt)
            t = transformer_time_tracker.get_value()
            charge_phase = -np.cos(omega_transformer * t)
            turns_ratio = num_coil_turns_left / num_coil_turns_right
            oscillation_amplitude = 0.03 * turns_ratio
            
            if not hasattr(update_secondary_electrons_AC, '_redistributed'):
                update_secondary_electrons_AC._redistributed = True
            
            for i, electron in enumerate(mob):
                pos_info = secondary_electron_positions[i]
                t_base = pos_info['t']
                t_offset = oscillation_amplitude * charge_phase
                t_current = t_base + t_offset
                if t_current < t_min:
                    t_current = t_max - (t_min - t_current)
                elif t_current > t_max:
                    t_current = t_min + (t_current - t_max)
                
                new_pos = get_spiral_point(t_current, 'right')
                electron.move_to(new_pos)
        
        primary_electrons.add_updater(update_primary_electrons_AC)
        secondary_electrons.add_updater(update_secondary_electrons_AC)
        
        # Create dark squares to cover gaps
        gap_color = '#111111'
        gap_depth = 0.3 * transformer_scale
        gap_width = 0.4 * transformer_scale
        extension_length_main = 0.75 * transformer_scale
        
        main_left_pillar_x = transformer_center[0] - frame_size/2 + frame_thickness/2
        main_left_gap_center = np.array([
            main_left_pillar_x - extension_length_main - gap_width/2 - 0.5 * transformer_scale,
            transformer_center[1],
            transformer_center[2] + gap_depth/2 + 0.1
        ])
        main_left_gap_cover = Prism(
            width=gap_width,
            height=coil_winding_height + 0.3 * transformer_scale,
            depth=gap_depth,
            color=gap_color
        )
        main_left_gap_cover.move_to(main_left_gap_center)
        main_left_gap_cover.set_opacity(1.0)
        main_left_gap_cover.set_shading(reflectiveness=0.0, gloss=0.0, shadow=0.0)
        
        main_right_pillar_x = transformer_center[0] + frame_size/2 - frame_thickness/2
        main_right_gap_center = np.array([
            main_right_pillar_x + extension_length_main + gap_width/2 + 0.5 * transformer_scale,
            transformer_center[1],
            transformer_center[2] + gap_depth/2 + 0.1
        ])
        main_right_gap_cover = Prism(
            width=gap_width,
            height=coil_winding_height + 0.3 * transformer_scale,
            depth=gap_depth,
            color=gap_color
        )
        main_right_gap_cover.move_to(main_right_gap_center)
        main_right_gap_cover.set_opacity(1.0)
        main_right_gap_cover.set_shading(reflectiveness=0.0, gloss=0.0, shadow=0.0)
        
        # === VOLTAGE GRAPHS (LEFT SIDE) ===
        # DC graph (upper left, swapped with Edison)
        graph_dc_center = np.array([-1.5, 2, 0])  # Swapped: now where Edison image was
        graph_width = 3.75  # Increased width
        graph_height = 3.75  # Match image height
        time_range = 12.0
        
        axes_dc = Axes(
            x_range=[0, time_range, 1],
            y_range=[-1.5, 1.5, 0.5],
            width=graph_width,
            height=graph_height,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        axes_dc.move_to(graph_dc_center)
        axes_dc.fix_in_frame()
        
        # AC graph (lower left, swapped with Tesla)
        graph_ac_center = np.array([-1.5, -2, 0])  # Swapped: now where Tesla image was
        axes_ac = Axes(
            x_range=[0, time_range, 1],
            y_range=[-1.5, 1.5, 0.5],
            width=graph_width,
            height=graph_height,
            axis_config={"color": WHITE, "stroke_width": 2, "include_tip": True, "include_ticks": False, "include_numbers": False}
        )
        axes_ac.move_to(graph_ac_center)
        axes_ac.fix_in_frame()
        
        # Voltage parameters
        V_dc = 0.5  # DC voltage level
        V_max_ac = 0.7  # AC voltage amplitude
        
        # DC voltage dot and trail
        origin_dc = axes_dc.coords_to_point(0, V_dc)
        voltage_dot_dc = GlowDot(radius=0.15, color=TEAL, glow_factor=3.0)
        voltage_dot_dc.move_to(origin_dc)
        voltage_dot_dc.fix_in_frame()
        voltage_trail_dc = TracingTail(
            voltage_dot_dc,
            time_traced=4.0,  # Long tail
            stroke_width=(0, 8),  # Thicker
            stroke_opacity=(0, 1.0),  # Brighter (full opacity)
            stroke_color=TEAL
        )
        voltage_trail_dc.fix_in_frame()
        
        # AC voltage dot and trail
        origin_ac = axes_ac.coords_to_point(0, 0)
        voltage_dot_ac = GlowDot(radius=0.15, color=TEAL, glow_factor=3.0)
        voltage_dot_ac.move_to(origin_ac)
        voltage_dot_ac.fix_in_frame()
        voltage_trail_ac = TracingTail(
            voltage_dot_ac,
            time_traced=4.0,  # Long tail
            stroke_width=(0, 8),  # Thicker
            stroke_opacity=(0, 1.0),  # Brighter (full opacity)
            stroke_color=TEAL
        )
        voltage_trail_ac.fix_in_frame()
        
        # Voltage start times
        voltage_start_time_dc = transformer_time_tracker.get_value()
        voltage_start_time_ac = transformer_time_tracker.get_value()
        
        # Track previous x positions for wrap-around detection
        previous_x_dc = [axes_dc.coords_to_point(0, 0)[0]]
        previous_x_ac = [axes_ac.coords_to_point(0, 0)[0]]
        
        # DC voltage dot updater (straight line)
        def update_voltage_dot_dc(mob, dt):
            t_current = transformer_time_tracker.get_value()
            t_elapsed = t_current - voltage_start_time_dc
            t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
            V = V_dc  # Constant DC voltage
            x = axes_dc.coords_to_point(t_graph, 0)[0]
            y = axes_dc.coords_to_point(0, V)[1]
            mob.move_to([x, y, 0])
        
        # AC voltage dot updater (sinusoidal)
        def update_voltage_dot_ac(mob, dt):
            t_current = transformer_time_tracker.get_value()
            t_elapsed = t_current - voltage_start_time_ac
            t_graph = t_elapsed % time_range if t_elapsed >= time_range else t_elapsed
            V = V_max_ac * np.sin(omega_transformer * t_current)
            x = axes_ac.coords_to_point(t_graph, 0)[0]
            y = axes_ac.coords_to_point(0, V)[1]
            mob.move_to([x, y, 0])
        
        # Wrap-around detection for trails
        def update_voltage_trail_dc_opacity(mob, dt):
            current_x = voltage_dot_dc.get_center()[0]
            prev_x = previous_x_dc[0]
            x_jump = prev_x - current_x
            if x_jump > graph_width / 2:
                if hasattr(mob, 'traced_points'):
                    mob.traced_points.clear()
                    mob.clear_points()
            previous_x_dc[0] = current_x
        
        def update_voltage_trail_ac_opacity(mob, dt):
            current_x = voltage_dot_ac.get_center()[0]
            prev_x = previous_x_ac[0]
            x_jump = prev_x - current_x
            if x_jump > graph_width / 2:
                if hasattr(mob, 'traced_points'):
                    mob.traced_points.clear()
                    mob.clear_points()
            previous_x_ac[0] = current_x
        
        voltage_dot_dc.add_updater(update_voltage_dot_dc)
        voltage_dot_ac.add_updater(update_voltage_dot_ac)
        voltage_trail_dc.add_updater(update_voltage_trail_dc_opacity)
        voltage_trail_ac.add_updater(update_voltage_trail_ac_opacity)
        
        # === ADD ALL MOBJECTS INSTANTANEOUSLY ===
        self.add(iron_core)
        self.add(core_mesh)
        # self.add(primary_wire_tubes)
        # self.add(secondary_wire_tubes)
        self.add(main_left_gap_cover)
        self.add(main_right_gap_cover)
        self.add(primary_trails)
        self.add(secondary_trails)
        self.add(primary_electrons)
        self.add(secondary_electrons)
        self.add(edison_image)
        # self.add(edison_caption)
        self.add(tesla_image)
        # self.add(tesla_caption)
        self.add(axes_dc)
        self.add(axes_ac)
        self.add(voltage_dot_dc)
        self.add(voltage_dot_ac)
        self.add(voltage_trail_dc)
        self.add(voltage_trail_ac)
        
        # === ANIMATE FOR 10 SECONDS ===
        self.wait(10.0)

