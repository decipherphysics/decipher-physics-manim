from manimlib import *
import numpy as np
from manimlib.mobject.geometry import DashedLine
from manimlib.mobject.geometry import GlowDot
from manimlib.utils.rate_functions import linear


class RC5(InteractiveScene):
    def construct(self):
        # Set up camera and lighting (same as RC2)
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        self.camera.frame.set_focal_distance(100)
        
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
        wire_left_vertical = Line(
            start=circuit_center + np.array([-wire_spacing, circuit_height, 0]),
            end=circuit_center + np.array([-wire_spacing, -circuit_height, 0]),
            stroke_color=WHITE,
            stroke_width=5
        )
        wire_left_vertical.fix_in_frame()
        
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
            wire_top_horizontal, wire_left_vertical,
            wire_right_top, wire_right_mid1, wire_right_mid2, wire_bottom_horizontal
        )
        
        # Set circuit to charged state (red/blue colors)
        cap_line_top_left.set_color(vibrant_red)
        cap_line_bottom_left.set_color(vibrant_blue)
        
        # Circuit wires - upper wires red, lower wires blue
        upper_wires = VGroup(wire_left_vertical, wire_top_horizontal, wire_right_top, wire_right_mid1)
        lower_wires = VGroup(wire_right_mid2, wire_bottom_horizontal)
        
        for wire in upper_wires:
            wire.set_color(vibrant_red)
        for wire in lower_wires:
            wire.set_color(vibrant_blue)
        
        # Labels on circuit (V and V_R)
        v_cap_label = Tex(r"V", font_size=32, color=TEAL)
        v_cap_label.fix_in_frame()
        v_cap_label.next_to(circuit_capacitor, LEFT, buff=0.3)
        
        v_r_label = Tex(r"V_R", font_size=32, color=WHITE, isolate=["V", "R"])
        v_r_label.fix_in_frame()
        try:
            v_r_label.set_color_by_tex("V", TEAL)
            v_r_label.set_color_by_tex("R", PURPLE)
        except:
            pass
        v_r_label.next_to(resistor, LEFT, buff=0.3)
        
        # "Already known:" section (same position as RC2 after shift)
        already_known = TexText("Already known:", font_size=36, color=WHITE)
        already_known.fix_in_frame()
        # Position after shift in RC2: [3, 2.5, 0] shifted by 1.5*LEFT+0.5*UP = [1.5, 3.0, 0]
        already_known.move_to(np.array([1.5, 3.0, 0]))
        
        battery_voltage_text = TexText("Battery Voltage $V_0$", font_size=32, color=WHITE).set_color(TEAL)
        battery_voltage_text.fix_in_frame()
        battery_voltage_text.next_to(already_known, DOWN, buff=0.3)
        battery_voltage_text.set_color_by_tex("V_0", TEAL)
        
        resistance_text = TexText("Resistance $R$", font_size=32, color=WHITE).set_color(PURPLE)
        resistance_text.fix_in_frame()
        resistance_text.next_to(battery_voltage_text, DOWN, buff=0.3)
        resistance_text.set_color_by_tex("R", PURPLE)
        
        capacitance_text = TexText("Capacitance $C$", font_size=32, color=WHITE).set_color(BLUE_B)
        capacitance_text.fix_in_frame()
        capacitance_text.next_to(resistance_text, DOWN, buff=0.3)
        capacitance_text.set_color_by_tex("C", BLUE_B)
        
        # "We want:" section (to the right of "Already known:")
        we_want_text = TexText("We want:", font_size=36, color=WHITE)
        we_want_text.fix_in_frame()
        # Position to the right of already_known (after shift in RC2)
        we_want_text.move_to(np.array([4.5, 3.0, 0]))
        
        charge_label = TexText("Charge $Q(t)$", font_size=32, color=vibrant_red)
        charge_label.fix_in_frame()
        try:
            charge_label.set_color_by_tex("t", PURPLE_A)
        except:
            pass
        charge_label.next_to(we_want_text, DOWN, buff=0.3)
        charge_label.align_to(we_want_text, LEFT)
        
        voltage_label = TexText("Voltage $V(t)$", font_size=32, color=TEAL)
        voltage_label.fix_in_frame()
        try:
            voltage_label.set_color_by_tex("t", PURPLE_A)
        except:
            pass
        voltage_label.next_to(charge_label, DOWN, buff=0.3)
        voltage_label.align_to(we_want_text, LEFT)
        
        energy_label = TexText("Energy $U(t)$", font_size=32, color=YELLOW)
        energy_label.fix_in_frame()
        try:
            energy_label.set_color_by_tex("t", PURPLE_A)
        except:
            pass
        energy_label.next_to(voltage_label, DOWN, buff=0.3)
        energy_label.align_to(we_want_text, LEFT)
        
        current_label = TexText("Current $I(t)$", font_size=32, color=RED_A)
        current_label.fix_in_frame()
        try:
            current_label.set_color_by_tex("t", PURPLE_A)
        except:
            pass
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
            run_time=2.0
        )
        self.wait(1.0)
        
        # FlashAround V label in circuit diagram
        self.play(FlashAround(v_cap_label, color=YELLOW, stroke_width=5, run_time=1.0))
        self.wait(0.5)
        
        # FlashAround V_R label next to resistor
        self.play(FlashAround(v_r_label, color=YELLOW, stroke_width=5, run_time=1.0))
        self.wait(0.5)
        
        # Write below discharging text: V(t) + V_R = 0
        v_plus_vr_eq = Tex(r"V(t) + V_R = 0", font_size=36, color=WHITE, isolate=["V", "t", "R"])
        v_plus_vr_eq.fix_in_frame()
        v_plus_vr_eq.set_color_by_tex("V", TEAL)
        v_plus_vr_eq.set_color_by_tex("t", PURPLE_A)
        v_plus_vr_eq.set_color_by_tex("R", PURPLE)
        v_plus_vr_eq.next_to(discharging_text, DOWN, buff=0.4)
        
        # Simultaneously write "Kirchhoff's Voltage Law" below that
        kirchhoff_voltage_law = TexText("Kirchhoff's Voltage Law", font_size=32, color=WHITE).set_color(TEAL)
        kirchhoff_voltage_law.fix_in_frame()
        kirchhoff_voltage_law.next_to(v_plus_vr_eq, DOWN, buff=0.3)
        
        self.play(
            FadeInByLetter(v_plus_vr_eq),
            FadeInByLetter(kirchhoff_voltage_law),
            run_time=1.5
        )
        self.wait(1.0)
        
        # FadeOut the K voltage law text
        self.play(FadeOutByLetter(kirchhoff_voltage_law), run_time=1.0)
        self.wait(0.5)
        
        # Transform to V(t) = -V_R
        v_equals_minus_vr = Tex(r"V(t) = -V_R", font_size=36, color=WHITE, isolate=["V", "t", "R"])
        v_equals_minus_vr.fix_in_frame()
        v_equals_minus_vr.set_color_by_tex("V", TEAL)
        v_equals_minus_vr.set_color_by_tex("t", PURPLE_A)
        v_equals_minus_vr.set_color_by_tex("R", PURPLE)
        v_equals_minus_vr.move_to(v_plus_vr_eq.get_center())
        self.play(ReplacementTransform(v_plus_vr_eq, v_equals_minus_vr), run_time=1.5)
        self.wait(0.5)
        
        # Transform to V(t) = -I(t)R
        v_equals_minus_ir = Tex(r"V(t) = -I(t) R", font_size=36, color=WHITE, isolate=["V", "t", "I", "R"])
        v_equals_minus_ir.fix_in_frame()
        v_equals_minus_ir.set_color_by_tex("V", TEAL)
        v_equals_minus_ir.set_color_by_tex("t", PURPLE_A)
        v_equals_minus_ir.set_color_by_tex("I", RED_A)
        v_equals_minus_ir.set_color_by_tex("R", PURPLE)
        v_equals_minus_ir.move_to(v_equals_minus_vr.get_center())
        self.play(ReplacementTransform(v_equals_minus_vr, v_equals_minus_ir), run_time=1.5)
        self.wait(0.5)
        
        # Transform to Q(t)/C = -RdQ(t)/dt
        q_over_c_equals = Tex(r"\frac{Q(t)}{C} = -R \frac{dQ(t)}{dt}", font_size=36, color=WHITE, isolate=["Q", "t", "C", "R"])
        q_over_c_equals.fix_in_frame()
        try:
            q_over_c_equals.set_color_by_tex("Q", vibrant_red)
            q_over_c_equals.set_color_by_tex("t", PURPLE_A)
            q_over_c_equals.set_color_by_tex("C", BLUE_B)
            q_over_c_equals.set_color_by_tex("R", PURPLE)
        except:
            pass
        q_over_c_equals.move_to(v_equals_minus_ir.get_center())
        self.play(ReplacementTransform(v_equals_minus_ir, q_over_c_equals), run_time=1.5)
        self.wait(0.5)
        
        # Transform to dQ(t)/dt = -1/RC Q(t)
        dq_dt_equals = Tex(r"\frac{dQ(t)}{dt} = -\frac{1}{RC} Q(t)", font_size=36, color=WHITE, isolate=["Q", "t", "R", "C"])
        dq_dt_equals.fix_in_frame()
        try:
            dq_dt_equals.set_color_by_tex("Q", vibrant_red)
            dq_dt_equals.set_color_by_tex("t", PURPLE_A)
            dq_dt_equals.set_color_by_tex("R", PURPLE)
            dq_dt_equals.set_color_by_tex("C", BLUE_B)
        except:
            pass
        dq_dt_equals.move_to(q_over_c_equals.get_center())
        self.play(ReplacementTransform(q_over_c_equals, dq_dt_equals), run_time=1.5)
        self.wait(0.5)
        
        # FlashAround Q(t) in dQ/dt and on right hand side
        # Use the whole equation for flasharound since indices are tricky
        self.play(
            FlashAround(dq_dt_equals, color=YELLOW, stroke_width=5, run_time=1.0)
        )
        self.wait(0.5)
        
        # Transform to 1/Q(t) dQ(t) = 1/RC dt
        one_over_q_dq = Tex(r"\frac{1}{Q(t)} dQ(t) = \frac{1}{RC} dt", font_size=36, color=WHITE, isolate=["Q", "t", "R", "C"])
        one_over_q_dq.fix_in_frame()
        try:
            one_over_q_dq.set_color_by_tex("Q", vibrant_red)
            one_over_q_dq.set_color_by_tex("t", PURPLE_A)
            one_over_q_dq.set_color_by_tex("R", PURPLE)
            one_over_q_dq.set_color_by_tex("C", BLUE_B)
        except:
            pass
        one_over_q_dq.move_to(dq_dt_equals.get_center())
        self.play(ReplacementTransform(dq_dt_equals, one_over_q_dq), run_time=1.5)
        self.wait(0.5)
        
        # Transform to ∫ 1/Q(t) dQ(t) = ∫ 1/RC dt
        int_one_over_q = Tex(r"\int \frac{1}{Q(t)} dQ(t) = \int \frac{1}{RC} dt", font_size=36, color=WHITE, isolate=["Q", "t", "R", "C"])
        int_one_over_q.fix_in_frame()
        try:
            int_one_over_q.set_color_by_tex("Q", vibrant_red)
            int_one_over_q.set_color_by_tex("t", PURPLE_A)
            int_one_over_q.set_color_by_tex("R", PURPLE)
            int_one_over_q.set_color_by_tex("C", BLUE_B)
        except:
            pass
        int_one_over_q.move_to(one_over_q_dq.get_center())
        self.play(ReplacementTransform(one_over_q_dq, int_one_over_q), run_time=1.5)
        self.wait(1.0)
        
        # Transform to ln|Q(t)| = t/RC + a
        ln_q_equals = Tex(r"\ln|Q(t)| = \frac{t}{RC} + a", font_size=36, color=WHITE, isolate=["Q", "t", "R", "C"])
        ln_q_equals.fix_in_frame()
        try:
            ln_q_equals.set_color_by_tex("Q", vibrant_red)
            ln_q_equals.set_color_by_tex("t", PURPLE_A)
            ln_q_equals.set_color_by_tex("R", PURPLE)
            ln_q_equals.set_color_by_tex("C", BLUE_B)
        except:
            pass
        ln_q_equals.move_to(int_one_over_q.get_center())
        self.play(ReplacementTransform(int_one_over_q, ln_q_equals), run_time=1.5)
        self.wait(1.0)
        
        # Transform to Q(t) = e^(-t/RC + a)
        q_equals_exp = Tex(r"Q(t) = e^{-\frac{t}{RC} + a}", font_size=36, color=WHITE, isolate=["Q", "t", "R", "C"])
        q_equals_exp.fix_in_frame()
        try:
            q_equals_exp.set_color_by_tex("Q", vibrant_red)
            q_equals_exp.set_color_by_tex("t", PURPLE_A)
            q_equals_exp.set_color_by_tex("R", PURPLE)
            q_equals_exp.set_color_by_tex("C", BLUE_B)
        except:
            pass
        q_equals_exp.move_to(ln_q_equals.get_center())
        self.play(ReplacementTransform(ln_q_equals, q_equals_exp), run_time=1.5)
        self.wait(0.5)
        
        # Transform to Q(t) = Be^-t/RC
        q_equals_b_exp = Tex(r"Q(t) = B e^{-\frac{t}{RC}}", font_size=36, color=WHITE, isolate=["Q", "t", "B", "R", "C"])
        q_equals_b_exp.fix_in_frame()
        try:
            q_equals_b_exp.set_color_by_tex("Q", vibrant_red)
            q_equals_b_exp.set_color_by_tex("t", PURPLE_A)
            q_equals_b_exp.set_color_by_tex("B", YELLOW)
            q_equals_b_exp.set_color_by_tex("R", PURPLE)
            q_equals_b_exp.set_color_by_tex("C", BLUE_B)
        except:
            pass
        q_equals_b_exp.move_to(q_equals_exp.get_center())
        self.play(ReplacementTransform(q_equals_exp, q_equals_b_exp), run_time=1.5)
        self.wait(0.5)
        
        # Write "Initial conditions:" below
        initial_conditions = TexText(r"\underline{Initial conditions}", font_size=32, color=WHITE)
        initial_conditions.fix_in_frame()
        initial_conditions.next_to(q_equals_b_exp, DOWN, buff=0.4)
        
        # Write "t=0, Q = Q_0" below that
        at_t_zero = Tex(r"t = 0, \quad Q = Q_0", font_size=32, color=WHITE, isolate=["t", "Q"])
        at_t_zero.fix_in_frame()
        try:
            at_t_zero.set_color_by_tex("t", PURPLE_A)
            at_t_zero.set_color_by_tex("Q", vibrant_red)
        except:
            pass
        at_t_zero.next_to(initial_conditions, DOWN, buff=0.3)
        
        self.play(
            FadeInByLetter(initial_conditions),
            FadeInByLetter(at_t_zero),
            run_time=1.0
        )
        self.wait(0.5)
        
        # Make a copy of the main equation and move it below initial conditions
        q_equals_b_exp_copy = q_equals_b_exp.copy()
        q_equals_b_exp_copy.next_to(at_t_zero, DOWN, buff=0.4)
        self.play(FadeIn(q_equals_b_exp_copy), run_time=0.5)
        self.wait(0.5)
        
        # Transform to Q_0 = Be^0
        q0_equals_b_e0 = Tex(r"Q_0 = B e^{0}", font_size=32, color=WHITE, isolate=["Q_0", "B"])
        q0_equals_b_e0.fix_in_frame()
        try:
            q0_equals_b_e0.set_color_by_tex("Q_0", vibrant_red)
            q0_equals_b_e0.set_color_by_tex("B", YELLOW)
        except:
            pass
        q0_equals_b_e0.move_to(q_equals_b_exp_copy.get_center())
        self.play(ReplacementTransform(q_equals_b_exp_copy, q0_equals_b_e0), run_time=1.0)
        self.wait(0.5)
        
        # Transform to Q_0 = B
        q0_equals_b = Tex(r"Q_0 = B", font_size=32, color=WHITE, isolate=["Q_0", "B"])
        q0_equals_b.fix_in_frame()
        try:
            q0_equals_b.set_color_by_tex("Q_0", vibrant_red)
            q0_equals_b.set_color_by_tex("B", YELLOW)
        except:
            pass
        q0_equals_b.move_to(q0_equals_b_e0.get_center())
        self.play(ReplacementTransform(q0_equals_b_e0, q0_equals_b), run_time=1.0)
        self.wait(0.5)
        
        # Transform main equation to Q(t) = Q_0 e^-t/RC
        q_equals_q0_exp = Tex(r"Q(t) = Q_0 e^{-\frac{t}{RC}}", font_size=36, color=WHITE, isolate=["Q", "t", "Q_0", "R", "C"])
        q_equals_q0_exp.fix_in_frame()
        try:
            q_equals_q0_exp.set_color_by_tex("Q", vibrant_red)
            q_equals_q0_exp.set_color_by_tex("Q_0", vibrant_red)
            q_equals_q0_exp.set_color_by_tex("t", PURPLE_A)
            q_equals_q0_exp.set_color_by_tex("R", PURPLE)
            q_equals_q0_exp.set_color_by_tex("C", BLUE_B)
        except:
            pass
        q_equals_q0_exp.move_to(q_equals_b_exp.get_center())
        self.play(ReplacementTransform(q_equals_b_exp, q_equals_q0_exp), run_time=1.5)
        self.wait(0.5)
        
        # FadeOutByLetter initial conditions heading, text under it, and text under that
        self.play(
            FadeOutByLetter(initial_conditions),
            FadeOutByLetter(at_t_zero),
            FadeOutByLetter(q0_equals_b),
            run_time=1.5
        )
        self.wait(0.5)
        
        # FlashAround final equation
        self.play(FlashAround(q_equals_q0_exp, color=YELLOW, stroke_width=5, run_time=1.0))
        self.wait(0.5)
        
        # FadeOut everything above it, all the captions and textext
        items_to_fade = VGroup(
            already_known, battery_voltage_text, resistance_text, capacitance_text,
            we_want_text, charge_label, voltage_label, energy_label, current_label,
            discharging_text, v_cap_label, v_r_label
        )
        self.play(FadeOutByLetter(items_to_fade), run_time=1.5)
        self.wait(0.5)
        
        # Shift up final equation (maintain x position, just move up)
        current_x = q_equals_q0_exp.get_center()[0]
        self.play(
            q_equals_q0_exp.animate.move_to(np.array([current_x, 3.0, 0])),
            run_time=1.0
        )
        self.wait(0.5)
        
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
        t_axis_label = Tex("t", font_size=28, color=PURPLE_A)
        t_axis_label.fix_in_frame()
        t_axis_label.next_to(qt_axes.get_x_axis().get_end(), DOWN, buff=0.2)
        
        q_axis_label = Tex("Q(t)", font_size=28, color=vibrant_red, isolate=["t"])
        q_axis_label.fix_in_frame()
        try:
            q_axis_label.set_color_by_tex("t", PURPLE_A)
        except:
            pass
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
        q0_graph_label = Tex("Q_0", font_size=28, color=vibrant_red)
        q0_graph_label.fix_in_frame()
        q0_graph_label.next_to(q0_dashed_line, LEFT, buff=0.2)
        
        self.play(
            DrawBorderThenFill(qt_axes),
            FadeIn(t_axis_label),
            FadeIn(q_axis_label),
            DrawBorderThenFill(qt_graph),
            DrawBorderThenFill(q0_dashed_line),
            FadeInByLetter(q0_graph_label),
            run_time=1.5
        )
        self.wait(0.5)
        
        # Fade in glowdot at t=0
        origin_point = qt_axes.coords_to_point(0, q0_value)
        qt_glowdot = GlowDot(
            center=origin_point,
            radius=0.15,
            color=WHITE,
            glow_factor=2.5
        )
        qt_glowdot.fix_in_frame()
        self.play(FadeIn(qt_glowdot), run_time=0.5)
        self.wait(0.5)
        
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
            
            cap_line_top_left.set_color(interpolate_color(vibrant_red, WHITE, reverse_alpha))
            cap_line_bottom_left.set_color(interpolate_color(vibrant_blue, WHITE, reverse_alpha))
        
        dummy_discharge = Dot().set_opacity(0)
        self.add(dummy_discharge)
        self.play(
            UpdateFromAlphaFunc(dummy_discharge, update_discharging),
            rate_func=linear,
            run_time=5.0
        )
        self.remove(dummy_discharge)
        self.wait(0.5)
        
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
            
            cap_line_top_left.set_color(interpolate_color(vibrant_red, WHITE, reverse_alpha))
            cap_line_bottom_left.set_color(interpolate_color(vibrant_blue, WHITE, reverse_alpha))
        
        dummy_charge_back = Dot().set_opacity(0)
        self.add(dummy_charge_back)
        self.play(
            UpdateFromAlphaFunc(dummy_charge_back, update_charging_back),
            rate_func=linear,
            run_time=5.0
        )
        self.remove(dummy_charge_back)
        self.wait(1.0)
        
        # ========== V(t) SECTION ==========
        # After a pause, make a copy of the Q(t) equation and move it down to lie below the graph
        q_equals_q0_exp_copy = q_equals_q0_exp.copy()
        graph_bottom = qt_axes.get_bottom() + DOWN * 0.5
        q_equals_q0_exp_copy.move_to(graph_bottom + DOWN * 0.8)
        self.play(FadeIn(q_equals_q0_exp_copy), run_time=0.5)
        self.wait(0.5)
        
        # Write below the copy: V(t) = Q(t)/C
        v_equals_q_over_c = Tex(r"V(t) = \frac{Q(t)}{C}", font_size=36, color=WHITE, isolate=["V", "t", "Q", "C"])
        v_equals_q_over_c.fix_in_frame()
        try:
            v_equals_q_over_c.set_color_by_tex("V", TEAL)
            v_equals_q_over_c.set_color_by_tex("t", PURPLE_A)
            v_equals_q_over_c.set_color_by_tex("Q", vibrant_red)
            v_equals_q_over_c.set_color_by_tex("C", BLUE_B)
        except:
            pass
        v_equals_q_over_c.next_to(q_equals_q0_exp_copy, DOWN, buff=0.4)
        self.play(FadeInByLetter(v_equals_q_over_c), run_time=1.0)
        self.wait(0.5)
        
        # Transform the above equation to be Q(t)/C = Q_0/C e^-t/RC
        q_over_c_equals = Tex(r"\frac{Q(t)}{C} = \frac{Q_0}{C} e^{-\frac{t}{RC}}", font_size=36, color=WHITE, 
                              isolate=["Q", "t", "C", "Q_0", "RC", "e"])
        q_over_c_equals.fix_in_frame()
        try:
            q_over_c_equals.set_color_by_tex("Q", vibrant_red)
            q_over_c_equals.set_color_by_tex("t", PURPLE_A)
            q_over_c_equals.set_color_by_tex("C", BLUE_B)
            q_over_c_equals.set_color_by_tex("Q_0", vibrant_red)
            q_over_c_equals.set_color_by_tex("RC", GREEN)
        except:
            pass
        q_over_c_equals.move_to(q_equals_q0_exp_copy.get_center())
        self.play(ReplacementTransform(q_equals_q0_exp_copy, q_over_c_equals), run_time=1.5)
        self.wait(0.5)
        
        # Transform it again to show V(t) = V_0 e^-t/RC
        v_equals_v0_exp = Tex(r"V(t) = V_0 e^{-\frac{t}{RC}}", font_size=36, color=WHITE, 
                              isolate=["V", "t", "V_0", "RC", "e"])
        v_equals_v0_exp.fix_in_frame()
        try:
            v_equals_v0_exp.set_color_by_tex("V", TEAL)
            v_equals_v0_exp.set_color_by_tex("t", PURPLE_A)
            v_equals_v0_exp.set_color_by_tex("V_0", TEAL)
            v_equals_v0_exp.set_color_by_tex("RC", GREEN)
        except:
            pass
        v_equals_v0_exp.move_to(q_over_c_equals.get_center())
        self.play(ReplacementTransform(q_over_c_equals, v_equals_v0_exp), run_time=1.5)
        self.wait(0.5)
        
        # Fadeoutbyletter the V(t) = Q(t)/C text below
        self.play(FadeOutByLetter(v_equals_q_over_c), run_time=1.0)
        self.wait(0.5)
        
        # Fadeoutbyletter the Q(t) = Q_0 … text at the top of the page
        self.play(FadeOutByLetter(q_equals_q0_exp), run_time=1.0)
        self.wait(0.5)
        
        # Shift up the V(t) text to lie in its place
        top_position = q_equals_q0_exp.get_center()
        self.play(v_equals_v0_exp.animate.move_to(top_position), run_time=1.0)
        self.wait(0.5)
        
        # Change the graph to show a green curve, and simultaneously transform the Q_0 into V_0
        # V(t) discharging function: V(t) = V_0 e^(-t/RC)
        v0_value = q0_value  # V_0 = Q_0/C, but we'll use same value for simplicity
        
        def vt_discharge_function(t):
            return v0_value * np.exp(-t / rc_value)
        
        vt_graph = qt_axes.get_graph(
            vt_discharge_function,
            x_range=[0, 5],
            color=GREEN,
            stroke_width=3
        )
        vt_graph.fix_in_frame()
        
        # Update Q_0 label to V_0
        v0_graph_label = Tex("V_0", font_size=28, color=TEAL)
        v0_graph_label.fix_in_frame()
        v0_graph_label.move_to(q0_graph_label.get_center())
        
        # Update measureline position (same position, just different label)
        v0_dashed_line = q0_dashed_line.copy()
        v0_dashed_line.set_color(WHITE)
        
        self.play(
            ReplacementTransform(qt_graph, vt_graph),
            ReplacementTransform(q0_graph_label, v0_graph_label),
            ReplacementTransform(q0_dashed_line, v0_dashed_line),
            FadeOut(qt_glowdot),  # Fade out glowdot when transitioning to V(t)
            run_time=1.5
        )
        self.wait(0.5)
        
        # Update y-axis label from Q(t) to V(t)
        v_axis_label = Tex("V(t)", font_size=28, color=TEAL, isolate=["t"])
        v_axis_label.fix_in_frame()
        try:
            v_axis_label.set_color_by_tex("t", PURPLE_A)
        except:
            pass
        v_axis_label.move_to(q_axis_label.get_center())
        self.play(ReplacementTransform(q_axis_label, v_axis_label), run_time=0.5)
        self.wait(0.5)
        
        # ========== I(t) SECTION ==========
        # Write below the graph: I(t) = dQ(t)/dt
        i_equals_dq_dt = Tex(r"I(t) = \frac{dQ(t)}{dt}", font_size=36, color=WHITE, 
                             isolate=["I", "t", "Q", "d"])
        i_equals_dq_dt.fix_in_frame()
        try:
            i_equals_dq_dt.set_color_by_tex("I", RED_A)
            i_equals_dq_dt.set_color_by_tex("t", PURPLE_A)
            i_equals_dq_dt.set_color_by_tex("Q", vibrant_red)
        except:
            pass
        i_equals_dq_dt.next_to(vt_graph, DOWN, buff=0.8)
        self.play(FadeInByLetter(i_equals_dq_dt), run_time=1.0)
        self.wait(0.5)
        
        # Transform it to I(t) = d/dt Q_0 e^-t/RC
        i_equals_ddt_q0 = Tex(r"I(t) = \frac{d}{dt} Q_0 e^{-\frac{t}{RC}}", font_size=36, color=WHITE,
                             isolate=["I", "t", "Q_0", "RC", "d", "e"])
        i_equals_ddt_q0.fix_in_frame()
        try:
            i_equals_ddt_q0.set_color_by_tex("I", RED_A)
            i_equals_ddt_q0.set_color_by_tex("t", PURPLE_A)
            i_equals_ddt_q0.set_color_by_tex("Q_0", vibrant_red)
            i_equals_ddt_q0.set_color_by_tex("RC", GREEN)
        except:
            pass
        i_equals_ddt_q0.move_to(i_equals_dq_dt.get_center())
        self.play(ReplacementTransform(i_equals_dq_dt, i_equals_ddt_q0), run_time=1.5)
        self.wait(0.5)
        
        # Transform this to get Q_0 times (-1/RC) times e^-t/RC
        i_equals_q0_times = Tex(r"I(t) = Q_0 \left(-\frac{1}{RC}\right) e^{-\frac{t}{RC}}", font_size=36, color=WHITE,
                               isolate=["I", "t", "Q_0", "RC", "e", "1"])
        i_equals_q0_times.fix_in_frame()
        try:
            i_equals_q0_times.set_color_by_tex("I", RED_A)
            i_equals_q0_times.set_color_by_tex("t", PURPLE_A)
            i_equals_q0_times.set_color_by_tex("Q_0", vibrant_red)
            i_equals_q0_times.set_color_by_tex("RC", GREEN)
        except:
            pass
        i_equals_q0_times.move_to(i_equals_ddt_q0.get_center())
        self.play(ReplacementTransform(i_equals_ddt_q0, i_equals_q0_times), run_time=1.5)
        self.wait(0.5)
        
        # Transform this to get -V_0/R e^-t/RC
        i_equals_neg_v0_over_r = Tex(r"I(t) = -\frac{V_0}{R} e^{-\frac{t}{RC}}", font_size=36, color=WHITE,
                                     isolate=["I", "t", "V_0", "R", "RC", "e"])
        i_equals_neg_v0_over_r.fix_in_frame()
        try:
            i_equals_neg_v0_over_r.set_color_by_tex("I", RED_A)
            i_equals_neg_v0_over_r.set_color_by_tex("t", PURPLE_A)
            i_equals_neg_v0_over_r.set_color_by_tex("V_0", TEAL)
            i_equals_neg_v0_over_r.set_color_by_tex("R", PURPLE)
            i_equals_neg_v0_over_r.set_color_by_tex("RC", GREEN)
        except:
            pass
        i_equals_neg_v0_over_r.move_to(i_equals_q0_times.get_center())
        self.play(ReplacementTransform(i_equals_q0_times, i_equals_neg_v0_over_r), run_time=1.5)
        self.wait(0.5)
        
        # Transform it again to get -I_0 e^-t/RC
        i_equals_neg_i0 = Tex(r"I(t) = -I_0 e^{-\frac{t}{RC}}", font_size=36, color=WHITE,
                            isolate=["I", "t", "I_0", "RC", "e"])
        i_equals_neg_i0.fix_in_frame()
        try:
            i_equals_neg_i0.set_color_by_tex("I", RED_A)
            i_equals_neg_i0.set_color_by_tex("t", PURPLE_A)
            i_equals_neg_i0.set_color_by_tex("I_0", RED_A)
            i_equals_neg_i0.set_color_by_tex("RC", GREEN)
        except:
            pass
        i_equals_neg_i0.move_to(i_equals_neg_v0_over_r.get_center())
        self.play(ReplacementTransform(i_equals_neg_v0_over_r, i_equals_neg_i0), run_time=1.5)
        self.wait(0.5)
        
        # Fadeoutbyletter the V(t) equation, move this I(t) equation to this same place
        self.play(
            FadeOutByLetter(v_equals_v0_exp),
            i_equals_neg_i0.animate.move_to(top_position),
            run_time=1.5
        )
        self.wait(0.5)
        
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
        i_axis_label = Tex(r"|I(t)|", font_size=28, color=RED_A, isolate=["t"])
        i_axis_label.fix_in_frame()
        try:
            i_axis_label.set_color_by_tex("t", PURPLE_A)
        except:
            pass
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
        abs_i0_graph_label = Tex(r"|-I_0|", font_size=28, color=RED_A)
        abs_i0_graph_label.fix_in_frame()
        abs_i0_graph_label.next_to(i0_dashed_line, LEFT, buff=0.2)
        
        # Zero label at top of y-axis
        zero_label = Tex("0", font_size=24, color=WHITE)
        zero_label.fix_in_frame()
        zero_label.next_to(qt_axes.get_y_axis().get_end(), LEFT, buff=0.2)
        
        self.play(
            ReplacementTransform(vt_graph, it_graph),
            ReplacementTransform(v_axis_label, i_axis_label),
            ReplacementTransform(v0_dashed_line, i0_dashed_line),
            ReplacementTransform(v0_graph_label, abs_i0_graph_label),
            FadeIn(zero_label),
            run_time=1.5
        )
        self.wait(0.5)
        
        # Show the current arrows with labels exactly as was done in the RC2 scene, 
        # except make sure the arrows point in the opposite direction
        # Arrow 1: Upper left (where battery was) pointing downwards (opposite to RC2)
        left_arrow_start = wire_left_vertical.get_center() + np.array([-0.3, 0.5, 0])
        left_arrow_end = left_arrow_start + DOWN * 0.6
        left_arrow = Arrow(
            start=left_arrow_start,
            end=left_arrow_end,
            buff=0,
            color=RED_A,
            stroke_width=3
        ).set_color(RED_A)
        left_arrow.fix_in_frame()
        left_I_label = Tex("I", font_size=32, color=RED_A).set_color(RED_A)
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
        resistor_cap_I_label = Tex("I", font_size=32, color=RED_A).set_color(RED_A)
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
        bottom_I_label = Tex("I", font_size=32, color=RED_A).set_color(RED_A)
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
        )
        self.wait(1.0)
        
        # After a pause fade these out
        current_arrows_group = VGroup(
            left_arrow, left_I_label,
            resistor_cap_arrow, resistor_cap_I_label,
            bottom_arrow, bottom_I_label
        )
        self.play(FadeOut(current_arrows_group), run_time=0.5)
        self.wait(0.5)
        
        # ========== U(t) SECTION ==========
        # Write U(t) = ½ Q(t)V(t) below the graph
        u_equals_half_qv = Tex(r"U(t) = \frac{1}{2} Q(t) V(t)", font_size=36, color=WHITE,
                               isolate=["U", "t", "Q", "V", "1", "2"])
        u_equals_half_qv.fix_in_frame()
        try:
            u_equals_half_qv.set_color_by_tex("U", YELLOW)
            u_equals_half_qv.set_color_by_tex("t", PURPLE_A)
            u_equals_half_qv.set_color_by_tex("Q", vibrant_red)
            u_equals_half_qv.set_color_by_tex("V", TEAL)
        except:
            pass
        u_equals_half_qv.next_to(it_graph, DOWN, buff=0.8)
        self.play(FadeInByLetter(u_equals_half_qv), run_time=1.0)
        self.wait(0.5)
        
        # Transform it to ½ Q_0 V_0 times (e^-t/RC)^2
        u_equals_half_q0v0_times = Tex(r"U(t) = \frac{1}{2} Q_0 V_0 \left(e^{-\frac{t}{RC}}\right)^2", font_size=36, color=WHITE,
                                      isolate=["U", "t", "Q_0", "V_0", "RC", "e", "1", "2"])
        u_equals_half_q0v0_times.fix_in_frame()
        try:
            u_equals_half_q0v0_times.set_color_by_tex("U", YELLOW)
            u_equals_half_q0v0_times.set_color_by_tex("t", PURPLE_A)
            u_equals_half_q0v0_times.set_color_by_tex("Q_0", vibrant_red)
            u_equals_half_q0v0_times.set_color_by_tex("V_0", TEAL)
            u_equals_half_q0v0_times.set_color_by_tex("RC", GREEN)
        except:
            pass
        u_equals_half_q0v0_times.move_to(u_equals_half_qv.get_center())
        self.play(ReplacementTransform(u_equals_half_qv, u_equals_half_q0v0_times), run_time=1.5)
        self.wait(0.5)
        
        # Transform to U(t) = U_0 e^-t/RC (as per storyboard)
        u_equals_u0_exp = Tex(r"U(t) = U_0 e^{-\frac{t}{RC}}", font_size=36, color=WHITE,
                             isolate=["U", "t", "U_0", "RC", "e"])
        u_equals_u0_exp.fix_in_frame()
        try:
            u_equals_u0_exp.set_color_by_tex("U", YELLOW)
            u_equals_u0_exp.set_color_by_tex("t", PURPLE_A)
            u_equals_u0_exp.set_color_by_tex("U_0", YELLOW)
            u_equals_u0_exp.set_color_by_tex("RC", GREEN)
        except:
            pass
        u_equals_u0_exp.move_to(u_equals_half_q0v0_times.get_center())
        self.play(ReplacementTransform(u_equals_half_q0v0_times, u_equals_u0_exp), run_time=1.5)
        self.wait(0.5)
        
        # Fadeoutbyletter the I(t) equation, shift up the U(t) equation to its spot
        self.play(
            FadeOutByLetter(i_equals_neg_i0),
            u_equals_u0_exp.animate.move_to(top_position),
            run_time=1.5
        )
        self.wait(0.5)
        
        # Change the graph to show the U(t) graph
        # U(t) discharging function: U(t) = U_0 e^(-t/RC) (as per storyboard)
        u0_value = 0.5 * q0_value * v0_value  # U_0 = ½ Q_0 V_0
        
        def ut_discharge_function(t):
            return u0_value * np.exp(-t / rc_value)
        
        ut_graph = qt_axes.get_graph(
            ut_discharge_function,
            x_range=[0, 5],
            color=YELLOW,
            stroke_width=3
        )
        ut_graph.fix_in_frame()
        
        # Update y-axis label from |I(t)| to U(t)
        u_axis_label = Tex("U(t)", font_size=28, color=YELLOW, isolate=["t"])
        u_axis_label.fix_in_frame()
        try:
            u_axis_label.set_color_by_tex("t", PURPLE_A)
        except:
            pass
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
        u0_graph_label = Tex("U_0", font_size=28, color=YELLOW)
        u0_graph_label.fix_in_frame()
        u0_graph_label.next_to(u0_dashed_line, LEFT, buff=0.2)
        
        self.play(
            ReplacementTransform(it_graph, ut_graph),
            ReplacementTransform(i_axis_label, u_axis_label),
            ReplacementTransform(i0_dashed_line, u0_dashed_line),
            ReplacementTransform(abs_i0_graph_label, u0_graph_label),
            FadeOut(zero_label),
            run_time=1.5
        )
        self.wait(1.0)
        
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
        self.play(FadeOut(all_mobjects), run_time=2.0)
        self.wait(0.5)

