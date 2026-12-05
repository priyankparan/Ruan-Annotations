---
subject: "Control Systems"
topic: 1
status: complete
tags:
  - ec
  - control-systems
---

[[INDEX|← Syllabus]] | [[INDEX|← Previous]] | [[02-Mathematical-Modeling-of-Physical-Systems|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 1. Introduction to Control Systems

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Introduction to Control Systems))
    Fundamental Concepts
      System Plant Process Controller
      Reference Output Disturbance Error
      Everyday Control Examples
      Classical vs Modern Control
    Open-Loop vs Closed-Loop
      Open-Loop Feedforward Structure
      Closed-Loop Feedback Structure
      Positive vs Negative Feedback
      Architecture Trade-Offs
    Quantitative Effects of Feedback
      Gain Reduction by 1 plus GH
      Parameter Sensitivity S_G_T and S_H_T
      Disturbance Rejection vs Sensor Noise
      Bandwidth Extension and Time Constant
      Stability and Linearization
    Classification of Systems
      Linear vs Nonlinear
      Time-Invariant vs Time-Varying
      Continuous vs Discrete-Time
      SISO vs MIMO
      Regulators vs Servomechanisms
    Design Objectives
      Stability Transient Steady-State
      Robustness Actuator and Noise Limits
```

---

## 1.1 Fundamental Concepts and Motivation

Think of driving a car along a highway with a target speed on the dashboard. Your eyes continuously read the speedometer, your brain compares the current speed with the target speed, and your foot presses or eases off the accelerator—even when the road climbs a hill or a strong headwind pushes back. That continuous loop of **sense → compare → decide → act** is the physical essence of automatic control.

### 1.1.1 Definition of a system, plant, process, and control system

1. **System:** An interconnection of physical components or abstract mathematical subsystems acting together to achieve a specific objective, mapping one or more **inputs** (excitations) to one or more **outputs** (responses).
2. **Plant ($G_p$):** The physical object or machine whose variable is to be controlled—such as a DC motor shaft, a chemical reactor vessel, an aircraft airframe, or a heating furnace.
3. **Process:** Any natural, industrial, or progressive operation being controlled (for example, thermal heating, fluid mixing, or robotic trajectory tracking). In control literature, *plant* and *process* are frequently used interchangeably.
4. **Control System:** An arrangement of physical components connected so as to command, direct, or regulate itself or another system to produce a desired output response despite internal parameter drift or external disturbances.

![Figure 1.1](./assets/Figure-1.1.png)
> *Figure 1.1: Day-1 physical intuition of automatic control: human-in-the-loop automobile cruise control mapped directly onto sensing (eyes/speedometer), comparison and decision (brain), actuation (foot/throttle), plant (vehicle dynamics), and external disturbance (road grade/headwind).*

### 1.1.2 Input (reference/command), output (controlled variable), disturbance, and error

Every control block diagram is organized around five fundamental signals:

* **Reference Input ($r(t)$ or $R(s)$):** The external command representing the desired value of the output (also called the *setpoint*).
* **Controlled Output ($c(t)$ or $y(t)$):** The actual physical quantity measured and regulated by the system (e.g., angular position $\theta(t)$, temperature $T(t)$, or output voltage $v_o(t)$).
* **Feedback Signal ($b(t)$):** The output of the sensor/transducer $H(s)$ measuring the controlled variable: $B(s) = H(s)C(s)$.
* **Actuating Error Signal ($e(t)$):** The difference between the reference input and the feedback signal:
  $$e(t) = r(t) - b(t) \qquad \Longleftrightarrow \qquad E(s) = R(s) - H(s)C(s)$$
  For a **unity-feedback system** ($H(s) = 1$), the actuating error equals the true tracking error $e(t) = r(t) - c(t)$.
* **Disturbance ($d(t)$ or $D(s)$):** An unwanted signal that enters the system and tends to adversely affect the controlled output. **Internal disturbances** arise inside the system (component aging, friction, thermal drift); **external disturbances** enter from the environment (wind gusts, load torque changes, supply fluctuations).

### 1.1.3 Everyday physical examples of automatic control

* **Thermostatic Room Heating (Regulator):** A temperature sensor measures room temperature $T(t)$, compares it against the dial setpoint $T_{\text{ref}}$, and switches or modulates the heater to hold $T(t) \approx T_{\text{ref}}$ despite cold outside air.
* **Liquid-Level Control in a Tank:** A float sensor measures fluid height $h(t)$ and mechanically or electronically throttles the inlet valve to maintain constant level regardless of outlet demand variations.
* **Antenna Azimuth Tracking (Servomechanism):** A potentiometer or synchro measures the angular error between the desired pointing angle $\theta_r(t)$ and the actual dish angle $\theta_c(t)$, driving a DC/AC servomotor through a gear train until $\theta_c(t) = \theta_r(t)$.
* **Biological Homeostasis:** Human pupil dilation regulating retinal light intensity and blood-glucose regulation via insulin are natural negative-feedback control systems.

### 1.1.4 Historical evolution from classical to modern control theory

1. **Pre-Mathematical Era (1788):** James Watt's centrifugal **flyball governor** regulated steam-engine speed purely mechanically without differential-equation theory.
2. **Classical Control Theory (1930s–1950s):** Driven by Bell Labs telephone repeaters and World War II radar/fire-control tracking. Relies on **Laplace transforms**, **transfer functions**, and graphical frequency/complex-plane tools (Routh-Hurwitz, Nyquist, Bode, Evans' Root Locus). Best suited for **Linear Time-Invariant (LTI), Single-Input Single-Output (SISO)** systems.
3. **Modern Control Theory (1960s–present):** Driven by aerospace guidance and digital computers. Formulates systems directly in the **time domain** using first-order vector-matrix differential equations (**state-space representation**), handling **Multi-Input Multi-Output (MIMO)**, time-varying, optimal (LQR/Kalman filter), and digital sampled-data systems.

---

## 1.2 Open-Loop and Closed-Loop Control Systems

Before writing a single transfer function, the most fundamental architectural choice in control engineering is whether the controller **looks at the output** (closed-loop) or **acts blindly from calibration** (open-loop).

![Figure 1.2](./assets/Figure-1.2.png)
> *Figure 1.2: Block-diagram comparison of (a) an open-loop control system with no feedback measurement path and (b) a closed-loop negative-feedback control system showing error detector, controller/actuator, plant $G(s)$, disturbance $D(s)$, and feedback sensor $H(s)$.*

### 1.2.1 Open-loop control architecture, advantages, and limitations

In an **open-loop (non-feedback) control system**, the control action $u(t)$ is determined solely by the reference input $r(t)$ and pre-calibrated system settings; the actual output $c(t)$ is **not measured** or fed back to modify the input:

$$C(s) = G_c(s)\, G_p(s)\, R(s) = G(s)\, R(s)$$

* **Intuition:** A timed bread toaster or a washing machine running a fixed wash-rinse-spin schedule runs the exact same duration whether the bread burns or the clothes remain dirty.
* **Advantages:** Simple hardware, low cost, easy maintenance, inherently stable (provided the plant itself is stable), and immune to sensor noise.
* **Limitations:** Completely unable to correct for external disturbances $D(s)$ or drift in plant parameters $G_p(s)$; relies entirely on accurate periodic recalibration.

### 1.2.2 Closed-loop (feedback) control architecture and core components

In a **closed-loop (feedback) control system**, a sensor $H(s)$ continuously measures the controlled output $C(s)$ and feeds it back to a **summing junction (error detector)** to generate an actuating error $E(s) = R(s) - H(s)C(s)$. The controller drives the actuator and plant in a direction that reduces $E(s)$ toward zero.

Applying block algebra to the standard negative-feedback loop with forward gain $G(s)$ and feedback gain $H(s)$:

$$E(s) = R(s) - H(s)C(s), \qquad C(s) = G(s)E(s)$$

Substituting $E(s)$ into $C(s)$:

$$C(s) = G(s)\bigl[R(s) - H(s)C(s)\bigr] \implies C(s)\bigl[1 + G(s)H(s)\bigr] = G(s)R(s)$$

Solving for the **closed-loop transfer function** $T(s)$:

$$T(s) = \frac{C(s)}{R(s)} = \frac{G(s)}{1 + G(s)H(s)}$$

Here, $L(s) = G(s)H(s)$ is the **open-loop transfer function (loop gain)**, and $1 + G(s)H(s) = 0$ is the **closed-loop characteristic equation**.

### 1.2.3 Positive feedback vs. negative feedback

* **Negative Feedback ($E = R - HC$):** Subtracts the measured output from the reference, yielding $T(s) = \frac{G(s)}{1 + G(s)H(s)}$. It is self-correcting—if the output drifts too high, the error shrinks and reduces the drive—making it the universal foundation of **control regulators and amplifiers**.
* **Positive Feedback ($E = R + HC$):** Adds the measured output to the reference, yielding $T(s) = \frac{G(s)}{1 - G(s)H(s)}$. When $G(s)H(s) = +1$, the denominator vanishes and the system sustains self-oscillation (the Barkhausen criterion for **oscillators** and regenerative Schmitt triggers), which causes runaway instability in standard regulation loops.

### 1.2.4 Detailed comparison of open-loop and closed-loop systems

| Criterion | Open-Loop Control System | Closed-Loop (Negative-Feedback) System |
| :--- | :--- | :--- |
| **Feedback Path** | Absent | Present via sensor/transducer $H(s)$ |
| **Accuracy** | Low; depends strictly on calibration | High; continuously corrects actuating error |
| **Disturbance Rejection** | None; disturbances appear directly at output | Strong; attenuated by loop gain $1 + G(s)H(s)$ |
| **Parameter Sensitivity** | High ($S_G^T = 1$) | Low ($S_G^T = \frac{1}{1 + GH} \ll 1$ for large $GH$) |
| **Stability** | Stable if individual blocks are stable | Can become unstable if loop gain/phase lag is excessive |
| **Bandwidth & Speed** | Narrower; governed solely by plant poles | Wider bandwidth and faster effective time constant |
| **Complexity & Cost** | Simple, inexpensive, no sensor needed | Higher cost, needs precision sensor, vulnerable to sensor noise |

---

## 1.3 Effects of Feedback

Adding negative feedback is never "free"—every benefit comes with a precise mathematical transformation of gain, sensitivity, disturbance attenuation, bandwidth, and stability. All five effects follow directly from the factor $1 + G(s)H(s)$ (often called the **return difference**).

![Figure 1.3](./assets/Figure-1.3.png)
> *Figure 1.3: Multi-input closed-loop control block diagram explicitly showing reference input $R(s)$, forward controller $G_1(s)$, plant $G_2(s)$, load disturbance $D(s)$ entering between $G_1$ and $G_2$, and measurement sensor noise $N(s)$ entering the feedback path $H(s)$.*

### 1.3.1 Effect of feedback on overall system gain

Without feedback, the overall gain from $R(s)$ to $C(s)$ is simply $G(s)$. With negative feedback $H(s)$, the gain drops by the return difference factor $1 + G(s)H(s)$:

$$T(s) = \frac{G(s)}{1 + G(s)H(s)}$$

When the loop gain is very large ($|G(s)H(s)| \gg 1$):

$$T(s) \approx \frac{G(s)}{G(s)H(s)} = \frac{1}{H(s)}$$

> [!important] Key Fact
> **Trading Excess Gain for Precision:** When $|G(s)H(s)| \gg 1$, the closed-loop transfer function becomes almost completely **independent of the forward plant $G(s)$** and depends strictly on the inverse of the feedback sensor $1/H(s)$. Engineers therefore use inexpensive, high-gain, variable-parameter power stages in $G(s)$ paired with a stable, precision, passive or low-power sensor in $H(s)$.

### 1.3.2 Sensitivity of closed-loop transfer function to forward-path and feedback-path parameter variations

**Bode Sensitivity** ($S_A^T$) measures the fractional (percentage) change in the overall transfer function $T$ caused by a fractional change in any parameter $A$:

$$S_A^T \equiv \lim_{\Delta A \to 0} \frac{\Delta T / T}{\Delta A / A} = \frac{\partial T}{\partial A} \cdot \frac{A}{T} = \frac{\partial \ln T}{\partial \ln A}$$

1. **Open-Loop Sensitivity ($T_{\text{OL}} = G$):**
   $$S_G^{T_{\text{OL}}} = \frac{\partial G}{\partial G} \cdot \frac{G}{G} = 1$$
   A $10\%$ drift in the plant causes a full $10\%$ error at the output.

2. **Closed-Loop Sensitivity to Forward Path $G$:**
   Differentiating $T = \frac{G}{1 + GH}$ with respect to $G$:
   $$\frac{\partial T}{\partial G} = \frac{(1 + GH)(1) - G(H)}{(1 + GH)^2} = \frac{1}{(1 + GH)^2}$$
   Multiplying by $\frac{G}{T} = 1 + GH$:
   $$S_G^T = \frac{\partial T}{\partial G} \cdot \frac{G}{T} = \frac{1}{(1 + GH)^2} \cdot (1 + GH) = \frac{1}{1 + GH}$$
   For $|1 + GH| \gg 1$, forward-path parameter sensitivity is drastically reduced ($|S_G^T| \ll 1$).

3. **Closed-Loop Sensitivity to Feedback Sensor $H$:**
   Differentiating $T = \frac{G}{1 + GH}$ with respect to $H$:
   $$\frac{\partial T}{\partial H} = \frac{-G^2}{(1 + GH)^2}$$
   Multiplying by $\frac{H}{T} = \frac{H(1 + GH)}{G}$:
   $$S_H^T = \frac{\partial T}{\partial H} \cdot \frac{H}{T} = \frac{-G^2}{(1 + GH)^2} \cdot \frac{H(1 + GH)}{G} = \frac{-GH}{1 + GH}$$
   When $|GH| \gg 1$, $S_H^T \to -1$.

> [!warning] Common Pitfall
> Negative feedback **protects against variations in the forward path $G(s)$**, but offers **zero protection against drift or calibration error in the feedback sensor $H(s)$** ($|S_H^T| \approx 1$). A faulty sensor fools the controller into faithfully tracking the wrong value!

### 1.3.3 Effect of feedback on external disturbances and sensor noise

Consider the general closed-loop system in Figure 1.3 with controller $G_1(s)$, plant $G_2(s)$, load disturbance $D(s)$ entering between $G_1$ and $G_2$, and sensor noise $N(s)$ added at the feedback sensor $H(s)$. By linear superposition:

$$C(s) = G_2(s)\Bigl[D(s) + G_1(s)\bigl(R(s) - H(s)C(s) - N(s)\bigr)\Bigr]$$

Collecting all $C(s)$ terms on the left-hand side:

$$C(s)\bigl[1 + G_1(s)G_2(s)H(s)\bigr] = G_1(s)G_2(s)R(s) + G_2(s)D(s) - G_1(s)G_2(s)N(s)$$

Dividing by $1 + G_1(s)G_2(s)H(s)$ yields the exact three-input response:

$$C(s) = \underbrace{\frac{G_1 G_2}{1 + G_1 G_2 H}}_{T_R(s)} R(s) + \underbrace{\frac{G_2}{1 + G_1 G_2 H}}_{T_D(s)} D(s) - \underbrace{\frac{G_1 G_2}{1 + G_1 G_2 H}}_{T_N(s)} N(s)$$

Comparing the disturbance and noise transfer functions reveals the central design conflict of feedback control:

1. **Disturbance Rejection:** For $|G_1 G_2 H| \gg 1$,
   $$\left.\frac{C(s)}{D(s)}\right|_{R=N=0} = \frac{G_2}{1 + G_1 G_2 H} \approx \frac{1}{G_1 H}$$
   Making the **pre-disturbance controller gain $G_1(s)$ large** strongly suppresses load disturbances $D(s)$.
2. **Sensor Noise Vulnerability:** For $|G_1 G_2 H| \gg 1$,
   $$\left.\frac{C(s)}{N(s)}\right|_{R=D=0} = \frac{-G_1 G_2}{1 + G_1 G_2 H} \approx -\frac{1}{H}$$
   Sensor noise $N(s)$ is **not attenuated** by loop gain—it passes straight through to the output with the exact same gain magnitude as the reference signal!
3. **The Fundamental Sensitivity Identity (Waterbed Constraint):** Defining the **Sensitivity Function** $S(s)$ and **Complementary Sensitivity Function** $T(s)$ for unity feedback ($H=1$, $L = G_1 G_2$):
   $$S(s) \equiv \frac{1}{1 + L(s)}, \qquad T(s) \equiv \frac{L(s)}{1 + L(s)} \implies S(s) + T(s) = 1 \quad \forall s$$
   You cannot make both $S(j\omega)$ (disturbance rejection) and $T(j\omega)$ (sensor noise attenuation) small at the **same frequency**! Practical controllers solve this by separating frequency bands: keeping $|L(j\omega)| \gg 1$ at **low frequencies** (where references and load disturbances live) and rolling off $|L(j\omega)| \ll 1$ at **high frequencies** (where sensor measurement noise dominates).

![Figure 1.4](./assets/Figure-1.4.png)
> *Figure 1.4: Frequency-band separation of loop gain $|L(j\omega)|$, sensitivity $|S(j\omega)|$, and complementary sensitivity $|T(j\omega)|$: high loop gain at low frequencies rejects disturbances ($|S| \ll 1$), while low loop gain at high frequencies rejects sensor noise ($|T| \ll 1$).*

### 1.3.4 Effect of feedback on transient response, time constant, and bandwidth

Consider a first-order open-loop plant with DC gain $K$, pole at $s = -a$, time constant $\tau_{\text{OL}} = 1/a$, and $-3\text{ dB}$ bandwidth $\omega_{\text{BW,OL}} = a$:

$$G(s) = \frac{K}{s + a} = \frac{K/a}{1 + s\tau_{\text{OL}}}$$

Closing a negative feedback loop with constant feedback factor $H$ gives:

$$T(s) = \frac{G(s)}{1 + G(s)H} = \frac{\dfrac{K}{s + a}}{1 + \dfrac{KH}{s + a}} = \frac{K}{s + (a + KH)}$$

Compare the open-loop and closed-loop dynamic parameters directly:

* **Closed-Loop Pole:** Shifts leftward from $s = -a$ to $s = -(a + KH)$ (farther into the stable Left-Half Plane).
* **Closed-Loop Time Constant:** Shrinks by the factor $(1 + \frac{KH}{a})$:
  $$\tau_{\text{CL}} = \frac{1}{a + KH} = \frac{\tau_{\text{OL}}}{1 + G(0)H} < \tau_{\text{OL}}$$
  The system responds **faster**.
* **Closed-Loop Bandwidth:** Expands by the exact same factor:
  $$\omega_{\text{BW,CL}} = a + KH = \omega_{\text{BW,OL}}\bigl(1 + G(0)H\bigr) > \omega_{\text{BW,OL}}$$
* **Gain-Bandwidth Conservation:** Note that $\text{DC Gain} \times \text{Bandwidth} = \left(\frac{K}{a + KH}\right)(a + KH) = K$, which equals the open-loop gain-bandwidth product $\left(\frac{K}{a}\right)(a) = K$. Negative feedback exchanges excess DC gain for proportional **speed and bandwidth**.

![Figure 1.5](./assets/Figure-1.5.png)
> *Figure 1.5: Effect of negative feedback on a first-order plant: (a) leftward migration of the pole from $-a$ to $-(a+KH)$ in the $s$-plane, (b) faster step response with reduced time constant $\tau_{\text{CL}}$, and (c) lower DC magnitude with proportionally wider $-3\text{ dB}$ bandwidth $\omega_{\text{BW,CL}}$.*

### 1.3.5 Effect of feedback on stability and nonlinearity

* **Stability (Double-Edged Sword):**
  * Negative feedback can **stabilize an inherently unstable plant** (for instance, an inverted pendulum or an open-loop pole at $s = +a$ stabilized when $KH > a$ so the closed-loop pole $a - KH < 0$).
  * Conversely, in **higher-order systems** (order $\ge 3$ or systems with time delay), excessive loop gain $K$ can accumulate $180^\circ$ of phase lag inside $G(j\omega)H(j\omega)$, effectively flipping negative feedback into **positive feedback** at the phase-crossover frequency and driving a stable open-loop plant into violent oscillation or instability!
* **Linearization of Nonlinear Plants:** If a forward actuator exhibits smooth static nonlinearity or distortion (saturation curvature, dead-zone softening), high negative feedback forces the output to follow $R/H$ closely across the linear operating range, reducing harmonic distortion by approximately $(1 + GH)$—provided the actuator does not hard-saturate.

---

## 1.4 Classification of Control Systems

Engineers classify control systems along six orthogonal axes because each class determines which mathematical tools (Laplace, Z-transform, state-space, or nonlinear phase-plane analysis) are valid.

```mermaid
flowchart TD
    CS["Control Systems Taxonomy"]
    CS --> A["Linearity"]
    CS --> B["Time Behavior"]
    CS --> C["Signal Domain"]
    CS --> D["I/O Dimensionality"]
    CS --> E["Control Objective"]
    A --> A1["Linear: Superposition holds"]
    A --> A2["Nonlinear: Saturation, friction"]
    B --> B1["Time-Invariant: Constant params"]
    B --> B2["Time-Varying: e.g. Rocket mass"]
    C --> C1["Continuous-Time: s-domain"]
    C --> C2["Discrete-Time / Sampled: z-domain"]
    D --> D1["SISO: Transfer function"]
    D --> D2["MIMO: State-space matrices"]
    E --> E1["Regulator: Constant setpoint"]
    E --> E2["Servomechanism: Moving target"]
