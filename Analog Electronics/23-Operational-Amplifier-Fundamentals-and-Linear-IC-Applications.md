---
subject: "Analog Electronics"
topic: 23
status: complete
tags:
  - ec
  - analog-electronics
---

[[INDEX|← Syllabus]] | [[22-Tuned-Amplifiers|← Previous]] | [[24-Nonlinear-Op-Amp-Circuits-Comparators-and-Waveform-Generators|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 23. Operational Amplifier Fundamentals and Linear IC Applications

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

```
mindmap
  root((Operational Amplifiers))
    Op-Amp Architecture and Ideality
      Internal Block Diagram
      Ideal Op-Amp Characteristics
      Virtual Short and Virtual Ground
    Core Linear Configurations
      Inverting Amplifier
      Non-Inverting Amplifier and Follower
      Summing and Difference Amplifiers
      Instrumentation Amplifier 3 Op-Amp
      Differentiator and Integrator
    Converters and Practical Limits
      I-to-V and V-to-I Converters
      Practical DC and AC Imperfections
      Slew Rate and Full-Power Bandwidth
```

## 23.1 Op-Amp Internal Block Diagram

An **Operational Amplifier (Op-Amp)** is a high-gain, direct-coupled differential voltage amplifier fabricated as a monolithic integrated circuit. Originally invented to perform mathematical operations (addition, subtraction, integration, differentiation) in analog computers, it is the fundamental building block of modern analog signal processing.

![Figure 23.1](./assets/Figure-23.1.png)
*Figure 23.1: (a) IEEE circuit symbol of an operational amplifier showing non-inverting ($+$) and inverting ($-$) inputs, output ($v_o$), and dual power rails ($\pm V_{CC}$); (b) four-stage internal functional block diagram of a general-purpose IC op-amp (such as the $\mu\text{A741}$).*

A standard general-purpose IC op-amp comprises **four cascaded internal stages** (Figure 23.1b):

1. **Input Stage (Dual-Input, Balanced-Output Differential Amplifier):**
   Provides high differential input impedance ($R_{id}$), low input bias currents, high Common-Mode Rejection Ratio ($\text{CMRR}$), and initial differential voltage gain while rejecting DC thermal drift.
2. **Intermediate Gain Stage (Single-Ended Active-Loaded Differential / CE / CS Stage):**
   Converts the differential signal to a single-ended signal and supplies the bulk of the open-loop voltage gain ($A_{OL} \sim 10^5$). Also houses the internal **Miller compensation capacitor** ($C_C \approx 30\text{ pF}$) that creates a dominant low-frequency pole for unconditional closed-loop stability.
3. **Level-Shifting Stage (Emitter / Source Follower):**
   Because all stages are direct-coupled without blocking capacitors, the DC quiescent voltage rises stage by stage. The level shifter translates the DC signal potential back down to $0\text{ V}$ so the output can swing symmetrically around ground.
4. **Output Stage (Class AB Complementary-Symmetry Push-Pull Buffer):**
   Delivers low output impedance ($R_o \approx 50\text{–}100\text{ }\Omega$), high current-sourcing and current-sinking capability ($\pm 20\text{ mA}$), and wide rail-to-rail voltage swing without crossover distortion.

## 23.2 Ideal Op-Amp Characteristics and Virtual Ground / Virtual Short Concept

An **ideal operational amplifier** obeys the linear differential transfer law $v_o = A_{OL}(v_+ - v_-)$ with the following limiting terminal properties:

| Ideal Parameter | Symbol | Ideal Value | Physical Meaning |
| :--- | :---: | :---: | :--- |
| **Open-Loop Differential Gain** | $A_{OL}$ | $\infty$ | Infinitesimal differential input ($v_+ - v_-$) drives finite output $v_o$ |
| **Differential Input Resistance** | $R_{\text{in}}$ | $\infty\text{ }\Omega$ | **Zero current enters either input terminal:** $i_+ = i_- = 0\text{ A}$ |
| **Output Resistance** | $R_{\text{out}}$ | $0\text{ }\Omega$ | Output acts as an ideal voltage source independent of load $R_L$ |
| **Bandwidth & Slew Rate** | $\text{BW}, \text{SR}$ | $\infty$ | Instantaneous response across all frequencies from DC ($0\text{ Hz}$) to $\infty$ |
| **Common-Mode Rejection Ratio** | $\text{CMRR}$ | $\infty$ | Zero response to common-mode signals ($A_{cm} = 0$) |
| **Input Offset Voltage & Current** | $V_{OS}, I_{OS}$ | $0$ | When $v_+ = v_- = 0$, output is identically $v_o = 0\text{ V}$ |

### The Two Golden Rules of Negative-Feedback Op-Amp Analysis

When negative feedback is connected from the output $v_o$ back to the **inverting ($-$) input** and the op-amp operates in its **linear unsaturated region** ($-V_{\text{sat}} < v_o < +V_{\text{sat}}$):

1. **Golden Rule 1 (Zero Input Current):** Because $R_{\text{in}} \to \infty$, no current flows into or out of either input pin:
   $$i_+ = 0, \qquad i_- = 0$$
2. **Golden Rule 2 (Virtual Short / Virtual Ground):** Because $A_{OL} \to \infty$ and $v_o$ is finite, the differential voltage between the two input terminals must vanish:
   $$v_+ - v_- = \frac{v_o}{A_{OL}} \xrightarrow{A_{OL} \to \infty} 0 \implies v_- = v_+$$
   * **Virtual Short:** The inverting node ($v_-$) tracks the non-inverting node ($v_+$) in voltage without drawing any current between them (unlike a physical short circuit).
   * **Virtual Ground:** Whenever the non-inverting terminal is tied directly to ground ($v_+ = 0\text{ V}$), negative feedback forces $v_- = 0\text{ V}$ as well—creating a **virtual ground** at the inverting node ($i_- = 0$, $v_- = 0$).


![Figure 23.9](./assets/Figure-23.9.png)
> *Figure 23.9: Ideal op-amp virtual short ($v_+ \approx v_-$) and virtual ground ($v_- = 0$) nodal analysis in inverting and non-inverting configurations.*

## 23.3 Inverting Amplifier: Gain, Input Impedance, Output Impedance

In the **inverting amplifier**, the input signal $v_{\text{in}}$ is applied through input resistor $R_1$ to the inverting ($-$) terminal, a feedback resistor $R_f$ connects the output $v_o$ back to the inverting terminal, and the non-inverting ($+$) terminal is grounded ($v_+ = 0\text{ V}$).

![Figure 23.2](./assets/Figure-23.2.png)
*Figure 23.2: Fundamental linear op-amp configurations: (a) inverting amplifier utilizing virtual ground at $v_-$, (b) non-inverting amplifier with voltage-divider feedback ($R_1, R_f$), and (c) unity-gain voltage follower buffer.*

### Derivation of Closed-Loop Parameters (Ideal Op-Amp)

1. **Virtual Ground Condition:** Since $v_+ = 0\text{ V}$, negative feedback forces $v_- = 0\text{ V}$.
2. **KCL at the Inverting Node ($v_-$):** Because $i_- = 0\text{ A}$, the input current $i_1$ flowing through $R_1$ passes entirely through $R_f$:
   $$i_1 = \frac{v_{\text{in}} - v_-}{R_1} = \frac{v_{\text{in}}}{R_1}, \qquad i_f = \frac{v_- - v_o}{R_f} = -\frac{v_o}{R_f}$$
   Equating $i_1 = i_f$ yields the **closed-loop voltage gain**:
   $$A_{vf} = \frac{v_o}{v_{\text{in}}} = -\frac{R_f}{R_1}$$
3. **Closed-Loop Input Impedance ($R_{\text{in},f}$):** Because the right side of $R_1$ is pinned at virtual ground ($v_- = 0\text{ V}$), the input source sees only $R_1$ to ground:
   $$R_{\text{in},f} = \frac{v_{\text{in}}}{i_1} = R_1$$
4. **Closed-Loop Output Impedance ($R_{\text{out},f}$):** With shunt voltage sampling at the output and finite open-loop parameters ($A_{OL}, R_o$), $R_{\text{out},f} = \frac{R_o}{1 + A_{OL}\beta} \xrightarrow{A_{OL} \to \infty} 0\text{ }\Omega$.

### Effect of Finite Open-Loop Gain ($A_{OL}$)

When $A_{OL}$ is finite, $v_- = -\frac{v_o}{A_{OL}} \ne 0$. Writing KCL at $v_-$ with feedback factor $\beta = \frac{R_1}{R_1 + R_f}$ gives:

$$A_{vf} = \frac{-R_f / R_1}{1 + \frac{1 + R_f / R_1}{A_{OL}}} = \frac{-R_f / R_1}{1 + \frac{1}{A_{OL}\beta}}$$

## 23.4 Non-Inverting Amplifier and Voltage Follower (Buffer)

### 1. Non-Inverting Amplifier (Figure 23.2b)

The input signal $v_{\text{in}}$ is applied directly to the non-inverting ($+$) terminal, while resistors $R_f$ and $R_1$ form a voltage divider feeding a fraction $\beta = \frac{R_1}{R_1 + R_f}$ of the output $v_o$ back to the inverting ($-$) terminal:

1. **Virtual Short Condition:** $v_- = v_+ = v_{\text{in}}$.
2. **Voltage Divider at Inverting Node ($i_- = 0$):**
   $$v_- = v_o \left( \frac{R_1}{R_1 + R_f} \right) = v_{\text{in}}$$
3. **Closed-Loop Voltage Gain ($A_{vf}$):** Solving for $v_o / v_{\text{in}}$ gives:
   $$A_{vf} = \frac{v_o}{v_{\text{in}}} = 1 + \frac{R_f}{R_1} \ge 1$$
4. **Closed-Loop Input and Output Impedances:**
   * Because $i_+ = 0\text{ A}$ enters the non-inverting pin directly, $R_{\text{in},f} \to \infty$ (practically $R_{id}(1 + A_{OL}\beta) \sim \text{G}\Omega\text{–T}\Omega$).
   * Closed-loop output resistance approaches $R_{\text{out},f} \to 0\text{ }\Omega$.

### 2. Unity-Gain Voltage Follower / Buffer (Figure 23.2c)

Setting $R_f = 0\text{ }\Omega$ (direct short from output to inverting input) and $R_1 \to \infty$ (open circuit to ground) in the non-inverting amplifier yields the **voltage follower**:

$$A_{vf} = 1 + \frac{0}{\infty} = +1 \quad (0\text{ dB}), \qquad R_{\text{in},f} \to \infty, \qquad R_{\text{out},f} \to 0$$

Used extensively to isolate high-impedance sensors or voltage references from low-impedance loads without signal attenuation.


![Figure 23.6](./assets/Figure-23.6.png)
> *Figure 23.6: Non-inverting op-amp amplifier ($A_v = 1 + R_f/R_1$) and unity-gain voltage follower buffer.*

## 23.5 Summing Amplifier (Inverting and Non-Inverting) and Difference Amplifier

![Figure 23.3](./assets/Figure-23.3.png)
*Figure 23.3: Multi-input arithmetic op-amp circuits: (a) $n$-input inverting summing amplifier, (b) four-resistor differential (subtractor) amplifier, and (c) three-op-amp instrumentation amplifier (INA) providing ultra-high input impedance and single-resistor gain adjustment.*

### 1. Inverting Summing Amplifier (Figure 23.3a)

Connecting $n$ input voltages $v_1, v_2, \dots, v_n$ through individual input resistors $R_1, R_2, \dots, R_n$ to the virtual ground node ($v_- = 0\text{ V}$) sums their currents into feedback resistor $R_f$:

$$i_f = i_1 + i_2 + \cdots + i_n \implies -\frac{v_o}{R_f} = \frac{v_1}{R_1} + \frac{v_2}{R_2} + \cdots + \frac{v_n}{R_n}$$

$$v_o = -\left( \frac{R_f}{R_1} v_1 + \frac{R_f}{R_2} v_2 + \cdots + \frac{R_f}{R_n} v_n \right)$$

* **Equal-Resistor Adder ($R_1 = R_2 = \cdots = R_n = R_f = R$):** $v_o = -(v_1 + v_2 + \cdots + v_n)$.
* **Binary-Weighted DAC:** Choosing $R_k = 2^{k-1} R$ converts an $n$-bit digital word into a proportional analog voltage.

### 2. Non-Inverting Summing Amplifier

Applying $n$ inputs through equal resistors $R$ to the non-inverting terminal ($v_+ = \frac{1}{n}\sum_{k=1}^{n} v_k$) with non-inverting gain $1 + \frac{R_f}{R_g}$ yields $v_o = \left(1 + \frac{R_f}{R_g}\right)\frac{v_1 + v_2 + \cdots + v_n}{n}$ (setting $R_f = (n - 1)R_g$ produces an exact non-inverting sum $v_o = \sum_{k=1}^{n} v_k$).

### 3. Difference (Subtractor) Amplifier (Figure 23.3b)

Applying $v_1$ to the inverting path ($R_1, R_2$) and $v_2$ to the non-inverting voltage divider ($R_3, R_4$), superposition gives:

$$v_o = \left(1 + \frac{R_2}{R_1}\right) \left(\frac{R_4}{R_3 + R_4}\right) v_2 - \left(\frac{R_2}{R_1}\right) v_1$$

When the resistor ratios are matched ($\frac{R_2}{R_1} = \frac{R_4}{R_3}$), the common-mode component cancels completely ($A_{cm} = 0$) and the output becomes purely proportional to the difference:

$$v_o = \frac{R_2}{R_1} (v_2 - v_1)$$

**Limitation:** The single-op-amp difference amplifier has relatively low input resistance ($R_{\text{in}1} = R_1$, $R_{\text{in}2} = R_3 + R_4$) and requires matching two resistor pairs simultaneously to adjust gain.

## 23.6 Instrumentation Amplifier (3-Op-Amp Configuration): Derivation of Gain and High CMRR

The **three-op-amp Instrumentation Amplifier (INA)** (Figure 23.3c) overcomes the limitations of the basic subtractor by placing two non-inverting input buffers ($A_1, A_2$) coupled through a single gain-setting resistor $R_G$ ahead of a unity-gain difference stage ($A_3$, with all four resistors equal to $R$):

### Exact Gain Derivation

1. **Virtual Shorts at $A_1$ and $A_2$:** Negative feedback forces the inverting terminals of $A_1$ and $A_2$ to equal $v_1$ and $v_2$, respectively.
2. **Current Through Gain Resistor $R_G$:** The voltage across $R_G$ is $v_1 - v_2$, so current $i = \frac{v_1 - v_2}{R_G}$ flows downward through $R_G$. Because $i_{-1} = i_{-2} = 0\text{ A}$, this exact same current $i$ flows through both feedback resistors $R_1$:
   $$v_{o1} = v_1 + i R_1 = v_1 + \frac{R_1}{R_G}(v_1 - v_2)$$
   $$v_{o2} = v_2 - i R_1 = v_2 - \frac{R_1}{R_G}(v_1 - v_2)$$
3. **Differential Output of Input Stage:** Subtracting $v_{o2}$ from $v_{o1}$ gives:
   $$v_{o1} - v_{o2} = \left(1 + \frac{2 R_1}{R_G}\right)(v_1 - v_2)$$
   *(Notice that for any common-mode input $v_1 = v_2 = v_{icm}$, $i = 0$, so $v_{o1} = v_{o2} = v_{icm}$—the input stage passes common-mode signals at unity gain while amplifying differential signals by $1 + \frac{2 R_1}{R_G}$, immediately boosting $\text{CMRR}$ by the input stage gain!)*
4. **Output Difference Stage ($A_3$):** With $R_3 / R_2$ gain (typically $R_3 = R_2 = R$), the final single-ended output is:
   $$v_o = \left(\frac{R_3}{R_2}\right) \left(1 + \frac{2 R_1}{R_G}\right) (v_2 - v_1)$$

**Key Advantages:** Ultra-high input impedance ($\sim \text{G}\Omega\text{–T}\Omega$) on both inputs, exceptionally high $\text{CMRR}$ ($100\text{–}130\text{ dB}$), and single-resistor ($R_G$) gain programmability without disturbing resistor-bridge balance.


![Figure 23.7](./assets/Figure-23.7.png)
> *Figure 23.7: Three-op-amp instrumentation amplifier showing differential input buffer stage ($A_1, A_2$) and difference output stage ($A_3$).*

## 23.7 Differentiator and Integrator Circuits: Equations, Waveforms, Practical Limitations

Replacing one resistor of an inverting amplifier with a capacitor $C$ creates continuous-time analog calculus operators.

![Figure 23.4](./assets/Figure-23.4.png)
*Figure 23.4: Continuous-time op-amp calculus circuits and square-wave responses: (a) ideal and practical lossy Miller integrator producing a linear triangular ramp from a square-wave input, and (b) ideal and practical band-limited differentiator producing narrow spikes from a square-wave input.*

### 1. Op-Amp Integrator (Miller Integrator — Figure 23.4a)

* **Circuit:** Input resistor $R$ connected to $v_-$, feedback capacitor $C$ connected between $v_o$ and $v_-$, with $v_+ = 0\text{ V}$.
* **Time-Domain & $s$-Domain Derivation:**
  $$i_R(t) = \frac{v_{\text{in}}(t)}{R} = -i_C(t) = -C \frac{dv_o(t)}{dt}$$
  Integrating from $t = 0$ to $t$ yields:
  $$v_o(t) = -\frac{1}{RC} \int_0^t v_{\text{in}}(\tau)\,d\tau + v_o(0), \qquad H(s) = \frac{V_o(s)}{V_{\text{in}}(s)} = -\frac{1}{sRC}$$
* **Waveform Transformations:**
  * Constant DC input $V_{\text{in}} \implies$ linear ramp $v_o(t) = -\frac{V_{\text{in}}}{RC} t + v_o(0)$.
  * Symmetrical square wave $\implies$ **triangular wave**.
  * Sine wave $V_m \sin(\omega t) \implies$ phase-shifted cosine wave $+\frac{V_m}{\omega RC} \cos(\omega t)$ ($+90^\circ$ shift).
* **Practical Limitation & Fix (Lossy Integrator):** At DC ($f = 0$, $s = 0$), the ideal capacitor acts as an open circuit ($H(0) \to \infty$), causing any tiny input offset voltage $V_{OS}$ or bias current $I_B$ to integrate steadily until the op-amp saturates at $\pm V_{\text{sat}}$. Placing a large **bleed/feedback resistor** $R_f$ (typically $R_f \ge 10\,R$) in parallel with $C$ limits the DC gain to $-R_f / R$ and restores valid integration for frequencies $f \gg \frac{1}{2\pi R_f C}$.

### 2. Op-Amp Differentiator (Figure 23.4b)

* **Circuit:** Input capacitor $C$ connected between $v_{\text{in}}$ and $v_-$, feedback resistor $R$ connected between $v_o$ and $v_-$.
* **Time-Domain & $s$-Domain Derivation:**
  $$i_C(t) = C \frac{dv_{\text{in}}(t)}{dt} = i_R(t) = -\frac{v_o(t)}{R} \implies v_o(t) = -RC \frac{dv_{\text{in}}(t)}{dt}, \qquad H(s) = -sRC$$
* **Waveform Transformations:**
  * Triangular wave $\implies$ **square wave**.
  * Square wave $\implies$ alternating positive and negative **impulse spikes** at the edges.
* **Practical Limitation & Fix:** Because ideal gain magnitude $\vert{}H(j\omega)\vert{} = \omega RC$ increases linearly with frequency ($+20\text{ dB/decade}$), an ideal differentiator amplifies high-frequency noise severely and suffers phase-margin instability when $\vert{}H(j\omega)\vert{}$ intersects the op-amp's open-loop roll-off curve. Adding a small **series input resistor** $R_s$ in series with $C$ (and optional small feedback capacitor $C_f$ across $R$) bounds high-frequency gain to $-R / R_s$ above $f_p = \frac{1}{2\pi R_s C}$ and ensures stability.

## 23.8 Current-to-Voltage (Transimpedance) and Voltage-to-Current Converters

### 1. Current-to-Voltage ($I\text{-to-}V$) Converter (Transimpedance Amplifier — TIA)

* **Circuit:** Identical to the inverting amplifier with $R_1$ removed—an input current source $i_{\text{in}}$ (such as a photodiode or DAC current output) feeds directly into the virtual ground node ($v_- = 0\text{ V}$) with feedback resistor $R_f$:
  $$v_o = -i_{\text{in}} R_f, \qquad R_{\text{in},f} \approx \frac{R_f}{1 + A_{OL}} \approx 0\text{ }\Omega$$
* **Key Advantage:** Holds zero bias voltage across a photodiode ($v_- = 0\text{ V}$), eliminating dark-current leakage while converting nanoampere currents into clean volts.

### 2. Voltage-to-Current ($V\text{-to-}I$) Converters (Transconductance Amplifiers)

* **Floating-Load $V\text{-to-}I$ Converter:**
  The load $Z_L$ is placed in the feedback loop of a non-inverting amplifier with sense resistor $R_1$ to ground ($v_- = v_{\text{in}}$):
  $$i_L = \frac{v_{\text{in}}}{R_1} \quad (\text{completely independent of } Z_L)$$
* **Grounded-Load $V\text{-to-}I$ Converter (Howland Current Pump):**
  Uses balanced positive and negative feedback networks around a single op-amp ($R_2/R_1 = R_4/R_3$) to drive a precision bi-directional current $i_L = \frac{v_2 - v_1}{R_3}$ into a load connected directly to ground, presenting an effective output resistance $R_{\text{out}} \to \infty$.


![Figure 23.8](./assets/Figure-23.8.png)
> *Figure 23.8: Op-amp transimpedance (current-to-voltage) converter and voltage-to-current converter (floating-load and Howland current pump).*

## 23.9 Practical Op-Amp Imperfections: Input Offset Voltage, Input Bias Current, Input Offset Current, CMRR, PSRR

Real IC op-amps deviate from ideal behavior due to transistor mismatches and finite internal gains:

1. **Input Offset Voltage ($V_{OS}$):**
   The small differential DC voltage ($0.05\text{ mV}\text{ to }5\text{ mV}$) required between the input terminals to force $v_o = 0\text{ V}$. In a closed-loop amplifier with noise gain $1 + \frac{R_f}{R_1}$, $V_{OS}$ produces a DC output error:
   $$V_{o(\text{offset})} = \pm \left(1 + \frac{R_f}{R_1}\right) V_{OS}$$
2. **Input Bias Current ($I_B$) and Input Offset Current ($I_{OS}$):**
   * $I_B = \frac{I_{B+} + I_{B-}}{2}$ ($\text{fA}\text{–pA}$ for FET/CMOS inputs; $10\text{–}500\text{ nA}$ for BJT inputs).
   * $I_{OS} = \vert{}I_{B+} - I_{B-}\vert{}$.
   * **Bias-Current Compensation Resistor ($R_{\text{comp}}$):** In an inverting or non-inverting amplifier, $I_{B-}$ flowing through $R_1 \parallel R_f$ creates a DC offset voltage $-I_{B-}(R_1 \parallel R_f)$ at $v_-$. Inserting a compensation resistor $R_{\text{comp}} = R_1 \parallel R_f$ in series with the non-inverting ($+$) terminal creates a matching drop $-I_{B+}(R_1 \parallel R_f)$ at $v_+$, reducing the residual current-induced output error from $(1 + \frac{R_f}{R_1}) I_B (R_1 \parallel R_f) = I_B R_f$ down to $I_{OS} R_f$!
3. **Finite Common-Mode Rejection Ratio ($\text{CMRR}$):**
   $$v_o = A_d v_{id} + A_{cm} v_{icm} = A_d \left( v_{id} + \frac{v_{icm}}{\text{CMRR}} \right), \qquad \text{CMRR}_{(\text{dB})} = 20\log_{10}\left\vert{}\frac{A_d}{A_{cm}}\right\vert{}$$
   Typically $80\text{ dB}\text{ to }120\text{ dB}$.
4. **Power-Supply Rejection Ratio ($\text{PSRR}$):**
   Measures how effectively the op-amp suppresses power-supply ripple $\Delta V_{\text{supply}}$ from coupling into the equivalent input offset voltage $\Delta V_{OS}$:
   $$\text{PSRR} = \frac{\Delta V_{\text{supply}}}{\Delta V_{OS}}, \qquad \text{PSRR}_{(\text{dB})} = 20\log_{10}\left( \frac{\Delta V_{\text{supply}}}{\Delta V_{OS}} \right)$$

## 23.10 Slew Rate, Full-Power Bandwidth, and Open-Loop Frequency Response

Internally compensated op-amps (like the 741) contain a dominant-pole compensation capacitor $C_C$ driven by a finite tail current $I_{\text{tail}}$ in the input differential stage, producing two distinct high-frequency limits:

![Figure 23.5](./assets/Figure-23.5.png)
*Figure 23.5: High-frequency and large-signal dynamic limits of a practical op-amp: (a) open-loop Bode magnitude plot showing dominant pole $f_b$, unity-gain crossover frequency $f_t = \text{GBW}$, and closed-loop bandwidth $f_{Hf} = f_t / (1 + R_f/R_1)$; (b) slew-rate limiting turning a high-frequency large-signal sine wave into a triangular ramp of slope $\pm \text{SR}$.*

### 1. Open-Loop Frequency Response and Closed-Loop Bandwidth (Small-Signal)

For a single-dominant-pole op-amp with DC open-loop gain $A_0$ and dominant $-3\text{ dB}$ corner frequency $f_b$ (typically $5\text{–}10\text{ Hz}$ in a 741):

$$A_{OL}(jf) = \frac{A_0}{1 + j\left(\frac{f}{f_b}\right)}$$

* **Unity-Gain Bandwidth ($f_t$ or $\text{GBW}$):** The frequency at which $\vert{}A_{OL}(jf_t)\vert{} = 1$ ($0\text{ dB}$):
  $$f_t = A_0 \, f_b = \text{GBW} \quad (\approx 1\text{ MHz for } \mu\text{A741})$$
* **Closed-Loop $-3\text{ dB}$ Bandwidth ($f_{Hf}$):** When configured with feedback factor $\beta = \frac{R_1}{R_1 + R_f}$ (so noise gain is $1/\beta = 1 + \frac{R_f}{R_1}$):
  $$f_{Hf} = \beta \, f_t = \frac{f_t}{1 + R_f / R_1}$$

### 2. Slew Rate ($\text{SR}$) and Full-Power Bandwidth ($f_{\text{FP}}$) (Large-Signal)

* **Definition of Slew Rate ($\text{SR}$):** The maximum possible rate of change of the op-amp output voltage under large-signal step excitation (in $\text{V}/\mu\text{s}$), governed by the maximum tail current $I_{\text{tail}}$ available to charge the internal compensation capacitor $C_C$:
  $$\text{SR} = \left. \left\vert{} \frac{dv_o}{dt} \right\vert{} \right\vert_{\max} = \frac{I_{\text{tail}}}{C_C} \quad (\approx 0.5\text{ V}/\mu\text{s} \text{ for } \mu\text{A741})$$
* **Full-Power Bandwidth ($f_{\text{FP}}$):** For a large sinusoidal output $v_o(t) = V_p \sin(2\pi f t)$, the maximum slope occurs at the zero crossings and equals $\left.\frac{dv_o}{dt}\right\vert_{\max} = 2\pi f V_p$. To avoid **slew-rate distortion** (triangular clipping of the sine wave), this maximum slope must not exceed $\text{SR}$:
  $$2\pi f V_p \le \text{SR} \implies f_{\text{FP}} = \frac{\text{SR}}{2\pi V_p}$$
  **Key Fact:** Even if a signal frequency is well below the small-signal bandwidth $f_{Hf}$, exceeding $f_{\text{FP}}$ at large output amplitude $V_p$ causes severe nonlinear slew-rate distortion.

## 23.11 Active Butterworth Filters (1st- and 2nd-Order LPF, HPF, BPF, and BRF)

Passive $RLC$ filters suffer from bulky inductors at audio/low frequencies, insertion loss, and load-impedance interaction. **Active filters** combine op-amps with precision resistors and capacitors to provide **passband voltage gain**, **high input impedance**, **low output impedance** (allowing non-interacting stage cascading), and exact pole placement.

A **Butterworth filter** of order $n$ is defined by a **maximally flat passband magnitude response** (all first $2n - 1$ derivatives of $|H(j\omega)|^2$ vanish at $\omega = 0$):

$$|H(j\omega)| = \frac{A_F}{\sqrt{1 + \left(\frac{\omega}{\omega_c}\right)^{2n}}} = \frac{A_F}{\sqrt{1 + \left(\frac{f}{f_c}\right)^{2n}}}$$

where $A_F$ is the passband gain and $f_c = \omega_c/(2\pi)$ is the $-3\text{ dB}$ cutoff frequency. Beyond $f_c$, the stopband rolls off asymptotically at **$-20n\text{ dB/decade}$** ($-6n\text{ dB/octave}$).

### 1. First-Order Butterworth Low-Pass (LPF) and High-Pass (HPF) Filters

A single $RC$ network buffered by a non-inverting amplifier of passband gain $A_F = 1 + \frac{R_f}{R_1}$ realizes a first-order filter with roll-off $-20\text{ dB/decade}$:

* **First-Order Active LPF:** Series $R$ followed by shunt $C$ to ground at $v_+$:
  $$H_{\text{LP}}(s) = \frac{A_F}{1 + sRC} = \frac{A_F}{1 + j(f/f_c)}, \qquad f_c = \frac{1}{2\pi RC}$$
* **First-Order Active HPF:** Series $C$ followed by shunt $R$ to ground at $v_+$:
  $$H_{\text{HP}}(s) = \frac{A_F (sRC)}{1 + sRC} = \frac{A_F \cdot j(f/f_c)}{1 + j(f/f_c)}, \qquad f_c = \frac{1}{2\pi RC}$$

### 2. Second-Order Sallen-Key Butterworth LPF and HPF ($-40\text{ dB/decade}$)

A **Sallen-Key (Voltage-Controlled Voltage Source, VCVS)** topology uses a single non-inverting op-amp stage with gain $A_F = 1 + \frac{R_f}{R_1}$ and two equal-component $RC$ sections ($R_a = R_b = R$, $C_a = C_b = C$) to realize complex-conjugate poles without inductors:

* **Standard Second-Order Low-Pass Transfer Function:**
  $$H_{\text{LP}}(s) = \frac{A_F \, \omega_c^2}{s^2 + \alpha \omega_c s + \omega_c^2} = \frac{A_F \, \omega_c^2}{s^2 + \left(\frac{\omega_c}{Q}\right) s + \omega_c^2}$$
  For equal components ($R_a = R_b = R$, $C_a = C_b = C$), nodal analysis yields:
  $$\omega_c = \frac{1}{RC}, \qquad f_c = \frac{1}{2\pi RC}, \qquad \alpha = \frac{1}{Q} = 3 - A_F$$
* **Butterworth Maximally Flat Condition:** Setting the damping factor $\alpha = \sqrt{2} \approx 1.414$ (quality factor $Q = 1/\sqrt{2} \approx 0.707$, damping ratio $\zeta = 1/\sqrt{2}$) places both poles at $\pm 45^\circ$ from the negative real axis and fixes the required passband gain:
  $$A_F = 3 - \alpha = 3 - \sqrt{2} \approx 1.586 \implies \frac{R_f}{R_1} = 0.586$$
* **Second-Order Sallen-Key HPF:** Interchanging the resistors and capacitors ($R \leftrightarrow C$) converts the LPF directly into a second-order HPF with identical cutoff frequency $f_c = \frac{1}{2\pi RC}$ and identical Butterworth gain condition $A_F = 1.586$:
  $$H_{\text{HP}}(s) = \frac{A_F \, s^2}{s^2 + \alpha \omega_c s + \omega_c^2}$$

> [!warning] Common Pitfall
> In an equal-component Sallen-Key stage, $\alpha = 3 - A_F$. If $A_F > 1.586$, the filter develops passband peaking (Chebyshev-like underdamped response); if $A_F \ge 3$, $\alpha \le 0$ and the poles cross into the right-half $s$-plane, causing the filter to break into **self-sustained oscillation**.

### 3. Active Band-Pass Filter (BPF)

* **Wide-Band BPF ($Q < 10$):** Formed by cascading an active HPF (lower cutoff $f_L$) with an active LPF (upper cutoff $f_H > f_L$). Because the op-amps buffer each section, the overall transfer function is simply the product $H_{\text{BP}}(s) = H_{\text{HP}}(s) H_{\text{LP}}(s)$:
  $$f_0 = \sqrt{f_L f_H}, \qquad \text{BW} = f_H - f_L, \qquad Q = \frac{f_0}{\text{BW}}$$
* **Narrow-Band BPF ($Q \ge 10$, Multiple-Feedback Topology):** Uses a single inverting op-amp with two capacitors and three resistors ($R_1, R_2, R_3, C_1 = C_2 = C$) to realize the canonical second-order band-pass response:
  $$H_{\text{BP}}(s) = \frac{-A_0 (\omega_0 / Q) s}{s^2 + (\omega_0 / Q) s + \omega_0^2}$$
  with center frequency $\omega_0 = \frac{1}{C}\sqrt{\frac{1}{R_3 (R_1 \parallel R_2)}}$, quality factor $Q = \frac{\omega_0 R_3 C}{2}$, and center-frequency gain $A_0 = \frac{R_3}{2 R_1}$.

### 4. Active Band-Reject / Notch Filter (BRF)

* **Wide-Band BRF:** Summing the outputs of a parallel LPF ($f_L$) and HPF ($f_H > f_L$) via an op-amp summing amplifier rejects the band $[f_L, f_H]$.
* **Narrow-Band Active Twin-T Notch Filter:** A passive symmetric twin-T network ($R, R, R/2$ and $C, C, 2C$) produces a transmission zero at $f_0 = \frac{1}{2\pi RC}$ but has a poor quality factor ($Q = 0.25$). Bootstrapping the twin-T ground node with a fraction $k$ of the buffered output via a voltage follower sharpens the notch dramatically:
  $$H_{\text{BR}}(s) = \frac{s^2 + \omega_0^2}{s^2 + 4(1 - k)\omega_0 s + \omega_0^2}, \qquad Q = \frac{1}{4(1 - k)}$$
  As $k \to 1^-$, $Q$ increases arbitrarily to create a razor-sharp notch (e.g., rejecting $50/60\text{ Hz}$ mains hum).

### 5. Summary of Active Butterworth Filter Design Parameters

| Order $n$ | Asymptotic Roll-Off | Normalized Butterworth Denominator $B_n(s/\omega_c)$ | Stage Realization |
| :---: | :---: | :--- | :--- |
| $1$ | $-20\text{ dB/dec}$ | $s_n + 1$ | Single 1st-order $RC$ + non-inverting buffer |
| $2$ | $-40\text{ dB/dec}$ | $s_n^2 + 1.414 s_n + 1$ | One Sallen-Key stage ($A_F = 1.586$) |
| $3$ | $-60\text{ dB/dec}$ | $(s_n + 1)(s_n^2 + s_n + 1)$ | 1st-order stage + Sallen-Key stage ($A_F = 2.000$) |
| $4$ | $-80\text{ dB/dec}$ | $(s_n^2 + 0.765 s_n + 1)(s_n^2 + 1.848 s_n + 1)$ | Two cascaded Sallen-Key stages ($A_{F1} = 2.235,\; A_{F2} = 1.152$) |

---

[[INDEX|← Syllabus]] | [[22-Tuned-Amplifiers|← Previous]] | [[24-Nonlinear-Op-Amp-Circuits-Comparators-and-Waveform-Generators|Next →]] | [[CHEATSHEET|Cheat Sheet]]
