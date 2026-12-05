---
subject: "Control Systems"
topic: 2
status: complete
tags:
  - ec
  - control-systems
---

[[INDEX|← Syllabus]] | [[01-Introduction-to-Control-Systems|← Previous]] | [[03-Block-Diagram-Reduction-and-Signal-Flow-Graphs|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 2. Mathematical Modeling of Physical Systems

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Mathematical Modeling of Physical Systems))
    Transfer Function Representation
      LTI Differential Equations
      Laplace Transform with Zero ICs
      Impulse Response and Convolution
      Poles Zeros Characteristic Equation
      Properties and Limitations
    Mechanical Systems
      Translational Mass Spring Damper
      Rotational Inertia Torsional Spring Damper
      Gear Trains and Reflected Impedance
    Electrical and Analogies
      Passive RLC and Active Op-Amp Models
      Force-Voltage Mesh Analogy
      Force-Current Nodal Analogy
      Torque Analogies and Dual Construction
    Electromechanical Components
      Armature-Controlled DC Servomotor
      Field-Controlled DC Servomotor
      Two-Phase AC Servomotor
      Tachogenerators Potentiometers Synchros
      Stepper Motors and Servo Amplifiers
    Fluid Thermal and Linearization
      Hydraulic and Thermal RC Models
      Operating Equilibrium Points
      Taylor Series Small-Signal Linearization
