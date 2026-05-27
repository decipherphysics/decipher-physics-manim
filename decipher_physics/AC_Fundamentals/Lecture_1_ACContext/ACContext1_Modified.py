from manimlib import *
import numpy as np
import math
from manimlib.mobject.three_dimensions import Arrow3D, Cylinder, Line3D, SurfaceMesh, add_surface_grid


def create_haze_around_mobject(
    mobject,
    haze_color=YELLOW,
    haze_radius=0.5,
    num_layers=20,
    max_opacity=0.3,
    center=None
):
    """
    Create a haze/glow effect around the edges of any mobject.
    Creates concentric outlines that extend outward from the mobject's boundary.
    
    Parameters:
    -----------
    mobject : Mobject
        The mobject to create haze around
    haze_color : ManimColor, default=YELLOW
        Color of the haze
    haze_radius : float, default=0.5
        Distance the haze extends outward from the mobject (in Manim units)
    num_layers : int, default=20
        Number of layers in the haze (more = smoother but slower)
    max_opacity : float, default=0.3
        Maximum opacity of the haze (0-1)
    center : Vect3, optional
        Center point for the haze. If None, uses mobject.get_center()
    
    Returns:
    --------
    Group
        A group of haze layers that can be added to the scene
    """
    if center is None:
        center = mobject.get_center()
    
    # Get mobject dimensions
    width = mobject.get_width()
    height = mobject.get_height()
    max_dim = max(width, height, 0.1)  # Avoid division by zero
    
    # Calculate scale factors for haze layers
    # Each layer extends outward by a fraction of haze_radius
    base_scale = 1.0
    max_scale = 1.0 + (2 * haze_radius / max_dim)
    
    # Use Group instead of VGroup to support Groups containing ImageMobjects
    haze_layers = Group()
    
    # Check if mobject is a VMobject (has stroke/fill capabilities)
    from manimlib.mobject.types.vectorized_mobject import VMobject
    is_vmobject = isinstance(mobject, VMobject)
    
    for i in range(num_layers):
        t = i / (num_layers - 1) if num_layers > 1 else 0  # 0 to 1
        
        # Scale factor: increases from base_scale to max_scale
        scale_factor = base_scale + t * (max_scale - base_scale)
        
        # Opacity: starts at max_opacity near the mobject, fades to 0 at outer edge
        # Use exponential decay for smooth fade
        opacity = max_opacity * (1 - t) ** 2  # Quadratic decay
        
        if is_vmobject:
            # For VMobjects: create stroke-only outline
            haze_layer = mobject.copy()
            haze_layer.scale(scale_factor, about_point=center)
            # Make it stroke-only (no fill)
            haze_layer.set_fill(opacity=0, recurse=True)
            haze_layer.set_stroke(
                color=haze_color,
                width=2.0,  # Thick stroke for visibility
                opacity=opacity,
                recurse=True
            )
        else:
            # For Groups/Images: create a Rectangle outline around bounding box
            # Get bounding box corners
            corners = mobject.get_corner(UL), mobject.get_corner(UR), \
                     mobject.get_corner(DL), mobject.get_corner(DR)
            # Calculate expanded bounding box
            expanded_width = width * scale_factor
            expanded_height = height * scale_factor
            haze_layer = Rectangle(
                width=expanded_width,
                height=expanded_height,
                stroke_color=haze_color,
                stroke_width=2.0,
                stroke_opacity=opacity,
                fill_opacity=0
            )
            haze_layer.move_to(center)
        
        # Ensure it's behind the original mobject
        original_z = mobject.z_index if hasattr(mobject, 'z_index') else 0
        haze_layer.set_z_index(original_z - 1 - i)
        
        # Preserve fix_in_frame if original has it
        if hasattr(mobject, 'is_fixed_in_frame') and mobject.is_fixed_in_frame:
            haze_layer.fix_in_frame()
        
        haze_layers.add(haze_layer)
    
    return haze_layers


