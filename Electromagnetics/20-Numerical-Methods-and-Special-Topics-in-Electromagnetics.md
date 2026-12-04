---
subject: "Electromagnetics and Antenna Theory"
topic: 20
status: figures-pending
tags:
  - ec
  - electromagnetics
---

[[INDEX|← Syllabus]] | [[19-Radio-Wave-Propagation|← Previous]] | [[INDEX|Syllabus →]] | [[CHEATSHEET|Cheat Sheet]]

# 20. Numerical Methods and Special Topics in Electromagnetics

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Numerical Methods and Special Topics))
    Computational Electromagnetics
      Need for Numerical Methods
      Classification of CEM Methods
    Finite Difference Methods
      Finite-Difference Approximations
      FDTD Formulation
      Yee Grid and CFL Stability Condition
      Absorbing Boundary Conditions
    Method of Moments
      Integral Equation Formulation
      Basis and Testing Functions
      Wire Antenna Applications
    Finite Element Method
      Variational Formulation
      Elements and Shape Functions
      Matrix Assembly and Solution
    EMC and Radiation Hazards
      EMI Sources Coupling Shielding Grounding Filtering
      EMC Standards Overview
      Specific Absorption Rate SAR and Exposure Limits
```

---

## 20.1 Introduction to Computational Electromagnetics

Analytical closed-form solutions to Maxwell's equations (such as separation of variables, image theory, and canonical Green's functions) exist only for highly idealized geometries—infinite planes, spheres, circular cylinders, and rectangular waveguides. Real-world engineering structures such as smartphones, multilayer PCBs, aircraft airframes, phased-array radomes, and human head phantoms involve complex three-dimensional boundaries and inhomogeneous, dispersive, or anisotropic media that require **Computational Electromagnetics (CEM)**.

### 20.1.1 Need for numerical methods

1. **Arbitrary Geometric Complexity:** Modern antennas, microwave circuits, and scattering targets combine curved metallic surfaces, thin dielectric substrates, slots, vias, and finite ground planes where analytical boundary matching is impossible.
2. **Inhomogeneous & Nonlinear Materials:** Multi-dielectric stacks, magnetized ferrites, biological tissues ($\varepsilon_r(\omega), \sigma(\omega)$), and graded-index structures vary point-by-point in space and frequency.
3. **Full-Wave Coupling & Parasitics:** At RF, microwave, and high-speed digital frequencies, radiation, surface waves, fringing fields, and mutual coupling cannot be captured by lumped-element circuit approximations alone.
4. **Virtual Prototyping:** Full-wave CEM simulation predicts $S$-parameters, radiation patterns, near-field hotspots, and Electromagnetic Interference (EMI) prior to costly hardware fabrication.

### 20.1.2 Classification of methods

Computational electromagnetics solvers are classified by **domain** (time vs. frequency), **formulation** (differential PDE vs. integral equation vs. high-frequency asymptotic), and **discretization** (volumetric mesh vs. surface mesh):

| CEM Methodology | Governing Equation & Domain | Spatial Discretization | Matrix Structure | Best-Suited Engineering Applications |
| :--- | :--- | :--- | :--- | :--- |
| **Finite-Difference Time-Domain (FDTD)** | Maxwell's curl PDEs in **Time Domain** | Structured 3D Cartesian **Yee grid** (volumetric) | **Explicit** time-stepping (matrix-free leapfrog) | Wideband transient pulses, bio-EM / SAR, inhomogeneous media, GPR |
| **Method of Moments (MoM)** | Electric/Magnetic Field **Integral Equations (EFIE/MFIE)** in Frequency Domain | **Surface / wire segments** only (plus free-space Green's function) | **Dense**, complex $N \times N$ matrix | Wire antennas, planar microstrip circuits, open-region scattering (RCS) |
| **Finite Element Method (FEM)** | Vector Helmholtz PDE via **Variational / Weak Form** in Frequency Domain | Unstructured **tetrahedral / triangular** mesh (volumetric) | **Sparse**, banded $N \times N$ matrix | Curved 3D cavities, waveguide transitions, inhomogeneous microwave devices |
| **High-Frequency Asymptotics (GO, PO, UTD)** | Ray optics & edge diffraction ($D \gg \lambda$) | Surface facets, ray paths, and diffracting wedges | Ray-tracing / surface integration (no full-wave matrix) | Electrically huge platforms ($D > 50\lambda$): aircraft/ship RCS, sited antennas |

```mermaid
flowchart TD
    CEM["Computational Electromagnetics (CEM) Solvers"]
    CEM --> FW["Full-Wave Maxwell Solvers (Exact Physics)"]
    CEM --> HF["High-Frequency Asymptotic Methods (D >> lambda)"]
    FW --> DE["Differential Equation Solvers (Volumetric Mesh)"]
    FW --> IE["Integral Equation Solvers (Surface / Wire Mesh)"]
    DE --> FDTD["FDTD (Time Domain, Structured Yee Grid, Explicit)"]
    DE --> FEM["FEM (Frequency Domain, Unstructured Tetrahedra, Sparse Matrix)"]
    IE --> MOM["MoM (Frequency Domain, Green's Function, Dense Matrix)"]
    HF --> RAY["Geometrical Optics (GO), Physical Optics (PO), UTD"]
