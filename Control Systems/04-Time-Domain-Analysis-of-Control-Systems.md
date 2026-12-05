---
subject: "Control Systems"
topic: 4
status: complete
tags:
  - ec
  - control-systems
---

[[INDEX|← Syllabus]] | [[03-Block-Diagram-Reduction-and-Signal-Flow-Graphs|← Previous]] | [[05-Steady-State-Error-and-Static-Error-Constants|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# 4. Time-Domain Analysis of Control Systems

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see an image link `![Figure X.Y](./assets/Figure-X.Y.png)` followed by an italic caption. Drop the matching image file into `assets/` and it will render automatically.

---

```mermaid
mindmap
  root((Time-Domain Analysis of Control Systems))
    Standard Test Signals
      Impulse Step Ramp Parabolic
      Transient vs Steady-State
      Natural vs Forced Response
    First-Order Systems
      Time Constant tau
      Impulse Step and Ramp Responses
      Derivative-Integral Linkage
    Second-Order Prototype
      Natural Frequency omega_n and Damping Ratio zeta
      Undamped Underdamped Critically Overdamped
      Step and Impulse Derivations
      s-Plane Constant Parameter Loci
    Transient Specifications
      Delay Time t_d and Rise Time t_r
      Peak Time t_p and Overshoot M_p
      Settling Time t_s for 2 and 5 Percent Bands
    Higher-Order and Pole-Zero Effects
      Dominant Pole Approximation
      Adding Poles vs LHP Zeros vs RHP Zeros
    Transient Feedback Improvements
      Tachometer Rate Feedback
      PD Error Control
```

---

## 4.1 Standard Test Signals and Response Decomposition

Imagine testing a car's shock absorbers. You do not need to drive over every pothole in the world—hitting a single sharp speed bump (an **impulse**) or driving up onto a raised curb (a **step**) immediately exposes whether the suspension feels sluggish, crisp, or bouncy. Control engineers test dynamic systems in the exact same way using four mathematical **standard test signals**.

### 4.1.1 Unit impulse, unit step, unit ramp, and unit parabolic inputs

| Test Signal | Time-Domain Expression ($t \ge 0$) | Laplace Transform $R(s)$ | Physical Meaning |
| :--- | :--- | :---: | :--- |
| **Unit Impulse** | $\delta(t)$ | $1$ | Sudden shock / instantaneous energy burst |
| **Unit Step** | $u(t) = 1$ | $\dfrac{1}{s}$ | Sudden constant setpoint change (position) |
| **Unit Ramp** | $r(t) = t\, u(t)$ | $\dfrac{1}{s^2}$ | Constant-velocity target tracking |
| **Unit Parabolic** | $p(t) = \dfrac{1}{2} t^2 u(t)$ | $\dfrac{1}{s^3}$ | Constant-acceleration target tracking |

Notice that each successive test signal is the exact **time integral** of the previous one:
$$\delta(t) \xrightarrow{\int} u(t) \xrightarrow{\int} t\,u(t) \xrightarrow{\int} \frac{1}{2}t^2 u(t)$$

![Figure 4.1](./assets/Figure-4.1.png)
> *Figure 4.1: The four standard control test inputs—unit impulse $\delta(t)$, unit step $u(t)$, unit ramp $t\,u(t)$, and unit parabolic $\frac{1}{2}t^2 u(t)$—arranged along their derivative/integral hierarchy.*

### 4.1.2 Physical rationale for choosing test signals

Real command trajectories are unknown in advance, yet every realistic maneuver is well approximated by a combination of sudden jumps (steps), steady slews (ramps), and accelerating arcs (parabolas). Moreover, the unit step $u(t)$ is the **harshest bounded command** (infinite derivative at $t = 0$), so a system that handles a step smoothly without excessive overshoot handles gentler real-world commands cleanly.

### 4.1.3 Transient response vs. steady-state response

The complete time response $c(t)$ of any stable control system splits cleanly into two parts:

$$c(t) = c_{\text{tr}}(t) + c_{\text{ss}}(t)$$

* **Transient Response ($c_{\text{tr}}(t)$):** The portion of the response that goes from the initial state to the final state and **decays to zero as $t \to \infty$** ($\lim_{t \to \infty} c_{\text{tr}}(t) = 0$) in any stable system.
* **Steady-State Response ($c_{\text{ss}}(t)$):** The portion of the response that persists as $t \to \infty$ after all transients have vanished.

### 4.1.4 Natural response vs. forced response and pole-location intuition

Via partial-fraction expansion of $C(s) = T(s)R(s)$:

* **Natural Response:** Generated exclusively by the **poles of the system $T(s)$** (roots of the characteristic equation). A pole at $s = -\sigma \pm j\omega_d$ produces a mode $e^{-\sigma t}\cos(\omega_d t + \phi)$—its real part $-\sigma$ controls **decay rate** (farther left = faster decay), and its imaginary part $\omega_d$ controls **oscillation frequency**.
* **Forced Response:** Generated exclusively by the **poles of the input $R(s)$** (for example, the $1/s$ pole of a step produces the constant forced steady-state value).

---

## 4.2 Time Response of First-Order Systems

A **first-order system** has a single energy-storage element (one RC stage, one thermal mass, or one DC motor velocity lag) and **never oscillates**—it simply glides exponentially toward its target.

### 4.2.1 Standard first-order transfer function and time constant ($\tau$)

The canonical unity-DC-gain first-order transfer function is:

$$T(s) = \frac{C(s)}{R(s)} = \frac{1}{\tau s + 1} = \frac{1/\tau}{s + 1/\tau}$$

It has a single real pole at $s = -1/\tau$, where $\tau > 0$ is the **time constant** (units: seconds). Physically, $\tau$ measures the inertia/sluggishness of the system—a smaller $\tau$ means a faster pole farther to the left in the $s$-plane.

### 4.2.2 Unit impulse response of a first-order system

For $R(s) = 1$:

$$C(s) = \frac{1/\tau}{s + 1/\tau} \implies c(t) = \frac{1}{\tau} e^{-t/\tau}\, u(t)$$

The response starts instantaneously at $1/\tau$ and decays monotonically to zero with total area $\int_0^\infty c(t)\,dt = 1$.

### 4.2.3 Unit step response: initial slope, $63.2\%$ point, and settling behavior

For $R(s) = 1/s$:

$$C(s) = \frac{1}{s(\tau s + 1)} = \frac{1}{s} - \frac{\tau}{\tau s + 1} = \frac{1}{s} - \frac{1}{s + 1/\tau}$$

Taking the inverse Laplace transform:

$$c(t) = \left(1 - e^{-t/\tau}\right) u(t)$$

Key geometric milestones for a first-order unit step response:

* **Initial Slope at $t = 0^+$:** $\left.\frac{dc}{dt}\right|_{t=0^+} = \frac{1}{\tau}$. A tangent line drawn at the origin reaches the final value $1$ in exactly one time constant $t = \tau$!
* **At $t = \tau$:** $c(\tau) = 1 - e^{-1} \approx 0.632$ ($63.2\%$ of final value).
* **At $t = 2\tau$:** $c(2\tau) = 1 - e^{-2} \approx 0.865$ ($86.5\%$).
* **At $t = 3\tau$:** $c(3\tau) = 1 - e^{-3} \approx 0.950$ ($95\%$, defining the $5\%$ settling time $t_s \approx 3\tau$).
* **At $t = 4\tau$:** $c(4\tau) = 1 - e^{-4} \approx 0.982$ ($98.2\%$, defining the $2\%$ settling time $t_s \approx 4\tau$).
* **Rise Time ($10\% \to 90\%$):** $t_r = \tau\ln(0.9) - \tau\ln(0.1) = \tau\ln(9) \approx 2.2\tau$.

![Figure 4.2](./assets/Figure-4.2.png)
> *Figure 4.2: First-order system unit-step response $c(t) = 1 - e^{-t/\tau}$ showing the initial tangent line of slope $1/\tau$ intersecting $c = 1$ at $t = \tau$, the $63.2\%$ milestone at $t = \tau$, and the $95\%$ ($3\tau$) and $98.2\%$ ($4\tau$) settling points.*

### 4.2.4 Unit ramp response and steady-state tracking lag

For $R(s) = 1/s^2$:

$$C(s) = \frac{1}{s^2(\tau s + 1)} = \frac{1}{s^2} - \frac{\tau}{s} + \frac{\tau}{s + 1/\tau}$$

Inverting to the time domain:

$$c(t) = \left(t - \tau + \tau e^{-t/\tau}\right) u(t)$$

As $t \to \infty$, the exponential decays to zero, leaving a **constant steady-state tracking error** equal to the time constant:

$$e(t) = r(t) - c(t) = \tau\left(1 - e^{-t/\tau}\right) \implies e_{ss} = \lim_{t \to \infty} e(t) = \tau$$

### 4.2.5 Relationship between impulse, step, and ramp responses of LTI systems

Because differentiation and integration commute with any LTI operator:

$$c_{\text{impulse}}(t) = \frac{d}{dt} c_{\text{step}}(t), \qquad c_{\text{step}}(t) = \frac{d}{dt} c_{\text{ramp}}(t)$$

Verify directly above: $\frac{d}{dt}(t - \tau + \tau e^{-t/\tau}) = 1 - e^{-t/\tau}$, and $\frac{d}{dt}(1 - e^{-t/\tau}) = \frac{1}{\tau}e^{-t/\tau}$!

---

## 4.3 Time Response of Second-Order Systems

A **second-order system** has **two** energy-storage elements (such as a mass and a spring, or an inductor and a capacitor) that can trade energy back and forth—making oscillation possible. Even high-order industrial systems are routinely approximated by a **prototype second-order system**, making this section the single most heavily tested foundation in classical control!

### 4.3.1 Standard prototype second-order transfer function ($\omega_n$ and $\zeta$)

Consider a unity-feedback open-loop plant $G(s) = \frac{\omega_n^2}{s(s + 2\zeta\omega_n)}$. Closing the unity negative-feedback loop produces the **standard prototype second-order transfer function**:

$$T(s) = \frac{C(s)}{R(s)} = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$$

The characteristic equation is $s^2 + 2\zeta\omega_n s + \omega_n^2 = 0$, whose closed-loop poles are:

$$s_{1,2} = -\zeta\omega_n \pm \omega_n\sqrt{\zeta^2 - 1} = -\sigma \pm j\omega_d \quad (\text{for } 0 \le \zeta < 1)$$

where:
* **Attenuation (Decay Rate):** $\sigma = \zeta\omega_n$
* **Damped Natural Frequency:** $\omega_d = \omega_n\sqrt{1 - \zeta^2}$

### 4.3.2 Physical meaning of damping ratio ($\zeta$) and natural frequency ($\omega_n$)

* **Undamped Natural Frequency ($\omega_n$, $\text{rad/s}$):** The frequency at which the system would oscillate forever if all friction/damping were removed ($\zeta = 0$). It is the **radial distance** of the complex poles from the $s$-plane origin: $|s_{1,2}| = \sqrt{\sigma^2 + \omega_d^2} = \omega_n$.
* **Damping Ratio ($\zeta$, dimensionless):** The ratio of actual damping to critical damping:
  $$\zeta = \frac{\text{Actual Damping}}{\text{Critical Damping}} = \cos\theta$$
  where $\theta$ is the angle of the complex pole vector measured from the negative real axis ($\sigma = \omega_n\cos\theta$, $\omega_d = \omega_n\sin\theta$). Physically, $\zeta$ controls the **shape (bounciness)** of the response, while $\omega_n$ scales the **time axis (speed)**.

### 4.3.3 Classification of pole locations and step responses: undamped ($\zeta = 0$), underdamped ($0 < \zeta < 1$), critically damped ($\zeta = 1$), overdamped ($\zeta > 1$), and negatively damped ($\zeta < 0$)

| Damping Regime | Range of $\zeta$ | Closed-Loop Poles $s_{1,2}$ | Unit-Step Response Behavior |
| :--- | :---: | :--- | :--- |
| **Undamped** | $\zeta = 0$ | $\pm j\omega_n$ (purely imaginary) | Sustained oscillation $1 - \cos(\omega_n t)$ (marginally stable) |
| **Underdamped** | $0 < \zeta < 1$ | $-\zeta\omega_n \pm j\omega_n\sqrt{1-\zeta^2}$ (complex conjugate LHP) | Fast rise with decaying sinusoidal overshoot |
| **Critically Damped** | $\zeta = 1$ | $-\omega_n, -\omega_n$ (repeated real LHP) | Fastest possible non-oscillatory response: $1 - (1 + \omega_n t)e^{-\omega_n t}$ |
| **Overdamped** | $\zeta > 1$ | $-\zeta\omega_n \pm \omega_n\sqrt{\zeta^2-1}$ (two distinct real LHP) | Sluggish, monotonic dual-exponential rise without overshoot |
| **Negatively Damped** | $\zeta < 0$ | Positive real part (RHP) | Exponentially growing oscillation / runaway (**unstable**) |

![Figure 4.3](./assets/Figure-4.3.png)
> *Figure 4.3: Family of prototype second-order unit-step responses $c(t)$ plotted against normalized time $\omega_n t$ for $\zeta = 0, 0.2, 0.4, 0.707, 1.0,$ and $2.0$, side-by-side with the corresponding pole trajectory in the $s$-plane.*

### 4.3.4 Complete derivation of underdamped unit step response and damped frequency ($\omega_d$)

For $0 < \zeta < 1$ and $R(s) = 1/s$:

$$C(s) = \frac{\omega_n^2}{s(s^2 + 2\zeta\omega_n s + \omega_n^2)}$$

Expanding into partial fractions:

$$C(s) = \frac{1}{s} - \frac{s + 2\zeta\omega_n}{s^2 + 2\zeta\omega_n s + \omega_n^2}$$

Completing the square in the denominator, $s^2 + 2\zeta\omega_n s + \omega_n^2 = (s + \zeta\omega_n)^2 + \omega_d^2$ where $\omega_d = \omega_n\sqrt{1 - \zeta^2}$, and splitting the numerator to match Laplace cosine and sine forms:

$$C(s) = \frac{1}{s} - \frac{s + \zeta\omega_n}{(s + \zeta\omega_n)^2 + \omega_d^2} - \frac{\zeta}{\sqrt{1 - \zeta^2}} \cdot \frac{\omega_d}{(s + \zeta\omega_n)^2 + \omega_d^2}$$

Taking the inverse Laplace transform term by term:

$$c(t) = 1 - e^{-\zeta\omega_n t}\left(\cos\omega_d t + \frac{\zeta}{\sqrt{1 - \zeta^2}}\sin\omega_d t\right), \qquad t \ge 0$$

Now let $\cos\theta = \zeta$ and $\sin\theta = \sqrt{1 - \zeta^2}$ (so $\theta = \cos^{-1}\zeta = \tan^{-1}\frac{\sqrt{1-\zeta^2}}{\zeta}$). Factoring out $\frac{1}{\sqrt{1-\zeta^2}}$ and applying $\sin(\omega_d t + \theta) = \sin\omega_d t\cos\theta + \cos\omega_d t\sin\theta$:

$$c(t) = 1 - \frac{e^{-\zeta\omega_n t}}{\sqrt{1 - \zeta^2}} \sin(\omega_d t + \theta), \qquad \theta = \tan^{-1}\left(\frac{\sqrt{1 - \zeta^2}}{\zeta}\right)$$

Notice the decaying exponential envelope $1 \pm \frac{e^{-\zeta\omega_n t}}{\sqrt{1 - \zeta^2}}$ bounding all oscillations, with time constant $\tau = \frac{1}{\zeta\omega_n} = \frac{1}{\sigma}$!

### 4.3.5 Unit impulse response of an underdamped second-order system

Differentiating the unit step response $c(t)$ (or inverting $T(s) = \frac{\omega_n}{\sqrt{1-\zeta^2}} \cdot \frac{\omega_d}{(s+\zeta\omega_n)^2 + \omega_d^2}$ directly):

$$g(t) = \frac{\omega_n}{\sqrt{1 - \zeta^2}} e^{-\zeta\omega_n t} \sin(\omega_d t)\, u(t)$$

### 4.3.6 Constant-$\sigma$, constant-$\omega_d$, constant-$\omega_n$, and constant-$\zeta$ loci in the $s$-plane

Because the closed-loop poles sit at $s = -\sigma \pm j\omega_d = -\omega_n\cos\theta \pm j\omega_n\sin\theta$:

* **Constant $\sigma = \zeta\omega_n$ (constant settling time $t_s$):** Vertical line at $\operatorname{Re}(s) = -\sigma$.
* **Constant $\omega_d$ (constant peak time $t_p$):** Horizontal lines at $\operatorname{Im}(s) = \pm\omega_d$.
* **Constant $\omega_n$:** Semicircle in the LHP centered at the origin of radius $\omega_n$.
* **Constant $\zeta$ (constant percent overshoot $\%M_p$):** Radial rays from the origin at angles $\pm\theta = \pm\cos^{-1}\zeta$ from the negative real axis.

![Figure 4.4](./assets/Figure-4.4.png)
> *Figure 4.4: Complex $s$-plane geometric map linking closed-loop pole coordinates $(-\sigma, \pm j\omega_d)$ to constant-$\sigma$ vertical lines (settling time), constant-$\omega_d$ horizontal lines (peak time), constant-$\omega_n$ semicircles, and constant-$\zeta$ radial rays (overshoot).*

---

## 4.4 Transient Response Specifications

To turn qualitative words like "fast" and "smooth" into engineering contracts, we define five exact time-domain metrics directly from the underdamped unit-step response.

![Figure 4.5](./assets/Figure-4.5.png)
> *Figure 4.5: Annotated underdamped second-order unit-step response marking delay time $t_d$ ($50\%$), rise time $t_r$ ($0\text{–}100\%$), peak time $t_p$, maximum overshoot $M_p$, decaying envelope $1 \pm \frac{e^{-\zeta\omega_n t}}{\sqrt{1-\zeta^2}}$, and settling time $t_s$ inside the $\pm 2\%$ tolerance band.*

### 4.4.1 Delay time ($t_d$)

The time required for the step response to reach **$50\%$ of its final value** for the very first time ($c(t_d) = 0.5$). There is no closed-form elementary formula, but across $0 < \zeta < 1$ it is accurately approximated by:

$$t_d \approx \frac{1 + 0.7\zeta}{\omega_n}$$

### 4.4.2 Rise time ($t_r$): derivation for underdamped ($0\text{–}100\%$) vs. overdamped ($10\text{–}90\%$) systems

* **Underdamped ($0\text{–}100\%$ rise time):** Time to first cross $c(t_r) = 1$:
  $$1 - \frac{e^{-\zeta\omega_n t_r}}{\sqrt{1 - \zeta^2}}\sin(\omega_d t_r + \theta) = 1 \implies \sin(\omega_d t_r + \theta) = 0$$
  Taking the first positive root $\omega_d t_r + \theta = \pi$:
  $$t_r = \frac{\pi - \theta}{\omega_d} = \frac{\pi - \cos^{-1}\zeta}{\omega_n\sqrt{1 - \zeta^2}} \qquad (\theta \text{ in radians})$$
* **Overdamped / Critically Damped ($10\text{–}90\%$ rise time):** Because the response approaches $1$ asymptotically without ever crossing $1$ in finite time, rise time is defined from $c = 0.1$ to $c = 0.9$.

### 4.4.3 Peak time ($t_p$) and derivation from first derivative

The time required to reach the **first (and largest) overshoot peak**. Setting $\frac{dc}{dt} = 0$ (which equals the unit impulse response $g(t) = 0$!):

$$\frac{dc(t)}{dt} = \frac{\omega_n}{\sqrt{1 - \zeta^2}} e^{-\zeta\omega_n t} \sin(\omega_d t) = 0 \implies \omega_d t = n\pi \quad (n = 1, 2, 3, \dots)$$

Odd integers ($n = 1, 3, 5, \dots$) give maxima (overshoots); even integers ($n = 2, 4, \dots$) give minima (undershoots). For the first peak ($n = 1$):

$$t_p = \frac{\pi}{\omega_d} = \frac{\pi}{\omega_n\sqrt{1 - \zeta^2}}$$

### 4.4.4 Maximum percent overshoot ($\%M_p$) and exact dependence on $\zeta$

Evaluating $c(t)$ at $t = t_p = \pi/\omega_d$:

$$c(t_p) = 1 - \frac{e^{-\zeta\omega_n (\pi/\omega_d)}}{\sqrt{1 - \zeta^2}} \sin(\pi + \theta)$$

Since $\sin(\pi + \theta) = -\sin\theta = -\sqrt{1 - \zeta^2}$, the $\sqrt{1 - \zeta^2}$ factors cancel cleanly!

$$c(t_p) = 1 + e^{-\pi\zeta / \sqrt{1 - \zeta^2}}$$

Therefore, the **maximum percent overshoot** depends **solely on the damping ratio $\zeta$** (completely independent of $\omega_n$!):

$$\%M_p = \frac{c(t_p) - c(\infty)}{c(\infty)} \times 100\% = e^{-\pi\zeta / \sqrt{1 - \zeta^2}} \times 100\%$$

Inverting this relation lets you solve immediately for the required $\zeta$ given an overshoot specification:

$$\zeta = \frac{-\ln(\%M_p / 100)}{\sqrt{\pi^2 + \bigl[\ln(\%M_p / 100)\bigr]^2}}$$

> [!important] Key Fact
> **Benchmark Damping Values Worth Knowing:**
> * $\zeta = 0 \implies \%M_p = 100\%$ (peak reaches $2$).
> * $\zeta = 0.5 \implies \%M_p \approx 16.3\%$.
> * $\zeta = 1/\sqrt{2} \approx 0.707$ (**optimal Butterworth damping**) $\implies \%M_p = e^{-\pi} \times 100\% \approx 4.32\%$.
> * $\zeta \ge 1 \implies \%M_p = 0\%$ (no overshoot).

### 4.4.5 Settling time ($t_s$): envelope derivation for $2\%$ and $5\%$ tolerance bands

**Settling time ($t_s$)** is the time required for $c(t)$ to enter and **stay permanently within** a specified tolerance band ($\pm 2\%$ or $\pm 5\%$) around its final value $1$. Bounding the oscillation using the decaying exponential envelope $e^{-\zeta\omega_n t}$ (for moderate damping $\zeta \lesssim 0.7$, ignoring the minor $\frac{1}{\sqrt{1-\zeta^2}}$ prefactor, or including it for exactness):

* **$\pm 2\%$ Tolerance Band:** $e^{-\zeta\omega_n t_s} \approx 0.02 \implies \zeta\omega_n t_s \approx \ln(50) \approx 3.91 \approx 4$:
  $$t_s \approx \frac{4}{\zeta\omega_n} = \frac{4}{\sigma} = 4\tau \quad (\text{exact envelope: } \frac{-\ln(0.02\sqrt{1-\zeta^2})}{\zeta\omega_n})$$
* **$\pm 5\%$ Tolerance Band:** $e^{-\zeta\omega_n t_s} \approx 0.05 \implies \zeta\omega_n t_s \approx \ln(20) \approx 3.0$:
  $$t_s \approx \frac{3}{\zeta\omega_n} = \frac{3}{\sigma} = 3\tau$$

### 4.4.6 Relationship between pole coordinates ($\sigma, \omega_d, \theta$) and transient specs

| Specification | Formula | Governed Directly By | $s$-Plane Geometric Constraint |
| :--- | :--- | :--- | :--- |
| **Peak Time ($t_p$)** | $\dfrac{\pi}{\omega_d}$ | Imaginary part $\omega_d$ | Poles outside $|\operatorname{Im}(s)| > \pi/t_{p,\max}$ |
| **Settling Time ($t_s$, $2\%$)** | $\dfrac{4}{\sigma}$ | Real part $\sigma = \zeta\omega_n$ | Poles strictly left of $\operatorname{Re}(s) < -4/t_{s,\max}$ |
| **Percent Overshoot ($\%M_p$)** | $100\, e^{-\pi/\tan\theta}$ | Ray angle $\theta = \cos^{-1}\zeta$ | Poles inside wedge $|\angle s - 180^\circ| < \theta_{\max}$ |

---

## 4.5 Higher-Order Systems and Effect of Additional Poles and Zeros

Real control systems rarely have exactly two poles and zero finite zeros. Understanding how extra poles and zeros perturb the prototype second-order response allows engineers to analyze 3rd-, 4th-, and 5th-order plants intuitively.

### 4.5.1 Partial-fraction expansion of higher-order step response

For an $n$-th order stable system with $q$ real poles ($-p_i$) and $r$ complex-conjugate pole pairs ($-\zeta_k\omega_{nk} \pm j\omega_{dk}$), the unit-step response is a linear superposition of all natural modes:

$$c(t) = 1 + \sum_{i=1}^{q} A_i e^{-p_i t} + \sum_{k=1}^{r} B_k e^{-\zeta_k\omega_{nk} t} \sin(\omega_{dk} t + \phi_k)$$

Each residue ($A_i, B_k$) is proportional to the product of distances from that pole to all zeros divided by the product of distances to all other poles. Therefore, a pole lying **very close to a zero** has a tiny residue (nearly canceled!), and a pole lying **far to the left** both decays rapidly and has a small residue.

### 4.5.2 Dominant closed-loop pole approximation and validity criteria

The poles closest to the $j\omega$-axis govern the slowest decaying modes and are called the **dominant closed-loop poles**. A higher-order system may be accurately approximated by its dominant second-order pole pair ($-\zeta\omega_n \pm j\omega_d$) when **all non-dominant poles lie at least $5\times$ to $10\times$ farther to the left** in the $s$-plane:

$$\operatorname{Re}(-p_{\text{non-dom}}) \ge 5\,\zeta\omega_n \quad (\text{and no nearby uncompensated finite zero})$$

### 4.5.3 Effect of adding a closed-loop pole (sluggishness, reduced overshoot)

Consider adding a real LHP closed-loop pole at $s = -p_3$ (normalized with unity DC gain):

$$T(s) = \frac{\omega_n^2}{(s^2 + 2\zeta\omega_n s + \omega_n^2)\left(1 + \dfrac{s}{p_3}\right)}$$

Because multiplying by $\frac{1}{1 + s/p_3}$ passes the second-order step response through an extra low-pass lag filter, **adding a closed-loop pole**:
* **Slows down** the response (increases rise time $t_r$, peak time $t_p$, and settling time $t_s$).
* **Reduces** maximum overshoot $\%M_p$ (smooths out the sharp peak).
* Becomes negligible once $p_3 \ge 5\zeta\omega_n$.

### 4.5.4 Effect of adding a left-half-plane closed-loop zero (faster rise, increased overshoot)

Consider adding a real LHP closed-loop zero at $s = -z$ ($z > 0$):

$$T(s) = \frac{\omega_n^2\left(1 + \dfrac{s}{z}\right)}{s^2 + 2\zeta\omega_n s + \omega_n^2} = T_0(s) + \frac{1}{z}\, s\, T_0(s)$$

Transforming to the time domain shows the physical magic immediately:

$$c(t) = c_0(t) + \frac{1}{z}\,\frac{dc_0(t)}{dt}$$

Because $\frac{dc_0}{dt} > 0$ during the initial upward swing, **adding a left-half-plane closed-loop zero** adds a positive derivative kick that:
* **Speeds up** the initial response (decreases rise time $t_r$ and peak time $t_p$).
* **Increases maximum overshoot $\%M_p$** dramatically as $z$ approaches the dominant poles (even an overdamped system with $\zeta > 1$ can overshoot if it has a close LHP zero!).

### 4.5.5 Effect of adding a right-half-plane (non-minimum-phase) zero (initial undershoot / inverse response)

If the added closed-loop zero sits in the **Right-Half Plane** at $s = +z$ ($z > 0$):

$$T(s) = \frac{\omega_n^2\left(1 - \dfrac{s}{z}\right)}{s^2 + 2\zeta\omega_n s + \omega_n^2} \implies c(t) = c_0(t) - \frac{1}{z}\,\frac{dc_0(t)}{dt}$$

At $t = 0^+$, $c_0(0^+) = 0$ while $\frac{dc_0}{dt} > 0$, so $c(t)$ initially moves in the **negative (wrong) direction** before reversing toward $+1$! This phenomenon is called **initial undershoot (inverse response)** and is the physical signature of **non-minimum-phase** systems (such as hydroelectric turbines, boost DC-DC converters, and parallel-parking a car).

![Figure 4.6](./assets/Figure-4.6.png)
> *Figure 4.6: Comparison of unit-step responses when perturbing a prototype second-order system: (a) nominal system $T_0(s)$, (b) added LHP pole at $-p_3$ (slower, lower overshoot), (c) added LHP zero at $-z$ (faster rise, higher overshoot), and (d) added RHP zero at $+z$ (non-minimum-phase initial undershoot).*

```mermaid
flowchart TD
    M["Perturbation to Prototype Second-Order T(s)"] --> P["Add LHP Closed-Loop Pole at -p3"]
    M --> ZL["Add LHP Closed-Loop Zero at -z"]
    M --> ZR["Add RHP Closed-Loop Zero at +z"]
    P --> P1["Increases t_r and t_s, Decreases Overshoot M_p"]
    ZL --> ZL1["Decreases t_r, Increases Overshoot M_p via +dc/dt"]
    ZR --> ZR1["Causes Initial Undershoot / Inverse Response via -dc/dt"]
```

---

## 4.6 Basic Feedback Modifications for Improved Transient Performance

Suppose a second-order servomechanism is too bouncy ($\zeta$ too small), yet reducing forward gain $K$ would ruin its steady-state accuracy and speed. Two classic inner-loop/error-path modifications boost damping cleanly without lowering DC gain.

### 4.6.1 Derivative output (tachometer) feedback and damping enhancement

Consider an open-loop plant $G(s) = \frac{K}{s(Js + B)}$ wrapped with an inner **rate (tachometer) feedback loop** $H_t(s) = K_t s$ inside an outer unity position loop. Reducing the inner loop first:

$$G_{\text{inner}}(s) = \frac{K / [s(Js + B)]}{1 + K K_t s / [s(Js + B)]} = \frac{K}{s\bigl[Js + (B + K K_t)\bigr]}$$

Closing the outer unity loop gives:

$$T(s) = \frac{K}{Js^2 + (B + K K_t)s + K} = \frac{K/J}{s^2 + \left(\dfrac{B + K K_t}{J}\right)s + \dfrac{K}{J}}$$

Compare the parameters before and after tachometer feedback:
* **Natural frequency $\omega_n = \sqrt{K/J}$ is UNCHANGED.**
* **Effective damping ratio increases directly:**
  $$\zeta_{\text{new}} = \frac{B + K K_t}{2\sqrt{KJ}} = \zeta_{\text{old}} + \frac{K_t}{2}\sqrt{\frac{K}{J}} > \zeta_{\text{old}}$$
* **Trade-Off:** Because effective friction $B + K K_t$ increased, the velocity error constant $K_v = \frac{K}{B + K K_t}$ decreases slightly (slightly larger steady-state ramp error), while step error remains zero and **no closed-loop zero is introduced**.

### 4.6.2 Proportional-plus-derivative (PD) error control and zero insertion

Instead of feeding back output velocity, placing a **PD controller** $G_c(s) = K_p + K_d s$ in the forward path before $G(s) = \frac{1}{s(Js + B)}$ gives:

$$T(s) = \frac{K_p + K_d s}{Js^2 + (B + K_d)s + K_p}$$

* **Damping increases** identically ($B \to B + K_d$) **without reducing $K_v = K_p / B$** (ramp steady-state accuracy is preserved!).
* **Added LHP Zero:** PD control introduces a finite closed-loop zero at $s = -K_p / K_d$, which speeds up rise time $t_r$ slightly while moderating the overshoot reduction compared with pure tachometer feedback—and differentiating the error signal can amplify high-frequency noise if $r(t)$ has sharp steps (derivative kick).

![Figure 4.7](./assets/Figure-4.7.png)
> *Figure 4.7: Side-by-side block diagrams and step-response comparison of (a) tachometer (derivative output) feedback adding pure damping without a closed-loop zero, and (b) forward-path PD error control adding damping plus a finite LHP zero while preserving velocity constant $K_v$.*

---

[[INDEX|← Syllabus]] | [[03-Block-Diagram-Reduction-and-Signal-Flow-Graphs|← Previous]] | [[05-Steady-State-Error-and-Static-Error-Constants|Next →]] | [[CHEATSHEET|Cheat Sheet]]
