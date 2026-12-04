---
subject: "Electromagnetics and Antenna Theory"
topic: 6
status: figures-pending
tags:
  - ec
  - electromagnetics
---

[[INDEX|← Syllabus]] | [[05-Electric-Fields-in-Material-Space|← Previous]] | [[07-Magnetostatic-Fields|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 6. Electrostatic Boundary-Value Problems

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Electrostatic Boundary-Value Problems))
    Poissons and Laplaces Equations
      Derivation from Gausss Law
      Cartesian Cylindrical Spherical Forms
      Uniqueness Theorem
    Direct Integration Procedure
      Steps of Boundary-Value Solution
      Parallel-Plate Coaxial Spherical Cases
    Method of Images
      Point Charge Above Grounded Plane
      Line Charge Above Grounded Plane
      Point Charge Near Conducting Sphere
      Image Method for Dielectric Interfaces
    Separation of Variables
      Cartesian Coordinates
      Cylindrical Coordinates
      Spherical Coordinates
      Legendre and Bessel Functions Overview
    Resistance Capacitance and Numerical Methods
      General Resistance and Capacitance
      Relation RC equals epsilon over sigma
      Finite-Difference Method
      Method of Moments Overview
```

---

## 6.1 Poisson's and Laplace's Equations

In Chapters 4 and 5, we found the electrostatic field $\mathbf{E}$ when the charge distribution ($\rho_v, \rho_S, \rho_L$) was completely known in advance. In practical engineering problems—such as high-voltage bushings, microstrip transmission lines, semiconductor junctions, and vacuum tubes—we instead know only the **potentials or surface charge densities on conductor boundaries** and must solve for the unknown potential $V(\mathbf{r})$ and charge distribution inside the region. This leads to **electrostatic boundary-value problems** governed by **Poisson's** and **Laplace's equations**.

### 6.1.1 Derivation from Gauss's law

Consider a linear, isotropic, homogeneous dielectric medium with constant permittivity $\varepsilon$:
1. Begin with Maxwell's first electrostatic equation in point form (Gauss's law):
   $$\nabla \cdot \mathbf{D} = \rho_v$$
2. Substitute the constitutive relation $\mathbf{D} = \varepsilon\mathbf{E}$ and the conservative potential relation $\mathbf{E} = -\nabla V$:
   $$\nabla \cdot (-\varepsilon\nabla V) = \rho_v$$
3. Since $\varepsilon$ is spatially constant in a homogeneous medium, pull $-\varepsilon$ outside the divergence operator:
   $$\nabla \cdot (\nabla V) = -\frac{\rho_v}{\varepsilon} \implies \nabla^2 V = -\frac{\rho_v}{\varepsilon}$$
   This second-order partial differential equation is **Poisson's equation**.
4. In any **charge-free region** where volume charge density vanishes ($\rho_v = 0$), Poisson's equation simplifies to **Laplace's equation**:
   $$\nabla^2 V = 0$$

### 6.1.2 Poisson's and Laplace's equations in three coordinate systems

Expanding the scalar Laplacian $\nabla^2 V = \nabla \cdot (\nabla V)$ in the three standard orthogonal coordinate systems yields:

| Coordinate System | Poisson's Equation ($\nabla^2 V = -\rho_v/\varepsilon$) | Laplace's Equation ($\nabla^2 V = 0$) |
| :--- | :--- | :--- |
| **Cartesian $(x, y, z)$** | $\dfrac{\partial^2 V}{\partial x^2} + \dfrac{\partial^2 V}{\partial y^2} + \dfrac{\partial^2 V}{\partial z^2} = -\dfrac{\rho_v}{\varepsilon}$ | $\dfrac{\partial^2 V}{\partial x^2} + \dfrac{\partial^2 V}{\partial y^2} + \dfrac{\partial^2 V}{\partial z^2} = 0$ |
| **Cylindrical $(\rho, \phi, z)$** | $\dfrac{1}{\rho}\dfrac{\partial}{\partial \rho}\left(\rho\dfrac{\partial V}{\partial \rho}\right) + \dfrac{1}{\rho^2}\dfrac{\partial^2 V}{\partial \phi^2} + \dfrac{\partial^2 V}{\partial z^2} = -\dfrac{\rho_v}{\varepsilon}$ | $\dfrac{1}{\rho}\dfrac{\partial}{\partial \rho}\left(\rho\dfrac{\partial V}{\partial \rho}\right) + \dfrac{1}{\rho^2}\dfrac{\partial^2 V}{\partial \phi^2} + \dfrac{\partial^2 V}{\partial z^2} = 0$ |
| **Spherical $(r, \theta, \phi)$** | $\dfrac{1}{r^2}\dfrac{\partial}{\partial r}\left(r^2\dfrac{\partial V}{\partial r}\right) + \dfrac{1}{r^2\sin\theta}\dfrac{\partial}{\partial \theta}\left(\sin\theta\dfrac{\partial V}{\partial \theta}\right) + \dfrac{1}{r^2\sin^2\theta}\dfrac{\partial^2 V}{\partial \phi^2} = -\dfrac{\rho_v}{\varepsilon}$ | $\dfrac{1}{r^2}\dfrac{\partial}{\partial r}\left(r^2\dfrac{\partial V}{\partial r}\right) + \dfrac{1}{r^2\sin\theta}\dfrac{\partial}{\partial \theta}\left(\sin\theta\dfrac{\partial V}{\partial \theta}\right) + \dfrac{1}{r^2\sin^2\theta}\dfrac{\partial^2 V}{\partial \phi^2} = 0$ |

### 6.1.3 Uniqueness theorem

Because Laplace's equation can be solved by guesswork, inspection, image charges, or separation of variables, we need a mathematical guarantee that a solution found by *any* method is the **only** physically valid solution.

**Statement of the Uniqueness Theorem:**
If a scalar potential $V(\mathbf{r})$ satisfies Poisson's equation $\nabla^2 V = -\rho_v/\varepsilon$ (or Laplace's equation $\nabla^2 V = 0$) inside a closed volume $v$ and satisfies prescribed boundary conditions on the enclosing surface $S = \partial v$—specifically:
* **Dirichlet boundary condition:** $V$ is specified on $S$, or
* **Neumann boundary condition:** $\frac{\partial V}{\partial n} = \nabla V \cdot \mathbf{a}_n$ is specified on $S$ (up to an additive constant), or
* **Mixed boundary condition:** $V$ is specified on part $S_1$ and $\frac{\partial V}{\partial n}$ on the remainder $S_2$ ($S = S_1 \cup S_2$),

then **$V(\mathbf{r})$ is unique** throughout the entire volume $v$.

**Proof:**
1. Suppose two distinct functions $V_1(\mathbf{r})$ and $V_2(\mathbf{r})$ both satisfy $\nabla^2 V_1 = -\rho_v/\varepsilon$ and $\nabla^2 V_2 = -\rho_v/\varepsilon$ inside $v$, and both obey the exact same boundary conditions on $S$.
2. Define the difference potential $V_d(\mathbf{r}) \triangleq V_1(\mathbf{r}) - V_2(\mathbf{r})$. By linearity of $\nabla^2$:
   $$\nabla^2 V_d = \nabla^2 V_1 - \nabla^2 V_2 = 0 \quad \text{inside } v$$
   and on the boundary $S$, either $V_d = 0$ (Dirichlet) or $\frac{\partial V_d}{\partial n} = 0$ (Neumann).
3. Apply the vector identity $\nabla \cdot (V_d \nabla V_d) = V_d(\nabla^2 V_d) + |\nabla V_d|^2$ and integrate over $v$ using Gauss's Divergence Theorem:
   $$\iiint_v \nabla \cdot (V_d \nabla V_d)\,dv = \oiint_S V_d (\nabla V_d \cdot \mathbf{a}_n)\,dS = \oiint_S V_d \frac{\partial V_d}{\partial n}\,dS = \iiint_v \Big[V_d(\nabla^2 V_d) + |\nabla V_d|^2\Big]\,dv$$
4. Since $\nabla^2 V_d = 0$ inside $v$ and $V_d \frac{\partial V_d}{\partial n} = 0$ everywhere on $S$:
   $$\iiint_v |\nabla V_d|^2\,dv = 0$$
5. Because $|\nabla V_d|^2 \ge 0$ everywhere, $\nabla V_d = \mathbf{0}$ throughout $v$, so $V_d(\mathbf{r}) = \text{constant}$. Where $V_d = 0$ on $S$, that constant must be zero, proving $V_1(\mathbf{r}) \equiv V_2(\mathbf{r})$ everywhere in $v$. $\blacksquare$

> [!important] Key Fact
> **Why Image Theory Works:** The Uniqueness Theorem is the rigorous justification behind the **Method of Images**. If replacing a conducting boundary with fictitious image charges outside the region of interest produces the *exact same potential* $V = 0$ on the boundary surface and leaves $\rho_v$ unchanged inside the region, the resulting potential inside is guaranteed to be the **exact, unique** physical solution!

---


![Figure 6.6](./assets/Figure-6.6.png)
> *Figure 6.6: Comparison of 1D electrostatic potential solutions $V(x)$ for Laplace's equation ($\rho_v = 0$, linear profile) versus Poisson's equation ($\rho_v \neq 0$, parabolic profile).*

## 6.2 General Procedure for Solving Poisson's or Laplace's Equation

When boundary geometry aligns with a single coordinate variable ($x$, $\rho$, $\phi$, $r$, or $\theta$), Laplace's or Poisson's equation reduces to an **ordinary differential equation (ODE)** solvable by direct integration.

### 6.2.1 Steps of the boundary-value solution

1. **Select the Coordinate System:** Choose Cartesian, cylindrical, or spherical coordinates so that all boundary surfaces lie on constant-coordinate surfaces.
2. **Identify Coordinate Dependence:** Exploit symmetry to determine which single coordinate (or two coordinates) $V$ depends upon, setting all other partial derivatives to zero.
3. **Integrate the Differential Equation:** Integrate $\nabla^2 V = 0$ (or $-\rho_v/\varepsilon$) twice to obtain the general solution containing two unknown integration constants ($A$ and $B$).
4. **Apply Boundary Conditions:** Substitute the known boundary potentials (e.g., $V = V_1$ at surface 1, $V = V_2$ at surface 2) to solve uniquely for $A$ and $B$.
5. **Derive Field, Charge Density, Resistance, and Capacitance:**
   * Electric field intensity: $\mathbf{E} = -\nabla V$
   * Electric flux density: $\mathbf{D} = \varepsilon\mathbf{E}$
   * Surface charge density on conductors: $\rho_S = \mathbf{D} \cdot \mathbf{a}_n\big|_{\text{surface}}$
   * Total charge $Q = \iint_S \rho_S\,dS$, capacitance $C = Q / V_0$, and resistance $R = V_0 / I$.

### 6.2.2 Resistance and capacitance from Laplace's equation

```mermaid
flowchart LR
    BVP["Laplace Equation: div(grad V) = 0 + Boundary V1, V2"]
    V["Potential Field V(r)"]
    E["Electric Field E = -grad V"]
    D["Flux Density D = epsilon E"]
    J["Current Density J = sigma E"]
    C["Total Charge Q and Capacitance C = Q / V0"]
    R["Total Current I and Resistance R = V0 / I"]
    BVP --> V --> E
    E --> D --> C
    E --> J --> R
