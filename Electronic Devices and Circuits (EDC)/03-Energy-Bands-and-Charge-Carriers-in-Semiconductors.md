---
subject: "Solid State Electronic Devices"
topic: 3
status: figures-pending
tags:
  - ec
  - solid-state-electronic-devices
---

[[INDEX|← Syllabus]] | [[02-Atoms-Electrons-and-Quantum-Mechanics|← Previous]] | [[04-Carrier-Transport|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 3. Energy Bands and Charge Carriers in Semiconductors

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Energy Bands and Charge Carriers))
    Band Structure
      Metals Insulators Semiconductors
      E-k Dispersion Diagrams
      Direct vs Indirect Band Gap
      Temperature Dependence Varshni
      Si Ge GaAs Band Structures
    Charge Carriers
      Electrons and Holes
      Effective Mass Tensor
      Conductivity and DOS Effective Mass
      Heavy and Light Holes
      Equilibrium Generation-Recombination
    Intrinsic and Extrinsic Materials
      Intrinsic Concentration ni
      Donors and Acceptors
      n-Type and p-Type Doping
      Hydrogenic Ionization Energy
      Compensation Degeneracy Band-Gap Narrowing
    Density of States and Statistics
      3D Density of States gE
      Fermi-Dirac Distribution
      Fermi Level EF
      Boltzmann Approximation
      Effective Densities Nc and Nv
    Equilibrium Carrier Concentration
      n0 and p0 Equations
      Law of Mass Action
      Charge Neutrality
      Freeze-Out Extrinsic Intrinsic Regimes
      EF vs Temperature and Doping
    Band Diagrams and Fermi Concepts
      Constant Equilibrium Fermi Level
      Work Function and Electron Affinity
      Vacuum Level and Band Bending
      Graded Doping and Built-In Field
