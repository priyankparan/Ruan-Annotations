---
subject: "Control Systems"
topic: 11
status: complete
tags:
  - ec
  - control-systems
---

[[INDEX|← Syllabus]] | [[10-Compensators-and-Controller-Design|← Previous]] | [[12-State-Space-Analysis-Solution-Controllability-and-Observability|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# Chapter 11: State-Space Modeling and Canonical Realizations

> **Big-Picture Intuition:** Classical control treats a physical system like a sealed **black box**—feeding an input $u(t)$ in one end and watching only the single external output $y(t)$ come out the other through $G(s) = Y(s)/U(s)$. **Modern state-space theory** opens the lid of that box. Instead of collapsing an $n$-th order differential equation into one input-output fraction, we rewrite it as a clean set of $n$ **coupled first-order differential equations** tracking the system's internal energy variables (voltages, currents, positions, velocities) simultaneously in matrix form $\dot{\mathbf{x}} = \mathbf{A}\mathbf{x} + \mathbf{B}\mathbf{u}$, $\mathbf{y} = \mathbf{C}\mathbf{x} + \mathbf{D}\mathbf{u}$. This opens the door to MIMO aerospace/robotic plants, nonzero initial conditions, internal stability analysis, and optimal/pole-placement control.

```mermaid
mindmap
  root((State Space Modeling and Canonical Forms))
    Modern State Space Foundations
      Transfer Function Limits
      State Vector and State Space
      ABCD Matrix Representation
      Energy Storage Variable Selection
    Physical System Modeling
      Electrical RLC Networks
      Translational and Rotational Mechanics
      DC Servomotor Model
    State Space to Transfer Function
      Resolvent Formula
      Eigenvalues as System Poles
      Non Uniqueness of Realizations
    Canonical Realizations
      Controllable Canonical Form
      Observable Canonical Form
      Diagonal Modal Form
      Jordan Form for Repeated Poles
      Cascade and State Diagrams
    Similarity Transformations
      Coordinate Change x equals Pz
      Invariants Under Transformation
      Modal Diagonalization
```

---

## 11.1 Introduction to Modern State-Space Representation

**Intuition:** Imagine flying a multi-rotor drone or stabilizing a spacecraft with thrusters and reaction wheels. There are multiple inputs, multiple sensor outputs, nonzero initial angular rates, and internal mechanical flexing that might destabilize the frame even if one external sensor looks calm. Classical Laplace transfer functions struggle with all four realities; state-space representation handles every single one natively using linear algebra.

### 11.1.1 Limitations of classical transfer functions (SISO, zero initial conditions, hidden internal modes)

Classical transfer-function modeling $G(s) = \frac{Y(s)}{U(s)}$ suffers from four structural limitations:
1. **Strictly SISO (Single-Input, Single-Output):** Extending scalar fractions to multi-input, multi-output (MIMO) coupled systems (e.g., $p$ inputs and $q$ outputs) becomes algebraically unwieldy; classical Root Locus and Bode/Nyquist rules break down when loops interact across channels.
2. **Zero initial conditions required:** The definition $G(s) = \left.\frac{Y(s)}{U(s)}\right|_{\text{IC}=0}$ discards all initial stored energy, making it blind to transient startup from nonzero initial states.
3. **Restricted to LTI systems:** Transfer functions cannot naturally describe time-varying ($\mathbf{A}(t)$) or nonlinear ($\dot{\mathbf{x}} = \mathbf{f}(\mathbf{x}, \mathbf{u})$) plants.
4. **Hidden internal modes (pole-zero cancellation):** Because $G(s)$ cancels common factors in numerator and denominator, an unstable internal mode can be completely invisible in the external transfer function—meaning a system can appear BIBO-stable from outside while an internal state blows up to infinity!

### 11.1.2 Definitions of state, state variables, state vector, and state space

Precise definitions (following Ogata, Nise, and Kalman):
- **State:** The **state** of a dynamic system at time $t_0$ is the *smallest* set of variables $x_1(t_0), x_2(t_0), \dots, x_n(t_0)$ such that knowledge of these variables at $t = t_0$, together with knowledge of the input $\mathbf{u}(t)$ for all $t \ge t_0$, **uniquely and completely determines** the behavior of the system for all $t \ge t_0$. Physically, the state is the complete memory of the system's past history stored in its energy elements at $t_0$.
- **State Variables ($x_1, x_2, \dots, x_n$):** The individual scalar elements that make up the smallest state set. The number of independent state variables $n$ equals the **order** of the system.
- **State Vector ($\mathbf{x}(t)$):** The $n \times 1$ column vector collecting all $n$ state variables:
  $$
  \mathbf{x}(t) = \begin{bmatrix} x_1(t) \\ x_2(t) \\ \vdots \\ x_n(t) \end{bmatrix} \in \mathbb{R}^n
  $$
- **State Space:** The $n$-dimensional Euclidean space $\mathbb{R}^n$ whose coordinate axes are $x_1, x_2, \dots, x_n$. At every instant $t$, the system is represented by a single point $\mathbf{x}(t)$ in state space; as time evolves, this point traces a continuous curve called a **state trajectory**.

### 11.1.3 General LTI state equation $\dot{\mathbf{x}} = \mathbf{A}\mathbf{x} + \mathbf{B}\mathbf{u}$ and output equation $\mathbf{y} = \mathbf{C}\mathbf{x} + \mathbf{D}\mathbf{u}$

A general $n$-th order, $m$-input, $p$-output Linear Time-Invariant (LTI) continuous-time system is represented by two vector-matrix equations:

$$
\begin{aligned}
\dot{\mathbf{x}}(t) &= \mathbf{A}\mathbf{x}(t) + \mathbf{B}\mathbf{u}(t) \qquad &\text{(State Equation)} \\
\mathbf{y}(t) &= \mathbf{C}\mathbf{x}(t) + \mathbf{D}\mathbf{u}(t) \qquad &\text{(Output Equation)}
\end{aligned}
$$

| Vector / Matrix | Dimension (MIMO) | Dimension (SISO) | Physical Role |
| :--- | :---: | :---: | :--- |
| $\mathbf{x}(t)$ — State vector | $n \times 1$ | $n \times 1$ | Internal system memory at time $t$ |
| $\mathbf{u}(t)$ — Input (control) vector | $m \times 1$ | $1 \times 1$ (scalar $u$) | External actuation commands |
| $\mathbf{y}(t)$ — Output vector | $p \times 1$ | $1 \times 1$ (scalar $y$) | Measured sensor signals |
| $\mathbf{A}$ — System (state) matrix | $n \times n$ | $n \times n$ | Governs internal free dynamics and poles |
| $\mathbf{B}$ — Input (control) matrix | $n \times m$ | $n \times 1$ | Maps inputs into state derivatives |
| $\mathbf{C}$ — Output matrix | $p \times n$ | $1 \times n$ | Combines internal states into measured outputs |
| $\mathbf{D}$ — Direct feedthrough matrix | $p \times m$ | $1 \times 1$ (scalar $D$) | Instantaneous input-to-output bypass ($\mathbf{D} = \mathbf{0}$ for strictly proper plants) |

![Figure 11.1](./assets/Figure-11.1.png)
*Figure 11.1: Vector-matrix block diagram of the general LTI state-space model $\dot{\mathbf{x}} = \mathbf{A}\mathbf{x} + \mathbf{B}\mathbf{u}$, $\mathbf{y} = \mathbf{C}\mathbf{x} + \mathbf{D}\mathbf{u}$ highlighting the central bank of $n$ integrators and matrices $\mathbf{A}, \mathbf{B}, \mathbf{C}, \mathbf{D}$.*

### 11.1.4 Physical state-variable selection from independent energy-storage elements ($v_C, i_L, x, \dot{x}$)

To construct a **physical** state-space model directly from first principles, choose the **energy-defining variables** of every independent energy-storage element:

| Physical Domain | Energy-Storage Element | Stored Energy | Natural Physical State Variable | First-Order Dynamic Law |
| :--- | :--- | :--- | :--- | :--- |
| **Electrical** | Capacitor $C$ | $\frac{1}{2}Cv_C^2$ | Capacitor voltage $v_C(t)$ | $\dot{v}_C = \frac{1}{C}i_C$ |
| **Electrical** | Inductor $L$ | $\frac{1}{2}Li_L^2$ | Inductor current $i_L(t)$ | $\dot{i}_L = \frac{1}{L}v_L$ |
| **Mechanical (Trans.)** | Mass $M$ | $\frac{1}{2}Mv^2$ | Velocity $v(t) = \dot{x}(t)$ | $\dot{v} = \frac{1}{M}\sum F$ |
| **Mechanical (Trans.)** | Spring $K$ | $\frac{1}{2}Kx^2$ | Displacement $x(t)$ | $\dot{x} = v$ |
| **Mechanical (Rot.)** | Inertia $J$ | $\frac{1}{2}J\omega^2$ | Angular velocity $\omega(t) = \dot{\theta}$ | $\dot{\omega} = \frac{1}{J}\sum T$ |
| **Mechanical (Rot.)** | Torsional spring $K$ | $\frac{1}{2}K\theta^2$ | Angle $\theta(t)$ | $\dot{\theta} = \omega$ |

> [!warning]
> **Degenerate Storage Elements (Order Reduction):** The system order $n$ equals the number of **independent** energy-storage elements, **not** simply the raw count of $C$s and $L$s!
> - **All-capacitor loop (or capacitor-voltage-source loop):** KVL algebraically locks one capacitor voltage to the others, reducing order by $1$ per independent all-capacitor loop.
> - **All-inductor cut-set (or inductor-current-source cut-set):** KCL algebraically locks one inductor current to the others, reducing order by $1$ per independent all-inductor cut-set.
> $$n = N_{\text{storage}} - N_{\text{all-}C\text{ loops}} - N_{\text{all-}L\text{ cut-sets}}$$

---

## 11.2 State-Space Modeling of Physical Systems

**Intuition:** Every physical system obeys the same three-step recipe to enter state space: (1) name the independent energy variables as $x_1, \dots, x_n$; (2) write each first-order derivative $\dot{x}_i$ using KCL/KVL or Newton's laws; (3) algebraically eliminate all non-state intermediate variables (resistor currents, damping forces, algebraic voltages) so the right-hand side contains *only* states $\mathbf{x}$ and inputs $\mathbf{u}$.

### 11.2.1 Systematic state-space formulation for electrical networks

Consider a series-parallel RLC network driven by voltage source $u(t) = v_i(t)$, with series resistor $R$ and inductor $L$ feeding a parallel capacitor $C$ (and load resistor $R_L$ across $C$), where output is $y(t) = v_C(t)$:
1. **Assign physical states:** Two independent storage elements ($C$ and $L$, no all-$C$ loop or all-$L$ cut-set) $\implies n = 2$:
   $$
   x_1(t) = v_C(t), \qquad x_2(t) = i_L(t)
   $$
2. **Write first-order element laws (KCL at capacitor node, KVL around input mesh):**
   $$
   C\dot{v}_C = i_L - \frac{v_C}{R_L} \implies \dot{x}_1 = -\frac{1}{R_L C}x_1 + \frac{1}{C}x_2
   $$
   $$
   L\dot{i}_L = v_i - R i_L - v_C \implies \dot{x}_2 = -\frac{1}{L}x_1 - \frac{R}{L}x_2 + \frac{1}{L}u
   $$
3. **Assemble matrix state and output equations:**
   $$
   \begin{bmatrix} \dot{x}_1 \\ \dot{x}_2 \end{bmatrix} = \begin{bmatrix} -\frac{1}{R_L C} & \frac{1}{C} \\ -\frac{1}{L} & -\frac{R}{L} \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} + \begin{bmatrix} 0 \\ \frac{1}{L} \end{bmatrix}u(t), \qquad y(t) = \begin{bmatrix} 1 & 0 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} + [0]\,u(t)
   $$

