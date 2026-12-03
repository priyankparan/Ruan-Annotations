---
subject: "Solid State Electronic Devices"
topic: 12
status: figures-pending
tags:
  - ec
  - solid-state-electronic-devices
---

[[INDEX|← Syllabus]] | [[11-Field-Effect-Transistors-MOSFET|← Previous]] | [[13-Junction-FET-MESFET-and-HEMT|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 12. Advanced and Nanoscale Devices

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Advanced and Nanoscale Devices))
    Short-Channel Engineering
      Lightly Doped Drain LDD
      Halo and Pocket Implants
      Retrograde Channel Doping
      Raised Source and Drain
      Self-Aligned Silicide Contacts
    Gate Stack Engineering
      Oxide Scaling and Gate Leakage
      High-k Dielectrics
      Metal Gates and Work Function
      Equivalent Oxide Thickness EOT
    Strain and Channel Materials
      Uniaxial and Biaxial Strained Silicon
      Embedded SiGe Source-Drain
      High-Mobility Ge and III-V Channels
    Silicon-on-Insulator SOI
      SIMOX and Smart-Cut Fabrication
      PD-SOI vs FD-SOI
      Kink Effect and Floating-Body Physics
    Multi-Gate Architectures
      Double-Gate MOSFET
      FinFET 3D Tri-Gate
      Gate-All-Around Nanowire and Nanosheet
      Electrostatic Natural Length lambda
    Beyond-CMOS Steep-Slope and Emerging Devices
      Tunnel FET TFET
      Negative-Capacitance FET NCFET
      Carbon Nanotube and Graphene FETs
      2D Transition-Metal Dichalcogenide FETs
      Single-Electron Transistor SET
      Spintronic Devices Overview
