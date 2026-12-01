# Chapter 4: Fourier Series Representation of Periodic Signals

> **How to read this file:** Math is written in LaTeX (`$...$` inline, `$$...$$` display). Wherever a figure is needed, you will see a block like **[ INSERT FIGURE HERE ]** followed by an italic caption. Insert the image at that spot.

---

## 4.1 Introduction

In Chapter 3, we saw that any well-behaved signal can be approximated—and in the limit, exactly represented—as a linear combination of **mutually orthogonal basis functions**. In this chapter, we specialize that general framework to one of the most important classes of signals in science and engineering: **periodic continuous-time signals**, using **harmonically related sinusoids and complex exponentials** as our orthogonal basis.

### Origin and Motivation
The idea was introduced by **Jean-Baptiste Joseph Fourier** in 1807 (and published in *Théorie analytique de la chaleur*, 1822) while studying heat conduction in solid bodies. Fourier made the bold claim that *any* periodic function—even one with corners or jump discontinuities—can be expressed as a sum of simple sines and cosines.

Why is this decomposition so central to **Signals and Systems**?
1. **Eigenfunction Property of LTI Systems:** Complex exponentials $e^{j\omega t}$ (and sinusoids) are **eigenfunctions** of Linear Time-Invariant (LTI) systems. If $x(t) = e^{j\omega t}$ is applied to an LTI system with impulse response $h(t)$, the output is simply:
   $$y(t) = H(j\omega)\,e^{j\omega t}$$
   where $H(j\omega) = \int_{-\infty}^{\infty} h(\tau)e^{-j\omega\tau}\,d\tau$ is the system's **frequency response**. By linearity, if we decompose a complicated periodic input $x(t)$ into a weighted sum of complex exponentials, we can compute the response to each harmonic independently and add them up—avoiding difficult time-domain convolution integrals!
2. **Physical Insight (Frequency Domain):** A time-domain waveform $x(t)$ tells us how amplitude varies from instant to instant, whereas its Fourier series reveals *which frequencies* are present and how much power each frequency carries. This underpins filtering, audio/speech processing, power-quality analysis (harmonics), communications, and vibration analysis.

### Review of Periodic Signals
A continuous-time signal $x(t)$ is **periodic** if there exists a positive constant $T > 0$ such that:
$$x(t + T) = x(t) \quad \text{for all } t \in (-\infty, \infty)$$

- **Fundamental period ($T_0$):** The *smallest* positive value of $T$ for which $x(t + T) = x(t)$ holds for all $t$. (Every integer multiple $kT_0$, $k \in \mathbb{Z}^+$, is also a period.)
- **Fundamental cyclic frequency ($f_0$):** $f_0 = \dfrac{1}{T_0}$ (in $\text{Hz}$).
- **Fundamental angular frequency ($\omega_0$):** $\omega_0 = \dfrac{2\pi}{T_0} = 2\pi f_0$ (in $\text{rad/s}$).
- **Harmonics:** Integer multiples of the fundamental frequency:
  - $n = 0$: **DC (average) component**, frequency $0$.
  - $n = 1$: **Fundamental** (first harmonic), frequency $\omega_0$.
  - $n = 2, 3, \dots$: **Second, third, $\dots$, $n$-th harmonic**, frequency $n\omega_0$.

> **[ INSERT FIGURE HERE ]**
> *Figure 4.1: A periodic signal x(t) with fundamental period T_0 decomposed into its DC component, fundamental sinusoid (frequency \omega_0), and higher harmonics (2\omega_0, 3\omega_0, ...), whose sum reconstructs x(t).*

---

## 4.2 Representation of Fourier Series

A periodic signal $x(t)$ with fundamental period $T_0$ and fundamental angular frequency $\omega_0 = 2\pi / T_0$ can be represented in **three mathematically equivalent forms** of the Continuous-Time Fourier Series (CTFS):

1. **Trigonometric Form** (uses real sines and cosines for $n \ge 1$ plus DC):
   $$x(t) = a_0 + \sum_{n=1}^{\infty} \Big(a_n \cos(n\omega_0 t) + b_n \sin(n\omega_0 t)\Big)$$

2. **Cosine / Compact Trigonometric Form** (combines sine and cosine at each $n$ into a single cosine with amplitude and phase):
   $$x(t) = C_0 + \sum_{n=1}^{\infty} C_n \cos(n\omega_0 t - \theta_n)$$
   *(Note: some textbooks write $+\phi_n$ instead of $-\theta_n$, where $\phi_n = -\theta_n$.)*

3. **Exponential (Complex) Form** (uses complex exponentials over both positive and negative $n$):
   $$x(t) = \sum_{n=-\infty}^{\infty} c_n e^{jn\omega_0 t}$$

Every representation consists of two paired operations:
- **Synthesis equation:** Reconstructs $x(t)$ from the Fourier coefficients.
- **Analysis equation:** Extracts the Fourier coefficients from $x(t)$ by integrating over one period.

| Representation | Basis Functions | Index Range | Coefficients | Best Used For |
|---|---|---|---|---|
| **Trigonometric** | $1,\; \cos(n\omega_0 t),\; \sin(n\omega_0 t)$ | $n = 0, 1, 2, \dots$ | $a_0, a_n, b_n \in \mathbb{R}$ (for real $x$) | Exploiting even/odd wave symmetries |
| **Cosine (Compact)** | $1,\; \cos(n\omega_0 t - \theta_n)$ | $n = 0, 1, 2, \dots$ | $C_0, C_n \ge 0,\; \theta_n$ | One-sided amplitude & phase spectra |
| **Exponential** | $e^{jn\omega_0 t}$ | $n \in (-\infty, \infty)$ | $c_n \in \mathbb{C}$ | LTI system analysis, proofs, two-sided spectra |

---

## 4.3 Existence of Fourier Series

Not every periodic function can be expanded into a pointwise-convergent Fourier series. Let $x_N(t)$ denote the $N$-th partial sum:
$$x_N(t) = \sum_{n=-N}^{N} c_n e^{jn\omega_0 t} = a_0 + \sum_{n=1}^{N} \Big(a_n \cos(n\omega_0 t) + b_n \sin(n\omega_0 t)\Big)$$
We must ask: *Under what conditions does $\lim_{N \to \infty} x_N(t) = x(t)$?*

### Dirichlet Conditions (Sufficient Conditions for Pointwise Convergence)
Peter Gustav Lejeune Dirichlet proved in 1829 that a periodic signal $x(t)$ with period $T_0$ has a convergent Fourier series if it satisfies the following **Dirichlet conditions**:

1. **Single-valuedness:** $x(t)$ must be a single-valued function everywhere.
2. **Absolute integrability over one period:** The integral of $|x(t)|$ over any single period must be finite:
   $$\int_{t_0}^{t_0 + T_0} |x(t)|\,dt < \infty$$
   *(This guarantees that the Fourier coefficients $a_0, a_n, b_n, c_n$ are finite.)*
3. **Finite number of extrema:** $x(t)$ must have only a **finite number of maxima and minima** (i.e., bounded variation) within any single period.
4. **Finite number of finite discontinuities:** $x(t)$ must have only a **finite number of discontinuities** within any single period, and every discontinuity must be **finite** (no infinite spikes or unbounded jumps).

### Behaviour at Discontinuities
When $x(t)$ satisfies the Dirichlet conditions:
- At every point $t$ where $x(t)$ is **continuous**, the Fourier series converges **exactly** to $x(t)$:
  $$\lim_{N \to \infty} x_N(t) = x(t)$$
- At every **jump discontinuity** $t = t_0$, the Fourier series converges to the **arithmetic mean (midpoint)** of the left-hand and right-hand limits:
  $$\lim_{N \to \infty} x_N(t_0) = \frac{x(t_0^-) + x(t_0^+)}{2}$$
  where $x(t_0^-) = \lim_{\epsilon \to 0^+} x(t_0 - \epsilon)$ and $x(t_0^+) = \lim_{\epsilon \to 0^+} x(t_0 + \epsilon)$.

### Weaker Condition: Square-Integrability ($L^2$ Convergence)
The Dirichlet conditions are **sufficient**, not strictly necessary. In engineering, we often work with **finite-power** signals (signals in $L^2(T_0)$) that satisfy:
$$\int_{t_0}^{t_0 + T_0} |x(t)|^2\,dt < \infty$$
For any square-integrable periodic signal, the Fourier series converges in the **mean-square sense**:
$$\lim_{N \to \infty} \int_{t_0}^{t_0 + T_0} \big|x(t) - x_N(t)\big|^2\,dt = 0$$
even if pointwise convergence fails at isolated points. Furthermore, in the theory of distributions (generalized functions), even periodic impulse trains $\sum_k \delta(t - kT_0)$—which violate Dirichlet Condition 2/4 in the classical sense—have a well-defined Fourier series.

### Examples of Signals Violating Dirichlet Conditions
- **Violates Condition 2 (not absolutely integrable):** $x(t) = \dfrac{1}{t}$ on $(0, T_0]$ extended periodically, since $\int_0^{T_0} \frac{1}{t}\,dt = \infty$.
- **Violates Condition 3 (infinite extrema):** $x(t) = \sin\!\left(\dfrac{2\pi}{t}\right)$ on $(0, 1]$ extended periodically, which oscillates infinitely many times as $t \to 0^+$.
- **Violates Condition 4 (infinite discontinuities):** The Dirichlet function ($1$ for rational $t$, $0$ for irrational $t$), which is discontinuous everywhere.

> **[ INSERT FIGURE HERE ]**
> *Figure 4.2: (a) A piecewise-continuous periodic signal satisfying Dirichlet conditions, showing convergence to the midpoint (x(t_0^-) + x(t_0^+))/2 at a jump discontinuity t_0. (b) Pathological signals violating Dirichlet conditions: 1/t (infinite area) and sin(2\pi/t) (infinitely many extrema near t = 0).*

