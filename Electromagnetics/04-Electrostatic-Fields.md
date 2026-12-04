---
subject: "Electromagnetics and Antenna Theory"
topic: 4
status: figures-pending
tags:
  - ec
  - electromagnetics
---

[[INDEX|← Syllabus]] | [[03-Vector-Calculus|← Previous]] | [[05-Electric-Fields-in-Material-Space|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 4. Electrostatic Fields

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Electrostatic Fields))
    Coulombs Law and Field Intensity
      Coulombs Law of Force
      Permittivity of Free Space
      Electric Field Intensity E
      Superposition Principle
    Continuous Charge Distributions
      Line Surface Volume Charge Densities
      Infinite and Finite Line Charges
      Infinite Sheet Ring and Disk of Charge
    Electric Flux Density and Gauss Law
      Electric Flux Density D and Flux Lines
      Gauss Law Integral and Point Forms
      Symmetrical Charge Applications
      Maxwells First Equation
    Electric Potential
      Work Potential Difference and Absolute Potential
      Conservative Nature and Relation E equals minus grad V
      Maxwells Second Equation
    Electric Dipole and Energy Density
      Dipole Moment Potential and Field
      Flux Lines and Equipotential Surfaces
      Quadrupole Overview
      Electrostatic Energy and Energy Density