### 11.2.2 Systematic state-space formulation for translational and rotational mechanical systems

Consider a coupled two-mass translational mechanical system: mass $M_1$ anchored to a wall by spring $K_1$ and damper $B_1$, coupled to mass $M_2$ by spring $K_2$ and damper $B_2$, with external force $u(t) = f(t)$ applied to $M_2$ and output $y(t) = x_2(t)$:
1. **Assign four physical states** (two positions + two velocities):
   $$
   q_1 = x_1, \quad q_2 = \dot{x}_1 = v_1, \quad q_3 = x_2, \quad q_4 = \dot{x}_2 = v_2
   $$
2. **Apply Newton's Second Law to each free body:**
   $$
   M_1 \dot{q}_2 = -(K_1 + K_2)q_1 - (B_1 + B_2)q_2 + K_2 q_3 + B_2 q_4
   $$
   $$
   M_2 \dot{q}_4 = K_2 q_1 + B_2 q_2 - K_2 q_3 - B_2 q_4 + u(t)
   $$
3. **Assemble the $4 \times 4$ state-space matrices:**
   $$
   \begin{bmatrix} \dot{q}_1 \\ \dot{q}_2 \\ \dot{q}_3 \\ \dot{q}_4 \end{bmatrix} =
   \begin{bmatrix}
   0 & 1 & 0 & 0 \\
   -\frac{K_1+K_2}{M_1} & -\frac{B_1+B_2}{M_1} & \frac{K_2}{M_1} & \frac{B_2}{M_1} \\
   0 & 0 & 0 & 1 \\
   \frac{K_2}{M_2} & \frac{B_2}{M_2} & -\frac{K_2}{M_2} & -\frac{B_2}{M_2}
   \end{bmatrix}
   \begin{bmatrix} q_1 \\ q_2 \\ q_3 \\ q_4 \end{bmatrix} +
   \begin{bmatrix} 0 \\ 0 \\ 0 \\ \frac{1}{M_2} \end{bmatrix} u(t), \qquad
   y(t) = \begin{bmatrix} 0 & 0 & 1 & 0 \end{bmatrix}\mathbf{q}(t)
   $$

