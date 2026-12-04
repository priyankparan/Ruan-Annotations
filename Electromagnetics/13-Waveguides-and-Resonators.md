---
subject: "Electromagnetics and Antenna Theory"
topic: 13
status: figures-pending
tags:
  - ec
  - electromagnetics
---

[[INDEX|← Syllabus]] | [[12-Smith-Chart-and-Impedance-Matching|← Previous]] | [[14-Optical-Fibers-and-Microwave-Devices|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 13. Waveguides and Resonators

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Waveguides and Resonators))
    Waveguide Fundamentals
      Need for Waveguides and Types
      Parallel-Plate Waveguide
      TEM TE and TM Modes
      General Transverse Field Relations
    Rectangular Waveguides
      TE and TM Field Solutions
      Cutoff Frequency and Dominant Mode TE10
      Guide Wavelength Phase and Group Velocity
      Wave Impedance Wall Currents Power Attenuation
    Circular and Dielectric Waveguides
      Bessel Functions and Dominant Mode TE11
      Low-Loss TE01 and TM01 Modes
      Dielectric Slab Waveguide and Surface Waves
    Microwave Components and Cavity Resonators
      Bends Twists Tees Couplers Ferrite Devices
      Rectangular and Circular Cavity Resonators
      Quality Factor Q and Cavity Coupling
      Comparison of Guiding Structures
