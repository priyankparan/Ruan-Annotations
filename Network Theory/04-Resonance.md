---
subject: "Network Theory"
topic: 4
status: complete
tags:
  - ec
  - network-theory
---

[[INDEX|← Syllabus]] | [[03-Single-Phase-AC-Circuits|← Previous]] | [[05-Network-Theorems-AC-Circuits|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 4. Resonance

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Resonance))
    Series Resonance
      Zero Reactance Condition
      Resonant Frequency f0
      Impedance and Current Curves
      Voltage Magnification Q
      Bandwidth and Half-Power Frequencies
      Selectivity and Geometric Mean
      Peak Capacitor and Inductor Voltages
    Parallel Resonance
      Ideal Tank Circuit
      Practical Lossy Coil Tank
      Dynamic Impedance Zd
      Current Magnification Q
      Bandwidth and Load Damping
      All-Frequency Resonance Condition
    Comparison and Applications
      Series vs Parallel Duality
      Multi-Branch Resonators
      RF Tuning and Filtering
    Pole-Zero and Universal Curves
      s-Plane Conjugate Poles
      Magnitude and Phase Geometry
      Universal Resonance Curves
    Bode Plots
      Logarithmic Decibel Scales
      Asymptotic Magnitude Slopes
      Asymptotic Phase Slopes
      Transfer Function Construction