---

## 4.4 Trigonometric Form of Fourier Series

The **trigonometric Fourier series** of a periodic signal $x(t)$ with fundamental period $T_0$ and $\omega_0 = 2\pi/T_0$ is:
$$x(t) = a_0 + \sum_{n=1}^{\infty} \Big(a_n \cos(n\omega_0 t) + b_n \sin(n\omega_0 t)\Big)$$

> **Notation Convention:** In these notes, $a_0$ represents the **DC (average) value** of $x(t)$. Some textbooks write the constant term as $\dfrac{a_0}{2}$ so that the integral formula for $a_n$ applies to $n=0$ as well; in that convention, $a_0^{\text{alt}} = 2\,a_0^{\text{ours}}$. Always check which convention a formula uses!

### 4.4.1 Evaluation of Fourier Coefficients of the Trigonometric Fourier Series

To extract $a_0$, $a_n$, and $b_n$, we first establish the **orthogonality relations** of the trigonometric basis set $\{1, \cos(n\omega_0 t), \sin(n\omega_0 t)\}_{n=1}^{\infty}$ over any interval of length one period, $[t_0, t_0 + T_0]$ (often chosen as $[0, T_0]$ or $[-T_0/2, T_0/2]$).

#### Step 1: Proof of Trigonometric Orthogonality Relations

Let $m, n \in \mathbb{Z}^+$ be positive integers and $\omega_0 T_0 = 2\pi$.

1. **Integral of a single cosine or sine over one period:**
   $$\int_{t_0}^{t_0+T_0} \cos(n\omega_0 t)\,dt = \left[\frac{\sin(n\omega_0 t)}{n\omega_0}\right]_{t_0}^{t_0+T_0} = \frac{\sin(n\omega_0 t_0 + 2\pi n) - \sin(n\omega_0 t_0)}{n\omega_0} = 0 \quad (n \ge 1)$$
   $$\int_{t_0}^{t_0+T_0} \sin(n\omega_0 t)\,dt = \left[-\frac{\cos(n\omega_0 t)}{n\omega_0}\right]_{t_0}^{t_0+T_0} = \frac{-\cos(n\omega_0 t_0 + 2\pi n) + \cos(n\omega_0 t_0)}{n\omega_0} = 0 \quad (n \ge 1)$$
   For $n = 0$, $\cos(0) = 1$, so $\int_{t_0}^{t_0+T_0} 1\,dt = T_0$.

2. **Product of two cosines:** Using $\cos A \cos B = \frac{1}{2}\big[\cos(A-B) + \cos(A+B)\big]$:
   $$\int_{t_0}^{t_0+T_0} \cos(m\omega_0 t)\cos(n\omega_0 t)\,dt = \frac{1}{2}\int_{t_0}^{t_0+T_0} \cos\big((m-n)\omega_0 t\big)\,dt + \frac{1}{2}\int_{t_0}^{t_0+T_0} \cos\big((m+n)\omega_0 t\big)\,dt$$
   Since $m, n \ge 1$, $m + n \ge 2 \ne 0$, so the second integral is always $0$.
   - If $m \ne n$: $m - n \ne 0$, so the first integral is also $0$.
   - If $m = n$: $\cos(0) = 1$, so the first integral is $\frac{1}{2}\int_{t_0}^{t_0+T_0} 1\,dt = \frac{T_0}{2}$.
   $$\implies \int_{t_0}^{t_0+T_0} \cos(m\omega_0 t)\cos(n\omega_0 t)\,dt = \frac{T_0}{2}\,\delta_{mn} = \begin{cases} \dfrac{T_0}{2}, & m = n \ge 1 \\[4pt] 0, & m \ne n \end{cases}$$

3. **Product of two sines:** Using $\sin A \sin B = \frac{1}{2}\big[\cos(A-B) - \cos(A+B)\big]$:
   $$\int_{t_0}^{t_0+T_0} \sin(m\omega_0 t)\sin(n\omega_0 t)\,dt = \frac{1}{2}\int_{t_0}^{t_0+T_0} \cos\big((m-n)\omega_0 t\big)\,dt - \frac{1}{2}\int_{t_0}^{t_0+T_0} \cos\big((m+n)\omega_0 t\big)\,dt$$
   By the same reasoning:
   $$\implies \int_{t_0}^{t_0+T_0} \sin(m\omega_0 t)\sin(n\omega_0 t)\,dt = \frac{T_0}{2}\,\delta_{mn} = \begin{cases} \dfrac{T_0}{2}, & m = n \ge 1 \\[4pt] 0, & m \ne n \end{cases}$$

4. **Product of a cosine and a sine:** Using $\sin A \cos B = \frac{1}{2}\big[\sin(A+B) + \sin(A-B)\big]$:
   $$\int_{t_0}^{t_0+T_0} \cos(m\omega_0 t)\sin(n\omega_0 t)\,dt = \frac{1}{2}\int_{t_0}^{t_0+T_0} \sin\big((n+m)\omega_0 t\big)\,dt + \frac{1}{2}\int_{t_0}^{t_0+T_0} \sin\big((n-m)\omega_0 t\big)\,dt$$
   If $n \ne m$, both integrals are of $\sin(k\omega_0 t)$ over one period, hence $0$. If $n = m$, $\sin(0) = 0$ and the first integral is $0$. Thus:
   $$\int_{t_0}^{t_0+T_0} \cos(m\omega_0 t)\sin(n\omega_0 t)\,dt = 0 \quad \text{for all } m, n \ge 0$$

#### Step 2: Derivation of $a_0$, $a_n$, and $b_n$

Assume term-by-term integration is valid (guaranteed when the Dirichlet conditions hold):

1. **Finding $a_0$:** Integrate $x(t)$ over one period $[t_0, t_0 + T_0]$:
   $$\int_{t_0}^{t_0+T_0} x(t)\,dt = \int_{t_0}^{t_0+T_0} a_0\,dt + \sum_{n=1}^{\infty} \left[ a_n \underbrace{\int_{t_0}^{t_0+T_0}\cos(n\omega_0 t)\,dt}_{=\,0} + b_n \underbrace{\int_{t_0}^{t_0+T_0}\sin(n\omega_0 t)\,dt}_{=\,0} \right] = a_0 T_0$$
   Therefore:
   $$a_0 = \frac{1}{T_0} \int_{t_0}^{t_0+T_0} x(t)\,dt$$
   *(Physical meaning: $a_0$ is the average / DC value of $x(t)$ over one period.)*

2. **Finding $a_m$ ($m \ge 1$):** Multiply both sides of the Fourier series by $\cos(m\omega_0 t)$ and integrate over $[t_0, t_0 + T_0]$:
   $$\int_{t_0}^{t_0+T_0} x(t)\cos(m\omega_0 t)\,dt = a_0\underbrace{\int_{t_0}^{t_0+T_0}\cos(m\omega_0 t)\,dt}_{=\,0} + \sum_{n=1}^{\infty} a_n \underbrace{\int_{t_0}^{t_0+T_0}\cos(n\omega_0 t)\cos(m\omega_0 t)\,dt}_{=\,\frac{T_0}{2}\delta_{mn}} + \sum_{n=1}^{\infty} b_n \underbrace{\int_{t_0}^{t_0+T_0}\sin(n\omega_0 t)\cos(m\omega_0 t)\,dt}_{=\,0}$$
   Only the $n = m$ term survives, giving $a_m \frac{T_0}{2}$. Replacing $m$ by $n$:
   $$a_n = \frac{2}{T_0} \int_{t_0}^{t_0+T_0} x(t)\cos(n\omega_0 t)\,dt, \qquad n = 1, 2, 3, \dots$$

3. **Finding $b_m$ ($m \ge 1$):** Multiply both sides by $\sin(m\omega_0 t)$ and integrate over $[t_0, t_0 + T_0]$:
   $$\int_{t_0}^{t_0+T_0} x(t)\sin(m\omega_0 t)\,dt = a_0\underbrace{\int_{t_0}^{t_0+T_0}\sin(m\omega_0 t)\,dt}_{=\,0} + \sum_{n=1}^{\infty} a_n \underbrace{\int_{t_0}^{t_0+T_0}\cos(n\omega_0 t)\sin(m\omega_0 t)\,dt}_{=\,0} + \sum_{n=1}^{\infty} b_n \underbrace{\int_{t_0}^{t_0+T_0}\sin(n\omega_0 t)\sin(m\omega_0 t)\,dt}_{=\,\frac{T_0}{2}\delta_{mn}}$$
   Only the $n = m$ term survives, giving $b_m \frac{T_0}{2}$. Replacing $m$ by $n$:
   $$b_n = \frac{2}{T_0} \int_{t_0}^{t_0+T_0} x(t)\sin(n\omega_0 t)\,dt, \qquad n = 1, 2, 3, \dots$$

#### Worked Example: Bipolar Square Wave
Consider the periodic square wave of period $T_0$ defined over $[-T_0/2, T_0/2]$ by:
$$x(t) = \begin{cases} +A, & 0 < t < T_0/2 \\ -A, & -T_0/2 < t < 0 \end{cases}$$
Let us compute $a_0$, $a_n$, and $b_n$:
- **DC component $a_0$:**
  $$a_0 = \frac{1}{T_0}\left[\int_{-T_0/2}^{0} (-A)\,dt + \int_{0}^{T_0/2} (+A)\,dt\right] = \frac{1}{T_0}\left[-A\frac{T_0}{2} + A\frac{T_0}{2}\right] = 0$$