Rotational mechanical systems follow the exact same structure under the direct substitution $(M, B, K, x, v, f) \leftrightarrow (J, B, K, \theta, \omega, T)$.

### 11.2.3 State-space representation of electromechanical systems (DC motor)

For an **armature-controlled DC servomotor** (Chapter 2) with armature resistance $R_a$, inductance $L_a$, back-EMF constant $K_b$, torque constant $K_t$, rotor+load inertia $J$, viscous friction $B$, input voltage $u(t) = v_a(t)$, and angular position output $y(t) = \theta(t)$:
1. **Assign three physical states:** $x_1 = \theta$ (angle), $x_2 = \dot{\theta} = \omega$ (angular velocity), and $x_3 = i_a$ (armature current).
2. **Coupled electrical and mechanical first-order equations:**
   $$
   \dot{x}_1 = x_2, \qquad \dot{x}_2 = -\frac{B}{J}x_2 + \frac{K_t}{J}x_3, \qquad \dot{x}_3 = -\frac{K_b}{L_a}x_2 - \frac{R_a}{L_a}x_3 + \frac{1}{L_a}v_a(t)
   $$
3. **Full third-order matrix model:**
   $$
   \begin{bmatrix} \dot{\theta} \\ \dot{\omega} \\ \dot{i}_a \end{bmatrix} =
   \begin{bmatrix}
   0 & 1 & 0 \\
   0 & -\frac{B}{J} & \frac{K_t}{J} \\
   0 & -\frac{K_b}{L_a} & -\frac{R_a}{L_a}
   \end{bmatrix}
   \begin{bmatrix} \theta \\ \omega \\ i_a \end{bmatrix} +
   \begin{bmatrix} 0 \\ 0 \\ \frac{1}{L_a} \end{bmatrix} v_a(t), \qquad
   y(t) = \begin{bmatrix} 1 & 0 & 0 \end{bmatrix}\begin{bmatrix} \theta \\ \omega \\ i_a \end{bmatrix}
   $$

Notice how cleanly the zero first column of $\mathbf{A}$ reveals the integrator pole at $\lambda = 0$ (position $\theta$ has no restoring spring torque)!

![Figure 11.2](./assets/Figure-11.2.png)
*Figure 11.2: Physical state-variable assignment across three engineering domains: (a) RLC electrical network ($v_C, i_L$), (b) coupled two-mass mechanical system ($x_1, v_1, x_2, v_2$), and (c) armature-controlled DC servomotor ($\theta, \omega, i_a$).*

---

## 11.3 Transfer Function and State-Space Conversions

**Intuition:** Every LTI state-space model $(\mathbf{A}, \mathbf{B}, \mathbf{C}, \mathbf{D})$ collapses onto **one unique** input-output transfer function matrix $\mathbf{G}(s)$. Conversely, going backwards from a single transfer function $G(s)$ into state space yields **infinitely many** valid internal coordinate realizations $(\mathbf{A}, \mathbf{B}, \mathbf{C}, \mathbf{D})$—each viewing the exact same machine from a different internal coordinate system!

### 11.3.1 Deriving transfer function matrix $\mathbf{G}(s) = \mathbf{C}(s\mathbf{I} - \mathbf{A})^{-1}\mathbf{B} + \mathbf{D}$ from state space

**Step-by-step derivation:**
Take the Laplace transform of both state-space equations assuming **zero initial conditions** $\mathbf{x}(0^-) = \mathbf{0}$:

