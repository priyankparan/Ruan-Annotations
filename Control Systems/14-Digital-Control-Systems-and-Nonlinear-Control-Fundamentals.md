---
subject: "Control Systems"
topic: 14
status: complete
tags:
  - ec
  - control-systems
---

[[INDEX|← Syllabus]] | [[13-State-Feedback-Design-and-Observers|← Previous]] | End → | [[CHEATSHEET|Cheat Sheet]]

# Chapter 14: Digital Control Systems and Nonlinear Control Fundamentals

> **Big-Picture Intuition:** Almost every control system built in the twenty-first century executes its controller inside a **digital microcontroller or DSP** rather than analog op-amp circuits, while almost every real actuator, sensor, or mechanical linkage eventually violates linearity (saturating, sticking, or exhibiting backlash). This capstone chapter bridges classical continuous-time LTI control to both frontiers: first, **digital (sampled-data) control** using the $z$-transform, Zero-Order Hold, discrete state space, and Jury/bilinear stability; second, **nonlinear control fundamentals** using phase-plane portraits, the describing-function harmonic-balance method for limit cycles, and Lyapunov's energy-based stability theory.

```mermaid
mindmap
  root((Digital and Nonlinear Control))
    Digital Control Architecture
      ADC Controller DAC ZOH Loop
      Sampling and Nyquist Rate
      Zero Order Hold Phase Lag
    Pulse Transfer Function
      ZOH Discretization Formula
      Cascaded Samplers Rule
      Discrete Steady State Errors
      Discrete State Space Model
    s Plane to z Plane Stability
      Mapping z equals exp sT
      Constant Sigma Omega Zeta Loci
      Bilinear Tustin w Plane Routh
      Jury Stability Criterion
    Nonlinear Control Fundamentals
      Nonlinear Phenomena and Limit Cycles
      Physical Nonlinearities
      Phase Plane Singular Points
      Describing Function Method
      Lyapunov Direct Method
```

---

## 14.1 Architecture of Digital (Sampled-Data) Control Systems

**Intuition:** A physical plant (a motor, chemical reactor, or drone frame) lives in **continuous time** $t$, whereas a digital microprocessor lives in **discrete time** $kT$—waking up every $T$ seconds to read numbers, run arithmetic code, and output a fresh command. A **sampled-data control system** couples these two worlds together with an **ADC (sampler)** at the input to the computer and a **DAC + Hold circuit** at its output.

### 14.1.1 Block diagram of a computer-controlled feedback loop (ADC, digital controller, DAC/hold, plant)

A standard digital feedback loop contains five cascaded stages driven by a synchronized clock of **sampling period $T$** (sampling frequency $f_s = 1/T$, angular sampling frequency $\omega_s = 2\pi/T$):
1. **Anti-Aliasing Analog Pre-Filter:** Low-pass filters the continuous sensor signal $y(t)$ prior to sampling so high-frequency noise above $\omega_s/2$ does not fold down into the control band.
2. **Analog-to-Digital Converter (ADC / Sampler):** Converts the continuous error or output signal into a sequence of discrete numbers $e[k] = e(kT)$ at instants $t = 0, T, 2T, \dots$.
3. **Digital Computer / Controller $D(z)$:** Implements a real-time **difference equation** (e.g., digital PID, lead/lag, or state-feedback/observer law) mapping $e[k]$ into discrete control commands $u[k]$.
4. **Digital-to-Analog Converter (DAC) + Zero-Order Hold (ZOH):** Converts the number sequence $u[k]$ back into a continuous-time staircase voltage $u_h(t)$ held constant across each interval $kT \le t < (k+1)T$.
5. **Continuous-Time Actuator & Plant $G_p(s)$:** Responds smoothly in continuous time to the held drive signal $u_h(t)$.

### 14.1.2 Ideal impulse sampling and Shannon-Nyquist sampling considerations in control

Mathematically, an **ideal sampler** modulates a continuous signal $e(t)$ by a periodic Dirac impulse train $\delta_T(t) = \sum_{k=0}^\infty \delta(t - kT)$:

$$
e^*(t) = e(t)\sum_{k=0}^{\infty}\delta(t - kT) = \sum_{k=0}^{\infty} e(kT)\,\delta(t - kT)
$$

Taking the Laplace transform yields:

$$
E^*(s) = \sum_{k=0}^{\infty} e(kT)\,e^{-k s T}
$$

Defining the complex discrete variable **$z \triangleq e^{sT}$** transforms this directly into the unilateral **$z$-transform**:

$$
E(z) = \left.E^*(s)\right|_{e^{sT}=z} = \sum_{k=0}^{\infty} e(kT)\,z^{-k}
$$

In the frequency domain, ideal sampling replicates the baseband spectrum $E(j\omega)$ periodically every $\omega_s = 2\pi/T$ (Poisson summation formula):

$$
E^*(j\omega) = \frac{1}{T}\sum_{n=-\infty}^{\infty} E\big(j(\omega - n\omega_s)\big)
$$

- **Shannon-Nyquist Lower Bound:** To avoid spectral overlap (**aliasing**), the sampling rate must strictly exceed twice the highest signal frequency: $\omega_s > 2\omega_{\max}$.
- **Control-Engineering Rule of Thumb (much stricter than Nyquist!):** Simply satisfying $\omega_s > 2\omega_{\text{BW}}$ guarantees reconstructibility in communications, yet introduces catastrophic **hold phase lag** and poor inter-sample ripple inside a closed feedback loop! Practical digital control engineers sample **$10\text{ to }30$ times faster than the closed-loop bandwidth** ($\omega_s \approx (10\text{ to }30)\,\omega_{\text{BW}}$, or $T \approx \frac{t_r}{10}$). Sampling *too* fast ($\omega_s > 100\,\omega_{\text{BW}}$), however, pushes all discrete poles tightly against $z = +1$, causing severe finite word-length quantization sensitivity.

### 14.1.3 Zero-Order Hold (ZOH): time-domain staircase reconstruction, transfer function $G_{\text{ZOH}}(s) = \frac{1 - e^{-sT}}{s}$, and phase-lag impact

