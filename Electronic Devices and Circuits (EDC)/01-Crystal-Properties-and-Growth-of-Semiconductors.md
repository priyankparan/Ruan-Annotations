---
subject: "Solid State Electronic Devices"
topic: 1
status: figures-pending
tags:
  - ec
  - solid-state-electronic-devices
---

[[INDEX|← Syllabus]] | [[INDEX|← Previous]] | [[02-Atoms-Electrons-and-Quantum-Mechanics|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 1. Crystal Properties and Growth of Semiconductors

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Crystal Properties and Growth))
    Semiconductor Materials
      Conductors Insulators Semiconductors
      Elemental Si and Ge
      Compound GaAs InP GaN SiC
      Ternary and Quaternary Alloys
    Crystal Lattices
      Periodic Basis and Unit Cells
      14 Bravais Lattices
      SC BCC FCC Cubic Cells
      Diamond Zinc-Blende Wurtzite
      Packing Fraction and Atomic Density
    Planes and Directions
      Miller Indices
      Cubic Geometry
      Planar Surface Density
      Device Orientation Effects
    Atomic Bonding
      Covalent sp3
      Ionic and Metallic
      Van der Waals
      Mixed Polar Bonding
    Crystal Defects
      Point Vacancies Interstitials
      Line Dislocations
      Planar Stacking Faults
      Substitutional and Interstitial Impurities
    Bulk and Epitaxial Growth
      Purification
      Czochralski Float-Zone Bridgman
      Wafer Processing and Segregation
      VPE LPE MBE MOCVD
      Heteroepitaxy and Critical Thickness
