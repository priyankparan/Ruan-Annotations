---
subject: "Electromagnetics and Antenna Theory"
topic: 2
status: figures-pending
tags:
  - ec
  - electromagnetics
---

[[INDEX|← Syllabus]] | [[01-Vector-Algebra|← Previous]] | [[03-Vector-Calculus|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 2. Coordinate Systems and Transformation

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Coordinate Systems and Transformation))
    Cartesian Coordinates
      Coordinates x y z and Base Vectors
      Differential Length Area Volume
    Circular Cylindrical Coordinates
      Coordinates rho phi z and Unit Vectors
      Differential Elements
      Position Vector in Cylindrical
      Relation to Cartesian
    Spherical Coordinates
      Coordinates r theta phi and Unit Vectors
      Differential Elements
      Relation to Cartesian
    Coordinate Transformation
      Point and Vector Transformations
      Orthogonal Transformation Matrices
      Cartesian Cylindrical Spherical Conversions
    Constant-Coordinate Surfaces
      Planes Cylinders Cones Spheres
      Orthogonality of Coordinate Surfaces
      Scale Factors and Metric Coefficients
    General Orthogonal Curvilinear Coordinates
      Lame Scale Factors h1 h2 h3
      Differential Elements in Curvilinear Systems
```

---

## 2.1 Cartesian Coordinates

Selecting a coordinate system that matches the physical symmetry of a charge, current, waveguide, or antenna geometry reduces complex three-dimensional vector field problems into simple one-dimensional equations. The three standard right-handed orthogonal systems in electromagnetics are **Cartesian (rectangular)**, **circular cylindrical**, and **spherical**.

### 2.1.1 Coordinates, unit vectors, and base vectors

1. **Coordinate Variables:** A point $P$ is located by three mutually perpendicular signed distances $(x, y, z)$ from three intersecting reference planes ($x = 0$, $y = 0$, $z = 0$):
   $$-\infty < x < \infty, \qquad -\infty < y < \infty, \qquad -\infty < z < \infty$$
2. **Base Unit Vectors ($\mathbf{a}_x, \mathbf{a}_y, \mathbf{a}_z$):** Constant in both magnitude ($1$) and spatial direction everywhere in space, forming a right-handed orthonormal triad:
   $$\mathbf{a}_x \times \mathbf{a}_y = \mathbf{a}_z, \qquad \mathbf{a}_y \times \mathbf{a}_z = \mathbf{a}_x, \qquad \mathbf{a}_z \times \mathbf{a}_x = \mathbf{a}_y$$
3. **General Vector & Position Vector:**
   $$\mathbf{A} = A_x\,\mathbf{a}_x + A_y\,\mathbf{a}_y + A_z\,\mathbf{a}_z, \qquad \mathbf{r} = x\,\mathbf{a}_x + y\,\mathbf{a}_y + z\,\mathbf{a}_z$$

### 2.1.2 Differential length, area, and volume

Displacing point $P(x, y, z)$ by infinitesimal increments $(dx, dy, dz)$ traces an elementary rectangular parallelepiped (cuboid):

1. **Differential Displacement Vector ($d\mathbf{l}$):**
   $$d\mathbf{l} = dx\,\mathbf{a}_x + dy\,\mathbf{a}_y + dz\,\mathbf{a}_z, \qquad dl = |d\mathbf{l}| = \sqrt{dx^2 + dy^2 + dz^2}$$
2. **Differential Normal Surface Elements ($d\mathbf{S}$):** Three directed area elements corresponding to the faces of constant $x$, constant $y$, and constant $z$:
   $$d\mathbf{S}_x = dy\,dz\,\mathbf{a}_x, \qquad d\mathbf{S}_y = dx\,dz\,\mathbf{a}_y, \qquad d\mathbf{S}_z = dx\,dy\,\mathbf{a}_z$$
3. **Differential Volume Element ($dv$):**
   $$dv = dx\,dy\,dz$$

![Figure 2.1](./assets/Figure-2.1.png)
> *Figure 2.1: Cartesian coordinate system showing point $P(x, y, z)$, constant base unit vectors $(\mathbf{a}_x, \mathbf{a}_y, \mathbf{a}_z)$, and the differential cuboid element with edges $dx, dy, dz$, differential faces $d\mathbf{S}$, and volume $dv = dx\,dy\,dz$.*

---

## 2.2 Circular Cylindrical Coordinates

**Circular cylindrical coordinates** are ideal for geometries with axial symmetry—such as infinitely long line charges, coaxial cables, cylindrical waveguides, optical fibers, and straight current-carrying wires.

### 2.2.1 Coordinates and unit vectors

1. **Coordinate Variables $(\rho, \phi, z)$:**
   * **Radial distance ($\rho$):** Perpendicular distance from the $z$-axis ($0 \le \rho < \infty$).
   * **Azimuthal angle ($\phi$):** Angle measured counter-clockwise in the $xy$-plane from the positive $+x$-axis ($0 \le \phi < 2\pi$).
   * **Axial height ($z$):** Signed distance along the $z$-axis, identical to Cartesian $z$ ($-\infty < z < \infty$).
2. **Base Unit Vectors $(\mathbf{a}_\rho, \mathbf{a}_\phi, \mathbf{a}_z)$:**
   * $\mathbf{a}_\rho$: Points radially outward perpendicular to the $z$-axis in the direction of increasing $\rho$.
   * $\mathbf{a}_\phi$: Points tangentially in the direction of increasing $\phi$ (counter-clockwise when viewed from $+z$).
   * $\mathbf{a}_z$: Points parallel to the positive $+z$-axis.
   * **Right-Handed Orthonormal Triad:**
     $$\mathbf{a}_\rho \times \mathbf{a}_\phi = \mathbf{a}_z, \qquad \mathbf{a}_\phi \times \mathbf{a}_z = \mathbf{a}_\rho, \qquad \mathbf{a}_z \times \mathbf{a}_\rho = \mathbf{a}_\phi$$

> [!warning] Common Pitfall
> **Unit Vectors $\mathbf{a}_\rho$ and $\mathbf{a}_\phi$ Vary in Direction with $\phi$!** Unlike Cartesian unit vectors, $\mathbf{a}_\rho(\phi)$ and $\mathbf{a}_\phi(\phi)$ rotate as a point moves around the $z$-axis ($\frac{\partial \mathbf{a}_\rho}{\partial \phi} = \mathbf{a}_\phi$ and $\frac{\partial \mathbf{a}_\phi}{\partial \phi} = -\mathbf{a}_\rho$). Never pull $\mathbf{a}_\rho$ or $\mathbf{a}_\phi$ outside an integral over $\phi$ without first expressing them in terms of fixed Cartesian unit vectors!

### 2.2.2 Differential elements

Increasing $(\rho, \phi, z)$ by $(d\rho, d\phi, dz)$ produces orthogonal arc lengths $dl_\rho = d\rho$, $dl_\phi = \rho\,d\phi$, and $dl_z = dz$:

1. **Differential Displacement Vector ($d\mathbf{l}$):**
   $$d\mathbf{l} = d\rho\,\mathbf{a}_\rho + \rho\,d\phi\,\mathbf{a}_\phi + dz\,\mathbf{a}_z$$
2. **Differential Normal Surface Elements ($d\mathbf{S}$):**
   $$d\mathbf{S}_\rho = \rho\,d\phi\,dz\,\mathbf{a}_\rho \quad (\text{curved cylindrical wall}), \qquad d\mathbf{S}_\phi = d\rho\,dz\,\mathbf{a}_\phi \quad (\text{meridional half-plane}), \qquad d\mathbf{S}_z = \rho\,d\rho\,d\phi\,\mathbf{a}_z \quad (\text{annular disk})$$
3. **Differential Volume Element ($dv$):**
   $$dv = \rho\,d\rho\,d\phi\,dz$$

![Figure 2.2](./assets/Figure-2.2.png)
> *Figure 2.2: Circular cylindrical coordinate system showing coordinates $(\rho, \phi, z)$, mutually orthogonal unit vectors $(\mathbf{a}_\rho, \mathbf{a}_\phi, \mathbf{a}_z)$, and the differential volume wedge with edge lengths $d\rho$, $\rho\,d\phi$, and $dz$.*

### 2.2.3 Position vector in cylindrical coordinates

Because the radial vector in the $xy$-plane has length $\rho$ along $\mathbf{a}_\rho$ and zero component along $\mathbf{a}_\phi$, the position vector $\mathbf{r}$ from the origin to $P(\rho, \phi, z)$ has **no $\mathbf{a}_\phi$ term**:

$$\mathbf{r} = \rho\,\mathbf{a}_\rho + z\,\mathbf{a}_z$$

### 2.2.4 Relation to Cartesian coordinates

Projecting $\rho$ onto the $x$- and $y$-axes in the $z = 0$ plane relates point coordinates directly:

$$x = \rho\cos\phi, \qquad y = \rho\sin\phi, \qquad z = z$$

$$\rho = \sqrt{x^2 + y^2} \ge 0, \qquad \phi = \operatorname{atan2}(y, x) \in [0, 2\pi), \qquad z = z$$

---

## 2.3 Spherical Coordinates

**Spherical coordinates** are the natural framework for point charges, spherical shells, Hertzian dipoles, far-field antenna radiation patterns, and radar propagation.

### 2.3.1 Coordinates and unit vectors

1. **Coordinate Variables $(r, \theta, \phi)$:**
   * **Radial distance ($r$):** Euclidean distance from the coordinate origin $O$ to point $P$ ($0 \le r < \infty$).
   * **Polar (colatitude / zenith) angle ($\theta$):** Angle measured downward from the positive $+z$-axis to the position vector $\mathbf{r}$ ($0 \le \theta \le \pi$).
   * **Azimuthal angle ($\phi$):** Same azimuthal angle in the $xy$-plane measured counter-clockwise from the $+x$-axis as in cylindrical coordinates ($0 \le \phi < 2\pi$).
2. **Base Unit Vectors $(\mathbf{a}_r, \mathbf{a}_\theta, \mathbf{a}_\phi)$:**
   * $\mathbf{a}_r$: Points radially outward away from the origin in the direction of increasing $r$.
   * $\mathbf{a}_\theta$: Points southward along a meridian of constant $\phi$ in the direction of increasing $\theta$ (away from $+z$ toward $-z$).
   * $\mathbf{a}_\phi$: Points eastward along a parallel of latitude in the direction of increasing $\phi$.
   * **Right-Handed Orthonormal Triad:**
     $$\mathbf{a}_r \times \mathbf{a}_\theta = \mathbf{a}_\phi, \qquad \mathbf{a}_\theta \times \mathbf{a}_\phi = \mathbf{a}_r, \qquad \mathbf{a}_\phi \times \mathbf{a}_r = \mathbf{a}_\theta$$
   * **Position Vector:** $\mathbf{r} = r\,\mathbf{a}_r$.

### 2.3.2 Differential elements

Increasing $(r, \theta, \phi)$ by $(dr, d\theta, d\phi)$ produces orthogonal arc lengths $dl_r = dr$, $dl_\theta = r\,d\theta$, and $dl_\phi = r\sin\theta\,d\phi$:

1. **Differential Displacement Vector ($d\mathbf{l}$):**
   $$d\mathbf{l} = dr\,\mathbf{a}_r + r\,d\theta\,\mathbf{a}_\theta + r\sin\theta\,d\phi\,\mathbf{a}_\phi$$
2. **Differential Normal Surface Elements ($d\mathbf{S}$):**
   $$d\mathbf{S}_r = r^2\sin\theta\,d\theta\,d\phi\,\mathbf{a}_r \quad (\text{spherical patch}), \qquad d\mathbf{S}_\theta = r\sin\theta\,dr\,d\phi\,\mathbf{a}_\theta \quad (\text{conical surface}), \qquad d\mathbf{S}_\phi = r\,dr\,d\theta\,\mathbf{a}_\phi \quad (\text{meridional wedge})$$
3. **Differential Volume Element ($dv$):**
   $$dv = r^2\sin\theta\,dr\,d\theta\,d\phi$$

![Figure 2.3](./assets/Figure-2.3.png)
> *Figure 2.3: Spherical coordinate system showing radial distance $r$, polar angle $\theta$ from $+z$, azimuthal angle $\phi$ from $+x$, unit vector triad $(\mathbf{a}_r, \mathbf{a}_\theta, \mathbf{a}_\phi)$, and differential volume cell $dv = r^2\sin\theta\,dr\,d\theta\,d\phi$.*

### 2.3.3 Relation to Cartesian coordinates

Since the horizontal projection of $r$ onto the $xy$-plane has length $\rho = r\sin\theta$:

$$x = r\sin\theta\cos\phi, \qquad y = r\sin\theta\sin\phi, \qquad z = r\cos\theta$$

$$r = \sqrt{x^2 + y^2 + z^2} \ge 0, \qquad \theta = \arccos\left(\frac{z}{\sqrt{x^2 + y^2 + z^2}}\right) \in [0, \pi], \qquad \phi = \operatorname{atan2}(y, x) \in [0, 2\pi)$$

---


![Figure 2.7](./assets/Figure-2.7.png)
> *Figure 2.7: Side-by-side beginner comparison locating the same 3D point $P$ in Cartesian $(x, y, z)$, Cylindrical $(\rho, \phi, z)$, and Spherical $(r, \theta, \phi)$ coordinates, contrasting $\rho$ vs. $r$ and $\theta$ from $+z$ vs. $\phi$ from $+x$.*

## 2.4 Coordinate Transformation

Converting a vector field between two coordinate systems requires **two distinct steps**: (1) transforming the **vector components** via unit-vector dot products, and (2) transforming the **coordinate variables** $(x, y, z) \leftrightarrow (\rho, \phi, z) \leftrightarrow (r, \theta, \phi)$ inside those component expressions.

### 2.4.1 Point transformation between systems

| Conversion Pair | Forward Point Relations | Inverse Point Relations |
| :--- | :--- | :--- |
| **Cartesian $\leftrightarrow$ Cylindrical** | $\rho = \sqrt{x^2 + y^2},\ \phi = \operatorname{atan2}(y, x),\ z = z$ | $x = \rho\cos\phi,\ y = \rho\sin\phi,\ z = z$ |
| **Cartesian $\leftrightarrow$ Spherical** | $r = \sqrt{x^2 + y^2 + z^2},\ \theta = \arccos(z/r),\ \phi = \operatorname{atan2}(y, x)$ | $x = r\sin\theta\cos\phi,\ y = r\sin\theta\sin\phi,\ z = r\cos\theta$ |
| **Cylindrical $\leftrightarrow$ Spherical** | $r = \sqrt{\rho^2 + z^2},\ \theta = \operatorname{atan2}(\rho, z),\ \phi = \phi$ | $\rho = r\sin\theta,\ \phi = \phi,\ z = r\cos\theta$ |

### 2.4.2 Vector transformation between systems

To express a vector $\mathbf{A} = A_x\mathbf{a}_x + A_y\mathbf{a}_y + A_z\mathbf{a}_z$ in cylindrical components $(A_\rho, A_\phi, A_z)$, take the dot product of $\mathbf{A}$ with each target unit vector:

$$A_\rho = \mathbf{A} \cdot \mathbf{a}_\rho = A_x(\mathbf{a}_x \cdot \mathbf{a}_\rho) + A_y(\mathbf{a}_y \cdot \mathbf{a}_\rho) + A_z(\mathbf{a}_z \cdot \mathbf{a}_\rho)$$

and identically for $A_\phi = \mathbf{A} \cdot \mathbf{a}_\phi$ and $A_z = \mathbf{A} \cdot \mathbf{a}_z$.

**Derivation of Unit-Vector Dot Products:**
1. **Cylindrical $\leftrightarrow$ Cartesian:** In the $xy$-plane, $\mathbf{a}_\rho = \cos\phi\,\mathbf{a}_x + \sin\phi\,\mathbf{a}_y$ and $\mathbf{a}_\phi = -\sin\phi\,\mathbf{a}_x + \cos\phi\,\mathbf{a}_y$, giving:
   $$\mathbf{a}_x \cdot \mathbf{a}_\rho = \cos\phi, \quad \mathbf{a}_y \cdot \mathbf{a}_\rho = \sin\phi, \quad \mathbf{a}_x \cdot \mathbf{a}_\phi = -\sin\phi, \quad \mathbf{a}_y \cdot \mathbf{a}_\phi = \cos\phi, \quad \mathbf{a}_z \cdot \mathbf{a}_z = 1$$
2. **Spherical $\leftrightarrow$ Cylindrical:** In the vertical meridional plane containing $\mathbf{a}_\rho$ and $\mathbf{a}_z$, $\mathbf{a}_r = \sin\theta\,\mathbf{a}_\rho + \cos\theta\,\mathbf{a}_z$ and $\mathbf{a}_\theta = \cos\theta\,\mathbf{a}_\rho - \sin\theta\,\mathbf{a}_z$, while $\mathbf{a}_\phi$ is shared identically. Substituting $\mathbf{a}_\rho = \cos\phi\,\mathbf{a}_x + \sin\phi\,\mathbf{a}_y$ yields all spherical-to-Cartesian unit vector projections:
   $$\mathbf{a}_r = \sin\theta\cos\phi\,\mathbf{a}_x + \sin\theta\sin\phi\,\mathbf{a}_y + \cos\theta\,\mathbf{a}_z$$
   $$\mathbf{a}_\theta = \cos\theta\cos\phi\,\mathbf{a}_x + \cos\theta\sin\phi\,\mathbf{a}_y - \sin\theta\,\mathbf{a}_z$$
   $$\mathbf{a}_\phi = -\sin\phi\,\mathbf{a}_x + \cos\phi\,\mathbf{a}_y$$

![Figure 2.4](./assets/Figure-2.4.png)
> *Figure 2.4: Geometric projection of unit vectors in (a) the horizontal $xy$-plane showing $(\mathbf{a}_\rho, \mathbf{a}_\phi)$ relative to $(\mathbf{a}_x, \mathbf{a}_y)$ at angle $\phi$, and (b) the vertical meridional $\rho z$-plane showing $(\mathbf{a}_r, \mathbf{a}_\theta)$ relative to $(\mathbf{a}_\rho, \mathbf{a}_z)$ at polar angle $\theta$.*

### 2.4.3 Transformation matrices

Because every transformation connects two orthonormal bases, every transformation matrix $\mathbf{T}$ is **orthogonal** ($\mathbf{T}^{-1} = \mathbf{T}^T$ and $\det\mathbf{T} = +1$), so the inverse transformation matrix is obtained immediately by **taking the transpose**!

### 2.4.4 Cartesian to cylindrical and spherical

1. **Cartesian $\leftrightarrow$ Cylindrical Vector Transformation:**
   $$\begin{bmatrix} A_\rho \\ A_\phi \\ A_z \end{bmatrix} = \begin{bmatrix} \cos\phi & \sin\phi & 0 \\ -\sin\phi & \cos\phi & 0 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} A_x \\ A_y \\ A_z \end{bmatrix} \qquad \Longleftrightarrow \qquad \begin{bmatrix} A_x \\ A_y \\ A_z \end{bmatrix} = \begin{bmatrix} \cos\phi & -\sin\phi & 0 \\ \sin\phi & \cos\phi & 0 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} A_\rho \\ A_\phi \\ A_z \end{bmatrix}$$
2. **Cartesian $\leftrightarrow$ Spherical Vector Transformation:**
   $$\begin{bmatrix} A_r \\ A_\theta \\ A_\phi \end{bmatrix} = \begin{bmatrix} \sin\theta\cos\phi & \sin\theta\sin\phi & \cos\theta \\ \cos\theta\cos\phi & \cos\theta\sin\phi & -\sin\theta \\ -\sin\phi & \cos\phi & 0 \end{bmatrix} \begin{bmatrix} A_x \\ A_y \\ A_z \end{bmatrix} \qquad \Longleftrightarrow \qquad \begin{bmatrix} A_x \\ A_y \\ A_z \end{bmatrix} = \begin{bmatrix} \sin\theta\cos\phi & \cos\theta\cos\phi & -\sin\phi \\ \sin\theta\sin\phi & \cos\theta\sin\phi & \cos\phi \\ \cos\theta & -\sin\theta & 0 \end{bmatrix} \begin{bmatrix} A_r \\ A_\theta \\ A_\phi \end{bmatrix}$$

### 2.4.5 Cylindrical to spherical

$$\begin{bmatrix} A_r \\ A_\theta \\ A_\phi \end{bmatrix} = \begin{bmatrix} \sin\theta & 0 & \cos\theta \\ \cos\theta & 0 & -\sin\theta \\ 0 & 1 & 0 \end{bmatrix} \begin{bmatrix} A_\rho \\ A_\phi \\ A_z \end{bmatrix} \qquad \Longleftrightarrow \qquad \begin{bmatrix} A_\rho \\ A_\phi \\ A_z \end{bmatrix} = \begin{bmatrix} \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \\ \cos\theta & -\sin\theta & 0 \end{bmatrix} \begin{bmatrix} A_r \\ A_\theta \\ A_\phi \end{bmatrix}$$

---

## 2.5 Constant-Coordinate Surfaces

Setting one coordinate variable equal to a constant defines a two-dimensional **coordinate surface**; the intersection of two coordinate surfaces defines a **coordinate curve**; and the intersection of three coordinate surfaces uniquely specifies a **point** in 3D space.

### 2.5.1 Surfaces in the three systems

| Coordinate System | Constant Coordinate 1 | Constant Coordinate 2 | Constant Coordinate 3 |
| :--- | :--- | :--- | :--- |
| **Cartesian $(x, y, z)$** | $x = x_0$: Plane parallel to $yz$-plane | $y = y_0$: Plane parallel to $xz$-plane | $z = z_0$: Plane parallel to $xy$-plane |
| **Cylindrical $(\rho, \phi, z)$** | $\rho = \rho_0$: Circular cylinder coaxial with $z$-axis | $\phi = \phi_0$: Meridional half-plane bounded by $z$-axis | $z = z_0$: Horizontal plane parallel to $xy$-plane |
| **Spherical $(r, \theta, \phi)$** | $r = r_0$: Sphere centered at origin $O$ | $\theta = \theta_0$: Right circular cone with apex at $O$ | $\phi = \phi_0$: Meridional half-plane bounded by $z$-axis |

![Figure 2.5](./assets/Figure-2.5.png)
> *Figure 2.5: Constant-coordinate surfaces intersecting orthogonally at point $P$ in (a) cylindrical coordinates (cylinder $\rho = \rho_0$, half-plane $\phi = \phi_0$, horizontal plane $z = z_0$) and (b) spherical coordinates (sphere $r = r_0$, cone $\theta = \theta_0$, half-plane $\phi = \phi_0$).*

### 2.5.2 Orthogonality of coordinate surfaces

In all three systems, at every regular point $P$, the three constant-coordinate surfaces intersect each other at **exact $90^\circ$ right angles**, and the unit vector $\mathbf{a}_i$ is everywhere perpendicular to the constant-coordinate surface $u_i = \text{constant}$ pointing in the direction of increasing $u_i$.

### 2.5.3 Scale factors and metric coefficients

Because angular coordinates ($d\phi, d\theta$) are dimensionless radians rather than meters, each coordinate increment $du_i$ must be multiplied by a **metric (scale) factor** $h_i$ so that $dl_i = h_i\,du_i$ carries dimensions of length ($\text{m}$).

---

## 2.6 General Orthogonal Curvilinear Coordinates

Let $(u_1, u_2, u_3)$ be any general right-handed orthogonal curvilinear coordinate system with orthonormal unit vectors $(\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3)$ ($\mathbf{a}_1 \times \mathbf{a}_2 = \mathbf{a}_3$).

### 2.6.1 Scale factors (Lame coefficients)

For a position vector $\mathbf{r}(u_1, u_2, u_3)$, the differential displacement vector is:

$$d\mathbf{l} = \frac{\partial \mathbf{r}}{\partial u_1}\,du_1 + \frac{\partial \mathbf{r}}{\partial u_2}\,du_2 + \frac{\partial \mathbf{r}}{\partial u_3}\,du_3 = h_1\,du_1\,\mathbf{a}_1 + h_2\,du_2\,\mathbf{a}_2 + h_3\,du_3\,\mathbf{a}_3$$

where the **Lamé scale factors (metric coefficients)** $h_1, h_2, h_3$ are defined by:

$$h_i = \left|\frac{\partial \mathbf{r}}{\partial u_i}\right| = \sqrt{\left(\frac{\partial x}{\partial u_i}\right)^2 + \left(\frac{\partial y}{\partial u_i}\right)^2 + \left(\frac{\partial z}{\partial u_i}\right)^2}, \qquad i = 1, 2, 3$$

### 2.6.2 Differential elements in curvilinear systems

In terms of the Lamé scale factors $(h_1, h_2, h_3)$:

1. **Differential Length:** $d\mathbf{l} = h_1\,du_1\,\mathbf{a}_1 + h_2\,du_2\,\mathbf{a}_2 + h_3\,du_3\,\mathbf{a}_3, \qquad dl^2 = h_1^2\,du_1^2 + h_2^2\,du_2^2 + h_3^2\,du_3^2$
2. **Differential Surface Elements:**
   $$d\mathbf{S}_1 = h_2 h_3\,du_2\,du_3\,\mathbf{a}_1, \qquad d\mathbf{S}_2 = h_1 h_3\,du_1\,du_3\,\mathbf{a}_2, \qquad d\mathbf{S}_3 = h_1 h_2\,du_1\,du_2\,\mathbf{a}_3$$
3. **Differential Volume Element:**
   $$dv = h_1 h_2 h_3\,du_1\,du_2\,du_3$$

| Coordinate System | Coordinates $(u_1, u_2, u_3)$ | Scale Factors $(h_1, h_2, h_3)$ | Jacobian Product $h_1 h_2 h_3$ | Differential Volume $dv$ |
| :--- | :--- | :--- | :--- | :--- |
| **Cartesian** | $(x, y, z)$ | $(1,\ 1,\ 1)$ | $1$ | $dx\,dy\,dz$ |
| **Cylindrical** | $(\rho, \phi, z)$ | $(1,\ \rho,\ 1)$ | $\rho$ | $\rho\,d\rho\,d\phi\,dz$ |
| **Spherical** | $(r, \theta, \phi)$ | $(1,\ r,\ r\sin\theta)$ | $r^2\sin\theta$ | $r^2\sin\theta\,dr\,d\theta\,d\phi$ |

> [!important] Key Fact
> Memorizing the three Lamé scale factor triples—$(1, 1, 1)$ for Cartesian, $(1, \rho, 1)$ for Cylindrical, and $(1, r, r\sin\theta)$ for Spherical—automatically generates every differential length, surface area, volume element, gradient, divergence, curl, and Laplacian formula in Chapter 3!

---

![Figure 2.6](./assets/Figure-2.6.png)
> *Figure 2.6: General orthogonal curvilinear coordinate differential volume element ($h_1 du_1 \times h_2 du_2 \times h_3 du_3$) with mutually perpendicular unit vectors $(\hat{a}_1, \hat{a}_2, \hat{a}_3)$.*


[[INDEX|← Syllabus]] | [[01-Vector-Algebra|← Previous]] | [[03-Vector-Calculus|Next →]]