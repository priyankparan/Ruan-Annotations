---
subject: "Analog Electronics"
topic: 22
status: figures-pending
tags:
  - ec
  - analog-electronics
---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[21-Sinusoidal-Oscillators|← Previous]] | [[23-Operational-Amplifier-Fundamentals-and-Linear-IC-Applications|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 22. Tuned Amplifiers

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Tuned Amplifiers))
    RF Selectivity and Tank Physics
      Need for Tuned Amplifiers
      Parallel Resonant LC Circuit
    Tuned Amplifier Topologies
      Single-Tuned Amplifier
      Double-Tuned Amplifier
      Stagger-Tuned Amplifier
      Synchronously Tuned Cascaded Stages
    High-Frequency Stability
      "Reverse Feedback Instability $$C_{bc},\; C_{gd}$$"
      Hazeltine and Rice Neutralization
```

## 22.1 Need for Tuned Amplifiers in RF Circuits and Selectivity Requirements

In radio-frequency ($\text{RF}$) and intermediate-frequency ($\text{IF}$) communication receivers (such as AM/FM radios, radar front ends, and wireless transceivers), an antenna captures thousands of simultaneous radio signals spanning a wide spectrum alongside broadband thermal noise. A wideband RC-coupled amplifier would amplify all signals and noise indiscriminately, saturating subsequent stages and destroying signal-to-noise ratio ($\text{SNR}$).

A **tuned amplifier** (or **narrowband bandpass amplifier**) replaces the broadband resistive collector/drain load ($R_C$ or $R_D$) with a **frequency-selective parallel resonant $LC$ tank circuit** tuned to a desired carrier center frequency $f_0$.

### Core Requirements of RF/IF Tuned Amplifiers
1. **High Selectivity (Adjacent-Channel Rejection):** The amplifier must provide high gain within a narrow passband $\text{BW}$ centered at $f_0$ while sharply attenuating out-of-band frequencies and adjacent channels.
2. **Controlled Passband Flatness:** For modulated signals (such as FM or wide-channel digital waveforms), the passband around $f_0$ should remain relatively flat so sidebands are not attenuated unevenly.
3. **High Gain-Bandwidth Efficiency:** At RF frequencies ($100\text{ kHz}$ to hundreds of $\text{MHz}$), stray and transistor junction capacitances ($C_{be}, C_{bc}$ or $C_{gs}, C_{gd}$) are absorbed directly into the tank capacitance $C$, turning parasitic capacitances into useful tuning elements rather than bandwidth limiters.
4. **Unconditional Stability:** Must suppress potential self-oscillation caused by internal reverse feedback capacitance ($C_{bc}$ or $C_{gd}$) when both input and output ports are tuned to the same frequency.

---

## 22.2 Parallel Resonant LC Circuit Characteristics: Resonant Frequency, Q-Factor, Bandwidth, Impedance at Resonance

A practical parallel resonant tank consists of an inductor $L$ (with internal winding series resistance $r_s$) connected in parallel with a tuning capacitor $C$ (and external shunt damping/load resistance $R_L$).

![Figure 22.1](./assets/Figure-22.1.png)
> *Figure 22.1: (a) Practical parallel resonant $LC$ tank circuit showing inductor series loss resistance $r_s$, equivalent parallel loss resistance $R_p$, and tuning capacitance $C$; (b) normalized impedance magnitude $|Z(jf)|/R_p$ and phase $\angle Z(jf)$ versus frequency illustrating resonant frequency $f_0$ and $-3\text{ dB}$ bandwidth $\text{BW} = f_0/Q$.*

### 1. Resonant Frequency ($\omega_0, f_0$)
For a high-quality coil ($Q_0 = \frac{\omega_0 L}{r_s} \gg 1$, typically $Q_0 > 10$), the series inductor branch $(r_s + j\omega L)$ transforms at resonance into an equivalent parallel inductance $L_p \approx L$ in parallel with an **equivalent parallel tank loss resistance** $R_p$:

$$R_p = \frac{L}{C r_s} = Q_0 \omega_0 L = \frac{Q_0}{\omega_0 C} = Q_0^2 r_s$$

Resonance occurs when the inductive and capacitive susceptances cancel ($\text{Im}[Y(j\omega_0)] = 0$), yielding the **resonant frequency**:

$$\omega_0 = \frac{1}{\sqrt{L C}}, \qquad f_0 = \frac{1}{2\pi \sqrt{L C}}$$

### 2. Impedance at Resonance ($Z(\omega_0)$)
At $\omega = \omega_0$, the reactive currents in $L$ and $C$ are equal in magnitude and $180^\circ$ out of phase, circulating inside the tank loop. Consequently, the external terminal impedance becomes **purely resistive and reaches its maximum possible value**:

$$Z_{\max} = Z(j\omega_0) = R_p \parallel R_{\text{ext}} = R_{\text{eq}}$$

* **Below Resonance ($\omega < \omega_0$):** Inductive branch dominates ($X_L < X_C$); the tank behaves **inductively** ($\angle Z > 0$).
* **At Resonance ($\omega = \omega_0$):** Purely **resistive** ($\angle Z = 0^\circ$).
* **Above Resonance ($\omega > \omega_0$):** Capacitive branch dominates ($X_C < X_L$); the tank behaves **capacitively** ($\angle Z < 0$).

### 3. Loaded Quality Factor ($Q_L$) and $-3\text{ dB}$ Bandwidth ($\text{BW}$)
When the tank is connected to an external source/transistor output resistance $r_o$ and external load resistance $R_L$, the total effective parallel damping resistance is $R_{\text{eq}} = R_p \parallel r_o \parallel R_L$. The **loaded quality factor** $Q_L$ (often written simply $Q$) is:

$$Q_L = \frac{R_{\text{eq}}}{\omega_0 L} = \omega_0 R_{\text{eq}} C = R_{\text{eq}} \sqrt{\frac{C}{L}}$$

Expressing the tank impedance $Z(j\omega)$ near resonance in terms of the fractional detuning $\delta = \frac{\omega - \omega_0}{\omega_0} = \frac{f - f_0}{f_0}$ ($\vert{}\delta\vert{} \ll 1$):

$$Z(j\omega) = \frac{1}{\frac{1}{R_{\text{eq}}} + j\left(\omega C - \frac{1}{\omega L}\right)} \approx \frac{R_{\text{eq}}}{1 + j Q_L \left(\frac{\omega}{\omega_0} - \frac{\omega_0}{\omega}\right)} \approx \frac{R_{\text{eq}}}{1 + j 2 Q_L \delta}$$

Setting $\vert{}Z(j\omega)\vert{} = \frac{R_{\text{eq}}}{\sqrt{2}}$ ($-3\text{ dB}$ half-power points) gives $2 Q_L \vert{}\delta\vert{} = 1 \implies \vert{}f - f_0\vert{} = \frac{f_0}{2 Q_L}$, yielding the **$-3\text{ dB}$ bandwidth**:

$$\text{BW} = f_2 - f_1 = \frac{f_0}{Q_L} = \frac{1}{2\pi R_{\text{eq}} C}$$

> [!important] Key Fact
> Higher $Q_L$ produces a narrower bandwidth $\text{BW}$ and sharper frequency selectivity.

---

## 22.3 Single-Tuned Amplifier: Circuit, Equivalent Model, Frequency Response, Gain-Bandwidth Product

A **single-tuned amplifier** uses a single BJT (or FET) biased in the active/saturation region with **one parallel resonant $LC$ tank circuit** as its collector (or drain) load. To prevent heavy loading of the tank by a low-impedance next stage ($r_{\pi 2}$ or $R_L$), the tank coil is frequently tapped (auto-transformer coupling) or coupled via a secondary winding of turns ratio $N_1 : N_2$.

![Figure 22.2](./assets/Figure-22.2.png)
> *Figure 22.2: (a) Single-tuned BJT amplifier with transformer-coupled tank load ($N_1 : N_2$), and (b) simplified high-frequency small-signal equivalent circuit showing total parallel tank resistance $R_{\text{eq}}$ and total tank capacitance $C_{\text{eq}}$.*

### Small-Signal Equivalent Model and Gain Derivation

Referring all resistances and capacitances across the primary tank winding:
* **Total Effective Parallel Resistance ($R_{\text{eq}}$):**
  $$R_{\text{eq}} = r_o \parallel R_p \parallel \left(\frac{N_1}{N_2}\right)^2 R_L$$
* **Total Effective Tank Capacitance ($C_{\text{eq}}$):**
  $$C_{\text{eq}} = C + C_{\text{out}} + \left(\frac{N_2}{N_1}\right)^2 C_{\text{in},2}$$

1. **Frequency-Dependent Voltage Gain ($A_v(j\omega)$):**
   With transconductance $g_m$ and secondary turns ratio $n = N_2 / N_1$, the voltage gain across the tank (and secondary load) is:
   $$A_v(j\omega) = -g_m n \, Z(j\omega) = \frac{-g_m n R_{\text{eq}}}{1 + j Q_L \left(\frac{\omega}{\omega_0} - \frac{\omega_0}{\omega}\right)}$$

2. **Maximum Voltage Gain at Resonance ($A_{v0}$):**
   At $\omega = \omega_0$, $Z(j\omega_0) = R_{\text{eq}}$, giving peak midband gain:
   $$A_{v0} = -g_m n R_{\text{eq}} \quad (\text{or } -g_m R_{\text{eq}} \text{ for } n = 1)$$

3. **Gain-Bandwidth Product ($\text{GBW}$):**
   Multiplying the resonant voltage gain magnitude $\vert{}A_{v0}\vert{} = g_m R_{\text{eq}}$ (for $n = 1$) by the $-3\text{ dB}$ bandwidth $\text{BW} = \frac{1}{2\pi R_{\text{eq}} C_{\text{eq}}}$ eliminates $R_{\text{eq}}$:
   $$\text{GBW} = \vert{}A_{v0}\vert{} \cdot \text{BW} = (g_m R_{\text{eq}}) \left(\frac{1}{2\pi R_{\text{eq}} C_{\text{eq}}}\right) = \frac{g_m}{2\pi C_{\text{eq}}}$$
   **Key Fact:** Just as in low-pass amplifiers, $\text{GBW}$ is fixed by $g_m$ and $C_{\text{eq}}$—increasing $R_{\text{eq}}$ (higher $Q_L$) increases resonant gain $A_{v0}$ while narrowing bandwidth $\text{BW}$ proportionally.

---

## 22.4 Double-Tuned Amplifier: Circuit, Critical Coupling, Loose Coupling, Over-Coupling, Gain-Bandwidth Improvement

A single-tuned amplifier suffers from a rounded, peaked passband and gradual skirts that either attenuate sidebands or admit adjacent-channel interference. A **double-tuned amplifier** uses **two inductively (or capacitively) coupled resonant $LC$ circuits**—a primary tank ($L_1, C_1$) at the collector/drain of Stage 1 and a secondary tank ($L_2, C_2$) feeding Stage 2, both tuned to the **exact same center frequency** $f_0 = \frac{1}{2\pi\sqrt{L_1 C_1}} = \frac{1}{2\pi\sqrt{L_2 C_2}}$ and linked via mutual inductance $M = k\sqrt{L_1 L_2}$, where $k \in (0, 1)$ is the **coefficient of coupling**.

![Figure 22.3](./assets/Figure-22.3.png)
> *Figure 22.3: (a) Double-tuned inductively coupled RF/IF amplifier stage with coupling coefficient $k = M/\sqrt{L_1 L_2}$, and (b) frequency response curves illustrating under-coupled ($k < k_c$), critically coupled ($k = k_c$, maximally flat), and over-coupled ($k > k_c$, double-humped) regimes.*

### Three Coupling Regimes ($Q_1 = Q_2 = Q$)

For two identical tuned circuits each with quality factor $Q$, define the **critical coupling coefficient** $k_c$:

$$k_c = \frac{1}{\sqrt{Q_1 Q_2}} = \frac{1}{Q}$$

1. **Loose Coupling (Under-Coupled: $k < k_c$, i.e., $k Q < 1$):**
   * Reflected impedance from the secondary into the primary is smaller than primary tank resistance.
   * Output response exhibits a **single rounded peak** at $f_0$ with amplitude smaller than the maximum achievable value and a narrow bandwidth.

2. **Critical Coupling ($k = k_c = \frac{1}{Q}$, i.e., $k Q = 1$):**
   * Reflected resistance from the secondary exactly matches the primary tank resistance (**maximum power transfer**).
   * Output gain reaches its **maximum possible peak amplitude** at $f_0$ with a **maximally flat (Butterworth-like) passband** (zero ripple at $f_0$) and steeper roll-off skirts than a single-tuned stage.

3. **Over-Coupling ($k > k_c$, i.e., $k Q > 1$):**
   * Strong mutual inductance splits the single resonant peak into **two symmetrical humps** located at lower and upper peak frequencies $f_1, f_2$ flanking a shallow valley at $f_0$:
     $$f_{1,2} \approx f_0 \left( 1 \pm \frac{1}{2}\sqrt{k^2 - \frac{1}{Q^2}} \right)$$
   * **Gain-Bandwidth Advantage:** Slightly over-coupled double-tuned stages ($k \approx 1.2\,k_c$ to $1.5\,k_c$) achieve a wide, nearly flat passband with very steep skirts—boosting the **Gain-Bandwidth Product by up to $\sqrt{2}$ ($1.414\times$) to $2\times$** over a single-tuned amplifier—making them standard in AM/FM IF strips ($455\text{ kHz}$ and $10.7\text{ MHz}$).

---

## 22.5 Stagger-Tuned Amplifier: Concept, Passband Flattening, Bandwidth Extension

When building wide-bandwidth RF/IF amplifiers (such as radar or television IF amplifiers requiring several megahertz of flat passband), cascading identically tuned stages shrinks bandwidth drastically. **Stagger tuning** solves this by cascading two or more single-tuned stages whose individual resonant frequencies are **deliberately offset (staggered)** slightly above and below the desired center frequency $f_0$.

![Figure 22.4](./assets/Figure-22.4.png)
> *Figure 22.4: Stagger-tuned two-stage amplifier response: individual narrowband single-tuned stages peaked at $f_{01} = f_0 - \Delta f$ and $f_{02} = f_0 + \Delta f$ combine multiplicatively to yield a wide, maximally flat composite bandpass response centered at $f_0$.*

### Two-Stage Maximally Flat (Butterworth) Stagger-Tuned Design

To synthesize an overall maximally flat bandpass response centered at $f_0$ with total $-3\text{ dB}$ bandwidth $\text{BW}$ using two cascaded single-tuned stages:
1. **Individual Stage Center Frequencies ($f_{01}, f_{02}$):**
   Offset symmetrically by $\pm \frac{\text{BW}}{2\sqrt{2}} \approx \pm 0.3535\,\text{BW}$ around $f_0$:
   $$f_{01} = f_0 - \frac{\text{BW}}{2\sqrt{2}}, \qquad f_{02} = f_0 + \frac{\text{BW}}{2\sqrt{2}}$$
2. **Individual Stage Quality Factors ($Q_1 = Q_2 = Q_{\text{stage}}$):**
   Each individual stage is designed with bandwidth $\text{BW}_{\text{stage}} = \frac{\text{BW}}{\sqrt{2}} \approx 0.707\,\text{BW}$, corresponding to:
   $$Q_{\text{stage}} = \frac{f_0}{\text{BW}_{\text{stage}}} = \sqrt{2}\,Q_{\text{overall}}$$
3. **Result:** The individual stage peaks cancel the central dip, producing a **flat-topped passband** with steep $-40\text{ dB/decade}$ skirts and a $\sqrt{2}\times$ wider bandwidth than two synchronously tuned stages—without requiring complex magnetically coupled double-tuned transformers.

---

## 22.6 Instability in Tuned Amplifiers due to Reverse Feedback Capacitance ($C_{bc}$ / $C_{gd}$)

In a high-frequency BJT or MOSFET tuned amplifier where **both** the input (base/gate) and output (collector/drain) circuits contain tuned $LC$ tanks resonant at the same frequency $\omega_0$, the transistor's internal reverse feedback capacitance ($C_\mu = C_{bc}$ in BJT; $C_{gd}$ in MOSFET) provides an unintended feedback path from the high-voltage output tank back to the sensitive input tank.

### Physical Mechanism of Self-Oscillation
1. At frequencies slightly **below resonance** ($\omega < \omega_0$), a parallel $LC$ tank behaves as a **net inductance** ($Z_L = +jX_L$).
2. With an inductive collector/drain load ($+jX_L$), an inductive input tank ($+jX_{\text{in}}$), and the internal feedback capacitor $C_{bc}$ ($-jX_C$) bridging collector and base, the circuit forms a **tuned-collector, tuned-base Colpitts/Hartley-type oscillator loop**!
3. Specifically, the reflected input conductance $G_{\text{in}}$ coupled back from the output tank through $C_{bc}$ becomes **negative** when the output tank is inductive ($\omega < \omega_0$). If this negative conductance exceeds the positive damping conductance of the input tank, the amplifier breaks into **spurious self-oscillation** at $\omega < \omega_0$.

---


![Figure 22.6](./assets/Figure-22.6.png)
> *Figure 22.6: Reverse feedback capacitance ($C_{bc}$ / $C_{gd}$) in a tuned RF amplifier causing input-output coupling and potential self-oscillation.*

## 22.7 Neutralization Techniques: Hazeltine Neutralization and Rice Neutralization

**Neutralization** eliminates the instability caused by internal reverse capacitance $C_{bc}$ (or $C_{gd}$) by introducing an **external neutralizing capacitor** $C_N$ driven by a $180^\circ$ **phase-inverted signal** so that an equal and opposite current cancels the unwanted feedback current flowing through $C_{bc}$ at the base/gate node.

![Figure 22.5](./assets/Figure-22.5.png)
> *Figure 22.5: Neutralization circuits canceling internal reverse capacitance $C_{bc}$: (a) Hazeltine neutralization using a tapped collector tank coil ($L_1, L_2$) and neutralizing capacitor $C_N$, and (b) Rice neutralization using a center-tapped input base tank coil.*

### 1. Hazeltine Neutralization (Collector-Side Phase Inversion — Figure 22.5a)
* **Circuit:** The collector tank coil is tapped (either at its midpoint or an auto-transformer tap with turns ratio $N_1 : N_2$) and bypassed to AC ground at the tap, so the opposite end of the coil develops a voltage $v'_c = -\left(\frac{N_2}{N_1}\right) v_c$ that is $180^\circ$ out of phase with the collector voltage $v_c$.
* **Balance Condition:** Connecting a small neutralizing capacitor $C_N$ from the inverted coil end back to the base cancels the feedback current through $C_{bc}$ ($i_{C_{bc}} + i_{C_N} = 0$) when:
  $$C_N \, \left(\frac{N_2}{N_1}\right) v_c = C_{bc} \, v_c \implies C_N = \left(\frac{N_1}{N_2}\right) C_{bc}$$
  *(For a center-tapped collector coil where $N_1 = N_2$, simply set $C_N = C_{bc}$.)*

### 2. Rice Neutralization (Base-Side Phase Inversion — Figure 22.5b)
* **Circuit:** The input base tank coil is center-tapped to AC ground, producing a $180^\circ$ phase-inverted voltage at its lower end, which connects through $C_N$ directly to the collector.
* **Balance Condition:** For a center-tapped input coil, setting $C_N = C_{bc}$ balances the capacitance bridge between collector and base, isolating the input tank from output voltage swings.

*(Alternative Modern Technique — **Unilateralization / Cascode**): When resistive as well as capacitive reverse feedback is canceled, the technique is termed **unilateralization**; in modern RF ICs, replacing a single CS/CE stage with a **cascode stage** (Section 15.8) naturally isolates output from input without needing external neutralizing coils.*

---

## 22.8 Synchronously Tuned Cascaded Stages

When $n$ identical single-tuned amplifier stages are cascaded in series and **all $n$ stages are tuned to the exact same center frequency $f_0$** (**synchronous tuning**), the overall gain increases exponentially ($A_{v,\text{total}} = A_{v0}^n$), while the overall $-3\text{ dB}$ bandwidth shrinks progressively—just as derived in Section 16.11 for cascaded low-pass stages.

### Derivation of Bandwidth Shrinkage for $n$ Synchronously Tuned Stages

Near resonance ($\vert{}f - f_0\vert{} \ll f_0$), the normalized voltage gain magnitude of a single tuned stage with individual bandwidth $\text{BW}_1 = f_0 / Q_1$ is:

$$\left\vert{} \frac{A_v(jf)}{A_{v0}} \right\vert{} = \frac{1}{\sqrt{1 + \left(\frac{f - f_0}{\text{BW}_1 / 2}\right)^2}}$$

For $n$ identical synchronously tuned stages in cascade, the overall normalized gain magnitude is raised to the $n$-th power:

$$\left\vert{} \frac{A_{v,\text{total}}(jf)}{A_{v0}^n} \right\vert{} = \frac{1}{\left[ 1 + \left(\frac{f - f_0}{\text{BW}_1 / 2}\right)^2 \right]^{n/2}}$$

Setting this overall response equal to $\frac{1}{\sqrt{2}}$ ($-3\text{ dB}$) at the band edges $f - f_0 = \pm \frac{\text{BW}_n}{2}$ gives:

$$\left[ 1 + \left(\frac{\text{BW}_n}{\text{BW}_1}\right)^2 \right]^{n/2} = \sqrt{2} \implies \left(\frac{\text{BW}_n}{\text{BW}_1}\right)^2 = 2^{1/n} - 1$$

Solving for the **overall bandwidth $\text{BW}_n$** of $n$ synchronously tuned stages yields:

$$\text{BW}_n = \text{BW}_1 \sqrt{2^{1/n} - 1}$$

### Comparison of Multistage Tuned Topologies

| Tuned Topology | Tuning Alignment | Passband Shape | Overall Bandwidth ($\text{BW}_n$) | Key Advantage & Trade-Off |
| :--- | :--- | :--- | :--- | :--- |
| **Synchronously Tuned ($n$ stages)** | All tanks tuned to $f_0$ | Sharp single peak; steep skirts | $\text{BW}_1 \sqrt{2^{1/n} - 1}$ (shrinks with $n$) | Simple tuning; suffers severe bandwidth narrowing |
| **Double-Tuned ($k \ge k_c$)** | Primary & secondary at $f_0$ | Flat-topped ($k=k_c$) or double-humped ($k>k_c$) | Up to $\sqrt{2}$ to $2 \times \text{BW}_1$ | High gain-bandwidth product and steep skirt selectivity |
| **Stagger-Tuned ($n = 2$)** | Offset to $f_0 \pm \frac{\text{BW}}{2\sqrt{2}}$ | Maximally flat (Butterworth) | $\sqrt{2} \times \text{BW}_{\text{stage}}$ | Flat passband and wide bandwidth without coupled coils |

---

![Figure 22.7](./assets/Figure-22.7.png)
> *Figure 22.7: Bandwidth shrinkage in $n$ synchronously tuned cascaded stages showing progressive narrowing of $\\text{BW}_n = \\text{BW}_1 \\sqrt{2^{1/n}-1}$.*


[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[21-Sinusoidal-Oscillators|← Previous]] | [[23-Operational-Amplifier-Fundamentals-and-Linear-IC-Applications|Next →]] | [[CHEATSHEET|Cheat Sheet]]
