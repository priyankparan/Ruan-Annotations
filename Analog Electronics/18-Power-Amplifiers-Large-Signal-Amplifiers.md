---
subject: "Analog Electronics"
topic: 18
status: figures-pending
tags:
  - ec
  - analog-electronics
---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[17-Feedback-Amplifiers|← Previous]] | [[19-Differential-Amplifiers|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 18. Power Amplifiers (Large-Signal Amplifiers)

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Power Amplifiers))
    Fundamentals and Classification
      Small-Signal vs Large-Signal
      Conduction Angle Classes A B AB C D
    Class A Topologies
      Series-Fed Class A 25 Percent
      Transformer-Coupled Class A 50 Percent
    Class B and Class AB
      Push-Pull Complementary Symmetry
      Crossover Distortion and Diode Biasing
      Class B Efficiency 78.5 Percent
    High-Efficiency Classes
      Class C Tuned Amplifier
      Class D Switching Amplifier
    Distortion and Thermal Design
      Total Harmonic Distortion THD
      Heat Sinks and Thermal Resistance
```

## 18.1 Small-Signal vs Large-Signal Amplifier Differences

An audio, RF, or motor-drive amplification chain terminates in a **power amplifier (large-signal amplifier)** whose primary objective is not high voltage gain, but rather delivering substantial **AC signal power** ($P_L = I_{L,\text{rms}}^2 R_L$, from hundreds of milliwatts to kilowatts) into a low-impedance load (such as an $8\text{ }\Omega$ loudspeaker or $50\text{ }\Omega$ antenna) with high **power conversion efficiency** ($\eta$) and tolerable **harmonic distortion**.

| Design Parameter | Small-Signal Amplifier | Large-Signal (Power) Amplifier |
| :--- | :--- | :--- |
| **Signal Excursion** | Tiny ($\vert{}v_{be}\vert{} \ll 26\text{ mV}$, $\Delta i_C \ll I_{CQ}$) | Spans nearly the full load line (from cutoff to saturation) |
| **Analysis Method** | Linear small-signal equivalent circuit ($g_m, r_\pi, r_o$) | Graphical load-line analysis and Fourier harmonic expansion |
| **Primary Performance Metric** | Voltage gain ($A_v$), bandwidth, input impedance, noise | Power conversion efficiency ($\eta$), maximum output power ($P_{L,\max}$), THD |
| **Nonlinearity & Distortion** | Negligible (linear Taylor approximation holds) | Significant curvature of $I\text{-}V$ curves generates harmonics ($2f, 3f, \dots$) |
| **Thermal Management** | Negligible heat dissipation (milliwatts) | High junction power dissipation ($P_D$ in watts); requires heat sinks |
| **Load Impedance ($R_L$)** | High ($\text{k}\Omega$ to $\text{M}\Omega$) | Low ($4\text{ }\Omega$ to $50\text{ }\Omega$, often impedance-matched) |

---

## 18.2 Classification of Power Amplifiers by Conduction Angle: Class A ($360^\circ$), Class B ($180^\circ$), Class AB ($180^\circ$–$360^\circ$), Class C ($<180^\circ$), Class D (Switching)

Power amplifiers are classified into distinct operating classes according to the **conduction angle** $\theta_c$—the fraction of one $360^\circ$ ($2\pi\text{ rad}$) sinusoidal input cycle during which an active output transistor conducts collector/drain current.

![Figure 18.1](./assets/Figure-18.1.png)
> *Figure 18.1: Collector current waveforms $i_C(\theta)$ over one complete $360^\circ$ sinusoidal cycle illustrating the conduction angles for Class A ($\theta_c = 360^\circ$), Class AB ($180^\circ < \theta_c < 360^\circ$), Class B ($\theta_c = 180^\circ$), and Class C ($\theta_c < 180^\circ$).*

1. **Class A ($\theta_c = 360^\circ$):**
   - The transistor is biased near the center of the active load line so that collector current flows continuously throughout the **entire $360^\circ$ cycle**.
   - **Trade-Off:** Lowest nonlinear distortion (highest linearity), but continuous quiescent current draws steady DC power even with zero input signal, limiting maximum theoretical efficiency to $25\%$ (series-fed) or $50\%$ (transformer-coupled).

2. **Class B ($\theta_c = 180^\circ$):**
   - Each transistor is biased right at the edge of cutoff ($I_{CQ} = 0\text{ A}$) and conducts for **exactly half ($180^\circ$) of the input cycle**. Two complementary transistors operate in a **push-pull** arrangement to reconstruct both halves of the waveform.
   - **Trade-Off:** Zero quiescent power dissipation and high maximum theoretical efficiency ($\frac{\pi}{4} \approx 78.5\%$), but suffers from **crossover distortion** around the zero crossings.

3. **Class AB ($180^\circ < \theta_c < 360^\circ$):**
   - Each push-pull transistor is biased slightly into conduction ($I_{CQ} \ll I_{C,\text{peak}}$), conducting for slightly more than $180^\circ$ while the opposing transistor turns OFF smoothly.
   - **Trade-Off:** Eliminates crossover distortion while preserving high efficiency ($60\%\text{–}75\%$), making Class AB the industry standard for high-fidelity linear audio power amplifiers.

4. **Class C ($\theta_c < 180^\circ$, typically $90^\circ\text{–}150^\circ$):**
   - The transistor is biased **below cutoff** ($V_{BEQ} < 0$), conducting brief current pulses for less than half a cycle. A high-$Q$ **parallel resonant LC tank circuit** filters out harmonics and restores a pure sinusoid at the fundamental frequency.
   - **Trade-Off:** Very high efficiency ($> 80\%\text{–}90\%$), restricted strictly to narrowband RF carrier amplification (cannot amplify wideband audio without severe distortion).

5. **Class D (Switching Amplifier):**
   - Transistors operate purely as **high-speed binary switches** (either fully ON in saturation/triode with $V_{CE} \approx 0$ or fully OFF in cutoff with $I_C = 0$) driven by a Pulse-Width Modulated (PWM) ultrasonic carrier, followed by a passive low-pass LC filter.
   - **Trade-Off:** Because voltage and current never overlap significantly in an ideal switch ($P_D = V \cdot I \approx 0$), theoretical efficiency approaches **$100\%$** (practical efficiency $90\%\text{–}97\%$).

---

## 18.3 Class A Series-Fed Amplifier: Circuit, Power Dissipation, Maximum Theoretical Efficiency (25%)

In a **series-fed Class A amplifier**, the load resistor $R_C$ (or $R_L$) is connected directly in series with the collector supply $V_{CC}$ and the transistor collector.

![Figure 18.2](./assets/Figure-18.2.png)
> *Figure 18.2: (a) Series-fed Class A power amplifier circuit, and (b) collector load line showing quiescent bias point $Q(V_{CEQ}, I_{CQ})$ at the center $(V_{CC}/2, V_{CC}/(2R_C))$ and full-scale sinusoidal voltage and current excursions.*

### Derivation of Maximum Theoretical Efficiency ($25\%$)

1. **DC Input Power Drawn from Supply ($P_{\text{dc}}$):**
   Because the average value of a symmetrical sinusoidal variation around $I_{CQ}$ is zero, the supply draws a constant average DC current $I_{CQ}$ regardless of signal amplitude:
   $$P_{\text{dc}} = V_{CC} I_{CQ}$$

2. **AC Signal Power Delivered to Load ($P_{\text{ac}}$):**
   Let the collector voltage and current swing sinusoidally around $Q$ with peak amplitudes $V_p$ and $I_p = \frac{V_p}{R_C}$:
   $$v_{ce}(t) = V_p \sin(\omega t), \qquad i_c(t) = I_p \sin(\omega t)$$
   The average AC output power delivered to $R_C$ is:
   $$P_{\text{ac}} = V_{\text{rms}} I_{\text{rms}} = \left(\frac{V_p}{\sqrt{2}}\right)\left(\frac{I_p}{\sqrt{2}}\right) = \frac{V_p I_p}{2} = \frac{V_p^2}{2 R_C} = \frac{I_p^2 R_C}{2}$$

3. **Maximum Unclipped Swing Condition:**
   Centering $Q$ at the midpoint of the load line ($V_{CEQ} = \frac{V_{CC}}{2}$ and $I_{CQ} = \frac{V_{CC}}{2 R_C}$) limits the maximum undistorted peak excursions (neglecting $V_{CE,\text{sat}}$) to:
   $$V_{p,\max} = V_{CEQ} = \frac{V_{CC}}{2}, \qquad I_{p,\max} = I_{CQ} = \frac{V_{CC}}{2 R_C}$$

4. **Maximum Efficiency ($\eta_{\max}$):**
   Substituting $V_{p,\max}$ and $I_{p,\max}$ into the efficiency ratio $\eta = \frac{P_{\text{ac}}}{P_{\text{dc}}} \times 100\%$:
   $$\eta_{\max} = \frac{\frac{1}{2} V_{p,\max} I_{p,\max}}{V_{CC} I_{CQ}} \times 100\% = \frac{\frac{1}{2}\left(\frac{V_{CC}}{2}\right) I_{CQ}}{V_{CC} I_{CQ}} \times 100\% = \frac{1}{4} \times 100\% = 25\%$$

5. **Transistor Power Dissipation ($P_Q$):**
   By conservation of energy ($P_{\text{dc}} = P_{\text{ac}} + P_Q$):
   $$P_Q = P_{\text{dc}} - P_{\text{ac}} = V_{CC} I_{CQ} - \frac{V_p I_p}{2}$$
   **Key Fact (Worst-Case Heating in Class A):** Transistor power dissipation $P_Q$ is **highest when there is NO input signal** ($P_{\text{ac}} = 0 \implies P_{Q,\max} = V_{CC} I_{CQ} = 2 P_{\text{ac},\max}$)! Applying an AC signal actually *cools* a Class A transistor by transferring energy out to the load.

---

## 18.4 Class A Transformer-Coupled Amplifier: Maximum Theoretical Efficiency (50%)

Replacing the series collector resistor with an ideal output **step-down transformer** of turns ratio $a = \frac{N_1}{N_2}$ eliminates the DC voltage drop across the collector load ($R_{\text{dc}} \approx 0$) while reflecting an AC load resistance $R'_L = a^2 R_L$ to the collector.

![Figure 18.3](./assets/Figure-18.3.png)
> *Figure 18.3: (a) Transformer-coupled Class A amplifier, and (b) vertical DC load line at $V_{CEQ} = V_{CC}$ intersected by the AC load line of slope $-1/R'_L$, demonstrating collector voltage swing from $0$ to $2V_{CC}$.*

### Derivation of Maximum Theoretical Efficiency ($50\%$)

1. **Quiescent Point and AC Load Line:**
   With zero DC winding resistance, the DC load line is a vertical line at $V_{CEQ} = V_{CC}$. To achieve maximum symmetric swing on the AC load line (slope $-1/R'_L$), $I_{CQ}$ is chosen as $I_{CQ} = \frac{V_{CC}}{R'_L}$, giving:
   $$P_{\text{dc}} = V_{CC} I_{CQ}$$

2. **Doubled Peak Voltage Swing ($0$ to $2V_{CC}$):**
   Because the collapsing magnetic flux in the transformer primary induces a positive voltage swing above $V_{CC}$, the collector voltage swings symmetrically between $0\text{ V}$ and $2 V_{CC}$ ($V_{p,\max} = V_{CC}$), while collector current swings between $0$ and $2 I_{CQ}$ ($I_{p,\max} = I_{CQ}$):
   $$P_{\text{ac},\max} = \frac{V_{p,\max} I_{p,\max}}{2} = \frac{V_{CC} I_{CQ}}{2}$$

3. **Maximum Efficiency ($\eta_{\max}$):**
   $$\eta_{\max} = \frac{P_{\text{ac},\max}}{P_{\text{dc}}} \times 100\% = \frac{V_{CC} I_{CQ} / 2}{V_{CC} I_{CQ}} \times 100\% = 50\%$$

*(Note: Because $v_{CE}$ reaches $2 V_{CC}$, the transistor must have a breakdown voltage rating $BV_{CEO} > 2 V_{CC}$.)*

---

## 18.5 Class B Push-Pull Amplifier: Transformer-Coupled and Complementary-Symmetry Configurations

To eliminate quiescent standby power dissipation ($I_{CQ} = 0$), a **Class B push-pull amplifier** uses two transistors operating $180^\circ$ out of phase: one device ("push") supplies current to the load during the positive half-cycle, while the second device ("pull") sinks current from the load during the negative half-cycle.

![Figure 18.4](./assets/Figure-18.4.png)
> *Figure 18.4: Class B push-pull power amplifier topologies: (a) transformer-coupled push-pull using two identical NPN transistors and center-tapped input/output transformers, and (b) transformerless complementary-symmetry Class B stage using matched NPN ($Q_1$) and PNP ($Q_2$) emitter followers.*

### 1. Transformer-Coupled Class B Push-Pull
- Uses an input center-tapped phase-splitting transformer to drive two identical NPN transistors ($Q_1, Q_2$) with $180^\circ$ opposite base signals, and a center-tapped output transformer to combine their half-cycle collector currents into a complete sinusoidal load waveform.
- **Benefit:** Even-order harmonics ($2f, 4f, \dots$) cancel in the center-tapped output transformer, and DC core saturation is eliminated because the quiescent currents are zero.

### 2. Complementary-Symmetry Class B Push-Pull (Transformerless OTL)
- Eliminates bulky transformers by pairing a matched **NPN transistor** ($Q_1$) and **PNP transistor** ($Q_2$) connected in a **dual emitter-follower** configuration across dual supplies $+V_{CC}$ and $-V_{CC}$ (or a single supply $+V_{CC}$ with a large output DC-blocking capacitor $C_C$):
  - **Positive Half-Cycle ($v_{\text{in}} > +0.7\text{ V}$):** NPN $Q_1$ turns ON and sources current from $+V_{CC}$ into $R_L$, while PNP $Q_2$ is reverse-biased (OFF).
  - **Negative Half-Cycle ($v_{\text{in}} < -0.7\text{ V}$):** PNP $Q_2$ turns ON and sinks current from $R_L$ into $-V_{CC}$, while NPN $Q_1$ is reverse-biased (OFF).

---

## 18.6 Crossover Distortion in Class B and Its Elimination in Class AB

In a pure complementary-symmetry Class B stage with both bases tied directly together ($V_{B1} = V_{B2} = v_{\text{in}}$), neither transistor conducts until $\vert{}v_{\text{in}}\vert{}$ exceeds its base-emitter cut-in voltage $V_\gamma \approx 0.7\text{ V}$.

![Figure 18.5](./assets/Figure-18.5.png)
> *Figure 18.5: (a) Transfer characteristic and output waveform of a pure Class B stage illustrating the $\pm 0.7\text{ V}$ dead zone causing crossover distortion, and (b) Class AB diode-biased complementary-symmetry stage eliminating the dead zone.*

### 1. Crossover Distortion Mechanism
- Whenever $-0.7\text{ V} < v_{\text{in}}(t) < +0.7\text{ V}$, **both $Q_1$ and $Q_2$ are simultaneously OFF**, clamping the output voltage to $v_{\text{out}}(t) = 0\text{ V}$.
- This creates a flat "dead zone" around every zero crossing of the sine wave—called **crossover distortion**—which generates severe odd-order harmonic distortion, especially at low signal amplitudes.

### 2. Elimination via Class AB Biasing (Diode / $V_{BE}$-Multiplier Biasing)
To eliminate the dead zone, a small quiescent DC voltage $V_{BB} \approx 2 V_\gamma \approx 1.4\text{ V}$ is inserted between the bases of $Q_1$ and $Q_2$ so both transistors are biased right at the threshold of conduction ($I_{CQ}$ set to a small trickle current, typically $1\%\text{–}5\%$ of $I_{p,\max}$):
- **Diode Biasing:** Two forward-biased Silicon diodes ($D_1, D_2$) matched thermally to $Q_1, Q_2$ (mounted on the same heat sink) are biased by constant current sources (or pull-up/pull-down resistors), establishing $V_{B1} - V_{B2} = V_{D1} + V_{D2} \approx 1.4\text{ V}$.
- **Thermal Tracking:** Because the diodes have the same $-2\text{ mV}/^\circ\text{C}$ temperature coefficient as the transistor $V_{BE}$ junctions, $V_{BB}(T)$ tracks $V_{BE1}(T) + V_{BE2}(T)$ automatically as the output transistors heat up, preventing quiescent current thermal runaway.

---

## 18.7 Efficiency and Power Dissipation Calculations for Class B/AB (Maximum Theoretical Efficiency 78.5%)

Consider an ideal complementary Class B amplifier operating from dual supplies $\pm V_{CC}$ and driving a sinusoidal output voltage $v_L(t) = V_p \sin(\omega t)$ with peak current $I_p = \frac{V_p}{R_L}$ into load resistance $R_L$.

### 1. Average DC Supply Power ($P_{\text{dc}}$)
Each power supply ($+V_{CC}$ and $-V_{CC}$) delivers a half-wave rectified sinusoidal current pulse of peak amplitude $I_p$ during alternate half-cycles. From Section 3.4, the average DC current drawn from *each* supply is:
$$I_{\text{dc}} = \frac{I_p}{\pi}$$
Since $+V_{CC}$ supplies power during the positive half-cycle and $-V_{CC}$ supplies equal power during the negative half-cycle, the total DC power drawn from both supplies is:
$$P_{\text{dc}} = V_{CC} I_{\text{dc}} + V_{CC} I_{\text{dc}} = 2 V_{CC} \left(\frac{I_p}{\pi}\right) = \frac{2 V_{CC} I_p}{\pi} = \frac{2 V_{CC} V_p}{\pi R_L}$$

### 2. AC Output Load Power ($P_{\text{ac}}$)
$$P_{\text{ac}} = \frac{V_p I_p}{2} = \frac{V_p^2}{2 R_L}$$

### 3. Power Conversion Efficiency ($\eta$) and Its Maximum ($78.5\%$)
Dividing $P_{\text{ac}}$ by $P_{\text{dc}}$ gives the efficiency as a linear function of peak output swing $V_p$:
$$\eta = \frac{P_{\text{ac}}}{P_{\text{dc}}} \times 100\% = \frac{V_p I_p / 2}{2 V_{CC} I_p / \pi} \times 100\% = \frac{\pi}{4} \left(\frac{V_p}{V_{CC}}\right) \times 100\%$$
At full unclipped swing ($V_{p,\max} = V_{CC}$, neglecting $V_{CE,\text{sat}}$), the **maximum theoretical efficiency** is:
$$\eta_{\max} = \frac{\pi}{4} \times 100\% \approx 78.54\%$$

### 4. Transistor Power Dissipation and Worst-Case Heating Point
Total power dissipated across **both** transistors combined is:
$$P_{Q,\text{total}} = P_{\text{dc}} - P_{\text{ac}} = \frac{2 V_{CC}}{\pi R_L} V_p - \frac{1}{2 R_L} V_p^2$$
To find the peak output amplitude $V_p$ that produces **maximum worst-case transistor heating**, differentiate $P_{Q,\text{total}}$ with respect to $V_p$ and set equal to zero:
$$\frac{dP_{Q,\text{total}}}{dV_p} = \frac{2 V_{CC}}{\pi R_L} - \frac{V_p}{R_L} = 0 \implies V_p = \frac{2}{\pi} V_{CC} \approx 0.6366\,V_{CC}$$
Substituting $V_p = \frac{2}{\pi} V_{CC}$ back into $P_{Q,\text{total}}$ yields the **maximum total dissipation** and **maximum dissipation per transistor** ($P_{Q1,\max} = \frac{1}{2} P_{Q,\text{total,max}}$):
$$P_{Q,\text{total,max}} = \frac{2 V_{CC}^2}{\pi^2 R_L} = \frac{4}{\pi^2} P_{\text{ac},\max} \approx 0.405\,P_{\text{ac},\max}, \qquad P_{Q1,\max} = \frac{V_{CC}^2}{\pi^2 R_L} \approx 0.203\,P_{\text{ac},\max}$$
> [!important] Key Fact
> Unlike Class A (which heats most at zero signal), a Class B/AB amplifier heats most at **$63.7\%$ of full output voltage swing** (roughly $40.5\%$ of maximum output power), where each transistor must handle approximately one-fifth of the maximum rated load power!

---


![Figure 18.9](./assets/Figure-18.9.png)
> *Figure 18.9: Class-B power dissipation $P_D$ per transistor versus normalized output voltage swing, peaking at $V_p = 2V_{CC}/\\pi$.*

## 18.8 Class C Tuned Amplifier: Operation, Resonant Load, High Efficiency ($>80\%$)

A **Class C amplifier** biases the transistor below cutoff so that collector current flows in narrow, periodic pulses lasting less than half a cycle ($\theta_c < 180^\circ$).

![Figure 18.6](./assets/Figure-18.6.png)
> *Figure 18.6: (a) Class C tuned RF power amplifier with parallel $LC$ resonant tank load, and (b) input base voltage $v_{BE}(t)$ biased below cutoff, narrow collector current pulses $i_C(t)$ of conduction angle $2\theta_c < 180^\circ$, and filtered sinusoidal collector voltage $v_{CE}(t)$.*

### Operating Principle and High Efficiency
1. **Resonant Tank Filtering:** The collector load is a high-$Q$ parallel $LC$ tank tuned to the carrier frequency $f_0 = \frac{1}{2\pi\sqrt{LC}}$. At resonance, the tank presents a purely resistive impedance $R_p = Q \omega_0 L$ at the fundamental frequency $f_0$, while presenting near-zero impedance to all higher harmonics ($2f_0, 3f_0, \dots$), reconstructing a clean sinusoidal output voltage $v_{CE}(t) = V_{CC} - V_p \cos(\omega_0 t)$.
2. **Why Efficiency Exceeds $80\%\text{–}90\%$:** Because the narrow current pulse $i_C(t)$ flows **only when $v_{CE}(t)$ is near its minimum valley** ($V_{CE,\min} = V_{CC} - V_p \approx V_{CE,\text{sat}}$), the instantaneous product $v_{CE}(t) \cdot i_C(t)$ is very small:
   $$\eta = \frac{P_{\text{ac}}}{P_{\text{dc}}} = \frac{V_p}{2 V_{CC}} \left( \frac{2\theta_c - \sin 2\theta_c}{2(\sin\theta_c - \theta_c \cos\theta_c)} \right)$$
   As the conduction half-angle $\theta_c \to 0$ and $V_p \to V_{CC}$, theoretical efficiency approaches **$100\%$** (practically $80\%\text{–}90\%$ for $\theta_c \approx 60^\circ\text{–}75^\circ$).

---

## 18.9 Class D Switching Amplifier Basic Concept

A **Class D amplifier** achieves near-100% power efficiency by replacing linear active-region operation with **high-frequency Pulse-Width Modulation (PWM) switching**:

1. **PWM Modulator:** The low-frequency audio input signal $v_{\text{in}}(t)$ is compared against a high-frequency triangular carrier wave ($f_{\text{sw}} \approx 250\text{ kHz}\text{–}1\text{ MHz} \gg 20\text{ kHz}$), generating a rail-to-rail rectangular pulse train whose **duty cycle** $D(t)$ varies linearly with $v_{\text{in}}(t)$.
2. **Complementary Switching Bridge:** Half-bridge or full-bridge (H-bridge) power MOSFETs switch rapidly between $+V_{DD}$ and $-V_{DD}$. When a MOSFET is OFF, $I_D = 0$ ($P = 0$); when fully ON in deep triode, $V_{DS} = I_D R_{DS(\text{on})} \approx 0$ ($P \approx 0$).
3. **Passive LC Reconstruction Filter:** A lossless second-order low-pass $LC$ filter removes the ultrasonic switching carrier $f_{\text{sw}}$ and passes only the amplified baseband audio waveform to the speaker load.

---


![Figure 18.8](./assets/Figure-18.8.png)
> *Figure 18.8: Class-D switching power amplifier block diagram showing PWM comparator, half-bridge MOSFET gate drivers, and output $LC$ low-pass reconstruction filter.*

## 18.10 Harmonic Distortion (Total Harmonic Distortion THD) and Power Dissipation in Output Transistors

Because large-signal excursions sweep across the nonlinear curvature of the transistor's transfer characteristic, a pure single-tone sinusoidal input $v_{\text{in}}(t) = V_1 \cos(\omega t)$ produces an output containing a fundamental component ($I_1$) plus integer **harmonics** ($I_2, I_3, I_4, \dots$):

$$i_C(t) = I_{C0} + I_1 \cos(\omega t) + I_2 \cos(2\omega t) + I_3 \cos(3\omega t) + I_4 \cos(4\omega t) + \cdots$$

### 1. Individual Harmonic Distortion ($D_n$) and Total Harmonic Distortion ($\text{THD}$)
- **Individual $n$-th Harmonic Distortion ($D_n$):**
  $$D_n = \frac{\vert{}I_n\vert{}}{\vert{}I_1\vert{}} \quad (n = 2, 3, 4, \dots)$$
- **Total Harmonic Distortion ($\text{THD}$):** Defined as the ratio of the RMS sum of all higher harmonics to the fundamental amplitude:
  $$\text{THD} = \sqrt{D_2^2 + D_3^2 + D_4^2 + \cdots} = \frac{\sqrt{I_2^2 + I_3^2 + I_4^2 + \cdots}}{I_1} \times 100\%$$
- **Total Output Power Including Harmonics:**
  $$P_{\text{ac,total}} = \frac{1}{2} \left( I_1^2 + I_2^2 + I_3^2 + \cdots \right) R_L = P_1 \left( 1 + \text{THD}^2 \right)$$

### 2. Three-Point Method for Second-Harmonic Distortion ($D_2$)
When parabolic curvature dominates (generating primarily second-harmonic distortion $i_C(t) \approx I_{C0} + I_1 \cos\omega t + I_2 \cos 2\omega t$), evaluating $i_C$ at the positive peak ($\omega t = 0 \implies I_{\max}$), zero crossing ($\omega t = \pi/2 \implies I_{CQ}$), and negative peak ($\omega t = \pi \implies I_{\min}$) yields:
$$I_1 = \frac{I_{\max} - I_{\min}}{2}, \qquad I_2 = \frac{I_{\max} + I_{\min} - 2 I_{CQ}}{4} \implies D_2 = \left\vert{} \frac{I_{\max} + I_{\min} - 2 I_{CQ}}{2 (I_{\max} - I_{\min})} \right\vert{}$$
*(Notice that in a symmetric push-pull amplifier, $I_{\max} - I_{CQ} = I_{CQ} - I_{\min}$, making $D_2 = 0$ identically!)*

---

## 18.11 Heat Sinks, Thermal Resistance Derivation, and Transistor Power Rating

Every power transistor has a maximum permissible junction temperature $T_{J,\max}$ (typically $150^\circ\text{C}$ to $175^\circ\text{C}$ for Silicon). Exceeding $T_{J,\max}$ causes permanent thermal failure. To transfer internal heat $P_D$ safely to the surrounding ambient air at temperature $T_A$, the transistor package is mounted onto a finned aluminum **heat sink**.

![Figure 18.7](./assets/Figure-18.7.png)
> *Figure 18.7: (a) Physical thermal conduction path from transistor junction ($T_J$) through package case ($T_C$) and insulating thermal pad to heat sink ($T_S$) and ambient air ($T_A$), (b) electrical Ohm's-law thermal equivalent circuit, and (c) power derating curve above reference case temperature $T_{C0} = 25^\circ\text{C}$.*

### Thermal Ohm's Law and Series Thermal Resistance Derivation
By direct analogy to electrical Ohm's law ($V_1 - V_2 = I \cdot R$):
- **Temperature difference ($\Delta T$, in $^\circ\text{C}$)** corresponds to **voltage difference ($\Delta V$)**.
- **Dissipated heat power ($P_D$, in $\text{W}$)** corresponds to **electric current ($I$)**.
- **Thermal resistance ($\theta$, in $^\circ\text{C/W}$)** corresponds to **electrical resistance ($R$)**.

Because heat flows sequentially from the semiconductor junction $\rightarrow$ metal package case $\rightarrow$ thermal interface pad/grease $\rightarrow$ heat sink $\rightarrow$ ambient air, the three thermal resistances connect **in series**:

$$T_J - T_A = P_D \left( \theta_{JC} + \theta_{CS} + \theta_{SA} \right) = P_D \, \theta_{JA}$$

where:
- $\theta_{JC}$ = **Junction-to-Case thermal resistance** (fixed by the manufacturer's internal die-attach package).
- $\theta_{CS}$ = **Case-to-Sink thermal resistance** (determined by the mica/silicone insulating washer and thermal compound).
- $\theta_{SA}$ = **Sink-to-Ambient thermal resistance** (determined by the heat sink surface area, fin geometry, and airflow).

### Heat-Sink Selection Equation
Given maximum power dissipation $P_D$, maximum ambient temperature $T_A$, and maximum safe junction temperature $T_{J,\max}$, the required heat sink must satisfy:

$$\theta_{SA} \le \frac{T_{J,\max} - T_A}{P_D} - \left( \theta_{JC} + \theta_{CS} \right)$$

### Transistor Power Derating Curve
Datasheets specify the maximum continuous power dissipation $P_{D,\max}(T_{C0})$ at a standard case temperature $T_{C0} = 25^\circ\text{C}$:
$$P_{D,\max}(25^\circ\text{C}) = \frac{T_{J,\max} - 25^\circ\text{C}}{\theta_{JC}}$$
For any elevated case temperature $T_C > 25^\circ\text{C}$, the allowable power rating decreases linearly with slope $-\frac{1}{\theta_{JC}}$ (the **derating factor** in $\text{W}/^\circ\text{C}$):
$$P_{D,\max}(T_C) = P_{D,\max}(25^\circ\text{C}) - \frac{T_C - 25^\circ\text{C}}{\theta_{JC}} = \frac{T_{J,\max} - T_C}{\theta_{JC}}$$

---

![Figure 18.10](./assets/Figure-18.10.png)
> *Figure 18.10: Harmonic distortion spectrum bar chart illustrating fundamental component $I_1$ and 2nd/3rd/5th harmonic amplitudes contributing to Total Harmonic Distortion (THD).*


[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[17-Feedback-Amplifiers|← Previous]] | [[19-Differential-Amplifiers|Next →]] | [[CHEATSHEET|Cheat Sheet]]