**Intuition:** An ideal impulse train cannot drive a real motor. A **Zero-Order Hold (ZOH)** clamps each sampled amplitude $u(kT)$ flat across the entire sampling interval $[kT, (k+1)T)$, forming a piecewise-constant staircase waveform.

**Exact Transfer Function Derivation:**
An impulse $\delta(t)$ applied at $t = 0$ produces a rectangular pulse of height $1$ and duration $T$: $h_{\text{ZOH}}(t) = u_s(t) - u_s(t - T)$. Taking its Laplace transform immediately gives:

$$
G_{\text{ZOH}}(s) = \frac{1 - e^{-sT}}{s}
$$

**Frequency Response & Stability Impact:**
Substitute $s = j\omega$ and factor out the half-period phase shift $e^{-j\omega T/2}$:

$$
G_{\text{ZOH}}(j\omega) = \frac{1 - e^{-j\omega T}}{j\omega} = e^{-j\omega T/2}\cdot \frac{e^{+j\omega T/2} - e^{-j\omega T/2}}{j\omega} = T\,\frac{\sin(\omega T/2)}{\omega T/2}\,e^{-j\omega T/2} = T\,\operatorname{sinc}\!\left(\frac{\omega T}{2\pi}\right)e^{-j\omega T/2}
$$

> [!warning]
> **The Hidden Cost of Digitization (Half-Sample Delay):** Even an infinitely fast microcontroller introduces a **pure phase lag of $-\frac{\omega T}{2}\text{ rad}$** via the Zero-Order Hold—equivalent to a **pure transport delay of $T/2$ seconds**! At gain crossover $\omega_{gc}$, this directly subtracts $\Delta\text{PM} = \frac{\omega_{gc} T}{2}\text{ rad}$ (plus any computational latency $T_{\text{comp}}$) from the continuous-time Phase Margin. If $T$ is chosen too large, a previously stable analog loop will go unstable purely from ZOH phase lag!

![Figure 14.1](./assets/Figure-14.1.png)
*Figure 14.1: Computer-controlled sampled-data feedback architecture (ADC, digital controller $D(z)$, DAC/ZOH staircase reconstruction, and continuous plant $G_p(s)$), paired with the ZOH frequency-response magnitude $\operatorname{sinc}$ roll-off and linear phase lag $-\omega T/2$.*

---

## 14.2 Pulse Transfer Function and Discrete Closed-Loop Analysis

**Intuition:** To analyze and design a hybrid digital-plus-analog loop entirely inside the algebraic $z$-domain, we must collapse the ZOH and continuous plant $G_p(s)$ into an equivalent **pulse transfer function** $G(z) = Y(z)/U(z)$ linking the discrete numbers sent to the DAC directly to the discrete numbers read back by the ADC.

### 14.2.1 Pulse transfer function $G(z)$ of a ZOH-cascaded continuous plant: $(1 - z^{-1})\mathcal{Z}\{G(s)/s\}$

When a discrete sequence $u[k]$ passes through a Zero-Order Hold $G_{\text{ZOH}}(s) = \frac{1 - e^{-sT}}{s}$ directly into a continuous plant $G_p(s)$ and the plant output is sampled every $T$ seconds, the continuous cascaded transfer function is:

$$
G_{\text{ZOH}}(s)G_p(s) = (1 - e^{-sT})\,\frac{G_p(s)}{s}
$$

Because $e^{-sT}$ corresponds strictly to a one-sample delay $z^{-1}$ in the $z$-domain, $(1 - e^{-sT})$ factors straight out of the $\mathcal{Z}$-transform operator! This yields the universal **Step-Invariant (ZOH) Discretization Formula**:

$$
G(z) = \mathcal{Z}\big\{G_{\text{ZOH}}(s)G_p(s)\big\} = \left(1 - z^{-1}\right)\mathcal{Z}\!\left\{\frac{G_p(s)}{s}\right\}
$$

*(Note: $\mathcal{Z}\{F(s)\}$ denotes taking the inverse Laplace transform $f(t) = \mathcal{L}^{-1}\{F(s)\}$, sampling at $t = kT$, and taking the $z$-transform $\sum_{k=0}^\infty f(kT)z^{-k}$—so ZOH discretization simply matches the **exact unit-step response** of the continuous plant at every sampling instant $kT$!)*

### 14.2.2 Cascaded elements with and without intervening samplers ($G_1(z)G_2(z)$ vs. $\overline{G_1 G_2}(z)$)

One of the most common pitfalls in digital control is forgetting **where the physical samplers sit**:

1. **Two continuous blocks WITH a sampler between them** ($u^* \to G_1(s) \to \text{sampler} \to G_2(s) \to \text{sampler}$):
   The intermediate signal is sampled, so the overall pulse transfer function is the **product of individual $z$-transforms**:
   $$
   \frac{Y(z)}{U(z)} = G_1(z)\,G_2(z)
   $$
2. **Two continuous blocks WITHOUT an intervening sampler** ($u^* \to G_1(s) \to G_2(s) \to \text{sampler}$):
   Because sampling is *not* distributive over convolution, you must **multiply in the $s$-domain first** and take a single $z$-transform of the product:
   $$
   \frac{Y(z)}{U(z)} = \mathcal{Z}\big\{G_1(s)G_2(s)\big\} \triangleq \overline{G_1 G_2}(z) \ne G_1(z)\,G_2(z)
   $$

### 14.2.3 Closed-loop pulse transfer function and discrete steady-state error constants ($K_p, K_v, K_a$)

For a standard unity-feedback digital loop with an error sampler feeding a ZOH-discretized forward loop $G(z) = D(z)G_{\text{plant}}(z)$:

$$
T(z) = \frac{Y(z)}{R(z)} = \frac{G(z)}{1 + G(z)}, \qquad E(z) = \frac{R(z)}{1 + G(z)}
$$

*(For non-unity feedback with a continuous sensor $H(s)$ and no sampler between plant output $Y(s)$ and $H(s)$, the loop transfer function is $\overline{GH}(z)$, giving $Y(z) = \frac{G(z)}{1 + \overline{GH}(z)}R(z)$!)*

**Discrete Final Value Theorem (FVT):**
Provided all poles of $(1 - z^{-1})E(z)$ lie strictly inside the unit circle $|z| < 1$:

