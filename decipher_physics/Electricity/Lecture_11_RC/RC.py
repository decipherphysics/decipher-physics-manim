from manimlib import *
import numpy as np
import math

from typing import Tuple, Union
from itertools import zip_longest
from itertools import zip_longest

"""
Helper function for correctly coloring all instances of specific patterns in Tex/TexText objects.

This function uses regex patterns to match specific contexts, ensuring that:
- V() functions are colored (not just "V" which would match V_0)
- Q() functions are colored (not just "Q" which would match Q_0)
- t variables are colored with word boundaries to avoid partial matches
"""



class RC1(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_11_RC/audio/Lecture_11_RC_1.mp3')

        # Color definitions
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        metallic_silver = "#808080"
        teal_color = TEAL
        purple_color = PURPLE
        gold_color = GOLD
        
        # Step 1: Fade in large equation τ = RC on right side
        tau_eq = Tex(r"\tau = RC", font_size=80, color=WHITE)
        tau_eq.fix_in_frame()
        tau_eq.move_to(np.array([3, 0, 0]))
        tau_eq[0].set_color(GREEN)  # τ
        tau_eq[2].set_color(PURPLE)  # R
        tau_eq[3].set_color(BLUE_B)  # C
        
        self.play(FadeInByLetter(tau_eq), run_time=1.5)  # ⏱️ t = 0:00.00
        self.wait(5.0)  # ⏱️ t = 0:01.50
        
        # Step 2: Flash around whole equation
        self.play(FlashAround(tau_eq, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 0:06.50
        self.wait(4)  # ⏱️ t = 0:07.50
        
        # Step 3: Flash around τ symbol, then write "Time constant" below it
        tau_symbol = tau_eq[0]
        self.play(FlashAround(tau_symbol, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 0:11.50
        # self.wait(0.5)
        
        time_constant_label = TexText("Time constant", font_size=28, color=WHITE).set_color(GREEN)
        time_constant_label.fix_in_frame()
        time_constant_label.next_to(tau_eq, DOWN, buff=0.4)
        time_constant_label.align_to(tau_symbol, LEFT)
        time_constant_label.shift(LEFT * 0.8)  # Align with τ symbol
        
        self.play(FadeInByLetter(time_constant_label), run_time=1.0)  # ⏱️ t = 0:12.50
        self.wait(2)  # ⏱️ t = 0:13.50
        
        # Step 4: Write "Resistance" below R
        r_symbol = tau_eq[2]
        resistance_label = TexText("Resistance", font_size=28, color=WHITE).set_color(PURPLE)
        resistance_label.fix_in_frame()
        resistance_label.next_to(tau_eq, DOWN, buff=0.4)
        # resistance_label.align_to(r_symbol, LEFT)
        resistance_label.shift(RIGHT * 0.4)
        
        self.play(FadeInByLetter(resistance_label), run_time=1.0)  # ⏱️ t = 0:15.50
        # self.wait(0.5)
        
        # Step 5: Write "Capacitance" below C
        c_symbol = tau_eq[3]
        capacitance_label = TexText("Capacitance", font_size=28, color=WHITE).set_color(BLUE_B)
        capacitance_label.fix_in_frame()
        capacitance_label.next_to(tau_eq, DOWN, buff=0.4)
        capacitance_label.align_to(c_symbol, LEFT)
        capacitance_label.shift(RIGHT * 0.7)
        
        self.play(FadeInByLetter(capacitance_label), run_time=1.0)  # ⏱️ t = 0:16.50
        self.wait(4.5)  # ⏱️ t = 0:17.50
        
        # Step 6: Draw series circuit on left side (battery, resistor, capacitor)
        # Circuit will be on the left side, wider, vertical orientation
        # Battery on left vertical wire, resistor and capacitor on right vertical wire
        circuit_center = np.array([-3.5, 0, 0])  # Moved further left and wider
        wire_spacing = 2.0  # Increased spacing between left and right wires (was 1.5)
        circuit_height = 2.5  # Increased vertical height (was 2.0)
        
        # Create battery (vertical, on left wire)
        battery_scale = 1.2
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
        battery.move_to(circuit_center + np.array([-wire_spacing, 0, 0]))  # On left side, wider spacing
        battery.fix_in_frame()
        
        # Add + and - labels to battery
        plus_label = TexText("+", font_size=28).set_color(vibrant_red)
        plus_label.fix_in_frame()
        plus_label.move_to(circuit_center + np.array([-wire_spacing + 0.5, 0.4 * battery_scale, 0]))
        
        minus_label = TexText(r"$-$", font_size=28).set_color(vibrant_blue)
        minus_label.fix_in_frame()
        minus_label.move_to(circuit_center + np.array([-wire_spacing + 0.5, -0.4 * battery_scale, 0]))
        
        # Create resistor (vertical rectangle on right wire, above capacitor)
        # Move resistor up
        resistor = Rectangle(
            width=0.4,
            height=1.0,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        )
        resistor.move_to(circuit_center + np.array([wire_spacing, 1.0, 0]))  # Moved up from 0.5 to 1.0
        resistor.fix_in_frame()
        
        # Create capacitor symbol (two parallel horizontal lines with gap, like in CEnergy2)
        # Position it on the right wire, below the resistor (moved down)
        cap_y_pos = circuit_center[1] - 1.0  # Y position for capacitor (moved down from -0.5 to -1.0)
        cap_x_wire = circuit_center[0] + wire_spacing  # X position of the vertical wire
        
        # Two horizontal lines, one above and one below the wire, creating the capacitor symbol
        # The wire passes through the gap between them (at y = cap_y_pos, x = cap_x_wire)
        # Lines should be longer horizontally and have a clear vertical gap
        cap_line_length = 1.2  # Length of each capacitor line on each side of wire
        cap_vertical_gap = 0.3  # Vertical gap between the two lines (clear separation)
        cap_horizontal_gap = 0.4  # Horizontal gap around the wire (0.1 on each side)
        
        # Top line (will be red when charged) - extends on both sides of wire
        cap_line_top = Line(
            start=np.array([cap_x_wire - cap_line_length, cap_y_pos + cap_vertical_gap/2, 0]),  # Top line, left end
            end=np.array([cap_x_wire + cap_line_length, cap_y_pos + cap_vertical_gap/2, 0]),    # Top line, right end (with gap in middle)
            stroke_width=5,
            color=WHITE
        )
        # Bottom line (will be blue when charged) - extends on both sides of wire
        cap_line_bottom = Line(
            start=np.array([cap_x_wire - cap_line_length, cap_y_pos - cap_vertical_gap/2, 0]),  # Bottom line, left end
            end=np.array([cap_x_wire + cap_line_length, cap_y_pos - cap_vertical_gap/2, 0]),    # Bottom line, right end (with gap in middle)
            stroke_width=5,
            color=WHITE
        )
        
        # Create gaps in the lines where the wire passes through
        # Split top line into two segments
        cap_line_top_left = Line(
            start=np.array([cap_x_wire + cap_horizontal_gap, cap_y_pos + cap_vertical_gap/2, 0]),
            end=np.array([cap_x_wire - cap_horizontal_gap, cap_y_pos + cap_vertical_gap/2, 0]),
            stroke_width=5,
            color=WHITE
        )
        # cap_line_top_right = Line(
        #     start=np.array([cap_x_wire + cap_horizontal_gap/2, cap_y_pos + cap_vertical_gap/2, 0]),
        #     end=np.array([cap_x_wire + cap_line_length, cap_y_pos + cap_vertical_gap/2, 0]),
        #     stroke_width=5,
        #     color=WHITE
        # )
        # Split bottom line into two segments
        cap_line_bottom_left = Line(
            start=np.array([cap_x_wire + cap_horizontal_gap, cap_y_pos - cap_vertical_gap/2, 0]),
            end=np.array([cap_x_wire - cap_horizontal_gap, cap_y_pos - cap_vertical_gap/2, 0]),
            stroke_width=5,
            color=WHITE
        )
        # cap_line_bottom_right = Line(
        #     start=np.array([cap_x_wire + cap_horizontal_gap/2, cap_y_pos - cap_vertical_gap/2, 0]),
        #     end=np.array([cap_x_wire + cap_line_length, cap_y_pos - cap_vertical_gap/2, 0]),
        #     stroke_width=5,
        #     color=WHITE
        # )
        
        circuit_capacitor = VGroup(cap_line_top_left, cap_line_bottom_left)
        circuit_capacitor.fix_in_frame()
        
        # Create connecting wires - series circuit (wider and taller)
        # Top horizontal wire connecting left and right
        wire_top_horizontal = Line(
            start=circuit_center + np.array([-wire_spacing, circuit_height, 0]),
            end=circuit_center + np.array([wire_spacing, circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_top_horizontal.fix_in_frame()
        
        # Left vertical wire (with battery)
        wire_left_top = Line(
            start=circuit_center + np.array([-wire_spacing, circuit_height, 0]),
            end=circuit_center + np.array([-wire_spacing, 0.25 * battery_scale, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_left_top.fix_in_frame()
        
        wire_left_bottom = Line(
            start=circuit_center + np.array([-wire_spacing, -0.25 * battery_scale, 0]),
            end=circuit_center + np.array([-wire_spacing, -circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_left_bottom.fix_in_frame()
        
        # Right vertical wire (with resistor and capacitor)
        # Resistor is now at y = 1.0, capacitor is at y = -1.0
        resistor_top_y = circuit_center[1] + 1.0 + 0.5  # Top of resistor (resistor center + half height)
        resistor_bottom_y = circuit_center[1] + 1.0 - 0.5  # Bottom of resistor (resistor center - half height)
        cap_top_y = cap_y_pos + cap_vertical_gap/2  # Top of capacitor gap
        cap_bottom_y = cap_y_pos - cap_vertical_gap/2  # Bottom of capacitor gap
        
        wire_right_top = Line(
            start=circuit_center + np.array([wire_spacing, circuit_height, 0]),
            end=circuit_center + np.array([wire_spacing, resistor_top_y, 0]),  # Top of resistor
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_top.fix_in_frame()
        
        wire_right_mid1 = Line(
            start=circuit_center + np.array([wire_spacing, resistor_bottom_y, 0]),  # Bottom of resistor
            end=circuit_center + np.array([wire_spacing, cap_top_y, 0]),  # Top of capacitor gap
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_mid1.fix_in_frame()
        
        # Wire segment through capacitor gap (this will be colored during charging)
        wire_right_cap_gap = Line(
            start=circuit_center + np.array([wire_spacing, cap_top_y, 0]),  # Top of capacitor gap
            end=circuit_center + np.array([wire_spacing, cap_bottom_y, 0]),  # Bottom of capacitor gap
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_cap_gap.fix_in_frame()
        
        wire_right_mid2 = Line(
            start=circuit_center + np.array([wire_spacing, cap_bottom_y, 0]),  # Bottom of capacitor gap
            end=circuit_center + np.array([wire_spacing, -circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_mid2.fix_in_frame()
        
        # Bottom horizontal wire connecting left and right
        wire_bottom_horizontal = Line(
            start=circuit_center + np.array([-wire_spacing, -circuit_height, 0]),
            end=circuit_center + np.array([wire_spacing, -circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_bottom_horizontal.fix_in_frame()
        
        circuit_wires = VGroup(
            wire_top_horizontal, wire_left_top, wire_left_bottom,
            wire_right_top, wire_right_mid1, wire_right_mid2, wire_bottom_horizontal
        )
        self.wait(1)  # ⏱️ t = 0:22.00
        # Draw circuit
        self.play(
            DrawBorderThenFill(battery),
            DrawBorderThenFill(resistor),
            DrawBorderThenFill(circuit_capacitor),
            DrawBorderThenFill(circuit_wires),
            DrawBorderThenFill(plus_label),
            DrawBorderThenFill(minus_label),
            run_time=2.0
        )  # ⏱️ t = 0:23.00
        self.wait(1.0)  # ⏱️ t = 0:25.00
        
        # Step 7: Fade in 3D capacitor diagram above the tau equation
        # Capacitor dimensions (larger than before)
        plate_width = 3.0  # Increased from 2.5
        plate_height = 3.0  # Increased from 2.5
        plate_thickness = 0.15  # Increased from 0.12
        plate_separation = 1.0  # Increased from 0.9
        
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
            front.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.3)
            
            def back_face(u, v):
                return np.array([u, thickness/2, v])
            back = ParametricSurface(
                uv_func=back_face,
                u_range=(-width/2, width/2),
                v_range=(-height/2, height/2),
                resolution=(16, 16),
                color=plate_color
            )
            back.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.3)
            
            def top_face(u, v):
                return np.array([u, v, height/2])
            top = ParametricSurface(
                uv_func=top_face,
                u_range=(-width/2, width/2),
                v_range=(-thickness/2, thickness/2),
                resolution=(16, 8),
                color=plate_color
            )
            top.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.3)
            
            def bottom_face(u, v):
                return np.array([u, v, -height/2])
            bottom = ParametricSurface(
                uv_func=bottom_face,
                u_range=(-width/2, width/2),
                v_range=(-thickness/2, thickness/2),
                resolution=(16, 8),
                color=plate_color
            )
            bottom.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.3)
            
            def left_face(u, v):
                return np.array([-width/2, u, v])
            left = ParametricSurface(
                uv_func=left_face,
                u_range=(-thickness/2, thickness/2),
                v_range=(-height/2, height/2),
                resolution=(8, 16),
                color=plate_color
            )
            left.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.3)
            
            def right_face(u, v):
                return np.array([width/2, u, v])
            right = ParametricSurface(
                uv_func=right_face,
                u_range=(-thickness/2, thickness/2),
                v_range=(-height/2, height/2),
                resolution=(8, 16),
                color=plate_color
            )
            right.set_shading(reflectiveness=0.3, gloss=0.2, shadow=0.3)
            
            box.add(front, back, top, bottom, left, right)
            return box
        
        # Create 3D capacitor plates above the equation
        # Position it so it's viewed head-on
        # The plates are in the x-z plane (horizontal) with separation in y direction
        # To view head-on, we want to look along the y-axis (from positive y toward negative y)
        # Make it larger and shift it down slightly
        capacitor_3d_center = np.array([3, 1.8, 0])  # Shifted down from 2.5 to 1.8
        
        # Create plates in x-z plane (horizontal plates) with separation in y
        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        top_plate.move_to(capacitor_3d_center + np.array([0, plate_separation/2, 0]))
        
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, metallic_silver)
        bottom_plate.move_to(capacitor_3d_center + np.array([0, -plate_separation/2, 0]))
        
        # Adjust camera to view capacitor head-on
        # The plates are horizontal (x-z plane), so we want to view from the front (positive y direction)
        # Reorient camera to look straight at the capacitor (theta=0, phi=0 should work, but let's ensure it)
        # Actually, the default camera should be fine, but we can adjust the focal distance to reduce perspective
        self.camera.frame.set_focal_distance(100)  # Increase focal distance to reduce perspective distortion
        
        # Smaller wire cylinders
        wire_length = 0.5
        wire_radius = 0.06
        
        top_wire = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire.move_to(top_plate.get_center() + np.array([0, plate_thickness/2 + wire_length/2, 0]))
        top_wire.set_color(metallic_silver)
        
        bottom_wire = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire.move_to(bottom_plate.get_center() + np.array([0, -plate_thickness/2 - wire_length/2, 0]))
        bottom_wire.set_color(metallic_silver)
        
        capacitor_3d = Group(top_plate, bottom_plate, top_wire, bottom_wire)
        
        self.play(DrawMeshThenFill3D(capacitor_3d), run_time=1.5)  # ⏱️ t = 0:26.00
        self.wait(0.5)  # ⏱️ t = 0:27.50
        
        # Step 8: Flash around τ = RC equation
        self.play(FlashAround(tau_eq, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 0:28.00
        self.wait(0.5)  # ⏱️ t = 0:29.00
        
        # Step 9: Show charging process exactly as in CEnergy (red/blue plates, field lines)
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
                
                start_point = capacitor_3d_center + np.array([x_offset, plate_separation / 2 - plate_thickness / 2, z_offset])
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
                arrow.set_opacity(0.0)
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_opacity(0.0)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_opacity(0.0)
                field_lines_3d.add(arrow)
        
        self.add(field_lines_3d)
        
        # Charging animation function
        def exponential_charge(t: float) -> float:
            k = 5.0  # Reduced from 5.0 to slow down the charging rate
            return 1 - np.exp(-k * t)
        
        def update_charging(mob, alpha: float):
            exp_alpha = exponential_charge(alpha)
            
            # Update capacitor plate colors
            for face in top_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_red, exp_alpha))
            for face in bottom_plate:
                if hasattr(face, 'set_color'):
                    face.set_color(interpolate_color(metallic_silver, vibrant_blue, exp_alpha))
            
            top_wire.set_color(interpolate_color(metallic_silver, vibrant_red, exp_alpha))
            bottom_wire.set_color(interpolate_color(metallic_silver, vibrant_blue, exp_alpha))
            
            # Update circuit capacitor colors
            # Top line (both left and right parts) should be red
            cap_line_top_left.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            # cap_line_top_right.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            # Bottom line (both left and right parts) should be blue
            cap_line_bottom_left.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
            # cap_line_bottom_right.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
            
            # Update circuit wires
            # Upper wires: from battery positive terminal through resistor to top of capacitor
            upper_wires = VGroup(wire_left_top, wire_top_horizontal, wire_right_top, wire_right_mid1)
            # Lower wires: from bottom of capacitor through bottom wire to battery negative terminal
            lower_wires = VGroup(wire_right_mid2, wire_bottom_horizontal, wire_left_bottom)
            
            for wire in upper_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            for wire in lower_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
            
            # Fade in field lines
            for arrow in field_lines_3d:
                arrow.set_opacity(exp_alpha)
                if hasattr(arrow, "shaft"):
                    arrow.shaft.set_opacity(exp_alpha)
                if hasattr(arrow, "cone"):
                    arrow.cone.set_opacity(exp_alpha)
        
        dummy_charge = Dot().set_opacity(0)
        self.add(dummy_charge)
        self.play(
            UpdateFromAlphaFunc(dummy_charge, update_charging),
            run_time=3.0  # Increased from 3.0 to 5.0 to slow down the animation
        )  # ⏱️ t = 0:29.50
        self.remove(dummy_charge)
        self.wait(1.0)  # ⏱️ t = 0:32.50
        
        # Step 10: Write "Charge Q", "Voltage V", "Energy U", "Current I" below equation
        # Fade out the three captions first
        self.play(
            FadeOut(time_constant_label),
            FadeOut(resistance_label),
            FadeOut(capacitance_label),
            run_time=0.5
        )  # ⏱️ t = 0:33.50
        
        # Create the four labels
        charge_label = TexText("Charge $Q$", font_size=32, color=WHITE)
        charge_label.fix_in_frame()
        charge_label.next_to(tau_eq, DOWN, buff=0.5)
        charge_label.set_color(vibrant_red)
        
        voltage_label = TexText("Voltage $V$", font_size=32, color=WHITE)
        voltage_label.fix_in_frame()
        voltage_label.next_to(charge_label, DOWN, buff=0.3)
        voltage_label.set_color(TEAL)
        
        energy_label = TexText("Energy $U$", font_size=32, color=WHITE)
        energy_label.fix_in_frame()
        energy_label.next_to(voltage_label, DOWN, buff=0.3)
        energy_label.set_color(YELLOW)
        
        current_label = TexText("Current $I$", font_size=32, color=WHITE)
        current_label.fix_in_frame()
        current_label.next_to(energy_label, DOWN, buff=0.3)
        current_label.set_color(RED_A)
        self.wait(0.5)  # ⏱️ t = 0:34.00
        self.play(
            FadeInByLetter(charge_label),
            run_time=0.8
        )  # ⏱️ t = 0:34.50
        self.wait(0.3)  # ⏱️ t = 0:35.30
        self.play(
            FadeInByLetter(voltage_label),
            run_time=0.8
        )  # ⏱️ t = 0:35.60
        self.wait(0.6)  # ⏱️ t = 0:36.40
        self.play(
            FadeInByLetter(energy_label),
            run_time=0.8
        )  # ⏱️ t = 0:37.00
        self.wait(0.7)  # ⏱️ t = 0:37.80
        self.play(
            FadeInByLetter(current_label),
            run_time=0.8
        )  # ⏱️ t = 0:38.50
        # self.wait(1.0)
        
        # Step 11: Shift these four points down slightly and write "This lecture:" above them
        labels_group = VGroup(charge_label, voltage_label, energy_label, current_label)
        labels_group.generate_target()
        labels_group.target.shift(DOWN * 0.5)
        
        self.play(MoveToTarget(labels_group), run_time=0.5)  # ⏱️ t = 0:39.30
        
        this_lecture = TexText(r"\underline{This lecture:}", font_size=36, color=WHITE)
        this_lecture.fix_in_frame()
        this_lecture.next_to(charge_label, UP, buff=0.4)
        
        self.wait(0.3)  # ⏱️ t = 0:39.80
        
        # Step 12: Write "as a function of time t" to the right
        time_function_text = TexText(r"as a function of \\ time $t$", font_size=28, color=WHITE)
        time_function_text.fix_in_frame()
        time_function_text.next_to(labels_group, RIGHT, buff=0.8)
        time_function_text[13:18].set_color(PURPLE_A)
        
        self.play(FadeInByLetter(time_function_text), run_time=0.8)  # ⏱️ t = 0:40.10
        self.play(FadeInByLetter(this_lecture), run_time=0.8)  # ⏱️ t = 0:40.90

        self.wait(4.5)  # ⏱️ t = 0:41.70
        self.play(FlashAround(charge_label),run_time=0.7)  # ⏱️ t = 0:46.20
        self.play(FlashAround(voltage_label),run_time=0.7)  # ⏱️ t = 0:46.90
        self.play(FlashAround(energy_label),run_time=0.7)  # ⏱️ t = 0:47.60
        self.play(FlashAround(current_label),run_time=0.7)  # ⏱️ t = 0:48.30
        self.wait(4)  # ⏱️ t = 0:49.00
        self.play(FlashAround(tau_eq),run_time=0.7)  # ⏱️ t = 0:53.00
        self.wait(3)  # ⏱️ t = 0:53.70
        # Step 13: Animate out everything on screen except circuit, labels, and time_function_text
        # Keep: battery, resistor, circuit_capacitor, circuit_wires, charge_label, voltage_label, energy_label, current_label, time_function_text
        # Animate out: tau_eq, capacitor_3d, field_lines_3d, this_lecture
        all_mobjects = Group(
            tau_eq,
            capacitor_3d, field_lines_3d, this_lecture
        )
        
        # Separate 2D VMobjects from 3D mobjects
        vmobjects_2d = Group()
        mobjects_3d = Group()
        other_mobjects = Group()
        
        # Helper function to recursively collect mobjects
        def collect_mobjects(mob, result_list):
            if isinstance(mob, Group) or isinstance(mob, VGroup):
                for submob in mob:
                    collect_mobjects(submob, result_list)
            else:
                result_list.append(mob)
        
        # Collect all individual mobjects
        all_items = []
        for mob in all_mobjects:
            collect_mobjects(mob, all_items)
        
        for mob in all_items:
            # Skip text objects (Tex, TexText) - they should not be in 3D group
            if isinstance(mob, (Tex, TexText)):
                vmobjects_2d.add(mob)
                continue
            
            # Check if it's a 3D surface (has set_shading method) - these are ParametricSurface objects
            if hasattr(mob, 'set_shading'):
                # Only add actual 3D surfaces (ParametricSurface, Surface, etc.)
                # Check if it's not a VMobject (which would be 2D)
                if not isinstance(mob, VMobject):
                    mobjects_3d.add(mob)
                else:
                    # It's a VMobject with set_shading - this shouldn't happen, but handle it
                    vmobjects_2d.add(mob)
            # Check if it's a 3D object like Cylinder or Arrow3D
            elif isinstance(mob, (Cylinder, Arrow3D)):
                mobjects_3d.add(mob)
            # Check if it's a 2D VMobject
            elif isinstance(mob, VMobject):
                vmobjects_2d.add(mob)
            # Everything else (Line, etc.)
            else:
                other_mobjects.add(mob)
        
        # Animate out all mobjects simultaneously in one animation
        animations = []
        if len(vmobjects_2d) > 0:
            animations.append(LaggedStartMap(UnDrawBorderThenFadeFill, vmobjects_2d, lag_ratio=0.1))
        if len(mobjects_3d) > 0:
            animations.append(LaggedStartMap(FadeMeshThenUnDraw3D, mobjects_3d, lag_ratio=0.1))
        if len(other_mobjects) > 0:
            animations.append(LaggedStartMap(FadeOut, other_mobjects, lag_ratio=0.1))
        
        if len(animations) > 0:
            self.play(*animations, time_function_text.animate.move_to(np.array([5.33014227,-1.3483462,0])),charge_label.animate.move_to(np.array([3, -0.5, 0])),voltage_label.animate.move_to(np.array([3, -1.09074969, 0])),energy_label.animate.move_to(np.array([3, -1.67799254, 0])),current_label.animate.move_to(np.array([3, -2.23271732, 0])), run_time=1)  # ⏱️ t = 0:56.70
        # self.play(charge_label)
        self.wait(0.5)  # ⏱️ t = 0:57.70


class RC2(InteractiveScene):
    def construct(self):
        # Set up camera and lighting (same as RC1)
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        self.camera.frame.set_focal_distance(100)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_11_RC/audio/Lecture_11_RC_2.mp3')

        # Color definitions
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        metallic_silver = "#808080"
        teal_color = TEAL
        purple_color = PURPLE
        gold_color = GOLD
        
        # Start with all mobjects still onscreen from RC1
        # We need to recreate them since we can't access them from RC1
        # Circuit elements
        circuit_center = np.array([-3.5, 0, 0])
        wire_spacing = 2.0
        circuit_height = 2.5
        battery_scale = 1.2
        
        # Recreate battery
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
        battery.move_to(circuit_center + np.array([-wire_spacing, 0, 0]))
        battery.fix_in_frame()
        
        # Add + and - labels to battery
        plus_label = TexText("+", font_size=28).set_color(vibrant_red)
        plus_label.fix_in_frame()
        plus_label.move_to(circuit_center + np.array([-wire_spacing + 0.5, 0.4 * battery_scale, 0]))
        
        minus_label = TexText(r"$-$", font_size=28).set_color(vibrant_blue)
        minus_label.fix_in_frame()
        minus_label.move_to(circuit_center + np.array([-wire_spacing + 0.5, -0.4 * battery_scale, 0]))
        
        # Recreate resistor
        resistor = Rectangle(
            width=0.4,
            height=1.0,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        )
        resistor.move_to(circuit_center + np.array([wire_spacing, 1.0, 0]))
        resistor.fix_in_frame()
        
        # Recreate capacitor
        cap_y_pos = circuit_center[1] - 1.0
        cap_x_wire = circuit_center[0] + wire_spacing
        cap_line_length = 1.2
        cap_vertical_gap = 0.3
        cap_horizontal_gap = 0.4
        
        cap_line_top_left = Line(
            start=np.array([cap_x_wire + cap_horizontal_gap, cap_y_pos + cap_vertical_gap/2, 0]),
            end=np.array([cap_x_wire - cap_horizontal_gap, cap_y_pos + cap_vertical_gap/2, 0]),
            stroke_width=5,
            color=WHITE
        )
        cap_line_bottom_left = Line(
            start=np.array([cap_x_wire + cap_horizontal_gap, cap_y_pos - cap_vertical_gap/2, 0]),
            end=np.array([cap_x_wire - cap_horizontal_gap, cap_y_pos - cap_vertical_gap/2, 0]),
            stroke_width=5,
            color=WHITE
        )
        circuit_capacitor = VGroup(cap_line_top_left, cap_line_bottom_left)
        circuit_capacitor.fix_in_frame()
        
        # Recreate circuit wires
        wire_top_horizontal = Line(
            start=circuit_center + np.array([-wire_spacing, circuit_height, 0]),
            end=circuit_center + np.array([wire_spacing, circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_top_horizontal.fix_in_frame()
        
        wire_left_top = Line(
            start=circuit_center + np.array([-wire_spacing, circuit_height, 0]),
            end=circuit_center + np.array([-wire_spacing, 0.25 * battery_scale, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_left_top.fix_in_frame()
        
        wire_left_bottom = Line(
            start=circuit_center + np.array([-wire_spacing, -0.25 * battery_scale, 0]),
            end=circuit_center + np.array([-wire_spacing, -circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_left_bottom.fix_in_frame()
        
        resistor_top_y = circuit_center[1] + 1.0 + 0.5
        resistor_bottom_y = circuit_center[1] + 1.0 - 0.5
        cap_top_y = cap_y_pos + cap_vertical_gap/2
        cap_bottom_y = cap_y_pos - cap_vertical_gap/2
        
        wire_right_top = Line(
            start=circuit_center + np.array([wire_spacing, circuit_height, 0]),
            end=circuit_center + np.array([wire_spacing, resistor_top_y, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_top.fix_in_frame()
        
        wire_right_mid1 = Line(
            start=circuit_center + np.array([wire_spacing, resistor_bottom_y, 0]),
            end=circuit_center + np.array([wire_spacing, cap_top_y, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_mid1.fix_in_frame()
        
        wire_right_mid2 = Line(
            start=circuit_center + np.array([wire_spacing, cap_bottom_y, 0]),
            end=circuit_center + np.array([wire_spacing, -circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_mid2.fix_in_frame()
        
        wire_bottom_horizontal = Line(
            start=circuit_center + np.array([-wire_spacing, -circuit_height, 0]),
            end=circuit_center + np.array([wire_spacing, -circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_bottom_horizontal.fix_in_frame()
        
        circuit_wires = VGroup(
            wire_top_horizontal, wire_left_top, wire_left_bottom,
            wire_right_top, wire_right_mid1, wire_right_mid2, wire_bottom_horizontal
        )
        
        # Recreate labels
        charge_label = TexText("Charge $Q$", font_size=32, color=WHITE)
        charge_label.fix_in_frame()
        charge_label.move_to(np.array([3, -0.5, 0]))  # Position from RC1
        charge_label.set_color(vibrant_red)
        
        voltage_label = TexText("Voltage $V$", font_size=32, color=WHITE)
        voltage_label.fix_in_frame()
        voltage_label.next_to(charge_label, DOWN, buff=0.3)
        voltage_label.set_color(TEAL)
        
        energy_label = TexText("Energy $U$", font_size=32, color=WHITE)
        energy_label.fix_in_frame()
        energy_label.next_to(voltage_label, DOWN, buff=0.3)
        energy_label.set_color(YELLOW)
        
        current_label = TexText("Current $I$", font_size=32, color=WHITE)
        current_label.fix_in_frame()
        current_label.next_to(energy_label, DOWN, buff=0.3)
        current_label.set_color(RED_A)
        
        time_function_text = TexText(r"as a function of \\ time $t$", font_size=28, color=WHITE)
        time_function_text.fix_in_frame()
        labels_group = VGroup(charge_label, voltage_label, energy_label, current_label)
        time_function_text.next_to(labels_group, RIGHT, buff=0.8)
        time_function_text[13:18].set_color(PURPLE_A)
        
        # Set circuit to charged state (red/blue colors)
        # Circuit capacitor colors
        cap_line_top_left.set_color(vibrant_red)
        cap_line_bottom_left.set_color(vibrant_blue)
        
        # Circuit wires - upper wires red, lower wires blue
        upper_wires = VGroup(wire_left_top, wire_top_horizontal, wire_right_top, wire_right_mid1)
        lower_wires = VGroup(wire_right_mid2, wire_bottom_horizontal, wire_left_bottom)
        
        for wire in upper_wires:
            wire.set_color(vibrant_red)
        for wire in lower_wires:
            wire.set_color(vibrant_blue)
        
        # Add all mobjects from RC1 (in charged state)
        self.add(
            battery, resistor, circuit_capacitor, circuit_wires,
            charge_label, voltage_label, energy_label, current_label, time_function_text,
            plus_label, minus_label
        )
        
        self.wait(5.0)  # ⏱️ t = 0:00.00
        
        # Flash around battery, then resistor, then capacitor
        self.play(FlashAround(battery, color=YELLOW, stroke_width=5, run_time=0.7))  # ⏱️ t = 0:05.00
        self.wait(0.3)  # ⏱️ t = 0:05.70
        self.play(FlashAround(resistor, color=YELLOW, stroke_width=5, run_time=0.7))  # ⏱️ t = 0:06.00
        self.wait(0.3)  # ⏱️ t = 0:06.70
        self.play(FlashAround(circuit_capacitor, color=YELLOW, stroke_width=5, run_time=0.7))  # ⏱️ t = 0:07.00
        self.wait(2.3)  # ⏱️ t = 0:07.70
        
        # Flash around the labels
        labels_to_flash = VGroup(charge_label, voltage_label, energy_label, current_label)
        self.play(FlashAround(labels_to_flash, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 0:10.00
        self.wait(0.5)  # ⏱️ t = 0:11.00
        
        # Write "We want:" above the labels
        we_want_text = TexText("We want:", font_size=36, color=WHITE)
        we_want_text.fix_in_frame()
        we_want_text.next_to(charge_label, UP, buff=0.4)
        
        self.play(FadeInByLetter(we_want_text), run_time=1.0)  # ⏱️ t = 0:11.50
        self.wait(6.5)  # ⏱️ t = 0:12.50
        
        # FadeOutByLetter the "as a function of time t" text
        self.play(FadeOutByLetter(time_function_text), run_time=1.0)  # ⏱️ t = 0:19.00
        self.wait(0.5)  # ⏱️ t = 0:20.00
        
        # Transform the 4 variables to include (t) with t color coded
        charge_label_new = TexText("Charge $Q(t)$", font_size=32, color=WHITE)
        charge_label_new.fix_in_frame()
        charge_label_new.move_to(charge_label.get_center())
        charge_label_new.set_color(vibrant_red)
        charge_label_new[8].set_color(PURPLE_A)
        # charge_label_new.set_color_by_tex("t", PURPLE_A)
        
        voltage_label_new = TexText("Voltage $V(t)$", font_size=32, color=WHITE)
        voltage_label_new.fix_in_frame()
        voltage_label_new.move_to(voltage_label.get_center())
        voltage_label_new.set_color(TEAL)
        voltage_label_new[9].set_color(PURPLE_A)
        # voltage_label_new.set_color_by_tex("t", PURPLE_A)
        
        energy_label_new = TexText("Energy $U(t)$", font_size=32, color=WHITE)
        energy_label_new.fix_in_frame()
        energy_label_new.move_to(energy_label.get_center())
        energy_label_new.set_color(YELLOW)
        energy_label_new[8].set_color(PURPLE_A)
        # energy_label_new.set_color_by_tex("t", PURPLE_A)
        
        current_label_new = TexText("Current $I(t)$", font_size=32, color=WHITE)
        current_label_new.fix_in_frame()
        current_label_new.move_to(current_label.get_center())
        current_label_new.set_color(RED_A)
        current_label_new[9].set_color(PURPLE_A)

        # current_label_new.set_color_by_tex("t", PURPLE_A)
        
        self.play(
            ReplacementTransform(charge_label, charge_label_new),
            ReplacementTransform(voltage_label, voltage_label_new),
            ReplacementTransform(energy_label, energy_label_new),
            ReplacementTransform(current_label, current_label_new),
            run_time=1.5
        )  # ⏱️ t = 0:20.50
        self.wait(4.0)  # ⏱️ t = 0:22.00
        
        # Write "Already known:" heading in upper right
        already_known = TexText("Already known:", font_size=36, color=WHITE)
        already_known.fix_in_frame()
        already_known.move_to(np.array([3, 2.5, 0]))  # Upper right
        
        self.play(FadeInByLetter(already_known), run_time=1.0)  # ⏱️ t = 0:26.00
        self.wait(3.5)  # ⏱️ t = 0:27.00
        
        # Flash around battery, write V_0 to the right of battery, and "Battery Voltage V_0" below "Already known:"
        self.play(FlashAround(battery, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 0:30.50
        self.wait(0.5)  # ⏱️ t = 0:31.50
        
        # V_0 label next to battery
        v0_label = Tex(r"V_0", font_size=32, color=WHITE)
        v0_label.fix_in_frame()
        v0_label.next_to(battery, RIGHT, buff=0.2)
        v0_label.set_color(TEAL)
        
        # Battery Voltage V_0 text below "Already known:"
        battery_voltage_text = TexText("Battery Voltage $V_0$", font_size=32, color=WHITE).set_color(TEAL)
        battery_voltage_text.fix_in_frame()
        battery_voltage_text.next_to(already_known, DOWN, buff=0.3)
        battery_voltage_text.set_color_by_tex("V_0", TEAL)
        
        self.play(
            FadeIn(v0_label),
            FadeInByLetter(battery_voltage_text),
            run_time=1.0
        )  # ⏱️ t = 0:32.00
        self.wait(2.5)  # ⏱️ t = 0:33.00
        
        # Write "internal resistance r" below this
        internal_resistance_text = TexText("Internal resistance $r$", font_size=32, color=WHITE).set_color(PURPLE)
        internal_resistance_text.fix_in_frame()
        internal_resistance_text.next_to(battery_voltage_text, DOWN, buff=0.3)
        
        self.play(FadeInByLetter(internal_resistance_text), run_time=1.0)  # ⏱️ t = 0:35.50
        self.wait(2)  # ⏱️ t = 0:36.50
        
        # Draw red horizontal strikethrough through it, then fade it out
        strikethrough = Line(
            start=internal_resistance_text.get_left() + LEFT * 0.1,
            end=internal_resistance_text.get_right() + RIGHT * 0.1,
            stroke_color=RED,
            stroke_width=3
        )
        strikethrough.fix_in_frame()
        strikethrough.move_to(internal_resistance_text.get_center())
        
        self.play(DrawBorderThenFill(strikethrough), run_time=0.5)  # ⏱️ t = 0:38.50
        self.wait(0.5)  # ⏱️ t = 0:39.00
        self.play(
            FadeOut(internal_resistance_text),
            FadeOut(strikethrough),
            run_time=0.6
        )  # ⏱️ t = 0:39.50
        self.wait(0.4)  # ⏱️ t = 0:40.10
        
        # Flash around resistor, write "R" next to it, fade in "Resistance R" below "Battery voltage V_0"
        self.play(FlashAround(resistor, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 0:40.50
        # self.wait(0.3)
        
        # R label next to resistor
        r_label = Tex(r"R", font_size=32, color=WHITE)
        r_label.fix_in_frame()
        r_label.next_to(resistor, RIGHT, buff=0.2)
        r_label.set_color(PURPLE)
        
        # Resistance R text below "Battery Voltage V_0"
        resistance_text = TexText("Resistance $R$", font_size=32, color=WHITE).set_color(PURPLE)
        resistance_text.fix_in_frame()
        resistance_text.next_to(battery_voltage_text, DOWN, buff=0.3)
        resistance_text.set_color_by_tex("R", PURPLE)
        
        self.play(
            FadeIn(r_label),
            FadeInByLetter(resistance_text),
            run_time=1.0
        )  # ⏱️ t = 0:41.50
        self.wait(1)  # ⏱️ t = 0:42.50
        
        # Flash around capacitor, write "C" next to it, simultaneously write "Capacitance C" below "Resistance R"
        self.play(FlashAround(circuit_capacitor, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 0:43.50
        # self.wait(0.3)
        
        # C label next to capacitor
        c_label = Tex(r"C", font_size=32, color=WHITE)
        c_label.fix_in_frame()
        c_label.next_to(circuit_capacitor, RIGHT, buff=0.2)
        c_label.set_color(BLUE_B)
        
        # Capacitance C text below "Resistance R"
        capacitance_text = TexText("Capacitance $C$", font_size=32, color=WHITE).set_color(BLUE_B)
        capacitance_text.fix_in_frame()
        capacitance_text.next_to(resistance_text, DOWN, buff=0.3)
        capacitance_text.set_color_by_tex("C", BLUE_B)
        
        self.play(
            FadeIn(c_label),
            FadeInByLetter(capacitance_text),
            run_time=1.0
        )  # ⏱️ t = 0:44.50
        self.wait(1.0)  # ⏱️ t = 0:45.50
        
        # Create a group of the three constant labels
        constants_group = VGroup(battery_voltage_text, resistance_text, capacitance_text)
        
        # Create a large curly brace to the right of the three constant labels
        curly_brace = Tex(r"\}", font_size=140, color=WHITE)
        curly_brace.fix_in_frame()
        curly_brace.next_to(constants_group, RIGHT, buff=0.2)
        # Center it vertically with the constants group
        curly_brace.move_to(np.array([curly_brace.get_center()[0], constants_group.get_center()[1], 0]))
        
        # Write "Covered in videos 5, 6, 9" to the right of the brace
        covered_text = TexText(r"Covered in \\ videos 5, 6, 9", font_size=24, color=GREY_A)
        covered_text.fix_in_frame()
        covered_text.next_to(curly_brace, RIGHT, buff=0.2)
        
        self.play(
            DrawBorderThenFill(curly_brace),
            FadeInByLetter(covered_text),
            run_time=1.0
        )  # ⏱️ t = 0:46.50
        self.wait(4.0)  # ⏱️ t = 0:47.50
        
        # Fade it out
        self.play(
            FadeOutByLetter(covered_text),
            FadeOut(curly_brace),
            run_time=0.8
        )  # ⏱️ t = 0:51.50
        self.wait(0.5)  # ⏱️ t = 0:52.30
        
        # Shift 'Already known' caption and things under it left slightly
        already_known_group = VGroup(already_known, battery_voltage_text, resistance_text, capacitance_text)
        self.play(
            already_known_group.animate.shift(1.5*LEFT+0.5*UP),
            run_time=0.8
        )  # ⏱️ t = 0:52.80
        self.wait(0.3)  # ⏱️ t = 0:53.60
        
        # Move 'We want' caption and things under it to upper right, to the right of already known
        we_want_group = VGroup(we_want_text, charge_label_new, voltage_label_new, energy_label_new, current_label_new)
        # Calculate new position: to the right of already_known_group
        # new_we_want_x = already_known_group.get_right()[0] + 1.5
        # new_we_want_y = already_known.get_center()[1]
        
        # Position we_want_text at the top
        # we_want_text.move_to(np.array([new_we_want_x, new_we_want_y, 0]))
        # # Position labels below it
        # charge_label_new.next_to(we_want_text, DOWN, buff=0.3)
        # charge_label_new.align_to(we_want_text, LEFT)
        # voltage_label_new.next_to(charge_label_new, DOWN, buff=0.3)
        # energy_label_new.next_to(voltage_label_new, DOWN, buff=0.3)
        # current_label_new.next_to(energy_label_new, DOWN, buff=0.3)

        self.play(
            we_want_group.animate.shift(1.8*RIGHT+3.1*UP),
            run_time=1.0
        )  # ⏱️ t = 0:53.90
        self.wait(3.1)  # ⏱️ t = 0:54.90
        
        # Write 'Kirchhoff's Laws' in larger text in lower right of screen
        kirchhoff_laws_text = TexText("Kirchhoff's Laws", font_size=48, color=WHITE)
        kirchhoff_laws_text.fix_in_frame()
        kirchhoff_laws_text.move_to(np.array([3, -2.5, 0]))  # Lower right
        
        self.play(FadeInByLetter(kirchhoff_laws_text), run_time=1.5)  # ⏱️ t = 0:58.00
        self.wait(1.5)  # ⏱️ t = 0:59.50
        
        # Fade it out by letter
        self.play(FadeOutByLetter(kirchhoff_laws_text), run_time=1.5)  # ⏱️ t = 1:01.00
        self.wait(0.5)  # ⏱️ t = 1:02.50
        
        # Write 'Kirchhoff's Current Law' in its place
        kirchhoff_current_law = TexText("Kirchhoff's Current Law", font_size=40, color=WHITE).set_color(RED_A)
        kirchhoff_current_law.fix_in_frame()
        kirchhoff_current_law.move_to(kirchhoff_laws_text.get_center())
        
        self.play(FadeInByLetter(kirchhoff_current_law), run_time=1.5)  # ⏱️ t = 1:03.00
        self.wait(1.5)  # ⏱️ t = 1:04.50
        
        # Draw arrows with label 'I' at different points on the circuit
        # Arrow 1: Upper right of battery pointing upwards with label 'I' next to it
        battery_arrow_start = battery.get_center() + np.array([0.3, 1, 0])
        battery_arrow_end = battery_arrow_start + UP * 0.6
        battery_arrow = Arrow(
            start=battery_arrow_start,
            end=battery_arrow_end,
            buff=0,
            color=RED_A,
            stroke_width=3
        ).set_color(RED_A)
        battery_arrow.fix_in_frame()
        battery_I_label = Tex("I", font_size=32, color=RED_A).set_color(RED_A)
        battery_I_label.fix_in_frame()
        battery_I_label.next_to(battery_arrow, RIGHT, buff=0.2)
        
        # Arrow 2: To the left of the wire between resistor and capacitor, with label I to the right
        # The wire between resistor and capacitor is wire_right_mid1
        resistor_cap_midpoint = (resistor.get_bottom() + circuit_capacitor.get_top()) / 2
        resistor_cap_arrow_start = resistor_cap_midpoint + LEFT * 0.3  + UP*0.5
        resistor_cap_arrow_end = resistor_cap_arrow_start + DOWN * 0.6
        resistor_cap_arrow = Arrow(
            start=resistor_cap_arrow_start,
            end=resistor_cap_arrow_end,
            buff=0,
            color=RED_A,
            stroke_width=3
        ).set_color(RED_A)
        resistor_cap_arrow.fix_in_frame()
        resistor_cap_I_label = Tex("I", font_size=32, color=RED_A).set_color(RED_A)
        resistor_cap_I_label.fix_in_frame()
        resistor_cap_I_label.next_to(resistor_cap_arrow, LEFT, buff=0.2)
        
        # Arrow 3: On the lowest horizontal wire going from right to left with label I above it
        # The lowest horizontal wire is wire_bottom_horizontal
        bottom_wire_center = wire_bottom_horizontal.get_center()
        bottom_arrow_start = bottom_wire_center + RIGHT * 0.4 + UP * 0.3
        bottom_arrow_end = bottom_arrow_start + LEFT * 0.6
        bottom_arrow = Arrow(
            start=bottom_arrow_start,
            end=bottom_arrow_end,
            buff=0,
            color=RED_A,
            stroke_width=3
        ).set_color(RED_A)
        bottom_arrow.fix_in_frame()
        bottom_I_label = Tex("I", font_size=32, color=RED_A).set_color(RED_A)
        bottom_I_label.fix_in_frame()
        bottom_I_label.next_to(bottom_arrow, UP, buff=0.2)
        
        self.play(
            DrawBorderThenFill(battery_arrow),
            FadeIn(battery_I_label),
            DrawBorderThenFill(resistor_cap_arrow),
            FadeIn(resistor_cap_I_label),
            DrawBorderThenFill(bottom_arrow),
            FadeIn(bottom_I_label),
            run_time=1.5
        )  # ⏱️ t = 1:06.00
        self.wait(3.5)  # ⏱️ t = 1:07.50
        self.play(FlashAround(resistor))  # ⏱️ t = 1:11.00
        self.play(FlashAround(circuit_capacitor))  # ⏱️ t = 1:12.00
        self.play(FlashAround(battery))  # ⏱️ t = 1:13.00
        # Fade these out
        current_arrows_group = VGroup(
            battery_arrow, battery_I_label,
            resistor_cap_arrow, resistor_cap_I_label,
            bottom_arrow, bottom_I_label
        )
        self.wait(0.5)  # ⏱️ t = 1:14.00
        self.play(FadeOut(current_arrows_group), run_time=1)  # ⏱️ t = 1:14.50
        # self.wait(0.5)
        
        # Transform Kirchhoff's Current Law text to Kirchhoff's Voltage Law
        kirchhoff_voltage_law = TexText("Kirchhoff's Voltage Law", font_size=40, color=WHITE).set_color(TEAL)
        kirchhoff_voltage_law.fix_in_frame()
        kirchhoff_voltage_law.move_to(kirchhoff_current_law.get_center())
        
        self.play(
            ReplacementTransform(kirchhoff_current_law, kirchhoff_voltage_law),
            run_time=1.0
        )  # ⏱️ t = 1:15.50
        self.wait(5.5)  # ⏱️ t = 1:16.50
        
        # Flash around V_0 label by the battery, write V_0 = below the K voltage law label
        self.play(FlashAround(v0_label, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 1:22.00
        # self.wait(0.3)
        
        v0_equals = Tex(r"V_0 =", font_size=36, color=WHITE)
        v0_equals.fix_in_frame()
        v0_equals.set_color_by_tex("V_0", TEAL)
        v0_equals.next_to(kirchhoff_voltage_law, DOWN, buff=0.4).shift(LEFT)
        
        self.play(FadeInByLetter(v0_equals), run_time=1.0)  # ⏱️ t = 1:23.00
        self.wait(0.5)  # ⏱️ t = 1:24.00
        
        # Flash around resistor, simultaneously write V_R to the left of resistor and V_R to the right of V_0 =
        self.play(FlashAround(resistor, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 1:24.50
        
        # V_R label next to resistor
        v_r_circuit_label = Tex(r"V_R", font_size=32, color=WHITE).set_color(TEAL)
        v_r_circuit_label.fix_in_frame()
        v_r_circuit_label[1].set_color(PURPLE)
        v_r_circuit_label.next_to(resistor, LEFT, buff=0.3)
        
        # V_R in equation
        v_r_equation = Tex(r"V_R", font_size=36, color=WHITE).set_color(TEAL)
        v_r_equation.fix_in_frame()
        v_r_equation[1].set_color(PURPLE)
        v_r_equation.next_to(v0_equals, RIGHT, buff=0.2)
        
        self.play(
            FadeIn(v_r_circuit_label),
            FadeInByLetter(v_r_equation),
            run_time=1.0
        )  # ⏱️ t = 1:25.50
        self.wait(1)  # ⏱️ t = 1:26.50
        
        # Flash around capacitor, simultaneously write V to the left of capacitor and + V to the right of V_0 = V_R
        self.play(FlashAround(circuit_capacitor, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 1:27.50
        
        # V label next to capacitor
        v_cap_circuit_label = Tex(r"V", font_size=32, color=WHITE)
        v_cap_circuit_label.fix_in_frame()
        v_cap_circuit_label.set_color(TEAL)
        v_cap_circuit_label.next_to(circuit_capacitor, LEFT, buff=0.3)
        
        # + V in equation
        plus_v_equation = Tex(r"+\text{ } V", font_size=36, color=WHITE)
        plus_v_equation.fix_in_frame()
        plus_v_equation.set_color_by_tex("V", TEAL)
        plus_v_equation.next_to(v_r_equation, RIGHT, buff=0.2)
        
        self.play(
            FadeIn(v_cap_circuit_label),
            FadeInByLetter(plus_v_equation),
            run_time=1.0
        )  # ⏱️ t = 1:28.50
        self.wait(1.5)  # ⏱️ t = 1:29.50
        
        # Transform the equation V_0 = V_R + V into V_0 = V_R(t) + V(t)
        equation_group = VGroup(v0_equals, v_r_equation, plus_v_equation)
        v0_equals_new = Tex(r"V_0 =", font_size=36, color=WHITE)
        v0_equals_new.fix_in_frame()
        v0_equals_new.set_color_by_tex("V_0", TEAL)
        v0_equals_new.move_to(v0_equals.get_center())
        
        v_r_t_equation = Tex(r"V_R(t)", font_size=36, color=WHITE, isolate=["t"]).set_color(TEAL)
        v_r_t_equation.fix_in_frame()
        v_r_t_equation[1].set_color(PURPLE)
        v_r_t_equation[3].set_color(PURPLE_A)
        # v_r_t_equation.set_color_by_tex("t", PURPLE_A)  # Color the t part
        v_r_t_equation.next_to(v0_equals_new, RIGHT, buff=0.2)
        
        plus_v_t_equation = Tex(r"+\text{ } V(t)", font_size=36, color=WHITE, isolate=["t"]).set_color(TEAL)
        plus_v_t_equation.fix_in_frame()
        # plus_v_t_equation.set_color_by_tex("V", TEAL)
        plus_v_t_equation.set_color_by_tex("t", PURPLE_A)  # Color the t part
        plus_v_t_equation.next_to(v_r_t_equation, RIGHT, buff=0.2)
        
        self.play(
            ReplacementTransform(v0_equals, v0_equals_new),
            ReplacementTransform(v_r_equation, v_r_t_equation),
            ReplacementTransform(plus_v_equation, plus_v_t_equation),
            run_time=1.5
        )  # ⏱️ t = 1:31.00
        self.wait(1.5)  # ⏱️ t = 1:32.50
        
        # FadeOutByLetter the Kirchhoff's Voltage Law text
        self.play(FadeOutByLetter(kirchhoff_voltage_law), run_time=1)  # ⏱️ t = 1:34.00
        # self.wait(0.3)
        
        # Shift up the V_0 = V_R(t) + V(t) equation
        equation_group_final = VGroup(v0_equals_new, v_r_t_equation, plus_v_t_equation)
        self.play(
            equation_group_final.animate.shift(UP * 2),
            run_time=1
        )  # ⏱️ t = 1:35.00
        self.wait(2)  # ⏱️ t = 1:36.00
        
        # Flash around the equation
        self.play(FlashAround(equation_group_final, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 1:38.00
        self.wait(0.3)  # ⏱️ t = 1:39.00
        
        # Flash around "Already known" caption and points below it
        self.play(FlashAround(already_known_group, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 1:39.30
        self.wait(0.5)  # ⏱️ t = 1:40.30
        
        # Flash around "We want" text and points below it
        self.play(FlashAround(we_want_group, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 1:40.80
        self.wait(4.2)  # ⏱️ t = 1:41.80
        
        # Write C = Q/V below the V_0 = V_R(t) + V(t) equation
        c_equals_q_v = Tex(r"C = \frac{Q(t)}{V(t)}", font_size=36, color=WHITE)
        c_equals_q_v.fix_in_frame()
        c_equals_q_v[0].set_color(BLUE_B)
        c_equals_q_v[2:4].set_color(vibrant_red)
        c_equals_q_v[4].set_color(PURPLE_A)
        c_equals_q_v[5].set_color(vibrant_red)
        c_equals_q_v[7:9].set_color(TEAL)
        c_equals_q_v[10].set_color(TEAL)
        c_equals_q_v[9].set_color(PURPLE_A)
        # c_equals_q_v.set_color_by_tex("C", BLUE_B)
        # c_equals_q_v.set_color_by_tex("Q", vibrant_red)
        # c_equals_q_v.set_color_by_tex("V", TEAL)
        c_equals_q_v.next_to(equation_group_final, DOWN, buff=0.4)
        
        self.play(FadeInByLetter(c_equals_q_v), run_time=1.0)  # ⏱️ t = 1:46.00
        self.wait(4.5)  # ⏱️ t = 1:47.00
        
        # Transform it to show V = Q/C
        v_equals_q_c = Tex(r"V(t) = \frac{Q(t)}{C}", font_size=36, color=WHITE)
        v_equals_q_c.fix_in_frame()
        v_equals_q_c[0:4].set_color(TEAL)
        v_equals_q_c[2].set_color(PURPLE_A)
        v_equals_q_c[5:9].set_color(vibrant_red)
        v_equals_q_c[7].set_color(PURPLE_A)
        v_equals_q_c[10].set_color(BLUE_B)
        # v_equals_q_c.set_color_by_tex("Q", vibrant_red)
        # v_equals_q_c.set_color_by_tex("C", BLUE_B)
        v_equals_q_c.move_to(c_equals_q_v.get_center())
        
        self.play(ReplacementTransform(c_equals_q_v, v_equals_q_c), run_time=1.0)  # ⏱️ t = 1:51.50
        self.wait(1)  # ⏱️ t = 1:52.50
        
        # Transform the equation above to show V_0 = V_R(t) + \frac{Q(t)}{C}
        # First, create the new equation parts
        v0_equals_final = Tex(r"V_0 =", font_size=36, color=WHITE)
        v0_equals_final.fix_in_frame()
        v0_equals_final.set_color_by_tex("V_0", TEAL)
        v0_equals_final.move_to(v0_equals_new.get_center())
        
        v_r_t_final = Tex(r"V_R(t)", font_size=36, color=WHITE, isolate=["t"]).set_color(TEAL)
        v_r_t_final.fix_in_frame()
        v_r_t_final[1].set_color(PURPLE)
        v_r_t_final[3].set_color(PURPLE_A)
        v_r_t_final.next_to(v0_equals_final, RIGHT, buff=0.2)
        
        plus_q_t_c = Tex(r"+\text{ }\frac{Q(t)}{C}", font_size=36, color=WHITE, isolate=["t", "Q"])
        plus_q_t_c.fix_in_frame()
        plus_q_t_c[1:3].set_color(vibrant_red)
        plus_q_t_c[4].set_color(vibrant_red)
        # plus_q_t_c.set_color_by_tex("Q", vibrant_red)
        plus_q_t_c.set_color_by_tex("C", BLUE_B)
        plus_q_t_c.set_color_by_tex("t", PURPLE_A)
        plus_q_t_c.next_to(v_r_t_final, RIGHT, buff=0.2)
        
        self.play(
            ReplacementTransform(v0_equals_new, v0_equals_final),
            ReplacementTransform(v_r_t_equation, v_r_t_final),
            ReplacementTransform(plus_v_t_equation, plus_q_t_c),
            run_time=1.5
        )  # ⏱️ t = 1:53.50
        self.wait(0.5)  # ⏱️ t = 1:55.00
        
        # FadeOutByLetter the V = Q/C equation
        self.play(FadeOutByLetter(v_equals_q_c), run_time=1.0)  # ⏱️ t = 1:55.50
        self.wait(3.0)  # ⏱️ t = 1:56.50
        self.play(FlashAround(v_r_t_final))  # ⏱️ t = 1:59.50
        self.wait(0.5)  # ⏱️ t = 2:00.50
        # Fade in V_R = I R below the equation
        v_r_equals_i_r = Tex(r"V_R(t) = I(t) R", font_size=36, color=WHITE)
        v_r_equals_i_r.fix_in_frame()
        v_r_equals_i_r[0:5].set_color(TEAL)
        v_r_equals_i_r[1].set_color(PURPLE)  # R subscript
        v_r_equals_i_r[3].set_color(PURPLE_A)
        v_r_equals_i_r[6:10].set_color(RED_A)
        v_r_equals_i_r[8].set_color(PURPLE_A)
        v_r_equals_i_r[10].set_color(PURPLE)
        v_r_equals_i_r.next_to(equation_group_final, DOWN, buff=0.4)
        
        self.play(FadeInByLetter(v_r_equals_i_r), run_time=1.0)  # ⏱️ t = 2:01.00
        self.wait(5)  # ⏱️ t = 2:02.00
        
        # Transform V_R = I R into V_R = dQ(t)/dt R
        v_r_equals_deq_det_r = Tex(r"V_R(t) = \frac{\Delta Q(t)}{\Delta t} R", font_size=36, color=WHITE, isolate=["t", "Q"])
        v_r_equals_deq_det_r.fix_in_frame()
        v_r_equals_deq_det_r[0:5].set_color(TEAL)
        v_r_equals_deq_det_r[1].set_color(PURPLE)  # R subscript
        v_r_equals_deq_det_r[3].set_color(PURPLE_A)
        v_r_equals_deq_det_r[7:11].set_color(vibrant_red)
        v_r_equals_deq_det_r[9].set_color(PURPLE_A)
        v_r_equals_deq_det_r[13].set_color(PURPLE_A)
        v_r_equals_deq_det_r[14].set_color(PURPLE)
        # v_r_equals_dq_dt_r.set_color_by_tex("Q", vibrant_red)
        # v_r_equals_dq_dt_r.set_color_by_tex("t", PURPLE_A)
        # v_r_equals_dq_dt_r.set_color_by_tex("R", PURPLE)
        v_r_equals_deq_det_r.move_to(v_r_equals_i_r.get_center())
        
        self.play(ReplacementTransform(v_r_equals_i_r, v_r_equals_deq_det_r), run_time=1.5)  # ⏱️ t = 2:07.00
        self.wait(3)  # ⏱️ t = 2:08.50
        v_r_equals_dq_dt_r = Tex(r"V_R(t) = \frac{dQ(t)}{dt} R", font_size=36, color=WHITE, isolate=["t", "Q"])
        v_r_equals_dq_dt_r.fix_in_frame()
        v_r_equals_dq_dt_r[0:5].set_color(TEAL)
        v_r_equals_dq_dt_r[1].set_color(PURPLE)  # R subscript
        v_r_equals_dq_dt_r[3].set_color(PURPLE_A)
        v_r_equals_dq_dt_r[7:11].set_color(vibrant_red)
        v_r_equals_dq_dt_r[9].set_color(PURPLE_A)
        v_r_equals_dq_dt_r[13].set_color(PURPLE_A)
        v_r_equals_dq_dt_r[14].set_color(PURPLE)
        # v_r_equals_dq_dt_r.set_color_by_tex("Q", vibrant_red)
        # v_r_equals_dq_dt_r.set_color_by_tex("t", PURPLE_A)
        # v_r_equals_dq_dt_r.set_color_by_tex("R", PURPLE)
        v_r_equals_dq_dt_r.move_to(v_r_equals_i_r.get_center())
        
        self.play(ReplacementTransform(v_r_equals_deq_det_r, v_r_equals_dq_dt_r), run_time=1.5)  # ⏱️ t = 2:11.50

        self.wait(2.5)  # ⏱️ t = 2:13.00
        # Flash around Q(t) within V_R = dQ(t)/dt R equation
        # Use indexing to select Q - it should be in the fraction
        try:
            q_t_in_vr = v_r_equals_dq_dt_r["Q"]
        except:
            q_t_in_vr = v_r_equals_dq_dt_r.get_parts_by_tex("Q")
            if len(q_t_in_vr) == 0:
                q_t_in_vr = v_r_equals_dq_dt_r
        if not isinstance(q_t_in_vr, VGroup):
            q_t_in_vr = VGroup(q_t_in_vr)
        self.play(FlashAround(q_t_in_vr, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 2:15.50
        self.wait(1.5)  # ⏱️ t = 2:16.50
        
        # Flash around Q(t) within \frac{Q(t)}{C}
        try:
            q_t_in_c = plus_q_t_c["Q"]
        except:
            q_t_in_c = plus_q_t_c.get_parts_by_tex("Q")
            if len(q_t_in_c) == 0:
                q_t_in_c = plus_q_t_c
        if not isinstance(q_t_in_c, VGroup):
            q_t_in_c = VGroup(q_t_in_c)
        self.play(FlashAround(q_t_in_c, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 2:18.00
        self.wait(0.5)  # ⏱️ t = 2:19.00
        
        # Fade back in the three arrows with I labels and Kirchhoff's Current Law text
        kirchhoff_current_law_reappear = TexText("Kirchhoff's Current Law", font_size=40, color=WHITE).set_color(RED_A)
        kirchhoff_current_law_reappear.fix_in_frame()
        kirchhoff_current_law_reappear.next_to(v_r_equals_dq_dt_r, DOWN, buff=0.4)
        
        self.play(
            FadeIn(battery_arrow),
            FadeIn(battery_I_label),
            FadeIn(resistor_cap_arrow),
            FadeIn(resistor_cap_I_label),
            FadeIn(bottom_arrow),
            FadeIn(bottom_I_label),
            FadeInByLetter(kirchhoff_current_law_reappear),
            run_time=1.5
        )  # ⏱️ t = 2:19.50
        self.wait(3.5)  # ⏱️ t = 2:21.00

        # Flash around Q(t) in \frac{Q(t)}{C} and capacitor simultaneously
        self.play(
            FlashAround(q_t_in_c, color=YELLOW, stroke_width=5, run_time=1.0),
            FlashAround(circuit_capacitor, color=YELLOW, stroke_width=5, run_time=1.0)
        )  # ⏱️ t = 2:24.50
        self.wait(2)  # ⏱️ t = 2:25.50
        
        # Flash around Q(t) in V_R equation and resistor simultaneously
        self.play(
            FlashAround(q_t_in_vr, color=YELLOW, stroke_width=5, run_time=1.0),
            FlashAround(resistor, color=YELLOW, stroke_width=5, run_time=1.0)
        )  # ⏱️ t = 2:27.50
        self.wait(2.5)  # ⏱️ t = 2:28.50
        

        
        # Transform the equation to V_0 = R dQ(t)/dt + \frac{Q(t)}{C}
        v0_equals_final2 = Tex(r"V_0 =", font_size=36, color=WHITE)
        v0_equals_final2.fix_in_frame()
        v0_equals_final2.set_color_by_tex("V_0", TEAL)
        v0_equals_final2.move_to(v0_equals_final.get_center())
        
        r_dq_dt = Tex(r"R \frac{dQ(t)}{dt}", font_size=36, color=WHITE, isolate=["t", "Q"])
        r_dq_dt.fix_in_frame()
        r_dq_dt[3].set_color(vibrant_red)
        r_dq_dt[5].set_color(vibrant_red)
        r_dq_dt.set_color_by_tex("R", PURPLE)
        r_dq_dt.set_color_by_tex("Q", vibrant_red)
        r_dq_dt.set_color_by_tex("t", PURPLE_A)
        r_dq_dt.next_to(v0_equals_final2, RIGHT, buff=0.2)
        
        plus_q_t_c_final = Tex(r"+\text{ }\frac{Q(t)}{C}", font_size=36, color=WHITE, isolate=["t", "Q"])
        plus_q_t_c_final.fix_in_frame()
        plus_q_t_c_final[2].set_color(vibrant_red)
        plus_q_t_c_final[4].set_color(vibrant_red)
        plus_q_t_c_final.set_color_by_tex("Q", vibrant_red)
        plus_q_t_c_final.set_color_by_tex("C", BLUE_B)
        plus_q_t_c_final.set_color_by_tex("t", PURPLE_A)
        plus_q_t_c_final.next_to(r_dq_dt, RIGHT, buff=0.2)
        
        self.play(
            ReplacementTransform(v0_equals_final, v0_equals_final2),
            ReplacementTransform(v_r_t_final, r_dq_dt),
            ReplacementTransform(plus_q_t_c, plus_q_t_c_final),
            run_time=1.5
        )  # ⏱️ t = 2:31.00
        # self.wait(1.0)
        
        # # Flash around both Q(t) in the equation and Charge Q(t) in top right
        final_equation_group = VGroup(v0_equals_final2, r_dq_dt, plus_q_t_c_final)
        # q_t_in_equation = VGroup()
        # # Get Q from both parts using indexing
        # try:
        #     q_t_in_r_dq = r_dq_dt["Q"]
        #     if not isinstance(q_t_in_r_dq, VGroup):
        #         q_t_in_r_dq = VGroup(q_t_in_r_dq)
        #     q_t_in_equation.add(*q_t_in_r_dq)
        # except:
        #     q_t_in_r_dq = r_dq_dt.get_parts_by_tex("Q")
        #     if len(q_t_in_r_dq) > 0:
        #         q_t_in_equation.add(*q_t_in_r_dq)
        
        # try:
        #     q_t_in_c_final = plus_q_t_c_final["Q"]
        #     if not isinstance(q_t_in_c_final, VGroup):
        #         q_t_in_c_final = VGroup(q_t_in_c_final)
        #     q_t_in_equation.add(*q_t_in_c_final)
        # except:
        #     q_t_in_c_final = plus_q_t_c_final.get_parts_by_tex("Q")
        #     if len(q_t_in_c_final) > 0:
        #         q_t_in_equation.add(*q_t_in_c_final)
        
        # if len(q_t_in_equation) == 0:
        #     q_t_in_equation = final_equation_group
        
        self.play(
            FlashAround(r_dq_dt[2], color=YELLOW, stroke_width=5, run_time=1.0),
            FlashAround(plus_q_t_c_final[1], color=YELLOW, stroke_width=5, run_time=1.0),
            FlashAround(charge_label_new, color=YELLOW, stroke_width=5, run_time=1.0)
        )  # ⏱️ t = 2:32.50
        self.wait(5.0)  # ⏱️ t = 2:33.50
        
        # FadeOutByLetter: Kirchhoff's Current Law text, current arrows and labels, and V_R = dQ/dt R
        current_arrows_group = VGroup(
            battery_arrow, battery_I_label,
            resistor_cap_arrow, resistor_cap_I_label,
            bottom_arrow, bottom_I_label
        )
        self.play(
            FadeOutByLetter(kirchhoff_current_law_reappear),
            FadeOut(current_arrows_group),
            FadeOutByLetter(v_r_equals_dq_dt_r),
            FadeOut(v_r_circuit_label),
            FadeOut(v_cap_circuit_label),
            run_time=1
        )  # ⏱️ t = 2:38.50
        # self.wait(0.5)
        self.play(
            final_equation_group.animate.shift(UP * 1.0),
            run_time=1
        )  # ⏱️ t = 2:39.50
        
        # FlashAround the differential equation, shift it up by 1
        self.play(FlashAround(final_equation_group, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 2:40.50
        # self.wait(0.3)

        # self.wait(0.3)
        
        # Write "First order differential equation" below it
        first_order_text = TexText("First order differential equation", font_size=32, color=WHITE)
        first_order_text.fix_in_frame()
        first_order_text.next_to(final_equation_group, DOWN, buff=0.4)
        
        self.play(FadeInByLetter(first_order_text), run_time=1.0)  # ⏱️ t = 2:41.50
        self.wait(1.5)  # ⏱️ t = 2:42.50
        self.play(
            FlashAround(r_dq_dt[2], color=YELLOW, stroke_width=5, run_time=1.0),
            FlashAround(plus_q_t_c_final[1], color=YELLOW, stroke_width=5, run_time=1.0),
            FlashAround(charge_label_new, color=YELLOW, stroke_width=5, run_time=1.0)
        )  # ⏱️ t = 2:44.00
        # Write "Many guides on YT already" below this
        yt_guides_text = TexText("Many guides on YT already", font_size=28, color=GREY_A)
        yt_guides_text.fix_in_frame()
        yt_guides_text.next_to(first_order_text, DOWN, buff=0.3)
        self.wait(8)  # ⏱️ t = 2:45.00
        self.play(FadeInByLetter(yt_guides_text), run_time=1.0)  # ⏱️ t = 2:53.00
        self.wait(2.5)  # ⏱️ t = 2:54.00
        
        # Fade out both texts
            
        self.play(
            FadeOut(first_order_text),
            FadeOut(yt_guides_text),
            run_time=1
        )  # ⏱️ t = 2:56.50
        self.wait(3.5)  # ⏱️ t = 2:57.50
        
        # Draw parenthesis } below the right hand side of the equation
        right_hand_side = VGroup(r_dq_dt, plus_q_t_c_final)
        curly_brace_goal = Tex(r"\}", font_size=200, color=WHITE).rotate(-PI/2)
        curly_brace_goal.fix_in_frame()
        curly_brace_goal.next_to(right_hand_side, DOWN, buff=0.2)
        # Center it horizontally with the right hand side
        curly_brace_goal.move_to(np.array([right_hand_side.get_center()[0], curly_brace_goal.get_center()[1], 0]))
        
        # Write "Goal: turn into d/dt (…)" below the parenthesis
        goal_text = TexText("Goal: turn into $\\frac{d}{dt}(\\ldots)$", font_size=36, color=WHITE)
        goal_text.fix_in_frame()
        goal_text[16].set_color(PURPLE_A)
        goal_text.next_to(curly_brace_goal, DOWN, buff=0.2)
        
        self.play(
            DrawBorderThenFill(curly_brace_goal)
        )  # ⏱️ t = 3:01.00
        self.wait(0.5)  # ⏱️ t = 3:02.00
        self.play(
            FadeInByLetter(goal_text),
            run_time=1.0
        )  # ⏱️ t = 3:02.50
        self.wait(1.0)  # ⏱️ t = 3:03.50
        
        # Transform the equation to show V_0/R = dQ(t)/dt + \frac{1}{RC} Q(t)
        v0_over_r_equals = Tex(r"\frac{V_0}{R} =", font_size=36, color=WHITE)
        v0_over_r_equals.fix_in_frame()
        v0_over_r_equals[0:2].set_color(TEAL)
        # v0_over_r_equals.set_color_by_tex("V_0", TEAL)
        v0_over_r_equals.set_color_by_tex("R", PURPLE)
        v0_over_r_equals.move_to(v0_equals_final2.get_center())
        
        dq_dt_term = Tex(r"\frac{dQ(t)}{dt}", font_size=36, color=WHITE, isolate=["t", "Q"])
        dq_dt_term.fix_in_frame()
        dq_dt_term[2].set_color(vibrant_red)
        dq_dt_term[4].set_color(vibrant_red)
        dq_dt_term.set_color_by_tex("Q", vibrant_red)
        dq_dt_term.set_color_by_tex("t", PURPLE_A)
        dq_dt_term.next_to(v0_over_r_equals, RIGHT, buff=0.2)
        
        plus_one_over_rc_q = Tex(r"+\text{ }\frac{1}{RC} Q(t)", font_size=36, color=WHITE, isolate=["t", "Q", "RC"])
        plus_one_over_rc_q.fix_in_frame()
        plus_one_over_rc_q[3].set_color(PURPLE)
        plus_one_over_rc_q[4].set_color(BLUE_B)
        plus_one_over_rc_q[6].set_color(vibrant_red)
        plus_one_over_rc_q[8].set_color(vibrant_red)
        plus_one_over_rc_q.set_color_by_tex("Q", vibrant_red)
        plus_one_over_rc_q.set_color_by_tex("t", PURPLE_A)
        # plus_one_over_rc_q.set_color_by_tex("RC", GREEN)
        plus_one_over_rc_q.next_to(dq_dt_term, RIGHT, buff=0.2)
        self.wait(4.5)  # ⏱️ t = 3:04.50
        self.play(
            ReplacementTransform(v0_equals_final2, v0_over_r_equals),
            ReplacementTransform(r_dq_dt, dq_dt_term),
            ReplacementTransform(plus_q_t_c_final, plus_one_over_rc_q),
            run_time=1.5
        )  # ⏱️ t = 3:09.00
        self.wait(7.5)  # ⏱️ t = 3:10.50
        
        # Write "Integrating factor IF:" below the Goal text
        if_label = TexText("Integrating factor IF:", font_size=36, color=WHITE)
        if_label.fix_in_frame()
        if_label.next_to(goal_text, DOWN, buff=0.4).shift(0.7*LEFT)
        
        # Write e^{\int 1/RC dt} next to it
        if_expression = Tex(r"e^{\int \frac{1}{RC} dt}", font_size=36, color=WHITE, isolate=["RC"])
        if_expression.fix_in_frame()
        if_expression[4].set_color(PURPLE)
        if_expression[5].set_color(BLUE_B)
        if_expression[7].set_color(PURPLE_A)
        # if_expression.set_color_by_tex("RC", GREEN)
        if_expression.next_to(if_label, RIGHT, buff=0.3)
        
        self.play(
            FadeInByLetter(if_label),
            FadeInByLetter(if_expression),
            run_time=1.0
        )  # ⏱️ t = 3:18.00
        self.wait(2)  # ⏱️ t = 3:19.00
        
        # FlashAround 1/RC in IF and simultaneously in the differential equation
        # try:
        #     one_over_rc_in_if = if_expression["RC"]
        #     if not isinstance(one_over_rc_in_if, VGroup):
        #         one_over_rc_in_if = VGroup(one_over_rc_in_if)
        # except:
        #     one_over_rc_in_if = if_expression.get_parts_by_tex("RC")
        #     if len(one_over_rc_in_if) == 0:
        #         one_over_rc_in_if = if_expression
        
        # try:
        #     one_over_rc_in_eq = plus_one_over_rc_q["RC"]
        #     if not isinstance(one_over_rc_in_eq, VGroup):
        #         one_over_rc_in_eq = VGroup(one_over_rc_in_eq)
        # except:
        #     one_over_rc_in_eq = plus_one_over_rc_q.get_parts_by_tex("RC")
        #     if len(one_over_rc_in_eq) == 0:
        #         one_over_rc_in_eq = plus_one_over_rc_q
        
        self.play(
            FlashAround(plus_one_over_rc_q[1:5], color=YELLOW, stroke_width=5, run_time=1.0),
            FlashAround(if_expression[2:6], color=YELLOW, stroke_width=5, run_time=1.0)
        )  # ⏱️ t = 3:21.00
        self.wait(5.5)  # ⏱️ t = 3:22.00
        self.play(FlashAround(if_expression))  # ⏱️ t = 3:27.50
        self.wait(5.5)  # ⏱️ t = 3:28.50
        self.play(FlashAround(if_expression[1:8]))  # ⏱️ t = 3:34.00
        self.wait(0.5)  # ⏱️ t = 3:35.00
        # Evaluate IF to show e^{1/RC t + a}
        if_evaluated = Tex(r"e^{\frac{t}{RC} + a}", font_size=36, color=WHITE, isolate=["RC"])
        if_evaluated.fix_in_frame()
        if_evaluated[1].set_color(PURPLE_A)
        if_evaluated[3].set_color(PURPLE)
        if_evaluated[4].set_color(BLUE_B)
        # if_evaluated.set_color_by_tex("RC", GREEN)
        if_evaluated.move_to(if_expression.get_center())
        
        self.play(ReplacementTransform(if_expression, if_evaluated), run_time=1.0)  # ⏱️ t = 3:35.50
        self.wait(5.5)  # ⏱️ t = 3:36.50
        
        # Transform to e^t/RC e^a
        if_separated = Tex(r"e^{\frac{t}{RC}} e^{a}", font_size=36, color=WHITE, isolate=["RC"])
        if_separated.fix_in_frame()
        if_separated[1].set_color(PURPLE_A)
        if_separated[3].set_color(PURPLE)
        if_separated[4].set_color(BLUE_B)
        # if_separated.set_color_by_tex("RC", GREEN)
        if_separated.move_to(if_evaluated.get_center())
        
        self.play(ReplacementTransform(if_evaluated, if_separated), run_time=1.0)  # ⏱️ t = 3:42.00
        self.wait(0.5)  # ⏱️ t = 3:43.00
        
        # Transform to Be^t/RC
        if_final = Tex(r"B e^{\frac{t}{RC}}", font_size=36, color=WHITE, isolate=["RC", "B"])
        if_final.fix_in_frame()
        if_final[2].set_color(PURPLE_A)
        if_final[4].set_color(PURPLE)
        if_final[5].set_color(BLUE_B)
        # if_final.set_color_by_tex("RC", GREEN)
        # if_final.set_color_by_tex("B", YELLOW)
        if_final.move_to(if_separated.get_center())
        
        self.play(ReplacementTransform(if_separated, if_final), run_time=1.0)  # ⏱️ t = 3:43.50
        self.wait(3)  # ⏱️ t = 3:44.50
        
        # FlashAround the differential equation
        # First, create a single equation mobject from the three parts
        diff_eq_group = VGroup(v0_over_r_equals, dq_dt_term, plus_one_over_rc_q)
        # diff_eq_1 = Tex(r"\frac{V_0}{R} = \frac{dQ(t)}{dt} + \frac{1}{RC} Q(t)", font_size=36, color=WHITE)
        # diff_eq_1.fix_in_frame()
        # # Color coding using indices - need to test actual indices
        # # V_0: indices 0-2 (V, _, 0)
        # diff_eq_1[0:3].set_color(TEAL)
        # # R: index 3
        # diff_eq_1[3].set_color(PURPLE)
        # Q and t indices need to be determined by testing
        # diff_eq_1.move_to(diff_eq_group.get_center())
        
        # self.play(
        #     ReplacementTransform(diff_eq_group, diff_eq_1),
        #     run_time=0.5
        # )
        # self.wait(0.3)
        
        self.play(FlashAround(diff_eq_group, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 3:47.50
        self.wait(0.5)  # ⏱️ t = 3:48.50
        
        # Transform to have Be^t/RC in front of each component
        diff_eq_2 = Tex(r"B e^{\frac{t}{RC}} \frac{V_0}{R} = B e^{\frac{t}{RC}} \frac{dQ(t)}{dt} + B e^{\frac{t}{RC}} \frac{1}{RC} Q(t)", font_size=36, color=WHITE)
        diff_eq_2.fix_in_frame()
        # Color coding using indices
        # B's: indices 0, 12, 24 (approximately - may need adjustment)
        # diff_eq_2[0].set_color(YELLOW)
        # diff_eq_2[12].set_color(YELLOW)
        # diff_eq_2[24].set_color(YELLOW)
        # V_0: first occurrence around index 6-8 (V, _, 0)
        diff_eq_2[6:8].set_color(TEAL)
        # R's: indices 9, 19, 29 (approximately)
        diff_eq_2[9].set_color(PURPLE)
        diff_eq_2[15].set_color(PURPLE)
        diff_eq_2[30].set_color(PURPLE)
        diff_eq_2[34].set_color(PURPLE)
        # Q's: in dQ(t) around index 15, in Q(t) around index 32
        diff_eq_2[18:20].set_color(vibrant_red)
        diff_eq_2[21].set_color(vibrant_red)
        diff_eq_2[36:38].set_color(vibrant_red)
        diff_eq_2[39].set_color(vibrant_red)
        # t's: in (t) around indices 16, 33
        diff_eq_2[2].set_color(PURPLE_A)
        diff_eq_2[13].set_color(PURPLE_A)
        diff_eq_2[20].set_color(PURPLE_A)
        diff_eq_2[24].set_color(PURPLE_A)
        diff_eq_2[28].set_color(PURPLE_A)
        diff_eq_2[38].set_color(PURPLE_A)
        # C in RC: indices 11, 21, 31 (approximately)
        # diff_eq_2[11].set_color(BLUE_B)
        diff_eq_2[16].set_color(BLUE_B)
        diff_eq_2[31].set_color(BLUE_B)
        diff_eq_2[35].set_color(BLUE_B)
        diff_eq_2[4].set_color(PURPLE)
        diff_eq_2[5].set_color(BLUE_B)
        diff_eq_2.move_to(diff_eq_group.get_center())
        
        self.play(ReplacementTransform(diff_eq_group, diff_eq_2), run_time=1.5)  # ⏱️ t = 3:49.00
        self.wait(1)  # ⏱️ t = 3:50.50
        
        # FlashAround the three B coefficients
        # B's should be at indices 0, 12, 24 approximately - may need adjustment
        # try:
        b_coeffs = VGroup(diff_eq_2[0], diff_eq_2[11], diff_eq_2[26])
        # except:
        #     # Fallback: try to find B's by searching
        #     b_coeffs = VGroup()
        #     for i in range(min(30, len(diff_eq_2))):
        #         try:
        #             if 'B' in str(diff_eq_2[i]):
        #                 b_coeffs.add(diff_eq_2[i])
        #         except:
        #             pass
        
        self.play(FlashAround(diff_eq_2[0], color=YELLOW, stroke_width=5, run_time=1.0),FlashAround(diff_eq_2[11], color=YELLOW, stroke_width=5, run_time=1.0),FlashAround(diff_eq_2[26], color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 3:51.50
        # self.wait(0.3)
        
        # Draw red strikethrough through them
        strikethroughs = VGroup()
        for b_coeff in b_coeffs:
            strikethrough = Line(
                start=b_coeff.get_left() + LEFT * 0.1,
                end=b_coeff.get_right() + RIGHT * 0.1,
                stroke_color=RED,
                stroke_width=3
            )
            strikethrough.fix_in_frame()
            strikethrough.move_to(b_coeff.get_center())
            strikethroughs.add(strikethrough)
        
        self.play(DrawBorderThenFill(strikethroughs), run_time=0.5)  # ⏱️ t = 3:52.50
        self.wait(0.5)  # ⏱️ t = 3:53.00
        
        # Fade out strikethrough while transforming equation to remove B's
        diff_eq_3 = Tex(r"e^{\frac{t}{RC}} \frac{V_0}{R} = e^{\frac{t}{RC}} \frac{dQ(t)}{dt} + e^{\frac{t}{RC}} \frac{1}{RC} Q(t)", font_size=36, color=WHITE)
        diff_eq_3.fix_in_frame()

        # Color coding using indices
        # V_0: around index 5-7 (V, _, 0)
        diff_eq_3[5:7].set_color(TEAL)
        # R's: indices 9, 19, 29 (approximately)
        diff_eq_3[8].set_color(PURPLE)
        diff_eq_3[13].set_color(PURPLE)
        diff_eq_3[27].set_color(PURPLE)
        diff_eq_3[31].set_color(PURPLE)
        # Q's: in dQ(t) around index 15, in Q(t) around index 32
        diff_eq_3[16:18].set_color(vibrant_red)
        diff_eq_3[19].set_color(vibrant_red)
        diff_eq_3[33:35].set_color(vibrant_red)
        diff_eq_3[36].set_color(vibrant_red)
        # t's: in (t) around indices 16, 33
        diff_eq_3[1].set_color(PURPLE_A)
        diff_eq_3[11].set_color(PURPLE_A)
        diff_eq_3[18].set_color(PURPLE_A)
        diff_eq_3[22].set_color(PURPLE_A)
        diff_eq_3[28].set_color(PURPLE_A)
        diff_eq_3[35].set_color(PURPLE_A)
        # C in RC: indices 11, 21, 31 (approximately)
        # diff_eq_2[11].set_color(BLUE_B)
        diff_eq_3[14].set_color(BLUE_B)
        diff_eq_3[28].set_color(BLUE_B)
        diff_eq_3[32].set_color(BLUE_B)
        diff_eq_3[3].set_color(PURPLE)
        diff_eq_3[4].set_color(BLUE_B)
        diff_eq_3.move_to(diff_eq_2.get_center())
        
        self.play(
            FadeOut(strikethroughs),
            ReplacementTransform(diff_eq_2, diff_eq_3),
            run_time=1.5
        )  # ⏱️ t = 3:53.50
        self.wait(3.0)  # ⏱️ t = 3:55.00
        
        # FlashAround the right hand side of the differential equation
        # Right hand side starts after the = sign
        # equals_index = len(diff_eq_3) // 2  # Approximate
        # right_hand_side = diff_eq_3[equals_index+1:]
        self.play(FlashAround(diff_eq_3[10:50], color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 3:58.00
        # self.wait(0.3)
        
        # Fade out parenthesis and Goal text and everything below it
        items_to_fade = VGroup(curly_brace_goal, goal_text, if_label, if_final)
        self.play(FadeOut(items_to_fade), run_time=1)  # ⏱️ t = 3:59.00
        # self.wait(0.5)
        
        # Store the position of diff_eq_3 before writing diff_eq_4 below it
        old_equation_y = diff_eq_3.get_center()[1]
        old_right_hand_pos = right_hand_side.get_center()
        old_right_hand_width = right_hand_side.get_width()
        old_right_hand_height = right_hand_side.get_height()
        
        # Write the same differential equation but factorized to have d/dt (...) on the right
        # The factorized form should be: e^{t/RC} V_0/R = d/dt (e^{t/RC} Q(t))
        diff_eq_4 = Tex(r"e^{\frac{t}{RC}} \frac{V_0}{R} = \frac{d}{dt}\left(e^{\frac{t}{RC}} Q(t)\right)", font_size=36, color=WHITE)
        diff_eq_4.fix_in_frame()
        # Color coding using indices
        # V_0: around index 5-7 (V, _, 0)
        diff_eq_4[1].set_color(PURPLE_A)
        diff_eq_4[3].set_color(PURPLE)
        diff_eq_4[4].set_color(BLUE_B)
        diff_eq_4[5:7].set_color(TEAL)
        # R: index 8
        diff_eq_4[8].set_color(PURPLE)
        diff_eq_4[13].set_color(PURPLE_A)
        diff_eq_4[16].set_color(PURPLE_A)
        diff_eq_4[18].set_color(PURPLE)
        diff_eq_4[19].set_color(BLUE_B)
        diff_eq_4[20:22].set_color(vibrant_red)
        diff_eq_4[23].set_color(vibrant_red)
        # Q: in Q(t) around index 23
        # diff_eq_4[23].set_color(vibrant_red)
        # t's: in (t) around indices 10, 24
        diff_eq_4[22].set_color(PURPLE_A)
        # diff_eq_4[24].set_color(PURPLE_A)
        # C in RC: index 11
        # diff_eq_4[11].set_color(BLUE_B)
        diff_eq_4.next_to(diff_eq_3, DOWN, buff=0.4)
        
        self.play(FadeInByLetter(diff_eq_4), run_time=1.5)  # ⏱️ t = 4:00.00
        self.wait(2.5)  # ⏱️ t = 4:01.50
        
        # FlashAround the right hand side of the new equation
        # equals_index_new = len(diff_eq_4) // 2
        # right_hand_side_new = diff_eq_4[equals_index_new+1:]
        self.play(FlashAround(diff_eq_4[10:50], color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 4:04.00
        # self.wait(0.5)
        
        # FlashAround the right hand side of the equation above (the one before factorization)
        # Create a box at the stored position for flashing
        # old_right_hand_box = Rectangle(
        #     width=old_right_hand_width + 0.2,
        #     height=old_right_hand_height + 0.2,
        #     stroke_color=YELLOW,
        #     stroke_width=5,
        #     fill_opacity=0
        # )
        # old_right_hand_box.fix_in_frame()
        # old_right_hand_box.move_to(old_right_hand_pos)
        
        self.play(FlashAround(diff_eq_3[10:50], color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 4:05.00
        self.wait(4.5)  # ⏱️ t = 4:06.00
        
        # FadeOutByLetter diff_eq_3 and shift up diff_eq_4 to where diff_eq_3 was
        current_y = diff_eq_4.get_center()[1]
        # Shift up to where diff_eq_3 was
        shift_amount = old_equation_y - current_y
        
            # FadeOut(old_right_hand_box),
        self.play(
            FadeOutByLetter(diff_eq_3),
            diff_eq_4.animate.shift(UP * shift_amount),
            run_time=1.5
        )  # ⏱️ t = 4:10.50
        self.wait(2.5)  # ⏱️ t = 4:12.00
        
        # Transform to have \int at the start of each side and dt at the end of each side
        diff_eq_5 = Tex(r"\int e^{\frac{t}{RC}} \frac{V_0}{R} dt = \int \frac{d}{dt}\left(e^{\frac{t}{RC}} Q(t)\right) dt", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            })
        diff_eq_5.fix_in_frame()
        diff_eq_5[25].set_color(vibrant_red)
        diff_eq_5[27].set_color(vibrant_red)



        # Color coding - match the pattern from diff_eq_4
        # t's: indices 1, 13, 16, 22, etc.
        # diff_eq_5[1].set_color(PURPLE_A)
        # diff_eq_5[3].set_color(PURPLE)
        # diff_eq_5[4].set_color(BLUE_B)
        # diff_eq_5[5:7].set_color(TEAL)  # V_0
        # diff_eq_5[8].set_color(PURPLE)  # R
        # diff_eq_5[13].set_color(PURPLE_A)  # t
        # diff_eq_5[16].set_color(PURPLE_A)  # t
        # diff_eq_5[18].set_color(PURPLE)  # R
        # diff_eq_5[19].set_color(BLUE_B)  # C
        # diff_eq_5[20:22].set_color(vibrant_red)  # Q
        # diff_eq_5[22].set_color(PURPLE_A)  # t
        # diff_eq_5[23].set_color(vibrant_red)  # Q
        diff_eq_5.move_to(diff_eq_4.get_center())
        
        self.play(ReplacementTransform(diff_eq_4, diff_eq_5), run_time=1.5)  # ⏱️ t = 4:14.50
        self.wait(2.5)  # ⏱️ t = 4:16.00
        
        # Transform to show the derivative and integral cancelling out on the right hand side
        diff_eq_6 = Tex(r"\int e^{\frac{t}{RC}} \frac{V_0}{R} dt = e^{\frac{t}{RC}} Q(t)", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            })
        diff_eq_6.fix_in_frame()
        diff_eq_6[19].set_color(vibrant_red)
        diff_eq_6[21].set_color(vibrant_red)
        # Color coding
        # diff_eq_6[1].set_color(PURPLE_A)  # t
        # diff_eq_6[3].set_color(PURPLE)  # R
        # diff_eq_6[4].set_color(BLUE_B)  # C
        # diff_eq_6[5:7].set_color(TEAL)  # V_0
        # diff_eq_6[8].set_color(PURPLE)  # R
        # diff_eq_6[13].set_color(PURPLE_A)  # t
        # diff_eq_6[16].set_color(PURPLE_A)  # t
        # diff_eq_6[18].set_color(PURPLE)  # R
        # diff_eq_6[19].set_color(BLUE_B)  # C
        # diff_eq_6[20:22].set_color(vibrant_red)  # Q
        # diff_eq_6[22].set_color(PURPLE_A)  # t
        # diff_eq_6[23].set_color(vibrant_red)  # Q
        diff_eq_6.move_to(diff_eq_5.get_center())
        
        self.play(ReplacementTransform(diff_eq_5, diff_eq_6), run_time=1.5)  # ⏱️ t = 4:18.50
        self.wait(3)  # ⏱️ t = 4:20.00
        
        # Transform left hand side: move constants V0/R outside the integral
        diff_eq_7 = Tex(r"\frac{V_0}{R} \int e^{\frac{t}{RC}} dt = e^{\frac{t}{RC}} Q(t)", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            })
        diff_eq_7.fix_in_frame()
        diff_eq_7[19].set_color(vibrant_red)
        diff_eq_7[21].set_color(vibrant_red)
        # Color coding
        # diff_eq_7[0:2].set_color(TEAL)  # V_0
        # diff_eq_7[3].set_color(PURPLE)  # R
        # diff_eq_7[5].set_color(PURPLE_A)  # t
        # diff_eq_7[7].set_color(PURPLE)  # R
        # diff_eq_7[8].set_color(BLUE_B)  # C
        # diff_eq_7[13].set_color(PURPLE_A)  # t
        # diff_eq_7[16].set_color(PURPLE_A)  # t
        # diff_eq_7[18].set_color(PURPLE)  # R
        # diff_eq_7[19].set_color(BLUE_B)  # C
        # diff_eq_7[20:22].set_color(vibrant_red)  # Q
        # diff_eq_7[22].set_color(PURPLE_A)  # t
        # diff_eq_7[23].set_color(vibrant_red)  # Q
        diff_eq_7.move_to(diff_eq_6.get_center())
        
        self.play(ReplacementTransform(diff_eq_6, diff_eq_7), run_time=1.5)  # ⏱️ t = 4:23.00
        self.wait(3.5)  # ⏱️ t = 4:24.50
        
        # Transform to show V0/R times 1/(1/RC) (e^t/RC + b)
        diff_eq_8 = Tex(r"\frac{V_0}{R} \cdot \frac{1}{\frac{1}{RC}} \left(e^{\frac{t}{RC}} + b\right) = e^{\frac{t}{RC}} Q(t)", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            })
        diff_eq_8.fix_in_frame()
        diff_eq_8[27].set_color(vibrant_red)
        diff_eq_8[29].set_color(vibrant_red)

        # Color coding - need to identify indices for all elements
        # V_0: start
        # diff_eq_8[0:2].set_color(TEAL)  # V_0
        # diff_eq_8[3].set_color(PURPLE)  # R
        # 1/RC in denominator
        # diff_eq_8[7].set_color(PURPLE)  # R
        # diff_eq_8[8].set_color(BLUE_B)  # C
        # e^t/RC
        # diff_eq_8[12].set_color(PURPLE_A)  # t
        # diff_eq_8[14].set_color(PURPLE)  # R
        # diff_eq_8[15].set_color(BLUE_B)  # C
        # b (constant)
        # Right side
        # diff_eq_8[20].set_color(PURPLE_A)  # t
        # diff_eq_8[22].set_color(PURPLE)  # R
        # diff_eq_8[23].set_color(BLUE_B)  # C
        # diff_eq_8[24:26].set_color(vibrant_red)  # Q
        # diff_eq_8[26].set_color(PURPLE_A)  # t
        # diff_eq_8[27].set_color(vibrant_red)  # Q
        diff_eq_8.move_to(diff_eq_7.get_center())
        
        self.play(ReplacementTransform(diff_eq_7, diff_eq_8), run_time=1.5)  # ⏱️ t = 4:28.00
        self.wait(3.5)  # ⏱️ t = 4:29.50
        
        # Transform to show V0/R times RC (e^t/RC + b)
        diff_eq_9 = Tex(r"\frac{V_0}{R} \cdot RC \left(e^{\frac{t}{RC}} + b\right) = e^{\frac{t}{RC}} Q(t)", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            })
        diff_eq_9.fix_in_frame()
        diff_eq_9[23].set_color(vibrant_red)
        diff_eq_9[25].set_color(vibrant_red)

        # Color coding
        # diff_eq_9[0:2].set_color(TEAL)  # V_0
        # diff_eq_9[3].set_color(PURPLE)  # R
        # diff_eq_9[5].set_color(PURPLE)  # R
        # diff_eq_9[6].set_color(BLUE_B)  # C
        # diff_eq_9[9].set_color(PURPLE_A)  # t
        # diff_eq_9[11].set_color(PURPLE)  # R
        # diff_eq_9[12].set_color(BLUE_B)  # C
        # Right side
        # diff_eq_9[17].set_color(PURPLE_A)  # t
        # diff_eq_9[19].set_color(PURPLE)  # R
        # diff_eq_9[20].set_color(BLUE_B)  # C
        # diff_eq_9[21:23].set_color(vibrant_red)  # Q
        # diff_eq_9[23].set_color(PURPLE_A)  # t
        # diff_eq_9[24].set_color(vibrant_red)  # Q
        diff_eq_9.move_to(diff_eq_8.get_center())
        
        self.play(ReplacementTransform(diff_eq_8, diff_eq_9), run_time=1.5)  # ⏱️ t = 4:33.00
        self.wait(8)  # ⏱️ t = 4:34.50
        
        # Transform to show V0 C e^t/RC + V0 C b
        diff_eq_10 = Tex(r"V_0 C e^{\frac{t}{RC}} + V_0 C b = e^{\frac{t}{RC}} Q(t)", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            })
        diff_eq_10.fix_in_frame()
        diff_eq_10[20].set_color(vibrant_red)
        diff_eq_10[22].set_color(vibrant_red)
        # Color coding
        # diff_eq_10[0:2].set_color(TEAL)  # V_0
        # diff_eq_10[3].set_color(BLUE_B)  # C
        # diff_eq_10[5].set_color(PURPLE_A)  # t
        # diff_eq_10[7].set_color(PURPLE)  # R
        # diff_eq_10[8].set_color(BLUE_B)  # C
        # diff_eq_10[11:13].set_color(TEAL)  # V_0
        # diff_eq_10[14].set_color(BLUE_B)  # C
        # Right side
        # diff_eq_10[17].set_color(PURPLE_A)  # t
        # diff_eq_10[19].set_color(PURPLE)  # R
        # diff_eq_10[20].set_color(BLUE_B)  # C
        # diff_eq_10[21:23].set_color(vibrant_red)  # Q
        # diff_eq_10[23].set_color(PURPLE_A)  # t
        # diff_eq_10[24].set_color(vibrant_red)  # Q
        diff_eq_10.move_to(diff_eq_9.get_center())
        
        self.play(ReplacementTransform(diff_eq_9, diff_eq_10), run_time=1.5)  # ⏱️ t = 4:42.50
        # self.wait(0.5)
        
        # FlashAround V0 C b and transform to show V0 C e^t/RC + D
        # Find V0 C b part (indices 11:14 approximately)
        v0_c_b_part = diff_eq_10[11:15]
        self.play(FlashAround(diff_eq_10[9:13], color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 4:44.00
        self.wait(0.5)  # ⏱️ t = 4:45.00
        
        diff_eq_11 = Tex(r"V_0 C e^{\frac{t}{RC}} + D = e^{\frac{t}{RC}} Q(t)", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            })
        diff_eq_11.fix_in_frame()
        diff_eq_11[17].set_color(vibrant_red)
        diff_eq_11[19].set_color(vibrant_red)
        # Color coding
        # diff_eq_11[0:2].set_color(TEAL)  # V_0
        # diff_eq_11[3].set_color(BLUE_B)  # C
        # diff_eq_11[5].set_color(PURPLE_A)  # t
        # diff_eq_11[7].set_color(PURPLE)  # R
        # diff_eq_11[8].set_color(BLUE_B)  # C
        # Right side
        # diff_eq_11[13].set_color(PURPLE_A)  # t
        # diff_eq_11[15].set_color(PURPLE)  # R
        # diff_eq_11[16].set_color(BLUE_B)  # C
        # diff_eq_11[17:19].set_color(vibrant_red)  # Q
        # diff_eq_11[19].set_color(PURPLE_A)  # t
        # diff_eq_11[20].set_color(vibrant_red)  # Q
        diff_eq_11.move_to(diff_eq_10.get_center())
        
        self.play(ReplacementTransform(diff_eq_10, diff_eq_11), run_time=1.5)  # ⏱️ t = 4:45.50
        self.wait(4.0)  # ⏱️ t = 4:47.00
        
        # Transform the whole equation to leave D = (Q-V0 C) e^t/RC
        diff_eq_12 = Tex(r"D = \left(Q(t) - V_0 C\right) e^{\frac{t}{RC}}", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            })
        diff_eq_12.fix_in_frame()
        diff_eq_12[4].set_color(vibrant_red)
        diff_eq_12[6].set_color(vibrant_red)
        # Color coding
        # diff_eq_12[3].set_color(vibrant_red)  # Q
        # diff_eq_12[5:7].set_color(TEAL)  # V_0
        # diff_eq_12[8].set_color(BLUE_B)  # C
        # diff_eq_12[11].set_color(PURPLE_A)  # t
        # diff_eq_12[13].set_color(PURPLE)  # R
        # diff_eq_12[14].set_color(BLUE_B)  # C
        diff_eq_12.move_to(diff_eq_11.get_center())
        
        self.play(ReplacementTransform(diff_eq_11, diff_eq_12), run_time=1.5)  # ⏱️ t = 4:51.00
        self.wait(3.5)  # ⏱️ t = 4:52.50
        
        # FlashAround the whole equation
        self.play(FlashAround(diff_eq_12, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 4:56.00
        self.wait(8.0)  # ⏱️ t = 4:57.00
        self.play(FlashAround(diff_eq_12[3:7], color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 5:05.00
        self.wait(0.5)  # ⏱️ t = 5:06.00
        self.play(FlashAround(diff_eq_12[13], color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 5:06.50
        self.wait(1)  # ⏱️ t = 5:07.50
        # FlashAround D within the final equation
        self.play(FlashAround(diff_eq_12[0], color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 5:08.50
        self.wait(2)  # ⏱️ t = 5:09.50
        
        # Write 'Initial conditions' below the equation
        initial_conditions = TexText(r"\underline{Initial conditions}", font_size=32, color=WHITE)
        initial_conditions.fix_in_frame()
        initial_conditions.next_to(diff_eq_12, DOWN, buff=0.4)
        
        self.play(FadeInByLetter(initial_conditions), run_time=1.0)  # ⏱️ t = 5:11.50
        self.wait(0.5)  # ⏱️ t = 5:12.50
        
        # Change the color of the circuit on the left back to white
        # Get all circuit components
        circuit_components = VGroup(battery, resistor, circuit_capacitor, circuit_wires, plus_label, minus_label)
        # Also need to change capacitor lines individually
        self.play(
            battery.animate.set_color(WHITE),
            resistor.animate.set_color(WHITE),
            circuit_capacitor.animate.set_color(WHITE),
            circuit_wires.animate.set_color(WHITE),
            cap_line_top_left.animate.set_color(WHITE),
            cap_line_bottom_left.animate.set_color(WHITE),
            run_time=0.8
        )  # ⏱️ t = 5:13.00
        self.wait(0.3)  # ⏱️ t = 5:13.80
        
        # Write 'at t = 0, Q = 0' below the initial conditions heading
        at_t_zero = TexText(r"at $t = 0$, $Q = 0$", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            })
        at_t_zero.fix_in_frame()
        # at_t_zero[4].set_color(PURPLE_A)  # t
        # at_t_zero[8].set_color(vibrant_red)  # Q
        at_t_zero.next_to(initial_conditions, DOWN, buff=0.3)
        
        self.play(FadeInByLetter(at_t_zero), run_time=1.0)  # ⏱️ t = 5:14.10
        self.wait(3.4)  # ⏱️ t = 5:15.10
        
        # Make a copy of the above equation and move it below this line
        diff_eq_12_copy = diff_eq_12.copy()
        diff_eq_12_copy.next_to(at_t_zero, DOWN, buff=0.4)
        
        self.play(FadeInByLetter(diff_eq_12_copy), run_time=0.5)  # ⏱️ t = 5:18.50
        self.wait(0.5)  # ⏱️ t = 5:19.00
        
        # Transform the equation to replace Q(t) with 0 and t with 0
        diff_eq_13 = Tex(r"D = \left(0 - V_0 C\right) e^{\frac{0}{RC}}", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            # "t": PURPLE_A,
            "Q": vibrant_red
            })
        diff_eq_13.fix_in_frame()
        # Color coding
        # diff_eq_13[5:7].set_color(TEAL)  # V_0
        # diff_eq_13[8].set_color(BLUE_B)  # C
        # diff_eq_13[13].set_color(PURPLE)  # R
        # diff_eq_13[14].set_color(BLUE_B)  # C
        diff_eq_13.move_to(diff_eq_12_copy.get_center())
        
        self.play(ReplacementTransform(diff_eq_12_copy, diff_eq_13), run_time=1.5)  # ⏱️ t = 5:19.50
        self.wait(4.5)  # ⏱️ t = 5:21.00
        
        # Transform to show D = -V_0 C e^0
        diff_eq_14 = Tex(r"D = -V_0 C e^{0}", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            })
        diff_eq_14.fix_in_frame()
        # Color coding
        # diff_eq_14[3:5].set_color(TEAL)  # V_0
        # diff_eq_14[6].set_color(BLUE_B)  # C
        diff_eq_14.move_to(diff_eq_13.get_center())
        
        self.play(ReplacementTransform(diff_eq_13, diff_eq_14), run_time=1)  # ⏱️ t = 5:25.50
        # self.wait(0.5)
        
        # Transform to D = -V_0 C × 1
        diff_eq_15 = Tex(r"D = -V_0 C \times 1", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            })
        diff_eq_15.fix_in_frame()
        # Color coding
        # diff_eq_15[3:5].set_color(TEAL)  # V_0
        # diff_eq_15[6].set_color(BLUE_B)  # C
        diff_eq_15.move_to(diff_eq_14.get_center())
        
        # self.play(ReplacementTransform(diff_eq_14, diff_eq_15), run_time=1)
        # self.wait(0.5)
        
        # Transform to D = -V_0 C
        diff_eq_16 = Tex(r"D = -V_0 C", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            })
        diff_eq_16.fix_in_frame()
        # Color coding
        # diff_eq_16[3:5].set_color(TEAL)  # V_0
        # diff_eq_16[6].set_color(BLUE_B)  # C
        diff_eq_16.move_to(diff_eq_15.get_center())
        
        self.play(ReplacementTransform(diff_eq_14, diff_eq_16), run_time=1)  # ⏱️ t = 5:26.50
        self.wait(2.5)  # ⏱️ t = 5:27.50
        
        # FlashAround D in the main equation above, and transform it to show -V_0 C = ...
        self.play(FlashAround(diff_eq_12[0], color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 5:30.00
        self.wait(0.3)  # ⏱️ t = 5:31.00
        
        diff_eq_17 = Tex(r"-V_0 C = \left(Q(t) - V_0 C\right) e^{\frac{t}{RC}}", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            })
        diff_eq_17.fix_in_frame()
        diff_eq_17[7].set_color(vibrant_red)
        diff_eq_17[9].set_color(vibrant_red)
        # Color coding
        # diff_eq_17[1:3].set_color(TEAL)  # V_0
        # diff_eq_17[4].set_color(BLUE_B)  # C
        # diff_eq_17[8].set_color(vibrant_red)  # Q
        # diff_eq_17[10:12].set_color(TEAL)  # V_0
        # diff_eq_17[13].set_color(BLUE_B)  # C
        # diff_eq_17[17].set_color(PURPLE_A)  # t
        # diff_eq_17[19].set_color(PURPLE)  # R
        # diff_eq_17[20].set_color(BLUE_B)  # C
        diff_eq_17.move_to(diff_eq_12.get_center())
        
        self.play(ReplacementTransform(diff_eq_12, diff_eq_17), run_time=1.5)  # ⏱️ t = 5:31.30
        self.wait(0.5)  # ⏱️ t = 5:32.80
        
        # Fade out the initial conditions heading and everything below it
        items_to_fade_ic = VGroup(initial_conditions, at_t_zero, diff_eq_16)
        self.play(FadeOut(items_to_fade_ic), run_time=0.8)  # ⏱️ t = 5:33.30
        self.wait(4.9)  # ⏱️ t = 5:34.10
        
        # FlashAround e^t/RC in the main equation, then transform to -V0C e^-t/RC on left
        # Find e^t/RC part (around indices 15-20)
        e_t_rc_part = diff_eq_17[15:21]
        self.play(FlashAround(diff_eq_17[15:20], color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 5:39.00
        self.wait(0.5)  # ⏱️ t = 5:40.00
        
        diff_eq_18 = Tex(r"-V_0 C e^{-\frac{t}{RC}} = Q(t) - V_0 C", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            })
        diff_eq_18.fix_in_frame()
        diff_eq_18[12].set_color(vibrant_red)
        diff_eq_18[14].set_color(vibrant_red)
        # Color coding
        # diff_eq_18[1:3].set_color(TEAL)  # V_0
        # diff_eq_18[4].set_color(BLUE_B)  # C
        # diff_eq_18[7].set_color(PURPLE_A)  # t
        # diff_eq_18[9].set_color(PURPLE)  # R
        # diff_eq_18[10].set_color(BLUE_B)  # C
        # diff_eq_18[13].set_color(vibrant_red)  # Q
        # diff_eq_18[15:17].set_color(TEAL)  # V_0
        # diff_eq_18[18].set_color(BLUE_B)  # C
        diff_eq_18.move_to(diff_eq_17.get_center())
        
        self.play(ReplacementTransform(diff_eq_17, diff_eq_18), run_time=1.5)  # ⏱️ t = 5:40.50
        self.wait(5.0)  # ⏱️ t = 5:42.00
        
        # FlashAround Q(t) in the equation, and rearrange to write Q(t) = ...
        # Find Q part
        q_part = diff_eq_18[13]
        self.play(FlashAround(diff_eq_18[11:15], color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 5:47.00
        # self.wait(0.3)
        
        diff_eq_19 = Tex(r"Q(t) = V_0 C - V_0 C e^{-\frac{t}{RC}}", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            })
        diff_eq_19.fix_in_frame()
        diff_eq_19[1].set_color(vibrant_red)
        diff_eq_19[3].set_color(vibrant_red)
        # Color coding
        # diff_eq_19[2:4].set_color(TEAL)  # V_0
        # diff_eq_19[5].set_color(BLUE_B)  # C
        # diff_eq_19[7:9].set_color(TEAL)  # V_0
        # diff_eq_19[10].set_color(BLUE_B)  # C
        # diff_eq_19[14].set_color(PURPLE_A)  # t
        # diff_eq_19[16].set_color(PURPLE)  # R
        # diff_eq_19[17].set_color(BLUE_B)  # C
        diff_eq_19.move_to(diff_eq_18.get_center())
        
        # self.play(ReplacementTransform(diff_eq_18, diff_eq_19), run_time=1.5)
        # self.wait(0.5)
        
        # Factorize out V_0 C to write V_0 C (1-e^-t/RC)
        diff_eq_20 = Tex(r"Q(t) = V_0 C \left(1 - e^{-\frac{t}{RC}}\right)", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            })
        diff_eq_20.fix_in_frame()
        diff_eq_20[1].set_color(vibrant_red)
        diff_eq_20[3].set_color(vibrant_red)
        # Color coding
        # diff_eq_20[2:4].set_color(TEAL)  # V_0
        # diff_eq_20[5].set_color(BLUE_B)  # C
        # diff_eq_20[10].set_color(PURPLE_A)  # t
        # diff_eq_20[12].set_color(PURPLE)  # R
        # diff_eq_20[13].set_color(BLUE_B)  # C
        diff_eq_20.move_to(diff_eq_19.get_center())
        
        self.play(ReplacementTransform(diff_eq_18, diff_eq_20), run_time=1.5)  # ⏱️ t = 5:48.00
        self.wait(6.5)  # ⏱️ t = 5:49.50
        self.play(FlashAround(diff_eq_20))  # ⏱️ t = 5:56.00
        # FlashAround Q in the equation
        q_in_eq = diff_eq_20[0]
        self.wait(1)  # ⏱️ t = 5:57.00
        self.play(FlashAround(diff_eq_20[0:4], color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 5:58.00
        self.wait(0.3)  # ⏱️ t = 5:59.00
        
        # FlashAround t in the equation
        t_in_eq = diff_eq_20[10]
        self.play(FlashAround(diff_eq_20[2], color=YELLOW, stroke_width=5, run_time=1.0),FlashAround(diff_eq_20[13], color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 5:59.30
        self.wait(14.2)  # Long pause  # ⏱️ t = 6:00.30
        
        # FlashAround V_0 C
        v0_c_part = VGroup(diff_eq_20[2:4], diff_eq_20[5])
        self.play(FlashAround(diff_eq_20[5:8], color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 6:14.50
        self.wait(1.5)  # ⏱️ t = 6:15.50
        
        # Write 'Q = CV' below the equation
        q_equals_cv = Tex(r"Q(t) = CV(t)", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            })
        q_equals_cv.fix_in_frame()
        q_equals_cv[1].set_color(vibrant_red)
        q_equals_cv[3].set_color(vibrant_red)
        q_equals_cv[7].set_color(TEAL)
        q_equals_cv[9].set_color(TEAL)

        # q_equals_cv[0].set_color(vibrant_red)  # Q
        # q_equals_cv[2].set_color(BLUE_B)  # C
        # q_equals_cv[3].set_color(TEAL)  # V
        q_equals_cv.next_to(diff_eq_20, DOWN, buff=0.4)
        
        self.play(FadeInByLetter(q_equals_cv), run_time=1.0)  # ⏱️ t = 6:17.00
        self.wait(3)  # ⏱️ t = 6:18.00
        
        # Transform to 'Q_0 = C V_0' and write 'Max charge:' to the left
        max_charge_label = TexText("Max charge:", font_size=28, color=WHITE)
        max_charge_label.fix_in_frame()
        
        q0_equals_cv0 = Tex(r"Q_0 = C V_0", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red
            })
        q0_equals_cv0.fix_in_frame()
        # q0_equals_cv0[0:2].set_color(vibrant_red)  # Q_0
        # q0_equals_cv0[3].set_color(BLUE_B)  # C
        # q0_equals_cv0[4:6].set_color(TEAL)  # V_0
        q0_equals_cv0.move_to(q_equals_cv.get_center())
        max_charge_label.next_to(q0_equals_cv0, LEFT, buff=0.3)
        
        self.play(
            ReplacementTransform(q_equals_cv, q0_equals_cv0),
            FadeInByLetter(max_charge_label),
            run_time=1.0
        )  # ⏱️ t = 6:21.00
        self.wait(7)  # ⏱️ t = 6:22.00
        self.play(FlashAround(q0_equals_cv0[0:2]))  # ⏱️ t = 6:29.00
        
        # Transform the above equation to say Q(t) = Q_0 (1-e^-t/RC)
        diff_eq_21 = Tex(r"Q(t) = Q_0 \left(1 - e^{-\frac{t}{RC}}\right)", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red
            })
        diff_eq_21.fix_in_frame()
        diff_eq_21[1].set_color(vibrant_red)
        diff_eq_21[3].set_color(vibrant_red)

        # Color coding
        # diff_eq_21[0:2].set_color(vibrant_red)  # Q(t)
        # diff_eq_21[2].set_color(PURPLE_A)  # t
        # diff_eq_21[3].set_color(vibrant_red)  # Q_0
        # diff_eq_21[5:7].set_color(vibrant_red)  # Q_0
        # diff_eq_21[12].set_color(PURPLE_A)  # t
        # diff_eq_21[14].set_color(PURPLE)  # R
        # diff_eq_21[15].set_color(BLUE_B)  # C
        diff_eq_21.move_to(diff_eq_20.get_center())
        
        self.play(ReplacementTransform(diff_eq_20, diff_eq_21), run_time=1.5)  # ⏱️ t = 6:30.00
        self.wait(1.0)  # ⏱️ t = 6:31.50
        self.play(FadeOutByLetter(max_charge_label),FadeOutByLetter(q0_equals_cv0))  # ⏱️ t = 6:32.50
        self.wait(4.5)  # ⏱️ t = 6:33.50
        # FlashAround the 1-e^-t/RC part
        one_minus_e_part = diff_eq_21[8:16]
        self.play(FlashAround(one_minus_e_part, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 6:38.00
        self.wait(4)  # ⏱️ t = 6:39.00
        
        # Draw a rotated parenthesis } below it
        curly_brace_time = Tex(r"\}", font_size=120, color=WHITE).rotate(-PI/2)
        curly_brace_time.fix_in_frame()
        curly_brace_time.next_to(one_minus_e_part, DOWN, buff=0.2)
        curly_brace_time.move_to(np.array([one_minus_e_part.get_center()[0], curly_brace_time.get_center()[1], 0]))
        
        # Write 'Describes time dependence' below the parenthesis
        time_dependence_text = TexText("Describes time dependence", font_size=28, color=WHITE)
        time_dependence_text.fix_in_frame()
        time_dependence_text.next_to(curly_brace_time, DOWN, buff=0.2)
        
        self.play(
            DrawBorderThenFill(curly_brace_time),
            FadeInByLetter(time_dependence_text),
            run_time=1.0
        )  # ⏱️ t = 6:43.00
        self.wait(1.0)  # ⏱️ t = 6:44.00
        
        # Fade out the parenthesis and 'describes time dependence' text
        self.play(
            FadeOut(curly_brace_time),
            FadeOut(time_dependence_text),
            run_time=0.8
        )  # ⏱️ t = 6:45.00
        self.wait(0.5)  # ⏱️ t = 6:45.80
        
        # FadeOutByLetter the "Already known:" and "We want:" texts along with all text under those headings
        already_known_group = VGroup(
            already_known,
            battery_voltage_text,
            resistance_text,
            capacitance_text
        )
        we_want_group = VGroup(
            we_want_text,
            charge_label_new,
            voltage_label_new,
            energy_label_new,
            current_label_new
        )
        self.play(
            FadeOutByLetter(already_known_group),
            FadeOutByLetter(we_want_group),
            run_time=1
        )  # ⏱️ t = 6:46.30
        # self.wait(0.5)
        
        # Shift up the equation Q = Q_0 (...)
        self.play(
            diff_eq_21.animate.shift(UP * 3.25),
            run_time=1
        )  # ⏱️ t = 6:47.30
        # self.wait(0.5)
        
        # Draw a graph of Q(t) vs t below the equation
        # Use arbitrary values: Q_0 = 3.0 (scaled), R = 1.0, C = 1.0, so RC = 1.0
        graph_width = 4.0
        graph_height = 2.5
        graph_origin = diff_eq_21.get_center() + np.array([0, -2, 0])
        
        qt_axes = Axes(
            x_range=[0, 5, 5],
            y_range=[0, 3.5, 3.5],
            width=graph_width,
            height=graph_height,
            x_axis_config={"include_tip": True, "include_numbers": False},
            y_axis_config={"include_tip": True, "include_numbers": False},
        )
        qt_axes.fix_in_frame()
        qt_axes.move_to(graph_origin)
        
        # Axis labels
        t_axis_label = Tex("t", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            })
        t_axis_label.fix_in_frame()
        # t_axis_label[0].set_color(PURPLE_A)
        t_axis_label.next_to(qt_axes.get_x_axis().get_end(), DOWN, buff=0.2)
        
        q_axis_label = Tex("Q(t)", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            })
        q_axis_label.fix_in_frame()
        q_axis_label[1].set_color(vibrant_red)
        q_axis_label[3].set_color(vibrant_red)
        # q_axis_label.set_color(vibrant_red)
        # q_axis_label[1].set_color(PURPLE_A)
        q_axis_label.next_to(qt_axes.get_y_axis().get_end(), LEFT, buff=0.2)
        
        # Q(t) = Q_0 (1 - e^(-t/RC)) with Q_0 = 3.0, RC = 1.0
        q0_value = 3.0
        rc_value = 1.0
        
        def qt_function(t):
            return q0_value * (1 - np.exp(-t / rc_value))
        
        qt_graph = qt_axes.get_graph(
            qt_function,
            x_range=[0, 5],
            color=vibrant_red,
            stroke_width=3
        )
        qt_graph.fix_in_frame()
        
        self.play(
            DrawBorderThenFill(qt_axes),
            FadeIn(t_axis_label),
            FadeIn(q_axis_label),
            DrawBorderThenFill(qt_graph),
            run_time=1.5
        )  # ⏱️ t = 6:48.30
        self.wait(0.5)  # ⏱️ t = 6:49.80
        
        # Fade in a glowdot at (0,0) on the graph
        origin_point = qt_axes.coords_to_point(0, 0)
        qt_glowdot = GlowDot(
            center=origin_point,
            radius=0.15,
            color=WHITE,
            glow_factor=2.5
        )
        qt_glowdot.fix_in_frame()
        
        self.play(FadeIn(qt_glowdot), run_time=0.5)  # ⏱️ t = 6:50.30
        self.wait(0.5)  # ⏱️ t = 6:50.80
        
        # Show the charging animation: circuit becomes colored and glowdot moves along line
        def exponential_charge(t: float) -> float:
            k = 2.0  # Slower rate
            return 1 - np.exp(-k * t)
        
        def update_charging_with_graph(mob, alpha: float):
            exp_alpha = exponential_charge(alpha)
            
            # Update glowdot position along the curve
            max_t = 5.0
            current_t = max_t * alpha
            current_q = qt_function(current_t)
            current_point = qt_axes.coords_to_point(current_t, current_q)
            qt_glowdot.move_to(current_point)
            
            # Update circuit colors
            for wire in upper_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            for wire in lower_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
            
            cap_line_top_left.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            cap_line_bottom_left.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
        
        dummy_charge = Dot().set_opacity(0)
        self.add(dummy_charge)
        self.play(
            UpdateFromAlphaFunc(dummy_charge, update_charging_with_graph),
            run_time=5.0
        )  # ⏱️ t = 6:51.30
        self.remove(dummy_charge)
        self.wait(0.5)  # ⏱️ t = 6:56.30
        
        # As glowdot reaches the end, draw a horizontal dashed line just above the peak
        max_q_point = qt_axes.coords_to_point(5.0, q0_value)
        y_axis_start = qt_axes.coords_to_point(0, q0_value)
        q0_dashed_line = DashedLine(
            start=y_axis_start,
            end=max_q_point,
            stroke_color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        q0_dashed_line.fix_in_frame()
        
        # Write 'Q_0' to the left of this dashed line
        q0_graph_label = Tex("Q_0", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            }).set_color(vibrant_red)
        q0_graph_label.fix_in_frame()
        # q0_graph_label[0:2].set_color(vibrant_red)
        q0_graph_label.next_to(q0_dashed_line, LEFT, buff=0.2)
        
        self.play(
            DrawBorderThenFill(q0_dashed_line),
            FadeInByLetter(q0_graph_label),
            run_time=1.0
        )  # ⏱️ t = 6:56.80
        self.wait(2.5)  # ⏱️ t = 6:57.80
        
        # Show glowdot going back along the line and circuit becoming uncolored
        def update_discharging_with_graph(mob, alpha: float):
            # Go backwards: alpha goes from 0 to 1, but we want to go from end to start
            reverse_alpha = 1.0 - alpha
            
            max_t = 5.0
            current_t = max_t * reverse_alpha
            current_q = qt_function(current_t)
            current_point = qt_axes.coords_to_point(current_t, current_q)
            qt_glowdot.move_to(current_point)
            
            # Update circuit colors back to white
            exp_alpha = exponential_charge(reverse_alpha)
            for wire in upper_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            for wire in lower_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
            
            cap_line_top_left.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            cap_line_bottom_left.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
        
        dummy_discharge = Dot().set_opacity(0)
        self.add(dummy_discharge)
        self.play(
            UpdateFromAlphaFunc(dummy_discharge, update_discharging_with_graph),
            run_time=5.0
        )  # ⏱️ t = 7:00.30
        self.remove(dummy_discharge)
        self.wait(3)  # ⏱️ t = 7:05.30
        
        # FlashAround the brackets in the equation
        brackets_part = diff_eq_21[8:16]
        self.play(FlashAround(brackets_part, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 7:08.30
        self.wait(0.3)  # ⏱️ t = 7:09.30
        
        # Write updater equations below
        # Create ValueTracker for t
        t_tracker = ValueTracker(0.0)
        
        # Position for the updater labels
        t_label_pos = np.array([0,-2,0])
        
        # Create t updater (following CEnergy.py pattern exactly)
        t_updater = always_redraw(lambda: Tex(
            f"t = {t_tracker.get_value():.2f}",
            font_size=32,t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            }
        ).move_to(t_label_pos))
        t_updater.fix_in_frame()
        # try:
        #     t_updater[1].set_color(PURPLE_A)  # t
        # except:
        #     pass
        
        # Create e^{-t/RC} updater (using simpler LaTeX to avoid brace issues)
        e_t_rc_value = always_redraw(lambda: Tex(
            f"e^{{-{t_tracker.get_value():.2f}/RC}} = {np.exp(-t_tracker.get_value() / rc_value):.4f}",
            font_size=28,t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            }
        ).next_to(qt_axes, RIGHT, buff=0.3).shift(2*LEFT+0.2*UP))
        e_t_rc_value.fix_in_frame()
        # try:
        #     e_t_rc_value[1].set_color(PURPLE_A)  # t
        #     e_t_rc_value[3].set_color(PURPLE)  # R
        #     e_t_rc_value[4].set_color(BLUE_B)  # C
        # except:
        #     pass
        
        # Create (1 - e^{-t/RC}) updater
        one_minus_e_value = always_redraw(lambda: Tex(
            f"\\left(1 - e^{{-{t_tracker.get_value():.2f}/RC}}\\right) = {1 - np.exp(-t_tracker.get_value() / rc_value):.4f}",
            font_size=28,t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            # "t": PURPLE_A,
            "Q": vibrant_red
            }
        ).next_to(e_t_rc_value, DOWN, buff=0.3))
        one_minus_e_value.fix_in_frame()
        # try:
        #     one_minus_e_value[5].set_color(PURPLE_A)  # t
        #     one_minus_e_value[7].set_color(PURPLE)  # R
        #     one_minus_e_value[8].set_color(BLUE_B)  # C
        # except:
        #     pass
        
        # Create initial copies (following CEnergy.py pattern exactly)
        t_updater_initial = t_updater.copy()
        e_t_rc_initial_label = e_t_rc_value.copy()
        one_minus_e_initial_label = one_minus_e_value.copy()
        
        # Fade in initial labels
        self.play(
            FadeInByLetter(t_updater_initial),
            FadeInByLetter(e_t_rc_initial_label),
            FadeInByLetter(one_minus_e_initial_label),
            run_time=1.0
        )  # ⏱️ t = 7:09.60
        self.wait(0.5)  # ⏱️ t = 7:10.60
        self.play(FlashAround(t_updater_initial))  # ⏱️ t = 7:11.10
        self.play(FlashAround(e_t_rc_value))  # ⏱️ t = 7:12.10
        self.wait(1)  # ⏱️ t = 7:13.10
        self.play(FlashAround(one_minus_e_value))  # ⏱️ t = 7:14.10
        # Replace with updating versions (following CEnergy.py pattern exactly)
        self.add(t_updater, e_t_rc_value, one_minus_e_value)
        self.remove(t_updater_initial, e_t_rc_initial_label, one_minus_e_initial_label)
        self.wait(4)  # ⏱️ t = 7:15.10
        
        # Show the charging process with glowdot moving, circuit changing color, and numbers updating
        def update_charging_with_updaters(mob, alpha: float):
            exp_alpha = exponential_charge(alpha)
            
            # Update t tracker (linear rate)
            max_t = 5.0
            current_t = max_t * alpha
            t_tracker.set_value(current_t)
            
            # Update glowdot position
            current_q = qt_function(current_t)
            current_point = qt_axes.coords_to_point(current_t, current_q)
            qt_glowdot.move_to(current_point)
            
            # Update circuit colors
            for wire in upper_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            for wire in lower_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
            
            cap_line_top_left.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            cap_line_bottom_left.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
        
        dummy_charge_updater = Dot().set_opacity(0)
        self.add(dummy_charge_updater)
        self.play(
            UpdateFromAlphaFunc(dummy_charge_updater, update_charging_with_updaters),
            rate_func=linear,
            run_time=5.0
        )  # ⏱️ t = 7:19.10
        self.remove(dummy_charge_updater)
        self.wait(2.9)  # ⏱️ t = 7:24.10
        
        # FlashAround Q_0 label on graph and Q_0 in the equation
        q0_in_eq = diff_eq_21[5:7]
        self.play(
            FlashAround(q0_graph_label, color=YELLOW, stroke_width=5, run_time=1.0),
            FlashAround(q0_in_eq, color=YELLOW, stroke_width=5, run_time=1.0)
        )  # ⏱️ t = 7:27.00
        self.wait(1.5)  # ⏱️ t = 7:28.00
        
        # Make final copies of the three updaters and animate them out
        t_updater_final = t_updater.copy()
        e_t_rc_final = e_t_rc_value.copy()
        one_minus_e_final = one_minus_e_value.copy()
        self.remove(t_updater, e_t_rc_value, one_minus_e_value)
        self.add(t_updater_final, e_t_rc_final, one_minus_e_final)
        self.play(
            FadeOut(t_updater_final),
            FadeOut(e_t_rc_final),
            FadeOut(one_minus_e_final),
            run_time=1.0
        )  # ⏱️ t = 7:29.50
        self.wait(0.5)  # ⏱️ t = 7:30.50
        
        # FlashAround Resistance R text
        self.play(FlashAround(r_label, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 7:31.00
        # self.wait(0.5)
        
        # FlashAround Capacitance C text
        self.play(FlashAround(c_label, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 7:32.00
        self.wait(2)  # ⏱️ t = 7:33.00
        
        # FlashAround RC in all equations they appear in
        # Find RC in diff_eq_21 (Q(t) = Q_0 (1-e^{-t/RC}))
        # RC appears in the exponential part
        rc_in_eq = diff_eq_21[-3:]  # Approximate location of RC
        self.play(FlashAround(diff_eq_21[14:16], color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 7:35.00
        self.wait(3)  # ⏱️ t = 7:36.00
        
        # Write subtitle "Units:" underneath the graph
        units_heading = TexText("Units:", font_size=40, color=WHITE)
        units_heading.fix_in_frame()
        units_heading.next_to(qt_axes, DOWN, buff=0.4)
        self.play(FadeInByLetter(units_heading), run_time=1.0)  # ⏱️ t = 7:39.00
        self.wait(0.5)  # ⏱️ t = 7:40.00
        
        # Copy Resistance R and Capacitance C headings and move them below subtitle
        r_units_copy = resistance_text.copy()
        c_units_copy = capacitance_text.copy()
        r_units_copy.next_to(units_heading,DOWN,buff=0.1)
        c_units_copy.next_to(r_units_copy,DOWN,buff=0.1)
        self.play(
            Transform(r_units_copy, r_units_copy),
            Transform(c_units_copy, c_units_copy),
            run_time=1
        )  # ⏱️ t = 7:40.50
        self.wait(1.5)  # ⏱️ t = 7:41.50
        
        # Transform Resistance R into R: \frac{V}{A}
        r_units = Tex(r"R: \frac{\text{V}}{\text{A}}", font_size=32, color=WHITE,t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red,
            "A": RED_A
            })
        r_units.fix_in_frame()
        # r_units[0].set_color(PURPLE)  # R
        # r_units[2].set_color(TEAL)  # V
        # r_units[4].set_color(ORANGE)  # A (approximate, may need adjustment)
        r_units.next_to(units_heading,DOWN,buff=0.1)
        self.play(ReplacementTransform(r_units_copy, r_units), run_time=1.0)  # ⏱️ t = 7:43.00
        self.wait(0.5)  # ⏱️ t = 7:44.00
        
        # Transform Capacitance C into C: \frac{C}{V}
        c_units = Tex(r"C: \frac{\text{C}}{\text{V}}", font_size=32, color=WHITE,t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            # "t": PURPLE_A,
            "Q": vibrant_red,
            "A": RED_A
            })
        c_units.fix_in_frame()
        c_units[2].set_color(vibrant_red)
        c_units[4].set_color(TEAL)
        # c_units[0].set_color(BLUE_B)  # C
        # c_units[2].set_color(vibrant_red)  # C (charge)
        # c_units[4].set_color(TEAL)  # V
        c_units.next_to(r_units,DOWN,buff=0.1)
        self.play(ReplacementTransform(c_units_copy, c_units), run_time=1.0)  # ⏱️ t = 7:44.50
        self.wait(2.5)  # ⏱️ t = 7:45.50
        
        # Write below: RC: \frac{V}{A} \times \frac{C}{V}
        rc_units_1 = Tex(r"RC: \frac{\text{V}}{\text{A}} \times \frac{\text{C}}{\text{V}}", font_size=32, color=WHITE,t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            # "t": PURPLE_A,
            "Q": vibrant_red,
            "A": RED_A
            })
        rc_units_1.fix_in_frame()
        rc_units_1[7].set_color(vibrant_red)
        # rc_units_1[0:2].set_color(GREEN)  # RC
        # rc_units_1[3].set_color(TEAL)  # V
        # rc_units_1[5].set_color(ORANGE)  # A
        # rc_units_1[7].set_color(vibrant_red)  # C
        # rc_units_1[9].set_color(TEAL)  # V
        rc_units_1.next_to(c_units, DOWN, buff=0.5)
        self.play(FadeInByLetter(rc_units_1), run_time=1.0)  # ⏱️ t = 7:48.00
        self.wait(1)  # ⏱️ t = 7:49.00
        
        # Transform to RC: \frac{C}{A}
        rc_units_2 = Tex(r"RC: \frac{\text{C}}{\text{A}}", font_size=32, color=WHITE,t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            # "t": PURPLE_A,
            "Q": vibrant_red,
            "A": RED_A
            })
        rc_units_2.fix_in_frame()
        rc_units_2[3].set_color(vibrant_red)
        # rc_units_2[0:2].set_color(GREEN)  # RC
        # rc_units_2[3].set_color(vibrant_red)  # C
        # rc_units_2[5].set_color(ORANGE)  # A
        rc_units_2.move_to(rc_units_1.get_center())
        self.play(ReplacementTransform(rc_units_1, rc_units_2), run_time=1.0)  # ⏱️ t = 7:50.00
        self.wait(5)  # ⏱️ t = 7:51.00
        
        # Transform to \frac{C}{\frac{C}{s}}
        rc_units_3 = Tex(r"RC: \frac{\text{C}}{\frac{\text{C}}{\text{s}}}", font_size=32, color=WHITE,t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            # "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "A": RED_A
            })
        rc_units_3.fix_in_frame()
        rc_units_3[3].set_color(vibrant_red)
        rc_units_3[5].set_color(vibrant_red)
        # rc_units_3[0:2].set_color(GREEN)  # RC
        # rc_units_3[3].set_color(vibrant_red)  # C (numerator)
        # rc_units_3[5].set_color(vibrant_red)  # C (denominator numerator)
        # rc_units_3[7].set_color(PURPLE_A)  # s
        rc_units_3.move_to(rc_units_2.get_center())
        self.play(ReplacementTransform(rc_units_2, rc_units_3), run_time=1.0)  # ⏱️ t = 7:56.00
        self.wait(3)  # ⏱️ t = 7:57.00
        
        # Do strikethroughs through the two C labels
        c_strike_1 = Line(
            start=rc_units_3[3].get_left() + LEFT * 0.1,
            end=rc_units_3[3].get_right() + RIGHT * 0.1,
            stroke_color=RED,
            stroke_width=3
        ).move_to(rc_units_3[3].get_center())
        c_strike_1.fix_in_frame()
        
        c_strike_2 = Line(
            start=rc_units_3[5].get_left() + LEFT * 0.1,
            end=rc_units_3[5].get_right() + RIGHT * 0.1,
            stroke_color=RED,
            stroke_width=3
        ).move_to(rc_units_3[5].get_center())
        c_strike_2.fix_in_frame()
        
        self.play(
            DrawBorderThenFill(c_strike_1),
            DrawBorderThenFill(c_strike_2),
            run_time=0.8
        )  # ⏱️ t = 8:00.00
        self.wait(0.5)  # ⏱️ t = 8:00.80
        
        # Transform to "RC: seconds s" while fading out strikethroughs
        rc_units_4 = Tex(r"RC: \text{seconds } s", font_size=32, color=WHITE,t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "A": RED_A
            })
        rc_units_4.fix_in_frame()
        rc_units_4[3:10].set_color(PURPLE_A)  # RC
        # rc_units_4[4].set_color(PURPLE_A)  # s
        rc_units_4.move_to(rc_units_3.get_center())
        self.play(
            ReplacementTransform(rc_units_3, rc_units_4),
            FadeOut(c_strike_1),
            FadeOut(c_strike_2),
            run_time=1.0
        )  # ⏱️ t = 8:01.30
        self.wait(2.7)  # ⏱️ t = 8:02.30
        
        # FlashAround RC: seconds s
        self.play(FlashAround(rc_units_4, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 8:05.00
        self.wait(1.0)  # ⏱️ t = 8:06.00
        
        # Fade out R: V/A and C: C/V text, and shift up RC: seconds s text
        self.play(
            FadeOut(r_units),
            FadeOut(c_units),
            rc_units_4.animate.shift(UP * 2),
            run_time=1.0
        )  # ⏱️ t = 8:07.00
        self.wait(14)  # ⏱️ t = 8:08.00
        
        # FlashAround -t/RC in the exponential in the Q = Q_0 (...) equation
        # Find -t/RC in diff_eq_21
        minus_t_rc = diff_eq_21[-5:-2]  # Approximate location of -t/RC
        self.play(FlashAround(minus_t_rc, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 8:22.00
        self.wait(9.5)  # ⏱️ t = 8:23.00
        
        # Enlarge RC: seconds s text
        self.play(rc_units_4.animate.scale(1.2), run_time=1)  # ⏱️ t = 8:32.50
        self.wait(0.5)  # ⏱️ t = 8:33.50
        
        # GrowArrow diagonal down right arrow from C with caption "How much charge (per volt)"
        # C is the second character in "RC"
        c_pos = rc_units_4[1].get_center() + np.array([0.1, -0.1, 0])  # Position of C in RC
        arrow_1_end = c_pos + np.array([1, -1.0, 0])
        arrow_1 = Arrow(start=c_pos, end=arrow_1_end, stroke_width=4).set_color(BLUE_B)
        arrow_1.fix_in_frame()
        arrow_1_caption = TexText(r"How much $Q$ \\ we want (per volt)", font_size=24, color=WHITE)
        arrow_1_caption.fix_in_frame()
        arrow_1_caption[7].set_color(vibrant_red)
        arrow_1_caption[18:22].set_color(TEAL)
        arrow_1_caption.next_to(arrow_1_end, DOWN, buff=0.1)
        self.play(GrowArrow(arrow_1), run_time=1.0)  # ⏱️ t = 8:34.00
        self.play(FadeInByLetter(arrow_1_caption), run_time=1.0)  # ⏱️ t = 8:35.00
        self.wait(2.5)  # ⏱️ t = 8:36.00
        
        # GrowArrow diagonal down left arrow from R with caption "How fast we \\ can move Q"
        # R is the first character in "RC"
        r_pos = rc_units_4[0].get_center() + np.array([-0.1, -0.1, 0])  # Position of R in RC
        arrow_2_end = r_pos + np.array([-1, -1, 0])
        arrow_2 = Arrow(start=r_pos, end=arrow_2_end, stroke_width=4).set_color(PURPLE)
        arrow_2.fix_in_frame()
        arrow_2_caption = TexText(r"How fast we\\ can move $Q$", font_size=24, color=WHITE)
        arrow_2_caption.fix_in_frame()
        arrow_2_caption[16].set_color(vibrant_red)
        arrow_2_caption.next_to(arrow_2_end, DOWN, buff=0.1)
        self.play(GrowArrow(arrow_2), run_time=1.0)  # ⏱️ t = 8:38.50
        self.play(FadeInByLetter(arrow_2_caption), run_time=1.0)  # ⏱️ t = 8:39.50
        self.wait(5.5)  # ⏱️ t = 8:40.50
        
        # Fade out "units" heading, fade out arrows and captions
        self.play(
            FadeOut(units_heading),
            FadeOut(arrow_1),
            FadeOut(arrow_1_caption),
            FadeOut(arrow_2),
            FadeOut(arrow_2_caption),
            run_time=1.0
        )  # ⏱️ t = 8:46.00
        self.wait(1)  # ⏱️ t = 8:47.00
        
        # Transform RC: seconds s into RC = \tau
        rc_equals_tau = Tex(r"RC = \tau", font_size=40, color=WHITE,t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            r"\tau": GREEN
            })
        rc_equals_tau.fix_in_frame()
        # rc_equals_tau[0:2].set_color(GREEN)  # RC
        # rc_equals_tau[4].set_color(GREEN)  # \tau
        rc_equals_tau.move_to(rc_units_4.get_center())
        self.play(ReplacementTransform(rc_units_4, rc_equals_tau), run_time=1.0)  # ⏱️ t = 8:48.00
        self.wait(2)  # ⏱️ t = 8:49.00
        
        # Below \tau, write "Time \\ constant"
        time_constant_label = TexText("Time constant", font_size=32, color=WHITE).set_color(GREEN)
        time_constant_label.fix_in_frame()
        time_constant_label.next_to(rc_equals_tau, DOWN, buff=0.4)
        self.play(FadeInByLetter(time_constant_label), run_time=1.0)  # ⏱️ t = 8:51.00
        self.wait(0.5)  # ⏱️ t = 8:52.00
        
        # FlashAround RC in the equation at the top
        # Find RC in diff_eq_21 (in the exponential: e^{-t/RC})
        rc_in_eq = diff_eq_21[-3:]  # Approximate location of RC
        self.play(FlashAround(diff_eq_21[14:16], color=YELLOW, stroke_width=5, run_time=0.7))  # ⏱️ t = 8:52.50
        # self.wait(0.5)
        
        # Transform the equation to replace RC with \tau
        diff_eq_22 = Tex(r"Q(t) = Q_0 \left(1 - e^{-\frac{t}{\tau}}\right)", font_size=36, color=WHITE,t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN
            })
        diff_eq_22.fix_in_frame()
        # diff_eq_22[0:2].set_color(vibrant_red)  # Q(t)
        # diff_eq_22[2].set_color(PURPLE_A)  # t
        # diff_eq_22[5:7].set_color(vibrant_red)  # Q_0
        # diff_eq_22[12].set_color(PURPLE_A)  # t
        diff_eq_22[1].set_color(vibrant_red)
        diff_eq_22[3].set_color(vibrant_red)
        diff_eq_22.move_to(diff_eq_21.get_center())
        self.play(ReplacementTransform(diff_eq_21, diff_eq_22), run_time=0.8)  # ⏱️ t = 8:53.20
        # self.wait(0.5)
        
        # Fade out RC = \tau and Time constant heading
        self.play(
            FadeOut(rc_equals_tau),
            FadeOut(time_constant_label),
            run_time=0.7
        )  # ⏱️ t = 8:54.00
        # self.wait(0.5)
        
        # Make a copy of the equation and move it below the graph
        diff_eq_copy = diff_eq_22.copy()
        # diff_eq_copy.next_to(qt_axes, DOWN, buff=0.6)
        self.add(diff_eq_copy)
        self.play(diff_eq_copy.animate.shift(5*DOWN), run_time=1)  # ⏱️ t = 8:54.70
        self.wait(1.3)  # ⏱️ t = 8:55.70
        
        # Write "When t = \tau:" above the copied equation
        when_t_tau = TexText(r"When $t = \tau$:", font_size=32, color=WHITE,t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN
            })
        when_t_tau.fix_in_frame()
        # when_t_tau[2].set_color(PURPLE_A)  # t
        # when_t_tau[4].set_color(GREEN)  # \tau
        when_t_tau.next_to(diff_eq_copy, UP, buff=0.3)
        self.play(FadeInByLetter(when_t_tau), run_time=1.0)  # ⏱️ t = 8:57.00
        self.wait(0.5)  # ⏱️ t = 8:58.00
        
        # Transform the equation below to replace t with \tau
        diff_eq_tau = Tex(r"Q(\tau) = Q_0 \left(1 - e^{-\frac{\tau}{\tau}}\right)", font_size=36, color=WHITE,t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            # "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN
            })
        diff_eq_tau[1].set_color(vibrant_red)
        diff_eq_tau[3].set_color(vibrant_red)
        diff_eq_tau.fix_in_frame()
        # diff_eq_tau[0:2].set_color(vibrant_red)  # Q(\tau)
        # diff_eq_tau[2].set_color(GREEN)  # \tau
        # diff_eq_tau[5:7].set_color(vibrant_red)  # Q_0
        # diff_eq_tau[12].set_color(GREEN)  # \tau (numerator)
        # diff_eq_tau[14].set_color(GREEN)  # \tau (denominator)
        diff_eq_tau.move_to(diff_eq_copy.get_center())
        self.play(ReplacementTransform(diff_eq_copy, diff_eq_tau), run_time=1.0)  # ⏱️ t = 8:58.50
        self.wait(0.5)  # ⏱️ t = 8:59.50
        
        # Transform to cancel \tau/\tau and leave e^-1
        diff_eq_e_minus1 = Tex(r"Q(\tau) = Q_0 \left(1 - e^{-1}\right)", font_size=36, color=WHITE,t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            # "t": PURPLE_A,
            # "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN
            })
        diff_eq_e_minus1[1].set_color(vibrant_red)
        diff_eq_e_minus1[3].set_color(vibrant_red)
        diff_eq_e_minus1.fix_in_frame()
        # diff_eq_e_minus1[0:2].set_color(vibrant_red)  # Q(\tau)
        # diff_eq_e_minus1[2].set_color(GREEN)  # \tau
        # diff_eq_e_minus1[5:7].set_color(vibrant_red)  # Q_0
        diff_eq_e_minus1.move_to(diff_eq_tau.get_center())
        self.play(ReplacementTransform(diff_eq_tau, diff_eq_e_minus1), run_time=1.0)  # ⏱️ t = 9:00.00
        # self.wait(0.5)
        
        # FlashAround (1-e^-1)
        one_minus_e_minus1 = diff_eq_e_minus1[8:15]  # Approximate location of (1-e^-1)
        self.play(FlashAround(one_minus_e_minus1, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 9:01.00
        self.wait(6)  # ⏱️ t = 9:02.00
        
        # Replace (1-e^-1) with 0.63
        diff_eq_063 = Tex(r"Q(\tau) = Q_0 \times 0.63", font_size=36, color=WHITE,t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            # "t": PURPLE_A,
            # "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN
            })
        diff_eq_063.fix_in_frame()
        diff_eq_063[1].set_color(vibrant_red)
        diff_eq_063[3].set_color(vibrant_red)
        # diff_eq_063[0:2].set_color(vibrant_red)  # Q(\tau)
        # diff_eq_063[2].set_color(GREEN)  # \tau
        # diff_eq_063[5:7].set_color(vibrant_red)  # Q_0
        diff_eq_063.move_to(diff_eq_e_minus1.get_center())
        self.play(ReplacementTransform(diff_eq_e_minus1, diff_eq_063), run_time=1.0)  # ⏱️ t = 9:08.00
        self.wait(3)  # ⏱️ t = 9:09.00
        
        # Draw dashed vertical line on graph at \tau going up to curve
        tau_value = 1.0  # Since RC = 1.0, \tau = 1.0
        tau_x_point = qt_axes.coords_to_point(tau_value, 0)
        tau_y_value = qt_function(tau_value)
        tau_curve_point = qt_axes.coords_to_point(tau_value, tau_y_value)
        tau_vertical_line = DashedLine(
            start=tau_x_point,
            end=tau_curve_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        tau_vertical_line.fix_in_frame()
        
        # Draw horizontal dashed line from curve to y-axis
        y_axis_point = qt_axes.coords_to_point(0, tau_y_value)
        tau_horizontal_line = DashedLine(
            start=tau_curve_point,
            end=y_axis_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        tau_horizontal_line.fix_in_frame()
        
        # Write "0.63 Q_0" to the left of the horizontal line
        q063_label = Tex(r"0.63 Q_0", font_size=24, color=WHITE)
        q063_label.fix_in_frame()
        q063_label[4:6].set_color(vibrant_red)  # Q_0
        q063_label.next_to(tau_horizontal_line, LEFT, buff=0.2)
        
        # Add \tau label on x-axis
        tau_axis_label = Tex(r"\tau", font_size=24, color=WHITE)
        tau_axis_label.fix_in_frame()
        tau_axis_label.set_color(GREEN)
        tau_axis_label.next_to(tau_x_point, DOWN, buff=0.2)
        
        self.play(
            DrawBorderThenFill(tau_vertical_line),
            DrawBorderThenFill(tau_horizontal_line),
            FadeInByLetter(q063_label),
            FadeInByLetter(tau_axis_label),
            run_time=1.0
        )  # ⏱️ t = 9:12.00
        self.wait(6.0)  # ⏱️ t = 9:13.00
        
        # FlashAround "When t = \tau", transform to "When t = 2\tau:"
        self.play(FlashAround(when_t_tau, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 9:19.00
        # self.wait(0.3)
        
        when_t_2tau = TexText(r"When $t = 2\tau$:", font_size=32, color=WHITE,t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN
            })
        when_t_2tau.fix_in_frame()
        # when_t_2tau[2].set_color(PURPLE_A)  # t
        # when_t_2tau[4].set_color(GREEN)  # 2\tau
        when_t_2tau.move_to(when_t_tau.get_center())
        
        # Simultaneously transform the number below to 1-e^-2
        diff_eq_e_minus2 = Tex(r"Q(2\tau) = Q_0 \left(1 - e^{-2}\right)", font_size=36, color=WHITE,t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            # "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN
            })
        diff_eq_e_minus2.fix_in_frame()
        diff_eq_e_minus2[1].set_color(vibrant_red)
        diff_eq_e_minus2[4].set_color(vibrant_red)
        # diff_eq_e_minus2[0:2].set_color(vibrant_red)  # Q(2\tau)
        # diff_eq_e_minus2[2:4].set_color(GREEN)  # 2\tau
        # diff_eq_e_minus2[5:7].set_color(vibrant_red)  # Q_0
        diff_eq_e_minus2.move_to(diff_eq_063.get_center())
        
        self.play(
            ReplacementTransform(when_t_tau, when_t_2tau),
            ReplacementTransform(diff_eq_063, diff_eq_e_minus2),
            run_time=1.0
        )  # ⏱️ t = 9:20.00
        self.wait(3)  # ⏱️ t = 9:21.00
        
        # Transform to 0.87
        diff_eq_087 = Tex(r"Q(2\tau) = Q_0 \times 0.87", font_size=36, color=WHITE,t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            # "t": PURPLE_A,
            # "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN
            })
        diff_eq_087.fix_in_frame()
        diff_eq_087[1].set_color(vibrant_red)
        diff_eq_087[4].set_color(vibrant_red)
        # diff_eq_087[0:2].set_color(vibrant_red)  # Q(2\tau)
        # diff_eq_087[2:4].set_color(GREEN)  # 2\tau
        # diff_eq_087[5:7].set_color(vibrant_red)  # Q_0
        diff_eq_087.move_to(diff_eq_e_minus2.get_center())
        self.play(ReplacementTransform(diff_eq_e_minus2, diff_eq_087), run_time=1.0)  # ⏱️ t = 9:24.00
        self.wait(0.5)  # ⏱️ t = 9:25.00
        
        # Draw dashed lines at t=2\tau and 0.87
        tau2_value = 2.0
        tau2_x_point = qt_axes.coords_to_point(tau2_value, 0)
        tau2_y_value = qt_function(tau2_value)
        tau2_curve_point = qt_axes.coords_to_point(tau2_value, tau2_y_value)
        tau2_vertical_line = DashedLine(
            start=tau2_x_point,
            end=tau2_curve_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        tau2_vertical_line.fix_in_frame()
        
        y_axis_point_2tau = qt_axes.coords_to_point(0, tau2_y_value)
        tau2_horizontal_line = DashedLine(
            start=tau2_curve_point,
            end=y_axis_point_2tau,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        tau2_horizontal_line.fix_in_frame()
        
        q087_label = Tex(r"0.87 Q_0", font_size=24, color=WHITE,t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN
            })
        q087_label.fix_in_frame()
        # q087_label[2:4].set_color(vibrant_red)  # Q_0
        q087_label.next_to(tau2_horizontal_line, LEFT, buff=0.2)
        
        # Add 2\tau label on x-axis
        tau2_axis_label = Tex(r"2\tau", font_size=24, color=WHITE)
        tau2_axis_label.fix_in_frame()
        tau2_axis_label[1].set_color(GREEN)
        tau2_axis_label.next_to(tau2_x_point, DOWN, buff=0.2)
        
        self.play(
            DrawBorderThenFill(tau2_vertical_line),
            DrawBorderThenFill(tau2_horizontal_line),
            FadeInByLetter(q087_label),
            FadeInByLetter(tau2_axis_label),
            run_time=1.0
        )  # ⏱️ t = 9:25.50
        self.wait(1.0)  # ⏱️ t = 9:26.50
        
        # Repeat for t = 3\tau
        self.play(FlashAround(when_t_2tau, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 9:27.50
        self.wait(0.3)  # ⏱️ t = 9:28.50
        
        when_t_3tau = TexText(r"When $t = 3\tau$:", font_size=32, color=WHITE,t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN
            })
        when_t_3tau.fix_in_frame()
        # when_t_3tau[2].set_color(PURPLE_A)  # t
        # when_t_3tau[4].set_color(GREEN)  # 3\tau
        when_t_3tau.move_to(when_t_2tau.get_center())
        
        diff_eq_e_minus3 = Tex(r"Q(3\tau) = Q_0 \left(1 - e^{-3}\right)", font_size=36, color=WHITE,t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            # "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN
            })
        diff_eq_e_minus3.fix_in_frame()
        diff_eq_e_minus3[1].set_color(vibrant_red)
        diff_eq_e_minus3[4].set_color(vibrant_red)
        # diff_eq_e_minus3[0:2].set_color(vibrant_red)  # Q(3\tau)
        # diff_eq_e_minus3[2:4].set_color(GREEN)  # 3\tau
        # diff_eq_e_minus3[5:7].set_color(vibrant_red)  # Q_0
        diff_eq_e_minus3.move_to(diff_eq_087.get_center())
        
        self.play(
            ReplacementTransform(when_t_2tau, when_t_3tau),
            ReplacementTransform(diff_eq_087, diff_eq_e_minus3),
            run_time=1.0
        )  # ⏱️ t = 9:28.80
        self.wait(0.5)  # ⏱️ t = 9:29.80
        
        # Transform to number (1-e^-3 ≈ 0.95)
        diff_eq_095 = Tex(r"Q(3\tau) = Q_0 \times 0.95", font_size=36, color=WHITE,t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            # "t": PURPLE_A,
            # "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN
            })
        diff_eq_095.fix_in_frame()
        # diff_eq_095[0:2].set_color(vibrant_red)  # Q(3\tau)
        # diff_eq_095[2:4].set_color(GREEN)  # 3\tau
        # diff_eq_095[5:7].set_color(vibrant_red)  # Q_0
        diff_eq_095.move_to(diff_eq_e_minus3.get_center())
        self.play(ReplacementTransform(diff_eq_e_minus3, diff_eq_095), run_time=1.0)  # ⏱️ t = 9:30.30
        self.wait(0.5)  # ⏱️ t = 9:31.30
        
        # Draw dashed lines at t=3\tau and 0.95
        tau3_value = 3.0
        tau3_x_point = qt_axes.coords_to_point(tau3_value, 0)
        tau3_y_value = qt_function(tau3_value)
        tau3_curve_point = qt_axes.coords_to_point(tau3_value, tau3_y_value)
        tau3_vertical_line = DashedLine(
            start=tau3_x_point,
            end=tau3_curve_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        tau3_vertical_line.fix_in_frame()
        
        y_axis_point_3tau = qt_axes.coords_to_point(0, tau3_y_value)
        tau3_horizontal_line = DashedLine(
            start=tau3_curve_point,
            end=y_axis_point_3tau,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        tau3_horizontal_line.fix_in_frame()
        
        q095_label = Tex(r"0.95 Q_0", font_size=24, color=WHITE)
        q095_label.fix_in_frame()
        q095_label[4:6].set_color(vibrant_red)  # Q_0
        q095_label.next_to(tau3_horizontal_line, LEFT, buff=0.2)
        
        # Add 3\tau label on x-axis
        tau3_axis_label = Tex(r"3\tau", font_size=24, color=WHITE)
        tau3_axis_label.fix_in_frame()
        tau3_axis_label[1].set_color(GREEN)
        tau3_axis_label.next_to(tau3_x_point, DOWN, buff=0.2)
        
        self.play(
            DrawBorderThenFill(tau3_vertical_line),
            DrawBorderThenFill(tau3_horizontal_line),
            FadeInByLetter(q095_label),
            FadeInByLetter(tau3_axis_label),
            run_time=1.0
        )  # ⏱️ t = 9:31.80
        self.wait(1.0)  # ⏱️ t = 9:32.80
        
        # After t = 3\tau, fade out the t = 3\tau text and number, but leave dashed lines and labels
        self.play(
            FadeOut(when_t_3tau),
            FadeOut(diff_eq_095),
            run_time=1.0
        )  # ⏱️ t = 9:33.80
        self.wait(0.2)  # ⏱️ t = 9:34.80
        
        # FlashAround V_0, then C, then R labels on the graph
        # V_0 label is next to the battery in the circuit (still visible)
        self.play(FlashAround(v0_label, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 9:35.00
        # self.wait(0.5)
        
        # FlashAround C - capacitance label was faded out, but we can flash around the circuit capacitor
        # or create a temporary label. Let's flash around the circuit capacitor symbol
        self.play(FlashAround(circuit_capacitor, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 9:36.00
        # self.wait(0.5)
        
        # FlashAround R - resistance label was faded out, but we can flash around the resistor
        self.play(FlashAround(resistor, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 9:37.00
        self.wait(0.5)  # ⏱️ t = 9:38.00
        
        # Finally, FlashAround the Q(t) = ... equation
        self.play(FlashAround(diff_eq_22, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 9:38.50
        self.wait(5.0)  # ⏱️ t = 9:39.50


class RC3(InteractiveScene):
    def construct(self):
        # Set up camera and lighting (same as RC1 and RC2)
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        self.camera.frame.set_focal_distance(100)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_11_RC/audio/Lecture_11_RC_3.mp3')

        # Color definitions
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        metallic_silver = "#808080"
        
        # Recreate everything still onscreen at the end of RC2 - EXACTLY as positioned
        # Circuit elements (recreate from RC2 exactly)
        circuit_center = np.array([-3.5, 0, 0])
        wire_spacing = 2.0
        circuit_height = 2.5
        battery_scale = 1.2
        
        # Recreate battery (exact from RC2)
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
        battery.move_to(circuit_center + np.array([-wire_spacing, 0, 0]))
        battery.fix_in_frame()
        
        # Battery labels (exact from RC2)
        plus_label = TexText("+", font_size=28).set_color(vibrant_red)
        plus_label.fix_in_frame()
        plus_label.move_to(circuit_center + np.array([-wire_spacing + 0.5, 0.4 * battery_scale, 0]))
        
        minus_label = TexText(r"$-$", font_size=28).set_color(vibrant_blue)
        minus_label.fix_in_frame()
        minus_label.move_to(circuit_center + np.array([-wire_spacing + 0.5, -0.4 * battery_scale, 0]))
        
        # Resistor (exact from RC2)
        resistor = Rectangle(
            width=0.4,
            height=1.0,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        )
        resistor.move_to(circuit_center + np.array([wire_spacing, 1.0, 0]))
        resistor.fix_in_frame()
        
        # Capacitor in circuit (exact from RC2 - only 2 lines)
        cap_y_pos = circuit_center[1] - 1.0
        cap_x_wire = circuit_center[0] + wire_spacing
        cap_line_length = 1.2
        cap_vertical_gap = 0.3
        cap_horizontal_gap = 0.4
        
        cap_line_top_left = Line(
            start=np.array([cap_x_wire + cap_horizontal_gap, cap_y_pos + cap_vertical_gap/2, 0]),
            end=np.array([cap_x_wire - cap_horizontal_gap, cap_y_pos + cap_vertical_gap/2, 0]),
            stroke_width=5,
            color=WHITE
        )
        cap_line_bottom_left = Line(
            start=np.array([cap_x_wire + cap_horizontal_gap, cap_y_pos - cap_vertical_gap/2, 0]),
            end=np.array([cap_x_wire - cap_horizontal_gap, cap_y_pos - cap_vertical_gap/2, 0]),
            stroke_width=5,
            color=WHITE
        )
        circuit_capacitor = VGroup(cap_line_top_left, cap_line_bottom_left)
        circuit_capacitor.fix_in_frame()
        
        # Wires (exact from RC2)
        wire_top_horizontal = Line(
            start=circuit_center + np.array([-wire_spacing, circuit_height, 0]),
            end=circuit_center + np.array([wire_spacing, circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_top_horizontal.fix_in_frame()
        
        wire_left_top = Line(
            start=circuit_center + np.array([-wire_spacing, circuit_height, 0]),
            end=circuit_center + np.array([-wire_spacing, 0.25 * battery_scale, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_left_top.fix_in_frame()
        
        wire_left_bottom = Line(
            start=circuit_center + np.array([-wire_spacing, -0.25 * battery_scale, 0]),
            end=circuit_center + np.array([-wire_spacing, -circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_left_bottom.fix_in_frame()
        
        resistor_top_y = circuit_center[1] + 1.0 + 0.5
        resistor_bottom_y = circuit_center[1] + 1.0 - 0.5
        cap_top_y = cap_y_pos + cap_vertical_gap/2
        cap_bottom_y = cap_y_pos - cap_vertical_gap/2
        
        wire_right_top = Line(
            start=circuit_center + np.array([wire_spacing, circuit_height, 0]),
            end=circuit_center + np.array([wire_spacing, resistor_top_y, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_top.fix_in_frame()
        
        wire_right_mid1 = Line(
            start=circuit_center + np.array([wire_spacing, resistor_bottom_y, 0]),
            end=circuit_center + np.array([wire_spacing, cap_top_y, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_mid1.fix_in_frame()
        
        wire_right_mid2 = Line(
            start=circuit_center + np.array([wire_spacing, cap_bottom_y, 0]),
            end=circuit_center + np.array([wire_spacing, -circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_mid2.fix_in_frame()
        
        wire_bottom_horizontal = Line(
            start=circuit_center + np.array([-wire_spacing, -circuit_height, 0]),
            end=circuit_center + np.array([wire_spacing, -circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_bottom_horizontal.fix_in_frame()
        
        circuit_wires = VGroup(
            wire_top_horizontal, wire_left_top, wire_left_bottom,
            wire_right_top, wire_right_mid1, wire_right_mid2, wire_bottom_horizontal
        )
        
        # Circuit labels (R, C, V_0) - these are still visible at end of RC2
        v0_label = Tex(r"V_0", font_size=32, color=WHITE)
        v0_label.fix_in_frame()
        v0_label.next_to(battery, RIGHT, buff=0.2)
        v0_label.set_color(TEAL)
        
        r_label = Tex(r"R", font_size=32, color=WHITE)
        r_label.fix_in_frame()
        r_label.next_to(resistor, RIGHT, buff=0.2)
        r_label.set_color(PURPLE)
        
        c_label = Tex(r"C", font_size=32, color=WHITE)
        c_label.fix_in_frame()
        c_label.next_to(circuit_capacitor, RIGHT, buff=0.2)
        c_label.set_color(BLUE_B)
        
        # Group wires for coloring (needed later) - exact grouping from RC2
        upper_wires = VGroup(wire_left_top, wire_top_horizontal, wire_right_top, wire_right_mid1)
        lower_wires = VGroup(wire_right_mid2, wire_bottom_horizontal, wire_left_bottom)
        
        # Set circuit to charged state (red/blue colors) as at end of RC2
        for wire in upper_wires:
            wire.set_color(vibrant_red)
        for wire in lower_wires:
            wire.set_color(vibrant_blue)
        cap_line_top_left.set_color(vibrant_red)
        cap_line_bottom_left.set_color(vibrant_blue)
        
        # Add circuit to scene instantly
        self.add(
            battery, resistor, circuit_capacitor, circuit_wires,
            plus_label, minus_label, v0_label, r_label, c_label
        )
        
        # Recreate the equation at the top: Q(t) = Q_0 (1 - e^{-t/τ})
        # Position: In RC2, the equation sequence starts at [3, -2.5, 0] (lower right)
        # Then v0_equals is next_to(kirchhoff_voltage_law, DOWN, buff=0.4).shift(LEFT) ≈ [2.5, -2.9, 0]
        # Then shifted UP * 2, so ≈ [2.5, -0.9, 0]
        # Then diff_eq_21 is shifted UP * 3.25, so ≈ [2.5, 2.35, 0]
        # diff_eq_22.move_to(diff_eq_21.get_center()), so also at [2.5, 2.35, 0]
        diff_eq_22 = Tex(r"Q(t) = Q_0 \left(1 - e^{-\frac{t}{\tau}}\right)", font_size=36, color=WHITE,t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN
            })
        diff_eq_22.fix_in_frame()
        diff_eq_22[1].set_color(vibrant_red)  # Q(t)
        diff_eq_22[3].set_color(vibrant_red)
        # diff_eq_22[2].set_color(PURPLE_A)  # t
        # diff_eq_22[5:7].set_color(vibrant_red)  # Q_0
        # diff_eq_22[12].set_color(PURPLE_A)  # t
        diff_eq_22.move_to(np.array([3.46327887, 3.01858309, 0]))  # Exact position from RC2 (right side)
        self.add(diff_eq_22)
        
        # Recreate the graph - exact position from RC2
        # In RC2, graph_origin = diff_eq_21.get_center() + np.array([0, -2, 0])
        # diff_eq_21 is at [2.5, 2.35, 0] after shift, so graph_origin is at [2.5, 0.35, 0]
        graph_width = 4.0
        graph_height = 2.5
        graph_origin = np.array([3.46327883, 1.01858307, 0])  # Exact position from RC2 (right side)
        
        qt_axes = Axes(
            x_range=[0, 5, 5],
            y_range=[0, 3.5, 3.5],
            width=graph_width,
            height=graph_height,
            x_axis_config={"include_tip": True, "include_numbers": False},
            y_axis_config={"include_tip": True, "include_numbers": False},
        )
        qt_axes.fix_in_frame()
        qt_axes.move_to(graph_origin)
        
        # Axis labels
        t_axis_label = Tex("t", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        t_axis_label.fix_in_frame()
        # t_axis_label[0].set_color(PURPLE_A)
        t_axis_label.next_to(qt_axes.get_x_axis().get_end(), DOWN, buff=0.2)
        
        q_axis_label = Tex("Q(t)", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q_axis_label.fix_in_frame()
        q_axis_label[1].set_color(vibrant_red)
        q_axis_label[3].set_color(vibrant_red)
        q_axis_label.next_to(qt_axes.get_y_axis().get_end(), LEFT, buff=0.2)
        
        # Q(t) function
        q0_value = 3.0
        rc_value = 1.0  # τ = RC = 1.0
        
        def qt_function(t):
            return q0_value * (1 - np.exp(-t / rc_value))
        
        qt_graph = qt_axes.get_graph(
            qt_function,
            x_range=[0, 5],
            color=vibrant_red,
            stroke_width=3
        )
        qt_graph.fix_in_frame()
        
        # Q_0 label and dashed line (horizontal line from y-axis to end of curve)
        max_q_point = qt_axes.coords_to_point(5.0, q0_value)
        y_axis_start = qt_axes.coords_to_point(0, q0_value)
        q0_dashed_line = DashedLine(
            start=y_axis_start,
            end=max_q_point,
            stroke_color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        q0_dashed_line.fix_in_frame()
        q0_graph_label = Tex("Q_0", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q0_graph_label.fix_in_frame()
        # q0_graph_label[0:2].set_color(vibrant_red)
        q0_graph_label.next_to(q0_dashed_line, LEFT, buff=0.2)
        
        # Glowdot at the end of the curve (at t=5, Q=Q_0)
        end_point = qt_axes.coords_to_point(5.0, q0_value)
        qt_glowdot = GlowDot(
            center=end_point,
            radius=0.15,
            color=WHITE,
            glow_factor=2.5
        )
        qt_glowdot.fix_in_frame()
        
        # τ measureline and labels
        tau_value = 1.0
        tau_x_point = qt_axes.coords_to_point(tau_value, 0)
        tau_y_value = qt_function(tau_value)
        tau_curve_point = qt_axes.coords_to_point(tau_value, tau_y_value)
        tau_vertical_line = DashedLine(
            start=tau_x_point,
            end=tau_curve_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        tau_vertical_line.fix_in_frame()
        y_axis_point = qt_axes.coords_to_point(0, tau_y_value)
        tau_horizontal_line = DashedLine(
            start=tau_curve_point,
            end=y_axis_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        tau_horizontal_line.fix_in_frame()
        q063_label = Tex(r"0.63 Q_0", font_size=24, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q063_label.fix_in_frame()
        # q063_label[2:4].set_color(vibrant_red)
        q063_label.next_to(tau_horizontal_line, LEFT, buff=0.2)
        tau_axis_label = Tex(r"\tau", font_size=24, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        tau_axis_label.fix_in_frame()
        # tau_axis_label.set_color(GREEN)
        tau_axis_label.next_to(tau_x_point, DOWN, buff=0.2)
        
        # 2τ measureline and labels
        tau2_value = 2.0
        tau2_x_point = qt_axes.coords_to_point(tau2_value, 0)
        tau2_y_value = qt_function(tau2_value)
        tau2_curve_point = qt_axes.coords_to_point(tau2_value, tau2_y_value)
        tau2_vertical_line = DashedLine(
            start=tau2_x_point,
            end=tau2_curve_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        tau2_vertical_line.fix_in_frame()
        y_axis_point_2tau = qt_axes.coords_to_point(0, tau2_y_value)
        tau2_horizontal_line = DashedLine(
            start=tau2_curve_point,
            end=y_axis_point_2tau,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        tau2_horizontal_line.fix_in_frame()
        q087_label = Tex(r"0.87 Q_0", font_size=24, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q087_label.fix_in_frame()
        # q087_label[2:4].set_color(vibrant_red)
        q087_label.next_to(tau2_horizontal_line, LEFT, buff=0.2)
        tau2_axis_label = Tex(r"2\tau", font_size=24, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        tau2_axis_label.fix_in_frame()
        # tau2_axis_label.set_color(GREEN)
        tau2_axis_label.next_to(tau2_x_point, DOWN, buff=0.2)
        
        # 3τ measureline and labels
        tau3_value = 3.0
        tau3_x_point = qt_axes.coords_to_point(tau3_value, 0)
        tau3_y_value = qt_function(tau3_value)
        tau3_curve_point = qt_axes.coords_to_point(tau3_value, tau3_y_value)
        tau3_vertical_line = DashedLine(
            start=tau3_x_point,
            end=tau3_curve_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        tau3_vertical_line.fix_in_frame()
        y_axis_point_3tau = qt_axes.coords_to_point(0, tau3_y_value)
        tau3_horizontal_line = DashedLine(
            start=tau3_curve_point,
            end=y_axis_point_3tau,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        tau3_horizontal_line.fix_in_frame()
        q095_label = Tex(r"0.95 Q_0", font_size=24, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q095_label.fix_in_frame()
        # q095_label[2:4].set_color(vibrant_red)
        q095_label.next_to(tau3_horizontal_line, LEFT, buff=0.2)
        tau3_axis_label = Tex(r"3\tau", font_size=24, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        tau3_axis_label.fix_in_frame()
        # tau3_axis_label.set_color(GREEN)
        tau3_axis_label.next_to(tau3_x_point, DOWN, buff=0.2)
        
        # Add all graph elements instantly
        self.add(
            qt_axes, t_axis_label, q_axis_label, qt_graph,
            q0_graph_label, q0_dashed_line, qt_glowdot,
            tau_vertical_line, tau_horizontal_line, q063_label, tau_axis_label,
            tau2_vertical_line, tau2_horizontal_line, q087_label, tau2_axis_label,
            tau3_vertical_line, tau3_horizontal_line, q095_label, tau3_axis_label
        )
        
        self.wait(5)  # ⏱️ t = 0:00.00
        
        # Write heading "Voltage V" below the graph
        voltage_heading = TexText(r"Voltage $V$", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            }).set_color(TEAL)
        voltage_heading.fix_in_frame()
        # voltage_heading.set_color(TEAL)
        voltage_heading.next_to(qt_axes, DOWN, buff=0.5)
        self.play(FadeInByLetter(voltage_heading), run_time=1.0)  # ⏱️ t = 0:05.00
        # self.wait(0.5)
        
        # Make another copy of the Q = Q_0 equation and animate it shifting down by 5
        diff_eq_copy2 = diff_eq_22.copy()
        self.add(diff_eq_copy2)
        self.play(diff_eq_copy2.animate.shift(DOWN * 4.75), run_time=1.0)  # ⏱️ t = 0:06.00
        # self.wait(0.5)
        
        # Write below this: V(t) = Q(t)/C
        v_equals_q_c = Tex(r"V(t) = \frac{Q(t)}{C}", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v_equals_q_c.fix_in_frame()
        # v_equals_q_c[0:2].set_color(TEAL)  # V(t)
        # v_equals_q_c[2].set_color(PURPLE_A)  # t
        # v_equals_q_c[4:6].set_color(vibrant_red)  # Q(t)
        # v_equals_q_c[7].set_color(BLUE_B)  # C
        v_equals_q_c.next_to(diff_eq_copy2, DOWN, buff=0.4)
        self.play(FadeInByLetter(v_equals_q_c), run_time=1.0)  # ⏱️ t = 0:07.00
        self.wait(2)  # ⏱️ t = 0:08.00
        
        # Transform the copied equation to show Q(t)/C = Q_0/C (brackets as before)
        q_over_c_eq = Tex(r"\frac{Q(t)}{C} = \frac{Q_0}{C} \left(1 - e^{-\frac{t}{\tau}}\right)", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q_over_c_eq.fix_in_frame()
        # q_over_c_eq[1:3].set_color(vibrant_red)  # Q(t)
        # q_over_c_eq[2].set_color(PURPLE_A)  # t
        # q_over_c_eq[4].set_color(BLUE_B)  # C
        # q_over_c_eq[6:8].set_color(vibrant_red)  # Q_0
        # q_over_c_eq[9].set_color(BLUE_B)  # C
        # q_over_c_eq[14].set_color(PURPLE_A)  # t
        q_over_c_eq.move_to(diff_eq_copy2.get_center())
        self.play(ReplacementTransform(diff_eq_copy2, q_over_c_eq), run_time=1.0)  # ⏱️ t = 0:10.00
        self.wait(0.5)  # ⏱️ t = 0:11.00
        self.play(FadeOutByLetter(v_equals_q_c))  # ⏱️ t = 0:11.50
        
        # Transform again to show V(t) = V_0 (brackets as before)
        v_equals_v0 = Tex(r"V(t) = V_0 \left(1 - e^{-\frac{t}{\tau}}\right)", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v_equals_v0.fix_in_frame()
        # v_equals_v0[0:2].set_color(TEAL)  # V(t)
        # v_equals_v0[2].set_color(PURPLE_A)  # t
        # v_equals_v0[4:6].set_color(TEAL)  # V_0
        # v_equals_v0[11].set_color(PURPLE_A)  # t
        v_equals_v0.move_to(q_over_c_eq.get_center())
        self.play(ReplacementTransform(q_over_c_eq, v_equals_v0), run_time=1.0)  # ⏱️ t = 0:12.50
        self.wait(5.5)  # ⏱️ t = 0:13.50
        
        # FadeOutByLetter the Voltage subheading and the Q = Q_0 equation at the top
        self.play(
            FadeOutByLetter(voltage_heading),
            FadeOutByLetter(diff_eq_22),
            run_time=1.0
        )  # ⏱️ t = 0:19.00
        self.wait(0.5)  # ⏱️ t = 0:20.00
        
        # Shift up the V(t) = V_0 equation to lie above the graph
        self.play(
            v_equals_v0.animate.move_to(diff_eq_22.get_center()),
            run_time=0.8
        )  # ⏱️ t = 0:20.50
        self.wait(0.5)  # ⏱️ t = 0:21.30
        
        # Transform the graph to be a plot of V(t) vs t
        # Replace y axis labels
        v_axis_label = Tex("V(t)", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v_axis_label.fix_in_frame()
        # v_axis_label.set_color(TEAL)
        # v_axis_label[1].set_color(PURPLE_A)
        v_axis_label.move_to(q_axis_label.get_center())
        
        # Change the 3 y axis markers
        v063_label = Tex(r"0.63 V_0", font_size=24, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v063_label.fix_in_frame()
        # v063_label[2:4].set_color(TEAL)  # V_0
        v063_label.move_to(q063_label.get_center())
        
        v087_label = Tex(r"0.87 V_0", font_size=24, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v087_label.fix_in_frame()
        # v087_label[2:4].set_color(TEAL)  # V_0
        v087_label.move_to(q087_label.get_center())
        
        v095_label = Tex(r"0.95 V_0", font_size=24, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v095_label.fix_in_frame()
        # v095_label[2:4].set_color(TEAL)  # V_0
        v095_label.move_to(q095_label.get_center())

        v0_graph_label = Tex("V_0", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v0_graph_label.fix_in_frame()
        # q0_graph_label[0:2].set_color(vibrant_red)
        v0_graph_label.next_to(q0_dashed_line, LEFT, buff=0.2)
        
        # Change curve color to TEAL
        def vt_function(t):
            v0_value = 3.0  # V_0 = Q_0/C, using same scale
            return v0_value * (1 - np.exp(-t / rc_value))
        
        vt_graph = qt_axes.get_graph(
            vt_function,
            x_range=[0, 5],
            color=TEAL,
            stroke_width=3
        )
        vt_graph.fix_in_frame()
        
        # Move glowdot to end of V(t) curve (same position since both curves have same max value)
        v_end_point = qt_axes.coords_to_point(5.0, vt_function(5.0))
        
        self.play(
            ReplacementTransform(q_axis_label, v_axis_label),
            ReplacementTransform(qt_graph, vt_graph),
            ReplacementTransform(q063_label, v063_label),
            ReplacementTransform(q087_label, v087_label),
            ReplacementTransform(q095_label, v095_label),
            ReplacementTransform(q0_graph_label, v0_graph_label),
            qt_glowdot.animate.move_to(v_end_point),
            run_time=1.0
        )  # ⏱️ t = 0:21.80
        self.wait(1.0)  # ⏱️ t = 0:22.80
        
        # Before animating out the V = V_0 equation, show glowdot moving back and circuit returning to white
        # At this point we're on the V(t) graph, so use vt_function
        def exponential_charge(t: float) -> float:
            k = 2.0  # Same rate as charging
            return 1 - np.exp(-k * t)
        
        def update_discharging_with_graph(mob, alpha: float):
            # Go backwards: alpha goes from 0 to 1, but we want to go from end to start
            reverse_alpha = 1.0 - alpha
            
            max_t = 5.0
            current_t = max_t * reverse_alpha
            current_v = vt_function(current_t)  # Use V(t) function since we're on V(t) graph
            current_point = qt_axes.coords_to_point(current_t, current_v)
            qt_glowdot.move_to(current_point)
            
            # Update circuit colors back to white
            exp_alpha = exponential_charge(reverse_alpha)
            for wire in upper_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            for wire in lower_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
            
            cap_line_top_left.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            cap_line_bottom_left.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
        
        dummy_discharge = Dot().set_opacity(0)
        self.add(dummy_discharge)
        self.play(
            UpdateFromAlphaFunc(dummy_discharge, update_discharging_with_graph),
            run_time=3.0
        )  # ⏱️ t = 0:23.80
        self.remove(dummy_discharge)
        self.wait(1.5)  # ⏱️ t = 0:26.80
        
        # Animate out the V = V_0 equation at the top
        self.play(FadeOut(v_equals_v0), run_time=1.0)  # ⏱️ t = 0:28.30
        # self.wait(0.5)
        
        # Fade out everything on the graph besides the axes themselves and the t label
        # Also simultaneously animate back the color of the circuit diagram to white
        # Reset circuit colors to white
        for wire in upper_wires:
            wire.set_color(WHITE)
        for wire in lower_wires:
            wire.set_color(WHITE)
        cap_line_top_left.set_color(WHITE)
        # cap_line_top_right.set_color(WHITE)
        cap_line_bottom_left.set_color(WHITE)
        # cap_line_bottom_right.set_color(WHITE)
        
        self.play(
            FadeOut(v_axis_label),
            FadeOut(vt_graph),
            FadeOut(q0_graph_label),
            FadeOut(q0_dashed_line),
            FadeOut(tau_vertical_line),
            FadeOut(tau_horizontal_line),
            FadeOut(v063_label),
            FadeOut(tau_axis_label),
            FadeOut(tau2_vertical_line),
            FadeOut(tau2_horizontal_line),
            FadeOut(v087_label),
            FadeOut(tau2_axis_label),
            FadeOut(tau3_vertical_line),
            FadeOut(tau3_horizontal_line),
            FadeOut(v095_label),
            FadeOut(v0_graph_label),
            FadeOut(tau3_axis_label),
            FadeOut(qt_glowdot),  # Fade out glowdot when V(t) curve is animated out
            run_time=1.0
        )  # ⏱️ t = 0:29.30
        self.wait(0.7)  # ⏱️ t = 0:30.30
        
        # Write "Current" heading below the graph
        current_heading = TexText(r"Current $I$", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            }).set_color(RED_A)
        current_heading.fix_in_frame()
        # current_heading.set_color(RED_A)
        current_heading.next_to(qt_axes, DOWN, buff=0.4)
        # self.play(, run_time=1.0)
        # self.wait(0.5)
        
        # Write I(t) next to the y axis
        i_axis_label = Tex("I(t)", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        i_axis_label.fix_in_frame()
        # i_axis_label.set_color(RED_A)
        i_axis_label[1].set_color(RED_A)
        i_axis_label[3].set_color(RED_A)
        i_axis_label.next_to(qt_axes.get_y_axis().get_end(), LEFT, buff=0.2)
        self.play(FadeInByLetter(current_heading),FadeInByLetter(i_axis_label), run_time=1.0)  # ⏱️ t = 0:31.00
        # self.wait(0.5)

        
        # Below the current heading, write I(t) = dQ(t)/dt
        i_equals_dq_dt = Tex(r"I(t) = \frac{dQ(t)}{dt}", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        i_equals_dq_dt.fix_in_frame()
        i_equals_dq_dt[1].set_color(RED_A)
        i_equals_dq_dt[3].set_color(RED_A)
        i_equals_dq_dt[7].set_color(vibrant_red)
        i_equals_dq_dt[9].set_color(vibrant_red)
        # i_equals_dq_dt[0:2].set_color(RED_A)  # I(t)
        # i_equals_dq_dt[2].set_color(PURPLE_A)  # t
        # i_equals_dq_dt[5:7].set_color(vibrant_red)  # Q(t)
        # i_equals_dq_dt[8].set_color(PURPLE_A)  # t
        i_equals_dq_dt.next_to(current_heading, DOWN, buff=0.4)
        self.play(FadeInByLetter(i_equals_dq_dt), run_time=1.0)  # ⏱️ t = 0:32.00
        self.wait(3)  # ⏱️ t = 0:33.00
        
        # Write below that the Q(t) = Q_0 equation
        q_eq_below = Tex(r"Q(t) = Q_0 \left(1 - e^{-\frac{t}{\tau}}\right)", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q_eq_below.fix_in_frame()
        q_eq_below[1].set_color(vibrant_red)
        q_eq_below[3].set_color(vibrant_red)
        # q_eq_below[0:2].set_color(vibrant_red)  # Q(t)
        # q_eq_below[2].set_color(PURPLE_A)  # t
        # q_eq_below[5:7].set_color(vibrant_red)  # Q_0
        # q_eq_below[12].set_color(PURPLE_A)  # t
        q_eq_below.next_to(i_equals_dq_dt, DOWN, buff=0.4)
        self.play(FadeInByLetter(q_eq_below), run_time=1.0)  # ⏱️ t = 0:36.00
        self.wait(0.5)  # ⏱️ t = 0:37.00
        
        # Transform I(t) = dQ/dt into d/dt Q_0(...)
        d_dt_q0 = Tex(r"I(t) = \frac{d}{dt} Q_0 \left(1 - e^{-\frac{t}{\tau}}\right)", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        d_dt_q0.fix_in_frame()
        d_dt_q0[1].set_color(RED_A)
        d_dt_q0[3].set_color(RED_A)
        # d_dt_q0[3:5].set_color(vibrant_red)  # Q_0
        # d_dt_q0[10].set_color(PURPLE_A)  # t
        d_dt_q0.move_to(i_equals_dq_dt.get_center())
        self.play(ReplacementTransform(i_equals_dq_dt, d_dt_q0), FadeOutByLetter(q_eq_below), run_time=1.0)  # ⏱️ t = 0:37.50
        # self.wait(0.5)
        
        # FadeOutByLetter the Q(t) = Q_0 equation below
        # self.play(, run_time=1.0)
        # self.wait(0.5)
        
        # Transform to d/dt(Q_0 – Q_0 e^-t/RC)
        d_dt_expanded = Tex(r"I(t) = \frac{d}{dt}\left(Q_0 - Q_0 e^{-\frac{t}{\tau}}\right)", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        d_dt_expanded.fix_in_frame()
        d_dt_expanded[1].set_color(RED_A)
        d_dt_expanded[3].set_color(RED_A)
        # d_dt_expanded[3:5].set_color(vibrant_red)  # Q_0 (first)
        # d_dt_expanded[7:9].set_color(vibrant_red)  # Q_0 (second)
        # d_dt_expanded[12].set_color(PURPLE_A)  # t
        d_dt_expanded.move_to(d_dt_q0.get_center())
        self.play(ReplacementTransform(d_dt_q0, d_dt_expanded), run_time=1.0)  # ⏱️ t = 0:38.50
        self.wait(5.5)  # ⏱️ t = 0:39.50
        
        # Transform to Q_0 (-1/τ) e^-t/τ (as per storyboard)
        q0_coeff = Tex(r"I(t) = Q_0 \left(-\frac{1}{\tau}\right) e^{-\frac{t}{\tau}}", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q0_coeff.fix_in_frame()
        q0_coeff[1].set_color(RED_A)
        q0_coeff[3].set_color(RED_A)
        # q0_coeff[0:2].set_color(vibrant_red)  # Q_0
        # q0_coeff[7].set_color(PURPLE_A)  # t
        q0_coeff.move_to(d_dt_expanded.get_center())
        self.play(ReplacementTransform(d_dt_expanded, q0_coeff), run_time=1.0)  # ⏱️ t = 0:45.00
        self.wait(1)  # ⏱️ t = 0:46.00
        
        # Transform to \frac{CV_0}{RC} e^-t/RC (since Q_0 = CV_0 and τ = RC)
        cv0_over_rc = Tex(r"I(t) = \frac{C V_0}{RC} e^{-\frac{t}{RC}}", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        cv0_over_rc.fix_in_frame()
        cv0_over_rc[1].set_color(RED_A)
        cv0_over_rc[3].set_color(RED_A)
        # cv0_over_rc[1].set_color(BLUE_B)  # C
        # cv0_over_rc[2:4].set_color(TEAL)  # V_0
        # cv0_over_rc[5].set_color(PURPLE)  # R
        # cv0_over_rc[6].set_color(BLUE_B)  # C
        # cv0_over_rc[10].set_color(PURPLE_A)  # t
        # cv0_over_rc[12].set_color(PURPLE)  # R
        # cv0_over_rc[13].set_color(BLUE_B)  # C
        cv0_over_rc.move_to(q0_coeff.get_center())
        self.play(ReplacementTransform(q0_coeff, cv0_over_rc), run_time=1.0)  # ⏱️ t = 0:47.00
        self.wait(3)  # ⏱️ t = 0:48.00
        
        # Transform to I(t) = V_0/R e^-t/RC (since CV_0/RC = V_0/R)
        i_v0_over_r = Tex(r"I(t) = \frac{V_0}{R} e^{-\frac{t}{RC}}", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        i_v0_over_r.fix_in_frame()
        i_v0_over_r[1].set_color(RED_A)
        i_v0_over_r[3].set_color(RED_A)
        # i_v0_over_r[0:2].set_color(RED_A)  # I(t)
        # i_v0_over_r[2].set_color(PURPLE_A)  # t
        # i_v0_over_r[4:6].set_color(TEAL)  # V_0
        # i_v0_over_r[7].set_color(PURPLE)  # R
        # i_v0_over_r[11].set_color(PURPLE_A)  # t
        # i_v0_over_r[13].set_color(PURPLE)  # R
        # i_v0_over_r[14].set_color(BLUE_B)  # C
        i_v0_over_r.move_to(cv0_over_rc.get_center())
        self.play(ReplacementTransform(cv0_over_rc, i_v0_over_r), run_time=1.0)  # ⏱️ t = 0:51.00
        self.wait(6)  # ⏱️ t = 0:52.00
        
        # FlashAround V_0/R
        v0_over_r = i_v0_over_r[4:8]  # Approximate location of V_0/R
        self.play(FlashAround(i_v0_over_r[5:9], color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 0:58.00
        self.wait(0.5)  # ⏱️ t = 0:59.00
        
        # Write below the equation: Initial current I_0 = V_0/R
        i0_equals = Tex(r"I_0 = \frac{V_0}{R}", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        i0_equals.fix_in_frame()
        # i0_equals[0:2].set_color(RED_A)  # I_0
        # i0_equals[4:6].set_color(TEAL)  # V_0
        # i0_equals[7].set_color(PURPLE)  # R
        i0_equals.next_to(i_v0_over_r, DOWN, buff=0.4)
        self.play(FadeInByLetter(i0_equals), run_time=1.0)  # ⏱️ t = 0:59.50
        self.wait(2.5)  # ⏱️ t = 1:00.50
        
        # Transform the above equation to I(t) = I_0 e^-t/RC
        i_equals_i0 = Tex(r"I(t) = I_0 e^{-\frac{t}{RC}}", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        i_equals_i0.fix_in_frame()
        i_equals_i0[1].set_color(RED_A)
        i_equals_i0[3].set_color(RED_A)
        # i_equals_i0[0:2].set_color(RED_A)  # I(t)
        # i_equals_i0[2].set_color(PURPLE_A)  # t
        # i_equals_i0[4:6].set_color(RED_A)  # I_0
        # i_equals_i0[9].set_color(PURPLE_A)  # t
        # i_equals_i0[11].set_color(PURPLE)  # R
        # i_equals_i0[12].set_color(BLUE_B)  # C
        i_equals_i0.move_to(i_v0_over_r.get_center())
        self.play(ReplacementTransform(i_v0_over_r, i_equals_i0), run_time=1.0)  # ⏱️ t = 1:03.00
        # self.wait(1.0)
        self.play(FadeOutByLetter(i0_equals))  # ⏱️ t = 1:04.00
        
        # Shift the equation up to lie just above the graph
        self.play(
            i_equals_i0.animate.move_to(diff_eq_22.get_center()),
            run_time=1
        )  # ⏱️ t = 1:05.00
        # self.wait(0.5)
        
        # Animate on the curve of I(t)
        def it_function(t):
            i0_value = 3.0  # I_0 = V_0/τ, using same scale
            return i0_value * np.exp(-t / rc_value)
        
        it_graph = qt_axes.get_graph(
            it_function,
            x_range=[0, 5],
            color=RED_A,
            stroke_width=3
        )
        it_graph.fix_in_frame()
        
        # I_0 label and dashed line (horizontal line from y-axis to end of curve)
        i0_value = 3.0  # I_0 = V_0/τ, using same scale
        max_i_point = qt_axes.coords_to_point(5.0, i0_value)
        y_axis_start_i0 = qt_axes.coords_to_point(0, i0_value)
        i0_dashed_line = DashedLine(
            start=y_axis_start_i0,
            end=max_i_point,
            stroke_color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        i0_dashed_line.fix_in_frame()
        i0_graph_label = Tex("I_0", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        i0_graph_label.fix_in_frame()
        i0_graph_label.next_to(i0_dashed_line, LEFT, buff=0.2)
        
        self.play(
            DrawBorderThenFill(it_graph),
            DrawBorderThenFill(i0_dashed_line),
            FadeInByLetter(i0_graph_label),
            run_time=1.0
        )  # ⏱️ t = 1:06.00
        self.wait(0.5)  # ⏱️ t = 1:07.00
        
        # Fade back in the glowdot at t=0 on the I(t) curve (after curve is generated)
        origin_point = qt_axes.coords_to_point(0, it_function(0))
        qt_glowdot.move_to(origin_point)
        self.play(FadeIn(qt_glowdot), run_time=0.5)  # ⏱️ t = 1:07.50
        self.wait(0.5)  # ⏱️ t = 1:08.00
        
        # Show the charging process: glowdot moves along curve while circuit changes color
        def exponential_charge(t: float) -> float:
            k = 2.0
            return 1 - np.exp(-k * t)
        
        def update_charging_with_current(mob, alpha: float):
            exp_alpha = exponential_charge(alpha)
            
            # Update glowdot position along I(t) curve
            max_t = 5.0
            current_t = max_t * alpha
            current_i = it_function(current_t)
            current_point = qt_axes.coords_to_point(current_t, current_i)
            qt_glowdot.move_to(current_point)
            
            # Update circuit colors
            for wire in upper_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            for wire in lower_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
            
            cap_line_top_left.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            # cap_line_top_right.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            cap_line_bottom_left.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
            # cap_line_bottom_right.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
        
        dummy_charge_current = Dot().set_opacity(0)
        self.add(dummy_charge_current)
        self.play(
            UpdateFromAlphaFunc(dummy_charge_current, update_charging_with_current),
            rate_func=linear,
            run_time=5.0
        )  # ⏱️ t = 1:08.50
        self.remove(dummy_charge_current)
        self.wait(2.5)  # ⏱️ t = 1:13.50
        
        # FlashAround e^-t/RC in the equation
        e_minus_t_rc = i_equals_i0[-6:]  # Approximate location of e^-t/RC
        self.play(FlashAround(e_minus_t_rc, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 1:16.00
        self.wait(9)  # ⏱️ t = 1:17.00
        
        # FlashAround the resistor in the circuit diagram
        self.play(FlashAround(resistor, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 1:26.00
        # self.wait(0.5)
        
        # FlashAround the capacitor symbol in the circuit diagram
        self.play(FlashAround(circuit_capacitor, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 1:27.00
        self.wait(1.0)  # ⏱️ t = 1:28.00
        
        # Animate glowdot moving back up the I(t) curve with circuit colors returning to white
        # Simultaneously fade out I(t) curve, equation, axis label, and I_0 measureline
        def exponential_charge(t: float) -> float:
            k = 2.0
            return 1 - np.exp(-k * t)
        
        def update_discharging_current(mob, alpha: float):
            reverse_alpha = 1.0 - alpha
            
            max_t = 5.0
            current_t = max_t * reverse_alpha
            current_i = it_function(current_t)
            current_point = qt_axes.coords_to_point(current_t, current_i)
            qt_glowdot.move_to(current_point)
            
            exp_alpha = exponential_charge(reverse_alpha)
            for wire in upper_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            for wire in lower_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
            
            cap_line_top_left.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            cap_line_bottom_left.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
        
        dummy_discharge_current = Dot().set_opacity(0)
        self.add(dummy_discharge_current)
        self.play(UpdateFromAlphaFunc(dummy_discharge_current, update_discharging_current))  # ⏱️ t = 1:29.00
        self.remove(dummy_discharge_current)
        self.play(
            FadeOut(it_graph),
            FadeOut(i_equals_i0),
            FadeOut(i_axis_label),
            FadeOut(i0_dashed_line),
            FadeOut(i0_graph_label),
            FadeOut(qt_glowdot),
            run_time=1.0
        )  # ⏱️ t = 1:30.00
        self.wait(1.5)  # ⏱️ t = 1:31.00
        
        # Energy U section
        # Write "Energy U" heading below the graph
        energy_heading = TexText(r"Energy $U$", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            }).set_color(YELLOW)
        energy_heading.fix_in_frame()
        # energy_heading.set_color(YELLOW)
        energy_heading.next_to(qt_axes, DOWN, buff=0.4)
        self.play(ReplacementTransform(current_heading,energy_heading), run_time=1.0)  # ⏱️ t = 1:32.50
        self.wait(2.5)  # ⏱️ t = 1:33.50
        
        # Write below this: U(t) = \frac{1}{2} Q(t) V(t)
        u_equals_half_qv = Tex(r"U(t) = \frac{1}{2} Q(t) V(t)", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        u_equals_half_qv.fix_in_frame()
        u_equals_half_qv[1].set_color(YELLOW)
        u_equals_half_qv[3].set_color(YELLOW)
        u_equals_half_qv[9].set_color(vibrant_red)
        u_equals_half_qv[11].set_color(vibrant_red)
        u_equals_half_qv[13].set_color(TEAL)
        u_equals_half_qv[15].set_color(TEAL)
        # u_equals_half_qv[0:2].set_color(YELLOW)  # U(t)
        # u_equals_half_qv[2].set_color(PURPLE_A)  # t
        # u_equals_half_qv[5:7].set_color(vibrant_red)  # Q(t)
        # u_equals_half_qv[8].set_color(PURPLE_A)  # t
        # u_equals_half_qv[10:12].set_color(TEAL)  # V(t)
        # u_equals_half_qv[13].set_color(PURPLE_A)  # t
        u_equals_half_qv.next_to(energy_heading, DOWN, buff=0.4)
        self.play(FadeInByLetter(u_equals_half_qv), run_time=1.0)  # ⏱️ t = 1:36.00
        self.wait(2)  # ⏱️ t = 1:37.00
        
        # Transform this equation to: ½ Q_0 (1-e^-t/RC) V_0 (1-e^-t/RC)
        u_q0_v0_expanded = Tex(r"U(t) = \frac{1}{2} Q_0 \left(1 - e^{-\frac{t}{RC}}\right) V_0 \left(1 - e^{-\frac{t}{RC}}\right)", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        u_q0_v0_expanded.fix_in_frame()
        u_q0_v0_expanded[1].set_color(YELLOW)
        u_q0_v0_expanded[3].set_color(YELLOW)
        # u_q0_v0_expanded[0:2].set_color(YELLOW)  # U(t)
        # u_q0_v0_expanded[2].set_color(PURPLE_A)  # t
        # u_q0_v0_expanded[5:7].set_color(vibrant_red)  # Q_0
        # u_q0_v0_expanded[12].set_color(PURPLE_A)  # t
        # u_q0_v0_expanded[14].set_color(PURPLE)  # R
        # u_q0_v0_expanded[15].set_color(BLUE_B)  # C
        # u_q0_v0_expanded[17:19].set_color(TEAL)  # V_0
        # u_q0_v0_expanded[24].set_color(PURPLE_A)  # t
        # u_q0_v0_expanded[26].set_color(PURPLE)  # R
        # u_q0_v0_expanded[27].set_color(BLUE_B)  # C
        u_q0_v0_expanded.move_to(u_equals_half_qv.get_center())
        self.play(ReplacementTransform(u_equals_half_qv, u_q0_v0_expanded), run_time=1.5)  # ⏱️ t = 1:39.00
        self.wait(0.5)  # ⏱️ t = 1:40.50
        
        # Transform this to: ½ Q_0 V_0 (1-e^-t/RC)^2
        u_q0_v0_squared = Tex(r"U(t) = \frac{1}{2} Q_0 V_0 \left(1 - e^{-\frac{t}{RC}}\right)^2", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        u_q0_v0_squared.fix_in_frame()
        u_q0_v0_squared[1].set_color(YELLOW)
        u_q0_v0_squared[3].set_color(YELLOW)
        # u_q0_v0_squared[0:2].set_color(YELLOW)  # U(t)
        # u_q0_v0_squared[2].set_color(PURPLE_A)  # t
        # u_q0_v0_squared[5:7].set_color(vibrant_red)  # Q_0
        # u_q0_v0_squared[8:10].set_color(TEAL)  # V_0
        # u_q0_v0_squared[15].set_color(PURPLE_A)  # t
        # u_q0_v0_squared[17].set_color(PURPLE)  # R
        # u_q0_v0_squared[18].set_color(BLUE_B)  # C
        u_q0_v0_squared.move_to(u_q0_v0_expanded.get_center())
        self.play(ReplacementTransform(u_q0_v0_expanded, u_q0_v0_squared), run_time=1.5)  # ⏱️ t = 1:41.00
        self.wait(5)  # ⏱️ t = 1:42.50
        
        # FlashAround ½ Q_0 V_0 and write below: Max energy U_0 = ½ Q_0 V_0
        half_q0_v0_part = VGroup(u_q0_v0_squared[3:10])  # \frac{1}{2} Q_0 V_0
        self.play(FlashAround(u_q0_v0_squared[5:12], color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 1:47.50
        # self.wait(0.3)
        
        max_energy_u0 = Tex(r"U_0 = \frac{1}{2} Q_0 V_0", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        max_energy_u0.fix_in_frame()
        max_energy_u0.next_to(u_q0_v0_squared, DOWN, buff=0.4)
        # max_energy_u0[0:2].set_color(YELLOW)  # U_0
        # max_energy_u0[5:7].set_color(vibrant_red)  # Q_0
        # max_energy_u0[8:10].set_color(TEAL)  # V_0
        max_energy_label = TexText("Max energy:", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        max_energy_label.fix_in_frame()
        max_energy_label.next_to(max_energy_u0, LEFT, buff=0.3)
        self.play(
            FadeInByLetter(max_energy_label),
            FadeInByLetter(max_energy_u0),
            run_time=1.0
        )  # ⏱️ t = 1:48.50
        self.wait(1)  # ⏱️ t = 1:49.50
        
        # Transform the above equation to show: U(t) = U_0 (1-e^-t/RC)^2
        u_equals_u0_squared = Tex(r"U(t) = U_0 \left(1 - e^{-\frac{t}{RC}}\right)^2", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        u_equals_u0_squared.fix_in_frame()
        u_equals_u0_squared[1].set_color(YELLOW)
        u_equals_u0_squared[3].set_color(YELLOW)
        # u_equals_u0_squared[0:2].set_color(YELLOW)  # U(t)
        # u_equals_u0_squared[2].set_color(PURPLE_A)  # t
        # u_equals_u0_squared[4:6].set_color(YELLOW)  # U_0
        # u_equals_u0_squared[11].set_color(PURPLE_A)  # t
        # u_equals_u0_squared[13].set_color(PURPLE)  # R
        # u_equals_u0_squared[14].set_color(BLUE_B)  # C
        u_equals_u0_squared.move_to(u_q0_v0_squared.get_center())
        self.play(ReplacementTransform(u_q0_v0_squared, u_equals_u0_squared), run_time=1.5)  # ⏱️ t = 1:50.50
        self.wait(3.0)  # ⏱️ t = 1:52.00
        
        # Transform the y label from I(t) to U(t)
        u_axis_label = Tex("U(t)", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        u_axis_label.fix_in_frame()
        u_axis_label[1].set_color(YELLOW)
        u_axis_label[3].set_color(YELLOW)
        # u_axis_label.set_color(YELLOW)
        # u_axis_label[1].set_color(PURPLE_A)
        u_axis_label.next_to(qt_axes.get_y_axis().get_end(), LEFT, buff=0.2)
        self.play(FadeIn(u_axis_label), run_time=1.0)  # ⏱️ t = 1:55.00
        # self.wait(0.5)
        
        # Move the U(t) = … equation to lie above the graph
        self.play(
            u_equals_u0_squared.animate.move_to(diff_eq_22.get_center()),
            run_time=0.8
        )  # ⏱️ t = 1:56.00
        # self.wait(0.5)
        
        # FadeOutByLetter all the textext below the graph simultaneously
        text_below_graph = VGroup(
            current_heading,
            energy_heading,
            max_energy_label,
            max_energy_u0
        )
        self.play(FadeOutByLetter(text_below_graph), run_time=1)  # ⏱️ t = 1:56.80
        self.wait(1.2)  # ⏱️ t = 1:57.80
        
        # Draw in the curve for the function U(t)
        def ut_function(t):
            u0_value = 3  # U_0 = ½ Q_0 V_0, using same scale (½ * 3.0 * 3.0 = 4.5)
            return u0_value * (1 - np.exp(-t / rc_value))**2
        
        ut_graph = qt_axes.get_graph(
            ut_function,
            x_range=[0, 5],
            color=YELLOW,
            stroke_width=3
        )
        ut_graph.fix_in_frame()
        
        # U_0 label and dashed line (horizontal line from y-axis to end of curve)
        u0_value = 3  # U_0 = ½ Q_0 V_0, using same scale
        max_u_point = qt_axes.coords_to_point(5.0, u0_value)
        y_axis_start_u0 = qt_axes.coords_to_point(0, u0_value)
        u0_dashed_line = DashedLine(
            start=y_axis_start_u0,
            end=max_u_point,
            stroke_color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        u0_dashed_line.fix_in_frame()
        u0_graph_label = Tex("U_0", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        u0_graph_label.fix_in_frame()
        u0_graph_label.next_to(u0_dashed_line, LEFT, buff=0.2)
        
        self.play(
            DrawBorderThenFill(ut_graph),
            DrawBorderThenFill(u0_dashed_line),
            FadeInByLetter(u0_graph_label),
            run_time=1.0
        )  # ⏱️ t = 1:59.00
        # self.wait(0.5)
        
        # Add the glowdot at t=0 on the curve
        origin_point_u = qt_axes.coords_to_point(0, ut_function(0))
        qt_glowdot.move_to(origin_point_u)
        self.play(FadeIn(qt_glowdot), run_time=0.5)  # ⏱️ t = 2:00.00
        self.wait(0.5)  # ⏱️ t = 2:00.50
        
        # Show the charging process again, showing the glowdot move along the curve and show the circuit becoming colored
        def update_charging_with_energy(mob, alpha: float):
            exp_alpha = exponential_charge(alpha)
            
            # Update glowdot position along U(t) curve
            max_t = 5.0
            current_t = max_t * alpha
            current_u = ut_function(current_t)
            current_point = qt_axes.coords_to_point(current_t, current_u)
            qt_glowdot.move_to(current_point)
            
            # Update circuit colors
            for wire in upper_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            for wire in lower_wires:
                wire.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
            
            cap_line_top_left.set_color(interpolate_color(WHITE, vibrant_red, exp_alpha))
            cap_line_bottom_left.set_color(interpolate_color(WHITE, vibrant_blue, exp_alpha))
        
        dummy_charge_energy = Dot().set_opacity(0)
        self.add(dummy_charge_energy)
        self.play(
            UpdateFromAlphaFunc(dummy_charge_energy, update_charging_with_energy),
            rate_func=linear,
            run_time=3.0
        )  # ⏱️ t = 2:01.00
        self.remove(dummy_charge_energy)
        # self.wait(1.0)
        
        # ========== FINAL FADEOUT ==========
        # Animate out everything remaining onscreen
        all_mobjects = Group(
            battery, resistor, circuit_capacitor, circuit_wires,
            plus_label, minus_label, v0_label, r_label, c_label,
            qt_axes, t_axis_label, u_axis_label,
            ut_graph, u0_dashed_line, u0_graph_label, qt_glowdot,
            u_equals_u0_squared
        )
        self.play(FadeOut(all_mobjects), run_time=1.0)  # ⏱️ t = 2:04.00
        # self.wait(0.5)


class RC4(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        self.camera.frame.set_focal_distance(100)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_11_RC/audio/Lecture_11_RC_4.mp3')

        # Color definitions
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        metallic_silver = "#808080"
        
        # Initial values
        v0_value = 3.0  # Battery voltage
        initial_r = 1.0  # Resistance in Ohms
        initial_c = 1.0  # Capacitance in Farads
        rc_value = initial_r * initial_c  # τ = RC
        
        # Create ValueTrackers for R and C
        r_tracker = ValueTracker(initial_r)
        c_tracker = ValueTracker(initial_c)
        t_tracker = ValueTracker(0.0)
        
        # Fade in "Charging" title at the top
        charging_title = TexText("Charging", font_size=48, color=WHITE)
        charging_title.fix_in_frame()
        charging_title.move_to(np.array([0, 3.5, 0]))
        self.play(FadeInByLetter(charging_title), run_time=1.5)  # ⏱️ t = 0:00.00
        # self.wait(0.5)
        
        # Create four graphs in a 2x2 grid
        graph_width = 2.5 * 1.5  # 75% larger: 4.375
        graph_height = 1.8 * 1.5  # 75% larger: 3.15
        
        # Graph positions (2x2 grid) - spaced out more to corners
        graph_spacing_x = 7  # Increased spacing
        graph_spacing_y = 3.5  # Increased spacing
        graph_origins = [
            np.array([-graph_spacing_x/2, graph_spacing_y/2 -0.5, 0]),  # Q(t) upper left
            np.array([graph_spacing_x/2, graph_spacing_y/2 -0.5, 0]),   # V(t) upper right
            np.array([-graph_spacing_x/2, -graph_spacing_y/2 -0.5, 0]), # I(t) lower left
            np.array([graph_spacing_x/2, -graph_spacing_y/2 -0.5, 0])   # U(t) lower right
        ]
        
        # Create axes for each graph
        axes_list = []
        for i, origin in enumerate(graph_origins):
            axes = Axes(
                x_range=[0, 5, 5],
                y_range=[0, 3.5, 3.5],
                width=graph_width,
                height=graph_height,
                x_axis_config={"include_tip": True, "include_numbers": False},
                y_axis_config={"include_tip": True, "include_numbers": False},
            )
            axes.fix_in_frame()
            axes.move_to(origin)
            axes_list.append(axes)
        
        qt_axes, vt_axes, it_axes, ut_axes = axes_list
        
        # Functions for each graph (will be updated with R and C)
        def qt_function(t, r_val, c_val):
            q0 = c_val * v0_value
            rc = r_val * c_val
            return q0 * (1 - np.exp(-t / rc))
        
        def vt_function(t, r_val, c_val):
            rc = r_val * c_val
            return v0_value * (1 - np.exp(-t / rc))
        
        def it_function(t, r_val, c_val):
            rc = r_val * c_val
            i0 = v0_value / r_val
            return i0 * np.exp(-t / rc)
        
        def ut_function(t, r_val, c_val):
            q0 = c_val * v0_value
            u0 = 0.5 * q0 * v0_value
            rc = r_val * c_val
            # Scale down to match RC3 (multiply by 2/3)
            return (u0 * (1 - np.exp(-t / rc))**2) * (2/3)
        
        # Create initial graphs
        qt_graph_initial = qt_axes.get_graph(
            lambda t: qt_function(t, initial_r, initial_c),
            x_range=[0, 5],
            color=vibrant_red,
            stroke_width=3
        )
        qt_graph_initial.fix_in_frame()
        
        vt_graph_initial = vt_axes.get_graph(
            lambda t: vt_function(t, initial_r, initial_c),
            x_range=[0, 5],
            color=TEAL,
            stroke_width=3
        )
        vt_graph_initial.fix_in_frame()
        
        it_graph_initial = it_axes.get_graph(
            lambda t: it_function(t, initial_r, initial_c),
            x_range=[0, 5],
            color=RED_A,
            stroke_width=3
        )
        it_graph_initial.fix_in_frame()
        
        ut_graph_initial = ut_axes.get_graph(
            lambda t: ut_function(t, initial_r, initial_c),
            x_range=[0, 5],
            color=YELLOW,
            stroke_width=3
        )
        ut_graph_initial.fix_in_frame()
        
        # Equations above each graph
        q_eq = Tex(r"Q(t) = Q_0 \left(1 - e^{-\frac{t}{\tau}}\right)", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q_eq.fix_in_frame()
        q_eq[1].set_color(vibrant_red)
        q_eq[3].set_color(vibrant_red)
        # q_eq[0:2].set_color(vibrant_red)  # Q(t)
        # q_eq[2].set_color(PURPLE_A)  # t
        # q_eq[5:7].set_color(vibrant_red)  # Q_0
        # q_eq[12].set_color(PURPLE_A)  # t
        q_eq.next_to(qt_axes, UP, buff=0.1).shift(0.5*DOWN)
        
        v_eq = Tex(r"V(t) = V_0 \left(1 - e^{-\frac{t}{\tau}}\right)", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v_eq.fix_in_frame()
        v_eq[1].set_color(TEAL)
        v_eq[3].set_color(TEAL)
        # v_eq[0:2].set_color(TEAL)  # V(t)
        # v_eq[2].set_color(PURPLE_A)  # t
        # v_eq[5:7].set_color(TEAL)  # V_0
        # v_eq[12].set_color(PURPLE_A)  # t
        v_eq.next_to(vt_axes, UP, buff=0.1).shift(0.5*DOWN)
        
        i_eq = Tex(r"I(t) = I_0 e^{-\frac{t}{\tau}}", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        i_eq.fix_in_frame()
        i_eq[1].set_color(RED_A)
        i_eq[3].set_color(RED_A)
        # i_eq[0:2].set_color(RED_A)  # I(t)
        # i_eq[2].set_color(PURPLE_A)  # t
        # i_eq[4:6].set_color(RED_A)  # I_0
        # i_eq[9].set_color(PURPLE_A)  # t
        i_eq.next_to(it_axes, UP, buff=0.1).shift(0.5*DOWN)
        
        u_eq = Tex(r"U(t) = U_0 \left(1 - e^{-\frac{t}{\tau}}\right)^2", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        u_eq.fix_in_frame()
        u_eq[1].set_color(YELLOW)
        u_eq[3].set_color(YELLOW)
        # u_eq[0:2].set_color(YELLOW)  # U(t)
        # u_eq[2].set_color(PURPLE_A)  # t
        # u_eq[4:6].set_color(YELLOW)  # U_0
        # u_eq[11].set_color(PURPLE_A)  # t
        u_eq.next_to(ut_axes, UP, buff=0.1).shift(0.5*DOWN)
        
        # Animate in graphs and equations
        self.play(
            DrawBorderThenFill(qt_axes),
            DrawBorderThenFill(vt_axes),
            DrawBorderThenFill(it_axes),
            DrawBorderThenFill(ut_axes),
            DrawBorderThenFill(qt_graph_initial),
            DrawBorderThenFill(vt_graph_initial),
            DrawBorderThenFill(it_graph_initial),
            DrawBorderThenFill(ut_graph_initial),
            FadeInByLetter(q_eq),
            FadeInByLetter(v_eq),
            FadeInByLetter(i_eq),
            FadeInByLetter(u_eq),
            run_time=2.0
        )  # ⏱️ t = 0:01.50
        # self.wait(0.5)
        
        # Create maximum value measurelines and labels for each graph
        # These will be updated with R and C
        def create_q0_measureline(r_val, c_val):
            q0 = c_val * v0_value
            max_q_point = qt_axes.coords_to_point(5.0, q0)
            y_axis_start = qt_axes.coords_to_point(0, q0)
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_q_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("Q_0", font_size=24, color=WHITE,
                t2c ={
                "V": TEAL,
                "V_0": TEAL,
                "R": PURPLE,
                "C": BLUE_B,
                "t": PURPLE_A,
                "s": PURPLE_A,
                "Q": vibrant_red,
                "Q_0": vibrant_red,
                r"\tau": GREEN,
                "I": RED_A,
                "I_0": RED_A,
                "U": YELLOW,
                "U_0": YELLOW,
                })
            label.fix_in_frame()
            # label[0:2].set_color(vibrant_red)
            label.next_to(dashed_line, LEFT, buff=0.15)
            return dashed_line, label, q0
        
        def create_v0_measureline(r_val, c_val):
            max_v_point = vt_axes.coords_to_point(5.0, v0_value)
            y_axis_start = vt_axes.coords_to_point(0, v0_value)
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_v_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("V_0", font_size=24, color=WHITE,
                t2c ={
                "V": TEAL,
                "V_0": TEAL,
                "R": PURPLE,
                "C": BLUE_B,
                "t": PURPLE_A,
                "s": PURPLE_A,
                "Q": vibrant_red,
                "Q_0": vibrant_red,
                r"\tau": GREEN,
                "I": RED_A,
                "I_0": RED_A,
                "U": YELLOW,
                "U_0": YELLOW,
                })
            label.fix_in_frame()
            # label[0:2].set_color(TEAL)
            label.next_to(dashed_line, LEFT, buff=0.15)
            return dashed_line, label
        
        def create_i0_measureline(r_val, c_val):
            i0 = v0_value / r_val
            max_i_point = it_axes.coords_to_point(5.0, i0)  # Right edge at I_0 level
            y_axis_start = it_axes.coords_to_point(0, i0)  # Y-axis at I_0 level
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_i_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("I_0", font_size=24, color=WHITE,
                t2c ={
                "V": TEAL,
                "V_0": TEAL,
                "R": PURPLE,
                "C": BLUE_B,
                "t": PURPLE_A,
                "s": PURPLE_A,
                "Q": vibrant_red,
                "Q_0": vibrant_red,
                r"\tau": GREEN,
                "I": RED_A,
                "I_0": RED_A,
                "U": YELLOW,
                "U_0": YELLOW,
                })
            label.fix_in_frame()
            # label[0:2].set_color(RED_A)
            label.next_to(dashed_line, LEFT, buff=0.15)
            return dashed_line, label, i0
        
        def create_u0_measureline(r_val, c_val):
            q0 = c_val * v0_value
            u0 = 0.5 * q0 * v0_value
            # Scale down to match RC3 (multiply by 2/3)
            u0_scaled = u0 * (2/3)
            max_u_point = ut_axes.coords_to_point(5.0, u0_scaled)
            y_axis_start = ut_axes.coords_to_point(0, u0_scaled)
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_u_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("U_0", font_size=24, color=WHITE,
                t2c ={
                "V": TEAL,
                "V_0": TEAL,
                "R": PURPLE,
                "C": BLUE_B,
                "t": PURPLE_A,
                "s": PURPLE_A,
                "Q": vibrant_red,
                "Q_0": vibrant_red,
                r"\tau": GREEN,
                "I": RED_A,
                "I_0": RED_A,
                "U": YELLOW,
                "U_0": YELLOW,
                })
            label.fix_in_frame()
            # label[0:2].set_color(YELLOW)
            label.next_to(dashed_line, LEFT, buff=0.15)
            return dashed_line, label, u0_scaled
        
        # Create initial measurelines
        q0_dashed, q0_label, q0_val = create_q0_measureline(initial_r, initial_c)
        v0_dashed, v0_label = create_v0_measureline(initial_r, initial_c)
        i0_dashed, i0_label, i0_val = create_i0_measureline(initial_r, initial_c)
        u0_dashed, u0_label, u0_val = create_u0_measureline(initial_r, initial_c)
        
        self.play(
            DrawBorderThenFill(q0_dashed),
            FadeInByLetter(q0_label),
            DrawBorderThenFill(v0_dashed),
            FadeInByLetter(v0_label),
            DrawBorderThenFill(i0_dashed),
            FadeInByLetter(i0_label),
            DrawBorderThenFill(u0_dashed),
            FadeInByLetter(u0_label),
            run_time=1
        )  # ⏱️ t = 0:03.50
        self.wait(0.5)  # ⏱️ t = 0:04.50
        
        # Write t = ... (updater) below "Charging" title
        t_label_pos = charging_title.get_center() + np.array([0, -0.6, 0])
        t_updater = always_redraw(lambda: Tex(
            f"t = {t_tracker.get_value():.2f}",
            font_size=32,
            color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            }
        ).move_to(t_label_pos))
        t_updater.fix_in_frame()
        # t_updater[0].set_color(PURPLE_A)  # t
        
        t_updater_initial = t_updater.copy()
        # self.play(, run_time=1.0)
        # self.wait(0.5)
        
        # Write τ = RC below t
        tau_equals_rc = Tex(r"\tau = RC", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        tau_equals_rc.fix_in_frame()
        # tau_equals_rc[0].set_color(GREEN)  # τ
        # tau_equals_rc[2].set_color(PURPLE)  # R
        # tau_equals_rc[3].set_color(BLUE_B)  # C
        tau_equals_rc.next_to(t_updater_initial, DOWN, buff=0.3)
        self.play(FadeInByLetter(t_updater_initial),FadeInByLetter(tau_equals_rc), run_time=1.0)  # ⏱️ t = 0:05.00
        # self.wait(1.0)
        
        # Replace t_updater with live version
        self.add(t_updater)
        self.remove(t_updater_initial)
        # self.wait(0.5)
        
        # Fade in glowdots at t=0 on each graph
        qt_glowdot = GlowDot(
            center=qt_axes.coords_to_point(0, 0),
            radius=0.1,
            color=WHITE,
            glow_factor=2.0
        )
        qt_glowdot.fix_in_frame()
        
        vt_glowdot = GlowDot(
            center=vt_axes.coords_to_point(0, 0),
            radius=0.1,
            color=WHITE,
            glow_factor=2.0
        )
        vt_glowdot.fix_in_frame()
        
        it_glowdot = GlowDot(
            center=it_axes.coords_to_point(0, it_function(0, initial_r, initial_c)),
            radius=0.1,
            color=WHITE,
            glow_factor=2.0
        )
        it_glowdot.fix_in_frame()
        
        ut_glowdot = GlowDot(
            center=ut_axes.coords_to_point(0, 0),
            radius=0.1,
            color=WHITE,
            glow_factor=2.0
        )
        ut_glowdot.fix_in_frame()
        
        self.play(
            FadeIn(qt_glowdot),
            FadeIn(vt_glowdot),
            FadeIn(it_glowdot),
            FadeIn(ut_glowdot),
            run_time=0.5
        )  # ⏱️ t = 0:06.00
        # self.wait(0.5)
        
        # Show time iterating and glowdots moving
        max_t = 5.0
        rc = r_tracker.get_value() * c_tracker.get_value()
        tau_value = rc
        
        def update_glowdots_and_time(mob, alpha: float, start_t: float, end_t: float):
            # Interpolate between start_t and end_t
            current_t = start_t + (end_t - start_t) * alpha
            t_tracker.set_value(current_t)
            
            # Update glowdot positions
            qt_glowdot.move_to(qt_axes.coords_to_point(
                current_t, qt_function(current_t, r_tracker.get_value(), c_tracker.get_value())
            ))
            vt_glowdot.move_to(vt_axes.coords_to_point(
                current_t, vt_function(current_t, r_tracker.get_value(), c_tracker.get_value())
            ))
            it_glowdot.move_to(it_axes.coords_to_point(
                current_t, it_function(current_t, r_tracker.get_value(), c_tracker.get_value())
            ))
            ut_glowdot.move_to(ut_axes.coords_to_point(
                current_t, ut_function(current_t, r_tracker.get_value(), c_tracker.get_value())
            ))
        
        # Animate from 0 to τ
        dummy_time = Dot().set_opacity(0)
        self.add(dummy_time)
        self.play(
            UpdateFromAlphaFunc(dummy_time, lambda m, a: update_glowdots_and_time(m, a, 0.0, tau_value)),
            rate_func=linear,
            run_time=1.0
        )  # ⏱️ t = 0:06.50
        self.remove(dummy_time)
        
        # At τ, draw vertical dashed lines, horizontal lines, and labels
        # (tau_value already calculated above)
        
        # Q(t) graph at τ
        q_tau = qt_function(tau_value, r_tracker.get_value(), c_tracker.get_value())
        q_tau_x_point = qt_axes.coords_to_point(tau_value, 0)
        q_tau_curve_point = qt_axes.coords_to_point(tau_value, q_tau)
        q_tau_vertical = DashedLine(
            start=q_tau_x_point,
            end=q_tau_curve_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        q_tau_vertical.fix_in_frame()
        q_tau_y_point = qt_axes.coords_to_point(0, q_tau)
        q_tau_horizontal = DashedLine(
            start=q_tau_curve_point,
            end=q_tau_y_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        q_tau_horizontal.fix_in_frame()
        q_tau_label = Tex(f"{q_tau/q0_val:.2f} Q_0", font_size=18, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q_tau_label.fix_in_frame()
        # q_tau_label[2:4].set_color(vibrant_red)
        q_tau_label.next_to(q_tau_horizontal, LEFT, buff=0.15)
        q_tau_axis_label = Tex(r"\tau", font_size=18, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q_tau_axis_label.fix_in_frame()
        # q_tau_axis_label.set_color(GREEN)
        q_tau_axis_label.next_to(q_tau_x_point, DOWN, buff=0.15)
        
        # V(t) graph at τ
        v_tau = vt_function(tau_value, r_tracker.get_value(), c_tracker.get_value())
        v_tau_x_point = vt_axes.coords_to_point(tau_value, 0)
        v_tau_curve_point = vt_axes.coords_to_point(tau_value, v_tau)
        v_tau_vertical = DashedLine(
            start=v_tau_x_point,
            end=v_tau_curve_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        v_tau_vertical.fix_in_frame()
        v_tau_y_point = vt_axes.coords_to_point(0, v_tau)
        v_tau_horizontal = DashedLine(
            start=v_tau_curve_point,
            end=v_tau_y_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        v_tau_horizontal.fix_in_frame()
        v_tau_label = Tex(f"{v_tau/v0_value:.2f} V_0", font_size=18, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v_tau_label.fix_in_frame()
        # v_tau_label[2:4].set_color(TEAL)
        v_tau_label.next_to(v_tau_horizontal, LEFT, buff=0.15)
        v_tau_axis_label = Tex(r"\tau", font_size=18, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v_tau_axis_label.fix_in_frame()
        # v_tau_axis_label.set_color(GREEN)
        v_tau_axis_label.next_to(v_tau_x_point, DOWN, buff=0.15)
        
        # I(t) graph at τ
        i_tau = it_function(tau_value, r_tracker.get_value(), c_tracker.get_value())
        i_tau_x_point = it_axes.coords_to_point(tau_value, 0)
        i_tau_curve_point = it_axes.coords_to_point(tau_value, i_tau)
        i_tau_vertical = DashedLine(
            start=i_tau_x_point,
            end=i_tau_curve_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        i_tau_vertical.fix_in_frame()
        i_tau_y_point = it_axes.coords_to_point(0, i_tau)
        i_tau_horizontal = DashedLine(
            start=i_tau_curve_point,
            end=i_tau_y_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        i_tau_horizontal.fix_in_frame()
        i_tau_label = Tex(f"{i_tau/i0_val:.2f} I_0", font_size=18, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        i_tau_label.fix_in_frame()
        # i_tau_label[2:4].set_color(RED_A)
        i_tau_label.next_to(i_tau_horizontal, LEFT, buff=0.15)
        i_tau_axis_label = Tex(r"\tau", font_size=18, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        i_tau_axis_label.fix_in_frame()
        # i_tau_axis_label.set_color(GREEN)
        i_tau_axis_label.next_to(i_tau_x_point, DOWN, buff=0.15)
        
        # U(t) graph at τ
        u_tau = ut_function(tau_value, r_tracker.get_value(), c_tracker.get_value())
        u_tau_x_point = ut_axes.coords_to_point(tau_value, 0)
        u_tau_curve_point = ut_axes.coords_to_point(tau_value, u_tau)
        u_tau_vertical = DashedLine(
            start=u_tau_x_point,
            end=u_tau_curve_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        u_tau_vertical.fix_in_frame()
        u_tau_y_point = ut_axes.coords_to_point(0, u_tau)
        u_tau_horizontal = DashedLine(
            start=u_tau_curve_point,
            end=u_tau_y_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        u_tau_horizontal.fix_in_frame()
        u_tau_label = Tex(f"{u_tau/u0_val:.2f} U_0", font_size=18, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        u_tau_label.fix_in_frame()
        # u_tau_label[2:4].set_color(YELLOW)
        u_tau_label.next_to(u_tau_horizontal, LEFT, buff=0.15)
        u_tau_axis_label = Tex(r"\tau", font_size=18, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        u_tau_axis_label.fix_in_frame()
        # u_tau_axis_label.set_color(GREEN)
        u_tau_axis_label.next_to(u_tau_x_point, DOWN, buff=0.15)
        
        self.play(
            DrawBorderThenFill(q_tau_vertical),
            DrawBorderThenFill(q_tau_horizontal),
            FadeInByLetter(q_tau_label),
            FadeInByLetter(q_tau_axis_label),
            DrawBorderThenFill(v_tau_vertical),
            DrawBorderThenFill(v_tau_horizontal),
            FadeInByLetter(v_tau_label),
            FadeInByLetter(v_tau_axis_label),
            DrawBorderThenFill(i_tau_vertical),
            DrawBorderThenFill(i_tau_horizontal),
            FadeInByLetter(i_tau_label),
            FadeInByLetter(i_tau_axis_label),
            DrawBorderThenFill(u_tau_vertical),
            DrawBorderThenFill(u_tau_horizontal),
            FadeInByLetter(u_tau_label),
            FadeInByLetter(u_tau_axis_label),
            run_time=1.0
        )  # ⏱️ t = 0:07.50
        self.wait(0.5)  # ⏱️ t = 0:08.50
        
        # Continue timer from τ to 2τ
        tau2_value = 2 * rc
        dummy_time2 = Dot().set_opacity(0)
        self.add(dummy_time2)
        self.play(
            UpdateFromAlphaFunc(dummy_time2, lambda m, a: update_glowdots_and_time(m, a, tau_value, tau2_value)),
            rate_func=linear,
            run_time=1.0
        )  # ⏱️ t = 0:09.00
        self.remove(dummy_time2)
        
        # At 2τ, draw similar markers
        
        # Q(t) at 2τ
        q_tau2 = qt_function(tau2_value, r_tracker.get_value(), c_tracker.get_value())
        q_tau2_x_point = qt_axes.coords_to_point(tau2_value, 0)
        q_tau2_curve_point = qt_axes.coords_to_point(tau2_value, q_tau2)
        q_tau2_vertical = DashedLine(
            start=q_tau2_x_point,
            end=q_tau2_curve_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        q_tau2_vertical.fix_in_frame()
        q_tau2_y_point = qt_axes.coords_to_point(0, q_tau2)
        q_tau2_horizontal = DashedLine(
            start=q_tau2_curve_point,
            end=q_tau2_y_point,
            color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        q_tau2_horizontal.fix_in_frame()
        q_tau2_label = Tex(f"{q_tau2/q0_val:.2f} Q_0", font_size=18, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q_tau2_label.fix_in_frame()
        # q_tau2_label[2:4].set_color(vibrant_red)
        q_tau2_label.next_to(q_tau2_horizontal, LEFT, buff=0.15)
        q_tau2_axis_label = Tex(r"2\tau", font_size=18, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q_tau2_axis_label.fix_in_frame()
        # q_tau2_axis_label.set_color(GREEN)
        q_tau2_axis_label.next_to(q_tau2_x_point, DOWN, buff=0.15)
        
        # Similar for V, I, U at 2τ (abbreviated for space)
        # V(t) at 2τ
        v_tau2 = vt_function(tau2_value, r_tracker.get_value(), c_tracker.get_value())
        v_tau2_x_point = vt_axes.coords_to_point(tau2_value, 0)
        v_tau2_curve_point = vt_axes.coords_to_point(tau2_value, v_tau2)
        v_tau2_vertical = DashedLine(start=v_tau2_x_point, end=v_tau2_curve_point, color=WHITE, stroke_width=2, dash_length=0.1)
        v_tau2_vertical.fix_in_frame()
        v_tau2_y_point = vt_axes.coords_to_point(0, v_tau2)
        v_tau2_horizontal = DashedLine(start=v_tau2_curve_point, end=v_tau2_y_point, color=WHITE, stroke_width=2, dash_length=0.1)
        v_tau2_horizontal.fix_in_frame()
        v_tau2_label = Tex(f"{v_tau2/v0_value:.2f} V_0", font_size=18, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v_tau2_label.fix_in_frame()
        # v_tau2_label[2:4].set_color(TEAL)
        v_tau2_label.next_to(v_tau2_horizontal, LEFT, buff=0.15)
        v_tau2_axis_label = Tex(r"2\tau", font_size=18, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v_tau2_axis_label.fix_in_frame()
        # v_tau2_axis_label.set_color(GREEN)
        v_tau2_axis_label.next_to(v_tau2_x_point, DOWN, buff=0.15)
        
        # I(t) at 2τ
        i_tau2 = it_function(tau2_value, r_tracker.get_value(), c_tracker.get_value())
        i_tau2_x_point = it_axes.coords_to_point(tau2_value, 0)
        i_tau2_curve_point = it_axes.coords_to_point(tau2_value, i_tau2)
        i_tau2_vertical = DashedLine(start=i_tau2_x_point, end=i_tau2_curve_point, color=WHITE, stroke_width=2, dash_length=0.1)
        i_tau2_vertical.fix_in_frame()
        i_tau2_y_point = it_axes.coords_to_point(0, i_tau2)
        i_tau2_horizontal = DashedLine(start=i_tau2_curve_point, end=i_tau2_y_point, color=WHITE, stroke_width=2, dash_length=0.1)
        i_tau2_horizontal.fix_in_frame()
        i_tau2_label = Tex(f"{i_tau2/i0_val:.2f} I_0", font_size=18, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        i_tau2_label.fix_in_frame()
        # i_tau2_label[2:4].set_color(RED_A)
        i_tau2_label.next_to(i_tau2_horizontal, LEFT, buff=0.15)
        i_tau2_axis_label = Tex(r"2\tau", font_size=18, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        i_tau2_axis_label.fix_in_frame()
        # i_tau2_axis_label.set_color(GREEN)
        i_tau2_axis_label.next_to(i_tau2_x_point, DOWN, buff=0.15)
        
        # U(t) at 2τ
        u_tau2 = ut_function(tau2_value, r_tracker.get_value(), c_tracker.get_value())
        u_tau2_x_point = ut_axes.coords_to_point(tau2_value, 0)
        u_tau2_curve_point = ut_axes.coords_to_point(tau2_value, u_tau2)
        u_tau2_vertical = DashedLine(start=u_tau2_x_point, end=u_tau2_curve_point, color=WHITE, stroke_width=2, dash_length=0.1)
        u_tau2_vertical.fix_in_frame()
        u_tau2_y_point = ut_axes.coords_to_point(0, u_tau2)
        u_tau2_horizontal = DashedLine(start=u_tau2_curve_point, end=u_tau2_y_point, color=WHITE, stroke_width=2, dash_length=0.1)
        u_tau2_horizontal.fix_in_frame()
        u_tau2_label = Tex(f"{u_tau2/u0_val:.2f} U_0", font_size=18, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        u_tau2_label.fix_in_frame()
        # u_tau2_label[2:4].set_color(YELLOW)
        u_tau2_label.next_to(u_tau2_horizontal, LEFT, buff=0.15)
        u_tau2_axis_label = Tex(r"2\tau", font_size=18, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        u_tau2_axis_label.fix_in_frame()
        # u_tau2_axis_label.set_color(GREEN)
        u_tau2_axis_label.next_to(u_tau2_x_point, DOWN, buff=0.15)
        
        self.play(
            DrawBorderThenFill(q_tau2_vertical), DrawBorderThenFill(q_tau2_horizontal),
            FadeInByLetter(q_tau2_label), FadeInByLetter(q_tau2_axis_label),
            DrawBorderThenFill(v_tau2_vertical), DrawBorderThenFill(v_tau2_horizontal),
            FadeInByLetter(v_tau2_label), FadeInByLetter(v_tau2_axis_label),
            DrawBorderThenFill(i_tau2_vertical), DrawBorderThenFill(i_tau2_horizontal),
            FadeInByLetter(i_tau2_label), FadeInByLetter(i_tau2_axis_label),
            DrawBorderThenFill(u_tau2_vertical), DrawBorderThenFill(u_tau2_horizontal),
            FadeInByLetter(u_tau2_label), FadeInByLetter(u_tau2_axis_label),
            run_time=1.0
        )  # ⏱️ t = 0:10.00
        self.wait(0.5)  # ⏱️ t = 0:11.00
        
        # Continue timer from 2τ to max (5.0)
        dummy_time3 = Dot().set_opacity(0)
        self.add(dummy_time3)
        self.play(
            UpdateFromAlphaFunc(dummy_time3, lambda m, a: update_glowdots_and_time(m, a, tau2_value, max_t)),
            rate_func=linear,
            run_time=3.0
        )  # ⏱️ t = 0:11.50
        self.remove(dummy_time3)
        self.wait(0.5)  # ⏱️ t = 0:14.50
        
        # Fade out τ and 2τ markers, measurelines, and y-axis values (but keep Q_0, V_0, I_0, U_0)
        tau_markers = VGroup(
            q_tau_vertical, q_tau_horizontal, q_tau_label, q_tau_axis_label,
            v_tau_vertical, v_tau_horizontal, v_tau_label, v_tau_axis_label,
            i_tau_vertical, i_tau_horizontal, i_tau_label, i_tau_axis_label,
            u_tau_vertical, u_tau_horizontal, u_tau_label, u_tau_axis_label,
            q_tau2_vertical, q_tau2_horizontal, q_tau2_label, q_tau2_axis_label,
            v_tau2_vertical, v_tau2_horizontal, v_tau2_label, v_tau2_axis_label,
            i_tau2_vertical, i_tau2_horizontal, i_tau2_label, i_tau2_axis_label,
            u_tau2_vertical, u_tau2_horizontal, u_tau2_label, u_tau2_axis_label
        )
        self.play(FadeOut(tau_markers),FadeOut(qt_glowdot),
            FadeOut(vt_glowdot),
            FadeOut(it_glowdot),
            FadeOut(ut_glowdot), run_time=1)  # ⏱️ t = 0:15.00
        # self.wait(0.5)
        
        # Fade out glowdots
        # self.play(

        #     run_time=0.5
        # )
        self.wait(0.5)  # ⏱️ t = 0:16.00
        
        # Write R = (value) Ω (updater) below τ=RC
        r_label_pos = tau_equals_rc.get_center() + np.array([0, -0.5, 0])
        r_updater = always_redraw(lambda: TexText(
            f"$R = {r_tracker.get_value():.2f}$ $\Omega$",
            font_size=28,
            color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            }
        ).move_to(r_label_pos))
        r_updater.fix_in_frame()
        # r_updater[0].set_color(PURPLE)  # R
        
        r_updater_initial = r_updater.copy()
        self.play(FadeInByLetter(r_updater_initial), run_time=0.7)  # ⏱️ t = 0:16.50
        # self.wait(0.5)
        
        # Write C = (value) F (updater) below R
        c_label_pos = r_label_pos + np.array([0, -0.4, 0])
        c_updater = always_redraw(lambda: TexText(
            f"$C = {c_tracker.get_value():.2f}$ F",
            font_size=28,
            color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            }
        ).move_to(c_label_pos))
        c_updater.fix_in_frame()
        # c_updater[0].set_color(BLUE_B)  # C
        
        c_updater_initial = c_updater.copy()
        self.play(FadeInByLetter(c_updater_initial), run_time=0.8)  # ⏱️ t = 0:17.20
        unrealistic_text = TexText(r"(These values are \\ unrealistic, but they make \\ the visuals simpler)", font_size=22, color=WHITE).next_to(c_updater,DOWN,buff=0.5)
        # self.wait(0.5)
        self.play(FadeIn(unrealistic_text),run_time=0.5)  # ⏱️ t = 0:18.00
        # Replace with live updaters
        self.add(r_updater, c_updater)
        self.remove(r_updater_initial, c_updater_initial)
        self.wait(0.5)  # ⏱️ t = 0:18.50
        
        # Create updating graphs and measurelines connected to R and C
        # This is complex - graphs need to update when R or C changes
        # We'll use always_redraw for graphs and measurelines
        
        # Store initial graphs to remove later
        graphs_to_remove = [qt_graph_initial, vt_graph_initial, it_graph_initial, ut_graph_initial]
        measurelines_to_remove = [q0_dashed, q0_label, v0_dashed, v0_label, i0_dashed, i0_label, u0_dashed, u0_label]
        
        # Create updating graphs
        qt_graph_updater = always_redraw(lambda: qt_axes.get_graph(
            lambda t: qt_function(t, r_tracker.get_value(), c_tracker.get_value()),
            x_range=[0, 5],
            color=vibrant_red,
            stroke_width=3
        ).fix_in_frame())
        
        vt_graph_updater = always_redraw(lambda: vt_axes.get_graph(
            lambda t: vt_function(t, r_tracker.get_value(), c_tracker.get_value()),
            x_range=[0, 5],
            color=TEAL,
            stroke_width=3
        ).fix_in_frame())
        
        it_graph_updater = always_redraw(lambda: it_axes.get_graph(
            lambda t: it_function(t, r_tracker.get_value(), c_tracker.get_value()),
            x_range=[0, 5],
            color=RED_A,
            stroke_width=3
        ).fix_in_frame())
        
        ut_graph_updater = always_redraw(lambda: ut_axes.get_graph(
            lambda t: ut_function(t, r_tracker.get_value(), c_tracker.get_value()),
            x_range=[0, 5],
            color=YELLOW,
            stroke_width=3
        ).fix_in_frame())
        
        # Create updating measurelines
        def create_updating_q0_measureline():
            r_val = r_tracker.get_value()
            c_val = c_tracker.get_value()
            q0 = c_val * v0_value
            max_q_point = qt_axes.coords_to_point(5.0, q0)
            y_axis_start = qt_axes.coords_to_point(0, q0)
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_q_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("Q_0", font_size=20, color=WHITE,
                t2c ={
                "V": TEAL,
                "V_0": TEAL,
                "R": PURPLE,
                "C": BLUE_B,
                "t": PURPLE_A,
                "s": PURPLE_A,
                "Q": vibrant_red,
                "Q_0": vibrant_red,
                r"\tau": GREEN,
                "I": RED_A,
                "I_0": RED_A,
                "U": YELLOW,
                "U_0": YELLOW,
                })
            label.fix_in_frame()
            # label[0:2].set_color(vibrant_red)
            label.next_to(dashed_line, LEFT, buff=0.15)
            return VGroup(dashed_line, label)
        
        def create_updating_v0_measureline():
            max_v_point = vt_axes.coords_to_point(5.0, v0_value)
            y_axis_start = vt_axes.coords_to_point(0, v0_value)
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_v_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("V_0", font_size=20, color=WHITE,
                t2c ={
                "V": TEAL,
                "V_0": TEAL,
                "R": PURPLE,
                "C": BLUE_B,
                "t": PURPLE_A,
                "s": PURPLE_A,
                "Q": vibrant_red,
                "Q_0": vibrant_red,
                r"\tau": GREEN,
                "I": RED_A,
                "I_0": RED_A,
                "U": YELLOW,
                "U_0": YELLOW,
                })
            label.fix_in_frame()
            # label[0:2].set_color(TEAL)
            label.next_to(dashed_line, LEFT, buff=0.15)
            return VGroup(dashed_line, label)
        
        def create_updating_i0_measureline():
            r_val = r_tracker.get_value()
            i0 = v0_value / r_val
            max_i_point = it_axes.coords_to_point(5.0, i0)  # Right edge at I_0 level
            y_axis_start = it_axes.coords_to_point(0, i0)  # Y-axis at I_0 level
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_i_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("I_0", font_size=20, color=WHITE,
                t2c ={
                "V": TEAL,
                "V_0": TEAL,
                "R": PURPLE,
                "C": BLUE_B,
                "t": PURPLE_A,
                "s": PURPLE_A,
                "Q": vibrant_red,
                "Q_0": vibrant_red,
                r"\tau": GREEN,
                "I": RED_A,
                "I_0": RED_A,
                "U": YELLOW,
                "U_0": YELLOW,
                })
            label.fix_in_frame()
            # label[0:2].set_color(RED_A)
            label.next_to(dashed_line, LEFT, buff=0.15)
            return VGroup(dashed_line, label)
        
        def create_updating_u0_measureline():
            r_val = r_tracker.get_value()
            c_val = c_tracker.get_value()
            q0 = c_val * v0_value
            u0 = 0.5 * q0 * v0_value
            # Scale down to match RC3 (multiply by 2/3)
            u0_scaled = u0 * (2/3)
            max_u_point = ut_axes.coords_to_point(5.0, u0_scaled)
            y_axis_start = ut_axes.coords_to_point(0, u0_scaled)
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_u_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("U_0", font_size=20, color=WHITE,
                t2c ={
                "V": TEAL,
                "V_0": TEAL,
                "R": PURPLE,
                "C": BLUE_B,
                "t": PURPLE_A,
                "s": PURPLE_A,
                "Q": vibrant_red,
                "Q_0": vibrant_red,
                r"\tau": GREEN,
                "I": RED_A,
                "I_0": RED_A,
                "U": YELLOW,
                "U_0": YELLOW,
                })
            label.fix_in_frame()
            # label[0:2].set_color(YELLOW)
            label.next_to(dashed_line, LEFT, buff=0.15)
            return VGroup(dashed_line, label)
        
        q0_measureline_updater = always_redraw(create_updating_q0_measureline)
        v0_measureline_updater = always_redraw(create_updating_v0_measureline)
        i0_measureline_updater = always_redraw(create_updating_i0_measureline)
        u0_measureline_updater = always_redraw(create_updating_u0_measureline)
        
        # Replace static graphs and measurelines with updating versions
        self.remove(*graphs_to_remove, *measurelines_to_remove)
        self.add(
            qt_graph_updater, vt_graph_updater, it_graph_updater, ut_graph_updater,
            q0_measureline_updater, v0_measureline_updater, i0_measureline_updater, u0_measureline_updater
        )
        # self.wait(0.5)
        self.play(FadeOut(unrealistic_text),run_time=0.5)  # ⏱️ t = 0:19.00
        
        # FlashAround R = ... mobject, then iterate it increasing
        self.play(FlashAround(r_updater, color=YELLOW, stroke_width=5, run_time=0.5))  # ⏱️ t = 0:19.50
        # self.wait(0.5)
        
        # Increase R
        self.play(
            r_tracker.animate.set_value(2.0),
            run_time=2
        )  # ⏱️ t = 0:20.00
        # self.wait(0.5)
        
        # Decrease R back
        self.play(
            r_tracker.animate.set_value(initial_r),
            run_time=2
        )  # ⏱️ t = 0:22.00
        # self.wait(1.0)
        
        # FlashAround C = ... mobject, then iterate it increasing
        self.play(FlashAround(c_updater, color=YELLOW, stroke_width=5, run_time=0.5))  # ⏱️ t = 0:24.00
        # self.wait(0.5)
        
        # Increase C
        self.play(
            c_tracker.animate.set_value(2.0),
            run_time=2
        )  # ⏱️ t = 0:24.50
        # self.wait(1.0)
        
        # Decrease C back
        self.play(
            c_tracker.animate.set_value(initial_c),
            run_time=2
        )  # ⏱️ t = 0:26.50
        self.wait(0.5)  # ⏱️ t = 0:28.50
        
        # Transform τ = RC to τ = RC = (calculated value) s (updater)
        tau_calc_pos = tau_equals_rc.get_center()
        tau_calc_updater = always_redraw(lambda: TexText(
            f"$\\tau = RC = {r_tracker.get_value() * c_tracker.get_value():.2f}$ s",
            font_size=32,
            color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            }
        ).move_to(tau_calc_pos))
        tau_calc_updater.fix_in_frame()
        # tau_calc_updater[0].set_color(GREEN)  # τ
        # tau_calc_updater[2].set_color(PURPLE)  # R
        # tau_calc_updater[3].set_color(BLUE_B)  # C
        
        tau_calc_initial = tau_calc_updater.copy()
        self.play(ReplacementTransform(tau_equals_rc, tau_calc_initial), run_time=1.5)  # ⏱️ t = 0:29.00
        # self.wait(0.5)
        
        # Replace with live updater
        self.add(tau_calc_updater)
        self.remove(tau_calc_initial)
        self.wait(2.5)  # ⏱️ t = 0:30.50
        
        # FlashAround R = ... again, then increase it
        self.play(FlashAround(r_updater, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 0:33.00
        # self.wait(0.5)
        self.play(
            r_tracker.animate.set_value(2.0),
            run_time=3.0
        )  # ⏱️ t = 0:34.00
        self.wait(7.5)  # ⏱️ t = 0:37.00
        
        # FlashAround Q_0, V_0, I_0, U_0 in equations and y-axis labels
        # Q_0 in equation
        q0_in_eq = q_eq[5:7]
        self.play(FlashAround(q0_in_eq, color=YELLOW, stroke_width=5, run_time=1.0),FlashAround(q0_measureline_updater))  # ⏱️ t = 0:44.50
        # self.wait(0.3)
        # Q_0 label (need to get it from the updater group)
        # We'll flash around the measureline group
        # self.play(, color=YELLOW, stroke_width=5, run_time=1.0))
        # self.wait(0.3)
        
        # V_0 in equation
        v0_in_eq = v_eq[5:7]
        self.play(FlashAround(v0_in_eq, color=YELLOW, stroke_width=5, run_time=1.0),FlashAround(v0_measureline_updater))  # ⏱️ t = 0:45.50
        # self.wait(0.3)
        # self.play(, color=YELLOW, stroke_width=5, run_time=1.0))
        # self.wait(0.3)
        
        # I_0 in equation
        i0_in_eq = i_eq[5:7]
        self.play(FlashAround(i0_in_eq, color=YELLOW, stroke_width=5, run_time=1.0),FlashAround(i0_measureline_updater))  # ⏱️ t = 0:46.50
        # self.wait(0.3)
        # self.play(, color=YELLOW, stroke_width=5, run_time=1.0))
        # self.wait(0.3)
        
        # U_0 in equation
        u0_in_eq = u_eq[5:7]
        self.play(FlashAround(u0_in_eq, color=YELLOW, stroke_width=5, run_time=1.0),FlashAround(u0_measureline_updater))  # ⏱️ t = 0:47.50
        # self.wait(0.3)
        # self.play(, color=YELLOW, stroke_width=5, run_time=1.0))
        # self.wait(0.5)
        self.wait(0.5)  # ⏱️ t = 0:48.50
        # Decrease R back
        self.play(
            r_tracker.animate.set_value(initial_r),
            run_time=3.0
        )  # ⏱️ t = 0:49.00
        self.wait(3.0)  # ⏱️ t = 0:52.00
        
        # Write vertical = sign below I_0 in I(t) equation, and V_0/R below it
        i0_equals_pos = i_eq.get_center() + np.array([0, -0.3, 0])
        i0_equals_sign = Tex("=", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        i0_equals_sign.fix_in_frame()
        i0_equals_sign.move_to(i0_equals_pos).shift(0.2*RIGHT).rotate(PI/2)
        
        v0_over_r = Tex(r"\frac{V_0}{R}", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v0_over_r.fix_in_frame()
        # v0_over_r[0:2].set_color(TEAL)  # V_0
        # v0_over_r[3].set_color(PURPLE)  # R
        v0_over_r.next_to(i0_equals_sign, DOWN, buff=0.2)
        
        self.play(
            FadeIn(i0_equals_sign),
            FadeInByLetter(v0_over_r),
            run_time=1.0
        )  # ⏱️ t = 0:55.00
        self.wait(1.5)  # ⏱️ t = 0:56.00
        
        # Fade out equals sign and V_0/R
        self.play(
            FadeOut(i0_equals_sign),
            FadeOut(v0_over_r),
            run_time=1.0
        )  # ⏱️ t = 0:57.50
        self.wait(1)  # ⏱️ t = 0:58.50
        
        # FlashAround C = ... text
        self.play(FlashAround(c_updater, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 0:59.50
        # self.wait(0.5)
        
        # Increase C and show graphs update
        self.play(
            c_tracker.animate.set_value(2.0),
            run_time=3.0
        )  # ⏱️ t = 1:00.50
        self.wait(4.5)  # ⏱️ t = 1:03.50
        
        # Write vertical = sign below Q_0 and U_0 in equations
        # Q_0 equals
        q0_equals_pos = q_eq.get_center() + np.array([0, -0.3, 0])
        q0_equals_sign = Tex("=", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q0_equals_sign.fix_in_frame()
        q0_equals_sign.move_to(q0_equals_pos).shift(0.2*LEFT).rotate(PI/2)
        
        cv0 = Tex(r"CV_0", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        cv0.fix_in_frame()
        # cv0[0].set_color(BLUE_B)  # C
        # cv0[1:3].set_color(TEAL)  # V_0
        cv0.next_to(q0_equals_sign, DOWN, buff=0.2)
        
        # U_0 equals
        u0_equals_pos = u_eq.get_center() + np.array([0, -0.3, 0])
        u0_equals_sign = Tex("=", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        u0_equals_sign.fix_in_frame()
        u0_equals_sign.move_to(u0_equals_pos).shift(0.3*LEFT).rotate(PI/2)
        
        half_cv0_squared = Tex(r"\frac{1}{2} CV_0^2", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        half_cv0_squared.fix_in_frame()
        # half_cv0_squared[2].set_color(BLUE_B)  # C
        # half_cv0_squared[3:5].set_color(TEAL)  # V_0
        half_cv0_squared.next_to(u0_equals_sign, DOWN, buff=0.2)
        
        self.play(
            FadeIn(q0_equals_sign),
            FadeInByLetter(cv0),
            FadeIn(u0_equals_sign),
            FadeInByLetter(half_cv0_squared),
            run_time=1.0
        )  # ⏱️ t = 1:08.00
        self.wait(4.5)  # ⏱️ t = 1:09.00
        
        # Fade out equals signs and labels
        self.play(
            FadeOut(q0_equals_sign),
            FadeOut(cv0),
            FadeOut(u0_equals_sign),
            FadeOut(half_cv0_squared),
            run_time=1.0
        )  # ⏱️ t = 1:13.50
        self.wait(5)  # ⏱️ t = 1:14.50
        
        # FlashAround τ = RC = ... label, then decrease C back
        self.play(FlashAround(tau_calc_updater, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 1:19.50
        self.wait(0.5)  # ⏱️ t = 1:20.50
        self.play(
            c_tracker.animate.set_value(initial_c),
            run_time=3.0
        )  # ⏱️ t = 1:21.00
        self.wait(1.0)  # ⏱️ t = 1:24.00
        
        # Animate out everything on screen
        # Create final copies of updating mobjects
        t_updater_final = t_updater.copy()
        r_updater_final = r_updater.copy()
        c_updater_final = c_updater.copy()
        tau_calc_final = tau_calc_updater.copy()
        
        # Remove live updaters and add final copies
        self.remove(t_updater, r_updater, c_updater, tau_calc_updater)
        self.remove(qt_graph_updater, vt_graph_updater, it_graph_updater, ut_graph_updater)
        self.remove(q0_measureline_updater, v0_measureline_updater, i0_measureline_updater, u0_measureline_updater)
        
        # Create final static versions
        final_qt_graph = qt_axes.get_graph(
            lambda t: qt_function(t, r_tracker.get_value(), c_tracker.get_value()),
            x_range=[0, 5],
            color=vibrant_red,
            stroke_width=3
        )
        final_qt_graph.fix_in_frame()
        
        final_vt_graph = vt_axes.get_graph(
            lambda t: vt_function(t, r_tracker.get_value(), c_tracker.get_value()),
            x_range=[0, 5],
            color=TEAL,
            stroke_width=3
        )
        final_vt_graph.fix_in_frame()
        
        final_it_graph = it_axes.get_graph(
            lambda t: it_function(t, r_tracker.get_value(), c_tracker.get_value()),
            x_range=[0, 5],
            color=RED_A,
            stroke_width=3
        )
        final_it_graph.fix_in_frame()
        
        final_ut_graph = ut_axes.get_graph(
            lambda t: ut_function(t, r_tracker.get_value(), c_tracker.get_value()),
            x_range=[0, 5],
            color=YELLOW,
            stroke_width=3
        )
        final_ut_graph.fix_in_frame()
        
        final_q0_ml, final_q0_lbl, _ = create_q0_measureline(r_tracker.get_value(), c_tracker.get_value())
        final_v0_ml, final_v0_lbl = create_v0_measureline(r_tracker.get_value(), c_tracker.get_value())
        final_i0_ml, final_i0_lbl, _ = create_i0_measureline(r_tracker.get_value(), c_tracker.get_value())
        final_u0_ml, final_u0_lbl, _ = create_u0_measureline(r_tracker.get_value(), c_tracker.get_value())
        
        self.add(
            t_updater_final, r_updater_final, c_updater_final, tau_calc_final,
            final_qt_graph, final_vt_graph, final_it_graph, final_ut_graph,
            final_q0_ml, final_q0_lbl, final_v0_ml, final_v0_lbl,
            final_i0_ml, final_i0_lbl, final_u0_ml, final_u0_lbl
        )
        
        # Animate out everything
        all_mobjects = VGroup(
            charging_title,
            qt_axes, vt_axes, it_axes, ut_axes,
            q_eq, v_eq, i_eq, u_eq,
            final_qt_graph, final_vt_graph, final_it_graph, final_ut_graph,
            final_q0_ml, final_q0_lbl, final_v0_ml, final_v0_lbl,
            final_i0_ml, final_i0_lbl, final_u0_ml, final_u0_lbl,
            t_updater_final, tau_calc_final, r_updater_final, c_updater_final
        )
        self.wait(4)  # ⏱️ t = 1:25.00
        self.play(FadeOut(all_mobjects), run_time=2.0)  # ⏱️ t = 1:29.00
        self.wait(0.5)  # ⏱️ t = 1:31.00






class RC5(InteractiveScene):
    def construct(self):
        # Set up camera and lighting (same as RC2)
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        self.camera.frame.set_focal_distance(100)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_11_RC/audio/Lecture_11_RC_5.mp3')

        # Color definitions
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        metallic_silver = "#808080"
        
        # Circuit elements (same as RC2 but without battery)
        circuit_center = np.array([-3.5, 0, 0])
        wire_spacing = 2.0
        circuit_height = 2.5
        
        # Resistor
        resistor = Rectangle(
            width=0.4,
            height=1.0,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        )
        resistor.move_to(circuit_center + np.array([wire_spacing, 1.0, 0]))
        resistor.fix_in_frame()
        
        # Capacitor
        cap_y_pos = circuit_center[1] - 1.0
        cap_x_wire = circuit_center[0] + wire_spacing
        cap_line_length = 1.2
        cap_vertical_gap = 0.3
        cap_horizontal_gap = 0.4
        
        cap_line_top_left = Line(
            start=np.array([cap_x_wire + cap_horizontal_gap, cap_y_pos + cap_vertical_gap/2, 0]),
            end=np.array([cap_x_wire - cap_horizontal_gap, cap_y_pos + cap_vertical_gap/2, 0]),
            stroke_width=5,
            color=WHITE
        )
        cap_line_bottom_left = Line(
            start=np.array([cap_x_wire + cap_horizontal_gap, cap_y_pos - cap_vertical_gap/2, 0]),
            end=np.array([cap_x_wire - cap_horizontal_gap, cap_y_pos - cap_vertical_gap/2, 0]),
            stroke_width=5,
            color=WHITE
        )
        circuit_capacitor = VGroup(cap_line_top_left, cap_line_bottom_left)
        circuit_capacitor.fix_in_frame()
        
        # Circuit wires (no battery, just wire where battery was)
        wire_top_horizontal = Line(
            start=circuit_center + np.array([-wire_spacing, circuit_height, 0]),
            end=circuit_center + np.array([wire_spacing, circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_top_horizontal.fix_in_frame()
        
        # Left vertical wire (where battery was, now just a wire)
        # Split into segments for gradient effect (red at top, blue at bottom)
        num_gradient_segments = 20
        wire_left_start = circuit_center + np.array([-wire_spacing, circuit_height, 0])
        wire_left_end = circuit_center + np.array([-wire_spacing, -circuit_height, 0])
        wire_left_segments = VGroup()
        
        for i in range(num_gradient_segments):
            # Calculate segment endpoints
            t_start = i / num_gradient_segments
            t_end = (i + 1) / num_gradient_segments
            seg_start = wire_left_start + (wire_left_end - wire_left_start) * t_start
            seg_end = wire_left_start + (wire_left_end - wire_left_start) * t_end
            
            # Interpolate color from red (top) to blue (bottom)
            seg_color = interpolate_color(vibrant_red, vibrant_blue, (t_start + t_end) / 2)
            
            segment = Line(
                start=seg_start,
                end=seg_end,
                stroke_color=seg_color,
                stroke_width=5
            )
            segment.fix_in_frame()
            wire_left_segments.add(segment)
        
        resistor_top_y = circuit_center[1] + 1.0 + 0.5
        resistor_bottom_y = circuit_center[1] + 1.0 - 0.5
        cap_top_y = cap_y_pos + cap_vertical_gap/2
        cap_bottom_y = cap_y_pos - cap_vertical_gap/2
        
        wire_right_top = Line(
            start=circuit_center + np.array([wire_spacing, circuit_height, 0]),
            end=circuit_center + np.array([wire_spacing, resistor_top_y, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_top.fix_in_frame()
        
        wire_right_mid1 = Line(
            start=circuit_center + np.array([wire_spacing, resistor_bottom_y, 0]),
            end=circuit_center + np.array([wire_spacing, cap_top_y, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_mid1.fix_in_frame()
        
        wire_right_mid2 = Line(
            start=circuit_center + np.array([wire_spacing, cap_bottom_y, 0]),
            end=circuit_center + np.array([wire_spacing, -circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_mid2.fix_in_frame()
        
        wire_bottom_horizontal = Line(
            start=circuit_center + np.array([-wire_spacing, -circuit_height, 0]),
            end=circuit_center + np.array([wire_spacing, -circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_bottom_horizontal.fix_in_frame()
        
        circuit_wires = VGroup(
            wire_top_horizontal, wire_left_segments,
            wire_right_top, wire_right_mid1, wire_right_mid2, wire_bottom_horizontal
        )
        
        # Set circuit to charged state (red/blue colors)
        cap_line_top_left.set_color(vibrant_red)
        cap_line_bottom_left.set_color(vibrant_blue)
        
        # Circuit wires - upper wires red, lower wires blue
        # Note: wire_left_segments already has gradient, so we don't add it to upper_wires
        upper_wires = VGroup(wire_top_horizontal, wire_right_top, wire_right_mid1)
        lower_wires = VGroup(wire_right_mid2, wire_bottom_horizontal)
        
        for wire in upper_wires:
            wire.set_color(vibrant_red)
        for wire in lower_wires:
            wire.set_color(vibrant_blue)
        
        # Labels on circuit (V and V_R)
        v_cap_label = Tex(r"V", font_size=32, color=TEAL,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v_cap_label.fix_in_frame()
        # v_cap_label.set_color(TEAL)
        v_cap_label.next_to(circuit_capacitor, LEFT, buff=0.3)
        
        v_r_label = Tex(r"V_R", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v_r_label.fix_in_frame()
        # try:
        #     v_r_label.set_color_by_tex("V", TEAL)
        #     v_r_label.set_color_by_tex("R", PURPLE)
        # except:
        #     pass
        v_r_label.next_to(resistor, LEFT, buff=0.3)
        
        # "Already known:" section (same position as RC2 after shift)
        already_known = TexText("Already known:", font_size=36, color=WHITE)
        already_known.fix_in_frame()
        # Position after shift in RC2: [3, 2.5, 0] shifted by 1.5*LEFT+0.5*UP = [1.5, 3.0, 0]
        already_known.move_to(np.array([1.5, 3.0, 0]))
        
        battery_voltage_text = TexText("Battery Voltage $V_0$", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            }).set_color(TEAL)
        # battery_voltage_text.set_color(TEAL)
        battery_voltage_text.fix_in_frame()
        battery_voltage_text.next_to(already_known, DOWN, buff=0.3)
        # battery_voltage_text.set_color_by_tex("V_0", TEAL)
        
        resistance_text = TexText("Resistance $R$", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            }).set_color(PURPLE)
        # resistance_text.set_color(PURPLE)
        resistance_text.fix_in_frame()
        resistance_text.next_to(battery_voltage_text, DOWN, buff=0.3)
        # resistance_text.set_color_by_tex("R", PURPLE)
        
        capacitance_text = TexText("Capacitance $C$", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            }).set_color(BLUE_B)
        # capacitance_text.set_color(BLUE_B)
        capacitance_text.fix_in_frame()
        capacitance_text.next_to(resistance_text, DOWN, buff=0.3)
        # capacitance_text.set_color_by_tex("C", BLUE_B)
        
        # "We want:" section (to the right of "Already known:")
        we_want_text = TexText("We want:", font_size=36, color=WHITE)
        we_want_text.fix_in_frame()
        # Position to the right of already_known (after shift in RC2)
        we_want_text.move_to(np.array([4.5, 3.25, 0]))
        
        charge_label = TexText("Charge $Q(t)$", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            }).set_color(vibrant_red)
        charge_label.fix_in_frame()
        # try:
        #     charge_label.set_color_by_tex("t", PURPLE_A)
        # except:
        #     pass
        charge_label.next_to(we_want_text, DOWN, buff=0.3)
        charge_label.align_to(we_want_text, LEFT)
        
        voltage_label = TexText("Voltage $V(t)$", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            }).set_color(TEAL)
        voltage_label.fix_in_frame()
        # try:
        #     voltage_label.set_color_by_tex("t", PURPLE_A)
        # except:
        #     pass
        voltage_label.next_to(charge_label, DOWN, buff=0.3)
        voltage_label.align_to(we_want_text, LEFT)
        
        energy_label = TexText("Energy $U(t)$", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            }).set_color(YELLOW)
        energy_label.fix_in_frame()
        # try:
        #     energy_label.set_color_by_tex("t", PURPLE_A)
        # except:
        #     pass
        energy_label.next_to(voltage_label, DOWN, buff=0.3)
        energy_label.align_to(we_want_text, LEFT)
        
        current_label = TexText("Current $I(t)$", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            }).set_color(RED_A)
        current_label.fix_in_frame()
        # try:
        #     current_label.set_color_by_tex("t", PURPLE_A)
        # except:
        #     pass
        current_label.next_to(energy_label, DOWN, buff=0.3)
        current_label.align_to(we_want_text, LEFT)
        
        # "Discharging" text in right center below other texts
        discharging_text = TexText("Discharging", font_size=40, color=WHITE)
        discharging_text.fix_in_frame()
        # Position in right center, below the labels
        labels_group = VGroup(charge_label, voltage_label, energy_label, current_label)
        discharging_text.move_to(np.array([3.0, 0.0, 0]))  # Right center
        
        # Animate all these in right away
        self.play(
            FadeIn(resistor),
            FadeIn(circuit_capacitor),
            FadeIn(circuit_wires),
            FadeIn(v_cap_label),
            FadeIn(v_r_label),
            FadeInByLetter(already_known),
            FadeInByLetter(battery_voltage_text),
            FadeInByLetter(resistance_text),
            FadeInByLetter(capacitance_text),
            FadeInByLetter(we_want_text),
            FadeInByLetter(charge_label),
            FadeInByLetter(voltage_label),
            FadeInByLetter(energy_label),
            FadeInByLetter(current_label),
            FadeInByLetter(discharging_text),
            run_time=3.0
        )  # ⏱️ t = 0:00.00
        self.wait(6.5)  # ⏱️ t = 0:03.00
        
        # FlashAround V label in circuit diagram
        self.play(FlashAround(v_cap_label, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 0:09.50
        self.wait(2)  # ⏱️ t = 0:10.50
        
        # FlashAround V_R label next to resistor
        self.play(FlashAround(v_r_label, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 0:12.50
        self.wait(2)  # ⏱️ t = 0:13.50
        
        # Write below discharging text: V(t) + V_R = 0
        v_plus_vr_eq = Tex(r"V(t) + V_R = 0", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v_plus_vr_eq[1].set_color(TEAL)
        v_plus_vr_eq[3].set_color(TEAL)
        v_plus_vr_eq.fix_in_frame()
        # v_plus_vr_eq.set_color_by_tex("V", TEAL)
        # v_plus_vr_eq.set_color_by_tex("t", PURPLE_A)
        # v_plus_vr_eq.set_color_by_tex("R", PURPLE)
        v_plus_vr_eq.next_to(discharging_text, DOWN, buff=0.4)
        
        # Simultaneously write "Kirchhoff's Voltage Law" below that
        kirchhoff_voltage_law = TexText("Kirchhoff's Voltage Law", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            }).set_color(TEAL)
        # kirchhoff_voltage_law.set_color(TEAL)
        kirchhoff_voltage_law.fix_in_frame()
        kirchhoff_voltage_law.next_to(v_plus_vr_eq, DOWN, buff=0.3)
        
        self.play(
            FadeInByLetter(v_plus_vr_eq),
            FadeInByLetter(kirchhoff_voltage_law),
            run_time=1.5
        )  # ⏱️ t = 0:15.50
        self.wait(4.5)  # ⏱️ t = 0:17.00
        
        # FadeOut the K voltage law text
        self.play(FadeOutByLetter(kirchhoff_voltage_law), run_time=1.0)  # ⏱️ t = 0:21.50
        # self.wait(0.5)
        
        # Transform to V(t) = -V_R
        v_equals_minus_vr = Tex(r"V(t) = -V_R", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v_equals_minus_vr[1].set_color(TEAL)
        v_equals_minus_vr[3].set_color(TEAL)
        v_equals_minus_vr.fix_in_frame()
        # v_equals_minus_vr.set_color_by_tex("V", TEAL)
        # v_equals_minus_vr.set_color_by_tex("t", PURPLE_A)
        # v_equals_minus_vr.set_color_by_tex("R", PURPLE)
        v_equals_minus_vr.move_to(v_plus_vr_eq.get_center())
        self.play(ReplacementTransform(v_plus_vr_eq, v_equals_minus_vr), run_time=1.5)  # ⏱️ t = 0:22.50
        self.wait(2.5)  # ⏱️ t = 0:24.00
        
        # Transform to V(t) = -I(t)R
        v_equals_minus_ir = Tex(r"V(t) = -I(t) R", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v_equals_minus_ir[1].set_color(TEAL)
        v_equals_minus_ir[3].set_color(TEAL)
        v_equals_minus_ir[7].set_color(RED_A)
        v_equals_minus_ir[9].set_color(RED_A)
        v_equals_minus_ir.fix_in_frame()
        # v_equals_minus_ir.set_color_by_tex("V", TEAL)
        # v_equals_minus_ir.set_color_by_tex("t", PURPLE_A)
        # v_equals_minus_ir.set_color_by_tex("I", RED_A)
        # v_equals_minus_ir.set_color_by_tex("R", PURPLE)
        v_equals_minus_ir.move_to(v_equals_minus_vr.get_center())
        self.play(ReplacementTransform(v_equals_minus_vr, v_equals_minus_ir), run_time=1.5)  # ⏱️ t = 0:26.50
        self.wait(0.5)  # ⏱️ t = 0:28.00
        
        # Transform to Q(t)/C = -RdQ(t)/dt
        q_over_c_equals = Tex(r"\frac{Q(t)}{C} = -R \frac{dQ(t)}{dt}", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q_over_c_equals.fix_in_frame()
        q_over_c_equals[1].set_color(vibrant_red)
        q_over_c_equals[3].set_color(vibrant_red)
        q_over_c_equals[11].set_color(vibrant_red)
        q_over_c_equals[13].set_color(vibrant_red)
        # try:
        #     q_over_c_equals.set_color_by_tex("Q", vibrant_red)
        #     q_over_c_equals.set_color_by_tex("t", PURPLE_A)
        #     q_over_c_equals.set_color_by_tex("C", BLUE_B)
        #     q_over_c_equals.set_color_by_tex("R", PURPLE)
        # except:
        #     pass
        q_over_c_equals.move_to(v_equals_minus_ir.get_center())
        self.play(ReplacementTransform(v_equals_minus_ir, q_over_c_equals), run_time=1.5)  # ⏱️ t = 0:28.50
        self.wait(8.5)  # ⏱️ t = 0:30.00
        
        # Transform to dQ(t)/dt = -1/RC Q(t)
        dq_dt_equals = Tex(r"\frac{dQ(t)}{dt} = -\frac{Q(t)}{RC}", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        dq_dt_equals.fix_in_frame()
        dq_dt_equals[2].set_color(vibrant_red)
        dq_dt_equals[4].set_color(vibrant_red)
        dq_dt_equals[11].set_color(vibrant_red)
        dq_dt_equals[13].set_color(vibrant_red)
        # try:
        #     dq_dt_equals.set_color_by_tex("Q", vibrant_red)
        #     dq_dt_equals.set_color_by_tex("t", PURPLE_A)
        #     dq_dt_equals.set_color_by_tex("R", PURPLE)
        #     dq_dt_equals.set_color_by_tex("C", BLUE_B)
        # except:
        #     pass
        dq_dt_equals.move_to(q_over_c_equals.get_center())
        self.play(ReplacementTransform(q_over_c_equals, dq_dt_equals), run_time=1.5)  # ⏱️ t = 0:38.50
        self.wait(7.5)  # ⏱️ t = 0:40.00
        
        # FlashAround Q(t) in dQ/dt and on right hand side
        # Use the whole equation for flasharound since indices are tricky
        self.play(
            FlashAround(dq_dt_equals, color=YELLOW, stroke_width=5, run_time=1.0)
        )  # ⏱️ t = 0:47.50
        self.wait(0.5)  # ⏱️ t = 0:48.50
        
        # Transform to 1/Q(t) dQ(t) = 1/RC dt
        one_over_q_dq = Tex(r"\frac{1}{Q(t)} dQ(t) = \frac{1}{RC} dt", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        one_over_q_dq.fix_in_frame()
        one_over_q_dq[3].set_color(vibrant_red)
        one_over_q_dq[5].set_color(vibrant_red)
        one_over_q_dq[8].set_color(vibrant_red)
        one_over_q_dq[10].set_color(vibrant_red)
        # try:
        #     one_over_q_dq.set_color_by_tex("Q", vibrant_red)
        #     one_over_q_dq.set_color_by_tex("t", PURPLE_A)
        #     one_over_q_dq.set_color_by_tex("R", PURPLE)
        #     one_over_q_dq.set_color_by_tex("C", BLUE_B)
        # except:
        #     pass
        one_over_q_dq.move_to(dq_dt_equals.get_center())
        self.play(ReplacementTransform(dq_dt_equals, one_over_q_dq), run_time=1.5)  # ⏱️ t = 0:49.00
        self.wait(7)  # ⏱️ t = 0:50.50
        
        # Transform to ∫ 1/Q(t) dQ(t) = ∫ 1/RC dt
        int_one_over_q = Tex(r"\int \frac{1}{Q(t)} dQ(t) = \int \frac{1}{RC} dt", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        int_one_over_q.fix_in_frame()
        int_one_over_q[4].set_color(vibrant_red)
        int_one_over_q[6].set_color(vibrant_red)
        int_one_over_q[9].set_color(vibrant_red)
        int_one_over_q[11].set_color(vibrant_red)
        # try:
        #     int_one_over_q.set_color_by_tex("Q", vibrant_red)
        #     int_one_over_q.set_color_by_tex("t", PURPLE_A)
        #     int_one_over_q.set_color_by_tex("R", PURPLE)
        #     int_one_over_q.set_color_by_tex("C", BLUE_B)
        # except:
        #     pass
        int_one_over_q.move_to(one_over_q_dq.get_center())
        self.play(ReplacementTransform(one_over_q_dq, int_one_over_q), run_time=1.5)  # ⏱️ t = 0:57.50
        self.wait(0.5)  # ⏱️ t = 0:59.00
        
        # Transform to ln|Q(t)| = t/RC + a
        ln_q_equals = Tex(r"\ln|Q(t)| = \frac{t}{RC} + a", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        ln_q_equals[4].set_color(vibrant_red)
        ln_q_equals[6].set_color(vibrant_red)
        ln_q_equals.fix_in_frame()
        # try:
        #     ln_q_equals.set_color_by_tex("Q", vibrant_red)
        #     ln_q_equals.set_color_by_tex("t", PURPLE_A)
        #     ln_q_equals.set_color_by_tex("R", PURPLE)
        #     ln_q_equals.set_color_by_tex("C", BLUE_B)
        # except:
        #     pass
        ln_q_equals.move_to(int_one_over_q.get_center())
        self.play(ReplacementTransform(int_one_over_q, ln_q_equals), run_time=1.5)  # ⏱️ t = 0:59.50
        self.wait(3.0)  # ⏱️ t = 1:01.00
        
        # Transform to Q(t) = e^(-t/RC + a)
        q_equals_exp = Tex(r"Q(t) = e^{-\frac{t}{RC} + a}", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q_equals_exp.fix_in_frame()
        q_equals_exp[1].set_color(vibrant_red)
        q_equals_exp[3].set_color(vibrant_red)
        # try:
        #     q_equals_exp.set_color_by_tex("Q", vibrant_red)
        #     q_equals_exp.set_color_by_tex("t", PURPLE_A)
        #     q_equals_exp.set_color_by_tex("R", PURPLE)
        #     q_equals_exp.set_color_by_tex("C", BLUE_B)
        # except:
        #     pass
        q_equals_exp.move_to(ln_q_equals.get_center())
        self.play(ReplacementTransform(ln_q_equals, q_equals_exp), run_time=1.5)  # ⏱️ t = 1:04.00
        self.wait(5)  # ⏱️ t = 1:05.50
        
        # Transform to Q(t) = Be^-t/RC
        q_equals_b_exp = Tex(r"Q(t) = B e^{-\frac{t}{RC}}", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q_equals_b_exp.fix_in_frame()
        q_equals_b_exp[1].set_color(vibrant_red)
        q_equals_b_exp[3].set_color(vibrant_red)
        # try:
        #     q_equals_b_exp.set_color_by_tex("Q", vibrant_red)
        #     q_equals_b_exp.set_color_by_tex("t", PURPLE_A)
        #     q_equals_b_exp.set_color_by_tex("B", YELLOW)
        #     q_equals_b_exp.set_color_by_tex("R", PURPLE)
        #     q_equals_b_exp.set_color_by_tex("C", BLUE_B)
        # except:
        #     pass
        q_equals_b_exp.move_to(q_equals_exp.get_center())
        self.play(ReplacementTransform(q_equals_exp, q_equals_b_exp), run_time=1.5)  # ⏱️ t = 1:10.50
        self.wait(4.5)  # ⏱️ t = 1:12.00
        
        # Write "Initial conditions:" below
        initial_conditions = TexText(r"\underline{Initial conditions}", font_size=32, color=WHITE)
        initial_conditions.fix_in_frame()
        initial_conditions.next_to(q_equals_b_exp, DOWN, buff=0.4)
        
        # Write "t=0, Q = Q_0" below that
        at_t_zero = Tex(r"t = 0, \quad Q = Q_0", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        at_t_zero.fix_in_frame()
        # try:
        #     at_t_zero.set_color_by_tex("t", PURPLE_A)
        #     at_t_zero.set_color_by_tex("Q", vibrant_red)
        # except:
        #     pass
        at_t_zero.next_to(initial_conditions, DOWN, buff=0.3)
        
        self.play(
            FadeInByLetter(initial_conditions),
            FadeInByLetter(at_t_zero),
            run_time=1.0
        )  # ⏱️ t = 1:16.50
        self.wait(0.5)  # ⏱️ t = 1:17.50
        
        # Make a copy of the main equation and move it below initial conditions
        q_equals_b_exp_copy = q_equals_b_exp.copy()
        q_equals_b_exp_copy.next_to(at_t_zero, DOWN, buff=0.4)
        self.play(FadeIn(q_equals_b_exp_copy), run_time=0.5)  # ⏱️ t = 1:18.00
        self.wait(2.5)  # ⏱️ t = 1:18.50
        
        # Transform to Q_0 = Be^0
        q0_equals_b_e0 = Tex(r"Q_0 = B e^{0}", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q0_equals_b_e0.fix_in_frame()
        # try:
        #     q0_equals_b_e0.set_color_by_tex("Q_0", vibrant_red)
        #     q0_equals_b_e0.set_color_by_tex("B", YELLOW)
        # except:
        #     pass
        q0_equals_b_e0.move_to(q_equals_b_exp_copy.get_center())
        self.play(ReplacementTransform(q_equals_b_exp_copy, q0_equals_b_e0), run_time=1.0)  # ⏱️ t = 1:21.00
        self.wait(0.5)  # ⏱️ t = 1:22.00
        
        # Transform to Q_0 = B
        q0_equals_b = Tex(r"Q_0 = B", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q0_equals_b.fix_in_frame()
        # try:
        #     q0_equals_b.set_color_by_tex("Q_0", vibrant_red)
        #     q0_equals_b.set_color_by_tex("B", YELLOW)
        # except:
        #     pass
        q0_equals_b.move_to(q0_equals_b_e0.get_center())
        self.play(ReplacementTransform(q0_equals_b_e0, q0_equals_b), run_time=1.0)  # ⏱️ t = 1:22.50
        self.wait(1)  # ⏱️ t = 1:23.50
        
        # Transform main equation to Q(t) = Q_0 e^-t/RC
        q_equals_q0_exp = Tex(r"Q(t) = Q_0 e^{-\frac{t}{RC}}", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q_equals_q0_exp.fix_in_frame()
        q_equals_q0_exp[1].set_color(vibrant_red)
        q_equals_q0_exp[3].set_color(vibrant_red)
        # try:
        #     q_equals_q0_exp.set_color_by_tex("Q", vibrant_red)
        #     q_equals_q0_exp.set_color_by_tex("Q_0", vibrant_red)
        #     q_equals_q0_exp.set_color_by_tex("t", PURPLE_A)
        #     q_equals_q0_exp.set_color_by_tex("R", PURPLE)
        #     q_equals_q0_exp.set_color_by_tex("C", BLUE_B)
        # except:
        #     pass
        q_equals_q0_exp.move_to(q_equals_b_exp.get_center())
        self.play(ReplacementTransform(q_equals_b_exp, q_equals_q0_exp), run_time=1.5)  # ⏱️ t = 1:24.50
        # self.wait(0.5)
        
        # FadeOutByLetter initial conditions heading, text under it, and text under that
        self.play(
            FadeOutByLetter(initial_conditions),
            FadeOutByLetter(at_t_zero),
            FadeOutByLetter(q0_equals_b),
            run_time=1
        )  # ⏱️ t = 1:26.00
        self.wait(0.5)  # ⏱️ t = 1:27.00
        
        # FlashAround final equation
        self.play(FlashAround(q_equals_q0_exp, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 1:27.50
        self.wait(0.5)  # ⏱️ t = 1:28.50
        
        # FadeOut everything above it, all the captions and textext
        items_to_fade = VGroup(
            already_known, battery_voltage_text, resistance_text, capacitance_text,
            we_want_text, charge_label, voltage_label, energy_label, current_label,
            discharging_text, v_cap_label, v_r_label
        )
        self.play(FadeOutByLetter(items_to_fade), run_time=1)  # ⏱️ t = 1:29.00
        # self.wait(0.5)
        
        # Shift up final equation (maintain x position, just move up)
        current_x = q_equals_q0_exp.get_center()[0]
        self.play(
            q_equals_q0_exp.animate.move_to(np.array([current_x, 3.0, 0])),
            run_time=1.0
        )  # ⏱️ t = 1:30.00
        # self.wait(0.5)
        
        # Draw the same graph for Q(t) as in RC2/RC3, but with discharging function
        graph_width = 4.0
        graph_height = 2.5
        graph_origin = q_equals_q0_exp.get_center() + np.array([0, -2, 0])
        
        qt_axes = Axes(
            x_range=[0, 5, 5],
            y_range=[0, 3.5, 3.5],
            width=graph_width,
            height=graph_height,
            x_axis_config={"include_tip": True, "include_numbers": False},
            y_axis_config={"include_tip": True, "include_numbers": False},
        )
        qt_axes.fix_in_frame()
        qt_axes.move_to(graph_origin)
        
        # Axis labels
        t_axis_label = Tex("t", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        t_axis_label.fix_in_frame()
        # t_axis_label.set_color(PURPLE_A)
        t_axis_label.next_to(qt_axes.get_x_axis().get_end(), DOWN, buff=0.2)
        
        q_axis_label = Tex("Q(t)", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q_axis_label[1].set_color(vibrant_red)
        q_axis_label[3].set_color(vibrant_red)
        q_axis_label.fix_in_frame()
        # try:
        #     q_axis_label.set_color_by_tex("t", PURPLE_A)
        # except:
        #     pass
        q_axis_label.next_to(qt_axes.get_y_axis().get_end(), LEFT, buff=0.2)
        
        # Q(t) discharging function: Q(t) = Q_0 e^(-t/RC)
        q0_value = 3.0
        rc_value = 1.0  # τ = RC = 1.0
        
        def qt_discharge_function(t):
            return q0_value * np.exp(-t / rc_value)
        
        qt_graph = qt_axes.get_graph(
            qt_discharge_function,
            x_range=[0, 5],
            color=vibrant_red,
            stroke_width=3
        )
        qt_graph.fix_in_frame()
        
        # Q_0 measureline (horizontal from y-axis to right edge)
        max_q_point = qt_axes.coords_to_point(5.0, q0_value)
        y_axis_start = qt_axes.coords_to_point(0, q0_value)
        q0_dashed_line = DashedLine(
            start=y_axis_start,
            end=max_q_point,
            stroke_color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        q0_dashed_line.fix_in_frame()
        q0_graph_label = Tex("Q_0", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q0_graph_label.fix_in_frame()
        # q0_graph_label.set_color(vibrant_red)
        q0_graph_label.next_to(q0_dashed_line, LEFT, buff=0.2)
        
        self.play(
            DrawBorderThenFill(qt_axes),
            FadeIn(t_axis_label),
            FadeIn(q_axis_label),
            DrawBorderThenFill(qt_graph),
            DrawBorderThenFill(q0_dashed_line),
            FadeInByLetter(q0_graph_label),
            run_time=1
        )  # ⏱️ t = 1:31.00
        # self.wait(0.5)
        
        # Fade in glowdot at t=0
        origin_point = qt_axes.coords_to_point(0, q0_value)
        qt_glowdot = GlowDot(
            center=origin_point,
            radius=0.15,
            color=WHITE,
            glow_factor=2.5
        )
        qt_glowdot.fix_in_frame()
        self.play(FadeIn(qt_glowdot), run_time=0.5)  # ⏱️ t = 1:32.00
        # self.wait(0.5)
        
        # Show glowdot moving along curve from t=0 to end, while circuit changes color to white
        def exponential_discharge(t: float) -> float:
            k = 2.0  # Rate
            return np.exp(-k * t)
        
        def update_discharging(mob, alpha: float):
            exp_alpha = exponential_discharge(alpha)
            
            # Update glowdot position
            max_t = 5.0
            current_t = max_t * alpha
            current_q = qt_discharge_function(current_t)
            current_point = qt_axes.coords_to_point(current_t, current_q)
            qt_glowdot.move_to(current_point)
            
            # Update circuit colors to white (discharging)
            reverse_alpha = 1.0 - exp_alpha
            for wire in upper_wires:
                wire.set_color(interpolate_color(vibrant_red, WHITE, reverse_alpha))
            for wire in lower_wires:
                wire.set_color(interpolate_color(vibrant_blue, WHITE, reverse_alpha))
            
            # Update left vertical wire gradient (from red at top to blue at bottom)
            for i, segment in enumerate(wire_left_segments):
                t = (i + 0.5) / len(wire_left_segments)  # Position along wire (0 to 1)
                base_color = interpolate_color(vibrant_red, vibrant_blue, t)
                segment.set_color(interpolate_color(base_color, WHITE, reverse_alpha))
            
            cap_line_top_left.set_color(interpolate_color(vibrant_red, WHITE, reverse_alpha))
            cap_line_bottom_left.set_color(interpolate_color(vibrant_blue, WHITE, reverse_alpha))
        
        dummy_discharge = Dot().set_opacity(0)
        self.add(dummy_discharge)
        self.play(
            UpdateFromAlphaFunc(dummy_discharge, update_discharging),
            rate_func=linear,
            run_time=5.0
        )  # ⏱️ t = 1:32.50
        self.remove(dummy_discharge)
        # self.wait(0.5)
        
        # Animate glowdot going back and circuit becoming colored again
        def update_charging_back(mob, alpha: float):
            exp_alpha = exponential_discharge(1.0 - alpha)  # Reverse
            
            # Update glowdot position (going back)
            max_t = 5.0
            current_t = max_t * (1.0 - alpha)
            current_q = qt_discharge_function(current_t)
            current_point = qt_axes.coords_to_point(current_t, current_q)
            qt_glowdot.move_to(current_point)
            
            # Update circuit colors back to charged state
            reverse_alpha = 1.0 - exp_alpha
            for wire in upper_wires:
                wire.set_color(interpolate_color(vibrant_red, WHITE, reverse_alpha))
            for wire in lower_wires:
                wire.set_color(interpolate_color(vibrant_blue, WHITE, reverse_alpha))
            
            # Update left vertical wire gradient (from red at top to blue at bottom)
            for i, segment in enumerate(wire_left_segments):
                t = (i + 0.5) / len(wire_left_segments)  # Position along wire (0 to 1)
                base_color = interpolate_color(vibrant_red, vibrant_blue, t)
                segment.set_color(interpolate_color(base_color, WHITE, reverse_alpha))
            
            cap_line_top_left.set_color(interpolate_color(vibrant_red, WHITE, reverse_alpha))
            cap_line_bottom_left.set_color(interpolate_color(vibrant_blue, WHITE, reverse_alpha))
        
        dummy_charge_back = Dot().set_opacity(0)
        self.add(dummy_charge_back)
        self.play(
            UpdateFromAlphaFunc(dummy_charge_back, update_charging_back),
            rate_func=linear,
            run_time=3.0
        )  # ⏱️ t = 1:37.50
        self.remove(dummy_charge_back)
        self.wait(1.0)  # ⏱️ t = 1:40.50
        
        # ========== V(t) SECTION ==========
        # After a pause, make a copy of the Q(t) equation and move it down to lie below the graph
        q_equals_q0_exp_copy = q_equals_q0_exp.copy()
        graph_bottom = qt_axes.get_bottom() + DOWN * 0.5
        q_equals_q0_exp_copy.move_to(graph_bottom + DOWN * 0.8)
        self.play(FadeIn(q_equals_q0_exp_copy), run_time=0.5)  # ⏱️ t = 1:41.50
        self.wait(1.5)  # ⏱️ t = 1:42.00
        
        # Write below the copy: V(t) = Q(t)/C
        v_equals_q_over_c = Tex(r"V(t) = \frac{Q(t)}{C}", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v_equals_q_over_c.fix_in_frame()
        v_equals_q_over_c[1].set_color(TEAL)
        v_equals_q_over_c[3].set_color(TEAL)
        v_equals_q_over_c[6].set_color(vibrant_red)
        v_equals_q_over_c[8].set_color(vibrant_red)
        # try:
        #     v_equals_q_over_c.set_color_by_tex("V", TEAL)
        #     v_equals_q_over_c.set_color_by_tex("t", PURPLE_A)
        #     v_equals_q_over_c.set_color_by_tex("Q", vibrant_red)
        #     v_equals_q_over_c.set_color_by_tex("C", BLUE_B)
        # except:
        #     pass
        v_equals_q_over_c.next_to(q_equals_q0_exp_copy, DOWN, buff=0.4)
        self.play(FadeInByLetter(v_equals_q_over_c), run_time=1.0)  # ⏱️ t = 1:43.50
        self.wait(0.5)  # ⏱️ t = 1:44.50
        
        # Transform the above equation to be Q(t)/C = Q_0/C e^-t/RC
        q_over_c_equals = Tex(r"\frac{Q(t)}{C} = \frac{Q_0}{C} e^{-\frac{t}{RC}}", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q_over_c_equals.fix_in_frame()
        q_over_c_equals[1].set_color(vibrant_red)
        q_over_c_equals[3].set_color(vibrant_red)
        # try:
        #     q_over_c_equals.set_color_by_tex("Q", vibrant_red)
        #     q_over_c_equals.set_color_by_tex("t", PURPLE_A)
        #     q_over_c_equals.set_color_by_tex("C", BLUE_B)
        #     q_over_c_equals.set_color_by_tex("Q_0", vibrant_red)
        #     q_over_c_equals.set_color_by_tex("RC", GREEN)
        # except:
        #     pass
        q_over_c_equals.move_to(q_equals_q0_exp_copy.get_center())
        self.play(ReplacementTransform(q_equals_q0_exp_copy, q_over_c_equals), run_time=1.5)  # ⏱️ t = 1:45.00
        self.wait(0.5)  # ⏱️ t = 1:46.50
        
        # Transform it again to show V(t) = V_0 e^-t/RC
        v_equals_v0_exp = Tex(r"V(t) = V_0 e^{-\frac{t}{RC}}", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v_equals_v0_exp.fix_in_frame()
        v_equals_v0_exp[1].set_color(TEAL)
        v_equals_v0_exp[3].set_color(TEAL)
        # try:
        #     v_equals_v0_exp.set_color_by_tex("V", TEAL)
        #     v_equals_v0_exp.set_color_by_tex("t", PURPLE_A)
        #     v_equals_v0_exp.set_color_by_tex("V_0", TEAL)
        #     v_equals_v0_exp.set_color_by_tex("RC", GREEN)
        # except:
        #     pass
        v_equals_v0_exp.move_to(q_over_c_equals.get_center())
        self.play(ReplacementTransform(q_over_c_equals, v_equals_v0_exp), run_time=1.5)  # ⏱️ t = 1:47.00
        self.wait(0.5)  # ⏱️ t = 1:48.50
        
        # Fadeoutbyletter the V(t) = Q(t)/C text below
        self.play(FadeOutByLetter(v_equals_q_over_c), run_time=1.0)  # ⏱️ t = 1:49.00
        # self.wait(0.5)
        
        # Fadeoutbyletter the Q(t) = Q_0 … text at the top of the page
        # self.play(, run_time=1.0)
        # self.wait(0.5)
        
        # Shift up the V(t) text to lie in its place
        top_position = q_equals_q0_exp.get_center()
        self.play(FadeOutByLetter(q_equals_q0_exp),v_equals_v0_exp.animate.move_to(top_position), run_time=1.0)  # ⏱️ t = 1:50.00
        # self.wait(0.5)
        
        # Change the graph to show a green curve, and simultaneously transform the Q_0 into V_0
        # V(t) discharging function: V(t) = V_0 e^(-t/RC)
        v0_value = q0_value  # V_0 = Q_0/C, but we'll use same value for simplicity
        
        def vt_discharge_function(t):
            return v0_value * np.exp(-t / rc_value)
        
        vt_graph = qt_axes.get_graph(
            vt_discharge_function,
            x_range=[0, 5],
            color=TEAL,
            stroke_width=3
        )
        vt_graph.fix_in_frame()
        
        # Update Q_0 label to V_0
        v0_graph_label = Tex("V_0", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v0_graph_label.fix_in_frame()
        # v0_graph_label.set_color(TEAL)
        v0_graph_label.move_to(q0_graph_label.get_center())
        
        # Update measureline position (same position, just different label)
        v0_dashed_line = q0_dashed_line.copy()
        v0_dashed_line.set_color(WHITE)

        # Update y-axis label from Q(t) to V(t)
        v_axis_label = Tex("V(t)", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v_axis_label.fix_in_frame()
        v_axis_label[1].set_color(TEAL)
        v_axis_label[3].set_color(TEAL)
        # try:
        #     v_axis_label.set_color_by_tex("t", PURPLE_A)
        # except:
        #     pass
        v_axis_label.move_to(q_axis_label.get_center())
        
        self.play(
            ReplacementTransform(qt_graph, vt_graph),
            ReplacementTransform(q0_graph_label, v0_graph_label),
            ReplacementTransform(q0_dashed_line, v0_dashed_line),
            ReplacementTransform(q_axis_label, v_axis_label),
            FadeOut(qt_glowdot),  # Fade out glowdot when transitioning to V(t)
            run_time=1.5
        )  # ⏱️ t = 1:51.00
        self.wait(0.5)  # ⏱️ t = 1:52.50
        

        self.wait(0.5)  # ⏱️ t = 1:53.00
        
        # ========== I(t) SECTION ==========
        # Write below the graph: I(t) = dQ(t)/dt
        i_equals_dq_dt = Tex(r"I(t) = \frac{dQ(t)}{dt}", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        i_equals_dq_dt.fix_in_frame()
        i_equals_dq_dt[1].set_color(RED_A)
        i_equals_dq_dt[3].set_color(RED_A)
        i_equals_dq_dt[7].set_color(vibrant_red)
        i_equals_dq_dt[9].set_color(vibrant_red)
        # try:
        #     i_equals_dq_dt.set_color_by_tex("I", RED_A)
        #     i_equals_dq_dt.set_color_by_tex("t", PURPLE_A)
        #     i_equals_dq_dt.set_color_by_tex("Q", vibrant_red)
        # except:
        #     pass
        i_equals_dq_dt.next_to(vt_graph, DOWN, buff=0.8)
        self.play(FadeInByLetter(i_equals_dq_dt), run_time=1.0)  # ⏱️ t = 1:53.50
        self.wait(0.5)  # ⏱️ t = 1:54.50
        
        # Transform it to I(t) = d/dt Q_0 e^-t/RC
        i_equals_ddt_q0 = Tex(r"I(t) = \frac{d}{dt} Q_0 e^{-\frac{t}{RC}}", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        i_equals_ddt_q0.fix_in_frame()
        i_equals_ddt_q0[1].set_color(RED_A)
        i_equals_ddt_q0[3].set_color(RED_A)
        # try:
        #     i_equals_ddt_q0.set_color_by_tex("I", RED_A)
        #     i_equals_ddt_q0.set_color_by_tex("t", PURPLE_A)
        #     i_equals_ddt_q0.set_color_by_tex("Q_0", vibrant_red)
        #     i_equals_ddt_q0.set_color_by_tex("RC", GREEN)
        # except:
        #     pass
        i_equals_ddt_q0.move_to(i_equals_dq_dt.get_center())
        self.play(ReplacementTransform(i_equals_dq_dt, i_equals_ddt_q0), run_time=1.5)  # ⏱️ t = 1:55.00
        # self.wait(0.5)
        
        # Transform this to get Q_0 times (-1/RC) times e^-t/RC
        i_equals_q0_times = Tex(r"I(t) = -\frac{Q_0}{RC} e^{-\frac{t}{RC}}", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        i_equals_q0_times.fix_in_frame()
        i_equals_q0_times[1].set_color(RED_A)
        i_equals_q0_times[3].set_color(RED_A)
        # try:
        #     i_equals_q0_times.set_color_by_tex("I", RED_A)
        #     i_equals_q0_times.set_color_by_tex("t", PURPLE_A)
        #     i_equals_q0_times.set_color_by_tex("Q_0", vibrant_red)
        #     i_equals_q0_times.set_color_by_tex("RC", GREEN)
        # except:
        #     pass
        i_equals_q0_times.move_to(i_equals_ddt_q0.get_center())
        self.play(ReplacementTransform(i_equals_ddt_q0, i_equals_q0_times), run_time=1.5)  # ⏱️ t = 1:56.50
        self.wait(4.5)  # ⏱️ t = 1:58.00
        self.play(FlashAround(i_equals_q0_times[5]))  # ⏱️ t = 2:02.50
        self.wait(3.5)  # ⏱️ t = 2:03.50
        
        # Transform this to get -V_0/R e^-t/RC
        i_equals_neg_v0_over_r = Tex(r"I(t) = -\frac{V_0}{R} e^{-\frac{t}{RC}}", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        i_equals_neg_v0_over_r[1].set_color(RED_A)
        i_equals_neg_v0_over_r[3].set_color(RED_A)
        i_equals_neg_v0_over_r.fix_in_frame()
        # try:
        #     i_equals_neg_v0_over_r.set_color_by_tex("I", RED_A)
        #     i_equals_neg_v0_over_r.set_color_by_tex("t", PURPLE_A)
        #     i_equals_neg_v0_over_r.set_color_by_tex("V_0", TEAL)
        #     i_equals_neg_v0_over_r.set_color_by_tex("R", PURPLE)
        #     i_equals_neg_v0_over_r.set_color_by_tex("RC", GREEN)
        # except:
        #     pass
        i_equals_neg_v0_over_r.move_to(i_equals_q0_times.get_center())
        self.play(ReplacementTransform(i_equals_q0_times, i_equals_neg_v0_over_r), run_time=1)  # ⏱️ t = 2:07.00
        self.wait(0.5)  # ⏱️ t = 2:08.00
        
        # Transform it again to get -I_0 e^-t/RC
        i_equals_neg_i0 = Tex(r"I(t) = -I_0 e^{-\frac{t}{RC}}", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        i_equals_neg_i0.fix_in_frame()
        i_equals_neg_i0[1].set_color(RED_A)
        i_equals_neg_i0[3].set_color(RED_A)
        # try:
        #     i_equals_neg_i0.set_color_by_tex("I", RED_A)
        #     i_equals_neg_i0.set_color_by_tex("t", PURPLE_A)
        #     i_equals_neg_i0.set_color_by_tex("I_0", RED_A)
        #     i_equals_neg_i0.set_color_by_tex("RC", GREEN)
        # except:
        #     pass
        i_equals_neg_i0.move_to(i_equals_neg_v0_over_r.get_center())
        self.play(ReplacementTransform(i_equals_neg_v0_over_r, i_equals_neg_i0), run_time=1.5)  # ⏱️ t = 2:08.50
        self.wait(8.5)  # ⏱️ t = 2:10.00
        self.play(FlashAround(i_equals_neg_i0[6:15]))  # ⏱️ t = 2:18.50
        self.wait(1.5)  # ⏱️ t = 2:19.50
        self.play(FlashAround(i_equals_neg_i0[5]))  # ⏱️ t = 2:21.00
        
        # Fadeoutbyletter the V(t) equation, move this I(t) equation to this same place
        self.play(
            FadeOutByLetter(v_equals_v0_exp),
            i_equals_neg_i0.animate.move_to(top_position),
            run_time=1
        )  # ⏱️ t = 2:22.00
        # self.wait(0.5)
        
        # Update the graph to plot the new I(t) equation
        # I(t) discharging function: I(t) = -I_0 e^(-t/RC), plot magnitude
        i0_value = v0_value / rc_value  # I_0 = V_0/R
        
        def it_discharge_function(t):
            # Plot magnitude (absolute value)
            return i0_value * np.exp(-t / rc_value)
        
        it_graph = qt_axes.get_graph(
            it_discharge_function,
            x_range=[0, 5],
            color=RED_A,
            stroke_width=3
        )
        it_graph.fix_in_frame()
        
        # Update y-axis label from V(t) to |I(t)|
        i_axis_label = Tex(r"|I(t)|", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        i_axis_label.fix_in_frame()
        i_axis_label[2].set_color(RED_A)
        i_axis_label[4].set_color(RED_A)
        # try:
        #     i_axis_label.set_color_by_tex("t", PURPLE_A)
        # except:
        #     pass
        i_axis_label.move_to(v_axis_label.get_center())
        
        # Write 0 at the top left of the y axis, and move the I_0 dashed line accordingly
        # I_0 measureline (horizontal from y-axis to right edge)
        max_i_point = qt_axes.coords_to_point(5.0, i0_value)
        y_axis_i0_point = qt_axes.coords_to_point(0, i0_value)
        i0_dashed_line = DashedLine(
            start=y_axis_i0_point,
            end=max_i_point,
            stroke_color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        i0_dashed_line.fix_in_frame()
        abs_i0_graph_label = Tex(r"|-I_0|", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        abs_i0_graph_label.fix_in_frame()
        # abs_i0_graph_label.set_color(RED_A)
        abs_i0_graph_label.next_to(i0_dashed_line, LEFT, buff=0.2)
        
        # Zero label at top of y-axis
        zero_label = Tex("0", font_size=24, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        zero_label.fix_in_frame()
        zero_label.next_to(qt_axes.get_y_axis().get_end(), LEFT, buff=0.2)
        
            # FadeIn(zero_label),
        self.play(
            ReplacementTransform(vt_graph, it_graph),
            ReplacementTransform(v_axis_label, i_axis_label),
            ReplacementTransform(v0_dashed_line, i0_dashed_line),
            ReplacementTransform(v0_graph_label, abs_i0_graph_label),
            run_time=1
        )  # ⏱️ t = 2:23.00
        self.wait(0.5)  # ⏱️ t = 2:24.00
        
        # Show the current arrows with labels exactly as was done in the RC2 scene, 
        # except make sure the arrows point in the opposite direction
        # Arrow 1: Upper left (where battery was) pointing downwards (opposite to RC2)
        left_arrow_start = wire_left_segments.get_center() + np.array([-0.3, 0.5, 0])
        left_arrow_end = left_arrow_start + DOWN * 0.6
        left_arrow = Arrow(
            start=left_arrow_start,
            end=left_arrow_end,
            buff=0,
            color=RED_A,
            stroke_width=3
        ).set_color(RED_A)
        left_arrow.fix_in_frame()
        left_I_label = Tex("I", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        # left_I_label.set_color(RED_A)
        left_I_label.fix_in_frame()
        left_I_label.next_to(left_arrow, LEFT, buff=0.2)
        
        # Arrow 2: To the right of the wire between resistor and capacitor, with label I to the left (opposite to RC2)
        resistor_cap_midpoint = (resistor.get_bottom() + circuit_capacitor.get_top()) / 2
        resistor_cap_arrow_start = resistor_cap_midpoint + RIGHT * 0.3 + DOWN * 0.5
        resistor_cap_arrow_end = resistor_cap_arrow_start + UP * 0.6
        resistor_cap_arrow = Arrow(
            start=resistor_cap_arrow_start,
            end=resistor_cap_arrow_end,
            buff=0,
            color=RED_A,
            stroke_width=3
        ).set_color(RED_A)
        resistor_cap_arrow.fix_in_frame()
        resistor_cap_I_label = Tex("I", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        # resistor_cap_I_label.set_color(RED_A)
        resistor_cap_I_label.fix_in_frame()
        resistor_cap_I_label.next_to(resistor_cap_arrow, RIGHT, buff=0.2)
        
        # Arrow 3: On the lowest horizontal wire going from left to right (opposite to RC2) with label I below it
        bottom_wire_center = wire_bottom_horizontal.get_center()
        bottom_arrow_start = bottom_wire_center + LEFT * 0.4 + DOWN * 0.3
        bottom_arrow_end = bottom_arrow_start + RIGHT * 0.6
        bottom_arrow = Arrow(
            start=bottom_arrow_start,
            end=bottom_arrow_end,
            buff=0,
            color=RED_A,
            stroke_width=3
        ).set_color(RED_A)
        bottom_arrow.fix_in_frame()
        bottom_I_label = Tex("I", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        # bottom_I_label.set_color(RED_A)
        bottom_I_label.fix_in_frame()
        bottom_I_label.next_to(bottom_arrow, DOWN, buff=0.2)
        
        self.play(
            FadeIn(left_arrow),
            FadeIn(left_I_label),
            FadeIn(resistor_cap_arrow),
            FadeIn(resistor_cap_I_label),
            FadeIn(bottom_arrow),
            FadeIn(bottom_I_label),
            run_time=1.0
        )  # ⏱️ t = 2:24.50
        self.wait(6.5)  # ⏱️ t = 2:25.50
        self.play(FlashAround(abs_i0_graph_label),FlashAround(i_axis_label))  # ⏱️ t = 2:32.00
        self.wait(1)  # ⏱️ t = 2:33.00
        # After a pause fade these out
        current_arrows_group = VGroup(
            left_arrow, left_I_label,
            resistor_cap_arrow, resistor_cap_I_label,
            bottom_arrow, bottom_I_label
        )
        self.play(FadeOut(current_arrows_group), run_time=0.5)  # ⏱️ t = 2:34.00
        self.wait(2.5)  # ⏱️ t = 2:34.50
        
        # ========== U(t) SECTION ==========
        # Write U(t) = ½ Q(t)V(t) below the graph
        u_equals_half_qv = Tex(r"U(t) = \frac{1}{2} Q(t) V(t)", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        u_equals_half_qv.fix_in_frame()
        u_equals_half_qv[1].set_color(YELLOW)
        u_equals_half_qv[3].set_color(YELLOW)
        u_equals_half_qv[9].set_color(vibrant_red)
        u_equals_half_qv[11].set_color(vibrant_red)
        u_equals_half_qv[13].set_color(TEAL)
        u_equals_half_qv[15].set_color(TEAL)
        # try:
        #     u_equals_half_qv.set_color_by_tex("U", YELLOW)
        #     u_equals_half_qv.set_color_by_tex("t", PURPLE_A)
        #     u_equals_half_qv.set_color_by_tex("Q", vibrant_red)
        #     u_equals_half_qv.set_color_by_tex("V", TEAL)
        # except:
        #     pass
        u_equals_half_qv.next_to(it_graph, DOWN, buff=0.8)
        self.play(FadeInByLetter(u_equals_half_qv), run_time=1.0)  # ⏱️ t = 2:37.00
        self.wait(0.5)  # ⏱️ t = 2:38.00
        
        # Transform it to ½ Q_0 V_0 times (e^-t/RC)^2
        u_equals_half_q0v0_times = Tex(r"U(t) = \frac{1}{2} Q_0 V_0 \left(e^{-\frac{t}{RC}}\right)^2", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        u_equals_half_q0v0_times.fix_in_frame()
        u_equals_half_q0v0_times[1].set_color(YELLOW)
        u_equals_half_q0v0_times[3].set_color(YELLOW)
        # try:
        #     u_equals_half_q0v0_times.set_color_by_tex("U", YELLOW)
        #     u_equals_half_q0v0_times.set_color_by_tex("t", PURPLE_A)
        #     u_equals_half_q0v0_times.set_color_by_tex("Q_0", vibrant_red)
        #     u_equals_half_q0v0_times.set_color_by_tex("V_0", TEAL)
        #     u_equals_half_q0v0_times.set_color_by_tex("RC", GREEN)
        # except:
        #     pass
        u_equals_half_q0v0_times.move_to(u_equals_half_qv.get_center())
        self.play(ReplacementTransform(u_equals_half_qv, u_equals_half_q0v0_times), run_time=1.5)  # ⏱️ t = 2:38.50
        self.wait(0.5)  # ⏱️ t = 2:40.00
        
        # Transform to U(t) = U_0 e^-t/RC (as per storyboard)
        u_equals_u0_exp = Tex(r"U(t) = U_0 \left( e^{-\frac{t}{RC}}\right)^2", font_size=36, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        u_equals_u0_exp.fix_in_frame()
        u_equals_u0_exp[1].set_color(YELLOW)
        u_equals_u0_exp[3].set_color(YELLOW)
        # try:
        #     u_equals_u0_exp.set_color_by_tex("U", YELLOW)
        #     u_equals_u0_exp.set_color_by_tex("t", PURPLE_A)
        #     u_equals_u0_exp.set_color_by_tex("U_0", YELLOW)
        #     u_equals_u0_exp.set_color_by_tex("RC", GREEN)
        # except:
        #     pass
        u_equals_u0_exp.move_to(u_equals_half_q0v0_times.get_center())
        self.play(ReplacementTransform(u_equals_half_q0v0_times, u_equals_u0_exp), run_time=1.5)  # ⏱️ t = 2:40.50
        self.wait(2)  # ⏱️ t = 2:42.00
        
        # Fadeoutbyletter the I(t) equation, shift up the U(t) equation to its spot
        self.play(
            FadeOutByLetter(i_equals_neg_i0),
            u_equals_u0_exp.animate.move_to(top_position),
            run_time=1
        )  # ⏱️ t = 2:44.00
        # self.wait(0.5)
        
        # Change the graph to show the U(t) graph
        # U(t) discharging function: U(t) = U_0 e^(-t/RC) (as per storyboard)
        u0_value = 0.6* 0.5 * q0_value * v0_value  # U_0 = ½ Q_0 V_0
        
        def ut_discharge_function(t):
            return u0_value * np.exp(-t / rc_value)**2
        
        ut_graph = qt_axes.get_graph(
            ut_discharge_function,
            x_range=[0, 5],
            color=YELLOW,
            stroke_width=3
        )
        ut_graph.fix_in_frame()
        
        # Update y-axis label from |I(t)| to U(t)
        u_axis_label = Tex("U(t)", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        u_axis_label.fix_in_frame()
        u_axis_label[1].set_color(YELLOW)
        u_axis_label[3].set_color(YELLOW)
        # try:
        #     u_axis_label.set_color_by_tex("t", PURPLE_A)
        # except:
        #     pass
        u_axis_label.move_to(i_axis_label.get_center())
        
        # U_0 measureline (horizontal from y-axis to right edge)
        max_u_point = qt_axes.coords_to_point(5.0, u0_value)
        y_axis_u0_point = qt_axes.coords_to_point(0, u0_value)
        u0_dashed_line = DashedLine(
            start=y_axis_u0_point,
            end=max_u_point,
            stroke_color=WHITE,
            stroke_width=2,
            dash_length=0.1
        )
        u0_dashed_line.fix_in_frame()
        u0_graph_label = Tex("U_0", font_size=28, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        u0_graph_label.fix_in_frame()
        # u0_graph_label.set_color(YELLOW)
        u0_graph_label.next_to(u0_dashed_line, LEFT, buff=0.2)
        
            # FadeOut(zero_label),
        self.play(
            ReplacementTransform(it_graph, ut_graph),
            ReplacementTransform(i_axis_label, u_axis_label),
            ReplacementTransform(i0_dashed_line, u0_dashed_line),
            ReplacementTransform(abs_i0_graph_label, u0_graph_label),
            run_time=1
        )  # ⏱️ t = 2:45.00
        self.wait(2.0)  # ⏱️ t = 2:46.00
        
        # ========== FINAL FADEOUT ==========
        # After a pause, animate out everything on the scene
        all_mobjects = VGroup(
            resistor, circuit_capacitor, circuit_wires,
            v_cap_label, v_r_label,
            qt_axes, ut_graph, u_axis_label, t_axis_label,
            u0_dashed_line, u0_graph_label,
            u_equals_u0_exp
        )
        # Note: qt_glowdot was already faded out earlier, so we don't need to include it
        self.play(FadeOut(all_mobjects), run_time=1.0)  # ⏱️ t = 2:48.00
        self.wait(0.5)  # ⏱️ t = 2:49.00



class RC6(InteractiveScene):
    def construct(self):
        # Set up camera and lighting (same as RC4)
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        self.camera.frame.set_focal_distance(100)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_11_RC/audio/Lecture_11_RC_6.mp3')

        # Color definitions
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        metallic_silver = "#808080"
        
        # Initial values
        v0_value = 3.0  # Initial voltage (for discharging, this is V_0)
        initial_r = 1.0  # Resistance in Ohms
        initial_c = 1.0  # Capacitance in Farads
        rc_value = initial_r * initial_c  # τ = RC
        
        # Create ValueTrackers for R and C
        r_tracker = ValueTracker(initial_r)
        c_tracker = ValueTracker(initial_c)
        
        # Fade in "Discharging" title at the top
        discharging_title = TexText("Discharging", font_size=48, color=WHITE)
        discharging_title.fix_in_frame()
        discharging_title.move_to(np.array([0, 3.5, 0]))
        self.play(FadeInByLetter(discharging_title), run_time=1.5)  # ⏱️ t = 0:00.00
        # self.wait(0.5)
        
        # Create four graphs in a 2x2 grid (same layout as RC4)
        graph_width = 2.5 * 1.5  # 75% larger: 3.75
        graph_height = 1.8 * 1.5  # 75% larger: 2.7
        
        # Graph positions (2x2 grid) - spaced out more to corners
        graph_spacing_x = 7  # Increased spacing
        graph_spacing_y = 3.5  # Increased spacing
        graph_origins = [
            np.array([-graph_spacing_x/2, graph_spacing_y/2 - 0.5, 0]),  # Q(t) upper left
            np.array([graph_spacing_x/2, graph_spacing_y/2 - 0.5, 0]),   # V(t) upper right
            np.array([-graph_spacing_x/2, -graph_spacing_y/2 - 0.5, 0]), # I(t) lower left
            np.array([graph_spacing_x/2, -graph_spacing_y/2 - 0.5, 0])   # U(t) lower right
        ]
        
        # Create axes for each graph
        axes_list = []
        for i, origin in enumerate(graph_origins):
            axes = Axes(
                x_range=[0, 5, 5],
                y_range=[0, 3.5, 3.5],
                width=graph_width,
                height=graph_height,
                x_axis_config={"include_tip": True, "include_numbers": False},
                y_axis_config={"include_tip": True, "include_numbers": False},
            )
            axes.fix_in_frame()
            axes.move_to(origin)
            axes_list.append(axes)
        
        qt_axes, vt_axes, it_axes, ut_axes = axes_list
        
        # Discharging functions for each graph (will be updated with R and C)
        def qt_discharge_function(t, r_val, c_val):
            q0 = c_val * v0_value
            rc = r_val * c_val
            return q0 * np.exp(-t / rc)
        
        def vt_discharge_function(t, r_val, c_val):
            rc = r_val * c_val
            return v0_value * np.exp(-t / rc)
        
        def it_discharge_function(t, r_val, c_val):
            rc = r_val * c_val
            i0 = v0_value / r_val
            # Plot magnitude: |I(t)| = I_0 e^(-t/RC)
            return i0 * np.exp(-t / rc)
        
        def ut_discharge_function(t, r_val, c_val):
            q0 = c_val * v0_value
            u0 = 0.6*0.5 * q0 * v0_value
            rc = r_val * c_val
            # From RC5: U(t) = U_0 e^(-t/RC)
            return u0 * np.exp(-t / rc)**2
        
        # Create initial graphs
        qt_graph_initial = qt_axes.get_graph(
            lambda t: qt_discharge_function(t, initial_r, initial_c),
            x_range=[0, 5],
            color=vibrant_red,
            stroke_width=3
        )
        qt_graph_initial.fix_in_frame()
        
        vt_graph_initial = vt_axes.get_graph(
            lambda t: vt_discharge_function(t, initial_r, initial_c),
            x_range=[0, 5],
            color=TEAL,
            stroke_width=3
        )
        vt_graph_initial.fix_in_frame()
        
        it_graph_initial = it_axes.get_graph(
            lambda t: it_discharge_function(t, initial_r, initial_c),
            x_range=[0, 5],
            color=RED_A,
            stroke_width=3
        )
        it_graph_initial.fix_in_frame()
        
        ut_graph_initial = ut_axes.get_graph(
            lambda t: ut_discharge_function(t, initial_r, initial_c),
            x_range=[0, 5],
            color=YELLOW,
            stroke_width=3
        )
        ut_graph_initial.fix_in_frame()
        
        # Equations above each graph (discharging versions)
        q_eq = Tex(r"Q(t) = Q_0 e^{-\frac{t}{\tau}}", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q_eq.fix_in_frame()
        q_eq[1].set_color(vibrant_red)
        q_eq[3].set_color(vibrant_red)
        # q_eq[0:2].set_color(vibrant_red)  # Q(t)
        # q_eq[2].set_color(PURPLE_A)  # t
        # q_eq[5:7].set_color(vibrant_red)  # Q_0
        # q_eq[9].set_color(PURPLE_A)  # t
        q_eq.next_to(qt_axes, UP, buff=0.1)
        
        v_eq = Tex(r"V(t) = V_0 e^{-\frac{t}{\tau}}", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v_eq.fix_in_frame()
        v_eq[1].set_color(TEAL)
        v_eq[3].set_color(TEAL)
        # v_eq[0:2].set_color(TEAL)  # V(t)
        # v_eq[2].set_color(PURPLE_A)  # t
        # v_eq[5:7].set_color(TEAL)  # V_0
        # v_eq[9].set_color(PURPLE_A)  # t
        v_eq.next_to(vt_axes, UP, buff=0.1)
        
        i_eq = Tex(r"|I(t)| = |-I_0| e^{-\frac{t}{\tau}}", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        i_eq.fix_in_frame()
        i_eq[1].set_color(RED_A)
        i_eq[3].set_color(RED_A)
        # i_eq[1:3].set_color(RED_A)  # I(t)
        # i_eq[3].set_color(PURPLE_A)  # t
        # i_eq[6:9].set_color(RED_A)  # -I_0
        # i_eq[11].set_color(PURPLE_A)  # t
        i_eq.next_to(it_axes, UP, buff=0.1)
        
        u_eq = Tex(r"U(t) = U_0 e^{-\frac{t}{\tau}}", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        u_eq.fix_in_frame()
        u_eq[1].set_color(YELLOW)
        u_eq[3].set_color(YELLOW)
        # u_eq[0:2].set_color(YELLOW)  # U(t)
        # u_eq[2].set_color(PURPLE_A)  # t
        # u_eq[5:7].set_color(YELLOW)  # U_0
        # u_eq[9].set_color(PURPLE_A)  # t
        u_eq.next_to(ut_axes, UP, buff=0.1)
        
        # Animate in graphs and equations
        self.play(
            DrawBorderThenFill(qt_axes),
            DrawBorderThenFill(vt_axes),
            DrawBorderThenFill(it_axes),
            DrawBorderThenFill(ut_axes),
            DrawBorderThenFill(qt_graph_initial),
            DrawBorderThenFill(vt_graph_initial),
            DrawBorderThenFill(it_graph_initial),
            DrawBorderThenFill(ut_graph_initial),
            FadeInByLetter(q_eq),
            FadeInByLetter(v_eq),
            FadeInByLetter(i_eq),
            FadeInByLetter(u_eq),
            run_time=2.0
        )  # ⏱️ t = 0:01.50
        # self.wait(0.5)
        
        # Create maximum value measurelines and labels for each graph
        # These will be updated with R and C
        def create_q0_measureline(r_val, c_val):
            q0 = c_val * v0_value
            max_q_point = qt_axes.coords_to_point(5.0, q0)
            y_axis_start = qt_axes.coords_to_point(0, q0)
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_q_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("Q_0", font_size=22, color=WHITE,
                t2c ={
                "V": TEAL,
                "V_0": TEAL,
                "R": PURPLE,
                "C": BLUE_B,
                "t": PURPLE_A,
                "s": PURPLE_A,
                "Q": vibrant_red,
                "Q_0": vibrant_red,
                r"\tau": GREEN,
                "I": RED_A,
                "I_0": RED_A,
                "U": YELLOW,
                "U_0": YELLOW,
                })
            label.fix_in_frame()
            # label[0:2].set_color(vibrant_red)
            label.next_to(dashed_line, LEFT, buff=0.15)
            return dashed_line, label, q0
        
        def create_v0_measureline(r_val, c_val):
            max_v_point = vt_axes.coords_to_point(5.0, v0_value)
            y_axis_start = vt_axes.coords_to_point(0, v0_value)
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_v_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("V_0", font_size=22, color=WHITE,
                t2c ={
                "V": TEAL,
                "V_0": TEAL,
                "R": PURPLE,
                "C": BLUE_B,
                "t": PURPLE_A,
                "s": PURPLE_A,
                "Q": vibrant_red,
                "Q_0": vibrant_red,
                r"\tau": GREEN,
                "I": RED_A,
                "I_0": RED_A,
                "U": YELLOW,
                "U_0": YELLOW,
                })
            label.fix_in_frame()
            # label[0:2].set_color(TEAL)
            label.next_to(dashed_line, LEFT, buff=0.15)
            return dashed_line, label
        
        def create_i0_measureline(r_val, c_val):
            i0 = v0_value / r_val
            max_i_point = it_axes.coords_to_point(5.0, i0)
            y_axis_start = it_axes.coords_to_point(0, i0)
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_i_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("|-I_0|", font_size=22, color=WHITE,
                t2c ={
                "V": TEAL,
                "V_0": TEAL,
                "R": PURPLE,
                "C": BLUE_B,
                "t": PURPLE_A,
                "s": PURPLE_A,
                "Q": vibrant_red,
                "Q_0": vibrant_red,
                r"\tau": GREEN,
                "I": RED_A,
                "I_0": RED_A,
                "U": YELLOW,
                "U_0": YELLOW,
                })
            label.fix_in_frame()
            # label[2:5].set_color(RED_A)  # -I_0
            label.next_to(dashed_line, LEFT, buff=0.15)
            return dashed_line, label, i0
        
        def create_u0_measureline(r_val, c_val):
            q0 = c_val * v0_value
            u0 = 0.6*0.5 * q0 * v0_value
            max_u_point = ut_axes.coords_to_point(5.0, u0)
            y_axis_start = ut_axes.coords_to_point(0, u0)
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_u_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("U_0", font_size=22, color=WHITE,
                t2c ={
                "V": TEAL,
                "V_0": TEAL,
                "R": PURPLE,
                "C": BLUE_B,
                "t": PURPLE_A,
                "s": PURPLE_A,
                "Q": vibrant_red,
                "Q_0": vibrant_red,
                r"\tau": GREEN,
                "I": RED_A,
                "I_0": RED_A,
                "U": YELLOW,
                "U_0": YELLOW,
                })
            label.fix_in_frame()
            # label[0:2].set_color(YELLOW)
            label.next_to(dashed_line, LEFT, buff=0.15)
            return dashed_line, label, u0
        
        # Create initial measurelines
        q0_dashed, q0_label, q0_val = create_q0_measureline(initial_r, initial_c)
        v0_dashed, v0_label = create_v0_measureline(initial_r, initial_c)
        i0_dashed, i0_label, i0_val = create_i0_measureline(initial_r, initial_c)
        u0_dashed, u0_label, u0_val = create_u0_measureline(initial_r, initial_c)
        
        self.play(
            DrawBorderThenFill(q0_dashed),
            FadeInByLetter(q0_label),
            DrawBorderThenFill(v0_dashed),
            FadeInByLetter(v0_label),
            DrawBorderThenFill(i0_dashed),
            FadeInByLetter(i0_label),
            DrawBorderThenFill(u0_dashed),
            FadeInByLetter(u0_label),
            run_time=1
        )  # ⏱️ t = 0:03.50
        self.wait(1.0)  # ⏱️ t = 0:04.50
        
        # Write R = ... (updater) below "Discharging" title
        r_label_pos = discharging_title.get_center() + np.array([0, -0.6, 0])
        r_updater = always_redraw(lambda: TexText(
            f"$R = {r_tracker.get_value():.2f}$ $\Omega$",
            font_size=32,
            color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            }
        ).move_to(r_label_pos))
        r_updater.fix_in_frame()
        # r_updater[0].set_color(PURPLE)  # R
        
        r_updater_initial = r_updater.copy()
        # self.play(, run_time=1.0)
        # self.wait(0.5)
        
        # Write C = ... (updater) below R
        c_label_pos = r_updater_initial.get_center() + np.array([0, -0.5, 0])
        c_updater = always_redraw(lambda: TexText(
            f"$C = {c_tracker.get_value():.2f}$ F",
            font_size=32,
            color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            }
        ).move_to(c_label_pos))
        c_updater.fix_in_frame()
        # c_updater[0].set_color(BLUE_B)  # C
        
        c_updater_initial = c_updater.copy()
        self.play(FadeInByLetter(r_updater_initial),FadeInByLetter(c_updater_initial), run_time=1.0)  # ⏱️ t = 0:05.50
        self.wait(0.5)  # ⏱️ t = 0:06.50
        
        # Replace updaters with live versions
        self.add(r_updater, c_updater)
        self.remove(r_updater_initial, c_updater_initial)
        self.wait(0.5)  # ⏱️ t = 0:07.00
        
        # Create updating graphs
        def create_updating_qt_graph():
            return qt_axes.get_graph(
                lambda t: qt_discharge_function(t, r_tracker.get_value(), c_tracker.get_value()),
                x_range=[0, 5],
                color=vibrant_red,
                stroke_width=3
            ).fix_in_frame()
        
        def create_updating_vt_graph():
            return vt_axes.get_graph(
                lambda t: vt_discharge_function(t, r_tracker.get_value(), c_tracker.get_value()),
                x_range=[0, 5],
                color=TEAL,
                stroke_width=3
            ).fix_in_frame()
        
        def create_updating_it_graph():
            return it_axes.get_graph(
                lambda t: it_discharge_function(t, r_tracker.get_value(), c_tracker.get_value()),
                x_range=[0, 5],
                color=RED_A,
                stroke_width=3
            ).fix_in_frame()
        
        def create_updating_ut_graph():
            return ut_axes.get_graph(
                lambda t: ut_discharge_function(t, r_tracker.get_value(), c_tracker.get_value()),
                x_range=[0, 5],
                color=YELLOW,
                stroke_width=3
            ).fix_in_frame()
        
        qt_graph_updater = always_redraw(create_updating_qt_graph)
        vt_graph_updater = always_redraw(create_updating_vt_graph)
        it_graph_updater = always_redraw(create_updating_it_graph)
        ut_graph_updater = always_redraw(create_updating_ut_graph)
        
        # Create updating measurelines
        def create_updating_q0_measureline():
            q0 = c_tracker.get_value() * v0_value
            max_q_point = qt_axes.coords_to_point(5.0, q0)
            y_axis_start = qt_axes.coords_to_point(0, q0)
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_q_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("Q_0", font_size=22, color=WHITE,
                t2c ={
                "V": TEAL,
                "V_0": TEAL,
                "R": PURPLE,
                "C": BLUE_B,
                "t": PURPLE_A,
                "s": PURPLE_A,
                "Q": vibrant_red,
                "Q_0": vibrant_red,
                r"\tau": GREEN,
                "I": RED_A,
                "I_0": RED_A,
                "U": YELLOW,
                "U_0": YELLOW,
                })
            label.fix_in_frame()
            # label[0:2].set_color(vibrant_red)
            label.next_to(dashed_line, LEFT, buff=0.15)
            return VGroup(dashed_line, label)
        
        def create_updating_v0_measureline():
            max_v_point = vt_axes.coords_to_point(5.0, v0_value)
            y_axis_start = vt_axes.coords_to_point(0, v0_value)
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_v_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("V_0", font_size=22, color=WHITE,
                t2c ={
                "V": TEAL,
                "V_0": TEAL,
                "R": PURPLE,
                "C": BLUE_B,
                "t": PURPLE_A,
                "s": PURPLE_A,
                "Q": vibrant_red,
                "Q_0": vibrant_red,
                r"\tau": GREEN,
                "I": RED_A,
                "I_0": RED_A,
                "U": YELLOW,
                "U_0": YELLOW,
                })
            label.fix_in_frame()
            # label[0:2].set_color(TEAL)
            label.next_to(dashed_line, LEFT, buff=0.15)
            return VGroup(dashed_line, label)
        
        def create_updating_i0_measureline():
            i0 = v0_value / r_tracker.get_value()
            max_i_point = it_axes.coords_to_point(5.0, i0)
            y_axis_start = it_axes.coords_to_point(0, i0)
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_i_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("|-I_0|", font_size=22, color=WHITE,
                t2c ={
                "V": TEAL,
                "V_0": TEAL,
                "R": PURPLE,
                "C": BLUE_B,
                "t": PURPLE_A,
                "s": PURPLE_A,
                "Q": vibrant_red,
                "Q_0": vibrant_red,
                r"\tau": GREEN,
                "I": RED_A,
                "I_0": RED_A,
                "U": YELLOW,
                "U_0": YELLOW,
                })
            label.fix_in_frame()
            # label[2:5].set_color(RED_A)
            label.next_to(dashed_line, LEFT, buff=0.15)
            return VGroup(dashed_line, label)
        
        def create_updating_u0_measureline():
            q0 = c_tracker.get_value() * v0_value
            u0 = 0.6*0.5 * q0 * v0_value
            max_u_point = ut_axes.coords_to_point(5.0, u0)
            y_axis_start = ut_axes.coords_to_point(0, u0)
            dashed_line = DashedLine(
                start=y_axis_start,
                end=max_u_point,
                stroke_color=WHITE,
                stroke_width=2,
                dash_length=0.1
            )
            dashed_line.fix_in_frame()
            label = Tex("U_0", font_size=22, color=WHITE,
                t2c ={
                "V": TEAL,
                "V_0": TEAL,
                "R": PURPLE,
                "C": BLUE_B,
                "t": PURPLE_A,
                "s": PURPLE_A,
                "Q": vibrant_red,
                "Q_0": vibrant_red,
                r"\tau": GREEN,
                "I": RED_A,
                "I_0": RED_A,
                "U": YELLOW,
                "U_0": YELLOW,
                })
            label.fix_in_frame()
            # label[0:2].set_color(YELLOW)
            label.next_to(dashed_line, LEFT, buff=0.15)
            return VGroup(dashed_line, label)
        
        q0_measureline_updater = always_redraw(create_updating_q0_measureline)
        v0_measureline_updater = always_redraw(create_updating_v0_measureline)
        i0_measureline_updater = always_redraw(create_updating_i0_measureline)
        u0_measureline_updater = always_redraw(create_updating_u0_measureline)
        
        # Replace static graphs and measurelines with updating versions
        graphs_to_remove = [qt_graph_initial, vt_graph_initial, it_graph_initial, ut_graph_initial]
        measurelines_to_remove = [q0_dashed, q0_label, v0_dashed, v0_label, i0_dashed, i0_label, u0_dashed, u0_label]
        
        self.remove(*graphs_to_remove, *measurelines_to_remove)
        self.add(
            qt_graph_updater, vt_graph_updater, it_graph_updater, ut_graph_updater,
            q0_measureline_updater, v0_measureline_updater, i0_measureline_updater, u0_measureline_updater
        )
        # self.wait(0.5)
        
        # FlashAround R = ... mobject, then iterate it increasing
        self.play(FlashAround(r_updater, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 0:07.50
        self.wait(0.5)  # ⏱️ t = 0:08.50
        
        # Increase R
        self.play(
            r_tracker.animate.set_value(2.0),
            run_time=3.0
        )  # ⏱️ t = 0:09.00
        self.wait(1.0)  # ⏱️ t = 0:12.00
        
        # Decrease R back
        self.play(
            r_tracker.animate.set_value(initial_r),
            run_time=3.0
        )  # ⏱️ t = 0:13.00
        self.wait(1.0)  # ⏱️ t = 0:16.00
        
        # FlashAround C = ... mobject, then iterate it increasing
        self.play(FlashAround(c_updater, color=YELLOW, stroke_width=5, run_time=1.0))  # ⏱️ t = 0:17.00
        # self.wait(0.5)
        
        # Increase C
        self.play(
            c_tracker.animate.set_value(2.0),
            run_time=3.0
        )  # ⏱️ t = 0:18.00
        self.wait(1.0)  # ⏱️ t = 0:21.00
        
        # Decrease C back
        self.play(
            c_tracker.animate.set_value(initial_c),
            run_time=3.0
        )  # ⏱️ t = 0:22.00
        # self.wait(1.0)
        
        # Animate out everything on screen
        # Create final copies of updating mobjects
        r_updater_final = r_updater.copy()
        c_updater_final = c_updater.copy()
        
        # Remove live updaters and add final copies
        self.remove(r_updater, c_updater)
        self.remove(qt_graph_updater, vt_graph_updater, it_graph_updater, ut_graph_updater)
        self.remove(q0_measureline_updater, v0_measureline_updater, i0_measureline_updater, u0_measureline_updater)
        
        # Create final static versions
        final_qt_graph = qt_axes.get_graph(
            lambda t: qt_discharge_function(t, r_tracker.get_value(), c_tracker.get_value()),
            x_range=[0, 5],
            color=vibrant_red,
            stroke_width=3
        )
        final_qt_graph.fix_in_frame()
        
        final_vt_graph = vt_axes.get_graph(
            lambda t: vt_discharge_function(t, r_tracker.get_value(), c_tracker.get_value()),
            x_range=[0, 5],
            color=TEAL,
            stroke_width=3
        )
        final_vt_graph.fix_in_frame()
        
        final_it_graph = it_axes.get_graph(
            lambda t: it_discharge_function(t, r_tracker.get_value(), c_tracker.get_value()),
            x_range=[0, 5],
            color=RED_A,
            stroke_width=3
        )
        final_it_graph.fix_in_frame()
        
        final_ut_graph = ut_axes.get_graph(
            lambda t: ut_discharge_function(t, r_tracker.get_value(), c_tracker.get_value()),
            x_range=[0, 5],
            color=YELLOW,
            stroke_width=3
        )
        final_ut_graph.fix_in_frame()
        
        final_q0_ml, final_q0_lbl, _ = create_q0_measureline(r_tracker.get_value(), c_tracker.get_value())
        final_v0_ml, final_v0_lbl = create_v0_measureline(r_tracker.get_value(), c_tracker.get_value())
        final_i0_ml, final_i0_lbl, _ = create_i0_measureline(r_tracker.get_value(), c_tracker.get_value())
        final_u0_ml, final_u0_lbl, _ = create_u0_measureline(r_tracker.get_value(), c_tracker.get_value())
        
        self.add(
            r_updater_final, c_updater_final,
            final_qt_graph, final_vt_graph, final_it_graph, final_ut_graph,
            final_q0_ml, final_q0_lbl, final_v0_ml, final_v0_lbl,
            final_i0_ml, final_i0_lbl, final_u0_ml, final_u0_lbl
        )
        
        # Animate out everything
        all_mobjects = VGroup(
            discharging_title,
            qt_axes, vt_axes, it_axes, ut_axes,
            q_eq, v_eq, i_eq, u_eq,
            final_qt_graph, final_vt_graph, final_it_graph, final_ut_graph,
            final_q0_ml, final_q0_lbl, final_v0_ml, final_v0_lbl,
            final_i0_ml, final_i0_lbl, final_u0_ml, final_u0_lbl,
            r_updater_final, c_updater_final
        )
        
        self.play(FadeOut(all_mobjects), run_time=1.0)  # ⏱️ t = 0:25.00
        self.wait(0.5)  # ⏱️ t = 0:26.00



class RC7(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        self.camera.frame.set_focal_distance(100)
        self.add_sound(sound_file = '/Users/ncdv24/Documents/Other/Cognition_Cascade/manim/Physics_App/Electricity/Lecture_11_RC/audio/Lecture_11_RC_7.mp3')

        # Color definitions
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        
        # ========== LEFT SIDE: CHARGING AND DISCHARGING EQUATIONS ==========
        
        # Subheading "Charging"
        charging_subheading = TexText("Charging", font_size=40, color=WHITE)
        charging_subheading.fix_in_frame()
        charging_subheading.move_to(np.array([-5.5, 3.25, 0]))
        self.play(FadeInByLetter(charging_subheading), run_time=1.0)  # ⏱️ t = 0:00.00
        self.wait(0.5)  # ⏱️ t = 0:01.00
        
        # Charging equations
        q_charging_eq = Tex(r"Q(t) = Q_0 \left(1 - e^{-\frac{t}{RC}}\right)", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q_charging_eq.fix_in_frame()
        q_charging_eq[1].set_color(vibrant_red)
        q_charging_eq[3].set_color(vibrant_red)
        # try:
        #     q_charging_eq.set_color_by_tex("Q", vibrant_red)
        #     q_charging_eq.set_color_by_tex("t", PURPLE_A)
        #     q_charging_eq.set_color_by_tex("Q_0", vibrant_red)
        #     q_charging_eq.set_color_by_tex("RC", GREEN)
        # except:
        #     pass
        q_charging_eq.next_to(charging_subheading, DOWN, buff=0.2)
        q_charging_eq.align_to(charging_subheading, LEFT)
        
        v_charging_eq = Tex(r"V(t) = V_0 \left(1 - e^{-\frac{t}{RC}}\right)", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v_charging_eq.fix_in_frame()
        v_charging_eq[1].set_color(TEAL)
        v_charging_eq[3].set_color(TEAL)
        # try:
        #     v_charging_eq.set_color_by_tex("V", TEAL)
        #     v_charging_eq.set_color_by_tex("t", PURPLE_A)
        #     v_charging_eq.set_color_by_tex("V_0", TEAL)
        #     v_charging_eq.set_color_by_tex("RC", GREEN)
        # except:
        #     pass
        v_charging_eq.next_to(q_charging_eq, DOWN, buff=0.2)
        v_charging_eq.align_to(charging_subheading, LEFT)
        
        i_charging_eq = Tex(r"I(t) = I_0 e^{-\frac{t}{RC}}", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        i_charging_eq.fix_in_frame()
        i_charging_eq[1].set_color(RED_A)
        i_charging_eq[3].set_color(RED_A)
        # try:
        #     i_charging_eq.set_color_by_tex("I", RED_A)
        #     i_charging_eq.set_color_by_tex("t", PURPLE_A)
        #     i_charging_eq.set_color_by_tex("I_0", RED_A)
        #     i_charging_eq.set_color_by_tex("RC", GREEN)
        # except:
        #     pass
        i_charging_eq.next_to(v_charging_eq, DOWN, buff=0.2)
        i_charging_eq.align_to(charging_subheading, LEFT)
        
        u_charging_eq = Tex(r"U(t) = U_0 \left(1 - e^{-\frac{t}{RC}}\right)^2", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        u_charging_eq.fix_in_frame()
        u_charging_eq[1].set_color(YELLOW)
        u_charging_eq[3].set_color(YELLOW)
        # try:
        #     u_charging_eq.set_color_by_tex("U", YELLOW)
        #     u_charging_eq.set_color_by_tex("t", PURPLE_A)
        #     u_charging_eq.set_color_by_tex("U_0", YELLOW)
        #     u_charging_eq.set_color_by_tex("RC", GREEN)
        # except:
        #     pass
        u_charging_eq.next_to(i_charging_eq, DOWN, buff=0.2)
        u_charging_eq.align_to(charging_subheading, LEFT)
        
        self.play(
            FadeInByLetter(q_charging_eq),
            FadeInByLetter(v_charging_eq),
            FadeInByLetter(i_charging_eq),
            FadeInByLetter(u_charging_eq),
            run_time=2.0
        )  # ⏱️ t = 0:01.50
        self.wait(0.5)  # ⏱️ t = 0:03.50
        
        # Subheading "Discharging"
        discharging_subheading = TexText("Discharging", font_size=40, color=WHITE)
        discharging_subheading.fix_in_frame()
        discharging_subheading.next_to(u_charging_eq, DOWN, buff=0.3)
        discharging_subheading.align_to(charging_subheading, LEFT)
        self.play(FadeInByLetter(discharging_subheading), run_time=1.0)  # ⏱️ t = 0:04.00
        self.wait(0.5)  # ⏱️ t = 0:05.00
        
        # Discharging equations
        q_discharging_eq = Tex(r"Q(t) = Q_0 e^{-\frac{t}{RC}}", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        q_discharging_eq[1].set_color(vibrant_red)
        q_discharging_eq[3].set_color(vibrant_red)
        q_discharging_eq.fix_in_frame()
        # try:
        #     q_discharging_eq.set_color_by_tex("Q", vibrant_red)
        #     q_discharging_eq.set_color_by_tex("t", PURPLE_A)
        #     q_discharging_eq.set_color_by_tex("Q_0", vibrant_red)
        #     q_discharging_eq.set_color_by_tex("RC", GREEN)
        # except:
        #     pass
        q_discharging_eq.next_to(discharging_subheading, DOWN, buff=0.2)
        q_discharging_eq.align_to(charging_subheading, LEFT)
        
        v_discharging_eq = Tex(r"V(t) = V_0 e^{-\frac{t}{RC}}", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v_discharging_eq[1].set_color(TEAL)
        v_discharging_eq[3].set_color(TEAL)
        v_discharging_eq.fix_in_frame()
        # try:
        #     v_discharging_eq.set_color_by_tex("V", TEAL)
        #     v_discharging_eq.set_color_by_tex("t", PURPLE_A)
        #     v_discharging_eq.set_color_by_tex("V_0", TEAL)
        #     v_discharging_eq.set_color_by_tex("RC", GREEN)
        # except:
        #     pass
        v_discharging_eq.next_to(q_discharging_eq, DOWN, buff=0.2)
        v_discharging_eq.align_to(charging_subheading, LEFT)
        
        i_discharging_eq = Tex(r"I(t) = -I_0 e^{-\frac{t}{RC}}", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        i_discharging_eq.fix_in_frame()
        i_discharging_eq[1].set_color(RED_A)
        i_discharging_eq[3].set_color(RED_A)
        # try:
        #     i_discharging_eq.set_color_by_tex("I", RED_A)
        #     i_discharging_eq.set_color_by_tex("t", PURPLE_A)
        #     i_discharging_eq.set_color_by_tex("I_0", RED_A)
        #     i_discharging_eq.set_color_by_tex("RC", GREEN)
        # except:
        #     pass
        i_discharging_eq.next_to(v_discharging_eq, DOWN, buff=0.2)
        i_discharging_eq.align_to(charging_subheading, LEFT)
        
        u_discharging_eq = Tex(r"U(t) = U_0 (e^{-\frac{t}{RC}})^2", font_size=32, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        u_discharging_eq[1].set_color(YELLOW)
        u_discharging_eq[3].set_color(YELLOW)
        u_discharging_eq.fix_in_frame()
        # try:
        #     u_discharging_eq.set_color_by_tex("U", YELLOW)
        #     u_discharging_eq.set_color_by_tex("t", PURPLE_A)
        #     u_discharging_eq.set_color_by_tex("U_0", YELLOW)
        #     u_discharging_eq.set_color_by_tex("RC", GREEN)
        # except:
        #     pass
        u_discharging_eq.next_to(i_discharging_eq, DOWN, buff=0.2)
        u_discharging_eq.align_to(charging_subheading, LEFT)
        
        self.play(
            FadeInByLetter(q_discharging_eq),
            FadeInByLetter(v_discharging_eq),
            FadeInByLetter(i_discharging_eq),
            FadeInByLetter(u_discharging_eq),
            run_time=2.0
        )  # ⏱️ t = 0:05.50
        self.wait(1.0)  # ⏱️ t = 0:07.50
        
        # FlashAround RC in all 8 equations
        all_equations = [
            q_charging_eq, v_charging_eq, i_charging_eq, u_charging_eq,
            q_discharging_eq, v_discharging_eq, i_discharging_eq, u_discharging_eq
        ]
        
        # Find RC in each equation and flash around them
        rc_flash_animations = []
        for eq in all_equations:
            # Try to find RC in the equation
            try:
                # RC typically appears as a substring, we'll flash around the whole equation
                # or try to find the specific part
                rc_flash_animations.append(FlashAround(eq, color=YELLOW, stroke_width=3, run_time=0.3))
            except:
                pass
        
        # Flash around all equations simultaneously
        self.wait(1.5)  # ⏱️ t = 0:08.50
        self.play(*rc_flash_animations, run_time=1.5)  # ⏱️ t = 0:10.00
        self.wait(0.5)  # ⏱️ t = 0:11.50
        
        # Write τ = RC in larger font below last discharging equation
        tau_equals_rc = Tex(r"\tau = RC", font_size=48, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        tau_equals_rc.fix_in_frame()
        # try:
        #     tau_equals_rc.set_color_by_tex("\\tau", GREEN)
        #     tau_equals_rc.set_color_by_tex("R", PURPLE)
        #     tau_equals_rc.set_color_by_tex("C", BLUE_B)
        # except:
        #     pass
        tau_equals_rc.next_to(u_discharging_eq, DOWN, buff=0.3)
        # tau_equals_rc.align_to(charging_subheading, LEFT)
        self.play(FadeInByLetter(tau_equals_rc), run_time=1.0)  # ⏱️ t = 0:12.00
        self.wait(0.5)  # ⏱️ t = 0:13.00
        
        # Write "time to charge depends on this only" below τ = RC
        time_depends_text = TexText(r"$\Rightarrow$ time to charge \\ depends on this only", font_size=28, color=WHITE)
        time_depends_text.fix_in_frame()
        time_depends_text.next_to(tau_equals_rc, RIGHT, buff=0.5)
        # time_depends_text.align_to(charging_subheading, LEFT)
        self.play(FadeInByLetter(time_depends_text), run_time=1.5)  # ⏱️ t = 0:13.50
        self.wait(2.5)  # ⏱️ t = 0:15.00
        self.play(FlashAround(tau_equals_rc[2]))  # ⏱️ t = 0:17.50
        self.play(FlashAround(tau_equals_rc[3]))  # ⏱️ t = 0:18.50
        self.wait(1.5)  # ⏱️ t = 0:19.50
        # self.play(FlashAround(tau_equals_rc[0]))
        
        # FlashAround RC in τ = RC equation and simultaneously in all 8 equations
        # Create flash animations for all equations plus tau_equals_rc
        all_flash_animations = []
        for eq in all_equations:
            all_flash_animations.append(FlashAround(eq, color=YELLOW, stroke_width=3, run_time=0.3))
        all_flash_animations.append(FlashAround(tau_equals_rc, color=YELLOW, stroke_width=5, run_time=1.5))
        
        self.play(*all_flash_animations, run_time=1.5)  # ⏱️ t = 0:21.00
        self.wait(3.0)  # ⏱️ t = 0:22.50
        self.play(FlashAround(q_charging_eq[10:16]),
            FlashAround(v_charging_eq[10:16]),
            FlashAround(i_charging_eq[7:13]),
            FlashAround(u_charging_eq[10:16]),
            FlashAround(q_discharging_eq[7:13]),
            FlashAround(v_discharging_eq[7:13]),
            FlashAround(i_discharging_eq[8:14]),
            FlashAround(u_discharging_eq[8:14]),run_time=2
        )  # ⏱️ t = 0:25.50
        self.wait(4.5)  # ⏱️ t = 0:27.50
        # ========== RIGHT SIDE: LECTURE REFERENCES AND VOLTAGE GRAPHS ==========
        
        # Write "Lecture 9: Capacitance"
        lecture9_text = TexText("Lecture 9: Capacitance", font_size=40, color=WHITE)
        lecture9_text.fix_in_frame()
        lecture9_text.move_to(np.array([3, 3.0, 0]))
        self.play(FadeInByLetter(lecture9_text), run_time=1.0)  # ⏱️ t = 0:32.00
        # self.wait(0.3)
        
        # Write "Lecture 10: Capacitor Energy" below
        lecture10_text = TexText("Lecture 10: Capacitor Energy", font_size=40, color=WHITE)
        lecture10_text.fix_in_frame()
        lecture10_text.next_to(lecture9_text, DOWN, buff=0.4)
        # lecture10_text.align_to(lecture9_text, LEFT)
        self.play(FadeInByLetter(lecture10_text), run_time=1.0)  # ⏱️ t = 0:33.00
        # self.wait(0.3)
        
        # Write "This lecture: Charging and discharging an RC circuit"
        this_lecture_text = TexText(r"This lecture: Capacitor charging \\ and discharging", font_size=40, color=WHITE)
        this_lecture_text.fix_in_frame()
        this_lecture_text.next_to(lecture10_text, DOWN, buff=0.4)
        # this_lecture_text.align_to(lecture9_text, LEFT)
        self.play(FadeInByLetter(this_lecture_text), run_time=1)  # ⏱️ t = 0:34.00
        self.wait(10.0)  # ⏱️ t = 0:35.00
        
        # Fade in "Battery Voltage (DC):"
        dc_title = TexText(r"\underline{Battery Voltage (DC):}", font_size=32, color=WHITE).set_color(TEAL)
        dc_title.fix_in_frame()
        dc_title.next_to(this_lecture_text, DOWN, buff=0.6)
        # dc_title.align_to(lecture9_text, LEFT)
        self.play(FadeInByLetter(dc_title), run_time=1.0)  # ⏱️ t = 0:45.00
        # self.wait(0.5)
        
        # Draw graph of V vs t with V = V_0 (straight horizontal line)
        graph_origin = dc_title.get_center() + np.array([0, -2, 0])
        graph_width = 5  # Made bigger
        graph_height = 3.5  # Made bigger
        
        voltage_axes = Axes(
            x_range=[0, 5, 5],
            y_range=[0, 3.5, 3.5],
            width=graph_width,
            height=graph_height,
            x_axis_config={"include_tip": True, "include_numbers": False},
            y_axis_config={"include_tip": True, "include_numbers": False},
        )
        voltage_axes.fix_in_frame()
        voltage_axes.move_to(graph_origin)
        
        # Axis labels
        t_label = Tex("t", font_size=24, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        t_label.fix_in_frame()
        t_label.next_to(voltage_axes.get_x_axis().get_end(), DOWN, buff=0.2)
        
        v_label = Tex("V", font_size=24, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v_label.fix_in_frame()
        v_label.next_to(voltage_axes.get_y_axis().get_end(), LEFT, buff=0.2)
        
        # DC voltage: V = V_0 (constant horizontal line)
        v0_value = 3.0
        dc_voltage_graph = voltage_axes.get_graph(
            lambda t: v0_value,
            x_range=[0, 5],
            color=TEAL,
            stroke_width=3
        )
        dc_voltage_graph.fix_in_frame()
        
        # V_0 label on y-axis
        v0_label = Tex("V_0", font_size=20, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "s": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red,
            r"\tau": GREEN,
            "I": RED_A,
            "I_0": RED_A,
            "U": YELLOW,
            "U_0": YELLOW,
            })
        v0_label.fix_in_frame()
        v0_label.next_to(voltage_axes.coords_to_point(0, v0_value), LEFT, buff=0.2)
        
        self.play(
            DrawBorderThenFill(voltage_axes),
            FadeIn(t_label),
            FadeIn(v_label),
            DrawBorderThenFill(dc_voltage_graph),
            FadeIn(v0_label),
            run_time=1.5
        )  # ⏱️ t = 0:46.00
        self.wait(1.0)  # ⏱️ t = 0:47.50
        
        # Transform title to "Alternating Voltage (AC):" and redraw curve as sinusoid
        ac_title = TexText(r"Next time: \\ \underline{Alternating Voltage Source (AC):}", font_size=32, color=WHITE).set_color(TEAL)
        ac_title[0:9].set_color(WHITE)
        ac_title.fix_in_frame()
        ac_title.move_to(dc_title.get_center())
        
        # AC voltage: V = V_0 * sin(ωt) where ω = 2π/T, T = period
        # Use a period that fits nicely in the graph
        period = 2.0  # Period in time units
        omega = 2 * np.pi / period
        
        def ac_voltage_function(t):
            return v0_value * np.sin(omega * t)
        
        # Create AC voltage graph
        ac_voltage_graph = voltage_axes.get_graph(
            ac_voltage_function,
            x_range=[0, 5],
            color=TEAL,
            stroke_width=3
        )
        ac_voltage_graph.fix_in_frame()
        
        # Update y-axis range to show negative values for AC
        # Actually, let's keep it positive and shift the sinusoid
        def ac_voltage_shifted(t):
            # Shift so it oscillates around V_0/2, from 0 to V_0
            return v0_value / 2 + (v0_value / 2) * np.sin(omega * t)
        
        ac_voltage_graph_shifted = voltage_axes.get_graph(
            ac_voltage_shifted,
            x_range=[0, 5],
            color=TEAL,
            stroke_width=3
        )
        ac_voltage_graph_shifted.fix_in_frame()
        self.wait(6.5)  # ⏱️ t = 0:48.50
        self.play(
            FadeOut(v0_label),
            ReplacementTransform(dc_title, ac_title),
            ReplacementTransform(dc_voltage_graph, ac_voltage_graph_shifted),
            run_time=1.5
        )  # ⏱️ t = 0:55.00
        self.wait(0.5)  # ⏱️ t = 0:56.50
        
        # Animate the sinusoid moving along x direction and being constantly redrawn
        # Create a time tracker for the phase
        phase_tracker = ValueTracker(0.0)
        
        def create_oscillating_ac_graph():
            phase = phase_tracker.get_value()
            def ac_func(t):
                # Shift the phase to make it oscillate
                return v0_value / 2 + (v0_value / 2) * np.sin(omega * t + phase)
            return voltage_axes.get_graph(
                ac_func,
                x_range=[0, 5],
                color=TEAL,
                stroke_width=3
            ).fix_in_frame()
        
        oscillating_ac_graph = always_redraw(create_oscillating_ac_graph)
        
        # Replace static graph with oscillating one
        self.remove(ac_voltage_graph_shifted)
        self.add(oscillating_ac_graph)
        
        # Animate the phase increasing to create the oscillating effect
        self.play(
            phase_tracker.animate.set_value(-5 * np.pi),  # Two full cycles
            run_time=10.0,
            rate_func=linear
        )  # ⏱️ t = 0:57.00
        self.wait(1.5)  # ⏱️ t = 1:07.00
        
        # ========== FINAL FADEOUT ==========
        # Create final copy of oscillating AC graph for fadeout
        final_phase = phase_tracker.get_value()
        def final_ac_func(t):
            return v0_value / 2 + (v0_value / 2) * np.sin(omega * t + final_phase)
        
        final_ac_graph = voltage_axes.get_graph(
            final_ac_func,
            x_range=[0, 5],
            color=TEAL,
            stroke_width=3
        )
        final_ac_graph.fix_in_frame()
        
        # Remove live updater and add final copy
        self.remove(oscillating_ac_graph)
        self.add(final_ac_graph)
        
        # Animate out everything in the scene
        all_mobjects = VGroup(
            charging_subheading, discharging_subheading,
            q_charging_eq, v_charging_eq, i_charging_eq, u_charging_eq,
            q_discharging_eq, v_discharging_eq, i_discharging_eq, u_discharging_eq,
            tau_equals_rc, time_depends_text,
            lecture9_text, lecture10_text, this_lecture_text, ac_title,
            voltage_axes, t_label, v_label, final_ac_graph
        )
        
        self.play(FadeOut(all_mobjects), run_time=1.0)  # ⏱️ t = 1:08.50
        self.wait(0.5)  # ⏱️ t = 1:09.50




class RCThumbnail1(InteractiveScene):
    def construct(self):
        # Set up camera and lighting - view from upper right
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        # Reorient camera to view from upper right (theta=45, phi=45)
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 9.00)
        self.camera.frame.set_focal_distance(100)
        
        # Color definitions
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        metallic_silver = "#808080"
        
        # ========== CIRCUIT DIAGRAM ON LEFT ==========
        circuit_center = np.array([-3.5, 0, 0])
        wire_spacing = 2.0
        circuit_height = 2.5
        
        # Create battery (vertical, on left wire)
        battery_scale = 1.2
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
        battery.move_to(circuit_center + np.array([-wire_spacing, 0, 0]))
        battery.fix_in_frame()
        
        # Add + and - labels to battery
        plus_label = TexText("+", font_size=28).set_color(vibrant_red)
        plus_label.fix_in_frame()
        plus_label.move_to(circuit_center + np.array([-wire_spacing + 0.5, 0.4 * battery_scale, 0]))
        
        minus_label = TexText(r"$-$", font_size=28).set_color(vibrant_blue)
        minus_label.fix_in_frame()
        minus_label.move_to(circuit_center + np.array([-wire_spacing + 0.5, -0.4 * battery_scale, 0]))
        
        # Create resistor (vertical rectangle on right wire, above capacitor)
        resistor = Rectangle(
            width=0.4,
            height=1.0,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        )
        resistor.move_to(circuit_center + np.array([wire_spacing, 1.0, 0]))
        resistor.fix_in_frame()
        
        # Create capacitor symbol (two parallel horizontal lines)
        cap_y_pos = circuit_center[1] - 1.0
        cap_x_wire = circuit_center[0] + wire_spacing
        cap_line_length = 1.2
        cap_vertical_gap = 0.3
        cap_horizontal_gap = 0.4
        
        cap_line_top_left = Line(
            start=np.array([cap_x_wire + cap_horizontal_gap, cap_y_pos + cap_vertical_gap/2, 0]),
            end=np.array([cap_x_wire - cap_horizontal_gap, cap_y_pos + cap_vertical_gap/2, 0]),
            stroke_width=5,
            color=WHITE
        )
        cap_line_bottom_left = Line(
            start=np.array([cap_x_wire + cap_horizontal_gap, cap_y_pos - cap_vertical_gap/2, 0]),
            end=np.array([cap_x_wire - cap_horizontal_gap, cap_y_pos - cap_vertical_gap/2, 0]),
            stroke_width=5,
            color=WHITE
        )
        circuit_capacitor = VGroup(cap_line_top_left, cap_line_bottom_left)
        circuit_capacitor.fix_in_frame()
        
        # Create connecting wires
        wire_top_horizontal = Line(
            start=circuit_center + np.array([-wire_spacing, circuit_height, 0]),
            end=circuit_center + np.array([wire_spacing, circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_top_horizontal.fix_in_frame()
        
        wire_left_top = Line(
            start=circuit_center + np.array([-wire_spacing, circuit_height, 0]),
            end=circuit_center + np.array([-wire_spacing, 0.25 * battery_scale, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_left_top.fix_in_frame()
        
        wire_left_bottom = Line(
            start=circuit_center + np.array([-wire_spacing, -0.25 * battery_scale, 0]),
            end=circuit_center + np.array([-wire_spacing, -circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_left_bottom.fix_in_frame()
        
        resistor_top_y = circuit_center[1] + 1.0 + 0.5
        resistor_bottom_y = circuit_center[1] + 1.0 - 0.5
        cap_top_y = cap_y_pos + cap_vertical_gap/2
        cap_bottom_y = cap_y_pos - cap_vertical_gap/2
        
        wire_right_top = Line(
            start=circuit_center + np.array([wire_spacing, circuit_height, 0]),
            end=circuit_center + np.array([wire_spacing, resistor_top_y, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_top.fix_in_frame()
        
        wire_right_mid1 = Line(
            start=circuit_center + np.array([wire_spacing, resistor_bottom_y, 0]),
            end=circuit_center + np.array([wire_spacing, cap_top_y, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_mid1.fix_in_frame()
        
        wire_right_mid2 = Line(
            start=circuit_center + np.array([wire_spacing, cap_bottom_y, 0]),
            end=circuit_center + np.array([wire_spacing, -circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_mid2.fix_in_frame()
        
        wire_bottom_horizontal = Line(
            start=circuit_center + np.array([-wire_spacing, -circuit_height, 0]),
            end=circuit_center + np.array([wire_spacing, -circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_bottom_horizontal.fix_in_frame()
        
        # Create glow effect for circuit wires with red/blue colors (charged state)
        def create_glowing_wire(base_wire, glow_color):
            glow_layers = []
            glow_colors_list = [glow_color, glow_color]
            
            for i, glow_col in enumerate(glow_colors_list):
                glow_width = 12 + i * 8
                glow_opacity = 0.5 - i * 0.15
                
                glow_wire = Line(
                    start=base_wire.get_start(),
                    end=base_wire.get_end(),
                    stroke_width=glow_width,
                    color=glow_col,
                    stroke_opacity=glow_opacity
                )
                glow_wire.fix_in_frame()
                glow_wire.set_z_index(10 - i)
                glow_layers.append(glow_wire)
            
            base_wire.set_z_index(15)
            return VGroup(*glow_layers, base_wire)
        
        # Define upper and lower wires (charged state colors)
        upper_wires_list = [wire_left_top, wire_top_horizontal, wire_right_top, wire_right_mid1]
        lower_wires_list = [wire_right_mid2, wire_bottom_horizontal, wire_left_bottom]
        
        # Apply red glow to upper wires
        glowing_wires = VGroup()
        for wire in upper_wires_list:
            wire.set_color(vibrant_red)
            glowing_wire = create_glowing_wire(wire, vibrant_red)
            glowing_wires.add(glowing_wire)
        
        # Apply blue glow to lower wires
        for wire in lower_wires_list:
            wire.set_color(vibrant_blue)
            glowing_wire = create_glowing_wire(wire, vibrant_blue)
            glowing_wires.add(glowing_wire)
        
        # Set capacitor lines to charged state colors
        cap_line_top_left.set_color(vibrant_red)
        cap_line_bottom_left.set_color(vibrant_blue)
        
        # Make wires thicker
        all_wires = upper_wires_list + lower_wires_list
        for wire in all_wires:
            wire.set_stroke(width=8)
        
        # Make battery, resistor, and capacitor thicker and add glow
        for line in battery:
            line.set_stroke(width=6)
        resistor.set_stroke(width=6)
        for line in circuit_capacitor:
            line.set_stroke(width=8)
        
        # Add glow to battery
        def create_glowing_battery():
            glow_layers = []
            glow_colors = [YELLOW, WHITE]
            
            for i, glow_color in enumerate(glow_colors):
                glow_width = 10 + i * 6
                glow_opacity = 0.5 - i * 0.15
                
                for line in battery:
                    glow_line = Line(
                        start=line.get_start(),
                        end=line.get_end(),
                        stroke_width=glow_width,
                        color=glow_color,
                        stroke_opacity=glow_opacity
                    )
                    glow_line.fix_in_frame()
                    glow_line.set_z_index(10 - i)
                    glow_layers.append(glow_line)
            
            for line in battery:
                line.set_z_index(15)
            return VGroup(*glow_layers, battery)
        
        glowing_battery = create_glowing_battery()
        
        # Add glow to resistor
        def create_glowing_resistor():
            glow_layers = []
            glow_colors = [YELLOW, WHITE]
            
            for i, glow_color in enumerate(glow_colors):
                glow_width = 10 + i * 6
                glow_opacity = 0.5 - i * 0.15
                
                glow_resistor = Rectangle(
                    width=resistor.get_width() + 0.2,
                    height=resistor.get_height() + 0.2,
                    stroke_color=glow_color,
                    stroke_width=glow_width,
                    fill_opacity=0,
                    stroke_opacity=glow_opacity
                )
                glow_resistor.move_to(resistor.get_center())
                glow_resistor.fix_in_frame()
                glow_resistor.set_z_index(10 - i)
                glow_layers.append(glow_resistor)
            
            resistor.set_z_index(15)
            return VGroup(*glow_layers, resistor)
        
        glowing_resistor = create_glowing_resistor()
        
        # Add glow to capacitor
        def create_glowing_capacitor():
            glow_layers = []
            glow_colors = [YELLOW, WHITE]
            
            for i, glow_color in enumerate(glow_colors):
                glow_width = 12 + i * 8
                glow_opacity = 0.5 - i * 0.15
                
                for line in circuit_capacitor:
                    glow_line = Line(
                        start=line.get_start(),
                        end=line.get_end(),
                        stroke_width=glow_width,
                        color=glow_color,
                        stroke_opacity=glow_opacity
                    )
                    glow_line.fix_in_frame()
                    glow_line.set_z_index(10 - i)
                    glow_layers.append(glow_line)
            
            for line in circuit_capacitor:
                line.set_z_index(15)
            return VGroup(*glow_layers, circuit_capacitor)
        
        glowing_capacitor = create_glowing_capacitor()
        
        # ========== 3D CAPACITOR ON RIGHT ==========
        # Capacitor dimensions (wider, like thumbnails)
        plate_width = 4.5  # Made wider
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
        
        # Create 3D capacitor plates (viewed from upper right)
        capacitor_3d_center = np.array([3, 1.5, 0])
        
        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, vibrant_red)
        top_plate.move_to(capacitor_3d_center + np.array([0, plate_separation/2, 0]))
        
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, vibrant_blue)
        bottom_plate.move_to(capacitor_3d_center + np.array([0, -plate_separation/2, 0]))
        
        # Wire cylinders (shorter)
        wire_length = 0.5  # Made shorter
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
                
                start_point = capacitor_3d_center + np.array([x_offset, plate_separation / 2 - plate_thickness / 2, z_offset])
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
        
        # Scale up the capacitor and field lines (like thumbnails)
        scale_factor = 1.5
        capacitor_3d.scale(scale_factor, about_point=capacitor_3d_center)
        field_lines_3d.scale(scale_factor, about_point=capacitor_3d_center)
        
        # ========== TAU = RC TEXT BELOW CAPACITOR ==========
        # Create glowing tau equation
        # def create_glowing_tau_eq():
        base_font_size = 180  # Made slightly larger
        glow_layers = []
        glow_colors = [YELLOW, WHITE]
            
            # Create base equation
        tau_eq_base = Tex(r"\tau = RC", font_size=base_font_size, color=WHITE)
        tau_eq_base.fix_in_frame()
        tau_eq_base[0].set_color(GREEN)  # τ
        tau_eq_base[2].set_color(PURPLE)  # R
        tau_eq_base[3].set_color(BLUE_B)  # C
        tau_eq_base.move_to(np.array([3, -2.0, 0]))  # Shifted down slightly
            
            # # Create glow layers
            # for i, glow_color in enumerate(glow_colors):
            #     glow_font_size = base_font_size + (i + 1) * 8
            #     glow_opacity = 0.5 - i * 0.15
                
            #     glow_tau_eq = Tex(r"\tau = RC", font_size=glow_font_size, color=glow_color)
            #     glow_tau_eq.fix_in_frame()
            #     glow_tau_eq[0].set_color(GREEN)
            #     glow_tau_eq[2].set_color(PURPLE)
            #     glow_tau_eq[3].set_color(BLUE_B)
            #     glow_tau_eq.set_stroke(width=4 + i * 2, opacity=glow_opacity)
            #     glow_tau_eq.move_to(tau_eq_base.get_center())
            #     glow_tau_eq.set_z_index(10 - i)
            #     glow_layers.append(glow_tau_eq)
            
            # tau_eq_base.set_z_index(15)
            # return tau_eq_base # VGroup(*glow_layers, tau_eq_base)
        
        # glowing_tau_eq = create_glowing_tau_eq()
        
        # Draw everything
        self.add(
            glowing_battery,
            glowing_resistor,
            glowing_capacitor,
            glowing_wires,
            plus_label,
            minus_label,
            capacitor_3d,
            field_lines_3d,
            tau_eq_base
            # glowing_tau_eq,
        )  # ⏱️ t = 0:00.00
        
        self.wait(2)  # ⏱️ t = 0:02.00

class RCThumbnail2(InteractiveScene):
    def construct(self):
        # Set up camera and lighting - view from upper right (same as CEnergy.py Thumbnail1)
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        # Reorient camera to view from upper right (theta=45, phi=45)
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 9.00)
        self.camera.frame.set_focal_distance(100)
        
        # Color definitions (lighter colors for thumbnail)
        vibrant_red = "#FF6B7A"  # Lighter red
        vibrant_blue = "#4FC3F7"  # Lighter blue
        metallic_silver = "#808080"
        
        # ========== CIRCUIT DIAGRAM ON LEFT ==========
        # Scale factor for making circuit larger
        circuit_scale = 1.3
        circuit_center = np.array([-3.5, 0, 0])
        wire_spacing = 2.0 * circuit_scale
        circuit_height = 2.5 * circuit_scale
        
        # Create battery (vertical, on left wire)
        battery_scale = 1.5 * circuit_scale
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
        battery.move_to(circuit_center + np.array([-wire_spacing, 0, 0]))
        battery.fix_in_frame()
        
        # Add + and - labels to battery
        plus_label = TexText("+", font_size=28).set_color(vibrant_red)
        plus_label.fix_in_frame()
        plus_label.move_to(circuit_center + np.array([-wire_spacing + 0.5, 0.4 * battery_scale, 0]))
        
        minus_label = TexText(r"$-$", font_size=28).set_color(vibrant_blue)
        minus_label.fix_in_frame()
        minus_label.move_to(circuit_center + np.array([-wire_spacing + 0.5, -0.4 * battery_scale, 0]))
        
        # Create resistor (vertical rectangle on right wire, above capacitor)
        resistor = Rectangle(
            width=0.4,
            height=1.0,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        )
        resistor.move_to(circuit_center + np.array([wire_spacing, 1.0, 0])).scale(1.5)
        resistor.fix_in_frame()
        
        # Create capacitor symbol (two parallel horizontal lines)
        cap_y_pos = circuit_center[1] - 1.0
        cap_x_wire = circuit_center[0] + wire_spacing
        cap_line_length = 1.2
        cap_vertical_gap = 0.4
        cap_horizontal_gap = 0.4
        
        cap_line_top_left = Line(
            start=np.array([cap_x_wire + cap_horizontal_gap+0.2, cap_y_pos + cap_vertical_gap/2, 0]),
            end=np.array([cap_x_wire - cap_horizontal_gap-0.2, cap_y_pos + cap_vertical_gap/2, 0]),
            stroke_width=5,
            color=WHITE
        )
        cap_line_bottom_left = Line(
            start=np.array([cap_x_wire + cap_horizontal_gap+0.2, cap_y_pos - cap_vertical_gap/2, 0]),
            end=np.array([cap_x_wire - cap_horizontal_gap-0.2, cap_y_pos - cap_vertical_gap/2, 0]),
            stroke_width=5,
            color=WHITE
        )
        circuit_capacitor = VGroup(cap_line_top_left, cap_line_bottom_left)
        circuit_capacitor.fix_in_frame()
        
        # Create connecting wires
        wire_top_horizontal = Line(
            start=circuit_center + np.array([-wire_spacing, circuit_height, 0]),
            end=circuit_center + np.array([wire_spacing, circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_top_horizontal.fix_in_frame()
        
        wire_left_top = Line(
            start=circuit_center + np.array([-wire_spacing, circuit_height, 0]),
            end=circuit_center + np.array([-wire_spacing, 0.25 * battery_scale, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_left_top.fix_in_frame()
        
        wire_left_bottom = Line(
            start=circuit_center + np.array([-wire_spacing, -0.25 * battery_scale, 0]),
            end=circuit_center + np.array([-wire_spacing, -circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_left_bottom.fix_in_frame()
        
        resistor_top_y = circuit_center[1] + 1.0 + 0.75
        resistor_bottom_y = circuit_center[1] + 1.0 - 0.75
        cap_top_y = cap_y_pos + cap_vertical_gap/2
        cap_bottom_y = cap_y_pos - cap_vertical_gap/2
        
        wire_right_top = Line(
            start=circuit_center + np.array([wire_spacing, circuit_height, 0]),
            end=circuit_center + np.array([wire_spacing, resistor_top_y, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_top.fix_in_frame()
        
        wire_right_mid1 = Line(
            start=circuit_center + np.array([wire_spacing, resistor_bottom_y, 0]),
            end=circuit_center + np.array([wire_spacing, cap_top_y, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_mid1.fix_in_frame()
        
        wire_right_mid2 = Line(
            start=circuit_center + np.array([wire_spacing, cap_bottom_y, 0]),
            end=circuit_center + np.array([wire_spacing, -circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_mid2.fix_in_frame()
        
        wire_bottom_horizontal = Line(
            start=circuit_center + np.array([-wire_spacing, -circuit_height, 0]),
            end=circuit_center + np.array([wire_spacing, -circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_bottom_horizontal.fix_in_frame()
        
        # Define upper and lower wires (charged state colors) - no glow for RCThumbnail2
        upper_wires_list = [wire_left_top, wire_top_horizontal, wire_right_top, wire_right_mid1]
        lower_wires_list = [wire_right_mid2, wire_bottom_horizontal, wire_left_bottom]
        
        # Apply red color to upper wires (no glow)
        for wire in upper_wires_list:
            wire.set_color(vibrant_red)
        
        # Apply blue color to lower wires (no glow)
        for wire in lower_wires_list:
            wire.set_color(vibrant_blue)
        
        # Set capacitor lines to charged state colors
        cap_line_top_left.set_color(vibrant_red)
        cap_line_bottom_left.set_color(vibrant_blue)
        
        # Make wires thicker (scaled up for RCThumbnail2)
        all_wires = upper_wires_list + lower_wires_list
        for wire in all_wires:
            wire.set_stroke(width=10)  # Increased from 8
        
        # Make battery, resistor, and capacitor thicker (scaled up for RCThumbnail2, no glow)
        for line in battery:
            line.set_stroke(width=8)  # Increased from 6
        resistor.set_stroke(width=8)  # Increased from 6
        for line in circuit_capacitor:
            line.set_stroke(width=10)  # Increased from 8
        
        # ========== 3D CAPACITOR ON RIGHT ==========
        # Capacitor dimensions (wider, like thumbnails)
        plate_width = 4.5  # Made wider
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
        
        # Create 3D capacitor plates (viewed from same angle as CEnergy.py Thumbnail1 - no rotation needed)
        # Position moved to where tau = RC text was
        # Use CEnergy.py colors for capacitor to match that thumbnail
        cenergy_red = "#E63946"  # Original darker red from CEnergy.py
        cenergy_blue = "#219EBC"  # Original darker blue from CEnergy.py
        capacitor_3d_center = np.array([3.5, -1.5, 0])  # Moved down to tau position
        
        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, cenergy_red)
        top_plate.move_to(capacitor_3d_center + np.array([0, plate_separation/2, 0])).set_color(vibrant_red)
        
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, cenergy_blue)
        bottom_plate.move_to(capacitor_3d_center + np.array([0, -plate_separation/2, 0])).set_color(vibrant_blue)
        
        # Wire cylinders (matching CEnergy.py)
        wire_length = 1  # Same as CEnergy.py (was 0.5)
        wire_radius = 0.1
        
        top_wire = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire.move_to(top_plate.get_center() + np.array([0, plate_thickness/2 + wire_length/2, 0]))
        top_wire.set_color(cenergy_red)
        
        bottom_wire = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire.move_to(bottom_plate.get_center() + np.array([0, -plate_thickness/2 - wire_length/2, 0]))
        bottom_wire.set_color(cenergy_blue)
        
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
                
                start_point = capacitor_3d_center + np.array([x_offset, plate_separation / 2 - plate_thickness / 2, z_offset])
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
                    arrow.cone.set_color(YELLOW).scale(1.5)
                field_lines_3d.add(arrow)
        
        # Scale up the capacitor and field lines (like thumbnails)
        scale_factor = 1.5
        capacitor_3d.scale(scale_factor, about_point=capacitor_3d_center)
        field_lines_3d.scale(scale_factor, about_point=capacitor_3d_center)
        
        # ========== TAU = RC TEXT REMOVED (capacitor moved to this position) ==========
            
            # # Create glow layers
            # for i, glow_color in enumerate(glow_colors):
            #     glow_font_size = base_font_size + (i + 1) * 8
            #     glow_opacity = 0.5 - i * 0.15
                
            #     glow_tau_eq = Tex(r"\tau = RC", font_size=glow_font_size, color=glow_color)
            #     glow_tau_eq.fix_in_frame()
            #     glow_tau_eq[0].set_color(GREEN)
            #     glow_tau_eq[2].set_color(PURPLE)
            #     glow_tau_eq[3].set_color(BLUE_B)
            #     glow_tau_eq.set_stroke(width=4 + i * 2, opacity=glow_opacity)
            #     glow_tau_eq.move_to(tau_eq_base.get_center())
            #     glow_tau_eq.set_z_index(10 - i)
            #     glow_layers.append(glow_tau_eq)
            
            # tau_eq_base.set_z_index(15)
            # return tau_eq_base # VGroup(*glow_layers, tau_eq_base)
        
        # glowing_tau_eq = create_glowing_tau_eq()
        # glow_font_size = base_font_size + (i + 1) * 8
        # glow_opacity = 0.5 - i * 0.15
                
        glow_tau_eq = Tex(r"\tau = RC", font_size=200, color=WHITE)
        glow_tau_eq.fix_in_frame().move_to(np.array([3.5,2.5,0]))
        glow_tau_eq[0].set_color(GREEN_A)
        glow_tau_eq[2].set_color(PURPLE_A)
        glow_tau_eq[3].set_color(BLUE_B)
        
        # Draw everything (no glow on circuit elements)
        self.add(
            battery,
            resistor,
            circuit_capacitor,
            wire_left_top,
            wire_top_horizontal,
            wire_right_top,
            wire_right_mid1,
            wire_right_mid2,
            wire_bottom_horizontal,
            wire_left_bottom,
            plus_label,
            minus_label,
            capacitor_3d,
            field_lines_3d,
            glow_tau_eq
        )  # ⏱️ t = 0:00.00
        
        self.wait(2)  # ⏱️ t = 0:02.00
        

class RCThumbnail3(InteractiveScene):
    def construct(self):
        # Set up camera and lighting - view from upper right (same as CEnergy.py Thumbnail1)
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        # Reorient camera to view from upper right (theta=45, phi=45)
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 9.00)
        self.camera.frame.set_focal_distance(100)
        
        # Color definitions (lighter colors for thumbnail)
        vibrant_red = "#FF6B7A"  # Lighter red
        vibrant_blue = "#4FC3F7"  # Lighter blue
        metallic_silver = "#808080"
        
        # ========== CIRCUIT DIAGRAM ON LEFT ==========
        # Scale factor for making circuit larger
        circuit_scale = 1.3
        circuit_center = np.array([-3.5, 0, 0])
        wire_spacing = 2.0 * circuit_scale
        circuit_height = 2.5 * circuit_scale
        
        # Create battery (vertical, on left wire)
        battery_scale = 1.5 * circuit_scale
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
        battery.move_to(circuit_center + np.array([-wire_spacing, 0, 0]))
        battery.fix_in_frame()
        
        # Add + and - labels to battery
        plus_label = TexText("+", font_size=28).set_color(vibrant_red)
        plus_label.fix_in_frame()
        plus_label.move_to(circuit_center + np.array([-wire_spacing + 0.5, 0.4 * battery_scale, 0]))
        
        minus_label = TexText(r"$-$", font_size=28).set_color(vibrant_blue)
        minus_label.fix_in_frame()
        minus_label.move_to(circuit_center + np.array([-wire_spacing + 0.5, -0.4 * battery_scale, 0]))
        
        # Create resistor (vertical rectangle on right wire, above capacitor)
        resistor = Rectangle(
            width=0.4,
            height=1.0,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        )
        resistor.move_to(circuit_center + np.array([wire_spacing, 1.0, 0])).scale(1.5)
        resistor.fix_in_frame()
        
        # Create capacitor symbol (two parallel horizontal lines)
        cap_y_pos = circuit_center[1] - 1.0
        cap_x_wire = circuit_center[0] + wire_spacing
        cap_line_length = 1.2
        cap_vertical_gap = 0.4
        cap_horizontal_gap = 0.4
        
        cap_line_top_left = Line(
            start=np.array([cap_x_wire + cap_horizontal_gap+0.2, cap_y_pos + cap_vertical_gap/2, 0]),
            end=np.array([cap_x_wire - cap_horizontal_gap-0.2, cap_y_pos + cap_vertical_gap/2, 0]),
            stroke_width=5,
            color=WHITE
        )
        cap_line_bottom_left = Line(
            start=np.array([cap_x_wire + cap_horizontal_gap+0.2, cap_y_pos - cap_vertical_gap/2, 0]),
            end=np.array([cap_x_wire - cap_horizontal_gap-0.2, cap_y_pos - cap_vertical_gap/2, 0]),
            stroke_width=5,
            color=WHITE
        )
        circuit_capacitor = VGroup(cap_line_top_left, cap_line_bottom_left)
        circuit_capacitor.fix_in_frame()
        
        # Create connecting wires
        wire_top_horizontal = Line(
            start=circuit_center + np.array([-wire_spacing, circuit_height, 0]),
            end=circuit_center + np.array([wire_spacing, circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_top_horizontal.fix_in_frame()
        
        wire_left_top = Line(
            start=circuit_center + np.array([-wire_spacing, circuit_height, 0]),
            end=circuit_center + np.array([-wire_spacing, 0.25 * battery_scale, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_left_top.fix_in_frame()
        
        wire_left_bottom = Line(
            start=circuit_center + np.array([-wire_spacing, -0.25 * battery_scale, 0]),
            end=circuit_center + np.array([-wire_spacing, -circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_left_bottom.fix_in_frame()
        
        resistor_top_y = circuit_center[1] + 1.0 + 0.75
        resistor_bottom_y = circuit_center[1] + 1.0 - 0.75
        cap_top_y = cap_y_pos + cap_vertical_gap/2
        cap_bottom_y = cap_y_pos - cap_vertical_gap/2
        
        wire_right_top = Line(
            start=circuit_center + np.array([wire_spacing, circuit_height, 0]),
            end=circuit_center + np.array([wire_spacing, resistor_top_y, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_top.fix_in_frame()
        
        wire_right_mid1 = Line(
            start=circuit_center + np.array([wire_spacing, resistor_bottom_y, 0]),
            end=circuit_center + np.array([wire_spacing, cap_top_y, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_mid1.fix_in_frame()
        
        wire_right_mid2 = Line(
            start=circuit_center + np.array([wire_spacing, cap_bottom_y, 0]),
            end=circuit_center + np.array([wire_spacing, -circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_mid2.fix_in_frame()
        
        wire_bottom_horizontal = Line(
            start=circuit_center + np.array([-wire_spacing, -circuit_height, 0]),
            end=circuit_center + np.array([wire_spacing, -circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_bottom_horizontal.fix_in_frame()
        
        # Define upper and lower wires (charged state colors) - no glow for RCThumbnail3
        upper_wires_list = [wire_left_top, wire_top_horizontal, wire_right_top, wire_right_mid1]
        lower_wires_list = [wire_right_mid2, wire_bottom_horizontal, wire_left_bottom]
        
        # Apply red color to upper wires (no glow)
        for wire in upper_wires_list:
            wire.set_color(vibrant_red)
        
        # Apply blue color to lower wires (no glow)
        for wire in lower_wires_list:
            wire.set_color(vibrant_blue)
        
        # Set capacitor lines to charged state colors
        cap_line_top_left.set_color(vibrant_red)
        cap_line_bottom_left.set_color(vibrant_blue)
        
        # Make wires thicker (scaled up for RCThumbnail3)
        all_wires = upper_wires_list + lower_wires_list
        for wire in all_wires:
            wire.set_stroke(width=10)  # Increased from 8
        
        # Make battery, resistor, and capacitor thicker (scaled up for RCThumbnail3, no glow)
        for line in battery:
            line.set_stroke(width=8)  # Increased from 6
        resistor.set_stroke(width=8)  # Increased from 6
        for line in circuit_capacitor:
            line.set_stroke(width=10)  # Increased from 8
        
        # ========== Q(t) GRAPH ON RIGHT (replacing 3D capacitor) ==========
        # Graph scale factor for making it larger
        graph_scale = 1.5
        graph_center = np.array([3.5, -1.5, 0])  # Position where capacitor was
        
        # Graph dimensions (scaled up)
        graph_width = 4.0 * graph_scale
        graph_height = 2.5 * graph_scale
        
        # Q(t) = Q_0 (1 - e^(-t/RC)) with Q_0 = 3.0, RC = 1.0
        q0_value = 3.0
        rc_value = 1.0
        
        def qt_function(t):
            return q0_value * (1 - np.exp(-t / rc_value))
        
        qt_axes = Axes(
            x_range=[0, 5, 5],
            y_range=[0, 3.5, 3.5],
            width=graph_width,
            height=graph_height,
            x_axis_config={"include_tip": True, "include_numbers": False},
            y_axis_config={"include_tip": True, "include_numbers": False},
        )
        qt_axes.fix_in_frame()
        qt_axes.move_to(graph_center)
        
        # Axis labels (scaled up)
        t_axis_label = Tex("t", font_size=28 * graph_scale, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            })
        t_axis_label.fix_in_frame()
        t_axis_label.next_to(qt_axes.get_x_axis().get_end(), DOWN, buff=0.2)
        
        q_axis_label = Tex(r"Q(t) = Q_0 (1-e^{\frac{t}{RC}})", font_size=42 * graph_scale, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red,
            "Q_0": vibrant_red
            })
        q_axis_label.fix_in_frame()
        q_axis_label[1].set_color(vibrant_red)
        q_axis_label[3].set_color(vibrant_red)
        q_axis_label.next_to(qt_axes.get_y_axis().get_end(), RIGHT, buff=0.2)
        
        # Q(t) graph curve
        qt_graph = qt_axes.get_graph(
            qt_function,
            x_range=[0, 5],
            color=vibrant_red,
            stroke_width=3 * graph_scale
        )
        qt_graph.fix_in_frame()
        
        # Q_0 dashed line and label
        max_q_point = qt_axes.coords_to_point(5.0, q0_value)
        y_axis_start = qt_axes.coords_to_point(0, q0_value)
        q0_dashed_line = DashedLine(
            start=y_axis_start,
            end=max_q_point,
            stroke_color=WHITE,
            stroke_width=2 * graph_scale,
            dash_length=0.1 * graph_scale
        )
        q0_dashed_line.fix_in_frame()
        
        q0_graph_label = Tex("Q_0", font_size=60 * graph_scale, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            }).set_color(vibrant_red)
        q0_graph_label.fix_in_frame()
        q0_graph_label.next_to(q0_dashed_line, LEFT, buff=0.2)
        
        # Tau markers (tau, 2tau, 3tau)
        tau_value = 1.0  # Since RC = 1.0, \tau = 1.0
        tau_x_point = qt_axes.coords_to_point(tau_value, 0)
        tau_y_value = qt_function(tau_value)
        tau_curve_point = qt_axes.coords_to_point(tau_value, tau_y_value)
        tau_vertical_line = DashedLine(
            start=tau_x_point,
            end=tau_curve_point,
            color=WHITE,
            stroke_width=2 * graph_scale,
            dash_length=0.1 * graph_scale
        )
        tau_vertical_line.fix_in_frame()
        
        y_axis_point = qt_axes.coords_to_point(0, tau_y_value)
        tau_horizontal_line = DashedLine(
            start=tau_curve_point,
            end=y_axis_point,
            color=WHITE,
            stroke_width=2 * graph_scale,
            dash_length=0.1 * graph_scale
        )
        tau_horizontal_line.fix_in_frame()
        
        q063_label = Tex(r"0.63 Q_0", font_size=24 * graph_scale, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            })
        q063_label.fix_in_frame()
        q063_label[4:6].set_color(vibrant_red)  # Q_0
        q063_label.next_to(tau_horizontal_line, LEFT, buff=0.2)
        
        tau_axis_label = Tex(r"\tau", font_size=32 * graph_scale, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red,
            r"\tau": GREEN
            })
        tau_axis_label.fix_in_frame()
        tau_axis_label.set_color(GREEN_A)
        tau_axis_label.next_to(tau_x_point, DOWN, buff=0.2)
        
        # 2tau markers
        tau2_value = 2.0
        tau2_x_point = qt_axes.coords_to_point(tau2_value, 0)
        tau2_y_value = qt_function(tau2_value)
        tau2_curve_point = qt_axes.coords_to_point(tau2_value, tau2_y_value)
        tau2_vertical_line = DashedLine(
            start=tau2_x_point,
            end=tau2_curve_point,
            color=WHITE,
            stroke_width=2 * graph_scale,
            dash_length=0.1 * graph_scale
        )
        tau2_vertical_line.fix_in_frame()
        
        y_axis_point_2tau = qt_axes.coords_to_point(0, tau2_y_value)
        tau2_horizontal_line = DashedLine(
            start=tau2_curve_point,
            end=y_axis_point_2tau,
            color=WHITE,
            stroke_width=2 * graph_scale,
            dash_length=0.1 * graph_scale
        )
        tau2_horizontal_line.fix_in_frame()
        
        q087_label = Tex(r"0.87 Q_0", font_size=24 * graph_scale, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red,
            r"\tau": GREEN
            })
        q087_label.fix_in_frame()
        q087_label.next_to(tau2_horizontal_line, LEFT, buff=0.2)
        
        tau2_axis_label = Tex(r"2\tau", font_size=32 * graph_scale, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red,
            r"\tau": GREEN
            })
        tau2_axis_label.fix_in_frame()
        tau2_axis_label[1].set_color(GREEN_A)
        tau2_axis_label.next_to(tau2_x_point, DOWN, buff=0.2)
        
        # 3tau markers
        tau3_value = 3.0
        tau3_x_point = qt_axes.coords_to_point(tau3_value, 0)
        tau3_y_value = qt_function(tau3_value)
        tau3_curve_point = qt_axes.coords_to_point(tau3_value, tau3_y_value)
        tau3_vertical_line = DashedLine(
            start=tau3_x_point,
            end=tau3_curve_point,
            color=WHITE,
            stroke_width=2 * graph_scale,
            dash_length=0.1 * graph_scale
        )
        tau3_vertical_line.fix_in_frame()
        
        y_axis_point_3tau = qt_axes.coords_to_point(0, tau3_y_value)
        tau3_horizontal_line = DashedLine(
            start=tau3_curve_point,
            end=y_axis_point_3tau,
            color=WHITE,
            stroke_width=2 * graph_scale,
            dash_length=0.1 * graph_scale
        )
        tau3_horizontal_line.fix_in_frame()
        
        q095_label = Tex(r"0.95 Q_0", font_size=24 * graph_scale, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red
            })
        q095_label.fix_in_frame()
        q095_label[4:6].set_color(vibrant_red)  # Q_0
        q095_label.next_to(tau3_horizontal_line, LEFT, buff=0.2)
        
        tau3_axis_label = Tex(r"3\tau", font_size=32 * graph_scale, color=WHITE,
            t2c ={
            "V": TEAL,
            "V_0": TEAL,
            "R": PURPLE,
            "C": BLUE_B,
            "t": PURPLE_A,
            "Q": vibrant_red,
            r"\tau": GREEN
            })
        tau3_axis_label.fix_in_frame()
        tau3_axis_label[1].set_color(GREEN_A)
        tau3_axis_label.next_to(tau3_x_point, DOWN, buff=0.2)
        
        # ========== TAU = RC TEXT ==========
        glow_tau_eq = Tex(r"\tau = RC", font_size=200, color=WHITE)
        glow_tau_eq.fix_in_frame().move_to(np.array([3.5, 2.5, 0]))
        glow_tau_eq[0].set_color(GREEN_A)
        glow_tau_eq[2].set_color(PURPLE_A)
        glow_tau_eq[3].set_color(BLUE_B)
        
        # Draw everything
        self.add(
            battery,
            resistor,
            circuit_capacitor,
            wire_left_top,
            wire_top_horizontal,
            wire_right_top,
            wire_right_mid1,
            wire_right_mid2,
            wire_bottom_horizontal,
            wire_left_bottom,
            plus_label,
            minus_label,
            qt_axes,
            t_axis_label,
            q_axis_label,
            qt_graph,
            q0_dashed_line,
            # q0_graph_label,
            tau_vertical_line,
            tau_horizontal_line,
            # q063_label,
            tau_axis_label,
            tau2_vertical_line,
            tau2_horizontal_line,
            # q087_label,
            tau2_axis_label,
            tau3_vertical_line,
            tau3_horizontal_line,
            # q095_label,
            tau3_axis_label,
            glow_tau_eq
        )  # ⏱️ t = 0:00.00
        
        self.wait(2)  # ⏱️ t = 0:02.00




class RCThumbnail4(InteractiveScene):
    def construct(self):
        # Set up camera and lighting - view from upper right (same as CEnergy.py Thumbnail1)
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        # Reorient camera to view from upper right (theta=45, phi=45)
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 9.00)
        self.camera.frame.set_focal_distance(100)
        
        # Color definitions (lighter colors for thumbnail)
        vibrant_red = "#FF6B7A"  # Lighter red
        vibrant_blue = "#4FC3F7"  # Lighter blue
        metallic_silver = "#808080"
        
        # ========== CIRCUIT DIAGRAM ON LEFT ==========
        # Scale factor for making circuit larger
        circuit_scale = 1.3
        circuit_center = np.array([-3.5, 0, 0])
        wire_spacing = 2.0 * circuit_scale
        circuit_height = 2.5 * circuit_scale
        
        # Create battery (vertical, on left wire)
        battery_scale = 1.5 * circuit_scale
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
        battery.move_to(circuit_center + np.array([-wire_spacing, 0, 0]))
        battery.fix_in_frame()
        
        # Add + and - labels to battery
        plus_label = TexText("+", font_size=28).set_color(vibrant_red)
        plus_label.fix_in_frame()
        plus_label.move_to(circuit_center + np.array([-wire_spacing + 0.5, 0.4 * battery_scale, 0]))
        
        minus_label = TexText(r"$-$", font_size=28).set_color(vibrant_blue)
        minus_label.fix_in_frame()
        minus_label.move_to(circuit_center + np.array([-wire_spacing + 0.5, -0.4 * battery_scale, 0]))
        
        # Create resistor (vertical rectangle on right wire, above capacitor)
        resistor = Rectangle(
            width=0.4,
            height=1.0,
            stroke_color=WHITE,
            stroke_width=3,
            fill_opacity=0
        )
        resistor.move_to(circuit_center + np.array([wire_spacing, 1.0, 0])).scale(1.5)
        resistor.fix_in_frame()
        
        # Create capacitor symbol (two parallel horizontal lines)
        cap_y_pos = circuit_center[1] - 1.0
        cap_x_wire = circuit_center[0] + wire_spacing
        cap_line_length = 1.2
        cap_vertical_gap = 0.4
        cap_horizontal_gap = 0.4
        
        cap_line_top_left = Line(
            start=np.array([cap_x_wire + cap_horizontal_gap+0.2, cap_y_pos + cap_vertical_gap/2, 0]),
            end=np.array([cap_x_wire - cap_horizontal_gap-0.2, cap_y_pos + cap_vertical_gap/2, 0]),
            stroke_width=5,
            color=WHITE
        )
        cap_line_bottom_left = Line(
            start=np.array([cap_x_wire + cap_horizontal_gap+0.2, cap_y_pos - cap_vertical_gap/2, 0]),
            end=np.array([cap_x_wire - cap_horizontal_gap-0.2, cap_y_pos - cap_vertical_gap/2, 0]),
            stroke_width=5,
            color=WHITE
        )
        circuit_capacitor = VGroup(cap_line_top_left, cap_line_bottom_left)
        circuit_capacitor.fix_in_frame()
        
        # Create connecting wires
        wire_top_horizontal = Line(
            start=circuit_center + np.array([-wire_spacing, circuit_height, 0]),
            end=circuit_center + np.array([wire_spacing, circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_top_horizontal.fix_in_frame()
        
        wire_left_top = Line(
            start=circuit_center + np.array([-wire_spacing, circuit_height, 0]),
            end=circuit_center + np.array([-wire_spacing, 0.25 * battery_scale, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_left_top.fix_in_frame()
        
        wire_left_bottom = Line(
            start=circuit_center + np.array([-wire_spacing, -0.25 * battery_scale, 0]),
            end=circuit_center + np.array([-wire_spacing, -circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_left_bottom.fix_in_frame()
        
        resistor_top_y = circuit_center[1] + 1.0 + 0.75
        resistor_bottom_y = circuit_center[1] + 1.0 - 0.75
        cap_top_y = cap_y_pos + cap_vertical_gap/2
        cap_bottom_y = cap_y_pos - cap_vertical_gap/2
        
        wire_right_top = Line(
            start=circuit_center + np.array([wire_spacing, circuit_height, 0]),
            end=circuit_center + np.array([wire_spacing, resistor_top_y, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_top.fix_in_frame()
        
        wire_right_mid1 = Line(
            start=circuit_center + np.array([wire_spacing, resistor_bottom_y, 0]),
            end=circuit_center + np.array([wire_spacing, cap_top_y, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_mid1.fix_in_frame()
        
        wire_right_mid2 = Line(
            start=circuit_center + np.array([wire_spacing, cap_bottom_y, 0]),
            end=circuit_center + np.array([wire_spacing, -circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_right_mid2.fix_in_frame()
        
        wire_bottom_horizontal = Line(
            start=circuit_center + np.array([-wire_spacing, -circuit_height, 0]),
            end=circuit_center + np.array([wire_spacing, -circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_bottom_horizontal.fix_in_frame()
        
        # Define upper and lower wires (charged state colors) - no glow for RCThumbnail2
        upper_wires_list = [wire_left_top, wire_top_horizontal, wire_right_top, wire_right_mid1]
        lower_wires_list = [wire_right_mid2, wire_bottom_horizontal, wire_left_bottom]
        
        # Apply red color to upper wires (no glow)
        for wire in upper_wires_list:
            wire.set_color(vibrant_red)
        
        # Apply blue color to lower wires (no glow)
        for wire in lower_wires_list:
            wire.set_color(vibrant_blue)
        
        # Set capacitor lines to charged state colors
        cap_line_top_left.set_color(vibrant_red)
        cap_line_bottom_left.set_color(vibrant_blue)
        
        # Make wires thicker (scaled up for RCThumbnail2)
        all_wires = upper_wires_list + lower_wires_list
        for wire in all_wires:
            wire.set_stroke(width=10)  # Increased from 8
        
        # Make battery, resistor, and capacitor thicker (scaled up for RCThumbnail2, no glow)
        for line in battery:
            line.set_stroke(width=8)  # Increased from 6
        resistor.set_stroke(width=8)  # Increased from 6
        for line in circuit_capacitor:
            line.set_stroke(width=10)  # Increased from 8
        
        # ========== 3D CAPACITOR ON RIGHT ==========
        # Capacitor dimensions (wider, like thumbnails)
        plate_width = 4.5  # Made wider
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
        
        # Create 3D capacitor plates (viewed from same angle as CEnergy.py Thumbnail1 - no rotation needed)
        # Position moved to where tau = RC text was
        # Use CEnergy.py colors for capacitor to match that thumbnail
        cenergy_red = "#E63946"  # Original darker red from CEnergy.py
        cenergy_blue = "#219EBC"  # Original darker blue from CEnergy.py
        capacitor_3d_center = np.array([3.5, -1.75, 0])  # Moved down to tau position
        
        top_plate = create_plate_box(plate_width, plate_height, plate_thickness, cenergy_red)
        top_plate.move_to(capacitor_3d_center + np.array([0, plate_separation/2, 0])).set_color(vibrant_red)
        
        bottom_plate = create_plate_box(plate_width, plate_height, plate_thickness, cenergy_blue)
        bottom_plate.move_to(capacitor_3d_center + np.array([0, -plate_separation/2, 0])).set_color(vibrant_blue)
        
        # Wire cylinders (matching CEnergy.py)
        wire_length = 0.7  # Same as CEnergy.py (was 0.5)
        wire_radius = 0.1
        
        top_wire = Cylinder(radius=wire_radius, height=wire_length, axis=UP)
        top_wire.move_to(top_plate.get_center() + np.array([0, plate_thickness/2 + wire_length/2, 0]))
        top_wire.set_color(cenergy_red)
        
        bottom_wire = Cylinder(radius=wire_radius, height=wire_length, axis=DOWN)
        bottom_wire.move_to(bottom_plate.get_center() + np.array([0, -plate_thickness/2 - wire_length/2, 0]))
        bottom_wire.set_color(cenergy_blue)
        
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
                
                start_point = capacitor_3d_center + np.array([x_offset, plate_separation / 2 - plate_thickness / 2, z_offset])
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
                    arrow.cone.set_color(YELLOW).scale(1.5)
                field_lines_3d.add(arrow)
        
        # Scale up the capacitor and field lines (like thumbnails)
        scale_factor = 1.5
        capacitor_3d.scale(scale_factor, about_point=capacitor_3d_center)
        field_lines_3d.scale(scale_factor, about_point=capacitor_3d_center)
        
        # ========== TAU = RC TEXT REMOVED (capacitor moved to this position) ==========
            
            # # Create glow layers
            # for i, glow_color in enumerate(glow_colors):
            #     glow_font_size = base_font_size + (i + 1) * 8
            #     glow_opacity = 0.5 - i * 0.15
                
            #     glow_tau_eq = Tex(r"\tau = RC", font_size=glow_font_size, color=glow_color)
            #     glow_tau_eq.fix_in_frame()
            #     glow_tau_eq[0].set_color(GREEN)
            #     glow_tau_eq[2].set_color(PURPLE)
            #     glow_tau_eq[3].set_color(BLUE_B)
            #     glow_tau_eq.set_stroke(width=4 + i * 2, opacity=glow_opacity)
            #     glow_tau_eq.move_to(tau_eq_base.get_center())
            #     glow_tau_eq.set_z_index(10 - i)
            #     glow_layers.append(glow_tau_eq)
            
            # tau_eq_base.set_z_index(15)
            # return tau_eq_base # VGroup(*glow_layers, tau_eq_base)
        
        # glowing_tau_eq = create_glowing_tau_eq()
        # glow_font_size = base_font_size + (i + 1) * 8
        # glow_opacity = 0.5 - i * 0.15
                
        glow_tau_eq = Tex(r"\tau = RC", font_size=200, color=WHITE)
        glow_tau_eq.fix_in_frame().move_to(np.array([3.5,1.25,0]))
        glow_tau_eq[0].set_color(GREEN_A)
        glow_tau_eq[2].set_color(PURPLE_A)
        glow_tau_eq[3].set_color(BLUE_B)
        
        glow_tau_eq2 = TexText(r"get this:", font_size=140, color=WHITE).next_to(glow_tau_eq,UP).shift(0.5*LEFT)
        glow_tau_eq2.shift(1*LEFT+0.25*DOWN)
        glow_tau_eq3 = TexText(r"Why we", font_size=140, color=WHITE).next_to(glow_tau_eq2,UP).shift(0.25*DOWN)
        # Draw everything (no glow on circuit elements)
        self.add(
            battery,
            resistor,
            circuit_capacitor,
            wire_left_top,
            wire_top_horizontal,
            wire_right_top,
            wire_right_mid1,
            wire_right_mid2,
            wire_bottom_horizontal,
            wire_left_bottom,
            plus_label,
            minus_label,
            capacitor_3d,
            field_lines_3d,
            glow_tau_eq,
            glow_tau_eq2,
            glow_tau_eq3
        )  # ⏱️ t = 0:00.00
        
        self.wait(2)  # ⏱️ t = 0:02.00