```

![Figure 20.1](./assets/Figure-20.1.png)
> *Figure 20.1: Classification hierarchy of Computational Electromagnetics (CEM) methods comparing Full-Wave Differential methods (FDTD, FEM), Full-Wave Integral methods (MoM), and High-Frequency Asymptotic methods (GO, PO, UTD) across electrical size $D/\lambda$ and geometric/material complexity.*

---

## 20.2 Finite Difference Methods

### 20.2.1 Finite-difference approximations

Finite-difference methods replace continuous partial derivatives with algebraic difference quotients evaluated at discrete grid points $x_i = i\,\Delta x$ and time steps $t^n = n\,\Delta t$. Expanding a smooth function $f(x)$ forward and backward around $x_i$ via Taylor's theorem:

$$f(x_i + \Delta x) = f(x_i) + \Delta x\,f'(x_i) + \frac{(\Delta x)^2}{2!}f''(x_i) + \frac{(\Delta x)^3}{3!}f'''(x_i) + \mathcal{O}(\Delta x^4)$$

$$f(x_i - \Delta x) = f(x_i) - \Delta x\,f'(x_i) + \frac{(\Delta x)^2}{2!}f''(x_i) - \frac{(\Delta x)^3}{3!}f'''(x_i) + \mathcal{O}(\Delta x^4)$$

1. **Forward Difference (1st-order accurate, $\mathcal{O}(\Delta x)$):**
   $$\frac{\partial f}{\partial x}\bigg|_{x_i} = \frac{f(x_i + \Delta x) - f(x_i)}{\Delta x} + \mathcal{O}(\Delta x)$$
2. **Backward Difference (1st-order accurate, $\mathcal{O}(\Delta x)$):**
   $$\frac{\partial f}{\partial x}\bigg|_{x_i} = \frac{f(x_i) - f(x_i - \Delta x)}{\Delta x} + \mathcal{O}(\Delta x)$$
3. **Central Difference (2nd-order accurate, $\mathcal{O}(\Delta x^2)$):** Subtracting the backward expansion from the forward expansion cancels all even-order error terms:
   $$\frac{\partial f}{\partial x}\bigg|_{x_i} = \frac{f(x_i + \Delta x) - f(x_i - \Delta x)}{2\,\Delta x} + \mathcal{O}(\Delta x^2)$$
   *(Evaluated at half-grid spacing $\pm \Delta x / 2$, central differencing achieves **second-order accuracy** over a single cell width $\Delta x$: $\frac{\partial f}{\partial x}\big|_{x_i} \approx \frac{f(x_{i+1/2}) - f(x_{i-1/2})}{\Delta x}$.)*
4. **Second-Order Central Derivative ($\mathcal{O}(\Delta x^2)$):** Adding the forward and backward expansions yields:
   $$\frac{\partial^2 f}{\partial x^2}\bigg|_{x_i} = \frac{f(x_i + \Delta x) - 2 f(x_i) + f(x_i - \Delta x)}{(\Delta x)^2} + \mathcal{O}(\Delta x^2)$$

### 20.2.2 Finite-difference time-domain (FDTD) method

Introduced by Kane S. Yee (1966), the **Finite-Difference Time-Domain (FDTD)** method solves Maxwell's two time-dependent curl equations directly in the time domain without forming matrices:

$$\nabla \times \mathbf{E} = -\mu\frac{\partial \mathbf{H}}{\partial t}, \qquad \nabla \times \mathbf{H} = \sigma\mathbf{E} + \varepsilon\frac{\partial \mathbf{E}}{\partial t}$$

**1D FDTD Leapfrog Update Equations Derivation:**
Consider a $z$-propagating TEM wave with $E_x(z, t)$ and $H_y(z, t)$ in a lossless medium ($\sigma = 0$), governed by $\frac{\partial E_x}{\partial z} = -\mu\frac{\partial H_y}{\partial t}$ and $\frac{\partial H_y}{\partial z} = -\varepsilon\frac{\partial E_x}{\partial t}$. Interleaving $E_x$ at integer space-time indices $(k, n)$ and $H_y$ at half-integer indices $(k + \frac{1}{2}, n + \frac{1}{2})$ and applying second-order central differences in both space and time yields:

$$H_y^{n+1/2}\!\left(k + \frac{1}{2}\right) = H_y^{n-1/2}\!\left(k + \frac{1}{2}\right) - \frac{\Delta t}{\mu\,\Delta z}\Big[E_x^n(k + 1) - E_x^n(k)\Big]$$

$$E_x^{n+1}(k) = E_x^n(k) - \frac{\Delta t}{\varepsilon\,\Delta z}\left[H_y^{n+1/2}\!\left(k + \frac{1}{2}\right) - H_y^{n+1/2}\!\left(k - \frac{1}{2}\right)\right]$$

* **Explicit Leapfrog Time-Stepping:** Future $\mathbf{H}$ values at $(n + \frac{1}{2})\Delta t$ are computed solely from past $\mathbf{H}$ at $(n - \frac{1}{2})\Delta t$ and known $\mathbf{E}$ at $n\,\Delta t$; next, future $\mathbf{E}$ values at $(n + 1)\Delta t$ are computed from past $\mathbf{E}$ at $n\,\Delta t$ and the newly updated $\mathbf{H}$ at $(n + \frac{1}{2})\Delta t$.

### 20.2.3 Yee grid and stability condition

1. **Three-Dimensional Yee Lattice Cell:**
   * In 3D space $(\Delta x \times \Delta y \times \Delta z)$, Yee positioned the three **electric field components ($E_x, E_y, E_z$) along the centers of the cell edges** and the three **magnetic field components ($H_x, H_y, H_z$) perpendicular to the centers of the cell faces**.
   * Every $\mathbf{E}$-component is surrounded by a circulating loop of four $\mathbf{H}$-components (satisfying Ampere-Maxwell's integral law), and every $\mathbf{H}$-component is surrounded by four $\mathbf{E}$-components (satisfying Faraday's integral law), automatically enforcing $\nabla \cdot \mathbf{B} = 0$ and $\nabla \cdot \mathbf{D} = 0$ in source-free cells!
2. **Spatial Dispersion Accuracy Rule:** To prevent numerical phase-velocity error (grid dispersion), cell dimensions must be much smaller than the shortest wavelength in the highest-permittivity medium:
   $$\Delta x, \Delta y, \Delta z \le \frac{\lambda_{\min}}{10}\text{ to }\frac{\lambda_{\min}}{20}$$
3. **Courant-Friedrichs-Lewy (CFL) Stability Condition:** Because information in an explicit FDTD update can advance by at most one grid cell per time step $\Delta t$, the time step $\Delta t$ must be bounded so numerical propagation speed exceeds the physical wave speed $v_{\max} = c_0 / \sqrt{\mu_{r,\min}\varepsilon_{r,\min}}$:
   $$\Delta t \le \frac{1}{v_{\max}\sqrt{\dfrac{1}{(\Delta x)^2} + \dfrac{1}{(\Delta y)^2} + \dfrac{1}{(\Delta z)^2}}} \qquad \xrightarrow{\Delta x = \Delta y = \Delta z = \Delta} \qquad \Delta t \le \frac{\Delta}{v_{\max}\sqrt{3}} \quad (\text{3D CFL limit})$$

> [!warning] Common Pitfall
> **Numerical Instability Above the CFL Limit:** Choosing a time step $\Delta t$ that violates the Courant-Friedrichs-Lewy (CFL) limit causes exponential, non-physical amplitude blow-up within a few dozen time steps! In practice, FDTD simulations use a Courant number $S_c = \frac{v_{\max}\Delta t}{\Delta / \sqrt{3}} \approx 0.95\text{--}0.99$.

### 20.2.4 Absorbing boundary conditions

Because computer memory is finite, open-region radiation and scattering problems (such as antennas) must truncate the computational domain at an outer artificial boundary without reflecting outgoing waves back into the interior:

1. **Analytical Absorbing Boundary Conditions (Mur ABCs):** Apply one-way wave-equation operators at the outer grid boundary (e.g., 1st-order Mur boundary update $E_x^{n+1}(0) = E_x^n(1) + \frac{v\Delta t - \Delta z}{v\Delta t + \Delta z}\big[E_x^{n+1}(1) - E_x^n(0)\big]$). Simple and fast, but suffers partial reflections for obliquely incident waves.
2. **Perfectly Matched Layer (PML — Berenger, 1994):** Surrounds the FDTD domain with an artificial, non-physical lossy anisotropic absorber layer ($8\text{--}16$ cells thick) whose electric conductivity $\sigma$ and fictitious magnetic conductivity $\sigma^*$ satisfy the **impedance-matching condition**:
   $$\frac{\sigma}{\varepsilon_0} = \frac{\sigma^*}{\mu_0} \implies \eta_{\text{PML}} = \sqrt{\frac{\mu_0(1 + \sigma^*/j\omega\mu_0)}{\varepsilon_0(1 + \sigma/j\omega\varepsilon_0)}} = \eta_0$$
   A PML presents **zero reflection at all angles of incidence and all frequencies** while exponentially attenuating transmitted waves by $> 60\text{--}80\ \text{dB}$ before they hit the outer PEC backing wall!

![Figure 20.2](./assets/Figure-20.2.png)
> *Figure 20.2: Three-dimensional FDTD Yee lattice unit cell ($\Delta x \times \Delta y \times \Delta z$) showing staggered spatial placement of electric field components ($E_x, E_y, E_z$) on cell edges and magnetic field components ($H_x, H_y, H_z$) normal to cell faces, alongside the leapfrog time-stepping schedule ($n\Delta t$ vs. $(n + \frac{1}{2})\Delta t$) and Perfectly Matched Layer (PML) absorbing boundary termination.*

---

## 20.3 Method of Moments

Introduced to electromagnetics by Roger F. Harrington (1967), the **Method of Moments (MoM)** solves linear **integral equations** in the frequency domain by discretizing **only the metallic or dielectric boundaries** (where unknown currents or charges reside), automatically satisfying the Sommerfeld radiation condition at infinity without needing an absorbing boundary box!

### 20.3.1 Integral equation formulation

When an incident electromagnetic wave $\mathbf{E}^{\text{inc}}$ illuminates a Perfect Electric Conductor (PEC) surface $S$, it induces an unknown surface current density $\mathbf{J}_s(\mathbf{r}')$ that radiates a scattered field $\mathbf{E}^{\text{scat}}(\mathbf{r})$. Enforcing the boundary condition that total tangential electric field vanishes on the PEC surface ($\mathbf{a}_n \times [\mathbf{E}^{\text{inc}}(\mathbf{r}) + \mathbf{E}^{\text{scat}}(\mathbf{r})] = \mathbf{0}$) yields the **Electric Field Integral Equation (EFIE)**:

$$\mathbf{a}_n \times \mathbf{E}^{\text{inc}}(\mathbf{r}) = \mathbf{a}_n \times \left[j\omega\mu \iint_S \mathbf{J}_s(\mathbf{r}') G(\mathbf{r}, \mathbf{r}')\,dS' + \frac{j}{\omega\varepsilon}\nabla \iint_S \big(\nabla' \cdot \mathbf{J}_s(\mathbf{r}')\big) G(\mathbf{r}, \mathbf{r}')\,dS'\right], \qquad \mathbf{r} \in S$$

where $G(\mathbf{r}, \mathbf{r}') = \dfrac{e^{-j\beta|\mathbf{r} - \mathbf{r}'|}}{4\pi |\mathbf{r} - \mathbf{r}'|}$ is the 3D free-space Green's function. In abstract operator notation, this is a linear functional equation $\mathcal{L}(\mathbf{J}_s) = \mathbf{g}$, where $\mathcal{L}$ is the known integral operator, $\mathbf{g}$ is the known excitation, and $\mathbf{J}_s$ is the unknown current distribution.

### 20.3.2 Basis and testing functions

To convert the continuous integral equation $\mathcal{L}(\mathbf{J}_s) = \mathbf{g}$ into a finite matrix equation:

1. **Expansion in Basis (Expansion) Functions:** Approximate the unknown current $\mathbf{J}_s(\mathbf{r}')$ as a linear combination of $N$ known localized **basis functions** $\mathbf{f}_n(\mathbf{r}')$ with unknown complex expansion coefficients $I_n$:
   $$\mathbf{J}_s(\mathbf{r}') \approx \sum_{n=1}^{N} I_n\,\mathbf{f}_n(\mathbf{r}')$$
   * *Subdomain Basis Functions:* Pulse (piecewise-constant), triangular/rooftop (piecewise-linear), piecewise-sinusoidal, and **Rao-Wilton-Glisson (RWG)** vector triangles for arbitrary 3D surfaces.
2. **Weighted Residuals via Testing (Weighting) Functions:** Define an inner product $\langle \mathbf{w}, \mathbf{u} \rangle = \iint_S \mathbf{w} \cdot \mathbf{u}\,dS$ and enforce that the residual $\mathcal{L}(\mathbf{J}_s) - \mathbf{g}$ be orthogonal to $N$ **testing functions** $\mathbf{w}_m(\mathbf{r})$ ($m = 1, 2, \dots, N$):
   $$\sum_{n=1}^{N} I_n \big\langle \mathbf{w}_m,\, \mathcal{L}(\mathbf{f}_n) \big\rangle = \big\langle \mathbf{w}_m,\, \mathbf{g} \big\rangle \qquad \Longleftrightarrow \qquad [Z][I] = [V]$$
   where $Z_{mn} = \langle \mathbf{w}_m, \mathcal{L}(\mathbf{f}_n) \rangle$ is the **generalized impedance matrix** (physically, the mutual electromagnetic coupling between basis element $n$ and test element $m$), $V_m = \langle \mathbf{w}_m, \mathbf{g} \rangle$ is the excitation voltage vector, and $[I] = [Z]^{-1}[V]$.
   * **Point Matching (Collocation):** Chooses Dirac delta functions $\mathbf{w}_m(\mathbf{r}) = \delta(\mathbf{r} - \mathbf{r}_m)$, enforcing the integral equation at $N$ discrete match points.
   * **Galerkin's Method:** Chooses testing functions identical to the basis functions ($\mathbf{w}_m = \mathbf{f}_m$), producing a symmetric matrix ($Z_{mn} = Z_{nm}$) in reciprocal media and optimal variational accuracy.

### 20.3.3 Applications to wire antennas

For a thin straight PEC wire of radius $a \ll \lambda$ aligned along the $z$-axis ($-L/2 \le z \le +L/2$), enforcing $E_z^{\text{scat}} + E_z^{\text{inc}} = 0$ on the wire surface yields **Pocklington's Integro-Differential Equation**:

$$\int_{-L/2}^{+L/2} I(z')\left(\frac{\partial^2}{\partial z^2} + \beta^2\right)\frac{e^{-j\beta R}}{4\pi R}\,dz' = -j\omega\varepsilon_0 E_z^{\text{inc}}(z), \qquad R = \sqrt{(z - z')^2 + a^2}$$

Dividing the wire into $N$ segments ($\Delta z \lesssim \lambda/20$), placing a delta-gap voltage source $V_{\text{in}}$ at the feed segment, and solving $[Z][I] = [V]$ directly yields the exact non-sinusoidal current distribution $I(z')$, accurate input impedance $Z_{\text{in}} = V_{\text{in}} / I_{\text{feed}}$ (including finite wire-thickness effects), far-field pattern, and mutual coupling in Yagi-Uda or phased arrays!

![Figure 20.3](./assets/Figure-20.3.png)
> *Figure 20.3: Method of Moments (MoM) wire-antenna discretization showing a thin dipole divided into $N$ segments with overlapping triangular rooftop basis functions, current expansion $I(z') = \sum_{n=1}^N I_n f_n(z')$, and the resulting dense $N \times N$ impedance matrix $[Z][I] = [V]$.*

---

## 20.4 Finite Element Method

The **Finite Element Method (FEM)** solves boundary-value differential equations (such as Laplace's, Poisson's, and vector Helmholtz equations) over arbitrary three-dimensional volumes by subdividing the domain into small **unstructured elements** (triangles in 2D, tetrahedra in 3D) that conform smoothly to curved boundaries and inhomogeneous materials.

### 20.4.1 Variational formulation

Rather than solving a PDE directly in strong differential form, FEM reformulates the problem into an equivalent **variational (energy-minimization) principle** or **Galerkin weighted-residual weak form**:

* **Electrostatic / Waveguide Scalar Helmholtz Functional:** Solving $\nabla \cdot (\varepsilon\nabla \Phi) + k^2 \varepsilon \Phi = -\rho_v$ inside domain $\Omega$ is mathematically equivalent to finding the field $\Phi$ that minimizes (makes stationary, $\delta F(\Phi) = 0$) the quadratic **energy functional** $F(\Phi)$:
  $$F(\Phi) = \frac{1}{2} \iint_\Omega \Big[\varepsilon |\nabla \Phi|^2 - k^2 \varepsilon \Phi^2 - 2\rho_v \Phi\Big]\,d\Omega$$
  *(Physically, in electrostatics with $k = 0, \rho_v = 0$, $F(\Phi) = \frac{1}{2}\iint \varepsilon |\mathbf{E}|^2\,d\Omega$ is the total stored electrostatic energy—by **Thomson's Theorem**, the true electrostatic potential minimizes stored field energy!)*

### 20.4.2 Elements and shape functions

1. **Domain Discretization:** Partition $\Omega$ into $M$ non-overlapping **triangular elements** (in 2D) or **tetrahedral elements** (in 3D) meeting at $N$ global vertices (**nodes**).
2. **Element Interpolation via Shape Functions:** Within a single triangular element $e$ having vertices $(x_1, y_1), (x_2, y_2), (x_3, y_3)$ of area $A^{(e)}$, approximate the potential linearly as $\Phi^{(e)}(x, y) = \sum_{i=1}^3 \Phi_i^{(e)} N_i^{(e)}(x, y)$, where the **linear nodal shape (basis) functions** $N_i^{(e)}(x, y)$ satisfy the Kronecker delta property $N_i^{(e)}(x_j, y_j) = \delta_{ij}$ and partition of unity $\sum_{i=1}^3 N_i^{(e)}(x, y) = 1$:
   $$N_i^{(e)}(x, y) = \frac{1}{2 A^{(e)}}\big(a_i + b_i x + c_i y\big), \qquad i = 1, 2, 3$$
   where $a_1 = x_2 y_3 - x_3 y_2$, $b_1 = y_2 - y_3$, $c_1 = x_3 - x_2$ (with cyclic permutations for $i = 2, 3$), and $2 A^{(e)} = \begin{vmatrix} 1 & x_1 & y_1 \\ 1 & x_2 & y_2 \\ 1 & x_3 & y_3 \end{vmatrix}$.
   *(Note: For full-wave 3D vector electromagnetics, **Whitney vector edge elements** associate unknowns with tetrahedral edges rather than nodes to enforce tangential $\mathbf{E}$ continuity and eliminate spurious non-physical modes!)*

### 20.4.3 Assembly and solution

1. **Local Element Stiffness Matrix:** Substituting $\Phi^{(e)} = \sum_{i=1}^3 \Phi_i^{(e)} N_i^{(e)}$ into the element energy functional $F^{(e)}$ and differentiating with respect to the three nodal potentials yields the $3 \times 3$ **element stiffness matrix** $[K^{(e)}]$:
   $$K_{ij}^{(e)} = \iint_{\Omega^{(e)}} \varepsilon^{(e)} \big(\nabla N_i^{(e)} \cdot \nabla N_j^{(e)}\big)\,d\Omega = \frac{\varepsilon^{(e)}}{4 A^{(e)}}\big(b_i b_j + c_i c_j\big)$$
2. **Global Matrix Assembly & Sparse Solution:** Summing $F = \sum_{e=1}^M F^{(e)}$ over all $M$ elements maps local node indices $(1, 2, 3)$ into global node numbers $(1, \dots, N)$ and enforces $\frac{\partial F}{\partial \Phi_k} = 0$, producing a large global linear system:
   $$[K][\Phi] = [b]$$
   Because each node interacts **only with immediate neighbor nodes sharing an element**, $[K]$ is **symmetric, positive-definite, and highly sparse** (mostly zeros), enabling ultra-fast solution for millions of unknowns via sparse LU or Preconditioned Conjugate Gradient (PCG) solvers after imposing Dirichlet boundary potentials.

![Figure 20.4](./assets/Figure-20.4.png)
> *Figure 20.4: Two-dimensional Finite Element Method (FEM) unstructured triangular mesh discretizing a curved cross-section, illustrating a single triangular element $e$ with local node coordinates $(x_1, y_1), (x_2, y_2), (x_3, y_3)$, linear nodal shape function $N_1(x, y)$ (pyramidal hat function), and sparse banded global stiffness matrix assembly.*

---

## 20.5 Electromagnetic Compatibility

**Electromagnetic Compatibility (EMC)** is the capability of electrical and electronic equipment to function satisfactorily in its intended electromagnetic environment without introducing intolerable electromagnetic disturbances to anything in that environment. Achieving EMC requires controlling both **Electromagnetic Interference (EMI)** emissions and **Electromagnetic Susceptibility (EMS / immunity)**.

### 20.5.1 Sources and coupling of EMI

Every EMI problem comprises three essential elements: a **Source (Culprit)**, a **Coupling Path**, and a **Victim (Receptor)**:

1. **EMI Sources:**
   * *Natural:* Lightning discharges, electrostatic discharge (ESD), solar/cosmic radio noise.
   * *Man-Made:* High-speed digital clocks and switching power supplies ($\frac{dv}{dt}, \frac{di}{dt}$ harmonics), brushed DC motors, relay contact arcing, RF transmitters, and radar pulses.
2. **Four Fundamental EMI Coupling Mechanisms:**
   * **Conductive Coupling:** Unwanted noise currents travel directly through shared metallic wires, power rails, or a **common ground impedance** $Z_g = R_g + j\omega L_g$ ($V_{\text{noise}} = Z_g I_{\text{source}}$).
   * **Capacitive (Electric-Field) Coupling:** Time-varying voltage $v_1(t)$ on a culprit trace induces noise current $i_{\text{noise}} = C_{12}\frac{d(v_1 - v_2)}{dt}$ onto an adjacent victim trace through mutual stray capacitance $C_{12}$.
   * **Inductive (Magnetic-Field) Coupling:** Time-varying current $i_1(t)$ in a culprit loop induces noise voltage $v_{\text{noise}} = M_{12}\frac{di_1}{dt}$ in a nearby victim loop via mutual inductance $M_{12}$ (proportional to victim loop area $A_{\text{loop}}$).
   * **Radiative (Electromagnetic) Coupling:** At distances $R > \lambda / (2\pi)$, source traces/cables act as unintentional transmitting antennas radiating far-field waves intercepted by victim cables acting as receiving antennas.

### 20.5.2 Shielding

**Electromagnetic shielding** encloses sensitive electronics or noisy sources inside a conductive metallic barrier of thickness $t$, conductivity $\sigma$, and relative permeability $\mu_r$ to attenuate incident fields. The **Shielding Effectiveness ($\text{SE}$)** in decibels is:

$$\text{SE}_{\text{dB}} \triangleq 20\log_{10}\left|\frac{\mathbf{E}_{\text{inc}}}{\mathbf{E}_{\text{trans}}}\right| = R_{\text{dB}} + A_{\text{dB}} + B_{\text{dB}} \qquad \left[\text{dB}\right]$$

1. **Reflection Loss ($R_{\text{dB}}$):** Caused by the abrupt wave-impedance mismatch between incident wave impedance $Z_w$ ($\eta_0 \approx 377\ \Omega$ in the far field) and the low intrinsic impedance $\eta_c = \sqrt{\frac{j\omega\mu}{\sigma}}$ of the metal barrier:
   $$R_{\text{dB}} = 20\log_{10}\left|\frac{Z_w}{4\eta_c}\right| \approx 168 + 10\log_{10}\!\left(\frac{\sigma_r}{f\,\mu_r}\right) \qquad (\text{far-field plane wave, } \sigma_r = \sigma / \sigma_{\text{Cu}})$$
   *(Note: Low-frequency **near-field magnetic fields** have very low wave impedance $Z_w \approx \omega\mu_0 r \ll \eta_0$, yielding very small reflection loss $R_{\text{dB}}$—requiring high-$\mu_r$ mu-metal enclosures for low-frequency magnetic shielding!)*
2. **Absorption Loss ($A_{\text{dB}}$):** Exponential attenuation $e^{-t/\delta}$ as the wave penetrates thickness $t$ measured in skin depths $\delta = 1/\sqrt{\pi f \mu \sigma}$:
   $$A_{\text{dB}} = 20\log_{10}\!\left(e^{t/\delta}\right) = 8.686\left(\frac{t}{\delta}\right) = 131.4\,t\sqrt{f\,\mu_r\,\sigma_r} \qquad \left[\text{dB}\right] \quad (t\text{ in m})$$
3. **Multiple-Reflection Correction Factor ($B_{\text{dB}}$):** Accounts for internal wave bounces inside a thin shield ($B_{\text{dB}} \approx 0\ \text{dB}$ whenever $A_{\text{dB}} > 10\text{--}15\ \text{dB}$).

> [!important] Key Fact
> **Apertures and Seams Dominate Real Shielding:** A solid $0.5\ \text{mm}$ aluminum enclosure theoretically provides $> 100\ \text{dB}$ of shielding, yet a single long ventilation slot or unbonded seam of length $l$ leaks RF energy whenever $l \gtrsim \lambda / 20$ (acting as an efficient slot antenna at $l = \lambda/2$). Always replace single long slots with arrays of small circular holes ($d \ll \lambda$) and use conductive EMI gaskets!

### 20.5.3 Grounding and filtering

1. **Grounding Strategies:**
   * **Single-Point (Star) Grounding:** Connects all subsystem grounds to one common reference point to eliminate circulating ground loops at **low frequencies ($f < 1\ \text{MHz}$)** (where wire length $l \ll \lambda/20$).
   * **Multi-Point Grounding & Continuous Ground Planes:** At **high frequencies ($f > 10\ \text{MHz}$)**, long single-point ground wires become inductive ($Z_L = j\omega L$) and resonant; instead, every module bonds via ultra-short vias directly to a low-inductance solid ground plane, and high-frequency return currents flow directly underneath their signal traces (minimizing loop area $A_{\text{loop}}$).
   * **Common-Mode Chokes & Optical/Galvanic Isolation:** Break low-frequency ground-loop currents between interconnected systems.
2. **EMI Filtering:**
   * **Decoupling / Bypass Capacitors:** Placed directly across IC power/ground pins ($100\ \text{nF} \parallel 10\ \text{pF}$) to supply transient switching $\frac{di}{dt}$ locally and short high-frequency ripple to ground.
   * **Low-Pass LC / Pi Filters & Ferrite Beads:** Attenuate conducted common-mode and differential-mode noise entering or exiting power and I/O cables.

![Figure 20.5](./assets/Figure-20.5.png)
> *Figure 20.5: Electromagnetic Interference (EMI) coupling mechanisms—(a) conductive coupling via common ground impedance, (b) capacitive (electric-field) coupling via stray capacitance $C_{12}$, (c) inductive (magnetic-field) coupling via mutual inductance $M_{12}$, and (d) radiative coupling—alongside electromagnetic shielding effectiveness ($\text{SE}_{\text{dB}} = R_{\text{dB}} + A_{\text{dB}} + B_{\text{dB}}$) showing reflection, absorption, and multiple internal reflections across a metallic barrier of thickness $t$.*

### 20.5.4 EMC standards (overview)

| Regulatory Body / Standard | Geographic Scope | Key Compliance Categories Covered |
| :--- | :--- | :--- |
| **CISPR (IEC) — e.g., CISPR 32 / 11 / 25** | International (global baseline) | Conducted ($150\ \text{kHz}\text{--}30\ \text{MHz}$) and radiated ($30\ \text{MHz}\text{--}6\ \text{GHz}$) emission limits for multimedia, ISM, and automotive systems |
| **FCC Part 15 (Subpart B)** | United States | Mandatory Class A (commercial/industrial) and Class B (residential, stricter) conducted and radiated emission limits for digital devices |
| **CE Marking (EU EMC Directive 2014/30/EU / EN 55032 & EN 61000-4-x)** | European Union | Requires compliance with **both** emission limits and **immunity** tests (ESD, radiated RF immunity, electrical fast transients/bursts, surge) |
| **MIL-STD-461** | Defense / Aerospace | Stringent conducted/radiated emission and susceptibility requirements (CE, CS, RE, RS) for military subsystems and aircraft |

---

## 20.6 Electromagnetic Radiation Hazards

Electromagnetic fields interact with biological tissues primarily through **non-ionizing** mechanisms (unlike X-rays or gamma rays, RF/microwave photons $h f \sim 10^{-6}\text{--}10^{-3}\ \text{eV}$ lack sufficient quantum energy to break molecular covalent bonds or ionize DNA):

* **Below $\sim 100\ \text{kHz}$:** Time-varying electric and magnetic fields induce internal body currents that can stimulate excitable nerve and muscle membranes (**electrostimulation**).
* **From $\sim 100\ \text{kHz}$ to $300\ \text{GHz}$:** Oscillating electric fields rotate polar water molecules and oscillate tissue ions, dissipating RF power as **dielectric/ohmic heat** (**thermal effect**).

### 20.6.1 Specific absorption rate

The **Specific Absorption Rate ($\text{SAR}$)** is the fundamental dosimetric metric quantifying the **rate at which RF electromagnetic energy is absorbed per unit mass of biological tissue** (SI unit: watts per kilogram, $\text{W/kg}$):

$$\text{SAR} \triangleq \frac{d}{dt}\left(\frac{dW}{dm}\right) = \frac{d}{dt}\left(\frac{dW}{\rho\,dv}\right) = \frac{p_d}{\rho} = \frac{\sigma |\mathbf{E}_{\text{rms}}|^2}{\rho} = \frac{\sigma |\mathbf{E}_{\text{peak}}|^2}{2\rho} \qquad \left[\text{W/kg}\right]$$

where:
* $\sigma$ is the effective electrical conductivity of the tissue ($\text{S/m}$, e.g., muscle/brain $\sigma \approx 0.9\text{--}1.8\ \text{S/m}$ at $900\text{--}2400\ \text{MHz}$),
* $\rho$ is the tissue mass density ($\text{kg/m}^3$, typically $\rho \approx 1000\text{--}1050\ \text{kg/m}^3$), and
* $|\mathbf{E}_{\text{rms}}|$ is the root-mean-square internal electric field strength induced inside the tissue ($\text{V/m}$).

In terms of initial temperature rise rate $\Delta T / \Delta t$ (neglecting blood perfusion and thermal conduction over short intervals), $\text{SAR} = c_p \frac{\Delta T}{\Delta t}$, where $c_p \approx 3500\text{--}4186\ \text{J}/(\text{kg}\cdot\text{K})$ is the specific heat capacity of tissue.

* **Above $6\text{--}10\ \text{GHz}$ (5G mmWave):** Because skin depth in wet tissue drops below $1\text{--}2\ \text{mm}$ ($90\%$ of power is absorbed in the outer epidermis/dermis), exposure limits transition from mass-averaged $\text{SAR}$ ($\text{W/kg}$) to **Absorbed Power Density ($S_{\text{ab}}$, $\text{W/m}^2$)** averaged over $1\ \text{cm}^2$ or $4\ \text{cm}^2$ of skin surface.

### 20.6.2 Exposure limits (overview)

International safety guidelines established by **ICNIRP (2020)** and **IEEE Std C95.1** incorporate a large safety margin ($10\times$ for controlled occupational environments, $50\times$ for the general public) below the $4\ \text{W/kg}$ whole-body threshold where behavioral/thermoregulatory stress begins in mammals:

| Exposure Metric & Body Region | Occupational / Controlled Limit | General Public / Uncontrolled Limit | Averaging Window / Regulatory Notes |
| :--- | :--- | :--- | :--- |
| **Whole-Body Average $\text{SAR}$** ($100\ \text{kHz}\text{--}6\ \text{GHz}$) | $0.4\ \text{W/kg}$ | $0.08\ \text{W/kg}$ | Averaged over $30\ \text{min}$ (ICNIRP 2020) across entire body mass |
| **Localized Head / Torso $\text{SAR}$** (Mobile phones, FCC / IEEE) | $8.0\ \text{W/kg}$ (1g) | **$1.6\ \text{W/kg}$** (averaged over $1\ \text{g}$ cube) | FCC (USA / Canada / India) mandatory handset certification limit |
| **Localized Head / Torso $\text{SAR}$** (ICNIRP / EU) | $10.0\ \text{W/kg}$ (10g) | **$2.0\ \text{W/kg}$** (averaged over $10\ \text{g}$ cube) | ICNIRP / European Union handset certification limit |
| **Localized Limb $\text{SAR}$** (Hands, wrists, ankles) | $20.0\ \text{W/kg}$ (10g) | $4.0\ \text{W/kg}$ (averaged over $10\ \text{g}$ cube) | Higher tolerance for extremities due to lower thermal sensitivity |
| **Plane-Wave Power Density $S_{\text{inc}}$** ($2\text{--}300\ \text{GHz}$) | $50\ \text{W/m}^2$ ($5\ \text{mW/cm}^2$) | **$10\ \text{W/m}^2$ ($1\ \text{mW/cm}^2$)** | Far-field environmental reference level around base stations & radars |

* **Whole-Body Human Resonance Dip ($30\text{--}300\ \text{MHz}$):** Because an adult human body ($\text{height } h \approx 1.75\ \text{m}$) acts like a lossy grounded monopole at $h \approx 0.4\lambda$ ($\sim 70\ \text{MHz}$ grounded, $\sim 140\ \text{MHz}$ isolated), whole-body RF absorption peaks sharply in the VHF band—requiring the strictest external reference power-density limits ($2\ \text{W/m}^2$ general public) across $30\text{--}400\ \text{MHz}$!

![Figure 20.6](./assets/Figure-20.6.png)
> *Figure 20.6: Electromagnetic radiation safety and exposure limits: (a) Specific Absorption Rate ($\text{SAR} = \frac{\sigma |\mathbf{E}|^2}{2\rho}$) phantom measurement setup near a mobile handset, and (b) ICNIRP / IEEE C95.1 whole-body reference incident power density ($S_{\text{inc}}$, $\text{W/m}^2$) and electric field strength limits versus frequency ($100\ \text{kHz}\text{--}300\ \text{GHz}$) showing the whole-body human resonance dip ($30\text{--}300\ \text{MHz}$) for occupational vs. general public exposure.*

---

[[INDEX|← Syllabus]] | [[19-Radio-Wave-Propagation|← Previous]] | [[INDEX|Syllabus →]]