```

---

## 13.1 Waveguide Fundamentals

### 13.1.1 Need for waveguides

At frequencies above roughly $3\ \text{GHz}$ (centimeter and millimeter wavelengths), conventional two-conductor transmission lines (coaxial cables, two-wire lines, and microstrips) suffer from severe limitations:

1. **Excessive Conductor & Dielectric Attenuation:** Skin-effect resistance $R \propto \sqrt{f}$ in thin inner conductors and dielectric loss tangent dissipation ($\alpha_d \propto f\tan\delta$) rise rapidly with frequency.
2. **Low Power-Handling Capacity:** Small conductor spacing leads to high electric field concentrations and dielectric breakdown/arcing at high RF powers.
3. **Radiation Leakage:** Open two-wire and microstrip lines radiate significant energy when transverse dimensions become comparable to $\lambda$.

A **waveguide** eliminates the lossy inner conductor and solid dielectric fill—guiding electromagnetic waves directly inside a **hollow single-conductor metallic pipe** (typically filled with dry air or pressurized $\text{SF}_6$) or along a **low-loss dielectric boundary** via continuous internal reflections.

### 13.1.2 Types of waveguides

1. **Hollow Metallic Waveguides:** Single-conductor closed tubes with **rectangular**, **circular**, or **elliptical/ridged** cross-sections (used from $1\ \text{GHz}$ to $> 300\ \text{GHz}$ in radar, satellite transponders, and high-power transmitters).
2. **Parallel-Plate Waveguides:** Two wide parallel conducting plates separated by distance $d$ (fundamental analytical model for planar guides and mode theory).
3. **Dielectric & Surface-Wave Waveguides:** Unshielded dielectric slabs, rods, and **optical fibers** that confine waves by Total Internal Reflection (used at millimeter-wave, terahertz, and optical frequencies).

### 13.1.3 Wave propagation between parallel plates

Consider two infinite, perfectly conducting (PEC) parallel plates located at $y = 0$ and $y = d$ separated by a lossless dielectric $(\varepsilon, \mu)$, guiding a wave along $+\mathbf{a}_z$:

1. **Zig-Zag Plane-Wave Bounce Picture:** A guided mode with $n_y = m$ half-wavelength standing-wave variations across the plate gap $d$ ($k_y = \frac{m\pi}{d}$, $m = 1, 2, 3, \dots$) decomposes into two uniform plane waves bouncing obliquely back and forth between the plates at incidence angle $\theta_i$ satisfying $k\cos\theta_i = \frac{m\pi}{d}$ and axial propagation constant $\beta = k\sin\theta_i = \sqrt{k^2 - (m\pi/d)^2}$.
2. **Cutoff Condition:** Wave propagation occurs only when $k > k_c = \frac{m\pi}{d}$ (i.e., $f > f_{c,m} = \frac{m}{2d\sqrt{\mu\varepsilon}}$). At $f = f_{c,m}$, $\theta_i = 0^\circ$ and the wave bounces straight up and down between the plates with zero axial progress ($\beta = 0$).

![Figure 13.1](./assets/Figure-13.1.png)
> *Figure 13.1: Parallel-plate waveguide of plate separation $d$ aligned along the $z$-axis showing (a) oblique plane-wave zig-zag bounce decomposition at angle $\theta_i$ and (b) transverse electric field profiles across $0 \le y \le d$ for the zero-cutoff $\text{TEM}$ mode ($m = 0$), $\text{TE}_1$ mode ($m = 1$), and $\text{TM}_1$ mode ($m = 1$).*

### 13.1.4 TEM, TE, and TM modes

Electromagnetic waves guided along the $z$-axis are classified into three fundamental modal families according to their longitudinal field components ($E_z$ and $H_z$):

| Mode Classification | Longitudinal Field Condition | Transverse Field Structure | Minimum Conductors Required | Cutoff Frequency $f_c$ | 
| :--- | :--- | :--- | :--- | :--- |
| **TEM** (Transverse Electromagnetic) | $E_z = 0$ **and** $H_z = 0$ | Both $\mathbf{E}$ and $\mathbf{H}$ lie strictly in the transverse $xy$-plane | **$\ge 2$ separate conductors** (coax, parallel plates, two-wire) | $f_c = 0$ (propagates from DC upward) | 
| **TE** (Transverse Electric / $H$-modes) | $E_z = 0$ **and** $H_z \ne 0$ | $\mathbf{E}$ is purely transverse ($xy$-plane); $\mathbf{H}$ has an axial $z$-component | **$1$ or more conductors** (hollow metallic or dielectric guides) | $f_c > 0$ (high-pass behavior) | 
| **TM** (Transverse Magnetic / $E$-modes) | $H_z = 0$ **and** $E_z \ne 0$ | $\mathbf{H}$ is purely transverse ($xy$-plane); $\mathbf{E}$ has an axial $z$-component | **$1$ or more conductors** (hollow metallic or dielectric guides) | $f_c > 0$ (high-pass behavior) | 

> [!important] Key Fact
> **Why Hollow Single-Conductor Waveguides Cannot Support a TEM Mode:** If $E_z = 0$ and $H_z = 0$, Faraday's law gives $\nabla_t \times \mathbf{E}_t = \mathbf{0}$ and Gauss's law gives $\nabla_t \cdot \mathbf{E}_t = 0$ in the transverse cross-section. Thus $\mathbf{E}_t = -\nabla_t \Phi$ where $\Phi(x, y)$ satisfies 2D Laplace's equation $\nabla_t^2 \Phi = 0$. Because a single closed metallic wall forms a single equipotential ($\Phi = \text{const}$ on the entire boundary), the Uniqueness Theorem forces $\Phi = \text{const}$ and $\mathbf{E}_t = \mathbf{0}$ everywhere inside!

### 13.1.5 Field components in guided waves

Assuming time-harmonic propagation along $+\mathbf{a}_z$ with factor $e^{j\omega t - \gamma z}$ ($\partial/\partial t \to j\omega$, $\partial/\partial z \to -\gamma$) in a source-free lossless dielectric $(\varepsilon, \mu)$ where $k^2 = \omega^2\mu\varepsilon$, expanding Maxwell's two curl equations in Cartesian coordinates expresses **all four transverse field components** $(E_x, E_y, H_x, H_y)$ directly in terms of the two longitudinal components $(E_z, H_z)$:

$$
\begin{aligned}
E_x &= -\frac{1}{k_c^2}\left(\gamma\frac{\partial E_z}{\partial x} + j\omega\mu\frac{\partial H_z}{\partial y}\right), & E_y &= \frac{1}{k_c^2}\left(-\gamma\frac{\partial E_z}{\partial y} + j\omega\mu\frac{\partial H_z}{\partial x}\right) \\[8pt]
H_x &= \frac{1}{k_c^2}\left(j\omega\varepsilon\frac{\partial E_z}{\partial y} - \gamma\frac{\partial H_z}{\partial x}\right), & H_y &= -\frac{1}{k_c^2}\left(j\omega\varepsilon\frac{\partial E_z}{\partial x} + \gamma\frac{\partial H_z}{\partial y}\right)
\end{aligned}
$$

where the **cutoff wavenumber** $k_c$ is defined by:

$$k_c^2 \triangleq \gamma^2 + k^2 = \gamma^2 + \omega^2\mu\varepsilon$$

---

## 13.2 Rectangular Waveguides

Consider a hollow rectangular metallic waveguide of inner broad-wall width $a$ along $x$ ($0 \le x \le a$) and narrow-wall height $b$ along $y$ ($0 \le y \le b$), with standard aspect ratio $a > b$ (typically $a \approx 2b$), filled with a lossless dielectric $(\varepsilon, \mu)$ and bounded by PEC walls at $x = 0, a$ and $y = 0, b$.

### 13.2.1 Wave equations in rectangular waveguide

Separating the 3D vector Helmholtz equation $\nabla^2 \mathbf{E}_s + k^2 \mathbf{E}_s = \mathbf{0}$ into transverse ($\nabla_t^2 = \frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2}$) and axial ($\frac{\partial^2}{\partial z^2} = \gamma^2$) parts yields the **2D reduced Helmholtz wave equations** for the longitudinal field phasors $H_z(x, y, z) = h_z(x, y)e^{-\gamma z}$ and $E_z(x, y, z) = e_z(x, y)e^{-\gamma z}$:

$$\frac{\partial^2 h_z}{\partial x^2} + \frac{\partial^2 h_z}{\partial y^2} + k_c^2 h_z = 0 \quad (\text{TE modes}), \qquad \frac{\partial^2 e_z}{\partial x^2} + \frac{\partial^2 e_z}{\partial y^2} + k_c^2 e_z = 0 \quad (\text{TM modes})$$

### 13.2.2 TE modes: field solution

For $\text{TE}_{mn}$ modes ($E_z = 0$, $H_z \ne 0$), applying separation of variables $h_z(x, y) = X(x)Y(y)$ and enforcing vanishing tangential electric fields on the four PEC walls ($E_y = 0 \implies \frac{\partial h_z}{\partial x} = 0$ at $x = 0, a$; $E_x = 0 \implies \frac{\partial h_z}{\partial y} = 0$ at $y = 0, b$) yields:

$$H_z(x, y, z) = H_0 \cos\left(\frac{m\pi x}{a}\right)\cos\left(\frac{n\pi y}{b}\right)e^{-\gamma z}, \qquad m, n = 0, 1, 2, \dots \quad (m = n = 0 \text{ excluded})$$

Substituting $H_z$ into the transverse field equations of Section 13.1.5 gives all remaining components:

$$
\begin{aligned}
E_x &= \frac{j\omega\mu}{k_c^2}\left(\frac{n\pi}{b}\right) H_0 \cos\left(\frac{m\pi x}{a}\right)\sin\left(\frac{n\pi y}{b}\right)e^{-\gamma z} \\[6pt]
E_y &= -\frac{j\omega\mu}{k_c^2}\left(\frac{m\pi}{a}\right) H_0 \sin\left(\frac{m\pi x}{a}\right)\cos\left(\frac{n\pi y}{b}\right)e^{-\gamma z} \\[6pt]
H_x &= \frac{\gamma}{k_c^2}\left(\frac{m\pi}{a}\right) H_0 \sin\left(\frac{m\pi x}{a}\right)\cos\left(\frac{n\pi y}{b}\right)e^{-\gamma z} \\[6pt]
H_y &= \frac{\gamma}{k_c^2}\left(\frac{n\pi}{b}\right) H_0 \cos\left(\frac{m\pi x}{a}\right)\sin\left(\frac{n\pi y}{b}\right)e^{-\gamma z}
\end{aligned}
$$

*(Notice that if* $m = n = 0$*, all transverse fields vanish identically—so* $\text{TE}_{00}$ *does not exist!)*

### 13.2.3 TM modes: field solution

For $\text{TM}_{mn}$ modes ($H_z = 0$, $E_z \ne 0$), enforcing $E_z = 0$ on all four PEC walls ($x = 0, a$ and $y = 0, b$) yields:

$$E_z(x, y, z) = E_0 \sin\left(\frac{m\pi x}{a}\right)\sin\left(\frac{n\pi y}{b}\right)e^{-\gamma z}, \qquad m, n = 1, 2, 3, \dots \quad (\text{neither } m \text{ nor } n \text{ can be } 0)$$

Substituting $E_z$ into the transverse field equations of Section 13.1.5 gives:

$$
\begin{aligned}
E_x &= -\frac{\gamma}{k_c^2}\left(\frac{m\pi}{a}\right) E_0 \cos\left(\frac{m\pi x}{a}\right)\sin\left(\frac{n\pi y}{b}\right)e^{-\gamma z} \\[6pt]
E_y &= -\frac{\gamma}{k_c^2}\left(\frac{n\pi}{b}\right) E_0 \sin\left(\frac{m\pi x}{a}\right)\cos\left(\frac{n\pi y}{b}\right)e^{-\gamma z} \\[6pt]
H_x &= \frac{j\omega\varepsilon}{k_c^2}\left(\frac{n\pi}{b}\right) E_0 \sin\left(\frac{m\pi x}{a}\right)\cos\left(\frac{n\pi y}{b}\right)e^{-\gamma z} \\[6pt]
H_y &= -\frac{j\omega\varepsilon}{k_c^2}\left(\frac{m\pi}{a}\right) E_0 \cos\left(\frac{m\pi x}{a}\right)\sin\left(\frac{n\pi y}{b}\right)e^{-\gamma z}
\end{aligned}
$$

> [!warning] Common Pitfall
> **Minimum Mode Indices for Rectangular Waveguides:** $\text{TE}_{10}$ and $\text{TE}_{01}$ exist because cosine factors equal $1$ when an index is $0$. In contrast, $\text{TM}_{10}$ and $\text{TM}_{01}$ **do not exist** because $\sin(0) = 0$ forces $E_z = 0$ everywhere—the lowest-order TM mode in a rectangular waveguide is **$\text{TM}_{11}$**!

### 13.2.4 Cut-off frequency and cut-off wavelength

For both $\text{TE}_{mn}$ and $\text{TM}_{mn}$ modes, the cutoff wavenumber $k_{c,mn}$ is fixed solely by the waveguide cross-section dimensions $(a, b)$ and mode indices $(m, n)$:

$$k_{c,mn} = \sqrt{\left(\frac{m\pi}{a}\right)^2 + \left(\frac{n\pi}{b}\right)^2}$$

Setting $k = \omega_c \sqrt{\mu\varepsilon} = k_{c,mn}$ gives the **cutoff frequency** $f_{c,mn}$ and **cutoff wavelength** $\lambda_{c,mn}$:

$$f_{c,mn} = \frac{1}{2\sqrt{\mu\varepsilon}}\sqrt{\left(\frac{m}{a}\right)^2 + \left(\frac{n}{b}\right)^2}, \qquad \lambda_{c,mn} = \frac{v}{f_{c,mn}} = \frac{2}{\sqrt{\left(\dfrac{m}{a}\right)^2 + \left(\dfrac{n}{b}\right)^2}}$$

where $v = 1/\sqrt{\mu\varepsilon} = c_0 / \sqrt{\mu_r \varepsilon_r}$ is the unbounded medium wave velocity.

### 13.2.5 Dominant mode TE10

The **dominant mode** of any waveguide is the guided mode with the **lowest cutoff frequency** (longest cutoff wavelength). Since $a > b$, setting $m = 1, n = 0$ yields the lowest possible cutoff frequency—making **$\text{TE}_{10}$** the universal dominant mode of rectangular waveguides:

$$f_{c,10} = \frac{1}{2a\sqrt{\mu\varepsilon}} = \frac{v}{2a}, \qquad \lambda_{c,10} = 2a \qquad (\text{independent of height } b!)$$

For a forward-propagating $\text{TE}_{10}$ wave ($\gamma = j\beta$, $k_c = \pi/a$), only three field components are nonzero:

$$H_z = H_0 \cos\left(\frac{\pi x}{a}\right)e^{-j\beta z}, \qquad E_y = -\frac{j\omega\mu a}{\pi} H_0 \sin\left(\frac{\pi x}{a}\right)e^{-j\beta z}, \qquad H_x = \frac{j\beta a}{\pi} H_0 \sin\left(\frac{\pi x}{a}\right)e^{-j\beta z}$$

![Figure 13.2](./assets/Figure-13.2.png)
> *Figure 13.2: Rectangular metallic waveguide of broad width $a$ and narrow height $b$ ($a = 2b$) showing the cutoff frequency spectrum normalized to $f_{c,10} = v/(2a)$ and the exclusive single-mode $\text{TE}_{10}$ operating band ($f_{c,10} < f < 2f_{c,10}$).*

### 13.2.6 Propagation constant and guide wavelength

From $\gamma = \sqrt{k_c^2 - k^2}$:

1. **Propagation Band ($f > f_c$, $k > k_c$):** $\gamma = j\beta$ is purely imaginary, so the mode propagates without reactive attenuation with **phase constant** $\beta$ and **guide wavelength** $\lambda_g$:
   $$\beta = \sqrt{k^2 - k_c^2} = \omega\sqrt{\mu\varepsilon}\sqrt{1 - \left(\frac{f_c}{f}\right)^2} = \frac{2\pi}{\lambda}\sqrt{1 - \left(\frac{\lambda}{\lambda_c}\right)^2}$$
   $$\lambda_g \triangleq \frac{2\pi}{\beta} = \frac{\lambda}{\sqrt{1 - \left(\dfrac{f_c}{f}\right)^2}} = \frac{\lambda}{\sqrt{1 - \left(\dfrac{\lambda}{\lambda_c}\right)^2}} > \lambda$$
2. **Evanescent / Cutoff Band ($f < f_c$, $k < k_c$):** $\gamma = \alpha$ is purely real, so the mode cannot propagate and decays exponentially along $z$ as $e^{-\alpha z}$ with reactive attenuation constant:
   $$\alpha = \sqrt{k_c^2 - k^2} = \frac{2\pi}{\lambda_c}\sqrt{1 - \left(\frac{f}{f_c}\right)^2} \qquad \left[\text{Np/m}\right]$$

### 13.2.7 Phase velocity and group velocity

For any propagating waveguide mode ($f > f_c$):

1. **Phase Velocity ($v_p$):** Speed of constant-phase planes along the guide axis (exceeds the unbounded speed of light $v$ because wavefronts intersect the axis obliquely):
   $$v_p = \frac{\omega}{\beta} = \frac{v}{\sqrt{1 - \left(\dfrac{f_c}{f}\right)^2}} > v$$
2. **Group Velocity ($v_g$):** Speed at which wave packets, modulation envelopes, and electromagnetic energy travel down the guide (always strictly less than $v$):
   $$v_g = \frac{d\omega}{d\beta} = v\sqrt{1 - \left(\dfrac{f_c}{f}\right)^2} < v$$
3. **Geometric Mean Identity:**
   $$v_p\,v_g = v^2 = \frac{1}{\mu\varepsilon}$$

### 13.2.8 Wave impedance of TE and TM modes

The **wave impedance** $Z_w$ is defined as the ratio of transverse electric field to orthogonal transverse magnetic field ($\frac{E_x}{H_y} = -\frac{E_y}{H_x}$):

$$Z_{\text{TE}} = \frac{j\omega\mu}{\gamma} = \frac{\omega\mu}{\beta} = \frac{\eta}{\sqrt{1 - \left(\dfrac{f_c}{f}\right)^2}} > \eta, \qquad Z_{\text{TM}} = \frac{\gamma}{j\omega\varepsilon} = \frac{\beta}{\omega\varepsilon} = \eta\sqrt{1 - \left(\dfrac{f_c}{f}\right)^2} < \eta$$

Notice that $Z_{\text{TE}}$ is always **greater** than $\eta$ (approaching $\infty$ at cutoff $f \to f_c$), $Z_{\text{TM}}$ is always **less** than $\eta$ (approaching $0$ at cutoff $f \to f_c$), and their geometric mean equals $\sqrt{Z_{\text{TE}}\,Z_{\text{TM}}} = \eta$!

### 13.2.9 Degenerate modes

Two or more distinct waveguide modes that have **different field distributions** yet share the **exact same cutoff frequency** $f_c$ are called **degenerate modes**:

* In *every* rectangular waveguide, $\text{TE}_{mn}$ and $\text{TM}_{mn}$ ($m \ge 1, n \ge 1$) are degenerate because $f_{c,mn}$ depends only on $(m/a)^2 + (n/b)^2$.
* For the standard $a = 2b$ aspect ratio, $\text{TE}_{20}$ ($m=2, n=0$) and $\text{TE}_{01}$ ($m=0, n=1$) are degenerate at $f_c = 2 f_{c,10}$.
* In a square waveguide ($a = b$), $\text{TE}_{10}$ and $\text{TE}_{01}$ are degenerate (often exploited in dual-polarization waveguide components).

### 13.2.10 Single-mode operation and bandwidth

To prevent signal distortion caused by different modes traveling at different group velocities $v_g$, waveguides are operated strictly in the **single-mode band** where *only* the dominant $\text{TE}_{10}$ mode can propagate ($f_{c,10} < f < f_{c,\text{next}}$):

* With standard ratio $a = 2b$, the next higher modes are $\text{TE}_{20}$ and $\text{TE}_{01}$ at $f_{c,20} = f_{c,01} = 2 f_{c,10}$, providing a theoretical **$2:1$ (one-octave) single-mode bandwidth** ($f_{c,10} < f < 2 f_{c,10}$).
* In practice, standard waveguide bands (such as WR-90 for X-band, $8.2\text{--}12.4\ \text{GHz}$) operate across **$1.25 f_{c,10} \le f \le 1.90 f_{c,10}$** to avoid severe dispersion/attenuation near $f_{c,10}$ and accidental excitation of $\text{TE}_{20}/\text{TE}_{01}$ near $2 f_{c,10}$.

### 13.2.11 Field patterns and current distribution on walls

For the dominant $\text{TE}_{10}$ mode, $\mathbf{E} = E_y \mathbf{a}_y$ is purely vertical (peaking at the centerline $x = a/2$ and vanishing at the side walls $x = 0, a$), while $\mathbf{H} = H_x \mathbf{a}_x + H_z \mathbf{a}_z$ forms closed horizontal loops in the $xz$-plane.

The surface current density flowing on the inner metallic walls is $\mathbf{J}_s = \mathbf{a}_n \times \mathbf{H}$ (where $\mathbf{a}_n$ points inward into the guide):

* **Broad Walls ($y = 0, b$):** $\mathbf{J}_s = \pm(-H_z \mathbf{a}_x + H_x \mathbf{a}_z)$. Along the exact centerline **$x = a/2$**, $H_x \propto \sin(\pi/2)$ is maximum while $H_z \propto \cos(\pi/2) = 0$, so wall current flows **purely longitudinally** along $z$ ($J_{sx} = 0$). Cutting a narrow longitudinal slot along $x = a/2$ of the broad wall **does not interrupt wall currents** and radiates zero energy—the basis of the **slotted-line VSWR measurement carriage**!
* **Narrow Side Walls ($x = 0, a$):** $\mathbf{J}_s = \pm H_z \mathbf{a}_y$ flows purely vertically along $y$, so a narrow transverse slot cut across the narrow wall does not interrupt current flow.

![Figure 13.3](./assets/Figure-13.3.png)
> *Figure 13.3: Dominant $\text{TE}_{10}$ mode in a rectangular waveguide showing (a) transverse ($xy$) and longitudinal ($xz$) electric field $\mathbf{E}$ (solid) and magnetic field $\mathbf{H}$ (dashed) loops, and (b) inner wall surface current flow lines $\mathbf{J}_s = \mathbf{a}_n \times \mathbf{H}$ highlighting non-radiating slot locations along the broad-wall centerline $x = a/2$.*

### 13.2.12 Power transmission

Integrating the time-average Poynting vector $\mathbf{S}_{\text{avg}} = \frac{1}{2}\operatorname{Re}\{\mathbf{E}_s \times \mathbf{H}_s^*\}$ across the waveguide cross-section ($0 \le x \le a$, $0 \le y \le b$) for a propagating $\text{TE}_{10}$ wave ($E_y = E_0 \sin(\pi x / a) e^{-j\beta z}$, $H_x = -(E_0 / Z_{\text{TE},10})\sin(\pi x / a)e^{-j\beta z}$) gives total transmitted power:

$$P_{10} = \int_0^b \int_0^a \frac{1}{2}\frac{|E_0|^2}{Z_{\text{TE},10}}\sin^2\left(\frac{\pi x}{a}\right)dx\,dy = \frac{|E_0|^2 a b}{4 Z_{\text{TE},10}} = \frac{\omega\mu a^3 b \beta}{4\pi^2}|H_0|^2 \qquad \left[\text{W}\right]$$

### 13.2.13 Attenuation in waveguides

Total attenuation $\alpha = \alpha_d + \alpha_c$ ($\text{Np/m}$) in a real waveguide consists of two contributions:

1. **Dielectric Attenuation ($\alpha_d$):** Zero for air-filled guides ($\sigma_d = 0$); for a low-loss dielectric fill ($\tan\delta = \sigma_d / \omega\varepsilon \ll 1$):
   $$\alpha_d = \frac{\sigma_d \eta}{2\sqrt{1 - (f_c/f)^2}} = \frac{k^2 \tan\delta}{2\beta} \qquad \left[\text{Np/m}\right]$$
2. **Conductor Wall Attenuation ($\alpha_c$):** Evaluated via the perturbation method $\alpha_c = \frac{P_{\text{loss,wall}}}{2 P_{\text{transmitted}}}$ using wall surface resistance $R_s = \sqrt{\frac{\pi f \mu_c}{\sigma_c}}$. For the dominant $\text{TE}_{10}$ mode:
   $$\alpha_{c,10} = \frac{R_s}{b \eta \sqrt{1 - \left(\dfrac{f_c}{f}\right)^2}}\left[1 + \frac{2b}{a}\left(\frac{f_c}{f}\right)^2\right] \qquad \left[\text{Np/m}\right]$$
   Notice that $\alpha_{c,10}$ diverges as $f \to f_c^+$, reaches a broad minimum near $f \approx 2.4 f_c$, and increases as $\sqrt{f}$ at high frequencies.

### 13.2.14 Excitation of modes: probes and loops

To launch a desired waveguide mode efficiently from a coaxial feed line, the launcher must align with either the electric field (**probe**) or magnetic field (**loop**) of that mode at a field maximum:

1. **Electric Probe (Monopole Antenna) Coupling:** A coaxial center conductor extends vertically along $\mathbf{a}_y$ through the broad wall at $x = a/2$ (where $E_y$ of $\text{TE}_{10}$ is maximum) and at distance $d \approx \lambda_g / 4$ from a closed short-circuit backwall (so the reflected wave adds in phase with the forward wave).
2. **Magnetic Loop Coupling:** The coaxial center conductor forms a small closed loop soldered to the waveguide wall, oriented **perpendicular to the magnetic field lines $\mathbf{H}$** of the target mode so magnetic flux threads the loop ($\mathcal{E} = -j\omega\iint \mathbf{B}\cdot d\mathbf{S}$).
3. **Aperture / Slot Coupling:** An iris or slot cut into a common wall between two waveguides couples energy when oriented to interrupt the wall current $\mathbf{J}_s$ of the incident mode.

![Figure 13.4](./assets/Figure-13.4.png)
> *Figure 13.4: Waveguide mode excitation mechanisms in a rectangular waveguide: (a) vertical coaxial electric probe positioned at $x = a/2$ and $z = \lambda_g/4$ from a shorting backwall to launch $\text{TE}_{10}$, (b) magnetic coupling loop oriented perpendicular to $\mathbf{H}$, and (c) common-wall aperture coupling.*

---

## 13.3 Circular Waveguides

Circular metallic pipes of inner radius $a$ are used in rotary radar joints, satellite antenna feeds, dual-polarized systems, and ultra-low-loss long-distance waveguide runs.

### 13.3.1 Field solutions in cylindrical coordinates

In circular cylindrical coordinates $(\rho, \phi, z)$ ($0 \le \rho \le a$, $0 \le \phi < 2\pi$), separating the transverse Helmholtz equation $\frac{1}{\rho}\frac{\partial}{\partial \rho}\left(\rho\frac{\partial \psi}{\partial \rho}\right) + \frac{1}{\rho^2}\frac{\partial^2 \psi}{\partial \phi^2} + k_c^2 \psi = 0$ via $\psi(\rho, \phi) = R(\rho)\Phi(\phi)$ gives azimuthal harmonics $\{\cos(n\phi), \sin(n\phi)\}$ ($n = 0, 1, 2, \dots$) and **Bessel's differential equation** of order $n$ in $\rho$. Because the axis $\rho = 0$ lies inside the hollow guide, singular Neumann functions $Y_n(k_c\rho)$ are discarded, leaving Bessel functions of the first kind $J_n(k_c\rho)$:

* **$\text{TM}_{nm}$ Modes ($H_z = 0$):** $E_z(\rho, \phi, z) = E_0 J_n(k_c \rho)\cos(n\phi)\,e^{-\gamma z}$.
* **$\text{TE}_{nm}$ Modes ($E_z = 0$):** $H_z(\rho, \phi, z) = H_0 J_n(k_c \rho)\cos(n\phi)\,e^{-\gamma z}$.

### 13.3.2 Bessel functions and cut-off frequencies

Enforcing PEC boundary conditions on the cylindrical wall $\rho = a$ discretizes the cutoff wavenumber $k_c$:

1. **$\text{TM}_{nm}$ Modes ($E_z(a, \phi, z) = 0 \implies J_n(k_c a) = 0$):**
   $$k_{c,nm}^{\text{TM}} = \frac{p_{nm}}{a} \implies f_{c,nm}^{\text{TM}} = \frac{p_{nm}}{2\pi a\sqrt{\mu\varepsilon}}, \qquad \lambda_{c,nm}^{\text{TM}} = \frac{2\pi a}{p_{nm}}$$
   where $p_{nm}$ is the $m$-th positive root ($m = 1, 2, 3, \dots$) of $J_n(x) = 0$.
2. **$\text{TE}_{nm}$ Modes ($E_\phi(a, \phi, z) = 0 \implies J'_n(k_c a) = 0$):**
   $$k_{c,nm}^{\text{TE}} = \frac{p'_{nm}}{a} \implies f_{c,nm}^{\text{TE}} = \frac{p'_{nm}}{2\pi a\sqrt{\mu\varepsilon}}, \qquad \lambda_{c,nm}^{\text{TE}} = \frac{2\pi a}{p'_{nm}}$$
   where $p'_{nm}$ is the $m$-th positive root ($m = 1, 2, 3, \dots$) of the derivative $J'_n(x) = 0$.

| Mode Order (Ascending $f_c$) | Mode Designation | Bessel Root ($p'_{nm}$ or $p_{nm}$) | Cutoff Wavelength $\lambda_c$ | Key Physical Characteristics | 
| :--- | :--- | :--- | :--- | :--- | 
| **1 (Lowest $f_c$)** | **$\text{TE}_{11}$** | $p'_{11} = 1.841$ | $3.412\,a$ | **Dominant mode**; resembles rectangular $\text{TE}_{10}$ | 
| **2** | **$\text{TM}_{01}$** | $p_{01} = 2.405$ | $2.613\,a$ | Azimuthally symmetric ($n=0$); used in rotary joints | 
| **3** | **$\text{TE}_{21}$** | $p'_{21} = 3.054$ | $2.057\,a$ | Quadrupole-like cross-sectional field pattern | 
| **4 (Degenerate Pair)** | **$\text{TE}_{01}$ & $\text{TM}_{11}$** | $p'_{01} = p_{11} = 3.832$ | $1.640\,a$ | $\text{TE}_{01}$ has circular $\mathbf{E}_\phi$ lines & **ultra-low attenuation** | 

### 13.3.3 Dominant mode TE11

Because $p'_{11} = 1.841$ is the smallest root of either $J_n$ or $J'_n$, **$\text{TE}_{11}$** is the **dominant mode** of a circular waveguide:

$$f_{c,11}^{\text{TE}} = \frac{1.841}{2\pi a\sqrt{\mu\varepsilon}}, \qquad \lambda_{c,11}^{\text{TE}} = \frac{2\pi a}{1.841} \approx 3.412\,a$$

The single-mode operating band between $\text{TE}_{11}$ and the next mode ($\text{TM}_{01}$) spans only a **$1.306 : 1$** frequency ratio ($2.405 / 1.841 \approx 1.306$), which is narrower than the $2:1$ octave band of a rectangular waveguide.

### 13.3.4 Other modes: TM01, TE01

* **$\text{TM}_{01}$ Mode:** Possesses complete rotational symmetry ($\partial/\partial\phi = 0$) with axial $E_z$, radial $E_\rho$, and circular $H_\phi$ field lines—ideal for **rotary waveguide joints** where one section rotates mechanically relative to another without varying coupling.
* **$\text{TE}_{01}$ Mode:** Possesses concentric circular electric field lines $\mathbf{E} = E_\phi(\rho)\mathbf{a}_\phi$ that vanish at the outer wall $\rho = a$, producing purely azimuthal wall currents ($J_{sz} = 0$). Remarkably, **conductor attenuation $\alpha_c$ of the $\text{TE}_{01}$ mode decreases monotonically with frequency ($\alpha_c \propto f^{-3/2}$)**—making $\text{TE}_{01}$ unique for high-power millimeter-wave transmission and ultra-high-$Q$ cavity wavemeters!

![Figure 13.5](./assets/Figure-13.5.png)
> *Figure 13.5: Cross-sectional electric field $\mathbf{E}$ (solid) and magnetic field $\mathbf{H}$ (dashed) patterns for canonical circular waveguide modes of inner radius $a$: (a) dominant $\text{TE}_{11}$ mode ($p'_{11} = 1.841$), (b) azimuthally symmetric $\text{TM}_{01}$ mode ($p_{01} = 2.405$), and (c) low-loss circular-electric $\text{TE}_{01}$ mode ($p'_{01} = 3.832$).*

---

## 13.4 Dielectric and Surface-Wave Waveguides

At millimeter-wave, sub-millimeter, and optical frequencies, metallic wall losses become prohibitive. Instead, electromagnetic waves are guided along **unshielded dielectric structures** by **Total Internal Reflection (TIR)**.

### 13.4.1 Dielectric slab waveguide

Consider an infinite planar dielectric core slab of thickness $d$ ($-d/2 \le x \le +d/2$) and refractive index $n_1 = \sqrt{\varepsilon_{r1}}$ sandwiched between upper and lower semi-infinite cladding layers of lower refractive index $n_2 = \sqrt{\varepsilon_{r2}} < n_1$:

* **Ray-Optics Guidance Condition:** Rays bouncing inside the core strike the core-cladding interface at incidence angle $\theta_i > \theta_c = \arcsin(n_2 / n_1)$, undergoing $100\%$ Total Internal Reflection and confining energy along the slab ($z$-axis).
* **Waveguide Propagation Constant Bounds:** A bound guided mode must oscillate sinusoidally inside the core ($n_1 k_0 > \beta$) while decaying exponentially in the cladding ($\beta > n_2 k_0$), bounding $\beta$ strictly within:
  $$n_2 k_0 < \beta < n_1 k_0 \qquad \left(k_0 = \frac{\omega}{c_0} = \frac{2\pi}{\lambda_0}\right)$$

### 13.4.2 Surface waves

A **surface wave** is a non-radiating electromagnetic wave bound to an interface (such as a dielectric slab, a dielectric-coated conductor, or a plasma boundary) that propagates parallel to the interface ($e^{-j\beta z}$) while decaying exponentially ($e^{-p |x|}$) in the direction normal to the interface, carrying zero net real power away from the guide.

### 13.4.3 Modes in slab guides

Define the transverse core wavenumber $h = \sqrt{n_1^2 k_0^2 - \beta^2}$ and transverse cladding decay constant $p = \sqrt{\beta^2 - n_2^2 k_0^2}$ (satisfying $h^2 + p^2 = (n_1^2 - n_2^2)k_0^2$). Matching tangential $\mathbf{E}$ and $\mathbf{H}$ at $x = \pm d/2$ yields the **transcendental dispersion (eigenvalue) equations** for **even** (symmetric) and **odd** (antisymmetric) guided modes:

1. **TE Modes ($E_y \ne 0$, $E_z = 0$):**
   $$\tan\left(\frac{h d}{2}\right) = \frac{p}{h} \quad (\text{Even } \text{TE}_0, \text{TE}_2, \dots), \qquad -\cot\left(\frac{h d}{2}\right) = \frac{p}{h} \quad (\text{Odd } \text{TE}_1, \text{TE}_3, \dots)$$
2. **TM Modes ($H_y \ne 0$, $H_z = 0$):**
   $$\tan\left(\frac{h d}{2}\right) = \left(\frac{n_1}{n_2}\right)^2 \frac{p}{h} \quad (\text{Even } \text{TM}_0, \text{TM}_2, \dots), \qquad -\cot\left(\frac{h d}{2}\right) = \left(\frac{n_1}{n_2}\right)^2 \frac{p}{h} \quad (\text{Odd } \text{TM}_1, \text{TM}_3, \dots)$$
3. **Mode Cutoff Frequencies ($p \to 0 \implies \beta \to n_2 k_0$):**
   $$f_{c,m} = \frac{m c_0}{2 d \sqrt{n_1^2 - n_2^2}}, \qquad m = 0, 1, 2, \dots$$

> [!important] Key Fact
> **Zero Cutoff for Fundamental Modes ($\text{TE}_0$ and $\text{TM}_0$):** Setting $m = 0$ gives **$f_{c,0} = 0$**! In a symmetric dielectric slab waveguide ($n_{\text{upper}} = n_{\text{lower}} = n_2$), the fundamental even modes $\text{TE}_0$ and $\text{TM}_0$ propagate at **all frequencies down to DC** with no lower cutoff frequency!

![Figure 13.6](./assets/Figure-13.6.png)
> *Figure 13.6: Symmetric dielectric slab waveguide of core thickness $d$ and refractive index $n_1 > n_2$ showing (a) total internal reflection ray trajectory ($\theta_i > \theta_c$) and (b) transverse electric field distributions $E_y(x)$ for the zero-cutoff even $\text{TE}_0$ mode and first odd $\text{TE}_1$ mode with evanescent cladding tails.*

---

## 13.5 Waveguide Components (Overview)

### 13.5.1 Bends, twists, and transitions

* **E-Plane and H-Plane Bends:** Smooth circular arcs curving in the plane of $\mathbf{E}$ (E-bend) or $\mathbf{H}$ (H-bend) with mean bend radius $R > 2\lambda_g$ (or $45^\circ$ **mitered corners**) to minimize impedance mismatch reflections.
* **Waveguide Twists:** Gradual axial rotation of the waveguide cross-section (typically $90^\circ$ over length $L > 2\lambda_g$) to rotate linear polarization without reflection.
* **Transitions:** Smoothly tapered sections or stepped quarter-wave transformers connecting rectangular-to-circular waveguides or coaxial-to-waveguide adapters.

### 13.5.2 Waveguide tees: E-plane, H-plane, magic tee

1. **E-Plane Tee (Series Tee):** Auxiliary arm branches out perpendicular to the **broad wall** (parallel to $\mathbf{E}$). Entering Port 3 splits power equally into collinear Ports 1 and 2 **$180^\circ$ out of phase** ($S_{13} = -S_{23}$).
2. **H-Plane Tee (Shunt Tee):** Auxiliary arm branches out perpendicular to the **narrow wall** (parallel to $\mathbf{H}$). Entering Port 3 splits power equally into Ports 1 and 2 **in phase** ($S_{13} = +S_{23}$).
3. **Magic Tee (Hybrid Tee):** A 4-port combination of an E-plane tee (Port 4, **difference $\Delta$ arm**) and an H-plane tee (Port 3, **sum $\Sigma$ arm**) joined at a common junction with internal matching posts/irises. All four ports are matched ($S_{ii} = 0$), and the H-arm and E-arm are mutually isolated ($S_{34} = S_{43} = 0$):
   $$[S]_{\text{magic tee}} = \frac{1}{\sqrt{2}} \begin{bmatrix} 0 & 0 & 1 & 1 \\ 0 & 0 & 1 & -1 \\ 1 & 1 & 0 & 0 \\ 1 & -1 & 0 & 0 \end{bmatrix}$$

### 13.5.3 Directional couplers

A **directional coupler** is a 4-port passive device (Port 1: Input, Port 2: Through, Port 3: Coupled, Port 4: Isolated) that samples a small known fraction of forward-traveling power while rejecting backward-reflected power (e.g., **two-hole coupler** with two coupling apertures spaced by $\lambda_g / 4$, where forward waves add in phase at Port 3 and backward waves cancel $180^\circ$ out of phase at Port 4):

$$\text{Coupling } C = -20\log_{10}|S_{31}|\ \text{dB}, \qquad \text{Directivity } D = -20\log_{10}\left|\frac{S_{41}}{S_{31}}\right|\ \text{dB}, \qquad \text{Isolation } I = -20\log_{10}|S_{41}| = C + D\ \text{dB}$$

### 13.5.4 Attenuators and phase shifters

* **Waveguide Attenuators:** A thin tapered resistive card (nichrome-coated glass or carbon vane) inserted parallel to $\mathbf{E}$ inside the guide absorbs controlled RF power; moving the vane from the side wall ($E_y = 0$, $0\ \text{dB}$) toward the center ($E_y = E_{\max}$, maximum attenuation) provides variable attenuation.
* **Waveguide Phase Shifters:** A low-loss tapered dielectric slab moved laterally from the side wall toward the center increases effective $\varepsilon_r$, increasing phase constant $\beta$ and introducing an adjustable insertion phase delay $\Delta\phi = (\beta_{\text{loaded}} - \beta_0)L$.

### 13.5.5 Isolators and circulators

Non-reciprocal microwave components built using **magnetized ferrites** (leveraging Faraday rotation or gyromagnetic resonance):

* **Isolator:** A 2-port non-reciprocal device that transmits power forward with minimal loss ($|S_{21}| \approx 1$) while absorbing reflected reverse power ($|S_{12}| \approx 0$), protecting high-power magnetrons and oscillators from load-mismatch damage.
* **Circulator:** A 3-port non-reciprocal junction routing power cyclically ($1 \to 2 \to 3 \to 1$) with zero reverse transmission, enabling a single antenna to serve simultaneously as transmitter and receiver in radar and transceiver front-ends.

### 13.5.6 Irises and posts

Thin metallic diaphragms (**irises**) or cylindrical rods (**posts**) placed inside a waveguide introduce localized reactive susceptances for impedance matching:

* **Inductive Iris / Post:** Thin metallic fins extending inward from the **narrow walls** (parallel to $\mathbf{E}$) store magnetic energy and act as a **shunt inductor** ($-j B_L$).
* **Capacitive Iris:** Thin metallic fins extending inward from the **broad walls** (perpendicular to $\mathbf{E}$) concentrate electric field across the narrow gap and act as a **shunt capacitor** ($+j B_C$).
* **Resonant Window:** Combining inductive and capacitive fins in the same transverse plane forms a parallel $LC$ bandpass iris.

![Figure 13.7](./assets/Figure-13.7.png)
> *Figure 13.7: Passive microwave waveguide components: (a) E-plane (series) tee, (b) H-plane (shunt) tee, (c) four-port Magic (Hybrid) Tee showing sum ($\Sigma$) and difference ($\Delta$) ports, (d) two-hole $\lambda_g/4$ directional coupler, and (e) inductive and capacitive matching irises.*

---

## 13.6 Cavity Resonators

### 13.6.1 Resonance concept

Closing both ends of a metallic waveguide section of length $d$ with conducting short-circuit plates traps electromagnetic waves inside a three-dimensional **cavity resonator**. Multiple reflections between all six walls produce a 3D standing wave that stores equal time-average electric and magnetic energies ($W_E = W_M$) at discrete **resonant frequencies** $f_r$, replacing low-frequency lumped $LC$ tank circuits at microwave frequencies with vastly higher quality factors ($Q \sim 10^3\text{--}10^5$).

### 13.6.2 Rectangular cavity resonator

Consider a rectangular conducting box of inner width $a$ ($0 \le x \le a$), height $b$ ($0 \le y \le b$), and length $d$ ($0 \le z \le d$) filled with dielectric $(\varepsilon, \mu)$. Enforcing tangential $\mathbf{E} = \mathbf{0}$ on the front and back end walls ($z = 0$ and $z = d$) requires an integer number $p$ of half-guide-wavelengths along $z$:

$$d = p\frac{\lambda_g}{2} \implies \beta = \frac{p\pi}{d}, \qquad p = 0, 1, 2, \dots$$

### 13.6.3 Resonant frequency and modes

Substituting $k_z = \beta = \frac{p\pi}{d}$ into $k^2 = k_x^2 + k_y^2 + k_z^2 = \omega_r^2 \mu\varepsilon$ yields the **resonant frequency** $f_{r,mnp}$ for both **$\text{TE}_{mnp}$** ($p \ge 1$; $m, n \ge 0$ not both zero) and **$\text{TM}_{mnp}$** ($m, n \ge 1$; $p \ge 0$) cavity modes:

$$f_{r,mnp} = \frac{1}{2\sqrt{\mu\varepsilon}}\sqrt{\left(\frac{m}{a}\right)^2 + \left(\frac{n}{b}\right)^2 + \left(\frac{p}{d}\right)^2}$$

* **Dominant Cavity Mode ($\text{TE}_{101}$):** When $b < a < d$, setting $m = 1, n = 0, p = 1$ yields the lowest resonant frequency:
  $$f_{r,101} = \frac{1}{2\sqrt{\mu\varepsilon}}\sqrt{\frac{1}{a^2} + \frac{1}{d^2}}$$
  with standing-wave fields $E_y = E_0 \sin\left(\frac{\pi x}{a}\right)\sin\left(\frac{\pi z}{d}\right)$, $H_x = -\frac{j E_0}{Z_{\text{TE}}}\sin\left(\frac{\pi x}{a}\right)\cos\left(\frac{\pi z}{d}\right)$, and $H_z = \frac{j\pi E_0}{\omega\mu a}\cos\left(\frac{\pi x}{a}\right)\sin\left(\frac{\pi z}{d}\right)$ (notice the $90^\circ$ time and space quadrature between $\mathbf{E}$ and $\mathbf{H}$).

### 13.6.4 Circular cavity resonators

Closing a circular waveguide of radius $a$ and length $d$ at $z = 0$ and $z = d$ requires $\beta = \frac{l\pi}{d}$ ($l = 0, 1, 2, \dots$):

1. **$\text{TE}_{nml}$ Cavity Modes ($l \ge 1$):**
   $$f_{r,nml}^{\text{TE}} = \frac{1}{2\pi\sqrt{\mu\varepsilon}}\sqrt{\left(\frac{p'_{nm}}{a}\right)^2 + \left(\frac{l\pi}{d}\right)^2}$$
2. **$\text{TM}_{nml}$ Cavity Modes ($l \ge 0$):**
   $$f_{r,nml}^{\text{TM}} = \frac{1}{2\pi\sqrt{\mu\varepsilon}}\sqrt{\left(\frac{p_{nm}}{a}\right)^2 + \left(\frac{l\pi}{d}\right)^2}$$

* **Key Circular Cavity Modes:**
  * **$\text{TM}_{010}$ Mode ($l = 0$):** Resonant frequency $f_{r,010}^{\text{TM}} = \frac{2.405}{2\pi a\sqrt{\mu\varepsilon}}$ is **completely independent of cavity height $d$**, with strong axial electric field $E_z(\rho) = E_0 J_0(2.405\rho/a)$ along the axis (widely used in klystron buncher cavities and RF linear accelerators).
  * **$\text{TE}_{011}$ Mode:** Exhibits exceptionally high $Q$ ($> 30,000$) because end-wall and side-wall currents vanish at the corner joints, allowing a non-contacting movable plunger to tune cavity length $d$ in **precision microwave frequency wavemeters**.

### 13.6.5 Quality factor Q of cavities

The **unloaded quality factor** $Q_0$ of a cavity resonator measures its frequency selectivity and energy-storage efficiency at resonance $\omega_0 = 2\pi f_r$:

$$Q_0 \triangleq \omega_0 \frac{\text{Total Time-Average Stored Energy}}{\text{Average Power Dissipated}} = \omega_0 \frac{W_E + W_M}{P_c + P_d} = \frac{2\omega_0 W_E}{P_c + P_d}$$

(since $W_E = W_M$ at resonance). Separating metallic wall loss $P_c$ and dielectric fill loss $P_d$ gives:

$$\frac{1}{Q_0} = \frac{1}{Q_c} + \frac{1}{Q_d}, \qquad Q_d = \frac{1}{\tan\delta}$$

For an air-filled rectangular $\text{TE}_{101}$ cavity with wall surface resistance $R_s$:

$$Q_0 = Q_c = \frac{\pi \eta}{4 R_s}\frac{2 b (a^2 + d^2)^{3/2}}{a d (a^2 + d^2) + 2 b (a^3 + d^3)}$$

When connected to an external feed network, external loading ($Q_{\text{ext}}$) lowers the **loaded quality factor** $Q_L$ according to the **coupling coefficient** $\kappa \triangleq Q_0 / Q_{\text{ext}}$:

$$\frac{1}{Q_L} = \frac{1}{Q_0} + \frac{1}{Q_{\text{ext}}} = \frac{1 + \kappa}{Q_0} = \frac{\Delta f_{\text{3dB}}}{f_r}$$

where $\kappa < 1$ is **undercoupled**, $\kappa = 1$ is **critically coupled** (matched at resonance, $\Gamma = 0$), and $\kappa > 1$ is **overcoupled**.

### 13.6.6 Coupling to cavities

Energy is coupled into or out of a cavity resonator via three methods (identical in principle to waveguide excitation):

1. **Electric Probe Coupling:** Inserted through a wall at a location of maximum $\mathbf{E}$ (e.g., center of top/bottom wall $x = a/2, z = d/2$ for $\text{TE}_{101}$).
2. **Magnetic Loop Coupling:** Inserted near a wall where $\mathbf{H}$ is strong, oriented perpendicular to $\mathbf{H}$ (e.g., near end wall $z = 0$ or side wall $x = 0$ for $\text{TE}_{101}$).
3. **Aperture (Iris) Coupling:** A small hole or slot in a shared wall connecting a feeding waveguide directly to the cavity.

![Figure 13.8](./assets/Figure-13.8.png)
> *Figure 13.8: Rectangular cavity resonator of dimensions $a \times b \times d$ illustrating the standing-wave electric field $\mathbf{E}$ (vertical, peaking at center) and circulating magnetic field $\mathbf{H}$ of the dominant $\text{TE}_{101}$ mode, together with electric probe, magnetic loop, and iris aperture coupling ports.*

### 13.6.7 Applications of cavities

1. **Microwave Frequency Wavemeters:** Tunable high-$Q$ $\text{TE}_{011}$ absorption cavities coupled to a transmission line produce a sharp power dip at resonance to measure unknown microwave frequencies.
2. **Narrowband Bandpass Filters:** Multi-pole coupled cavity filters achieve ultra-low insertion loss and steep skirt selectivity in radar and satellite base stations.
3. **Microwave Vacuum-Tube & Solid-State Oscillators:** Re-entrant and rectangular cavities serve as high-$Q$ frequency-determining tank circuits in klystrons, magnetrons, and Gunn/IMPATT oscillators.
4. **Dielectric Material Characterization:** Inserting a small dielectric sample into a resonant cavity shifts $f_r$ (determining $\varepsilon_r$) and lowers $Q_0$ (determining $\tan\delta$) via cavity perturbation theory.

---

## 13.7 Comparison of Guiding Structures

### 13.7.1 Transmission line, waveguide, and optical fiber

| Feature / Parameter | Two-Conductor Transmission Line (Coax / Microstrip) | Hollow Metallic Waveguide (Rectangular / Circular) | Dielectric Waveguide / Optical Fiber | 
| :--- | :--- | :--- | :--- | 
| **Physical Structure** | $\ge 2$ separate conductors separated by dielectric | Single closed hollow metal tube (air/gas filled) | Dielectric core ($n_1$) surrounded by lower-index cladding ($n_2 < n_1$) | 
| **Supported Modes** | **TEM** (or quasi-TEM in microstrip) | **TE** and **TM** only (**no TEM** possible) | Hybrid **HE / EH** modes (weakly guiding **$\text{LP}_{lm}$** modes) | 
| **Lower Cutoff Frequency** | $f_c = 0$ (operates down to DC) | $f_c > 0$ (acts as a high-pass filter) | $f_c = 0$ for fundamental $\text{HE}_{11}$ ($\text{LP}_{01}$) mode | 
| **Useful Single-Mode Bandwidth** | Very wide (DC up to first higher-order mode) | Moderate ($2:1$ octave for rectangular $\text{TE}_{10}$) | Extremely wide (THz optical carrier bandwidth) | 
| **Attenuation Mechanism** | Conductor skin loss + dielectric fill loss (high at $> 3\ \text{GHz}$) | Wall skin loss only ($\alpha_d = 0$ for air; very low loss) | Ultra-low silica absorption & Rayleigh scattering ($\sim 0.2\ \text{dB/km}$) | 
| **Power-Handling Capacity** | Low to moderate (limited by dielectric breakdown) | **Very high** (kilowatts to megawatts in air/$\text{SF}_6$) | Low to moderate (limited by nonlinear fiber effects / facet damage) | 
| **Size, Weight & Cost** | Compact, flexible, lightweight, low cost | Bulky, heavy, rigid at low frequencies; expensive machining | Hair-thin, lightweight, flexible, immune to EMI | 

### 13.7.2 Choice of guiding structure by frequency

```mermaid
flowchart LR
    F1["DC to 3 GHz (HF VHF UHF L/S-Band)"] --> G1["Coaxial Cables and Microstrip / Stripline PCBs"]
    F2["3 GHz to 100 GHz (C X Ku K Ka W-Bands)"] --> G2["Hollow Rectangular and Circular Metallic Waveguides"]
    F3["100 GHz to 1 THz (Sub-mm / Terahertz)"] --> G3["Dielectric Rod / Slab Guides and Oversized Waveguides"]
    F4["100 THz to 400 THz (Infrared / Visible Light)"] --> G4["Step-Index and Graded-Index Silica Optical Fibers"]
```

* **Below $\sim 3\ \text{GHz}$:** Waveguide dimensions ($a \approx \lambda_0 / 2 > 5\ \text{cm}$) are too large and heavy, so **coaxial cables and planar microstrip/stripline circuits** dominate.
* **From $3\ \text{GHz}$ to $\sim 100\ \text{GHz}$:** **Hollow metallic waveguides** offer the lowest loss and highest peak power handling for radar, satellite uplinks, and precision instrumentation.
* **Above $\sim 100\ \text{GHz}$ and Optical Bands:** Metallic skin resistance becomes excessive while waveguide cross-sections shrink below $1\ \text{mm}$, making **dielectric waveguides and optical fibers** the universal choice.

---

![Figure 13.9](./assets/Figure-13.9.png)
> *Figure 13.9: Cross-sectional field and mode comparison of common guiding structures: two-wire, coaxial (TEM), rectangular/circular waveguide (TE/TM), microstrip (quasi-TEM), and optical fiber.*


[[INDEX|← Syllabus]] | [[12-Smith-Chart-and-Impedance-Matching|← Previous]] | [[14-Optical-Fibers-and-Microwave-Devices|Next →]]