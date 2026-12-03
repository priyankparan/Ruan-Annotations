---
subject: "Solid State Electronic Devices"
topic: 17
status: figures-pending
tags:
  - ec
  - solid-state-electronic-devices
---

[[INDEX|← Syllabus]] | [[16-High-Frequency-and-High-Power-Devices|← Previous]] | [[18-Device-Modeling-and-Characterization|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 17. Integrated Circuit Fabrication Technology

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((IC Fabrication Technology))
    Process Fundamentals
      Cleanroom Classes and HEPA-ULPA
      RCA Wafer Cleaning
      FEOL MOL BEOL Process Flow
    Thermal Oxidation
      Deal-Grove Linear-Parabolic Model
      Dry vs Wet Oxidation
      Dopant Redistribution and Segregation
      Gate Oxide Integrity
    Doping Techniques
      Ficks Laws of Diffusion
      Constant-Source and Limited-Source Profiles
      Junction Depth and Sheet Resistance
      Ion Implantation Range and Straggle
      Channeling Damage and RTA Annealing
    Lithography
      Photoresist Chemistry
      Rayleigh Resolution and Depth of Focus
      Immersion EUV E-Beam Multiple Patterning
    Etching and Deposition
      Wet Isotropic vs Dry Anisotropic RIE
      CVD PVD ALD and Selective Epitaxy
    Metallization and Interconnects
      Aluminum vs Copper Damascene
      Low-k Dielectrics and CMP
      Electromigration Reliability
    Device Process Flows and Passives
      PN Diode BJT CMOS BiCMOS FinFET Flows
      LOCOS STI and Self-Aligned Gate
      Integrated Resistors Capacitors Inductors
      Testing Packaging Yield and Failure Physics
```

---

## 17.1 Process Fundamentals

Modern Very-Large-Scale Integration (VLSI) manufacturing constructs billions of nanoscale transistors and multi-level metallic interconnects simultaneously on $300\text{ mm}$ single-crystal silicon wafers using repeated cycles of **film growth/deposition**, **photolithographic patterning**, **etching**, and **selective doping**.

### 17.1.1 Cleanroom and contamination control

Because a dust particle larger than one-tenth of the minimum transistor feature size ($< 2\text{–}5\text{ nm}$ in advanced nodes) can short-circuit adjacent metal lines or rupture a gate dielectric, IC fabrication takes place inside strictly controlled **cleanrooms**:

* **Cleanroom Classification (ISO 14644-1 / Federal Standard 209E):** Defined by the maximum allowable number of airborne particles per unit air volume. An **ISO Class 3 (Class 1)** cleanroom permits fewer than $1$ particle ($\ge 0.5\ \mu\text{m}$) per cubic foot ($35\text{ particles/m}^3$ for $\ge 0.5\ \mu\text{m}$), maintained by vertical laminar airflow through ceiling-mounted **ULPA (Ultra-Low Particulate Air)** filters ($99.9995\%$ efficiency at $0.12\ \mu\text{m}$), positive room pressurization, full bunny suits, and isolated SMIF/FOUP wafer pods.

### 17.1.2 Wafer cleaning

Before every high-temperature furnace or deposition step, wafers undergo the industry-standard **RCA Clean** (developed by Werner Kern at RCA) to eliminate organic films, trace transition metals, and particles without roughening the silicon surface:

1. **SC-1 (Standard Clean 1 — Organic & Particle Removal):** $\text{NH}_4\text{OH} : \text{H}_2\text{O}_2 : \text{H}_2\text{O}$ ($1:1:5$) at $75\text{–}80^\circ\text{C}$ oxidizes organic residues and lifts particles via gentle electrostatic repulsion and slight surface etching.
2. **Dilute HF Dip:** Brief immersion in diluted hydrofluoric acid ($\text{HF} : \text{H}_2\text{O}$, $1:50$) strips the thin chemical oxide along with trapped metallic contaminants, leaving a hydrophobic hydrogen-terminated silicon surface ($\equiv\text{Si–H}$).
3. **SC-2 (Standard Clean 2 — Metallic Ion Removal):** $\text{HCl} : \text{H}_2\text{O}_2 : \text{H}_2\text{O}$ ($1:1:6$) at $75\text{–}80^\circ\text{C}$ dissolves alkali and transition-metal ions ($\text{Na}^+, \text{Fe}^{3+}, \text{Cu}^{2+}$) into soluble chloride complexes, followed by ultra-pure deionized (DI) water rinsing and spin/Marangoni drying.

### 17.1.3 Process flow overview

Complete IC fabrication divides cleanly into **three sequential manufacturing phases**:

1. **Front-End-of-Line (FEOL):** Formation of active semiconductor devices directly in the silicon wafer—isolation trenches (STI), retrograde wells, gate dielectric and gate electrode, source/drain extensions, halo implants, deep source/drain junctions, and activation anneals.
2. **Middle-of-Line (MOL / MEOL):** Formation of self-aligned silicides ($\text{NiSi}$), pre-metal dielectric (PMD) planarization, and local tungsten ($\text{W}$) contact plugs connecting individual transistor gates, sources, and drains up to the first metal layer.
3. **Back-End-of-Line (BEOL):** Sequential deposition, patterning, and CMP planarization of $8\text{ to }15+$ stacked layers of copper ($\text{Cu}$) interconnect wires and vias embedded in low-$\kappa$ dielectrics, terminating in top bond pads and passivation layers.


![Figure 17.9](./assets/Figure-17.9.png)
> *Figure 17.9: Planar silicon IC fabrication cycle: thermal oxidation, photolithography exposure, plasma/wet etching, ion implantation, and rapid thermal annealing.*

## 17.2 Oxidation

Thermal oxidation converts single-crystal silicon directly into amorphous **silicon dioxide ($\text{SiO}_2$)** at $800\text{–}1200^\circ\text{C}$. Because $\text{SiO}_2$ has a lower molecular density than crystalline $\text{Si}$, growing an oxide layer of thickness $x_o$ consumes $0.44\, x_o$ of underlying silicon, shifting the $\text{Si/SiO}_2$ interface inward into pristine bulk silicon.

### 17.2.1 Deal-Grove model

**Derivation of the Deal-Grove Linear-Parabolic Oxidation Law:**
Oxidant species ($\text{O}_2$ or $\text{H}_2\text{O}$) travel from the bulk gas stream to the $\text{Si/SiO}_2$ interface through **three consecutive steady-state fluxes** ($F_1 = F_2 = F_3 = F$):

1. **Gas-Phase Mass Transport to Outer Oxide Surface:** $F_1 = h_g (C^* - C_0)$, where $C^*$ is the equilibrium oxidant concentration in the oxide (proportional to gas partial pressure via Henry's law) and $C_0$ is the actual concentration at the outer oxide surface ($x = 0$).
2. **Fickian Diffusion Across Existing Oxide Thickness $x_o$:** $F_2 = D_{\text{ox}} \frac{C_0 - C_i}{x_o}$, where $D_{\text{ox}}$ is oxidant diffusivity in $\text{SiO}_2$ and $C_i$ is oxidant concentration at the $\text{Si/SiO}_2$ interface ($x = x_o$).
3. **Interfacial Chemical Reaction with Silicon:** $F_3 = k_s C_i$, where $k_s$ is the first-order surface reaction rate constant.

Equating $F_1 = F_2 = F_3 = F$ eliminates the intermediate concentrations $C_0$ and $C_i$:

$$
F = \frac{k_s C^*}{1 + \dfrac{k_s}{h_g} + \dfrac{k_s x_o}{D_{\text{ox}}}}
$$

If $N_1$ oxidant molecules are incorporated per unit volume of grown $\text{SiO}_2$ ($N_1 = 2.2 \times 10^{22}\text{ cm}^{-3}$ for dry $\text{O}_2$; $4.4 \times 10^{22}\text{ cm}^{-3}$ for $\text{H}_2\text{O}$), the oxide growth rate is $\frac{dx_o}{dt} = \frac{F}{N_1}$:

$$
\frac{dx_o}{dt} = \frac{B}{2 x_o + A}
$$

where $B = \frac{2 D_{\text{ox}} C^*}{N_1}$ is the **parabolic rate constant** and $\frac{B}{A} = \frac{k_s h_g C^*}{N_1 (k_s + h_g)}$ is the **linear rate constant**. Integrating from initial oxide thickness $x_o(0) = x_i$ at $t = 0$ yields the **Deal-Grove quadratic equation**:

$$
x_o^2 + A x_o = B(t + \tau), \qquad \tau = \frac{x_i^2 + A x_i}{B}
$$

Solving for $x_o(t)$:

$$
x_o(t) = \frac{A}{2}\left[\sqrt{1 + \frac{4 B (t + \tau)}{A^2}} - 1\right]
$$

**Two Limiting Growth Regimes:**
* **Thin-Oxide Linear (Reaction-Limited) Regime ($t + \tau \ll A^2 / 4B$):** Oxidant diffuses across the thin oxide almost instantaneously; growth is limited by the interfacial reaction rate:
  $$x_o(t) \approx \frac{B}{A}(t + \tau)$$
* **Thick-Oxide Parabolic (Diffusion-Limited) Regime ($t \gg A^2 / 4B$):** Growth is limited by slow oxidant diffusion through the thick oxide layer, slowing as $x_o$ grows:
  $$x_o(t) \approx \sqrt{B t}$$

![Figure 17.1](./assets/Figure-17.1.png)
> *Figure 17.1: (a) Oxidant concentration profile across the gas boundary layer and growing $\text{SiO}_2$ film in the Deal-Grove model, and (b) log-log plot of oxide thickness $x_o(t)$ versus oxidation time showing the linear ($x_o \propto t$) and parabolic ($x_o \propto \sqrt{t}$) regimes.*

### 17.2.2 Dry and wet oxidation

* **Dry Oxidation ($\text{Si} + \text{O}_2 \to \text{SiO}_2$):** Uses pure anhydrous $\text{O}_2$. Lower solid solubility of $\text{O}_2$ in $\text{SiO}_2$ yields slow, controllable growth rates ($B/A$ and $B$ small), producing ultra-dense, low-trap-density oxides used for thin **gate dielectrics** and tunneling oxides.
* **Wet (Pyrogenic Steam) Oxidation ($\text{Si} + 2\text{H}_2\text{O} \to \text{SiO}_2 + 2\text{H}_2$):** Combusts $\text{H}_2$ and $\text{O}_2$ directly in the furnace inlet to form pure steam. Because $\text{H}_2\text{O}$ has $\sim 1000\times$ higher solubility in $\text{SiO}_2$ than $\text{O}_2$, wet oxidation grows $5\text{–}10\times$ faster, making it ideal for thick **masking and field isolation oxides** ($> 100\text{ nm}$).

### 17.2.3 Oxide thickness and growth rate

Both rate constants follow thermally activated Arrhenius relationships: $B/A \propto \exp(-E_{a,\text{lin}} / k_B T)$ ($E_{a,\text{lin}} \approx 2.0\text{ eV}$, matching the $\text{Si–Si}$ bond-breaking energy) and $B \propto \exp(-E_{a,\text{par}} / k_B T)$ ($E_{a,\text{par}} \approx 1.23\text{ eV}$ for dry $\text{O}_2$; $0.78\text{ eV}$ for $\text{H}_2\text{O}$). Growth rate also increases linearly with oxidant partial pressure (**high-pressure oxidation, HIPOX**, allowing lower oxidation temperatures) and depends on substrate orientation: $(111)$ silicon oxidizes $\sim 1.68\times$ faster than $(100)$ silicon in the linear regime due to higher surface bond density.

### 17.2.4 Dopant redistribution during oxidation

As the $\text{Si/SiO}_2$ interface advances into the substrate, existing dopants redistribute according to their **equilibrium segregation coefficient** $m_{\text{seg}} = \frac{C_{\text{Si}}}{C_{\text{SiO}_2}}$:
* **Boron ($m_{\text{seg}} \approx 0.3 < 1$):** Boron dissolves preferentially into the growing $\text{SiO}_2$, **depleting boron** near the silicon surface (which lowers NMOS threshold voltage unless compensated).
* **Phosphorus, Arsenic, Antimony ($m_{\text{seg}} \approx 10 > 1$):** Rejected by the advancing oxide, causing **dopant pile-up** in the silicon right ahead of the interface.

### 17.2.5 Gate oxide quality

Ultra-thin gate oxides require sub-angstrom thickness uniformity, low fixed charge $Q_f$, low interface trap density $D_{it}$ (achieved via $(100)$ wafers and post-metallization forming-gas annealing), and trace $\text{HCl}$ / $\text{DCE}$ additions during oxidation to getter mobile alkali ions ($\text{Na}^+$).

## 17.3 Doping Techniques

### 17.3.1 Diffusion: Fick's laws

At elevated temperatures ($900\text{–}1150^\circ\text{C}$), substitutional dopants migrate via thermally activated vacancy and interstitialcy jumps governed by **Fick's two laws of diffusion**:

1. **Fick's First Law (Particle Flux $\mathbf{J}_{\text{diff}}$):**
   $$\mathbf{J}_{\text{diff}} = -D \nabla C$$
2. **Fick's Second Law (Continuity of Dopant Atoms):** Substituting $\mathbf{J}_{\text{diff}}$ into $\frac{\partial C}{\partial t} = -\nabla \cdot \mathbf{J}_{\text{diff}}$ for a concentration-independent diffusivity $D$:
   $$\frac{\partial C(x, t)}{\partial t} = D \frac{\partial^2 C(x, t)}{\partial x^2}$$

### 17.3.2 Constant-source and limited-source diffusion

1. **Constant-Source Diffusion (Pre-Deposition):** Surface concentration is held constant at $C(0, t) = C_s$ (solid solubility limit) with $C(\infty, t) = 0$ and $C(x, 0) = 0$. Solving Fick's second law yields the **complementary error function ($\text{erfc}$)** profile:
   $$C(x, t) = C_s \, \text{erfc}\left(\frac{x}{2\sqrt{D t}}\right), \qquad \text{erfc}(u) = 1 - \frac{2}{\sqrt{\pi}}\int_0^u e^{-\xi^2}\, d\xi$$
   Total integrated dopant dose ($\text{atoms/cm}^2$) introduced per unit area is $Q(t) = \int_0^\infty C(x, t)\, dx = \frac{2}{\sqrt{\pi}} C_s \sqrt{D t}$.
2. **Limited-Source Diffusion (Drive-In):** A fixed pre-deposited dose $Q_0$ ($\text{atoms/cm}^2$) at $x = 0$ diffuses deeper into the wafer with zero surface flux ($\left.\frac{\partial C}{\partial x}\right|_{x=0} = 0$), yielding a **Gaussian** profile:
   $$C(x, t) = \frac{Q_0}{\sqrt{\pi D t}} \exp\left(-\frac{x^2}{4 D t}\right)$$
   Notice that surface concentration $C(0, t) = \frac{Q_0}{\sqrt{\pi D t}}$ decreases as $t^{-1/2}$ during drive-in.

### 17.3.3 Junction depth and sheet resistance

* **Metallurgical Junction Depth ($x_j$):** Depth at which diffused dopant concentration equals the uniform opposite-type background substrate concentration $C_B$:
  $$x_j = 2\sqrt{D t} \, \text{erfc}^{-1}\left(\frac{C_B}{C_s}\right)\ \text{(erfc)}, \qquad x_j = \sqrt{4 D t \ln\left(\frac{Q_0}{C_B \sqrt{\pi D t}}\right)}\ \text{(Gaussian)}$$
* **Diffused Layer Sheet Resistance ($R_s$):** Integrating conductivity across $0 \le x \le x_j$ gives:
  $$R_s = \left[\int_0^{x_j} q \, \mu(x) \, \big|C(x) - C_B\big|\, dx\right]^{-1} \quad (\Omega/\square)$$

### 17.3.4 Diffusion coefficients and temperature dependence

Diffusivity follows an Arrhenius dependence $D(T) = D_0 \exp(-E_a / k_B T)$ with activation energies $E_a \approx 3.4\text{–}4.1\text{ eV}$ for substitutional dopants ($\text{B}, \text{P}, \text{As}, \text{Sb}$). Notably, **Boron and Phosphorus diffuse $\sim 10\times$ faster than Arsenic and Antimony**, making $\text{As}$ and $\text{Sb}$ ideal for shallow source/drain extensions and buried layers.

### 17.3.5 Ion implantation: range and straggle

**Ion implantation** accelerates ionized dopant species ($\text{B}^+, \text{BF}_2^+, \text{P}^+, \text{As}^+$) at $1\text{ keV–}3\text{ MeV}$ into the wafer. Stopping via nuclear collisions (dominant at low energies, causing lattice damage) and electronic drag (dominant at high energies), implanted ions come to rest in a **Gaussian depth distribution**:

$$
C(x) = \frac{\Phi}{\sqrt{2\pi}\,\Delta R_p}\exp\left[-\frac{(x - R_p)^2}{2\Delta R_p^2}\right]
$$

where $\Phi$ ($\text{ions/cm}^2$) is the implanted dose, $R_p$ is the **projected range** (peak depth, controlled by beam energy), and $\Delta R_p$ is the **projected straggle** (standard deviation).

![Figure 17.2](./assets/Figure-17.2.png)
> *Figure 17.2: Comparison of normalized doping depth profiles $C(x)$ produced by (a) constant-source $\text{erfc}$ diffusion, (b) limited-source Gaussian drive-in diffusion, and (c) subsurface Gaussian ion implantation with projected range $R_p$ and straggle $\Delta R_p$.*

### 17.3.6 Channeling and damage

* **Ion Channeling:** If the ion beam enters parallel to an open low-index crystallographic axis such as $\langle 110 \rangle$ or $\langle 100 \rangle$ in the diamond lattice (packing fraction $34\%$), ions steer gently down open atomic channels with few nuclear collisions, creating an uncontrolled deep exponential tail. Channeling is suppressed by **tilting the wafer $7^\circ$ off-axis** and implanting through a thin amorphous **screen oxide** ($\sim 5\text{–}10\text{ nm}$).
* **Crystal Damage:** Energetic ions knock host silicon atoms off lattice sites, creating Frenkel pairs or even a continuous **amorphous surface layer** at high doses ($\Phi \gtrsim 10^{15}\text{ cm}^{-2}$).

### 17.3.7 Annealing and activation

Post-implant **thermal annealing** repairs lattice damage (via solid-phase epitaxial regrowth from the underlying crystalline substrate) and moves interstitial dopant atoms onto electrically active substitutional lattice sites (**dopant activation**).

### 17.3.8 Rapid thermal annealing

To achieve $> 95\%$ electrical activation while keeping dopant diffusion $\sqrt{D t} < 1\text{–}2\text{ nm}$ in ultra-shallow junctions, modern fabs use **Rapid Thermal Annealing (RTA)** ($1000\text{–}1100^\circ\text{C}$ for $1\text{–}10\text{ s}$), **spike annealing** ($< 1\text{ s}$ peak), and **millisecond laser/flash annealing** ($\sim 1300^\circ\text{C}$ for $\sim 1\text{ ms}$).

## 17.4 Lithography

**Lithography** defines every device geometry and interconnect pattern on the wafer, setting the minimum feature size (technology node) and transistor density.

### 17.4.1 Photoresist and exposure

1. **Spin Coating & Soft Bake:** Liquid **photoresist** (resin + photoactive compound + solvent) is spun onto the wafer at $2000\text{–}5000\text{ rpm}$ to form a uniform film ($50\text{–}500\text{ nm}$) and baked to drive off solvent.
2. **Optical Exposure & Post-Exposure Bake (PEB):** Deep-UV light passes through a $4\times$ reduction **reticle (photomask)** via projection optics onto the resist. In modern **Chemically Amplified Resists (CAR)**, each absorbed photon generates a photoacid molecule that catalyzes hundreds of polymer deprotection reactions during PEB, boosting sensitivity.
3. **Development:** In **positive photoresist**, exposed regions become soluble in alkaline developer (TMAH) and wash away, transferring the mask pattern directly; in **negative photoresist**, exposed regions cross-link and remain behind.

### 17.4.2 Optical lithography and resolution

In projection optical lithography using illumination wavelength $\lambda$ and projection lens **Numerical Aperture** $\text{NA} = n \sin\theta_{\max}$, the minimum resolvable half-pitch **critical dimension (CD / resolution $R$)** is governed by the **Rayleigh resolution criterion**:

$$
R = k_1 \frac{\lambda}{\text{NA}}
$$

where $k_1$ is the dimensionless process factor ($k_1 \approx 0.25\text{–}0.40$ with Resolution Enhancement Techniques such as **Optical Proximity Correction [OPC]**, **Phase-Shift Masks [PSM]**, and **Off-Axis Illumination [OAI]**).

### 17.4.3 Depth of focus

The **Depth of Focus (DOF)**—the vertical tolerance within which the projected aerial image stays sharply focused across wafer topography—scales inversely with $\text{NA}^2$:

$$
\text{DOF} = k_2 \frac{\lambda}{\text{NA}^2}
$$

Because maximizing resolution ($\text{NA} \uparrow,\ \lambda \downarrow$) shrinks DOF rapidly, modern IC manufacturing requires sub-nanometer global wafer flatness via **Chemical Mechanical Polishing (CMP)**.

### 17.4.4 Immersion lithography

**193nm Immersion Lithography (193i)** places a drop of ultra-pure deionized water ($n_{\text{water}} = 1.44$ at $\lambda = 193\text{ nm}$ ArF excimer laser) between the final projection lens and the wafer. Raising the refractive index from $1.0$ (air) to $1.44$ increases the effective numerical aperture from $\text{NA} < 1$ up to $\text{NA} = 1.35$, shrinking single-exposure resolution down to $\sim 38\text{ nm}$ while simultaneously improving DOF.

### 17.4.5 EUV lithography

**Extreme Ultraviolet (EUV) Lithography** slashes wavelength by $14\times$—from $193\text{ nm}$ down to $\lambda = 13.5\text{ nm}$ (generated by hitting molten tin droplets with a high-power $\text{CO}_2$ laser plasma). Because all materials (including glass lenses and air) strongly absorb $13.5\text{ nm}$ radiation, EUV scanners operate in **high vacuum** and replace refractive glass lenses with **reflective $\text{Mo/Si}$ multilayer Bragg mirrors** ($\text{NA} = 0.33$, and $\text{NA} = 0.55$ High-NA EUV), enabling single-exposure patterning below $10\text{–}13\text{ nm}$.

### 17.4.6 Electron-beam lithography

**Electron-Beam Lithography (EBL)** scans a tightly focused electron beam ($10\text{–}100\text{ keV}$, de Broglie wavelength $< 0.01\text{ nm}$) directly across an electron-sensitive resist (PMMA / HSQ) without a photomask. EBL achieves sub-$5\text{ nm}$ resolution (limited only by forward/backscattered **proximity effects**), making it indispensable for fabricating photomasks and R&D nanodevices, though serial pixel-by-pixel writing makes it too slow for high-volume wafer production.

### 17.4.7 Multiple patterning

To print features smaller than a single optical exposure allows, **multiple patterning** decomposes a dense layout into two or more sparser masks:
* **LELE (Litho-Etch-Litho-Etch):** Prints and etches two interleaved sub-masks sequentially (doubling pitch density, subject to overlay alignment error).
* **SADP / SAQP (Self-Aligned Double / Quadruple Patterning):** Prints coarse sacrificial mandrels, deposits conformal sidewall spacers of exact atomic thickness, etches away the mandrels, and uses the remaining spacers as self-aligned hard masks—doubling (SADP) or quadrupling (SAQP) FinFET fin and interconnect line density with zero overlay error.

![Figure 17.3](./assets/Figure-17.3.png)
> *Figure 17.3: (a) Optical projection lithography system showing photomask, reduction lens (NA), and Rayleigh resolution/DOF trade-off, and (b) Self-Aligned Double Patterning (SADP) sequence using sacrificial mandrels and conformal sidewall spacers to halve pitch.*

## 17.5 Etching and Deposition

### 17.5.1 Wet etching

Uses liquid chemical solutions (e.g., $\text{HF}$ for $\text{SiO}_2$, hot $\text{H}_3\text{PO}_4$ for $\text{Si}_3\text{N}_4$, $\text{KOH}$ for $\text{Si}$) to dissolve exposed films. Wet etching offers ultra-high **selectivity** ($S = \text{etch rate of target} / \text{etch rate of mask/underlayer} > 100:1$) and zero plasma damage, but is **isotropic** (etching equally in vertical and lateral directions, creating circular undercut beneath the mask) except for crystal-plane-dependent alkaline silicon etches.

### 17.5.2 Dry etching: plasma, RIE

**Reactive Ion Etching (RIE)** combines chemical reaction with directional physical ion bombardment inside a low-pressure RF glow-discharge plasma:
1. Feedstock gases (e.g., $\text{CF}_4, \text{SF}_6$ for $\text{Si}$; $\text{CHF}_3$ for $\text{SiO}_2$; $\text{Cl}_2, \text{HBr}$ for polysilicon/metal) dissociate into reactive neutral radicals and positive ions.
2. Self-biasing of the powered wafer electrode accelerates positive ions vertically downward onto the wafer surface, breaking surface bonds and clearing sidewall polymer passivation exclusively on horizontal surfaces while polymer deposits protect vertical sidewalls.

### 17.5.3 Selectivity and anisotropy

Etch performance is quantified by **selectivity** $S$ and **degree of anisotropy** $A_f = 1 - \frac{R_{\text{lateral}}}{R_{\text{vertical}}}$:
* $A_f = 0$ ($R_{\text{lat}} = R_{\text{vert}}$): Perfectly **isotropic** wet etch.
* $A_f = 1$ ($R_{\text{lat}} = 0$): Perfectly **anisotropic** vertical-wall RIE etch, mandatory for submicron gate electrodes, contact holes, and STI trenches.

![Figure 17.4](./assets/Figure-17.4.png)
> *Figure 17.4: Cross-sectional etch profiles comparing (a) isotropic wet etching with lateral mask undercut ($A_f = 0$) and (b) anisotropic Reactive Ion Etching (RIE) with vertical sidewalls ($A_f = 1$).*

### 17.5.4 Chemical vapor deposition

**Chemical Vapor Deposition (CVD)** forms solid thin films via heterogeneous chemical reactions of gaseous precursors on a heated wafer:
* **APCVD / LPCVD:** Low-Pressure CVD ($\sim 0.1\text{–}1\text{ Torr}$, $550\text{–}800^\circ\text{C}$) operates in the surface-reaction-limited regime, yielding exceptional step coverage and batch throughput for polysilicon ($\text{SiH}_4$), $\text{Si}_3\text{N}_4$ ($\text{SiH}_2\text{Cl}_2 + \text{NH}_3$), and $\text{SiO}_2$ (TEOS).
* **PECVD:** Uses RF plasma energy to dissociate precursors at low substrate temperatures ($250\text{–}400^\circ\text{C}$), essential for depositing inter-layer dielectrics (ILDs) and passivation layers after aluminum or copper metallization is already on the wafer.

### 17.5.5 Physical vapor deposition

**Physical Vapor Deposition (PVD)**—primarily **magnetron sputtering**—bombards a high-purity solid metal target ($\text{Ti}, \text{Ta}, \text{Cu}, \text{Al}, \text{W}$) with energetic $\text{Ar}^+$ plasma ions; ejected target atoms travel line-of-sight and condense onto the wafer to form barrier liners, seed layers, and metal films.

### 17.5.6 Atomic layer deposition

**Atomic Layer Deposition (ALD)** splits a binary CVD reaction into **two sequential, self-limiting half-reactions** separated by inert gas purges:
1. Precursor A chemisorbs onto the wafer surface until **exactly one saturated atomic monolayer** forms (self-terminating).
2. Purge gas removes excess Precursor A.
3. Precursor B reacts exclusively with the adsorbed monolayer to form one exact atomic layer of solid film ($\sim 0.1\text{ nm/cycle}$), followed by a second purge.
ALD delivers **angstrom-level thickness control** and **$100\%$ conformal step coverage** inside ultra-high-aspect-ratio FinFET gates, GAA nanosheets, and 3D NAND/DRAM trenches (used for $\text{HfO}_2$ high-$\kappa$ dielectrics, $\text{TiN/TaN}$ metal gates, and $\text{Al}_2\text{O}_3$).

### 17.5.7 Epitaxy in IC processing

**Selective Epitaxial Growth (SEG)** deposits crystalline silicon or $\text{SiGe}$ exclusively on exposed single-crystal silicon windows (nucleation is suppressed on surrounding $\text{SiO}_2 / \text{Si}_3\text{N}_4$ dielectrics) to form raised source/drains, strained $\text{SiGe}$ PMOS pockets, and $\text{SiGe}$ HBT bases.

## 17.6 Metallization and Interconnects

### 17.6.1 Aluminum and copper metallization

* **Aluminum ($\text{Al}$):** Historically used via PVD deposition and RIE subtractive etching (alloyed with $1\%\ \text{Si}$ to prevent junction spiking and $0.5\%\ \text{Cu}$ to suppress electromigration), limited at nanoscale pitches by higher resistivity ($\rho_{\text{Al}} \approx 2.7\ \mu\Omega\cdot\text{cm}$) and difficulty dry-etching $\text{Cu}$.
* **Copper ($\text{Cu}$):** Adopted below the $180\text{ nm}$ node because $\text{Cu}$ has $\sim 40\%$ lower resistivity ($\rho_{\text{Cu}} \approx 1.7\ \mu\Omega\cdot\text{cm}$), reducing interconnect $RC$ delay, and $10\times$ higher electromigration resistance. Because $\text{Cu}$ diffuses rapidly into silicon (creating deep mid-gap recombination traps) and lacks volatile etch byproducts, $\text{Cu}$ interconnects are fabricated via the **Damascene process** encapsulated inside diffusion barriers ($\text{Ta/TaN}$).

### 17.6.2 Damascene process

In the **Dual-Damascene process**:
1. Both the via hole and the overlying wire trench are etched into the inter-layer dielectric (ILD).
2. A thin conformal $\text{Ta/TaN}$ **diffusion barrier** and thin PVD $\text{Cu}$ **seed layer** are deposited.
3. **Electrochemical Plating (ECP)** fills both vias and trenches simultaneously with bulk $\text{Cu}$ from the bottom up (**superfilling**) without voids.
4. **Chemical Mechanical Polishing (CMP)** removes excess $\text{Cu}$ overburden down to the dielectric surface, leaving planar inlaid copper wires and vias.

### 17.6.3 Low-k dielectrics

As wire spacing shrinks, parasitic line-to-line capacitance $C_{\text{line}}$ dominates interconnect $RC$ delay and dynamic power ($P = C V^2 f$). Replacing dense $\text{SiO}_2$ ($\kappa = 3.9$) with **low-$\kappa$ dielectrics**—such as fluorine-doped silicate glass ($\kappa \approx 3.5$), carbon-doped organosilicate glass ($\text{SiCOH}$, $\kappa \approx 2.7\text{–}3.0$), and **porous ultra-low-$\kappa$ (ULK)** films ($\kappa \approx 2.2\text{–}2.5$)—slashes interconnect capacitance and crosstalk.

### 17.6.4 Electromigration

**Electromigration (EM)** is the gradual mass transport of metal atoms driven by momentum transfer ("electron wind") from high-density conduction electrons colliding with lattice metal ions at elevated temperatures. Over time, atomic depletion forms **open-circuit voids** upstream while atomic accumulation extrudes **short-circuit hillocks** downstream. Mean time to failure ($\text{MTTF}$) is governed by **Black's equation**:

$$
\text{MTTF} = A \, J^{-n} \exp\left(\frac{E_a}{k_B T}\right)
$$

where $J$ is current density, $n \approx 1\text{–}2$, and $E_a$ is the diffusion activation energy ($\sim 0.6\text{ eV}$ for $\text{Al}$ vs. $\sim 0.9\text{–}1.1\text{ eV}$ for capped $\text{Cu}$).

### 17.6.5 Chemical mechanical polishing

**Chemical Mechanical Polishing (CMP)** achieves global planarization across the entire $300\text{ mm}$ wafer by pressing the rotating wafer face-down against a rotating polymeric polishing pad bathed in an abrasive chemical slurry (silica or ceria nanoparticles + oxidizing/etching chemistry). High features experience higher pad pressure and polish faster than low valleys, producing atomically flat surfaces required for multi-level BEOL stacking and shallow-DOF lithography.

### 17.6.6 Contacts and vias

* **Contacts (MOL):** Tungsten ($\text{W}$, deposited by CVD with $\text{Ti/TiN}$ glue/barrier layers) fills high-aspect-ratio holes connecting silicide device terminals to Metal-1.
* **Vias (BEOL):** Copper dual-damascene plugs connecting adjacent vertical metal routing levels ($M_1 \to M_2 \to \dots \to M_n$).


![Figure 17.6](./assets/Figure-17.6.png)
> *Figure 17.6: Dual-damascene copper metallization process showing trench/via etching, barrier/seed deposition, electroplating, and CMP planarization.*

## 17.7 Device Process Flows

### 17.7.1 PN diode process

1. Start with uniformly doped $n$-type wafer $\to$ grow thermal masking $\text{SiO}_2$.
2. Photolithography + oxide etch to open active window $\to$ $p^+$ boron diffusion or ion implantation + anneal.
3. Deposit passivation oxide $\to$ etch contact windows $\to$ sputter and pattern $\text{Al}$ anode and backside cathode metallization.

### 17.7.2 Bipolar process

1. $p$-substrate $\to$ mask and implant/diffuse $n^+$ **buried layer** $\to$ grow lightly doped $n^-$ **epitaxial collector layer**.
2. Deep $p^+$ **isolation diffusion** (or trench isolation) reaching down to $p$-substrate to isolate NPN islands.
3. Implant $p$-type **base**, $n^+$ **emitter**, and $n^+$ **collector sinker** (contacting buried layer) $\to$ open contact holes and pattern metal interconnects.

### 17.7.3 NMOS and CMOS process

A standard **twin-well CMOS process flow** proceeds through:
1. **STI Isolation:** Etch shallow trenches around active device islands, refill with CVD $\text{SiO}_2$, and CMP planarize.
2. **Twin Wells & $V_T$ Implants:** Mask and implant retrograde $n$-well (for PMOS) and $p$-well (for NMOS), followed by channel-stop and threshold-adjustment implants.
3. **Gate Stack Formation:** Grow gate oxide / deposit high-$\kappa$ + metal gate stack $\to$ pattern and anisotropic-etch gate electrodes.
4. **LDD & Halo Implants:** Self-aligned shallow $n^-$ (NMOS) and $p^-$ (PMOS) extensions + angled halo pockets.
5. **Spacers & Deep Source/Drain:** Deposit/etch $\text{Si}_3\text{N}_4$ sidewall spacers $\to$ high-dose $n^+$ and $p^+$ source/drain implants $\to$ RTA activation anneal.
6. **Salicide & BEOL:** Form $\text{NiSi}$ on source/drain/gate $\to$ deposit PMD oxide, CMP, etch tungsten contacts, and build multi-level $\text{Cu}$ damascene interconnects.

### 17.7.4 Self-aligned gate

Using the patterned **gate electrode itself as the implantation mask** for source and drain junctions (**self-aligned gate**) eliminates lithographic alignment tolerances between gate and source/drain, minimizing parasitic overlap capacitances ($C_{gso}, C_{gdo}$) and enabling sub-micron channel scaling.

### 17.7.5 LOCOS and shallow trench isolation

* **LOCOS (LOCal Oxidation of Silicon):** Used a patterned $\text{Si}_3\text{N}_4$ oxidation barrier to grow thick recessed field oxide between transistors, but lateral oxidant diffusion beneath the nitride edge created a sloping **"bird's beak"** transition ($0.2\text{–}0.5\ \mu\text{m}$ wide) that wasted chip area.
* **Shallow Trench Isolation (STI):** Replaced LOCOS below $0.25\ \mu\text{m}$ by anisotropically etching steep trenches ($200\text{–}400\text{ nm}$ deep), refilling with $\text{SiO}_2$, and CMP-polishing flat—completely eliminating bird's beak encroachment and suppressing CMOS latch-up.

### 17.7.6 BiCMOS process

**BiCMOS** integrates high-speed $\text{SiGe}$ HBTs alongside high-density digital CMOS on the same die by adding buried layers, collector epilayers, and self-aligned $\text{SiGe}$ base/emitter modules to a core twin-well CMOS flow, powering RF transceivers and high-speed mixed-signal converters.

### 17.7.7 FinFET process

1. Pattern narrow silicon fins using **SADP/SAQP** sidewall spacers and anisotropic RIE on bulk or SOI wafers.
2. Deposit STI oxide, CMP, and etch back oxide to expose the active fin height $H_{\text{fin}}$.
3. Wrap dummy polysilicon gates over the fins, form spacers, grow raised epitaxial $\text{SiGe}$ (PMOS) / $\text{Si:P}$ (NMOS) source/drains, and planarize ILD.
4. **Replacement Metal Gate (RMG / Gate-Last):** Etch away dummy polysilicon gates, deposit conformal ALD $\text{HfO}_2$ and work-function metal gates around all three sides of the fin, and CMP flat.

![Figure 17.5](./assets/Figure-17.5.png)
> *Figure 17.5: Key twin-well planar CMOS fabrication steps showing (a) Shallow Trench Isolation (STI) and twin-well implants, (b) gate patterning and LDD/halo implants, (c) sidewall spacer formation and deep $n^+/p^+$ source/drain implants, and (d) self-aligned silicide ($\text{NiSi}$) and tungsten contact plugs.*

## 17.8 Integrated Components

### 17.8.1 Isolation in integrated circuits

* **Junction Isolation:** Surrounding $n$-type islands with reverse-biased $p^+$ rings and $p$-substrate (simple, but adds large junction capacitance and leakage).
* **Dielectric Isolation (STI / Deep Trench / SOI):** Surrounds devices completely with insulating $\text{SiO}_2$, eliminating parasitic junction capacitance and latch-up.

### 17.8.2 Integrated resistors

Realized without extra masks using existing doped layers of sheet resistance $R_s = \rho / t$:
$$R = R_s \frac{L}{W}$$
* **Diffused / Implanted Resistors:** Base ($R_s \sim 100\text{–}300\ \Omega/\square$), emitter ($5\text{–}20\ \Omega/\square$), or well ($1\text{–}5\text{ k}\Omega/\square$) stripes isolated by reverse-biased junctions (exhibit voltage-dependent depletion modulation and $+1500\text{–}3000\text{ ppm/K}$ temperature coefficients).
* **Polysilicon & Thin-Film Resistors:** Patterned unsilicided polysilicon over STI oxide (eliminates junction capacitance and allows precision $\text{NiCr}$ or $\text{TaN}$ thin-film laser trimming for analog precision).

### 17.8.3 Integrated capacitors

* **MOS Capacitor:** Uses gate oxide between polysilicon/metal top plate and heavily doped diffusion bottom plate (high capacitance density, but voltage-dependent unless heavily accumulated/inverted).
* **MIM (Metal-Insulator-Metal) & MOM (Metal-Oxide-Metal) Capacitors:** Formed in BEOL metal layers using high-$\kappa$ dielectrics (MIM) or fine interdigitated copper comb fingers (MOM), offering high linearity, low series resistance, and high $Q$ for RF/analog circuits.

### 17.8.4 Integrated inductors

Realized as planar **spiral coils** in thick top-level BEOL copper layers ($M_{\text{top}}$) suspended far above the lossy silicon substrate (often over patterned ground shields) to minimize eddy-current losses, providing $0.5\text{–}20\text{ nH}$ inductances for RF VCOs and impedance-matching networks.

### 17.8.5 Parasitic elements

Every integrated device carries unavoidable **parasitics**: substrate-to-well junction capacitances, interconnect wiring resistance and fringe/coupling capacitances, substrate resistive noise coupling, and parasitic bipolar structures.


![Figure 17.7](./assets/Figure-17.7.png)
> *Figure 17.7: Monolithic IC cross-sections of diffused resistor, MOS capacitor, and $n$-well CMOS inverter with isolation.*

## 17.9 Packaging, Yield, and Reliability

### 17.9.1 Wafer testing and dicing

1. **Wafer Probing (Wafer Sort):** Automated probe cards contact every die's bond pads on the finished wafer to test DC/AC functionality and mark defective dies before packaging.
2. **Back-Grinding & Dicing:** Wafers are thinned from $775\ \mu\text{m}$ down to $50\text{–}200\ \mu\text{m}$ and sawed (or laser-diced) along scribe lines into individual **dies (chips)**.

### 17.9.2 Package types

* **Wire-Bonded Packages (QFP, BGA):** Die is attached to a substrate/leadframe and connected via fine gold or copper **bond wires** ($15\text{–}25\ \mu\text{m}$ diameter) around the perimeter.
* **Flip-Chip BGA & 2.5D/3D Heterogeneous Integration:** Solder micro-bumps ($\text{C4}$ bumps) cover the entire active face of the die, which is flipped upside down onto an organic package substrate, silicon interposer (**2.5D**), or stacked directly on another die via **Through-Silicon Vias (TSVs, 3D)**—minimizing inductance and maximizing I/O bandwidth.

### 17.9.3 Yield models

**Wafer Yield** $Y$ is the fraction of functional dies per wafer. For active die area $A$ and random killer defect density $D_0$ ($\text{defects/cm}^2$):
* **Poisson Yield Model** (assumes uniform random defects):
  $$Y = \exp(-A D_0)$$
* **Murphy / Negative Binomial Yield Models** (accounts for defect clustering across a wafer with clustering parameter $\alpha_c$):
  $$Y = \left(1 + \frac{A D_0}{\alpha_c}\right)^{-\alpha_c}$$
Because yield drops exponentially with die area $A$, large processors partition functions into smaller modular **chiplets**.

### 17.9.4 Failure mechanisms: electromigration, hot carriers, NBTI, TDDB

1. **Electromigration (EM):** Current-driven metal voiding/extrusion in BEOL interconnects.
2. **Hot-Carrier Injection (HCI):** High lateral drain fields inject energetic carriers into the gate oxide, permanently degrading NMOS $V_T$ and $g_m$.
3. **Negative Bias Temperature Instability (NBTI):** In PMOS transistors biased at negative $V_{GS}$ and elevated temperature ($100\text{–}150^\circ\text{C}$), hole-assisted dissociation of $\equiv\text{Si–H}$ interface bonds generates positive interface traps and oxide charges, shifting $\vert{}V_{Tp}\vert{}$ upward over time (with partial recovery when bias is removed).
4. **Time-Dependent Dielectric Breakdown (TDDB):** Progressive trap percolation across the gate dielectric under continuous voltage stress leading to sudden gate-to-channel shorting.

### 17.9.5 Electrostatic discharge

**Electrostatic Discharge (ESD)** events (Human Body Model $\sim 2\text{ kV}$ pulse delivering $> 1\text{ A}$ in nanoseconds) can instantly rupture thin gate oxides ($V_{\text{BD}} \sim 5\text{ V}$). Every I/O pad incorporates dedicated **on-chip ESD protection clamps** (grounded-gate NMOS snapback clamps, dual-diode rails, and SCR clamps) that safely shunt transient surge currents to $V_{DD}$ or $V_{SS}$ without triggering latch-up.

---


![Figure 17.8](./assets/Figure-17.8.png)
> *Figure 17.8: IC packaging cross-sections comparing traditional wire-bond leadframe packaging versus flip-chip solder-bump BGA assembly.*

[[INDEX|← Syllabus]] | [[16-High-Frequency-and-High-Power-Devices|← Previous]] | [[18-Device-Modeling-and-Characterization|Next →]]