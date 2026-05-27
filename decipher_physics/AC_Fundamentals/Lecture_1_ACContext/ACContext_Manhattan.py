from manimlib import *
import numpy as np
from manimlib.animation.indication import HazeAround


class ACContext2NEW(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        
        # Color definitions
        vibrant_red = "#E63946"
        orange_color = "#FF8C42"
        
        self.wait(0.5)
        
        # === PART 1: TITLE AND MAP ===
        # Title "Manhattan, 1882" at top-left
        title = TexText("Manhattan, 1882", font_size=42, color=WHITE)
        title.fix_in_frame()
        title.move_to(np.array([-3.25, 3.5, 0]))
        self.play(FadeIn(title))
        self.wait(0.5)
        
        # Fade in map image
        map_image = ImageMobject("New_york_map_zoomed.png")
        map_image.set_height(7.0)  # Adjust size as needed
        map_image.move_to(np.array([-3.25, -0.25, 0]))  # Position below title, slightly left of center
        map_image.set_z_index(1)  # Lowest layer - map at the bottom
        
        # === CREATE GRIDS EARLY (will be faded in later) ===
        # Get actual map bounds from the image corners
        ul_corner = map_image.get_corner(UL)
        dr_corner = map_image.get_corner(DR)
        map_left = min(ul_corner[0], dr_corner[0])
        map_right = max(ul_corner[0], dr_corner[0])
        map_bottom = min(ul_corner[1], dr_corner[1])
        map_top = max(ul_corner[1], dr_corner[1])
        
        # Dense grid spacing for glowdots (increased density)
        glowdot_grid_spacing = 0.055  # Very dense grid of glowdots (was 0.1)
        
        # Helper function to check if a position is on land (light pixel) or water (dark pixel)
        # Use PIL image directly for more reliable coordinate mapping
        def is_land_position(pos):
            """Check if a position in manim coordinates is on land (light) or water (dark)"""
            try:
                # Get image bounds from the ImageMobject
                # Get corners in world coordinates
                ul_corner = map_image.get_corner(UL)
                dr_corner = map_image.get_corner(DR)
                
                # Map world coordinates to image coordinates (0-1 range)
                x0, y0 = ul_corner[0], ul_corner[1]
                x1, y1 = dr_corner[0], dr_corner[1]
                
                # Check if position is within image bounds
                if not (x0 <= pos[0] <= x1) or not (y1 <= pos[1] <= y0):  # Note: y is inverted
                    return False
                
                # Convert to image coordinate space (0-1)
                x_alpha = (pos[0] - x0) / (x1 - x0) if (x1 - x0) != 0 else 0
                y_alpha = (pos[1] - y1) / (y0 - y1) if (y0 - y1) != 0 else 0  # Inverted y
                
                # Clamp to [0, 1]
                x_alpha = np.clip(x_alpha, 0, 1)
                y_alpha = np.clip(y_alpha, 0, 1)
                
                # Get pixel coordinates
                pw, ph = map_image.image.size
                pixel_x = int((pw - 1) * x_alpha)
                pixel_y = int((ph - 1) * (1 - y_alpha))  # PIL has origin at top-left
                
                # Get pixel color
                pixel = map_image.image.getpixel((pixel_x, pixel_y))
                
                # Handle different image modes: grayscale (int), RGB (tuple), RGBA (tuple)
                if isinstance(pixel, int):
                    # Grayscale image - pixel is a single integer
                    rgb = np.array([pixel, pixel, pixel]) / 255.0
                elif isinstance(pixel, tuple):
                    # RGB or RGBA image - pixel is a tuple
                    if len(pixel) >= 3:
                        rgb = np.array(pixel[:3]) / 255.0
                    else:
                        rgb = np.array([pixel[0], pixel[0], pixel[0]]) / 255.0
                else:
                    # Fallback
                    rgb = np.array([0, 0, 0]) / 255.0
                
                # For grayscale, check average brightness
                # Water is dark (low values), land is light (high values)
                brightness = np.mean(rgb)
                # Threshold: values above 0.3 are considered land (white/grey)
                # Values below 0.3 are water (dark black)
                return brightness > 0.3
            except Exception as e:
                # If position is outside image bounds or any error, assume it's not land
                return False
        
        # Pearl Street position (needed for grid alignment and radius calculation)
        pearl_street_pos = np.array([-5.15, -1.25, 0])  # Just left of center
        
        # Create full grid of glowdots covering all land areas
        all_glowdots = Group()
        glowdots_near_power_station = Group()  # Within radius of first power station
        glowdots_far_from_power_station = Group()  # Rest of the glowdots
        
        # Radius around power station for initial fade-in
        power_station_radius = 1.2  # Adjust as needed
        
        # Create dense grid of glowdots
        x_positions = np.arange(map_left, map_right, glowdot_grid_spacing)
        y_positions = np.arange(map_bottom, map_top, glowdot_grid_spacing)
        
        for x in x_positions:
            for y in y_positions:
                position = np.array([x, y, 0])
                
                # Only create glowdot if position is on land (not water)
                if not is_land_position(position):
                    continue
                
                # Create glowdot
                glowdot = GlowDot(radius=0.125, color=YELLOW, glow_factor=2.5)
                glowdot.fix_in_frame()
                glowdot.move_to(position)
                glowdot.set_z_index(5)  # Middle layer - glowdots between map and squares
                all_glowdots.add(glowdot)
                
                # Check distance from power station
                distance = np.linalg.norm(position[:2] - pearl_street_pos[:2])
                if distance <= power_station_radius:
                    glowdots_near_power_station.add(glowdot)
                else:
                    glowdots_far_from_power_station.add(glowdot)
        
        # Add all glowdots to the scene (they start invisible with opacity=0)
        all_glowdots.set_z_index(10)
        
        # Create grid of power stations
        measureline_length = 0.5  # Will be defined later, but needed here
        grid_spacing = measureline_length
        
        # Calculate grid positions aligned with pearl_street_pos
        grid_offset_x = (pearl_street_pos[0] - map_left) % grid_spacing
        grid_offset_y = (pearl_street_pos[1] - map_bottom) % grid_spacing
        
        power_stations_grid = Group()
        
        x_station_positions = np.arange(map_left + grid_offset_x, map_right, grid_spacing)
        y_station_positions = np.arange(map_bottom + grid_offset_y, map_top, grid_spacing)
        
        for x in x_station_positions:
            for y in y_station_positions:
                position = np.array([x, y, 0])
                
                # Only create power station if position is on land (not water)
                if not is_land_position(position):
                    continue
                
                # Create tiny white square
                station = Square(side_length=0.15, fill_color=WHITE, fill_opacity=1.0, stroke_width=0.4,stroke_color=BLACK)
                station.fix_in_frame()
                station.move_to(position)
                station.set_z_index(12)  # Highest layer - squares on top
                power_stations_grid.add(station)
        
        # Add power stations grid to the scene
        power_stations_grid.set_z_index(12)  # Match individual station z-index
        
        # === PART 2: PEARL STREET POWER STATION ===
        # Note: pearl_street_pos was already defined above in grid creation
        power_station_square = Square(side_length=0.15, fill_color=WHITE, fill_opacity=1.0, stroke_width=0.4,stroke_color=BLACK)
        power_station_square.move_to(pearl_street_pos)
        power_station_square.set_z_index(10)  # Highest layer - squares on top

        
        # Cluster of glowdots from all_glowdots within radius 0.7 of power station
        initial_radius = 0.7
        glowdots_cluster = Group()
        for glowdot in all_glowdots:
            glowdot_pos = glowdot.get_center()
            distance = np.linalg.norm(glowdot_pos[:2] - pearl_street_pos[:2])
            if distance <= initial_radius:
                glowdots_cluster.add(glowdot)
        
        glowdots_cluster.set_z_index(12)
        
        
        # === PART 3: THOMAS EDISON ===
        # Edison image on right side
        edison_image = ImageMobject("Thomas_Edison.jpg")
        edison_image.fix_in_frame()
        edison_image.set_height(3)
        edison_image.move_to(np.array([2.5, 1.75, 0]))
        
        # Edison caption
        edison_caption = TexText("Thomas Edison", font_size=32, color=WHITE)
        edison_caption.fix_in_frame()
        edison_caption.next_to(edison_image, UP, buff=0.2)
        self.play(FadeIn(map_image))
        self.wait(0.5)
        self.play(FadeIn(edison_image), FadeIn(edison_caption))
        self.wait(1.0)
        self.play(FadeIn(power_station_square))
        self.wait(0.3)
        self.play(FadeIn(glowdots_cluster))
        self.wait(2)
        
        # === PART 4: ONE-MILE MEASURELINE WITH UPDATER ANIMATION ===
        # Measureline from white square, going upwards and slightly right, length ~1 in manim units
        initial_measureline_length = 0.7
        measureline_angle = 0.7  # Slightly right of straight up
        
        # Create initial measureline
        initial_measureline_end = pearl_street_pos + np.array([
            initial_measureline_length * np.sin(measureline_angle),
            initial_measureline_length * np.cos(measureline_angle),
            0
        ])
        measureline = MeasureLine(
            start=pearl_street_pos,
            end=initial_measureline_end,
            tick_height=0.15,
            color=WHITE
        )
        measureline.set_z_index(15)
        
        # Create "1 mile" label
        measureline_label = TexText(r"1 mile", font_size=24, color=WHITE)
        measureline_label.fix_in_frame()
        measureline_label.set_z_index(15)
        measureline_label.next_to(measureline, RIGHT, buff=0.1)
        
        # Fade in measureline and label
        self.play(DrawBorderThenFill(measureline), FadeIn(measureline_label))
        self.wait(0.5)
        
        # Create ValueTracker for measureline length (1.0 = initial, 2.0 = doubled)
        measureline_scale_tracker = ValueTracker(1.0)
        
        # Updater for measureline - scales length based on tracker
        def update_measureline(mob):
            scale = measureline_scale_tracker.get_value()
            current_length = initial_measureline_length * scale
            new_end = pearl_street_pos + np.array([
                current_length * np.sin(measureline_angle),
                current_length * np.cos(measureline_angle),
                0
            ])
            new_measureline = MeasureLine(
                start=pearl_street_pos,
                end=new_end,
                tick_height=0.15,
                color=WHITE
            )
            new_measureline.set_z_index(15)
            mob.become(new_measureline)
        
        # Updater for label - updates text based on tracker
        def update_measureline_label(mob):
            scale = measureline_scale_tracker.get_value()
            miles = scale  # 1.0 -> "1.0 mile", 2.0 -> "2.0 miles"
            if abs(miles - 1.0) < 0.01:  # Close to 1.0
                text = r"1.0 mile"
            else:
                text = f"{miles:.1f} miles"
            new_label = TexText(text, font_size=24, color=WHITE)
            new_label.fix_in_frame()
            new_label.set_z_index(15)
            new_label.next_to(measureline, RIGHT, buff=0.1)
            mob.become(new_label)
        
        measureline.add_updater(update_measureline)
        measureline_label.add_updater(update_measureline_label)
        
        # === PART 5: ORANGE/RED CIRCULAR HAZE WITH MEASURELINE GROWTH ===
        # Function to create haze layers based on current measureline length
        def create_haze_layers(length):
            haze_outer_radius = length * 2  # Extend beyond measureline
            inner_radius = length  # Start from measureline radius (transparent inside)
            new_haze_layers = VGroup()
            
            for i in range(40):
                t = i / 39  # 0 to 1
                outer_radius = inner_radius + t * (haze_outer_radius - inner_radius)
                opacity = 0.1 * (t ** 2)
                
                if t < 0.5:
                    color = interpolate_color(orange_color, orange_color, t * 2)
                else:
                    color = interpolate_color(orange_color, vibrant_red, (t - 0.5) * 2)
                
                haze_layer = Annulus(
                    inner_radius=inner_radius,
                    outer_radius=outer_radius,
                    fill_color=color,
                    fill_opacity=opacity,
                    stroke_width=0
                )
                haze_layer.move_to(pearl_street_pos)
                haze_layer.set_z_index(10)
                new_haze_layers.add(haze_layer)
            
            return new_haze_layers
        
        # Create initial haze (invisible, will fade in)
        haze_layers = create_haze_layers(initial_measureline_length)
        haze_layers.set_z_index(10)
        self.add(haze_layers)
        
        # Animate: grow measureline to 2x, fade in haze simultaneously
        self.play(
            measureline_scale_tracker.animate.set_value(2.0),
            FadeIn(haze_layers),
            run_time=2.0
        )
        self.wait(1.0)
        
        # Reverse animation: shrink measureline back, fade out haze
        self.play(
            measureline_scale_tracker.animate.set_value(1.0),
            FadeOut(haze_layers),
            run_time=2.0
        )
        
        # Remove updaters
        measureline.clear_updaters()
        measureline_label.clear_updaters()
        
        self.wait(0.5)

        measureline_copy = measureline.copy()
        measureline_label_copy = measureline_label.copy()
        self.remove(measureline,measureline_label)
        
        # Fade out square, glowdots cluster, measureline, and label
        self.play(
            FadeOut(power_station_square),
            FadeOut(glowdots_cluster),
            FadeOut(measureline_copy),
            FadeOut(measureline_label_copy),
            run_time=1.0
        )
        self.wait(0.5)
        
        # === PART 6: HAZE AROUND EDISON ===
        self.play(HazeAround(edison_image), HazeAround(edison_caption))
        self.wait(0.5)
        
        # === PART 7: FADE IN GRIDS (created earlier) ===
        # Phase 1: Fade in power stations grid (entire grid)
        self.play(FadeIn(power_stations_grid))
        self.wait(0.5)
        
        # Phase 2: Fade in entire glowdots grid (all glowdots at once)
        self.play(FadeIn(all_glowdots))
        self.wait(1.0)
        
        # Fade out glowdots after pause
        self.play(FadeOut(all_glowdots))
        self.wait(0.5)
        
        # === PART 8: NIKOLA TESLA ===
        # Tesla image on lower right, below Edison's quote
        tesla_image = ImageMobject("NikolaTesla.jpeg")
        tesla_image.fix_in_frame()
        tesla_image.set_height(3)
        tesla_image.move_to(np.array([5.5, 1.75, 0]))  # Below Edison's quote
        
        # Tesla caption
        tesla_caption = TexText("Nikola Tesla", font_size=32, color=WHITE)
        tesla_caption.fix_in_frame()
        tesla_caption.next_to(tesla_image, UP, buff=0.2)
        self.play(*[FadeOut(mob) for mob in self.mobjects],FadeIn(tesla_image), FadeIn(tesla_caption))
        self.wait(0.3)
        
        # === PART 9: WIRE CIRCUIT WITH ELECTRONS ===
        # Position in lower right corner
        circuit_center = np.array([4.5, -2.5, 0])
        wire_length = 2.0
        wire_spacing = 0.4
        wire_y_top = circuit_center[1] + wire_spacing/2
        wire_y_bottom = circuit_center[1] - wire_spacing/2
        wire_x_left = circuit_center[0] - wire_length/2
        wire_x_right = circuit_center[0] + wire_length/2
        
        # Create two parallel wires (practically invisible)
        top_wire = Line(
            start=np.array([wire_x_left, wire_y_top, 0]),
            end=np.array([wire_x_right, wire_y_top, 0]),
            stroke_color=WHITE,
            stroke_width=1,
            stroke_opacity=0.05  # Practically invisible
        )
        top_wire.fix_in_frame()
        
        bottom_wire = Line(
            start=np.array([wire_x_right, wire_y_bottom, 0]),
            end=np.array([wire_x_left, wire_y_bottom, 0]),
            stroke_color=WHITE,
            stroke_width=1,
            stroke_opacity=0.05  # Practically invisible
        )
        bottom_wire.fix_in_frame()
        
        # Create connecting wires (vertical connections)
        left_connector = Line(
            start=np.array([wire_x_left, wire_y_top, 0]),
            end=np.array([wire_x_left, wire_y_bottom, 0]),
            stroke_color=WHITE,
            stroke_width=1,
            stroke_opacity=0.05
        )
        left_connector.fix_in_frame()
        
        right_connector = Line(
            start=np.array([wire_x_right, wire_y_top, 0]),
            end=np.array([wire_x_right, wire_y_bottom, 0]),
            stroke_color=WHITE,
            stroke_width=1,
            stroke_opacity=0.05
        )
        right_connector.fix_in_frame()
        
        # Create electrons and trails
        num_electrons = 15
        electron_radius = 0.08
        electron_color = YELLOW
        wire_electrons = Group()
        wire_trails = Group()
        electron_positions = []
        
        # Function to get position along the loop (clockwise)
        # t goes from 0 to 1: 0-0.25 = top wire left->right, 0.25-0.5 = right connector, 0.5-0.75 = bottom wire right->left, 0.75-1 = left connector
        def get_loop_position(t):
            t = t % 1.0
            if t < 0.25:  # Top wire: left to right
                t_local = t / 0.25
                x = wire_x_left + t_local * (wire_x_right - wire_x_left)
                y = wire_y_top
            elif t < 0.5:  # Right connector: top to bottom
                t_local = (t - 0.25) / 0.25
                x = wire_x_right
                y = wire_y_top - t_local * (wire_y_top - wire_y_bottom)
            elif t < 0.75:  # Bottom wire: right to left
                t_local = (t - 0.5) / 0.25
                x = wire_x_right - t_local * (wire_x_right - wire_x_left)
                y = wire_y_bottom
            else:  # Left connector: bottom to top
                t_local = (t - 0.75) / 0.25
                x = wire_x_left
                y = wire_y_bottom + t_local * (wire_y_top - wire_y_bottom)
            return np.array([x, y, 0])
        
        # Create electrons distributed along the loop
        for i in range(num_electrons):
            t_base = i / num_electrons
            electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=5.0)
            electron.move_to(get_loop_position(t_base))
            electron.fix_in_frame()
            wire_electrons.add(electron)
            electron_positions.append({'t': t_base})
            
            trail = TracingTail(
                electron,
                time_traced=1.5,
                stroke_width=(0, 4),
                stroke_opacity=(0, 0.8),
                stroke_color=electron_color
            )
            trail.fix_in_frame()
            wire_trails.add(trail)
        
        # Time tracker for electron movement
        wire_time_tracker = ValueTracker(0)
        dc_speed = 0.3  # Speed of electron flow
        
        # Updater for electrons (DC flow)
        def update_wire_electrons(mob, dt):
            wire_time_tracker.increment_value(dt)
            t = wire_time_tracker.get_value()
            
            for i, electron in enumerate(mob):
                pos_info = electron_positions[i]
                t_base = pos_info['t']
                t_current = (t_base + dc_speed * t) % 1.0
                new_pos = get_loop_position(t_current)
                electron.move_to(new_pos)
        
        wire_electrons.add_updater(update_wire_electrons)
        
        # Generator rectangle on the left
        generator_rect = Rectangle(
            width=1.2,
            height=0.8,
            fill_color=GREY_D,
            fill_opacity=0.8,
            stroke_color=WHITE,
            stroke_width=2
        )
        generator_rect.move_to(np.array([wire_x_left - 0.8, circuit_center[1], 0]))
        generator_rect.fix_in_frame()
        
        generator_text = TexText("Generator", font_size=24, color=WHITE)
        generator_text.fix_in_frame()
        generator_text.move_to(generator_rect.get_center())
        
        # Lightbulb on the right
        lightbulb_radius = 0.25
        lightbulb_circle = Circle(
            radius=lightbulb_radius,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        )
        lightbulb_cross_1 = Line(
            start=np.array([-0.18, -0.18, 0]),
            end=np.array([0.18, 0.18, 0]),
            stroke_width=3,
            color=WHITE
        )
        lightbulb_cross_2 = Line(
            start=np.array([-0.18, 0.18, 0]),
            end=np.array([0.18, -0.18, 0]),
            stroke_width=3,
            color=WHITE
        )
        lightbulb = VGroup(lightbulb_circle, lightbulb_cross_1, lightbulb_cross_2)
        lightbulb.move_to(np.array([wire_x_right + 0.6, circuit_center[1], 0]))
        lightbulb.fix_in_frame()
        
        # Yellow glow for lightbulb (annulus)
        lightbulb_glow = Annulus(
            inner_radius=lightbulb_radius,
            outer_radius=lightbulb_radius + 0.3,
            fill_color=YELLOW,
            fill_opacity=0.4,
            stroke_width=0
        )
        lightbulb_glow.move_to(lightbulb.get_center())
        lightbulb_glow.fix_in_frame()
        
        # P = I^2R equation above the circuit
        power_eq = Tex(r"P = I^2 R", font_size=36, color=WHITE,
            t2c={
                "P": GREEN,
                "I": RED_A,
                "R": PURPLE,
            })
        power_eq.fix_in_frame()
        power_eq.move_to(np.array([circuit_center[0], circuit_center[1] + 1.2, 0]))
        
        # Fade in wires, electrons, generator, lightbulb, and equation
        self.play(
            FadeIn(top_wire),
            FadeIn(bottom_wire),
            FadeIn(left_connector),
            FadeIn(right_connector),
            FadeIn(wire_electrons),
            FadeIn(generator_rect),
            FadeIn(generator_text),
            DrawBorderThenFill(lightbulb),
            FadeIn(lightbulb_glow),
            run_time=1.5
        )
        
        # Add trails
        self.add(wire_trails)
        
        # Fade in equation by letter
        self.play(FadeInByLetter(power_eq), run_time=2.0)
        self.wait(2.0)
        
        # Wire becomes red hot and lightbulb glow disappears
        red_hot_color = "#FF4500"  # Orange-red color
        self.play(
            top_wire.animate.set_stroke(color=red_hot_color, opacity=0.8),
            bottom_wire.animate.set_stroke(color=red_hot_color, opacity=0.8),
            left_connector.animate.set_stroke(color=red_hot_color, opacity=0.8),
            right_connector.animate.set_stroke(color=red_hot_color, opacity=0.8),
            FadeOut(lightbulb_glow),
            run_time=2.0
        )
        self.wait(1.5)
        
        # Write R ~ 3 Ω below the wire animation
        resistance_text = Tex(r"R \sim 3 \Omega", font_size=32, color=WHITE)
        resistance_text.fix_in_frame()
        resistance_text.move_to(np.array([circuit_center[0], circuit_center[1] - 0.8, 0]))
        self.play(FadeInByLetter(resistance_text), run_time=1.5)
        self.wait(1.0)