```

---

## 4.1 Series Resonance

**Resonance** is a steady-state sinusoidal condition in an $R\text{-}L\text{-}C$ circuit containing at least one inductor and one capacitor in which the input impedance (or input admittance) becomes **purely real**, placing the terminal supply voltage and supply current **strictly in phase** (unity power factor).

### 4.1.1 Condition for resonance

Consider a series $R\text{-}L\text{-}C$ circuit excited by a sinusoidal voltage source $\mathbf{V} = V \angle 0^\circ$ at angular frequency $\omega$. Its complex input impedance is:

$$\mathbf{Z}(j\omega) = R + j\left(\omega L - \frac{1}{\omega C}\right) = R + j(X_L - X_C)$$

Series resonance occurs when the net imaginary reactance vanishes identically ($\operatorname{Im}\{\mathbf{Z}(j\omega_0)\} = 0$):

$$X_L(\omega_0) = X_C(\omega_0) \qquad \Longleftrightarrow \qquad \omega_0 L = \frac{1}{\omega_0 C}$$

### 4.1.2 Resonant frequency

Solving $\omega_0 L = \frac{1}{\omega_0 C}$ yields the **series resonant angular frequency** $\omega_0$ ($\text{rad/s}$) and **cyclic resonant frequency** $f_0$ ($\text{Hz}$):

$$\omega_0 = \frac{1}{\sqrt{LC}}, \qquad f_0 = \frac{1}{2\pi\sqrt{LC}}$$

Notice that $\omega_0$ depends solely on the product $LC$ and is completely independent of resistance $R$.

### 4.1.3 Impedance and current versus frequency

At resonance ($\omega = \omega_0$):
* The inductive and capacitive reactances cancel completely ($j\omega_0 L - j\frac{1}{\omega_0 C} = 0$), so input impedance reaches its **global minimum** value:
  $$\mathbf{Z}(j\omega_0) = R \quad (\text{purely resistive, phase } \theta_Z = 0^\circ)$$
* Consequently, circuit current reaches its **global maximum** value in phase with the applied voltage:
  $$I_0 = I_{\max} = \frac{V}{R}$$
* **Off-Resonance Behavior:**
  * **Below resonance ($\omega < \omega_0$):** $X_C > X_L$, so net reactance is negative; the circuit behaves **capacitively** (current leads applied voltage, $\theta_Z < 0$).
  * **Above resonance ($\omega > \omega_0$):** $X_L > X_C$, so net reactance is positive; the circuit behaves **inductively** (current lags applied voltage, $\theta_Z > 0$).

![Figure 4.1](./assets/Figure-4.1.png)
> *Figure 4.1: Series $R\text{-}L\text{-}C$ resonance characteristics versus frequency: (a) impedance magnitude $|\mathbf{Z}(f)|$, reactances $X_L, X_C$, and impedance phase $\theta_Z(f)$, and (b) current resonance curve $I(f)$ showing peak current $I_0 = V/R$, half-power current $I_0/\sqrt{2}$, and bandwidth $BW = f_2 - f_1$.*

### 4.1.4 Voltage magnification

At resonance ($\omega = \omega_0$), the reactive voltage magnitudes across the inductor and capacitor are equal in magnitude and $180^\circ$ out of phase ($\mathbf{V}_L = -\mathbf{V}_C$), cancelling each other at the input terminals while individually reaching:

$$V_{L0} = I_0 X_{L0} = \left(\frac{V}{R}\right)\omega_0 L = Q \, V, \qquad V_{C0} = I_0 X_{C0} = \left(\frac{V}{R}\right)\frac{1}{\omega_0 C} = Q \, V$$

When $Q > 1$, the reactive voltages across $L$ and $C$ are **$Q$ times larger than the total applied supply voltage $V$**—a phenomenon known as **series voltage magnification** (which can cause dielectric breakdown in capacitors or insulation flashover in high-$Q$ power/RF circuits if overlooked).

### 4.1.5 Quality factor Q

The **Quality Factor ($Q$)** is a universal dimensionless measure of the sharpness of resonance, defined physically for **any** resonant system as $2\pi$ times the ratio of peak stored energy to energy dissipated per cycle at resonance:

$$Q \equiv 2\pi \frac{\text{Maximum energy stored at resonance}}{\text{Total energy dissipated per period at resonance}}$$

**Derivation for Series $R\text{-}L\text{-}C$:**
With instantaneous current $i(t) = I_m \cos(\omega_0 t)$, total instantaneous stored energy is $w(t) = \frac{1}{2} L i^2(t) + \frac{1}{2} C v_C^2(t) = \frac{1}{2} L I_m^2 \cos^2(\omega_0 t) + \frac{1}{2} C \left(\frac{I_m}{\omega_0 C}\right)^2 \sin^2(\omega_0 t) = \frac{1}{2} L I_m^2$ (constant at all instants!), while energy dissipated over one period $T_0 = 2\pi/\omega_0$ is $W_{\text{diss}} = I_{\text{rms}}^2 R T_0 = \frac{1}{2} I_m^2 R \left(\frac{2\pi}{\omega_0}\right)$. Substituting into the energy definition yields:

$$Q = 2\pi \frac{\frac{1}{2} L I_m^2}{\frac{1}{2} I_m^2 R (2\pi / \omega_0)} = \frac{\omega_0 L}{R} = \frac{1}{\omega_0 R C} = \frac{1}{R}\sqrt{\frac{L}{C}}$$

### 4.1.6 Bandwidth and half-power frequencies

The **half-power (cutoff / $-3\text{ dB}$) frequencies** $\omega_1$ (lower) and $\omega_2$ (upper) are the two frequencies on either side of $\omega_0$ at which average power absorbed by the resistor drops to **half** of its peak resonant value ($P = \frac{1}{2} P_{\max}$):

$$I^2(\omega_{1,2}) R = \frac{1}{2} I_0^2 R \implies I(\omega_{1,2}) = \frac{I_0}{\sqrt{2}} \approx 0.707\, I_0 \implies |\mathbf{Z}(j\omega_{1,2})| = \sqrt{2} R$$

Setting $|\mathbf{Z}(j\omega)| = \sqrt{R^2 + \left(\omega L - \frac{1}{\omega C}\right)^2} = \sqrt{2} R$ requires $\omega L - \frac{1}{\omega C} = \pm R$ (where phase angle $\theta_Z = \pm 45^\circ$):

$$\omega^2 \mp \frac{R}{L}\omega - \frac{1}{LC} = 0$$

Taking positive frequency roots yields:

$$\omega_1 = -\frac{R}{2L} + \sqrt{\left(\frac{R}{2L}\right)^2 + \frac{1}{LC}}, \qquad \omega_2 = +\frac{R}{2L} + \sqrt{\left(\frac{R}{2L}\right)^2 + \frac{1}{LC}}$$

Subtracting $\omega_1$ from $\omega_2$ gives the exact **half-power bandwidth ($BW$)**:

$$BW = \Delta\omega = \omega_2 - \omega_1 = \frac{R}{L} = \frac{\omega_0}{Q} \quad (\text{rad/s}) \qquad \Longleftrightarrow \qquad BW = f_2 - f_1 = \frac{R}{2\pi L} = \frac{f_0}{Q} \quad (\text{Hz})$$


![Figure 4.10](./assets/Figure-4.10.png)
> *Figure 4.10: Series $R\text{-}L\text{-}C$ selectivity curves comparing high-$Q$ and low-$Q$ current responses, half-power frequencies $f_1, f_2$ at $I_{\max}/\sqrt{2}$, and bandwidth $\Delta f$.*

### 4.1.7 Selectivity

**Selectivity** measures the ability of a resonant circuit to pass a desired narrow band of frequencies around $f_0$ while rejecting adjacent interfering frequencies. Higher $Q$ produces a narrower bandwidth $BW = f_0 / Q$ and steeper skirt roll-off, yielding higher selectivity.

### 4.1.8 Relation between f0, f1, f2 (geometric mean)

Multiplying the exact expressions for $\omega_1$ and $\omega_2$ from Section 4.1.6:

$$\omega_1 \omega_2 = \left[\sqrt{\left(\frac{R}{2L}\right)^2 + \frac{1}{LC}} - \frac{R}{2L}\right]\left[\sqrt{\left(\frac{R}{2L}\right)^2 + \frac{1}{LC}} + \frac{R}{2L}\right] = \left(\frac{R}{2L}\right)^2 + \frac{1}{LC} - \left(\frac{R}{2L}\right)^2 = \frac{1}{LC} = \omega_0^2$$

Thus, **the resonant frequency is always the exact geometric mean of the two half-power frequencies**:

$$\omega_0 = \sqrt{\omega_1 \omega_2} \qquad \Longleftrightarrow \qquad f_0 = \sqrt{f_1 f_2}$$

*(Only when $Q \ge 10$ is the resonance curve nearly symmetric so that $f_{1,2} \approx f_0 \mp BW/2$.)*

### 4.1.9 Maximum voltage across L and C

Although current $I(\omega)$ peaks exactly at $\omega_0 = 1/\sqrt{LC}$, the capacitor voltage $V_C(\omega) = \frac{I(\omega)}{\omega C}$ and inductor voltage $V_L(\omega) = \omega L I(\omega)$ peak at **slightly shifted frequencies** because $1/(\omega C)$ decreases with $\omega$ while $\omega L$ increases with $\omega$:

1. **Maximum Capacitor Voltage Frequency ($\omega_{C,\max}$):** Minimizing the denominator of $V_C(\omega) = \frac{V}{\sqrt{(1 - \omega^2 LC)^2 + (\omega RC)^2}}$ with respect to $\omega^2$ yields:
   $$\omega_{C,\max} = \omega_0 \sqrt{1 - \frac{1}{2 Q^2}} < \omega_0, \qquad V_{C,\max} = \frac{Q V}{\sqrt{1 - \dfrac{1}{4 Q^2}}}$$
   *(Exists only if $Q > 1/\sqrt{2}$; otherwise $V_C(\omega)$ decreases monotonically from $V$ at DC.)*
2. **Maximum Inductor Voltage Frequency ($\omega_{L,\max}$):** Maximizing $V_L(\omega) = \frac{\omega L V}{\sqrt{R^2 + (\omega L - 1/\omega C)^2}}$ yields:
   $$\omega_{L,\max} = \frac{\omega_0}{\sqrt{1 - \dfrac{1}{2 Q^2}}} > \omega_0, \qquad V_{L,\max} = \frac{Q V}{\sqrt{1 - \dfrac{1}{4 Q^2}}}$$

Notice the exact geometric symmetry: $\sqrt{\omega_{C,\max} \, \omega_{L,\max}} = \omega_0$, and for $Q \ge 10$, $\omega_{C,\max} \approx \omega_{L,\max} \approx \omega_0$.

---


![Figure 4.9](./assets/Figure-4.9.png)
> *Figure 4.9: Capacitor voltage $V_C(\omega)$ and inductor voltage $V_L(\omega)$ curves in a series $R\text{-}L\text{-}C$ circuit peaking at $\omega_C < \omega_0$ and $\omega_L > \omega_0$ respectively.*

## 4.2 Parallel Resonance

### 4.2.1 Ideal parallel resonant circuit

In an **ideal parallel $G\text{-}L\text{-}C$ circuit** (exact dual of series $R\text{-}L\text{-}C$), a pure resistor $R$ ($G = 1/R$), ideal inductor $L$, and ideal capacitor $C$ are connected in parallel across a current source $\mathbf{I}$:

$$\mathbf{Y}(j\omega) = G + j\left(\omega C - \frac{1}{\omega L}\right) = \frac{1}{R} + j(B_C + B_L)$$

* **Resonant Frequency:** Setting $\operatorname{Im}\{\mathbf{Y}(j\omega_0)\} = 0$ gives $\omega_0 = \frac{1}{\sqrt{LC}}$.
* **Impedance & Quality Factor:** At $\omega = \omega_0$, admittance is minimum ($\mathbf{Y}_0 = G = 1/R$) and impedance is **maximum** ($\mathbf{Z}_0 = R$), with $Q_p = \frac{R}{\omega_0 L} = \omega_0 R C = R\sqrt{\frac{C}{L}}$ and $BW = \frac{\omega_0}{Q_p} = \frac{1}{RC}$.


![Figure 4.5](./assets/Figure-4.5.png)
> *Figure 4.5: Ideal parallel $R\text{-}L\text{-}C$ resonant circuit driven by current source $I_s$, showing total admittance $|Y(\omega)|$ vs. frequency and the cancelling reactive branch currents $\mathbf{I}_L, \mathbf{I}_C$ at $\omega_0$.*

### 4.2.2 Practical parallel circuit (coil with capacitor)

In practical RF and power circuits, a capacitor $C$ is connected in parallel with a **practical inductor coil** having finite winding resistance $R_L$ in series with inductance $L$ (a two-branch **tank circuit**).

### 4.2.3 Resonant frequency and dynamic impedance

**Derivation of Practical Tank Resonant Frequency and Dynamic Impedance:**
The total input admittance of the capacitor branch in parallel with the lossy coil branch ($R_L + j\omega L$) is:

$$\mathbf{Y}(j\omega) = j\omega C + \frac{1}{R_L + j\omega L} = j\omega C + \frac{R_L - j\omega L}{R_L^2 + \omega^2 L^2} = \frac{R_L}{R_L^2 + \omega^2 L^2} + j\left(\omega C - \frac{\omega L}{R_L^2 + \omega^2 L^2}\right)$$

Setting the imaginary susceptance term to zero ($\operatorname{Im}\{\mathbf{Y}(j\omega_r)\} = 0$) for unity-power-factor resonance:

$$\omega_r C = \frac{\omega_r L}{R_L^2 + \omega_r^2 L^2} \implies R_L^2 + \omega_r^2 L^2 = \frac{L}{C} \implies \omega_r^2 = \frac{1}{LC} - \frac{R_L^2}{L^2}$$

Thus, the **practical parallel resonant frequency** $\omega_r$ is:

$$\omega_r = \sqrt{\frac{1}{LC} - \frac{R_L^2}{L^2}} = \omega_0 \sqrt{1 - \frac{1}{Q_{\text{coil}}^2}}, \qquad f_r = \frac{1}{2\pi}\sqrt{\frac{1}{LC} - \frac{R_L^2}{L^2}}$$

where $Q_{\text{coil}} = \frac{\omega_0 L}{R_L}$ is the coil's quality factor. *(Note: Real parallel resonance exists only if $R_L < \sqrt{L/C}$, i.e., $Q_{\text{coil}} > 1$.)*

At $\omega = \omega_r$, substituting $R_L^2 + \omega_r^2 L^2 = L/C$ into the real conductance term gives the purely resistive **dynamic impedance ($Z_d$)** of the tank circuit:

$$Z_d = \frac{1}{\mathbf{Y}(j\omega_r)} = \frac{R_L^2 + \omega_r^2 L^2}{R_L} = \frac{L}{R_L C} \approx Q_{\text{coil}}^2 R_L \quad (\text{for } Q_{\text{coil}} \gg 1)$$

Because $Z_d = \frac{L}{R_L C}$ is very large for small coil resistance $R_L$, a parallel tank circuit acts as a **rejector circuit** drawing small purely in-phase line current $I(\omega_r) = V / Z_d$ at unity-power-factor resonance *(note: in a low-$Q$ practical tank, exact maximum $|\mathbf{Z}(\omega)|$ and minimum line current occur at a slightly higher frequency $\omega_m = \omega_0\sqrt{\sqrt{1 + 2/Q_{\text{coil}}^2} - 1/Q_{\text{coil}}^2}$, which merges with $\omega_r$ for $Q_{\text{coil}} \gg 1$)*.

![Figure 4.2](./assets/Figure-4.2.png)
> *Figure 4.2: Practical parallel tank circuit (lossy coil $R_L + j\omega L$ in parallel with capacitor $C$) showing (a) circuit schematic and branch current phasors at resonance, and (b) input impedance $|\mathbf{Z}(f)|$ peaking at dynamic impedance $Z_d = L/(R_L C)$ alongside line current dip $I(f)$.*

### 4.2.4 Current magnification

In a parallel tank circuit driven by supply voltage $V$ at resonance, the total line current is tiny ($I_{\text{line}} = V / Z_d = \frac{V R_L C}{L}$), whereas the circulating reactive currents inside the capacitor and coil branches are large:

$$I_C = \omega_r C V \approx \omega_0 C V = Q_{\text{coil}} I_{\text{line}}, \qquad I_L = \frac{V}{\sqrt{R_L^2 + \omega_r^2 L^2}} = V\sqrt{\frac{C}{L}} \approx Q_{\text{coil}} I_{\text{line}}$$

Thus, the circulating tank current between $L$ and $C$ is **$Q_{\text{coil}}$ times larger than the external supply line current** (**parallel current magnification**).


![Figure 4.12](./assets/Figure-4.12.png)
> *Figure 4.12: Current magnification in a parallel $R\text{-}L\text{-}C$ tank showing circulating reactive currents $I_L \approx Q I_s$ and $I_C \approx Q I_s$ exceeding the small supply current $I_s$.*

### 4.2.5 Q factor and bandwidth

For a high-$Q$ tank ($Q_{\text{coil}} \ge 10$), the loaded quality factor is $Q_p = \frac{Z_d}{\omega_0 L} = \frac{\omega_0 L}{R_L} = Q_{\text{coil}}$ and the half-power bandwidth is $BW = \frac{f_r}{Q_p} = \frac{R_L}{2\pi L}$.

### 4.2.6 Effect of load resistance

If an external load resistor $R_{\text{load}}$ is connected in parallel across the tank circuit, the total effective parallel resistance at resonance drops from $Z_d$ to $R_{\text{eff}} = Z_d \parallel R_{\text{load}} = \frac{Z_d R_{\text{load}}}{Z_d + R_{\text{load}}}$. External resistive loading **reduces the effective quality factor** to $Q_{\text{eff}} = \frac{R_{\text{eff}}}{\omega_0 L} < Q_p$ and **widens the bandwidth** to $BW_{\text{loaded}} = \frac{f_r}{Q_{\text{eff}}}$.


![Figure 4.6](./assets/Figure-4.6.png)
> *Figure 4.6: Practical parallel tank circuit (lossy coil $R_L + j\omega L$ in parallel with $C$) shunted by external load resistance $R_p$, illustrating reduced effective quality factor $Q_L$ and widened bandwidth.*

### 4.2.7 Condition for resonance at all frequencies

Consider a two-branch parallel network consisting of an $R_L\text{-}L$ branch in parallel with an $R_C\text{-}C$ branch. Its total input admittance is:

$$\mathbf{Y}(j\omega) = \frac{1}{R_L + j\omega L} + \frac{1}{R_C - j\frac{1}{\omega C}} = \frac{R_L - j\omega L}{R_L^2 + \omega^2 L^2} + \frac{R_C + j\frac{1}{\omega C}}{R_C^2 + \frac{1}{\omega^2 C^2}}$$

Setting the imaginary part $\operatorname{Im}\{\mathbf{Y}(j\omega)\} = 0$ for **every frequency $\omega \in (0, \infty)$** requires:

$$\frac{\omega L}{R_L^2 + \omega^2 L^2} = \frac{\omega C}{\omega^2 R_C^2 C^2 + 1} \implies L(\omega^2 R_C^2 C^2 + 1) = C(R_L^2 + \omega^2 L^2)$$

Matching coefficients of $\omega^2$ and $\omega^0$ yields:

$$R_L = R_C = \sqrt{\frac{L}{C}}$$

> [!important] Key Fact
> When $R_L = R_C = \sqrt{L/C}$, the parallel $R_L\text{-}L \parallel R_C\text{-}C$ network behaves as a **pure, frequency-independent constant resistor $\mathbf{Z}(j\omega) = R_L = R_C$ at ALL frequencies** from DC to infinity (**all-frequency resonance / constant-resistance network**, fundamental to Zobel impedance-matching networks and loudspeaker crossovers).

---


![Figure 4.7](./assets/Figure-4.7.png)
> *Figure 4.7: Two-branch parallel $R_L\text{-}L$ and $R_C\text{-}C$ circuit satisfying $R_L = R_C = \sqrt{L/C}$ for resonance at all frequencies ($\text{Im}\{Y(\omega)\} = 0$ for all $\omega$).*

## 4.3 Comparison and Applications

### 4.3.1 Series versus parallel resonance

| Property | Series $R\text{-}L\text{-}C$ Resonance | Parallel Tank ($R_L\text{-}L \parallel C$) Resonance |
| :--- | :--- | :--- |
| **Circuit Behavior** | **Acceptor** circuit (passes $\omega_0$ easily) | **Rejector** circuit (blocks $\omega_0$ strongly) |
| **Impedance at Resonance** | **Minimum** ($\mathbf{Z}_0 = R$) | **Maximum** ($\mathbf{Z}_0 = Z_d = \frac{L}{R_L C} \approx Q^2 R_L$) |
| **Supply Current at Resonance** | **Maximum** ($I_0 = V/R$) | **Minimum** ($I_0 = V/Z_d$) |
| **Magnification Effect** | **Voltage magnification** ($V_L = V_C = Q V$) | **Current magnification** ($I_L = I_C = Q I_{\text{line}}$) |
| **Resonant Frequency** | $\omega_0 = \dfrac{1}{\sqrt{LC}}$ (independent of $R$) | $\omega_r = \sqrt{\dfrac{1}{LC} - \dfrac{R_L^2}{L^2}}$ (depends on $R_L$) |
| **Quality Factor ($Q$)** | $Q = \dfrac{\omega_0 L}{R} = \dfrac{1}{\omega_0 R C}$ | $Q = \dfrac{Z_d}{\omega_0 L} \approx \dfrac{\omega_0 L}{R_L}$ |
| **Off-Resonance ($\omega < \omega_0$)** | Capacitive (current leads voltage) | Inductive (current lags voltage) |
| **Off-Resonance ($\omega > \omega_0$)** | Inductive (current lags voltage) | Capacitive (current leads voltage) |

### 4.3.2 Resonance in other combinations

In multi-element series-parallel networks (such as a series capacitor $C_s$ in series with a parallel $L\text{-}C_p$ tank, as in quartz crystal oscillators), setting total reactance $X(\omega) = 0$ reveals **multiple resonant frequencies**: a lower **series resonance** $\omega_s$ where impedance approaches zero, and a closely spaced upper **parallel antiresonance** $\omega_p$ where impedance approaches infinity.


![Figure 4.8](./assets/Figure-4.8.png)
> *Figure 4.8: Hybrid series-parallel resonant topologies (such as series $L_1$ with parallel $L_2 \parallel C$, and tapped tank circuits) exhibiting both series-resonant zero and parallel-resonant pole frequencies.*

### 4.3.3 Applications in tuning and filtering

Resonant circuits form the selective front-end tuning stages of radio/TV receivers, intermediate-frequency (IF) bandpass amplifiers, wireless inductive power transfer (WPT) coils, harmonic trap filters, and high-purity LC oscillators.

---


![Figure 4.11](./assets/Figure-4.11.png)
> *Figure 4.11: Practical RF/IF tuning and filtering applications: parallel-tuned LC tank amplifier stage and series/parallel wavetrap notch filter.*

## 4.4 Frequency Response Using Poles and Zeros

### 4.4.1 Pole-zero view of resonance

Transforming a series $R\text{-}L\text{-}C$ admittance $\mathbf{Y}(s) = \frac{1}{sL + R + 1/(sC)}$ or parallel $R\text{-}L\text{-}C$ impedance $\mathbf{Z}(s) = \frac{1}{sC + 1/R + 1/(sL)}$ into the complex frequency domain ($s = \sigma + j\omega$) yields the canonical second-order resonant transfer function:

$$H(s) = \frac{\dfrac{\omega_0}{Q} s}{s^2 + \dfrac{\omega_0}{Q} s + \omega_0^2} = \frac{2\zeta \omega_0 s}{s^2 + 2\zeta \omega_0 s + \omega_0^2}$$

where $\zeta = \frac{1}{2Q}$ is the **damping ratio**. For an underdamped high-$Q$ resonator ($Q > 1/2$, $\zeta < 1$), $H(s)$ possesses a zero at the origin ($s = 0$) and a pair of complex-conjugate poles in the left-half $s$-plane:

$$p_{1,2} = -\alpha \pm j\omega_d = -\frac{\omega_0}{2Q} \pm j\omega_0 \sqrt{1 - \frac{1}{4Q^2}}$$

* Radial distance of each pole from the origin equals $\omega_0$.
* Real part $-\alpha = -\frac{\omega_0}{2Q} = -\frac{BW}{2}$ sets the half-power bandwidth ($BW = 2\alpha$).
* Higher $Q$ moves the poles closer to the $j\omega$-axis, sharpening the resonance peak.

### 4.4.2 Magnitude and phase plots

Evaluating $H(j\omega)$ along the imaginary axis ($s = j\omega$) using normalized frequency $u = \omega / \omega_0$ gives:

$$H(j\omega) = \frac{1}{1 + j Q\left(\dfrac{\omega}{\omega_0} - \dfrac{\omega_0}{\omega}\right)} = \frac{1}{1 + j Q\left(u - \dfrac{1}{u}\right)}$$

$$|H(j\omega)| = \frac{1}{\sqrt{1 + Q^2\left(u - \dfrac{1}{u}\right)^2}}, \qquad \angle H(j\omega) = -\arctan\left[Q\left(u - \frac{1}{u}\right)\right]$$

### 4.4.3 Universal resonance curves

Defining the **fractional detuning** $\delta = \frac{\omega - \omega_0}{\omega_0} = u - 1$ near resonance ($|\delta| \ll 1$), $\left(u - \frac{1}{u}\right) = \frac{(1+\delta)^2 - 1}{1 + \delta} \approx 2\delta$. Substituting $Q(u - 1/u) \approx 2 Q \delta$ yields the **universal resonance curve**, which collapses all high-$Q$ resonant circuits onto a **single normalized curve** plotted against $2 Q \delta$:

$$\left|\frac{I(\omega)}{I_0}\right| = \left|\frac{V(\omega)}{V_0}\right| \approx \frac{1}{\sqrt{1 + (2 Q \delta)^2}}, \qquad \theta(\omega) \approx \pm\arctan(2 Q \delta)$$

At the half-power points, $2 Q \delta = \pm 1 \implies \delta = \pm \frac{1}{2Q}$, confirming $BW / f_0 = 2|\delta| = 1/Q$.

![Figure 4.3](./assets/Figure-4.3.png)
> *Figure 4.3: (a) Complex $s$-plane pole-zero geometry of a high-$Q$ second-order resonator showing conjugate poles at $-\alpha \pm j\omega_d$ on a circle of radius $\omega_0$, and (b) Universal Resonance Curves showing normalized magnitude and phase versus fractional detuning parameter $2Q\delta$.*

---

## 4.5 Bode Plots

Introduced by Hendrik Wade Bode in the 1930s, **Bode plots** represent the exact frequency response $H(j\omega) = |H(j\omega)| \angle \phi(\omega)$ as two separate semi-logarithmic graphs—**log-magnitude (in decibels)** and **phase angle (in degrees or radians)**—plotted against **logarithmic frequency** ($\log_{10}\omega$ or $\log_{10} f$). Because products and quotients of transfer-function factors become simple sums and differences in logarithms, complex higher-order responses are sketched rapidly using piecewise-linear **straight-line asymptotes**.

### 4.5.1 Logarithmic scales and decibels

* **Voltage / Current Gain in Decibels ($\text{dB}$):**
  $$|H(j\omega)|_{\text{dB}} = 20 \log_{10} |H(j\omega)|$$
  *(Power gain is $10\log_{10}(P_{\text{out}}/P_{\text{in}})$; since $P \propto V^2$, voltage/current magnitude uses $20\log_{10}$.)*
* **Key Reference Values:** $|H| = 1 \leftrightarrow 0\text{ dB}$; $|H| = \sqrt{2} \leftrightarrow +3.01\text{ dB}$; $|H| = 1/\sqrt{2} \leftrightarrow -3.01\text{ dB}$ (half-power point); $|H| = 10 \leftrightarrow +20\text{ dB}$; $|H| = 100 \leftrightarrow +40\text{ dB}$.
* **Frequency Intervals:**
  * **Octave:** A $2\times$ change in frequency ($\omega_2 / \omega_1 = 2$).
  * **Decade:** A $10\times$ change in frequency ($\omega_2 / \omega_1 = 10$). Note that $20\text{ dB/decade} \approx 6.02\text{ dB/octave}$.

### 4.5.2 Asymptotic magnitude plots

Any rational transfer function $H(s)$ can be factored into standard normalized building blocks:

$$H(j\omega) = K_0 (j\omega)^{\pm N} \frac{\prod_i \left(1 + j\dfrac{\omega}{\omega_{zi}}\right) \prod_k \left[1 + j 2\zeta_k \left(\dfrac{\omega}{\omega_{nk}}\right) - \left(\dfrac{\omega}{\omega_{nk}}\right)^2\right]}{\prod_m \left(1 + j\dfrac{\omega}{\omega_{pm}}\right) \prod_r \left[1 + j 2\zeta_r \left(\dfrac{\omega}{\omega_{nr}}\right) - \left(\dfrac{\omega}{\omega_{nr}}\right)^2\right]}$$

| Factor Type | Transfer Factor | Asymptotic Magnitude Slope | Exact Error at Corner $\omega_c$ | Asymptotic Phase Approximation |
| :--- | :--- | :--- | :--- | :--- |
| **Constant Gain** | $K_0$ | $0\text{ dB/dec}$ (flat at $20\log_{10}|K_0|$) | $0\text{ dB}$ | $0^\circ$ ($K_0 > 0$) or $\pm 180^\circ$ ($K_0 < 0$) |
| **Zero / Pole at Origin** | $(j\omega)^{\pm N}$ | $\pm 20N\text{ dB/dec}$ passing through $0\text{ dB}$ at $\omega = 1$ | $0\text{ dB}$ | Constant $\pm 90^\circ N$ at all $\omega$ |
| **Simple Real Zero** | $\left(1 + j\dfrac{\omega}{\omega_z}\right)$ | $0\text{ dB/dec}$ ($\omega < \omega_z$), $+20\text{ dB/dec}$ ($\omega > \omega_z$) | $+3.01\text{ dB}$ | $0^\circ$ ($\omega < 0.1\omega_z$), $+45^\circ/\text{dec}$ to $+90^\circ$ ($\omega > 10\omega_z$) |
| **Simple Real Pole** | $\left(1 + j\dfrac{\omega}{\omega_p}\right)^{-1}$ | $0\text{ dB/dec}$ ($\omega < \omega_p$), $-20\text{ dB/dec}$ ($\omega > \omega_p$) | $-3.01\text{ dB}$ | $0^\circ$ ($\omega < 0.1\omega_p$), $-45^\circ/\text{dec}$ to $-90^\circ$ ($\omega > 10\omega_p$) |
| **Complex Conjugate Poles** | $\left[1 + j2\zeta\frac{\omega}{\omega_n} - \left(\frac{\omega}{\omega_n}\right)^2\right]^{-1}$ | $0\text{ dB/dec}$ ($\omega < \omega_n$), $-40\text{ dB/dec}$ ($\omega > \omega_n$) | $-20\log_{10}(2\zeta)$ (resonant peak if $\zeta < 0.707$) | $0^\circ \to -90^\circ$ (at $\omega_n$) $\to -180^\circ$ (slope $-90^\circ/\text{dec}$ over $[0.1\omega_n, 10\omega_n]$) |

### 4.5.3 Phase plots

For a simple first-order pole $\left(1 + j\frac{\omega}{\omega_p}\right)^{-1}$, exact phase is $\phi(\omega) = -\arctan(\omega / \omega_p)$:
* At $\omega = 0.1\omega_p$: $\phi = -\arctan(0.1) = -5.7^\circ \approx 0^\circ$.
* At $\omega = \omega_p$ (corner): $\phi = -\arctan(1) = -45^\circ$.
* At $\omega = 10\omega_p$: $\phi = -\arctan(10) = -84.3^\circ \approx -90^\circ$.
Thus, the straight-line phase asymptote remains flat at $0^\circ$ up to $0.1\omega_p$, ramps linearly at **$-45^\circ/\text{decade}$** across two decades ($0.1\omega_p \le \omega \le 10\omega_p$), and flattens at $-90^\circ$ above $10\omega_p$ (with maximum approximation error of only $5.7^\circ$ at $0.1\omega_p$ and $10\omega_p$).

### 4.5.4 Constructing Bode plots from transfer functions

1. **Rewrite $H(s)$ in Standard Time-Constant Form:** Factor out all corner frequencies so every polynomial factor has unity constant term: $\left(1 + s/\omega_c\right)$ and $\left[1 + 2\zeta(s/\omega_n) + (s/\omega_n)^2\right]$, collecting the low-frequency DC gain constant $K_0$ in front.
2. **Identify All Corner (Break) Frequencies:** Sort all $\omega_z, \omega_p, \omega_n$ in ascending order along the logarithmic $\omega$-axis.
3. **Sketch Composite Magnitude Plot:** Start at low frequency ($\omega \ll \omega_{\min}$) with the initial slope dictated by $K_0 (j\omega)^{\pm N}$; at each successive corner frequency, add $+20\text{ dB/dec}$ per simple zero, $-20\text{ dB/dec}$ per simple pole, $+40\text{ dB/dec}$ per complex zero pair, and $-40\text{ dB/dec}$ per complex pole pair, then apply smooth $-3\text{ dB}$ (or resonant peaking) corrections at the corners.
4. **Sketch Composite Phase Plot:** Sum the individual phase ramps ($\pm 45^\circ/\text{decade}$ over $[0.1\omega_c, 10\omega_c]$ for simple roots; $\pm 90^\circ/\text{decade}$ for quadratic roots) across all frequency intervals.

![Figure 4.4](./assets/Figure-4.4.png)
> *Figure 4.4: Bode magnitude (in $\text{dB}$) and phase (in degrees) plots illustrating exact curves versus piecewise-linear straight-line asymptotes for (a) a first-order low-pass pole $(1 + j\omega/\omega_p)^{-1}$ and (b) a second-order underdamped pole pair showing resonant peaking for $\zeta < 0.707$.*

---

[[INDEX|← Syllabus]] | [[03-Single-Phase-AC-Circuits|← Previous]] | [[05-Network-Theorems-AC-Circuits|Next →]]