```

### 1.4.1 Linear vs. nonlinear systems and principle of superposition

A system with operator $\mathcal{T}\{\cdot\}$ is **linear** if and only if it satisfies the **Principle of Superposition**, which combines two properties for any inputs $r_1(t), r_2(t)$ and arbitrary scalars $\alpha, \beta$:

1. **Additivity:** $\mathcal{T}\{r_1(t) + r_2(t)\} = \mathcal{T}\{r_1(t)\} + \mathcal{T}\{r_2(t)\}$
2. **Homogeneity (Scaling):** $\mathcal{T}\{\alpha r_1(t)\} = \alpha\,\mathcal{T}\{r_1(t)\}$

Combined:
$$\mathcal{T}\{\alpha r_1(t) + \beta r_2(t)\} = \alpha\,\mathcal{T}\{r_1(t)\} + \beta\,\mathcal{T}\{r_2(t)\}$$

Every real physical system is strictly **nonlinear** over wide ranges (actuator saturation, gear backlash, Coulomb friction, quadratic aerodynamic drag), but behaves approximately **linearly** for small excursions around a steady operating point—making linear control theory the primary design engine.

### 1.4.2 Time-invariant vs. time-varying systems

* **Time-Invariant (Stationary) System:** Its physical parameters do not change with time; shifting the input by $t_0$ produces the exact same output shifted by $t_0$:
  $$r(t) \to c(t) \implies r(t - t_0) \to c(t - t_0) \quad \forall t_0$$
  Governing differential equations have **constant coefficients**.
* **Time-Varying System:** One or more parameters explicitly depend on time (e.g., a launch rocket whose mass $m(t)$ decreases rapidly as propellant burns). Governing differential equations have time-dependent coefficients $a_k(t)$.

### 1.4.3 Continuous-time vs. discrete-time (sampled-data) systems

* **Continuous-Time Control System:** All signals are continuous functions of continuous time $t$, governed by differential equations and analyzed via the **Laplace transform ($s$-domain)**.
* **Discrete-Time / Sampled-Data Control System:** Signals at one or more points exist as sequences of numerical samples $r[k] = r(kT)$ spaced by sampling period $T$ (typical of microcontroller/DSP digital loops with ADC and DAC/ZOH), governed by difference equations and analyzed via the **Z-transform ($z$-domain)**.

### 1.4.4 SISO vs. MIMO systems

* **Single-Input Single-Output (SISO):** One reference input and one controlled output; fully described by a scalar transfer function $T(s)$.
* **Multi-Input Multi-Output (MIMO):** Multiple coupled inputs and outputs (e.g., an aircraft's pitch, roll, yaw, and thrust channels, or a multi-joint robot arm); described by a transfer function matrix $\mathbf{G}(s)$ or state-space matrices $(\mathbf{A}, \mathbf{B}, \mathbf{C}, \mathbf{D})$.

### 1.4.5 Deterministic vs. stochastic, causal vs. non-causal, lumped vs. distributed systems

* **Deterministic vs. Stochastic:** A deterministic system produces a predictable, repeatable response to a given input; a stochastic system is subject to random noise or uncertain parameters described probabilistically.
* **Causal vs. Non-Causal:** Every physically realizable real-time control system is **causal**—its output at time $t_0$ depends only on inputs for $t \le t_0$ (never on future inputs).
* **Lumped-Parameter vs. Distributed-Parameter:** Lumped systems concentrate energy storage into discrete elements described by **Ordinary Differential Equations (ODEs)**; distributed systems (transmission lines, flexible beams, thermal diffusion along a rod) depend on both space and time and obey **Partial Differential Equations (PDEs)**.

### 1.4.6 Regulators vs. servomechanisms (tracking systems)

* **Regulator System:** The reference input $r(t) = R_0$ is **constant** (or piecewise constant); the primary task is **rejecting external disturbances** (e.g., voltage regulator, room thermostat, generator frequency control).
* **Servomechanism (Tracking System):** The reference input $r(t)$ varies continuously with time, and the primary task is making a physical output (typically mechanical position, velocity, or acceleration) **track the moving command accurately** (e.g., radar dish tracking an aircraft, CNC milling head, missile seeker).

---

## 1.5 Control System Design Objectives and Performance Trade-Offs

Every control design problem reduces to balancing competing physical requirements using a controller $G_c(s)$ that shapes the loop gain $L(s) = G_c(s)G_p(s)H(s)$.

![Figure 1.6](./assets/Figure-1.6.png)
> *Figure 1.6: Canonical unit-step response of a feedback control system highlighting the three core classical design pillars: (1) absolute and relative stability (decaying envelope), (2) transient speed and overshoot ($t_r, t_p, M_p, t_s$), and (3) steady-state accuracy ($e_{ss}$).*

### 1.5.1 Transient response, steady-state accuracy, and stability

1. **Stability (Non-Negotiable Requirement):** The closed-loop response to any bounded input or initial perturbation must remain bounded and decay cleanly to equilibrium (all closed-loop poles strictly in the open Left-Half $s$-Plane), with adequate **relative stability** (gain and phase margins) so small modeling errors never trigger oscillations.
2. **Transient Response:** Specifies *how fast and how smoothly* the output moves from its initial state to the new reference—characterized by rise time $t_r$, peak overshoot $\%M_p$, and settling time $t_s$.
3. **Steady-State Accuracy:** Specifies *how closely* the output matches the reference once transients die out—quantified by the steady-state error $e_{ss} = \lim_{t \to \infty} e(t)$ for step, ramp, and parabolic commands.

### 1.5.2 Robustness, actuator saturation, and sensor noise trade-offs

```mermaid
flowchart LR
    G["Increase Loop Gain K"] --> B1["Faster Response and Lower Steady-State Error"]
    G --> B2["Stronger Disturbance Rejection"]
    G --> R1["Smaller Stability Margin and Higher Overshoot"]
    G --> R2["Higher Actuator Effort and Saturation Risk"]
    G --> R3["Wider Bandwidth Passing High-Frequency Sensor Noise"]
