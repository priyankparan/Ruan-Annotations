---
subject: "Solid State Electronic Devices"
topic: 4
status: figures-pending
tags:
  - ec
  - solid-state-electronic-devices
---

[[INDEX|← Syllabus]] | [[03-Energy-Bands-and-Charge-Carriers-in-Semiconductors|← Previous]] | [[05-Excess-Carriers-in-Semiconductors|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 4. Carrier Transport

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Carrier Transport))
    Drift Transport
      Drift Velocity and Mobility
      Drift Current Density
      Conductivity and Resistivity
      Phonon and Ionized Impurity Scattering
      Temperature and Doping Dependence
      Matthiessens Rule
      Velocity Saturation and Hot Electrons
      Negative Differential Mobility in GaAs
    Diffusion Transport
      Ficks First Law Diffusion Current
      Diffusion Coefficients Dn and Dp
      Total Drift-Diffusion Current
      Einstein Relation
      Built-In Field in Graded Doping
    Transport Measurements
      Four-Point Probe Resistivity
      Hall Effect and Lorentz Force
      Hall Coefficient Concentration Mobility
      Van der Pauw Method
      Thermoelectric Seebeck Effect
    Quantum Transport Overview
      Ballistic Transport
      Quantum Wells Wires Dots
      Two-Dimensional Electron Gas 2DEG
      Quantum Tunneling Transport
