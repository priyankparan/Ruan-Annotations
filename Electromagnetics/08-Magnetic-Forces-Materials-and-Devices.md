---
subject: "Electromagnetics and Antenna Theory"
topic: 8
status: figures-pending
tags:
  - ec
  - electromagnetics
---

[[INDEX|← Syllabus]] | [[07-Magnetostatic-Fields|← Previous]] | [[09-Maxwells-Equations|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 8. Magnetic Forces, Materials, and Devices

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Magnetic Forces Materials and Devices))
    Magnetic Forces and Torque
      Lorentz Force on Moving Charges
      Force on Current Elements and Parallel Wires
      Magnetic Torque and Dipole Moment
    Magnetic Materials
      Magnetization Vector M and Bound Currents
      Susceptibility and Permeability
      Dia Para Ferro Antiferro Ferrimagnetic
      Hysteresis B-H Curve and Curie Temperature
    Magnetic Boundary Conditions
      Normal B and Tangential H Continuity
      Refraction of Magnetic Flux Lines
    Inductance and Magnetic Energy
      Self and Mutual Inductance Neumann Formula
      Solenoid Toroid Coaxial Two-Wire
      Magnetic Energy and Energy Density
    Magnetic Circuits and Lifting Force
      MMF Reluctance and Ohms Law Analogy
      Air Gaps Fringing and Series-Parallel Cores
      Force on Magnetic Interfaces and Relays