$$
s\mathbf{X}(s) = \mathbf{A}\mathbf{X}(s) + \mathbf{B}\mathbf{U}(s)
$$
$$
\mathbf{Y}(s) = \mathbf{C}\mathbf{X}(s) + \mathbf{D}\mathbf{U}(s)
$$

Group all $\mathbf{X}(s)$ terms on the left (using the $n \times n$ identity matrix $\mathbf{I}$ so matrix subtraction is well-defined):

$$
(s\mathbf{I} - \mathbf{A})\mathbf{X}(s) = \mathbf{B}\mathbf{U}(s) \implies \mathbf{X}(s) = (s\mathbf{I} - \mathbf{A})^{-1}\mathbf{B}\mathbf{U}(s)
$$

The matrix $\mathbf{\Phi}(s) \triangleq (s\mathbf{I} - \mathbf{A})^{-1}$ is called the **resolvent matrix** of $\mathbf{A}$. Substituting $\mathbf{X}(s)$ into the output equation gives:

$$
\mathbf{Y}(s) = \Big[\mathbf{C}(s\mathbf{I} - \mathbf{A})^{-1}\mathbf{B} + \mathbf{D}\Big]\mathbf{U}(s)
$$

Therefore, the exact $p \times m$ **transfer function matrix** (reducing to a scalar transfer function $G(s)$ for SISO) is:

$$
\mathbf{G}(s) = \mathbf{C}(s\mathbf{I} - \mathbf{A})^{-1}\mathbf{B} + \mathbf{D} = \frac{\mathbf{C}\,\operatorname{adj}(s\mathbf{I} - \mathbf{A})\,\mathbf{B}}{\det(s\mathbf{I} - \mathbf{A})} + \mathbf{D}
$$

### 11.3.2 Characteristic polynomial $\det(s\mathbf{I} - \mathbf{A}) = 0$ and eigenvalues of $\mathbf{A}$ as system poles

Examining the denominator of $\mathbf{G}(s)$ reveals the fundamental bridge between classical poles and modern linear algebra:

$$
\Delta(s) = \det(s\mathbf{I} - \mathbf{A}) = s^n + a_{n-1}s^{n-1} + \dots + a_1 s + a_0 = 0
$$

- The polynomial $\Delta(s) = \det(s\mathbf{I} - \mathbf{A})$ is the **characteristic polynomial** of the matrix $\mathbf{A}$, and its $n$ roots $\lambda_1, \lambda_2, \dots, \lambda_n$ are the **eigenvalues** of $\mathbf{A}$.
- **Eigenvalues vs. Poles distinction (critical GATE EC nuance):**
  - Every pole of $\mathbf{G}(s)$ is guaranteed to be an eigenvalue of $\mathbf{A}$.
  - However, the converse holds **if and only if no pole-zero cancellation occurs** between $\mathbf{C}\,\operatorname{adj}(s\mathbf{I} - \mathbf{A})\,\mathbf{B}$ and $\det(s\mathbf{I} - \mathbf{A})$ (equivalently, when the realization is both completely controllable and completely observable—a *minimal realization*, Chapter 12). Whenever cancellation occurs, the canceled eigenvalue remains an internal dynamic mode of $\mathbf{A}$ even though it vanishes from $G(s)$!

### 11.3.3 Non-uniqueness of state-space realizations for a given transfer function

Suppose $(\mathbf{A}, \mathbf{B}, \mathbf{C}, \mathbf{D})$ realizes $G(s)$. If you define any new state vector $\mathbf{z} = \mathbf{P}^{-1}\mathbf{x}$ via any invertible $n \times n$ matrix $\mathbf{P}$, the transformed matrices $(\mathbf{P}^{-1}\mathbf{A}\mathbf{P},\; \mathbf{P}^{-1}\mathbf{B},\; \mathbf{C}\mathbf{P},\; \mathbf{D})$ yield the **exact same transfer function $G(s)$** (§11.5.2). Because infinitely many nonsingular matrices $\mathbf{P}$ exist, **state-space representation is never unique**. Engineers exploit this freedom by picking whichever **canonical form** makes a particular task effortless:
- Physical variables for hardware instrumentation,
- Controllable Canonical Form for pole-placement design,
- Observable Canonical Form for observer design,
- Diagonal / Jordan Canonical Form for analytic time-response solutions and mode decoupling.

---

## 11.4 Canonical Realizations from Transfer Functions

**Intuition:** Given a general proper $n$-th order SISO transfer function (first applying polynomial long division if $m = n$ so that the direct feedthrough scalar $d = b_n$ is peeled off and the remainder is strictly proper):

$$
G(s) = \frac{Y(s)}{U(s)} = \frac{b_n s^n + b_{n-1}s^{n-1} + \dots + b_1 s + b_0}{s^n + a_{n-1}s^{n-1} + \dots + a_1 s + a_0} = d + \frac{\tilde{b}_{n-1}s^{n-1} + \dots + \tilde{b}_1 s + \tilde{b}_0}{s^n + a_{n-1}s^{n-1} + \dots + a_1 s + a_0}
$$

where $d = b_n$ and $\tilde{b}_k = b_k - a_k b_n$ ($k = 0, \dots, n-1$), we can write down four standardized canonical realizations **by direct inspection**—zero matrix inversion required!

### 11.4.1 Controllable Canonical Form (Phase-Variable Form) with and without numerator zeros

