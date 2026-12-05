---
subject: "Electromagnetics"
status: complete
tags:
  - ec
  - electromagnetics
  - cheatsheet
---

[[INDEX|← Syllabus]] | [[01-Vector-Algebra|Chapter 1]] | [[20-Numerical-Methods-and-Special-Topics-in-Electromagnetics|Chapter 20]]

# Electromagnetics — Master Cheatsheet

---

## 1. Coordinate Systems & Vector Calculus

| System | Coordinates | Differential Length $d\mathbf{l}$ | Differential Volume $dv$ |
|---|---|---|---|
| **Cartesian** | $(x, y, z)$ | $dx\,\hat{a}_x + dy\,\hat{a}_y + dz\,\hat{a}_z$ | $dx\,dy\,dz$ |
| **Cylindrical** | $(\rho, \phi, z)$ | $d\rho\,\hat{a}_\rho + \rho\,d\phi\,\hat{a}_\phi + dz\,\hat{a}_z$ | $\rho\,d\rho\,d\phi\,dz$ |
| **Spherical** | $(r, \theta, \phi)$ | $dr\,\hat{a}_r + r\,d\theta\,\hat{a}_\theta + r\sin\theta\,d\phi\,\hat{a}_\phi$ | $r^2\sin\theta\,dr\,d\theta\,d\phi$ |

- **Divergence Theorem:** $\oint_S \mathbf{A}\cdot d\mathbf{S} = \int_v (\nabla\cdot\mathbf{A})\,dv$
- **Stokes' Theorem:** $\oint_L \mathbf{A}\cdot d\mathbf{l} = \int_S (\nabla\times\mathbf{A})\cdot d\mathbf{S}$
- **Vector Identities:** $\nabla\cdot(\nabla\times\mathbf{A}) = 0$, $\nabla\times(\nabla V) = 0$, $\nabla^2\mathbf{A} = \nabla(\nabla\cdot\mathbf{A}) - \nabla\times(\nabla\times\mathbf{A})$

---

## 2. Electrostatics & Magnetostatics

- **Coulomb's Law & $\mathbf{E}$-Field:** $\mathbf{E} = \dfrac{Q}{4\pi\varepsilon R^2}\hat{a}_R$, $\quad \mathbf{D} = \varepsilon\mathbf{E}$
- **Gauss's Law:** $\oint_S \mathbf{D}\cdot d\mathbf{S} = Q_{\text{enc}}$, $\quad \nabla\cdot\mathbf{D} = \rho_v$
- **Potential & Energy:** $\mathbf{E} = -\nabla V$, $\quad W_e = \frac{1}{2}\int_v \mathbf{D}\cdot\mathbf{E}\,dv = \frac{1}{2}CV^2$
- **Boundary Conditions (Electrostatic):** $E_{1t} = E_{2t}$, $\quad D_{1n} - D_{2n} = \rho_s$
- **Biot-Savart & Ampère's Law:** $d\mathbf{H} = \dfrac{I\,d\mathbf{l}\times\hat{a}_R}{4\pi R^2}$, $\quad \oint_L \mathbf{H}\cdot d\mathbf{l} = I_{\text{enc}}$, $\quad \nabla\times\mathbf{H} = \mathbf{J}$
- **Magnetic Flux & Energy:** $\mathbf{B} = \mu\mathbf{H}$, $\quad \nabla\cdot\mathbf{B} = 0$, $\quad W_m = \frac{1}{2}\int_v \mathbf{B}\cdot\mathbf{H}\,dv = \frac{1}{2}LI^2$
- **Boundary Conditions (Magnetostatic):** $B_{1n} = B_{2n}$, $\quad \hat{a}_{n21}\times(\mathbf{H}_1 - \mathbf{H}_2) = \mathbf{K}$ (where $\hat{a}_{n21}$ points from Medium 2 into Medium 1)

---

## 3. Maxwell's Equations & Plane Waves

