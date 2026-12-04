---
subject: "Electromagnetics and Antenna Theory"
topic: 10
status: figures-pending
tags:
  - ec
  - electromagnetics
---

[[INDEX|← Syllabus]] | [[09-Maxwells-Equations|← Previous]] | [[11-Transmission-Lines|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 10. Electromagnetic Wave Propagation

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Electromagnetic Wave Propagation))
    Wave Equations and Plane Waves
      Free-Space and Lossy Wave Equations
      Helmholtz Equation and Solutions
      Uniform Plane Waves and TEM Structure
      Intrinsic Impedance Phase Velocity Wavelength
    Propagation in Material Media
      Lossless Dielectrics and Refractive Index
      Lossy Dielectrics and Low-Loss Approximation
      Good Conductors Skin Effect and Surface Impedance
    Wave Polarization
      Linear Circular and Elliptical Polarization
      Axial Ratio Tilt Angle and Handedness
      Superposition and Polarization Conversion
    Reflection and Transmission
      Normal Incidence PEC and Dielectric Interface
      Standing Waves SWR and Quarter-Wave Matching
      Oblique Incidence Snells Laws and Fresnel Equations
      Brewster Angle Critical Angle and Evanescent Waves
    Dispersion and Special Media
      Phase Velocity vs Group Velocity
      Plasma Ionosphere Faraday Rotation and Metamaterials
