---
subject: "Analog Electronics"
topic: 6
status: complete
tags:
  - ec
  - analog-electronics
---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[05-Clipper-Circuits|← Previous]] | [[07-Zener-Diode-Circuits|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 6. Clamper Circuits

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Clamper Circuits))
    Basic Topologies
      Positive Clamper
      Negative Clamper
      Biased Clampers Positive and Negative
    Time-Domain Dynamics
      RC Time Constant Requirement
      Charging and Discharging Phases
    Practical and Special Variants
      "Diode Forward Drop $$V_\gamma$$"
      Zener Diode Clampers
      Non-Sinusoidal Inputs Square and Triangular
    Analysis and Comparison
      Output Waveform Sketching Procedure
      Clipper vs Clamper Comparison
```

## 6.1 Positive Clampers

A **clamper circuit** (also known as a **DC restorer** or **baseline stabilizer**) shifts an entire periodic AC waveform vertically upward or downward by adding a controlled DC level, **without altering the peak-to-peak amplitude or shape** of the input signal. Unlike a clipper (which slices off peaks), a clamper preserves the full peak-to-peak excursion $V_{\text{pp}}$ and pins either the negative peak or the positive peak to a desired reference potential.

Every basic clamper requires three passive/nonlinear components:
1. A **series energy-storage capacitor $C$** connected directly between the input source $v_{\text{in}}(t)$ and the output node.
2. A **shunt diode $D$** connected across the output terminals.
3. A **shunt load/bleeder resistor $R$** in parallel with the diode.

![Figure 6.1](./assets/Figure-6.1.png)
> *Figure 6.1: Unbiased positive clamper (ideal diode model): (a) circuit schematic with capacitor $C$, upward-pointing shunt diode $D$, and resistor $R$; (b) charging state during the negative input peak ($v_{\text{in}} = -V_m$, $D$ ON, $v_C = V_m$); and (c) steady-state input $v_{\text{in}}(t)$ vs upward-shifted output $v_{\text{out}}(t) = v_{\text{in}}(t) + V_m$ pinned at $0\text{ V}$.*

### Circuit Operation (Ideal Diode, $V_\gamma = 0$)

In an **unbiased positive clamper**, the diode anode connects to ground and its cathode connects to the output node (pointing upward):

1. **Negative Input Excursion ($v_{\text{in}} < 0$ — Capacitor Charging Phase):**
   When $v_{\text{in}}(t)$ goes negative, the cathode of $D$ is pulled below ground, forward-biasing $D$ (closed switch). Assuming negligible diode forward resistance ($R_f \to 0$), the capacitor $C$ charges rapidly to the negative peak magnitude $V_{m-}$ (with positive polarity on the right/output plate and negative polarity on the left/input plate):
   $$v_C = V_{m-}$$
   During this peak charging instant ($v_{\text{in}} = -V_{m-}$), the output is clamped to $v_{\text{out}} = 0\text{ V}$.

2. **Positive Input Excursion ($v_{\text{in}} > -V_{m-}$ — Diode OFF Phase):**
   Once $v_{\text{in}}(t)$ rises above its negative minimum $-V_{m-}$, the stored capacitor voltage $+V_{m-}$ keeps the cathode positive relative to ground, turning $D$ **OFF** (open circuit). If the discharge time constant $\tau = RC$ is much larger than the signal period $T$, the capacitor voltage remains virtually constant at $v_C \approx V_{m-}$. Applying KVL from input to output gives:
   $$v_{\text{out}}(t) = v_{\text{in}}(t) + v_C = v_{\text{in}}(t) + V_{m-}$$

3. **Steady-State Result:** For a symmetrical input alternating between $-V_m$ and $+V_m$ ($V_{\text{pp}} = 2V_m$), the entire waveform is shifted upward by $+V_m$:
   - Negative peak: $v_{\text{out,min}} = -V_m + V_m = 0\text{ V}$
   - Positive peak: $v_{\text{out,max}} = +V_m + V_m = +2V_m$
   - Peak-to-peak swing: $V_{\text{out,pp}} = 2V_m - 0 = 2V_m$ (unchanged).

---

## 6.2 Negative Clampers

Reversing the orientation of the shunt diode so its **anode connects to the output node** and its **cathode connects to ground** (pointing downward) forms an **unbiased negative clamper**.

![Figure 6.2](./assets/Figure-6.2.png)
> *Figure 6.2: Unbiased negative clamper (ideal diode model): (a) circuit schematic with downward-pointing shunt diode $D$, and (b) steady-state sinusoidal input $v_{\text{in}}(t)$ shifted downward so its positive peak is pinned at $0\text{ V}$ and its negative peak reaches $-2V_m$.*

### Circuit Operation (Ideal Diode, $V_\gamma = 0$)

1. **Positive Input Excursion ($v_{\text{in}} > 0$ — Capacitor Charging Phase):**
   When $v_{\text{in}}(t)$ swings positive, diode $D$ turns **ON** and clamps the output to $0\text{ V}$ while charging capacitor $C$ to the positive peak amplitude $V_{m+}$ (positive on the left plate, negative on the right plate):
   $$v_C = V_{m+}$$

2. **Negative Input Excursion ($v_{\text{in}} < V_{m+}$ — Diode OFF Phase):**
   When $v_{\text{in}}(t)$ falls below $+V_{m+}$, diode $D$ turns **OFF** and the capacitor acts as a series floating battery subtracting $V_{m+}$ from the input:
   $$v_{\text{out}}(t) = v_{\text{in}}(t) - V_{m+}$$

3. **Steady-State Result:** For a symmetrical input of amplitude $\pm V_m$, the positive peak is pinned at $0\text{ V}$ and the negative peak swings down to $-2V_m$.

---

## 6.3 Biased Clampers

To pin the positive or negative peak of a waveform to a non-zero reference voltage $\pm V_B$ rather than $0\text{ V}$, a **DC bias voltage source $V_B$** is connected in series with the shunt diode.

![Figure 6.3](./assets/Figure-6.3.png)
> *Figure 6.3: Biased clamper circuits and steady-state output waveforms (ideal diode model): (a) positive clamper biased at $+V_B$ (negative peak pinned at $+V_B$), and (b) negative clamper biased at $-V_B$ (positive peak pinned at $-V_B$).*

### General Analysis Rule for Biased Clampers (Ideal Diode)
1. **Identify the Diode Conduction Half-Cycle:** Determine which input polarity forward-biases the diode $D$.
2. **Find Capacitor Voltage $v_C$ at the Charging Peak:** During the instant the diode conducts at the extreme input peak ($v_{\text{in,peak}}$), the diode acts as a short circuit and pins the output voltage directly to the bias voltage:
   $$v_{\text{out}} = V_{\text{ref}} \quad (\text{e.g., } +V_B \text{ or } -V_B)$$
   By KVL across the capacitor at that peak instant:
   $$v_C = v_{\text{in,peak}} - V_{\text{ref}}$$
3. **Evaluate Output During the Non-Conducting Interval:** With $v_C$ held constant across $C$, apply KVL for all other instants of the cycle:
   $$v_{\text{out}}(t) = v_{\text{in}}(t) - v_C = v_{\text{in}}(t) - v_{\text{in,peak}} + V_{\text{ref}}$$

### Summary of the Four Biased Clamper Cases (Symmetrical Input $\pm V_m$, Ideal Diode)
- **Positive Clamper with $+V_B$ Bias:** $D$ conducts at $v_{\text{in}} = -V_m$, clamping $v_{\text{out,min}} = +V_B$ and shifting the positive peak to $v_{\text{out,max}} = +V_B + 2V_m$.
- **Positive Clamper with $-V_B$ Bias ($V_B < V_m$):** $D$ conducts at $v_{\text{in}} = -V_m$, clamping $v_{\text{out,min}} = -V_B$ and shifting the positive peak to $v_{\text{out,max}} = 2V_m - V_B$.
- **Negative Clamper with $+V_B$ Bias ($V_B < V_m$):** $D$ conducts at $v_{\text{in}} = +V_m$, clamping $v_{\text{out,max}} = +V_B$ and shifting the negative peak to $v_{\text{out,min}} = V_B - 2V_m$.
- **Negative Clamper with $-V_B$ Bias:** $D$ conducts at $v_{\text{in}} = +V_m$, clamping $v_{\text{out,max}} = -V_B$ and shifting the negative peak to $v_{\text{out,min}} = -V_B - 2V_m$.

---

## 6.4 Role of the RC Time Constant

Proper clamper operation depends critically on two distinct time constants: the **charging time constant** $\tau_{\text{charge}}$ (when $D$ is ON) and the **discharging time constant** $\tau_{\text{discharge}}$ (when $D$ is OFF).

![Figure 6.4](./assets/Figure-6.4.png)
> *Figure 6.4: Effect of the discharge time constant $\tau = RC$ on clamper output fidelity: (a) ideal flat-top clamping when $RC \gg T/2$ ($RC \ge 5T$), and (b) exponential droop ("tilt") during the non-conducting interval and peak overshoot during recharge when $RC$ is too small.*

### 1. Charging Time Constant ($\tau_{\text{charge}}$)
When the diode turns ON, the capacitor charges through the series combination of the source internal resistance $R_s$ and the diode forward resistance $R_f$ (in parallel with $R \gg R_f$):

$$\tau_{\text{charge}} = (R_s + R_f)\,C$$

To charge the capacitor completely within a single brief conduction peak, $\tau_{\text{charge}}$ must be **very small** compared to the pulse width or period ($\tau_{\text{charge}} \ll T$).

### 2. Discharging Time Constant ($\tau_{\text{discharge}}$)
When the diode turns OFF, the capacitor can only discharge through the shunt resistor $R$:

$$\tau_{\text{discharge}} = R C$$

To prevent significant voltage droop ("tilt") on the output waveform while the diode is OFF, $\tau_{\text{discharge}}$ must be **much larger** than the time interval $T_{\text{OFF}}$ between consecutive diode conduction peaks. The standard engineering design criterion requires:

$$\tau_{\text{discharge}} = R C \ge 5 T \quad (\text{or } R C \ge 10\,T_{\text{OFF}})$$

where $T = \frac{1}{f}$ is the period of the input signal.

---

## 6.5 Capacitor Charging and Discharging Behavior in Clampers

In steady state, a clamper operates under **charge-balance equilibrium** over every complete period $T$: the small amount of charge $\Delta Q_{\text{out}}$ lost by the capacitor through $R$ during the diode OFF interval must exactly equal the charge $\Delta Q_{\text{in}}$ replenished through the conducting diode during the brief ON interval.

1. **Initial Transient Startup (First Few Cycles):**
   - If the capacitor starts completely discharged ($v_C(0) = 0\text{ V}$) and $R_s + R_f > 0$, it takes typically $3$ to $5$ input cycles for $v_C$ to build up asymptotically to its steady-state clamping value.
   - Similarly, if the input signal amplitude suddenly decreases, the capacitor must bleed down its excess charge through $R$ over several time constants $\tau = RC$ before re-establishing clamping at the new peak level.

2. **Steady-State Droop and Peak Overshoot:**
   - During the OFF interval ($\approx T$), the capacitor voltage decays slightly by $\Delta V_C \approx V_C \left(1 - e^{-T/(RC)}\right) \approx V_C \frac{T}{RC}$.
   - Consequently, at the start of the next conduction peak, the diode conducts briefly for a narrow angle to restore $\Delta V_C$, causing the clamped peak to overshoot slightly past the ideal reference level by $\Delta V_C$.
   - The average DC current through the diode over one cycle equals the average DC current flowing through the shunt resistor $R$:
     $$I_{D,\text{avg}} = I_{R,\text{avg}} = \frac{|V_{\text{out,dc}}|}{R}$$

---


![Figure 6.7](./assets/Figure-6.7.png)
> *Figure 6.7: Clamper capacitor fast charging path ($\\tau_c = R_f C$) when diode conducts versus slow discharging path ($\\tau_d = R_L C \\gg T$) when diode is off.*

## 6.6 Effect of Diode Forward Drop on the Clamped Level

When the diode is modeled with its constant forward threshold drop $V_\gamma$ ($\approx 0.7\text{ V}$ for Silicon) instead of an ideal short circuit, the diode stops conducting as soon as its forward voltage drops below $V_\gamma$.

1. **Unbiased Positive Clamper:**
   - During the negative peak $-V_m$, the diode conducts only until $v_{\text{out}} = -V_\gamma$, charging the capacitor to $v_C = V_m - V_\gamma$.
   - The output waveform is pinned at a negative peak of **$-V_\gamma$** (instead of $0\text{ V}$) and reaches a positive peak of **$2V_m - V_\gamma$**:
     $$v_{\text{out}}(t) = v_{\text{in}}(t) + (V_m - V_\gamma)$$

2. **Unbiased Negative Clamper:**
   - During the positive peak $+V_m$, the diode conducts until $v_{\text{out}} = +V_\gamma$, charging the capacitor to $v_C = V_m - V_\gamma$.
   - The output waveform is pinned at a positive peak of **$+V_\gamma$** (instead of $0\text{ V}$) and swings down to a negative peak of **$-(2V_m - V_\gamma)$**:
     $$v_{\text{out}}(t) = v_{\text{in}}(t) - (V_m - V_\gamma)$$

3. **Biased Clampers with Diode Drop $V_\gamma$:**
   - **Positive Clamper with Bias $V_B$:** Pins the negative peak at **$V_B - V_\gamma$**.
   - **Negative Clamper with Bias $V_B$:** Pins the positive peak at **$V_B + V_\gamma$**.

---

## 6.7 Clampers with Zener Diodes

Replacing the standard diode and DC bias battery with a **Zener diode** (or a Zener diode in series with a standard blocking diode) provides a self-biased clamper whose clamping level is set accurately by the Zener breakdown voltage $V_Z$.

![Figure 6.5](./assets/Figure-6.5.png)
> *Figure 6.5: Zener clamper configurations: (a) single Zener diode clamper (clamping positive peak at $+V_Z$ and negative peak at $-V_\gamma$ if $V_{\text{pp}} > V_Z + V_\gamma$), and (b) series combination of a Zener diode $Z$ and standard diode $D$ to achieve pure one-sided biased clamping at $+V_Z$ without secondary breakdown clipping.*

### 1. Single Zener Diode Clamper
Consider a single Zener diode $Z$ connected with its cathode to the output and anode to ground (without a series blocking diode):
- During the negative peak, $Z$ acts like a forward-biased diode ($V_D = -V_\gamma$), attempting to clamp the negative peak to $-V_\gamma$ and shift the positive peak up to $V_{\text{pp}} - V_\gamma$.
- **Critical Limitation:** If the shifted positive peak $V_{\text{pp}} - V_\gamma$ exceeds $+V_Z$, the Zener enters **reverse breakdown** during the positive half-cycle and **clips** the top of the waveform at $+V_Z$! Thus, a single Zener acts as a pure clamper only when $V_{\text{pp}} \le V_Z + V_\gamma$.

### 2. Zener + Blocking Diode Clamper (True Biased Clamper)
To prevent reverse breakdown on the opposite half-cycle, a standard PN diode $D$ is connected in **series opposition** with the Zener diode $Z$:
- When $D$ is forward-biased, $Z$ operates in reverse breakdown, pinning the output peak at **$+(V_Z + V_\gamma)$** (for a negative clamper) or **$ -(V_Z + V_\gamma)$** (for a positive clamper).
- On the opposite half-cycle, $D$ is reverse-biased and blocks current completely, allowing the full peak-to-peak signal swing $V_{\text{pp}}$ to appear without clipping.

---

## 6.8 Clamper with Non-Sinusoidal Inputs

Because a clamper preserves the exact shape and peak-to-peak amplitude $V_{\text{pp}}$ of the input waveform, non-sinusoidal inputs such as **square waves** and **triangular waves** are shifted cleanly by a constant DC offset.

![Figure 6.6](./assets/Figure-6.6.png)
> *Figure 6.6: Clamper response to non-sinusoidal inputs ($RC \gg T$): (a) asymmetrical square wave shifted by an unbiased negative clamper so its upper flat level sits at $0\text{ V}$, and (b) triangular wave shifted by a positive clamper biased at $+V_B$.*

### 1. Square-Wave Input (Important Asymmetry Rule)
Suppose a square wave alternates between $+V_1$ (for duration $t_1$) and $-V_2$ (for duration $t_2$), with total peak-to-peak amplitude $V_{\text{pp}} = V_1 + V_2$:
- **In a Positive Clamper (Ideal Diode):** During the $-V_2$ interval, the diode turns ON and charges $C$ to $v_C = V_2$, pinning the lower level at $0\text{ V}$. During the $+V_1$ interval, the diode turns OFF and the output jumps to:
  $$V_{\text{out,high}} = V_1 + V_2 = V_{\text{pp}}$$
- **Key Fact (Why Peak-to-Peak Swing Always Governs Clampers):** Notice that the output swing goes from $0\text{ V}$ to $+V_{\text{pp}}$ regardless of whether the input square wave was symmetric ($+V_m, -V_m$) or asymmetric ($+V_1, -V_2$)! Always compute the clamped levels using the **total peak-to-peak amplitude $V_{\text{pp}}$** rather than assuming $2V_m$.

### 2. Triangular-Wave Input
A triangular wave of peak-to-peak amplitude $V_{\text{pp}}$ passed through an ideal positive clamper biased at $+V_B$ retains its exact linear rising and falling slopes, oscillating between a minimum valley of $+V_B$ and a maximum peak of $+V_B + V_{\text{pp}}$.

---

## 6.9 Output Waveform Sketching

To sketch the steady-state output waveform $v_{\text{out}}(t)$ of any clamper circuit quickly and accurately:

1. **Verify the RC Time Constant:** Confirm $RC \gg T$ so that $v_C$ may be treated as a constant DC battery during steady state.
2. **Determine the Clamping Peak & Diode Polarity:**
   - If the diode points **upward** (cathode toward output, anode toward reference), it is a **positive clamper**—the **negative peak** of $v_{\text{out}}(t)$ is pinned.
   - If the diode points **downward** (anode toward output, cathode toward reference), it is a **negative clamper**—the **positive peak** of $v_{\text{out}}(t)$ is pinned.
3. **Calculate the Exact Pinned Output Level ($V_{\text{pin}}$):**
   - **Positive Clamper:** $V_{\text{out,min}} = V_{\text{bias}} - V_\gamma$ (where $V_{\text{bias}}$ is the net DC potential on the anode side, and $V_\gamma = 0$ for an ideal diode).
   - **Negative Clamper:** $V_{\text{out,max}} = V_{\text{bias}} + V_\gamma$ (where $V_{\text{bias}}$ is the net DC potential on the cathode side).
4. **Preserve Peak-to-Peak Amplitude ($V_{\text{pp}}$):**
   - Measure the total peak-to-peak excursion $V_{\text{pp}} = V_{\text{in,max}} - V_{\text{in,min}}$ of the input waveform.
   - Compute the opposite extreme of the output waveform:
     $$V_{\text{out,max}} = V_{\text{out,min}} + V_{\text{pp}} \quad (\text{Positive Clamper}), \qquad V_{\text{out,min}} = V_{\text{out,max}} - V_{\text{pp}} \quad (\text{Negative Clamper})$$
5. **Draw the Waveform:** Redraw the exact shape of $v_{\text{in}}(t)$ shifted vertically so its peaks align with $V_{\text{out,min}}$ and $V_{\text{out,max}}$.

---

## 6.10 Clipper vs Clamper Comparison

| Feature / Parameter | Clipper (Limiter) | Clamper (DC Restorer) |
| :--- | :--- | :--- |
| **Primary Function** | Removes ("slices") portions of a waveform above or below a threshold voltage | Shifts the entire waveform vertically by adding/subtracting a DC level |
| **Essential Components** | Diode(s) and resistor(s) (no capacitor) | Capacitor $C$, diode $D$, and resistor $R$ |
| **Energy Storage Element** | None (memoryless circuit) | Series capacitor $C$ (stores peak charge) |
| **Waveform Shape** | **Altered / flattened** at clipped peaks | **Preserved** undistorted (for $RC \gg T$) |
| **Peak-to-Peak Amplitude ($V_{\text{pp}}$)** | **Reduced** ($V_{\text{out,pp}} < V_{\text{in,pp}}$) | **Unchanged** ($V_{\text{out,pp}} = V_{\text{in,pp}}$) |
| **Time Constant Requirement** | None (instantaneous response) | Must satisfy $RC \gg T$ (typically $RC \ge 5T$) |
| **Typical Applications** | Overvoltage protection, noise slicing, sine-to-square conversion | TV/video DC restoration, voltage multipliers, baseline stabilization |

---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[05-Clipper-Circuits|← Previous]] | [[07-Zener-Diode-Circuits|Next →]] | [[CHEATSHEET|Cheat Sheet]]