class HazeAround(Succession):
    """
    Animation that fades in a yellow haze around a mobject, then fades it out.
    Similar to FlashAround but uses a haze/glow effect instead of a flash.
    
    Parameters:
    -----------
    mobject : Mobject
        The mobject to create haze around
    haze_color : ManimColor, default=YELLOW
        Color of the haze
    haze_radius : float, default=0.5
        Distance the haze extends outward from the mobject (in Manim units)
    num_layers : int, default=20
        Number of layers in the haze (more = smoother but slower)
    max_opacity : float, default=0.3
        Maximum opacity of the haze (0-1)
    run_time : float, default=1.0
        Total duration of the animation (fade in + fade out)
    fade_in_ratio : float, default=0.5
        Ratio of run_time spent fading in (0-1). Rest is spent fading out.
    remover : bool, default=True
        Whether to remove the haze from the scene after animation
    **kwargs
        Additional arguments passed to Succession
    """
    def __init__(
        self,
        mobject,
        haze_color=YELLOW,
        haze_radius=0.5,
        num_layers=20,
        max_opacity=0.3,
        run_time=1.0,
        fade_in_ratio=0.5,
        remover=True,
        **kwargs
    ):
        # Create the haze layers
        self.haze = create_haze_around_mobject(
            mobject,
            haze_color=haze_color,
            haze_radius=haze_radius,
            num_layers=num_layers,
            max_opacity=max_opacity
        )
        
        # Calculate individual animation times
        fade_in_time = run_time * fade_in_ratio
        fade_out_time = run_time * (1 - fade_in_ratio)
        
        # Create the succession of fade in then fade out
        super().__init__(
            FadeIn(self.haze, run_time=fade_in_time),
            FadeOut(self.haze, run_time=fade_out_time),
            remover=remover,
            **kwargs
        )


