---
subject: "Solid State Electronic Devices"
topic: 18
status: figures-pending
tags:
  - ec
  - solid-state-electronic-devices
---

[[INDEX|← Syllabus]] | [[17-Integrated-Circuit-Fabrication-Technology|← Previous]] | [[INDEX|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 18. Device Modeling and Characterization

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Device Modeling and Characterization))
    TCAD Device Simulation
      Drift-Diffusion PDE System
      Numerical Discretization Gummel Newton
      Process and Device TCAD Flow
      Monte Carlo Hydrodynamic and Quantum Models
    SPICE Compact Models
      Diode Compact Model Parameters
      BJT Gummel-Poon and VBIC Parameters
      MOSFET BSIM and PSP Models
      Parameter Extraction Methodology
    Electrical Characterization
      I-V and C-V Profiling
      Four-Point Probe and Spreading Resistance
      Hall Effect Measurements
      Deep-Level Transient Spectroscopy DLTS
      MOSFET Charge Pumping
      RF S-Parameter Characterization
    Physical Characterization
      Optical Microscopy and Ellipsometry
      SEM and TEM Imaging
      X-Ray Diffraction XRD
      SIMS and Auger Electron Spectroscopy
    Electronic Noise in Devices
      Thermal Johnson-Nyquist Noise
      Shot Noise
      Flicker 1-over-f Noise
      Generation-Recombination Noise
      Noise in Diodes BJTs and FETs