```

---

## 8.1 Forces Due to Magnetic Fields

Whereas Chapter 7 established how steady currents generate magnetic fields ($\mathbf{H}, \mathbf{B}$), this chapter examines the reciprocal interaction: how magnetic fields exert mechanical forces and torques on moving charges, current-carrying conductors, and permeable materials.

### 8.1.1 Force on a moving charge

A point charge $Q$ moving with instantaneous velocity $\mathbf{u}$ in a magnetic flux density field $\mathbf{B}$ experiences a **magnetic force** $\mathbf{F}_m$ proportional to $Q$, $|\mathbf{u}|$, $|\mathbf{B}|$, and $\sin\theta$ (where $\theta$ is the angle between $\mathbf{u}$ and $\mathbf{B}$), directed perpendicular to both $\mathbf{u}$ and $\mathbf{B}$:

$$\mathbf{F}_m = Q(\mathbf{u} \times \mathbf{B}) \qquad \left[\text{N}\right]$$

* **Zero Magnetic Work:** Because $\mathbf{F}_m$ is strictly perpendicular to the instantaneous velocity $\mathbf{u}$ ($\mathbf{F}_m \cdot \mathbf{u} = 0$), a pure magnetostatic field **never changes the kinetic energy or speed** of a free charged particle—it only curves its trajectory (e.g., circular cyclotron motion of radius $R_c = \frac{m u}{Q B}$ when $\mathbf{u} \perp \mathbf{B}$).

### 8.1.2 Lorentz force equation

When both an electric field $\mathbf{E}$ and a magnetic flux density $\mathbf{B}$ are present simultaneously, the total electromagnetic force exerted on a point charge $Q$ moving at velocity $\mathbf{u}$ is the **Lorentz force**:

$$\mathbf{F} = \mathbf{F}_e + \mathbf{F}_m = Q(\mathbf{E} + \mathbf{u} \times \mathbf{B})$$

For a continuous charge/current distribution of volume charge density $\rho_v$ and current density $\mathbf{J} = \rho_v \mathbf{u}$, the **Lorentz force density** $\mathbf{f}$ (force per unit volume) is:

$$\mathbf{f} = \rho_v \mathbf{E} + \mathbf{J} \times \mathbf{B} \qquad \left[\text{N/m}^3\right]$$

### 8.1.3 Force on a current element

Consider a differential segment $d\mathbf{l}$ of a conducting wire of cross-sectional area $S$ carrying steady current $I = J S = (\rho_v u) S$:

1. The total moving charge inside volume $dv = S\,dl$ is $dQ = \rho_v S\,dl$, so $dQ\,\mathbf{u} = (\rho_v u S)\,d\mathbf{l} = I\,d\mathbf{l}$.
2. Substituting into $d\mathbf{F}_m = dQ(\mathbf{u} \times \mathbf{B})$ gives the differential magnetic force on a filamentary current element $I\,d\mathbf{l}$:
   $$d\mathbf{F} = I\,d\mathbf{l} \times \mathbf{B}$$
3. Integrating over a closed circuit $C$ (or generalizing to surface current $\mathbf{K}\,dS$ and volume current $\mathbf{J}\,dv$):
   $$\mathbf{F} = \oint_C I\,d\mathbf{l} \times \mathbf{B}, \qquad \mathbf{F} = \iint_S \mathbf{K} \times \mathbf{B}\,dS, \qquad \mathbf{F} = \iiint_v \mathbf{J} \times \mathbf{B}\,dv$$
   *(For a straight conductor of length vector $\mathbf{L}$ in a **uniform** magnetic field $\mathbf{B}$, $\mathbf{F} = I(\mathbf{L} \times \mathbf{B})$.)*

![Figure 8.1](./assets/Figure-8.1.png)
> *Figure 8.1: Magnetic force mechanisms: (a) Lorentz magnetic force $\mathbf{F}_m = Q(\mathbf{u} \times \mathbf{B})$ on a moving positive charge, (b) differential force $d\mathbf{F} = I\,d\mathbf{l} \times \mathbf{B}$ on a current element, and (c) attractive force between parallel currents and repulsive force between anti-parallel currents.*

### 8.1.4 Force between two current elements

Let closed filamentary loop $C_1$ carry steady current $I_1$ and closed loop $C_2$ carry steady current $I_2$. By Biot-Savart's law, element $I_1\,d\mathbf{l}_1$ at $\mathbf{r}_1$ produces differential flux density $d\mathbf{B}_1 = \dfrac{\mu_0 I_1\,d\mathbf{l}_1 \times \mathbf{a}_{12}}{4\pi R_{12}^2}$ at element $I_2\,d\mathbf{l}_2$ located at $\mathbf{r}_2$ ($\mathbf{R}_{12} = \mathbf{r}_2 - \mathbf{r}_1$). The total magnetic force exerted by circuit 1 on circuit 2 is **Ampere's force law between circuits**:

$$\mathbf{F}_{12} = \frac{\mu_0 I_1 I_2}{4\pi} \oint_{C_2} \oint_{C_1} \frac{d\mathbf{l}_2 \times (d\mathbf{l}_1 \times \mathbf{a}_{12})}{R_{12}^2}$$

*(Note that while individual differential elements $d\mathbf{l}_2 \times (d\mathbf{l}_1 \times \mathbf{a}_{12})$ do not obey Newton's third law in isolation, integrating around complete closed loops $C_1$ and $C_2$ guarantees $\mathbf{F}_{21} = -\mathbf{F}_{12}$ exactly.)*

### 8.1.5 Force between parallel conductors

Consider two infinitely long, straight, parallel wires separated by distance $d$ in free space carrying steady currents $I_1$ and $I_2$:

1. Wire 1 generates magnetic flux density $\mathbf{B}_1 = \dfrac{\mu_0 I_1}{2\pi d}\mathbf{a}_\phi$ at the location of Wire 2.
2. Applying $\mathbf{F}_{12} = \int I_2\,d\mathbf{l}_2 \times \mathbf{B}_1$ over length $L$ yields the **force per unit length**:
   $$\frac{F}{L} = \frac{\mu_0 I_1 I_2}{2\pi d} \qquad \left[\text{N/m}\right]$$
3. **Direction Rule:**
   * **Parallel currents (same direction):** The two conductors **attract** each other.
   * **Anti-parallel currents (opposite directions):** The two conductors **repel** each other (which produces outward bursting forces on closely spaced busbars and transmission lines during short-circuit faults).

---

## 8.2 Magnetic Torque and Moment

### 8.2.1 Torque on a current loop

Place a rigid rectangular loop of width $w$ (along $x$) and length $l$ (along $y$), carrying steady current $I$, in a uniform magnetic flux density $\mathbf{B} = B_x\mathbf{a}_x + B_y\mathbf{a}_y + B_z\mathbf{a}_z$:

1. Because $\mathbf{B}$ is uniform, the net translational force on any closed current loop vanishes identically:
   $$\mathbf{F}_{\text{net}} = I\left(\oint_C d\mathbf{l}\right) \times \mathbf{B} = \mathbf{0}$$
2. However, the forces on opposite sides form a mechanical couple producing a **torque** $\mathbf{T} = \mathbf{r} \times \mathbf{F}$ about the loop's center. Evaluating $\mathbf{T} = \oint_C \mathbf{r} \times (I\,d\mathbf{l} \times \mathbf{B})$ for loop area $S = w l$ with unit normal $\mathbf{a}_n$ (defined by the right-hand rule from current circulation $I$) yields:
   $$\mathbf{T} = (I S\,\mathbf{a}_n) \times \mathbf{B} = \mathbf{m} \times \mathbf{B} \qquad \left[\text{N}\cdot\text{m}\right]$$
   This formula holds for a **planar loop of arbitrary shape** (rectangular, circular, or polygonal) in a uniform field $\mathbf{B}$.

![Figure 8.2](./assets/Figure-8.2.png)
> *Figure 8.2: Rectangular current loop of area $S = wl$ carrying current $I$ in a uniform magnetic field $\mathbf{B}$, showing opposing force couple $\mathbf{F}, -\mathbf{F}$, right-hand surface normal $\mathbf{a}_n$, magnetic dipole moment $\mathbf{m} = IS\mathbf{a}_n$ inclined at angle $\alpha$ to $\mathbf{B}$, and restoring torque $\mathbf{T} = \mathbf{m} \times \mathbf{B}$.*

### 8.2.2 Magnetic dipole moment

The **magnetic dipole moment** $\mathbf{m}$ of a planar current loop of area $S$ carrying current $I$ (or $N$ tightly wound turns) is defined as:

$$\mathbf{m} \triangleq I S\,\mathbf{a}_n = N I S\,\mathbf{a}_n \qquad \left[\text{A}\cdot\text{m}^2 = \text{J/T}\right]$$

* **Equilibrium Orientations:** Torque magnitude $T = m B \sin\alpha$ vanishes when $\mathbf{m}$ and $\mathbf{B}$ are collinear:
  * $\alpha = 0^\circ$ ($\mathbf{m}$ parallel to $\mathbf{B}$): **Stable equilibrium** (minimum potential energy $U_m = -\mathbf{m} \cdot \mathbf{B} = -mB$).
  * $\alpha = 180^\circ$ ($\mathbf{m}$ anti-parallel to $\mathbf{B}$): **Unstable equilibrium** (maximum potential energy $U_m = +mB$).

### 8.2.3 Magnetic dipole field

In the far field ($r \gg \sqrt{S}$) of a small circular current loop of radius $a$ and dipole moment $\mathbf{m} = I(\pi a^2)\mathbf{a}_z$ centered at the origin, the magnetic vector potential and magnetic flux density take the exact dual mathematical form of the electrostatic dipole (Chapter 4):

$$\mathbf{A}(r, \theta) = \frac{\mu_0 (\mathbf{m} \times \mathbf{a}_r)}{4\pi r^2} = \frac{\mu_0 m \sin\theta}{4\pi r^2}\,\mathbf{a}_\phi$$

$$\mathbf{B}(r, \theta) = \nabla \times \mathbf{A} = \frac{\mu_0 m}{4\pi r^3}\Big(2\cos\theta\,\mathbf{a}_r + \sin\theta\,\mathbf{a}_\theta\Big)$$

### 8.2.4 Galvanometer and electric motor principle

1. **D'Arsonval Moving-Coil Galvanometer:** A rectangular coil of $N$ turns and area $S$ is suspended in a radial permanent-magnet field $B$ against a restoring torsion spring of stiffness $k_s$. At angular deflection $\theta$, magnetic torque $N I S B$ balances spring torque $k_s \theta$, yielding linear deflection $\theta = \left(\frac{N S B}{k_s}\right)I$ proportional to current $I$.
2. **DC Electric Motor Principle:** A current-carrying rotor coil experiences torque $\mathbf{T} = \mathbf{m} \times \mathbf{B}$ rotating it toward $\alpha = 0^\circ$. Every half-revolution ($180^\circ$), a split-ring **commutator** reverses the current direction in the coil, flipping $\mathbf{m} \to -\mathbf{m}$ so torque continues unidirectional rotation.

---

## 8.3 Magnetic Materials

In atoms, orbiting electrons and intrinsic electron spins behave as microscopic magnetic dipoles $\mathbf{m}_k$. In most materials these atomic moments are randomly oriented by thermal agitation so net magnetization vanishes; when placed in an external magnetic field, atomic moments align with or oppose the applied field.

### 8.3.1 Magnetization vector M

The macroscopic **magnetization vector** $\mathbf{M}$ is defined as the **net magnetic dipole moment per unit volume**:

$$\mathbf{M} \triangleq \lim_{\Delta v \to 0} \frac{1}{\Delta v} \sum_{k=1}^{N\Delta v} \mathbf{m}_k \qquad \left[\text{A/m}\right]$$

### 8.3.2 Bound current densities

Integrating the vector potential $d\mathbf{A} = \frac{\mu_0 (\mathbf{M}(\mathbf{r}') \times \mathbf{a}_R)}{4\pi R^2}\,dv'$ over a magnetized body of volume $v'$ and bounding surface $S'$ reveals that non-uniform magnetization produces macroscopic **bound (Amperian) currents**:

1. **Bound Surface Current Density (**$\mathbf{K}_b$**):**
   $$\mathbf{K}_b = \mathbf{M} \times \mathbf{a}_n \qquad \left[\text{A/m}\right]$$
2. **Bound Volume Current Density (**$\mathbf{J}_b$**):**
   $$\mathbf{J}_b = \nabla \times \mathbf{M} \qquad \left[\text{A/m}^2\right]$$

### 8.3.3 Magnetic susceptibility and permeability

Including both **free** current density $\mathbf{J}$ and **bound** magnetization current density $\mathbf{J}_b = \nabla \times \mathbf{M}$ in Ampere's point law gives:

$$\frac{1}{\mu_0}(\nabla \times \mathbf{B}) = \mathbf{J}_{\text{total}} = \mathbf{J} + \mathbf{J}_b = \mathbf{J} + \nabla \times \mathbf{M} \implies \nabla \times \left(\frac{\mathbf{B}}{\mu_0} - \mathbf{M}\right) = \mathbf{J}$$

Comparing with $\nabla \times \mathbf{H} = \mathbf{J}$ defines the general relation between $\mathbf{B}$, $\mathbf{H}$, and $\mathbf{M}$ in any material:

$$\mathbf{H} \triangleq \frac{\mathbf{B}}{\mu_0} - \mathbf{M} \qquad \Longleftrightarrow \qquad \mathbf{B} = \mu_0(\mathbf{H} + \mathbf{M})$$

For a **linear, isotropic magnetic medium**, $\mathbf{M}$ is directly proportional to $\mathbf{H}$ via the dimensionless **magnetic susceptibility** $\chi_m$:

$$\mathbf{M} = \chi_m \mathbf{H} \implies \mathbf{B} = \mu_0(1 + \chi_m)\mathbf{H} = \mu_0 \mu_r \mathbf{H} = \mu \mathbf{H}$$

where $\mu_r \triangleq 1 + \chi_m$ is the **relative permeability** and $\mu = \mu_0 \mu_r$ ($\text{H/m}$) is the **absolute permeability**.

### 8.3.4 Diamagnetic, paramagnetic, and ferromagnetic materials

1. **Diamagnetic Materials ($\chi_m < 0$, $\mu_r \lesssim 1$):**
   * Atoms possess **no permanent** net magnetic dipole moment. By Lenz's law at the atomic orbital level, an external field induces tiny orbital dipole moments **opposing** $\mathbf{B}$ ($\chi_m \sim -10^{-5}$). Weakly repelled by magnets; temperature-independent.
   * *Examples:* Bismuth, copper, silver, gold, water, silicon, superconductors ($\chi_m = -1$, perfect diamagnetism / Meissner effect).
2. **Paramagnetic Materials ($\chi_m > 0$, $\mu_r \gtrsim 1$):**
   * Atoms possess **permanent** magnetic dipoles that weakly align **parallel** to $\mathbf{H}$ against thermal agitation ($\chi_m \sim +10^{-5}\text{ to }+10^{-3}$). Weakly attracted to magnets; susceptibility obeys **Curie's law** $\chi_m = C / T$.
   * *Examples:* Aluminum, platinum, tungsten, oxygen ($\text{O}_2$), magnesium.
3. **Ferromagnetic Materials ($\chi_m \gg 1$, $\mu_r \sim 10^2\text{ to }10^5$):**
   * Strong quantum-mechanical exchange coupling locks neighboring atomic spins parallel inside macroscopic **magnetic domains** ($10^{-6}\text{--}10^{-4}\ \text{m}$). Under a small applied $\mathbf{H}$, domain walls move and domains rotate to align dramatically with $\mathbf{H}$. **Nonlinear**, exhibits **magnetic saturation** and **hysteresis**.
   * *Examples:* Iron ($\text{Fe}$), nickel ($\text{Ni}$), cobalt ($\text{Co}$), silicon steel, permalloy, mu-metal.

### 8.3.5 Antiferromagnetic and ferrimagnetic materials

| Material Class | Microscopic Spin Alignment | Net Macroscopic Moment | Key Properties & Engineering Examples |
| :--- | :--- | :--- | :--- |
| **Antiferromagnetic** | Adjacent atomic dipoles align **anti-parallel** with **equal** magnitudes ($\uparrow\downarrow\uparrow\downarrow$) | Zero net magnetization ($\mathbf{M} = \mathbf{0}$) | Small positive $\chi_m$ peaking at the **Néel temperature** $T_N$. *Examples:* $\text{MnO}$, $\text{FeO}$, $\text{Cr}$, $\text{NiO}$. |
| **Ferrimagnetic (Ferrites)** | Adjacent sublattice dipoles align **anti-parallel** with **unequal** magnitudes ($\Uparrow\downarrow\Uparrow\downarrow$) | Large spontaneous net magnetization ($\mu_r \sim 10\text{--}10^4$) | Ceramic oxides with **very high electrical resistivity** ($\sigma \sim 10^{-2}\text{--}10^{-6}\ \text{S/m}$), preventing eddy currents at RF/microwave! *Examples:* $\text{MnZn}$ ferrite, $\text{NiZn}$ ferrite, YIG ($\text{Y}_3\text{Fe}_5\text{O}_{12}$). |

### 8.3.6 Hysteresis and B-H curve

When an unmagnetized ferromagnetic core is subjected to a cyclic magnetizing field $H$:

1. **Initial Magnetization Curve ($O \to a \to b$):** As $H$ increases from $0$, $B$ rises nonlinearly until all domains align at **saturation** ($B_{\text{sat}}$).
2. **Retentivity / Remanence ($B_r$):** Reducing $H$ back to $0$ leaves residual flux density $B = B_r > 0$ (permanent magnetization).
3. **Coercivity / Coercive Force ($H_c$):** Reversing $H$ to $-H_c$ is required to demagnetize the core back to $B = 0$.
4. **Hysteresis Loss:** The closed $B$-$H$ loop area $\oint H\,dB$ equals the **energy dissipated as heat per unit volume per cycle** ($w_h = \oint_{\text{loop}} \mathbf{H} \cdot d\mathbf{B}\ \text{J/m}^3$) due to irreversible domain-wall friction.

![Figure 8.3](./assets/Figure-8.3.png)
> *Figure 8.3: Ferromagnetic $B$-$H$ hysteresis loops comparing (a) a narrow, tall **soft magnetic material** loop (low coercivity $H_c$, low hysteresis loss, high $\mu_r$ for transformers/inductors) and (b) a wide, fat **hard magnetic material** loop (high remanence $B_r$, high coercivity $H_c$ for permanent magnets).*

### 8.3.7 Soft and hard magnetic materials

* **Soft Magnetic Materials:** High $\mu_r$, high saturation $B_{\text{sat}}$, **very low coercivity $H_c$**, and narrow hysteresis loop area—minimizing core losses in AC transformers, motors, and inductors (e.g., silicon steel, permalloy, soft $\text{MnZn}$ ferrite).
* **Hard Magnetic Materials:** **High remanence $B_r$**, **high coercivity $H_c$**, and large maximum energy product $(BH)_{\max}$—resisting demagnetization in permanent magnets, loudspeakers, and isolators (e.g., $\text{NdFeB}$, $\text{SmCo}_5$, Alnico, barium ferrite).

### 8.3.8 Curie temperature

The **Curie temperature** $T_C$ is the critical temperature above which thermal kinetic energy overcomes quantum exchange alignment, causing a ferromagnetic or ferrimagnetic material to lose its spontaneous domain magnetization and transition abruptly into a **paramagnetic** state (e.g., $T_C \approx 770^\circ\text{C}$ for iron, $358^\circ\text{C}$ for nickel, $1121^\circ\text{C}$ for cobalt).

---

## 8.4 Magnetic Boundary Conditions

Applying $\oiint_S \mathbf{B} \cdot d\mathbf{S} = 0$ to an infinitesimal Gaussian pillbox and $\oint_C \mathbf{H} \cdot d\mathbf{l} = I_{\text{enc}}$ to an infinitesimal rectangular Amperian loop straddling the interface between **Medium 1 ($\mu_1$)** and **Medium 2 ($\mu_2$)** carrying free surface current density $\mathbf{K}$ yields the magnetostatic boundary conditions:

### 8.4.1 Normal component of B

From $\oiint_S \mathbf{B} \cdot d\mathbf{S} = (B_{1n} - B_{2n})\,\Delta S + \mathcal{O}(\Delta h) = 0$, the normal component of magnetic flux density is **always continuous** across any boundary:

$$B_{1n} = B_{2n} \qquad \Longleftrightarrow \qquad \mu_1 H_{1n} = \mu_2 H_{2n}$$

### 8.4.2 Tangential component of H

From $\oint_C \mathbf{H} \cdot d\mathbf{l} = I_{\text{enc}} = K_n\,\Delta w$, the tangential component of magnetic field intensity jumps across a surface current sheet $\mathbf{K}$:

$$\mathbf{a}_{n21} \times (\mathbf{H}_1 - \mathbf{H}_2) = \mathbf{K} \qquad \Longleftrightarrow \qquad H_{1t} - H_{2t} = K \quad (\text{scalar magnitude})$$

where $\mathbf{a}_{n21}$ points from Medium 2 into Medium 1. At a **current-free interface** ($\mathbf{K} = \mathbf{0}$, valid whenever neither medium is an ideal superconductor/PEC at DC):

$$H_{1t} = H_{2t} \qquad \Longleftrightarrow \qquad \frac{B_{1t}}{\mu_1} = \frac{B_{2t}}{\mu_2}$$

### 8.4.3 Refraction of magnetic flux lines

At a current-free interface ($\mathbf{K} = \mathbf{0}$) between $\mu_1$ and $\mu_2$, let $\mathbf{B}_1, \mathbf{H}_1$ make angle $\theta_1$ with the interface normal and $\mathbf{B}_2, \mathbf{H}_2$ make angle $\theta_2$ with the normal. Dividing $H_{1t} = H_{2t}$ ($\frac{B_1}{\mu_1}\sin\theta_1 = \frac{B_2}{\mu_2}\sin\theta_2$) by $B_{1n} = B_{2n}$ ($B_1\cos\theta_1 = B_2\cos\theta_2$) gives the **law of magnetic flux refraction**:

$$\frac{\tan\theta_1}{\tan\theta_2} = \frac{\mu_1}{\mu_2} = \frac{\mu_{r1}}{\mu_{r2}}$$

* **Physical Meaning (Magnetic Flux Concentrating / Shielding):** When magnetic flux passes from air ($\mu_{r1} = 1$) into high-permeability iron ($\mu_{r2} \approx 5000$), $\tan\theta_2 = 5000\tan\theta_1 \implies \theta_2 \approx 90^\circ$ inside the iron, while external flux enters nearly perpendicular ($\theta_1 \approx 0^\circ$)—meaning high-$\mu_r$ cores **capture and channel** magnetic flux lines inside themselves!

![Figure 8.4](./assets/Figure-8.4.png)
> *Figure 8.4: Magnetostatic boundary conditions and flux refraction across an interface between Medium 1 ($\mu_1$) and high-permeability Medium 2 ($\mu_2 \gg \mu_1$), illustrating continuous normal flux $B_{1n} = B_{2n}$, tangential condition $\mathbf{a}_{n21} \times (\mathbf{H}_1 - \mathbf{H}_2) = \mathbf{K}$, and refraction law $\tan\theta_1 / \tan\theta_2 = \mu_1 / \mu_2$.*

---

## 8.5 Inductors and Inductance

### 8.5.1 Definition of inductance

Consider a closed conducting circuit of $N$ turns carrying steady current $I$ and linking total magnetic flux $\Lambda = N\Phi$ (**flux linkage**, SI unit: $\text{Wb}\cdot\text{turns}$). In a linear magnetic medium ($\mu = \text{const}$), $\Lambda$ is strictly proportional to $I$. The **self-inductance** $L$ is defined as:

$$L \triangleq \frac{\Lambda}{I} = \frac{N\Phi}{I} = \frac{1}{I}\iint_S \mathbf{B} \cdot d\mathbf{S} \qquad \left[\text{Wb/A} = \text{H (henry)}\right]$$

> [!important] Key Fact
> **Internal vs. External Inductance:** Total self-inductance $L = L_{\text{ext}} + L_{\text{int}}$ comprises **external inductance** $L_{\text{ext}}$ (from magnetic flux outside the conductor volume) plus **internal inductance** $L_{\text{int}}$ (from flux penetrating *inside* the conductor cross-section at DC/low frequencies, which vanishes at high frequencies due to the skin effect).

### 8.5.2 Self-inductance of solenoid, toroid, coaxial line

1. **Long Solenoid** ($N$ turns, length $l$, cross-sectional area $S$, core permeability $\mu$, $l \gg \sqrt{S}$):
   Interior field $B = \mu \frac{N I}{l}$, flux $\Phi = B S = \frac{\mu N I S}{l}$, flux linkage $\Lambda = N\Phi$:
   $$L = \frac{\Lambda}{I} = \frac{\mu N^2 S}{l}$$
2. **Toroid** ($N$ turns, core permeability $\mu$, rectangular cross-section of height $h$, inner radius $a$, outer radius $b$, mean radius $\rho_0 = (a+b)/2$):
   $$\Phi = \int_a^b \frac{\mu N I}{2\pi\rho}\,h\,d\rho = \frac{\mu N I h}{2\pi}\ln\left(\frac{b}{a}\right) \implies L = \frac{\mu N^2 h}{2\pi}\ln\left(\frac{b}{a}\right) \approx \frac{\mu N^2 S}{2\pi\rho_0} \quad (b - a \ll \rho_0)$$
3. **Coaxial Transmission Line** (length $l$, inner solid conductor radius $a$, thin outer sheath inner radius $b$, dielectric permeability $\mu$):
   * **External Inductance ($a < \rho < b$):** $\Phi_{\text{ext}} = \int_a^b \frac{\mu I}{2\pi\rho}\,l\,d\rho = \frac{\mu I l}{2\pi}\ln\left(\frac{b}{a}\right) \implies L'_{\text{ext}} = \frac{L_{\text{ext}}}{l} = \frac{\mu}{2\pi}\ln\left(\frac{b}{a}\right)\ \text{H/m}$.
   * **Internal Inductance of Solid Inner Wire ($0 \le \rho \le a$, uniform DC current):** Differential ring at $\rho$ links fraction $(\rho/a)^2$ of the wire's current, giving $d\Lambda_{\text{int}} = \left(\frac{\rho^2}{a^2}\right)\left(\frac{\mu I \rho}{2\pi a^2}\,l\,d\rho\right) \implies L'_{\text{int}} = \frac{\mu}{8\pi}\ \text{H/m}$ (independent of wire radius $a$!).

### 8.5.3 Inductance of two-wire transmission line

For two parallel cylindrical wires each of radius $a$ separated by center-to-center spacing $D$ ($D > 2a$) in a homogeneous medium of permeability $\mu$:

$$L'_{\text{ext}} = \frac{\mu}{\pi}\operatorname{arcosh}\left(\frac{D}{2a}\right) \approx \frac{\mu}{\pi}\ln\left(\frac{D}{a}\right) \quad (D \gg 2a), \qquad L'_{\text{total}} = L'_{\text{ext}} + 2\left(\frac{\mu}{8\pi}\right) = \frac{\mu}{\pi}\left[\ln\left(\frac{D}{a}\right) + \frac{1}{4}\right] \quad \left[\text{H/m}\right]$$

*(Notice the exact high-frequency electromagnetic identity $L'_{\text{ext}} C' = \mu\varepsilon = \frac{1}{v_p^2}$ shared by coaxial, two-wire, and parallel-plate transmission lines!)*

### 8.5.4 Mutual inductance

Given two magnetically coupled circuits $C_1$ (carrying $I_1$, $N_1$ turns) and $C_2$ (carrying $I_2$, $N_2$ turns), let $\Phi_{12}$ be the magnetic flux produced by $I_1$ that threads each turn of $C_2$. The **mutual inductance** $M_{12}$ is:

$$M_{12} \triangleq \frac{N_2 \Phi_{12}}{I_1} = \frac{\Lambda_{12}}{I_1}, \qquad M_{21} \triangleq \frac{N_1 \Phi_{21}}{I_2} = \frac{\Lambda_{21}}{I_2}$$

By reciprocity (Neumann's formula below), $M_{12} = M_{21} = M$ in any linear medium, bounded by the coupling coefficient $k = \dfrac{M}{\sqrt{L_1 L_2}} \in [0, 1]$.

### 8.5.5 Series and parallel inductors

1. **Series Connection of Two Coupled Inductors ($L_1, L_2$, mutual inductance $M$):**
   * **Series-Aiding** (fluxes add in same direction): $L_{\text{eq}} = L_1 + L_2 + 2M$.
   * **Series-Opposing** (fluxes oppose): $L_{\text{eq}} = L_1 + L_2 - 2M$.
2. **Parallel Connection of Two Coupled Inductors:**
   $$L_{\text{eq}} = \frac{L_1 L_2 - M^2}{L_1 + L_2 \mp 2M}$$
   *(where $-$ applies to parallel-aiding and $+$ applies to parallel-opposing; when $M = 0$, $L_{\text{eq}}^{-1} = L_1^{-1} + L_2^{-1}$).*

### 8.5.6 Neumann's formula

Expressing $\Phi_{12} = \iint_{S_2} \mathbf{B}_1 \cdot d\mathbf{S}_2 = \oint_{C_2} \mathbf{A}_1 \cdot d\mathbf{l}_2$ and substituting $\mathbf{A}_1(\mathbf{r}_2) = \dfrac{\mu_0 I_1}{4\pi}\oint_{C_1} \dfrac{d\mathbf{l}_1}{R_{12}}$ yields **Neumann's formula** for mutual inductance between two filamentary loops $C_1$ and $C_2$:

$$M_{12} = M_{21} = \frac{\mu_0}{4\pi} \oint_{C_2} \oint_{C_1} \frac{d\mathbf{l}_1 \cdot d\mathbf{l}_2}{|\mathbf{r}_2 - \mathbf{r}_1|}$$

Neumann's formula immediately proves $M_{12} = M_{21}$ because $d\mathbf{l}_1 \cdot d\mathbf{l}_2$ and $|\mathbf{r}_2 - \mathbf{r}_1|$ are completely symmetric with respect to indices $1$ and $2$.

---


![Figure 8.7](./assets/Figure-8.7.png)
> *Figure 8.7: Inductor geometries for self-inductance $L$ and mutual inductance $M$: long solenoid, toroid, coaxial cable, and coupled coils.*

## 8.6 Magnetic Energy

### 8.6.1 Energy stored in an inductor

Increasing the current in an inductor of self-inductance $L$ from $0$ to $I$ against the induced back-EMF $v_L = L\frac{di}{dt}$ requires total energy input:

$$W_M = \int_0^t v_L i\,dt = \int_0^I L i\,di = \frac{1}{2} L I^2 = \frac{1}{2} \Lambda I = \frac{\Lambda^2}{2L} \qquad \left[\text{J}\right]$$

For two coupled inductors carrying currents $I_1$ and $I_2$: $W_M = \frac{1}{2}L_1 I_1^2 + \frac{1}{2}L_2 I_2^2 \pm M I_1 I_2$.

### 8.6.2 Magnetic energy density

Rewriting $W_M = \frac{1}{2}I \Phi = \frac{1}{2}I \oint_C \mathbf{A} \cdot d\mathbf{l} = \frac{1}{2}\iiint_v (\mathbf{J} \cdot \mathbf{A})\,dv$ and substituting $\mathbf{J} = \nabla \times \mathbf{H}$, the vector identity $\nabla \cdot (\mathbf{A} \times \mathbf{H}) = \mathbf{H} \cdot (\nabla \times \mathbf{A}) - \mathbf{A} \cdot (\nabla \times \mathbf{H})$, and $\mathbf{B} = \nabla \times \mathbf{A}$ yields:

$$W_M = \frac{1}{2} \iiint_{\text{all space}} \mathbf{B} \cdot \mathbf{H}\,dv = \iiint_{\text{all space}} w_M\,dv$$

where the **magnetostatic energy density** $w_M$ in a linear medium ($\mathbf{B} = \mu\mathbf{H}$) is:

$$w_M = \frac{1}{2} \mathbf{B} \cdot \mathbf{H} = \frac{1}{2}\mu H^2 = \frac{B^2}{2\mu} \qquad \left[\text{J/m}^3\right]$$

### 8.6.3 Energy in a magnetic system

In a nonlinear ferromagnetic material, incremental magnetic energy density supplied by a current source is $dw_M = \mathbf{H} \cdot d\mathbf{B}$, so total stored/supplied magnetic energy density along the $B$-$H$ curve is $w_M = \int_0^B \mathbf{H} \cdot d\mathbf{B}$.

---

## 8.7 Magnetic Circuits

In transformers, inductors, relays, and rotating machines, high-permeability cores ($\mu_r \gg 1$) confine almost all magnetic flux inside closed core paths, enabling lumped **magnetic circuit analysis** completely analogous to DC resistive circuits.

### 8.7.1 Magnetomotive force and reluctance

Consider a closed magnetic core segment of mean path length $l$, uniform cross-sectional area $S$, and permeability $\mu$ excited by a coil of $N$ turns carrying current $I$:

1. By Ampere's circuital law, $\oint_C \mathbf{H} \cdot d\mathbf{l} = H l = N I \triangleq \mathcal{F}$, where $\mathcal{F} = N I$ (SI unit: $\text{A}\cdot\text{turns}$) is the **magnetomotive force (MMF)**.
2. Relating field intensity $H = \frac{B}{\mu} = \frac{\Phi}{\mu S}$ gives **Hopkinson's law** (Ohm's law for magnetic circuits):
   $$\mathcal{F} = N I = \Phi \left(\frac{l}{\mu S}\right) = \Phi \mathcal{R}$$
3. The **magnetic reluctance** $\mathcal{R}$ (and its reciprocal **permeance** $\mathcal{P} = 1/\mathcal{R}$) is:
   $$\mathcal{R} \triangleq \frac{l}{\mu S} = \frac{l}{\mu_0 \mu_r S} \qquad \left[\text{A}\cdot\text{turns/Wb} = \text{H}^{-1}\right]$$

### 8.7.2 Analogy with electric circuits

| Electric Circuit Quantity | Formula & SI Unit | Magnetic Circuit Analogue | Formula & SI Unit |
| :--- | :--- | :--- | :--- |
| **Electromotive Force (EMF)** $V$ | $\oint \mathbf{E}\cdot d\mathbf{l}$ ($\text{V}$) | **Magnetomotive Force (MMF)** $\mathcal{F}$ | $N I = \oint \mathbf{H}\cdot d\mathbf{l}$ ($\text{A}\cdot\text{t}$) |
| **Electric Current** $I$ | $\iint \mathbf{J}\cdot d\mathbf{S}$ ($\text{A}$) | **Magnetic Flux** $\Phi$ | $\iint \mathbf{B}\cdot d\mathbf{S}$ ($\text{Wb}$) |
| **Current Density** $\mathbf{J}$ | $\sigma\mathbf{E}$ ($\text{A/m}^2$) | **Magnetic Flux Density** $\mathbf{B}$ | $\mu\mathbf{H}$ ($\text{T} = \text{Wb/m}^2$) |
| **Conductivity** $\sigma$ | $\text{S/m}$ | **Permeability** $\mu$ | $\text{H/m}$ |
| **Electrical Resistance** $R$ | $R = \dfrac{l}{\sigma S}$ ($\Omega$) | **Magnetic Reluctance** $\mathcal{R}$ | $\mathcal{R} = \dfrac{l}{\mu S}$ ($\text{H}^{-1}$) |
| **Ohm's Law & KVL / KCL** | $V = I R$, $\sum V = 0$, $\sum I = 0$ | **Hopkinson's Law & Flux Laws** | $\mathcal{F} = \Phi\mathcal{R}$, $\sum\mathcal{F} = \sum\Phi\mathcal{R}$, $\sum\Phi = 0$ |

> [!warning] Common Pitfall
> **Physical Differences Between Electric and Magnetic Circuits:** Unlike electric current, magnetic flux $\Phi$ does **not** involve physical flow of particles and generates **zero steady DC power dissipation** ($I^2 R$ has no DC analogue $\Phi^2\mathcal{R}$). Furthermore, ferromagnetic reluctance $\mathcal{R}(\Phi)$ is nonlinear and air is not a perfect magnetic insulator (causing leakage and fringing).

### 8.7.3 Series and parallel magnetic circuits

* **Series Magnetic Path:** Same flux $\Phi$ passes through consecutive sections of lengths $l_k$, areas $S_k$, and permeabilities $\mu_k$:
  $$\mathcal{R}_{\text{eq}} = \sum_{k=1}^{n} \mathcal{R}_k = \sum_{k=1}^{n} \frac{l_k}{\mu_k S_k}, \qquad \mathcal{F} = N I = \Phi \mathcal{R}_{\text{eq}}$$
* **Parallel Magnetic Path:** Branch flux divides inversely proportional to branch reluctances ($\Phi = \Phi_1 + \Phi_2$, $\Phi_1\mathcal{R}_1 = \Phi_2\mathcal{R}_2$), with $\mathcal{R}_{\text{eq}}^{-1} = \sum \mathcal{R}_k^{-1}$.

### 8.7.4 Air gaps and fringing

Cutting a narrow **air gap** of length $l_g$ in a ferromagnetic core introduces a high-reluctance air segment $\mathcal{R}_g = \dfrac{l_g}{\mu_0 S_g}$:

* **Fringing Effect:** Because air has $\mu_r = 1$, magnetic flux lines bulge outward slightly as they cross the air gap, increasing the effective cross-sectional area $S_g$ of the gap (commonly approximated by adding $l_g$ to each transverse core dimension: $S_g \approx (w + l_g)(d + l_g)$).
* **Dominance of Air-Gap Reluctance:** Even when $l_g \ll l_{\text{core}}$, because $\mu_{\text{core}} \gg \mu_0$, $\mathcal{R}_g$ typically dominates total reluctance ($\mathcal{R}_g \gg \mathcal{R}_{\text{core}}$), linearizing the inductor's $B$-$H$ characteristic and storing almost all magnetic energy inside the air gap ($w_g = \frac{B^2}{2\mu_0} \gg w_{\text{core}} = \frac{B^2}{2\mu_0\mu_r}$)!

### 8.7.5 Core with air gap

For a toroidal or rectangular core of mean iron path length $l_c$, area $S$, and permeability $\mu = \mu_0\mu_r$ with a series air gap of length $l_g$ (neglecting fringing, $S_g = S$):

$$N I = H_c l_c + H_g l_g = \Phi\left(\frac{l_c}{\mu_0\mu_r S} + \frac{l_g}{\mu_0 S}\right) \implies \Phi = \frac{\mu_0 N I S}{l_g + l_c / \mu_r}, \qquad L = \frac{N^2}{\mathcal{R}_c + \mathcal{R}_g} = \frac{\mu_0 N^2 S}{l_g + l_c / \mu_r}$$

![Figure 8.5](./assets/Figure-8.5.png)
> *Figure 8.5: Magnetic circuit with a ferromagnetic core of mean length $l_c$ and narrow air gap $l_g$ showing flux fringing across the gap alongside its equivalent lumped reluctance circuit ($\mathcal{F} = NI$, $\mathcal{R}_c$, and $\mathcal{R}_g$).*

---

## 8.8 Force on Magnetic Materials

### 8.8.1 Force on a magnetic interface

By virtual work ($\mathbf{F}_m = -\nabla W_M\vert{}_{\Phi=\text{const}} = +\nabla W_M\vert{}_{I=\text{const}}$), a permeable core is always pulled **into** a region of stronger magnetic field (e.g., an iron plunger drawn into a solenoid coil) to reduce total magnetic reluctance and increase inductance.

### 8.8.2 Lifting force of electromagnets

Consider an electromagnet with two pole faces each of cross-sectional area $S$ separated from an iron armature by two narrow air gaps of length $x$ carrying uniform flux density $B$:

1. Total stored magnetic energy inside the two air gaps of total volume $v_{\text{gap}} = 2 S x$ is:
   $$W_M = w_M v_{\text{gap}} = \left(\frac{B^2}{2\mu_0}\right)(2 S x)$$
2. Applying virtual work at constant flux ($B = \text{const}$), the attractive lifting force exerted across the two pole faces ($A_{\text{total}} = 2S$) is:
   $$F = \left|\frac{\partial W_M}{\partial x}\right|_{B=\text{const}} = \frac{B^2 (2S)}{2\mu_0} = \frac{B^2 A_{\text{total}}}{2\mu_0} \qquad \left[\text{N}\right]$$
   Thus, the **magnetic tensile traction (lifting pressure)** per unit pole-face area is $P_m = \dfrac{F}{A} = \dfrac{B^2}{2\mu_0} = \frac{1}{2}\mu_0 H_g^2\ \left[\text{N/m}^2 = \text{Pa}\right]$.

![Figure 8.6](./assets/Figure-8.6.png)
> *Figure 8.6: Electromagnet lifting an iron armature across two air gaps of thickness $x$ and pole-face area $S$, illustrating uniform gap flux density $B$ and attractive lifting force $F = B^2 S / \mu_0$ across the two poles.*

### 8.8.3 Applications: relays, solenoids, magnetic levitation

1. **Electromagnetic Relays & Contactors:** Coil current $I$ creates flux across a hinged armature air gap, pulling the armature closed against a return spring to actuate isolated high-power electrical contacts.
2. **Linear Solenoid Actuators:** A movable ferromagnetic plunger inside a cylindrical coil experiences axial reluctance force $F_x = \frac{1}{2}I^2\frac{dL}{dx}$, converting electrical pulses into rapid linear mechanical strokes (valves, locks, fuel injectors).
3. **Magnetic Levitation (Maglev):** Uses either **electromagnetic suspension (EMS)** (feedback-controlled attractive electromagnets lifting a ferromagnetic rail) or **electrodynamic suspension (EDS)** (repulsive eddy currents induced in conducting guideways by moving superconducting magnets) to eliminate mechanical rolling friction.

---

![Figure 8.8](./assets/Figure-8.8.png)
> *Figure 8.8: Magnetic energy density $w_m = \frac{1}{2}\mu |\mathbf{H}|^2$ concentrated inside the air gap of a ferromagnetic C-core inductor.*


[[INDEX|← Syllabus]] | [[07-Magnetostatic-Fields|← Previous]] | [[09-Maxwells-Equations|Next →]]