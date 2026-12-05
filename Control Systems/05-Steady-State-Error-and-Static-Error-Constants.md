---
subject: "Control Systems"
topic: 5
status: complete
tags:
  - ec
  - control-systems
---

[[INDEX|← Syllabus]] | [[04-Time-Domain-Analysis-of-Control-Systems|← Previous]] | [[06-Stability-Analysis-and-Routh-Hurwitz-Criterion|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 5. Steady-State Error and Static Error Constants

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Steady-State Error and Static Error Constants))
    Concept and Formulation
      Actuating Error in Unity Feedback
      Final Value Theorem Validity
      Input Degree vs Open-Loop Integrators
    System Type and Static Constants
      Type 0 Type 1 Type 2 Classification
      Position Constant K_p
      Velocity Constant K_v
      Acceleration Constant K_a
      Accuracy vs Stability Trade-Off
    Generalized Error Series
      Dynamic Error Coefficients C_0 C_1 C_2
      Arbitrary Time-Varying Inputs
    Non-Unity Feedback
      Actuating Signal vs True Tracking Error
      Equivalent Unity-Feedback G_eq
      Non-Unit DC Sensor Gain
    Disturbances and Performance Indices
      Disturbance Steady-State Error
      ISE IAE ITAE ITSE Criteria
```

---

## 5.1 Concept and Formulation of Steady-State Error

Imagine an antenna dish commanded to track a satellite gliding smoothly across the sky. Once the initial wobble settles down, does the dish point *dead-on* at the satellite, trail behind by a constant lag angle, or fall farther and farther behind until the signal drops? That persistent long-term discrepancy is the **steady-state error ($e_{ss}$)**—and remarkably, it depends almost entirely on how many pure integrators ($1/s$) sit inside the open-loop forward path!

### 5.1.1 Definition of actuating error $E(s)$ in unity-feedback systems

In a unity negative-feedback system ($H(s) = 1$) with reference input $R(s)$, forward transfer function $G(s)$, and output $C(s)$, the **error signal** is the exact difference between the command and the output:

$$e(t) = r(t) - c(t) \qquad \Longleftrightarrow \qquad E(s) = R(s) - C(s)$$

Since $C(s) = G(s)E(s)$, eliminating $C(s)$ yields the error transfer function:

$$E(s) = \frac{R(s)}{1 + G(s)}$$

The **steady-state error** is defined as the final limiting value of $e(t)$ as $t \to \infty$:

$$e_{ss} \equiv \lim_{t \to \infty} e(t)$$

![Figure 5.1](./assets/Figure-5.1.png)
> *Figure 5.1: Physical meaning of steady-state tracking error $e_{ss}$ for (a) a Type 0 system tracking a step with constant offset $1/(1+K_p)$, (b) a Type 1 system tracking a ramp with constant velocity lag $1/K_v$, and (c) a Type 0 system failing to track a ramp as error grows unboundedly.*

### 5.1.2 Application and strict validity conditions of the Final Value Theorem

Rather than inverting $E(s)$ into $e(t)$ every time, we apply the **Laplace Final Value Theorem (FVT)**:

$$e_{ss} = \lim_{t \to \infty} e(t) = \lim_{s \to 0} s E(s) = \lim_{s \to 0} \frac{s R(s)}{1 + G(s)}$$

> [!warning] Common Pitfall
> **Check Stability FIRST!** The Final Value Theorem is valid **if and only if every pole of $s E(s)$ lies strictly in the open Left-Half Plane** ($\operatorname{Re}(s) < 0$), which requires the **closed-loop system $T(s) = \frac{G(s)}{1 + G(s)}$ to be strictly stable** (no RHP or $j\omega$-axis closed-loop poles). Applying FVT blindly to an unstable or marginally oscillating system yields a finite fake number when the true error actually explodes or oscillates forever!

### 5.1.3 Dependence of steady-state error on input polynomial degree and open-loop integrators

Why does a pure integrator ($1/s$) eliminate steady-state step error? Physically, an integrator produces a **nonzero constant output even when its input error is zero** (its accumulated memory holds the required drive torque or voltage). Without an integrator (Type 0), a finite nonzero error $e_{ss} > 0$ MUST persist forever just to keep pushing the output up against its restoring spring or friction!

---

## 5.2 System Type and Static Error Constants

### 5.2.1 Definition of System Type ($N = 0, 1, 2, \dots$) from open-loop poles at origin

Write any unity-feedback open-loop transfer function $G(s)$ in **Bode time-constant form** by factoring out all poles at the origin ($s = 0$):

$$G(s) = \frac{K (1 + s T_{z1})(1 + s T_{z2})\cdots(1 + s T_{zm})}{s^N (1 + s T_{p1})(1 + s T_{p2})\cdots(1 + s T_{p,n-N})}$$

The non-negative integer **$N$**—the **number of open-loop poles strictly at the origin ($s = 0$)** (i.e., the number of pure integrators in $G(s)$)—is called the **System Type** (Type 0, Type 1, Type 2, ...).

> [!important] Key Fact
> **System Type vs. System Order:** **Order** is the total degree of the characteristic polynomial (total number of poles). **Type** is *only* the number of **open-loop poles at $s = 0$**. A 5th-order system can be Type 0, Type 1, or Type 2!

### 5.2.2 Static position error constant ($K_p$) and step steady-state error

For a step input $r(t) = A\, u(t) \implies R(s) = A/s$:

$$e_{ss,\text{step}} = \lim_{s \to 0} \frac{s (A/s)}{1 + G(s)} = \frac{A}{1 + \lim_{s \to 0} G(s)} = \frac{A}{1 + K_p}$$

where the **static position error constant** is defined as:

$$K_p \equiv \lim_{s \to 0} G(s)$$

* **Type 0 ($N = 0$):** $K_p = K$ (finite) $\implies e_{ss,\text{step}} = \dfrac{A}{1 + K}$ (finite constant offset).
* **Type 1 or higher ($N \ge 1$):** $K_p = \infty \implies e_{ss,\text{step}} = 0$ (perfect step tracking).

### 5.2.3 Static velocity error constant ($K_v$) and ramp steady-state error

For a ramp input $r(t) = A t\, u(t) \implies R(s) = A/s^2$:

$$e_{ss,\text{ramp}} = \lim_{s \to 0} \frac{s (A/s^2)}{1 + G(s)} = \lim_{s \to 0} \frac{A}{s + s G(s)} = \frac{A}{\lim_{s \to 0} s G(s)} = \frac{A}{K_v}$$

where the **static velocity error constant** is defined as:

$$K_v \equiv \lim_{s \to 0} s G(s)$$

* **Type 0 ($N = 0$):** $K_v = 0 \implies e_{ss,\text{ramp}} = \infty$ (error diverges linearly).
* **Type 1 ($N = 1$):** $K_v = K$ (finite) $\implies e_{ss,\text{ramp}} = \dfrac{A}{K}$ (finite constant velocity lag).
* **Type 2 or higher ($N \ge 2$):** $K_v = \infty \implies e_{ss,\text{ramp}} = 0$ (perfect ramp tracking).

### 5.2.4 Static acceleration error constant ($K_a$) and parabolic steady-state error

For a parabolic input $r(t) = \frac{1}{2} A t^2 u(t) \implies R(s) = A/s^3$:

$$e_{ss,\text{parab}} = \lim_{s \to 0} \frac{s (A/s^3)}{1 + G(s)} = \lim_{s \to 0} \frac{A}{s^2 + s^2 G(s)} = \frac{A}{\lim_{s \to 0} s^2 G(s)} = \frac{A}{K_a}$$

where the **static acceleration error constant** is defined as:

$$K_a \equiv \lim_{s \to 0} s^2 G(s)$$

* **Type 0 or Type 1 ($N \le 1$):** $K_a = 0 \implies e_{ss,\text{parab}} = \infty$.
* **Type 2 ($N = 2$):** $K_a = K$ (finite) $\implies e_{ss,\text{parab}} = \dfrac{A}{K}$.
* **Type 3 or higher ($N \ge 3$):** $K_a = \infty \implies e_{ss,\text{parab}} = 0$.

### 5.2.5 Complete steady-state error summary table across system types and test inputs

| System Type ($N$) | $K_p$ | $K_v$ | $K_a$ | Step Input $A\,u(t)$ | Ramp Input $At\,u(t)$ | Parabolic Input $\frac{1}{2}At^2 u(t)$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Type 0** | $K$ | $0$ | $0$ | $\dfrac{A}{1 + K}$ | $\infty$ | $\infty$ |
| **Type 1** | $\infty$ | $K$ | $0$ | $0$ | $\dfrac{A}{K}$ | $\infty$ |
| **Type 2** | $\infty$ | $\infty$ | $K$ | $0$ | $0$ | $\dfrac{A}{K}$ |
| **Type 3** | $\infty$ | $\infty$ | $\infty$ | $0$ | $0$ | $0$ |

![Figure 5.2](./assets/Figure-5.2.png)
> *Figure 5.2: Visual matrix of steady-state tracking accuracy across System Types 0, 1, and 2 for step, ramp, and parabolic commands—highlighting the diagonal band of finite nonzero steady-state errors.*

### 5.2.6 Trade-off between raising system type for accuracy vs. degrading stability

Why not simply cascade three or four integrators ($1/s^3, 1/s^4$) into every controller to drive all steady-state errors to zero? Because **each pure integrator injects a permanent $-90^\circ$ of phase lag** at all frequencies!
* A Type 2 plant already starts at $-180^\circ$ phase lag at $\omega \to 0^+$, sitting right on the knife-edge of instability unless stabilized with lead zeros.
* Type 3 or higher systems start at $-270^\circ$ or worse and are notoriously difficult to stabilize robustly. In practice, engineers rarely exceed **Type 1 or Type 2** (augmented by feedforward if needed).

---

## 5.3 Generalized Error Series and Dynamic Error Coefficients

### 5.3.1 Limitations of static error constants for arbitrary time-varying inputs

Static constants ($K_p, K_v, K_a$) only give a single asymptotic scalar for pure step, ramp, or parabolic inputs; they tell you nothing about *how* $e_{ss}(t)$ evolves when the input is an arbitrary smooth time-varying trajectory $r(t)$ (e.g., a polynomial combination or low-frequency sinusoid), nor do they show the linear/quadratic growth rate when static error says "$\infty$".

### 5.3.2 Taylor expansion of $E(s)/R(s)$ and derivation of dynamic error coefficients ($C_0, C_1, C_2, \dots$)

Define the error transfer function $W_e(s) = \frac{E(s)}{R(s)} = \frac{1}{1 + G(s)}$, which is analytic around $s = 0$ for any stable system. Expanding $W_e(s)$ in a **Maclaurin (Taylor) series around $s = 0$**:

$$W_e(s) = \frac{1}{1 + G(s)} = C_0 + C_1 s + \frac{C_2}{2!} s^2 + \frac{C_3}{3!} s^3 + \cdots$$

where the **dynamic (generalized) error coefficients** are defined as:

$$C_0 = \left. W_e(s) \right|_{s=0}, \qquad C_1 = \left. \frac{d W_e(s)}{ds} \right|_{s=0}, \qquad C_k = \left. \frac{d^k W_e(s)}{ds^k} \right|_{s=0}$$

Note their exact connection to the static error constants:
* **Type 0:** $C_0 = \dfrac{1}{1 + K_p}$ (finite).
* **Type 1:** $C_0 = 0$, $C_1 = \dfrac{1}{K_v}$.
* **Type 2:** $C_0 = 0$, $C_1 = 0$, $\dfrac{C_2}{2!} = \dfrac{1}{K_a} \implies C_2 = \dfrac{2}{K_a}$.

### 5.3.3 Steady-state error expression for general polynomial inputs

Multiplying $W_e(s)$ by $R(s)$ gives $E(s) = C_0 R(s) + C_1 s R(s) + \frac{C_2}{2!} s^2 R(s) + \cdots$. Taking the inverse Laplace transform term-by-term (ignoring transients) yields the **generalized steady-state error time series**:

$$e_{ss}(t) = C_0\, r(t) + C_1\, \dot{r}(t) + \frac{C_2}{2!}\, \ddot{r}(t) + \frac{C_3}{3!}\, \dddot{r}(t) + \cdots$$

This formula immediately yields the exact steady-state error function $e_{ss}(t)$ for *any* arbitrary polynomial command $r(t) = a_0 + a_1 t + \frac{1}{2} a_2 t^2 + \cdots$!

---

## 5.4 Non-Unity Feedback Systems

When the feedback sensor has dynamics or non-unit gain $H(s) \ne 1$, blindly applying $K_p = \lim_{s\to 0} G(s)H(s)$ is one of the most notorious traps in control theory.

![Figure 5.3](./assets/Figure-5.3.png)
> *Figure 5.3: Non-unity feedback system ($H(s) \ne 1$) showing the distinction between actuating signal $E_a(s) = R(s) - H(s)C(s)$ and true tracking error $E(s) = R(s) - C(s)$, alongside its exact unity-feedback equivalent $G_{\text{eq}}(s)$.*

### 5.4.1 Actuating signal $E_a(s) = R(s) - H(s)C(s)$ vs. true tracking error $E(s) = R(s) - C(s)$

In a non-unity feedback loop, $T(s) = \frac{C(s)}{R(s)} = \frac{G(s)}{1 + G(s)H(s)}$:

1. **Actuating Signal:**
   $$E_a(s) = R(s) - H(s)C(s) = \frac{R(s)}{1 + G(s)H(s)}$$
   This is the electrical error voltage leaving the comparator—NOT the physical error between command and output (in fact, $R$ and $C$ may even have different scaling factors if $H(0) \ne 1$).
2. **True Output Tracking Error (when $R$ and $C$ share the same units):**
   $$E(s) = R(s) - C(s) = \bigl[1 - T(s)\bigr] R(s) = \frac{1 + G(s)H(s) - G(s)}{1 + G(s)H(s)}\, R(s)$$

### 5.4.2 Equivalent unity-feedback transformation $G_{\text{eq}}(s)$

To reuse every unity-feedback static error formula ($K_p, K_v, K_a$) cleanly on a non-unity feedback system, add and subtract unity feedback around $T(s)$ to construct the **equivalent open-loop unity-feedback transfer function** $G_{\text{eq}}(s)$ satisfying $T(s) = \frac{G_{\text{eq}}(s)}{1 + G_{\text{eq}}(s)}$:

$$G_{\text{eq}}(s) = \frac{T(s)}{1 - T(s)} = \frac{G(s)}{1 + G(s)\bigl[H(s) - 1\bigr]}$$

Verify immediately: $\frac{E(s)}{R(s)} = 1 - T(s) = \frac{1}{1 + G_{\text{eq}}(s)}$. Thus, the true steady-state tracking error is governed by the **Type and static constants of $G_{\text{eq}}(s)$**—not $G(s)H(s)$!

### 5.4.3 Effect of non-unit DC gain $H(0) \ne 1$ on steady-state offset

Suppose $G(s)$ has an integrator ($G(0) \to \infty$) so the actuating error $e_{a,ss} \to 0$, yet the feedback sensor has constant DC gain $H(0) = K_h \ne 1$. Then:

$$T(0) = \lim_{s \to 0} \frac{G(s)}{1 + G(s)H(s)} = \frac{1}{H(0)} = \frac{1}{K_h} \ne 1$$

Consequently, for a unit step $R(s) = 1/s$, the output settles to $c(\infty) = 1/K_h$, producing a **permanent nonzero tracking error** $e_{ss} = 1 - \frac{1}{K_h}$ even though $G(s)$ is Type 1! Eliminating this offset requires calibrating a reference pre-scaler $K_h$ ahead of the summing junction so the effective feedback DC gain is unity.

```mermaid
flowchart TD
    IN["Find Steady-State Error e_ss"] --> STAB{"Is Closed-Loop System T(s) Strictly Stable?"}
    STAB -- "No" --> INV["FVT Invalid: Error Oscillates or Diverges"]
    STAB -- "Yes" --> UF{"Is Feedback Unity H(s) = 1?"}
    UF -- "Yes" --> TYPE["Inspect Type N of G(s) and Compute K_p, K_v, K_a"]
    UF -- "No" --> GEQ["Compute Equivalent Unity Loop G_eq = G / (1 + G*(H - 1)) or E = (1 - T)*R"]
    GEQ --> FVT["Apply Final Value Theorem: e_ss = lim s->0 of s*E(s)"]
    TYPE --> FVT