$$
e_{ss} = \lim_{k \to \infty} e[k] = \lim_{z \to 1} \big(1 - z^{-1}\big)E(z) = \lim_{z \to 1} \frac{(1 - z^{-1})R(z)}{1 + G(z)}
$$

Evaluating $e_{ss}$ for sampled unit step $R(z) = \frac{1}{1 - z^{-1}}$, unit ramp $R(z) = \frac{T z^{-1}}{(1 - z^{-1})^2}$, and unit parabolic $R(z) = \frac{T^2 z^{-1}(1 + z^{-1})}{2(1 - z^{-1})^3}$ defines the **discrete static error constants** (where discrete **System Type $N$** is the number of open-loop poles at **$z = 1$**, corresponding to $s = 0$):

| Test Input | $R(z)$ | Discrete Error Constant | Steady-State Error $e_{ss}$ |
| :--- | :---: | :--- | :---: |
| **Unit Step** $u_s[k]$ | $\dfrac{1}{1 - z^{-1}}$ | $K_p = \lim_{z \to 1} G(z)$ | $\dfrac{1}{1 + K_p}$ |
| **Unit Ramp** $kT$ | $\dfrac{T z^{-1}}{(1 - z^{-1})^2}$ | $K_v = \lim_{z \to 1} \dfrac{1 - z^{-1}}{T}G(z)$ | $\dfrac{1}{K_v}$ |
| **Unit Parabolic** $\frac{1}{2}(kT)^2$ | $\dfrac{T^2 z^{-1}(1 + z^{-1})}{2(1 - z^{-1})^3}$ | $K_a = \lim_{z \to 1} \dfrac{(1 - z^{-1})^2}{T^2}G(z)$ | $\dfrac{1}{K_a}$ |

### 14.2.4 Discrete-time state-space model ($\mathbf{x}[k+1] = \mathbf{G}\mathbf{x}[k] + \mathbf{H}\mathbf{u}[k]$) from continuous state space

**Exact ZOH State-Space Discretization Derivation:**
Start from the exact continuous-time state solution (Chapter 12) evaluated across one sampling period from $t_0 = kT$ to $t = (k+1)T$:

$$
\mathbf{x}\big((k+1)T\big) = e^{\mathbf{A}T}\mathbf{x}(kT) + \int_{kT}^{(k+1)T} e^{\mathbf{A}\big((k+1)T - \tau\big)}\mathbf{B}\,\mathbf{u}(\tau)\,d\tau
$$

Because the Zero-Order Hold holds $\mathbf{u}(\tau) \equiv \mathbf{u}[k]$ strictly **constant** throughout $kT \le \tau < (k+1)T$, pull $\mathbf{u}[k]$ right outside the integral and substitute $\lambda = (k+1)T - \tau$ ($d\lambda = -d\tau$, limits $T \to 0$):

$$
\mathbf{x}[k+1] = \mathbf{G}\,\mathbf{x}[k] + \mathbf{H}\,\mathbf{u}[k], \qquad \mathbf{y}[k] = \mathbf{C}\,\mathbf{x}[k] + \mathbf{D}\,\mathbf{u}[k]
$$

where the exact **discrete-time state matrices** (also denoted $\mathbf{\Phi}_d, \mathbf{\Gamma}_d$) are:

$$
\mathbf{G} = e^{\mathbf{A}T}, \qquad \mathbf{H} = \left(\int_{0}^{T} e^{\mathbf{A}\lambda}\,d\lambda\right)\mathbf{B}
$$

Whenever $\mathbf{A}$ is nonsingular ($\det\mathbf{A} \ne 0$), the matrix integral evaluates in closed form to:

$$
\mathbf{H} = \mathbf{A}^{-1}\big(e^{\mathbf{A}T} - \mathbf{I}\big)\mathbf{B} = \mathbf{A}^{-1}(\mathbf{G} - \mathbf{I})\mathbf{B}
$$

The discrete pulse transfer function matrix is $\mathbf{G}_p(z) = \mathbf{C}(z\mathbf{I} - \mathbf{G})^{-1}\mathbf{H} + \mathbf{D}$, and the discrete-time state-space system is internally asymptotically stable iff **every eigenvalue of $\mathbf{G}$ lies strictly inside the unit circle** ($|\lambda_i(\mathbf{G})| < 1$).

---

## 14.3 Mapping Between $s$-Plane and $z$-Plane and Discrete Stability

**Intuition:** Every continuous-time stability intuition you built in the $s$-plane—left-half plane = stable, imaginary axis = oscillation, right-half plane = unstable—maps cleanly through the exponential lens $z = e^{sT}$ into circular geometry in the $z$-plane: **inside the unit circle = stable, on the unit circle = oscillation, outside the unit circle = unstable**.

### 14.3.1 Mapping $z = e^{sT}$: primary strip, LHP to unit disk $|z| < 1$, $j\omega$-axis to unit circle

Write a complex $s$-plane point as $s = \sigma + j\omega$. Under $z = e^{sT}$:

$$
z = e^{(\sigma + j\omega)T} = \underbrace{e^{\sigma T}}_{|z|}\,e^{j\omega T} \implies |z| = e^{\sigma T}, \qquad \angle z = \omega T\text{ (rad)}
$$

This immediately establishes the complete topological dictionary between $s$ and $z$:
- **Open Left-Half $s$-Plane ($\sigma < 0$):** $|z| = e^{\sigma T} < 1 \implies$ **strictly inside the unit circle** (asymptotically stable discrete poles).
- **Imaginary Axis ($\sigma = 0$):** $|z| = e^0 = 1 \implies$ **unit circle** (marginally stable if simple poles; unstable if repeated on $|z|=1$). Specifically:
  - $s = 0 \mapsto z = +1$,
  - $s = \pm j\frac{\omega_s}{4} \mapsto z = \pm j$,
  - $s = \pm j\frac{\omega_s}{2}$ (Nyquist frequency) $\mapsto z = -1$.