- **Cosine coefficients $a_n$:**
  $$a_n = \frac{2}{T_0}\left[\int_{-T_0/2}^{0} (-A)\cos(n\omega_0 t)\,dt + \int_{0}^{T_0/2} (+A)\cos(n\omega_0 t)\,dt\right]$$
  Substituting $u = -t$ in the first integral gives $-\int_{0}^{T_0/2} A\cos(n\omega_0 u)\,du$, which cancels the second integral exactly! Thus $a_n = 0$ for all $n \ge 1$.
- **Sine coefficients $b_n$:**
  $$b_n = \frac{2}{T_0}\left[\int_{-T_0/2}^{0} (-A)\sin(n\omega_0 t)\,dt + \int_{0}^{T_0/2} (+A)\sin(n\omega_0 t)\,dt\right] = \frac{4A}{T_0}\int_{0}^{T_0/2} \sin(n\omega_0 t)\,dt$$
  Evaluating the integral (using $\omega_0 T_0 / 2 = \pi$):
  $$b_n = \frac{4A}{T_0}\left[-\frac{\cos(n\omega_0 t)}{n\omega_0}\right]_{0}^{T_0/2} = \frac{4A}{n\omega_0 T_0}\big[1 - \cos(n\pi)\big] = \frac{2A}{n\pi}\big[1 - (-1)^n\big] = \begin{cases} \dfrac{4A}{n\pi}, & n \text{ odd} \\[6pt] 0, & n \text{ even} \end{cases}$$
Hence, the trigonometric Fourier series is:
$$x(t) = \frac{4A}{\pi}\left(\sin(\omega_0 t) + \frac{1}{3}\sin(3\omega_0 t) + \frac{1}{5}\sin(5\omega_0 t) + \cdots\right)$$

> **[ INSERT FIGURE HERE ]**
> *Figure 4.3: Bipolar square wave x(t) of amplitude A and period T_0, together with its fundamental (4A/\pi)sin(\omega_0 t), third harmonic (4A/3\pi)sin(3\omega_0 t), and partial sums S_1(t), S_3(t), S_5(t).*

---

## 4.5 Cosine Representation (Alternate Form of the Trigonometric Representation)

For each harmonic $n \ge 1$, the trigonometric form has two terms at the same frequency $n\omega_0$:
$$a_n \cos(n\omega_0 t) + b_n \sin(n\omega_0 t)$$
Using phasor/trigonometric addition, we can combine them into a **single cosine** with an amplitude $C_n$ and phase $\theta_n$:
$$x(t) = C_0 + \sum_{n=1}^{\infty} C_n \cos(n\omega_0 t - \theta_n)$$

### Derivation of Conversion Formulas
Expand $C_n \cos(n\omega_0 t - \theta_n)$ using $\cos(\alpha - \beta) = \cos\alpha\cos\beta + \sin\alpha\sin\beta$:
$$C_n \cos(n\omega_0 t - \theta_n) = \big(C_n \cos\theta_n\big)\cos(n\omega_0 t) + \big(C_n \sin\theta_n\big)\sin(n\omega_0 t)$$
Matching coefficients with $a_n \cos(n\omega_0 t) + b_n \sin(n\omega_0 t)$ gives:
$$a_n = C_n \cos\theta_n, \qquad b_n = C_n \sin\theta_n$$

Squaring and adding both equations:
$$a_n^2 + b_n^2 = C_n^2(\cos^2\theta_n + \sin^2\theta_n) = C_n^2 \implies C_n = \sqrt{a_n^2 + b_n^2} \quad (n \ge 1)$$
Dividing the two equations:
$$\tan\theta_n = \frac{b_n}{a_n} \implies \theta_n = \operatorname{atan2}(b_n, a_n)$$
And for the DC term:
$$C_0 = a_0$$

> **Key Fact (Quadrant Caution):** Never blindly compute $\theta_n = \tan^{-1}(b_n / a_n)$ without checking signs! Because $\tan^{-1}$ only returns values in $(-\pi/2, \pi/2)$, you must use the two-argument arctangent $\operatorname{atan2}(b_n, a_n)$ (or inspect the signs of $a_n$ and $b_n$):
> - If $a_n > 0$: $\theta_n = \tan^{-1}(b_n/a_n)$ (Quadrants I or IV).
> - If $a_n < 0$ and $b_n \ge 0$: $\theta_n = \tan^{-1}(b_n/a_n) + \pi$ (Quadrant II).
> - If $a_n < 0$ and $b_n < 0$: $\theta_n = \tan^{-1}(b_n/a_n) - \pi$ (Quadrant III).
> - If $a_n = 0$: $\theta_n = +\pi/2$ for $b_n > 0$, and $-\pi/2$ for $b_n < 0$.

**Alternate $+\phi_n$ convention:** If written as $x(t) = C_0 + \sum_{n=1}^{\infty} C_n \cos(n\omega_0 t + \phi_n)$, then $\phi_n = -\theta_n = \operatorname{atan2}(-b_n, a_n)$.

> **[ INSERT FIGURE HERE ]**
> *Figure 4.4: Right-triangle / vector representation showing how a_n and b_n combine to form magnitude C_n = \sqrt{a_n^2 + b_n^2} and phase angle \theta_n = atan2(b_n, a_n) in the (a_n, b_n) plane.*

---

## 4.6 Wave Symmetry

Evaluating Fourier integrals can be tedious. Fortunately, **symmetries** in $x(t)$ force entire families of Fourier coefficients to vanish identically and reduce the integration interval from a full period $T_0$ to $T_0/2$ or $T_0/4$.

*(For all symmetry proofs below, we choose the symmetric integration interval $[-T_0/2, T_0/2]$.)*

### 4.6.1 Even or Mirror Symmetry

**Definition:** A signal $x(t)$ has **even (mirror) symmetry** if:
$$x(-t) = x(t) \quad \text{for all } t$$
Graphically, the left half ($t < 0$) is the mirror image of the right half ($t > 0$) across the vertical axis $t = 0$.

**Mathematical Proof of Vanishing Coefficients:**
Recall that $\cos(n\omega_0 t)$ is even and $\sin(n\omega_0 t)$ is odd.
1. **Sine coefficients $b_n$:** Since $x(t)$ is even and $\sin(n\omega_0 t)$ is odd, their product $x(t)\sin(n\omega_0 t)$ is an **odd** function. The integral of any odd function over a symmetric interval $[-T_0/2, T_0/2]$ is zero:
   $$b_n = \frac{2}{T_0}\int_{-T_0/2}^{T_0/2} \underbrace{x(t)}_{\text{even}}\underbrace{\sin(n\omega_0 t)}_{\text{odd}}\,dt = 0 \quad \text{for all } n \ge 1$$
2. **DC and cosine coefficients $a_0, a_n$:** The integrand $x(t)\cos(n\omega_0 t)$ is $(\text{even})\times(\text{even}) = \text{even}$, so the integral over $[-T_0/2, T_0/2]$ is twice the integral over $[0, T_0/2]$:
   $$a_0 = \frac{2}{T_0}\int_{0}^{T_0/2} x(t)\,dt, \qquad a_n = \frac{4}{T_0}\int_{0}^{T_0/2} x(t)\cos(n\omega_0 t)\,dt \quad (n \ge 1)$$
3. **In Exponential FS:** $c_n = \frac{a_n - j b_n}{2} = \frac{a_n}{2}$ is **purely real** and **even** ($c_{-n} = c_n$).

> **Key Fact:** An even periodic signal contains **only DC and cosine terms** ($b_n = 0$).

> **[ INSERT FIGURE HERE ]**
> *Figure 4.5: Example of an even-symmetric periodic signal (e.g., even square wave or full-wave rectified cosine) showing mirror symmetry about t = 0: x(-t) = x(t).*

### 4.6.2 Odd or Rotation Symmetry

**Definition:** A signal $x(t)$ has **odd (rotation) symmetry** if:
$$x(-t) = -x(t) \quad \text{for all } t$$
Graphically, rotating the right half ($t > 0$) by $180^\circ$ about the origin $(0,0)$ produces the left half ($t < 0$).

**Mathematical Proof of Vanishing Coefficients:**
1. **DC coefficient $a_0$:** Since $x(t)$ is odd, its integral over $[-T_0/2, T_0/2]$ is zero:
   $$a_0 = \frac{1}{T_0}\int_{-T_0/2}^{T_0/2} x(t)\,dt = 0$$
2. **Cosine coefficients $a_n$:** Since $x(t)$ is odd and $\cos(n\omega_0 t)$ is even, their product $x(t)\cos(n\omega_0 t)$ is **odd**, so:
   $$a_n = \frac{2}{T_0}\int_{-T_0/2}^{T_0/2} \underbrace{x(t)}_{\text{odd}}\underbrace{\cos(n\omega_0 t)}_{\text{even}}\,dt = 0 \quad \text{for all } n \ge 1$$
3. **Sine coefficients $b_n$:** The product $x(t)\sin(n\omega_0 t)$ is $(\text{odd})\times(\text{odd}) = \text{even}$, so:
   $$b_n = \frac{4}{T_0}\int_{0}^{T_0/2} x(t)\sin(n\omega_0 t)\,dt \quad (n \ge 1)$$
4. **In Exponential FS:** $c_n = \frac{a_n - j b_n}{2} = -j\frac{b_n}{2}$ is **purely imaginary** and **odd** ($c_{-n} = -c_n$, with $c_0 = 0$).

> **Tip (Hidden / DC-Shifted Odd Symmetry):** If a signal $x(t)$ is not odd itself, but $x(t) - A_{\text{DC}}$ is odd (for example, a unipolar square wave oscillating between $0$ and $V$), then $a_0 = A_{\text{DC}}$ while $a_n = 0$ for all $n \ge 1$! Always subtract any obvious DC offset before checking for symmetry.

