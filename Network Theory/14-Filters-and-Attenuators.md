---
subject: "Network Theory"
topic: 14
status: figures-pending
tags:
  - ec
  - network-theory
---

[[INDEX|← Syllabus]] | [[13-Fourier-Analysis|← Previous]] | [[15-Network-Synthesis|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 14. Filters and Attenuators

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Filters and Attenuators))
    Filter Fundamentals
      Low-Pass High-Pass Band-Pass Band-Stop
      Pass Band Stop Band Cut-Off Frequency
      Characteristic Impedance Z0T and Z0Pi
      Propagation Constant gamma eq alpha + j beta
      Prototype T and Pi Sections
    Constant-k Filters
      Design Condition Z1 Z2 eq R0^2
      Constant-k Low-Pass and High-Pass
      Constant-k Band-Pass and Band-Stop
      Limitations of Constant-k
    m-Derived Filters
      Series and Shunt m-Derived Sections
      Frequency of Infinite Attenuation f_inf
      Optimal Choice m eq 0.6
      Terminating Half-Sections
    Composite Filters
      Cascading Prototype and m-Derived Sections
      Design Methodology and Dissipation
    Modern Filter Approximations
      Butterworth Maximally Flat
      Chebyshev Equiripple
      Elliptic and Bessel Overview
      Frequency and Impedance Scaling
      Low-Pass to HP BP BS Transformations
    Attenuators and Equalizers
      Decibels and Nepers
      Symmetrical T Pi Lattice Bridged-T L-Type
      Attenuation Phase and Constant-Resistance Equalizers