```

---

## 2.1 Transfer Function Representation

Before designing a controller for a robot arm, a DC motor, or a thermal oven, we must translate Newton's laws, Kirchhoff's laws, and thermodynamic conservation into one unified mathematical language. The **transfer function** turns differential equations (calculus) into algebraic ratios of polynomials in $s$—letting completely different physical machines be analyzed with the exact same tools.

### 2.1.1 Differential equation formulation of LTI physical systems

Any lumped-parameter, Linear Time-Invariant (LTI), Single-Input Single-Output (SISO) physical system relating input $r(t)$ to output $c(t)$ is governed by an $n$-th order linear ordinary differential equation with constant coefficients:

$$a_n \frac{d^n c(t)}{dt^n} + a_{n-1} \frac{d^{n-1} c(t)}{dt^{n-1}} + \dots + a_1 \frac{dc(t)}{dt} + a_0 c(t) = b_m \frac{d^m r(t)}{dt^m} + b_{m-1} \frac{d^{m-1} r(t)}{dt^{m-1}} + \dots + b_1 \frac{dr(t)}{dt} + b_0 r(t)$$

For physically realizable (causal, proper) systems, $n \ge m$.

### 2.1.2 Definition and derivation of transfer function via Laplace transform

The **Transfer Function** $G(s)$ of an LTI system is defined as the ratio of the Laplace transform of the output $C(s)$ to the Laplace transform of the input $R(s)$ under the strict assumption that **all initial conditions are zero**:

$$G(s) \equiv \left.\frac{\mathcal{L}\{c(t)\}}{\mathcal{L}\{r(t)\}}\right|_{\text{all ICs} = 0} = \frac{C(s)}{R(s)}$$

Taking the Laplace transform of the governing differential equation with $\left.\frac{d^k c}{dt^k}\right|_{t=0^-} = 0$ and $\left.\frac{d^k r}{dt^k}\right|_{t=0^-} = 0$ replaces every derivative $\frac{d^k}{dt^k}$ with $s^k$:

$$\left(a_n s^n + a_{n-1} s^{n-1} + \dots + a_1 s + a_0\right) C(s) = \left(b_m s^m + b_{m-1} s^{m-1} + \dots + b_1 s + b_0\right) R(s)$$

Dividing yields the rational polynomial transfer function:

$$G(s) = \frac{C(s)}{R(s)} = \frac{N(s)}{D(s)} = \frac{b_m s^m + b_{m-1} s^{m-1} + \dots + b_1 s + b_0}{a_n s^n + a_{n-1} s^{n-1} + \dots + a_1 s + a_0}$$

### 2.1.3 Impulse response and convolution integral relation to transfer function

If the input is a unit impulse $r(t) = \delta(t)$, then $R(s) = \mathcal{L}\{\delta(t)\} = 1$, and the output is the **unit impulse response** $c(t) = g(t)$:

$$G(s) = \frac{C(s)}{1} = \mathcal{L}\{g(t)\} \qquad \Longleftrightarrow \qquad g(t) = \mathcal{L}^{-1}\{G(s)\}$$

For any arbitrary input $r(t)$ (with zero initial conditions), multiplication in the $s$-domain corresponds to **convolution** in the time domain:

$$C(s) = G(s)R(s) \qquad \Longleftrightarrow \qquad c(t) = \int_{0}^{t} g(t - \tau)\, r(\tau)\, d\tau = \int_{0}^{t} g(\tau)\, r(t - \tau)\, d\tau$$

### 2.1.4 Poles, zeros, characteristic equation, and order of a system

Factoring the numerator $N(s)$ and denominator $D(s)$ gives the **pole-zero form**:

$$G(s) = K \frac{(s - z_1)(s - z_2)\cdots(s - z_m)}{(s - p_1)(s - p_2)\cdots(s - p_n)}$$

1. **Zeros ($z_1, \dots, z_m$):** Roots of $N(s) = 0$; frequencies at which the system transmission drops to zero ($G(z_i) = 0$). Marked with **`○`** in the $s$-plane.
2. **Poles ($p_1, \dots, p_n$):** Roots of $D(s) = 0$; frequencies at which $|G(s)| \to \infty$, governing the **natural modes** $e^{p_i t}$ of the system response. Marked with **`×`** in the $s$-plane.
3. **Characteristic Equation:** Setting the denominator to zero, $D(s) = 0$, yields the characteristic equation whose roots completely determine **stability** and natural transient dynamics.
4. **System Order ($n$):** The highest power of $s$ in the denominator $D(s)$ (equal to the number of finite poles and the number of independent energy-storage elements).
5. **Properness:** $G(s)$ is **strictly proper** if $n > m$, **biproper (proper)** if $n = m$, and **improper** if $m > n$ (pure differentiators amplify high-frequency noise infinitely and are physically unrealizable).

![Figure 2.1](./assets/Figure-2.1.png)
> *Figure 2.1: Day-1 physical intuition of transfer functions: transforming a time-domain differential equation with zero initial conditions into an $s$-domain ratio $G(s) = N(s)/D(s)$ and mapping its finite poles ($\times$) and zeros ($\circ$) onto the complex $s$-plane.*

### 2.1.5 Properties and limitations of transfer function representation

* **Key Properties:** Depends solely on the physical structure and parameters of the system (completely independent of input magnitude or waveform); uniquely determines the differential equation (up to pole-zero cancellations).
* **Limitations:**
  1. Defined strictly for **linear, time-invariant (LTI)** systems.
  2. Ignores **initial conditions** (gives only the zero-state response).
  3. Describes only external **input-output** behavior—hides internal physical state variables and can mask unstable internal modes if a pole-zero cancellation occurs.
  4. Awkward for **MIMO** systems with many coupled inputs and outputs (where state-space models excel).

---

## 2.2 Mechanical Systems

Every lumped mechanical system—from an automotive suspension to a satellite reaction wheel—is built from just three passive elements: **inertia** (stores kinetic energy), **spring** (stores potential energy), and **damper** (dissipates energy as heat).

![Figure 2.2](./assets/Figure-2.2.png)
> *Figure 2.2: Fundamental mechanical elements and free-body sign conventions: (a) translational mass $M$, damper $B$, and spring $K$ with displacement $x(t)$ and force $f(t)$, and (b) rotational inertia $J$, viscous damper $B$, and torsional spring $K$ with angle $\theta(t)$ and torque $T(t)$.*

### 2.2.1 Translational mechanical elements: mass, spring, viscous damper

Let $x(t)$ be linear displacement ($\text{m}$), $v(t) = \dot{x}(t)$ velocity ($\text{m/s}$), and $a(t) = \ddot{x}(t)$ acceleration ($\text{m/s}^2$):

| Element | Constitutive Force-Displacement Law | $s$-Domain Impedance $Z_m(s) = F(s)/X(s)$ | Energy Role |
| :--- | :--- | :---: | :--- |
| **Mass ($M$)** | $f_M(t) = M \dfrac{d^2 x}{dt^2} = M \dfrac{dv}{dt}$ | $Ms^2$ | Stores kinetic energy $\frac{1}{2} M \dot{x}^2$ |
| **Viscous Damper ($B$)** | $f_B(t) = B \dfrac{dx}{dt} = B v$ | $Bs$ | Dissipates power $B \dot{x}^2$ |
| **Linear Spring ($K$)** | $f_K(t) = K x(t)$ | $K$ | Stores potential energy $\frac{1}{2} K x^2$ |

When a spring or damper connects two moving nodes $x_1(t)$ and $x_2(t)$, its opposing force depends on the **relative** displacement $(x_1 - x_2)$ or relative velocity $(\dot{x}_1 - \dot{x}_2)$. Mass inertia always acts relative to an inertial (ground) reference frame.

### 2.2.2 D'Alembert's principle and free-body equations for translational systems

**D'Alembert's Principle** restates Newton's Second Law in equilibrium form: at every independent mass/node $i$, the sum of applied external forces equals the sum of opposing inertial, damping, and spring restoring forces:

$$\sum f_{\text{applied}}(t) = M \frac{d^2 x}{dt^2} + B \frac{dx}{dt} + K x(t)$$

Taking the Laplace transform with zero initial conditions for a single-DOF mass-spring-damper system yields the canonical second-order mechanical transfer function:

$$\frac{X(s)}{F(s)} = \frac{1}{Ms^2 + Bs + K}$$

For a multi-mass system with displacements $X_1(s), X_2(s), \dots$, drawing an isolated **free-body diagram** for each mass yields a symmetric system of algebraic equations in $s$ analogous to nodal analysis in circuits.

### 2.2.3 Rotational mechanical elements: moment of inertia, torsional spring, torsional damper

Replacing linear force $f \to$ torque $T$ ($\text{N}\cdot\text{m}$) and displacement $x \to$ angular displacement $\theta$ ($\text{rad}$):

| Element | Constitutive Torque-Angle Law | $s$-Domain Impedance $T(s)/\Theta(s)$ |
| :--- | :--- | :---: |
| **Moment of Inertia ($J$)** | $T_J(t) = J \dfrac{d^2 \theta}{dt^2} = J \dfrac{d\omega}{dt}$ | $Js^2$ |
| **Rotational Damper ($B$)** | $T_B(t) = B \dfrac{d\theta}{dt} = B \omega$ | $Bs$ |
| **Torsional Spring ($K$)** | $T_K(t) = K \theta(t)$ | $K$ |

### 2.2.4 Torque-balance equations for rotational systems

For a single rotating shaft of inertia $J$, viscous friction $B$, and torsional stiffness $K$ driven by torque $T(t)$:

$$J \frac{d^2 \theta}{dt^2} + B \frac{d\theta}{dt} + K \theta(t) = T(t) \implies \frac{\Theta(s)}{T(s)} = \frac{1}{Js^2 + Bs + K}$$

### 2.2.5 Gear trains, lever arms, and reflected inertia and damping

A **gear train** acts as a mechanical transformer matching a high-speed, low-torque motor to a low-speed, high-torque load. Consider two lossless meshed gears with teeth counts $N_1$ (driving shaft 1) and $N_2$ (driven shaft 2), radii $r_1, r_2$, angles $\theta_1, \theta_2$, and transmitted torques $T_1, T_2$:

1. **Arc-Length Equality (No Slip):** $r_1 \theta_1 = r_2 \theta_2$. Since teeth count is proportional to circumference ($N \propto r$):
   $$\frac{\theta_2}{\theta_1} = \frac{\omega_2}{\omega_1} = \frac{r_1}{r_2} = \frac{N_1}{N_2}$$
2. **Power Conservation (Lossless Gears):** $T_1 \omega_1 = T_2 \omega_2 \implies$
   $$\frac{T_2}{T_1} = \frac{\omega_1}{\omega_2} = \frac{N_2}{N_1}$$
3. **Impedance Reflection to Shaft 1:** Suppose shaft 2 carries load inertia $J_2$, damping $B_2$, and spring $K_2$ so $T_2(s) = (J_2 s^2 + B_2 s + K_2)\Theta_2(s)$. Substituting $\Theta_2 = \left(\frac{N_1}{N_2}\right)\Theta_1$ and $T_1 = \left(\frac{N_1}{N_2}\right)T_2$:
   $$T_1(s) = \left(\frac{N_1}{N_2}\right)^2 (J_2 s^2 + B_2 s + K_2)\,\Theta_1(s)$$
   Thus, reflecting any mechanical impedance from shaft 2 to shaft 1 multiplies it by the **square of the gear ratio**:
   $$J_{\text{eq},1} = J_1 + J_2\left(\frac{N_1}{N_2}\right)^2, \qquad B_{\text{eq},1} = B_1 + B_2\left(\frac{N_1}{N_2}\right)^2, \qquad K_{\text{eq},1} = K_1 + K_2\left(\frac{N_1}{N_2}\right)^2$$
   The exact same square-ratio reflection holds for a rigid **lever arm** with lengths $l_1, l_2$ ($x_2/x_1 = l_2/l_1$, $f_1/f_2 = l_2/l_1$).

![Figure 2.3](./assets/Figure-2.3.png)
> *Figure 2.3: Ideal gear train coupling motor shaft $(J_1, B_1, N_1, \theta_1)$ to load shaft $(J_2, B_2, N_2, \theta_2)$ and its equivalent single-shaft reflected model with $J_{\text{eq},1} = J_1 + (N_1/N_2)^2 J_2$.*

---

## 2.3 Electrical Systems and Electromechanical Analogies

Because the governing differential equations of a series $RLC$ loop and a parallel $GLC$ node have the **exact mathematical form** of a mechanical mass-spring-damper system, any mechanical network can be converted into an equivalent electrical circuit and analyzed using KVL/KCL or simulated in SPICE.

### 2.3.1 Transfer functions of passive RLC networks and active op-amp networks

* **Passive Series RLC Network:** With input $V_i(s)$ and capacitor voltage output $V_o(s)$:
  $$\frac{V_o(s)}{V_i(s)} = \frac{1/(sC)}{sL + R + 1/(sC)} = \frac{1}{LCs^2 + RCs + 1}$$
* **Active Inverting Op-Amp Network:** With general input impedance $Z_1(s)$ and feedback impedance $Z_2(s)$ around an ideal op-amp (virtual ground at $v_- = 0$):
  $$\frac{V_o(s)}{V_i(s)} = -\frac{Z_2(s)}{Z_1(s)}$$
  Op-amp blocks eliminate inter-stage loading effects and allow compact realizations of integrators, differentiators, and lead-lag compensators without inductors.

### 2.3.2 Force-voltage (loop/mesh) analogy

Compare the translational mechanical equation $f(t) = M\ddot{x} + B\dot{x} + Kx$ with KVL around a series $RLC$ loop written in terms of electric charge $q(t)$ (where $i = \dot{q}$):

$$v(t) = L \frac{d^2 q}{dt^2} + R \frac{dq}{dt} + \frac{1}{C} q(t)$$

Matching term by term gives the **Force-Voltage (Loop) Analogy**: force $f \leftrightarrow$ voltage $v$, velocity $\dot{x} \leftrightarrow$ current $i$, displacement $x \leftrightarrow$ charge $q$.

### 2.3.3 Force-current (nodal) analogy

Compare the same mechanical equation with KCL at a parallel $RLC$ node written in terms of magnetic flux linkage $\psi(t)$ (where $v = \dot{\psi}$):

$$i(t) = C \frac{d^2 \psi}{dt^2} + \frac{1}{R} \frac{d\psi}{dt} + \frac{1}{L} \psi(t)$$

Matching term by term gives the **Force-Current (Nodal) Analogy**: force $f \leftrightarrow$ current $i$, velocity $\dot{x} \leftrightarrow$ voltage $v$, displacement $x \leftrightarrow$ flux linkage $\psi$. This analogy is **topologically identical** to the mechanical diagram—every independent velocity node maps directly to a circuit voltage node, and every mass connects from its node to ground just like a grounded capacitor!

### 2.3.4 Torque-voltage and torque-current analogies for rotational systems

| Translational Mechanical | Rotational Mechanical | Force-Voltage / Torque-Voltage (Loop) | Force-Current / Torque-Current (Nodal) |
| :--- | :--- | :--- | :--- |
| Force $f(t)$ | Torque $T(t)$ | Voltage $v(t)$ | Current $i(t)$ |
| Displacement $x(t)$ | Angle $\theta(t)$ | Charge $q(t)$ | Flux linkage $\psi(t)$ |
| Velocity $v(t) = \dot{x}$ | Angular velocity $\omega(t) = \dot{\theta}$ | Current $i(t) = \dot{q}$ | Voltage $v(t) = \dot{\psi}$ |
| Mass $M$ | Inertia $J$ | Inductance $L$ | Capacitance $C$ |
| Viscous damper $B$ | Torsional damper $B$ | Resistance $R$ | Conductance $G = 1/R$ |
| Spring stiffness $K$ | Torsional stiffness $K$ | Elastance $1/C$ | Inverse inductance $1/L$ |

### 2.3.5 Constructing analogous circuits systematically from mechanical schematics

1. **Nodal (Force-Current) Direct Method (Fastest & Least Error-Prone):**
   * Assign one electrical node for every independent mechanical velocity $v_1, v_2, \dots$, plus a reference (ground) node.
   * Connect each mass $M_k$ as a capacitor $C_k = M_k$ from node $k$ to **ground**.
   * Connect each damper $B_{jk}$ as a resistor $R_{jk} = 1/B_{jk}$ and each spring $K_{jk}$ as an inductor $L_{jk} = 1/K_{jk}$ directly **between** nodes $j$ and $k$ (or to ground if fixed to a wall).
   * Inject applied force $f_k(t)$ as a current source entering node $k$.
2. **Loop (Force-Voltage) Method:** Either take the **planar dual** of the Force-Current circuit (Chapter 1 of Network Theory), or assign one mesh current $i_k$ per independent mass velocity $v_k$ so shared dampers/springs become shared resistors/capacitors between meshes.

![Figure 2.4](./assets/Figure-2.4.png)
> *Figure 2.4: Two-mass mechanical system and its exact electrical equivalents constructed via (a) the Force-Current (nodal) analogy preserving mechanical node topology and (b) the Force-Voltage (mesh) analogy obtained as its planar dual.*

---

## 2.4 Electromechanical Control Components

Real control loops convert low-power electrical error voltages into high-torque mechanical rotation (actuators) and convert mechanical position or speed back into electrical feedback voltages (sensors).

### 2.4.1 Armature-controlled DC servomotor: circuit, torque, back-EMF, and transfer function

In an **armature-controlled DC servomotor**, the field current $i_f$ is held constant (via a permanent magnet or fixed excitation), and control voltage $v_a(t)$ drives the armature winding ($R_a, L_a$) coupled to shaft load ($J, B$).

![Figure 2.5](./assets/Figure-2.5.png)
> *Figure 2.5: Armature-controlled DC servomotor schematic showing armature resistance $R_a$, inductance $L_a$, back-EMF $e_b(t) = K_b \dot{\theta}$, developed torque $T_m(t) = K_t i_a(t)$, and coupled shaft inertia $J$ and friction $B$, together with its closed internal back-EMF feedback block diagram.*

Writing the four governing electromechanical equations:

1. **Armature KVL:** $v_a(t) = R_a i_a(t) + L_a \dfrac{di_a}{dt} + e_b(t) \implies V_a(s) = (R_a + sL_a)I_a(s) + E_b(s)$
2. **Back-EMF Law (Faraday):** $e_b(t) = K_b \dfrac{d\theta}{dt} \implies E_b(s) = K_b s \Theta(s)$
3. **Electromagnetic Torque (Lorentz):** $T_m(t) = K_t i_a(t) \implies T_m(s) = K_t I_a(s)$ *(in SI units, $K_t = K_b$ numerically)*
4. **Mechanical Torque Balance:** $T_m(t) = J \dfrac{d^2\theta}{dt^2} + B \dfrac{d\theta}{dt} \implies T_m(s) = (Js^2 + Bs)\Theta(s)$

Eliminating $I_a(s)$, $E_b(s)$, and $T_m(s)$ step by step:

$$I_a(s) = \frac{V_a(s) - K_b s \Theta(s)}{R_a + sL_a} \implies (Js^2 + Bs)\Theta(s) = K_t \frac{V_a(s) - K_b s \Theta(s)}{R_a + sL_a}$$

Multiplying both sides by $(R_a + sL_a)$ and collecting $\Theta(s)$:

$$\Bigl[s(R_a + sL_a)(Js + B) + K_t K_b s\Bigr]\Theta(s) = K_t V_a(s)$$

Dividing yields the exact **armature-controlled DC servomotor transfer function** (position and velocity):

$$\frac{\Theta(s)}{V_a(s)} = \frac{K_t}{s\bigl[(R_a + sL_a)(Js + B) + K_t K_b\bigr]}, \qquad \frac{\Omega(s)}{V_a(s)} = \frac{K_t}{(R_a + sL_a)(Js + B) + K_t K_b}$$

* **Neglecting Small Armature Inductance ($L_a \approx 0$):** Setting $L_a = 0$ reduces the motor to an integrator plus one mechanical lag:
  $$\frac{\Theta(s)}{V_a(s)} = \frac{K_t}{s\bigl[R_a(Js + B) + K_t K_b\bigr]} = \frac{K_m}{s(\tau_m s + 1)}$$
  where motor gain $K_m = \dfrac{K_t}{R_a B + K_t K_b}$ and mechanical time constant $\tau_m = \dfrac{R_a J}{R_a B + K_t K_b}$.

> [!important] Key Fact
> **Built-In Electrical Damping:** Notice that $K_t K_b / R_a$ adds directly to the mechanical friction $B$ in the denominator! Back-EMF acts as an **internal negative velocity feedback loop**, giving the armature-controlled DC motor a faster time constant and stronger inherent damping than a field-controlled motor.

### 2.4.2 Field-controlled DC servomotor: model, transfer function, and comparison with armature control

In a **field-controlled DC servomotor**, armature current $i_a$ is held constant by a current source, and control voltage $v_f(t)$ drives the field winding ($R_f, L_f$):

1. **Field KVL:** $V_f(s) = (R_f + sL_f)I_f(s)$ *(note: **no back-EMF** appears in the field circuit!)*
2. **Developed Torque:** $T_m(s) = K_f I_f(s)$
3. **Shaft Torque Balance:** $T_m(s) = s(Js + B)\Theta(s)$

Combining directly gives:

$$\frac{\Theta(s)}{V_f(s)} = \frac{K_f}{s(R_f + sL_f)(Js + B)} = \frac{K_m}{s(\tau_f s + 1)(\tau_m s + 1)}$$

where $\tau_f = L_f/R_f$ (large field time constant) and $\tau_m = J/B$.

| Feature | Armature-Controlled DC Servomotor | Field-Controlled DC Servomotor |
| :--- | :--- | :--- |
| **Internal Back-EMF Feedback** | Present (adds electrical damping $K_t K_b/R_a$) | Absent (open-loop cascade of poles) |
| **Time Constant & Speed** | Fast ($\tau_a = L_a/R_a$ is tiny) | Slower (large field inductance $\tau_f = L_f/R_f$) |
| **Power Efficiency** | High (no bulky constant-current supply) | Lower (requires constant-current armature source) |
| **Typical Power Range** | Wide (fractional to high power) | Small fractional-horsepower servos only |

### 2.4.3 Two-phase AC servomotor: torque-speed characteristics and linearized transfer function

A **two-phase AC servomotor** has two stator windings displaced by $90^\circ$ in space: a **reference winding** excited by a fixed AC voltage and a **control winding** excited by a $90^\circ$-phase-shifted error voltage $V_c$. Unlike standard induction motors, its rotor is built with **high resistance ($R/X$ large)** so its torque-speed curves have a **negative slope** throughout the operating region—preventing single-phasing (self-running when $V_c = 0$) and providing inherent positive viscous damping!

Linearizing the torque-speed characteristic $T_m(\omega, V_c)$ around $\omega = 0, V_c = 0$:

$$T_m(t) = K_1 v_c(t) - m \frac{d\theta}{dt}$$

where $K_1 = \left.\frac{\partial T_m}{\partial V_c}\right|_0 > 0$ (motor sensitivity) and $m = -\left.\frac{\partial T_m}{\partial \omega}\right|_0 > 0$ (magnitude of negative slope, acting as extra damping). Equating to $J\ddot{\theta} + B\dot{\theta}$ yields:

$$\frac{\Theta(s)}{V_c(s)} = \frac{K_1}{s\bigl[Js + (B + m)\bigr]} = \frac{K_m}{s(\tau_m s + 1)}$$

![Figure 2.6](./assets/Figure-2.6.png)
> *Figure 2.6: Two-phase AC servomotor torque-speed curves for varying control voltage $V_c$: high rotor resistance eliminates the unstable positive-slope peak of standard induction motors and produces a linear negative slope $-m$ providing inherent damping.*

### 2.4.4 Tachogenerators (rate feedback sensors)

A **tachogenerator** is a small permanent-magnet DC (or AC) generator coupled directly to the load shaft that produces an output voltage strictly proportional to angular velocity:

$$v_t(t) = K_t \frac{d\theta(t)}{dt} \qquad \Longleftrightarrow \qquad \frac{V_t(s)}{\Theta(s)} = K_t s$$

Feeding $v_t(t)$ back into the summing junction injects **derivative (rate) feedback**, increasing effective damping without introducing high-frequency noise differentiation of a position sensor.

### 2.4.5 Potentiometers as linear and rotary position error detectors

A **potentiometer** converts linear displacement $x$ or angular shaft rotation $\theta$ into a proportional voltage $v_o = K_p \theta$, where the sensitivity is $K_p = V_{\text{ref}} / \theta_{\max}$ ($\text{V/rad}$). Connecting two matched potentiometers across the same DC reference $V_{\text{ref}}$—one at the command input ($\theta_r$) and one on the output shaft ($\theta_c$)—yields an immediate electrical error detector:

$$e_v(t) = K_p \bigl(\theta_r(t) - \theta_c(t)\bigr)$$

### 2.4.6 Synchros (transmitter and control transformer) as angular error detectors

A **synchro error detector** consists of a **Synchro Transmitter (CX)** (single-phase rotor excited by $v_r(t) = V_r \sin\omega_c t$, three-phase stator windings $120^\circ$ apart) wired stator-to-stator to a **Synchro Control Transformer (CT)**. When the transmitter shaft sits at $\theta_r$ and the CT rotor sits at $\theta_c$ (with $90^\circ$ electrical zero offset), the voltage induced across the CT rotor is a suppressed-carrier AM signal:

$$v_e(t) = K_s \sin(\theta_r - \theta_c) \sin(\omega_c t) \approx K_s (\theta_r - \theta_c) \sin(\omega_c t) \quad (\text{for small } |\theta_r - \theta_c|)$$

Synchros permit continuous $360^\circ$ rotation with high reliability and no wiper wear, making them classic angular sensors in radar dishes and avionics.

![Figure 2.7](./assets/Figure-2.7.png)
> *Figure 2.7: Synchro transmitter (CX) and control transformer (CT) interconnected via three stator lines acting as a contactless $360^\circ$ angular error detector producing $v_e(t) \propto \sin(\theta_r - \theta_c)\sin(\omega_c t)$.*

### 2.4.7 Stepper motors and servo amplifiers overview

* **Stepper Motors:** Brushless electromechanical actuators that divide a full revolution into discrete angular steps ($\Delta\theta = 360^\circ / N_{\text{steps}}$) driven by digital pulse trains. Ideal for open-loop precision positioning (3D printers, optical stages) provided load torque stays below pull-out torque so no steps are missed.
* **Servo Amplifiers:** High-power electronic stages (linear Class AB or PWM H-bridge switching drives) that amplify milliwatt controller error signals into the high current and voltage required by DC/AC servomotors, modeled over their passband as a pure gain $K_a$ (or single high-frequency lag $K_a/(1 + s\tau_a)$).

---

## 2.5 Fluid, Thermal, and Nonlinear System Linearization

Transfer-function modeling extends effortlessly beyond electrical and mechanical hardware into chemical, hydraulic, and thermal processes—and via Taylor series, into smooth nonlinear dynamics.

### 2.5.1 Liquid-level (hydraulic) and thermal RC-analog system models

1. **Liquid-Level (Hydraulic) Tank System:**
   Let fluid inflow rate be $q_i(t)$, outflow rate through a laminar outlet valve be $q_o(t)$, tank cross-sectional area (hydraulic capacitance) be $C_h = A$, fluid head (height) be $h(t)$, and linear valve resistance be $R_h = \Delta h / \Delta q_o$:
   $$C_h \frac{dh}{dt} = q_i(t) - q_o(t) = q_i(t) - \frac{h(t)}{R_h} \implies \frac{H(s)}{Q_i(s)} = \frac{R_h}{R_h C_h s + 1}$$
2. **Lumped Thermal System:**
   For a heated body of thermal capacitance $C_{\text{th}}$ ($\text{J/K}$), thermal resistance $R_{\text{th}}$ ($\text{K/W}$) to ambient, heat inflow rate $q_{\text{in}}(t)$ ($\text{W}$), and temperature rise $\Delta T(t)$:
   $$C_{\text{th}} \frac{d(\Delta T)}{dt} + \frac{\Delta T}{R_{\text{th}}} = q_{\text{in}}(t) \implies \frac{\Delta T(s)}{Q_{\text{in}}(s)} = \frac{R_{\text{th}}}{R_{\text{th}} C_{\text{th}} s + 1}$$
   Both systems share the exact first-order $RC$ low-pass transfer function with time constant $\tau = RC$.

### 2.5.2 Nonlinearity in real physical systems and operating (equilibrium) points

Real plants exhibit smooth nonlinearities—such as turbulent orifice flow $q_o = c\sqrt{h}$, magnetic levitation force $F \propto i^2/x^2$, or pendulum gravity torque $mgL\sin\theta$. An **operating (equilibrium) point** $(x_0, u_0)$ is a steady-state condition where all time derivatives vanish ($\dot{x} = \ddot{x} = 0$).

### 2.5.3 Taylor series expansion and small-signal linearization for single- and multi-variable functions

For a smooth nonlinear relation $y = f(x)$ operating near $x = x_0$ with small perturbation $\Delta x = x - x_0$, expanding in a **Taylor series**:

$$y = f(x_0) + \left.\frac{df}{dx}\right|_{x_0} (x - x_0) + \frac{1}{2!}\left.\frac{d^2 f}{dx^2}\right|_{x_0} (x - x_0)^2 + \cdots$$

For sufficiently small deviations $|\Delta x| \ll 1$, higher-order terms vanish negligibly, leaving the linear incremental model $\Delta y = y - f(x_0)$:

$$\Delta y \approx m\,\Delta x, \qquad m = \left.\frac{df}{dx}\right|_{x_0}$$

For a multivariable nonlinear function $y = f(x_1, x_2, \dots, x_k)$ around equilibrium $(x_{10}, \dots, x_{k0})$, partial derivatives yield the linear tangent hyperplane:

$$\Delta y \approx \left.\frac{\partial f}{\partial x_1}\right|_0 \Delta x_1 + \left.\frac{\partial f}{\partial x_2}\right|_0 \Delta x_2 + \cdots + \left.\frac{\partial f}{\partial x_k}\right|_0 \Delta x_k$$

![Figure 2.8](./assets/Figure-2.8.png)
> *Figure 2.8: Geometric intuition of Taylor-series small-signal linearization: replacing a smooth nonlinear curve $y = f(x)$ near equilibrium point $(x_0, y_0)$ with its tangent line of slope $m = \left.\frac{df}{dx}\right|_{x_0}$, valid across the small-deviation region $|\Delta x| \ll 1$.*

```mermaid
flowchart LR
    P["Physical Plant (Electrical, Mechanical, Thermal)"] --> E["Write Governing ODEs (KVL/KCL, Newton, Conservation)"]
    E --> NL{"Are Equations Linear?"}
    NL -- "No" --> LIN["Find Equilibrium Point and Apply Taylor Linearization"]
    LIN --> LT["Take Laplace Transform with Zero Initial Conditions"]
    NL -- "Yes" --> LT
    LT --> TF["Algebraic Transfer Function G(s) = C(s)/R(s)"]
```

> [!warning] Common Pitfall
> **When Linearization Fails:** Taylor linearization works only for **smooth (differentiable)** nonlinearities over small excursions. Hard discontinuities such as **relay switching, dead-zone, Coulomb friction, and gear backlash** have undefined or zero derivatives at the origin and must be analyzed with nonlinear techniques (phase plane or describing functions, Chapter 14).

---

[[INDEX|← Syllabus]] | [[01-Introduction-to-Control-Systems|← Previous]] | [[03-Block-Diagram-Reduction-and-Signal-Flow-Graphs|Next →]] | [[CHEATSHEET|Cheat Sheet]]
