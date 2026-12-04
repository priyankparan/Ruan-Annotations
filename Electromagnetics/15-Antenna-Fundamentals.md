---
subject: "Electromagnetics and Antenna Theory"
topic: 15
status: figures-pending
tags:
  - ec
  - electromagnetics
---

[[INDEX|← Syllabus]] | [[14-Optical-Fibers-and-Microwave-Devices|← Previous]] | [[16-Wire-Antennas|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 15. Antenna Fundamentals

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Antenna Fundamentals))
    Introduction to Antennas
      Transducer and Radiation Mechanism
      Antenna Types and Operating Modes
      Reciprocity Principle
    Radiation Fundamentals
      Retarded Potentials
      Reactive Fresnel and Fraunhofer Regions
      Hertzian Dipole Fields and Power
    Antenna Parameters
      Radiation Pattern Lobes and Beamwidths
      Radiation Intensity Solid Angle Directivity Gain
      Radiation Resistance Efficiency and Bandwidth
      Polarization PLF Noise Temperature Aperture
    Reciprocity and Link Equations
      Transmit-Receive Pattern Equivalence
      Directivity and Effective Aperture Relation
      Friis Transmission and Radar Range Equations
    Radiation Integrals
      Electric and Magnetic Vector Potentials
      Far-Field Parallel-Ray Approximations
      Pattern Synthesis from Current Distributions
