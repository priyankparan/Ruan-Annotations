---
subject: "Control Systems"
topic: 9
status: complete
tags:
  - ec
  - control-systems
---

[[INDEX|← Syllabus]] | [[08-Frequency-Domain-Analysis-and-Bode-Plots|← Previous]] | [[10-Compensators-and-Controller-Design|Next →]] | [[CHEATSHEET|Cheat Sheet]]

# Chapter 9: Polar Plots and Nyquist Stability Criterion

> **Big-Picture Intuition:** Bode plots excel at quick sketching and design, yet their simple Gain Margin and Phase Margin rules can mislead us whenever an open-loop plant is already unstable, non-minimum-phase, conditionally stable, or contains pure time delay $e^{-sT}$. **Nyquist theory** solves this completely and rigorously. By tracing the complex vector $G(j\omega)H(j\omega)$ as a single continuous curve in the complex plane and invoking **Cauchy's Principle of Argument**, we can count the *exact* number of closed-loop poles trapped in the Right-Half Plane ($Z$) purely from open-loop frequency-response data—without ever factoring a high-order polynomial or approximating a transcendental delay.

```mermaid
mindmap
  root((Polar Plots and Nyquist Stability))
    Polar Plot Locus
      Magnitude and Phase Vector
      Start Point by System Type
      End Point by Relative Degree
      Axis Crossings and Inverse Polar
    Complex Variable Foundations
      Conformal Mapping
      Cauchy Principle of Argument
      Shift to Critical Point -1
    Nyquist Stability Criterion
      Clockwise RHP Contour
      Origin and jw Indentations
      Exact Formula N equals P minus Z
      Open-Loop Unstable and Conditional Stability
      Pure Time Delay Systems
    Relative Stability and Charts
      Geometric GM and PM
      PM to Damping Ratio Link
      Constant M and N Circles
      Nichols Chart
```

---

## 9.1 Polar Plots (Frequency-Response Locus)

**Intuition:** Whereas a Bode plot separates magnitude $|G(j\omega)|$ and phase $\angle G(j\omega)$ onto two separate graphs against $\log\omega$, a **polar plot** (also called a frequency-response locus) fuses both pieces of information into a single two-dimensional trajectory in the complex $G(j\omega)$-plane. At each frequency $\omega$, the open-loop transfer function evaluates to a complex number—a single vector (phasor) radiating from the origin with length $M(\omega) = |G(j\omega)|$ and angle $\phi(\omega) = \angle G(j\omega)$. Sweeping $\omega$ smoothly from $0^+$ to $+\infty$ causes the tip of this phasor to trace out a continuous curve parameterized by $\omega$.

### 9.1.1 Construction of polar plots $G(j\omega)$ in the complex plane as $\omega: 0^+ \to \infty$

To construct the polar plot of an open-loop transfer function $G(s)H(s)$ (written compactly as $G(s)$ for unity feedback), substitute $s = j\omega$ and express the resulting complex function in either **polar form** or **rectangular (Cartesian) form**:

$$
G(j\omega) = |G(j\omega)|\,\angle G(j\omega) = M(\omega)e^{j\phi(\omega)} = \operatorname{Re}\{G(j\omega)\} + j\,\operatorname{Im}\{G(j\omega)\} = u(\omega) + jv(\omega)
$$

where:
- $u(\omega) = M(\omega)\cos\phi(\omega)$ is the real-axis coordinate,
- $v(\omega) = M(\omega)\sin\phi(\omega)$ is the imaginary-axis coordinate,
- $\omega$ is an implicit parameter increasing along the curve from $\omega = 0^+$ to $\omega \to \infty$ (indicated by arrowheads pointing in the direction of increasing $\omega$).

**Systematic five-step hand-sketching protocol:**
1. **Determine the starting point ($\omega \to 0^+$):** Evaluate $\lim_{\omega \to 0^+} |G(j\omega)|$ and $\lim_{\omega \to 0^+} \angle G(j\omega)$.
2. **Determine the ending point ($\omega \to \infty$):** Evaluate $\lim_{\omega \to \infty} |G(j\omega)|$ and $\lim_{\omega \to \infty} \angle G(j\omega)$.
3. **Locate real-axis crossings:** Set $\operatorname{Im}\{G(j\omega)\} = 0$ (equivalently $\angle G(j\omega) = \pm 180^\circ, 0^\circ$) to find the phase crossover frequency $\omega_{pc}$ and exact real intercept $u(\omega_{pc})$.
4. **Locate imaginary-axis crossings:** Set $\operatorname{Re}\{G(j\omega)\} = 0$ (equivalently $\angle G(j\omega) = \pm 90^\circ, -270^\circ$) to find exact imaginary intercepts $j v(\omega)$.
5. **Check asymptotes (for Type $\ge 1$) and monotonicity:** For systems with integrators, $|G(j\omega)| \to \infty$ as $\omega \to 0^+$, so compute the exact real-part limit $\lim_{\omega \to 0^+} \operatorname{Re}\{G(j\omega)\}$ (or slope asymptote) to see *which side* of the imaginary axis the locus approaches from infinity.

### 9.1.2 Start point ($\omega \to 0^+$) governed by System Type and end point ($\omega \to \infty$) governed by relative degree $(n - m)$

Write any strictly proper minimum-phase open-loop transfer function in standard Bode time-constant form with System Type $N$ (number of poles at the origin), $m$ finite zeros, and $n$ total poles ($n = N + p_{\text{finite}}$, relative degree $r = n - m > 0$):

$$
G(j\omega) = \frac{K\prod_{i=1}^{m}(1 + j\omega T_{zi})}{(j\omega)^N \prod_{k=1}^{n-N}(1 + j\omega T_{pk})}
$$

**1. Low-frequency behavior ($\omega \to 0^+$) — governed by System Type $N$:**
As $\omega \to 0^+$, every finite factor $(1 + j\omega T) \to 1\angle 0^\circ$, leaving:

$$
G(j\omega) \xrightarrow{\omega \to 0^+} \frac{K}{(j\omega)^N} = \frac{K}{\omega^N}\angle(-90^\circ N)
$$

- **Type 0 ($N = 0$):** Starts on the **positive real axis** at finite point $K\angle 0^\circ$ (where $K = K_p$).
- **Type 1 ($N = 1$):** Starts at **infinity** along the negative imaginary direction ($\angle = -90^\circ$). To find its vertical asymptote, expand $(1 + j\omega T)^{-1} \approx 1 - j\omega T$ for small $\omega$:
  $$
  G(j\omega) \approx \frac{K}{j\omega}\left[1 + j\omega\left(\sum_{i=1}^m T_{zi} - \sum_{k=1}^{n-1} T_{pk}\right)\right] = K\left(\sum T_{zi} - \sum T_{pk}\right) - j\frac{K}{\omega}
  $$
  Thus, as $\omega \to 0^+$, the Type 1 locus is asymptotic to the vertical line $u = K\left(\sum T_{zi} - \sum T_{pk}\right)$. For an all-pole system ($m=0$), this line lies strictly in the **left-half plane** at $u = -K\sum T_{pk} < 0$.
