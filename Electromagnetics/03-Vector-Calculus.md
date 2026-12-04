---
subject: "Electromagnetics and Antenna Theory"
topic: 3
status: figures-pending
tags:
  - ec
  - electromagnetics
---

[[INDEX|← Syllabus]] | [[02-Coordinate-Systems-and-Transformation|← Previous]] | [[04-Electrostatic-Fields|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 3. Vector Calculus

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Vector Calculus))
    Differential Elements and Integrals
      Differential Length Area Volume
      Line Surface and Volume Integrals
      Closed Path and Closed Surface Integrals
    Del Operator
      Definition of Del
      Del in Cartesian Cylindrical Spherical
    Differential Vector Operators
      Gradient of a Scalar
      Divergence and Divergence Theorem
      Curl and Stokes Theorem
      Laplacian and Vector Laplacian
    Classification of Vector Fields
      Solenoidal Fields
      Irrotational Conservative Fields
      Helmholtz Theorem
      Second-Order Vector Identities
```

---

## 3.1 Differential Length, Area, and Volume

Vector calculus extends differentiation and integration to scalar and vector fields in three-dimensional space. Because electromagnetic laws—such as Faraday's law, Ampere's circuital law, and Gauss's law—relate spatial rates of change of fields to line circulations and surface fluxes, every derivation begins with the differential geometric elements $(d\mathbf{l}, d\mathbf{S}, dv)$ established in Chapter 2.

### 3.1.1 Differential displacement vector

For a general right-handed orthogonal curvilinear coordinate system $(u_1, u_2, u_3)$ with unit vectors $(\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3)$ and Lamé scale factors $(h_1, h_2, h_3)$, an infinitesimal displacement from point $P$ is:

$$d\mathbf{l} = h_1\,du_1\,\mathbf{a}_1 + h_2\,du_2\,\mathbf{a}_2 + h_3\,du_3\,\mathbf{a}_3$$

Specializing to the three standard coordinate systems gives:

1. **Cartesian $(x, y, z)$ with $(h_x, h_y, h_z) = (1, 1, 1)$:**
   $$d\mathbf{l} = dx\,\mathbf{a}_x + dy\,\mathbf{a}_y + dz\,\mathbf{a}_z$$
2. **Circular Cylindrical $(\rho, \phi, z)$ with $(h_\rho, h_\phi, h_z) = (1, \rho, 1)$:**
   $$d\mathbf{l} = d\rho\,\mathbf{a}_\rho + \rho\,d\phi\,\mathbf{a}_\phi + dz\,\mathbf{a}_z$$
3. **Spherical $(r, \theta, \phi)$ with $(h_r, h_\theta, h_\phi) = (1, r, r\sin\theta)$:**
   $$d\mathbf{l} = dr\,\mathbf{a}_r + r\,d\theta\,\mathbf{a}_\theta + r\sin\theta\,d\phi\,\mathbf{a}_\phi$$

### 3.1.2 Differential surface and volume elements

An oriented differential surface element is written $d\mathbf{S} = dS\,\mathbf{a}_n$, where $dS$ is the scalar patch area and $\mathbf{a}_n$ is the unit normal vector perpendicular to the surface.

| Coordinate System | Differential Normal Surface Elements $d\mathbf{S}$ | Differential Volume Element $dv$ |
| :--- | :--- | :--- |
| **Cartesian $(x, y, z)$** | $d\mathbf{S}_x = dy\,dz\,\mathbf{a}_x$, $\quad d\mathbf{S}_y = dx\,dz\,\mathbf{a}_y$, $\quad d\mathbf{S}_z = dx\,dy\,\mathbf{a}_z$ | $dv = dx\,dy\,dz$ |
| **Cylindrical $(\rho, \phi, z)$** | $d\mathbf{S}_\rho = \rho\,d\phi\,dz\,\mathbf{a}_\rho$, $\quad d\mathbf{S}_\phi = d\rho\,dz\,\mathbf{a}_\phi$, $\quad d\mathbf{S}_z = \rho\,d\rho\,d\phi\,\mathbf{a}_z$ | $dv = \rho\,d\rho\,d\phi\,dz$ |
| **Spherical $(r, \theta, \phi)$** | $d\mathbf{S}_r = r^2\sin\theta\,d\theta\,d\phi\,\mathbf{a}_r$, $\quad d\mathbf{S}_\theta = r\sin\theta\,dr\,d\phi\,\mathbf{a}_\theta$, $\quad d\mathbf{S}_\phi = r\,dr\,d\theta\,\mathbf{a}_\phi$ | $dv = r^2\sin\theta\,dr\,d\theta\,d\phi$ |

---


![Figure 3.8](./assets/Figure-3.8.png)
> *Figure 3.8: Side-by-side beginner comparison of differential length, surface area, and volume elements in Cartesian, Cylindrical, and Spherical coordinate systems.*

## 3.2 Line, Surface, and Volume Integrals

### 3.2.1 Line integral

Given a vector field $\mathbf{A}(\mathbf{r})$ and an oriented smooth curve $L$ extending from point $a$ to point $b$, the **line integral** of $\mathbf{A}$ along $L$ is the sum of tangential projections $\mathbf{A} \cdot d\mathbf{l} = |\mathbf{A}|\cos\theta\,dl$ along every infinitesimal segment $d\mathbf{l}$:

$$\int_L \mathbf{A} \cdot d\mathbf{l} = \int_a^b |\mathbf{A}|\cos\theta\,dl$$

* **Physical Meaning:** In electrostatics, $W = -q\int_a^b \mathbf{E} \cdot d\mathbf{l}$ represents the mechanical work required to move charge $q$ from $a$ to $b$ against electric field $\mathbf{E}$.
* **Path Dependence:** In general, $\int_a^b \mathbf{A} \cdot d\mathbf{l}$ depends on the specific path $L$ connecting $a$ and $b$. When the integral is independent of path for all endpoints, $\mathbf{A}$ is called a **conservative** vector field.

![Figure 3.1](./assets/Figure-3.1.png)
> *Figure 3.1: Geometric representation of a line integral along oriented curve $L$ from $a$ to $b$, showing differential tangent displacement $d\mathbf{l}$, local vector field $\mathbf{A}$, angle $\theta$, and a closed contour $C$ traversed counter-clockwise.*

### 3.2.2 Surface integral and flux

Given a vector field $\mathbf{A}(\mathbf{r})$ and an oriented two-dimensional surface $S$ with unit normal $\mathbf{a}_n$, the **surface integral** (or **net outward flux** $\Psi$ of $\mathbf{A}$ crossing $S$) is:

$$\Psi = \iint_S \mathbf{A} \cdot d\mathbf{S} = \iint_S (\mathbf{A} \cdot \mathbf{a}_n)\,dS$$

* **Orientation Convention:**
  * For a **closed surface** $S$ enclosing a volume $v$, $\mathbf{a}_n$ is universally defined as the **outward-pointing** unit normal.
  * For an **open surface** $S$ bounded by a closed contour $C$, $\mathbf{a}_n$ is linked to the traversal direction of $C$ by the **right-hand rule** (curling the right-hand fingers along $C$ points the thumb along $\mathbf{a}_n$).
* **Physical Meaning:** Electric flux $\Psi_E = \iint_S \mathbf{D} \cdot d\mathbf{S}$, magnetic flux $\Phi_B = \iint_S \mathbf{B} \cdot d\mathbf{S}$, and total conduction current $I = \iint_S \mathbf{J} \cdot d\mathbf{S}$ are all surface flux integrals.

![Figure 3.2](./assets/Figure-3.2.png)
> *Figure 3.2: Surface flux integral across an oriented surface $S$, illustrating differential patch area $dS$, unit normal vector $\mathbf{a}_n$, vector field $\mathbf{A}$ piercing the patch at angle $\theta$, and normal component $\mathbf{A}\cdot\mathbf{a}_n$.*

### 3.2.3 Volume integral

Given a scalar field $\rho_v(\mathbf{r})$ (such as volume charge density) or a vector field $\mathbf{F}(\mathbf{r})$ distributed throughout a three-dimensional region $v$, the **volume integrals** are:

$$Q = \iiint_v \rho_v\,dv, \qquad \mathbf{I} = \iiint_v \mathbf{F}\,dv = \mathbf{a}_x \iiint_v F_x\,dv + \mathbf{a}_y \iiint_v F_y\,dv + \mathbf{a}_z \iiint_v F_z\,dv$$

> [!warning] Common Pitfall
> **Integrating Unit Vectors in Curvilinear Coordinates:** In the vector volume integral $\iiint_v \mathbf{F}\,dv$, Cartesian unit vectors $(\mathbf{a}_x, \mathbf{a}_y, \mathbf{a}_z)$ are spatially constant and factor outside the integral, whereas cylindrical $(\mathbf{a}_\rho, \mathbf{a}_\phi)$ and spherical $(\mathbf{a}_r, \mathbf{a}_\theta, \mathbf{a}_\phi)$ unit vectors vary with position and **must** be expressed in Cartesian form before integrating!

### 3.2.4 Closed path and closed surface integrals

1. **Circulation ($\oint_C \mathbf{A} \cdot d\mathbf{l}$):** A line integral evaluated around a **closed loop** $C$ measures the net rotational swirl or **circulation** of $\mathbf{A}$ around $C$ (e.g., electromotive force $\mathcal{E} = \oint_C \mathbf{E} \cdot d\mathbf{l}$ and magnetomotive force $\mathcal{F} = \oint_C \mathbf{H} \cdot d\mathbf{l}$).
2. **Net Outward Flux ($\oiint_S \mathbf{A} \cdot d\mathbf{S}$):** A surface integral evaluated over a **closed boundary surface** $S = \partial v$ measures the net outward flux emerging from the enclosed volume $v$ (e.g., Gauss's law $\oiint_S \mathbf{D} \cdot d\mathbf{S} = Q_{\text{enc}}$).

---

## 3.3 Del Operator

### 3.3.1 Definition of del

The **del (nabla) operator** $\nabla$ is a vector differential operator that acts on scalar and vector fields to produce spatial derivatives. In Cartesian coordinates:

$$\nabla \triangleq \mathbf{a}_x \frac{\partial}{\partial x} + \mathbf{a}_y \frac{\partial}{\partial y} + \mathbf{a}_z \frac{\partial}{\partial z}$$

* **Operator Nature:** $\nabla$ is **not** a standalone vector—it has meaning only when operating on a field to its right in one of four fundamental ways:
  1. **Gradient** of a scalar $V$: $\nabla V$ (produces a **vector** field).
  2. **Divergence** of a vector $\mathbf{A}$: $\nabla \cdot \mathbf{A}$ (produces a **scalar** field).
  3. **Curl** of a vector $\mathbf{A}$: $\nabla \times \mathbf{A}$ (produces a **vector** field).
  4. **Laplacian** of a scalar $V$: $\nabla^2 V = \nabla \cdot (\nabla V)$ (produces a **scalar** field).

### 3.3.2 Del in the three coordinate systems

Because curvilinear unit vectors depend on spatial coordinates, writing $\nabla$ explicitly in curvilinear coordinates requires the Lamé scale factors $(h_1, h_2, h_3)$:

$$\nabla = \frac{\mathbf{a}_1}{h_1}\frac{\partial}{\partial u_1} + \frac{\mathbf{a}_2}{h_2}\frac{\partial}{\partial u_2} + \frac{\mathbf{a}_3}{h_3}\frac{\partial}{\partial u_3}$$

| Coordinate System | Scale Factors $(h_1, h_2, h_3)$ | Formal Del Operator $\nabla$ |
| :--- | :--- | :--- |
| **Cartesian $(x, y, z)$** | $(1,\ 1,\ 1)$ | $\mathbf{a}_x\dfrac{\partial}{\partial x} + \mathbf{a}_y\dfrac{\partial}{\partial y} + \mathbf{a}_z\dfrac{\partial}{\partial z}$ |
| **Cylindrical $(\rho, \phi, z)$** | $(1,\ \rho,\ 1)$ | $\mathbf{a}_\rho\dfrac{\partial}{\partial \rho} + \mathbf{a}_\phi\dfrac{1}{\rho}\dfrac{\partial}{\partial \phi} + \mathbf{a}_z\dfrac{\partial}{\partial z}$ |
| **Spherical $(r, \theta, \phi)$** | $(1,\ r,\ r\sin\theta)$ | $\mathbf{a}_r\dfrac{\partial}{\partial r} + \mathbf{a}_\theta\dfrac{1}{r}\dfrac{\partial}{\partial \theta} + \mathbf{a}_\phi\dfrac{1}{r\sin\theta}\dfrac{\partial}{\partial \phi}$ |

---

## 3.4 Gradient of a Scalar

### 3.4.1 Definition and geometrical meaning

Consider a differentiable scalar field $V(x, y, z)$. By the multivariable chain rule, the total differential change $dV$ across an infinitesimal displacement $d\mathbf{l} = dx\,\mathbf{a}_x + dy\,\mathbf{a}_y + dz\,\mathbf{a}_z$ is:

$$dV = \frac{\partial V}{\partial x}\,dx + \frac{\partial V}{\partial y}\,dy + \frac{\partial V}{\partial z}\,dz = \left(\frac{\partial V}{\partial x}\mathbf{a}_x + \frac{\partial V}{\partial y}\mathbf{a}_y + \frac{\partial V}{\partial z}\mathbf{a}_z\right) \cdot (dx\,\mathbf{a}_x + dy\,\mathbf{a}_y + dz\,\mathbf{a}_z) = (\nabla V) \cdot d\mathbf{l}$$

The **gradient** of scalar field $V$, denoted $\operatorname{grad} V$ or $\nabla V$, is the vector field whose dot product with any displacement $d\mathbf{l}$ equals the differential change $dV$:

$$\nabla V \triangleq \frac{\partial V}{\partial x}\mathbf{a}_x + \frac{\partial V}{\partial y}\mathbf{a}_y + \frac{\partial V}{\partial z}\mathbf{a}_z$$

* **Geometrical Interpretation:** Writing $d\mathbf{l} = dl\,\mathbf{a}_l$ gives $\frac{dV}{dl} = |\nabla V|\cos\theta$, where $\theta$ is the angle between $\nabla V$ and $\mathbf{a}_l$:
  1. **Direction of Steepest Ascent:** $\frac{dV}{dl}$ achieves its maximum positive value when $\theta = 0^\circ$ ($\mathbf{a}_l \parallel \nabla V$). Hence, $\nabla V$ points in the direction of **maximum spatial rate of increase** of $V$.
  2. **Maximum Rate Magnitude:** $|\nabla V| = \left(\frac{dV}{dl}\right)_{\max}$.
  3. **Normal to Equipotential Surfaces:** Along any level (equipotential) surface $V(x, y, z) = C$, $dV = (\nabla V) \cdot d\mathbf{l} = 0$ for every tangent vector $d\mathbf{l}$. Therefore, **$\nabla V$ is everywhere perpendicular (normal) to the constant-$V$ surface** through that point!

![Figure 3.3](./assets/Figure-3.3.png)
> *Figure 3.3: Geometrical interpretation of the gradient $\nabla V$ relative to nested level (equipotential) surfaces $V = C_1$ and $V = C_2 > C_1$, showing $\nabla V$ normal to the surface in the direction of steepest increase and its projection along an arbitrary unit direction $\mathbf{a}_l$.*

### 3.4.2 Directional derivative

The **directional derivative** of scalar field $V$ along an arbitrary unit vector $\mathbf{a}_l$ (where $|\mathbf{a}_l| = 1$) measures the rate of change of $V$ per unit distance in direction $\mathbf{a}_l$:

$$\frac{dV}{dl}\bigg|_{\mathbf{a}_l} = D_{\mathbf{a}_l} V = \nabla V \cdot \mathbf{a}_l = |\nabla V|\cos\theta$$

### 3.4.3 Properties of the gradient

For differentiable scalar fields $U, V$ and real constants $a, b$:

1. **Linearity:** $\nabla(aU + bV) = a\nabla U + b\nabla V$.
2. **Product Rule:** $\nabla(UV) = U\nabla V + V\nabla U$.
3. **Quotient Rule:** $\nabla\left(\frac{U}{V}\right) = \frac{V\nabla U - U\nabla V}{V^2}$ ($V \ne 0$).
4. **Chain Rule (Power Rule):** $\nabla(V^n) = n V^{n-1}\nabla V$, and in general $\nabla f(V) = f'(V)\nabla V$.
5. **Fundamental Theorem for Line Integrals:** $\int_a^b (\nabla V) \cdot d\mathbf{l} = V(b) - V(a)$, independent of the path between $a$ and $b$.

### 3.4.4 Gradient in three coordinate systems

Using $\nabla V = \sum_{i=1}^3 \frac{1}{h_i}\frac{\partial V}{\partial u_i}\mathbf{a}_i$:

1. **Cartesian $(x, y, z)$:**
   $$\nabla V = \frac{\partial V}{\partial x}\mathbf{a}_x + \frac{\partial V}{\partial y}\mathbf{a}_y + \frac{\partial V}{\partial z}\mathbf{a}_z$$
2. **Circular Cylindrical $(\rho, \phi, z)$:**
   $$\nabla V = \frac{\partial V}{\partial \rho}\mathbf{a}_\rho + \frac{1}{\rho}\frac{\partial V}{\partial \phi}\mathbf{a}_\phi + \frac{\partial V}{\partial z}\mathbf{a}_z$$
3. **Spherical $(r, \theta, \phi)$:**
   $$\nabla V = \frac{\partial V}{\partial r}\mathbf{a}_r + \frac{1}{r}\frac{\partial V}{\partial \theta}\mathbf{a}_\theta + \frac{1}{r\sin\theta}\frac{\partial V}{\partial \phi}\mathbf{a}_\phi$$

---

## 3.5 Divergence of a Vector and Divergence Theorem

### 3.5.1 Divergence as outflow per unit volume

The **divergence** of a vector field $\mathbf{A}$ at a point $P$, denoted $\operatorname{div}\mathbf{A}$ or $\nabla \cdot \mathbf{A}$, is defined intrinsically as the **net outward flux of $\mathbf{A}$ per unit volume** as the closed surface $S$ enclosing differential volume $\Delta v$ shrinks around $P$:

$$\operatorname{div}\mathbf{A} = \nabla \cdot \mathbf{A} \triangleq \lim_{\Delta v \to 0} \frac{\oiint_S \mathbf{A} \cdot d\mathbf{S}}{\Delta v}$$

* **Physical Interpretation:**
  * $\nabla \cdot \mathbf{A} > 0$: Point $P$ acts as a net **source** of flux (e.g., positive volume charge density $\rho_v > 0$, since $\nabla \cdot \mathbf{D} = \rho_v$).
  * $\nabla \cdot \mathbf{A} < 0$: Point $P$ acts as a net **sink** of flux (e.g., negative volume charge density $\rho_v < 0$).
  * $\nabla \cdot \mathbf{A} = 0$: All flux entering $\Delta v$ exits $\Delta v$ with zero net creation or destruction inside.

**Derivation in Cartesian Coordinates:**
Consider an infinitesimal cuboid centered at $P(x_0, y_0, z_0)$ with edges $(\Delta x, \Delta y, \Delta z)$ and volume $\Delta v = \Delta x\,\Delta y\,\Delta z$. Expanding $A_x$ to first order on the front ($x_0 + \Delta x/2$, outward normal $+\mathbf{a}_x$) and back ($x_0 - \Delta x/2$, outward normal $-\mathbf{a}_x$) faces:

$$\Phi_x = \left[A_x\left(x_0 + \frac{\Delta x}{2}, y_0, z_0\right) - A_x\left(x_0 - \frac{\Delta x}{2}, y_0, z_0\right)\right]\Delta y\,\Delta z \approx \left(\frac{\partial A_x}{\partial x}\Delta x\right)\Delta y\,\Delta z = \frac{\partial A_x}{\partial x}\,\Delta v$$

Summing the identical contributions $\Phi_y \approx \frac{\partial A_y}{\partial y}\Delta v$ and $\Phi_z \approx \frac{\partial A_z}{\partial z}\Delta v$ across all six faces, dividing by $\Delta v$, and taking $\Delta v \to 0$ yields:

$$\nabla \cdot \mathbf{A} = \frac{\partial A_x}{\partial x} + \frac{\partial A_y}{\partial y} + \frac{\partial A_z}{\partial z}$$

![Figure 3.4](./assets/Figure-3.4.png)
> *Figure 3.4: Infinitesimal cuboid volume element $\Delta v = \Delta x\,\Delta y\,\Delta z$ centered at $P(x_0, y_0, z_0)$ used to derive divergence, showing outward normal surface vectors and differential flux difference across opposite $x$-faces, alongside visual representations of positive divergence (source), negative divergence (sink), and zero divergence.*

### 3.5.2 Divergence in three coordinate systems

In general orthogonal curvilinear coordinates $(u_1, u_2, u_3)$ with scale factors $(h_1, h_2, h_3)$:

$$\nabla \cdot \mathbf{A} = \frac{1}{h_1 h_2 h_3}\left[\frac{\partial}{\partial u_1}(h_2 h_3 A_1) + \frac{\partial}{\partial u_2}(h_1 h_3 A_2) + \frac{\partial}{\partial u_3}(h_1 h_2 A_3)\right]$$

1. **Cartesian $(x, y, z)$:**
   $$\nabla \cdot \mathbf{A} = \frac{\partial A_x}{\partial x} + \frac{\partial A_y}{\partial y} + \frac{\partial A_z}{\partial z}$$
2. **Circular Cylindrical $(\rho, \phi, z)$:**
   $$\nabla \cdot \mathbf{A} = \frac{1}{\rho}\frac{\partial}{\partial \rho}(\rho A_\rho) + \frac{1}{\rho}\frac{\partial A_\phi}{\partial \phi} + \frac{\partial A_z}{\partial z}$$
3. **Spherical $(r, \theta, \phi)$:**
   $$\nabla \cdot \mathbf{A} = \frac{1}{r^2}\frac{\partial}{\partial r}(r^2 A_r) + \frac{1}{r\sin\theta}\frac{\partial}{\partial \theta}(A_\theta\sin\theta) + \frac{1}{r\sin\theta}\frac{\partial A_\phi}{\partial \phi}$$

### 3.5.3 Solenoidal fields

A vector field $\mathbf{A}$ is called **solenoidal** (or **divergence-free**) throughout a region if:

$$\nabla \cdot \mathbf{A} = 0$$

* **Key Electromagnetic Example:** Because isolated magnetic monopoles do not exist, the magnetic flux density $\mathbf{B}$ is **always solenoidal** ($\nabla \cdot \mathbf{B} = 0$), meaning magnetic field lines always form closed loops.

### 3.5.4 Divergence theorem (Gauss) and proof

**Statement of the Divergence Theorem:**
The total outward flux of a continuously differentiable vector field $\mathbf{A}$ through any closed surface $S$ equals the volume integral of the divergence of $\mathbf{A}$ over the volume $v$ enclosed by $S$:

$$\oiint_S \mathbf{A} \cdot d\mathbf{S} = \iiint_v (\nabla \cdot \mathbf{A})\,dv$$

**Proof:**
1. Subdivide the macroscopic volume $v$ into $N$ contiguous infinitesimal sub-volumes $\Delta v_k$ ($k = 1, 2, \dots, N$), each bounded by closed surface $S_k$.
2. Across every **interior** shared boundary face separating two adjacent sub-volumes $\Delta v_i$ and $\Delta v_j$, the outward unit normals are opposite ($\mathbf{a}_{n,i} = -\mathbf{a}_{n,j}$), so their outward flux contributions cancel identically:
   $$\iint_{S_{ij}} \mathbf{A} \cdot d\mathbf{S}_i + \iint_{S_{ij}} \mathbf{A} \cdot d\mathbf{S}_j = 0$$
3. Summing the closed-surface fluxes over all $N$ sub-volumes leaves **only** the flux through the outer boundary surface $S = \partial v$:
   $$\sum_{k=1}^{N} \oiint_{S_k} \mathbf{A} \cdot d\mathbf{S}_k = \oiint_S \mathbf{A} \cdot d\mathbf{S}$$
4. Rewriting each sub-volume flux using the definition of divergence and taking the limit $N \to \infty$ ($\max \Delta v_k \to 0$):
   $$\oiint_S \mathbf{A} \cdot d\mathbf{S} = \lim_{N \to \infty} \sum_{k=1}^{N} \left(\frac{\oiint_{S_k} \mathbf{A} \cdot d\mathbf{S}_k}{\Delta v_k}\right)\Delta v_k = \iiint_v (\nabla \cdot \mathbf{A})\,dv \qquad \blacksquare$$

![Figure 3.5](./assets/Figure-3.5.png)
> *Figure 3.5: Geometric proof of Gauss's Divergence Theorem showing a macroscopic volume $v$ partitioned into adjacent sub-volumes $\Delta v_i$ and $\Delta v_j$, where opposite unit normals $\mathbf{a}_{n,i} = -\mathbf{a}_{n,j}$ cancel flux across shared internal walls, leaving only net flux through outer surface $S$.*

### 3.5.5 Applications of divergence theorem

1. **Integral-to-Differential Conversion of Maxwell's Equations:** Converts Gauss's law $\oiint_S \mathbf{D} \cdot d\mathbf{S} = \iiint_v \rho_v\,dv$ into point form $\nabla \cdot \mathbf{D} = \rho_v$, and converts charge conservation $\oiint_S \mathbf{J} \cdot d\mathbf{S} = -\frac{d}{dt}\iiint_v \rho_v\,dv$ into the continuity equation $\nabla \cdot \mathbf{J} = -\frac{\partial \rho_v}{\partial t}$.
2. **Simplifying Flux Calculations:** Allows replacing a complicated multi-face closed-surface integral $\oiint_S \mathbf{A} \cdot d\mathbf{S}$ with a single volume integral $\iiint_v (\nabla \cdot \mathbf{A})\,dv$ whenever $\nabla \cdot \mathbf{A}$ is simple (e.g., constant).

---

## 3.6 Curl of a Vector and Stokes's Theorem

### 3.6.1 Curl as circulation per unit area

The **curl** of a vector field $\mathbf{A}$ at point $P$, denoted $\operatorname{curl}\mathbf{A}$ or $\nabla \times \mathbf{A}$, is an axial vector field whose component along any unit normal $\mathbf{a}_n$ equals the **maximum net circulation of $\mathbf{A}$ per unit area** as an infinitesimal closed loop $C$ bounding open patch $\Delta S$ shrinks around $P$:

$$(\nabla \times \mathbf{A}) \cdot \mathbf{a}_n \triangleq \lim_{\Delta S \to 0} \frac{\oint_C \mathbf{A} \cdot d\mathbf{l}}{\Delta S}$$

where the traversal direction of $C$ and the unit normal $\mathbf{a}_n$ obey the **right-hand rule**.

**Derivation in Cartesian Coordinates:**
To find $(\nabla \times \mathbf{A})_z$, place an infinitesimal rectangle of dimensions $\Delta x \times \Delta y$ in the $z = z_0$ plane centered at $(x_0, y_0, z_0)$, traversed counter-clockwise (so $\mathbf{a}_n = +\mathbf{a}_z$):

$$\begin{aligned}
\oint_C \mathbf{A} \cdot d\mathbf{l} &= A_x\left(x_0, y_0 - \frac{\Delta y}{2}\right)\Delta x + A_y\left(x_0 + \frac{\Delta x}{2}, y_0\right)\Delta y - A_x\left(x_0, y_0 + \frac{\Delta y}{2}\right)\Delta x - A_y\left(x_0 - \frac{\Delta x}{2}, y_0\right)\Delta y \\
&\approx \left(\frac{\partial A_y}{\partial x} - \frac{\partial A_x}{\partial y}\right)\Delta x\,\Delta y
\end{aligned}$$

Dividing by $\Delta S = \Delta x\,\Delta y$ and taking $\Delta S \to 0$ gives $(\nabla \times \mathbf{A})_z = \frac{\partial A_y}{\partial x} - \frac{\partial A_x}{\partial y}$. Cyclic permutation produces the $x$- and $y$-components, compactly written as a $3 \times 3$ determinant:

$$\nabla \times \mathbf{A} = \begin{vmatrix} \mathbf{a}_x & \mathbf{a}_y & \mathbf{a}_z \\ \dfrac{\partial}{\partial x} & \dfrac{\partial}{\partial y} & \dfrac{\partial}{\partial z} \\ A_x & A_y & A_z \end{vmatrix} = \left(\frac{\partial A_z}{\partial y} - \frac{\partial A_y}{\partial z}\right)\mathbf{a}_x + \left(\frac{\partial A_x}{\partial z} - \frac{\partial A_z}{\partial x}\right)\mathbf{a}_y + \left(\frac{\partial A_y}{\partial x} - \frac{\partial A_x}{\partial y}\right)\mathbf{a}_z$$

![Figure 3.6](./assets/Figure-3.6.png)
> *Figure 3.6: Infinitesimal rectangular loop $\Delta x \times \Delta y$ traversed counter-clockwise in the $xy$-plane to derive the $z$-component of curl $(\nabla \times \mathbf{A})_z$, illustrating the right-hand rule relating loop circulation to unit normal $\mathbf{a}_n = \mathbf{a}_z$.*

### 3.6.2 Curl in three coordinate systems

In general orthogonal curvilinear coordinates $(u_1, u_2, u_3)$ with scale factors $(h_1, h_2, h_3)$:

$$\nabla \times \mathbf{A} = \frac{1}{h_1 h_2 h_3} \begin{vmatrix} h_1\mathbf{a}_1 & h_2\mathbf{a}_2 & h_3\mathbf{a}_3 \\ \dfrac{\partial}{\partial u_1} & \dfrac{\partial}{\partial u_2} & \dfrac{\partial}{\partial u_3} \\ h_1 A_1 & h_2 A_2 & h_3 A_3 \end{vmatrix}$$

1. **Cartesian $(x, y, z)$:**
   $$\nabla \times \mathbf{A} = \left(\frac{\partial A_z}{\partial y} - \frac{\partial A_y}{\partial z}\right)\mathbf{a}_x + \left(\frac{\partial A_x}{\partial z} - \frac{\partial A_z}{\partial x}\right)\mathbf{a}_y + \left(\frac{\partial A_y}{\partial x} - \frac{\partial A_x}{\partial y}\right)\mathbf{a}_z$$
2. **Circular Cylindrical $(\rho, \phi, z)$:**
   $$\nabla \times \mathbf{A} = \left(\frac{1}{\rho}\frac{\partial A_z}{\partial \phi} - \frac{\partial A_\phi}{\partial z}\right)\mathbf{a}_\rho + \left(\frac{\partial A_\rho}{\partial z} - \frac{\partial A_z}{\partial \rho}\right)\mathbf{a}_\phi + \frac{1}{\rho}\left(\frac{\partial(\rho A_\phi)}{\partial \rho} - \frac{\partial A_\rho}{\partial \phi}\right)\mathbf{a}_z$$
3. **Spherical $(r, \theta, \phi)$:**
   $$\nabla \times \mathbf{A} = \frac{1}{r\sin\theta}\left[\frac{\partial(A_\phi\sin\theta)}{\partial \theta} - \frac{\partial A_\theta}{\partial \phi}\right]\mathbf{a}_r + \frac{1}{r}\left[\frac{1}{\sin\theta}\frac{\partial A_r}{\partial \phi} - \frac{\partial(r A_\phi)}{\partial r}\right]\mathbf{a}_\theta + \frac{1}{r}\left[\frac{\partial(r A_\theta)}{\partial r} - \frac{\partial A_r}{\partial \theta}\right]\mathbf{a}_\phi$$

### 3.6.3 Irrotational (conservative) fields

A vector field $\mathbf{A}$ is called **irrotational** (or **curl-free / conservative**) throughout a simply connected region if:

$$\nabla \times \mathbf{A} = \mathbf{0}$$

* **Equivalence Theorem:** In a simply connected domain, the following four statements are completely equivalent:
  1. $\nabla \times \mathbf{A} = \mathbf{0}$ everywhere.
  2. $\oint_C \mathbf{A} \cdot d\mathbf{l} = 0$ around every closed path $C$.
  3. $\int_a^b \mathbf{A} \cdot d\mathbf{l}$ is **path-independent** between any two points $a$ and $b$.
  4. $\mathbf{A}$ can be expressed as the negative gradient of a scalar potential: $\mathbf{A} = -\nabla V$ (e.g., electrostatic field $\mathbf{E} = -\nabla V$ satisfies $\nabla \times \mathbf{E} = \mathbf{0}$).

### 3.6.4 Stokes's theorem and proof

**Statement of Stokes's Theorem:**
The line integral (circulation) of a continuously differentiable vector field $\mathbf{A}$ around any closed contour $C$ equals the surface flux of the curl of $\mathbf{A}$ through any open surface $S$ bounded by $C$:

$$\oint_C \mathbf{A} \cdot d\mathbf{l} = \iint_S (\nabla \times \mathbf{A}) \cdot d\mathbf{S}$$

where the orientation of contour $C$ and surface normal $d\mathbf{S} = \mathbf{a}_n\,dS$ follow the right-hand rule.

**Proof:**
1. Partition the open surface $S$ into $N$ contiguous infinitesimal surface patches $\Delta S_k$ ($k = 1, 2, \dots, N$), each bounded by an oriented closed loop $C_k$ traversed in the same right-hand sense relative to $\mathbf{a}_n$.
2. Along every **interior** shared edge separating two adjacent patches $\Delta S_i$ and $\Delta S_j$, the contour segments $d\mathbf{l}_i$ and $d\mathbf{l}_j = -d\mathbf{l}_i$ are traversed in **opposite directions**, so their line integrals cancel identically:
   $$\int_{L_{ij}} \mathbf{A} \cdot d\mathbf{l}_i + \int_{L_{ij}} \mathbf{A} \cdot d\mathbf{l}_j = 0$$
3. Summing the loop circulations over all $N$ patches cancels every interior edge, leaving **only** the line integral around the outer perimeter contour $C = \partial S$:
   $$\sum_{k=1}^{N} \oint_{C_k} \mathbf{A} \cdot d\mathbf{l}_k = \oint_C \mathbf{A} \cdot d\mathbf{l}$$
4. Substituting the definition of curl $(\nabla \times \mathbf{A}) \cdot \mathbf{a}_{n,k} = \lim_{\Delta S_k \to 0} \frac{\oint_{C_k} \mathbf{A} \cdot d\mathbf{l}_k}{\Delta S_k}$ and taking $N \to \infty$ ($\max \Delta S_k \to 0$):
   $$\oint_C \mathbf{A} \cdot d\mathbf{l} = \lim_{N \to \infty} \sum_{k=1}^{N} \left(\frac{\oint_{C_k} \mathbf{A} \cdot d\mathbf{l}_k}{\Delta S_k}\right)\Delta S_k = \iint_S (\nabla \times \mathbf{A}) \cdot d\mathbf{S} \qquad \blacksquare$$

![Figure 3.7](./assets/Figure-3.7.png)
> *Figure 3.7: Geometric proof of Stokes's Theorem showing an open surface $S$ bounded by closed contour $C$ divided into infinitesimal patches $\Delta S_k$, where shared interior edges are traversed in opposite directions and cancel, leaving only the outer boundary integral $\oint_C \mathbf{A} \cdot d\mathbf{l}$.*

### 3.6.5 Applications of Stokes's theorem

1. **Integral-to-Differential Conversion of Maxwell's Curl Equations:** Converts Faraday's law $\oint_C \mathbf{E} \cdot d\mathbf{l} = -\iint_S \frac{\partial \mathbf{B}}{\partial t} \cdot d\mathbf{S}$ into point form $\nabla \times \mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t}$, and converts Ampere-Maxwell's law $\oint_C \mathbf{H} \cdot d\mathbf{l} = \iint_S \left(\mathbf{J} + \frac{\partial \mathbf{D}}{\partial t}\right) \cdot d\mathbf{S}$ into $\nabla \times \mathbf{H} = \mathbf{J} + \frac{\partial \mathbf{D}}{\partial t}$.
2. **Surface Independence:** Because $\oint_C \mathbf{A} \cdot d\mathbf{l}$ depends only on the boundary curve $C$, $\iint_S (\nabla \times \mathbf{A}) \cdot d\mathbf{S}$ has the **exact same value** across *any* cap surface $S$ sharing the same boundary rim $C$, and vanishes identically over any closed surface ($\oiint_S (\nabla \times \mathbf{A}) \cdot d\mathbf{S} = 0$).

---

## 3.7 Laplacian of a Scalar

### 3.7.1 Laplacian in three coordinate systems

The **scalar Laplacian** of a twice-differentiable scalar field $V$, denoted $\nabla^2 V$, is defined as the **divergence of the gradient** of $V$:

$$\nabla^2 V \triangleq \nabla \cdot (\nabla V)$$

In general orthogonal curvilinear coordinates $(u_1, u_2, u_3)$ with scale factors $(h_1, h_2, h_3)$:

$$\nabla^2 V = \frac{1}{h_1 h_2 h_3}\left[\frac{\partial}{\partial u_1}\left(\frac{h_2 h_3}{h_1}\frac{\partial V}{\partial u_1}\right) + \frac{\partial}{\partial u_2}\left(\frac{h_1 h_3}{h_2}\frac{\partial V}{\partial u_2}\right) + \frac{\partial}{\partial u_3}\left(\frac{h_1 h_2}{h_3}\frac{\partial V}{\partial u_3}\right)\right]$$

1. **Cartesian $(x, y, z)$:**
   $$\nabla^2 V = \frac{\partial^2 V}{\partial x^2} + \frac{\partial^2 V}{\partial y^2} + \frac{\partial^2 V}{\partial z^2}$$
2. **Circular Cylindrical $(\rho, \phi, z)$:**
   $$\nabla^2 V = \frac{1}{\rho}\frac{\partial}{\partial \rho}\left(\rho\frac{\partial V}{\partial \rho}\right) + \frac{1}{\rho^2}\frac{\partial^2 V}{\partial \phi^2} + \frac{\partial^2 V}{\partial z^2}$$
3. **Spherical $(r, \theta, \phi)$:**
   $$\nabla^2 V = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial V}{\partial r}\right) + \frac{1}{r^2\sin\theta}\frac{\partial}{\partial \theta}\left(\sin\theta\frac{\partial V}{\partial \theta}\right) + \frac{1}{r^2\sin^2\theta}\frac{\partial^2 V}{\partial \phi^2}$$

### 3.7.2 Vector Laplacian

The **vector Laplacian** $\nabla^2 \mathbf{A}$ is a coordinate-independent vector differential operator defined through the second-order identity:

$$\nabla^2 \mathbf{A} \triangleq \nabla(\nabla \cdot \mathbf{A}) - \nabla \times (\nabla \times \mathbf{A})$$

* **Cartesian Simplification:** In Cartesian coordinates **only**, the vector Laplacian reduces to taking the scalar Laplacian of each component independently:
  $$\nabla^2 \mathbf{A} = (\nabla^2 A_x)\mathbf{a}_x + (\nabla^2 A_y)\mathbf{a}_y + (\nabla^2 A_z)\mathbf{a}_z \qquad (\text{Cartesian only!})$$

> [!warning] Common Pitfall
> **Vector Laplacian in Cylindrical and Spherical Coordinates:** Because curvilinear unit vectors vary with position, $(\nabla^2 \mathbf{A})_\rho \ne \nabla^2 A_\rho$ and $(\nabla^2 \mathbf{A})_r \ne \nabla^2 A_r$! In cylindrical or spherical coordinates, always evaluate $\nabla^2 \mathbf{A}$ via its coordinate-invariant definition $\nabla(\nabla \cdot \mathbf{A}) - \nabla \times (\nabla \times \mathbf{A})$.

### 3.7.3 Harmonic functions

A twice-continuously differentiable scalar field $V$ is called a **harmonic function** in a region if it satisfies **Laplace's equation**:

$$\nabla^2 V = 0$$

* **Key Properties in Electrostatics:** Electrostatic potential $V$ is harmonic in any **charge-free** region ($\rho_v = 0$, since $\nabla^2 V = -\rho_v/\varepsilon = 0$). Harmonic functions obey the **Mean-Value Property** (the value of $V$ at the center of any empty sphere equals its average over the sphere's surface) and the **Maximum/Minimum Principle** (no local extrema can exist in the interior of a charge-free region; extrema occur strictly on boundary conductors).

---

## 3.8 Classification of Vector Fields

### 3.8.1 Solenoidal fields

A vector field $\mathbf{F}$ is **solenoidal** if $\nabla \cdot \mathbf{F} = 0$ everywhere. By the null identity $\nabla \cdot (\nabla \times \mathbf{A}) \equiv 0$, every solenoidal field can be represented as the **curl of a vector potential** $\mathbf{A}$:

$$\nabla \cdot \mathbf{F} = 0 \qquad \Longleftrightarrow \qquad \mathbf{F} = \nabla \times \mathbf{A}$$

*(Note that $\mathbf{A}$ is not unique: adding $\nabla\Lambda$ for any scalar gauge function $\Lambda$ yields the same $\mathbf{F}$ since $\nabla \times (\mathbf{A} + \nabla\Lambda) = \nabla \times \mathbf{A}$.)*

### 3.8.2 Irrotational fields

A vector field $\mathbf{F}$ is **irrotational (conservative)** if $\nabla \times \mathbf{F} = \mathbf{0}$ everywhere. By the null identity $\nabla \times (\nabla V) \equiv \mathbf{0}$, every irrotational field on a simply connected domain can be expressed as the **negative gradient of a scalar potential** $V$:

$$\nabla \times \mathbf{F} = \mathbf{0} \qquad \Longleftrightarrow \qquad \mathbf{F} = -\nabla V$$

| Field Class | Differential Condition | Integral Condition | Potential Representation | Physical EM Example |
| :--- | :--- | :--- | :--- | :--- |
| **Irrotational & Solenoidal** | $\nabla \times \mathbf{F} = \mathbf{0},\ \nabla \cdot \mathbf{F} = 0$ | $\oint_C \mathbf{F}\cdot d\mathbf{l} = 0,\ \oiint_S \mathbf{F}\cdot d\mathbf{S} = 0$ | $\mathbf{F} = -\nabla V$ with $\nabla^2 V = 0$ | Electrostatic $\mathbf{E}$ in charge-free space |
| **Irrotational & Non-Solenoidal** | $\nabla \times \mathbf{F} = \mathbf{0},\ \nabla \cdot \mathbf{F} = \rho_v/\varepsilon \ne 0$ | $\oint_C \mathbf{F}\cdot d\mathbf{l} = 0,\ \oiint_S \mathbf{F}\cdot d\mathbf{S} \ne 0$ | $\mathbf{F} = -\nabla V$ with $\nabla^2 V = -\rho_v/\varepsilon$ | Electrostatic $\mathbf{E}$ inside volume charge $\rho_v$ |
| **Solenoidal & Rotational** | $\nabla \cdot \mathbf{F} = 0,\ \nabla \times \mathbf{F} = \mu\mathbf{J} \ne \mathbf{0}$ | $\oiint_S \mathbf{F}\cdot d\mathbf{S} = 0,\ \oint_C \mathbf{F}\cdot d\mathbf{l} \ne 0$ | $\mathbf{F} = \nabla \times \mathbf{A}$ with $\nabla \cdot \mathbf{A} = 0$ | Magnetostatic $\mathbf{B}$ inside current density $\mathbf{J}$ |
| **General (Rotational & Non-Solenoidal)** | $\nabla \cdot \mathbf{F} \ne 0,\ \nabla \times \mathbf{F} \ne \mathbf{0}$ | Both closed integrals nonzero | $\mathbf{F} = -\nabla V + \nabla \times \mathbf{A}$ | Time-varying electromagnetic $\mathbf{E}(\mathbf{r}, t)$ |

```mermaid
flowchart TD
    F["General Smooth Vector Field F(r)"]
    F --> D{"Is div F = 0?"}
    D -- "Yes (Solenoidal)" --> C1{"Is curl F = 0?"}
    D -- "No (Has Sources/Sinks)" --> C2{"Is curl F = 0?"}
    C1 -- "Yes" --> T1["Laplacian / Harmonic Field: F = -grad V, div(grad V) = 0"]
    C1 -- "No" --> T2["Purely Solenoidal Field: F = curl A (e.g., Magnetostatic B)"]
    C2 -- "Yes" --> T3["Purely Irrotational Field: F = -grad V (e.g., Electrostatic E)"]
    C2 -- "No" --> T4["General Helmholtz Field: F = -grad V + curl A (e.g., Time-Varying E)"]