```

---

## 15.1 Introduction to Antennas

### 15.1.1 Antenna as a transducer

By the IEEE standard definition, an **antenna** (or aerial) is a metallic or dielectric structure designed to **radiate or receive electromagnetic waves**. Functionally, an antenna acts as an **electromagnetic transducer** and **impedance-matching transformer** bridging two distinct propagation regimes:

1. **Transmit Mode:** Converts guided electromagnetic energy traveling along a transmission line or waveguide (characteristic impedance $Z_0$, typically $50\ \Omega$) into an unguided spherical electromagnetic wave propagating through free space (intrinsic impedance $\eta_0 \approx 377\ \Omega$).
2. **Receive Mode:** Intercepts an incident free-space plane wave and converts its spatial electric and magnetic fields back into guided RF voltages and currents delivered to a receiver front-end.

### 15.1.2 Radiation mechanism

Electromagnetic radiation requires **time-varying currents** or **accelerated/decelerated electric charges**:

1. **When Charges Do NOT Radiate:**
   * A **stationary charge** ($\mathbf{v} = \mathbf{0}$) produces only a static Coulomb electric field ($\mathbf{E} \propto 1/r^2$, $\mathbf{H} = \mathbf{0}$) that stores energy locally without radiating.
   * A charge moving at **constant velocity** ($\mathbf{a} = d\mathbf{v}/dt = \mathbf{0}$) along a straight uniform wire produces steady electric and magnetic fields attached to the charge, again carrying zero net radiated power to infinity.
2. **When Charges DO Radiate:**
   * Whenever charges undergo **acceleration or deceleration** ($\mathbf{a} = d\mathbf{v}/dt \ne \mathbf{0}$)—either because the driving current varies sinusoidally in time ($\frac{\partial I}{\partial t} \ne 0$) or because the guiding conductor curves, bends, flares, or terminates—the attached electric field lines cannot adjust instantaneously beyond the speed of light $c_0$.
   * **Field-Line Detachment:** Along a flared two-wire transmission line driven by an AC source, electric field lines spanning the conductors bulge outward during each half-cycle, pinch together as the source polarity reverses, and **detach as closed self-sustaining electromagnetic loops** propagating outward at velocity $c_0$.

![Figure 15.1](./assets/Figure-15.1.png)
> *Figure 15.1: Antenna transducer function and radiation mechanism: (a) impedance transition from a guided transmission line ($Z_0$) to free space ($\eta_0 \approx 377\ \Omega$), and (b) detachment of closed electric field loops from a flared two-wire transmission line excited by a time-varying source.*

### 15.1.3 Types of antennas

| Antenna Family | Representative Structures | Physical Radiation Mechanism | Typical Frequency Range & Applications |
| :--- | :--- | :--- | :--- |
| **Wire Antennas** | Half-wave dipole, quarter-wave monopole, loop, Yagi-Uda, helical | Standing or traveling oscillating currents along metallic conductors | HF, VHF, UHF ($3\ \text{MHz}\text{--}3\ \text{GHz}$); FM/TV broadcast, mobile radios, RFID |
| **Aperture Antennas** | Pyramidal/conical horns, open-ended waveguides, slotted waveguides | Guided waveguide fields radiating across an open metallic aperture | Microwave & mmWave ($1\text{--}100\ \text{GHz}$); radar feeds, satellite earth stations |
| **Reflector Antennas** | Parabolic dish (prime-focus, Cassegrain), corner reflector | Geometric optical collimation of a feed-horn wavefront into a narrow beam | Microwave & mmWave ($1\text{--}300\ \text{GHz}$); deep-space telemetry, radio astronomy, VSAT |
| **Microstrip / Printed Antennas** | Rectangular/circular patch, Printed Inverted-F Antenna (PIFA) | Fringing electric fields at the radiating edges of a resonant dielectric cavity | UHF to mmWave ($0.8\text{--}100\ \text{GHz}$); smartphones, GPS, aircraft skin, 5G arrays |
| **Lens Antennas** | Dielectric convex lens, zoned lens, Luneburg lens | Refractive phase equalization transforming spherical waves into plane waves | Millimeter-wave & sub-mm ($30\text{--}300\ \text{GHz}$); automotive radar, imaging |
| **Array Antennas** | Uniform linear array, planar phased array, log-periodic dipole array | Coherent vector superposition and electronic phase steering of multiple elements | VHF to mmWave; phased-array radar, 5G massive MIMO, direction finding |

### 15.1.4 Transmitting and receiving antennas

* **Transmitting Antenna:** Excited by an RF generator of source impedance $Z_g$; launches an outward-expanding spherical wave whose power density decays as $1/r^2$ in the far field.
* **Receiving Antenna:** Illuminated at large distance $R$ by a locally planar wave of uniform incident power density $\mathbf{S}_{\text{inc}}$; extracts electromagnetic power over its effective capture area and delivers it to a load impedance $Z_L$.

### 15.1.5 Reciprocity in antennas

By the **Lorentz Reciprocity Theorem** (Chapter 9), provided an antenna and its surrounding propagation medium are composed entirely of **linear, isotropic materials** (with symmetric permittivity $[\varepsilon]$ and permeability $[\mu]$ tensors, excluding biased ferrites or magnetized plasmas), the antenna behaves identically in transmission and reception: its **directional radiation pattern, directivity, gain, polarization, and input impedance are identical** whether transmitting or receiving.

---

## 15.2 Radiation Fundamentals

### 15.2.1 Radiation from a current element

To analyze any complex antenna, we first determine the exact electromagnetic fields radiated by the simplest building block: an **infinitesimal filamentary current element** (also called a **Hertzian dipole** or **ideal current element**) of differential length $dz' \ll \lambda$ centered at the coordinate origin and oriented along the $z$-axis, carrying a uniform time-harmonic phasor current $I_0$:

$$\mathbf{J}_s(\mathbf{r}')\,dv' = I_0\,dz'\,\mathbf{a}_z\,\delta(\mathbf{r}')$$

### 15.2.2 Retarded potentials and radiation fields

From Chapter 9, in a lossless homogeneous medium $(\varepsilon_0, \mu_0)$ with free-space wavenumber $\beta = k_0 = \omega\sqrt{\mu_0\varepsilon_0} = 2\pi/\lambda$, the time-harmonic **retarded magnetic vector potential** $\mathbf{A}_s(\mathbf{r})$ at observation point $\mathbf{r}$ is:

$$\mathbf{A}_s(\mathbf{r}) = \frac{\mu_0}{4\pi} \iiint_{v'} \frac{\mathbf{J}_s(\mathbf{r}')\,e^{-j\beta|\mathbf{r} - \mathbf{r}'|}}{|\mathbf{r} - \mathbf{r}'|}\,dv'$$

Once $\mathbf{A}_s(\mathbf{r})$ is evaluated, the exact magnetic and electric field phasors everywhere in source-free space follow directly from Maxwell's curl equations:

$$\mathbf{H}_s(\mathbf{r}) = \frac{1}{\mu_0}\nabla \times \mathbf{A}_s(\mathbf{r}), \qquad \mathbf{E}_s(\mathbf{r}) = \frac{1}{j\omega\varepsilon_0}\nabla \times \mathbf{H}_s(\mathbf{r}) = -j\omega\mathbf{A}_s(\mathbf{r}) - \frac{j}{\omega\mu_0\varepsilon_0}\nabla\big(\nabla \cdot \mathbf{A}_s(\mathbf{r})\big)$$

### 15.2.3 Near field, Fresnel, and far field regions

The space surrounding an antenna of largest overall physical dimension $D$ is partitioned into three concentric regions according to radial distance $R$ from the antenna:

| Field Region | Radial Distance Boundaries | Dominant Physical Behavior & Wave Structure |
| :--- | :--- | :--- |
| **1. Reactive Near-Field Region** | $0 < R < 0.62\sqrt{\dfrac{D^3}{\lambda}}$ | Non-radiating stored electric/magnetic energy ($1/r^2, 1/r^3$ terms) dominates over radiating fields; radial field $E_r \ne 0$; placing objects here alters antenna input impedance $Z_A$. |
| **2. Radiating Near-Field (Fresnel) Region** | $0.62\sqrt{\dfrac{D^3}{\lambda}} \le R < \dfrac{2D^2}{\lambda}$ | Radiating fields dominate over reactive fields, **but the angular radiation pattern still varies with distance $R$** because spherical wavefront curvature causes non-negligible phase differences across aperture $D$. |
| **3. Far-Field (Fraunhofer) Region** | $R \ge \dfrac{2D^2}{\lambda}$ | Wavefronts are **locally planar TEM waves** ($\mathbf{E} \perp \mathbf{H} \perp \mathbf{a}_r$, $E/H = \eta_0$); fields decay strictly as $1/r$; **angular radiation pattern is independent of distance $R$**. |

*(Note: For electrically small antennas where $D \lesssim \lambda/2$, the boundary between reactive near field and far field simplifies to $R \approx \lambda / (2\pi) \approx 0.159\lambda$, where $\beta R = 1$.)*

### 15.2.4 Far-field condition

To ensure that spherical waves originating from different points across an antenna of maximum aperture dimension $D$ arrive at an observation point at distance $R$ with a maximum phase error less than $\Delta\phi_{\max} = \frac{\pi}{8} = 22.5^\circ$ (path difference $\Delta R \le \lambda/16$), all three **Fraunhofer far-field conditions** must hold simultaneously:

$$R \ge \frac{2 D^2}{\lambda}, \qquad R \gg D, \qquad R \gg \lambda$$

![Figure 15.2](./assets/Figure-15.2.png)
> *Figure 15.2: Concentric field regions surrounding an antenna of largest dimension $D$: Reactive Near-Field ($R < 0.62\sqrt{D^3/\lambda}$), Radiating Near-Field / Fresnel ($0.62\sqrt{D^3/\lambda} \le R < 2D^2/\lambda$), and Far-Field / Fraunhofer ($R \ge 2D^2/\lambda$) where spherical wavefronts become locally planar TEM waves.*

### 15.2.5 Radiation fields of time-varying currents

For the infinitesimal $z$-directed current element $I_0\,dz'$ at the origin ($\mathbf{r}' = \mathbf{0}$, $|\mathbf{r} - \mathbf{r}'| = r$), the retarded vector potential is:

$$\mathbf{A}_s(r, \theta, \phi) = \frac{\mu_0 I_0\,dz'}{4\pi r}e^{-j\beta r}\,\mathbf{a}_z$$

Projecting the Cartesian unit vector $\mathbf{a}_z = \cos\theta\,\mathbf{a}_r - \sin\theta\,\mathbf{a}_\theta$ onto the spherical basis $(\mathbf{a}_r, \mathbf{a}_\theta, \mathbf{a}_\phi)$ gives:

$$A_{rs} = \frac{\mu_0 I_0\,dz'}{4\pi r}e^{-j\beta r}\cos\theta, \qquad A_{\theta s} = -\frac{\mu_0 I_0\,dz'}{4\pi r}e^{-j\beta r}\sin\theta, \qquad A_{\phi s} = 0$$

### 15.2.6 Fields of a Hertzian dipole

Taking $\mathbf{H}_s = \frac{1}{\mu_0}\nabla \times \mathbf{A}_s$ and $\mathbf{E}_s = \frac{1}{j\omega\varepsilon_0}\nabla \times \mathbf{H}_s$ in spherical coordinates (with $\partial/\partial\phi = 0$) yields the **exact electromagnetic fields** valid at *all* distances $r > 0$:

$$\begin{aligned}
H_{\phi s} &= \frac{j\beta I_0\,dz'}{4\pi r}\left(1 + \frac{1}{j\beta r}\right)\sin\theta\,e^{-j\beta r} \\[6pt]
E_{rs} &= \frac{\eta_0 I_0\,dz'}{2\pi r^2}\left(1 + \frac{1}{j\beta r}\right)\cos\theta\,e^{-j\beta r} \\[6pt]
E_{\theta s} &= \frac{j\eta_0 \beta I_0\,dz'}{4\pi r}\left(1 + \frac{1}{j\beta r} - \frac{1}{(\beta r)^2}\right)\sin\theta\,e^{-j\beta r}
\end{aligned}$$

with $H_{rs} = H_{\theta s} = E_{\phi s} = 0$. Notice the three distance dependencies:
* **$1/r^3$ terms:** Quasi-static electric dipole field (dominant in the reactive near field $\beta r \ll 1$).
* **$1/r^2$ terms:** Induction magnetic and radial electric field.
* **$1/r$ terms:** **Radiation field** (dominant in the far field $\beta r \gg 1$, where $1/(\beta r) \ll 1$ and $E_{rs} \to 0$):

$$E_{\theta s} = j\frac{\eta_0 \beta I_0\,dz'}{4\pi r}\sin\theta\,e^{-j\beta r}, \qquad H_{\phi s} = j\frac{\beta I_0\,dz'}{4\pi r}\sin\theta\,e^{-j\beta r} = \frac{E_{\theta s}}{\eta_0} \qquad (\text{Far Field, } \beta r \gg 1)$$

### 15.2.7 Radiated power and radiation resistance of a Hertzian dipole

1. **Time-Average Poynting Vector:** Using $\mathbf{S}_{\text{avg}} = \frac{1}{2}\operatorname{Re}\{\mathbf{E}_s \times \mathbf{H}_s^*\}$ in the far field:
   $$\mathbf{S}_{\text{avg}}(r, \theta) = \frac{1}{2}\operatorname{Re}\Big\{E_{\theta s} H_{\phi s}^*\Big\}\,\mathbf{a}_r = \frac{\eta_0 \beta^2 |I_0|^2 (dz')^2}{32\pi^2 r^2}\sin^2\theta\,\mathbf{a}_r \qquad \left[\text{W/m}^2\right]$$
   *(Notice that radiation vanishes along the dipole axis $\theta = 0, \pi$ and peaks broadside in the equatorial plane $\theta = \pi/2$, forming a 3D doughnut pattern.)*
2. **Total Radiated Power ($P_{\text{rad}}$):** Integrating $\mathbf{S}_{\text{avg}}$ over a closed sphere of radius $r$ ($d\mathbf{S} = r^2\sin\theta\,d\theta\,d\phi\,\mathbf{a}_r$, using $\int_0^\pi \sin^3\theta\,d\theta = \frac{4}{3}$ and $\beta = \frac{2\pi}{\lambda}$):
   $$P_{\text{rad}} = \int_0^{2\pi} \int_0^\pi \frac{\eta_0 \beta^2 |I_0|^2 (dz')^2}{32\pi^2 r^2}\sin^3\theta\,r^2\,d\theta\,d\phi = \frac{\eta_0 \pi}{3}\left(\frac{dz'}{\lambda}\right)^2 |I_0|^2 \approx 40\pi^2 \left(\frac{dz'}{\lambda}\right)^2 |I_0|^2 \qquad \left[\text{W}\right]$$
3. **Radiation Resistance ($R_r$):** Equating $P_{\text{rad}} = \frac{1}{2}|I_0|^2 R_r$ (where $I_0$ is peak current) yields the radiation resistance of a Hertzian dipole in free space ($\eta_0 \approx 120\pi\ \Omega$):
   $$R_r = \frac{2 P_{\text{rad}}}{|I_0|^2} = \frac{2\pi\eta_0}{3}\left(\frac{dz'}{\lambda}\right)^2 \approx 80\pi^2 \left(\frac{dz'}{\lambda}\right)^2 \approx 789.6\left(\frac{dz'}{\lambda}\right)^2 \qquad \left[\Omega\right]$$

![Figure 15.3](./assets/Figure-15.3.png)
> *Figure 15.3: Infinitesimal Hertzian dipole ($I_0\,dz'$) oriented along the $z$-axis showing far-field spherical components $E_\theta$ and $H_\phi$, radial Poynting power flux $\mathbf{S}_{\text{avg}}$, and its $\sin^2\theta$ omnidirectional doughnut radiation pattern with nulls along $\theta = 0, \pi$.*

---

## 15.3 Antenna Parameters

### 15.3.1 Radiation pattern: field, power, and decibel patterns

An **antenna radiation pattern** is a mathematical function or graphical plot depicting the spatial variation of far-field radiation properties as a function of spherical direction angles $(\theta, \phi)$ at a fixed large radial distance $r$:

1. **Normalized Field Pattern ($F(\theta, \phi)$):** Magnitude of the far-field electric (or magnetic) field normalized to its global maximum:
   $$F(\theta, \phi) \triangleq \frac{|\mathbf{E}(r, \theta, \phi)|}{|\mathbf{E}(r, \theta, \phi)|_{\max}} \in [0, 1]$$
2. **Normalized Power Pattern ($P_n(\theta, \phi)$):** Proportional to the square of the field pattern:
   $$P_n(\theta, \phi) \triangleq \frac{S_{\text{avg}}(r, \theta, \phi)}{S_{\text{avg},\max}} = \frac{U(\theta, \phi)}{U_{\max}} = \big|F(\theta, \phi)\big|^2 \in [0, 1]$$
3. **Decibel (dB) Power Pattern ($P_{\text{dB}}(\theta, \phi)$):**
   $$P_{\text{dB}}(\theta, \phi) \triangleq 10\log_{10} P_n(\theta, \phi) = 20\log_{10} F(\theta, \phi) \qquad \left[\text{dB}\right]$$
4. **Principal Plane Cuts:** For a linearly polarized antenna, the **E-plane** is the plane containing the electric field vector $\mathbf{E}$ and the direction of maximum radiation; the **H-plane** is the orthogonal plane containing the magnetic field vector $\mathbf{H}$ and the direction of maximum radiation.

### 15.3.2 Radiation pattern lobes: main, side, back

* **Radiation Lobe:** Any portion of the radiation pattern bounded by regions of relatively weak radiation intensity (**nulls**).
* **Main Lobe (Major Lobe):** The radiation lobe containing the direction of maximum radiation.
* **Minor Lobes:** All radiation lobes other than the main lobe (representing undesired radiation in unintended directions).
* **Side Lobes:** Minor lobes adjacent to the main lobe.
* **Back Lobe:** The minor lobe whose axis is oriented approximately $180^\circ$ opposite to the main lobe.
* **Side-Lobe Level ($\text{SLL}$):** Ratio of the peak power density of the highest side lobe to the peak power density of the main lobe:
  $$\text{SLL}_{\text{dB}} = 10\log_{10}\left(\frac{U_{\text{sidelobe},\max}}{U_{\text{main},\max}}\right) \qquad \left[\text{dB}\right]$$

### 15.3.3 Half-power beamwidth and first-null beamwidth

1. **Half-Power Beamwidth ($\text{HPBW}$ / $3\ \text{dB}$ Beamwidth):** In a plane containing the direction of the main-beam maximum, the angular separation between the two directions where the radiation intensity drops to **one-half** ($P_n = 0.5$, $-3\ \text{dB}$) of its peak value—equivalently, where field magnitude drops to $1/\sqrt{2} \approx 0.707$ of its peak.
2. **First-Null Beamwidth ($\text{FNBW}$):** The angular separation between the **first nulls** (zeros) immediately flanking the main lobe on either side (typically $\text{FNBW} \approx 2\,\text{HPBW}$ for uniform apertures).

![Figure 15.4](./assets/Figure-15.4.png)
> *Figure 15.4: Antenna radiation pattern in (a) polar coordinates and (b) rectangular decibel coordinates illustrating the Main Lobe, Side Lobes, Back Lobe, Nulls, Half-Power Beamwidth ($\text{HPBW}$ at $-3\ \text{dB}$), First-Null Beamwidth ($\text{FNBW}$), and Side-Lobe Level ($\text{SLL}$).*

### 15.3.4 Radiation intensity

The **radiation intensity** $U(\theta, \phi)$ in a given direction is defined as the **power radiated by an antenna per unit solid angle** (SI unit: watts per steradian, $\text{W/sr}$):

$$U(\theta, \phi) \triangleq r^2 S_{\text{avg}}(r, \theta, \phi) \qquad \left[\text{W/sr}\right]$$

Because $S_{\text{avg}} \propto 1/r^2$ in the far field, $U(\theta, \phi)$ is **strictly independent of radial distance $r$**. Total radiated power is obtained by integrating $U(\theta, \phi)$ over all $4\pi$ steradians of a closed sphere:

$$P_{\text{rad}} = \oiint_{4\pi} U(\theta, \phi)\,d\Omega = \int_0^{2\pi} \int_0^\pi U(\theta, \phi)\sin\theta\,d\theta\,d\phi \qquad \left[\text{W}\right]$$

For a hypothetical **isotropic radiator** radiating power $P_{\text{rad}}$ uniformly in all directions, the uniform radiation intensity is $U_0 = \dfrac{P_{\text{rad}}}{4\pi}\ \left[\text{W/sr}\right]$.

### 15.3.5 Solid angle and beam area

1. **Solid Angle ($\Omega$):** On a sphere of radius $r$, a surface patch of area $dA = r^2\sin\theta\,d\theta\,d\phi$ subtends a **differential solid angle** $d\Omega$:
   $$d\Omega \triangleq \frac{dA}{r^2} = \sin\theta\,d\theta\,d\phi \qquad \left[\text{sr (steradian)}\right]$$
   Integrating over a full sphere yields $\Omega_{\text{sphere}} = \int_0^{2\pi}\int_0^\pi \sin\theta\,d\theta\,d\phi = 4\pi\ \text{sr} \approx 41,253\ \text{square degrees}$.
2. **Beam Solid Angle / Beam Area ($\Omega_A$):** The solid angle through which **all** of the antenna's radiated power $P_{\text{rad}}$ would pass if its radiation intensity remained constant at its peak value $U_{\max}$ across $\Omega_A$ and zero elsewhere:
   $$\Omega_A \triangleq \oiint_{4\pi} P_n(\theta, \phi)\,d\Omega = \frac{1}{U_{\max}}\oiint_{4\pi} U(\theta, \phi)\,d\Omega = \frac{P_{\text{rad}}}{U_{\max}} \qquad \left[\text{sr}\right]$$
   For narrow-beam antennas with negligible minor lobes, Kraus's approximation estimates $\Omega_A \approx \text{HPBW}_E \cdot \text{HPBW}_H$ (with beamwidths in radians).

![Figure 15.5](./assets/Figure-15.5.png)
> *Figure 15.5: Spherical solid-angle geometry ($d\Omega = \sin\theta\,d\theta\,d\phi$) comparing uniform isotropic radiation intensity $U_0 = P_{\text{rad}}/(4\pi)$ against a directional radiation pattern $U(\theta, \phi)$ of equivalent beam solid angle $\Omega_A = P_{\text{rad}}/U_{\max}$.*

### 15.3.6 Directivity

The **directivity** $D(\theta, \phi)$ of an antenna is the ratio of the radiation intensity in direction $(\theta, \phi)$ to the radiation intensity averaged over all directions (i.e., that of an isotropic source radiating the **same total power** $P_{\text{rad}}$):

$$D(\theta, \phi) \triangleq \frac{U(\theta, \phi)}{U_0} = \frac{4\pi\,U(\theta, \phi)}{P_{\text{rad}}}$$

When stated as a single number without angles, **maximum directivity** $D_0$ is implied:

$$D_0 = D_{\max} = \frac{4\pi\,U_{\max}}{P_{\text{rad}}} = \frac{4\pi}{\Omega_A}, \qquad D_{0,\text{dBi}} = 10\log_{10} D_0 \qquad \left[\text{dBi}\right]$$

*(For an isotropic source, $D_0 = 1 = 0\ \text{dBi}$; for a Hertzian dipole, $U(\theta) = U_{\max}\sin^2\theta \implies \Omega_A = \frac{8\pi}{3}\ \text{sr} \implies D_0 = \frac{4\pi}{8\pi/3} = 1.5 = 1.76\ \text{dBi}$.)*

### 15.3.7 Gain

While directivity depends solely on the directional shape of the radiation pattern (ignoring ohmic losses), **antenna gain** $G(\theta, \phi)$ accounts for internal conduction and dielectric losses by referencing radiation intensity to the **total accepted input power** $P_{\text{in}}$ at the antenna terminals:

$$G(\theta, \phi) \triangleq \frac{4\pi\,U(\theta, \phi)}{P_{\text{in}}} = e_{cd}\,D(\theta, \phi), \qquad G_0 = e_{cd}\,D_0 \qquad \left(G_{0,\text{dBi}} = 10\log_{10} G_0\right)$$

* **Relative Gain Units ($\text{dBi}$ vs. $\text{dBd}$):** Gain referenced to an isotropic radiator is expressed in $\text{dBi}$, whereas gain referenced to a lossless half-wave dipole ($D_0 = 1.64 = 2.15\ \text{dBi}$) is expressed in $\text{dBd}$, related by $G_{\text{dBi}} = G_{\text{dBd}} + 2.15\ \text{dB}$.
* **Realized Gain ($G_{\text{realized}}$):** Further includes feed-line impedance mismatch loss: $G_{\text{realized}} = (1 - |\Gamma|^2) G_0 = e_0 D_0$.

### 15.3.8 Radiation efficiency

The **radiation efficiency** $e_{cd}$ (product of conduction efficiency $e_c$ and dielectric efficiency $e_d$) is the dimensionless ratio of total power radiated into space $P_{\text{rad}}$ to net power accepted at the antenna input terminals $P_{\text{in}} = P_{\text{rad}} + P_{\text{loss}}$:

$$e_{cd} \triangleq \frac{P_{\text{rad}}}{P_{\text{in}}} = \frac{P_{\text{rad}}}{P_{\text{rad}} + P_{\text{loss}}} = \frac{R_r}{R_r + R_L} \in [0, 1]$$

### 15.3.9 Radiation resistance and loss resistance

Modeled from its feed terminals at current amplitude $I_0$, the real part of an antenna's input impedance splits into two series resistances:

1. **Radiation Resistance ($R_r$):** A fictitious equivalent resistance that would dissipate the **exact same power** as is actually radiated into space ($P_{\text{rad}} = \frac{1}{2}|I_0|^2 R_r$):
   $$R_r \triangleq \frac{2 P_{\text{rad}}}{|I_0|^2} \qquad \left[\Omega\right]$$
2. **Loss Resistance ($R_L$):** Physical ohmic and dielectric resistance representing power converted into heat inside the antenna conductors and substrate ($P_{\text{loss}} = \frac{1}{2}|I_0|^2 R_L$):
   $$R_L \triangleq \frac{2 P_{\text{loss}}}{|I_0|^2} \qquad \left[\Omega\right]$$

> [!warning] Common Pitfall
> **Why Electrically Small Antennas Have Poor Efficiency:** For a short wire antenna ($l \ll \lambda$), radiation resistance scales as $R_r \propto (l/\lambda)^2 \ll 1\ \Omega$, whereas ohmic loss resistance $R_L \propto l / \delta$ remains comparatively large—causing $e_{cd} = \frac{R_r}{R_r + R_L} \ll 1$ (most input power turns into heat rather than radiation).

### 15.3.10 Input impedance

The **antenna input impedance** $Z_A$ presented at the antenna feed terminals is complex:

$$Z_A = R_A + j X_A = (R_r + R_L) + j X_A \qquad \left[\Omega\right]$$

where $R_A = R_r + R_L$ is the total input resistance and $X_A$ is the **input reactance** representing reactive electromagnetic energy stored in the antenna's near field ($X_A > 0$ inductive, $X_A < 0$ capacitive, and $X_A = 0$ at **antenna resonance**).

### 15.3.11 Antenna efficiency

The **total antenna efficiency** $e_0$ accounts for **both** impedance mismatch reflections at the feed terminals ($e_r = 1 - |\Gamma|^2$, where $\Gamma = \frac{Z_A - Z_0}{Z_A + Z_0}$) and internal conduction/dielectric losses ($e_{cd} = e_c e_d$):

$$e_0 = e_r\,e_c\,e_d = e_r\,e_{cd} = \big(1 - |\Gamma|^2\big)\left(\frac{R_r}{R_r + R_L}\right) \in [0, 1]$$

![Figure 15.6](./assets/Figure-15.6.png)
> *Figure 15.6: Equivalent Thévenin circuit models for (a) a transmitting antenna driven by generator $(V_g, Z_g)$ showing input impedance $Z_A = (R_r + R_L) + jX_A$, and (b) a receiving antenna modeled by open-circuit induced voltage $V_{\text{oc}}$ and internal impedance $Z_A$ feeding load $Z_L$.*

### 15.3.12 Bandwidth

**Antenna bandwidth** is the range of frequencies $[f_L, f_H]$ around center frequency $f_0$ within which the antenna's impedance match (typically $\text{VSWR} \le 2.0$, i.e., $|\Gamma| \le 1/3$ or $\text{Return Loss} \ge 9.54\ \text{dB}$), gain, radiation pattern, and polarization remain within acceptable bounds:

* **Narrowband Antennas (Fractional Bandwidth, $\text{FBW}$):**
  $$\text{FBW} = \frac{f_H - f_L}{f_0} \times 100\% \approx \frac{\text{VSWR} - 1}{Q\sqrt{\text{VSWR}}} \times 100\%$$
  where $Q$ is the antenna's unloaded quality factor (by the **Chu-Harrington fundamental limit**, electrically small antennas enclosed in a sphere of radius $a$ have $Q \ge \frac{1}{(\beta a)^3} + \frac{1}{\beta a}$, fundamentally restricting their bandwidth).
* **Broadband / Frequency-Independent Antennas (Bandwidth Ratio, $B_r$):** Expressed as $B_r = f_H : f_L$ (e.g., $10 : 1$ for log-periodic or spiral antennas).

### 15.3.13 Polarization of antennas

The **polarization of an antenna** in a given direction is defined as the **polarization of the far-field wave radiated by the antenna** in that direction (Linear, Circular RHCP/LHCP, or Elliptical, characterized by Axial Ratio $\text{AR}$ and tilt angle $\tau$ as defined in Chapter 10). By reciprocity, a receiving antenna extracts maximum power when its transmit polarization matches the polarization of the incoming wave.

### 15.3.14 Polarization loss factor

When an incoming plane wave with complex unit polarization vector $\hat{\boldsymbol{\rho}}_w$ illuminates a receiving antenna whose own transmit polarization unit vector (in the direction of arrival) is $\hat{\boldsymbol{\rho}}_a$, any polarization mismatch reduces received power by the dimensionless **Polarization Loss Factor ($\text{PLF}$ / polarization efficiency)**:

$$\text{PLF} \triangleq \big|\hat{\boldsymbol{\rho}}_w \cdot \hat{\boldsymbol{\rho}}_a\big|^2 = \cos^2\psi_p \in [0, 1], \qquad \text{PLF}_{\text{dB}} = 10\log_{10}(\text{PLF}) \qquad \left[\text{dB}\right]$$

| Incoming Wave Polarization ($\hat{\boldsymbol{\rho}}_w$) | Receiving Antenna Polarization ($\hat{\boldsymbol{\rho}}_a$) | Polarization Loss Factor ($\text{PLF}$) | Loss in dB |
| :--- | :--- | :--- | :--- |
| **Linear** (aligned, $\psi_p = 0^\circ$) | **Linear** (aligned) | $1.0$ | $0\ \text{dB}$ (co-polarized match) |
| **Linear** (inclined at angle $\psi_p$) | **Linear** | $\cos^2\psi_p$ | $20\log_{10}|\cos\psi_p|\ \text{dB}$ |
| **Linear** (vertical) | **Linear** (horizontal, $\psi_p = 90^\circ$) | $0$ | $-\infty\ \text{dB}$ (complete cross-pol rejection) |
| **RHCP** | **RHCP** | $1.0$ | $0\ \text{dB}$ (co-polarized match) |
| **RHCP** | **LHCP** | $0$ | $-\infty\ \text{dB}$ (orthogonal sense) |
| **Circular** (RHCP or LHCP) | **Linear** (any orientation) | $0.5$ | **$-3.01\ \text{dB}$** (half power lost) |

![Figure 15.7](./assets/Figure-15.7.png)
> *Figure 15.7: Antenna polarization matching and Polarization Loss Factor ($\text{PLF} = |\hat{\boldsymbol{\rho}}_w \cdot \hat{\boldsymbol{\rho}}_a|^2 = \cos^2\psi_p$) showing the tilt angle $\psi_p$ between the incoming wave polarization ellipse $\hat{\boldsymbol{\rho}}_w$ and the receiving antenna polarization ellipse $\hat{\boldsymbol{\rho}}_a$.*

### 15.3.15 Antenna temperature and noise

A receiving antenna collects random thermal electromagnetic radiation from the sky, atmosphere, and warm Earth weighted by its directional gain pattern $G(\theta, \phi)$, delivering available thermal noise power $P_N = k_B T_A B$ (where $k_B = 1.38 \times 10^{-23}\ \text{J/K}$ is Boltzmann's constant and $B$ is receiver bandwidth) characterized by the equivalent **antenna noise temperature** $T_A$ [$\text{K}$]:

$$T_A = \frac{\displaystyle\oiint_{4\pi} T_B(\theta, \phi)\,G(\theta, \phi)\,d\Omega}{\displaystyle\oiint_{4\pi} G(\theta, \phi)\,d\Omega}$$

where $T_B(\theta, \phi)$ is the environmental brightness temperature distribution (e.g., cold zenith sky $\sim 10\text{--}30\ \text{K}$ at microwave vs. warm ground $\sim 290\ \text{K}$ picked up by side/back lobes).

### 15.3.16 Effective aperture and effective height

1. **Maximum Effective Aperture ($A_{em}$):** Measures how effectively a receiving antenna captures power from an incident plane wave of power density $S_{\text{inc}}$ ($\text{W/m}^2$). Under conjugate impedance matching ($Z_L = Z_A^*$) and polarization matching ($\text{PLF} = 1$), $A_{em}$ is the ratio of maximum delivered load power $P_{r,\max}$ to incident power density $S_{\text{inc}}$:
   $$A_{em} \triangleq \frac{P_{r,\max}}{S_{\text{inc}}} \qquad \left[\text{m}^2\right]$$
   For physical aperture antennas (horns, dishes) of physical area $A_{\text{phys}}$, the dimensionless **aperture efficiency** is $\varepsilon_{\text{ap}} = \dfrac{A_{em}}{A_{\text{phys}}} \in [0, 1]$ (typically $0.50\text{--}0.80$).
2. **Vector Effective Length / Effective Height ($\mathbf{h}_e$):** Relates the open-circuit voltage $V_{\text{oc}}$ induced at the receiving antenna terminals to the incident electric field vector $\mathbf{E}_{\text{inc}}$:
   $$V_{\text{oc}} = \mathbf{E}_{\text{inc}} \cdot \mathbf{h}_e(\theta, \phi) \qquad \left[\text{V}\right]$$
   Equating $P_{r,\max} = \frac{|V_{\text{oc}}|^2}{8 R_r} = \frac{|E_{\text{inc}}|^2 |h_e|^2}{8 R_r}$ to $S_{\text{inc}} A_{em} = \left(\frac{|E_{\text{inc}}|^2}{2\eta_0}\right) A_{em}$ links effective height and effective aperture:
   $$A_{em} = \frac{\eta_0 |h_e|^2}{4 R_r}$$

### 15.3.17 Front-to-back ratio

The **Front-to-Back Ratio ($\text{FBR}$)** compares radiated power in the desired forward main-beam direction $(\theta_0, \phi_0)$ to power radiated in the exact opposite rearward direction $(\theta_0 + \pi, \phi_0)$:

$$\text{FBR} \triangleq \frac{U(\theta_0, \phi_0)}{U(\theta_0 + \pi, \phi_0)}, \qquad \text{FBR}_{\text{dB}} = 10\log_{10}\left(\frac{U(\theta_0, \phi_0)}{U(\theta_0 + \pi, \phi_0)}\right) \qquad \left[\text{dB}\right]$$

### 15.3.18 Beam efficiency

The **beam efficiency ($\text{BE}$)** quantifies the fraction of total radiated power concentrated inside a specified main-beam cone of half-angle $\theta_1$ (often chosen as the first null $\text{FNBW}/2$):

$$\text{BE} \triangleq \frac{\displaystyle\int_0^{2\pi}\int_0^{\theta_1} U(\theta, \phi)\sin\theta\,d\theta\,d\phi}{\displaystyle\int_0^{2\pi}\int_0^\pi U(\theta, \phi)\sin\theta\,d\theta\,d\phi} \in [0, 1]$$

High beam efficiency ($\text{BE} > 0.90$) is vital in radiometry and radar to prevent ground clutter entering through side lobes.

---

## 15.4 Reciprocity and Link Equations

### 15.4.1 Equivalence of transmit and receive patterns

Modeling two antennas (Antenna 1 and Antenna 2) separated by large distance $R$ in a linear isotropic medium as a reciprocal two-port network ($Z_{12} = Z_{21}$):
* Driving Antenna 1 with current $I_1$ produces open-circuit voltage $V_{2,\text{oc}} = Z_{21} I_1$ at Antenna 2.
* Driving Antenna 2 with current $I_2$ produces open-circuit voltage $V_{1,\text{oc}} = Z_{12} I_2$ at Antenna 1.
* Because $Z_{12} = Z_{21}$ for every orientation $(\theta, \phi)$, the directional sensitivity pattern of an antenna in reception is **mathematically identical** to its radiation pattern in transmission: $D_{\text{rx}}(\theta, \phi) \equiv D_{\text{tx}}(\theta, \phi)$.

### 15.4.2 Relation between directivity and effective aperture

For **any** antenna in free space (derived universally via reciprocity and Planck's blackbody radiation law inside an isothermal enclosure), maximum effective aperture $A_{em}$ and maximum directivity $D_0$ are linked by the universal wavelength factor $\frac{\lambda^2}{4\pi}$:

$$A_{em} = \frac{\lambda^2}{4\pi} D_0 \qquad \Longleftrightarrow \qquad D_0 = \frac{4\pi}{\lambda^2} A_{em}$$

Including radiation efficiency $e_{cd}$ gives the **effective aperture** $A_e = e_{cd} A_{em} = \dfrac{\lambda^2}{4\pi} G_0$.
* *Example:* For a lossless Hertzian dipole ($D_0 = 1.5$), $A_{em} = \frac{\lambda^2}{4\pi}(1.5) = \frac{3\lambda^2}{8\pi} \approx 0.119\lambda^2$ (demonstrating that even an infinitely thin wire dipole captures energy from an effective electromagnetic area proportional to $\lambda^2$!).

### 15.4.3 Friis transmission equation

Consider a transmitting antenna accepting input power $P_t$ with gain $G_t(\theta_t, \phi_t)$ separated by far-field distance $R \ge 2D^2/\lambda$ from a receiving antenna of gain $G_r(\theta_r, \phi_r)$ and effective aperture $A_{er} = \frac{\lambda^2}{4\pi} G_r$:

1. At distance $R$, the isotropic power density $\frac{P_t}{4\pi R^2}$ is enhanced by $G_t$, producing incident power density:
   $$S_{\text{inc}} = \frac{P_t G_t(\theta_t, \phi_t)}{4\pi R^2} \qquad \left[\text{W/m}^2\right]$$
2. Multiplying $S_{\text{inc}}$ by the receiving antenna's effective aperture $A_{er} = \frac{\lambda^2}{4\pi} G_r(\theta_r, \phi_r)$ (assuming matched impedances and matched polarizations) yields the **Friis Transmission Equation**:

$$\frac{P_r}{P_t} = G_t(\theta_t, \phi_t)\,G_r(\theta_r, \phi_r)\left(\frac{\lambda}{4\pi R}\right)^2 = \frac{A_{et}\,A_{er}}{R^2 \lambda^2}$$

where $\text{FSPL} \triangleq \left(\dfrac{4\pi R}{\lambda}\right)^2 = \left(\dfrac{4\pi R f}{c_0}\right)^2$ is the **Free-Space Path Loss** ($\text{FSPL}_{\text{dB}} = 20\log_{10}(R) + 20\log_{10}(f) - 147.55\ \text{dB}$ for $R$ in $\text{m}$, $f$ in $\text{Hz}$).

### 15.4.4 Radar range equation

In a **radar system**, a transmitter of power $P_t$ and gain $G_t$ illuminates a target at range $R$. The target intercepts incident power $P_{\text{intercepted}} = \sigma\,S_{\text{inc}} = \sigma \frac{P_t G_t}{4\pi R^2}$—where $\sigma$ [$\text{m}^2$] is the target's **Radar Cross Section (RCS)**—and reradiates it isotropically back over distance $R$ toward a receiving antenna of effective aperture $A_{er} = \frac{\lambda^2}{4\pi} G_r$:

$$P_r = \left(\frac{P_t G_t}{4\pi R^2}\right)\left(\frac{\sigma}{4\pi R^2}\right)\left(\frac{\lambda^2 G_r}{4\pi}\right) = \frac{P_t\,G_t\,G_r\,\lambda^2\,\sigma}{(4\pi)^3 R^4}$$

Solving for the **maximum detectable radar range** $R_{\max}$ corresponding to minimum detectable receiver sensitivity $P_{r,\min}$:

$$R_{\max} = \left[\frac{P_t\,G_t\,G_r\,\lambda^2\,\sigma}{(4\pi)^3 P_{r,\min}}\right]^{1/4}$$

*(For a monostatic radar sharing one antenna, $G_t = G_r = G$. Notice the steep $1/R^4$ two-way spreading loss: doubling radar range requires $16\times$ ($+12\ \text{dB}$) more transmit power!)*

### 15.4.5 Link budget with polarization and mismatch

Incorporating impedance reflection mismatches at both transmitter ($\Gamma_t$) and receiver ($\Gamma_r$) along with the Polarization Loss Factor ($\text{PLF} = |\hat{\boldsymbol{\rho}}_t \cdot \hat{\boldsymbol{\rho}}_r|^2$) and atmospheric/cable loss factor $L_{\text{sys}} \ge 1$ yields the **generalized Friis link budget equation**:

$$\frac{P_r}{P_t} = \big(1 - |\Gamma_t|^2\big)\big(1 - |\Gamma_r|^2\big)\,G_t(\theta_t, \phi_t)\,G_r(\theta_r, \phi_r)\left(\frac{\lambda}{4\pi R}\right)^2 \frac{\big|\hat{\boldsymbol{\rho}}_t \cdot \hat{\boldsymbol{\rho}}_r\big|^2}{L_{\text{sys}}}$$

In decibel link-budget form:

$$P_{r,\text{dBm}} = P_{t,\text{dBm}} + G_{t,\text{dBi}} + G_{r,\text{dBi}} - \text{FSPL}_{\text{dB}} - L_{\text{mismatch,dB}} - L_{\text{pol,dB}} - L_{\text{sys,dB}}$$

![Figure 15.8](./assets/Figure-15.8.png)
> *Figure 15.8: Wireless link geometries illustrating (a) the one-way Friis transmission link ($P_t, G_t \to R \to G_r, P_r$) with $1/R^2$ spherical spreading, and (b) the two-way monostatic radar range link ($P_t, G \to R \to \text{target RCS } \sigma \to R \to G, P_r$) with $1/R^4$ two-way attenuation.*

---

## 15.5 Radiation Integrals

To compute the far-field radiation pattern of **any arbitrary wire, surface, or aperture antenna**, we integrate the retarded vector potentials over the known source current distribution.

### 15.5.1 Vector potential for electric currents

For a time-harmonic electric current distribution $\mathbf{J}_s(\mathbf{r}')$ (or surface current $\mathbf{J}_{ss}$, or line current $I_s\,d\mathbf{l}'$) radiating in homogeneous medium $(\varepsilon, \mu)$ with wavenumber $\beta = \omega\sqrt{\mu\varepsilon}$, the **magnetic vector potential** $\mathbf{A}_s(\mathbf{r})$ is:

$$\mathbf{A}_s(\mathbf{r}) = \frac{\mu}{4\pi} \iiint_{v'} \mathbf{J}_s(\mathbf{r}')\frac{e^{-j\beta|\mathbf{r} - \mathbf{r}'|}}{|\mathbf{r} - \mathbf{r}'|}\,dv'$$

### 15.5.2 Vector potential for magnetic currents

By **electromagnetic duality** (Chapter 9), aperture antennas (slots, horns, reflectors) are modeled via Love's equivalence principle using both electric currents $\mathbf{J}_s = \mathbf{a}_n \times \mathbf{H}_s$ and fictitious **equivalent magnetic currents** $\mathbf{M}_s = -\mathbf{a}_n \times \mathbf{E}_s$, which generate a dual **electric vector potential** $\mathbf{F}_s(\mathbf{r})$:

$$\mathbf{F}_s(\mathbf{r}) = \frac{\varepsilon}{4\pi} \iiint_{v'} \mathbf{M}_s(\mathbf{r}')\frac{e^{-j\beta|\mathbf{r} - \mathbf{r}'|}}{|\mathbf{r} - \mathbf{r}'|}\,dv'$$

By linear superposition, total fields are $\mathbf{E}_s = \mathbf{E}_A + \mathbf{E}_F$ and $\mathbf{H}_s = \mathbf{H}_A + \mathbf{H}_F$, where:

$$\mathbf{E}_A = -j\omega\mathbf{A}_s - \frac{j}{\omega\mu\varepsilon}\nabla(\nabla \cdot \mathbf{A}_s), \quad \mathbf{H}_A = \frac{1}{\mu}\nabla \times \mathbf{A}_s, \qquad \mathbf{H}_F = -j\omega\mathbf{F}_s - \frac{j}{\omega\mu\varepsilon}\nabla(\nabla \cdot \mathbf{F}_s), \quad \mathbf{E}_F = -\frac{1}{\varepsilon}\nabla \times \mathbf{F}_s$$

### 15.5.3 Far-field approximations

When the observation point $P(r, \theta, \phi)$ lies in the **Fraunhofer far-field region** ($r \gg r'$ for all source points $\mathbf{r}'$ inside the antenna), rays from $\mathbf{r}'$ and from the origin $O$ to $P$ are nearly parallel:

$$|\mathbf{r} - \mathbf{r}'| = \sqrt{r^2 - 2 r r'\cos\psi + r'^2} \approx r - r'\cos\psi = r - \mathbf{r}' \cdot \mathbf{a}_r$$

where $\psi$ is the angle between $\mathbf{r}'$ and radial unit vector $\mathbf{a}_r = \sin\theta\cos\phi\,\mathbf{a}_x + \sin\theta\sin\phi\,\mathbf{a}_y + \cos\theta\,\mathbf{a}_z$:

1. **Amplitude Denominator Approximation:** Since $r \gg r'$, small changes in distance have negligible effect on amplitude:
   $$\frac{1}{|\mathbf{r} - \mathbf{r}'|} \approx \frac{1}{r}$$
2. **Phase Numerator Approximation:** Because $\beta = 2\pi/\lambda$ can be large, retaining the first-order path difference $r'\cos\psi = \mathbf{r}' \cdot \mathbf{a}_r$ inside the phase exponent is **mandatory**:
   $$e^{-j\beta|\mathbf{r} - \mathbf{r}'|} \approx e^{-j\beta r}\,e^{+j\beta(\mathbf{r}' \cdot \mathbf{a}_r)}$$

Substituting both approximations factors the radial $r$-dependence cleanly outside the source integral:

$$\mathbf{A}_s(\mathbf{r}) \approx \frac{\mu e^{-j\beta r}}{4\pi r}\,\mathbf{N}(\theta, \phi), \qquad \mathbf{F}_s(\mathbf{r}) \approx \frac{\varepsilon e^{-j\beta r}}{4\pi r}\,\mathbf{L}(\theta, \phi)$$

where $\mathbf{N}(\theta, \phi)$ and $\mathbf{L}(\theta, \phi)$ are the **radiation vectors** (3D spatial Fourier transforms of the source currents evaluated at wavevector $\mathbf{k} = \beta\mathbf{a}_r$):

$$\mathbf{N}(\theta, \phi) \triangleq \iiint_{v'} \mathbf{J}_s(\mathbf{r}')\,e^{+j\beta(\mathbf{r}' \cdot \mathbf{a}_r)}\,dv', \qquad \mathbf{L}(\theta, \phi) \triangleq \iiint_{v'} \mathbf{M}_s(\mathbf{r}')\,e^{+j\beta(\mathbf{r}' \cdot \mathbf{a}_r)}\,dv'$$

![Figure 15.9](./assets/Figure-15.9.png)
> *Figure 15.9: Far-field parallel-ray geometry for radiation integrals showing source element at $\mathbf{r}'$, distant observation point $P$ at $\mathbf{r}$ ($r \gg r'$), radial unit vector $\mathbf{a}_r$, and path-length difference $\Delta r = \mathbf{r}' \cdot \mathbf{a}_r = r'\cos\psi$.*

### 15.5.4 Radiation pattern from current distributions

Evaluating $\mathbf{E}_s = \mathbf{E}_A + \mathbf{E}_F$ and $\mathbf{H}_s = \mathbf{H}_A + \mathbf{H}_F$ in spherical coordinates and retaining **only the radiating $1/r$ terms** (discarding $1/r^2$ and $1/r^3$ terms) yields the universal **4-step far-field antenna analysis equations**:

1. **Radial Components Vanish ($E_{rs} \approx 0$, $H_{rs} \approx 0$):** Far-field waves are locally TEM.
2. **Transverse Far-Field Electric & Magnetic Components:**
   $$\begin{aligned}
   E_{\theta s} &\approx -\frac{j\beta e^{-j\beta r}}{4\pi r}\big(\eta N_\theta + L_\phi\big), & E_{\phi s} &\approx \frac{j\beta e^{-j\beta r}}{4\pi r}\big(-\eta N_\phi + L_\theta\big) \\[6pt]
   H_{\theta s} &\approx -\frac{E_{\phi s}}{\eta} = \frac{j\beta e^{-j\beta r}}{4\pi r}\left(N_\phi - \frac{L_\theta}{\eta}\right), & H_{\phi s} &\approx \frac{E_{\theta s}}{\eta} = -\frac{j\beta e^{-j\beta r}}{4\pi r}\left(N_\theta + \frac{L_\phi}{\eta}\right)
   \end{aligned}$$
3. **Far-Field Time-Average Power Density & Radiation Intensity:**
   $$S_{\text{avg}}(r, \theta, \phi) = \frac{1}{2\eta}\Big(|E_{\theta s}|^2 + |E_{\phi s}|^2\Big), \qquad U(\theta, \phi) = r^2 S_{\text{avg}} = \frac{\beta^2}{32\pi^2 \eta}\Big(|\eta N_\theta + L_\phi|^2 + |-\eta N_\phi + L_\theta|^2\Big)$$

> [!important] Key Fact
> **Universal 4-Step Antenna Recipe:** Given *any* current distribution $\mathbf{J}_s(\mathbf{r}')$ and $\mathbf{M}_s(\mathbf{r}')$:
> 1. Compute the radiation vectors $\mathbf{N}(\theta, \phi)$ and $\mathbf{L}(\theta, \phi)$ via the spatial Fourier phase integral $e^{+j\beta \mathbf{r}'\cdot\mathbf{a}_r}$.
> 2. Project $\mathbf{N}$ and $\mathbf{L}$ onto spherical unit vectors $\mathbf{a}_\theta$ and $\mathbf{a}_\phi$.
> 3. Substitute into $E_{\theta s}$ and $E_{\phi s}$ above.
> 4. Integrate $U(\theta, \phi)$ over $4\pi\ \text{sr}$ to find $P_{\text{rad}}$, $R_r$, and directivity $D_0$—we will apply this exact recipe to every wire, array, and aperture antenna in Chapters 16–18!

---

[[INDEX|← Syllabus]] | [[14-Optical-Fibers-and-Microwave-Devices|← Previous]] | [[16-Wire-Antennas|Next →]]