| Law | Differential Form | Integral Form |
|---|---|---|
| **Gauss (E)** | $\nabla\cdot\mathbf{D} = \rho_v$ | $\oint_S \mathbf{D}\cdot d\mathbf{S} = Q_{\text{enc}}$ |
| **Gauss (B)** | $\nabla\cdot\mathbf{B} = 0$ | $\oint_S \mathbf{B}\cdot d\mathbf{S} = 0$ |
| **Faraday** | $\nabla\times\mathbf{E} = -\dfrac{\partial\mathbf{B}}{\partial t}$ | $\oint_L \mathbf{E}\cdot d\mathbf{l} = -\dfrac{d}{dt}\int_S \mathbf{B}\cdot d\mathbf{S}$ |
| **Ampère-Maxwell** | $\nabla\times\mathbf{H} = \mathbf{J} + \dfrac{\partial\mathbf{D}}{\partial t}$ | $\oint_L \mathbf{H}\cdot d\mathbf{l} = I_c + I_d$ |

- **Propagation Constant:** $\gamma = \alpha + j\beta = \sqrt{j\omega\mu(\sigma + j\omega\varepsilon)}$
- **Lossless Medium ($\sigma=0$):** $\alpha = 0,\; \beta = \omega\sqrt{\mu\varepsilon},\; \eta = \sqrt{\mu/\varepsilon},\; v_p = 1/\sqrt{\mu\varepsilon}$
- **Good Conductor ($\sigma \gg \omega\varepsilon$):** $\alpha = \beta = \sqrt{\pi f\mu\sigma},\quad \delta = \dfrac{1}{\sqrt{\pi f\mu\sigma}}$
- **Poynting Vector:** $\mathbf{P}_{\text{avg}} = \frac{1}{2}\operatorname{Re}(\mathbf{E}_s \times \mathbf{H}_s^*)$
- **Reflection & Transmission (Normal Incidence):** $\Gamma = \dfrac{\eta_2 - \eta_1}{\eta_2 + \eta_1},\quad \tau = 1 + \Gamma = \dfrac{2\eta_2}{\eta_1 + \eta_2}$

---

## 4. Transmission Lines, Smith Chart & Waveguides

- **Characteristic Impedance & Propagation:**
  $$Z_0 = \sqrt{\frac{R' + j\omega L'}{G' + j\omega C'}}, \qquad \gamma = \sqrt{(R' + j\omega L')(G' + j\omega C')}$$
- **Input Impedance (Lossless):**
  $$Z_{\text{in}}(l) = Z_0\,\frac{Z_L + j Z_0\tan(\beta l)}{Z_0 + j Z_L\tan(\beta l)}$$
  - $\lambda/4$ transformer: $Z_{\text{in}} = \dfrac{Z_0^2}{Z_L}$ (match via $Z_0 = \sqrt{Z_S Z_L}$)
  - $\lambda/2$ line: $Z_{\text{in}} = Z_L$
- **Reflection & VSWR:**
  $$\Gamma_L = \frac{Z_L - Z_0}{Z_L + Z_0}, \qquad s = \text{VSWR} = \frac{1 + |\Gamma_L|}{1 - |\Gamma_L|}$$
- **Rectangular Waveguide ($a > b$) $\text{TE}_{mn}/\text{TM}_{mn}$:**
  $$f_{c,mn} = \frac{u}{2}\sqrt{\left(\frac{m}{a}\right)^2 + \left(\frac{n}{b}\right)^2}, \qquad \beta = \omega\sqrt{\mu\varepsilon}\sqrt{1 - \left(\frac{f_c}{f}\right)^2}$$
  - Dominant mode: $\text{TE}_{10}$ ($f_{c,10} = \dfrac{u}{2a}$)

---

## 5. Antennas & Radio Propagation

- **Radiation Resistance:**
  - Hertzian dipole ($dl \ll \lambda$): $R_r = 80\pi^2\left(\dfrac{dl}{\lambda}\right)^2$
  - Half-wave dipole ($\lambda/2$): $R_r \approx 73.1\,\Omega,\; D_{\max} = 1.64\;(2.15\text{ dBi})$
- **Directivity, Gain & Effective Aperture:**
  $$G = \eta_{\text{rad}} D, \qquad A_e = \frac{\lambda^2}{4\pi} G$$
- **Friis Transmission Equation:**
  $$P_r = P_t G_t G_r \left(\frac{\lambda}{4\pi R}\right)^2$$
- **Far-Field (Fraunhofer) Distance:** $R \ge \dfrac{2D^2}{\lambda}$