```

---

## 1.1 Semiconductor Materials

Solid-state electronic and optoelectronic devices rely on crystalline solids whose electrical conductivity can be precisely engineered across several orders of magnitude through impurity doping, electric fields, optical excitation, or temperature variation.

### 1.1.1 Conductors, insulators, semiconductors

Solids are classified electrically by their room-temperature ($T = 300\text{ K}$) resistivity $\rho$ (or conductivity $\sigma = 1/\rho$) and by the energy separation $E_g$ between the highest occupied electronic states (valence band) and the lowest unoccupied electronic states (conduction band):

1. **Conductors (Metals):** Possess partially filled energy bands or overlapping valence and conduction bands ($E_g \le 0$). Free-electron concentrations are on the order of $10^{22}\text{–}10^{23}\text{ cm}^{-3}$, yielding extremely low resistivity ($\rho \sim 10^{-6}\text{–}10^{-5}\ \Omega\cdot\text{cm}$) that increases slightly with temperature due to enhanced lattice phonon scattering.
2. **Insulators:** Possess a completely filled valence band separated from an empty conduction band by a large forbidden energy gap ($E_g \gtrsim 4\text{ eV}$, such as $\text{SiO}_2$ with $E_g \approx 9\text{ eV}$ or diamond with $E_g \approx 5.5\text{ eV}$). Thermal energy at room temperature ($k_B T \approx 0.0259\text{ eV}$) is insufficient to excite appreciable carriers across the gap, resulting in very high resistivity ($\rho > 10^8\ \Omega\cdot\text{cm}$).
3. **Semiconductors:** Possess a moderate forbidden band gap ($0.1\text{ eV} \lesssim E_g \lesssim 4\text{ eV}$). At $T = 0\text{ K}$, pure semiconductors behave as insulators; at finite temperatures, thermal excitation promotes electrons into the conduction band and leaves behind mobile holes in the valence band. Their resistivity spans roughly $10^{-4}\ \Omega\cdot\text{cm}$ to $10^6\ \Omega\cdot\text{cm}$ and can be controlled over ten orders of magnitude by introducing controlled impurity concentrations.

![Figure 1.1](./assets/Figure-1.1.png)
> *Figure 1.1: Comparison of electrical resistivity ranges and qualitative energy band separations ($E_g$) across conductors, semiconductors, and insulators at $300\text{ K}$.*

| Material Class | Typical Resistivity $\rho$ ($\Omega\cdot\text{cm}$) | Band Gap $E_g$ ($\text{eV}$) | Dominant Carrier Mechanism | Representative Materials |
| :--- | :--- | :--- | :--- | :--- |
| **Conductors** | $10^{-6}\text{–}10^{-5}$ | $0$ (overlapping bands) | High-density free electron gas | $\text{Cu}, \text{Al}, \text{Au}, \text{Ag}$ |
| **Semiconductors** | $10^{-4}\text{–}10^{6}$ | $0.1\text{–}4.0$ | Thermally/optically/dopant-controlled electrons & holes | $\text{Si}, \text{Ge}, \text{GaAs}, \text{InP}, \text{GaN}, \text{SiC}$ |
| **Insulators** | $> 10^{8}$ | $> 4.0$ | Negligible free carriers; dielectric polarization | $\text{SiO}_2, \text{Si}_3\text{N}_4, \text{Al}_2\text{O}_3$ |

### 1.1.2 Elemental semiconductors (Si, Ge)

Elemental semiconductors belong to **Group IV** of the periodic table, where each atom possesses four valence electrons ($ns^2 np^2$) that form four tetrahedral covalent bonds with nearest neighbors:

* **Silicon ($\text{Si}$, $Z = 14$, $[\text{Ne}]3s^2 3p^2$):** The dominant material of microelectronics ($E_g = 1.12\text{ eV}$ at $300\text{ K}$, indirect band gap). Silicon offers a wider band gap than germanium (permitting device operation up to $\sim 150\text{–}200^\circ\text{C}$), natural abundance, high mechanical strength, and the unmatched ability to grow a thermally stable, electrically passivating native oxide ($\text{SiO}_2$) with ultra-low interface trap density.
* **Germanium ($\text{Ge}$, $Z = 32$, $[\text{Ar}]3d^{10} 4s^2 4p^2$):** Historically the material used for the first point-contact transistor ($E_g = 0.66\text{ eV}$ at $300\text{ K}$, indirect band gap). Germanium exhibits significantly higher bulk electron and hole mobilities than silicon, making it valuable in high-speed $\text{SiGe}$ heterojunction bipolar transistors (HBTs), strained-channel MOSFETs, and near-infrared photodetectors, though its small band gap leads to large intrinsic carrier concentration ($n_i \approx 2.0 \times 10^{13}\text{ cm}^{-3}$ at $300\text{ K}$) and high reverse leakage currents, and its native oxide ($\text{GeO}_2$) is water-soluble and thermally unstable.

### 1.1.3 Compound semiconductors (GaAs, InP, GaN, SiC)

Compound semiconductors combine elements from two or more groups of the periodic table—most commonly **III–V** (Groups III and V) and **IV–IV** (Group IV binary) compounds—to achieve direct band gaps, high carrier velocities, or wide band gaps unattainable in elemental $\text{Si}$ and $\text{Ge}$:

* **Gallium Arsenide ($\text{GaAs}$, III–V):** Features a direct band gap ($E_g = 1.424\text{ eV}$ at $300\text{ K}$) enabling efficient radiative recombination for LEDs and laser diodes, combined with a low electron effective mass ($m_e^* = 0.067 m_0$) that yields high low-field electron mobility ($\mu_n \approx 8500\text{ cm}^2/\text{V}\cdot\text{s}$) and transferred-electron (Gunn) negative differential mobility for microwave devices.
* **Indium Phosphide ($\text{InP}$, III–V):** Direct band gap ($E_g = 1.344\text{ eV}$ at $300\text{ K}$) with high peak electron drift velocity and lattice matching to ternary/quaternary alloys ($\text{InGaAs}$, $\text{InGaAsP}$) emitting at $1.3\text{ }\mu\text{m}$ and $1.55\text{ }\mu\text{m}$—the low-dispersion and minimum-attenuation windows of silica optical fibers.
* **Gallium Nitride ($\text{GaN}$, III–V wide-band-gap):** Wide direct band gap ($E_g = 3.4\text{ eV}$ in wurtzite phase at $300\text{ K}$), high critical breakdown electric field ($\mathcal{E}_c \approx 3.3\text{ MV/cm}$), high saturation velocity, and strong spontaneous/piezoelectric polarization that forms high-density two-dimensional electron gases (2DEGs) at $\text{AlGaN/GaN}$ interfaces for RF power amplifiers, high-voltage power switches, and blue/UV LEDs.
* **Silicon Carbide ($\text{SiC}$, IV–IV wide-band-gap):** Exists in multiple polytypes (most notably $4\text{H-SiC}$ with indirect $E_g = 3.26\text{ eV}$ and $6\text{H-SiC}$ with $E_g = 3.02\text{ eV}$). Combines a very high critical breakdown field ($\mathcal{E}_c \approx 2.5\text{–}3.0\text{ MV/cm}$), high thermal conductivity ($\kappa \approx 3.7\text{–}4.9\text{ W/cm}\cdot\text{K}$, exceeding copper), and the ability to form $\text{SiO}_2$ upon thermal oxidation, making it premier for high-voltage, high-temperature power MOSFETs and Schottky rectifiers.

### 1.1.4 Ternary and quaternary alloys

By substituting a fraction $x$ of atoms on one or both sublattices of a binary compound, **ternary** ($A_x B_{1-x} C$ or $A B_y C_{1-y}$) and **quaternary** ($A_x B_{1-x} C_y D_{1-y}$) solid-solution alloys are formed:

* **Ternary alloys** (e.g., $\text{Al}_x\text{Ga}_{1-x}\text{As}$, $\text{In}_x\text{Ga}_{1-x}\text{As}$, $\text{In}_x\text{Ga}_{1-x}\text{N}$, $\text{Si}_{1-x}\text{Ge}_x$) provide **one degree of freedom** ($x$), allowing continuous tuning of the band gap $E_g(x)$ or lattice constant $a(x)$, though $E_g$ and $a$ cannot be adjusted independently.
* **Quaternary alloys** (e.g., $\text{In}_{1-x}\text{Ga}_x\text{As}_y\text{P}_{1-y}$, $\text{Al}_x\text{Ga}_y\text{In}_{1-x-y}\text{P}$) provide **two independent compositional degrees of freedom** ($x$ and $y$). This enables **band-gap engineering at a fixed lattice constant**—for instance, matching the lattice parameter of an $\text{InP}$ or $\text{GaAs}$ substrate ($a_{\text{alloy}}(x,y) = a_{\text{sub}}$) while independently selecting the desired emission/absorption wavelength $E_g(x,y)$.

According to **Vegard's law**, the lattice constant of a random alloy varies linearly with composition:

$$a(A_x B_{1-x} C) = x\, a_{AC} + (1 - x)\, a_{BC}$$

Whereas the band gap typically exhibits a quadratic deviation quantified by an empirical **bowing parameter** $b$:

$$E_g(x) = x\, E_g(AC) + (1 - x)\, E_g(BC) - b\, x(1 - x)$$

> [!tip] Tip
> $\text{Al}_x\text{Ga}_{1-x}\text{As}$ is a uniquely convenient ternary system because $\text{GaAs}$ ($a = 5.6533\text{ \AA}$) and $\text{AlAs}$ ($a = 5.6611\text{ \AA}$) differ in lattice constant by less than $0.14\%$, allowing nearly lattice-matched heterojunctions across the entire composition range $0 \le x \le 1$.

### 1.1.5 Material properties relevant to devices

Selecting a semiconductor for a specific device function requires evaluating coupled structural, electronic, and thermal parameters:

| Property (at $300\text{ K}$) | $\text{Ge}$ | $\text{Si}$ | $\text{GaAs}$ | $\text{InP}$ | $4\text{H-SiC}$ | $\text{GaN}$ (Wurtzite) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Crystal Structure** | Diamond | Diamond | Zinc-blende | Zinc-blende | Hexagonal ($4\text{H}$) | Wurtzite ($2\text{H}$) |
| **Lattice Constant $a$ ($\text{\AA}$)** | $5.6579$ | $5.4310$ | $5.6533$ | $5.8687$ | $a=3.073,\ c=10.053$ | $a=3.189,\ c=5.185$ |
| **Band Gap $E_g$ ($\text{eV}$)** | $0.66$ (Indirect) | $1.12$ (Indirect) | $1.424$ (Direct) | $1.344$ (Direct) | $3.26$ (Indirect) | $3.40$ (Direct) |
| **Intrinsic Density $n_i$ ($\text{cm}^{-3}$)** | $2.0 \times 10^{13}$ | $1.0 \times 10^{10}$ | $2.1 \times 10^{6}$ | $1.3 \times 10^{7}$ | $\sim 5 \times 10^{-9}$ | $\sim 1.9 \times 10^{-10}$ |
| **Electron Mobility $\mu_n$ ($\text{cm}^2/\text{V}\cdot\text{s}$)** | $3900$ | $1400$ | $8500$ | $5400$ | $900$ ($\perp c$) | $1000\text{–}2000$ (2DEG) |
| **Hole Mobility $\mu_p$ ($\text{cm}^2/\text{V}\cdot\text{s}$)** | $1900$ | $450$ | $400$ | $200$ | $120$ | $30\text{–}200$ |
| **Relative Permittivity $\varepsilon_r$** | $16.2$ | $11.7$ | $12.9$ | $12.5$ | $9.7$ | $9.0$ |
| **Breakdown Field $\mathcal{E}_c$ ($\text{MV/cm}$)** | $\sim 0.1$ | $\sim 0.3$ | $\sim 0.4$ | $\sim 0.5$ | $\sim 2.8$ | $\sim 3.3$ |
| **Thermal Conductivity $\kappa$ ($\text{W/cm}\cdot\text{K}$)** | $0.58$ | $1.48$ | $0.55$ | $0.68$ | $3.7\text{–}4.9$ | $1.3\text{–}2.3$ |

---

## 1.2 Crystal Lattices

Solids are categorized structurally by the spatial range of atomic order: **amorphous** solids lack long-range periodic order, **polycrystalline** solids consist of small single-crystal grains separated by grain boundaries, and **single-crystalline** solids maintain uninterrupted three-dimensional periodicity across the entire wafer.

### 1.2.1 Periodic structures and unit cells

An ideal three-dimensional **crystal lattice** is an infinite periodic array of mathematical points generated by integer linear combinations of three non-coplanar **primitive translation vectors** $\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3$:

$$\mathbf{R} = n_1 \mathbf{a}_1 + n_2 \mathbf{a}_2 + n_3 \mathbf{a}_3, \qquad n_1, n_2, n_3 \in \mathbb{Z}$$

Every physical crystal structure is formed by attaching an identical group of one or more atoms—called the **basis**—to every mathematical lattice point:

$$\text{Crystal Structure} = \text{Space Lattice} + \text{Basis}$$

* **Unit Cell:** A finite volume that fills all space without gaps or overlaps when translated by integer multiples of its edge vectors.
* **Primitive Unit Cell:** The minimum-volume unit cell containing **exactly one lattice point** (with volume $V_p = |\mathbf{a}_1 \cdot (\mathbf{a}_2 \times \mathbf{a}_3)|$). The symmetric Wigner-Seitz cell is a special primitive cell constructed as the region closer to one lattice point than to any other.
* **Conventional Unit Cell:** A larger, higher-symmetry unit cell (such as a cube) chosen to reflect the macroscopic rotational symmetries of the crystal, containing $N_{\text{cell}} \ge 1$ lattice points.

### 1.2.2 Bravais lattices

In three dimensions, symmetry constraints on the edge lengths ($a, b, c$) and interaxial angles ($\alpha, \beta, \gamma$) restrict all possible periodic point arrays to **7 crystal systems** and **14 distinct Bravais lattices**, classified by centering type: primitive ($P$), body-centered ($I$), face-centered ($F$), and base-centered ($C$):

| Crystal System | Axial Lengths | Interaxial Angles | Bravais Lattice Types | Number of Lattices |
| :--- | :--- | :--- | :--- | :--- |
| **Cubic** | $a = b = c$ | $\alpha = \beta = \gamma = 90^\circ$ | $P, I, F$ | $3$ |
| **Tetragonal** | $a = b \ne c$ | $\alpha = \beta = \gamma = 90^\circ$ | $P, I$ | $2$ |
| **Orthorhombic** | $a \ne b \ne c$ | $\alpha = \beta = \gamma = 90^\circ$ | $P, C, I, F$ | $4$ |
| **Hexagonal** | $a = b \ne c$ | $\alpha = \beta = 90^\circ,\ \gamma = 120^\circ$ | $P$ | $1$ |
| **Rhombohedral (Trigonal)** | $a = b = c$ | $\alpha = \beta = \gamma \ne 90^\circ$ | $P$ ($R$) | $1$ |
| **Monoclinic** | $a \ne b \ne c$ | $\alpha = \gamma = 90^\circ \ne \beta$ | $P, C$ | $2$ |
| **Triclinic** | $a \ne b \ne c$ | $\alpha \ne \beta \ne \gamma \ne 90^\circ$ | $P$ | $1$ |

### 1.2.3 Cubic lattices: simple, body-centered, face-centered

Most primary semiconductors crystallize in lattices derived from the cubic system with lattice constant $a$:

1. **Simple Cubic (SC / $P$):** Lattice points reside solely at the $8$ cube corners. Each corner is shared by $8$ adjacent cells, giving $N_{\text{cell}} = 8 \times \frac{1}{8} = 1$ lattice point per cell. Nearest-neighbor distance is $d_{\text{nn}} = a$ and coordination number (number of nearest neighbors) is $Z_c = 6$.
2. **Body-Centered Cubic (BCC / $I$):** Lattice points reside at the $8$ cube corners plus $1$ point at the body center $(\frac{1}{2}, \frac{1}{2}, \frac{1}{2})$, giving $N_{\text{cell}} = 8 \times \frac{1}{8} + 1 = 2$ lattice points per cell. Atoms touch along the body diagonal of length $\sqrt{3}a$, so $d_{\text{nn}} = \frac{\sqrt{3}}{2}a$ and $Z_c = 8$.
3. **Face-Centered Cubic (FCC / $F$):** Lattice points reside at the $8$ cube corners plus the centers of the $6$ faces, giving $N_{\text{cell}} = 8 \times \frac{1}{8} + 6 \times \frac{1}{2} = 4$ lattice points per cell. Atoms touch along the face diagonal of length $\sqrt{2}a$, so $d_{\text{nn}} = \frac{\sqrt{2}}{2}a$ and $Z_c = 12$.

![Figure 1.2](./assets/Figure-1.2.png)
> *Figure 1.2: Conventional unit cells of (a) simple cubic (SC), (b) body-centered cubic (BCC), and (c) face-centered cubic (FCC) Bravais lattices showing corner, body-center, and face-center lattice sites.*

### 1.2.4 Diamond lattice

Elemental $\text{Si}$, $\text{Ge}$, diamond-phase $\text{C}$, and gray tin ($\alpha\text{-Sn}$) crystallize in the **diamond cubic structure**. The diamond lattice is **not** a Bravais lattice by itself; rather, it consists of an **FCC Bravais lattice** with a **two-atom identical basis** located at fractional coordinates:

$$\mathbf{r}_1 = (0, 0, 0), \qquad \mathbf{r}_2 = \left(\frac{1}{4}, \frac{1}{4}, \frac{1}{4}\right)$$

Equivalently, the diamond structure can be visualized as two interpenetrating FCC sublattices displaced from one another by one-quarter of the main body diagonal, $\frac{a}{4}(\hat{\mathbf{x}} + \hat{\mathbf{y}} + \hat{\mathbf{z}})$:

* **Atoms per conventional cell:** $4\text{ (from FCC)} \times 2\text{ (basis)} = 8\text{ atoms}$.
* **Coordination number:** $Z_c = 4$ (each atom is tetrahedrally bonded to four nearest neighbors from the other sublattice).
* **Nearest-neighbor bond length:** Since nearest neighbors lie at $(0,0,0)$ and $(\frac{a}{4}, \frac{a}{4}, \frac{a}{4})$,

$$d_{\text{nn}} = \sqrt{\left(\frac{a}{4}\right)^2 + \left(\frac{a}{4}\right)^2 + \left(\frac{a}{4}\right)^2} = \frac{\sqrt{3}}{4}a$$

### 1.2.5 Zinc-blende and wurtzite structures

* **Zinc-Blende (Sphalerite) Structure:** Adopted by cubic III–V and II–VI semiconductors ($\text{GaAs}$, $\text{InP}$, $\text{AlAs}$, $\text{GaP}$, $\text{ZnSe}$, $3\text{C-SiC}$). It shares the exact tetrahedral geometry of the diamond lattice (an FCC Bravais lattice with a two-atom basis), except that the two basis atoms are **chemically distinct** (e.g., Group III cation at $(0,0,0)$ and Group V anion at $(\frac{1}{4}, \frac{1}{4}, \frac{1}{4})$). Consequently, the zinc-blende crystal lacks inversion symmetry, giving rise to piezoelectricity and linear electro-optic (Pockels) effects.
* **Wurtzite Structure:** Adopted by wide-band-gap nitrides and II–VI compounds ($\text{GaN}$, $\text{AlN}$, $\text{InN}$, $\text{ZnO}$, $\text{CdS}$). It is based on a **hexagonal Bravais lattice** ($a = b \ne c$, $\gamma = 120^\circ$) with a four-atom basis (two cations and two anions per primitive hexagonal cell). Each atom remains tetrahedrally coordinated ($Z_c = 4$), but the stacking sequence of close-packed atomic bilayers along the $[0001]$ ($c$-axis) is $\text{ABABAB}\dots$, whereas zinc-blende stacks along $[111]$ as $\text{ABCABC}\dots$. Lack of inversion symmetry along the $c$-axis produces strong macroscopic **spontaneous polarization** in $\text{GaN}$ and $\text{AlN}$.

![Figure 1.3](./assets/Figure-1.3.png)
> *Figure 1.3: Crystal unit cells of (a) the diamond / zinc-blende structure showing the two interpenetrating FCC sublattices offset by $(a/4, a/4, a/4)$ and tetrahedral bonding, and (b) the hexagonal wurtzite structure showing the $a$ and $c$ lattice parameters.*

### 1.2.6 Packing fraction and atomic density

Modeling atoms as hard spheres of radius $R = d_{\text{nn}}/2$ touching along nearest-neighbor directions, the **atomic packing fraction (APF)** is the ratio of the volume occupied by the spheres within a unit cell to the total unit-cell volume $V_{\text{cell}}$:

$$\text{APF} = \frac{N_{\text{atoms}} \cdot \frac{4}{3}\pi R^3}{V_{\text{cell}}}$$

1. **Simple Cubic:** $N_{\text{atoms}} = 1$, $R = a/2$:

$$\text{APF}_{\text{SC}} = \frac{1 \cdot \frac{4}{3}\pi (a/2)^3}{a^3} = \frac{\pi}{6} \approx 0.5236 \quad (52.4\%)$$

2. **Body-Centered Cubic:** $N_{\text{atoms}} = 2$, $R = \frac{\sqrt{3}}{4}a$:

$$\text{APF}_{\text{BCC}} = \frac{2 \cdot \frac{4}{3}\pi \left(\frac{\sqrt{3}}{4}a\right)^3}{a^3} = \frac{\sqrt{3}\pi}{8} \approx 0.6802 \quad (68.0\%)$$

3. **Face-Centered Cubic:** $N_{\text{atoms}} = 4$, $R = \frac{\sqrt{2}}{4}a$:

$$\text{APF}_{\text{FCC}} = \frac{4 \cdot \frac{4}{3}\pi \left(\frac{\sqrt{2}}{4}a\right)^3}{a^3} = \frac{\sqrt{2}\pi}{6} \approx 0.7405 \quad (74.0\%)$$

4. **Diamond / Zinc-Blende:** $N_{\text{atoms}} = 8$, $d_{\text{nn}} = \frac{\sqrt{3}}{4}a \implies R = \frac{\sqrt{3}}{8}a$:

$$\text{APF}_{\text{diamond}} = \frac{8 \cdot \frac{4}{3}\pi \left(\frac{\sqrt{3}}{8}a\right)^3}{a^3} = \frac{\sqrt{3}\pi}{16} \approx 0.3401 \quad (34.0\%)$$

> [!important] Key Fact
> The diamond and zinc-blende lattices have a low packing fraction of **34.0%** (less than half of close-packed FCC), leaving substantial open interstitial volume through which dopant atoms can diffuse or implanted ions can channel.

The **volumetric atomic density** $N$ ($\text{atoms/cm}^3$) and **mass density** $\rho_m$ ($\text{g/cm}^3$) follow directly from the unit cell:

$$N = \frac{N_{\text{atoms}}}{V_{\text{cell}}} = \frac{8}{a^3}\ \text{(for diamond/zinc-blende)}, \qquad \rho_m = \frac{\sum_{i=1}^{N_{\text{atoms}}} M_i}{N_A \, V_{\text{cell}}}$$

where $M_i$ is the atomic weight ($\text{g/mol}$) and $N_A = 6.022 \times 10^{23}\text{ mol}^{-1}$ is Avogadro's number.

| Lattice Type | Atoms per Conventional Cell | Coordination Number $Z_c$ | Nearest-Neighbor Distance $d_{\text{nn}}$ | Atomic Radius $R$ | Packing Fraction |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Simple Cubic (SC)** | $1$ | $6$ | $a$ | $a/2$ | $\pi/6 \approx 0.524$ |
| **Body-Centered Cubic (BCC)** | $2$ | $8$ | $(\sqrt{3}/2)a$ | $(\sqrt{3}/4)a$ | $\sqrt{3}\pi/8 \approx 0.680$ |
| **Face-Centered Cubic (FCC)** | $4$ | $12$ | $(\sqrt{2}/2)a$ | $(\sqrt{2}/4)a$ | $\sqrt{2}\pi/6 \approx 0.740$ |
| **Diamond / Zinc-Blende** | $8$ | $4$ | $(\sqrt{3}/4)a$ | $(\sqrt{3}/8)a$ | $\sqrt{3}\pi/16 \approx 0.340$ |

---

## 1.3 Crystal Planes and Directions

Because crystalline semiconductors are anisotropic, electronic transport, chemical etch rates, oxidation velocities, and interface state densities depend strongly on the crystallographic orientation of the wafer surface and current flow direction.

### 1.3.1 Miller indices

**Miller indices** $(hkl)$ provide a standardized integer notation for crystallographic planes:

1. **Identify axial intercepts:** Determine the intercepts $(x_1, y_1, z_1)$ of the plane along the three crystal axes in multiples of the lattice constants $(a, b, c)$. If a plane is parallel to an axis, its intercept is $\infty$. (If the plane passes through the origin, translate the origin by one lattice vector to a parallel equivalent plane.)
2. **Take reciprocals:** Compute the reciprocals $\left(\frac{1}{x_1}, \frac{1}{y_1}, \frac{1}{z_1}\right)$, where $\frac{1}{\infty} = 0$.
3. **Clear fractions:** Multiply all three reciprocals by their lowest common multiple to obtain the smallest set of integers $(h, k, l)$. Negative integers are denoted with an overbar, e.g., $(\bar{1}00)$.

**Standard Crystallographic Bracket Conventions:**
* **$(hkl)$:** A specific single crystallographic plane.
* **$\{hkl\}$:** The family of all symmetrically equivalent planes (e.g., $\{100\} = \{(100), (010), (001), (\bar{1}00), (0\bar{1}0), (00\bar{1})\}$ in a cubic crystal).
* **$[uvw]$:** A specific crystallographic direction vector $\mathbf{d} = u\mathbf{a}_1 + v\mathbf{a}_2 + w\mathbf{a}_3$ reduced to smallest integers (without taking reciprocals).
* **$\langle uvw \rangle$:** The family of all symmetrically equivalent directions.

*(Note: For hexagonal crystals such as wurtzite $\text{GaN}$ and $4\text{H-SiC}$, four-index **Miller-Bravais indices** $(hkil)$ are used where $i = -(h + k)$ so that symmetry-equivalent planes exhibit obvious index permutations.)*

### 1.3.2 Planes and directions in cubic crystals

In cubic crystals ($\mathbf{a}_1 = a\hat{\mathbf{x}},\ \mathbf{a}_2 = a\hat{\mathbf{y}},\ \mathbf{a}_3 = a\hat{\mathbf{z}}$), the orthogonal geometry yields exact algebraic relationships:

1. **Perpendicularity of $[hkl]$ to $(hkl)$:** A plane $(hkl)$ has equation $\frac{hx}{a} + \frac{ky}{a} + \frac{lz}{a} = 1$, whose surface normal vector is $\mathbf{n} = h\hat{\mathbf{x}} + k\hat{\mathbf{y}} + l\hat{\mathbf{z}}$. Thus, in cubic lattices, the direction $[hkl]$ is always perpendicular to the plane $(hkl)$.
2. **Angle $\theta$ between two directions $[u_1 v_1 w_1]$ and $[u_2 v_2 w_2]$ (or normals $(h_1 k_1 l_1)$ and $(h_2 k_2 l_2)$):**

$$\cos\theta = \frac{u_1 u_2 + v_1 v_2 + w_1 w_2}{\sqrt{u_1^2 + v_1^2 + w_1^2}\sqrt{u_2^2 + v_2^2 + w_2^2}}$$

3. **Interplanar spacing $d_{hkl}$ between adjacent parallel $(hkl)$ planes:**

$$d_{hkl} = \frac{a}{\sqrt{h^2 + k^2 + l^2}}$$

![Figure 1.4](./assets/Figure-1.4.png)
> *Figure 1.4: Principal low-index cubic crystal planes—$(100)$, $(110)$, and $(111)$—with their corresponding normal direction vectors $[100]$, $[110]$, and $[111]$ inside a cubic unit cell.*

### 1.3.3 Surface density of atoms on a plane

The **planar (surface) atomic density** $N_s$ ($\text{atoms/cm}^2$) on a crystallographic plane $(hkl)$ is the effective number of atoms centered *strictly on* that planar section divided by the area $A_{\text{plane}}$ of that section within the unit cell:

$$N_s(hkl) = \frac{N_{\text{atoms on plane}}}{A_{\text{plane}}}$$

For the diamond lattice (such as $\text{Si}$ with lattice constant $a$):

* **$(100)$ plane:** The square face of area $a^2$ contains $4$ corner atoms (each contributing $\frac{1}{4}$ to the square) plus $1$ face-centered atom (contributing $1$), giving $N_{\text{atoms}} = 4\left(\frac{1}{4}\right) + 1 = 2$ atoms (note that the interior basis atoms at $z = a/4$ and $z = 3a/4$ do not lie on the $z = 0$ plane):

$$N_s(100) = \frac{2}{a^2}$$

* **$(110)$ plane:** Slices diagonally across the cube with dimensions $a \times \sqrt{2}a$ ($A = \sqrt{2}a^2$). It intersects $4$ corners ($4 \times \frac{1}{4} = 1$), $2$ face centers ($2 \times \frac{1}{2} = 1$), and $2$ interior basis atoms fully lying on the diagonal plane ($2 \times 1 = 2$), giving $N_{\text{atoms}} = 4$:

$$N_s(110) = \frac{4}{\sqrt{2}a^2} = \frac{2\sqrt{2}}{a^2} \approx \frac{2.828}{a^2}$$

* **$(111)$ plane:** Forms an equilateral triangle of side $\sqrt{2}a$ and area $A = \frac{\sqrt{3}}{4}(\sqrt{2}a)^2 = \frac{\sqrt{3}}{2}a^2$. On a single $(111)$ bilayer sheet, $3$ corner atoms each contribute $\frac{1}{6}$ and $3$ face-centered atoms each contribute $\frac{1}{2}$, yielding $N_{\text{atoms}} = 3\left(\frac{1}{6}\right) + 3\left(\frac{1}{2}\right) = 2$ atoms (or $4$ atoms if counting both closely spaced sheets of a $\{111\}$ double layer):

$$N_s(111) = \frac{2}{\frac{\sqrt{3}}{2}a^2} = \frac{4}{\sqrt{3}a^2} \approx \frac{2.309}{a^2}$$

### 1.3.4 Importance of crystal orientation for devices

1. **MOSFET Interface Quality ($\text{Si}(100)$ vs. $\text{Si}(111)$):** $\text{Si}(100)$ has the lowest surface density of unsatisfied dangling bonds per unit area among standard wafer planes, resulting in an interface trap density ($D_{it}$) roughly an order of magnitude lower than $\text{Si}(111)$ after thermal oxidation. Consequently, virtually all CMOS integrated circuits are fabricated on **$(100)$ silicon wafers**.
2. **Bipolar Transistors ($\text{Si}(111)$):** Historically favored for discrete BJTs because $(111)$ planes facilitate uniform planar alloying and epitaxial growth without interface-trap sensitivity.
3. **Anisotropic Wet Etching:** Alkaline etchants (such as $\text{KOH}$ and $\text{TMAH}$) etch $\text{Si}(100)$ up to $100\times$ faster than densely packed $\{111\}$ planes, enabling self-terminating V-grooves, MEMS diaphragms, and isolation trenches bounded by $\{111\}$ sidewalls angled at $54.74^\circ$ to the $(100)$ surface.
4. **Carrier Mobility & FinFET Sidewalls:** Electron mobility in inversion layers is highest on $(100)$ surfaces, whereas hole mobility is substantially higher on $(110)$ surfaces (used on vertical FinFET sidewalls).
5. **Wafer Cleaving:** Zinc-blende crystals ($\text{GaAs}$, $\text{InP}$) cleave naturally along nonpolar $\{110\}$ planes (providing atomically flat laser diode resonator mirrors), whereas diamond-cubic $\text{Si}$ cleaves along $\{111\}$ planes.

---

## 1.4 Atomic Bonding

The cohesive forces holding atoms together in a crystal determine its band gap, elastic constants, melting temperature, and dielectric properties.

### 1.4.1 Covalent bonding

In Group IV elemental semiconductors ($\text{Si}$, $\text{Ge}$, diamond), each atom has four valence electrons in $ns^2 np^2$ orbitals. As atoms approach one another, one $s$ and three $p$ atomic orbitals hybridize into **four equivalent $sp^3$ hybrid orbitals** directed toward the vertices of a regular tetrahedron at mutual bond angles of $109.47^\circ$.

Each atom shares one electron with each of its four nearest neighbors, forming **four directional electron-pair covalent bonds** that complete an outer octet ($8$ valence electrons) around every atom. Because valence electrons are tightly localized within the shared bond orbitals, breaking a bond requires substantial energy ($E_g$), explaining why covalently bonded crystals are hard, brittle, high-melting-point solids that behave as insulators at $T = 0\text{ K}$.

### 1.4.2 Ionic and metallic bonding

* **Ionic Bonding:** Occurs when atoms with large electronegativity differences (e.g., Group I alkali metals and Group VII halogens such as $\text{NaCl}$, or strongly polar II–VI compounds) transfer valence electrons completely from the electropositive cation to the electronegative anion. The crystal is bound by isotropic electrostatic Coulomb attraction between oppositely charged closed-shell ions, creating wide band gaps and strong optical phonon coupling.
* **Metallic Bonding:** Occurs in metals ($\text{Cu}$, $\text{Al}$, $\text{Au}$) where weakly bound outer valence electrons delocalize completely into a shared, mobile "electron sea" surrounding a periodic lattice of positive ion cores. Because the valence electrons are free to move under any infinitesimal electric field, metals exhibit high electrical and thermal conductivity as well as mechanical ductility.

### 1.4.3 Van der Waals bonding

**Van der Waals (dispersion) bonding** arises from weak, short-range dipole-dipole attraction between fluctuating instantaneous electric dipoles in neutral atoms or molecules (scaling as $U(r) \propto -1/r^6$). While negligible in 3D covalent semiconductors, van der Waals forces bind adjacent atomic layers in **two-dimensional (2D) layered semiconductors** such as graphene, $\text{MoS}_2$, $\text{WS}_2$, and hexagonal boron nitride ($\text{h-BN}$), allowing atomically thin layers to be exfoliated or stacked without dangling bonds.

### 1.4.4 Mixed bonding in compound semiconductors

Binary III–V ($\text{GaAs}$, $\text{InP}$, $\text{GaN}$) and II–VI ($\text{ZnSe}$, $\text{CdTe}$) semiconductors exhibit **mixed covalent-ionic bonding**. Because the Group V or VI anion is more electronegative than the Group III or II cation, the shared $sp^3$ electron pair spends slightly more time near the anion, creating a partial static charge transfer ($\text{Ga}^{+\delta}\text{As}^{-\delta}$).

As the electronegativity difference $\Delta\chi$ increases across the sequence $\text{Ge} \to \text{GaAs} \to \text{ZnSe} \to \text{CuBr}$ (all isoelectronic with $8$ valence electrons per atom pair):
* The **ionicity fraction** $f_i$ increases.
* The Coulomb potential difference between cation and anion sites widens the **band gap $E_g$** ($0.66\text{ eV} \to 1.42\text{ eV} \to 2.70\text{ eV} \to 3.0\text{ eV}$).
* Polar optical phonon scattering increases, affecting high-field carrier transport.

![Figure 1.5](./assets/Figure-1.5.png)
> *Figure 1.5: Comparison of crystal bonding mechanisms: (a) directional tetrahedral $sp^3$ covalent bonding in $\text{Si}$, (b) mixed covalent-ionic bonding with partial charge transfer in $\text{GaAs}$, and (c) electrostatic ionic bonding in $\text{NaCl}$.*

---

## 1.5 Crystal Defects and Imperfections

Any deviation from ideal infinite lattice periodicity is a **crystal defect**. Defects are classified by dimensionality: zero-dimensional (point), one-dimensional (line), and two-dimensional (planar).

```mermaid
flowchart TD
    D["Crystal Defects and Imperfections"] --> P["0D Point Defects"]
    D --> L["1D Line Defects"]
    D --> PL["2D Planar Defects"]
    P --> P1["Intrinsic: Vacancy, Self-Interstitial"]
    P --> P2["Paired: Frenkel and Schottky Defects"]
    P --> P3["Extrinsic: Substitutional and Interstitial Impurities"]
    L --> L1["Edge Dislocation"]
    L --> L2["Screw Dislocation"]
    PL --> PL1["Stacking Faults and Twin Boundaries"]
    PL --> PL2["Grain Boundaries"]