```

### 6.2.3 Parallel-plate, coaxial, and spherical cases

| Geometry & Coordinates | Reduced 1D Laplace Equation | General Solution $V$ | Particular Solution ($V(u_1)=0$, $V(u_2)=V_0$) | Resulting $\mathbf{E} = -\nabla V$ & Capacitance $C$ |
| :--- | :--- | :--- | :--- | :--- |
| **Parallel Plates** ($x \in [0, d]$, area $S$) | $\dfrac{d^2 V}{dx^2} = 0$ | $V(x) = Ax + B$ | $V(x) = \dfrac{V_0}{d}x$ | $\mathbf{E} = -\dfrac{V_0}{d}\mathbf{a}_x$, $\quad C = \dfrac{\varepsilon S}{d}$ |
| **Coaxial Cylinders** ($\rho \in [a, b]$, length $L$) | $\dfrac{1}{\rho}\dfrac{d}{d\rho}\left(\rho\dfrac{dV}{d\rho}\right) = 0$ | $V(\rho) = A\ln\rho + B$ | $V(\rho) = V_0\dfrac{\ln(\rho/a)}{\ln(b/a)}$ | $\mathbf{E} = -\dfrac{V_0}{\rho\ln(b/a)}\mathbf{a}_\rho$, $\quad C = \dfrac{2\pi\varepsilon L}{\ln(b/a)}$ |
| **Concentric Spheres** ($r \in [a, b]$) | $\dfrac{1}{r^2}\dfrac{d}{dr}\left(r^2\dfrac{dV}{dr}\right) = 0$ | $V(r) = -\dfrac{A}{r} + B$ | $V(r) = V_0\dfrac{\frac{1}{a} - \frac{1}{r}}{\frac{1}{a} - \frac{1}{b}}$ | $\mathbf{E} = -\dfrac{V_0}{r^2\left(\frac{1}{a}-\frac{1}{b}\right)}\mathbf{a}_r$, $\quad C = \dfrac{4\pi\varepsilon ab}{b - a}$ |
| **Concentric Cones** ($\theta \in [\theta_1, \theta_2]$) | $\dfrac{1}{r^2\sin\theta}\dfrac{d}{d\theta}\left(\sin\theta\dfrac{dV}{d\theta}\right) = 0$ | $V(\theta) = A\ln\!\left(\tan\frac{\theta}{2}\right) + B$ | $V(\theta) = V_0\dfrac{\ln(\tan\frac{\theta}{2}/\tan\frac{\theta_1}{2})}{\ln(\tan\frac{\theta_2}{2}/\tan\frac{\theta_1}{2})}$ | $\mathbf{E} = -\dfrac{A}{r\sin\theta}\mathbf{a}_\theta$ (biconical antenna basis) |

![Figure 6.1](./assets/Figure-6.1.png)
> *Figure 6.1: One-dimensional Laplace boundary-value geometries and potential profiles: (a) parallel plates with linear potential $V(x)$, (b) coaxial cylinders with logarithmic potential $V(\rho)$, (c) concentric spheres with hyperbolic potential $V(r)$, and (d) azimuthal wedge / intersecting grounded planes with angular potential $V(\phi)$.*

---

## 6.3 Method of Images

The **Method of Images** replaces conducting or dielectric boundaries with one or more fictitious **image charges** placed **outside** the physical region of interest so that the boundary condition ($V = 0$ on grounded conductors) is satisfied identically. By the Uniqueness Theorem, the superposition of the original real charges and the image charges gives the exact potential and field inside the physical region.

> [!warning] Common Pitfall
> **Never Place Image Charges Inside the Physical Region:** Image charges are mathematical constructs valid **only** in the region containing the real charges (e.g., $z > 0$ above a grounded plane). Placing an image charge inside $z > 0$ would alter $\rho_v$ and violate Poisson's equation $\nabla^2 V = -\rho_v/\varepsilon$ in the physical domain!

### 6.3.1 Point charge above a grounded plane

Consider a point charge $+Q$ located at $(0, 0, h)$ above an infinite grounded conducting plane at $z = 0$ ($V = 0$):
1. Place an equal and opposite **image point charge** $Q' = -Q$ at mirror position $(0, 0, -h)$ beneath the plane.
2. At any point $(x, y, z)$ in the upper half-space $z \ge 0$, the total potential is:
   $$V(x, y, z) = \frac{Q}{4\pi\varepsilon_0}\left[\frac{1}{\sqrt{x^2 + y^2 + (z - h)^2}} - \frac{1}{\sqrt{x^2 + y^2 + (z + h)^2}}\right] \qquad (z \ge 0)$$
   On the conducting plane $z = 0$, the two distances are identical, so $V(x, y, 0) = 0$ identically!
3. **Electric Field & Induced Surface Charge Density on the Plane ($z = 0^+$):**
   $$E_z(x, y, 0^+) = -\frac{\partial V}{\partial z}\bigg|_{z=0} = -\frac{Q h}{2\pi\varepsilon_0 (x^2 + y^2 + h^2)^{3/2}}$$
   $$\rho_S(x, y) = \varepsilon_0 E_z(x, y, 0^+) = -\frac{Q h}{2\pi (x^2 + y^2 + h^2)^{3/2}}$$
   Integrating $\rho_S$ over the entire $xy$-plane yields total induced charge $Q_{\text{induced}} = \int_0^\infty \rho_S(\rho)\,2\pi\rho\,d\rho = -Q$.
4. **Attractive Force on $+Q$:** Equal to the Coulomb attraction between $+Q$ and image $-Q$ separated by distance $2h$:
   $$\mathbf{F} = -\frac{Q^2}{4\pi\varepsilon_0 (2h)^2}\mathbf{a}_z = -\frac{Q^2}{16\pi\varepsilon_0 h^2}\mathbf{a}_z$$

![Figure 6.2](./assets/Figure-6.2.png)
> *Figure 6.2: Method of images for a point charge $+Q$ at height $h$ above an infinite grounded conducting plane ($z = 0$), showing the fictitious image charge $-Q$ at $z = -h$, upper half-space field lines terminating perpendicularly on the conductor, and induced surface charge density $\rho_S(\rho)$.*

### 6.3.2 Line charge above a grounded plane

Consider an infinite line charge with uniform density $+\rho_L$ parallel to the $y$-axis at $(x = 0, z = h)$ above a grounded conducting plane at $z = 0$:
1. Place an image line charge $-\rho_L$ at $(x = 0, z = -h)$.
2. For any point $(x, y, z)$ in $z \ge 0$, using $V = \frac{\rho_L}{2\pi\varepsilon_0}\ln(\rho_0/\rho)$:
   $$V(x, z) = \frac{\rho_L}{4\pi\varepsilon_0} \ln\left[\frac{x^2 + (z + h)^2}{x^2 + (z - h)^2}\right] \qquad (z \ge 0)$$
   which vanishes identically on $z = 0$.
3. **Induced Surface Charge Density & Force per Unit Length:**
   $$\rho_S(x) = \varepsilon_0 E_z(x, 0^+) = -\frac{\rho_L h}{\pi(x^2 + h^2)}, \qquad \mathbf{F}' = -\frac{\rho_L^2}{2\pi\varepsilon_0 (2h)}\mathbf{a}_z = -\frac{\rho_L^2}{4\pi\varepsilon_0 h}\mathbf{a}_z \quad \left[\text{N/m}\right]$$

### 6.3.3 Point charge near a conducting sphere

Consider a point charge $+Q$ located at distance $d > a$ from the center $O$ of a **grounded conducting sphere** of radius $a$ ($V = 0$ on $r = a$):
1. By spherical inversion geometry, place a single image point charge $Q'$ inside the sphere along the line joining $O$ and $Q$ at distance $b < a$ from $O$:
   $$Q' = -\frac{a}{d}Q, \qquad b = \frac{a^2}{d}$$
2. For any point $P$ on the sphere surface ($r = a$) at angle $\theta$ from the axis, triangles $\triangle OQP$ and $\triangle OPQ'$ are similar ($\frac{b}{a} = \frac{a}{d}$ with shared angle $\theta$), so their opposite sides satisfy $\frac{R'}{R} = \frac{a}{d}$. Consequently, the total potential on $r = a$ vanishes identically:
   $$V(r = a) = \frac{1}{4\pi\varepsilon_0}\left(\frac{Q}{R} + \frac{Q'}{R'}\right) = \frac{1}{4\pi\varepsilon_0}\left(\frac{Q}{R} - \frac{(a/d)Q}{(a/d)R}\right) = 0$$
3. **Extension to an Insulated Uncharged or Fixed-Potential Sphere:**
   * If the conducting sphere is **insulated and carries net charge $Q_{\text{net}}$** (e.g., $Q_{\text{net}} = 0$), add a **second image charge** $Q'' = Q_{\text{net}} - Q' = Q_{\text{net}} + \frac{a}{d}Q$ at the **center $O$** of the sphere (which keeps $r = a$ an equipotential while enforcing total enclosed charge $Q' + Q'' = Q_{\text{net}}$).

![Figure 6.3](./assets/Figure-6.3.png)
> *Figure 6.3: Method of images for a point charge $+Q$ at distance $d > a$ from the center of a grounded conducting sphere of radius $a$, illustrating the interior image charge $Q' = -(a/d)Q$ located at radial distance $b = a^2/d$ and similar triangles on the sphere boundary.*

### 6.3.4 Image method for dielectric interfaces

Consider a point charge $Q$ in Medium 1 ($\varepsilon_1$) at distance $h$ from a planar interface ($z = 0$) separating Medium 1 ($z > 0$) from Medium 2 ($\varepsilon_2$, $z < 0$):
1. **To find potential $V_1$ in Medium 1 ($z > 0$):** Use real charge $Q$ at $z = +h$ plus an image charge $Q'$ at $z = -h$ in a homogeneous medium of permittivity $\varepsilon_1$:
   $$V_1(x, y, z) = \frac{1}{4\pi\varepsilon_1}\left(\frac{Q}{R_1} + \frac{Q'}{R_2}\right) \qquad (z > 0)$$
2. **To find potential $V_2$ in Medium 2 ($z < 0$):** Use a single effective transmitted charge $Q''$ located at the original position $z = +h$ in a homogeneous medium of permittivity $\varepsilon_2$:
   $$V_2(x, y, z) = \frac{1}{4\pi\varepsilon_2}\left(\frac{Q''}{R_1}\right) \qquad (z < 0)$$
3. Enforcing $V_1 = V_2$ and $\varepsilon_1 \frac{\partial V_1}{\partial z} = \varepsilon_2 \frac{\partial V_2}{\partial z}$ at $z = 0$ yields the image charge amplitudes:
   $$Q' = \left(\frac{\varepsilon_1 - \varepsilon_2}{\varepsilon_1 + \varepsilon_2}\right)Q, \qquad Q'' = \left(\frac{2\varepsilon_2}{\varepsilon_1 + \varepsilon_2}\right)Q$$
   *(Notice that taking $\varepsilon_2 \to \infty$ reproduces the conducting-plane limit $Q' = -Q$ and $V_2 = 0$.)*

---

## 6.4 Separation of Variables

When potential depends on **two or three spatial coordinates** inside a boundary-value domain, **Separation of Variables** assumes a product solution $V(u_1, u_2, u_3) = X(u_1)Y(u_2)Z(u_3)$ to split the partial differential equation (PDE) into decoupled ordinary differential equations (ODEs), then combines eigenfunctions via Fourier, Bessel, or Legendre series to match boundary potentials.

### 6.4.1 Cartesian coordinates

Consider a two-dimensional rectangular trough in the $xy$-plane ($0 \le x \le a$, $0 \le y \le b$) with three grounded walls ($V(0, y) = V(a, y) = V(x, 0) = 0$) and top wall at $V(x, b) = V_0(x)$:
1. Assume $V(x, y) = X(x)Y(y)$ in $\frac{\partial^2 V}{\partial x^2} + \frac{\partial^2 V}{\partial y^2} = 0$ and divide by $XY$:
   $$\frac{1}{X}\frac{d^2 X}{dx^2} = -\frac{1}{Y}\frac{d^2 Y}{dy^2} = -k_x^2$$
   where $-k_x^2$ is the separation constant chosen so $X(x)$ oscillates and vanishes at both $x = 0$ and $x = a$.
2. Solving the separated ODEs gives $X(x) = A\cos(k_x x) + B\sin(k_x x)$ and $Y(y) = C\cosh(k_x y) + D\sinh(k_x y)$.
3. Applying $V(0, y) = 0 \implies A = 0$, $V(a, y) = 0 \implies k_x = \frac{n\pi}{a}$ ($n = 1, 2, 3, \dots$), and $V(x, 0) = 0 \implies C = 0$ yields the general eigenfunction expansion:
   $$V(x, y) = \sum_{n=1}^{\infty} B_n \sin\left(\frac{n\pi x}{a}\right)\sinh\left(\frac{n\pi y}{a}\right)$$
4. Applying the top boundary condition $V(x, b) = V_0(x)$ and Fourier sine orthogonality determines every coefficient $B_n$:
   $$B_n = \frac{2}{a\sinh(n\pi b / a)} \int_0^a V_0(x)\sin\left(\frac{n\pi x}{a}\right)dx$$

![Figure 6.4](./assets/Figure-6.4.png)
> *Figure 6.4: Two-dimensional Cartesian separation-of-variables domain ($0 \le x \le a$, $0 \le y \le b$) with grounded side/bottom walls ($V = 0$), top boundary potential $V(x, b) = V_0(x)$, and representative harmonic equipotential contours inside the rectangular trough.*

### 6.4.2 Cylindrical coordinates

Assuming $V(\rho, \phi, z) = R(\rho)\Phi(\phi)Z(z)$ in cylindrical Laplace's equation:

$$\frac{1}{R}\frac{d^2 R}{d\rho^2} + \frac{1}{\rho R}\frac{dR}{d\rho} + \frac{1}{\rho^2 \Phi}\frac{d^2 \Phi}{d\phi^2} + \frac{1}{Z}\frac{d^2 Z}{dz^2} = 0$$

1. **Axial Separation (**$\frac{1}{Z}\frac{d^2 Z}{dz^2} = \pm k^2$**):** Yields exponential/hyperbolic functions $e^{\pm kz}, \cosh(kz), \sinh(kz)$ (for $+k^2$) or trigonometric functions $\cos(kz), \sin(kz)$ (for $-k^2$).
2. **Azimuthal Separation (**$\frac{1}{\Phi}\frac{d^2 \Phi}{d\phi^2} = -n^2$**):** Single-valuedness around $2\pi$ ($V(\phi + 2\pi) = V(\phi)$) restricts $n = 0, 1, 2, \dots$ with harmonics $\cos(n\phi), \sin(n\phi)$.
3. **Radial Equation:**
   * When $k = 0$ (2D polar problem in $\rho, \phi$): $\rho^2 R'' + \rho R' - n^2 R = 0$, giving $R_0(\rho) = A_0 + B_0\ln\rho$ ($n = 0$) and $R_n(\rho) = A_n \rho^n + B_n \rho^{-n}$ ($n \ge 1$).
   * When $k \ne 0$: $\rho^2 R'' + \rho R' + (k^2\rho^2 - n^2)R = 0$, which is **Bessel's differential equation** of order $n$.

### 6.4.3 Spherical coordinates

For azimuthally symmetric problems ($\frac{\partial V}{\partial \phi} = 0$), substituting $V(r, \theta) = R(r)\Theta(\theta)$ into spherical Laplace's equation yields:

$$\frac{1}{R}\frac{d}{dr}\left(r^2\frac{dR}{dr}\right) = -\frac{1}{\Theta\sin\theta}\frac{d}{d\theta}\left(\sin\theta\frac{d\Theta}{d\theta}\right) = n(n + 1)$$

1. **Radial Euler-Cauchy Equation:** $r^2 R'' + 2r R' - n(n + 1)R = 0$ has power-law solutions $R_n(r) = A_n r^n + B_n r^{-(n+1)}$.
2. **Polar Equation:** Setting $x = \cos\theta$ transforms the $\Theta(\theta)$ ODE into **Legendre's differential equation**:
   $$(1 - x^2)\frac{d^2\Theta}{dx^2} - 2x\frac{d\Theta}{dx} + n(n + 1)\Theta = 0$$
3. **General Axisymmetric Spherical Harmonics Expansion:** Regularity at the poles $\theta = 0, \pi$ ($x = \pm 1$) requires $n = 0, 1, 2, \dots$, giving:
   $$V(r, \theta) = \sum_{n=0}^{\infty} \Big(A_n r^n + B_n r^{-(n+1)}\Big) P_n(\cos\theta)$$

### 6.4.4 Legendre and Bessel functions (overview)

| Special Function Family | Governing ODE | First Few Terms / Behavior | Primary EM Applications |
| :--- | :--- | :--- | :--- |
| **Legendre Polynomials** $P_n(\cos\theta)$ | $(1-x^2)y'' - 2xy' + n(n+1)y = 0$ | $P_0(x) = 1$, $P_1(x) = \cos\theta$, $P_2(x) = \frac{1}{2}(3\cos^2\theta - 1)$ | Conducting/dielectric sphere in uniform field, spherical multipoles |
| **Bessel Functions of 1st Kind** $J_n(k\rho)$ | $\rho^2 y'' + \rho y' + (k^2\rho^2 - n^2)y = 0$ | Oscillatory damped sinusoid-like waves, **finite at $\rho = 0$** | Interior of cylindrical cavities, circular waveguides, optical fibers |
| **Bessel Functions of 2nd Kind** $Y_n(k\rho)$ | Same as above | Singular ($Y_n(0) \to -\infty$) at origin $\rho = 0$ | Coaxial cylindrical regions ($a \le \rho \le b$) excluding $\rho = 0$ |
| **Modified Bessel Functions** $I_n(k\rho), K_n(k\rho)$ | $\rho^2 y'' + \rho y' - (k^2\rho^2 + n^2)y = 0$ | Monotonic exponential-like growth ($I_n$) and decay ($K_n$) | Cylindrical Laplace BVP with axial $\sin(kz)/\cos(kz)$ variation |

---

## 6.5 Resistance and Capacitance

### 6.5.1 Resistance of a general geometry

Consider two arbitrary conductors embedded in a homogeneous lossy medium of conductivity $\sigma$ and permittivity $\varepsilon$, held at potential difference $V_0$. Solving Laplace's equation $\nabla^2 V = 0$ in the medium gives $\mathbf{E} = -\nabla V$, steady conduction current density $\mathbf{J} = \sigma\mathbf{E}$, and total current $I = \oiint_{S_1} \sigma\mathbf{E} \cdot d\mathbf{S}$:

$$R = \frac{V_0}{I} = \frac{-\displaystyle\int_2^1 \mathbf{E} \cdot d\mathbf{l}}{\displaystyle\oiint_{S_1} \sigma\mathbf{E} \cdot d\mathbf{S}}$$

### 6.5.2 Capacitance from boundary-value problems

For the exact same two-conductor geometry with permittivity $\varepsilon$, total charge on conductor 1 is $Q = \oiint_{S_1} \varepsilon\mathbf{E} \cdot d\mathbf{S}$, giving capacitance:

$$C = \frac{Q}{V_0} = \frac{\displaystyle\oiint_{S_1} \varepsilon\mathbf{E} \cdot d\mathbf{S}}{-\displaystyle\int_2^1 \mathbf{E} \cdot d\mathbf{l}}$$

### 6.5.3 Relation RC = epsilon/sigma

Because both $R$ and $C$ are governed by the **exact same Laplace equation** $\nabla^2 V = 0$ with identical geometric boundary conditions, multiplying $R$ and $C$ cancels the geometric integrals completely:

$$R C = \left(\frac{V_0}{\sigma \oiint_{S_1} \mathbf{E} \cdot d\mathbf{S}}\right)\left(\frac{\varepsilon \oiint_{S_1} \mathbf{E} \cdot d\mathbf{S}}{V_0}\right) = \frac{\varepsilon}{\sigma} = \tau_r$$

> [!important] Key Fact
> **Universal $RC = \varepsilon/\sigma$ Duality:** For *any* two-conductor geometry filled with a homogeneous medium of parameters $(\varepsilon, \sigma)$, knowing the capacitance $C$ immediately yields the leakage resistance $R = \dfrac{\varepsilon}{\sigma C}$ (or conductance $G = \dfrac{1}{R} = \dfrac{\sigma}{\varepsilon}C$) without solving the field problem a second time!

---

## 6.6 Numerical Solution of Laplace's Equation

When conductor shapes are irregular and analytical separation of variables is impossible, numerical methods discretize the domain into grids or boundary elements.

### 6.6.1 Finite-difference method

In the **Finite-Difference Method (FDM)**, a two-dimensional region is overlaid with a uniform square mesh of grid spacing $h = \Delta x = \Delta y$, labeling interior node $(i, j)$ and its four nearest neighbors $(i+1, j)$, $(i-1, j)$, $(i, j+1)$, and $(i, j-1)$:
1. Expand $V$ in second-order central Taylor approximations along $x$ and $y$:
   $$\frac{\partial^2 V}{\partial x^2}\bigg|_{(i,j)} \approx \frac{V_{i+1,j} - 2V_{i,j} + V_{i-1,j}}{h^2}, \qquad \frac{\partial^2 V}{\partial y^2}\bigg|_{(i,j)} \approx \frac{V_{i,j+1} - 2V_{i,j} + V_{i,j-1}}{h^2}$$
2. Substituting into 2D Laplace's equation $\frac{\partial^2 V}{\partial x^2} + \frac{\partial^2 V}{\partial y^2} = 0$ yields the **five-point difference stencil** (discrete Mean-Value Property):
   $$V_{i,j} = \frac{1}{4}\Big(V_{i+1,j} + V_{i-1,j} + V_{i,j+1} + V_{i,j-1}\Big)$$
3. For Poisson's equation $\nabla^2 V = -\rho_v/\varepsilon$, $V_{i,j} = \frac{1}{4}\left(V_{i+1,j} + V_{i-1,j} + V_{i,j+1} + V_{i,j-1} + \frac{h^2 \rho_{v,i,j}}{\varepsilon}\right)$.
4. Sweeping iteratively across all free interior nodes (Jacobi, Gauss-Seidel, or Successive Over-Relaxation) until $\max |V_{i,j}^{(k+1)} - V_{i,j}^{(k)}| < \text{tolerance}$ converges to the unique discrete potential distribution.

![Figure 6.5](./assets/Figure-6.5.png)
> *Figure 6.5: Two-dimensional Finite-Difference Method (FDM) uniform square mesh of spacing $h$, highlighting the five-point computational molecule centered at interior node $(i, j)$ and its four nearest neighbors $(i\pm 1, j)$ and $(i, j\pm 1)$.*

### 6.6.2 Method of moments (overview)

Whereas FDM discretizes the entire surrounding volume/area (requiring artificial outer truncation boundaries for open regions), the **Method of Moments (MoM)** discretizes **only the conductor surfaces** into $N$ small sub-patches (or segments) carrying unknown surface charges $q_1, q_2, \dots, q_N$:
1. Express the known potential $V_m$ at the center of patch $m$ as a linear superposition of all $N$ unknown patch charges via the free-space Green's function:
   $$V_m = \sum_{n=1}^{N} P_{mn} q_n, \qquad P_{mn} \approx \begin{cases} \dfrac{1}{4\pi\varepsilon_0 |\mathbf{r}_m - \mathbf{r}_n|}, & m \ne n \\ \text{self-term integral}, & m = n \end{cases}$$
2. Inverting the $N \times N$ dense impedance/elastance matrix $[P][q] = [V]$ directly yields the exact surface charge distribution $[q] = [P]^{-1}[V]$ and total capacitance $C = \sum_{n=1}^N q_n / V_0$.

---

![Figure 6.7](./assets/Figure-6.7.png)
> *Figure 6.7: Standard electrostatic capacitance and resistance geometries: parallel-plate, coaxial cylindrical, and concentric spherical structures.*


[[INDEX|← Syllabus]] | [[05-Electric-Fields-in-Material-Space|← Previous]] | [[07-Magnetostatic-Fields|Next →]]