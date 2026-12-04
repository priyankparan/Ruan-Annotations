---
subject: "Electromagnetics and Antenna Theory"
topic: 1
status: figures-pending
tags:
  - ec
  - electromagnetics
---

[[INDEX|← Syllabus]] | [[INDEX|← Previous]] | [[02-Coordinate-Systems-and-Transformation|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 1. Vector Algebra

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Vector Algebra))
    Scalars and Vectors
      Scalar vs Vector Quantities
      Unit and Position Vectors
      Cartesian Components and Magnitude
      Scalar and Vector Fields
    Vector Addition and Subtraction
      Head-to-Tail and Parallelogram Rules
      Component-Wise Algebra
      Commutative Associative Distributive Laws
      Displacement Distance Vector R_PQ
    Products of Vectors
      Dot Scalar Product
      Cross Vector Product and Right-Hand Rule
      Scalar Triple Product Parallelepiped Volume
      Vector Triple Product BAC-CAB Rule
      Scalar and Vector Projections
      Geometric Interpretations
    Vector Identities
      Algebraic Product Identities
      Cyclic Unit Vector Identities
```

---

## 1.1 Scalars and Vectors

Electromagnetics describes electric and magnetic interactions across three-dimensional space and time. Because forces, electric field intensities, magnetic flux densities, and Poynting power flows possess both **strength** and **spatial orientation**, vector algebra provides the essential mathematical language of electromagnetic field theory.

### 1.1.1 Scalar and vector quantities

1. **Scalar Quantity:** A physical quantity completely specified by a single real number (magnitude with appropriate sign and units) that remains invariant under coordinate rotation.
   * *Examples:* Electric charge $q$, electric potential $V$, temperature $T$, mass $m$, time $t$, energy $W$, permittivity $\varepsilon$, and conductivity $\sigma$.
   * **Notation:** Written in standard italic type ($V, q, T$).
2. **Vector Quantity:** A physical quantity that requires both a **magnitude** (non-negative length) and a **direction** in three-dimensional space, and obeys the parallelogram law of vector addition.
   * *Examples:* Displacement $\mathbf{r}$, velocity $\mathbf{v}$, force $\mathbf{F}$, electric field intensity $\mathbf{E}$, electric flux density $\mathbf{D}$, magnetic field intensity $\mathbf{H}$, magnetic flux density $\mathbf{B}$, and current density $\mathbf{J}$.
   * **Notation:** Written in boldface ($\mathbf{A}$) or with an overhead arrow ($\vec{A}$).

![Figure 1.1](./assets/Figure-1.1.png)
> *Figure 1.1: Comparison of scalar versus vector quantities, showing a vector $\mathbf{A}$ represented by a directed line segment of length $|\mathbf{A}|$ and direction unit vector $\mathbf{a}_A = \mathbf{A}/|\mathbf{A}|$, alongside a scalar field contour map and a vector field arrow map.*

### 1.1.2 Unit vectors and position vectors

* **Unit Vector ($\mathbf{a}_A$ or $\hat{\mathbf{a}}_A$):** A dimensionless vector of **magnitude equal to unity ($|\mathbf{a}_A| = 1$)** pointing strictly in the direction of vector $\mathbf{A}$:
  $$\mathbf{a}_A = \frac{\mathbf{A}}{|\mathbf{A}|} = \frac{\mathbf{A}}{A} \qquad \Longleftrightarrow \qquad \mathbf{A} = A\,\mathbf{a}_A$$
* **Cartesian Base Unit Vectors ($\mathbf{a}_x, \mathbf{a}_y, \mathbf{a}_z$):** Three mutually orthogonal unit vectors pointing along the positive $x$-, $y$-, and $z$-axes of a **right-handed** Cartesian coordinate system (where curling the fingers of the right hand from $+x$ toward $+y$ points the thumb along $+z$).
* **Position Vector ($\mathbf{r}_P$):** The directed line segment extending from the coordinate origin $O(0, 0, 0)$ to a spatial point $P(x_P, y_P, z_P)$:
  $$\mathbf{r}_P = x_P\,\mathbf{a}_x + y_P\,\mathbf{a}_y + z_P\,\mathbf{a}_z$$

### 1.1.3 Vector components and magnitude

Any three-dimensional vector $\mathbf{A}$ is uniquely decomposed into three mutually perpendicular scalar components $(A_x, A_y, A_z)$ along the Cartesian axes:

$$\mathbf{A} = A_x\,\mathbf{a}_x + A_y\,\mathbf{a}_y + A_z\,\mathbf{a}_z = (A_x, A_y, A_z)$$

By the three-dimensional Pythagorean theorem, the **magnitude** (Euclidean norm) of $\mathbf{A}$ is:

$$A = |\mathbf{A}| = \sqrt{A_x^2 + A_y^2 + A_z^2} \ge 0$$

and its unit vector is:

$$\mathbf{a}_A = \frac{A_x\,\mathbf{a}_x + A_y\,\mathbf{a}_y + A_z\,\mathbf{a}_z}{\sqrt{A_x^2 + A_y^2 + A_z^2}} = \cos\alpha\,\mathbf{a}_x + \cos\beta\,\mathbf{a}_y + \cos\gamma\,\mathbf{a}_z$$

where $\cos\alpha = A_x/A$, $\cos\beta = A_y/A$, and $\cos\gamma = A_z/A$ are the **direction cosines** of $\mathbf{A}$ satisfying $\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1$. Two vectors $\mathbf{A}$ and $\mathbf{B}$ are equal ($\mathbf{A} = \mathbf{B}$) if and only if $A_x = B_x$, $A_y = B_y$, and $A_z = B_z$.

![Figure 1.2](./assets/Figure-1.2.png)
> *Figure 1.2: Decomposition of a three-dimensional vector $\mathbf{A}$ into orthogonal Cartesian components $(A_x, A_y, A_z)$ with direction angles $(\alpha, \beta, \gamma)$ and unit vectors $(\mathbf{a}_x, \mathbf{a}_y, \mathbf{a}_z)$.*

### 1.1.4 Field concept: scalar and vector fields

A **field** is a mathematical function that assigns a physical quantity to every point $(x, y, z)$ in a region of space (and instant $t$):

1. **Scalar Field $\Phi(x, y, z, t)$:** Assigns a single scalar value to every spatial point.
   * *Examples:* Electrostatic potential $V(x, y, z)$, volume charge density $\rho_v(x, y, z)$, atmospheric pressure $P(x, y, z, t)$, and temperature distribution $T(x, y, z)$.
2. **Vector Field $\mathbf{F}(x, y, z, t)$:** Assigns a vector (magnitude and direction) to every spatial point:
   $$\mathbf{F}(x, y, z, t) = F_x(x, y, z, t)\,\mathbf{a}_x + F_y(x, y, z, t)\,\mathbf{a}_y + F_z(x, y, z, t)\,\mathbf{a}_z$$
   * *Examples:* Gravitational field $\mathbf{g}$, electrostatic field $\mathbf{E}$, magnetic flux density $\mathbf{B}$, fluid velocity field $\mathbf{u}$, and conduction current density $\mathbf{J}$.
   * A field is **static (time-invariant)** if $\frac{\partial}{\partial t} = 0$, and **uniform (homogeneous)** if it has the exact same value at every spatial point ($\frac{\partial}{\partial x} = \frac{\partial}{\partial y} = \frac{\partial}{\partial z} = 0$).

---

## 1.2 Vector Addition and Subtraction

### 1.2.1 Graphical and component methods

1. **Graphical Head-to-Tail (Triangle) Rule:** Place the tail of vector $\mathbf{B}$ at the head (tip) of vector $\mathbf{A}$; the resultant sum $\mathbf{C} = \mathbf{A} + \mathbf{B}$ is the directed segment drawn from the tail of $\mathbf{A}$ to the head of $\mathbf{B}$.
2. **Graphical Parallelogram Rule:** Place the tails of $\mathbf{A}$ and $\mathbf{B}$ at a common origin and complete the parallelogram; the main diagonal from the common origin represents $\mathbf{A} + \mathbf{B}$, while the cross diagonal from the tip of $\mathbf{B}$ to the tip of $\mathbf{A}$ represents $\mathbf{A} - \mathbf{B}$.
3. **Analytical Component Method:** Add or subtract corresponding Cartesian components algebraically:
   $$\mathbf{A} \pm \mathbf{B} = (A_x \pm B_x)\,\mathbf{a}_x + (A_y \pm B_y)\,\mathbf{a}_y + (A_z \pm B_z)\,\mathbf{a}_z$$
   *(Subtraction is defined as adding the negated vector: $\mathbf{A} - \mathbf{B} = \mathbf{A} + (-\mathbf{B})$, where $-\mathbf{B}$ has the same magnitude as $\mathbf{B}$ but opposite direction.)*

![Figure 1.3](./assets/Figure-1.3.png)
> *Figure 1.3: Geometric construction of vector addition $\mathbf{A} + \mathbf{B}$ and vector subtraction $\mathbf{A} - \mathbf{B}$ via (a) the head-to-tail triangle rule and (b) the parallelogram diagonal method.*

### 1.2.2 Laws of vector algebra

For arbitrary vectors $\mathbf{A}, \mathbf{B}, \mathbf{C}$ and real scalars $k, m$:

| Algebraic Law | Addition / Subtraction Form | Scalar Multiplication Form |
| :--- | :--- | :--- |
| **Commutative Law** | $\mathbf{A} + \mathbf{B} = \mathbf{B} + \mathbf{A}$ | $k\mathbf{A} = \mathbf{A}k$ |
| **Associative Law** | $(\mathbf{A} + \mathbf{B}) + \mathbf{C} = \mathbf{A} + (\mathbf{B} + \mathbf{C})$ | $k(m\mathbf{A}) = (km)\mathbf{A}$ |
| **Distributive Law** | $k(\mathbf{A} + \mathbf{B}) = k\mathbf{A} + k\mathbf{B}$ | $(k + m)\mathbf{A} = k\mathbf{A} + m\mathbf{A}$ |
| **Identity & Inverse** | $\mathbf{A} + \mathbf{0} = \mathbf{A}, \qquad \mathbf{A} + (-\mathbf{A}) = \mathbf{0}$ | $1\mathbf{A} = \mathbf{A}, \qquad 0\mathbf{A} = \mathbf{0}$ |

### 1.2.3 Distance vector between two points

In Coulomb's law and the Biot-Savart law, we constantly require the displacement vector pointing **from a source point $P(x_P, y_P, z_P)$ to a field observation point $Q(x_Q, y_Q, z_Q)$**. By the triangle rule $\mathbf{r}_P + \mathbf{R}_{PQ} = \mathbf{r}_Q$, the **distance (displacement) vector** $\mathbf{R}_{PQ}$ is:

$$\mathbf{R}_{PQ} = \mathbf{r}_Q - \mathbf{r}_P = (x_Q - x_P)\,\mathbf{a}_x + (y_Q - y_P)\,\mathbf{a}_y + (z_Q - z_P)\,\mathbf{a}_z$$

The scalar distance between $P$ and $Q$ is its magnitude:

$$R_{PQ} = |\mathbf{R}_{PQ}| = \sqrt{(x_Q - x_P)^2 + (y_Q - y_P)^2 + (z_Q - z_P)^2}$$

and the unit vector pointing from $P$ toward $Q$ is $\mathbf{a}_{PQ} = \dfrac{\mathbf{R}_{PQ}}{|\mathbf{R}_{PQ}|}$.

> [!warning] Common Pitfall
> **Direction of the Distance Vector $\mathbf{R}_{PQ}$:** Always subtract **"Target (Field Point) minus Source Point"** ($\mathbf{r}_{\text{field}} - \mathbf{r}_{\text{source}}$). Reversing the order ($\mathbf{r}_P - \mathbf{r}_Q = -\mathbf{R}_{PQ}$) flips the sign of electric force and field vectors!

![Figure 1.4](./assets/Figure-1.4.png)
> *Figure 1.4: Position vectors $\mathbf{r}_P$ and $\mathbf{r}_Q$ from origin $O$ to points $P$ and $Q$, illustrating the displacement vector $\mathbf{R}_{PQ} = \mathbf{r}_Q - \mathbf{r}_P$ pointing from source $P$ to field point $Q$.*

---

## 1.3 Products of Vectors

### 1.3.1 Dot (scalar) product

The **dot (scalar) product** of two vectors $\mathbf{A}$ and $\mathbf{B}$ separated by the smaller angle $\theta_{AB} \in [0, \pi]$ is a **scalar** defined as:

$$\mathbf{A} \cdot \mathbf{B} = A B \cos\theta_{AB}$$

**Derivation in Cartesian Coordinates:**
Expanding $\mathbf{A} = A_x\mathbf{a}_x + A_y\mathbf{a}_y + A_z\mathbf{a}_z$ and $\mathbf{B} = B_x\mathbf{a}_x + B_y\mathbf{a}_y + B_z\mathbf{a}_z$ using distributivity and the orthogonality relations of Cartesian unit vectors ($\mathbf{a}_x \cdot \mathbf{a}_x = \mathbf{a}_y \cdot \mathbf{a}_y = \mathbf{a}_z \cdot \mathbf{a}_z = 1$, and $\mathbf{a}_x \cdot \mathbf{a}_y = \mathbf{a}_y \cdot \mathbf{a}_z = \mathbf{a}_z \cdot \mathbf{a}_x = 0$):

$$\mathbf{A} \cdot \mathbf{B} = A_x B_x + A_y B_y + A_z B_z$$

* **Key Properties:**
  1. **Commutative:** $\mathbf{A} \cdot \mathbf{B} = \mathbf{B} \cdot \mathbf{A}$.
  2. **Distributive:** $\mathbf{A} \cdot (\mathbf{B} + \mathbf{C}) = \mathbf{A} \cdot \mathbf{B} + \mathbf{A} \cdot \mathbf{C}$.
  3. **Self-Dot Product:** $\mathbf{A} \cdot \mathbf{A} = |\mathbf{A}|^2 = A^2$.
  4. **Orthogonality Test:** Two nonzero vectors $\mathbf{A}$ and $\mathbf{B}$ are **perpendicular (orthogonal)** if and only if $\mathbf{A} \cdot \mathbf{B} = 0$ ($\theta_{AB} = 90^\circ$).
  5. **Angle Between Two Vectors:** $\cos\theta_{AB} = \dfrac{\mathbf{A} \cdot \mathbf{B}}{|\mathbf{A}|\,|\mathbf{B}|}$.

### 1.3.2 Cross (vector) product

The **cross (vector) product** of two vectors $\mathbf{A}$ and $\mathbf{B}$ is a **vector** $\mathbf{C} = \mathbf{A} \times \mathbf{B}$ defined as:

$$\mathbf{A} \times \mathbf{B} = \big(A B \sin\theta_{AB}\big)\,\mathbf{a}_n$$

where $\theta_{AB} \in [0, \pi]$ is the smaller angle between $\mathbf{A}$ and $\mathbf{B}$, and $\mathbf{a}_n$ is the unit vector **perpendicular to the plane containing $\mathbf{A}$ and $\mathbf{B}$** whose direction is given by the **right-hand rule** (curling the fingers of the right hand from $\mathbf{A}$ toward $\mathbf{B}$ through $\theta_{AB}$ points the thumb along $\mathbf{a}_n$).

**Derivation in Cartesian Coordinates:**
Using the cyclic right-handed unit vector products ($\mathbf{a}_x \times \mathbf{a}_y = \mathbf{a}_z$, $\mathbf{a}_y \times \mathbf{a}_z = \mathbf{a}_x$, $\mathbf{a}_z \times \mathbf{a}_x = \mathbf{a}_y$, with reversed order negating the sign and self-cross products vanishing):

$$\mathbf{A} \times \mathbf{B} = \begin{vmatrix} \mathbf{a}_x & \mathbf{a}_y & \mathbf{a}_z \\ A_x & A_y & A_z \\ B_x & B_y & B_z \end{vmatrix} = (A_y B_z - A_z B_y)\,\mathbf{a}_x + (A_z B_x - A_x B_z)\,\mathbf{a}_y + (A_x B_y - A_y B_x)\,\mathbf{a}_z$$

* **Key Properties:**
  1. **Anti-Commutative:** $\mathbf{A} \times \mathbf{B} = -(\mathbf{B} \times \mathbf{A})$ (order matters!).
  2. **Not Associative:** $(\mathbf{A} \times \mathbf{B}) \times \mathbf{C} \ne \mathbf{A} \times (\mathbf{B} \times \mathbf{C})$ in general.
  3. **Distributive:** $\mathbf{A} \times (\mathbf{B} + \mathbf{C}) = \mathbf{A} \times \mathbf{B} + \mathbf{A} \times \mathbf{C}$.
  4. **Parallelism Test:** Two nonzero vectors $\mathbf{A}$ and $\mathbf{B}$ are **parallel or anti-parallel** if and only if $\mathbf{A} \times \mathbf{B} = \mathbf{0}$ ($\theta_{AB} = 0^\circ$ or $180^\circ$); in particular, $\mathbf{A} \times \mathbf{A} = \mathbf{0}$.

![Figure 1.5](./assets/Figure-1.5.png)
> *Figure 1.5: Geometric interpretation of vector products: (a) right-hand rule for $\mathbf{A} \times \mathbf{B}$ and parallelogram area $|\mathbf{A} \times \mathbf{B}| = AB\sin\theta_{AB}$, and (b) scalar projection $A_B = \mathbf{A} \cdot \mathbf{a}_B$ and vector projection $\mathbf{A}_B = (\mathbf{A} \cdot \mathbf{a}_B)\mathbf{a}_B$.*

### 1.3.3 Scalar triple product

Given three vectors $\mathbf{A}, \mathbf{B}, \mathbf{C}$, the **scalar triple product** $\mathbf{A} \cdot (\mathbf{B} \times \mathbf{C})$ produces a **scalar** evaluated directly as a $3 \times 3$ determinant:

$$\mathbf{A} \cdot (\mathbf{B} \times \mathbf{C}) = \begin{vmatrix} A_x & A_y & A_z \\ B_x & B_y & B_z \\ C_x & C_y & C_z \end{vmatrix}$$

* **Cyclic Permutation Symmetry:** Permuting the three vectors cyclically leaves the value unchanged, while swapping any two adjacent vectors flips the sign:
  $$\mathbf{A} \cdot (\mathbf{B} \times \mathbf{C}) = \mathbf{B} \cdot (\mathbf{C} \times \mathbf{A}) = \mathbf{C} \cdot (\mathbf{A} \times \mathbf{B}) = -\mathbf{A} \cdot (\mathbf{C} \times \mathbf{B})$$
* **Coplanarity Test:** Three nonzero vectors $\mathbf{A}, \mathbf{B}, \mathbf{C}$ are **coplanar** (lie in the same plane) if and only if $\mathbf{A} \cdot (\mathbf{B} \times \mathbf{C}) = 0$.

### 1.3.4 Vector triple product

The **vector triple product** $\mathbf{A} \times (\mathbf{B} \times \mathbf{C})$ yields a **vector** lying strictly in the plane spanned by $\mathbf{B}$ and $\mathbf{C}$ (since it is perpendicular to $\mathbf{B} \times \mathbf{C}$), expanded by the **BAC-CAB identity**:

$$\mathbf{A} \times (\mathbf{B} \times \mathbf{C}) = \mathbf{B}(\mathbf{A} \cdot \mathbf{C}) - \mathbf{C}(\mathbf{A} \cdot \mathbf{B})$$

Similarly, $(\mathbf{A} \times \mathbf{B}) \times \mathbf{C} = \mathbf{B}(\mathbf{A} \cdot \mathbf{C}) - \mathbf{A}(\mathbf{B} \cdot \mathbf{C})$.

### 1.3.5 Projection and component of a vector along a direction

To resolve a vector $\mathbf{A}$ along an arbitrary direction specified by unit vector $\mathbf{a}_B = \mathbf{B}/|\mathbf{B}|$:

1. **Scalar Component (Scalar Projection) of $\mathbf{A}$ along $\mathbf{B}$:** Signed length $A_B$ of the shadow cast by $\mathbf{A}$ onto the line of $\mathbf{B}$:
   $$A_B = A\cos\theta_{AB} = \mathbf{A} \cdot \mathbf{a}_B = \frac{\mathbf{A} \cdot \mathbf{B}}{|\mathbf{B}|}$$
2. **Vector Component (Vector Projection) of $\mathbf{A}$ along $\mathbf{B}$ ($\mathbf{A}_\parallel$):**
   $$\mathbf{A}_\parallel = \mathbf{A}_B = (\mathbf{A} \cdot \mathbf{a}_B)\,\mathbf{a}_B = \left(\frac{\mathbf{A} \cdot \mathbf{B}}{|\mathbf{B}|^2}\right)\mathbf{B}$$
3. **Orthogonal (Normal) Vector Component of $\mathbf{A}$ perpendicular to $\mathbf{B}$ ($\mathbf{A}_\perp$):** Subtracting $\mathbf{A}_\parallel$ from $\mathbf{A}$ yields the component perpendicular to $\mathbf{B}$:
   $$\mathbf{A}_\perp = \mathbf{A} - \mathbf{A}_\parallel = \mathbf{A} - (\mathbf{A} \cdot \mathbf{a}_B)\,\mathbf{a}_B$$

### 1.3.6 Geometric interpretation of products

| Vector Product | Algebraic Expression | Geometric Meaning |
| :--- | :--- | :--- |
| **Dot Product** | $\mathbf{A} \cdot \mathbf{B} = AB\cos\theta_{AB}$ | Work done $W = \mathbf{F} \cdot \mathbf{d}$; flux $\Psi = \mathbf{D} \cdot \mathbf{S}$; length of $\mathbf{B}$ times projection of $\mathbf{A}$ onto $\mathbf{B}$ |
| **Cross Product Magnitude** | $|\mathbf{A} \times \mathbf{B}| = AB\sin\theta_{AB}$ | **Area of the parallelogram** spanned by adjacent sides $\mathbf{A}$ and $\mathbf{B}$ (triangle area $= \frac{1}{2}|\mathbf{A} \times \mathbf{B}|$) |
| **Scalar Triple Product** | $|\mathbf{A} \cdot (\mathbf{B} \times \mathbf{C})|$ | **Volume of the parallelepiped** formed by concurrent edge vectors $\mathbf{A}, \mathbf{B}, \mathbf{C}$ |

![Figure 1.6](./assets/Figure-1.6.png)
> *Figure 1.6: Parallelepiped spanned by three non-coplanar vectors $\mathbf{A}, \mathbf{B}, \mathbf{C}$, showing base area $|\mathbf{B} \times \mathbf{C}|$, height $h = |\mathbf{A}|\cos\phi$, and enclosed volume $V = |\mathbf{A} \cdot (\mathbf{B} \times \mathbf{C})|$.*

---


![Figure 1.7](./assets/Figure-1.7.png)
> *Figure 1.7: Beginner vector operations: scalar dot-product projection ($\mathbf{A} \cdot \hat{a}_B$) and vector cross-product ($\mathbf{A} \times \mathbf{B}$) showing the right-hand screw rule and parallelogram area.*

## 1.4 Vector Identities

### 1.4.1 Product identities

The following algebraic vector identities simplify electromagnetic derivations (such as Poynting's theorem, Lorentz force manipulation, and Lagrange's identity):

1. **Lagrange's Identity (Connecting Dot and Cross Products):**
   $$|\mathbf{A} \times \mathbf{B}|^2 + (\mathbf{A} \cdot \mathbf{B})^2 = A^2 B^2 \sin^2\theta_{AB} + A^2 B^2 \cos^2\theta_{AB} = |\mathbf{A}|^2 |\mathbf{B}|^2$$
2. **Jacobi Identity for Cross Products:**
   $$\mathbf{A} \times (\mathbf{B} \times \mathbf{C}) + \mathbf{B} \times (\mathbf{C} \times \mathbf{A}) + \mathbf{C} \times (\mathbf{A} \times \mathbf{B}) = \mathbf{0}$$
3. **Scalar Quadruple Product (Binet-Cauchy Identity):**
   $$(\mathbf{A} \times \mathbf{B}) \cdot (\mathbf{C} \times \mathbf{D}) = (\mathbf{A} \cdot \mathbf{C})(\mathbf{B} \cdot \mathbf{D}) - (\mathbf{A} \cdot \mathbf{D})(\mathbf{B} \cdot \mathbf{C})$$
4. **Vector Quadruple Product:**
   $$(\mathbf{A} \times \mathbf{B}) \times (\mathbf{C} \times \mathbf{D}) = \big[\mathbf{A} \cdot (\mathbf{B} \times \mathbf{D})\big]\mathbf{C} - \big[\mathbf{A} \cdot (\mathbf{B} \times \mathbf{C})\big]\mathbf{D}$$
5. **Orthogonal Decomposition Identity:** For any vector $\mathbf{A}$ and unit vector $\mathbf{n}$ ($|\mathbf{n}| = 1$), applying BAC-CAB to $\mathbf{n} \times (\mathbf{A} \times \mathbf{n}) = \mathbf{A}(\mathbf{n}\cdot\mathbf{n}) - \mathbf{n}(\mathbf{n}\cdot\mathbf{A})$ resolves $\mathbf{A}$ into parallel and normal parts:
   $$\mathbf{A} = (\mathbf{A} \cdot \mathbf{n})\,\mathbf{n} + \mathbf{n} \times (\mathbf{A} \times \mathbf{n})$$

### 1.4.2 Identities involving unit vectors

In any **right-handed orthogonal triad** $(\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3)$—such as Cartesian $(\mathbf{a}_x, \mathbf{a}_y, \mathbf{a}_z)$, cylindrical $(\mathbf{a}_\rho, \mathbf{a}_\phi, \mathbf{a}_z)$, or spherical $(\mathbf{a}_r, \mathbf{a}_\theta, \mathbf{a}_\phi)$—the base unit vectors obey the cyclic dot and cross relations:

$$\mathbf{a}_i \cdot \mathbf{a}_j = \delta_{ij} = \begin{cases} 1, & i = j \\ 0, & i \ne j \end{cases}$$

$$\mathbf{a}_1 \times \mathbf{a}_2 = \mathbf{a}_3, \qquad \mathbf{a}_2 \times \mathbf{a}_3 = \mathbf{a}_1, \qquad \mathbf{a}_3 \times \mathbf{a}_1 = \mathbf{a}_2$$

$$\mathbf{a}_2 \times \mathbf{a}_1 = -\mathbf{a}_3, \qquad \mathbf{a}_3 \times \mathbf{a}_2 = -\mathbf{a}_1, \qquad \mathbf{a}_1 \times \mathbf{a}_3 = -\mathbf{a}_2, \qquad \mathbf{a}_i \times \mathbf{a}_i = \mathbf{0}$$

> [!tip] Tip
> **Cyclic Wheel Mnemonic:** Arrange $(\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3)$ clockwise around a circle: moving **clockwise** around the wheel gives a **positive** cross product ($\mathbf{a}_1 \times \mathbf{a}_2 = +\mathbf{a}_3$), while moving **counter-clockwise** gives a **negative** cross product ($\mathbf{a}_2 \times \mathbf{a}_1 = -\mathbf{a}_3$).

---

[[INDEX|← Syllabus]] | [[INDEX|← Previous]] | [[02-Coordinate-Systems-and-Transformation|Next →]]