```

---

## 4.1 Coulomb's Law and Field Intensity

**Electrostatics** is the study of electric fields produced by **stationary** (time-invariant) electric charge distributions ($\partial / \partial t = 0$, zero macroscopic current). In vacuum or free space, every electrostatic phenomenon derives from two experimental foundations: **Coulomb's inverse-square force law** and the **principle of linear superposition**.

### 4.1.1 Coulomb's law of force

Coulomb's experimental law states that the electrostatic force $\mathbf{F}_{12}$ exerted by a stationary point charge $Q_1$ located at source position $\mathbf{r}_1$ on a second stationary point charge $Q_2$ located at field position $\mathbf{r}_2$ is:
1. Directly proportional to the product of the two charges $Q_1 Q_2$.
2. Inversely proportional to the square of the separation distance $R_{12} = |\mathbf{r}_2 - \mathbf{r}_1|$.
3. Directed along the line joining the two charges—**repulsive** when $Q_1$ and $Q_2$ share the same sign ($Q_1 Q_2 > 0$) and **attractive** when they have opposite signs ($Q_1 Q_2 < 0$).

In SI units (force in newtons $\text{N}$, charge in coulombs $\text{C}$, distance in meters $\text{m}$):

$$\mathbf{F}_{12} = \frac{Q_1 Q_2}{4\pi\varepsilon_0 R_{12}^2}\,\mathbf{a}_{12} = \frac{Q_1 Q_2 (\mathbf{r}_2 - \mathbf{r}_1)}{4\pi\varepsilon_0 |\mathbf{r}_2 - \mathbf{r}_1|^3}$$

where $\mathbf{a}_{12} = \dfrac{\mathbf{r}_2 - \mathbf{r}_1}{|\mathbf{r}_2 - \mathbf{r}_1|}$ is the unit vector pointing **from source charge $Q_1$ toward target charge $Q_2$**. By Newton's third law, $\mathbf{F}_{21} = -\mathbf{F}_{12}$.

![Figure 4.1](./assets/Figure-4.1.png)
> *Figure 4.1: Vector geometry of Coulomb's law showing source point charge $Q_1$ at $\mathbf{r}_1$, test point charge $Q_2$ at $\mathbf{r}_2$, displacement vector $\mathbf{R}_{12} = \mathbf{r}_2 - \mathbf{r}_1$, unit vector $\mathbf{a}_{12}$, and repulsive/attractive force directions.*

### 4.1.2 Permittivity of free space

The proportionality constant $\varepsilon_0$ is the **permittivity of free space (vacuum)**, characterizing the capability of vacuum to permit electric field lines:

$$\varepsilon_0 \approx 8.854 \times 10^{-12}\ \text{F/m} \approx \frac{10^{-9}}{36\pi}\ \text{F/m}, \qquad \frac{1}{4\pi\varepsilon_0} \approx 8.988 \times 10^9 \approx 9 \times 10^9\ \text{m/F}$$

In a linear, isotropic, homogeneous dielectric medium of relative permittivity $\varepsilon_r$, $\varepsilon_0$ is replaced by $\varepsilon = \varepsilon_0 \varepsilon_r$.

### 4.1.3 Electric field intensity

To separate the source property from the probe charge, the **electric field intensity** $\mathbf{E}(\mathbf{r})$ at a field point $\mathbf{r}$ is defined as the electrostatic force per unit positive test charge $q_t$ in the limit $q_t \to 0$ (so the test charge does not disturb the source charges):

$$\mathbf{E}(\mathbf{r}) \triangleq \lim_{q_t \to 0} \frac{\mathbf{F}}{q_t} \qquad \left[\text{N/C} = \text{V/m}\right]$$

For a single point charge $Q$ located at $\mathbf{r}'$, the electric field intensity at observation point $\mathbf{r}$ is:

$$\mathbf{E}(\mathbf{r}) = \frac{Q}{4\pi\varepsilon_0 R^2}\,\mathbf{a}_R = \frac{Q(\mathbf{r} - \mathbf{r}')}{4\pi\varepsilon_0 |\mathbf{r} - \mathbf{r}'|^3}$$

where $\mathbf{R} = \mathbf{r} - \mathbf{r}'$ points from the source charge to the observation point.

### 4.1.4 Superposition for point charges

Because Maxwell's equations in free space are linear, the total electric field $\mathbf{E}(\mathbf{r})$ due to $N$ discrete point charges $Q_1, Q_2, \dots, Q_N$ located at $\mathbf{r}_1, \mathbf{r}_2, \dots, \mathbf{r}_N$ is the **vector sum** of the individual fields produced by each charge acting alone:

$$\mathbf{E}(\mathbf{r}) = \sum_{k=1}^{N} \mathbf{E}_k(\mathbf{r}) = \frac{1}{4\pi\varepsilon_0} \sum_{k=1}^{N} \frac{Q_k(\mathbf{r} - \mathbf{r}_k)}{|\mathbf{r} - \mathbf{r}_k|^3}$$

---


![Figure 4.11](./assets/Figure-4.11.png)
> *Figure 4.11: Beginner Coulomb's Law vector geometry ($\mathbf{R}_{12} = \mathbf{r}_2 - \mathbf{r}_1$) showing repulsive force for like charges ($q_1 q_2 > 0$) versus attractive force for opposite charges ($q_1 q_2 < 0$).*

## 4.2 Electric Fields Due to Continuous Charge Distributions

At macroscopic scales, huge numbers of elementary charges are modeled as smooth continuous distributions rather than discrete points.

### 4.2.1 Line, surface, and volume charge densities

| Charge Distribution | Charge Density Symbol & SI Unit | Differential Charge Element $dQ$ | Total Charge $Q$ | Electric Field Integral $\mathbf{E}(\mathbf{r})$ |
| :--- | :--- | :--- | :--- | :--- |
| **Line Charge** (filament $L$) | Line charge density $\rho_L$ ($\text{C/m}$) | $dQ = \rho_L(\mathbf{r}')\,dl'$ | $Q = \int_L \rho_L\,dl'$ | $\mathbf{E}(\mathbf{r}) = \dfrac{1}{4\pi\varepsilon_0}\displaystyle\int_L \dfrac{\rho_L(\mathbf{r}')(\mathbf{r} - \mathbf{r}')}{|\mathbf{r} - \mathbf{r}'|^3}\,dl'$ |
| **Surface Charge** (sheet $S$) | Surface charge density $\rho_S$ ($\text{C/m}^2$) | $dQ = \rho_S(\mathbf{r}')\,dS'$ | $Q = \iint_S \rho_S\,dS'$ | $\mathbf{E}(\mathbf{r}) = \dfrac{1}{4\pi\varepsilon_0}\displaystyle\iint_S \dfrac{\rho_S(\mathbf{r}')(\mathbf{r} - \mathbf{r}')}{|\mathbf{r} - \mathbf{r}'|^3}\,dS'$ |
| **Volume Charge** (region $v$) | Volume charge density $\rho_v$ ($\text{C/m}^3$) | $dQ = \rho_v(\mathbf{r}')\,dv'$ | $Q = \iiint_v \rho_v\,dv'$ | $\mathbf{E}(\mathbf{r}) = \dfrac{1}{4\pi\varepsilon_0}\displaystyle\iiint_v \dfrac{\rho_v(\mathbf{r}')(\mathbf{r} - \mathbf{r}')}{|\mathbf{r} - \mathbf{r}'|^3}\,dv'$ |

![Figure 4.2](./assets/Figure-4.2.png)
> *Figure 4.2: Continuous charge distributions—(a) line charge $\rho_L\,dl'$, (b) surface charge $\rho_S\,dS'$, and (c) volume charge $\rho_v\,dv'$—showing differential source element at $\mathbf{r}'$, observation point at $\mathbf{r}$, displacement vector $\mathbf{R} = \mathbf{r} - \mathbf{r}'$, and differential field $d\mathbf{E}$.*

### 4.2.2 Field of an infinite line charge

Consider an infinitely long straight line charge with uniform density $\rho_L$ lying along the $z$-axis ($-\infty < z' < \infty$), observed at cylindrical point $P(\rho, \phi, z)$:
1. A differential charge $dQ = \rho_L\,dz'$ at $(0, 0, z')$ has displacement vector $\mathbf{R} = \rho\,\mathbf{a}_\rho + (z - z')\,\mathbf{a}_z$ and distance $R = \sqrt{\rho^2 + (z - z')^2}$.
2. By symmetry, for every element at $z' > z$ producing a $-\mathbf{a}_z$ component, a mirror element at $2z - z'$ produces an equal $+\mathbf{a}_z$ component, so the axial $z$-components cancel identically.
3. Integrating the radial component over $-\infty < z' < \infty$ using the substitution $z - z' = \rho\tan\alpha$ ($dz' = -\rho\sec^2\alpha\,d\alpha$, $\alpha \in (-\pi/2, \pi/2)$):
   $$\mathbf{E} = \frac{\rho_L}{4\pi\varepsilon_0} \int_{-\infty}^{\infty} \frac{\rho\,\mathbf{a}_\rho}{\big[\rho^2 + (z - z')^2\big]^{3/2}}\,dz' = \frac{\rho_L}{4\pi\varepsilon_0\rho} \int_{-\pi/2}^{\pi/2} \cos\alpha\,d\alpha\,\mathbf{a}_\rho = \frac{\rho_L}{2\pi\varepsilon_0\rho}\,\mathbf{a}_\rho$$

### 4.2.3 Field of an infinite sheet of charge

Consider an infinite planar sheet in the $z = 0$ plane carrying uniform surface charge density $\rho_S$:
1. Divide the sheet into concentric differential rings of radius $\rho'$, width $d\rho'$, area $dS' = 2\pi\rho'\,d\rho'$, and charge $dQ = \rho_S(2\pi\rho'\,d\rho')$.
2. For an observation point at height $z$ on the $z$-axis, every ring contributes an axial field $d\mathbf{E} = \dfrac{\rho_S(2\pi\rho'\,d\rho')z}{4\pi\varepsilon_0(\rho'^2 + z^2)^{3/2}}\,\mathbf{a}_z$ (horizontal components cancel by azimuthal symmetry).
3. Integrating from $\rho' = 0$ to $\rho' \to \infty$:
   $$\mathbf{E} = \frac{\rho_S z}{2\varepsilon_0} \int_0^\infty \frac{\rho'\,d\rho'}{(\rho'^2 + z^2)^{3/2}}\,\mathbf{a}_z = \frac{\rho_S z}{2\varepsilon_0}\left[-\frac{1}{\sqrt{\rho'^2 + z^2}}\right]_0^\infty \mathbf{a}_z = \frac{\rho_S}{2\varepsilon_0}\,\mathbf{a}_n$$
   where $\mathbf{a}_n = \pm\mathbf{a}_z$ points **normally away** from the sheet on both sides ($z > 0$ and $z < 0$). Notice that $\mathbf{E}$ is **completely independent of distance $|z|$** from the infinite sheet!

### 4.2.4 Field of a ring and a disk of charge

1. **Uniformly Charged Circular Ring (radius $a$ in $xy$-plane, line density $\rho_L$, total charge $Q = 2\pi a\rho_L$):**
   At axial point $(0, 0, z)$, radial components from opposite arc elements cancel, while all axial components add constructively with $\cos\theta = z/\sqrt{a^2 + z^2}$:
   $$\mathbf{E}(0, 0, z) = \int_0^{2\pi} \frac{(\rho_L a\,d\phi')z}{4\pi\varepsilon_0(a^2 + z^2)^{3/2}}\,\mathbf{a}_z = \frac{\rho_L a z}{2\varepsilon_0(a^2 + z^2)^{3/2}}\,\mathbf{a}_z = \frac{Q z}{4\pi\varepsilon_0(a^2 + z^2)^{3/2}}\,\mathbf{a}_z$$
2. **Uniformly Charged Circular Disk (radius $a$ in $xy$-plane, surface density $\rho_S$):**
   Treating the disk as concentric rings of radius $\rho' \in [0, a]$ with $\rho_L\,dl' \to \rho_S(2\pi\rho'\,d\rho')$:
   $$\mathbf{E}(0, 0, z) = \frac{\rho_S z}{2\varepsilon_0} \int_0^a \frac{\rho'\,d\rho'}{(\rho'^2 + z^2)^{3/2}}\,\mathbf{a}_z = \frac{\rho_S}{2\varepsilon_0}\left(\operatorname{sgn}(z) - \frac{z}{\sqrt{a^2 + z^2}}\right)\mathbf{a}_z$$
   *(Taking $a \to \infty$ recovers the infinite sheet field $\frac{\rho_S}{2\varepsilon_0}\operatorname{sgn}(z)\mathbf{a}_z$, while taking $z \gg a$ recovers the point-charge field $\frac{Q}{4\pi\varepsilon_0 z^2}\mathbf{a}_z$.)*

### 4.2.5 Field of a finite line charge

For a uniform line charge $\rho_L$ extending along the $z$-axis from $z_1$ to $z_2$, observed at $P(\rho, \phi, z)$ where the lower and upper ends subtend elevation angles $\alpha_1$ and $\alpha_2$ relative to the perpendicular from $P$ to the $z$-axis ($\tan\alpha = (z' - z)/\rho$):

$$\mathbf{E} = \frac{\rho_L}{4\pi\varepsilon_0\rho}\Big[(\sin\alpha_2 - \sin\alpha_1)\,\mathbf{a}_\rho + (\cos\alpha_2 - \cos\alpha_1)\,\mathbf{a}_z\Big]$$

Setting $\alpha_1 = -\pi/2$ and $\alpha_2 = +\pi/2$ immediately recovers the infinite line charge result $\mathbf{E} = \frac{\rho_L}{2\pi\varepsilon_0\rho}\mathbf{a}_\rho$.

![Figure 4.3](./assets/Figure-4.3.png)
> *Figure 4.3: Symmetrical charge geometries for direct Coulomb integration: (a) finite line charge showing elevation angles $\alpha_1, \alpha_2$, (b) circular ring of radius $a$ at axial height $z$, and (c) circular disk of radius $a$ decomposed into differential rings $\rho'\,d\rho'$.*

---

## 4.3 Electric Flux Density

### 4.3.1 Definition of flux density D

Whereas electric field intensity $\mathbf{E}$ depends on the surrounding dielectric medium ($\varepsilon$), Michael Faraday's concentric-sphere experiments showed that the total displacement flux emanating from a charge depends **only on the free charge itself**, independent of the medium. The **electric flux density** (or **electric displacement vector**) $\mathbf{D}$ is defined in free space as:

$$\mathbf{D} \triangleq \varepsilon_0 \mathbf{E} \qquad \left[\text{C/m}^2\right]$$

For a point charge $Q$ at the origin, $\mathbf{D} = \dfrac{Q}{4\pi r^2}\mathbf{a}_r$, which is completely independent of $\varepsilon_0$.

### 4.3.2 Electric flux and flux lines

1. **Electric Flux ($\Psi$):** The total scalar electric flux crossing an oriented surface $S$ is the surface integral of $\mathbf{D}$:
   $$\Psi = \iint_S \mathbf{D} \cdot d\mathbf{S} \qquad \left[\text{C}\right]$$
2. **Electric Flux Lines (Streamlines):** Imaginary directed curves drawn in space such that:
   * At every point, the tangent to a flux line points in the direction of $\mathbf{D}$ (and $\mathbf{E}$ in isotropic media).
   * The density of flux lines per unit normal cross-sectional area is proportional to $|\mathbf{D}|$.
   * Static electric flux lines **originate on positive charges** and **terminate on negative charges** (or at infinity), and **never intersect** one another.

### 4.3.3 Relation between D and E

| Medium Type | Constitutive Relation | Properties |
| :--- | :--- | :--- |
| **Free Space (Vacuum)** | $\mathbf{D} = \varepsilon_0 \mathbf{E}$ | $\mathbf{D}$ and $\mathbf{E}$ are strictly parallel and proportional everywhere |
| **Linear, Isotropic Dielectric** | $\mathbf{D} = \varepsilon \mathbf{E} = \varepsilon_0 \varepsilon_r \mathbf{E}$ | Permittivity $\varepsilon$ is a scalar; $\mathbf{D} \parallel \mathbf{E}$ |
| **Anisotropic Crystal** | $\mathbf{D} = [\varepsilon]\mathbf{E}$ | Permittivity is a $3 \times 3$ tensor; $\mathbf{D}$ and $\mathbf{E}$ need not be parallel |

---


![Figure 4.8](./assets/Figure-4.8.png)
> *Figure 4.8: Electric flux density $\mathbf{D}$ lines radiating uniformly from a point charge $Q$ through concentric Gaussian spherical surfaces.*

## 4.4 Gauss's Law

### 4.4.1 Statement of Gauss's law

**Gauss's Law (Integral Form):** The total outward electric flux $\Psi$ passing through **any closed surface** $S$ (called a **Gaussian surface**) is equal to the total net electric charge $Q_{\text{enc}}$ enclosed within $S$:

$$\Psi = \oiint_S \mathbf{D} \cdot d\mathbf{S} = Q_{\text{enc}} = \iiint_v \rho_v\,dv$$

> [!important] Key Fact
> **Validity vs. Utility of Gauss's Law:** Gauss's law $\oiint_S \mathbf{D} \cdot d\mathbf{S} = Q_{\text{enc}}$ is **universally valid** for *every* closed surface and *every* charge distribution (symmetrical or asymmetrical). However, it can be solved analytically for $\mathbf{D}$ **only when sufficient symmetry** allows choosing a Gaussian surface on which $\mathbf{D} \cdot \mathbf{a}_n$ is piecewise constant!

### 4.4.2 Applications to symmetrical charge distributions

To apply Gauss's law analytically, construct a closed **Gaussian surface** $S$ passing through the observation point such that on every face of $S$, $\mathbf{D}$ is either:
1. **Strictly normal** to $S$ with **constant magnitude** $D_n$ across that face ($\iint \mathbf{D}\cdot d\mathbf{S} = D_n \cdot \text{Area}$), or
2. **Strictly tangential** to $S$ ($\mathbf{D}\cdot d\mathbf{S} = 0$).

| Charge Geometry | Symmetry Type | Optimal Gaussian Surface $S$ | Enclosed Charge $Q_{\text{enc}}$ | Resulting $\mathbf{D}$ and $\mathbf{E}$ |
| :--- | :--- | :--- | :--- | :--- |
| **Point Charge $Q$** | Spherical | Concentric sphere of radius $r$ | $Q$ | $\mathbf{D} = \dfrac{Q}{4\pi r^2}\mathbf{a}_r,\ \mathbf{E} = \dfrac{Q}{4\pi\varepsilon_0 r^2}\mathbf{a}_r$ |
| **Infinite Line $\rho_L$** | Cylindrical | Coaxial cylinder of radius $\rho$, length $L$ | $\rho_L L$ | $\mathbf{D} = \dfrac{\rho_L}{2\pi\rho}\mathbf{a}_\rho,\ \mathbf{E} = \dfrac{\rho_L}{2\pi\varepsilon_0\rho}\mathbf{a}_\rho$ |
| **Infinite Sheet $\rho_S$** | Planar | Gaussian pillbox of face area $A$ piercing sheet | $\rho_S A$ | $\mathbf{D} = \dfrac{\rho_S}{2}\mathbf{a}_n,\ \mathbf{E} = \dfrac{\rho_S}{2\varepsilon_0}\mathbf{a}_n$ |

![Figure 4.4](./assets/Figure-4.4.png)
> *Figure 4.4: Optimal Gaussian surfaces exploiting spatial symmetry: (a) concentric sphere of radius $r$ around a spherical charge, (b) coaxial closed cylinder of radius $\rho$ and length $L$ around an infinite line charge, and (c) Gaussian pillbox of cross-sectional area $A$ straddling an infinite charged sheet.*

### 4.4.3 Point charge, line charge, and sheet charge

1. **Point Charge $Q$ at Origin:** On a concentric sphere of radius $r$, $\mathbf{D} = D_r(r)\mathbf{a}_r$ and $d\mathbf{S} = r^2\sin\theta\,d\theta\,d\phi\,\mathbf{a}_r$. Thus:
   $$\oiint_S \mathbf{D} \cdot d\mathbf{S} = D_r (4\pi r^2) = Q \implies \mathbf{D} = \frac{Q}{4\pi r^2}\mathbf{a}_r$$
2. **Infinite Line Charge $\rho_L$ along $z$-axis:** On a closed coaxial cylinder of radius $\rho$ and height $L$, the top and bottom caps have $\mathbf{D}\cdot d\mathbf{S} = 0$, while the curved lateral wall has area $2\pi\rho L$:
   $$D_\rho(2\pi\rho L) = \rho_L L \implies \mathbf{D} = \frac{\rho_L}{2\pi\rho}\mathbf{a}_\rho$$
3. **Infinite Sheet $\rho_S$ at $z = 0$:** On a rectangular pillbox of top and bottom face area $A$ extending from $z = -h$ to $z = +h$, side walls have $\mathbf{D}\cdot d\mathbf{S} = 0$, while top and bottom faces contribute $D_z A + D_z A = 2D_z A$:
   $$2 D_z A = \rho_S A \implies \mathbf{D} = \frac{\rho_S}{2}\mathbf{a}_n$$

### 4.4.4 Spherical and cylindrical charge distributions

1. **Uniformly Charged Solid Sphere (radius $a$, uniform volume density $\rho_v$, total charge $Q = \frac{4}{3}\pi a^3 \rho_v$):**
   * **Interior ($0 \le r \le a$):** $Q_{\text{enc}} = \frac{4}{3}\pi r^3 \rho_v \implies D_r(4\pi r^2) = \frac{4}{3}\pi r^3\rho_v \implies \mathbf{D} = \dfrac{\rho_v r}{3}\mathbf{a}_r$ (linear growth with $r$).
   * **Exterior ($r \ge a$):** $Q_{\text{enc}} = Q = \frac{4}{3}\pi a^3\rho_v \implies \mathbf{D} = \dfrac{\rho_v a^3}{3r^2}\mathbf{a}_r = \dfrac{Q}{4\pi r^2}\mathbf{a}_r$ (inverse-square decay).
2. **Uniformly Charged Solid Cylinder (radius $a$, infinite length, uniform density $\rho_v$):**
   * **Interior ($0 \le \rho \le a$):** $Q_{\text{enc}} = \pi \rho^2 L\,\rho_v \implies D_\rho(2\pi\rho L) = \pi\rho^2 L\,\rho_v \implies \mathbf{D} = \dfrac{\rho_v \rho}{2}\mathbf{a}_\rho$.
   * **Exterior ($\rho \ge a$):** $Q_{\text{enc}} = \pi a^2 L\,\rho_v \implies \mathbf{D} = \dfrac{\rho_v a^2}{2\rho}\mathbf{a}_\rho$.

![Figure 4.5](./assets/Figure-4.5.png)
> *Figure 4.5: Radial variation of electric flux density magnitude $D_r(r)$ for a uniformly charged solid sphere of radius $a$ (linear rise $\propto r$ inside for $r < a$, continuous peak at $r = a$, and inverse-square falloff $\propto 1/r^2$ outside for $r > a$).*

### 4.4.5 Coaxial cable and spherical shell

1. **Infinitely Long Coaxial Cable (inner conductor radius $a$ carrying $+\rho_L$, outer conducting shell inner radius $b$ carrying $-\rho_L$):**
   * **Inside inner conductor ($\rho < a$):** $Q_{\text{enc}} = 0 \implies \mathbf{D} = \mathbf{0}$.
   * **Dielectric annular region ($a < \rho < b$):** $Q_{\text{enc}} = +\rho_L L \implies \mathbf{D} = \dfrac{\rho_L}{2\pi\rho}\mathbf{a}_\rho$.
   * **Outside outer conductor ($\rho > b$):** $Q_{\text{enc}} = (+\rho_L - \rho_L)L = 0 \implies \mathbf{D} = \mathbf{0}$ (complete electrostatic shielding!).
2. **Concentric Spherical Capacitor Shells (inner sphere radius $a$ with $+Q$, outer shell inner radius $b$ with $-Q$):**
   * **$r < a$:** $\mathbf{D} = \mathbf{0}$.
   * **$a < r < b$:** $\mathbf{D} = \dfrac{Q}{4\pi r^2}\mathbf{a}_r$.
   * **$r > b$:** $Q_{\text{enc}} = +Q - Q = 0 \implies \mathbf{D} = \mathbf{0}$.

### 4.4.6 Maxwell's first equation (electrostatics)

Gauss's law in integral form is **Maxwell's first equation for electrostatics**:

$$\oiint_S \mathbf{D} \cdot d\mathbf{S} = \iiint_v \rho_v\,dv$$

---

## 4.5 Divergence of D and Maxwell's Equation

### 4.5.1 Point form of Gauss's law

Applying Gauss's Divergence Theorem (Chapter 3) to the left-hand side of Gauss's law transforms the closed surface integral into a volume integral over the same arbitrary volume $v$:

$$\oiint_S \mathbf{D} \cdot d\mathbf{S} = \iiint_v (\nabla \cdot \mathbf{D})\,dv = \iiint_v \rho_v\,dv$$

Because this equality holds for **every** arbitrary volume $v$ (including an infinitesimal volume $\Delta v \to 0$ around any point), the integrands must be pointwise identical everywhere. This yields **Maxwell's first equation in differential (point) form**:

$$\nabla \cdot \mathbf{D} = \rho_v$$

In free space ($\mathbf{D} = \varepsilon_0 \mathbf{E}$), $\nabla \cdot \mathbf{E} = \dfrac{\rho_v}{\varepsilon_0}$.

### 4.5.2 Divergence theorem applications

1. **Direct Charge Density Recovery:** Given any known electrostatic flux density field $\mathbf{D}(\mathbf{r})$, taking its divergence immediately yields the exact spatial volume charge distribution $\rho_v(\mathbf{r}) = \nabla \cdot \mathbf{D}$ without performing any integration.
2. **Total Enclosed Charge from Field Values:** Evaluating $\nabla \cdot \mathbf{D}$ over a volume $v$ allows computing total enclosed charge $Q = \iiint_v (\nabla \cdot \mathbf{D})\,dv$ even when the boundary surface $S$ lacks symmetry.

---

## 4.6 Electric Potential

### 4.6.1 Work done in moving a charge

Suppose a point test charge $Q$ is moved slowly (quasi-statically, without acceleration) from initial point $A$ to final point $B$ along path $L$ in an electrostatic field $\mathbf{E}$. Because the electric field exerts a force $\mathbf{F}_E = Q\mathbf{E}$ on the charge, an external agent must apply an equal and opposite force $\mathbf{F}_{\text{ext}} = -Q\mathbf{E}$. The differential work done by the external agent over displacement $d\mathbf{l}$ is $dW = \mathbf{F}_{\text{ext}} \cdot d\mathbf{l} = -Q\mathbf{E} \cdot d\mathbf{l}$, giving total work:

$$W_{AB} = -Q \int_A^B \mathbf{E} \cdot d\mathbf{l} \qquad \left[\text{J}\right]$$

* If $W_{AB} > 0$, external energy must be supplied to push $Q$ against $\mathbf{E}$ (increasing potential energy).
* If $W_{AB} < 0$, the electrostatic field itself does positive work moving $Q$ (releasing stored potential energy).

### 4.6.2 Potential difference and absolute potential

1. **Electric Potential Difference ($V_{AB}$):** Defined as the work done by an external agent per unit positive charge in moving a test charge from point $A$ to point $B$:
   $$V_{AB} \triangleq \frac{W_{AB}}{Q} = -\int_A^B \mathbf{E} \cdot d\mathbf{l} = V_B - V_A \qquad \left[\text{J/C} = \text{V (volt)}\right]$$
   *(Note the sign convention: $V_{AB} = V(B) - V(A)$ is the potential of destination $B$ minus origin $A$.)*
2. **Absolute Electric Potential ($V(\mathbf{r})$):** Assigning zero reference potential ($V(\mathbf{r}_{\text{ref}}) = 0$) at a reference point—typically **infinity** ($r_{\text{ref}} \to \infty$) for finite charge distributions—defines the absolute scalar potential at any point $\mathbf{r}$:
   $$V(\mathbf{r}) = -\int_\infty^{\mathbf{r}} \mathbf{E} \cdot d\mathbf{l}$$

> [!warning] Common Pitfall
> **Reference at Infinity Fails for Infinite Charge Distributions:** For an infinite line charge ($E_\rho \propto 1/\rho$) or infinite sheet ($E_z = \text{const}$), integrating from $\infty$ diverges logarithmically or linearly. Always choose a **finite reference radius $\rho_0$ or $z_0$** ($V(\rho_0) = 0$) when defining potential for infinite charge geometries!

### 4.6.3 Potential due to point, line, and surface charges

1. **Point Charge $Q$ at Origin ($V(\infty) = 0$):**
   $$V(r) = -\int_\infty^r \frac{Q}{4\pi\varepsilon_0 r'^2}\,dr' = \frac{Q}{4\pi\varepsilon_0 r}$$
   For a point charge at $\mathbf{r}'$, $V(\mathbf{r}) = \dfrac{Q}{4\pi\varepsilon_0 |\mathbf{r} - \mathbf{r}'|}$.
2. **Infinite Line Charge $\rho_L$ along $z$-axis (with reference $V(\rho_0) = 0$):**
   $$V(\rho) = -\int_{\rho_0}^\rho \frac{\rho_L}{2\pi\varepsilon_0 \rho'}\,d\rho' = \frac{\rho_L}{2\pi\varepsilon_0}\ln\left(\frac{\rho_0}{\rho}\right)$$
3. **Infinite Sheet $\rho_S$ at $z = 0$ (with reference $V(z_0) = 0$ for $z, z_0 > 0$):**
   $$V(z) = -\int_{z_0}^z \frac{\rho_S}{2\varepsilon_0}\,dz' = -\frac{\rho_S}{2\varepsilon_0}(z - z_0)$$

### 4.6.4 Potential of continuous distributions

Because scalar potential obeys linear scalar superposition without vector component decomposition, $V(\mathbf{r})$ is evaluated directly by integrating scalar contributions $dV = \frac{dQ}{4\pi\varepsilon_0 |\mathbf{r} - \mathbf{r}'|}$:

$$V(\mathbf{r}) = \frac{1}{4\pi\varepsilon_0} \sum_{k=1}^N \frac{Q_k}{|\mathbf{r} - \mathbf{r}_k|} \quad (\text{discrete}), \qquad V(\mathbf{r}) = \frac{1}{4\pi\varepsilon_0} \iiint_v \frac{\rho_v(\mathbf{r}')}{|\mathbf{r} - \mathbf{r}'|}\,dv' \quad (\text{continuous})$$

(and analogously $\int_L \frac{\rho_L\,dl'}{4\pi\varepsilon_0 |\mathbf{r}-\mathbf{r}'|}$ for line charges and $\iint_S \frac{\rho_S\,dS'}{4\pi\varepsilon_0 |\mathbf{r}-\mathbf{r}'|}$ for surface charges).

### 4.6.5 Conservative nature of electrostatic field

For any point charge $Q$, $\mathbf{E} \cdot d\mathbf{l} = \frac{Q}{4\pi\varepsilon_0 r^2}dr$ depends solely on radial distance $r$, so the closed-loop line integral vanishes identically:

$$\oint_C \mathbf{E} \cdot d\mathbf{l} = -\frac{Q}{4\pi\varepsilon_0}\oint_C d\left(\frac{1}{r}\right) = 0$$

By superposition, **every electrostatic field is conservative (irrotational)**: the work done and potential difference $V_{AB} = -\int_A^B \mathbf{E} \cdot d\mathbf{l}$ are **strictly independent of the integration path** between $A$ and $B$, and zero net work is done around any closed path.

### 4.6.6 Relation between E and V

Equating the incremental potential change $dV = -\mathbf{E} \cdot d\mathbf{l}$ to the gradient differential $dV = (\nabla V) \cdot d\mathbf{l}$ for arbitrary infinitesimal displacement $d\mathbf{l}$ gives:

$$(\nabla V + \mathbf{E}) \cdot d\mathbf{l} = 0 \implies \mathbf{E} = -\nabla V$$

* **Physical Meaning:**
  1. The electric field intensity $\mathbf{E}$ is the **negative spatial gradient** of the scalar potential $V$.
  2. The minus sign indicates that $\mathbf{E}$ points **downhill**—in the direction of **maximum decrease** of potential $V$ (from higher potential toward lower potential).
  3. Because $\mathbf{E}$ is perpendicular to constant-$V$ surfaces, **electric field lines always intersect equipotential surfaces at $90^\circ$ right angles**.

### 4.6.7 Maxwell's second equation (electrostatics)

Taking the curl of $\mathbf{E} = -\nabla V$ (or applying Stokes's theorem to $\oint_C \mathbf{E} \cdot d\mathbf{l} = 0$) yields **Maxwell's second equation for electrostatics** in integral and differential forms:

$$\oint_C \mathbf{E} \cdot d\mathbf{l} = 0 \qquad \Longleftrightarrow \qquad \nabla \times \mathbf{E} = \mathbf{0}$$

---


![Figure 4.9](./assets/Figure-4.9.png)
> *Figure 4.9: Equipotential surfaces ($V = \text{const}$) intersecting electric field lines $\mathbf{E} = -\nabla V$ at right angles around point and dipole charges.*

## 4.7 Electric Dipole and Flux Lines

### 4.7.1 Electric dipole and dipole moment

An **electric dipole** consists of two point charges of equal magnitude and opposite sign ($+Q$ and $-Q$) separated by a small vector distance $\mathbf{d}$ directed **from the negative charge $-Q$ toward the positive charge $+Q$**.

The **electric dipole moment** $\mathbf{p}$ is defined as:

$$\mathbf{p} \triangleq Q\mathbf{d} \qquad \left[\text{C}\cdot\text{m}\right]$$

![Figure 4.6](./assets/Figure-4.6.png)
> *Figure 4.6: Electric dipole geometry showing charges $+Q$ at $z = +d/2$ and $-Q$ at $z = -d/2$, dipole moment vector $\mathbf{p} = Q\mathbf{d}$ along $+\mathbf{a}_z$, far-field observation point $P(r, \theta, \phi)$ ($r \gg d$), and parallel-ray path-difference approximation $r_2 - r_1 \approx d\cos\theta$.*

### 4.7.2 Potential and field of a dipole

Place $+Q$ at $(0, 0, +d/2)$ and $-Q$ at $(0, 0, -d/2)$ so $\mathbf{p} = Qd\,\mathbf{a}_z$, and observe at spherical point $P(r, \theta, \phi)$ in the **far-field limit** ($r \gg d$):
1. **Exact Potential:** $V(r, \theta) = \dfrac{Q}{4\pi\varepsilon_0}\left(\dfrac{1}{r_1} - \dfrac{1}{r_2}\right) = \dfrac{Q(r_2 - r_1)}{4\pi\varepsilon_0 r_1 r_2}$.
2. **Far-Field Approximation ($r \gg d$):** By the law of cosines, $r_2 - r_1 \approx d\cos\theta$ and $r_1 r_2 \approx r^2$:
   $$V(r, \theta) = \frac{Qd\cos\theta}{4\pi\varepsilon_0 r^2} = \frac{\mathbf{p} \cdot \mathbf{a}_r}{4\pi\varepsilon_0 r^2}$$
3. **Dipole Electric Field Intensity ($\mathbf{E} = -\nabla V$ in spherical coordinates):**
   $$\mathbf{E}(r, \theta) = -\left(\frac{\partial V}{\partial r}\mathbf{a}_r + \frac{1}{r}\frac{\partial V}{\partial \theta}\mathbf{a}_\theta\right) = \frac{p}{4\pi\varepsilon_0 r^3}\Big(2\cos\theta\,\mathbf{a}_r + \sin\theta\,\mathbf{a}_\theta\Big)$$

* **Key Scaling Contrast:** Whereas a monopole (single point charge) has $V \propto 1/r$ and $E \propto 1/r^2$, a dipole decays one power faster—**$V \propto 1/r^2$ and $E \propto 1/r^3$**—due to partial cancellation between $+Q$ and $-Q$.

### 4.7.3 Flux lines and equipotential surfaces

1. **Equipotential Surfaces:** Loci of constant potential $V(r, \theta) = \text{const}$ satisfy $r^2 = C\cos\theta$, forming nested kidney-shaped lobes surrounding $+Q$ ($V > 0$) and $-Q$ ($V < 0$), separated by the equatorial plane $\theta = \pi/2$ ($V = 0$).
2. **Electric Flux Lines:** Differential streamline equation $\dfrac{dr}{r\,d\theta} = \dfrac{E_r}{E_\theta} = \dfrac{2\cos\theta}{\sin\theta} = 2\cot\theta$ integrates to $\ln r = 2\ln(\sin\theta) + \text{const}$, yielding the dipole flux-line family:
   $$r = r_{\max}\sin^2\theta$$
   Every flux line emerges from $+Q$, curves smoothly across the equatorial plane, terminates on $-Q$, and crosses every equipotential surface orthogonally.

![Figure 4.7](./assets/Figure-4.7.png)
> *Figure 4.7: Electrostatic field map of an electric dipole showing solid electric flux lines $r = r_{\max}\sin^2\theta$ directed from $+Q$ to $-Q$ intersecting dashed equipotential contours $r^2 \propto \cos\theta$ at right angles, with the $V = 0$ equatorial plane.*

### 4.7.4 Quadrupole (overview)

When both net monopole charge ($Q_{\text{total}} = \sum q_i = 0$) and net dipole moment ($\mathbf{p} = \sum q_i\mathbf{r}_i = \mathbf{0}$) vanish—such as two antiparallel dipoles arranged collinearly ($+Q, -2Q, +Q$) or on alternating corners of a square—the leading far-field multipole term is the **electric quadrupole**, whose potential decays as $V \propto 1/r^3$ and electric field decays as $E \propto 1/r^4$.

---

## 4.8 Energy Density in Electrostatic Fields

### 4.8.1 Energy stored in a system of charges

Assemble $N$ point charges $Q_1, Q_2, \dots, Q_N$ sequentially from infinity (zero initial potential energy) to final positions $\mathbf{r}_1, \mathbf{r}_2, \dots, \mathbf{r}_N$:
* Moving $Q_1$ into empty space requires $W_1 = 0$.
* Moving $Q_2$ against $Q_1$'s potential $V_{21}$ requires $W_2 = Q_2 V_{21}$.
* Moving $Q_3$ against $Q_1$ and $Q_2$ requires $W_3 = Q_3(V_{31} + V_{32})$.
* Summing over all $N$ charges and symmetrizing the double sum ($\sum_{j=1}^N \sum_{k > j}^N = \frac{1}{2}\sum_{j=1}^N \sum_{k \ne j}^N$):

$$W_E = \frac{1}{2} \sum_{j=1}^{N} Q_j \left(\sum_{\substack{k=1 \\ k \ne j}}^{N} V_{jk}\right) = \frac{1}{2} \sum_{j=1}^{N} Q_j V_j$$

where $V_j$ is the total potential at the location of $Q_j$ produced by all *other* charges.

### 4.8.2 Energy for continuous charge distributions

Replacing discrete charges $Q_j$ by differential elements $\rho_L\,dl$, $\rho_S\,dS$, or $\rho_v\,dv$ generalizes the total stored electrostatic potential energy to continuous distributions:

$$W_E = \frac{1}{2} \int_L \rho_L V\,dl, \qquad W_E = \frac{1}{2} \iint_S \rho_S V\,dS, \qquad W_E = \frac{1}{2} \iiint_v \rho_v V\,dv$$

### 4.8.3 Energy density in terms of E and D

To express $W_E$ purely in terms of the field vectors $\mathbf{E}$ and $\mathbf{D}$ throughout all space:
1. Substitute Maxwell's first equation $\rho_v = \nabla \cdot \mathbf{D}$ into $W_E = \frac{1}{2}\iiint_v \rho_v V\,dv$:
   $$W_E = \frac{1}{2} \iiint_v (\nabla \cdot \mathbf{D}) V\,dv$$
2. Apply the vector identity $\nabla \cdot (V\mathbf{D}) = V(\nabla \cdot \mathbf{D}) + \mathbf{D} \cdot (\nabla V)$ and Gauss's Divergence Theorem:
   $$W_E = \frac{1}{2} \oiint_S (V\mathbf{D}) \cdot d\mathbf{S} - \frac{1}{2} \iiint_v \mathbf{D} \cdot (\nabla V)\,dv$$
3. Expand the bounding surface $S$ to a sphere of radius $r \to \infty$. For any localized charge distribution, $V \propto 1/r$ and $|\mathbf{D}| \propto 1/r^2$ while surface area grows as $4\pi r^2$, so the surface integral vanishes as $\mathcal{O}(1/r) \to 0$. Substituting $\mathbf{E} = -\nabla V$ leaves:
   $$W_E = \frac{1}{2} \iiint_{\text{all space}} \mathbf{D} \cdot \mathbf{E}\,dv = \iiint_{\text{all space}} w_E\,dv$$

Therefore, the **electrostatic energy density** $w_E$ (stored energy per unit volume) is:

$$w_E = \frac{1}{2} \mathbf{D} \cdot \mathbf{E} = \frac{1}{2}\varepsilon E^2 = \frac{D^2}{2\varepsilon} \qquad \left[\text{J/m}^3\right]$$

> [!important] Key Fact
> **Field Localization of Energy:** Although $W_E = \frac{1}{2}\iiint \rho_v V\,dv$ is integrated only over the region containing charges whereas $W_E = \frac{1}{2}\iiint \mathbf{D}\cdot\mathbf{E}\,dv$ is integrated over *all space* where $\mathbf{E} \ne \mathbf{0}$, both formulas yield the **exact same total energy** $W_E$—proving that electrostatic energy is stored continuously throughout the electric field itself!

---

![Figure 4.10](./assets/Figure-4.10.png)
> *Figure 4.10: Electrostatic energy density $w_e = \frac{1}{2}\varepsilon |\mathbf{E}|^2$ distributed uniformly inside the dielectric volume of a charged parallel-plate capacitor.*


[[INDEX|← Syllabus]] | [[03-Vector-Calculus|← Previous]] | [[05-Electric-Fields-in-Material-Space|Next →]]