**Step-by-step derivation (split-variable method):**
1. **All-pole case (no finite zeros, $b_0 = 1$, other $b_k = 0$):** From $y^{(n)} + a_{n-1}y^{(n-1)} + \dots + a_0 y = u$, define the **phase variables** as successive derivatives of the output: $x_1 = y,\; x_2 = \dot{y},\; \dots,\; x_n = y^{(n-1)}$. Then $\dot{x}_1 = x_2,\; \dots,\; \dot{x}_{n-1} = x_n$, and $\dot{x}_n = -a_0 x_1 - a_1 x_2 - \dots - a_{n-1}x_n + u$.
2. **General case with numerator zeros:** Introduce an intermediate auxiliary signal $V(s)$ splitting $G(s) - d$ into an all-pole block followed by an all-zero block:
   $$
   \frac{V(s)}{U(s)} = \frac{1}{s^n + a_{n-1}s^{n-1} + \dots + a_0}, \qquad Y(s) - d\,U(s) = \big(\tilde{b}_{n-1}s^{n-1} + \dots + \tilde{b}_1 s + \tilde{b}_0\big)V(s)
   $$
   Assign states as successive derivatives of $v(t)$: $x_1 = v,\; x_2 = \dot{v},\; \dots,\; x_n = v^{(n-1)}$.

This yields the **Controllable Canonical Form (CCF / Phase-Variable Form)**:

$$
\mathbf{A}_c = \begin{bmatrix}
0 & 1 & 0 & \cdots & 0 \\
0 & 0 & 1 & \cdots & 0 \\
\vdots & \vdots & \vdots & \ddots & \vdots \\
0 & 0 & 0 & \cdots & 1 \\
-a_0 & -a_1 & -a_2 & \cdots & -a_{n-1}
\end{bmatrix}, \qquad
\mathbf{B}_c = \begin{bmatrix} 0 \\ 0 \\ \vdots \\ 0 \\ 1 \end{bmatrix}
$$

$$
\mathbf{C}_c = \begin{bmatrix} \tilde{b}_0 & \tilde{b}_1 & \cdots & \tilde{b}_{n-1} \end{bmatrix}, \qquad \mathbf{D}_c = [d] = [b_n]
$$

**Visual signature of CCF:** $\mathbf{A}_c$ is a **lower companion matrix** with superdiagonal $1$s and the negated characteristic polynomial coefficients $(-a_0, -a_1, \dots, -a_{n-1})$ running left-to-right across the **bottom row**; $\mathbf{B}_c$ has a single $1$ at the bottom; $\mathbf{C}_c$ holds the numerator coefficients $(\tilde{b}_0, \dots, \tilde{b}_{n-1})$. CCF is guaranteed to be **always completely controllable** regardless of pole-zero cancellations.

### 11.4.2 Observable Canonical Form (Dual Phase-Variable Form)

**Step-by-step derivation (nested-integration method):**
Divide the differential equation $(s^n + a_{n-1}s^{n-1} + \dots + a_0)Y(s) = (b_n s^n + b_{n-1}s^{n-1} + \dots + b_0)U(s)$ by $s^n$ and group matching powers of $s^{-1}$:

$$
Y(s) = d\,U(s) + \frac{1}{s}\left[(\tilde{b}_{n-1}U - a_{n-1}Y) + \frac{1}{s}\left[(\tilde{b}_{n-2}U - a_{n-2}Y) + \dots + \frac{1}{s}(\tilde{b}_0 U - a_0 Y)\right]\right]
$$

Defining each nested integrator output (starting from the innermost integrator as $x_1$ up to the outermost as $x_n = y - d\,u$) directly produces the **Observable Canonical Form (OCF)**:

$$
\mathbf{A}_o = \mathbf{A}_c^T = \begin{bmatrix}
0 & 0 & \cdots & 0 & -a_0 \\
1 & 0 & \cdots & 0 & -a_1 \\
0 & 1 & \cdots & 0 & -a_2 \\
\vdots & \vdots & \ddots & \vdots & \vdots \\
0 & 0 & \cdots & 1 & -a_{n-1}
\end{bmatrix}, \qquad
\mathbf{B}_o = \mathbf{C}_c^T = \begin{bmatrix} \tilde{b}_0 \\ \tilde{b}_1 \\ \vdots \\ \tilde{b}_{n-1} \end{bmatrix}
$$

$$
\mathbf{C}_o = \mathbf{B}_c^T = \begin{bmatrix} 0 & 0 & \cdots & 0 & 1 \end{bmatrix}, \qquad \mathbf{D}_o = [d]
$$

**Exact Duality:** Notice that $(\mathbf{A}_o, \mathbf{B}_o, \mathbf{C}_o, \mathbf{D}_o) = (\mathbf{A}_c^T, \mathbf{C}_c^T, \mathbf{B}_c^T, \mathbf{D}_c)$! Because scalar transfer functions satisfy $G(s) = G(s)^T = \mathbf{B}_c^T(s\mathbf{I} - \mathbf{A}_c^T)^{-1}\mathbf{C}_c^T + d$, taking the transpose of CCF automatically produces OCF—which is guaranteed to be **always completely observable** regardless of cancellations.

![Figure 11.3](./assets/Figure-11.3.png)
*Figure 11.3: Side-by-side integrator state diagrams (Signal Flow Graphs) of (a) Controllable Canonical Form (CCF) and (b) Observable Canonical Form (OCF), illustrating how reversing every branch arrow and swapping input/output nodes converts CCF directly into OCF.*

### 11.4.3 Diagonal (Parallel / Modal) Canonical Form for distinct poles

Whenever the denominator polynomial has **$n$ distinct poles** $p_1, p_2, \dots, p_n$ (real or complex), perform a **partial-fraction expansion** of $G(s)$:

$$
G(s) = d + \frac{c_1}{s - p_1} + \frac{c_2}{s - p_2} + \dots + \frac{c_n}{s - p_n}
$$

Assign each first-order parallel branch its own independent state variable $X_i(s) = \frac{1}{s - p_i}U(s) \implies \dot{x}_i = p_i x_i + u$:

$$
\mathbf{A}_d = \begin{bmatrix}
p_1 & 0 & \cdots & 0 \\
0 & p_2 & \cdots & 0 \\
\vdots & \vdots & \ddots & \vdots \\
0 & 0 & \cdots & p_n
\end{bmatrix}, \qquad
\mathbf{B}_d = \begin{bmatrix} 1 \\ 1 \\ \vdots \\ 1 \end{bmatrix}, \qquad
\mathbf{C}_d = \begin{bmatrix} c_1 & c_2 & \cdots & c_n \end{bmatrix}, \qquad
\mathbf{D}_d = [d]
$$