> **[ INSERT FIGURE HERE ]**
> *Figure 4.6: Example of an odd-symmetric periodic signal (e.g., bipolar sawtooth wave) showing 180-degree rotational symmetry about the origin: x(-t) = -x(t).*

### 4.6.3 Half Wave Symmetry

**Definition:** A signal $x(t)$ has **half-wave symmetry** (also called *alternation symmetry*) if shifting it by half a period negates it:
$$x\!\left(t \pm \frac{T_0}{2}\right) = -x(t) \quad \text{for all } t$$
Note that a half-wave symmetric signal need not be even or odd!

**Mathematical Proof of Vanishing Even Harmonics:**
First, split the integral for $a_0$ into $[-T_0/2, 0]$ and $[0, T_0/2]$:
$$a_0 = \frac{1}{T_0}\left[\int_{-T_0/2}^{0} x(t)\,dt + \int_{0}^{T_0/2} x(t)\,dt\right]$$
In the first integral, substitute $u = t + T_0/2$ ($du = dt$; as $t: -T_0/2 \to 0$, $u: 0 \to T_0/2$):
$$\int_{-T_0/2}^{0} x(t)\,dt = \int_{0}^{T_0/2} x\!\left(u - \frac{T_0}{2}\right)du = -\int_{0}^{T_0/2} x(u)\,du$$
which cancels the second integral, proving **$a_0 = 0$**.

Now apply the exact same split and substitution $u = t + T_0/2$ to $a_n$:
$$a_n = \frac{2}{T_0}\left[\int_{0}^{T_0/2} x\!\left(u - \frac{T_0}{2}\right)\cos\!\left(n\omega_0\left(u - \frac{T_0}{2}\right)\right)du + \int_{0}^{T_0/2} x(t)\cos(n\omega_0 t)\,dt\right]$$
Since $\omega_0 T_0 / 2 = \pi$, we have:
$$\cos\!\left(n\omega_0 u - n\pi\right) = \cos(n\pi)\cos(n\omega_0 u) = (-1)^n \cos(n\omega_0 u)$$
Substituting $x(u - T_0/2) = -x(u)$ and renaming $u \to t$:
$$a_n = \frac{2}{T_0}\int_{0}^{T_0/2} \big[1 - (-1)^n\big]\,x(t)\cos(n\omega_0 t)\,dt = \begin{cases} 0, & n \text{ even} \\[6pt] \dfrac{4}{T_0}\displaystyle\int_{0}^{T_0/2} x(t)\cos(n\omega_0 t)\,dt, & n \text{ odd} \end{cases}$$
By the exact same steps using $\sin(n\omega_0 u - n\pi) = (-1)^n\sin(n\omega_0 u)$:
$$b_n = \frac{2}{T_0}\int_{0}^{T_0/2} \big[1 - (-1)^n\big]\,x(t)\sin(n\omega_0 t)\,dt = \begin{cases} 0, & n \text{ even} \\[6pt] \dfrac{4}{T_0}\displaystyle\int_{0}^{T_0/2} x(t)\sin(n\omega_0 t)\,dt, & n \text{ odd} \end{cases}$$
In Exponential FS, $c_n = 0$ for all **even** $n$ (including $n = 0$).

> **Key Fact:** A half-wave symmetric signal contains **only odd harmonics** ($n = 1, 3, 5, \dots$); DC and all even harmonics vanish.

> **[ INSERT FIGURE HERE ]**
> *Figure 4.7: Example of a half-wave symmetric signal (neither even nor odd) satisfying x(t + T_0/2) = -x(t), showing that the negative half-cycle is an inverted copy of the positive half-cycle.*

### 4.6.4 Quarter Wave Symmetry

**Definition:** A signal $x(t)$ has **quarter-wave symmetry** if it has **half-wave symmetry** AND is either **even** or **odd** (or, more generally, symmetric/antisymmetric about $t = T_0/4$ after a time shift).

Let us prove the coefficient formulas for both cases when $n$ is odd (since half-wave symmetry already forces $a_0 = 0$ and $a_n = b_n = 0$ for all even $n$):

#### Case A: Even Quarter-Wave Symmetry (Half-Wave + Even)
Since $x(t)$ is even, $b_n = 0$ for all $n$. For odd $n$, we have:
$$a_n = \frac{4}{T_0}\int_{0}^{T_0/2} x(t)\cos(n\omega_0 t)\,dt = \frac{4}{T_0}\left[\int_{0}^{T_0/4} x(t)\cos(n\omega_0 t)\,dt + \int_{T_0/4}^{T_0/2} x(t)\cos(n\omega_0 t)\,dt\right]$$
Let us check the behaviour of $x(t)$ on $[T_0/4, T_0/2]$ using both symmetries:
$$x\!\left(\frac{T_0}{2} - t\right) \stackrel{\text{even}}{=} x\!\left(t - \frac{T_0}{2}\right) \stackrel{\text{half-wave}}{=} -x(t)$$
Also, for odd $n$, $\cos\!\big(n\omega_0(\tfrac{T_0}{2} - t)\big) = \cos(n\pi - n\omega_0 t) = -\cos(n\omega_0 t)$.
Substituting $u = \frac{T_0}{2} - t$ in the second integral ($t: T_0/4 \to T_0/2 \implies u: T_0/4 \to 0$, $dt = -du$):
$$\int_{T_0/4}^{T_0/2} x(t)\cos(n\omega_0 t)\,dt = \int_{0}^{T_0/4} \big[-x(u)\big]\big[-\cos(n\omega_0 u)\big]\,du = \int_{0}^{T_0/4} x(u)\cos(n\omega_0 u)\,du$$
The two quarter-period integrals are **identical**, so:
$$a_n = \begin{cases} \dfrac{8}{T_0}\displaystyle\int_{0}^{T_0/4} x(t)\cos(n\omega_0 t)\,dt, & n \text{ odd} \\[8pt] 0, & n \text{ even} \end{cases}, \qquad b_n = 0 \text{ for all } n$$

#### Case B: Odd Quarter-Wave Symmetry (Half-Wave + Odd)
Since $x(t)$ is odd, $a_0 = 0$ and $a_n = 0$ for all $n$. Using $x(\tfrac{T_0}{2} - t) \stackrel{\text{odd}}{=} -x(t - \tfrac{T_0}{2}) \stackrel{\text{half-wave}}{=} +x(t)$ and $\sin(n\pi - n\omega_0 t) = +\sin(n\omega_0 t)$ for odd $n$:
$$b_n = \begin{cases} \dfrac{8}{T_0}\displaystyle\int_{0}^{T_0/4} x(t)\sin(n\omega_0 t)\,dt, & n \text{ odd} \\[8pt] 0, & n \text{ even} \end{cases}, \qquad a_0 = 0,\; a_n = 0 \text{ for all } n$$

> **[ INSERT FIGURE HERE ]**
> *Figure 4.8: (a) Even quarter-wave symmetric triangular wave (only odd cosines). (b) Odd quarter-wave symmetric triangular wave (only odd sines), highlighting the fundamental quarter-period [0, T_0/4].*

### Summary Table of Wave Symmetries

| Symmetry Type | Defining Condition | Vanishing Coefficients | Surviving Coefficients | Integral Range |
|---|---|---|---|---|
| **Even** | $x(-t) = x(t)$ | $b_n = 0$ ($\forall n$); $\operatorname{Im}\{c_n\} = 0$ | $a_0, a_n$ ($c_n$ real, even) | $[0, T_0/2]$ ($\times 2$) |
| **Odd** | $x(-t) = -x(t)$ | $a_0 = 0$, $a_n = 0$ ($\forall n$); $\operatorname{Re}\{c_n\} = 0$ | $b_n$ ($c_n$ imag., odd) | $[0, T_0/2]$ ($\times 2$) |
| **Half-Wave** | $x(t \pm T_0/2) = -x(t)$ | $a_0 = 0$, $a_n = b_n = 0$ ($n$ even); $c_{2k} = 0$ | $a_n, b_n$ ($n$ odd) | $[0, T_0/2]$ ($\times 2$) |
| **Even Quarter-Wave** | Even + Half-Wave | $a_0 = 0$, $b_n = 0$ ($\forall n$), $a_n = 0$ ($n$ even) | $a_n$ ($n$ odd only) | $[0, T_0/4]$ ($\times 4$) |
| **Odd Quarter-Wave** | Odd + Half-Wave | $a_0 = 0$, $a_n = 0$ ($\forall n$), $b_n = 0$ ($n$ even) | $b_n$ ($n$ odd only) | $[0, T_0/4]$ ($\times 4$) |

---

## 4.7 Exponential Fourier Series

While the trigonometric form is intuitive for real signals, the **exponential Fourier series** is far cleaner for algebra, LTI system analysis, and proving Fourier properties because differentiation, integration, and time-shifting act on a single exponential $e^{jn\omega_0 t}$ without mixing sines and cosines.

The **exponential Fourier series** of a periodic signal $x(t)$ (with period $T_0$ and $\omega_0 = 2\pi/T_0$) is:
$$x(t) = \sum_{n=-\infty}^{\infty} c_n e^{jn\omega_0 t}$$
where $n$ runs over **all integers** ($-\infty$ to $+\infty$), and $c_n$ are in general **complex** numbers.

### 4.7.1 Determination of the Coefficients of Exponential Fourier Series

