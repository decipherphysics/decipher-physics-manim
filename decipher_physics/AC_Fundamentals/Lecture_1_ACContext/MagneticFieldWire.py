from manimlib import *
import numpy as np
import math
from manimlib.mobject.three_dimensions import Arrow3D, Cylinder, Line3D


class MagneticFieldWire(InteractiveScene):
    def construct(self):
        # Set up camera and lighting for 3D view
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(20, -45, 0, (0.0, 0, 0.0), 10.0)
        
        # Physical constants (scaled for visualization)
        mu_0 = 1.0  # Permeability constant (scaled)
        I_dc = 1.0  # DC current magnitude
        I_ac_max = 1.0  # AC current maximum magnitude
        omega = 1.0  # Angular frequency for AC
        
        # Wire parameters
        wire_length = 6.0
        wire_radius = 0.15
        wire_color = GREY
        wire_y_pos = 0  # Wire centered at y=0
        
        # === WIRE SETUP ===
        # Create wire
        wire = Cylinder(
            radius=wire_radius,
            height=wire_length,
            axis=RIGHT,
            color=wire_color,
            resolution=(50, 20)
        )
        wire.move_to(np.array([0, wire_y_pos, 0]))
        wire.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.1)
        
        # Create electrons
        num_electrons = 12
        electrons = Group()
        electron_radius = 0.08
        electron_color = BLUE_C
        
        for i in range(num_electrons):
            # Distribute electrons along wire
            x_pos = -wire_length/2 + (i / (num_electrons - 1)) * wire_length
            electron = GlowDot(radius=electron_radius, color=electron_color, glow_factor=2.0)
            electron.move_to(np.array([x_pos, wire_y_pos, 0]))
            electrons.add(electron)
        
        # Current mode tracker: 0 = DC, 1 = AC
        current_mode = ValueTracker(0)  # Start with DC
        time_tracker = ValueTracker(0)
        
        # Electron movement updater (handles both DC and AC)
        def update_electrons(mob, dt):
            time_tracker.increment_value(dt)
            t = time_tracker.get_value()
            mode = current_mode.get_value()
            
            if mode < 0.5:  # DC mode
                dc_speed = 0.3
                for i, electron in enumerate(mob):
                    phase = i / num_electrons
                    x_pos = -wire_length/2 + ((t * dc_speed + phase) % 1.0) * wire_length
                    electron.move_to(np.array([x_pos, wire_y_pos, 0]))
            else:  # AC mode
                # AC current: I = I_max * sin(ωt)
                current_phase = np.cos(omega * t)  # Integral of sin
                for i, electron in enumerate(mob):
                    phase = i / num_electrons
                    base_x = -wire_length/2 + phase * wire_length
                    oscillation_amplitude = 0.8
                    x_pos = base_x + oscillation_amplitude * current_phase
                    electron.move_to(np.array([x_pos, wire_y_pos, 0]))
        
        electrons.add_updater(update_electrons)
        
        # Magnetic field calculation (handles both DC and AC)
        def calculate_b_field(pos, t, mode, current_dc=I_dc, current_ac_max=I_ac_max):
            """Calculate magnetic field vector at position"""
            wire_pos = np.array([pos[0], wire_y_pos, 0])
            r_vec = pos - wire_pos
            r_vec[0] = 0  # Only consider y and z components
            r_mag = np.linalg.norm(r_vec)
            
            if r_mag < 0.2:  # Too close to wire
                return np.array([0, 0, 0])
            
            # Determine current based on mode
            if mode < 0.5:  # DC mode
                current = current_dc
            else:  # AC mode
                current = current_ac_max * np.sin(omega * t)
            
            # Magnetic field magnitude: B = μ₀I/(2πr)
            b_magnitude = mu_0 * current / (2 * PI * r_mag)
            
            # Direction: circular around wire (right-hand rule)
            if r_mag > 0:
                b_direction = np.array([0, -r_vec[2], r_vec[1]]) / r_mag
            else:
                b_direction = np.array([0, 0, 0])
            
            # Scale for visualization (increased for larger arrows)
            scale_factor = 4.0  # Increased from 2.0 to 4.0 for larger amplitude
            return b_direction * b_magnitude * scale_factor
        
        # Create magnetic field vectors (reduced density)
        field_vectors = Group()
        field_grid_spacing = 1.2  # Increased from 0.6 to reduce density
        field_range = 2.5
        
        # Store positions for updaters
        field_positions = []
        
        for x in np.arange(-wire_length/2 + 0.5, wire_length/2 - 0.5, 1.5):  # Also increased x spacing
            for y in np.arange(wire_y_pos - field_range, wire_y_pos + field_range, field_grid_spacing):
                for z in np.arange(-field_range, field_range, field_grid_spacing):
                    pos = np.array([x, y, z])
                    b_vec = calculate_b_field(pos, 0, 0)  # Check with DC at t=0
                    
                    if np.linalg.norm(b_vec) > 0.05:  # Only show significant vectors
                        field_positions.append(pos)
                        
                        # Limit arrow length for visualization (increased for larger arrows)
                        max_length = 2.0  # Increased from 1.0 to 2.0 for larger amplitude
                        if np.linalg.norm(b_vec) > max_length:
                            b_vec = b_vec / np.linalg.norm(b_vec) * max_length
                        
                        arrow = Arrow3D(
                            start=pos,
                            end=pos + b_vec,
                            thickness=0.03,
                            height=0.12,
                            base_radius=0.04,
                            color=YELLOW,
                            resolution=12
                        )
                        field_vectors.add(arrow)
        
        # Add updaters to field vectors to update with time and mode
        # Store arrow parameters for recreation
        arrow_thickness = 0.03
        arrow_height = 0.12
        arrow_base_radius = 0.04
        arrow_resolution = 12
        
        def create_field_updater(pos):
            def update_field_arrow(mob):
                t = time_tracker.get_value()
                mode = current_mode.get_value()
                b_vec = calculate_b_field(pos, t, mode)
                
                if np.linalg.norm(b_vec) > 0.05:
                    max_length = 2.0  # Increased from 1.0 to 2.0 for larger amplitude
                    if np.linalg.norm(b_vec) > max_length:
                        b_vec = b_vec / np.linalg.norm(b_vec) * max_length
                    
                    # Determine color based on mode
                    arrow_color = YELLOW if mode < 0.5 else RED
                    
                    # Fully recreate the arrow to avoid distortion
                    new_end = pos + b_vec
                    new_arrow = Arrow3D(
                        start=pos,
                        end=new_end,
                        thickness=arrow_thickness,
                        height=arrow_height,
                        base_radius=arrow_base_radius,
                        color=arrow_color,
                        resolution=arrow_resolution
                    )
                    
                    # Use become to fully replace the arrow
                    mob.become(new_arrow)
                    mob.set_opacity(1.0)
                else:
                    mob.set_opacity(0)
            return update_field_arrow
        
        # Add updaters to all field arrows
        for pos, arrow in zip(field_positions, field_vectors):
            arrow.add_updater(create_field_updater(pos))
        
        # Labels
        current_label = TexText("DC Current", font_size=32, color=WHITE)
        current_label.fix_in_frame()
        current_label.move_to(np.array([-4, 0, 0]))
        
        # Add steady camera rotation (rotates around the scene)
        rotation_speed = 0.1  # radians per second (adjust for desired speed)
        self.camera.frame.add_updater(lambda m, dt: m.increment_theta(rotation_speed * dt))
        
        # === ANIMATION SEQUENCE ===
        # Show wire and electrons
        self.add(wire, electrons, current_label)
        self.wait(0.5)
        
        # Show magnetic field (starts as DC, will update)
        self.play(FadeIn(field_vectors), run_time=2.0)
        self.wait(2.0)
        
        # Transition from DC to AC
        ac_label = TexText("AC Current", font_size=32, color=WHITE)
        ac_label.fix_in_frame()
        ac_label.move_to(np.array([-4, 0, 0]))
        
        self.play(
            current_mode.animate.set_value(1.0),
            ReplacementTransform(current_label, ac_label),
            run_time=1.5
        )
        
        # Update label reference
        current_label = ac_label
        
        self.wait(1.0)
        
        # Animate AC current oscillating
        # Animate through multiple cycles to show field reversing
        self.play(
            time_tracker.animate.set_value(2 * PI),
            run_time=4.0,
            rate_func=linear
        )
        
        # Continue animation for more cycles
        self.play(
            time_tracker.animate.set_value(4 * PI),
            run_time=4.0,
            rate_func=linear
        )
        
        self.wait(2.0)