```

---

## 14.1 Filter Fundamentals

An **electrical filter** is a frequency-selective two-port network designed to transmit sinusoidal signals within a specified band of frequencies (**pass band**) with minimal attenuation while strongly rejecting or blocking signals outside that band (**stop band / attenuation band**).

### 14.1.1 Classification: low-pass, high-pass, band-pass, band-stop

1. **Low-Pass Filter (LPF):** Passes frequencies from DC ($0\text{ Hz}$) up to a cutoff frequency $f_c$, and attenuates all frequencies $f > f_c$.
2. **High-Pass Filter (HPF):** Attenuates low frequencies $0 \le f < f_c$, and passes all frequencies $f > f_c$.
3. **Band-Pass Filter (BPF):** Passes a contiguous frequency band $f_{c1} < f < f_{c2}$ centered around resonant frequency $f_0 = \sqrt{f_{c1} f_{c2}}$ ($BW = f_{c2} - f_{c1}$), and attenuates frequencies both below $f_{c1}$ and above $f_{c2}$.
4. **Band-Stop / Band-Reject / Notch Filter (BSF):** Attenuates a specific frequency band $f_{c1} < f < f_{c2}$ while passing all frequencies below $f_{c1}$ and above $f_{c2}$.

### 14.1.2 Pass band, stop band, and cut-off frequency

* **Ideal Filter:** Exhibits zero attenuation ($\alpha = 0\text{ Np} = 0\text{ dB}$) and linear phase shift across the pass band, infinite attenuation ($\alpha = \infty$) across the stop band, and a vertical brick-wall transition at the **cut-off frequency** $f_c$ (physically non-causal because its impulse response extends to $t < 0$).
* **Practical Filter:** Exhibits a finite transition roll-off between the pass-band edge ($\omega_p$, typically $-3\text{ dB}$ or pass-band ripple bound $A_{\max}$) and the stop-band edge ($\omega_s$, minimum stop-band attenuation $A_{\min}$).

![Figure 14.1](./assets/Figure-14.1.png)
> *Figure 14.1: Ideal brick-wall versus practical realizable magnitude attenuation responses for (a) low-pass, (b) high-pass, (c) band-pass, and (d) band-stop filters showing pass-band, transition-band, and stop-band boundaries.*

### 14.1.3 Characteristic impedance of symmetrical networks

Classical **image-parameter filter theory** constructs filters from symmetrical **T-sections** (two equal series arms $Z_1/2$ and one central shunt arm $Z_2$) or symmetrical **$\Pi$-sections** (one series arm $Z_1$ flanked by two equal shunt arms $2Z_2$):

1. **Symmetrical T-Section Characteristic Impedance ($Z_{0T}$):** Using $Z_{1,\text{oc}} = \frac{Z_1}{2} + Z_2$ and $Z_{1,\text{sc}} = \frac{Z_1}{2} + \left(\frac{Z_1}{2} \parallel Z_2\right) = \frac{Z_1(Z_1 + 4Z_2)}{2(Z_1 + 2Z_2)}$:
   $$Z_{0T} = \sqrt{Z_{1,\text{oc}}\, Z_{1,\text{sc}}} = \sqrt{Z_1 Z_2 + \frac{Z_1^2}{4}} = \sqrt{Z_1 Z_2 \left(1 + \frac{Z_1}{4 Z_2}\right)}$$
2. **Symmetrical $\Pi$-Section Characteristic Impedance ($Z_{0\Pi}$):**
   $$Z_{0\Pi} = \sqrt{Z_{1,\text{oc},\Pi}\, Z_{1,\text{sc},\Pi}} = \frac{Z_1 Z_2}{\sqrt{Z_1 Z_2 + \dfrac{Z_1^2}{4}}} = \frac{Z_1 Z_2}{Z_{0T}}$$
   Notice the fundamental reciprocal identity: $Z_{0T}\, Z_{0\Pi} = Z_1 Z_2$.

### 14.1.4 Propagation constant of symmetrical networks

When a symmetrical T- or $\Pi$-section ($A = D = 1 + \frac{Z_1}{2Z_2}$) is terminated in its characteristic impedance $Z_0$, the complex **propagation constant** $\gamma = \alpha + j\beta = \ln(\mathbf{I}_1 / \mathbf{I}_2)$ satisfies:

$$\cosh\gamma = A = 1 + \frac{Z_1}{2 Z_2} \qquad \Longleftrightarrow \qquad \sinh\left(\frac{\gamma}{2}\right) = \sqrt{\frac{Z_1}{4 Z_2}}$$

### 14.1.5 Attenuation constant and phase constant

For a **lossless reactive ($LC$) filter section**, $Z_1 = j X_1$ and $Z_2 = j X_2$ are purely imaginary, so $\frac{Z_1}{4 Z_2} = \frac{X_1}{4 X_2}$ is **purely real**:

* **Pass Band ($\alpha = 0,\ \beta \ne 0$):** Occurs whenever $-1 < \frac{Z_1}{4 Z_2} < 0$ (i.e., $Z_1$ and $Z_2$ have **opposite reactive signs** and $\vert{}X_1\vert{} < 4\vert{}X_2\vert{}$):
  $$\alpha = 0, \qquad \beta = 2\arcsin\sqrt{-\frac{Z_1}{4 Z_2}}, \qquad Z_{0T}, Z_{0\Pi} \text{ are purely real}$$
* **Cut-Off Frequencies:** Occur at the two band boundaries where $\frac{Z_1}{4 Z_2} = 0$ (i.e., $Z_1 = 0$) and $\frac{Z_1}{4 Z_2} = -1$ (i.e., $Z_1 = -4 Z_2$).
* **Stop Band ($\alpha > 0,\ \beta = 0$ or $\pm\pi$):** Occurs whenever $\frac{Z_1}{4 Z_2} < -1$ or $\frac{Z_1}{4 Z_2} > 0$:
  $$\alpha = 2\operatorname{arcsinh}\sqrt{\frac{Z_1}{4 Z_2}} \quad \left(\frac{Z_1}{4Z_2} > 0\right) \qquad \text{or} \qquad \alpha = 2\operatorname{arccosh}\sqrt{-\frac{Z_1}{4 Z_2}} \quad \left(\frac{Z_1}{4Z_2} < -1\right)$$
  and $Z_{0T}, Z_{0\Pi}$ become purely imaginary (reflecting all incident power back to the source).


![Figure 14.11](./assets/Figure-14.11.png)
> *Figure 14.11: Frequency variation of characteristic impedance $Z_0(\\omega)$ (real vs. imaginary) and propagation constants $\\alpha(\\omega), \\beta(\\omega)$ across passband and stopband.*

### 14.1.6 Prototype filter sections

A **prototype section** is the elementary symmetrical T- or $\Pi$-section (often normalized to design impedance $R_0 = 1\ \Omega$ and cutoff frequency $\omega_c = 1\text{ rad/s}$) from which scaled and composite filters are derived.

![Figure 14.2](./assets/Figure-14.2.png)
> *Figure 14.2: Symmetrical prototype filter building blocks: (a) T-section ($Z_1/2, Z_2, Z_1/2$) and (b) $\Pi$-section ($2Z_2, Z_1, 2Z_2$) with their characteristic impedances $Z_{0T}$ and $Z_{0\Pi}$.*

---

## 14.2 Constant-k Filters

A **constant-$k$ (prototype) filter** is a symmetrical T- or $\Pi$-section in which the series arm impedance $Z_1$ and shunt arm impedance $Z_2$ are inverse dual reactances whose product equals a positive, frequency-independent constant $R_0^2$:

$$Z_1 Z_2 = R_0^2 = k^2 \quad (\text{constant independent of } \omega)$$

where $R_0$ ($\Omega$) is the **nominal design impedance** of the filter.

### 14.2.1 Constant-k low-pass filter

Choose series inductor $Z_1 = j\omega L$ and shunt capacitor $Z_2 = \frac{1}{j\omega C}$, giving $Z_1 Z_2 = \frac{L}{C} = R_0^2$:

* **Cut-Off Frequency ($\frac{Z_1}{4 Z_2} = -\frac{\omega^2 L C}{4} = -1$):**
  $$\omega_c = \frac{2}{\sqrt{LC}}, \qquad f_c = \frac{1}{\pi\sqrt{LC}}$$
* **Design Component Values (given $R_0$ and $f_c$):** Solving $\sqrt{L/C} = R_0$ and $\pi\sqrt{LC} = 1/f_c$ yields:
  $$L = \frac{R_0}{\pi f_c}, \qquad C = \frac{1}{\pi f_c R_0}$$
  *(In a T-section, each series arm is $L/2$ and shunt arm is $C$; in a $\Pi$-section, series arm is $L$ and each shunt arm is $C/2$.)*
* **Characteristic Impedance & Attenuation:**
  $$Z_{0T}(f) = R_0\sqrt{1 - \left(\frac{f}{f_c}\right)^2}, \qquad Z_{0\Pi}(f) = \frac{R_0}{\sqrt{1 - (f/f_c)^2}}, \qquad \alpha(f > f_c) = 2\operatorname{arccosh}\left(\frac{f}{f_c}\right)$$

### 14.2.2 Constant-k high-pass filter

Interchange inductor and capacitor: series capacitor $Z_1 = \frac{1}{j\omega C}$ and shunt inductor $Z_2 = j\omega L$, keeping $Z_1 Z_2 = \frac{L}{C} = R_0^2$:

* **Cut-Off Frequency ($\frac{Z_1}{4 Z_2} = -\frac{1}{4\omega^2 LC} = -1$):**
  $$\omega_c = \frac{1}{2\sqrt{LC}}, \qquad f_c = \frac{1}{4\pi\sqrt{LC}}$$
* **Design Component Values:**
  $$L = \frac{R_0}{4\pi f_c}, \qquad C = \frac{1}{4\pi f_c R_0}$$
* **Characteristic Impedance & Attenuation:**
  $$Z_{0T}(f) = R_0\sqrt{1 - \left(\frac{f_c}{f}\right)^2}, \qquad Z_{0\Pi}(f) = \frac{R_0}{\sqrt{1 - (f_c/f)^2}}, \qquad \alpha(f < f_c) = 2\operatorname{arccosh}\left(\frac{f_c}{f}\right)$$

### 14.2.3 Constant-k band-pass filter

Choose series $L_1\text{-}C_1$ resonant arm $Z_1 = j\left(\omega L_1 - \frac{1}{\omega C_1}\right)$ and parallel $L_2\text{-}C_2$ tank shunt arm $Z_2 = \left[j\left(\omega C_2 - \frac{1}{\omega L_2}\right)\right]^{-1}$ tuned to the **exact same center frequency** $\omega_0$:

$$\omega_0 = \frac{1}{\sqrt{L_1 C_1}} = \frac{1}{\sqrt{L_2 C_2}} = \sqrt{\omega_1 \omega_2}$$

For $Z_1 Z_2 = \frac{L_1}{C_2} = \frac{L_2}{C_1} = R_0^2$, the component values for pass-band edges $f_1, f_2$ ($BW = f_2 - f_1$) and design impedance $R_0$ are:

$$L_1 = \frac{R_0}{\pi(f_2 - f_1)}, \quad C_1 = \frac{f_2 - f_1}{4\pi f_1 f_2 R_0}, \qquad L_2 = \frac{(f_2 - f_1)R_0}{4\pi f_1 f_2}, \quad C_2 = \frac{1}{\pi(f_2 - f_1)R_0}$$

### 14.2.4 Constant-k band-stop filter

Place parallel $L_1\text{-}C_1$ tank in the series arm $Z_1$ and series $L_2\text{-}C_2$ branch in the shunt arm $Z_2$ (both tuned to $\omega_0 = \sqrt{\omega_1 \omega_2}$):

$$L_1 = \frac{(f_2 - f_1)R_0}{\pi f_1 f_2}, \quad C_1 = \frac{1}{4\pi(f_2 - f_1)R_0}, \qquad L_2 = \frac{R_0}{4\pi(f_2 - f_1)}, \quad C_2 = \frac{f_2 - f_1}{\pi f_1 f_2 R_0}$$


![Figure 14.6](./assets/Figure-14.6.png)
> *Figure 14.6: Constant-$k$ T and $\\Pi$ filter sections for low-pass, high-pass, band-pass, and band-stop configurations.*

### 14.2.5 Cut-off frequency and design impedance

| Filter Type | Series Arm $Z_1$ | Shunt Arm $Z_2$ | Cut-Off Frequency ($f_c$ or $f_1, f_2$) | Design Impedance $R_0$ |
| :--- | :--- | :--- | :--- | :--- |
| **Constant-k LPF** | $j\omega L$ | $\dfrac{1}{j\omega C}$ | $f_c = \dfrac{1}{\pi\sqrt{LC}}$ | $\sqrt{\dfrac{L}{C}}$ |
| **Constant-k HPF** | $\dfrac{1}{j\omega C}$ | $j\omega L$ | $f_c = \dfrac{1}{4\pi\sqrt{LC}}$ | $\sqrt{\dfrac{L}{C}}$ |
| **Constant-k BPF** | Series $L_1\text{-}C_1$ | Parallel $L_2\text{-}C_2$ | $f_0 = \sqrt{f_1 f_2} = \dfrac{1}{2\pi\sqrt{L_1 C_1}}$ | $\sqrt{\dfrac{L_1}{C_2}} = \sqrt{\dfrac{L_2}{C_1}}$ |
| **Constant-k BSF** | Parallel $L_1\text{-}C_1$ | Series $L_2\text{-}C_2$ | $f_0 = \sqrt{f_1 f_2} = \dfrac{1}{2\pi\sqrt{L_1 C_1}}$ | $\sqrt{\dfrac{L_1}{C_2}} = \sqrt{\dfrac{L_2}{C_1}}$ |

### 14.2.6 Limitations of constant-k filters

Constant-$k$ filters suffer from **two severe practical drawbacks**:
1. **Sluggish Roll-Off Near Cut-Off:** Attenuation $\alpha = 2\operatorname{arccosh}(f/f_c)$ rises very slowly just beyond $f_c$, requiring many cascaded sections to achieve sharp stop-band rejection.
2. **Severe Impedance Mismatch Across the Pass Band:** Characteristic impedance $Z_{0T}(f) = R_0\sqrt{1 - (f/f_c)^2}$ drops from $R_0$ at DC to $0$ at $f_c$ (while $Z_{0\Pi}$ rises to $\infty$), preventing clean impedance matching to a constant resistive load $R_0$ and causing pass-band reflections.

---

## 14.3 m-Derived Filters

Invented by Otto Zobel in 1923, **m-derived filters** modify a constant-$k$ prototype section using a dimensionless design parameter $m$ ($0 < m < 1$) to keep the **exact same characteristic impedance** ($Z_{0T,m} = Z_{0T,k}$) and **exact same cut-off frequency** ($f_c$), while introducing a **sharp notch of infinite attenuation** ($f_\infty$) just past $f_c$ and flattening $Z_0(f)$ across the pass band.

### 14.3.1 Derivation of m-derived sections

* **Series $m$-Derived T-Section:** Scale the series arm of a constant-$k$ T-section by $m$ ($Z_1' = m Z_1$) and adjust the central shunt arm $Z_2'$ so that $Z_{0T}' = Z_{0T}$:
  $$\sqrt{Z_1' Z_2' + \frac{(Z_1')^2}{4}} = \sqrt{Z_1 Z_2 + \frac{Z_1^2}{4}} \implies m Z_1 Z_2' + \frac{m^2 Z_1^2}{4} = Z_1 Z_2 + \frac{Z_1^2}{4}$$
  Solving for $Z_2'$ gives:
  $$Z_1' = m Z_1, \qquad Z_2' = \frac{Z_2}{m} + \left(\frac{1 - m^2}{4m}\right) Z_1$$
  Notice that for $0 < m < 1$, $\frac{1 - m^2}{4m} > 0$, so $Z_2'$ consists of $\frac{Z_2}{m}$ **in series** with $\left(\frac{1 - m^2}{4m}\right)Z_1$, creating a **series-resonant short-circuit trap** across the shunt branch!

* **Shunt $m$-Derived $\Pi$-Section:** Scale the shunt arm admittance by $m$ ($Z_2' = Z_2 / m$) and equate $Z_{0\Pi}' = Z_{0\Pi}$:
  $$Z_2' = \frac{Z_2}{m}, \qquad Z_1' = \left(\frac{1}{m Z_1} + \frac{1 - m^2}{4m Z_2}\right)^{-1} \quad \left(\text{parallel combination of } m Z_1 \text{ and } \frac{4m}{1 - m^2} Z_2\right)$$
  creating a **parallel-resonant open-circuit trap** in the series arm!

### 14.3.2 m-derived low-pass and high-pass filters

* **$m$-Derived LPF (T-Section):** Series arms each $\frac{m L}{2}$; shunt arm consists of capacitor $m C$ in series with inductor $\left(\frac{1 - m^2}{4m}\right)L$.
* **$m$-Derived HPF (T-Section):** Series arms each $\frac{2 C}{m}$; shunt arm consists of inductor $\frac{L}{m}$ in series with capacitor $\left(\frac{4m}{1 - m^2}\right)C$.

### 14.3.3 m-derived band-pass and band-stop filters

Applying the exact same $Z_1' = m Z_1$ and $Z_2' = \frac{Z_2}{m} + \frac{1-m^2}{4m}Z_1$ transformations to constant-$k$ BPF/BSF impedances produces twin infinite-attenuation notches $f_{\infty 1} < f_1$ and $f_{\infty 2} > f_2$ flanking both edges of the pass band.


![Figure 14.7](./assets/Figure-14.7.png)
> *Figure 14.7: $m$-derived T and $\\Pi$ low-pass and high-pass filter sections showing the resonant shunt/series branch that produces infinite attenuation at $f_\\infty$.*

### 14.3.4 Frequency of infinite attenuation

In an $m$-derived LPF T-section, infinite attenuation ($\alpha \to \infty$) occurs when the shunt series-resonant branch $Z_2'$ becomes a **dead short circuit** ($Z_2'(j\omega_\infty) = 0$):

$$j\omega_\infty \left(\frac{1 - m^2}{4m}L\right) + \frac{1}{j\omega_\infty (m C)} = 0 \implies \omega_\infty^2 = \frac{4}{(1 - m^2)LC} = \frac{\omega_c^2}{1 - m^2}$$

Thus, the **frequency of infinite attenuation** $f_\infty$ and the design parameter $m$ are linked by:

$$f_\infty = \frac{f_c}{\sqrt{1 - m^2}} \quad (\text{LPF, } f_\infty > f_c), \qquad f_\infty = f_c\sqrt{1 - m^2} \quad (\text{HPF, } f_\infty < f_c) \qquad \Longleftrightarrow \qquad m = \sqrt{1 - \left(\frac{f_c}{f_\infty}\right)^2}\ (\text{LPF})$$

### 14.3.5 Choice of m

* **For Steep Skirt Cutoff:** Choose small $m$ ($m \approx 0.2\text{–}0.4$) to place $f_\infty$ very close to $f_c$ (note that attenuation rebounds slightly above $f_\infty$, which is why a constant-$k$ section is cascaded to maintain high far-band attenuation).
* **For Constant Characteristic Impedance ($m = 0.6$):** Looking into the $\Pi$-port side of an $m$-derived **half-section**, its image impedance is:
  $$Z_{I\Pi,m}(f) = \frac{R_0\left[1 - (1 - m^2)(f/f_c)^2\right]}{\sqrt{1 - (f/f_c)^2}}$$
  Setting **$m = 0.6$** makes $Z_{I\Pi,0.6}(f) \approx R_0$ remain flat within $\pm 4\%$ across $85\%$ of the entire pass band ($0 \le f \le 0.85 f_c$)!

### 14.3.6 Terminating half-sections and impedance matching

Splitting an $m = 0.6$ derived T-section symmetrically down the middle produces two **L-type terminating half-sections**:
* One port faces the filter interior with impedance $Z_{0T}$ (matching the constant-$k$ and $m$-derived T-sections cleanly with zero internal reflection).
* The outward-facing port presents the flat impedance $Z_{I\Pi,0.6} \approx R_0$, matching the constant resistive source and load terminations $R_0$ across the pass band!

![Figure 14.3](./assets/Figure-14.3.png)
> *Figure 14.3: (a) Series $m$-derived low-pass T-section and attenuation profile showing the sharp notch at $f_\infty = f_c/\sqrt{1-m^2}$ compared against a constant-$k$ section, and (b) normalized image impedance $Z_{I\Pi,m}(f)/R_0$ demonstrating maximally flat impedance matching for $m = 0.6$.*

---

## 14.4 Composite Filters

### 14.4.1 Cascading constant-k and m-derived sections

A **composite image-parameter filter** cascades multiple matched T-sections in series to achieve simultaneously: (1) flat pass-band impedance matching, (2) razor-sharp cutoff roll-off near $f_c$, and (3) high attenuation far into the stop band:
1. **Input Terminating Half-Section ($m = 0.6$):** Matches source resistance $R_0$ to internal $Z_{0T}$.
2. **Constant-$k$ Prototype Section(s):** Provides rising high-frequency attenuation far above $f_c$ ($\alpha \to \infty$ as $f \to \infty$).
3. **Sharp-Cutoff $m$-Derived Section(s) ($m \approx 0.2\text{–}0.4$):** Places an attenuation pole $f_\infty$ right adjacent to $f_c$ for steep transition selectivity.
4. **Output Terminating Half-Section ($m = 0.6$):** Matches internal $Z_{0T}$ back to load resistance $R_0$.


![Figure 14.8](./assets/Figure-14.8.png)
> *Figure 14.8: Composite filter cascade combining a constant-$k$ prototype section, an $m$-derived sharp-cutoff section, and terminating $m = 0.6$ half-sections.*

### 14.4.2 Design of composite filters

Because every cascaded section shares the exact same design impedance $R_0$ and cutoff frequency $f_c$, all internal junctions are image-matched, so **total attenuation and phase shift simply add**: $\alpha_{\text{total}} = \sum \alpha_i$, $\beta_{\text{total}} = \sum \beta_i$.

### 14.4.3 Practical considerations and dissipation

Finite inductor winding resistance $R_w$ ($\text{finite coil } Q$) rounds off the infinite attenuation peaks at $f_\infty$ to a finite depth ($\sim 30\text{–}50\text{ dB}$) and introduces slight pass-band insertion loss ($\sim 0.5\text{–}2\text{ dB}$).

---

## 14.5 Active and Passive Filter Approximations

Modern filter design (**network synthesis / insertion-loss method**) directly approximates the ideal brick-wall magnitude-squared response $\vert{}H(j\omega)\vert{}^2$ using rational polynomials without relying on image-impedance approximations.

### 14.5.1 Butterworth response

The **Butterworth (Maximally Flat Magnitude)** low-pass filter of order $n$ sets the first $(2n - 1)$ derivatives of $\vert{}H(j\omega)\vert{}^2$ to zero at $\omega = 0$, producing the **smoothest, completely monotonic pass-band response** with zero ripple:

$$\vert{}H(j\omega)\vert{}^2 = \frac{1}{1 + \varepsilon^2 \left(\dfrac{\omega}{\omega_p}\right)^{2n}} = \frac{1}{1 + \left(\dfrac{\omega}{\omega_c}\right)^{2n}} \qquad (\text{for }-3\text{ dB cutoff } \omega_c,\ \varepsilon = 1)$$

* **Pole Locations:** All $2n$ poles of $H(s)H(-s)$ lie equally spaced at angular intervals of $\pi / n$ around a **circle of radius $\omega_c$** in the $s$-plane; selecting the $n$ left-half-plane poles forms $H(s)$ (roll-off rate $-20n\text{ dB/decade}$).

### 14.5.2 Chebyshev response

The **Chebyshev (Type I — Equiripple Pass-Band)** filter minimizes maximum pass-band error by oscillating with uniform peak-to-peak ripple $\delta_{\text{dB}} = 10\log_{10}(1 + \varepsilon^2)$ across $0 \le \omega \le \omega_p$ in exchange for a **much steeper initial roll-off** outside $\omega_p$ than a Butterworth filter of the same order $n$:

$$\vert{}H(j\omega)\vert{}^2 = \frac{1}{1 + \varepsilon^2 C_n^2\left(\dfrac{\omega}{\omega_p}\right)}$$

where $C_n(x) = \cos(n\arccos x)$ for $\vert{}x\vert{} \le 1$ and $\cosh(n\operatorname{arccosh} x)$ for $\vert{}x\vert{} > 1$ is the $n$-th order **Chebyshev polynomial**.

* **Pole Locations:** Left-half-plane poles lie on an **ellipse** in the $s$-plane (obtained by scaling the real parts of Butterworth poles by $\sinh\phi$ and imaginary parts by $\cosh\phi$).

### 14.5.3 Elliptic and Bessel responses (overview)

* **Elliptic (Cauer) Filter:** Exhibits **equiripple in BOTH the pass band and the stop band** (introducing finite $j\omega$-axis transmission zeros in the stop band), achieving the **steepest possible transition slope** for a given filter order $n$, at the cost of strong nonlinear phase distortion near cutoff.
* **Bessel (Thomson) Filter:** Maximizes flatness of **group delay** ($\tau_g(\omega) = -d\phi/d\omega \approx \text{constant}$) across the pass band, passing square pulses and modulated waveforms with **virtually zero overshoot or ringing**, at the cost of a gradual amplitude roll-off.

![Figure 14.4](./assets/Figure-14.4.png)
> *Figure 14.4: Comparison of 4th-order low-pass filter magnitude responses $|H(j\omega)|$ for Butterworth (maximally flat), Chebyshev Type I (pass-band equiripple, steeper roll-off), Elliptic (pass-band and stop-band equiripple, steepest cutoff), and Bessel (linear phase).*


![Figure 14.13](./assets/Figure-14.13.png)
> *Figure 14.13: Comparison of Butterworth (maximally flat), Chebyshev (equiripple passband), Elliptic (equiripple passband and stopband), and Bessel (flat group delay) filter responses.*

### 14.5.4 Filter order and specifications

Given pass-band edge $\omega_p$ (max attenuation $A_{\max}$ in $\text{dB}$, $\varepsilon = \sqrt{10^{A_{\max}/10} - 1}$) and stop-band edge $\omega_s$ (min attenuation $A_{\min}$ in $\text{dB}$), the minimum integer filter order $n$ is:

$$n_{\text{Butterworth}} \ge \frac{\log_{10}\left(\dfrac{10^{A_{\min}/10} - 1}{10^{A_{\max}/10} - 1}\right)}{2 \log_{10}(\omega_s / \omega_p)}, \qquad n_{\text{Chebyshev}} \ge \frac{\operatorname{arccosh}\sqrt{\dfrac{10^{A_{\min}/10} - 1}{10^{A_{\max}/10} - 1}}}{\operatorname{arccosh}(\omega_s / \omega_p)}$$

### 14.5.5 Frequency and impedance scaling

Normalized prototype tables give element values $(R_n, L_n, C_n)$ for $R_0 = 1\ \Omega$ and $\omega_c = 1\text{ rad/s}$. Scaling simultaneously to target impedance $R_0$ and target cutoff frequency $\omega_c$:

$$R_{\text{new}} = R_0 \, R_n, \qquad L_{\text{new}} = \frac{R_0}{\omega_c} L_n, \qquad C_{\text{new}} = \frac{1}{R_0 \omega_c} C_n$$

### 14.5.6 Low-pass to other filter transformations

Starting from a normalized low-pass prototype $H_{\text{LP}}(s)$ ($\omega_c = 1\text{ rad/s}$), algebraic frequency transformations map every inductor $L_n$ and capacitor $C_n$ directly into the desired filter type:

| Target Filter | Frequency Transformation $s \to \dots$ | Prototype Inductor $L_n$ Becomes | Prototype Capacitor $C_n$ Becomes |
| :--- | :--- | :--- | :--- |
| **Low-Pass (cutoff $\omega_c$)** | $\dfrac{s}{\omega_c}$ | Inductor $L = \dfrac{L_n}{\omega_c}$ | Capacitor $C = \dfrac{C_n}{\omega_c}$ |
| **High-Pass (cutoff $\omega_c$)** | $\dfrac{\omega_c}{s}$ | Capacitor $C = \dfrac{1}{\omega_c L_n}$ | Inductor $L = \dfrac{1}{\omega_c C_n}$ |
| **Band-Pass (center $\omega_0$, width $B$)** | $\dfrac{s^2 + \omega_0^2}{B\, s}$ | Series $L_s = \dfrac{L_n}{B},\ C_s = \dfrac{B}{\omega_0^2 L_n}$ | Parallel $C_p = \dfrac{C_n}{B},\ L_p = \dfrac{B}{\omega_0^2 C_n}$ |
| **Band-Stop (center $\omega_0$, width $B$)** | $\dfrac{B\, s}{s^2 + \omega_0^2}$ | Parallel $C_p = \dfrac{1}{B L_n},\ L_p = \dfrac{B L_n}{\omega_0^2}$ | Series $L_s = \dfrac{1}{B C_n},\ C_s = \dfrac{B C_n}{\omega_0^2}$ |

---


![Figure 14.10](./assets/Figure-14.10.png)
> *Figure 14.10: Frequency transformation mappings converting a normalized low-pass prototype ($\\omega_c = 1$) into high-pass, band-pass, and band-stop filters.*

## 14.6 Attenuators

An **attenuator** is a passive resistive two-port network designed to reduce signal voltage, current, or power by a precise, frequency-independent factor while **simultaneously maintaining exact impedance matching** ($Z_{\text{in}} = Z_{\text{out}} = R_0$) between source and load.

### 14.6.1 Attenuation in decibels and nepers

When a symmetrical attenuator terminated in its characteristic resistance $R_0$ reduces input voltage/current to output voltage/current by ratio $N = \frac{V_1}{V_2} = \frac{I_1}{-I_2} > 1$:

* **Attenuation in Nepers ($\alpha_{\text{Np}}$):**
  $$\alpha_{\text{Np}} = \ln(N) = \ln\left(\frac{V_1}{V_2}\right) = \frac{1}{2}\ln\left(\frac{P_1}{P_2}\right) \quad (\text{Np})$$
* **Attenuation in Decibels ($\alpha_{\text{dB}}$):**
  $$\alpha_{\text{dB}} = 20\log_{10}(N) = 20\log_{10}\left(\frac{V_1}{V_2}\right) = 10\log_{10}\left(\frac{P_1}{P_2}\right) \quad (\text{dB})$$
* **Conversion Factor:** $1\text{ Np} = 20\log_{10}(e) \approx 8.686\text{ dB}$, $\quad N = 10^{\alpha_{\text{dB}}/20} = e^{\alpha_{\text{Np}}}$.

### 14.6.2 Symmetrical T-attenuator

Consists of two equal series resistors $R_1$ and one central shunt resistor $R_2$. Requiring $Z_{0T} = \sqrt{R_1^2 + 2 R_1 R_2} = R_0$ and $\frac{V_1}{V_2} = \frac{R_1 + R_2 + R_0}{R_2} = N$ yields:

$$R_1 = R_0 \left(\frac{N - 1}{N + 1}\right) = R_0 \tanh\left(\frac{\alpha_{\text{Np}}}{2}\right), \qquad R_2 = R_0 \left(\frac{2 N}{N^2 - 1}\right) = \frac{R_0}{\sinh(\alpha_{\text{Np}})}$$

### 14.6.3 Symmetrical Pi-attenuator

Consists of one central series resistor $R_A$ flanked by two equal shunt resistors $R_B$ (exact dual of the T-attenuator):

$$R_A = R_0 \left(\frac{N^2 - 1}{2 N}\right) = R_0 \sinh(\alpha_{\text{Np}}), \qquad R_B = R_0 \left(\frac{N + 1}{N - 1}\right) = \frac{R_0}{\tanh(\alpha_{\text{Np}}/2)}$$

### 14.6.4 Lattice attenuator

A symmetrical Wheatstone bridge with two series resistors $R_a$ and two diagonal cross-arms $R_b$:

$$R_a = R_0 \left(\frac{N - 1}{N + 1}\right), \qquad R_b = R_0 \left(\frac{N + 1}{N - 1}\right) \qquad \left(R_a R_b = R_0^2\right)$$

### 14.6.5 Bridged-T attenuator

Places two fixed resistors equal to $R_0$ in the T-arms, a variable resistor $R_3$ bridging across the top, and a variable shunt resistor $R_4$:

$$R_3 = R_0(N - 1), \qquad R_4 = \frac{R_0}{N - 1} \qquad \left(R_3 R_4 = R_0^2\right)$$

> [!tip] Tip
> A **bridged-T attenuator** requires **only two variable resistors** ($R_3, R_4$) instead of three to vary attenuation continuously while maintaining exact $R_0$ impedance matching at both ports!

### 14.6.6 L-type attenuator

An **asymmetrical** two-resistor voltage divider ($R_1$ series, $R_2$ shunt) used either to match **unequal source and load resistances** ($R_{s1} \ne R_{s2}$, minimum-loss pad) or to match from one side only ($R_1 = R_0\frac{N - 1}{N}$, $R_2 = \frac{R_0}{N - 1}$).

![Figure 14.5](./assets/Figure-14.5.png)
> *Figure 14.5: Standard resistive attenuator topologies for characteristic resistance $R_0$: (a) symmetrical T-pad, (b) symmetrical $\Pi$-pad, (c) symmetrical lattice pad, (d) bridged-T pad, and (e) asymmetrical L-pad.*

### 14.6.7 Variable attenuators

Realized either continuously via ganged potentiometers in a bridged-T configuration or in precise calibrated steps by cascading switchable $\Pi$ or T sections ($1\text{ dB}, 2\text{ dB}, 4\text{ dB}, 8\text{ dB}, 10\text{ dB}, 20\text{ dB}$ step attenuators).

---


![Figure 14.12](./assets/Figure-14.12.png)
> *Figure 14.12: Stepped and switched variable attenuator ladder allowing discrete dB attenuation selection while preserving constant characteristic impedance $R_0$.*

## 14.7 Equalizers

### 14.7.1 Need for equalization

Long coaxial cables, twisted-pair telephone lines, optical fibers, and magnetic recording channels exhibit **frequency-dependent attenuation** (higher losses at higher frequencies) and **nonlinear phase shift (group-delay dispersion)**, distorting broadband pulses and causing inter-symbol interference (ISI). An **equalizer** is a two-port network inserted in cascade whose transfer characteristic is the **inverse** of the channel distortion so the overall cascaded response becomes flat in amplitude and linear in phase.

### 14.7.2 Attenuation and phase equalizers

* **Attenuation (Amplitude) Equalizer:** Introduces high attenuation at low frequencies and progressively less attenuation at high frequencies so $\alpha_{\text{channel}}(\omega) + \alpha_{\text{equalizer}}(\omega) = \text{constant}$ across the operating band.
* **Phase (Delay) Equalizer:** Uses cascaded **all-pass lattice or bridged-T sections** ($\vert{}H(j\omega)\vert{} = 1$ at all frequencies) to add compensating group delay so total group delay $\tau_{g,\text{total}}(\omega) = \tau_{g,\text{channel}}(\omega) + \tau_{g,\text{eq}}(\omega) = \text{constant}$.


![Figure 14.9](./assets/Figure-14.9.png)
> *Figure 14.9: Constant-resistance bridged-T and lattice attenuation/phase equalizer networks with $Z_1 Z_2 = R_0^2$.*

### 14.7.3 Constant-resistance equalizers

To prevent reflections when cascaded into an $R_0$-terminated line, equalizers are designed as **constant-resistance bridged-T or lattice networks** using dual inverse impedances $Z_a$ and $Z_b$ satisfying:

$$Z_a(j\omega)\, Z_b(j\omega) = R_0^2$$

Under this dual condition, the input impedance remains **strictly equal to $R_0$ at every frequency** ($Z_{\text{in}}(j\omega) = R_0$ when terminated in $R_0$), while the voltage transfer ratio is $H(j\omega) = \frac{1}{1 + Z_a(j\omega)/R_0}$.

---

[[INDEX|← Syllabus]] | [[13-Fourier-Analysis|← Previous]] | [[15-Network-Synthesis|Next →]]