```

---

## 4.1 Drift

Net charge transport in semiconductors occurs via two fundamental mechanisms: **drift**, the directed motion of mobile charge carriers driven by an applied or internal electric field $\boldsymbol{\mathcal{E}}$, and **diffusion**, the net migration of carriers down a spatial concentration gradient.

### 4.1.1 Drift velocity and mobility

In thermal equilibrium with zero electric field ($\boldsymbol{\mathcal{E}} = \mathbf{0}$), electrons in the conduction band and holes in the valence band move randomly at high thermal velocities ($v_{\text{th}} = \sqrt{3 k_B T / m^*} \sim 10^7\text{ cm/s}$ at $300\text{ K}$), colliding frequently with vibrating lattice atoms (phonons) and ionized impurities. Because every random scattering event randomizes direction, the time-averaged net displacement is zero.

When a weak-to-moderate electric field $\boldsymbol{\mathcal{E}}$ is applied:
* Holes (charge $+q$) accelerate in the direction of $\boldsymbol{\mathcal{E}}$ between collisions.
* Electrons (charge $-q$) accelerate opposite to $\boldsymbol{\mathcal{E}}$ between collisions.

**Derivation of Carrier Mobility ($\mu$):**
Let $\tau_{cp}$ denote the **mean free time** (average time between scattering collisions) for holes of conductivity effective mass $m_{ch}^*$. Immediately after a collision, a hole's average directed velocity is zero. Under constant force $\mathbf{F} = +q\boldsymbol{\mathcal{E}}$, the hole gains a directed velocity $\mathbf{v}(t) = \frac{q\boldsymbol{\mathcal{E}}}{m_{ch}^*} t$ prior to its next collision. Averaging over the exponential distribution of free-flight times yields the steady-state **hole drift velocity** $\mathbf{v}_{dp}$ and, analogously, the **electron drift velocity** $\mathbf{v}_{dn}$:

$$\mathbf{v}_{dp} = \left(\frac{q\tau_{cp}}{m_{ch}^*}\right)\boldsymbol{\mathcal{E}} = \mu_p \boldsymbol{\mathcal{E}}, \qquad \mathbf{v}_{dn} = -\left(\frac{q\tau_{cn}}{m_{ce}^*}\right)\boldsymbol{\mathcal{E}} = -\mu_n \boldsymbol{\mathcal{E}}$$

The proportionality constants $\mu_n$ and $\mu_p$ (typically expressed in $\text{cm}^2/\text{V}\cdot\text{s}$) are the **electron mobility** and **hole mobility**:

$$\mu_n = \frac{q\tau_{cn}}{m_{ce}^*}, \qquad \mu_p = \frac{q\tau_{cp}}{m_{ch}^*}$$

Mobility measures how rapidly a carrier drifts per unit applied electric field ($\mu = |\mathbf{v}_d|/|\boldsymbol{\mathcal{E}}|$) and is inversely proportional to conductivity effective mass $m^*$ and directly proportional to mean scattering time $\tau_c$.

### 4.1.2 Drift current density

Consider a semiconductor bar of cross-sectional area $A$ containing electron concentration $n$ ($\text{cm}^{-3}$) and hole concentration $p$ ($\text{cm}^{-3}$). In time $\Delta t$, all holes within distance $v_{dp}\Delta t$ cross plane $A$, transporting total positive charge $\Delta Q_p = (+q)(p A v_{dp} \Delta t)$, while electrons moving at $-v_{dn}$ in the opposite direction transport negative charge $\Delta Q_n = (-q)(n A v_{dn} \Delta t)$ opposite to $\boldsymbol{\mathcal{E}}$—which constitutes conventional positive current in the **same** direction as $\boldsymbol{\mathcal{E}}$:

$$\mathbf{J}_{n,\text{drift}} = (-q) n \mathbf{v}_{dn} = (-q) n (-\mu_n \boldsymbol{\mathcal{E}}) = q n \mu_n \boldsymbol{\mathcal{E}}$$

$$\mathbf{J}_{p,\text{drift}} = (+q) p \mathbf{v}_{dp} = (+q) p (\mu_p \boldsymbol{\mathcal{E}}) = q p \mu_p \boldsymbol{\mathcal{E}}$$

Summing both components gives the total **drift current density** $\mathbf{J}_{\text{drift}}$ ($\text{A/cm}^2$):

$$\mathbf{J}_{\text{drift}} = \mathbf{J}_{n,\text{drift}} + \mathbf{J}_{p,\text{drift}} = q(n\mu_n + p\mu_p)\boldsymbol{\mathcal{E}}$$

### 4.1.3 Conductivity and resistivity

Comparing $\mathbf{J}_{\text{drift}} = q(n\mu_n + p\mu_p)\boldsymbol{\mathcal{E}}$ with the microscopic form of **Ohm's law**, $\mathbf{J} = \sigma \boldsymbol{\mathcal{E}}$, identifies the electrical **conductivity** $\sigma$ ($\Omega^{-1}\cdot\text{cm}^{-1}$ or $\text{S/cm}$) and **resistivity** $\rho$ ($\Omega\cdot\text{cm}$):

$$\sigma = q(n\mu_n + p\mu_p), \qquad \rho = \frac{1}{\sigma} = \frac{1}{q(n\mu_n + p\mu_p)}$$

* **Extrinsic $n$-type ($n \approx N_d \gg p$):** $\sigma \approx q \mu_n N_d$, $\rho \approx \frac{1}{q \mu_n N_d}$.
* **Extrinsic $p$-type ($p \approx N_a \gg n$):** $\sigma \approx q \mu_p N_a$, $\rho \approx \frac{1}{q \mu_p N_a}$.
* **Intrinsic ($n = p = n_i$):** $\sigma_i = q n_i (\mu_n + \mu_p)$. *(Note that minimum conductivity occurs slightly on the $p$-type side at $p = n_i\sqrt{\mu_n/\mu_p}$, $n = n_i\sqrt{\mu_p/\mu_n}$ because $\mu_n > \mu_p$.)*

### 4.1.4 Scattering: lattice and ionized impurity

In bulk semiconductors, two dominant scattering mechanisms limit the mean free time $\tau_c$ and hence mobility $\mu$:

1. **Lattice (Acoustic Phonon) Scattering:** Thermal vibrations displace host atoms from their ideal periodic lattice positions, creating local deformation potentials that scatter carriers. Higher temperature increases phonon amplitude and collision frequency, shortening $\tau_{c,\text{lattice}}$. Theoretical analysis shows:

$$\mu_L \propto T^{-3/2}$$

2. **Ionized Impurity Scattering:** Fixed positively charged donors ($N_d^+$) and negatively charged acceptors ($N_a^-$) exert Coulombic deflections on passing electrons and holes. Increasing total ionized impurity concentration $N_I = N_d^+ + N_a^-$ increases scattering frequency. Conversely, raising temperature $T$ increases the carriers' thermal speed $v_{\text{th}} \propto T^{1/2}$, allowing them to pass ionized cores faster with smaller deflection angles (Rutherford scattering):

$$\mu_I \propto \frac{T^{3/2}}{N_I}$$

### 4.1.5 Mobility versus temperature and doping

* **Temperature Dependence:** At cryogenic temperatures ($T \lesssim 100\text{ K}$), slow-moving carriers are strongly deflected by ionized impurities, so $\mu(T)$ rises with temperature ($\propto T^{+3/2}$). At room temperature and above ($T \gtrsim 250\text{ K}$), phonon scattering dominates in lightly/moderately doped crystals, so $\mu(T)$ decreases with temperature ($\propto T^{-3/2}$ to $T^{-2.4}$ experimentally in $\text{Si}$).
* **Doping Dependence:** At fixed $T = 300\text{ K}$, mobility remains nearly constant at its pure-lattice limit for low doping ($N_I \lesssim 10^{15}\text{ cm}^{-3}$ in $\text{Si}$), then decreases monotonically for $N_I > 10^{16}\text{ cm}^{-3}$ as Coulomb scattering grows. Because compensation adds both $N_d^+$ and $N_a^-$ to $N_I = N_d^+ + N_a^-$, compensated semiconductors always exhibit lower mobility than uncompensated material of the same net carrier concentration $|N_d - N_a|$.

![Figure 4.1](./assets/Figure-4.1.png)
> *Figure 4.1: Carrier mobility in silicon: (a) electron and hole mobilities $\mu_n, \mu_p$ versus total impurity concentration $N_I$ at $300\text{ K}$, and (b) mobility $\mu$ versus temperature $T$ illustrating ionized-impurity scattering ($\propto T^{3/2}$) at low $T$ and phonon scattering ($\propto T^{-3/2}$) at high $T$.*

### 4.1.6 Matthiessen's rule

When independent scattering mechanisms act simultaneously, total scattering probability per unit time ($1/\tau_c$) equals the sum of individual scattering rates:

$$\frac{1}{\tau_c} = \frac{1}{\tau_{c,\text{lattice}}} + \frac{1}{\tau_{c,\text{impurity}}} + \frac{1}{\tau_{c,\text{other}}}$$

Since $\mu = q\tau_c / m^*$, inverse mobilities add directly according to **Matthiessen's rule**:

$$\frac{1}{\mu} = \frac{1}{\mu_L} + \frac{1}{\mu_I} + \frac{1}{\mu_{\text{other}}}$$

### 4.1.7 Velocity saturation

The linear drift relation $v_d = \mu \mathcal{E}$ holds only at low electric fields ($\mathcal{E} \lesssim 10^3\text{ V/cm}$ in $\text{Si}$), where the energy gained between collisions is much smaller than $k_B T$.

At high electric fields ($\mathcal{E} \gtrsim 10^4\text{ V/cm}$), carriers acquire sufficient kinetic energy between collisions to emit high-energy **optical phonons** ($\hbar\omega_{\text{op}} \approx 63\text{ meV}$ in $\text{Si}$). Once optical-phonon emission sets in, any additional energy supplied by the electric field goes immediately into emitting more optical phonons rather than increasing average forward velocity. Consequently, drift velocity approaches a constant **saturation velocity** $v_{\text{sat}}$ ($\approx 1.0 \times 10^7\text{ cm/s}$ for electrons and $\approx 8 \times 10^6\text{ cm/s}$ for holes in $\text{Si}$ at $300\text{ K}$), modeled empirically by the **Caughey-Thomas relation**:

$$v_d(\mathcal{E}) = \frac{\mu_0 \mathcal{E}}{\left[1 + \left(\dfrac{\mu_0 \mathcal{E}}{v_{\text{sat}}}\right)^\beta\right]^{1/\beta}}$$

where $\mu_0$ is the low-field mobility and $\beta \approx 1\text{–}2$.

### 4.1.8 High-field transport and hot electrons

When carriers are accelerated by strong electric fields (such as inside short-channel MOSFET pinch-off regions or reverse-biased depletion layers) faster than phonons can dissipate their kinetic energy, their average kinetic energy exceeds $\frac{3}{2}k_B T_L$ of the host crystal lattice. Such carriers are termed **hot carriers** (characterized by an effective carrier temperature $T_e > T_L$). Hot carriers can surmount the $\text{Si/SiO}_2$ barrier ($\sim 3.1\text{ eV}$), becoming trapped in the gate oxide and causing threshold voltage drift, or initiate impact ionization (avalanche multiplication).

### 4.1.9 Negative differential mobility in GaAs

Unlike $\text{Si}$ and $\text{Ge}$—whose drift velocity increases monotonically to $v_{\text{sat}}$—direct-gap III–V semiconductors such as $\text{GaAs}$ and $\text{InP}$ exhibit **negative differential mobility (NDM)** ($\frac{dv_d}{d\mathcal{E}} < 0$) above a threshold field $\mathcal{E}_{\text{th}} \approx 3.2\text{ kV/cm}$:

1. **Low-Field Regime ($\mathcal{E} < 3.2\text{ kV/cm}$):** Electrons reside in the central $\Gamma$-valley where effective mass is very small ($m_\Gamma^* = 0.067 m_0$) and mobility is very high ($\mu_\Gamma \approx 8500\text{ cm}^2/\text{V}\cdot\text{s}$), rapidly accelerating to a peak velocity $v_{\text{peak}} \approx 2.1 \times 10^7\text{ cm/s}$.
2. **Intervalley Transfer ($\mathcal{E} > 3.2\text{ kV/cm}$):** Hot electrons gain enough energy ($\Delta E_{\Gamma L} = 0.29\text{ eV}$) to scatter into the upper satellite $L$-valleys, where the effective mass is nearly $20\times$ heavier ($m_L^* \approx 1.2 m_0$) and mobility is much lower ($\mu_L \approx 150\text{ cm}^2/\text{V}\cdot\text{s}$).
3. **Negative Differential Resistance:** As more electrons transfer from the high-mobility $\Gamma$-valley to the low-mobility $L$-valleys with increasing $\mathcal{E}$, average drift velocity *drops* from $v_{\text{peak}}$ down toward $v_{\text{sat}} \approx 1.0 \times 10^7\text{ cm/s}$. This **Ridley-Watkins-Hilsum (transferred-electron) mechanism** underlies **Gunn diodes** used in microwave and millimeter-wave oscillators.

![Figure 4.2](./assets/Figure-4.2.png)
> *Figure 4.2: Steady-state electron drift velocity $v_d$ versus electric field $\mathcal{E}$ in $\text{Si}$ (monotonic velocity saturation at $v_{\text{sat}}$) and $\text{GaAs}$ (velocity overshoot to $v_{\text{peak}}$ followed by negative differential mobility due to $\Gamma \to L$ intervalley transfer).*

---

## 4.2 Diffusion

Whenever carriers are injected non-uniformly (e.g., across a forward-biased PN junction or under localized illumination), random thermal motion causes carriers to spread naturally from regions of high concentration to regions of low concentration.

### 4.2.1 Diffusion current

**Derivation of Fick's First Law for Carriers:**
Consider a 1D spatial concentration profile $n(x)$ of electrons with thermal velocity $v_{\text{th}}$ and mean free path $\ell = v_{\text{th}} \tau_c$. Across an imaginary plane at $x = 0$, electrons arrive from the left ($x = -\ell$) moving right at rate $\frac{1}{2} n(-\ell) v_{\text{th}}$, and from the right ($x = +\ell$) moving left at rate $\frac{1}{2} n(+\ell) v_{\text{th}}$. Expanding $n(\pm \ell) \approx n(0) \pm \ell \frac{dn}{dx}$ gives the net particle flux $F_n$ ($\text{cm}^{-2}\cdot\text{s}^{-1}$):

$$F_n = \frac{1}{2} v_{\text{th}} \big[n(-\ell) - n(+\ell)\big] = -v_{\text{th}}\ell \frac{dn}{dx} = -D_n \frac{dn}{dx}$$

where $D_n = v_{\text{th}} \ell$ is the electron diffusion coefficient. Multiplying particle flux $F_n$ by electron charge $(-q)$ yields the **electron diffusion current density** $J_{n,\text{diff}}$, and multiplying hole flux $F_p = -D_p \frac{dp}{dx}$ by hole charge $(+q)$ yields the **hole diffusion current density** $J_{p,\text{diff}}$:

$$J_{n,\text{diff}} = (-q)\left(-D_n \frac{dn}{dx}\right) = +q D_n \frac{dn}{dx}, \qquad J_{p,\text{diff}} = (+q)\left(-D_p \frac{dp}{dx}\right) = -q D_p \frac{dp}{dx}$$

In three dimensions:

$$\mathbf{J}_{n,\text{diff}} = q D_n \nabla n, \qquad \mathbf{J}_{p,\text{diff}} = -q D_p \nabla p$$

> [!important] Key Fact
> Notice the opposite signs in front of the gradients: when $\frac{dn}{dx} > 0$, electrons diffuse to the left ($-x$), producing conventional positive current to the right ($+J_{n,\text{diff}}$). When $\frac{dp}{dx} > 0$, holes diffuse to the left ($-x$), producing conventional negative current ($-J_{p,\text{diff}}$).

### 4.2.2 Diffusion coefficient

The **diffusion coefficients (diffusivities)** $D_n$ and $D_p$ ($\text{cm}^2/\text{s}$) quantify how rapidly carriers spread down a concentration gradient. At $T = 300\text{ K}$ in lightly doped $\text{Si}$, $D_n \approx 36\text{ cm}^2/\text{s}$ and $D_p \approx 12\text{ cm}^2/\text{s}$.

### 4.2.3 Total current density

Combining drift and diffusion components gives the foundational **drift-diffusion current density equations** of semiconductor device physics:

$$\mathbf{J}_n = q n \mu_n \boldsymbol{\mathcal{E}} + q D_n \nabla n$$

$$\mathbf{J}_p = q p \mu_p \boldsymbol{\mathcal{E}} - q D_p \nabla p$$

$$\mathbf{J}_{\text{total}} = \mathbf{J}_n + \mathbf{J}_p$$

### 4.2.4 Einstein relation

Because both drift mobility $\mu$ and diffusion coefficient $D$ originate from the same random thermal motion and lattice scattering events, they are strictly proportional to one another.

**Derivation of the Einstein Relation:**
Consider a non-uniformly doped $n$-type semiconductor in **thermal equilibrium** ($\mathbf{J}_n = \mathbf{0}$ everywhere). Setting the 1D total electron current density to zero:

$$J_n(x) = q n_0(x) \mu_n \mathcal{E}_{\text{bi}}(x) + q D_n \frac{dn_0(x)}{dx} = 0$$

From Section 3.6.4, the built-in electric field in thermal equilibrium is $\mathcal{E}_{\text{bi}}(x) = -\frac{k_B T}{q}\frac{1}{n_0(x)}\frac{dn_0(x)}{dx}$. Substituting $\mathcal{E}_{\text{bi}}(x)$ into the zero-current condition gives:

$$q n_0(x) \mu_n \left(-\frac{k_B T}{q}\frac{1}{n_0(x)}\frac{dn_0(x)}{dx}\right) + q D_n \frac{dn_0(x)}{dx} = 0 \implies \left(-\mu_n \frac{k_B T}{q} + D_n\right) q \frac{dn_0(x)}{dx} = 0$$

Since $\frac{dn_0}{dx} \ne 0$, the bracketed term must vanish identically, yielding the **Einstein relation**:

$$\frac{D_n}{\mu_n} = \frac{D_p}{\mu_p} = \frac{k_B T}{q} = V_T$$

At $T = 300\text{ K}$, $V_T = \frac{k_B T}{q} \approx 0.02585\text{ V}$ ($25.9\text{ mV}$). *(Although derived at equilibrium, the Einstein relation holds accurately under non-equilibrium low-to-moderate injection as long as the carrier distribution remains non-degenerate.)*

### 4.2.5 Built-in field in graded semiconductors

Equivalently, applying $J_n = 0$ (or $J_p = 0$) directly via the Einstein relation recovers the **built-in electric field** induced by a spatial doping gradient $N_d(x)$ or $N_a(x)$:

$$\mathcal{E}_{\text{bi}}(x) = -\frac{D_n}{\mu_n}\frac{1}{n_0(x)}\frac{dn_0(x)}{dx} = -\frac{k_B T}{q}\frac{1}{N_d(x)}\frac{dN_d(x)}{dx} \qquad (n\text{-type})$$

$$\mathcal{E}_{\text{bi}}(x) = +\frac{D_p}{\mu_p}\frac{1}{p_0(x)}\frac{dp_0(x)}{dx} = +\frac{k_B T}{q}\frac{1}{N_a(x)}\frac{dN_a(x)}{dx} \qquad (p\text{-type})$$

![Figure 4.3](./assets/Figure-4.3.png)
> *Figure 4.3: Carrier transport vectors under (a) applied electric field $\boldsymbol{\mathcal{E}}$ (drift of electrons and holes), (b) spatial concentration gradients $\nabla n, \nabla p$ (diffusion), and (c) equilibrium balance of drift and diffusion currents in a graded $n$-type semiconductor.*

---


![Figure 4.7](./assets/Figure-4.7.png)
> *Figure 4.7: Particle-level intuition of Drift (carriers accelerated by $\\vec{\\mathcal{E}}$ with random lattice collisions) versus Diffusion (carriers spreading from high to low concentration).*

## 4.3 Measurements of Transport Properties

### 4.3.1 Four-point probe resistivity measurement

Measuring semiconductor resistivity with two contacts introduces contact resistance $R_c$ and spreading resistance errors. The **collinear four-point probe** eliminates contact resistance by separating current injection from voltage sensing:

1. Four sharp metal needles spaced equally by distance $s$ contact the semiconductor wafer surface.
2. A known DC current $I$ is passed between the **outer two probes** ($1$ and $4$).
3. A high-impedance voltmeter measures the potential difference $V$ between the **inner two probes** ($2$ and $3$), drawing negligible current so contact resistance at probes $2$ and $3$ causes zero voltage drop.

* **Bulk Semi-Infinite Sample (thickness $t \gg s$):** Integrating the radial potential $\psi(r) = \frac{I\rho}{2\pi r}$ around probes $1$ and $4$ gives $V = \frac{I\rho}{2\pi s}$, so:

$$\rho = 2\pi s \frac{V}{I}$$

* **Thin Wafer / Diffused Layer (thickness $t \ll s$):** Current spreads radially in 2D cylinders ($\psi(r) = -\frac{I\rho}{2\pi t}\ln r$), yielding $V = \frac{I\rho}{\pi t}\ln 2$:

$$\rho = \frac{\pi t}{\ln 2}\frac{V}{I} \approx 4.532 \, t \, \frac{V}{I} \qquad \Longrightarrow \qquad R_s = \frac{\rho}{t} = 4.532 \frac{V}{I}\quad (\Omega/\square)$$

where $R_s = \rho/t$ is the **sheet resistance** (expressed in ohms per square, $\Omega/\square$).

![Figure 4.4](./assets/Figure-4.4.png)
> *Figure 4.4: Collinear four-point probe configuration showing outer current-forcing probes ($I$) and inner high-impedance voltage-sensing probes ($V$) on a semiconductor wafer of thickness $t$.*

### 4.3.2 Hall effect

While resistivity $\rho = [q(n\mu_n + p\mu_p)]^{-1}$ measures the *product* of carrier concentration and mobility, the **Hall effect** (discovered by Edwin Hall in 1879) separates them, directly identifying **conductivity type ($n$ vs. $p$)**, **majority carrier concentration**, and **Hall mobility**.

Consider a rectangular semiconductor bar of width $W$ (along $y$) and thickness $t$ (along $z$) carrying current $I_x$ along $+x$ in a perpendicular magnetic field $B_z$ along $+z$:
* **In $p$-type material:** Holes move along $+x$ with drift velocity $v_{dx} = J_x / (qp)$. The magnetic **Lorentz force** $\mathbf{F}_m = q(\mathbf{v}_d \times \mathbf{B}) = q v_{dx} B_z (\hat{\mathbf{x}} \times \hat{\mathbf{z}}) = -q v_{dx} B_z \hat{\mathbf{y}}$ deflects holes toward the bottom face ($y = 0$).
* **In $n$-type material:** Electrons move along $-x$ with $v_{dx} = -J_x / (qn)$. The Lorentz force $\mathbf{F}_m = (-q)(-v_{dx}\hat{\mathbf{x}} \times B_z\hat{\mathbf{z}}) = -q |v_{dx}| B_z \hat{\mathbf{y}}$ **also deflects electrons toward the bottom face ($y = 0$)**!

Because opposite charge signs accumulate at $y = 0$ for $p$-type ($+$) versus $n$-type ($-$), a transverse **Hall electric field** $\mathcal{E}_y$ and **Hall voltage** $V_H = \int_0^W \mathcal{E}_y \, dy = \mathcal{E}_y W$ develop across the width of the bar with **opposite polarities** for $p$-type and $n$-type semiconductors.

![Figure 4.5](./assets/Figure-4.5.png)
> *Figure 4.5: Hall effect geometry in a rectangular bar showing current $I_x$, perpendicular magnetic field $B_z$, Lorentz deflection force $\mathbf{F}_m$, and the resulting transverse Hall voltage $V_H$ polarity for (a) $p$-type and (b) $n$-type semiconductors.*

### 4.3.3 Hall coefficient, carrier concentration, and mobility

In steady state, the transverse electrostatic force $q\mathcal{E}_y$ balances the magnetic Lorentz force so no net transverse current flows ($J_y = 0$):

* **For $p$-type ($p \gg n$):** $q\mathcal{E}_y - q v_{dx} B_z = 0 \implies \mathcal{E}_y = v_{dx} B_z = \frac{J_x B_z}{q p}$.
* **For $n$-type ($n \gg p$):** $-q\mathcal{E}_y - q |v_{dx}| B_z = 0 \implies \mathcal{E}_y = -|v_{dx}| B_z = -\frac{J_x B_z}{q n}$.

Defining the **Hall coefficient** $R_H = \frac{\mathcal{E}_y}{J_x B_z} = \frac{V_H t}{I_x B_z}$ ($\text{cm}^3/\text{C}$):

$$R_H = +\frac{r_H}{q p} \quad (p\text{-type}), \qquad R_H = -\frac{r_H}{q n} \quad (n\text{-type})$$

where the **Hall scattering factor** $r_H = \langle \tau_c^2 \rangle / \langle \tau_c \rangle^2 \approx 1.0\text{–}1.18$ accounts for the energy distribution of scattering times (commonly taken as $r_H \approx 1$).

1. **Majority Carrier Concentration:**

$$p = \frac{r_H}{q R_H} = \frac{r_H I_x B_z}{q t V_H} \quad (R_H > 0), \qquad n = -\frac{r_H}{q R_H} = -\frac{r_H I_x B_z}{q t V_H} \quad (R_H < 0)$$

2. **Hall Mobility ($\mu_H$):** Combining $R_H$ with measured resistivity $\rho = (q p \mu_p)^{-1}$ or $(q n \mu_n)^{-1}$ gives:

$$\mu_{Hp} = \frac{R_H}{\rho} = r_H \mu_p, \qquad \mu_{Hn} = \frac{|R_H|}{\rho} = r_H \mu_n$$

*(When both electrons and holes contribute significantly, $R_H = \frac{r_H (p\mu_p^2 - n\mu_n^2)}{q(p\mu_p + n\mu_n)^2}$, which vanishes when $p/n = (\mu_n/\mu_p)^2$.)*

### 4.3.4 Van der Pauw method

The **Van der Pauw method** extends resistivity and Hall measurements to **arbitrarily shaped, flat, singly connected samples** (such as cloverleaf patterns or square wafer dies) of uniform thickness $t$ with four small ohmic contacts $A, B, C, D$ placed along the sample perimeter:

1. **Sheet Resistance:** Define $R_{AB,CD} = V_{CD} / I_{AB}$ and $R_{BC,DA} = V_{DA} / I_{BC}$. Conformal mapping proves that the sheet resistance $R_s = \rho/t$ satisfies the exact **Van der Pauw equation**:

$$\exp\left(-\frac{\pi R_{AB,CD}}{R_s}\right) + \exp\left(-\frac{\pi R_{BC,DA}}{R_s}\right) = 1$$

2. **Hall Coefficient:** Passing current $I_{AC}$ diagonally across opposite contacts while applying perpendicular magnetic field $B_z$ yields a change $\Delta V_{BD}$ across the remaining diagonal, giving $R_H = \frac{t \, \Delta V_{BD}}{I_{AC} B_z}$.

### 4.3.5 Thermoelectric effect (overview)

When a temperature gradient $\nabla T$ is applied across a semiconductor bar, majority carriers at the hot end possess higher thermal kinetic energy and diffuse toward the cold end, building up an internal electrostatic field $\boldsymbol{\mathcal{E}}$ that opposes further diffusion. In open circuit, the resulting **Seebeck voltage** $\Delta V$ is proportional to the temperature difference $\Delta T$:

$$S = \frac{\Delta V}{\Delta T}$$

where $S$ is the **Seebeck coefficient (thermopower)**. Because holes diffuse to the cold end in $p$-type material (making the cold end positive, $S > 0$) whereas electrons diffuse to the cold end in $n$-type material (making the cold end negative, $S < 0$), the hot-point probe test provides a rapid diagnostic of $n$- vs. $p$-type conductivity.

---

## 4.4 Quantum Transport (Overview)

As transistor channel lengths scale below $\sim 10\text{–}20\text{ nm}$ and heterostructures confine carriers to atomic dimensions, semiclassical drift-diffusion breaks down and **quantum transport** governs device operation.

### 4.4.1 Ballistic transport

When the active device length $L$ becomes shorter than the carrier **mean free path** $\lambda_{\text{mfp}} = v_{\text{th}} \tau_c$ (typically $5\text{–}20\text{ nm}$ in $\text{Si}$ and $> 100\text{ nm}$ in $\text{GaAs}$ / 2DEGs at $300\text{ K}$), carriers traverse the channel from source to drain **without undergoing any scattering collisions**. In this **ballistic regime**, carrier velocity is no longer limited by mobility $\mu$ or $v_{\text{sat}}$, and conductance is quantized in integer multiples of the **conductance quantum** $G_0 = \frac{2q^2}{h} \approx 77.5\ \mu\text{S}$ ($R_0 \approx 12.9\text{ k}\Omega$ per spin-degenerate mode).

### 4.4.2 Quantum wells, wires, and dots

Confining carriers within structures whose dimensions are comparable to the electron de Broglie wavelength ($\lambda \sim 5\text{–}20\text{ nm}$) quantizes energy along the confined axes and alters the density of states $g(E)$:

| Structure | Confined Dimensions | Free Dimensions | Quantized Subband Energy | Density of States $g(E)$ Scaling |
| :--- | :--- | :--- | :--- | :--- |
| **Bulk Semiconductor (3D)** | $0$ | $3$ ($x, y, z$) | Continuous $E(\mathbf{k})$ | $g_{3\text{D}}(E) \propto \sqrt{E - E_c}$ |
| **Quantum Well (2D)** | $1$ ($z$) | $2$ ($x, y$) | $E_n + \frac{\hbar^2(k_x^2 + k_y^2)}{2m^*}$ | $g_{2\text{D}}(E) = \frac{m^*}{\pi\hbar^2}\sum_n \Theta(E - E_n)$ (staircase) |
| **Quantum Wire (1D)** | $2$ ($y, z$) | $1$ ($x$) | $E_{n,m} + \frac{\hbar^2 k_x^2}{2m^*}$ | $g_{1\text{D}}(E) \propto \sum_{n,m} (E - E_{n,m})^{-1/2}$ |
| **Quantum Dot (0D)** | $3$ ($x, y, z$) | $0$ | Discrete $E_{n,m,l}$ | $g_{0\text{D}}(E) = 2\sum \delta(E - E_{n,m,l})$ (atomic-like spikes) |

### 4.4.3 Two-dimensional electron gas

At a modulation-doped heterojunction (such as $\text{AlGaAs/GaAs}$ or $\text{AlGaN/GaN}$) or inside a strongly inverted MOSFET channel, band bending forms a narrow triangular potential well at the interface. Electrons are confined to discrete quantized energy subbands perpendicular to the interface while moving freely parallel to it, forming a **two-dimensional electron gas (2DEG)**. Because ionized donor impurities are spatially separated from the 2DEG channel in modulation-doped heterostructures, ionized-impurity scattering is virtually eliminated, yielding ultra-high electron mobilities ($\mu_n > 2000\text{ cm}^2/\text{V}\cdot\text{s}$ in $\text{GaN}$ at $300\text{ K}$ and $> 10^6\text{ cm}^2/\text{V}\cdot\text{s}$ in $\text{GaAs}$ at cryogenic temperatures).

### 4.4.4 Tunneling transport

In ultra-thin barriers—such as gate oxides below $2\text{ nm}$, heavily doped Esaki tunnel diodes, resonant tunneling diodes (RTDs), and Tunnel FETs (TFETs)—charge transport occurs via direct quantum-mechanical tunneling through classically forbidden potential barriers rather than thermionic emission over them, exhibiting weak temperature dependence and exponential sensitivity to barrier thickness and electric field.

![Figure 4.6](./assets/Figure-4.6.png)
> *Figure 4.6: Comparison of density of states $g(E)$ versus energy $E$ across (a) 3D bulk ($\propto E^{1/2}$), (b) 2D quantum well (step-function staircase), (c) 1D quantum wire ($\propto E^{-1/2}$ singularities), and (d) 0D quantum dot (discrete $\delta$-function peaks).*

---

[[INDEX|← Syllabus]] | [[03-Energy-Bands-and-Charge-Carriers-in-Semiconductors|← Previous]] | [[05-Excess-Carriers-in-Semiconductors|Next →]]