```

---

## 3.1 Band Structure

The electronic and optical behavior of a semiconductor is governed by the energy-momentum dispersion relationship $E(\mathbf{k})$ of electrons near the top of the valence band and the bottom of the conduction band.

### 3.1.1 Energy band diagrams of metals, insulators, semiconductors

At absolute zero ($T = 0\text{ K}$), electrons occupy the lowest available energy states up to the **Fermi energy** $E_F$:

1. **Metals (Conductors):** Either the highest occupied band is only partially filled (e.g., monovalent metals like $\text{Cu}, \text{Ag}, \text{Au}$) or the filled valence band overlaps in energy with an empty conduction band (e.g., divalent metals like $\text{Mg}, \text{Zn}$). Because empty states lie infinitesimally close to filled states, electrons accelerate freely under any applied electric field.
2. **Insulators:** The valence band is completely full and separated from the completely empty conduction band by a large forbidden energy gap ($E_g \gtrsim 4\text{ eV}$). At room temperature ($k_B T \approx 0.0259\text{ eV}$), thermal excitation across $E_g$ is negligible.
3. **Semiconductors:** The valence band is completely full at $T = 0\text{ K}$ and separated from the empty conduction band by a moderate band gap ($0.1\text{ eV} \lesssim E_g \lesssim 4\text{ eV}$). At $T > 0\text{ K}$, thermal energy excites a small fraction of valence electrons into the conduction band, leaving behind mobile vacant states (**holes**) in the valence band.

![Figure 3.1](./assets/Figure-3.1.png)
> *Figure 3.1: Simplified flat-band energy diagrams at $T = 0\text{ K}$ and $T > 0\text{ K}$ comparing (a) a metal with partially filled/overlapping bands, (b) an insulator with a wide band gap ($E_g > 4\text{ eV}$), and (c) an intrinsic semiconductor with thermally generated electron-hole pairs across $E_g$.*

### 3.1.2 E-k diagrams

In a three-dimensional crystal, energy $E(\mathbf{k})$ is a function of the three-component wavevector $\mathbf{k} = (k_x, k_y, k_z)$ inside the first Brillouin zone. Because a 4D surface cannot be drawn directly, **$E\text{-}k$ band structure diagrams** plot $E(\mathbf{k})$ along high-symmetry crystallographic directions in reciprocal space—most notably from the zone center $\Gamma$ ($\mathbf{k} = \mathbf{0}$) along $\langle 100 \rangle$ toward the $X$ boundary and along $\langle 111 \rangle$ toward the $L$ boundary.

Near the conduction-band minimum ($E_c$ at $\mathbf{k}_c$) and valence-band maximum ($E_v$ at $\mathbf{k}_v$), Taylor expansion of $E(\mathbf{k})$ to second order yields **parabolic band approximations**:

$$E(\mathbf{k}) \approx E_c + \frac{\hbar^2 |\mathbf{k} - \mathbf{k}_c|^2}{2 m_e^*}, \qquad E(\mathbf{k}) \approx E_v - \frac{\hbar^2 |\mathbf{k} - \mathbf{k}_v|^2}{2 m_h^*}$$

### 3.1.3 Direct and indirect band-gap semiconductors

Semiconductors divide into two fundamental classes depending on the relative alignment in $\mathbf{k}$-space of the conduction-band minimum (CBM) and valence-band maximum (VBM):

1. **Direct Band-Gap Semiconductors ($\mathbf{k}_c = \mathbf{k}_v$, typically at $\Gamma$):** Examples include $\text{GaAs}$, $\text{InP}$, $\text{GaN}$, and $\text{InAs}$. An electron at the bottom of the conduction band can recombine directly with a hole at the top of the valence band by emitting a single photon of energy $h\nu = E_g$ without changing its crystal momentum ($\Delta\mathbf{k} \approx \mathbf{0}$, since a photon's momentum $h/\lambda \ll \hbar\pi/a$ is negligible). Consequently, radiative recombination is highly efficient, making direct-gap semiconductors essential for **LEDs and semiconductor lasers**.
2. **Indirect Band-Gap Semiconductors ($\mathbf{k}_c \ne \mathbf{k}_v$):** Examples include $\text{Si}$, $\text{Ge}$, $\text{AlAs}$, and $\text{SiC}$. Because the CBM lies at a non-zero wavevector ($\mathbf{k}_c \ne \mathbf{0}$) while the VBM lies at $\Gamma$ ($\mathbf{k}_v = \mathbf{0}$), a band-to-band optical transition requires simultaneous emission or absorption of a **lattice phonon** of momentum $\hbar\mathbf{q} = \hbar(\mathbf{k}_c - \mathbf{k}_v)$ and energy $E_{\text{ph}}$ to conserve crystal momentum:

$$h\nu = E_g \pm E_{\text{ph}}$$

Because such three-body (electron-photon-phonon) processes have much lower quantum probability than two-body direct transitions, indirect-gap semiconductors exhibit long minority carrier lifetimes and weak optical emission, making them ideal for **BJTs, MOSFETs, and solar cells** (when sufficiently thick) but unsuitable for efficient lasers.

![Figure 3.2](./assets/Figure-3.2.png)
> *Figure 3.2: Parabolic $E\text{-}k$ band-edge diagrams comparing (a) a direct band-gap semiconductor ($\mathbf{k}_c = \mathbf{k}_v = 0$) with vertical photon emission $h\nu = E_g$, and (b) an indirect band-gap semiconductor ($\mathbf{k}_c \ne \mathbf{k}_v$) requiring phonon momentum $\hbar\mathbf{q}$ participation.*

### 3.1.4 Band gap and its temperature dependence

As temperature increases, thermal lattice expansion increases interatomic spacing and electron-phonon interactions increase, reducing the band gap $E_g(T)$ of almost all semiconductors. This dependence is modeled accurately by the empirical **Varshni equation**:

$$E_g(T) = E_g(0) - \frac{\alpha T^2}{T + \beta}$$

where $E_g(0)$ is the extrapolated band gap at $T = 0\text{ K}$, and $\alpha, \beta$ are material-specific fitting constants:

| Semiconductor | Band-Gap Type | $E_g(0\text{ K})$ ($\text{eV}$) | $E_g(300\text{ K})$ ($\text{eV}$) | $\alpha$ ($\text{meV/K}$) | $\beta$ ($\text{K}$) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Silicon ($\text{Si}$)** | Indirect | $1.170$ | $1.124$ | $0.473$ | $636$ |
| **Germanium ($\text{Ge}$)** | Indirect | $0.744$ | $0.661$ | $0.477$ | $235$ |
| **Gallium Arsenide ($\text{GaAs}$)** | Direct | $1.519$ | $1.424$ | $0.541$ | $204$ |

### 3.1.5 Band structure of Si, Ge, and GaAs

* **Silicon ($\text{Si}$):** The valence-band maximum lies at $\Gamma$ ($\mathbf{k} = \mathbf{0}$) and consists of three subbands: the degenerate **heavy-hole (HH)** and **light-hole (LH)** bands, plus a **split-off (SO)** band depressed by spin-orbit coupling ($\Delta_{\text{SO}} = 0.044\text{ eV}$). The conduction-band minimum occurs at $85\%$ of the distance from $\Gamma$ to $X$ along the six equivalent $\langle 100 \rangle$ axes, forming **six equivalent prolate ellipsoidal constant-energy valleys** ($M_c = 6$) with indirect gap $E_g = 1.12\text{ eV}$ at $300\text{ K}$.
* **Germanium ($\text{Ge}$):** The VBM lies at $\Gamma$ ($\Delta_{\text{SO}} = 0.29\text{ eV}$), while the conduction-band minima occur right at the $L$-point zone boundaries along the eight $\langle 111 \rangle$ directions. Since each $L$-valley is shared equally between two adjacent Brillouin zones, there are **$M_c = 8 \times \frac{1}{2} = 4$ equivalent ellipsoidal valleys** with indirect gap $E_g = 0.66\text{ eV}$ at $300\text{ K}$.
* **Gallium Arsenide ($\text{GaAs}$):** Both the VBM ($\Delta_{\text{SO}} = 0.34\text{ eV}$) and the lowest CBM lie at $\Gamma$ ($\mathbf{k} = \mathbf{0}$), yielding a spherical central conduction valley with direct gap $E_g = 1.424\text{ eV}$. Higher-energy satellite valleys exist at $L$ ($\Delta E_{\Gamma L} \approx 0.29\text{ eV}$ above $\Gamma$) and $X$ ($\Delta E_{\Gamma X} \approx 0.48\text{ eV}$ above $\Gamma$) with much heavier effective masses—the physical origin of transferred-electron negative differential mobility.

![Figure 3.3](./assets/Figure-3.3.png)
> *Figure 3.3: Realistic $E\text{-}k$ band structures along the $L\text{–}\Gamma\text{–}X$ Brillouin-zone directions for (a) $\text{Ge}$ (indirect at $L$), (b) $\text{Si}$ (indirect near $X$), and (c) $\text{GaAs}$ (direct at $\Gamma$ with higher satellite valleys at $L$ and $X$).*

---

## 3.2 Charge Carriers

### 3.2.1 Electrons and holes

When a covalent bond in a semiconductor is broken, an electron is excited into the conduction band, leaving behind an unoccupied electronic state in the otherwise full valence band. Rather than tracking $N - 1$ remaining valence electrons, solid-state physics treats the single missing electron as a quasiparticle called a **hole**:

* **Conduction Electron:** Carries negative charge $-q$ ($q = 1.602 \times 10^{-19}\text{ C}$), positive effective mass $m_e^*$, and energy increasing upward from $E_c$.
* **Valence Hole:** Represents the absence of a valence electron of wavevector $\mathbf{k}_e$ and energy $E(\mathbf{k}_e)$. To maintain zero total wavevector and net positive charge when an electron is removed from a full band ($\sum_{\text{full}} \mathbf{k} = \mathbf{0}$), a hole possesses:
  1. **Positive electric charge:** $+q$.
  2. **Opposite wavevector:** $\mathbf{k}_h = -\mathbf{k}_e$.
  3. **Opposite velocity:** $\mathbf{v}_h = \mathbf{v}_e$ (so under an applied electric field $\boldsymbol{\mathcal{E}}$, holes accelerate in the direction of $\boldsymbol{\mathcal{E}}$, producing drift current in the same direction as electrons moving opposite to $\boldsymbol{\mathcal{E}}$).
  4. **Hole energy measured downward from $E_v$:** $E_h = -E_e$ (electrons sink to the bottom of the conduction band; holes "float" to the top of the valence band).

### 3.2.2 Effective mass and its determination

An electron moving in a crystal responds not only to an external electric field $\boldsymbol{\mathcal{E}}$, but also to the internal periodic Coulomb forces of all lattice ions. By encapsulating the periodic lattice interaction into an **effective mass $m^*$**, Newton's second law $\mathbf{F}_{\text{ext}} = m^* \mathbf{a}$ remains valid for external fields alone.

**Derivation of the Effective Mass Formula:**
For a 1D electron wave packet moving with group velocity $v_g = \frac{1}{\hbar}\frac{dE}{dk}$, an external force $F_{\text{ext}}$ does work $dE = F_{\text{ext}} v_g \, dt = F_{\text{ext}} \frac{1}{\hbar}\frac{dE}{dk} dt$, which gives the crystal momentum theorem $\hbar \frac{dk}{dt} = F_{\text{ext}}$. Differentiating $v_g$ with respect to time yields the acceleration $a$:

$$a = \frac{dv_g}{dt} = \frac{1}{\hbar}\frac{d}{dt}\left(\frac{dE}{dk}\right) = \frac{1}{\hbar}\frac{d^2 E}{dk^2}\frac{dk}{dt} = \left(\frac{1}{\hbar^2}\frac{d^2 E}{dk^2}\right) F_{\text{ext}}$$

Comparing $F_{\text{ext}} = m^* a$ with the expression above defines the **scalar effective mass**:

$$m^* = \frac{\hbar^2}{\dfrac{d^2 E}{dk^2}}$$

In three dimensions with anisotropic bands, effective mass is a symmetric $3 \times 3$ **inverse effective mass tensor**:

$$\left(\frac{1}{m^*}\right)_{ij} = \frac{1}{\hbar^2}\frac{\partial^2 E(\mathbf{k})}{\partial k_i \, \partial k_j}$$

* **Physical Meaning:** $m^*$ is inversely proportional to the **curvature** $\frac{d^2 E}{dk^2}$ of the $E\text{-}k$ band. Sharp, narrow bands (like $\text{GaAs}$ conduction band) have small $m^*$ and high carrier mobility; flat bands have large $m^*$. Near the top of the valence band, $\frac{d^2 E}{dk^2} < 0$, making the electron effective mass negative—which is precisely why defining the positively charged **hole** with $m_h^* = -m_e^* > 0$ yields positive inertial mass.
* **Experimental Determination:** Effective masses are measured directly via **cyclotron resonance**, where a semiconductor placed in a static magnetic field $\mathbf{B}$ at cryogenic temperature absorbs microwave radiation at the angular cyclotron frequency $\omega_c = \frac{qB}{m^*}$.

### 3.2.3 Conductivity effective mass and density-of-states effective mass

For anisotropic ellipsoidal conduction valleys (such as $\text{Si}$ with longitudinal effective mass $m_l^* = 0.98 m_0$ along the valley axis and transverse effective mass $m_t^* = 0.19 m_0$ perpendicular to it, or $\text{Ge}$ with $m_l^* = 1.64 m_0$ and $m_t^* = 0.082 m_0$), two distinct averaged effective masses enter device equations:

1. **Conductivity Effective Mass ($m_{ce}^*$):** Averages inverse masses along the three Cartesian axes for drift acceleration:

$$\frac{1}{m_{ce}^*} = \frac{1}{3}\left(\frac{1}{m_l^*} + \frac{2}{m_t^*}\right)$$

2. **Density-of-States (DOS) Effective Mass ($m_{de}^*$):** Incorporates the volume of all $M_c$ equivalent ellipsoidal valleys ($M_c = 6$ for $\text{Si}$, $M_c = 4$ for $\text{Ge}$, $M_c = 1$ for $\text{GaAs}$) into the isotropic DOS formula:

$$m_{de}^* = M_c^{2/3} \left(m_l^* \, m_t^{*2}\right)^{1/3}$$

### 3.2.4 Heavy and light holes

Because the valence band maximum at $\Gamma$ comprises two degenerate subbands with different curvatures—a flatter **heavy-hole (HH)** band ($m_{hh}^*$) and a more sharply curved **light-hole (LH)** band ($m_{lh}^*$)—the combined hole DOS and conductivity effective masses are:

$$m_{dh}^* = \left(m_{hh}^{*3/2} + m_{lh}^{*3/2}\right)^{2/3}, \qquad m_{ch}^* = \frac{m_{hh}^{*3/2} + m_{lh}^{*3/2}}{m_{hh}^{*1/2} + m_{lh}^{*1/2}}$$

| Effective Mass Ratio ($m^*/m_0$) | $\text{Si}$ | $\text{Ge}$ | $\text{GaAs}$ |
| :--- | :--- | :--- | :--- |
| **Longitudinal Electron $m_l^*/m_0$** | $0.98$ | $1.64$ | $0.067$ (isotropic) |
| **Transverse Electron $m_t^*/m_0$** | $0.19$ | $0.082$ | $0.067$ (isotropic) |
| **Conductivity Electron $m_{ce}^*/m_0$** | $0.26$ | $0.12$ | $0.067$ |
| **DOS Electron $m_{de}^*/m_0$** | $1.08$ | $0.55$ | $0.067$ |
| **Light Hole $m_{lh}^*/m_0$** | $0.16$ | $0.044$ | $0.082$ |
| **Heavy Hole $m_{hh}^*/m_0$** | $0.49$ | $0.28$ | $0.45$ |
| **DOS Hole $m_{dh}^*/m_0$** | $0.56$ | $0.29$ | $0.47$ |

### 3.2.5 Generation and recombination at equilibrium

At any temperature $T > 0\text{ K}$, thermal lattice vibrations continuously break covalent bonds, creating electron-hole pairs (**thermal generation** at rate $G_{\text{th}}(T)$). Simultaneously, conduction electrons encounter valence holes and restore broken bonds (**recombination** at rate $R_{\text{th}} = \alpha_r n p$, proportional to both electron concentration $n$ and hole concentration $p$).

Under **thermal equilibrium** (zero external bias, illumination, or temperature gradients), the **principle of detailed balance** requires that the generation rate equals the recombination rate everywhere:

$$G_{\text{th}}(T) = R_{\text{th}} = \alpha_r n_0 p_0$$

---


![Figure 3.9](./assets/Figure-3.9.png)
> *Figure 3.9: Conduction-band electron and valence-band hole energy-momentum ($E$-$k$) dispersion curves illustrating effective mass $m^*$ curvature.*

## 3.3 Intrinsic and Extrinsic Semiconductors

### 3.3.1 Intrinsic semiconductors

An **intrinsic semiconductor** is an ideally pure crystal containing zero electrically active impurities or lattice defects ($N_d = N_a = 0$). Because every thermally excited conduction electron leaves behind exactly one valence hole, the equilibrium electron concentration $n_0$ equals the equilibrium hole concentration $p_0$, defining the **intrinsic carrier concentration** $n_i(T)$:

$$n_0 = p_0 = n_i(T)$$

### 3.3.2 Intrinsic carrier concentration

From the detailed-balance equilibrium relation $G_{\text{th}}(T) = \alpha_r n_0 p_0 = \alpha_r n_i^2$, $n_i$ depends solely on the semiconductor's band structure and temperature $T$ (derived explicitly in Section 3.5.2):

$$n_i(T) = \sqrt{N_c N_v} \exp\left(-\frac{E_g}{2 k_B T}\right) \propto T^{3/2} \exp\left(-\frac{E_g}{2 k_B T}\right)$$

At $T = 300\text{ K}$, $n_i \approx 1.0 \times 10^{10}\text{ cm}^{-3}$ in $\text{Si}$, $2.0 \times 10^{13}\text{ cm}^{-3}$ in $\text{Ge}$, and $2.1 \times 10^6\text{ cm}^{-3}$ in $\text{GaAs}$.

### 3.3.3 Donors and acceptors

Introducing controlled trace concentrations of specific foreign atoms (**doping**, typically $10^{14}\text{–}10^{20}\text{ cm}^{-3}$ compared to $\sim 5 \times 10^{22}\text{ atoms/cm}^3$ in $\text{Si}$) alters conductivity by many orders of magnitude:

* **Donors (Creates $n$-type material):** Group V pentavalent atoms ($\text{P}, \text{As}, \text{Sb}$) substituted into Group IV $\text{Si}$ or $\text{Ge}$ use four valence electrons to complete the tetrahedral $sp^3$ covalent bonds, leaving the fifth valence electron loosely bound to the positively charged donor ion core ($N_d^+$). A tiny thermal energy ($\Delta E_d = E_c - E_d \approx 0.045\text{ eV}$ for $\text{P}$ in $\text{Si}$) ionizes this electron into the conduction band without creating a hole. *(In III–V compounds like $\text{GaAs}$, Group VI elements $\text{S}, \text{Se}, \text{Te}$ on As sites act as donors, while Group IV $\text{Si}$ on a Ga site is a donor.)*
* **Acceptors (Creates $p$-type material):** Group III trivalent atoms ($\text{B}, \text{Al}, \text{Ga}, \text{In}$) substituted into $\text{Si}$ or $\text{Ge}$ possess only three valence electrons, leaving one incomplete covalent bond. A nearby valence-band electron easily jumps into this incomplete bond ($\Delta E_a = E_a - E_v \approx 0.045\text{ eV}$ for $\text{B}$ in $\text{Si}$), ionizing the acceptor negatively ($N_a^-$) and leaving a mobile hole in the valence band. *(In $\text{GaAs}$, Group II elements $\text{Be}, \text{Zn}, \text{Cd}$ on Ga sites act as acceptors.)*

![Figure 3.4](./assets/Figure-3.4.png)
> *Figure 3.4: Covalent bond representation and energy-band diagram of (a) an $n$-type semiconductor with ionized donor level $E_d$ just below $E_c$, and (b) a $p$-type semiconductor with ionized acceptor level $E_a$ just above $E_v$.*

### 3.3.4 n-type and p-type materials

* **$n$-Type Semiconductor ($N_d \gg N_a$):** Electrons are the **majority carriers** ($n_0 \approx N_d^+$) and holes are the **minority carriers** ($p_0 = n_i^2 / n_0 \ll n_0$).
* **$p$-Type Semiconductor ($N_a \gg N_d$):** Holes are the **majority carriers** ($p_0 \approx N_a^-$) and electrons are the **minority carriers** ($n_0 = n_i^2 / p_0 \ll p_0$).

### 3.3.5 Ionization energy of impurities

Modeling the fifth donor electron orbiting a singly charged $+q$ donor ion embedded in a dielectric crystal of relative permittivity $\varepsilon_r$ with conduction effective mass $m_{ce}^*$ scales the Bohr hydrogen ground-state energy ($13.6\text{ eV}$) directly:

$$\Delta E_d = E_c - E_d = \frac{m_{ce}^* q^4}{2 (4\pi \varepsilon_0 \varepsilon_r)^2 \hbar^2} = \left(\frac{m_{ce}^*}{m_0}\right)\frac{1}{\varepsilon_r^2} (13.6\text{ eV})$$

For $\text{Si}$ ($\varepsilon_r = 11.7,\ m_{ce}^*/m_0 \approx 0.26$), this **hydrogenic impurity model** predicts $\Delta E_d \approx \frac{0.26}{(11.7)^2}(13.6\text{ eV}) \approx 26\text{ meV}$ (experimentally $45\text{ meV}$ for $\text{P}$, $54\text{ meV}$ for $\text{As}$, $39\text{ meV}$ for $\text{Sb}$), while the effective Bohr radius expands to $a_d = a_0 \varepsilon_r (m_0/m_{ce}^*) \approx 24\text{ \AA}$, spanning several lattice constants and validating the macroscopic dielectric approximation. Because $\Delta E_d, \Delta E_a \sim 0.01\text{–}0.05\text{ eV}$ is comparable to $k_B T \approx 0.0259\text{ eV}$ at $300\text{ K}$, shallow dopants are **virtually $100\%$ ionized** at room temperature.

### 3.3.6 Compensated and degenerate semiconductors

* **Compensated Semiconductor:** Contains **both** donor and acceptor impurities in the same region ($N_d > 0$ and $N_a > 0$). Electrons from donors preferentially fill lower-energy acceptor states first, leaving a **net effective doping concentration** $|N_d - N_a|$:
  * If $N_d > N_a$, the material is $n$-type with $n_0 \approx N_d - N_a$.
  * If $N_a > N_d$, the material is $p$-type with $p_0 \approx N_a - N_d$.
  * If $N_d = N_a$, the material is **exact-compensated** ($n_0 = p_0 = n_i$), though carrier mobility is lower than in pure intrinsic material because all $N_d^+ + N_a^-$ ionized impurities still scatter carriers.
* **Degenerate Semiconductor:** When doping exceeds the effective density of states ($N_d \gtrsim N_c$ or $N_a \gtrsim N_v$, typically $\gtrsim 10^{19}\text{ cm}^{-3}$ in $\text{Si}$), discrete impurity levels broaden into an **impurity band** merging with the host band edge, pushing the Fermi level **inside** the conduction band ($E_F > E_c$ for $n^+$) or valence band ($E_F < E_v$ for $p^+$). Degenerate semiconductors obey Fermi-Dirac (not Boltzmann) statistics and behave like semi-metals, forming the basis of **Ohmic contacts, BJT emitters, MOSFET poly gates, and Esaki tunnel diodes**.

### 3.3.7 Band gap narrowing at high doping

At heavy doping concentrations ($N_{\text{dop}} > 10^{18}\text{ cm}^{-3}$), overlapping impurity wave functions, carrier-carrier exchange interactions, and electrostatic screening of ionized impurities perturb the band edges, causing an effective shrinkage $\Delta E_g$ of the band gap (**band-gap narrowing, BGN**):

$$E_{g,\text{eff}} = E_{g0} - \Delta E_g(N_{\text{dop}})$$

In heavily doped $n^+$ silicon emitters ($\sim 10^{20}\text{ cm}^{-3}$), $\Delta E_g \approx 50\text{–}100\text{ meV}$, which exponentially increases the effective intrinsic carrier concentration $n_{ie}^2 = n_i^2 \exp(\Delta E_g / k_B T)$ and limits the emitter injection efficiency of bipolar transistors.

---

## 3.4 Density of States and Statistics

To compute exact equilibrium electron and hole concentrations, we multiply the density of available quantum states per unit volume at energy $E$ by the probability that each state is occupied by an electron.

### 3.4.1 Density of states function

Consider a 3D cubic crystal of side $L$ and volume $V = L^3$. Allowed wavevectors $\mathbf{k} = (k_x, k_y, k_z)$ satisfy $k_i = \frac{2\pi n_i}{L}$ ($n_i \in \mathbb{Z}$), so each spatial $\mathbf{k}$-state occupies a reciprocal-space volume $\left(\frac{2\pi}{L}\right)^3 = \frac{8\pi^3}{V}$.

For spherical constant-energy surfaces near the conduction-band edge $E - E_c = \frac{\hbar^2 k^2}{2 m_{de}^*}$, the total number of $\mathbf{k}$-states within a sphere of radius $k$ (including a factor of $2$ for electron spin) is:

$$\mathcal{N}(k) = 2 \times \frac{\frac{4}{3}\pi k^3}{8\pi^3 / V} = \frac{V k^3}{3\pi^2}$$

Substituting $k = \frac{\sqrt{2 m_{de}^* (E - E_c)}}{\hbar}$ gives the cumulative number of states per unit volume below energy $E$:

$$N(E) = \frac{\mathcal{N}(E)}{V} = \frac{\left[2 m_{de}^* (E - E_c)\right]^{3/2}}{3\pi^2 \hbar^3}$$

Differentiating with respect to energy $E$ yields the **3D conduction-band density of states** $g_c(E) = \frac{dN(E)}{dE}$ ($\text{states}\cdot\text{cm}^{-3}\cdot\text{eV}^{-1}$):

$$g_c(E) = \frac{1}{2\pi^2}\left(\frac{2 m_{de}^*}{\hbar^2}\right)^{3/2} \sqrt{E - E_c}, \qquad E \ge E_c$$

By identical derivation below the valence-band edge $E_v$, the **3D valence-band density of states** $g_v(E)$ is:

$$g_v(E) = \frac{1}{2\pi^2}\left(\frac{2 m_{dh}^*}{\hbar^2}\right)^{3/2} \sqrt{E_v - E}, \qquad E \le E_v$$

Inside the forbidden band gap ($E_v < E < E_c$), $g(E) = 0$ in an ideal defect-free crystal.

### 3.4.2 Fermi-Dirac distribution

Because electrons are spin-$1/2$ fermions obeying the Pauli exclusion principle, their thermal equilibrium occupation probability $f(E)$ of an available quantum state at energy $E$ and absolute temperature $T$ is governed by the **Fermi-Dirac distribution function**:

$$f(E) = \frac{1}{1 + \exp\left(\dfrac{E - E_F}{k_B T}\right)}$$

where $k_B = 8.617 \times 10^{-5}\text{ eV/K} = 1.381 \times 10^{-23}\text{ J/K}$ is Boltzmann's constant, and $E_F$ is the **Fermi energy (Fermi level)**.

**Key Properties of $f(E)$:**
* At **$T = 0\text{ K}$**, $f(E)$ is a sharp unit step function: $f(E) = 1$ for all $E < E_F$ and $f(E) = 0$ for all $E > E_F$.
* At **any $T > 0\text{ K}$**, evaluating at $E = E_F$ gives $f(E_F) = \frac{1}{1 + e^0} = \frac{1}{2}$.
* **Electron-Hole Symmetry:** The probability that a state at energy $E$ is **unoccupied** (occupied by a hole) is:

$$1 - f(E) = 1 - \frac{1}{1 + \exp\left(\frac{E - E_F}{k_B T}\right)} = \frac{1}{1 + \exp\left(\frac{E_F - E}{k_B T}\right)}$$

### 3.4.3 Fermi level

Thermodynamically, the **Fermi level $E_F$** is the electrochemical potential of electrons in the solid. It represents the reference energy at which an available quantum state has a $50\%$ probability of occupation at any temperature $T > 0\text{ K}$, and its position relative to $E_c$ and $E_v$ completely determines the equilibrium carrier concentrations.

### 3.4.4 Boltzmann approximation

In **non-degenerate semiconductors**, the Fermi level lies inside the band gap at least $3 k_B T$ away from both band edges ($E_c - E_F \ge 3 k_B T$ and $E_F - E_v \ge 3 k_B T$, where $3 k_B T \approx 0.078\text{ eV}$ at $300\text{ K}$). In this regime, $\exp\left(\frac{E - E_F}{k_B T}\right) \ge e^3 \approx 20 \gg 1$, so the Fermi-Dirac function simplifies to the classical **Maxwell-Boltzmann approximation**:

$$f(E) \approx \exp\left(-\frac{E - E_F}{k_B T}\right) \quad (\text{for } E \ge E_c), \qquad 1 - f(E) \approx \exp\left(-\frac{E_F - E}{k_B T}\right) \quad (\text{for } E \le E_v)$$

> [!warning] Common Pitfall
> Never apply the Boltzmann approximation when doping is degenerate ($E_F$ within $3 k_B T$ of $E_c$ or $E_v$, or inside a band). Doing so overestimates carrier concentrations because it ignores Pauli exclusion saturation ($f(E) \le 1$).

### 3.4.5 Effective density of states Nc and Nv

The equilibrium electron concentration $n_0$ in the conduction band is obtained by integrating the product $g_c(E) f(E)$ from $E_c$ to the top of the conduction band (approximated as $\infty$ because $f(E)$ decays exponentially):

$$n_0 = \int_{E_c}^{\infty} g_c(E) f(E) \, dE = \frac{1}{2\pi^2}\left(\frac{2 m_{de}^*}{\hbar^2}\right)^{3/2} \int_{E_c}^{\infty} \sqrt{E - E_c} \exp\left(-\frac{E - E_F}{k_B T}\right) dE$$

Substituting the dimensionless variable $\eta = \frac{E - E_c}{k_B T}$ ($dE = k_B T \, d\eta$) and using the standard gamma-function integral $\int_0^\infty \eta^{1/2} e^{-\eta} d\eta = \Gamma\left(\frac{3}{2}\right) = \frac{\sqrt{\pi}}{2}$:

$$n_0 = \frac{1}{2\pi^2}\left(\frac{2 m_{de}^* k_B T}{\hbar^2}\right)^{3/2} \exp\left(-\frac{E_c - E_F}{k_B T}\right) \left(\frac{\sqrt{\pi}}{2}\right) = 2\left(\frac{2\pi m_{de}^* k_B T}{h^2}\right)^{3/2} \exp\left(-\frac{E_c - E_F}{k_B T}\right)$$

Defining the **effective density of states in the conduction band ($N_c$)** and, analogously, the **effective density of states in the valence band ($N_v$)**:

$$N_c(T) = 2\left(\frac{2\pi m_{de}^* k_B T}{h^2}\right)^{3/2}, \qquad N_v(T) = 2\left(\frac{2\pi m_{dh}^* k_B T}{h^2}\right)^{3/2}$$

Physically, $N_c$ and $N_v$ represent the equivalent total density of states ($\text{cm}^{-3}$) if all distributed band states were collapsed onto a single discrete energy level right at $E_c$ and $E_v$, respectively. Both scale as $T^{3/2}$:

$$N_c(T) = N_c(300\text{ K})\left(\frac{T}{300}\right)^{3/2}, \qquad N_v(T) = N_v(300\text{ K})\left(\frac{T}{300}\right)^{3/2}$$

| Parameter at $T = 300\text{ K}$ | $\text{Si}$ | $\text{Ge}$ | $\text{GaAs}$ |
| :--- | :--- | :--- | :--- |
| **$N_c(300\text{ K})$ ($\text{cm}^{-3}$)** | $2.8 \times 10^{19}$ | $1.04 \times 10^{19}$ | $4.7 \times 10^{17}$ |
| **$N_v(300\text{ K})$ ($\text{cm}^{-3}$)** | $1.04 \times 10^{19}$ | $6.0 \times 10^{18}$ | $7.0 \times 10^{18}$ |
| **$n_i(300\text{ K})$ ($\text{cm}^{-3}$)** | $1.0 \times 10^{10}$ | $2.0 \times 10^{13}$ | $2.1 \times 10^{6}$ |

![Figure 3.5](./assets/Figure-3.5.png)
> *Figure 3.5: Graphical construction of equilibrium carrier distributions for (a) intrinsic, (b) $n$-type, and (c) $p$-type semiconductors showing the density of states $g(E)$, Fermi-Dirac probability $f(E)$, and resulting electron $n(E) = g_c(E)f(E)$ and hole $p(E) = g_v(E)[1 - f(E)]$ concentrations.*

---

## 3.5 Equilibrium Carrier Concentration

### 3.5.1 Electron and hole concentrations in terms of Fermi level

Under the Boltzmann approximation, equilibrium electron and hole concentrations are expressed compactly in terms of $E_F$:

$$n_0 = N_c \exp\left(-\frac{E_c - E_F}{k_B T}\right), \qquad p_0 = N_v \exp\left(-\frac{E_F - E_v}{k_B T}\right)$$

### 3.5.2 Law of mass action

Multiplying $n_0$ and $p_0$ eliminates $E_F$ completely:

$$n_0 p_0 = N_c N_v \exp\left(-\frac{E_c - E_v}{k_B T}\right) = N_c N_v \exp\left(-\frac{E_g}{k_B T}\right)$$

Since this product is independent of doping (so long as the semiconductor remains non-degenerate), it must equal its value in an intrinsic semiconductor where $n_0 = p_0 = n_i$:

$$n_0 p_0 = n_i^2 \qquad \text{(Law of Mass Action)}$$

Taking the square root yields the explicit formula for $n_i(T)$:

$$n_i(T) = \sqrt{N_c N_v} \exp\left(-\frac{E_g}{2 k_B T}\right)$$

> [!important] Key Fact
> The **Law of Mass Action ($n_0 p_0 = n_i^2$)** holds in thermal equilibrium for **any** non-degenerate doping level: increasing majority electrons by donor doping ($n_0 \approx N_d$) suppresses minority holes ($p_0 = n_i^2 / N_d$) by the exact same factor so that thermal generation continues to balance recombination ($\alpha_r n_0 p_0 = \alpha_r n_i^2 = G_{\text{th}}$).

### 3.5.3 Fermi level in intrinsic, n-type, and p-type material

1. **Intrinsic Fermi Level ($E_i$):** Setting $n_0 = p_0$ in an intrinsic semiconductor:

$$N_c \exp\left(-\frac{E_c - E_i}{k_B T}\right) = N_v \exp\left(-\frac{E_i - E_v}{k_B T}\right) \implies \exp\left(\frac{2 E_i - (E_c + E_v)}{k_B T}\right) = \frac{N_v}{N_c}$$

Solving for $E_i$:

$$E_i = \frac{E_c + E_v}{2} + \frac{k_B T}{2} \ln\left(\frac{N_v}{N_c}\right) = E_{\text{midgap}} + \frac{3}{4} k_B T \ln\left(\frac{m_{dh}^*}{m_{de}^*}\right)$$

Because $\frac{3}{4} k_B T \ln(m_{dh}^*/m_{de}^*)$ is only a few millielectronvolts at $300\text{ K}$ ($\approx -13\text{ meV}$ in $\text{Si}$, $+35\text{ meV}$ in $\text{GaAs}$), $E_i$ lies very close to the middle of the band gap. Expressing $n_0$ and $p_0$ relative to $E_i$ gives the symmetric **intrinsic-referenced equations**:

$$n_0 = n_i \exp\left(\frac{E_F - E_i}{k_B T}\right), \qquad p_0 = n_i \exp\left(\frac{E_i - E_F}{k_B T}\right)$$

2. **Extrinsic $n$-Type Fermi Level ($n_0 \gg n_i$):**

$$E_F - E_i = k_B T \ln\left(\frac{n_0}{n_i}\right) \quad \text{or} \quad E_c - E_F = k_B T \ln\left(\frac{N_c}{n_0}\right)$$

3. **Extrinsic $p$-Type Fermi Level ($p_0 \gg n_i$):**

$$E_i - E_F = k_B T \ln\left(\frac{p_0}{n_i}\right) \quad \text{or} \quad E_F - E_v = k_B T \ln\left(\frac{N_v}{p_0}\right)$$

### 3.5.4 Charge neutrality

Every bulk homogeneous semiconductor must remain macroscopically electrically neutral. Summing all positive charge densities (mobile holes $p_0$ and positively ionized donors $N_d^+$) and setting them equal to all negative charge densities (mobile electrons $n_0$ and negatively ionized acceptors $N_a^-$) yields the **space-charge neutrality equation**:

$$p_0 + N_d^+ = n_0 + N_a^-$$

where the ionized impurity concentrations are governed by Fermi-Dirac occupancy with spin-degeneracy factors ($g_d = 2$ for donors, $g_a = 4$ for acceptors):

$$N_d^+ = \frac{N_d}{1 + g_d \exp\left(\frac{E_F - E_d}{k_B T}\right)}, \qquad N_a^- = \frac{N_a}{1 + g_a \exp\left(\frac{E_a - E_F}{k_B T}\right)}$$

Under **complete ionization** ($N_d^+ \approx N_d$, $N_a^- \approx N_a$), substituting $p_0 = n_i^2 / n_0$ into $p_0 + N_d = n_0 + N_a$ yields a quadratic equation in $n_0$:

$$n_0^2 - (N_d - N_a) n_0 - n_i^2 = 0$$

Solving the quadratic formula gives the exact general equilibrium carrier concentrations for any compensated or uncompensated non-degenerate semiconductor:

$$n_0 = \frac{N_d - N_a}{2} + \sqrt{\left(\frac{N_d - N_a}{2}\right)^2 + n_i^2}, \qquad p_0 = \frac{N_a - N_d}{2} + \sqrt{\left(\frac{N_a - N_d}{2}\right)^2 + n_i^2}$$

### 3.5.5 Temperature dependence of carrier concentration

Plotting majority carrier concentration $n_0$ (for an $n$-type semiconductor with donor concentration $N_d$) versus inverse temperature $1000/T$ reveals three distinct physical regimes.

### 3.5.6 Freeze-out, extrinsic, and intrinsic regimes

1. **Freeze-Out Regime (Low $T$, e.g., $T < 100\text{ K}$ in $\text{Si}$):** Thermal energy $k_B T$ is smaller than the dopant ionization energy $\Delta E_d$. Electrons remain bound to donor atoms ($N_d^+ \ll N_d$), and $n_0$ increases exponentially with temperature as $n_0 \propto \exp(-\Delta E_d / 2 k_B T)$ (or $-\Delta E_d / k_B T$ if partially compensated).
2. **Extrinsic (Saturation / Exhaustion) Regime (Moderate $T$, e.g., $100\text{ K} \lesssim T \lesssim 500\text{ K}$ in $\text{Si}$):** Virtually all shallow donors are ionized ($N_d^+ \approx N_d$) while intrinsic thermal generation across $E_g$ remains negligible ($n_i \ll N_d$). Consequently, **majority carrier concentration is constant and independent of temperature**:

$$n_0 \approx N_d \quad (\text{constant}), \qquad p_0 \approx \frac{n_i^2(T)}{N_d} \propto T^3 \exp\left(-\frac{E_g}{k_B T}\right)$$

Semiconductor devices are engineered to operate within this flat extrinsic plateau so circuit behavior stays predictable across ambient temperature swings.
3. **Intrinsic Regime (High $T$, e.g., $T > 500\text{ K}$ in $\text{Si}$):** Intrinsic carrier concentration $n_i(T)$ grows exponentially until $n_i(T) \gg N_d$. Thermally generated electron-hole pairs overwhelm the intentional doping ($n_0 \approx p_0 \approx n_i(T)$), destroying $p\text{-}n$ junctions and causing device failure. Wide-band-gap semiconductors ($\text{SiC}$, $\text{GaN}$) have vastly smaller $n_i(T)$, extending their extrinsic operating ceiling above $600^\circ\text{C}$.

![Figure 3.6](./assets/Figure-3.6.png)
> *Figure 3.6: Majority electron concentration $\ln(n_0)$ versus reciprocal temperature $1000/T$ for an $n$-type semiconductor illustrating the freeze-out, extrinsic plateau ($n_0 \approx N_d$), and high-temperature intrinsic ($n_0 \approx n_i$) regimes.*

### 3.5.7 Fermi level versus temperature and doping

* **Effect of Doping (at fixed $T$):** Increasing donor concentration $N_d$ shifts $E_F$ upward toward $E_c$; increasing acceptor concentration $N_a$ shifts $E_F$ downward toward $E_v$.
* **Effect of Temperature (at fixed $N_d$):**
  * At $T \to 0\text{ K}$ (freeze-out), $E_F$ lies halfway between the donor level $E_d$ and the conduction-band edge $E_c$: $E_F(0\text{ K}) = \frac{E_c + E_d}{2}$.
  * As $T$ rises through the extrinsic regime, $E_F$ moves steadily downward toward $E_i$ because $N_c(T) \propto T^{3/2}$ increases while $n_0 \approx N_d$ stays constant ($E_c - E_F = k_B T \ln(N_c/N_d)$).
  * At high temperatures (intrinsic regime), $E_F$ converges onto the intrinsic midgap level $E_i$.

![Figure 3.7](./assets/Figure-3.7.png)
> *Figure 3.7: Variation of the Fermi level $E_F$ with temperature $T$ across multiple $n$-type ($N_d$) and $p$-type ($N_a$) doping concentrations, showing convergence from impurity levels at $0\text{ K}$ toward $E_i$ at high temperature.*

---

## 3.6 Band Diagrams and Fermi Level Concepts

### 3.6.1 Fermi level in equilibrium system is constant

A foundational theorem of statistical thermodynamics states that **in any system at thermal equilibrium (zero net current, zero external bias, uniform temperature), the Fermi level $E_F$ is spatially constant throughout the entire system**:

$$\frac{dE_F}{dx} = 0 \qquad (\text{Thermal Equilibrium})$$

If $E_F$ differed between two adjacent regions in contact, electrons at energy $E$ on the higher-$E_F$ side would have a higher occupation probability $f(E)$ than empty states at the same energy on the lower-$E_F$ side, driving a net spontaneous particle flow until charge transfer aligns the Fermi levels everywhere.

### 3.6.2 Work function and electron affinity

To align energy bands across dissimilar materials (metals, insulators, and semiconductors), two material-specific reference energies measured relative to the **vacuum level $E_{\text{vac}}$** (the energy of a stationary electron just outside the crystal surface free of surface forces) are defined:

* **Electron Affinity ($q\chi$):** The energy required to excite an electron from the **bottom of the conduction band $E_c$** to the vacuum level $E_{\text{vac}}$:

$$q\chi = E_{\text{vac}} - E_c$$

Because both $E_{\text{vac}}$ and $E_c$ are intrinsic properties of the host crystal lattice, **$\chi$ is independent of doping** (for non-degenerate doping).
* **Work Function ($q\Phi_s$ or $q\Phi_m$):** The energy required to remove an electron from the **Fermi level $E_F$** to the vacuum level $E_{\text{vac}}$:

$$q\Phi_s = E_{\text{vac}} - E_F = q\chi + (E_c - E_F)$$

Unlike electron affinity, the semiconductor work function $q\Phi_s$ **depends on doping** because $E_c - E_F$ varies with $N_d$ and $N_a$.

### 3.6.3 Vacuum level and band bending

Because $q\chi = E_{\text{vac}} - E_c$ and $E_g = E_c - E_v$ are constant across a homogeneously composed semiconductor, the vacuum level $E_{\text{vac}}(x)$, conduction-band edge $E_c(x)$, intrinsic level $E_i(x)$, and valence-band edge $E_v(x)$ must remain **strictly parallel** to one another at every spatial position $x$.

Whenever an electrostatic potential $\psi(x)$ varies with position $x$ (such as across a PN junction depletion region, MOS surface space-charge layer, or graded doping profile), the potential energy of a negatively charged electron is $-q\psi(x)$, causing all band edges to curve smoothly—a phenomenon called **band bending**:

$$E_c(x) = E_{c,\text{ref}} - q\psi(x), \qquad E_i(x) = E_{i,\text{ref}} - q\psi(x), \qquad E_v(x) = E_{v,\text{ref}} - q\psi(x)$$

Differentiating with respect to $x$ relates the spatial slope of the energy bands directly to the internal **electric field $\mathcal{E}(x) = -\frac{d\psi}{dx}$**:

$$\mathcal{E}(x) = -\frac{d\psi(x)}{dx} = \frac{1}{q}\frac{dE_c(x)}{dx} = \frac{1}{q}\frac{dE_i(x)}{dx} = \frac{1}{q}\frac{dE_v(x)}{dx}$$

> [!tip] Tip
> **Reading Band Diagrams Visually:** Because an electron's energy increases *upward* while electrostatic potential $\psi(x)$ acts on charge $-q$, **energy bands bend downward where electrostatic potential is more positive** (attracting electrons like a ball rolling downhill) and **bend upward where electrostatic potential is more negative** (attracting holes like a bubble floating upward).

### 3.6.4 Graded doping and built-in field

Consider a non-uniformly doped $n$-type semiconductor in thermal equilibrium whose donor concentration $N_d(x)$ varies smoothly with position $x$ (e.g., an ion-implanted or diffused emitter/base profile).

**Derivation of the Built-In Electric Field:**
Because the crystal is in thermal equilibrium, $E_F$ is constant ($\frac{dE_F}{dx} = 0$), whereas the local electron concentration $n_0(x) \approx N_d(x)$ varies with $x$:

$$n_0(x) = n_i \exp\left(\frac{E_F - E_i(x)}{k_B T}\right)$$

Taking the natural logarithm and solving for $E_i(x)$:

$$E_i(x) = E_F - k_B T \ln\left(\frac{n_0(x)}{n_i}\right)$$

Differentiating with respect to $x$ (with $\frac{dE_F}{dx} = 0$) and applying $\mathcal{E}_{\text{bi}}(x) = \frac{1}{q}\frac{dE_i(x)}{dx}$:

$$\mathcal{E}_{\text{bi}}(x) = \frac{1}{q}\left[-\frac{k_B T}{n_0(x)}\frac{dn_0(x)}{dx}\right] = -\frac{k_B T}{q}\frac{1}{n_0(x)}\frac{dn_0(x)}{dx} = -\frac{V_T}{N_d(x)}\frac{dN_d(x)}{dx}$$

where $V_T = \frac{k_B T}{q}$ is the **thermal voltage** ($\approx 25.85\text{ mV}$ at $300\text{ K}$).

Physically, majority electrons tend to diffuse from regions of high concentration toward regions of low concentration, leaving behind uncompensated positively charged donor ions $N_d^+(x)$. This charge separation establishes a **built-in electric field $\mathcal{E}_{\text{bi}}(x)$** whose inward drift force exactly cancels the outward diffusion tendency at every point in equilibrium. (In modern BJTs, a graded base doping profile uses this built-in field to accelerate minority carriers across the base, reducing base transit time.)

![Figure 3.8](./assets/Figure-3.8.png)
> *Figure 3.8: Equilibrium energy-band diagram of a non-uniformly doped $n$-type semiconductor ($N_d(x)$ decreasing from left to right), showing a flat Fermi level $E_F$, upward-sloping band edges ($E_c, E_i, E_v$), and the resulting built-in electric field $\mathcal{E}_{\text{bi}}(x)$.*

---

[[INDEX|← Syllabus]] | [[02-Atoms-Electrons-and-Quantum-Mechanics|← Previous]] | [[04-Carrier-Transport|Next →]]