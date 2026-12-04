---
subject: "Electromagnetics and Antenna Theory"
topic: 11
status: figures-pending
tags:
  - ec
  - electromagnetics
---

[[INDEX|← Syllabus]] | [[10-Electromagnetic-Wave-Propagation|← Previous]] | [[12-Smith-Chart-and-Impedance-Matching|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 11. Transmission Lines

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Transmission Lines))
    Fundamentals and Equations
      Lumped vs Distributed Parameters R L G C
      Coaxial Two-Wire and Parallel-Plate Formulas
      Telegraphers Equations and Wave Solutions
      Propagation Constant and Characteristic Impedance
    Special Line Regimes
      Lossless Low-Loss and Distortionless Lines
      Heaviside Condition and Frequency Limits
    Terminated Lines and Standing Waves
      Reflection Coefficient and Input Impedance
      Standing Waves VSWR Return and Mismatch Loss
      Short Open Matched and Reactive Loads
      Half-Wave Quarter-Wave and Eighth-Wave Lines
    Power Transients and Planar Lines
      Incident Reflected Net Power and Maximum Transfer
      Step Voltage Reflections Bounce Diagram and TDR
      Microstrip Stripline and Coplanar Waveguide
```

---

## 11.1 Transmission Line Fundamentals

### 11.1.1 Need for transmission line analysis

In low-frequency lumped-element circuit theory, wires connecting components are treated as equipotential nodes because the physical length $l$ of the interconnection is negligible compared to the signal wavelength $\lambda = v_p / f$ ($l \ll \lambda$). When signal frequencies enter the RF, microwave, or high-speed digital regimes ($l \gtrsim 0.01\lambda\text{--}0.1\lambda$), finite wave propagation delay causes voltage and current to vary continuously in both **space ($z$) and time ($t$)** along the conductors. **Transmission line theory** bridges lumped circuit theory and full-wave Maxwell field theory by modeling transverse electromagnetic (TEM) wave propagation through **distributed circuit parameters**.

### 11.1.2 Types of transmission lines

Transmission lines fall into two structural categories:

1. **Balanced Two-Conductor Lines:** Both conductors carry equal and opposite currents symmetrically with respect to ground (e.g., **parallel two-wire line**, **twisted pair**, **shielded twisted pair**).
2. **Unbalanced Lines:** One conductor serves as a ground reference plane or outer shield while the other carries the signal (e.g., **coaxial cable**, **parallel-plate line**, **microstrip line**, **stripline**, **coplanar waveguide**).

![Figure 11.1](./assets/Figure-11.1.png)
> *Figure 11.1: Common transmission line cross-sections showing electric field $\mathbf{E}$ (solid) and magnetic field $\mathbf{H}$ (dashed) lines for (a) coaxial cable, (b) parallel two-wire line, and (c) parallel-plate transmission line.*

### 11.1.3 Distributed parameters R, L, G, C

Every uniform two-conductor transmission line is completely characterized by four **primary distributed parameters per unit length** along the propagation axis $z$:

1. **Series Resistance per unit length ($R$, $\Omega/\text{m}$):** Accounts for finite conductor conductivity $\sigma_c$ and high-frequency skin effect losses in both conductors.
2. **Series Inductance per unit length ($L$, $\text{H/m}$):** Accounts for magnetic flux linkage surrounding (and inside) the current-carrying conductors.
3. **Shunt Conductance per unit length ($G$, $\text{S/m}$):** Accounts for dielectric leakage and dielectric polarization loss ($\sigma_d, \varepsilon''$) in the insulating medium separating the conductors.
4. **Shunt Capacitance per unit length ($C$, $\text{F/m}$):** Accounts for electric charge storage between the two conductors separated by dielectric permittivity $\varepsilon$.

> [!important] Key Fact
> **Universal Product Identities ($LC$ and $G/C$):** For *any* uniform two-conductor transmission line embedded in a homogeneous medium of parameters $(\varepsilon, \mu, \sigma_d)$, the external inductance and capacitance per unit length satisfy $L_{\text{ext}} C = \mu\varepsilon = \dfrac{1}{v_p^2}$, while shunt conductance and capacitance satisfy $\dfrac{G}{C} = \dfrac{\sigma_d}{\varepsilon}$!

### 11.1.4 Parameters of coaxial, two-wire, and parallel-plate lines

| Transmission Line Geometry | Series Resistance $R$ ($\Omega/\text{m}$) | Series Inductance $L$ ($\text{H/m}$) | Shunt Conductance $G$ ($\text{S/m}$) | Shunt Capacitance $C$ ($\text{F/m}$) |
| :--- | :--- | :--- | :--- | :--- |
| **Coaxial Cable** (inner radius $a$, outer inner-radius $b$, $\delta \ll a$) | $\dfrac{R_s}{2\pi}\left(\dfrac{1}{a} + \dfrac{1}{b}\right)$ | $\dfrac{\mu}{2\pi}\ln\left(\dfrac{b}{a}\right)$ | $\dfrac{2\pi\sigma_d}{\ln(b/a)}$ | $\dfrac{2\pi\varepsilon}{\ln(b/a)}$ |
| **Two-Wire Line** (wire radius $a$, center spacing $D \gg 2a$) | $\dfrac{R_s}{\pi a}$ | $\dfrac{\mu}{\pi}\operatorname{arcosh}\!\left(\dfrac{D}{2a}\right) \approx \dfrac{\mu}{\pi}\ln\!\left(\dfrac{D}{a}\right)$ | $\dfrac{\pi\sigma_d}{\operatorname{arcosh}(D/2a)} \approx \dfrac{\pi\sigma_d}{\ln(D/a)}$ | $\dfrac{\pi\varepsilon}{\operatorname{arcosh}(D/2a)} \approx \dfrac{\pi\varepsilon}{\ln(D/a)}$ |
| **Parallel-Plate Line** (plate width $w$, spacing $d$, $w \gg d$) | $\dfrac{2 R_s}{w}$ | $\dfrac{\mu d}{w}$ | $\dfrac{\sigma_d w}{d}$ | $\dfrac{\varepsilon w}{d}$ |

*(where $R_s = \sqrt{\dfrac{\pi f \mu_c}{\sigma_c}} = \dfrac{1}{\sigma_c \delta}$ is the high-frequency conductor surface resistance.)*

### 11.1.5 Equivalent circuit of an elementary section

Modeling an infinitesimal length $\Delta z$ of a uniform transmission line between $z$ and $z + \Delta z$ yields a lumped two-port cascade element with series impedance $(R + j\omega L)\Delta z$ and shunt admittance $(G + j\omega C)\Delta z$.

![Figure 11.2](./assets/Figure-11.2.png)
> *Figure 11.2: Lumped-element distributed equivalent circuit of an infinitesimal transmission line section of length $\Delta z$ showing series resistance $R\,\Delta z$, series inductance $L\,\Delta z$, shunt conductance $G\,\Delta z$, shunt capacitance $C\,\Delta z$, and terminal voltages and currents.*

---

## 11.2 Transmission Line Equations

### 11.2.1 Telegrapher's equations

Applying Kirchhoff's Voltage Law (KVL) around the outer loop and Kirchhoff's Current Law (KCL) at the upper-right node of the elementary section $\Delta z$ in Figure 11.2:

1. **KVL around loop:**
   $$v(z, t) - R\,\Delta z\,i(z, t) - L\,\Delta z\frac{\partial i(z, t)}{\partial t} - v(z + \Delta z, t) = 0$$
   Dividing by $\Delta z$ and taking the limit $\Delta z \to 0$:
   $$\frac{\partial v(z, t)}{\partial z} = -R\,i(z, t) - L\frac{\partial i(z, t)}{\partial t}$$
2. **KCL at node $(z + \Delta z)$:**
   $$i(z, t) - G\,\Delta z\,v(z + \Delta z, t) - C\,\Delta z\frac{\partial v(z + \Delta z, t)}{\partial t} - i(z + \Delta z, t) = 0$$
   Dividing by $\Delta z$ and taking $\Delta z \to 0$:
   $$\frac{\partial i(z, t)}{\partial z} = -G\,v(z, t) - C\frac{\partial v(z, t)}{\partial t}$$

These two coupled first-order PDEs are the **time-domain Telegrapher's equations**. For **time-harmonic steady-state excitation** ($v(z, t) = \operatorname{Re}\{V_s(z)e^{j\omega t}\}$, $i(z, t) = \operatorname{Re}\{I_s(z)e^{j\omega t}\}$), they become the **phasor Telegrapher's equations**:

$$\frac{dV_s(z)}{dz} = -(R + j\omega L)I_s(z), \qquad \frac{dI_s(z)}{dz} = -(G + j\omega C)V_s(z)$$

### 11.2.2 Wave equations for voltage and current

Differentiating the first phasor Telegrapher's equation with respect to $z$ and substituting the second yields two decoupled second-order **transmission line Helmholtz (wave) equations**:

$$\frac{d^2 V_s(z)}{dz^2} - \gamma^2 V_s(z) = 0, \qquad \frac{d^2 I_s(z)}{dz^2} - \gamma^2 I_s(z) = 0$$

where $\gamma \triangleq \sqrt{(R + j\omega L)(G + j\omega C)}$ is the complex propagation constant.

### 11.2.3 General solution and propagation constant

The general phasor solutions for voltage and current along the line are superpositions of a **forward-traveling wave** ($+z$ direction) and a **backward-traveling (reflected) wave** ($-z$ direction):

$$V_s(z) = V_0^+ e^{-\gamma z} + V_0^- e^{+\gamma z}$$

$$I_s(z) = I_0^+ e^{-\gamma z} + I_0^- e^{+\gamma z} = \frac{V_0^+}{Z_0} e^{-\gamma z} - \frac{V_0^-}{Z_0} e^{+\gamma z}$$

where the **complex propagation constant** $\gamma$ is:

$$\gamma = \alpha + j\beta = \sqrt{(R + j\omega L)(G + j\omega C)} \qquad \left[\text{m}^{-1}\right]$$

### 11.2.4 Characteristic impedance

The **characteristic impedance** $Z_0$ of a transmission line is defined as the complex ratio of voltage phasor to current phasor for a **single forward-traveling wave** ($V_0^- = 0$):

$$Z_0 \triangleq \frac{V_0^+}{I_0^+} = -\frac{V_0^-}{I_0^-} = \sqrt{\frac{R + j\omega L}{G + j\omega C}} = R_0 + j X_0 \qquad \left[\Omega\right]$$

> [!warning] Common Pitfall
> **Characteristic Impedance $Z_0$ vs. Input Impedance $Z_{\text{in}}$:** $Z_0$ is an intrinsic property of the transmission line's cross-section and material parameters $(R, L, G, C)$—it is **completely independent of line length $l$ and load impedance $Z_L$**. Only when a line is infinitely long or terminated in $Z_L = Z_0$ does $Z_{\text{in}} = Z_0$.

### 11.2.5 Attenuation and phase constants

Separating $\gamma = \sqrt{(R + j\omega L)(G + j\omega C)}$ into real and imaginary parts gives:

* **Attenuation Constant ($\alpha = \operatorname{Re}\{\gamma\}$, $\text{Np/m}$):** Governs exponential amplitude decay $e^{-\alpha z}$ along the line ($\alpha_{\text{dB/m}} \approx 8.686\,\alpha_{\text{Np/m}}$).
* **Phase Constant ($\beta = \operatorname{Im}\{\gamma\}$, $\text{rad/m}$):** Governs spatial phase accumulation $e^{-j\beta z}$.

### 11.2.6 Phase velocity and wavelength

$$v_p = \frac{\omega}{\beta} \qquad \left[\text{m/s}\right], \qquad \lambda = \frac{2\pi}{\beta} = \frac{v_p}{f} \qquad \left[\text{m}\right]$$

---


![Figure 11.8](./assets/Figure-11.8.png)
> *Figure 11.8: Distributed lumped-element $\Delta z$ equivalent circuit of a two-conductor transmission line ($R', L', G', C'$).*

## 11.3 Special Cases of Transmission Lines

### 11.3.1 Lossless line

In an **ideal lossless transmission line** ($R = 0$, $G = 0$), zero power is dissipated as heat along the line:

$$\gamma = \sqrt{(j\omega L)(j\omega C)} = j\omega\sqrt{LC} \implies \alpha = 0, \qquad \beta = \omega\sqrt{LC}$$

$$Z_0 = \sqrt{\frac{L}{C}} \quad (\text{purely real } R_0), \qquad v_p = \frac{\omega}{\beta} = \frac{1}{\sqrt{LC}} = \frac{1}{\sqrt{\mu\varepsilon}} = \frac{c_0}{\sqrt{\mu_r \varepsilon_r}}$$

### 11.3.2 Low-loss line

In practical RF/microwave lines where series resistance and shunt conductance are small compared to reactances ($R \ll \omega L$ and $G \ll \omega C$), factoring $(j\omega L)(j\omega C)$ and applying the binomial approximation $(1 + x)^{1/2} \approx 1 + \frac{x}{2}$ yields:

$$\gamma = j\omega\sqrt{LC}\left(1 + \frac{R}{j\omega L}\right)^{1/2}\left(1 + \frac{G}{j\omega C}\right)^{1/2} \approx j\omega\sqrt{LC}\left[1 - j\left(\frac{R}{2\omega L} + \frac{G}{2\omega C}\right)\right]$$

Separating real and imaginary parts gives the standard **low-loss formulas**:

$$\alpha \approx \frac{1}{2}\left(R\sqrt{\frac{C}{L}} + G\sqrt{\frac{L}{C}}\right) = \frac{R}{2 Z_0} + \frac{G Z_0}{2} = \alpha_c + \alpha_d, \qquad \beta \approx \omega\sqrt{LC}\left[1 + \frac{1}{8}\left(\frac{R}{\omega L} - \frac{G}{\omega C}\right)^2\right] \approx \omega\sqrt{LC}$$

$$Z_0 \approx \sqrt{\frac{L}{C}}\left[1 - j\left(\frac{R}{2\omega L} - \frac{G}{2\omega C}\right)\right] \approx \sqrt{\frac{L}{C}}$$

### 11.3.3 Distortionless line and Heaviside condition

In general lossy lines, both $\alpha(\omega)$ and $v_p(\omega) = \omega/\beta(\omega)$ vary with frequency, causing wideband pulses to suffer **amplitude and phase (group-delay) distortion**. Oliver Heaviside showed that if the line parameters satisfy the **Heaviside distortionless condition**:

$$\frac{R}{L} = \frac{G}{C} \qquad \Longleftrightarrow \qquad R C = L G$$

then $\gamma = \sqrt{(R + j\omega L)\frac{C}{L}(R + j\omega L)} = \sqrt{\frac{C}{L}}(R + j\omega L)$, yielding:

$$\alpha = R\sqrt{\frac{C}{L}} = \sqrt{RG} \quad (\text{constant!}), \qquad \beta = \omega\sqrt{LC} \implies v_p = \frac{1}{\sqrt{LC}} \quad (\text{constant!}), \qquad Z_0 = \sqrt{\frac{L}{C}} \quad (\text{purely real!})$$

Thus, a **distortionless line** attenuates all frequencies equally and propagates all spectral components at the exact same speed $v_p$, preserving pulse shape (historically achieved on telephone cables by adding series **loading coils** to increase $L$ so $L/R = C/G$).

### 11.3.4 Line at high frequencies

At very high frequencies ($\omega L \gg R$ and $\omega C \gg G$), the line approaches the low-loss regime where $\beta \approx \omega\sqrt{LC}$ and $Z_0 \approx \sqrt{L/C}$ (note that $R \propto \sqrt{f}$ due to skin effect and $G \propto f\tan\delta$, so $\alpha$ increases with frequency).

### 11.3.5 Line at low frequencies

At very low (audio/voice) frequencies where $R \gg \omega L$ and $G \ll \omega C$ (typical of twisted-pair telephone lines):

$$\gamma \approx \sqrt{j\omega R C} = \sqrt{\frac{\omega R C}{2}}(1 + j) \implies \alpha = \beta \approx \sqrt{\frac{\omega R C}{2}}, \qquad Z_0 \approx \sqrt{\frac{R}{j\omega C}} = \sqrt{\frac{R}{\omega C}}\,e^{-j45^\circ}$$

| Line Regime | Parameter Condition | Attenuation Constant $\alpha$ | Phase Constant $\beta$ | Characteristic Impedance $Z_0$ | Phase Velocity $v_p$ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Lossless** | $R = 0,\ G = 0$ | $0$ | $\omega\sqrt{LC}$ | $\sqrt{\dfrac{L}{C}}$ | $\dfrac{1}{\sqrt{LC}}$ |
| **Low-Loss** | $R \ll \omega L,\ G \ll \omega C$ | $\dfrac{R}{2Z_0} + \dfrac{G Z_0}{2}$ | $\approx \omega\sqrt{LC}$ | $\approx \sqrt{\dfrac{L}{C}}$ | $\approx \dfrac{1}{\sqrt{LC}}$ |
| **Distortionless** | $\dfrac{R}{L} = \dfrac{G}{C}$ | $R\sqrt{\dfrac{C}{L}} = \sqrt{RG}$ | $\omega\sqrt{LC}$ | $\sqrt{\dfrac{L}{C}}$ | $\dfrac{1}{\sqrt{LC}}$ |
| **General Lossy** | Arbitrary $R, L, G, C$ | $\operatorname{Re}\big\{\sqrt{(R+j\omega L)(G+j\omega C)}\big\}$ | $\operatorname{Im}\big\{\sqrt{(R+j\omega L)(G+j\omega C)}\big\}$ | $\sqrt{\dfrac{R + j\omega L}{G + j\omega C}}$ | $\dfrac{\omega}{\beta}$ |

---


![Figure 11.9](./assets/Figure-11.9.png)
> *Figure 11.9: Phase velocity $v_p(\omega)$ and attenuation $\alpha(\omega)$ dispersion curves comparing lossless, distortionless ($R'/L' = G'/C'$), and general lossy lines.*

## 11.4 Terminated Lines

Consider a transmission line of length $l$, characteristic impedance $Z_0$, and propagation constant $\gamma$ driven at the **generator (source) end** ($z = -l$) and terminated at the **load end** ($z = 0$) in an arbitrary complex load impedance $Z_L = R_L + j X_L$. Define the distance measured **backward from the load** as $d \triangleq -z \in [0, l]$ (so $d = 0$ at the load and $d = l$ at the generator).

![Figure 11.3](./assets/Figure-11.3.png)
> *Figure 11.3: Terminated transmission line of length $l$ and characteristic impedance $Z_0$ connecting a generator $(V_g, Z_g)$ at $z = -l$ ($d = l$) to a load impedance $Z_L$ at $z = 0$ ($d = 0$), showing forward and reflected waves and input impedance $Z_{\text{in}}(d)$.*

### 11.4.1 Input impedance of a terminated line

In terms of distance $d = -z$ from the load ($d = 0$):

$$V_s(d) = V_0^+ e^{\gamma d} + V_0^- e^{-\gamma d}, \qquad I_s(d) = \frac{V_0^+}{Z_0} e^{\gamma d} - \frac{V_0^-}{Z_0} e^{-\gamma d}$$

At the load ($d = 0$), Ohm's law requires $Z_L = \frac{V_s(0)}{I_s(0)} = Z_0 \frac{V_0^+ + V_0^-}{V_0^+ - V_0^-}$. Substituting $V_0^- = \Gamma_L V_0^+$ gives the **input impedance $Z_{\text{in}}(d)$** looking toward the load at distance $d$ from the load:

1. **General Lossy Line ($\gamma = \alpha + j\beta$):**
   $$Z_{\text{in}}(d) = \frac{V_s(d)}{I_s(d)} = Z_0 \frac{Z_L + Z_0 \tanh(\gamma d)}{Z_0 + Z_L \tanh(\gamma d)}$$
2. **Lossless Line ($\gamma = j\beta \implies \tanh(j\beta d) = j\tan(\beta d)$):**
   $$Z_{\text{in}}(d) = Z_0 \frac{Z_L + j Z_0 \tan(\beta d)}{Z_0 + j Z_L \tan(\beta d)}$$

### 11.4.2 Voltage reflection coefficient

The **load voltage reflection coefficient** $\Gamma_L$ is defined as the complex ratio of the reflected voltage wave phasor $V_0^-$ to the incident voltage wave phasor $V_0^+$ at the load ($d = 0$):

$$\Gamma_L \triangleq \frac{V_0^-}{V_0^+} = \frac{Z_L - Z_0}{Z_L + Z_0} = |\Gamma_L|\,e^{j\theta_\Gamma} \qquad \Longleftrightarrow \qquad \frac{Z_L}{Z_0} = z_L = \frac{1 + \Gamma_L}{1 - \Gamma_L}$$

*(Note that the current reflection coefficient at the load is $\Gamma_I = \dfrac{I_0^-}{I_0^+} = -\Gamma_L$.)*

### 11.4.3 Reflection coefficient at any point

At distance $d$ toward the generator from the load, the generalized reflection coefficient $\Gamma(d)$ is the ratio of the backward-traveling voltage wave to the forward-traveling voltage wave at position $d$:

$$\Gamma(d) = \frac{V_0^- e^{-\gamma d}}{V_0^+ e^{+\gamma d}} = \Gamma_L e^{-2\gamma d} = \Gamma_L e^{-2\alpha d} e^{-j 2\beta d}$$

On a **lossless line** ($\alpha = 0$), $|\Gamma(d)| = |\Gamma_L|$ remains **constant everywhere** along the line, while its phase rotates clockwise by $2\beta d = \frac{4\pi d}{\lambda}$ as $d$ increases toward the generator!

### 11.4.4 Standing waves

On a lossless line, superimposing the incident and reflected voltage waves $V_s(d) = V_0^+ e^{j\beta d}\big[1 + |\Gamma_L|e^{j(\theta_\Gamma - 2\beta d)}\big]$ reveals that the voltage magnitude $|V_s(d)|$ oscillates spatially between periodic peaks and valleys:

$$|V_s(d)| = |V_0^+|\sqrt{1 + |\Gamma_L|^2 + 2|\Gamma_L|\cos(\theta_\Gamma - 2\beta d)}$$

* **Voltage Maxima ($V_{\max}$):** Occur whenever $\theta_\Gamma - 2\beta d_{\max} = -2n\pi$ ($n = 0, 1, 2, \dots$), giving:
  $$V_{\max} = |V_0^+|(1 + |\Gamma_L|), \qquad I_{\min} = \frac{|V_0^+|}{Z_0}(1 - |\Gamma_L|)$$
* **Voltage Minima ($V_{\min}$):** Occur whenever $\theta_\Gamma - 2\beta d_{\min} = -(2n + 1)\pi$, giving:
  $$V_{\min} = |V_0^+|(1 - |\Gamma_L|), \qquad I_{\max} = \frac{|V_0^+|}{Z_0}(1 + |\Gamma_L|)$$
* **Spatial Spacing:**
  * Distance between two consecutive voltage maxima (or two consecutive minima) is **$\dfrac{\lambda}{2}$**.
  * Distance between a voltage maximum and the adjacent voltage minimum is **$\dfrac{\lambda}{4}$**.
  * Voltage maxima coincide with **current minima** (and maximum real impedance $Z_{\text{in}}(d_{\max}) = Z_0 \cdot \text{VSWR}$), while voltage minima coincide with **current maxima** (and minimum real impedance $Z_{\text{in}}(d_{\min}) = Z_0 / \text{VSWR}$).

![Figure 11.4](./assets/Figure-11.4.png)
> *Figure 11.4: Standing wave voltage envelope $|V_s(d)|$ and current envelope $|I_s(d)|$ along a mismatched lossless transmission line ($0 < |\Gamma_L| < 1$), highlighting $V_{\max} = |V_0^+|(1 + |\Gamma_L|)$, $V_{\min} = |V_0^+|(1 - |\Gamma_L|)$, $\lambda/2$ period between adjacent minima, and $\lambda/4$ shift between voltage and current peaks.*

### 11.4.5 Voltage standing wave ratio (VSWR)

The **Voltage Standing Wave Ratio ($\text{VSWR}$ or $S$)** is a dimensionless real number quantifying the degree of impedance mismatch on a lossless line:

$$\text{VSWR} = S \triangleq \frac{V_{\max}}{V_{\min}} = \frac{I_{\max}}{I_{\min}} = \frac{1 + |\Gamma_L|}{1 - |\Gamma_L|} \in [1, \infty) \qquad \Longleftrightarrow \qquad |\Gamma_L| = \frac{\text{VSWR} - 1}{\text{VSWR} + 1}$$

### 11.4.6 Return loss and mismatch loss

1. **Return Loss ($\text{RL}$, $\text{dB}$):** Expresses how many decibels the reflected power is below the incident power (a positive dB value for passive loads; higher $\text{RL}$ means better matching):
   $$\text{RL} \triangleq -20\log_{10}|\Gamma_L| = 20\log_{10}\left(\frac{\text{VSWR} + 1}{\text{VSWR} - 1}\right) \qquad \left[\text{dB}\right]$$
2. **Mismatch Loss ($\text{ML}$, $\text{dB}$):** Expresses the transmission power loss (in dB) caused by reflection at the load ($P_{\text{transmitted}} / P_{\text{incident}} = 1 - |\Gamma_L|^2$):
   $$\text{ML} \triangleq -10\log_{10}\big(1 - |\Gamma_L|^2\big) \qquad \left[\text{dB}\right]$$

### 11.4.7 Maximum and minimum impedance points

At any voltage maximum ($d = d_{\max}$, where $\Gamma(d_{\max}) = +|\Gamma_L|$) and voltage minimum ($d = d_{\min}$, where $\Gamma(d_{\min}) = -|\Gamma_L|$), the input impedance on a lossless line is **purely real**:

$$Z_{\text{in}}(d_{\max}) = R_{\max} = Z_0\left(\frac{1 + |\Gamma_L|}{1 - |\Gamma_L|}\right) = Z_0 \cdot \text{VSWR}, \qquad Z_{\text{in}}(d_{\min}) = R_{\min} = Z_0\left(\frac{1 - |\Gamma_L|}{1 + |\Gamma_L|}\right) = \frac{Z_0}{\text{VSWR}}$$

---

## 11.5 Special Terminations

### 11.5.1 Short-circuited line

Setting $Z_L = 0$ on a lossless line gives $\Gamma_L = \frac{0 - Z_0}{0 + Z_0} = -1$ ($|\Gamma_L| = 1$, $\theta_\Gamma = 180^\circ$), $\text{VSWR} = \infty$, $V_s(d) = 2j V_0^+ \sin(\beta d)$, $I_s(d) = \frac{2 V_0^+}{Z_0}\cos(\beta d)$, and **purely reactive input impedance**:

$$Z_{\text{in,sc}}(d) = j Z_0 \tan(\beta d)$$

### 11.5.2 Open-circuited line

Setting $Z_L \to \infty$ on a lossless line gives $\Gamma_L = +1$ ($|\Gamma_L| = 1$, $\theta_\Gamma = 0^\circ$), $\text{VSWR} = \infty$, $V_s(d) = 2 V_0^+ \cos(\beta d)$, $I_s(d) = j\frac{2 V_0^+}{Z_0}\sin(\beta d)$, and **purely reactive input impedance**:

$$Z_{\text{in,oc}}(d) = -j Z_0 \cot(\beta d)$$

*(Notice the exact geometric product identity:* $Z_{\text{in,sc}}(d)\,Z_{\text{in,oc}}(d) = Z_0^2$*!)*

![Figure 11.5](./assets/Figure-11.5.png)
> *Figure 11.5: Normalized input reactance $X_{\text{in}}/Z_0$ versus electrical length $d/\lambda$ for a lossless short-circuited line ($X_{\text{sc}}/Z_0 = \tan\beta d$, solid) and open-circuited line ($X_{\text{oc}}/Z_0 = -\cot\beta d$, dashed), showing alternating inductive ($X > 0$) and capacitive ($X < 0$) regions every $\lambda/4$.*

### 11.5.3 Matched line

Setting $Z_L = Z_0$ gives $\Gamma_L = 0$, $\text{VSWR} = 1$, $\text{RL} = \infty\ \text{dB}$, $\text{ML} = 0\ \text{dB}$, zero reflected wave ($V_0^- = 0$), constant voltage amplitude $|V_s(d)| = |V_0^+|$ everywhere, and $Z_{\text{in}}(d) = Z_0$ for all lengths $d$.

### 11.5.4 Reactive loads

When a lossless line is terminated in a purely reactive load $Z_L = j X_L$ (ideal inductor or capacitor), $|\Gamma_L| = \left|\frac{j X_L - Z_0}{j X_L + Z_0}\right| = 1$ and $\text{VSWR} = \infty$: 100% of incident power is reflected, shifting the standing wave pattern laterally without dissipating any real power.

### 11.5.5 Line as reactive element

At microwave frequencies where lumped coils and capacitors become self-resonant and lossy, short-circuited and open-circuited transmission line stubs synthesize high-$Q$ inductors and capacitors:

| Line Length Range | Short-Circuited Stub ($Z_{\text{sc}} = jZ_0\tan\beta d$) | Open-Circuited Stub ($Z_{\text{oc}} = -jZ_0\cot\beta d$) |
| :--- | :--- | :--- |
| **$0 < d < \lambda/4$** ($0 < \beta d < \pi/2$) | **Inductive** ($X_{\text{in}} > 0$, $L_{\text{eq}} = \frac{Z_0}{\omega}\tan\beta d$) | **Capacitive** ($X_{\text{in}} < 0$, $C_{\text{eq}} = \frac{1}{\omega Z_0}\tan\beta d$) |
| **$\lambda/4 < d < \lambda/2$** ($\pi/2 < \beta d < \pi$) | **Capacitive** ($X_{\text{in}} < 0$) | **Inductive** ($X_{\text{in}} > 0$) |

### 11.5.6 Determination of Z0 and gamma from open and short measurements

For an **arbitrary lossy transmission line** of physical length $l$, measuring its input impedance with the far end open-circuited ($Z_{\text{oc}} = Z_0\coth(\gamma l)$) and short-circuited ($Z_{\text{sc}} = Z_0\tanh(\gamma l)$) directly determines both $Z_0$ and $\gamma$:

$$Z_0 = \sqrt{Z_{\text{oc}}\,Z_{\text{sc}}}, \qquad \tanh(\gamma l) = \sqrt{\frac{Z_{\text{sc}}}{Z_{\text{oc}}}} \implies \gamma = \frac{1}{l}\operatorname{artanh}\!\sqrt{\frac{Z_{\text{sc}}}{Z_{\text{oc}}}}$$

---

## 11.6 Special Lengths of Lines

### 11.6.1 Half-wave line

When a lossless line has electrical length equal to an integer multiple of a **half-wavelength** ($d = n\frac{\lambda}{2}$, so $\beta d = n\pi$ and $\tan(\beta d) = 0$):

$$Z_{\text{in}}\!\left(d = n\frac{\lambda}{2}\right) = Z_0 \frac{Z_L + j Z_0(0)}{Z_0 + j Z_L(0)} = Z_L$$

A **half-wave line repeats the exact load impedance** $Z_L$ at its input regardless of the line's characteristic impedance $Z_0$—acting as a transparent $1:1$ impedance repeater (widely used in radomes and remote impedance measurements).

### 11.6.2 Quarter-wave line (impedance transformer)

When a lossless line has electrical length equal to an odd multiple of a **quarter-wavelength** ($d = (2n + 1)\frac{\lambda}{4}$, so $\beta d = (2n+1)\frac{\pi}{2}$ and $\tan(\beta d) \to \infty$):

$$Z_{\text{in}}\!\left(d = \frac{\lambda}{4}\right) = \lim_{\beta d \to \pi/2} Z_0 \frac{Z_L / \tan(\beta d) + j Z_0}{Z_0 / \tan(\beta d) + j Z_L} = \frac{Z_0^2}{Z_L} \qquad \Longleftrightarrow \qquad \frac{Z_{\text{in}}}{Z_0} = \frac{Z_0}{Z_L}$$

A **quarter-wave line acts as an impedance inverter**: it transforms a low impedance into a high impedance, a short circuit ($Z_L = 0$) into an open circuit ($Z_{\text{in}} \to \infty$), an open circuit ($Z_L \to \infty$) into a short circuit ($Z_{\text{in}} = 0$), and matches any real load $R_L$ to a real source/line impedance $Z_{\text{in}}$ when $Z_0 = \sqrt{Z_{\text{in}} R_L}$.

### 11.6.3 Eighth-wave line

When $d = \frac{\lambda}{8}$ ($\beta d = \frac{\pi}{4}$, $\tan(\beta d) = 1$):

$$Z_{\text{in}}\!\left(d = \frac{\lambda}{8}\right) = Z_0 \frac{Z_L + j Z_0}{Z_0 + j Z_L}$$

For **any purely resistive load** $Z_L = R_L$, the numerator $R_L + j Z_0$ and denominator $Z_0 + j R_L$ have identical magnitudes $\sqrt{R_L^2 + Z_0^2}$, so $\left|Z_{\text{in}}(\lambda/8)\right| = Z_0$!

### 11.6.4 Quarter-wave line as an insulator and resonant circuit

1. **Quarter-Wave Metallic Insulator:** A short-circuited $\lambda/4$ stub connected in shunt across a two-wire or coaxial transmission line presents an **infinite input impedance** ($Z_{\text{in,sc}}(\lambda/4) = j Z_0 \tan(\pi/2) \to \infty$) at the operating frequency $f_0$, acting as a rigid mechanical support bracket with zero RF loading while safely grounding DC/lightning surges!
2. **Quarter-Wave Resonant Circuit:** Near resonance $f = f_0 + \Delta f$ ($\Delta f \ll f_0$), a slightly lossy short-circuited $\lambda/4$ stub behaves identically to a **parallel $RLC$ tank circuit** with resonant frequency $f_0 = \frac{v_p}{4l}$ and unloaded quality factor $Q_0 = \frac{\beta}{2\alpha}$, whereas a $\lambda/2$ short-circuited stub behaves as a **series $RLC$ resonant circuit**.

---


![Figure 11.10](./assets/Figure-11.10.png)
> *Figure 11.10: Quarter-wave ($\lambda/4$) impedance inverter ($Z_{in} = Z_0^2/Z_L$) and half-wave ($\lambda/2$) 1:1 impedance repeater ($Z_{in} = Z_L$).*

## 11.7 Power on Transmission Lines

### 11.7.1 Incident, reflected, and net power

Using peak phasor amplitudes ($V_s, I_s$) on a lossless line ($Z_0 = R_0$ purely real), the time-average power at distance $d$ from the load is:

$$P_{\text{avg}}(d) = \frac{1}{2}\operatorname{Re}\Big\{V_s(d) I_s^*(d)\Big\} = \frac{1}{2}\operatorname{Re}\left\{\frac{|V_0^+|^2}{Z_0}\Big(1 - |\Gamma_L|^2 + \Gamma_L e^{-j2\beta d} - \Gamma_L^* e^{+j2\beta d}\Big)\right\}$$

Because $\Gamma_L e^{-j2\beta d} - \Gamma_L^* e^{+j2\beta d} = 2j\operatorname{Im}\{\Gamma_L e^{-j2\beta d}\}$ is purely imaginary, its real part vanishes identically, yielding:

$$P_{\text{net}} = P_{\text{inc}} - P_{\text{ref}} = \frac{|V_0^+|^2}{2 Z_0} - \frac{|V_0^-|^2}{2 Z_0} = \frac{|V_0^+|^2}{2 Z_0}\Big(1 - |\Gamma_L|^2\Big) \qquad \left[\text{W}\right]$$

where $P_{\text{inc}} = \frac{|V_0^+|^2}{2 Z_0}$ is the incident power and $P_{\text{ref}} = |\Gamma_L|^2 P_{\text{inc}}$ is the reflected power.

### 11.7.2 Power loss in a line

On a **lossy transmission line** ($\alpha > 0$) of length $l$, incident power decays as $e^{-2\alpha z}$, so the net average power dissipated along the line equals the difference between input power entering at $d = l$ and load power delivered at $d = 0$:

$$P_{\text{loss}} = P_{\text{in}}(d = l) - P_L(d = 0) = \frac{|V_0^+|^2}{2\operatorname{Re}\{Z_0\}}\Big[\big(e^{2\alpha l} - 1\big) + |\Gamma_L|^2\big(1 - e^{-2\alpha l}\big)\Big]$$

*(Notice that high VSWR ($|\Gamma_L| > 0$) increases standing-wave current peaks and thereby increases conductor losses along a lossy line!)*

### 11.7.3 Power in terms of VSWR

Substituting $V_{\max} = |V_0^+|(1 + |\Gamma_L|)$ and $V_{\min} = |V_0^+|(1 - |\Gamma_L|)$ into $P_{\text{net}} = \frac{|V_0^+|^2}{2 Z_0}(1 - |\Gamma_L|^2)$ yields the practical measurement formula:

$$P_{\text{net}} = \frac{V_{\max}\,V_{\min}}{2 Z_0} = \frac{V_{\max}^2}{2 Z_0 \cdot \text{VSWR}} = \frac{V_{\min}^2 \cdot \text{VSWR}}{2 Z_0}$$

### 11.7.4 Maximum power transfer

When a generator with Thevenin phasor voltage $V_g$ and internal impedance $Z_g = R_g + j X_g$ feeds a lossless line of length $l$ and characteristic impedance $Z_0$, the input voltage at the generator terminals ($d = l$) is $V_{\text{in}} = V_g \frac{Z_{\text{in}}}{Z_g + Z_{\text{in}}}$, giving forward wave amplitude $V_0^+ = \frac{V_g Z_0}{Z_g + Z_0}\frac{e^{-j\beta l}}{1 - \Gamma_g \Gamma_L e^{-j2\beta l}}$ (where $\Gamma_g = \frac{Z_g - Z_0}{Z_g + Z_0}$):

1. **Conjugate Match ($Z_{\text{in}} = Z_g^*$):** Delivers the absolute maximum available generator power $P_{\text{avail}} = \frac{|V_g|^2}{8 R_g}$ into the line (though multiple reflections persist between load and generator if $Z_L \ne Z_0$).
2. **Reflectionless (Iterative) Match ($Z_L = Z_0$ and $Z_g = Z_0$):** Eliminates reflections at *both* ends ($\Gamma_L = 0$, $\Gamma_g = 0$), delivering maximum power $P_{\text{max}} = \frac{|V_g|^2}{8 Z_0}$ with $\text{VSWR} = 1$ independent of line length $l$.

---


![Figure 11.11](./assets/Figure-11.11.png)
> *Figure 11.11: Incident power $P^+$, reflected power $P^- = |\Gamma|^2 P^+$, and net delivered load power $P_L = P^+(1 - |\Gamma|^2)$ on a mismatched line.*

## 11.8 Transients on Transmission Lines

In high-speed digital interconnects, radar pulse-forming networks, and power-line fault analysis, sources switch steps or pulses rather than single-frequency sinusoids, requiring **time-domain transient analysis**.

### 11.8.1 Step voltage on a line

Consider a lossless transmission line of length $l$, characteristic impedance $Z_0$, and propagation velocity $v_p = 1/\sqrt{LC}$ (one-way transit time $T = l / v_p$), initially uncharged ($v(z, 0^-) = 0$, $i(z, 0^-) = 0$). At $t = 0$, a DC battery $V_0$ with internal series resistance $R_g$ is switched onto the input ($z = 0$) connected to a resistive load $R_L$ at $z = l$:

1. **Initial Launch at $t = 0^+$:** Before any wave reaches $z = l$, the line looks purely like a resistor $Z_0$ to the source. By voltage division, an initial forward voltage step $V_1^+$ and current step $I_1^+$ launch down the line:
   $$V_1^+ = \left(\frac{Z_0}{R_g + Z_0}\right)V_0, \qquad I_1^+ = \frac{V_1^+}{Z_0} = \frac{V_0}{R_g + Z_0}$$
2. **Boundary Reflection Coefficients (Purely Real for Resistive Terminations):**
   $$\Gamma_L = \frac{R_L - Z_0}{R_L + Z_0} \quad (\text{at load } z = l), \qquad \Gamma_g = \frac{R_g - Z_0}{R_g + Z_0} \quad (\text{at generator } z = 0)$$

### 11.8.2 Reflections and lattice (bounce) diagram

At $t = T = l/v_p$, $V_1^+$ arrives at the load $z = l$ and generates a reflected wave $V_1^- = \Gamma_L V_1^+$, raising the load voltage to $v(l, T^+) = V_1^+ + V_1^- = (1 + \Gamma_L)V_1^+$. At $t = 2T$, $V_1^-$ reaches the generator $z = 0$ and reflects as $V_2^+ = \Gamma_g V_1^- = \Gamma_g \Gamma_L V_1^+$, and so forth indefinitely!

A **Bewley lattice (bounce) diagram** tracks the exact arrival times ($T, 2T, 3T, \dots$) and cumulative sums of all zigzagging voltage and current waves:

$$v(z, t) = V_1^+ u\!\left(t - \frac{z}{v_p}\right) + \Gamma_L V_1^+ u\!\left(t - \frac{2l - z}{v_p}\right) + \Gamma_g \Gamma_L V_1^+ u\!\left(t - \frac{2l + z}{v_p}\right) + \cdots$$

* **Steady-State Limit ($t \to \infty$):** Summing the geometric series $V_1^+(1 + \Gamma_L)(1 + \Gamma_g\Gamma_L + \Gamma_g^2\Gamma_L^2 + \cdots) = \frac{V_1^+(1 + \Gamma_L)}{1 - \Gamma_g\Gamma_L}$ converges identically to the DC voltage-divider value $V_\infty = \left(\frac{R_L}{R_g + R_L}\right)V_0$!

![Figure 11.6](./assets/Figure-11.6.png)
> *Figure 11.6: Bewley lattice (bounce) diagram tracking forward and backward step reflections between generator ($z = 0$, $\Gamma_g$) and load ($z = l$, $\Gamma_L$) at multiples of one-way transit time $T = l/v_p$, alongside the resulting staircase load voltage waveform $v(l, t)$.*

### 11.8.3 Pulse propagation

A rectangular pulse of duration $\tau_p$ and amplitude $V_p$ is modeled by superposition as a positive step $+V_p u(t)$ followed by a delayed negative step $-V_p u(t - \tau_p)$. When $\tau_p < 2T$, isolated non-overlapping pulse echoes travel back and forth along the line; when $\tau_p > 2T$, successive reflections overlap in time.

### 11.8.4 Capacitive and inductive termination

When a lossless line ($Z_0$) is terminated in a **reactive lump** ($C_L$ or $L_L$) struck by an incident step $V_1^+ u(t - T)$ at $t = T$:

1. **Capacitive Load ($C_L$, initially uncharged):**
   * At $t = T^+$ (initial instant): An uncharged capacitor acts as an instantaneous **short circuit** ($v_L(T^+) = 0 \implies \Gamma_L(T^+) = -1$, initial reflected wave $V_1^- = -V_1^+$).
   * For $t \ge T$: Charging through Thevenin resistance $Z_0$ gives exponential rise with time constant $\tau_C = Z_0 C_L$:
     $$v_L(t) = 2 V_1^+ \Big(1 - e^{-(t - T)/(Z_0 C_L)}\Big) u(t - T)$$
   * As $t \to \infty$: Capacitor charges to an **open circuit** ($v_L(\infty) = 2V_1^+ \implies \Gamma_L(\infty) = +1$).
2. **Inductive Load ($L_L$, zero initial current):**
   * At $t = T^+$ (initial instant): An inductor opposes sudden current change and acts as an instantaneous **open circuit** ($i_L(T^+) = 0 \implies v_L(T^+) = 2V_1^+$, $\Gamma_L(T^+) = +1$).
   * For $t \ge T$: Exponential decay with time constant $\tau_L = L_L / Z_0$:
     $$v_L(t) = 2 V_1^+ e^{-(Z_0 / L_L)(t - T)} u(t - T)$$
   * As $t \to \infty$: Inductor settles to a **short circuit** ($v_L(\infty) = 0 \implies \Gamma_L(\infty) = -1$).

### 11.8.5 Time-domain reflectometry

**Time-Domain Reflectometry (TDR)** launches a fast-rising step (or narrow impulse) down a transmission line and records the reflected waveform $v(0, t)$ at the input on a high-speed oscilloscope:

1. **Fault Location ($z_f$):** Measuring the round-trip echo delay $\Delta t = 2 z_f / v_p$ locates any discontinuity at distance $z_f = \dfrac{v_p\,\Delta t}{2}$.
2. **Fault Impedance Identification:** Measuring the reflected step amplitude $\Delta V = \Gamma_f V_1^+$ identifies the fault type:
   * Positive step ($\Delta V > 0$, $\Gamma_f > 0$): High-impedance / open-circuit fault ($Z_f > Z_0$) or series inductance spike.
   * Negative step ($\Delta V < 0$, $\Gamma_f < 0$): Low-impedance / short-circuit fault ($Z_f < Z_0$) or shunt capacitance dip.

---

## 11.9 Planar Transmission Lines

Modern printed circuit boards (PCBs) and monolithic microwave integrated circuits (MMICs) replace bulky coaxial cables with **planar transmission lines** fabricated via photolithography.

![Figure 11.7](./assets/Figure-11.7.png)
> *Figure 11.7: Cross-sectional geometries and electric field distributions of planar microwave transmission lines: (a) microstrip line (inhomogeneous air-dielectric quasi-TEM mode), (b) symmetric stripline (homogeneous TEM mode), and (c) coplanar waveguide (CPW).*

### 11.9.1 Microstrip line

A **microstrip line** consists of a flat conducting signal trace of width $W$ and thickness $t$ printed on top of a dielectric substrate of thickness $h$ and relative permittivity $\varepsilon_r$ backed by a bottom ground plane:

* **Quasi-TEM Propagation:** Because electric field lines reside partly inside the substrate ($\varepsilon_r$) and partly in the air above ($\varepsilon_0$), a microstrip cannot support a pure TEM wave at all frequencies; instead, it supports a **quasi-TEM mode** governed by an effective relative permittivity $\varepsilon_{\text{eff}}$.

### 11.9.2 Stripline

A **stripline** sandwiches a central conducting strip of width $W$ symmetrically inside a homogeneous dielectric slab of total thickness $b$ ($\varepsilon_r$) bounded by **both top and bottom ground planes**:

* **Pure TEM Mode & Superior Shielding:** Because the dielectric surrounding the center conductor is completely homogeneous, stripline supports a **pure TEM mode** with phase velocity $v_p = c_0 / \sqrt{\varepsilon_r}$ ($\varepsilon_{\text{eff}} = \varepsilon_r$), zero radiation loss, and high isolation—though via transitions are required to reach inner layers.

### 11.9.3 Coplanar waveguide

A **coplanar waveguide (CPW)** places the center signal strip of width $W$ and two flanking ground planes separated by gaps of width $S$ on the **exact same top surface** of a dielectric substrate ($\varepsilon_r$):

* **Key Advantage:** Both signal and ground contacts lie on the top surface, allowing shunt and series surface-mount components, transistors, and wafer probes to be mounted without drilling through-substrate vias!

### 11.9.4 Effective dielectric constant and characteristic impedance

For a thin microstrip line ($t \ll h$) of width-to-height ratio $u = W/h$ on a substrate of relative permittivity $\varepsilon_r$, Wheeler/Hammerstad's closed-form design formulas give:

1. **Effective Relative Permittivity ($\varepsilon_{\text{eff}} \in [1, \varepsilon_r]$):**
   $$\varepsilon_{\text{eff}} = \frac{\varepsilon_r + 1}{2} + \frac{\varepsilon_r - 1}{2}\left(1 + \frac{12 h}{W}\right)^{-1/2}$$
   yielding guided phase velocity $v_p = \dfrac{c_0}{\sqrt{\varepsilon_{\text{eff}}}}$ and guided wavelength $\lambda_g = \dfrac{\lambda_0}{\sqrt{\varepsilon_{\text{eff}}}}$.
2. **Characteristic Impedance ($Z_0$):**
   $$Z_0 = \begin{cases} \dfrac{60}{\sqrt{\varepsilon_{\text{eff}}}}\ln\!\left(\dfrac{8h}{W} + \dfrac{W}{4h}\right), & \dfrac{W}{h} \le 1 \\[10pt] \dfrac{120\pi}{\sqrt{\varepsilon_{\text{eff}}}\left[\dfrac{W}{h} + 1.393 + 0.667\ln\!\left(\dfrac{W}{h} + 1.444\right)\right]}, & \dfrac{W}{h} \ge 1 \end{cases}$$

*(Notice that wider traces $W/h \uparrow$ increase shunt capacitance $C$ and decrease characteristic impedance $Z_0$, whereas thicker substrates $h \uparrow$ increase $Z_0$.)*

---

[[INDEX|← Syllabus]] | [[10-Electromagnetic-Wave-Propagation|← Previous]] | [[12-Smith-Chart-and-Impedance-Matching|Next →]]