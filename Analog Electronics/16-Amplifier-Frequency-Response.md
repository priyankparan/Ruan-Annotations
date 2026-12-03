---
subject: "Analog Electronics"
topic: 16
status: complete
tags:
  - ec
  - analog-electronics
---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[15-Multistage-Amplifiers-and-Coupling-Schemes|← Previous]] | [[17-Feedback-Amplifiers|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 16. Amplifier Frequency Response

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Amplifier Frequency Response))
    Response Fundamentals
      General Bode Magnitude and Phase Plots
      "Cutoff Frequencies $$f_L$$ and $$f_H$$"
      Bandwidth and Gain-Bandwidth Product
      Decibel Scale dB
    Low-Frequency Analysis
      "Coupling Capacitors $$C_{C1},\; C_{C2}$$"
      "Bypass Capacitor $$C_E$$ and $$C_S$$"
      Dominant Low-Frequency Pole
    High-Frequency Analysis
      Internal Parasitic Capacitances
      Miller Theorem and Capacitance Multiplication
      "High-Frequency Hybrid-$$\pi$$ Model"
      "Transition Frequency $$f_T$$"
    Multistage Dynamics
      Bandwidth Shrinkage in Cascaded Stages
```

## 16.1 General Frequency Response Curve (Bode Plot) of an AC Amplifier

Every practical AC-coupled amplifier exhibits a **bandpass frequency response**: its small-signal voltage gain $A_v(j\omega) = \vert{}A_v(j\omega)\vert{} e^{j\phi(\omega)}$ remains essentially constant over an intermediate **midband** range of frequencies, but drops off at both **very low frequencies** and **very high frequencies**.

![Figure 16.1](./assets/Figure-16.1.png)
> *Figure 16.1: Asymptotic Bode magnitude (in $\text{dB}$) and phase (in degrees) plots of a capacitively coupled AC amplifier across logarithmic frequency, illustrating the flat midband gain $A_{v,\text{mid}}$, the $-3\text{ dB}$ lower and upper cutoff frequencies $f_L$ and $f_H$, the $3\text{-dB}$ bandwidth $\text{BW}$, and the $\pm 20\text{ dB/decade}$ asymptotic roll-off slopes.*

### Three Frequency Regimes

1. **Low-Frequency Band ($f < f_L$):**
   External **coupling capacitors** ($C_{C1}, C_{C2}$) and **bypass capacitors** ($C_E$ or $C_S$) present high capacitive reactance $X_C = \frac{1}{2\pi f C}$ that can no longer be treated as short circuits. These series/shunt high-pass RC networks attenuate low-frequency signals and introduce leading phase shifts ($+45^\circ$ per pole at the corner frequency, approaching $+90^\circ$ per pole as $f \to 0$).
2. **Midband Region ($f_L < f < f_H$):**
   External coupling and bypass capacitors behave effectively as **short circuits**, while tiny internal transistor parasitic capacitances behave effectively as **open circuits**. The voltage gain is constant at its **midband value** $A_{v,\text{mid}}$, with a constant phase shift ($0^\circ$ for non-inverting stages; $180^\circ$ for inverting stages).
3. **High-Frequency Band ($f > f_H$):**
   Internal transistor junction/oxide capacitances ($C_{be}, C_{bc}$ in BJTs; $C_{gs}, C_{gd}$ in MOSFETs) and stray wiring capacitances present low capacitive reactance $X_C = \frac{1}{2\pi f C}$, shunting signal currents to AC ground. These low-pass RC networks attenuate high-frequency signals and introduce lagging phase shifts ($-45^\circ$ per pole at the corner frequency, approaching $-90^\circ$ per pole as $f \to \infty$).

---

## 16.2 Low Cutoff Frequency $f_L$, High Cutoff Frequency $f_H$, and Bandwidth $\text{BW} = f_H - f_L$

### 1. Half-Power ($-3\text{ dB}$) Cutoff Frequencies

* **Lower Cutoff Frequency ($f_L$):** The low frequency at which the voltage gain magnitude drops to $\frac{1}{\sqrt{2}} \approx 0.7071$ of its midband value—corresponding to a $-3.01\text{ dB}$ ($\approx -3\text{ dB}$) reduction in gain and a **halving of output signal power** ($P_{\text{out}} = \frac{1}{2} P_{\text{out,mid}}$):
  $$\left\vert{} A_v(j 2\pi f_L) \right\vert{} = \frac{\vert{}A_{v,\text{mid}}\vert{}}{\sqrt{2}}$$
* **Upper Cutoff Frequency ($f_H$):** The high frequency at which the voltage gain magnitude again drops to $\frac{1}{\sqrt{2}} \approx 0.7071$ of its midband value ($-3\text{ dB}$):
  $$\left\vert{} A_v(j 2\pi f_H) \right\vert{} = \frac{\vert{}A_{v,\text{mid}}\vert{}}{\sqrt{2}}$$

### 2. Bandwidth ($\text{BW}$)

The **$3\text{-dB}$ bandwidth** of the amplifier is the width of the passband between the lower and upper cutoff frequencies:

$$\text{BW} = f_H - f_L$$

For wideband AC amplifiers where $f_H \gg f_L$ (typically $f_H > 100\,f_L$), the bandwidth simplifies accurately to:

$$\text{BW} \approx f_H$$

*(For a **direct-coupled** amplifier without coupling/bypass capacitors, $f_L = 0\text{ Hz}$ and $\text{BW} = f_H$.)*

---

## 16.3 Gain-Bandwidth Product (GBW)

For a single-pole high-frequency voltage amplifier whose transfer function is dominated by a single upper corner frequency $f_H$:

$$A_v(jf) = \frac{A_{v,\text{mid}}}{1 + j\left(\frac{f}{f_H}\right)}$$

At frequencies well above $f_H$ ($f \gg f_H$), the gain magnitude rolls off inversely with frequency at $-20\text{ dB/decade}$:

$$\vert{}A_v(jf)\vert{} \approx \frac{\vert{}A_{v,\text{mid}}\vert{}}{f / f_H} \implies \vert{}A_v(jf)\vert{} \cdot f = \vert{}A_{v,\text{mid}}\vert{} \cdot f_H = \text{constant}$$

This invariant product is defined as the **Gain-Bandwidth Product ($\text{GBW}$)** (or **unity-gain frequency** $f_u$, the frequency at which $\vert{}A_v\vert{} = 1$ or $0\text{ dB}$):

$$\text{GBW} = \vert{}A_{v,\text{mid}}\vert{} \cdot \text{BW} \approx \vert{}A_{v,\text{mid}}\vert{} \cdot f_H$$

**Key Design Trade-Off:** For a given transistor and bias current, $\text{GBW}$ is fixed by device physics and parasitic capacitances. Increasing the midband voltage gain $\vert{}A_{v,\text{mid}}\vert{}$ (for example, by increasing collector/drain load resistance $R_C$ or $R_D$) proportionally **reduces the bandwidth** $f_H$, and vice versa.

---


![Figure 16.6](./assets/Figure-16.6.png)
> *Figure 16.6: Complete amplifier Bode magnitude response showing low cutoff $f_L$, midband flat gain $A_{v,\\text{mid}}$, high cutoff $f_H$, bandwidth $\\text{BW}$, and gain-bandwidth product $\\text{GBW}$.*

## 16.4 Decibel Scale for Gain (dB Voltage Gain and dB Power Gain)

Because cascaded amplifier stages multiply linear gains while frequency responses span many orders of magnitude, amplifier gains are expressed logarithmically in **decibels ($\text{dB}$)**:

1. **Power Gain in Decibels ($A_{p(\text{dB})}$):**
   Defined fundamentally as $10$ times the base-$10$ logarithm of the ratio of output power $P_{\text{out}}$ to input power $P_{\text{in}}$:
   $$A_{p(\text{dB})} = 10 \log_{10} \left( \frac{P_{\text{out}}}{P_{\text{in}}} \right) = 10 \log_{10} A_p$$
2. **Voltage Gain in Decibels ($A_{v(\text{dB})}$):**
   Since power is proportional to voltage squared ($P = V^2 / R$), substituting $P_{\text{out}}/P_{\text{in}} = (V_{\text{out}}/V_{\text{in}})^2$ into the power-gain definition (when input and output impedances are equal, or by standard IEEE voltage-ratio convention) yields:
   $$A_{v(\text{dB})} = 20 \log_{10} \left\vert{} \frac{v_{\text{out}}}{v_{\text{in}}} \right\vert{} = 20 \log_{10} \vert{}A_v\vert{}$$
3. **Current Gain in Decibels ($A_{i(\text{dB})}$):**
   $$A_{i(\text{dB})} = 20 \log_{10} \left\vert{} \frac{i_{\text{out}}}{i_{\text{in}}} \right\vert{} = 20 \log_{10} \vert{}A_i\vert{}$$

### Essential Decibel Reference Ratios

| Linear Magnitude Ratio ($\vert{}A_v\vert{}$) | Voltage / Current Gain ($\text{dB}$) | Power Ratio ($A_p$) | Power Gain ($\text{dB}$) | Physical Significance |
| :---: | :---: | :---: | :---: | :--- |
| $1$ | $0\text{ dB}$ | $1$ | $0\text{ dB}$ | Unity gain (buffer) |
| $\frac{1}{\sqrt{2}} \approx 0.707$ | $-3.01\text{ dB} \approx -3\text{ dB}$ | $0.5$ | $-3.01\text{ dB} \approx -3\text{ dB}$ | Half-power ($3\text{-dB}$) cutoff point |
| $\sqrt{2} \approx 1.414$ | $+3.01\text{ dB} \approx +3\text{ dB}$ | $2$ | $+3.01\text{ dB} \approx +3\text{ dB}$ | Power doubled |
| $2$ | $+6.02\text{ dB} \approx +6\text{ dB}$ | $4$ | $+12.04\text{ dB}$ | Voltage doubled ($-6\text{ dB/octave}$ slope) |
| $10$ | $+20\text{ dB}$ | $100$ | $+20\text{ dB}$ (for $P \times 100$) | One decade of voltage ($-20\text{ dB/decade}$ slope) |
| $100$ | $+40\text{ dB}$ | $10^4$ | $+40\text{ dB}$ | Two decades of voltage |

---


![Figure 16.8](./assets/Figure-16.8.png)
> *Figure 16.8: Decibel voltage gain ($20\\log_{10}|A_v|$) and power gain ($10\\log_{10}|A_p|$) curves versus linear gain ratio showing $-3\\text{ dB}$ and $-20\\text{ dB/dec}$ landmarks.*

## 16.5 Low-Frequency Response: Effect of Coupling Capacitors ($C_{C1}$, $C_{C2}$) and Bypass Capacitor ($C_E$ / $C_S$)

Consider a standard single-stage Common-Emitter (or Common-Source) amplifier containing three external low-frequency capacitors:
* **Input coupling capacitor ($C_{C1}$)** between source $(v_s, R_{\text{sig}})$ and base/gate.
* **Output coupling capacitor ($C_{C2}$)** between collector/drain and external load $R_L$.
* **Emitter/source bypass capacitor ($C_E$ or $C_S$)** across $R_E$ or $R_S$.

![Figure 16.2](./assets/Figure-16.2.png)
> *Figure 16.2: Low-frequency small-signal equivalent circuit of a BJT Common-Emitter amplifier showing the three independent high-pass RC time constants formed by input coupling capacitor $C_{C1}$, emitter bypass capacitor $C_E$, and output coupling capacitor $C_{C2}$.*

Each capacitor $C_k$ interacts with the **Thévenin equivalent resistance $R_{\text{eq},k}$** seen across its two terminals (with all other coupling/bypass capacitors treated as short circuits and independent signal sources zeroed) to form an individual **corner (break) frequency** $f_k$:

$$f_k = \frac{1}{2\pi R_{\text{eq},k} C_k}$$

### 1. Input Coupling Capacitor Corner Frequency ($f_{L1}$)
With $C_E$ shorted, the resistance seen looking to the right of $C_{C1}$ is $R_{\text{in}} = R_B \parallel r_\pi$ (for BJT CE) or $R_{\text{in}} = R_G$ (for MOSFET CS), and to the left is $R_{\text{sig}}$. Thus, the total resistance in series with $C_{C1}$ is $R_{\text{eq},1} = R_{\text{sig}} + R_{\text{in}}$:

$$f_{L1} = \frac{1}{2\pi (R_{\text{sig}} + R_{\text{in}}) C_{C1}}$$

### 2. Output Coupling Capacitor Corner Frequency ($f_{L2}$)
Looking into the collector/drain with $v_s = 0$, the resistance to the left of $C_{C2}$ is $R_{\text{out}} = R_C \parallel r_o$ (or $R_D \parallel r_o$) and to the right is $R_L$, giving $R_{\text{eq},2} = R_{\text{out}} + R_L$:

$$f_{L2} = \frac{1}{2\pi (R_{\text{out}} + R_L) C_{C2}}$$

### 3. Emitter / Source Bypass Capacitor Corner Frequency ($f_{L3}$)
* **For BJT Emitter Bypass Capacitor ($C_E$):**
  With $C_{C1}$ and $C_{C2}$ shorted and $v_s = 0$, the resistance looking upward into the emitter terminal (from the emitter-follower resistance reflection rule, Section 13.5) is $R_{oe} = r_e + \frac{R_{\text{sig}} \parallel R_B}{\beta + 1}$. Placing $R_E$ in parallel gives:
  $$R_{\text{eq},3} = R_E \parallel \left( r_e + \frac{R_{\text{sig}} \parallel R_B}{\beta + 1} \right) \implies f_{L3} = \frac{1}{2\pi R_{\text{eq},3} C_E}$$
  *(Note: $C_E$ also introduces a low-frequency **zero** at $f_{zE} = \frac{1}{2\pi R_E C_E} \ll f_{L3}$, below which the gain levels off at the unbypassed CE gain rather than dropping to zero.)*
* **For MOSFET Source Bypass Capacitor ($C_S$):**
  Looking upward into the source terminal presents $\frac{1}{g_m}$ (or $\frac{1}{g_m + g_{mb}}$ with body effect) in parallel with $R_S$:
  $$R_{\text{eq},3} = R_S \parallel \frac{1}{g_m} \implies f_{L3} = \frac{1}{2\pi \left( R_S \parallel \frac{1}{g_m} \right) C_S}$$

**Key Design Insight:** Because $R_{\text{eq},3}$ is very small ($\sim r_e$ or $1/g_m$, typically tens of ohms), **$C_E$ (or $C_S$) must be much larger** (typically $10\text{–}100\text{ }\mu\text{F}$) than $C_{C1}$ and $C_{C2}$ to keep $f_{L3}$ low!

---

## 16.6 Dominant Low-Frequency Pole Determination

In the low-frequency regime, the amplifier's transfer function takes the factored form:

$$A_v(s) = A_{v,\text{mid}} \left( \frac{s}{s + \omega_{L1}} \right) \left( \frac{s}{s + \omega_{L2}} \right) \left( \frac{s + \omega_{zE}}{s + \omega_{L3}} \right)$$

where $\omega_{Lk} = 2\pi f_{Lk}$. Two standard engineering methods determine the overall $-3\text{ dB}$ lower cutoff frequency $f_L$:

1. **Dominant-Pole Approximation:**
   If one corner frequency is **at least $4\times$ to $5\times$ higher** than all other low-frequency poles (e.g., $f_{L3} \ge 4 \max(f_{L1}, f_{L2})$), that highest pole dominates the low-frequency roll-off:
   $$f_L \approx \max(f_{L1}, f_{L2}, f_{L3})$$
2. **Short-Circuit Time-Constant (SCTC) Method (General Formula):**
   When multiple low-frequency poles lie close together, the overall $-3\text{ dB}$ lower cutoff frequency $f_L$ is accurately estimated by summing the reciprocal time constants (pole frequencies) of all individual capacitors:
   $$f_L \approx \sum_{k=1}^{m} f_{Lk} = \frac{1}{2\pi} \sum_{k=1}^{m} \frac{1}{R_{\text{eq},k} C_k}$$
   *(More precisely, including the bypass zero $f_{zE}$: $f_L \approx \sqrt{f_{L1}^2 + f_{L2}^2 + f_{L3}^2 - 2 f_{zE}^2}$ when poles are close; for three coincident poles $f_{L1} = f_{L2} = f_{L3} = f_0$, $f_L = \frac{f_0}{\sqrt{2^{1/3} - 1}} \approx 1.96\,f_0$.)*

---

## 16.7 High-Frequency Response: Internal Transistor Parasitic Capacitances and Stray Wiring Capacitance

At high frequencies ($f > f_H$), internal physical charge-storage capacitances inside the transistor and parasitic PCB/interconnect wiring capacitances ($C_{wi}, C_{wo}$) limit how rapidly node voltages can change.

![Figure 16.3](./assets/Figure-16.3.png)
> *Figure 16.3: High-frequency hybrid-$\pi$ small-signal models including internal parasitic capacitances and stray wiring capacitances: (a) BJT model with base spreading resistance $r_x$, diffusion/depletion capacitance $C_\pi$ ($C_{be}$), and collector-base depletion capacitance $C_\mu$ ($C_{bc}$); (b) MOSFET model with gate-source capacitance $C_{gs}$, gate-drain overlap capacitance $C_{gd}$, and drain-body capacitance $C_{db}$.*

### 1. BJT Internal Parasitic Capacitances
* **Base-Emitter Capacitance ($C_\pi$ or $C_{be}$):**
  Sum of the emitter-base junction depletion capacitance $C_{je}$ and the forward-bias minority-carrier diffusion capacitance $C_d = \tau_F g_m$ (where $\tau_F$ is the forward base transit time):
  $$C_\pi = C_{je} + \tau_F g_m$$
  Typically $C_\pi$ ranges from a few $\text{pF}$ in RF BJTs to tens of $\text{pF}$ in general-purpose BJTs.
* **Collector-Base Capacitance ($C_\mu$ or $C_{bc}$):**
  Depletion capacitance of the reverse-biased collector-base junction ($C_{jc}$), typically $0.5\text{ pF}$ to $5\text{ pF}$. Although physically small, $C_\mu$ bridges directly between the high-gain collector output and base input, causing severe high-frequency bandwidth degradation via the **Miller effect**.
* **Base Spreading Resistance ($r_x$ or $r_{bb'}$):**
  Physical bulk resistance ($10\text{ }\Omega\text{–}100\text{ }\Omega$) between the external base contact $B$ and the internal active base node $B'$.

### 2. MOSFET Internal Parasitic Capacitances
* **Gate-to-Source Capacitance ($C_{gs}$):**
  In saturation, equals $\frac{2}{3} W L C_{\text{ox}} + W L_{\text{ov}} C_{\text{ox}}$ (where $L_{\text{ov}}$ is the gate-source overlap length).
* **Gate-to-Drain Capacitance ($C_{gd}$):**
  In saturation (channel pinched off at drain), consists purely of the gate-drain overlap capacitance $W L_{\text{ov}} C_{\text{ox}}$. Like $C_\mu$ in a BJT, $C_{gd}$ acts as a feedback capacitance subject to Miller multiplication.
* **Drain-to-Body ($C_{db}$) and Source-to-Body ($C_{sb}$) Capacitances:**
  Reverse-biased PN junction depletion capacitances between the drain/source diffusion wells and the substrate.

---

## 16.8 Miller's Theorem and Miller Multiplication of Feedback Capacitance

In Common-Emitter (CE) and Common-Source (CS) amplifiers, the bridging feedback capacitance ($C_f = C_\mu$ for BJT; $C_f = C_{gd}$ for MOSFET) connects directly between the input node ($v_1$) and the inverted output node ($v_2 = A_v v_1$, where $A_v < 0$). **Miller's Theorem** decomposes this floating feedback impedance $Z_f = \frac{1}{s C_f}$ into two separate **grounded shunt impedances** $Z_{M1}$ (at the input) and $Z_{M2}$ (at the output).

![Figure 16.4](./assets/Figure-16.4.png)
> *Figure 16.4: Miller's Theorem transformation: (a) floating feedback capacitance $C_f$ bridging input node $1$ and output node $2$ with voltage gain $A_v = v_2/v_1$, and (b) decoupled equivalent circuit with shunt input Miller capacitance $C_{M,\text{in}} = C_f (1 - A_v)$ and shunt output Miller capacitance $C_{M,\text{out}} = C_f (1 - 1/A_v)$.*

### Exact Derivation of Miller Capacitances

1. **Current Leaving Input Node 1 Through $C_f$:**
   $$i_1 = s C_f (v_1 - v_2) = s C_f \left( v_1 - A_v v_1 \right) = s \left[ C_f (1 - A_v) \right] v_1$$
   Therefore, looking into Node 1, $C_f$ is equivalent to a grounded shunt **input Miller capacitance** $C_{M,\text{in}}$:
   $$C_{M,\text{in}} = C_f (1 - A_v)$$
   For an inverting amplifier with large negative gain $A_v = -\vert{}A_v\vert{} < 0$:
   $$C_{M,\text{in}} = C_f (1 + \vert{}A_v\vert{})$$
   **Key Fact (Miller Multiplication):** A tiny $2\text{ pF}$ collector-base capacitance $C_\mu$ in a CE amplifier with voltage gain $A_v = -100$ appears at the base input as a massive $C_{M,\text{in}} = 2\text{ pF} \times (1 + 100) = 202\text{ pF}$ capacitance!
2. **Current Leaving Output Node 2 Through $C_f$:**
   $$i_2 = s C_f (v_2 - v_1) = s C_f \left( v_2 - \frac{v_2}{A_v} \right) = s \left[ C_f \left( 1 - \frac{1}{A_v} \right) \right] v_2$$
   Therefore, looking into Node 2, $C_f$ is equivalent to a grounded shunt **output Miller capacitance** $C_{M,\text{out}}$:
   $$C_{M,\text{out}} = C_f \left( 1 - \frac{1}{A_v} \right) = C_f \left( 1 + \frac{1}{\vert{}A_v\vert{}} \right) \approx C_f \quad (\text{for } \vert{}A_v\vert{} \gg 1)$$

---

## 16.9 High-Frequency Equivalent Circuit Analysis

Applying Miller's Theorem decouples the high-frequency hybrid-$\pi$ model into two independent single-pole low-pass RC networks—an **input RC network** (pole $f_{H1}$) and an **output RC network** (pole $f_{H2}$):

### 1. BJT Common-Emitter High-Frequency Poles
* **Total Shunt Input Capacitance ($C_{\text{in}}$):**
  $$C_{\text{in}} = C_\pi + C_{wi} + C_\mu (1 + \vert{}A_{v,\text{mid}}\vert{})$$
  where $\vert{}A_{v,\text{mid}}\vert{} = g_m (r_o \parallel R_C \parallel R_L)$.
* **Effective Input Thévenin Resistance ($R_{\text{th,in}}$):**
  Looking into the internal base node $B'$, the parallel resistance to AC ground is:
  $$R_{\text{th,in}} = r_\pi \parallel \left[ r_x + (R_{\text{sig}} \parallel R_B) \right]$$
  yielding the **input high-frequency corner frequency**:
  $$f_{H1} = \frac{1}{2\pi R_{\text{th,in}} C_{\text{in}}}$$
* **Total Shunt Output Capacitance ($C_{\text{out}}$) and Output Corner Frequency ($f_{H2}$):**
  $$C_{\text{out}} = C_{wo} + C_{cs} + C_\mu \left( 1 + \frac{1}{\vert{}A_{v,\text{mid}}\vert{}} \right), \qquad R_{\text{th,out}} = r_o \parallel R_C \parallel R_L$$
  $$f_{H2} = \frac{1}{2\pi R_{\text{th,out}} C_{\text{out}}}$$

### 2. MOSFET Common-Source High-Frequency Poles
Replacing $r_\pi \to \infty$, $r_x = 0$, $C_\pi \to C_{gs}$, $C_\mu \to C_{gd}$, and $R_B \to R_G$:
* **Input Pole:**
  $$C_{\text{in}} = C_{gs} + C_{wi} + C_{gd}(1 + g_m R'_L), \qquad R_{\text{th,in}} = R_{\text{sig}} \parallel R_G \implies f_{H1} = \frac{1}{2\pi R_{\text{th,in}} C_{\text{in}}}$$
* **Output Pole:**
  $$C_{\text{out}} = C_{db} + C_{wo} + C_{gd}\left(1 + \frac{1}{g_m R'_L}\right), \qquad R_{\text{th,out}} = r_o \parallel R_D \parallel R_L \implies f_{H2} = \frac{1}{2\pi R_{\text{th,out}} C_{\text{out}}}$$

### 3. Overall Upper Cutoff Frequency ($f_H$) — Open-Circuit Time-Constant (OCTC) Method
* **Dominant-Pole Case:** Because Miller multiplication makes $C_{\text{in}}$ very large, $f_{H1} \ll f_{H2}$ typically holds, so $f_H \approx f_{H1}$.
* **General OCTC Formula (Valid Even Without Miller Approximation):** Summing the open-circuit time constants $\tau_i = R_{i0} C_i$ of every capacitor in the high-frequency circuit (evaluated one at a time with all other capacitors open-circuited and independent sources zeroed) yields an accurate, conservative estimate of the $-3\text{ dB}$ upper cutoff frequency:
  $$\omega_H = 2\pi f_H \approx \frac{1}{\sum_{i} R_{i0} C_i}$$

---

## 16.10 Transition Frequency $f_T$ (Unity-Gain Bandwidth) of BJT and MOSFET

The **transition frequency $f_T$** (also called the **current-gain–bandwidth product** or **unity-gain frequency**) is the fundamental high-frequency figure of merit of a transistor, defined as the frequency at which the magnitude of the **short-circuit common-emitter (or common-source) current gain** $\vert{}h_{fe}(jf)\vert{}$ drops to unity ($1$ or $0\text{ dB}$).

### 1. Derivation of $f_T$ for a BJT
Short-circuiting the collector to AC ground ($v_{ce} = 0$) in the high-frequency hybrid-$\pi$ model places $C_\mu$ directly in parallel with $C_\pi$ across the input port:
* Input base current: $i_b = v_\pi \left[ \frac{1}{r_\pi} + j\omega (C_\pi + C_\mu) \right]$
* Short-circuit collector current (neglecting tiny feed-forward current through $C_\mu$): $i_c \approx g_m v_\pi$
* Frequency-dependent short-circuit current gain $\beta(j\omega) = h_{fe}(j\omega)$:
  $$\beta(j\omega) = \frac{i_c}{i_b} = \frac{g_m r_\pi}{1 + j\omega r_\pi (C_\pi + C_\mu)} = \frac{\beta_0}{1 + j\left(\frac{f}{f_\beta}\right)}$$
  where $\beta_0$ is the low-frequency current gain and $f_\beta$ is the **$\beta$-cutoff frequency** ($-3\text{ dB}$ point of current gain):
  $$f_\beta = \frac{1}{2\pi r_\pi (C_\pi + C_\mu)}$$
* Setting $\vert{}\beta(j f_T)\vert{} = 1$ (for $\beta_0 \gg 1$) yields:
  $$f_T = \beta_0 f_\beta = \frac{g_m}{2\pi (C_\pi + C_\mu)}$$
  *(Note: Since $g_m = I_{CQ}/V_T$ increases linearly with $I_{CQ}$ while $C_\pi = C_{je} + \tau_F g_m$, $f_T$ initially rises with $I_{CQ}$, reaches a peak $\approx \frac{1}{2\pi \tau_F}$ at optimal bias current, and then rolls off at very high currents due to high-level injection / Kirk effect.)*

### 2. Derivation of $f_T$ for a MOSFET
Short-circuiting the drain to AC ground ($v_{ds} = 0$) gives input gate current $i_g = j\omega (C_{gs} + C_{gd}) v_{gs}$ and output drain current $i_d = g_m v_{gs}$, so $\left\vert{}\frac{i_d}{i_g}\right\vert{} = \frac{g_m}{2\pi f (C_{gs} + C_{gd})}$. Setting this ratio to $1$ gives:

$$f_T = \frac{g_m}{2\pi (C_{gs} + C_{gd})}$$

Substituting $g_m = \mu_n C_{\text{ox}} \frac{W}{L} V_{OV}$ and $C_{gs} \approx \frac{2}{3} W L C_{\text{ox}} \gg C_{gd}$ shows how device scaling drives speed:

$$f_T \approx \frac{3 \mu_n V_{OV}}{4\pi L^2}$$

> [!important] Key Fact
> Reducing channel length $L$ increases MOSFET transition frequency $f_T$ quadratically ($\propto 1/L^2$), explaining why modern deep-submicron CMOS transistors achieve $f_T > 300\text{ GHz}$.

---


![Figure 16.7](./assets/Figure-16.7.png)
> *Figure 16.7: High-frequency hybrid-$\\pi$ BJT/MOSFET model ($C_\\pi, C_\\mu$ / $C_{gs}, C_{gd}$) and unity-gain transition frequency $f_T$ roll-off curve.*

## 16.11 Multistage Frequency Response: Bandwidth Shrinkage in Cascaded Identical Stages

When $n$ identical, non-interacting single-pole amplifier stages are cascaded in series, their individual transfer functions multiply, causing the overall passband to narrow (**bandwidth shrinkage**).

![Figure 16.5](./assets/Figure-16.5.png)
> *Figure 16.5: Bandwidth shrinkage in $n$ cascaded identical single-pole stages: as $n$ increases from $1$ to $4$, the midband gain multiplies by $n$ in $\text{dB}$ ($n \cdot A_{v(\text{dB})}$), while the overall $-3\text{ dB}$ upper cutoff frequency $f_{H,n}$ shrinks inward and the lower cutoff frequency $f_{L,n}$ shifts upward.*

### Derivation of Overall Cutoff Frequencies for $n$ Identical Stages

1. **High-Frequency Bandwidth Shrinkage ($f_{H,n}$):**
   For $n$ identical stages each with upper cutoff frequency $f_H$, the overall normalized high-frequency gain magnitude is:
   $$\left\vert{} \frac{A_{v,\text{total}}(jf)}{A_{v,\text{mid,total}}} \right\vert{} = \left[ \frac{1}{\sqrt{1 + \left(\frac{f}{f_H}\right)^2}} \right]^n = \frac{1}{\left[ 1 + \left(\frac{f}{f_H}\right)^2 \right]^{n/2}}$$
   Setting this magnitude equal to $\frac{1}{\sqrt{2}}$ ($-3\text{ dB}$ point for the *overall* cascade) at $f = f_{H,n}$:
   $$\left[ 1 + \left(\frac{f_{H,n}}{f_H}\right)^2 \right]^{n/2} = \sqrt{2} \implies 1 + \left(\frac{f_{H,n}}{f_H}\right)^2 = 2^{1/n}$$
   Solving for the overall upper cutoff frequency $f_{H,n}$ gives:
   $$f_{H,n} = f_H \sqrt{2^{1/n} - 1}$$
2. **Low-Frequency Bandwidth Shrinkage ($f_{L,n}$):**
   By exact duality, setting $\left[ 1 + \left(\frac{f_L}{f_{L,n}}\right)^2 \right]^{-n/2} = \frac{1}{\sqrt{2}}$ yields the overall lower cutoff frequency $f_{L,n}$:
   $$f_{L,n} = \frac{f_L}{\sqrt{2^{1/n} - 1}}$$

### Numerical Bandwidth Shrinkage Factors ($\sqrt{2^{1/n} - 1}$)

| Number of Identical Stages ($n$) | Shrinkage Factor $\sqrt{2^{1/n} - 1}$ | Overall Upper Cutoff ($f_{H,n}$) | Overall Lower Cutoff ($f_{L,n}$) |
| :---: | :---: | :---: | :---: |
| $1$ | $1.000$ | $1.000\,f_H$ | $1.000\,f_L$ |
| $2$ | $0.6436$ | $0.644\,f_H$ ($35.6\%$ reduction) | $1.554\,f_L$ |
| $3$ | $0.5098$ | $0.510\,f_H$ ($49.0\%$ reduction) | $1.961\,f_L$ |
| $4$ | $0.4350$ | $0.435\,f_H$ ($56.5\%$ reduction) | $2.299\,f_L$ |

---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[15-Multistage-Amplifiers-and-Coupling-Schemes|← Previous]] | [[17-Feedback-Amplifiers|Next →]] | [[CHEATSHEET|Cheat Sheet]]
