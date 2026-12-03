---
subject: "Analog Electronics"
topic: 17
status: figures-pending
tags:
  - ec
  - analog-electronics
---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[16-Amplifier-Frequency-Response|← Previous]] | [[18-Power-Amplifiers-Large-Signal-Amplifiers|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 17. Feedback Amplifiers

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Feedback Amplifiers))
    Feedback Fundamentals
      Positive vs Negative Feedback
      General Feedback Equation
      Desensitivity Factor and Loop Gain
      Advantages of Negative Feedback
      Gain-Bandwidth Trade-Off
    Four Feedback Topologies
      Voltage-Series Series-Shunt
      Voltage-Shunt Shunt-Shunt
      Current-Series Series-Series
      Current-Shunt Shunt-Series
      Input and Output Resistance Effects
    Practical Discrete Circuits
      Two-Port Beta-Network Analysis
      Discrete BJT and FET Examples
    Frequency Stability
      Nyquist Stability Criterion
      Bode Plots Phase and Gain Margin
```

## 17.1 Concept of Feedback in Amplifiers: Positive vs Negative Feedback

**Feedback** is the process of sampling a portion of an amplifier's output signal (either voltage or current) and returning it to the input port to combine with the external input signal. Depending on the phase relationship between the returned feedback signal $x_f$ and the external input signal $x_s$, feedback is classified into two fundamentally different regimes:

1. **Negative (Degenerative) Feedback:**
   - The feedback signal $x_f$ **subtracts** from the external input signal $x_s$ ($180^\circ$ out of phase at midband), reducing the net error signal entering the forward amplifier:
     $$x_i = x_s - x_f$$
   - **Effect:** Reduces overall gain magnitude ($\vert{}A_f\vert{} < \vert{}A\vert{}$) in exchange for vastly improved gain stability, wider bandwidth, lower nonlinear distortion, reduced noise sensitivity, and precise tailoring of input and output impedances. Used in virtually all linear amplifiers and operational amplifier circuits.

2. **Positive (Regenerative) Feedback:**
   - The feedback signal $x_f$ **adds** in phase with the external input signal $x_s$ ($0^\circ$ or $360^\circ$ phase shift around the loop):
     $$x_i = x_s + x_f$$
   - **Effect:** Increases overall gain ($\vert{}A_f\vert{} > \vert{}A\vert{}$) at the expense of narrower bandwidth and reduced stability. When loop gain reaches unity at $0^\circ$ phase shift, the circuit sustains self-oscillation—the operating principle of **sinusoidal oscillators** (Section 21), **Schmitt triggers**, and **bistable multivibrators** (Section 24).

---


![Figure 17.7](./assets/Figure-17.7.png)
> *Figure 17.7: Canonical single-loop negative feedback block diagram showing forward amplifier $A$, feedback network $\\beta$, summing junction, and loop gain $T = A\\beta$.*

## 17.2 General Feedback Equation: $A_f = \frac{A}{1 + A\beta}$

Consider the ideal unilateral signal-flow block diagram of a negative feedback system consisting of a **forward (open-loop) amplifier** with transfer gain $A$ and a passive, linear **feedback network** with reverse transmission factor $\beta$.

![Figure 17.1](./assets/Figure-17.1.png)
> *Figure 17.1: Ideal unilateral negative-feedback block diagram showing input comparator (differencing node* $x_i = x_s - x_f$*), forward open-loop amplifier* $A$*, output sampling node, and feedback network* $\beta$*.*

### Derivation of Closed-Loop Gain ($A_f$)

1. **Comparator (Input Summing/Differencing Node):**
   $$x_i = x_s - x_f$$
2. **Forward Amplifier Path:**
   $$x_o = A x_i$$
3. **Feedback Network Path:**
   $$x_f = \beta x_o$$
4. **Eliminating $x_i$ and $x_f$:** Substituting $x_f = \beta x_o$ into $x_i = x_s - x_f$, and then substituting into $x_o = A x_i$:
   $$x_o = A (x_s - \beta x_o) = A x_s - A\beta x_o \implies x_o (1 + A\beta) = A x_s$$
   Dividing both sides by $x_s$ yields the **general closed-loop feedback equation**:
   $$A_f = \frac{x_o}{x_s} = \frac{A}{1 + A\beta}$$

**Key Fact (Asymptotic High-Gain Limit):** When the loop gain magnitude is very large ($\vert{}A\beta\vert{} \gg 1$), the closed-loop gain becomes independent of the active amplifier $A$ and depends **solely on the passive feedback network $\beta$**:
$$A_f \approx \frac{A}{A\beta} = \frac{1}{\beta}$$
Because $\beta$ is typically formed by precision, temperature-stable resistors or capacitors, $A_f$ achieves extraordinary accuracy and linearity.

---

## 17.3 Desensitivity Factor $(1 + A\beta)$ and Loop Gain

1. **Loop Gain ($T$ or $L$):**
   Defined as the product of the gains encountered in traversing once around the complete feedback loop:
   $$T = A\beta$$
   *(In general signal-flow notation where the comparator adds rather than subtracts, the loop transmission is* $-A\beta$*, and stability requires the return ratio* $1 + A\beta \ne 0$*.)*

2. **Desensitivity Factor ($D$ or Return Difference):**
   Defined as the denominator of the closed-loop gain expression:
   $$D = 1 + A\beta$$
   - For **negative feedback** at midband: $A\beta > 0 \implies D = 1 + A\beta > 1$, so $\vert{}A_f\vert{} = \frac{\vert{}A\vert{}}{1 + A\beta} < \vert{}A\vert{}$.
   - For **positive feedback**: $A\beta < 0 \implies D = 1 + A\beta < 1$, so $\vert{}A_f\vert{} > \vert{}A\vert{}$.
   - If $A\beta = -1$ ($1 + A\beta = 0$): $A_f \to \infty$, meaning the amplifier produces an output with zero external input and becomes an **oscillator** (the Barkhausen condition).

### Derivation of Gain Desensitivity

Taking the differential of $A_f = \frac{A}{1 + A\beta}$ with respect to open-loop gain $A$ (assuming passive feedback factor $\beta$ is constant):

$$\frac{dA_f}{dA} = \frac{(1 + A\beta)(1) - A(\beta)}{(1 + A\beta)^2} = \frac{1}{(1 + A\beta)^2}$$

Dividing by $A_f = \frac{A}{1 + A\beta}$ gives the **fractional (percentage) sensitivity** of closed-loop gain to open-loop gain variations:

$$\frac{dA_f}{A_f} = \frac{1}{1 + A\beta} \left( \frac{dA}{A} \right)$$

> [!important] Key Fact
> Any percentage drift in open-loop transistor gain $A$ (caused by temperature, aging, or $\beta$ spread) is reduced ("desensitized") by the factor $(1 + A\beta)$.

---

## 17.4 Advantages of Negative Feedback

Applying negative feedback with desensitivity factor $D = 1 + A\beta > 1$ yields five major performance improvements:

1. **Gain Stabilization:** Fractional gain variation is divided by $(1 + A\beta)$: $\frac{\Delta A_f}{A_f} = \frac{1}{1 + A\beta}\frac{\Delta A}{A}$.
2. **Bandwidth Extension:** Upper cutoff frequency increases by $(1 + A\beta)$ while lower cutoff frequency decreases by $(1 + A\beta)$ (derived in Section 17.5).
3. **Nonlinear Distortion Reduction:** Harmonic distortion components generated inside the high-gain forward output stage (such as crossover or saturation curvature) are attenuated at the closed-loop output by $(1 + A\beta)$:
   $$D_f = \frac{D_o}{1 + A\beta}$$
4. **Noise Reduction (Internal Amplifier Noise):** Noise $v_n$ injected internally within the forward amplifier (after the first stage) is reduced at the output by $(1 + A\beta)$ relative to the desired signal (provided input signal amplitude is scaled up to maintain constant output level). *(Note: Noise entering directly at the input terminals alongside $x_s$ is amplified equally with the signal, so signal-to-noise ratio at the input cannot be improved by feedback.)*
5. **Control of Input and Output Resistances:** Depending on how the output is sampled and how feedback is mixed at the input, $R_{\text{in}}$ and $R_{\text{out}}$ can be selectively increased or decreased by $(1 + A\beta)$ to approach ideal voltage, current, transconductance, or transresistance amplifier behavior.

---

## 17.5 Gain-Bandwidth Trade-Off with Negative Feedback

Consider a single-pole open-loop amplifier whose frequency-dependent gain is:

$$A(s) = \frac{A_0}{1 + \frac{s}{\omega_H}}$$

where $A_0$ is the midband open-loop gain and $\omega_H = 2\pi f_H$ is the open-loop $-3\text{ dB}$ upper cutoff frequency. Substituting $A(s)$ into the negative feedback equation with a frequency-independent feedback factor $\beta$:

$$A_f(s) = \frac{\dfrac{A_0}{1 + s/\omega_H}}{1 + \dfrac{A_0 \beta}{1 + s/\omega_H}} = \frac{A_0}{1 + A_0 \beta + \frac{s}{\omega_H}} = \frac{\left(\dfrac{A_0}{1 + A_0 \beta}\right)}{1 + \dfrac{s}{\omega_H (1 + A_0 \beta)}}$$

Identifying the closed-loop midband gain $A_{f0}$ and closed-loop upper cutoff frequency $f_{Hf}$:

$$A_{f0} = \frac{A_0}{1 + A_0 \beta}, \qquad f_{Hf} = f_H (1 + A_0 \beta)$$

Multiplying $A_{f0}$ and $f_{Hf}$ proves that the **Gain-Bandwidth Product (GBW) is invariant**:

$$A_{f0} \cdot f_{Hf} = \left( \frac{A_0}{1 + A_0 \beta} \right) \cdot f_H (1 + A_0 \beta) = A_0 \cdot f_H = \text{GBW}$$

![Figure 17.2](./assets/Figure-17.2.png)
> *Figure 17.2: Bode magnitude plot illustrating the gain-bandwidth trade-off of negative feedback: midband gain drops from* $A_0$ *to* $A_{f0} = A_0/(1 + A_0\beta)$*, while the upper cutoff frequency extends from* $f_H$ *to* $f_{Hf} = f_H(1 + A_0\beta)$*.*

By exact duality, for a capacitively coupled amplifier with open-loop lower cutoff frequency $f_L$, negative feedback lowers the closed-loop lower cutoff frequency to:

$$f_{Lf} = \frac{f_L}{1 + A_0 \beta}$$

---

## 17.6 Four Basic Feedback Topologies

Feedback amplifiers are classified into **four canonical topologies** based on two binary choices:
1. **Output Sampling Method (What is sensed at the output?):**
   - **Voltage (Shunt) Sampling:** The feedback network connects **in parallel (shunt)** across the output load terminals, sampling the output voltage $v_o$.
   - **Current (Series) Sampling:** The feedback network connects **in series** with the output load loop, sampling the output current $i_o$.
2. **Input Mixing Method (How is feedback combined at the input?):**
   - **Series Mixing:** The feedback signal is a **voltage** $v_f$ connected **in series** with the input source voltage $v_s$ ($v_i = v_s - v_f$).
   - **Shunt Mixing:** The feedback signal is a **current** $i_f$ connected **in parallel (shunt)** with the input source current $i_s$ ($i_i = i_s - i_f$).

![Figure 17.3](./assets/Figure-17.3.png)
> *Figure 17.3: The four canonical negative-feedback topologies: (a) Voltage-Series (series-shunt), (b) Voltage-Shunt (shunt-shunt), (c) Current-Series (series-series), and (d) Current-Shunt (shunt-series).*

| Topology Name (Mixing–Sampling) | Alternate Two-Port Name | Input Signal ($x_s$) | Output Signal ($x_o$) | Amplifier Type & Gain ($A = x_o / x_i$) | Feedback Factor ($\beta = x_f / x_o$) | 
| :--- | :--- | :--- | :--- | :--- | :--- | 
| **Voltage-Series** | Series–Shunt | Voltage ($v_s$) | Voltage ($v_o$) | **Voltage Amplifier** ($A_v = v_o / v_i$, dimensionless) | $\beta_v = v_f / v_o$ (dimensionless) | 
| **Voltage-Shunt** | Shunt–Shunt | Current ($i_s$) | Voltage ($v_o$) | **Transresistance Amplifier** ($R_m = v_o / i_i$, $\Omega$) | $\beta_g = i_f / v_o$ ($\text{A/V} = \text{S}$) | 
| **Current-Series** | Series–Series | Voltage ($v_s$) | Current ($i_o$) | **Transconductance Amplifier** ($G_m = i_o / v_i$, $\text{A/V} = \text{S}$) | $\beta_r = v_f / i_o$ ($\text{V/A} = \Omega$) | 
| **Current-Shunt** | Shunt–Series | Current ($i_s$) | Current ($i_o$) | **Current Amplifier** ($A_i = i_o / i_i$, dimensionless) | $\beta_i = i_f / i_o$ (dimensionless) | 

**Key Dimensional Rule:** In every topology, the product $A\beta$ is **strictly dimensionless**.

---

## 17.7 Effect of Each Feedback Topology on Input and Output Resistances

A simple, universal physical rule governs how negative feedback modifies input and output impedances:
- **Series connection** at a port **increases** impedance by $(1 + A\beta)$.
- **Shunt (parallel) connection** at a port **decreases** impedance by $(1 + A\beta)$.

### 1. Input Resistance ($R_{\text{in},f}$) Derivation

* **Series Mixing at Input (Voltage-Series & Current-Series):**
  With feedback active, $v_s = v_i + v_f = i_i R_{\text{in}} + \beta A v_i = i_i R_{\text{in}} (1 + A\beta)$, so:
  $$R_{\text{in},f} = \frac{v_s}{i_i} = R_{\text{in}} (1 + A\beta)$$
* **Shunt Mixing at Input (Voltage-Shunt & Current-Shunt):**
  With feedback active, $i_s = i_i + i_f = \frac{v_i}{R_{\text{in}}} + \beta A i_i = \frac{v_i}{R_{\text{in}}} (1 + A\beta)$, so:
  $$R_{\text{in},f} = \frac{v_i}{i_s} = \frac{R_{\text{in}}}{1 + A\beta}$$

### 2. Output Resistance ($R_{\text{out},f}$) Derivation

* **Voltage (Shunt) Sampling at Output (Voltage-Series & Voltage-Shunt):**
  Zeroing the external input ($x_s = 0 \implies x_i = -x_f = -\beta v_t$) and applying a test voltage $v_t$ at the output gives test current $i_t = \frac{v_t - A x_i}{R_{\text{out}}} = \frac{v_t (1 + A\beta)}{R_{\text{out}}}$, yielding:
  $$R_{\text{out},f} = \frac{v_t}{i_t} = \frac{R_{\text{out}}}{1 + A\beta}$$
* **Current (Series) Sampling at Output (Current-Series & Current-Shunt):**
  Zeroing the external input ($x_s = 0 \implies x_i = -\beta i_t$) and injecting a test current $i_t$ into the output loop gives test voltage $v_t = i_t R_{\text{out}} - A x_i = i_t R_{\text{out}} (1 + A\beta)$, yielding:
  $$R_{\text{out},f} = \frac{v_t}{i_t} = R_{\text{out}} (1 + A\beta)$$

### Summary Matrix of Impedance Transformations

| Feedback Topology | Input Mixing | $R_{\text{in},f}$ (Input Resistance) | Output Sampling | $R_{\text{out},f}$ (Output Resistance) | Ideal Amplifier Approximated | 
| :--- | :--- | :--- | :--- | :--- | :--- | 
| **Voltage-Series** | Series | $R_{\text{in}} (1 + A\beta)$ **(Increases)** | Shunt (Voltage) | $\dfrac{R_{\text{out}}}{1 + A\beta}$ **(Decreases)** | Ideal Voltage Amplifier ($R_{\text{in}} \to \infty, R_{\text{out}} \to 0$) | 
| **Voltage-Shunt** | Shunt | $\dfrac{R_{\text{in}}}{1 + A\beta}$ **(Decreases)** | Shunt (Voltage) | $\dfrac{R_{\text{out}}}{1 + A\beta}$ **(Decreases)** | Ideal Transresistance Amp ($R_{\text{in}} \to 0, R_{\text{out}} \to 0$) | 
| **Current-Series** | Series | $R_{\text{in}} (1 + A\beta)$ **(Increases)** | Series (Current) | $R_{\text{out}} (1 + A\beta)$ **(Increases)** | Ideal Transconductance Amp ($R_{\text{in}} \to \infty, R_{\text{out}} \to \infty$) | 
| **Current-Shunt** | Shunt | $\dfrac{R_{\text{in}}}{1 + A\beta}$ **(Decreases)** | Series (Current) | $R_{\text{out}} (1 + A\beta)$ **(Increases)** | Ideal Current Amplifier ($R_{\text{in}} \to 0, R_{\text{out}} \to \infty$) | 

---

## 17.8 Analysis of Practical Discrete Feedback Amplifier Circuits

In real discrete circuits, the passive feedback network $\beta$ loads both the input and output of the basic amplifier $A$. The **two-port loading method** accounts for this loading systematically before applying $A_f = \frac{A}{1 + A\beta}$:

![Figure 17.4](./assets/Figure-17.4.png)
> *Figure 17.4: Practical discrete realizations of the four feedback topologies: (a) Voltage-Series (emitter follower or two-stage CE with emitter-to-emitter divider* $R_f, R_e$*), (b) Voltage-Shunt (CE amplifier with collector-to-base resistor* $R_f$*), (c) Current-Series (CE/CS amplifier with unbypassed emitter/source resistor* $R_E$*), and (d) Current-Shunt (two-stage CE cascade with emitter-to-base feedback resistor* $R_f$*).*

### Systematic Two-Port Analysis Procedure

1. **Identify the Topology:**
   - **Output Sampling Check:** Short the output node to AC ground ($v_o = 0$). If the feedback signal $x_f$ disappears ($x_f = 0$), it is **Voltage (Shunt) Sampling**; if $x_f$ persists, it is **Current (Series) Sampling**.
   - **Input Mixing Check:** If feedback connects directly to the input base/gate node alongside the signal source, it is **Shunt Mixing**; if feedback connects to the emitter/source terminal (or in series with the input loop), it is **Series Mixing**.

2. **Construct the Open-Loop Loaded Amplifier ($A$-Circuit):**
   Include the loading of the $\beta$-network in the forward amplifier without allowing reverse feedback transmission:
   - **At the Input Port:** Set $v_o = 0$ (for voltage sampling) or $i_o = 0$ (for current sampling) in the $\beta$-network and place the resulting impedance in series (for series mixing) or in parallel (for shunt mixing) at the input.
   - **At the Output Port:** Set $i_i = 0$ (for series mixing) or $v_i = 0$ (for shunt mixing) in the $\beta$-network and place the resulting impedance in parallel (for voltage sampling) or in series (for current sampling) at the output.

3. **Compute $\beta$ and Closed-Loop Parameters:**
   Evaluate $\beta = \left.\frac{x_f}{x_o}\right\vert_{x_i=0}$, find open-loop gain $A$, $R_{\text{in}}$, and $R_{\text{out}}$ from the $A$-circuit, and divide/multiply by $(1 + A\beta)$.

### Canonical Discrete Prototype Formulas

1. **Current-Series (Unbypassed Emitter Resistor $R_E$ in CE Stage):**
   - Feedback factor: $\beta_r = \frac{v_f}{i_o} = R_E$ (since $v_f = i_e R_E \approx i_o R_E$).
   - Open-loop transconductance (with $R_E$ loading the emitter): $G_m = \frac{g_m}{1 + \frac{R_E}{r_\pi}} \approx g_m$.
   - Closed-loop transconductance: $G_{mf} = \frac{G_m}{1 + G_m R_E} = \frac{g_m}{1 + g_m R_E}$, giving $A_{vf} = -G_{mf} R'_L = -\frac{g_m R'_L}{1 + g_m R_E}$.

2. **Voltage-Shunt (Collector-to-Base Resistor $R_f$ in CE Stage):**
   - Feedback factor: $\beta_g = \left.\frac{i_f}{v_o}\right\vert_{v_i=0} = -\frac{1}{R_f}$.
   - Closed-loop voltage gain (for large loop gain): $A_{vf} \approx -\frac{R_f}{R_{\text{sig}}}$.

3. **Voltage-Series (Two-Stage CE Cascade with Divider $R_f, R_{E1}$ to Emitter 1):**
   - Feedback factor: $\beta_v = \frac{R_{E1}}{R_{E1} + R_f}$, giving closed-loop voltage gain $A_{vf} \approx \frac{1}{\beta_v} = 1 + \frac{R_f}{R_{E1}}$.

---

## 17.9 Nyquist Stability Criterion and Bode Plots for Feedback Amplifiers

Because the open-loop gain $A(j\omega)$ and feedback factor $\beta(j\omega)$ vary with frequency, the loop gain $T(j\omega) = A(j\omega)\beta(j\omega) = \vert{}T(j\omega)\vert{} e^{j\phi(\omega)}$ experiences increasing phase lag at high frequencies due to internal transistor poles.

If at some frequency $\omega_{180}$, the additional high-frequency phase lag reaches $-180^\circ$ (so $T(j\omega_{180}) = -\vert{}T(j\omega_{180})\vert{}$ is purely negative real), the negative feedback subtractive comparator ($1 + T$) turns into **positive feedback** ($1 - \vert{}T\vert{}$):
- If $\vert{}T(j\omega_{180})\vert{} < 1$: The closed-loop amplifier remains **stable**.
- If $\vert{}T(j\omega_{180})\vert{} = 1$: The denominator $1 + T(j\omega_{180}) = 0$, causing sustained **oscillation** at $\omega_{180}$.
- If $\vert{}T(j\omega_{180})\vert{} > 1$: Transient disturbances grow exponentially until bounded by nonlinear saturation (**unstable**).

### Nyquist Stability Criterion (Simplified for Minimum-Phase Systems)

1. Plot the polar locus of the complex loop gain $T(j\omega) = A(j\omega)\beta(j\omega)$ in the complex plane ($\text{Im}[T]$ vs. $\text{Re}[T]$) as $\omega$ sweeps from $-\infty$ to $+\infty$.
2. For an open-loop stable amplifier (no right-half-plane poles in $T(s)$), the closed-loop amplifier is **asymptotically stable** if and only if the Nyquist contour of $T(j\omega)$ **does not encircle** the critical point $(-1 + j0)$.
3. Equivalently, the magnitude $\vert{}T(j\omega)\vert{}$ must drop below unity ($0\text{ dB}$) **before** the phase angle reaches $-180^\circ$.

![Figure 17.5](./assets/Figure-17.5.png)
> *Figure 17.5: Frequency-domain stability analysis of a multi-pole feedback amplifier: (a) Nyquist polar plot of loop gain* $T(j\omega)$ *relative to the critical point* $(-1, j0)$*, and (b) Bode magnitude and phase plots of* $T(j\omega)$ *defining Gain Crossover Frequency* $\omega_{gc}$*, Phase Crossover Frequency* $\omega_{pc}$*, Phase Margin (**$\text{PM}$**), and Gain Margin (**$\text{GM}$**).*

---


![Figure 17.6](./assets/Figure-17.6.png)
> *Figure 17.6: Bode magnitude and phase plots of open-loop gain $A(j\\omega)$ and loop gain $A\\beta(j\\omega)$ illustrating Gain Margin (GM) and Phase Margin (PM).*

## 17.10 Phase Margin and Gain Margin Definitions and Design for Stability

To quantify how far a stable feedback amplifier sits from the instability threshold $(-1 + j0)$ and prevent excessive step-response ringing/overshoot, engineers specify two safety margins directly from the open-loop Bode plot of $T(j\omega) = A(j\omega)\beta(j\omega)$:

### 1. Gain Crossover Frequency ($\omega_{gc}$) and Phase Margin ($\text{PM}$)

* **Gain Crossover Frequency (**$\omega_{gc}$**):** The frequency at which the loop gain magnitude equals unity ($0\text{ dB}$):
  $$\vert{}T(j\omega_{gc})\vert{} = 1 \iff 20\log_{10}\vert{}T(j\omega_{gc})\vert{} = 0\text{ dB}$$
* **Phase Margin (**$\text{PM}$**):** The amount of additional phase lag required at $\omega_{gc}$ to bring the total loop phase angle $\angle T(j\omega_{gc})$ to $-180^\circ$:
  $$\text{PM} = 180^\circ + \angle T(j\omega_{gc})$$
  - **Stability Requirement:** $\text{PM} > 0^\circ$ is required for stability.
  - **Practical Design Target:** $\text{PM} \ge 45^\circ \text{ to } 60^\circ$ (a phase margin of $60^\circ$ yields a critically damped step response with minimal overshoot, whereas $\text{PM} < 30^\circ$ causes severe frequency-response peaking and damped ringing).

### 2. Phase Crossover Frequency ($\omega_{pc}$) and Gain Margin ($\text{GM}$)

* **Phase Crossover Frequency (**$\omega_{pc}$**):** The frequency at which the loop phase lag reaches $-180^\circ$:
  $$\angle T(j\omega_{pc}) = -180^\circ$$
* **Gain Margin (**$\text{GM}$**):** The factor (expressed in $\text{dB}$) by which the loop gain magnitude at $\omega_{pc}$ is below unity ($0\text{ dB}$):
  $$\text{GM} = -20\log_{10}\vert{}T(j\omega_{pc})\vert{} = 20\log_{10}\left( \frac{1}{\vert{}T(j\omega_{pc})\vert{}} \right) \quad (\text{in dB})$$
  - **Stability Requirement:** $\text{GM} > 0\text{ dB}$ (i.e., $\vert{}T(j\omega_{pc})\vert{} < 1$) is required for stability.
  - **Practical Design Target:** $\text{GM} \ge 6\text{ dB} \text{ to } 10\text{ dB}$.

### Design for Stability: Dominant-Pole Frequency Compensation

If an uncompensated multi-stage amplifier has too many high-frequency poles below $\omega_{gc}$ (resulting in $\text{PM} < 45^\circ$ or instability), **dominant-pole compensation** adds a compensation capacitor $C_C$ (often via **Miller compensation** across an intermediate gain stage) to create a new low-frequency dominant pole $f_{p1}$ that forces $\vert{}T(j\omega)\vert{}$ to roll off at $-20\text{ dB/decade}$ and cross $0\text{ dB}$ **before** the second pole $f_{p2}$ contributes significant phase shift ($\omega_{gc} \le \omega_{p2} \implies \text{PM} \ge 45^\circ$).

---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[16-Amplifier-Frequency-Response|← Previous]] | [[18-Power-Amplifiers-Large-Signal-Amplifiers|Next →]] | [[CHEATSHEET|Cheat Sheet]]