- **Massive analytical benefit:** Every state equation $\dot{x}_i = p_i x_i + u$ is **100% decoupled** from all other states! Each state evolves purely as a single exponential mode $e^{p_i t}$, and the matrix exponential is simply $\operatorname{diag}(e^{p_1 t}, \dots, e^{p_n t})$.
- *(Note: For a complex conjugate pole pair $p = \sigma \pm j\omega$, real-valued software realizations replace the $2 \times 2$ complex diagonal pair with a real **modal block** $\begin{bmatrix} \sigma & \omega \\ -\omega & \sigma \end{bmatrix}$.)*

### 11.4.4 Jordan Canonical Form for repeated poles

When $G(s)$ has a **repeated pole** $p_1$ of multiplicity $r$ (plus $n - r$ distinct poles $p_{r+1}, \dots, p_n$), its partial-fraction expansion contains higher-order terms $(s - p_1)^{-2}, \dots, (s - p_1)^{-r}$:

$$
G(s) = d + \frac{c_{11}}{(s - p_1)^r} + \frac{c_{12}}{(s - p_1)^{r-1}} + \dots + \frac{c_{1r}}{s - p_1} + \sum_{k=r+1}^{n}\frac{c_k}{s - p_k}
$$

The repeated-pole terms cannot be completely decoupled into parallel single integrators; instead, they realize as a **chain of $r$ identical first-order blocks** $\frac{1}{s - p_1}$ fed in series from the input, creating an $r \times r$ **Jordan block** $\mathbf{J}_r(p_1)$ with $p_1$ on the main diagonal and $1$s on the superdiagonal immediately above it:

$$
\mathbf{J}_r(p_1) = \begin{bmatrix}
p_1 & 1 & 0 & \cdots & 0 \\
0 & p_1 & 1 & \cdots & 0 \\
\vdots & \vdots & \ddots & \ddots & \vdots \\
0 & 0 & \cdots & p_1 & 1 \\
0 & 0 & \cdots & 0 & p_1
\end{bmatrix}, \qquad
\mathbf{B}_J = \begin{bmatrix} 0 \\ \vdots \\ 0 \\ 1 \end{bmatrix}, \qquad
\mathbf{C}_J = \begin{bmatrix} c_{11} & c_{12} & \cdots & c_{1r} \end{bmatrix}
$$

Notice that $\mathbf{B}_J$ injects the input **only into the last row** of each Jordan block (the head of the integrator chain), while $\mathbf{C}_J$ taps off all $r$ states weighted by their residues.

![Figure 11.4](./assets/Figure-11.4.png)
*Figure 11.4: Parallel modal realizations comparing (a) Diagonal Canonical Form for distinct poles (fully decoupled independent first-order loops) and (b) Jordan Canonical Form for a repeated pole of multiplicity $r$ (cascaded chain of identical $(s - p_1)^{-1}$ blocks).*

### 11.4.5 Cascade (series) decomposition and state-diagram (integrator-SFG) realization

**1. Cascade (Series) Realization:**
Factor $G(s)$ into a product of simple first-order (and real second-order) transfer blocks connected in series:

$$
G(s) = G_1(s)\,G_2(s)\,\cdots\,G_k(s)
$$

Choosing the output of each sub-block as a state variable produces a **lower-triangular (or upper-triangular)** state matrix $\mathbf{A}$ whose diagonal entries are directly the poles of the cascade blocks. Cascade decomposition is especially prized in digital filter and hardware controller implementation because finite word-length quantization errors stay localized inside individual first/second-order sections.

**2. State-Diagram (Integrator Signal Flow Graph) Method:**
A **state diagram** is a Signal Flow Graph whose *only* dynamic branches are pure integrators $s^{-1}$ (with every integrator output labeled as a state variable $X_i(s)$, and every integrator input labeled as $s X_i(s) \leftrightarrow \dot{x}_i(t)$).
- **Reading $(\mathbf{A}, \mathbf{B}, \mathbf{C}, \mathbf{D})$ directly from a state diagram:** Write the summing equation at each integrator input node $\dot{x}_i$ and at output node $y$ using only state nodes $x_j$ and input $u$.
- **Finding $G(s)$ from a state diagram:** Apply **Mason's Gain Formula** (Chapter 3) directly to the integrator SFG—providing a rapid cross-check of $\mathbf{C}(s\mathbf{I} - \mathbf{A})^{-1}\mathbf{B} + \mathbf{D}$!

---

## 11.5 Similarity Transformations

**Intuition:** Changing from one state-space realization to another is nothing more than **viewing the exact same 3D object from a rotated/stretched camera angle**. The coordinates of every point change, yet the object's physical length, volume, and shadow on the wall (eigenvalues, determinant, trace, and external transfer function $G(s)$) remain 100% unchanged.

```mermaid
flowchart LR
    A["Original State Space (A, B, C, D) in coordinates x"] -->|"Apply x = Pz with det(P) != 0"| B["Transformed State Space (A_bar, B_bar, C_bar, D_bar) in coordinates z"]
    B --> C["A_bar = P^-1 A P"]
    B --> D["B_bar = P^-1 B"]
    B --> E["C_bar = C P"]
    B --> F["D_bar = D"]
    C --> G["Invariants: Eigenvalues, Trace, Determinant, Char. Poly, and G(s)"]
```

### 11.5.1 Linear state transformation $\mathbf{x} = \mathbf{P}\mathbf{z}$ and transformed matrices $(\bar{\mathbf{A}}, \bar{\mathbf{B}}, \bar{\mathbf{C}}, \bar{\mathbf{D}})$