```

### 1.5.1 Point defects: vacancies, interstitials, Frenkel and Schottky defects

Point defects involve single lattice sites and exist in thermodynamic equilibrium at any temperature $T > 0\text{ K}$ because the configurational entropy gain ($-T\Delta S$) offsets the enthalpy of defect formation ($E_f$):

$$n_{\text{defect}} \approx N \exp\left(-\frac{E_f}{k_B T}\right)$$

* **Vacancy:** A missing atom from a normally occupied lattice site.
* **Self-Interstitial:** An extra host atom squeezed into a non-lattice void between regular atomic sites.
* **Frenkel Defect:** A paired point defect created when an atom leaves its normal lattice site (creating a vacancy) and moves into a nearby interstitial site, conserving overall crystal stoichiometry and electrical neutrality.
* **Schottky Defect:** In compound/ionic crystals, a coupled pair of cation and anion vacancies formed when both ions migrate to the crystal surface, preserving local and global charge neutrality.

### 1.5.2 Line defects: dislocations

**Dislocations** are one-dimensional line imperfections along which crystallographic registry is disrupted:

* **Edge Dislocation:** Formed by inserting an extra half-plane of atoms partway into the crystal; the defect line runs along the bottom edge of the extra half-plane, and the **Burgers vector $\mathbf{b}$** (measuring the lattice closure failure) is **perpendicular** to the dislocation line ($\mathbf{b} \perp \mathbf{t}$).
* **Screw Dislocation:** Formed by shearing one part of the crystal relative to another by one lattice spacing, transforming parallel atomic planes into a continuous helical ramp around the defect line; here the Burgers vector $\mathbf{b}$ is **parallel** to the dislocation line ($\mathbf{b} \parallel \mathbf{t}$).

### 1.5.3 Planar defects: stacking faults, grain boundaries

* **Stacking Fault:** A two-dimensional error in the periodic stacking sequence of close-packed atomic planes (e.g., $\text{ABCAB}|\text{ABC}$ instead of $\text{ABCABC}$ in diamond/zinc-blende $\{111\}$ planes), often bounded by partial dislocations and induced during oxidation or epitaxial growth.
* **Grain Boundary:** The disordered two-dimensional interface separating two single-crystal grains of differing crystallographic orientations within a polycrystalline film (such as polysilicon gates). High-angle grain boundaries contain dense arrays of dangling bonds and trapped charges.

### 1.5.4 Impurities: substitutional and interstitial

Foreign atoms intentionally added (dopants) or unintentionally incorporated (contaminants) occupy two distinct lattice positions:

* **Substitutional Impurities:** Replace a host atom at a regular lattice site. Group V donors ($\text{P}, \text{As}, \text{Sb}$) and Group III acceptors ($\text{B}, \text{Al}, \text{Ga}, \text{In}$) in $\text{Si}$ reside substitutionally so that their valence electrons integrate into the $sp^3$ bonding network.
* **Interstitial Impurities:** Reside in the open spaces between host lattice atoms without displacing them. Small atoms ($\text{H}, \text{Li}, \text{O}$) and fast-diffusing transition metals ($\text{Cu}, \text{Fe}, \text{Au}$) often occupy interstitial sites, diffusing orders of magnitude faster than substitutional dopants.

![Figure 1.6](./assets/Figure-1.6.png)
> *Figure 1.6: Two-dimensional schematic of crystal imperfections showing a vacancy, self-interstitial, Frenkel pair, substitutional impurity, interstitial impurity, and an edge dislocation with Burgers vector $\mathbf{b}$.*

### 1.5.5 Effect of defects on device performance

1. **Deep-Level Generation-Recombination Centers:** Metallic impurities ($\text{Au}, \text{Fe}, \text{Cu}$), vacancies, and dangling bonds along dislocations introduce energy states near the middle of the band gap. These **Shockley-Read-Hall (SRH) traps** drastically reduce minority carrier lifetime $\tau$, increasing reverse-bias leakage current in PN junctions, degrading solar cell efficiency, and destroying DRAM charge retention time.
2. **Carrier Mobility Degradation:** Charged point defects and dislocation strain fields scatter moving carriers, reducing mobility $\mu$.
3. **Premature Junction Breakdown & Piping:** Dislocations threading across a PN junction act as fast diffusion pathways ("dopant pipes") during fabrication, causing localized emitter-collector shorts in BJTs and microplasma breakdown at voltages well below the bulk avalanche limit.
4. **Gate Oxide Failure:** Crystal-originated pits (COPs) and metallic precipitates at the wafer surface thin or weaken thermally grown $\text{SiO}_2$, triggering early time-dependent dielectric breakdown (TDDB).

---

## 1.6 Growth of Semiconductor Crystals

Modern integrated circuits require large-diameter ($200\text{ mm}$ and $300\text{ mm}$), dislocation-free single-crystal wafers with ultra-low background impurity levels.

### 1.6.1 Raw material purification

Electronic-grade silicon (EGS) is refined from quartzite ($\text{SiO}_2$) through a multi-stage thermochemical purification sequence:

1. **Carbothermic Reduction:** Quartzite is reduced with carbon (coke/coal) in an electric arc furnace at $\sim 1800^\circ\text{C}$ to yield $98\text{–}99\%$ pure **metallurgical-grade silicon (MGS)**:

$$\text{SiO}_2 + 2\text{C} \longrightarrow \text{Si (MGS)} + 2\text{CO}\uparrow$$

2. **Hydrochlorination:** Pulverized MGS reacts with anhydrous $\text{HCl}$ in a fluidized-bed reactor at $\sim 300^\circ\text{C}$ to form volatile **trichlorosilane ($\text{SiHCl}_3$)** gas:

$$\text{Si} + 3\text{HCl} \longrightarrow \text{SiHCl}_3 + \text{H}_2\uparrow$$

3. **Fractional Distillation:** Liquid $\text{SiHCl}_3$ (boiling point $31.8^\circ\text{C}$) undergoes repeated fractional distillation to remove boron, phosphorus, and metal chlorides down to sub-parts-per-billion levels.
4. **Siemens Chemical Vapor Deposition:** Purified $\text{SiHCl}_3$ is reduced with ultra-pure $\text{H}_2$ on heated high-purity silicon slim rods at $\sim 1100^\circ\text{C}$, depositing hyper-pure polycrystalline **electronic-grade silicon (EGS)** with impurity levels below $1\text{ part in }10^{11}$:

$$\text{SiHCl}_3 + \text{H}_2 \longrightarrow \text{Si (EGS)} + 3\text{HCl}\uparrow$$

### 1.6.2 Czochralski growth

Over $90\%$ of commercial silicon wafers are grown by the **Czochralski (CZ) pull method**:

1. Chunks of polycrystalline EGS (plus precisely weighed master dopant) are melted in a high-purity fused-silica ($\text{SiO}_2$) crucible inside a graphite susceptor at $\sim 1425^\circ\text{C}$ (above $\text{Si}$'s melting point of $1414^\circ\text{C}$) under an inert argon ambient.
2. A precisely oriented single-crystal **seed** (typically $\langle 100 \rangle$) is dipped into the melt surface and slowly withdrawn upward while rotating the seed and counter-rotating the crucible to homogenize thermal gradients and dopant distribution.
3. **Dash Necking:** Immediately after seeding, the pull rate is briefly increased to grow a thin neck ($3\text{–}5\text{ mm}$ diameter, several centimeters long). Because dislocations propagate obliquely along $\{111\}$ planes, they terminate at the narrow neck surface, yielding a **dislocation-free ingot (boule)**.
4. Pull rate and melt temperature are then stabilized to expand the crystal to target diameter ($200\text{ mm}$ or $300\text{ mm}$), followed by a tapered tail-off to prevent thermal-shock slip dislocations.

> [!warning] Common Pitfall
> Because molten silicon slowly dissolves the fused-silica ($\text{SiO}_2$) crucible wall, CZ silicon inherently contains interstitial oxygen ($\sim 10^{18}\text{ cm}^{-3}$) and carbon ($\sim 10^{16}\text{ cm}^{-3}$). While controlled oxygen precipitates act as beneficial **internal gettering** sites for metallic impurities, CZ silicon cannot achieve the ultra-high resistivities ($> 1000\ \Omega\cdot\text{cm}$) needed for high-voltage power devices.

### 1.6.3 Float-zone growth

The **Float-Zone (FZ) method** produces ultra-pure, low-oxygen single-crystal silicon without a crucible:

1. A vertical polycrystalline EGS rod is clamped at the top and brought into contact with a single-crystal seed at the bottom inside an evacuated or inert-gas chamber.
2. A localized radio-frequency (RF) induction heating coil melts a narrow molten zone ($\sim 1\text{–}2\text{ cm}$ tall) between the seed and the feed rod; surface tension supports the molten zone without any container contact.
3. As the RF coil traverses upward from the seed to the top of the rod, the molten zone freezes epitaxially onto the single-crystal seed while impurities segregate into the moving liquid zone.
4. FZ silicon achieves extreme purity (oxygen $< 10^{16}\text{ cm}^{-3}$, resistivities $> 10{,}000\ \Omega\cdot\text{cm}$) and is essential for high-power thyristors, IGBTs, and radiation detectors, though diameter is generally limited to $\le 200\text{ mm}$ due to surface-tension constraints.

### 1.6.4 Bridgman growth

The **Bridgman-Stockbarger technique** is widely used for compound semiconductors ($\text{GaAs}$, $\text{InP}$, $\text{CdTe}$) where volatile Group V or VI elements ($\text{As}$, $\text{P}$) would otherwise evaporate at the melting point:

1. Polycrystalline source material and a single-crystal seed are sealed inside a horizontal or vertical boat/ampoule (often boron nitride or quartz) within a multi-zone furnace containing a hot zone ($T > T_m$) and a cooler zone ($T < T_m$), plus a separate temperature-controlled reservoir maintaining the required Group V vapor overpressure.
2. Either the ampoule is translated slowly across the sharp temperature gradient (vertical/horizontal Bridgman) or the furnace profile is ramped electronically (Vertical Gradient Freeze, **VGF**), causing directional solidification from the seed end.
3. VGF and horizontal Bridgman crystals exhibit very low dislocation densities (low etch-pit density) because radial thermal gradients are much gentler than in CZ pulling. *(For volatile III–V compounds pulled via CZ, **Liquid Encapsulated Czochralski (LEC)** covers the melt with a viscous boric oxide $\text{B}_2\text{O}_3$ cap under high inert gas pressure to suppress arsenic/phosphorus loss.)*

![Figure 1.7](./assets/Figure-1.7.png)
> *Figure 1.7: Schematic comparison of bulk crystal growth techniques: (a) Czochralski (CZ) crucible pulling, (b) containerless Float-Zone (FZ) RF induction growth, and (c) Horizontal Bridgman directional solidification.*

| Growth Method | Crucible Contact | Primary Materials | Oxygen Content | Max Diameter | Key Advantage / Application |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Czochralski (CZ)** | Yes ($\text{SiO}_2$) | $\text{Si}$, $\text{Ge}$ | High ($\sim 10^{18}\text{ cm}^{-3}$) | $300\text{–}450\text{ mm}$ | Large diameter, low cost, mainstream CMOS ICs |
| **Float-Zone (FZ)** | None | $\text{Si}$ | Very Low ($< 10^{16}\text{ cm}^{-3}$) | $150\text{–}200\text{ mm}$ | Ultra-high resistivity ($> 10\text{ k}\Omega\cdot\text{cm}$), power devices |
| **Bridgman / VGF** | Yes ($\text{pBN}$ / Quartz) | $\text{GaAs}$, $\text{InP}$, $\text{CdTe}$ | Low | $100\text{–}150\text{ mm}$ | Controlled vapor overpressure, low dislocation density |

### 1.6.5 Wafer slicing, lapping, and polishing

Transforming a cylindrical single-crystal ingot into mirror-flat fabrication wafers requires sequential mechanical and chemical steps:

1. **Diameter Grinding & Orientation Flats/Notches:** The ingot is ground to a precise diameter, and X-ray diffraction locates the crystal axes to grind either **orientation flats** (for wafers $\le 150\text{ mm}$, encoding wafer orientation and conductivity type) or a **fiducial notch** (for $\ge 200\text{ mm}$ wafers).
2. **Slicing:** Inner-diameter (ID) diamond-edged saws or multi-wire diamond slurry saws slice the boule into thin wafers ($500\text{–}800\ \mu\text{m}$ thick).
3. **Edge Rounding:** Wafer edges are beveled to prevent mechanical chipping and photoresist edge-bead buildup.
4. **Lapping:** Double-sided mechanical abrasion with alumina ($\text{Al}_2\text{O}_3$) slurry removes saw marks and establishes global flatness and uniform thickness.
5. **Chemical Etching:** Acidic ($\text{HF}/\text{HNO}_3/\text{CH}_3\text{COOH}$) or alkaline etch removes subsurface micro-cracks and mechanical work damage induced by sawing and lapping.
6. **Chemical-Mechanical Polishing (CMP):** Colloidal silica ($\text{SiO}_2$) slurry in a mildly alkaline medium on a rotating polymeric pad simultaneously softens and polishes the front surface to sub-nanometer atomic smoothness (surface roughness $< 0.1\text{ nm}$).

### 1.6.6 Doping during growth and segregation coefficient

During directional solidification from a melt, impurities distribute unequally between the solid crystal and the liquid melt. The **equilibrium segregation (distribution) coefficient** $k_0$ is defined as the ratio of impurity concentration in the freezing solid ($C_s$) to that in the adjacent liquid ($C_l$) at equilibrium:

$$k_0 = \frac{C_s}{C_l}$$

For most dopants in silicon, $k_0 < 1$ (e.g., $\text{B}: k_0 \approx 0.80$, $\text{P}: k_0 \approx 0.35$, $\text{As}: k_0 \approx 0.30$, $\text{Sb}: k_0 \approx 0.023$, $\text{Al}: k_0 \approx 0.002$), meaning impurities preferentially remain in the melt and progressively enrich the remaining liquid as crystal growth proceeds.

**Derivation of the Normal Freezing (Scheil) Equation:**
Consider a melt of initial mass $M_0$ containing total dopant mass $S_0$ (initial concentration $C_0 = S_0 / M_0$). After a mass $M$ of the ingot has solidified, the remaining liquid mass is $M_0 - M$ and contains dopant mass $S$. When an infinitesimal mass $dM$ freezes, the dopant mass removed from the liquid is $-dS = C_s \, dM$:

$$-dS = k_0 C_l \, dM = k_0 \left(\frac{S}{M_0 - M}\right) dM$$

Separating variables and integrating from $M = 0$ ($S = S_0$) to solidified mass $M$:

$$\int_{S_0}^{S} \frac{dS'}{S'} = -k_0 \int_{0}^{M} \frac{dM'}{M_0 - M'} \implies \ln\left(\frac{S}{S_0}\right) = k_0 \ln\left(1 - \frac{M}{M_0}\right)$$

Exponentiating gives $S = S_0 \left(1 - \frac{M}{M_0}\right)^{k_0}$. Differentiating with respect to $M$ yields the solid dopant concentration $C_s(M) = -dS/dM$ as a function of solidified fraction $f_s = M / M_0$:

$$C_s(f_s) = k_0 C_0 (1 - f_s)^{k_0 - 1}$$

Because $k_0 < 1$, $(1 - f_s)^{k_0 - 1}$ increases monotonically with $f_s$, causing the dopant concentration to rise from $k_0 C_0$ at the seed end ($f_s = 0$) toward the tail end ($f_s \to 1$). *(Under finite pull velocity $v$, incomplete liquid mixing increases the effective segregation coefficient to $k_{\text{eff}} = \frac{k_0}{k_0 + (1 - k_0)e^{-v\delta/D}}$, where $\delta$ is the stagnant boundary-layer thickness and $D$ is the liquid diffusivity.)*

![Figure 1.8](./assets/Figure-1.8.png)
> *Figure 1.8: Normalized axial dopant concentration $C_s / C_0$ along a pulled ingot versus solidified fraction $f_s$ predicted by the Scheil equation for representative segregation coefficients ($k_0 = 0.8,\ 0.35,\ 0.023$).*

---

## 1.7 Epitaxial Growth

**Epitaxy** (from Greek *epi* "upon" and *taxis* "ordered arrangement") is the deposition of a thin single-crystal semiconductor layer onto a single-crystal substrate such that the deposited film continues the exact crystallographic orientation of the underlying substrate. Unlike bulk crystal growth, epitaxy occurs well below the melting temperature ($400\text{–}1100^\circ\text{C}$), allowing abrupt doping profiles (such as lightly doped epitaxial layers over heavily doped buried layers in BJTs and CMOS) and multi-layer heterostructures.

### 1.7.1 Lattice-matched and strained epitaxy

* **Homoepitaxy:** Growth of a film chemically identical to the substrate (e.g., $\text{Si}$ on $\text{Si}$, or $\text{GaAs}$ on $\text{GaAs}$), yielding zero lattice mismatch.
* **Heteroepitaxy:** Growth of a chemically distinct semiconductor layer (lattice constant $a_e$) onto a substrate (lattice constant $a_s$). The **lattice mismatch (misfit)** $f$ is defined as:

$$f = \frac{a_s - a_e}{a_e}$$

1. **Lattice-Matched Heteroepitaxy ($f \approx 0$):** Achieved when $a_e = a_s$ (e.g., $\text{Al}_x\text{Ga}_{1-x}\text{As}$ on $\text{GaAs}$, or $\text{In}_{0.53}\text{Ga}_{0.47}\text{As}$ on $\text{InP}$), allowing arbitrarily thick defect-free films.
2. **Pseudomorphic (Strained) Epitaxy ($0 < |f| \lesssim 2\%$):** For films thinner than a critical thickness $h_c$, the epitaxial layer elastically deforms its in-plane lattice constant $a_{\parallel}$ to match $a_s$, accommodating the mismatch via uniform biaxial elastic strain ($\varepsilon_{\parallel} = f$):
   * If $a_e > a_s$ (e.g., $\text{Si}_{1-x}\text{Ge}_x$ on $\text{Si}$), the epilayer experiences **biaxial compression** in-plane and expands along the growth normal ($a_{\perp} > a_e$) via the Poisson effect.
   * If $a_e < a_s$ (e.g., $\text{Si}$ on relaxed $\text{Si}_{1-x}\text{Ge}_x$), the epilayer experiences **biaxial tension** in-plane ($a_{\perp} < a_e$), which splits band degeneracies and enhances carrier mobility.

![Figure 1.9](./assets/Figure-1.9.png)
> *Figure 1.9: Cross-sectional atomic registry in (a) lattice-matched heteroepitaxy ($a_e = a_s$), (b) pseudomorphic compressively strained epitaxy ($a_e > a_s$, $h < h_c$), and (c) strain-relaxed epitaxy with misfit dislocations ($h > h_c$).*

### 1.7.2 Vapor-phase epitaxy

**Vapor-Phase Epitaxy (VPE)** deposits crystalline films from gaseous chemical precursors transported over heated wafers in a quartz reactor:

* **Silicon VPE (Chloride / Silane CVD):** Conducted at $950\text{–}1150^\circ\text{C}$ using $\text{SiCl}_4$, $\text{SiHCl}_3$, $\text{SiH}_2\text{Cl}_2$, or pyrolysis of silane ($\text{SiH}_4 \to \text{Si} + 2\text{H}_2$ at lower temperatures $\sim 600\text{–}800^\circ\text{C}$ to suppress dopant autodoping), with trace $\text{PH}_3$, $\text{AsH}_3$, or $\text{B}_2\text{H}_6$ added for *in-situ* $n$- or $p$-type doping.
* **Hydride VPE (HVPE) for III–V Compounds:** Uses gaseous Group III chlorides (e.g., $\text{GaCl}$ formed by passing $\text{HCl}$ over molten $\text{Ga}$) reacting with Group V hydrides ($\text{AsH}_3$, $\text{PH}_3$, $\text{NH}_3$) to achieve very high growth rates ($> 50\ \mu\text{m/h}$), widely used to grow thick, low-dislocation free-standing $\text{GaN}$ substrates.

### 1.7.3 Liquid-phase epitaxy

**Liquid-Phase Epitaxy (LPE)** grows crystalline layers directly from a supersaturated liquid solution in contact with a single-crystal substrate:

* For $\text{GaAs}$ or $\text{AlGaAs}$ LPE, gallium serves simultaneously as the low-melting-point solvent ($T_m = 29.8^\circ\text{C}$) and Group III constituent. A $\text{Ga}$ melt saturated with $\text{As}$ at temperature $T_0$ is slid over the substrate and cooled slowly ($\Delta T \sim 0.1\text{–}1^\circ\text{C/min}$), precipitating a pure single-crystal layer near thermodynamic equilibrium.
* **Tradeoffs:** LPE requires simple apparatus, avoids toxic gaseous hydrides, and yields low point-defect densities (historically important for high-efficiency LEDs and double-heterostructure lasers), but suffers from poor thickness uniformity, surface terraces, and inability to grow ultra-thin quantum wells ($< 10\text{ nm}$).

### 1.7.4 Molecular beam epitaxy

**Molecular Beam Epitaxy (MBE)** is an ultra-high-vacuum (**UHV**, base pressure $\sim 10^{-11}\text{–}10^{-10}\text{ Torr}$) physical evaporation technique offering atomic-monolayer precision:

1. Elemental solid sources (e.g., ultra-pure $\text{Ga}$, $\text{Al}$, $\text{In}$, $\text{As}_4/\text{As}_2$, plus $\text{Si}$ and $\text{Be}$ dopants) are heated in separate **Knudsen effusion cells**, generating thermal beams of atoms or molecules whose mean free path far exceeds the source-to-substrate distance.
2. Fast mechanical **shutters** in front of each effusion cell open or close in $< 0.1\text{ s}$—faster than the time required to grow a single atomic monolayer ($\sim 1\text{ monolayer/s}$)—enabling atomically abrupt heterojunction interfaces, superlattices, and delta-doped layers.
3. Because MBE operates in UHV, *in-situ* electron diffraction (**Reflection High-Energy Electron Diffraction, RHEED**) monitors surface reconstruction and layer-by-layer growth in real time via RHEED intensity oscillations.

### 1.7.5 MOCVD

**Metal-Organic Chemical Vapor Deposition (MOCVD)**—also termed **Organometallic Vapor-Phase Epitaxy (OMVPE)**—is the dominant industrial technique for mass-producing compound semiconductor optoelectronic and RF devices ($\text{GaN}$ LEDs, $\text{InGaAsP}$ lasers, $\text{GaAs}$ HBTs, multi-junction solar cells):

1. Volatile **metal-organic alkyls** (such as trimethylgallium $\text{Ga(CH}_3)_3$ or trimethylaluminum $\text{Al(CH}_3)_3$) carried by $\text{H}_2$ or $\text{N}_2$ bubblers react with **Group V hydrides** ($\text{AsH}_3$, $\text{PH}_3$, $\text{NH}_3$) over wafers heated on an RF-heated graphite susceptor at $500\text{–}1100^\circ\text{C}$ under low-to-atmospheric reactor pressure ($10\text{–}760\text{ Torr}$).
2. For example, $\text{GaAs}$ grows via the irreversible pyrolysis reaction:

$$\text{Ga(CH}_3)_3 + \text{AsH}_3 \xrightarrow{650^\circ\text{C}} \text{GaAs (s)} + 3\text{CH}_4\uparrow$$

3. Unlike MBE, MOCVD requires no UHV chamber, accommodates large multi-wafer planetary reactors with high throughput, and readily handles high-vapor-pressure phosphorus and nitrogen precursors.

![Figure 1.10](./assets/Figure-1.10.png)
> *Figure 1.10: Schematic comparison of (a) an ultra-high-vacuum Molecular Beam Epitaxy (MBE) chamber with Knudsen effusion cells, shutters, and RHEED gun, and (b) a cold-wall Metal-Organic Chemical Vapor Deposition (MOCVD) reactor.*

| Epitaxial Technique | Growth Regime | Operating Pressure | Growth Rate | Interface Abruptness | Primary Industrial Strengths |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **VPE / Chloride CVD** | Near-equilibrium gas phase | $10\text{–}760\text{ Torr}$ | High ($0.5\text{–}50\ \mu\text{m/min}$) | Moderate | Silicon CMOS epi wafers, thick $\text{GaN}$ HVPE |
| **LPE** | Near-equilibrium liquid | $\sim 760\text{ Torr}$ ($\text{H}_2$) | Moderate ($0.1\text{–}1\ \mu\text{m/min}$) | Coarse ($> 20\text{ nm}$) | Simple setup, low deep-trap density |
| **MBE** | Kinetic UHV beam | $10^{-11}\text{–}10^{-9}\text{ Torr}$ | Low ($\sim 1\ \mu\text{m/h}$) | Atomic ($1\text{ ML}$) | Research quantum wells, HEMTs, *in-situ* RHEED |
| **MOCVD (OMVPE)** | Kinetic gas pyrolysis | $10\text{–}760\text{ Torr}$ | Moderate ($1\text{–}10\ \mu\text{m/h}$) | Near-atomic ($1\text{–}2\text{ ML}$) | High-volume LEDs, lasers, HBTs, $\text{GaN}$ power |

### 1.7.6 Heteroepitaxy and critical thickness

In strained heteroepitaxy with lattice misfit $f = (a_s - a_e)/a_e$, the elastic strain energy stored per unit area of the epilayer grows linearly with film thickness $h$:

$$E_{\text{strain}}(h) = 2 G \left(\frac{1 + \nu}{1 - \nu}\right) f^2 h$$

where $G$ is the shear modulus and $\nu$ is Poisson's ratio.

When $h$ exceeds the **critical thickness $h_c$**, the stored elastic strain energy exceeds the self-energy required to nucleate a grid of **misfit dislocations** at the heterointerface. Above $h_c$, the film relaxes plastically toward its unstrained bulk lattice constant $a_e$ by generating misfit and threading dislocations that severely degrade carrier mobility and radiative efficiency.

According to the **Matthews-Blakeslee mechanical equilibrium model**, $h_c$ is determined by balancing the Peach-Koehler glide force exerted by the misfit stress on a threading dislocation against the line tension of the resulting interfacial misfit dislocation segment:

$$h_c \approx \frac{b}{2\pi |f|} \frac{1 - \nu \cos^2\alpha}{(1 + \nu)\cos\lambda} \left[\ln\left(\frac{h_c}{b}\right) + 1\right]$$

where $b$ is the magnitude of the Burgers vector, $\alpha$ is the angle between the dislocation line and its Burgers vector, and $\lambda$ is the angle between the Burgers vector and the direction in the interface perpendicular to the dislocation line.

> [!important] Key Fact
> Critical thickness scales inversely with lattice mismatch ($h_c \propto 1/|f|$). Small mismatches ($|f| \sim 0.5\%$) permit pseudomorphic layers tens of nanometers thick (used in strained-$\text{Si}$ MOSFETs and $\text{SiGe}$ HBTs), whereas large mismatches ($|f| > 3\%$) cause immediate dislocation formation within a few atomic monolayers unless graded buffer layers are employed.

![Figure 1.11](./assets/Figure-1.11.png)
> *Figure 1.11: Critical thickness $h_c$ versus lattice mismatch $|f|$ illustrating the pseudomorphic coherent-strain regime ($h < h_c$) and the plastically relaxed misfit-dislocation regime ($h > h_c$).*

---

[[INDEX|← Syllabus]] | [[INDEX|← Previous]] | [[02-Atoms-Electrons-and-Quantum-Mechanics|Next →]]