---
subject: "Analog Electronics"
topic: 4
status: figures-pending
tags:
  - ec
  - analog-electronics
---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[03-Rectifiers|← Previous]] | [[05-Clipper-Circuits|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 4. Rectifier Filters

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Rectifier Filters))
    Capacitor Input Filter
      Charging and Discharging Action
      Peak-to-Peak and RMS Ripple Voltage
      Conduction Angle
      Peak Surge Diode Current
      Load and Capacitance Effects
      Half-Wave vs Full-Wave Ripple
    Inductive and Multi-Stage Filters
      Series Inductor Filter
      LC L-Section Filter
      RC and LC Pi Filters
    Voltage Multipliers
      Half-Wave Voltage Doubler
      Full-Wave Voltage Doubler
      Voltage Tripler and Quadrupler
```

## 4.1 Capacitor Filter

The pulsating DC output of a half-wave or full-wave rectifier contains a large AC ripple component ($\gamma = 1.211$ for HWR and $\gamma = 0.483$ for FWR), making it unsuitable for powering electronic circuits that require a steady DC supply. A **rectifier filter** suppresses these AC harmonics while passing the DC component to the load $R_L$.

The simplest and most widely used filter is the **shunt capacitor filter** (capacitor-input filter), formed by connecting a large electrolytic filter capacitor $C$ directly in parallel with the load resistor $R_L$ across the rectifier output.

![Figure 4.1](./assets/Figure-4.1.png)
> *Figure 4.1: (a) Full-wave bridge rectifier with shunt filter capacitor $C$ and load $R_L$, and (b) filtered output voltage waveform $v_L(t)$ showing rapid capacitor charging up to $V_m$ during the short conduction interval $\Delta t_c$ and slow exponential discharge through $R_L$ during the non-conduction interval.*

### Operating Principle

1. **Charging Phase (Diode ON):** When the rectified secondary voltage $v_s(t)$ exceeds the instantaneous voltage across the capacitor $v_C(t)$, the rectifier diode(s) become forward-biased. Because the forward diode and transformer resistances are very small, $C$ charges rapidly toward the peak secondary voltage $V_p = V_m$ (or $V_m - V_{\text{drop}}$ when accounting for diode cut-in drops), storing electrostatic energy $E = \frac{1}{2} C V_p^2$.
2. **Peak Separation and Diode Turn-Off:** Immediately after $v_s(t)$ passes its peak $V_p$ and begins to fall, the capacitor holds the cathode voltage near $V_p$ while the anode voltage drops along the sinusoid. Thus, the rectifier diode(s) become **reverse-biased** and turn OFF.
3. **Discharging Phase (Diode OFF):** While all diodes are reverse-biased, the capacitor supplies current to the load resistor $R_L$, discharging exponentially with time constant $\tau = R_L C$:
   $$v_L(t) = V_p e^{-t / (R_L C)}$$
4. **Recharging on Next Cycle:** Once the next rectified sinusoidal peak rises above the decaying capacitor voltage, the diode(s) turn ON again briefly to replenish the lost charge, repeating the cycle.

---

## 4.2 Ripple Voltage in a Capacitor Filter

To achieve small ripple, the discharge time constant is chosen much larger than the ripple period ($R_L C \gg T_r$, where $T_r = T = \frac{1}{f}$ for half-wave and $T_r = \frac{T}{2} = \frac{1}{2f}$ for full-wave). Under this light-ripple condition ($V_r \ll V_p$), the exponential discharge curve is closely approximated by a **linear sawtooth (triangular) ramp**.

![Figure 4.2](./assets/Figure-4.2.png)
> *Figure 4.2: Linearized triangular ripple approximation for a capacitor-filtered rectifier output, illustrating peak voltage $V_p$, minimum valley voltage $V_{\min}$, peak-to-peak ripple voltage $V_{r(\text{pp})}$, average DC output $V_{\text{dc}}$, and discharge period $T_r$.*

### Derivation of Peak-to-Peak Ripple Voltage ($V_{r(\text{pp})}$)

Assuming the charging interval is very short compared to the discharge interval ($\Delta t_d \approx T_r$) and the load draws a nearly constant DC current $I_{\text{dc}}$:

1. **Charge Conservation:** The charge $\Delta Q$ lost by the capacitor during one discharge interval $T_r$ equals the charge delivered to the load:
   $$\Delta Q = I_{\text{dc}} T_r$$
2. **Voltage Drop Across Capacitor:** Since $\Delta Q = C \, \Delta V_C$, the peak-to-peak ripple voltage $V_{r(\text{pp})} = V_p - V_{\min}$ is:
   $$V_{r(\text{pp})} = \frac{\Delta Q}{C} = \frac{I_{\text{dc}} T_r}{C} = \frac{I_{\text{dc}}}{f_r C}$$
   where $f_r = \frac{1}{T_r}$ is the fundamental ripple frequency ($f_r = f$ for HWR; $f_r = 2f$ for FWR).
3. **In Terms of Load Resistance $R_L$:** Because the triangular waveform oscillates symmetrically between $V_p$ and $V_p - V_{r(\text{pp})}$, the average DC output voltage is:
   $$V_{\text{dc}} = V_p - \frac{V_{r(\text{pp})}}{2}$$
   Substituting $I_{\text{dc}} = \frac{V_{\text{dc}}}{R_L}$ into $V_{r(\text{pp})} = \frac{I_{\text{dc}}}{f_r C}$ yields:
   $$V_{r(\text{pp})} = \frac{V_{\text{dc}}}{f_r R_L C}$$
   Solving explicitly for $V_{\text{dc}}$ gives:
   $$V_{\text{dc}} = \frac{V_p}{1 + \frac{1}{2 f_r R_L C}}$$

### RMS Ripple Voltage and Ripple Factor

For a triangular (sawtooth) AC ripple waveform of peak-to-peak amplitude $V_{r(\text{pp})}$, its peak AC amplitude is $V_{r,\text{peak}} = \frac{V_{r(\text{pp})}}{2}$, and its RMS value is:

$$V_{r,\text{rms}} = \frac{V_{r,\text{peak}}}{\sqrt{3}} = \frac{V_{r(\text{pp})}}{2\sqrt{3}} = \frac{I_{\text{dc}}}{2\sqrt{3}\,f_r C} = \frac{V_{\text{dc}}}{2\sqrt{3}\,f_r R_L C}$$

Dividing $V_{r,\text{rms}}$ by $V_{\text{dc}}$ gives the **ripple factor** $\gamma$ of a capacitor-filtered rectifier:

$$\gamma = \frac{V_{r,\text{rms}}}{V_{\text{dc}}} = \frac{1}{2\sqrt{3}\,f_r R_L C}$$

- **Half-Wave Rectifier ($f_r = f$):**
  $$\gamma_{\text{HWR},C} = \frac{1}{2\sqrt{3}\,f R_L C} \approx \frac{0.289}{f R_L C}$$
- **Full-Wave Rectifier ($f_r = 2f$):**
  $$\gamma_{\text{FWR},C} = \frac{1}{4\sqrt{3}\,f R_L C} \approx \frac{0.144}{f R_L C}$$

---

## 4.3 Conduction Angle

Unlike an unfiltered rectifier where diodes conduct for the entire $180^\circ$ ($\pi\text{ rad}$) half-cycle, adding a filter capacitor forces the diodes to conduct **only during a narrow angular interval** $\Delta\theta = \omega \Delta t_c$ near the sinusoidal peak.

![Figure 4.3](./assets/Figure-4.3.png)
> *Figure 4.3: Diode conduction interval $\Delta t_c$ (conduction angle $\Delta\theta = \omega\Delta t_c$) and non-sinusoidal repetitive current pulses $i_D(t)$ in a capacitor-input rectifier, contrasting the sharp peak diode current $I_{D,\text{peak}}$ against the steady DC load current $I_{\text{dc}}$.*

### Derivation of Conduction Angle ($\Delta\theta$)

Let the input sinusoid near its peak be written as $v_s(\theta) = V_p \cos\theta$, where $\theta = 0$ corresponds to the positive peak ($V_p$). The diode turns ON at $\theta = -\Delta\theta$ when $v_s(-\Delta\theta) = V_{\min} = V_p - V_{r(\text{pp})}$, and turns OFF at $\theta = 0$ when $v_s$ reaches its peak $V_p$:

$$V_p \cos(\Delta\theta) = V_p - V_{r(\text{pp})}$$

Using the small-angle Taylor approximation $\cos(\Delta\theta) \approx 1 - \frac{(\Delta\theta)^2}{2}$ (valid for $\Delta\theta \ll 1\text{ rad}$):

$$V_p \left( 1 - \frac{(\Delta\theta)^2}{2} \right) \approx V_p - V_{r(\text{pp})} \implies \frac{(\Delta\theta)^2}{2} \approx \frac{V_{r(\text{pp})}}{V_p}$$

Solving for the **conduction angle** $\Delta\theta$ (in radians) and conduction time $\Delta t_c$:

$$\Delta\theta \approx \sqrt{\frac{2 V_{r(\text{pp})}}{V_p}}, \qquad \Delta t_c = \frac{\Delta\theta}{\omega} = \frac{1}{2\pi f} \sqrt{\frac{2 V_{r(\text{pp})}}{V_p}}$$

> [!important] Key Fact
> Decreasing the ripple $V_{r(\text{pp})}$ (by making $C$ larger) makes the conduction angle $\Delta\theta$ **even narrower**.

---

## 4.4 Peak (Surge) Diode Current

Because the filter capacitor loses charge $\Delta Q = I_{\text{dc}} T_r$ over the entire ripple period $T_r$ but must recover that exact same charge during the brief conduction time $\Delta t_c \ll T_r$, the diode conducts in **short, high-amplitude current pulses**.

### 1. Repetitive Peak Diode Current ($I_{D,\text{peak}}$)
By charge conservation over one ripple cycle, the average diode current over $T_r$ must equal $I_{\text{dc}}$:

$$I_{D,\text{avg}} \cdot \Delta t_c = I_{\text{dc}} \cdot T_r \implies I_{D,\text{avg}} = I_{\text{dc}} \frac{T_r}{\Delta t_c} = I_{\text{dc}} \frac{2\pi}{\Delta\theta} \quad (\text{for HWR})$$

Approximating the current pulse shape as triangular or half-sinusoidal during $\Delta t_c$, the repetitive peak diode current is:

$$I_{D,\text{peak}} \approx I_{\text{dc}} \left( 1 + 2\pi \sqrt{\frac{V_p}{2 V_{r(\text{pp})}}} \right) \quad (\text{HWR}), \qquad I_{D,\text{peak}} \approx I_{\text{dc}} \left( 1 + \pi \sqrt{\frac{V_p}{2 V_{r(\text{pp})}}} \right) \quad (\text{FWR})$$

Since $V_p \gg V_{r(\text{pp})}$, $I_{D,\text{peak}}$ is typically **$5\times$ to $20\times$ larger than $I_{\text{dc}}$**. Diodes must therefore be selected based on their repetitive peak forward current rating ($I_{\text{FRM}}$), not just $I_{\text{dc}}$.

### 2. Initial Turn-On Surge Current ($I_{\text{surge}}$)
At the exact instant power is switched ON ($t = 0$), the capacitor is completely uncharged ($v_C(0) = 0\text{ V}$) and behaves momentarily like a **dead short circuit**. If turn-on coincides with the peak of the AC line voltage ($v_s = V_p$), the initial inrush current is limited solely by the transformer winding resistance $R_s$ and diode bulk resistance $r_f$:

$$I_{\text{surge}} = \frac{V_p - V_{\text{drop}}}{R_s + N_{\text{diode}} r_f}$$

Rectifier datasheets specify a **non-repetitive peak surge current rating ($I_{\text{FSM}}$)** (e.g., $30\text{ A}$ for a $1\text{ A}$ 1N4007 diode) to ensure the device survives turn-on inrush without thermal junction failure. In high-power supplies, a negative-temperature-coefficient (NTC) thermistor or series surge-limiting resistor is added to cap $I_{\text{surge}}$.

---


![Figure 4.7](./assets/Figure-4.7.png)
> *Figure 4.7: Peak surge diode current $i_D(t)$ flowing during the brief conduction angle $\\theta_c$ when recharging the filter capacitor near the AC voltage peak.*

## 4.5 Effect of Load Current and Capacitance on Ripple

From the fundamental capacitor-filter equations:

$$V_{r(\text{pp})} = \frac{I_{\text{dc}}}{f_r C}, \qquad V_{\text{dc}} = V_p - \frac{I_{\text{dc}}}{2 f_r C}$$

we observe two critical design trade-offs:

1. **Effect of Increasing Load Current ($I_{\text{dc}} \uparrow$ or $R_L \downarrow$):**
   - Faster capacitor discharge increases $V_{r(\text{pp})}$ linearly with $I_{\text{dc}}$.
   - The average DC output voltage $V_{\text{dc}}$ drops linearly with $I_{\text{dc}}$ (degrading **DC load regulation**).
   - Both $I_{D,\text{avg}}$ and $I_{D,\text{peak}}$ increase, raising diode heating and transformer RMS current stress.
2. **Effect of Increasing Filter Capacitance ($C \uparrow$):**
   - Reduces $V_{r(\text{pp})}$ and ripple factor $\gamma$ inversely with $C$, and raises $V_{\text{dc}}$ closer to $V_p$.
   - **Trade-Off:** Making $C$ excessively large shrinks the conduction angle $\Delta\theta \propto C^{-1/2}$, driving up $I_{D,\text{peak}} \propto C^{1/2}$, increasing $I_{\text{surge}}$, lowering the input power factor, and increasing capacitor cost and physical volume.

---

## 4.6 Half-Wave vs Full-Wave Ripple Comparison

For identical peak voltage $V_p$, identical filter capacitance $C$, and identical load current $I_{\text{dc}}$ (or load resistance $R_L$):

| Parameter | Half-Wave + Capacitor Filter | Full-Wave + Capacitor Filter | Advantage of Full-Wave |
| :--- | :---: | :---: | :--- |
| **Ripple Frequency ($f_r$)** | $f$ | $2f$ | Doubles ripple frequency (easier to filter) |
| **Discharge Interval ($T_r$)** | $T = \frac{1}{f}$ | $\frac{T}{2} = \frac{1}{2f}$ | Half the discharge time between peaks |
| **Peak-to-Peak Ripple ($V_{r(\text{pp})}$)** | $\dfrac{I_{\text{dc}}}{f C}$ | $\dfrac{I_{\text{dc}}}{2 f C}$ | **$50\%$ lower ripple** for same $C$ |
| **RMS Ripple Voltage ($V_{r,\text{rms}}$)** | $\dfrac{I_{\text{dc}}}{2\sqrt{3}\,f C}$ | $\dfrac{I_{\text{dc}}}{4\sqrt{3}\,f C}$ | **$50\%$ lower RMS ripple** |
| **Ripple Factor ($\gamma$)** | $\dfrac{1}{2\sqrt{3}\,f R_L C}$ | $\dfrac{1}{4\sqrt{3}\,f R_L C}$ | **$2\times$ better DC purity** (or $50\%$ smaller $C$ needed) |
| **Average DC Output ($V_{\text{dc}}$)** | $V_p - \dfrac{I_{\text{dc}}}{2 f C}$ | $V_p - \dfrac{I_{\text{dc}}}{4 f C}$ | Higher DC voltage and $2\times$ stiffer load regulation |
| **Peak Inverse Voltage ($\text{PIV}$)** | $2 V_p$ | $2 V_p$ (Center-Tap) / $V_p$ (Bridge) | Note: HWR PIV doubles to $2V_p$ once $C$ holds $+V_p$! |

**Key Fact (PIV Doubling in Capacitor-Filtered HWR):** While an *unfiltered* half-wave rectifier has $\text{PIV} = V_m$, adding a shunt filter capacitor holds the diode cathode at $+V_m$ during the negative half-cycle when the secondary swings to $-V_m$. Consequently, the peak reverse voltage across the HWR diode doubles to:

$$\text{PIV}_{\text{HWR},C} = V_m - (-V_m) = 2 V_m$$

---

## 4.7 Inductor Filter

An **inductor filter** (or **choke-input filter**) places a high-inductance iron-core choke $L$ in **series** between the rectifier output and the load resistor $R_L$. Because an inductor opposes any sudden change in current ($v_L = L \frac{di}{dt}$), it smooths the pulsating current waveform.

![Figure 4.4](./assets/Figure-4.4.png)
> *Figure 4.4: Passive multi-element rectifier filter topologies: (a) series inductor (choke) filter, (b) L-section LC filter, and (c) $\pi$-section CLC and CRC filters.*

### Fourier Analysis and Ripple Factor Derivation

A full-wave rectified sinusoid $v_{\text{in}}(t) = V_m |\sin(\omega t)|$ has the Fourier series expansion:

$$v_{\text{in}}(t) = \frac{2 V_m}{\pi} - \frac{4 V_m}{3\pi} \cos(2\omega t) - \frac{4 V_m}{15\pi} \cos(4\omega t) - \frac{4 V_m}{35\pi} \cos(6\omega t) - \cdots$$

1. **DC Component:** The inductor acts as a short circuit to DC ($X_L = 0$ at $\omega = 0$), so:
   $$V_{\text{dc}} = \frac{2 V_m}{\pi}$$
2. **Dominant Second-Harmonic Ripple ($2\omega$):** Neglecting higher harmonics ($4\omega, 6\omega, \dots$) because their amplitudes are smaller and inductive reactance $n\omega L$ increases with harmonic order $n$, the peak input ripple at $2\omega$ is $V_{2,\text{peak}} = \frac{4 V_m}{3\pi}$.
3. **AC Load Current and Voltage:** The impedance to the $2\omega$ component is $|Z_2| = \sqrt{R_L^2 + (2\omega L)^2}$. The RMS value of the $2\omega$ load voltage is:
   $$V_{r,\text{rms}} = \frac{4 V_m}{3\sqrt{2}\,\pi} \cdot \frac{R_L}{\sqrt{R_L^2 + (2\omega L)^2}}$$
4. **Ripple Factor ($\gamma_L$):** Dividing by $V_{\text{dc}} = \frac{2 V_m}{\pi}$:
   $$\gamma_L = \frac{V_{r,\text{rms}}}{V_{\text{dc}}} = \frac{\sqrt{2}}{3} \cdot \frac{R_L}{\sqrt{R_L^2 + 4\omega^2 L^2}}$$
   For a large choke where $2\omega L \gg R_L$:
   $$\gamma_L \approx \frac{\sqrt{2}}{3} \left( \frac{R_L}{2\omega L} \right) = \frac{R_L}{3\sqrt{2}\,\omega L} \approx \frac{0.236\,R_L}{\omega L}$$

> [!important] Key Fact
> Unlike a capacitor filter (where ripple *increases* as $R_L$ decreases / load current increases), an inductor filter's ripple factor **decreases as load current increases** ($R_L \downarrow$). Hence, inductor filters excel in **high-current, low-resistance loads**.

---

## 4.8 LC Filter

Combining a series inductor $L$ with a shunt capacitor $C$ across the load forms an **L-section LC filter** (choke-input LC filter) that unites the complementary advantages of both elements:
- The series inductor $L$ blocks AC ripple currents and eliminates high peak diode surge currents (extending diode conduction angle to $180^\circ$ in continuous conduction).
- The shunt capacitor $C$ provides a low-impedance bypass path to ground for residual AC ripple voltages.

### Ripple Factor Derivation

At the fundamental full-wave ripple frequency $2\omega$, the reactance of the filter capacitor is chosen much smaller than the load resistance ($X_C = \frac{1}{2\omega C} \ll R_L$), and the inductive reactance is much larger than $X_C$ ($X_L = 2\omega L \gg X_C$).

1. The $2\omega$ harmonic input voltage $V_{2,\text{rms}} = \frac{4 V_m}{3\sqrt{2}\,\pi}$ is attenuated by the LC voltage divider:
   $$V_{r,\text{rms}} \approx V_{2,\text{rms}} \left( \frac{X_C}{X_L - X_C} \right) \approx \frac{4 V_m}{3\sqrt{2}\,\pi} \left( \frac{1/(2\omega C)}{2\omega L} \right) = \frac{4 V_m}{3\sqrt{2}\,\pi (4\omega^2 L C)}$$
2. Dividing by $V_{\text{dc}} = \frac{2 V_m}{\pi}$ yields the **LC filter ripple factor**:
   $$\gamma_{LC} = \frac{\sqrt{2}}{12\,\omega^2 L C} = \frac{1}{6\sqrt{2}\,\omega^2 L C} \approx \frac{0.118}{\omega^2 L C}$$

> [!important] Key Fact
> Notice that $\gamma_{LC}$ is **independent of load resistance $R_L$** (provided continuous inductor current is maintained, which requires $L \ge L_{\text{crit}} = \frac{R_L}{3\omega}$).

---


![Figure 4.8](./assets/Figure-4.8.png)
> *Figure 4.8: Choke-input $LC$ rectifier filter circuit and its smoothed output current and voltage waveforms.*

## 4.9 RC Filter ($\pi$ Filter)

When further ripple attenuation is required beyond a single capacitor filter, a two-stage **$\pi$-filter** (named because its schematic resembles the Greek letter $\pi$) is formed by placing a shunt input capacitor $C_1$, a series impedance element ($R$ or $L$), and a second shunt capacitor $C_2$ across $R_L$.

### 1. CRC ($\pi$) Filter (Resistor-Capacitor $\pi$ Filter)
In low-to-moderate current supplies where a bulky iron-core inductor is too expensive or heavy, a series resistor $R$ is placed between $C_1$ and $C_2$:
- **Stage 1 ($C_1$):** Reduces the rectifier output to a triangular ripple $V_{r1,\text{rms}} = \frac{I_{\text{dc}}}{4\sqrt{3}\,f C_1}$ (for FWR) and establishes $V_{\text{dc},1} \approx V_p - \frac{I_{\text{dc}}}{4 f C_1}$.
- **Stage 2 ($R\text{-}C_2$ Low-Pass Section):** At the ripple frequency $\omega_r = 2\pi f_r$ (where $f_r = 2f$ for FWR), $X_{C2} = \frac{1}{\omega_r C_2}$ is chosen much smaller than both $R$ and $R_L$ ($X_{C2} \ll R \ll R_L$). The $R\text{-}C_2$ divider attenuates the ripple by a factor $\frac{X_{C2}}{R} = \frac{1}{\omega_r R C_2}$:
  $$V_{r2,\text{rms}} \approx V_{r1,\text{rms}} \left( \frac{1}{\omega_r R C_2} \right)$$
- **Trade-Off (DC Voltage Drop & Power Loss):** The DC load current $I_{\text{dc}}$ flows through $R$, causing a permanent DC voltage drop $\Delta V_{\text{dc}} = I_{\text{dc}} R$ and resistive power dissipation $P_R = I_{\text{dc}}^2 R$. Therefore, CRC $\pi$-filters are restricted to **low-current applications** (e.g., preamplifier rails, bias supplies).

### 2. CLC ($\pi$) Filter (Inductor-Capacitor $\pi$ Filter)
Replacing the series resistor $R$ with a choke $L$ yields the **CLC $\pi$-filter**, which achieves dramatic ripple suppression ($\gamma_{CLC} \propto \frac{1}{\omega^3 L C_1 C_2}$) with minimal DC voltage drop ($I_{\text{dc}} R_{\text{choke}}$), at the expense of higher peak diode currents due to the input capacitor $C_1$.

### Summary Comparison of Rectifier Filters (Full-Wave)

| Filter Topology | DC Output Voltage ($V_{\text{dc}}$) | Ripple Factor ($\gamma$) | Peak Diode Current | Best Application |
| :--- | :---: | :---: | :---: | :--- |
| **Shunt Capacitor ($C$)** | $\approx V_p - \frac{I_{\text{dc}}}{4 f C}$ | $\frac{1}{4\sqrt{3}\,f R_L C}$ | Very High (pulses) | General-purpose light-to-moderate loads |
| **Series Inductor ($L$)** | $\frac{2 V_m}{\pi}$ | $\frac{R_L}{3\sqrt{2}\,\omega L}$ | Low ($I_{\text{dc}}$) | High-current, low-voltage loads |
| **L-Section ($LC$)** | $\frac{2 V_m}{\pi}$ | $\frac{1}{6\sqrt{2}\,\omega^2 L C}$ | Low ($I_{\text{dc}}$) | High-power industrial DC supplies |
| **CRC ($\pi$ Filter)** | $\approx V_p - I_{\text{dc}}\left(\frac{1}{4fC_1} + R\right)$ | $\frac{1}{8\sqrt{3}\,\pi f^2 R C_1 C_2}$ | Very High (pulses) | Low-current, ultra-low-ripple analog rails |

---


![Figure 4.9](./assets/Figure-4.9.png)
> *Figure 4.9: Capacitor-input $\\pi$-section $RC$ and $LC$ rectifier filter topologies providing two-stage ripple attenuation.*

## 4.10 Voltage Doubler (Half-Wave, Full-Wave)

A **voltage multiplier** is a diode-capacitor network that rectifies an AC input of peak amplitude $V_m$ and generates a DC output voltage equal to an integer multiple ($2V_m, 3V_m, 4V_m, \dots$) without requiring a high-voltage step-up transformer.

![Figure 4.5](./assets/Figure-4.5.png)
> *Figure 4.5: Voltage doubler circuits: (a) half-wave voltage doubler (Villard/Greinacher cascade) with single-ended common ground, and (b) full-wave voltage doubler with symmetric series output capacitors $C_1$ and $C_2$.*

### 1. Half-Wave Voltage Doubler (Greinacher Doubler)
Consists of two diodes ($D_1, D_2$) and two capacitors ($C_1, C_2$), with one input terminal tied directly to output ground:
- **Negative Half-Cycle ($v_s = -V_m$, top terminal negative):** Diode $D_1$ is forward-biased and $D_2$ is reverse-biased. Capacitor $C_1$ charges through $D_1$ to $v_{C1} = V_m$ (positive on the right plate).
- **Positive Half-Cycle ($v_s = +V_m$, top terminal positive):** The transformer voltage $+V_m$ adds in series with the charged capacitor $C_1$ ($+V_m$), applying $v_s + v_{C1} = 2V_m$ to the anode of $D_2$. Diode $D_2$ conducts (while $D_1$ is reverse-biased) and charges output capacitor $C_2$ to:
  $$V_{\text{out,dc}} = 2 V_m$$
- **Characteristics:** Ripple frequency $f_r = f_{\text{in}}$; $\text{PIV}$ across each diode is $2V_m$; voltage rating of $C_1$ is $V_m$ and $C_2$ is $2V_m$; provides a common ground between AC input and DC output.

### 2. Full-Wave Voltage Doubler
Consists of two diodes ($D_1, D_2$) and two series output capacitors ($C_1, C_2$) across the load:
- **Positive Half-Cycle ($v_s = +V_m$):** Diode $D_1$ conducts ($D_2$ OFF) and charges upper capacitor $C_1$ to $+V_m$.
- **Negative Half-Cycle ($v_s = -V_m$):** Diode $D_2$ conducts ($D_1$ OFF) and charges lower capacitor $C_2$ to $+V_m$.
- **Output Across Both Capacitors:** Since $C_1$ and $C_2$ are connected in series across the load, their voltages add:
  $$V_{\text{out,dc}} = v_{C1} + v_{C2} = V_m + V_m = 2 V_m$$
- **Characteristics:** Ripple frequency $f_r = 2 f_{\text{in}}$ (lower ripple and stiffer regulation than the half-wave doubler); $\text{PIV}$ across each diode is $2V_m$; both $C_1$ and $C_2$ need only a $V_m$ voltage rating, though neither DC output rail shares a common ground with the AC source.

---

## 4.11 Voltage Tripler and Multiplier Circuits

Extending the half-wave Greinacher doubler into a multi-stage **Cockcroft–Walton voltage multiplier** ladder produces any desired integer multiple $N V_m$ using $N$ diodes and $N$ capacitors.

![Figure 4.6](./assets/Figure-4.6.png)
> *Figure 4.6: Four-stage Cockcroft–Walton diode-capacitor ladder generating $V_m$, $2V_m$ (doubler), $3V_m$ (tripler), and $4V_m$ (quadrupler) outputs from a sinusoidal input of peak amplitude $V_m$.*

### Stage-by-Stage Operation (Tripler and Quadrupler)
1. **First Negative Half-Cycle:** $D_1$ conducts and charges $C_1$ to $V_m$.
2. **First Positive Half-Cycle:** $v_s + v_{C1} = 2V_m$ forward-biases $D_2$, charging $C_2$ to $2V_m$ (measured between the top rail and ground).
3. **Second Negative Half-Cycle:** Because $C_2$ holds the cathode of $D_3$ at $+2V_m$ while the junction between $C_1$ and $D_1$ swings to $-V_m$ (since $v_s = -V_m$), $D_3$ conducts and charges $C_3$ to $2V_m$.
   - Taking the output across $C_1 + C_3$ (between the bottom rail and the top of $C_3$) yields a **Voltage Tripler**:
     $$V_{\text{tripler}} = v_{C1} + v_{C3} = V_m + 2V_m = 3 V_m$$
4. **Second Positive Half-Cycle:** $D_4$ conducts and charges $C_4$ to $2V_m$.
   - Taking the output across $C_2 + C_4$ yields a **Voltage Quadrupler**:
     $$V_{\text{quadrupler}} = v_{C2} + v_{C4} = 2V_m + 2V_m = 4 V_m$$

### Practical Limitations of Multi-Stage Multipliers
- **Component Ratings:** Every diode in the ladder has $\text{PIV} = 2V_m$. Capacitor $C_1$ requires a $V_m$ rating, whereas all subsequent capacitors ($C_2, C_3, \dots, C_N$) require a $2V_m$ rating.
- **Load Regulation & Output Impedance:** Under load current $I_{\text{dc}}$, charge must transfer sequentially down the series capacitor chain, causing the output voltage droop $\Delta V_{\text{dc}}$ to grow rapidly with the number of stages $N$ ($\Delta V_{\text{dc}} \propto \frac{I_{\text{dc}}}{f C} \cdot \frac{N^3}{12}$). Consequently, voltage multipliers are used strictly for **high-voltage, low-current** applications (such as CRT anodes, photomultiplier tubes, laser power supplies, and electrostatic precipitators).

---

[[analog_electronics_master_syllabus_topic_index|← Syllabus]] | [[03-Rectifiers|← Previous]] | [[05-Clipper-Circuits|Next →]] | [[CHEATSHEET|Cheat Sheet]]
