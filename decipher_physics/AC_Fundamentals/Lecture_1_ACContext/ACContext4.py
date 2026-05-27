from manimlib import *
import numpy as np


class ACContext4(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/AC_Fundamentals/Lecture_1_ACContext/audio/ACContext4.mp3')

        # === CREATE OVERLAY FROM ACContext2NEW (TRANSFORMED VERSION) ===
        # This is the version AFTER transformers are added (not the initial circuit)
        
        # Circuit parameters (larger than ACContext2NEW)
        scale_factor = 1.4  # Make it 60% bigger
        overlay_circuit_center = np.array([0, -1, 0])  # Slightly higher
        wire_length = 3.5 * scale_factor
        wire_spacing = 0.8 * scale_factor
        wire_y_top = overlay_circuit_center[1] + wire_spacing/2
        wire_y_bottom = overlay_circuit_center[1] - wire_spacing/2
        wire_x_left = overlay_circuit_center[0] - wire_length/2
        wire_x_right = overlay_circuit_center[0] + wire_length/2
        
        # Generator (shifted left from original position)
        generator_x = wire_x_left - 0.5 * scale_factor - 1.5 * scale_factor
        generator_width = 1.6 * scale_factor
        generator_height = 1.2 * scale_factor
        overlay_generator_rect = Rectangle(
            width=generator_width,
            height=generator_height,
            fill_color=GREY_D,
            fill_opacity=1.0,
            stroke_color=WHITE,
            stroke_width=2
        )
        overlay_generator_rect.move_to(np.array([generator_x, overlay_circuit_center[1], 0]))
        overlay_generator_rect.fix_in_frame()
        overlay_generator_rect.set_z_index(103)
        
        overlay_generator_text = TexText("AC Generator", font_size=28 * scale_factor, color=WHITE)
        overlay_generator_text.fix_in_frame()
        overlay_generator_text.move_to(overlay_generator_rect.get_center())
        overlay_generator_text.set_z_index(104)
        
        # Lightbulb (shifted right from original position)
        lightbulb_x = wire_x_right + 0.3 * scale_factor + 1.5 * scale_factor
        lightbulb_radius = 0.55 * scale_factor
        overlay_lightbulb_circle = Circle(
            radius=lightbulb_radius,
            stroke_color=WHITE,
            stroke_width=3,
            fill_color='#111111',
        )
        overlay_lightbulb_cross_1 = Line(
            start=np.array([-0.35 * scale_factor, -0.35 * scale_factor, 0]),
            end=np.array([0.35 * scale_factor, 0.35 * scale_factor, 0]),
            stroke_width=3,
            color=WHITE
        )
        overlay_lightbulb_cross_2 = Line(
            start=np.array([-0.35 * scale_factor, 0.35 * scale_factor, 0]),
            end=np.array([0.35 * scale_factor, -0.35 * scale_factor, 0]),
            stroke_width=3,
            color=WHITE
        )
        overlay_lightbulb = VGroup(overlay_lightbulb_circle, overlay_lightbulb_cross_1, overlay_lightbulb_cross_2)
        overlay_lightbulb.move_to(np.array([lightbulb_x, overlay_circuit_center[1], 0]))
        overlay_lightbulb.fix_in_frame()
        overlay_lightbulb.set_z_index(103)
        
        # Yellow glow for lightbulb - concentric circles
        overlay_lightbulb_glow = VGroup()
        num_glow_layers = 8
        max_glow_radius = 1.0 * scale_factor
        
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
            glow_layer.move_to(overlay_lightbulb.get_center())
            glow_layer.fix_in_frame()
            overlay_lightbulb_glow.add(glow_layer)
        
        # Add bright center dot
        center_glow = Circle(
            radius=0.15 * scale_factor,
            fill_color=YELLOW,
            fill_opacity=1.0,
            stroke_width=0
        )
        center_glow.move_to(overlay_lightbulb.get_center())
        center_glow.fix_in_frame()
        overlay_lightbulb_glow.add(center_glow)
        overlay_lightbulb_glow.set_z_index(102)
        
        # Two transformer boxes (positioned right next to generator and lightbulb)
        transformer_width = 1.2 * scale_factor
        transformer_height = 1.0 * scale_factor
        # Transformer 1: right next to generator (no gap)
        transformer1_x = generator_x + generator_width/2 + transformer_width/2
        transformer_box_1 = Rectangle(
            width=transformer_width,
            height=transformer_height,
            fill_color=BLACK,
            fill_opacity=1.0,
            stroke_color=WHITE,
            stroke_width=2
        )
        transformer_box_1.move_to(np.array([transformer1_x, overlay_circuit_center[1], 0]))
        transformer_box_1.fix_in_frame()
        transformer_box_1.set_z_index(103)
        
        transformer_label_1 = TexText(r"Transform \\ 110 V to \\ 100000 V", font_size=20 * scale_factor, color=WHITE)
        transformer_label_1.fix_in_frame()
        transformer_label_1.move_to(transformer_box_1.get_center())
        transformer_label_1.set_z_index(104)
        
        # Transformer 2: right next to lightbulb (no gap)
        transformer2_x = lightbulb_x - lightbulb_radius - transformer_width/2
        transformer_box_2 = Rectangle(
            width=transformer_width,
            height=transformer_height,
            fill_color=BLACK,
            fill_opacity=1.0,
            stroke_color=WHITE,
            stroke_width=2
        )
        transformer_box_2.move_to(np.array([transformer2_x, overlay_circuit_center[1], 0]))
        transformer_box_2.fix_in_frame()
        transformer_box_2.set_z_index(103)
        
        transformer_label_2 = TexText(r"Transform \\ 100000 V to \\ 110 V", font_size=20 * scale_factor, color=WHITE)
        transformer_label_2.fix_in_frame()
        transformer_label_2.move_to(transformer_box_2.get_center())
        transformer_label_2.set_z_index(104)
        
        # Wires connecting everything (transformed version)
        # Wire from generator to transformer 1
        overlay_wire_gen_to_trans1 = Line(
            start=np.array([generator_x, wire_y_top, 0]),
            end=np.array([transformer1_x, wire_y_top, 0]),
            stroke_color=WHITE,
            stroke_width=2,
            stroke_opacity=0.8
        )
        overlay_wire_gen_to_trans1.fix_in_frame()
        overlay_wire_gen_to_trans1.set_z_index(100)
        
        # Top wire connecting transformers (from right edge of transformer 1 to left edge of transformer 2)
        overlay_top_wire = Line(
            start=np.array([transformer1_x + transformer_width/2, wire_y_top, 0]),
            end=np.array([transformer2_x - transformer_width/2, wire_y_top, 0]),
            stroke_color=WHITE,
            stroke_width=2,
            stroke_opacity=0.8
        )
        overlay_top_wire.fix_in_frame()
        overlay_top_wire.set_z_index(100)
        
        # Wire from transformer 2 to lightbulb
        overlay_wire_lightbulb_to_trans2 = Line(
            start=np.array([transformer2_x, wire_y_top, 0]),
            end=np.array([lightbulb_x, wire_y_top, 0]),
            stroke_color=WHITE,
            stroke_width=2,
            stroke_opacity=0.8
        )
        overlay_wire_lightbulb_to_trans2.fix_in_frame()
        overlay_wire_lightbulb_to_trans2.set_z_index(100)
        
        # Bottom wire connecting transformers (from right edge of transformer 1 to left edge of transformer 2)
        overlay_bottom_wire = Line(
            start=np.array([transformer1_x + transformer_width/2, wire_y_bottom, 0]),
            end=np.array([transformer2_x - transformer_width/2, wire_y_bottom, 0]),
            stroke_color=WHITE,
            stroke_width=2,
            stroke_opacity=0.8
        )
        overlay_bottom_wire.fix_in_frame()
        overlay_bottom_wire.set_z_index(100)
        
        # Group all overlay components (NO background rectangle)
        overlay_group = VGroup(
            overlay_generator_rect,
            overlay_generator_text,
            overlay_lightbulb,
            overlay_lightbulb_glow,
            transformer_box_1,
            transformer_label_1,
            transformer_box_2,
            transformer_label_2,
            # overlay_wire_gen_to_trans1,
            overlay_top_wire,
            # overlay_wire_lightbulb_to_trans2,
            overlay_bottom_wire
        )
        
        # Fade in the overlay
        self.play(FadeIn(overlay_group), run_time=1.5)  # ⏱️ t = 0:00.00
        self.wait(1.0)  # ⏱️ t = 0:01.50
        
        # === ADD OSCILLATING ELECTRONS ALONG TOP AND BOTTOM WIRES BETWEEN TRANSFORMERS ===
        # Time tracker for AC oscillation
        ac_time_tracker = ValueTracker(0.0)
        omega_ac = 2 * PI / 1.0  # 1 second period (faster oscillation)
        
        num_electrons_per_wire = 12
        electron_radius = 0.12  # Match ACContext3
        electron_color = BLUE_C
        
        # Function to get point along top wire (between transformers)
        def get_top_wire_point(t):
            # t goes from 0 to 1 along the top wire between transformers
            # Clamp t to [0, 1] to keep electrons within wire boundaries
            t = np.clip(t, 0.0, 1.0)
            start_x = transformer1_x + transformer_width/2
            end_x = transformer2_x - transformer_width/2
            x = start_x + t * (end_x - start_x)
            return np.array([x, wire_y_top, 0])
        
        # Function to get point along bottom wire (between transformers)
        def get_bottom_wire_point(t):
            # t goes from 0 to 1 along the bottom wire between transformers
            # Clamp t to [0, 1] to keep electrons within wire boundaries
            t = np.clip(t, 0.0, 1.0)
            # Bottom wire goes from transformer2 to transformer1 (right to left)
            start_x = transformer2_x - transformer_width/2
            end_x = transformer1_x + transformer_width/2
            x = start_x - t * (start_x - end_x)  # Reverse direction
            return np.array([x, wire_y_bottom, 0])
        
        # Create electrons for top wire
        top_wire_electrons = Group()
        top_wire_trails = Group()
        top_wire_electron_positions = []
        
        for i in range(num_electrons_per_wire):
            t_base = i / num_electrons_per_wire
            electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=8.0)
            electron.move_to(get_top_wire_point(t_base))
            electron.fix_in_frame()
            electron.set_z_index(106)
            top_wire_electrons.add(electron)
            top_wire_electron_positions.append({'t': t_base})
            
            trail = TracingTail(
                electron,
                time_traced=0.6,
                stroke_width=(electron_radius * 2, 6),
                stroke_opacity=(0, 1),
                stroke_color=electron_color
            )
            trail.fix_in_frame()
            top_wire_trails.add(trail)
        
        # Create electrons for bottom wire
        bottom_wire_electrons = Group()
        bottom_wire_trails = Group()
        bottom_wire_electron_positions = []
        
        for i in range(num_electrons_per_wire):
            t_base = i / num_electrons_per_wire
            electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=8.0)
            electron.move_to(get_bottom_wire_point(t_base))
            electron.fix_in_frame()
            electron.set_z_index(106)
            bottom_wire_electrons.add(electron)
            bottom_wire_electron_positions.append({'t': t_base})
            
            trail = TracingTail(
                electron,
                time_traced=0.9,
                stroke_width=(electron_radius * 2, 6),
                stroke_opacity=(0, 1),
                stroke_color=electron_color
            )
            trail.fix_in_frame()
            bottom_wire_trails.add(trail)
        
        # Add trails first (they need to be in the scene before electrons)
        self.add(top_wire_trails, bottom_wire_trails)
        
        # Updater for top wire electrons (oscillate with phase 0)
        def update_top_wire_electrons(mob, dt):
            ac_time_tracker.increment_value(dt)
            t = ac_time_tracker.get_value()
            oscillation_amplitude = 0.08  # How far electrons oscillate along path (as fraction of wire length)
            current_phase = np.cos(omega_ac * t)  # Phase 0
            
            for i, electron in enumerate(mob):
                t_base = top_wire_electron_positions[i]['t']
                t_offset = oscillation_amplitude * current_phase
                t_current = t_base + t_offset
                # Clamp to [0, 1] to keep electrons within wire boundaries
                t_current = np.clip(t_current, 0.0, 1.0)
                new_pos = get_top_wire_point(t_current)
                electron.move_to(new_pos)
        
        # Updater for bottom wire electrons (oscillate with 180-degree phase difference)
        def update_bottom_wire_electrons(mob, dt):
            t = ac_time_tracker.get_value()
            oscillation_amplitude = 0.08  # Same amplitude as top wire
            # Use same phase as top wire - since bottom wire path is reversed, this produces opposite motion
            current_phase = np.cos(omega_ac * t)  # Same phase, but path reversal makes motion opposite
            
            for i, electron in enumerate(mob):
                t_base = bottom_wire_electron_positions[i]['t']
                t_offset = oscillation_amplitude * current_phase
                t_current = t_base + t_offset
                # Clamp to [0, 1] to keep electrons within wire boundaries
                t_current = np.clip(t_current, 0.0, 1.0)
                new_pos = get_bottom_wire_point(t_current)
                electron.move_to(new_pos)
        
        top_wire_electrons.add_updater(update_top_wire_electrons)
        bottom_wire_electrons.add_updater(update_bottom_wire_electrons)
        self.play(
            FadeOut(overlay_top_wire),
            FadeOut(overlay_bottom_wire),
            run_time=1
        )  # ⏱️ t = 0:02.50
        self.play(
            FadeIn(top_wire_electrons),
            FadeIn(bottom_wire_electrons),
            run_time=1
        )  # ⏱️ t = 0:03.50
        self.wait(3.5)  # Let electrons oscillate  # ⏱️ t = 0:04.50
        
        # === DRAW TWO ROTATED ">" SYMBOLS BELOW THE TRANSFORMER BOXES ===
        # Arrow pointing up to left transformer box
        arrow_left = Tex(">", font_size=36, color=WHITE)
        arrow_left.rotate(-90 * DEGREES)  # Rotate to point up (counterclockwise)
        arrow_left.move_to(transformer_box_1.get_center() + DOWN * (0.6 * scale_factor + 0.3))
        arrow_left.fix_in_frame()
        arrow_left.set_z_index(105)
        
        # Arrow pointing up to right transformer box
        arrow_right = Tex(">", font_size=36, color=WHITE)
        arrow_right.rotate(-90 * DEGREES)  # Rotate to point up (counterclockwise)
        arrow_right.move_to(transformer_box_2.get_center() + DOWN * (0.6 * scale_factor + 0.3))
        arrow_right.fix_in_frame()
        arrow_right.set_z_index(105)
        self.play(HazeAround(transformer_box_1))  # ⏱️ t = 0:08.00

        # self.wait(0.5)
        
        # === DRAW LARGE RECTANGULAR BOX WITH SCREEN DIMENSIONS ===
        # Get screen dimensions from camera frame
        frame_width = self.camera.get_frame_width()
        frame_height = self.camera.get_frame_height()
        
        large_box = Rectangle(
            width=frame_width * 0.95,  # Slightly smaller than full screen
            height=frame_height * 0.95,
            fill_color=BLACK,
            fill_opacity=0.0,  # Transparent fill
            stroke_color=WHITE,
            stroke_width=3
        )
        large_box.move_to(ORIGIN)
        large_box.fix_in_frame()
        large_box.set_z_index(50)  # Behind other elements
        
        # self.play(DrawBorderThenFill(large_box), run_time=1.0)
        # self.wait(0.5)
        
        # === WRITE N_1 << N_2 AND N_1 >> N_2 BELOW THE BOXES ===
        # Left box: N_1 << N_2
        n_equation_left = Tex(r"N_1 \ll N_2", font_size=32, color=WHITE)
        n_equation_left.fix_in_frame()
        n_equation_left.move_to(transformer_box_1.get_center() + DOWN * (1.0 * scale_factor + 0.5))
        n_equation_left.set_z_index(106)
        
        # Right box: N_1 >> N_2
        n_equation_right = Tex(r"N_1 \gg N_2", font_size=32, color=WHITE)
        n_equation_right.fix_in_frame()
        n_equation_right.move_to(transformer_box_2.get_center() + DOWN * (1.0 * scale_factor + 0.5))
        n_equation_right.set_z_index(106)
        
        self.play(
            FadeIn(arrow_left),
            FadeInByLetter(n_equation_left),
            run_time=1.0
        )  # ⏱️ t = 0:09.00
        self.wait(0.5)  # ⏱️ t = 0:10.00
        self.play(HazeAround(transformer_box_2))  # ⏱️ t = 0:10.50

        self.play(
            FadeIn(arrow_right),
            FadeInByLetter(n_equation_right)
        )  # ⏱️ t = 0:11.50
        self.wait(1.5)  # ⏱️ t = 0:12.50
        # === FADE OUT ARROWS AND EQUATIONS ===
        self.play(
            FadeOut(arrow_left),
            FadeOut(arrow_right),
            FadeOut(n_equation_left),
            FadeOut(n_equation_right),
            run_time=1.0
        )  # ⏱️ t = 0:14.00
        self.wait(0.5)  # ⏱️ t = 0:15.00
        
        # === TESLA AND WESTINGHOUSE IMAGES ON RIGHT SIDE ===
        # Tesla image (upper right)
        tesla_image = ImageMobject("NikolaTesla.jpeg")
        tesla_image.fix_in_frame()
        tesla_image.set_height(3.25)
        tesla_image.move_to(np.array([-1.25, 1.9, 0]))  # Upper right
        
        # Tesla caption
        tesla_caption = TexText("Nikola Tesla", font_size=32, color=WHITE)
        tesla_caption.fix_in_frame()
        tesla_caption.next_to(tesla_image, UP, buff=0.1)
        
        # Westinghouse image (next to Tesla)
        westinghouse_image = ImageMobject("George_Westinghouse.jpg")
        westinghouse_image.fix_in_frame()
        westinghouse_image.set_height(3.25)
        westinghouse_image.move_to(np.array([1.25, 1.9, 0]))  # Next to Tesla
        
        # Westinghouse caption
        westinghouse_caption = TexText("George Westinghouse", font_size=32, color=WHITE)
        westinghouse_caption.fix_in_frame()
        westinghouse_caption.next_to(westinghouse_image, UP, buff=0.1)
        
        self.play(
            FadeIn(tesla_image),
            FadeIn(tesla_caption),
            FadeIn(westinghouse_image),
            FadeIn(westinghouse_caption),
            run_time=1.0
        )  # ⏱️ t = 0:15.50
        self.wait(0.5)  # ⏱️ t = 0:16.50
        
        # === ADD LOCATION LABELS AND MEASURELINE ===
        # "Niagara Falls \\ hydroelectric plant" below generator and first transformer
        niagara_text = TexText(r"Niagara Falls \\ hydroelectric plant", font_size=32, color=WHITE)
        niagara_text.fix_in_frame()
        # Position below the generator and first transformer (center between them)
        niagara_text_y = overlay_circuit_center[1] - 1.2 * scale_factor
        niagara_text_x = (generator_x + transformer1_x) / 2
        niagara_text.move_to(np.array([niagara_text_x, niagara_text_y, 0]))
        niagara_text.set_z_index(105)
        
        # "Buffalo NY" below lightbulb and second transformer (horizontally aligned with Niagara text)
        buffalo_text = TexText("Buffalo NY", font_size=32, color=WHITE)
        buffalo_text.fix_in_frame()
        buffalo_text_x = (lightbulb_x + transformer2_x) / 2
        buffalo_text.move_to(np.array([buffalo_text_x, niagara_text_y, 0]))  # Same y as Niagara text
        buffalo_text.set_z_index(105)
        
        # Horizontal measureline between the two texts
        measureline_start = niagara_text.get_right() + RIGHT * 0.2
        measureline_end = buffalo_text.get_left() - RIGHT * 0.2
        measureline = MeasureLine(
            start=measureline_start,
            end=measureline_end,
            tick_height=0.15,
            color=WHITE
        )
        measureline.fix_in_frame()
        measureline.set_z_index(105)
        
        # "22 miles" below the measureline
        miles_label = TexText("22 miles", font_size=28, color=WHITE)
        miles_label.fix_in_frame()
        miles_label.move_to((measureline_start + measureline_end) / 2 + DOWN * 0.4)
        miles_label.set_z_index(105)
        self.wait(4)  # ⏱️ t = 0:17.00
        self.play(
            FadeIn(niagara_text)
        )  # ⏱️ t = 0:21.00
        self.wait(5.5)  # ⏱️ t = 0:22.00
        self.play(
            FadeIn(buffalo_text),
            run_time=1.0
        )  # ⏱️ t = 0:27.50
        self.play(
            DrawBorderThenFill(measureline),
            FadeIn(miles_label),
        )  # ⏱️ t = 0:28.50
        self.wait(0.5)  # ⏱️ t = 0:29.50
        
        # === SHIFT TESLA AND WESTINGHOUSE TO LEFT, ADD EDISON ON RIGHT ===
        self.wait(3)  # Pause  # ⏱️ t = 0:30.00
        
        # Animate Tesla and Westinghouse shifting to the left
        tesla_new_pos = np.array([-4.75, 1.9, 0])
        westinghouse_new_pos = np.array([-2.25, 1.9, 0])
        
        # Calculate caption positions relative to images
        tesla_caption_new_pos = tesla_new_pos + UP * (tesla_image.get_height()/2 + tesla_caption.get_height()/2 + 0.1)
        westinghouse_caption_new_pos = westinghouse_new_pos + UP * (westinghouse_image.get_height()/2 + westinghouse_caption.get_height()/2 + 0.1)
        
        self.play(
            tesla_image.animate.move_to(tesla_new_pos),
            tesla_caption.animate.move_to(tesla_caption_new_pos),
            westinghouse_image.animate.move_to(westinghouse_new_pos),
            westinghouse_caption.animate.move_to(westinghouse_caption_new_pos),
            run_time=1.0
        )  # ⏱️ t = 0:33.00
        
        # Create Edison image and caption (aligned with Tesla/Westinghouse on the right)
        edison_image = ImageMobject("Thomas_Edison.jpg")
        edison_image.fix_in_frame()
        edison_image.set_height(3.25)  # Match Tesla/Westinghouse height
        edison_image.move_to(np.array([4.5, 1.9, 0]))  # Right side, aligned with Tesla/Westinghouse
        
        edison_caption = TexText("Thomas Edison", font_size=32, color=WHITE)
        edison_caption.fix_in_frame()
        edison_caption.next_to(edison_image, UP, buff=0.1)
        
        self.play(
            FadeIn(edison_image),
            FadeIn(edison_caption),
            run_time=1.0
        )  # ⏱️ t = 0:34.00
        # self.wait(0.5)
        
        # === "THIS IS UNACCEPTABLE..." TEXT BELOW EDISON ===
        unacceptable_text = TexText(r"This is unacceptable\ldots", font_size=36, color=WHITE)
        unacceptable_text.fix_in_frame()
        unacceptable_text.next_to(edison_image, DOWN, buff=0.1)
        
        self.play(FadeInByLetter(unacceptable_text), run_time=1.0)  # ⏱️ t = 0:35.00
        self.wait(11.5)  # Long pause  # ⏱️ t = 0:36.00
        
        # === FADE OUT EDISON AND MOVE TESLA/WESTINGHOUSE BACK TO CENTER ===
        self.play(
            FadeOut(edison_image),
            FadeOut(edison_caption),
            FadeOut(unacceptable_text),
            run_time=1.0
        )  # ⏱️ t = 0:47.50
        
        # Move Tesla and Westinghouse back to center
        tesla_original_pos = np.array([-1.25, 1.9, 0])
        westinghouse_original_pos = np.array([1.25, 1.9, 0])
        
        # Calculate caption positions relative to images
        tesla_caption_original_pos = tesla_original_pos + UP * (tesla_image.get_height()/2 + tesla_caption.get_height()/2 + 0.1)
        westinghouse_caption_original_pos = westinghouse_original_pos + UP * (westinghouse_image.get_height()/2 + westinghouse_caption.get_height()/2 + 0.1)
        
        self.play(
            tesla_image.animate.move_to(tesla_original_pos),
            tesla_caption.animate.move_to(tesla_caption_original_pos),
            westinghouse_image.animate.move_to(westinghouse_original_pos),
            westinghouse_caption.animate.move_to(westinghouse_caption_original_pos),
            run_time=1.0
        )  # ⏱️ t = 0:48.50
        
        self.wait(10.5)  # Long pause  # ⏱️ t = 0:49.50
        
        # === FADE OUT TESLA/WESTINGHOUSE AND LOCATION LABELS ===
        self.play(
            FadeOut(tesla_image),
            FadeOut(tesla_caption),
            FadeOut(westinghouse_image),
            FadeOut(westinghouse_caption),
            FadeOut(niagara_text),
            FadeOut(buffalo_text),
            FadeOut(measureline),
            FadeOut(miles_label),
            run_time=1.0
        )  # ⏱️ t = 1:00.00
        
        # === SHIFT EVERYTHING DOWN ===
        # Pause electron updaters
        top_wire_electrons.clear_updaters()
        bottom_wire_electrons.clear_updaters()
        
        # Get all overlay components and electron groups to shift
        all_objects_to_shift = [
            overlay_group,
            top_wire_electrons,
            top_wire_trails,
            bottom_wire_electrons,
            bottom_wire_trails
        ]
        
        # Shift amount
        shift_down = 0.75
        
        # Shift everything down by 0.75
        self.play(
            *[mob.animate.shift(DOWN * shift_down) for mob in all_objects_to_shift],
            run_time=1.0
        )  # ⏱️ t = 1:01.00
        
        # Update wire path functions to account for the shift
        wire_y_top_shifted = wire_y_top - shift_down
        wire_y_bottom_shifted = wire_y_bottom - shift_down
        
        def get_top_wire_point_shifted(t):
            t = np.clip(t, 0.0, 1.0)
            start_x = transformer1_x + transformer_width/2
            end_x = transformer2_x - transformer_width/2
            x = start_x + t * (end_x - start_x)
            return np.array([x, wire_y_top_shifted, 0])
        
        def get_bottom_wire_point_shifted(t):
            t = np.clip(t, 0.0, 1.0)
            start_x = transformer2_x - transformer_width/2
            end_x = transformer1_x + transformer_width/2
            x = start_x - t * (start_x - end_x)
            return np.array([x, wire_y_bottom_shifted, 0])
        
        # Update updater functions to use shifted path functions
        def update_top_wire_electrons_shifted(mob, dt):
            ac_time_tracker.increment_value(dt)
            t = ac_time_tracker.get_value()
            oscillation_amplitude = 0.08
            current_phase = np.cos(omega_ac * t)
            
            for i, electron in enumerate(mob):
                t_base = top_wire_electron_positions[i]['t']
                t_offset = oscillation_amplitude * current_phase
                t_current = t_base + t_offset
                t_current = np.clip(t_current, 0.0, 1.0)
                new_pos = get_top_wire_point_shifted(t_current)
                electron.move_to(new_pos)
        
        def update_bottom_wire_electrons_shifted(mob, dt):
            t = ac_time_tracker.get_value()
            oscillation_amplitude = 0.08
            current_phase = np.cos(omega_ac * t)
            
            for i, electron in enumerate(mob):
                t_base = bottom_wire_electron_positions[i]['t']
                t_offset = oscillation_amplitude * current_phase
                t_current = t_base + t_offset
                t_current = np.clip(t_current, 0.0, 1.0)
                new_pos = get_bottom_wire_point_shifted(t_current)
                electron.move_to(new_pos)
        
        # Restart electron updaters with shifted path functions
        top_wire_electrons.add_updater(update_top_wire_electrons_shifted)
        bottom_wire_electrons.add_updater(update_bottom_wire_electrons_shifted)
        self.play(FadeOut(overlay_top_wire),FadeOut(overlay_bottom_wire))  # ⏱️ t = 1:02.00
        self.wait(4)  # ⏱️ t = 1:03.00
        
        # === FLASHAROUND ENTIRE ANIMATION ===
        # self.wait(0.5)
        # === ADD VIDEO TITLES ===
        # "This video:" (underlined) in upper left
        this_video_label = TexText("This video:", font_size=48, color=WHITE)
        this_video_label.fix_in_frame()
        this_video_label.move_to(np.array([-3.5, 2.5, 0]))  # Upper left
        this_video_underline = Underline(this_video_label, buff=0.1, stroke_width=2)
        this_video_underline.fix_in_frame()
        this_video_group = VGroup(this_video_label, this_video_underline)
        
        # "Why we use AC electricity" below "This video:"
        this_video_title = TexText("Why we use AC electricity", font_size=36, color=WHITE)
        this_video_title.fix_in_frame()
        this_video_title.next_to(this_video_label, DOWN, buff=0.3)
        
        self.play(FadeIn(this_video_group), run_time=1)  # ⏱️ t = 1:07.00
        # self.wait(0.5)
        self.play(FlashAround(overlay_group, color=YELLOW, run_time=2.0))  # ⏱️ t = 1:08.00

        # self.wait(0.5)
        self.play(FadeInByLetter(this_video_title), run_time=1)  # ⏱️ t = 1:10.00
        self.wait(4.5)  # ⏱️ t = 1:11.00
        
        # "Next video:" (underlined) in upper right
        next_video_label = TexText("Next video:", font_size=48, color=WHITE)
        next_video_label.fix_in_frame()
        next_video_label.move_to(np.array([3.5, 2.5, 0]))  # Upper right
        next_video_underline = Underline(next_video_label, buff=0.1, stroke_width=2)
        next_video_underline.fix_in_frame()
        next_video_group = VGroup(next_video_label, next_video_underline)
        
        
        # === FLASHAROUND WIRES WITH ELECTRONS ===
        # wires_with_electrons = VGroup(top_wire_electrons, top_wire_trails, bottom_wire_electrons, bottom_wire_trails)
        self.play(FlashAround(overlay_top_wire, color=YELLOW, run_time=2),FlashAround(overlay_bottom_wire, color=YELLOW, run_time=2))  # ⏱️ t = 1:15.50
        self.wait(1.5)  # ⏱️ t = 1:17.50
        
        # === HAZEAROUND GENERATOR ===
        self.play(HazeAround(overlay_generator_rect, run_time=1.5))  # ⏱️ t = 1:19.00
        self.wait(1.5)  # ⏱️ t = 1:20.50
        
        self.play(FadeIn(next_video_group), run_time=1)  # ⏱️ t = 1:22.00
        self.wait(0.5)  # ⏱️ t = 1:23.00

        # "How to generate AC electricity" below "Next video:"
        next_video_title = TexText("How to generate AC electricity", font_size=36, color=WHITE)
        next_video_title.fix_in_frame()
        next_video_title.next_to(next_video_label, DOWN, buff=0.3)
        
        self.play(FadeInByLetter(next_video_title), run_time=1)  # ⏱️ t = 1:23.50
        self.wait(5.0)  # Long pause  # ⏱️ t = 1:24.50
        
        # === FADE OUT EVERYTHING ===
        all_onscreen = list(self.mobjects)
        self.play(*[FadeOut(mob) for mob in all_onscreen], run_time=1.0)  # ⏱️ t = 1:28.50
        self.wait(0.5)  # ⏱️ t = 1:29.50
        # === COMMENT OUT EVERYTHING AFTER THIS POINT ===
        # (All subsequent code is commented out)
        
        # === NIAGARA FALLS IMAGE ON LEFT SIDE ===
        # niagara_image = ImageMobject("niagara_app1-2.jpg")
        # niagara_image.fix_in_frame()
        # niagara_image.set_height(5.0)  # Large image
        # niagara_image.move_to(np.array([-2.0, 0, 0]))  # Left side
        
        # self.play(FadeIn(niagara_image), run_time=1.0)
        # self.wait(0.5)
        
        # === GENERATOR BLOCK AND LABEL ===
        # Generator block (small, above center point of buffalo image)
        # generator_block = Rectangle(
        # width=1.0,
        # height=0.8,
        # fill_color=GREY_D,
        # fill_opacity=1.0,
        # stroke_color=WHITE,
        # stroke_width=2
        # )
        # generator_block.move_to(niagara_image.get_center() + UP * 0.5)  # Just above center
        # generator_block.fix_in_frame()
        # generator_block.set_z_index(110)
        
        # Generator label (black text)
        # generator_label = TexText("generator", font_size=24, color=BLACK)
        # generator_label.fix_in_frame()
        # generator_label.next_to(generator_block, UP, buff=0.15)
        # generator_label.set_z_index(111)
        
        # self.play(FadeIn(generator_block), run_time=0.5)
        # self.play(FadeInByLetter(generator_label), run_time=0.8)
        # self.wait(0.3)
        
        # === FIRST TRANSFORMER BLOCK (LEFT OF GENERATOR) ===
        # transformer1_block = Rectangle(
        # width=1.2,
        # height=0.8,
        # fill_color=BLACK,
        # fill_opacity=1.0,
        # stroke_color=WHITE,
        # stroke_width=2
        # )
        # transformer1_block.move_to(generator_block.get_center() + LEFT * 1.5)
        # transformer1_block.fix_in_frame()
        # transformer1_block.set_z_index(110)
        
        # transformer1_label = TexText(r"Transform \\ 110 V to \\ 100000 V", font_size=18, color=WHITE)
        # transformer1_label.fix_in_frame()
        # transformer1_label.move_to(transformer1_block.get_center())
        # transformer1_label.set_z_index(111)
        
        # self.play(
        # FadeIn(transformer1_block),
        # FadeIn(transformer1_label),
        # run_time=0.8
        # )
        # self.wait(0.3)
        
        # === SECOND TRANSFORMER BLOCK (DOWN AND RIGHT) ===
        # transformer2_block = Rectangle(
        # width=1.2,
        # height=0.8,
        # fill_color=BLACK,
        # fill_opacity=1.0,
        # stroke_color=WHITE,
        # stroke_width=2
        # )
        # Position: 1.5*DOWN and 0.75*RIGHT from transformer1_block
        # transformer2_block.move_to(transformer1_block.get_center() + DOWN * 1.5 + RIGHT * 0.75)
        # transformer2_block.fix_in_frame()
        # transformer2_block.set_z_index(110)
        
        # transformer2_label = TexText(r"Transform \\ 100000 V \\ to 110 V", font_size=18, color=WHITE)
        # transformer2_label.fix_in_frame()
        # transformer2_label.move_to(transformer2_block.get_center())
        # transformer2_label.set_z_index(111)
        
        # self.play(
        # FadeIn(transformer2_block),
        # FadeIn(transformer2_label),
        # run_time=0.8
        # )
        # self.wait(0.3)
        
        # === TWO PARALLEL WIRES WITH OSCILLATING ELECTRONS ===
        # Path: 0.75*RIGHT then 1.5*DOWN from transformer1 to transformer2
        # wire_start = transformer1_block.get_center()
        # wire_mid = wire_start + RIGHT * 0.75
        # wire_end = transformer2_block.get_center()
        
        # Create two parallel paths (slightly separated)
        # wire_separation = 0.15  # Separation between parallel wires
        # wire_path1_start = wire_start + UP * wire_separation
        # wire_path1_mid = wire_mid + UP * wire_separation
        # wire_path1_end = wire_end + UP * wire_separation
        
        # wire_path2_start = wire_start + DOWN * wire_separation
        # wire_path2_mid = wire_mid + DOWN * wire_separation
        # wire_path2_end = wire_end + DOWN * wire_separation
        
        # Create wire lines (very thin)
        # wire1_segment1 = Line(wire_path1_start, wire_path1_mid, stroke_width=1, stroke_color=WHITE, stroke_opacity=0.6)
        # wire1_segment2 = Line(wire_path1_mid, wire_path1_end, stroke_width=1, stroke_color=WHITE, stroke_opacity=0.6)
        # wire1 = VGroup(wire1_segment1, wire1_segment2)
        # wire1.fix_in_frame()
        # wire1.set_z_index(105)
        
        # wire2_segment1 = Line(wire_path2_start, wire_path2_mid, stroke_width=1, stroke_color=WHITE, stroke_opacity=0.6)
        # wire2_segment2 = Line(wire_path2_mid, wire_path2_end, stroke_width=1, stroke_color=WHITE, stroke_opacity=0.6)
        # wire2 = VGroup(wire2_segment1, wire2_segment2)
        # wire2.fix_in_frame()
        # wire2.set_z_index(105)
        
        # self.play(FadeIn(wire1), FadeIn(wire2), run_time=0.5)
        
        # Create oscillating electrons along both paths
        # Path 1: electrons oscillate one way
        # Path 2: electrons oscillate the reverse way
        
        # num_electrons_per_path = 12
        # electron_radius = 0.06  # Very small
        # electron_color = BLUE_C
        
        # Time tracker for AC oscillation
        # ac_time_tracker = ValueTracker(0.0)
        # omega_ac = 2 * PI / 2.0  # 2 second period
        
        # Function to get point along wire path 1 (t from 0 to 1)
        # def get_wire1_point(t):
        # if t < 0.5:
                # First segment (RIGHT)
        # t_local = t * 2.0
        # return interpolate(wire_path1_start, wire_path1_mid, t_local)
        # else:
                # Second segment (DOWN)
        # t_local = (t - 0.5) * 2.0
        # return interpolate(wire_path1_mid, wire_path1_end, t_local)
        
        # Function to get point along wire path 2 (t from 0 to 1)
        # def get_wire2_point(t):
        # if t < 0.5:
                # First segment (RIGHT)
        # t_local = t * 2.0
        # return interpolate(wire_path2_start, wire_path2_mid, t_local)
        # else:
                # Second segment (DOWN)
        # t_local = (t - 0.5) * 2.0
        # return interpolate(wire_path2_mid, wire_path2_end, t_local)
        
        # Create electrons for path 1
        # wire1_electrons = Group()
        # wire1_trails = Group()
        # wire1_electron_positions = []
        
        # for i in range(num_electrons_per_path):
        # t_base = i / num_electrons_per_path
        # electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=4.0)
        # electron.move_to(get_wire1_point(t_base))
        # electron.fix_in_frame()
        # electron.set_z_index(106)
        # wire1_electrons.add(electron)
        # wire1_electron_positions.append({'t': t_base})
            
        # trail = TracingTail(
        # electron,
        # time_traced=0.9,
        # stroke_width=(0, 3),
        # stroke_opacity=(0, 0.8),
        # stroke_color=electron_color
        # )
        # trail.fix_in_frame()
        # wire1_trails.add(trail)
        
        # Create electrons for path 2 (reverse direction)
        # wire2_electrons = Group()
        # wire2_trails = Group()
        # wire2_electron_positions = []
        
        # for i in range(num_electrons_per_path):
        # t_base = i / num_electrons_per_path
        # electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=4.0)
        # electron.move_to(get_wire2_point(t_base))
        # electron.fix_in_frame()
        # electron.set_z_index(106)
        # wire2_electrons.add(electron)
        # wire2_electron_positions.append({'t': t_base})
            
        # trail = TracingTail(
        # electron,
        # time_traced=0.4,
        # stroke_width=(0, 3),
        # stroke_opacity=(0, 0.8),
        # stroke_color=electron_color
        # )
        # trail.fix_in_frame()
        # wire2_trails.add(trail)
        
        # Add trails first
        # self.add(wire1_trails, wire2_trails)
        
        # Updater for path 1 electrons (oscillate forward)
        # def update_wire1_electrons(mob, dt):
        # ac_time_tracker.increment_value(dt)
        # t = ac_time_tracker.get_value()
        # oscillation_amplitude = 0.08  # How far electrons oscillate along path
        # current_phase = np.cos(omega_ac * t)  # Forward oscillation
            
        # for i, electron in enumerate(mob):
        # t_base = wire1_electron_positions[i]['t']
        # t_offset = oscillation_amplitude * current_phase
        # t_current = (t_base + t_offset) % 1.0
        # new_pos = get_wire1_point(t_current)
        # electron.move_to(new_pos)
        
        # Updater for path 2 electrons (oscillate reverse)
        # def update_wire2_electrons(mob, dt):
        # t = ac_time_tracker.get_value()
        # oscillation_amplitude = 0.08
        # current_phase = -np.cos(omega_ac * t)  # Reverse oscillation (negative)
            
        # for i, electron in enumerate(mob):
        # t_base = wire2_electron_positions[i]['t']
        # t_offset = oscillation_amplitude * current_phase
        # t_current = (t_base + t_offset) % 1.0
        # new_pos = get_wire2_point(t_current)
        # electron.move_to(new_pos)
        
        # wire1_electrons.add_updater(update_wire1_electrons)
        # wire2_electrons.add_updater(update_wire2_electrons)
        
        # self.play(
        # FadeIn(wire1_electrons),
        # FadeIn(wire2_electrons),
        # run_time=0.8
        # )
        # self.wait(2.0)  # Let electrons oscillate
        
        # === FADE OUT TESLA IMAGE, CAPTION, AND TEXT BELOW IT ===
        # Note: The text below Tesla would be "This is unacceptable..." but it's actually below Edison
        # Based on storyboard, fade out Tesla and its caption
        # self.play(
        # FadeOut(tesla_image),
        # FadeOut(tesla_caption),
        # run_time=1.0
        # )
        # self.wait(0.5)
        
        # === FADE OUT TESLA AND WESTINGHOUSE IMAGES AND CAPTIONS ===
        # self.play(
        # FadeOut(westinghouse_image),
        # FadeOut(westinghouse_caption),
        # run_time=1.0
        # )
        # self.wait(0.5)
        
        # === FLASHAROUND GENERATOR TEXT AND SQUARE ===
        # generator_group = VGroup(generator_block, generator_label)
        # self.play(FlashAround(generator_group, color=YELLOW, run_time=1.5))
        # self.wait(0.3)
        
        # === TEXT TO THE RIGHT OF BUFFALO IMAGE ===
        # question_text = TexText(r"But how do we generate \\ AC electricity?", font_size=32, color=WHITE)
        # question_text.fix_in_frame()
        # question_text.move_to(niagara_image.get_center() + RIGHT * 3.5)
        # question_text.set_z_index(120)
        
        # self.play(FadeIn(question_text), run_time=1.0)
        # self.wait(1.0)
        
        # === "NEXT TIME:" TEXT ABOVE QUESTION ===
        # next_time_text = TexText("Next time:", font_size=28, color=WHITE)
        # next_time_text.fix_in_frame()
        # next_time_text.next_to(question_text, UP, buff=0.3)
        # next_time_text.set_z_index(120)
        
        # self.play(FadeInByLetter(next_time_text), run_time=0.8)
        # self.wait(2.0)