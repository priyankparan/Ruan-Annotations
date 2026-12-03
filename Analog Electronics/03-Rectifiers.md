---
subject: "Analog Electronics"
topic: 3
status: figures-pending
tags:
  - ec
  - analog-electronics
---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[02-Special-Purpose-Diodes|← Previous]] | [[04-Rectifier-Filters|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 3. Rectifiers

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Rectifiers))
    Topologies
      Half-Wave Rectifier
      Full-Wave Center-Tap Rectifier
      Full-Wave Bridge Rectifier
    Performance Metrics
      Average DC Value
      RMS Value
      Form Factor and Ripple Factor
      Rectification Efficiency
      Peak Inverse Voltage PIV
      Transformer Utilization Factor TUF
    Non-Ideal Effects
      Diode Forward Drop
      Transformer and Diode Resistance
    Load Types
      Resistive Load
      Inductive Load and Freewheeling
    Topology Comparison
      Three-Rectifier Summary Table
```

## 3.1 Half-Wave Rectifier

A **rectifier** is an electronic power-conversion circuit that transforms alternating current (AC) with zero mean value into unidirectional pulsating direct current (DC). The **half-wave rectifier (HWR)** is the simplest rectifier topology, consisting of a single step-down transformer, one diode $D$, and a load resistor $R_L$.

![Figure 3.1](./assets/Figure-3.1.png)
> *Figure 3.1: (a) Half-wave rectifier circuit with step-down transformer and resistive load $R_L$, and (b) input transformer secondary voltage $v_s(\theta) = V_m \sin\theta$, rectified load voltage $v_L(\theta)$, and diode reverse voltage $v_D(\theta)$ across two cycles.*

### Circuit Operation
Let the transformer secondary voltage be a pure sinusoid:

$$v_s(t) = V_m \sin(\omega t) = V_m \sin\theta, \qquad \theta = \omega t$$

where $V_m = \sqrt{2}\,V_{s,\text{rms}}$ is the peak secondary voltage and $\omega = 2\pi f$ is the angular supply frequency.

1. **Positive Half-Cycle ($0 < \theta < \pi$, $v_s > 0$):** The anode of $D$ is positive relative to its cathode, forward-biasing $D$. Under the ideal diode assumption ($V_\gamma = 0$, $r_f = 0$), $D$ acts as a closed switch and transfers the entire positive half-cycle directly to the load:
   $$v_L(\theta) = V_m \sin\theta, \qquad i_L(\theta) = I_m \sin\theta, \qquad I_m = \frac{V_m}{R_L}$$

2. **Negative Half-Cycle ($\pi < \theta < 2\pi$, $v_s < 0$):** The diode $D$ is reverse-biased and acts as an open switch ($i_L = 0$). No current flows through $R_L$, so:
   $$v_L(\theta) = 0, \qquad v_D(\theta) = v_s(\theta) = V_m \sin\theta$$

3. **Output Ripple Frequency:** Because the output waveform repeats once every full input period $T = 1/f$, the fundamental ripple frequency of a half-wave rectifier equals the line frequency:
   $$f_{\text{ripple}} = f_{\text{in}}$$

---

## 3.2 Full-Wave Center-Tap Rectifier

To utilize both half-cycles of the AC supply and significantly reduce output ripple, a **full-wave rectifier (FWR)** inverts the negative half-cycle so that load current flows in the same direction during both half-cycles.

The **center-tap full-wave rectifier** uses a transformer whose secondary winding is tapped exactly at its electrical midpoint (connected to circuit ground) and two diodes $D_1$ and $D_2$. Each half of the secondary winding develops an equal voltage $v_s(\theta) = V_m \sin\theta$ with $180^\circ$ relative phase opposition.

![Figure 3.2](./assets/Figure-3.2.png)
> *Figure 3.2: (a) Full-wave center-tap rectifier circuit showing upper and lower secondary voltages $v_s(\theta)$ and diodes $D_1, D_2$, and (b) input secondary voltage, full-wave rectified load voltage $v_L(\theta)$, and reverse voltage across $D_1$ reaching $-2V_m$.*

### Circuit Operation
1. **Positive Half-Cycle ($0 < \theta < \pi$):** Upper terminal $A$ is positive ($+v_s$) and lower terminal $B$ is negative ($-v_s$) relative to the grounded center tap. Diode $D_1$ is forward-biased (ON) while $D_2$ is reverse-biased (OFF). Current flows through $D_1$ and down through $R_L$:
   $$v_L(\theta) = V_m \sin\theta, \qquad i_L(\theta) = I_m \sin\theta$$
   During this half-cycle, the reverse voltage across OFF diode $D_2$ is the sum of both half-windings: $v_{D2}(\theta) = -2V_m \sin\theta$.

2. **Negative Half-Cycle ($\pi < \theta < 2\pi$):** Polarities reverse: terminal $B$ becomes positive relative to the center tap while terminal $A$ becomes negative. Diode $D_2$ turns ON and $D_1$ turns OFF, driving current through $R_L$ in the **same downward direction**:
   $$v_L(\theta) = -V_m \sin\theta = V_m |\sin\theta|$$

3. **Output Ripple Frequency:** Because two identical output pulses occur per input cycle, the fundamental ripple frequency doubles:
   $$f_{\text{ripple}} = 2 f_{\text{in}}$$

---

## 3.3 Full-Wave Bridge Rectifier

The **full-wave bridge rectifier** eliminates the bulky, expensive center-tapped transformer by arranging four diodes ($D_1, D_2, D_3, D_4$) in a closed Wheatstone-bridge configuration across a standard two-terminal secondary winding $v_s(\theta) = V_m \sin\theta$.

![Figure 3.3](./assets/Figure-3.3.png)
> *Figure 3.3: (a) Full-wave bridge rectifier circuit with four diodes $D_1\text{–}D_4$, highlighting current conduction paths for positive ($D_1, D_2$ ON) and negative ($D_3, D_4$ ON) half-cycles, and (b) resulting full-wave load voltage $v_L(\theta)$ and diode reverse voltage $v_{D3}(\theta)$ bounded by $-V_m$.*

### Circuit Operation
1. **Positive Half-Cycle ($0 < \theta < \pi$, top terminal positive):** Diodes $D_1$ and $D_2$ are forward-biased and conduct in series with $R_L$, while $D_3$ and $D_4$ are reverse-biased (OFF). Current flows from the top secondary terminal $\rightarrow D_1 \rightarrow R_L \rightarrow D_2 \rightarrow$ bottom secondary terminal.
2. **Negative Half-Cycle ($\pi < \theta < 2\pi$, bottom terminal positive):** Diodes $D_3$ and $D_4$ are forward-biased and conduct in series with $R_L$, while $D_1$ and $D_2$ are reverse-biased (OFF). Current flows from the bottom secondary terminal $\rightarrow D_3 \rightarrow R_L \rightarrow D_4 \rightarrow$ top secondary terminal, maintaining identical polarity across $R_L$.
3. **Output Ripple Frequency:** As with the center-tap topology, $f_{\text{ripple}} = 2 f_{\text{in}}$.

---

## 3.4 Average (DC) Value of Output

The **average (DC) value** of a periodic waveform $v_L(\theta)$ with period $T_\theta$ is its time-averaged mean over one complete cycle:

$$V_{\text{dc}} = \frac{1}{T_\theta} \int_0^{T_\theta} v_L(\theta)\,d\theta$$

### 1. Half-Wave Rectifier ($T_\theta = 2\pi$)
For $v_L(\theta) = V_m \sin\theta$ on $[0, \pi]$ and $0$ on $[\pi, 2\pi]$:

$$V_{\text{dc}} = \frac{1}{2\pi} \int_0^{\pi} V_m \sin\theta\,d\theta = \frac{V_m}{2\pi} \Big[ -\cos\theta \Big]_0^{\pi} = \frac{V_m}{2\pi} (1 - (-1)) = \frac{V_m}{\pi} \approx 0.318\,V_m$$

Correspondingly, the average DC load current is:

$$I_{\text{dc}} = \frac{V_{\text{dc}}}{R_L} = \frac{I_m}{\pi} \approx 0.318\,I_m$$

### 2. Full-Wave Rectifier — Center-Tap & Bridge ($T_\theta = \pi$)
Because both half-cycles are identical with period $\pi$:

$$V_{\text{dc}} = \frac{1}{\pi} \int_0^{\pi} V_m \sin\theta\,d\theta = \frac{V_m}{\pi} \Big[ -\cos\theta \Big]_0^{\pi} = \frac{2 V_m}{\pi} \approx 0.6366\,V_m$$

Correspondingly, the average DC load current is:

$$I_{\text{dc}} = \frac{V_{\text{dc}}}{R_L} = \frac{2 I_m}{\pi} \approx 0.6366\,I_m$$

---

## 3.5 RMS Value of Output

The **root-mean-square (RMS) value** measures the effective heating or total power-delivering capability of the rectified waveform:

$$V_{\text{rms}} = \sqrt{ \frac{1}{T_\theta} \int_0^{T_\theta} v_L^2(\theta)\,d\theta }$$

### 1. Half-Wave Rectifier ($T_\theta = 2\pi$)
Using the trigonometric identity $\sin^2\theta = \frac{1 - \cos(2\theta)}{2}$:

$$V_{\text{rms}} = \sqrt{ \frac{1}{2\pi} \int_0^{\pi} V_m^2 \sin^2\theta\,d\theta } = \sqrt{ \frac{V_m^2}{4\pi} \int_0^{\pi} (1 - \cos 2\theta)\,d\theta } = \sqrt{ \frac{V_m^2}{4\pi} \left[ \theta - \frac{\sin 2\theta}{2} \right]_0^{\pi} } = \sqrt{ \frac{V_m^2}{4} } = \frac{V_m}{2} = 0.5\,V_m$$

And the RMS load current is:

$$I_{\text{rms}} = \frac{I_m}{2} = 0.5\,I_m$$

### 2. Full-Wave Rectifier — Center-Tap & Bridge ($T_\theta = \pi$)
Since $v_L^2(\theta) = V_m^2 \sin^2\theta$ over every half-cycle of length $\pi$, the mean-square value is identical to that of a full sinusoid:

$$V_{\text{rms}} = \sqrt{ \frac{1}{\pi} \int_0^{\pi} V_m^2 \sin^2\theta\,d\theta } = \sqrt{ \frac{V_m^2}{2\pi} (\pi) } = \frac{V_m}{\sqrt{2}} \approx 0.7071\,V_m$$

And the RMS load current is:

$$I_{\text{rms}} = \frac{I_m}{\sqrt{2}} \approx 0.7071\,I_m$$

---

## 3.6 Form Factor

The **form factor ($\text{FF}$)** is a dimensionless measure of waveform shape defined as the ratio of the RMS value to the average (DC) value of the rectified output:

$$\text{FF} = \frac{V_{\text{rms}}}{V_{\text{dc}}} = \frac{I_{\text{rms}}}{I_{\text{dc}}}$$

- **Pure DC Waveform:** $\text{FF} = 1$ (minimum possible value).
- **Half-Wave Rectifier:**
  $$\text{FF}_{\text{HWR}} = \frac{V_m / 2}{V_m / \pi} = \frac{\pi}{2} \approx 1.571$$
- **Full-Wave Rectifier:**
  $$\text{FF}_{\text{FWR}} = \frac{V_m / \sqrt{2}}{2 V_m / \pi} = \frac{\pi}{2\sqrt{2}} \approx 1.111$$

---

## 3.7 Ripple Factor

Any pulsating DC output $v_L(t)$ can be decomposed into its desired steady DC component $V_{\text{dc}}$ and an undesired time-varying AC ripple component $v_{\text{ac}}(t)$:

$$v_L(t) = V_{\text{dc}} + v_{\text{ac}}(t)$$

Because $V_{\text{dc}}$ and $v_{\text{ac}}(t)$ are orthogonal over a period, their RMS values add in quadrature:

$$V_{\text{rms}}^2 = V_{\text{dc}}^2 + V_{\text{ac,rms}}^2 \implies V_{\text{ac,rms}} = \sqrt{V_{\text{rms}}^2 - V_{\text{dc}}^2}$$

The **ripple factor ($\gamma$ or $r$)** quantifies the purity of the DC output as the ratio of the RMS value of the AC ripple component to the DC component:

$$\gamma = \frac{V_{\text{ac,rms}}}{V_{\text{dc}}} = \frac{\sqrt{V_{\text{rms}}^2 - V_{\text{dc}}^2}}{V_{\text{dc}}} = \sqrt{\left(\frac{V_{\text{rms}}}{V_{\text{dc}}}\right)^2 - 1} = \sqrt{\text{FF}^2 - 1}$$

### Evaluation for Half-Wave and Full-Wave Rectifiers
1. **Half-Wave Rectifier:**
   $$\gamma_{\text{HWR}} = \sqrt{\left(\frac{\pi}{2}\right)^2 - 1} = \sqrt{2.4674 - 1} = \sqrt{1.4674} \approx 1.211 \quad (121.1\%)$$
   *(Notice that in an unfiltered half-wave rectifier, the AC ripple voltage actually exceeds the DC output voltage!)*

2. **Full-Wave Rectifier:**
   $$\gamma_{\text{FWR}} = \sqrt{\left(\frac{\pi}{2\sqrt{2}}\right)^2 - 1} = \sqrt{1.2337 - 1} = \sqrt{0.2337} \approx 0.4834 \quad (48.3\%)$$

---

## 3.8 Rectification Efficiency

The **rectification efficiency ($\eta_r$)** is defined as the ratio of the useful DC output power delivered to the load ($P_{\text{dc}}$) to the total AC input power supplied by the transformer secondary ($P_{\text{ac}}$):

$$\eta_r = \frac{P_{\text{dc}}}{P_{\text{ac}}} \times 100\%$$

For ideal diodes and zero transformer winding resistance, the total AC power delivered to the load is $P_{\text{ac}} = I_{\text{rms}}^2 R_L$ while $P_{\text{dc}} = I_{\text{dc}}^2 R_L$, yielding:

$$\eta_r = \frac{I_{\text{dc}}^2 R_L}{I_{\text{rms}}^2 R_L} = \left(\frac{I_{\text{dc}}}{I_{\text{rms}}}\right)^2 = \frac{1}{\text{FF}^2} = \frac{1}{1 + \gamma^2}$$

1. **Maximum Theoretical Efficiency of Half-Wave Rectifier:**
   $$\eta_{r,\text{HWR}} = \frac{(I_m / \pi)^2}{(I_m / 2)^2} = \frac{4}{\pi^2} \approx 0.4053 \quad (40.53\%)$$

2. **Maximum Theoretical Efficiency of Full-Wave Rectifier:**
   $$\eta_{r,\text{FWR}} = \frac{(2 I_m / \pi)^2}{(I_m / \sqrt{2})^2} = \frac{8}{\pi^2} \approx 0.8106 \quad (81.06\%)$$

---

## 3.9 Peak Inverse Voltage (PIV)

The **Peak Inverse Voltage (PIV)** (or **Peak Repetitive Reverse Voltage $V_{\text{RRM}}$**) is the maximum reverse-bias voltage that a non-conducting diode must withstand during the blocking portion of the AC cycle without entering breakdown.

1. **Half-Wave Rectifier:**
   During the negative half-cycle ($v_s = -V_m$), the diode is open and $v_L = 0$. By KVL, the entire secondary peak voltage appears across the diode:
   $$\text{PIV}_{\text{HWR}} = V_m$$

2. **Full-Wave Center-Tap Rectifier:**
   When $D_1$ conducts at the positive peak ($v_A = +V_m$ with respect to the center tap), the cathode of $D_2$ is held at $+V_m$ (the load voltage), while the anode of $D_2$ is at terminal $B$ ($v_B = -V_m$). Thus, the reverse voltage across $D_2$ is:
   $$\text{PIV}_{\text{CT}} = V_m - (-V_m) = 2 V_m$$
   *(For the same DC output voltage $V_{\text{dc}}$, a center-tap rectifier requires diodes with **twice** the PIV rating of a bridge or half-wave rectifier.)*

3. **Full-Wave Bridge Rectifier:**
   When $D_1$ and $D_2$ conduct at the positive peak ($v_s = +V_m$), the cathode of $D_3$ is connected via $D_1$ to the positive secondary terminal ($+V_m$) while its anode is connected to the negative secondary terminal ($0\text{ V}$ reference). Therefore, each OFF diode only experiences the single-winding peak voltage:
   $$\text{PIV}_{\text{Bridge}} = V_m$$

---


![Figure 3.6](./assets/Figure-3.6.png)
> *Figure 3.6: Peak Inverse Voltage (PIV) stress across reverse-biased diodes in half-wave ($V_m$), center-tapped full-wave ($2V_m$), and bridge full-wave ($V_m$) rectifiers.*

## 3.10 Transformer Utilization Factor

The **Transformer Utilization Factor ($\text{TUF}$)** measures how effectively the transformer VA rating is utilized to deliver useful DC power to the load:

$$\text{TUF} = \frac{P_{\text{dc}}}{\text{VA}_{\text{rated}}}$$

where $\text{VA}_{\text{rated}} = V_{s,\text{rms}} I_{s,\text{rms}}$ is the apparent power rating of the transformer secondary winding (or the average of primary and secondary VA ratings when the primary and secondary currents have different waveforms).

### 1. Half-Wave Rectifier
- $P_{\text{dc}} = I_{\text{dc}}^2 R_L = \left(\frac{I_m}{\pi}\right)^2 R_L = \frac{V_m^2}{\pi^2 R_L}$
- Secondary RMS voltage $V_{s,\text{rms}} = \frac{V_m}{\sqrt{2}}$ and secondary RMS current $I_{s,\text{rms}} = \frac{I_m}{2} = \frac{V_m}{2 R_L}$.
- Secondary VA rating: $\text{VA}_{\text{sec}} = \left(\frac{V_m}{\sqrt{2}}\right)\left(\frac{V_m}{2 R_L}\right) = \frac{V_m^2}{2\sqrt{2}\,R_L}$.
- Thus:
  $$\text{TUF}_{\text{HWR}} = \frac{V_m^2 / (\pi^2 R_L)}{V_m^2 / (2\sqrt{2}\,R_L)} = \frac{2\sqrt{2}}{\pi^2} \approx 0.2865 \quad (28.7\%)$$
  *(In addition, the unidirectional DC current $I_{\text{dc}}$ flowing through the HWR secondary causes magnetic core saturation in the transformer.)*

### 2. Full-Wave Center-Tap Rectifier
In a center-tap transformer, each half of the secondary winding conducts for only half of the cycle (like a half-wave rectifier), whereas the primary winding carries current during both half-cycles (a pure AC sinusoid):
- $\text{TUF}_{\text{secondary}} = 2 \times 0.2865 = 0.573$ (since two half-windings each deliver half the DC power).
- $\text{TUF}_{\text{primary}} = \eta_{r,\text{FWR}} = 0.8106$.
- Overall effective transformer utilization factor (average of primary and secondary):
  $$\text{TUF}_{\text{CT}} = \frac{\text{TUF}_{\text{primary}} + \text{TUF}_{\text{secondary}}}{2} = \frac{0.8106 + 0.5730}{2} \approx 0.692 \quad (69.2\%)$$

### 3. Full-Wave Bridge Rectifier
In a bridge rectifier, the entire secondary winding carries bidirectional sinusoidal current during **both** half-cycles ($I_{s,\text{rms}} = I_m / \sqrt{2}$, $V_{s,\text{rms}} = V_m / \sqrt{2}$), eliminating core saturation and maximizing transformer utilization:

$$\text{TUF}_{\text{Bridge}} = \frac{P_{\text{dc}}}{V_{s,\text{rms}} I_{s,\text{rms}}} = \frac{2 V_m^2 / (\pi^2 R_L)}{(V_m / \sqrt{2})(V_m / (\sqrt{2} R_L))} = \frac{4}{\pi^2} \text{? Wait: } \frac{(2/\pi)^2}{(1/\sqrt{2})^2} = \frac{8}{\pi^2} \approx 0.8106 \quad (81.1\%)$$

*(Note: Because $P_{\text{dc}} = I_{\text{dc}}^2 R_L = \frac{4 V_m^2}{\pi^2 R_L}$ and $\text{VA}_{\text{sec}} = \frac{V_m^2}{2 R_L}$, the ratio is $\frac{4/\pi^2}{1/2} = \frac{8}{\pi^2} \approx 0.8106$.)*

---

## 3.11 Effect of Diode Forward Drop on Rectifier Output

When accounting for the constant forward cut-in voltage drop $V_\gamma$ ($\approx 0.7\text{ V}$ for Silicon) of each conducting diode, the diode does not turn ON until the instantaneous secondary voltage exceeds the total barrier drop along the current loop.

![Figure 3.4](./assets/Figure-3.4.png)
> *Figure 3.4: Effect of diode forward threshold drop $V_\gamma$ on full-wave bridge rectifier output: conduction occurs only when $|v_s(\theta)| > 2V_\gamma$ (between conduction angles $\theta_1$ and $\pi - \theta_1$), reducing the peak output voltage to $V_m - 2V_\gamma$ and creating zero-voltage dead zones.*

1. **Half-Wave and Full-Wave Center-Tap Rectifiers (1 Diode in Series):**
   - Conduction occurs only when $V_m \sin\theta > V_\gamma$, i.e., for $\theta_1 < \theta < \pi - \theta_1$, where $\theta_1 = \arcsin\left(\frac{V_\gamma}{V_m}\right)$.
   - Peak output voltage: $V_{L,\text{peak}} = V_m - V_\gamma$.
   - Approximate average DC output voltage (for $V_m \gg V_\gamma$):
     $$V_{\text{dc,HWR}} \approx \frac{V_m}{\pi} - \frac{V_\gamma}{2}, \qquad V_{\text{dc,CT}} \approx \frac{2 V_m}{\pi} - V_\gamma$$

2. **Full-Wave Bridge Rectifier (2 Diodes in Series per Half-Cycle):**
   - Because two diodes conduct simultaneously in series during every half-cycle, the total forward voltage drop is $2 V_\gamma$ ($\approx 1.4\text{ V}$ for Silicon).
   - Conduction occurs only when $|V_m \sin\theta| > 2 V_\gamma$, with $\theta_1 = \arcsin\left(\frac{2 V_\gamma}{V_m}\right)$.
   - Peak output voltage: $V_{L,\text{peak}} = V_m - 2 V_\gamma$.
   - Approximate average DC output voltage (for $V_m \gg 2 V_\gamma$):
     $$V_{\text{dc,Bridge}} \approx \frac{2 V_m}{\pi} - 2 V_\gamma$$

> [!important] Key Fact
> For low-voltage AC sources (e.g., $V_m < 5\text{ V}$), the $2V_\gamma \approx 1.4\text{ V}$ drop in a Silicon bridge rectifier causes severe voltage loss and waveform dead-band distortion, motivating the use of **Schottky diodes** ($2V_\gamma \approx 0.4\text{–}0.6\text{ V}$) or **op-amp precision rectifiers**.

---

## 3.12 Effect of Transformer and Diode Resistance on Rectifier Output

In a practical rectifier, the transformer secondary winding has resistance $R_s$ (plus reflected primary resistance) and each conducting diode has piecewise-linear forward resistance $r_f$. Let $R_{\text{int}}$ denote the total internal series resistance in the active conduction path:
- **Half-Wave & Center-Tap:** $R_{\text{int}} = R_s + r_f$
- **Bridge Rectifier:** $R_{\text{int}} = R_s + 2 r_f$

Applying KVL during conduction (neglecting $V_\gamma$ or absorbing it into an effective source):

$$v_s(\theta) - V_{\text{drop}} = i_L(\theta)\,(R_{\text{int}} + R_L)$$

The peak load current is reduced to:

$$I_m = \frac{V_m - V_{\text{drop}}}{R_{\text{int}} + R_L}$$

And the DC output voltage across the load becomes a decreasing linear function of DC load current $I_{\text{dc}}$ (**DC load regulation characteristic**):

$$V_{\text{dc}} = I_{\text{dc}} R_L = V_{\text{dc,no-load}} - I_{\text{dc}} R_{\text{int}}$$

where $V_{\text{dc,no-load}} = \frac{V_m}{\pi}$ (HWR) or $\frac{2 V_m}{\pi}$ (FWR). Furthermore, the rectification efficiency decreases by the voltage-divider factor $\frac{R_L}{R_{\text{int}} + R_L}$:

$$\eta_r = \frac{\eta_{r,\text{ideal}}}{1 + \frac{R_{\text{int}}}{R_L}}$$

---


![Figure 3.7](./assets/Figure-3.7.png)
> *Figure 3.7: Effect of transformer winding resistance $R_s$ and diode forward resistance $r_f$ reducing peak and DC rectifier output voltage under load.*

## 3.13 Rectifier with Resistive Load

When a rectifier drives a **purely resistive load ($R_L$)**, energy is neither stored nor released by the load. Consequently:
1. The load current waveform $i_L(\theta) = \frac{v_L(\theta)}{R_L}$ is an exact scaled replica of the load voltage waveform $v_L(\theta)$ and is in **zero phase shift** with $v_s(\theta)$.
2. In a half-wave rectifier, current conduction starts at $\theta = 0$ and naturally extinguishes at $\theta = \pi$ when $v_s(\theta)$ crosses zero.
3. In a full-wave rectifier, current commutation between diode pairs occurs instantaneously at $\theta = 0, \pi, 2\pi, \dots$.

---

## 3.14 Rectifier with Inductive Load

Practical loads such as DC motor armatures, relay coils, solenoids, and choke-input filters contain significant inductance $L$ in series with resistance $R_L$ ($Z_L = R_L + j\omega L$). Because an inductor opposes sudden changes in current ($v_L = L \frac{di_L}{dt}$) and stores magnetic energy $\frac{1}{2} L i_L^2$, the conduction behavior changes fundamentally.

![Figure 3.5](./assets/Figure-3.5.png)
> *Figure 3.5: Half-wave rectifier with inductive ($R_L\text{-}L$) load: (a) circuit without and with a freewheeling diode $D_{\text{FW}}$, (b) delayed current peak and conduction extending past $\pi$ up to extinction angle $\beta > \pi$ causing a negative excursion in $v_L(\theta)$ without $D_{\text{FW}}$, and (c) clamping of negative load voltage to zero when $D_{\text{FW}}$ is added.*

### 1. Half-Wave Rectifier with $R_L\text{-}L$ Load (Without Freewheeling Diode)
During conduction, KVL yields the first-order linear differential equation:

$$L \frac{di_L}{dt} + R_L i_L = V_m \sin(\omega t), \qquad i_L(0) = 0$$

Solving this ODE gives the instantaneous load current:

$$i_L(\theta) = \frac{V_m}{|Z|} \left[ \sin(\theta - \phi) + \sin\phi \, e^{-\frac{\theta}{\tan\phi}} \right], \qquad 0 \le \theta \le \beta$$

where $|Z| = \sqrt{R_L^2 + (\omega L)^2}$ and $\phi = \arctan\left(\frac{\omega L}{R_L}\right)$ is the load impedance angle.

- **Delayed Extinction Angle ($\beta > \pi$):** At $\theta = \pi$, although the supply voltage $v_s(\theta)$ drops to zero and turns negative, the stored magnetic energy in $L$ forces $i_L(\theta)$ to remain positive! Because the diode cannot turn OFF while $i_L > 0$, the diode stays forward-biased into the negative half-cycle until $i_L(\beta) = 0$ at the **extinction angle** $\beta \in (\pi, 2\pi)$.
- **Reduction in Average DC Voltage:** During the interval $\pi < \theta < \beta$, the load voltage is **negative** ($v_L(\theta) = V_m \sin\theta < 0$), reducing the net average DC output voltage to:
  $$V_{\text{dc}} = \frac{1}{2\pi} \int_0^{\beta} V_m \sin\theta\,d\theta = \frac{V_m}{2\pi} (1 - \cos\beta) < \frac{V_m}{\pi}$$

### 2. Effect of a Freewheeling (Flyback) Diode ($D_{\text{FW}}$)
Placing a **freewheeling diode** $D_{\text{FW}}$ in anti-parallel across the $R_L\text{-}L$ load prevents $v_L(\theta)$ from ever swinging negative:
- At $\theta = \pi$, the instant $v_s(\theta)$ attempts to go negative, $D_{\text{FW}}$ becomes forward-biased while the main rectifier diode $D$ turns OFF.
- The inductive load current circulates ("freewheels") continuously through the closed $L\text{-}R_L\text{-}D_{\text{FW}}$ loop, decaying exponentially as $i_L(\theta) = I_L(\pi) e^{-(\theta - \pi)/\tan\phi}$ while clamping $v_L(\theta) = 0\text{ V}$.
- This eliminates the negative voltage excursion, restores $V_{\text{dc}} = \frac{V_m}{\pi}$, reduces current ripple, and protects the main diode from inductive voltage spikes.

### 3. Full-Wave Rectifier with Highly Inductive Load ($\omega L \gg R_L$)
In a full-wave rectifier with large inductance, continuous conduction occurs throughout the entire cycle ($0 \le \theta \le 2\pi$), smoothing the load current into an almost pure ripple-free DC current $I_L \approx I_{\text{dc}} = \frac{2 V_m}{\pi R_L}$, while the load voltage remains the full-wave rectified sinusoid $v_L(\theta) = V_m |\sin\theta|$.

---

## 3.15 Comparison of the Three Rectifier Types

| Parameter / Characteristic | Half-Wave Rectifier | Full-Wave Center-Tap | Full-Wave Bridge |
| :--- | :---: | :---: | :---: |
| **Number of Diodes** | $1$ | $2$ | $4$ |
| **Transformer Requirement** | Standard (2-wire secondary) | Center-tapped (3-wire secondary) | Standard (2-wire secondary) |
| **Average DC Output Voltage ($V_{\text{dc}}$)** | $\dfrac{V_m}{\pi} \approx 0.318\,V_m$ | $\dfrac{2 V_m}{\pi} \approx 0.637\,V_m$ | $\dfrac{2 V_m}{\pi} \approx 0.637\,V_m$ |
| **RMS Output Voltage ($V_{\text{rms}}$)** | $\dfrac{V_m}{2} = 0.500\,V_m$ | $\dfrac{V_m}{\sqrt{2}} \approx 0.707\,V_m$ | $\dfrac{V_m}{\sqrt{2}} \approx 0.707\,V_m$ |
| **Form Factor ($\text{FF}$)** | $\dfrac{\pi}{2} \approx 1.571$ | $\dfrac{\pi}{2\sqrt{2}} \approx 1.111$ | $\dfrac{\pi}{2\sqrt{2}} \approx 1.111$ |
| **Ripple Factor ($\gamma$)** | $1.211$ ($121.1\%$) | $0.483$ ($48.3\%$) | $0.483$ ($48.3\%$) |
| **Max Rectification Efficiency ($\eta_r$)** | $40.53\%$ | $81.06\%$ | $81.06\%$ |
| **Peak Inverse Voltage ($\text{PIV}$)** | $V_m$ | $2 V_m$ | $V_m$ |
| **Transformer Utilization Factor ($\text{TUF}$)** | $0.287$ ($28.7\%$) | $0.692$ ($69.2\%$) | $0.811$ ($81.1\%$) |
| **Fundamental Ripple Frequency** | $f_{\text{in}}$ | $2 f_{\text{in}}$ | $2 f_{\text{in}}$ |
| **Diode Forward Voltage Drop Loss** | $V_\gamma$ ($1$ diode) | $V_\gamma$ ($1$ diode) | $2 V_\gamma$ ($2$ diodes in series) |
| **Transformer Core Saturation** | Yes (DC component in secondary) | No (opposing half-cycle fluxes) | No (bidirectional secondary current) |

---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[02-Special-Purpose-Diodes|← Previous]] | [[04-Rectifier-Filters|Next →]] | [[CHEATSHEET|Cheat Sheet]]