```

---

## 18.1 Device Simulation

Before committing millions of dollars to silicon mask sets and wafer runs, semiconductor engineers rely on **Technology Computer-Aided Design (TCAD)** to simulate fabrication steps and predict internal electric fields, carrier distributions, and terminal $I\text{-}V$ / $C\text{-}V$ characteristics directly from fundamental semiconductor physics.

### 18.1.1 Drift-diffusion model

As established in Section 5.5, the classical **drift-diffusion (DD) transport model** solves a coupled system of three nonlinear partial differential equations for three primary unknown fields—electrostatic potential $\psi(\mathbf{r}, t)$, electron concentration $n(\mathbf{r}, t)$, and hole concentration $p(\mathbf{r}, t)$:

1. **Poisson's Equation:**

$$\nabla \cdot \big(\varepsilon_s \nabla \psi\big) = -q\big(p - n + N_d^+ - N_a^-\big)$$

2. **Electron Continuity Equation:**

$$\frac{\partial n}{\partial t} = \frac{1}{q}\nabla \cdot \mathbf{J}_n + G - R, \qquad \mathbf{J}_n = q n \mu_n \boldsymbol{\mathcal{E}} + q D_n \nabla n$$

3. **Hole Continuity Equation:**

$$\frac{\partial p}{\partial t} = -\frac{1}{q}\nabla \cdot \mathbf{J}_p + G - R, \qquad \mathbf{J}_p = q p \mu_p \boldsymbol{\mathcal{E}} - q D_p \nabla p$$

supplemented by empirical field-, doping-, and temperature-dependent mobility models $\mu(\mathcal{E}, N_{\text{dop}}, T)$, band-gap narrowing, and SRH/Auger/impact-ionization generation-recombination models.

### 18.1.2 Numerical solution of Poisson and continuity equations

Because carrier concentrations vary exponentially with electrostatic potential ($n, p \propto e^{\pm q\psi / k_B T}$), standard finite-difference discretization causes severe numerical oscillations whenever the potential change across a mesh cell exceeds $2 V_T$ ($\sim 52\text{ mV}$).

1. **Scharfetter-Gummel Discretization:** Integrates the drift-diffusion current equation analytically between adjacent mesh nodes $i$ and $j$ assuming constant electric field and current across the element, replacing unstable central differences with exponential Bernoulli functions $B(x) = \frac{x}{e^x - 1}$ that guarantee strict current conservation and stability across steep junctions.
2. **Nonlinear Iteration Schemes:**
   * **Gummel (Decoupled) Method:** Solves Poisson's equation, electron continuity, and hole continuity sequentially in a loop until convergence—fast and memory-efficient at low bias/low injection.
   * **Newton (Fully Coupled) Method:** Linearizes all three equations simultaneously into a single large Jacobian matrix $\mathbf{J}\,\Delta\mathbf{x} = -\mathbf{F}(\mathbf{x})$—essential at high currents and strong coupling where Gummel iteration stalls.

### 18.1.3 TCAD process and device simulation

A complete **TCAD simulation flow** links two sequential tools:

* **Process TCAD** (e.g., Sentaurus Process, Silvaco Athena): Simulates wafer oxidation, ion implantation (Monte Carlo ion trajectories), diffusion, etching, and deposition on a 2D/3D adaptive mesh to generate the exact physical device geometry and doping profile $N_d(\mathbf{r}), N_a(\mathbf{r})$.
* **Device TCAD** (e.g., Sentaurus Device, Silvaco Atlas): Imports the generated mesh and doping profile, applies terminal voltage sweeps, and solves the drift-diffusion/quantum transport equations to extract $I_D\text{–}V_{GS}$, $I_D\text{–}V_{DS}$, $C\text{-}V$, breakdown voltage, and transient waveforms.

### 18.1.4 Monte Carlo and quantum-corrected models

In sub-$30\text{ nm}$ nanoscale transistors, local drift-diffusion breaks down because carriers traverse the channel quasi-ballistically without reaching local thermal equilibrium with the lattice, and quantum confinement shifts inversion charge away from the gate interface:

* **Hydrodynamic (Energy-Balance) Models:** Add carrier temperature $T_n(\mathbf{r}), T_p(\mathbf{r})$ energy-conservation equations to capture non-local **velocity overshoot** and hot-carrier energy distributions.
* **Density-Gradient & Schrödinger-Poisson Quantum Corrections:** Couple the 1D/2D Schrödinger equation (or quantum Bohm potential) self-consistently with Poisson's equation to capture inversion-layer subband quantization and quantum threshold shifts.
* **Ensemble Monte Carlo (EMC) & Non-Equilibrium Green's Function (NEGF):** EMC tracks tens of thousands of individual particles stochastically through free flights and quantum scattering events in full Brillouin-zone band structures, while NEGF solves quantum-coherent ballistic and tunneling transport in sub-$10\text{ nm}$ FinFETs, nanosheets, and TFETs.

![Figure 18.1](./assets/Figure-18.1.png)
> *Figure 18.1: Hierarchy of semiconductor simulation methodologies illustrating the trade-off between physical accuracy and computational cost across SPICE compact models, drift-diffusion TCAD, hydrodynamic/quantum-corrected models, Ensemble Monte Carlo, and atomistic NEGF solvers.*

---

## 18.2 Compact Models

While TCAD takes minutes to hours to simulate a single transistor, circuit simulators (**SPICE**) must evaluate millions of transistors across thousands of time steps in seconds. **Compact models** bridge device physics and circuit design by capturing terminal charges and currents with fast, smooth, analytical equations parameterized by measurable device constants.

### 18.2.1 Diode model parameters

The standard SPICE $p\text{-}n$ junction diode compact model requires parameters capturing DC $I\text{-}V$, breakdown, charge storage, and temperature behavior:

* **DC Parameters:** Saturation current `IS` ($I_0$), emission/ideality coefficient `N` ($\eta$), ohmic series resistance `RS` ($R_s$), reverse breakdown voltage `BV` ($V_{\text{BR}}$), and current at breakdown `IBV`.
* **Capacitance & Transient Parameters:** Zero-bias junction capacitance `CJO` ($C_{j0}$), built-in junction potential `VJ` ($V_{\text{bi}}$), grading coefficient `M` ($m = 0.33\text{–}0.5$), and minority-carrier transit time `TT` ($\tau_T$, setting diffusion capacitance $C_d = \tau_T g_d$).
* **Temperature Parameters:** Band-gap energy `EG` ($1.11\text{ eV}$ for $\text{Si}$) and saturation-current temperature exponent `XTI` ($\approx 3$).

### 18.2.2 BJT model parameters

The SPICE **Gummel-Poon** (and advanced RF **VBIC / HICUM**) BJT compact models parameterize:

* **Gains & Saturation Current:** Transport saturation current `IS`, ideal forward/reverse beta `BF` ($\beta_F$) and `BR` ($\beta_R$), and Early voltages `VAF` ($V_{AF}$) and `VAR` ($V_{AR}$).
* **Non-Ideal Gain Roll-Off:** Low-current EB/CB recombination parameters (`ISE`, `NE`, `ISC`, `NC`) and high-injection knee currents `IKF` and `IKR` (modeling the Webster effect $\beta_F \propto 1/I_C$).
* **Parasitic Resistances & Delays:** Zero-bias base resistance `RB` (plus current-crowding parameter `IRB`), emitter resistance `RE`, collector resistance `RC`, depletion capacitances (`CJE`, `VJE`, `MJE`, `CJC`, `VJC`, `MJC`), and forward/reverse transit times `TF` ($\tau_F$, plus Kirk-effect parameters `ITF`, `VTF`) and `TR` ($\tau_R$).

### 18.2.3 MOSFET compact models (BSIM, PSP)

Modern IC foundries rely on standardized, charge-conserving compact models maintained by the Compact Model Coalition (CMC):

* **BSIM Family (Berkeley Short-Channel IGFET Model — BSIM3, BSIM4, BSIM-CMG):** Threshold-voltage-based models incorporating analytical formulations for short-channel $V_T$ roll-off, DIBL, body effect, vertical-field mobility degradation, velocity saturation, channel-length modulation, gate tunneling leakage, and GIDL. **BSIM-CMG** (Common Multi-Gate) is the industry standard for 3D FinFETs and GAA nanosheets.
* **PSP (Penn State–Philips Model):** A **surface-potential-based** compact model that solves analytically for the exact surface potential $\psi_s$ at source and drain rather than patching together separate linear, saturation, and subthreshold equations—guaranteeing infinite smoothness ($C^\infty$ continuity) across all operating regions, which is critical for RF distortion and harmonic-balance simulation.

### 18.2.4 Parameter extraction

Model parameters are extracted systematically from dedicated on-wafer **Process Control Monitor (PCM) test structures** (large-area capacitors, long/wide transistors, short/narrow transistor arrays, and ring oscillators) using a **divide-and-conquer strategy**:

1. Extract oxide thickness $t_{\text{ox}}$, flat-band voltage $V_{\text{FB}}$, and substrate doping $N_a$ from large-area MOS $C\text{-}V$ curves.
2. Extract long-channel $V_{T0}$, low-field mobility $\mu_0$, and body factor $\gamma$ from linear-region $I_D\text{–}V_{GS}$ sweeps at small $V_{DS}$ ($50\text{ mV}$).
3. Extract effective channel length reduction $\Delta L$ and series resistance $R_{SD}$ from total resistance $R_{\text{tot}}(L_{\text{drawn}}) = R_{SD} + R_{\text{ch}}'(L_{\text{drawn}} - \Delta L)$ across varying drawn gate lengths.
4. Extract short-channel SCE, DIBL, velocity saturation $v_{\text{sat}}$, and output conductance parameters from minimum-length $I_D\text{–}V_{GS}$ and $I_D\text{–}V_{DS}$ curves.

---


![Figure 18.4](./assets/Figure-18.4.png)
> *Figure 18.4: Large-signal BJT Gummel-Poon and MOSFET compact equivalent circuit models used in SPICE simulation.*

## 18.3 Electrical Characterization

### 18.3.1 I-V and C-V measurement

* **DC Semiconductor Parameter Analyzers (SMUs — Source Measure Units):** Force precise voltage or current while simultaneously measuring current or voltage down to femtoampere ($10^{-15}\text{ A}$) resolution using triaxial guarded cables to eliminate leakage, extracting diode ideality $\eta$, BJT Gummel plots ($\ln I_C, \ln I_B$ vs. $V_{BE}$), and MOSFET transfer/output characteristics.
* **LCR Meters & Quasi-Static** $C\text{-}V$ **Meters:** Superimpose a small AC test signal ($10\text{–}30\text{ mV}$ at $1\text{ kHz–}1\text{ MHz}$) onto a DC bias sweep to measure parallel capacitance $C_p$ and conductance $G_p$, extracting doping profiles $N(W) = \frac{2}{q\varepsilon_s A^2}\left[\frac{d(1/C^2)}{dV}\right]^{-1}$, oxide thickness, and interface trap densities.

### 18.3.2 Four-point probe and spreading resistance

* **Four-Point Probe:** Eliminates probe contact resistance to measure sheet resistance $R_s = 4.532 (V/I)$ and bulk resistivity $\rho = R_s t$ (Section 4.3.1).
* **Spreading Resistance Profiling (SRP):** Bevels a sample at a shallow angle ($\sim 0.1^\circ\text{–}1^\circ$) and steps two closely spaced micro-probes down the beveled slope, measuring localized spreading resistance $R_{\text{sp}} = \frac{\rho(z)}{4 r_{\text{tip}}}$ to reconstruct high-resolution depth profiles of active carrier concentration across multi-layer junctions.

### 18.3.3 Hall measurement

Applies orthogonal current $I_x$ and magnetic field $B_z$ to measure transverse Hall voltage $V_H = \frac{I_x B_z}{q n t}$ (Section 4.3.2), directly determining carrier type, sheet/bulk carrier concentration, and Hall mobility $\mu_H = \vert{}R_H\vert{} / \rho$ across temperature.

### 18.3.4 Deep-level transient spectroscopy

**Deep-Level Transient Spectroscopy (DLTS)** (invented by D. V. Lang in 1974) is an ultra-sensitive capacitance transient technique capable of detecting deep band-gap defect traps down to concentrations of $10^{10}\text{ cm}^{-3}$ ($1\text{ part in }10^{12}$):

1. A reverse-biased $p\text{-}n$ or Schottky diode is pulsed briefly to zero bias (**filling pulse**), flooding the depletion region with majority carriers that fill deep traps at energy $E_t$.
2. When reverse bias is restored, trapped carriers thermally emit back into the band at an exponentially temperature-dependent emission rate $e_n(T) = \sigma_n v_{\text{th}} N_c \exp\left(-\frac{E_c - E_t}{k_B T}\right)$, producing an exponential capacitance transient $\Delta C(t) = \Delta C_0 e^{-e_n t}$.
3. Sampling the capacitance difference $\Delta C(t_1) - \Delta C(t_2)$ at two fixed rate-window times $(t_1, t_2)$ while scanning temperature $T$ produces a sharp **DLTS peak** at the temperature where $e_n(T_{\text{peak}}) = \frac{\ln(t_2/t_1)}{t_2 - t_1}$. An Arrhenius plot of $\ln(T_{\text{peak}}^2 / e_n)$ vs. $1/T_{\text{peak}}$ yields the **trap activation energy** $E_c - E_t$, **capture cross-section** $\sigma_n$, and **trap concentration** $N_t = 2 N_d \frac{\Delta C_0}{C_0}$.

### 18.3.5 Charge pumping

**Charge Pumping (CP)** directly measures the **interface trap density** $D_{it}$ inside actual micron/nanometer MOSFETs (where gate area is too small for conventional $C\text{-}V$):

* With source and drain grounded (or slightly reverse-biased), a periodic trapezoidal pulse train is applied to the MOSFET gate, sweeping the surface continuously between **accumulation** (where interface traps capture majority holes from the substrate) and **inversion** (where interface traps capture majority electrons from the source/drain, recombining with the previously trapped holes).
* Each gate pulse pumps a fixed net recombination charge $Q_{\text{cp}} = q^2 A_G \overline{D_{it}} \Delta\psi_s$ per cycle into the substrate, producing a directly measurable DC **substrate charge-pumping current** $I_{\text{cp}} = f \cdot Q_{\text{cp}}$ proportional to frequency $f$ and mean interface trap density $\overline{D_{it}}$.

### 18.3.6 S-parameter and RF characterization

At microwave and millimeter-wave frequencies ($1\text{–}110+\text{ GHz}$), open/short-circuit $Y$- and $Z$-parameters cannot be measured directly without parasitic oscillation or radiation. Instead, a **Vector Network Analyzer (VNA)** measures incident and reflected traveling voltage waves at $50\ \Omega$ ports to obtain **Scattering Parameters (**$S_{11}, S_{12}, S_{21}, S_{22}$**)**. After on-wafer **de-embedding** (subtracting bond-pad and interconnect parasitics using open/short dummy structures), $S$-parameters are converted mathematically to $Y$- and $H$-parameters to extract small-signal capacitances ($C_{gs}, C_{gd}$), transconductance $g_m$, cutoff frequency $f_T$ (from $\vert{}h_{21}\vert{} = 1$), and maximum oscillation frequency $f_{\max}$ (from Mason's unilateral gain $U = 1$).

![Figure 18.2](./assets/Figure-18.2.png)
> *Figure 18.2: Advanced electrical characterization techniques: (a) Deep-Level Transient Spectroscopy (DLTS) filling pulse, capacitance emission transient* $\Delta C(t)$*, and rate-window temperature peak, and (b) MOSFET Charge Pumping pulse bias setup measuring DC substrate recombination current* $I_{\text{cp}}$*.*

---

## 18.4 Physical Characterization

Electrical measurements reveal *how* a device performs, whereas **physical and structural characterization** reveals *why*—inspecting layer thicknesses, crystal defects, atomic composition, and nanoscale dimensions.

### 18.4.1 Optical microscopy and ellipsometry

* **Optical Microscopy:** Rapid non-destructive wafer inspection down to diffraction-limited resolution ($\sim 0.2\text{–}0.5\ \mu\text{m}$), used to detect macro-defects, alignment marks, and etched dislocation pits.
* **Spectroscopic Ellipsometry (SE):** Measures the change in polarization state (amplitude ratio $\Psi$ and phase difference $\Delta$) of polarized light reflected obliquely off thin dielectric or semiconductor stacks across UV-visible-IR wavelengths, extracting **film thickness with sub-angstrom (**$0.01\text{ nm}$**) precision** and optical refractive index $n(\lambda), k(\lambda)$ completely non-destructively.

### 18.4.2 SEM and TEM

* **Scanning Electron Microscopy (SEM):** Scans a focused electron beam ($0.5\text{–}30\text{ keV}$) across the wafer surface and detects secondary electrons, achieving **nanometer-scale (**$\sim 1\text{ nm}$**) 3D topographical imaging**—used inline in fabs (**CD-SEM**) to measure FinFET fin widths, gate lengths, and contact hole diameters.
* **Transmission Electron Microscopy (TEM / STEM):** Transmits a high-energy electron beam ($100\text{–}300\text{ keV}$) through an ultra-thin electron-transparent cross-section ($< 50\text{ nm}$ thick, prepared via Focused Ion Beam, FIB), achieving **sub-angstrom (**$< 0.05\text{ nm}$**) atomic-lattice resolution** to directly image individual atomic columns, high-$\kappa$ gate stacks, strained $\text{SiGe}$ lattices, and misfit dislocations.

### 18.4.3 X-ray diffraction

**High-Resolution X-Ray Diffraction (HR-XRD)** directs monochromatic X-rays ($\lambda \approx 1.54\text{ \AA}$, $\text{Cu K}\alpha$) onto a crystal and measures diffracted intensity versus angle $\theta$ governed by **Bragg's Law**:

$$
2 d_{hkl} \sin\theta = n\lambda
$$

HR-XRD non-destructively determines crystal orientation, epilayer lattice constant, **alloy composition** (e.g., $\text{Ge}$ fraction $x$ in $\text{Si}_{1-x}\text{Ge}_x$ or $\text{In}$ fraction in $\text{InGaAs}$), **elastic strain/relaxation**, and superlattice period thickness from Pendellösung interference fringes.

### 18.4.4 SIMS and Auger spectroscopy

* **Secondary Ion Mass Spectrometry (SIMS):** Sputters a primary ion beam ($\text{Cs}^+$ or $\text{O}_2^+$) slowly into the wafer while analyzing ejected secondary ions with a mass spectrometer. SIMS reconstructs **total chemical impurity depth profiles** ($C(z)$ vs. depth $z$) with nanometer depth resolution and ultra-high sensitivity down to $10^{14}\text{ cm}^{-3}$ ($\text{ppb}$ levels). *(Note: SIMS measures total chemical concentration, whereas SRP/Hall measures electrically active dopant concentration.)*
* **Auger Electron Spectroscopy (AES) & X-Ray Photoelectron Spectroscopy (XPS):** Bombards the top $1\text{–}5\text{ nm}$ of a surface with electrons (AES) or X-rays (XPS) and measures the kinetic energy of emitted Auger or photoelectrons to identify surface elemental composition and chemical bonding states (e.g., distinguishing $\text{Si}^0$ from $\text{Si}^{4+}$ in $\text{SiO}_2$).

| Characterization Tool | Probe / Signal | Spatial / Depth Resolution | Primary Measured Property | Destructive? | 
| ----- | ----- | ----- | ----- | ----- | 
| **Spectroscopic Ellipsometry** | Polarized UV-Vis-IR light | $< 0.1\text{ nm}$ thickness | Thin-film thickness, refractive index $n, k$ | No | 
| **CD-SEM** | $1\text{–}30\text{ keV}$ e-beam / secondary $e^-$ | $\sim 1\text{ nm}$ lateral | Surface topography, critical dimension (CD) | No (in-fab) | 
| **Cross-Sectional TEM** | $200\text{ keV}$ transmitted $e^-$ | $< 0.05\text{ nm}$ (atomic) | Crystal lattice, gate stack, dislocations | Yes (FIB lamella) | 
| **HR-XRD** | X-ray Bragg diffraction | $\sim 10^{-5}$ strain sensitivity | Lattice constant, alloy composition, strain | No | 
| **SIMS** | Primary ion sputtering / mass spec | $\sim 1\text{–}2\text{ nm}$ depth | Dopant & impurity chemical depth profile $C(z)$ | Yes (micro-crater) | 

---

## 18.5 Noise in Semiconductor Devices

**Electronic noise** consists of spontaneous random fluctuations in current or voltage around a DC operating point arising from the discrete nature of electric charge and thermal agitation. Noise sets the fundamental lower limit on the weakest signal a sensor, receiver, or amplifier can detect. Because noise waveforms are stochastic, they are quantified by their **mean-square spectral density** $S_i(f)$ ($\text{A}^2/\text{Hz}$) or $S_v(f)$ ($\text{V}^2/\text{Hz}$) over bandwidth $\Delta f$.

### 18.5.1 Thermal noise

**Thermal (Johnson-Nyquist) noise** originates from the random Brownian thermal motion of free charge carriers inside any dissipative resistive element of resistance $R$ at absolute temperature $T$, even with **zero DC current flowing**. Derived from thermodynamic equipartition and blackbody transmission-line theory, thermal noise has a flat (**white**) power spectral density up to terahertz frequencies ($\sim k_B T / h \approx 6\text{ THz}$ at $300\text{ K}$):

$$
S_v(f) = \frac{\overline{v_n^2}}{\Delta f} = 4 k_B T R \quad (\text{V}^2/\text{Hz}), \qquad S_i(f) = \frac{\overline{i_n^2}}{\Delta f} = \frac{4 k_B T}{R} = 4 k_B T G \quad (\text{A}^2/\text{Hz})
$$

### 18.5.2 Shot noise

**Shot noise** (derived by Walter Schottky in 1918) arises from the discrete, quantized nature of electric charge ($q = 1.602 \times 10^{-19}\text{ C}$) whenever carriers cross a potential barrier (such as a $p\text{-}n$ junction, Schottky barrier, or vacuum tube) independently and randomly in time following Poisson statistics. Shot noise is also **white** up to the inverse carrier transit time and scales linearly with the average DC current $I$:

$$
S_i(f) = \frac{\overline{i_n^2}}{\Delta f} = 2 q I \quad (\text{A}^2/\text{Hz})
$$

*(Note: Shot noise does NOT occur in simple metallic/ohmic resistors where long-range Coulomb correlations suppress number fluctuations, nor in forward-biased junction currents when opposing forward and reverse components cancel at* $I = 0$*; at* $I = 0$*, a diode's two opposing saturation currents* $I_0$ *produce* $S_i = 2q I_0 + 2q I_0 = 4 q I_0 = 4 k_B T g_{d0}$*, matching thermal equilibrium Nyquist noise!)*

### 18.5.3 Flicker (1/f) noise

**Flicker noise** (or **pink noise**) exhibits a power spectral density inversely proportional to frequency ($S(f) \propto 1/f^\gamma$ with $\gamma \approx 0.8\text{–}1.2$), dominating at low frequencies ($f < 1\text{ kHz–}1\text{ MHz}$):

* **Physical Origin:** In MOSFETs, flicker noise arises primarily from random **trapping and detrapping of channel carriers** by slow oxide border traps near the $\text{Si/SiO}_2$ interface (**McWhorter number-fluctuation model**), compounded by mobility fluctuations (**Hooge model**):

$$
S_{id,\text{1/f}}(f) = \frac{K_F \, I_D^{a_f}}{C_{\text{ox}} W L \, f}, \qquad S_{vg,\text{1/f}}(f) = \frac{S_{id,\text{1/f}}(f)}{g_m^2} = \frac{K_F}{C_{\text{ox}}^2 W L \, f}
$$

* Because input-referred flicker noise power scales inversely with gate area ($W L$), low-noise analog circuits (op-amp input differential pairs, bandgap references) use **large-area transistors** ($W \cdot L$ large) or JFETs/BJTs (whose bulk conduction avoids oxide surface traps).

### 18.5.4 Generation-recombination noise

**Generation-Recombination (G-R) noise** occurs when discrete bulk SRH traps capture and re-emit carriers with a single characteristic time constant $\tau_0$, causing random fluctuations in free carrier number. Taking the Fourier transform of the exponential autocorrelation $e^{-|t|/\tau_0}$ yields a **Lorentzian spectrum** (flat below corner frequency $f_0 = (2\pi\tau_0)^{-1}$ and rolling off as $1/f^2$ above $f_0$):

$$
S_{i,\text{GR}}(f) = \frac{S_0}{1 + (2\pi f \tau_0)^2}
$$

*(Superposing many G-R traps with a wide uniform distribution of time constants* $\tau_0$ *mathematically generates* $1/f$ *flicker noise!)*

### 18.5.5 Noise in diodes, BJTs, and FETs

1. **$p\text{-}n$ and Schottky Diodes:** Dominated by series resistance thermal noise ($4 k_B T R_s$), junction shot noise ($2 q (I_D + 2 I_0)$), and low-frequency $1/f$ surface noise.
2. **Bipolar Junction Transistors (BJTs):**
   * **Base spreading resistance thermal noise:** $\overline{v_{nb}^2} = 4 k_B T r_b \Delta f$.
   * **Base current shot noise +** $1/f$ **noise:** $\overline{i_{nb}^2} = \left(2 q I_B + \frac{K_F I_B^{a_f}}{f}\right)\Delta f$.
   * **Collector current shot noise:** $\overline{i_{nc}^2} = 2 q I_C \Delta f$.
3. **MOSFETs:**
   * **Channel thermal noise:** Because a conducting inversion channel is a distributed nonlinear resistor, integrating thermal noise along the channel yields:
     $$\overline{i_{nd}^2} = 4 k_B T \gamma_n g_{d0} \Delta f \approx 4 k_B T \gamma_n g_m \Delta f$$
     where $g_{d0}$ is zero-bias drain conductance and the excess noise factor is $\gamma_n = \frac{2}{3}$ in long-channel saturation (rising to $\gamma_n \approx 1.3\text{–}2.0$ in short-channel velocity-saturated MOSFETs due to hot carriers).
   * **Gate-induced thermal noise & flicker noise:** High-frequency capacitive coupling from channel potential fluctuations induces correlated gate current noise ($\propto \omega^2 C_{gs}^2 / g_m$), while low frequencies are dominated by $1/f$ noise ($\overline{v_{ng}^2} = \frac{K_F}{C_{\text{ox}}^2 W L f}\Delta f$).

![Figure 18.3](./assets/Figure-18.3.png)
> *Figure 18.3: (a) Composite power spectral density* $S(f)$ *versus frequency illustrating* $1/f$ *flicker noise, Lorentzian generation-recombination roll-off, and white thermal/shot noise floor, and (b) small-signal noise equivalent circuit of a MOSFET showing channel thermal/flicker current noise* $\overline{i_{nd}^2}$ *and induced gate noise* $\overline{i_{ng}^2}$*.*

| Device Type | Primary White Noise Sources | Low-Frequency $1/f$ Noise Level | High-Frequency Noise Figure ($F_{\min}$) |
| :--- | :--- | :--- | :--- |
| **Resistor ($R$)** | Thermal noise $\overline{v_n^2} = 4 k_B T R \Delta f$ | Very low (metal film) to moderate (poly/carbon) | Passive loss ($F = L$) |
| **PN / Schottky Diode** | Shot noise $\overline{i_n^2} = 2 q I \Delta f$ + $R_s$ thermal | Low (especially Schottky / buried junctions) | Low (RF mixers/detectors) |
| **BJT / HBT** | Collector shot ($2q I_C$), base shot ($2q I_B$), $r_b$ thermal ($4k_B T r_b$) | **Very low** (bulk vertical transport) | Low (minimized by low $r_b$ and high $f_T$) |
| **MOSFET** | Channel thermal ($4 k_B T \gamma_n g_m$), induced gate noise | **High** ($\propto 1/(W L f)$ due to $\text{Si/SiO}_2$ traps) | Low at GHz when scaled ($f_T > 200\text{ GHz}$) |
| **HEMT / pHEMT** | 2DEG channel thermal noise (ultra-low $\gamma_n$) | Moderate | **Lowest of all transistors** ($< 0.5\text{ dB}$ at mmWave) |

---

[[INDEX|← Syllabus]] | [[17-Integrated-Circuit-Fabrication-Technology|← Previous]] | 
![Figure 18.5](./assets/Figure-18.5.png)
> *Figure 18.5: Semiconductor physical and electrical characterization workflows: $C$-$V$ doping profiling, Hall-effect measurement, and SIMS/TEM analysis.*

[[INDEX|Next →]]