---
subject: "Electromagnetics and Antenna Theory"
topic: 18
status: figures-pending
tags:
  - ec
  - electromagnetics
---

[[INDEX|← Syllabus]] | [[17-Antenna-Arrays|← Previous]] | [[19-Radio-Wave-Propagation|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 18. Aperture, Microstrip, and Special Antennas

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Aperture Microstrip and Special Antennas))
    Aperture Antennas
      Huygens and Field Equivalence Principles
      Rectangular and Circular Aperture Patterns
      Aperture Efficiency
    Horn Reflector and Lens Antennas
      E-Plane H-Plane Pyramidal and Conical Horns
      Corner and Parabolic Reflectors Prime-Focus Cassegrain Offset
      Dielectric Zoned and Luneburg Lenses
    Slot and Microstrip Patch Antennas
      Slot Antennas Babinets Principle and Waveguide Slot Arrays
      Patch Transmission-Line and Cavity Models
      Patch Feeding Fringing Bandwidth and Circular Polarization
    Special Antennas and Measurements
      Dielectric Resonator PIFA Fractal Mobile Satellite and UWB
      Pattern Gain Impedance Ranges and Near-Field Measurements
```

---

## 18.1 Aperture Antenna Fundamentals

At microwave, millimeter-wave, and optical frequencies, radiating structures transition from thin conductive wires to **aperture antennas**—openings in metallic waveguides, flared horns, reflectors, slots, and lenses across which continuous tangential electric and magnetic fields radiate into unbounded space.

### 18.1.1 Huygens principle

**Huygens's Principle (1678)** states that every point on a primary advancing wavefront acts as a secondary point source emitting spherical wavelets; the envelope tangent to all secondary wavelets at a later instant determines the new position of the wavefront.

In electromagnetics, Augustus Love and Sergei Schelkunoff placed Huygens's geometric construction on a rigorous Maxwellian foundation via the **Field Equivalence Principle**.

### 18.1.2 Field equivalence principle

Consider an actual radiating source enclosed within an imaginary closed mathematical surface $S$ (the **Huygens surface**), producing fields $(\mathbf{E}_1, \mathbf{H}_1)$ inside $S$ and $(\mathbf{E}, \mathbf{H})$ outside $S$:

1. **Love's Equivalence Principle:** Remove all physical sources inside $S$, set the interior fields to null ($\mathbf{E}_1 = \mathbf{0}$, $\mathbf{H}_1 = \mathbf{0}$), and place fictitious **equivalent electric surface current density** $\mathbf{J}_s$ and **equivalent magnetic surface current density** $\mathbf{M}_s$ on $S$ to satisfy the tangential field jump conditions:
   $$\mathbf{J}_s = \mathbf{a}_n \times \mathbf{H}_a, \qquad \mathbf{M}_s = -\mathbf{a}_n \times \mathbf{E}_a$$
   where $\mathbf{a}_n$ is the outward unit normal pointing into the external radiation region and $(\mathbf{E}_a, \mathbf{H}_a)$ are the true tangential aperture fields on $S$. By the Uniqueness Theorem, $(\mathbf{J}_s, \mathbf{M}_s)$ radiate the **exact true fields** $(\mathbf{E}, \mathbf{H})$ everywhere outside $S$ while producing **zero field** inside $S$.
2. **PEC-Backed Half-Space Equivalent (Aperture in an Infinite Ground Plane):**
   Because the interior region is field-free, we can fill the entire interior (or infinite half-space $z < 0$ behind an aperture $S_a$ in the $z = 0$ plane) with a **Perfect Electric Conductor (PEC)**. On the PEC surface, the electric current $\mathbf{J}_s$ is short-circuited ($\mathbf{J}_s \to \mathbf{0}$), while image theory **doubles** the equivalent magnetic surface current over the aperture $S_a$ ($\mathbf{a}_n = \mathbf{a}_z$):
   $$\mathbf{J}_s = \mathbf{0}, \qquad \mathbf{M}_s = -2(\mathbf{a}_z \times \mathbf{E}_a) \qquad (\text{for } z > 0)$$

![Figure 18.1](./assets/Figure-18.1.png)
> *Figure 18.1: Field Equivalence Principle for an aperture $S_a$ in the $z = 0$ plane: (a) original aperture tangential fields $(\mathbf{E}_a, \mathbf{H}_a)$, (b) Love's free-space equivalent with both $\mathbf{J}_s = \mathbf{a}_z \times \mathbf{H}_a$ and $\mathbf{M}_s = -\mathbf{a}_z \times \mathbf{E}_a$, and (c) PEC-backed ground-plane equivalent with $\mathbf{J}_s = \mathbf{0}$ and doubled magnetic current $\mathbf{M}_s = -2(\mathbf{a}_z \times \mathbf{E}_a)$.*

### 18.1.3 Radiation from an aperture

Using the PEC-backed equivalent $\mathbf{M}_s = -2(\mathbf{a}_z \times \mathbf{E}_a)$ over aperture $S_a$ in the $z = 0$ plane, the far-field electric radiation vector $\mathbf{L}(\theta, \phi)$ is the **2D spatial Fourier transform** of the aperture electric field $\mathbf{E}_a(x', y')$:

$$\mathbf{L}(\theta, \phi) = \iint_{S_a} \mathbf{M}_s(x', y')\,e^{+j\beta(x'\sin\theta\cos\phi + y'\sin\theta\sin\phi)}\,dx'\,dy'$$

Substituting $L_\theta$ and $L_\phi$ (with $\mathbf{N} = \mathbf{0}$) into the far-field equations of Chapter 15 gives the radiated electric field in $z > 0$ ($0 \le \theta \le \pi/2$):

$$E_{\theta s}(r, \theta, \phi) = -\frac{j\beta e^{-j\beta r}}{4\pi r} L_\phi, \qquad E_{\phi s}(r, \theta, \phi) = +\frac{j\beta e^{-j\beta r}}{4\pi r} L_\theta$$

For an $x$-polarized aperture field $\mathbf{E}_a(x', y') = E_x(x', y')\,\mathbf{a}_x$ ($\mathbf{M}_s = -2 E_x\,\mathbf{a}_y$), projecting $\mathbf{a}_y$ onto spherical unit vectors yields:

$$E_{\theta s} = \frac{j\beta e^{-j\beta r}}{2\pi r}\cos\phi\,f(\theta, \phi), \qquad E_{\phi s} = -\frac{j\beta e^{-j\beta r}}{2\pi r}\cos\theta\sin\phi\,f(\theta, \phi)$$

where $f(\theta, \phi) \triangleq \iint_{S_a} E_x(x', y')\,e^{+j\beta(x'\sin\theta\cos\phi + y'\sin\theta\sin\phi)}\,dx'\,dy'$ is the scalar aperture Fourier transform.

### 18.1.4 Rectangular and circular aperture patterns

1. **Uniformly Illuminated Rectangular Aperture ($a \times b$ in $xy$-plane, $E_x(x', y') = E_0$ for $|x'| \le a/2, |y'| \le b/2$):**
   Evaluating the separable 2D Fourier transform gives:
   $$f(\theta, \phi) = E_0 a b \left[\frac{\sin\left(\dfrac{\beta a}{2}\sin\theta\cos\phi\right)}{\dfrac{\beta a}{2}\sin\theta\cos\phi}\right]\left[\frac{\sin\left(\dfrac{\beta b}{2}\sin\theta\sin\phi\right)}{\dfrac{\beta b}{2}\sin\theta\sin\phi}\right] = E_0 a b\,\operatorname{sinc}(u)\,\operatorname{sinc}(v)$$
   where $u = \frac{a}{\lambda}\sin\theta\cos\phi$ and $v = \frac{b}{\lambda}\sin\theta\sin\phi$.
   * **E-Plane ($\phi = 0^\circ$, along $a$):** $\text{HPBW}_E \approx 0.886\dfrac{\lambda}{a}\ \text{rad} = 50.8^\circ\dfrac{\lambda}{a}$; $\quad \text{FNBW}_E \approx 2\dfrac{\lambda}{a}\ \text{rad} = 114.6^\circ\dfrac{\lambda}{a}$.
   * **H-Plane ($\phi = 90^\circ$, along $b$):** $\text{HPBW}_H \approx 0.886\dfrac{\lambda}{b}\ \text{rad} = 50.8^\circ\dfrac{\lambda}{b}$; $\quad \text{FNBW}_H \approx 2\dfrac{\lambda}{b}\ \text{rad} = 114.6^\circ\dfrac{\lambda}{b}$.
   * **First Side-Lobe Level:** $-13.26\ \text{dB}$ (from $\operatorname{sinc}$ first side-lobe peak $2/(3\pi) \approx 0.2122$).
2. **Uniformly Illuminated Circular Aperture (radius $a$, diameter $D = 2a$, $E_x(\rho', \phi') = E_0$ for $\rho' \le a$):**
   Integrating in polar coordinates using $\int_0^{2\pi} e^{j x\cos\alpha}\,d\alpha = 2\pi J_0(x)$ and $\int_0^u x J_0(x)\,dx = u J_1(u)$ yields the **Airy disk pattern**:
   $$f(\theta) = E_0 (\pi a^2)\left[\frac{2 J_1(\beta a\sin\theta)}{\beta a\sin\theta}\right]$$
   where $J_1(x)$ is the Bessel function of the first kind of order $1$.
   * **Beamwidths:** $\text{HPBW} \approx 1.02\dfrac{\lambda}{D}\ \text{rad} = 58.4^\circ\dfrac{\lambda}{D}$; $\quad \text{FNBW} \approx 2.44\dfrac{\lambda}{D}\ \text{rad} = 139.8^\circ\dfrac{\lambda}{D}$ (from first zero of $J_1(x)$ at $x = 3.8317$).
   * **First Side-Lobe Level:** $-17.57\ \text{dB}$ (lower side lobes than rectangular due to natural circular width tapering).

### 18.1.5 Aperture efficiency

For an aperture of physical area $A_{\text{phys}}$ radiating into half-space with uniform amplitude and uniform phase ($E_a = E_0 = \text{const}$), total radiated power is $P_{\text{rad}} = \frac{|E_0|^2}{2\eta_0} A_{\text{phys}}$ and peak radiation intensity is $U_{\max} = \frac{|E_0|^2 A_{\text{phys}}^2}{2\eta_0 \lambda^2}$, achieving the **theoretical upper-bound directivity**:

$$D_{\max,\text{uniform}} = \frac{4\pi U_{\max}}{P_{\text{rad}}} = \frac{4\pi A_{\text{phys}}}{\lambda^2}$$

In practical apertures, non-uniform amplitude illumination (taper) and quadratic phase errors reduce directivity to $D_0 = \varepsilon_{\text{ap}} \frac{4\pi A_{\text{phys}}}{\lambda^2}$, where the **aperture efficiency** $\varepsilon_{\text{ap}} \in [0, 1]$ is:

$$\varepsilon_{\text{ap}} \triangleq \frac{A_{em}}{A_{\text{phys}}} = \frac{D_0}{4\pi A_{\text{phys}} / \lambda^2} = \frac{\left|\displaystyle\iint_{S_a} \mathbf{E}_a\,dS'\right|^2}{A_{\text{phys}}\displaystyle\iint_{S_a} |\mathbf{E}_a|^2\,dS'}$$

*(For example, a rectangular waveguide aperture carrying the dominant $\text{TE}_{10}$ cosine taper $E_y(x') = E_0\cos(\pi x'/a)$ has $\varepsilon_{\text{ap}} = \dfrac{8}{\pi^2} \approx 0.8106 = 81.1\%$.)*

![Figure 18.2](./assets/Figure-18.2.png)
> *Figure 18.2: Normalized far-field radiation patterns of uniformly illuminated apertures comparing (a) a rectangular aperture of width $a$ ($\text{HPBW} = 50.8^\circ \lambda/a$, $-13.26\ \text{dB}$ first side lobe) and (b) a circular aperture of diameter $D = 2a$ ($\text{HPBW} = 58.4^\circ \lambda/D$, $-17.57\ \text{dB}$ Airy first side lobe).*

---

## 18.2 Horn Antennas

An open-ended rectangular or circular waveguide radiates poorly because its small aperture ($a \sim \lambda/2$) produces a broad beam and an abrupt impedance discontinuity between $Z_{\text{TE}}$ and $\eta_0$. Flaring the waveguide walls gradually into a **horn antenna** provides a smooth impedance transition ($\text{VSWR} < 1.2$), enlarges the radiating aperture $A_{\text{phys}}$, and concentrates radiation into a high-gain beam ($10\text{--}25\ \text{dBi}$).

### 18.2.1 E-plane, H-plane, and pyramidal horns

1. **E-Plane Sectoral Horn:** Flares a rectangular waveguide ($a \times b$) **only in the vertical E-plane** (widening narrow dimension $b \to B$ over axial flare length $R_1$ while keeping broad dimension $a$ constant).
2. **H-Plane Sectoral Horn:** Flares a rectangular waveguide **only in the horizontal H-plane** (widening broad dimension $a \to A$ over axial flare length $R_2$ while keeping height $b$ constant).
3. **Pyramidal Horn:** Flares the rectangular waveguide simultaneously in **both E- and H-planes** to final aperture dimensions $A \times B$ (the standard gain-calibration antenna across $1\text{--}100\ \text{GHz}$).

### 18.2.2 Conical horn

A **conical horn** flares a circular waveguide carrying the dominant $\text{TE}_{11}$ mode into a circular cone of aperture diameter $d_m$ and axial slant length $L$. Adding concentric quarter-wave circumferential corrugations inside the cone wall forms a **corrugated (scalar) horn** supporting the hybrid $\text{HE}_{11}$ mode, which exhibits axially symmetric E- and H-plane beamwidths, ultra-low cross-polarization ($< -35\ \text{dB}$), and suppressed side lobes—making it the premier feed for satellite reflector antennas.

### 18.2.3 Gain and beamwidth of horns

Because a spherical wave originating at the horn apex arrives at the outer edges of the flat aperture $A \times B$ slightly later than at the center, the aperture field acquires a **quadratic phase error** governed by maximum path-length deviations $\delta_E \approx \frac{B^2}{8 R_1}$ (E-plane) and $\delta_H \approx \frac{A^2}{8 R_2}$ (H-plane):

1. **Pyramidal Horn Directivity / Gain ($G_0 \approx D_0$ for high-conductivity metal):**
   $$G_0 = \varepsilon_{\text{ap}}\frac{4\pi A B}{\lambda^2} \approx 0.51\frac{4\pi A B}{\lambda^2} \approx \frac{6.4\,A B}{\lambda^2} \qquad \left(G_{0,\text{dBi}} = 10\log_{10}\!\left(\frac{4\pi \varepsilon_{\text{ap}} A B}{\lambda^2}\right)\right)$$
   *(where $\varepsilon_{\text{ap}} \approx 0.51$ for an optimum-gain pyramidal horn).*
2. **Conical Horn Gain:**
   $$G_0 = \varepsilon_{\text{ap}}\left(\frac{\pi d_m}{\lambda}\right)^2 \approx 0.52\left(\frac{\pi d_m}{\lambda}\right)^2 \qquad (\text{for optimum conical horn})$$
3. **Half-Power Beamwidths (Optimum Pyramidal Horn):**
   $$\text{HPBW}_E \approx \frac{54^\circ}{B / \lambda}, \qquad \text{HPBW}_H \approx \frac{78^\circ}{A / \lambda}$$

### 18.2.4 Optimum horn design

Increasing aperture dimensions $(A, B)$ for a fixed flare length $(R_1, R_2)$ initially increases gain due to larger area, but eventually excessive quadratic phase error ($\delta_E, \delta_H$) causes phase cancellation across the aperture and gain drops! Setting the derivatives $\partial G_0 / \partial A = 0$ and $\partial G_0 / \partial B = 0$ defines the **optimum-gain horn conditions**:

* **E-Plane Optimum Quadratic Phase Error:** $\delta_E = \dfrac{B^2}{8 R_1} = \dfrac{\lambda}{4} \implies B_{\text{opt}} = \sqrt{2\lambda R_1}$ ($90^\circ$ edge phase lag).
* **H-Plane Optimum Quadratic Phase Error:** $\delta_H = \dfrac{A^2}{8 R_2} = \dfrac{3\lambda}{8} \implies A_{\text{opt}} = \sqrt{3\lambda R_2}$ ($135^\circ$ edge phase lag; wider tolerance due to cosine H-plane taper).
* **Conical Horn Optimum Condition:** $\delta_C = \dfrac{d_m^2}{8 L} = \dfrac{3\lambda}{8} \implies d_{m,\text{opt}} = \sqrt{3\lambda L}$.

### 18.2.5 Horn as a feed

In parabolic reflector dishes and lens antennas, a pyramidal or corrugated conical horn is placed at the focal point to illuminate the reflector with a controlled **edge taper** (typically $-10\ \text{dB}$ to $-12\ \text{dB}$ at the reflector rim), balancing high illumination efficiency against low spillover loss.

![Figure 18.3](./assets/Figure-18.3.png)
> *Figure 18.3: Metallic horn antenna geometries: (a) E-plane sectoral horn, (b) H-plane sectoral horn, (c) pyramidal horn with aperture dimensions $(A, B)$ and axial lengths $(R_1, R_2)$, and (d) conical horn fed by circular waveguide.*

---

## 18.3 Reflector Antennas

To achieve ultra-high gains ($30\text{--}70\ \text{dBi}$) and pencil beamwidths ($< 1^\circ$) required for deep-space communications, satellite earth stations, and long-range radar, an electrically large metallic **reflector** ($D \gg \lambda$) collimates spherical radiation from a compact feed horn into a planar wavefront.

### 18.3.1 Plane and corner reflectors

1. **Infinite / Large Plane Reflector:** Placing a driven dipole at spacing $s$ in front of a flat conducting sheet creates a single out-of-phase image at $-s$, increasing forward gain by up to $+6\ \text{dB}$ ($4\times$ power) when $s = \lambda/4$.
2. **Corner Reflector:** Joins two flat conducting sheets intersecting at an **included angle** $\alpha = \frac{180^\circ}{n}$ ($n = 1, 2, 3, \dots$; most commonly $\alpha = 90^\circ$ or $60^\circ$) with a driven dipole placed on the bisector at spacing $s$ from the apex:
   * For $\alpha = 90^\circ$ ($n = 2$), **method of images** produces **three image dipoles** ($2n - 1 = 3$: two out-of-phase adjacent images and one in-phase diagonal image), yielding unidirectional forward gain of $10\text{--}14\ \text{dBi}$ (widely used in UHF TV and base-station links).

### 18.3.2 Parabolic reflector geometry

A **paraboloid of revolution** of aperture diameter $D$ and focal length $F$ is defined in polar coordinates $(r', \psi)$ centered at the **focal point** $F$ by:

$$r'(\psi) = \frac{2 F}{1 + \cos\psi} = F\sec^2\left(\frac{\psi}{2}\right)$$

where $\psi \in [0, \psi_0]$ is the angle measured from the reflector axis toward the rim, and the **subtended half-angle** $\psi_0$ is related to the **focal-length-to-diameter ratio ($F/D$)** by:

$$\tan\left(\frac{\psi_0}{2}\right) = \frac{D}{4 F} \qquad \Longleftrightarrow \qquad \frac{F}{D} = \frac{1}{4}\cot\left(\frac{\psi_0}{2}\right)$$

* **Equal Path-Length Collimation Property:** For *every* ray emitted from focal point $F$, the total distance from $F$ to the reflector surface ($r'$) and then parallel to the axis to the aperture plane ($r'\cos\psi$) is strictly constant:
  $$r' + r'\cos\psi = r'(1 + \cos\psi) = 2F = \text{constant}$$
  Consequently, a spherical wave radiating from $F$ reflects into a **uniform-phase plane wave** across the entire aperture plane!

### 18.3.3 Prime-focus and Cassegrain feeds

1. **Prime-Focus (Front-Fed) Parabolic Reflector:** Places the feed horn directly at the primary focal point $F$ facing the dish. Simple and low-cost, but requires a long lossy waveguide/coax run from behind the dish to the front feed and suffers from feed/strut aperture blockage.
2. **Cassegrain Dual-Reflector System:** Places the feed horn at the vertex of the main **parabolic primary reflector** ($F_1$) and mounts a small **convex hyperbolic subreflector** between the vertex and $F_1$, whose two foci coincide with the main parabola's focus $F_1$ and the feed horn's phase center $F_2$:
   * **Advantages:** Keeps heavy low-noise receivers (LNAs) and high-power transmitters directly behind the main dish (short waveguide runs, low noise temperature), increases effective focal length $F_{\text{eff}} = m F$ (where $m = \frac{e + 1}{e - 1}$ is magnification and $e > 1$ is hyperbola eccentricity), and reduces rear spillover toward warm ground!

### 18.3.4 Gain, beamwidth, and aperture efficiency

For a circular parabolic reflector of physical diameter $D$ ($A_{\text{phys}} = \frac{\pi D^2}{4}$) and overall **aperture efficiency** $\varepsilon_{\text{ap}}$ (typically $0.55\text{--}0.75$):

$$G_0 = \varepsilon_{\text{ap}}\left(\frac{\pi D}{\lambda}\right)^2, \qquad \text{HPBW} \approx 65^\circ\frac{\lambda}{D}\text{ to }70^\circ\frac{\lambda}{D}, \qquad \text{FNBW} \approx 140^\circ\frac{\lambda}{D}\text{ to }160^\circ\frac{\lambda}{D}$$

### 18.3.5 Spillover and blockage

Total reflector aperture efficiency $\varepsilon_{\text{ap}} = \varepsilon_t\,\varepsilon_s\,\varepsilon_b\,\varepsilon_x\,\varepsilon_r$ is governed by a fundamental design trade-off between **illumination taper efficiency ($\varepsilon_t$)** and **spillover efficiency ($\varepsilon_s$)**:

1. **Spillover Loss ($1 - \varepsilon_s$):** Radiation from the feed horn directed outside the subtended rim angle $\psi > \psi_0$ misses the dish completely, wasting power and picking up $290\ \text{K}$ thermal ground noise.
2. **Taper Loss ($1 - \varepsilon_t$):** Focusing the feed pattern tightly inside $\psi_0$ reduces spillover, but under-illuminates the outer edges of the dish (reducing effective area). Optimal overall efficiency ($\varepsilon_t \varepsilon_s \approx 0.81$) occurs when the feed pattern drops by **$-10\ \text{dB}$ to $-11\ \text{dB}$ at the dish rim** ($\psi = \psi_0$).
3. **Aperture Blockage ($1 - \varepsilon_b$):** A central feed horn or Cassegrain subreflector plus support struts cast an electromagnetic shadow over the center of the main dish, lowering gain and raising side-lobe levels.

### 18.3.6 Offset reflectors

An **offset parabolic reflector** uses an asymmetric off-axis section of a parent paraboloid illuminated by a tilted feed horn positioned completely **outside the collimated aperture beam**. Eliminating feed and strut blockage raises aperture efficiency to $70\%\text{--}80\%$ and lowers side lobes below $-25\ \text{dB}$ (universal in home DBS/VSAT satellite dishes).

![Figure 18.4](./assets/Figure-18.4.png)
> *Figure 18.4: Reflector antenna geometries: (a) corner reflector with included angle $\alpha = 90^\circ$ showing three image dipoles, (b) prime-focus parabolic reflector converting spherical wavefronts from focal point $F$ into a collimated plane wave, and (c) dual-reflector Cassegrain system with hyperbolic subreflector and offset reflector avoiding aperture blockage.*

---

## 18.4 Lens Antennas

Like optical lenses, microwave **lens antennas** collimate spherical waves from a feed horn into a planar wavefront by **refraction** through a shaped dielectric (or artificial metal-plate) medium, eliminating feed blockage because the feed sits behind the lens.

### 18.4.1 Dielectric lens antenna

Consider a plano-convex dielectric lens of refractive index $n = \sqrt{\varepsilon_r} > 1$ with focal point $F$ at distance $F$ behind the curved inner surface $r(\theta)$ and a flat outer exit aperture:

* **Equal Optical Path-Length Condition:** Equating the electrical phase delay along an off-axis ray at angle $\theta$ (traveling $r(\theta)$ in air and $d(\theta)$ inside the lens) to the central axial ray ($F$ in air and $t_0$ in lens) gives $r(\theta) + n\big[F + t_0 - r(\theta)\cos\theta\big] = F + n t_0$, which solves to the polar equation of a **hyperbola**:
  $$r(\theta) = \frac{(n - 1)F}{n\cos\theta - 1}$$
  *(Because $n > 1$, the lens is thicker at the center than at the edges; conversely, an artificial waveguide-plate lens with $n_{\text{eff}} < 1$ is concave and thinner at the center.)*

### 18.4.2 Zoning of lenses

For large apertures ($D \gg \lambda$) at millimeter wavelengths, a solid hyperbolic dielectric lens becomes thick, heavy, and lossy. **Zoning (stepping)** removes concentric annular dielectric steps of thickness $\Delta t = \dfrac{\lambda_0}{n - 1}$ wherever the internal phase delay exceeds $2\pi$ ($360^\circ$), reducing lens weight and dielectric attenuation dramatically while preserving coherent phase collimation at design frequency $f_0$ (at the expense of narrower bandwidth).

### 18.4.3 Luneburg lens (overview)

A **Luneburg lens** is a spherically symmetric graded-index dielectric sphere of radius $R$ whose refractive index decreases radially from $n(0) = \sqrt{2}$ at the center to $n(R) = 1$ at the outer surface according to:

$$n(r) = \sqrt{2 - \left(\frac{r}{R}\right)^2}, \qquad 0 \le r \le R$$

Every incoming plane wave from **any direction** is focused without spherical aberration onto a point on the diametrically opposite surface of the sphere—enabling inertia-free $360^\circ$ multi-beam scanning simply by switching feed horns around the sphere's perimeter!

![Figure 18.5](./assets/Figure-18.5.png)
> *Figure 18.5: Microwave dielectric lens antennas: (a) hyperbolic plano-convex collimating dielectric lens ($n > 1$) equalizing optical path lengths from focal point $F$, (b) stepped/zoned dielectric lens reducing thickness and weight, and (c) spherically symmetric graded-index Luneburg lens focusing incoming plane waves from any angle onto the opposite surface.*

---

## 18.5 Slot Antennas

### 18.5.1 Slot in a ground plane

Cutting a narrow rectangular **slot** of length $l \approx \lambda/2$ and width $w \ll \lambda$ into an infinite flat conducting sheet and exciting the slot across its center edges with voltage source $V_0$ forces electric field $\mathbf{E}_{\text{slot}}$ across the narrow slot width while RF surface currents circulate around the slot perimeter, radiating efficiently into both half-spaces.

### 18.5.2 Babinet's principle

Henry Booker (1946) extended optical **Babinet's principle** to vector electromagnetic fields, establishing exact duality between a **slot antenna** cut in an infinite thin PEC sheet and its **complementary flat strip dipole** of the exact same dimensions $(l, w)$:

1. **Field & Pattern Duality:** The radiated electric and magnetic fields of the slot and complementary dipole interchange roles ($\mathbf{E}_{\text{slot}} \leftrightarrow \mathbf{H}_{\text{dipole}}$, $\mathbf{H}_{\text{slot}} \leftrightarrow -\mathbf{E}_{\text{dipole}}$). Thus, a vertical $\lambda/2$ slot has the **exact same doughnut radiation pattern** ($D_0 = 1.64 = 2.15\ \text{dBi}$) as a vertical $\lambda/2$ dipole, **but with orthogonal (horizontal) polarization**!
2. **Booker's Impedance Relation:** The input impedance of the slot $Z_{\text{slot}}$ and the input impedance of its complementary strip dipole $Z_{\text{dipole}}$ are related by:
   $$Z_{\text{slot}}\,Z_{\text{dipole}} = \frac{\eta_0^2}{4} \approx \frac{(376.73)^2}{4} \approx 35,481\ \Omega^2$$
   For a resonant half-wave slot ($Z_{\text{dipole}} \approx 73.13 + j42.5\ \Omega$), $Z_{\text{slot}} = \dfrac{\eta_0^2}{4(73.13 + j42.5)} \approx 363 - j211\ \Omega$ (capacitive; trimming $l \approx 0.475\lambda$ gives pure resistance $R_{\text{slot}} \approx \frac{(120\pi)^2}{4 \times 73} \approx 485\ \Omega$).

### 18.5.3 Waveguide slot arrays

In airborne radar and naval antennas, flush-mounted **slotted waveguide arrays** cut narrow $\lambda/2$ slots directly into the walls of a rectangular waveguide (carrying $\text{TE}_{10}$):
* As derived in Chapter 13, a longitudinal slot exactly on the broad-wall centerline $x = a/2$ interrupts no wall currents and does **not** radiate.
* Displacing a longitudinal broad-wall slot laterally by offset $x_0$ from $x = a/2$ interrupts transverse wall currents $J_{sx} \propto \sin(\pi x_0 / a)$, exciting a normalized shunt conductance $g(x_0) \propto \sin^2(\pi x_0 / a)$!
* Spacing adjacent slots by $\lambda_g / 2$ along the guide and **alternating their lateral offsets** ($\pm x_0$ on opposite sides of $x = a/2$) introduces an extra $180^\circ$ spatial phase reversal that cancels the $\lambda_g / 2$ ($180^\circ$) waveguide phase shift—exciting all slots **in phase** to form a high-gain broadside array!

![Figure 18.6](./assets/Figure-18.6.png)
> *Figure 18.6: Slot antennas and Babinet's principle: (a) narrow half-wave slot cut in a large ground plane complementary to a half-wave flat strip dipole ($Z_{\text{slot}} Z_{\text{dipole}} = \eta_0^2 / 4$), and (b) longitudinal broad-wall shunt slots offset by $x_0$ from the centerline $x = a/2$ in a rectangular waveguide slot array.*

---

## 18.6 Microstrip Patch Antennas

**Microstrip patch antennas** are low-profile, lightweight, conformable printed antennas fabricated via standard PCB photolithography—ubiquitous in smartphones, GPS receivers, aircraft skins, and 5G phased arrays.

### 18.6.1 Structure and radiation mechanism

A rectangular microstrip patch consists of a thin metallic radiating patch of length $L$ and width $W$ etched on top of a grounded dielectric substrate of thickness $h \ll \lambda_0$ (typically $0.003\lambda_0 \le h \le 0.05\lambda_0$) and relative permittivity $\varepsilon_r$ ($2.2 \le \varepsilon_r \le 12$):
* **Radiation Mechanism:** Because $L \approx \lambda_g / 2$, the patch acts as an open-ended resonant transmission-line cavity with voltage antinodes of opposite polarity at the two radiating edges ($x = 0$ and $x = L$). The vertical fringing electric fields at $x = 0$ and $x = L$ point in opposite vertical directions ($\pm\mathbf{a}_z$), so their vertical components cancel broadside while their **horizontal components (**$+\mathbf{a}_x$**) add constructively in phase**, radiating a broadside linearly polarized beam ($D_0 \approx 5\text{--}8\ \text{dBi}$, $\text{HPBW} \approx 65^\circ\text{--}85^\circ$)!

![Figure 18.7](./assets/Figure-18.7.png)
> *Figure 18.7: Microstrip patch antenna structure and radiation mechanism: rectangular conducting patch ($L \times W$) over a grounded dielectric substrate ($h, \varepsilon_r$) showing fringing electric fields at the two radiating slots ($\Delta L$ extensions) that add in phase broadside.*

### 18.6.2 Rectangular patch: transmission-line model

The **transmission-line model** represents the rectangular patch as a low-impedance microstrip line of width $W$ and length $L$ terminated at both ends ($x = 0$ and $x = L$) by two parallel radiating slots of admittance $Y_s = G_s + j B_s$:

1. **Slot Conductance ($G_s$) & Susceptance ($B_s$):** For $W \ll \lambda_0$, $G_s \approx \frac{1}{90}\left(\frac{W}{\lambda_0}\right)^2$; for wide patches ($W \gg \lambda_0$), $G_s \approx \frac{W}{120\lambda_0}$.
2. **Resonant Input Resistance:** Because the two slots are separated by $\lambda_g / 2$ (a half-wave impedance repeater), at resonance ($B_s$ canceled by opposite slot) the input resistance at the patch edge ($x = 0$) is:
   $$R_{\text{in}}(x = 0) = \frac{1}{2(G_s \pm G_{12})} \approx 150\text{--}300\ \Omega$$
   where $G_{12}$ is the mutual conductance between the two radiating slots.

### 18.6.3 Cavity model

The **cavity model** treats the region between the patch and ground plane as a thin dielectric-loaded resonant cavity bounded by **electric walls (PEC)** on top and bottom ($z = 0, h$) and **four magnetic walls (PMC, $H_t = 0$)** around the four vertical perimeter edges:
* Expanding the interior field into $\text{TM}_{mn0}^z$ modes ($E_z(x, y) = E_0 \cos\left(\frac{m\pi x}{L}\right)\cos\left(\frac{n\pi y}{W}\right)$) yields the resonant frequencies:
  $$f_{r,mn0} = \frac{c_0}{2\sqrt{\varepsilon_r}}\sqrt{\left(\frac{m}{L}\right)^2 + \left(\frac{n}{W}\right)^2}$$
  For $L > W > h$, the dominant radiating mode is $\text{TM}_{100}^z$ ($m = 1, n = 0$).

### 18.6.4 Feeding techniques: probe, microstrip line, aperture, proximity

| Feeding Method | Physical Construction & Contact Type | Impedance Matching & Bandwidth | Fabrication & Spurious Radiation | 
| ----- | ----- | ----- | ----- | 
| **1. Coaxial Probe Feed** | Coax center pin passes through substrate and solders directly to patch at offset $x_0$ (contacting) | Move feed point $x_0$ inward from edge ($R_{\text{in}}(x_0) = R_{\text{edge}}\cos^2(\pi x_0 / L)$); narrow BW ($2\%\text{--}5\%$) | Simple single-layer; probe inductance limits thick-substrate matching | 
| **2. Inset Microstrip Line Feed** | Coplanar microstrip trace recessed by inset depth $y_0$ into the patch edge (contacting) | Inset depth $y_0$ sets $R_{\text{in}}(y_0) = R_{\text{edge}}\cos^2(\pi y_0 / L)$ to $50\ \Omega$; narrow BW ($2\%\text{--}5\%$) | Easiest single-layer planar etching; slight feed-line radiation | 
| **3. Aperture-Coupled Feed** | Bottom feed line couples through a non-resonant slot in the shared ground plane to top patch (non-contacting) | Independent optimization of thin high-$\varepsilon_r$ feed substrate & thick low-$\varepsilon_r$ patch substrate ($10\%\text{--}20\%$ BW) | **Zero feed radiation** on antenna side; requires two-layer alignment | 
| **4. Proximity-Coupled Feed** | Open-ended microstrip feed line sandwiched between two dielectric layers beneath the patch (non-contacting) | Capacitive coupling tunes out inductance; wide bandwidth (up to $13\%\text{--}20\%$) | Low spurious radiation; requires two-layer substrate bonding | 

![Figure 18.8](./assets/Figure-18.8.png)
> *Figure 18.8: Standard microstrip patch feeding techniques: (a) coaxial probe feed, (b) inset-fed microstrip transmission line, (c) aperture-coupled feed through a ground-plane slot, and (d) proximity-coupled electromagnetic feed.*

### 18.6.5 Resonant frequency and fringing

Because electric field lines bulge outward beyond the physical edges of the patch (**fringing effect**), the patch behaves electrically longer than its physical length $L$ by an extension $\Delta L$ at **each** end ($L_{\text{eff}} = L + 2\Delta L$). Using Hammerstad's empirical formulas:

$$\varepsilon_{\text{eff}} = \frac{\varepsilon_r + 1}{2} + \frac{\varepsilon_r - 1}{2}\left(1 + \frac{12 h}{W}\right)^{-1/2}, \qquad \frac{\Delta L}{h} = 0.412\frac{(\varepsilon_{\text{eff}} + 0.3)\left(\dfrac{W}{h} + 0.264\right)}{(\varepsilon_{\text{eff}} - 0.258)\left(\dfrac{W}{h} + 0.8\right)}$$

The **design equations** for patch width $W$ (chosen for optimal radiation efficiency) and physical length $L$ at target frequency $f_r$ are:

$$W = \frac{c_0}{2 f_r}\sqrt{\frac{2}{\varepsilon_r + 1}}, \qquad L = \frac{c_0}{2 f_r \sqrt{\varepsilon_{\text{eff}}}} - 2\Delta L$$

### 18.6.6 Bandwidth and efficiency

Standard thin-substrate microstrip patches suffer from **narrow fractional bandwidth** ($\text{FBW} \approx 1\%\text{--}5\%$), governed directly by substrate thickness $h / \lambda_0$ and substrate dielectric constant $\varepsilon_r$:

$$\text{FBW} \propto \frac{h}{\lambda_0}\left(\frac{\varepsilon_r - 1}{\varepsilon_r^2}\right) \qquad (\text{increases with thicker } h \text{ and lower } \varepsilon_r)$$

> [!warning] Common Pitfall
> **Surface-Wave Excitation on Thick High-Permittivity Substrates:** Increasing substrate thickness $h$ or $\varepsilon_r$ beyond $h / \lambda_0 \gtrsim 0.05$ launches trapped **$\text{TM}_0$ surface waves** inside the substrate that diffract off finite PCB edges, distorting radiation patterns and lowering radiation efficiency $e_{cd}$. Foam/air substrates ($\varepsilon_r \approx 1.05$), U-slots, or stacked parasitic patches are used instead to achieve $> 20\%$ bandwidth.

### 18.6.7 Circular patch and polarization control

1. **Circular Microstrip Patch (Radius $a$):** Operating in the dominant $\text{TM}_{110}^z$ mode ($p'_{11} = 1.8412$), the resonant frequency using effective radius $a_{\text{eff}}$ (accounting for fringing) is:
   $$f_{r,110} = \frac{1.8412\,c_0}{2\pi a_{\text{eff}} \sqrt{\varepsilon_r}}, \qquad a_{\text{eff}} = a\sqrt{1 + \frac{2h}{\pi a \varepsilon_r}\left[\ln\!\left(\frac{\pi a}{2h}\right) + 1.7726\right]}$$
2. **Circular Polarization (CP) Control:**
   * **Dual-Orthogonal Feed:** Excite two orthogonal feed points ($0^\circ$ and $90^\circ$ angular positions) with equal amplitudes and a $\pm 90^\circ$ quadrature hybrid coupler.
   * **Single-Feed Perturbation:** Introduce a slight asymmetry—such as **chamfered (truncated) opposite corners**, a diagonal slot, or slightly unequal rectangle sides ($L \ne W$)—and place a single feed along the diagonal to split the degenerate mode into two orthogonal modes equal in amplitude and $90^\circ$ out of phase!

![Figure 18.9](./assets/Figure-18.9.png)
> *Figure 18.9: Circular microstrip patch antenna of radius $a$ operating in the dominant $\text{TM}_{110}$ mode, showing single-feed versus dual-orthogonal-feed / truncated-corner perturbation methods for Circular Polarization (CP) generation.*

### 18.6.8 Patch arrays

Individual patches ($G_0 \approx 6\text{--}7\ \text{dBi}$) are readily arrayed on a single PCB substrate using coplanar **corporate** or **series** microstrip feed networks to synthesize planar high-gain arrays ($15\text{--}30\ \text{dBi}$) for radar, satellite terminals, and 5G millimeter-wave panels.

---

## 18.7 Special Antennas

### 18.7.1 Dielectric resonator antennas

A **Dielectric Resonator Antenna (DRA)** replaces the metallic patch with an unshielded block (cylinder, hemisphere, or rectangle) of **high-permittivity, low-loss ceramic dielectric** ($\varepsilon_r \approx 10\text{--}100$, $\tan\delta < 10^{-4}$) mounted on a ground plane and excited by a probe, slot, or microstrip line:
* **Advantages:** Because a DRA contains **no metallic conductors** (other than the ground plane), it suffers **zero conductor skin-effect loss**—achieving $> 95\%$ radiation efficiency even at millimeter-wave and terahertz frequencies ($30\text{--}300\ \text{GHz}$) alongside wide bandwidth ($10\%\text{--}30\%$).

### 18.7.2 Printed and planar inverted-F antennas

Derived by bending a $\lambda/4$ monopole parallel to the ground plane (**Inverted-L Antenna, ILA**) and adding a **grounding shorting pin/strap** near the feed point to tune out capacitive reactance without external matching components, the **Planar Inverted-F Antenna (PIFA)** resonates at a compact quarter-wavelength footprint ($L + W \approx \lambda_g / 4$), exhibits low Specific Absorption Rate (SAR) toward the user's head, and serves as the standard internal antenna in smartphones and IoT transceivers.

### 18.7.3 Fractal and reconfigurable antennas (overview)

1. **Fractal Antennas:** Apply iterative **self-similar** space-filling geometries—such as the **Sierpinski gasket**, **Koch snowflake**, or **Minkowski loop**—to pack long electrical current paths into compact physical footprints (**miniaturization**) and produce **multi-band / wideband** resonances across harmonically or logarithmically spaced cellular/Wi-Fi bands.
2. **Reconfigurable Antennas:** Integrate electronic switches (**RF PIN diodes, RF MEMS, varactor diodes, or photoconductive switches**) into the radiating structure or feed network to dynamically reconfigure **operating frequency**, **radiation pattern** (beam steering), or **polarization** (LP $\leftrightarrow$ RHCP $\leftrightarrow$ LHCP) in real time.

### 18.7.4 Antennas for mobile and satellite communication

* **Mobile Handset & Base-Station Antennas:** Handsets employ compact multi-band PIFAs, folded monopoles, and metal-rim slot antennas supporting $4\times 4$ / $8\times 8$ sub-$6\ \text{GHz}$ MIMO alongside millimeter-wave phased-array modules; cellular base stations employ dual-slant ($\pm 45^\circ$) cross-polarized dipole/patch arrays with remote electrical downtilt (RET).
* **Satellite Communication Antennas:** Circularly polarized **quadrifilar helices**, **patch arrays**, and **phased-array flat panels** eliminate Faraday-rotation polarization loss on LEO/MEO/GEO links, while large Cassegrain/offset parabolic dishes serve ground gateways.

### 18.7.5 Ultra-wideband antennas

**Ultra-Wideband (UWB)** systems ($3.1\text{--}10.6\ \text{GHz}$ FCC band, fractional bandwidth $> 20\%$ or $> 500\ \text{MHz}$) transmit nanosecond-scale impulses requiring antennas with **constant input match** ($\text{VSWR} < 2$), **constant gain**, and **linear phase (constant group delay)** across multi-octave bands—including **bow-tie dipoles**, **planar elliptical/circular disc monopoles**, **Vivaldi exponentially tapered-slot antennas**, and **TEM horns**.

![Figure 18.10](./assets/Figure-18.10.png)
> *Figure 18.10: Special compact and ultra-wideband antennas: (a) cylindrical/rectangular Dielectric Resonator Antenna (DRA), (b) Planar Inverted-F Antenna (PIFA) with shorting pin and feed pin, (c) Sierpinski gasket fractal multiband monopole, and (d) planar elliptical / Vivaldi tapered-slot UWB antenna.*

---

## 18.8 Antenna Measurements

### 18.8.1 Radiation pattern measurement

To measure an **Antenna Under Test (AUT)** accurately, the AUT is mounted on a precision azimuth-over-elevation **positioner** separated from a stationary source antenna by at least the **Fraunhofer far-field distance** $R \ge \frac{2D^2}{\lambda}$. By reciprocity, the AUT is typically operated in **receive mode** while rotating through $(\theta, \phi)$, recording amplitude and phase cuts in the principal **E-plane**, **H-plane**, and **cross-polarization** planes.

### 18.8.2 Gain measurement: comparison and absolute methods

1. **Gain-Transfer (Gain-Comparison) Method:**
   * Measures received power $P_{\text{ref}}$ using a calibrated **Standard Gain Horn (SGH)** of known gain $G_{\text{ref}}$ ($\text{dBi}$), then replaces the SGH at the exact same position with the AUT and records received power $P_{\text{AUT}}$:
     $$G_{\text{AUT,dBi}} = G_{\text{ref,dBi}} + 10\log_{10}\!\left(\frac{P_{\text{AUT}}}{P_{\text{ref}}}\right)$$
2. **Absolute Two-Antenna & Three-Antenna Methods (Friis Formula):**
   * **Two-Antenna Method (Identical Antennas, $G_t = G_r = G$):** Inverting the Friis transmission equation $P_r / P_t = G^2 \left(\frac{\lambda}{4\pi R}\right)^2$ directly yields absolute gain without needing a pre-calibrated reference horn:
     $$G_{\text{dBi}} = \frac{1}{2}\left[20\log_{10}\!\left(\frac{4\pi R}{\lambda}\right) + 10\log_{10}\!\left(\frac{P_r}{P_t}\right)\right]$$
   * **Three-Antenna Method (Three Arbitrary Distinct Antennas $1, 2, 3$):** Measuring pairwise link ratios $(P_r/P_t)_{12}$, $(P_r/P_t)_{13}$, and $(P_r/P_t)_{23}$ at known distance $R$ provides three linear equations in three unknowns $(G_{1,\text{dBi}}, G_{2,\text{dBi}}, G_{3,\text{dBi}})$, solving uniquely for all three absolute gains!

### 18.8.3 Impedance and VSWR measurement

A **Vector Network Analyzer (VNA)** calibrated to the antenna's reference plane (via Open-Short-Load calibration) measures the complex reflection coefficient $S_{11}(f) = \Gamma(f)$ across frequency, directly yielding:

$$Z_A(f) = Z_0\frac{1 + S_{11}(f)}{1 - S_{11}(f)}, \qquad \text{VSWR}(f) = \frac{1 + |S_{11}(f)|}{1 - |S_{11}(f)|}, \qquad \text{Return Loss} = -20\log_{10}|S_{11}(f)|\ \text{dB}$$

### 18.8.4 Antenna ranges and anechoic chambers

1. **Outdoor Open-Area Ranges:**
   * **Free-Space / Elevated Range:** Both antennas mounted high on towers above absorbing/diffracting fences to minimize ground reflections.
   * **Ground-Reflection Range:** Deliberately uses constructive interference between the direct ray and a single specular ground bounce over a smooth flat ground plane to produce a uniform vertical illumination zone for broad-beam VHF/UHF antennas.
2. **Indoor Microwave Anechoic Chambers:**
   * Shielded metallic rooms whose walls, ceiling, and floor are lined with **carbon-loaded polyurethane pyramidal RF absorbers** (typically $0.3\text{--}2\ \text{m}$ tall, $> 40\text{--}60\ \text{dB}$ reflectivity suppression) to eliminate multipath reflections and external EMI in an all-weather controlled environment.
   * **Tapered Anechoic Chamber:** Shaped like a giant pyramidal horn tapering from the source end to a large rectangular test zone, forcing grazing wall reflections to add smoothly with the direct ray down to VHF/UHF frequencies.
3. **Compact Antenna Test Range (CATR):**
   * Uses a large precision **parabolic (or dual-shaped) collimating reflector** with serrated/rolled edges inside an indoor chamber to convert the spherical wave from a feed horn into a **locally planar wavefront ("quiet zone")** within just a few meters—enabling full far-field testing of electrically huge satellite and radar antennas ($2D^2/\lambda \sim \text{kilometers}$) indoors!

### 18.8.5 Near-field measurements

When an antenna is too large or fragile to move to a far-field range, a precision robotic scanner measures the **complex tangential electric field (amplitude and phase)** over a **planar**, **cylindrical**, or **spherical** surface located just a few wavelengths ($3\lambda\text{--}10\lambda$) in front of the AUT. Applying a **2D Fast Fourier Transform (FFT) / modal expansion** mathematically transforms the near-field data into the exact **far-field radiation pattern, gain, and polarization** with probe-pattern compensation!

![Figure 18.11](./assets/Figure-18.11.png)
> *Figure 18.11: Antenna measurement systems: (a) tapered microwave anechoic chamber lined with pyramidal RF absorbers for far-field pattern and three-antenna gain testing, (b) Compact Antenna Test Range (CATR) using a parabolic reflector to synthesize a quiet plane-wave zone indoors, and (c) planar near-field scanning scanner.*

---

[[INDEX|← Syllabus]] | [[17-Antenna-Arrays|← Previous]] | [[19-Radio-Wave-Propagation|Next →]]