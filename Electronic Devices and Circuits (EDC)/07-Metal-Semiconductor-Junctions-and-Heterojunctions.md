---
subject: "Solid State Electronic Devices"
topic: 7
status: figures-pending
tags:
  - ec
  - solid-state-electronic-devices
---

[[INDEX|← Syllabus]] | [[06-PN-Junctions|← Previous]] | [[08-Special-Semiconductor-Diodes|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 7. Metal-Semiconductor Junctions and Heterojunctions

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Metal-Semiconductor and Heterojunctions))
    Schottky Barriers
      Work Function and Electron Affinity
      Ideal Schottky-Mott Barrier Height
      Fermi-Level Pinning and Surface States
      Band Diagrams Under Bias
      Depletion Width and Capacitance
      Schottky Image-Force Lowering
    Schottky Diode Current
      Thermionic Emission Theory
      Diffusion Theory
      Richardson Constant
      Majority Carrier Conduction
      Schottky vs PN Diode Comparison
    Ohmic Contacts
      Tunneling and Heavy Doping
      Specific Contact Resistance
      Alloyed and Silicide Contacts
      TLM Contact Resistance Measurement
    Heterojunctions
      Band Alignment and Anderson Model
      Straddling Staggered Broken Gap Types
      Lattice-Matched and Strained Systems
      Graded Heterojunctions and Transport
    Quantum Wells and Superlattices
      Quantum Well Subbands
      Modulation Doping and 2DEG
      Superlattices and Minibands
      Resonant Tunneling
    Semiconductor-Insulator Interfaces
      Interface Traps Dit
      Oxide Charges Qf Qm Qot
      Si-SiO2 Interface Properties
