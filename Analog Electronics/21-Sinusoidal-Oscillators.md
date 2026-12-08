---
subject: "Analog Electronics"
topic: 21
status: complete
tags:
  - ec
  - analog-electronics
---

[[INDEX|← Syllabus]] | [[20-IC-Biasing-Current-Mirrors-and-Active-Loads|← Previous]] | [[22-Tuned-Amplifiers|Next →]] | [[CHEATSHEET|Cheat Shee[[04-Time-Domain-Analysis-of-Control-Systems]]t]]

# 21. Sinusoidal Oscillators

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Sinusoidal Oscillators))
    Oscillation Principles
      Positive Feedback DC to AC Conversion
      Barkhausen Criterion
      Buildup and Amplitude Stabilization
    RC Audio Oscillators
      RC Phase-Shift Oscillator
      Wien Bridge Oscillator
    LC Radio-Frequency Oscillators
      General LC Tank Resonant Circuit
      Hartley Oscillator
      Colpitts Oscillator
      Clapp Oscillator
    Crystal and Comparison
      Piezoelectric Quartz Crystal Oscillator
      RC vs LC vs Crystal Comparison
```

## 21.1 Oscillator Principle: Positive Feedback and Conversion of DC to AC

A **sinusoidal oscillator** is an autonomous electronic circuit that generates a continuous, self-sustaining periodic sinusoidal waveform at a precise frequency $f_0$ **without any external AC input signal**. Physically, an oscillator acts as an energy converter: it draws steady **DC power** from the power supply ($V_{CC}$ / $V_{DD}$) and converts it into **AC signal power** at the output.

Every sinusoidal oscillator consists of two essential blocks connected in a closed **positive-feedback loop**:
1. **Forward Active Amplifier ($A(j\omega)$):** Provides signal power gain using a BJT, FET, or operational amplifier to replenish resistive losses in the circuit.
2. **Frequency-Selective Feedback Network ($\beta(j\omega)$):** Samples the output signal, filters out all frequencies except the target resonant frequency $\omega_0$, and returns a feedback signal $x_f$ **in phase** with the amplifier's input ($x_i = x_f$ when external input $x_s = 0$).

![Figure 21.1](./assets/Figure-21.1.png)
> *Figure 21.1: Positive-feedback oscillator loop block diagram with zero external input ($x_s = 0$), showing forward amplifier $A(j\omega)$ and frequency-selective feedback network $\beta(j\omega)$ sustaining $x_f = x_i$.*

---

## 21.2 Barkhausen Criterion for Sustained Oscillations: $|A\beta| = 1$ and Phase Shift $= 0^\circ$ (or $360^\circ$)

In a positive-feedback system (where the input summing node adds $x_i = x_s + x_f$), the closed-loop gain is:

$$A_f(j\omega) = \frac{x_o}{x_s} = \frac{A(j\omega)}{1 - A(j\omega)\beta(j\omega)}$$

For the circuit to produce a finite, non-zero sinusoidal output $x_o \ne 0$ when the external input is zero ($x_s = 0$), the denominator must vanish at the oscillation frequency $\omega = \omega_0$:

$$1 - A(j\omega_0)\beta(j\omega_0) = 0 \implies A(j\omega_0)\beta(j\omega_0) = 1 + j0$$

This complex identity splits into two real conditions known as the **Barkhausen Criterion** for sustained sinusoidal oscillations:

1. **Magnitude Condition:** The magnitude of the loop gain at $\omega_0$ must equal unity:
   $$\left| A(j\omega_0)\beta(j\omega_0) \right| = 1$$

2. **Phase Condition:** The total phase shift accumulated around the closed loop at $\omega_0$ must equal zero or an integer multiple of $360^\circ$ ($2\pi\text{ rad}$):
   $$\angle A(j\omega_0) + \angle \beta(j\omega_0) = 0^\circ \text{ or } 360^\circ n \quad (n = 0, 1, 2, \dots)$$

> [!important] Key Fact
> The Barkhausen criterion is a *necessary* condition for sustained steady-state sinusoidal oscillation at a single frequency $\omega_0$, though in linear $s$-plane theory it corresponds to placing a pair of conjugate poles strictly on the imaginary axis ($s = \pm j\omega_0$).

---


![Figure 21.10](./assets/Figure-21.10.png)
> *Figure 21.10: Barkhausen criterion positive-feedback loop ($|A\beta| = 1, \angle A\beta = 0^\circ$) and pole migration from RHP startup onto the $j\omega$-axis.*

## 21.3 Mechanism of Oscillation Buildup and Amplitude Stabilization

If a physical oscillator were built with $|A\beta| = 1.000$ initially, tiny component tolerances or thermal drift could drop $|A\beta|$ to $0.999$, causing oscillations to die out completely. Conversely, if $|A\beta| > 1$ remained constant forever, the amplitude would grow without bound. Practical oscillators solve both issues through **nonlinear amplitude limiting**:

![Figure 21.2](./assets/Figure-21.2.png)
> *Figure 21.2: Oscillation startup and steady-state amplitude stabilization: (a) initial exponential buildup from thermal noise when $|A\beta| > 1$ (RHP poles) followed by steady-state clamping when nonlinear saturation reduces $|A\beta|$ to $1$, and (b) $s$-plane pole trajectory migrating from the right-half plane onto the $j\omega$-axis.*

1. **Startup from Thermal Noise ($|A\beta| > 1$ at Small Amplitudes):**
   - Initially, the loop gain is designed slightly greater than unity ($|A\beta| \approx 1.05\text{ to }1.5$), placing the closed-loop poles slightly in the **Right-Half $s$-Plane (RHP)** ($\sigma > 0$).
   - When power is switched ON, broadband thermal noise across resistors and transistors contains a tiny spectral component at $\omega_0$, which satisfies the $0^\circ/360^\circ$ phase condition and grows exponentially: $v_{\text{out}}(t) = V_0 e^{\sigma t} \cos(\omega_0 t)$.

2. **Amplitude Stabilization ($|A\beta| \to 1$ at Steady State):**
   - As the oscillation amplitude grows large, the active device enters mild nonlinear saturation/cutoff (or a dedicated nonlinear automatic gain control element—such as back-to-back Zener/signal diodes or a thermistor/JFET variable resistor—activates).
   - This reduces the *effective average gain* $A_{\text{eff}}$ until the loop gain settles at **exactly $|A_{\text{eff}}\beta| = 1$**, pulling the closed-loop poles onto the $j\omega$-axis ($\sigma = 0$) and locking in a constant, low-distortion sinusoidal amplitude.

---

## 21.4 RC Phase-Shift Oscillator: Circuit Using BJT/FET/Op-Amp, Frequency Derivation $f = \frac{1}{2\pi RC\sqrt{6}}$, Gain Requirement

An **RC phase-shift oscillator** generates low-to-audio frequencies ($1\text{ Hz}$ to $100\text{ kHz}$) by cascading an **inverting amplifier** (which contributes $-180^\circ$ phase shift) with a **three-section cascaded RC ladder network** that contributes the remaining $-180^\circ$ (or $+180^\circ$) phase shift at exactly one frequency $\omega_0$.

![Figure 21.3](./assets/Figure-21.3.png)
> *Figure 21.3: RC Phase-Shift Oscillators using three identical cascaded $RC$ sections ($60^\circ$ phase shift per section at $\omega_0$): (a) Op-Amp inverting realization requiring $|A_v| \ge 29$, and (b) BJT Common-Emitter realization requiring $h_{fe} \ge 44.5$.*

### Derivation of Oscillation Frequency and Minimum Gain (Op-Amp / Buffered Ladder)

Consider three identical high-pass $C\text{-}R$ sections cascaded between the inverting op-amp output $v_o$ and the inverting input virtual ground ($R_1 = R$), as shown in Figure 21.3a. Let $Z_C = \frac{1}{sC}$ and write KCL at the three nodes ($v_1, v_2$, and virtual ground $0\text{ V}$):

1. **Node 2 (Rightmost section feeding virtual ground):**
   $$i_3 = \frac{v_2}{R + \frac{1}{sC}} \implies v_2 = i_3 \left( R + \frac{1}{sC} \right)$$

2. **Node 1 (Middle section):**
   $$i_2 = \frac{v_2}{R} + i_3 = i_3 \left( 2 + \frac{1}{sRC} \right)$$
   $$v_1 = v_2 + i_2 \left(\frac{1}{sC}\right) = i_3 R \left( 1 + \frac{3}{sRC} + \frac{1}{s^2 R^2 C^2} \right)$$

3. **Input Node ($v_o$):**
   $$i_1 = \frac{v_1}{R} + i_2 = i_3 \left( 3 + \frac{4}{sRC} + \frac{1}{s^2 R^2 C^2} \right)$$
   $$v_o = v_1 + i_1 \left(\frac{1}{sC}\right) = i_3 R \left( 1 + \frac{6}{sRC} + \frac{5}{s^2 R^2 C^2} + \frac{1}{s^3 R^3 C^3} \right)$$

4. **Feedback Transfer Factor ($\beta(j\omega) = \frac{i_3 R}{v_o}$):**
   Setting $s = j\omega$ (so $s^2 = -\omega^2$ and $s^3 = -j\omega^3$):
   $$\frac{1}{\beta(j\omega)} = \frac{v_o}{i_3 R} = \left( 1 - \frac{5}{\omega^2 R^2 C^2} \right) + j \left( \frac{1}{\omega^3 R^3 C^3} - \frac{6}{\omega RC} \right)$$

5. **Applying the Phase Condition ($\text{Im}[1/\beta(j\omega_0)] = 0$):**
   For $\beta(j\omega_0)$ to be purely real ($180^\circ$ phase shift to combine with the $-180^\circ$ inverting amplifier), its imaginary part must vanish:
   $$\frac{1}{\omega_0^3 R^3 C^3} - \frac{6}{\omega_0 RC} = 0 \implies \omega_0^2 R^2 C^2 = \frac{1}{6} \implies \omega_0 = \frac{1}{RC\sqrt{6}}$$
   Dividing by $2\pi$ gives the **oscillation frequency**:
   $$f_0 = \frac{1}{2\pi R C \sqrt{6}}$$

6. **Applying the Magnitude Condition ($|A_v \beta(j\omega_0)| = 1$):**
   Substituting $\omega_0^2 R^2 C^2 = \frac{1}{6}$ into the real part of $1/\beta(j\omega_0)$:
   $$\frac{1}{\beta(j\omega_0)} = 1 - 5(6) = -29 \implies \beta(j\omega_0) = -\frac{1}{29}$$
   Therefore, the inverting amplifier ($A_v = -R_f / R_1$) must satisfy:
   $$|A_v| = \frac{R_f}{R_1} \ge 29$$

*(Note: In a **BJT RC Phase-Shift Oscillator** where the last shunt resistor $R$ is in parallel with $r_\pi$, the collector load $R_C$ loads the ladder and the minimum transistor current gain required for oscillation is $h_{fe} \ge 44.5$, achieved at $R_C \approx 2.7\,R$.)*

---

## 21.5 Wien Bridge Oscillator: Circuit, Frequency Derivation $f = \frac{1}{2\pi RC}$, Lead-Lag Network, Gain Requirement $A \ge 3$

The **Wien Bridge oscillator** is the standard low-distortion audio-frequency signal generator ($5\text{ Hz}$ to $1\text{ MHz}$). It uses a **non-inverting amplifier** ($0^\circ$ phase shift) paired with a **lead-lag RC feedback network** that introduces **zero phase shift** at exactly one resonant frequency $f_0$.

![Figure 21.4](./assets/Figure-21.4.png)
> *Figure 21.4: (a) Op-Amp Wien Bridge oscillator showing the positive-feedback lead-lag network ($Z_1, Z_2$) and negative-feedback gain-setting divider ($R_f, R_1$), and (b) magnitude $|\beta(jf)|$ (peaking at $1/3$) and phase $\angle\beta(jf)$ (crossing $0^\circ$) at $f_0 = \frac{1}{2\pi RC}$.*

### Derivation of Oscillation Frequency and Gain Requirement ($A \ge 3$)

In the lead-lag feedback network (Figure 21.4a):
- **Series Impedance ($Z_1$):** $R$ in series with $C$:
  $$Z_1(s) = R + \frac{1}{sC} = \frac{1 + sRC}{sC}$$
- **Shunt Impedance ($Z_2$):** $R$ in parallel with $C$:
  $$Z_2(s) = R \parallel \frac{1}{sC} = \frac{R}{1 + sRC}$$

1. **Positive-Feedback Transfer Function ($\beta(s) = \frac{v_+}{v_o}$):**
   $$\beta(s) = \frac{Z_2(s)}{Z_1(s) + Z_2(s)} = \frac{\dfrac{R}{1 + sRC}}{\dfrac{1 + sRC}{sC} + \dfrac{R}{1 + sRC}} = \frac{sRC}{1 + 3sRC + s^2 R^2 C^2}$$

2. **Evaluating at $s = j\omega$:**
   $$\beta(j\omega) = \frac{j\omega RC}{(1 - \omega^2 R^2 C^2) + j 3\omega RC} = \frac{1}{3 + j\left( \omega RC - \frac{1}{\omega RC} \right)}$$

3. **Phase Condition ($\angle \beta(j\omega_0) = 0^\circ$):**
   Setting the imaginary part of the denominator equal to zero:
   $$\omega_0 RC - \frac{1}{\omega_0 RC} = 0 \implies \omega_0^2 R^2 C^2 = 1 \implies \omega_0 = \frac{1}{RC}$$
   Dividing by $2\pi$ yields the **Wien Bridge oscillation frequency**:
   $$f_0 = \frac{1}{2\pi R C}$$

4. **Magnitude Condition ($A_v \beta(j\omega_0) = 1$):**
   At $\omega = \omega_0$, the feedback attenuation factor reaches its maximum value:
   $$\beta(j\omega_0) = \frac{1}{3}$$
   Since the non-inverting op-amp stage has closed-loop gain $A_v = 1 + \frac{R_f}{R_1}$, sustained oscillation requires:
   $$A_v = 1 + \frac{R_f}{R_1} \ge 3 \implies \frac{R_f}{R_1} \ge 2$$

**Key Fact (Bridge Balance Interpretation):** Notice that the circuit forms a four-arm Wheatstone bridge: $(Z_1, Z_2)$ form the left reactive arms and $(R_f, R_1)$ form the right resistive arms. At $\omega_0$, the bridge approaches balance ($v_+ - v_- \to 0$) with $\frac{Z_1}{Z_2} = 2 = \frac{R_f}{R_1}$.

---

## 21.6 LC Oscillators: General Tank Circuit Resonant Frequency $f = \frac{1}{2\pi\sqrt{LC}}$

At radio frequencies ($\text{RF}$, typically $100\text{ kHz}$ to several $\text{GHz}$), RC oscillators become impractical due to parasitic capacitances and op-amp slew-rate limits. **LC oscillators** replace the RC network with a high-$Q$ **parallel resonant LC tank circuit** whose natural oscillation frequency is:

$$f_0 = \frac{1}{2\pi \sqrt{L_{\text{eq}} C_{\text{eq}}}}$$

### General Three-Reactance LC Oscillator Topology

Almost all single-transistor LC oscillators (Hartley, Colpitts, Clapp) share a canonical **three-element reactive feedback network** ($X_1, X_2, X_3$) connected across an inverting amplifier stage (CE/CS, providing $-180^\circ$ phase shift) so that the lossless reactive network provides the remaining $180^\circ$ phase shift at resonance.

![Figure 21.5](./assets/Figure-21.5.png)
> *Figure 21.5: Canonical three-reactance LC oscillator model ($X_1, X_2, X_3$) alongside practical implementations: (a) Hartley oscillator using tapped inductor ($L_1, L_2$) and capacitor $C$, and (b) Colpitts oscillator using tapped capacitor divider ($C_1, C_2$) and inductor $L$.*

For a lossless three-reactance network ($Z_1 = jX_1$, $Z_2 = jX_2$, $Z_3 = jX_3$) driven by an inverting stage of gain $-A_v$ and output resistance $R_o$, evaluating the loop gain yields two universal conditions:
1. **Resonance (Phase) Condition:**
   $$X_1 + X_2 + X_3 = 0$$
2. **Feedback Polarity Rule:**
   Because $\beta = -\frac{X_1}{X_2}$ must be **negative** at $\omega_0$ to cancel the $-180^\circ$ phase inversion of the amplifier ($A_v \beta > 0$), **$X_1$ and $X_2$ must have the SAME sign (both inductors or both capacitors)**, while **$X_3$ must have the OPPOSITE sign**!

---

## 21.7 Hartley Oscillator: Circuit Using Inductive Voltage Divider, Frequency Formula, Feedback Ratio

In the **Hartley oscillator** (Figure 21.5a), $X_1$ and $X_2$ are **inductors** ($L_1, L_2$, either two separate coils or a single tapped auto-transformer coil with mutual inductance $M$) and $X_3$ is a **capacitor** ($C$).

### Derivation of Frequency and Gain Requirement

1. **Reactances:** $X_1 = \omega L_1$, $X_2 = \omega L_2$, and $X_3 = -\frac{1}{\omega C}$ (assuming zero mutual inductance $M = 0$).
2. **Resonance Condition ($X_1 + X_2 + X_3 = 0$):**
   $$\omega_0 L_1 + \omega_0 L_2 - \frac{1}{\omega_0 C} = 0 \implies \omega_0^2 (L_1 + L_2) C = 1$$
   With mutual inductance $M$ included, $L_{\text{eq}} = L_1 + L_2 + 2M$, yielding the **Hartley oscillation frequency**:
   $$f_0 = \frac{1}{2\pi \sqrt{L_{\text{eq}} C}}, \qquad L_{\text{eq}} = L_1 + L_2 + 2M$$
3. **Feedback Ratio ($\beta$) and Minimum Amplifier Gain:**
   The inductive voltage divider feeds back a fraction $\beta$ of the tank voltage:
   $$|\beta| = \frac{X_1}{X_2} = \frac{L_1 + M}{L_2 + M} \xrightarrow{M=0} \frac{L_1}{L_2}$$
   By the Barkhausen magnitude condition $|A_v \beta| \ge 1$, the required voltage gain (or, since a lossless divider transforms current reciprocally, BJT current gain $h_{fe}$) is:
   $$|A_v| \ge \frac{L_2 + M}{L_1 + M} \xrightarrow{M=0} \frac{L_2}{L_1} \qquad \left( \text{or } h_{fe} \ge \frac{L_1 + M}{L_2 + M} \xrightarrow{M=0} \frac{L_1}{L_2} \right)$$

---


![Figure 21.8](./assets/Figure-21.8.png)
> *Figure 21.8: Hartley $LC$ oscillator circuit using a tapped inductive tank ($L_1, L_2$ with $C$) and RF choke biasing.*

## 21.8 Colpitts Oscillator: Circuit Using Capacitive Voltage Divider, Frequency Formula, Feedback Ratio

In the **Colpitts oscillator** (Figure 21.5b), $X_1$ and $X_2$ are **capacitors** ($C_1, C_2$ forming a capacitive voltage divider) and $X_3$ is a single **inductor** ($L$). Colpitts oscillators are preferred over Hartley oscillators at VHF/UHF frequencies because capacitors are smaller, cheaper, and free of mutual-inductance stray coupling.

### Derivation of Frequency and Gain Requirement

1. **Reactances:** $X_1 = -\frac{1}{\omega C_1}$, $X_2 = -\frac{1}{\omega C_2}$, and $X_3 = +\omega L$.
2. **Resonance Condition ($X_1 + X_2 + X_3 = 0$):**
   $$-\frac{1}{\omega_0 C_1} - \frac{1}{\omega_0 C_2} + \omega_0 L = 0 \implies \omega_0^2 L \left( \frac{C_1 C_2}{C_1 + C_2} \right) = 1$$
   Defining the series equivalent capacitance $C_{\text{eq}} = \frac{C_1 C_2}{C_1 + C_2}$ yields the **Colpitts oscillation frequency**:
   $$f_0 = \frac{1}{2\pi \sqrt{L C_{\text{eq}}}}, \qquad C_{\text{eq}} = \frac{C_1 C_2}{C_1 + C_2}$$
3. **Feedback Ratio ($\beta$) and Minimum Amplifier Gain:**
   The capacitive voltage divider feeds back a fraction $\beta$:
   $$|\beta| = \frac{|X_1|}{|X_2|} = \frac{1/(\omega_0 C_1)}{1/(\omega_0 C_2)} = \frac{C_2}{C_1}$$
   Thus, sustained oscillation requires (with voltage and current gain ratios reciprocal for a lossless divider):
   $$|A_v| \ge \frac{C_1}{C_2} \qquad \left( \text{or } h_{fe} \ge \frac{C_2}{C_1} \right)$$

---


![Figure 21.9](./assets/Figure-21.9.png)
> *Figure 21.9: Colpitts $LC$ oscillator circuit using a capacitive voltage divider ($C_1, C_2$ with $L$) to set feedback ratio $\beta = C_2 / C_1$.*

## 21.9 Clapp Oscillator: Series-Tuned Modification for Enhanced Frequency Stability

In a standard Colpitts oscillator, the transistor's internal junction capacitances ($C_{be}, C_{bc}$ or $C_{gs}, C_{gd}$) appear directly in parallel with $C_1$ and $C_2$. Because these parasitic capacitances drift with temperature and supply voltage, the oscillation frequency $f_0$ drifts over time.

![Figure 21.6](./assets/Figure-21.6.png)
> *Figure 21.6: (a) Clapp oscillator adding a small series tuning capacitor $C_3$ in the inductive branch to isolate $f_0$ from transistor parasitic capacitances, and (b) Pierce crystal oscillator replacing the inductive branch with a quartz crystal operating in its inductive region.*

### Clapp Modification and Frequency Formula

The **Clapp oscillator** (Figure 21.6a) inserts a **small variable capacitor** $C_3$ directly **in series** with the inductor $L$:

1. **Equivalent Series Tank Capacitance:** Now $C_1$, $C_2$, and $C_3$ all connect in series around the tank loop:
   $$\frac{1}{C_{\text{eq}}} = \frac{1}{C_1} + \frac{1}{C_2} + \frac{1}{C_3}$$
   yielding the oscillation frequency:
   $$f_0 = \frac{1}{2\pi \sqrt{L C_{\text{eq}}}}$$

2. **Enhanced Frequency Stability:** By choosing $C_3 \ll C_1$ and $C_3 \ll C_2$ (while making $C_1, C_2$ much larger than transistor parasitic capacitances), $C_{\text{eq}} \approx C_3$ becomes almost completely independent of $C_1$, $C_2$, and temperature-drifting transistor capacitances, while the feedback ratio $|\beta| = C_2 / C_1$ remains unaffected when tuning $C_3$.

---

## 21.10 Crystal Oscillator: Piezoelectric Effect, Quartz Crystal Equivalent Circuit, Series and Parallel Resonance Frequencies, Extremely High Q-Factor, Frequency Stability

For precision clocks, RF synthesizers, and digital microcontrollers requiring frequency stability on the order of $1\text{ to }50\text{ ppm}$ (parts per million), LC tanks are replaced by a **quartz crystal resonator**.

![Figure 21.7](./assets/Figure-21.7.png)
> *Figure 21.7: Quartz crystal resonator: (a) circuit symbol and electrical equivalent circuit ($L_s, C_s, R_s$ in parallel with holder capacitance $C_p$), and (b) crystal reactance $X(\omega)$ vs. frequency illustrating the narrow inductive region between series resonance $f_s$ and parallel antiresonance $f_p$.*

### 1. Piezoelectric Effect and Equivalent Circuit

* **Piezoelectric Effect:** Mechanical stress applied across opposite faces of a precision-cut quartz wafer generates an electric potential, and conversely, an alternating voltage induces mechanical vibration at a sharply defined mechanical resonant frequency determined by crystal cut and thickness.
* **Electrical Equivalent Circuit (Figure 21.7a):**
  - **Motional Arm ($L_s, C_s, R_s$):** Represents the mechanical inertia ($L_s \sim 0.1\text{–}10\text{ H}$), mechanical elasticity ($C_s \sim 0.005\text{–}0.05\text{ pF}$), and internal mechanical friction ($R_s \sim 10\text{–}100\text{ }\Omega$).
  - **Shunt Electrode/Holder Capacitance ($C_p$):** Electrostatic capacitance of the metal plates and package ($\sim 2\text{–}10\text{ pF}$, typically $C_p \gg C_s$ with $C_p / C_s \approx 200\text{–}1000$).

### 2. Series ($f_s$) and Parallel ($f_p$) Resonant Frequencies

Neglecting the tiny loss resistance $R_s$, the crystal reactance $X(\omega)$ is:

$$X(\omega) = -\frac{1}{\omega C_p} \left( \frac{\omega^2 - \omega_s^2}{\omega^2 - \omega_p^2} \right)$$

1. **Series Resonant Frequency ($f_s$):** Occurs when the motional branch ($L_s, C_s$) resonates ($X = 0$, pure low resistance $R_s$):
   $$f_s = \frac{1}{2\pi \sqrt{L_s C_s}}$$

2. **Parallel (Antiresonant) Frequency ($f_p$):** Occurs when the motional inductance resonates with the series combination of $C_s$ and $C_p$ ($X \to \infty$):
   $$f_p = \frac{1}{2\pi \sqrt{L_s \left(\frac{C_s C_p}{C_s + C_p}\right)}} = f_s \sqrt{1 + \frac{C_s}{C_p}} \approx f_s \left( 1 + \frac{C_s}{2 C_p} \right)$$

3. **Narrow Inductive Operating Window ($f_s < f < f_p$):**
   Because $C_s \ll C_p$, $f_p$ lies only $0.05\%\text{ to }0.2\%$ above $f_s$. Strictly within this ultra-narrow frequency band $f_s < f < f_p$, the crystal exhibits a **net inductive reactance ($X > 0$)** and replaces the inductor $L$ in a Colpitts/Clapp circuit (forming the **Pierce crystal oscillator**, Figure 21.6b), locking the oscillation frequency tightly between $f_s$ and $f_p$.

### 3. Extremely High Quality Factor ($Q$) and Frequency Stability

Because the motional inductance $L_s$ is huge while motional resistance $R_s$ is tiny, a quartz crystal achieves an extraordinary **Quality Factor**:

$$Q = \frac{\omega_s L_s}{R_s} \approx 10^4 \text{ to } 10^6 \quad (\text{vs. } Q \approx 50\text{–}200 \text{ for LC tanks})$$

This steep phase-versus-frequency slope ($\frac{d\phi}{d\omega} \propto Q$) forces any slight phase drift in the active transistor to produce virtually zero shift in oscillation frequency.

---

## 21.11 Comparison of Oscillator Topologies (RC vs LC vs Crystal)

| Parameter / Feature | RC Oscillators (Phase-Shift, Wien Bridge) | LC Oscillators (Hartley, Colpitts, Clapp) | Crystal Oscillators (Pierce, Series-Resonant) |
| :--- | :--- | :--- | :--- |
| **Operating Frequency Range** | Low / Audio ($1\text{ Hz}\text{ to }1\text{ MHz}$) | Radio Frequency ($100\text{ kHz}\text{ to }> 1\text{ GHz}$) | Fixed Precision RF ($32\text{ kHz}\text{ to }200\text{ MHz}$) |
| **Frequency-Determining Elements** | Resistors ($R$) and Capacitors ($C$) | Inductors ($L$) and Capacitors ($C$) | Piezoelectric Quartz Crystal ($L_s, C_s, C_p$) |
| **Quality Factor ($Q$)** | Very Low ($Q < 1$) | Moderate ($Q \approx 50\text{–}200$) | **Extremely High** ($Q \approx 10^4\text{–}10^6$) |
| **Frequency Stability** | Poor-to-Moderate ($10^{-3}\text{ to }10^{-4}$) | Good ($10^{-4}\text{ to }10^{-5}$) | **Exceptional** ($10^{-6}\text{ to }10^{-8}$, i.e., $\text{ppm}$) |
| **Tunability** | Easily tuned over wide decades (ganged $R$ or $C$) | Tuned over moderate bands (variable $C$ or varactor) | **Fixed frequency** (only pulled by $\pm 100\text{ ppm}$) |
| **Size, Weight & Cost** | Compact, lightweight, low cost; IC-integrable | Bulky coils at low frequencies; discrete RF | Compact crystal package; higher precision cost |

---

[[INDEX|← Syllabus]] | [[20-IC-Biasing-Current-Mirrors-and-Active-Loads|← Previous]] | [[22-Tuned-Amplifiers|Next →]] | [[CHEATSHEET|Cheat Sheet]]
