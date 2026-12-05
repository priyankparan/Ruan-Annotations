---
subject: "Control Systems"
topic: 12
status: complete
tags:
  - ec
  - control-systems
---

[[INDEX|← Syllabus]] | [[11-State-Space-Modeling-and-Canonical-Realizations|← Previous]] | [[13-State-Feedback-Design-and-Observers|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# Chapter 12: State-Space Analysis: Solution, Controllability, and Observability

> **Big-Picture Intuition:** Once we have captured a physical plant in state-space matrices $(\mathbf{A}, \mathbf{B}, \mathbf{C}, \mathbf{D})$, three foundational questions govern everything that follows: (1) **How does the state vector $\mathbf{x}(t)$ evolve in time?**—answered by the matrix exponential $e^{\mathbf{A}t}$, called the **State Transition Matrix**; (2) **Can our actuators actually steer every internal state wherever we want?**—**Controllability**; and (3) **Can our sensors deduce every internal state from the output measurements?**—**Observability**. Introduced by Rudolf Kalman in 1960, controllability and observability also expose the exact structural reason behind pole-zero cancellations and tell us which hidden internal modes are safe and which are catastrophic.

```mermaid
mindmap
  root((State Space Analysis))
    Solution of State Equations
      Homogeneous Response
      Forced Convolution Integral
      Complete Output Response
    State Transition Matrix
      Definition and Properties
      Laplace Resolvent Method
      Cayley Hamilton Method
      Modal and Jordan Method
      Sylvester Interpolation
      Internal vs BIBO Stability
    Controllability
      Physical Steering Intuition
      Kalman Rank Test
      Gilbert and PBH Tests
      Output Controllability
    Observability
      Physical Sensing Intuition
      Kalman Observability Test
      Gilbert and PBH Tests
      Kalman Duality Principle
    Minimal Realizations
      Kalman Four Subspaces
      Pole Zero Cancellation Link
      Stabilizability and Detectability
```

---

## 12.1 Solution of LTI State Equations

**Intuition:** Remember solving the scalar first-order differential equation $\dot{x} = a x + b u$ with initial value $x(0)$? Its exact solution is $x(t) = e^{at}x(0) + \int_0^t e^{a(t-\tau)} b u(\tau)\,d\tau$. Remarkably, the exact solution of an $n$-dimensional coupled vector system $\dot{\mathbf{x}} = \mathbf{A}\mathbf{x} + \mathbf{B}\mathbf{u}$ has the **identical formula**—simply replacing the scalar exponential $e^{at}$ with the **matrix exponential** $e^{\mathbf{A}t}$!

### 12.1.1 Homogeneous (zero-input) state equation and matrix exponential $e^{\mathbf{A}t}$

Setting the external input to zero ($\mathbf{u}(t) \equiv \mathbf{0}$) yields the **homogeneous (unforced) state equation**:

$$
\dot{\mathbf{x}}(t) = \mathbf{A}\mathbf{x}(t), \qquad \mathbf{x}(0) = \mathbf{x}_0
$$

**Power-series derivation:**
Assume a vector power series solution $\mathbf{x}(t) = \mathbf{c}_0 + \mathbf{c}_1 t + \mathbf{c}_2 t^2 + \mathbf{c}_3 t^3 + \dots$.
- Evaluating at $t = 0$ immediately gives $\mathbf{c}_0 = \mathbf{x}_0$.
- Differentiating term-by-term and equating to $\mathbf{A}\mathbf{x}(t)$:
  $$
  \mathbf{c}_1 + 2\mathbf{c}_2 t + 3\mathbf{c}_3 t^2 + \dots = \mathbf{A}\mathbf{c}_0 + \mathbf{A}\mathbf{c}_1 t + \mathbf{A}\mathbf{c}_2 t^2 + \dots
  $$
- Matching powers of $t$ yields $\mathbf{c}_1 = \mathbf{A}\mathbf{x}_0$, $\mathbf{c}_2 = \frac{1}{2!}\mathbf{A}^2\mathbf{x}_0$, $\dots$, $\mathbf{c}_k = \frac{1}{k!}\mathbf{A}^k\mathbf{x}_0$.

Defining the **matrix exponential** $e^{\mathbf{A}t}$ by its absolutely convergent Taylor series (for every finite square matrix $\mathbf{A}$ and finite $t$):

$$
e^{\mathbf{A}t} \triangleq \mathbf{I} + \mathbf{A}t + \frac{1}{2!}\mathbf{A}^2 t^2 + \frac{1}{3!}\mathbf{A}^3 t^3 + \dots = \sum_{k=0}^{\infty} \frac{\mathbf{A}^k t^k}{k!}
$$

the exact unique **zero-input (free) state response** is:

$$
\mathbf{x}_{\text{zi}}(t) = e^{\mathbf{A}t}\mathbf{x}(0) \qquad \Big(\text{or for general initial time } t_0:\;\; \mathbf{x}_{\text{zi}}(t) = e^{\mathbf{A}(t - t_0)}\mathbf{x}(t_0)\Big)
$$

### 12.1.2 Non-homogeneous (forced) state equation: zero-input response + zero-state convolution integral

Now restore the input $\mathbf{u}(t)$ in $\dot{\mathbf{x}}(t) - \mathbf{A}\mathbf{x}(t) = \mathbf{B}\mathbf{u}(t)$.

**Integrating-factor derivation:**
Pre-multiply both sides by the matrix integrating factor $e^{-\mathbf{A}t}$ (note that $\mathbf{A}$ commutes with $e^{-\mathbf{A}t}$, so $\frac{d}{dt}(e^{-\mathbf{A}t}) = -\mathbf{A}e^{-\mathbf{A}t} = -e^{-\mathbf{A}t}\mathbf{A}$):

$$
e^{-\mathbf{A}t}\dot{\mathbf{x}}(t) - e^{-\mathbf{A}t}\mathbf{A}\mathbf{x}(t) = e^{-\mathbf{A}t}\mathbf{B}\mathbf{u}(t) \implies \frac{d}{dt}\Big[e^{-\mathbf{A}t}\mathbf{x}(t)\Big] = e^{-\mathbf{A}t}\mathbf{B}\mathbf{u}(t)
$$

Integrate both sides from initial time $t_0$ to $t$ (using dummy variable $\tau$):

$$
e^{-\mathbf{A}t}\mathbf{x}(t) - e^{-\mathbf{A}t_0}\mathbf{x}(t_0) = \int_{t_0}^{t} e^{-\mathbf{A}\tau}\mathbf{B}\mathbf{u}(\tau)\,d\tau
$$

Pre-multiply both sides by $e^{\mathbf{A}t}$ and apply $e^{\mathbf{A}t}e^{-\mathbf{A}\tau} = e^{\mathbf{A}(t - \tau)}$ (valid because $\mathbf{A}t$ and $-\mathbf{A}\tau$ commute):

$$
\mathbf{x}(t) = \underbrace{e^{\mathbf{A}(t - t_0)}\mathbf{x}(t_0)}_{\text{Zero-Input Response (ZIR)}} + \underbrace{\int_{t_0}^{t} e^{\mathbf{A}(t - \tau)}\mathbf{B}\mathbf{u}(\tau)\,d\tau}_{\text{Zero-State Response (ZSR)}}
$$

For $t_0 = 0$:

$$
\mathbf{x}(t) = e^{\mathbf{A}t}\mathbf{x}(0) + \int_{0}^{t} e^{\mathbf{A}(t - \tau)}\mathbf{B}\mathbf{u}(\tau)\,d\tau
$$

### 12.1.3 Complete output response $\mathbf{y}(t)$ in time and Laplace domains

**1. Time-Domain Output Solution:**
Substituting $\mathbf{x}(t)$ into $\mathbf{y}(t) = \mathbf{C}\mathbf{x}(t) + \mathbf{D}\mathbf{u}(t)$ (with $t_0 = 0$):

$$
\mathbf{y}(t) = \underbrace{\mathbf{C}e^{\mathbf{A}t}\mathbf{x}(0)}_{\text{Zero-Input Output}} + \underbrace{\int_{0}^{t} \mathbf{C}e^{\mathbf{A}(t-\tau)}\mathbf{B}\mathbf{u}(\tau)\,d\tau + \mathbf{D}\mathbf{u}(t)}_{\text{Zero-State Output}}
$$

Notice that the **impulse response matrix** of the LTI system is directly $\mathbf{H}(t) = \mathbf{C}e^{\mathbf{A}t}\mathbf{B}\,u_s(t) + \mathbf{D}\,\delta(t)$.

**2. Laplace-Domain Complete Solution (including nonzero $\mathbf{x}(0^-)$):**
Taking the unilateral Laplace transform of $\dot{\mathbf{x}} = \mathbf{A}\mathbf{x} + \mathbf{B}\mathbf{u}$ keeps the initial-condition term:

$$
s\mathbf{X}(s) - \mathbf{x}(0^-) = \mathbf{A}\mathbf{X}(s) + \mathbf{B}\mathbf{U}(s) \implies (s\mathbf{I} - \mathbf{A})\mathbf{X}(s) = \mathbf{x}(0^-) + \mathbf{B}\mathbf{U}(s)
$$

$$
\mathbf{X}(s) = \underbrace{(s\mathbf{I} - \mathbf{A})^{-1}\mathbf{x}(0^-)}_{\text{ZIR in } s\text{-domain}} + \underbrace{(s\mathbf{I} - \mathbf{A})^{-1}\mathbf{B}\mathbf{U}(s)}_{\text{ZSR in } s\text{-domain}}
$$

$$
\mathbf{Y}(s) = \mathbf{C}(s\mathbf{I} - \mathbf{A})^{-1}\mathbf{x}(0^-) + \Big[\mathbf{C}(s\mathbf{I} - \mathbf{A})^{-1}\mathbf{B} + \mathbf{D}\Big]\mathbf{U}(s)
$$

---

## 12.2 The State Transition Matrix (STM)

**Intuition:** Think of the State Transition Matrix $\mathbf{\Phi}(t) = e^{\mathbf{A}t}$ as the system's **time-travel operator**: hand it the state vector $\mathbf{x}(0)$ at $t = 0$, and multiplying by $\mathbf{\Phi}(t)$ teleports the unforced system forward to its exact state $\mathbf{x}(t)$ at any future (or past!) instant $t$.

### 12.2.1 Definition $\mathbf{\Phi}(t) = e^{\mathbf{A}t}$ and physical meaning of state propagation

For an LTI system $\dot{\mathbf{x}} = \mathbf{A}\mathbf{x}$, the $n \times n$ **State Transition Matrix (STM)** is defined as the unique matrix function $\mathbf{\Phi}(t)$ satisfying the matrix differential equation:

$$
\dot{\mathbf{\Phi}}(t) = \mathbf{A}\mathbf{\Phi}(t), \qquad \mathbf{\Phi}(0) = \mathbf{I} \qquad \Longrightarrow \qquad \mathbf{\Phi}(t) = e^{\mathbf{A}t}
$$

Physically, the $j$-th column of $\mathbf{\Phi}(t)$ is the exact zero-input state trajectory $\mathbf{x}(t)$ produced when the $j$-th state starts at $1$ and all other states start at $0$ ($\mathbf{x}(0) = \mathbf{e}_j$). Thus $\mathbf{\Phi}_{ij}(t)$ measures how strongly initial energy in state $j$ leaks into state $i$ after time $t$.

### 12.2.2 Fundamental properties of $\mathbf{\Phi}(t)$: identity at $t=0$, inverse, semigroup/composition, derivative

Every LTI State Transition Matrix $\mathbf{\Phi}(t) = e^{\mathbf{A}t}$ obeys six exact algebraic identities (frequently tested directly in GATE EC and university exams):

| # | Property | Exact Identity | Physical Meaning / Verification |
| :---: | :--- | :--- | :--- |
| **1** | **Initial Identity** | $\mathbf{\Phi}(0) = e^{\mathbf{A}\cdot 0} = \mathbf{I}$ | Zero elapsed time leaves the state unchanged. |
| **2** | **Differential Equation** | $\dfrac{d}{dt}\mathbf{\Phi}(t) = \mathbf{A}\mathbf{\Phi}(t) = \mathbf{\Phi}(t)\mathbf{A}$ | $\mathbf{A}$ commutes with $e^{\mathbf{A}t}$; evaluate $\dot{\mathbf{\Phi}}(0) = \mathbf{A}$ to recover $\mathbf{A}$ from a given $\mathbf{\Phi}(t)$! |
| **3** | **Inverse (Time Reversal)** | $\mathbf{\Phi}^{-1}(t) = \mathbf{\Phi}(-t) = e^{-\mathbf{A}t}$ | $\mathbf{\Phi}(t)$ is **always nonsingular** ($\det\mathbf{\Phi}(t) = e^{\operatorname{tr}(\mathbf{A})t} > 0$ for all finite $t$). |
| **4** | **Semigroup (Composition)** | $\mathbf{\Phi}(t_2 - t_1)\mathbf{\Phi}(t_1 - t_0) = \mathbf{\Phi}(t_2 - t_0)$ | Propagating from $t_0 \to t_1$ then $t_1 \to t_2$ equals jumping directly $t_0 \to t_2$. |
| **5** | **Power / Scaling Law** | $\big[\mathbf{\Phi}(t)\big]^k = \mathbf{\Phi}(kt) = e^{k\mathbf{A}t}$ | Stepping $k$ equal intervals of length $t$ equals one jump of length $kt$. |
| **6** | **Determinant (Jacobi-Liouville)** | $\det\big(\mathbf{\Phi}(t)\big) = e^{\operatorname{tr}(\mathbf{A})\,t}$ | Measures state-space volume expansion/contraction rate along trajectories. |

> [!warning]
> **Matrix Exponential Trap:** In general, for two matrices $\mathbf{A}$ and $\mathbf{B}$, $e^{(\mathbf{A}+\mathbf{B})t} \ne e^{\mathbf{A}t}e^{\mathbf{B}t}$ **unless** $\mathbf{A}$ and $\mathbf{B}$ commute ($\mathbf{A}\mathbf{B} = \mathbf{B}\mathbf{A}$)! The semigroup law works for $\mathbf{\Phi}(t_1)\mathbf{\Phi}(t_2) = \mathbf{\Phi}(t_1 + t_2)$ specifically because $\mathbf{A}t_1$ and $\mathbf{A}t_2$ *do* commute.

![Figure 12.1](./assets/Figure-12.1.png)
*Figure 12.1: Geometric action of the State Transition Matrix $\mathbf{\Phi}(t)$ propagating an initial state $\mathbf{x}(t_0)$ smoothly along the unforced trajectory via the semigroup law $\mathbf{\Phi}(t_2 - t_0) = \mathbf{\Phi}(t_2 - t_1)\mathbf{\Phi}(t_1 - t_0)$, contrasted with forced state steering via the convolution integral.*

### 12.2.3 Method 1: Laplace transform method $\mathbf{\Phi}(t) = \mathcal{L}^{-1}\{(s\mathbf{I}-\mathbf{A})^{-1}\}$

Comparing the time-domain zero-input solution $\mathbf{x}_{\text{zi}}(t) = \mathbf{\Phi}(t)\mathbf{x}(0)$ with the Laplace-domain zero-input solution $\mathbf{X}_{\text{zi}}(s) = (s\mathbf{I} - \mathbf{A})^{-1}\mathbf{x}(0)$ directly yields:

$$
\mathbf{\Phi}(s) = \mathcal{L}\{\mathbf{\Phi}(t)\} = (s\mathbf{I} - \mathbf{A})^{-1} = \frac{\operatorname{adj}(s\mathbf{I} - \mathbf{A})}{\det(s\mathbf{I} - \mathbf{A})}
$$

$$
\mathbf{\Phi}(t) = e^{\mathbf{A}t} = \mathcal{L}^{-1}\big\{(s\mathbf{I} - \mathbf{A})^{-1}\big\}
$$

**Procedure:** Form $(s\mathbf{I} - \mathbf{A})$, compute its inverse entry-by-entry (fast for $2 \times 2$ and $3 \times 3$ matrices), expand each rational entry into partial fractions, and take the inverse Laplace transform of every entry.

### 12.2.4 Method 2: Cayley-Hamilton theorem method

**Intuition:** The infinite Taylor series $e^{\mathbf{A}t} = \sum_{k=0}^\infty \frac{t^k}{k!}\mathbf{A}^k$ appears to require infinitely many matrix powers. **Cayley-Hamilton** collapses that infinite sum into a **finite polynomial of degree at most $(n - 1)$**!

**Statement of the Cayley-Hamilton Theorem:** Every $n \times n$ matrix $\mathbf{A}$ satisfies its own characteristic equation $\Delta(\lambda) = \det(\lambda\mathbf{I} - \mathbf{A}) = 0$:

$$
\Delta(\mathbf{A}) = \mathbf{A}^n + a_{n-1}\mathbf{A}^{n-1} + \dots + a_1\mathbf{A} + a_0\mathbf{I} = \mathbf{0}
$$

Because $\mathbf{A}^n$ (and hence every higher power $\mathbf{A}^{n+1}, \mathbf{A}^{n+2}, \dots$) can be recursively substituted as a linear combination of $\mathbf{I}, \mathbf{A}, \dots, \mathbf{A}^{n-1}$, **any** analytic matrix function $f(\mathbf{A})$ (including $f(\mathbf{A}) = e^{\mathbf{A}t}$) reduces identically to a polynomial $g(\mathbf{A})$ of degree $(n - 1)$:

$$
e^{\mathbf{A}t} = \alpha_0(t)\mathbf{I} + \alpha_1(t)\mathbf{A} + \alpha_2(t)\mathbf{A}^2 + \dots + \alpha_{n-1}(t)\mathbf{A}^{n-1}
$$

**How to solve for the scalar coefficient functions $\alpha_0(t), \dots, \alpha_{n-1}(t)$:**
Because every eigenvalue $\lambda_i$ of $\mathbf{A}$ satisfies the same remainder identity $f(\lambda_i) = g(\lambda_i)$:
- **Distinct eigenvalues $\lambda_1, \dots, \lambda_n$:** Solve the $n$ linear scalar equations:
  $$
  e^{\lambda_i t} = \alpha_0(t) + \alpha_1(t)\lambda_i + \dots + \alpha_{n-1}(t)\lambda_i^{n-1}, \qquad i = 1, 2, \dots, n
  $$
- **Repeated eigenvalue $\lambda_1$ of multiplicity $r$:** Differentiate $g(\lambda) = e^{\lambda t}$ with respect to $\lambda$ up to $(r - 1)$ times at $\lambda = \lambda_1$:
  $$
  \left.\frac{d^k}{d\lambda^k}\big(e^{\lambda t}\big)\right|_{\lambda=\lambda_1} = t^k e^{\lambda_1 t} = \left.\frac{d^k}{d\lambda^k}\Big(\alpha_0 + \alpha_1\lambda + \dots + \alpha_{n-1}\lambda^{n-1}\Big)\right|_{\lambda=\lambda_1}, \qquad k = 0, 1, \dots, r - 1
  $$

### 12.2.5 Method 3: Diagonalization (modal) and Jordan-block method

If $\mathbf{M}$ transforms $\mathbf{A}$ into diagonal form $\mathbf{\Lambda} = \mathbf{M}^{-1}\mathbf{A}\mathbf{M} = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$, then $\mathbf{A}^k = \mathbf{M}\mathbf{\Lambda}^k\mathbf{M}^{-1}$ for every $k \ge 0$, so substituting into the power series gives:

$$
e^{\mathbf{A}t} = \sum_{k=0}^\infty \frac{t^k}{k!}\mathbf{M}\mathbf{\Lambda}^k\mathbf{M}^{-1} = \mathbf{M}\,e^{\mathbf{\Lambda}t}\,\mathbf{M}^{-1} = \mathbf{M}\,\operatorname{diag}\!\big(e^{\lambda_1 t},\; e^{\lambda_2 t},\; \dots,\; e^{\lambda_n t}\big)\,\mathbf{M}^{-1}
$$

**Jordan-block extension (defective matrices with repeated eigenvalues):**
Write an $r \times r$ Jordan block as $\mathbf{J}_r(\lambda) = \lambda\mathbf{I} + \mathbf{N}$, where $\mathbf{N}$ is the superdiagonal nilpotent shift matrix ($\mathbf{N}^r = \mathbf{0}$). Because $\lambda\mathbf{I}$ and $\mathbf{N}$ commute:

$$
e^{\mathbf{J}_r(\lambda)t} = e^{\lambda\mathbf{I}t}\,e^{\mathbf{N}t} = e^{\lambda t}\left(\mathbf{I} + \mathbf{N}t + \frac{t^2}{2!}\mathbf{N}^2 + \dots + \frac{t^{r-1}}{(r-1)!}\mathbf{N}^{r-1}\right) = e^{\lambda t}
\begin{bmatrix}
1 & t & \frac{t^2}{2!} & \cdots & \frac{t^{r-1}}{(r-1)!} \\
0 & 1 & t & \cdots & \frac{t^{r-2}}{(r-2)!} \\
\vdots & \vdots & \ddots & \ddots & \vdots \\
0 & 0 & \cdots & 1 & t \\
0 & 0 & \cdots & 0 & 1
\end{bmatrix}
$$

Then $e^{\mathbf{A}t} = \mathbf{M}\,\operatorname{blockdiag}\!\big(e^{\mathbf{J}_1 t}, \dots, e^{\mathbf{J}_q t}\big)\,\mathbf{M}^{-1}$.

### 12.2.6 Method 4: Sylvester's interpolation formula

For an $n \times n$ matrix $\mathbf{A}$ with **$n$ distinct eigenvalues** $\lambda_1, \lambda_2, \dots, \lambda_n$, solving the Cayley-Hamilton system in closed form via Lagrange interpolation yields **Sylvester's interpolation formula** directly without inverting a Vandermonde system:

$$
f(\mathbf{A}) = \sum_{i=1}^{n} f(\lambda_i)\,\mathbf{L}_i(\mathbf{A}) \implies e^{\mathbf{A}t} = \sum_{i=1}^{n} e^{\lambda_i t}\prod_{\substack{j=1 \\ j \ne i}}^{n} \frac{\mathbf{A} - \lambda_j \mathbf{I}}{\lambda_i - \lambda_j}
$$

Each **Frobenius / Lagrange constituent matrix** $\mathbf{L}_i(\mathbf{A}) = \prod_{j \ne i}\frac{\mathbf{A} - \lambda_j\mathbf{I}}{\lambda_i - \lambda_j}$ is an orthogonal projection onto the $i$-th eigenspace ($\sum \mathbf{L}_i = \mathbf{I}$, $\mathbf{L}_i^2 = \mathbf{L}_i$, $\mathbf{L}_i\mathbf{L}_j = \mathbf{0}$ for $i \ne j$).

### 12.2.7 Internal (Lyapunov/eigenvalue) stability vs. BIBO stability in state space

State space cleanly separates **internal stability** (behavior of all internal states $\mathbf{x}(t)$) from **external BIBO stability** (behavior of input-output map $\mathbf{G}(s)$):

1. **Internal Asymptotic Stability (Zero-Input / Lyapunov Stability):**
   An LTI system $\dot{\mathbf{x}} = \mathbf{A}\mathbf{x}$ is **asymptotically stable** ($\lim_{t \to \infty}\mathbf{x}(t) = \mathbf{0}$ for all $\mathbf{x}(0)$) if and only if **every eigenvalue of $\mathbf{A}$ lies strictly in the open Left-Half Plane**:
   $$
   \operatorname{Re}(\lambda_i) < 0 \qquad \forall\, i = 1, 2, \dots, n
   $$
   It is **marginally stable** (Lyapunov stable, bounded $\mathbf{x}(t)$) iff all $\operatorname{Re}(\lambda_i) \le 0$ and every eigenvalue on the $j\omega$-axis ($\operatorname{Re}(\lambda_i) = 0$) has **simple Jordan blocks** ($1 \times 1$, i.e., geometric multiplicity equals algebraic multiplicity, producing no $t^k e^{j\omega t}$ growth).

2. **External BIBO Stability:**
   The system is **BIBO stable** if and only if **every pole of $\mathbf{G}(s) = \mathbf{C}(s\mathbf{I}-\mathbf{A})^{-1}\mathbf{B} + \mathbf{D}$** (after canceling all common numerator-denominator factors) lies strictly in the open LHP.

> [!important]
> **Fundamental Relationship:**
> - **Internal Asymptotic Stability $\implies$ BIBO Stability** (always true, because every pole of $\mathbf{G}(s)$ is an eigenvalue of $\mathbf{A}$).
> - **BIBO Stability $\not\implies$ Internal Asymptotic Stability** in general! If an **unstable** eigenvalue ($\operatorname{Re}(\lambda) \ge 0$) is canceled out of $\mathbf{G}(s)$ (hidden because it is uncontrollable or unobservable), the system looks BIBO-stable externally while blowing up internally!
> - **Equivalence:** For a **minimal realization** (both completely controllable and completely observable), internal asymptotic stability $\Longleftrightarrow$ BIBO stability.

---

## 12.3 Controllability

**Intuition:** Imagine steering a car whose steering column snapped off: you can push the gas pedal all day (change longitudinal velocity $x_1$), yet you have zero authority over lateral position $x_2$. **Controllability** asks: does the input matrix $\mathbf{B}$, working through the internal couplings in $\mathbf{A}$, reach *every single direction* of the $n$-dimensional state space?

### 12.3.1 Physical definition and geometric intuition of complete state controllability

**Kalman's Formal Definition (1960):**
An LTI system $\dot{\mathbf{x}} = \mathbf{A}\mathbf{x} + \mathbf{B}\mathbf{u}$ (or matrix pair $(\mathbf{A}, \mathbf{B})$) is **completely state controllable** if, for *any* initial state $\mathbf{x}(t_0) = \mathbf{x}_0$ and *any* desired final state $\mathbf{x}_f \in \mathbb{R}^n$, there exists an unconstrained piecewise-continuous control input $\mathbf{u}(t)$ that transfers the state from $\mathbf{x}_0$ to $\mathbf{x}_f$ in some **finite time** $t_f > t_0$.

### 12.3.2 Kalman's controllability matrix $\mathbf{Q}_c = [\mathbf{B} \;\; \mathbf{A}\mathbf{B} \;\; \dots \;\; \mathbf{A}^{n-1}\mathbf{B}]$ and rank condition

**Step-by-step derivation via Cayley-Hamilton:**
Without loss of generality, steer an arbitrary initial state $\mathbf{x}(0) = \mathbf{x}_0$ to the origin $\mathbf{x}(t_f) = \mathbf{0}$ at finite time $t_f > 0$:

$$
\mathbf{0} = e^{\mathbf{A}t_f}\mathbf{x}_0 + \int_{0}^{t_f} e^{\mathbf{A}(t_f - \tau)}\mathbf{B}\mathbf{u}(\tau)\,d\tau \implies -\mathbf{x}_0 = \int_{0}^{t_f} e^{-\mathbf{A}\tau}\mathbf{B}\mathbf{u}(\tau)\,d\tau
$$

Apply the Cayley-Hamilton expansion to $e^{-\mathbf{A}\tau} = \sum_{k=0}^{n-1} \beta_k(\tau)\mathbf{A}^k$ and substitute inside the integral:

$$
-\mathbf{x}_0 = \sum_{k=0}^{n-1} \mathbf{A}^k \mathbf{B} \underbrace{\int_{0}^{t_f} \beta_k(\tau)\mathbf{u}(\tau)\,d\tau}_{\mathbf{w}_k} = \begin{bmatrix} \mathbf{B} & \mathbf{A}\mathbf{B} & \mathbf{A}^2\mathbf{B} & \cdots & \mathbf{A}^{n-1}\mathbf{B} \end{bmatrix} \begin{bmatrix} \mathbf{w}_0 \\ \mathbf{w}_1 \\ \mathbf{w}_2 \\ \vdots \\ \mathbf{w}_{n-1} \end{bmatrix} = \mathbf{Q}_c\,\mathbf{w}
$$

For an arbitrary vector $-\mathbf{x}_0 \in \mathbb{R}^n$ to lie in the column space of $\mathbf{Q}_c$, the $n \times nm$ **Kalman Controllability Matrix**

$$
\mathbf{Q}_c \triangleq \begin{bmatrix} \mathbf{B} & \mathbf{A}\mathbf{B} & \mathbf{A}^2\mathbf{B} & \cdots & \mathbf{A}^{n-1}\mathbf{B} \end{bmatrix}
$$

must span all of $\mathbb{R}^n$:

> [!important]
> **Kalman's Controllability Theorem:** The LTI pair $(\mathbf{A}, \mathbf{B})$ is **completely state controllable** if and only if:
> $$\operatorname{rank}(\mathbf{Q}_c) = n$$
> For a SISO system ($m = 1$), $\mathbf{Q}_c$ is a square $n \times n$ matrix, so the condition simplifies to **$\det(\mathbf{Q}_c) \ne 0$**. Moreover, controllability is **invariant under any nonsingular similarity transformation** $\mathbf{x} = \mathbf{P}\mathbf{z}$ (since $\bar{\mathbf{Q}}_c = \mathbf{P}^{-1}\mathbf{Q}_c$ has the exact same rank).

### 12.3.3 Gilbert's (modal / diagonal-form) test and Popov-Belevitch-Hautus (PBH) test

Kalman's rank test tells us *yes/no*, but **Gilbert's test** and the **PBH test** pinpoint *which exact eigenvalue (mode)* is uncontrollable!

1. **Gilbert's Modal Controllability Test (Diagonal / Jordan Form):**
   Transform $(\mathbf{A}, \mathbf{B})$ into diagonal canonical form $(\mathbf{\Lambda}, \bar{\mathbf{B}})$ where $\bar{\mathbf{B}} = \mathbf{M}^{-1}\mathbf{B}$:
   - **Distinct eigenvalues:** The system is completely controllable if and only if **no row of $\bar{\mathbf{B}}$ is identically zero** (if row $i$ of $\bar{\mathbf{B}}$ is zero, then $\dot{z}_i = \lambda_i z_i + 0\cdot\mathbf{u}$, so mode $\lambda_i$ is completely disconnected from the input!).
   - **Repeated eigenvalues (Jordan form):** Each eigenvalue must have at most one Jordan block per linearly independent input column (for SISO, at most *one* Jordan block per distinct eigenvalue), and the rows of $\bar{\mathbf{B}}$ corresponding to the **last row** of every Jordan block must be linearly independent (nonzero for SISO).

2. **Popov-Belevitch-Hautus (PBH) Controllability Test (valid for ALL matrices, including repeated/defective):**
   The pair $(\mathbf{A}, \mathbf{B})$ is completely state controllable if and only if for **every eigenvalue $\lambda$ of $\mathbf{A}$** (equivalently for all $s \in \mathbb{C}$):
   $$
   \operatorname{rank}\!\big[\,\lambda\mathbf{I} - \mathbf{A} \;\; \mathbf{B}\,\big] = n
   $$
   **Left-eigenvector PBH form:** Equivalently, there exists **no nonzero left eigenvector $\mathbf{q}^T$ of $\mathbf{A}$** ($\mathbf{q}^T\mathbf{A} = \lambda\mathbf{q}^T$) that is orthogonal to $\mathbf{B}$ ($\mathbf{q}^T\mathbf{B} = \mathbf{0}$). If $\mathbf{q}^T\mathbf{B} = \mathbf{0}$ for some left eigenvector of $\lambda_i$, then mode $\lambda_i$ is explicitly the uncontrollable mode.

### 12.3.4 Output controllability vs. state controllability

Sometimes we only care about driving the $p$-dimensional **output** $\mathbf{y}(t) = \mathbf{C}\mathbf{x}(t) + \mathbf{D}\mathbf{u}(t)$ to any arbitrary final vector $\mathbf{y}_f \in \mathbb{R}^p$ in finite time.

**Kalman's Output Controllability Theorem:**
The system $(\mathbf{A}, \mathbf{B}, \mathbf{C}, \mathbf{D})$ is **completely output controllable** if and only if the $p \times (n+1)m$ **output controllability matrix**

$$
\mathbf{Q}_{oc} \triangleq \begin{bmatrix} \mathbf{C}\mathbf{B} & \mathbf{C}\mathbf{A}\mathbf{B} & \mathbf{C}\mathbf{A}^2\mathbf{B} & \cdots & \mathbf{C}\mathbf{A}^{n-1}\mathbf{B} & \mathbf{D} \end{bmatrix}
$$

has full row rank:

$$
\operatorname{rank}(\mathbf{Q}_{oc}) = p
$$

- **State controllability $\not\Rightarrow$ output controllability** in general (e.g., if $\mathbf{C}$ has linearly dependent rows or a zero row with $\mathbf{D} = \mathbf{0}$, you cannot independently steer outputs even when all states are controllable). However, if $\mathbf{D} = \mathbf{0}$ and $\operatorname{rank}(\mathbf{C}) = p$, state controllability *does* imply output controllability.
- **Output controllability $\not\Rightarrow$ state controllability** (e.g., a large nonzero $\mathbf{D}$ or observable controllable subset can steer $y(t)$ even while an uncoupled state remains uncontrollable).

---

## 12.4 Observability

**Intuition:** Now flip the mirror around. Instead of pushing the plant with actuators, suppose you sit silently watching only the output sensor waveform $\mathbf{y}(t)$ (and knowing $\mathbf{u}(t)$) over a short time window $[t_0, t_f]$. **Observability** asks: does the output sensor $\mathbf{C}$, listening through the internal couplings in $\mathbf{A}$, let you uniquely reconstruct the hidden initial state $\mathbf{x}(t_0)$—or is some internal mode moving silently in the sensor's blind spot?

### 12.4.1 Physical definition and geometric intuition of complete state observability

**Kalman's Formal Definition (1960):**
An LTI system $\dot{\mathbf{x}} = \mathbf{A}\mathbf{x} + \mathbf{B}\mathbf{u}$, $\mathbf{y} = \mathbf{C}\mathbf{x} + \mathbf{D}\mathbf{u}$ (or matrix pair $(\mathbf{A}, \mathbf{C})$) is **completely observable** if *every* arbitrary initial state $\mathbf{x}(t_0)$ can be **uniquely determined** from knowledge of the output $\mathbf{y}(t)$ (and input $\mathbf{u}(t)$) over a finite observation interval $t_0 \le t \le t_f$.

![Figure 12.2](./assets/Figure-12.2.png)
*Figure 12.2: Physical circuit intuition of uncontrollability and unobservability using a symmetric balanced RC bridge network: equal time constants render the differential capacitor-voltage mode immune to the input source (uncontrollable) or invisible across the bridge output terminals (unobservable).*

### 12.4.2 Kalman's observability matrix $\mathbf{Q}_o$ and rank condition

**Step-by-step derivative derivation:**
Because the forced response from a known input $\mathbf{u}(t)$ can always be subtracted out, set $\mathbf{u}(t) \equiv \mathbf{0}$ so $\mathbf{y}(t) = \mathbf{C}\mathbf{x}(t)$ and $\dot{\mathbf{x}}(t) = \mathbf{A}\mathbf{x}(t)$. Differentiate $\mathbf{y}(t)$ successively $(n - 1)$ times at $t = 0$:

$$
\begin{aligned}
\mathbf{y}(0) &= \mathbf{C}\mathbf{x}(0) \\
\dot{\mathbf{y}}(0) &= \mathbf{C}\dot{\mathbf{x}}(0) = \mathbf{C}\mathbf{A}\mathbf{x}(0) \\
\ddot{\mathbf{y}}(0) &= \mathbf{C}\mathbf{A}^2\mathbf{x}(0) \\
&\;\;\vdots \\
\mathbf{y}^{(n-1)}(0) &= \mathbf{C}\mathbf{A}^{n-1}\mathbf{x}(0)
\end{aligned}
$$

Stacking these $n$ vector equations into one linear system (Cayley-Hamilton guarantees higher derivatives add no new linearly independent rows):

$$
\begin{bmatrix} \mathbf{y}(0) \\ \dot{\mathbf{y}}(0) \\ \ddot{\mathbf{y}}(0) \\ \vdots \\ \mathbf{y}^{(n-1)}(0) \end{bmatrix}
=
\underbrace{\begin{bmatrix} \mathbf{C} \\ \mathbf{C}\mathbf{A} \\ \mathbf{C}\mathbf{A}^2 \\ \vdots \\ \mathbf{C}\mathbf{A}^{n-1} \end{bmatrix}}_{\mathbf{Q}_o} \mathbf{x}(0)
$$

A unique solution for $\mathbf{x}(0) \in \mathbb{R}^n$ exists if and only if the $np \times n$ **Kalman Observability Matrix** $\mathbf{Q}_o$ has full column rank:

> [!important]
> **Kalman's Observability Theorem:** The LTI pair $(\mathbf{A}, \mathbf{C})$ is **completely observable** if and only if:
> $$\operatorname{rank}(\mathbf{Q}_o) = \operatorname{rank}\!\begin{bmatrix} \mathbf{C} \\ \mathbf{C}\mathbf{A} \\ \vdots \\ \mathbf{C}\mathbf{A}^{n-1} \end{bmatrix} = n$$
> For a SISO system ($p = 1$), $\mathbf{Q}_o$ is a square $n \times n$ matrix, so the condition simplifies to **$\det(\mathbf{Q}_o) \ne 0$**. Observability is strictly **invariant under similarity transformations** ($\bar{\mathbf{Q}}_o = \mathbf{Q}_o\mathbf{P}$).

### 12.4.3 Gilbert's modal test and PBH observability test

1. **Gilbert's Modal Observability Test (Diagonal / Jordan Form):**
   Transform $(\mathbf{A}, \mathbf{C})$ into diagonal canonical form $(\mathbf{\Lambda}, \bar{\mathbf{C}})$ where $\bar{\mathbf{C}} = \mathbf{C}\mathbf{M}$:
   - **Distinct eigenvalues:** Completely observable if and only if **no column of $\bar{\mathbf{C}}$ is identically zero** (if column $i$ of $\bar{\mathbf{C}}$ is zero, state $z_i$ never contributes to $\mathbf{y} = \bar{\mathbf{C}}\mathbf{z}$ and is blind to the sensor!).
   - **Repeated eigenvalues (Jordan form):** The columns of $\bar{\mathbf{C}}$ corresponding to the **first column** of each Jordan block belonging to the same eigenvalue must be linearly independent (and for SISO, at most one Jordan block per eigenvalue with nonzero first column entry in $\bar{\mathbf{C}}$).

2. **Popov-Belevitch-Hautus (PBH) Observability Test:**
   The pair $(\mathbf{A}, \mathbf{C})$ is completely observable if and only if for **every eigenvalue $\lambda$ of $\mathbf{A}$**:
   $$
   \operatorname{rank}\!\begin{bmatrix} \lambda\mathbf{I} - \mathbf{A} \\ \mathbf{C} \end{bmatrix} = n
   $$
   **Right-eigenvector PBH form:** Equivalently, there exists **no nonzero right eigenvector $\mathbf{v}$ of $\mathbf{A}$** ($\mathbf{A}\mathbf{v} = \lambda\mathbf{v}$) lying in the null space of $\mathbf{C}$ ($\mathbf{C}\mathbf{v} = \mathbf{0}$). If $\mathbf{C}\mathbf{v}_i = \mathbf{0}$, initializing the system along $\mathbf{x}(0) = \mathbf{v}_i$ yields $\mathbf{y}(t) = \mathbf{C}e^{\lambda_i t}\mathbf{v}_i \equiv \mathbf{0}$ identically for all $t$—making mode $\lambda_i$ completely invisible!

### 12.4.4 Kalman's Principle of Duality between controllability and observability

Notice the remarkable transpose symmetry between $\mathbf{Q}_c$ and $\mathbf{Q}_o$:

$$
\mathbf{Q}_o^T = \begin{bmatrix} \mathbf{C}^T & \mathbf{A}^T\mathbf{C}^T & (\mathbf{A}^T)^2\mathbf{C}^T & \cdots & (\mathbf{A}^T)^{n-1}\mathbf{C}^T \end{bmatrix}
$$

This is **identically** the controllability matrix of the **dual system** $(\mathbf{A}^T, \mathbf{C}^T, \mathbf{B}^T, \mathbf{D}^T)$!

> [!important]
> **Kalman's Principle of Duality:**
> - System $S_1: (\mathbf{A}, \mathbf{B}, \mathbf{C})$ is **completely controllable** $\Longleftrightarrow$ its dual system $S_2: (\mathbf{A}^T, \mathbf{C}^T, \mathbf{B}^T)$ is **completely observable**.
> - System $S_1: (\mathbf{A}, \mathbf{B}, \mathbf{C})$ is **completely observable** $\Longleftrightarrow$ its dual system $S_2: (\mathbf{A}^T, \mathbf{C}^T, \mathbf{B}^T)$ is **completely controllable**.
>
> This single theorem lets us translate *every* controller design formula (such as Ackermann's pole-placement formula in Chapter 13) directly into an observer design formula by transposing $(\mathbf{A}, \mathbf{B}, \mathbf{K}) \leftrightarrow (\mathbf{A}^T, \mathbf{C}^T, \mathbf{L}^T)$!

---

## 12.5 Minimal Realizations and Pole-Zero Cancellation

**Intuition:** Why do pole-zero cancellations happen in transfer functions, and why did Chapter 6 warn us never to cancel an unstable RHP pole with an RHP zero? Kalman's decomposition theorem gives the definitive, crystal-clear answer.

### 12.5.1 Kalman canonical decomposition into four subspaces (controllable/observable quadrants)

Kalman proved that *every* LTI state-space system $(\mathbf{A}, \mathbf{B}, \mathbf{C}, \mathbf{D})$ can be transformed via a similarity transformation $\mathbf{x} = \mathbf{P}\bar{\mathbf{x}}$ into a block-triangular **Kalman Canonical Decomposition** partitioning the state vector into four disjoint subspaces:

$$
\bar{\mathbf{x}} = \begin{bmatrix} \mathbf{x}_{c\bar{o}} \\ \mathbf{x}_{co} \\ \mathbf{x}_{\bar{c}\bar{o}} \\ \mathbf{x}_{\bar{c}o} \end{bmatrix}
\begin{array}{l}
\leftarrow \text{Controllable, Unobservable} \\
\leftarrow \text{Controllable, Observable (Minimal Core)} \\
\leftarrow \text{Uncontrollable, Unobservable} \\
\leftarrow \text{Uncontrollable, Observable}
\end{array}
$$

with block-structured system matrices:

$$
\bar{\mathbf{A}} = \begin{bmatrix}
\mathbf{A}_{c\bar{o}} & \mathbf{A}_{12} & \mathbf{A}_{13} & \mathbf{A}_{14} \\
\mathbf{0} & \mathbf{A}_{co} & \mathbf{0} & \mathbf{A}_{24} \\
\mathbf{0} & \mathbf{0} & \mathbf{A}_{\bar{c}\bar{o}} & \mathbf{A}_{34} \\
\mathbf{0} & \mathbf{0} & \mathbf{0} & \mathbf{A}_{\bar{c}o}
\end{bmatrix}, \qquad
\bar{\mathbf{B}} = \begin{bmatrix} \mathbf{B}_{c\bar{o}} \\ \mathbf{B}_{co} \\ \mathbf{0} \\ \mathbf{0} \end{bmatrix}, \qquad
\bar{\mathbf{C}} = \begin{bmatrix} \mathbf{0} & \mathbf{C}_{co} & \mathbf{0} & \mathbf{C}_{\bar{c}o} \end{bmatrix}
$$

Computing the external transfer function $\mathbf{G}(s) = \bar{\mathbf{C}}(s\mathbf{I} - \bar{\mathbf{A}})^{-1}\bar{\mathbf{B}} + \mathbf{D}$ collapses **all three other subsystems to identically zero**, leaving strictly:

$$
\mathbf{G}(s) = \mathbf{C}_{co}\big(s\mathbf{I} - \mathbf{A}_{co}\big)^{-1}\mathbf{B}_{co} + \mathbf{D}
$$

**Minimal Realization Theorem:** A state-space realization $(\mathbf{A}, \mathbf{B}, \mathbf{C}, \mathbf{D})$ of $\mathbf{G}(s)$ has the **smallest possible state dimension** (called a **minimal realization**, whose dimension is the *McMillan degree* of $\mathbf{G}(s)$) **if and only if it is both completely controllable and completely observable**.

![Figure 12.3](./assets/Figure-12.3.png)
*Figure 12.3: Kalman's canonical four-subspace decomposition showing signal flow from input $\mathbf{u}$ to output $\mathbf{y}$: only the controllable-and-observable core $S_{co}$ forms a complete path from $\mathbf{u}$ to $\mathbf{y}$ and determines $\mathbf{G}(s)$.*

### 12.5.2 Relationship between pole-zero cancellation in $G(s)$ and loss of controllability or observability

Consider a SISO state-space system $(\mathbf{A}, \mathbf{B}, \mathbf{C}, D)$ whose unsimplified transfer function is $G(s) = \frac{N(s)}{\det(s\mathbf{I} - \mathbf{A})}$.

> [!important]
> **Fundamental Cancellation Theorem:** A SISO LTI state-space realization is **both completely controllable and completely observable** if and only if its transfer function $G(s)$ has **NO pole-zero cancellations**!
> - If a pole $s = p_0$ cancels a zero $s = z_0$ in $G(s)$, then the realization has **lost controllability, observability, or both** at the mode $\lambda = p_0$.
> - **Cascade insight:** Suppose you cascade a controller $G_c(s)$ with a plant $G_p(s)$ in series ($u \to G_c \to G_p \to y$):
>   - If a **zero of $G_c(s)$ cancels a pole of $G_p(s)$**, the combined cascade loses **controllability** (the controller blocks that frequency from ever exciting the plant mode).
>   - If a **pole of $G_c(s)$ cancels a zero of $G_p(s)$**, the combined cascade loses **observability** (the plant's transmission zero hides the controller's mode from the output $y$).

### 12.5.3 Stabilizability and detectability for hidden modes

In practical large-scale systems, having an uncontrollable or unobservable mode is **not fatal** as long as that hidden mode dies out naturally on its own! This motivates two weaker, practically sufficient structural properties:

1. **Stabilizability:** A pair $(\mathbf{A}, \mathbf{B})$ is **stabilizable** if **every uncontrollable eigenvalue of $\mathbf{A}$ lies strictly in the open Left-Half Plane** ($\operatorname{Re}(\lambda) < 0$). Equivalently, by the PBH test:
   $$
   \operatorname{rank}\!\big[\,\lambda\mathbf{I} - \mathbf{A} \;\; \mathbf{B}\,\big] = n \qquad \forall\,\lambda \text{ with } \operatorname{Re}(\lambda) \ge 0
   $$
   *Meaning:* Even if we cannot move the uncontrollable modes, they decay exponentially to zero by themselves, while state feedback can stabilize all remaining controllable modes.

2. **Detectability:** A pair $(\mathbf{A}, \mathbf{C})$ is **detectable** if **every unobservable eigenvalue of $\mathbf{A}$ lies strictly in the open Left-Half Plane** ($\operatorname{Re}(\lambda) < 0$). Equivalently, by the PBH test:
   $$
   \operatorname{rank}\!\begin{bmatrix} \lambda\mathbf{I} - \mathbf{A} \\ \mathbf{C} \end{bmatrix} = n \qquad \forall\,\lambda \text{ with } \operatorname{Re}(\lambda) \ge 0
   $$
   *Meaning:* Even though the sensor cannot see the unobservable modes, their estimation error naturally decays to zero, allowing an asymptotically stable observer to exist.

*(By duality, $(\mathbf{A}, \mathbf{B})$ is stabilizable $\iff$ $(\mathbf{A}^T, \mathbf{B}^T)$ is detectable. Now you see why canceling an RHP pole with an RHP zero is catastrophic: it creates an **unstabilizable or undetectable hidden RHP mode** that blows up internally even though the external transfer function looks stable!)*

![Figure 12.4](./assets/Figure-12.4.png)
*Figure 12.4: Complex $s$-plane classification of internal modes showing the exact conditions for complete controllability/observability versus stabilizability (all uncontrollable modes in open LHP) and detectability (all unobservable modes in open LHP).*

```mermaid
flowchart TD
    A["Given State Space System (A, B, C, D)"] --> B["Check Kalman Controllability rank(Qc) and Observability rank(Qo)"]
    B --> C{"Both full rank n?"}
    C -- Yes --> D["Minimal Realization: No pole-zero cancellation; BIBO iff Internally Stable"]
    C -- No --> E["Non-Minimal Realization: Use PBH or Gilbert test to locate hidden modes"]
    E --> F{"All uncontrollable modes in open LHP?"}
    F -- Yes --> G["System is STABILIZABLE"]
    F -- No --> H["UNSTABILIZABLE: No feedback can stabilize hidden RHP mode"]
    E --> I{"All unobservable modes in open LHP?"}
    I -- Yes --> J["System is DETECTABLE"]
    I -- No --> K["UNDETECTABLE: Observer error diverges on hidden RHP mode"]
```

---

## Chapter 12 Summary & Key Formulas

| Concept | Core Formula / Condition | Key Insight |
| :--- | :--- | :--- |
| **Complete State Solution** | $\mathbf{x}(t) = \mathbf{\Phi}(t)\mathbf{x}(0) + \int_0^t \mathbf{\Phi}(t-\tau)\mathbf{B}\mathbf{u}(\tau)\,d\tau$ | Zero-Input Response (ZIR) + Zero-State Response (ZSR). |
| **STM Core Identities** | $\mathbf{\Phi}(0)=\mathbf{I}$, $\dot{\mathbf{\Phi}}=\mathbf{A}\mathbf{\Phi}$, $\mathbf{\Phi}^{-1}(t)=\mathbf{\Phi}(-t)$, $\mathbf{\Phi}(t_1)\mathbf{\Phi}(t_2)=\mathbf{\Phi}(t_1+t_2)$ | $\mathbf{A} = \dot{\mathbf{\Phi}}(0)$; $\det\mathbf{\Phi}(t) = e^{\operatorname{tr}(\mathbf{A})t} > 0$. |
| **Four STM Methods** | $\mathcal{L}^{-1}\{(s\mathbf{I}-\mathbf{A})^{-1}\}$; Cayley-Hamilton $\sum_{k=0}^{n-1}\alpha_k\mathbf{A}^k$; $\mathbf{M}e^{\mathbf{\Lambda}t}\mathbf{M}^{-1}$; Sylvester | Choose Laplace for $2\times 2$/$3\times 3$, Cayley-Hamilton/Modal for symbolic proofs. |
| **Kalman Controllability** | $\operatorname{rank}[\mathbf{B}\;\;\mathbf{A}\mathbf{B}\;\;\cdots\;\;\mathbf{A}^{n-1}\mathbf{B}] = n$ (SISO: $\det\mathbf{Q}_c \ne 0$) | Every state can be steered to any target in finite time. |
| **Kalman Observability** | $\operatorname{rank}[\mathbf{C}^T\;\;\mathbf{A}^T\mathbf{C}^T\;\;\cdots\;\;(\mathbf{A}^T)^{n-1}\mathbf{C}^T]^T = n$ (SISO: $\det\mathbf{Q}_o \ne 0$) | Every initial state $\mathbf{x}(0)$ can be deduced from $\mathbf{y}(t)$ in finite time. |
| **PBH Mode Tests** | Controllable $\iff \operatorname{rank}[\lambda\mathbf{I}-\mathbf{A}\;\;\mathbf{B}]=n$; Observable $\iff \operatorname{rank}[\lambda\mathbf{I}-\mathbf{A};\,\mathbf{C}]=n$ | Pinpoints *which specific eigenvalue* $\lambda$ fails controllability or observability. |
| **Kalman Duality** | $(\mathbf{A},\mathbf{B})$ controllable $\iff$ $(\mathbf{A}^T,\mathbf{B}^T)$ observable | Maps controller theory directly into observer theory via transpose. |
| **Minimal Realization** | Controllable AND Observable $\iff$ No pole-zero cancellation in $G(s)$ | Only $S_{co}$ appears in $G(s)$; RHP cancellation yields unstabilizable/undetectable blow-up. |

---

[[INDEX|← Syllabus]] | [[11-State-Space-Modeling-and-Canonical-Realizations|← Previous]] | [[13-State-Feedback-Design-and-Observers|Next →]] | [[CHEATSHEET|Cheat Sheet]]