Let $\mathbf{P}$ be any constant **nonsingular** ($\det\mathbf{P} \ne 0$) $n \times n$ transformation matrix relating the old state vector $\mathbf{x}(t)$ to a new state vector $\mathbf{z}(t)$:

$$
\mathbf{x}(t) = \mathbf{P}\mathbf{z}(t) \qquad \Longleftrightarrow \qquad \mathbf{z}(t) = \mathbf{P}^{-1}\mathbf{x}(t)
$$

**Step-by-step derivation:**
Differentiate $\mathbf{x} = \mathbf{P}\mathbf{z}$ (since $\mathbf{P}$ is constant, $\dot{\mathbf{x}} = \mathbf{P}\dot{\mathbf{z}}$) and substitute into $\dot{\mathbf{x}} = \mathbf{A}\mathbf{x} + \mathbf{B}\mathbf{u}$ and $\mathbf{y} = \mathbf{C}\mathbf{x} + \mathbf{D}\mathbf{u}$:

$$
\mathbf{P}\dot{\mathbf{z}} = \mathbf{A}\mathbf{P}\mathbf{z} + \mathbf{B}\mathbf{u}, \qquad \mathbf{y} = \mathbf{C}\mathbf{P}\mathbf{z} + \mathbf{D}\mathbf{u}
$$

Pre-multiply the state equation by $\mathbf{P}^{-1}$:

$$
\dot{\mathbf{z}} = \underbrace{(\mathbf{P}^{-1}\mathbf{A}\mathbf{P})}_{\bar{\mathbf{A}}}\mathbf{z} + \underbrace{(\mathbf{P}^{-1}\mathbf{B})}_{\bar{\mathbf{B}}}\mathbf{u}, \qquad \mathbf{y} = \underbrace{(\mathbf{C}\mathbf{P})}_{\bar{\mathbf{C}}}\mathbf{z} + \underbrace{\mathbf{D}}_{\bar{\mathbf{D}}}\mathbf{u}
$$

The transformed quadruple $(\bar{\mathbf{A}}, \bar{\mathbf{B}}, \bar{\mathbf{C}}, \bar{\mathbf{D}}) = (\mathbf{P}^{-1}\mathbf{A}\mathbf{P},\; \mathbf{P}^{-1}\mathbf{B},\; \mathbf{C}\mathbf{P},\; \mathbf{D})$ is called **algebraically equivalent (similar)** to $(\mathbf{A}, \mathbf{B}, \mathbf{C}, \mathbf{D})$.

### 11.5.2 Invariance of eigenvalues, trace, determinant, characteristic polynomial, and transfer function

**Formal proofs of every similarity invariant:**

1. **Characteristic Polynomial & Eigenvalues Invariance:**
   $$
   \det(s\mathbf{I} - \bar{\mathbf{A}}) = \det(s\mathbf{P}^{-1}\mathbf{I}\mathbf{P} - \mathbf{P}^{-1}\mathbf{A}\mathbf{P}) = \det\big(\mathbf{P}^{-1}(s\mathbf{I} - \mathbf{A})\mathbf{P}\big) = \det(\mathbf{P}^{-1})\det(s\mathbf{I} - \mathbf{A})\det(\mathbf{P}) = \det(s\mathbf{I} - \mathbf{A})
   $$
   Since the characteristic polynomial is identical, all $n$ **eigenvalues** $\lambda_1, \dots, \lambda_n$, the **trace** ($\operatorname{tr}(\bar{\mathbf{A}}) = \sum \lambda_i = \operatorname{tr}(\mathbf{A})$), and the **determinant** ($\det(\bar{\mathbf{A}}) = \prod \lambda_i = \det(\mathbf{A})$) are strictly **invariant**.

2. **Transfer Function Matrix Invariance:**
   $$
   \begin{aligned}
   \bar{\mathbf{G}}(s) &= \bar{\mathbf{C}}(s\mathbf{I} - \bar{\mathbf{A}})^{-1}\bar{\mathbf{B}} + \bar{\mathbf{D}} \\
   &= (\mathbf{C}\mathbf{P})\big(\mathbf{P}^{-1}(s\mathbf{I} - \mathbf{A})\mathbf{P}\big)^{-1}(\mathbf{P}^{-1}\mathbf{B}) + \mathbf{D} \\
   &= \mathbf{C}\underbrace{\mathbf{P}\mathbf{P}^{-1}}_{\mathbf{I}}(s\mathbf{I} - \mathbf{A})^{-1}\underbrace{\mathbf{P}\mathbf{P}^{-1}}_{\mathbf{I}}\mathbf{B} + \mathbf{D} = \mathbf{G}(s)
   \end{aligned}
   $$
   *(Using the reverse-order matrix inverse rule $(\mathbf{X}\mathbf{Y}\mathbf{Z})^{-1} = \mathbf{Z}^{-1}\mathbf{Y}^{-1}\mathbf{X}^{-1}$.)*

### 11.5.3 Diagonalization via modal eigenvector matrix and decoupling of system modes

Suppose an $n \times n$ matrix $\mathbf{A}$ has $n$ **linearly independent eigenvectors** $\mathbf{v}_1, \mathbf{v}_2, \dots, \mathbf{v}_n$ corresponding to eigenvalues $\lambda_1, \lambda_2, \dots, \lambda_n$ (always guaranteed whenever all $n$ eigenvalues are distinct):

$$
\mathbf{A}\mathbf{v}_i = \lambda_i \mathbf{v}_i \qquad (i = 1, 2, \dots, n)
$$

Stack these $n$ eigenvectors as the columns of the **modal matrix** $\mathbf{M}$:

$$
\mathbf{M} = \begin{bmatrix} \mathbf{v}_1 & \mathbf{v}_2 & \cdots & \mathbf{v}_n \end{bmatrix}
$$

Then:

