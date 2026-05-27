from manimlib import *
import numpy as np
from manimlib.utils.rate_functions import linear


class RC7(InteractiveScene):
    def construct(self):
        # Set up camera and lighting
        self.camera.light_source.move_to(np.array([8, 6, 8]))
        self.camera.frame.reorient(0, 0, 0, (0.0, 0, 0.00), 8.00)
        self.camera.frame.set_focal_distance(100)
        
        # Color definitions
        vibrant_red = "#E63946"
        vibrant_blue = "#219EBC"
        
        # ========== LEFT SIDE: CHARGING AND DISCHARGING EQUATIONS ==========
        
        # Subheading "Charging"
        charging_subheading = TexText("Charging", font_size=40, color=WHITE)
        charging_subheading.fix_in_frame()
        charging_subheading.move_to(np.array([-4.5, 3.0, 0]))
        self.play(FadeInByLetter(charging_subheading), run_time=1.0)
        self.wait(0.5)
        
        # Charging equations
        q_charging_eq = Tex(r"Q(t) = Q_0 \left(1 - e^{-\frac{t}{RC}}\right)", font_size=32, color=WHITE,
                           isolate=["Q", "t", "Q_0", "RC", "e"])
        q_charging_eq.fix_in_frame()
        try:
            q_charging_eq.set_color_by_tex("Q", vibrant_red)
            q_charging_eq.set_color_by_tex("t", PURPLE_A)
            q_charging_eq.set_color_by_tex("Q_0", vibrant_red)
            q_charging_eq.set_color_by_tex("RC", GREEN)
        except:
            pass
        q_charging_eq.next_to(charging_subheading, DOWN, buff=0.4)
        q_charging_eq.align_to(charging_subheading, LEFT)
        
        v_charging_eq = Tex(r"V(t) = V_0 \left(1 - e^{-\frac{t}{RC}}\right)", font_size=32, color=WHITE,
                           isolate=["V", "t", "V_0", "RC", "e"])
        v_charging_eq.fix_in_frame()
        try:
            v_charging_eq.set_color_by_tex("V", TEAL)
            v_charging_eq.set_color_by_tex("t", PURPLE_A)
            v_charging_eq.set_color_by_tex("V_0", TEAL)
            v_charging_eq.set_color_by_tex("RC", GREEN)
        except:
            pass
        v_charging_eq.next_to(q_charging_eq, DOWN, buff=0.3)
        v_charging_eq.align_to(charging_subheading, LEFT)
        
        i_charging_eq = Tex(r"I(t) = I_0 e^{-\frac{t}{RC}}", font_size=32, color=WHITE,
                           isolate=["I", "t", "I_0", "RC", "e"])
        i_charging_eq.fix_in_frame()
        try:
            i_charging_eq.set_color_by_tex("I", RED_A)
            i_charging_eq.set_color_by_tex("t", PURPLE_A)
            i_charging_eq.set_color_by_tex("I_0", RED_A)
            i_charging_eq.set_color_by_tex("RC", GREEN)
        except:
            pass
        i_charging_eq.next_to(v_charging_eq, DOWN, buff=0.3)
        i_charging_eq.align_to(charging_subheading, LEFT)
        
        u_charging_eq = Tex(r"U(t) = U_0 \left(1 - e^{-\frac{t}{RC}}\right)^2", font_size=32, color=WHITE,
                           isolate=["U", "t", "U_0", "RC", "e"])
        u_charging_eq.fix_in_frame()
        try:
            u_charging_eq.set_color_by_tex("U", YELLOW)
            u_charging_eq.set_color_by_tex("t", PURPLE_A)
            u_charging_eq.set_color_by_tex("U_0", YELLOW)
            u_charging_eq.set_color_by_tex("RC", GREEN)
        except:
            pass
        u_charging_eq.next_to(i_charging_eq, DOWN, buff=0.3)
        u_charging_eq.align_to(charging_subheading, LEFT)
        
        self.play(
            FadeInByLetter(q_charging_eq),
            FadeInByLetter(v_charging_eq),
            FadeInByLetter(i_charging_eq),
            FadeInByLetter(u_charging_eq),
            run_time=2.0
        )
        self.wait(0.5)
        
        # Subheading "Discharging"
        discharging_subheading = TexText("Discharging", font_size=40, color=WHITE)
        discharging_subheading.fix_in_frame()
        discharging_subheading.next_to(u_charging_eq, DOWN, buff=0.5)
        discharging_subheading.align_to(charging_subheading, LEFT)
        self.play(FadeInByLetter(discharging_subheading), run_time=1.0)
        self.wait(0.5)
        
        # Discharging equations
        q_discharging_eq = Tex(r"Q(t) = Q_0 e^{-\frac{t}{RC}}", font_size=32, color=WHITE,
                              isolate=["Q", "t", "Q_0", "RC", "e"])
        q_discharging_eq.fix_in_frame()
        try:
            q_discharging_eq.set_color_by_tex("Q", vibrant_red)
            q_discharging_eq.set_color_by_tex("t", PURPLE_A)
            q_discharging_eq.set_color_by_tex("Q_0", vibrant_red)
            q_discharging_eq.set_color_by_tex("RC", GREEN)
        except:
            pass
        q_discharging_eq.next_to(discharging_subheading, DOWN, buff=0.4)
        q_discharging_eq.align_to(charging_subheading, LEFT)
        
        v_discharging_eq = Tex(r"V(t) = V_0 e^{-\frac{t}{RC}}", font_size=32, color=WHITE,
                              isolate=["V", "t", "V_0", "RC", "e"])
        v_discharging_eq.fix_in_frame()
        try:
            v_discharging_eq.set_color_by_tex("V", TEAL)
            v_discharging_eq.set_color_by_tex("t", PURPLE_A)
            v_discharging_eq.set_color_by_tex("V_0", TEAL)
            v_discharging_eq.set_color_by_tex("RC", GREEN)
        except:
            pass
        v_discharging_eq.next_to(q_discharging_eq, DOWN, buff=0.3)
        v_discharging_eq.align_to(charging_subheading, LEFT)
        
        i_discharging_eq = Tex(r"|I(t)| = |-I_0| e^{-\frac{t}{RC}}", font_size=32, color=WHITE,
                              isolate=["I", "t", "I_0", "RC", "e"])
        i_discharging_eq.fix_in_frame()
        try:
            i_discharging_eq.set_color_by_tex("I", RED_A)
            i_discharging_eq.set_color_by_tex("t", PURPLE_A)
            i_discharging_eq.set_color_by_tex("I_0", RED_A)
            i_discharging_eq.set_color_by_tex("RC", GREEN)
        except:
            pass
        i_discharging_eq.next_to(v_discharging_eq, DOWN, buff=0.3)
        i_discharging_eq.align_to(charging_subheading, LEFT)
        
        u_discharging_eq = Tex(r"U(t) = U_0 e^{-\frac{t}{RC}}", font_size=32, color=WHITE,
                              isolate=["U", "t", "U_0", "RC", "e"])
        u_discharging_eq.fix_in_frame()
        try:
            u_discharging_eq.set_color_by_tex("U", YELLOW)
            u_discharging_eq.set_color_by_tex("t", PURPLE_A)
            u_discharging_eq.set_color_by_tex("U_0", YELLOW)
            u_discharging_eq.set_color_by_tex("RC", GREEN)
        except:
            pass
        u_discharging_eq.next_to(i_discharging_eq, DOWN, buff=0.3)
        u_discharging_eq.align_to(charging_subheading, LEFT)
        
        self.play(
            FadeInByLetter(q_discharging_eq),
            FadeInByLetter(v_discharging_eq),
            FadeInByLetter(i_discharging_eq),
            FadeInByLetter(u_discharging_eq),
            run_time=2.0
        )
        self.wait(1.0)
        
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
        self.play(*rc_flash_animations, run_time=1.5)
        self.wait(0.5)
        
        # Write τ = RC in larger font below last discharging equation
        tau_equals_rc = Tex(r"\tau = RC", font_size=48, color=WHITE,
                           isolate=["\\tau", "R", "C"])
        tau_equals_rc.fix_in_frame()
        try:
            tau_equals_rc.set_color_by_tex("\\tau", GREEN)
            tau_equals_rc.set_color_by_tex("R", PURPLE)
            tau_equals_rc.set_color_by_tex("C", BLUE_B)
        except:
            pass
        tau_equals_rc.next_to(u_discharging_eq, DOWN, buff=0.5)
        tau_equals_rc.align_to(charging_subheading, LEFT)
        self.play(FadeInByLetter(tau_equals_rc), run_time=1.0)
        self.wait(0.5)
        
        # Write "time to charge depends on this only" below τ = RC
        time_depends_text = TexText("time to charge depends on this only", font_size=28, color=WHITE)
        time_depends_text.fix_in_frame()
        time_depends_text.next_to(tau_equals_rc, DOWN, buff=0.4)
        time_depends_text.align_to(charging_subheading, LEFT)
        self.play(FadeInByLetter(time_depends_text), run_time=1.5)
        self.wait(0.5)
        
        # FlashAround RC in τ = RC equation and simultaneously in all 8 equations
        # Create flash animations for all equations plus tau_equals_rc
        all_flash_animations = []
        for eq in all_equations:
            all_flash_animations.append(FlashAround(eq, color=YELLOW, stroke_width=3, run_time=0.3))
        all_flash_animations.append(FlashAround(tau_equals_rc, color=YELLOW, stroke_width=5, run_time=1.5))
        
        self.play(*all_flash_animations, run_time=1.5)
        self.wait(1.0)
        
        # ========== RIGHT SIDE: LECTURE REFERENCES AND VOLTAGE GRAPHS ==========
        
        # Write "Lecture 9: Capacitance"
        lecture9_text = TexText("Lecture 9: Capacitance", font_size=36, color=WHITE)
        lecture9_text.fix_in_frame()
        lecture9_text.move_to(np.array([3.5, 3.0, 0]))
        self.play(FadeInByLetter(lecture9_text), run_time=1.0)
        self.wait(0.3)
        
        # Write "Lecture 10: Capacitor Energy" below
        lecture10_text = TexText("Lecture 10: Capacitor Energy", font_size=36, color=WHITE)
        lecture10_text.fix_in_frame()
        lecture10_text.next_to(lecture9_text, DOWN, buff=0.4)
        lecture10_text.align_to(lecture9_text, LEFT)
        self.play(FadeInByLetter(lecture10_text), run_time=1.0)
        self.wait(0.3)
        
        # Write "This lecture: Charging and discharging an RC circuit"
        this_lecture_text = TexText("This lecture: Charging and discharging an RC circuit", font_size=36, color=WHITE)
        this_lecture_text.fix_in_frame()
        this_lecture_text.next_to(lecture10_text, DOWN, buff=0.4)
        this_lecture_text.align_to(lecture9_text, LEFT)
        self.play(FadeInByLetter(this_lecture_text), run_time=1.5)
        self.wait(1.0)
        
        # Fade in "Battery Voltage (DC):"
        dc_title = TexText("Battery Voltage (DC):", font_size=32, color=WHITE)
        dc_title.fix_in_frame()
        dc_title.next_to(this_lecture_text, DOWN, buff=0.6)
        dc_title.align_to(lecture9_text, LEFT)
        self.play(FadeInByLetter(dc_title), run_time=1.0)
        self.wait(0.5)
        
        # Draw graph of V vs t with V = V_0 (straight horizontal line)
        graph_origin = dc_title.get_center() + np.array([0, -1.5, 0])
        graph_width = 4.5  # Made bigger
        graph_height = 2.5  # Made bigger
        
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
        t_label = Tex("t", font_size=24, color=PURPLE_A)
        t_label.fix_in_frame()
        t_label.next_to(voltage_axes.get_x_axis().get_end(), DOWN, buff=0.2)
        
        v_label = Tex("V", font_size=24, color=TEAL)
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
        v0_label = Tex("V_0", font_size=20, color=TEAL)
        v0_label.fix_in_frame()
        v0_label.next_to(voltage_axes.coords_to_point(0, v0_value), LEFT, buff=0.2)
        
        self.play(
            DrawBorderThenFill(voltage_axes),
            FadeIn(t_label),
            FadeIn(v_label),
            DrawBorderThenFill(dc_voltage_graph),
            FadeIn(v0_label),
            run_time=1.5
        )
        self.wait(1.0)
        
        # Transform title to "Alternating Voltage (AC):" and redraw curve as sinusoid
        ac_title = TexText("Alternating Voltage (AC):", font_size=32, color=WHITE)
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
        
        self.play(
            ReplacementTransform(dc_title, ac_title),
            ReplacementTransform(dc_voltage_graph, ac_voltage_graph_shifted),
            run_time=1.5
        )
        self.wait(0.5)
        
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
            phase_tracker.animate.set_value(4 * np.pi),  # Two full cycles
            run_time=8.0,
            rate_func=linear
        )
        self.wait(1.0)
        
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
            voltage_axes, t_label, v_label, v0_label, final_ac_graph
        )
        
        self.play(FadeOut(all_mobjects), run_time=2.0)
        self.wait(0.5)

