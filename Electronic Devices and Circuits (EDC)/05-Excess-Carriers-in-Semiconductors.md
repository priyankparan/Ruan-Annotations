---
subject: "Solid State Electronic Devices"
topic: 5
status: figures-pending
tags:
  - ec
  - solid-state-electronic-devices
---

[[INDEX|← Syllabus]] | [[04-Carrier-Transport|← Previous]] | [[06-PN-Junctions|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 5. Excess Carriers in Semiconductors

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Excess Carriers in Semiconductors))
    Optical Absorption
      Beer-Lambert Law and Absorption Coefficient
      Band-to-Band and Sub-Gap Absorption
      Direct vs Indirect Absorption
      Optical Generation Rate
    Luminescence
      Photoluminescence
      Electroluminescence
      Cathodoluminescence
      Internal Quantum Efficiency
    Lifetime and Photoconductivity
      Excess Carriers delta-n and delta-p
      Direct Band-to-Band Recombination
      Indirect SRH Trap Recombination
      Auger and Surface Recombination
      Low-Level and High-Level Injection
      Photoconductivity and Quasi-Fermi Levels
    Carrier Diffusion
      Diffusion and Built-In Fields
      1D Continuity Equation
      Minority Carrier Diffusion Equation
      Diffusion Length Ln and Lp
      Steady-State Injection Profiles
      Haynes-Shockley Experiment
      Quasi-Fermi Level Gradients
    Basic Semiconductor Equations
      Poissons Equation
      Drift-Diffusion Current Equations
      Time-Dependent Continuity Equations
      Boundary Conditions