```

---

## 7.1 Schottky Barriers

Every semiconductor device requires metallic contacts to connect the active crystal to external circuits. Depending on the metal work function, semiconductor doping, and interface chemistry, a metal-semiconductor junction forms either a **rectifying Schottky barrier** or a low-resistance **non-rectifying ohmic contact**.

### 7.1.1 Metal work function and semiconductor electron affinity

When a metal and a semiconductor are brought into intimate electrical contact without an interfacial oxide layer:

* **Metal Work Function ($q\Phi_m$):** The minimum energy required to remove an electron from the metal Fermi level $E_{Fm}$ to the vacuum level $E_{\text{vac}}$ (typical values: $\Phi_m \approx 4.28\text{ V}$ for $\text{Al}$, $4.33\text{ V}$ for $\text{Ti}$, $4.65\text{ V}$ for $\text{W}$, $5.10\text{ V}$ for $\text{Au}$, $5.65\text{ V}$ for $\text{Pt}$).
* **Semiconductor Electron Affinity ($q\chi$):** The energy difference between the vacuum level and the conduction band edge ($E_{\text{vac}} - E_c$), which is independent of doping ($\chi = 4.05\text{ V}$ for $\text{Si}$, $4.07\text{ V}$ for $\text{GaAs}$).
* **Semiconductor Work Function ($q\Phi_s$):** $q\Phi_s = q\chi + (E_c - E_{Fs})$, which varies with doping concentration.

### 7.1.2 Ideal Schottky barrier height

Consider an ideal contact between a metal and an **$n$-type semiconductor** with $\Phi_m > \Phi_s$ (so before contact, $E_{Fs} > E_{Fm}$):

1. Upon contact, electrons flow from the semiconductor conduction band into lower-energy empty states in the metal until the Fermi levels align ($E_{Fm} = E_{Fs}$).
2. Uncompensated positively charged donor ions ($+q N_d$) remain behind in a semiconductor depletion layer of width $W$ adjacent to the interface, balanced by a thin sheet of negative surface charge on the metal within a Thomas-Fermi screening length ($\sim 0.05\text{ nm}$).
3. According to the **Schottky-Mott rule**, aligning the vacuum level continuously across the interface sets the **ideal Schottky barrier height** $q\Phi_{Bn}$ seen by electrons moving from the metal into the semiconductor:

$$q\Phi_{Bn} = q(\Phi_m - \chi)$$

Meanwhile, electrons inside the semiconductor conduction band see a **built-in potential barrier** $V_{\text{bi}}$:

$$q V_{\text{bi}} = q(\Phi_m - \Phi_s) = q\Phi_{Bn} - (E_c - E_{Fs}) = q\Phi_{Bn} - k_B T \ln\left(\frac{N_c}{N_d}\right)$$

For a **$p$-type semiconductor** in ideal contact with a low-work-function metal ($\Phi_m < \Phi_s$), holes see an ideal barrier height:

$$q\Phi_{Bp} = E_g - q(\Phi_m - \chi)$$

Notice that for the same metal on $n$-type and $p$-type material of the same semiconductor, the ideal barrier heights sum to the band gap: $q(\Phi_{Bn} + \Phi_{Bp}) = E_g$.

![Figure 7.1](./assets/Figure-7.1.png)
> *Figure 7.1: Energy-band diagrams of an ideal metal–$n$-type semiconductor Schottky barrier ($\Phi_m > \Phi_s$): (a) isolated materials before contact, (b) thermal equilibrium after contact showing barrier height $q\Phi_{Bn}$ and built-in potential $qV_{\text{bi}}$, (c) forward bias ($V_A > 0$), and (d) reverse bias ($V_A < 0$).*

### 7.1.3 Fermi-level pinning and surface states

In practical covalent and III–V semiconductors ($\text{Si}, \text{Ge}, \text{GaAs}$), measured Schottky barrier heights depend much less sensitively on the metal work function $\Phi_m$ than the ideal Schottky-Mott formula predicts (for example, nearly all metals on $n$-type $\text{GaAs}$ yield $\Phi_{Bn} \approx 0.75\text{–}0.85\text{ V}$).

**Physical Origin (Bardeen Surface-State & MIGS Models):**
Termination of the periodic crystal lattice at the interface introduces a high density of **interface states** (or **metal-induced gap states, MIGS**) distributed continuously across the band gap. These states exchange charge with the metal to align the Fermi level near a characteristic **charge neutrality level** $E_{\text{CNL}}$ (typically located roughly $\frac{1}{3}E_g$ above $E_v$ in $\text{Si}$ and $\text{GaAs}$). When the interface state density $D_{it}$ is high ($> 10^{13}\text{ cm}^{-2}\cdot\text{eV}^{-1}$), small shifts in interface state occupancy absorb the work-function difference $\Phi_m - \Phi_s$, **pinning the Fermi level** at $E_{\text{CNL}}$ so that $q\Phi_{Bn} \approx E_c - E_{\text{CNL}}$ becomes nearly independent of the metal chosen.

### 7.1.4 Band diagram under bias

Because the metal has negligible voltage drop, applying an external bias $V_A$ (positive on metal relative to $n$-semiconductor) modulates only the semiconductor depletion barrier from $V_{\text{bi}}$ to $V_{\text{bi}} - V_A$, while leaving the metal-to-semiconductor barrier height $q\Phi_{Bn}$ fixed (neglecting image-force lowering):

* **Forward Bias ($V_A > 0$):** Reduces the semiconductor potential barrier to $V_{\text{bi}} - V_A$, enabling majority electrons in the semiconductor conduction band to surmount the lowered barrier into the metal.
* **Reverse Bias ($V_A < 0$):** Increases the semiconductor barrier to $V_{\text{bi}} + |V_A|$, blocking electron flow from semiconductor to metal while electrons flowing from metal to semiconductor still face the constant barrier $q\Phi_{Bn}$.

### 7.1.5 Depletion width and capacitance

Electrostatics on the semiconductor side of a Schottky barrier on uniformly doped $n$-type material ($N_d$) are identical to a one-sided $p^+ n$ abrupt junction with $V_{\text{bi}}$ replacing the $p\text{-}n$ built-in voltage:

$$W(V_A) = \sqrt{\frac{2\varepsilon_s (V_{\text{bi}} - V_A)}{q N_d}}, \qquad |\mathcal{E}_{\max}(V_A)| = \frac{q N_d W(V_A)}{\varepsilon_s} = \sqrt{\frac{2 q N_d (V_{\text{bi}} - V_A)}{\varepsilon_s}}$$

The **depletion capacitance per unit area** $C_j'$ ($\text{F/cm}^2$) is:

$$C_j'(V_A) = \frac{\varepsilon_s}{W(V_A)} = \sqrt{\frac{q \varepsilon_s N_d}{2(V_{\text{bi}} - V_A)}} \quad \Longrightarrow \quad \frac{1}{C_j'^2} = \frac{2(V_{\text{bi}} - V_A)}{q \varepsilon_s N_d}$$

> [!tip] Tip
> Plotting $1/C_j'^2$ versus reverse bias voltage $V_R = -V_A$ produces a straight line whose **slope** $\frac{2}{q\varepsilon_s N_d}$ directly measures the substrate doping profile $N_d$ and whose **voltage-axis intercept** yields $V_{\text{bi}}$ (and hence barrier height $\Phi_{Bn} = V_{\text{bi}} + V_T \ln(N_c / N_d)$).

### 7.1.6 Barrier lowering (Schottky effect)

An electron located at distance $x$ inside the semiconductor from the metal interface induces an equal and opposite **positive image charge** $+q$ at $-x$ inside the metal conductor, creating an attractive Coulomb image potential $-\frac{q^2}{16\pi \varepsilon_s x}$. Adding this image potential to the linear depletion potential $-q |\mathcal{E}_{\max}| x$ rounds off the top of the barrier at distance $x_m = \sqrt{\frac{q}{16\pi \varepsilon_s |\mathcal{E}_{\max}|}}$ and lowers the effective Schottky barrier height by $\Delta\Phi_B$:

$$\Delta\Phi_B = \sqrt{\frac{q |\mathcal{E}_{\max}|}{4\pi \varepsilon_s}}$$

Because $|\mathcal{E}_{\max}| \propto \sqrt{V_{\text{bi}} + V_R}$ increases with reverse bias, **image-force barrier lowering** reduces the effective barrier $\Phi_{B,\text{eff}} = \Phi_{Bn} - \Delta\Phi_B(V_R)$, causing reverse current in practical Schottky diodes to increase gradually with reverse voltage rather than saturating completely flat.

## 7.2 Schottky Diode Current

Unlike a $p\text{-}n$ junction diode where current is limited by slow minority-carrier diffusion in the neutral bulk, current in a Schottky barrier diode is governed by **majority-carrier emission over the interfacial potential barrier**.

### 7.2.1 Thermionic emission theory

**Derivation of the Thermionic Emission Current Equation (Bethe Theory):**
Assume the barrier height $q\Phi_{Bn} \gg k_B T$, the semiconductor electron mean free path exceeds the distance over which the barrier drops by $k_B T$ near the interface (so collisions inside the barrier top are negligible), and the quasi-Fermi level remains flat up to the interface. Only electrons in the semiconductor conduction band moving toward the metal ($v_x > 0$) with kinetic energy exceeding the barrier top $E_c(0) = E_{Fs} + q(\Phi_{Bn} - V_A)$ can cross into the metal:

$$J_{s \to m} = \int_{E_c(0)}^{\infty} q v_x \, dn = q \int_{v_{x0}}^{\infty} v_x \, dv_x \int_{-\infty}^{\infty} dv_y \int_{-\infty}^{\infty} dv_z \left[\frac{2 m_e^{*3}}{h^3}\exp\left(-\frac{E_c + \frac{1}{2}m_e^* v^2 - E_{Fn}}{k_B T}\right)\right]$$

where $\frac{1}{2}m_e^* v_{x0}^2 = q(V_{\text{bi}} - V_A)$ and $E_c - E_{Fn} = q(\Phi_{Bn} - V_{\text{bi}})$. Evaluating the three Gaussian velocity integrals yields:

$$J_{s \to m} = \left(\frac{4\pi q m_e^* k_B^2}{h^3}\right) T^2 \exp\left(-\frac{q\Phi_{Bn}}{k_B T}\right) \exp\left(\frac{q V_A}{k_B T}\right) = A^* T^2 \exp\left(-\frac{q\Phi_{Bn}}{k_B T}\right) \exp\left(\frac{q V_A}{k_B T}\right)$$

At zero bias ($V_A = 0$), detailed balance requires the opposing thermionic electron flux from metal to semiconductor ($J_{m \to s}$, which sees the bias-independent barrier $q\Phi_{Bn}$) to equal $J_{s \to m}(V_A = 0)$:

$$J_{m \to s} = A^* T^2 \exp\left(-\frac{q\Phi_{Bn}}{k_B T}\right) \equiv J_{0,\text{th}}$$

Subtracting $J_{m \to s}$ from $J_{s \to m}$ yields the **Schottky diode thermionic emission $I\text{-}V$ equation**:

$$I = I_{0,\text{th}}\left[\exp\left(\frac{q V_A}{\eta k_B T}\right) - 1\right], \qquad I_{0,\text{th}} = A \, A^* T^2 \exp\left(-\frac{q\Phi_{Bn}}{k_B T}\right)$$

where $A$ is the diode area and $\eta \approx 1.02\text{–}1.15$ is the ideality factor accounting for image-force barrier lowering.

### 7.2.2 Diffusion theory

When the semiconductor has very low mobility or a wide, gently sloped depletion barrier where carriers undergo frequent scattering while traversing the space-charge layer, carrier transport is limited by drift-diffusion across the depletion region (**Schottky diffusion theory**), yielding a similar exponential $I\text{-}V$ form with a field-dependent prefactor $J_{0,\text{diff}} \approx q N_c \mu_n |\mathcal{E}_{\max}| \exp(-q\Phi_{Bn} / k_B T)$. In high-mobility crystalline semiconductors ($\text{Si}, \text{GaAs}, \text{SiC}$), **thermionic emission** dominates.

### 7.2.3 Richardson constant

The prefactor $A^*$ in the thermionic emission equation is the **effective Richardson constant**:

$$A^* = \frac{4\pi q m_e^* k_B^2}{h^3}$$

For free electrons in vacuum ($m_e^* = m_0$), $A_0 = 120\text{ A}\cdot\text{cm}^{-2}\cdot\text{K}^{-2}$. Accounting for ellipsoidal constant-energy valleys and quantum-mechanical reflection/phonon backscattering gives practical values of $A^* \approx 112\text{ A}\cdot\text{cm}^{-2}\cdot\text{K}^{-2}$ for $n$-type $\text{Si}$, $32\text{ A}\cdot\text{cm}^{-2}\cdot\text{K}^{-2}$ for $p$-type $\text{Si}$, and $8.2\text{ A}\cdot\text{cm}^{-2}\cdot\text{K}^{-2}$ for $n$-type $\text{GaAs}$.

### 7.2.4 Majority carrier conduction and absence of storage

In an $n$-type Schottky diode under forward bias, energetic electrons are injected from the semiconductor conduction band into the metal, where they rapidly thermalize among the sea of $\sim 10^{23}\text{ cm}^{-3}$ conduction electrons within $\sim 10^{-14}\text{ s}$. Because **virtually zero minority holes are injected** into the semiconductor (for moderate forward currents), there is **no excess minority carrier charge storage** ($Q_{\text{diff}} \approx 0$) and **zero diffusion capacitance** ($C_d \approx 0$).

### 7.2.5 Comparison of Schottky and PN diodes

Because Schottky barrier heights ($q\Phi_{Bn} \approx 0.5\text{–}0.85\text{ eV}$) are significantly smaller than the silicon band gap ($E_g = 1.12\text{ eV}$), $I_{0,\text{th}}$ in a Schottky diode is typically $10^3\text{–}10^5$ times larger than $I_0$ in a comparable $p\text{-}n$ junction diode.

| Characteristic | Schottky Barrier Diode ($n$-type $\text{Si}$) | $p\text{-}n$ Junction Diode ($\text{Si}$) |
| :--- | :--- | :--- |
| **Conduction Mechanism** | Majority-carrier thermionic emission | Minority-carrier injection & diffusion |
| **Forward Turn-On Voltage ($V_F$)** | Low ($0.25\text{–}0.45\text{ V}$) | Higher ($0.65\text{–}0.75\text{ V}$) |
| **Reverse Saturation Current ($I_0$)** | Higher ($\sim 10^{-9}\text{–}10^{-6}\text{ A}$) | Very low ($\sim 10^{-14}\text{–}10^{-11}\text{ A}$) |
| **Minority Charge Storage ($Q_{\text{diff}}$)** | Negligible ($\approx 0$) | Significant ($Q = \tau_T I_F$) |
| **Small-Signal Capacitance** | Depletion capacitance $C_j$ only | $C_j + C_d$ (large $C_d$ in forward bias) |
| **Reverse Recovery Time ($t_{rr}$)** | Ultra-fast ($\sim \text{ps}$ to few $\text{ns}$, $R C_j$ limited) | Slower ($\text{ns}$ to $\mu\text{s}$, minority lifetime limited) |
| **Breakdown Voltage Capability** | Lower (except wide-band-gap $\text{SiC}$ Schottky) | Very high (up to multi-$\text{kV}$) |

### 7.2.6 Schottky diode switching speed

Because there is no stored minority charge to sweep out during turn-off ($t_s \approx 0$), a Schottky diode transitions from forward conduction to reverse blocking almost instantaneously—limited solely by the charging time constant $R_L C_j$ of its small depletion capacitance. This makes Schottky diodes essential in high-frequency RF mixers/detectors, switched-mode power supply freewheeling rectifiers, and Schottky-clamped bipolar logic (preventing BJT saturation).


![Figure 7.6](./assets/Figure-7.6.png)
> *Figure 7.6: Schottky barrier energy-band diagram under forward and reverse bias showing thermionic emission of majority carriers over $\Phi_B$.*

## 7.3 Ohmic Contacts

An **ohmic contact** is a metal-semiconductor interface that exhibits a linear, symmetric $I\text{-}V$ characteristic with negligible voltage drop compared to the active device region for both current polarities.

### 7.3.1 Tunneling contacts and heavy doping

Two strategies produce ohmic contacts:

1. **Low / Zero Barrier Height ($\Phi_m < \Phi_s$ for $n$-type, $\Phi_m > \Phi_s$ for $p$-type):** No depletion barrier impedes majority carriers, though Fermi-level pinning makes finding such metals difficult on $\text{Si}$ and $\text{GaAs}$.
2. **Heavy Surface Doping ($n^+$ or $p^+$ Tunneling Contact):** The universal industrial method is to dope the semiconductor surface degenerately ($N_d$ or $N_a \gtrsim 10^{19}\text{–}10^{20}\text{ cm}^{-3}$) via ion implantation prior to metallization. Because depletion width scales as $W \propto 1/\sqrt{N_d}$, heavy doping narrows the interfacial Schottky barrier to **$< 2\text{–}3\text{ nm}$**, allowing majority carriers to **quantum-mechanically tunnel** directly through the thin barrier in both directions (**field emission**).

![Figure 7.2](./assets/Figure-7.2.png)
> *Figure 7.2: Energy-band diagram of a heavily doped metal–$n^+$ semiconductor ohmic contact showing an ultra-narrow depletion barrier ($W < 3\text{ nm}$) that permits bidirectional quantum tunneling of majority electrons.*

### 7.3.2 Specific contact resistance

The quality of an ohmic contact is quantified by its **specific contact resistance** $R_c$ ($\Omega\cdot\text{cm}^2$), defined at zero bias as:

$$R_c = \left.\left(\frac{\partial J}{\partial V}\right)^{-1}\right|_{V = 0}$$

For a field-emission tunneling contact, the tunneling probability scales as $\exp\left(-\frac{4\sqrt{m^* \varepsilon_s}\,\Phi_{Bn}}{\hbar \sqrt{N_d}}\right)$, yielding an exponential sensitivity to doping:

$$R_c \propto \exp\left(\frac{2\sqrt{m^* \varepsilon_s}}{\hbar}\frac{\Phi_{Bn}}{\sqrt{N_d}}\right)$$

Modern CMOS contacts achieve $R_c < 10^{-8}\ \Omega\cdot\text{cm}^2$ by maximizing active surface doping ($> 10^{20}\text{ cm}^{-3}$) and lowering $\Phi_{Bn}$.

### 7.3.3 Alloyed and silicide contacts

* **Alloyed Contacts (III–V Compounds):** Deposition of eutectic metal stacks such as $\text{AuGe/Ni/Au}$ on $n\text{-GaAs}$ followed by rapid thermal alloying briefly melts the interface; $\text{Ge}$ incorporates onto $\text{Ga}$ sites to form a heavily doped $n^+$ sub-surface layer.
* **Self-Aligned Silicides (Salicides in Silicon CMOS):** Refractory metals ($\text{Ti}, \text{Co}, \text{Ni}$) deposited over exposed silicon source/drain and polysilicon gate regions react thermally to form low-resistivity **metal silicides** ($\text{TiSi}_2, \text{CoSi}_2, \text{NiSi}$). Silicide formation consumes a few nanometers of silicon, consuming native surface oxides to create an atomically clean, low-barrier, thermally stable interface.

### 7.3.4 Contact resistance measurement

The **Transfer Length Method (TLM)** measures $R_c$ and sheet resistance $R_s$ simultaneously using a linear array of identical rectangular contact pads of width $W$ separated by varying spacings $d_1, d_2, d_3, \dots$ on an isolated semiconductor mesa. Total measured resistance $R_T(d)$ between adjacent pads is:

$$R_T(d) = \frac{R_s}{W} d + 2 R_{\text{contact}} = \frac{R_s}{W}(d + 2 L_T)$$

Plotting $R_T$ versus spacing $d$ yields a straight line whose **slope** is $R_s / W$, whose **$y$-intercept** ($d = 0$) is $2 R_{\text{contact}}$, and whose **$x$-intercept** ($R_T = 0$) is $-2 L_T$, where $L_T = \sqrt{R_c / R_s}$ is the **transfer length** (giving $R_c = R_s L_T^2$).

## 7.4 Heterojunctions

A **heterojunction** is a single-crystal interface formed between **two chemically dissimilar semiconductors** having different band gaps ($E_{g1} \ne E_{g2}$), electron affinities ($\chi_1 \ne \chi_2$), permittivities ($\varepsilon_1 \ne \varepsilon_2$), and effective masses.

### 7.4.1 Heterojunction band alignment

At a heterojunction interface, the change in chemical composition introduces abrupt discontinuities (**band offsets**) in the conduction-band edge ($\Delta E_c$) and valence-band edge ($\Delta E_v$) whose sum equals the total band-gap difference:

$$\Delta E_g = E_{g2} - E_{g1} = \Delta E_c + \Delta E_v$$

These band offsets act as selective potential barriers or wells that confine electrons and holes independently—the core principle of **band-gap engineering** (pioneered by Herbert Kroemer and Zhores Alferov).

### 7.4.2 Anderson model and band offsets

**Anderson's Electron Affinity Rule** predicts ideal heterojunction band offsets by keeping the vacuum level $E_{\text{vac}}$ continuous across the interface:

$$\Delta E_c = q(\chi_1 - \chi_2), \qquad \Delta E_v = \Delta E_g - \Delta E_c = (E_{g2} + q\chi_2) - (E_{g1} + q\chi_1)$$

The built-in electrostatic potential $V_{\text{bi}}$ equals the work-function difference between the two isolated semiconductors, and the depletion widths $x_1, x_2$ on either side satisfy Poisson's equation with continuity of electric displacement ($\varepsilon_1 \mathcal{E}_1 = \varepsilon_2 \mathcal{E}_2$ at the interface):

$$V_{\text{bi}} = V_{\text{bi}1} + V_{\text{bi}2}, \qquad \frac{V_{\text{bi}1}}{V_{\text{bi}2}} = \frac{\varepsilon_2 N_2}{\varepsilon_1 N_1}$$

*(While Anderson's rule provides useful first-order estimates, interface dipoles and valence-band offset models such as the transitivity/model-solid theory yield more accurate experimental values.)*

### 7.4.3 Types of heterojunctions (straddling, staggered, broken)

Depending on the relative alignment of $E_{c1}, E_{v1}$ and $E_{c2}, E_{v2}$, heterojunctions fall into **three band-alignment classes**:

1. **Type I (Straddling Gap):** The narrower band gap lies completely inside the wider band gap ($E_{c2} > E_{c1}$ and $E_{v2} < E_{v1}$, e.g., $\text{GaAs / Al}_x\text{Ga}_{1-x}\text{As}$, $\text{InGaAs / InP}$, $\text{GaN / AlGaN}$). Both electrons and holes are confined in the narrow-gap layer—ideal for quantum-well lasers and LEDs.
2. **Type II (Staggered Gap):** Both band edges of Material 2 lie higher (or lower) than the corresponding edges of Material 1 ($E_{c2} > E_{c1}$ and $E_{v2} > E_{v1}$, e.g., $\text{InP / In}_{0.52}\text{Al}_{0.48}\text{As}$, $\text{GaAsSb / GaAs}$, $\text{Si / SiGe}$). Electrons accumulate on one side of the interface while holes accumulate on the opposite side.
3. **Type III (Broken / Misaligned Gap):** The conduction band minimum of one material lies **below** the valence band maximum of the other ($E_{c1} < E_{v2}$, e.g., $\text{InAs / GaSb}$), enabling direct band-to-band tunneling without a forbidden gap barrier (used in interband tunnel FETs and infrared detectors).

![Figure 7.3](./assets/Figure-7.3.png)
> *Figure 7.3: Classification of heterojunction energy-band alignments: (a) Type I straddling gap, (b) Type II staggered gap, and (c) Type III broken gap, alongside an equilibrium $n\text{-AlGaAs} / p\text{-GaAs}$ heterojunction band diagram showing conduction-band spike $\Delta E_c$ and valence-band step $\Delta E_v$.*

### 7.4.4 Lattice-matched and strained heterojunctions

* **Lattice-Matched Heterojunctions ($a_1 \approx a_2$):** Examples include $\text{Al}_x\text{Ga}_{1-x}\text{As / GaAs}$ and $\text{In}_{0.53}\text{Ga}_{0.47}\text{As / InP}$, offering atomically clean interfaces free of misfit dislocations.
* **Strained (Pseudomorphic) Heterojunctions:** Examples include $\text{Si / Si}_{1-x}\text{Ge}_x$ and $\text{InGaAs / GaAs}$ kept below the critical thickness $h_c$. Elastic biaxial strain shifts band edges and splits heavy-hole/light-hole degeneracies, reducing effective mass and boosting carrier mobility.

### 7.4.5 Graded heterojunctions

Abrupt heterojunctions often exhibit a sharp conduction-band **spike-and-notch** ($\Delta E_c$) that impedes majority-carrier flow and adds series resistance. Gradually grading the alloy composition $x(z)$ across a transition zone ($10\text{–}50\text{ nm}$) smooths out the abrupt $\Delta E_c$ spike while preserving the full band-gap difference $\Delta E_g$—a standard technique in graded-base $\text{SiGe}$ and $\text{AlGaAs/GaAs}$ heterojunction bipolar transistors (HBTs).

### 7.4.6 Current transport across heterojunctions

Current across an abrupt heterojunction combines **thermionic emission** over the interface band spike ($\Delta E_c$ or $\Delta E_v$), **quantum tunneling** through the narrow triangular top of the spike (**thermionic-field emission**), and **minority-carrier diffusion** in the quasi-neutral regions. Crucially, in an $N\text{-}p$ wide-emitter / narrow-base heterojunction (e.g., $N\text{-AlGaAs} / p\text{-GaAs}$), the valence-band barrier $\Delta E_v$ suppresses back-injection of holes into the emitter by a factor $\exp(\Delta E_v / k_B T)$, yielding near-unity emitter injection efficiency even when the base is more heavily doped than the emitter.

## 7.5 Quantum Wells and Superlattices

### 7.5.1 Quantum well subbands

Sandwiching an ultra-thin narrow-gap semiconductor layer (width $L_w \sim 5\text{–}15\text{ nm}$, such as $\text{GaAs}$) between two wide-gap barrier layers (such as $\text{Al}_{0.3}\text{Ga}_{0.7}\text{As}$) creates a Type I **quantum well** for both electrons and holes. Motion along the growth direction ($z$) is quantized into discrete **subband energy levels** $E_{n}$ ($n = 1, 2, 3, \dots$), while motion in the $(x, y)$ plane remains free:

$$E(n, k_x, k_y) = E_c + E_n + \frac{\hbar^2 (k_x^2 + k_y^2)}{2 m_e^*}$$

Optical transitions occur between quantized electron subbands and quantized heavy/light-hole subbands ($h\nu = E_g + E_{e1} + E_{hh1}$), allowing the emission/absorption wavelength to be tuned by adjusting well width $L_w$.

### 7.5.2 Modulation doping

In a uniformly doped semiconductor, ionized donor impurities sit directly inside the conducting channel, scattering carriers via Coulomb collisions and capping low-temperature mobility. In **modulation doping** (invented by Dingle, Störmer, Gossard, and Wiegmann in 1978), donors are placed **only inside the wide-gap barrier** ($\text{AlGaAs}$), separated from the undoped narrow-gap channel ($\text{GaAs}$) by an undoped **spacer layer** ($2\text{–}10\text{ nm}$).

### 7.5.3 Two-dimensional electron gas

Electrons from the ionized donors in the wide-gap barrier transfer across the spacer into the lower-energy conduction band of the undoped narrow-gap layer, where they are trapped in a narrow triangular electrostatic quantum well right at the heterointerface, forming a **two-dimensional electron gas (2DEG)** with sheet density $n_s \sim 10^{12}\text{–}10^{13}\text{ cm}^{-2}$. Because the 2DEG electrons are spatially separated from their parent ionized donors, ionized-impurity scattering is virtually eliminated, enabling **High Electron Mobility Transistors (HEMTs)** with record cutoff frequencies ($f_T > 500\text{ GHz}$).

![Figure 7.4](./assets/Figure-7.4.png)
> *Figure 7.4: Modulation-doped $n\text{-AlGaAs} / \text{spacer} / \text{undoped GaAs}$ heterostructure band diagram showing spatial separation between ionized donors ($N_d^+$) in the barrier and the confined two-dimensional electron gas (2DEG) quantum well at the interface.*

### 7.5.4 Superlattices and minibands

When multiple quantum wells are separated by sufficiently thin barriers ($L_b \lesssim 3\text{–}5\text{ nm}$), wave functions in adjacent wells overlap via quantum tunneling. Just as coupled atoms split into energy bands in a crystal, the coupled discrete quantum-well levels broaden into continuous **minibands** separated by **minigaps** with an artificial super-period $d = L_w + L_b$ (**Esaki-Tsu superlattice**), enabling custom band structures and quantum cascade lasers.

### 7.5.5 Resonant tunneling

A **double-barrier quantum well** structure (two thin barriers enclosing a narrow quantum well) acts as an electron Fabry-Pérot interferometer:

* When the energy of incident electrons does not align with a quantized subband $E_1$ inside the well, transmission is exponentially small.
* When applied bias aligns the emitter Fermi sea with the discrete well level $E_1$, constructive interference inside the well produces a sharp peak in **resonant tunneling transmission** ($T \to 1$).
* Increasing bias further pulls $E_1$ below the emitter conduction-band edge, cutting off resonant tunneling and creating a pronounced **negative differential resistance (NDR)** region used in **Resonant Tunneling Diodes (RTDs)** operating up to terahertz frequencies.

## 7.6 Semiconductor-Insulator Interfaces

The interface between a semiconductor and an insulating dielectric—epitomized by **thermally oxidized $\text{Si / SiO}_2$**—is the foundation of MOSFET technology.

### 7.6.1 Interface states

At the boundary where the periodic silicon crystal terminates against amorphous $\text{SiO}_2$, incomplete silicon bonds ($P_b$ centers, $\equiv\text{Si}\bullet$) introduce **interface trap states** ($D_{it}$, $\text{cm}^{-2}\cdot\text{eV}^{-1}$) distributed across the silicon band gap:

* Traps in the upper half of the gap behave as **acceptor-like** (neutral when empty, negatively charged when occupied by an electron).
* Traps in the lower half behave as **donor-like** (positively charged when empty, neutral when occupied).
* Because interface traps dynamically capture and emit carriers as gate voltage sweeps the surface Fermi level, they degrade MOSFET subthreshold swing, reduce channel mobility, and stretch out $C\text{-}V$ curves. Post-metallization annealing in forming gas ($\text{N}_2 / \text{H}_2$ at $\sim 400^\circ\text{C}$) passivates dangling bonds with hydrogen ($\equiv\text{Si–H}$), reducing $D_{it}$ to $\sim 10^9\text{–}10^{10}\text{ cm}^{-2}\cdot\text{eV}^{-1}$.

### 7.6.2 Fixed oxide charge, mobile ionic charge, oxide trapped charge

In addition to interface trap charge ($Q_{it}$), Deal's standardized classification identifies **three bulk oxide charge populations** inside the dielectric:

1. **Fixed Oxide Charge ($Q_f$):** Positive, non-mobile charge located within $\sim 2\text{–}3\text{ nm}$ of the $\text{Si/SiO}_2$ interface arising from incomplete oxidation (excess ionic silicon). $Q_f$ cannot be charged or discharged by varying gate bias and is lowest on $(100)$ silicon wafers.
2. **Mobile Ionic Charge ($Q_m$):** Positively charged alkali ions—primarily $\text{Na}^+$, $\text{K}^+$, and $\text{Li}^+$—introduced by process contamination. Under elevated temperature and gate electric field, mobile ions drift across the oxide, causing unstable threshold-voltage shifts ($V_T$ hysteresis).
3. **Oxide Trapped Charge ($Q_{ot}$):** Positive or negative charge trapped in bulk dielectric defects when energetic hot carriers are injected from the channel or ionizing radiation generates electron-hole pairs in the oxide.

![Figure 7.5](./assets/Figure-7.5.png)
> *Figure 7.5: Spatial distribution of the four standard charges in a thermal $\text{Si / SiO}_2$ structure: interface trapped charge ($Q_{it}$), fixed oxide charge ($Q_f$), mobile ionic charge ($Q_m$), and oxide trapped charge ($Q_{ot}$).*

### 7.6.3 Silicon-silicon dioxide interface

Thermally grown $\text{SiO}_2$ on $\text{Si}(100)$ combines a wide band gap ($E_g \approx 9.0\text{ eV}$), large symmetric band offsets to silicon ($\Delta E_c \approx 3.1\text{ eV}$ for electrons, $\Delta E_v \approx 4.7\text{ eV}$ for holes), high dielectric breakdown field ($\sim 10\text{–}15\text{ MV/cm}$), and an atomically abrupt transition region ($< 0.5\text{ nm}$), making it the most near-ideal semiconductor-insulator system in solid-state electronics.

---

[[INDEX|← Syllabus]] | [[06-PN-Junctions|← Previous]] | [[08-Special-Semiconductor-Diodes|Next →]]