#### Step 1: Orthogonality of Complex Exponentials
Consider the inner product of $e^{jn\omega_0 t}$ and $e^{jm\omega_0 t}$ over one period $[t_0, t_0 + T_0]$:
$$\int_{t_0}^{t_0+T_0} e^{jn\omega_0 t}\big(e^{jm\omega_0 t}\big)^*\,dt = \int_{t_0}^{t_0+T_0} e^{j(n-m)\omega_0 t}\,dt$$
- If $n = m$: $e^{0} = 1$, so the integral is $\int_{t_0}^{t_0+T_0} 1\,dt = T_0$.
- If $n \ne m$:
  $$\int_{t_0}^{t_0+T_0} e^{j(n-m)\omega_0 t}\,dt = \left[\frac{e^{j(n-m)\omega_0 t}}{j(n-m)\omega_0}\right]_{t_0}^{t_0+T_0} = \frac{e^{j(n-m)\omega_0 t_0}\big(e^{j2\pi(n-m)} - 1\big)}{j(n-m)\omega_0} = 0$$
  since $e^{j2\pi(n-m)} = 1$ for any integer $n - m$.

Thus:
$$\int_{t_0}^{t_0+T_0} e^{jn\omega_0 t} e^{-jm\omega_0 t}\,dt = T_0\,\delta_{mn}$$

#### Step 2: Derivation of $c_n$
Multiply both sides of $x(t) = \sum_{n=-\infty}^{\infty} c_n e^{jn\omega_0 t}$ by $e^{-jm\omega_0 t}$ and integrate over one period $[t_0, t_0 + T_0]$:
$$\int_{t_0}^{t_0+T_0} x(t)e^{-jm\omega_0 t}\,dt = \sum_{n=-\infty}^{\infty} c_n \underbrace{\int_{t_0}^{t_0+T_0} e^{j(n-m)\omega_0 t}\,dt}_{=\,T_0\delta_{mn}} = c_m T_0$$
Replacing $m$ by $n$, we obtain the **exponential Fourier analysis equation**:
$$c_n = \frac{1}{T_0} \int_{t_0}^{t_0+T_0} x(t) e^{-jn\omega_0 t}\,dt, \qquad n = 0, \pm 1, \pm 2, \dots$$

For $n = 0$:
$$c_0 = \frac{1}{T_0}\int_{t_0}^{t_0+T_0} x(t)\,dt \quad (\text{the DC/average value})$$

> **Key Fact (Conjugate Symmetry for Real Signals):** When $x(t)$ is **real-valued** ($x^*(t) = x(t)$), taking the complex conjugate of $c_n$ gives:
> $$c_n^* = \frac{1}{T_0}\int_{t_0}^{t_0+T_0} x^*(t) e^{+jn\omega_0 t}\,dt = \frac{1}{T_0}\int_{t_0}^{t_0+T_0} x(t) e^{-j(-n)\omega_0 t}\,dt = c_{-n}$$
> Therefore, for any real periodic signal:
> $$c_{-n} = c_n^* \implies |c_{-n}| = |c_n| \text{ (even magnitude)} \quad \text{and} \quad \angle c_{-n} = -\angle c_n \text{ (odd phase)}$$

#### Worked Example: Periodic Rectangular Pulse Train
Consider a periodic train of rectangular pulses of amplitude $A$, pulse width $\tau$ ($\tau < T_0$), centered at $t = 0$:
$$x(t) = \begin{cases} A, & |t| < \tau/2 \\ 0, & \tau/2 < |t| < T_0/2 \end{cases}$$

> **[ INSERT FIGURE HERE ]**
> *Figure 4.9: Periodic rectangular pulse train x(t) of amplitude A, pulse duration \tau, and fundamental period T_0, centered at the origin.*

Compute $c_n$ over $[-T_0/2, T_0/2]$:
- For $n = 0$:
  $$c_0 = \frac{1}{T_0}\int_{-\tau/2}^{\tau/2} A\,dt = \frac{A\tau}{T_0}$$
- For $n \ne 0$:
  $$c_n = \frac{1}{T_0}\int_{-\tau/2}^{\tau/2} A e^{-jn\omega_0 t}\,dt = \frac{A}{T_0}\left[\frac{e^{-jn\omega_0 t}}{-jn\omega_0}\right]_{-\tau/2}^{\tau/2} = \frac{A}{n\omega_0 T_0}\left(\frac{e^{jn\omega_0 \tau/2} - e^{-jn\omega_0 \tau/2}}{j}\right) = \frac{2A}{n\omega_0 T_0}\sin\!\left(\frac{n\omega_0 \tau}{2}\right)$$
  Since $\omega_0 T_0 = 2\pi$, we can rewrite this using the **normalized sinc function** $\operatorname{sinc}(u) \triangleq \dfrac{\sin(\pi u)}{\pi u}$ (with $\operatorname{sinc}(0) = 1$):
  $$c_n = \frac{A\tau}{T_0}\frac{\sin(n\pi\tau/T_0)}{n\pi\tau/T_0} = \frac{A\tau}{T_0}\,\operatorname{sinc}\!\left(\frac{n\tau}{T_0}\right), \qquad \forall n \in \mathbb{Z}$$
Notice that $c_n$ is purely real because $x(t)$ is real and even!

### 4.7.2 Trigonometric Fourier Series from Exponential Fourier Series

Starting from the exponential series $x(t) = c_0 + \sum_{n=1}^{\infty}\big(c_n e^{jn\omega_0 t} + c_{-n} e^{-jn\omega_0 t}\big)$, apply Euler's formula $e^{\pm jn\omega_0 t} = \cos(n\omega_0 t) \pm j\sin(n\omega_0 t)$:
$$\begin{aligned}
c_n e^{jn\omega_0 t} + c_{-n} e^{-jn\omega_0 t}
&= c_n\big[\cos(n\omega_0 t) + j\sin(n\omega_0 t)\big] + c_{-n}\big[\cos(n\omega_0 t) - j\sin(n\omega_0 t)\big] \\
&= (c_n + c_{-n})\cos(n\omega_0 t) + j(c_n - c_{-n})\sin(n\omega_0 t)
\end{aligned}$$
Comparing with $a_0 + \sum_{n=1}^{\infty}\big(a_n\cos(n\omega_0 t) + b_n\sin(n\omega_0 t)\big)$ yields:
$$a_0 = c_0, \qquad a_n = c_n + c_{-n}, \qquad b_n = j(c_n - c_{-n}) \quad (n \ge 1)$$
When $x(t)$ is **real**, $c_{-n} = c_n^*$, so:
$$a_n = c_n + c_n^* = 2\operatorname{Re}\{c_n\}, \qquad b_n = j(c_n - c_n^*) = -2\operatorname{Im}\{c_n\}$$

### 4.7.3 Exponential Fourier Series from Trigonometric Fourier Series

Starting from $x(t) = a_0 + \sum_{n=1}^{\infty}\big(a_n\cos(n\omega_0 t) + b_n\sin(n\omega_0 t)\big)$, substitute $\cos(n\omega_0 t) = \dfrac{e^{jn\omega_0 t} + e^{-jn\omega_0 t}}{2}$ and $\sin(n\omega_0 t) = \dfrac{e^{jn\omega_0 t} - e^{-jn\omega_0 t}}{2j}$:
$$\begin{aligned}
a_n\cos(n\omega_0 t) + b_n\sin(n\omega_0 t)
&= a_n\frac{e^{jn\omega_0 t} + e^{-jn\omega_0 t}}{2} + b_n\frac{e^{jn\omega_0 t} - e^{-jn\omega_0 t}}{2j} \\
&= \left(\frac{a_n - jb_n}{2}\right)e^{jn\omega_0 t} + \left(\frac{a_n + jb_n}{2}\right)e^{-jn\omega_0 t}
\end{aligned}$$
*(Note: $\frac{1}{j} = -j$.)* Matching coefficients with $\sum_{n=-\infty}^{\infty} c_n e^{jn\omega_0 t}$ gives:
$$c_0 = a_0, \qquad c_n = \frac{a_n - jb_n}{2}, \qquad c_{-n} = \frac{a_n + jb_n}{2} \quad (n \ge 1)$$

### 4.7.4 Cosine Fourier Series from Exponential Fourier Series

Assume $x(t)$ is **real**, so $c_{-n} = c_n^*$. Write $c_n$ in polar form: $c_n = |c_n|e^{j\angle c_n}$, which implies $c_{-n} = |c_n|e^{-j\angle c_n}$. Pairing $+n$ and $-n$ terms:
$$\begin{aligned}
c_n e^{jn\omega_0 t} + c_{-n} e^{-jn\omega_0 t}
&= |c_n|e^{j(n\omega_0 t + \angle c_n)} + |c_n|e^{-j(n\omega_0 t + \angle c_n)} \\
&= 2|c_n|\cos(n\omega_0 t + \angle c_n)
\end{aligned}$$
Comparing with $C_0 + \sum_{n=1}^{\infty} C_n \cos(n\omega_0 t - \theta_n)$ gives:
$$C_0 = c_0, \qquad C_n = 2|c_n|, \qquad \theta_n = -\angle c_n \quad (n \ge 1)$$
*(In the $+\phi_n$ convention $C_n\cos(n\omega_0 t + \phi_n)$, we simply have $\phi_n = \angle c_n$.)*

### Summary Conversion Table (for Real $x(t)$)

| Target | From Trigonometric $(a_0, a_n, b_n)$ | From Cosine $(C_0, C_n, \theta_n)$ | From Exponential $(c_n)$ |
|---|---|---|---|
| **Trigonometric** | — | $a_0 = C_0$, $a_n = C_n\cos\theta_n$, $b_n = C_n\sin\theta_n$ | $a_0 = c_0$, $a_n = 2\operatorname{Re}\{c_n\}$, $b_n = -2\operatorname{Im}\{c_n\}$ |
| **Cosine** | $C_0 = a_0$, $C_n = \sqrt{a_n^2+b_n^2}$, $\theta_n = \operatorname{atan2}(b_n, a_n)$ | — | $C_0 = c_0$, $C_n = 2|c_n|$, $\theta_n = -\angle c_n$ |
| **Exponential** | $c_0 = a_0$, $c_{\pm n} = \dfrac{a_n \mp jb_n}{2}$ | $c_0 = C_0$, $c_{\pm n} = \dfrac{C_n}{2}e^{\mp j\theta_n}$ | — |

