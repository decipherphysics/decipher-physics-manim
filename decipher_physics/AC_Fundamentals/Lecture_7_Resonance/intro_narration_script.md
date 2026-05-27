# Resonance Lecture — Intro Narration (Concise) + Animation Suggestions

All suggested animations use only content that already appears in `resonance.py` (Resonance1 or Resonance2).

---

## 1. Radio intuition

**Narration:**  
When you tune a radio, one station comes in loud and clear while the rest fade. The antenna is actually receiving *all* frequencies at once. So how does the radio pick out one signal from that mixture? The answer is **resonance**.

**Suggested animations (resonance.py):**
- **Multi-frequency mixture:** Fade in several voltage curves one by one (different ω) on the V vs t axes — same idea as Resonance1 “multi-frequency voltages” (multiple `axes_vi.get_graph(..., lambda t, o=om, a=amp: a * np.sin(o * t), ...)` FadeIn).
- **“All at once” / “one signal”:** Fade out the individual curves; fade in the **superposition** curve and the **“Radio Antenna”** title + underline (Resonance1: `radio_antenna_text`, `radio_antenna_text_ul`, `superposition_curve` — DrawBorderThenFill + ShowCreation).
- **Picking one:** Replace title with **“Resistor Circuit”** and show the **resistive current** (same messy shape as voltage). Then transform title to **“RLC circuit”** and fade in the **RLC current** (clean sine) on the same axes — resistor vs RLC current comparison (Resonance1: `resistor_title` → `rlc_title`, `current_resistor_curve` FadeOut, `current_rlc_curve` FadeIn).

---

## 2. What’s inside the radio

**Narration:**  
Inside the radio is an **AC RLC circuit**. The dial adjusts a **capacitor** in that circuit. Changing the capacitance makes the circuit respond strongly to **one frequency** and suppress the others.

**Suggested animations:**
- **RLC circuit:** Draw in the **series RLC circuit** (AC source, capacitor, resistor, inductor and wires) — Resonance1 `rlc_circuit` built around `circuit_center_rlc`, `DrawBorderThenFillVGroup(rlc_circuit)`.
- **Dial = capacitor:** Either highlight the capacitor in the circuit (e.g. SurroundingRectangle on capacitor) or show **sliders** (Resonance2) with the **C (Capacitance)** slider emphasized.
- **One frequency strong:** Show the **|I| vs ω resonance curve** (peak at ω₀) and/or the **ω₀ tick and label** on the x-axis — Resonance1 `resonance_curve` + `tick_I` / `omega_0_label_I`, or Resonance2 enlarged graph with `resonance_curve2`, `tick_omega0_I`, `omega_0_label_I2`.

---

## 3. Equations and why they feel mysterious

**Narration:**  
You may have seen **ω₀ = 1/√(LC)** or that resonance happens when **X_L = X_C**. For many students that still feels mysterious: why does the frequency depend on L and C, and what does it mean physically? And why is it so useful?

**Suggested animations:**
- **Equations:** Fade in Tex for **ω₀ = 1/√(LC)** and/or **Z = √(R² + (X_L − X_C)²)** with highlights on X_L and X_C (Resonance1 Z definition, or Resonance2 “Resonant frequency” / “Bandwidth” equation blocks).
- **Physical meaning:** Fade in **“Capacitor / Electric Field ⇔ Energy ⇔ Inductor / Magnetic Field”** above the graph (Resonance1: `cap_label`, `energy_label`, `ind_label`, `leftright_arrow`).
- **Optional:** Short cut to **3D capacitor** and **3D inductor** (field lines, charging) or to **V(t) and I(t)** with a moving **glowdot** on the curve (Resonance1).

---

## 4. What this video will do

**Narration:**  
In this video we build a **clear, visual** picture of AC resonance. First, how **inductors and capacitors** respond to different frequencies. Then how **energy oscillates** between electric and magnetic fields and why that gives resonance. Finally, how **resonance, bandwidth, and quality factor** let us build **filters** — circuits that select particular frequencies.

**Suggested animations:**
- **Inductors/capacitors and frequency:** **Resistance / Capacitance / Inductance** column titles (Resonance1: `title_R`, `title_C`, `title_L` + underlines), or the **X_L = ωL** and **X_C = 1/(ωC)** boxes with inductor/capacitor headings (Resonance1 rectangles + `inductor_heading`, `capacitor_heading`, `eq_X_L`, `eq_X_C`).
- **Energy oscillates:** Same **Capacitor ⇔ Energy ⇔ Inductor** graphic, or the animation where the **capacitor and inductor uncharge then charge again** (Resonance1 `UpdateFromAlphaFunc` uncharge/charge).
- **Bandwidth and Q / filters:** **“Bandwidth”** heading + underline; **half-power measure line** and **Δω** label on the |I| vs ω graph; **ω₁, ω₂** verticals; then **“Q Factor”** and **Q = ω₀/Δω** (Resonance2: `bandwidth_heading`, `bandwidth_heading_ul`, half_power_group / measure line, `eq_delta_omega`, `eq_delta_RL`, `q_heading`, `eq_Q_final`). Optionally end on **Resonance3 summary** (RLC circuit, ω₀, bandwidth, Q bullets).

---

## Animation reference summary (resonance.py)

| Idea | Where in resonance.py |
|------|------------------------|
| Multiple frequencies → superposition | Resonance1: voltage_multi (FadeIn each), then FadeOut + superposition_curve + Radio Antenna text |
| Resistor vs RLC current (messy vs clean) | Resonance1: resistor_title → rlc_title, current_resistor_curve, current_rlc_curve |
| Series RLC circuit diagram | Resonance1: rlc_circuit (DrawBorderThenFillVGroup) |
| |I| vs ω curve + ω₀ tick/label | Resonance1: resonance_curve, tick_I, omega_0_label_I; or Resonance2: enlarged axes_I2, resonance_curve2, tick_omega0_I, omega_0_label_I2 |
| Z, X_L, X_C equations | Resonance1: eq_V_IZ, z_def_line, eq_X_L, eq_X_C, rect_X_L, rect_X_C |
| Capacitor ⇔ Energy ⇔ Inductor | Resonance1: cap_label, energy_label, ind_label, leftright_arrow |
| 3D capacitor / inductor | Resonance1: capacitor_3d_group, inductor_cylinder, field lines, coil |
| R, C, L columns / Reactance | Resonance1: title_R/C/L, underlines, reactance_text |
| Bandwidth Δω, measure line, Q | Resonance2: bandwidth_heading, half_power_group, eq_delta_omega, eq_delta_RL, q_heading, eq_Q_final |
| Summary (all in one) | Resonance3: Summary title, RLC circuit, bullets 1–4, graph with measure line |

---

*Script is deliberately short so each line can be timed to the suggested animations. Adjust phrasing to match your voiceover style.*