```

---

## 5.1 Optical Absorption

When external energy—such as light illumination, forward-bias carrier injection, or an electron beam—disturbs a semiconductor from thermal equilibrium, electron and hole concentrations rise above their equilibrium values ($n > n_0,\ p > p_0$). These additional carriers are called **excess carriers** ($\Delta n = n - n_0$, $\Delta p = p - p_0$).

### 5.1.1 Absorption coefficient

Consider a monochromatic light beam of photon energy $h\nu = \frac{hc}{\lambda}$ and optical intensity (power per unit area) $I_0$ incident normally at $x = 0$ on a uniform semiconductor slab. As the beam penetrates to depth $x$, photons are absorbed in proportion to the local intensity $I(x)$:

$$-\frac{dI(x)}{dx} = \alpha(\nu)\, I(x)$$

Integrating from $x = 0$ ($I(0) = I_0$) yields the **Beer-Lambert optical absorption law**:

$$I(x) = I_0 e^{-\alpha x}$$

where $\alpha(\nu)$ ($\text{cm}^{-1}$) is the **optical absorption coefficient**, and $L_{\text{opt}} = 1/\alpha$ is the characteristic **optical penetration (absorption) depth** at which intensity decays to $1/e \approx 36.8\%$ of its surface value.

![Figure 5.1](./assets/Figure-5.1.png)
> *Figure 5.1: Exponential attenuation of optical intensity $I(x) = I_0 e^{-\alpha x}$ inside a semiconductor slab of thickness $W$ and band-to-band electron-hole pair generation for photons with $h\nu \ge E_g$.*

### 5.1.2 Band-to-band and sub-gap absorption

* **Fundamental (Band-to-Band) Absorption ($h\nu \ge E_g$):** A photon with energy greater than or equal to the band gap $E_g$ (corresponding to wavelengths $\lambda \le \lambda_c = \frac{hc}{E_g} = \frac{1.24\ \mu\text{m}}{E_g\text{ (eV)}}$) excites an electron from the valence band into the conduction band, generating one mobile electron-hole pair (EHP). Any excess photon energy $h\nu - E_g$ is rapidly dissipated to the crystal lattice as heat (phonons) within $\sim 10^{-13}\text{ s}$ (**thermalization**).
* **Sub-Gap Absorption ($h\nu < E_g$):** For photons below the band-gap threshold, intrinsic band-to-band transitions cannot occur, so the semiconductor is largely transparent ($\alpha$ drops by orders of magnitude). Weak sub-gap absorption still arises from:
  1. **Excitonic absorption** (bound electron-hole pairs just below $E_g$ at low temperatures).
  2. **Impurity / defect transitions** (exciting electrons between shallow donor/acceptor or deep trap levels and a band edge).
  3. **Free-carrier absorption** (intraband excitation of existing free electrons or holes to higher kinetic energies within the same band, scaling as $\alpha_{\text{fc}} \propto \lambda^2$).

### 5.1.3 Absorption in direct and indirect semiconductors

The functional dependence of $\alpha(h\nu)$ near the absorption edge $h\nu \approx E_g$ differs sharply between direct and indirect band-gap semiconductors:

1. **Direct Band-Gap Semiconductors ($\text{GaAs}, \text{InP}, \text{GaN}$):** Optical transitions conserve crystal momentum directly ($\Delta\mathbf{k} \approx \mathbf{0}$) without phonon assistance, yielding a steep absorption onset ($\alpha \sim 10^4\text{–}10^5\text{ cm}^{-1}$ just above $E_g$):

$$\alpha(h\nu) = A_{\text{dir}} (h\nu - E_g)^{1/2}, \qquad h\nu \ge E_g$$

Because $\alpha$ is so large, $> 90\%$ of incident above-gap light is absorbed within just $1\text{–}2\ \mu\text{m}$ of the surface, enabling thin-film direct-gap solar cells and high-speed photodiodes.
2. **Indirect Band-Gap Semiconductors ($\text{Si}, \text{Ge}$):** Transitions near $E_g$ require simultaneous absorption or emission of a phonon of energy $E_{\text{ph}}$ to supply the momentum mismatch $\hbar(\mathbf{k}_c - \mathbf{k}_v)$. Because this second-order process is far less probable, $\alpha$ rises gradually ($\alpha \sim 10^1\text{–}10^3\text{ cm}^{-1}$ in the visible/near-IR):

$$\alpha(h\nu) = A_{\text{abs}} (h\nu - E_g + E_{\text{ph}})^2 + A_{\text{em}} (h\nu - E_g - E_{\text{ph}})^2$$

Consequently, silicon solar cells require wafer thicknesses of $100\text{–}200\ \mu\text{m}$ (often with surface texturing for light trapping) to absorb the solar spectrum efficiently.

![Figure 5.2](./assets/Figure-5.2.png)
> *Figure 5.2: Optical absorption coefficient $\alpha$ versus photon energy $h\nu$ (and wavelength $\lambda$) comparing steep band-edge absorption in direct-gap $\text{GaAs}$ and $\text{InP}$ against gradual phonon-assisted absorption in indirect-gap $\text{Si}$ and $\text{Ge}$.*

### 5.1.4 Photon-induced generation of carriers

Assuming each absorbed photon ($h\nu \ge E_g$) creates one electron-hole pair with internal quantum yield $\eta_i \approx 1$, the local **optical generation rate** $g_{\text{op}}(x)$ ($\text{EHP}\cdot\text{cm}^{-3}\cdot\text{s}^{-1}$) equals the spatial rate of photon flux loss:

$$g_{\text{op}}(x) = \eta_i \frac{1}{h\nu}\left(-\frac{dI(x)}{dx}\right) = \eta_i \frac{\alpha I_0}{h\nu} e^{-\alpha x} = \eta_i \alpha \Phi_0 e^{-\alpha x}$$

where $\Phi_0 = \frac{I_0}{h\nu}$ ($\text{photons}\cdot\text{cm}^{-2}\cdot\text{s}^{-1}$) is the incident photon flux entering the semiconductor surface (after accounting for surface reflection $R$).

---

## 5.2 Luminescence

**Luminescence** is the emission of non-thermal optical radiation (photons) resulting from the radiative recombination of excess electron-hole pairs created by an external excitation source.

### 5.2.1 Photoluminescence

In **photoluminescence (PL)**, excess carriers are generated by illuminating the semiconductor with short-wavelength excitation photons ($h\nu_{\text{exc}} > E_g$). Excited electrons and holes rapidly thermalize to the band edges ($E_c$ and $E_v$) and subsequently recombine, emitting luminescence photons at $h\nu_{\text{em}} \approx E_g$ (or via shallow impurity/exciton levels). PL spectroscopy is a premier non-destructive diagnostic for measuring band-gap energy, alloy composition, defect density, and quantum-well subband energies.

### 5.2.2 Electroluminescence

In **electroluminescence (EL)**, excess electrons and holes are injected electrically—most commonly across a forward-biased $p\text{-}n$ junction or double heterostructure—where their radiative recombination produces light emission. Electroluminescence is the fundamental operating principle of **light-emitting diodes (LEDs)** and **semiconductor laser diodes**.

### 5.2.3 Cathodoluminescence

In **cathodoluminescence (CL)**, a focused high-energy electron beam (typically $5\text{–}30\text{ keV}$ in a scanning electron microscope) bombards the semiconductor, generating thousands of secondary electron-hole pairs per incident electron via impact ionization. Spatial mapping of the emitted light provides nanometer-scale imaging of dislocations, grain boundaries, and local compositional variations.

### 5.2.4 Radiative efficiency

Excess carriers recombine via two competing parallel pathways: **radiative recombination** (emitting a photon, characterized by radiative lifetime $\tau_r$) and **non-radiative recombination** (dissipating energy as lattice phonons/heat, characterized by non-radiative lifetime $\tau_{nr}$). The total effective recombination rate is $\frac{1}{\tau_{\text{eff}}} = \frac{1}{\tau_r} + \frac{1}{\tau_{nr}}$, and the **internal quantum efficiency (IQE)** $\eta_{\text{int}}$ is the fraction of recombinations that produce photons:

$$\eta_{\text{int}} = \frac{1/\tau_r}{1/\tau_r + 1/\tau_{nr}} = \frac{\tau_{nr}}{\tau_r + \tau_{nr}} = \frac{\tau_{\text{eff}}}{\tau_r}$$

In direct-gap semiconductors ($\text{GaAs}, \text{GaN}$), $\tau_r \sim 1\text{–}10\text{ ns} \ll \tau_{nr}$, yielding $\eta_{\text{int}} \to 1$. In indirect-gap $\text{Si}$, $\tau_r \sim 1\text{–}10\text{ ms} \gg \tau_{nr}$ ($\sim 1\ \mu\text{s}$), giving $\eta_{\text{int}} \sim 10^{-4}\text{–}10^{-3}$.

---


![Figure 5.6](./assets/Figure-5.6.png)
> *Figure 5.6: Photoluminescence and electroluminescence radiative recombination transitions across a direct-bandgap semiconductor.*

## 5.3 Carrier Lifetime and Photoconductivity

### 5.3.1 Excess carrier generation

When an external source generates electron-hole pairs uniformly at rate $G_L$ ($\text{cm}^{-3}\cdot\text{s}^{-1}$), electrons and holes are created in equal numbers ($\Delta n = \Delta p$ whenever trapping is negligible), so total carrier concentrations become:

$$n = n_0 + \Delta n, \qquad p = p_0 + \Delta p$$

In the presence of excess carriers, the equilibrium law of mass action no longer holds; instead, $np = (n_0 + \Delta n)(p_0 + \Delta p) > n_i^2$, creating a thermodynamic driving force for net recombination $U = R - G_{\text{th}}$ to restore equilibrium.

```mermaid
flowchart TD
    R["Recombination Mechanisms"] --> RAD["Radiative Band-to-Band"]
    R --> NONRAD["Non-Radiative Recombination"]
    NONRAD --> SRH["Shockley-Read-Hall SRH Deep Traps"]
    NONRAD --> AUG["Auger Three-Carrier Recombination"]
    NONRAD --> SURF["Surface State Recombination"]