- **Type 2 ($N = 2$):** Starts at **infinity** along the negative real direction ($\angle = -180^\circ$).
- **Type 3 ($N = 3$):** Starts at **infinity** along the positive imaginary direction ($\angle = -270^\circ = +90^\circ$).

**2. High-frequency behavior ($\omega \to \infty$) — governed by relative degree $(n - m)$:**
As $\omega \to \infty$, every $(1 + j\omega T) \to j\omega T = \omega T\angle +90^\circ$, so:

$$
G(j\omega) \xrightarrow{\omega \to \infty} \frac{K_{\text{hf}}}{(j\omega)^{n-m}} = \frac{K_{\text{hf}}}{\omega^{n-m}}\angle\big(-90^\circ(n-m)\big), \qquad K_{\text{hf}} = K\frac{\prod T_{zi}}{\prod T_{pk}}
$$

Because $n > m$ for every strictly proper physical system, the locus **terminates at the origin** tangent to the ray at angle $-90^\circ(n - m)$:
- $n - m = 1$: enters the origin from the **fourth quadrant** tangent to the negative imaginary axis ($-90^\circ$).
- $n - m = 2$: enters the origin from the **third quadrant** tangent to the negative real axis ($-180^\circ$).
- $n - m = 3$: enters the origin from the **second quadrant** tangent to the positive imaginary axis ($-270^\circ$).
- $n - m = 4$: enters the origin from the **first quadrant** tangent to the positive real axis ($-360^\circ$).

### 9.1.3 Polar plot archetypes for Type 0, Type 1, Type 2, and Type 3 systems

For all-pole minimum-phase plants $G(s) = \frac{K}{s^N\prod_{k=1}^{n-N}(1+sT_k)}$, the phase decreases monotonically from $-90^\circ N$ to $-90^\circ n$, rotating smoothly **clockwise** through $(n - N)$ quadrants as $\omega$ runs from $0^+$ to $\infty$:

| System Type $N$ | Low-$\omega$ Start ($\omega \to 0^+$) | High-$\omega$ End ($\omega \to \infty$) for $n - m = r$ | Canonical All-Pole Shape |
| :--- | :--- | :--- | :--- |
| **Type 0** ($N = 0$) | Finite point $(K, 0)$ at $0^\circ$ | Origin at $-90^\circ r$ | For $n=1$: exact lower semicircle in Q4 with diameter $[0, K]$. For $n=2$: Q4 $\to$ Q3 curve entering origin at $-180^\circ$. For $n=3$: Q4 $\to$ Q3 $\to$ Q2 crossing negative real axis once. |
| **Type 1** ($N = 1$) | $\infty$ along $-90^\circ$ (vertical asymptote $u = -K\sum T_{pk}$) | Origin at $-90^\circ r$ | For $n=1$ ($K/s$): entire negative imaginary axis. For $n=2$: entirely in Q3, never crosses negative real axis. For $n=3$: starts in Q3, crosses negative real axis into Q2, enters origin along $+j$ axis ($-270^\circ$). |
| **Type 2** ($N = 2$) | $\infty$ along $-180^\circ$ | Origin at $-90^\circ r$ | For $n=2$ ($K/s^2$): entire negative real axis. For $n=3$: starts in Q2 (or Q3 depending on pole/zero balance) and enters origin along $-270^\circ$. All-pole Type 2 with $n \ge 3$ lies entirely in Q2 (above negative real axis) with phase $< -180^\circ$ everywhere—inherently unstable under unity feedback without a lead zero. |
| **Type 3** ($N = 3$) | $\infty$ along $-270^\circ$ ($+90^\circ$) | Origin at $-90^\circ r$ | Starts in Q2/Q1 near $+j\infty$ and spirals clockwise through Q1 into the origin at $-360^\circ$ ($n=4$); always unstable without multiple phase-lead zeros. |

![Figure 9.1](./assets/Figure-9.1.png)
*Figure 9.1: Polar plot archetypes for all-pole minimum-phase Type 0, Type 1, Type 2, and Type 3 systems illustrating start directions $-90^\circ N$ as $\omega \to 0^+$ and origin arrival tangents $-90^\circ (n-m)$ as $\omega \to \infty$.*

### 9.1.4 Real-axis and imaginary-axis crossings and effect of adding poles, zeros, and transport lag

**Algebraic extraction of axis crossings:**
Multiply numerator and denominator of $G(j\omega)$ by the complex conjugate of the denominator so the denominator becomes strictly real and positive, $|D(j\omega)|^2$:

$$
G(j\omega) = \frac{N(j\omega)\,D^*(j\omega)}{|D(j\omega)|^2} = u(\omega) + jv(\omega)
$$

- **Real-axis crossing ($\omega = \omega_{pc}$):** Solve $v(\omega) = 0$ for $\omega > 0$, then substitute into $u(\omega_{pc})$. For example, for the Type 1 third-order plant $G(s) = \frac{K}{s(1+sT_1)(1+sT_2)}$:
  $$
  G(j\omega) = \frac{K}{j\omega\big[(1 - \omega^2 T_1 T_2) + j\omega(T_1 + T_2)\big]} = \frac{K}{-\omega^2(T_1 + T_2) + j\omega(1 - \omega^2 T_1 T_2)}
  $$
  Setting the imaginary part of the denominator to zero gives the exact phase crossover frequency and negative real-axis intercept:
  $$
  1 - \omega_{pc}^2 T_1 T_2 = 0 \implies \omega_{pc} = \frac{1}{\sqrt{T_1 T_2}}, \qquad G(j\omega_{pc}) = -\frac{K T_1 T_2}{T_1 + T_2}
  $$
- **Imaginary-axis crossing:** Solve $u(\omega) = 0$ for $\omega > 0$ and evaluate $j v(\omega)$.

**Geometric effect of adding poles, zeros, and pure time delay:**
1. **Adding an LHP pole $(1 + sT)^{-1}$:** Contributes up to $-90^\circ$ of extra phase lag, rotating the high-frequency tail of the polar plot **clockwise by $90^\circ$** (one full quadrant closer to or past the critical point $-1 + j0$), thereby **decreasing relative stability**.
2. **Adding a pole at the origin ($1/s$):** Rotates the *entire* polar plot clockwise by $90^\circ$ at every frequency (raising the System Type by 1), improving steady-state accuracy at the cost of a $90^\circ$ stability penalty.
3. **Adding an LHP zero $(1 + sT)$:** Contributes up to $+90^\circ$ of phase lead, rotating the high-frequency tail **counter-clockwise by $90^\circ$** away from $-1 + j0$, thereby **increasing relative stability** (the physical basis of PD and lead compensation).
4. **Adding an RHP zero $(1 - sT)$:** Leaves $|G(j\omega)|$ identical to an LHP zero, yet subtracts up to $90^\circ$ of phase (clockwise rotation), pushing the locus *toward* $-1 + j0$ and degrading stability.
5. **Adding pure transport lag $e^{-sT}$:** Because $|e^{-j\omega T}| = 1$ and $\angle e^{-j\omega T} = -\omega T\text{ rad}$, every point on the polar plot retains its exact distance from the origin while rotating clockwise by an ever-growing angle $\omega T$. For any strictly proper plant, this converts the high-frequency tail into an **infinite clockwise inward spiral** encircling the origin infinitely many times and crossing the negative real axis infinitely often.