```

---

## 5.5 Steady-State Error Due to Disturbances and Performance Indices

### 5.5.1 Disturbance rejection steady-state error as a function of controller gain and integrators ahead of disturbance

Consider a unity-feedback system with controller $G_1(s)$, plant $G_2(s)$, and an external load disturbance $D(s)$ entering between $G_1$ and $G_2$. Setting $R(s) = 0$, the output deviation (and negative error $E_D(s) = -C_D(s)$) caused solely by $D(s)$ is:

$$E_D(s) = -C_D(s) = -\frac{G_2(s)}{1 + G_1(s)G_2(s)}\, D(s)$$

Applying the Final Value Theorem for a constant step load disturbance $D(s) = D_0 / s$:

$$e_{ss,D} = \lim_{s \to 0} \left[-\frac{G_2(s)\, D_0}{1 + G_1(s)G_2(s)}\right] = \lim_{s \to 0} \left[-\frac{D_0}{\dfrac{1}{G_2(s)} + G_1(s)}\right]$$

> [!important] Key Fact
> **Where the Integrator Sits Matters!**
> * If an **integrator ($1/s$) sits in $G_1(s)$ *ahead* of the disturbance** (e.g., a PI controller), then $\lim_{s\to 0} G_1(s) = \infty \implies \mathbf{e_{ss,D} = 0}$ (complete step disturbance rejection!).
> * If the integrator sits only inside the plant $G_2(s)$ *after* the disturbance while $G_1(0) = K_1$ is finite, then $\lim_{s\to 0} 1/G_2(s) = 0$ and $\mathbf{e_{ss,D} = -D_0 / K_1 \ne 0}$!

![Figure 5.4](./assets/Figure-5.4.png)
> *Figure 5.4: Step load-disturbance rejection comparison showing (a) a constant residual droop $-D_0/K_1$ when only the plant contains an integrator after $D(s)$, versus (b) complete zero steady-state disturbance error when an integrator sits in controller $G_1(s)$ ahead of $D(s)$.*

### 5.5.2 Integral performance indices: ISE, IAE, ITAE, and ITSE

Rather than optimizing a single metric like overshoot or settling time independently, optimal controller design minimizes a scalar **integral performance index** $J$ over the entire step-response error trajectory $e(t)$:

| Performance Index | Formula | Physical Weighting Behavior | Optimal Damping Character |
| :--- | :---: | :--- | :--- |
| **ISE** (Integral of Squared Error) | $\displaystyle \int_0^\infty e^2(t)\, dt$ | Penalizes **large initial errors** heavily; insensitive to small persistent tails | Fast initial rise, somewhat oscillatory ($\zeta \approx 0.5$) |
| **IAE** (Integral of Absolute Error) | $\displaystyle \int_0^\infty |e(t)|\, dt$ | Weights all errors uniformly by magnitude | Moderate damping ($\zeta \approx 0.65$) |
| **ITAE** (Integral of Time-weighted Absolute Error) | $\displaystyle \int_0^\infty t\, |e(t)|\, dt$ | Penalizes **long-duration persistent errors** heavily while ignoring unavoidable $t \approx 0$ error | Best overall selectivity; crisp, well-damped settling ($\zeta \approx 0.707$) |
| **ITSE** (Integral of Time-weighted Squared Error) | $\displaystyle \int_0^\infty t\, e^2(t)\, dt$ | Penalizes large *and* lingering errors quadratically | Smooth, fast settling with small overshoot |

---

[[INDEX|← Syllabus]] | [[04-Time-Domain-Analysis-of-Control-Systems|← Previous]] | [[06-Stability-Analysis-and-Routh-Hurwitz-Criterion|Next →]] | [[CHEATSHEET|Cheat Sheet]]
