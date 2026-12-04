---
subject: "Electromagnetics and Antenna Theory"
topic: 14
status: figures-pending
tags:
  - ec
  - electromagnetics
---

[[INDEX|← Syllabus]] | [[13-Waveguides-and-Resonators|← Previous]] | [[15-Antenna-Fundamentals|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 14. Optical Fibers and Microwave Devices

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Optical Fibers and Microwave Devices))
    Optical Fiber Fundamentals
      Total Internal Reflection and Ray Optics
      Core Cladding and Buffer Structure
      Acceptance Angle and Numerical Aperture
      Step-Index Graded-Index Single and Multimode
    Mode Theory of Fibers
      Maxwells Equations in Cylindrical Fibers
      V-Number and Normalized Frequency
      Cutoff Conditions and Number of Modes
      Linearly Polarized LP Modes
    Fiber Losses and Dispersion
      Absorption Rayleigh Scattering and Bending Losses
      Intermodal and Chromatic Dispersion
      Bandwidth-Length Product and Dispersion-Shifted Fibers
    Microwave Sources and Devices
      Klystron Magnetron and Traveling-Wave Tube
      Solid-State Gunn IMPATT and HEMT Sources
      Microwave Passive Devices Overview
```

---

## 14.1 Optical Fiber Fundamentals

An **optical fiber** is a flexible, hair-thin cylindrical dielectric waveguide made of ultra-pure silica glass ($\text{SiO}_2$) or optical polymer that guides light waves at near-infrared and visible frequencies ($\nu \approx 180\text{--}375\ \text{THz}$, free-space wavelengths $\lambda_0 \approx 800\text{--}1650\ \text{nm}$) over long distances with extraordinarily low attenuation ($\sim 0.18\ \text{dB/km}$) and multi-terahertz modulation bandwidth.

### 14.1.1 Light propagation and total internal reflection

When a light ray traveling inside a dielectric **core** of refractive index $n_1$ strikes the boundary of a surrounding **cladding** of slightly lower refractive index $n_2 < n_1$ at an internal angle $\theta_1$ measured from the interface normal, Snell's law governs refraction:

$$n_1 \sin\theta_1 = n_2 \sin\theta_2$$

1. **Critical Angle ($\theta_c$):** Setting the refracted angle to grazing emergence ($\theta_2 = 90^\circ$, $\sin\theta_2 = 1$) defines the **critical angle** $\theta_c$:
   $$\sin\theta_c = \frac{n_2}{n_1} \qquad \Longleftrightarrow \qquad \theta_c = \arcsin\!\left(\frac{n_2}{n_1}\right) \qquad (n_1 > n_2)$$
2. **Total Internal Reflection (TIR):** Whenever $\theta_1 > \theta_c$ (equivalently, internal grazing angle $\phi_1 = 90^\circ - \theta_1 < \phi_c = \arccos(n_2 / n_1)$), $100\%$ of the optical power reflects back into the core with zero radiated loss, accompanied by an exponentially decaying **evanescent field** penetrating a few wavelengths into the cladding.

### 14.1.2 Fiber structure: core, cladding

A practical optical fiber consists of three concentric cylindrical layers:

1. **Core ($0 \le r < a$):** Central light-carrying cylinder of radius $a$ (diameter $2a$: typically $8\text{--}10\ \mu\text{m}$ for single-mode fibers and $50\text{--}62.5\ \mu\text{m}$ for multimode fibers) made of fused silica doped with germania ($\text{GeO}_2$) or phosphorus pentoxide ($\text{P}_2\text{O}_5$) to raise its refractive index to $n_1$.
2. **Cladding ($a \le r < b$):** Concentric glass layer (standard outer diameter $2b = 125\ \mu\text{m}$) of pure silica or fluorine-doped silica with slightly lower refractive index $n_2 < n_1$. The cladding provides the low-loss TIR interface, isolates the evanescent field from external contaminants, and adds mechanical rigidity.
3. **Buffer Coating / Jacket ($r \ge b$):** Protective polymer (acrylate or polyimide) coating ($250\text{--}900\ \mu\text{m}$ diameter) that shields the glass from moisture, abrasion, and microbending stresses.

The **fractional refractive index difference** $\Delta$ between core and cladding is defined as:

$$\Delta \triangleq \frac{n_1^2 - n_2^2}{2 n_1^2} \approx \frac{n_1 - n_2}{n_1} \qquad (\text{for weakly guiding fibers where } \Delta \ll 1,\ \text{typically } 0.002\text{--}0.02)$$

### 14.1.3 Acceptance angle and numerical aperture

To determine which external light rays entering the fiber end-face from an ambient medium of refractive index $n_0$ ($n_0 = 1$ for air) remain trapped by TIR:

1. Let an incident ray enter the core center at external angle $\theta_0$ to the fiber axis ($z$) and refract inside the core to angle $\theta_r$ relative to the axis:
   $$n_0 \sin\theta_0 = n_1 \sin\theta_r$$
2. Inside the core, this ray strikes the core-cladding wall at normal incidence angle $\theta_1 = 90^\circ - \theta_r$. Requiring $\theta_1 \ge \theta_c$ for TIR gives:
   $$\sin\theta_1 = \cos\theta_r \ge \frac{n_2}{n_1} \implies \sin\theta_r = \sqrt{1 - \cos^2\theta_r} \le \sqrt{1 - \left(\frac{n_2}{n_1}\right)^2}$$
3. Substituting into $n_0 \sin\theta_0 = n_1 \sin\theta_r$ yields the maximum external incidence angle $\theta_a$ (**acceptance cone half-angle**) and defines the dimensionless **Numerical Aperture ($\text{NA}$)**:

$$\text{NA} \triangleq n_0 \sin\theta_a = \sqrt{n_1^2 - n_2^2} = n_1\sqrt{2\Delta} \qquad \implies \qquad \theta_a = \arcsin\!\left(\frac{\sqrt{n_1^2 - n_2^2}}{n_0}\right)$$

* **Meridional vs. Skew Rays:** Rays passing through the central fiber axis lie in a single meridional plane and obey $\theta_0 \le \theta_a$; **skew rays** enter off-axis and spiral in helical polygons along the core, remaining guided even at slightly larger launch angles.

![Figure 14.1](./assets/Figure-14.1.png)
> *Figure 14.1: Cross-sectional structure and meridional ray geometry of a step-index optical fiber showing the core ($n_1$, radius $a$), cladding ($n_2 < n_1$), buffer jacket, external acceptance cone of half-angle $\theta_a$, and total internal reflection ($\theta_1 > \theta_c$) along the core-cladding boundary.*

### 14.1.4 Step-index and graded-index fibers

1. **Step-Index (SI) Fiber:** The refractive index is uniform ($n_1$) throughout the core ($0 \le r < a$) and drops abruptly in a single step at $r = a$ to the uniform cladding index $n_2$. Guided rays travel in straight zig-zag segments between core-cladding reflections.
2. **Graded-Index (GRIN) Fiber:** The core refractive index varies smoothly as a decreasing function of radial distance $r$ from a peak $n_1$ on the axis ($r = 0$) to $n_2$ at the core-cladding interface ($r = a$), parameterized by the **profile exponent** $\alpha$:
   $$n(r) = \begin{cases} n_1\sqrt{1 - 2\Delta\left(\dfrac{r}{a}\right)^\alpha}, & 0 \le r \le a \\ n_2 = n_1\sqrt{1 - 2\Delta}, & r \ge a \end{cases}$$
   * Setting $\alpha = 2$ yields a **parabolic-index profile**; letting $\alpha \to \infty$ recovers the **step-index profile**.
   * **Self-Focusing Equalized Transit Time:** Continuous refraction bends rays smoothly in sinusoidal trajectories without hitting the core-cladding wall. Rays traveling farther from the axis traverse a longer geometric distance, but pass through lower-index glass where local speed $v(r) = c_0 / n(r)$ is faster—equalizing propagation delays across modes!

### 14.1.5 Single-mode and multimode fibers

| Fiber Type | Core / Cladding Diameter ($2a / 2b$) | Refractive Index Profile | Normalized Frequency ($V$) & Modes | Dispersion & Bandwidth | Typical Light Source & Applications | 
| :--- | :--- | :--- | :--- | :--- | :--- | 
| **Multimode Step-Index (MM-SI)** | $50\text{--}200\ \mu\text{m} / 125\text{--}250\ \mu\text{m}$ | Uniform $n_1$ core, sharp step to $n_2$ | $V \gg 2.405$; hundreds to thousands of modes | High intermodal dispersion ($\text{BLP} \sim 20\text{--}50\ \text{MHz}\cdot\text{km}$) | Low-cost LEDs; short-reach industrial sensors, medical illumination | 
| **Multimode Graded-Index (MM-GRIN)** | $50\ \mu\text{m}$ or $62.5\ \mu\text{m} / 125\ \mu\text{m}$ | Parabolic core profile ($\alpha \approx 2$) | $V \sim 20\text{--}40$; hundreds of modes | Low intermodal dispersion ($\text{BLP} \sim 0.5\text{--}2\ \text{GHz}\cdot\text{km}$) | VCSELs / LEDs at $850/1300\ \text{nm}$; enterprise LANs, data-center links | 
| **Single-Mode Step-Index (SMF)** | $8\text{--}10\ \mu\text{m} / 125\ \mu\text{m}$ | Small core, small $\Delta \approx 0.3\%$ | **$0 < V < 2.405$**; strictly **1 spatial mode** ($\text{LP}_{01}$) | **Zero intermodal dispersion** ($\text{BLP} > 100\ \text{GHz}\cdot\text{km}$) | Narrow-linewidth laser diodes at $1310/1550\ \text{nm}$; long-haul telecom, submarine cables | 

![Figure 14.2](./assets/Figure-14.2.png)
> *Figure 14.2: Comparison of optical fiber refractive index profiles $n(r)$ and guided ray trajectories for (a) multimode step-index fiber, (b) multimode parabolic graded-index (GRIN) fiber with sinusoidal ray paths, and (c) single-mode step-index fiber supporting only the axial fundamental mode.*

---

## 14.2 Mode Theory of Fibers

Ray optics fails when the core diameter $2a$ becomes comparable to the optical wavelength $\lambda_0$ (as in single-mode fibers). Exact wave analysis solves Maxwell's equations in cylindrical coordinates $(r, \phi, z)$ subject to tangential field continuity at $r = a$.

### 14.2.1 Maxwell's equations in fibers

Assuming time-harmonic guided propagation along $+\mathbf{a}_z$ with dependence $e^{j(\omega t - \beta z)}$ in a step-index fiber (core index $n_1$ for $r < a$, cladding index $n_2$ for $r > a$, free-space wavenumber $k_0 = \omega/c_0 = 2\pi/\lambda_0$), the axial electric and magnetic field phasors $E_z(r, \phi)$ and $H_z(r, \phi)$ satisfy the cylindrical Helmholtz equations:

$$\begin{aligned}
\frac{\partial^2 \psi}{\partial r^2} + \frac{1}{r}\frac{\partial \psi}{\partial r} + \frac{1}{r^2}\frac{\partial^2 \psi}{\partial \phi^2} + \kappa^2 \psi &= 0 \qquad (r < a,\ \text{core}) \\[6pt]
\frac{\partial^2 \psi}{\partial r^2} + \frac{1}{r}\frac{\partial \psi}{\partial r} + \frac{1}{r^2}\frac{\partial^2 \psi}{\partial \phi^2} - \gamma^2 \psi &= 0 \qquad (r > a,\ \text{cladding})
\end{aligned}$$

where $\psi \in \{E_z, H_z\}$, and the real transverse propagation/decay parameters $\kappa$ and $\gamma$ are defined by:

$$\kappa \triangleq \sqrt{n_1^2 k_0^2 - \beta^2}, \qquad \gamma \triangleq \sqrt{\beta^2 - n_2^2 k_0^2}, \qquad n_2 k_0 < \beta < n_1 k_0$$

* **Radial Eigenfunctions:** Separating variables $\psi(r, \phi) = R(r)e^{jl\phi}$ ($l = 0, 1, 2, \dots$) gives oscillatory **Bessel functions of the first kind** $J_l(\kappa r)$ inside the core ($r < a$, regular at $r = 0$) and exponentially decaying **modified Bessel functions of the second kind** $K_l(\gamma r)$ in the cladding ($r > a$, vanishing as $r \to \infty$).
* **Hybrid Modes ($\text{HE}_{lm}$ and $\text{EH}_{lm}$):** Because the boundary conditions at $r = a$ couple $E_z$ and $H_z$ whenever azimuthal order $l \ge 1$, all $l \ge 1$ modes have **both $E_z \ne 0$ and $H_z \ne 0$** (**$\text{HE}_{lm}$** when $H_z$ dominates, **$\text{EH}_{lm}$** when $E_z$ dominates), whereas $l = 0$ modes decouple into pure **$\text{TE}_{0m}$** and **$\text{TM}_{0m}$** modes.

### 14.2.2 V-number and normalized frequency

Define the dimensionless core parameter $u \triangleq \kappa a$ and cladding parameter $w \triangleq \gamma a$. Adding $u^2 + w^2$ eliminates the unknown propagation constant $\beta$ and defines the **normalized frequency ($V$-number / $V$-parameter)** of the fiber:

$$V \triangleq \sqrt{u^2 + w^2} = a k_0 \sqrt{n_1^2 - n_2^2} = \frac{2\pi a}{\lambda_0}\sqrt{n_1^2 - n_2^2} = \frac{2\pi a}{\lambda_0}\,\text{NA}$$

To plot universal dispersion curves independent of specific fiber dimensions, define the **normalized propagation constant** $b \in (0, 1)$:

$$b \triangleq \frac{(\beta / k_0)^2 - n_2^2}{n_1^2 - n_2^2} = \frac{w^2}{V^2} = 1 - \frac{u^2}{V^2}$$

where $b \to 0$ at mode cutoff ($\beta \to n_2 k_0$) and $b \to 1$ far above cutoff ($\beta \to n_1 k_0$).

### 14.2.3 Cut-off conditions

A guided mode reaches **cutoff** when its cladding decay parameter vanishes ($\gamma \to 0 \implies w \to 0$, $\beta \to n_2 k_0$, $b \to 0$), causing the optical field to spread infinitely into the cladding and cease to be guided:

1. **Fundamental Mode ($\text{HE}_{11}$ / $\text{LP}_{01}$):** Has **zero cutoff frequency ($V_c = 0$)**—it propagates at *all* wavelengths regardless of how small $a$ or $\Delta$ is.
2. **Next Higher-Order Modes ($\text{TE}_{01}, \text{TM}_{01}, \text{HE}_{21}$ / $\text{LP}_{11}$):** Cut off at the first positive zero of $J_0(u) = 0$:
   $$V_c = p_{01} \approx 2.4048 \approx 2.405$$
3. **Single-Mode Operation Condition & Cutoff Wavelength ($\lambda_c$):** Strictly **one** spatial mode propagates when $0 < V < 2.405$, requiring operating wavelength $\lambda_0$ to exceed the **fiber cutoff wavelength** $\lambda_c$:
   $$\lambda_0 > \lambda_c = \frac{2\pi a\sqrt{n_1^2 - n_2^2}}{2.405} = \frac{2\pi a\,\text{NA}}{2.405}$$

> [!important] Key Fact
> **Polarization Degeneracy in Single-Mode Fiber:** Even when $V < 2.405$, the single spatial mode $\text{HE}_{11}$ ($\text{LP}_{01}$) actually consists of **two orthogonal polarization states** ($x$-polarized and $y$-polarized) that travel at identical phase velocities in an ideally circular core.

### 14.2.4 Number of modes

In the highly multimode regime ($V \gg 1$), the approximate total number of guided modes $M$ (accounting for both orthogonal polarizations) is:

1. **Step-Index Fiber ($\alpha \to \infty$):**
   $$M_{\text{SI}} \approx \frac{V^2}{2}$$
2. **Graded-Index Fiber with Profile Exponent $\alpha$:**
   $$M_{\text{GRIN}} \approx \left(\frac{\alpha}{\alpha + 2}\right)\frac{V^2}{2} \qquad \xrightarrow{\alpha = 2\ (\text{parabolic})} \qquad M_{\text{parabolic}} \approx \frac{V^2}{4}$$

*(A parabolic graded-index fiber supports half as many modes as a step-index fiber with the same $V$-number.)*

### 14.2.5 Linearly polarized modes

In **weakly guiding optical fibers** ($\Delta = \frac{n_1 - n_2}{n_1} \ll 1$, typically $\Delta < 0.01$), longitudinal field components $E_z, H_z$ are negligible compared to transverse components, and nearly degenerate exact modes ($\text{HE}_{l+1,m}$ and $\text{EH}_{l-1,m}$) combine into **Linearly Polarized ($\text{LP}_{lm}$) modes** ($l = 0, 1, 2, \dots$; $m = 1, 2, 3, \dots$) governed by the single scalar eigenvalue equation:

$$\frac{u J_{l-1}(u)}{J_l(u)} = -\frac{w K_{l-1}(w)}{K_l(w)}$$

| $\text{LP}_{lm}$ Mode Designation | Exact Vector Modes Combined | Total Degeneracy (incl. Polarization) | Cutoff $V$-Number ($V_c$) | 
| :--- | :--- | :--- | :--- | 
| **$\text{LP}_{01}$** | $\text{HE}_{11}$ (fundamental mode) | $2$ | $0$ (no cutoff) | 
| **$\text{LP}_{11}$** | $\text{TE}_{01},\ \text{TM}_{01},\ \text{HE}_{21}$ | $4$ | $2.405$ ($J_0(V_c) = 0$) | 
| **$\text{LP}_{21}$** | $\text{EH}_{11},\ \text{HE}_{31}$ | $4$ | $3.832$ ($J_1(V_c) = 0$) | 
| **$\text{LP}_{02}$** | $\text{HE}_{12}$ | $2$ | $3.832$ ($J_1(V_c) = 0$) | 
| **$\text{LP}_{31}$** | $\text{EH}_{21},\ \text{HE}_{41}$ | $4$ | $5.136$ ($J_2(V_c) = 0$) | 

![Figure 14.3](./assets/Figure-14.3.png)
> *Figure 14.3: Normalized propagation constant $b$ versus normalized frequency ($V$-number) dispersion curves for low-order linearly polarized ($\text{LP}_{lm}$) fiber modes, highlighting the single-mode operating window ($0 < V < 2.405$) where only the fundamental $\text{LP}_{01}$ ($\text{HE}_{11}$) mode propagates.*

---

## 14.3 Fiber Losses and Dispersion

### 14.3.1 Attenuation: absorption and scattering

As optical power propagates along a fiber of length $L$, it decays exponentially as $P(L) = P(0)\,10^{-\alpha_{\text{dB}} L / 10}$, characterized by the **fiber attenuation coefficient** $\alpha_{\text{dB}}$ in decibels per kilometer:

$$\alpha_{\text{dB}} \triangleq \frac{10}{L}\log_{10}\!\left(\frac{P_{\text{in}}}{P_{\text{out}}}\right) \qquad \left[\text{dB/km}\right]$$

1. **Absorption Losses:**
   * **Intrinsic Silica Absorption:** Electronic bandgap absorption in the ultraviolet ($\lambda_0 < 800\ \text{nm}$) and multi-phonon $\text{Si--O}$ molecular lattice vibrational absorption rising steeply in the mid-infrared ($\lambda_0 > 1600\ \text{nm}$).
   * **Extrinsic Impurity Absorption:** Trace transition-metal ions ($\text{Fe}^{2+}, \text{Cu}^{2+}, \text{Cr}^{3+}$) and residual **hydroxyl ($\text{OH}^-$) water ions**, which create sharp absorption peaks at $1383\ \text{nm}$ (first overtone) and $1240\ \text{nm}$. Modern "zero-water-peak" (ITU-T G.652.D) fibers eliminate the $1383\ \text{nm}$ peak to unlock the full $1260\text{--}1625\ \text{nm}$ spectrum.
2. **Scattering Losses:**
   * **Rayleigh Scattering (Fundamental Lower Limit):** Sub-wavelength microscopic density and refractive-index fluctuations frozen into silica during fiber drawing scatter light in all directions with a strong $\lambda^{-4}$ wavelength dependence:
     $$\alpha_R(\lambda) = \frac{C_R}{\lambda^4} \qquad \left(C_R \approx 0.7\text{--}0.9\ \text{dB}\cdot\mu\text{m}^4/\text{km}\right)$$
     At $\lambda_0 = 1550\ \text{nm}$, Rayleigh scattering drops to $\approx 0.15\ \text{dB/km}$, giving total commercial single-mode fiber loss of $\approx 0.18\text{--}0.20\ \text{dB/km}$.
   * **Mie Scattering:** Forward scattering caused by larger manufacturing defects (bubbles, core-cladding radius fluctuations $> \lambda_0 / 10$).

| Telecom Transmission Window | Center Wavelength $\lambda_0$ | Typical Attenuation ($\text{dB/km}$) | Key Characteristics | 
| :--- | :--- | :--- | :--- | 
| **First Window** | $850\ \text{nm}$ | $2.0\text{--}3.0\ \text{dB/km}$ | Short-reach multimode LANs using low-cost $\text{GaAs}$ LEDs / VCSELs | 
| **Second Window (O-Band)** | $1310\ \text{nm}$ | $0.32\text{--}0.38\ \text{dB/km}$ | **Zero total chromatic dispersion** ($D \approx 0$) in standard SMF | 
| **Third Window (C-Band)** | $1550\ \text{nm}$ | $0.18\text{--}0.22\ \text{dB/km}$ | **Global minimum silica attenuation** + Erbium-Doped Fiber Amplifier (EDFA) band | 

### 14.3.2 Bending losses

1. **Macrobending Loss:** Occurs when a fiber is bent around a macroscopic radius of curvature $R$ smaller than its minimum bend rating ($R \sim \text{cm}$). On the outer side of the bend, the evanescent cladding tail would need to exceed the local speed of light $c_0 / n_2$ to remain in phase with the core wave, causing the phase front to detach and radiate energy away ($\alpha_{\text{macro}} \propto e^{-R/R_c}$).
2. **Microbending Loss:** Microscopic random axial kinks or core-cladding ripples ($\sim \mu\text{m}$ scale) caused by cabling pressure, thermal contraction, or jacket imperfections couple energy from guided core modes into lossy radiation modes.

![Figure 14.4](./assets/Figure-14.4.png)
> *Figure 14.4: Spectral attenuation curve ($\text{dB/km}$) of fused-silica optical fiber versus wavelength ($800\text{--}1700\ \text{nm}$) showing Rayleigh scattering ($\propto \lambda^{-4}$), infrared $\text{Si--O}$ absorption edge, $\text{OH}^-$ water absorption peaks, the three telecom windows ($850, 1310, 1550\ \text{nm}$), and macrobending/microbending loss mechanisms.*

### 14.3.3 Intermodal dispersion

**Intermodal (modal) dispersion** occurs **exclusively in multimode fibers** because different spatial modes travel along paths of different effective lengths and arrive at the receiver at different times, broadening narrow optical pulses:

1. **Multimode Step-Index Fiber:** The fastest axial ray ($\theta_1 = 90^\circ$) travels distance $L$ in time $t_{\min} = \frac{L n_1}{c_0}$, whereas the slowest critical-angle ray ($\sin\theta_c = n_2 / n_1$) travels oblique path $L/\sin\theta_c = L(n_1/n_2)$ in time $t_{\max} = \frac{L n_1^2}{c_0 n_2}$:
   $$\Delta \tau_{\text{SI}} = t_{\max} - t_{\min} = \frac{L n_1}{c_0}\left(\frac{n_1}{n_2} - 1\right) \approx \frac{L n_1 \Delta}{c_0} \approx \frac{L\,(\text{NA})^2}{2 n_1 c_0}$$
2. **Parabolic Graded-Index ($\alpha = 2$) Fiber:** Continuous radial index grading equalizes modal group delays to first order, reducing intermodal pulse broadening by a factor of $\Delta / 8$:
   $$\Delta \tau_{\text{GRIN}} \approx \frac{L n_1 \Delta^2}{8 c_0}$$
   *(For typical $\Delta = 0.01$, $\Delta / 8 = 0.00125$, reducing modal pulse spread by nearly three orders of magnitude!)*
3. **Single-Mode Fiber:** $\Delta \tau_{\text{modal}} = 0$ identically!

### 14.3.4 Chromatic dispersion

**Chromatic (intramodal) dispersion** occurs in **all optical fibers (including single-mode fibers)** because practical optical transmitters emit a finite spectral linewidth $\Delta\lambda$ ($\text{nm}$), and the group velocity $v_g(\lambda)$ of a single mode depends on wavelength $\lambda$:

$$\Delta \tau_{\text{chrom}} = |D|\, L\, \Delta\lambda \qquad \left[\text{ps}\right]$$

where the **chromatic dispersion parameter** $D$ ($\text{ps}/(\text{nm}\cdot\text{km})$) is the sum of two physical mechanisms:

$$D(\lambda) = D_m(\lambda) + D_w(\lambda)$$

1. **Material Dispersion ($D_m$):** Arises from the nonlinear wavelength dependence of fused silica's refractive index $n_1(\lambda)$:
   $$D_m(\lambda) = -\frac{\lambda}{c_0}\frac{d^2 n_1(\lambda)}{d\lambda^2}$$
   In pure silica, $D_m < 0$ for $\lambda < 1276\ \text{nm}$, passes through zero at $\lambda \approx 1276\ \text{nm}$, and becomes positive ($D_m > 0$) at longer wavelengths.
2. **Waveguide Dispersion ($D_w$):** Arises because the fraction of modal power guided inside the core versus the cladding depends on $V = \frac{2\pi a\,\text{NA}}{\lambda}$:
   $$D_w(\lambda) = -\frac{n_1 - n_2}{c_0 \lambda}\,V\frac{d^2(Vb)}{dV^2}$$
   In standard step-index single-mode fibers (ITU-T G.652), $D_w(\lambda) < 0$ is slightly negative, shifting the **total zero-dispersion wavelength** ($D_m + D_w = 0$) to **$\lambda_0 \approx 1310\ \text{nm}$**, while leaving $D \approx +17\ \text{ps}/(\text{nm}\cdot\text{km})$ in the $1550\ \text{nm}$ C-band.
3. **Polarization Mode Dispersion (PMD):** Random core ellipticity and mechanical stress break circular symmetry, causing the two orthogonal polarizations of $\text{LP}_{01}$ to travel with a differential group delay $\Delta\tau_{\text{PMD}} = D_{\text{PMD}}\sqrt{L}$ ($\text{ps}/\sqrt{\text{km}}$).

### 14.3.5 Bandwidth-length product

Total RMS pulse broadening $\Delta\tau_{\text{total}} = \sqrt{\Delta\tau_{\text{modal}}^2 + \Delta\tau_{\text{chrom}}^2}$ limits the maximum non-overlapping bit rate $R_b \approx \frac{1}{4\,\Delta\tau_{\text{total}}}$ (and $3\ \text{dB}$ optical modulation bandwidth $\text{BW}_{\text{opt}} \approx \frac{0.44}{\Delta\tau_{\text{total}}}$). Because $\Delta\tau \propto L$, fiber transmission capacity is specified by the **Bandwidth-Length Product ($\text{BLP}$)**:

$$\text{BLP} \triangleq B \cdot L \qquad \left[\text{MHz}\cdot\text{km or GHz}\cdot\text{km}\right]$$

### 14.3.6 Dispersion-shifted fibers

* **Dispersion-Shifted Fiber (DSF, ITU-T G.653):** Reduces core radius $a$ and tailors the core index profile (e.g., triangular or segmented core) to increase negative waveguide dispersion $D_w(\lambda)$ so that $D_m + D_w = 0$ shifts from $1310\ \text{nm}$ directly to **$\lambda_0 = 1550\ \text{nm}$**—aligning minimum dispersion with minimum attenuation!
* **Non-Zero Dispersion-Shifted Fiber (NZ-DSF, ITU-T G.655):** In Wavelength-Division Multiplexing (WDM) systems, exact zero dispersion ($D = 0$) allows co-propagating channels to remain phase-matched over long distances, causing severe nonlinear **Four-Wave Mixing (FWM)** crosstalk. NZ-DSF introduces a small controlled dispersion ($D \approx 2\text{--}6\ \text{ps}/(\text{nm}\cdot\text{km})$) across $1530\text{--}1565\ \text{nm}$ to suppress FWM while keeping pulse broadening minimal.
* **Dispersion-Flattened Fiber (DFF):** Uses W-shaped or quadruple-clad profiles to maintain near-zero dispersion across the entire $1300\text{--}1600\ \text{nm}$ spectrum.

![Figure 14.5](./assets/Figure-14.5.png)
> *Figure 14.5: Chromatic dispersion curves ($\text{ps}/(\text{nm}\cdot\text{km})$) versus wavelength showing material dispersion $D_m(\lambda)$, waveguide dispersion $D_w(\lambda)$, total dispersion $D(\lambda)$ of standard single-mode fiber (zero crossing at $1310\ \text{nm}$), and dispersion-shifted fiber (zero crossing shifted to $1550\ \text{nm}$).*

---

## 14.4 Microwave Sources and Devices (Overview)

Conventional gridded vacuum tubes (triodes, tetrodes, pentodes) fail above $\sim 1\ \text{GHz}$ because **interelectrode capacitances and lead inductances** short-circuit RF signals and **electron transit time** ($\tau_{\text{transit}} = d / u_0$) between cathode and grid becomes comparable to the RF period $T = 1/f$, causing severe grid loading and loss of gain. High-power microwave tubes exploit electron transit time constructively via **velocity modulation** and **distributed beam-wave interaction**.

### 14.4.1 Klystron

A **klystron** is a linear-beam ("O-type") vacuum tube that converts DC electron beam kinetic energy into amplified or oscillated microwave power using resonant cavities and **velocity modulation**:

1. **Two-Cavity Klystron Amplifier:**
   * **Electron Gun:** Emits and accelerates a focused cylindrical electron beam through anode voltage $V_0$ to uniform DC velocity $u_0 = \sqrt{2 e V_0 / m_e}$.
   * **Buncher Cavity:** Input RF signal excites a standing electric field across the narrow buncher gap. Electrons crossing during the positive RF half-cycle are **accelerated**, electrons crossing at zero-crossing remain at $u_0$, and electrons crossing during the negative half-cycle are **decelerated** (**velocity modulation**).
   * **Field-Free Drift Space:** As the beam drifts down a field-free tunnel of length $L$, faster electrons overtake slower electrons, converting velocity modulation into dense periodic **current bunches** (visualized on an **Applegate distance-time diagram**).
   * **Catcher Cavity & Collector:** Placed at optimal bunching distance $L_{\text{opt}}$, the catcher cavity extracts amplified RF power as electron bunches pass through its retarding field phase before spent electrons are absorbed by the **collector**.
2. **Reflex Klystron Oscillator:** A compact single-cavity low-power microwave oscillator in which an electron beam passes once through the resonator cavity gap, is turned around by a negatively biased **repeller electrode ($-V_r$)**, and re-enters the cavity gap in the retarding phase when the round-trip transit time equals $\left(n - \frac{1}{4}\right)$ RF cycles ($n = 1, 2, 3, \dots$).

### 14.4.2 Magnetron

A **magnetron** is a high-power, high-efficiency ($60\text{--}80\%$) crossed-field ("M-type") microwave oscillator widely used in pulsed radar transmitters and microwave ovens:

1. **Structure:** A central cylindrical thermionic **cathode** is surrounded coaxially by a heavy copper **anode block** containing $N$ coupled resonant cavities (vane or hole-and-slot type) inside an interaction space subjected to a radial DC electric field $\mathbf{E}$ and a perpendicular axial static magnetic field $\mathbf{B}$ ($\mathbf{E} \perp \mathbf{B}$).
2. **Hull Cutoff & $\pi$-Mode Operation:** Above the **Hull cutoff magnetic field** $B_c = \dfrac{\sqrt{8 m_e V_0 / e}}{b(1 - a^2/b^2)}$, emitted electrons follow curved cycloidal trajectories instead of striking the anode directly. When adjacent anode cavities oscillate $180^\circ$ out of phase (**$\pi$-mode**, locked by copper strapping rings), favorably phased electrons give up potential energy to the RF field while drifting outward in rotating **space-charge spokes** that induce intense microwave oscillations.

### 14.4.3 Traveling-wave tube

A **Traveling-Wave Tube (TWT)** is a broadband linear-beam ("O-type") microwave amplifier capable of $30\text{--}60\ \text{dB}$ gain across **multi-octave bandwidths** ($2\text{--}18\ \text{GHz}$ and beyond, essential for satellite transponders and electronic warfare):

1. **Slow-Wave Structure (Helix):** Because an electromagnetic wave in free space travels at $c_0 \gg u_0$, a TWT guides the RF wave along a tightly wound **metallic helix** of pitch $p$ and radius $a$ (pitch angle $\psi$, $\sin\psi = \frac{p}{\sqrt{p^2 + (2\pi a)^2}}$), reducing its axial phase velocity to $v_p = c_0 \sin\psi \approx u_0$ so the wave remains in continuous synchronism with the electron beam.
2. **Continuous Distributed Interaction:** Unlike a klystron's localized cavity gaps, the axial RF electric field of the helix continuously bunches and decelerates the electron beam along its entire length, yielding exponential wave growth $e^{\alpha_g z}$ without narrowband resonant frequency limits. A central **RF attenuator** absorbs backward-reflected waves to prevent oscillation.

![Figure 14.6](./assets/Figure-14.6.png)
> *Figure 14.6: Microwave vacuum-tube electron-beam devices: (a) two-cavity klystron amplifier showing buncher cavity, drift-space electron bunching, and catcher cavity; (b) cylindrical cavity magnetron cross-section with crossed $\mathbf{E} \perp \mathbf{B}$ fields and rotating space-charge spokes; and (c) helix Traveling-Wave Tube (TWT) slow-wave amplifier.*

### 14.4.4 Solid-state sources

For low-to-medium power, compact, low-voltage microwave systems, semiconductor devices replace bulky high-voltage vacuum tubes:

1. **Gunn Diode (Transferred-Electron Device, TED):**
   * Bulk two-terminal $n$-type $\text{GaAs}$ or $\text{InP}$ crystal (no $p$-$n$ junction).
   * Above a threshold electric field ($E_{\text{th}} \approx 3.2\ \text{kV/cm}$ in $\text{GaAs}$), electrons transfer from the high-mobility central conduction valley ($\Gamma$) to lower-mobility satellite valleys ($L$), creating **Negative Differential Mobility ($\mu_d = dv_d/dE < 0$)** and **Negative Differential Resistance (NDR)**.
   * High-field **Gunn space-charge domains** form at the cathode and drift across active length $L$ at saturated velocity $v_{\text{sat}} \approx 10^7\ \text{cm/s}$, oscillating at transit frequency $f \approx v_{\text{sat}} / L$ with very low phase noise.
2. **IMPATT Diode (Impact Ionization Avalanche Transit-Time):**
   * Reverse-biased $p^+$-$n$-$i$-$n^+$ (Read structure) diode driven into controlled **avalanche breakdown** at the $p^+$-$n$ junction ($90^\circ$ inductive lag of avalanche carrier buildup behind peak RF voltage) followed by carrier drift across the intrinsic ($i$) transit region ($90^\circ$ transit-time delay at $v_{\text{sat}}$).
   * The combined **$180^\circ$ phase shift** between RF voltage and external current produces dynamic negative resistance at $f \approx \frac{v_{\text{sat}}}{2 W_{\text{drift}}}$, delivering the highest CW power among solid-state diodes from $1\ \text{GHz}$ to $> 300\ \text{GHz}$ (with higher avalanche phase noise than Gunn diodes).
3. **TRAPATT & BARITT Diodes:** Pulsed high-efficiency trapped-plasma avalanche mode (TRAPATT) and low-noise punch-through barrier-injection transit-time mode (BARITT).
4. **Microwave Transistors:** $\text{GaAs}$ MESFETs, $\text{GaAs}$/$\text{InP}$ **pHEMTs** (ultra-low-noise millimeter-wave LNAs), **$\text{GaN}$ HEMTs** (high-power, high-breakdown-voltage RF/microwave power amplifiers), and $\text{SiGe}$ HBTs.

### 14.4.5 Microwave passive devices

| Passive Component | Physical Mechanism | Key Functional Characteristics | 
| :--- | :--- | :--- | 
| **Fixed & Variable Attenuators** | Resistive thin-film $\Pi$/$\text{T}$ networks or tapered resistive waveguide vanes | Introduces calibrated insertion loss ($3, 6, 10, 20\ \text{dB}$) while maintaining matched $Z_0$ ($S_{11} = S_{22} = 0$) | 
| **Phase Shifters** | Switched transmission-line lengths, loaded-line varactors/PIN diodes, or biased ferrites | Controls insertion phase $\Delta\phi$ ($0^\circ\text{--}360^\circ$) with minimal amplitude variation in phased-array antennas | 
| **Wilkinson Power Divider** | Two quarter-wave ($\lambda/4$) branches of impedance $\sqrt{2}Z_0$ bridged by isolation resistor $R = 2Z_0$ | Equal $-3\ \text{dB}$ in-phase power split with **all three ports matched** and **high output-port isolation** ($S_{23} = 0$) | 
| **$90^\circ$ Branch-Line & $180^\circ$ Rat-Race Hybrids** | Coupled $\lambda/4$ microstrip/stripline rings | Quadrature ($90^\circ$) or sum/difference ($\Sigma/\Delta$, $180^\circ$) 4-port power splitting for balanced mixers and amplifiers | 
| **Ferrite Isolator & Circulator** | Magnetized ferrimagnetic garnet (YIG) junction breaking Lorentz reciprocity | **Isolator:** unidirectional transmission ($S_{21} \approx 1$, $S_{12} \approx 0$). **Circulator:** cyclic 3-port duplexing ($1 \to 2 \to 3 \to 1$) | 
| **PIN-Diode Switch / Limiter** | $p$-$i$-$n$ diode acting as current-controlled RF resistor ($R_f \sim 1\ \Omega$ forward, $C_j \sim 0.1\ \text{pF}$ reverse) | High-speed RF/microwave switching and receiver front-end surge protection | 

![Figure 14.7](./assets/Figure-14.7.png)
> *Figure 14.7: Solid-state microwave sources and passive circuits: (a) Gunn diode electron drift velocity versus electric field curve illustrating Negative Differential Mobility (NDM), (b) IMPATT diode $180^\circ$ avalanche-plus-transit-time phase delay waveforms, and (c) Wilkinson $3\ \text{dB}$ power divider and three-port ferrite circulator topologies.*

---

[[INDEX|← Syllabus]] | [[13-Waveguides-and-Resonators|← Previous]] | [[15-Antenna-Fundamentals|Next →]]