### 9.1.5 Inverse polar plot ($1/G(j\omega)$) overview

The **inverse polar plot** graphs the reciprocal complex function $G^{-1}(j\omega) = \frac{1}{G(j\omega)}$ as $\omega$ varies from $0^+$ to $\infty$:

$$
\frac{1}{G(j\omega)} = \frac{1}{|G(j\omega)|}\,\angle\big(-\angle G(j\omega)\big)
$$

- **Why engineers use it:** For a non-unity feedback system with closed-loop transfer function $T(s) = \frac{G(s)}{1 + G(s)H(s)}$, taking the reciprocal linearizes the feedback path:
  $$
  \frac{1}{T(j\omega)} = \frac{1}{G(j\omega)} + H(j\omega)
  $$
  Thus, adding series dynamics or minor-loop feedback (such as tachometer feedback $H(s) = 1 + K_t s$) reduces to **simple vector addition** in the inverse plane.
- **Geometric behavior:** Type $N$ poles at the origin map to zeros at the origin of $1/G(j\omega)$ (starting at the origin along $+90^\circ N$), while high frequencies ($\omega \to \infty$) expand outward toward infinity along $+90^\circ(n-m)$, rotating counter-clockwise as $\omega$ increases. The critical stability point remains $-1 + j0$ (since $1/(-1) = -1$).

---

## 9.2 Complex-Variable Foundations for Nyquist Theory

**Intuition:** Suppose you walk once around a closed fence enclosing a field that contains hidden mines (zeros of the closed-loop characteristic polynomial in the Right-Half Plane). Even if you never step inside the field, **Cauchy's Principle of Argument** guarantees that a compass needle tracking the phase of a rational function along the fence records one complete $360^\circ$ spin for every mine inside—allowing us to detect closed-loop instability strictly from boundary measurements along the $j\omega$-axis.

### 9.2.1 Conformal mapping from the $s$-plane to the $F(s) = 1 + G(s)H(s)$ plane

Let the closed-loop characteristic equation of a negative-feedback system be written in rational form via the **return difference** function $F(s)$:

$$
F(s) = 1 + G(s)H(s) = 1 + \frac{N_G(s)N_H(s)}{D_G(s)D_H(s)} = \frac{D_G(s)D_H(s) + N_G(s)N_H(s)}{D_G(s)D_H(s)} = K_0 \frac{\prod_{i=1}^{n}(s - z_i)}{\prod_{k=1}^{n}(s - p_k)}
$$

Observe the two crucial identities locked inside $F(s)$:
1. The **zeros** of $F(s)$ ($z_i$) are precisely the **closed-loop poles** of the feedback system.
2. The **poles** of $F(s)$ ($p_k$) are precisely the **open-loop poles** of $G(s)H(s)$.

