---
subject: "Electromagnetics and Antenna Theory"
topic: 9
status: figures-pending
tags:
  - ec
  - electromagnetics
---

[[INDEX|← Syllabus]] | [[08-Magnetic-Forces-Materials-and-Devices|← Previous]] | [[10-Electromagnetic-Wave-Propagation|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 9. Maxwell's Equations

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Maxwells Equations))
    Faradays Law of Induction
      Electromagnetic Induction and Lenzs Law
      Transformer EMF vs Motional EMF
      Differential Form curl E equals minus dB dt
    Displacement Current
      Inconsistency of Static Amperes Law
      Displacement Current Density Jd
      Modified Ampere-Maxwell Law
    Maxwells Equations in Final Forms
      Point and Integral Forms
      Static Time-Varying and Time-Harmonic
      Free Space and Material Media
    Time-Varying Potentials and Phasors
      Retarded Potentials and Lorenz Gauge
      Phasors Complex Permittivity and Loss Tangent
    Boundary Conditions Poynting and Theorems
      Time-Varying Boundary Conditions
      Poynting Theorem and Complex Poynting Vector
      Duality Equivalence Reciprocity Uniqueness
```

---

## 9.1 Faraday's Law

In Chapters 4–8, electrostatic fields ($\mathbf{E}, \mathbf{D}$) and magnetostatic fields ($\mathbf{H}, \mathbf{B}$) were completely decoupled. In **electrodynamics** (time-varying fields, $\partial/\partial t \ne 0$), a time-varying magnetic field generates an electric field (**Faraday's law**) and a time-varying electric field generates a magnetic field (**Maxwell's displacement current**), coupling $\mathbf{E}$ and $\mathbf{B}$ into self-sustaining electromagnetic waves.

### 9.1.1 Electromagnetic induction experiments

Michael Faraday (1831) demonstrated experimentally that an electromotive force (EMF) is induced in a closed conducting loop whenever the magnetic flux $\Phi = \iint_S \mathbf{B} \cdot d\mathbf{S}$ threading the loop changes with time—whether by:
1. Holding the loop stationary in a **time-varying magnetic field** $\mathbf{B}(t)$ (e.g., switching an adjacent electromagnet on/off or driving it with AC),
2. Moving or rotating a **conducting loop** through a static non-uniform magnetic field (or rotating a coil in a uniform field), or
3. Combining both motion and a time-varying field simultaneously.

### 9.1.2 Faraday's law and Lenz's law

**Faraday's Law of Electromagnetic Induction:** The induced electromotive force $\mathcal{E}$ (or $V_{\text{emf}}$, SI unit: $\text{V}$) around any closed contour $C$ bounding an open surface $S$ is equal to the **negative time rate of change of total magnetic flux** $\Phi$ passing through $S$:

$$\mathcal{E} = \oint_C \mathbf{E} \cdot d\mathbf{l} = -\frac{d\Phi}{dt} = -\frac{d}{dt} \iint_S \mathbf{B} \cdot d\mathbf{S}$$

For a tightly wound coil of $N$ turns linking flux $\Phi$ per turn ($\Lambda = N\Phi$), $\mathcal{E} = -N\dfrac{d\Phi}{dt}$.

* **Lenz's Law (The Minus Sign):** The negative sign expresses **Lenz's law** (conservation of energy): the induced EMF drives an induced current whose own magnetic flux **opposes the change in magnetic flux** that produced it. If contour $C$ and surface normal $d\mathbf{S} = \mathbf{a}_n\,dS$ follow the right-hand rule and $\mathbf{B} \cdot \mathbf{a}_n$ is increasing ($d\Phi/dt > 0$), then $\mathcal{E} = \oint_C \mathbf{E} \cdot d\mathbf{l} < 0$, so induced $\mathbf{E}$ circulates opposite to the right-hand traversal of $C$.

![Figure 9.1](./assets/Figure-9.1.png)
> *Figure 9.1: Faraday's and Lenz's laws of electromagnetic induction: (a) stationary loop in an increasing magnetic flux density $\mathbf{B}(t)$ inducing counter-opposing current $I_{\text{ind}}$ and electric field $\mathbf{E}$, and (b) conducting bar sliding at velocity $\mathbf{u}$ along rails in a uniform magnetic field $\mathbf{B}$ generating motional EMF $\mathcal{E}_m = \oint (\mathbf{u} \times \mathbf{B}) \cdot d\mathbf{l}$.*

### 9.1.3 Transformer EMF

When the closed loop $C$ (and spanning surface $S$) is **stationary** in space while the magnetic flux density $\mathbf{B}(\mathbf{r}, t)$ varies with time, the total time derivative moves directly inside the surface integral as a partial derivative:

$$\mathcal{E}_{\text{tr}} = \oint_C \mathbf{E} \cdot d\mathbf{l} = -\iint_S \frac{\partial \mathbf{B}}{\partial t} \cdot d\mathbf{S}$$

This pure time-variation term is called **transformer EMF** (the operating principle of stationary AC power transformers).

### 9.1.4 Motional EMF

When the magnetic field $\mathbf{B}(\mathbf{r})$ is **static** ($\partial \mathbf{B}/\partial t = \mathbf{0}$) while a conductor moves through $\mathbf{B}$ with velocity $\mathbf{u}$, each charge carrier $q$ inside the moving conductor experiences a magnetic Lorentz force $\mathbf{F}_m = q(\mathbf{u} \times \mathbf{B})$. Dividing by $q$ yields the effective **motional electric field** $\mathbf{E}_m = \mathbf{u} \times \mathbf{B}$, giving the **motional (generator) EMF** around closed circuit $C$:

$$\mathcal{E}_m = \oint_C (\mathbf{u} \times \mathbf{B}) \cdot d\mathbf{l}$$

For a straight conductor of length vector $\mathbf{L}$ moving at constant velocity $\mathbf{u}$ perpendicular to uniform $\mathbf{B}$, $\mathcal{E}_m = (\mathbf{u} \times \mathbf{B}) \cdot \mathbf{L} = B L u$.

### 9.1.5 Combined transformer and motional EMF

When a loop moves with velocity $\mathbf{u}$ through a **time-varying** magnetic field $\mathbf{B}(\mathbf{r}, t)$, the total induced EMF is the algebraic sum of both mechanisms:

$$\mathcal{E} = \oint_C \mathbf{E} \cdot d\mathbf{l} = -\iint_S \frac{\partial \mathbf{B}}{\partial t} \cdot d\mathbf{S} + \oint_C (\mathbf{u} \times \mathbf{B}) \cdot d\mathbf{l}$$

### 9.1.6 Maxwell's equation from Faraday's law

Applying Stokes's theorem to the stationary-loop transformer EMF equation $\oint_C \mathbf{E} \cdot d\mathbf{l} = -\iint_S \frac{\partial \mathbf{B}}{\partial t} \cdot d\mathbf{S}$ converts the line integral into a surface integral:

$$\iint_S (\nabla \times \mathbf{E}) \cdot d\mathbf{S} = -\iint_S \frac{\partial \mathbf{B}}{\partial t} \cdot d\mathbf{S}$$

Since this holds for every arbitrary open surface $S$, the integrands must be identical pointwise everywhere, yielding **Faraday's law in differential (point) form** (Maxwell's Faraday equation):

$$\nabla \times \mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t}$$

*(Notice that in time-varying fields,* $\nabla \times \mathbf{E} \ne \mathbf{0}$*, so the dynamic electric field is **non-conservative**!)*

---

## 9.2 Displacement Current

### 9.2.1 Inconsistency of Ampere's law for time-varying fields

In Chapter 7, static Ampere's law read $\nabla \times \mathbf{H} = \mathbf{J}$. Taking the divergence of both sides yields $\nabla \cdot (\nabla \times \mathbf{H}) \equiv 0 = \nabla \cdot \mathbf{J}$. However, by the continuity equation (Chapter 5), time-varying charge distributions satisfy $\nabla \cdot \mathbf{J} = -\frac{\partial \rho_v}{\partial t} \ne 0$, creating a direct mathematical contradiction!

* **Capacitor Charging Paradox (Integral Form):** Consider a parallel-plate capacitor being charged by time-varying current $i(t)$ through a closed Amperian loop $C$ encircling the connecting wire:
  * Choosing a flat cap surface $S_1$ sliced by the wire gives $\oint_C \mathbf{H}\cdot d\mathbf{l} = \iint_{S_1} \mathbf{J}\cdot d\mathbf{S} = i(t)$.
  * Choosing a balloon-shaped cap surface $S_2$ passing *between* the capacitor plates (where conduction current $\mathbf{J} = \mathbf{0}$) gives $\oint_C \mathbf{H}\cdot d\mathbf{l} = \iint_{S_2} \mathbf{J}\cdot d\mathbf{S} = 0$, violating Stokes's theorem!

![Figure 9.2](./assets/Figure-9.2.png)
> *Figure 9.2: Maxwell's capacitor charging paradox showing a single Amperian loop $C$ encircling the charging wire and two spanning cap surfaces: flat surface $S_1$ pierced by conduction current $i_c(t)$ and bulging surface $S_2$ passing through the dielectric gap pierced by displacement current $i_d(t) = \iint_{S_2} (\partial\mathbf{D}/\partial t)\cdot d\mathbf{S}$.*

### 9.2.2 Displacement current density

James Clerk Maxwell (1861) resolved this inconsistency by adding an unknown vector $\mathbf{J}_d$ to static Ampere's law: $\nabla \times \mathbf{H} = \mathbf{J} + \mathbf{J}_d$. Taking the divergence and substituting Gauss's law $\rho_v = \nabla \cdot \mathbf{D}$ into the continuity equation:

$$0 = \nabla \cdot (\nabla \times \mathbf{H}) = \nabla \cdot \mathbf{J} + \nabla \cdot \mathbf{J}_d = -\frac{\partial \rho_v}{\partial t} + \nabla \cdot \mathbf{J}_d = \nabla \cdot \left(-\frac{\partial \mathbf{D}}{\partial t} + \mathbf{J}_d\right)$$

Setting the bracketed term to zero defines Maxwell's **displacement current density** $\mathbf{J}_d$:

$$\mathbf{J}_d \triangleq \frac{\partial \mathbf{D}}{\partial t} \qquad \left[\text{A/m}^2\right]$$

and total **displacement current** $I_d = \iint_S \frac{\partial \mathbf{D}}{\partial t} \cdot d\mathbf{S}$. Although $\mathbf{J}_d$ involves no physical flow of free charge carriers in vacuum, a time-varying electric flux density $\partial \mathbf{D}/\partial t$ produces a magnetic field just like a conduction current!

### 9.2.3 Modified Ampere's law

Adding $\mathbf{J}_d = \partial \mathbf{D}/\partial t$ yields the **Ampere-Maxwell law** in differential and integral forms:

$$\nabla \times \mathbf{H} = \mathbf{J} + \frac{\partial \mathbf{D}}{\partial t} \qquad \Longleftrightarrow \qquad \oint_C \mathbf{H} \cdot d\mathbf{l} = \iint_S \left(\mathbf{J} + \frac{\partial \mathbf{D}}{\partial t}\right) \cdot d\mathbf{S}$$

### 9.2.4 Conduction versus displacement current

In a homogeneous lossy medium with conductivity $\sigma$ and permittivity $\varepsilon$ driven by a sinusoidal field $\mathbf{E}(t) = \mathbf{E}_0 \cos(\omega t)$:

1. **Conduction Current Density:** $\mathbf{J}_c = \sigma\mathbf{E} = \sigma \mathbf{E}_0 \cos(\omega t)$ (in phase with $\mathbf{E}$).
2. **Displacement Current Density:** $\mathbf{J}_d = \frac{\partial (\varepsilon\mathbf{E})}{\partial t} = -\omega\varepsilon \mathbf{E}_0 \sin(\omega t)$ (leads $\mathbf{E}$ by $90^\circ$).
3. **Amplitude Ratio (Loss Tangent):**
   $$\frac{|\mathbf{J}_c|}{|\mathbf{J}_d|} = \frac{\sigma}{\omega\varepsilon} \triangleq \tan\delta$$

### 9.2.5 Capacitor charging example

In a parallel-plate capacitor of plate area $S$, spacing $d$, and capacitance $C = \varepsilon S / d$ connected to voltage $v(t)$, the uniform field between plates is $E(t) = v(t)/d$ and $D(t) = \varepsilon v(t)/d$. Thus, the displacement current crossing the dielectric gap is:

$$i_d(t) = \iint_S \frac{\partial \mathbf{D}}{\partial t} \cdot d\mathbf{S} = S \frac{d}{dt}\left(\frac{\varepsilon v(t)}{d}\right) = \left(\frac{\varepsilon S}{d}\right)\frac{dv}{dt} = C\frac{dv}{dt} = i_c(t)$$

proving that $i_d(t)$ inside the gap equals the wire conduction current $i_c(t)$ identically at every instant!

---

## 9.3 Maxwell's Equations in Final Forms

### 9.3.1 Point (differential) form

The complete set of four differential Maxwell's equations governing all classical macroscopic electromagnetic phenomena at every regular point in space and time is:

$$\begin{aligned}
\nabla \cdot \mathbf{D} &= \rho_v && \text{(Gauss's law for electricity)} \\
\nabla \cdot \mathbf{B} &= 0 && \text{(Gauss's law for magnetism)} \\
\nabla \times \mathbf{E} &= -\frac{\partial \mathbf{B}}{\partial t} && \text{(Faraday's law of induction)} \\
\nabla \times \mathbf{H} &= \mathbf{J} + \frac{\partial \mathbf{D}}{\partial t} && \text{(Ampere-Maxwell circuital law)}
\end{aligned}$$

### 9.3.2 Integral form

Integrating over an arbitrary volume $v$ bounded by closed surface $S$, or an open surface $S$ bounded by closed contour $C$:

$$\begin{aligned}
\oiint_S \mathbf{D} \cdot d\mathbf{S} &= \iiint_v \rho_v\,dv \\
\oiint_S \mathbf{B} \cdot d\mathbf{S} &= 0 \\
\oint_C \mathbf{E} \cdot d\mathbf{l} &= -\frac{d}{dt}\iint_S \mathbf{B} \cdot d\mathbf{S} \\
\oint_C \mathbf{H} \cdot d\mathbf{l} &= \iint_S \mathbf{J} \cdot d\mathbf{S} + \frac{d}{dt}\iint_S \mathbf{D} \cdot d\mathbf{S}
\end{aligned}$$

### 9.3.3 Maxwell's equations for static, time-varying, and harmonic fields

| Equation | General Time-Varying Form | Static Form ($\partial/\partial t = 0$) | Time-Harmonic Phasor Form ($e^{j\omega t}$) |
| :--- | :--- | :--- | :--- |
| **Gauss (Electric)** | $\nabla \cdot \mathbf{D} = \rho_v$ | $\nabla \cdot \mathbf{D} = \rho_v$ | $\nabla \cdot \mathbf{D}_s = \rho_{vs}$ |
| **Gauss (Magnetic)** | $\nabla \cdot \mathbf{B} = 0$ | $\nabla \cdot \mathbf{B} = 0$ | $\nabla \cdot \mathbf{B}_s = 0$ |
| **Faraday** | $\nabla \times \mathbf{E} = -\dfrac{\partial \mathbf{B}}{\partial t}$ | $\nabla \times \mathbf{E} = \mathbf{0}$ | $\nabla \times \mathbf{E}_s = -j\omega\mathbf{B}_s$ |
| **Ampere-Maxwell** | $\nabla \times \mathbf{H} = \mathbf{J} + \dfrac{\partial \mathbf{D}}{\partial t}$ | $\nabla \times \mathbf{H} = \mathbf{J}$ | $\nabla \times \mathbf{H}_s = \mathbf{J}_s + j\omega\mathbf{D}_s$ |

### 9.3.4 Maxwell's equations in free space

In **source-free vacuum** ($\rho_v = 0$, $\mathbf{J} = \mathbf{0}$, $\mathbf{D} = \varepsilon_0\mathbf{E}$, $\mathbf{B} = \mu_0\mathbf{H}$):

$$\nabla \cdot \mathbf{E} = 0, \qquad \nabla \cdot \mathbf{H} = 0, \qquad \nabla \times \mathbf{E} = -\mu_0\frac{\partial \mathbf{H}}{\partial t}, \qquad \nabla \times \mathbf{H} = \varepsilon_0\frac{\partial \mathbf{E}}{\partial t}$$

### 9.3.5 Maxwell's equations in different media

In a **linear, isotropic, homogeneous (LIH) material medium** characterized by $(\varepsilon, \mu, \sigma)$, Maxwell's equations are closed by the three **constitutive relations**:

$$\mathbf{D} = \varepsilon \mathbf{E}, \qquad \mathbf{B} = \mu \mathbf{H}, \qquad \mathbf{J} = \mathbf{J}_{\text{imp}} + \sigma\mathbf{E}$$

where $\mathbf{J}_{\text{imp}}$ represents impressed external source currents and $\sigma\mathbf{E}$ represents induced ohmic conduction currents.

### 9.3.6 Physical significance of each equation

1. **$\nabla \cdot \mathbf{D} = \rho_v$:** Electric charges are scalar sources and sinks of electric flux lines.
2. **$\nabla \cdot \mathbf{B} = 0$:** Isolated magnetic monopoles do not exist; magnetic flux lines always close upon themselves.
3. **$\nabla \times \mathbf{E} = -\partial\mathbf{B}/\partial t$:** A time-varying magnetic field induces a circulating electric field.
4. **$\nabla \times \mathbf{H} = \mathbf{J} + \partial\mathbf{D}/\partial t$:** Both moving charges ($\mathbf{J}$) and time-varying electric fields ($\partial\mathbf{D}/\partial t$) generate circulating magnetic fields.

---

## 9.4 Time-Varying Potentials

### 9.4.1 Scalar and vector potentials

1. Since $\nabla \cdot \mathbf{B} = 0$ still holds identically in dynamic fields, we retain the magnetic vector potential definition:
   $$\mathbf{B} = \nabla \times \mathbf{A}$$
2. Substituting $\mathbf{B} = \nabla \times \mathbf{A}$ into Faraday's law $\nabla \times \mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t}$ gives:
   $$\nabla \times \left(\mathbf{E} + \frac{\partial \mathbf{A}}{\partial t}\right) = \mathbf{0}$$
3. Because any curl-free vector field can be written as the negative gradient of a scalar potential $V(\mathbf{r}, t)$ ($\nabla \times (-\nabla V) \equiv \mathbf{0}$), the dynamic electric field is:
   $$\mathbf{E} = -\nabla V - \frac{\partial \mathbf{A}}{\partial t}$$

### 9.4.2 Lorenz gauge condition

Substituting $\mathbf{B} = \nabla \times \mathbf{A}$ and $\mathbf{E} = -\nabla V - \frac{\partial \mathbf{A}}{\partial t}$ into $\nabla \cdot \mathbf{D} = \rho_v$ and $\nabla \times \mathbf{H} = \mathbf{J} + \frac{\partial \mathbf{D}}{\partial t}$ in a lossless LIH medium ($\varepsilon, \mu$) gives:

$$\nabla^2 V + \frac{\partial}{\partial t}(\nabla \cdot \mathbf{A}) = -\frac{\rho_v}{\varepsilon}$$

$$\nabla^2 \mathbf{A} - \mu\varepsilon\frac{\partial^2 \mathbf{A}}{\partial t^2} - \nabla\left(\nabla \cdot \mathbf{A} + \mu\varepsilon\frac{\partial V}{\partial t}\right) = -\mu\mathbf{J}$$

To decouple $V$ and $\mathbf{A}$ cleanly into symmetric wave equations, we impose the **Lorenz gauge condition** (named after Ludvig Lorenz):

$$\nabla \cdot \mathbf{A} = -\mu\varepsilon\frac{\partial V}{\partial t}$$

### 9.4.3 Wave equations for potentials

Under the Lorenz gauge condition, the coupled potential equations simplify into two uncoupled **inhomogeneous wave equations** (with wave speed $v = 1/\sqrt{\mu\varepsilon}$):

$$\nabla^2 V - \mu\varepsilon\frac{\partial^2 V}{\partial t^2} = -\frac{\rho_v}{\varepsilon}, \qquad \nabla^2 \mathbf{A} - \mu\varepsilon\frac{\partial^2 \mathbf{A}}{\partial t^2} = -\mu\mathbf{J}$$

### 9.4.4 Retarded potentials

Because electromagnetic disturbances propagate at finite speed $v = 1/\sqrt{\mu\varepsilon}$, the potentials observed at field point $\mathbf{r}$ at present time $t$ are determined by the source densities $\rho_v$ and $\mathbf{J}$ at source point $\mathbf{r}'$ evaluated at the earlier **retarded time** $t_r = t - \frac{|\mathbf{r} - \mathbf{r}'|}{v}$:

$$V(\mathbf{r}, t) = \frac{1}{4\pi\varepsilon} \iiint_{v'} \frac{\rho_v\!\left(\mathbf{r}',\, t - \dfrac{|\mathbf{r} - \mathbf{r}'|}{v}\right)}{|\mathbf{r} - \mathbf{r}'|}\,dv', \qquad \mathbf{A}(\mathbf{r}, t) = \frac{\mu}{4\pi} \iiint_{v'} \frac{\mathbf{J}\!\left(\mathbf{r}',\, t - \dfrac{|\mathbf{r} - \mathbf{r}'|}{v}\right)}{|\mathbf{r} - \mathbf{r}'|}\,dv'$$

> [!important] Key Fact
> **Foundation of Antenna Radiation:** Retarded potentials are the exact bridge between static field theory and Chapter 15 (Antenna Fundamentals): replacing $t$ by $t - R/v$ introduces the phase factor $e^{-j\beta R}$ in phasor form, which produces radiating far-field waves!

---


![Figure 9.5](./assets/Figure-9.5.png)
> *Figure 9.5: Time-varying scalar potential $V(\mathbf{r}, t)$ and magnetic vector potential $\mathbf{A}(\mathbf{r}, t)$ illustrating retarded propagation delay $t - R/c$.*

## 9.5 Time-Harmonic Fields

### 9.5.1 Phasors in electromagnetics

When sources oscillate sinusoidally at a single angular frequency $\omega = 2\pi f$ (steady-state AC / RF / microwave excitation), any real instantaneous vector field $\mathbf{E}(\mathbf{r}, t)$ is represented via a complex spatial **phasor** $\mathbf{E}_s(\mathbf{r})$ using the cosine reference convention:

$$\mathbf{E}(\mathbf{r}, t) = \operatorname{Re}\Big\{\mathbf{E}_s(\mathbf{r})\,e^{j\omega t}\Big\}$$

Differentiation with respect to time maps algebraically to multiplication by $j\omega$:

$$\frac{\partial}{\partial t} \longleftrightarrow j\omega, \qquad \frac{\partial^2}{\partial t^2} \longleftrightarrow -\omega^2$$

### 9.5.2 Maxwell's equations in phasor form

Replacing $\partial/\partial t \to j\omega$ in a linear medium ($\mathbf{D}_s = \varepsilon\mathbf{E}_s$, $\mathbf{B}_s = \mu\mathbf{H}_s$, $\mathbf{J}_s = \sigma\mathbf{E}_s$) eliminates time $t$ completely:

$$\nabla \cdot \mathbf{D}_s = \rho_{vs}, \qquad \nabla \cdot \mathbf{B}_s = 0, \qquad \nabla \times \mathbf{E}_s = -j\omega\mu\mathbf{H}_s, \qquad \nabla \times \mathbf{H}_s = (\sigma + j\omega\varepsilon)\mathbf{E}_s$$

### 9.5.3 Complex permittivity

Grouping the conduction and displacement terms in the phasor Ampere-Maxwell equation:

$$\nabla \times \mathbf{H}_s = (\sigma + j\omega\varepsilon)\mathbf{E}_s = j\omega\left(\varepsilon - j\frac{\sigma}{\omega}\right)\mathbf{E}_s = j\omega\varepsilon_c \mathbf{E}_s$$

defines the **complex permittivity** $\varepsilon_c$ (accounting for both dielectric polarization storage and ohmic/dielectric loss):

$$\varepsilon_c \triangleq \varepsilon' - j\varepsilon'' = \varepsilon - j\frac{\sigma}{\omega}$$

where $\varepsilon' = \varepsilon$ governs reactive energy storage and $\varepsilon'' = \sigma/\omega$ (plus high-frequency dipolar relaxation loss $\varepsilon_d''$) governs power dissipation.

### 9.5.4 Loss tangent

The **loss tangent** $\tan\delta$ (or $\tan\theta_d$) of a medium at frequency $\omega$ is the ratio of the imaginary (loss) part of $\varepsilon_c$ to its real (storage) part—equivalently, the ratio of conduction current amplitude to displacement current amplitude:

$$\tan\delta \triangleq \frac{\varepsilon''}{\varepsilon'} = \frac{\sigma}{\omega\varepsilon}$$

![Figure 9.3](./assets/Figure-9.3.png)
> *Figure 9.3: Phasor diagram in the complex current-density plane showing electric field $\mathbf{E}_s$, conduction current density $\mathbf{J}_{cs} = \sigma\mathbf{E}_s$, displacement current density $\mathbf{J}_{ds} = j\omega\varepsilon\mathbf{E}_s$ leading by $90^\circ$, total current density $\mathbf{J}_{\text{total},s}$, and loss angle $\delta$ ($\tan\delta = \sigma / \omega\varepsilon$).*

### 9.5.5 Classification of media: lossless, low-loss, good conductor

| Medium Classification | Criterion on $\tan\delta = \dfrac{\sigma}{\omega\varepsilon}$ | Dominant Current | Physical Examples |
| :--- | :--- | :--- | :--- |
| **Lossless Dielectric** | $\sigma = 0 \implies \tan\delta = 0$ | Pure displacement current ($\mathbf{J}_d \gg \mathbf{J}_c$) | Free space, air, ideal PTFE (Teflon) |
| **Low-Loss Dielectric** | $\dfrac{\sigma}{\omega\varepsilon} \ll 1$ ($\tan\delta < 0.01$) | Displacement current dominates with slight attenuation | Low-loss RF substrates (Rogers), dry glass, polyethylene |
| **Quasi-Conductor / Lossy Medium** | $\dfrac{\sigma}{\omega\varepsilon} \sim 1$ | Comparable conduction and displacement currents | Seawater at MHz, wet soil, biological tissue |
| **Good Conductor** | $\dfrac{\sigma}{\omega\varepsilon} \gg 1$ ($\tan\delta > 100$) | Conduction current dominates ($\mathbf{J}_c \gg \mathbf{J}_d$) | Copper, silver, gold, aluminum from DC through microwave |

---

## 9.6 Boundary Conditions for Time-Varying Fields

Applying the integral Maxwell equations to an infinitesimal loop and pillbox across the interface between **Medium 1** and **Medium 2** (with unit normal $\mathbf{a}_{n21}$ pointing from Medium 2 into Medium 1) shows that the time-derivative terms $\frac{\partial\mathbf{B}}{\partial t}\Delta S$ and $\frac{\partial\mathbf{D}}{\partial t}\Delta S$ vanish as $\Delta h \to 0$. Thus, **time-varying boundary conditions have the exact same mathematical form as static boundary conditions!**

### 9.6.1 Dielectric-dielectric interface

Across a source-free boundary ($\rho_S = 0$, $\mathbf{K} = \mathbf{0}$) between two dielectrics $(\varepsilon_1, \mu_1)$ and $(\varepsilon_2, \mu_2)$:

$$E_{1t} = E_{2t}, \qquad H_{1t} = H_{2t}, \qquad D_{1n} = D_{2n}, \qquad B_{1n} = B_{2n}$$

### 9.6.2 Dielectric-conductor interface

Across an interface between dielectric Medium 1 and a finite-conductivity conductor Medium 2 ($\sigma_2 < \infty$), no ideal surface current sheet can exist ($\mathbf{K} = \mathbf{0}$), so $E_{1t} = E_{2t}$, $H_{1t} = H_{2t}$, $B_{1n} = B_{2n}$, and $D_{1n} - D_{2n} = \rho_S$.

### 9.6.3 Perfect conductor boundary

Inside a **Perfect Electric Conductor (PEC)** ($\sigma_2 \to \infty$), all time-varying fields vanish identically ($\mathbf{E}_2 = \mathbf{0}$, $\mathbf{H}_2 = \mathbf{0}$, $\mathbf{D}_2 = \mathbf{0}$, $\mathbf{B}_2 = \mathbf{0}$), while a finite surface current density $\mathbf{K}$ and surface charge density $\rho_S$ are supported on the PEC surface:

$$\mathbf{a}_n \times \mathbf{E}_1 = \mathbf{0} \ (E_{1t} = 0), \qquad \mathbf{a}_n \times \mathbf{H}_1 = \mathbf{K} \ (H_{1t} = K), \qquad \mathbf{a}_n \cdot \mathbf{D}_1 = \rho_S \ (D_{1n} = \rho_S), \qquad \mathbf{a}_n \cdot \mathbf{B}_1 = 0 \ (B_{1n} = 0)$$

where $\mathbf{a}_n$ points outward from the PEC into Medium 1.

### 9.6.4 Summary table of boundary conditions

| Field Component | General Interface (with $\rho_S, \mathbf{K}$) | Source-Free Dielectric Interface ($\rho_S = 0, \mathbf{K} = \mathbf{0}$) | Perfect Electric Conductor (PEC, Medium 2) |
| :--- | :--- | :--- | :--- |
| **Tangential $\mathbf{E}$** | $\mathbf{a}_{n21} \times (\mathbf{E}_1 - \mathbf{E}_2) = \mathbf{0}$ | $E_{1t} = E_{2t}$ | $E_{1t} = 0$ |
| **Tangential $\mathbf{H}$** | $\mathbf{a}_{n21} \times (\mathbf{H}_1 - \mathbf{H}_2) = \mathbf{K}$ | $H_{1t} = H_{2t}$ | $\mathbf{a}_n \times \mathbf{H}_1 = \mathbf{K}$ |
| **Normal $\mathbf{D}$** | $\mathbf{a}_{n21} \cdot (\mathbf{D}_1 - \mathbf{D}_2) = \rho_S$ | $\varepsilon_1 E_{1n} = \varepsilon_2 E_{2n}$ | $D_{1n} = \rho_S$ |
| **Normal $\mathbf{B}$** | $\mathbf{a}_{n21} \cdot (\mathbf{B}_1 - \mathbf{B}_2) = 0$ | $\mu_1 H_{1n} = \mu_2 H_{2n}$ | $B_{1n} = 0$ |

---


![Figure 9.6](./assets/Figure-9.6.png)
> *Figure 9.6: Time-varying electromagnetic boundary conditions across a two-medium interface carrying surface charge $\rho_s$ and surface current $\mathbf{J}_s$.*

## 9.7 Poynting Theorem

### 9.7.1 Power and energy in electromagnetic fields

Electromagnetic waves carry energy through space from transmitting sources to distant receivers. **Poynting's theorem** is the exact electromagnetic statement of **conservation of energy**.

### 9.7.2 Poynting vector

The instantaneous **Poynting vector** $\boldsymbol{\mathcal{P}}$ (or $\mathbf{S}$, SI unit: $\text{W/m}^2$) is defined as the cross product of the instantaneous electric field intensity $\mathbf{E}$ and magnetic field intensity $\mathbf{H}$:

$$\boldsymbol{\mathcal{P}}(\mathbf{r}, t) \triangleq \mathbf{E}(\mathbf{r}, t) \times \mathbf{H}(\mathbf{r}, t) \qquad \left[\text{W/m}^2\right]$$

* **Physical Meaning:** $\boldsymbol{\mathcal{P}}$ represents the **instantaneous electromagnetic power density (power flux per unit area)**, and its direction $\mathbf{E} \times \mathbf{H}$ gives the **direction of wave propagation and energy flow**.

### 9.7.3 Poynting theorem derivation

1. Begin with the vector divergence identity $\nabla \cdot (\mathbf{E} \times \mathbf{H}) = \mathbf{H} \cdot (\nabla \times \mathbf{E}) - \mathbf{E} \cdot (\nabla \times \mathbf{H})$.
2. Substitute Maxwell's two curl equations $\nabla \times \mathbf{E} = -\dfrac{\partial \mathbf{B}}{\partial t}$ and $\nabla \times \mathbf{H} = \mathbf{J} + \dfrac{\partial \mathbf{D}}{\partial t}$:
   $$\nabla \cdot (\mathbf{E} \times \mathbf{H}) = -\mathbf{H} \cdot \frac{\partial \mathbf{B}}{\partial t} - \mathbf{E} \cdot \frac{\partial \mathbf{D}}{\partial t} - \mathbf{E} \cdot \mathbf{J}$$
3. In a linear medium ($\mathbf{D} = \varepsilon\mathbf{E}$, $\mathbf{B} = \mu\mathbf{H}$, $\mathbf{J} = \sigma\mathbf{E}$), $\mathbf{E} \cdot \frac{\partial \mathbf{D}}{\partial t} = \frac{\partial}{\partial t}\left(\frac{1}{2}\varepsilon E^2\right) = \frac{\partial w_E}{\partial t}$ and $\mathbf{H} \cdot \frac{\partial \mathbf{B}}{\partial t} = \frac{\partial}{\partial t}\left(\frac{1}{2}\mu H^2\right) = \frac{\partial w_M}{\partial t}$.
4. Integrating over an arbitrary closed volume $v$ bounded by surface $S$ and applying Gauss's Divergence Theorem yields **Poynting's Theorem**:
   $$\underbrace{\oiint_S (\mathbf{E} \times \mathbf{H}) \cdot d\mathbf{S}}_{\text{Net power leaving } v} = -\underbrace{\frac{\partial}{\partial t} \iiint_v \left(\frac{1}{2}\varepsilon E^2 + \frac{1}{2}\mu H^2\right) dv}_{\text{Rate of decrease of stored EM energy}} - \underbrace{\iiint_v \sigma E^2\,dv}_{\text{Ohmic power dissipated}}$$

![Figure 9.4](./assets/Figure-9.4.png)
> *Figure 9.4: Control volume $v$ bounded by closed surface $S$ illustrating Poynting's theorem: net outward electromagnetic power flux $\oiint_S (\mathbf{E} \times \mathbf{H}) \cdot d\mathbf{S}$ balances the rate of decrease of stored electric and magnetic energy $(w_E + w_M)$ minus internal ohmic dissipation $\iiint_v \sigma E^2\,dv$.*

### 9.7.4 Complex Poynting vector

For time-harmonic phasor fields $\mathbf{E}_s$ and $\mathbf{H}_s$, the **complex Poynting vector** $\mathbf{S}_c$ is defined as:

$$\mathbf{S}_c \triangleq \frac{1}{2} \left(\mathbf{E}_s \times \mathbf{H}_s^*\right) \qquad \left[\text{W/m}^2\right]$$

where $\mathbf{H}_s^*$ is the complex conjugate of $\mathbf{H}_s$.

### 9.7.5 Average power density

Using the phasor identity $\operatorname{Re}\{\mathbf{A}e^{j\omega t}\} \times \operatorname{Re}\{\mathbf{B}e^{j\omega t}\} = \frac{1}{2}\operatorname{Re}\{\mathbf{A} \times \mathbf{B}^*\} + \frac{1}{2}\operatorname{Re}\{\mathbf{A} \times \mathbf{B}\,e^{j2\omega t}\}$, the $2\omega$ double-frequency term averages to zero over one full period $T = 2\pi/\omega$, yielding the **time-average Poynting vector (average power density)** $\mathbf{S}_{\text{avg}}$:

$$\mathbf{S}_{\text{avg}} = \langle \boldsymbol{\mathcal{P}}(t) \rangle = \frac{1}{2} \operatorname{Re}\Big\{\mathbf{E}_s \times \mathbf{H}_s^*\Big\} = \operatorname{Re}\{\mathbf{S}_c\} \qquad \left[\text{W/m}^2\right]$$

while the imaginary part $\operatorname{Im}\{\mathbf{S}_c\} = \frac{1}{2}\operatorname{Im}\{\mathbf{E}_s \times \mathbf{H}_s^*\}$ represents **reactive power flux density** oscillating back and forth without net average transfer.

### 9.7.6 Power loss in a conductor

When an electromagnetic wave grazes the surface $S$ of an imperfect conductor of surface resistance $R_s = \sqrt{\frac{\omega\mu}{2\sigma}}$ carrying tangential magnetic field phasor $\mathbf{H}_{ts}$, the time-average power dissipated as heat inside the conductor is:

$$P_{\text{loss}} = \iint_S \mathbf{S}_{\text{avg}} \cdot d\mathbf{S} = \frac{1}{2} R_s \iint_S |\mathbf{H}_{ts}|^2\,dS \qquad \left[\text{W}\right]$$

---

## 9.8 Duality and Reciprocity

### 9.8.1 Electric and magnetic duality

Comparing Maxwell's equations with both electric sources $(\rho_v, \mathbf{J})$ and fictitious magnetic sources $(\rho_{mv}, \mathbf{M}_i)$ reveals a complete **mathematical symmetry (duality)**: any valid theorem or field solution in electromagnetics transforms immediately into a dual solution under the simultaneous substitutions:

| Electric Quantity | Dual Magnetic Quantity | Electric Quantity | Dual Magnetic Quantity |
| :--- | :--- | :--- | :--- |
| $\mathbf{E}$ | $\mathbf{H}$ | $\varepsilon$ | $\mu$ |
| $\mathbf{H}$ | $-\mathbf{E}$ | $\mu$ | $\varepsilon$ |
| $\mathbf{D}$ | $\mathbf{B}$ | $\rho_v$ | $\rho_{mv}$ |
| $\mathbf{B}$ | $-\mathbf{D}$ | $\mathbf{J}$ | $\mathbf{M}_i$ |
| $\eta = \sqrt{\mu/\varepsilon}$ | $1/\eta = \sqrt{\varepsilon/\mu}$ | $\beta = \omega\sqrt{\mu\varepsilon}$ | $\beta = \omega\sqrt{\mu\varepsilon}$ |

*(For example, duality directly converts the radiation fields of an electric Hertzian dipole into those of a small magnetic loop antenna in Chapter 16!)*

### 9.8.2 Equivalence principle

**Love's Field Equivalence Principle (Huygens's Principle in Electromagnetics):** The electromagnetic fields $(\mathbf{E}, \mathbf{H})$ outside an arbitrary closed surface $S$ enclosing all original sources are **unchanged** if the interior sources are removed and replaced on $S$ by fictitious **equivalent electric surface current** $\mathbf{J}_s = \mathbf{a}_n \times \mathbf{H}$ and **equivalent magnetic surface current** $\mathbf{M}_s = -\mathbf{a}_n \times \mathbf{E}$ (producing null fields inside $S$). This principle is the foundation for analyzing aperture, horn, and reflector antennas (Chapter 18).

### 9.8.3 Lorentz reciprocity theorem

Consider two independent time-harmonic source sets $(\mathbf{J}_1, \mathbf{M}_1)$ producing fields $(\mathbf{E}_1, \mathbf{H}_1)$ and $(\mathbf{J}_2, \mathbf{M}_2)$ producing fields $(\mathbf{E}_2, \mathbf{H}_2)$ at the same frequency $\omega$ in a **linear, isotropic medium** (where $[\varepsilon]$ and $[\mu]$ are symmetric tensors; excludes magnetized ferrites/plasmas). Expanding $\nabla \cdot (\mathbf{E}_1 \times \mathbf{H}_2 - \mathbf{E}_2 \times \mathbf{H}_1)$ and integrating over volume $v$ bounded by $S$ yields the **Lorentz Reciprocity Theorem**:

$$\oiint_S (\mathbf{E}_1 \times \mathbf{H}_2 - \mathbf{E}_2 \times \mathbf{H}_1) \cdot d\mathbf{S} = \iiint_v \Big(\mathbf{E}_2 \cdot \mathbf{J}_1 - \mathbf{H}_2 \cdot \mathbf{M}_1 - \mathbf{E}_1 \cdot \mathbf{J}_2 + \mathbf{H}_1 \cdot \mathbf{M}_2\Big)\,dv$$

When $S$ expands to infinity (where radiation fields obey the Sommerfeld radiation condition so the surface integral vanishes), the volume **reaction** integrals are equal:

$$\iiint_v (\mathbf{E}_1 \cdot \mathbf{J}_2 - \mathbf{H}_1 \cdot \mathbf{M}_2)\,dv = \iiint_v (\mathbf{E}_2 \cdot \mathbf{J}_1 - \mathbf{H}_2 \cdot \mathbf{M}_1)\,dv$$

* **Consequence:** A reciprocal antenna has the **exact same radiation pattern, directivity, and input impedance** whether operating as a transmitter or as a receiver!

### 9.8.4 Uniqueness theorem for time-varying fields

**Statement:** The time-varying electromagnetic field $(\mathbf{E}, \mathbf{H})$ inside a lossy region $v$ ($\sigma > 0$) bounded by closed surface $S$ is **uniquely determined** at all times $t > 0$ by:
1. The initial field distributions $\mathbf{E}(\mathbf{r}, 0)$ and $\mathbf{H}(\mathbf{r}, 0)$ throughout $v$ at $t = 0$,
2. The interior impressed sources $\mathbf{J}(\mathbf{r}, t)$ throughout $v$, and
3. Either the **tangential electric field** $\mathbf{E}_t$ on $S$, or the **tangential magnetic field** $\mathbf{H}_t$ on $S$, or $\mathbf{E}_t$ on $S_1$ and $\mathbf{H}_t$ on $S_2$ ($S = S_1 \cup S_2$).

---

![Figure 9.7](./assets/Figure-9.7.png)
> *Figure 9.7: Electromagnetic duality mapping ($\mathbf{E} \leftrightarrow \mathbf{H}$, $\varepsilon \leftrightarrow \mu$) and two-source reciprocity theorem.*


[[INDEX|← Syllabus]] | [[08-Magnetic-Forces-Materials-and-Devices|← Previous]] | [[10-Electromagnetic-Wave-Propagation|Next →]]