```

* **Robustness:** A real plant's parameters drift with temperature, payload mass, and wear. A robust controller maintains stability and acceptable performance across the full uncertainty envelope, not just at the nominal textbook model.
* **Actuator Saturation:** Demanding an unrealistically fast rise time requires enormous control effort $u(t) = G_c(s)E(s)$. Real motors, valves, and op-amps have hard voltage/torque limits; pushing them into saturation breaks linearity and can trigger **integrator windup** or instability.
* **Sensor Noise vs. Speed:** Expanding closed-loop bandwidth $\omega_{\text{BW}}$ speeds up tracking and rejects wider-band disturbances, but simultaneously admits more high-frequency measurement noise $N(s)$ directly into the actuator and output (the $S + T = 1$ trade-off).

> [!tip] Tip
> Keep a simple mental compass throughout all 14 chapters of Control Systems: **high gain at low frequency** buys accuracy and disturbance rejection, **gentle phase slope around crossover** buys stability and smooth transients, and **rapid roll-off at high frequency** blocks sensor noise and unmodeled high-frequency plant resonances.

---

[[INDEX|← Syllabus]] | [[INDEX|← Previous]] | [[02-Mathematical-Modeling-of-Physical-Systems|Next →]] | [[CHEATSHEET|Cheat Sheet]]
