---
subject: "Electromagnetics and Antenna Theory"
topic: 5
status: figures-pending
tags:
  - ec
  - electromagnetics
---

[[INDEX|← Syllabus]] | [[04-Electrostatic-Fields|← Previous]] | [[06-Electrostatic-Boundary-Value-Problems|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 5. Electric Fields in Material Space

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Electric Fields in Material Space))
    Properties and Currents
      Conductors Semiconductors Dielectrics
      Convection and Conduction Currents
      Ohms Law Continuity and Relaxation Time
    Conductors in Electrostatics
      Electrostatic Equilibrium Properties
      Resistance and Joules Law
    Polarization in Dielectrics
      Polarization Vector P and Bound Charges
      Susceptibility Permittivity and LIH Media
    Boundary Conditions
      Dielectric-Dielectric Interface
      Conductor-Dielectric and Free Space
      Refraction of Electric Flux Lines
    Capacitance and Electrostatic Forces
      Parallel-Plate Coaxial Spherical Two-Wire
      Multi-Dielectric and Stored Energy
      Electrostatic Forces and Virtual Work
```

---

## 5.1 Properties of Materials

When an external electric field interacts with matter rather than vacuum, mobile charge carriers may drift across the material or bound atomic charges may shift slightly to form microscopic dipoles. Broadly, electromagnetic materials are classified by their electrical conductivity $\sigma$ and atomic band structure into **conductors**, **semiconductors**, and **dielectrics (insulators)**.

### 5.1.1 Conductors, semiconductors, dielectrics

1. **Conductors (Metals):**
   * Contain a vast sea of **free conduction electrons** ($n \sim 10^{28}\ \text{m}^{-3}$) in an overlapping or partially filled conduction band that require negligible thermal energy to move under an applied electric field.
   * *Examples:* Silver ($\text{Ag}$), copper ($\text{Cu}$), gold ($\text{Au}$), aluminum ($\text{Al}$).
2. **Semiconductors:**
   * Possess a narrow forbidden energy bandgap ($E_g \approx 0.67\text{--}1.43\ \text{eV}$) separating the valence and conduction bands. At $T = 0\ \text{K}$ they behave as insulators, but at room temperature thermal excitation (and intentional doping) produces moderate concentrations of both **electrons** and **holes** whose conductivity increases exponentially with temperature.
   * *Examples:* Silicon ($\text{Si}$), germanium ($\text{Ge}$), gallium arsenide ($\text{GaAs}$).
3. **Dielectrics (Insulators):**
   * Possess a wide forbidden energy bandgap ($E_g > 4\ \text{eV}$) with virtually zero free conduction electrons at room temperature. Instead, all electrons remain **bound** to parent nuclei and undergo microscopic displacement (**polarization**) under an applied field.
   * *Examples:* Dry air, glass, mica, Teflon (PTFE), polyethylene, distilled water, ceramics.

### 5.1.2 Classification by conductivity

Electrical **conductivity** $\sigma$ (SI unit: siemens per meter, $\text{S/m} = \Omega^{-1}\cdot\text{m}^{-1}$) quantifies how readily free charges move through a material in response to an electric field:

| Material Class | Typical Conductivity Range $\sigma$ ($\text{S/m}$) | Dominant Charge Transport Mechanism | Electromagnetic Behavior at RF/Microwave |
| :--- | :--- | :--- | :--- |
| **Perfect Electric Conductor (PEC)** | $\sigma \to \infty$ | Idealized lossless free electron flow | $\mathbf{E} = \mathbf{0}$ inside; zero skin depth |
| **Good Conductors (Metals)** | $10^6 \le \sigma \le 6.3 \times 10^7$ | Drift of free electrons ($\mathbf{J} = \sigma\mathbf{E}$) | Conduction current dominates ($\sigma \gg \omega\varepsilon$) |
| **Semiconductors** | $10^{-4} \le \sigma \le 10^4$ | Drift and diffusion of electrons and holes | Lossy medium; strongly temperature/doping dependent |
| **Dielectrics / Insulators** | $10^{-18} \le \sigma \le 10^{-8}$ | Bound charge polarization ($\mathbf{D} = \varepsilon\mathbf{E}$) | Displacement current dominates ($\omega\varepsilon \gg \sigma$) |

---


![Figure 5.8](./assets/Figure-5.8.png)
> *Figure 5.8: Conductivity spectrum $\sigma$ spanning insulators, semiconductors, and conductors alongside electronic, ionic, and orientational polarization mechanisms.*

## 5.2 Convection and Conduction Currents

Electric current is the net rate of flow of electric charge across a given surface ($I = dQ/dt$, SI unit: ampere, $\text{A} = \text{C/s}$). To describe spatially distributed currents inside media, we define the **volume current density** $\mathbf{J}$ ($\text{A/m}^2$).

### 5.2.1 Convection current density

**Convection current** occurs when charged particles move through an insulating medium or vacuum (such as an electron beam in a cathode-ray tube, ions in an electrolyte, or charged droplets in a thunderstorm) **without** obeying Ohm's law or encountering metallic lattice collisions:

1. Consider a uniform cloud of charge with volume density $\rho_v$ ($\text{C/m}^3$) moving with velocity $\mathbf{u}$ ($\text{m/s}$).
2. In time $\Delta t$, charge $\Delta Q = \rho_v\,\Delta S\,(u_n\,\Delta t)$ crosses a differential area $\Delta S$ oriented with unit normal $\mathbf{a}_n$, giving current $\Delta I = \rho_v (\mathbf{u} \cdot \mathbf{a}_n)\,\Delta S$.
3. Defining the **convection current density vector** $\mathbf{J}_{\text{conv}}$:
   $$\mathbf{J}_{\text{conv}} = \rho_v \mathbf{u} \qquad \left[\text{A/m}^2\right]$$

### 5.2.2 Conduction current density

**Conduction current** occurs inside a conductor where free carriers accelerate under an applied electric field $\mathbf{E}$ and repeatedly collide with thermal lattice ions, reaching a steady average **drift velocity** $\mathbf{u}_d = -\mu_e \mathbf{E}$ (for electrons of mobility $\mu_e$, $\text{m}^2/(\text{V}\cdot\text{s})$):

$$\mathbf{J}_{\text{cond}} = \rho_{v,e} \mathbf{u}_d = (-n e)(-\mu_e \mathbf{E}) = (n e \mu_e)\mathbf{E} = \sigma \mathbf{E}$$

where $\sigma = n e \mu_e$ for a single-carrier metal, and $\sigma = n e \mu_e + p e \mu_h$ for a semiconductor with electron concentration $n$ and hole concentration $p$.

### 5.2.3 Ohm's law in point form

In any linear, isotropic conductor, the conduction current density $\mathbf{J}$ is directly proportional to the local electric field intensity $\mathbf{E}$:

$$\mathbf{J} = \sigma \mathbf{E} \qquad \left[\text{A/m}^2\right]$$

This relation is **Ohm's law in point (microscopic) form**.

### 5.2.4 Current and current density

The total scalar current $I$ crossing any open surface $S$ is the surface flux integral of the current density vector $\mathbf{J}$:

$$I = \iint_S \mathbf{J} \cdot d\mathbf{S}$$

![Figure 5.1](./assets/Figure-5.1.png)
> *Figure 5.1: Charge transport and current density: (a) convection current density $\mathbf{J} = \rho_v\mathbf{u}$ of a moving charge element $\Delta v = \Delta S\,u\,\Delta t$, and (b) total scalar current $I = \iint_S \mathbf{J}\cdot d\mathbf{S}$ crossing an arbitrary oriented surface $S$.*

### 5.2.5 Continuity equation

By the fundamental physical law of **conservation of electric charge**, charge can neither be created nor destroyed. Consequently, the net outward current flowing out of any closed surface $S$ bounding volume $v$ must equal the **rate of decrease** of total charge $Q_{\text{enc}} = \iiint_v \rho_v\,dv$ inside $v$:

$$I_{\text{out}} = \oiint_S \mathbf{J} \cdot d\mathbf{S} = -\frac{d Q_{\text{enc}}}{dt} = -\frac{d}{dt}\iiint_v \rho_v\,dv$$

Applying Gauss's Divergence Theorem to the left-hand side and bringing $\partial/\partial t$ inside the fixed-volume integral on the right-hand side yields:

$$\iiint_v (\nabla \cdot \mathbf{J})\,dv = -\iiint_v \frac{\partial \rho_v}{\partial t}\,dv \implies \nabla \cdot \mathbf{J} = -\frac{\partial \rho_v}{\partial t}$$

This is the **equation of continuity** in differential (point) form. For **steady (DC) currents** ($\partial \rho_v / \partial t = 0$), $\nabla \cdot \mathbf{J} = 0$ and $\oiint_S \mathbf{J} \cdot d\mathbf{S} = 0$, which generalizes **Kirchhoff's Current Law (KCL)** to continuous three-dimensional media.

### 5.2.6 Relaxation time

Suppose an excess free volume charge density $\rho_{v0}$ is suddenly injected into the interior of a homogeneous ohmic medium characterized by constant conductivity $\sigma$ and permittivity $\varepsilon$:
1. Combine the continuity equation $\nabla \cdot \mathbf{J} = -\dfrac{\partial \rho_v}{\partial t}$, point Ohm's law $\mathbf{J} = \sigma \mathbf{E}$, and Gauss's law $\nabla \cdot \mathbf{E} = \dfrac{\rho_v}{\varepsilon}$:
   $$\nabla \cdot (\sigma \mathbf{E}) = \sigma(\nabla \cdot \mathbf{E}) = \frac{\sigma}{\varepsilon}\rho_v = -\frac{\partial \rho_v}{\partial t}$$
2. Rearranging gives a first-order linear ordinary differential equation in time at every interior point:
   $$\frac{\partial \rho_v}{\partial t} + \frac{\sigma}{\varepsilon}\rho_v = 0 \implies \rho_v(\mathbf{r}, t) = \rho_{v0}(\mathbf{r})\,e^{-t/\tau_r}$$
   where the **relaxation time** $\tau_r$ is:
   $$\tau_r \triangleq \frac{\varepsilon}{\sigma} \qquad \left[\text{s}\right]$$

* **Physical Meaning:**
  * In a **good conductor** like copper ($\sigma \approx 5.8 \times 10^7\ \text{S/m}$, $\varepsilon \approx \varepsilon_0$), $\tau_r \approx 1.5 \times 10^{-19}\ \text{s}$—excess interior charge rushes to the outer conductor surface virtually instantaneously!
  * In a **good dielectric** like fused quartz ($\sigma \approx 10^{-17}\ \text{S/m}$, $\varepsilon_r \approx 3.8$), $\tau_r \approx 3.4 \times 10^6\ \text{s} \approx 39\ \text{days}$—trapped static charge persists for weeks!

![Figure 5.2](./assets/Figure-5.2.png)
> *Figure 5.2: Exponential decay of interior volume charge density $\rho_v(t) = \rho_{v0}e^{-t/\tau_r}$ governed by relaxation time $\tau_r = \varepsilon/\sigma$, showing rapid migration of free charge to the outer surface of a conductor.*

---

## 5.3 Conductors

### 5.3.1 Conductor properties in electrostatics

When a conductor is placed in a static electric field and allowed to reach **electrostatic equilibrium** ($t \gg \tau_r$, zero net carrier motion $\mathbf{J} = \mathbf{0}$):

1. **Zero Interior Electric Field ($\mathbf{E}_{\text{inside}} = \mathbf{0}$):** If $\mathbf{E}$ were nonzero inside, free electrons would accelerate ($\mathbf{J} = \sigma\mathbf{E} \ne \mathbf{0}$), violating electrostatic equilibrium.
2. **Zero Interior Volume Charge Density ($\rho_{v,\text{inside}} = 0$):** By Gauss's law, $\rho_v = \nabla \cdot (\varepsilon\mathbf{E}) = 0$ everywhere inside the conductor bulk.
3. **All Net Charge Resides on the Outer Surface ($\rho_S$):** Any net charge on an isolated conductor distributes exclusively as a thin surface layer $\rho_S$ on its exterior boundary.
4. **Equipotential Volume and Surface ($V = \text{constant}$):** Since $\mathbf{E} = -\nabla V = \mathbf{0}$ inside, the potential difference between any two points on or inside the conductor is $V_{AB} = -\int_A^B \mathbf{E} \cdot d\mathbf{l} = 0$; the entire conductor is an **equipotential body**.
5. **Electric Field Strictly Normal to Surface ($E_t = 0$, $E_n = \rho_S/\varepsilon_0$):** Because the surface is an equipotential, the tangential electric field vanishes ($E_t = 0$), and $\mathbf{E}$ emerges perpendicularly from the conductor surface.

### 5.3.2 Charge distribution on conductors

On an irregularly shaped isolated conductor at constant potential $V_0$, surface charge density $\rho_S$ is **not uniform**—charge concentrates most densely at **sharp points and edges with small radius of curvature** ($R$):
* Approximating two connected conducting spheres of radii $R_1$ and $R_2$ at common potential $V_0 = \frac{Q_1}{4\pi\varepsilon_0 R_1} = \frac{Q_2}{4\pi\varepsilon_0 R_2}$ gives $Q \propto R$, so surface charge density $\rho_S = \frac{Q}{4\pi R^2} \propto \frac{1}{R}$ and surface field $E_n = \frac{\rho_S}{\varepsilon_0} \propto \frac{1}{R}$.
* At very sharp needle tips ($R \to 0$), intense local electric fields ionize surrounding air molecules, causing **corona discharge** (the physical principle of lightning rods).

### 5.3.3 Resistance of a conductor

Consider a homogeneous conductor of uniform cross-sectional area $S$, length $L$, and conductivity $\sigma$ with a steady potential difference $V = V_{ab} = -\int_b^a \mathbf{E} \cdot d\mathbf{l}$ applied across its ends, carrying steady current $I = \iint_S \mathbf{J} \cdot d\mathbf{S} = \iint_S \sigma\mathbf{E} \cdot d\mathbf{S}$:

1. **General Resistance Definition:**
   $$R \triangleq \frac{V}{I} = \frac{-\displaystyle\int_b^a \mathbf{E} \cdot d\mathbf{l}}{\displaystyle\iint_S \sigma\mathbf{E} \cdot d\mathbf{S}} \qquad \left[\Omega\right]$$
2. **Uniform Straight Bar / Wire:** When $\mathbf{E}$ and $\mathbf{J}$ are uniform along length $L$ ($V = E L$, $I = J S = \sigma E S$):
   $$R = \frac{L}{\sigma S} = \frac{\rho_c L}{S}$$
   where $\rho_c = 1/\sigma$ ($\Omega\cdot\text{m}$) is the electrical **resistivity** of the material.

### 5.3.4 Power dissipation and Joule's law

As conduction electrons drift with velocity $\mathbf{u}_d$ under electric field $\mathbf{E}$, the field performs work on free charge element $dq = \rho_v\,dv$ at rate $dP = \mathbf{F} \cdot \mathbf{u}_d = (dq\,\mathbf{E}) \cdot \mathbf{u}_d = (\rho_v\mathbf{u}_d) \cdot \mathbf{E}\,dv = (\mathbf{J} \cdot \mathbf{E})\,dv$:

$$P = \iiint_v \mathbf{J} \cdot \mathbf{E}\,dv = \iiint_v \sigma E^2\,dv \qquad \left[\text{W}\right]$$

This is **Joule's law in point form** (power loss density $p_d = \mathbf{J} \cdot \mathbf{E} = \sigma E^2 = J^2/\sigma\ \text{W/m}^3$). For a uniform resistor of length $L$ and area $S$, $P = (\sigma E^2)(SL) = (\sigma E S)(E L) = I V = I^2 R$.

### 5.3.5 Resistance of various geometries

| Conductor Geometry | Current Flow Direction | Resistance Formula $R$ |
| :--- | :--- | :--- |
| **Uniform Prism / Wire** (length $L$, cross-section $S$) | Axial (end-to-end) | $R = \dfrac{L}{\sigma S}$ |
| **Coaxial Cylindrical Resistor** (inner radius $a$, outer radius $b$, length $L$) | Radial ($\rho = a \to b$) | $R = \dfrac{\ln(b/a)}{2\pi\sigma L}$ |
| **Concentric Spherical Shell** (inner radius $a$, outer radius $b$) | Radial ($r = a \to b$) | $R = \dfrac{1}{4\pi\sigma}\left(\dfrac{1}{a} - \dfrac{1}{b}\right)$ |

![Figure 5.3](./assets/Figure-5.3.png)
> *Figure 5.3: Conductor geometries for resistance derivation: (a) uniform prism of length $L$ and cross-section $S$, (b) radial current flow in a coaxial cylinder between radii $a$ and $b$, and (c) radial current flow in a spherical shell between radii $a$ and $b$.*

---

## 5.4 Polarization in Dielectrics

### 5.4.1 Polarization vector P

When an external electric field $\mathbf{E}$ is applied to a dielectric, positive nuclei shift slightly in the direction of $\mathbf{E}$ while negative electron clouds shift opposite to $\mathbf{E}$ (or permanent molecular dipoles align with $\mathbf{E}$). Each atom or molecule acquires an induced or aligned microscopic **electric dipole moment** $\mathbf{p}_k = Q\mathbf{d}_k$.

The macroscopic **polarization vector** $\mathbf{P}$ is defined as the **net electric dipole moment per unit volume**:

$$\mathbf{P} \triangleq \lim_{\Delta v \to 0} \frac{1}{\Delta v} \sum_{k=1}^{N\Delta v} \mathbf{p}_k \qquad \left[\text{C/m}^2\right]$$

![Figure 5.4](./assets/Figure-5.4.png)
> *Figure 5.4: Dielectric polarization mechanism showing (a) unpolarized nonpolar molecules with overlapping positive and negative charge centers ($\mathbf{E} = \mathbf{0}$, $\mathbf{P} = \mathbf{0}$), and (b) stretched/aligned microscopic dipoles $\mathbf{p} = Q\mathbf{d}$ creating net polarization $\mathbf{P}$ and bound surface charges $\pm\rho_{ps}$ under an applied field $\mathbf{E}$.*

### 5.4.2 Bound charge densities

Because polarized dipoles remain bound to parent atoms rather than migrating freely, non-uniform polarization or dielectric boundaries produce net **bound (polarization) charges** whose electrostatic fields add to those of free charges:
1. **Derivation of Bound Volume and Surface Charge Densities:**
   The scalar potential due to polarized volume $v'$ with dipole moment density $\mathbf{P}(\mathbf{r}')\,dv'$ is:
   $$V(\mathbf{r}) = \frac{1}{4\pi\varepsilon_0} \iiint_{v'} \frac{\mathbf{P}(\mathbf{r}') \cdot (\mathbf{r} - \mathbf{r}')}{|\mathbf{r} - \mathbf{r}'|^3}\,dv' = \frac{1}{4\pi\varepsilon_0} \iiint_{v'} \mathbf{P}(\mathbf{r}') \cdot \nabla'\left(\frac{1}{|\mathbf{r} - \mathbf{r}'|}\right) dv'$$
   Using the product identity $\nabla' \cdot \left(\frac{\mathbf{P}}{R}\right) = \frac{\nabla' \cdot \mathbf{P}}{R} + \mathbf{P} \cdot \nabla'\left(\frac{1}{R}\right)$ and Gauss's Divergence Theorem transforms $V(\mathbf{r})$ into:
   $$V(\mathbf{r}) = \frac{1}{4\pi\varepsilon_0} \oiint_{S'} \frac{\mathbf{P}(\mathbf{r}') \cdot \mathbf{a}_n'}{|\mathbf{r} - \mathbf{r}'|}\,dS' + \frac{1}{4\pi\varepsilon_0} \iiint_{v'} \frac{-\nabla' \cdot \mathbf{P}(\mathbf{r}')}{|\mathbf{r} - \mathbf{r}'|}\,dv'$$
2. **Bound Surface Charge Density ($\rho_{ps}$ or $\rho_{sb}$):**
   $$\rho_{ps} = \mathbf{P} \cdot \mathbf{a}_n \qquad \left[\text{C/m}^2\right]$$
3. **Bound Volume Charge Density ($\rho_{pv}$ or $\rho_{vb}$):**
   $$\rho_{pv} = -\nabla \cdot \mathbf{P} \qquad \left[\text{C/m}^3\right]$$

Since total charge in an electrically neutral dielectric must remain zero, $\oiint_S \rho_{ps}\,dS + \iiint_v \rho_{pv}\,dv = \oiint_S \mathbf{P}\cdot d\mathbf{S} - \iiint_v (\nabla\cdot\mathbf{P})\,dv = 0$ identically.

### 5.4.3 Electric susceptibility and permittivity

Including both **free** volume charge density $\rho_v$ and **bound** volume charge density $\rho_{pv} = -\nabla \cdot \mathbf{P}$ in Gauss's law gives:

$$\varepsilon_0 \nabla \cdot \mathbf{E} = \rho_{\text{total}} = \rho_v + \rho_{pv} = \rho_v - \nabla \cdot \mathbf{P} \implies \nabla \cdot (\varepsilon_0 \mathbf{E} + \mathbf{P}) = \rho_v$$

This defines the general **electric flux density** $\mathbf{D}$ in any material medium:

$$\mathbf{D} \triangleq \varepsilon_0 \mathbf{E} + \mathbf{P}$$

For a **linear, isotropic dielectric**, the induced polarization $\mathbf{P}$ is directly proportional to the total macroscopic field $\mathbf{E}$:

$$\mathbf{P} = \chi_e \varepsilon_0 \mathbf{E}$$

where the dimensionless constant $\chi_e$ is the **electric susceptibility** of the dielectric. Substituting into $\mathbf{D}$ gives:

$$\mathbf{D} = \varepsilon_0 \mathbf{E} + \chi_e \varepsilon_0 \mathbf{E} = \varepsilon_0 (1 + \chi_e)\mathbf{E} = \varepsilon \mathbf{E}$$

where $\varepsilon = \varepsilon_0(1 + \chi_e)$ ($\text{F/m}$) is the **absolute permittivity** of the dielectric.

### 5.4.4 Relative permittivity

The **relative permittivity** (or **dielectric constant**) $\varepsilon_r$ is the dimensionless ratio of the dielectric's permittivity $\varepsilon$ to free-space permittivity $\varepsilon_0$:

$$\varepsilon_r \triangleq \frac{\varepsilon}{\varepsilon_0} = 1 + \chi_e \ge 1$$

*(For vacuum, $\chi_e = 0$ and $\varepsilon_r = 1$; for air at STP, $\varepsilon_r \approx 1.00059 \approx 1$; for FR-4 PCB substrate, $\varepsilon_r \approx 4.3\text{--}4.7$; for distilled water at DC, $\varepsilon_r \approx 80$.)*

### 5.4.5 Types of polarization

1. **Electronic Polarization ($\mathbf{P}_e$):** Displacement of the negatively charged electron cloud relative to the positive atomic nucleus (occurs in *all* atoms up to optical/UV frequencies $\sim 10^{15}\ \text{Hz}$).
2. **Ionic Polarization ($\mathbf{P}_i$):** Relative displacement of positive cations and negative anions in ionic crystals such as $\text{NaCl}$ or $\text{BaTiO}_3$ (active up to infrared frequencies $\sim 10^{13}\ \text{Hz}$).
3. **Orientational (Dipolar) Polarization ($\mathbf{P}_o$):** Partial rotational alignment of molecules possessing **permanent** dipole moments (such as $\text{H}_2\text{O}$ or $\text{HCl}$) against thermal agitation (active up to microwave frequencies $\sim 10^{10}\ \text{Hz}$).

### 5.4.6 Dielectric constant and strength

1. **Dielectric Constant ($\varepsilon_r$):** Determines how much a dielectric increases capacitance ($C = \varepsilon_r C_0$) and reduces the internal electric field ($E = E_0 / \varepsilon_r$) for a fixed free charge.
2. **Dielectric Strength ($E_{\text{bd}}$):** The **maximum electric field intensity** ($\text{V/m}$ or $\text{kV/mm}$) a dielectric can withstand before bound electrons are violently torn free from atoms, triggering avalanche ionization and catastrophic **dielectric breakdown** (arcing/shorting). For example, dry air has $E_{\text{bd}} \approx 3\ \text{kV/mm}$, whereas mica and Teflon exceed $60\text{--}100\ \text{kV/mm}$.

### 5.4.7 Linear, isotropic, homogeneous dielectrics

A dielectric medium is called **simple (LIH)** if it satisfies all three properties:
1. **Linear:** $\varepsilon$ is independent of field strength $|\mathbf{E}|$ ($\mathbf{D} = \varepsilon\mathbf{E}$ obeys superposition; excludes ferroelectrics with hysteresis).
2. **Isotropic:** $\varepsilon$ is a single scalar independent of the spatial direction of $\mathbf{E}$ ($\mathbf{D} \parallel \mathbf{E}$; excludes anisotropic crystals like quartz or calcite where $[\varepsilon]$ is a $3 \times 3$ tensor).
3. **Homogeneous:** $\varepsilon$ is spatially constant ($\nabla\varepsilon = \mathbf{0}$) throughout the medium (excludes graded-index media).

---

## 5.5 Boundary Conditions

To solve Maxwell's equations across interfaces where material parameters $(\varepsilon, \sigma)$ jump discontinuously between **Medium 1** and **Medium 2**, we apply the integral forms of Maxwell's electrostatic equations to an infinitesimal **rectangular loop** (for tangential components) and an infinitesimal **Gaussian pillbox** (for normal components).

### 5.5.1 Dielectric-dielectric interface

Consider an interface between two lossless dielectrics with permittivities $\varepsilon_1$ and $\varepsilon_2$, carrying a possible free surface charge density $\rho_S$ ($\text{C/m}^2$):

1. **Tangential Electric Field Continuity ($\mathbf{E}_{1t} = \mathbf{E}_{2t}$):**
   Apply $\oint_C \mathbf{E} \cdot d\mathbf{l} = 0$ around a narrow rectangular path of length $\Delta w$ parallel to the boundary and height $\Delta h \to 0$ straddling the interface:
   $$E_{1t}\,\Delta w - E_{2t}\,\Delta w + \mathcal{O}(\Delta h) = 0 \implies E_{1t} = E_{2t} \qquad \text{or} \qquad \mathbf{a}_{n12} \times (\mathbf{E}_1 - \mathbf{E}_2) = \mathbf{0}$$
   Consequently, tangential flux densities satisfy $\dfrac{D_{1t}}{\varepsilon_1} = \dfrac{D_{2t}}{\varepsilon_2}$.
2. **Normal Electric Flux Density Jump ($D_{1n} - D_{2n} = \rho_S$):**
   Apply Gauss's law $\oiint_S \mathbf{D} \cdot d\mathbf{S} = Q_{\text{enc}}$ to a thin cylindrical pillbox of top/bottom face area $\Delta S$ and height $\Delta h \to 0$, with unit normal $\mathbf{a}_{n21}$ pointing **from Medium 2 into Medium 1**:
   $$(D_{1n} - D_{2n})\,\Delta S + \mathcal{O}(\Delta h) = \rho_S\,\Delta S \implies D_{1n} - D_{2n} = \rho_S \qquad \text{or} \qquad \mathbf{a}_{n21} \cdot (\mathbf{D}_1 - \mathbf{D}_2) = \rho_S$$
   In the common case of a **charge-free dielectric-dielectric interface** ($\rho_S = 0$):
   $$D_{1n} = D_{2n} \qquad \Longleftrightarrow \qquad \varepsilon_1 E_{1n} = \varepsilon_2 E_{2n}$$

![Figure 5.5](./assets/Figure-5.5.png)
> *Figure 5.5: Derivation of electrostatic boundary conditions at an interface between Medium 1 ($\varepsilon_1$) and Medium 2 ($\varepsilon_2$): (a) narrow rectangular loop $\Delta w \times \Delta h$ ($\Delta h \to 0$) proving $E_{1t} = E_{2t}$, and (b) thin Gaussian pillbox of area $\Delta S$ proving $D_{1n} - D_{2n} = \rho_S$.*

### 5.5.2 Conductor-dielectric interface

Let Medium 1 be a dielectric ($\varepsilon$) and Medium 2 be an ideal conductor ($\mathbf{E}_2 = \mathbf{0}$, $\mathbf{D}_2 = \mathbf{0}$ in electrostatics):

1. **Tangential Components Vanish:** $E_{1t} = E_{2t} = 0$ and $D_{1t} = \varepsilon E_{1t} = 0$.
2. **Normal Components Equal Free Surface Charge Density:**
   $$D_{1n} = \rho_S, \qquad E_{1n} = \frac{\rho_S}{\varepsilon}$$
   where $\mathbf{a}_n$ points outward from the conductor into the dielectric.

### 5.5.3 Conductor-free space interface

Setting $\varepsilon = \varepsilon_0$ in the conductor-dielectric result gives the boundary conditions immediately outside a conductor in vacuum/air:

$$E_{t} = 0, \qquad D_{t} = 0, \qquad D_{n} = \rho_S, \qquad E_{n} = \frac{\rho_S}{\varepsilon_0}$$

### 5.5.4 Refraction of electric flux lines

At a charge-free interface ($\rho_S = 0$) between two dielectrics $\varepsilon_1$ and $\varepsilon_2$, let $\mathbf{E}_1$ and $\mathbf{D}_1$ make angle $\theta_1$ with the interface normal, and $\mathbf{E}_2$ and $\mathbf{D}_2$ make angle $\theta_2$ with the normal:
1. From $E_{1t} = E_{2t} \implies E_1\sin\theta_1 = E_2\sin\theta_2$.
2. From $D_{1n} = D_{2n} \implies \varepsilon_1 E_1\cos\theta_1 = \varepsilon_2 E_2\cos\theta_2$.
3. Dividing the two equations yields the **law of refraction of electric flux lines**:

$$\frac{\tan\theta_1}{\tan\theta_2} = \frac{\varepsilon_1}{\varepsilon_2} = \frac{\varepsilon_{r1}}{\varepsilon_{r2}}$$

* **Physical Interpretation:** When electric flux lines pass from a low-permittivity medium into a high-permittivity medium ($\varepsilon_2 > \varepsilon_1$), $\tan\theta_2 > \tan\theta_1 \implies \theta_2 > \theta_1$: **flux lines bend *away* from the normal** (toward the tangential direction) inside the higher-$\varepsilon$ dielectric!

![Figure 5.6](./assets/Figure-5.6.png)
> *Figure 5.6: Refraction of electric field and flux lines across a charge-free dielectric boundary ($\varepsilon_2 > \varepsilon_1$), illustrating $\tan\theta_1 / \tan\theta_2 = \varepsilon_1 / \varepsilon_2$ as field lines bend away from the normal in the higher-permittivity medium.*

### 5.5.5 Tangential and normal components

| Interface Type | Tangential $\mathbf{E}$ Condition | Tangential $\mathbf{D}$ Condition | Normal $\mathbf{D}$ Condition | Normal $\mathbf{E}$ Condition |
| :--- | :--- | :--- | :--- | :--- |
| **Dielectric – Dielectric** (general $\rho_S$) | $E_{1t} = E_{2t}$ | $\dfrac{D_{1t}}{\varepsilon_1} = \dfrac{D_{2t}}{\varepsilon_2}$ | $D_{1n} - D_{2n} = \rho_S$ | $\varepsilon_1 E_{1n} - \varepsilon_2 E_{2n} = \rho_S$ |
| **Dielectric – Dielectric** ($\rho_S = 0$) | $E_{1t} = E_{2t}$ | $\dfrac{D_{1t}}{\varepsilon_1} = \dfrac{D_{2t}}{\varepsilon_2}$ | $D_{1n} = D_{2n}$ | $\varepsilon_1 E_{1n} = \varepsilon_2 E_{2n}$ |
| **Conductor – Dielectric** (Medium 2 = cond.) | $E_{1t} = 0$ | $D_{1t} = 0$ | $D_{1n} = \rho_S$ | $E_{1n} = \dfrac{\rho_S}{\varepsilon_1}$ |
| **Conductor – Free Space** (Medium 2 = cond.) | $E_{1t} = 0$ | $D_{1t} = 0$ | $D_{1n} = \rho_S$ | $E_{1n} = \dfrac{\rho_S}{\varepsilon_0}$ |

---

## 5.6 Capacitance

### 5.6.1 Definition of capacitance

A **capacitor** consists of two conductors carrying equal and opposite charges $+Q$ and $-Q$ separated by a dielectric medium. Because Maxwell's equations are linear, the potential difference $V = V_+ - V_-$ between the two conductors is directly proportional to $Q$. The **capacitance** $C$ is defined as the positive ratio of charge magnitude to potential difference:

$$C \triangleq \frac{Q}{V} = \frac{\displaystyle\oiint_{S_+} \varepsilon\mathbf{E} \cdot d\mathbf{S}}{-\displaystyle\int_-^+ \mathbf{E} \cdot d\mathbf{l}} \qquad \left[\text{C/V} = \text{F (farad)}\right]$$

> [!important] Key Fact
> **Capacitance is Purely Geometric & Material:** Because $\mathbf{E}$ scales linearly with $Q$, $Q$ cancels completely in the ratio $C = Q/V$. Thus, capacitance depends **exclusively** on the physical geometry (sizes, shapes, spacing) of the conductors and the permittivity $\varepsilon$ of the dielectric between them—never on $Q$ or $V$ (in linear media).

### 5.6.2 Parallel-plate capacitor

Two parallel conducting plates each of area $S$ separated by uniform dielectric thickness $d$ ($\varepsilon$), neglecting fringing fields ($S \gg d^2$):
1. Surface charge density $\rho_S = Q/S$ produces uniform field $\mathbf{E} = \frac{\rho_S}{\varepsilon}\mathbf{a}_z = \frac{Q}{\varepsilon S}\mathbf{a}_z$.
2. Potential difference $V = E d = \frac{Q d}{\varepsilon S}$.
3. Capacitance:
   $$C = \frac{Q}{V} = \frac{\varepsilon S}{d}$$

### 5.6.3 Coaxial capacitor

Two concentric cylindrical conductors of length $L$, inner radius $a$ (carrying $+Q$), and outer inner-radius $b$ (carrying $-Q$) separated by dielectric $\varepsilon$:
1. By Gauss's law, $\mathbf{E} = \frac{Q}{2\pi\varepsilon L \rho}\mathbf{a}_\rho$ for $a < \rho < b$.
2. Potential difference:
   $$V_{ab} = -\int_b^a \frac{Q}{2\pi\varepsilon L \rho}\,d\rho = \frac{Q}{2\pi\varepsilon L}\ln\left(\frac{b}{a}\right)$$
3. Capacitance (and capacitance per unit length $C' = C/L$):
   $$C = \frac{2\pi\varepsilon L}{\ln(b/a)}, \qquad C' = \frac{C}{L} = \frac{2\pi\varepsilon}{\ln(b/a)} \qquad \left[\text{F/m}\right]$$

### 5.6.4 Spherical capacitor

Two concentric conducting spherical shells of inner radius $a$ (carrying $+Q$) and outer inner-radius $b$ (carrying $-Q$) filled with dielectric $\varepsilon$:
1. By Gauss's law, $\mathbf{E} = \frac{Q}{4\pi\varepsilon r^2}\mathbf{a}_r$ for $a < r < b$.
2. Potential difference:
   $$V_{ab} = -\int_b^a \frac{Q}{4\pi\varepsilon r^2}\,dr = \frac{Q}{4\pi\varepsilon}\left(\frac{1}{a} - \frac{1}{b}\right)$$
3. Capacitance:
   $$C = \frac{4\pi\varepsilon}{\dfrac{1}{a} - \dfrac{1}{b}} = \frac{4\pi\varepsilon a b}{b - a}$$
   *(Taking $b \to \infty$ gives the self-capacitance of an isolated conducting sphere of radius $a$: $C_{\text{sphere}} = 4\pi\varepsilon a$.)*

![Figure 5.7](./assets/Figure-5.7.png)
> *Figure 5.7: Canonical capacitor geometries: (a) parallel-plate capacitor of plate area $S$ and spacing $d$, (b) coaxial cylindrical capacitor of radii $a, b$ and length $L$, (c) concentric spherical capacitor of radii $a, b$, and (d) parallel two-wire transmission line of wire radius $a$ and center-to-center spacing $D$.*

### 5.6.5 Series and parallel capacitors

1. **Parallel Connection (Common Voltage $V$, Charges Add $Q = Q_1 + Q_2 + \dots + Q_N$):**
   $$C_{\text{eq}} = C_1 + C_2 + \dots + C_N = \sum_{k=1}^{N} C_k$$
2. **Series Connection (Common Charge Magnitude $Q$, Voltages Add $V = V_1 + V_2 + \dots + V_N$):**
   $$\frac{1}{C_{\text{eq}}} = \frac{1}{C_1} + \frac{1}{C_2} + \dots + \frac{1}{C_N} = \sum_{k=1}^{N} \frac{1}{C_k}$$

### 5.6.6 Multi-dielectric capacitors

1. **Layered Dielectrics Normal to $\mathbf{E}$ (Dielectric Boundary Parallel to Plates — Series Equivalent):**
   If $N$ dielectric slabs of thicknesses $d_1, \dots, d_N$ and permittivities $\varepsilon_1, \dots, \varepsilon_N$ are stacked between plates of area $S$, normal flux density $D_n = Q/S$ is continuous across every slab, so $V = \sum_{k=1}^N E_k d_k = \frac{Q}{S}\sum_{k=1}^N \frac{d_k}{\varepsilon_k}$:
   $$\frac{1}{C_{\text{eq}}} = \sum_{k=1}^{N} \frac{d_k}{\varepsilon_k S} = \sum_{k=1}^{N} \frac{1}{C_k}$$
2. **Side-by-Side Dielectrics Parallel to $\mathbf{E}$ (Dielectric Boundary Normal to Plates — Parallel Equivalent):**
   If $N$ dielectric sections of plate areas $S_1, \dots, S_N$ and permittivities $\varepsilon_1, \dots, \varepsilon_N$ span the full plate gap $d$, tangential electric field $E_t = V/d$ is identical in every section, so $Q = \sum_{k=1}^N \varepsilon_k E_t S_k$:
   $$C_{\text{eq}} = \sum_{k=1}^{N} \frac{\varepsilon_k S_k}{d} = \sum_{k=1}^{N} C_k$$

### 5.6.7 Energy stored in a capacitor

Charging a capacitor from $q = 0$ to $q = Q$ requires moving incremental charges $dq$ across instantaneous voltage $v(q) = q/C$:

$$W_E = \int_0^Q \frac{q}{C}\,dq = \frac{Q^2}{2C} = \frac{1}{2} C V^2 = \frac{1}{2} Q V \qquad \left[\text{J}\right]$$

Integrating the field energy density $w_E = \frac{1}{2}\varepsilon E^2$ over the dielectric volume $v = S d$ of a parallel-plate capacitor yields $\frac{1}{2}\varepsilon (V/d)^2 (S d) = \frac{1}{2}\left(\frac{\varepsilon S}{d}\right)V^2 = \frac{1}{2}CV^2$, confirming complete equivalence between circuit energy and field energy.

### 5.6.8 Capacitance of two-wire line

Consider two infinitely long parallel cylindrical conductors each of radius $a$ separated by center-to-center distance $D$ ($D > 2a$) in a homogeneous medium of permittivity $\varepsilon$, carrying $+\rho_L$ and $-\rho_L$:
1. Using the method of line-charge images (exact equivalent cylinders lie at distance $h = \sqrt{(D/2)^2 - a^2}$ from the midplane), the potential difference between the two wires is:
   $$V = \frac{\rho_L}{\pi\varepsilon}\ln\left(\frac{D}{2a} + \sqrt{\left(\frac{D}{2a}\right)^2 - 1}\right) = \frac{\rho_L}{\pi\varepsilon}\operatorname{arcosh}\left(\frac{D}{2a}\right)$$
2. The exact **capacitance per unit length** $C' = \rho_L / V$ is:
   $$C' = \frac{\pi\varepsilon}{\operatorname{arcosh}(D / 2a)} = \frac{\pi\varepsilon}{\ln\!\left[\dfrac{D}{2a} + \sqrt{\left(\dfrac{D}{2a}\right)^2 - 1}\right]} \qquad \left[\text{F/m}\right]$$
3. **Widely Spaced Wire Approximation ($D \gg 2a$):** Since $\operatorname{arcosh}(x) \approx \ln(2x)$ for $x \gg 1$:
   $$C' \approx \frac{\pi\varepsilon}{\ln(D / a)} \qquad (D \gg 2a)$$

---

## 5.7 Electrostatic Energy and Forces

### 5.7.1 Force on a dielectric

When a dielectric slab is partially inserted between the charged plates of a capacitor, the non-uniform fringing electric field at the plate edges exerts a net **attractive pull** drawing the dielectric slab **into** the gap (toward the region of stronger electric field), lowering the system's potential energy.

### 5.7.2 Energy method for force

To compute the mechanical force $\mathbf{F}_e$ acting on a movable conductor or dielectric boundary without integrating Maxwell's stress tensor directly, apply the **principle of virtual work** by displacing the movable part by an infinitesimal vector $d\mathbf{l}$:

1. **Isolated System at Constant Charge ($Q = \text{constant}$):**
   No external battery supplies or absorbs energy ($dW_{\text{battery}} = 0$), so mechanical work $\mathbf{F}_e \cdot d\mathbf{l}$ comes strictly at the expense of stored electrostatic energy $W_E = \frac{Q^2}{2C}$:
   $$dW_E + \mathbf{F}_e \cdot d\mathbf{l} = 0 \implies \mathbf{F}_e = -\nabla W_E\big|_{Q=\text{const}} = -\frac{Q^2}{2}\nabla\left(\frac{1}{C}\right) = +\frac{1}{2}V^2 \nabla C$$
2. **Battery-Connected System at Constant Voltage ($V = \text{constant}$):**
   As capacitance changes by $dC$, the battery supplies charge $dQ = V\,dC$ and delivers energy $dW_{\text{battery}} = V\,dQ = V^2\,dC$. Meanwhile, stored capacitor energy changes by $dW_E = \frac{1}{2}V^2\,dC$. Energy conservation ($dW_{\text{battery}} = dW_E + \mathbf{F}_e \cdot d\mathbf{l}$) gives:
   $$V^2\,dC = \frac{1}{2}V^2\,dC + \mathbf{F}_e \cdot d\mathbf{l} \implies \mathbf{F}_e = +\nabla W_E\big|_{V=\text{const}} = +\frac{1}{2}V^2 \nabla C$$

> [!important] Key Fact
> **Same Physical Force Under Both Constraints:** Whether $Q$ is held constant ($\mathbf{F}_e = -\nabla W_E|_Q$) or $V$ is held constant ($\mathbf{F}_e = +\nabla W_E|_V$), both formulas produce the **exact same instantaneous electrostatic force** $\mathbf{F}_e = +\frac{1}{2}V^2\nabla C$!

### 5.7.3 Force on conductor surface

Consider a parallel-plate capacitor with plate area $S$, plate separation $x$, and charge $Q$ ($C(x) = \varepsilon S / x$):
1. Applying the constant-$Q$ virtual work formula along the normal coordinate $x$:
   $$F_x = -\frac{\partial}{\partial x}\left(\frac{Q^2 x}{2\varepsilon S}\right) = -\frac{Q^2}{2\varepsilon S} = -\frac{1}{2}\varepsilon E^2 S$$
   *(The minus sign confirms the two oppositely charged plates **attract** each other.)*
2. Dividing the magnitude $|F_x|$ by plate area $S$ yields the outward **electrostatic surface pressure** (tensile stress) acting on any charged conductor surface in a dielectric $\varepsilon$:
   $$P_e = \frac{|F|}{S} = \frac{1}{2}\varepsilon E_n^2 = \frac{D_n^2}{2\varepsilon} = \frac{\rho_S^2}{2\varepsilon} = w_E \qquad \left[\text{N/m}^2 = \text{Pa}\right]$$

Notice why the factor $\frac{1}{2}$ appears: a surface charge layer $\rho_S$ experiences only the external field $\frac{1}{2}E_n$ created by all *other* charges, not its own self-field!

---

[[INDEX|← Syllabus]] | [[04-Electrostatic-Fields|← Previous]] | [[06-Electrostatic-Boundary-Value-Problems|Next →]]