```

### 5.3.2 Direct recombination

In **direct (band-to-band radiative) recombination**, a conduction-band electron falls directly into an empty valence-band state, emitting a photon. The total recombination rate is $R = \alpha_r n p$, where $\alpha_r$ ($\text{cm}^3/\text{s}$) is the radiative recombination coefficient. Since thermal generation $G_{\text{th}} = \alpha_r n_0 p_0$ continues unchanged, the **net recombination rate** $U_{\text{dir}}$ is:

$$U_{\text{dir}} = R - G_{\text{th}} = \alpha_r (n p - n_0 p_0) = \alpha_r \big[(n_0 + \Delta n)(p_0 + \Delta p) - n_0 p_0\big]$$

Setting $\Delta n = \Delta p$:

$$U_{\text{dir}} = \alpha_r (n_0 + p_0 + \Delta n)\Delta n$$

### 5.3.3 Indirect (Shockley-Read-Hall) recombination

In indirect-gap semiconductors ($\text{Si}, \text{Ge}$) and real crystals containing trace impurities or defects, recombination proceeds predominantly through **localized energy states ($E_t$) inside the forbidden band gap** acting as stepping stones—a two-step process analyzed by **Shockley, Read, and Hall (SRH)**:

1. **Electron capture:** A conduction-band electron is captured by an empty trap at $E_t$.
2. **Hole capture:** A valence-band hole is captured by the filled trap (equivalently, the trapped electron drops into the valence band), completing the annihilation of one electron-hole pair and releasing lattice phonons.

Evaluating the four capture and emission rates at trap density $N_t$ in steady state yields the **net SRH recombination rate** $U_{\text{SRH}}$:

$$U_{\text{SRH}} = \frac{n p - n_i^2}{\tau_{p0}(n + n_1) + \tau_{n0}(p + p_1)}$$

where $\tau_{n0} = (\sigma_n v_{\text{th}} N_t)^{-1}$ and $\tau_{p0} = (\sigma_p v_{\text{th}} N_t)^{-1}$ are the fundamental electron and hole capture time constants ($\sigma_n, \sigma_p$ are capture cross-sections), and $n_1, p_1$ are auxiliary concentrations evaluated when $E_F = E_t$:

$$n_1 = n_i \exp\left(\frac{E_t - E_i}{k_B T}\right), \qquad p_1 = n_i \exp\left(\frac{E_i - E_t}{k_B T}\right)$$

> [!important] Key Fact
> Because the denominator $\tau_{p0}(n + n_1) + \tau_{n0}(p + p_1)$ is minimized when $n_1$ and $p_1$ are smallest—which occurs when $E_t \approx E_i$—**mid-gap traps are by far the most effective generation-recombination centers**. Gold ($\text{Au}$) in silicon sits almost exactly at mid-gap and is intentionally diffused into fast-switching diodes/thyristors to shorten carrier lifetime, whereas it must be strictly excluded from DRAMs and solar cells.

### 5.3.4 Auger recombination

**Auger recombination** is a three-particle non-radiative process in which an electron and hole recombine and transfer their released band-gap energy $E_g$ directly as kinetic energy to a **third free carrier** (either a second conduction electron in $eeh$ Auger or a second valence hole in $ehh$ Auger), which then thermalizes via phonons:

$$U_{\text{Auger}} = (C_n n + C_p p)(n p - n_i^2)$$

Because $U_{\text{Auger}}$ scales with the **cube** of carrier concentration ($n^2 p$ or $n p^2$), Auger recombination becomes the dominant lifetime-limiting mechanism in **heavily doped emitters/bases** ($N_{\text{dop}} > 10^{18}\text{ cm}^{-3}$) and under **high-level injection** (such as concentrator solar cells, power PIN diodes, and high-brightness LEDs at high current density, causing "LED efficiency droop").

### 5.3.5 Surface recombination

At a semiconductor surface or $\text{Si/SiO}_2$ interface, termination of the periodic crystal lattice creates a continuous distribution of **interface trap states** ($D_{it}$, $\text{cm}^{-2}\cdot\text{eV}^{-1}$). The net recombination flux per unit area at the surface ($U_s$, $\text{cm}^{-2}\cdot\text{s}^{-1}$) is characterized by the **surface recombination velocity** $S$ ($\text{cm/s}$):

$$U_s = S \, \Delta n_s$$

where $\Delta n_s$ is the excess minority carrier concentration at the surface, and $S \approx \sigma v_{\text{th}} N_{st}$ ranges from $< 1\text{ cm/s}$ for well-passivated $\text{Si/SiO}_2$ interfaces up to $\sim 10^5\text{–}10^6\text{ cm/s}$ for bare etched or unpassivated $\text{GaAs}$ surfaces.

### 5.3.6 Excess carrier lifetime

The **excess minority carrier lifetime** $\tau$ is defined as the ratio of excess carrier concentration to the net recombination rate:

$$\tau = \frac{\Delta n}{U}$$

When radiative, SRH, and Auger mechanisms act in parallel, their recombination rates add, so inverse lifetimes add:

$$\frac{1}{\tau_{\text{bulk}}} = \frac{1}{\tau_{\text{rad}}} + \frac{1}{\tau_{\text{SRH}}} + \frac{1}{\tau_{\text{Auger}}}$$

### 5.3.7 Low-level and high-level injection

1. **Low-Level Injection (LLI):** Excess carrier concentration is much smaller than the equilibrium **majority** carrier concentration (e.g., in $p$-type material with $p_0 \gg n_0$: $\Delta n = \Delta p \ll p_0$, though $\Delta n$ may be much larger than the equilibrium *minority* concentration $n_0$).
   * **Direct recombination:** $U_{\text{dir}} = \alpha_r (n_0 + p_0 + \Delta n)\Delta n \approx \alpha_r p_0 \Delta n \implies \tau_n = \frac{1}{\alpha_r p_0}$ (constant).
   * **SRH recombination** (for mid-gap traps with $p_0 \gg n_1, p_1$): $U_{\text{SRH}} \approx \frac{p_0 \Delta n}{\tau_{p0} \Delta n + \tau_{n0} p_0} \approx \frac{\Delta n}{\tau_{n0}} \implies \tau_n = \tau_{n0}$ (constant).
   Thus, under **low-level injection**, excess minority carrier lifetime $\tau_n$ (or $\tau_p$ in $n$-type) is **constant and independent of** $\Delta n$, making the recombination rate strictly linear: $U = \Delta n / \tau_n$.
2. **High-Level Injection (HLI):** Excess carrier concentration exceeds the background doping ($\Delta n = \Delta p \gg n_0 + p_0$).
   * **SRH recombination:** $U_{\text{SRH}} \approx \frac{(\Delta n)^2}{(\tau_{p0} + \tau_{n0})\Delta n} = \frac{\Delta n}{\tau_{n0} + \tau_{p0}}$, so the high-level SRH lifetime increases to $\tau_{\text{HLI}} = \tau_{n0} + \tau_{p0}$.
   * **Direct & Auger recombination:** Lifetimes shorten rapidly ($\tau_{\text{dir}} \approx (\alpha_r \Delta n)^{-1}$, $\tau_{\text{Auger}} \approx [(C_n + C_p)\Delta n^2]^{-1}$).

**Transient Decay of Excess Carriers:**
If a uniform light source generating $G_L$ is switched off at $t = 0$ after reaching steady state $\Delta n(0) = G_L \tau_n$, the rate equation $\frac{d(\Delta n)}{dt} = -\frac{\Delta n}{\tau_n}$ integrates to an exponential decay:

$$\Delta n(t) = \Delta n(0) e^{-t/\tau_n}$$

### 5.3.8 Photoconductive devices

In a **photoconductor** (light-dependent resistor, LDR), uniform illumination generates steady-state excess carriers $\Delta n = \Delta p = G_L \tau$, increasing the electrical conductivity by $\Delta\sigma$:

$$\Delta\sigma = q(\mu_n \Delta n + \mu_p \Delta p) = q G_L \tau (\mu_n + \mu_p)$$

For a photoconductor bar of length $L$, width $W$, and thickness $d$ under bias voltage $V$, the steady-state **photocurrent** $I_{\text{ph}}$ is:

$$I_{\text{ph}} = \Delta\sigma \, \mathcal{E} \, (Wd) = q G_L \tau (\mu_n + \mu_p) \frac{V}{L} (Wd) = \big(q G_L L W d\big)\left[\frac{\tau}{t_{rn}} + \frac{\tau}{t_{rp}}\right]$$

where $t_{rn} = \frac{L^2}{\mu_n V}$ and $t_{rp} = \frac{L^2}{\mu_p V}$ are the electron and hole transit times between contacts. The ratio $G_{\text{ph}} = \frac{\tau}{t_{rn}}\left(1 + \frac{\mu_p}{\mu_n}\right)$ is the **photoconductive gain**: whenever carrier lifetime $\tau$ exceeds transit time $t_{rn}$, a single absorbed photon causes multiple electrons to circulate through the external circuit before recombination occurs.

### 5.3.9 Steady-state carrier generation and quasi-Fermi levels

Under non-equilibrium excitation ($n p > n_i^2$), a single equilibrium Fermi level $E_F$ can no longer describe both electron and hole populations simultaneously. Instead, because carriers thermalize within their own bands ($\sim 10^{-13}\text{ s}$) much faster than they recombine across the band gap ($\sim 10^{-9}\text{–}10^{-3}\text{ s}$), electrons and holes each establish separate internal thermal distributions described by two distinct **quasi-Fermi levels**—$E_{Fn}$ for electrons and $E_{Fp}$ for holes:

$$n = n_i \exp\left(\frac{E_{Fn} - E_i}{k_B T}\right), \qquad p = n_i \exp\left(\frac{E_i - E_{Fp}}{k_B T}\right)$$

Equivalently:

$$E_{Fn} = E_i + k_B T \ln\left(\frac{n}{n_i}\right), \qquad E_{Fp} = E_i - k_B T \ln\left(\frac{p}{n_i}\right)$$

Multiplying $n$ and $p$ reveals how the separation between the quasi-Fermi levels directly measures the departure from thermal equilibrium:

$$n p = n_i^2 \exp\left(\frac{E_{Fn} - E_{Fp}}{k_B T}\right)$$

* In **thermal equilibrium** ($np = n_i^2$): $E_{Fn} = E_{Fp} = E_F$ (the two quasi-Fermi levels collapse into a single flat Fermi level).
* Under **excess carrier injection / illumination** ($np > n_i^2$): $E_{Fn}$ moves upward toward $E_c$ while $E_{Fp}$ moves downward toward $E_v$, so **$E_{Fn} > E_{Fp}$** (notice that the *minority* quasi-Fermi level shifts dramatically from $E_F$, whereas the *majority* quasi-Fermi level barely moves under low-level injection).
* Under **carrier depletion / extraction** ($np < n_i^2$, e.g., reverse-biased junction): **$E_{Fn} < E_{Fp}$**.

![Figure 5.3](./assets/Figure-5.3.png)
> *Figure 5.3: Quasi-Fermi levels $E_{Fn}$ and $E_{Fp}$ under steady-state uniform optical illumination ($np > n_i^2$) in (a) an $n$-type semiconductor and (b) a $p$-type semiconductor, showing a large shift in the minority quasi-Fermi level and minimal shift in the majority quasi-Fermi level.*

---

## 5.4 Diffusion of Carriers

When excess carriers are injected locally (for example, at a $p\text{-}n$ junction boundary or by a focused laser spot), they simultaneously diffuse down their concentration gradients, drift in any local electric field, and recombine.

### 5.4.1 Diffusion processes

Because the diffusion current density $\mathbf{J}_{n,\text{diff}} = q D_n \nabla n$ is proportional to the spatial gradient of total concentration $n = n_0 + \Delta n$, and in a uniformly doped region $\nabla n_0 = 0$, diffusion is driven purely by the **excess carrier gradient** $\nabla(\Delta n)$:

$$\mathbf{J}_{n,\text{diff}} = q D_n \nabla(\Delta n), \qquad \mathbf{J}_{p,\text{diff}} = -q D_p \nabla(\Delta p)$$

### 5.4.2 Diffusion and drift of carriers: built-in fields

When both electrons and holes are injected together in a homogeneous semiconductor with an applied or internal electric field $\boldsymbol{\mathcal{E}}$, the more mobile species (usually electrons, since $D_n > D_p$ and $\mu_n > \mu_p$) initially tends to diffuse ahead of the slower species. The resulting tiny charge separation creates an internal space-charge field (**Dember / ambipolar field**) that retards the faster species and accelerates the slower species so both excess electrons and excess holes move together as a quasi-neutral packet ($\Delta n \approx \Delta p$) governed by **ambipolar transport** (reducing to pure minority-carrier drift and diffusion under low-level injection).

### 5.4.3 Diffusion and recombination: continuity equation

**Derivation of the 1D Continuity Equation:**
Consider an infinitesimal differential slice of cross-sectional area $A$ and thickness $dx$ between $x$ and $x + dx$. Particle conservation requires that the time rate of increase of electrons inside volume $A\,dx$ equals the net flux of electrons entering across the boundaries at $x$ and $x + dx$, plus the generation rate $G_n$, minus the recombination rate $R_n$:

$$\frac{\partial n}{\partial t} (A\,dx) = \left[\frac{J_n(x)}{-q} - \frac{J_n(x + dx)}{-q}\right] A + (G_n - R_n)(A\,dx)$$

Expanding $J_n(x + dx) \approx J_n(x) + \frac{\partial J_n}{\partial x} dx$ and dividing through by $A\,dx$ yields the **electron continuity equation**, and an analogous derivation for holes (charge $+q$) yields the **hole continuity equation**:

$$\frac{\partial n}{\partial t} = \frac{1}{q}\frac{\partial J_n}{\partial x} + G_n - R_n$$

$$\frac{\partial p}{\partial t} = -\frac{1}{q}\frac{\partial J_p}{\partial x} + G_p - R_p$$

> [!warning] Common Pitfall
> Watch the opposite signs in front of $\frac{1}{q}\frac{\partial J}{\partial x}$: $+\frac{1}{q}\frac{\partial J_n}{\partial x}$ for electrons (because electron particle flux is $J_n / (-q)$) and $-\frac{1}{q}\frac{\partial J_p}{\partial x}$ for holes (because hole particle flux is $J_p / (+q)$).

### 5.4.4 Minority carrier diffusion equation

Substitute the 1D drift-diffusion current equations ($J_n = q n \mu_n \mathcal{E} + q D_n \frac{\partial n}{\partial x}$ and $J_p = q p \mu_p \mathcal{E} - q D_p \frac{\partial p}{\partial x}$) into the continuity equations, assuming uniform doping ($\frac{\partial n_0}{\partial x} = 0,\ \frac{\partial p_0}{\partial x} = 0$), constant mobilities/diffusivities, and low-level injection ($R_n - G_{\text{th}} = \frac{\Delta n}{\tau_n}$, $R_p - G_{\text{th}} = \frac{\Delta p}{\tau_p}$):

$$\frac{\partial (\Delta n)}{\partial t} = D_n \frac{\partial^2 (\Delta n)}{\partial x^2} + \mu_n \mathcal{E} \frac{\partial (\Delta n)}{\partial x} + \mu_n n \frac{\partial \mathcal{E}}{\partial x} - \frac{\Delta n}{\tau_n} + g_{\text{op}}$$

$$\frac{\partial (\Delta p)}{\partial t} = D_p \frac{\partial^2 (\Delta p)}{\partial x^2} - \mu_p \mathcal{E} \frac{\partial (\Delta p)}{\partial x} - \mu_p p \frac{\partial \mathcal{E}}{\partial x} - \frac{\Delta p}{\tau_p} + g_{\text{op}}$$

In **quasi-neutral bulk regions where the electric field is negligible ($\mathcal{E} \approx 0$)**, these reduce to the **time-dependent minority carrier diffusion equations**:

$$\frac{\partial (\Delta n)}{\partial t} = D_n \frac{\partial^2 (\Delta n)}{\partial x^2} - \frac{\Delta n}{\tau_n} + g_{\text{op}} \qquad (\text{electrons in } p\text{-type})$$

$$\frac{\partial (\Delta p)}{\partial t} = D_p \frac{\partial^2 (\Delta p)}{\partial x^2} - \frac{\Delta p}{\tau_p} + g_{\text{op}} \qquad (\text{holes in } n\text{-type})$$

### 5.4.5 Diffusion length

In **steady state** ($\frac{\partial}{\partial t} = 0$) inside a field-free region with no optical generation ($g_{\text{op}} = 0$), the minority carrier diffusion equation becomes a second-order homogeneous linear ODE:

$$\frac{d^2 (\Delta n)}{dx^2} - \frac{\Delta n}{L_n^2} = 0, \qquad \frac{d^2 (\Delta p)}{dx^2} - \frac{\Delta p}{L_p^2} = 0$$

where $L_n$ and $L_p$ are the **electron and hole minority carrier diffusion lengths**:

$$L_n = \sqrt{D_n \tau_n}, \qquad L_p = \sqrt{D_p \tau_p}$$

Physically, $L_n$ (or $L_p$) is the **average distance a minority carrier diffuses before recombining**.

### 5.4.6 Steady-state carrier injection

Consider a semi-infinite $n$-type semiconductor ($x \ge 0$) in which steady-state excess holes are continuously injected at $x = 0$ such that $\Delta p(0) = \Delta p_0$, while $\Delta p(\infty) = 0$. The general solution $\Delta p(x) = A e^{-x/L_p} + B e^{+x/L_p}$ requires $B = 0$ (for finiteness as $x \to \infty$) and $A = \Delta p_0$, giving an exponential spatial decay:

$$\Delta p(x) = \Delta p_0 e^{-x/L_p}$$

The resulting steady-state hole diffusion current density decays identically with distance $x$ (converting gradually into majority-electron recombination current so total current remains constant):

$$J_{p,\text{diff}}(x) = -q D_p \frac{d(\Delta p)}{dx} = \frac{q D_p \Delta p_0}{L_p} e^{-x/L_p}$$

*(If the region has finite width $W \ll L_p$ terminating at an ideal ohmic contact where $\Delta p(W) = 0$—such as a narrow BJT base—the hyperbolic solution $\Delta p(x) = \Delta p_0 \frac{\sinh[(W - x)/L_p]}{\sinh(W/L_p)}$ approaches a linear profile $\Delta p(x) \approx \Delta p_0 (1 - x/W)$.)*

![Figure 5.4](./assets/Figure-5.4.png)
> *Figure 5.4: Steady-state excess minority hole profile $\Delta p(x)$ injected at $x = 0$, comparing exponential decay $\Delta p_0 e^{-x/L_p}$ in a long semi-infinite sample ($W \gg L_p$) against a nearly linear profile in a short sample ($W \ll L_p$) with $\Delta p(W) = 0$.*

### 5.4.7 Haynes-Shockley experiment

The **Haynes-Shockley experiment** (1951) directly and independently measures **minority carrier drift mobility $\mu$**, **diffusion coefficient $D$**, and **carrier lifetime $\tau$** in a single apparatus:

1. A constant DC voltage $V_0$ establishes a uniform electric field $\mathcal{E}_0 = V_0 / L$ along a long, lightly doped semiconductor bar (e.g., $n$-type bar with length $L$).
2. At $t = 0$, a narrow pulse of excess minority carriers (holes) is injected at emitter point $x_1$ via a pulsed light flash or forward-biased point contact.
3. As the packet travels downstream to a reverse-biased collector point contact at $x_2 = x_1 + d$, three simultaneous processes shape the pulse:
   * **Drift:** The packet center moves at velocity $v_d = \mu_p \mathcal{E}_0$, arriving at the collector at transit time $t_d = d / v_d$, directly yielding **minority hole mobility**:

   $$\mu_p = \frac{d}{t_d \mathcal{E}_0}$$

   * **Diffusion:** The Gaussian pulse spreads spatially with standard deviation $\sigma_x = \sqrt{2 D_p t_d}$ (temporal width $\Delta t$ at $1/e$ of peak height satisfies $\Delta x = v_d \Delta t = 4\sqrt{D_p t_d}$), directly yielding **diffusivity** $D_p$:

   $$D_p = \frac{(\Delta x)^2}{16 t_d} = \frac{(v_d \Delta t)^2}{16 t_d}$$

   * **Recombination:** The integrated area under the pulse decays as $\exp(-t_d/\tau_p)$, directly yielding **minority lifetime** $\tau_p$ (and verifying the Einstein relation $D_p / \mu_p = k_B T / q$).

![Figure 5.5](./assets/Figure-5.5.png)
> *Figure 5.5: Haynes-Shockley experiment setup and minority-carrier pulse evolution at $t = 0$, $t_1$, and $t_2$, showing downstream drift displacement ($v_d t$), Gaussian diffusive broadening ($\propto \sqrt{D t}$), and exponential area decay ($e^{-t/\tau}$).*

### 5.4.8 Gradients in the quasi-Fermi levels

Combining the quasi-Fermi level definitions $n = n_i \exp\left(\frac{E_{Fn} - E_i}{k_B T}\right)$ and $p = n_i \exp\left(\frac{E_i - E_{Fp}}{k_B T}\right)$ with the drift-diffusion equations yields a remarkably compact and general expression for total carrier current densities.

**Derivation of Current in Terms of Quasi-Fermi Level Gradients:**
Differentiating $n = n_i \exp\left(\frac{E_{Fn} - E_i}{k_B T}\right)$ with respect to $x$:

$$\frac{dn}{dx} = \frac{n}{k_B T}\left(\frac{dE_{Fn}}{dx} - \frac{dE_i}{dx}\right)$$

Recall from Section 3.6.3 that $\frac{dE_i}{dx} = q\mathcal{E}$. Substituting $\frac{dn}{dx}$ and the Einstein relation $D_n = \frac{k_B T}{q}\mu_n$ into $J_n = q n \mu_n \mathcal{E} + q D_n \frac{dn}{dx}$:

$$J_n = q n \mu_n \mathcal{E} + q \left(\frac{k_B T}{q}\mu_n\right) \frac{n}{k_B T}\left(\frac{dE_{Fn}}{dx} - q\mathcal{E}\right) = \mu_n n \frac{dE_{Fn}}{dx}$$

Analogously for holes:

$$J_p = \mu_p p \frac{dE_{Fp}}{dx}$$

In three dimensions:

$$\mathbf{J}_n = \mu_n n \nabla E_{Fn}, \qquad \mathbf{J}_p = \mu_p p \nabla E_{Fp}$$

> [!important] Key Fact
> **Total electron current is proportional to the spatial gradient of the electron quasi-Fermi level ($\nabla E_{Fn}$), and total hole current is proportional to the spatial gradient of the hole quasi-Fermi level ($\nabla E_{Fp}$).** Whenever $\nabla E_{Fn} = 0$, drift and diffusion currents for electrons cancel identically ($J_n = 0$), even if huge electric fields and concentration gradients exist (as inside the depletion region of a forward- or reverse-biased $p\text{-}n$ junction!).

---

## 5.5 Basic Equations of Semiconductor Devices

Every classical semiconductor device—diodes, BJTs, MOSFETs, JFETs, solar cells, and LEDs—is governed self-consistently by a coupled system of **five partial differential equations** solved simultaneously for electrostatic potential $\psi(\mathbf{r}, t)$ and carrier concentrations $n(\mathbf{r}, t),\ p(\mathbf{r}, t)$.

### 5.5.1 Poisson equation

Relates the spatial curvature of electrostatic potential $\psi$ (and electric field $\boldsymbol{\mathcal{E}} = -\nabla\psi$) to the local net space-charge density $\rho_v = q(p - n + N_d^+ - N_a^-)$:

$$\nabla \cdot \boldsymbol{\mathcal{E}} = -\nabla^2 \psi = \frac{\rho_v}{\varepsilon_s} = \frac{q}{\varepsilon_s}\big(p - n + N_d^+ - N_a^-\big)$$

where $\varepsilon_s = \varepsilon_0 \varepsilon_r$ is the semiconductor permittivity.

### 5.5.2 Current density equations

Express electron and hole current densities in terms of drift and diffusion components (or quasi-Fermi level gradients):

$$\mathbf{J}_n = q n \mu_n \boldsymbol{\mathcal{E}} + q D_n \nabla n = \mu_n n \nabla E_{Fn}$$

$$\mathbf{J}_p = q p \mu_p \boldsymbol{\mathcal{E}} - q D_p \nabla p = \mu_p p \nabla E_{Fp}$$

$$\mathbf{J}_{\text{total}} = \mathbf{J}_n + \mathbf{J}_p + \varepsilon_s \frac{\partial \boldsymbol{\mathcal{E}}}{\partial t}$$

*(where $\varepsilon_s \frac{\partial \boldsymbol{\mathcal{E}}}{\partial t}$ is the Maxwell displacement current density under transient/AC operation).*

### 5.5.3 Continuity equations

Enforce conservation of electrons and holes in space and time:

$$\frac{\partial n}{\partial t} = \frac{1}{q}\nabla \cdot \mathbf{J}_n + G_n - R_n$$

$$\frac{\partial p}{\partial t} = -\frac{1}{q}\nabla \cdot \mathbf{J}_p + G_p - R_p$$

where $G_n, G_p$ include external optical/impact-ionization generation and $R_n - G_{\text{th}} = R_p - G_{\text{th}} = U$ encompasses SRH, radiative, and Auger recombination.

### 5.5.4 Boundary conditions and device simulation

Because the coupled drift-diffusion-Poisson system is strongly nonlinear, closed-form analytical solutions exist only under simplifying regional approximations (such as the **depletion approximation** in space-charge regions and **quasi-neutral low-level injection** in bulk regions). Numerical TCAD device simulators solve all five equations self-consistently across a finite-element mesh subject to physical **boundary conditions**:

1. **Ideal Ohmic Contacts:** Infinite surface recombination velocity maintains thermal equilibrium at the contact ($n p = n_i^2$) and local charge neutrality ($\rho_v = 0$), pinning carrier concentrations to their equilibrium values ($n = n_0,\ p = p_0$) and fixing electrostatic potential to $\psi = \psi_{\text{bi}} + V_{\text{applied}}$.
2. **Schottky (Rectifying) Contacts:** Potential is pinned by the metal-semiconductor barrier height $\Phi_{Bn}$, and carrier currents at the interface are governed by thermionic emission velocities.
3. **Semiconductor-Insulator Interfaces (e.g., $\text{Si/SiO}_2$):** Normal electric displacement satisfies Gauss's boundary condition $\varepsilon_{\text{ox}}\mathcal{E}_{\text{ox},\perp} - \varepsilon_s \mathcal{E}_{s,\perp} = Q_{\text{interface}}$, normal carrier current vanishes ($J_{n,\perp} = J_{p,\perp} = 0$, neglecting oxide tunneling), and surface recombination is governed by $U_s = S\,\Delta n_s$.

| Equation | Mathematical Form | Physical Principle Enforced |
| :--- | :--- | :--- |
| **Poisson's Equation** | $\nabla \cdot (\varepsilon_s \nabla\psi) = -q(p - n + N_d^+ - N_a^-)$ | Gauss's law of electrostatics |
| **Electron Current Density** | $\mathbf{J}_n = q n \mu_n \boldsymbol{\mathcal{E}} + q D_n \nabla n$ | Electron drift + Fickian diffusion |
| **Hole Current Density** | $\mathbf{J}_p = q p \mu_p \boldsymbol{\mathcal{E}} - q D_p \nabla p$ | Hole drift + Fickian diffusion |
| **Electron Continuity** | $\frac{\partial n}{\partial t} = \frac{1}{q}\nabla \cdot \mathbf{J}_n + G_n - R_n$ | Conservation of conduction electrons |
| **Hole Continuity** | $\frac{\partial p}{\partial t} = -\frac{1}{q}\nabla \cdot \mathbf{J}_p + G_p - R_p$ | Conservation of valence holes |

---

![Figure 5.7](./assets/Figure-5.7.png)
> *Figure 5.7: Coupled system of fundamental semiconductor device equations: Poisson's equation, electron/hole drift-diffusion equations, and continuity equations.*


[[INDEX|← Syllabus]] | [[04-Carrier-Transport|← Previous]] | [[06-PN-Junctions|Next →]]