Because $F(s)$ is a single-valued analytic (meromorphic) function of the complex variable $s$ everywhere except at its isolated poles $p_k$, it defines a **conformal mapping** (angle-preserving in both magnitude and orientation at all points where $F'(s) \ne 0$) from points $s$ on any closed contour $\Gamma_s$ in the $s$-plane to a corresponding closed image contour $\Gamma_F$ in the $F(s)$-plane.

> [!important]
> **Critical Mapping Rule (Left-Hand / Right-Hand Interior Rule):** Because a conformal mapping preserves orientation, any region lying to the **right** of a directed contour $\Gamma_s$ in the $s$-plane maps to the region lying to the **right** of the image contour $\Gamma_F$ in the $F(s)$-plane as you walk along both curves in the direction of their arrowheads.

### 9.2.2 Cauchy's Principle of Argument: encirclements of the origin ($N = P - Z$)

Let $\Gamma_s$ be a closed, simple, **clockwise (CW)** contour in the $s$-plane that passes through *no* poles or zeros of $F(s)$, and encloses exactly $Z$ zeros and $P$ poles of $F(s)$ (counted with multiplicity) in its interior.

**Step-by-step derivation:**
Take the complex argument (angle) of the factored return difference:

$$
\angle F(s) = \sum_{i=1}^{n} \angle(s - z_i) - \sum_{k=1}^{n} \angle(s - p_k)
$$

Now trace $s$ once completely around the **clockwise** closed contour $\Gamma_s$ and sum the net change in angle $\Delta_{\Gamma_s} \angle F(s)$:
- **Zero $z_i$ inside $\Gamma_s$:** The vector $(s - z_i)$ sweeps one full clockwise revolution, contributing $\Delta\angle(s - z_i) = -2\pi\text{ rad}$.
- **Zero $z_i$ outside $\Gamma_s$:** The vector $(s - z_i)$ oscillates back and forth and returns to its starting angle, contributing $\Delta\angle(s - z_i) = 0$.
- **Pole $p_k$ inside $\Gamma_s$:** The vector $(s - p_k)$ sweeps $-2\pi\text{ rad}$, and because it carries a minus sign in $\angle F(s)$, it contributes $-(-2\pi) = +2\pi\text{ rad}$.
- **Pole $p_k$ outside $\Gamma_s$:** Contributes $0$.

Summing across all $Z$ enclosed zeros and $P$ enclosed poles yields the exact net angular change of $F(s)$ around the origin:

$$
\Delta_{\Gamma_s} \angle F(s) = Z(-2\pi) - P(-2\pi) = 2\pi(P - Z)
$$

Dividing by $2\pi$ gives **Cauchy's Principle of Argument**:

$$
N = P - Z
$$

where:
- $N = \frac{1}{2\pi}\Delta_{\Gamma_s}\angle F(s)$ is the net number of **counter-clockwise (CCW)** encirclements of the **origin** of the $F(s)$-plane by $\Gamma_F$ (equivalently, $N_{\text{CW}} = Z - P$ is the net number of **clockwise** encirclements),
- $P$ is the number of poles of $F(s)$ enclosed by $\Gamma_s$,
- $Z$ is the number of zeros of $F(s)$ enclosed by $\Gamma_s$.

> [!warning]
> **Sign-Convention Check Across Textbooks:**
> - **Nagrath-Gopal & Ogata (CCW convention):** Define $N$ as net **counter-clockwise (CCW)** encirclements $\implies N = P - Z$, so $Z = P - N$.
> - **Nise (CW convention):** Defines $N_{\text{CW}}$ as net **clockwise (CW)** encirclements $\implies N_{\text{CW}} = Z - P$, so $Z = P + N_{\text{CW}}$.
> Both equations are algebraically identical ($N = -N_{\text{CW}}$). In these notes we standardize on **$N$ = CCW encirclements $\implies N = P - Z$** and always state the direction explicitly.

### 9.2.3 Shifting the critical point from the origin of $1 + G(s)H(s)$ to $-1 + j0$ of $G(s)H(s)$

Notice that $F(s)$ and the open-loop transfer function $L(s) = G(s)H(s)$ differ only by a constant real translation of $+1$:

$$
G(s)H(s) = F(s) - 1
$$

Geometrically, subtracting $1$ shifts the entire $\Gamma_F$ curve rigid-body to the **left by $1$ unit** without altering its shape, orientation, or winding count. Under this horizontal shift:
- The **origin** $0 + j0$ of the $F(s) = 1 + G(s)H(s)$ plane maps identically to the **critical point** $-1 + j0$ in the $G(s)H(s)$ plane.
- Therefore, encircling the origin of the $F(s)$-plane $N$ times CCW is topologically identical to **encircling the critical point $(-1 + j0)$ of the $G(s)H(s)$-plane $N$ times CCW**.

This single coordinate shift is the genius of Harry Nyquist's 1932 paper: we never need to compute or plot $1 + G(s)H(s)$ for different gains $K$. We simply plot the open-loop locus $G(j\omega)H(j\omega)$ once and inspect how it wraps around the point $-1 + j0$ (or equivalently, plot the unit-gain locus $G_1(j\omega)H(j\omega)$ and slide the critical point along the negative real axis to $-1/K + j0$).

![Figure 9.2](./assets/Figure-9.2.png)
*Figure 9.2: Cauchy's Principle of Argument mapping a clockwise contour $\Gamma_s$ enclosing $Z$ zeros and $P$ poles in the $s$-plane onto $\Gamma_F$ around the origin of $F(s) = 1 + G(s)H(s)$, and translating the critical point horizontally to $-1 + j0$ in the $G(s)H(s)$ plane.*

---

## 9.3 The Nyquist Stability Criterion

**Intuition:** To prove a closed-loop system is stable, we need to verify that **zero** closed-loop poles lie in the Right-Half Plane ($Z = 0$). So we stretch our Cauchy contour $\Gamma_s$ until its fence surrounds the *entire* Right-Half $s$-Plane. The open-loop poles inside that fence ($P$) are already known from the open-loop denominator; counting encirclements ($N$) of $-1 + j0$ immediately tells us $Z = P - N$.

```mermaid
flowchart TD
    A["Inspect open-loop G(s)H(s)"] --> B["Count RHP open-loop poles P"]
    A --> C{"Any open-loop poles on jw-axis or origin?"}
    C -- No --> D["Form standard CW Nyquist contour"]
    C -- Yes --> E["Indent contour into RHP with small semicircle radius epsilon"]
    D --> F["Map +jw polar plot, infinite semicircle, and -jw mirror"]
    E --> G["Map +jw polar plot, infinite semicircle, -jw mirror, and infinite indentation arcs"]
    F --> H["Count net CCW encirclements N of critical point -1 + j0"]
    G --> H
    H --> I["Compute RHP closed-loop poles: Z = P - N"]
    I --> J{"Is Z equal to 0?"}
    J -- Yes --> K["Closed-loop system is STABLE"]
    J -- No --> L["Closed-loop system is UNSTABLE with Z poles in RHP"]
```

### 9.3.1 Construction of the standard clockwise Nyquist contour enclosing the entire open RHP

To enclose the entire open Right-Half Plane ($\operatorname{Re}(s) > 0$), define the **Nyquist contour** $\Gamma_s$ traversed in the **clockwise (CW)** direction as the union of two segments (assuming initially no poles of $G(s)H(s)$ lie on the imaginary axis):

1. **Segment $C_1$ (Imaginary axis, upward):** Runs along the imaginary axis $s = j\omega$ from $\omega = -\infty$ to $\omega = +\infty$ (often split into $C_{1}^+$ for $\omega: 0^+ \to +\infty$ and $C_{1}^-$ for $\omega: -\infty \to 0^-$).
2. **Segment $C_2$ (Infinite right-half semicircle, clockwise):** Closes the loop across the far right-half plane via:
   $$
   s = \lim_{R \to \infty} R e^{j\theta}, \qquad \theta \text{ sweeps clockwise from } +\frac{\pi}{2} \text{ through } 0 \text{ to } -\frac{\pi}{2}
   $$

As $R \to \infty$, every finite point in the open RHP ($\operatorname{Re}(s) > 0$) falls strictly inside $\Gamma_s$.

### 9.3.2 Indenting the Nyquist contour around poles on the $j\omega$-axis and at the origin (infinitesimal semicircle mapping to infinite arc)

Cauchy's Principle of Argument forbids $\Gamma_s$ from passing directly through any pole of $G(s)H(s)$. Whenever the open-loop transfer function has a pole of multiplicity $N$ at the origin (Type $N \ge 1$ system) or simple poles at $\pm j\omega_0$ on the imaginary axis, we **indent** $\Gamma_s$ around each $j\omega$-axis pole using an **infinitesimal right-hand semicircle** of radius $\varepsilon \to 0^+$ that detours slightly into the RHP, thereby **excluding** all $j\omega$-axis poles from the interior of $\Gamma_s$ (so they are *not* counted in $P$).

**Exact mapping derivation for a Type $N$ origin indentation ($C_4$):**
Along the infinitesimal semicircle around $s = 0$ moving upward from $s = -j\varepsilon$ to $s = +j\varepsilon$:

$$
s = \lim_{\varepsilon \to 0^+} \varepsilon e^{j\phi}, \qquad \phi \text{ sweeps counter-clockwise from } -\frac{\pi}{2} \text{ through } 0 \text{ to } +\frac{\pi}{2}
$$

Substituting into the low-frequency dominant term $G(s)H(s) \approx \frac{K}{s^N}$:

$$
G(\varepsilon e^{j\phi})H(\varepsilon e^{j\phi}) \approx \frac{K}{\varepsilon^N e^{jN\phi}} = \underbrace{\left(\frac{K}{\varepsilon^N}\right)}_{\to\, \infty} e^{-jN\phi}
$$

As $\phi$ increases from $-\frac{\pi}{2}$ to $+\frac{\pi}{2}$ (a $+\pi$ sweep), the mapped angle $-N\phi$ sweeps **clockwise** from $+\frac{N\pi}{2}$ to $-\frac{N\pi}{2}$—a total clockwise angular sweep of **$N \times 180^\circ$ at infinite radius**:
- **Type 1 ($N = 1$):** One **clockwise** semicircle ($180^\circ$) at $\infty$, sweeping from $+90^\circ$ (top of $+j$ axis) through $0^\circ$ (right half) to $-90^\circ$ (bottom of $-j$ axis).
- **Type 2 ($N = 2$):** One full **clockwise** circle ($360^\circ$) at $\infty$, sweeping from $+180^\circ$ through $+90^\circ, 0^\circ, -90^\circ$ to $-180^\circ$.
- **Type 3 ($N = 3$):** $1.5$ **clockwise** revolutions ($540^\circ$) at $\infty$.

Similarly, an indentation of radius $\varepsilon \to 0^+$ around a simple pole at $s = +j\omega_0$ ($\phi: -\frac{\pi}{2} \to +\frac{\pi}{2}$) maps to a $180^\circ$ **clockwise** infinite arc connecting $\omega = \omega_0^-$ to $\omega = \omega_0^+$.

> [!tip]
> **Sanity-Check Shortcut for Closing Infinite Arcs:** You never have to guess which way to swing the infinite closure! Because $\Gamma_s$ detours **to the right** into the RHP (turning CW at the entry corner, sweeping CCW along the small semicircle, and turning CW to rejoin the $+j\omega$ axis), the conformal mapping guarantees that at infinity the image always swings **clockwise** by $N \cdot 180^\circ$ from the $\omega = 0^-$ end of the mirror curve to the $\omega = 0^+$ start of the polar plot.

### 9.3.3 Mapping each segment of the Nyquist contour: $+j\omega$ axis, infinite semicircle, $-j\omega$ mirror image, and indentations

Mapping the four canonical segments of $\Gamma_s$ builds the complete **Nyquist plot** $\Gamma_{GH}$:

| Segment of $\Gamma_s$ | $s$-Plane Path | Mapped Image in $G(s)H(s)$-Plane |
| :--- | :--- | :--- |
| **$C_1^+$ (Positive $j\omega$-axis)** | $s = j\omega$, $\omega: 0^+ \to +\infty$ | Exact **polar plot** $G(j\omega)H(j\omega)$ traced in direction of increasing $\omega$. |
| **$C_2$ (Infinite RHP semicircle)** | $s = R e^{j\theta}$, $R \to \infty$, $\theta: +\frac{\pi}{2} \to -\frac{\pi}{2}$ | For strictly proper plants ($n > m$): collapses to the **origin** $0 + j0$ (infinitesimal CCW arc of angle $(n-m)\pi$). For biproper plants ($n = m$): maps to the single finite real point $\lim_{s \to \infty} G(s)H(s)$. |
| **$C_1^-$ (Negative $j\omega$-axis)** | $s = j\omega$, $\omega: -\infty \to 0^-$ | **Exact mirror image of $C_1^+$ across the real axis**, because real coefficients guarantee $G(-j\omega)H(-j\omega) = \big[G(j\omega)H(j\omega)\big]^*$, with arrowheads flowing from $\omega = -\infty$ back toward $\omega = 0^-$. |
| **$C_4$ (Origin / $j\omega$-axis indentation)** | $s = \varepsilon e^{j\phi}$, $\varepsilon \to 0^+$, $\phi: -\frac{\pi}{2} \to +\frac{\pi}{2}$ | **Clockwise infinite arc** of radius $\to \infty$ spanning angle $N \cdot 180^\circ$ connecting $C_1^-$ ($\omega = 0^-$) continuously to $C_1^+$ ($\omega = 0^+$). |

![Figure 9.3](./assets/Figure-9.3.png)
*Figure 9.3: Standard clockwise Nyquist contour $\Gamma_s$ enclosing the open RHP with infinitesimal right-hand indentations around origin and $j\omega$-axis poles, alongside the four mapped segments forming the complete closed Nyquist plot $\Gamma_{GH}$.*

### 9.3.4 Exact stability criterion $N = P - Z$ (where $N$ = CCW encirclements of $-1 + j0$, or $-N_{\text{CW}}$, $P$ = RHP open-loop poles, $Z$ = RHP closed-loop poles)

Combining Cauchy's Principle of Argument (§9.2.2) with the horizontal translation to $-1 + j0$ (§9.2.3) and the RHP-enclosing Nyquist contour (§9.3.1–§9.3.3) yields the **Nyquist Stability Criterion**:

$$
N = P - Z \qquad \Longleftrightarrow \qquad Z = P - N = P + N_{\text{CW}}
$$

where:
- **$P$** = number of open-loop poles of $G(s)H(s)$ strictly inside the open RHP ($\operatorname{Re}(s) > 0$),
- **$Z$** = number of closed-loop poles (zeros of $1 + G(s)H(s)$) strictly inside the open RHP ($\operatorname{Re}(s) > 0$),
- **$N$** = net number of **counter-clockwise (CCW)** encirclements of the critical point $(-1 + j0)$ by the complete Nyquist plot $\Gamma_{GH}$ (so $N = -N_{\text{CW}}$).

**Closed-loop stability theorem:**
> A closed-loop feedback system is **asymptotically stable** if and only if $Z = 0$, which requires:
> $$N = P \qquad (\text{equivalently } N_{\text{CW}} = -P)$$
> That is, the Nyquist plot of $G(s)H(s)$ must encircle the critical point $(-1 + j0)$ in the **counter-clockwise** direction a number of times exactly equal to the number of open-loop RHP poles $P$—and must **not** pass directly through $(-1 + j0)$ (passing through $-1 + j0$ implies at least one closed-loop pole lies on the $j\omega$-axis, indicating marginal stability or sustained oscillation).

**How to count $N$ infallibly (Ray-Crossing Method):**
Draw any straight ray from the critical point $(-1 + j0)$ out to infinity (commonly straight along the negative real axis to $-\infty$ or vertically upward). Count every branch crossing of the Nyquist plot across that ray:
- Assign **$+1$** if the directed curve crosses the ray **counter-clockwise** relative to $(-1 + j0)$ (e.g., crossing the ray left-of-$-1$ going downward, or crossing an upward ray from right to left).
- Assign **$-1$** if the directed curve crosses the ray **clockwise** relative to $(-1 + j0)$.
The algebraic sum is identically $N$.

### 9.3.5 Special case for open-loop stable systems ($P = 0$) vs. open-loop unstable systems ($P > 0$)

1. **Open-loop stable systems ($P = 0$ — Simplified Nyquist Criterion):**
   When $G(s)H(s)$ has no poles in the open RHP ($P = 0$; poles at the origin or on the $j\omega$-axis are excluded by indentations and still give $P = 0$), the closed-loop stability condition $Z = P - N = 0$ simplifies to:
   $$
   N = 0
   $$
   The Nyquist plot must have **zero net encirclements** of $-1 + j0$. Furthermore, for minimum-phase systems whose polar plot crosses the negative real axis only once, this reduces directly to the classical Bode rule: at $\omega_{pc}$, $|G(j\omega_{pc})H(j\omega_{pc})| < 1$ (point $-1 + j0$ stays to the *left* of the polar plot as you walk in increasing $\omega$).

2. **Open-loop unstable systems ($P > 0$ — Full Nyquist Criterion required):**
   Consider an inherently unstable plant such as an inverted pendulum or magnetic levitation coil with $P = 1$ pole in the RHP, e.g. $G(s) = \frac{K}{s - a}$ ($a > 0$).
   - Its polar plot is a semicircle in the upper-left/lower-left plane starting on the negative real axis at $-K/a$ ($\omega = 0$) and moving **counter-clockwise** into the origin along $-90^\circ$ (since $\angle(j\omega - a) = 180^\circ - \arctan(\omega/a)$ decreases from $180^\circ$ to $90^\circ$, so $-\angle(j\omega - a)$ increases from $-180^\circ$ to $-90^\circ$).
   - Completing the mirror image forms a full **CCW circle** centered at $(-K/(2a), 0)$ passing through $(-K/a, 0)$ and $(0, 0)$.
   - If $K < a$, $-1 + j0$ lies *outside* the circle $\implies N = 0 \implies Z = P - N = 1 - 0 = 1$ (**unstable**).
   - If $K > a$, $-1 + j0$ lies *inside* the CCW circle $\implies N = +1 \implies Z = P - N = 1 - 1 = 0$ (**stabilized!**).
   - **Key insight:** An open-loop unstable plant **requires** a minimum gain (and corresponding CCW encirclements) to achieve closed-loop stability—something a naive "no encirclements" rule or basic Bode margin check completely misses!

### 9.3.6 Conditionally stable systems (multiple crossings of the negative real axis)

A feedback system is **conditionally stable** if it is stable only within a bounded intermediate range of loop gain $K_{\min} < K < K_{\max}$, becoming unstable if $K$ is either **increased too high** *or* **decreased too low**.

**Geometric mechanism on the Nyquist plot:**
Consider an open-loop stable ($P = 0$) plant whose polar plot $G_1(j\omega)H(j\omega)$ (with $K$ factored out) bends across the negative real axis **at least twice** (for example, a Type 2 system stabilized by a lead zero, or a system with a low-frequency lag pair followed by high-frequency poles):
- Let the polar plot cross the negative real axis at two distinct points: $-a$ (crossing upward, CW) and $-b$ (crossing downward, CCW), with $0 < b < a$.
- Rather than rescaling the entire plot by $K$, fix the plot of $G_1(j\omega)H(j\omega)$ and place the effective critical point at **$-1/K + j0$**.
- As $K$ increases from $0$ to $\infty$, the critical point $-1/K$ slides from $-\infty$ toward the origin $0^-$:
  - **Region 1 ($-1/K < -a$, i.e., $0 < K < 1/a$):** Outside the entire plot $\implies N = 0 \implies Z = 0$ (or for Type 2 with loop opening leftward, $N = -2 \implies Z = 2$, unstable).
  - **Region 2 ($-a < -1/K < -b$, i.e., $1/a < K < 1/b$):** The CW and CCW loops cancel (or leave $-1/K$ in a $N = 0$ pocket) $\implies Z = 0$ (**stable window**).
  - **Region 3 ($-b < -1/K < 0$, i.e., $K > 1/b$):** Enclosed clockwise twice $\implies N = -2 \implies Z = 2$ (**unstable**).

> [!warning]
> **Saturation Hazard in Conditionally Stable Systems:** In hardware, when a large reference step or disturbance drives an actuator (op-amp, motor driver, hydraulic valve) into **saturation**, the effective incremental loop gain $K_{\text{eff}}$ drops sharply. In a conditionally stable system, that drop can push $K_{\text{eff}}$ below $K_{\min}$ into the low-gain unstable region, locking the system into a violent oscillation or latched saturation!

### 9.3.7 Nyquist stability of systems with pure time delay ($e^{-sT}$)

Whereas the Routh-Hurwitz criterion and standard Root Locus apply only to **rational polynomials** in $s$ (forcing crude Padé approximations for time delay), the Nyquist Stability Criterion handles transcendental pure transport lag $e^{-sT}$ **with zero approximation**.

Write the delayed open-loop transfer function as:

$$
G_d(s)H(s) = G_0(s)H(s)\,e^{-sT}
$$

1. **Poles in RHP:** Because $e^{-sT}$ is analytic everywhere in the finite $s$-plane and has no finite poles or zeros, $P$ is identical to that of the delay-free plant $G_0(s)H(s)$, and along the infinite RHP semicircle $s = Re^{j\theta}$ ($\operatorname{Re}(s) > 0$), $|e^{-sT}| = e^{-RT\cos\theta} \to 0$.
2. **Mapping on the $+j\omega$-axis:**
   $$
   |G_d(j\omega)H(j\omega)| = |G_0(j\omega)H(j\omega)|, \qquad \angle G_d(j\omega)H(j\omega) = \angle G_0(j\omega)H(j\omega) - \omega T\text{ (rad)}
   $$
3. **Exact Maximum Allowable Dead Time ($T_{\max}$):**
   Since the delay leaves the gain crossover frequency $\omega_{gc}$ (where $|G_0(j\omega_{gc})H(j\omega_{gc})| = 1$) completely unchanged, the system crosses into instability the instant the extra phase lag $\omega_{gc} T$ consumes the entire delay-free Phase Margin $\text{PM}_0$ (in radians):
   $$
   \omega_{gc} T_{\max} = \text{PM}_0\text{ (rad)} \implies T_{\max} = \frac{\text{PM}_0\text{ (rad)}}{\omega_{gc}} = \frac{\pi}{180^\circ}\cdot\frac{\text{PM}_0^\circ}{\omega_{gc}}
   $$

![Figure 9.4](./assets/Figure-9.4.png)
*Figure 9.4: (a) Conditionally stable Nyquist plot crossing the negative real axis at $-a$ and $-b$ creating a bounded stable window $1/a < K < 1/b$ for the sliding critical point $-1/K$, and (b) inward spiral deformation of a polar plot induced by pure transport lag $e^{-j\omega T}$.*

---

## 9.4 Relative Stability Margins and Closed-Loop Frequency Charts

**Intuition:** Knowing that a Nyquist plot avoids $(-1 + j0)$ confirms absolute stability, but in real engineering a curve grazing $(-0.99 + j0)$ will ring violently and go unstable at the slightest temperature drift or component tolerance. Relative stability measures **how far** the Nyquist locus stays away from the critical point $(-1 + j0)$—in gain, in phase, and in shortest Euclidean distance—and graphical overlays ($M$-circles, $N$-circles, Nichols chart) let us read the *entire* closed-loop frequency response directly off the open-loop curve.

### 9.4.1 Geometric interpretation of Gain Margin (GM) and Phase Margin (PM) on the Nyquist plot

On the complex $G(j\omega)H(j\omega)$ plane, draw the **unit circle** $|G(j\omega)H(j\omega)| = 1$ centered at the origin and mark the critical point $(-1 + j0)$:

1. **Gain Margin ($\text{GM}$):**
   Let the polar plot cross the negative real axis ($\angle G(j\omega_{pc})H(j\omega_{pc}) = -180^\circ$) at coordinate $(-a, 0)$, where $a = |G(j\omega_{pc})H(j\omega_{pc})|$.
   $$
   \text{GM} = \frac{1}{a} = \frac{1}{|G(j\omega_{pc})H(j\omega_{pc})|}, \qquad \text{GM}_{\text{dB}} = -20\log_{10} a
   $$
   - Geometrically, $\text{GM}$ is the multiplicative factor by which the polar plot can be radially scaled outward before the intercept $(-a, 0)$ expands to hit $(-1, 0)$.
   - For a stable minimum-phase system, $0 < a < 1 \implies \text{GM} > 1$ ($\text{GM}_{\text{dB}} > 0\text{ dB}$).

2. **Phase Margin ($\text{PM}$):**
   Let the polar plot intersect the **unit circle** at frequency $\omega_{gc}$ (where $|G(j\omega_{gc})H(j\omega_{gc})| = 1$).
   $$
   \text{PM} = 180^\circ + \angle G(j\omega_{gc})H(j\omega_{gc})
   $$
   - Geometrically, $\text{PM}$ is the **angular arc along the unit circle** measured counter-clockwise from the negative real axis ($-180^\circ$) to the unit-circle intersection vector $G(j\omega_{gc})H(j\omega_{gc})$. It equals the exact extra phase lag required to rotate the intersection point clockwise onto $(-1 + j0)$.

3. **Vector Margin / Stability Margin ($s_m$) — the modern robustness metric:**
   A system can simultaneously possess generous GM *and* generous PM yet still pass dangerously close to $(-1 + j0)$ at an intermediate frequency! The exact shortest Euclidean distance from the Nyquist locus to $(-1 + j0)$ is the **vector margin** $s_m$, which equals the inverse of the **peak sensitivity** $M_s$:
   $$
   s_m = \min_{\omega} \big|1 + G(j\omega)H(j\omega)\big| = \frac{1}{\|S\|_\infty} = \frac{1}{M_s}
   $$
   Because $\min_\omega |1 + L(j\omega)|$ measures the radius of the largest circle centered at $(-1 + j0)$ that does not touch the Nyquist curve, a healthy design targets $M_s \le 2.0$ ($s_m \ge 0.5$), which automatically guarantees $\text{GM} \ge 2$ ($6\text{ dB}$) and $\text{PM} \ge 29^\circ$.

### 9.4.2 Analytical correlation between Phase Margin and damping ratio ($\text{PM} \approx 100\zeta$ for $\zeta \le 0.6$)

**Intuition:** Phase margin is an open-loop frequency-domain metric, while damping ratio $\zeta$ controls closed-loop time-domain overshoot. How tightly are they linked? We can derive the *exact* closed-form relationship for the prototype unity-feedback second-order system.

**Step-by-step derivation:**
Consider the standard prototype open-loop transfer function whose unity-feedback closed-loop response is $T(s) = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$:

$$
G(s) = \frac{\omega_n^2}{s(s + 2\zeta\omega_n)} \implies G(j\omega) = \frac{1}{j u(j u + 2\zeta)}, \qquad u \triangleq \frac{\omega}{\omega_n}
$$

**Step 1 — Find the normalized gain crossover frequency $u_{gc} = \omega_{gc}/\omega_n$:**
Set $|G(j\omega_{gc})| = 1$:

$$
\frac{1}{u_{gc}\sqrt{u_{gc}^2 + 4\zeta^2}} = 1 \implies u_{gc}^4 + 4\zeta^2 u_{gc}^2 - 1 = 0
$$

Solving this quadratic equation in $u_{gc}^2$ and taking the positive real root yields:

$$
u_{gc}^2 = \frac{-4\zeta^2 + \sqrt{16\zeta^4 + 4}}{2} = \sqrt{4\zeta^4 + 1} - 2\zeta^2 \implies \frac{\omega_{gc}}{\omega_n} = \sqrt{\sqrt{4\zeta^4 + 1} - 2\zeta^2}
$$

**Step 2 — Evaluate the exact Phase Margin:**
The phase of $G(j\omega)$ is $\angle G(j\omega) = -90^\circ - \arctan\left(\frac{u}{2\zeta}\right)$, so:

$$
\text{PM} = 180^\circ + \angle G(j\omega_{gc}) = 90^\circ - \arctan\left(\frac{u_{gc}}{2\zeta}\right) = \arctan\left(\frac{2\zeta}{u_{gc}}\right)
$$

Substituting $u_{gc}$ yields the **exact analytical formula** relating Phase Margin and $\zeta$:

$$
\text{PM} = \arctan\left(\frac{2\zeta}{\sqrt{\sqrt{4\zeta^4 + 1} - 2\zeta^2}}\right)
$$

**Step 3 — Linear engineering approximation:**
For small-to-moderate damping ($\zeta \le 0.6$), expanding the exact curve shows it is nearly linear through the origin with slope $\approx 100^\circ$ per unit $\zeta$ (for instance, $\zeta = 0.5 \implies u_{gc} \approx 0.786 \implies \text{PM} = \arctan(1/0.786) = 51.8^\circ$; $\zeta = 0.6 \implies \text{PM} = 59.2^\circ$):

$$
\text{PM}^\circ \approx 100\,\zeta \qquad \Longleftrightarrow \qquad \zeta \approx \frac{\text{PM}^\circ}{100} \qquad (0 \le \zeta \le 0.6)
$$

> [!important]
> **Design Rule of Thumb:** To achieve a clean underdamped transient with $\zeta \in [0.45, 0.65]$ (overshoot $7\%\text{–}20\%$), target a **Phase Margin of $45^\circ\text{–}65^\circ$** and a **Gain Margin of at least $6\text{–}12\text{ dB}$**. Note also that the Gain Margin of the ideal prototype second-order plant is $\text{GM} = \infty$ because its phase only approaches $-180^\circ$ asymptotically as $\omega \to \infty$; any finite GM in practice comes from higher-order poles or time delay.

### 9.4.3 Constant-magnitude ($M$) circles and constant-phase ($N$) circles in the $G(j\omega)$ plane

**Intuition:** Suppose you have plotted the *open-loop* polar locus $G(j\omega)$ for a unity-feedback system ($H(s) = 1$). Can you read the *closed-loop* magnitude $M(\omega) = |T(j\omega)|$ and closed-loop phase $\alpha(\omega) = \angle T(j\omega)$ directly off the same plane without re-computing $T(j\omega)$ point by point? Yes—curves of constant closed-loop magnitude $M$ and constant closed-loop phase $\alpha$ form two orthogonal families of **circles** in the $G(j\omega)$-plane!

Let $G(j\omega) = x + jy$. The unity-feedback closed-loop frequency response is:

$$
T(j\omega) = \frac{G(j\omega)}{1 + G(j\omega)} = \frac{x + jy}{(1 + x) + jy} = M e^{j\alpha}
$$

**1. Derivation of Constant-Magnitude ($M$) Circles:**
Take the squared magnitude:

$$
M^2 = \frac{x^2 + y^2}{(1 + x)^2 + y^2} \implies M^2\big(1 + 2x + x^2 + y^2\big) = x^2 + y^2
$$

Collect terms in $x$ and $y$:

$$
(1 - M^2)x^2 + (1 - M^2)y^2 - 2M^2 x = M^2
$$

- **Case $M = 1$:** Reduces to $-2x = 1 \implies x = -\frac{1}{2}$ (a vertical straight line halfway between $0$ and $-1$).
- **Case $M \ne 1$:** Divide by $(1 - M^2)$ and complete the square in $x$:
  $$
  x^2 + \frac{2M^2}{M^2 - 1}x + \left(\frac{M^2}{M^2 - 1}\right)^2 + y^2 = \left(\frac{M^2}{M^2 - 1}\right)^2 - \frac{M^2}{M^2 - 1} = \frac{M^2}{(M^2 - 1)^2}
  $$
  $$
  \left(x + \frac{M^2}{M^2 - 1}\right)^2 + y^2 = \left(\frac{M}{M^2 - 1}\right)^2
  $$

Every constant-$M$ locus is an exact circle with:

$$
\text{Center } C_M = \left(-\frac{M^2}{M^2 - 1},\; 0\right), \qquad \text{Radius } R_M = \left|\frac{M}{M^2 - 1}\right|
$$

- For **$M > 1$:** Circles lie to the **left** of $x = -\frac{1}{2}$, shrinking tightly around the critical point $(-1, 0)$ as $M \to \infty$. The largest $M$-circle tangent to the polar plot $G(j\omega)$ immediately reveals the **closed-loop resonant peak $M_r$**, and the frequency at the point of tangency is the **resonant frequency $\omega_r$**!
- For **$M < 1$:** Circles lie to the **right** of $x = -\frac{1}{2}$, shrinking around the origin $(0, 0)$ as $M \to 0$.

**2. Derivation of Constant-Phase ($N$) Circles:**
Let $N \triangleq \tan\alpha$, where $\alpha = \angle T(j\omega)$ is the closed-loop phase angle:

$$
\alpha = \angle(x + jy) - \angle\big((1+x) + jy\big) \implies N = \tan\alpha = \frac{\frac{y}{x} - \frac{y}{1+x}}{1 + \frac{y^2}{x(1+x)}} = \frac{y}{x^2 + x + y^2}
$$

Rearranging and completing the square in both $x$ and $y$:

$$
x^2 + x + y^2 - \frac{1}{N}y = 0 \implies \left(x + \frac{1}{2}\right)^2 + \left(y - \frac{1}{2N}\right)^2 = \frac{1}{4} + \frac{1}{4N^2}
$$

Every constant-$N$ locus is an exact circle passing through both the origin $(0,0)$ and the critical point $(-1, 0)$ with:

$$
\text{Center } C_N = \left(-\frac{1}{2},\; \frac{1}{2N}\right), \qquad \text{Radius } R_N = \frac{\sqrt{N^2 + 1}}{2|N|}
$$

### 9.4.4 Nichols chart (log-magnitude vs. phase) and closed-loop frequency response extraction

**Intuition:** While $M$- and $N$-circles on the linear polar plot are theoretically exact, scaling the loop gain $K$ radially stretches the entire polar plot (forcing you to redraw it for every trial gain). Nathaniel Nichols solved this by transforming the polar plane—along with its $M$- and $N$-circles—into **log-magnitude (dB) versus phase (degrees)** coordinates.

In the **Nichols chart**:
- **Horizontal axis:** Open-loop phase $\angle G(j\omega)$ in degrees (typically spanning $-360^\circ$ to $0^\circ$, with critical point at $(-180^\circ,\, 0\text{ dB})$).
- **Vertical axis:** Open-loop log-magnitude $20\log_{10}|G(j\omega)|$ in dB.
- **Background grid:** The deformed images of the constant-$M$ circles (closed oval contours nested around $(-180^\circ,\, 0\text{ dB})$ for $M_{\text{dB}} > 0$) and constant-$N$ phase contours (open curves radiating from the critical point).

**Key practical advantages of the Nichols chart:**
1. **Gain adjustment is pure vertical translation:** Multiplying $G(s)$ by a scalar gain $K$ shifts the open-loop curve **vertically** by $+20\log_{10}K\text{ dB}$ without changing its shape—allowing instant tuning of $K$ until the curve just kisses a target $M_r$ contour (e.g., $M_r = +2\text{ dB}$).
2. **Simultaneous open-loop and closed-loop readout:**
   - **Gain Margin ($\text{GM}_{\text{dB}}$):** Vertical distance below $0\text{ dB}$ where the curve crosses the $-180^\circ$ vertical line.
   - **Phase Margin ($\text{PM}$):** Horizontal distance to the right of $-180^\circ$ where the curve crosses the $0\text{ dB}$ horizontal line.
   - **Resonant peak ($M_r$) & resonant frequency ($\omega_r$):** Label and frequency of the highest constant-$M$ oval tangent to the plotted curve.
   - **Closed-loop bandwidth ($\omega_{\text{BW}}$):** Frequency where the plotted curve intersects the $M = -3\text{ dB}$ contour.

![Figure 9.5](./assets/Figure-9.5.png)
*Figure 9.5: (a) Geometric Gain Margin, Phase Margin, vector margin $s_m = 1/M_s$, and constant-$M$ / constant-$N$ circles in the complex $G(j\omega)$ plane, and (b) corresponding Nichols chart coordinates showing vertical gain-shift tuning and direct $M_r$ and $\omega_{\text{BW}}$ extraction.*

---

## Chapter 9 Summary & Key Formulas

| Concept | Core Formula / Rule | Key Physical Insight |
| :--- | :--- | :--- |
| **Polar Plot Endpoints** | $\omega \to 0^+$: $\frac{K}{\omega^N}\angle(-90^\circ N)$; $\omega \to \infty$: $\frac{K_{\text{hf}}}{\omega^{n-m}}\angle(-90^\circ(n-m))$ | Start quadrant set by System Type $N$; origin arrival set by relative degree $n-m$. |
| **Cauchy Principle of Argument** | $N = P - Z$ ($N$ = CCW encirclements; $N_{\text{CW}} = Z - P$) | Counts enclosed RHP closed-loop poles strictly from boundary phase winding. |
| **Origin Indentation Mapping** | $s = \varepsilon e^{j\phi}$ ($\phi: -\frac{\pi}{2} \to +\frac{\pi}{2}$) $\implies \infty\angle(-N\phi)$ | Type $N$ origin pole maps to a **clockwise** infinite arc of $N \times 180^\circ$. |
| **Nyquist Stability Criterion** | Closed-loop stable $\iff Z = P - N = 0 \iff N = P$ | For $P=0$, requires $N=0$; for $P>0$, requires $P$ net **CCW** encirclements of $-1+j0$. |
| **Max Allowable Pure Time Delay** | $T_{\max} = \dfrac{\text{PM}_0\text{ (rad)}}{\omega_{gc}}$ | Delay adds $-\omega T$ phase lag without changing $|G(j\omega)|$ or $\omega_{gc}$. |
| **Relative Stability Margins** | $\text{GM} = \frac{1}{|G(j\omega_{pc})|}$, $\text{PM} = 180^\circ + \angle G(j\omega_{gc})$, $s_m = \frac{1}{M_s}$ | Measures gain, phase, and closest Euclidean clearance from $(-1 + j0)$. |
| **PM–Damping Correlation** | $\text{PM} = \arctan\!\left(\frac{2\zeta}{\sqrt{\sqrt{4\zeta^4+1}-2\zeta^2}}\right) \approx 100\zeta$ ($\zeta \le 0.6$) | Links open-loop phase margin directly to closed-loop transient overshoot. |
| **Constant-$M$ & $N$ Circles** | $C_M = \left(-\frac{M^2}{M^2-1}, 0\right)$, $R_M = \left|\frac{M}{M^2-1}\right|$; $C_N = \left(-\frac{1}{2}, \frac{1}{2N}\right)$ | Extracts closed-loop $M_r$, $\omega_r$, and $\omega_{\text{BW}}$ directly from open-loop $G(j\omega)$. |

---

[[INDEX|← Syllabus]] | [[08-Frequency-Domain-Analysis-and-Bode-Plots|← Previous]] | [[10-Compensators-and-Controller-Design|Next →]] | [[CHEATSHEET|Cheat Sheet]]