- **Open Right-Half $s$-Plane ($\sigma > 0$):** $|z| = e^{\sigma T} > 1 \implies$ **strictly outside the unit circle** (unstable discrete poles).
- **Primary Strip & Aliasing (Many-to-One Map):** Because $e^{j(\omega + k\omega_s)T} = e^{j\omega T}e^{j2\pi k} = e^{j\omega T}$, the **primary strip** $-\frac{\omega_s}{2} < \omega \le +\frac{\omega_s}{2}$ in the LHP maps one-to-one onto the unit disk, while every **complementary strip** shifted vertically by $k\omega_s$ folds right back on top of the exact same unit disk!

### 14.3.2 Constant-$\sigma$ circles, constant-$\omega_d$ rays, and constant-$\zeta$ logarithmic spirals in the $z$-plane

Mapping the three classic transient-specification loci from Chapter 4 into the $z$-plane reveals how discrete pole locations govern settling time, oscillation frequency, and overshoot:

| $s$-Plane Locus | Meaning | Exact $z$-Plane Image ($z = e^{sT}$) |
| :--- | :--- | :--- |
| **Constant $\sigma = -\sigma_0 < 0$** (vertical line) | Fixed settling time $t_s \approx 4/\sigma_0$ | **Concentric circle** centered at origin of radius $r = e^{-\sigma_0 T} < 1$ (smaller radius $\implies$ faster settling; origin $z = 0$ gives **deadbeat** finite-step settling!). |
| **Constant $\omega_d = \omega_0$** (horizontal line) | Fixed damped frequency / peak time | **Radial ray** leaving the origin at constant angle $\theta = \omega_0 T\text{ rad}$ (up to $\pm\pi$ at Nyquist frequency). |
| **Constant $\zeta$** ($\sigma = -\frac{\zeta}{\sqrt{1-\zeta^2}}\omega_d$, radial ray) | Fixed percent overshoot $\%M_p$ | **Logarithmic (cardioid-like) spiral** $r(\theta) = \exp\!\left(-\frac{\zeta}{\sqrt{1-\zeta^2}}\theta\right)$ starting at $z = +1$ ($\theta=0$) and spiraling inward toward the origin as $\theta \to \pi$. |
| **Negative real $z$-axis** ($-1 < z < 0$) | $\angle z = \pi \implies \omega_d = \omega_s/2$ | **Alternating sign ("ringing") response** $(-r)^k$ flipping sign at every single sample! (No real $s$-plane equivalent.) |

![Figure 14.2](./assets/Figure-14.2.png)
*Figure 14.2: Mapping $z = e^{sT}$ transforming the $s$-plane primary strip into the $z$-plane unit disk $|z| < 1$, depicting constant-$\sigma$ concentric circles, constant-$\omega_d$ radial rays, and constant-$\zeta$ logarithmic spirals.*

### 14.3.3 Bilinear ($w$-plane / Tustin) transformation and Routh-Hurwitz stability test in $w$-domain

Because the Routh-Hurwitz test checks whether all roots lie in a **left half-plane** rather than inside a **unit circle**, we cannot apply Routh-Hurwitz directly to a characteristic polynomial $P(z) = 0$. Instead, we apply the exact **bilinear (Möbius) transformation** mapping the interior of the unit circle $|z| < 1$ conformally onto the open Left-Half **$w$-plane** ($\operatorname{Re}(w) < 0$):

$$
z = \frac{1 + w}{1 - w} \qquad \Longleftrightarrow \qquad w = \frac{z - 1}{z + 1}
$$