```

---

## 10.1 Wave Equations

Maxwell's two coupled curl equations—Faraday's law ($\nabla \times \mathbf{E} = -\partial\mathbf{B}/\partial t$) and the Ampere-Maxwell law ($\nabla \times \mathbf{H} = \mathbf{J} + \partial\mathbf{D}/\partial t$)—predict that time-varying electric and magnetic fields mutually regenerate each other and propagate through space as **electromagnetic waves** at finite speed.

### 10.1.1 Wave equation in free space

In a **source-free vacuum** ($\rho_v = 0$, $\mathbf{J} = \mathbf{0}$, $\varepsilon = \varepsilon_0$, $\mu = \mu_0$):

1. Take the curl of Faraday's law $\nabla \times \mathbf{E} = -\mu_0 \frac{\partial \mathbf{H}}{\partial t}$:
   $$\nabla \times (\nabla \times \mathbf{E}) = -\mu_0 \frac{\partial}{\partial t}(\nabla \times \mathbf{H})$$
2. Substitute Ampere-Maxwell's equation $\nabla \times \mathbf{H} = \varepsilon_0 \frac{\partial \mathbf{E}}{\partial t}$ on the right-hand side and expand the left-hand side via $\nabla \times (\nabla \times \mathbf{E}) = \nabla(\nabla \cdot \mathbf{E}) - \nabla^2 \mathbf{E}$:
   $$\nabla(\nabla \cdot \mathbf{E}) - \nabla^2 \mathbf{E} = -\mu_0 \varepsilon_0 \frac{\partial^2 \mathbf{E}}{\partial t^2}$$
3. Since $\nabla \cdot \mathbf{E} = 0$ in source-free space, we obtain the **homogeneous vector wave equation** for $\mathbf{E}$ (and identically for $\mathbf{H}$):
   $$\nabla^2 \mathbf{E} - \mu_0 \varepsilon_0 \frac{\partial^2 \mathbf{E}}{\partial t^2} = \mathbf{0}, \qquad \nabla^2 \mathbf{H} - \mu_0 \varepsilon_0 \frac{\partial^2 \mathbf{H}}{\partial t^2} = \mathbf{0}$$
   Comparing with the canonical wave equation $\nabla^2 \psi - \frac{1}{c_0^2}\frac{\partial^2 \psi}{\partial t^2} = 0$ yields the **speed of light in free space**:
   $$c_0 = \frac{1}{\sqrt{\mu_0 \varepsilon_0}} \approx 2.998 \times 10^8\ \text{m/s}$$

### 10.1.2 Wave equation in lossy media

In a **source-free, linear, isotropic, homogeneous (LIH) lossy medium** characterized by $(\varepsilon, \mu, \sigma)$ with $\rho_v = 0$ and $\mathbf{J} = \sigma\mathbf{E}$:

1. Taking the curl of $\nabla \times \mathbf{E} = -\mu \frac{\partial \mathbf{H}}{\partial t}$ and substituting $\nabla \times \mathbf{H} = \sigma\mathbf{E} + \varepsilon \frac{\partial \mathbf{E}}{\partial t}$:
   $$\nabla(\nabla \cdot \mathbf{E}) - \nabla^2 \mathbf{E} = -\mu \frac{\partial}{\partial t}\left(\sigma\mathbf{E} + \varepsilon\frac{\partial \mathbf{E}}{\partial t}\right)$$
2. With $\nabla \cdot \mathbf{E} = 0$, we obtain the **damped vector wave equations (telegrapher-type wave equations)**:
   $$\nabla^2 \mathbf{E} - \mu\sigma \frac{\partial \mathbf{E}}{\partial t} - \mu\varepsilon \frac{\partial^2 \mathbf{E}}{\partial t^2} = \mathbf{0}, \qquad \nabla^2 \mathbf{H} - \mu\sigma \frac{\partial \mathbf{H}}{\partial t} - \mu\varepsilon \frac{\partial^2 \mathbf{H}}{\partial t^2} = \mathbf{0}$$
   The first-order time derivative term $\mu\sigma \frac{\partial \mathbf{E}}{\partial t}$ introduces exponential spatial **attenuation** as wave energy converts into ohmic heat.

### 10.1.3 Helmholtz equation

For **time-harmonic fields** oscillating at angular frequency $\omega$ ($\partial/\partial t \to j\omega$), substituting $\mathbf{E}(\mathbf{r}, t) = \operatorname{Re}\{\mathbf{E}_s(\mathbf{r})e^{j\omega t}\}$ into the lossy wave equation yields:

$$\nabla^2 \mathbf{E}_s - j\omega\mu(\sigma + j\omega\varepsilon)\mathbf{E}_s = \mathbf{0} \implies \nabla^2 \mathbf{E}_s - \gamma^2 \mathbf{E}_s = \mathbf{0}, \qquad \nabla^2 \mathbf{H}_s - \gamma^2 \mathbf{H}_s = \mathbf{0}$$

This is the **vector Helmholtz equation**, where $\gamma$ is the **complex propagation constant**:

$$\gamma \triangleq \alpha + j\beta = \sqrt{j\omega\mu(\sigma + j\omega\varepsilon)} \qquad \left[\text{m}^{-1}\right]$$

In a **lossless medium** ($\sigma = 0$), $\gamma = j\beta = j k$, where $k = \omega\sqrt{\mu\varepsilon}$ is the **wavenumber**, giving $\nabla^2 \mathbf{E}_s + k^2 \mathbf{E}_s = \mathbf{0}$.

### 10.1.4 Solutions of the wave equation

For a one-dimensional wave propagating along the $z$-axis ($\partial/\partial x = \partial/\partial y = 0$) with $x$-polarized electric field $\mathbf{E}_s(z) = E_{xs}(z)\,\mathbf{a}_x$, the Helmholtz equation reduces to $\frac{d^2 E_{xs}}{dz^2} - \gamma^2 E_{xs} = 0$, whose general solution is:

$$E_{xs}(z) = E_0^+ e^{-\gamma z} + E_0^- e^{+\gamma z} = E_0^+ e^{-\alpha z} e^{-j\beta z} + E_0^- e^{+\alpha z} e^{+j\beta z}$$

Converting back to the instantaneous time domain $\mathbf{E}(z, t) = \operatorname{Re}\{\mathbf{E}_s(z)e^{j\omega t}\}$ (assuming real $E_0^+, E_0^-$):

$$\mathbf{E}(z, t) = \underbrace{E_0^+ e^{-\alpha z} \cos(\omega t - \beta z)\,\mathbf{a}_x}_{\text{Forward } (+z) \text{ traveling wave}} + \underbrace{E_0^- e^{+\alpha z} \cos(\omega t + \beta z)\,\mathbf{a}_x}_{\text{Backward } (-z) \text{ traveling wave}}$$

---


![Figure 10.8](./assets/Figure-10.8.png)
> *Figure 10.8: Beginner 3D visualization of a uniform plane TEM wave showing mutually perpendicular $\mathbf{E}$, $\mathbf{H}$, and propagation direction $\hat{a}_k$.*

## 10.2 Uniform Plane Waves

### 10.2.1 Plane-wave solution in free space

A **uniform plane wave** is an idealized electromagnetic wave whose constant-phase surfaces (**wavefronts**) are infinite parallel planes perpendicular to the propagation direction, and whose field amplitudes $(\mathbf{E}, \mathbf{H})$ are completely uniform across every constant-phase plane ($\frac{\partial}{\partial x} = \frac{\partial}{\partial y} = 0$ for propagation along $\pm z$). In free space ($\alpha = 0$, $\beta = \beta_0 = \omega\sqrt{\mu_0\varepsilon_0}$), a forward-traveling $x$-polarized uniform plane wave is:

$$\mathbf{E}(z, t) = E_0 \cos(\omega t - \beta_0 z)\,\mathbf{a}_x, \qquad \mathbf{H}(z, t) = \frac{E_0}{\eta_0} \cos(\omega t - \beta_0 z)\,\mathbf{a}_y$$

![Figure 10.1](./assets/Figure-10.1.png)
> *Figure 10.1: Snapshot of a linearly polarized uniform plane wave propagating along $+\mathbf{a}_z$ in free space, showing mutually perpendicular electric field $\mathbf{E} = E_x\mathbf{a}_x$ and magnetic field $\mathbf{H} = H_y\mathbf{a}_y$ in phase, separated spatially by wavelength $\lambda$, with $\mathbf{E} \times \mathbf{H}$ pointing along $+\mathbf{a}_z$.*

### 10.2.2 Transverse electromagnetic (TEM) waves

Applying Faraday's phasor equation $\nabla \times \mathbf{E}_s = -j\omega\mu \mathbf{H}_s$ to $\mathbf{E}_s(z) = E_{xs}(z)\mathbf{a}_x + E_{ys}(z)\mathbf{a}_y$ (with $\partial/\partial x = \partial/\partial y = 0$) reveals three fundamental structural properties of every uniform plane wave:

1. **Zero Longitudinal Field Components ($E_z = 0$, $H_z = 0$):** Neither $\mathbf{E}$ nor $\mathbf{H}$ has any component along the direction of propagation $\mathbf{a}_k$. Both fields lie strictly in the plane transverse to propagation—making uniform plane waves **Transverse Electromagnetic (TEM)** waves.
2. **Mutual Orthogonality ($\mathbf{E} \perp \mathbf{H} \perp \mathbf{a}_k$):** $\mathbf{E}$, $\mathbf{H}$, and the unit propagation vector $\mathbf{a}_k$ form a **right-handed orthogonal triad** ($\mathbf{a}_E \times \mathbf{a}_H = \mathbf{a}_k$):
   $$\mathbf{H}_s = \frac{1}{\eta}(\mathbf{a}_k \times \mathbf{E}_s), \qquad \mathbf{E}_s = -\eta(\mathbf{a}_k \times \mathbf{H}_s)$$
3. **In-Phase Oscillation in Lossless Media:** In vacuum or lossless dielectrics, $\mathbf{E}$ and $\mathbf{H}$ reach their maxima and zeros at the exact same points in space and time.

### 10.2.3 Intrinsic impedance of free space

The **intrinsic impedance** $\eta$ of a medium is defined as the complex ratio of the transverse electric field phasor to the orthogonal magnetic field phasor for a single forward-traveling plane wave:

$$\eta \triangleq \frac{E_{xs}^+}{H_{ys}^+} = \sqrt{\frac{j\omega\mu}{\sigma + j\omega\varepsilon}} \qquad \left[\Omega\right]$$

In **free space** ($\sigma = 0$, $\varepsilon = \varepsilon_0$, $\mu = \mu_0$), $\eta$ reduces to a purely real resistance $\eta_0$:

$$\eta_0 = \sqrt{\frac{\mu_0}{\varepsilon_0}} = \sqrt{\frac{4\pi \times 10^{-7}}{8.854 \times 10^{-12}}} \approx 120\pi \approx 376.73\ \Omega$$

### 10.2.4 Phase velocity and wavelength

1. **Phase Velocity ($v_p$):** Tracking a point of constant phase $\omega t - \beta z = \text{constant}$ by setting $\frac{d}{dt}(\omega t - \beta z) = \omega - \beta\frac{dz}{dt} = 0$ gives the speed at which wavefronts advance:
   $$v_p = \frac{dz}{dt} = \frac{\omega}{\beta} \qquad \left[\text{m/s}\right]$$
   In free space, $v_p = c_0 = 1/\sqrt{\mu_0\varepsilon_0} \approx 3 \times 10^8\ \text{m/s}$.
2. **Wavelength ($\lambda$):** The spatial distance between two consecutive points of identical phase at a fixed instant ($\beta \lambda = 2\pi$):
   $$\lambda = \frac{2\pi}{\beta} = \frac{v_p}{f} \qquad \left[\text{m}\right]$$

### 10.2.5 Wave number and propagation constant

* **Propagation Constant ($\gamma = \alpha + j\beta$):**
  * **Attenuation Constant ($\alpha = \operatorname{Re}\{\gamma\}$, $\text{Np/m}$):** Governs exponential amplitude decay $e^{-\alpha z}$ (in decibels per meter: $\alpha_{\text{dB/m}} = 20\log_{10}(e^\alpha) \approx 8.686\,\alpha_{\text{Np/m}}$).
  * **Phase Constant ($\beta = \operatorname{Im}\{\gamma\}$, $\text{rad/m}$):** Governs spatial phase shift per unit distance.
* **Wavenumber ($k$):** In lossless media ($\alpha = 0$), $k = \beta = \frac{2\pi}{\lambda} = \omega\sqrt{\mu\varepsilon}$.

### 10.2.6 Relation between E and H

For a general uniform plane wave propagating in arbitrary unit direction $\mathbf{a}_k$ with complex intrinsic impedance $\eta = |\eta|e^{j\theta_\eta}$:

$$\mathbf{H}_s = \frac{1}{\eta}(\mathbf{a}_k \times \mathbf{E}_s) = \frac{1}{|\eta|}e^{-j\theta_\eta}(\mathbf{a}_k \times \mathbf{E}_s)$$

In a lossy medium where $\theta_\eta > 0$, $\mathbf{H}(z, t)$ **lags behind** $\mathbf{E}(z, t)$ in time phase by angle $\theta_\eta$.

### 10.2.7 Power in a plane wave

Using the time-average Poynting vector $\mathbf{S}_{\text{avg}} = \frac{1}{2}\operatorname{Re}\{\mathbf{E}_s \times \mathbf{H}_s^*\}$ for $\mathbf{E}_s = E_0 e^{-\alpha z} e^{-j\beta z}\mathbf{a}_x$ and $\mathbf{H}_s = \frac{E_0}{|\eta|} e^{-j\theta_\eta} e^{-\alpha z} e^{-j\beta z}\mathbf{a}_y$:

$$\mathbf{S}_{\text{avg}}(z) = \frac{1}{2}\operatorname{Re}\left\{\frac{|E_0|^2}{|\eta|} e^{+j\theta_\eta} e^{-2\alpha z}\right\}\mathbf{a}_z = \frac{|E_0|^2}{2|\eta|} e^{-2\alpha z} \cos\theta_\eta\,\mathbf{a}_z \qquad \left[\text{W/m}^2\right]$$

In lossless free space ($\alpha = 0$, $\theta_\eta = 0$, $|\eta| = \eta_0$), $\mathbf{S}_{\text{avg}} = \dfrac{|E_0|^2}{2\eta_0}\,\mathbf{a}_z = \frac{1}{2}\eta_0 |H_0|^2\,\mathbf{a}_z$.

---

## 10.3 Waves in Lossless Dielectrics

### 10.3.1 Phase constant and velocity

In a **lossless dielectric** ($\sigma = 0$, $\varepsilon = \varepsilon_0 \varepsilon_r$, $\mu = \mu_0 \mu_r$):

$$\alpha = 0, \qquad \beta = \omega\sqrt{\mu\varepsilon} = \frac{\omega}{c_0}\sqrt{\mu_r \varepsilon_r} = \beta_0 \sqrt{\mu_r \varepsilon_r}$$

$$v_p = \frac{\omega}{\beta} = \frac{1}{\sqrt{\mu\varepsilon}} = \frac{c_0}{\sqrt{\mu_r \varepsilon_r}}, \qquad \lambda = \frac{\lambda_0}{\sqrt{\mu_r \varepsilon_r}}$$

### 10.3.2 Intrinsic impedance

$$\eta = \sqrt{\frac{\mu}{\varepsilon}} = \eta_0 \sqrt{\frac{\mu_r}{\varepsilon_r}} \qquad (\text{purely real}, \ \theta_\eta = 0^\circ)$$

### 10.3.3 Refractive index

The **refractive index** $n$ of a lossless dielectric is the ratio of the speed of light in vacuum $c_0$ to the phase velocity $v_p$ inside the medium:

$$n \triangleq \frac{c_0}{v_p} = \sqrt{\mu_r \varepsilon_r} \approx \sqrt{\varepsilon_r} \quad (\text{for non-magnetic dielectrics } \mu_r = 1)$$

---

## 10.4 Waves in Lossy Dielectrics

### 10.4.1 Propagation constant

In a general **lossy medium** ($\sigma \ne 0$, $\varepsilon$, $\mu$), squaring $\gamma = \alpha + j\beta = \sqrt{j\omega\mu(\sigma + j\omega\varepsilon)}$ and separating real and imaginary parts gives:

$$\alpha^2 - \beta^2 = -\omega^2\mu\varepsilon, \qquad 2\alpha\beta = \omega\mu\sigma$$

### 10.4.2 Attenuation and phase constants

Solving the simultaneous system $\alpha^2 + \beta^2 = \omega\mu\sqrt{\sigma^2 + \omega^2\varepsilon^2}$ yields the **exact general formulas** for $\alpha$ and $\beta$ valid in *all* linear isotropic media:

$$\alpha = \omega\sqrt{\frac{\mu\varepsilon}{2}\left[\sqrt{1 + \left(\frac{\sigma}{\omega\varepsilon}\right)^2} - 1\right]} \qquad \left[\text{Np/m}\right]$$

$$\beta = \omega\sqrt{\frac{\mu\varepsilon}{2}\left[\sqrt{1 + \left(\frac{\sigma}{\omega\varepsilon}\right)^2} + 1\right]} \qquad \left[\text{rad/m}\right]$$

### 10.4.3 Intrinsic impedance of lossy media

$$\eta = \sqrt{\frac{j\omega\mu}{\sigma + j\omega\varepsilon}} = \frac{\sqrt{\mu/\varepsilon}}{\left[1 + \left(\dfrac{\sigma}{\omega\varepsilon}\right)^2\right]^{1/4}} \, e^{j\theta_\eta}, \qquad \tan(2\theta_\eta) = \frac{\sigma}{\omega\varepsilon} = \tan\delta \implies \theta_\eta = \frac{\delta}{2} \in \left[0^\circ, 45^\circ\right]$$

### 10.4.4 Loss tangent and classification

The **loss tangent** $\tan\delta = \dfrac{\sigma}{\omega\varepsilon}$ determines whether a medium behaves as a lossless dielectric ($\tan\delta = 0$), low-loss dielectric ($\tan\delta \ll 1$), quasi-conductor ($\tan\delta \sim 1$), or good conductor ($\tan\delta \gg 1$) at operating frequency $\omega$. Notice that the exact same physical material (e.g., seawater with $\sigma \approx 4\ \text{S/m}$, $\varepsilon_r \approx 80$) behaves as a **good conductor at MHz** ($\tan\delta \gg 1$) and as a **low-loss dielectric at optical frequencies** ($\tan\delta \ll 1$)!

### 10.4.5 Low-loss dielectric approximation

When $\dfrac{\sigma}{\omega\varepsilon} \ll 1$, expanding $\sqrt{1 + (\sigma/\omega\varepsilon)^2} \approx 1 + \frac{1}{2}\left(\frac{\sigma}{\omega\varepsilon}\right)^2$ via the binomial theorem yields simple first-order formulas:

$$\alpha \approx \frac{\sigma}{2}\sqrt{\frac{\mu}{\varepsilon}} = \frac{1}{2}\sigma\eta, \qquad \beta \approx \omega\sqrt{\mu\varepsilon}\left[1 + \frac{1}{8}\left(\frac{\sigma}{\omega\varepsilon}\right)^2\right] \approx \omega\sqrt{\mu\varepsilon}$$

$$\eta \approx \sqrt{\frac{\mu}{\varepsilon}}\left(1 + j\frac{\sigma}{2\omega\varepsilon}\right)$$

---


![Figure 10.9](./assets/Figure-10.9.png)
> *Figure 10.9: Comparison of uniform plane wave propagation in a lossless dielectric ($\alpha = 0$, constant amplitude) versus a lossy dielectric (exponential decay $e^{-\alpha z}$ and phase lag).*

## 10.5 Waves in Good Conductors

### 10.5.1 Skin effect and skin depth

In a **good conductor** ($\dfrac{\sigma}{\omega\varepsilon} \gg 1$, so $\sigma + j\omega\varepsilon \approx \sigma$), the propagation constant simplifies to:

$$\gamma \approx \sqrt{j\omega\mu\sigma} = \sqrt{\omega\mu\sigma}\,e^{j45^\circ} = \sqrt{\frac{\omega\mu\sigma}{2}}(1 + j) \implies \alpha = \beta = \sqrt{\pi f \mu \sigma}$$

* **Skin Depth ($\delta$):** As a wave enters a good conductor, its amplitude decays exponentially as $e^{-\alpha z} = e^{-z/\delta}$. The **skin depth** $\delta$ is the penetration distance at which the field amplitude drops to $e^{-1} \approx 36.8\%$ (and power density drops to $e^{-2} \approx 13.5\%$) of its surface value:
  $$\delta \triangleq \frac{1}{\alpha} = \frac{1}{\sqrt{\pi f \mu \sigma}} \qquad \left[\text{m}\right]$$
* **Skin Effect:** At high frequencies ($f \uparrow$), $\delta \propto 1/\sqrt{f}$ becomes microscopically thin (e.g., $\delta \approx 6.6\ \mu\text{m}$ in copper at $100\ \text{MHz}$ and $0.66\ \mu\text{m}$ at $10\ \text{GHz}$), confining AC currents to a thin outer "skin" of conductors and increasing effective AC resistance!

![Figure 10.2](./assets/Figure-10.2.png)
> *Figure 10.2: Exponential spatial decay of electric field amplitude $E(z) = E_0 e^{-z/\delta}$ entering a good conductor ($z \ge 0$), highlighting the skin depth $\delta = 1/\sqrt{\pi f\mu\sigma}$ where amplitude falls to $e^{-1} \approx 36.8\%$ and internal AC current confinement.*

### 10.5.2 Intrinsic impedance of a good conductor

$$\eta_c = \sqrt{\frac{j\omega\mu}{\sigma}} = \sqrt{\frac{\omega\mu}{\sigma}}\,e^{j45^\circ} = (1 + j)\sqrt{\frac{\pi f \mu}{\sigma}} = \frac{1 + j}{\sigma \delta}$$

Notice that $\eta_c$ has a $+45^\circ$ phase angle ($\mathbf{E}$ leads $\mathbf{H}$ by $45^\circ$) and $|\eta_c| \ll \eta_0$ (e.g., $|\eta_c| \approx 3.7\ \text{m}\Omega$ for copper at $100\ \text{MHz}$, making good conductors behave almost like short circuits to incident waves).

### 10.5.3 Surface resistance

The real part of $\eta_c$ is the **surface resistance** $R_s$ (SI unit: ohms per square, $\Omega/\square$ or $\Omega$):

$$R_s \triangleq \operatorname{Re}\{\eta_c\} = \sqrt{\frac{\pi f \mu}{\sigma}} = \frac{1}{\sigma \delta}$$

which equals the exact DC resistance of a square sheet of conductor of thickness equal to one skin depth $\delta$!

### 10.5.4 Power loss in a good conductor

For a good conductor occupying $z \ge 0$ with surface magnetic field phasor $\mathbf{H}_{s}(0) = H_0 \mathbf{a}_y$ ($\mathbf{E}_s(0) = \eta_c H_0 \mathbf{a}_x$), the time-average Poynting power entering unit surface area ($1\ \text{m}^2$) and dissipated as Joule heat inside the conductor is:

$$P_{\text{loss}} = \mathbf{S}_{\text{avg}}(0) \cdot \mathbf{a}_z = \frac{1}{2}\operatorname{Re}\{\eta_c\} |H_0|^2 = \frac{1}{2} R_s |H_0|^2 \qquad \left[\text{W/m}^2\right]$$

### 10.5.5 Surface impedance

The complex ratio of tangential electric field to surface current density $\mathbf{J}_s = \int_0^\infty \sigma\mathbf{E}_s(z)\,dz = \sigma\delta(1-j)^{-1}\mathbf{E}_s(0)$ at the conductor boundary is the **surface impedance** $Z_s$:

$$Z_s \triangleq \frac{E_{ts}}{J_s} = \eta_c = R_s + j X_s = \frac{1 + j}{\sigma \delta}$$

where internal inductive reactance $X_s = \omega L_{s,\text{int}} = R_s = 1/(\sigma\delta)$ equals surface resistance identically at high frequencies.

---

## 10.6 Wave Polarization

**Wave polarization** describes the geometric locus traced out in a fixed transverse plane ($z = \text{const}$) as a function of time $t$ by the tip of the instantaneous **electric field vector** $\mathbf{E}(z, t)$.

Consider a general TEM wave propagating along $+\mathbf{a}_z$ composed of two orthogonal linear components:

$$\mathbf{E}(z, t) = E_x \cos(\omega t - \beta z)\,\mathbf{a}_x + E_y \cos(\omega t - \beta z + \Delta\phi)\,\mathbf{a}_y$$

where $E_x, E_y \ge 0$ and $\Delta\phi = \phi_y - \phi_x$ is the relative phase difference of $E_y$ with respect to $E_x$.

### 10.6.1 Linear polarization

When $\Delta\phi = 0$ (in phase) or $\Delta\phi = \pm\pi$ ($180^\circ$ out of phase), both components reach zero and maximum simultaneously, so $\mathbf{E}(z, t)$ oscillates back and forth along a **fixed straight line** inclined at angle $\tau = \arctan(\pm E_y / E_x)$ to the $+x$-axis (**Linear Polarization, LP**).

### 10.6.2 Circular polarization

When the two orthogonal components have **equal amplitudes** ($E_x = E_y = E_0$) and a **$\pm 90^\circ$ quadrature phase shift** ($\Delta\phi = \pm\pi/2$), $|\mathbf{E}(z, t)| = E_0$ remains constant while the tip of $\mathbf{E}$ rotates smoothly in a **circle** at angular velocity $\omega$ (**Circular Polarization, CP**).

### 10.6.3 Elliptical polarization

In the **most general case** ($E_x \ne E_y$ and/or $\Delta\phi \ne 0, \pm\pi/2, \pm\pi$), eliminating $\omega t - \beta z$ yields the Cartesian equation of a rotated **polarization ellipse**:

$$\left(\frac{E_x(t)}{E_x}\right)^2 - 2\left(\frac{E_x(t)}{E_x}\right)\left(\frac{E_y(t)}{E_y}\right)\cos\Delta\phi + \left(\frac{E_y(t)}{E_y}\right)^2 = \sin^2\Delta\phi$$

(**Elliptical Polarization, EP**—linear and circular polarizations are degenerate special cases of elliptical polarization).

![Figure 10.3](./assets/Figure-10.3.png)
> *Figure 10.3: Time-domain loci traced by the electric field tip $\mathbf{E}(0, t)$ in the transverse $xy$-plane (wave propagating out of page along $+\mathbf{a}_z$): (a) Linear Polarization ($\Delta\phi = 0$), (b) Right-Hand Circular Polarization ($\Delta\phi = -\pi/2$, clockwise rotation viewed from behind), and (c) Elliptical Polarization showing semi-major axis $OA$, semi-minor axis $OB$, and tilt angle $\tau$.*

### 10.6.4 Axial ratio and tilt angle

1. **Axial Ratio ($\text{AR}$):** Ratio of the major axis ($OA$) to the minor axis ($OB$) of the polarization ellipse:
   $$\text{AR} \triangleq \frac{\text{Major Axis}}{\text{Minor Axis}} \in [1, \infty)$$
   * $\text{AR} = 1$ ($0\ \text{dB}$): **Circular polarization**.
   * $\text{AR} \to \infty$: **Linear polarization**.
   * $1 < \text{AR} < \infty$: **Elliptical polarization**.
2. **Tilt Angle ($\tau$):** Angle between the ellipse's major axis and the reference $+x$-axis:
   $$\tan(2\tau) = \frac{2 E_x E_y}{E_x^2 - E_y^2}\cos\Delta\phi$$

### 10.6.5 Right-hand and left-hand polarization

By the **IEEE / Radio Engineering Convention**, point the **thumb of your hand in the direction of wave propagation** ($+\mathbf{a}_k$) and observe the rotation of $\mathbf{E}$ in a fixed transverse plane as time $t$ increases:

* **Right-Hand Circular/Elliptical Polarization (RHCP / RHEP):** Fingers of the **right hand** curl in the direction of $\mathbf{E}$-vector rotation (when propagation is along $+\mathbf{a}_z$, $\Delta\phi = \phi_y - \phi_x < 0$, e.g., $\Delta\phi = -\pi/2$, so $\mathbf{E}$ rotates clockwise when viewed from behind looking along $+\mathbf{a}_z$).
* **Left-Hand Circular/Elliptical Polarization (LHCP / LHEP):** Fingers of the **left hand** curl in the direction of $\mathbf{E}$-vector rotation ($\Delta\phi = \phi_y - \phi_x > 0$, e.g., $\Delta\phi = +\pi/2$ for $+\mathbf{a}_z$ propagation).

> [!warning] Common Pitfall
> **IEEE vs. Optics Handedness Convention:** In radio/antenna engineering (IEEE standard), handedness is defined looking **along the direction of propagation** (away from the transmitter). In classical optics, handedness is traditionally defined looking *toward* the oncoming wave (into the receiver), which reverses "right" and "left". Always use the **IEEE right-thumb-along-propagation** rule in electromagnetics and antenna theory!

### 10.6.6 Superposition of waves

Any linearly polarized wave $\mathbf{E}_s = E_0 \mathbf{a}_x$ decomposes into the sum of equal-amplitude **RHCP** and **LHCP** waves:

$$E_0 \mathbf{a}_x = \underbrace{\frac{E_0}{2}(\mathbf{a}_x - j\mathbf{a}_y)}_{\text{RHCP}} + \underbrace{\frac{E_0}{2}(\mathbf{a}_x + j\mathbf{a}_y)}_{\text{LHCP}}$$

Conversely, superimposing two orthogonal linearly polarized waves of equal amplitude with $\pm 90^\circ$ phase difference synthesizes pure circular polarization.

### 10.6.7 Polarization conversion

* **Quarter-Wave Plate / Polarizer:** Passing an incident linearly polarized wave (oriented at $45^\circ$ to the fast and slow axes of a birefringent crystal or anisotropic waveguide of differential phase delay $\Delta\beta d = \pi/2$) introduces a $90^\circ$ phase shift between orthogonal components, converting **LP $\leftrightarrow$ CP**.
* **Reflection off a PEC:** Reflecting a circularly polarized wave at normal incidence off a perfect conductor reverses its propagation direction ($\mathbf{a}_z \to -\mathbf{a}_z$) while preserving the sense of rotation in space—thereby **reversing its IEEE handedness** (RHCP reflects as LHCP!).

---

## 10.7 Reflection and Transmission at Normal Incidence

### 10.7.1 Normal incidence on a perfect conductor

Consider an incident uniform plane wave traveling along $+\mathbf{a}_z$ in lossless Medium 1 ($\varepsilon_1, \mu_1, \eta_1$) striking a **Perfect Electric Conductor (PEC)** occupying $z \ge 0$ at normal incidence ($\theta_i = 0^\circ$):

1. Incident fields ($z < 0$): $\mathbf{E}_i(z) = E_{i0} e^{-j\beta_1 z}\mathbf{a}_x$, $\quad \mathbf{H}_i(z) = \frac{E_{i0}}{\eta_1} e^{-j\beta_1 z}\mathbf{a}_y$.
2. Reflected fields ($z < 0$, propagating along $-\mathbf{a}_z$): $\mathbf{E}_r(z) = E_{r0} e^{+j\beta_1 z}\mathbf{a}_x$, $\quad \mathbf{H}_r(z) = -\frac{E_{r0}}{\eta_1} e^{+j\beta_1 z}\mathbf{a}_y$.
3. Because tangential $\mathbf{E}$ must vanish on the PEC boundary $z = 0$ ($E_{1t}(0) = 0$) and transmitted fields inside the PEC are zero ($\mathbf{E}_t = \mathbf{0}, \mathbf{H}_t = \mathbf{0}$):
   $$E_{i0} + E_{r0} = 0 \implies E_{r0} = -E_{i0} \qquad (\Gamma = -1,\ \tau = 0)$$

### 10.7.2 Standing waves and nodes

Superimposing the incident and reflected waves in $z \le 0$ produces a **pure standing wave** that does not transport net average power ($\mathbf{S}_{\text{avg}} = \mathbf{0}$):

$$\mathbf{E}_1(z) = E_{i0}\big(e^{-j\beta_1 z} - e^{+j\beta_1 z}\big)\mathbf{a}_x = -2j E_{i0}\sin(\beta_1 z)\,\mathbf{a}_x$$

$$\mathbf{H}_1(z) = \frac{E_{i0}}{\eta_1}\big(e^{-j\beta_1 z} + e^{+j\beta_1 z}\big)\mathbf{a}_y = \frac{2 E_{i0}}{\eta_1}\cos(\beta_1 z)\,\mathbf{a}_y$$

In the instantaneous time domain:

$$\mathbf{E}_1(z, t) = 2 E_{i0} \sin(\beta_1 z)\sin(\omega t)\,\mathbf{a}_x, \qquad \mathbf{H}_1(z, t) = \frac{2 E_{i0}}{\eta_1} \cos(\beta_1 z)\cos(\omega t)\,\mathbf{a}_y$$

* **Nodes & Antinodes:**
  * **$\mathbf{E}$-field nodes (zeros):** Occur at $z = -n\frac{\lambda_1}{2}$ ($n = 0, 1, 2, \dots$), where $\mathbf{H}$ reaches its **maxima** ($2E_{i0}/\eta_1$).
  * **$\mathbf{E}$-field antinodes (maxima $2E_{i0}$):** Occur at $z = -(2n + 1)\frac{\lambda_1}{4}$, where $\mathbf{H}$ has **zeros (nodes)**. Adjacent nodes are separated by $\lambda_1 / 2$, and $\mathbf{E}_1$ and $\mathbf{H}_1$ are in **$90^\circ$ space and time quadrature**.

![Figure 10.4](./assets/Figure-10.4.png)
> *Figure 10.4: Pure standing wave envelopes $|E_1(z)| = 2E_{i0}|\sin(\beta_1 z)|$ and $|H_1(z)| = (2E_{i0}/\eta_1)|\cos(\beta_1 z)|$ in front of a perfect electric conductor at $z = 0$, illustrating alternating $\lambda_1/2$-spaced nodes and antinodes.*

### 10.7.3 Normal incidence on a dielectric interface

When a normally incident plane wave crosses a planar interface at $z = 0$ separating **Medium 1 ($\eta_1, \beta_1$)** from **Medium 2 ($\eta_2, \beta_2$)**, enforcing continuity of tangential $\mathbf{E}$ and tangential $\mathbf{H}$ at $z = 0$ gives:

$$E_{i0} + E_{r0} = E_{t0}, \qquad \frac{E_{i0}}{\eta_1} - \frac{E_{r0}}{\eta_1} = \frac{E_{t0}}{\eta_2}$$

### 10.7.4 Reflection and transmission coefficients

Solving the boundary system defines the **Fresnel normal-incidence reflection coefficient** $\Gamma$ and **transmission coefficient** $\tau$:

$$\Gamma \triangleq \frac{E_{r0}}{E_{i0}} = \frac{\eta_2 - \eta_1}{\eta_2 + \eta_1}, \qquad \tau \triangleq \frac{E_{t0}}{E_{i0}} = \frac{2\eta_2}{\eta_2 + \eta_1} = 1 + \Gamma$$

* **Power Conservation:** In lossless media, reflected power fraction $R = |\Gamma|^2$ and transmitted power fraction $T = \frac{\eta_1}{\eta_2}|\tau|^2$ satisfy $R + T = 1$.
* **Phase Reversal Rule:** If $\eta_2 < \eta_1$ (e.g., air into glass, $n_2 > n_1$), $\Gamma < 0$, causing a **$180^\circ$ ($\pi$) phase reversal** upon reflection; if $\eta_2 > \eta_1$, $\Gamma > 0$ (zero phase shift).

### 10.7.5 Standing wave ratio

Partial reflection ($0 < |\Gamma| < 1$) produces a **partial standing wave** in Medium 1 whose electric field envelope oscillates between $|E_1|_{\max} = |E_{i0}|(1 + |\Gamma|)$ and $|E_1|_{\min} = |E_{i0}|(1 - |\Gamma|)$. The **Standing Wave Ratio ($\text{SWR}$ or $\text{VSWR}$)** is:

$$\text{SWR} \triangleq \frac{|E_1|_{\max}}{|E_1|_{\min}} = \frac{1 + |\Gamma|}{1 - |\Gamma|} \in [1, \infty) \qquad \Longleftrightarrow \qquad |\Gamma| = \frac{\text{SWR} - 1}{\text{SWR} + 1}$$

### 10.7.6 Multiple dielectric layers

When a wave passes through multiple planar dielectric slabs (radomes, anti-reflection coatings, Fabry-Perot filters), forward and backward waves bounce inside each layer. Using **wave impedance transformation**, the total input wave impedance $Z_{\text{in}}$ looking into a lossless slab of thickness $d$, intrinsic impedance $\eta_2$, and phase constant $\beta_2$ terminated by Medium 3 ($\eta_3$) is:

$$Z_{\text{in}} = \eta_2 \frac{\eta_3 + j\eta_2 \tan(\beta_2 d)}{\eta_2 + j\eta_3 \tan(\beta_2 d)}, \qquad \Gamma_{\text{total}} = \frac{Z_{\text{in}} - \eta_1}{Z_{\text{in}} + \eta_1}$$

### 10.7.7 Quarter-wave matching layer

To eliminate reflections completely ($\Gamma_{\text{total}} = 0 \implies Z_{\text{in}} = \eta_1$) between two lossless media $\eta_1$ and $\eta_3$, insert a **quarter-wavelength matching slab** of thickness $d = \frac{\lambda_2}{4}$ ($\beta_2 d = \frac{\pi}{2}$, $\tan(\beta_2 d) \to \infty$):

$$Z_{\text{in}} = \frac{\eta_2^2}{\eta_3} = \eta_1 \implies \eta_2 = \sqrt{\eta_1 \eta_3} \qquad \left(\text{or } n_2 = \sqrt{n_1 n_3}\right)$$

---

## 10.8 Reflection and Transmission at Oblique Incidence

Consider a uniform plane wave in lossless Medium 1 ($\varepsilon_1, \mu_1, n_1$) striking a planar interface ($z = 0$) with lossless Medium 2 ($\varepsilon_2, \mu_2, n_2$) at **angle of incidence** $\theta_i$ measured from the interface normal ($\mathbf{a}_z$), defining the **plane of incidence** (the $xz$-plane containing $\mathbf{k}_i$ and normal $\mathbf{a}_z$).

### 10.8.1 Snell's laws

Matching phase variation $e^{-j k_x x}$ continuously along the entire $z = 0$ boundary ($k_{i,x} = k_{r,x} = k_{t,x}$) yields:

1. **Snell's Law of Reflection:**
   $$\theta_r = \theta_i$$
2. **Snell's Law of Refraction:**
   $$\beta_1 \sin\theta_i = \beta_2 \sin\theta_t \qquad \Longleftrightarrow \qquad n_1 \sin\theta_i = n_2 \sin\theta_t$$

![Figure 10.5](./assets/Figure-10.5.png)
> *Figure 10.5: Oblique incidence of a plane wave at interface $z = 0$ between Medium 1 ($n_1$) and Medium 2 ($n_2$), illustrating Snell's laws ($\theta_r = \theta_i$, $n_1\sin\theta_i = n_2\sin\theta_t$) and field orientations for (a) Perpendicular (TE) polarization ($\mathbf{E}$ normal to plane of incidence) and (b) Parallel (TM) polarization ($\mathbf{E}$ in plane of incidence).*

### 10.8.2 Parallel (TM) polarization

In **Parallel (TM / p-) Polarization**, the electric field vector $\mathbf{E}$ lies **parallel to the plane of incidence** ($xz$-plane), while the magnetic field $\mathbf{H}$ is strictly transverse ($y$-directed).

### 10.8.3 Perpendicular (TE) polarization

In **Perpendicular (TE / s-) Polarization**, the electric field vector $\mathbf{E}$ is **perpendicular to the plane of incidence** ($y$-directed), while the magnetic field $\mathbf{H}$ lies in the plane of incidence.

### 10.8.4 Fresnel equations

Enforcing tangential $\mathbf{E}$ and $\mathbf{H}$ continuity at $z = 0$ yields the **Fresnel reflection and transmission coefficients** for oblique incidence:

| Polarization Mode | Fresnel Reflection Coefficient $\Gamma$ | Fresnel Transmission Coefficient $\tau$ | Non-Magnetic Simplify ($\mu_1 = \mu_2 = \mu_0$) | 
| :--- | :--- | :--- | :--- | 
| **Perpendicular (TE / s-pol)** | $\Gamma_\perp = \dfrac{\eta_2\cos\theta_i - \eta_1\cos\theta_t}{\eta_2\cos\theta_i + \eta_1\cos\theta_t}$ | $\tau_\perp = \dfrac{2\eta_2\cos\theta_i}{\eta_2\cos\theta_i + \eta_1\cos\theta_t} = 1 + \Gamma_\perp$ | $\Gamma_\perp = \dfrac{\sin(\theta_t - \theta_i)}{\sin(\theta_t + \theta_i)}$ | 
| **Parallel (TM / p-pol)** | $\Gamma_\parallel = \dfrac{\eta_2\cos\theta_t - \eta_1\cos\theta_i}{\eta_2\cos\theta_t + \eta_1\cos\theta_i}$ | $\tau_\parallel = \dfrac{2\eta_2\cos\theta_i}{\eta_2\cos\theta_t + \eta_1\cos\theta_i} = (1 + \Gamma_\parallel)\dfrac{\cos\theta_i}{\cos\theta_t}$ | $\Gamma_\parallel = \dfrac{\tan(\theta_i - \theta_t)}{\tan(\theta_i + \theta_t)}$ | 

### 10.8.5 Brewster angle

The **Brewster angle** $\theta_B$ (or **polarizing angle**) is the angle of incidence at which **zero reflection occurs** ($\Gamma = 0$, $100\%$ power transmission):

1. **For Non-Magnetic Dielectrics ($\mu_1 = \mu_2 = \mu_0$, $\varepsilon_1 \ne \varepsilon_2$):**
   * $\Gamma_\perp$ can **never** be zero for any real angle $\theta_i$.
   * $\Gamma_\parallel = 0$ when $\theta_i + \theta_t = 90^\circ$ ($\cos\theta_t = \sin\theta_i$), yielding **Brewster's Law**:
     $$\sin\theta_B = \sqrt{\frac{\varepsilon_2}{\varepsilon_1 + \varepsilon_2}} \qquad \Longleftrightarrow \qquad \tan\theta_B = \sqrt{\frac{\varepsilon_2}{\varepsilon_1}} = \frac{n_2}{n_1}$$
   * **Application:** When an unpolarized wave (containing both TE and TM components) strikes a dielectric at $\theta_i = \theta_B$, the TM component transmits completely while only the pure **TE component reflects**—producing linearly polarized light (and lossless Brewster windows in gas lasers).

### 10.8.6 Critical angle and total internal reflection

When a wave travels from an **optically denser medium into an optically rarer medium** ($n_1 > n_2$, i.e., $\varepsilon_1 > \varepsilon_2$), Snell's law $\sin\theta_t = \frac{n_1}{n_2}\sin\theta_i$ predicts $\theta_t > \theta_i$.

* **Critical Angle ($\theta_c$):** The angle of incidence for which the refracted ray grazes the interface ($\theta_t = 90^\circ$, $\sin\theta_t = 1$):
  $$\sin\theta_c = \frac{n_2}{n_1} = \sqrt{\frac{\varepsilon_2}{\varepsilon_1}} \qquad (n_1 > n_2)$$
* **Total Internal Reflection (TIR):** For all $\theta_i > \theta_c$, $\sin\theta_t > 1$, so $|\Gamma_\perp| = |\Gamma_\parallel| = 1$ and **$100\%$ of the incident power is reflected back into Medium 1** (the physical foundation of **optical fibers** and dielectric waveguides!).

![Figure 10.6](./assets/Figure-10.6.png)
> *Figure 10.6: Ray trajectories for propagation from a denser to a rarer dielectric ($n_1 > n_2$) illustrating (a) partial refraction at $\theta_i < \theta_c$, (b) grazing refraction at the critical angle $\theta_i = \theta_c = \arcsin(n_2/n_1)$, and (c) Total Internal Reflection (TIR) with an exponentially decaying evanescent wave in Medium 2 for $\theta_i > \theta_c$.*

### 10.8.7 Oblique incidence on a perfect conductor

When a wave strikes a PEC ($\eta_2 = 0$) at angle $\theta_i$, the reflected wave exits at $\theta_r = \theta_i$ with $\Gamma_\perp = -1$ and $\Gamma_\parallel = +1$, forming a **standing wave normal to the surface** (with spatial period $\lambda_z = \frac{\lambda}{2\cos\theta_i}$) combined with a **traveling wave parallel to the surface** (with phase velocity $v_{px} = \frac{v_p}{\sin\theta_i} > v_p$)—the exact mechanism of guided modes in metallic waveguides!

### 10.8.8 Evanescent waves

During Total Internal Reflection ($\theta_i > \theta_c$), $\cos\theta_t = \sqrt{1 - \sin^2\theta_t} = -j\sqrt{\left(\frac{n_1}{n_2}\right)^2 \sin^2\theta_i - 1}$ becomes purely imaginary. Substituting into the transmitted wave factor $e^{-j\beta_2(x\sin\theta_t + z\cos\theta_t)}$ yields:

$$\mathbf{E}_t(x, z) = \mathbf{E}_{t0}\, e^{-\alpha_z z}\, e^{-j\beta_x x}, \qquad \alpha_z = \beta_2 \sqrt{\left(\frac{n_1}{n_2}\right)^2\sin^2\theta_i - 1}$$

This **evanescent surface wave** propagates along the interface ($x$) while decaying exponentially into Medium 2 ($z > 0$) without carrying net average real power across the boundary ($S_{\text{avg},z} = 0$).

---

## 10.9 Dispersion and Group Velocity

### 10.9.1 Dispersive and non-dispersive media

* **Non-Dispersive Medium:** Phase velocity $v_p = \omega/\beta$ is **constant, independent of frequency** $\omega$ ($\beta(\omega)$ is strictly linear in $\omega$, e.g., free space and ideal lossless dielectrics). All frequency components of a pulse travel at the same speed, preserving pulse shape.
* **Dispersive Medium:** Permittivity $\varepsilon(\omega)$ (and therefore refractive index $n(\omega)$ and phase velocity $v_p(\omega)$) varies with frequency $\omega$ (e.g., ionosphere plasma, optical glass, waveguides, lossy media). Different spectral components travel at different speeds, causing **pulse broadening (dispersion)**.

### 10.9.2 Phase velocity versus group velocity

Consider a narrowband modulated signal (or wave packet) formed by two closely spaced frequencies $\omega_0 \pm \Delta\omega$ with wavenumbers $\beta_0 \pm \Delta\beta$:

$$E(z, t) = 2 E_0 \cos(\Delta\omega\,t - \Delta\beta\,z)\cos(\omega_0 t - \beta_0 z)$$

1. **Phase Velocity ($v_p$):** Speed of the individual high-frequency carrier crests:
   $$v_p = \frac{\omega}{\beta}$$
2. **Group Velocity ($v_g$):** Speed of the **modulation envelope** (and the speed at which information and signal energy travel):
   $$v_g \triangleq \frac{d\omega}{d\beta} = \left(\frac{d\beta}{d\omega}\right)^{-1}$$
   Relating $v_g$ and $v_p$ via $\beta = \omega / v_p(\omega)$:
   $$v_g = \frac{v_p}{1 - \dfrac{\omega}{v_p}\dfrac{dv_p}{d\omega}} = \frac{c_0}{n(\omega) + \omega\dfrac{dn}{d\omega}}$$
   * **Normal Dispersion ($\frac{dn}{d\omega} > 0$, $\frac{dv_p}{d\omega} < 0$):** $v_g < v_p$.
   * **Anomalous Dispersion ($\frac{dn}{d\omega} < 0$, $\frac{dv_p}{d\omega} > 0$):** $v_g > v_p$ (near atomic absorption resonances).
   * **Non-Dispersive ($\frac{dn}{d\omega} = 0$):** $v_g = v_p$.

![Figure 10.7](./assets/Figure-10.7.png)
> *Figure 10.7: Dispersive $\omega$-$\beta$ dispersion diagram illustrating phase velocity $v_p = \omega_0/\beta_0$ as the slope of the secant line from the origin and group velocity $v_g = d\omega/d\beta$ as the slope of the local tangent at $(\beta_0, \omega_0)$, alongside a modulated wave packet.*

### 10.9.3 Dispersion in dielectrics and plasma

In bound atomic dielectrics, Lorentz oscillator resonances cause $n(\omega)$ to increase gradually with frequency across transparent optical bands (normal dispersion, causing a glass prism to refract blue light more strongly than red light).

### 10.9.4 Pulse propagation

When a baseband pulse of duration $\tau_0$ and spectral bandwidth $\Delta\omega \sim 1/\tau_0$ propagates distance $L$ through a dispersive medium with group-velocity dispersion parameter $\beta_2 = \frac{d^2\beta}{d\omega^2} = \frac{d}{d\omega}\left(\frac{1}{v_g}\right)$, differential arrival times spread the pulse width to $\tau(L) = \sqrt{\tau_0^2 + (\beta_2 L / \tau_0)^2}$, limiting maximum bit rate in optical fibers and wideband links.

### 10.9.5 Plasma frequency

In a collisionless ionized gas (**plasma**, such as Earth's ionosphere) with free electron density $N_e$ ($\text{m}^{-3}$), electron mass $m_e$, and charge $-e$, solving Newton's equation $m_e \frac{d\mathbf{u}}{dt} = -e\mathbf{E}$ yields an effective frequency-dependent relative permittivity:

$$\varepsilon_r(\omega) = 1 - \frac{\omega_p^2}{\omega^2} = 1 - \frac{f_p^2}{f^2}$$

where the **plasma angular frequency** $\omega_p$ (and **plasma frequency** $f_p$) is:

$$\omega_p = \sqrt{\frac{N_e e^2}{m_e \varepsilon_0}}, \qquad f_p = \frac{\omega_p}{2\pi} \approx 9\sqrt{N_e}\ \text{Hz} \quad (N_e \text{ in m}^{-3})$$

* **Propagation Regimes:**
  * **$f > f_p$ ($\varepsilon_r > 0$):** Wave propagates with $\beta = \frac{\omega}{c_0}\sqrt{1 - (f_p/f)^2}$, phase velocity $v_p = \frac{c_0}{\sqrt{1 - (f_p/f)^2}} > c_0$, and group velocity $v_g = c_0\sqrt{1 - (f_p/f)^2} < c_0$ (satisfying **$v_p v_g = c_0^2$**!).
  * **$f < f_p$ ($\varepsilon_r < 0$):** $\beta$ becomes purely imaginary ($\gamma = \alpha$); the wave is **evanescent and totally reflected** back to Earth (enabling long-distance HF skywave radio communication!).

---

## 10.10 Wave Propagation in Special Media

### 10.10.1 Anisotropic media (overview)

In **anisotropic media** (such as birefringent crystals like calcite/quartz, magnetized plasmas, and magnetized ferrites), the constitutive parameter is a $3 \times 3$ **permittivity tensor** $[\varepsilon]$ or **permeability tensor** $[\mu]$ rather than a scalar. Consequently, $\mathbf{D}$ is not parallel to $\mathbf{E}$, and two orthogonal eigen-polarizations (**ordinary** and **extraordinary** waves) propagate with different phase velocities.

### 10.10.2 Ferrites and Faraday rotation

When a linearly polarized wave propagates along the direction of a static DC magnetic bias field $\mathbf{B}_0$ inside a magnetized **ferrite** (or magnetized plasma), the medium exhibits different propagation constants $\beta_+$ and $\beta_-$ for the RHCP and LHCP components of the wave (gyrotropy). Over propagation distance $d$, the plane of linear polarization rotates through the **Faraday rotation angle** $\theta_F$:

$$\theta_F = \frac{1}{2}(\beta_- - \beta_+) d$$

* **Non-Reciprocity:** Unlike optical activity in chiral sugar solutions, Faraday rotation is **non-reciprocal**: reflecting the wave back through the same magnetized medium **doubles** the rotation angle to $2\theta_F$ rather than canceling it—forming the basis of microwave **isolators**, **circulators**, and **gyrators**.

### 10.10.3 Plasma and ionosphere

Earth's ionosphere ($60\text{--}1000\ \text{km}$ altitude) is a stratified magnetized plasma whose electron density $N_e(h)$ peaks in the $F_2$ layer ($N_{e,\max} \sim 10^{12}\ \text{m}^{-3} \implies f_p \approx 9\ \text{MHz}$). Because Earth's geomagnetic field magnetizes the ionosphere, trans-ionospheric VHF/UHF satellite signals experience **Faraday rotation** ($\theta_F \propto 1/f^2$) and group delay dispersion, requiring circularly polarized antennas for satellite links.

### 10.10.4 Metamaterials (overview)

**Metamaterials** are artificially engineered sub-wavelength periodic structures (such as split-ring resonators paired with thin wire arrays) tailored to achieve effective permittivity $\varepsilon_{\text{eff}}$ and effective permeability $\mu_{\text{eff}}$ values unavailable in natural materials:

* **Double-Negative (DNG) / Left-Handed Media ($\varepsilon_{\text{eff}} < 0$ and $\mu_{\text{eff}} < 0$):** Yield a **negative refractive index** $n = -\sqrt{\mu_r \varepsilon_r} < 0$, where $\mathbf{E}, \mathbf{H}, \mathbf{k}$ form a **left-handed triad**, phase velocity points opposite to Poynting energy flow ($\mathbf{S}_{\text{avg}}$), Snell's refraction bends rays to the *same* side of the normal, and flat "superlenses" can overcome the diffraction limit.

---

![Figure 10.10](./assets/Figure-10.10.png)
> *Figure 10.10: Wave propagation regimes across good conductors (skin depth $\delta$), ionized plasma (evanescent below $\omega_p$), and magnetized ferrites.*


[[INDEX|← Syllabus]] | [[09-Maxwells-Equations|← Previous]] | [[11-Transmission-Lines|Next →]]