class ACContext1(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        
        # Color definitions
        vibrant_red = "#E63946"
        orange_color = "#FF8C42"
        
        # === PART 1: TITLE AND MAP ===
        # Title "Manhattan, 1882" at top-left
        title = TexText("Manhattan, 1882", font_size=42, color=WHITE)
        title.fix_in_frame()
        title.move_to(np.array([-3.25, 3.5, 0]))
        self.play(FadeIn(title))
        self.wait(0.5)
        
        # Fade in map image
        map_image = ImageMobject("New_york_map_zoomed.png")
        # map_image.fix_in_frame()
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
        # power_station_square.fix_in_frame()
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
            miles = scale  # 1.0 -> "1 mile", 2.0 -> "2 miles"
            if miles == 1.0:
                text = r"1 mile"
            else:
                text = f"{int(miles)} miles"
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
        haze_layers.set_opacity(0, recurse=True)
        self.add(haze_layers)
        
        # # Updater for haze layers - recreates them when measureline scales
        # def update_haze_layers(mob):
        #     scale = measureline_scale_tracker.get_value()
        #     current_length = initial_measureline_length * scale
        #     new_haze = create_haze_layers(current_length)
        #     new_haze.set_z_index(10)
        #     # Preserve opacity
        #     opacity = mob.get_opacity() if hasattr(mob, 'get_opacity') else 0
        #     new_haze.set_opacity(opacity, recurse=True)
        #     mob.become(new_haze)
        
        # haze_layers.add_updater(update_haze_layers)
        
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
        haze_layers.clear_updaters()
        
        # Remove haze from scene
        self.remove(haze_layers)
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
        self.play(FadeIn(tesla_image), FadeIn(tesla_caption))
        self.wait(0.3)
        
        # Tesla's quote
        tesla_quote = TexText(r"``Lets try reversing the \\ current direction hundreds \\ of times a second'' ", font_size=28, color=WHITE)
        tesla_quote.fix_in_frame()
        tesla_quote.next_to(tesla_image, DOWN, buff=0.3)
        # self.play(FadeInByLetter(tesla_quote))
        self.wait(0.5)
        
        # === PART 9: EDISON'S REACTION ===
        # Create Edison's quote (not shown, but needed for positioning)
        edison_quote = TexText(r" ``Build a power station \\ every mile'' ", font_size=28, color=WHITE)
        edison_quote.fix_in_frame()
        edison_quote.next_to(edison_image, DOWN, buff=0.3)
        
        # Transform Edison's quote to "That's insane"
        edison_reaction = TexText(r"``That's insane''", font_size=28, color=WHITE)
        edison_reaction.fix_in_frame()
        edison_reaction.move_to(edison_quote.get_center())
        # self.play(ReplacementTransform(edison_quote, edison_reaction))
        self.wait(3.0)  # Long pause
        
        # === PART 10: FINAL TEXT SEQUENCE (REORDERED) ===
        # First, fade out Tesla and Edison images, quotes, and USA text
        # self.play(
        #     # FadeOut(tesla_image),
        #     # FadeOut(tesla_caption),
        #     FadeOut(tesla_quote),
        #     # FadeOut(edison_image),
        #     # FadeOut(edison_caption),
        #     FadeOut(edison_reaction),
        #     FadeOut(usa_text),
        #     run_time=1.0
        # )
        self.wait(0.5)
        
        # REORDERED: "How AC electricity came to be" fades in first at the bottom
        final_text_bottom = TexText("How AC electricity came to be", font_size=32, color=WHITE)
        final_text_bottom.fix_in_frame()
        final_text_bottom.move_to(np.array([4, -3.75, 0]))
        self.play(FadeInByLetter(final_text_bottom))
        self.play(FlashAround(final_text_bottom),run_time=1)
        self.wait(0.5)
        
        # Then "How to electrically power the human race" fades in
        final_text_top = TexText("How to power the human race", font_size=32, color=WHITE)
        final_text_top.fix_in_frame()
        final_text_top.move_to(np.array([4, -0.75, 0]))

        
        # Then "Fundamentals of AC Electricity \\ Lecture 1:" above that
        lecture_title = TexText(r"\underline{Fundamentals of AC Electricity Lecture 1:}", font_size=28, color=WHITE)
        lecture_title.fix_in_frame()
        lecture_title.next_to(final_text_top, UP, buff=0.3)
        self.play(FadeInByLetter(lecture_title))
        self.wait(0.5)
        self.play(FadeInByLetter(final_text_top))
        self.wait(0.5)
        
        # Arrow pointing down from "How to electrically power..."
        arrow1_start = final_text_top.get_bottom()
        arrow1_end = arrow1_start + DOWN * 0.8
        arrow1 = Arrow(start=arrow1_start, end=arrow1_end, stroke_width=4, color=WHITE)
        arrow1.fix_in_frame()
        self.play(GrowArrow(arrow1))
        self.wait(0.3)
        
        # "The war of the currents" below first arrow
        war_text = TexText("The war of the currents", font_size=32, color=WHITE)
        war_text.fix_in_frame()
        war_text.next_to(arrow1, DOWN, buff=0.2)
        self.play(FadeInByLetter(war_text))
        self.wait(0.5)
        
        # Second arrow pointing down
        arrow2_start = war_text.get_bottom()
        arrow2_end = arrow2_start + DOWN * 0.8
        arrow2 = Arrow(start=arrow2_start, end=arrow2_end, stroke_width=4, color=WHITE)
        arrow2.fix_in_frame()
        self.play(GrowArrow(arrow2))
        self.wait(0.3)
        
        # "Solved by fundamental physics" below second arrow
        solved_text = TexText("Decided by fundamental physics", font_size=32, color=WHITE)
        solved_text.fix_in_frame()
        solved_text.next_to(arrow2, DOWN, buff=0.2)
        self.play(FadeInByLetter(solved_text))
        self.wait(0.5)
        
        # Third arrow pointing down
        arrow3_start = solved_text.get_bottom()
        arrow3_end = arrow3_start + DOWN * 0.8
        arrow3 = Arrow(start=arrow3_start, end=arrow3_end, stroke_width=4, color=WHITE)
        arrow3.fix_in_frame()
        self.play(GrowArrow(arrow3))
        self.wait(0.3)
        
        # "How AC electricity came to be" should already be at the bottom (faded in first)
        # Just make sure it's positioned correctly below arrow3
        # final_text_bottom.next_to(arrow3, DOWN, buff=0.2)
        self.wait(2.0)
        
        # === PART 11: FINAL FADE OUT ===
        # Fade out everything except the Manhattan map diagram
        # Keep: map_image, title (or remove title too? Let's keep just the map as requested)
        self.play(
            # FadeOut(title),
            FadeOut(power_station_square),
            FadeOut(glowdots_cluster),
            # FadeOut(measureline),
            # FadeOut(haze_layers),
            FadeOut(power_stations_grid),
            FadeOut(all_glowdots),
            FadeOut(lecture_title),
            FadeOut(final_text_top),
            FadeOut(arrow1),
            FadeOut(war_text),
            FadeOut(arrow2),
            FadeOut(solved_text),
            FadeOut(arrow3),
            FadeOut(final_text_bottom),
            run_time=2.0
        )
        self.wait(1.0)