---

## 4.8 Fourier Spectrum

The **Fourier spectrum** of a periodic signal $x(t)$ is a graphical plot of its Fourier coefficients versus frequency ($n\omega_0$ or $nf_0$). Because $x(t)$ is periodic, energy/power exists **only at discrete integer multiples** of the fundamental frequency $\omega_0$—so the Fourier spectrum of a periodic signal is always a **discrete (line) spectrum**.

### 1. Two-Sided (Double-Sided) Spectrum — from Exponential FS
Plots $c_n$ for both positive and negative frequencies ($n \in \mathbb{Z}$) using two graphs:
- **Magnitude spectrum:** $|c_n|$ versus $\omega = n\omega_0$. For real $x(t)$, $|c_{-n}| = |c_n|$ (even symmetry).
- **Phase spectrum:** $\angle c_n$ versus $\omega = n\omega_0$. For real $x(t)$, $\angle c_{-n} = -\angle c_n$ (odd symmetry).

For our rectangular pulse train example ($c_n = \frac{A\tau}{T_0}\operatorname{sinc}\!\left(\frac{n\tau}{T_0}\right)$):
- The spectral lines are spaced by $\Delta\omega = \omega_0 = \frac{2\pi}{T_0}$.
- The envelope is $\frac{A\tau}{T_0}\left|\operatorname{sinc}\!\left(\frac{\omega\tau}{2\pi}\right)\right|$, which has zero crossings at $\omega = \pm \frac{2\pi k}{\tau}$ ($k = 1, 2, \dots$).
- Whenever $\operatorname{sinc}$ changes sign (becomes negative), $|c_n|$ bounces upward and $\angle c_n$ jumps by $\pi$ (or $-\pi$ for negative frequencies to preserve odd symmetry).
- As $T_0$ increases (keeping $\tau$ fixed), the line spacing $\omega_0 = 2\pi/T_0$ shrinks and the lines pack closer together—a key preview of how the **Fourier Transform** emerges in Chapter 5!

> **[ INSERT FIGURE HERE ]**
> *Figure 4.10: Two-sided magnitude spectrum |c_n| and phase spectrum \angle c_n of the periodic rectangular pulse train (for T_0 = 4\tau), showing the sinc envelope, line spacing \omega_0 = 2\pi/T_0, zero crossings at multiples of 2\pi/\tau, and \pi phase reversals.*

### 2. One-Sided (Single-Sided) Spectrum — from Cosine FS
Plots $C_n$ and $\phi_n = -\theta_n = \angle c_n$ for **non-negative frequencies only** ($n = 0, 1, 2, \dots$):
- At $n = 0$: height is $C_0 = |c_0|$.
- At $n \ge 1$: height is $C_n = 2|c_n|$ (each positive-frequency line combines the $+n$ and $-n$ exponential components!).

> **[ INSERT FIGURE HERE ]**
> *Figure 4.11: Comparison of (a) two-sided spectrum (|c_n|, \angle c_n) and (b) one-sided spectrum (C_n, \phi_n) for a general real periodic signal, illustrating C_0 = |c_0| and C_n = 2|c_n| for n \ge 1.*

---

## 4.9 Power Representation Using the Fourier Series

A periodic signal $x(t)$ exists for all $t \in (-\infty, \infty)$ and therefore has infinite total energy (unless $x(t) \equiv 0$), making it a **power signal**. Its average power is:
$$P = \lim_{T \to \infty} \frac{1}{T} \int_{-T/2}^{T/2} |x(t)|^2\,dt = \frac{1}{T_0} \int_{t_0}^{t_0 + T_0} |x(t)|^2\,dt$$

### Derivation of Parseval's Power Theorem
Substitute $x(t) = \sum_{n=-\infty}^{\infty} c_n e^{jn\omega_0 t}$ and $x^*(t) = \sum_{m=-\infty}^{\infty} c_m^* e^{-jm\omega_0 t}$ into the average power integral:
$$P = \frac{1}{T_0} \int_{t_0}^{t_0+T_0} x(t) x^*(t)\,dt = \frac{1}{T_0} \sum_{n=-\infty}^{\infty} \sum_{m=-\infty}^{\infty} c_n c_m^* \underbrace{\int_{t_0}^{t_0+T_0} e^{j(n-m)\omega_0 t}\,dt}_{=\,T_0\delta_{mn}}$$
Only the $m = n$ terms survive, yielding **Parseval's Power Theorem**:
$$P = \sum_{n=-\infty}^{\infty} |c_n|^2$$

For a **real** signal $x(t)$, we can express $P$ in terms of the trigonometric and cosine coefficients using $|c_0|^2 = a_0^2$ and $|c_n|^2 = |c_{-n}|^2 = \frac{a_n^2 + b_n^2}{4} = \frac{C_n^2}{4}$:
$$P = a_0^2 + \frac{1}{2}\sum_{n=1}^{\infty} (a_n^2 + b_n^2) = C_0^2 + \frac{1}{2}\sum_{n=1}^{\infty} C_n^2 = C_0^2 + \sum_{n=1}^{\infty} C_{n,\text{rms}}^2$$
where $C_{n,\text{rms}} = C_n / \sqrt{2}$ is the RMS value of the $n$-th harmonic.

### Physical Interpretation and Power Spectrum
- **Total average power equals the sum of the average powers of all individual harmonics.** Different harmonics are orthogonal, so there are no cross-power terms!
- **Discrete Power Spectrum:** $P_n = |c_n|^2$ (two-sided), or $P_0 = C_0^2$ and $P_n^{\text{1-sided}} = \frac{1}{2}C_n^2$ for $n \ge 1$.
- **Power Spectral Density (PSD):** $S_x(\omega) = 2\pi \sum_{n=-\infty}^{\infty} |c_n|^2 \delta(\omega - n\omega_0)$.
- **Total Harmonic Distortion (THD):** A standard power-engineering metric measuring how much power lies in the harmonics ($n \ge 2$) relative to the fundamental ($n = 1$):
  $$\text{THD} = \frac{\sqrt{\sum_{n=2}^{\infty} C_{n,\text{rms}}^2}}{C_{1,\text{rms}}} = \sqrt{\frac{P - C_0^2 - \frac{1}{2}C_1^2}{\frac{1}{2}C_1^2}}$$

#### Worked Example: Harmonic Power of a Bipolar Square Wave
For the bipolar square wave of amplitude $A$ (Section 4.4.1), $x(t) = \pm A$, so the time-domain average power is:
$$P = \frac{1}{T_0}\int_0^{T_0} A^2\,dt = A^2$$
From the Fourier series, $a_0 = 0$, $a_n = 0$, and $b_n = \frac{4A}{n\pi}$ for odd $n$. By Parseval's theorem:
$$P = \frac{1}{2}\sum_{k=0}^{\infty} \left(\frac{4A}{(2k+1)\pi}\right)^2 = \frac{8A^2}{\pi^2}\sum_{k=0}^{\infty}\frac{1}{(2k+1)^2} = \frac{8A^2}{\pi^2}\cdot\frac{\pi^2}{8} = A^2$$
- Power in the fundamental ($n=1$): $P_1 = \frac{8A^2}{\pi^2} \approx 0.8106\,A^2$ (**81.06%** of total power!).
- Power in $n=1, 3$: $P_{1,3} = \frac{8A^2}{\pi^2}\left(1 + \frac{1}{9}\right) \approx 0.9006\,A^2$ (**90.06%** of total power!).

> **[ INSERT FIGURE HERE ]**
> *Figure 4.12: Discrete power spectrum P_n = |c_n|^2 of the bipolar square wave, showing that 81.06% of the total power resides in the fundamental harmonic (n = \pm 1).*

---

## 4.10 Gibbs Phenomenon

When a periodic signal $x(t)$ has a **jump discontinuity**, how does the truncated Fourier series $x_N(t) = \sum_{n=-N}^{N} c_n e^{jn\omega_0 t}$ behave near the jump as $N$ grows large?

### Mathematical Derivation via the Dirichlet Kernel
Substitute $c_n = \frac{1}{T_0}\int_{-T_0/2}^{T_0/2} x(\tau)e^{-jn\omega_0 \tau}\,d\tau$ into the partial sum $x_N(t)$:
$$x_N(t) = \sum_{n=-N}^{N} \left(\frac{1}{T_0}\int_{-T_0/2}^{T_0/2} x(\tau)e^{-jn\omega_0 \tau}\,d\tau\right) e^{jn\omega_0 t} = \frac{1}{T_0}\int_{-T_0/2}^{T_0/2} x(\tau) \left(\sum_{n=-N}^{N} e^{jn\omega_0(t-\tau)}\right) d\tau$$
The finite geometric sum is the **Dirichlet kernel** $D_N(u)$:
$$\sum_{n=-N}^{N} e^{jn\omega_0 u} = e^{-jN\omega_0 u}\frac{e^{j(2N+1)\omega_0 u} - 1}{e^{j\omega_0 u} - 1} = \frac{\sin\!\big((N + \tfrac{1}{2})\omega_0 u\big)}{\sin(\omega_0 u / 2)}$$

