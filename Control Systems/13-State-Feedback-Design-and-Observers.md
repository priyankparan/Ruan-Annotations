---
subject: "Control Systems"
topic: 13
status: complete
tags:
  - ec
  - control-systems
---

[[INDEX|← Syllabus]] | [[12-State-Space-Analysis-Solution-Controllability-and-Observability|← Previous]] | [[14-Digital-Control-Systems-and-Nonlinear-Control-Fundamentals|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# Chapter 13: State-Feedback Design and Observers

> **Big-Picture Intuition:** Classical control only feeds back the single measured output $y(t)$, leaving us limited to whatever poles we can coax with a 1st- or 2nd-order compensator. **Modern state-space design** asks a far bolder question: *what if we feed back EVERY internal state variable $x_1, x_2, \dots, x_n$ through its own tunable gain $k_1, k_2, \dots, k_n$?* The astonishing answer is that as long as the plant is controllable, we can assign **all $n$ closed-loop poles simultaneously anywhere we wish in the $s$-plane**! And when physical sensors cannot measure every internal state directly, a **Luenberger observer** estimates the missing states in real time—and thanks to the **Separation Principle**, the controller and observer can be designed completely independently without interfering with each other's poles.

```mermaid
mindmap
  root((State Feedback Design and Observers))
    Full State Feedback
      Control Law u equals minus Kx plus r
      Controllability Pole Placement Theorem
      CCF Transformation Method
      Direct Coefficient Matching
      Ackermann Formula
      Reference Tracking Nbar and Integrator
    State Observers
      Need for State Estimation
      Open Loop vs Luenberger Observer
      Error Dynamics Matrix A minus LC
      Observability Pole Placement Theorem
      Duality and Observer Ackermann
      Observer Speed vs Noise Tradeoff
      Reduced Order Observer
    Combined Observer Controller
      Estimated State Feedback
      Composite 2n System Matrix
      Separation Principle Proof
      Equivalent Output Compensator
      LQR Optimal Control Overview
```

---

## 13.1 Full-State Feedback Control and Pole Placement

**Intuition:** Think of a third-order electromechanical system with three closed-loop poles. A scalar proportional controller $u = -k y$ gives you only *one* knob to move *three* poles at once—so improving one pole inevitably drags the others into bad locations. Full-state feedback $u = -k_1 x_1 - k_2 x_2 - k_3 x_3$ gives you **$n$ independent knobs for $n$ poles**, unlocking complete freedom over the closed-loop characteristic polynomial!

### 13.1.1 State-feedback control law $\mathbf{u} = -\mathbf{K}\mathbf{x} + r$ and closed-loop matrix $(\mathbf{A} - \mathbf{B}\mathbf{K})$

Consider a SISO (or MIMO) LTI plant described by:

$$
\dot{\mathbf{x}}(t) = \mathbf{A}\mathbf{x}(t) + \mathbf{B}\mathbf{u}(t), \qquad \mathbf{y}(t) = \mathbf{C}\mathbf{x}(t)
$$

Apply the **linear full-state feedback control law** (for SISO, $\mathbf{K} = [k_1 \;\; k_2 \;\; \dots \;\; k_n]$ is a $1 \times n$ row vector of constant feedback gains, and $r(t)$ is the external reference command; setting $r = 0$ gives the **regulator problem** driving $\mathbf{x}(t) \to \mathbf{0}$):

$$
\mathbf{u}(t) = -\mathbf{K}\mathbf{x}(t) + r(t)
$$

Substitute $\mathbf{u}(t)$ directly into the plant state equation:

$$
\dot{\mathbf{x}}(t) = \mathbf{A}\mathbf{x}(t) + \mathbf{B}\big(-\mathbf{K}\mathbf{x}(t) + r(t)\big) = \big(\mathbf{A} - \mathbf{B}\mathbf{K}\big)\mathbf{x}(t) + \mathbf{B}\,r(t)
$$

Thus the closed-loop system retains the exact same order $n$ and input matrix $\mathbf{B}$, while its **closed-loop state matrix** becomes:

$$
\mathbf{A}_{\text{CL}} = \mathbf{A} - \mathbf{B}\mathbf{K}
$$

and its **closed-loop characteristic polynomial** is:

$$
\Delta_{\text{CL}}(s) = \det\big(s\mathbf{I} - (\mathbf{A} - \mathbf{B}\mathbf{K})\big) = s^n + \alpha_{n-1}s^{n-1} + \dots + \alpha_1 s + \alpha_0
$$

> [!important]
> **Critical Invariant:** Full-state feedback $\mathbf{u} = -\mathbf{K}\mathbf{x} + r$ moves **closed-loop poles** freely, while leaving **finite open-loop zeros unchanged** (for a SISO plant, the numerator of $T(s) = \mathbf{C}(s\mathbf{I} - \mathbf{A} + \mathbf{B}\mathbf{K})^{-1}\mathbf{B}$ is identical to the numerator of $G(s) = \mathbf{C}(s\mathbf{I} - \mathbf{A})^{-1}\mathbf{B}$!).

### 13.1.2 Necessary and sufficient condition for arbitrary pole placement (complete state controllability)

**Pole-Placement Theorem:**
> Given an $n$-th order LTI system $\dot{\mathbf{x}} = \mathbf{A}\mathbf{x} + \mathbf{B}\mathbf{u}$, **all $n$ eigenvalues** of the closed-loop matrix $(\mathbf{A} - \mathbf{B}\mathbf{K})$ can be placed at *arbitrary* desired locations $\mu_1, \mu_2, \dots, \mu_n$ in the complex plane (symmetric with respect to the real axis so $\mathbf{K}$ is real) **if and only if the pair $(\mathbf{A}, \mathbf{B})$ is completely state controllable** ($\operatorname{rank}(\mathbf{Q}_c) = n$).

**Why uncontrollability blocks pole placement (intuitive proof):**
If $(\mathbf{A}, \mathbf{B})$ is uncontrollable, the Kalman decomposition (§12.5.1) transforms $(\mathbf{A}, \mathbf{B})$ into block-triangular form where $\bar{\mathbf{B}} = \begin{bmatrix} \mathbf{B}_c \\ \mathbf{0} \end{bmatrix}$. Forming $\bar{\mathbf{A}} - \bar{\mathbf{B}}\bar{\mathbf{K}}$ yields:

$$
\bar{\mathbf{A}} - \bar{\mathbf{B}}\bar{\mathbf{K}} = \begin{bmatrix} \mathbf{A}_c - \mathbf{B}_c\mathbf{K}_c & \mathbf{A}_{12} - \mathbf{B}_c\mathbf{K}_{\bar{c}} \\ \mathbf{0} & \mathbf{A}_{\bar{c}} \end{bmatrix}
$$

The eigenvalues of the bottom-right uncontrollable block $\mathbf{A}_{\bar{c}}$ are **permanently frozen**—no state feedback matrix $\mathbf{K}$ can budge them by even a millimeter! Conversely, if $(\mathbf{A}, \mathbf{B})$ is merely *stabilizable* (all uncontrollable poles already in open LHP), we can still place all controllable poles freely to achieve closed-loop stability.

For a SISO controllable system, the pole-placement gain vector $\mathbf{K}$ is **unique** for any specified desired characteristic polynomial:

$$
\Delta_{\text{des}}(s) = \prod_{i=1}^{n}(s - \mu_i) = s^n + \alpha_{n-1}s^{n-1} + \dots + \alpha_1 s + \alpha_0
$$

### 13.1.3 Method 1: Transformation to Controllable Canonical Form

**Intuition:** In Controllable Canonical Form $(\mathbf{A}_c, \mathbf{B}_c)$, subtracting $\mathbf{B}_c \mathbf{K}_c$ modifies **strictly the bottom row** of $\mathbf{A}_c$—meaning the required gain vector $\mathbf{K}_c$ can be written down by *pure mental subtraction*!

**Step-by-step derivation:**
1. Verify $\det(\mathbf{Q}_c) \ne 0$ and compute the open-loop characteristic polynomial:
   $$
   \Delta_{\text{OL}}(s) = \det(s\mathbf{I} - \mathbf{A}) = s^n + a_{n-1}s^{n-1} + \dots + a_1 s + a_0
   $$
2. In Controllable Canonical Form ($\mathbf{x} = \mathbf{T}\mathbf{z}$ where $\mathbf{A}_c = \mathbf{T}^{-1}\mathbf{A}\mathbf{T}$ and $\mathbf{B}_c = \mathbf{T}^{-1}\mathbf{B} = [0\;\cdots\;0\;1]^T$), applying $\mathbf{u} = -\mathbf{K}_c\mathbf{z}$ changes the bottom row of $\mathbf{A}_c$ from $[-a_0 \;\cdots\; -a_{n-1}]$ to $[-(a_0 + k_{c1}) \;\cdots\; -(a_{n-1} + k_{cn})]$.
3. Matching this bottom row to the desired characteristic coefficients $[-\alpha_0 \;\cdots\; -\alpha_{n-1}]$ gives **immediately**:
   $$
   \mathbf{K}_c = \begin{bmatrix} \alpha_0 - a_0 & \alpha_1 - a_1 & \cdots & \alpha_{n-1} - a_{n-1} \end{bmatrix}
   $$
4. **How to build the transformation matrix $\mathbf{T}$:** Using the controllability matrix of the original plant $\mathbf{Q}_c$ and the controllability matrix of CCF $\mathbf{Q}_{c,\text{CCF}} = \mathbf{W}^{-1}$ (where $\mathbf{W}$ is the symmetric Hankel/Toeplitz matrix of open-loop coefficients):
   $$
   \mathbf{T} = \mathbf{Q}_c\,\mathbf{W}, \qquad
   \mathbf{W} = \begin{bmatrix}
   a_1 & a_2 & \cdots & a_{n-1} & 1 \\
   a_2 & a_3 & \cdots & 1 & 0 \\
   \vdots & \vdots & \ddots & \vdots & \vdots \\
   a_{n-1} & 1 & \cdots & 0 & 0 \\
   1 & 0 & \cdots & 0 & 0
   \end{bmatrix}
   $$
5. Transform $\mathbf{K}_c$ back to original coordinates ($\mathbf{K}\mathbf{x} = \mathbf{K}_c\mathbf{z} = \mathbf{K}_c\mathbf{T}^{-1}\mathbf{x}$):
   $$
   \mathbf{K} = \mathbf{K}_c\,\mathbf{T}^{-1} = \begin{bmatrix} \alpha_0 - a_0 & \alpha_1 - a_1 & \cdots & \alpha_{n-1} - a_{n-1} \end{bmatrix}\mathbf{T}^{-1}
   $$

### 13.1.4 Method 2: Direct characteristic-polynomial coefficient matching

For low-order systems ($n = 2$ or $n = 3$), direct substitution is often the fastest hand calculation:
1. Write $\mathbf{K} = \begin{bmatrix} k_1 & k_2 & \cdots & k_n \end{bmatrix}$ symbolically.
2. Form the $n \times n$ matrix $(\mathbf{A} - \mathbf{B}\mathbf{K})$ explicitly in terms of $k_1, \dots, k_n$.
3. Expand the determinant $\det(s\mathbf{I} - \mathbf{A} + \mathbf{B}\mathbf{K})$ as a monic polynomial in $s$.
4. Equate coefficients of $s^{n-1}, s^{n-2}, \dots, s^0$ one-by-one against the desired polynomial $\Delta_{\text{des}}(s) = s^n + \alpha_{n-1}s^{n-1} + \dots + \alpha_0$ and solve the resulting $n$ linear equations for $k_1, \dots, k_n$.

### 13.1.5 Method 3: Ackermann's formula derivation and applicability

**Intuition:** Can we compute $\mathbf{K}$ in **one single matrix expression** without ever constructing the CCF transformation $\mathbf{W}$ or expanding symbolic determinants? Yes—Jürgen Ackermann (1972) combined Cayley-Hamilton with the controllability matrix to obtain a single universal closed-form formula.

**Step-by-step derivation:**
Let $\tilde{\mathbf{A}} \triangleq \mathbf{A} - \mathbf{B}\mathbf{K}$ be the closed-loop state matrix, whose characteristic polynomial is the desired polynomial:

$$
\Delta_{\text{des}}(s) = s^n + \alpha_{n-1}s^{n-1} + \dots + \alpha_1 s + \alpha_0
$$

By the **Cayley-Hamilton Theorem** applied to $\tilde{\mathbf{A}}$, $\Delta_{\text{des}}(\tilde{\mathbf{A}}) = \mathbf{0}$. Now expand powers of $\tilde{\mathbf{A}} = \mathbf{A} - \mathbf{B}\mathbf{K}$ recursively:

$$
\begin{aligned}
\tilde{\mathbf{A}}^0 &= \mathbf{I} \\
\tilde{\mathbf{A}}^1 &= \mathbf{A} - \mathbf{B}\mathbf{K} \\
\tilde{\mathbf{A}}^2 &= \mathbf{A}\tilde{\mathbf{A}} - \mathbf{B}\mathbf{K}\tilde{\mathbf{A}} = \mathbf{A}^2 - \mathbf{A}\mathbf{B}\mathbf{K} - \mathbf{B}\mathbf{K}\tilde{\mathbf{A}} \\
&\;\;\vdots \\
\tilde{\mathbf{A}}^k &= \mathbf{A}^k - \mathbf{A}^{k-1}\mathbf{B}\mathbf{K} - \mathbf{A}^{k-2}\mathbf{B}\mathbf{K}\tilde{\mathbf{A}} - \dots - \mathbf{B}\mathbf{K}\tilde{\mathbf{A}}^{k-1}
\end{aligned}
$$

Form the linear combination $\Delta_{\text{des}}(\tilde{\mathbf{A}}) = \sum_{k=0}^{n} \alpha_k \tilde{\mathbf{A}}^k = \mathbf{0}$ (with $\alpha_n = 1$) and separate the pure $\mathbf{A}$ terms from the $\mathbf{B}$ terms:

$$
\mathbf{0} = \Delta_{\text{des}}(\tilde{\mathbf{A}}) = \Delta_{\text{des}}(\mathbf{A}) - \begin{bmatrix} \mathbf{B} & \mathbf{A}\mathbf{B} & \cdots & \mathbf{A}^{n-1}\mathbf{B} \end{bmatrix}
\begin{bmatrix}
\mathbf{K}\big(\alpha_1\mathbf{I} + \alpha_2\tilde{\mathbf{A}} + \dots + \tilde{\mathbf{A}}^{n-1}\big) \\
\mathbf{K}\big(\alpha_2\mathbf{I} + \dots + \tilde{\mathbf{A}}^{n-2}\big) \\
\vdots \\
\mathbf{K}
\end{bmatrix}
$$

Notice that the matrix multiplying the bracketed block vector is identically **Kalman's controllability matrix $\mathbf{Q}_c$**, and the **very last row** of that bracketed block vector is simply $\mathbf{K}$! Pre-multiplying both sides by $\mathbf{Q}_c^{-1}$ isolates that block vector:

$$
\mathbf{Q}_c^{-1}\,\Delta_{\text{des}}(\mathbf{A}) = \begin{bmatrix} \ast \\ \ast \\ \vdots \\ \mathbf{K} \end{bmatrix}
$$

Extracting strictly the bottom ($n$-th) row by pre-multiplying by the row selector $\begin{bmatrix} 0 & 0 & \cdots & 0 & 1 \end{bmatrix}$ yields **Ackermann's Formula**:

$$
\mathbf{K} = \begin{bmatrix} 0 & 0 & \cdots & 0 & 1 \end{bmatrix}\mathbf{Q}_c^{-1}\,\Delta_{\text{des}}(\mathbf{A})
$$

where $\Delta_{\text{des}}(\mathbf{A}) = \mathbf{A}^n + \alpha_{n-1}\mathbf{A}^{n-1} + \dots + \alpha_1\mathbf{A} + \alpha_0\mathbf{I}$.

> [!warning]
> **Applicability Limit:** Ackermann's formula applies **strictly to SISO controllable systems** (since $\mathbf{Q}_c$ must be square $n \times n$ and invertible). For high-order numerical computation ($n > 10$), $\mathbf{Q}_c$ becomes ill-conditioned, so numerical packages (e.g., `place`) use orthogonal Schur-form algorithms (Kautsky-Nichols-Van Dooren) instead, while Ackermann's formula remains the gold standard for analytical derivations and $n \le 4$ hand design.

### 13.1.6 Steady-state reference tracking: input scaling pre-compensator ($N_{\text{bar}}$) and integral state augmentation

Full-state feedback $\mathbf{u} = -\mathbf{K}\mathbf{x} + r$ places all poles nicely in the LHP, yet its closed-loop DC gain is generally **not unity**:

$$
T(0) = \left.\mathbf{C}(s\mathbf{I} - \mathbf{A} + \mathbf{B}\mathbf{K})^{-1}\mathbf{B}\right|_{s=0} = -\mathbf{C}(\mathbf{A} - \mathbf{B}\mathbf{K})^{-1}\mathbf{B} \ne 1
$$

Consequently, a unit step reference $r(t) = u_s(t)$ produces a steady-state tracking error! There are two classical remedies:

1. **Feedforward Input-Scaling Pre-Compensator ($\bar{N}$ or $N_{\text{bar}}$):**
   Scale the reference input via $u(t) = -\mathbf{K}\mathbf{x}(t) + \bar{N}\,r(t)$, selecting $\bar{N}$ to force DC gain $\bar{N}\,T(0) = 1$:
   $$
   \bar{N} = \frac{1}{T(0)} = -\frac{1}{\mathbf{C}(\mathbf{A} - \mathbf{B}\mathbf{K})^{-1}\mathbf{B}}
   $$
   *Trade-off:* Zero added dynamics (keeps order $n$ and poles unchanged), **but** relies on exact knowledge of $(\mathbf{A}, \mathbf{B}, \mathbf{C})$—any plant parameter drift or constant load disturbance $d_0$ reintroduces steady-state error!

2. **Integral State Augmentation (Type 1 Servo System — Robust Tracking):**
   Introduce an extra **integrator state** $x_I(t)$ that integrates the true tracking error $e(t) = r(t) - y(t) = r(t) - \mathbf{C}\mathbf{x}(t)$:
   $$
   \dot{x}_I(t) = r(t) - \mathbf{C}\mathbf{x}(t)
   $$
   and feed back both the plant states and the integrator state via $u(t) = -\mathbf{K}\mathbf{x}(t) + K_I x_I(t) = -\begin{bmatrix} \mathbf{K} & -K_I \end{bmatrix}\begin{bmatrix} \mathbf{x} \\ x_I \end{bmatrix}$. Stacking into an $(n+1)$-order augmented system:
   $$
   \begin{bmatrix} \dot{\mathbf{x}} \\ \dot{x}_I \end{bmatrix} =
   \underbrace{\begin{bmatrix} \mathbf{A} & \mathbf{0} \\ -\mathbf{C} & 0 \end{bmatrix}}_{\mathbf{A}_{\text{aug}}}
   \begin{bmatrix} \mathbf{x} \\ x_I \end{bmatrix} +
   \underbrace{\begin{bmatrix} \mathbf{B} \\ 0 \end{bmatrix}}_{\mathbf{B}_{\text{aug}}} u +
   \begin{bmatrix} \mathbf{0} \\ 1 \end{bmatrix} r
   $$
   Place all $(n+1)$ poles of $(\mathbf{A}_{\text{aug}}, \mathbf{B}_{\text{aug}})$ in the open LHP (controllable iff $(\mathbf{A}, \mathbf{B})$ is controllable and the plant has no transmission zero at $s = 0$, i.e., $\operatorname{rank}\begin{bmatrix} \mathbf{A} & \mathbf{B} \\ -\mathbf{C} & 0 \end{bmatrix} = n + 1$). At steady state, $\dot{x}_I = 0 \implies y_{ss} = r_{ss}$ **robustly**—guaranteeing zero steady-state step error even under plant parameter variations and constant load disturbances!

![Figure 13.1](./assets/Figure-13.1.png)
*Figure 13.1: Steady-state reference tracking under full-state feedback comparing (a) feedforward input scaling pre-compensator $\bar{N}$ (exact-model dependent) versus (b) robust integral-action state augmentation ($\dot{x}_I = r - \mathbf{C}\mathbf{x}$) guaranteeing zero steady-state step error despite disturbances.*

---

## 13.2 State Observers (Estimators)

**Intuition:** Full-state feedback $u = -\mathbf{K}\mathbf{x}$ assumes every single state variable $x_1, \dots, x_n$ is measured by a sensor. In real hardware, sensors are expensive, noisy, heavy, or physically impossible to mount (how do you put a thermometer inside the core of a spinning rotor or measure internal chemical concentration in real time?). A **state observer** acts as a **software virtual sensor**: it runs a real-time mathematical twin of the plant inside the microcontroller, continuously nudging its estimated state $\hat{\mathbf{x}}(t)$ whenever its predicted output $\hat{\mathbf{y}}(t) = \mathbf{C}\hat{\mathbf{x}}(t)$ disagrees with the actual sensor reading $\mathbf{y}(t)$.

### 13.2.1 Practical need for observers when internal states are unmeasurable

In most practical control loops only a small subset of variables is measured ($\mathbf{y} = \mathbf{C}\mathbf{x}$ with $p < n$, e.g., measuring only motor shaft angle $\theta$ without a tachometer for $\omega$ or current sensor for $i_a$). Differentiating noisy sensor signals numerically ($\hat{\omega} = \Delta\theta/\Delta t$) amplifies measurement noise catastrophically. A **dynamic state observer** reconstructs the full vector $\hat{\mathbf{x}}(t) \in \mathbb{R}^n$ smoothly via **integration** rather than raw differentiation.

### 13.2.2 Open-loop estimator limitations vs. closed-loop Luenberger observer

1. **Naive Open-Loop Estimator (Simulator):**
   Run a pure copy of the plant model driven by the known input $\mathbf{u}(t)$:
   $$
   \dot{\hat{\mathbf{x}}} = \mathbf{A}\hat{\mathbf{x}} + \mathbf{B}\mathbf{u}
   $$
   Defining the **estimation error** $\mathbf{e}(t) \triangleq \mathbf{x}(t) - \hat{\mathbf{x}}(t)$ and subtracting gives:
   $$
   \dot{\mathbf{e}}(t) = \dot{\mathbf{x}} - \dot{\hat{\mathbf{x}}} = \mathbf{A}\mathbf{e}(t) \implies \mathbf{e}(t) = e^{\mathbf{A}t}\mathbf{e}(0)
   $$
   **Fatal flaws:** (a) If the plant is unstable or lightly damped, any initial guess mismatch $\mathbf{e}(0) \ne \mathbf{0}$ blows up or lingers forever; (b) you have zero control over how fast $\mathbf{e}(t) \to \mathbf{0}$; (c) any tiny model mismatch or unmeasured disturbance causes $\hat{\mathbf{x}}$ to drift away from $\mathbf{x}$ indefinitely.

2. **Closed-Loop Luenberger Observer (David Luenberger, 1964):**
   Close an internal correction feedback loop inside the estimator using the **output prediction error (innovation)** $\mathbf{y}(t) - \hat{\mathbf{y}}(t) = \mathbf{y}(t) - \mathbf{C}\hat{\mathbf{x}}(t)$ weighted by an $n \times p$ **observer gain matrix $\mathbf{L}$** (also denoted $\mathbf{K}_e$ in Ogata):
   $$
   \dot{\hat{\mathbf{x}}}(t) = \mathbf{A}\hat{\mathbf{x}}(t) + \mathbf{B}\mathbf{u}(t) + \mathbf{L}\big(\mathbf{y}(t) - \mathbf{C}\hat{\mathbf{x}}(t)\big)
   $$

### 13.2.3 Full-order Luenberger observer dynamics and estimation-error matrix $(\mathbf{A} - \mathbf{L}\mathbf{C})$

Rearranging the full-order observer equation groups its internal dynamics cleanly:

$$
\dot{\hat{\mathbf{x}}}(t) = (\mathbf{A} - \mathbf{L}\mathbf{C})\hat{\mathbf{x}}(t) + \mathbf{B}\mathbf{u}(t) + \mathbf{L}\mathbf{y}(t)
$$

**Derivation of estimation-error dynamics:**
Define $\mathbf{e}(t) \triangleq \mathbf{x}(t) - \hat{\mathbf{x}}(t)$ and subtract the observer equation from the plant equation $\dot{\mathbf{x}} = \mathbf{A}\mathbf{x} + \mathbf{B}\mathbf{u}$ (substituting $\mathbf{y} = \mathbf{C}\mathbf{x}$):

$$
\dot{\mathbf{e}}(t) = \dot{\mathbf{x}} - \dot{\hat{\mathbf{x}}} = (\mathbf{A}\mathbf{x} + \mathbf{B}\mathbf{u}) - \Big[\mathbf{A}\hat{\mathbf{x}} + \mathbf{B}\mathbf{u} + \mathbf{L}\mathbf{C}(\mathbf{x} - \hat{\mathbf{x}})\Big] = (\mathbf{A} - \mathbf{L}\mathbf{C})(\mathbf{x} - \hat{\mathbf{x}})
$$

$$
\dot{\mathbf{e}}(t) = \big(\mathbf{A} - \mathbf{L}\mathbf{C}\big)\mathbf{e}(t) \implies \mathbf{e}(t) = e^{(\mathbf{A} - \mathbf{L}\mathbf{C})t}\,\mathbf{e}(0)
$$

Notice that the input $\mathbf{B}\mathbf{u}(t)$ cancels out identically! The estimation error obeys an autonomous homogeneous differential equation governed entirely by the eigenvalues of the **observer error matrix $(\mathbf{A} - \mathbf{L}\mathbf{C})$**. Choosing $\mathbf{L}$ so all eigenvalues of $(\mathbf{A} - \mathbf{L}\mathbf{C})$ lie deep in the open LHP forces $\mathbf{e}(t) \to \mathbf{0}$ exponentially fast from *any* initial mismatch $\mathbf{e}(0)$!

![Figure 13.2](./assets/Figure-13.2.png)
*Figure 13.2: Block diagram of a full-order Luenberger state observer executing a parallel plant model corrected continuously by output residual feedback $\mathbf{L}(\mathbf{y} - \hat{\mathbf{y}})$.*

### 13.2.4 Necessary and sufficient condition for arbitrary observer pole placement (complete observability)

**Observer Pole-Placement Theorem:**
> All $n$ eigenvalues of the observer error matrix $(\mathbf{A} - \mathbf{L}\mathbf{C})$ can be placed at arbitrary desired locations $\nu_1, \nu_2, \dots, \nu_n$ (conjugate-symmetric) **if and only if the pair $(\mathbf{A}, \mathbf{C})$ is completely observable** ($\operatorname{rank}(\mathbf{Q}_o) = n$).

(If $(\mathbf{A}, \mathbf{C})$ is only *detectable*, all unobservable error modes already lie in the open LHP and decay naturally, while all observable error poles can still be assigned arbitrarily.)

### 13.2.5 Observer gain $\mathbf{L}$ design via duality and Ackermann's observer formula

**Step-by-step duality derivation:**
Since any square matrix and its transpose share identical eigenvalues:

$$
\det\big(s\mathbf{I} - (\mathbf{A} - \mathbf{L}\mathbf{C})\big) = \det\big(s\mathbf{I} - (\mathbf{A} - \mathbf{L}\mathbf{C})^T\big) = \det\big(s\mathbf{I} - (\mathbf{A}^T - \mathbf{C}^T\mathbf{L}^T)\big)
$$

Comparing $(\mathbf{A}^T - \mathbf{C}^T\mathbf{L}^T)$ directly with the controller matrix $(\mathbf{A} - \mathbf{B}\mathbf{K})$ establishes exact **Kalman Duality** for design:

| Controller Pole Placement | $\longleftrightarrow$ | Observer Pole Placement (Dual) |
| :---: | :---: | :---: |
| $\mathbf{A}$ | $\longleftrightarrow$ | $\mathbf{A}^T$ |
| $\mathbf{B}$ | $\longleftrightarrow$ | $\mathbf{C}^T$ |
| $\mathbf{K}$ ($1 \times n$) | $\longleftrightarrow$ | $\mathbf{L}^T$ ($1 \times n$) |
| $\mathbf{Q}_c = [\mathbf{B}\;\;\mathbf{A}\mathbf{B}\;\;\cdots\;\;\mathbf{A}^{n-1}\mathbf{B}]$ | $\longleftrightarrow$ | $\mathbf{Q}_o^T = [\mathbf{C}^T\;\;\mathbf{A}^T\mathbf{C}^T\;\;\cdots\;\;(\mathbf{A}^T)^{n-1}\mathbf{C}^T]$ |

Applying Ackermann's controller formula to the dual triplet $(\mathbf{A}^T, \mathbf{C}^T, \mathbf{L}^T)$ with desired observer characteristic polynomial $\Delta_{\text{obs}}(s) = \prod_{i=1}^n (s - \nu_i)$:

$$
\mathbf{L}^T = \begin{bmatrix} 0 & 0 & \cdots & 0 & 1 \end{bmatrix}(\mathbf{Q}_o^T)^{-1}\,\Delta_{\text{obs}}(\mathbf{A}^T)
$$

Taking the transpose of both sides (noting $(\mathbf{X}\mathbf{Y}\mathbf{Z})^T = \mathbf{Z}^T\mathbf{Y}^T\mathbf{X}^T$ and $\big[\Delta_{\text{obs}}(\mathbf{A}^T)\big]^T = \Delta_{\text{obs}}(\mathbf{A})$) yields **Ackermann's Observer Formula**:

$$
\mathbf{L} = \Delta_{\text{obs}}(\mathbf{A})\,\mathbf{Q}_o^{-1}\begin{bmatrix} 0 \\ 0 \\ \vdots \\ 0 \\ 1 \end{bmatrix}
$$

(Alternatively, for $n = 2, 3$, match coefficients of $\det(s\mathbf{I} - \mathbf{A} + \mathbf{L}\mathbf{C}) = \Delta_{\text{obs}}(s)$ directly, or transform to Observable Canonical Form where $\mathbf{L}_o$ is just the column difference of desired and open-loop characteristic coefficients.)

### 13.2.6 Practical guideline for placing observer poles faster than controller poles (noise trade-off)

Where should we place the observer eigenvalues $\nu_1, \dots, \nu_n$ relative to the dominant controller eigenvalues $\mu_1, \dots, \mu_n$?
- **Too slow ($\operatorname{Re}(\nu_i)$ close to $\operatorname{Re}(\mu_i)$):** Estimation error $\mathbf{e}(t)$ lingers during the transient, distorting the state feedback $\mathbf{u} = -\mathbf{K}\hat{\mathbf{x}}$ and degrading the intended step response.
- **Too fast ($|\operatorname{Re}(\nu_i)| \gg |\operatorname{Re}(\mu_i)|$):** Requires huge observer gains $\mathbf{L}$. Because measurement sensor noise $\mathbf{v}(t)$ enters the observer directly through $\mathbf{L}\mathbf{y}(t) = \mathbf{L}(\mathbf{C}\mathbf{x} + \mathbf{v})$, huge $\mathbf{L}$ turns the observer into a high-bandwidth noise amplifier (a disguised differentiator) that injects jitter into $\hat{\mathbf{x}}$ and chatters the actuator!
- **Engineering Sweet Spot:** Place the observer poles **$2\text{ to }6$ times farther into the LHP** than the dominant closed-loop controller poles (typically $3\times\text{–}5\times$ faster, well-damped with $\zeta_{\text{obs}} \approx 0.7\text{–}1.0$). When exact statistical noise covariances are known, the **Kalman Filter** automatically computes the optimal gain $\mathbf{L}$ minimizing mean-squared estimation error!

### 13.2.7 Reduced-order (minimum-order) Luenberger observer concept

**Intuition:** If a sensor already measures $p$ independent states directly without heavy noise (for example, $y = x_1 = \theta$ in a 3-state DC motor), why waste computation estimating $x_1$ all over again? A **reduced-order (minimum-order) Luenberger observer** estimates *only* the $(n - p)$ unmeasured states using a dynamic observer of order **$(n - p)$**!

Partition the state vector (after a coordinate swap if needed so the measured output is $\mathbf{y} = \mathbf{x}_a \in \mathbb{R}^p$ and unmeasured states are $\mathbf{x}_b \in \mathbb{R}^{n-p}$):

$$
\begin{bmatrix} \dot{\mathbf{x}}_a \\ \dot{\mathbf{x}}_b \end{bmatrix} =
\begin{bmatrix} \mathbf{A}_{aa} & \mathbf{A}_{ab} \\ \mathbf{A}_{ba} & \mathbf{A}_{bb} \end{bmatrix}
\begin{bmatrix} \mathbf{x}_a \\ \mathbf{x}_b \end{bmatrix} +
\begin{bmatrix} \mathbf{B}_a \\ \mathbf{B}_b \end{bmatrix}\mathbf{u}
$$

The first block row rearranges to treat $\mathbf{A}_{ab}\mathbf{x}_b = \dot{\mathbf{y}} - \mathbf{A}_{aa}\mathbf{y} - \mathbf{B}_a\mathbf{u}$ as an effective measurement of $\mathbf{x}_b$. Designing an $(n-p)$-order observer with gain $\mathbf{L}_r$ gives error dynamics:

$$
\dot{\mathbf{e}}_b(t) = \big(\mathbf{A}_{bb} - \mathbf{L}_r \mathbf{A}_{ab}\big)\mathbf{e}_b(t)
$$

To avoid differentiating $\mathbf{y}$ numerically inside the implementation, substitute the auxiliary state $\mathbf{w} = \hat{\mathbf{x}}_b - \mathbf{L}_r\mathbf{y}$, yielding a strictly derivative-free $(n - p)$-order realization. *Trade-off:* Lower dynamic order than a full-order observer, but passes sensor noise on $\mathbf{y}$ directly into the controller without low-pass filtering.

---

## 13.3 Combined Observer-Controller and the Separation Principle

**Intuition:** Here is the million-dollar question of modern control theory: *We designed feedback gain $\mathbf{K}$ pretending we had the true state $\mathbf{x}$, and we designed observer gain $\mathbf{L}$ pretending $\mathbf{u}$ was just some known input. When we wire the observer's estimate $\hat{\mathbf{x}}$ straight into the controller ($\mathbf{u} = -\mathbf{K}\hat{\mathbf{x}}$), will the two loops fight each other and shift our carefully placed poles?* **The Separation Principle proves the breathtaking answer is NO!**

```mermaid
flowchart LR
    R["Reference r"] --> SUM1(("+ / -"))
    SUM1 -->|"u = r - K x_hat"| PLANT["Physical Plant: x_dot = Ax + Bu"]
    PLANT -->|"Measured y = Cx"| OBS["Luenberger Observer: x_hat_dot = (A-LC)x_hat + Bu + Ly"]
    SUM1 -->|"Known input u"| OBS
    OBS -->|"Estimated state x_hat"| K["State Feedback Gain K"]
    K -->|"K x_hat"| SUM1
```

### 13.3.1 Feeding estimated states $\hat{\mathbf{x}}$ into the state-feedback law $\mathbf{u} = -\mathbf{K}\hat{\mathbf{x}}$

Replace the unavailable true state $\mathbf{x}$ with the observer's estimate $\hat{\mathbf{x}}$ in the control law (with optional reference term $r$):

$$
\mathbf{u}(t) = -\mathbf{K}\hat{\mathbf{x}}(t) + r(t)
$$

Since $\mathbf{e}(t) = \mathbf{x}(t) - \hat{\mathbf{x}}(t) \implies \hat{\mathbf{x}}(t) = \mathbf{x}(t) - \mathbf{e}(t)$, substituting into the physical plant state equation yields:

$$
\dot{\mathbf{x}}(t) = \mathbf{A}\mathbf{x}(t) + \mathbf{B}\big(-\mathbf{K}(\mathbf{x}(t) - \mathbf{e}(t)) + r(t)\big) = (\mathbf{A} - \mathbf{B}\mathbf{K})\mathbf{x}(t) + \mathbf{B}\mathbf{K}\mathbf{e}(t) + \mathbf{B}\,r(t)
$$

Meanwhile, as derived in §13.2.3, the observer estimation error $\mathbf{e} = \mathbf{x} - \hat{\mathbf{x}}$ still obeys (because the identical $\mathbf{B}\mathbf{u}$ term cancels out completely between plant and observer!):

$$
\dot{\mathbf{e}}(t) = (\mathbf{A} - \mathbf{L}\mathbf{C})\mathbf{e}(t)
$$

### 13.3.2 Composite $2n$-order closed-loop system matrix in $(\mathbf{x}, \mathbf{e})$ coordinates

Stacking the $n$ plant states $\mathbf{x}(t)$ and the $n$ estimation-error states $\mathbf{e}(t)$ into a single $2n$-dimensional composite state vector $\begin{bmatrix} \mathbf{x} \\ \mathbf{e} \end{bmatrix}$ yields an **exact block upper-triangular** $2n \times 2n$ state equation:

$$
\begin{bmatrix} \dot{\mathbf{x}}(t) \\ \dot{\mathbf{e}}(t) \end{bmatrix}
=
\underbrace{\begin{bmatrix} \mathbf{A} - \mathbf{B}\mathbf{K} & \mathbf{B}\mathbf{K} \\ \mathbf{0} & \mathbf{A} - \mathbf{L}\mathbf{C} \end{bmatrix}}_{\mathbf{A}_{\text{comp}}}
\begin{bmatrix} \mathbf{x}(t) \\ \mathbf{e}(t) \end{bmatrix}
+
\begin{bmatrix} \mathbf{B} \\ \mathbf{0} \end{bmatrix} r(t), \qquad
\mathbf{y}(t) = \begin{bmatrix} \mathbf{C} & \mathbf{0} \end{bmatrix}\begin{bmatrix} \mathbf{x}(t) \\ \mathbf{e}(t) \end{bmatrix}
$$

*(Note: Transforming from $(\mathbf{x}, \hat{\mathbf{x}})$ to $(\mathbf{x}, \mathbf{e})$ is simply the nonsingular similarity transformation $\begin{bmatrix} \mathbf{x} \\ \mathbf{e} \end{bmatrix} = \begin{bmatrix} \mathbf{I} & \mathbf{0} \\ \mathbf{I} & -\mathbf{I} \end{bmatrix}\begin{bmatrix} \mathbf{x} \\ \hat{\mathbf{x}} \end{bmatrix}$, which preserves all $2n$ closed-loop eigenvalues identically.)*

### 13.3.3 Proof of the Separation Principle: independent eigenvalues of $(\mathbf{A}-\mathbf{B}\mathbf{K})$ and $(\mathbf{A}-\mathbf{L}\mathbf{C})$

Compute the closed-loop characteristic polynomial of the $2n \times 2n$ composite system matrix $\mathbf{A}_{\text{comp}}$. Because the determinant of any block-triangular matrix equals the **product of the determinants of its diagonal blocks**:

$$
\Delta_{\text{total}}(s) = \det\big(s\mathbf{I}_{2n} - \mathbf{A}_{\text{comp}}\big) = \det\!\begin{bmatrix} s\mathbf{I} - (\mathbf{A} - \mathbf{B}\mathbf{K}) & -\mathbf{B}\mathbf{K} \\ \mathbf{0} & s\mathbf{I} - (\mathbf{A} - \mathbf{L}\mathbf{C}) \end{bmatrix}
$$

$$
\Delta_{\text{total}}(s) = \det\big(s\mathbf{I} - (\mathbf{A} - \mathbf{B}\mathbf{K})\big)\cdot \det\big(s\mathbf{I} - (\mathbf{A} - \mathbf{L}\mathbf{C})\big)
$$

> [!important]
> **The Separation Principle (Certainty Equivalence):**
> 1. The $2n$ closed-loop eigenvalues of the combined observer-controller system are the **exact union** of the $n$ controller eigenvalues of $(\mathbf{A} - \mathbf{B}\mathbf{K})$ and the $n$ observer eigenvalues of $(\mathbf{A} - \mathbf{L}\mathbf{C})$.
> 2. Therefore, the state-feedback gain $\mathbf{K}$ and the observer gain $\mathbf{L}$ can be designed **completely independently** in two separate steps!
> 3. **Zero-Initial-Error Transfer Function Invariance:** Computing the closed-loop reference-to-output transfer function from the block-triangular composite equations (where $\mathbf{e}$ is **uncontrollable** from $r$ because of the $\mathbf{0}$ in $\begin{bmatrix} \mathbf{B} \\ \mathbf{0} \end{bmatrix}$!) shows all $n$ observer poles **cancel out** of $Y(s)/R(s)$:
>    $$
>    \frac{Y(s)}{R(s)} = \mathbf{C}\big(s\mathbf{I} - \mathbf{A} + \mathbf{B}\mathbf{K}\big)^{-1}\mathbf{B}
>    $$
>    The input-output tracking transfer function is **100% identical** to having ideal sensors on every state! (Observer poles only appear in the transient response to initial estimation errors $\mathbf{e}(0) \ne \mathbf{0}$ and plant disturbances/sensor noise.)

### 13.3.4 Equivalent dynamic output-feedback compensator transfer function

What does the combined observer + gain $\mathbf{K}$ look like if you wrap a box around it, with measured plant output $\mathbf{y}(t)$ entering the box and control signal $\mathbf{u}(t) = -\mathbf{K}\hat{\mathbf{x}}(t)$ leaving it?

Substitute $\mathbf{u} = -\mathbf{K}\hat{\mathbf{x}}$ into the observer dynamics $\dot{\hat{\mathbf{x}}} = (\mathbf{A} - \mathbf{L}\mathbf{C})\hat{\mathbf{x}} + \mathbf{B}\mathbf{u} + \mathbf{L}\mathbf{y}$:

$$
\begin{aligned}
\dot{\hat{\mathbf{x}}}(t) &= \big(\mathbf{A} - \mathbf{B}\mathbf{K} - \mathbf{L}\mathbf{C}\big)\hat{\mathbf{x}}(t) + \mathbf{L}\mathbf{y}(t) \\
\mathbf{u}(t) &= -\mathbf{K}\hat{\mathbf{x}}(t)
\end{aligned}
$$

Taking the Laplace transform gives the **exact classical dynamic output-feedback compensator transfer function** $G_c(s) = -\frac{U(s)}{Y(s)}$ (positive sign inside negative-feedback loop):

$$
G_c(s) = \mathbf{K}\big(s\mathbf{I} - \mathbf{A} + \mathbf{B}\mathbf{K} + \mathbf{L}\mathbf{C}\big)^{-1}\mathbf{L}
$$

This remarkable formula unifies Classical Control and Modern Control: an observer-based state-feedback controller is literally an **$n$-th order classical dynamic compensator** whose poles are the eigenvalues of $(\mathbf{A} - \mathbf{B}\mathbf{K} - \mathbf{L}\mathbf{C})$! *(Caution: Even when $(\mathbf{A}-\mathbf{B}\mathbf{K})$ and $(\mathbf{A}-\mathbf{L}\mathbf{C})$ are both stable, the compensator $G_c(s)$ itself can occasionally have an unstable pole—which is still closed-loop stable, though undesirable in practice and checked via stability margins such as Loop Transfer Recovery, LTR.)*

![Figure 13.3](./assets/Figure-13.3.png)
*Figure 13.3: Complete combined observer-controller feedback architecture showing how the Luenberger observer and feedback gain $\mathbf{K}$ collapse into a single $n$-th order classical dynamic compensator $G_c(s) = \mathbf{K}(s\mathbf{I} - \mathbf{A} + \mathbf{B}\mathbf{K} + \mathbf{L}\mathbf{C})^{-1}\mathbf{L}$.*

### 13.3.5 Overview of Linear Quadratic Regulator (LQR) optimal state feedback

**Intuition:** Pole placement asks *you* to hand-pick all $n$ closed-loop pole locations $\mu_1, \dots, \mu_n$. For a 6-state spacecraft or 10-state aircraft, guessing 10 good poles—without demanding impossibly large actuator voltages—is hard! **Optimal Control (LQR)** flips the design question: instead of guessing pole coordinates, you declare what you *care about* mathematically in a **quadratic cost function $J$** balancing **state deviation energy** against **control actuator effort**, and let calculus of variations find the mathematically optimal $\mathbf{K}$ automatically!

For the LTI plant $\dot{\mathbf{x}} = \mathbf{A}\mathbf{x} + \mathbf{B}\mathbf{u}$ (stabilizable and detectable), minimize the infinite-horizon quadratic performance index:

$$
J = \int_{0}^{\infty} \Big(\mathbf{x}^T(t)\,\mathbf{Q}\,\mathbf{x}(t) + \mathbf{u}^T(t)\,\mathbf{R}\,\mathbf{u}(t)\Big)\,dt
$$

where:
- $\mathbf{Q} = \mathbf{Q}^T \succeq \mathbf{0}$ ($n \times n$ positive semi-definite state-weighting matrix): penalizes state errors (larger $\mathbf{Q} \implies$ faster convergence, higher gains).
- $\mathbf{R} = \mathbf{R}^T \succ \mathbf{0}$ ($m \times m$ positive definite control-weighting matrix): penalizes actuator effort (larger $\mathbf{R} \implies$ gentler, cheaper actuation, slower response).

**Optimal LQR Solution (Kalman, 1960):**
The unique minimizing control law is linear full-state feedback $\mathbf{u}^*(t) = -\mathbf{K}^*\mathbf{x}(t)$ with optimal gain:

$$
\mathbf{K}^* = \mathbf{R}^{-1}\mathbf{B}^T\mathbf{P}
$$

where the unique symmetric positive-definite matrix $\mathbf{P} = \mathbf{P}^T \succ \mathbf{0}$ solves the **Continuous-Time Algebraic Riccati Equation (CARE)**:

$$
\mathbf{A}^T\mathbf{P} + \mathbf{P}\mathbf{A} - \mathbf{P}\mathbf{B}\mathbf{R}^{-1}\mathbf{B}^T\mathbf{P} + \mathbf{Q} = \mathbf{0}
$$

**Extraordinary Guaranteed Robustness of Full-State LQR (SISO):**
Every SISO full-state LQR regulator automatically satisfies the Kalman return-difference inequality $|1 + L(j\omega)| \ge 1$ for all $\omega$, guaranteeing:
- **Infinite upward Gain Margin** ($\text{GM} = \infty$) and downward gain-reduction margin of **$0.5$** ($-6\text{ dB}$),
- **At least $60^\circ$ of Phase Margin** ($\text{PM} \ge 60^\circ$)!

*(Note: Combining an LQR controller with a Kalman Filter observer forms an **LQG — Linear Quadratic Gaussian** controller; beware that adding an observer sacrifices LQR's automatic $60^\circ$ PM guarantee unless Loop Transfer Recovery is applied.)*

![Figure 13.4](./assets/Figure-13.4.png)
*Figure 13.4: (a) Complex $s$-plane pole-placement geometry illustrating the Separation Principle with observer poles placed $2\times\text{–}6\times$ deeper in the LHP than dominant controller poles, and (b) LQR Pareto trade-off curve trading faster state convergence ($\mathbf{Q}$) against lower actuator energy ($\mathbf{R}$).*

---

## Chapter 13 Summary & Key Formulas

| Concept | Core Formula | Key Design Condition / Insight |
| :--- | :--- | :--- |
| **Full-State Feedback** | $\mathbf{u} = -\mathbf{K}\mathbf{x} + r \implies \dot{\mathbf{x}} = (\mathbf{A}-\mathbf{B}\mathbf{K})\mathbf{x} + \mathbf{B}r$ | Arbitrary pole placement $\iff (\mathbf{A}, \mathbf{B})$ completely controllable; finite zeros unchanged. |
| **Ackermann Controller Formula** | $\mathbf{K} = [0\;\cdots\;0\;1]\,\mathbf{Q}_c^{-1}\,\Delta_{\text{des}}(\mathbf{A})$ | Direct SISO closed-form gain without CCF transformation. |
| **Reference Tracking** | $\bar{N} = -\big[\mathbf{C}(\mathbf{A}-\mathbf{B}\mathbf{K})^{-1}\mathbf{B}\big]^{-1}$; or augment $\dot{x}_I = r - \mathbf{C}\mathbf{x}$ | $\bar{N}$ needs exact model; integral state gives robust zero steady-state step error. |
| **Full-Order Luenberger Observer** | $\dot{\hat{\mathbf{x}}} = (\mathbf{A}-\mathbf{L}\mathbf{C})\hat{\mathbf{x}} + \mathbf{B}\mathbf{u} + \mathbf{L}\mathbf{y}$; $\;\dot{\mathbf{e}} = (\mathbf{A}-\mathbf{L}\mathbf{C})\mathbf{e}$ | Arbitrary observer poles $\iff (\mathbf{A}, \mathbf{C})$ completely observable; place $2\times\text{–}6\times$ faster than plant poles. |
| **Ackermann Observer Formula** | $\mathbf{L} = \Delta_{\text{obs}}(\mathbf{A})\,\mathbf{Q}_o^{-1}[0\;\cdots\;0\;1]^T$ | Obtained directly via Kalman Duality $(\mathbf{A}, \mathbf{B}, \mathbf{K}) \leftrightarrow (\mathbf{A}^T, \mathbf{C}^T, \mathbf{L}^T)$. |
| **Separation Principle** | $\Delta_{\text{total}}(s) = \det(s\mathbf{I}-\mathbf{A}+\mathbf{B}\mathbf{K})\det(s\mathbf{I}-\mathbf{A}+\mathbf{L}\mathbf{C})$ | Design $\mathbf{K}$ and $\mathbf{L}$ completely independently; observer poles cancel in $Y(s)/R(s)$. |
| **Equivalent Output Compensator** | $G_c(s) = \mathbf{K}(s\mathbf{I} - \mathbf{A} + \mathbf{B}\mathbf{K} + \mathbf{L}\mathbf{C})^{-1}\mathbf{L}$ | Unifies observer-controller with $n$-th order classical dynamic compensation. |
| **LQR Optimal Regulator** | $\mathbf{K}^* = \mathbf{R}^{-1}\mathbf{B}^T\mathbf{P}$, $\;\mathbf{A}^T\mathbf{P}+\mathbf{P}\mathbf{A}-\mathbf{P}\mathbf{B}\mathbf{R}^{-1}\mathbf{B}^T\mathbf{P}+\mathbf{Q}=\mathbf{0}$ | Minimizes $\int_0^\infty(\mathbf{x}^T\mathbf{Q}\mathbf{x}+\mathbf{u}^T\mathbf{R}\mathbf{u})dt$; SISO guarantees $\text{PM} \ge 60^\circ$, $\text{GM} \in [\frac{1}{2}, \infty)$. |

---

[[INDEX|← Syllabus]] | [[12-State-Space-Analysis-Solution-Controllability-and-Observability|← Previous]] | [[14-Digital-Control-Systems-and-Nonlinear-Control-Fundamentals|Next →]] | [[CHEATSHEET|Cheat Sheet]]