```

---

## 12.1 Engineering Short-Channel Devices

As planar MOSFET gate lengths scaled below $0.25\ \mu\text{m}$ into the deep-submicron and nanometer regimes, classical uniform channel doping and abrupt source/drain junctions suffered from severe hot-carrier degradation, DIBL, $V_T$ roll-off, and parasitic series resistance. Modern nanoscale CMOS devices incorporate specialized **junction and channel doping engineering** to suppress short-channel effects (SCEs).

### 12.1.1 Lightly doped drain (LDD)

In a conventional abrupt $n^+$ drain junction, the steep doping gradient creates an intense peak lateral electric field $\mathcal{E}_{\max}$ right at the drain edge of the gate, accelerating channel electrons into hot carriers that damage the gate oxide and generate substrate current.

A **Lightly Doped Drain (LDD)** structure inserts a shallow, moderately doped $n^-$ **extension region** between the channel and the deep heavily doped $n^+$ drain contact using a two-step implantation process:

1. Immediately after polysilicon gate patterning, a low-dose $n^-$ implant forms self-aligned shallow source/drain extensions right at the gate edges.
2. Conformally deposited dielectric ($\text{SiO}_2$ or $\text{Si}_3\text{N}_4$) is anisotropically etched back to leave insulating **sidewall spacers** on both sides of the gate.
3. A high-dose $n^+$ implant forms the deep low-resistance source/drain contact regions offset from the gate edge by the spacer width.

By spreading the drain potential drop across the graded $n^-$ extension, LDD reduces the peak lateral electric field near the gate by $30\text{–}50\%$, suppressing hot-carrier injection and increasing breakdown voltage at the cost of slightly higher source/drain series resistance.

### 12.1.2 Halo and pocket implants

To counteract short-channel $V_T$ roll-off and DIBL, angled **halo (pocket) implants** introduce localized regions of **same-type substrate doping** ($p^+$ pockets in an NMOS, $n^+$ pockets in a PMOS) directly beneath the inner edges of the source and drain extensions:

* As channel length $L$ shrinks, the two opposing $p^+$ halos move closer together, raising the average channel doping concentration in shorter channels.
* This localized doping increase compensates for source/drain charge sharing, flattening $V_T(L)$ against channel-length variations (**reverse short-channel effect**) and narrowing the source/drain depletion widths to suppress punch-through and DIBL.

### 12.1.3 Retrograde channel doping

Rather than uniform substrate doping, a **retrograde channel profile** places a **lightly doped zone right at the silicon surface** ($0 < y < 20\text{ nm}$) above a **heavily doped subsurface punch-through stopper** ($y > 20\text{ nm}$):

* Low surface doping minimizes ionized-impurity scattering in the inversion layer (preserving high channel mobility) and reduces random dopant fluctuations (RDF).
* Heavy subsurface doping terminates drain electric field lines beneath the channel, preventing subsurface punch-through while keeping $V_T$ low.

### 12.1.4 Raised source and drain

Scaling source/drain junctions shallower ($r_j < 15\text{ nm}$) to control SCEs increases sheet resistance $R_s = \rho / r_j$ and risks silicide spiking through the shallow junction. **Raised Source/Drain (RSD)** structures use selective epitaxial growth (SEG) to grow additional single-crystal $\text{Si}$ (or $\text{SiGe}$) vertically above the source and drain regions beside the sidewall spacers, thickening the junction contact region without increasing metallurgical junction depth beneath the gate.

### 12.1.5 Silicide contacts

To minimize parasitic source, drain, and gate series resistances ($R_S, R_D, R_G$), a **Self-Aligned Silicide (Salicide)** process reacts deposited metal ($\text{Ti}, \text{Co}, \text{Ni}$) selectively with exposed silicon over the source, drain, and polysilicon gate—while remaining unreacted over the insulating sidewall spacers and STI—forming low-resistivity $\text{NiSi}$ or $\text{CoSi}_2$ across the entire active area.

![Figure 12.1](./assets/Figure-12.1.png)
> *Figure 12.1: Cross-section of a nanoscale engineered NMOS transistor illustrating Lightly Doped Drain (LDD) extensions, dielectric sidewall spacers, angled $p^+$ halo/pocket implants, retrograde channel doping, raised source/drain, and self-aligned silicide contacts.*

---

## 12.2 Gate Stack Engineering

### 12.2.1 Gate oxide scaling and leakage

Maintaining electrostatic gate control over shorter channels requires scaling physical $\text{SiO}_2$ thickness $t_{\text{ox}}$ proportionally with $L$. Below $t_{\text{ox}} \approx 1.2\text{–}1.5\text{ nm}$ ($4\text{–}5$ atomic layers of $\text{SiO}_2$), **direct quantum-mechanical tunneling** through the trapezoidal oxide barrier causes standby gate leakage current density $J_G$ to surge above $1\text{–}10\text{ A/cm}^2$ at $1\text{ V}$—creating unacceptable static chip power dissipation.

### 12.2.2 High-k dielectrics

To maintain high gate capacitance per unit area $C_{\text{ox}} = \frac{\varepsilon_0 \kappa}{t_{\text{phys}}}$ while increasing physical thickness $t_{\text{phys}}$ to suppress quantum tunneling exponentially, $\text{SiO}_2$ ($\kappa = 3.9$) is replaced by **high-$\kappa$ gate dielectrics**—primarily **hafnium dioxide ($\text{HfO}_2$, $\kappa \approx 20\text{–}25$)** and hafnium silicates/oxynitrides grown by Atomic Layer Deposition (ALD) atop an ultra-thin ($\sim 0.5\text{ nm}$) interfacial $\text{SiO}_x$ layer to preserve low interface trap density $D_{it}$.

### 12.2.3 Metal gates

Pairing high-$\kappa$ dielectrics with conventional polysilicon gates causes two major problems: (1) Fermi-level pinning at the $\text{poly-Si / HfO}_2$ interface shifts $V_T$ uncontrollably, and (2) polysilicon gate depletion ($0.3\text{–}0.4\text{ nm}$ capacitance penalty) and soft optical-phonon scattering degrade drive current. Replacing polysilicon with **dual work-function metal gates** (e.g., $\text{TiAl}/\text{TaN}$ near the silicon conduction band $\Phi_m \approx 4.1\text{–}4.2\text{ eV}$ for NMOS, and $\text{TiN}/\text{WN}$ near the silicon valence band $\Phi_m \approx 5.0\text{–}5.1\text{ eV}$ for PMOS) eliminates gate depletion, screens high-$\kappa$ dipole phonons, and sets symmetric low threshold voltages without heavy channel doping.

### 12.2.4 Equivalent oxide thickness

**Equivalent Oxide Thickness (EOT)** is the thickness of ideal $\text{SiO}_2$ ($\kappa_{\text{SiO}_2} = 3.9$) that would produce the exact same capacitance per unit area as a high-$\kappa$ dielectric stack of physical thickness $t_{\text{high-}\kappa}$ and relative permittivity $\kappa_{\text{high-}\kappa}$:

$$\text{EOT} = \left(\frac{\kappa_{\text{SiO}_2}}{\kappa_{\text{high-}\kappa}}\right) t_{\text{high-}\kappa} = \frac{3.9}{\kappa_{\text{high-}\kappa}} t_{\text{high-}\kappa}$$

For a stacked gate dielectric consisting of an interfacial $\text{SiO}_2$ layer ($t_{\text{IL}}, \kappa = 3.9$) in series with a high-$\kappa$ film ($t_{\text{hk}}, \kappa_{\text{hk}}$), series capacitances add inversely, so total EOT is the direct sum:

$$\text{EOT}_{\text{total}} = t_{\text{IL}} + \frac{3.9}{\kappa_{\text{hk}}} t_{\text{hk}}$$

> [!important] Key Fact
> Using $\text{HfO}_2$ ($\kappa \approx 22$) allows a physically thick $5\text{ nm}$ barrier that suppresses direct gate tunneling by more than **$10{,}000\times$**, while delivering the electrostatic gate control of an $\text{EOT} = \frac{3.9}{22}(5\text{ nm}) \approx 0.89\text{ nm}$ $\text{SiO}_2$ film.

![Figure 12.2](./assets/Figure-12.2.png)
> *Figure 12.2: Comparison of (a) a conventional $\text{poly-Si} / \text{SiO}_2$ gate stack suffering from direct quantum tunneling and polysilicon depletion, and (b) a High-$\kappa$ / Metal-Gate (HKMG) stack providing a wider physical tunneling barrier at the same Equivalent Oxide Thickness (EOT).*

---

## 12.3 Strain and Mobility Enhancement

When dimensional scaling alone could no longer boost drive current without excessive leakage, **strain engineering** emerged at the $90\text{ nm}$ node to enhance channel carrier mobility $\mu_{\text{eff}} = q\tau_c / m^*$ directly by modifying the silicon band structure.

### 12.3.1 Strained silicon and uniaxial strain

Applying mechanical stress deforms the silicon crystal lattice, lifting energy-band degeneracies:

1. **In NMOS (Uniaxial Tensile Strain along the $\langle 110 \rangle$ Channel):** Tensile stress along the current-flow direction splits the six degenerate $\Delta_6$ conduction-band valleys, lowering the energy of the two out-of-plane $\Delta_2$ valleys (which present a small transverse conductivity effective mass $m_t^* = 0.19 m_0$ along the channel) relative to the four in-plane $\Delta_4$ valleys (heavy longitudinal mass $m_l^* = 0.98 m_0$). This repopulation lowers the average electron effective mass $m_{ce}^*$ **and** suppresses intervalley phonon scattering, increasing electron mobility by $15\text{–}30\%$. Tensile strain is introduced via a tensile **silicon nitride ($\text{Si}_3\text{N}_4$) Contact Etch Stop Layer (CESL)** capping the NMOS gate.
2. **In PMOS (Uniaxial Compressive Strain along the $\langle 110 \rangle$ Channel):** Uniaxial compression splits the degenerate heavy-hole and light-hole valence bands and warps the top subband to acquire a much lighter hole effective mass along the channel direction, boosting hole mobility by **$50\text{–}100\%$**.

### 12.3.2 SiGe source and drain

To induce strong uniaxial compressive strain in PMOS channels, trenches are etched into the source and drain regions on both sides of the gate and refilled via selective epitaxy with **embedded $\text{Si}_{1-x}\text{Ge}_x$** ($x \approx 0.20\text{–}0.40$). Because $\text{SiGe}$ has a larger natural lattice constant than $\text{Si}$ ($a_{\text{SiGe}} > a_{\text{Si}}$), the expanded $\text{SiGe}$ source/drain pockets squeeze the intervening silicon channel longitudinally under intense uniaxial compression.

### 12.3.3 Alternative channel materials (Ge, III-V)

Beyond strained silicon, **high-mobility channel materials** replace silicon in the active channel:
* **Germanium ($\text{Ge}$):** Offers $\sim 4\times$ higher bulk hole mobility ($\mu_p \approx 1900\text{ cm}^2/\text{V}\cdot\text{s}$) and $2.5\times$ higher electron mobility than $\text{Si}$, making $\text{SiGe}$/$\text{Ge}$ channels attractive for high-performance $p$-FinFETs and nanosheets.
* **III–V Compound Semiconductors ($\text{In}_{0.53}\text{Ga}_{0.47}\text{As}$, $\text{InAs}$):** Exhibit ultra-low electron effective mass ($m_e^* \approx 0.023\text{–}0.041 m_0$) and electron mobilities exceeding $10{,}000\text{ cm}^2/\text{V}\cdot\text{s}$, enabling high injection velocities at ultra-low supply voltages ($V_{DD} \le 0.5\text{ V}$), though their low conduction-band density of states (**DOS bottleneck**) partially limits total inversion charge.

---


![Figure 12.6](./assets/Figure-12.6.png)
> *Figure 12.6: Biaxial tensile and uniaxial compressive strained-silicon band-splitting diagrams showing reduced intervalley scattering and enhanced carrier mobility.*

## 12.4 Silicon-on-Insulator Devices

In a bulk MOSFET, the active transistor occupies only the top $\sim 100\text{ nm}$ of a $750\ \mu\text{m}$ silicon wafer, while the thick underlying substrate introduces large source/drain junction capacitance, body effect, and CMOS latch-up paths. **Silicon-on-Insulator (SOI)** technology builds transistors inside a thin single-crystal silicon film separated from the mechanical handle wafer by an insulating **Buried Oxide (BOX)** layer ($\text{SiO}_2$).

### 12.4.1 SOI structure and fabrication

SOI wafers consist of three layers: a thin top **device silicon layer** ($t_{\text{Si}}$), a **buried $\text{SiO}_2$ (BOX) layer** ($t_{\text{BOX}} \approx 10\text{–}200\text{ nm}$), and a supporting silicon handle substrate. Two industrial methods produce SOI wafers:

1. **SIMOX (Separation by IMplantation of OXygen):** High-dose oxygen ions ($\text{O}^+$, $\sim 10^{18}\text{ cm}^{-2}$) are implanted deep beneath the surface of a silicon wafer and annealed at $> 1300^\circ\text{C}$ to coalesce into a continuous buried $\text{SiO}_2$ layer beneath a crystalline silicon surface film.
2. **Smart-Cut (Ion-Cut Hydrogen Exfoliation & Wafer Bonding):** A thermally oxidized donor wafer is implanted with hydrogen ions ($\text{H}^+$) to form a weakened subsurface micro-cavity plane, hydrophilic-bonded face-to-face onto a handle wafer, thermally split along the hydrogen layer, and CMP-polished to sub-nanometer thickness uniformity.

### 12.4.2 Partially and fully depleted SOI

Depending on the ratio of top silicon film thickness $t_{\text{Si}}$ to maximum gate-induced depletion width $W_{d,\max}$, SOI MOSFETs operate in two distinct regimes:

1. **Partially Depleted SOI (PD-SOI, $t_{\text{Si}} > 2 W_{d,\max}$, typically $t_{\text{Si}} \approx 50\text{–}100\text{ nm}$):** The gate depletion layer terminates *inside* the silicon film before reaching the BOX interface, leaving an electrically **floating neutral body** underneath the channel.
2. **Fully Depleted SOI (FD-SOI, $t_{\text{Si}} < W_{d,\max}$, typically $t_{\text{Si}} \approx 5\text{–}12\text{ nm}$):** The ultra-thin undoped silicon body is **completely depleted** of mobile carriers across its entire thickness even before threshold is reached. Because there is no neutral body to screen vertical fields, the buried oxide and underlying **back-gate (well)** couple electrostatically to the channel, allowing dynamic **back-bias threshold voltage tuning** ($V_T$ adjustment via substrate bias) and yielding a steep near-ideal subthreshold swing ($SS \approx 62\text{–}68\text{ mV/dec}$) with zero random dopant fluctuations.

### 12.4.3 Advantages and floating-body effects

* **Key Advantages of SOI:**
  * Eliminates source/drain bottom-wall junction capacitance ($C_{sb}, C_{db}$ reduced by $> 70\%$), cutting dynamic switching delay and power.
  * Completely eliminates **CMOS latch-up** (no parasitic $p\text{-}n\text{-}p\text{-}n$ bulk path) and provides superior soft-error immunity against alpha-particle/cosmic-ray radiation.
  * Eliminates conventional substrate body effect in stacked logic gates.
* **Floating-Body Effects (in PD-SOI):** Because the neutral body in PD-SOI is isolated by the BOX and STI, holes generated by impact ionization near the drain accumulate in the floating body, raising the body potential $V_{BS} > 0$. This lowers $V_T$ dynamically and causes an abrupt upward jump in $I_D\text{–}V_{DS}$ output current (**the kink effect**), transient history-dependent delay variations, and parasitic bipolar snapback breakdown unless body-ties or FD-SOI structures are used.

![Figure 12.3](./assets/Figure-12.3.png)
> *Figure 12.3: Cross-sectional comparison of (a) a Partially Depleted SOI (PD-SOI) MOSFET showing the neutral floating body and hole-accumulation kink effect, and (b) an ultra-thin-body Fully Depleted SOI (FD-SOI) MOSFET with back-gate electrostatic control.*

---

## 12.5 Multi-Gate Devices

In a planar single-gate MOSFET, the gate controls the channel from only **one side** (top), while the drain electric field penetrates underneath through the bulk silicon, causing DIBL and $V_T$ roll-off below $L \approx 20\text{ nm}$. Wrapping the gate around **multiple sides** of an ultra-thin silicon body restores complete electrostatic dominance of the gate over the drain.

### 12.5.1 Double-gate MOSFET

A **Double-Gate (DG) MOSFET** sandwiches an ultra-thin vertical or horizontal silicon channel (thickness $t_{\text{Si}}$) symmetrically between two electrically tied gates (front and back). Both gates induce inversion channels and share control of the body electrostatics, doubling drive current per unit footprint and suppressing subsurface drain field penetration.

### 12.5.2 FinFET

Introduced into high-volume manufacturing at the $22\text{ nm}$ node, the **FinFET** (pioneered by Chenming Hu and colleagues) realizes a practical 3D **tri-gate** structure:

* The conducting channel is etched into a tall, narrow vertical silicon **fin** of width $W_{\text{fin}}$ ($\sim 5\text{–}8\text{ nm}$) and height $H_{\text{fin}}$ ($\sim 30\text{–}50\text{ nm}$) protruding above the STI oxide.
* The HKMG gate wraps over **three sides** of the fin (top and both vertical sidewalls), confining the entire fin thickness within the gate's electrostatic reach ($W_{\text{fin}} \lesssim L_g / 2$).
* **Effective Channel Width Quantization:** A single fin provides effective conducting width $W_{\text{eff}} = 2 H_{\text{fin}} + W_{\text{fin}}$; higher drive strengths are achieved by placing **multiple parallel fins** under a common gate stripe (width quantization).

### 12.5.3 Gate-all-around and nanowire devices

Below the $5\text{ nm}$ technology node, even tri-gate FinFETs suffer from drain field leakage through the bottom base of the fin connected to the substrate. A **Gate-All-Around (GAA) Nanowire FET** completely surrounds a cylindrical or square cross-section silicon nanowire channel on **all four sides ($360^\circ$)** with the gate dielectric and metal gate, providing the theoretically strongest possible 3D electrostatic confinement.

### 12.5.4 Nanosheet transistors

Because a single thin nanowire carries small drive current per footprint, **vertically stacked GAA Nanosheet (Multi-Bridge-Channel, MBC) FETs** replace narrow cylindrical wires with wide, ultra-thin horizontal silicon ribbons (**nanosheets**, thickness $t_{\text{sh}} \approx 5\text{ nm}$, width $W_{\text{sh}} \approx 15\text{–}40\text{ nm}$) stacked $3\text{–}4$ layers high and completely wrapped by the gate on all four sides:

* Nanosheets combine the **$360^\circ$ GAA electrostatic integrity** of nanowires with **high effective drive current per unit chip area** ($W_{\text{eff}} = 2 N_{\text{sheets}}(W_{\text{sh}} + t_{\text{sh}})$) and restore **continuous variable channel width** ($W_{\text{sh}}$) for analog and SRAM cell ratio optimization.

![Figure 12.4](./assets/Figure-12.4.png)
> *Figure 12.4: Evolution of 3D MOSFET electrostatic architectures: (a) planar single-gate MOSFET, (b) double-gate MOSFET, (c) 3D tri-gate FinFET showing fin height $H_{\text{fin}}$ and fin thickness $W_{\text{fin}}$, and (d) vertically stacked Gate-All-Around (GAA) nanosheet FET.*

### 12.5.5 Electrostatic control and natural length

To quantify how effectively a given gate geometry suppresses short-channel effects, solving the 2D/3D Poisson equation in the channel defines the **electrostatic natural length** $\lambda$:

$$\lambda = \sqrt{\frac{\varepsilon_s}{N_{\text{gates}} \, \varepsilon_{\text{ox}}} \, t_s \, t_{\text{ox}}}$$

where $t_s$ is the silicon body/fin/nanosheet thickness and $N_{\text{gates}}$ is the effective geometric gate-confinement factor ($N_{\text{gates}} = 1$ for planar single-gate, $N_{\text{gates}} = 2$ for double-gate, $N_{\text{gates}} \approx 3$ for tri-gate FinFET, and $N_{\text{gates}} = 4$ for cylindrical/rectangular GAA).

> [!important] Key Fact
> **The Short-Channel Immunity Rule ($L_g \ge 5\text{–}6\,\lambda$):** A transistor maintains low DIBL and near-ideal subthreshold swing only if its physical gate length $L_g$ is at least $5$ to $6$ times larger than its natural length $\lambda$. Increasing $N_{\text{gates}}$ from $1$ (planar) to $3$ (FinFET) to $4$ (GAA nanosheet) shrinks $\lambda$ by $\sqrt{N_{\text{gates}}}$, allowing gate lengths to scale below $12\text{ nm}$.

| Architecture | Effective Gate Sides ($N_{\text{gates}}$) | Natural Length $\lambda$ Scaling | Effective Width $W_{\text{eff}}$ | Key Scaling Advantage |
| :--- | :--- | :--- | :--- | :--- |
| **Planar Bulk MOSFET** | $1$ (Top only) | $\sqrt{\frac{\varepsilon_s}{\varepsilon_{\text{ox}}} W_d t_{\text{ox}}}$ | Continuous $W$ | Simple fabrication; fails below $L_g \approx 20\text{ nm}$ |
| **FD-SOI Planar** | $1$ (+ Back-gate) | $\sqrt{\frac{\varepsilon_s}{\varepsilon_{\text{ox}}} t_{\text{Si}} t_{\text{ox}}}$ | Continuous $W$ | Dynamic back-bias $V_T$ tuning, low capacitance |
| **3D FinFET** | $3$ (Top + 2 sidewalls) | $\sqrt{\frac{\varepsilon_s}{3\varepsilon_{\text{ox}}} W_{\text{fin}} t_{\text{ox}}}$ | Quantized $N_{\text{fin}}(2H_{\text{fin}} + W_{\text{fin}})$ | Strong SCE suppression ($22\text{ nm}$ to $3\text{ nm}$ nodes) |
| **GAA Nanosheet FET** | $4$ ($360^\circ$ wrap-around) | $\sqrt{\frac{\varepsilon_s}{4\varepsilon_{\text{ox}}} t_{\text{sh}} t_{\text{ox}}}$ | Variable $2N_{\text{sh}}(W_{\text{sh}} + t_{\text{sh}})$ | Maximum electrostatic control + flexible drive width |

---

## 12.6 Beyond-CMOS Devices

To overcome the $60\text{ mV/decade}$ Boltzmann thermionic limit and sustain computation beyond ultimate silicon scaling limits, emerging **Beyond-CMOS devices** exploit quantum tunneling, ferroelectric polarization, low-dimensional nanomaterials, single-electron Coulomb blockade, or electron spin.

### 12.6.1 Tunnel FET

A **Tunnel Field-Effect Transistor (TFET)** is a gated $p^+\text{–}i\text{–}n^+$ diode in which current is injected not by thermionic emission over a barrier, but by **gate-controlled interband (Zener) quantum tunneling** from the $p^+$ source valence band into the intrinsic channel conduction band:

* In the OFF state ($V_{GS} = 0$), the source valence band is misaligned with the channel conduction band, blocking tunneling.
* Applying $V_{GS} > 0$ pulls the channel conduction band edge below the source valence band edge, opening a narrow energy window $\Delta\Phi$ through which **only cold electrons below the source Fermi tail** can tunnel—filtering out the high-energy Boltzmann thermal tail!
* Consequently, TFETs break the $60\text{ mV/dec}$ thermal limit, achieving **sub-$60\text{ mV/dec}$ subthreshold swing** ($SS \approx 20\text{–}40\text{ mV/dec}$) for ultra-low-voltage ($V_{DD} \approx 0.2\text{–}0.4\text{ V}$) logic, though limited by lower ON-state tunneling current $I_{\text{on}}$ unless broken-gap III–V heterojunctions are used.

### 12.6.2 Negative-capacitance FET

A **Negative-Capacitance FET (NCFET)** inserts a thin **ferroelectric dielectric layer** (such as doped $\text{HfZrO}_2$) into the MOSFET gate stack in series with the conventional gate oxide $C_{\text{ox}}$. Stabilizing the ferroelectric in its thermodynamic negative-capacitance state ($C_{\text{FE}} < 0$) creates internal **passive voltage amplification**, making the internal surface potential $\psi_s$ change *more* than the externally applied gate voltage ($\frac{d\psi_s}{dV_G} = \frac{1}{1 - C_{\text{ox}}/|C_{\text{FE}}|} > 1$). This yields an effective body factor $n < 1$ and **sub-$60\text{ mV/dec}$ subthreshold swing** while retaining standard MOSFET high ON-current.

### 12.6.3 Carbon nanotube and graphene transistors

* **Carbon Nanotube FET (CNTFET):** Uses a semiconducting **Single-Walled Carbon Nanotube (SWCNT)**—a rolled-up cylinder of graphene with diameter $\sim 1\text{–}2\text{ nm}$ and chirality-dependent band gap $E_g \approx 0.8\text{ eV}/d(\text{nm})$—as a 1D ballistic channel with ultra-high carrier velocity and symmetric NMOS/PMOS transport.
* **Graphene FET (GFET):** Uses a single atomic monolayer of $sp^2$-bonded carbon atoms arranged in a honeycomb lattice. Graphene exhibits linear massless Dirac-cone dispersion ($E = \pm \hbar v_F k$) and room-temperature carrier mobilities exceeding $10{,}000\text{–}100{,}000\text{ cm}^2/\text{V}\cdot\text{s}$, making it exceptional for analog RF transistors and photodetectors, though its **zero band gap ($E_g = 0$)** prevents complete OFF-state turn-off for digital CMOS logic.

### 12.6.4 2D-material transistors

**Transition-Metal Dichalcogenides (TMDs)**—such as monolayer $\text{MoS}_2$, $\text{WS}_2$, $\text{WSe}_2$, and $\text{MoSe}_2$—are atomically thin ($t_{\text{body}} \approx 0.65\text{ nm}$) layered semiconductors possessing **substantial direct band gaps ($E_g \approx 1.1\text{–}2.0\text{ eV}$)** and **dangling-bond-free van der Waals surfaces**. Unlike silicon, whose mobility collapses due to thickness-fluctuation scattering when thinned below $3\text{ nm}$, 2D TMDs retain high mobility at sub-nanometer single-monolayer thickness, minimizing the electrostatic natural length $\lambda$ for sub-$5\text{ nm}$ gate lengths.

### 12.6.5 Single-electron transistor

A **Single-Electron Transistor (SET)** consists of a nanometer-scale conductive **quantum dot (island)** coupled to source and drain electrodes via two ultra-thin **tunnel junctions** (total island capacitance $C_\Sigma = C_S + C_D + C_G \sim 1\text{ aF}$) and capacitively coupled to a control gate:

* Adding a single electron of charge $-q$ to the island increases its electrostatic charging energy by $E_C = \frac{q^2}{2 C_\Sigma}$.
* When $E_C \gg k_B T$, electron tunneling onto the island is forbidden unless the gate voltage aligns an electrochemical charge state with the source/drain Fermi level—a phenomenon called **Coulomb blockade**. Sweeping $V_G$ produces periodic sharp conductance peaks (**Coulomb oscillations**), each corresponding to adding **one exact discrete electron** to the island.

### 12.6.6 Spintronic devices (overview)

**Spintronics (spin-transport electronics)** exploits the intrinsic **spin angular momentum ($m_s = \pm 1/2$, spin-up $\uparrow$ or spin-down $\downarrow$)** of electrons in addition to their charge:

* In a **Magnetic Tunnel Junction (MTJ)**—the core element of **STT-MRAM**—two ferromagnetic layers separated by an ultra-thin $\text{MgO}$ tunnel barrier exhibit **Tunneling Magnetoresistance (TMR)**: electrical resistance is low when both magnetizations are **parallel (P)** and high when **antiparallel (AP)**, enabling non-volatile, radiation-hard, high-endurance memory and spin-logic architectures.

![Figure 12.5](./assets/Figure-12.5.png)
> *Figure 12.5: Beyond-CMOS steep-slope and quantum devices: (a) Tunnel FET (TFET) band-to-band source tunneling filtering the Boltzmann thermal tail to achieve sub-$60\text{ mV/dec}$ subthreshold swing, and (b) Single-Electron Transistor (SET) structure and Coulomb-blockade conductance oscillations.*

---

[[INDEX|← Syllabus]] | [[11-Field-Effect-Transistors-MOSFET|← Previous]] | [[13-Junction-FET-MESFET-and-HEMT|Next →]]