$$
\mathbf{A}\mathbf{M} = \begin{bmatrix} \mathbf{A}\mathbf{v}_1 & \cdots & \mathbf{A}\mathbf{v}_n \end{bmatrix} = \begin{bmatrix} \lambda_1\mathbf{v}_1 & \cdots & \lambda_n\mathbf{v}_n \end{bmatrix} = \mathbf{M}\,\mathbf{\Lambda}, \qquad \mathbf{\Lambda} = \operatorname{diag}(\lambda_1, \lambda_2, \dots, \lambda_n)
$$

Choosing $\mathbf{P} = \mathbf{M}$ (valid because linearly independent columns guarantee $\det\mathbf{M} \ne 0$) gives:

$$
\bar{\mathbf{A}} = \mathbf{M}^{-1}\mathbf{A}\mathbf{M} = \mathbf{\Lambda} = \operatorname{diag}(\lambda_1, \lambda_2, \dots, \lambda_n)
$$

- **Special Vandermonde shortcut for CCF:** When $\mathbf{A}$ is already in Controllable Canonical Form with distinct eigenvalues $\lambda_1, \dots, \lambda_n$, the modal matrix is immediately the **Vandermonde matrix** (no eigenvector solving needed!):
  $$
  \mathbf{M} = \begin{bmatrix}
  1 & 1 & \cdots & 1 \\
  \lambda_1 & \lambda_2 & \cdots & \lambda_n \\
  \lambda_1^2 & \lambda_2^2 & \cdots & \lambda_n^2 \\
  \vdots & \vdots & \ddots & \vdots \\
  \lambda_1^{n-1} & \lambda_2^{n-1} & \cdots & \lambda_n^{n-1}
  \end{bmatrix}
  $$
- **Physical decoupling meaning:** In the modal coordinates $\mathbf{z} = \mathbf{M}^{-1}\mathbf{x}$, every differential equation separates into an independent scalar first-order equation $\dot{z}_i = \lambda_i z_i + \bar{b}_i u$. Any physical response is simply a weighted sum of these $n$ pure decoupled modes $\mathbf{x}(t) = \sum_{i=1}^n z_i(t)\mathbf{v}_i$. (When $\mathbf{A}$ is defective and lacks $n$ independent eigenvectors for a repeated eigenvalue, **generalized eigenvectors** satisfy $(\mathbf{A} - \lambda\mathbf{I})\mathbf{v}_{k+1} = \mathbf{v}_k$ and transform $\mathbf{A}$ into Jordan Canonical Form $\mathbf{J} = \mathbf{M}^{-1}\mathbf{A}\mathbf{M}$.)

![Figure 11.5](./assets/Figure-11.5.png)
*Figure 11.5: Geometric interpretation of similarity transformation $\mathbf{x} = \mathbf{M}\mathbf{z}$ aligning coordinate axes along the system's modal eigenvectors $\mathbf{v}_1, \mathbf{v}_2$, converting coupled curved trajectories in physical $(x_1, x_2)$ space into decoupled pure exponential decay along $(z_1, z_2)$.*

---

## Chapter 11 Summary & Key Formulas

| Topic | Core Equation / Matrix Structure | Key Takeaway |
| :--- | :--- | :--- |
| **LTI State-Space Model** | $\dot{\mathbf{x}} = \mathbf{A}\mathbf{x} + \mathbf{B}\mathbf{u}$, $\;\mathbf{y} = \mathbf{C}\mathbf{x} + \mathbf{D}\mathbf{u}$ | Tracks all internal energy states, MIMO signals, and nonzero initial conditions. |
| **System Order** | $n = N_{\text{storage}} - N_{\text{all-}C\text{ loops}} - N_{\text{all-}L\text{ cut-sets}}$ | Equals number of *independent* energy-storage variables ($v_C, i_L, x, v$). |
| **Transfer Function Matrix** | $\mathbf{G}(s) = \mathbf{C}(s\mathbf{I} - \mathbf{A})^{-1}\mathbf{B} + \mathbf{D}$ | Poles of $\mathbf{G}(s)$ are a subset of eigenvalues of $\mathbf{A}$ (equal iff minimal). |
| **Controllable Canonical Form** | Bottom row of $\mathbf{A}_c$: $[-a_0 \;\cdots\; -a_{n-1}]$; $\mathbf{B}_c = [0\;\cdots\;1]^T$ | Always controllable; ideal canonical basis for pole-placement feedback. |
| **Observable Canonical Form** | $\mathbf{A}_o = \mathbf{A}_c^T$, $\;\mathbf{B}_o = \mathbf{C}_c^T$, $\;\mathbf{C}_o = \mathbf{B}_c^T$ | Exact transpose dual of CCF; always observable; ideal for observers. |
| **Diagonal & Jordan Forms** | $\mathbf{A}_d = \operatorname{diag}(p_i)$; repeated pole $\to$ Jordan block $\mathbf{J}_r(p)$ | Partial-fraction expansion gives decoupled modes directly. |
| **Similarity Transformation** | $\mathbf{x} = \mathbf{P}\mathbf{z} \implies (\mathbf{P}^{-1}\mathbf{A}\mathbf{P},\; \mathbf{P}^{-1}\mathbf{B},\; \mathbf{C}\mathbf{P},\; \mathbf{D})$ | Preserves eigenvalues, $\operatorname{tr}(\mathbf{A})$, $\det(\mathbf{A})$, $\Delta(s)$, and $\mathbf{G}(s)$. |
| **Modal Diagonalization** | $\mathbf{M} = [\mathbf{v}_1 \;\cdots\; \mathbf{v}_n] \implies \mathbf{M}^{-1}\mathbf{A}\mathbf{M} = \mathbf{\Lambda}$ | Decouples all $n$ modes; $\mathbf{M}$ is the Vandermonde matrix for CCF. |

---

[[INDEX|← Syllabus]] | [[10-Compensators-and-Controller-Design|← Previous]] | [[12-State-Space-Analysis-Solution-Controllability-and-Observability|Next →]] | [[CHEATSHEET|Cheat Sheet]]