```

### 3.8.3 Helmholtz theorem

**Statement of Helmholtz's Theorem (Fundamental Theorem of Vector Calculus):**
Any sufficiently smooth vector field $\mathbf{F}(\mathbf{r})$ that vanishes faster than $1/r$ as $r \to \infty$ is **uniquely determined** by specifying both its **divergence** $\nabla \cdot \mathbf{F} = s(\mathbf{r})$ (source density) and its **curl** $\nabla \times \mathbf{F} = \mathbf{c}(\mathbf{r})$ (vorticity density) everywhere in space, and decomposes orthogonally into an **irrotational (longitudinal)** component and a **solenoidal (transverse)** component:

$$\mathbf{F}(\mathbf{r}) = -\nabla V(\mathbf{r}) + \nabla \times \mathbf{A}(\mathbf{r})$$

where the scalar potential $V(\mathbf{r})$ and vector potential $\mathbf{A}(\mathbf{r})$ are given explicitly by the three-dimensional Green's function integrals:

$$V(\mathbf{r}) = \frac{1}{4\pi}\iiint_{\mathbb{R}^3} \frac{\nabla' \cdot \mathbf{F}(\mathbf{r}')}{|\mathbf{r} - \mathbf{r}'|}\,dv', \qquad \mathbf{A}(\mathbf{r}) = \frac{1}{4\pi}\iiint_{\mathbb{R}^3} \frac{\nabla' \times \mathbf{F}(\mathbf{r}')}{|\mathbf{r} - \mathbf{r}'|}\,dv'$$

> [!important] Key Fact
> **Why Maxwell's Equations Have Exactly Four Equations:** By Helmholtz's theorem, uniquely specifying the static electric field $\mathbf{E}$ requires two equations—its divergence ($\nabla \cdot \mathbf{E} = \rho_v/\varepsilon_0$) and its curl ($\nabla \times \mathbf{E} = \mathbf{0}$). Likewise, uniquely specifying the static magnetic field $\mathbf{B}$ requires two equations—its divergence ($\nabla \cdot \mathbf{B} = 0$) and its curl ($\nabla \times \mathbf{B} = \mu_0\mathbf{J}$).

### 3.8.4 Summary of vector identities

For scalar fields $U, V$ and vector fields $\mathbf{A}, \mathbf{B}$:

1. **Product Rules for Gradient:**
   $$\nabla(UV) = U\nabla V + V\nabla U$$
   $$\nabla(\mathbf{A} \cdot \mathbf{B}) = (\mathbf{A} \cdot \nabla)\mathbf{B} + (\mathbf{B} \cdot \nabla)\mathbf{A} + \mathbf{A} \times (\nabla \times \mathbf{B}) + \mathbf{B} \times (\nabla \times \mathbf{A})$$
2. **Product Rules for Divergence:**
   $$\nabla \cdot (V\mathbf{A}) = V(\nabla \cdot \mathbf{A}) + \mathbf{A} \cdot (\nabla V)$$
   $$\nabla \cdot (\mathbf{A} \times \mathbf{B}) = \mathbf{B} \cdot (\nabla \times \mathbf{A}) - \mathbf{A} \cdot (\nabla \times \mathbf{B}) \qquad (\text{Poynting's Theorem Identity})$$
3. **Product Rules for Curl:**
   $$\nabla \times (V\mathbf{A}) = V(\nabla \times \mathbf{A}) + (\nabla V) \times \mathbf{A}$$
   $$\nabla \times (\mathbf{A} \times \mathbf{B}) = \mathbf{A}(\nabla \cdot \mathbf{B}) - \mathbf{B}(\nabla \cdot \mathbf{A}) + (\mathbf{B} \cdot \nabla)\mathbf{A} - (\mathbf{A} \cdot \nabla)\mathbf{B}$$

### 3.8.5 Second-order vector operations

Applying $\nabla$ twice to scalar and vector fields yields five foundational second-order identities:

1. **Curl of a Gradient is Identically Zero (Conservative Null Identity):**
   $$\nabla \times (\nabla V) \equiv \mathbf{0}$$
2. **Divergence of a Curl is Identically Zero (Solenoidal Null Identity):**
   $$\nabla \cdot (\nabla \times \mathbf{A}) \equiv 0$$
3. **Divergence of a Gradient (Scalar Laplacian):**
   $$\nabla \cdot (\nabla V) = \nabla^2 V$$
4. **Curl of a Curl (Wave Equation Identity):**
   $$\nabla \times (\nabla \times \mathbf{A}) = \nabla(\nabla \cdot \mathbf{A}) - \nabla^2 \mathbf{A}$$
5. **Gradient of a Divergence:**
   $$\nabla(\nabla \cdot \mathbf{A}) = \nabla \times (\nabla \times \mathbf{A}) + \nabla^2 \mathbf{A}$$

---

![Figure 3.9](./assets/Figure-3.9.png)
> *Figure 3.9: Helmholtz classification of vector fields illustrating solenoidal ($\nabla \cdot \mathbf{F} = 0$, closed loops), irrotational ($\nabla \times \mathbf{F} = 0$, radial/conservative), and general fields.*


[[INDEX|← Syllabus]] | [[02-Coordinate-Systems-and-Transformation|← Previous]] | [[04-Electrostatic-Fields|Next →]]