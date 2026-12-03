---
subject: "Network Theory"
topic: 9
status: figures-pending
tags:
  - ec
  - network-theory
---

[[INDEX|← Syllabus]] | [[08-Network-Topology|← Previous]] | [[10-Application-of-Laplace-Transform-in-Network-Analysis|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 9. Transient Analysis

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

```mermaid
mindmap
  root((Transient Analysis))
    Initial and Final Conditions
      Switching Instants t=0- t=0+ t=inf
      Continuity of iL and vC
      Derivative Initial Conditions
      Equivalent Circuits at t=0+ and Steady State
    First-Order Circuits DC
      Series RL Rise and Decay
      Series RC Charging and Discharging
      Time Constant tau
      Natural Forced and Complete Response
      Multiple Switching and Energy
    Second-Order Circuits DC
      Series and Parallel RLC Differential Equations
      Damping Ratio zeta and Natural Frequency wn
      Overdamped Critically Damped Underdamped
      Lossless LC Oscillator
      Rise Time Overshoot Settling Time
    Sinusoidal Transient Response
      RL RC RLC Sinusoidal Excitation
      Transient-Free Switching Angle
    Solution Methods and Singularities
      Classical ODE Method CF and PI
      State-Variable Formulation
      Step Ramp Impulse Responses
      Convolution Integral
```

## 9.1 Initial Conditions

Whenever switches open or close, or excitations change abruptly at $t = 0$, a circuit containing energy-storage elements ($L$ and $C$) cannot transition instantaneously to its new steady state. Instead, it undergoes a **transient response** as stored magnetic and electric energies redistribute toward a new equilibrium.

### 9.1.1 Behavior of R, L, C at t = 0

Let $t = 0^-$ denote the instant immediately **before** switching, $t = 0^+$ denote the instant immediately **after** switching, and $t = \infty$ denote the final **DC steady state** (assuming all transients decay to zero):

1. **Resistor ($R$):** Obeys $v_R(t) = R\, i_R(t)$ instantaneously at every instant—a resistor has no memory and can undergo abrupt jumps in voltage and current at $t = 0$.
2. **Inductor ($L$):** Obeys $v_L(t) = L\frac{di_L}{dt}$. For finite terminal voltage $v_L(t)$, current cannot jump instantaneously ($i_L(0^+) = i_L(0^-)$).
3. **Capacitor ($C$):** Obeys $i_C(t) = C\frac{dv_C}{dt}$. For finite terminal current $i_C(t)$, voltage cannot jump instantaneously ($v_C(0^+) = v_C(0^-)$).

### 9.1.2 Switching and continuity of inductor current and capacitor voltage

* **Continuity of Inductor Current (Flux Linkage Conservation):** Integrating $v_L(t) = L\frac{di_L}{dt}$ across the switching interval $[0^-, 0^+]$:
  $$i_L(0^+) - i_L(0^-) = \frac{1}{L}\int_{0^-}^{0^+} v_L(\tau)\, d\tau$$
  As long as $v_L(t)$ contains **no Dirac voltage impulse** at $t = 0$, the integral over zero width vanishes, proving:
  $$i_L(0^+) = i_L(0^-)$$
  *(Exception: If switching forces two inductors with unequal initial currents in series without a parallel path, an impulsive voltage develops and total flux linkage $L_1 i_1 + L_2 i_2$ is conserved instead.)*

* **Continuity of Capacitor Voltage (Charge Conservation):** Integrating $i_C(t) = C\frac{dv_C}{dt}$ across $[0^-, 0^+]$:
  $$v_C(0^+) - v_C(0^-) = \frac{1}{C}\int_{0^-}^{0^+} i_C(\tau)\, d\tau$$
  As long as $i_C(t)$ contains **no Dirac current impulse** at $t = 0$, the integral vanishes, proving:
  $$v_C(0^+) = v_C(0^-)$$
  *(Exception: If switching connects two capacitors with unequal initial voltages directly in parallel with zero series resistance, a current impulse redistributes charge while conserving total charge $C_1 v_1 + C_2 v_2$.)*

### 9.1.3 Initial conditions of derivatives

To solve second-order (or higher-order) differential equations, initial values of first and second derivatives at $t = 0^+$ are determined directly from element $v\text{-}i$ laws applied to the $t = 0^+$ equivalent circuit:

$$\left.\frac{di_L}{dt}\right|_{t=0^+} = \frac{v_L(0^+)}{L}, \qquad \left.\frac{dv_C}{dt}\right|_{t=0^+} = \frac{i_C(0^+)}{C}$$

### 9.1.4 Equivalent circuits at t = 0+ and t = infinity

| Circuit Element | Condition at $t = 0^-$ (Prior DC Steady State) | Equivalent Model at $t = 0^+$ (Instant After Switching) | Condition at $t = \infty$ (Final DC Steady State) |
| :--- | :--- | :--- | :--- |
| **Resistor ($R$)** | Resistor $R$ | Resistor $R$ | Resistor $R$ |
| **Unenergized Inductor ($i_L(0^-) = 0$)** | **Short circuit** ($v_L = 0$) | **Open circuit** ($i_L(0^+) = 0$) | **Short circuit** ($v_L(\infty) = 0$) |
| **Energized Inductor ($i_L(0^-) = I_0$)** | **Short circuit** carrying $I_0$ | **Ideal current source** of value $I_0$ | **Short circuit** ($v_L(\infty) = 0$) |
| **Unenergized Capacitor ($v_C(0^-) = 0$)** | **Open circuit** ($i_C = 0$) | **Short circuit** ($v_C(0^+) = 0$) | **Open circuit** ($i_C(\infty) = 0$) |
| **Energized Capacitor ($v_C(0^-) = V_0$)** | **Open circuit** holding $V_0$ | **Ideal voltage source** of value $V_0$ | **Open circuit** ($i_C(\infty) = 0$) |

> [!tip] Tip
> **Three-Step Initial-Condition Procedure:**
> 1. Draw the $t = 0^-$ circuit (replacing $L \to \text{short}$, $C \to \text{open}$ if previously in DC steady state) and solve for $i_L(0^-)$ and $v_C(0^-)$.
> 2. Draw the $t = 0^+$ circuit with post-switch positions, replacing every inductor by a current source $i_L(0^+)$ and every capacitor by a voltage source $v_C(0^+)$, then solve algebraically for $v_L(0^+)$, $i_C(0^+)$, and all derivatives $\frac{di_L}{dt}(0^+),\ \frac{dv_C}{dt}(0^+)$.
> 3. Draw the $t = \infty$ circuit (replacing $L \to \text{short}$, $C \to \text{open}$) to find final steady-state values $x(\infty)$.

---


![Figure 9.5](./assets/Figure-9.5.png)
> *Figure 9.5: Initial ($t = 0^+$) and steady-state ($t \\to \\infty$) equivalent models of inductors and capacitors showing short/open replacements and initial-condition sources $i_L(0^-), v_C(0^-)$.*

## 9.2 Transient Response of First-Order Circuits (DC)

A **first-order circuit** contains only **one independent energy-storage element** (either a single equivalent inductor $L_{\text{eq}}$ or a single equivalent capacitor $C_{\text{eq}}$) connected to a resistive network (reducible to a Thévenin equivalent $V_{\text{Th}}, R_{\text{Th}}$), governed by a first-order linear ordinary differential equation.

### 9.2.1 R-L series circuit: rise and decay of current

1. **Current Rise (Charging — Step Voltage $V_s u(t)$ Applied at $t = 0$ with $i_L(0^-) = 0$):**
   Applying KVL around the series $R\text{-}L$ loop for $t > 0$:
   $$L\frac{di(t)}{dt} + R\, i(t) = V_s \qquad \Longrightarrow \qquad \frac{di}{dt} + \frac{R}{L} i = \frac{V_s}{L}$$
   Separating variables $\frac{di}{i - V_s/R} = -\frac{R}{L}\, dt$ and integrating from $i(0^+) = 0$ to $i(t)$:
   $$\ln\left(\frac{i(t) - V_s/R}{-V_s/R}\right) = -\frac{R}{L} t \qquad \Longrightarrow \qquad i(t) = \frac{V_s}{R}\left(1 - e^{-t/\tau}\right), \qquad \tau = \frac{L}{R}$$
   Meanwhile, the inductor voltage decays exponentially from $V_s$ down to zero:
   $$v_L(t) = L\frac{di}{dt} = V_s\, e^{-t/\tau}$$

2. **Current Decay (Source-Free Discharging — Initial Current $i_L(0^-) = I_0$ into Resistor $R$):**
   Solving $L\frac{di}{dt} + R\, i = 0$ subject to $i(0^+) = I_0$:
   $$i(t) = I_0\, e^{-t/\tau}, \qquad v_L(t) = -I_0 R\, e^{-t/\tau}, \qquad \tau = \frac{L}{R}$$

### 9.2.2 R-C series circuit: charging and discharging

1. **Capacitor Charging (Step Voltage $V_s u(t)$ Applied at $t = 0$ with $v_C(0^-) = 0$):**
   Applying KVL around the series $R\text{-}C$ loop ($v_R + v_C = R C\frac{dv_C}{dt} + v_C = V_s$) and integrating from $v_C(0^+) = 0$:
   $$v_C(t) = V_s\left(1 - e^{-t/\tau}\right), \qquad i(t) = C\frac{dv_C}{dt} = \frac{V_s}{R}\, e^{-t/\tau}, \qquad \tau = R C$$

2. **Capacitor Discharging (Source-Free — Initial Voltage $v_C(0^-) = V_0$ into Resistor $R$):**
   Solving $R C\frac{dv_C}{dt} + v_C = 0$ subject to $v_C(0^+) = V_0$:
   $$v_C(t) = V_0\, e^{-t/\tau}, \qquad i(t) = -\frac{V_0}{R}\, e^{-t/\tau}, \qquad \tau = R C$$

### 9.2.3 Time constant

The **time constant** $\tau$ (measured in **seconds, $\text{s}$**) characterizes the exponential decay speed of any first-order network:

$$\tau_{RL} = \frac{L_{\text{eq}}}{R_{\text{Th}}}, \qquad \tau_{RC} = R_{\text{Th}}\, C_{\text{eq}}$$

where $R_{\text{Th}}$ is the Thévenin equivalent resistance seen looking into the terminals of the storage element with all independent sources deactivated:
* **Initial Slope Property:** A tangent drawn to the exponential curve at $t = 0^+$ intersects the final steady-state value at $t = \tau$.
* **Decay Milestones:** At $t = 1\tau$, the transient reaches $63.2\%$ of its final change ($36.8\%$ remaining); at $t = 2\tau$, $86.5\%$; at $t = 3\tau$, $95.0\%$; at $t = 4\tau$, $98.2\%$; and at $t = 5\tau$, **$99.3\%$** (practically settled in steady state).

![Figure 9.1](./assets/Figure-9.1.png)
> *Figure 9.1: First-order exponential transient waveforms showing (a) charging response $1 - e^{-t/\tau}$ with initial tangent intersecting steady state at $t = \tau$, and (b) source-free decay response $e^{-t/\tau}$ highlighting values at $1\tau, 2\tau, 3\tau, 4\tau,$ and $5\tau$.*

### 9.2.4 Natural (source-free) response

The **natural response** $x_n(t) = K\, e^{-t/\tau}$ is the homogeneous solution of the differential equation when all external independent sources are set to zero, governed solely by the circuit's internal energy storage and dissipation ($R, L, C$).

### 9.2.5 Forced response and complete response

The **forced response** $x_f(t)$ is the particular solution sustained by external independent excitations after all natural transients die out ($x_f = x(\infty)$ for DC sources). By linearity, the **complete response** is the sum of natural and forced parts:

$$x(t) = x_n(t) + x_f(t) = K\, e^{-t/\tau} + x(\infty)$$

Evaluating at $t = 0^+$ gives $x(0^+) = K + x(\infty) \implies K = x(0^+) - x(\infty)$, yielding the **universal first-order step-response shortcut formula** (valid for *any* voltage or current $x(t)$ in *any* single-time-constant DC-switched circuit!):

$$x(t) = x(\infty) + \big[x(0^+) - x(\infty)\big] e^{-t/\tau}, \qquad t \ge 0^+$$

### 9.2.6 Steady-state and transient components

* **Transient Component:** $\big[x(0^+) - x(\infty)\big] e^{-t/\tau}$ — decays to zero as $t \to \infty$.
* **Steady-State Component:** $x(\infty)$ — persists permanently after transients vanish.

### 9.2.7 First-order circuits with multiple switching

When switches operate sequentially at $t = t_0, t_1, t_2, \dots$:
1. Analyze each time interval $[t_k, t_{k+1})$ independently as a separate first-order problem using the shifted time variable $(t - t_k)$ and the circuit topology/time constant $\tau_k$ valid during that interval.
2. Enforce continuity of inductor current $i_L(t_k^+) = i_L(t_k^-)$ and capacitor voltage $v_C(t_k^+) = v_C(t_k^-)$ at every switching boundary $t_k$.


![Figure 9.8](./assets/Figure-9.8.png)
> *Figure 9.8: Multi-stage switched $RL$/$RC$ circuit switching at $t = 0$ and $t = T_1$ alongside its continuous piecewise exponential response.*

### 9.2.8 Energy considerations

During charging of an unenergized capacitor $C$ from a constant DC voltage source $V_s$ through a series resistor $R$:
* Final stored energy on the capacitor is $W_C = \frac{1}{2} C V_s^2$.
* Total energy delivered by the DC voltage source is $W_{\text{source}} = \int_0^\infty V_s i(t)\, dt = V_s Q_{\text{total}} = C V_s^2$.
* Energy dissipated as heat in resistor $R$ is $W_R = \int_0^\infty i^2(t) R\, dt = \frac{1}{2} C V_s^2$.

> [!important] Key Fact
> **The 50% Capacitive Charging Efficiency Law:** Charging a capacitor from a constant DC voltage source through *any* finite series resistor $R > 0$ always dissipates **exactly half ($50\%$)** of the source energy as heat in $R$ and stores the remaining **$50\%$** in $C$, **completely independent of the resistance value $R$**! (This fundamental $C V_{DD}^2$ energy law governs dynamic switching power dissipation in CMOS digital logic gates.)

---

## 9.3 Transient Response of Second-Order Circuits (DC)

A **second-order circuit** contains **two independent energy-storage elements** (e.g., an inductor $L$ and a capacitor $C$) and is governed by a second-order linear differential equation.

### 9.3.1 Series R-L-C circuit: differential equation

Consider a series $R\text{-}L\text{-}C$ circuit excited by a DC step voltage $V_s$ for $t > 0$. Applying KVL ($v_R + v_L + v_C = V_s$) and substituting $i(t) = C\frac{dv_C}{dt}$ gives:

$$L C\frac{d^2 v_C}{dt^2} + R C\frac{dv_C}{dt} + v_C = V_s \qquad \Longrightarrow \qquad \frac{d^2 v_C}{dt^2} + \frac{R}{L}\frac{dv_C}{dt} + \frac{1}{LC} v_C = \frac{V_s}{LC}$$

Comparing with the canonical second-order differential equation $\frac{d^2 x}{dt^2} + 2\alpha\frac{dx}{dt} + \omega_0^2 x = \omega_0^2 x(\infty)$ defines the **Neper (damping) frequency** $\alpha$ and **undamped natural resonant frequency** $\omega_0$:

$$\alpha_{\text{series}} = \frac{R}{2L} \quad (\text{Np/s}), \qquad \omega_0 = \frac{1}{\sqrt{LC}} \quad (\text{rad/s})$$

Its characteristic quadratic equation is $s^2 + 2\alpha s + \omega_0^2 = 0$, having two roots (natural frequencies):

$$s_{1,2} = -\alpha \pm \sqrt{\alpha^2 - \omega_0^2}$$

Depending on the relative magnitude of $\alpha$ and $\omega_0$ (equivalently, the **damping ratio** $\zeta = \alpha / \omega_0$), three distinct transient behaviors occur:

### 9.3.2 Overdamped response

* **Condition:** $\alpha > \omega_0 \iff \zeta > 1$ (for series $R\text{-}L\text{-}C$, $R > 2\sqrt{L/C}$).
* **Characteristic Roots:** Two distinct, negative real roots $s_1, s_2 = -\alpha \pm \sqrt{\alpha^2 - \omega_0^2} < 0$.
* **Complete Response:** Sum of two decaying exponentials with sluggish, non-oscillatory approach to steady state:
  $$x(t) = x(\infty) + A_1\, e^{s_1 t} + A_2\, e^{s_2 t}$$

### 9.3.3 Critically damped response

* **Condition:** $\alpha = \omega_0 \iff \zeta = 1$ (for series $R\text{-}L\text{-}C$, $R = 2\sqrt{L/C}$).
* **Characteristic Roots:** Two repeated, negative real roots $s_1 = s_2 = -\alpha = -\omega_0$.
* **Complete Response:** Fastest possible approach to final steady state **without any overshoot or oscillation**:
  $$x(t) = x(\infty) + (A_1 + A_2 t)\, e^{-\alpha t}$$

### 9.3.4 Underdamped response

* **Condition:** $\alpha < \omega_0 \iff 0 < \zeta < 1$ (for series $R\text{-}L\text{-}C$, $R < 2\sqrt{L/C}$).
* **Characteristic Roots:** Complex-conjugate pair in the left-half $s$-plane:
  $$s_{1,2} = -\alpha \pm j\omega_d, \qquad \omega_d = \sqrt{\omega_0^2 - \alpha^2} = \omega_0 \sqrt{1 - \zeta^2}$$
  where $\omega_d$ is the **damped natural frequency**.
* **Complete Response:** Exponentially damped sinusoid oscillating at frequency $\omega_d$ inside an envelope $e^{-\alpha t}$:
  $$x(t) = x(\infty) + e^{-\alpha t}\big(B_1 \cos\omega_d t + B_2 \sin\omega_d t\big) = x(\infty) + A\, e^{-\alpha t}\cos(\omega_d t + \phi)$$

![Figure 9.2](./assets/Figure-9.2.png)
> *Figure 9.2: Step response $v_C(t)/V_s$ of a second-order $R\text{-}L\text{-}C$ circuit comparing overdamped ($\zeta > 1$), critically damped ($\zeta = 1$), underdamped ($0 < \zeta < 1$, showing peak overshoot $M_p$, peak time $t_p$, and settling envelope $e^{-\zeta\omega_n t}$), and undamped lossless ($\zeta = 0$) regimes.*

### 9.3.5 Damping ratio, natural frequency, and damped frequency

* **Undamped Natural Frequency ($\omega_n$ or $\omega_0$):** $\omega_n = \frac{1}{\sqrt{LC}}$ ($\text{rad/s}$).
* **Damping Ratio ($\zeta$):** Dimensionless ratio $\zeta = \frac{\alpha}{\omega_n}$:
  $$\zeta_{\text{series}} = \frac{R}{2}\sqrt{\frac{C}{L}} = \frac{1}{2 Q_s}, \qquad \zeta_{\text{parallel}} = \frac{1}{2R}\sqrt{\frac{L}{C}} = \frac{1}{2 Q_p}$$
* **Damped Frequency ($\omega_d$):** $\omega_d = \omega_n \sqrt{1 - \zeta^2}$ ($\text{rad/s}$).

### 9.3.6 Parallel R-L-C circuit

For a source-free or step-current-excited parallel $R\text{-}L\text{-}C$ circuit, KCL ($i_R + i_L + i_C = I_s$) with $v = L\frac{di_L}{dt}$ yields:

$$\frac{d^2 i_L}{dt^2} + \frac{1}{RC}\frac{di_L}{dt} + \frac{1}{LC} i_L = \frac{I_s}{LC}$$

By exact duality with the series $R\text{-}L\text{-}C$ circuit ($R \leftrightarrow G = 1/R,\ L \leftrightarrow C$), the damping factor is:

$$\alpha_{\text{parallel}} = \frac{1}{2 R C}, \qquad \omega_0 = \frac{1}{\sqrt{LC}}$$

*(Note the opposite dependence on $R$: increasing $R$ **increases** damping in a series $R\text{-}L\text{-}C$ circuit, whereas increasing $R$ **decreases** damping in a parallel $R\text{-}L\text{-}C$ circuit!)*


![Figure 9.6](./assets/Figure-9.6.png)
> *Figure 9.6: Parallel $R\\text{-}L\\text{-}C$ second-order transient circuit compared with its dual series $R\\text{-}L\\text{-}C$ circuit, highlighting characteristic root damping $\\alpha = 1/(2RC)$.*

### 9.3.7 Undamped (lossless) L-C circuit

When $R = 0$ in series (or $R = \infty$ in parallel), $\alpha = 0$ and $\zeta = 0$, placing both poles directly on the imaginary axis ($s_{1,2} = \pm j\omega_0$). Energy oscillates endlessly back and forth between the magnetic field of $L$ and electric field of $C$ without decay:

$$v_C(t) = V_s(1 - \cos\omega_0 t) \quad (\text{step response}), \qquad i(t) = I_0 \cos(\omega_0 t + \phi) \quad (\text{source-free})$$


![Figure 9.7](./assets/Figure-9.7.png)
> *Figure 9.7: Undamped (lossless) $L\\text{-}C$ tank circuit exhibiting sustained sinusoidal oscillation where $v_C(t)$ and $i_L(t)$ exchange energy $90^\\circ$ out of phase.*

### 9.3.8 Settling time, rise time, and overshoot

For an underdamped second-order step response ($0 < \zeta < 1$, initially relaxed):
1. **Peak Time ($t_p$):** Time to reach the first maximum overshoot peak:
   $$t_p = \frac{\pi}{\omega_d} = \frac{\pi}{\omega_n \sqrt{1 - \zeta^2}}$$
2. **Maximum Percentage Overshoot ($\%OS$):** Depends **solely** on the damping ratio $\zeta$:
   $$\%OS = \frac{y_{\text{peak}} - y(\infty)}{y(\infty)} \times 100\% = \exp\left(-\frac{\pi \zeta}{\sqrt{1 - \zeta^2}}\right) \times 100\%$$
3. **Settling Time ($t_s$):** Time required for the oscillatory envelope $e^{-\zeta\omega_n t}$ to enter and remain within $\pm 2\%$ (or $\pm 5\%$) of $y(\infty)$:
   $$t_s \approx \frac{4}{\alpha} = \frac{4}{\zeta \omega_n} \quad (2\%\text{ criterion}), \qquad t_s \approx \frac{3}{\alpha} = \frac{3}{\zeta \omega_n} \quad (5\%\text{ criterion})$$
4. **Rise Time ($t_r$):** Time required for the step response to rise from $10\%$ to $90\%$ of its final value ($t_r \approx \frac{1.8}{\omega_n}$ for $\zeta \approx 0.5\text{–}0.7$).

---


![Figure 9.11](./assets/Figure-9.11.png)
> *Figure 9.11: Underdamped second-order step response annotated with delay time $t_d$, rise time $t_r$, peak time $t_p$, maximum overshoot $\\%M_p$, and settling time $t_s$.*

## 9.4 Sinusoidal Response

When a sinusoidal source $v_s(t) = V_m \sin(\omega t + \psi)$ is switched onto an $R\text{-}L$, $R\text{-}C$, or $R\text{-}L\text{-}C$ circuit at $t = 0$, the complete response consists of a **natural transient component** plus the **AC sinusoidal steady-state forced component**.

### 9.4.1 Sinusoidal response of R-L circuit

**Derivation of Sinusoidal Switching Response in Series $R\text{-}L$:**
Consider $v_s(t) = V_m \sin(\omega t + \psi)$ switched at $t = 0$ onto an initially unenergized series $R\text{-}L$ circuit ($i(0^-) = 0$). Solving $L\frac{di}{dt} + R\, i = V_m \sin(\omega t + \psi)$:
* **Forced (AC Steady-State) Component:** $i_f(t) = \frac{V_m}{\sqrt{R^2 + \omega^2 L^2}}\sin(\omega t + \psi - \theta)$, where $\theta = \arctan\left(\frac{\omega L}{R}\right)$.
* **Natural Component:** $i_n(t) = K\, e^{-(R/L)t}$.
* Applying the initial condition $i(0^+) = i_n(0^+) + i_f(0^+) = 0$ determines $K = -\frac{V_m}{\sqrt{R^2 + \omega^2 L^2}}\sin(\psi - \theta)$, yielding the complete current:
  $$i(t) = \frac{V_m}{\sqrt{R^2 + \omega^2 L^2}}\left[\sin(\omega t + \psi - \theta) - \sin(\psi - \theta)\, e^{-(R/L)t}\right]$$

### 9.4.2 Sinusoidal response of R-C circuit

Similarly, switching $v_s(t) = V_m \sin(\omega t + \psi)$ onto an unenergized series $R\text{-}C$ circuit ($v_C(0^-) = 0$) with $\phi = \arctan\left(\frac{1}{\omega R C}\right)$ gives:

$$i(t) = \frac{V_m}{\sqrt{R^2 + 1/(\omega C)^2}}\left[\sin(\omega t + \psi + \phi) - \sin(\psi + \phi)\, e^{-t/(RC)}\right]$$

### 9.4.3 Sinusoidal response of R-L-C circuit

In a series $R\text{-}L\text{-}C$ circuit driven by $V_m \sin(\omega t + \psi)$, the complete current is the sum of the AC steady-state phasor solution $I_m \sin(\omega t + \psi - \theta_Z)$ plus the second-order natural transient (overdamped, critically damped, or underdamped) whose constants are matched to $i(0^+)$ and $\frac{di}{dt}(0^+)$.

### 9.4.4 Effect of switching angle on transient

Inspecting the series $R\text{-}L$ sinusoidal current $i(t) = I_m \sin(\omega t + \psi - \theta) - I_m \sin(\psi - \theta)\, e^{-(R/L)t}$ reveals two extreme switching cases:

1. **Transient-Free Switching Condition ($\psi = \theta$ or $\psi = \theta + \pi$):** If the switch closes at the exact phase angle $\psi = \theta = \arctan(\omega L / R)$ where the steady-state sinusoidal current naturally passes through zero ($i_f(0) = 0$), the exponential transient coefficient $\sin(\psi - \theta)$ **vanishes identically**! The circuit jumps directly into pure sinusoidal steady state with **zero transient**.
2. **Worst-Case Current Doubling / DC Offset ($\psi - \theta = \pm \pi / 2$):** If the switch closes at a voltage zero-crossing ($\psi = 0$) in a highly inductive power line ($\theta \approx 90^\circ$), $\sin(\psi - \theta) = -1$, producing a massive asymmetrical DC-offset transient whose first peak approaches **$2 I_m$ (current doubling / transformer inrush)**!

![Figure 9.3](./assets/Figure-9.3.png)
> *Figure 9.3: Effect of switching phase angle $\psi$ in an inductive $R\text{-}L$ AC circuit showing (a) transient-free immediate steady-state response when $\psi = \theta$, and (b) worst-case asymmetrical DC offset reaching nearly $2 I_m$ peak current when $\psi - \theta = -\pi/2$.*

---

## 9.5 Solution Methods

### 9.5.1 Classical differential equation method

1. Write KVL or KCL integro-differential equations for $t > 0$ and differentiate to obtain a linear constant-coefficient ordinary differential equation (ODE):
   $$a_n \frac{d^n x}{dt^n} + a_{n-1}\frac{d^{n-1} x}{dt^{n-1}} + \dots + a_0 x(t) = f(t)$$
2. Find the **characteristic polynomial** $a_n s^n + a_{n-1} s^{n-1} + \dots + a_0 = 0$ and its roots $s_1, \dots, s_n$.

### 9.5.2 Complementary function and particular integral

The general solution is $x(t) = x_c(t) + x_p(t)$:
* **Complementary Function ($x_c(t)$):** Homogeneous solution ($f(t) = 0$) containing $n$ arbitrary constants ($C_1 e^{s_1 t} + \dots$).
* **Particular Integral ($x_p(t)$):** Any particular solution matching the forcing function $f(t)$ (e.g., constant for DC, sinusoid for AC, polynomial for ramp).
* Evaluate the $n$ constants $C_1, \dots, C_n$ from the $n$ initial conditions $x(0^+), x'(0^+), \dots, x^{(n-1)}(0^+)$.

### 9.5.3 State-variable approach (overview)

For high-order multi-loop networks, the **state-variable method** chooses the **capacitor voltages** and **inductor currents** as the state vector $\mathbf{x}(t) = [v_{C1}, \dots, i_{L1}, \dots]^T$ (whose values at $t = 0^+$ are directly known by continuity!) and writes a system of **first-order** coupled matrix differential equations:

$$\dot{\mathbf{x}}(t) = \mathbf{A}\,\mathbf{x}(t) + \mathbf{B}\,\mathbf{u}(t), \qquad \mathbf{y}(t) = \mathbf{C}\,\mathbf{x}(t) + \mathbf{D}\,\mathbf{u}(t)$$

solved via the matrix exponential $\mathbf{x}(t) = e^{\mathbf{A}t}\mathbf{x}(0^+) + \int_0^t e^{\mathbf{A}(t-\tau)}\mathbf{B}\mathbf{u}(\tau)\, d\tau$ (the foundation of SPICE transient simulation).


![Figure 9.10](./assets/Figure-9.10.png)
> *Figure 9.10: State-variable block diagram ($\\dot{\\mathbf{x}} = \\mathbf{A}\\mathbf{x} + \\mathbf{B}\\mathbf{u}$) for a second-order $R\\text{-}L\\text{-}C$ circuit using inductor current $i_L$ and capacitor voltage $v_C$ as state variables.*

### 9.5.4 Duality in transient analysis

Every transient equation derived for a series $R\text{-}L\text{-}C$ circuit driven by voltage $v_s(t)$ transforms directly into the equation for a parallel $G\text{-}C\text{-}L$ circuit driven by current $i_s(t)$ under the dual replacements $v \leftrightarrow i$, $R \leftrightarrow G$, and $L \leftrightarrow C$.

---

## 9.6 Step, Ramp, and Impulse Response

For any relaxed Linear Time-Invariant (LTI) network, responses to unit step $u(t)$, unit ramp $r(t)$, and unit impulse $\delta(t)$ excitations are linked by exact differentiation and integration.

### 9.6.1 Step response of first-order circuits

The **unit step response** $s(t)$ is the output of an initially unenergized (relaxed) network excited by $u(t)$:
* **Series $R\text{-}C$ (capacitor voltage output):** $s(t) = \left(1 - e^{-t/\tau}\right) u(t)$, $\tau = RC$.
* **Series $R\text{-}L$ (inductor current output):** $s(t) = \frac{1}{R}\left(1 - e^{-t/\tau}\right) u(t)$, $\tau = L/R$.

### 9.6.2 Ramp response

Because the unit ramp $r(t) = \int_{-\infty}^t u(\tau)\, d\tau$ is the time integral of the unit step, linearity and time-invariance guarantee that the **unit ramp response** $y_{\text{ramp}}(t)$ of a relaxed LTI circuit is simply the **time integral of its unit step response** $s(t)$:

$$y_{\text{ramp}}(t) = \int_0^t s(\tau)\, d\tau$$

For a relaxed series $R\text{-}C$ circuit, integrating $s(t) = 1 - e^{-t/\tau}$ gives:

$$v_{C,\text{ramp}}(t) = \int_0^t \left(1 - e^{-\lambda/\tau}\right) d\lambda = \Big[t - \tau\left(1 - e^{-t/\tau}\right)\Big] u(t)$$

Notice that as $t \gg \tau$, $v_{C,\text{ramp}}(t) \to t - \tau$, lagging behind the input ramp $r(t) = t$ by a constant **steady-state tracking lag equal to the time constant $\tau$**.

### 9.6.3 Impulse response and relation to step response

The **unit impulse response** $h(t)$ is the output of a relaxed LTI network excited by the Dirac delta function $\delta(t)$. Because $\delta(t) = \frac{du(t)}{dt}$, the impulse response is the **exact time derivative of the unit step response**:

$$h(t) = \frac{ds(t)}{dt} \qquad \Longleftrightarrow \qquad s(t) = \int_{-\infty}^{t} h(\tau)\, d\tau$$

For example, differentiating the $R\text{-}C$ step response $s(t) = (1 - e^{-t/\tau})u(t)$ yields:

$$h(t) = \frac{d}{dt}\Big[\left(1 - e^{-t/\tau}\right) u(t)\Big] = \frac{1}{\tau} e^{-t/\tau} u(t) + \underbrace{\left(1 - e^{-0/\tau}\right)}_{=0}\delta(t) = \frac{1}{RC} e^{-t/(RC)} u(t)$$

*(Physically, an impulse current source $q_0 \delta(t)$ applied across a parallel $R\text{-}C$ network deposits instantaneous charge $q_0$ onto $C$ at $t = 0^+$, jumping capacitor voltage instantaneously to $v_C(0^+) = q_0 / C$, which then decays exponentially as $\frac{q_0}{C} e^{-t/(RC)}$.)*


![Figure 9.9](./assets/Figure-9.9.png)
> *Figure 9.9: First-order $RC$/$RL$ impulse $h(t)$, step $s(t)$, and ramp $r(t)$ response waveforms illustrating $h(t) = ds(t)/dt$ and $s(t) = dr(t)/dt$.*

### 9.6.4 Response to pulses and periodic switching

Any finite rectangular pulse $v_{\text{in}}(t) = V_0 [u(t) - u(t - T_p)]$ of duration $T_p$ produces an output equal to the difference of two shifted step responses:

$$y(t) = V_0 \big[s(t) - s(t - T_p)\big]$$

For a periodic square-wave pulse train (period $T$, high duration $T_1$, low duration $T_2 = T - T_1$), equating the rising capacitor voltage at the end of the ON interval to the decaying voltage at the end of the OFF interval ($V_{\max}$ and $V_{\min}$) yields the steady-state periodic switching bounds:

$$V_{\max} = V_s \frac{1 - e^{-T_1/\tau}}{1 - e^{-T/\tau}}, \qquad V_{\min} = V_{\max}\, e^{-T_2/\tau}$$

### 9.6.5 Convolution integral

Knowing the unit impulse response $h(t)$ completely characterizes any relaxed LTI network: its zero-state output $y(t)$ for **any arbitrary input waveform** $x(t)$ is given by the **convolution integral**:

$$y(t) = x(t) * h(t) = \int_{-\infty}^{\infty} x(\tau)\, h(t - \tau)\, d\tau = \int_{-\infty}^{\infty} h(\tau)\, x(t - \tau)\, d\tau$$

For causal systems ($h(t) = 0$ for $t < 0$) and causal inputs ($x(t) = 0$ for $t < 0$), the integration limits tighten to $[0, t]$:

$$y(t) = \int_{0}^{t} x(\tau)\, h(t - \tau)\, d\tau, \qquad t \ge 0$$

![Figure 9.4](./assets/Figure-9.4.png)
> *Figure 9.4: First-order $R\text{-}C$ circuit responses to singularity and pulse excitations: (a) unit impulse response $h(t) = \frac{1}{\tau}e^{-t/\tau}u(t)$, (b) unit step response $s(t) = (1 - e^{-t/\tau})u(t)$, (c) unit ramp response showing steady-state lag $\tau$, and (d) rectangular pulse response $V_0[s(t) - s(t - T_p)]$.*

---

[[INDEX|← Syllabus]] | [[08-Network-Topology|← Previous]] | [[10-Application-of-Laplace-Transform-in-Network-Analysis|Next →]]