Now consider a jump discontinuity of height $\Delta = x(0^+) - x(0^-)$ at $t = 0$ (such as our bipolar square wave where $x(0^-) = -A$, $x(0^+) = +A$, and $\Delta = 2A$). Near $t = 0^+$ for large $N$, $\sin(\omega_0 u / 2) \approx \omega_0 u / 2$, and $x_N(t)$ approaches:
$$x_N(t) \approx \frac{x(0^+) + x(0^-)}{2} + \frac{\Delta}{\pi} \int_0^{(N + 1/2)\omega_0 t} \frac{\sin v}{v}\,dv$$
where $\operatorname{Si}(z) \triangleq \int_0^z \frac{\sin v}{v}\,dv$ is the **sine integral**.

To find the **peak overshoot**, differentiate with respect to $t$ and set to zero:
$$\frac{d}{dt}x_N(t) = 0 \implies \sin\!\big((N + \tfrac{1}{2})\omega_0 t\big) = 0 \implies t_1 = \frac{\pi}{(N + \tfrac{1}{2})\omega_0} \approx \frac{T_0}{2N+1}$$
At this first peak ($z = \pi$):
$$\frac{1}{\pi}\int_0^\pi \frac{\sin v}{v}\,dv \approx 0.58949$$
Thus, the value of $x_N(t_1)$ is:
$$x_N(t_1) \approx \frac{x(0^+) + x(0^-)}{2} + 0.58949\,\Delta = x(0^+) + \mathbf{0.08949}\,\Delta$$

### Key Facts About the Gibbs Phenomenon
1. **Persistent ~9% Overshoot:** Regardless of how many harmonics $N$ are included, the partial sum $x_N(t)$ always overshoots the jump by approximately **$8.95\%$ ($\approx 9\%$) of the jump height $\Delta$** on *both* sides of the discontinuity (a total peak-to-peak ringing of $\approx 17.9\%$ of $\Delta$).
2. **Width Shrinks to Zero:** The location of the peak $t_1 \approx \frac{T_0}{2N+1}$ moves closer and closer to the discontinuity as $N \to \infty$, squeezing the overshoot spike into zero width.
3. **Mean-Square vs. Pointwise Error:** Because the spike width shrinks as $1/N$, the area of the squared error—and hence the **mean-square error** $\int_{T_0} |x(t) - x_N(t)|^2\,dt$—**converges to zero** as $N \to \infty$, even though the maximum pointwise ($L^\infty$) error never drops below $\approx 0.0895\,\Delta$.
4. **Practical Engineering Impact:** Truncating a Fourier series is equivalent to passing $x(t)$ through an **ideal (brick-wall) low-pass filter**. Sharp frequency cutoffs always produce **ringing artifacts** near sharp edges in audio, images, and digital communications. In practice, **windowing** (e.g., Lanczos $\sigma$-factors, Hann, or Hamming windows) is used to taper high-frequency coefficients and suppress Gibbs ringing at the cost of a slightly wider transition.

> **[ INSERT FIGURE HERE ]**
> *Figure 4.13: Gibbs phenomenon for the bipolar square wave showing partial sums S_N(t) for N = 5, 15, and 50. As N increases, the ringing frequency increases and the overshoot compresses toward t = 0, but the peak overshoot remains fixed at ~8.95% (~9%) of the jump height \Delta = 2A.*

---

## 4.11 Properties of Continuous-Time Fourier Series

Let $x(t)$ and $y(t)$ be periodic signals with fundamental period $T_0$ and fundamental angular frequency $\omega_0 = 2\pi/T_0$. We denote their exponential Fourier series pairs by:
$$x(t) \stackrel{\text{CTFS}}{\longleftrightarrow} c_n, \qquad y(t) \stackrel{\text{CTFS}}{\longleftrightarrow} d_n$$

### 4.11.1 Linearity Property
**Statement:** For any complex constants $\alpha, \beta \in \mathbb{C}$:
$$\alpha x(t) + \beta y(t) \stackrel{\text{CTFS}}{\longleftrightarrow} \alpha c_n + \beta d_n$$

**Proof:**
Using the analysis equation on $z(t) = \alpha x(t) + \beta y(t)$:
$$\begin{aligned}
e_n &= \frac{1}{T_0}\int_{T_0} \big[\alpha x(t) + \beta y(t)\big]e^{-jn\omega_0 t}\,dt \\
&= \alpha\left(\frac{1}{T_0}\int_{T_0} x(t)e^{-jn\omega_0 t}\,dt\right) + \beta\left(\frac{1}{T_0}\int_{T_0} y(t)e^{-jn\omega_0 t}\,dt\right) \\
&= \alpha c_n + \beta d_n \quad \blacksquare
\end{aligned}$$
*(Note: If $x(t)$ and $y(t)$ have different periods $T_1$ and $T_2$ whose ratio $T_1/T_2$ is rational, their sum is periodic with $T_0 = \operatorname{LCM}(T_1, T_2)$.)*

### 4.11.2 Time Shifting Property
**Statement:** Shifting $x(t)$ by $t_0 \in \mathbb{R}$ multiplies its Fourier coefficients by a linear phase factor:
$$x(t - t_0) \stackrel{\text{CTFS}}{\longleftrightarrow} e^{-jn\omega_0 t_0}\,c_n$$

**Proof:**
Let $z(t) = x(t - t_0)$. Its Fourier coefficients are:
$$e_n = \frac{1}{T_0}\int_{t_1}^{t_1+T_0} x(t - t_0)e^{-jn\omega_0 t}\,dt$$
Substitute $\tau = t - t_0$ ($t = \tau + t_0$, $dt = d\tau$). Since the integrand is periodic with period $T_0$, the shifted interval $[t_1 - t_0, t_1 - t_0 + T_0]$ yields the same integral as any period $T_0$:
$$e_n = \frac{1}{T_0}\int_{T_0} x(\tau)e^{-jn\omega_0(\tau + t_0)}\,d\tau = e^{-jn\omega_0 t_0}\left(\frac{1}{T_0}\int_{T_0} x(\tau)e^{-jn\omega_0 \tau}\,d\tau\right) = e^{-jn\omega_0 t_0}\,c_n \quad \blacksquare$$

> **Key Fact:** Time shifting **does not change the magnitude spectrum** ($|e_n| = |e^{-jn\omega_0 t_0}|\,|c_n| = |c_n|$); it only adds a **linear phase shift** $\Delta\phi_n = -n\omega_0 t_0$.

### 4.11.3 Time Reversal Property
**Statement:** Reflecting $x(t)$ about $t = 0$ reverses the index of the Fourier coefficients:
$$x(-t) \stackrel{\text{CTFS}}{\longleftrightarrow} c_{-n}$$

**Proof:**
Let $z(t) = x(-t)$ and compute $e_n$ over $[-T_0/2, T_0/2]$:
$$e_n = \frac{1}{T_0}\int_{-T_0/2}^{T_0/2} x(-t)e^{-jn\omega_0 t}\,dt$$
Substitute $\tau = -t$ ($dt = -d\tau$; as $t: -T_0/2 \to T_0/2$, $\tau: T_0/2 \to -T_0/2$):
$$e_n = \frac{1}{T_0}\int_{T_0/2}^{-T_0/2} x(\tau)e^{jn\omega_0 \tau}\,(-d\tau) = \frac{1}{T_0}\int_{-T_0/2}^{T_0/2} x(\tau)e^{-j(-n)\omega_0 \tau}\,d\tau = c_{-n} \quad \blacksquare$$
*(Special cases: If $x(t)$ is even, $x(-t) = x(t) \implies c_{-n} = c_n$. If $x(t)$ is odd, $x(-t) = -x(t) \implies c_{-n} = -c_n$.)*

### 4.11.4 Time Scaling Property
**Statement:** For any real $\alpha > 0$, the time-scaled signal $z(t) = x(\alpha t)$ is periodic with fundamental period $T_0' = \dfrac{T_0}{\alpha}$ and fundamental angular frequency $\omega_0' = \alpha\omega_0$, and its Fourier coefficients are **unchanged**:
$$x(\alpha t) = \sum_{n=-\infty}^{\infty} c_n e^{jn(\alpha\omega_0)t}$$