*(In Tustin's trapezoidal-integration discretization rule, a scaling factor $\frac{2}{T}$ is included: $s \approx \frac{2}{T}\frac{z-1}{z+1}$, which leaves the stability boundary identical while warping frequencies via $\omega_w = \frac{2}{T}\tan(\omega T/2)$.)*

**Verification of mapping:** Substituting $w = u + jv$ into $|z|^2 = \frac{(1+u)^2 + v^2}{(1-u)^2 + v^2}$ gives $|z| < 1 \iff (1+u)^2 < (1-u)^2 \iff 4u < 0 \iff u = \operatorname{Re}(w) < 0$.

**Stability Test Procedure:** Substitute $z = \frac{1 + w}{1 - w}$ into $P(z) = 0$, multiply through by $(1 - w)^n$ to clear denominators, simplify into a polynomial $Q(w) = 0$, and apply the standard **Routh-Hurwitz criterion** (Chapter 6) to $Q(w)$! All roots of $P(z)$ lie strictly inside $|z| < 1$ **if and only if** the first column of the $w$-domain Routh array has zero sign changes.

### 14.3.4 Jury stability criterion: necessary conditions and Jury table construction

**Intuition:** Performing the bilinear substitution $(1 + w)^k(1 - w)^{n-k}$ gets algebraically tedious for $n \ge 3$. The **Jury Stability Criterion** (Eliahu Jury, 1962) tests whether all roots of a real discrete characteristic polynomial lie strictly inside $|z| < 1$ **directly from the coefficients of $P(z)$**, just as Routh-Hurwitz operates directly on $P(s)$.

Consider the $n$-th order discrete characteristic polynomial (normalized so **$a_n > 0$**):

$$
P(z) = a_n z^n + a_{n-1}z^{n-1} + \dots + a_1 z + a_0 = 0 \qquad (a_n > 0)
$$

**Step 1 — Fast Necessary Conditions (check these FIRST before building the table!):**
1. **$P(1) > 0$** (rules out real roots at or above $z = +1$).
2. **$(-1)^n P(-1) > 0$** (i.e., $P(-1) > 0$ for even $n$, and $P(-1) < 0$ for odd $n$ — rules out real roots at or below $z = -1$).
3. **$|a_0| < a_n$** (since the product of all $n$ root magnitudes equals $|a_0/a_n|$, which must be $< 1$).

*(For $n = 1$: $|a_0| < a_1$ alone is necessary and sufficient. For **$n = 2$** ($a_2 z^2 + a_1 z + a_0 = 0, a_2 > 0$): the **three necessary conditions alone** — $P(1) > 0$, $P(-1) > 0$, and $|a_0| < a_2$ — are **both necessary and sufficient**!)*

**Step 2 — Construct the Jury Table (for $n \ge 3$, containing $2n - 3$ rows):**
Write the coefficients in row 1 in **ascending** order ($a_0$ to $a_n$), and row 2 in **reverse** order ($a_n$ to $a_0$). Each subsequent odd row shrinks by one column via $2 \times 2$ determinants using the first and last entries of the pair of rows above it, and each even row is the exact reverse of the odd row above it:

| Row | $z^0$ | $z^1$ | $z^2$ | $\cdots$ | $z^{n-k}$ | $\cdots$ | $z^n$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | $a_0$ | $a_1$ | $a_2$ | $\cdots$ | $a_{n-k}$ | $\cdots$ | $a_n$ |
| **2** | $a_n$ | $a_{n-1}$ | $a_{n-2}$ | $\cdots$ | $a_k$ | $\cdots$ | $a_0$ |
| **3** | $b_0$ | $b_1$ | $b_2$ | $\cdots$ | $b_{n-1}$ | | |
| **4** | $b_{n-1}$ | $b_{n-2}$ | $b_{n-3}$ | $\cdots$ | $b_0$ | | |
| **5** | $c_0$ | $c_1$ | $\cdots$ | $c_{n-2}$ | | | |
| $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ | | | | |
| **$2n-3$** | $q_0$ | $q_1$ | $q_2$ | | | | |

where:

$$
b_k = \det\!\begin{bmatrix} a_0 & a_{n-k} \\ a_n & a_k \end{bmatrix} = a_0 a_k - a_n a_{n-k}, \qquad
c_k = \det\!\begin{bmatrix} b_0 & b_{n-1-k} \\ b_{n-1} & b_k \end{bmatrix}, \quad \dots
$$

**Step 3 — Complete Necessary & Sufficient Stability Conditions:**
All $n$ roots of $P(z) = 0$ lie strictly inside the unit circle $|z| < 1$ **if and only if**:
1. $P(1) > 0$,
2. $(-1)^n P(-1) > 0$, and
3. All $(n - 1)$ magnitude inequalities on the outer entries of odd rows hold:
   $$
   |a_0| < a_n, \qquad |b_0| > |b_{n-1}|, \qquad |c_0| > |c_{n-2}|, \qquad \dots, \qquad |q_0| > |q_2|
   $$
   *(Notice the direction flip! The very first inequality is $|a_0| < a_n$, whereas **every** subsequent row $b, c, \dots, q$ requires $|b_0| > |b_{n-1}|$, $|c_0| > |c_{n-2}|$, etc.!)*

---

## 14.4 Fundamentals of Nonlinear Control Systems

**Intuition:** Every LTI theorem in Chapters 1–13 rests on the **principle of superposition**. Real physical hardware, however, cannot deliver infinite voltage, gears have microscopic gaps between teeth, and thermostats snap on and off. The moment superposition breaks down, entirely new dynamic behaviors emerge—some dangerous (uncommanded oscillations, sudden jumps), others useful (self-sustaining clocks, fast bang-bang switching).

### 14.4.1 Distinct phenomena in nonlinear systems: multiple equilibria, limit cycles, jump resonance, subharmonics, and initial-condition-dependent stability

Nonlinear autonomous systems $\dot{\mathbf{x}} = \mathbf{f}(\mathbf{x})$ exhibit five hallmark behaviors **mathematically impossible** in linear systems:
1. **Multiple Isolated Equilibrium Points:** Whereas an LTI system ($\mathbf{A}\mathbf{x} = \mathbf{0}$, $\det\mathbf{A} \ne 0$) has only one equilibrium at the origin, a nonlinear system (e.g., a pendulum $\ddot{\theta} + \frac{g}{l}\sin\theta = 0$) can have multiple equilibria (hanging down at $\theta = 0$ stable; balanced upright at $\theta = \pi$ unstable).
2. **Initial-Condition & Input-Amplitude Dependent Stability:** Stability is no longer a global yes/no property of the plant alone—a nonlinear system can be asymptotically stable for small disturbances inside a **region of attraction (basin)** yet diverge to infinity for a larger push!
3. **Limit Cycles:** An isolated, self-sustained periodic oscillation of **fixed amplitude and fixed frequency** determined purely by the system's own structure (independent of initial conditions)—unlike a linear harmonic oscillator whose oscillation amplitude scales linearly with initial energy. (A limit cycle is *stable* if nearby trajectories spiral onto it, *unstable* if they repel away from it.)
4. **Jump Resonance (Bistable Frequency Response):** Under sinusoidal excitation, the frequency-response curve bends over so that sweeping frequency up and down produces sudden discontinuous vertical **jumps** in output amplitude (hysteresis in frequency).
5. **Subharmonics, Superharmonics & Chaos:** Driving a nonlinear system at pure sinusoid $\omega_0$ generates integer harmonics ($2\omega_0, 3\omega_0$), fractional **subharmonics** ($\omega_0/2, \omega_0/3$), or even aperiodic bounded **chaotic** trajectories sensitive to infinitesimal initial changes.

### 14.4.2 Common physical nonlinearities: saturation, dead-zone, backlash, hysteresis, and ideal/hysteretic relay

Real control loops encounter two families of nonlinearities—**memoryless (single-valued)** and **memory-bearing (multi-valued)**:

| Nonlinearity | Memory? | Physical Origin | Input-Output Behavior $y = f(x)$ |
| :--- | :---: | :--- | :--- |
| **Saturation (Limiter)** | No | Op-amp supply rails, motor torque/voltage limits, valve stops | Linear slope $m$ for $|x| \le a$; flat clamp $\pm M = \pm ma$ for $|x| > a$. |
| **Dead-Zone (Dead-Band)** | No | Static friction (stiction), hydraulic valve overlap, threshold sensors | Zero output for $|x| \le \Delta$; linear slope $m(x \mp \Delta)$ for $|x| > \Delta$. |
| **Ideal Relay (On-Off / Signum)** | No | Bang-bang thrusters, ideal comparator | Instantaneous switch $y = +M$ ($x > 0$) and $y = -M$ ($x < 0$). |
| **Relay with Hysteresis** | **Yes** | Thermostats, Schmitt triggers (prevents chattering) | Switches to $+M$ at $x = +h$ (rising) and back to $-M$ at $x = -h$ (falling). |
| **Backlash (Play)** | **Yes** | Loose mechanical gear teeth, magnetic core hysteresis | Follows linear slope $m$ in one direction, then stalls across gap $2b$ on every direction reversal, introducing **phase lag** that often triggers limit cycles! |

![Figure 14.3](./assets/Figure-14.3.png)
*Figure 14.3: Static and memory-bearing input-output characteristics of five ubiquitous control nonlinearities: (a) saturation, (b) dead-zone, (c) ideal on-off relay, (d) relay with hysteresis, and (e) mechanical gear backlash.*

### 14.4.3 Phase-plane intuition: state trajectories, singular points (node, focus, center, saddle), and limit cycles

For any autonomous **second-order** nonlinear system $\dot{x}_1 = f_1(x_1, x_2)$, $\dot{x}_2 = f_2(x_1, x_2)$ (often physical position $x_1 = x$ and velocity $x_2 = \dot{x}$), plotting $x_2$ versus $x_1$ with time $t$ as an implicit parameter forms the **phase plane**, and a family of solution curves forms a **phase portrait**. Eliminating $dt$ gives the exact trajectory slope equation:

$$
\frac{dx_2}{dx_1} = \frac{f_2(x_1, x_2)}{f_1(x_1, x_2)}
$$

Points $(x_1^*, x_2^*)$ where $\dot{x}_1 = \dot{x}_2 = 0$ (where the slope becomes indeterminate $0/0$) are called **singular (equilibrium) points**. Linearizing $\dot{\mathbf{x}} = \mathbf{f}(\mathbf{x})$ about an isolated singular point via the Jacobian $\mathbf{J} = \left.\frac{\partial \mathbf{f}}{\partial \mathbf{x}}\right|_{\mathbf{x}^*}$ classifies its local phase portrait strictly by the two eigenvalues $\lambda_1, \lambda_2$ of $\mathbf{J}$:

| Singular Point Type | Jacobian Eigenvalues $\lambda_1, \lambda_2$ | Local Phase-Portrait Geometry |
| :--- | :--- | :--- |
| **Stable Node** | Real, distinct (or equal), both negative ($\lambda_1, \lambda_2 < 0$) | All trajectories flow monotonically straight into $\mathbf{x}^*$ without spiraling. |
| **Unstable Node** | Real, both positive ($\lambda_1, \lambda_2 > 0$) | All trajectories radiate monotonically outward away from $\mathbf{x}^*$. |
| **Saddle Point** | Real, **opposite signs** ($\lambda_1 < 0 < \lambda_2$) | Hyperbolic trajectories approach along stable eigenvector, then peel away along unstable eigenvector (always **unstable**). |
| **Stable Focus (Spiral)** | Complex conjugate with negative real part ($\sigma < 0$) | Trajectories spiral inward exponentially toward $\mathbf{x}^*$. |
| **Unstable Focus (Spiral)** | Complex conjugate with positive real part ($\sigma > 0$) | Trajectories spiral outward away from $\mathbf{x}^*$. |
| **Center (Vortex)** | Purely imaginary conjugate ($\pm j\omega_0$, $\sigma = 0$) | Nested closed ellipses encircling $\mathbf{x}^*$ (linearly marginally stable; nonlinear higher-order terms can turn a center into a slow spiral!). |

A closed isolated trajectory in the phase plane is a **limit cycle**—the visual fingerprint of a sustained nonlinear oscillation.

![Figure 14.4](./assets/Figure-14.4.png)
*Figure 14.4: Phase-plane topology displaying the canonical local singular points (stable node, unstable focus, center, and saddle point) alongside a globally visible stable limit cycle attracting both inner and outer trajectories.*

### 14.4.4 Describing function method: harmonic-balance principle, $N(X)$, and predicting limit cycles via $-1/N(X)$ intersection with $G(j\omega)$

**Intuition:** Phase-plane portraits only work for 2nd-order systems ($n = 2$). How can we predict whether a *high-order* nonlinear feedback loop—consisting of one static/hysteretic nonlinearity $N$ in series with a linear $n$-th order plant $G(s)$—will lock into a sustained limit cycle? **The Describing Function (DF) method** extends the Nyquist Stability Criterion to nonlinear loops using **first-harmonic approximation (harmonic balance)**!

**Underlying Low-Pass Filter Assumption:**
Suppose the input to the nonlinearity is a pure sinusoid $x(t) = X\sin(\omega t)$. The distorted periodic output $y(t)$ decomposes into a Fourier series containing a fundamental component at $\omega$ plus higher harmonics $2\omega, 3\omega, \dots$. Because physical plants $G(s)$ are strictly proper **low-pass filters** ($|G(jk\omega)| \ll |G(j\omega)|$ for $k \ge 2$), the plant filters away the higher harmonics before feeding back to the nonlinearity, leaving *only the fundamental component* $Y_1\sin(\omega t + \phi_1)$!

**Definition of the Describing Function $N(X)$:**
The **Describing Function** $N(X)$ (also written $N(X, \omega)$ for frequency-dependent nonlinearities) is the complex ratio of the **fundamental Fourier component** of the nonlinearity's output to its sinusoidal input phasor $X\angle 0^\circ$:

$$
N(X) \triangleq \frac{Y_1}{X}\angle\phi_1 = \frac{B_1 + j A_1}{X}
$$

where the fundamental Fourier coefficients for an odd-symmetric nonlinearity (no DC offset) are:

$$
A_1 = \frac{1}{\pi}\int_{0}^{2\pi} y(\theta)\cos\theta\,d\theta, \qquad B_1 = \frac{1}{\pi}\int_{0}^{2\pi} y(\theta)\sin\theta\,d\theta \qquad (\theta = \omega t)
$$

- **Memoryless odd nonlinearities** (ideal relay, saturation, dead-zone): $A_1 = 0 \implies$ $N(X)$ is **purely real** (zero phase shift!). For example, an **ideal relay** of height $\pm M$ gives:
  $$
  B_1 = \frac{2}{\pi}\int_{0}^{\pi} M\sin\theta\,d\theta = \frac{4M}{\pi} \implies N_{\text{relay}}(X) = \frac{4M}{\pi X}
  $$
- **Memory-bearing nonlinearities** (hysteretic relay, backlash): $A_1 < 0 \implies$ $N(X)$ is **complex with negative phase lag**.

**Harmonic-Balance Condition for Sustained Limit Cycles:**
Treating $N(X)$ as an amplitude-dependent equivalent gain inside the negative-feedback loop gives the nonlinear characteristic equation:

$$
1 + N(X)\,G(j\omega) = 0 \qquad \Longleftrightarrow \qquad G(j\omega) = -\frac{1}{N(X)}
$$

**Graphical Nyquist Prediction & Limit-Cycle Stability Test:**
Plot both the linear plant polar locus **$G(j\omega)$** (parameterized by increasing $\omega$) and the **critical locus $-\frac{1}{N(X)}$** (parameterized by increasing amplitude $X$) on the same complex plane:
1. **Existence:** Every intersection point $G(j\omega_0) = -\frac{1}{N(X_0)}$ predicts a potential **limit cycle** of amplitude $X_0$ and frequency $\omega_0$. (If the two curves never intersect and $G(j\omega)$ does not encircle $-\frac{1}{N(X)}$, no limit cycle is predicted.)
2. **Orbital Stability of the Predicted Limit Cycle (Loeb's Criterion):** Perturb the amplitude slightly from $X_0$ to $X_0 + \delta X$ along the $-\frac{1}{N(X)}$ curve:
   - If the point $-\frac{1}{N(X_0 + \delta X)}$ moves into the **uncaptured (stable, non-encircled) region** of $G(j\omega)$, the perturbation decays back to $X_0$ (and similarly $X_0 - \delta X$ falls in the unstable encircled region and grows back to $X_0$) $\implies$ **STABLE limit cycle** (physical sustained oscillation!).
   - If $-\frac{1}{N(X_0 + \delta X)}$ moves into the **unstable (encircled) region** $\implies$ **UNSTABLE limit cycle** (trajectories flee away from $X_0$, either dying to $0$ or blowing up).

### 14.4.5 Lyapunov's Direct (Second) Method: energy-like Lyapunov functions $V(\mathbf{x})$ and stability theorems

**Intuition:** Think of a damped marble rolling inside a friction-lined bowl (Chapter 6). You do *not* need to solve Newton's nonlinear differential equations to prove the marble settles at the bottom! Simply observe two energy facts: (1) total mechanical energy $V(\mathbf{x})$ is strictly positive everywhere except at the bottom ($V(\mathbf{0}) = 0$), and (2) friction makes energy strictly decrease along every trajectory ($\dot{V}(\mathbf{x}) < 0$). Therefore the marble **must** roll downhill until it comes to rest at the origin! Aleksandr Lyapunov (1892) generalized this physical energy insight into a universal theorem applicable to **any** $n$-th order nonlinear system $\dot{\mathbf{x}} = \mathbf{f}(\mathbf{x})$ ($\mathbf{f}(\mathbf{0}) = \mathbf{0}$) **without ever solving the differential equation**.

**Sign-Definiteness Definitions** (in a neighborhood $\Omega$ containing $\mathbf{x} = \mathbf{0}$ with $V(\mathbf{0}) = 0$):
- **Positive Definite ($V(\mathbf{x}) > 0$):** $V(\mathbf{0}) = 0$ and $V(\mathbf{x}) > 0$ for all $\mathbf{x} \in \Omega \setminus \{\mathbf{0}\}$. (For quadratic form $V(\mathbf{x}) = \mathbf{x}^T\mathbf{P}\mathbf{x}$ with symmetric $\mathbf{P}$, Sylvester's Criterion states $\mathbf{P} \succ \mathbf{0}$ iff all leading principal minors of $\mathbf{P}$ are strictly positive.)
- **Positive Semi-Definite ($V(\mathbf{x}) \ge 0$):** $V(\mathbf{0}) = 0$ and $V(\mathbf{x}) \ge 0$ for all $\mathbf{x} \in \Omega$.
- **Negative (Semi-)Definite:** $-V(\mathbf{x})$ is positive (semi-)definite.

**Time Derivative Along System Trajectories (Chain Rule):**

$$
\dot{V}(\mathbf{x}) = \frac{d}{dt}V\big(\mathbf{x}(t)\big) = \nabla V(\mathbf{x})^T\,\dot{\mathbf{x}} = \sum_{i=1}^{n}\frac{\partial V}{\partial x_i}\,f_i(\mathbf{x})
$$

Notice we evaluate $\dot{V}(\mathbf{x})$ directly from $\mathbf{f}(\mathbf{x})$ without solving for $\mathbf{x}(t)$!

> [!important]
> **Lyapunov's Direct Stability Theorems** (for a continuously differentiable **positive definite** candidate $V(\mathbf{x}) > 0$ on $\Omega$):
> 1. **Stability (in the sense of Lyapunov):** If $\dot{V}(\mathbf{x}) \le 0$ (**negative semi-definite**) on $\Omega$, then $\mathbf{x} = \mathbf{0}$ is **locally stable** (trajectories never escape level contours $V(\mathbf{x}) = c$).
> 2. **Asymptotic Stability:** If $\dot{V}(\mathbf{x}) < 0$ (**strictly negative definite**) on $\Omega$, then $\mathbf{x} = \mathbf{0}$ is **locally asymptotically stable** ($\mathbf{x}(t) \to \mathbf{0}$).
> 3. **Global Asymptotic Stability (Barbashin-Krasovskii):** If $\Omega = \mathbb{R}^n$, $\dot{V}(\mathbf{x}) < 0$ for all $\mathbf{x} \ne \mathbf{0}$, AND $V(\mathbf{x})$ is **radially unbounded** ($V(\mathbf{x}) \to \infty$ as $\|\mathbf{x}\| \to \infty$), then $\mathbf{x} = \mathbf{0}$ is **globally asymptotically stable** from every initial state in $\mathbb{R}^n$!
> 4. **LaSalle's Invariance Extension:** Even when $\dot{V}(\mathbf{x}) \le 0$ is only negative semi-definite, if no nontrivial system trajectory can stay identically inside the zero-derivative set $\{\mathbf{x} : \dot{V}(\mathbf{x}) = 0\}$ other than $\mathbf{x} = \mathbf{0}$, the equilibrium is still **asymptotically stable**.

**Exact Linear Specialization (Continuous Lyapunov Matrix Equation):**
For an LTI system $\dot{\mathbf{x}} = \mathbf{A}\mathbf{x}$ with quadratic candidate $V(\mathbf{x}) = \mathbf{x}^T\mathbf{P}\mathbf{x}$ ($\mathbf{P} = \mathbf{P}^T$):

$$
\dot{V}(\mathbf{x}) = \dot{\mathbf{x}}^T\mathbf{P}\mathbf{x} + \mathbf{x}^T\mathbf{P}\dot{\mathbf{x}} = \mathbf{x}^T\big(\mathbf{A}^T\mathbf{P} + \mathbf{P}\mathbf{A}\big)\mathbf{x} = -\mathbf{x}^T\mathbf{Q}\mathbf{x}
$$

**LTI Lyapunov Theorem (Necessary & Sufficient):** All eigenvalues of $\mathbf{A}$ lie strictly in the open LHP **if and only if**, for *any* chosen symmetric positive-definite matrix $\mathbf{Q} \succ \mathbf{0}$ (such as $\mathbf{Q} = \mathbf{I}$), the **Lyapunov Matrix Equation**

$$
\mathbf{A}^T\mathbf{P} + \mathbf{P}\mathbf{A} = -\mathbf{Q}
$$

has a unique symmetric **positive-definite** solution $\mathbf{P} \succ \mathbf{0}$! *(Remember: for nonlinear systems, Lyapunov's theorem is **sufficient only**—failing to find a valid $V(\mathbf{x})$ does not prove instability; only for LTI systems via $\mathbf{A}^T\mathbf{P} + \mathbf{P}\mathbf{A} = -\mathbf{Q}$ is it both necessary and sufficient.)*

![Figure 14.5](./assets/Figure-14.5.png)
*Figure 14.5: (a) Describing-function harmonic-balance plane showing $G(j\omega)$ intersecting $-1/N(X)$ at limit-cycle operating point $(X_0, \omega_0)$ with orbital stability check, and (b) Lyapunov's direct method visualizing nested positive-definite level sets $V(\mathbf{x}) = c$ crossed strictly inward by state trajectories ($\dot{V} < 0$) toward the origin.*

```mermaid
flowchart TD
    A["Nonlinear Autonomous or Feedback System"] --> B{"Is order n equal to 2?"}
    B -- Yes --> C["Sketch Phase Plane: classify singular points and limit cycles"]
    B -- No --> D{"Goal: predict sustained oscillation or prove stability?"}
    D -- Predict Limit Cycle --> E["Apply Describing Function: intersect G(jw) with -1/N(X)"]
    E --> F["Check Loeb stability criterion around intersection X0"]
    D -- Prove Stability --> G["Construct positive-definite Lyapunov candidate V(x)"]
    G --> H["Compute V_dot(x) = grad(V)^T f(x) along trajectories"]
    H --> I{"Is V_dot(x) strictly negative definite?"}
    I -- Yes --> J["Asymptotically Stable (Global if V radially unbounded)"]
    I -- Semi-definite --> K["Stable (apply LaSalle Invariance Principle for asymptotic check)"]
```

---

## Chapter 14 Summary & Key Formulas

| Topic | Core Formula / Criterion | Key Insight |
| :--- | :--- | :--- |
| **Zero-Order Hold (ZOH)** | $G_{\text{ZOH}}(s) = \dfrac{1 - e^{-sT}}{s}$, $\;\angle G_{\text{ZOH}}(j\omega) = -\dfrac{\omega T}{2}$ | Adds half-sample delay $T/2$ eroding Phase Margin; sample at $(10\text{–}30)\omega_{\text{BW}}$. |
| **ZOH Pulse Transfer Function** | $G(z) = (1 - z^{-1})\mathcal{Z}\!\left\{\dfrac{G_p(s)}{s}\right\}$ | Step-invariant discretization; note $\overline{G_1 G_2}(z) \ne G_1(z)G_2(z)$ without sampler. |
| **Discrete State Space** | $\mathbf{G} = e^{\mathbf{A}T}$, $\;\mathbf{H} = \left(\int_0^T e^{\mathbf{A}\lambda}d\lambda\right)\mathbf{B} = \mathbf{A}^{-1}(\mathbf{G}-\mathbf{I})\mathbf{B}$ | Exact state match at $t = kT$; stable iff all $|\lambda_i(\mathbf{G})| < 1$. |
| **$s \to z$ Mapping** | $z = e^{sT} \implies |z| = e^{\sigma T}$, $\angle z = \omega T$ | LHP $\to$ unit disk $|z|<1$; constant $\sigma \to$ circle; constant $\zeta \to$ spiral. |
| **Bilinear ($w$-plane) Test** | $z = \dfrac{1+w}{1-w} \iff w = \dfrac{z-1}{z+1}$ | Maps $|z|<1$ onto open LHP $\operatorname{Re}(w)<0$ for standard Routh-Hurwitz test. |
| **Jury Stability Criterion** | $P(1)>0$, $(-1)^n P(-1)>0$, $|a_0|<a_n$, $|b_0|>|b_{n-1}|,\dots$ | Direct $z$-domain algebraic test; for $n=2$, first 3 conditions alone are necessary & sufficient. |
| **Describing Function** | $N(X) = \dfrac{B_1 + j A_1}{X}$; limit cycle $\iff G(j\omega) = -\dfrac{1}{N(X)}$ | Harmonic-balance extension of Nyquist for predicting limit cycles $(X_0, \omega_0)$. |
| **Lyapunov Direct Method** | $V(\mathbf{x}) > 0$, $\dot{V}(\mathbf{x}) < 0 \implies$ Asympt. Stable; LTI: $\mathbf{A}^T\mathbf{P}+\mathbf{P}\mathbf{A}=-\mathbf{Q}$ | Energy-based stability proof without solving nonlinear differential equations. |

---

[[INDEX|← Syllabus]] | [[13-State-Feedback-Design-and-Observers|← Previous]] | End → | [[CHEATSHEET|Cheat Sheet]]
