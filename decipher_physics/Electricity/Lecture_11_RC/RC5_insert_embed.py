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
        v_cap_label = Tex(r"V", font_size=32, color=WHITE)
        v_cap_label.fix_in_frame()
        v_cap_label.set_color(TEAL)
        v_cap_label.next_to(circuit_capacitor, LEFT, buff=0.3)
        
        v_r_label = Tex(r"V_R", font_size=32, color=WHITE)
        v_r_label.fix_in_frame()
        v_r_label[0].set_color(TEAL)
        v_r_label[1].set_color(PURPLE)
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
        
        charge_label = TexText("Charge $Q(t)$", font_size=32, color=WHITE)
        charge_label.fix_in_frame()
        charge_label.set_color(vibrant_red)
        charge_label[8].set_color(PURPLE_A)
        charge_label.next_to(we_want_text, DOWN, buff=0.3)
        charge_label.align_to(we_want_text, LEFT)
        
        voltage_label = TexText("Voltage $V(t)$", font_size=32, color=WHITE)
        voltage_label.fix_in_frame()
        voltage_label.set_color(TEAL)
        voltage_label[9].set_color(PURPLE_A)
        voltage_label.next_to(charge_label, DOWN, buff=0.3)
        voltage_label.align_to(we_want_text, LEFT)
        
        energy_label = TexText("Energy $U(t)$", font_size=32, color=WHITE)
        energy_label.fix_in_frame()
        energy_label.set_color(YELLOW)
        energy_label[8].set_color(PURPLE_A)
        energy_label.next_to(voltage_label, DOWN, buff=0.3)
        energy_label.align_to(we_want_text, LEFT)
        
        current_label = TexText("Current $I(t)$", font_size=32, color=WHITE)
        current_label.fix_in_frame()
        current_label.set_color(RED_A)
        current_label[8].set_color(PURPLE_A)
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
        v_plus_vr_eq = Tex(r"V(t) + V_R = 0", font_size=36, color=WHITE)
        v_plus_vr_eq.fix_in_frame()
        v_plus_vr_eq[0:2].set_color(TEAL)  # V(t)
        v_plus_vr_eq[2].set_color(PURPLE_A)  # t
        v_plus_vr_eq[4:6].set_color(TEAL)  # V_R
        v_plus_vr_eq[5].set_color(PURPLE)  # R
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
        v_equals_minus_vr = Tex(r"V(t) = -V_R", font_size=36, color=WHITE)
        v_equals_minus_vr.fix_in_frame()
        v_equals_minus_vr[0:2].set_color(TEAL)  # V(t)
        v_equals_minus_vr[2].set_color(PURPLE_A)  # t
        v_equals_minus_vr[4:6].set_color(TEAL)  # V_R
        v_equals_minus_vr[5].set_color(PURPLE)  # R
        v_equals_minus_vr.move_to(v_plus_vr_eq.get_center())
        self.play(ReplacementTransform(v_plus_vr_eq, v_equals_minus_vr), run_time=1.5)
        self.wait(0.5)
        
        # Transform to V(t) = -I(t)R
        v_equals_minus_ir = Tex(r"V(t) = -I(t) R", font_size=36, color=WHITE)
        v_equals_minus_ir.fix_in_frame()
        v_equals_minus_ir[0:2].set_color(TEAL)  # V(t)
        v_equals_minus_ir[2].set_color(PURPLE_A)  # t
        v_equals_minus_ir[4:6].set_color(RED_A)  # I(t)
        v_equals_minus_ir[5].set_color(PURPLE_A)  # t
        v_equals_minus_ir[7].set_color(PURPLE)  # R
        v_equals_minus_ir.move_to(v_equals_minus_vr.get_center())
        self.play(ReplacementTransform(v_equals_minus_vr, v_equals_minus_ir), run_time=1.5)
        self.wait(0.5)
        
        # Transform to Q(t)/C = -RdQ(t)/dt
        q_over_c_equals = Tex(r"\frac{Q(t)}{C} = -R \frac{dQ(t)}{dt}", font_size=36, color=WHITE)
        q_over_c_equals.fix_in_frame()
        q_over_c_equals[1:3].set_color(vibrant_red)  # Q(t)
        q_over_c_equals[2].set_color(PURPLE_A)  # t
        q_over_c_equals[4].set_color(BLUE_B)  # C
        q_over_c_equals[7].set_color(PURPLE)  # R
        q_over_c_equals[9:11].set_color(vibrant_red)  # Q(t)
        q_over_c_equals[10].set_color(PURPLE_A)  # t
        q_over_c_equals[12].set_color(PURPLE_A)  # t
        q_over_c_equals.move_to(v_equals_minus_ir.get_center())
        self.play(ReplacementTransform(v_equals_minus_ir, q_over_c_equals), run_time=1.5)
        self.wait(0.5)
        
        # Transform to dQ(t)/dt = -1/RC Q(t)
        dq_dt_equals = Tex(r"\frac{dQ(t)}{dt} = -\frac{1}{RC} Q(t)", font_size=36, color=WHITE)
        dq_dt_equals.fix_in_frame()
        dq_dt_equals[1:3].set_color(vibrant_red)  # Q(t)
        dq_dt_equals[2].set_color(PURPLE_A)  # t
        dq_dt_equals[4].set_color(PURPLE_A)  # t
        dq_dt_equals[8].set_color(PURPLE)  # R
        dq_dt_equals[9].set_color(BLUE_B)  # C
        dq_dt_equals[11:13].set_color(vibrant_red)  # Q(t)
        dq_dt_equals[12].set_color(PURPLE_A)  # t
        dq_dt_equals.move_to(q_over_c_equals.get_center())
        self.play(ReplacementTransform(q_over_c_equals, dq_dt_equals), run_time=1.5)
        self.wait(0.5)
        
        # FlashAround Q(t) in dQ/dt and on right hand side
        q_in_dq_dt = dq_dt_equals[1:3]  # Q(t) in numerator
        q_on_right = dq_dt_equals[11:13]  # Q(t) on right
        self.play(
            FlashAround(q_in_dq_dt, color=YELLOW, stroke_width=5, run_time=1.0),
            FlashAround(q_on_right, color=YELLOW, stroke_width=5, run_time=1.0)
        )
        self.wait(0.5)
        
        # Transform to 1/Q(t) dQ(t) = 1/RC dt
        one_over_q_dq = Tex(r"\frac{1}{Q(t)} dQ(t) = \frac{1}{RC} dt", font_size=36, color=WHITE)
        one_over_q_dq.fix_in_frame()
        one_over_q_dq[2:4].set_color(vibrant_red)  # Q(t)
        one_over_q_dq[3].set_color(PURPLE_A)  # t
        one_over_q_dq[5:7].set_color(vibrant_red)  # Q(t)
        one_over_q_dq[6].set_color(PURPLE_A)  # t
        one_over_q_dq[10].set_color(PURPLE)  # R
        one_over_q_dq[11].set_color(BLUE_B)  # C
        one_over_q_dq[13].set_color(PURPLE_A)  # t
        one_over_q_dq.move_to(dq_dt_equals.get_center())
        self.play(ReplacementTransform(dq_dt_equals, one_over_q_dq), run_time=1.5)
        self.wait(0.5)
        
        # Transform to ∫ 1/Q(t) dQ(t) = ∫ 1/RC dt
        int_one_over_q = Tex(r"\int \frac{1}{Q(t)} dQ(t) = \int \frac{1}{RC} dt", font_size=36, color=WHITE)
        int_one_over_q.fix_in_frame()
        int_one_over_q[2:4].set_color(vibrant_red)  # Q(t)
        int_one_over_q[3].set_color(PURPLE_A)  # t
        int_one_over_q[5:7].set_color(vibrant_red)  # Q(t)
        int_one_over_q[6].set_color(PURPLE_A)  # t
        int_one_over_q[11].set_color(PURPLE)  # R
        int_one_over_q[12].set_color(BLUE_B)  # C
        int_one_over_q[14].set_color(PURPLE_A)  # t
        int_one_over_q.move_to(one_over_q_dq.get_center())
        self.play(ReplacementTransform(one_over_q_dq, int_one_over_q), run_time=1.5)
        self.wait(1.0)
        
        # Transform to ln|Q(t)| = t/RC + a
        ln_q_equals = Tex(r"\ln|Q(t)| = \frac{t}{RC} + a", font_size=36, color=WHITE)
        ln_q_equals.fix_in_frame()
        ln_q_equals[2:4].set_color(vibrant_red)  # Q(t)
        ln_q_equals[3].set_color(PURPLE_A)  # t
        ln_q_equals[7].set_color(PURPLE_A)  # t
        ln_q_equals[9].set_color(PURPLE)  # R
        ln_q_equals[10].set_color(BLUE_B)  # C
        ln_q_equals.move_to(int_one_over_q.get_center())
        self.play(ReplacementTransform(int_one_over_q, ln_q_equals), run_time=1.5)
        self.wait(1.0)
        
        # Transform to Q(t) = e^(-t/RC + a)
        q_equals_exp = Tex(r"Q(t) = e^{-\frac{t}{RC} + a}", font_size=36, color=WHITE)
        q_equals_exp.fix_in_frame()
        q_equals_exp[0:2].set_color(vibrant_red)  # Q(t)
        q_equals_exp[2].set_color(PURPLE_A)  # t
        q_equals_exp[6].set_color(PURPLE_A)  # t
        q_equals_exp[8].set_color(PURPLE)  # R
        q_equals_exp[9].set_color(BLUE_B)  # C
        q_equals_exp.move_to(ln_q_equals.get_center())
        self.play(ReplacementTransform(ln_q_equals, q_equals_exp), run_time=1.5)
        self.wait(0.5)
        
        # Transform to Q(t) = Be^-t/RC
        q_equals_b_exp = Tex(r"Q(t) = B e^{-\frac{t}{RC}}", font_size=36, color=WHITE)
        q_equals_b_exp.fix_in_frame()
        q_equals_b_exp[0:2].set_color(vibrant_red)  # Q(t)
        q_equals_b_exp[2].set_color(PURPLE_A)  # t
        q_equals_b_exp[4].set_color(YELLOW)  # B
        q_equals_b_exp[7].set_color(PURPLE_A)  # t
        q_equals_b_exp[9].set_color(PURPLE)  # R
        q_equals_b_exp[10].set_color(BLUE_B)  # C
        q_equals_b_exp.move_to(q_equals_exp.get_center())
        self.play(ReplacementTransform(q_equals_exp, q_equals_b_exp), run_time=1.5)
        self.wait(0.5)
        
        # Write "Initial conditions:" below
        initial_conditions = TexText(r"\underline{Initial conditions}", font_size=32, color=WHITE)
        initial_conditions.fix_in_frame()
        initial_conditions.next_to(q_equals_b_exp, DOWN, buff=0.4)
        
        # Write "t=0, Q = Q_0" below that
        at_t_zero = Tex(r"t = 0, \quad Q = Q_0", font_size=32, color=WHITE)
        at_t_zero.fix_in_frame()
        at_t_zero[0].set_color(PURPLE_A)  # t
        at_t_zero[4].set_color(vibrant_red)  # Q
        at_t_zero[6:8].set_color(vibrant_red)  # Q_0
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
        q0_equals_b_e0 = Tex(r"Q_0 = B e^{0}", font_size=32, color=WHITE)
        q0_equals_b_e0.fix_in_frame()
        q0_equals_b_e0[0:2].set_color(vibrant_red)  # Q_0
        q0_equals_b_e0[4].set_color(YELLOW)  # B
        q0_equals_b_e0.move_to(q_equals_b_exp_copy.get_center())
        self.play(ReplacementTransform(q_equals_b_exp_copy, q0_equals_b_e0), run_time=1.0)
        self.wait(0.5)
        
        # Transform to Q_0 = B
        q0_equals_b = Tex(r"Q_0 = B", font_size=32, color=WHITE)
        q0_equals_b.fix_in_frame()
        q0_equals_b[0:2].set_color(vibrant_red)  # Q_0
        q0_equals_b[4].set_color(YELLOW)  # B
        q0_equals_b.move_to(q0_equals_b_e0.get_center())
        self.play(ReplacementTransform(q0_equals_b_e0, q0_equals_b), run_time=1.0)
        self.wait(0.5)
        
        # Transform main equation to Q(t) = Q_0 e^-t/RC
        q_equals_q0_exp = Tex(r"Q(t) = Q_0 e^{-\frac{t}{RC}}", font_size=36, color=WHITE)
        q_equals_q0_exp.fix_in_frame()
        q_equals_q0_exp[0:2].set_color(vibrant_red)  # Q(t)
        q_equals_q0_exp[2].set_color(PURPLE_A)  # t
        q_equals_q0_exp[5:7].set_color(vibrant_red)  # Q_0
        q_equals_q0_exp[9].set_color(PURPLE_A)  # t
        q_equals_q0_exp[11].set_color(PURPLE)  # R
        q_equals_q0_exp[12].set_color(BLUE_B)  # C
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
        
        # Shift up final equation to near the top of the page
        self.play(
            q_equals_q0_exp.animate.move_to(np.array([0, 3.0, 0])),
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
        t_axis_label = Tex("t", font_size=28, color=WHITE)
        t_axis_label.fix_in_frame()
        t_axis_label[0].set_color(PURPLE_A)
        t_axis_label.next_to(qt_axes.get_x_axis().get_end(), DOWN, buff=0.2)
        
        q_axis_label = Tex("Q(t)", font_size=28, color=WHITE)
        q_axis_label.fix_in_frame()
        q_axis_label.set_color(vibrant_red)
        q_axis_label[1].set_color(PURPLE_A)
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
        q0_graph_label = Tex("Q_0", font_size=28, color=WHITE)
        q0_graph_label.fix_in_frame()
        q0_graph_label[0:2].set_color(vibrant_red)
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
        self.embed()