**Proof:**
Direct substitution of $\alpha t$ into the synthesis equation $x(t) = \sum_{n=-\infty}^{\infty} c_n e^{jn\omega_0 t}$ gives:
$$x(\alpha t) = \sum_{n=-\infty}^{\infty} c_n e^{jn\omega_0(\alpha t)} = \sum_{n=-\infty}^{\infty} c_n e^{jn(\alpha\omega_0)t} \quad \blacksquare$$
*(Equivalently, in the analysis integral over $T_0' = T_0/\alpha$, substituting $\tau = \alpha t$ gives $\frac{1}{T_0/\alpha}\int_{T_0/\alpha} x(\alpha t)e^{-jn\alpha\omega_0 t}\,dt = \frac{1}{T_0}\int_{T_0} x(\tau)e^{-jn\omega_0\tau}\,d\tau = c_n$.)*

> **Physical Interpretation:** Compressing a signal in time ($\alpha > 1$) does **not** change the amplitudes $c_n$, but it **stretches the frequency spacing** from $\omega_0$ to $\alpha\omega_0$!

### 4.11.5 Time Differentiation Property
**Statement:** Assuming $x(t)$ is continuous and differentiable (or allowing generalized derivatives):
$$\frac{dx(t)}{dt} \stackrel{\text{CTFS}}{\longleftrightarrow} jn\omega_0\,c_n$$

**Proof:**
Differentiating the synthesis equation $x(t) = \sum_{n=-\infty}^{\infty} c_n e^{jn\omega_0 t}$ term-by-term with respect to $t$:
$$\frac{dx(t)}{dt} = \sum_{n=-\infty}^{\infty} c_n \frac{d}{dt}\big(e^{jn\omega_0 t}\big) = \sum_{n=-\infty}^{\infty} (jn\omega_0 c_n)\,e^{jn\omega_0 t} \quad \blacksquare$$
*(Key consequence: Differentiation kills the DC component ($n=0 \implies 0$) and amplifies high-frequency harmonics by $n\omega_0$, making signals sharper/rougher.)*

### 4.11.6 Time Integration Property
**Statement:** The running integral $z(t) = \int_{-\infty}^{t} x(\tau)\,d\tau$ is periodic **if and only if** $x(t)$ has zero DC component ($c_0 = 0$). When $c_0 = 0$:
$$\int_{-\infty}^{t} x(\tau)\,d\tau \stackrel{\text{CTFS}}{\longleftrightarrow} \frac{c_n}{jn\omega_0} \quad (n \ne 0)$$

**Proof:**
First, check periodicity: $z(t + T_0) - z(t) = \int_{t}^{t+T_0} x(\tau)\,d\tau = T_0 c_0$. Thus $z(t + T_0) = z(t)$ if and only if $c_0 = 0$ (otherwise a linear ramp $c_0 t$ accumulates).
When $c_0 = 0$, integrate the synthesis equation term-by-term (with $z(t)$ periodic, the integration constant is $d_0$):
$$\int_{-\infty}^{t} \left(\sum_{n \ne 0} c_n e^{jn\omega_0 \tau}\right)d\tau = d_0 + \sum_{n \ne 0} \left(\frac{c_n}{jn\omega_0}\right)e^{jn\omega_0 t} \quad \blacksquare$$
*(Key consequence: Integration attenuates high-frequency harmonics by $1/(n\omega_0)$, smoothing out signals.)*

### 4.11.7 Convolution Theorem or Property
**Statement:** The **periodic (circular) convolution** of two $T_0$-periodic signals $x(t)$ and $y(t)$ is defined as:
$$(x \circledast y)(t) = \int_{T_0} x(\tau)\,y(t - \tau)\,d\tau$$
Its Fourier series coefficients are $T_0$ times the product of the individual coefficients:
$$\int_{T_0} x(\tau)\,y(t - \tau)\,d\tau \stackrel{\text{CTFS}}{\longleftrightarrow} T_0\,c_n d_n$$
*(Note: Some texts define periodic convolution with a $\frac{1}{T_0}$ prefactor, in which case the CTFS coefficients are simply $c_n d_n$.)*

**Proof:**
Let $z(t) = \int_{T_0} x(\tau)y(t - \tau)\,d\tau$. Compute its $n$-th Fourier coefficient $e_n$:
$$\begin{aligned}
e_n &= \frac{1}{T_0}\int_{T_0} \left[\int_{T_0} x(\tau)y(t - \tau)\,d\tau\right] e^{-jn\omega_0 t}\,dt \\
&= \frac{1}{T_0}\int_{T_0} x(\tau)\left[\int_{T_0} y(t - \tau)e^{-jn\omega_0 t}\,dt\right] d\tau
\end{aligned}$$
By the Time Shifting property, the inner bracket is $T_0 e^{-jn\omega_0 \tau} d_n$. Substituting this back:
$$e_n = \frac{1}{T_0}\int_{T_0} x(\tau)\big[T_0 d_n e^{-jn\omega_0 \tau}\big]\,d\tau = T_0 d_n \left(\frac{1}{T_0}\int_{T_0} x(\tau)e^{-jn\omega_0 \tau}\,d\tau\right) = T_0\,c_n d_n \quad \blacksquare$$

### 4.11.8 Modulation or Multiplication Property
**Statement:** Multiplying two $T_0$-periodic signals in the time domain corresponds to **discrete convolution** of their Fourier coefficients:
$$x(t)\,y(t) \stackrel{\text{CTFS}}{\longleftrightarrow} \sum_{k=-\infty}^{\infty} c_k\,d_{n-k} = (c * d)[n]$$

**Proof:**
Substitute $x(t) = \sum_{k=-\infty}^{\infty} c_k e^{jk\omega_0 t}$ into the analysis integral for $z(t) = x(t)y(t)$:
$$\begin{aligned}
e_n &= \frac{1}{T_0}\int_{T_0} \left(\sum_{k=-\infty}^{\infty} c_k e^{jk\omega_0 t}\right) y(t) e^{-jn\omega_0 t}\,dt \\
&= \sum_{k=-\infty}^{\infty} c_k \left(\frac{1}{T_0}\int_{T_0} y(t)e^{-j(n-k)\omega_0 t}\,dt\right) \\
&= \sum_{k=-\infty}^{\infty} c_k\,d_{n-k} \quad \blacksquare
\end{aligned}$$

### 4.11.9 Conjugation and Conjugate Symmetry Property
**Statement:** Taking the complex conjugate of $x(t)$ conjugates and index-reverses its Fourier coefficients:
$$x^*(t) \stackrel{\text{CTFS}}{\longleftrightarrow} c_{-n}^*$$

**Proof:**
Take the complex conjugate of the synthesis equation $x(t) = \sum_{m=-\infty}^{\infty} c_m e^{jm\omega_0 t}$:
$$x^*(t) = \sum_{m=-\infty}^{\infty} c_m^* e^{-jm\omega_0 t}$$
Let $n = -m$ (as $m$ runs over $\mathbb{Z}$, $n$ also runs over $\mathbb{Z}$):
$$x^*(t) = \sum_{n=-\infty}^{\infty} c_{-n}^* e^{jn\omega_0 t} \implies e_n = c_{-n}^* \quad \blacksquare$$

**Consequences for Real Signals ($x^*(t) = x(t)$):**
- $c_{-n}^* = c_n \iff c_{-n} = c_n^*$ (conjugate symmetry).
- $|c_{-n}| = |c_n|$ (magnitude is even) and $\angle c_{-n} = -\angle c_n$ (phase is odd).
- $\operatorname{Re}\{c_{-n}\} = \operatorname{Re}\{c_n\}$ (even) and $\operatorname{Im}\{c_{-n}\} = -\operatorname{Im}\{c_n\}$ (odd).
- If $x(t)$ is **real and even**: $c_n$ is real and even.
- If $x(t)$ is **real and odd**: $c_n$ is purely imaginary and odd.

### 4.11.10 Parseval's Relation or Theorem or Property
**Statement:**
- **Generalized Parseval's Relation:**
  $$\frac{1}{T_0}\int_{T_0} x(t)\,y^*(t)\,dt = \sum_{n=-\infty}^{\infty} c_n\,d_n^*$$
- **Power Form ($y(t) = x(t)$):**
  $$\frac{1}{T_0}\int_{T_0} |x(t)|^2\,dt = \sum_{n=-\infty}^{\infty} |c_n|^2$$

**Proof:**
Substitute $x(t) = \sum_{n=-\infty}^{\infty} c_n e^{jn\omega_0 t}$ into the left-hand side:
$$\begin{aligned}
\frac{1}{T_0}\int_{T_0} x(t)\,y^*(t)\,dt
&= \frac{1}{T_0}\int_{T_0} \left(\sum_{n=-\infty}^{\infty} c_n e^{jn\omega_0 t}\right) y^*(t)\,dt \\
&= \sum_{n=-\infty}^{\infty} c_n \left(\frac{1}{T_0}\int_{T_0} y(t)e^{-jn\omega_0 t}\,dt\right)^* \\
&= \sum_{n=-\infty}^{\infty} c_n\,d_n^* \quad \blacksquare
\end{aligned}$$
Setting $y(t) = x(t)$ gives $d_n = c_n$, and therefore $\frac{1}{T_0}\int_{T_0}|x(t)|^2\,dt = \sum_{n=-\infty}^{\infty}|c_n|^2$.

> **[ INSERT FIGURE HERE ]**
> *Figure 4.14: Visual summary of key CTFS properties: (a) time shifting x(t - t_0) preserves |c_n| while tilting the phase \angle c_n linearly, (b) time scaling x(\alpha t) stretches the frequency spacing to \alpha\omega_0 without changing c_n, and (c) differentiation multiplies high-frequency lines by jn\omega_0.*

### Summary Table of CTFS Properties

| Property | Time-Domain Signal (Period $T_0$) | Fourier Coefficients |
|---|---|---|
| **Linearity** | $\alpha x(t) + \beta y(t)$ | $\alpha c_n + \beta d_n$ |
| **Time Shifting** | $x(t - t_0)$ | $e^{-jn\omega_0 t_0}\,c_n$ |
| **Time Reversal** | $x(-t)$ | $c_{-n}$ |
| **Time Scaling** ($\alpha > 0$) | $x(\alpha t)$ (period $T_0/\alpha$, freq. $\alpha\omega_0$) | $c_n$ (at $n\alpha\omega_0$) |
| **Time Differentiation** | $\dfrac{dx(t)}{dt}$ | $jn\omega_0\,c_n$ |
| **Time Integration** ($c_0 = 0$) | $\displaystyle\int_{-\infty}^t x(\tau)\,d\tau$ | $\dfrac{c_n}{jn\omega_0}$ ($n \ne 0$) |
| **Periodic Convolution** | $\displaystyle\int_{T_0} x(\tau)\,y(t - \tau)\,d\tau$ | $T_0\,c_n d_n$ |
| **Multiplication (Modulation)** | $x(t)\,y(t)$ | $\displaystyle\sum_{k=-\infty}^{\infty} c_k\,d_{n-k}$ |
| **Conjugation** | $x^*(t)$ | $c_{-n}^*$ |
| **Parseval's Relation** | $\dfrac{1}{T_0}\displaystyle\int_{T_0} |x(t)|^2\,dt$ | $\displaystyle\sum_{n=-\infty}^{\infty} |c_n|^2$ |
